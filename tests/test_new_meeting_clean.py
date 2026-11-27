"""A new meeting never opens showing the previous meeting's cue, target, leverage or transcript."""

from PyQt6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QLabel, QLineEdit, QProgressBar,
                             QWidget)

from core.llm import Advice
from core.session import Session
from tests.fakes import RecordingAudio, ScriptedTranscriber

LABELS = ("CueText", "TargetBadge", "PillTarget", "LeverageBadge", "LeverageText", "WhyDetails",
          "TranscriptText")
SECRETS = ("Offer Acme the retainer.", "High Power", "Acme must launch in May.",
           "Acme has no other bidder", "acme-notes.md", "We can only pay nine thousand.")


def shown(window):
    return {name: window.findChild(QLabel, name).text() for name in LABELS}


def last_clients_meeting(session):
    session.emit("transcript", "client", "We can only pay nine thousand.")
    session.emit("advice", Advice(
        cue="Offer Acme the retainer.", target=21000, leverage="High Power",
        directive="Acme must launch in May.", rationale=("Acme has no other bidder",),
        sources=("acme-notes.md",)))
    session.state = "stopped"
    session.emit("state", "stopped")


def test_starting_a_meeting_puts_the_placeholders_back(wired_notch, fake_session):
    fresh = shown(wired_notch)
    last_clients_meeting(fake_session)
    assert all(any(secret in text for text in shown(wired_notch).values()) for secret in SECRETS)

    assert wired_notch.start_listening()

    assert shown(wired_notch) == fresh


def test_the_last_meeting_stays_readable_until_the_next_one_starts(wired_notch, fake_session):
    last_clients_meeting(fake_session)
    assert "Offer Acme the retainer." in shown(wired_notch)["CueText"]


def test_enter_in_a_new_meeting_does_not_copy_the_last_clients_cue(wired_notch, fake_session):
    last_clients_meeting(fake_session)
    wired_notch.start_listening()
    wired_notch.copy_cue()
    assert "Acme" not in QApplication.clipboard().text()


def test_a_start_that_is_refused_keeps_the_view(wired_notch, fake_session):
    last_clients_meeting(fake_session)
    fake_session.state = "stopping"
    assert not wired_notch.start_listening()
    assert "Offer Acme the retainer." in shown(wired_notch)["CueText"]


def test_the_view_is_cleared_before_the_new_meeting_can_speak(wired_notch, fake_session):
    """Advice that arrives during start() belongs to the new meeting and must survive."""
    last_clients_meeting(fake_session)
    start = fake_session.start

    def start_and_advise(threaded=True):
        meeting = start(threaded)
        fake_session.emit("advice", Advice(cue="Ask about their timeline."))
        return meeting

    fake_session.start = start_and_advise
    wired_notch.start_listening()
    assert shown(wired_notch)["CueText"] == "Ask about their timeline."


def test_a_real_second_meeting_opens_clean(make_notch, store):
    session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    fresh = shown(window)
    window.set_transcript("client", "We can only pay nine thousand.")
    window.apply_advice(Advice(cue="Offer Acme the retainer.", target=21000))
    session.start(threaded=False)
    session.stop()

    session.start = lambda threaded=False, start=session.start: start(threaded=False)
    assert window.start_listening()
    assert shown(window) == fresh
    session.stop()


# ---- the trade levers ticked for the last client

TARGET = "$18,500"
CONCEDED = "$15,000"


def concede(window, keys=("scope", "logo")):
    for key in keys:
        window.negotiation.lever_boxes[key].setChecked(True)
    assert window.negotiation.live_quote_label.text() == window.deals.value_input.text() == CONCEDED


def priced(window):
    return (window.negotiation.applied_levers(), window.negotiation.live_quote_label.text(),
            window.deals.value_input.text())


def test_a_new_meeting_starts_with_no_lever_ticked(wired_notch, fake_session):
    concede(wired_notch)
    last_clients_meeting(fake_session)
    assert wired_notch.start_listening()
    assert priced(wired_notch) == ([], TARGET, TARGET)


def test_save_deal_in_the_next_meeting_stores_the_agencys_price(make_notch, store, fake_session):
    fake_session.meeting_id = store.start_meeting("Acme discovery call")
    window = make_notch(store=store, session=fake_session)
    concede(window)
    window.save_deal()
    last_clients_meeting(fake_session)

    fake_session.meeting_id = store.start_meeting("Globex discovery call")
    window.start_listening()
    window.save_deal()

    assert [deal["value"] for deal in store.list_deals()] == [18500, 15000]  # newest first


def test_a_deal_value_the_user_typed_outlives_the_levers(wired_notch, fake_session):
    concede(wired_notch)
    wired_notch.deals.value_input.setText("$21,000")
    last_clients_meeting(fake_session)
    wired_notch.start_listening()
    assert priced(wired_notch) == ([], TARGET, "$21,000")


