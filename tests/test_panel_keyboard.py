"""The keyboard on a panel that ends at the bottom of the screen, where each tab sits in a scroll area.
Tab goes through the controls of the open tab and brings each into view, the Page keys scroll the tab,
a field and a dropdown keep their own keys, and Esc, Enter and the toggle shortcut work from inside it."""

import pytest
from PyQt6.QtCore import QAbstractAnimation, QPoint, Qt
from PyQt6.QtGui import QKeySequence
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QComboBox, QLabel, QScrollArea, QWidget

from tests.test_panel_fits_screen import (LAPTOP, SHORT, bottom, scroll_down, settle, shown_area, top,
                                          use_screen)
from ui.notch import TAB_COPILOT, TAB_DEALS, TAB_NEGOTIATION, TAB_PRIVACY, TAB_TITLES, TOGGLE_SHORTCUT

TABS = range(len(TAB_TITLES))
NONE = Qt.KeyboardModifier.NoModifier
SHIFT = Qt.KeyboardModifier.ShiftModifier
KEYPAD = Qt.KeyboardModifier.KeypadModifier


def controls(window, tab) -> list:
    """The controls of a tab in reading order: down the tab, and left to right in a row."""
    copilot, negotiation, deals, privacy = window.copilot, window.negotiation, window.deals, window.privacy
    return {
        TAB_COPILOT: [copilot.listen_btn, copilot.open_matrix_btn, copilot.why_btn, copilot.estimate_btn,
                      copilot.save_deal_btn],
        TAB_NEGOTIATION: [*negotiation.lever_boxes.values(), *negotiation.service_boxes,
                          negotiation.timeline_combo, negotiation.retainer_combo, negotiation.log_deal_btn,
                          negotiation.copy_quote_btn],
        TAB_DEALS: [deals.name_input, deals.value_input, deals.prob_combo, deals.stage_combo,
                    deals.action_input, deals.commit_btn],
        TAB_PRIVACY: [privacy.mute_btn, privacy.share_toggle, privacy.back_btn],
    }[tab]


def names(widgets) -> list:
    return [widget.objectName() or type(widget).__name__ for widget in widgets]


def focus(window, control):
    control.setFocus()
    assert window.focusWidget() is control, f"{names([control])[0]} did not take the focus"


def press(window, key, modifiers=NONE):
    """A key where the keyboard focus is."""
    QTest.keyClick(window.focusWidget(), key, modifiers)


def press_toggle(window):
    """The toggle shortcut where the keyboard focus is. It carries no letter, as from a keyboard:
    QTest's own Ctrl+K has the text "k", which a dropdown takes as a search."""
    keys = QKeySequence(TOGGLE_SHORTCUT)[0]
    QTest.sendKeyEvent(QTest.KeyAction.Click, window.focusWidget(), keys.key(), "\0",
                       keys.keyboardModifiers())


def walk(window, start, modifiers=NONE) -> list:
    """What takes the focus, one press of Tab after another from `start`, until the focus has left the tab."""
    area, taken = shown_area(window), []
    focus(window, start)
    for _ in range(40):
        press(window, Qt.Key.Key_Tab, modifiers)
        now = window.focusWidget()
        if now is not area and not area.isAncestorOf(now):
            return names(taken)
        taken.append(now)
    raise AssertionError(f"the focus never left the tab: {names(taken)}")


def in_view(area, control) -> bool:
    port = area.viewport()
    return top(control) >= top(port) and bottom(control) <= bottom(port)


def open_on(window, qapp, monkeypatch, screen, tab=TAB_COPILOT) -> QScrollArea:
    """The panel open at `tab` on `screen`, in the active window; returns the scroll area of the tab."""
    use_screen(monkeypatch, screen)
    window.show_tab(tab)
    settle(window, qapp)
    window.activateWindow()
    qapp.processEvents()
    assert window.isActiveWindow()
    return shown_area(window)


def each_control(window, qapp, tabs=TABS):
    """Every control in turn with the focus, its tab open and scrolled to the bottom."""
    for tab in tabs:
        for control in controls(window, tab):
            window.show_tab(tab)
            settle(window, qapp)
            scroll_down(window, qapp)
            focus(window, control)
            yield control


@pytest.fixture
def window(make_notch, fake_session):
    """A session, so that Start/Stop Listening can take the focus, and no system-wide hotkey, so that
    the toggle shortcut of the window is on."""
    return make_notch(session=fake_session)


@pytest.fixture
def capped(window, qapp, monkeypatch):
    """An open panel on a screen too short for any tab, in the active window."""
    open_on(window, qapp, monkeypatch, SHORT)
    return window


@pytest.fixture
def fitting(window, qapp, monkeypatch):
    """An open panel that fits its screen, in the active window."""
    open_on(window, qapp, monkeypatch, LAPTOP)
    return window


@pytest.fixture(params=[True, False], ids=["as a shortcut", "as a key event"])
def either_way(request, capped, qtbot, qapp):
    """The capped panel in the active window, where a QShortcut takes the key, and behind another
    window, where the key arrives in keyPressEvent."""
    if not request.param:
        other = QWidget()
        qtbot.addWidget(other)
        other.show()
        other.activateWindow()
        qapp.processEvents()
    assert capped.isActiveWindow() == request.param
    return capped


