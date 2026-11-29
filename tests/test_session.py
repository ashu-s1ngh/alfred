"""core/session.py: the audio -> transcript -> advice loop, with fakes and a real temp store."""

import sys
import threading
from types import SimpleNamespace

import pytest

import core.session as session_module
from core.audio import AudioChunk, FakeAudioSource
from core.config import load_settings
from core.llm import Advice, ContextError, FakeAdvisor
from core.session import EVENTS, Session, build_session
from core.stt import FakeTranscriber
from tests.fakes import (
    SECRET,
    FakeGroqClient,
    RecordingAudio,
    ScriptedAdvisor,
    ScriptedTranscriber,
    fake_groq_module,
    fake_sounddevice_module,
)

MIC = AudioChunk(b"mic-audio", source="mic")
SYSTEM = AudioChunk(b"system-audio", source="system")
ADVICE = Advice(cue="Hold the price.", bullets=("Anchor at the target", "Trade scope first"),
                target=18500, leverage="High", directive="Trade scope if pushed.")


class Recorder:
    """Subscribes to every session event and keeps what arrives, with the thread it arrived on."""

    def __init__(self, session):
        self.transcripts, self.advice, self.states, self.errors = [], [], [], []
        self.threads = []
        self.got_transcript = threading.Event()
        self.got_error = threading.Event()
        session.subscribe("transcript", self.on_transcript)
        session.subscribe("advice", self.advice.append)
        session.subscribe("state", self.states.append)
        session.subscribe("error", self.on_error)

    def on_transcript(self, speaker, text):
        self.transcripts.append((speaker, text))
        self.threads.append(threading.current_thread())
        self.got_transcript.set()

    def on_error(self, exc):
        self.errors.append(exc)
        self.got_error.set()


class Clock:
    def __init__(self, now=100.0):
        self.now = now

    def __call__(self):
        return self.now


def make(store, chunks=(), lines=(), advice=ADVICE, **kwargs):
    audio = RecordingAudio(chunks)
    transcriber = ScriptedTranscriber(lines)
    advisor = ScriptedAdvisor(advice if isinstance(advice, list) else [advice])
    session = Session(store, audio=audio, transcriber=transcriber, advisor=advisor, **kwargs)
    return session, audio, transcriber, advisor


@pytest.fixture
def stop_sessions():
    """Sessions registered here are stopped even when the test fails, so no worker outlives it."""
    sessions = []
    yield sessions.append
    for session in sessions:
        session.stop()


# --- basics -------------------------------------------------------------------------------

def test_events_constant():
    assert EVENTS == ("transcript", "advice", "state", "error", "recovered")


def test_a_new_session_is_idle(store):
    session = Session(store)
    assert session.state == "idle"
    assert session.meeting_id is None
    assert session.elapsed == 0.0
    assert session.muted is False
    assert session.title == "Live meeting"
    assert store.list_meetings() == []


def test_subscribe_to_an_unknown_event_raises(store):
    session = Session(store)
    with pytest.raises(ValueError):
        session.subscribe("transcripts", lambda *args: None)
    for event in EVENTS:
        session.subscribe(event, lambda *args: None)


def test_step_before_start_does_nothing(store):
    session, audio, transcriber, _ = make(store, [MIC], ["hello"])
    assert session.step() is False
    assert transcriber.calls == []
    assert store.recent_transcripts() == []


# --- start --------------------------------------------------------------------------------

def test_start_creates_the_meeting_and_listens(store):
    session, audio, _, _ = make(store, title="Acme discovery call")
    events = Recorder(session)
    meeting_id = session.start(threaded=False)
    assert isinstance(meeting_id, int)
    assert session.meeting_id == meeting_id
    assert session.state == "listening"
    assert events.states == ["listening"]
    (meeting,) = store.list_meetings()
    assert (meeting["id"], meeting["title"], meeting["ended_at"]) == (
        meeting_id, "Acme discovery call", None)
    assert audio.start_calls == 1
    session.stop()


def test_unthreaded_start_runs_no_worker(store):
    before = threading.active_count()
    session, audio, _, _ = make(store, [MIC], ["hello"])
    session.start(threaded=False)
    assert threading.active_count() == before
    assert audio.reads == 0
    session.stop()


