"""The open panel never reaches below the screen. The header, the tab bar, the toast and the footer
stay in view, and the tab between them scrolls when it is given less height than it needs."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QRect, Qt
from PyQt6.QtWidgets import QApplication, QScrollArea

from ui.notch import BASE_SIZES, SHADOW_PAD, TAB_TITLES, TOP_OFFSET
from ui.widgets import natural_height

LAPTOP = QRect(0, 25, 1366, 728)  # a 1366x768 laptop with a menu bar and a dock
SHORT = QRect(0, 0, 1366, 330)  # too short for any of the four tabs
DESKTOP = QRect(0, 0, 2560, 1400)
LONG = "Hold the anchor at the full price and trade scope instead of rate. " * 5
PILL_HEIGHT = BASE_SIZES["collapsed"][1] + 2 * SHADOW_PAD


def use_screen(monkeypatch, area):
    monkeypatch.setattr(QApplication, "primaryScreen",
                        staticmethod(lambda: SimpleNamespace(availableGeometry=lambda: QRect(area))))


def settle(window, qapp):
    window.anim.setCurrentTime(window.anim.duration())
    qapp.processEvents()


def fill(window):
    """Advice inside the existing limits, with the details open and a toast showing."""
    tab = window.copilot
    tab.set_cue(LONG)
    tab.set_transcript_text("client: " + LONG)
    tab.set_leverage("High", LONG)
    tab.toggle_why()
    tab.set_rationale([LONG, LONG], ["pricing.md"])
    window.show_toast("Cue copied to clipboard")


def needed(window):
    return window.view_expanded.content_height() + 2 * SHADOW_PAD


def scroller(page) -> QScrollArea:
    """The scroll area a tab page sits in."""
    area = page.parentWidget().parentWidget()  # the page's parent is the area's viewport
    assert isinstance(area, QScrollArea), f"{type(page).__name__} is not inside a scroll area"
    return area


def shown_area(window) -> QScrollArea:
    """The scroll area of the tab that is open."""
    area = window.view_expanded.tab_stack.currentWidget()
    assert isinstance(area, QScrollArea), f"the open tab is a bare {type(area).__name__}, not a scroll area"
    return area


def bottom(widget) -> int:
    return widget.mapToGlobal(widget.rect().bottomLeft()).y()


def top(widget) -> int:
    return widget.mapToGlobal(widget.rect().topLeft()).y()


@pytest.fixture
def tall(notch, qapp, monkeypatch):
    """An open panel whose content needs more height than the laptop screen has."""
    use_screen(monkeypatch, LAPTOP)
    notch.reposition()
    notch.toggle_expand()
    fill(notch)
    settle(notch, qapp)
    assert needed(notch) > LAPTOP.height()
    return notch


def test_window_ends_at_the_bottom_of_the_screen(tall):
    assert tall.geometry().top() == LAPTOP.top() + TOP_OFFSET
    assert tall.geometry().bottom() == LAPTOP.bottom()


def test_chrome_stays_in_view_at_full_size(tall):
    view = tall.view_expanded
    for part in (view.header, view.nav, view.toast, view.footer):
        assert part.height() >= part.minimumSizeHint().height(), part.objectName()
    assert bottom(view.footer) <= LAPTOP.bottom() - SHADOW_PAD


def test_no_text_is_cut_on_a_capped_panel(tall):
    tab = tall.copilot
    for text in (tab.cue_text, tab.leverage_text, tab.why_details, tab.transcript_text):
        assert text.height() >= text.heightForWidth(text.width()), text.objectName()


def test_the_whole_tab_can_be_scrolled_into_view(tall, qapp):
    tab, area = tall.copilot, scroller(tall.copilot)
    bar, port = area.verticalScrollBar(), area.viewport()
    assert bar.isVisible() and bar.maximum() > 0
    assert top(tab.listen_btn) >= top(port) and bottom(tab.save_deal_btn) > bottom(port)
    bar.setValue(bar.maximum())
    qapp.processEvents()
    assert bottom(tab.save_deal_btn) <= bottom(port) and top(tab.listen_btn) < top(port)


def test_chrome_does_not_move_while_the_tab_scrolls(tall, qapp):
    view = tall.view_expanded
    parts = (view.header, view.nav, view.toast, view.footer)
    before = [part.geometry() for part in parts]
    bar = scroller(tall.copilot).verticalScrollBar()
    bar.setValue(bar.maximum())
    qapp.processEvents()
    assert bar.value() > 0 and [part.geometry() for part in parts] == before


@pytest.mark.parametrize("index", range(len(TAB_TITLES)), ids=TAB_TITLES)
def test_every_tab_scrolls_on_a_screen_too_short_for_it(notch, qapp, monkeypatch, index):
    use_screen(monkeypatch, SHORT)
    notch.show_tab(index)
    settle(notch, qapp)
    area = shown_area(notch)
    page = area.widget()
    assert notch.geometry().bottom() == SHORT.bottom()
    assert area.verticalScrollBar().isVisible() and area.verticalScrollBar().maximum() > 0
    assert page.height() >= natural_height(page, page.width())


@pytest.mark.parametrize("index", range(len(TAB_TITLES)), ids=TAB_TITLES)
def test_no_scroll_bar_when_the_tab_fits(notch, qapp, monkeypatch, index):
    use_screen(monkeypatch, LAPTOP)
    notch.show_tab(index)
    settle(notch, qapp)
    area = shown_area(notch)
    assert notch.height() == needed(notch) < LAPTOP.height()
    assert area.verticalScrollBarPolicy() == Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    assert not area.verticalScrollBar().isVisible() and area.verticalScrollBar().maximum() == 0


@pytest.mark.parametrize("screen", [LAPTOP, SHORT], ids=["fits", "capped"])
def test_a_word_too_long_for_the_panel_does_not_widen_the_tab(notch, qapp, monkeypatch, screen):
    use_screen(monkeypatch, screen)
    notch.toggle_expand()
    notch.copilot.set_transcript_text("client: " + "x" * 300)
    settle(notch, qapp)
    tab, port = notch.copilot, scroller(notch.copilot).viewport()
    assert tab.transcript_text.minimumSizeHint().width() > port.width()
    assert tab.width() == port.width()
    right = tab.listen_btn.mapToGlobal(tab.listen_btn.rect().bottomRight()).x()
    assert right <= port.mapToGlobal(port.rect().bottomRight()).x()


@pytest.mark.usefixtures("motion_on")
def test_no_scroll_bar_flashes_while_a_panel_that_fits_opens(notch, qapp, monkeypatch):
    use_screen(monkeypatch, LAPTOP)
    notch.toggle_expand()
    notch.anim.setCurrentTime(notch.anim.duration() // 4)  # part of the way: shorter than its content
    qapp.processEvents()
    assert notch.height() < needed(notch)
    assert not scroller(notch.copilot).verticalScrollBar().isVisible()


def test_the_scroll_bar_goes_when_the_panel_fits_again(tall, qapp, monkeypatch):
    bar = scroller(tall.copilot).verticalScrollBar()
    assert bar.isVisible()
    use_screen(monkeypatch, DESKTOP)
    qapp.primaryScreenChanged.emit(qapp.screens()[0])
    qapp.processEvents()
    assert not bar.isVisible() and bar.maximum() == 0


def test_the_scroll_bar_goes_when_the_content_shrinks(tall, qapp):
    bar = scroller(tall.copilot).verticalScrollBar()
    tall.copilot.toggle_why()
    tall.hide_toast()
    tall.copilot.set_cue("Hold the price.")
    tall.copilot.set_transcript_text("client: ok")
    tall.copilot.set_leverage("High", "Hold.")
    settle(tall, qapp)
    assert needed(tall) < LAPTOP.height()
    assert not bar.isVisible() and bar.maximum() == 0


def test_opening_on_a_small_screen_ends_inside_it(notch, qapp, monkeypatch):
    use_screen(monkeypatch, LAPTOP)
    fill(notch)
    notch.toggle_expand()
    assert notch.anim.endValue().bottom() == LAPTOP.bottom()
    settle(notch, qapp)
    assert notch.geometry().bottom() == LAPTOP.bottom()


# ---- the opening animation: its bounce goes past the end size, and must not go past the screen

def lowest_bottom(window) -> int:
    """The lowest the window's bottom edge gets on its way to the end of the animation."""
    anim = window.anim
    bottoms = []
    for ms in range(0, anim.duration() + 1, 5):
        anim.setCurrentTime(ms)
        bottoms.append(anim.currentValue().bottom())
    return max(bottoms)


