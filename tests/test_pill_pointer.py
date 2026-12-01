"""The closed pill answers the pointer: its border brightens while the pointer is over it, nothing else.

It is a state the stylesheet draws, set when the pointer enters and cleared when it leaves, not an
animation: the same with motion on and off. A pill hidden with the pointer on it gets no leave (a click
opens the panel over it), so it is put at rest when it is hidden. A panel closed under the pointer gets
none either: the pill is shown at the panel's size, is told the pointer is over it, and shrinks away
from it. So the pill is lit only while the cursor is really over it, asked again whenever its size changes.
A window that moves at the same size (the screen changes under the closed pill) sends the pill nothing at
all: the window asks for it then, while the pill is the view in sight.
A hidden window is told of its move only when it is shown, before its pill is in sight again, and one
shown where it was is told of no move: the window asks once more when it has been shown, the pill in sight.
A minimised window puts its pill at rest as a hidden one does, and restored it is told by the system that
it is shown, which is another event: the window asks at that one too.
A minimised window that moves does not ask: its pill counts as in sight, and nothing of it is seen.

The cursor is where the test says it is, with `cursor_to()`: the harness answers for `QCursor.pos` in
every test (tests/conftest.py, `cursor`), far from every window to begin with, and the real pointer is
never moved."""

import pytest
from PyQt6.QtCore import QAbstractAnimation, QEvent, QPoint, QPointF, QRect, QRectF, Qt
from PyQt6.QtGui import QCursor, QEnterEvent, QPainterPath
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QWidget

from tests.conftest import cursor_to
from tests.test_screen_changes import SECOND_MONITOR, emit, set_primary_screen
from ui import motion

BORDER = 1  # pixels, at rest and under the pointer
RUNNING = QAbstractAnimation.State.Running


@pytest.fixture(params=[False, True], ids=["motion off", "motion on"])
def pill(request, make_notch):
    motion.set_enabled(request.param)  # `motion_off` puts it back
    return make_notch().view_collapsed


def middle(widget) -> QPoint:
    return widget.mapToGlobal(widget.rect().center())


def enter(pill, here: QPoint) -> None:
    """The pill is told that the pointer has come over it, at `here`. The event goes to the pill itself:
    offscreen, `QTest.mouseMove` only sets the cursor's position, and the enter that follows reaches the
    first window made and no other."""
    QApplication.sendEvent(pill, QEnterEvent(QPointF(here), QPointF(here), QPointF(pill.mapToGlobal(here))))


def point_at(pill):
    """The pointer comes over the pill: the cursor is on it, and the pill is told."""
    cursor_to(middle(pill))
    enter(pill, pill.rect().center())


def point_away(pill):
    cursor_to()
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
    cursor_to()  # the pointer is elsewhere by the time the pill is back, and the pill is never told:
    gone_and_back(window)  # no leave is sent
    qtbot.waitUntil(lambda: window.anim.state() != RUNNING)  # at once with motion off
    assert pill.isVisible() and shot(pill) == rest and places(pill) == where

    point_at(pill)  # and it still answers, also in a window that was shut down
    assert shot(pill) != rest


def test_the_pill_looks_the_same_with_motion_on_and_off(make_notch):
    pictures = []
    for enabled in (False, True):
        motion.set_enabled(enabled)
        cursor_to()  # the second window is made where the first one is: under the cursor it would be lit
        pill = make_notch().view_collapsed
        rest = shot(pill)
        point_at(pill)
        pictures.append((rest, shot(pill)))
        assert not [a for a in pill.window().findChildren(QAbstractAnimation) if a.state() == RUNNING]
    assert pictures[0] == pictures[1] and pictures[0][0] != pictures[0][1]


def escape(window):
    QTest.keyClick(window, Qt.Key.Key_Escape)


def close_button(window):
    QTest.mouseClick(window.view_expanded.close_btn, Qt.MouseButton.LeftButton)


def opened(window, qtbot) -> None:
    window.toggle_expand()
    qtbot.waitUntil(lambda: window.current_state == "expanded" and window.anim.state() != RUNNING)


