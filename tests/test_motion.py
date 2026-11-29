"""Every animation starts through `ui.motion`, the one place where motion is turned off.

The suite runs with motion off (`motion_off` in tests/conftest.py): what would move is at its end the
moment it is asked for, so a pixel check never lands half way. A test about motion asks for `motion_on`.
Without an override motion follows the system's reduce-motion setting, also while the app runs.
A window that ends leaves no animation running under it, whichever step added the animation.
"""

import gc
import weakref
from types import SimpleNamespace

import pytest
from PyQt6.QtCore import (
    QAbstractAnimation, QEasingCurve, QObject, QPropertyAnimation, QRect, Qt, QVariantAnimation,
)
from PyQt6.QtGui import QAccessibilityHints, QGuiApplication, QStyleHints
from PyQt6.QtWidgets import QApplication

from tests.fakes import run_python
from tests.test_close_quits import OS_REQUESTS
from ui import motion
from ui.notch import BASE_SIZES, PULSE_MIN_OPACITY, SHADOW_PAD, NotchWindow

RUNNING, STOPPED = QAbstractAnimation.State.Running, QAbstractAnimation.State.Stopped
FORWARD, BACKWARD = QAbstractAnimation.Direction.Forward, QAbstractAnimation.Direction.Backward
Easing = QEasingCurve.Type
DESKTOP = QRect(0, 0, 2560, 1400)  # room below the open panel, so the opening keeps its bounce
FROM, TO, ELSEWHERE = 1.0, 0.25, 0.5
REDUCED, NO_PREFERENCE = Qt.MotionPreference.ReducedMotion, Qt.MotionPreference.NoPreference


class System:
    """What the system asks for, said by the application's own hint object and its own signal.

    Only the answer of `motionPreference()` is put in: the offscreen platform always says NoPreference."""

    def __init__(self, monkeypatch):
        self.hints, self.asks = QApplication.styleHints().accessibility(), NO_PREFERENCE
        monkeypatch.setattr(QAccessibilityHints, "motionPreference", lambda hints: self.asks)

    def change(self, asks):
        self.asks = asks
        self.hints.motionPreferenceChanged.emit(asks)


@pytest.fixture
def system(qapp, monkeypatch):
    """No override: motion follows the system, which allows it until the test says otherwise.

    Asked for before a window, so that the window is built with motion on."""
    motion.set_enabled(None)  # `motion_off` puts back what it found
    return System(monkeypatch)


@pytest.fixture
def on_a_desktop(monkeypatch):
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(DESKTOP))))


@pytest.fixture
def fader(qapp):
    """A plain animation of `level` from FROM to TO, not started; `level` is somewhere else."""
    animation = QPropertyAnimation()
    animation.owner = QObject()  # kept alive with the animation
    animation.owner.setProperty("level", ELSEWHERE)
    animation.setTargetObject(animation.owner)
    animation.setPropertyName(b"level")
    animation.setDuration(motion.STANDARD)
    animation.setStartValue(FROM)
    animation.setEndValue(TO)
    yield animation
    animation.stop()


def level(animation):
    return animation.owner.property("level")


def look(animation):
    return animation.duration(), animation.easingCurve().type()


def heights(window):
    """The height of the window when open, when resized to 300, and as the pill."""
    return {"open": window.view_expanded.content_height() + 2 * SHADOW_PAD, "resized": 300 + 2 * SHADOW_PAD,
            "pill": BASE_SIZES["collapsed"][1] + 2 * SHADOW_PAD}


def changes(window):
    """Opening, a resize of the open panel, and closing."""
    return {"open": window.toggle_expand, "resized": lambda: window.handle_tab_resize(300),
            "pill": window.collapse}


# --- the table ----------------------------------------------------------------------------

def test_the_names_hold_the_values_the_app_moves_with_today():
    names = (motion.QUICK, motion.STANDARD, motion.RESIZE, motion.OPEN, motion.NOTICE, motion.PULSE)
    assert names == (120, 200, 250, 350, 600, 2000)
    curves = (motion.SETTLE, motion.BOUNCE, motion.BREATHE)
    assert curves == (Easing.OutCubic, Easing.OutBack, Easing.SineCurve)


def test_the_window_and_the_dot_move_as_they_did(notch, on_a_desktop):
    seen = {}
    for name, change in changes(notch).items():
        change()
        seen[name] = look(notch.anim)
    assert seen == {"open": (350, Easing.OutBack), "resized": (250, Easing.OutCubic),
                    "pill": (350, Easing.OutCubic)}
    pulse = notch.view_collapsed.pulse
    assert look(pulse) == (2000, Easing.SineCurve) and pulse.loopCount() == -1