# ---- Tab and Shift+Tab: the controls of the open tab and nothing else, each brought into view

@pytest.mark.parametrize("screen", [SHORT, LAPTOP], ids=["capped", "fits"])
@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_tab_goes_through_the_controls_of_the_open_tab_in_reading_order(window, qapp, monkeypatch, tab,
                                                                        screen):
    open_on(window, qapp, monkeypatch, screen, tab)
    view = window.view_expanded
    assert walk(window, view.tab_buttons[tab]) == names(controls(window, tab))
    assert window.focusWidget() is view.close_btn


@pytest.mark.parametrize("screen", [SHORT, LAPTOP], ids=["capped", "fits"])
@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_shift_tab_goes_back_through_them(window, qapp, monkeypatch, tab, screen):
    open_on(window, qapp, monkeypatch, screen, tab)
    view = window.view_expanded
    assert walk(window, view.close_btn, SHIFT) == names(controls(window, tab))[::-1]
    assert window.focusWidget() in view.tab_buttons


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("modifiers", [NONE, SHIFT], ids=["Tab", "Shift+Tab"])
@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_the_walk_is_the_same_while_the_veil_lifts_over_a_capped_tab(window, qapp, monkeypatch, tab,
                                                                     modifiers):
    """A tab switched to and Tab pressed within the veil's 200 ms."""
    open_on(window, qapp, monkeypatch, SHORT, (tab + 1) % len(TABS))
    view, veil = window.view_expanded, window.view_expanded.tab_veil
    window.show_tab(tab)
    veil.fade.pause()  # held for the whole walk: events take real time, and the lift is not to end in them
    settle(window, qapp)

    def lifting():
        return veil.isVisible() and veil.fade.state() == QAbstractAnimation.State.Paused

    start, stops, area = view.tab_buttons[tab], controls(window, tab), shown_area(window)
    if modifiers == SHIFT:
        start, stops = view.close_btn, stops[::-1]
    assert lifting() and walk(window, start, modifiers) == names(stops)
    assert window.focusWidget() in (view.close_btn, *view.tab_buttons)  # past the tab, not on the veil
    focus(window, start)
    for stop in stops:
        press(window, Qt.Key.Key_Tab, modifiers)
        assert window.focusWidget() is stop and in_view(area, stop), names([stop])[0]
    assert lifting()


def test_no_part_of_a_scroll_area_is_a_focus_stop(notch):
    for tab in TABS:
        area = notch.view_expanded.tab_stack.widget(tab)
        for part in (area, area.viewport(), area.widget(), area.verticalScrollBar()):
            assert part.focusPolicy() == Qt.FocusPolicy.NoFocus, f"{TAB_TITLES[tab]}: {type(part).__name__}"


@pytest.mark.parametrize("spot", ["a label", "the margin"])
def test_a_click_on_the_tab_beside_its_controls_leaves_the_cursor_in_the_field(capped, qapp, spot):
    capped.show_tab(TAB_DEALS)
    settle(capped, qapp)
    focus(capped, capped.deals.name_input)
    if spot == "a label":
        QTest.mouseClick(capped.deals.findChild(QLabel), Qt.MouseButton.LeftButton)
    else:
        QTest.mouseClick(shown_area(capped).viewport(), Qt.MouseButton.LeftButton, pos=QPoint(2, 2))
    assert capped.focusWidget() is capped.deals.name_input


@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_a_control_that_takes_the_focus_is_scrolled_into_view(capped, qapp, tab):
    capped.show_tab(tab)
    settle(capped, qapp)
    area, stops = shown_area(capped), controls(capped, tab)
    assert not in_view(area, stops[-1])
    focus(capped, capped.view_expanded.tab_buttons[tab])
    for modifiers in [NONE] * len(stops) + [SHIFT] * (len(stops) - 1):
        press(capped, Qt.Key.Key_Tab, modifiers)
        assert in_view(area, capped.focusWidget()), names([capped.focusWidget()])[0]
    assert capped.focusWidget() is stops[0]


@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_the_focus_coming_into_a_tab_from_the_tab_bar_or_the_header_is_scrolled_to(capped, qapp, tab):
    capped.show_tab(tab)
    settle(capped, qapp)
    view, area, stops = capped.view_expanded, shown_area(capped), controls(capped, tab)
    scroll_down(capped, qapp)
    assert not in_view(area, stops[0])
    focus(capped, view.tab_buttons[tab])
    press(capped, Qt.Key.Key_Tab)
    assert capped.focusWidget() is stops[0] and in_view(area, stops[0])
    view.scroll_to_top()
    assert not in_view(area, stops[-1])
    focus(capped, view.close_btn)
    press(capped, Qt.Key.Key_Tab, SHIFT)
    assert capped.focusWidget() is stops[-1] and in_view(area, stops[-1])


# ---- the arrow, Page, Home and End keys: the Page keys scroll, a field and a dropdown keep their own

