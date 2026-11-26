"""main.py: wiring of settings -> store -> session -> UI, with the UI replaced by a stub."""

import inspect
import sqlite3
from contextlib import closing

import pytest

import core.session
import core.store
import main as main_module
import ui.notch
from core.session import Session
from core.store import SCHEMA_VERSION, Store
from tests.fakes import APP_PREAMBLE, SECRET, run_python


class RunAppStub:
    """Stands in for ui.notch.run_app and records what main() hands it."""

    def __init__(self, result=0, error=None):
        self.result = result
        self.error = error
        self.calls = []
        self.store_usable = None

    def __call__(self, *args, **kwargs):
        bound = inspect.signature(
            lambda store=None, session=None, settings=None, argv=None: None).bind(*args, **kwargs)
        bound.apply_defaults()
        self.calls.append(bound.arguments)
        store = bound.arguments["store"]
        self.store_usable = store is not None and store.schema_version() == SCHEMA_VERSION
        if self.error is not None:
            raise self.error
        return self.result


@pytest.fixture
def wiring(monkeypatch, tmp_path):
    """main() with a temp database from the environment, a stub UI and spies on the clean-up."""
    db = tmp_path / "data" / "alfred.db"
    monkeypatch.setenv("ALFRED_DB_PATH", str(db))
    monkeypatch.setenv("ALFRED_CONTEXT_DIR", str(tmp_path / "context"))
    monkeypatch.chdir(tmp_path)
    # Whichever way main() finds its env file, it must not be the developer's real one.
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env", raising=False)

    stub = RunAppStub()
    monkeypatch.setattr(ui.notch, "run_app", stub)

    closed, stopped = [], []
    real_close, real_stop = Store.close, Session.stop

    def close_spy(self):
        closed.append(self)
        return real_close(self)

    def stop_spy(self):
        stopped.append(self)
        return real_stop(self)

    monkeypatch.setattr(core.store.Store, "close", close_spy)
    monkeypatch.setattr(core.session.Session, "stop", stop_spy)
    stub.db, stub.closed, stub.stopped = db, closed, stopped
    return stub


def test_main_is_importable_without_side_effects(tmp_path):
    code = chr(10).join([
        "import sys",
        "import main",
        "assert callable(main.main)",
        "loaded = [n for n in ('PyQt6', 'groq', 'sounddevice', 'keyboard') if n in sys.modules]",
        "print('loaded:', loaded)",
        "sys.exit(1 if loaded else 0)",
    ])
    result = run_python(code, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == "loaded: []"
    assert "Traceback" not in result.stderr
    assert list(tmp_path.iterdir()) == []


def test_main_signature():
    parameters = inspect.signature(main_module.main).parameters
    assert list(parameters) == ["argv"]
    assert parameters["argv"].default is None


def test_main_wires_settings_store_and_session_into_run_app(wiring):
    result = main_module.main(["alfred"])

    assert result == 0 and type(result) is int
    (call,) = wiring.calls
    assert isinstance(call["store"], Store)
    assert call["store"].path == wiring.db
    assert isinstance(call["session"], Session)
    assert call["settings"].db_path == wiring.db
    assert call["settings"].groq_api_key is None
    assert wiring.store_usable is True
    assert wiring.db.is_file()


def test_main_passes_argv_through(wiring):
    main_module.main(["alfred", "--flag"])
    assert list(wiring.calls[0]["argv"]) == ["alfred", "--flag"]


def test_main_returns_the_ui_exit_code(wiring):
    wiring.result = 3
    assert main_module.main([]) == 3


def test_main_closes_the_session_and_the_store_on_exit(wiring):
    main_module.main([])
    call = wiring.calls[0]
    assert call["store"] in wiring.closed
    assert call["session"] in wiring.stopped
    with closing(sqlite3.connect(wiring.db)) as conn:  # the file is free and holds the schema
        assert conn.execute("PRAGMA user_version").fetchone() == (SCHEMA_VERSION,)


def test_main_cleans_up_when_the_ui_raises(wiring):
    wiring.error = RuntimeError("ui crashed")
    with pytest.raises(RuntimeError, match="ui crashed"):
        main_module.main([])
    call = wiring.calls[0]
    assert call["store"] in wiring.closed
    assert call["session"] in wiring.stopped


def test_main_without_a_key_runs_in_demo_mode(wiring):
    import threading

    before = threading.active_count()
    main_module.main([])
    session = wiring.calls[0]["session"]
    assert getattr(session, "audio", None) is None
    assert threading.active_count() == before


def test_main_with_a_key_but_no_packages_still_starts(wiring, monkeypatch, capsys, caplog):
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    assert main_module.main([]) == 0
    call = wiring.calls[0]
    assert call["settings"].groq_api_key == SECRET
    assert getattr(call["session"], "audio", None) is None
    captured = capsys.readouterr()
    assert SECRET not in captured.out + captured.err + caplog.text


def test_main_reads_the_database_path_from_an_env_file(wiring, monkeypatch, tmp_path):
    monkeypatch.delenv("ALFRED_DB_PATH")
    from_file = tmp_path / "from-env-file" / "alfred.db"
    (tmp_path / ".env").write_text(f"ALFRED_DB_PATH={from_file}" + chr(10), encoding="utf-8")
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env", raising=False)
    assert main_module.main([]) == 0
    assert wiring.calls[0]["store"].path == from_file
    assert from_file.is_file()


def test_a_relative_database_path_in_the_env_file_is_beside_the_env_file(wiring, monkeypatch,
                                                                         tmp_path):
    monkeypatch.delenv("ALFRED_DB_PATH")
    project, launch = tmp_path / "project", tmp_path / "launch-folder"
    project.mkdir(), launch.mkdir()
    (project / ".env").write_text("ALFRED_DB_PATH=data/alfred.db" + chr(10), encoding="utf-8")
    monkeypatch.setattr(main_module, "ENV_FILE", project / ".env", raising=False)
    monkeypatch.chdir(launch)
    assert main_module.main([]) == 0
    assert wiring.calls[0]["store"].path == project / "data" / "alfred.db"
    assert (project / "data" / "alfred.db").is_file()
    assert list(launch.iterdir()) == []  # nothing was created in the launch folder


def test_the_real_app_starts_and_quits_cleanly(tmp_path):
    db = tmp_path / "appdata" / "alfred.db"
    code = APP_PREAMBLE + chr(10).join([
        "import main",
        f"main.ENV_FILE = {str(tmp_path / '.env')!r}",
        "code = main.main(['alfred'])",
        "print('exit code', code)",
        "sys.exit(code)",
    ])
    result = run_python(code, tmp_path, ALFRED_DB_PATH=str(db))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "exit code 0" in result.stdout
    assert "Traceback" not in result.stderr
    assert db.is_file()
    with closing(sqlite3.connect(db)) as conn:
        assert conn.execute("PRAGMA user_version").fetchone() == (SCHEMA_VERSION,)
