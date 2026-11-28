"""A microphone that delivers nothing, only digital silence from the start, or whose stream has
finished, is reported once (F12)."""

import sys
import threading

import pytest

import core.audio as audio_module
import core.session as session_module
from core.audio import AudioChunk, AudioUnavailable, SoundDeviceAudioSource
from core.session import Session
from tests.fakes import ScriptedTranscriber, fake_sounddevice_module

BLOCKS_PER_SECOND = 8  # an eighth of a second is exact in binary, so the clock sums without error
AUDIO = b"\x01\x00" * (16000 // BLOCKS_PER_SECOND)
SILENCE = bytes(len(AUDIO))  # what a device that is muted or not permitted may deliver: exact zeros
SECOND = len(AUDIO) * BLOCKS_PER_SECOND  # the bytes in one chunk


class Clock:
    def __init__(self, now=100.0):
        self.now = now
        self.reads = 0

    def __call__(self):
        self.reads += 1
        return self.now


class Mic:
    """A source with one-second chunks on a fake device, the clock both share, and the plug."""

    def __init__(self, sounddevice):
        self.sounddevice = sounddevice
        self.clock = Clock()
        self.source = SoundDeviceAudioSource(chunk_seconds=1.0, clock=self.clock)
        self.block = AUDIO

    @property
    def stream(self):
        return self.sounddevice.streams[-1]

    def run(self, seconds):
        """Let time pass a block at a time. The device delivers each block unless it is quiet."""
        for _ in range(round(seconds * BLOCKS_PER_SECOND)):
            self.clock.now += 1 / BLOCKS_PER_SECOND
            self.stream.feed(self.block)

    def unplug(self, seconds):
        self.stream.quiet = True
        self.run(seconds)

    def plug_in(self, seconds):
        self.stream.quiet, self.block = False, AUDIO
        self.run(seconds)

    def silence(self, seconds):
        """The callbacks keep coming and every sample is zero."""
        self.stream.quiet, self.block = False, SILENCE
        self.run(seconds)


@pytest.fixture
def mic(monkeypatch):
    sounddevice = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "sounddevice", sounddevice)
    return Mic(sounddevice)


@pytest.fixture
def limit():
    return audio_module.QUIET_LIMIT_SECONDS


def past(limit):
    return limit + 1 / BLOCKS_PER_SECOND


# --- no callbacks -------------------------------------------------------------------------

@pytest.mark.parametrize("heard_first", [0.5, 0], ids=["after some audio", "none since it opened"])
def test_a_microphone_quiet_past_the_limit_is_reported(mic, limit, heard_first):
    mic.source.start()
    mic.run(heard_first)
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable) as raised:
        mic.source.read_chunk()
    message = str(raised.value)
    assert "microphone" in message and "no audio" in message.lower()
    assert not any(character.isdigit() for character in message)


def test_quiet_up_to_the_limit_is_not_reported(mic, limit):
    mic.source.start()
    mic.run(0.5)
    mic.clock.now += limit
    assert mic.source.read_chunk() is None


def test_a_quiet_spell_is_reported_once(mic, limit):
    mic.source.start()
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.unplug(60)
    assert mic.source.read_chunk() is None


def test_audio_already_captured_is_handed_over_before_the_report(mic, limit):
    mic.source.start()
    mic.run(2)
    mic.unplug(past(limit))
    assert [mic.source.read_chunk().data for _ in range(2)] == [AUDIO * BLOCKS_PER_SECOND] * 2
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()


def test_audio_arriving_again_ends_the_spell_without_a_restart(mic, limit):
    mic.source.start()
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.plug_in(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    assert mic.source.read_chunk() is None
    assert len(mic.sounddevice.streams) == 1
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable):  # a second spell is a new report
        mic.source.read_chunk()


def test_a_second_spell_is_reported_even_when_nothing_was_read_in_between(mic, limit):
    """The worker can be inside one slow transcription call while audio comes back and goes again."""
    mic.source.start()
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.plug_in(1)
    mic.unplug(past(limit))
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()


@pytest.mark.parametrize("reported", [True, False])
def test_stop_then_start_begins_a_fresh_spell(mic, limit, reported):
    mic.source.start()
    mic.unplug(past(limit))
    if reported:
        with pytest.raises(AudioUnavailable):
            mic.source.read_chunk()
    mic.source.stop()
    mic.clock.now += 3600
    mic.source.start()
    assert mic.source.read_chunk() is None  # nothing left over from the last meeting
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()