@pytest.mark.parametrize("tab", TABS, ids=TAB_TITLES)
def test_page_down_and_page_up_scroll_the_tab_from_any_control_but_a_dropdown(capped, qapp, tab):
    capped.show_tab(tab)
    settle(capped, qapp)
    bar = shown_area(capped).verticalScrollBar()
    for control in controls(capped, tab):
        if isinstance(control, QComboBox):
            continue
        focus(capped, control)
        press(capped, Qt.Key.Key_PageDown)
        assert bar.value() == min(bar.pageStep(), bar.maximum()) > 0, control.objectName()
        press(capped, Qt.Key.Key_PageUp)
        assert bar.value() == 0 and capped.focusWidget() is control, control.objectName()


def test_the_arrow_keys_on_a_button_move_the_focus_and_the_tab_follows(capped):
    tab, area = capped.copilot, shown_area(capped)
    assert not in_view(area, tab.estimate_btn)
    focus(capped, tab.why_btn)
    press(capped, Qt.Key.Key_Down)
    assert capped.focusWidget() is tab.estimate_btn and in_view(area, tab.estimate_btn)
    assert not in_view(area, tab.why_btn)
    press(capped, Qt.Key.Key_Up)
    assert capped.focusWidget() is tab.why_btn and in_view(area, tab.why_btn)


def test_home_and_end_move_the_cursor_in_a_field_and_not_the_tab(capped, qapp):
    capped.show_tab(TAB_DEALS)
    settle(capped, qapp)
    field, bar = capped.deals.action_input, scroll_down(capped, qapp)
    field.setText("Send SOW by Friday")
    focus(capped, field)
    press(capped, Qt.Key.Key_Home)
    assert field.cursorPosition() == 0
    press(capped, Qt.Key.Key_End)
    assert field.cursorPosition() == len(field.text())
    assert bar.value() == bar.maximum()


def test_the_arrow_page_home_and_end_keys_pick_in_a_dropdown_and_do_not_scroll_the_tab(capped, qapp):
    capped.show_tab(TAB_NEGOTIATION)
    settle(capped, qapp)
    combo, bar = capped.negotiation.timeline_combo, scroll_down(capped, qapp)
    last, picked = combo.count() - 1, []
    focus(capped, combo)
    for key in (Qt.Key.Key_Down, Qt.Key.Key_End, Qt.Key.Key_Up, Qt.Key.Key_Home, Qt.Key.Key_PageDown,
                Qt.Key.Key_PageUp):
        press(capped, key)
        picked.append(combo.currentIndex())
    assert picked == [1, last, last - 1, 0, 1, 0]
    assert bar.value() == bar.maximum() and not combo.view().isVisible()


# ---- Esc, Enter and the toggle shortcut from inside a scrolled tab

def test_escape_collapses_from_every_control_of_a_scrolled_tab(either_way, qapp):
    for control in each_control(either_way, qapp):
        press(either_way, Qt.Key.Key_Escape)
        assert either_way.current_state == "collapsed", control.objectName()


@pytest.mark.parametrize("key, modifiers", [(Qt.Key.Key_Return, NONE), (Qt.Key.Key_Enter, KEYPAD)],
                         ids=["Return", "Enter"])
def test_enter_copies_the_cue_from_every_control_of_the_scrolled_copilot_tab(either_way, qapp, key,
                                                                             modifiers):
    clipboard = QApplication.clipboard()
    for control in each_control(either_way, qapp, [TAB_COPILOT]):
        clipboard.setText("unchanged")
        press(either_way, key, modifiers)
        assert clipboard.text() == either_way.copilot.cue_text.text(), control.objectName()
    assert either_way.current_tab() == TAB_COPILOT and either_way.is_listening()  # it pressed no button


def test_the_toggle_shortcut_collapses_from_every_control_of_a_scrolled_tab(either_way, qapp):
    form = either_way.deals.read()
    for control in each_control(either_way, qapp):
        press_toggle(either_way)
        assert either_way.current_state == "collapsed", control.objectName()
    assert either_way.deals.read() == form  # it typed nothing


# ---- a panel that fits: no scroll bar, and the same keys

def test_the_page_keys_move_nothing_on_a_panel_that_fits(fitting):
    area, shape = shown_area(fitting), fitting.geometry()
    focus(fitting, fitting.copilot.save_deal_btn)
    for key in (Qt.Key.Key_PageDown, Qt.Key.Key_PageUp):
        press(fitting, key)
        assert area.verticalScrollBar().value() == 0 and area.widget().pos() == QPoint(0, 0)
    assert fitting.geometry() == shape and not area.verticalScrollBar().isVisible()


def test_the_shortcuts_work_from_a_control_on_a_panel_that_fits(fitting, qapp):
    focus(fitting, fitting.copilot.save_deal_btn)
    press(fitting, Qt.Key.Key_Return)
    assert QApplication.clipboard().text() == fitting.copilot.cue_text.text()
    press_toggle(fitting)
    assert fitting.current_state == "collapsed"
    fitting.toggle_expand()
    settle(fitting, qapp)
    focus(fitting, fitting.copilot.save_deal_btn)
    press(fitting, Qt.Key.Key_Escape)
    assert fitting.current_state == "collapsed"