def closed(window, qtbot, close) -> list:
    """The panel is closed as the user closes it, and the window has come to rest.

    On a display Qt tells a widget shown under the cursor that the pointer is over it: the pill, shown at
    the panel's size before the window shrinks. Offscreen it tells nobody, so it is said here, at that
    moment. Returns whether the pill was lit just after it was told: nothing, if it was not told."""
    pill, lit = window.view_collapsed, []

    def shown():
        here = pill.mapFromGlobal(QCursor.pos())
        if pill.rect().contains(here):
            enter(pill, here)
            lit.append(pill.property("hovered"))

    window.stack.currentChanged.connect(shown)
    close(window)
    window.stack.currentChanged.disconnect(shown)
    qtbot.waitUntil(lambda: window.current_state == "collapsed" and window.anim.state() != RUNNING)
    return lit


@pytest.mark.parametrize("close, rests_on", [(escape, lambda window: window.view_expanded),
                                             (close_button, lambda window: window.view_expanded.close_btn)],
                         ids=["Escape with the pointer in the panel", "the close button with the pointer on it"])
def test_a_panel_closed_under_the_pointer_leaves_a_pill_at_rest(pill, qtbot, close, rests_on):
    window, rest, where = pill.window(), shot(pill), places(pill)
    landing = QRect(pill.mapToGlobal(QPoint()), pill.size())
    opened(window, qtbot)
    cursor_to(middle(rests_on(window)))
    assert window.geometry().contains(QCursor.pos()) and not landing.contains(QCursor.pos())

    assert closed(window, qtbot, close) == [True], "the pill was not lit while it lay under the pointer"
    # It has shrunk away from the pointer, and no leave was sent.
    assert not pill.property("hovered") and shot(pill) == rest and places(pill) == where

    point_at(pill)  # and it still answers
    assert shot(pill) != rest


def test_a_panel_closed_with_the_pointer_where_the_pill_lands_leaves_it_lit(pill, qtbot):
    window, rest, where = pill.window(), shot(pill), places(pill)
    point_at(pill)
    lit, landing = shot(pill), QCursor.pos()
    opened(window, qtbot)  # over the pill: it is hidden, and at rest
    assert not pill.property("hovered") and QCursor.pos() == landing

    assert closed(window, qtbot, escape) == [True]
    assert pill.property("hovered") is True and shot(pill) == lit != rest and places(pill) == where

    point_away(pill)
    assert shot(pill) == rest


def test_an_enter_that_arrives_once_the_pointer_has_gone_lights_nothing(pill):
    """What an enter says was true when it was sent. The cursor is asked where it is now."""
    rest = shot(pill)
    assert not pill.rect().contains(pill.mapFromGlobal(QCursor.pos()))
    enter(pill, pill.rect().center())
    assert not pill.property("hovered") and shot(pill) == rest


# --- a window that moves and keeps its size: no resize reaches the pill, and no enter or leave

def by_hand(window, monkeypatch, qapp):
    """`window.move()`. Returns where the window will be, and the move, not yet made."""
    target = window.geometry().translated(37, 300)
    return target, lambda: window.move(target.topLeft())


def by_a_change_of_screen(window, monkeypatch, qapp):
    """The primary screen is another one and Qt says its area changed: `reposition()` moves the window."""
    real = qapp.primaryScreen()  # fetched before it is replaced
    set_primary_screen(monkeypatch, SECOND_MONITOR)
    return window._target_rect(window.current_state), lambda: emit(qapp, real, "availableGeometryChanged")


ROUTES = pytest.mark.parametrize("route", [by_hand, by_a_change_of_screen])


def middle_once_moved(pill, target: QRect) -> QPoint:
    """Where the middle of the pill is on the screen once its window is at `target`."""
    return middle(pill) + target.topLeft() - pill.window().geometry().topLeft()


@ROUTES
def test_a_lit_pill_whose_window_moves_away_from_the_pointer_is_at_rest(pill, monkeypatch, qapp, route):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    assert shot(pill) != rest
    target, move = route(window, monkeypatch, qapp)
    assert target.size() == window.size() and not target.contains(QCursor.pos())

    move()  # the cursor stays where it was, and no leave is sent
    assert window.geometry() == target
    assert not pill.property("hovered") and shot(pill) == rest


@ROUTES
def test_a_pill_whose_window_moves_under_the_pointer_is_lit(pill, monkeypatch, qapp, route):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    lit = shot(pill)
    point_away(pill)
    target, move = route(window, monkeypatch, qapp)
    cursor_to(middle_once_moved(pill, target))
    assert target.size() == window.size() and not pill.property("hovered")  # nothing has moved yet

    move()  # no enter is sent
    assert window.geometry() == target and QCursor.pos() == middle(pill)
    assert pill.property("hovered") is True and shot(pill) == lit != rest

    point_away(pill)
    assert shot(pill) == rest


