"""The wheel with the pointer over a dropdown in a tab. It never changes the choice, since two of the
dropdowns set a price and a scroll past one must not; it scrolls the tab when the panel ends at the
bottom of the screen, and does nothing when the panel fits."""

import pytest
from PyQt6.QtCore import QPoint, QPointF, Qt
from PyQt6.QtGui import QWheelEvent
from PyQt6.QtWidgets import QApplication, QComboBox

from tests.test_panel_fits_screen import LAPTOP, SHORT, shown_area
from tests.test_panel_keyboard import focus, in_view, open_on
from ui.notch import TAB_DEALS, TAB_NEGOTIATION

DROPDOWNS = {"TimelineCombo": TAB_NEGOTIATION, "RetainerCombo": TAB_NEGOTIATION,
             "DealProbCombo": TAB_DEALS, "DealStageCombo": TAB_DEALS}
DOWN, UP = -120, 120  # one notch of a mouse wheel, towards the user and away

any_dropdown = pytest.mark.parametrize("name", DROPDOWNS)
focus_or_not = pytest.mark.parametrize("focused", [True, False], ids=["with the focus", "without it"])


def turn(widget, notch) -> None:
    """One notch of the wheel with the pointer over `widget`.

    Qt offers a wheel event from the mouse to the widget under the pointer and then to each parent in
    turn until one takes it. It does not hand on an event sent in code, so this does."""
    spot = widget.rect().center()
    place = QPointF(widget.mapToGlobal(spot))
    while True:
        event = QWheelEvent(QPointF(spot), place, QPoint(), QPoint(0, notch), Qt.MouseButton.NoButton,
                            Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase, False)
        QApplication.sendEvent(widget, event)
        if event.isAccepted() or widget.isWindow():
            return
        spot, widget = widget.mapToParent(spot), widget.parentWidget()


def dropdown(window, qapp, monkeypatch, screen, name, focused=False) -> QComboBox:
    """The dropdown at its second choice, in view in its tab on `screen`, with the focus or without."""
    area = open_on(window, qapp, monkeypatch, screen, DROPDOWNS[name])
    combo = window.findChild(QComboBox, name)
    combo.setCurrentIndex(1)
    area.ensureWidgetVisible(combo)
    assert in_view(area, combo) and combo.count() > 2  # a choice on either side of the second
    focus(window, combo if focused else window.view_expanded.close_btn)
    return combo


@any_dropdown
@focus_or_not
@pytest.mark.parametrize("notch_of_wheel", [DOWN, UP], ids=["wheel down", "wheel up"])
def test_the_wheel_over_a_dropdown_scrolls_a_capped_tab_and_not_the_choice(notch, qapp, monkeypatch, name,
                                                                           focused, notch_of_wheel):
    combo = dropdown(notch, qapp, monkeypatch, SHORT, name, focused)
    bar = shown_area(notch).verticalScrollBar()
    place = bar.value()
    assert 0 < place < bar.maximum()
    turn(combo, notch_of_wheel)
    assert combo.currentIndex() == 1
    assert bar.value() > place if notch_of_wheel == DOWN else bar.value() < place
    assert combo.hasFocus() == focused


@any_dropdown
@focus_or_not
def test_the_wheel_over_a_dropdown_does_nothing_on_a_panel_that_fits(notch, qapp, monkeypatch, name, focused):
    combo = dropdown(notch, qapp, monkeypatch, LAPTOP, name, focused)
    area, shape = shown_area(notch), notch.geometry()
    for notch_of_wheel in (DOWN, UP):
        turn(combo, notch_of_wheel)
        assert combo.currentIndex() == 1
        assert area.verticalScrollBar().value() == 0 and area.widget().pos() == QPoint(0, 0)
    assert notch.geometry() == shape and combo.hasFocus() == focused


def test_a_scroll_past_the_timeline_and_the_retainer_leaves_the_price(notch, qapp, monkeypatch):
    open_on(notch, qapp, monkeypatch, SHORT, TAB_NEGOTIATION)
    tab, quotes = notch.negotiation, []
    tab.service_boxes[0].setChecked(True)
    price, quote = tab.quote_range_label.text(), tab.quote
    assert "$" in price
    tab.quote_changed.connect(lambda low, high: quotes.append((low, high)))
    for combo in (tab.timeline_combo, tab.retainer_combo):
        for notch_of_wheel in (DOWN, DOWN, UP):
            turn(combo, notch_of_wheel)
    assert quotes == [] and tab.quote_range_label.text() == price and tab.quote == quote


@any_dropdown
def test_the_wheel_over_an_open_list_leaves_it_open_and_the_choice_alone(notch, qapp, monkeypatch, name):
    combo = dropdown(notch, qapp, monkeypatch, SHORT, name, focused=True)
    combo.showPopup()
    try:
        rows = combo.view()
        assert rows.isVisible()
        for notch_of_wheel in (DOWN, UP):
            turn(rows.viewport(), notch_of_wheel)
        assert rows.isVisible() and combo.currentIndex() == 1
    finally:
        combo.hidePopup()
    assert not rows.isVisible()
