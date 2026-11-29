"""A toast on a panel that ends at the bottom of the screen takes its room from the open tab. The control
with the focus, often the very button that caused the toast, stays in view all the same, however it was
pressed and whether the window is the active one. A control the user had scrolled away from is left where
it is, and a panel that fits grows for the toast and scrolls nothing."""

import pytest
from PyQt6.QtCore import QRect, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QWidget

from tests.test_panel_fits_screen import LAPTOP, LONG, SHORT, needed, settle, shown_area
from tests.test_panel_keyboard import focus, in_view, open_on, press
from tests.test_tab_opens_at_focus import LEFT, at_top, tab_to
from ui.notch import TAB_COPILOT, TAB_DEALS, TAB_NEGOTIATION, TAB_PRIVACY, TOP_OFFSET

ERROR = "the transcription service did not answer"
CAUSES = [(TAB_COPILOT, "SaveDealBtn", "Space"), (TAB_COPILOT, "SaveDealBtn", "a click"),
          (TAB_COPILOT, "EstimateBtn", "Enter"), (TAB_NEGOTIATION, "CopyQuoteBtn", "Space"),
          (TAB_NEGOTIATION, "CopyQuoteBtn", "a click"), (TAB_DEALS, "CommitDealBtn", "Space"),
          (TAB_DEALS, "CommitDealBtn", "a click")]


@pytest.fixture
def window(make_notch, fake_session, fake_store):
    """A store, so that Save Deal says what it saved, and a session, whose errors are toasts."""
    return make_notch(session=fake_session, store=fake_store)


def focused(window, qapp, monkeypatch, tab, name, screen=SHORT):
    """The control `name` of `tab` with the focus on `screen`; returns it, the tab's area and its bar."""
    area = open_on(window, qapp, monkeypatch, screen, tab)
    control = window.findChild(QWidget, name)
    tab_to(window, control)
    assert in_view(area, control)
    return control, area, area.verticalScrollBar()


def showing(window) -> bool:
    return not window.view_expanded.toast.isHidden()


# ---- a capped panel: the control with the focus stays in view

@pytest.mark.parametrize("tab, name, how", CAUSES)
def test_a_toast_leaves_the_control_that_caused_it_in_view(window, qapp, monkeypatch, tab, name, how):
    control, area, bar = focused(window, qapp, monkeypatch, tab, name)
    room = area.viewport().height()
    if how == "a click":
        QTest.mouseClick(control, LEFT)
    else:
        press(window, Qt.Key.Key_Space if how == "Space" else Qt.Key.Key_Return)
    assert showing(window) and area.viewport().height() < room
    assert in_view(area, control)
    place = bar.value()
    settle(window, qapp)
    assert in_view(area, control) and bar.value() == place


@pytest.mark.parametrize("tab, name", [(TAB_PRIVACY, "BackToMeetingBtn"), (TAB_NEGOTIATION, "Lever_logo")])
@pytest.mark.parametrize("active", [True, False], ids=["the active window", "a window that is not"])
def test_a_toast_that_no_control_caused_leaves_the_one_with_the_focus_in_view(
        window, qapp, qtbot, monkeypatch, fake_session, tab, name, active):
    control, area, _ = focused(window, qapp, monkeypatch, tab, name)
    if not active:
        other = QWidget()
        qtbot.addWidget(other)
        other.show()
        other.activateWindow()
        qapp.processEvents()
    assert window.isActiveWindow() == active
    fake_session.emit("error", ERROR)
    settle(window, qapp)
    assert showing(window) and in_view(area, control)


