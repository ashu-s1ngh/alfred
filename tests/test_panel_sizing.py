"""The open panel fits its content in the same turn the content changes, never one update behind."""

import pytest
from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout

from ui.notch import SHADOW_PAD, NotchWindow
from ui.widgets import label, natural_height

LONG = "Hold the anchor at the full price and trade scope instead of rate. " * 5
CHANGES = {
    "cue": lambda tab: tab.set_cue(LONG),
    "transcript": lambda tab: tab.set_transcript_text("client: " + LONG),
    "leverage": lambda tab: tab.set_leverage("High", LONG),
    "rationale": lambda tab: (tab.toggle_why(), tab.set_rationale([LONG, LONG], ["pricing.md"])),
}


def settle(window, qapp):
    """Let the resize animation and every queued layout pass finish."""
    window.anim.setCurrentTime(window.anim.duration())
    qapp.processEvents()
    return window.height() - 2 * SHADOW_PAD


def clipped(window):
    return [(text.objectName(), text.height(), text.heightForWidth(text.width()))
            for text in window.view_expanded.findChildren(QLabel)
            if text.isVisible() and text.wordWrap() and text.height() < text.heightForWidth(text.width())]


@pytest.fixture
def panel(notch, qapp):
    notch.toggle_expand()
    settle(notch, qapp)
    return notch


@pytest.mark.parametrize("change", CHANGES)
def test_panel_grows_for_new_text_at_once(panel, qapp, change):
    before = settle(panel, qapp)
    CHANGES[change](panel.copilot)
    assert panel.anim.endValue().height() - 2 * SHADOW_PAD > before  # asked for in the same turn
    assert settle(panel, qapp) == panel.view_expanded.content_height()
    assert clipped(panel) == []


def test_panel_shrinks_again_for_shorter_text(panel, qapp):
    before = settle(panel, qapp)
    original = panel.copilot.cue_text.text()
    panel.copilot.set_cue(LONG)
    assert settle(panel, qapp) > before
    panel.copilot.set_cue(original)
    assert settle(panel, qapp) == before


def test_hiding_the_details_leaves_no_gap(panel, qapp):
    before = settle(panel, qapp)
    panel.copilot.toggle_why()
    assert settle(panel, qapp) > before
    panel.copilot.toggle_why()
    assert settle(panel, qapp) == before == panel.view_expanded.content_height()


def test_panel_expanded_before_its_first_show_has_the_same_height(qtbot, capture, panel, qapp):
    early = NotchWindow()
    qtbot.addWidget(early)
    early.toggle_expand()
    early.show()
    assert settle(early, qapp) == settle(panel, qapp)


def test_natural_height_sees_text_changed_inside_a_nested_card(qtbot):
    page, card, text = QFrame(), QFrame(), label("short", wrap=True)
    qtbot.addWidget(page)
    QVBoxLayout(card).addWidget(text)
    QVBoxLayout(page).addWidget(card)
    before = natural_height(page, 200)
    text.setText(LONG)
    assert natural_height(page, 200) > before  # no event loop turn in between
    text.setText("short")
    assert natural_height(page, 200) == before
