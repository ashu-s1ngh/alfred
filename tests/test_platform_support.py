"""core/platform_support.py: screen-share hiding and global hotkeys, with Windows faked."""

import ctypes
import sys

import pytest

from core import platform_support
from core.platform_support import HotkeyManager, screen_share_hiding_supported, set_capture_excluded
from tests.fakes import FakeKeyboard, FakeWindll

HWND = 0x00A40B32
WDA_EXCLUDEFROMCAPTURE = 0x11


def use_platform(monkeypatch, name):
    monkeypatch.setattr(sys, "platform", name)
    monkeypatch.setattr(platform_support, "IS_WINDOWS", name == "win32")


def install_windll(monkeypatch, windll):
    """Put a fake `ctypes.windll` in place, with the Windows-only ctypes helpers beside it."""
    monkeypatch.setattr(ctypes, "windll", windll, raising=False)
    monkeypatch.setattr(ctypes, "GetLastError", lambda: 5, raising=False)
    monkeypatch.setattr(ctypes, "get_last_error", lambda: 5, raising=False)
    monkeypatch.setattr(ctypes, "set_last_error", lambda code: 0, raising=False)
    monkeypatch.setattr(ctypes, "FormatError", lambda code=None: "Access is denied.", raising=False)
    monkeypatch.setattr(ctypes, "WinError", lambda code=None, descr=None: OSError(code, "fake"),
                        raising=False)
    return windll


@pytest.fixture
def windows(monkeypatch):
    use_platform(monkeypatch, "win32")


@pytest.fixture(params=["darwin", "linux"])
def not_windows(monkeypatch, request):
    use_platform(monkeypatch, request.param)
    return request.param


@pytest.fixture
def keyboard(monkeypatch):
    """A fake `keyboard` package, importable for the duration of the test."""
    fake = FakeKeyboard()
    monkeypatch.setitem(sys.modules, "keyboard", fake)
    return fake


# --- module -------------------------------------------------------------------------------

def test_is_windows_matches_the_real_platform():
    assert platform_support.IS_WINDOWS is (sys.platform == "win32")


def test_importing_the_module_pulled_in_no_optional_package():
    assert sys.modules.get("keyboard") is None  # still blocked by conftest, so never imported


# --- screen-share hiding: not Windows -----------------------------------------------------

def test_hiding_is_unsupported_off_windows(not_windows):
    assert screen_share_hiding_supported() is False


@pytest.mark.parametrize("excluded", [True, False])
def test_set_capture_excluded_off_windows_returns_false_and_calls_nothing(
        not_windows, monkeypatch, excluded):
    windll = install_windll(monkeypatch, FakeWindll(result=1))
    assert set_capture_excluded(HWND, excluded) is False
    assert windll.total_calls == 0


def test_set_capture_excluded_off_windows_never_raises(not_windows):
    for hwnd in (HWND, 0, -1, None, "not a handle"):
        assert set_capture_excluded(hwnd, True) is False


# --- screen-share hiding: Windows ---------------------------------------------------------

def test_hiding_is_supported_on_windows(windows):
    assert screen_share_hiding_supported() is True


def test_exclude_calls_set_window_display_affinity_with_0x11(windows, monkeypatch):
    windll = install_windll(monkeypatch, FakeWindll(result=1))
    assert set_capture_excluded(HWND, True) is True
    assert windll.affinity.calls == [(HWND, WDA_EXCLUDEFROMCAPTURE)]


def test_include_calls_set_window_display_affinity_with_zero(windows, monkeypatch):
    windll = install_windll(monkeypatch, FakeWindll(result=1))
    assert set_capture_excluded(HWND, False) is True
    assert windll.affinity.calls == [(HWND, 0)]


@pytest.mark.parametrize("excluded", [True, False])
def test_a_refused_call_returns_false(windows, monkeypatch, excluded):
    windll = install_windll(monkeypatch, FakeWindll(result=0))
    assert set_capture_excluded(HWND, excluded) is False
    assert len(windll.affinity.calls) == 1


def test_a_call_that_raises_returns_false(windows, monkeypatch):
    install_windll(monkeypatch, FakeWindll(error=OSError("exception: access violation")))
    assert set_capture_excluded(HWND, True) is False


def test_missing_windll_returns_false(windows, monkeypatch):
    monkeypatch.delattr(ctypes, "windll", raising=False)
    assert set_capture_excluded(HWND, True) is False


def test_result_is_a_real_bool(windows, monkeypatch):
    install_windll(monkeypatch, FakeWindll(result=1))
    assert type(set_capture_excluded(HWND, True)) is bool
    install_windll(monkeypatch, FakeWindll(result=0))
    assert type(set_capture_excluded(HWND, True)) is bool