def test_opening_a_capped_panel_never_dips_below_the_screen(notch, monkeypatch):
    use_screen(monkeypatch, LAPTOP)
    fill(notch)
    notch.toggle_expand()
    assert notch.anim.endValue().bottom() == LAPTOP.bottom()
    assert lowest_bottom(notch) == LAPTOP.bottom()


@pytest.mark.parametrize("spare", [1, 20, 40, 48, 49, 50, 51, 60])
def test_opening_a_panel_that_nearly_fills_the_screen_never_dips_below_it(notch, monkeypatch, spare):
    screen = QRect(0, 0, 1366, needed(notch) + TOP_OFFSET + spare)
    use_screen(monkeypatch, screen)
    notch.toggle_expand()
    assert notch.anim.endValue().height() == needed(notch)  # it fits: nothing is capped
    assert lowest_bottom(notch) <= screen.bottom()


@pytest.mark.parametrize("spare", [60, 800])
def test_the_bounce_is_kept_where_the_screen_has_room_for_it(notch, monkeypatch, spare):
    use_screen(monkeypatch, QRect(0, 0, 1366, needed(notch) + TOP_OFFSET + spare))
    notch.toggle_expand()
    assert lowest_bottom(notch) > notch.anim.endValue().bottom()


@pytest.mark.usefixtures("motion_on")
def test_a_panel_that_grows_for_new_text_does_not_bounce(notch, qapp, monkeypatch):
    use_screen(monkeypatch, DESKTOP)
    notch.toggle_expand()
    settle(notch, qapp)
    notch.copilot.set_cue(LONG)
    assert notch.anim.endValue().height() > notch.height()
    assert lowest_bottom(notch) == notch.anim.endValue().bottom()


