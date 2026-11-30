"""The Privacy tab names the one context folder that is read and says when it is the sample, with the
per-user folder as the place for the owner's own file where a file put there would be read: not when
ALFRED_CONTEXT_DIR chose the folder, which the card then says. A path of any length is shown whole inside
the card, the tab has the same Tab stops as before, and with no settings there is no card at all.
A folder that gives the model nothing is said in red, with the reason, before anything else: as the sample
folder when it is the sample and no variable named it, which is a damaged checkout and not the owner's,
and under it the per-user folder is named for the owner's own file as it was before the sample broke."""

import os
from pathlib import Path

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QAbstractButton, QLabel

import core.config
import ui.notch
from core.config import SAMPLE_CONTEXT_DIR, Settings, default_context_dir
from tests.test_panel_fits_screen import SHORT, needed, settle, shown_area
from tests.test_panel_keyboard import open_on, walk
from ui.notch import TAB_PRIVACY, TOP_OFFSET

VARIABLE = "ALFRED_CONTEXT_DIR"
SAMPLE_IN_USE = "Sample services and prices are in use."
READ_FROM = "Your context is read from:"
OWN_FILE = "Put your own .md file in:"
NEXT_START = "ALFRED reads it the next time it is opened."
NO_CONTEXT = "ALFRED has no context to advise from."
REASONS = {"missing": "This folder was not found when ALFRED was opened:",
           "empty": "This folder had no .md file when ALFRED was opened:",
           "unreadable": "This folder, or a file in it, could not be read when ALFRED was opened:"}
SAMPLE_REASONS = {  # the same three, of a sample that no variable named
    "missing": "The sample folder was not found when ALFRED was opened:",
    "empty": "The sample folder had no .md file when ALFRED was opened:",
    "unreadable": "The sample folder, or a file in it, could not be read when ALFRED was opened:",
}
NAMES = [f"folder{n:02d}" for n in range(20)]
LONG_PATHS = {  # plain strings of 120 characters, given to the tab itself: nothing is made or looked for
    "slashes": ("/" + "/".join(NAMES))[:120],
    "backslashes": ("C:\\" + "\\".join(NAMES))[:120],
    "one long name": "/" + "n" * 119,
}


@pytest.fixture
def opened(make_notch, qapp):
    """A real window with the Privacy tab open, built with the given settings or with none."""
    def build(settings=None):
        window = make_notch(settings=settings)
        return reopened(window, qapp)

    return build


def reopened(window, qapp):
    window.show_tab(TAB_PRIVACY)
    window.view_expanded.refresh_size()
    settle(window, qapp)
    return window


def reading(folder, by_variable=False, **more) -> Settings:
    """Settings as start-up builds them: `by_variable` when ALFRED_CONTEXT_DIR gave the folder."""
    return Settings(context_dir=Path(folder), context_dir_from_variable=by_variable, **more)


