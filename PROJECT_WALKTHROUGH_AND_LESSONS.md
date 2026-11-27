# ALFRED — Project Walkthrough and Lessons

How the project fits together and what has been learned so far. Updated as the code changes. History is in `PROJECT_JOURNAL.md`; open work is in `TODO_CHECKLIST.md`.

## What ALFRED is

A desktop copilot for agency sales calls. A small always-on-top "notch" at the top of the screen listens to the meeting, transcribes it, and shows short negotiation cues and price quotes. A background dashboard is planned for deals, revenue and meeting history.

## Repository map

| Path | What it is | State |
| :--- | :--- | :--- |
| `main.py` | Entry point: `main()` loads settings, opens the store, builds the session, runs the notch | Implemented |
| `ui/notch.py` | `NotchWindow`, `CollapsedView`, `ExpandedView`, `run_app()`; all signal wiring | Wired to `core` |
| `ui/tabs.py` | The four pages: `CopilotTab`, `NegotiationTab`, `DealsTab`, `PrivacyTab` | Wired; demo text until a session is attached |
| `ui/bridge.py` | `SessionBridge`: session callbacks re-emitted as Qt signals | Implemented |
| `ui/theme.py` | Palette tokens and `GLOBAL_STYLE` | Implemented |
| `ui/widgets.py`, `ui/formatting.py` | Widget factories; `money`, `parse_money`, `clock` | Implemented |
| `ui/dashboard.py` | Workspace dashboard | Stub |
| `core/config.py` | `Settings`, `load_settings()`, `read_env_file()`, `default_data_dir()` | Implemented |
| `core/platform_support.py` | `set_capture_excluded()` and `HotkeyManager`; the only Windows-specific code | Written; not yet run on real Windows |
| `core/quoter.py` | `quote()` price range and `negotiate()` lever model | Implemented, used by the Negotiation tab |
| `core/store.py` | SQLite store: meetings, transcripts, advice, quotes, deals | Implemented, used by the session and the notch |
| `core/audio.py`, `core/stt.py`, `core/llm.py` | Provider interfaces, fakes, and real implementations (`sounddevice`, Groq) | Implemented; real ones not yet run against a device or Groq |
| `core/session.py` | `Session` orchestrator and `build_session()` | Implemented |
| `context/context.md` | Services, pricing rules and negotiation limits for the LLM prompt | Sample data copied from `core/quoter.py` and the mockup |
| `tests/` | pytest and pytest-qt suite, with `conftest.py` and `fakes.py` | See "Testing approach" |
| `pyproject.toml` | Project metadata, optional extras, pytest settings | New |
| `requirements.txt`, `requirements-dev.txt` | PyQt6 only; plus pytest and pytest-qt | New |
| `.env.example` | Template listing every environment variable | New |
| `features/` | PRD and feature manual | Reference |
| `design/` | Design system, HTML template, mockup image | Reference |

"Implemented" means the code is in the tree and was read for this document. Test results are recorded in `PROJECT_JOURNAL.md`.

## Data flow, wired through `Session`

```
AudioSource.read_chunk()        core/audio.py   SoundDeviceAudioSource | FakeAudioSource
  -> Transcriber.transcribe()   core/stt.py     GroqTranscriber        | FakeTranscriber
  -> Advisor.advise()           core/llm.py     GroqAdvisor + context/ | FakeAdvisor
       each cycle run by Session.step()         core/session.py
  -> Store.log_transcript(), log_advice()       core/store.py (SQLite)
  -> SessionBridge signals                      ui/bridge.py
  -> NotchWindow.set_transcript(), apply_advice()   ui/notch.py -> ui/tabs.py labels

NegotiationTab -> quoter.quote(), quoter.negotiate()   (stored by Store.log_quote() on Log Deal / Copy Quote Summary)
NotchWindow.save_deal() -> Store.save_deal()           core/store.py
ui/dashboard.py will read core/store.py                (not built)
```

Every link exists in code. What runs depends on what is available:

| Situation | What `build_session()` returns | What you see |
| :--- | :--- | :--- |
| `GROQ_API_KEY` set, `groq` and `sounddevice` installed | A live `Session`: `SoundDeviceAudioSource`, `GroqTranscriber`, `GroqAdvisor` | `● Idle` until you press **Start Listening**; then live transcript and cues from the microphone |
| Key or either package missing | `Session(store)` with no audio | `● Idle` badge, placeholder text and a disabled Start Listening button; the quoter, levers and deal saving still work |
| Tests | A `Session` built by the test with fakes, driven by `step()` | The same code path, no thread needed |

