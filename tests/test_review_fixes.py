"""Regression tests for the independent review: each would fail on the code before its fix."""

import logging
import sqlite3
import sys
import threading
from contextlib import closing

import pytest
from PyQt6.QtWidgets import QApplication, QLabel, QProgressBar, QPushButton

import core.session as session_module
import main as main_module
import ui.notch
from core.audio import AudioChunk
from core.llm import Advice, parse_advice
from core.session import Session
from tests.fakes import FakeWindll, RecordingAudio, ScriptedAdvisor, ScriptedTranscriber, run_python
from ui.notch import TAB_COPILOT, TAB_DEALS, NotchWindow

MIC = AudioChunk(b"\0\0" * 160, source="mic")


def child(window, name, kind):
    widget = window.findChild(kind, name)
    assert widget is not None, name
    return widget


class GatedTranscriber:
    """Blocks inside transcribe() until released, like a slow network call."""

    def __init__(self, result):
        self.result = result
        self.entered = threading.Event()
        self.release = threading.Event()

    def transcribe(self, chunk):
        self.entered.set()
        self.release.wait(10)
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


# --- session: results that arrive after stop() ------------------------------------------------

def test_a_call_that_fails_after_stop_does_not_lock_the_listen_button(make_notch, store, qtbot,
                                                                     monkeypatch):
    monkeypatch.setattr(session_module, "JOIN_TIMEOUT_SECONDS", 0.05)
    transcriber = GatedTranscriber(TimeoutError("request timed out"))
    session = Session(store, RecordingAudio([MIC]), transcriber)
    window = make_notch(store=store, session=session)
    button = child(window, "StartListeningBtn", QPushButton)

    button.click()
    assert transcriber.entered.wait(10)
    worker = session._thread
    button.click()  # the stop gives up waiting for the slow call
    qtbot.waitUntil(lambda: button.text() == "Start Listening", timeout=5000)
    transcriber.release.set()
    worker.join(10)
    qtbot.wait(20)  # deliver the late failure

    assert session.state == "stopped"
    assert button.text() == "Start Listening" and button.isEnabled()
    button.click()
    assert session.state == "listening"
    session.stop()


def test_a_chunk_heard_before_stop_is_not_logged_into_the_next_meeting(store, monkeypatch):
    monkeypatch.setattr(session_module, "JOIN_TIMEOUT_SECONDS", 0.05)
    transcriber = GatedTranscriber("words from the first meeting")
    session = Session(store, RecordingAudio([MIC]), transcriber)
    session.start()
    assert transcriber.entered.wait(10)
    worker = session._thread
    session.stop()
    session.start(threaded=False)
    transcriber.release.set()
    worker.join(10)
    assert store.recent_transcripts() == []
    session.stop()


def test_advice_that_arrives_after_stop_is_dropped(store, monkeypatch):
    monkeypatch.setattr(session_module, "JOIN_TIMEOUT_SECONDS", 0.05)
    entered, release = threading.Event(), threading.Event()

    class SlowAdvisor:
        def advise(self, lines):
            entered.set()
            release.wait(10)
            return Advice(cue="Too late.")

    session = Session(store, RecordingAudio([MIC]), ScriptedTranscriber(["hello"]), SlowAdvisor())
    advice = []
    session.subscribe("advice", advice.append)
    session.start()
    assert entered.wait(10)
    worker = session._thread
    session.stop()
    release.set()
    worker.join(10)
    assert advice == [] and store.latest_advice() is None


# --- session: mute ----------------------------------------------------------------------------

def test_mute_stops_the_audio_source_and_unmute_restarts_it(store):
    audio = RecordingAudio([])
    session = Session(store, audio, ScriptedTranscriber([]))
    session.start(threaded=False)
    assert (audio.start_calls, audio.stop_calls) == (1, 0)
    session.set_muted(True)
    assert audio.stop_calls == 1
    session.set_muted(False)
    assert audio.start_calls == 2
    session.stop()