def test_a_start_that_is_refused_keeps_the_levers(wired_notch, fake_session):
    concede(wired_notch)
    fake_session.state = "stopping"
    assert not wired_notch.start_listening()
    assert priced(wired_notch) == (["scope", "logo"], CONCEDED, CONCEDED)


# ---- the Smart Quoter filled in for the last client

def quote_for_acme(window):
    tab = window.negotiation
    tab.service_boxes[0].setChecked(True)
    tab.timeline_combo.setCurrentIndex(2)
    tab.retainer_combo.setCurrentIndex(2)
    assert quoted(window)[3] != "Select a service"


def quoted(window):
    tab = window.negotiation
    return (tab.selected_services(), tab.timeline_combo.currentIndex(), tab.retainer_combo.currentIndex(),
            tab.quote_range_label.text(), tab.quote_detail_label.text())


def test_a_new_meeting_starts_with_an_empty_smart_quoter(wired_notch, fake_session):
    fresh = quoted(wired_notch)
    quote_for_acme(wired_notch)
    last_clients_meeting(fake_session)
    assert wired_notch.start_listening()
    assert quoted(wired_notch) == fresh == ([], 0, 0, "Select a service", "")


def test_the_next_meetings_quote_summary_holds_no_old_quote(wired_notch, fake_session, fake_store):
    quote_for_acme(wired_notch)
    last_clients_meeting(fake_session)
    wired_notch.start_listening()
    wired_notch.copy_quote_summary()
    assert QApplication.clipboard().text() == "Live quote: $18,500"
    assert fake_store.quotes == []


def test_a_start_that_is_refused_keeps_the_quote(wired_notch, fake_session):
    quote_for_acme(wired_notch)
    before = quoted(wired_notch)
    fake_session.state = "stopping"
    assert not wired_notch.start_listening()
    assert quoted(wired_notch) == before


# ---- everything on the four tabs and the pill, so a control added later is covered without being listed

PAGES = ("copilot", "negotiation", "deals", "privacy", "view_collapsed")
# The owner's switches, not the client's: a muted session stays muted and a hidden notch stays hidden.
OWNERS_SWITCHES = ("MuteBtn", "ScreenShareToggle")
# All that a new meeting keeps: the details stay open, and they hold nothing of the last client.
KEPT = {"copilot.QPushButton.WhyToggleBtn": ("Hide details ▴", False),
        "copilot.QLabel.WhyDetails": ("No rationale yet.", True)}


def controls(window):
    for page in PAGES:
        for number, widget in enumerate(getattr(window, page).findChildren(QWidget)):
            yield f"{page}.{type(widget).__name__}.{widget.objectName() or number}", widget


def everything(window) -> dict:
    """What every button, checkbox, dropdown, field, bar and label shows."""
    state = {}
    for key, widget in controls(window):
        if isinstance(widget, QAbstractButton):
            state[key] = (widget.text(), widget.isChecked())
        elif isinstance(widget, QComboBox):
            state[key] = widget.currentIndex()
        elif isinstance(widget, (QLabel, QLineEdit)):
            state[key] = (widget.text(), not widget.isHidden())
        elif isinstance(widget, QProgressBar):
            state[key] = widget.value()
    return state


def use_everything(window, session) -> list:
    """The last client's meeting with every control moved: each box ticked, each dropdown on its last
    choice, each field typed in, the details opened, the model's price applied, the deal saved."""
    moved = []
    for key, widget in controls(window):
        if isinstance(widget, QAbstractButton):
            if not widget.isCheckable() or widget.objectName() in OWNERS_SWITCHES:
                continue
            widget.setChecked(True)
        elif isinstance(widget, QComboBox):
            widget.setCurrentIndex(widget.count() - 1)
        elif isinstance(widget, QLineEdit):
            widget.setText("9000")  # good as a name, a value and a next action
        else:
            continue
        moved.append(key)
    window.copilot.toggle_why()
    last_clients_meeting(session)
    window.use_suggested_target()
    window.save_deal()
    return moved


def test_a_new_meeting_shows_what_a_first_one_did_and_what_it_keeps(wired_notch, fake_session):
    assert wired_notch.start_listening()
    fresh = everything(wired_notch)

    moved = use_everything(wired_notch, fake_session)
    used = everything(wired_notch)
    assert moved and all(used[key] != fresh[key] for key in moved)
    assert all(any(secret in str(value) for value in used.values()) for secret in SECRETS)

    assert wired_notch.start_listening()
    after = everything(wired_notch)
    assert {key: after[key] for key in fresh if after[key] != fresh[key]} == KEPT
