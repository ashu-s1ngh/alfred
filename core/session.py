"""Meeting session: audio -> transcription -> advice -> store, with plain callbacks. No Qt."""

import importlib
import logging
import threading
import time
from collections import deque
from collections.abc import Callable
from typing import Any

from core.audio import AudioChunk, AudioSource, SoundDeviceAudioSource
from core.llm import (
    CONTEXT_EMPTY,
    CONTEXT_MISSING,
    CONTEXT_UNREADABLE,
    Advisor,
    ContextError,
    GroqAdvisor,
    build_system_prompt,
    context_problem,
)
from core.stt import GroqTranscriber, Transcriber

# "recovered" has no arguments: a call has worked again after one that failed. It is the only
# sign of that when nobody is speaking, since a call that hears no words sends nothing else.
EVENTS = ("transcript", "advice", "state", "error", "recovered")
IDLE_WAIT_SECONDS = 0.05
ERROR_WAIT_SECONDS = 1.0
JOIN_TIMEOUT_SECONDS = 5.0
FINISH_TIMEOUT_SECONDS = 2 * JOIN_TIMEOUT_SECONDS  # the worker join plus releasing the device
_SPEAKERS = {"system": "client", "mic": "you"}

log = logging.getLogger(__name__)


class Session:
    def __init__(self, store: Any, audio: AudioSource | None = None,
                 transcriber: Transcriber | None = None, advisor: Advisor | None = None,
                 title: str = "Live meeting", clock: Callable[[], float] = time.monotonic,
                 window: int = 12):
        self.store = store
        self.audio = audio
        self.transcriber = transcriber
        self.advisor = advisor
        self.title = title
        self.meeting_id: int | None = None
        self.state = "idle"
        self._clock = clock
        self._lines: deque[str] = deque(maxlen=max(1, window))
        self._subscribers: dict[str, list[Callable[..., Any]]] = {event: [] for event in EVENTS}
        self._lock = threading.Lock()
        # Held while a state change is delivered, so subscribers see changes in order.
        # Never taken while holding _lock, and never held across a thread join.
        self._state_lock = threading.RLock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._finisher: threading.Thread | None = None
        self._running = False
        self._muted = False
        self._audio_on = False  # the source was started and not stopped since: the mic is open
        self._failures = 0
        self._failing = False  # a call of this meeting failed and none has worked since
        self._unended: list[tuple[int, float]] = []  # meetings whose end could not be written
        self._unended_lock = threading.Lock()  # nothing else is taken while it is held
        self._started_at: float | None = None
        self._stopped_at: float | None = None

    @property
    def elapsed(self) -> float:
        started, stopped = self._started_at, self._stopped_at
        if started is None:
            return 0.0
        return max(0.0, (self._clock() if stopped is None else stopped) - started)

    @property
    def muted(self) -> bool:
        return self._muted

    def subscribe(self, event: str, callback: Callable[..., Any]) -> None:
        if event not in self._subscribers:
            raise ValueError(f"unknown event: {event!r}")
        self._subscribers[event].append(callback)

    def start(self, threaded: bool = True) -> int:
        """Begin a meeting. Calling it again while running returns the same meeting id.

        Raises RuntimeError while a `stop(wait=False)` is still finishing the last meeting.
        """
        with self._lock:
            if self._running:
                return self.meeting_id
            if self._finisher is not None:
                raise RuntimeError("the previous meeting is still stopping")
            self._end_unended()
            self.meeting_id = self.store.start_meeting(self.title)
            self._running = True
            self._stop = threading.Event()
            self._lines.clear()
            self._failing = False
            self._started_at, self._stopped_at = self._clock(), None
            thread = None
            if threaded and self.audio is not None:
                thread = self._thread = threading.Thread(
                    target=self._run, args=(self._stop,), name="alfred-session", daemon=True)
        if self._muted:
            self._set_state("muted")
        elif self._start_audio():
            self._set_state("listening")
        if thread is not None:
            thread.start()
        return self.meeting_id

    def step(self) -> bool:
        """Process one audio chunk. False if there was none, or the session is muted or not running."""
        if not self._capturing():
            return False
        run = self._stop  # replaced by every start(), so a late result can tell it is stale
        try:
            chunk = self.audio.read_chunk()
            if chunk is None:
                return False
            if self._process(chunk, run):
                self._recovered(run)
        except Exception as exc:
            self._report(exc, recover=True, run=run)
        self._log_dropped_audio()
        return True

    def set_muted(self, muted: bool) -> None:
        """Muting stops the audio source, so nothing said while muted is ever captured.

        Un-muting a running meeting takes effect only once the source has started. If it does
        not start, the session stays muted (state "error") and the call can be made again.
        """
        muted = bool(muted)
        with self._lock:
            if muted == self._muted:
                return
            running = self._running
            if muted or not running:
                self._muted = muted
        if not running:
            return
        if muted:
            self._stop_audio()
            self._set_state("muted")
        elif self._start_audio():
            with self._lock:
                self._muted = False
            self._set_state("listening")

    def stop(self, wait: bool = True) -> None:
        """End the meeting: release the microphone, let the worker finish, close the meeting.

        Nothing more is captured or stored from the moment this is called. With `wait=False`
        it returns at once and the rest runs on a helper thread; the state is "stopping" until
        that is done, then "stopped". With `wait=True` it also waits for a stop already under way.
        """
        with self._state_lock:  # keeps "stopping" ahead of the helper's "stopped"
            with self._lock:
                pending = self._finisher
                ending = self._running
                if ending:
                    self._running = False
                    self._stopped_at = self._clock()
                    worker, self._thread = self._thread, None
                    self._stop.set()
                    meeting_id = self.meeting_id
                    if not wait:
                        self._finisher = threading.Thread(
                            target=self._finish, args=(worker, meeting_id),
                            name="alfred-session-stop", daemon=True)
                        self._finisher.start()
            if ending and not wait:
                self._set_state("stopping")
                return
        if ending:
            self._finish(worker, meeting_id)
        elif wait:
            if pending is not None and pending is not threading.current_thread():
                pending.join(FINISH_TIMEOUT_SECONDS)
            # The last chance before the application quits, and after the join: an end that
            # the stop under way could not write is on the list only once that stop is done.
            self._end_unended()

    def _finish(self, worker: threading.Thread | None, meeting_id: int | None) -> None:
        try:
            self._stop_audio()
            if worker is not None and worker.is_alive() and worker is not threading.current_thread():
                worker.join(JOIN_TIMEOUT_SECONDS)
            ended_at = time.time()
            self._end_unended()
            try:
                self.store.end_meeting(meeting_id)
            except Exception as exc:
                with self._unended_lock:
                    self._unended.append((meeting_id, ended_at))
                self._emit("error", exc)
        finally:
            with self._state_lock:
                with self._lock:
                    self._finisher = None
                self._set_state("stopped")

    def _end_unended(self) -> None:
        """Write the ends that failed, each with the time its meeting really ended. A failure
        here is logged, not announced: it was announced when it first happened, and the
        meeting stays on the list for the next start, stop or quit."""
        with self._unended_lock:
            while self._unended:
                meeting_id, ended_at = self._unended[0]
                try:
                    self.store.end_meeting(meeting_id, ended_at)
                except Exception as exc:
                    log.warning("Meeting %s is still not ended (%s)", meeting_id, type(exc).__name__)
                    return
                self._unended.pop(0)

    def _run(self, stop: threading.Event) -> None:
        while not stop.is_set():
            failures = self._failures
            worked = self.step()
            if self._failures != failures:
                stop.wait(ERROR_WAIT_SECONDS)
            elif not worked:
                stop.wait(IDLE_WAIT_SECONDS)

    def _log_dropped_audio(self) -> None:
        """Asked once for each chunk or failed read, not on every look, so at most one line each."""
        take_dropped = getattr(self.audio, "take_dropped", None)  # not every source counts
        if take_dropped is None:
            return
        overflows, chunks = take_dropped()
        if overflows or chunks:
            log.warning("Audio was lost: %d gap(s) where the device or the computer was too busy, and "
                        "%d chunk(s) thrown away because transcription was behind", overflows, chunks)

    def _capturing(self) -> bool:
        return self._running and not self._muted and self._audio_on and self.audio is not None

    def _process(self, chunk: AudioChunk, run: threading.Event) -> bool:
        """Transcribe, store, show, advise. False if a database write failed along the way."""
        text = (self.transcriber.transcribe(chunk) or "").strip() if self.transcriber else ""
        if not text or not self._capturing() or run is not self._stop:
            return True
        speaker = _SPEAKERS.get(chunk.source, chunk.source)
        stored = self._store(run, self.store.log_transcript, speaker, text, self.meeting_id)
        self._lines.append(f"{speaker}: {text}")
        self._emit("transcript", speaker, text)
        if self.advisor is None:
            return stored
        advice = self.advisor.advise(list(self._lines))
        if run.is_set() or run is not self._stop or not (advice.cue or advice.bullets):
            return stored
        stored &= self._store(run, self.store.log_advice, list(advice.bullets) or [advice.cue],
                              self.meeting_id)
        self._emit("advice", advice)
        return stored

    def _store(self, run: threading.Event, write: Callable[..., Any], *args: Any) -> bool:
        """A write that fails is reported and the call goes on: the audio has already been sent,
        so the line and the advice are still shown, though they will be missing from the record."""
        try:
            write(*args)
        except Exception as exc:
            self._report(exc, recover=True, run=run)
            return False
        return True

    def _start_audio(self) -> bool:
        if self.audio is not None:
            try:
                self.audio.start()
            except Exception as exc:
                self._report(exc, recover=False)
                return False
        self._audio_on = True
        return True

    def _stop_audio(self) -> None:
        self._audio_on = False
        if self.audio is None:
            return
        try:
            self.audio.stop()
        except Exception as exc:
            self._emit("error", exc)

    def _report(self, exc: Exception, recover: bool, run: threading.Event | None = None) -> None:
        # One action under the state lock. stop() needs the same lock to end a meeting, so no
        # stop, and no start after one, can land between the checks and the state changes.
        with self._state_lock:
            with self._lock:
                stale = run is not None and run is not self._stop
                running = self._running
            if stale:
                # `run` is the stop event the failed call started under. A newer meeting has
                # begun since, and this failure says nothing about its microphone or its calls.
                log.info("A call from an earlier meeting failed (%s)", type(exc).__name__)
                return
            self._failures += 1
            self._failing = True
            if running:  # a call that fails after stop() must not leave the session in "error"
                self._set_state("error")
            self._emit("error", exc)
            if recover and running and self._running:  # a subscriber may have stopped the session
                # The state is chosen and set inside the lock. A mute or un-mute on another thread
                # sets its own state after changing the microphone, so it lands wholly before this
                # (and is read here) or wholly after (and has the last word).
                self._set_state(self._resting_state())

    def _recovered(self, run: threading.Event) -> None:
        with self._state_lock:  # the lock _report() holds, so the two cannot interleave
            if self._failing and run is self._stop and not run.is_set():
                self._failing = False
                self._emit("recovered")

    def _resting_state(self) -> str:
        """The state to return to after a failure, read from the microphone and not assumed."""
        if self._audio_on:
            return "listening"
        return "muted" if self._muted else "error"

    def _set_state(self, state: str) -> None:
        with self._state_lock:
            if state != self.state:
                self.state = state
                self._emit("state", state)

    def _emit(self, event: str, *args: Any) -> None:
        for callback in tuple(self._subscribers[event]):
            try:
                callback(*args)
            except Exception as exc:
                log.exception("%s subscriber failed", event)
                if event != "error":
                    self._emit("error", exc)


