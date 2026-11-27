"""ui/notch.py: the notch window, driven through pytest-qt on the offscreen platform."""

import ast
import inspect
import re
import sys
import threading

import pytest
from PyQt6.QtCore import QEvent, QObject, Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QKeyEvent, QKeySequence, QShortcut
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import (
    QAbstractButton,
    QApplication,
    QCheckBox,
    QComboBox,
    QFrame,
    QLabel,
    QLineEdit,
    QPushButton,
    QWidget,
)

import ui.notch as notch_module
from core import quoter
from core.config import load_settings
from core.llm import Advice
from core.quoter import LEVERS, RETAINERS, SERVICES, TIMELINES
from tests.fakes import REPO_ROOT, FakeHotkeys, patch_everywhere, run_python, APP_PREAMBLE
from ui.bridge import SessionBridge
from ui.notch import (
    TAB_COPILOT,
    TAB_DEALS,
    TAB_NEGOTIATION,
    TAB_PRIVACY,
    NotchWindow,
    run_app,
)

EN_DASH = chr(0x2013)

# Every object name the contract fixes, with the widget type tests may rely on.
NAMED_WIDGETS = [
    ("CloseBtn", QPushButton),
    ("ListeningBadge", QLabel), ("DbBadge", QLabel),
    ("TimerLabel", QLabel), ("CueText", QLabel), ("TargetBadge", QLabel),
    ("LeverageBadge", QLabel), ("LeverageText", QLabel), ("TranscriptText", QLabel),
    ("OpenMatrixBtn", QPushButton), ("EstimateBtn", QPushButton),
    ("SaveDealBtn", QPushButton), ("WhyToggleBtn", QPushButton),
    ("WhyDetails", QFrame),  # QLabel is a QFrame, so this accepts either
    ("TimelineCombo", QComboBox), ("RetainerCombo", QComboBox),
    ("QuoteRangeLabel", QLabel), ("LiveQuoteLabel", QLabel),
    ("ConcessionLabel", QLabel), ("MarginWarning", QLabel),
    ("Lever_scope", QCheckBox), ("Lever_logo", QCheckBox), ("Lever_retainer", QCheckBox),
    ("LogDealBtn", QPushButton), ("CopyQuoteBtn", QPushButton),
    ("DealNameInput", QLineEdit), ("DealValueInput", QLineEdit), ("DealActionInput", QLineEdit),
    ("DealProbCombo", QComboBox), ("DealStageCombo", QComboBox),
    ("CommitDealBtn", QPushButton),
    ("ScreenShareToggle", QPushButton), ("ScreenShareStatus", QLabel),
    ("MuteBtn", QPushButton), ("BackToMeetingBtn", QPushButton),
    ("ToastLabel", QLabel),
] + [(f"Service_{index}", QCheckBox) for index in range(len(SERVICES))]


def child(window, name, kind=QWidget):
    widget = window.findChild(kind, name)
    assert widget is not None, f"no {kind.__name__} named {name!r} in the window"
    return widget


def money(amount):
    return f"${amount:,}"


def amount_in(text):
    """The dollar amount typed into a field: '$18,500' -> 18500."""
    digits = re.sub("[^0-9]", "", text)
    assert digits, f"no amount in {text!r}"
    return int(digits)


def set_checked(box, checked):
    """Tick or untick the way a user does, so `clicked` and `toggled` both fire."""
    if box.isChecked() != checked:
        box.click()
    assert box.isChecked() == checked


def choose(combo, index):
    """Pick a combo item the way a user does: the index changes and `activated` fires."""
    combo.setCurrentIndex(index)
    combo.activated.emit(index)
    combo.textActivated.emit(combo.itemText(index))


def option_index(combo, value):
    for index in range(combo.count()):
        if combo.itemText(index) == value or combo.itemData(index) == value:
            return index
    raise AssertionError(f"{combo.objectName()} has no option {value!r}")


def select_quote(window, services, timeline, retainer):
    for index, service in enumerate(SERVICES):
        set_checked(child(window, f"Service_{index}", QCheckBox), service in services)
    choose(child(window, "TimelineCombo"), option_index(child(window, "TimelineCombo"), timeline))
    choose(child(window, "RetainerCombo"), option_index(child(window, "RetainerCombo"), retainer))


def all_text(widget):
    """Text of a label, or of every label inside a frame."""
    labels = ([widget] if isinstance(widget, QLabel) else []) + widget.findChildren(QLabel)
    return chr(10).join(item.text() for item in labels)


def fill_deal(window, name="Acme MVP Build", value="$18,500", action="Send SOW by Friday"):
    child(window, "DealNameInput").setText(name)
    child(window, "DealValueInput").setText(value)
    child(window, "DealActionInput").setText(action)


def press_escape(window):
    """Esc as the user presses it. Offscreen has no active window, so fire the shortcut as well."""
    QTest.keyClick(window, Qt.Key.Key_Escape)
    if window.current_state != "collapsed":
        for shortcut in window.findChildren(QShortcut):
            if shortcut.key() == QKeySequence(Qt.Key.Key_Escape) and shortcut.isEnabled():
                shortcut.activated.emit()


def tick_clock(window):
    """Fire the one-second timers now instead of waiting for them."""
    for timer in window.findChildren(QTimer):
        if timer.isActive() and not timer.isSingleShot():
            timer.timeout.emit()


def is_wired(button):
    signals = (button.clicked, button.toggled, button.pressed, button.released)
    if any(button.receivers(signal) > 0 for signal in signals):
        return True
    group = button.group()
    if group is None:
        return False
    group_signals = (group.idClicked, group.buttonClicked, group.idToggled, group.buttonToggled)
    return any(group.receivers(signal) > 0 for signal in group_signals)


def settle(qtbot, window):
    """Wait for the expand/collapse animation to finish."""
    animation = getattr(window, "anim", None)
    if animation is None:
        qtbot.wait(600)
    else:
        qtbot.waitUntil(lambda: animation.state() == animation.State.Stopped, timeout=3000)


class Emitter(QObject):
    fired = pyqtSignal()


# --- window shell -------------------------------------------------------------------------

def test_tab_constants():
    assert (TAB_COPILOT, TAB_NEGOTIATION, TAB_DEALS, TAB_PRIVACY) == (0, 1, 2, 3)


def test_starts_collapsed_on_the_copilot_tab(notch):
    assert notch.current_state == "collapsed"
    assert notch.current_tab() == TAB_COPILOT


