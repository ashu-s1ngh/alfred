"""The 2026-11-27 audit against the Python, Qt and SQLite docs: each test fails before its fix."""

import signal
import sys
import threading
import time

import pytest
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

import ui.notch
from core.store import Store


@pytest.fixture
def run_app(qapp, capture):
    """`ui.notch.run_app` with a safety net, so a regression fails the test instead of hanging it."""
    font, safety = qapp.font(), QTimer()
    safety.setSingleShot(True)
    safety.timeout.connect(qapp.quit)
    safety.start(5000)
    yield ui.notch.run_app
    safety.stop()
    qapp.setFont(font)


def test_window_survives_having_no_screen(make_notch, monkeypatch):
    monkeypatch.setattr(QApplication, "primaryScreen", staticmethod(lambda: None))
    window = make_notch()
    window.toggle_expand()
    assert window.current_state == "expanded"
    window.collapse()
    assert window.current_state == "collapsed"


def test_ctrl_c_quits_while_no_python_code_is_running(run_app):
    ctrl_c = threading.Timer(0.1, signal.raise_signal, [signal.SIGINT])  # not from a Qt slot
    started = time.monotonic()
    # Started by the event loop: run_app() installs its handler before the loop runs, and a signal
    # that comes before the handler is Python's own KeyboardInterrupt, which ends the whole run.
    QTimer.singleShot(0, ctrl_c.start)
    try:
        assert run_app() == 0
    finally:
        ctrl_c.cancel()  # a start still posted (run_app() failed before its loop) then sends no signal
        if ctrl_c.ident is not None:  # only a timer that was started can be joined
            ctrl_c.join()
    assert time.monotonic() - started < 2.5  # the safety net fires at 5 seconds


def test_an_error_in_a_slot_is_logged_and_the_app_keeps_running(run_app, qapp, caplog):
    hook = sys.excepthook

    def failing_slot():
        raise RuntimeError("slot failed")

    def once(after_ms, slot):
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(slot)
        timer.start(after_ms)
        return timer

    # Timers the test keeps and stops, so that nothing it posted outlives it: after a run_app() that
    # failed before its loop, the quit would end the app's run in a test that follows.
    fails, quits = once(0, failing_slot), once(100, qapp.quit)
    try:
        assert run_app() == 0
    finally:
        fails.stop()
        quits.stop()
    assert sys.excepthook is hook
    assert "Unhandled error" in caplog.text and "slot failed" in caplog.text


def test_unhandled_error_toast_names_the_type_but_not_the_message(notch):
    notch.report_unhandled(RuntimeError, RuntimeError("secret detail"), None)
    toast = notch.view_expanded.toast.text()
    assert "RuntimeError" in toast and "secret detail" not in toast


def test_writes_wait_for_the_single_writer_lock_and_reads_do_not(tmp_path):
    with Store(tmp_path / "alfred.db") as store:
        writer = threading.Thread(target=store.start_meeting, args=("Second writer",))
        with store._write_lock:
            writer.start()
            writer.join(0.3)
            assert writer.is_alive() and store.list_meetings() == []
        writer.join(5)
        assert not writer.is_alive()
        assert [meeting["title"] for meeting in store.list_meetings()] == ["Second writer"]
