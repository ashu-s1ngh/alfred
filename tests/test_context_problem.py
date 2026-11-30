"""core.llm.context_problem: why a context folder would give the model nothing, or that it gives a file."""

import os
import sys
from pathlib import Path

import pytest

import core.llm as llm
import main as main_module
import ui.notch
from core.llm import load_context
from tests.fakes import REPO_ROOT, SECRET, FakeGroqClient, fake_groq_module, fake_sounddevice_module

REAL = "Agency floor is 31000 dollars."
MISSING, EMPTY, UNREADABLE = "missing", "empty", "unreadable"


def folder_with(tmp_path, *names, data=REAL.encode()):
    folder = tmp_path / "context"
    folder.mkdir()
    for name in names:
        (folder / name).write_bytes(data)
    return folder


def one_file(tmp_path):
    return folder_with(tmp_path, "pricing.md")


def a_file_that_is_not_text(tmp_path):
    return folder_with(tmp_path, "pricing.md", data=b"\xff\xfe\x00")


def the_repository_sample(tmp_path):
    return REPO_ROOT / "context"


def no_such_folder(tmp_path):
    return tmp_path / "context"


def a_file_where_the_folder_should_be(tmp_path):
    (tmp_path / "context").write_text(REAL, encoding="utf-8")
    return tmp_path / "context"


def a_folder_below_a_file(tmp_path):
    return a_file_where_the_folder_should_be(tmp_path) / "context"


def a_name_no_folder_can_have(tmp_path):
    return tmp_path / "con\0text"


def an_empty_folder(tmp_path):
    return folder_with(tmp_path)


def only_other_files(tmp_path):
    return folder_with(tmp_path, "pricing.txt", "notes.markdown", "md")


def a_sub_folder_named_like_a_file(tmp_path):
    folder = folder_with(tmp_path)
    folder_with(folder, "pricing.md").rename(folder / "archive.md")
    return folder


def loader_gives_a_file(folder):
    """What the model would get: `load_context` returns at least one file and does not raise."""
    try:
        return bool(load_context(folder))
    except OSError:
        return False


def test_the_three_words_are_fixed():
    assert (llm.CONTEXT_MISSING, llm.CONTEXT_EMPTY, llm.CONTEXT_UNREADABLE) == (MISSING, EMPTY, UNREADABLE)


@pytest.mark.parametrize("arrange, problem", [
    (one_file, None),
    (a_file_that_is_not_text, None),
    (the_repository_sample, None),
    (no_such_folder, MISSING),
    (a_file_where_the_folder_should_be, MISSING),
    (a_folder_below_a_file, MISSING),
    (a_name_no_folder_can_have, MISSING),
    (an_empty_folder, EMPTY),
    (only_other_files, EMPTY),
    (a_sub_folder_named_like_a_file, EMPTY),
], ids=lambda value: getattr(value, "__name__", None))
def test_the_problem_is_named_the_loader_agrees_and_nothing_is_changed(tmp_path, arrange, problem):
    folder = arrange(tmp_path)
    before = sorted(tmp_path.rglob("*"))
    assert llm.context_problem(folder) == problem and llm.context_problem(str(folder)) == problem
    assert loader_gives_a_file(folder) is (problem is None)
    assert sorted(tmp_path.rglob("*")) == before


# --- unreadable: by permission where that stops this process, and by a forced error everywhere ----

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
    for path, mode in locked:
        path.chmod(mode)  # so pytest can clean up


def the_folder(folder):
    return folder


def its_parent(folder):
    return folder.parent


def one_file_of_two(folder):
    return folder / "pricing.md"


@pytest.mark.parametrize("locked", [the_folder, its_parent, one_file_of_two])
def test_what_this_account_may_not_read_is_unreadable_and_the_loader_gives_nothing(tmp_path, lock, locked):
    (tmp_path / "parent").mkdir()
    folder = folder_with(tmp_path / "parent", "agency.md", "pricing.md")
    lock(locked(folder))
    assert llm.context_problem(folder) == UNREADABLE
    assert not loader_gives_a_file(folder)


def refuse(*args, **kwargs):
    raise PermissionError(1, "Operation not permitted")


def test_a_folder_the_system_will_not_list_is_unreadable_not_empty(tmp_path, monkeypatch):
    """macOS answers like this for a folder the app has no permission for; glob() then shows nothing."""
    folder = one_file(tmp_path)
    with monkeypatch.context() as patch:
        patch.setattr(os, "scandir", refuse)
        patch.setattr(Path, "glob", lambda self, pattern: iter(()))
        assert llm.context_problem(folder) == UNREADABLE
        assert not loader_gives_a_file(folder)


@pytest.mark.parametrize("error", [PermissionError(13, "Permission denied"), OSError(5, "Input/output error"),
                                   FileNotFoundError(2, "gone since it was listed")], ids=str)
@pytest.mark.parametrize("fails", ["open", "read"])
def test_a_file_that_cannot_be_opened_or_read_is_a_problem_and_never_an_error(tmp_path, monkeypatch, error,
                                                                              fails):
    folder = folder_with(tmp_path, "agency.md", "pricing.md")
    real_open = Path.open

    class Broken:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            raise error

    def broken_open(self, *args, **kwargs):
        if self.name != "pricing.md":
            return real_open(self, *args, **kwargs)
        if fails == "open":
            raise error
        return Broken()

    monkeypatch.setattr(Path, "open", broken_open)
    assert llm.context_problem(folder) == UNREADABLE
    assert not loader_gives_a_file(folder)