def test_threaded_start_without_audio_runs_no_worker(store):
    before = threading.active_count()
    session = Session(store)
    meeting_id = session.start()
    assert isinstance(meeting_id, int)
    assert threading.active_count() == before
    assert session.step() is False
    session.stop()
    assert session.state == "stopped"


# --- step ---------------------------------------------------------------------------------

def test_step_end_to_end_writes_transcript_and_advice(store):
    session, audio, transcriber, advisor = make(store, [SYSTEM], ["Could you build it in six weeks?"])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)

    assert session.step() is True

    assert transcriber.calls == [SYSTEM]
    assert events.transcripts == [("client", "Could you build it in six weeks?")]
    (line,) = store.recent_transcripts(meeting_id=meeting_id)
    assert (line["speaker"], line["text"]) == ("client", "Could you build it in six weeks?")
    assert events.advice == [ADVICE]
    stored = store.latest_advice(meeting_id=meeting_id)
    assert stored is not None
    assert set(ADVICE.bullets) <= set(stored["bullets"])
    assert len(advisor.calls) == 1
    assert any("Could you build it in six weeks?" in entry for entry in advisor.calls[0])
    assert events.errors == []
    session.stop()


def test_speaker_labels_follow_the_audio_source(store):
    session, _, _, _ = make(store, [MIC, SYSTEM, MIC], ["one", "two", "three"])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)
    assert [session.step() for _ in range(3)] == [True, True, True]
    assert events.transcripts == [("you", "one"), ("client", "two"), ("you", "three")]
    assert [(t["speaker"], t["text"]) for t in store.recent_transcripts(meeting_id=meeting_id)] == [
        ("you", "one"), ("client", "two"), ("you", "three")]
    session.stop()


def test_step_returns_false_when_there_is_no_chunk(store):
    session, audio, transcriber, _ = make(store, [MIC], ["only line"])
    session.start(threaded=False)
    assert session.step() is True
    assert session.step() is False
    assert session.step() is False
    assert len(transcriber.calls) == 1
    assert session.state == "listening"
    session.stop()


def test_empty_transcription_is_skipped(store):
    session, _, transcriber, advisor = make(store, [MIC, SYSTEM], ["", "now someone speaks"])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)

    session.step()
    assert len(transcriber.calls) == 1
    assert events.transcripts == [] and events.advice == [] and events.errors == []
    assert store.recent_transcripts() == [] and store.latest_advice() is None
    assert advisor.calls == []

    session.step()
    assert events.transcripts == [("client", "now someone speaks")]
    assert len(store.recent_transcripts(meeting_id=meeting_id)) == 1
    session.stop()


def test_advisor_sees_the_conversation_so_far(store):
    session, _, _, advisor = make(store, [SYSTEM, MIC], ["What is the budget?", "About eighteen."])
    session.start(threaded=False)
    session.step()
    session.step()
    first, second = advisor.calls
    assert len(first) == 1 and len(second) == 2
    assert "What is the budget?" in second[0] and "About eighteen." in second[1]
    session.stop()


def test_advisor_window_limits_the_lines_it_is_given(store):
    lines = [f"line number {n}" for n in range(5)]
    session, _, _, advisor = make(store, [MIC] * 5, lines, window=2)
    session.start(threaded=False)
    for _ in range(5):
        session.step()
    assert [len(call) for call in advisor.calls] == [1, 2, 2, 2, 2]
    assert "line number 3" in advisor.calls[-1][0] and "line number 4" in advisor.calls[-1][1]
    session.stop()


def test_session_works_with_the_contract_fakes(store):
    session = Session(store, FakeAudioSource([SYSTEM, MIC]), FakeTranscriber(["Hi there", "Hello"]),
                      FakeAdvisor(ADVICE))
    events = Recorder(session)
    meeting_id = session.start(threaded=False)
    assert session.step() is True and session.step() is True and session.step() is False
    assert events.transcripts == [("client", "Hi there"), ("you", "Hello")]
    assert events.advice == [ADVICE, ADVICE]
    assert len(store.recent_transcripts(meeting_id=meeting_id)) == 2
    session.stop()


