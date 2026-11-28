"""core/config.py: settings from the environment and an env file; the API key never leaks."""

import dataclasses
import logging
import sys
from pathlib import Path

import pytest

import core.config as config
from core.config import Settings, default_data_dir, load_settings, read_env_file
from tests.fakes import REPO_ROOT, SECRET

ALL_OVERRIDES = {
    "GROQ_API_KEY": SECRET,
    "ALFRED_DB_PATH": "/data/alfred/meetings.db",
    "ALFRED_CONTEXT_DIR": "/data/alfred/context",
    "ALFRED_STT_MODEL": "whisper-large-v3",
    "ALFRED_LLM_MODEL": "llama-3.1-8b-instant",
    "ALFRED_CHUNK_SECONDS": "2.5",
    "ALFRED_HIDE_FROM_SCREEN_SHARE": "0",
}


def write_env(path, *lines):
    path.write_text("".join(line + chr(10) for line in lines), encoding="utf-8")
    return path


def use_home(monkeypatch, home):
    """Point every way of finding the home folder at `home`."""
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))


# --- defaults -----------------------------------------------------------------------------

def test_defaults_with_an_empty_environment():
    settings = load_settings(env={})
    assert isinstance(settings, Settings)
    assert settings.groq_api_key is None
    assert settings.db_path == default_data_dir() / "alfred.db"
    assert settings.context_dir.resolve() == (REPO_ROOT / "context").resolve()
    assert settings.stt_model == "whisper-large-v3-turbo"
    assert settings.llm_model == "llama-3.3-70b-versatile"
    assert settings.chunk_seconds == 5.0 and isinstance(settings.chunk_seconds, float)
    assert settings.hide_from_screen_share is True


def test_paths_are_path_objects():
    settings = load_settings(env={})
    assert isinstance(settings.db_path, Path) and isinstance(settings.context_dir, Path)
    overridden = load_settings(env=ALL_OVERRIDES)
    assert isinstance(overridden.db_path, Path) and isinstance(overridden.context_dir, Path)


def test_env_none_reads_the_process_environment(monkeypatch, tmp_path):
    assert load_settings().groq_api_key is None  # conftest cleared GROQ_API_KEY and ALFRED_*
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    monkeypatch.setenv("ALFRED_LLM_MODEL", "from-os-environ")
    monkeypatch.setenv("ALFRED_DB_PATH", str(tmp_path / "env.db"))
    settings = load_settings()
    assert settings.groq_api_key == SECRET
    assert settings.llm_model == "from-os-environ"
    assert settings.db_path == tmp_path / "env.db"


def test_settings_are_immutable():
    settings = load_settings(env={})
    with pytest.raises(dataclasses.FrozenInstanceError):
        settings.groq_api_key = "changed"


# --- environment overrides ----------------------------------------------------------------

def test_every_variable_overrides_its_default():
    settings = load_settings(env=ALL_OVERRIDES)
    assert settings.groq_api_key == SECRET
    assert settings.db_path == Path("/data/alfred/meetings.db")
    assert settings.context_dir == Path("/data/alfred/context")
    assert settings.stt_model == "whisper-large-v3"
    assert settings.llm_model == "llama-3.1-8b-instant"
    assert settings.chunk_seconds == 2.5
    assert settings.hide_from_screen_share is False


@pytest.mark.parametrize("name, value, field, expected", [
    ("ALFRED_STT_MODEL", "distil-whisper-large-v3-en", "stt_model", "distil-whisper-large-v3-en"),
    ("ALFRED_LLM_MODEL", "openai/gpt-oss-20b", "llm_model", "openai/gpt-oss-20b"),
    ("ALFRED_CHUNK_SECONDS", "12", "chunk_seconds", 12.0),
    ("ALFRED_HIDE_FROM_SCREEN_SHARE", "false", "hide_from_screen_share", False),
])
def test_one_override_leaves_the_other_defaults_alone(name, value, field, expected):
    settings = load_settings(env={name: value})
    defaults = load_settings(env={})
    assert getattr(settings, field) == expected
    for other in dataclasses.fields(Settings):
        if other.name != field:
            assert getattr(settings, other.name) == getattr(defaults, other.name)


