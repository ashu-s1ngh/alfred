"""Real agency context is read from the per-user data folder; the repository's `context/` is the sample."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import core.config as config
from core.config import default_data_dir, load_settings
from core.llm import ContextError, build_system_prompt, load_context
from core.session import build_session
from tests.fakes import (
    REPO_ROOT,
    SECRET,
    FakeGroqClient,
    FakeStore,
    fake_groq_module,
    fake_sounddevice_module,
)

SAMPLE = REPO_ROOT / "context"
SAMPLE_TEXT = (SAMPLE / "context.md").read_text(encoding="utf-8")
ENV_EXAMPLE = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")
REAL = "Agency floor is 31000 dollars."


def per_user():
    return default_data_dir() / "context"


def write_real(name="pricing.md", text=REAL):
    per_user().mkdir(parents=True, exist_ok=True)
    (per_user() / name).write_text(text, encoding="utf-8")


def nothing():
    pass


def an_empty_folder():
    per_user().mkdir(parents=True)


def only_other_files():
    write_real("pricing.txt")
    write_real("notes.markdown")


def a_folder_named_like_a_file():
    (per_user() / "archive.md").mkdir(parents=True)
    (per_user() / "archive.md" / "pricing.md").write_text(REAL, encoding="utf-8")


def is_the_sample(folder):
    return folder.resolve() == SAMPLE.resolve()


# --- which folder is read -----------------------------------------------------------------

def test_the_tests_never_look_in_the_real_per_user_folder(tmp_path_factory):
    """conftest points the home folder into pytest's temp folder, and the data folder follows it."""
    temp = tmp_path_factory.getbasetemp().resolve()
    assert temp in load_settings(env={}).db_path.resolve().parents
    assert temp in per_user().resolve().parents
    pwd = pytest.importorskip("pwd")  # the account's own home, asked of the system and not of $HOME
    assert Path.home() != Path(pwd.getpwuid(os.getuid()).pw_dir)


def test_the_default_is_the_context_folder_beside_the_database():
    write_real()
    settings = load_settings(env={})
    assert settings.context_dir == per_user() == settings.db_path.parent / "context"
    assert config.default_context_dir() == per_user()
    assert settings.context_is_sample is False
    assert config.Settings().context_dir == per_user()  # built without load_settings(): the same choice


@pytest.mark.parametrize("arrange", [nothing, an_empty_folder, only_other_files, a_folder_named_like_a_file])
def test_the_sample_is_read_while_the_per_user_folder_has_no_markdown_file(arrange):
    arrange()
    settings = load_settings(env={})
    assert is_the_sample(settings.context_dir) and settings.context_is_sample is True
    assert load_context(per_user()) == {}  # the same test of "has a file" as the one that builds the prompt
    assert "$8,000" in build_system_prompt(settings.context_dir)


def test_looking_for_the_per_user_folder_creates_nothing():
    load_settings(env={})
    assert not default_data_dir().exists()


def test_one_markdown_file_there_and_the_sample_is_not_read_at_all():
    write_real()
    prompt = build_system_prompt(load_settings(env={}).context_dir)
    assert REAL in prompt and "## pricing.md" in prompt
    assert "## context.md" not in prompt
    sample_lines = [line.strip() for line in SAMPLE_TEXT.splitlines() if len(line.strip()) > 12]
    assert sample_lines and not [line for line in sample_lines if line in prompt]


def test_the_live_session_is_given_the_per_user_context(fake_store, monkeypatch):
    write_real()
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", fake_sounddevice_module())
    session = build_session(load_settings(env={"GROQ_API_KEY": SECRET}), fake_store)
    assert REAL in session.advisor.system_prompt and "$8,000" not in session.advisor.system_prompt


@pytest.mark.parametrize("real_file_too", [True, False])
def test_the_environment_variable_still_wins_and_never_falls_back_to_the_sample(tmp_path, real_file_too):
    if real_file_too:
        write_real()
    settings = load_settings(env={"ALFRED_CONTEXT_DIR": str(tmp_path / "mine")})
    assert settings.context_dir == tmp_path / "mine" and settings.context_is_sample is False
    assert "(no context files found)" in build_system_prompt(settings.context_dir)


