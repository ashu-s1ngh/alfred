"""The app's motion: how long, which curve, and the one switch that turns all of it off.

Every animation is started with `start()`. With motion off nothing is left running: what would have
moved is where its animation ends, at once. Durations and curves are written here and nowhere else.
Motion is off where the system asks for less of it; nothing else in the app knows how Qt says so.

An animation belongs to the window it moves: create it with a parent that is the window or a widget
inside it (`QPropertyAnimation(target, b"name", parent)`). The window stops whatever animation it finds
under itself when it shuts down, so one without such a parent keeps its timer firing under a closed
window. What a stopped animation must leave behind (the pulse: a dot at full opacity) is the business
of the code that owns it, before the window's stop.
"""

from PyQt6.QtCore import QAbstractAnimation, QEasingCurve, Qt
from PyQt6.QtGui import QGuiApplication

# Durations, in milliseconds.
QUICK = 120  # feedback on something small
STANDARD = 200  # content arriving
RESIZE = 250  # the open panel changing height
OPEN = 350  # the panel opening and closing
NOTICE = 600  # a mark that something new is there, decaying
PULSE = 2000  # one breath of the listening dot

# Curves.
SETTLE = QEasingCurve.Type.OutCubic  # whatever arrives or settles
BOUNCE = QEasingCurve.Type.OutBack  # the opening only, where the screen has room; Qt's own overshoot
OVERSHOOT = 0.1  # how far past its end value BOUNCE goes, as a share of the way there: the room it needs
BREATHE = QEasingCurve.Type.SineCurve  # start -> end -> start within one loop, so a loop has no seam

_override = None  # True or False once set_enabled() has said so


def _hints():
    """Qt's accessibility hints, or None: no application yet, or a Qt too old to have them."""
    try:
        return QGuiApplication.instance().styleHints().accessibility()
    except AttributeError:
        return None


def enabled() -> bool:
    """Whether animations run: the override, else on unless the system asks for less motion.

    The one place that decides it. It never raises: where Qt cannot say, motion is on."""
    if _override is not None:
        return _override
    try:
        return _hints().motionPreference() != Qt.MotionPreference.ReducedMotion
    except AttributeError:  # no hints, or hints older than the setting
        return True


def set_enabled(value):
    """Turn motion on (True) or off (False) whatever `enabled()` would say; None lifts that again.

    Returns the override it replaces, for a caller that puts it back."""
    global _override
    before, _override = _override, None if value is None else bool(value)
    return before


def on_change(slot) -> None:
    """Have `slot()` called whenever the system's setting changes; `enabled()` has the new answer by then.

    An override is not a change of the system and calls nothing. A method of a QObject is let go of
    with its object; `off_change()` undoes it earlier. Where Qt has no such setting nothing is connected."""
    changed = getattr(_hints(), "motionPreferenceChanged", None)
    if changed is not None:
        changed.connect(slot)


def off_change(slot) -> None:
    """Undo `on_change(slot)`; a slot that is not connected is left alone."""
    changed = getattr(_hints(), "motionPreferenceChanged", None)
    try:
        if changed is not None:
            changed.disconnect(slot)
    except TypeError:  # was not connected
        pass


def start(animation: QAbstractAnimation) -> None:
    """Start `animation`, or with motion off put what it moves where the animation ends.

    With motion off nothing is running when this returns. An animation that ends is played out inside
    the call, so `finished` is emitted as at any other end. An endless loop is left stopped at the
    value it starts from, also one that was running."""
    if enabled():
        animation.start()  # no effect on one that is already running
        return
    animation.stop()
    animation.start()  # only a started animation writes its value; this writes the first one
    if animation.totalDuration() < 0:  # endless
        animation.stop()
    else:  # reaching its end stops it
        forward = animation.direction() == QAbstractAnimation.Direction.Forward
        animation.setCurrentTime(animation.totalDuration() if forward else 0)
