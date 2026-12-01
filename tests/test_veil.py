"""The veil: one colour painted over a widget, opaque and then clearing. What is under it seems to arrive.

It is a widget of its own, on a plain parent here. With motion off a lift is over when it is asked for.
An animation is stepped with `setCurrentTime`, never waited for."""

import pytest
from PyQt6 import sip
from PyQt6.QtCore import QAbstractAnimation, QCoreApplication, QEasingCurve, QEvent, QPoint, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QLabel, QPushButton, QWidget

from ui import motion, theme
from ui.notch import TAB_COPILOT, TAB_DEALS, TAB_PRIVACY
from ui.widgets import Veil

RUNNING, STOPPED = QAbstractAnimation.State.Running, QAbstractAnimation.State.Stopped
PAUSED = QAbstractAnimation.State.Paused
COLOR = QColor("#204060")
UNDER = "#c08040"  # what the parent shows where no veil is


class Parent(QWidget):
    def resizeEvent(self, event):
        self.resized_to = event.size()


@pytest.fixture
def parent(qtbot):
    widget = Parent()
    widget.resize(60, 40)
    inside = QLabel("under", widget)
    inside.setStyleSheet(f"background: {UNDER}; color: white")
    inside.setGeometry(widget.rect())
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def veil(parent):
    veil = Veil(parent, COLOR)
    parent.show()  # after the veil is made: a child that was never hidden is shown with its parent
    return veil


@pytest.fixture
def buttons(veil, parent) -> list:
    """Two buttons under the veil, left and right."""
    made = [QPushButton(text, parent) for text in ("one", "two")]
    for button, left in zip(made, (0, 30)):
        button.setGeometry(left, 0, 30, 40)
        button.show()
    return made


def picture(parent):
    return parent.grab().toImage()


def colours(parent) -> set:
    """What is seen at the corners and the middle of `parent`."""
    image, area = picture(parent), parent.rect()
    spots = (area.topLeft(), area.topRight(), area.bottomLeft(), area.bottomRight(), area.center())
    return {image.pixelColor(QPoint(spot)).name() for spot in spots}


def test_it_is_hidden_until_it_is_lifted(veil, parent):
    assert parent.isVisible() and not veil.isVisible() and colours(parent) != {COLOR.name()}


@pytest.mark.usefixtures("motion_on")
def test_a_lift_covers_the_parent_and_clears(veil, parent):
    before = picture(parent)
    veil.lift()
    covered = picture(parent)
    assert veil.isVisible() and veil.geometry() == parent.rect() and veil.fade.state() == RUNNING
    assert colours(parent) == {COLOR.name()}

    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    assert veil.isVisible() and picture(parent) not in (before, covered)

    veil.fade.setCurrentTime(veil.fade.duration())
    assert not veil.isVisible() and veil.fade.state() == STOPPED and picture(parent) == before


def test_with_motion_off_a_lift_is_over_at_once(veil, parent):
    before = picture(parent)
    veil.lift()
    assert not veil.isVisible() and picture(parent) == before
    found = parent.findChildren(QAbstractAnimation)  # under the parent: a window's shutdown finds it
    assert found == [veil.fade] and veil.fade.state() == STOPPED


def test_its_duration_and_curve_are_the_table_s(parent, monkeypatch):
    monkeypatch.setattr(motion, "STANDARD", 201)
    monkeypatch.setattr(motion, "SETTLE", QEasingCurve.Type.InQuad)
    veil = Veil(parent, COLOR)
    veil.lift()
    assert (veil.fade.duration(), veil.fade.easingCurve().type()) == (201, QEasingCurve.Type.InQuad)


@pytest.mark.usefixtures("motion_on")
def test_a_lift_during_a_lift_starts_from_opaque_again(veil, parent):
    veil.lift()
    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    assert 0.0 < veil.alpha < 1.0

    veil.lift()
    assert veil.alpha == 1.0 and veil.fade.state() == RUNNING and veil.fade.currentTime() == 0
    assert veil.isVisible() and colours(parent) == {COLOR.name()}


@pytest.mark.usefixtures("motion_on")
def test_a_fade_stopped_half_way_leaves_the_veil_hidden(veil, parent):
    before = picture(parent)
    veil.lift()
    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    assert veil.isVisible() and 0.0 < veil.alpha < 1.0

    veil.fade.stop()  # as a window that shuts down does: no `finished` comes of it
    assert veil.fade.state() == STOPPED and not veil.isVisible() and picture(parent) == before