def test_the_app_takes_its_numbers_from_the_table(make_notch, on_a_desktop, monkeypatch):
    table = {"OPEN": 351, "RESIZE": 251, "PULSE": 2001,
             "BOUNCE": Easing.InQuad, "SETTLE": Easing.OutQuad, "BREATHE": Easing.CosineCurve}
    for name, value in table.items():
        monkeypatch.setattr(motion, name, value)
    window, seen = make_notch(), {}
    for name, change in changes(window).items():
        change()
        seen[name] = look(window.anim)
    assert seen == {"open": (351, Easing.InQuad), "resized": (251, Easing.OutQuad),
                    "pill": (351, Easing.OutQuad)}
    assert look(window.view_collapsed.pulse) == (2001, Easing.CosineCurve)


# --- the switch ---------------------------------------------------------------------------

def test_a_test_runs_with_motion_off():
    assert motion.enabled() is False


@pytest.mark.usefixtures("motion_on")
def test_a_test_that_asks_for_motion_gets_it():
    assert motion.enabled() is True


def test_motion_is_on_unless_it_is_overridden(qapp, monkeypatch):
    System(monkeypatch)  # whatever this machine is set to
    assert motion.set_enabled(None) is False  # the override it replaces: the one `motion_off` set
    assert motion.enabled() is True
    assert motion.set_enabled(False) is None and motion.enabled() is False
    assert motion.set_enabled(True) is False and motion.enabled() is True


@pytest.fixture(scope="class")  # a wider scope: set up before the test's own fixtures, torn down after them
def set_outside():
    before = motion.set_enabled(True)
    yield
    assert motion.set_enabled(before) is True  # True: `motion_off` gave back what it found


def test_the_switch_is_handed_back_as_it_was_found(set_outside):
    assert motion.enabled() is False


# --- start() ------------------------------------------------------------------------------

@pytest.mark.parametrize("direction, end", [(FORWARD, TO), (BACKWARD, FROM)])
def test_with_motion_off_an_animation_is_at_its_end_and_not_running(fader, direction, end):
    finished = []
    fader.finished.connect(lambda: finished.append(True))
    fader.setDirection(direction)
    motion.start(fader)
    assert fader.state() == STOPPED and level(fader) == end
    assert finished == [True]  # whatever waits for the end of the animation is told, once


def test_with_motion_off_an_endless_loop_is_at_rest_and_not_running(fader):
    fader.setLoopCount(-1)
    motion.start(fader)
    assert fader.state() == STOPPED and level(fader) == FROM


