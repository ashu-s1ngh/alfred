"""The open panel never reaches below the screen: the buttons, the toast and the footer stay in view."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QRect
from PyQt6.QtWidgets import QApplication

from ui.notch import BASE_SIZES, SHADOW_PAD, TOP_OFFSET

LAPTOP = QRect(0, 25, 1366, 728)  # a 1366x768 laptop with a menu bar and a dock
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


def test_chrome_and_buttons_stay_in_view_at_full_size(tall):
    view = tall.view_expanded
    for part in (view.header, view.nav, view.toast, view.footer):
        assert part.height() >= part.minimumSizeHint().height(), part.objectName()
    for part in (view.footer, tall.copilot.save_deal_btn):
        bottom = part.mapToGlobal(part.rect().bottomLeft()).y()
        assert bottom <= LAPTOP.bottom() - SHADOW_PAD, part.objectName()


def test_opening_on_a_small_screen_ends_inside_it(notch, qapp, monkeypatch):
    use_screen(monkeypatch, LAPTOP)
    fill(notch)
    notch.toggle_expand()
    assert notch.anim.endValue().bottom() == LAPTOP.bottom()
    settle(notch, qapp)
    assert notch.geometry().bottom() == LAPTOP.bottom()


def test_moving_to_a_smaller_screen_shortens_the_open_panel(notch, qapp, monkeypatch):
    use_screen(monkeypatch, DESKTOP)
    notch.toggle_expand()
    fill(notch)
    settle(notch, qapp)
    assert notch.height() == needed(notch)
    use_screen(monkeypatch, LAPTOP)
    qapp.primaryScreenChanged.emit(qapp.screens()[0])
    assert notch.geometry().bottom() == LAPTOP.bottom()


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