def test_constructor_takes_the_four_optional_collaborators():
    parameters = inspect.signature(NotchWindow.__init__).parameters
    assert list(parameters)[1:] == ["store", "session", "settings", "hotkeys"]
    assert all(parameters[name].default is None for name in list(parameters)[1:])


def test_toggle_expand_and_collapse(notch):
    notch.toggle_expand()
    assert notch.current_state == "expanded"
    notch.toggle_expand()
    assert notch.current_state == "collapsed"
    notch.collapse()
    assert notch.current_state == "collapsed"
    notch.toggle_expand()
    notch.collapse()
    assert notch.current_state == "collapsed"


def test_expanded_window_is_larger_than_the_pill(notch, qtbot):
    pill = notch.size()
    notch.toggle_expand()
    qtbot.waitUntil(lambda: notch.height() > pill.height() + 150 and notch.width() > pill.width(),
                    timeout=3000)
    notch.collapse()
    qtbot.waitUntil(lambda: notch.size() == pill, timeout=3000)


def test_clicking_the_pill_expands(notch, qtbot):
    under_cursor = notch.childAt(notch.rect().center())
    assert under_cursor is not None
    qtbot.mouseClick(under_cursor, Qt.MouseButton.LeftButton)
    assert notch.current_state == "expanded"


def test_escape_collapses(notch):
    notch.toggle_expand()
    press_escape(notch)
    assert notch.current_state == "collapsed"


def test_escape_shortcut_is_installed(notch):
    keys = [shortcut.key() for shortcut in notch.findChildren(QShortcut) if shortcut.isEnabled()]
    assert QKeySequence(Qt.Key.Key_Escape) in keys


def test_escape_when_already_collapsed_is_harmless(notch):
    press_escape(notch)
    assert notch.current_state == "collapsed"


def test_close_button_collapses(notch):
    notch.toggle_expand()
    child(notch, "CloseBtn", QPushButton).click()
    assert notch.current_state == "collapsed"


def test_trigger_signals_still_drive_the_window(notch):
    notch.trigger_toggle.emit()
    assert notch.current_state == "expanded"
    notch.trigger_collapse.emit()
    assert notch.current_state == "collapsed"


def test_expanded_view_keeps_its_resize_signal(notch):
    views = [w for w in notch.findChildren(QWidget) if hasattr(w, "request_resize")]
    assert len(views) == 1
    views[0].request_resize.emit(300)  # ignored while collapsed, must not raise
    assert notch.current_state == "collapsed"


@pytest.mark.parametrize("tab", [TAB_COPILOT, TAB_NEGOTIATION, TAB_DEALS, TAB_PRIVACY])
def test_show_tab_expands_and_selects(notch, tab):
    notch.show_tab(tab)
    assert notch.current_state == "expanded"
    assert notch.current_tab() == tab


def test_show_tab_while_expanded_only_switches(notch):
    notch.toggle_expand()
    for tab in (TAB_PRIVACY, TAB_DEALS, TAB_NEGOTIATION, TAB_COPILOT, TAB_COPILOT):
        notch.show_tab(tab)
        assert (notch.current_state, notch.current_tab()) == ("expanded", tab)


def test_tab_survives_collapse_and_expand(notch):
    notch.show_tab(TAB_DEALS)
    notch.collapse()
    notch.toggle_expand()
    assert notch.current_tab() == TAB_DEALS


@pytest.mark.parametrize("word, tab", [("copilot", TAB_COPILOT), ("negotiation", TAB_NEGOTIATION),
                                       ("deals", TAB_DEALS), ("privacy", TAB_PRIVACY)])
def test_tab_bar_buttons_switch_tabs(notch, word, tab):
    notch.show_tab(TAB_PRIVACY if tab != TAB_PRIVACY else TAB_COPILOT)
    named = {name for name, _ in NAMED_WIDGETS}
    buttons = [b for b in notch.findChildren(QPushButton)
               if b.objectName() not in named and word in b.text().lower()]
    assert len(buttons) == 1, f"expected one tab button mentioning {word!r}"
    buttons[0].click()
    assert notch.current_tab() == tab


def test_window_grows_when_the_content_does(notch, qtbot):
    notch.toggle_expand()
    settle(qtbot, notch)
    before = notch.height()
    child(notch, "WhyToggleBtn", QPushButton).click()
    qtbot.waitUntil(lambda: notch.height() > before, timeout=3000)


# --- object names and wiring --------------------------------------------------------------

@pytest.mark.parametrize("name, kind", NAMED_WIDGETS)
def test_named_widget_exists_once_with_the_right_type(notch, name, kind):
    matches = notch.findChildren(QWidget, name)
    assert len(matches) == 1, f"expected exactly one widget named {name!r}, found {len(matches)}"
    assert isinstance(matches[0], kind)


def test_there_is_one_service_checkbox_per_service_in_order(notch):
    boxes = [b for b in notch.findChildren(QCheckBox) if b.objectName().startswith("Service_")]
    assert sorted(b.objectName() for b in boxes) == [f"Service_{i}" for i in range(len(SERVICES))]
    for index, service in enumerate(SERVICES):
        assert service in child(notch, f"Service_{index}", QCheckBox).text().replace("&&", "&")


def test_there_is_one_lever_checkbox_per_lever(notch):
    boxes = [b for b in notch.findChildren(QCheckBox) if b.objectName().startswith("Lever_")]
    assert sorted(b.objectName() for b in boxes) == sorted(f"Lever_{lever.key}" for lever in LEVERS)
    assert not any(box.isChecked() for box in boxes)


@pytest.mark.parametrize("name, options", [("TimelineCombo", TIMELINES), ("RetainerCombo", RETAINERS)])
def test_quoter_combos_are_filled_from_the_pricing_engine(notch, name, options):
    combo = child(notch, name, QComboBox)
    assert combo.count() == len(options)
    for index, option in enumerate(options):
        assert option in (combo.itemText(index), combo.itemData(index))


def test_deal_combos_carry_typed_item_data(notch):
    probabilities = child(notch, "DealProbCombo", QComboBox)
    stages = child(notch, "DealStageCombo", QComboBox)
    assert probabilities.count() >= 2 and stages.count() >= 2
    for index in range(probabilities.count()):
        data = probabilities.itemData(index)
        assert type(data) is int and 0 <= data <= 100
    for index in range(stages.count()):
        data = stages.itemData(index)
        assert isinstance(data, str) and data.strip()
    assert type(probabilities.currentData()) is int and isinstance(stages.currentData(), str)


