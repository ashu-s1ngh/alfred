"""The session's state says what the microphone is doing, also after something failed."""

import logging
import threading

import pytest
from PyQt6.QtWidgets import QLabel, QPushButton

import core.session as session_module
from core.audio import AudioChunk
from core.session import Session
from tests.fakes import RecordingAudio, ScriptedTranscriber
from tests.test_review_fixes import GatedTranscriber


MIC = AudioChunk(b"\0\0" * 160, source="mic")


class FlakyMic:
    """An audio source that knows whether it is open. `fail_start` makes `start()` raise."""

    def __init__(self, chunks=()):
        self.chunks = list(chunks)
        self.open = False
        self.fail_start = False
        self.reads_while_closed = 0

    def start(self):
        if self.fail_start:
            raise RuntimeError("device busy")
        self.open = True

    def read_chunk(self):
        if not self.open:
            self.reads_while_closed += 1
            raise RuntimeError("stream is closed")
        return self.chunks.pop(0) if self.chunks else None

    def stop(self):
        self.open = False


def muted_session(store):
    """A running, muted meeting and its microphone, with every state and error recorded."""
    mic = FlakyMic()
    session = Session(store, mic, ScriptedTranscriber([]))
    states, errors = [], []
    session.subscribe("state", states.append)
    session.subscribe("error", errors.append)
    session.start(threaded=False)
    session.set_muted(True)
    return session, mic, states, errors


# --- a failed un-mute ------------------------------------------------------------------------

def test_a_failed_unmute_never_says_listening_and_never_reads_the_closed_mic(store):
    session, mic, states, errors = muted_session(store)
    mic.fail_start = True
    session.set_muted(False)
    for _ in range(3):  # what the worker thread does next
        session.step()
    assert not mic.open and mic.reads_while_closed == 0
    assert session.state == "error" and states == ["listening", "muted", "error"]
    assert session.muted  # still muted, so the control still offers "Resume listening"
    assert len(errors) == 1
    session.stop()


def test_a_failed_unmute_can_be_tried_again(store):
    session, mic, states, _ = muted_session(store)
    mic.fail_start = True
    session.set_muted(False)
    mic.fail_start = False
    session.set_muted(False)
    assert mic.open and not session.muted
    assert session.state == "listening" and states[-2:] == ["error", "listening"]
    session.stop()


