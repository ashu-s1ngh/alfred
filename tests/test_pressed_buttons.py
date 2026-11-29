"""A button that is held down looks held: at once, without moving anything, and only while it is enabled.

A held button is a state the stylesheet draws (`:pressed`), not an animation. The look is the same
whether the pointer holds it or the keyboard does, and a checked button still reads as checked."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QEvent, QPoint, QPointF, QRect, Qt
from PyQt6.QtGui import QEnterEvent, QMouseEvent
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QPushButton, QStyle, QStyleOptionButton

from ui.notch import TAB_COPILOT, TAB_PRIVACY, TAB_TITLES

LEFT, NO_BUTTON = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
BESIDE = QPoint(-40, -40)  # outside the button: a release there clicks nothing
DESKTOP = QRect(0, 0, 2560, 1400)  # room for every tab at its full height: no button is scrolled out of view


@pytest.fixture
def window(make_notch, fake_store, fake_session, monkeypatch):
    """The window with a session, so that every button is enabled, and doubles that record what is asked."""
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(DESKTOP))))
    window = make_notch(store=fake_store, session=fake_session)
    window.copilot.set_suggestion(18_500)  # the Use button is hidden until the model suggests a price
    return window


def buttons(window) -> list:
    """Every button in view: the header's, the tab bar's and the open tab's, found and not named."""
    found = [button for button in window.findChildren(QPushButton) if button.isVisibleTo(window)]
    assert len(found) > len(TAB_TITLES) + 1, "no button of the open tab is in view"
    for button in found:
        assert button.visibleRegion().boundingRect() == button.rect(), f"{name(button)} is partly out of view"
    return found


def name(button) -> str:
    return button.objectName() or button.text()


def shot(button):
    QApplication.processEvents()
    return button.grab().toImage()


def point_at(button):
    """The pointer over the button. The events go to the button itself: offscreen, a move sent
    through the window system reaches only the window that was made first."""
    here = QPointF(button.rect().center())
    there = QPointF(button.mapToGlobal(button.rect().center()))
    QApplication.sendEvent(button, QEnterEvent(here, here, there))
    QApplication.sendEvent(button, QMouseEvent(QEvent.Type.MouseMove, here, there, NO_BUTTON, NO_BUTTON,
                                               Qt.KeyboardModifier.NoModifier))


def point_away(button):
    QApplication.sendEvent(button, QEvent(QEvent.Type.Leave))


def room(button) -> QRect:
    """Where the style puts the button's text in the state the button is in: inside its border and padding.
    Asked of the style, because a QPushButton keeps the size hint it worked out first."""
    option = QStyleOptionButton()
    button.initStyleOption(option)
    return button.style().subElementRect(QStyle.SubElement.SE_PushButtonContents, option, button)


def places(window) -> list:
    """Where everything is, how large it wants to be and where its text goes: a held button moves none."""
    return [window.size()] + [(button.geometry(), button.sizeHint(), room(button))
                              for button in buttons(window)]


def held_without_the_pointer(button):
    """As Space holds a button that has the focus: down, and the pointer elsewhere."""
    button.setDown(True)
    try:
        return shot(button)
    finally:
        button.setDown(False)


@pytest.mark.parametrize("tab", range(len(TAB_TITLES)), ids=TAB_TITLES)
def test_every_button_in_view_looks_held_while_it_is_held_and_nothing_moves(window, fake_store,
                                                                            fake_session, tab):
    window.show_tab(tab)
    clicked, at_rest = [], places(window)
    asked = (list(fake_store.calls), list(fake_session.calls), window.current_state)
    for button in buttons(window):
        button.clicked.connect(clicked.append)
    for button in buttons(window):
        rest = shot(button)
        point_at(button)
        hovered = shot(button)
        QTest.mousePress(button, LEFT)
        try:
            assert button.isDown(), name(button)
            held = shot(button)
            assert places(window) == at_rest, name(button)
        finally:
            QTest.mouseRelease(button, LEFT, pos=BESIDE)
            point_away(button)
        assert held != hovered and held != rest, name(button)
        assert not button.isDown() and shot(button) == rest, name(button)  # nothing is left held
        assert held_without_the_pointer(button) == held, name(button)  # one look, from mouse and keyboard
    assert clicked == [] and places(window) == at_rest
    assert (fake_store.calls, fake_session.calls, window.current_state) == asked  # nothing saved or stopped


@pytest.mark.parametrize("tab", range(len(TAB_TITLES)), ids=TAB_TITLES)
def test_a_disabled_button_does_not_answer(window, tab):
    """A button can be disabled while it is down: Stop Listening is, the moment it is pressed."""
    window.show_tab(tab)
    for button in buttons(window):
        button.setEnabled(False)
        rest = shot(button)
        point_at(button)
        try:
            assert held_without_the_pointer(button) == rest, name(button)
        finally:
            point_away(button)


def looks(button) -> list:
    return [shot(button), held_without_the_pointer(button)]


def test_a_checked_button_that_is_held_still_reads_as_checked(window):
    """Checked or not and held or not are four different pictures: the open tab's button, and a toggle."""
    tab = window.view_expanded.tab_buttons[TAB_COPILOT]
    window.show_tab(TAB_COPILOT)
    open_tab = looks(tab)
    window.show_tab(TAB_PRIVACY)
    toggle = window.findChild(QPushButton, "MuteBtn")
    pictures = {"tab": open_tab + looks(tab), "toggle": looks(toggle)}
    toggle.blockSignals(True)  # the look alone: nothing is muted, and the text stays
    toggle.setChecked(True)
    toggle.blockSignals(False)
    pictures["toggle"] += looks(toggle)
    assert tab.isCheckable() and not tab.isChecked() and toggle.isChecked()
    for which, four in pictures.items():
        same = [(a, b) for a in range(4) for b in range(a) if four[a] == four[b]]
        assert same == [], which
