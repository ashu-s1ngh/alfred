"""Real agency context is read from the per-user data folder; the repository's `context/` is the sample."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import core.config as config
from core.config import default_data_dir, load_settings
from core.llm import build_system_prompt, load_context
from core.session import build_session
from tests.fakes import REPO_ROOT, SECRET, FakeGroqClient, fake_groq_module, fake_sounddevice_module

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


@pytest.mark.parametrize("written", [str(SAMPLE), os.path.join(str(SAMPLE), "..", "context")],
                         ids=["as it is", "by another spelling"])
def test_settings_say_so_when_the_folder_in_use_is_the_repository_sample(written):
    assert load_settings(env={"ALFRED_CONTEXT_DIR": written}).context_is_sample is True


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