def test_session_without_an_advisor_still_transcribes(store):
    session = Session(store, RecordingAudio([MIC]), ScriptedTranscriber(["just a transcript"]))
    events = Recorder(session)
    session.start(threaded=False)
    assert session.step() is True
    assert events.transcripts == [("you", "just a transcript")]
    assert events.advice == [] and events.errors == []
    assert store.latest_advice() is None
    session.stop()


# --- provider failures --------------------------------------------------------------------

def test_transcriber_error_reaches_subscribers_and_the_loop_goes_on(store):
    boom = RuntimeError("429 rate limit exceeded")
    session, _, _, _ = make(store, [MIC, SYSTEM], [boom, "second chunk is fine"])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)

    session.step()  # must not raise
    assert len(events.errors) == 1
    assert isinstance(events.errors[0], Exception) and "429" in str(events.errors[0])
    assert events.transcripts == [] and store.recent_transcripts() == []
    assert session.state == "listening"

    assert session.step() is True
    assert events.transcripts == [("client", "second chunk is fine")]
    assert len(store.recent_transcripts(meeting_id=meeting_id)) == 1
    assert len(events.errors) == 1
    session.stop()


def test_advisor_error_keeps_the_transcript_and_reaches_subscribers(store):
    boom = ConnectionError("advice service unreachable")
    session, _, _, _ = make(store, [MIC, MIC], ["first", "second"], advice=[boom, ADVICE])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)

    session.step()
    assert events.transcripts == [("you", "first")]
    assert [t["text"] for t in store.recent_transcripts(meeting_id=meeting_id)] == ["first"]
    assert len(events.errors) == 1 and "unreachable" in str(events.errors[0])
    assert events.advice == [] and store.latest_advice() is None
    assert session.state == "listening"

    session.step()
    assert events.advice == [ADVICE]
    assert store.latest_advice(meeting_id=meeting_id) is not None
    session.stop()


def test_audio_error_reaches_subscribers_and_the_loop_goes_on(store):
    session, _, _, _ = make(store, [OSError("input overflow"), MIC], ["after the glitch"])
    events = Recorder(session)
    session.start(threaded=False)
    session.step()
    assert len(events.errors) == 1 and "overflow" in str(events.errors[0])
    assert session.state == "listening"
    assert session.step() is True
    assert events.transcripts == [("you", "after the glitch")]
    session.stop()


def test_error_state_is_announced_and_then_cleared(store):
    session, _, _, _ = make(store, [MIC], [RuntimeError("boom")])
    events = Recorder(session)
    session.start(threaded=False)
    session.step()
    assert events.states[0] == "listening" and events.states[-1] == "listening"
    assert set(events.states) <= {"listening", "error"}
    session.stop()


# --- mute ---------------------------------------------------------------------------------

def test_mute_stops_processing_and_unmute_resumes(store):
    session, _, transcriber, _ = make(store, [MIC, SYSTEM], ["before unmute", "after unmute"])
    events = Recorder(session)
    session.start(threaded=False)

    session.set_muted(True)
    assert session.muted is True and session.state == "muted"
    assert session.step() is False
    assert transcriber.calls == [] and store.recent_transcripts() == []

    session.set_muted(False)
    assert session.muted is False and session.state == "listening"
    assert session.step() is True
    assert len(events.transcripts) == 1
    assert events.states == ["listening", "muted", "listening"]
    session.stop()


# --- elapsed ------------------------------------------------------------------------------

def test_elapsed_follows_the_injected_clock_and_freezes_on_stop(store):
    clock = Clock(100.0)
    session, _, _, _ = make(store, clock=clock)
    assert session.elapsed == 0.0
    clock.now = 500.0
    assert session.elapsed == 0.0  # still not started

    session.start(threaded=False)
    assert session.elapsed == 0.0
    clock.now = 507.5
    assert session.elapsed == pytest.approx(7.5)
    clock.now = 584.0
    assert session.elapsed == pytest.approx(84.0)

    session.stop()
    clock.now = 9999.0
    assert session.elapsed == pytest.approx(84.0)
    assert isinstance(session.elapsed, float)


# --- stop ---------------------------------------------------------------------------------