def test_the_window_shows_a_failed_unmute_and_resumes_on_the_next_click(make_notch, store, qtbot):
    mic = FlakyMic()
    session = Session(store, mic, ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    badge = window.findChild(QLabel, "ListeningBadge")
    mute = window.findChild(QPushButton, "MuteBtn")
    assert window.start_listening()

    mute.click()
    mic.fail_start = True
    mute.click()
    qtbot.waitUntil(lambda: badge.text() == "● Error", timeout=2000)
    assert not mic.open and mute.text() == "Resume listening"

    mic.fail_start = False
    mute.click()
    qtbot.waitUntil(lambda: badge.text() == "● Listening", timeout=2000)
    assert mic.open and mute.text() == "Mute listening"

    window.stop_listening()
    qtbot.waitUntil(lambda: session.state == "stopped", timeout=5000)


# --- the microphone flag itself: closed means closed, whatever the mute flag says ------------

@pytest.mark.parametrize("during_the_call", ["a mute", "a mute, then an un-mute that fails"])
def test_a_call_that_fails_after_a_mute_ends_muted(store, during_the_call):
    session = None
    mic = FlakyMic([MIC])

    class FailingCall:
        def transcribe(self, chunk):
            session.set_muted(True)
            if "un-mute" in during_the_call:
                mic.fail_start = True
                session.set_muted(False)
            raise RuntimeError("call failed")

    session = Session(store, mic, FailingCall())
    states = []
    session.subscribe("state", states.append)
    session.start(threaded=False)
    for _ in range(3):
        session.step()
    assert session.state == "muted" and states.count("listening") == 1  # only the start
    assert not mic.open and mic.reads_while_closed == 0
    session.stop()


def test_a_microphone_that_fails_at_start_is_never_read(store):
    mic = FlakyMic([MIC])
    mic.fail_start = True
    session = Session(store, mic, ScriptedTranscriber(["never heard"]))
    states = []
    session.subscribe("state", states.append)
    session.start(threaded=False)
    for _ in range(3):
        session.step()
    assert states == ["error"] and mic.reads_while_closed == 0
    session.stop()


@pytest.mark.parametrize("mic_open, muted, state", [(True, False, "listening"), (False, True, "muted"),
                                                    (False, False, "error")])
def test_the_state_after_a_failure_follows_the_microphone(store, mic_open, muted, state):
    session = Session(store)
    session._audio_on, session._muted = mic_open, muted
    assert session._resting_state() == state


def test_the_microphone_flag_follows_the_microphone_through_every_step(store):
    mic = FlakyMic()
    session = Session(store, mic, ScriptedTranscriber([]))
    session.set_muted(True)
    steps = [lambda: session.start(threaded=False),  # a meeting that starts muted
             lambda: session.set_muted(False), lambda: session.set_muted(True),
             lambda: setattr(mic, "fail_start", True) or session.set_muted(False),
             lambda: setattr(mic, "fail_start", False) or session.set_muted(False),
             session.stop]
    for number, step in enumerate(steps):
        step()
        assert session._audio_on is mic.open, f"after step {number}"


def test_a_subscriber_that_stops_the_session_on_an_error_has_the_last_word(store):
    mic = FlakyMic([MIC])
    session = Session(store, mic, ScriptedTranscriber([RuntimeError("call failed")]))
    session.subscribe("error", lambda exc: session.stop())
    session.start(threaded=False)
    session.step()
    assert session.state == "stopped" and not mic.open


# --- a call left over from the previous meeting ----------------------------------------------

def stopped_with_a_call_in_flight(store, monkeypatch):
    """A meeting stopped while its network call hangs. `fail_now()` lets that call time out."""
    monkeypatch.setattr(session_module, "JOIN_TIMEOUT_SECONDS", 0.05)
    call = GatedTranscriber(TimeoutError("request timed out"))
    session = Session(store, RecordingAudio([MIC]), call)
    session.start()
    assert call.entered.wait(10)
    worker = session._thread
    session.stop()  # gives up waiting for the slow call
    states, errors = [], []
    session.subscribe("state", states.append)
    session.subscribe("error", errors.append)

    def fail_now():
        call.release.set()
        worker.join(10)

    return session, states, errors, fail_now


def test_a_failure_from_the_previous_meetings_call_leaves_the_new_meeting_alone(store, monkeypatch, caplog):
    session, states, errors, fail_now = stopped_with_a_call_in_flight(store, monkeypatch)
    session.start(threaded=False)
    with caplog.at_level(logging.INFO, logger="core.session"):
        fail_now()
    assert session.state == "listening" and states == ["listening"]
    assert errors == []
    assert "TimeoutError" in caplog.text and "request timed out" not in caplog.text  # logged by type only
    session.stop()


def test_a_failure_from_the_previous_meetings_call_leaves_a_muted_meeting_muted(store, monkeypatch):
    session, states, errors, fail_now = stopped_with_a_call_in_flight(store, monkeypatch)
    session.set_muted(True)
    session.start(threaded=False)
    fail_now()
    assert session.state == "muted" and states == ["muted"] and errors == []
    session.stop()


def test_a_meeting_started_while_an_old_failure_is_being_reported_is_left_alone(store, monkeypatch):
    """Start Listening lands in the middle of the report of the previous meeting's failed call."""
    session, states, _, fail_now = stopped_with_a_call_in_flight(store, monkeypatch)
    set_state, emit, starts = session._set_state, session._emit, []

    def start_now(event_or_state):
        if event_or_state == "error" and not starts:
            starts.append(threading.Thread(target=session.start, kwargs={"threaded": False}))
            starts[0].start()
            starts[0].join(0.1)  # finishes here unless the report holds the state lock

    def hooked_set_state(state, *args, **kwargs):
        start_now(state)
        set_state(state, *args, **kwargs)

    def hooked_emit(event, *args):
        start_now(event)
        emit(event, *args)

    session._set_state, session._emit = hooked_set_state, hooked_emit
    fail_now()
    starts[0].join(5)
    assert session.state == "listening" and states == ["listening"]
    session.stop()


# --- a mute or un-mute at the very moment a failure is being reported ------------------------

@pytest.mark.parametrize("muted_during_the_call", [True, False])
def test_a_reported_failure_cannot_overwrite_a_newer_mute_or_unmute(store, muted_during_the_call):
    """The user's click lands between the report choosing a state to return to and setting it."""
    session = None

    class FailingCall:
        def transcribe(self, chunk):
            session.set_muted(muted_during_the_call)
            raise RuntimeError("call failed")

    mic = FlakyMic([MIC])
    session = Session(store, mic, FailingCall())
    session.start(threaded=False)
    resting, clicks = session._resting_state, []

    def click_just_after_the_state_is_chosen():
        state = resting()
        if not clicks:
            clicks.append(threading.Thread(target=session.set_muted, args=(not muted_during_the_call,)))
            clicks[0].start()
            clicks[0].join(0.1)  # finishes here unless the report holds the state lock
        return state

    session._resting_state = click_just_after_the_state_is_chosen
    session.step()
    clicks[0].join(5)

    assert session.muted is not muted_during_the_call
    assert mic.open is muted_during_the_call  # the click un-muted (open) or muted (closed)
    assert session.state == ("listening" if mic.open else "muted")
    session.stop()