def from_the_environment(value, tmp_path):
    return load_settings(env={"ALFRED_CONTEXT_DIR": value})


def from_the_env_file(value, tmp_path):
    (tmp_path / ".env").write_text(f"ALFRED_CONTEXT_DIR={value}\n", encoding="utf-8")
    return load_settings(env={"ALFRED_CONTEXT_DIR": " "}, env_file=tmp_path / ".env")


@pytest.mark.parametrize("load", [from_the_environment, from_the_env_file])
@pytest.mark.parametrize("value, named", [("mine", True), (str(SAMPLE), True), ("", False), ("  ", False)],
                         ids=["a folder", "the sample", "nothing", "blanks"])
def test_settings_record_whether_the_variable_named_the_folder(tmp_path, load, value, named):
    settings = load(value, tmp_path)
    assert settings.context_dir_from_variable is named
    assert f"context_dir_from_variable={named}" in repr(settings)
    assert settings.context_is_sample is (value != "mine")  # which folder is read is as it was


def test_settings_built_by_hand_say_the_variable_did_not_name_the_folder(tmp_path):
    assert config.Settings().context_dir_from_variable is False
    assert config.Settings(context_dir=tmp_path / "mine").context_dir_from_variable is False


@pytest.mark.parametrize("written", [str(SAMPLE), os.path.join(str(SAMPLE), "..", "context")],
                         ids=["as it is", "by another spelling"])
def test_settings_say_so_when_the_folder_in_use_is_the_repository_sample(written):
    assert load_settings(env={"ALFRED_CONTEXT_DIR": written}).context_is_sample is True


# --- a per-user folder that is there and cannot be read: never the sample in its place ------

@pytest.fixture
def lock():
    """Takes every permission from a path for one test. Skips where that stops nobody (Windows, root)."""
    locked = []

    def take(path):
        locked.append((path, path.stat().st_mode))
        path.chmod(0)
        if os.access(path, os.R_OK):
            pytest.skip("this process can read it anyway")

    yield take
    for path, mode in reversed(locked):
        path.chmod(mode)  # so pytest can clean up


def the_folder():
    return per_user()


def the_data_folder_above_it():
    return default_data_dir()


def one_file_of_two():
    return per_user() / "pricing.md"


def two_real_files():
    write_real("agency.md")
    write_real("pricing.md")


def live(monkeypatch):
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", fake_sounddevice_module())
    return load_settings(env={"GROQ_API_KEY": SECRET})


@pytest.mark.parametrize("locked", [the_folder, the_data_folder_above_it, one_file_of_two])
def test_a_per_user_folder_that_cannot_be_read_is_the_one_in_use_and_not_the_sample(lock, locked):
    two_real_files()
    lock(locked())
    settings = load_settings(env={})
    assert settings.context_dir == per_user() and settings.context_is_sample is False
    assert settings.context_dir_from_variable is False
    assert config.Settings().context_dir == per_user()  # built without load_settings(): the same choice


@pytest.mark.parametrize("locked, file_named, reason", [
    (the_folder, None, "the per-user context folder cannot be read"),  # which folder, and never its path
    (the_data_folder_above_it, None, "the per-user context folder cannot be read"),
    (one_file_of_two, "pricing.md", "Permission denied"),
])
def test_a_live_session_is_then_refused_and_does_not_run_on_the_sample(fake_store, monkeypatch, lock, locked,
                                                                       file_named, reason):
    two_real_files()
    lock(locked())
    with pytest.raises(ContextError) as caught:
        build_session(live(monkeypatch), fake_store)
    assert (caught.value.filename, caught.value.strerror) == (file_named, reason)
    assert str(default_data_dir()) not in str(caught.value)


@pytest.mark.parametrize("change, reason", [
    (lambda: shutil.rmtree(per_user()), "the per-user context folder was not found"),
    (lambda: (per_user() / "pricing.md").unlink(), "the per-user context folder has no .md file"),
], ids=["missing", "empty"])
def test_a_per_user_folder_that_loses_its_file_after_it_was_chosen_is_named_the_same_way(
        fake_store, monkeypatch, change, reason):
    write_real()
    settings = live(monkeypatch)  # the per-user folder is the one in use, and then it changes
    change()
    with pytest.raises(ContextError) as caught:
        build_session(settings, fake_store)
    assert (caught.value.filename, caught.value.strerror) == (None, reason)  # one rule, not one case