@pytest.mark.parametrize("value, expected", [("1", True), ("true", True), ("0", False), ("false", False)])
def test_screen_share_flag_values(value, expected):
    assert load_settings(env={"ALFRED_HIDE_FROM_SCREEN_SHARE": value}).hide_from_screen_share is expected


@pytest.mark.parametrize("value, expected", [("1", 1.0), ("60", 60.0), ("7.25", 7.25)])
def test_chunk_seconds_accepts_the_whole_range(value, expected):
    settings = load_settings(env={"ALFRED_CHUNK_SECONDS": value})
    assert settings.chunk_seconds == expected and isinstance(settings.chunk_seconds, float)


def test_missing_key_means_none():
    assert load_settings(env={"ALFRED_STT_MODEL": "x"}).groq_api_key is None
    assert not load_settings(env={"GROQ_API_KEY": ""}).groq_api_key


# --- invalid values -----------------------------------------------------------------------

@pytest.mark.parametrize("value", ["0.5", "0", "-3", "60.5", "61", "abc", "nan", "inf", "5 seconds"])
def test_invalid_chunk_seconds_raises_naming_the_variable(value):
    with pytest.raises(ValueError, match="ALFRED_CHUNK_SECONDS"):
        load_settings(env={"ALFRED_CHUNK_SECONDS": value})


@pytest.mark.parametrize("value", ["maybe", "2", "truthy"])
def test_invalid_screen_share_flag_raises_naming_the_variable(value):
    with pytest.raises(ValueError, match="ALFRED_HIDE_FROM_SCREEN_SHARE"):
        load_settings(env={"ALFRED_HIDE_FROM_SCREEN_SHARE": value})


@pytest.mark.parametrize("name, value", [
    ("ALFRED_CHUNK_SECONDS", "abc"),
    ("ALFRED_CHUNK_SECONDS", "999"),
    ("ALFRED_HIDE_FROM_SCREEN_SHARE", "maybe"),
])
def test_errors_never_echo_the_api_key(name, value, caplog):
    caplog.set_level(logging.DEBUG)
    with pytest.raises(ValueError) as caught:
        load_settings(env={"GROQ_API_KEY": SECRET, name: value})
    assert SECRET not in str(caught.value) and SECRET not in repr(caught.value)
    assert SECRET not in caplog.text


@pytest.mark.parametrize("name", ["ALFRED_CHUNK_SECONDS", "ALFRED_HIDE_FROM_SCREEN_SHARE"])
def test_a_secret_pasted_into_the_wrong_variable_is_not_echoed(name, caplog):
    caplog.set_level(logging.DEBUG)
    with pytest.raises(ValueError) as caught:
        load_settings(env={name: SECRET})
    assert name in str(caught.value)
    assert SECRET not in str(caught.value) and SECRET not in repr(caught.value)
    assert SECRET not in caplog.text


# --- the key never shows ------------------------------------------------------------------

def test_repr_and_str_never_contain_the_key():
    settings = load_settings(env=ALL_OVERRIDES)
    assert settings.groq_api_key == SECRET
    for shown in (repr(settings), str(settings), f"{settings}", f"{settings!r}", "%s" % (settings,),
                  repr([settings]), repr({"settings": settings})):
        assert SECRET not in shown
        assert SECRET[4:20] not in shown


def test_repr_still_shows_the_ordinary_fields():
    shown = repr(load_settings(env=ALL_OVERRIDES))
    assert "whisper-large-v3" in shown and "llama-3.1-8b-instant" in shown


def test_repr_without_a_key_works():
    assert isinstance(repr(load_settings(env={})), str)


def test_loading_settings_logs_no_secret(caplog, tmp_path):
    caplog.set_level(logging.DEBUG)
    env_file = write_env(tmp_path / ".env", f"GROQ_API_KEY={SECRET}", "ALFRED_UNKNOWN=1", "broken line")
    settings = load_settings(env={}, env_file=env_file)
    assert settings.groq_api_key == SECRET
    assert SECRET not in caplog.text


# --- env file -----------------------------------------------------------------------------

