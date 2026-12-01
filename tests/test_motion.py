"""Every animation starts through `ui.motion`, the one place where motion is turned off.

The suite runs with motion off (`motion_off` in tests/conftest.py): what would move is at its end the
moment it is asked for, so a pixel check never lands half way. A test about motion asks for `motion_on`.
Without an override motion follows the system's reduce-motion setting, also while the app runs.
A window that ends leaves no animation running under it, whichever step added the animation.
"""

import gc
import math
import weakref
from types import SimpleNamespace

import pytest
from PyQt6.QtCore import (
    QAbstractAnimation, QEasingCurve, QObject, QPropertyAnimation, QRect, Qt, QVariantAnimation,
)
from PyQt6.QtGui import QAccessibilityHints, QGuiApplication, QStyleHints
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QApplication

import ui.notch as notch_module
from tests.fakes import run_python
from tests.test_close_quits import OS_REQUESTS, quit_request
from tests.test_tab_marker import beside_the_title, marker_and_places, sliding
from ui import motion
from ui.notch import (
    BASE_SIZES, PULSE_MIN_OPACITY, SHADOW_PAD, TAB_COPILOT, TAB_DEALS, TOP_OFFSET, NotchWindow,
)

RUNNING, STOPPED = QAbstractAnimation.State.Running, QAbstractAnimation.State.Stopped
PAUSED = QAbstractAnimation.State.Paused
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


def furthest_past_its_end(curve) -> float:
    """How far past its end value a curve goes, as a share of the way there."""
    easing = QEasingCurve(curve)
    return max(easing.valueForProgress(step / 10000) for step in range(10001)) - 1


def test_the_overshoot_of_the_bounce_is_written_once_in_the_table():
    assert motion.OVERSHOOT == 0.1
    assert not hasattr(notch_module, "OUT_BACK_OVERSHOOT")  # the window has no number of its own


def test_the_bounce_goes_as_far_past_its_end_as_the_table_says():
    assert furthest_past_its_end(motion.BOUNCE) == pytest.approx(motion.OVERSHOOT, abs=1e-4)
    assert furthest_past_its_end(motion.SETTLE) == 0  # the other curve of the window stops at its end


@pytest.mark.parametrize("spared, overshoot, curves", [(0.15, 0.2, (Easing.OutBack, Easing.OutCubic)),
                                                       (0.07, 0.05, (Easing.OutCubic, Easing.OutBack))],
                         ids=["a longer bounce no longer fits", "a shorter bounce fits"])
def test_whether_the_opening_bounces_goes_by_the_overshoot_in_the_table(notch, monkeypatch, spared,
                                                                        overshoot, curves):
    """`spared`: the room the screen leaves below the open panel, as a share of the way the window grows.

    The number is read when the window opens: it is changed here after the window was made."""
    way = heights(notch)["open"] - heights(notch)["pill"]
    screen = QRect(0, 0, 1366, TOP_OFFSET + heights(notch)["open"] + int(way * spared))
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(screen))))
    seen = []
    for value in (motion.OVERSHOOT, overshoot):
        monkeypatch.setattr(motion, "OVERSHOOT", value)
        notch.toggle_expand()
        assert notch.height() == heights(notch)["open"]  # it fits: nothing is capped
        seen.append(notch.anim.easingCurve().type())
        notch.collapse()
    assert tuple(seen) == curves


@pytest.mark.parametrize("short, curve", [(0, Easing.OutBack), (1, Easing.OutCubic)],
                         ids=["room for exactly the bounce", "one pixel short of it"])
