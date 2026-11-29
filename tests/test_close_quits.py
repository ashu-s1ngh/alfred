"""Closing the window quits ALFRED: a `Tool` window does not end Qt's event loop by itself."""

import sqlite3
from contextlib import closing

import pytest
from PyQt6.QtCore import QEvent, QEventLoop, QTimer
from PyQt6.QtGui import QCloseEvent
from PyQt6.QtWidgets import QApplication

import ui.notch
from tests.fakes import FakeSession, run_python
from tests.test_review_fixes import CTRL_C_APP

# The Ctrl+C script with the signal swapped for a close request on the notch.
CLOSE_APP = CTRL_C_APP.replace("lambda: signal.raise_signal(signal.SIGINT)", "notch.close")
assert CLOSE_APP != CTRL_C_APP, "the Ctrl+C line was reworded: this would test Ctrl+C a second time"


@pytest.fixture
def order(monkeypatch):
    """Records `QApplication.quit()` instead of running it, in order with the session's calls."""
    calls = []
    monkeypatch.setattr(QApplication, "quit", staticmethod(lambda: calls.append("quit")))
    return calls


def test_closing_the_window_stops_the_session_then_quits(make_notch, order):
    session = FakeSession()
    session.calls = order
    make_notch(session=session).close()
    assert order == ["stop", "quit"]


def take_back_the_quit(app):
    """One turn of `QApplication.exec()`: the only thing that takes an answered quit request back."""
    QTimer.singleShot(0, lambda: app.exit(0))  # exit(), not quit(): the `order` fixture replaces quit()
    app.exec()


def quit_request(window, app):
    """The request, and Qt put back after it.

    Qt answers a quit request at once. With no event loop running, as in a test, that leaves it
    quitting: every event loop from then on returns at once without running, so the next test that
    waits on one times out and its teardown takes minutes.
    """
    try:
        app.sendEvent(app, QEvent(QEvent.Type.Quit))
    finally:
        take_back_the_quit(app)


# How a close arrives from outside the app, as far as the offscreen platform can show it: the
# window system sends a close event to the native window (Alt+F4, a taskbar Close), or a quit
# request to the application (the macOS Dock's Quit), which closes the windows first.
OS_REQUESTS = {
    "close event to the native window": lambda w, app: app.sendEvent(w.windowHandle(), QCloseEvent()),
    "native window closed": lambda w, app: w.windowHandle().close(),
    "quit request to the application": quit_request,
}


@pytest.mark.parametrize("request_name", OS_REQUESTS)
def test_a_close_from_the_window_system_stops_the_session_and_quits(make_notch, order, qapp, request_name):
    session = FakeSession()
    session.calls = order
    window = make_notch(session=session)
    OS_REQUESTS[request_name](window, qapp)
    assert order[:2] == ["stop", "quit"]
    assert not window.isVisible()


def an_event_loop_runs():
    loop, fired = QEventLoop(), []
    QTimer.singleShot(0, lambda: (fired.append(True), loop.quit()))
    return loop.exec() == 0 and fired == [True]  # -1 and []: Qt is quitting, and no loop runs any more


@pytest.mark.parametrize("request_name", OS_REQUESTS)
def test_an_event_loop_still_runs_after_a_close_from_the_window_system(make_notch, qapp, request_name):
    window = make_notch()
    try:
        OS_REQUESTS[request_name](window, qapp)
        assert an_event_loop_runs()
    finally:
        take_back_the_quit(qapp)  # a request that stops doing so fails here alone, not the tests after it


def test_the_quit_request_is_taken_back_also_when_sending_it_raises(make_notch, qapp, monkeypatch):
    window, send = make_notch(), QApplication.sendEvent

    def answered_and_then_raises(receiver, event):
        send(receiver, event)
        raise RuntimeError("after Qt has answered the request")

    try:
        with monkeypatch.context() as patch, pytest.raises(RuntimeError, match="after Qt has answered"):
            patch.setattr(QApplication, "sendEvent", staticmethod(answered_and_then_raises))
            OS_REQUESTS["quit request to the application"](window, qapp)
        assert not window.isVisible() and an_event_loop_runs()
    finally:
        take_back_the_quit(qapp)


def test_closing_the_preview_window_quits(notch, order):
    notch.close()
    assert order == ["quit"]


def test_run_app_returns_when_its_window_is_closed(qapp, capture):
    font, late = qapp.font(), []

    def close_the_notch():
        next(w for w in QApplication.topLevelWidgets() if isinstance(w, ui.notch.NotchWindow)
             and w.isVisible()).close()

    def once(after_ms, slot):
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(slot)
        timer.start(after_ms)
        return timer

    # Timers the test keeps and stops, so that nothing it posted outlives it: the net's quit would end
    # the app's run in whichever test is running one three seconds on.
    closes = once(0, close_the_notch)
    net = once(3000, lambda: (late.append(True), qapp.quit()))  # never hang the suite
    try:
        assert ui.notch.run_app() == 0
    finally:
        closes.stop()
        net.stop()
        qapp.setFont(font)
    assert late == []


def test_a_close_outside_the_event_loop_does_not_end_the_next_one(notch):
    notch.close()  # the real quit(), as when pytest-qt closes a window after a test
    loop, ran = QEventLoop(), []
    QTimer.singleShot(20, lambda: (ran.append(True), loop.quit()))
    assert loop.exec() == 0 and ran == [True]


def test_the_real_app_exits_and_ends_the_meeting_when_closed_while_listening(tmp_path):
    db = tmp_path / "appdata" / "alfred.db"
    code = f"ENV_FILE = {str(tmp_path / '.env')!r}\n" + CLOSE_APP
    result = run_python(code, tmp_path, timeout=20, ALFRED_DB_PATH=str(db))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "exit code 0" in result.stdout and "Traceback" not in result.stderr
    with closing(sqlite3.connect(db)) as conn:
        ended = conn.execute("SELECT ended_at FROM meetings").fetchall()
    assert len(ended) == 1 and ended[0][0] is not None
