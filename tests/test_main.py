"""main.py: wiring of settings -> store -> session -> UI, with the UI replaced by a stub."""

import inspect
import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import pytest

import core.config
import core.session
import core.store
import main as main_module
import ui.notch
from core.session import Session
from core.store import SCHEMA_VERSION, Store
from tests.fakes import (
    APP_PREAMBLE,
    SECRET,
    FakeGroqClient,
    fake_groq_module,
    fake_sounddevice_module,
    run_python,
)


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


BOTH_PATHS = ("ALFRED_DB_PATH", "ALFRED_CONTEXT_DIR")


@pytest.mark.parametrize("unset", [BOTH_PATHS[:1], BOTH_PATHS[1:], BOTH_PATHS], ids=" and ".join)
def test_with_no_home_folder_main_ends_with_one_line_naming_the_variables_to_set(wiring, monkeypatch,
                                                                                 capsys, unset):
    def no_home(cls):
        raise RuntimeError("Could not determine home directory.")

    for name in unset:
        monkeypatch.delenv(name)
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    assert main_module.main([]) == 2  # not a traceback
    captured = capsys.readouterr()
    assert captured.err.splitlines() == [
        "ALFRED: invalid configuration: no home folder was found: set " + " and ".join(unset)]
    assert captured.out == "" and wiring.calls == [] and not wiring.db.parent.exists()


# --- the context files of a live start ------------------------------------------------------

def live(monkeypatch):
    """A key and stand-ins for the optional packages: build_session() then reads the context."""
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", fake_sounddevice_module())


@pytest.fixture
def locked_file(monkeypatch, tmp_path):
    """The context folder with agency.md, and pricing.md that the system will not open."""
    (tmp_path / "context").mkdir()
    for name in ("agency.md", "pricing.md"):
        (tmp_path / "context" / name).write_text("Agency floor is 31000 dollars.", encoding="utf-8")
    real_open = Path.open

    def refusing_open(self, *args, **kwargs):
        if self.name == "pricing.md":
            raise PermissionError(13, "Permission denied")
        return real_open(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", refusing_open)


def test_a_context_file_that_cannot_be_read_refuses_a_live_start_with_one_line(wiring, locked_file,
                                                                               monkeypatch, capsys):
    live(monkeypatch)
    assert main_module.main([]) == 2  # not a traceback, and not a start on half the context
    captured = capsys.readouterr()
    assert captured.err.splitlines() == [
        "ALFRED: cannot read the context file pricing.md (Permission denied)"]
    assert captured.out == "" and wiring.calls == [] and wiring.stopped == []  # no window, no session
    assert len(wiring.closed) == 1  # the store


@pytest.mark.parametrize("without", ["a key", "the optional packages"])
def test_the_idle_app_never_reads_the_context_and_still_starts(wiring, locked_file, monkeypatch, capsys,
                                                               without):
    if without == "the optional packages":
        monkeypatch.setenv("GROQ_API_KEY", SECRET)
    assert main_module.main([]) == 0
    assert len(wiring.calls) == 1 and capsys.readouterr().err == ""


def test_another_os_error_from_building_the_session_is_not_called_a_context_file(wiring, monkeypatch):
    def broken(settings, store):
        raise PermissionError(13, "Permission denied", "pricing.md")

    monkeypatch.setattr(core.session, "build_session", broken)
    with pytest.raises(PermissionError):
        main_module.main([])
    assert wiring.calls == [] and len(wiring.closed) == 1


def no_folder(folder, monkeypatch):
    pass


def an_empty_folder(folder, monkeypatch):
    folder.mkdir()


def a_folder_the_system_will_not_list(folder, monkeypatch):
    """As macOS answers for a folder the app has no permission for; glob() then shows nothing."""
    folder.mkdir()
    (folder / "pricing.md").write_text("Agency floor is 31000 dollars.", encoding="utf-8")
    real_scandir, real_glob = os.scandir, Path.glob

    def scandir(path="."):
        if Path(os.fsdecode(path)) == folder:
            raise PermissionError(1, "Operation not permitted")
        return real_scandir(path)

    monkeypatch.setattr(os, "scandir", scandir)
    monkeypatch.setattr(Path, "glob", lambda self, *args, **kwargs: (
        iter(()) if self == folder else real_glob(self, *args, **kwargs)))


@pytest.mark.parametrize("named_by_the_variable, it_is_the_sample",
                         [(True, False), (False, True), (True, True)],
                         ids=["variable", "no variable", "variable names the sample"])
@pytest.mark.parametrize("arrange, line", [
    (no_folder, "ALFRED: the context folder was not found"),
    (an_empty_folder, "ALFRED: the context folder has no .md file"),
    (a_folder_the_system_will_not_list, "ALFRED: the context folder cannot be read"),
], ids=["missing", "empty", "unreadable"])
def test_a_live_start_is_refused_with_one_line_when_the_context_folder_gives_no_file(
        wiring, monkeypatch, tmp_path, capsys, arrange, line, named_by_the_variable, it_is_the_sample):
    folder = tmp_path / "context"  # the folder ALFRED_CONTEXT_DIR names in `wiring`
    arrange(folder, monkeypatch)
    was_there = folder.exists()
    if it_is_the_sample:  # here the sample is this folder: the repository's own is not touched
        monkeypatch.setattr(core.config, "SAMPLE_CONTEXT_DIR", folder)
    if not named_by_the_variable:  # then the folder in use is the sample
        monkeypatch.delenv("ALFRED_CONTEXT_DIR")
        line = line.replace("the context folder", "the sample context folder")  # it says which folder
    live(monkeypatch)
    settings_said, real_build_session = [], core.session.build_session

    def build_session(settings, store):  # what main()'s own settings say of the folder
        settings_said.append((settings.context_dir_from_variable, settings.context_is_sample))
        return real_build_session(settings, store)

    monkeypatch.setattr(core.session, "build_session", build_session)
    assert main_module.main([]) == 2  # was 0, on a prompt that said "(no context files found)"
    assert settings_said == [(named_by_the_variable, it_is_the_sample)]
    captured = capsys.readouterr()
    # With the variable the line is the plain one, also when it names the sample: the hint says what to check.
    hint = "; check ALFRED_CONTEXT_DIR" if named_by_the_variable else ""
    assert captured.err.splitlines() == [line + hint] and str(tmp_path) not in captured.err  # never a path
    assert captured.out == "" and wiring.calls == [] and wiring.stopped == []  # no window, no session
    assert len(wiring.closed) == 1 and folder.exists() is was_there  # the store closed, nothing made


def test_a_per_user_folder_that_cannot_be_listed_refuses_a_live_start_and_names_no_variable(
        wiring, monkeypatch, capsys):
    monkeypatch.delenv("ALFRED_CONTEXT_DIR")
    folder = core.config.default_context_dir()
    folder.parent.mkdir(parents=True)
    a_folder_the_system_will_not_list(folder, monkeypatch)  # with the owner's file in it
    live(monkeypatch)
    assert main_module.main([]) == 2  # was 0: a live session on the sample's prices
    # No variable to check and no window: the line itself says which folder, and never its path.
    assert capsys.readouterr().err.splitlines() == ["ALFRED: the per-user context folder cannot be read"]
    assert wiring.calls == [] and len(wiring.closed) == 1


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
