"""Test doubles for everything outside the process: Groq, audio devices, Windows APIs, the store."""

import io
import os
import subprocess
import sys
import types
from pathlib import Path
from types import SimpleNamespace

REPO_ROOT = Path(__file__).resolve().parent.parent
OPTIONAL_PACKAGES = ("groq", "sounddevice", "keyboard")
# Shaped like a real key so that a leak is obvious; it is not one.
SECRET = "gsk_TESTONLY_do_not_leak_4f9a1c7e2b"


def patch_everywhere(monkeypatch, module, name, replacement):
    """Replace `module.name`, including copies made by `from module import name` in the app."""
    original = getattr(module, name)
    monkeypatch.setattr(module, name, replacement)
    for mod_name, mod in list(sys.modules.items()):
        if mod is None or mod is module or mod_name.split(".")[0] not in ("core", "ui", "main"):
            continue
        for attr, value in list(vars(mod).items()):
            if value is original:
                monkeypatch.setattr(mod, attr, replacement)


def run_python(code, cwd, timeout=60, **env):
    """Run `code` in a fresh offline interpreter with the repo importable and a clean environment."""
    clean = {k: v for k, v in os.environ.items()
             if k != "GROQ_API_KEY" and not k.startswith("ALFRED_")}
    clean.update(PYTHONPATH=str(REPO_ROOT), QT_QPA_PLATFORM="offscreen",
                 PYTHONDONTWRITEBYTECODE="1", HOME=str(cwd), USERPROFILE=str(cwd),
                 APPDATA=str(cwd))
    clean.update(env)
    return subprocess.run([sys.executable, "-c", code], cwd=cwd, env=clean, timeout=timeout,
                          capture_output=True, text=True)


def once(after_ms, slot):
    """A started single-shot timer for `slot`, returned so that the test can stop it in a `finally`
    (`QTimer.singleShot` gives nothing to take back). The stop is for the test that fails: a test that
    passes drops its timers at its return, and a timer nobody holds never fires, but pytest keeps the
    frame of a failed test and with it the timer, which would then fire in a later test."""
    from PyQt6.QtCore import QTimer  # here: this module is imported by runs that never load Qt

    timer = QTimer()
    timer.setSingleShot(True)
    timer.timeout.connect(slot)
    timer.start(after_ms)
    return timer


# Prefix for subprocess scripts that start the real app: no optional packages, no network,
# no screen-capture call, and an event loop that quits as soon as it starts.
APP_PREAMBLE = """
import socket, sys
for _name in ("groq", "sounddevice", "keyboard"):
    sys.modules[_name] = None
def _no_network(*args, **kwargs):
    raise RuntimeError("network access attempted")
socket.socket.connect = socket.create_connection = socket.getaddrinfo = _no_network
import core.platform_support as _ps
_ps.set_capture_excluded = lambda hwnd, excluded: False
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication
_exec = QApplication.exec
def _exec_then_quit(*args):
    QTimer.singleShot(0, QApplication.instance().quit)
    return _exec()
QApplication.exec = _exec_then_quit
"""


# --- store, session and hotkey doubles for UI tests ---------------------------------------