def test_a_source_that_is_not_open_reports_nothing(mic):
    mic.clock.now += 3600
    assert mic.source.read_chunk() is None  # never started
    mic.source.start()
    mic.source.stop()
    mic.clock.now += 3600
    assert mic.source.read_chunk() is None  # stopped


def test_the_callback_only_notes_the_time(mic, limit):
    """It runs on the audio thread: the report is raised by read_chunk(), never from there."""
    mic.source.start()
    mic.unplug(past(limit))
    mic.stream.quiet = False
    reads = mic.clock.reads
    mic.stream.feed(AUDIO)  # would raise here if the callback did the check
    assert mic.clock.reads == reads + 1
    assert mic.source.read_chunk() is None


# --- callbacks that bring only zeros -------------------------------------------------------

def test_silence_from_the_start_is_reported_once_and_never_returned(mic):
    mic.source.start()
    mic.silence(1)
    with pytest.raises(AudioUnavailable) as raised:
        mic.source.read_chunk()
    message = str(raised.value)
    assert "microphone" in message and "only silence" in message and "allowed" in message
    assert not any(character.isdigit() for character in message)
    mic.silence(3)
    assert mic.source.read_chunk() is None  # the same spell: dropped, and not reported again
    mic.silence(0.5)
    mic.plug_in(0.5)
    assert mic.source.read_chunk().data == SILENCE * 4 + AUDIO * 4  # nothing dropped was left over


def test_silence_after_audio_is_dropped_without_a_report(mic):
    """The owner mostly listens, and a noise-gated microphone gives exact zeros in every pause."""
    mic.source.start()
    mic.run(1)
    mic.silence(3)
    assert mic.source.read_chunk().data == AUDIO * BLOCKS_PER_SECOND  # captured first, returned first
    assert mic.source.read_chunk() is None
    mic.silence(0.5)
    mic.plug_in(0.5)
    assert mic.source.read_chunk().data == SILENCE * 4 + AUDIO * 4  # nothing dropped was left over


def test_one_read_passes_every_silent_chunk_that_is_waiting(mic):
    mic.source.start()
    mic.silence(1)
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.silence(3)
    mic.plug_in(1)
    assert mic.source.read_chunk().data == AUDIO * BLOCKS_PER_SECOND


def test_one_read_drops_no_more_than_a_full_queue(mic):
    class NeverEmpty:
        gets = 0

        def get_nowait(self):
            self.gets += 1
            assert self.gets <= 3 * audio_module.MAX_QUEUED_CHUNKS, "the read does not end"
            return bytes(SECOND)

    mic.source.start()
    mic.source._chunks = waiting = NeverEmpty()
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    assert mic.source.read_chunk() is None
    assert waiting.gets == 1 + audio_module.MAX_QUEUED_CHUNKS


def test_a_chunk_with_one_sample_that_is_not_zero_is_audio(mic):
    mic.source.start()
    mic.stream.feed(bytes(SECOND - 1) + b"\x01")
    assert mic.source.read_chunk().data[-1] == 1


def test_silence_is_not_reported_again_once_audio_has_been_heard(mic):
    mic.source.start()
    mic.silence(1)
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.plug_in(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    mic.silence(2)
    assert mic.source.read_chunk() is None


def test_after_stop_and_start_nothing_has_been_heard_and_silence_is_reported_again(mic):
    mic.source.start()
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    mic.silence(1)
    assert mic.source.read_chunk() is None
    mic.source.stop()
    mic.source.start()
    mic.silence(1)
    with pytest.raises(AudioUnavailable, match="only silence"):
        mic.source.read_chunk()


# --- one fault, one report -----------------------------------------------------------------

def test_silence_that_stops_before_a_whole_chunk_is_still_reported_as_no_audio(mic, limit):
    mic.source.start()
    mic.silence(0.5)
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable, match="No audio is arriving"):
        mic.source.read_chunk()


def test_silence_in_mid_call_that_then_stops_arriving_is_reported_as_no_audio(mic, limit):
    mic.source.start()
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    mic.silence(2)
    assert mic.source.read_chunk() is None
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable, match="No audio is arriving"):
        mic.source.read_chunk()


