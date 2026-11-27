"""The notch follows the screen: a new resolution, monitor or primary screen re-centres it at once."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QPropertyAnimation, QRect
from PyQt6.QtWidgets import QApplication

from ui.notch import TOP_OFFSET

RUNNING = QPropertyAnimation.State.Running
SECOND_MONITOR = QRect(1920, 40, 1280, 720)
SIGNALS = ["primaryScreenChanged", "screenAdded", "screenRemoved", "availableGeometryChanged"]
STATES = ["collapsed", "expanded"]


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
