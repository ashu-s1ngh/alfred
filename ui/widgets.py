"""Small widget factories so the tab modules read as layout, not styling."""

import time

from PyQt6.QtCore import (QAbstractAnimation, QEvent, QObject, QPropertyAnimation, QRect, QRectF, Qt,
                          pyqtProperty)
from PyQt6.QtGui import QColor, QPainter, QPainterPath
from PyQt6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout, QLabel, QLayout, QPushButton,
                             QScrollArea, QVBoxLayout, QWidget)

from ui import motion, theme


def label(text="", role=None, name=None, wrap=False, tone=None) -> QLabel:
    """`role` picks the text style and `tone` the badge colour in ui/theme.py."""
    widget = QLabel(text)
    # Transcript and model text is untrusted: never let Qt auto-detect and render HTML.
    widget.setTextFormat(Qt.TextFormat.PlainText)
    if name:
        widget.setObjectName(name)
    if role:
        widget.setProperty("role", role)
    if tone:
        widget.setProperty("tone", tone)
    widget.setWordWrap(wrap)
    return widget


class StatusDot(QWidget):
    """A round status light in one of the theme's signal colours.

    It paints itself so that `opacity` can be animated without a QGraphicsOpacityEffect. At full
    opacity that effect replays a pixmap cached from the last on-screen paint, at that paint's
    offset, so the dot goes missing from a `grab()` of the pill.
    """

    def __init__(self, tone="neutral", diameter=8, name=None):
        super().__init__()
        if name:
            self.setObjectName(name)
        self.setFixedSize(diameter, diameter)
        self._tone = tone
        self._opacity = 1.0

    def set_tone(self, tone: str) -> None:
        if tone != self._tone:
            self._tone = tone
            self.update()

    def _get_opacity(self) -> float:
        return self._opacity

    def _set_opacity(self, value: float) -> None:
        self._opacity = value
        self.update()

    opacity = pyqtProperty(float, _get_opacity, _set_opacity)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setOpacity(self._opacity)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(theme.SIGNAL_COLORS.get(self._tone, theme.MUTED)))
        painter.drawEllipse(self.rect())


class Veil(QWidget):
    """`color` painted over the whole of its parent, opaque and then clearing: what is under it arrives.

    Painted, like the dot: inside the panel's drop shadow a QGraphicsOpacityEffect draws what it covers
    out of place. With a `radius` its corners are round, for a parent whose own corners are.
    """

    def __init__(self, parent: QWidget, color: QColor, radius: int = 0):
        super().__init__(parent)
        self._color = QColor(color)
        self._radius = radius
        self._alpha = 1.0
        self.fade = QPropertyAnimation(self, b"alpha", self)
        self.fade.setDuration(motion.STANDARD)
        self.fade.setEasingCurve(motion.SETTLE)
        self.fade.setStartValue(1.0)
        self.fade.setEndValue(0.0)
        self.fade.stateChanged.connect(self._on_fade_state)  # not `finished`: a stop() emits none
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        parent.installEventFilter(self)
        self.hide()  # a child that was never hidden is shown with its parent

    def _get_alpha(self) -> float:
        return self._alpha

    def _set_alpha(self, value: float) -> None:
        self._alpha = value
        self.update()

    alpha = pyqtProperty(float, _get_alpha, _set_alpha)

    def _on_fade_state(self, state) -> None:
        if state == QAbstractAnimation.State.Stopped:  # at its end or stopped on the way, as by a shutdown
            self.hide()

    def lift(self) -> None:
        """Cover the parent and clear. With motion off it is over, and the veil hidden, when this returns."""
        self.setGeometry(self.parentWidget().rect())
        self.raise_()
        self.fade.stop()  # a lift during a lift starts again: `motion.start()` leaves a running one alone
        self.alpha = 1.0
        self.show()
        motion.start(self.fade)

    def eventFilter(self, watched, event):
        # A parent out of sight hears of its new size as it is shown, before its children count as visible
        if event.type() == QEvent.Type.Resize and not self.isHidden():
            self.setGeometry(watched.rect())
        return False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setOpacity(self._alpha)
        if not self._radius:
            painter.fillRect(self.rect(), self._color)
            return
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        # No more than half of either side, as a stylesheet's radius on a small widget
        radius = min(self._radius, self.width() / 2, self.height() / 2)
        path = QPainterPath()
        path.addRoundedRect(QRectF(self.rect()), radius, radius)
        painter.fillPath(path, self._color)