def test_a_silent_microphone_that_then_delivers_nothing_is_not_reported_again(mic, limit):
    mic.source.start()
    mic.silence(1)
    with pytest.raises(AudioUnavailable, match="only silence"):
        mic.source.read_chunk()
    mic.unplug(past(limit))
    assert mic.source.read_chunk() is None
    mic.plug_in(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)


def test_a_microphone_that_comes_back_silent_is_not_reported_again(mic, limit):
    mic.source.start()
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable, match="No audio is arriving"):
        mic.source.read_chunk()
    mic.silence(2)
    assert mic.source.read_chunk() is None
    mic.plug_in(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)


# --- a stream that has finished --------------------------------------------------------------

def test_a_stream_that_finishes_by_itself_is_reported_at_once_and_only_once(mic):
    mic.source.start()
    mic.run(0.5)
    mic.stream.finish()
    with pytest.raises(AudioUnavailable) as raised:  # no time has passed: the limit is not waited for
        mic.source.read_chunk()
    message = str(raised.value)
    assert "microphone has stopped" in message and "start listening again" in message
    assert not any(character.isdigit() for character in message)
    mic.clock.now += 3600
    assert mic.source.read_chunk() is None  # and not once more as "no audio"


def test_audio_captured_before_the_stream_finished_is_handed_over_first(mic):
    mic.source.start()
    mic.run(2)
    mic.stream.finish()
    assert [mic.source.read_chunk().data for _ in range(2)] == [AUDIO * BLOCKS_PER_SECOND] * 2
    with pytest.raises(AudioUnavailable, match="has stopped"):
        mic.source.read_chunk()


def test_silence_and_part_of_a_chunk_left_by_a_finished_stream_are_never_returned(mic):
    mic.source.start()
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    mic.silence(1)
    mic.plug_in(0.5)
    mic.stream.finish()
    with pytest.raises(AudioUnavailable, match="has stopped"):
        mic.source.read_chunk()
    assert mic.source.read_chunk() is None


def test_the_finished_callback_only_leaves_a_mark(mic):
    """It runs on the audio thread: the report is raised by read_chunk(), never from there."""
    mic.source.start()
    assert callable(mic.stream.kwargs.get("finished_callback"))
    reads = mic.clock.reads
    mic.stream.finish()  # would raise here if the callback did the reporting
    assert mic.clock.reads == reads


@pytest.mark.parametrize("arguments", [(), (None,)], ids=["called with nothing", "called with an argument"])
def test_the_finished_mark_is_left_however_the_library_calls_it(mic, arguments):
    """Which of the two the real library does was not seen on a device; a mark missed would be silence."""
    mic.source.start()
    mic.stream.active = False
    mic.stream.kwargs["finished_callback"](*arguments)
    with pytest.raises(AudioUnavailable, match="has stopped"):
        mic.source.read_chunk()


def test_our_own_stop_is_not_a_finished_stream(mic, limit):
    mic.source.start()
    mic.run(0.5)
    stopped = mic.stream
    mic.source.stop()
    assert not stopped.active and stopped.closed
    assert mic.source.read_chunk() is None
    mic.source.start()
    assert mic.source.read_chunk() is None
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)


def test_a_late_call_from_the_stream_that_was_stopped_does_not_mark_the_next_one(mic):
    mic.source.start()
    stopped = mic.stream
    mic.source.stop()
    mic.source.start()
    stopped.announce_finished()
    assert mic.source.read_chunk() is None
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)


def test_stop_then_start_after_a_finished_stream_listens_again(mic):
    mic.source.start()
    mic.stream.finish()
    with pytest.raises(AudioUnavailable):
        mic.source.read_chunk()
    mic.source.stop()
    mic.source.start()
    mic.run(1)
    assert isinstance(mic.source.read_chunk(), AudioChunk)
    mic.stream.finish()
    with pytest.raises(AudioUnavailable, match="has stopped"):  # the new stream is watched too
        mic.source.read_chunk()


def test_a_stream_already_reported_that_then_finishes_is_not_reported_again(mic, limit):
    mic.source.start()
    mic.unplug(past(limit))
    with pytest.raises(AudioUnavailable, match="No audio is arriving"):
        mic.source.read_chunk()
    mic.stream.finish()
    assert mic.source.read_chunk() is None


