"""A button in one tab that opens another: Open Matrix, Negotiate & Estimate, Log Deal, Back to meeting.
Qt hands the focus of the pressed button to a control of the tab it opens: the one that had it there
last, or the first. On a panel that ends at the bottom of the screen the tab is scrolled to that control
when it lies out of view, unless the mouse pressed the button: its user is not looking for the focus.
In every other case a tab opens at its top.

The tab bar opens tabs too, and there the focus stays where it was when a click gives a button none, as
on a Mac: in the old tab, from where Qt hands it to a control of the new one. The mouse still opens the
tab at its top, also when the tab is the open one already.

The same holds for the panel collapsed to the pill and opened again, where the focus goes back to the
control that had it: opened from the keyboard of the active window the tab is scrolled to that control,
opened in any other way it starts at its top."""

import pytest
from PyQt6.QtCore import QEvent, QObject, QPoint, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QPushButton, QWidget

from tests.test_panel_fits_screen import LAPTOP, SHORT, fill, needed, settle, shown_area
from tests.test_panel_keyboard import controls, focus, in_view, open_on, press, press_toggle
from ui.notch import TAB_COPILOT, TAB_DEALS, TAB_NEGOTIATION, TAB_PRIVACY, TOGGLE_HOTKEY

OPENERS = {"OpenMatrixBtn": (TAB_COPILOT, TAB_NEGOTIATION), "EstimateBtn": (TAB_COPILOT, TAB_NEGOTIATION),
           "LogDealBtn": (TAB_NEGOTIATION, TAB_DEALS), "BackToMeetingBtn": (TAB_PRIVACY, TAB_COPILOT)}
LEFT = Qt.MouseButton.LeftButton

any_opener = pytest.mark.parametrize("name", OPENERS)


@pytest.fixture
def window(make_notch, fake_session):
    """A session, so that Start/Stop Listening is the first control of its tab."""
    return make_notch(session=fake_session)


def tab_to(window, control):
    """The focus on `control` of the open tab by presses of Tab from the tab bar, as a keyboard brings it."""
    focus(window, window.view_expanded.tab_buttons[window.current_tab()])
    for _ in controls(window, window.current_tab()):
        press(window, Qt.Key.Key_Tab)
        if window.focusWidget() is control:
            return
    raise AssertionError(f"Tab never reached {control.objectName()}")


def on_opener(window, qapp, monkeypatch, screen, name, last=False) -> int:
    """The focus on the button `name`, in its tab on `screen`; returns the tab the button opens.
    With `last`, that tab had the focus before, on its last control."""
    source, target = OPENERS[name]
    open_on(window, qapp, monkeypatch, screen, target if last else source)
    if last:
        tab_to(window, controls(window, target)[-1])
        window.show_tab(source)
        settle(window, qapp)
    tab_to(window, window.findChild(QPushButton, name))
    return target


def mouse_to(window, button):
    """The focus on `button` by the mouse and no click: it is let go of beside the button."""
    shown_area(window).ensureWidgetVisible(button)
    QTest.mousePress(button, LEFT)
    QTest.mouseRelease(button, LEFT, pos=QPoint(-1, -1))
    assert window.focusWidget() is button


def at_top(area) -> bool:
    return area.verticalScrollBar().value() == 0 and area.widget().pos() == QPoint(0, 0)


def like_a_mac(*buttons):
    """A click gives these buttons no focus, as on a Mac. Offscreen Qt gives it, as Windows does."""
    for button in buttons:
        button.setFocusPolicy(Qt.FocusPolicy.TabFocus)


def far_below(window, qapp, monkeypatch):
    """The Negotiation tab on a short screen with the focus on its last control, far below its top;
    returns that control, the area of the tab and its bar."""
    area = open_on(window, qapp, monkeypatch, SHORT, TAB_NEGOTIATION)
    control = window.negotiation.copy_quote_btn
    tab_to(window, control)
    assert in_view(area, control) and not at_top(area)
    return control, area, area.verticalScrollBar()


class Releases(QObject):
    """Counts the releases of the mouse that reach `widget`."""

    def __init__(self, widget):
        super().__init__(widget)
        self.count = 0
        widget.installEventFilter(self)

    def eventFilter(self, watched, event):
        self.count += event.type() == QEvent.Type.MouseButtonRelease
        return False


# ---- a capped panel: the tab is scrolled to the control that gets the focus