def test_speech_transcribed_after_mute_is_discarded(store):
    session = None

    class MutesMidCall:
        def transcribe(self, chunk):
            session.set_muted(True)  # the user mutes while the request is in flight
            return "said before mute"

    session = Session(store, RecordingAudio([MIC]), MutesMidCall(), ScriptedAdvisor([Advice(cue="x")]))
    session.start(threaded=False)
    session.step()
    assert store.recent_transcripts() == [] and store.latest_advice() is None
    session.stop()


def test_mute_pressed_before_start_listening_shows_and_can_be_undone(make_notch, store):
    session = Session(store, RecordingAudio([]), ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    mute = child(window, "MuteBtn", QPushButton)

    mute.click()
    assert session.muted and mute.isChecked() and mute.text() == "Resume listening"
    mute.click()
    assert not session.muted and not mute.isChecked()
    window.start_listening()
    assert session.state == "listening"
    session.stop()


# --- bridge: events after the window is gone --------------------------------------------------

@pytest.mark.parametrize("shut_down_first", [True, False])
def test_session_events_after_the_window_is_deleted_log_no_errors(qapp, store, capture, caplog,
                                                                  shut_down_first):
    from PyQt6 import sip

    session = Session(store, RecordingAudio([]))
    window = NotchWindow(store=store, session=session)
    window.start_listening()
    if shut_down_first:
        window.shutdown()  # what aboutToQuit does before main() stops the session
    sip.delete(window)
    with caplog.at_level(logging.ERROR):
        session.stop()
    assert session.state == "stopped"
    assert [r.getMessage() for r in caplog.records if r.levelno >= logging.ERROR] == []


# --- main: lifecycle --------------------------------------------------------------------------

def _newer_schema(path):
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 99")


@pytest.mark.parametrize("make_bad", [
    lambda path: path.mkdir(),
    lambda path: path.write_bytes(b"this is not a database " * 100),
    _newer_schema,
], ids=["directory", "not-sqlite", "newer-schema"])
def test_main_reports_an_unusable_database_without_a_traceback(monkeypatch, tmp_path, capsys,
                                                               make_bad):
    db = tmp_path / "alfred.db"
    make_bad(db)
    monkeypatch.setenv("ALFRED_DB_PATH", str(db))
    monkeypatch.setattr(main_module, "ENV_FILE", tmp_path / ".env")
    monkeypatch.setattr(ui.notch, "run_app", lambda **kwargs: pytest.fail("UI started"))
    assert main_module.main([]) == 2
    err = capsys.readouterr().err
    assert err.startswith("ALFRED: cannot open the database") and err.count("\n") == 1


CTRL_C_APP = """
import signal, socket, sqlite3, sys
for _name in ("groq", "sounddevice", "keyboard"):
    sys.modules[_name] = None
def _no_network(*args, **kwargs):
    raise RuntimeError("network access attempted")
socket.socket.connect = socket.create_connection = socket.getaddrinfo = _no_network
import core.platform_support as _ps
_ps.set_capture_excluded = lambda hwnd, excluded: False
import core.session as _cs
from core.audio import FakeAudioSource
_cs.build_session = lambda settings, store: _cs.Session(store, FakeAudioSource([]))
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication
_exec = QApplication.exec
def _listen_then_ctrl_c(*args):
    notch = next(w for w in QApplication.topLevelWidgets() if hasattr(w, "start_listening"))
    QTimer.singleShot(0, notch.start_listening)
    QTimer.singleShot(100, lambda: signal.raise_signal(signal.SIGINT))
    return _exec()
QApplication.exec = _listen_then_ctrl_c
import main
main.ENV_FILE = ENV_FILE
code = main.main(["alfred"])
print("exit code", code)
sys.exit(code)
"""


def test_ctrl_c_while_listening_quits_cleanly_and_ends_the_meeting(tmp_path):
    db = tmp_path / "appdata" / "alfred.db"
    code = f"ENV_FILE = {str(tmp_path / '.env')!r}\n" + CTRL_C_APP
    result = run_python(code, tmp_path, ALFRED_DB_PATH=str(db))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "exit code 0" in result.stdout and "Traceback" not in result.stderr
    with closing(sqlite3.connect(db)) as conn:
        ended = conn.execute("SELECT ended_at FROM meetings").fetchall()
    assert len(ended) == 1 and ended[0][0] is not None


def test_run_app_quits_on_ctrl_c_and_restores_the_previous_handler(qapp, capture):
    import signal

    from PyQt6.QtCore import QTimer

    before, font, seen = signal.getsignal(signal.SIGINT), qapp.font(), []

    def press_ctrl_c():
        seen.append(signal.getsignal(signal.SIGINT))
        signal.raise_signal(signal.SIGINT)

    def once(after_ms, slot):
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(slot)
        timer.start(after_ms)
        return timer

    # Timers the test keeps and stops, so that nothing it posted outlives it: the net's quit would end
    # the app's run in whichever test is running one three seconds on, and a Ctrl+C left posted by a
    # run_app() that failed before its loop would find Python's own handler.
    presses = once(0, press_ctrl_c)
    net = once(3000, qapp.quit)  # safety net: never hang the suite
    try:
        assert ui.notch.run_app() == 0
    finally:
        presses.stop()
        net.stop()
        qapp.setFont(font)
    assert seen and seen[0] is not before
    assert signal.getsignal(signal.SIGINT) is before


# --- llm, notch, store, platform: behaviour that had no test ---------------------------------

def test_parse_advice_ignores_text_after_the_json_object():
    advice = parse_advice('{"cue": "Hold at $18,500.", "target": 18500}\nI used the {pricing} rules.')
    assert advice.cue == "Hold at $18,500." and advice.target == 18500


def test_enter_copies_the_cue_only_from_the_copilot_tab(notch):
    clipboard = QApplication.clipboard()
    notch.show_tab(TAB_DEALS)
    clipboard.setText("unchanged")
    notch.copy_cue()
    assert clipboard.text() == "unchanged"
    notch.show_tab(TAB_COPILOT)
    notch.copy_cue()
    assert clipboard.text() == child(notch, "CueText", QLabel).text()


def test_max_concession_and_range_bar_follow_the_template(notch):
    negotiation = notch.negotiation
    bar = notch.findChild(QProgressBar)
    assert negotiation.max_concession_label.text() == "-$4,500"  # design/code.html disp-concession
    assert (bar.maximum(), bar.value()) == (4500, 4500)
    negotiation.lever_boxes["scope"].setChecked(True)
    assert bar.value() == 2000


def test_end_meeting_keeps_the_first_end_time(store, monkeypatch):
    import core.store

    meeting = store.start_meeting("Call")
    monkeypatch.setattr(core.store.time, "time", lambda: 1000.0)
    store.end_meeting(meeting)
    monkeypatch.setattr(core.store.time, "time", lambda: 2000.0)
    store.end_meeting(meeting)
    assert store.list_meetings()[0]["ended_at"] == 1000.0


def test_capture_exclusion_declares_the_64_bit_safe_signature(monkeypatch):
    import ctypes
    from ctypes import wintypes

    from core import platform_support

    monkeypatch.setattr(sys, "platform", "win32")
    windll = FakeWindll(result=1)
    monkeypatch.setattr(ctypes, "windll", windll, raising=False)
    assert platform_support.set_capture_excluded(0x7FFF_0000_1234, True) is True
    assert windll.affinity.argtypes == (wintypes.HWND, wintypes.DWORD)


def test_a_new_meeting_does_not_send_the_last_meetings_lines_to_the_advisor(store):
    advisor = ScriptedAdvisor([Advice(cue="ok")])
    session = Session(store, RecordingAudio([MIC]), ScriptedTranscriber(["first meeting"]), advisor)
    session.start(threaded=False)
    session.step()
    session.stop()
    session.audio.items.append(MIC)
    session.transcriber.items.append("second meeting")
    session.start(threaded=False)
    session.step()
    assert advisor.calls[-1] == ["you: second meeting"]
    session.stop()


def test_the_worker_backs_off_after_each_error(store):
    session = Session(store, RecordingAudio([RuntimeError("device lost")] * 3))
    session.start(threaded=False)

    class Stop(threading.Event):
        waits = []

        def wait(self, timeout=None):
            self.waits.append(timeout)
            if len(self.waits) == 3:
                self.set()
            return self.is_set()

    session._run(Stop())
    assert Stop.waits == [session_module.ERROR_WAIT_SECONDS] * 3
    session.stop()


def test_stopping_the_microphone_discards_buffered_audio(monkeypatch):
    from core.audio import SoundDeviceAudioSource
    from tests.fakes import fake_sounddevice_module

    fake = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "sounddevice", fake)
    source = SoundDeviceAudioSource(chunk_seconds=1.0)
    source.start()
    fake.streams[0].feed(bytes(16000 * 2 * 2 + 10))  # two full chunks and a partial one
    source.stop()
    assert source.read_chunk() is None and not source._buffer