# Why a live session is refused, for each answer of `context_problem`: what is said of the folder.
# No path, which holds the account's name: `_context_folder_named` says which folder instead.
_NO_CONTEXT = {
    CONTEXT_MISSING: "was not found",
    CONTEXT_EMPTY: "has no .md file",
    CONTEXT_UNREADABLE: "cannot be read",
}


def _context_folder_named(settings: Any) -> str:
    """The folder a refusal is about, by its kind. One rule for every problem.

    "per-user" or "sample" only when the settings say both that no variable named the folder and
    which of the two it is: a broken sample is a damaged checkout, not the owner's own folder. With
    a variable `main()` names the variable to check, also when it names the sample, and settings
    that lack either answer (a stand-in) are not guessed at.
    """
    by_variable = getattr(settings, "context_dir_from_variable", None)
    sample = getattr(settings, "context_is_sample", None)
    if by_variable is False and sample is False:
        return "the per-user context folder"
    if by_variable is False and sample is True:
        return "the sample context folder"
    return "the context folder"


def build_session(settings: Any, store: Any) -> Session:
    """A live session when a Groq key and the optional packages are present, else an idle one.

    A live one is refused with ContextError unless the context folder gives the model every file
    it holds, and at least one. The idle one does not look at the folder.
    """
    key = settings.groq_api_key
    if not key or not (_importable("groq") and _importable("sounddevice")):
        return Session(store)
    # The loader first: a file that cannot be read is named, where the folder's problem would hide it.
    prompt = build_system_prompt(settings.context_dir)
    problem = context_problem(settings.context_dir)
    if problem is not None:
        # No file name: the folder gives no file.
        raise ContextError(None, f"{_context_folder_named(settings)} {_NO_CONTEXT[problem]}")
    return Session(
        store,
        audio=SoundDeviceAudioSource(chunk_seconds=settings.chunk_seconds),
        transcriber=GroqTranscriber(key, settings.stt_model),
        advisor=GroqAdvisor(key, settings.llm_model, prompt),
    )


def _importable(name: str) -> bool:
    try:
        importlib.import_module(name)
    except Exception:  # ImportError, or OSError when a native library is missing
        return False
    return True