class FakeStore:
    """Records calls with the Store interface; touches no disk."""

    def __init__(self, first_id=41):
        self.calls = []
        self.deals = []
        self.quotes = []
        self.transcripts = []
        self.advice = []
        self.meetings = []
        self.closed = False
        self._next_id = first_id
        self.path = Path("fake-alfred.db")

    def _new_id(self):
        self._next_id += 1
        return self._next_id - 1

    def close(self):
        self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        self.close()

    def schema_version(self):
        return 2

    def start_meeting(self, title):
        self.calls.append(("start_meeting", title))
        row = {"id": self._new_id(), "title": title, "started_at": 1.0, "ended_at": None}
        self.meetings.append(row)
        return row["id"]

    def end_meeting(self, meeting_id, ended_at=None):
        self.calls.append(("end_meeting", meeting_id))

    def list_meetings(self, limit=20):
        return self.meetings[::-1][:limit]

    def log_transcript(self, speaker, text, meeting_id=None):
        row = {"id": self._new_id(), "ts": 1.0, "speaker": speaker, "text": text,
               "meeting_id": meeting_id}
        self.transcripts.append(row)
        return row["id"]

    def log_advice(self, bullets, meeting_id=None):
        row = {"id": self._new_id(), "ts": 1.0, "bullets": list(bullets),
               "meeting_id": meeting_id}
        self.advice.append(row)
        return row["id"]

    def log_quote(self, services, timeline, retainer, lo, hi, meeting_id=None):
        row = {"id": self._new_id(), "ts": 1.0, "services": list(services),
               "timeline": timeline, "retainer": retainer, "lo": lo, "hi": hi,
               "meeting_id": meeting_id}
        self.quotes.append(row)
        return row["id"]

    def recent_transcripts(self, limit=20, meeting_id=None):
        return self.transcripts[-limit:]

    def latest_advice(self, meeting_id=None):
        return self.advice[-1] if self.advice else None

    def list_quotes(self, limit=20):
        return self.quotes[::-1][:limit]

    def save_deal(self, name, value, probability=50, stage="Negotiation / Scoping",
                  next_action="", meeting_id=None):
        row = {"id": self._new_id(), "ts": 1.0, "name": name, "value": value,
               "probability": probability, "stage": stage, "next_action": next_action,
               "meeting_id": meeting_id}
        self.deals.append(row)
        return row["id"]

    def list_deals(self):
        return self.deals[::-1]

    def pipeline_summary(self):
        return {"count": len(self.deals), "total": sum(d["value"] for d in self.deals),
                "weighted": round(sum(d["value"] * d["probability"] for d in self.deals) / 100)}


class FakeSession:
    """A running session whose events the test fires by hand with `emit`."""

    EVENTS = ("transcript", "advice", "state", "error", "recovered")

    def __init__(self, title="Acme discovery call"):
        self.title = title
        self.meeting_id = 7
        self.state = "listening"
        self.elapsed = 0.0
        self.muted = False
        self.audio = object()
        self.subscribers = {event: [] for event in self.EVENTS}
        self.mute_calls = []
        self.stop_waits = []
        self.calls = []

    def subscribe(self, event, callback):
        if event not in self.subscribers:
            raise ValueError(f"unknown event: {event!r}")
        self.subscribers[event].append(callback)

    def emit(self, event, *args):
        for callback in list(self.subscribers[event]):
            callback(*args)

    def start(self, threaded=True):
        self.calls.append("start")
        self.state = "listening"
        return self.meeting_id

    def step(self):
        return False

    def set_muted(self, muted):
        self.mute_calls.append(muted)
        self.muted = bool(muted)
        self.state = "muted" if muted else "listening"
        self.emit("state", self.state)

    def stop(self, wait=True):
        self.calls.append("stop")
        self.stop_waits.append(wait)
        self.state = "stopped"


class FakeHotkeys:
    """Stands in for core.platform_support.HotkeyManager."""

    def __init__(self, supported=True):
        self.supported = supported
        self.registered = []
        self.unregister_calls = 0

    def register(self, combo, callback):
        if not self.supported:
            return False
        self.registered.append((combo, callback))
        return True

    def unregister_all(self):
        self.unregister_calls += 1
        self.registered.clear()


class CaptureRecorder:
    """Replacement for core.platform_support.set_capture_excluded."""

    def __init__(self, result=False):
        self.result = result
        self.calls = []
        self.hidden = False

    def __call__(self, hwnd, excluded):
        self.calls.append((hwnd, excluded))
        if self.result:
            self.hidden = bool(excluded)
        return self.result


# --- providers ---------------------------------------------------------------------------

class RecordingAudio:
    """An AudioSource over a list of chunks. An exception in the list is raised."""

    def __init__(self, chunks=()):
        self.items = list(chunks)
        self.start_calls = 0
        self.stop_calls = 0
        self.reads = 0

    def start(self):
        self.start_calls += 1

    def read_chunk(self):
        self.reads += 1
        if not self.items:
            return None
        item = self.items.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    def stop(self):
        self.stop_calls += 1


