"""Speech-to-text behind a small interface. `groq` is optional and imported lazily."""

import io
import wave
from collections.abc import Iterable
from typing import Any, Protocol

from core.audio import AudioChunk

REQUEST_TIMEOUT_SECONDS = 30.0


class Transcriber(Protocol):
    def transcribe(self, chunk: AudioChunk) -> str:
        """Text heard in the chunk, or "" for silence."""


class FakeTranscriber:
    """Returns the given lines in order, then "". An exception in the list is raised."""

    def __init__(self, lines: Iterable[str | Exception]):
        self._lines = iter(list(lines))
        self.calls: list[AudioChunk] = []

    def transcribe(self, chunk: AudioChunk) -> str:
        self.calls.append(chunk)
        line = next(self._lines, "")
        if isinstance(line, Exception):
            raise line
        return line


def pcm_to_wav(chunk: AudioChunk) -> bytes:
    """Wrap mono 16-bit PCM in a WAV container."""
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(chunk.sample_rate)
        wav.writeframes(chunk.data)
    return buffer.getvalue()


class GroqTranscriber:
    def __init__(self, api_key: str | None, model: str, client: Any = None):
        self.model = model
        self._api_key = api_key
        self._client = client

    def transcribe(self, chunk: AudioChunk) -> str:
        if not chunk.data:
            return ""
        client = self._get_client()
        try:
            result = client.audio.transcriptions.create(
                file=("chunk.wav", pcm_to_wav(chunk)), model=self.model)
        except Exception as exc:
            raise _without_secret(exc, self._api_key) from None
        text = result if isinstance(result, str) else getattr(result, "text", "")
        return (text or "").strip()

    def _get_client(self) -> Any:
        if self._client is None:
            try:
                from groq import Groq
            except ImportError as exc:
                raise RuntimeError("transcription needs the optional 'groq' package") from exc
            self._client = Groq(api_key=self._api_key, timeout=REQUEST_TIMEOUT_SECONDS,
                                max_retries=1)
        return self._client


def _without_secret(exc: Exception, secret: str | None) -> Exception:
    """The same exception, unless its message contains the secret."""
    if secret and secret in str(exc):
        return RuntimeError(str(exc).replace(secret, "[redacted]"))
    return exc