def real(folder) -> Path:
    """The folder on disk with one context file in it: it gives the model something."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "pricing.md").write_text("Agency floor is 31000 dollars.", encoding="utf-8")
    return folder


def per_user(tmp_path) -> Path:
    return default_context_dir()


def another(tmp_path) -> Path:
    return tmp_path / "agency"


def signal(window) -> str:
    return window.privacy.context_status.property("signal")


def shown(line) -> str:
    """The text as it is read: the places where a path may wrap are not characters."""
    return line.text().replace("\u200b", "")


def lines(window) -> tuple[str, str]:
    privacy = window.privacy
    assert privacy.context_card.isVisible()
    return shown(privacy.context_status), shown(privacy.context_where)


def whole(line) -> bool:
    """No word wider than the label and no line below it: nothing of the text is cut off."""
    return (line.minimumSizeHint().width() <= line.width()
            and line.heightForWidth(line.width()) <= line.height())


# ---- no settings: the demo, and most tests

def test_without_settings_the_tab_is_pixel_for_pixel_the_tab_without_the_card(opened, qapp):
    window = opened()
    card = window.privacy.context_card
    assert card.isHidden()
    with_card, height = window.grab().toImage(), window.height()
    card.setParent(None)  # the tab as it was before the card existed
    card.deleteLater()
    reopened(window, qapp)
    assert window.height() == height
    assert window.grab().toImage() == with_card


# ---- the four states

@pytest.mark.parametrize("settings", [Settings, lambda: reading(SAMPLE_CONTEXT_DIR)],
                         ids=["nothing in the per-user folder", "the sample given by hand"])
def test_the_sample_in_use_is_said_and_the_per_user_folder_is_named_for_the_real_file(opened, settings):
    window = opened(settings())
    assert lines(window) == (
        SAMPLE_IN_USE, f"Put your own .md file in:\n{default_context_dir()}\n{NEXT_START}")
    assert signal(window) == "amber"


def test_the_sample_the_variable_named_is_said_and_the_per_user_folder_is_not_offered(opened):
    window = opened(reading(SAMPLE_CONTEXT_DIR, by_variable=True))
    assert lines(window) == (
        SAMPLE_IN_USE, f"Set by {VARIABLE}. Point it at the folder with your own .md file. {NEXT_START}")
    assert signal(window) == "amber" and whole(window.privacy.context_where)
    for folder in (default_context_dir(), SAMPLE_CONTEXT_DIR):
        assert str(folder) not in tab_text(window)


FOLDERS = pytest.mark.parametrize("where", [per_user, another],
                                  ids=["the per-user folder itself", "another folder"])


@FOLDERS
def test_a_folder_the_variable_named_is_shown_with_the_variable(opened, tmp_path, where):
    folder = real(where(tmp_path))
    window = opened(reading(folder, by_variable=True))
    assert lines(window) == (READ_FROM, f"{folder}\nSet by {VARIABLE}.")
    assert signal(window) == "neutral"


@FOLDERS
def test_a_folder_in_use_without_the_variable_is_shown_alone(opened, tmp_path, where):
    folder = real(where(tmp_path))
    window = opened(reading(folder))
    assert lines(window) == (READ_FROM, str(folder))
    assert signal(window) == "neutral"


# ---- a folder that gives the model nothing: said first, in red, with the reason and the folder

@pytest.fixture
def lock():
    """Takes every permission from a path for one test. Skips where that stops nobody (Windows, root)."""
    locked = []

    def take(path):
        locked.append((path, path.stat().st_mode))
        path.chmod(0)
        if os.access(path, os.R_OK):
            pytest.skip("this account can read it anyway")

    yield take
    for path, mode in locked:
        path.chmod(mode)  # so pytest can clean up


def no_such_folder(folder, lock):
    pass


def a_folder_with_no_markdown_file(folder, lock):
    folder.mkdir()
    (folder / "pricing.txt").write_text("Agency floor is 31000 dollars.", encoding="utf-8")


def a_folder_this_account_may_not_read(folder, lock):
    lock(real(folder))


@pytest.mark.parametrize("arrange, word", [
    (no_such_folder, "missing"), (a_folder_with_no_markdown_file, "empty"),
    (a_folder_this_account_may_not_read, "unreadable")], ids=lambda value: getattr(value, "__name__", None))
@pytest.mark.parametrize("by_variable", [True, False], ids=["named by the variable", "not by the variable"])
def test_a_folder_that_gives_the_model_nothing_is_said_in_red_with_the_reason_and_the_folder(
        opened, tmp_path, lock, arrange, word, by_variable):
    folder = another(tmp_path)
    arrange(folder, lock)
    window = opened(reading(folder, by_variable))
    assert lines(window) == (
        NO_CONTEXT, f"{REASONS[word]}\n{folder}" + (f"\nSet by {VARIABLE}." if by_variable else ""))
    assert signal(window) == "red" and whole(window.privacy.context_where)
    assert len(set(REASONS.values())) == 3


@pytest.mark.parametrize("by_variable", [True, False], ids=["named by the variable", "the fallback"])
def test_a_sample_that_gives_the_model_nothing_is_said_in_red_and_not_as_the_sample(
        opened, make_notch, qapp, by_variable):
    window = make_notch()
    window.privacy.show_context(SAMPLE_CONTEXT_DIR, True, by_variable, "/a/per-user/folder", "empty")
    reopened(window, qapp)
    if by_variable:  # the variable is what to check: a file in the per-user folder would not be read
        where = f"{REASONS['empty']}\n{SAMPLE_CONTEXT_DIR}\nSet by {VARIABLE}."
    else:  # a file put in the per-user folder is read at the next start, as before the sample broke
        where = (f"{SAMPLE_REASONS['empty']}\n{SAMPLE_CONTEXT_DIR}\n"
                 f"{OWN_FILE}\n/a/per-user/folder\n{NEXT_START}")
    assert lines(window) == (NO_CONTEXT, where)
    assert signal(window) == "red"


@pytest.mark.parametrize("arrange, word", [
    (no_such_folder, "missing"), (a_folder_with_no_markdown_file, "empty"),
    (a_folder_this_account_may_not_read, "unreadable")], ids=lambda value: getattr(value, "__name__", None))
def test_a_broken_sample_that_no_variable_named_is_called_the_sample_folder(
        opened, tmp_path, monkeypatch, lock, arrange, word):
    """As the printed refusal calls it: a damaged checkout, not a folder the owner filled. The remedy
    follows: a file put in the per-user folder is read at the next start."""
    folder = another(tmp_path)  # stands in for the repository's folder, which is not touched
    monkeypatch.setattr(core.config, "SAMPLE_CONTEXT_DIR", folder)
    arrange(folder, lock)
    settings = reading(folder)
    assert settings.context_is_sample is True
    window = opened(settings)
    assert lines(window) == (
        NO_CONTEXT, f"{SAMPLE_REASONS[word]}\n{folder}\n{OWN_FILE}\n{default_context_dir()}\n{NEXT_START}")
    assert signal(window) == "red" and whole(window.privacy.context_where)


def test_a_broken_sample_ends_at_its_path_where_there_is_no_per_user_folder_to_name(make_notch, qapp):
    """An account with no home folder: the window gives no folder, and none is made up."""
    window = make_notch()
    window.privacy.show_context(SAMPLE_CONTEXT_DIR, True, False, None, "missing")
    reopened(window, qapp)
    assert lines(window) == (NO_CONTEXT, f"{SAMPLE_REASONS['missing']}\n{SAMPLE_CONTEXT_DIR}")
    assert signal(window) == "red" and "None" not in tab_text(window)


def test_nothing_is_added_under_a_folder_that_is_not_the_sample(make_notch, qapp):
    """By hand: the window never gives the per-user folder for a folder that is not the sample."""
    window = make_notch()
    window.privacy.show_context("/an/agency/folder", False, False, "/a/per-user/folder", "empty")
    reopened(window, qapp)
    assert lines(window) == (NO_CONTEXT, f"{REASONS['empty']}\n/an/agency/folder")
    assert signal(window) == "red"


def test_the_folder_is_asked_about_once_when_the_window_is_built_and_never_without_settings(
        opened, qapp, monkeypatch, tmp_path):
    asked = []

    def problem(folder):
        asked.append(folder)
        return "empty"

    monkeypatch.setattr(ui.notch, "context_problem", problem)
    assert opened().privacy.context_card.isHidden() and asked == []
    folder = real(another(tmp_path))
    window = opened(reading(folder))
    window.collapse()
    reopened(window, qapp)  # opening the tab again asks nothing
    assert asked == [folder]
    assert lines(window)[0] == NO_CONTEXT and signal(window) == "red"  # the answer is what the card shows


# ---- a path is one long word

LONG_STATES = {  # what show_context() is given after the path
    "in use": lambda path: (path, False, True),
    "the place for the real file": lambda path: (SAMPLE_CONTEXT_DIR, True, False, path),
    "giving the model nothing": lambda path: (path, False, True, None, "unreadable"),
    "the place for the real file under a broken sample": lambda path: (
        SAMPLE_CONTEXT_DIR, True, False, path, "unreadable"),
}


@pytest.mark.parametrize("path", LONG_PATHS.values(), ids=LONG_PATHS)
@pytest.mark.parametrize("state", LONG_STATES)
def test_a_long_path_is_shown_whole_and_the_panel_keeps_its_width(opened, make_notch, qapp, path, state):
    assert len(path) == 120
    plain = opened()
    window = make_notch()
    window.privacy.show_context(*LONG_STATES[state](path))
    reopened(window, qapp)
    privacy, where = window.privacy, window.privacy.context_where
    assert path in lines(window)[1]
    assert whole(where) and whole(privacy.context_status)
    assert (window.width(), privacy.width()) == (plain.width(), plain.privacy.width())
    card = privacy.context_card
    audio, share = privacy.mute_btn.parentWidget(), privacy.share_toggle.parentWidget()
    assert audio.geometry().bottom() < card.y() and card.geometry().bottom() < share.y()
    assert (card.x(), card.width()) == (share.x(), share.width())
    assert window.height() > plain.height()  # the lines are added to the tab, not taken from it


# ---- the keyboard and the screen

def test_the_lines_take_no_focus_and_the_tab_order_is_what_it_was(make_notch, qapp, monkeypatch, tmp_path):
    window = make_notch(settings=reading(real(another(tmp_path))))
    open_on(window, qapp, monkeypatch, SHORT, TAB_PRIVACY)
    privacy = window.privacy
    for line in (privacy.context_status, privacy.context_where):
        assert line.focusPolicy() == Qt.FocusPolicy.NoFocus
        assert not line.textInteractionFlags() & Qt.TextInteractionFlag.TextSelectableByMouse
    assert walk(window, privacy.mute_btn) == ["ScreenShareToggle", "BackToMeetingBtn"]


def test_the_taller_tab_still_ends_at_the_screen_and_scrolls(make_notch, qapp, monkeypatch):
    window = make_notch()
    window.privacy.show_context(LONG_PATHS["backslashes"], False, True)
    area = open_on(window, qapp, monkeypatch, SHORT, TAB_PRIVACY)
    assert needed(window) > SHORT.height() and LONG_PATHS["backslashes"] in lines(window)[1]
    assert window.geometry().bottom() <= SHORT.bottom() and window.y() == SHORT.y() + TOP_OFFSET
    assert area is shown_area(window) and area.verticalScrollBar().maximum() > 0
    assert window.privacy.width() == area.viewport().width() and whole(window.privacy.context_where)


# ---- the home folder: asked for only to name the per-user folder, and an account may have none

def tab_text(window) -> str:
    """Every word on the Privacy tab, the buttons' too."""
    return "\n".join(shown(widget) for kind in (QLabel, QAbstractButton)
                     for widget in window.privacy.findChildren(kind))


