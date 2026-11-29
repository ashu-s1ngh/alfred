"""The notch follows the screen: a new resolution, monitor or primary screen re-centres it at once.

A screen that becomes shorter takes its room from the open tab, as a toast does, and through no act of
the user: the control with the focus stays in view if it was in view, also when the panel was still
opening. One the user had scrolled away from is left where it is."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QPropertyAnimation, QRect
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QWidget

from tests.test_panel_fits_screen import DESKTOP, LAPTOP, bottom
from tests.test_panel_keyboard import focus, in_view, open_on, press_toggle
from tests.test_tab_opens_at_focus import LEFT, at_top, tab_to
from ui.notch import TAB_COPILOT, TAB_NEGOTIATION, TOP_OFFSET

RUNNING = QPropertyAnimation.State.Running
SECOND_MONITOR = QRect(1920, 40, 1280, 720)
SIGNALS = ["primaryScreenChanged", "screenAdded", "screenRemoved", "availableGeometryChanged"]
STATES = ["collapsed", "expanded"]
TALL, LESS = QRect(0, 0, 1366, 520), QRect(0, 0, 1366, 420)  # both too short for a tab; LESS by 100


@pytest.fixture
def screen(qapp):
    """The real offscreen screen, fetched before a test replaces `QApplication.primaryScreen`."""
    return qapp.primaryScreen()


def emit(qapp, screen, signal):
    """What Qt does on a screen change; PyQt lets a test emit these built-in signals itself."""
    if signal == "availableGeometryChanged":
        screen.availableGeometryChanged.emit(QRect(0, 0, 640, 480))
    else:
        getattr(qapp, signal).emit(screen)


def set_primary_screen(monkeypatch, area):
    fake = None if area is None else SimpleNamespace(availableGeometry=lambda: QRect(area))
    monkeypatch.setattr(QApplication, "primaryScreen", staticmethod(lambda: fake))


def settle(window, state):
    """Put the window in `state` and at rest, as if the opening animation had played out."""
    if state == "expanded":
        window.toggle_expand()
        window.anim.setCurrentTime(window.anim.duration())
    assert window.current_state == state and window.anim.state() != RUNNING
    assert window.geometry() == window._target_rect(state)


def displace(window):
    window.move(window.x() + 37, window.y() + 300)
    assert window.geometry() != window._target_rect(window.current_state)
    return window.geometry()


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("signal", SIGNALS)
def test_each_screen_signal_recentres_a_displaced_window(notch, qapp, screen, signal):
    home = notch.geometry()
    displace(notch)
    emit(qapp, screen, signal)
    assert notch.geometry() == home == notch._target_rect("collapsed")
    assert notch.anim.state() != RUNNING  # moved at once, not animated


@pytest.mark.parametrize("state", STATES)
@pytest.mark.parametrize("signal", SIGNALS)
def test_window_moves_to_the_new_screen_area_and_keeps_its_size(notch, qapp, screen, monkeypatch, signal, state):
    settle(notch, state)
    width, height = notch.width(), notch.height()
    set_primary_screen(monkeypatch, SECOND_MONITOR)
    emit(qapp, screen, signal)
    assert notch.geometry() == QRect(1920 + (1280 - width) // 2, 40 + TOP_OFFSET, width, height)
    assert notch.current_state == state


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("area", [None, SECOND_MONITOR], ids=["same screen", "new screen"])
def test_a_running_expand_animation_is_cut_short(notch, qapp, screen, monkeypatch, area):
    notch.toggle_expand()
    assert notch.anim.state() == RUNNING
    if area is not None:
        set_primary_screen(monkeypatch, area)
    emit(qapp, screen, "primaryScreenChanged")
    assert notch.anim.state() != RUNNING
    assert notch.geometry() == notch._target_rect("expanded")
    area = area or screen.availableGeometry()
    assert notch.x() == area.x() + (area.width() - notch.width()) // 2


@pytest.mark.parametrize("signal", SIGNALS)
def test_without_a_screen_nothing_moves_or_raises(notch, qapp, screen, monkeypatch, signal):
    displaced = displace(notch)
    set_primary_screen(monkeypatch, None)
    emit(qapp, screen, signal)
    notch.reposition()  # called directly, so an error would surface right here
    assert notch.geometry() == displaced


def test_a_screen_added_later_is_watched(notch):
    home, slots = notch.geometry(), []
    added = SimpleNamespace(availableGeometryChanged=SimpleNamespace(connect=slots.append))
    displace(notch)
    notch._on_screen_added(added)
    assert notch.geometry() == home and len(slots) == 1
    displace(notch)
    slots[0](QRect(0, 0, 640, 480))  # the new monitor changes its resolution
    assert notch.geometry() == home


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("state", STATES)
@pytest.mark.parametrize("signal", SIGNALS)
def test_a_window_already_in_place_is_left_alone(notch, qapp, screen, signal, state):
    settle(notch, state)
    home = notch.geometry()
    emit(qapp, screen, signal)
    assert notch.geometry() == home and notch.anim.state() != RUNNING


@pytest.mark.parametrize("signal", SIGNALS)
def test_screen_signals_after_shutdown_do_not_move_the_window(notch, qapp, screen, signal):
    notch.shutdown()
    displaced = displace(notch)
    emit(qapp, screen, signal)
    assert notch.geometry() == displaced


@pytest.mark.parametrize("signal", SIGNALS[:3])
def test_shutdown_disconnects_the_application_signals(notch, qapp, screen, monkeypatch, signal):
    calls = []
    monkeypatch.setattr(notch, "reposition", lambda: calls.append(signal))
    emit(qapp, screen, signal)
    assert calls == [signal]
    notch.shutdown()
    emit(qapp, screen, signal)
    assert calls == [signal]  # the application outlives the window, so nothing may stay connected


def test_shutdown_twice_is_safe_and_reposition_then_does_nothing(notch):
    notch.shutdown()
    notch.shutdown()
    displaced = displace(notch)
    notch.reposition()
    notch._on_screen_change()
    assert notch.geometry() == displaced


# ---- a screen that becomes shorter: the control with the focus stays in view, as under a toast

@pytest.fixture
def window(make_notch, fake_session):
    """A session, so that Start/Stop Listening is the first control of its tab."""
    return make_notch(session=fake_session)


def focused(window, qapp, monkeypatch, name="SaveDealBtn", tab=TAB_COPILOT, area=TALL):
    """The control `name` of `tab` with the focus and in view on the screen `area`; returns it, the
    tab's scroll area and its bar."""
    port = open_on(window, qapp, monkeypatch, area, tab)
    control = window.findChild(QWidget, name)
    tab_to(window, control)
    assert in_view(port, control)
    return control, port, port.verticalScrollBar()