# --- follow-ups to the review's "found, not fixed" list ---------------------------------------

def test_a_microphone_that_fails_to_start_leaves_no_half_started_meeting(make_notch, store, qtbot):
    from PyQt6.QtWidgets import QLabel, QPushButton

    from core.session import Session
    from tests.fakes import RecordingAudio, ScriptedTranscriber

    class DeadMicrophone(RecordingAudio):
        def start(self):
            super().start()
            raise OSError("no input device")

    session = Session(store, DeadMicrophone(), ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    button = window.findChild(QPushButton, "StartListeningBtn")

    assert window.start_listening() is False
    assert not window.is_listening()
    qtbot.waitUntil(lambda: button.text() == "Start Listening" and button.isEnabled(), timeout=5000)
    assert session.state == "stopped"
    assert [m["ended_at"] is not None for m in store.list_meetings()] == [True]
    assert "microphone" in window.findChild(QLabel, "ToastLabel").text().lower()


def test_an_empty_model_reply_is_no_advice_not_a_crash():
    from types import SimpleNamespace

    from core.llm import GroqAdvisor

    class Client:
        def __init__(self, response):
            self.chat = SimpleNamespace(completions=SimpleNamespace(create=lambda **kwargs: response))

    for response in (SimpleNamespace(choices=[]), SimpleNamespace(choices=None), SimpleNamespace()):
        advice = GroqAdvisor("key", "model", "prompt", client=Client(response)).advise(["client: hi"])
        assert advice.cue == "" and advice.bullets == ()


@pytest.mark.parametrize("amount, text", [
    (950, "$950"), (18500, "$18.5k"), (20000, "$20k"), (999_949, "$999.9k"), (999_950, "$1M"),
    (1_000_000, "$1M"), (1_250_000, "$1.2M"), (25_000_000, "$25M"), (-4500, "-$4.5k"),
])
def test_money_short_switches_to_millions(amount, text):
    from ui.formatting import money_short

    assert money_short(amount) == text


@pytest.mark.parametrize("text, amount", [
    ("$18,500", 18500), ("18500", 18500), ("1,234,567", 1234567), ("2.5", 3), ("3.5", 4), ("$ 950.49", 950),
])
def test_parse_money_accepts_amounts_and_rounds_halves_up(text, amount):
    from ui.formatting import parse_money

    assert parse_money(text) == amount


@pytest.mark.parametrize("text", ["1,,2", "1,2", "12,34", ",500", "18,5000", "1.2.3", "", "abc", "-5"])
def test_parse_money_rejects_misplaced_commas_and_junk(text):
    from ui.formatting import parse_money

    with pytest.raises(ValueError):
        parse_money(text)


def test_a_very_long_transcript_is_shortened_on_screen_but_not_in_the_database(make_notch, store):
    from PyQt6.QtWidgets import QLabel

    from ui.tabs import MAX_TRANSCRIPT_CHARS

    window = make_notch(store=store)
    long_text = "word " * 2000
    store.log_transcript("client", long_text)
    window.set_transcript("client", long_text)
    shown = window.findChild(QLabel, "TranscriptText").text()
    assert len(shown) < MAX_TRANSCRIPT_CHARS + 20 and shown.endswith("…”")
    assert store.recent_transcripts()[0]["text"] == long_text.strip()