@pytest.mark.usefixtures("motion_on")
def test_a_click_under_a_lifting_veil_reaches_the_button_beneath(veil, parent, buttons):
    clicks = []
    buttons[1].clicked.connect(lambda: clicks.append("two"))
    veil.lift()
    veil.fade.pause()  # held: the click takes real time, and the lift is not to end in it
    spot = buttons[1].geometry().center()
    assert veil.isVisible() and veil.geometry().contains(spot)

    # On the window, as from the mouse: Qt finds the widget under the point
    QTest.mouseClick(parent.windowHandle(), Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, spot)
    assert clicks == ["two"] and veil.isVisible() and veil.fade.state() == PAUSED


@pytest.mark.usefixtures("motion_on")
def test_tab_moves_the_focus_as_with_no_veil(veil, parent, buttons):
    first, second = buttons
    veil.lift()
    veil.fade.pause()  # held: the key clicks take real time, and the lift is not to end in them
    first.setFocus()
    taken = []
    for _ in range(4):
        QTest.keyClick(parent.focusWidget(), Qt.Key.Key_Tab)
        taken.append(parent.focusWidget())
    assert veil.isVisible() and veil.fade.state() == PAUSED and taken == [second, first, second, first]


@pytest.mark.usefixtures("motion_on")
def test_a_parent_resized_during_a_lift_is_covered_to_its_new_size(veil, parent):
    veil.lift()
    parent.resize(90, 70)
    assert veil.geometry() == parent.rect() and colours(parent) == {COLOR.name()}
    assert parent.resized_to == parent.size()  # the parent still has its own resize


@pytest.mark.usefixtures("motion_on")
def test_a_parent_hidden_and_resized_during_a_lift_is_covered_to_its_new_size_when_shown_again(veil, parent):
    veil.lift()
    veil.fade.pause()  # held: the lift is not to end while the parent is out of sight
    parent.hide()
    # Out of sight with its parent, not hidden itself, and the lift not over: it comes back with the parent
    assert not veil.isVisible() and not veil.isHidden() and veil.fade.state() != STOPPED

    parent.resize(90, 70)  # the parent hears of it only when it is shown, before its children are
    parent.show()
    assert veil.isVisible() and veil.fade.state() != STOPPED and parent.resized_to == parent.size()
    assert veil.geometry() == parent.rect() and colours(parent) == {COLOR.name()}


def test_a_hidden_veil_leaves_its_parent_s_resize_alone(veil, parent):
    veil.lift()
    covered = veil.geometry()
    parent.resize(90, 70)
    assert not veil.isVisible() and veil.geometry() == covered and parent.size().width() == 90


def later(widget):
    widget.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)  # no event loop runs: it would wait


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("delete", [sip.delete, later])
def test_a_parent_deleted_during_a_lift_takes_the_veil_and_its_running_fade_and_nothing_is_raised(
        qtbot, qtlog, delete):
    parent = Parent()  # its own: pytest-qt closes the fixture's at teardown, and this one is gone by then
    veil = Veil(parent, COLOR)
    parent.show()
    veil.lift()
    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    fade, logged = veil.fade, len(qtlog.records)
    assert fade.state() == RUNNING and veil.isVisible()

    with qtbot.captureExceptions() as raised:  # in a slot too: Qt changes the state of a fade it destroys
        delete(parent)
    assert sip.isdeleted(parent) and sip.isdeleted(veil) and sip.isdeleted(fade)
    assert raised == [] and len(qtlog.records) == logged


# Round corners: for a veil over a parent whose own corners are round.

def lifted(parent, *radius):
    """The picture of `parent` under a veil at full strength."""
    veil = Veil(parent, COLOR, *radius)
    parent.show()
    veil.lift()
    assert veil.isVisible() and veil.alpha == 1.0
    return picture(parent)


@pytest.mark.usefixtures("motion_on")
def test_a_round_veil_leaves_the_corners_to_its_parent_and_covers_the_middle(parent):
    image, area = lifted(parent, 24), parent.rect()
    corners = (area.topLeft(), area.topRight(), area.bottomLeft(), area.bottomRight())
    assert {image.pixelColor(spot).name() for spot in corners} == {UNDER}
    assert image.pixelColor(area.center()).name() == COLOR.name()