# --- step 3b-iv: the loader names the file, and what step 3b-i pinned here as a traceback is one line ---

@pytest.mark.parametrize("error, reason", [(PermissionError(13, "Permission denied"), "Permission denied"),
                                           (OSError("no reason given"), "OSError")], ids=["reason", "none"])
def test_the_loader_refuses_the_whole_folder_naming_the_file_and_the_reason_but_no_path(tmp_path, monkeypatch,
                                                                                        error, reason):
    folder = folder_with(tmp_path, "agency.md", "pricing.md")
    real_open = Path.open

    def broken_open(self, *args, **kwargs):
        if self.name == "pricing.md":
            raise error
        return real_open(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", broken_open)
    with pytest.raises(llm.ContextError) as caught:
        load_context(folder)
    refusal = caught.value
    assert isinstance(refusal, OSError)  # a caller that guards OSError is still guarded
    assert (refusal.filename, refusal.strerror) == ("pricing.md", reason)
    assert str(tmp_path) not in f"{refusal} {refusal!r}"
    assert refusal.__cause__ is None and refusal.__suppress_context__  # nor in a traceback


def test_a_context_file_that_cannot_be_opened_refuses_a_live_start_without_a_traceback(tmp_path, monkeypatch,
                                                                                       capsys):
    folder = one_file(tmp_path)
    real_open = Path.open
    monkeypatch.setattr(Path, "open", lambda self, *args, **kwargs: (
        refuse() if self.name == "pricing.md" else real_open(self, *args, **kwargs)))
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", fake_sounddevice_module())
    monkeypatch.setattr(ui.notch, "run_app", lambda **kwargs: pytest.fail("the window opened"))
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env")
    monkeypatch.setenv("ALFRED_DB_PATH", str(tmp_path / "alfred.db"))
    monkeypatch.setenv("ALFRED_CONTEXT_DIR", str(folder))
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    assert main_module.main([]) == 2
    assert capsys.readouterr().err.splitlines() == [
        "ALFRED: cannot read the context file pricing.md (Operation not permitted)"]
    assert llm.context_problem(folder) == UNREADABLE  # the word the tab has for the same folder


# --- steps 3b-ix, 3b-xviii: a *.md name that is a link is one of the folder's files if it leads nowhere ---

def link(path, target, **kwargs):
    """A symbolic link. Skips where this account may not make one (Windows without the right)."""
    try:
        path.symlink_to(target, **kwargs)
    except (OSError, NotImplementedError):
        pytest.skip("this account cannot make a symbolic link")


def to_nothing(folder):
    return folder / "gone.md"


def to_itself(folder):
    return folder / "services.md"


@pytest.mark.parametrize("beside", [(), ("pricing.md",)], ids=["alone", "beside a file that is read"])
@pytest.mark.parametrize("target", [to_nothing, to_itself])
def test_a_link_that_cannot_be_opened_is_a_file_that_cannot_be_read_and_the_loader_names_it(tmp_path, target,
                                                                                            beside):
    folder = folder_with(tmp_path, *beside)
    link(folder / "services.md", target(folder))
    assert llm.context_problem(folder) == UNREADABLE  # was "empty" alone, and no problem beside the file
    with pytest.raises(llm.ContextError) as caught:  # was {} alone, and part of the context beside the file
        load_context(folder)
    assert caught.value.filename == "services.md" and str(tmp_path) not in str(caught.value)


def test_a_link_to_a_file_is_read_as_that_file_under_the_name_of_the_link(tmp_path):
    folder = folder_with(tmp_path)
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "prices-2026.md").write_text(REAL, encoding="utf-8")
    link(folder / "pricing.md", tmp_path / "elsewhere" / "prices-2026.md")
    assert llm.context_problem(folder) is None and load_context(folder) == {"pricing.md": REAL}


def test_a_link_to_a_folder_is_no_file_as_a_sub_folder_named_like_one_is_not(tmp_path):
    folder = one_file(tmp_path)
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "pricing.md").write_text(REAL, encoding="utf-8")
    link(folder / "archive.md", tmp_path / "elsewhere", target_is_directory=True)
    assert llm.context_problem(folder) is None and load_context(folder) == {"pricing.md": REAL}


def test_a_link_to_a_pipe_is_no_file_as_a_pipe_named_like_one_is_not(tmp_path):
    if not hasattr(os, "mkfifo"):
        pytest.skip("no named pipes here")  # Windows
    folder = one_file(tmp_path)
    os.mkfifo(tmp_path / "pipe")
    os.mkfifo(folder / "notes.md")
    link(folder / "services.md", tmp_path / "pipe")
    # The listing alone is asked: were the link kept, opening it would wait for ever for a writer.
    assert llm._context_files(folder) == [folder / "pricing.md"]


# --- step 3b-xix: a *.md name that is listed and cannot be looked at is one of the folder's files ---

def test_a_folder_that_is_listed_and_not_entered_is_unreadable_not_empty_and_the_loader_names_the_file(
        tmp_path, lock):
    folder = one_file(tmp_path)
    lock(folder)  # skips where permissions stop nobody, and gives the folder back at the end
    folder.chmod(0o444)  # listed again, and still not entered: the name is seen, the file is not
    assert [p.name for p in folder.glob("*.md")] == ["pricing.md"]
    assert llm.context_problem(folder) == UNREADABLE  # was "empty": the sample would stand in
    with pytest.raises(llm.ContextError) as caught:  # was {}
        load_context(folder)
    assert caught.value.filename == "pricing.md" and str(tmp_path) not in str(caught.value)