def test_toggles_are_checkable_and_start_off(notch):
    for name in ("ScreenShareToggle", "MuteBtn"):
        toggle = child(notch, name, QPushButton)
        assert toggle.isCheckable() and not toggle.isChecked()


def test_hidden_until_needed_widgets_start_hidden(notch):
    for name in ("WhyDetails", "MarginWarning", "ToastLabel"):
        assert child(notch, name).isHidden(), f"{name} should start hidden"


@pytest.mark.parametrize("kwargs", ["standalone", "wired"])
def test_every_button_has_a_handler(make_notch, fake_store, fake_session, fake_hotkeys, kwargs):
    window = make_notch() if kwargs == "standalone" else make_notch(
        store=fake_store, session=fake_session, hotkeys=fake_hotkeys)
    buttons = window.findChildren(QPushButton)
    assert len(buttons) >= sum(kind is QPushButton for _, kind in NAMED_WIDGETS)
    dead = [b.objectName() or b.text() for b in buttons if not is_wired(b)]
    assert dead == [], f"buttons with no handler: {dead}"


@pytest.mark.parametrize("kwargs", ["standalone", "wired"])
def test_clicking_every_button_raises_nothing(make_notch, fake_store, fake_session, fake_hotkeys,
                                              qapp, kwargs):
    window = make_notch() if kwargs == "standalone" else make_notch(
        store=fake_store, session=fake_session, hotkeys=fake_hotkeys)
    window.toggle_expand()
    for button in window.findChildren(QAbstractButton):
        button.click()
        qapp.processEvents()
    for button in window.findChildren(QAbstractButton):  # and back again for the toggles
        button.click()
        qapp.processEvents()
    assert window.current_state in ("collapsed", "expanded")


def test_standalone_window_touches_no_disk(make_notch, tmp_path, monkeypatch, qapp):
    monkeypatch.chdir(tmp_path)
    window = make_notch()
    window.toggle_expand()
    fill_deal(window)
    child(window, "SaveDealBtn", QPushButton).click()
    child(window, "CommitDealBtn", QPushButton).click()
    child(window, "MuteBtn", QPushButton).click()
    qapp.processEvents()
    window.shutdown()
    assert list(tmp_path.iterdir()) == []


def test_db_badge_reflects_the_store(make_notch, fake_store):
    assert "Deals DB Offline" in child(make_notch(), "DbBadge", QLabel).text()
    assert "Deals DB Connected" in child(make_notch(store=fake_store), "DbBadge", QLabel).text()


