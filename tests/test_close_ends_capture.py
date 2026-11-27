"""Closing the window ends capture: a hidden notch must never keep the microphone open."""

import logging

import pytest
from PyQt6.QtWidgets import QApplication

from core.session import Session
from tests.fakes import FakeHotkeys, FakeSession, RecordingAudio, ScriptedTranscriber
from tests.test_session_state_truth import FlakyMic


def test_closing_the_window_stops_the_session_without_waiting(make_notch):
    session = FakeSession()
    window = make_notch(session=session)
    assert window.close()
    assert session.calls == ["stop"]
    assert session.stop_waits == [False]  # the GUI thread never waits for a call in flight
    assert not window.isVisible()


def test_closing_releases_the_microphone_and_ends_the_meeting(make_notch, store, qtbot):
    audio = RecordingAudio([])
    session = Session(store, audio, ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    assert window.start_listening()
    assert store.list_meetings()[0]["ended_at"] is None

    window.close()
    assert session.state in ("stopping", "stopped")
    qtbot.waitUntil(lambda: session.state == "stopped", timeout=5000)
    assert audio.stop_calls >= 1
    assert store.list_meetings()[0]["ended_at"] is not None


def test_a_session_that_cannot_stop_does_not_block_the_close(make_notch, monkeypatch, caplog):
    session = FakeSession()

    def boom(wait=True):
        raise RuntimeError("device busy")

    monkeypatch.setattr(session, "stop", boom)
    window = make_notch(session=session)
    with caplog.at_level(logging.ERROR, logger="ui.notch"):
        assert window.close()
    assert not window.isVisible()
    assert "closing the window" in caplog.text


def test_closing_the_preview_window_needs_no_session(notch):
    assert notch.close()
    assert not notch.isVisible()


def test_a_clean_up_that_raises_still_ends_capture_and_quits(make_notch, monkeypatch, qtbot):
    class BrokenHotkeys(FakeHotkeys):
        def unregister_all(self):
            raise OSError("hook already gone")

    quits = []
    monkeypatch.setattr(QApplication, "quit", staticmethod(lambda: quits.append(True)))
    session = FakeSession()
    window = make_notch(session=session, hotkeys=BrokenHotkeys())
    with qtbot.capture_exceptions() as raised:
        window.close()
    assert [error[0] for error in raised] == [OSError]  # not swallowed: it still reaches the hook
    assert session.calls == ["stop"] and quits == [True]


@pytest.mark.parametrize("before", ["muted", "error"])
def test_closing_ends_a_meeting_that_is_muted_or_failed(make_notch, store, qtbot, before):
    mic = FlakyMic()
    session = Session(store, mic, ScriptedTranscriber([]))
    window = make_notch(store=store, session=session)
    assert window.start_listening()
    session.set_muted(True)
    if before == "error":  # an un-mute whose device will not start
        mic.fail_start = True
        session.set_muted(False)
    assert session.state == before

    window.close()
    qtbot.waitUntil(lambda: session.state == "stopped", timeout=5000)
    assert not mic.open and store.list_meetings()[0]["ended_at"] is not None