def test_a_bounce_that_just_fits_is_kept_and_one_a_pixel_too_long_is_not(notch, monkeypatch, short, curve):
    """The edge of the rule: the opening bounces where way x overshoot <= room.

    The overshoot is 1.0 here: exact in binary, and the product is then the way itself, a whole number of
    pixels whatever the way is. The 0.1 of the table has no such edge to stand on: it is not exact in
    binary, and the way of today, 509 pixels, times 0.1, 0.25 or 0.5 is no whole number."""
    way = heights(notch)["open"] - heights(notch)["pill"]
    room = way - short
    screen = QRect(0, 0, 1366, TOP_OFFSET + heights(notch)["open"] + room)
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(screen))))
    monkeypatch.setattr(motion, "OVERSHOOT", 1.0)
    # Both sides as the window works them out, before it opens: whole pixels, compared without rounding.
    end = notch._target_rect("expanded")
    assert notch._target_rect("expanded", height=QWIDGETSIZE_MAX).bottom() - end.bottom() == room
    assert (end.height() - notch.height()) * motion.OVERSHOOT == way == room + short
    notch.toggle_expand()
    assert notch.height() == heights(notch)["open"]  # it fits: nothing is capped
    assert notch.anim.easingCurve().type() == curve


@pytest.mark.parametrize("whole, curve", [(math.floor, Easing.OutCubic), (math.ceil, Easing.OutBack)],
                         ids=["half a pixel short", "half a pixel to spare"])
def test_a_bounce_half_a_pixel_longer_than_the_room_does_not_fit(notch, monkeypatch, whole, curve):
    """The need is not rounded down to fit: the panel would dip below the screen by that fraction.

    The overshoot is chosen for the way, so that the need is a whole number of pixels and a half on any
    machine, and exact in binary: 0.5 for an odd way (today 509 pixels: 254.5), 0.25 for a way that is
    twice an odd number, and so on, halved once for every two the way holds."""
    way = heights(notch)["open"] - heights(notch)["pill"]
    overshoot = 0.5 / (way & -way)  # `way & -way`: the largest power of two that divides the way
    need = way * overshoot
    room = whole(need)
    assert need % 1 == 0.5 and abs(need - room) == 0.5
    screen = QRect(0, 0, 1366, TOP_OFFSET + heights(notch)["open"] + room)
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(screen))))
    monkeypatch.setattr(motion, "OVERSHOOT", overshoot)
    # Both sides as the window works them out, before it opens: half a pixel apart, with no rounding.
    end = notch._target_rect("expanded")
    assert notch._target_rect("expanded", height=QWIDGETSIZE_MAX).bottom() - end.bottom() == room
    assert (end.height() - notch.height()) * motion.OVERSHOOT == need
    notch.toggle_expand()
    assert notch.height() == heights(notch)["open"]  # it fits: nothing is capped
    assert notch.anim.easingCurve().type() == curve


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


def test_when_the_system_asks_for_less_in_the_middle_of_a_lift_the_veil_is_off_the_tab(system, notch):
    veil = notch.view_expanded.tab_veil
    notch.toggle_expand()
    notch.anim.setCurrentTime(notch.anim.duration())  # the panel at its size, nothing else moving
    notch.show_tab(TAB_DEALS)
    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    assert veil.fade.state() == RUNNING and veil.isVisible() and 0 < veil.alpha < 1
    system.change(REDUCED)
    assert veil.fade.state() == STOPPED and not veil.isVisible()