def test_read_env_file_parses_key_value_lines(tmp_path):
    env_file = write_env(tmp_path / ".env", "GROQ_API_KEY=abc123", "ALFRED_STT_MODEL=whisper-x")
    assert read_env_file(env_file) == {"GROQ_API_KEY": "abc123", "ALFRED_STT_MODEL": "whisper-x"}


def test_read_env_file_accepts_a_string_path(tmp_path):
    env_file = write_env(tmp_path / "settings.env", "A=1")
    assert read_env_file(str(env_file)) == {"A": "1"}


def test_read_env_file_missing_file_gives_empty_dict(tmp_path):
    assert read_env_file(tmp_path / "missing.env") == {}
    assert read_env_file(tmp_path / "no-such-dir" / ".env") == {}


def test_read_env_file_skips_comments_and_blank_lines(tmp_path):
    env_file = write_env(tmp_path / ".env", "# ALFRED settings", "", "   ", "A=1", "# B=2", "C=3")
    assert read_env_file(env_file) == {"A": "1", "C": "3"}


def test_read_env_file_strips_surrounding_whitespace(tmp_path):
    env_file = write_env(tmp_path / ".env", "  A = 1  ", "B=two words")
    assert read_env_file(env_file) == {"A": "1", "B": "two words"}


def test_read_env_file_keeps_equals_signs_inside_values(tmp_path):
    env_file = write_env(tmp_path / ".env", "TOKEN=abc=def==")
    assert read_env_file(env_file) == {"TOKEN": "abc=def=="}


def test_read_env_file_returns_only_strings(tmp_path):
    env_file = write_env(tmp_path / ".env", "A=1", "B=true", "C=5.5")
    values = read_env_file(env_file)
    assert all(isinstance(k, str) and isinstance(v, str) for k, v in values.items())


def test_env_file_supplies_values(tmp_path):
    env_file = write_env(tmp_path / ".env", f"GROQ_API_KEY={SECRET}", "ALFRED_STT_MODEL=file-stt",
                         "ALFRED_CHUNK_SECONDS=9", "ALFRED_HIDE_FROM_SCREEN_SHARE=0",
                         f"ALFRED_DB_PATH={tmp_path / 'from-file.db'}")
    settings = load_settings(env={}, env_file=env_file)
    assert settings.groq_api_key == SECRET
    assert settings.stt_model == "file-stt"
    assert settings.chunk_seconds == 9.0
    assert settings.hide_from_screen_share is False
    assert settings.db_path == tmp_path / "from-file.db"
    assert settings.llm_model == "llama-3.3-70b-versatile"


def test_real_environment_wins_over_the_env_file(tmp_path):
    env_file = write_env(tmp_path / ".env", "GROQ_API_KEY=key-from-file", "ALFRED_STT_MODEL=file-stt",
                         "ALFRED_LLM_MODEL=file-llm", "ALFRED_CHUNK_SECONDS=9")
    env = {"ALFRED_STT_MODEL": "env-stt", "ALFRED_CHUNK_SECONDS": "3"}
    settings = load_settings(env=env, env_file=env_file)
    assert settings.stt_model == "env-stt"
    assert settings.chunk_seconds == 3.0
    assert settings.llm_model == "file-llm"
    assert settings.groq_api_key == "key-from-file"


def test_process_environment_wins_over_the_env_file(monkeypatch, tmp_path):
    env_file = write_env(tmp_path / ".env", "ALFRED_LLM_MODEL=file-llm", "ALFRED_STT_MODEL=file-stt")
    monkeypatch.setenv("ALFRED_LLM_MODEL", "environ-llm")
    settings = load_settings(env_file=str(env_file))
    assert (settings.llm_model, settings.stt_model) == ("environ-llm", "file-stt")


def test_missing_env_file_falls_back_to_defaults(tmp_path):
    assert load_settings(env={}, env_file=tmp_path / "missing.env") == load_settings(env={})


def test_invalid_value_in_the_env_file_raises_naming_the_variable(tmp_path):
    env_file = write_env(tmp_path / ".env", f"GROQ_API_KEY={SECRET}", "ALFRED_CHUNK_SECONDS=forever")
    with pytest.raises(ValueError, match="ALFRED_CHUNK_SECONDS") as caught:
        load_settings(env={}, env_file=env_file)
    assert SECRET not in str(caught.value)