def test_a_stream_silent_from_the_start_that_finishes_is_one_report(mic):
    mic.source.start()
    mic.silence(1)
    mic.stream.finish()
    with pytest.raises(AudioUnavailable, match="only silence"):
        mic.source.read_chunk()
    assert mic.source.read_chunk() is None


# --- through a session --------------------------------------------------------------------

class Events:
    def __init__(self, session):
        self.seen = []
        session.subscribe("error", lambda exc: self.seen.append(("error", type(exc))))
        session.subscribe("recovered", lambda: self.seen.append("recovered"))
        session.subscribe("state", self.seen.append)


@pytest.fixture
def meeting(mic, fake_store):
    session = Session(fake_store, mic.source, ScriptedTranscriber(), clock=mic.clock)
    session.start(threaded=False)
    session.events = Events(session)
    yield session
    session.stop()


def test_a_quiet_microphone_is_one_error_and_returning_audio_is_recovered(mic, meeting, limit):
    mic.run(1)
    assert meeting.step() is True
    assert meeting.events.seen == []

    mic.unplug(past(limit))
    assert meeting.step() is True
    assert meeting.events.seen == ["error", ("error", AudioUnavailable), "listening"]
    mic.unplug(60)
    assert meeting.step() is False
    assert len(meeting.events.seen) == 3  # still failing: no second error, and nothing recovered

    mic.plug_in(0.5)
    assert meeting.step() is False  # audio is back, but no call has worked yet
    assert len(meeting.events.seen) == 3
    mic.run(0.5)
    assert meeting.step() is True
    assert meeting.events.seen[3:] == ["recovered"]


def worker_waits(session, count):
    """Run the worker's loop until it has waited `count` times; the waits it asked for."""
    class Stop(threading.Event):
        waits = []

        def wait(self, timeout=None):
            self.waits.append(timeout)
            if len(self.waits) == count:
                self.set()
            return self.is_set()

    session._run(Stop())
    return Stop.waits


ONE_BACK_OFF_THEN_IDLE = [session_module.ERROR_WAIT_SECONDS] + [session_module.IDLE_WAIT_SECONDS] * 3


def test_the_worker_backs_off_once_and_then_keeps_looking_for_audio(mic, meeting, limit):
    mic.unplug(past(limit))
    assert worker_waits(meeting, 4) == ONE_BACK_OFF_THEN_IDLE
    assert meeting.events.seen.count(("error", AudioUnavailable)) == 1


def test_a_microphone_silent_from_the_start_is_one_error_and_nothing_is_transcribed(mic, meeting):
    mic.silence(3)
    assert meeting.step() is True
    assert meeting.events.seen == ["error", ("error", AudioUnavailable), "listening"]
    mic.silence(3)
    assert meeting.step() is False
    assert len(meeting.events.seen) == 3
    assert meeting.transcriber.calls == []

    mic.plug_in(1)
    assert meeting.step() is True
    assert meeting.events.seen[3:] == ["recovered"]
    assert [chunk.data for chunk in meeting.transcriber.calls] == [AUDIO * BLOCKS_PER_SECOND]


def test_silence_in_mid_call_is_no_error_and_is_not_sent_to_be_transcribed(mic, meeting):
    mic.run(1)
    assert meeting.step() is True
    mic.silence(3)
    assert meeting.step() is False
    mic.plug_in(1)
    assert meeting.step() is True
    assert meeting.events.seen == []
    assert [chunk.data for chunk in meeting.transcriber.calls] == [AUDIO * BLOCKS_PER_SECOND] * 2


def test_a_finished_stream_is_one_error_and_stop_then_start_is_a_working_meeting(mic, meeting):
    mic.run(1)
    assert meeting.step() is True
    mic.stream.finish()
    assert worker_waits(meeting, 4) == ONE_BACK_OFF_THEN_IDLE
    assert meeting.events.seen == ["error", ("error", AudioUnavailable), "listening"]

    meeting.stop()
    meeting.start(threaded=False)
    mic.run(1)
    assert meeting.step() is True
    assert meeting.events.seen[3:] == ["stopped", "listening"]  # our own stop is no error
    assert len(meeting.transcriber.calls) == 2