def test_hide_then_show_sequence(windows, monkeypatch):
    windll = install_windll(monkeypatch, FakeWindll(result=1))
    assert set_capture_excluded(HWND, True) and set_capture_excluded(HWND, False)
    assert windll.affinity.calls == [(HWND, WDA_EXCLUDEFROMCAPTURE), (HWND, 0)]


# --- hotkeys: not Windows -----------------------------------------------------------------

def test_hotkeys_unsupported_off_windows_even_with_keyboard_installed(not_windows, keyboard):
    manager = HotkeyManager()
    assert manager.supported is False
    assert manager.register("ctrl+k", lambda: None) is False
    manager.unregister_all()
    manager.unregister_all()
    assert keyboard.add_calls == [] and keyboard.remove_calls == []
    assert keyboard.removed_everything == 0


# --- hotkeys: Windows ---------------------------------------------------------------------

def test_hotkeys_unsupported_on_windows_without_the_keyboard_package(windows):
    manager = HotkeyManager()
    assert manager.supported is False
    assert manager.register("ctrl+k", lambda: None) is False
    manager.unregister_all()


def test_supported_on_windows_with_keyboard(windows, keyboard):
    assert HotkeyManager().supported is True


def test_register_adds_the_hotkey_and_its_callback_fires(windows, keyboard):
    fired = []
    manager = HotkeyManager()
    assert manager.register("ctrl+k", lambda: fired.append("toggle")) is True
    assert keyboard.combos() == ["ctrl+k"]
    keyboard.press("ctrl+k")
    assert fired == ["toggle"]


def test_register_several_hotkeys(windows, keyboard):
    fired = []
    manager = HotkeyManager()
    assert manager.register("ctrl+k", lambda: fired.append("k")) is True
    assert manager.register("alt+q", lambda: fired.append("q")) is True
    assert keyboard.combos() == ["alt+q", "ctrl+k"]
    keyboard.press("alt+q")
    assert fired == ["q"]


def test_registration_failure_returns_false(windows, monkeypatch):
    broken = FakeKeyboard(error=ValueError("Key 'ctrl+nope' is not mapped to any known key."))
    monkeypatch.setitem(sys.modules, "keyboard", broken)
    manager = HotkeyManager()
    assert manager.register("ctrl+nope", lambda: None) is False
    assert broken.hotkeys == {}
    manager.unregister_all()
    assert broken.remove_calls == []


def test_unregister_all_removes_only_this_managers_hotkeys(windows, keyboard):
    foreign = keyboard.add_hotkey("ctrl+shift+f12", lambda: None)
    manager = HotkeyManager()
    manager.register("ctrl+k", lambda: None)
    manager.register("alt+m", lambda: None)
    assert len(keyboard.hotkeys) == 3

    manager.unregister_all()

    assert keyboard.combos() == ["ctrl+shift+f12"]
    assert foreign in keyboard.hotkeys
    assert keyboard.removed_everything == 0


def test_two_managers_do_not_touch_each_others_hotkeys(windows, keyboard):
    first, second = HotkeyManager(), HotkeyManager()
    first.register("ctrl+k", lambda: None)
    second.register("alt+m", lambda: None)
    first.unregister_all()
    assert keyboard.combos() == ["alt+m"]
    second.unregister_all()
    assert keyboard.combos() == []
    assert keyboard.removed_everything == 0


def test_unregister_all_twice_is_safe(windows, keyboard):
    manager = HotkeyManager()
    manager.register("ctrl+k", lambda: None)
    manager.unregister_all()
    removals = len(keyboard.remove_calls)
    manager.unregister_all()
    assert keyboard.hotkeys == {}
    assert len(keyboard.remove_calls) == removals


def test_unregister_all_with_nothing_registered(windows, keyboard):
    HotkeyManager().unregister_all()
    assert keyboard.remove_calls == [] and keyboard.removed_everything == 0


def test_manager_can_register_again_after_unregistering(windows, keyboard):
    manager = HotkeyManager()
    manager.register("ctrl+k", lambda: None)
    manager.unregister_all()
    assert manager.register("ctrl+k", lambda: None) is True
    assert keyboard.combos() == ["ctrl+k"]
    manager.unregister_all()
    assert keyboard.combos() == []


def test_a_hotkey_removed_by_someone_else_does_not_break_unregister(windows, keyboard):
    manager = HotkeyManager()
    manager.register("ctrl+k", lambda: None)
    manager.register("alt+m", lambda: None)
    keyboard.unhook_all_hotkeys()  # another program clears the hooks behind our back
    keyboard.removed_everything = 0
    manager.unregister_all()
    assert keyboard.hotkeys == {} and keyboard.removed_everything == 0
