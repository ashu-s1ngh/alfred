"""Start-up makes the per-user `context` folder, private to the owner, so the real file has a place to go."""

import logging
import os
import stat
import sys
from pathlib import Path

import pytest

import core.config as config
import core.session
import main as main_module
import ui.notch
from core.config import SAMPLE_CONTEXT_DIR, default_data_dir, load_settings

PRIVATE = "Agency floor is 31000 dollars."
posix_only = pytest.mark.skipif(sys.platform == "win32", reason="Windows has no permission bits")


def per_user():
    return default_data_dir() / "context"


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


def warnings(caplog):
    return [r for r in caplog.records if r.name == "core.config" and r.levelno == logging.WARNING]


@pytest.fixture
def start(monkeypatch, tmp_path):
    """Runs main() with the database outside the data folder, no env file, and no session or window."""
    monkeypatch.setenv("ALFRED_DB_PATH", str(tmp_path / "elsewhere" / "alfred.db"))
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env")
    folder, seen = per_user(), {}

    class NoSession:
        def stop(self):
            pass

    def build_session(settings, store):
        seen["folder_was_there"] = folder.is_dir()
        return NoSession()

    def run_app(store, session, settings, argv):
        seen["settings"] = settings
        return 0

    monkeypatch.setattr(core.session, "build_session", build_session)
    monkeypatch.setattr(ui.notch, "run_app", run_app)  # without this the test would open the real window

    def run():
        assert main_module.main([]) == 0
        return seen

    return run


@pytest.fixture
def no_umask():
    """So a mode seen on disk is the mode that was asked for, not one the umask happened to give."""
    old = os.umask(0)
    yield
    os.umask(old)


def test_starting_the_app_makes_the_empty_folder_before_the_session_and_the_sample_is_still_read(start):
    assert not default_data_dir().exists()
    seen = start()
    assert seen["folder_was_there"] and list(per_user().iterdir()) == []
    assert seen["settings"].context_is_sample is True
    assert config._context_dir_in_use() == SAMPLE_CONTEXT_DIR and load_settings(env={}).context_is_sample


@posix_only
@pytest.mark.parametrize("database", ["beside the folder", "somewhere else"])
def test_the_folder_and_the_data_folder_above_it_are_for_the_owner_only(start, no_umask, monkeypatch,
                                                                        database):
    if database == "beside the folder":
        monkeypatch.delenv("ALFRED_DB_PATH")  # the store then makes the data folder; otherwise nothing has
    start()
    assert (mode(per_user()), mode(default_data_dir())) == (0o700, 0o700)


def test_an_existing_folder_is_left_exactly_as_it_is(start, no_umask, caplog):
    per_user().mkdir(parents=True)
    (per_user() / "pricing.md").write_text(PRIVATE, encoding="utf-8")
    before = mode(per_user()), mode(default_data_dir())
    seen = start()
    assert (mode(per_user()), mode(default_data_dir())) == before  # no chmod, even to something stricter
    assert [path.name for path in per_user().iterdir()] == ["pricing.md"]
    assert (per_user() / "pricing.md").read_text(encoding="utf-8") == PRIVATE
    assert seen["settings"].context_dir == per_user() and not warnings(caplog)


NAMED = {
    "another folder": lambda tmp_path: tmp_path / "mine",
    "the per-user folder itself": lambda tmp_path: per_user(),
    "the per-user folder by another spelling": lambda tmp_path: os.path.join(per_user(), "..", "context"),
    "the sample, as the testing manual's command does": lambda tmp_path: SAMPLE_CONTEXT_DIR,
}


@pytest.mark.parametrize("source", ["the environment", "the env file"])
@pytest.mark.parametrize("named", NAMED.values(), ids=NAMED.keys())
def test_nothing_is_made_and_nothing_is_said_when_the_variable_names(start, monkeypatch, tmp_path, caplog,
                                                                     named, source):
    folder = Path(named(tmp_path))
    was_there = folder.exists()
    if source == "the environment":
        monkeypatch.setenv("ALFRED_CONTEXT_DIR", str(folder))
    else:
        (tmp_path / ".env").write_text(f'ALFRED_CONTEXT_DIR="{folder}"\n', encoding="utf-8")
    assert start()["settings"].context_dir == folder
    assert not default_data_dir().exists() and folder.exists() is was_there and not warnings(caplog)


def a_file_where_the_folder_goes(monkeypatch):
    default_data_dir().mkdir(parents=True)
    per_user().write_text(PRIVATE, encoding="utf-8")


def a_file_where_the_data_folder_goes(monkeypatch):
    default_data_dir().parent.mkdir(parents=True)
    default_data_dir().write_text(PRIVATE, encoding="utf-8")


def a_data_folder_that_cannot_be_written(monkeypatch):
    real, folder = Path.mkdir, per_user()

    def mkdir(self, *args, **kwargs):
        if self == folder:
            raise PermissionError(13, "Permission denied")
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "mkdir", mkdir)


@pytest.mark.parametrize("arrange", [a_file_where_the_folder_goes, a_file_where_the_data_folder_goes,
                                     a_data_folder_that_cannot_be_written])
def test_a_folder_that_cannot_be_made_is_one_warning_and_the_app_starts_on_the_sample(start, monkeypatch,
                                                                                    caplog, arrange):
    arrange(monkeypatch)
    seen = start()
    assert seen["settings"].context_is_sample is True and not seen["folder_was_there"]
    (warning,) = warnings(caplog)
    assert PRIVATE not in caplog.text
    if arrange is a_data_folder_that_cannot_be_written:
        assert warning.getMessage().endswith("(Permission denied)")  # the reason alone, no path


def no_home(cls):
    raise RuntimeError("Could not determine home directory.")


def test_an_account_with_no_home_folder_starts_without_a_word_when_the_variable_is_set(start, monkeypatch,
                                                                                       tmp_path, caplog):
    """Both paths come from variables, so nothing asks for the home folder."""
    monkeypatch.setenv("ALFRED_CONTEXT_DIR", str(tmp_path / "mine"))
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    start()
    assert not warnings(caplog)


def test_settings_built_by_hand_with_no_home_folder_are_one_warning_and_no_error(monkeypatch, tmp_path,
                                                                                 caplog):
    settings = config.Settings(db_path=tmp_path / "alfred.db", context_dir=SAMPLE_CONTEXT_DIR)
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    config.ensure_context_dir(settings)
    assert len(warnings(caplog)) == 1


def test_a_database_that_cannot_be_opened_leaves_no_folder_behind(start, monkeypatch, tmp_path):
    monkeypatch.setenv("ALFRED_DB_PATH", str(tmp_path))  # a folder where the file should be
    assert main_module.main([]) == 2
    assert not default_data_dir().exists()
