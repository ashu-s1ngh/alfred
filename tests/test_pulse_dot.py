"""The collapsed pill's dot pulses while the session is listening, and only then."""

import pytest
from PyQt6.QtCore import QEvent, QObject, QPropertyAnimation
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QApplication, QPushButton, QWidget

from ui import theme
from ui.notch import PULSE_MIN_OPACITY, PULSE_MS

RUNNING = QPropertyAnimation.State.Running
STEADY_STATES = ["muted", "idle", "stopping", "stopped", "error", "something-new"]


def pulsing(window):
    return window.view_collapsed.pulse.state() == RUNNING


def opacity(window):
    return window.view_collapsed.dot.opacity


def drawn_colour(window):
    """The colour at the dot's centre as drawn on the pill, so tone and fade are checked in pixels."""
    pill = window.view_collapsed
    image, centre = pill.grab().toImage(), pill.dot.geometry().center()
    ratio = image.devicePixelRatio()
    return image.pixelColor(int(centre.x() * ratio), int(centre.y() * ratio))


@pytest.mark.usefixtures("motion_on")
def test_dot_pulses_while_listening(wired_notch):
    pill = wired_notch.view_collapsed
    assert pill.dot is wired_notch.findChild(QWidget, "PillDot")
    assert pulsing(wired_notch)  # the fake session starts out listening
    assert pill.pulse.loopCount() == -1 and pill.pulse.duration() == PULSE_MS


@pytest.mark.usefixtures("motion_on")
def test_pulse_fades_to_the_minimum_and_back(wired_notch):
    pulse = wired_notch.view_collapsed.pulse
    pulse.pause()  # hold the clock so each point of the cycle can be read
    seen = []
    for ms in (0, PULSE_MS // 4, PULSE_MS // 2, 3 * PULSE_MS // 4):
        pulse.setCurrentTime(ms)
        seen.append(opacity(wired_notch))
    middle = (1 + PULSE_MIN_OPACITY) / 2
    assert seen == pytest.approx([1.0, middle, PULSE_MIN_OPACITY, middle], abs=0.01)


@pytest.mark.usefixtures("motion_on")
def test_pulse_is_visible_in_the_drawn_pill(wired_notch):
    pulse = wired_notch.view_collapsed.pulse
    full, background = QColor(theme.EMERALD).green(), QColor(theme.PILL).green()
    pulse.pause()
    pulse.setCurrentTime(PULSE_MS // 2)
    QApplication.processEvents()  # a real paint mid-fade must not leave anything stale behind
    assert drawn_colour(wired_notch).green() == pytest.approx((full + background) / 2, abs=3)
    pulse.setCurrentTime(0)
    assert drawn_colour(wired_notch) == QColor(theme.EMERALD)


class PaintCounter(QObject):
    count = 0

    def eventFilter(self, watched, event):
        self.count += event.type() == QEvent.Type.Paint
        return False


@pytest.mark.parametrize("change", [lambda dot: setattr(dot, "opacity", 0.7), lambda dot: dot.set_tone("red")],
                         ids=["opacity", "tone"])
def test_a_new_opacity_or_tone_repaints_the_dot_on_screen(wired_notch, qtbot, change):
    dot = wired_notch.view_collapsed.dot
    wired_notch.view_collapsed.pulse.pause()
    QApplication.processEvents()  # the first paint of the freshly shown window
    paints = PaintCounter(dot)
    dot.installEventFilter(paints)
    change(dot)
    qtbot.waitUntil(lambda: paints.count > 0, timeout=2000)


@pytest.mark.parametrize("state, colour", [("listening", theme.EMERALD), ("muted", theme.AMBER),
                                           ("error", theme.RED), ("stopped", theme.MUTED)])
def test_dot_is_drawn_in_the_colour_of_the_state(wired_notch, fake_session, state, colour):
    fake_session.emit("state", state)
    wired_notch.view_collapsed.pulse.stop()
    wired_notch.view_collapsed.dot.opacity = 1.0
    assert drawn_colour(wired_notch) == QColor(colour)


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("state", STEADY_STATES)
def test_dot_is_steady_in_every_other_state(wired_notch, fake_session, qtbot, state):
    pulse = wired_notch.view_collapsed.pulse
    pulse.pause()
    pulse.setCurrentTime(PULSE_MS // 2)  # mid-fade, so a stop must also restore full opacity
    fake_session.emit("state", state)
    qtbot.waitUntil(lambda: not pulsing(wired_notch), timeout=2000)
    assert opacity(wired_notch) == 1.0
    fake_session.emit("state", "listening")
    qtbot.waitUntil(lambda: pulsing(wired_notch), timeout=2000)


@pytest.mark.usefixtures("motion_on")
def test_a_repeated_listening_state_does_not_restart_the_pulse(wired_notch, fake_session, qtbot):
    pulse = wired_notch.view_collapsed.pulse
    pulse.pause()
    pulse.setCurrentTime(PULSE_MS // 2)
    with qtbot.waitSignal(wired_notch.bridge.state, timeout=2000):
        fake_session.emit("state", "listening")
    assert pulse.currentLoopTime() == PULSE_MS // 2


@pytest.mark.usefixtures("motion_on")
def test_dot_is_steady_without_a_session(notch):
    assert not pulsing(notch) and opacity(notch) == 1.0
    mute = notch.findChild(QPushButton, "MuteBtn")
    mute.click()
    mute.click()
    assert not pulsing(notch)


@pytest.mark.usefixtures("motion_on")
def test_pulse_runs_only_while_the_pill_is_on_screen(wired_notch):
    wired_notch.toggle_expand()
    assert not pulsing(wired_notch) and opacity(wired_notch) == 1.0
    wired_notch.collapse()
    assert pulsing(wired_notch)
    wired_notch.hide()
    assert not pulsing(wired_notch)
    wired_notch.show()
    assert pulsing(wired_notch)


@pytest.mark.usefixtures("motion_on")
def test_state_change_while_expanded_is_applied_on_collapse(wired_notch, fake_session, qtbot):
    wired_notch.toggle_expand()
    with qtbot.waitSignal(wired_notch.bridge.state, timeout=2000):
        fake_session.emit("state", "muted")
    wired_notch.collapse()
    assert not pulsing(wired_notch)


@pytest.mark.usefixtures("motion_on")
def test_shutdown_stops_the_pulse_for_good(wired_notch):
    wired_notch.shutdown()
    assert not pulsing(wired_notch) and opacity(wired_notch) == 1.0
    wired_notch.hide()
    wired_notch.show()
    wired_notch._show_session_state("listening")  # a state event that was already queued at quit
    assert not pulsing(wired_notch)