@pytest.mark.parametrize("lines", ["one line", "two lines"])
def test_a_toast_that_takes_the_place_of_another_leaves_it_in_view_too(window, qapp, monkeypatch, lines):
    control, area, bar = focused(window, qapp, monkeypatch, TAB_COPILOT, "SaveDealBtn")
    start = bar.value()
    press(window, Qt.Key.Key_Space)
    room = area.viewport().height()
    window.show_toast("Cue copied to clipboard" if lines == "one line" else LONG[:140])
    settle(window, qapp)
    assert (area.viewport().height() < room) == (lines == "two lines")
    assert in_view(area, control)
    window.hide_toast()
    settle(window, qapp)
    assert bar.value() == start and in_view(area, control)


@pytest.mark.parametrize("tab, name, back",
                         [(TAB_COPILOT, "SaveDealBtn", True), (TAB_NEGOTIATION, "Lever_logo", False)],
                         ids=["a button at the bottom of its tab", "a control half way down"])
def test_toast_after_toast_does_not_move_the_tab_further_down(window, qapp, monkeypatch, tab, name, back):
    control, area, bar = focused(window, qapp, monkeypatch, tab, name)
    start, places = bar.value(), []
    for _ in range(5):
        window.show_toast("Cue copied to clipboard")
        settle(window, qapp)
        assert in_view(area, control)
        window.hide_toast()
        settle(window, qapp)
        places.append(bar.value())
    # The shorter range brings a tab at its end back by itself; one moved from further up stays there.
    assert places == [places[0]] * 5 and (places[0] == start) == back


# ---- and nothing else is scrolled

def test_a_toast_does_not_bring_back_a_control_the_user_scrolled_away_from(window, qapp, monkeypatch):
    control, area, bar = focused(window, qapp, monkeypatch, TAB_COPILOT, "SaveDealBtn")
    bar.setValue(0)
    qapp.processEvents()
    assert not in_view(area, control)
    window.show_toast("Cue copied to clipboard")
    settle(window, qapp)
    assert showing(window) and at_top(area)


@pytest.mark.parametrize("where", ["in the header", "nowhere"])
def test_a_toast_scrolls_nothing_when_the_focus_is_not_in_the_tab(window, qapp, monkeypatch, where):
    area = open_on(window, qapp, monkeypatch, SHORT)
    if where == "in the header":
        focus(window, window.view_expanded.close_btn)
    assert (window.focusWidget() is None) == (where == "nowhere")
    bar = area.verticalScrollBar()
    bar.setValue(40)
    window.show_toast("Cue copied to clipboard")
    settle(window, qapp)
    assert showing(window) and bar.value() == 40


def test_a_panel_that_fits_grows_for_the_toast_and_scrolls_nothing(window, qapp, monkeypatch):
    control, area, bar = focused(window, qapp, monkeypatch, TAB_COPILOT, "SaveDealBtn", LAPTOP)
    height = window.height()
    press(window, Qt.Key.Key_Space)
    assert showing(window) and at_top(area)
    settle(window, qapp)
    assert window.height() == height + window.view_expanded.toast.height()
    assert at_top(area) and in_view(area, control) and not bar.isVisible()


@pytest.mark.usefixtures("motion_on")
def test_a_panel_that_stops_fitting_with_the_toast_is_at_the_control_before_it_has_grown(window, qapp,
                                                                                        monkeypatch):
    open_on(window, qapp, monkeypatch, LAPTOP)
    nearly = QRect(0, 0, 1366, needed(window) + TOP_OFFSET + 10)  # room for less than a toast
    control, area, bar = focused(window, qapp, monkeypatch, TAB_COPILOT, "SaveDealBtn", nearly)
    window.reposition()
    settle(window, qapp)
    assert window.height() == needed(window) and not bar.isVisible()
    press(window, Qt.Key.Key_Space)
    places = [bar.value()]
    for ms in range(0, window.anim.duration(), 25):
        window.anim.setCurrentTime(ms)
        qapp.processEvents()
        places.append(bar.value())
    settle(window, qapp)
    assert window.height() == nearly.height() - TOP_OFFSET and bar.isVisible()
    assert places == [bar.value()] * len(places) and bar.value() > 0
    assert in_view(area, control)
