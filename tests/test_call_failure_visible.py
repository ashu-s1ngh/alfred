"""A failed call stays visible on the collapsed pill; it is not replaced at once by a green "Listening"."""

import pytest
from PyQt6.QtCore import QPropertyAnimation
from PyQt6.QtWidgets import QLabel

from core.llm import Advice


def text(window, name):
    return window.findChild(QLabel, name).text()


def pill(window):
    view = window.view_collapsed
    return (text(window, "PillSub"), view.dot._tone,
            view.pulse.state() == QPropertyAnimation.State.Running)


def failed_call(session):
    """What Session._report sends: "error", the error itself, then back to the resting state."""
    for state in ("error", "listening"):
        if state == "listening":
            session.emit("error", RuntimeError("401 invalid api key"))
        session.state = state
        session.emit("state", state)


@pytest.mark.usefixtures("motion_on")
def test_a_failed_call_stays_on_the_pill(wired_notch, fake_session):
    assert pill(wired_notch) == ("Listening", "emerald", True)
    failed_call(fake_session)
    assert pill(wired_notch) == ("Error", "red", False)
    assert "last call failed" in wired_notch.copilot.status_label.text()


def test_the_microphone_is_still_reported_as_on(wired_notch, fake_session):
    failed_call(fake_session)
    assert text(wired_notch, "ListeningBadge") == "● Listening"
    assert wired_notch.view_expanded.mic_label.text() == "● Mic: On"


@pytest.mark.usefixtures("motion_on")
def test_the_next_call_that_works_clears_it(wired_notch, fake_session):
    failed_call(fake_session)
    fake_session.emit("recovered")
    assert pill(wired_notch) == ("Listening", "emerald", True)
    assert "failed" not in wired_notch.copilot.status_label.text()


@pytest.mark.usefixtures("motion_on")
@pytest.mark.parametrize("event", [("transcript", "client", "Hello again."),
                                   ("advice", Advice(cue="Hold the price."))])
def test_a_line_or_advice_alone_does_not_clear_it(wired_notch, fake_session, event):
    """Both are shown even when storing them failed; only the session knows the call worked."""
    failed_call(fake_session)
    fake_session.emit(*event)
    assert pill(wired_notch) == ("Error", "red", False)


@pytest.mark.usefixtures("motion_on")
def test_muting_after_a_failed_call_shows_muted(wired_notch, fake_session):
    failed_call(fake_session)
    wired_notch.set_muted(True)
    assert pill(wired_notch) == ("Muted", "amber", False)


@pytest.mark.usefixtures("motion_on")
def test_a_new_meeting_does_not_inherit_the_failure(wired_notch, fake_session):
    failed_call(fake_session)
    wired_notch.stop_listening()
    assert pill(wired_notch)[:2] == ("Live Copilot", "neutral")
    assert wired_notch.start_listening()
    assert pill(wired_notch) == ("Listening", "emerald", True)


@pytest.mark.usefixtures("motion_on")
def test_an_error_outside_a_meeting_marks_nothing(wired_notch, fake_session):
    wired_notch.stop_listening()
    fake_session.emit("error", RuntimeError("the meeting could not be closed"))
    fake_session.state = "listening"
    fake_session.emit("state", "listening")
    assert pill(wired_notch) == ("Listening", "emerald", True)


@pytest.mark.usefixtures("motion_on")
def test_an_un_mute_that_works_after_one_that_failed_shows_listening(wired_notch, fake_session):
    wired_notch.set_muted(True)
    fake_session.state = "error"  # the microphone did not reopen
    fake_session.emit("state", "error")
    fake_session.emit("error", RuntimeError("device busy"))
    assert pill(wired_notch) == ("Error", "red", False)
    wired_notch.set_muted(False)
    assert pill(wired_notch) == ("Listening", "emerald", True)


@pytest.mark.usefixtures("motion_on")
def test_a_real_session_whose_call_fails_and_then_works(make_notch, store):
    from core.audio import AudioChunk
    from core.session import Session
    from tests.fakes import RecordingAudio, ScriptedTranscriber

    mic = AudioChunk(b"\0\0" * 160, source="mic")
    session = Session(store, RecordingAudio([mic, mic]),
                      ScriptedTranscriber([RuntimeError("401 invalid api key"), "Hello again."]))
    session.start(threaded=False)
    window = make_notch(store=store, session=session)
    session.step()
    assert session.state == "listening" and pill(window) == ("Error", "red", False)
    session.step()
    assert pill(window) == ("Listening", "emerald", True)
    session.stop()


# --- "recovered": a call that works after one that failed, even when nobody speaks ------------

MIC_CHUNK = b"\0\0" * 160


def failing_session(store, chunks, lines):
    from core.audio import AudioChunk
    from core.session import Session
    from tests.fakes import RecordingAudio, ScriptedTranscriber

    audio = RecordingAudio([AudioChunk(MIC_CHUNK, source="mic") for _ in range(chunks)])
    session = Session(store, audio, ScriptedTranscriber(lines))
    session.seen = []
    session.subscribe("recovered", lambda: session.seen.append("recovered"))
    session.start(threaded=False)
    return session


def test_a_silent_call_that_works_after_a_failure_is_announced_once(store):
    session = failing_session(store, 3, [RuntimeError("timeout"), "", ""])
    session.step()
    assert session.seen == []
    session.step()
    session.step()
    assert session.seen == ["recovered"]
    session.stop()


def test_nothing_is_announced_without_a_failure_or_without_a_call(store):
    session = failing_session(store, 1, ["", RuntimeError("timeout")])
    session.step()  # a call that works with no failure before it
    assert session.seen == []
    session.stop()

    session = failing_session(store, 1, [RuntimeError("timeout")])
    session.step()
    assert session.step() is False  # no audio to send: no call was made
    assert session.seen == []
    session.stop()


def test_a_new_meeting_does_not_announce_the_last_meetings_recovery(store):
    session = failing_session(store, 2, [RuntimeError("timeout"), ""])
    session.step()
    session.stop()
    session.start(threaded=False)
    session.step()
    assert session.seen == []
    session.stop()


@pytest.mark.usefixtures("motion_on")
def test_silence_after_a_failed_call_clears_the_pill(make_notch, store):
    session = failing_session(store, 2, [RuntimeError("401 invalid api key"), ""])
    window = make_notch(store=store, session=session)
    session.step()
    assert pill(window) == ("Error", "red", False)
    session.step()
    assert pill(window) == ("Listening", "emerald", True)
    session.stop()