class ScriptedTranscriber:
    """Returns the given lines in order, then "". An exception in the list is raised."""

    def __init__(self, lines=()):
        self.items = list(lines)
        self.calls = []

    def transcribe(self, chunk):
        self.calls.append(chunk)
        item = self.items.pop(0) if self.items else ""
        if isinstance(item, Exception):
            raise item
        return item


class ScriptedAdvisor:
    """Returns the given advice in order, repeating the last. An exception in the list is raised."""

    def __init__(self, items):
        self.items = list(items)
        self.calls = []

    def advise(self, transcript):
        self.calls.append(list(transcript))
        item = self.items.pop(0) if len(self.items) > 1 else self.items[0]
        if isinstance(item, Exception):
            raise item
        return item


class FakeGroqClient:
    """The two Groq SDK calls ALFRED makes, recorded. Never opens a connection."""

    def __init__(self, text="", content="", error=None):
        self.text = text
        self.content = content
        self.error = error
        self.transcription_calls = []
        self.chat_calls = []
        self.audio = SimpleNamespace(transcriptions=SimpleNamespace(create=self._transcribe))
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._complete))

    def _transcribe(self, **kwargs):
        self.transcription_calls.append(kwargs)
        if self.error is not None:
            raise self.error
        if kwargs.get("response_format") == "text":
            return self.text
        return SimpleNamespace(text=self.text)

    def _complete(self, **kwargs):
        self.chat_calls.append(kwargs)
        if self.error is not None:
            raise self.error
        message = SimpleNamespace(role="assistant", content=self.content)
        return SimpleNamespace(choices=[SimpleNamespace(index=0, message=message)])


def fake_groq_module(client):
    """A stand-in for the `groq` package whose Groq(...) returns `client`."""
    module = types.ModuleType("groq")
    module.constructed = []

    def Groq(**kwargs):
        module.constructed.append(kwargs)
        return client

    module.Groq = Groq
    return module


def uploaded_bytes(file_arg):
    """The payload of a Groq `file=` argument: bytes, a file object, or a (name, content, ...) tuple."""
    if isinstance(file_arg, (tuple, list)):
        file_arg = next(part for part in file_arg if not isinstance(part, str))
    if isinstance(file_arg, (bytes, bytearray)):
        return bytes(file_arg)
    if isinstance(file_arg, io.IOBase) or hasattr(file_arg, "read"):
        if hasattr(file_arg, "getvalue"):
            return file_arg.getvalue()
        file_arg.seek(0)
        return file_arg.read()
    raise AssertionError(f"unrecognised upload: {type(file_arg).__name__}")


class FakeCallbackFlags:
    """The `status` a stream callback is given: true when any flag is set."""

    def __init__(self, input_overflow=False, input_underflow=False):
        self.input_overflow = input_overflow
        self.input_underflow = input_underflow

    def __bool__(self):
        return self.input_overflow or self.input_underflow


class _FakeStream:
    def __init__(self, module, kwargs):
        self.module = module
        self.kwargs = kwargs
        self.callback = kwargs.get("callback")
        self.finished_callback = kwargs.get("finished_callback")
        self.active = False
        self.closed = False
        self.quiet = False  # True: the stream stays open and the device delivers nothing

    def start(self):
        if self.module.fail_on == "start":
            raise self.module.PortAudioError("Error starting stream: device unavailable")
        self.active = True

    def stop(self):
        self.finish()

    def abort(self):
        self.finish()

    def close(self):
        self.finish()
        self.closed = True

    def finish(self):
        """The stream becomes inactive, by itself or by a stop, and says so once as the library does."""
        if self.active:
            self.active = False
            self.announce_finished()

    def announce_finished(self):
        if self.finished_callback is not None:
            self.finished_callback()

    def read(self, frames):
        return self.module.pending_read(frames), False

    def feed(self, data, status=None):
        """Deliver captured bytes the way PortAudio does, through the stream callback."""
        assert self.active and self.callback is not None
        if not self.quiet:
            self.callback(data, len(data) // 2, None, status)

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *exc_info):
        self.close()