def change(qapp, screen, monkeypatch, area, signal="availableGeometryChanged"):
    set_primary_screen(monkeypatch, area)
    emit(qapp, screen, signal)


def fitted(window, area) -> bool:
    """At rest in the place the screen `area` gives an open panel: as tall as its room, or its content."""
    return (window.anim.state() != RUNNING and window.geometry() == window._target_rect("expanded")
            and window.geometry().bottom() <= area.bottom() and window.y() == area.y() + TOP_OFFSET)


@pytest.mark.parametrize("signal", SIGNALS)
@pytest.mark.parametrize("name, tab", [("SaveDealBtn", TAB_COPILOT), ("CopyQuoteBtn", TAB_NEGOTIATION),
                                       ("Lever_logo", TAB_NEGOTIATION)])
def test_a_screen_that_becomes_shorter_leaves_the_control_with_the_focus_in_view(
        window, qapp, screen, monkeypatch, signal, name, tab):
    control, port, bar = focused(window, qapp, monkeypatch, name, tab)
    place = bar.value()
    change(qapp, screen, monkeypatch, LESS, signal)
    assert fitted(window, LESS) and window.height() == LESS.height() - TOP_OFFSET
    assert in_view(port, control) and bar.value() > place


def test_the_first_pixel_that_would_cut_the_control_scrolls_the_tab(window, qapp, screen, monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch)
    room = bottom(port.viewport()) - bottom(control)
    assert 0 < room <= 50  # Qt leaves at most 50 pixels below a control it brings into view
    for less, moved in ((room, 0), (room + 1, 1)):
        place = bar.value()
        change(qapp, screen, monkeypatch, TALL.adjusted(0, 0, 0, -less))
        assert in_view(port, control) and bar.value() - place >= moved
        if not moved:
            assert bar.value() == place and bottom(port.viewport()) == bottom(control)