def test_env_file_is_not_read_unless_given(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    write_env(tmp_path / ".env", "ALFRED_LLM_MODEL=picked-up-by-accident")
    assert load_settings(env={}).llm_model == "llama-3.3-70b-versatile"


def test_load_settings_creates_nothing_on_disk(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    env = {"ALFRED_DB_PATH": str(tmp_path / "new-folder" / "alfred.db"),
           "ALFRED_CONTEXT_DIR": str(tmp_path / "new-context")}
    settings = load_settings(env=env, env_file=tmp_path / "missing.env")
    assert settings.db_path == tmp_path / "new-folder" / "alfred.db"
    assert list(tmp_path.iterdir()) == []
    load_settings(env={})
    assert not default_data_dir().exists()


def test_env_example_parses_and_holds_no_real_key():
    example = REPO_ROOT / ".env.example"
    assert example.is_file()
    values = read_env_file(example)
    assert not values.get("GROQ_API_KEY", "").startswith("gsk_")
    assert len(values.get("GROQ_API_KEY", "")) < 20
    assert isinstance(load_settings(env={}, env_file=example), Settings)


# --- relative paths in the env file -------------------------------------------------------

def test_relative_paths_in_the_env_file_are_anchored_to_its_folder(tmp_path, monkeypatch):
    project, elsewhere = tmp_path / "project", tmp_path / "elsewhere"
    project.mkdir(), elsewhere.mkdir()
    env_file = write_env(project / ".env", "ALFRED_DB_PATH=data/alfred.db",
                         "ALFRED_CONTEXT_DIR=./notes")
    monkeypatch.chdir(elsewhere)  # the launch folder must not matter
    settings = load_settings(env={}, env_file=env_file)
    assert settings.db_path == project / "data" / "alfred.db"
    assert settings.context_dir == project / "notes"
    assert settings.db_path.is_absolute() and settings.context_dir.is_absolute()


def test_parent_folder_references_in_the_env_file_are_resolved(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    env_file = write_env(project / ".env", "ALFRED_DB_PATH=../shared/alfred.db")
    assert load_settings(env={}, env_file=env_file).db_path == tmp_path / "shared" / "alfred.db"


def test_absolute_and_home_paths_in_the_env_file_are_left_alone(tmp_path, monkeypatch):
    home = tmp_path / "home"
    use_home(monkeypatch, home)
    absolute = tmp_path / "elsewhere" / "alfred.db"
    env_file = write_env(tmp_path / ".env", f"ALFRED_DB_PATH={absolute}",
                         "ALFRED_CONTEXT_DIR=~/alfred-context")
    settings = load_settings(env={}, env_file=env_file)
    assert settings.db_path == absolute
    assert settings.context_dir == home / "alfred-context"


def test_a_relative_path_from_the_real_environment_stays_relative_to_the_launch_folder(tmp_path):
    env_file = write_env(tmp_path / ".env", "ALFRED_DB_PATH=from-file.db",
                         "ALFRED_CONTEXT_DIR=from-file")
    settings = load_settings(env={"ALFRED_DB_PATH": "data/alfred.db"}, env_file=env_file)
    assert settings.db_path == Path("data/alfred.db")       # the environment wins, as written
    assert settings.context_dir == tmp_path / "from-file"   # this one did come from the file


def test_a_blank_environment_value_falls_back_to_the_anchored_file_value(tmp_path):
    env_file = write_env(tmp_path / ".env", "ALFRED_DB_PATH=alfred.db")
    settings = load_settings(env={"ALFRED_DB_PATH": "  "}, env_file=env_file)
    assert settings.db_path == tmp_path / "alfred.db"


def test_an_env_file_given_as_a_relative_path_still_anchors_to_its_real_folder(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir()
    write_env(tmp_path / "config" / ".env", "ALFRED_DB_PATH=alfred.db")
    monkeypatch.chdir(tmp_path)
    settings = load_settings(env={}, env_file=Path("config") / ".env")
    assert settings.db_path == tmp_path / "config" / "alfred.db"


def test_a_symlinked_env_file_anchors_to_the_folder_the_link_is_in(tmp_path):
    real, linked = tmp_path / "real", tmp_path / "linked"
    real.mkdir(), linked.mkdir()
    write_env(real / "settings.env", "ALFRED_DB_PATH=alfred.db")
    try:
        (linked / ".env").symlink_to(real / "settings.env")
    except OSError:
        pytest.skip("symlinks are not available here")
    assert load_settings(env={}, env_file=linked / ".env").db_path == linked / "alfred.db"


# --- default_data_dir ---------------------------------------------------------------------

def test_default_data_dir_on_windows(monkeypatch, tmp_path):
    roaming = tmp_path / "Users" / "ton" / "AppData" / "Roaming"
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setenv("APPDATA", str(roaming))
    assert default_data_dir() == roaming / "ALFRED"


def test_default_data_dir_on_macos(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "darwin")
    use_home(monkeypatch, tmp_path)
    assert default_data_dir() == tmp_path / "Library" / "Application Support" / "ALFRED"


@pytest.mark.parametrize("platform", ["linux", "freebsd14"])
def test_default_data_dir_elsewhere(monkeypatch, tmp_path, platform):
    monkeypatch.setattr(sys, "platform", platform)
    use_home(monkeypatch, tmp_path)
    assert default_data_dir() == tmp_path / ".local" / "share" / "alfred"


@pytest.mark.parametrize("platform", ["win32", "darwin", "linux"])
def test_default_data_dir_is_pure(monkeypatch, tmp_path, platform):
    monkeypatch.setattr(sys, "platform", platform)
    use_home(monkeypatch, tmp_path)
    monkeypatch.setenv("APPDATA", str(tmp_path / "AppData" / "Roaming"))
    first = default_data_dir()
    assert isinstance(first, Path)
    assert first == default_data_dir()
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("platform", ["win32", "darwin", "linux"])
def test_default_db_path_follows_the_platform(monkeypatch, tmp_path, platform):
    monkeypatch.setattr(sys, "platform", platform)
    use_home(monkeypatch, tmp_path)
    monkeypatch.setenv("APPDATA", str(tmp_path / "AppData" / "Roaming"))
    settings = load_settings(env={})
    assert settings.db_path == default_data_dir() / "alfred.db"
    assert tmp_path in settings.db_path.parents


# --- an account with no home folder -------------------------------------------------------

BOTH_PATHS = ("ALFRED_DB_PATH", "ALFRED_CONTEXT_DIR")


def no_home(cls):
    raise RuntimeError("Could not determine home directory.")


@pytest.mark.parametrize("unset", [BOTH_PATHS[:1], BOTH_PATHS[1:], BOTH_PATHS], ids=" and ".join)
def test_with_no_home_folder_the_error_names_the_path_variables_that_are_not_set(monkeypatch, unset):
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    env = {name: value for name, value in ALL_OVERRIDES.items() if name not in unset}
    with pytest.raises(ValueError) as caught:
        load_settings(env=env)
    assert str(caught.value) == "no home folder was found: set " + " and ".join(unset)  # no path, no value


def test_with_no_home_folder_and_both_path_variables_set_the_settings_load(monkeypatch):
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    assert load_settings(env=ALL_OVERRIDES).context_dir == Path("/data/alfred/context")


def test_on_windows_the_application_data_variable_is_enough_without_a_home_folder(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setattr(Path, "home", classmethod(no_home))
    monkeypatch.setenv("APPDATA", str(tmp_path / "Roaming"))
    assert load_settings(env={}).db_path == tmp_path / "Roaming" / "ALFRED" / "alfred.db"
    monkeypatch.delenv("APPDATA")
    with pytest.raises(ValueError, match="set ALFRED_DB_PATH and ALFRED_CONTEXT_DIR"):
        load_settings(env={})


@pytest.mark.parametrize("default", ["_default_db_path", "_context_dir_in_use"])
def test_a_runtime_error_that_is_not_a_missing_home_folder_is_not_relabelled(monkeypatch, default):
    def broken():
        raise RuntimeError("something else")

    monkeypatch.setattr(config, default, broken)
    with pytest.raises(RuntimeError, match="something else"):
        load_settings(env={})
