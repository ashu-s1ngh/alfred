"""The closed pill answers the pointer: its border brightens while the pointer is over it, nothing else.

It is a state the stylesheet draws, set when the pointer enters and cleared when it leaves, not an
animation: the same with motion on and off. A pill hidden with the pointer on it gets no leave (a click
opens the panel over it), so it is put at rest when it is hidden."""

import pytest
from PyQt6.QtCore import QAbstractAnimation, QEvent, QPointF, QRectF, Qt
from PyQt6.QtGui import QEnterEvent, QPainterPath
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QWidget

from ui import motion

BORDER = 1  # pixels, at rest and under the pointer
RUNNING = QAbstractAnimation.State.Running


@pytest.fixture(params=[False, True], ids=["motion off", "motion on"])
def pill(request, make_notch):
    motion.set_enabled(request.param)  # `motion_off` puts it back
    return make_notch().view_collapsed


def point_at(pill):
    """The pointer comes over the pill. The event goes to the pill itself: offscreen, `QTest.mouseMove`
    only sets the cursor's position, and the enter that follows reaches the first window made and no other."""
    here = QPointF(pill.rect().center())
    QApplication.sendEvent(pill, QEnterEvent(here, here, QPointF(pill.mapToGlobal(pill.rect().center()))))


def point_away(pill):
    QApplication.sendEvent(pill, QEvent(QEvent.Type.Leave))


def shot(pill):
    QApplication.processEvents()
    return pill.grab().toImage()


def changed(before, after) -> list:
    assert before.size() == after.size()
    return [(x, y) for x in range(before.width()) for y in range(before.height())
            if before.pixel(x, y) != after.pixel(x, y)]


def within_the_border(pill) -> QPainterPath:
    """Everything the border encloses: the dot, the title, the mode, the target and the fill around them."""
    radius, path = pill.height() / 2 - BORDER, QPainterPath()
    path.addRoundedRect(QRectF(pill.rect()).adjusted(BORDER, BORDER, -BORDER, -BORDER), radius, radius)
    return path


def places(pill) -> list:
    """Where the window, the pill and everything in the pill are, and the pointer's shape over it."""
    return ([pill.window().geometry(), pill.geometry(), pill.cursor().shape()]
            + [child.geometry() for child in pill.findChildren(QWidget)])


def test_the_border_brightens_under_the_pointer_and_nothing_else_changes(pill):
    rest, where = shot(pill), places(pill)
    point_at(pill)
    under = shot(pill)
    lit, inside = changed(rest, under), within_the_border(pill)
    assert lit, "the pill looks the same with the pointer over it"
    assert not [spot for spot in lit if inside.contains(QRectF(*spot, 1, 1))], "it changed inside the border"
    assert all(under.pixelColor(*spot).lightness() > rest.pixelColor(*spot).lightness() for spot in lit)
    # All the way round, and nothing moved to make room for it.
    assert {x for x, _ in lit} == set(range(pill.width()))
    assert {y for _, y in lit} == set(range(pill.height()))
    assert places(pill) == where and pill.cursor().shape() == Qt.CursorShape.PointingHandCursor

    point_away(pill)
    assert shot(pill) == rest and places(pill) == where


def clicked(window):
    QTest.mouseClick(window.view_collapsed, Qt.MouseButton.LeftButton)
    assert window.current_state == "expanded"
    window.collapse()


def opened_from_the_keyboard(window):
    window.toggle_from_keyboard()
    window.toggle_from_keyboard()


def hidden(window):
    window.hide()
    window.show()


def shut_down(window):
    window.shutdown()
    hidden(window)


@pytest.mark.parametrize("gone_and_back", [clicked, opened_from_the_keyboard, hidden, shut_down])
def test_a_pill_hidden_under_the_pointer_is_at_rest_when_it_is_shown_again(pill, qtbot, gone_and_back):
    window, rest, where = pill.window(), shot(pill), places(pill)
    point_at(pill)
    assert shot(pill) != rest
    gone_and_back(window)  # no leave is sent
    qtbot.waitUntil(lambda: window.anim.state() != RUNNING)  # at once with motion off
    assert pill.isVisible() and shot(pill) == rest and places(pill) == where

    point_at(pill)  # and it still answers, also in a window that was shut down
    assert shot(pill) != rest


def test_the_pill_looks_the_same_with_motion_on_and_off(make_notch):
    pictures = []
    for enabled in (False, True):
        motion.set_enabled(enabled)
        pill = make_notch().view_collapsed
        rest = shot(pill)
        point_at(pill)
        pictures.append((rest, shot(pill)))
        assert not [a for a in pill.window().findChildren(QAbstractAnimation) if a.state() == RUNNING]
    assert pictures[0] == pictures[1] and pictures[0][0] != pictures[0][1]
