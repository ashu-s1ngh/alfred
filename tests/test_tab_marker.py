"""The tab marker: a rounded rect of one colour that travels from one place in its parent to another.

It is a widget of its own, on a plain parent here. With motion off a slide is over when it is asked for.
An animation is stepped with `setCurrentTime`, never waited for."""

import pytest
from PyQt6 import sip
from PyQt6.QtCore import QAbstractAnimation, QEasingCurve, QEvent, QObject, QPoint, QRect, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QPushButton, QWidget

from tests.test_veil import Parent, later, open_panel, settle
from ui import motion, theme
from ui.notch import TAB_COPILOT, TAB_DEALS, TAB_PRIVACY, NotchWindow
from ui.widgets import TabMarker, button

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


class Heard(QObject):
    """The kinds of the events that reach `widget`, in order."""

    def __init__(self, widget):
        super().__init__(widget)
        self.kinds = []
        widget.installEventFilter(self)

    def eventFilter(self, watched, event):
        self.kinds.append(event.type())
        return False


@pytest.mark.usefixtures("motion_on")
def test_a_parent_resized_half_way_through_a_travel_stops_it_and_leaves_it_hidden(marker, parent):
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    before, heard = parent.size(), Heard(parent)
    assert parent.isVisible() and marker.isVisible() and marker.travel.state() == RUNNING

    parent.resize(before.width() + 40, before.height())  # wider, as the bar of a panel that is opening
    assert QEvent.Type.Resize in heard.kinds and QEvent.Type.Move not in heard.kinds  # told at once, of that
    assert marker.travel.state() == STOPPED and marker.isHidden()


@pytest.mark.usefixtures("motion_on")
def test_a_parent_moved_half_way_through_a_travel_leaves_it_running_where_it_is(marker, parent):
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    on_its_way, at, size = marker.geometry(), parent.pos(), parent.size()
    heard = Heard(parent)
    assert parent.isVisible() and marker.isVisible() and marker.travel.state() == RUNNING

    parent.move(at.x() + 40, at.y() + 30)  # as the bar is with its window: every place in it is as it was
    assert parent.pos() != at and parent.size() == size
    assert QEvent.Type.Move in heard.kinds and QEvent.Type.Resize not in heard.kinds  # told at once, of that
    assert marker.travel.state() == RUNNING and marker.isVisible() and marker.geometry() == on_its_way


@pytest.mark.usefixtures("motion_on")
def test_a_parent_resized_out_of_sight_stops_the_travel_as_it_is_shown_again(marker, parent):
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    parent.hide()
    before, heard = parent.size(), Heard(parent)
    assert marker.travel.state() == RUNNING and not marker.isVisible() and not marker.isHidden()  # on its way

    parent.resize(before.width() + 40, before.height())
    assert parent.size() != before and QEvent.Type.Resize not in heard.kinds  # a hidden one is told later
    assert marker.travel.state() == RUNNING

    parent.show()
    assert heard.kinds.index(QEvent.Type.Resize) < heard.kinds.index(QEvent.Type.Show)  # told, and first
    assert marker.travel.state() == STOPPED and marker.isHidden()  # not back in sight, its places stale


@pytest.mark.usefixtures("motion_on")
def test_the_resize_that_stops_a_travel_reaches_the_parent_s_own_resize_event_all_the_same(qtbot):
    parent = Parent()  # the veil's: it keeps the size its own resizeEvent() was told last
    parent.resize(200, 40)
    qtbot.addWidget(parent)
    marker = TabMarker(parent, COLOR, RADIUS)
    parent.show()
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    before, parent.resized_to = parent.size(), None  # what it was told as it was shown is forgotten
    assert parent.isVisible() and marker.travel.state() == RUNNING

    parent.resize(before.width() + 40, before.height())
    assert marker.travel.state() == STOPPED  # by this resize: the marker listened to it
    assert parent.resized_to == parent.size() != before  # and took it from nobody: the parent's own was told