def test_when_the_system_asks_for_less_in_the_middle_of_a_slide_the_fill_is_back_on_the_new_tab(system,
                                                                                                notch):
    notch.toggle_expand()
    notch.anim.setCurrentTime(notch.anim.duration())  # the panel at its size, nothing else moving
    unchecked, checked = beside_the_title(notch, TAB_DEALS), beside_the_title(notch, TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    marker, places = marker_and_places(notch)
    old, new = places[TAB_COPILOT], places[TAB_DEALS]
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    assert marker.travel.state() == RUNNING and marker.isVisible() and marker.geometry() not in (old, new)
    assert sliding(notch) == [TAB_DEALS] and checked != unchecked
    system.change(REDUCED)
    assert marker.travel.state() == STOPPED and marker.isHidden() and marker.geometry() == new
    assert sliding(notch) == [] and beside_the_title(notch, TAB_DEALS) == checked


@pytest.mark.parametrize("direction, end", [(FORWARD, TO), (BACKWARD, FROM)])
def test_when_the_system_asks_for_less_an_animation_the_window_does_not_know_is_at_its_end(
        system, notch, direction, end):
    """Found and not named, as at the window's end: the planted one stands for those of later steps."""
    planted = QVariantAnimation(notch.copilot.cue_text)  # deep in the panel, unknown to the window
    planted.setDuration(motion.NOTICE)
    planted.setStartValue(FROM)
    planted.setEndValue(TO)
    planted.setDirection(direction)  # before start(): one that runs backward then starts at its last moment
    planted.start()
    planted.setCurrentTime(planted.duration() // 2)
    assert planted.state() == RUNNING and TO < planted.currentValue() < FROM
    system.change(REDUCED)
    assert planted.state() == STOPPED and planted.currentValue() == end


@pytest.mark.parametrize("direction, end", [(FORWARD, TO), (BACKWARD, FROM)])
def test_when_the_system_asks_for_less_a_paused_animation_is_at_its_end_too(system, notch, direction, end):
    """All motion is off then: one held half way is not left there. Nothing in the app pauses one today."""
    planted = QVariantAnimation(notch.copilot.cue_text)
    planted.setDuration(motion.NOTICE)
    planted.setStartValue(FROM)
    planted.setEndValue(TO)
    planted.setDirection(direction)
    planted.start()
    planted.setCurrentTime(planted.duration() // 2)
    planted.pause()
    assert planted.state() == PAUSED and TO < planted.currentValue() < FROM
    system.change(REDUCED)
    assert planted.state() == STOPPED and planted.currentValue() == end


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

# By its own close(), by shutdown() alone, and by every close the window system sends: to the window, and
# its quit request to the application. That request leaves Qt quitting, and a later test that waits on
# an event loop would fail and the one after it hang: `quit_request` takes the quit back before it returns.
ENDS = {"close()": lambda window, app: window.close(), "shutdown()": lambda window, app: window.shutdown(),
        **OS_REQUESTS}
assert len(ENDS) == 5 and ENDS.get("quit request to the application") is quit_request, (
    "tests/test_close_quits.py renamed, dropped or added a request, or its quit request is no longer the "
    "helper that takes the quit back: an end is missing here, or one would leave Qt quitting")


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
    # So far the pill's own hide gives it too, for the ends that close the window. That it stays so in a
    # window shown again is shutdown()'s alone: the pulse is not wanted any more.
    wired_notch.hide()  # shutdown() alone leaves the window on the screen, where show() would show nothing
    wired_notch.show()
    assert pill.isVisible() and pill.pulse.state() == STOPPED and pill.dot.opacity == 1.0


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("end", ENDS)
def test_a_window_that_ends_in_the_middle_of_a_lift_leaves_no_veil_over_the_tab(wired_notch, qapp, end):
    veil = wired_notch.view_expanded.tab_veil
    wired_notch.toggle_expand()
    wired_notch.anim.setCurrentTime(wired_notch.anim.duration())  # the panel at its size, nothing moving
    wired_notch.show_tab(TAB_DEALS)
    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    assert veil.fade.state() == RUNNING and veil.isVisible() and 0 < veil.alpha < 1
    ENDS[end](wired_notch, qapp)
    # isHidden() and not isVisible(): no child of a closed window is visible, whatever is left over it.
    assert veil.fade.state() == STOPPED and veil.isHidden()


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("end", ENDS)
def test_a_window_that_ends_in_the_middle_of_a_slide_leaves_no_marker_and_no_tab_sliding(wired_notch, qapp,
                                                                                         end):
    wired_notch.toggle_expand()
    wired_notch.anim.setCurrentTime(wired_notch.anim.duration())  # the panel at its size, nothing moving
    wired_notch.show_tab(TAB_DEALS)
    marker, _ = marker_and_places(wired_notch)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    assert marker.travel.state() == RUNNING and marker.isVisible() and sliding(wired_notch) == [TAB_DEALS]
    ENDS[end](wired_notch, qapp)
    # isHidden() and not isVisible(), as for the veil: no child of a closed window is visible.
    assert marker.travel.state() == STOPPED and marker.isHidden() and sliding(wired_notch) == []