def test_ui_package_has_no_direct_keyboard_or_ctypes_use():
    offenders = []
    for path in sorted((REPO_ROOT / "ui").glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            for name in names:
                if name.split(".")[0] in ("keyboard", "ctypes"):
                    offenders.append(f"{path.name}:{node.lineno} imports {name}")
    assert offenders == []


# --- navigation buttons -------------------------------------------------------------------

@pytest.mark.parametrize("name", ["OpenMatrixBtn", "EstimateBtn"])
def test_copilot_buttons_open_the_negotiation_tab(notch, name):
    notch.toggle_expand()
    child(notch, name, QPushButton).click()
    assert (notch.current_state, notch.current_tab()) == ("expanded", TAB_NEGOTIATION)


def test_back_to_meeting_returns_to_the_copilot_tab(notch):
    notch.show_tab(TAB_PRIVACY)
    child(notch, "BackToMeetingBtn", QPushButton).click()
    assert (notch.current_state, notch.current_tab()) == ("expanded", TAB_COPILOT)


def test_log_deal_opens_the_deals_tab_with_the_live_quote(notch):
    notch.show_tab(TAB_NEGOTIATION)
    child(notch, "DealValueInput").setText("1")
    child(notch, "LogDealBtn", QPushButton).click()
    assert notch.current_tab() == TAB_DEALS
    assert amount_in(child(notch, "DealValueInput").text()) == 18500


def test_log_deal_prefills_the_negotiated_value(notch):
    notch.show_tab(TAB_NEGOTIATION)
    set_checked(child(notch, "Lever_scope", QCheckBox), True)
    child(notch, "DealValueInput").setText("1")
    child(notch, "LogDealBtn", QPushButton).click()
    assert notch.current_tab() == TAB_DEALS
    assert amount_in(child(notch, "DealValueInput").text()) == 16000


def test_why_accordion_toggles(notch):
    details = child(notch, "WhyDetails")
    toggle = child(notch, "WhyToggleBtn", QPushButton)
    notch.toggle_expand()
    assert details.isHidden()
    toggle.click()
    assert not details.isHidden()
    toggle.click()
    assert details.isHidden()


# --- smart quoter -------------------------------------------------------------------------

def test_known_quote_updates_the_label_and_emits_the_range(notch, qtbot):
    notch.show_tab(TAB_NEGOTIATION)
    select_quote(notch, ["FastAPI backend"], "4–6 weeks", "3 months")
    web = child(notch, f"Service_{SERVICES.index('Web application')}", QCheckBox)
    with qtbot.waitSignal(notch.quote_changed, timeout=1000,
                          check_params_cb=lambda lo, hi: (lo, hi) == (19500, 25350)):
        web.click()
    assert f"$19,500 {EN_DASH} $25,350" in child(notch, "QuoteRangeLabel", QLabel).text()


@pytest.mark.parametrize("services, timeline, retainer", [
    (["FastAPI backend"], "2–4 weeks", "None"),
    (["Web application"], "8+ weeks", "6 months"),
    (["FastAPI backend", "3D rendering"], "8+ weeks", "3 months"),
    (["FastAPI backend", "Web application", "3D rendering"], "4–6 weeks", "6 months"),
])
def test_quote_label_matches_the_pricing_engine(notch, services, timeline, retainer):
    select_quote(notch, services, timeline, retainer)
    lo, hi, _, _ = quoter.quote(services, timeline, retainer)
    assert f"{money(lo)} {EN_DASH} {money(hi)}" in child(notch, "QuoteRangeLabel", QLabel).text()


def test_changing_the_timeline_emits_quote_changed(notch, qtbot):
    select_quote(notch, ["Web application"], "2–4 weeks", "None")
    combo = child(notch, "TimelineCombo", QComboBox)
    expected = quoter.quote(["Web application"], "8+ weeks", "None")[:2]
    with qtbot.waitSignal(notch.quote_changed, timeout=1000,
                          check_params_cb=lambda lo, hi: (lo, hi) == expected):
        choose(combo, option_index(combo, "8+ weeks"))
    assert f"{money(expected[0])} {EN_DASH} {money(expected[1])}" in child(
        notch, "QuoteRangeLabel", QLabel).text()


def test_changing_the_retainer_emits_quote_changed(notch, qtbot):
    select_quote(notch, ["3D rendering"], "4–6 weeks", "None")
    combo = child(notch, "RetainerCombo", QComboBox)
    expected = quoter.quote(["3D rendering"], "4–6 weeks", "6 months")[:2]
    with qtbot.waitSignal(notch.quote_changed, timeout=1000,
                          check_params_cb=lambda lo, hi: (lo, hi) == expected):
        choose(combo, option_index(combo, "6 months"))


def test_unticking_a_service_emits_the_smaller_quote(notch, qtbot):
    select_quote(notch, ["FastAPI backend", "Web application"], "2–4 weeks", "None")
    with qtbot.waitSignal(notch.quote_changed, timeout=1000,
                          check_params_cb=lambda lo, hi: (lo, hi) == (8000, 10400)):
        child(notch, f"Service_{SERVICES.index('Web application')}", QCheckBox).click()


def test_empty_selection_asks_for_a_service(notch):
    select_quote(notch, ["FastAPI backend"], "4–6 weeks", "3 months")
    select_quote(notch, [], "4–6 weeks", "3 months")
    label = child(notch, "QuoteRangeLabel", QLabel)
    assert "Select a service" in label.text()
    assert "$" not in label.text()


def test_quote_changes_do_not_touch_the_live_negotiation(notch):
    before = child(notch, "LiveQuoteLabel", QLabel).text()
    select_quote(notch, list(SERVICES), "8+ weeks", "6 months")
    assert child(notch, "LiveQuoteLabel", QLabel).text() == before


# --- trade levers -------------------------------------------------------------------------

def lever_state(window):
    return (child(window, "LiveQuoteLabel", QLabel).text(),
            child(window, "ConcessionLabel", QLabel).text(),
            amount_in(child(window, "DealValueInput").text()))


def test_levers_start_at_the_target(notch):
    live, conceded, deal_value = lever_state(notch)
    assert "$18,500" in live
    assert "$0" in conceded
    assert deal_value == 18500
    assert child(notch, "MarginWarning", QLabel).isHidden()


@pytest.mark.parametrize("keys, current, concession", [
    (["scope"], 16000, 2500),
    (["logo"], 17500, 1000),
    (["retainer"], 18500, 0),
    (["scope", "logo"], 15000, 3500),
    (["scope", "logo", "retainer"], 15000, 3500),
])
def test_levers_update_live_quote_concession_and_deal_value(notch, keys, current, concession):
    for key in keys:
        set_checked(child(notch, f"Lever_{key}", QCheckBox), True)
    live, conceded, deal_value = lever_state(notch)
    assert money(current) in live
    assert money(concession) in conceded
    assert deal_value == current
    assert child(notch, "MarginWarning", QLabel).isHidden()  # 15,000 is still above the floor


def test_unticking_a_lever_restores_the_numbers(notch):
    box = child(notch, "Lever_scope", QCheckBox)
    set_checked(box, True)
    set_checked(box, False)
    live, conceded, deal_value = lever_state(notch)
    assert "$18,500" in live and "$0" in conceded and deal_value == 18500


def test_margin_warning_shows_only_below_the_floor(make_notch, monkeypatch):
    real = quoter.negotiate

    def tight_floor(applied=(), target=quoter.DEFAULT_TARGET, floor=quoter.DEFAULT_FLOOR):
        return real(applied, target, 15500)  # scope + logo now cuts through the floor

    patch_everywhere(monkeypatch, quoter, "negotiate", tight_floor)
    window = make_notch()
    warning = child(window, "MarginWarning", QLabel)
    scope, logo = child(window, "Lever_scope", QCheckBox), child(window, "Lever_logo", QCheckBox)

    assert warning.isHidden()
    set_checked(scope, True)   # 16,000: above 15,500
    assert warning.isHidden()
    set_checked(logo, True)    # 15,000: below
    assert not warning.isHidden() and warning.text().strip()
    assert "$15,000" in child(window, "LiveQuoteLabel", QLabel).text()
    set_checked(logo, False)
    assert warning.isHidden()


# --- saving deals -------------------------------------------------------------------------

@pytest.mark.parametrize("button_name, tab", [("CommitDealBtn", TAB_DEALS), ("SaveDealBtn", TAB_COPILOT)])
def test_save_deal_passes_the_parsed_form_to_the_store(wired_notch, fake_store, qtbot, button_name, tab):
    wired_notch.show_tab(tab)
    fill_deal(wired_notch, name="  Acme MVP Build  ", value="$18,500", action="Send SOW by Friday")
    probabilities = child(wired_notch, "DealProbCombo", QComboBox)
    stages = child(wired_notch, "DealStageCombo", QComboBox)
    choose(probabilities, probabilities.count() - 1)
    choose(stages, 1)

    with qtbot.waitSignal(wired_notch.deal_saved, timeout=1000,
                          check_params_cb=lambda deal_id: deal_id == 41) as saved:
        child(wired_notch, button_name, QPushButton).click()

    assert saved.args == [41]
    (deal,) = fake_store.deals
    assert deal["id"] == 41
    assert deal["name"] == "Acme MVP Build"
    assert deal["value"] == 18500 and type(deal["value"]) is int
    assert deal["probability"] == probabilities.itemData(probabilities.count() - 1)
    assert type(deal["probability"]) is int
    assert deal["stage"] == stages.itemData(1)
    assert deal["next_action"] == "Send SOW by Friday"
    toast = child(wired_notch, "ToastLabel", QLabel)
    assert not toast.isHidden() and toast.text().strip()


@pytest.mark.parametrize("typed, value", [("$18,500", 18500), ("18500", 18500),
                                          (" $7,250 ", 7250), ("0", 0)])
def test_deal_value_formats(wired_notch, fake_store, qtbot, typed, value):
    fill_deal(wired_notch, value=typed)
    with qtbot.waitSignal(wired_notch.deal_saved, timeout=1000):
        child(wired_notch, "CommitDealBtn", QPushButton).click()
    assert [deal["value"] for deal in fake_store.deals] == [value]


def test_each_save_emits_its_own_deal_id(wired_notch, fake_store, qtbot):
    fill_deal(wired_notch)
    seen = []
    wired_notch.deal_saved.connect(seen.append)
    child(wired_notch, "CommitDealBtn", QPushButton).click()
    child(wired_notch, "DealNameInput", QLineEdit).setText("Globex")  # an unchanged form is saved once
    child(wired_notch, "SaveDealBtn", QPushButton).click()
    assert seen == [41, 42]
    assert len(fake_store.deals) == 2


def test_saved_deal_uses_the_negotiated_value(wired_notch, fake_store, qtbot):
    fill_deal(wired_notch)
    set_checked(child(wired_notch, "Lever_scope", QCheckBox), True)
    set_checked(child(wired_notch, "Lever_logo", QCheckBox), True)
    with qtbot.waitSignal(wired_notch.deal_saved, timeout=1000):
        child(wired_notch, "CommitDealBtn", QPushButton).click()
    assert fake_store.deals[0]["value"] == 15000


@pytest.mark.parametrize("name, value", [("", "$18,500"), ("    ", "$18,500"),
                                         ("Acme MVP Build", "abc"), ("Acme MVP Build", ""),
                                         ("Acme MVP Build", "eighteen thousand"),
                                         ("Acme MVP Build", "$")])
@pytest.mark.parametrize("button_name", ["CommitDealBtn", "SaveDealBtn"])
def test_invalid_input_saves_nothing_and_shows_a_toast(wired_notch, fake_store, qtbot, button_name,
                                                       name, value):
    fill_deal(wired_notch, name=name, value=value)
    with qtbot.assertNotEmitted(wired_notch.deal_saved):
        child(wired_notch, button_name, QPushButton).click()
    assert fake_store.deals == []
    toast = child(wired_notch, "ToastLabel", QLabel)
    assert not toast.isHidden() and toast.text().strip()


def test_form_can_be_corrected_after_an_invalid_save(wired_notch, fake_store, qtbot):
    fill_deal(wired_notch, value="abc")
    child(wired_notch, "CommitDealBtn", QPushButton).click()
    child(wired_notch, "DealValueInput").setText("$9,000")
    with qtbot.waitSignal(wired_notch.deal_saved, timeout=1000):
        child(wired_notch, "CommitDealBtn", QPushButton).click()
    assert [deal["value"] for deal in fake_store.deals] == [9000]


@pytest.mark.parametrize("button_name", ["CommitDealBtn", "SaveDealBtn"])
def test_without_a_store_nothing_is_emitted_and_a_toast_explains(notch, qtbot, button_name):
    fill_deal(notch)
    toast = child(notch, "ToastLabel", QLabel)
    assert toast.isHidden()
    with qtbot.assertNotEmitted(notch.deal_saved):
        child(notch, button_name, QPushButton).click()
    assert not toast.isHidden() and toast.text().strip()


def test_a_store_that_rejects_the_deal_does_not_crash_the_window(make_notch, fake_store, qtbot):
    def reject(*args, **kwargs):
        raise ValueError("deal name must not be blank")

    fake_store.save_deal = reject
    window = make_notch(store=fake_store)
    fill_deal(window)
    with qtbot.assertNotEmitted(window.deal_saved):
        child(window, "CommitDealBtn", QPushButton).click()
    assert not child(window, "ToastLabel", QLabel).isHidden()


def test_deal_is_written_to_a_real_store(make_notch, store, qtbot):
    window = make_notch(store=store)
    fill_deal(window, name="Globex Portal", value="$16,000", action="Book kickoff")
    probabilities = child(window, "DealProbCombo", QComboBox)
    stages = child(window, "DealStageCombo", QComboBox)
    with qtbot.waitSignal(window.deal_saved, timeout=1000) as saved:
        child(window, "CommitDealBtn", QPushButton).click()
    (deal,) = store.list_deals()
    assert saved.args == [deal["id"]]
    assert (deal["name"], deal["value"], deal["next_action"]) == ("Globex Portal", 16000, "Book kickoff")
    assert (deal["probability"], deal["stage"]) == (probabilities.currentData(), stages.currentData())
    assert store.pipeline_summary()["count"] == 1


# --- setters ------------------------------------------------------------------------------

def test_set_cue_updates_the_cue_and_the_target(notch):
    badge = child(notch, "TargetBadge", QLabel)
    before = badge.text()
    notch.set_cue("Confirm the launch date before you quote.", target=21000)
    assert "Confirm the launch date before you quote." in child(notch, "CueText", QLabel).text()
    assert badge.text() != before and "21" in badge.text()


def test_set_cue_without_a_target_keeps_the_badge(notch):
    badge = child(notch, "TargetBadge", QLabel)
    before = badge.text()
    notch.set_cue("Ask what success looks like.")
    assert "Ask what success looks like." in child(notch, "CueText", QLabel).text()
    assert badge.text() == before


def test_set_transcript_updates_the_transcript(notch):
    notch.set_transcript("client", "We need it live by March.")
    assert "We need it live by March." in child(notch, "TranscriptText", QLabel).text()
    notch.set_transcript("you", "March works if scope is fixed.")
    text = child(notch, "TranscriptText", QLabel).text()
    assert "March works if scope is fixed." in text


def test_set_leverage_updates_badge_and_directive(notch):
    notch.set_leverage("Low Power", "Offer the retainer before cutting price.")
    assert "Low Power" in child(notch, "LeverageBadge", QLabel).text()
    assert "Offer the retainer before cutting price." in child(notch, "LeverageText", QLabel).text()


def test_set_rationale_fills_the_why_details(notch):
    notch.set_rationale(["Client named a fixed launch date", "Budget was not challenged"],
                        ["pricing.md", "playbook.md"])
    text = all_text(child(notch, "WhyDetails"))
    for expected in ("Client named a fixed launch date", "Budget was not challenged",
                     "pricing.md", "playbook.md"):
        assert expected in text
    notch.set_rationale(["Only one reason now"])
    text = all_text(child(notch, "WhyDetails"))
    assert "Only one reason now" in text and "Budget was not challenged" not in text
    assert "pricing.md" not in text


def test_apply_advice_drives_all_four_setters(notch):
    advice = Advice(cue="Hold at the target and trade scope.", bullets=("Anchor first",),
                    target=20000, leverage="Medium Power", directive="Trade scope, not price.",
                    rationale=("Deadline is fixed", "No competing bid"), sources=("context.md",))
    notch.apply_advice(advice)
    assert "Hold at the target and trade scope." in child(notch, "CueText", QLabel).text()
    assert "18.5" in child(notch, "TargetBadge", QLabel).text()  # the matrix's target, not the model's
    assert "Medium Power" in child(notch, "LeverageBadge", QLabel).text()
    assert "Trade scope, not price." in child(notch, "LeverageText", QLabel).text()
    why = all_text(child(notch, "WhyDetails"))
    assert "Deadline is fixed" in why and "No competing bid" in why and "context.md" in why


def test_apply_advice_with_only_a_cue(notch):
    notch.apply_advice(Advice(cue="Just listen for now."))
    assert "Just listen for now." in child(notch, "CueText", QLabel).text()


def test_show_toast(notch):
    toast = child(notch, "ToastLabel", QLabel)
    assert toast.isHidden()
    notch.show_toast("Synced to the deals database")
    assert not toast.isHidden()
    assert "Synced to the deals database" in toast.text()
    notch.show_toast("Second message")
    assert "Second message" in toast.text() and not toast.isHidden()


def test_setters_work_while_collapsed_and_show_after_expanding(notch):
    notch.set_cue("Set while collapsed.")
    notch.set_transcript("client", "Said while collapsed.")
    assert notch.current_state == "collapsed"
    notch.toggle_expand()
    assert "Set while collapsed." in child(notch, "CueText", QLabel).text()
    assert "Said while collapsed." in child(notch, "TranscriptText", QLabel).text()


# --- session bridge -----------------------------------------------------------------------

def test_bridge_exposes_the_five_signals():
    assert issubclass(SessionBridge, QObject)
    for name in ("transcript", "advice", "state", "error", "recovered"):
        assert isinstance(getattr(SessionBridge, name), pyqtSignal)


def test_window_subscribes_to_the_session(wired_notch, fake_session):
    for event in ("transcript", "advice", "state"):
        assert fake_session.subscribers[event], f"nothing subscribed to {event!r}"


def test_transcript_event_reaches_the_label(wired_notch, fake_session, qtbot):
    fake_session.emit("transcript", "client", "Can you start next week?")
    label = child(wired_notch, "TranscriptText", QLabel)
    qtbot.waitUntil(lambda: "Can you start next week?" in label.text(), timeout=2000)


def test_advice_event_reaches_the_labels(wired_notch, fake_session, qtbot):
    advice = Advice(cue="Say yes to the date, hold the price.", target=19000, leverage="High Power",
                    directive="Do not discount.", rationale=("They are in a hurry",))
    fake_session.emit("advice", advice)
    cue = child(wired_notch, "CueText", QLabel)
    qtbot.waitUntil(lambda: "Say yes to the date, hold the price." in cue.text(), timeout=2000)
    assert "Do not discount." in child(wired_notch, "LeverageText", QLabel).text()
    assert "High Power" in child(wired_notch, "LeverageBadge", QLabel).text()
    assert "They are in a hurry" in all_text(child(wired_notch, "WhyDetails"))


def test_state_event_changes_the_listening_badge(wired_notch, fake_session, qtbot):
    badge = child(wired_notch, "ListeningBadge", QLabel)
    fake_session.emit("state", "listening")
    qtbot.waitUntil(lambda: bool(badge.text().strip()), timeout=2000)
    listening = badge.text()
    fake_session.emit("state", "muted")
    qtbot.waitUntil(lambda: badge.text() != listening, timeout=2000)
    muted = badge.text()
    fake_session.emit("state", "listening")
    qtbot.waitUntil(lambda: badge.text() == listening, timeout=2000)
    assert muted != listening


def test_error_event_does_not_break_the_window(wired_notch, fake_session, qapp, qtbot):
    fake_session.emit("error", RuntimeError("429 rate limit exceeded"))
    qapp.processEvents()
    fake_session.emit("transcript", "client", "Still talking after the error.")
    label = child(wired_notch, "TranscriptText", QLabel)
    qtbot.waitUntil(lambda: "Still talking after the error." in label.text(), timeout=2000)


def test_events_from_a_worker_thread_update_the_gui(wired_notch, fake_session, qtbot):
    failures = []

    def worker():
        try:
            fake_session.emit("state", "listening")
            fake_session.emit("transcript", "client", "Spoken on the worker thread.")
            fake_session.emit("advice", Advice(cue="Advice from the worker thread."))
            fake_session.emit("error", RuntimeError("from the worker thread"))
        except BaseException as exc:
            failures.append(exc)

    thread = threading.Thread(target=worker)
    thread.start()
    thread.join(timeout=10)
    assert not thread.is_alive() and failures == []
    transcript = child(wired_notch, "TranscriptText", QLabel)
    cue = child(wired_notch, "CueText", QLabel)
    qtbot.waitUntil(lambda: "Spoken on the worker thread." in transcript.text()
                    and "Advice from the worker thread." in cue.text(), timeout=3000)


def test_without_a_session_the_demo_text_stays(notch):
    for name in ("CueText", "TranscriptText", "LeverageBadge", "LeverageText", "TargetBadge",
                 "ListeningBadge"):
        assert child(notch, name, QLabel).text().strip(), f"{name} is empty"
    assert re.search("[0-9][0-9]:[0-9][0-9] elapsed", child(notch, "TimerLabel", QLabel).text())


# --- timer --------------------------------------------------------------------------------

@pytest.mark.parametrize("elapsed, text", [(0.0, "00:00 elapsed"), (84.0, "01:24 elapsed"),
                                           (84.9, "01:24 elapsed"), (599.0, "09:59 elapsed"),
                                           (754.2, "12:34 elapsed")])
def test_timer_shows_the_session_elapsed_time(wired_notch, fake_session, qtbot, elapsed, text):
    fake_session.elapsed = elapsed
    tick_clock(wired_notch)
    label = child(wired_notch, "TimerLabel", QLabel)
    qtbot.waitUntil(lambda: text in label.text(), timeout=2500)


def test_timer_keeps_following_the_session(wired_notch, fake_session, qtbot):
    label = child(wired_notch, "TimerLabel", QLabel)
    for elapsed, text in ((5.0, "00:05 elapsed"), (65.0, "01:05 elapsed")):
        fake_session.elapsed = elapsed
        tick_clock(wired_notch)
        qtbot.waitUntil(lambda: text in label.text(), timeout=2500)


def test_no_repeating_timer_runs_without_a_session(notch):
    ticking = [t for t in notch.findChildren(QTimer) if t.isActive() and not t.isSingleShot()]
    assert ticking == []


# --- mute ---------------------------------------------------------------------------------

def test_mute_button_drives_the_session(wired_notch, fake_session):
    mute = child(wired_notch, "MuteBtn", QPushButton)
    mute.click()
    assert fake_session.mute_calls == [True]
    assert mute.isChecked()
    mute.click()
    assert fake_session.mute_calls == [True, False]
    assert not mute.isChecked()


def test_mute_button_without_a_session_is_harmless(notch):
    mute = child(notch, "MuteBtn", QPushButton)
    mute.click()
    mute.click()
    assert not mute.isChecked()


def test_mute_reaches_a_real_session(make_notch, store):
    from core.session import Session
    from tests.fakes import RecordingAudio, ScriptedTranscriber

    session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
    session.start(threaded=False)
    window = make_notch(store=store, session=session)
    mute = child(window, "MuteBtn", QPushButton)
    mute.click()
    assert session.muted is True and session.state == "muted"
    mute.click()
    assert session.muted is False and session.state == "listening"
    session.stop()


# --- screen-share toggle ------------------------------------------------------------------

UNAVAILABLE_WORDS = ("unavailable", "not available", "not supported", "unsupported")


def test_toggle_reverts_when_the_platform_refuses(notch, capture):
    capture.result = False
    toggle = child(notch, "ScreenShareToggle", QPushButton)
    status = child(notch, "ScreenShareStatus", QLabel)
    notch.show_tab(TAB_PRIVACY)

    toggle.click()

    assert capture.calls and capture.calls[-1][1] is True
    assert type(capture.calls[-1][0]) is int and capture.calls[-1][0] == int(notch.winId())
    assert not toggle.isChecked()
    assert any(word in status.text().lower() for word in UNAVAILABLE_WORDS)


def test_toggle_stays_on_when_the_platform_confirms(notch, capture):
    capture.result = True
    toggle = child(notch, "ScreenShareToggle", QPushButton)
    status = child(notch, "ScreenShareStatus", QLabel)
    visible_text = status.text()

    toggle.click()
    assert toggle.isChecked()
    assert capture.calls[-1] == (int(notch.winId()), True)
    hidden_text = status.text()
    assert hidden_text != visible_text
    assert not any(word in hidden_text.lower() for word in UNAVAILABLE_WORDS)

    toggle.click()
    assert not toggle.isChecked()
    assert capture.calls[-1] == (int(notch.winId()), False)
    assert status.text() != hidden_text
    assert capture.hidden is False


def test_toggle_screen_share_returns_the_real_state(notch, capture):
    capture.result = False
    assert notch.toggle_screen_share(True) is False
    assert not child(notch, "ScreenShareToggle", QPushButton).isChecked()
    capture.result = True
    assert notch.toggle_screen_share(True) is True
    assert child(notch, "ScreenShareToggle", QPushButton).isChecked()
    assert notch.toggle_screen_share(False) is False
    assert not child(notch, "ScreenShareToggle", QPushButton).isChecked()
    assert [call[1] for call in capture.calls] == [True, True, False]


def test_refused_toggle_can_be_tried_again(notch, capture):
    toggle = child(notch, "ScreenShareToggle", QPushButton)
    capture.result = False
    toggle.click()
    toggle.click()
    assert not toggle.isChecked()
    assert [call[1] for call in capture.calls] == [True, True]
    capture.result = True
    toggle.click()
    assert toggle.isChecked() and capture.hidden is True


def test_a_window_that_stays_hidden_keeps_its_toggle_on(notch, capture):
    toggle = child(notch, "ScreenShareToggle", QPushButton)
    capture.result = True
    toggle.click()
    capture.result = False  # the OS now refuses to make it visible again
    toggle.click()
    assert capture.hidden is True
    assert toggle.isChecked(), "the window is still hidden, so the toggle must still say so"
    assert notch.toggle_screen_share(False) is True


@pytest.mark.parametrize("hide", ["1", "0"])
@pytest.mark.parametrize("platform_says", [True, False])
def test_toggle_always_matches_the_true_state_at_startup(make_notch, capture, qapp, hide, platform_says):
    capture.result = platform_says
    settings = load_settings(env={"ALFRED_HIDE_FROM_SCREEN_SHARE": hide})
    window = make_notch(settings=settings)
    qapp.processEvents()
    toggle = child(window, "ScreenShareToggle", QPushButton)
    assert toggle.isChecked() is capture.hidden
    if hide == "0":
        assert capture.calls == []
    if not platform_says:
        assert not toggle.isChecked()


# --- hotkeys ------------------------------------------------------------------------------

def test_without_a_manager_no_hotkey_machinery_is_touched(notch):
    import sys

    assert sys.modules.get("keyboard") is None  # conftest's block is intact: never imported
    notch.shutdown()


def test_hotkeys_are_registered_through_the_injected_manager(wired_notch, fake_hotkeys):
    assert len(fake_hotkeys.registered) >= 1
    for combo, callback in fake_hotkeys.registered:
        assert isinstance(combo, str) and combo.strip()
        assert callable(callback)


def test_hotkey_callbacks_are_safe_to_call_from_another_thread(wired_notch, fake_hotkeys, qtbot, qapp):
    failures = []

    def listener():
        try:
            for _, callback in list(fake_hotkeys.registered):
                callback()
        except BaseException as exc:
            failures.append(exc)

    thread = threading.Thread(target=listener)
    thread.start()
    thread.join(timeout=10)
    assert not thread.is_alive() and failures == []
    toggles = [cb for combo, cb in fake_hotkeys.registered if combo.replace(" ", "").lower() == "ctrl+k"]
    if toggles:
        qtbot.waitUntil(lambda: wired_notch.current_state == "expanded", timeout=2000)
    qapp.processEvents()
    assert wired_notch.current_state in ("collapsed", "expanded")


def test_an_unsupported_manager_is_tolerated(make_notch):
    hotkeys = FakeHotkeys(supported=False)
    window = make_notch(hotkeys=hotkeys)
    assert hotkeys.registered == []
    window.toggle_expand()
    press_escape(window)
    assert window.current_state == "collapsed"
    window.shutdown()
    assert hotkeys.unregister_calls >= 1


# --- in-window toggle shortcut ------------------------------------------------------------

CTRL = Qt.KeyboardModifier.ControlModifier  # Qt's name for the Command key on macOS


def press_toggle(window, modifiers=CTRL):
    """Press K with the given modifiers and report the state the window ends in."""
    QTest.keyClick(window, Qt.Key.Key_K, modifiers)
    return window.current_state


def test_toggle_shortcut_is_ctrl_k_shown_as_cmd_k_on_macos(notch):
    shortcut = notch.shortcut_toggle
    assert shortcut.key() == QKeySequence("Ctrl+K")
    assert shortcut.isEnabled() and not shortcut.autoRepeat()
    native = "⌘K" if sys.platform == "darwin" else "Ctrl+K"
    assert notch.view_collapsed.toolTip() == f"Expand ({native})"


def test_toggle_shortcut_expands_and_collapses(notch):
    notch.shortcut_toggle.activated.emit()
    assert notch.current_state == "expanded"
    notch.shortcut_toggle.activated.emit()
    assert notch.current_state == "collapsed"


def test_toggle_key_press_expands_and_collapses(notch):
    assert press_toggle(notch) == "expanded"
    assert press_toggle(notch) == "collapsed"


@pytest.mark.parametrize("modifiers", [
    Qt.KeyboardModifier.NoModifier,
    Qt.KeyboardModifier.MetaModifier,  # the physical Control key on macOS
    CTRL | Qt.KeyboardModifier.ShiftModifier,
])
def test_other_k_combinations_do_not_toggle(notch, modifiers):
    assert press_toggle(notch, modifiers) == "collapsed"


def test_held_toggle_key_does_not_flap(notch):
    notch.keyPressEvent(QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_K, CTRL, "", True))
    assert notch.current_state == "collapsed"


