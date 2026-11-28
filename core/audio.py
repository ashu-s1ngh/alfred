"""Audio capture behind a small interface. `sounddevice` is optional and imported lazily."""

import contextlib
import queue
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Any, Protocol

MAX_QUEUED_CHUNKS = 8
# Callbacks come many times a second: 3 s is far past any late buffer, and under one 5 s chunk.
QUIET_LIMIT_SECONDS = 3.0
_BYTES_PER_SAMPLE = 2  # mono 16-bit PCM


@dataclass(frozen=True)
class AudioChunk:
    data: bytes
    sample_rate: int = 16000
    source: str = "mic"  # "mic" | "system"


class AudioUnavailable(RuntimeError):
    """No capture backend or device is available."""


class AudioSource(Protocol):
    def start(self) -> None: ...

    def read_chunk(self) -> AudioChunk | None:
        """Next chunk, or None when nothing is available right now."""

    def stop(self) -> None: ...


class FakeAudioSource:
    """Yields the given chunks in order, then None."""

    def __init__(self, chunks: Iterable[AudioChunk]):
        self._chunks = iter(list(chunks))
        self.started = False
        self.stopped = False

    def start(self) -> None:
        self.started = True

    def read_chunk(self) -> AudioChunk | None:
        return next(self._chunks, None)

    def stop(self) -> None:
        self.stopped = True


class SoundDeviceAudioSource:
    """Mono 16-bit capture from one input device, cut into fixed-length chunks.

    Pass a loopback device and source="system" to capture the other side of the call.
    """

    def __init__(self, chunk_seconds: float = 5.0, sample_rate: int = 16000,
                 device: int | str | None = None, source: str = "mic",
                 clock: Callable[[], float] = time.monotonic):
        self.chunk_seconds = chunk_seconds
        self.sample_rate = sample_rate
        self.device = device
        self.source = source
        self._chunk_bytes = max(1, int(chunk_seconds * sample_rate)) * _BYTES_PER_SAMPLE
        self._buffer = bytearray()
        self._chunks: queue.Queue[bytes] = queue.Queue(maxsize=MAX_QUEUED_CHUNKS)
        self._silence = bytes(self._chunk_bytes)  # kept, so finding a silent chunk is one comparison
        self._stream: Any = None
        self._clock = clock
        # No lock: once a stream is running only the audio thread writes the first, and only the
        # thread that calls read_chunk() writes the second.
        self._heard_at = 0.0  # when the stream started, then when its last callback arrived
        self._reported = False  # an error was raised and no chunk has been handed over since
        self._heard_audio = False  # a chunk has been handed over since the stream started
        self._finished: list[bool] = []  # the stream's own, filled when it says it has finished
        # Lost audio. No lock here either: the audio thread only adds to the first two, and the
        # reader notes how far it has read them, so an addition during a read is in the next one.
        self._overflows = 0  # callbacks told that the backend discarded input before them
        self._dropped_chunks = 0  # chunks thrown away because the queue was full
        self._dropped_seen = (0, 0)

    def start(self) -> None:
        if self._stream is not None:
            return
        try:
            import sounddevice
        except (ImportError, OSError) as exc:
            raise AudioUnavailable(
                "audio capture needs the optional 'sounddevice' package") from exc
        self._discard()
        # Here, while no stream runs. What nobody asked about belongs to audio just discarded.
        self._overflows = self._dropped_chunks = 0
        self._dropped_seen = (0, 0)
        stream = None
        # A list for each stream: stop() makes a stream say it has finished too, perhaps late,
        # and that must not mark the next one. Runs on the audio backend's thread, like _on_audio.
        finished: list[bool] = []
        try:
            stream = sounddevice.RawInputStream(
                samplerate=self.sample_rate, channels=1, dtype="int16", device=self.device,
                callback=self._on_audio, finished_callback=lambda *_: finished.append(True))
            stream.start()
        except Exception as exc:
            if stream is not None:
                stream.close()
            raise AudioUnavailable(f"audio device could not be opened: {exc}") from exc
        self._heard_at, self._reported, self._heard_audio = self._clock(), False, False
        self._finished = finished
        self._stream = stream

    def read_chunk(self) -> AudioChunk | None:
        """A chunk in which every sample is zero is dropped, never returned.

        Raises AudioUnavailable once for each spell without audio: the open device delivers
        nothing, or it has delivered only such silent chunks ever since the stream started, or
        the stream has finished without stop(), which no audio can follow until the next start().
        Audio already captured is handed over first, and only a chunk handed over ends the
        spell, so a chunk returned after the report means that audio has really arrived again.
        """
        for _ in range(MAX_QUEUED_CHUNKS):  # all the silence that can be waiting, and no more
            try:
                data = self._chunks.get_nowait()
            except queue.Empty:
                break
            if data != self._silence:
                self._reported, self._heard_audio = False, True
                return AudioChunk(data, self.sample_rate, self.source)
            # Not after the first audio: the owner mostly listens, and a noise-gated microphone
            # gives exact zeros in every pause. A microphone that is not permitted never gives more.
            if not self._heard_audio:
                self._raise_once(
                    "The microphone is giving only silence. Check that ALFRED is allowed to use the "
                    "microphone and that it is not muted by a switch.")
        if self._stream is None:
            return None
        if self._finished:
            self._raise_once("The microphone has stopped. Stop listening, then start listening again.")
        elif self._clock() - self._heard_at > QUIET_LIMIT_SECONDS:
            self._raise_once(
                "No audio is arriving from the microphone. Check that it is connected and switched on.")
        return None

    def _raise_once(self, message: str) -> None:
        if not self._reported:
            self._reported = True
            raise AudioUnavailable(message)

    def stop(self) -> None:
        stream, self._stream = self._stream, None
        if stream is None:
            return
        try:
            stream.stop()
        finally:
            stream.close()
            self._discard()

    def take_dropped(self) -> tuple[int, int]:
        """What was lost since the last call: (input overflows, chunks the full queue threw away)."""
        dropped = self._overflows, self._dropped_chunks
        seen, self._dropped_seen = self._dropped_seen, dropped
        return dropped[0] - seen[0], dropped[1] - seen[1]

    def _on_audio(self, indata: Any, frames: int, time_info: Any, status: Any) -> None:
        # Runs on the audio backend's thread: nothing here may raise, log or wait.
        self._heard_at = self._clock()
        with contextlib.suppress(Exception):  # whatever the backend passes as the status
            if status and status.input_overflow:
                self._overflows += 1
        self._buffer += bytes(indata)
        while len(self._buffer) >= self._chunk_bytes:
            chunk = bytes(self._buffer[:self._chunk_bytes])
            del self._buffer[:self._chunk_bytes]
            self._enqueue(chunk)

    def _enqueue(self, chunk: bytes) -> None:
        while True:
            try:
                return self._chunks.put_nowait(chunk)
            except queue.Full:
                try:
                    self._chunks.get_nowait()  # drop the oldest audio, keep the newest
                    self._dropped_chunks += 1
                except queue.Empty:
                    pass

    def _discard(self) -> None:
        self._buffer.clear()
        while not self._chunks.empty():
            try:
                self._chunks.get_nowait()
            except queue.Empty:
                break
