"""Audio that is lost is counted by the source and written to the log by the session (finding A2)."""

import logging
import sys

import pytest

from core.audio import MAX_QUEUED_CHUNKS, AudioChunk, SoundDeviceAudioSource
from core.session import Session
from tests.fakes import FakeCallbackFlags, RecordingAudio, ScriptedTranscriber, fake_sounddevice_module

SECOND = 16000 * 2  # the bytes in one chunk
OVERFLOW = FakeCallbackFlags(input_overflow=True)
SPOKEN = "the client asked for a lower price"


def second(number):
    """A chunk that can be told from the others."""
    return bytes([number]) * SECOND


class Raises:
    """A status that cannot even be looked at."""

    def __init__(self, on):
        self.on = on

    def __bool__(self):
        if self.on == "bool":
            raise RuntimeError("no truth value")
        return True

    @property
    def input_overflow(self):
        raise RuntimeError("no such flag")


@pytest.fixture
def stream(monkeypatch):
    """A started source with one-second chunks on a fake device. `stream.source` is the source."""
    sounddevice = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "sounddevice", sounddevice)
    source = SoundDeviceAudioSource(chunk_seconds=1.0, clock=lambda: 100.0)
    source.start()
    (stream,) = sounddevice.streams
    stream.source, stream.module = source, sounddevice
    return stream


def warnings(caplog):
    return [record for record in caplog.records if record.levelno >= logging.WARNING]


# --- the source counts --------------------------------------------------------------------

def test_an_overflow_is_counted_and_handed_to_the_reader_once(stream):
    stream.feed(second(1), OVERFLOW)
    stream.feed(second(2), OVERFLOW)
    assert stream.source.take_dropped() == (2, 0)
    assert stream.source.take_dropped() == (0, 0)
    stream.feed(second(3), OVERFLOW)
    assert stream.source.take_dropped() == (1, 0)


@pytest.mark.parametrize("status", [None, FakeCallbackFlags(), FakeCallbackFlags(input_underflow=True)],
                         ids=["None", "no flag", "another flag"])
def test_a_callback_without_the_overflow_flag_counts_nothing(stream, status):
    stream.feed(second(1), status)
    assert stream.source.take_dropped() == (0, 0)


@pytest.mark.parametrize("status", [7, "overflow", object(), Raises("bool"), Raises("flag")],
                         ids=["a number", "text", "an object", "no truth value", "a flag that raises"])
def test_an_odd_status_neither_raises_in_the_callback_nor_counts(stream, status):
    stream.feed(second(1), status)
    assert stream.source.take_dropped() == (0, 0)
    assert stream.source.read_chunk().data == second(1)  # and the audio it came with is kept


def test_a_chunk_thrown_away_by_a_full_queue_is_counted_and_the_newest_are_kept(stream):
    for number in range(1, MAX_QUEUED_CHUNKS + 3):
        stream.feed(second(number))
    assert stream.source.take_dropped() == (0, 2)
    assert stream.source.take_dropped() == (0, 0)
    kept = [stream.source.read_chunk().data[0] for _ in range(MAX_QUEUED_CHUNKS)]
    assert kept == list(range(3, MAX_QUEUED_CHUNKS + 3))


def test_the_counts_start_again_with_each_stream(stream):
    """What nobody asked about before stop() belongs to audio that stop() throws away."""
    lose_one_gap_and_two_chunks(stream)
    assert stream.source.take_dropped() == (1, 2)
    lose_one_gap_and_two_chunks(stream)
    stream.source.stop()
    stream.source.start()
    assert stream.source.take_dropped() == (0, 0)
    stream.module.streams[-1].feed(second(1), OVERFLOW)
    assert stream.source.take_dropped() == (1, 0)


def lose_one_gap_and_two_chunks(stream):
    """Leaves a full queue behind."""
    stream.feed(second(1), OVERFLOW)
    for number in range(2, MAX_QUEUED_CHUNKS + 3):
        stream.feed(second(number))


# --- the session writes it down -----------------------------------------------------------

@pytest.fixture
def meeting(stream, fake_store):
    session = Session(fake_store, stream.source, ScriptedTranscriber([SPOKEN] * 3))
    session.start(threaded=False)
    yield session
    session.stop()


def test_one_warning_carries_both_numbers_and_no_audio_or_words(stream, meeting, caplog):
    caplog.set_level(logging.DEBUG)
    lose_one_gap_and_two_chunks(stream)
    assert caplog.records == []  # nothing is written from the callback
    assert meeting.step() is True
    (record,) = warnings(caplog)
    assert record.name == "core.session" and record.args == (1, 2)
    assert "1 gap" in record.getMessage() and "2 chunk" in record.getMessage()
    assert "too busy" in record.getMessage() and "transcription was behind" in record.getMessage()
    assert meeting.transcriber.calls and SPOKEN not in caplog.text and "\\x" not in caplog.text

    assert meeting.step() is True
    assert len(warnings(caplog)) == 1  # the same drops are not written twice


def test_chunks_thrown_away_are_logged_without_any_overflow(stream, meeting, caplog):
    for number in range(1, MAX_QUEUED_CHUNKS + 3):
        stream.feed(second(number))
    assert meeting.step() is True
    assert [record.args for record in warnings(caplog)] == [(0, 2)]


def test_nothing_is_logged_when_nothing_was_dropped(stream, meeting, caplog):
    stream.feed(second(1))
    assert meeting.step() is True
    assert meeting.step() is False
    assert warnings(caplog) == []


def test_a_read_that_brings_no_chunk_logs_nothing_yet(stream, meeting, caplog):
    """At most one line for each chunk or error, however often the worker looks."""
    stream.feed(second(1)[:SECOND // 2], OVERFLOW)
    assert meeting.step() is False
    assert warnings(caplog) == []
    stream.feed(second(1)[SECOND // 2:])
    assert meeting.step() is True
    assert [record.args for record in warnings(caplog)] == [(1, 0)]


def test_a_read_that_fails_still_logs_what_was_dropped(stream, meeting, caplog):
    stream.feed(second(1)[:SECOND // 2], OVERFLOW)
    stream.finish()
    assert meeting.step() is True
    assert [record.args for record in warnings(caplog)] == [(1, 0)]


def test_a_source_that_counts_nothing_works_as_before(fake_store, caplog):
    audio = RecordingAudio([AudioChunk(second(1)), RuntimeError("device lost")])
    session = Session(fake_store, audio, ScriptedTranscriber([SPOKEN]))
    session.start(threaded=False)
    assert session.step() is True and session.step() is True
    assert fake_store.transcripts[0]["text"] == SPOKEN
    assert warnings(caplog) == []
    session.stop()