def test_moving_to_a_smaller_screen_shortens_the_open_panel(notch, qapp, monkeypatch):
    use_screen(monkeypatch, DESKTOP)
    notch.toggle_expand()
    fill(notch)
    settle(notch, qapp)
    assert notch.height() == needed(notch)
    use_screen(monkeypatch, LAPTOP)
    qapp.primaryScreenChanged.emit(qapp.screens()[0])
    assert notch.geometry().bottom() == LAPTOP.bottom()
    qapp.processEvents()
    assert scroller(notch.copilot).verticalScrollBar().isVisible()


def test_a_panel_that_fits_keeps_its_natural_height(notch, qapp, monkeypatch):
    use_screen(monkeypatch, LAPTOP)
    notch.toggle_expand()
    settle(notch, qapp)
    assert notch.height() == needed(notch) < LAPTOP.height()


def test_a_bigger_screen_gives_the_height_back(tall, qapp, monkeypatch):
    use_screen(monkeypatch, DESKTOP)
    qapp.primaryScreenChanged.emit(qapp.screens()[0])
    assert tall.height() == needed(tall)


@pytest.mark.parametrize("state", ["collapsed", "expanded"])
def test_a_screen_shorter_than_the_pill_leaves_a_usable_window(notch, monkeypatch, state):
    use_screen(monkeypatch, QRect(0, 0, 640, 30))
    assert notch._target_rect(state).height() == PILL_HEIGHT


# ---- where a scrolled tab stands: a tab always opens at its top, where Start/Stop Listening is

def scroll_down(window, qapp):
    bar = shown_area(window).verticalScrollBar()
    bar.setValue(bar.maximum())
    qapp.processEvents()
    assert bar.value() > 0
    return bar


@pytest.fixture
def short(wired_notch, qapp, monkeypatch):
    """An open panel on a screen too short for any tab, with a session attached."""
    use_screen(monkeypatch, SHORT)
    wired_notch.toggle_expand()
    settle(wired_notch, qapp)
    return wired_notch


def test_a_reopened_panel_starts_at_the_top(short, qapp):
    bar = scroll_down(short, qapp)
    short.collapse()
    settle(short, qapp)
    short.toggle_expand()
    settle(short, qapp)
    assert bar.value() == 0
    assert top(short.copilot.listen_btn) >= top(shown_area(short).viewport())


def test_a_tab_is_at_its_top_when_it_is_switched_to(short, qapp):
    copilot = scroll_down(short, qapp)
    short.show_tab(1)
    settle(short, qapp)
    negotiation = scroll_down(short, qapp)
    short.show_tab(0)
    settle(short, qapp)
    assert copilot.value() == 0
    short.show_tab(1)
    settle(short, qapp)
    assert negotiation.value() == 0


def test_a_new_meeting_starts_at_the_top(short, qapp, fake_session):
    bar = scroll_down(short, qapp)
    fake_session.state = "stopped"
    fake_session.emit("state", "stopped")
    assert short.start_listening()
    settle(short, qapp)
    assert bar.value() == 0


def test_a_start_that_is_refused_keeps_the_place(short, qapp, fake_session):
    bar = scroll_down(short, qapp)
    place = bar.value()
    fake_session.state = "stopping"
    assert not short.start_listening()
    assert bar.value() == place


def test_new_text_does_not_move_a_tab_that_is_being_read(short, qapp):
    bar = scroll_down(short, qapp)
    place = bar.value()
    short.set_transcript("client", LONG)
    short.show_toast("Cue copied to clipboard")
    settle(short, qapp)
    assert bar.value() >= place