@any_opener
@pytest.mark.parametrize("last", [False, True], ids=["the first control", "the one focused there last"])
def test_space_on_a_button_that_opens_a_tab_leaves_the_focus_in_view(window, qapp, monkeypatch, name, last):
    target = on_opener(window, qapp, monkeypatch, SHORT, name, last)
    press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    assert window.current_tab() == target
    assert window.focusWidget() is controls(window, target)[-1 if last else 0]
    assert in_view(shown_area(window), window.focusWidget())


def test_space_scrolls_the_tab_also_when_the_mouse_had_put_the_focus_on_the_button(window, qapp, monkeypatch):
    area = open_on(window, qapp, monkeypatch, SHORT)
    mouse_to(window, window.copilot.estimate_btn)
    assert window.current_tab() == TAB_COPILOT and not at_top(area)  # no click: the tab keeps its place
    press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    lever = controls(window, TAB_NEGOTIATION)[0]
    assert window.focusWidget() is lever and in_view(shown_area(window), lever)


def test_a_click_made_in_code_is_not_the_mouse_and_scrolls_the_tab(window, qapp, monkeypatch):
    on_opener(window, qapp, monkeypatch, SHORT, "EstimateBtn")
    window.copilot.estimate_btn.click()
    settle(window, qapp)
    lever = controls(window, TAB_NEGOTIATION)[0]
    assert window.focusWidget() is lever and in_view(shown_area(window), lever)


def test_a_tab_that_only_just_stopped_fitting_is_scrolled_to_the_focus_too(window, qapp, monkeypatch):
    open_on(window, qapp, monkeypatch, LAPTOP)
    fill(window)
    settle(window, qapp)
    assert needed(window) > LAPTOP.height()
    tab_to(window, window.copilot.save_deal_btn)
    window.show_tab(TAB_PRIVACY)
    settle(window, qapp)
    assert needed(window) < LAPTOP.height()
    tab_to(window, window.privacy.back_btn)
    press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    assert window.focusWidget() is window.copilot.save_deal_btn
    assert in_view(shown_area(window), window.copilot.save_deal_btn)


# ---- and every other tab still opens at its top

@any_opener
@pytest.mark.parametrize("reached", ["by Tab before", "by the click"])
def test_a_click_on_a_button_that_opens_a_tab_opens_it_at_its_top(window, qapp, monkeypatch, name, reached):
    target = on_opener(window, qapp, monkeypatch, SHORT, name, last=True)
    button = window.findChild(QPushButton, name)
    if reached == "by the click":
        focus(window, window.view_expanded.close_btn)
    assert button.focusPolicy() == Qt.FocusPolicy.StrongFocus  # as on Windows; on a Mac a click gives none
    QTest.mouseClick(button, LEFT)
    settle(window, qapp)
    area = shown_area(window)
    assert window.current_tab() == target and at_top(area)
    assert window.focusWidget() is controls(window, target)[-1] and not in_view(area, window.focusWidget())

@pytest.mark.parametrize("name", ["LogDealBtn", "BackToMeetingBtn"])
def test_a_tab_opens_at_its_top_when_the_control_that_gets_the_focus_is_in_view_there(window, qapp,
                                                                                      monkeypatch, name):
    on_opener(window, qapp, monkeypatch, SHORT, name)
    press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    area = shown_area(window)
    assert area.isAncestorOf(window.focusWidget()) and at_top(area)


@pytest.mark.parametrize("how", ["Space on its tab button", "a click on its tab button", "from the code"])
def test_a_tab_opens_at_its_top_when_the_focus_stays_outside_it(window, qapp, monkeypatch, how):
    open_on(window, qapp, monkeypatch, SHORT, TAB_NEGOTIATION)
    tab_to(window, window.negotiation.copy_quote_btn)  # what the tab had last, far below its top
    view = window.view_expanded
    QTest.mouseClick(view.tab_buttons[TAB_DEALS], LEFT)
    settle(window, qapp)
    if how == "Space on its tab button":
        focus(window, view.tab_buttons[TAB_NEGOTIATION])
        press(window, Qt.Key.Key_Space)
    elif how == "a click on its tab button":
        QTest.mouseClick(view.tab_buttons[TAB_NEGOTIATION], LEFT)
    else:
        focus(window, view.close_btn)
        window.show_tab(TAB_NEGOTIATION)
    settle(window, qapp)
    area = shown_area(window)
    assert window.current_tab() == TAB_NEGOTIATION and not area.isAncestorOf(window.focusWidget())
    assert at_top(area)


# ---- the tab bar, where a click may leave the focus in a tab

