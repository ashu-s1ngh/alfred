"""The one guarded place for OS-specific calls: screen-share hiding and global hotkeys.

Nothing here raises. Every function reports what really happened, so the UI
can show the true privacy state instead of assuming success. `ctypes.windll`
and the optional `keyboard` package are touched only inside functions and only
on Windows; `sys.platform` is read at call time.
"""
from __future__ import annotations

import ctypes
import importlib
import logging
import sys
import threading
from typing import Any, Callable

log = logging.getLogger(__name__)

IS_WINDOWS: bool = sys.platform == "win32"

WDA_NONE = 0x00000000
WDA_EXCLUDEFROMCAPTURE = 0x00000011  # Windows 10 2004+; older builds reject it


def _on_windows() -> bool:
    return sys.platform == "win32"


def screen_share_hiding_supported() -> bool:
    """True only on Windows, the one platform with a capture-exclusion API we use."""
    return _on_windows()


def set_capture_excluded(hwnd: int, excluded: bool) -> bool:
    """Hide (or re-show) a top-level window in screen captures.

    Returns True only if Windows reported that the display affinity was applied.
    False means the window may still be visible to viewers of a screen share.
    """
    if not _on_windows():
        return False
    try:
        handle = int(hwnd)
    except (TypeError, ValueError):
        log.warning("set_capture_excluded: window handle is not an integer")
        return False
    if handle <= 0:
        log.warning("set_capture_excluded: invalid window handle")
        return False
    affinity = WDA_EXCLUDEFROMCAPTURE if excluded else WDA_NONE
    try:
        func = ctypes.windll.user32.SetWindowDisplayAffinity
        _declare_signature(func)
        ok = bool(func(handle, affinity))
    except Exception:
        log.exception("SetWindowDisplayAffinity could not be called")
        return False
    if not ok:
        log.warning(
            "SetWindowDisplayAffinity(affinity=0x%02x) failed (last error %s); "
            "the window may be visible in screen shares",
            affinity,
            _last_error(),
        )
    return ok


def _declare_signature(func: Any) -> None:
    """BOOL SetWindowDisplayAffinity(HWND, DWORD). Without this a 64-bit HWND is truncated."""
    from ctypes import wintypes

    try:
        func.argtypes = (wintypes.HWND, wintypes.DWORD)
        func.restype = wintypes.BOOL
    except (AttributeError, TypeError):
        log.debug("SetWindowDisplayAffinity does not accept a ctypes signature")


def _last_error() -> Any:
    """Best-effort Windows error code, for the log only."""
    try:
        return int(ctypes.windll.kernel32.GetLastError())
    except Exception:
        return "unknown"


def _keyboard_module() -> Any | None:
    """The optional `keyboard` package, or None off Windows or when it is missing."""
    if not _on_windows():
        return None
    try:
        return importlib.import_module("keyboard")
    except Exception as exc:  # ImportError, or the backend failing to initialise
        log.info("Global hotkeys unavailable: %s", type(exc).__name__)
        return None


class HotkeyManager:
    """Registers system-wide hotkeys and removes only the ones it added.

    Callbacks run on the `keyboard` listener thread, not the GUI thread; pass
    something thread-safe such as a Qt signal's `emit`.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._registered: list[tuple[Any, str, Any]] = []  # (module, combo, handle)

    @property
    def supported(self) -> bool:
        return _keyboard_module() is not None

    def register(self, combo: str, callback: Callable[[], Any]) -> bool:
        if not isinstance(combo, str) or not combo.strip() or not callable(callback):
            log.warning("Hotkey not registered: combo must be text and callback callable")
            return False
        kb = _keyboard_module()
        if kb is None:
            return False
        try:
            handle = kb.add_hotkey(combo, callback)
        except Exception:
            log.exception("Could not register global hotkey %r", combo)
            return False
        with self._lock:
            self._registered.append((kb, combo, handle))
        if "+" not in combo:
            log.warning(
                "Global hotkey %r has no modifier; it fires on every press in every application",
                combo,
            )
        return True

    def unregister_all(self) -> None:
        with self._lock:
            registered, self._registered = self._registered, []
        for kb, combo, handle in registered:
            try:
                kb.remove_hotkey(handle if handle is not None else combo)
            except Exception as exc:  # e.g. another program already cleared the hooks
                log.warning("Could not remove global hotkey %r (%s)", combo, type(exc).__name__)