def test_registered_global_hotkey_turns_the_window_shortcut_off(wired_notch):
    assert not wired_notch.shortcut_toggle.isEnabled()
    assert press_toggle(wired_notch) == "collapsed"  # only the global hotkey toggles, so never twice


def test_window_shortcut_stays_on_when_the_global_hotkey_fails(make_notch):
    window = make_notch(hotkeys=FakeHotkeys(supported=False))
    assert window.shortcut_toggle.isEnabled()
    assert press_toggle(window) == "expanded"


# --- shutdown -----------------------------------------------------------------------------

def test_shutdown_unregisters_the_hotkeys(wired_notch, fake_hotkeys):
    assert fake_hotkeys.unregister_calls == 0
    wired_notch.shutdown()
    assert fake_hotkeys.unregister_calls >= 1
    assert fake_hotkeys.registered == []


def test_shutdown_twice_is_safe(wired_notch, fake_hotkeys):
    assert wired_notch.shutdown() is None
    wired_notch.shutdown()
    wired_notch.shutdown()
    assert fake_hotkeys.registered == []


def test_shutdown_of_a_standalone_window(notch):
    notch.shutdown()
    notch.shutdown()


def test_shutdown_stops_the_timers(wired_notch, fake_session):
    wired_notch.show_toast("about to quit")
    wired_notch.shutdown()
    assert [t for t in wired_notch.findChildren(QTimer) if t.isActive()] == []