def test_stop_ends_the_meeting_and_the_audio(store):
    session, audio, _, _ = make(store, [MIC], ["hello"])
    events = Recorder(session)
    meeting_id = session.start(threaded=False)
    session.step()
    session.stop()

    assert session.state == "stopped"
    assert events.states[-1] == "stopped"
    assert audio.stop_calls >= 1
    (meeting,) = store.list_meetings()
    assert meeting["id"] == meeting_id and meeting["ended_at"] is not None
    assert session.step() is False
    assert session.meeting_id == meeting_id


def test_stop_is_idempotent(store):
    session, _, _, _ = make(store)
    events = Recorder(session)
    session.start(threaded=False)
    session.stop()
    ended_at = store.list_meetings()[0]["ended_at"]
    session.stop()
    session.stop()
    assert session.state == "stopped"
    assert events.states.count("stopped") == 1
    assert store.list_meetings()[0]["ended_at"] == ended_at
    assert len(store.list_meetings()) == 1


def test_stop_before_start_is_harmless(store):
    session, _, _, _ = make(store)
    session.stop()
    assert store.list_meetings() == []


# --- worker thread ------------------------------------------------------------------------

def test_threaded_session_processes_chunks_on_a_daemon_worker(store, stop_sessions):
    before = set(threading.enumerate())
    session, _, _, _ = make(store, [SYSTEM, MIC], ["Hello from the client", "Hello back"])
    stop_sessions(session)
    events = Recorder(session)
    done = threading.Event()
    session.subscribe("transcript", lambda speaker, text: text == "Hello back" and done.set())

    meeting_id = session.start()
    workers = [t for t in threading.enumerate() if t not in before]
    assert len(workers) == 1 and workers[0].daemon
    assert done.wait(timeout=10)

    session.stop()
    assert not workers[0].is_alive()
    assert events.transcripts == [("client", "Hello from the client"), ("you", "Hello back")]
    assert all(thread is workers[0] for thread in events.threads)
    assert [t["text"] for t in store.recent_transcripts(meeting_id=meeting_id)] == [
        "Hello from the client", "Hello back"]
    assert store.list_meetings()[0]["ended_at"] is not None
    assert session.state == "stopped"


def test_threaded_stop_is_idempotent_and_leaves_no_thread(store, stop_sessions):
    before = set(threading.enumerate())
    session, _, _, _ = make(store)
    stop_sessions(session)
    session.start()
    assert len(set(threading.enumerate()) - before) == 1
    session.stop()
    session.stop()
    assert set(threading.enumerate()) - before == set()
    assert session.state == "stopped"


def test_worker_survives_a_provider_error(store, stop_sessions, monkeypatch):
    monkeypatch.setattr(session_module, "ERROR_WAIT_SECONDS", 0.01, raising=False)
    session, _, _, _ = make(store, [MIC, SYSTEM], [RuntimeError("boom"), "still alive"])
    stop_sessions(session)
    events = Recorder(session)
    session.start()
    assert events.got_error.wait(timeout=10)
    assert events.got_transcript.wait(timeout=10)
    session.stop()
    assert [str(exc) for exc in events.errors] == ["boom"]
    assert events.transcripts == [("client", "still alive")]


def test_stop_can_be_called_from_another_thread(store, stop_sessions):
    session, _, _, _ = make(store)
    stop_sessions(session)
    session.start()
    stopper = threading.Thread(target=session.stop)
    stopper.start()
    stopper.join(timeout=10)
    assert not stopper.is_alive()
    assert session.state == "stopped"
    assert store.list_meetings()[0]["ended_at"] is not None


# --- build_session ------------------------------------------------------------------------

def settings_for(tmp_path, **env):
    env.setdefault("ALFRED_DB_PATH", str(tmp_path / "alfred.db"))
    env.setdefault("ALFRED_CONTEXT_DIR", str(tmp_path / "context"))
    return load_settings(env=env)


def test_build_session_without_a_key_gives_an_idle_session(store, tmp_path):
    before = threading.active_count()
    session = build_session(settings_for(tmp_path), store)
    assert isinstance(session, Session)
    assert getattr(session, "audio", None) is None
    assert session.state == "idle"
    session.start()
    assert threading.active_count() == before
    assert session.step() is False
    session.stop()


