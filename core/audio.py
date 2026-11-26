"""Audio capture behind a small interface. `sounddevice` is optional and imported lazily."""

import queue
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any, Protocol

MAX_QUEUED_CHUNKS = 8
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
                 device: int | str | None = None, source: str = "mic"):
        self.chunk_seconds = chunk_seconds
        self.sample_rate = sample_rate
        self.device = device
        self.source = source
        self._chunk_bytes = max(1, int(chunk_seconds * sample_rate)) * _BYTES_PER_SAMPLE
        self._buffer = bytearray()
        self._chunks: queue.Queue[bytes] = queue.Queue(maxsize=MAX_QUEUED_CHUNKS)
        self._stream: Any = None

    def start(self) -> None:
        if self._stream is not None:
            return
        try:
            import sounddevice
        except (ImportError, OSError) as exc:
            raise AudioUnavailable(
                "audio capture needs the optional 'sounddevice' package") from exc
        self._discard()
        stream = None
        try:
            stream = sounddevice.RawInputStream(
                samplerate=self.sample_rate, channels=1, dtype="int16", device=self.device,
                callback=self._on_audio)
            stream.start()
        except Exception as exc:
            if stream is not None:
                stream.close()
            raise AudioUnavailable(f"audio device could not be opened: {exc}") from exc
        self._stream = stream

    def read_chunk(self) -> AudioChunk | None:
        try:
            data = self._chunks.get_nowait()
        except queue.Empty:
            return None
        return AudioChunk(data, self.sample_rate, self.source)

    def stop(self) -> None:
        stream, self._stream = self._stream, None
        if stream is None:
            return
        try:
            stream.stop()
        finally:
            stream.close()
            self._discard()

    def _on_audio(self, indata: Any, frames: int, time_info: Any, status: Any) -> None:
        # Runs on the audio backend's thread.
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
                except queue.Empty:
                    pass

    def _discard(self) -> None:
        self._buffer.clear()
        while not self._chunks.empty():
            try:
                self._chunks.get_nowait()
            except queue.Empty:
                break