def without_a_home(monkeypatch, tmp_path, folder, by_variable=False, error=RuntimeError) -> Settings:
    def home(cls):
        raise error("Could not determine home directory.")

    monkeypatch.setattr(Path, "home", classmethod(home))
    with pytest.raises(error):
        default_context_dir()
    return reading(folder, by_variable, db_path=tmp_path / "alfred.db")


def test_with_no_home_folder_the_window_opens_and_names_the_folder_the_variable_set(
        opened, monkeypatch, tmp_path):
    folder = real(another(tmp_path))
    window = opened(without_a_home(monkeypatch, tmp_path, folder, by_variable=True))
    assert lines(window) == (READ_FROM, f"{folder}\nSet by {VARIABLE}.")
    assert "None" not in tab_text(window)


def test_with_no_home_folder_the_sample_in_use_points_to_the_variable_and_names_no_folder(
        opened, monkeypatch, tmp_path):
    window = opened(without_a_home(monkeypatch, tmp_path, SAMPLE_CONTEXT_DIR))
    assert lines(window) == (
        SAMPLE_IN_USE, f"Set {VARIABLE} to the folder with your own .md file. {NEXT_START}")
    assert signal(window) == "amber" and whole(window.privacy.context_where)
    assert "None" not in tab_text(window) and str(SAMPLE_CONTEXT_DIR) not in tab_text(window)


@pytest.mark.parametrize(
    "where, by_variable", [(lambda tmp_path: SAMPLE_CONTEXT_DIR, True), (another, True), (another, False)],
    ids=["the sample by the variable", "a folder by the variable", "a folder by hand"])
def test_the_home_folder_is_not_asked_for_where_the_per_user_folder_is_not_shown(
        opened, monkeypatch, tmp_path, where, by_variable):
    folder = where(tmp_path)
    if folder != SAMPLE_CONTEXT_DIR:
        real(folder)
    settings = without_a_home(monkeypatch, tmp_path, folder, by_variable, error=ZeroDivisionError)
    assert opened(settings).privacy.context_card.isVisible()


def test_an_error_that_is_not_a_missing_home_folder_is_not_swallowed(make_notch, monkeypatch, tmp_path):
    settings = without_a_home(monkeypatch, tmp_path, SAMPLE_CONTEXT_DIR, error=ZeroDivisionError)
    with pytest.raises(ZeroDivisionError):
        make_notch(settings=settings)
