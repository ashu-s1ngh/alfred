"""Stop Listening returns at once: the microphone, the worker and the database finish off-thread."""

import logging
import threading

import pytest
from PyQt6.QtWidgets import QLabel, QPushButton

import core.session as session_module
from core.audio import AudioChunk
from core.session import Session
from tests.fakes import RecordingAudio, ScriptedTranscriber

MIC = AudioChunk(b"\0\0" * 160, source="mic")
WAIT = 10  # seconds; only reached when something is broken


class GatedTranscriber:
    """Blocks inside transcribe() until released, like a slow network call."""

    def __init__(self, result="said before the stop"):
        self.result = result
        self.entered = threading.Event()
        self.release = threading.Event()

    def transcribe(self, chunk):
        self.entered.set()
        self.release.wait(WAIT)
        return self.result


class SignallingAudio(RecordingAudio):
    """Records when stop() was called and can hang inside it, like a stuck audio device."""

    def __init__(self, chunks=(), hang=False):
        super().__init__(chunks)
        self.stopped = threading.Event()
        self.release = threading.Event()
        if not hang:
            self.release.set()

    def stop(self):
        super().stop()
        self.stopped.set()
        self.release.wait(WAIT)


class States:
    def __init__(self, session):
        self.seen = []
        self.errors = []
        self.stopped = threading.Event()
        session.subscribe("state", self.on_state)
        session.subscribe("error", self.errors.append)

    def on_state(self, state):
        self.seen.append(state)
        if state == "stopped":
            self.stopped.set()


def ended(store):
    return [meeting["ended_at"] is not None for meeting in store.list_meetings()]


# --- session ---------------------------------------------------------------------------------

def test_stop_returns_while_a_transcription_call_is_still_in_flight(store):
    audio, transcriber = SignallingAudio([MIC]), GatedTranscriber()
    session = Session(store, audio, transcriber)
    states = States(session)
    session.start()
    assert transcriber.entered.wait(WAIT)
    worker = session._thread

    session.stop(wait=False)  # would hang here for JOIN_TIMEOUT_SECONDS if it waited

    assert session.state == "stopping" and worker.is_alive()
    assert audio.stopped.wait(WAIT)          # the microphone is released without waiting for the call
    assert not states.stopped.is_set() and ended(store) == [False]

    transcriber.release.set()
    assert states.stopped.wait(WAIT)
    assert states.seen == ["listening", "stopping", "stopped"]
    assert ended(store) == [True] and states.errors == []
    assert store.recent_transcripts() == []  # what was said before the stop is not stored after it
    worker.join(WAIT)


def test_stop_returns_while_the_audio_device_hangs(store):
    audio = SignallingAudio(hang=True)
    session = Session(store, audio, ScriptedTranscriber([]))
    states = States(session)
    session.start()

    session.stop(wait=False)

    assert audio.stopped.wait(WAIT)
    assert session.state == "stopping" and ended(store) == [False]
    audio.release.set()
    assert states.stopped.wait(WAIT)
    assert session.state == "stopped" and ended(store) == [True]


def test_stopping_is_always_reported_before_stopped(store):
    for _ in range(20):  # nothing to wait for, so the helper thread finishes immediately
        session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
        states = States(session)
        session.start(threaded=False)
        session.stop(wait=False)
        assert states.stopped.wait(WAIT)
        assert states.seen == ["listening", "stopping", "stopped"]
        assert session.state == "stopped"


def test_elapsed_time_freezes_when_stop_is_requested(store):
    now = [100.0]
    audio = SignallingAudio(hang=True)
    session = Session(store, audio, clock=lambda: now[0])
    states = States(session)
    session.start(threaded=False)
    now[0] = 130.0
    session.stop(wait=False)
    now[0] = 500.0
    assert session.elapsed == 30.0
    audio.release.set()
    assert states.stopped.wait(WAIT)
    assert session.elapsed == 30.0


def test_start_is_refused_until_the_stop_has_finished(store):
    audio = SignallingAudio(hang=True)
    session = Session(store, audio, ScriptedTranscriber([]))
    states = States(session)
    first = session.start(threaded=False)
    session.stop(wait=False)

    with pytest.raises(RuntimeError, match="still stopping"):
        session.start(threaded=False)
    assert session.meeting_id == first and len(store.list_meetings()) == 1

    audio.release.set()
    assert states.stopped.wait(WAIT)
    second = session.start(threaded=False)
    assert second != first and session.state == "listening"
    session.stop()
    assert ended(store) == [True, True]


def test_a_second_stop_while_stopping_does_not_end_the_meeting_twice(store, monkeypatch):
    calls = []
    end_meeting = store.end_meeting
    monkeypatch.setattr(store, "end_meeting", lambda mid: (calls.append(mid), end_meeting(mid)))
    audio = SignallingAudio(hang=True)
    session = Session(store, audio)
    states = States(session)
    meeting_id = session.start(threaded=False)

    session.stop(wait=False)
    session.stop(wait=False)
    assert session.state == "stopping"
    audio.release.set()
    assert states.stopped.wait(WAIT)
    assert calls == [meeting_id] and audio.stop_calls == 1
    assert states.seen == ["listening", "stopping", "stopped"]