def fake_sounddevice_module(fail_on=None):
    """A stand-in for `sounddevice`. `fail_on` is None, "open" or "start"."""
    module = types.ModuleType("sounddevice")
    module.fail_on = fail_on
    module.streams = []
    module.pending_read = lambda frames: bytes(frames * 2)

    class PortAudioError(Exception):
        pass

    def open_stream(*args, **kwargs):
        if module.fail_on == "open":
            raise PortAudioError("Error opening stream: Invalid device")
        stream = _FakeStream(module, kwargs)
        module.streams.append(stream)
        return stream

    def query_devices(*args, **kwargs):
        if module.fail_on == "open":
            raise PortAudioError("Error querying device")
        return {"name": "Fake microphone", "max_input_channels": 1,
                "default_samplerate": 16000.0}

    def check_input_settings(*args, **kwargs):
        if module.fail_on == "open":
            raise PortAudioError("Invalid device")

    module.PortAudioError = PortAudioError
    module.InputStream = module.RawInputStream = open_stream
    module.query_devices = query_devices
    module.check_input_settings = check_input_settings
    module.default = SimpleNamespace(device=(0, 0), samplerate=16000, channels=1)
    return module


# --- Windows -----------------------------------------------------------------------------

class FakeWinFunction:
    """A ctypes function pointer: callable, and accepts argtypes/restype assignment."""

    def __init__(self, result=1, error=None):
        self.result = result
        self.error = error
        self.calls = []

    def __call__(self, *args):
        self.calls.append(tuple(getattr(arg, "value", arg) for arg in args))
        if self.error is not None:
            raise self.error
        return self.result


class _FakeDll:
    def __init__(self):
        self.functions = {}

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return self.functions.setdefault(name, FakeWinFunction(result=0))


class FakeWindll:
    """Stands in for ctypes.windll. `affinity` is user32.SetWindowDisplayAffinity."""

    def __init__(self, result=1, error=None):
        self.user32 = _FakeDll()
        self.kernel32 = _FakeDll()
        self.affinity = FakeWinFunction(result=result, error=error)
        self.user32.functions["SetWindowDisplayAffinity"] = self.affinity
        self.kernel32.functions["GetLastError"] = FakeWinFunction(result=5)

    @property
    def total_calls(self):
        dlls = (self.user32, self.kernel32)
        return sum(len(f.calls) for dll in dlls for f in dll.functions.values())


class FakeKeyboard:
    """The parts of the `keyboard` package used for global hotkeys, with its real semantics:
    add_hotkey returns a handle, remove_hotkey takes that handle or the combo and raises
    KeyError for an unknown one, and the unhook-all functions remove everybody's hotkeys."""

    def __init__(self, error=None):
        self.error = error
        self.hotkeys = {}
        self.add_calls = []
        self.remove_calls = []
        self.removed_everything = 0
        self._serial = 0

    def add_hotkey(self, hotkey, callback, args=(), suppress=False, timeout=1,
                   trigger_on_release=False):
        self.add_calls.append((hotkey, callback))
        if self.error is not None:
            raise self.error
        self._serial += 1
        serial = self._serial

        def remove():
            del self.hotkeys[remove]

        remove.serial = serial
        self.hotkeys[remove] = (hotkey, callback, tuple(args))
        return remove

    def remove_hotkey(self, hotkey_or_callback):
        self.remove_calls.append(hotkey_or_callback)
        if callable(hotkey_or_callback):
            del self.hotkeys[hotkey_or_callback]
            return
        matching = [h for h, (combo, _, _) in self.hotkeys.items() if combo == hotkey_or_callback]
        if not matching:
            raise KeyError(hotkey_or_callback)
        for handle in matching:
            del self.hotkeys[handle]

    unregister_hotkey = clear_hotkey = remove_hotkey

    def unhook_all_hotkeys(self):
        self.removed_everything += 1
        self.hotkeys.clear()

    unregister_all_hotkeys = remove_all_hotkeys = clear_all_hotkeys = unhook_all_hotkeys
    unhook_all = unhook_all_hotkeys

    def combos(self):
        return sorted(combo for combo, _, _ in self.hotkeys.values())

    def press(self, combo):
        """Fire every hotkey registered for `combo`, as the listener thread would."""
        for hotkey, callback, args in list(self.hotkeys.values()):
            if hotkey == combo:
                callback(*args)