@pytest.mark.parametrize("opened_from", ["another tab", "the tab itself"])
def test_a_click_on_the_tab_bar_that_leaves_the_focus_in_a_tab_opens_the_tab_at_its_top(
        window, qapp, monkeypatch, opened_from):
    control, area, bar = far_below(window, qapp, monkeypatch)
    tabs = window.view_expanded.tab_buttons
    like_a_mac(*tabs)
    if opened_from == "another tab":
        QTest.mouseClick(tabs[TAB_COPILOT], LEFT)
        settle(window, qapp)
        assert window.current_tab() == TAB_COPILOT and window.focusWidget() is window.copilot.listen_btn
    QTest.mouseClick(tabs[TAB_NEGOTIATION], LEFT)
    settle(window, qapp)
    assert window.current_tab() == TAB_NEGOTIATION and window.focusWidget() is control
    assert bar.value() == 0 and at_top(area) and not in_view(area, control)


@pytest.mark.parametrize("how", ["click() in code", "Space on it"])
def test_a_tab_button_pressed_without_the_mouse_still_scrolls_the_tab_to_the_focus(window, qapp, monkeypatch,
                                                                                   how):
    control, area, _ = far_below(window, qapp, monkeypatch)
    tabs = window.view_expanded.tab_buttons
    window.show_tab(TAB_COPILOT)
    settle(window, qapp)
    assert window.focusWidget() is window.copilot.listen_btn
    if how == "click() in code":
        tabs[TAB_NEGOTIATION].click()
    else:  # the focus is on the tab button and stays there: nothing in the tab to scroll to
        focus(window, tabs[TAB_NEGOTIATION])
        press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    assert window.current_tab() == TAB_NEGOTIATION
    if how == "click() in code":
        assert window.focusWidget() is control and in_view(area, control) and not at_top(area)
    else:
        assert window.focusWidget() is tabs[TAB_NEGOTIATION] and at_top(area)


def test_a_tab_button_let_go_of_beside_it_opens_nothing_and_the_tab_keeps_its_place(window, qapp,
                                                                                    monkeypatch):
    control, area, bar = far_below(window, qapp, monkeypatch)
    tabs, place = window.view_expanded.tab_buttons, bar.value()
    like_a_mac(*tabs)
    for button in (tabs[TAB_DEALS], tabs[TAB_NEGOTIATION]):
        QTest.mousePress(button, LEFT)
        QTest.mouseRelease(button, LEFT, pos=QPoint(-1, -1))
        QTest.mouseClick(button, Qt.MouseButton.RightButton)
        settle(window, qapp)
        assert window.current_tab() == TAB_NEGOTIATION and window.focusWidget() is control
        assert bar.value() == place > 0


def test_a_click_on_a_tab_button_reaches_it_once_and_its_parent_never(window, qapp, monkeypatch):
    open_on(window, qapp, monkeypatch, SHORT)
    view = window.view_expanded
    button, opened = view.tab_buttons[TAB_DEALS], []
    view.tab_group.idClicked.connect(opened.append)
    beside = Releases(button.parentWidget())
    QTest.mouseClick(button, Qt.MouseButton.RightButton)
    assert beside.count == 1 and opened == []
    QTest.mouseClick(button, LEFT)
    assert beside.count == 1 and opened == [TAB_DEALS] and window.current_tab() == TAB_DEALS


def test_a_click_on_a_button_that_is_disabled_opens_nothing_and_the_tab_keeps_its_place(window, qapp,
                                                                                       monkeypatch):
    control, area, bar = far_below(window, qapp, monkeypatch)
    place = bar.value()
    for button in (window.negotiation.log_deal_btn, window.view_expanded.tab_buttons[TAB_DEALS]):
        button.setEnabled(False)
        QTest.mouseClick(button, LEFT)
        settle(window, qapp)
        assert window.current_tab() == TAB_NEGOTIATION and bar.value() == place > 0