def test_session_events_after_shutdown_are_ignored(wired_notch, fake_session, qapp):
    label = child(wired_notch, "TranscriptText", QLabel)
    wired_notch.shutdown()
    before = label.text()
    fake_session.emit("transcript", "client", "Said after shutdown.")
    fake_session.emit("advice", Advice(cue="Advice after shutdown."))
    fake_session.emit("state", "stopped")
    fake_session.emit("error", RuntimeError("after shutdown"))
    qapp.processEvents()
    assert label.text() == before


def test_close_event_shuts_the_window_down(wired_notch, fake_hotkeys):
    wired_notch.close()
    assert fake_hotkeys.unregister_calls >= 1


def test_quit_regression_a_no_argument_signal_can_call_shutdown(wired_notch, fake_hotkeys, qapp):
    """The first prototype connected aboutToQuit to closeEvent(event), which crashed on quit."""
    emitter = Emitter()
    emitter.fired.connect(wired_notch.shutdown)
    emitter.fired.emit()  # pytest-qt fails the test if the slot raises
    qapp.processEvents()
    assert fake_hotkeys.unregister_calls >= 1
    emitter.fired.emit()


def test_quit_regression_about_to_quit_can_be_connected_to_shutdown(notch, qapp):
    qapp.aboutToQuit.connect(notch.shutdown)
    try:
        qapp.aboutToQuit.emit()
    finally:
        qapp.aboutToQuit.disconnect(notch.shutdown)