class TabMarker(QWidget):
    """The mark of the active tab on its way to another tab: `color` as a rounded rect of `radius` that
    travels from one place in its parent to another. It is in sight only while it travels."""

    def __init__(self, parent: QWidget, color: QColor, radius: int):
        super().__init__(parent)
        self._color = QColor(color)
        self._radius = radius
        self.travel = QPropertyAnimation(self, b"geometry", self)
        self.travel.setDuration(motion.STANDARD)
        self.travel.setEasingCurve(motion.SETTLE)
        self.travel.stateChanged.connect(self._on_travel_state)  # not `finished`: a stop() emits none
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        parent.installEventFilter(self)
        self.hide()  # a child that was never hidden is shown with its parent

    def _on_travel_state(self, state) -> None:
        if state == QAbstractAnimation.State.Stopped:  # at its end or stopped on the way, as by a shutdown
            self.hide()

    def slide(self, start: QRect, end: QRect) -> None:
        """Travel from `start` to `end`, both in the parent's coordinates. With motion off it is over, and
        the marker hidden and at `end`, when this returns."""
        self.travel.stop()  # a slide during a slide starts again: `motion.start()` leaves a running one alone
        self.setGeometry(start)
        self.travel.setStartValue(start)
        self.travel.setEndValue(end)
        self.lower()  # under its siblings: what they draw, a tab's title, is drawn over it
        self.show()
        motion.start(self.travel)

    def eventFilter(self, watched, event):
        # It gives up: the places it travels between were the parent's before the resize
        if event.type() == QEvent.Type.Resize and self.travel.state() != QAbstractAnimation.State.Stopped:
            self.travel.stop()
        return False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._color)
        painter.drawRoundedRect(self.rect(), self._radius, self._radius)


def button(text, name=None, variant=None, checkable=False) -> QPushButton:
    widget = QPushButton(text)
    if name:
        widget.setObjectName(name)
    if variant:
        widget.setProperty("variant", variant)
    widget.setCheckable(checkable)
    return widget


class ClickGuard(QObject):
    """Makes a burst of mouse clicks on one button count as a single click.

    Qt delivers a double-click as two clicks, so on a button that toggles, the second click
    undoes the first: a double-click on Mute or Stop would turn the microphone back on. The
    first click is acted on at once and later ones inside the double-click interval are dropped.
    Clicks made in code (`click()`) and from the keyboard are not mouse events and pass.
    """

    def __init__(self, button, clock=time.monotonic):
        super().__init__(button)
        self.clock = clock
        self._accepted_at = None
        button.click_guard = self
        button.installEventFilter(self)

    def eventFilter(self, watched, event):
        kind = event.type()
        if kind == QEvent.Type.MouseButtonDblClick:
            return True
        if kind == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
            now = self.clock()
            # Qt reports the third click of a burst as a plain press, hence the clock. A dropped
            # press does not restart the interval, or a bouncing button could never be clicked.
            if (self._accepted_at is not None
                    and now - self._accepted_at < QApplication.doubleClickInterval() / 1000):
                return True
            self._accepted_at = now
        return False


class Dropdown(QComboBox):
    """A dropdown that the wheel does not change, with the focus or without it.

    Two of them set a price, and scrolling a tab carries them under the pointer: a scroll gesture
    must not pick. The keys still pick, and the open list is a widget of its own with its own wheel.
    """

    def wheelEvent(self, event):
        event.ignore()  # Qt then offers it to the parents, where the tab's scroll area takes it


def card(kind="dark", margin=12, spacing=6, horizontal=False):
    """Return (frame, layout) for a rounded card; `kind` is dark, raised, inset or ghost."""
    frame = QFrame()
    frame.setProperty("card", kind)
    layout = QHBoxLayout(frame) if horizontal else QVBoxLayout(frame)
    layout.setContentsMargins(margin, margin, margin, margin)
    layout.setSpacing(spacing)
    return frame, layout


def row(*items, spacing=6) -> QHBoxLayout:
    """A horizontal layout; `None` in `items` becomes a stretch."""
    layout = QHBoxLayout()
    layout.setSpacing(spacing)
    for item in items:
        if item is None:
            layout.addStretch()
        elif isinstance(item, QLayout):
            layout.addLayout(item)
        else:
            layout.addWidget(item)
    return layout


def set_checked_silently(checkable, checked: bool) -> None:
    """Show a state on a checkable widget without re-triggering its handler."""
    was_blocked = checkable.blockSignals(True)
    checkable.setChecked(checked)
    checkable.blockSignals(was_blocked)


def scrolling(page) -> QScrollArea:
    """`page` at its full height whatever room there is: what does not fit is scrolled to, not cut."""
    area = QScrollArea()
    area.setFrameShape(QFrame.Shape.NoFrame)
    area.setWidgetResizable(True)  # the page gets the area's width and at least its own height
    # Not a stop for Tab or for a click: nothing would show that the area has the focus. The Page
    # keys still reach it from whichever control in the tab has it.
    area.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    # A scroll area never makes its widget narrower than the widget's minimum, and a wrapped label's
    # minimum is its longest word: one long word would push the right-hand buttons out of view.
    page.setMinimumWidth(1)
    area.setWidget(page)
    return area


def natural_height(widget, width: int) -> int:
    """Height the widget's current content needs at `width`, wrapped text included."""
    # A parent layout caches each child widget's size and drops it only when that child's own
    # LayoutRequest is delivered, a turn of the event loop after setText(). Drop them all now.
    for child in widget.findChildren(QWidget):
        child.updateGeometry()
    for layout in widget.findChildren(QLayout):
        layout.invalidate()
    height = widget.heightForWidth(width) if widget.hasHeightForWidth() else -1
    return height if height >= 0 else widget.sizeHint().height()