def test_a_loop_that_runs_when_motion_goes_off_is_stopped_at_rest_by_the_next_start(fader):
    fader.setLoopCount(-1)
    motion.set_enabled(True)
    motion.start(fader)
    fader.setCurrentTime(fader.duration() // 2)
    assert fader.state() == RUNNING and level(fader) not in (FROM, TO)
    motion.set_enabled(False)
    motion.start(fader)
    assert fader.state() == STOPPED and level(fader) == FROM


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("loops", [1, -1])
def test_with_motion_on_an_animation_is_started(fader, loops):
    fader.setLoopCount(loops)
    motion.start(fader)
    assert fader.state() == RUNNING and level(fader) == FROM
    motion.start(fader)  # as Qt's own start(): no effect on one that is running
    fader.setCurrentTime(fader.duration() // 2)
    motion.start(fader)
    assert fader.currentTime() == fader.duration() // 2


# --- the app ------------------------------------------------------------------------------

def test_with_motion_off_the_window_is_at_its_end_rectangle_with_nothing_running(notch, on_a_desktop):
    for name, change in changes(notch).items():
        change()
        assert notch.anim.state() == STOPPED, name
        assert notch.geometry() == notch.anim.endValue() and notch.height() == heights(notch)[name], name


def test_with_motion_off_the_dot_is_steady_while_listening(wired_notch):
    pill = wired_notch.view_collapsed
    assert pill.sub_label.text() == "Listening" and pill.isVisible()  # all the pulse waits for
    assert pill.pulse.state() == STOPPED and pill.dot.opacity == 1.0
    wired_notch.toggle_expand()
    wired_notch.collapse()  # the pill was hidden and is shown again
    assert pill.isVisible() and pill.pulse.state() == STOPPED and pill.dot.opacity == 1.0


@pytest.mark.usefixtures("motion_on")
def test_with_motion_on_the_opening_really_runs(notch, on_a_desktop):
    pill = notch.geometry()
    notch.toggle_expand()
    end = notch.anim.endValue()
    assert notch.anim.state() == RUNNING and notch.geometry() == pill != end
    notch.anim.setCurrentTime(notch.anim.duration() // 4)
    assert pill.height() < notch.height() < end.height()
    notch.anim.setCurrentTime(notch.anim.duration())
    assert notch.anim.state() == STOPPED and notch.geometry() == end
    assert notch.height() == heights(notch)["open"]


@pytest.mark.usefixtures("motion_on")
def test_with_motion_on_the_pulse_really_runs(wired_notch):
    pill = wired_notch.view_collapsed
    assert pill.pulse.state() == RUNNING
    pill.pulse.pause()
    pill.pulse.setCurrentTime(pill.pulse.duration() // 2)
    assert pill.dot.opacity == pytest.approx(PULSE_MIN_OPACITY)


# --- the system's setting -----------------------------------------------------------------

def test_without_an_override_motion_follows_the_system(system):
    assert motion.enabled() is True
    system.asks = REDUCED
    assert motion.enabled() is False
    system.asks = NO_PREFERENCE
    assert motion.enabled() is True


@pytest.mark.parametrize("override, asks", [(True, REDUCED), (False, NO_PREFERENCE)])
def test_an_override_wins_over_the_system_also_when_the_system_changes(system, make_notch, fake_session,
                                                                      override, asks):
    motion.set_enabled(override)
    window = make_notch(session=fake_session)
    pulse = window.view_collapsed.pulse
    window.toggle_expand()
    window.collapse()
    seen = (pulse.state(), window.anim.state())
    assert seen == ((RUNNING, RUNNING) if override else (STOPPED, STOPPED))
    system.change(asks)
    assert motion.enabled() is override and (pulse.state(), window.anim.state()) == seen


MISSING = {"accessibility()": (QStyleHints, "accessibility"),
           "motionPreference()": (QAccessibilityHints, "motionPreference"),
           "Qt.MotionPreference": (Qt, "MotionPreference"), "an application": (QGuiApplication, "instance")}


@pytest.mark.parametrize("missing", MISSING)
def test_where_qt_cannot_say_what_the_system_asks_motion_is_on_and_nothing_raises(qapp, monkeypatch,
                                                                                  missing):
    owner, name = MISSING[missing]
    if missing == "an application":
        monkeypatch.setattr(owner, name, staticmethod(lambda: None))
    else:
        monkeypatch.delattr(owner, name)  # as in an older Qt: the requirements allow PyQt6 from 6.5
    motion.set_enabled(None)
    assert motion.enabled() is True
    motion.on_change(print)
    motion.off_change(print)


def test_before_there_is_an_application_and_with_the_real_hint_motion_is_on(tmp_path):
    """Nothing is patched: a fresh interpreter on the offscreen platform, first without an application."""
    code = "\n".join([
        "from PyQt6.QtGui import QGuiApplication",
        "from ui import motion",
        "def ask():",
        "    motion.on_change(print)",
        "    motion.off_change(print)",
        "    return motion.enabled()",
        "before = ask()",
        "app = QGuiApplication([])",
        "print(before, ask(), app.styleHints().accessibility().motionPreference().name)",
    ])
    result = run_python(code, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == "True True NoPreference"


def test_a_slot_is_told_of_each_change_until_it_is_taken_off(system):
    told = []

    def slot():
        told.append(motion.enabled())  # the new answer is there when the slot is called

    motion.on_change(slot)
    system.change(REDUCED)
    system.change(NO_PREFERENCE)
    motion.off_change(slot)
    motion.off_change(slot)  # nothing left to undo, and nothing raised
    system.change(REDUCED)
    assert told == [False, True]


def test_when_the_system_asks_for_less_the_pulse_stops_and_it_runs_again_when_motion_is_back(system,
                                                                                             wired_notch):
    pill = wired_notch.view_collapsed
    pill.pulse.setCurrentTime(pill.pulse.duration() // 2)
    assert pill.pulse.state() == RUNNING and pill.dot.opacity == pytest.approx(PULSE_MIN_OPACITY)
    system.change(REDUCED)
    assert pill.pulse.state() == STOPPED and pill.dot.opacity == 1.0
    system.change(NO_PREFERENCE)
    assert pill.pulse.state() == RUNNING


def test_motion_that_is_back_starts_the_pulse_only_where_it_would_run(system, make_notch, fake_session):
    listening, demo = make_notch(session=fake_session), make_notch()
    hidden = listening.view_collapsed
    system.change(REDUCED)
    listening.toggle_expand()  # the pill is behind the open panel
    system.change(NO_PREFERENCE)
    assert hidden.pulse.state() == STOPPED and demo.view_collapsed.pulse.state() == STOPPED
    listening.collapse()
    assert hidden.pulse.state() == RUNNING


def test_when_the_system_asks_for_less_a_running_opening_is_at_its_end(system, notch):
    notch.toggle_expand()
    end = notch.anim.endValue()
    assert notch.anim.state() == RUNNING and notch.geometry() != end
    system.change(REDUCED)
    assert notch.anim.state() == STOPPED and notch.geometry() == end
    notch.collapse()
    assert notch.anim.state() == STOPPED and notch.height() == heights(notch)["pill"]


def test_after_shutdown_a_change_of_the_system_does_not_reach_the_window_and_starts_nothing(
        system, wired_notch, monkeypatch):
    pill, reached = wired_notch.view_collapsed, []
    sync = pill._sync_pulse
    monkeypatch.setattr(pill, "_sync_pulse", lambda: (reached.append(True), sync()))
    system.change(REDUCED)
    system.change(NO_PREFERENCE)
    assert reached == [True, True] and pill.pulse.state() == RUNNING
    wired_notch.shutdown()
    del reached[:]
    system.change(REDUCED)
    system.change(NO_PREFERENCE)
    assert pill.pulse.state() == STOPPED and wired_notch.anim.state() == STOPPED
    assert reached == []  # the application outlives the window, so nothing may stay connected


def test_after_shutdown_a_window_that_is_shown_again_does_not_pulse(system, wired_notch):
    pill = wired_notch.view_collapsed
    wired_notch.shutdown()
    wired_notch.hide()
    wired_notch.show()
    assert pill.isVisible() and pill.pulse.state() == STOPPED


def test_a_window_that_is_gone_was_not_kept_by_the_connection_and_is_not_called(system, capture):
    window = NotchWindow()
    window.show()
    window.close()
    gone = weakref.ref(window)
    del window
    gc.collect()  # outside any event of the window
    assert gone() is None
    system.change(REDUCED)
    system.change(NO_PREFERENCE)


# --- a window that ends -------------------------------------------------------------------

# By its own close(), by shutdown() alone, and by the closes the window system sends to the window. Its
# quit request to the application is left out: sent here, the next test that waits on an event loop
# fails and the one after it hangs.
ENDS = {"close()": lambda window, app: window.close(), "shutdown()": lambda window, app: window.shutdown(),
        **{name: request for name, request in OS_REQUESTS.items() if "native window" in name}}
assert len(ENDS) == 4, "tests/test_close_quits.py renamed its requests: no close from the window system here"


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("end", ENDS)
def test_a_window_that_ends_leaves_no_animation_running_under_it(wired_notch, qapp, end):
    """Every animation there is under the window, found and not named: one that a later step adds
    is covered the day it is added. The planted one stands for it."""
    wired_notch.toggle_expand()
    planted = QVariantAnimation(wired_notch.copilot.cue_text)  # deep in the panel, unknown to the window
    planted.setDuration(motion.PULSE)
    planted.setLoopCount(-1)
    found = wired_notch.findChildren(QAbstractAnimation)
    assert {wired_notch.anim, wired_notch.view_collapsed.pulse, planted} <= set(found)
    for animation in found:
        animation.start()  # also the pulse, which the app itself would not run behind the open panel
    assert [animation for animation in found if animation.state() != RUNNING] == []
    ENDS[end](wired_notch, qapp)
    assert [animation for animation in found if animation.state() != STOPPED] == []


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("end", ENDS)
def test_a_window_that_ends_in_the_middle_of_a_pulse_leaves_the_dot_at_full_opacity(wired_notch, qapp, end):
    pill = wired_notch.view_collapsed
    pill.pulse.setCurrentTime(pill.pulse.duration() // 2)
    assert pill.pulse.state() == RUNNING and pill.dot.opacity == pytest.approx(PULSE_MIN_OPACITY)
    ENDS[end](wired_notch, qapp)
    assert pill.pulse.state() == STOPPED and pill.dot.opacity == 1.0