def test_about_to_quit_is_never_connected_to_close_event():
    for path in sorted((REPO_ROOT / "ui").glob("*.py")) + [REPO_ROOT / "main.py"]:
        source = path.read_text(encoding="utf-8")
        for line in source.splitlines():
            if "aboutToQuit" in line:
                assert "closeEvent" not in line, f"{path.name}: {line.strip()}"
    assert "aboutToQuit.connect" in (REPO_ROOT / "ui" / "notch.py").read_text(encoding="utf-8")


# --- run_app ------------------------------------------------------------------------------

def test_run_app_signature():
    parameters = inspect.signature(run_app).parameters
    assert list(parameters) == ["store", "session", "settings", "argv"]
    assert all(parameter.default is None for parameter in parameters.values())


def test_run_app_starts_and_quits_cleanly(tmp_path):
    code = APP_PREAMBLE + chr(10).join([
        "import ui.notch",
        "code = ui.notch.run_app(argv=['alfred'])",
        "print('exit code', code)",
        "sys.exit(code)",
    ])
    result = run_python(code, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "exit code 0" in result.stdout
    assert "Traceback" not in result.stderr
    assert list(tmp_path.glob("*.db")) == []


def test_notch_runs_as_a_script(tmp_path):
    script = REPO_ROOT / "ui" / "notch.py"
    code = APP_PREAMBLE + chr(10).join([
        "import runpy",
        f"sys.path[:] = [p for p in sys.path if p not in ('', {str(REPO_ROOT)!r})]",
        f"sys.path.insert(0, {str(script.parent)!r})",
        "for name in [n for n in sys.modules if n == 'ui' or n.startswith('ui.')]:",
        "    del sys.modules[name]",
        f"runpy.run_path({str(script)!r}, run_name='__main__')",
    ])
    result = run_python(code, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Traceback" not in result.stderr