def test_build_session_with_a_key_but_no_packages_gives_an_idle_session(store, tmp_path):
    before = threading.active_count()
    session = build_session(settings_for(tmp_path, GROQ_API_KEY=SECRET), store)
    assert isinstance(session, Session)
    assert getattr(session, "audio", None) is None
    session.start()
    assert threading.active_count() == before
    session.stop()


@pytest.mark.parametrize("missing", ["groq", "sounddevice"])
def test_build_session_with_one_package_missing_never_raises(store, tmp_path, monkeypatch, missing):
    present = {"groq": fake_groq_module(FakeGroqClient()), "sounddevice": fake_sounddevice_module()}
    del present[missing]
    for name, module in present.items():
        monkeypatch.setitem(sys.modules, name, module)
    session = build_session(settings_for(tmp_path, GROQ_API_KEY=SECRET), store)
    assert isinstance(session, Session)
    assert getattr(session, "audio", None) is None


def test_build_session_with_key_and_packages_opens_nothing_until_started(store, tmp_path, monkeypatch):
    groq = fake_groq_module(FakeGroqClient())
    sounddevice = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "groq", groq)
    monkeypatch.setitem(sys.modules, "sounddevice", sounddevice)
    (tmp_path / "context").mkdir()
    (tmp_path / "context" / "pricing.md").write_text("Agency floor is 31000 dollars.", encoding="utf-8")
    session = build_session(settings_for(tmp_path, GROQ_API_KEY=SECRET), store)
    assert isinstance(session, Session)
    assert session.state == "idle" and session.meeting_id is None
    assert sounddevice.streams == []
    assert store.list_meetings() == []
    assert SECRET not in repr(session)


@pytest.mark.parametrize("make, reason", [
    (lambda folder: None, "the context folder was not found"),
    (lambda folder: folder.mkdir(), "the context folder has no .md file"),
], ids=["missing", "empty"])
def test_build_session_refuses_a_live_session_when_the_context_folder_gives_no_file(
        store, tmp_path, monkeypatch, make, reason):
    sounddevice = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", sounddevice)
    make(tmp_path / "context")
    with pytest.raises(ContextError) as caught:
        build_session(settings_for(tmp_path, GROQ_API_KEY=SECRET), store)
    assert (caught.value.filename, caught.value.strerror) == (None, reason)  # no file to name, and no path
    assert str(tmp_path) not in str(caught.value) and sounddevice.streams == []
    assert isinstance(build_session(settings_for(tmp_path), store), Session)  # the idle one does not look


PLAIN, PER_USER = "the context folder was not found", "the per-user context folder was not found"
THE_SAMPLE = "the sample context folder was not found"


@pytest.mark.parametrize("says, reason", [
    ({"context_dir_from_variable": False, "context_is_sample": False}, PER_USER),
    ({"context_dir_from_variable": True, "context_is_sample": False}, PLAIN),  # main() names the variable
    ({"context_dir_from_variable": True, "context_is_sample": True}, PLAIN),  # also when it names the sample
    ({"context_dir_from_variable": False, "context_is_sample": True}, THE_SAMPLE),  # a damaged checkout
    ({"context_is_sample": False}, PLAIN),  # a stand-in that lacks an answer is not guessed at
    ({"context_dir_from_variable": False}, PLAIN),
    ({"context_is_sample": True}, PLAIN),
    ({}, PLAIN),
], ids=["per-user", "variable", "variable and sample", "sample", "no variable field", "no sample field",
        "the sample, no variable field", "neither field"])
def test_a_refusal_says_per_user_or_the_sample_only_when_the_settings_say_which_and_no_variable(
        store, tmp_path, monkeypatch, says, reason):
    monkeypatch.setitem(sys.modules, "groq", fake_groq_module(FakeGroqClient()))
    monkeypatch.setitem(sys.modules, "sounddevice", fake_sounddevice_module())
    settings = SimpleNamespace(groq_api_key=SECRET, context_dir=tmp_path / "context", **says)
    with pytest.raises(ContextError) as caught:
        build_session(settings, store)
    assert (caught.value.filename, caught.value.strerror) == (None, reason)