@pytest.mark.parametrize("beside", [(), ("pricing.md",)], ids=["alone", "beside a file that is read"])
def test_a_broken_link_in_the_per_user_folder_keeps_it_in_use_and_a_live_start_is_refused_naming_it(
        fake_store, monkeypatch, beside):
    per_user().mkdir(parents=True)
    for name in beside:
        write_real(name)
    try:
        (per_user() / "services.md").symlink_to(per_user() / "gone.md")
    except (OSError, NotImplementedError):
        pytest.skip("this account cannot make a symbolic link")
    settings = live(monkeypatch)
    assert settings.context_dir == per_user() and settings.context_is_sample is False  # alone too
    with pytest.raises(ContextError) as caught:  # beside a file too: all of the context or none
        build_session(settings, fake_store)
    assert (caught.value.filename, caught.value.strerror) == ("services.md", "No such file or directory")
    assert str(default_data_dir()) not in str(caught.value)


def the_system_will_not_list(folder, monkeypatch):
    """What permissions cannot show everywhere: listing is refused, and glob() then shows nothing."""
    real_scandir, real_glob = os.scandir, Path.glob

    def scandir(path="."):
        if Path(os.fsdecode(path)) == folder:
            raise PermissionError(1, "Operation not permitted")
        return real_scandir(path)

    monkeypatch.setattr(os, "scandir", scandir)
    monkeypatch.setattr(Path, "glob", lambda self, *args, **kwargs: (
        iter(()) if self == folder else real_glob(self, *args, **kwargs)))


def test_a_per_user_folder_the_system_will_not_list_is_in_use_and_the_window_says_so_in_red(make_notch,
                                                                                           monkeypatch):
    write_real()
    the_system_will_not_list(per_user(), monkeypatch)
    settings = load_settings(env={})
    assert settings.context_dir == per_user() and settings.context_is_sample is False
    privacy = make_notch(settings=settings).privacy
    said = (privacy.context_status.text() + " " + privacy.context_where.text()).replace("\u200b", "")
    assert privacy.context_status.property("signal") == "red"
    assert "could not be read" in said and str(per_user()) in said and "Sample" not in said
    with pytest.raises(ContextError, match="the per-user context folder cannot be read"):
        build_session(live(monkeypatch), FakeStore())


# --- the sample itself broken (a damaged checkout): the refusal says it is the sample --------

def no_sample(folder, monkeypatch):
    pass


def a_sample_with_no_file(folder, monkeypatch):
    folder.mkdir()


def a_sample_the_system_will_not_list(folder, monkeypatch):
    folder.mkdir()
    (folder / "context.md").write_text(SAMPLE_TEXT, encoding="utf-8")
    the_system_will_not_list(folder, monkeypatch)


@pytest.mark.parametrize("damage, ending", [
    (no_sample, "was not found"),
    (a_sample_with_no_file, "has no .md file"),
    (a_sample_the_system_will_not_list, "cannot be read"),
], ids=["missing", "empty", "unreadable"])
def test_a_broken_sample_is_named_as_the_sample_unless_the_variable_names_it(
        fake_store, monkeypatch, tmp_path, damage, ending):
    sample = tmp_path / "checkout" / "context"  # stands in for the repository's folder, which is not touched
    sample.parent.mkdir()
    monkeypatch.setattr(config, "SAMPLE_CONTEXT_DIR", sample)
    damage(sample, monkeypatch)
    settings = live(monkeypatch)  # no variable and nothing per-user: the sample is the folder in use
    assert settings.context_dir == sample and settings.context_is_sample is True
    with pytest.raises(ContextError) as caught:
        build_session(settings, fake_store)
    assert (caught.value.filename, caught.value.strerror) == (None, f"the sample context folder {ending}")
    assert str(tmp_path) not in str(caught.value)  # which folder, and never its path
    named = load_settings(env={"GROQ_API_KEY": SECRET, "ALFRED_CONTEXT_DIR": str(sample)})
    assert named.context_is_sample is True  # the same folder, named by the owner: main() names the variable
    with pytest.raises(ContextError) as caught:
        build_session(named, fake_store)
    assert (caught.value.filename, caught.value.strerror) == (None, f"the context folder {ending}")