def test_a_panel_that_fitted_and_no_longer_does_is_scrolled_to_the_control_with_the_focus(
        window, qapp, screen, monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch, area=LAPTOP)
    assert at_top(port) and not bar.isVisible()
    change(qapp, screen, monkeypatch, LESS)
    assert fitted(window, LESS) and in_view(port, control) and bar.value() > 0


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("at", [0.05, 0.5, 0.95], ids=["just begun", "half open", "nearly open"])
def test_a_screen_that_becomes_shorter_during_an_opening_from_the_keyboard_leaves_the_focus_in_view(
        window, qapp, screen, monkeypatch, at):
    control, port, bar = focused(window, qapp, monkeypatch)
    press_toggle(window)
    window.anim.setCurrentTime(window.anim.duration())
    press_toggle(window)  # the tab is put at the control for the size the opening is to end at
    window.anim.setCurrentTime(int(window.anim.duration() * at))
    qapp.processEvents()
    assert window.anim.state() == RUNNING and window.height() < TALL.height() - TOP_OFFSET
    change(qapp, screen, monkeypatch, LESS)
    assert fitted(window, LESS) and window.focusWidget() is control
    assert in_view(port, control)


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("opening", [True, False], ids=["while it opens", "when it is open"])
def test_a_panel_the_mouse_opened_at_its_top_is_not_scrolled_to_a_focus_below_the_view(
        window, qapp, screen, monkeypatch, opening):
    control, port, bar = focused(window, qapp, monkeypatch, "CopyQuoteBtn", TAB_NEGOTIATION)
    press_toggle(window)
    window.anim.setCurrentTime(window.anim.duration())
    QTest.mouseClick(window.view_collapsed, LEFT)
    window.anim.setCurrentTime(window.anim.duration() // (2 if opening else 1))
    qapp.processEvents()
    assert (window.anim.state() == RUNNING) == opening and window.focusWidget() is control
    change(qapp, screen, monkeypatch, LESS)
    assert fitted(window, LESS) and at_top(port) and not in_view(port, control)


def test_a_screen_change_does_not_bring_back_a_control_the_user_scrolled_away_from(window, qapp, screen,
                                                                                  monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch, "CopyQuoteBtn", TAB_NEGOTIATION)
    bar.setValue(0)
    assert not in_view(port, control)
    change(qapp, screen, monkeypatch, LESS)
    assert fitted(window, LESS) and bar.value() == 0 and window.focusWidget() is control


@pytest.mark.parametrize("where", ["the header", "the tab bar", "the pill"])
def test_a_screen_change_scrolls_nothing_when_the_focus_is_not_in_the_tab(window, qapp, screen, monkeypatch,
                                                                         where):
    control, port, bar = focused(window, qapp, monkeypatch, "CopyQuoteBtn", TAB_NEGOTIATION)
    place = bar.value()
    if where == "the pill":
        press_toggle(window)
        window.anim.setCurrentTime(window.anim.duration())
        assert window.current_state == "collapsed" and window.focusWidget() is window.view_collapsed
    else:
        view = window.view_expanded
        focus(window, view.close_btn if where == "the header" else view.tab_buttons[TAB_NEGOTIATION])
    change(qapp, screen, monkeypatch, LESS)
    assert window.geometry() == window._target_rect(window.current_state)
    assert bar.value() == place > 0


def test_a_panel_that_fits_both_screens_is_not_scrolled(window, qapp, screen, monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch, area=DESKTOP)
    height = window.height()
    change(qapp, screen, monkeypatch, LAPTOP)
    assert fitted(window, LAPTOP) and window.height() == height
    assert at_top(port) and in_view(port, control) and not bar.isVisible()


def test_a_screen_that_becomes_taller_keeps_the_place_as_far_as_the_tab_still_scrolls(window, qapp, screen,
                                                                                     monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch, "CopyQuoteBtn", TAB_NEGOTIATION)
    place = bar.value()
    assert place == bar.maximum() > 40
    change(qapp, screen, monkeypatch, TALL.adjusted(0, 0, 0, 40))  # Qt keeps the value inside the range
    assert bar.value() == bar.maximum() == place - 40 and in_view(port, control)
    change(qapp, screen, monkeypatch, DESKTOP)
    assert fitted(window, DESKTOP) and at_top(port) and in_view(port, control) and not bar.isVisible()


def test_a_later_screen_change_asks_where_the_panel_is_now_and_not_where_its_opening_ended(
        window, qapp, screen, monkeypatch):
    control, port, bar = focused(window, qapp, monkeypatch, area=LESS)
    opened_at = window.geometry()
    change(qapp, screen, monkeypatch, DESKTOP)
    assert fitted(window, DESKTOP) and window.geometry() != opened_at and in_view(port, control)
    change(qapp, screen, monkeypatch, TALL)
    assert fitted(window, TALL) and in_view(port, control) and bar.value() > 0
