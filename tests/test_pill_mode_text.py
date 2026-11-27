"""The collapsed pill's mode text follows the session state."""

import pytest
from PyQt6.QtWidgets import QLabel, QPushButton

MODES = [
    ("listening", "Listening"),
    ("muted", "Muted"),
    ("stopping", "Stopping"),
    ("error", "Error"),
    ("stopped", "Live Copilot"),
    ("idle", "Live Copilot"),
    ("something-new", "Live Copilot"),
]


def pill_sub(window):
    label = window.findChild(QLabel, "PillSub")
    assert label is window.view_collapsed.sub_label
    return label


@pytest.mark.parametrize("state, text", MODES)
def test_pill_mode_text_follows_each_state(wired_notch, fake_session, qtbot, state, text):
    label = pill_sub(wired_notch)
    other = "muted" if state == "listening" else "listening"
    fake_session.emit("state", other)
    qtbot.waitUntil(lambda: label.text() == dict(MODES)[other], timeout=2000)
    fake_session.emit("state", state)
    qtbot.waitUntil(lambda: label.text() == text, timeout=2000)


def test_pill_mode_text_resets_after_a_meeting(wired_notch, fake_session, qtbot):
    label = pill_sub(wired_notch)
    assert label.text() == "Listening"  # the fake session starts out listening
    for state, text in (("muted", "Muted"), ("stopping", "Stopping"), ("stopped", "Live Copilot")):
        fake_session.emit("state", state)
        qtbot.waitUntil(lambda: label.text() == text, timeout=2000)


def test_pill_mode_text_without_a_session_is_demo(notch):
    assert pill_sub(notch).text() == "Demo"


def test_pill_mode_text_follows_mute_without_a_session(notch):
    mute = notch.findChild(QPushButton, "MuteBtn")
    mute.click()
    assert pill_sub(notch).text() == "Muted"
    mute.click()
    assert pill_sub(notch).text() == "Demo"
