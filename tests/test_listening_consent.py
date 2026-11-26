"""Audio capture starts only when the user presses Start Listening, never at launch."""

import pytest
from PyQt6.QtWidgets import QLabel, QPushButton

import main as main_module
from core.audio import AudioChunk
from core.session import Session
from tests.fakes import FakeSession, RecordingAudio, ScriptedTranscriber


def child(window, name, kind):
    widget = window.findChild(kind, name)
    assert widget is not None, name
    return widget


def listen_button(window):
    return child(window, "StartListeningBtn", QPushButton)


@pytest.fixture
def idle_session():
    session = FakeSession()
    session.state = "idle"
    return session


# --- launch ----------------------------------------------------------------------------------

def test_main_never_starts_the_session(monkeypatch, tmp_path):
    import core.session
    import ui.notch

    session = FakeSession()
    session.state = "idle"
    seen = {}

    def run_app(**kwargs):
        seen.update(kwargs, calls_at_launch=list(session.calls))
        return 0

    monkeypatch.setenv("ALFRED_DB_PATH", str(tmp_path / "alfred.db"))
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env")
    monkeypatch.setattr(core.session, "build_session", lambda settings, store: session)
    monkeypatch.setattr(ui.notch, "run_app", run_app)

    assert main_module.main([]) == 0
    assert seen["session"] is session
    assert seen["calls_at_launch"] == []          # an audio source is attached, yet nothing started
    assert session.calls == ["stop"]              # only the clean-up on exit


def test_building_and_using_the_window_does_not_start_the_session(make_notch, idle_session, fake_store):
    window = make_notch(store=fake_store, session=idle_session)
    for tab in range(4):
        window.show_tab(tab)
    window.collapse()
    window.toggle_expand()
    child(window, "MuteBtn", QPushButton).click()
    child(window, "MuteBtn", QPushButton).click()
    assert "start" not in idle_session.calls


# --- the button ------------------------------------------------------------------------------

def test_button_starts_and_stops_listening(make_notch, idle_session):
    window = make_notch(session=idle_session)
    button = listen_button(window)
    badge = child(window, "ListeningBadge", QLabel)
    assert button.isEnabled() and button.text() == "Start Listening"
    assert badge.text() == "● Idle"
    assert "Groq" in button.toolTip()

    button.click()
    assert idle_session.calls == ["start"]
    assert button.text() == "Stop Listening" and badge.text() == "● Listening"
    assert window.is_listening()

    button.click()
    assert idle_session.calls == ["start", "stop"]
    assert idle_session.stop_waits == [False]     # the window never waits for the stop to finish
    assert button.text() == "Start Listening" and badge.text() == "● Stopped"
    assert not window.is_listening()


def test_button_is_disabled_without_an_audio_source(make_notch, idle_session):
    idle_session.audio = None
    window = make_notch(session=idle_session)
    button = listen_button(window)
    assert not button.isEnabled()
    assert "GROQ_API_KEY" in button.toolTip()
    assert window.start_listening() is False
    assert idle_session.calls == []
    assert not child(window, "ToastLabel", QLabel).isHidden()


def test_button_is_disabled_in_the_standalone_window(notch):
    assert not listen_button(notch).isEnabled()
    assert notch.start_listening() is False
    notch.stop_listening()  # no session: must not raise


def test_a_failing_start_is_reported_and_leaves_the_button_ready(make_notch, idle_session, monkeypatch):
    def boom(threaded=True):
        raise RuntimeError("no input device")

    monkeypatch.setattr(idle_session, "start", boom)
    window = make_notch(session=idle_session)
    assert window.start_listening() is False
    assert listen_button(window).text() == "Start Listening"
    assert "RuntimeError" in child(window, "ToastLabel", QLabel).text()


def test_a_failing_stop_is_reported(make_notch, idle_session, monkeypatch):
    window = make_notch(session=idle_session)
    listen_button(window).click()

    def boom(wait=True):
        raise RuntimeError("device busy")

    monkeypatch.setattr(idle_session, "stop", boom)
    window.stop_listening()
    assert "RuntimeError" in child(window, "ToastLabel", QLabel).text()


def test_button_follows_state_changes_from_the_session(make_notch, idle_session, qtbot):
    window = make_notch(session=idle_session)
    button = listen_button(window)
    for state, text in (("listening", "Stop Listening"), ("muted", "Stop Listening"),
                        ("error", "Stop Listening"), ("stopped", "Start Listening")):
        idle_session.state = state
        idle_session.emit("state", state)
        qtbot.waitUntil(lambda: button.text() == text, timeout=1000)


# --- a real session and database -------------------------------------------------------------

def test_nothing_is_captured_or_stored_until_the_button_is_pressed(make_notch, store, qtbot):
    audio = RecordingAudio([AudioChunk(b"\0\0" * 160, source="mic")])
    session = Session(store, audio, ScriptedTranscriber(["hello there"]))
    window = make_notch(store=store, session=session)
    button = listen_button(window)

    assert session.state == "idle" and session.meeting_id is None
    assert audio.start_calls == 0 and audio.reads == 0
    assert store.list_meetings() == [] and store.recent_transcripts() == []

    button.click()
    transcript = child(window, "TranscriptText", QLabel)
    qtbot.waitUntil(lambda: "hello there" in transcript.text(), timeout=3000)
    assert audio.start_calls == 1
    assert [m["ended_at"] for m in store.list_meetings()] == [None]
    assert [t["text"] for t in store.recent_transcripts()] == ["hello there"]

    button.click()
    qtbot.waitUntil(lambda: button.text() == "Start Listening", timeout=5000)
    assert session.state == "stopped" and audio.stop_calls >= 1
    assert store.list_meetings()[0]["ended_at"] is not None


def test_listening_can_be_started_again_as_a_new_meeting(make_notch, store, qtbot):
    session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    button = listen_button(window)
    for _ in range(2):
        button.click()
        assert session.state == "listening"
        button.click()
        qtbot.waitUntil(lambda: button.text() == "Start Listening", timeout=5000)
        assert session.state == "stopped"
    meetings = store.list_meetings()
    assert len(meetings) == 2 and all(m["ended_at"] is not None for m in meetings)


def test_shutdown_does_not_start_or_require_a_started_session(make_notch, idle_session):
    window = make_notch(session=idle_session)
    window.shutdown()
    assert "start" not in idle_session.calls
