"""Small widget factories so the tab modules read as layout, not styling."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QLayout, QPushButton, QVBoxLayout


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


def button(text, name=None, variant=None, checkable=False) -> QPushButton:
    widget = QPushButton(text)
    if name:
        widget.setObjectName(name)
    if variant:
        widget.setProperty("variant", variant)
    widget.setCheckable(checkable)
    return widget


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


def natural_height(widget, width: int) -> int:
    """Height the widget's current content needs at `width`, wrapped text included."""
    for layout in widget.findChildren(QLayout):
        layout.invalidate()
    height = widget.heightForWidth(width) if widget.hasHeightForWidth() else -1
    return height if height >= 0 else widget.sizeHint().height()