def test_every_button_that_opens_a_tab_is_watched_and_a_later_filter_still_sees_the_release(window, qapp,
                                                                                           monkeypatch):
    """Qt asks the filters of one object in reverse order of installation, and the window's filter delivers
    the release itself: one put on the button later sees it, one from before (a ClickGuard is put on in
    the tab's constructor) would see the press only. No button that opens a tab has one from before."""
    open_on(window, qapp, monkeypatch, SHORT)
    view = window.view_expanded
    openers = [window.findChild(QPushButton, name) for name in OPENERS] + view.tab_buttons
    assert len(openers) == 8 and not any(hasattr(button, "click_guard") for button in openers)
    assert hasattr(window.copilot.save_deal_btn, "click_guard")  # how one is told
    later = Releases(view.tab_buttons[TAB_DEALS])
    QTest.mouseClick(view.tab_buttons[TAB_DEALS], LEFT)
    assert later.count == 1 and window.current_tab() == TAB_DEALS
    before = Releases(view.tab_buttons[TAB_PRIVACY])
    view.tab_buttons[TAB_PRIVACY].removeEventFilter(window)
    view.tab_buttons[TAB_PRIVACY].installEventFilter(window)  # now the window's is the later of the two
    QTest.mouseClick(view.tab_buttons[TAB_PRIVACY], LEFT)
    assert before.count == 0 and window.current_tab() == TAB_PRIVACY


def test_a_release_of_the_mouse_reaches_the_button_once_and_its_parent_only_when_not_taken(window, qapp,
                                                                                          monkeypatch):
    area = open_on(window, qapp, monkeypatch, SHORT)
    button = window.copilot.estimate_btn
    area.ensureWidgetVisible(button)
    beside = Releases(button.parentWidget())
    QTest.mouseClick(button, Qt.MouseButton.RightButton)  # a button takes the left one only
    assert beside.count == 1 and window.current_tab() == TAB_COPILOT
    QTest.mouseClick(button, LEFT)
    assert beside.count == 1 and window.current_tab() == TAB_NEGOTIATION


def test_a_click_that_leaves_no_focus_leaves_the_tab_at_its_top(window, qapp, monkeypatch):
    area = open_on(window, qapp, monkeypatch, SHORT)
    button = window.copilot.estimate_btn
    button.setFocusPolicy(Qt.FocusPolicy.TabFocus)  # a button on a Mac: a click does not give it the focus
    area.ensureWidgetVisible(button)
    QTest.mouseClick(button, LEFT)
    settle(window, qapp)
    assert window.current_tab() == TAB_NEGOTIATION and window.focusWidget() is None
    assert at_top(shown_area(window))


@any_opener
def test_a_panel_that_fits_is_not_scrolled_while_it_opens_the_tab_or_after(window, qapp, monkeypatch, name):
    target = on_opener(window, qapp, monkeypatch, LAPTOP, name, last=True)
    press(window, Qt.Key.Key_Space)
    area = shown_area(window)
    assert window.focusWidget() is controls(window, target)[-1] and at_top(area)
    settle(window, qapp)
    assert at_top(area) and in_view(area, window.focusWidget())
    assert not area.verticalScrollBar().isVisible()


# ---- the panel collapsed to the pill and opened again: the focus goes back to the control that had it

@pytest.fixture(params=["the shortcut of the window", "the system-wide hotkey"])
def keyed(request, make_notch, fake_session, fake_hotkeys):
    """A window and its toggle from the keyboard: its own shortcut, or the hotkey that replaces it."""
    if request.param == "the system-wide hotkey":
        window = make_notch(session=fake_session, hotkeys=fake_hotkeys)
        return window, dict(fake_hotkeys.registered)[TOGGLE_HOTKEY]
    window = make_notch(session=fake_session)
    return window, lambda: press_toggle(window)


def collapsed_on(window, toggle, qapp, monkeypatch, control, screen=SHORT):
    """The panel collapsed from the keyboard with the focus on `control`; returns the area of its tab."""
    area = open_on(window, qapp, monkeypatch, screen)
    (tab_to if area.isAncestorOf(control) else focus)(window, control)
    toggle()
    settle(window, qapp)
    assert window.current_state == "collapsed"
    return area


def test_the_pill_has_the_focus_while_the_panel_is_collapsed_and_space_presses_nothing_hidden(keyed, qapp,
                                                                                             monkeypatch):
    window, toggle = keyed
    collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.estimate_btn)
    assert window.focusWidget() is window.view_collapsed is QApplication.focusWidget()
    press(window, Qt.Key.Key_Space)
    settle(window, qapp)
    assert window.current_state == "collapsed" and window.current_tab() == TAB_COPILOT


def test_a_panel_reopened_from_the_keyboard_is_scrolled_to_the_control_the_focus_returns_to(keyed, qapp,
                                                                                           monkeypatch):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn)
    toggle()
    settle(window, qapp)
    assert window.current_state == "expanded" and window.focusWidget() is window.copilot.save_deal_btn
    assert in_view(area, window.copilot.save_deal_btn)