def test_a_waiting_stop_waits_for_a_stop_already_under_way(store, monkeypatch):
    """What main() does on quit: the meeting must be closed before the database is."""
    audio = SignallingAudio(hang=True)
    session = Session(store, audio)
    session.start(threaded=False)
    session.stop(wait=False)
    assert audio.stopped.wait(WAIT)
    # The microphone is let go by the waiting stop's own join, not by a clock: let go before the join,
    # the first stop would be over and nothing would be left to wait for.
    helper = session._finisher
    join = helper.join
    monkeypatch.setattr(helper, "join", lambda timeout=None: (audio.release.set(), join(timeout))[1])

    session.stop()

    assert session.state == "stopped" and ended(store) == [True]
    assert session._finisher is None


def test_a_database_error_while_finishing_is_reported_and_does_not_jam_the_session(store, monkeypatch):
    def boom(meeting_id):
        raise OSError("disk full")

    session = Session(store, RecordingAudio([]))
    states = States(session)
    session.start(threaded=False)
    with monkeypatch.context() as patch:
        patch.setattr(store, "end_meeting", boom)
        session.stop(wait=False)
        assert states.stopped.wait(WAIT)
    assert [str(error) for error in states.errors] == ["disk full"]
    assert session.state == "stopped"
    session.start(threaded=False)  # not stuck in "stopping"
    session.stop()


def test_a_call_that_fails_while_stopping_does_not_show_an_error_state(store):
    class FailsLate(GatedTranscriber):
        def transcribe(self, chunk):
            super().transcribe(chunk)
            raise TimeoutError("request timed out")

    transcriber = FailsLate()
    session = Session(store, RecordingAudio([MIC]), transcriber)
    states = States(session)
    session.start()
    assert transcriber.entered.wait(WAIT)
    session.stop(wait=False)
    transcriber.release.set()
    assert states.stopped.wait(WAIT)
    assert states.seen == ["listening", "stopping", "stopped"]
    assert [type(error) for error in states.errors] == [TimeoutError]


def test_the_default_stop_still_blocks_until_everything_is_finished(store):
    session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
    states = States(session)
    session.start()
    session.stop()
    assert states.seen == ["listening", "stopped"]  # no "stopping": the caller waited
    assert ended(store) == [True] and session._finisher is None


# --- window ----------------------------------------------------------------------------------

def child(window, name, kind):
    widget = window.findChild(kind, name)
    assert widget is not None, name
    return widget


def test_stop_button_does_not_wait_for_a_slow_call(make_notch, store, qtbot):
    transcriber = GatedTranscriber()
    session = Session(store, RecordingAudio([MIC]), transcriber)
    window = make_notch(store=store, session=session)
    button = child(window, "StartListeningBtn", QPushButton)
    badge = child(window, "ListeningBadge", QLabel)

    button.click()
    assert transcriber.entered.wait(WAIT)
    button.click()  # returns although the call is still in flight

    assert session.state == "stopping" and not window.is_listening()
    assert button.text() == "Stopping…" and not button.isEnabled()
    assert badge.text() == "● Stopping"
    assert window.view_expanded.mic_label.text() == "● Mic: Stopping"

    transcriber.release.set()
    qtbot.waitUntil(lambda: button.text() == "Start Listening" and button.isEnabled(), timeout=5000)
    assert badge.text() == "● Stopped" and ended(store) == [True]
    assert window.view_expanded.mic_label.text() == "● Mic: Off"
    assert child(window, "ToastLabel", QLabel).isHidden()


def test_start_listening_is_refused_while_the_last_meeting_is_closing(make_notch, store, qtbot):
    audio = SignallingAudio(hang=True)
    session = Session(store, audio, ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    button = child(window, "StartListeningBtn", QPushButton)
    window.start_listening()
    window.stop_listening()

    assert window.start_listening() is False
    assert "ending the last meeting" in child(window, "ToastLabel", QLabel).text()
    assert len(store.list_meetings()) == 1 and audio.start_calls == 1

    audio.release.set()
    qtbot.waitUntil(lambda: button.isEnabled(), timeout=5000)
    assert window.start_listening() is True
    session.stop()


def test_quitting_while_a_stop_is_under_way_closes_the_meeting_quietly(make_notch, store, caplog,
                                                                       monkeypatch):
    audio = SignallingAudio(hang=True)
    session = Session(store, audio)
    window = make_notch(store=store, session=session)
    window.start_listening()
    window.stop_listening()
    assert audio.stopped.wait(WAIT)
    # Let go by the waiting stop's own join, as in the waiting stop's test above: never before it.
    helper = session._finisher
    join = helper.join
    monkeypatch.setattr(helper, "join", lambda timeout=None: (audio.release.set(), join(timeout))[1])

    with caplog.at_level(logging.ERROR):
        window.shutdown()            # aboutToQuit
        session.stop()               # main() on the way out
    assert session.state == "stopped" and ended(store) == [True]
    assert [r.getMessage() for r in caplog.records if r.levelno >= logging.ERROR] == []
