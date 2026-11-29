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


# The top-level widgets a test left behind, kept alive until its fixtures are torn down. pytest-qt
# keeps weak references only and a window is one reference cycle, so a window the body has let go
# of is garbage that Qt still sends events to. A collection that starts inside such an event (the
# pill dot's paintEvent, an eventFilter) deletes the window under it and ends the run with exit 139.
HELD = pytest.StashKey[list]()


@pytest.fixture(autouse=True)
def held_widgets(request):
    """The list `pytest_runtest_call` fills, emptied when the test's fixtures go.

    pytest-qt closes the widgets and processes their events before any fixture is torn down, so
    what is let go of here is closed, has no event waiting, and can be collected at any moment.
    """
    held = request.node.stash[HELD] = []
    yield held
    # pytest-qt ends each widget it was given with deleteLater(), and with no event loop running Qt
    # keeps that delete, and the whole window with it, until a later test runs one: closed windows
    # piled up by the hundred. Deleted now, and before anything is let go of: a collection inside the
    # code Qt runs while it deletes (a `destroyed` slot, an event filter) finds nothing of this test's.
    core = sys.modules.get("PyQt6.QtCore")
    if core is not None:  # a run that never loaded Qt has nothing to delete
        core.QCoreApplication.sendPostedEvents(None, core.QEvent.Type.DeferredDelete)
    held.clear()  # an item lives as long as the session: nothing stays behind on it


@pytest.hookimpl(wrapper=True, trylast=True)  # innermost: before pytest-qt processes the body's events
def pytest_runtest_call(item):
    try:
        return (yield)
    finally:  # also when the body raised: a failing test must not take the run down
        held, widgets = item.stash.get(HELD, None), sys.modules.get("PyQt6.QtWidgets")
        if held is not None and widgets is not None:  # not a test function, or a run that never loaded Qt
            held.extend(widgets.QApplication.topLevelWidgets())  # shown or closed; none without an app


# Where `QCursor.pos()` says the cursor is, as x and y on the screen: this module loads no Qt of its own.
FAR = (-5000, -5000)  # on no screen, over no window
_cursor = [FAR]


def cursor_to(point=None) -> None:
    """Put the cursor at `point` (a QPoint on the screen) until the test ends; with none, far from every window.

    Only the answer of `QCursor.pos()` changes. The real pointer is never moved, and nothing is told:
    no enter, no leave, no move of the mouse."""
    _cursor[0] = FAR if point is None else (point.x(), point.y())


@pytest.fixture(autouse=True)
def cursor():
    """`QCursor.pos()` answers for the test and not for the machine: far from every window, until `cursor_to()`.

    The pill asks where the cursor is when it is entered, when its size changes and when its window
    moves. With the machine's answer, the pointer of whoever runs the suite on a real display would
    light the pill in tests that know nothing of the pointer."""
    from PyQt6.QtGui import QCursor  # no more of Qt than `motion_off` loads with `ui.motion`

    def pos(*screen):
        from PyQt6.QtCore import QPoint  # when asked: one test hides QtCore from every import, and asks nothing
        return QPoint(*_cursor[0])

    cursor_to()
    with pytest.MonkeyPatch.context() as patch:  # its own: what a test undoes of its patches leaves this one
        patch.setattr(QCursor, "pos", staticmethod(pos))
        yield


@pytest.fixture(autouse=True)
def motion_off():
    """Nothing animates: whatever would move is at its end at once, so no check lands half way."""
    from ui import motion

    before = motion.set_enabled(False)
    yield
    motion.set_enabled(before)


@pytest.fixture
def motion_on(motion_off):
    """For a test that is about motion: animations run as they do in the app, until `motion_off` is torn down.

    Ask for it before the window, or with `@pytest.mark.usefixtures`: a window shown with motion off
    has not started its pulse."""
    from ui import motion

    motion.set_enabled(True)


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

    made = []  # kept from the start: a window the body drops half way (`make_notch().privacy`) lives on

    def factory(**kwargs):
        window = NotchWindow(**kwargs)
        made.append(window)
        qtbot.addWidget(window)
        window.show()
        return window

    yield factory
    made.clear()


@pytest.fixture
def notch(make_notch):
    """The window on its own: no store, session, settings or hotkeys."""
    return make_notch()


@pytest.fixture
def wired_notch(make_notch, fake_store, fake_session, fake_hotkeys):
    """The window with recording doubles for the store, the session and the hotkey manager."""
    return make_notch(store=fake_store, session=fake_session, hotkeys=fake_hotkeys)
