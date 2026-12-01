"""A database write that fails does not hide the live transcript or the advice."""

import logging
import sqlite3
import threading
from contextlib import closing

import pytest
from PyQt6.QtWidgets import QLabel

from core.audio import AudioChunk
from core.llm import Advice
from core.session import Session
from tests.fakes import RecordingAudio, ScriptedAdvisor, ScriptedTranscriber

MIC = AudioChunk(b"\0\0" * 160, source="mic")
ADVICE = Advice(cue="Hold the price.", bullets=("Anchor first",))
LOCKED = sqlite3.OperationalError("database is locked")


@pytest.fixture(scope="module", autouse=True)
def locked_is_left_with_no_frame():
    """After the last test of the file and its fixtures: the one below has run for each test."""
    yield
    assert LOCKED.__traceback__ is None


@pytest.fixture(autouse=True)
def locked_keeps_no_frame():
    """`LOCKED` is one object, raised by name: its traceback would keep the frames of the last test that
    raised it, and with them that test's window, to the end of the session."""
    yield
    LOCKED.__traceback__ = None


class Events:
    def __init__(self, session):
        self.seen = []
        for name in ("transcript", "advice", "error", "recovered"):
            session.subscribe(name, lambda *args, name=name: self.seen.append((name, *args)))

    def named(self, name):
        return [event[1:] for event in self.seen if event[0] == name]


def failing(monkeypatch, store, method, times=1):
    """Make `store.method` raise "database is locked" for its first `times` calls."""
    real, left = getattr(store, method), [times]

    def write(*args, **kwargs):
        if left[0] > 0:
            left[0] -= 1
            raise LOCKED
        return real(*args, **kwargs)

    monkeypatch.setattr(store, method, write)


@pytest.fixture
def session(store):
    advisor = ScriptedAdvisor([ADVICE, ADVICE])
    session = Session(store, RecordingAudio([MIC, MIC]), ScriptedTranscriber(["first", "second"]), advisor)
    session.events = Events(session)
    session.start(threaded=False)
    yield session
    session.stop()


def test_a_transcript_that_cannot_be_stored_is_still_shown_and_advised_on(session, store, monkeypatch):
    failing(monkeypatch, store, "log_transcript")
    assert session.step() is True
    events = session.events
    assert events.named("transcript") == [("you", "first")]
    assert events.named("advice") == [(ADVICE,)]
    assert events.named("error") == [(LOCKED,)]
    assert any("first" in line for line in session.advisor.calls[0])
    assert session.state == "listening"


def test_advice_that_cannot_be_stored_is_still_shown(session, store, monkeypatch):
    failing(monkeypatch, store, "log_advice")
    session.step()
    assert session.events.named("advice") == [(ADVICE,)]
    assert session.events.named("error") == [(LOCKED,)]
    assert [line["text"] for line in store.recent_transcripts()] == ["first"]


def test_a_step_whose_write_failed_is_not_announced_as_recovered(session, store, monkeypatch):
    failing(monkeypatch, store, "log_transcript")
    session.step()
    assert session.events.named("recovered") == []
    session.step()  # the database is back
    assert session.events.named("recovered") == [()]
    assert [line["text"] for line in store.recent_transcripts()] == ["second"]


def test_the_window_shows_the_line_and_keeps_the_failure_on_the_pill(make_notch, session, store, monkeypatch):
    window = make_notch(store=store, session=session)
    failing(monkeypatch, store, "log_transcript")
    session.step()
    assert "first" in window.findChild(QLabel, "TranscriptText").text()
    assert window.findChild(QLabel, "CueText").text() == "Hold the price."
    assert window.findChild(QLabel, "PillSub").text() == "Error"
    session.step()
    assert window.findChild(QLabel, "PillSub").text() == "Listening"


# --- a meeting whose end could not be written is ended later, with its real end time ---------

def open_meetings(store):
    return [meeting["id"] for meeting in store.list_meetings() if meeting["ended_at"] is None]


def stop_with_a_locked_database(session, store, monkeypatch, times=1):
    """Returns the meeting's id and the wall-clock window in which it really ended."""
    import time

    failing(monkeypatch, store, "end_meeting", times)
    before = time.time()
    session.stop()
    return session.meeting_id, (before, time.time())