@pytest.mark.usefixtures("motion_on")
def test_on_a_parent_42_high_a_radius_of_24_is_the_21_px_corner(parent):
    parent.resize(60, 42)
    image = lifted(parent, 24)
    # (15, 1) is whole inside a round 21 px corner, and the edge of one 24 px wide goes through it;
    # (5, 5) is the last on the diagonal that is whole outside it
    assert image.pixelColor(15, 1).name() == COLOR.name() and image.pixelColor(5, 5).name() == UNDER


@pytest.mark.usefixtures("motion_on")
def test_a_veil_with_no_radius_covers_its_corners(parent):
    assert lifted(parent).pixelColor(0, 0).name() == COLOR.name()


# In the app: one veil over the tab area, lifted when a tab is switched in the open panel.

def tab_area(notch):
    return notch.view_expanded.tab_stack


def open_panel(notch) -> Veil:
    """The panel open and at its size, with nothing moving; its veil."""
    notch.toggle_expand()
    settle(notch)
    return notch.view_expanded.tab_veil


def settle(notch):
    """The window at the size it is on its way to: only the veil is left moving."""
    notch.anim.setCurrentTime(notch.anim.duration())


@pytest.mark.usefixtures("motion_on")
def test_a_tab_switch_in_the_open_panel_lifts_the_veil_over_the_tab_area(notch):
    veil = open_panel(notch)
    notch.show_tab(TAB_DEALS)
    settle(notch)
    assert veil.isVisible() and veil.fade.state() == RUNNING and veil.geometry() == tab_area(notch).rect()
    assert picture(tab_area(notch)).pixelColor(0, 0).getRgb() == theme.PANEL_RGBA

    veil.fade.setCurrentTime(veil.fade.duration() // 2)
    half_way = picture(tab_area(notch))
    veil.fade.setCurrentTime(veil.fade.duration())
    at_the_end = picture(tab_area(notch))
    assert not veil.isVisible() and veil.fade.state() == STOPPED and half_way != at_the_end

    motion.set_enabled(False)  # the same switch with nothing moving
    notch.show_tab(TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    assert picture(tab_area(notch)) == at_the_end


def test_with_motion_off_a_tab_switch_shows_no_veil(notch):
    veil = open_panel(notch)
    for tab in (TAB_DEALS, TAB_PRIVACY, TAB_COPILOT):
        notch.show_tab(tab)
        assert not veil.isVisible() and veil.fade.state() == STOPPED
    assert tab_area(notch).count() == 4  # the veil is no page of the stack


@pytest.mark.usefixtures("motion_on")
def test_a_switch_to_the_tab_already_shown_lifts_nothing(notch):
    veil = open_panel(notch)
    notch.show_tab(notch.current_tab())
    assert not veil.isVisible() and veil.fade.state() == STOPPED


@pytest.mark.usefixtures("motion_on")
def test_a_tab_chosen_while_the_notch_is_collapsed_lifts_nothing(notch):
    veil = notch.view_expanded.tab_veil
    notch.show_tab(TAB_DEALS)
    assert (notch.current_state, notch.current_tab()) == ("expanded", TAB_DEALS)
    assert not veil.isVisible() and veil.fade.state() == STOPPED


# In the app: one more veil, round as the panel, over the whole of the panel as it opens.

@pytest.mark.usefixtures("motion_on")
def test_an_opening_starts_under_a_veil_over_the_whole_panel(notch):
    notch.toggle_expand()
    view, veil = notch.view_expanded, notch.view_expanded.open_veil
    assert veil.isVisible() and veil.alpha == 1.0 and veil.fade.state() == RUNNING
    assert veil.parentWidget() is view and veil.geometry() == view.rect()


@pytest.mark.usefixtures("motion_on")
def test_at_the_end_of_an_opening_its_veil_is_gone(notch):
    veil = notch.view_expanded.open_veil
    notch.toggle_expand()
    settle(notch)
    veil.fade.setCurrentTime(veil.fade.duration())
    assert notch.current_state == "expanded" and not veil.isVisible() and veil.fade.state() == STOPPED


def test_with_motion_off_an_opening_shows_no_veil(notch):
    notch.toggle_expand()
    veil = notch.view_expanded.open_veil
    assert notch.current_state == "expanded" and not veil.isVisible() and veil.fade.state() == STOPPED


def test_the_panel_s_fill_is_the_same_in_the_stylesheet_and_as_numbers():
    assert theme.PANEL == "rgba(14, 14, 18, 250)" == "rgba(%d, %d, %d, %d)" % theme.PANEL_RGBA