@ROUTES
def test_a_move_of_the_open_panel_does_not_light_the_pill_hidden_behind_it(pill, qtbot, monkeypatch, qapp,
                                                                           route):
    window = pill.window()
    opened(window, qtbot)
    target, move = route(window, monkeypatch, qapp)
    cursor_to(middle_once_moved(pill, target))  # the hidden pill keeps its size, at the top left of the panel

    move()
    assert window.geometry() == target and pill.rect().contains(pill.mapFromGlobal(QCursor.pos()))
    assert not pill.isVisible() and not pill.property("hovered")


# --- a window that was hidden: shown again, the pill is told that it is shown and nothing else

# The window asks, once it is shown. The pill's own `showEvent` is too early: until the window is on screen
# again its native window is where it was before the move, and `mapFromGlobal` answers for that place.


@ROUTES
def test_a_pill_shown_under_the_pointer_after_its_hidden_window_moved_is_lit(pill, monkeypatch, qapp, route):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    lit = shot(pill)
    point_away(pill)
    window.hide()
    target, move = route(window, monkeypatch, qapp)
    cursor_to(middle_once_moved(pill, target))
    move()
    assert window.geometry() == target and not pill.property("hovered")  # hidden: at rest whatever is over it

    window.show()  # no enter is sent
    assert QCursor.pos() == middle(pill)
    assert pill.property("hovered") is True and shot(pill) == lit != rest


@ROUTES
def test_a_lit_pill_whose_window_is_hidden_and_moved_away_is_at_rest_when_shown(pill, monkeypatch, qapp,
                                                                                route):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    assert shot(pill) != rest
    window.hide()  # no leave is sent, and the cursor stays where it was
    target, move = route(window, monkeypatch, qapp)
    assert not target.contains(QCursor.pos())
    move()

    window.show()
    assert window.geometry() == target
    assert not pill.property("hovered") and shot(pill) == rest


def test_a_pill_hidden_and_shown_again_under_a_pointer_that_rests_is_lit(pill):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    lit, where = shot(pill), places(pill)
    window.hide()
    assert not pill.property("hovered")  # hidden: at rest

    window.show()  # where it was; the cursor has not moved, and no enter is sent
    assert pill.property("hovered") is True and shot(pill) == lit != rest and places(pill) == where

    point_away(pill)
    assert shot(pill) == rest


def test_an_open_panel_hidden_and_shown_again_does_not_light_the_pill_hidden_behind_it(pill, qtbot):
    window = pill.window()
    opened(window, qtbot)
    window.hide()
    cursor_to(middle(pill))  # the hidden pill keeps its size, at the top left of the panel

    window.show()  # still open
    assert window.current_state == "expanded" and pill.rect().contains(pill.mapFromGlobal(QCursor.pos()))
    assert not pill.isVisible() and not pill.property("hovered")


# --- a window that was minimised: restored, the system shows it, and the window is told of no ShowToParent

def test_a_pill_minimised_and_restored_under_a_pointer_that_rests_is_lit(pill):
    window, rest = pill.window(), shot(pill)
    point_at(pill)
    lit, where = shot(pill), places(pill)
    window.showMinimized()
    QApplication.processEvents()
    assert window.isMinimized() and not pill.property("hovered")  # minimised: at rest

    window.showNormal()  # where it was; the cursor has not moved, and no enter is sent
    QApplication.processEvents()
    assert not window.isMinimized() and QCursor.pos() == middle(pill)
    assert pill.property("hovered") is True and shot(pill) == lit != rest and places(pill) == where

    point_away(pill)
    assert shot(pill) == rest


@ROUTES
def test_a_window_moved_while_minimised_does_not_light_its_pill(pill, monkeypatch, qapp, route):
    window = pill.window()
    point_at(pill)
    assert pill.property("hovered") is True
    window.showMinimized()
    QApplication.processEvents()
    assert window.isMinimized() and not pill.property("hovered")  # minimised: at rest
    target, move = route(window, monkeypatch, qapp)

    move()  # the cursor stays where the pill was, and offscreen the pill still answers for that place
    QApplication.processEvents()
    assert window.isMinimized() and window.geometry() == target
    assert not pill.property("hovered")