## How the pieces talk to each other

### One live cycle: audio chunk to label on screen

Nothing is captured at launch. `main()` never starts the session. Pressing `StartListeningBtn` calls `NotchWindow.start_listening()`, which calls `Session.start()`; pressing it again calls `stop_listening()` and `Session.stop(wait=False)`. That returns at once: capture is over, the state is "stopping", and a helper thread releases the microphone, waits for the worker and ends the meeting, after which the state is "stopped".

On the worker thread (`alfred-session`, started by `Session.start()`):

1. `Session._run()` loops over `Session.step()`.
2. `step()` calls `self.audio.read_chunk()`. `None` means nothing is ready; the worker waits 50 ms and tries again.
3. `Session._process(chunk)` calls `self.transcriber.transcribe(chunk)`. An empty result stops the cycle: no row, no callback.
4. The speaker comes from `chunk.source`: `"system"` becomes `"client"`, `"mic"` becomes `"you"`.
5. `Store.log_transcript(speaker, text, meeting_id)` inserts into `transcripts` on the worker thread's own connection.
6. `_emit("transcript", speaker, text)` calls the subscribers.
7. `self.advisor.advise(...)` gets the last 12 lines and returns an `Advice`. `GroqAdvisor` builds it with `parse_advice()` from the model's JSON reply.
8. `Store.log_advice(...)`, then `_emit("advice", advice)`.

Crossing to the GUI thread:

9. The subscribers are `SessionBridge._on_transcript()` and `_on_advice()`. They call `_forward()`, which emits the Qt signals `transcript(str, str)` and `advice(object)`. The bridge lives on the GUI thread, so Qt queues the emission instead of running slots on the worker.

On the GUI thread:

