"""A new meeting never opens showing the previous meeting's cue, target, leverage or transcript."""

from PyQt6.QtWidgets import QApplication, QLabel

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
