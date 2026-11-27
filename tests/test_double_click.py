"""A double-click on a capture control counts as one click: it never turns the microphone back on."""

import threading

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QPushButton

from core.session import Session
from tests.fakes import RecordingAudio, ScriptedTranscriber

LEFT = Qt.MouseButton.LeftButton


def button(window, name):
    widget = window.findChild(QPushButton, name)
    assert widget is not None, name
    return widget


def click(widget):
    QTest.mousePress(widget, LEFT)
    QTest.mouseRelease(widget, LEFT)


def second_click(widget):
    """The second half of a double-click, as a window system delivers it."""
    QTest.mouseDClick(widget, LEFT)  # sends only the MouseButtonDblClick event
    QTest.mouseRelease(widget, LEFT)


class Clock:
    def __init__(self):
        self.now = 100.0

    def __call__(self):
        return self.now


@pytest.fixture
def clock(wired_notch):
    """One hand-moved clock for both capture controls of `wired_notch`."""
    clock = Clock()
    for name in ("MuteBtn", "StartListeningBtn"):
        button(wired_notch, name).click_guard.clock = clock
    return clock


def test_a_double_click_on_mute_leaves_the_session_muted(wired_notch, fake_session):
    mute = button(wired_notch, "MuteBtn")
    click(mute)
    second_click(mute)
    assert fake_session.mute_calls == [True]
    assert fake_session.muted and mute.isChecked() and mute.text() == "Resume listening"


def test_a_double_click_on_stop_does_not_start_a_new_meeting(wired_notch, fake_session):
    listen = button(wired_notch, "StartListeningBtn")
    click(listen)
    second_click(listen)
    assert fake_session.calls == ["stop"]
    assert listen.text() == "Start Listening"


def test_a_double_click_on_start_starts_one_meeting_and_keeps_it(wired_notch, fake_session):
    fake_session.state = "idle"
    fake_session.emit("state", "idle")
    listen = button(wired_notch, "StartListeningBtn")
    click(listen)
    second_click(listen)
    assert fake_session.calls == ["start"]
    assert listen.text() == "Stop Listening"


@pytest.mark.parametrize("name", ["MuteBtn", "StartListeningBtn"])
def test_a_third_fast_click_is_dropped_too(wired_notch, fake_session, clock, name):
    """Qt reports the third click of a burst as an ordinary press, so the guard also keeps time."""
    control = button(wired_notch, name)
    click(control)
    second_click(control)
    clock.now += 0.2
    click(control)
    assert fake_session.mute_calls + fake_session.calls in ([True], ["stop"])


@pytest.mark.parametrize("name", ["MuteBtn", "StartListeningBtn"])
def test_a_click_after_the_double_click_interval_works(wired_notch, fake_session, clock, name):
    control = button(wired_notch, name)
    click(control)
    clock.now += QApplication.doubleClickInterval() / 1000 + 0.001
    click(control)
    assert fake_session.mute_calls + fake_session.calls in ([True, False], ["stop", "start"])


def test_a_dropped_click_does_not_restart_the_interval(wired_notch, fake_session, clock):
    """Otherwise a hand resting on a bouncing button could never click it again."""
    mute = button(wired_notch, "MuteBtn")
    click(mute)
    clock.now += 0.3
    click(mute)  # dropped
    clock.now += 0.3
    click(mute)  # 0.6 s after the accepted click
    assert fake_session.mute_calls == [True, False]


def test_a_double_click_on_mute_closes_the_real_microphone(make_notch, store):
    audio = RecordingAudio([])
    session = Session(store, audio, ScriptedTranscriber([]))
    session.start(threaded=False)
    window = make_notch(store=store, session=session)
    mute = button(window, "MuteBtn")
    click(mute)
    second_click(mute)
    assert session.muted and session.state == "muted"
    assert audio.start_calls == 1 and audio.stop_calls == 1
    session.stop()


def test_a_double_click_on_stop_leaves_the_real_microphone_closed(make_notch, store, qtbot):
    audio = RecordingAudio([])
    session = Session(store, audio, ScriptedTranscriber([]))
    stopped = threading.Event()
    session.subscribe("state", lambda state: state == "stopped" and stopped.set())
    window = make_notch(store=store, session=session)
    listen = button(window, "StartListeningBtn")
    listen.click_guard.clock = clock = Clock()
    click(listen)
    assert session.state == "listening"
    clock.now += 1
    click(listen)
    assert stopped.wait(10)
    qtbot.waitUntil(listen.isEnabled)  # "Stopping…" is over: the button reads Start Listening again
    second_click(listen)
    assert session.state == "stopped" and audio.start_calls == 1
    assert len(store.list_meetings()) == 1


def test_a_double_click_on_the_screen_share_toggle_leaves_the_notch_hidden(notch, capture):
    capture.result = True  # the OS call succeeds, as on Windows
    toggle = button(notch, "ScreenShareToggle")
    click(toggle)
    second_click(toggle)
    assert toggle.isChecked()
    assert [call[-1] for call in capture.calls] == [True]


@pytest.mark.parametrize("name", ["SaveDealBtn", "CommitDealBtn"])
def test_a_double_click_on_a_save_button_stores_one_deal(make_notch, store, name):
    window = make_notch(store=store)
    save = button(window, name)
    click(save)
    second_click(save)
    assert len(store.list_deals()) == 1
    assert store.pipeline_summary()["count"] == 1