@pytest.mark.parametrize("where", ["in view", "in the header"])
def test_a_panel_reopened_from_the_keyboard_opens_at_its_top_when_the_focus_returns(keyed, qapp, monkeypatch,
                                                                                    where):
    window, toggle = keyed
    control = window.copilot.listen_btn if where == "in view" else window.view_expanded.close_btn
    area = collapsed_on(window, toggle, qapp, monkeypatch, control)
    toggle()
    settle(window, qapp)
    assert window.current_state == "expanded" and window.focusWidget() is control and at_top(area)


@pytest.mark.parametrize("how", ["a click on the pill", "toggle_expand() in code", "show_tab() in code"])
def test_a_panel_reopened_without_the_keyboard_opens_at_its_top(keyed, qapp, monkeypatch, how):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn)
    if how == "a click on the pill":
        QTest.mouseClick(window.view_collapsed, LEFT)
    elif how == "toggle_expand() in code":
        window.toggle_expand()
    else:
        window.show_tab(TAB_COPILOT)
    settle(window, qapp)
    assert window.isActiveWindow() and window.focusWidget() is window.copilot.save_deal_btn
    assert window.current_state == "expanded" and at_top(area)


def test_a_panel_reopened_in_a_window_that_is_not_the_active_one_opens_at_its_top(keyed, qapp, qtbot,
                                                                                  monkeypatch):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn)
    other = QWidget()
    qtbot.addWidget(other)
    other.show()
    other.activateWindow()
    qapp.processEvents()
    assert not window.isActiveWindow()
    toggle()
    settle(window, qapp)
    assert window.current_state == "expanded" and at_top(area)


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("when", ["after it has opened", "while it is still collapsing"])
def test_a_click_on_the_pill_opens_at_the_top_after_a_toggle_from_the_keyboard(keyed, qapp, monkeypatch,
                                                                               when):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn)
    toggle()
    settle(window, qapp)
    toggle()
    if when == "after it has opened":
        settle(window, qapp)
    assert window.current_state == "collapsed"
    QTest.mouseClick(window.view_collapsed, LEFT)
    settle(window, qapp)
    assert window.current_state == "expanded" and at_top(area)


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("name", ["WhyToggleBtn", "SaveDealBtn"])
def test_a_panel_reopened_from_the_keyboard_is_at_the_focused_control_from_the_start_and_does_not_move(
        keyed, qapp, monkeypatch, name):
    window, toggle = keyed
    control = window.findChild(QPushButton, name)
    area = collapsed_on(window, toggle, qapp, monkeypatch, control)
    bar = area.verticalScrollBar()
    toggle()
    assert window.view_expanded.size() == window.stack.size() and area.height() < control.height()
    places = [bar.value()]
    for ms in range(0, window.anim.duration(), 25):
        window.anim.setCurrentTime(ms)
        qapp.processEvents()
        places.append(bar.value())
    settle(window, qapp)
    assert places == [bar.value()] * len(places) and bar.value() > 0
    window.view_expanded.scroll_to_top()
    area.ensureWidgetVisible(control)  # where Qt puts a control it brings into view from the top
    assert bar.value() == places[0]


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("ended_by", ["Esc", "the toggle", "a tab switch and Esc", "a new meeting and Esc"])
def test_a_click_on_the_pill_opens_at_the_top_however_an_opening_from_the_keyboard_ended(
        keyed, qapp, monkeypatch, ended_by):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn)
    toggle()
    window.anim.setCurrentTime(window.anim.duration() // 2)
    qapp.processEvents()
    if ended_by == "the toggle":
        toggle()
    else:
        if ended_by == "a tab switch and Esc":
            QTest.mouseClick(window.view_expanded.tab_buttons[TAB_DEALS], LEFT)
            QTest.mouseClick(window.view_expanded.tab_buttons[TAB_COPILOT], LEFT)
        elif ended_by == "a new meeting and Esc":
            assert window.start_listening()
        press(window, Qt.Key.Key_Escape)
    assert window.current_state == "collapsed"
    QTest.mouseClick(window.view_collapsed, LEFT)
    settle(window, qapp)
    assert window.current_state == "expanded" and at_top(area)


def test_a_panel_that_fits_reopened_from_the_keyboard_is_not_scrolled(keyed, qapp, monkeypatch):
    window, toggle = keyed
    area = collapsed_on(window, toggle, qapp, monkeypatch, window.copilot.save_deal_btn, LAPTOP)
    toggle()
    settle(window, qapp)
    assert at_top(area) and in_view(area, window.copilot.save_deal_btn)
    assert not area.verticalScrollBar().isVisible()
