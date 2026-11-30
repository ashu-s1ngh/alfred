"""The tab marker: a rounded rect of one colour that travels from one place in its parent to another.

It is a widget of its own, on a plain parent here. With motion off a slide is over when it is asked for.
An animation is stepped with `setCurrentTime`, never waited for."""

import pytest
from PyQt6.QtCore import QAbstractAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from ui import motion, theme
from ui.widgets import TabMarker

RUNNING, STOPPED = QAbstractAnimation.State.Running, QAbstractAnimation.State.Stopped
COLOR, RADIUS = QColor("#204060"), 6
START, END = QRect(0, 4, 60, 30), QRect(120, 4, 80, 30)


@pytest.fixture
def parent(qtbot):
    widget = QWidget()
    widget.resize(200, 40)
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def marker(parent):
    marker = TabMarker(parent, COLOR, RADIUS)
    parent.show()  # after the marker is made: a child that was never hidden is shown with its parent
    return marker


def test_it_is_hidden_until_it_slides(marker, parent):
    assert parent.isVisible() and not marker.isVisible()


@pytest.mark.usefixtures("motion_on")
def test_a_slide_shows_it_at_the_start_and_takes_it_to_the_end(marker):
    marker.slide(START, END)
    assert marker.isVisible() and marker.geometry() == START and marker.travel.state() == RUNNING

    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    place = marker.geometry()
    assert marker.isVisible() and START.x() < place.x() < END.x()
    assert START.width() < place.width() < END.width()

    marker.travel.setCurrentTime(marker.travel.duration())
    assert not marker.isVisible() and marker.geometry() == END and marker.travel.state() == STOPPED


@pytest.mark.usefixtures("motion_on")
def test_a_slide_during_a_slide_starts_again_at_its_own_start(marker):
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    assert marker.travel.state() == RUNNING and marker.geometry() not in (START, END)

    marker.slide(END, START)  # back, from where the first one was going
    assert marker.isVisible() and marker.geometry() == END and marker.travel.endValue() == START
    assert marker.travel.state() == RUNNING and marker.travel.currentTime() == 0

    marker.travel.setCurrentTime(marker.travel.duration())
    assert not marker.isVisible() and marker.geometry() == START and marker.travel.state() == STOPPED


def test_with_motion_off_a_slide_is_over_at_once(marker, parent):
    marker.slide(START, END)
    assert not marker.isVisible() and marker.geometry() == END
    found = parent.findChildren(QAbstractAnimation)  # under the parent: a window's shutdown finds it
    assert found == [marker.travel] and marker.travel.state() == STOPPED


def test_its_duration_and_curve_are_the_table_s(parent, monkeypatch):
    monkeypatch.setattr(motion, "STANDARD", 201)
    monkeypatch.setattr(motion, "SETTLE", QEasingCurve.Type.InQuad)
    marker = TabMarker(parent, COLOR, RADIUS)
    assert (marker.travel.duration(), marker.travel.easingCurve().type()) == (201, QEasingCurve.Type.InQuad)


@pytest.mark.usefixtures("motion_on")
def test_a_travel_stopped_half_way_leaves_it_hidden(marker):
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    assert marker.isVisible() and marker.geometry() not in (START, END)

    marker.travel.stop()  # as a window that shuts down does: no `finished` comes of it
    assert marker.travel.state() == STOPPED and not marker.isVisible()


# In the app: the marker stands in for the fill of the checked tab button, `$hover` in the stylesheet.

def middle(parent) -> str:
    """The colour seen at the centre of `parent`."""
    return parent.grab().toImage().pixelColor(parent.rect().center()).name()


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("under", ["#0e0e12", "#607080"])  # one colour alone can hide an alpha that is 1 off
def test_the_hover_fill_is_the_same_in_the_stylesheet_and_as_numbers(parent, under):
    parent.setStyleSheet("background-color: %s" % under)
    styled = QWidget(parent)
    styled.setStyleSheet("background-color: %s" % theme.HOVER)
    styled.setGeometry(parent.rect())
    parent.show()
    from_the_stylesheet = middle(parent)

    styled.hide()
    marker = TabMarker(parent, QColor(*theme.HOVER_RGBA), 0)
    marker.slide(parent.rect(), parent.rect())
    marker.travel.pause()  # held: in sight over the whole parent
    assert marker.isVisible() and from_the_stylesheet == middle(parent) != under
    assert theme.HOVER == "rgba(%d, %d, %d, 0.1)" % theme.HOVER_RGBA[:3]