def test_a_meeting_whose_end_failed_is_ended_when_the_next_one_starts(session, store, monkeypatch):
    import core.store

    meeting, (before, after) = stop_with_a_locked_database(session, store, monkeypatch)
    assert open_meetings(store) == [meeting]
    assert session.events.named("error") == [(LOCKED,)]

    monkeypatch.setattr(core.store.time, "time", lambda: after + 3600)  # the retry comes an hour later
    session.start(threaded=False)
    assert open_meetings(store) == [session.meeting_id]
    ended = {row["id"]: row["ended_at"] for row in store.list_meetings()}[meeting]
    assert before <= ended <= after


def test_it_is_also_ended_by_a_later_stop(session, store, monkeypatch):
    meeting, _ = stop_with_a_locked_database(session, store, monkeypatch)
    session.stop()
    assert open_meetings(store) == []


def test_it_is_also_ended_by_the_stop_made_at_quit(session, store, monkeypatch):
    """A quit is two stops: the closing window's, which does not wait, then main()'s, which finds
    the first still releasing the microphone and waits for it. The first one's write then fails."""
    failing(monkeypatch, store, "end_meeting")
    released = threading.Event()
    monkeypatch.setattr(session.audio, "stop", lambda: released.wait(10))
    session.stop(wait=False)
    helper = session._finisher
    join = helper.join
    monkeypatch.setattr(helper, "join", lambda timeout=None: (released.set(), join(timeout))[1])

    session.stop()

    assert not helper.is_alive() and session.events.named("error") == [(LOCKED,)]
    assert open_meetings(store) == []


def test_a_retry_that_fails_is_kept_for_the_next_one_and_stays_quiet(session, store, monkeypatch):
    first, _ = stop_with_a_locked_database(session, store, monkeypatch, times=2)
    session.start(threaded=False)  # the retry fails; the new meeting still starts
    assert open_meetings(store) == [session.meeting_id, first]
    assert len(session.events.named("error")) == 1
    session.stop()
    assert open_meetings(store) == []


def test_the_store_ends_a_meeting_at_a_given_time_and_keeps_the_first(store):
    meeting = store.start_meeting("Call")
    store.end_meeting(meeting, ended_at=1000.0)
    store.end_meeting(meeting, ended_at=2000.0)
    store.end_meeting(meeting)
    assert store.list_meetings()[0]["ended_at"] == 1000.0


# --- the same through the window and main(): a quit while listening --------------------------

@pytest.fixture
def quit_while_listening(make_notch, monkeypatch, tmp_path):
    """Runs the real main() with a window that starts listening and is closed, as a user quits
    in a call. The meeting's end fails `times` times. The closing window's stop is held inside
    the microphone until main()'s stop waits for it: the order a quit has, without a sleep."""
    import core.session
    import main
    import ui.notch

    db = tmp_path / "data" / "alfred.db"
    monkeypatch.setenv("ALFRED_DB_PATH", str(db))
    monkeypatch.setattr(main, "ENV_FILE", tmp_path / ".env")
    audio, released, seen = RecordingAudio([]), threading.Event(), []
    monkeypatch.setattr(core.session, "build_session",
                        lambda settings, store: Session(store, audio, ScriptedTranscriber([])))

    def quit_in_a_call(times):
        def run_app(store=None, session=None, settings=None, argv=None):
            failing(monkeypatch, store, "end_meeting", times)
            session.subscribe("error", seen.append)
            window = make_notch(store=store, session=session)
            assert window.start_listening()
            monkeypatch.setattr(audio, "stop", lambda: released.wait(10))
            window.close()
            helper = session._finisher
            assert helper is not None, "closing the window did not stop the session"
            join = helper.join
            monkeypatch.setattr(helper, "join", lambda timeout=None: (released.set(), join(timeout))[1])
            return 0

        monkeypatch.setattr(ui.notch, "run_app", run_app)
        assert main.main([]) == 0
        with closing(sqlite3.connect(db)) as conn:
            return [row[0] for row in conn.execute("SELECT ended_at FROM meetings")], seen

    return quit_in_a_call


def test_a_quit_while_listening_ends_the_meeting_whose_end_failed(quit_while_listening):
    ended, errors = quit_while_listening(times=1)
    assert errors == [LOCKED]
    assert len(ended) == 1 and ended[0] is not None


def test_a_quit_whose_retry_fails_too_exits_and_leaves_the_meeting_open(quit_while_listening, caplog):
    """Nothing is left to retry with once the process is gone: the repair at the next launch
    (checklist 2.5, "Close meetings left open by a crash") is what ends this one."""
    with caplog.at_level(logging.WARNING, logger="core.session"):
        ended, errors = quit_while_listening(times=2)
    assert ended == [None] and errors == [LOCKED]  # announced once, the retry only logged
    assert "is still not ended" in caplog.text