@pytest.mark.usefixtures("motion_on")
def test_on_its_way_it_is_its_colour_and_the_parent_beside_it_is_the_parent_s(marker, parent):
    under = "#607080"
    parent.setStyleSheet("background-color: %s" % under)
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    marker.travel.pause()  # held half way
    place = marker.geometry()
    beside = QPoint(place.left() // 2, place.center().y())  # half way from the parent's edge to the marker
    assert marker.isVisible() and parent.rect().contains(beside) and place.left() - beside.x() > RADIUS

    image = parent.grab().toImage()
    assert image.pixelColor(place.center()).name() == COLOR.name() != under
    assert image.pixelColor(beside).name() == under


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("radius", [RADIUS, 0])  # 0: the corners are the marker's: the radius cuts them
def test_on_its_way_its_corners_are_cut_by_its_radius_and_the_parent_is_seen_in_them(parent, radius):
    under = "#607080"
    parent.setStyleSheet("background-color: %s" % under)
    marker = TabMarker(parent, COLOR, radius)
    parent.show()
    marker.slide(START, END)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    marker.travel.pause()  # held half way
    place = marker.geometry()
    corners = [place.topLeft(), place.topRight(), place.bottomLeft(), place.bottomRight()]
    assert marker.isVisible() and all(parent.rect().contains(corner) for corner in corners)

    image = parent.grab().toImage()
    assert image.pixelColor(place.center()).name() == COLOR.name() != under
    assert {image.pixelColor(corner).name() for corner in corners} == {under if radius else COLOR.name()}


@pytest.mark.usefixtures("motion_on")
def test_on_its_way_it_lies_under_a_sibling_made_before_it_and_takes_no_click(parent, qtbot):
    tab = QPushButton("Brief", parent)
    tab.setStyleSheet("background: transparent; border: none; color: #ffffff")
    tab.setGeometry(60, 4, 80, 30)
    clicks = []
    tab.clicked.connect(lambda: clicks.append("tab"))
    marker = TabMarker(parent, COLOR, RADIUS)  # made after the tab: on top of it, were it not lowered
    parent.show()
    marker.slide(QRect(0, 0, 150, 40), QRect(50, 0, 150, 40))
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    marker.travel.pause()  # held on its way, over the whole tab
    place, at = marker.geometry(), tab.geometry()
    assert marker.isVisible() and place.contains(at) and place.x() not in (0, 50)

    image = parent.grab().toImage()
    across, down = range(at.left(), at.right() + 1), range(at.top(), at.bottom() + 1)
    seen = {image.pixelColor(x, y).name() for x in across for y in down}
    assert image.pixelColor(at.topLeft()).name() == COLOR.name()  # the marker, seen through the tab
    assert seen - {COLOR.name()}  # and the tab's title, drawn over the marker

    # On the window, not on the tab: Qt itself finds the widget under the point
    qtbot.mouseClick(parent.windowHandle(), Qt.MouseButton.LeftButton, pos=at.center())
    assert clicks == ["tab"]


@pytest.mark.usefixtures("motion_on")
def test_on_its_way_it_takes_no_click_even_when_it_is_raised_over_a_sibling(parent, qtbot):
    under = "#607080"
    tab = QPushButton("Brief", parent)
    tab.setStyleSheet("background-color: %s; border: none; color: #ffffff" % under)  # nothing seen through it
    tab.setGeometry(60, 4, 80, 30)
    clicks = []
    tab.clicked.connect(lambda: clicks.append("tab"))
    marker = TabMarker(parent, COLOR, RADIUS)
    parent.show()
    marker.slide(QRect(0, 0, 150, 40), QRect(50, 0, 150, 40))
    marker.raise_()  # slide() put it under the tab: over it, only the attribute keeps it from a click
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    marker.travel.pause()  # held on its way, over the whole tab
    place, at, order = marker.geometry(), tab.geometry(), parent.children()
    assert marker.isVisible() and place.contains(at) and order.index(marker) > order.index(tab)
    assert parent.grab().toImage().pixelColor(at.center()).name() == COLOR.name() != under  # tab covered

    # On the window, not on the tab: Qt itself finds the widget under the point
    qtbot.mouseClick(parent.windowHandle(), Qt.MouseButton.LeftButton, pos=at.center())
    assert clicks == ["tab"]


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


def test_a_checked_tab_that_is_sliding_has_no_fill_of_its_own(parent):
    under = "#607080"
    parent.setObjectName("Under")
    parent.setStyleSheet(theme.GLOBAL_STYLE + "#Under { background-color: %s; }" % under)
    tab = button("Brief", variant="tab", checkable=True)
    tab.setParent(parent)
    tab.setGeometry(20, 4, 100, 30)
    tab.setChecked(True)
    styled = QWidget(parent)  # the hover fill over the parent's colour, to compare with
    styled.setStyleSheet("background-color: %s" % theme.HOVER)
    styled.setGeometry(150, 4, 40, 30)
    parent.show()

    def seen() -> tuple:
        """The tab's colour 8 px in from its left edge, half way down (the title is in its middle
        third and the corners' radius is 6), the hover fill beside it, and the tab's size hint."""
        image = parent.grab().toImage()
        return image.pixelColor(28, 19).name(), image.pixelColor(170, 19).name(), tab.sizeHint()

    filled = seen()
    assert filled[0] == filled[1] != under
    theme.set_property(tab, "sliding", True)  # sets it, then unpolishes and polishes the button
    assert seen() == (under, filled[1], filled[2])
    theme.set_property(tab, "sliding", False)
    assert seen() == filled


def test_a_checked_tab_that_is_held_down_shows_the_pressed_fill_while_it_slides_too(parent):
    under = "#607080"
    parent.setObjectName("Under")
    parent.setStyleSheet(theme.GLOBAL_STYLE + "#Under { background-color: %s; }" % under)
    tab = button("Brief", variant="tab", checkable=True)
    tab.setParent(parent)
    tab.setGeometry(20, 4, 100, 30)
    tab.setChecked(True)
    parent.show()

    def seen() -> str:
        """The tab's colour 8 px in from its left edge, half way down: clear of its title and corners."""
        return parent.grab().toImage().pixelColor(28, 19).name()

    checked = seen()
    tab.setDown(True)  # held down: `:pressed` in the stylesheet
    pressed = seen()
    assert len({under, checked, pressed}) == 3  # three fills, each told from the others
    theme.set_property(tab, "sliding", True)
    assert tab.isDown() and seen() == pressed  # a press is answered at once: the more exact rule wins
    tab.setDown(False)
    assert seen() == under  # let go on the way: no fill of its own again


# In the panel: one marker on the tab bar, slid from the old tab's button to the new one's on a switch.

def marker_and_places(notch) -> tuple:
    """The panel's marker and where each tab button is in the bar."""
    view = notch.view_expanded
    return view.tab_marker, [tab.geometry() for tab in view.tab_buttons]


@pytest.mark.usefixtures("motion_on")
def test_a_tab_switch_in_the_open_panel_slides_the_marker_from_the_old_tab_to_the_new(notch):
    open_panel(notch)
    notch.show_tab(TAB_DEALS)
    settle(notch)
    marker, places = marker_and_places(notch)
    old, new = places[TAB_COPILOT], places[TAB_DEALS]
    assert marker.isVisible() and marker.travel.state() == RUNNING and old != new
    assert (marker.travel.startValue(), marker.travel.endValue()) == (old, new)

    tabs = notch.view_expanded.tab_buttons
    bar, order = marker.parentWidget(), marker.parentWidget().children()
    assert all(tab.parentWidget() is bar for tab in tabs) and bar.layout().indexOf(marker) == -1
    assert order.index(marker) < min(order.index(tab) for tab in tabs)  # drawn first: under the titles

    marker.travel.setCurrentTime(marker.travel.duration())
    assert marker.isHidden() and marker.travel.state() == STOPPED and marker.geometry() == new


def test_with_motion_off_a_tab_switch_leaves_the_marker_hidden_at_the_new_tab(notch):
    open_panel(notch)
    for tab in (TAB_DEALS, TAB_PRIVACY, TAB_COPILOT):
        notch.show_tab(tab)
        marker, places = marker_and_places(notch)
        assert marker.isHidden() and marker.travel.state() == STOPPED and marker.geometry() == places[tab]


@pytest.mark.usefixtures("motion_on")
def test_a_switch_to_the_tab_already_shown_slides_nothing(notch):
    open_panel(notch)
    notch.show_tab(notch.current_tab())
    marker, _ = marker_and_places(notch)
    assert marker.isHidden() and marker.travel.state() == STOPPED


@pytest.mark.usefixtures("motion_on")
def test_a_tab_chosen_while_the_notch_is_collapsed_slides_nothing(notch):
    notch.show_tab(TAB_DEALS)
    marker, _ = marker_and_places(notch)
    assert (notch.current_state, notch.current_tab()) == ("expanded", TAB_DEALS)
    assert marker.isHidden() and marker.travel.state() == STOPPED


def sliding(notch) -> list:
    """The tabs whose button has the `sliding` property set and true."""
    return [index for index, tab in enumerate(notch.view_expanded.tab_buttons) if tab.property("sliding")]


def beside_the_title(notch, tab) -> str:
    """The colour seen in the bar 8 px into the button of `tab`, half way down: clear of its title,
    which is in its middle, and of its corners, whose radius is 6."""
    marker, places = marker_and_places(notch)
    at = QPoint(places[tab].left() + 8, places[tab].center().y())
    return marker.parentWidget().grab().toImage().pixelColor(at).name(QColor.NameFormat.HexArgb)


@pytest.mark.usefixtures("motion_on")
def test_while_the_marker_travels_the_checked_tab_has_no_fill_of_its_own(notch):
    open_panel(notch)
    unchecked, checked = beside_the_title(notch, TAB_DEALS), beside_the_title(notch, TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    settle(notch)
    marker, _ = marker_and_places(notch)
    assert marker.travel.state() == RUNNING and sliding(notch) == [TAB_DEALS]
    assert beside_the_title(notch, TAB_DEALS) == unchecked != checked  # the marker is still at the old tab

    marker.travel.setCurrentTime(marker.travel.duration())
    assert sliding(notch) == [] and beside_the_title(notch, TAB_DEALS) == checked


@pytest.mark.usefixtures("motion_on")
def test_a_second_switch_during_a_slide_takes_the_fill_from_the_tab_checked_now_alone(notch):
    open_panel(notch)
    notch.show_tab(TAB_DEALS)
    marker, _ = marker_and_places(notch)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    assert marker.travel.state() == RUNNING and sliding(notch) == [TAB_DEALS]

    notch.show_tab(TAB_PRIVACY)
    assert marker.travel.state() == RUNNING and sliding(notch) == [TAB_PRIVACY]
    marker.travel.setCurrentTime(marker.travel.duration())
    assert sliding(notch) == []


def test_with_motion_off_a_tab_switch_leaves_the_new_tab_with_its_fill(notch):
    open_panel(notch)
    checked = beside_the_title(notch, TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    assert sliding(notch) == [] and beside_the_title(notch, TAB_DEALS) == checked
    assert beside_the_title(notch, TAB_COPILOT) != checked


@pytest.mark.usefixtures("motion_on")
def test_in_the_panel_the_marker_is_the_checked_fill_and_its_corners_are_cut_as_the_tab_rule_s_are(notch):
    open_panel(notch)
    unchecked, checked = beside_the_title(notch, TAB_DEALS), beside_the_title(notch, TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    settle(notch)
    marker, places = marker_and_places(notch)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    marker.travel.pause()  # held half way: the tab is still `sliding`, the marker is the only fill
    place = marker.geometry()
    inside = QPoint(place.center().x(), place.top() + 1)  # under its top edge: clear of every title
    edge = QPoint(place.left() + 6, place.top())  # on its top edge, the first that a radius of 6 leaves whole
    corners = [place.topLeft(), place.topRight(), place.bottomLeft(), place.bottomRight()]
    assert marker.isVisible() and sliding(notch) == [TAB_DEALS] and place not in places
    assert all(marker.parentWidget().rect().contains(corner) for corner in corners)

    image = marker.parentWidget().grab().toImage()
    seen = [image.pixelColor(at).name(QColor.NameFormat.HexArgb) for at in [inside, edge, *corners]]
    assert seen == [checked] * 2 + [unchecked] * 4 and checked != unchecked  # a corner: the bar, no fill


def test_at_the_end_of_a_slide_the_bar_is_the_picture_the_stylesheet_gives_with_no_motion(notch):
    notch.show_tab(TAB_DEALS)  # chosen while collapsed: the panel opens on it and nothing has ever slid
    settle(notch)
    marker, _ = marker_and_places(notch)
    bar = marker.parentWidget()
    reference = bar.grab().toImage()  # the stylesheet's own: no marker was shown, no `sliding` was set

    notch.show_tab(TAB_COPILOT)
    notch.show_tab(TAB_DEALS)  # a switch in the open panel with motion off
    assert bar.grab().toImage() == reference

    notch.show_tab(TAB_COPILOT)
    motion.set_enabled(True)  # the same switch in the same window, now with the slide
    notch.show_tab(TAB_DEALS)
    settle(notch)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    half_way = bar.grab().toImage()
    assert marker.isVisible() and sliding(notch) == [TAB_DEALS] and half_way != reference
    assert (half_way.size(), half_way.format()) == (reference.size(), reference.format())  # a real `!=`

    marker.travel.setCurrentTime(marker.travel.duration())
    assert marker.isHidden() and bar.grab().toImage() == reference


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("second", [TAB_PRIVACY, TAB_COPILOT])  # on to a third tab, and back to the first
def test_a_second_switch_during_a_slide_starts_from_where_the_marker_is(notch, second):
    open_panel(notch)
    notch.show_tab(TAB_DEALS)
    marker, places = marker_and_places(notch)
    marker.travel.setCurrentTime(marker.travel.duration() // 2)
    on_its_way = marker.geometry()
    assert marker.isVisible() and on_its_way not in places

    notch.show_tab(second)
    assert marker.isVisible() and marker.geometry() == on_its_way  # no jump to the tab it never reached
    assert marker.travel.state() == RUNNING and marker.travel.currentTime() == 0  # its whole time again
    assert (marker.travel.startValue(), marker.travel.endValue()) == (on_its_way, places[second])

    marker.travel.setCurrentTime(marker.travel.duration())
    assert marker.isHidden() and marker.travel.state() == STOPPED
    assert marker.geometry() == places[second] == marker_and_places(notch)[1][second]


@pytest.mark.usefixtures("motion_on", "capture")
@pytest.mark.parametrize("delete", [sip.delete, later])
def test_a_window_deleted_during_a_slide_takes_the_marker_and_its_running_travel_and_nothing_is_raised(
        qtbot, qtlog, delete):
    window = NotchWindow()  # its own: pytest-qt raises at teardown on a window of its own that is gone
    window.show()
    open_panel(window)
    window.show_tab(TAB_DEALS)
    marker = window.view_expanded.tab_marker
    travel, heard = marker.travel, []
    travel.setCurrentTime(travel.duration() // 2)
    travel.stateChanged.connect(lambda state: heard.append((state, sliding(window))))  # after the view's
    logged = len(qtlog.records)
    assert travel.state() == RUNNING and marker.isVisible() and sliding(window) == [TAB_DEALS]

    with qtbot.captureExceptions() as raised:  # in a slot too: Qt changes the state of a travel it destroys
        delete(window)  # with no shutdown() before it: that stops the travel, and none is left to destroy
    assert sip.isdeleted(window) and sip.isdeleted(marker) and sip.isdeleted(travel)
    assert heard == [(STOPPED, [TAB_DEALS])]  # said, and the view's slot was not run: the tab is as it was
    assert raised == [] and len(qtlog.records) == logged


@pytest.mark.usefixtures("motion_on")
def test_a_switch_while_the_panel_opens_stops_the_marker_when_its_bar_grows_and_the_tab_has_its_fill(notch):
    notch.toggle_expand()
    notch.anim.setCurrentTime(50)  # on its way open: the bar is narrower than it will be
    unchecked, checked = beside_the_title(notch, TAB_DEALS), beside_the_title(notch, TAB_COPILOT)
    notch.show_tab(TAB_DEALS)
    marker, places = marker_and_places(notch)
    aimed = marker.travel.endValue()
    assert marker.travel.state() == RUNNING and sliding(notch) == [TAB_DEALS] and unchecked != checked
    assert aimed == places[TAB_DEALS] and notch.anim.state() == RUNNING  # the window is growing still

    notch.anim.setCurrentTime(80)  # of the growth the switch began again, to the height of the new tab
    assert marker_and_places(notch)[1][TAB_DEALS] != aimed  # the bar grew: the tab left the place aimed at
    assert marker.travel.state() == STOPPED and marker.isHidden() and sliding(notch) == []
    assert beside_the_title(notch, TAB_DEALS) == checked  # its own fill, where it is now


def test_a_panel_collapsed_during_a_slide_and_opened_again_inside_it_opens_with_no_marker_on_its_way(notch):
    notch.show_tab(TAB_DEALS)  # chosen while collapsed: the panel opens on it and nothing has ever slid
    settle(notch)
    marker, _ = marker_and_places(notch)
    bar = marker.parentWidget()
    reference, wide = bar.grab().toImage(), bar.width()  # the stylesheet's own picture, at the open size

    notch.show_tab(TAB_COPILOT)
    motion.set_enabled(True)  # the switch back in the same window, now with the slide
    notch.show_tab(TAB_DEALS)
    settle(notch)
    marker.travel.setCurrentTime(60)
    assert marker.isVisible() and marker.travel.state() == RUNNING and sliding(notch) == [TAB_DEALS]

    notch.collapse()
    settle(notch)
    assert notch.current_state == "collapsed" and not marker.isVisible()
    assert marker.travel.state() == RUNNING and not marker.isHidden()  # out of sight with the panel alone

    notch.toggle_expand()
    assert marker.travel.state() == STOPPED and marker.isHidden()  # at once: the bar is resized when shown
    notch.anim.setCurrentTime(50)
    assert notch.anim.state() == RUNNING and bar.isVisible() and bar.width() < wide  # on its way open
    assert marker.travel.state() == STOPPED and marker.isHidden() and sliding(notch) == []
    settle(notch)
    assert bar.width() == wide and bar.grab().toImage() == reference
