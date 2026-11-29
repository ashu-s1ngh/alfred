"""The veil: one colour painted over a widget, opaque and then clearing. What is under it seems to arrive.

It is a widget of its own, on a plain parent here. With motion off a lift is over when it is asked for.
An animation is stepped with `setCurrentTime`, never waited for."""

import pytest
from PyQt6.QtCore import QAbstractAnimation, QEasingCurve, QPoint
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel, QWidget

from ui import motion
from ui.widgets import Veil

RUNNING, STOPPED = QAbstractAnimation.State.Running, QAbstractAnimation.State.Stopped
COLOR = QColor("#204060")


@pytest.fixture
def parent(qtbot):
    widget = QWidget()
    widget.resize(60, 40)
    inside = QLabel("under", widget)
    inside.setStyleSheet("background: #c08040; color: white")
    inside.setGeometry(widget.rect())
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def veil(parent):
    veil = Veil(parent, COLOR)
    parent.show()  # after the veil is made: a child that was never hidden is shown with its parent
    return veil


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
