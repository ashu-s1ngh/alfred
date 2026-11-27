"""A price from the model is a labelled suggestion, never the target, and never one below the floor."""

import logging

import pytest
from PyQt6.QtWidgets import QLabel

from core import quoter
from core.llm import Advice

FLOOR, TARGET = quoter.DEFAULT_FLOOR, quoter.DEFAULT_TARGET


def text(window, name):
    return window.findChild(QLabel, name).text()


def targets(window):
    return text(window, "PillTarget"), text(window, "TargetBadge")


def suggestion(window):
    """The suggestion as shown, or None while its label is hidden."""
    label = window.findChild(QLabel, "SuggestedTarget")
    return None if label.isHidden() else label.text()


def test_no_suggestion_is_shown_before_any_advice(notch, wired_notch):
    assert suggestion(notch) is None and suggestion(wired_notch) is None


@pytest.mark.parametrize("target", [0, 9000, FLOOR - 1])
def test_a_figure_below_the_floor_is_refused(notch, caplog, target):
    before = targets(notch)
    with caplog.at_level(logging.WARNING, logger="ui.notch"):
        notch.apply_advice(Advice(cue="Offer them nine thousand.", target=target))
    assert targets(notch) == before and suggestion(notch) is None
    assert "below the agency floor" in text(notch, "ToastLabel")
    assert "below the agency floor" in caplog.text
    assert text(notch, "CueText") == "Offer them nine thousand."  # the advice itself is still shown


@pytest.mark.parametrize("target, shown", [(FLOOR, "AI suggests $14k"), (21000, "AI suggests $21k")])
def test_a_figure_at_or_above_the_floor_is_shown_as_a_suggestion(notch, target, shown):
    before = targets(notch)
    notch.apply_advice(Advice(cue="Hold the price.", target=target))
    assert suggestion(notch) == shown
    assert targets(notch) == before and all("$18.5k" in badge for badge in before)
    assert notch.negotiation.target_label.text() == "$18,500"  # the matrix is not moved by the model
    assert "floor" not in text(notch, "ToastLabel")


def test_the_agencys_own_target_is_not_a_suggestion(notch):
    notch.apply_advice(Advice(cue="Hold the price.", target=TARGET))
    assert suggestion(notch) is None


@pytest.mark.parametrize("later", [Advice(cue="Ask about scope."), Advice(cue="Drop to nine.", target=9000)])
def test_a_suggestion_lasts_only_as_long_as_its_advice(notch, later):
    notch.apply_advice(Advice(cue="Anchor higher.", target=21000))
    notch.apply_advice(later)
    assert suggestion(notch) is None


def test_a_new_meeting_starts_without_the_last_suggestion(wired_notch, fake_session):
    fake_session.emit("advice", Advice(cue="Anchor higher.", target=21000))
    assert suggestion(wired_notch) == "AI suggests $21k"
    wired_notch.start_listening()
    assert suggestion(wired_notch) is None


# --- "Use": the owner's click, and only that, moves the target --------------------------------

from PyQt6.QtWidgets import QCheckBox, QLineEdit, QPushButton  # noqa: E402


def use_button(window):
    return window.findChild(QPushButton, "UseSuggestionBtn")


def everywhere(window):
    """The target in each place it is shown, and the two figures derived from it."""
    return (text(window, "PillTarget"), text(window, "TargetBadge"), window.negotiation.target_label.text(),
            text(window, "LiveQuoteLabel"), window.findChild(QLineEdit, "DealValueInput").text())


AGENCY = ("Target: $18.5k", "Target $18.5k", "$18,500", "$18,500", "$18,500")
APPLIED = ("Target: $21k", "Target $21k", "$21,000", "$21,000", "$21,000")


def test_the_use_button_is_there_only_with_a_suggestion(notch):
    assert use_button(notch).isHidden()
    notch.apply_advice(Advice(cue="Anchor higher.", target=21000))
    assert not use_button(notch).isHidden()
    notch.apply_advice(Advice(cue="Ask about scope."))
    assert use_button(notch).isHidden()


def test_one_click_moves_the_target_everywhere(notch):
    assert everywhere(notch) == AGENCY
    notch.apply_advice(Advice(cue="Anchor higher.", target=21000))
    assert everywhere(notch) == AGENCY  # nothing moves until the owner says so
    use_button(notch).click()
    assert everywhere(notch) == APPLIED
    assert suggestion(notch) is None and use_button(notch).isHidden()
    assert text(notch, "ToastLabel") == "Target set to $21,000"
    assert text(notch, "CueText") == "Anchor higher."


def test_the_levers_work_from_the_applied_target(notch):
    notch.apply_advice(Advice(cue="Anchor higher.", target=21000))
    use_button(notch).click()
    notch.findChild(QCheckBox, "Lever_scope").click()
    assert text(notch, "LiveQuoteLabel") == "$18,500"  # 21,000 less the 2,500 scope trade
    assert notch.negotiation.floor_label.text() == "$14,000"


def test_the_applied_target_is_then_the_one_suggestions_are_compared_with(notch):
    notch.apply_advice(Advice(cue="Anchor higher.", target=21000))
    use_button(notch).click()
    notch.apply_advice(Advice(cue="Hold it.", target=21000))
    assert suggestion(notch) is None
    notch.apply_advice(Advice(cue="Back to list.", target=TARGET))
    assert suggestion(notch) == "AI suggests $18.5k"


def test_a_figure_below_the_floor_cannot_be_applied_even_if_forced(notch):
    notch.copilot.suggested_amount = 9000  # not reachable through apply_advice
    notch.use_suggested_target()
    assert everywhere(notch) == AGENCY


def test_a_new_meeting_goes_back_to_the_agency_target(wired_notch, fake_session):
    fake_session.emit("advice", Advice(cue="Anchor higher.", target=21000))
    use_button(wired_notch).click()
    wired_notch.start_listening()
    assert everywhere(wired_notch) == AGENCY


def test_a_deal_value_typed_ahead_of_the_call_survives_that_reset(wired_notch, fake_session):
    fake_session.emit("advice", Advice(cue="Anchor higher.", target=21000))
    use_button(wired_notch).click()
    wired_notch.findChild(QLineEdit, "DealValueInput").setText("$30,000")
    wired_notch.start_listening()
    assert everywhere(wired_notch) == AGENCY[:4] + ("$30,000",)


def test_the_panel_is_sized_for_the_row_with_and_without_the_button(wired_notch, qtbot):
    wired_notch.toggle_expand()
    view = wired_notch.view_expanded
    fresh = view.content_height()
    wired_notch.copilot.set_suggestion(21000)
    with_button = view.content_height()
    assert with_button > fresh
    qtbot.waitUntil(lambda: wired_notch._target_rect("expanded", with_button).height() == wired_notch.height())
    wired_notch.copilot.set_suggestion(None)
    qtbot.waitUntil(lambda: wired_notch._target_rect("expanded", fresh).height() == wired_notch.height())
