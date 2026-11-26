"""Shared fixtures. The suite runs offline: no API key, microphone, network, login or real OS hook."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")  # before anything creates a QApplication

import gc
import socket
import sys
import threading

import pytest

from tests.fakes import (
    OPTIONAL_PACKAGES,
    CaptureRecorder,
    FakeHotkeys,
    FakeSession,
    FakeStore,
    patch_everywhere,
)


@pytest.fixture(autouse=True)
def hermetic(monkeypatch, tmp_path_factory):
    """No real environment, home folder, optional package or network; no thread left behind."""
    for name in list(os.environ):
        if name == "GROQ_API_KEY" or name.startswith("ALFRED_"):
            monkeypatch.delenv(name)
    home = tmp_path_factory.mktemp("home")
    for name in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(home))
    monkeypatch.setenv("APPDATA", str(home / "AppData" / "Roaming"))
    monkeypatch.delenv("XDG_DATA_HOME", raising=False)
    # Relative paths such as "alfred.db" or ".env" land in a temp folder, never in the repo.
    monkeypatch.chdir(tmp_path_factory.mktemp("cwd"))

    for name in OPTIONAL_PACKAGES:
        monkeypatch.setitem(sys.modules, name, None)  # `import name` raises ImportError

    attempts = []

    def blocked(*args, **kwargs):
        attempts.append(args[1:] if args and isinstance(args[0], socket.socket) else args)
        raise RuntimeError("network access attempted during a test")

    monkeypatch.setattr(socket.socket, "connect", blocked)
    monkeypatch.setattr(socket.socket, "connect_ex", blocked)
    monkeypatch.setattr(socket, "create_connection", blocked)
    monkeypatch.setattr(socket, "getaddrinfo", blocked)

    threads_before = set(threading.enumerate())
    yield
    assert not attempts, f"network access attempted: {attempts}"
    leaked = [t for t in threading.enumerate()
              if t not in threads_before and not isinstance(t, threading._DummyThread)]
    for thread in leaked:
        thread.join(timeout=2)
    alive = [t.name for t in leaked if t.is_alive()]
    assert not alive, f"threads still running after the test: {alive}"


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "alfred.db"


@pytest.fixture
def make_store(db_path):
    """Open real stores on temp files; every one is closed, and a leaked connection fails here."""
    from core.store import Store

    opened = []

    def factory(path=None):
        store = Store(db_path if path is None else path)
        opened.append(store)
        return store

    yield factory
    while opened:
        opened.pop().close()
    gc.collect()  # finalize any unclosed sqlite3 connection now, so this test gets the blame


@pytest.fixture
def store(make_store):
    return make_store()


@pytest.fixture
def fake_store():
    return FakeStore()


@pytest.fixture
def fake_session():
    return FakeSession()


@pytest.fixture
def fake_hotkeys():
    return FakeHotkeys()


@pytest.fixture
def capture(monkeypatch):
    """Replaces the screen-capture OS call. Reports failure, as macOS does, unless `.result = True`."""
    import core.platform_support as platform_support
    import ui.notch  # noqa: F401  so that copies imported by ui modules are replaced too

    recorder = CaptureRecorder(result=False)
    patch_everywhere(monkeypatch, platform_support, "set_capture_excluded", recorder)
    return recorder


@pytest.fixture
def make_notch(qtbot, capture):
    """Build NotchWindow instances that pytest-qt closes after the test."""
    from ui.notch import NotchWindow

    def factory(**kwargs):
        window = NotchWindow(**kwargs)
        qtbot.addWidget(window)
        window.show()
        return window

    return factory


@pytest.fixture
def notch(make_notch):
    """The window on its own: no store, session, settings or hotkeys."""
    return make_notch()


@pytest.fixture
def wired_notch(make_notch, fake_store, fake_session, fake_hotkeys):
    """The window with recording doubles for the store, the session and the hotkey manager."""
    return make_notch(store=fake_store, session=fake_session, hotkeys=fake_hotkeys)