@pytest.mark.parametrize("locked, warnings", [(the_folder, 0), (the_data_folder_above_it, 1)])
def test_today_start_up_changes_nothing_there_and_warns_only_when_it_cannot_get_to_the_folder(
        lock, caplog, locked, warnings):
    two_real_files()
    lock(locked())
    config.ensure_context_dir(load_settings(env={}))
    assert len([r for r in caplog.records if r.name == "core.config"]) == warnings
    assert locked().stat().st_mode & 0o777 == 0  # not opened up again


def test_with_the_variable_set_the_per_user_folder_is_not_looked_at(monkeypatch, tmp_path):
    write_real()

    def looked(*args, **kwargs):
        raise AssertionError("the disk was looked at")

    with monkeypatch.context() as patch:  # undone before pytest reports, which reads the disk itself
        for name in ("glob", "iterdir", "is_dir", "is_file", "exists", "stat", "open"):
            patch.setattr(Path, name, looked)
        patch.setattr(os, "scandir", looked)
        settings = load_settings(env={"ALFRED_CONTEXT_DIR": str(tmp_path / "mine")})
    assert settings.context_dir == tmp_path / "mine"


# --- the three platforms, and what the sample file says about them --------------------------

def documented(path):
    """The sample names the folder in backquotes, so no other spelling of the path passes."""
    return f"`{path}`" in SAMPLE_TEXT


def test_the_per_user_context_folder_on_windows(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setenv("APPDATA", str(tmp_path / "Roaming"))
    assert config.default_context_dir() == tmp_path / "Roaming" / "ALFRED" / "context"
    assert documented(r"%APPDATA%\ALFRED\context")


@pytest.mark.parametrize("platform, below_home", [
    ("darwin", "Library/Application Support/ALFRED/context"),
    ("linux", ".local/share/alfred/context"),
])
def test_the_per_user_context_folder_on_macos_and_elsewhere(monkeypatch, platform, below_home):
    monkeypatch.setattr(sys, "platform", platform)
    assert config.default_context_dir() == Path.home().joinpath(*below_home.split("/"))
    assert documented(f"~/{below_home}")


# --- the words that invited real numbers into the repository ---------------------------------

def test_the_sample_file_says_it_is_the_sample_and_where_the_real_file_goes():
    assert "Replace them" not in SAMPLE_TEXT and "editable" not in SAMPLE_TEXT
    assert "This file is the sample" in SAMPLE_TEXT
    assert "Do not put real" in SAMPLE_TEXT and "ALFRED_CONTEXT_DIR" in SAMPLE_TEXT


def test_the_env_example_no_longer_names_the_repository_folder_as_the_default():
    (comment,) = [line for line in ENV_EXAMPLE.splitlines() if "*.md" in line]
    assert "Blank = ./context" not in ENV_EXAMPLE
    assert "per-user" in comment and "sample" in comment and "no real numbers" in comment
    assert config.read_env_file(REPO_ROOT / ".env.example")["ALFRED_CONTEXT_DIR"] == ""


@pytest.mark.parametrize("path, ignored", [
    ("context/context.md", False),
    ("context/pricing.md", True),
    ("context/notes.txt", True),
    ("context/clients/acme.md", True),
])
def test_git_ignores_everything_in_the_repository_context_folder_but_the_sample(path, ignored):
    git = shutil.which("git")
    if git is None or not (REPO_ROOT / ".git").exists():
        pytest.skip("not a git checkout")
    # --no-index: the rules alone, whether or not the file is tracked or exists.
    result = subprocess.run([git, "-C", str(REPO_ROOT), "check-ignore", "-q", "--no-index", path],
                            capture_output=True, timeout=30)
    assert result.returncode == (0 if ignored else 1), result.stderr