10. `NotchWindow.set_transcript()` calls `CopilotTab.set_transcript()`, which sets the `TranscriptText` label.
11. `NotchWindow.apply_advice()` calls `set_cue()` (`CueText`, `TargetBadge` and the pill's target), `set_leverage()` (`LeverageBadge`, `LeverageText`) and `set_rationale()` (`WhyDetails`).
12. Each setter emits `CopilotTab.content_changed`. `ExpandedView.refresh_size()` measures `content_height()` and emits `request_resize`; `NotchWindow.handle_tab_resize()` animates the window to fit.

If a provider raises, `step()` catches it. `Session._report()` sets the state to `"error"`, emits `error`, then returns to `"listening"`. The bridge turns the exception into text and `NotchWindow._show_session_error()` shows it as a toast. State changes travel the same way to `_show_session_state()`, which updates `ListeningBadge`, the footer, the pill dot and the pill mode text (`PillSub`: `Listening`, `Muted`, `Stopping`, `Error`, `Demo`, or `Live Copilot` when idle or stopped). A 1-second `QTimer` calls `_show_elapsed()`, which writes `session.elapsed` to `TimerLabel`.

### One "save deal" click: button to SQLite row

All on the GUI thread:

1. `SaveDealBtn` (Live copilot tab) or `CommitDealBtn` (Deals tab) emits `clicked`. Both are connected to `NotchWindow.save_deal()` in `_connect_views()`.
2. With no store, `save_deal()` shows the toast "No database connected. Deal not saved." and stops.
3. `DealsTab.read()` reads `DealNameInput`, `DealValueInput` (through `parse_money()`, so `$18,500` and `18500` both work), `DealProbCombo`, `DealStageCombo` and `DealActionInput`. A blank name or a non-numeric value raises `ValueError` with a message for the user, which becomes a toast; nothing is saved.
4. `Store.save_deal(name, value, probability, stage, next_action, meeting_id)` validates again and calls `Store._write()`.
5. `_write()` takes this thread's connection and runs `INSERT INTO deals ...` inside `with conn:`, which commits. It returns the new row id.
6. `NotchWindow` emits `deal_saved(id)` and calls `show_toast("Saved to Deals DB · <name> · <value>")`. The toast hides after 3.2 seconds.

The value field is filled for you. Ticking a lever checkbox runs `NegotiationTab.recalculate()`, which calls `quoter.negotiate()` and emits `negotiation_changed`; `NotchWindow._show_negotiated_value()` copies the current price into `DealValueInput`. `LogDealBtn` does the same and switches to the Deals tab. `LogDealBtn` and `CopyQuoteBtn` also call `NotchWindow._record_quote()`, which writes the current Smart Quoter result with `Store.log_quote()` when a store is connected and at least one service is ticked.

## Ground rules

- **pytest with mocks.** Groq, audio devices and OS-specific calls are always mocked or faked. The suite must pass with no API key, microphone, network or login.
- **Run the full suite after every code change.**
- **Local-first.** SQLite through `core/store.py` is the source of truth. No external database or CRM.
- **macOS and Windows.** Windows-only APIs are guarded with `sys.platform == "win32"` and have fallbacks. They live in `core/platform_support.py` and nowhere else.
- **Mockup palette.** `design/screen.png` sets the look: near-black surfaces, white primary buttons, emerald status accents. Colours are named once in `ui/theme.py`.
- **`core/` never imports PyQt.** `ui/` may import `core`.
- **PyQt6 is the only required runtime dependency.** `keyboard`, `sounddevice` and `groq` are optional and imported inside functions, never at module import time.
- **Inject, do not reach out.** `NotchWindow` receives its store, session, settings and hotkey manager. It does not create them.
- **Secrets come from the environment only.** The Groq key is never logged, never shown by `repr()` and never put in an error message.
- **Transcript and model text is untrusted.** Labels show plain text only (`ui/widgets.py` `label()`), and `core.llm.parse_advice()` limits lengths, list sizes, leverage levels and targets.
- **No capture without an explicit action.** The session starts only from the Start Listening button, never at launch.
- **The UI states only what the code does.** Status and privacy text must match what is captured, where it goes and what is synced.

## How to run it today

Python 3.12 or newer is required (`core/store.py` uses the `autocommit` connection parameter).

```
python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt    # PyQt6, pytest, pytest-qt
.venv/bin/python main.py
```

On Windows the interpreter is `.venv\Scripts\python`. `requirements.txt` alone (PyQt6) is enough to run the app without the tests.

| Start command | Result |
| :--- | :--- |
| `python main.py` | Reads `.env` beside `main.py`, opens the database, builds the session, shows the notch. Capture begins only when you press Start Listening. Without a key the button is disabled and the notch is idle but usable. |
| `python ui/notch.py` | The window alone: no store, no session, mockup demo text, "Deals DB Offline". Good for looking at the UI. |

For a live call, install the optional packages and set a key:

```
.venv/bin/pip install groq sounddevice        # plus `keyboard` on Windows for the global Ctrl+K
cp .env.example .env                          # then fill in GROQ_API_KEY
```

`pyproject.toml` declares the same packages as extras (`ai`, `audio`, `hotkeys`, `live`).

Environment variables, all optional. Real environment values win over `.env`; a blank value means "use the default". A relative path written in `.env` is taken relative to the folder `.env` is in; one set in the real environment is relative to the launch folder.

| Variable | Default | Meaning |
| :--- | :--- | :--- |
| `GROQ_API_KEY` | unset | Groq key for transcription and advice. Unset means no audio leaves the machine. |
| `ALFRED_DB_PATH` | `alfred.db` in the per-user data folder | SQLite file. The folder is `%APPDATA%\ALFRED` on Windows, `~/Library/Application Support/ALFRED` on macOS, `~/.local/share/alfred` elsewhere. |
| `ALFRED_CONTEXT_DIR` | `context/` in the repo | Folder of `*.md` files put into the system prompt. |
| `ALFRED_STT_MODEL` | `whisper-large-v3-turbo` | Groq speech-to-text model. |
| `ALFRED_LLM_MODEL` | `llama-3.3-70b-versatile` | Groq chat model. |
| `ALFRED_CHUNK_SECONDS` | `5` | Seconds of audio per transcription request, 1 to 60. |
| `ALFRED_HIDE_FROM_SCREEN_SHARE` | `1` | Try to hide the notch from screen shares when it is first shown. `1`, `0`, `true` or `false`. Windows only. |

Keys in the notch: `Esc` collapses, `Enter` copies the current cue. On Windows with `keyboard` installed, `Ctrl+K` toggles the notch from any application. There is no quit control in the window yet. Press Ctrl+C in the terminal that started `main.py`: `run_app()` turns it into a normal quit, so the meeting is ended and the database closed.

To run the tests offline:

```
.venv/bin/python -m pytest -q
```

`tests/conftest.py` sets `QT_QPA_PLATFORM=offscreen` if it is not already set, so no display is needed.

## Testing approach

The suite is pytest plus pytest-qt and runs offline. Settings are in `pyproject.toml` (`qt_api = "pyqt6"`, `qt_log_level_fail = "CRITICAL"`, `pythonpath = ["."]`, and `ResourceWarning` treated as an error so a leaked SQLite connection fails a test). The latest result is in `PROJECT_JOURNAL.md`.

| File | What it covers |
| :--- | :--- |
| `tests/conftest.py` | Shared fixtures (below) |
| `tests/fakes.py` | Test doubles for everything outside the process |
| `tests/test_quoter.py` | `quote()` totals and bad inputs; `negotiate()` arithmetic and the floor |
| `tests/test_store.py` | Schema and version, WAL, foreign keys, every read and write method, threads, upgrade of a prototype database, closing |
| `tests/test_config.py` | Defaults, every variable, `.env` parsing, precedence, key never echoed, data folder per platform |
| `tests/test_platform_support.py` | Screen-share call and `HotkeyManager` on `win32`, `darwin` and `linux` |
| `tests/test_providers.py` | Audio, transcription and advice classes, prompt building, `parse_advice()`, key redaction |
| `tests/test_session.py` | `step()` end to end, errors, mute, elapsed time, the worker thread, `build_session()` |
| `tests/test_notch_ui.py` | The window: expand and collapse, tabs, every named widget, every button, quoter, levers, saving deals, session events, screen share, hotkeys, shutdown and quit |
| `tests/test_main.py` | `main()` wiring, cleanup, and a real start-and-quit in a subprocess |
| `tests/test_listening_consent.py` | Capture never starts at launch; the Start Listening button with doubles and with a real session and database |
| `tests/test_review_fixes.py` | The independent review: stop, restart and mute races, quitting while listening, Ctrl+C, bad database paths, malformed model replies, money formats, and tests for 13 seeded bugs the suite had missed |
| `tests/test_nonblocking_stop.py` | Stop Listening returns while a call is in flight or the audio device hangs; "stopping" then "stopped" in order; start refused meanwhile; quitting mid-stop |
| `tests/test_pill_mode_text.py` | The collapsed pill's mode text in every session state, after a meeting, and with no session |
| `tests/test_hardening.py` | The audit fixes: plain-text labels, limits on model output, the client-safe quote summary, the privacy disclosure, private database files, the `.env` location, amount caps, quote logging |

**Offscreen Qt.** `tests/conftest.py` defaults `QT_QPA_PLATFORM` to `offscreen` before anything creates a `QApplication`. No test creates its own application; pytest-qt's `qtbot` and `qapp` own it.

**Fixtures.**

- `hermetic` (automatic for every test): removes `GROQ_API_KEY` and `ALFRED_*` from the environment, points `HOME`, `USERPROFILE` and `APPDATA` at a temp folder, changes into a temp working directory, makes `import groq`, `import sounddevice` and `import keyboard` fail, blocks socket connections, and fails the test if a thread is left running.
- `store`, `make_store`, `db_path`: a real `Store` on a file under `tmp_path`, closed after the test.
- `fake_store`, `fake_session`, `fake_hotkeys`: recording doubles from `tests/fakes.py`.
- `capture`: replaces `set_capture_excluded()` with a `CaptureRecorder` that refuses by default, as macOS does.
- `notch`, `make_notch`, `wired_notch`: a shown `NotchWindow` registered with `qtbot.addWidget()`, standalone or with the three doubles injected.

**What is faked, and why.**

| Outside thing | Double | Reason |
| :--- | :--- | :--- |
| Groq API | `FakeGroqClient` injected as `client`, or `fake_groq_module()` placed in `sys.modules` | No key, no network, and the request can be inspected |
| Audio device | `fake_sounddevice_module()`; `RecordingAudio` or `core.audio.FakeAudioSource` for the session | No microphone |
| Speech-to-text and advice | `ScriptedTranscriber`, `ScriptedAdvisor`, or the `core` fakes | Fixed lines, and errors on demand |
| `ctypes.windll` | `FakeWindll` | `SetWindowDisplayAffinity` does not exist off Windows |
| `keyboard` package | `FakeKeyboard` | Global hooks must not be installed on the test machine |
| `sys.platform` | `monkeypatch.setattr(sys, "platform", ...)` | Runs the Windows and non-Windows branches on any machine |
| Store and session, in UI tests | `FakeStore`, `FakeSession` | UI tests check the calls the window makes; a few use a real `Store` |
| The Qt event loop, for start-up tests | `run_python()` starts a fresh interpreter that quits by itself | A crash on quit kills its own process, not the test run |

**Habits the UI tests follow.**

- Look widgets up by object name with `findChild`, not by attribute.
- Use `button.click()` when geometry is not the point. Before a real `qtbot.mouseClick`, wait for the animation with `qtbot.waitUntil(...)`.
- Wait on signals with `qtbot.waitSignal(...)`; never sleep.
- Check `isHidden()` for widgets that start hidden. `isVisible()` is also false for anything on a page that is not showing.
- Drive the session with `step()` or `FakeSession.emit()`. Tests that do use a worker thread wait for it to finish.

**Still manual.** These cannot be checked offscreen or with doubles:

| Check | Where |
| :--- | :--- |
| The notch is really absent from a screen share when hidden | Windows, in Meet, Zoom and Teams |
| Global `Ctrl+K` toggles the notch from another application | Windows with `keyboard` installed |
| The Privacy tab says hiding is unavailable, and nothing crashes | macOS |
| Real microphone capture, and a loopback device for the client's side | Windows and macOS |
| A live call against Groq with a real key: latency, model IDs, advice quality | Either |
| Top-centre placement, always-on-top, focus, multi-monitor and high-DPI | Both |
| Look against `design/screen.png` | Both |

## Researched practices (2026-11-26)

Sources: pytest-qt docs, Python `sqlite3` docs and sqlite.org, read through the Context7 documentation server. Everything marked "verified" was also run locally on Python 3.15.2, SQLite 3.54.1, PyQt6 6.12.1, pytest 9.2.0 and pytest-qt 4.5.0 on macOS.

### Headless PyQt6 testing with pytest-qt

Configuration:

```ini
# pytest.ini (or [tool.pytest.ini_options])
[pytest]
qt_api = pyqt6
qt_log_level_fail = CRITICAL
```

```python
# tests/conftest.py, before anything creates a QApplication
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
```

Rules:

- **Never create a `QApplication` in tests.** Use the `qtbot` fixture (or `qapp`); pytest-qt owns the single app instance.
- **Register every top-level widget** with `qtbot.addWidget(w)` so it is closed and deleted after the test.
- **Wait on signals, never sleep.** `with qtbot.waitSignal(sig, timeout=...) as blocker:` then check `blocker.args`. Use `check_params_cb` to match arguments, `waitSignals([...], order="strict")` for sequences, and `assertNotEmitted(sig, wait=...)` for the negative case. `timeout=0` means the signal must fire inside the block.
- **Poll state with `qtbot.waitUntil(lambda: ...)`** for anything animated or asynchronous.
- **Wait for animations before simulated mouse clicks** (verified). A `qtbot.mouseClick` on a tab button during the notch's expand animation misses, because the window is still pill-sized. Wait until `anim.state()` is `Stopped`, or call `button.click()` when geometry is not what the test is about.
- **Exceptions in slots fail the test** (verified). pytest-qt reports "Exceptions caught in Qt event loop" instead of letting PyQt6 abort. This is how the quit crash will be caught. Use `@pytest.mark.qt_no_exception_capture` only when a test needs the raw behavior.
- **Worker threads:** start them inside `waitSignal`, and always `wait()` them before the test ends.
- **Modal dialogs and OS calls:** replace with `monkeypatch.setattr(...)` (verified for `hide_from_screen_share`). The same pattern covers Groq and audio devices.
- **Offscreen limits:** there is no window manager, so focus, raise, real screen geometry and screen-capture exclusion cannot be tested; those stay manual. Offscreen also prints "This plugin does not support raise()" as a Qt warning, which is why the fail level is `CRITICAL` and not `WARNING`.
- **CI:** macOS and Windows runners work with the offscreen platform alone. Linux runners need Xvfb plus the xcb system packages if a real platform is ever required; the `pytest-xvfb` plugin manages that.

### SQLite connection handling

- **One connection per thread** (verified). `check_same_thread=True` is the default, and using a connection from another thread raises `ProgrammingError`. `sqlite3.threadsafety` is 3 here, so sharing with `check_same_thread=False` is possible, but the Python docs then make serializing writes your job. Per-thread connections are simpler; four threads writing 200 rows each in WAL mode lost nothing.
- **Choose the transaction mode explicitly.** The default is still legacy mode in Python 3.15, and the docs say it will change to `autocommit=False` in a future release. The docs recommend `autocommit=False`.
- **Set PRAGMAs in autocommit mode** (verified). With `autocommit=False` a transaction is open from the moment of connecting, so `PRAGMA journal_mode=WAL` raises `OperationalError` and `PRAGMA foreign_keys=ON` is silently ignored. Open with `autocommit=True`, run the PRAGMAs, then set `conn.autocommit = False`.
- **`executescript` needs a commit under `autocommit=False`** (verified). The schema in `core/store.py` would be silently lost without one.
- **`with conn:` commits or rolls back; it does not close.** Wrap each write in it, and close with `contextlib.closing` or an explicit `close()`. Since Python 3.13 an unclosed connection emits `ResourceWarning`.
- **WAL mode** lets the dashboard read while the notch writes. It persists in the database file, allows one writer at a time, adds `-wal` and `-shm` files beside the database, and must not be used on a network drive. Keep the database in a local per-user data folder on both platforms.
- **Lock waits:** the `timeout` argument of `connect()` sets SQLite's busy timeout (`timeout=7` gives `busy_timeout=7000`). Use `BEGIN IMMEDIATE` for a transaction that reads and then writes, so it cannot fail halfway.
- **Foreign keys are off by default on every connection.** Turn them on each time one is opened.
- **Paths:** build them with `pathlib`, never string concatenation, so they work on Windows and macOS.
- **Tests:** give each test its own database file under `tmp_path`. A `:memory:` database is private to one connection, so it cannot exercise the multi-thread path.

### Packaging for macOS and Windows: PyInstaller or Nuitka

Researched 2026-11-26 from the tools' own docs and PyPI, Riverbank's licence pages, and Apple's and Microsoft's signing docs. Nothing was built, so every command below is untested.

| | PyInstaller 6.22 | Nuitka 4.x |
| :--- | :--- | :--- |
| How it works | Bundles the interpreter, your `.py` files and libraries | Compiles Python to C, then bundles; needs a C compiler (on Windows with Python 3.13+, Visual Studio 2022 rather than MinGW64) |
| Python versions | 3.8 to 3.15 | 3.4 to 3.15 |
| PyQt6 | Supported out of the box | Plugin exists, but warns that PyQt6 support is imperfect and recommends PySide6; its macOS status is unclear |
| `sounddevice` (PortAudio) | Has a community hook that collects it | No statement found |
| Tool licence | GPL v2+ with an exception: your app can carry any licence | AGPL v3 with a runtime exception (no longer Apache 2.0) |
| Cross-compiling | No | No |

- **Recommendation: PyInstaller, one-folder mode.** It supports PyQt6 first-class and needs no compiler. Revisit Nuitka only after a move to PySide6.
- **Build on each OS.** Neither tool can make a Windows build on a Mac or the reverse, so Windows needs its own machine or CI runner. On macOS, plan separate arm64 and x86_64 builds: a universal build needs every library to be universal, and the PyQt6 wheels are per-architecture.
- **One-folder, not one-file.** One-file unpacks to a temp folder on every start, and PyInstaller's docs call one-file `.app` bundles "not recommended".
- **PyQt6's licence is the real constraint.** PyQt6 is GPL v3 or a paid Riverbank licence, with no LGPL option. A distributed ALFRED build must be GPL-compatible or use a commercial licence. PySide6 is LGPL. **Decided 2026-11-26: keep PyQt6 and distribute ALFRED under GPL v3.** Anyone who receives a build must be able to get the source, and bundled dependencies must have GPL v3-compatible licences.
- **macOS needs signing and notarization** to open without a warning: a Developer ID certificate, hardened runtime, then `notarytool` and `stapler`. For the microphone, the app needs `NSMicrophoneUsageDescription` in `Info.plist` and the `com.apple.security.device.audio-input` entitlement.
- **Windows shows a SmartScreen warning for unsigned files.** Signing certificates build reputation over time; none removes the warning immediately. Wrap the folder in an installer (Inno Setup or NSIS).
- **Writable data stays outside the bundle.** The database already lives in the per-user data folder. `context/` is found through `__file__` and can be bundled as data. `.env` must not be bundled, because it holds the API key; a packaged build should read it from the per-user data folder, which needs a small change to `main.py`.
- **`keyboard` is imported by name at run time**, so the Windows build must list it as a hidden import.
- **No published numbers compare the two** on build time, size or start-up speed, and neither vendor documents that its output avoids antivirus false positives.

```
# macOS (set the microphone usage text in the .spec file's BUNDLE(info_plist=...))
pyinstaller --windowed --name ALFRED --add-data "context:context" main.py

# Windows
pyinstaller --windowed --name ALFRED --add-data "context:context" --hidden-import keyboard main.py
```

Sources: [PyInstaller on PyPI](https://pypi.org/project/pyinstaller/), [PyInstaller usage](https://pyinstaller.org/en/stable/usage.html) and [run-time information](https://pyinstaller.org/en/stable/runtime-information.html), [Nuitka on PyPI](https://pypi.org/project/Nuitka/), [Nuitka user manual](https://nuitka.net/user-documentation/user-manual.html), [Riverbank licence FAQ](https://www.riverbankcomputing.com/commercial/license-faq), [Apple: notarizing macOS software](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution), [Microsoft: SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).

## Lessons so far

1. **A Qt signal with no arguments must not be connected to a handler that needs one.** The prototype's `app.aboutToQuit.connect(notch.closeEvent)` raised `TypeError` at quit, and PyQt6 turns an unhandled exception in a slot into a process abort.
2. **A crash in PyQt6 can swallow your output.** The abort happens before buffered `print` output is flushed. Run with `python -u` when debugging.
3. **`try/except: pass` is not a platform guard.** The prototype notch ran on macOS only because Windows calls failed silently. That also hid real failures on Windows, such as screen-share hiding not taking effect. Check `sys.platform` explicitly and report failures.
4. **A button that is drawn is not a button that works.** Four buttons in the prototype notch had no handler. Tests now assert that every button is connected (`test_every_button_has_a_handler`).
5. **Specs can disagree with each other.** The PRD, manual, design system and mockup conflicted on platform, colors and database. Settle conflicts in writing before building (see the end of `TODO_CHECKLIST.md`).
6. **Hard-coded sizes drift from content.** The prototype's per-tab window heights were estimates. The window is now sized from the layout (`ExpandedView.content_height()`).
7. **Agree interfaces in writing before splitting work.** Phase 2 had code, tests and docs written at the same time by five agents. That only works because one contract fixed every module's names, signatures and widget object names first.
8. **One owner per file in a shared tree.** Disjoint ownership means no merge conflicts and no lost edits. If you need a change in someone else's file, ask for it; do not make it.
9. **A plan is not a result.** The contract says what was to be built. Docs and checklists should state only what was read in the tree or seen in a test run.
10. **Inject dependencies so the UI can be tested without services.** `NotchWindow(store, session, settings, hotkeys)` takes everything it talks to. Tests pass a temp-file `Store` and fakes; with nothing passed the window still runs.
11. **A guard is a platform check plus a truthful return value.** `set_capture_excluded()` checks `sys.platform`, returns `True` only when the system call reported success, and the UI shows that result. Swallowing the exception was the bug, not the fix.
12. **Remove only what you added.** `keyboard.unhook_all()` clears every hook in the process. `HotkeyManager.unregister_all()` removes only its own.
13. **SQLite: PRAGMAs first, in autocommit mode, then switch transaction mode.** Under `autocommit=False`, `journal_mode=WAL` raises and `foreign_keys=ON` is silently ignored. The silent one is the dangerous one, so `tests/test_store.py` checks that WAL is active and that foreign keys are really enforced, on a second thread's connection too.
14. **SQLite: one connection per thread, and closing is your job.** `with conn:` ends a transaction, not a connection.
15. **Keep Qt out of the logic.** `core/session.py` uses plain callbacks, so it runs in a test with no event loop. One small class, `SessionBridge`, is where callbacks from the session's worker thread become Qt signals.
16. **Give shutdown its own method.** `shutdown()` takes no arguments and can run twice. `aboutToQuit`, `closeEvent` and tests all call the same code. This is the general form of lesson 1.
17. **Simulated clicks need a settled window.** A `qtbot.mouseClick` during the expand animation misses. Wait for the animation to stop, or call `button.click()` when geometry is not the point of the test.
18. **Assert `isHidden()`, not `isVisible()`, for children of hidden parents.** `isVisible()` is false for every widget on a page or window that is not showing, so `not isVisible()` passes for the wrong reason. `isHidden()` reports the widget's own flag. The UI tests use it for `WhyDetails`, `MarginWarning` and `ToastLabel`.
19. **Optional means the app starts without it.** `groq`, `sounddevice` and `keyboard` are imported inside functions, and a missing one leads to an idle session or a `False` return. The `hermetic` fixture makes those imports fail in every test, so the suite always exercises the path without them.
20. **Keep secrets out of every string.** Masking the key in `repr()` is not enough. Error messages must not echo values, and exceptions from an SDK are scrubbed before they are re-raised.
21. **Treat model and transcript text as hostile input to the UI.** A `QLabel` auto-detects HTML, so one label factory forces plain text for all of them, and `parse_advice()` bounds every field. The test walks every label in the window rather than a hand-picked list.
22. **Text made for a client must not carry internal numbers.** "Copy Quote Summary" included the floor and the concession until the audit. Anything that goes to the clipboard is reviewed as if the client will read it.
23. **Interface text is a claim.** "Mic + system", "[Sync]" and "encrypted model inference" came from the mockup, not from the code. Copy the mockup's look, not its promises.
24. **An auditor who may not edit other people's files needs a combine step.** The security agent found thirteen issues, all in files it did not own. Planning one owner to apply cross-file fixes, with a test for each, is part of splitting work.
25. **File permissions are part of local-first.** The database holds client conversations and prices. Creating it 0600 inside a 0700 folder costs two lines; SQLite gives the `-wal` and `-shm` files the same mode.
26. **Passing tests do not prove the tests can fail.** The testing agent reported seeding eleven bugs into a scratch copy and catching them all. An independent reviewer then seeded 25, and 13 survived the 557 green tests, among them removing the audio stop from mute. Seed bugs more than once, and have someone other than the tests' author do it.
27. **Consent is a code path, not a notice.** A disclosure line does not stop a microphone. Capture now has exactly one entry point, `NotchWindow.start_listening()`, and a test proves `main()` never calls `Session.start()`.
28. **Have someone who did not write the code review it.** After 557 passing tests, a reviewer with no knowledge of how the code was built found seven real bugs in a single pass. Most were about timing and endings, which the builders had not thought to test.
29. **Test the endings, not only the happy path.** The bugs were in what happens after Stop, on restart, on Ctrl+C and on quitting mid-call. A late result from a stopped meeting must be dropped; `Session` now compares each result's run token with the current one.
30. **A deleted Qt object raises on attribute access, not only on use.** `SessionBridge` guarded `signal.emit()` but looked the signal up before the guard, so quitting while listening logged tracebacks. Do the lookup inside the `try`.
31. **Ctrl+C is a quit path too.** `KeyboardInterrupt` raised inside a Qt slot aborts the process and skips all clean-up. Install a `SIGINT` handler that calls `app.quit()`, and remember it only runs when Python gets control, so something must tick.
32. **Parse money with `Decimal`, not `float`.** `round()` on a float rounds halves to even ($2.50 became $2), and a loose pattern accepted `1,,2`.
33. **Never wait for another thread on the GUI thread.** `Session.stop()` joined the worker, so a slow network call froze the window for up to 5 seconds. The fix is a flag set at once, the slow part on a helper thread, and an honest in-between state ("stopping") that the UI shows and that refuses a new start.
34. **Record what the user asked for at the moment they ask.** Stop takes effect on the click: the running flag is cleared and the elapsed time frozen before the call returns. Only the clean-up is deferred.
35. **Events from two threads need an order.** Without a lock around "set the state and announce it", the helper's "stopped" could overtake "stopping" and leave the button disabled for good. The test that runs an instant stop 20 times exists for that.
36. **Anchor a relative path to the file it is written in.** A path in `.env` meant a different database from each launch folder. Paths from a config file belong to that file's folder; paths from the environment belong to the shell's.
37. **Check the licence of what you bundle before choosing a packager.** The packaging question turned out to hinge less on PyInstaller versus Nuitka than on PyQt6 being GPL v3 or commercial.
38. **Take down what you schedule.** A trial routine ran the suite every 2 minutes and logged the result. It proved the idea in two runs and was then deleted together with its script and log. A recurring job with no owner keeps running and keeps costing; hosted CI on both operating systems is the lasting answer.
39. **Give a widget a name on `self` if it will ever change.** The pill's mode label was built inline in a tuple, so no code could update it. Once it was `sub_label`, following the session was one more line in `_show_session_state()`, the single place every state-dependent widget is set.
40. **A reviewer who did not write the change finds the path the author skipped.** The first tests drove the pill only through a session; the review pointed at mute with no session attached, which takes a different route to the same method.
41. **Point `TMPDIR` at a folder that exists.** `TMPDIR="$PWD/.pytest_cache/tmp"` keeps pytest's temp folders inside the repo, but Python skips a `TMPDIR` that is missing and quietly uses the system temp folder, so create it first.
