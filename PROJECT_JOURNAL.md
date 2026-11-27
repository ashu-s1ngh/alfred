# ALFRED — Project Journal

A dated log of what was done and decided, newest entry first. Open work lives in `TODO_CHECKLIST.md`; explanations and lessons live in `PROJECT_WALKTHROUGH_AND_LESSONS.md`.

## 2026-11-27 — Audit against the official Python, Qt and SQLite documentation

`core/` and `ui/` were read against the current official documentation and the checklist, looking for real bugs, leaks and small gaps. Four things were fixed, each with a test that fails on the old code. Sources read: [sqlite.org WAL](https://www.sqlite.org/wal.html), Python 3.15 [`sqlite3`](https://docs.python.org/3/library/sqlite3.html) and [`signal`](https://docs.python.org/3/library/signal.html), Qt 6.12 [Threads and QObjects](https://doc.qt.io/qt-6/threads-qobject.html) and [QGuiApplication](https://doc.qt.io/qt-6/qguiapplication.html), PyQt6 6.12 [signals and slots](https://www.riverbankcomputing.com/static/Docs/PyQt6/signals_slots.html) and [things to be aware of](https://www.riverbankcomputing.com/static/Docs/PyQt6/gotchas.html), and Riverbank's note on [unhandled Python exceptions](https://www.riverbankcomputing.com/static/Docs/PyQt5/incompatibilities.html).

| Finding | What the documentation says | Fix |
| :--- | :--- | :--- |
| An exception escaping any Qt slot aborted the process (exit 134 in a probe), skipping the end of the meeting and the database close. | PyQt calls `qFatal()` on an unhandled Python exception unless `sys.excepthook` has been replaced. | `run_app()` installs `NotchWindow.report_unhandled` for the life of the event loop: it logs the traceback and shows a toast with the error type only. The previous hook is restored afterwards. |
| Ctrl+C did nothing in the UI-only preview until another event woke Python (3.0 s in a probe, the length of its safety timer). | Python runs a signal handler only between bytecodes; the C-level handler just sets a flag. Qt's event loop is C++. | A 200 ms no-op `QTimer` in `run_app()` (`SIGNAL_POLL_MS`). The real preview now quits 0.14 s after SIGINT. Closes the open §1.1 item. |
| `NotchWindow()` raised `AttributeError` when no screen was attached; it happened in this session on the native platform. | `QGuiApplication::primaryScreen()` is a pointer and was `None` here. | `_target_rect()` keeps the window's position and only applies the size when there is no screen. |
| The worker thread and the GUI thread each write through their own connection, the pattern of SQLite's WAL-reset bug. | Fixed in SQLite 3.51.3 (backports 3.44.6, 3.50.7); needs two connections that write or checkpoint at the same instant. | `Store._write_lock` lets one thread write at a time; reads are not blocked. A packaging item asks for a fixed SQLite, since the lock cannot cover a second process. |

- **Checked and left as it is.** WAL plus `foreign_keys=ON` set on every connection in autocommit mode, then `autocommit=False` (the value the Python docs recommend); a rollback after every read so no snapshot is pinned and checkpoints are not starved; `synchronous` left at FULL for durability; one connection per thread, all closed by `Store.close()`; session callbacks reaching widgets only through queued signals in `ui/bridge.py`; every `QObject` created after the `QApplication`; clean-up on `aboutToQuit`; 30-second timeouts on both Groq clients.
- **Trade-offs.** The wake-up timer costs five tiny wake-ups a second; `signal.set_wakeup_fd()` with a socket notifier would cost none but needs a socket pair on Windows. The writer lock makes a second writer wait in Python instead of in SQLite's busy handler, with the same result. The exception hook keeps the app running after an unknown error, which is right during a live call but means the log, not a crash, is where the error shows.
- **Scheduled check.** At the owner's request an hourly Ink routine (at minute 7) runs `TMPDIR="$PWD/.pytest_cache/tmp" ./.venv/bin/pytest tests/test_best_practice_audit.py -q`. It was set to stay silent when the tests pass and report failures only; the run by hand passed (5 tests, 0.77 s). The routine was deleted later the same day, before its first scheduled run, and the routine list was confirmed empty for this chat and for the account. The full suite then passed once more (652 tests).
- **Found, not fixed.** The Groq clients are never closed explicitly (one per provider, released at exit); now a checklist item. This machine's SQLite is 3.54.1, so the WAL-reset bug could not occur here either way.

### Tests

5 new tests in `tests/test_best_practice_audit.py`: the window with no screen, Ctrl+C sent from outside a Qt slot, a failing slot under `run_app()`, the toast text of the hook, and a second writer waiting for the lock while a read goes through. All 5 fail with `ui/notch.py` and `core/store.py` reverted.

**Suite: 652 passed, 0 failed, 0 skipped** in about 5.7 seconds, offline (`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen ./.venv/bin/python -m pytest -q`).

### Status at the end of the session

- **Not committed:** the toggle shortcut and this audit (`ui/notch.py`, `core/store.py`, `tests/test_notch_ui.py`, `tests/test_best_practice_audit.py` and the three living files).
- **Not verified:** anything on Windows or on a real display. The audit read `core/` and `ui/` once; it is not a proof that nothing else is wrong.

## 2026-11-27 — In-window toggle shortcut, ⌘K on macOS (checklist §2.10)

One checklist item. Until now the only keyboard toggle was the system-wide `Ctrl+K`, which needs the `keyboard` library and exists on Windows only, so on macOS the notch could be opened with the mouse alone. Work ran from a fresh `.venv` in the repo root of the `a.l.f.r.e.d-next` checkout (Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0).

| Before | After |
| :--- | :--- |
| No keyboard toggle on macOS, or on Windows without `keyboard`. | `NotchWindow.shortcut_toggle`, a window-level `QShortcut` on `TOGGLE_SHORTCUT = "Ctrl+K"`, calls `toggle_expand()`. Qt maps Ctrl to the Command key on macOS, so the same line is `⌘K` there. |
| The result of `hotkeys.register()` was ignored. | When the system-wide hotkey registers, the window shortcut is disabled; otherwise it stays on. Exactly one of the two is live. |
| `keyPressEvent` handled Esc and Enter for a window that is not active. | It also handles the toggle key, under the same conditions as the shortcut (enabled, not an auto-repeat). |
| Nothing on screen named the key. | The pill's tooltip reads `Expand (⌘K)` on macOS and `Expand (Ctrl+K)` elsewhere, from `QKeySequence.toString(NativeText)`. |

- **Decision: one key sequence, no platform branch.** `QKeySequence("Ctrl+K")` already means `⌘K` on macOS. A `sys.platform == "darwin"` branch with `MetaModifier` would have bound the physical Control key instead, the opposite of the decision on record (Ctrl+K, ⌘K on macOS).
- **Decision: the window shortcut gives way to the global hotkey.** `keyboard.add_hotkey()` does not swallow the key by default, so on Windows the focused notch would get both the global callback and the window shortcut, and two toggles cancel out. The alternative, enabling the shortcut only on macOS, would have left Windows without `keyboard` with no toggle.
- **Decision: no auto-repeat.** Holding the keys must not open and close the notch several times a second.
- **Trade-off accepted.** A window shortcut fires only while the notch is the active window, so `⌘K` does not summon it from another application. A system-wide macOS hotkey needs a native API and is now its own checklist item. The footer hint stays `Esc to collapse`, as in the Mockup; the key is named in the pill's tooltip instead.
- **Known and left alone.** In a focused text field on Linux, Ctrl+K is the field's "delete to end of line", so the field keeps it; macOS and Windows are not affected and Linux is not a target. The checklist item "Handle a failed hotkey registration" stays open: the fallback now exists, but the user is still not told.

### Tests

9 new tests in `tests/test_notch_ui.py` (section "in-window toggle shortcut"): the key sequence and tooltip, the shortcut's `activated` signal, a real key press through `QTest.keyClick`, three other K combinations that must do nothing (plain K, physical Control on macOS, Ctrl+Shift+K), an auto-repeat press, and the shortcut being off with a registered global hotkey and on when registration fails. With the code change reverted, the 5 positive tests fail and the 4 "does nothing" tests pass, as expected.

**Suite: 647 passed, 0 failed, 0 skipped** in about 4.9 seconds, offline (`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen ./.venv/bin/python -m pytest -q`).

### Status at the end of the session

- **Committed:** everything up to the pill mode text, as `16f2d78` on `main`.
- **Not committed:** this change (`ui/notch.py`, `tests/test_notch_ui.py` and the three living files).
- **Not verified:** a real `⌘K` press on a Mac display. The session had no display (`QApplication.primaryScreen()` returned `None` on the native platform), so only the offscreen platform was exercised. Nothing was run on Windows.

## 2026-11-26 — Pill mode text follows the session (checklist §1.1)

One checklist item, chosen as the smallest of three candidates, done with tests and an independent review. Work ran from a `.venv` inside the repo root (Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0).

| Before | After |
| :--- | :--- |
| The collapsed pill always read `Live Copilot`; the label was created inline and nothing could reach it. | `CollapsedView.sub_label` (`PillSub`) is set by `show_mode()`, called from `NotchWindow._show_session_state()` next to `show_tone()`. |
| Only the dot colour and the target followed the session. | `PILL_MODES` in `ui/notch.py` gives `Listening`, `Muted`, `Stopping`, `Error` and `Demo`; idle, stopped and unknown states show `Live Copilot`. |

- **Review.** A separate reviewer traced every caller of `_show_session_state()`, the layout, the threads and the specs in `features/` and `design/`, and asked for no code fix. It found one untested path, mute with no session attached, which now has a test.
- **Known and left alone.** The `Target` badge sits after the mode text, so it moves left by up to 35px with shorter text; nothing clips. A recoverable error returns to "listening" at once, so `Error` stays on the pill only when the session stays in error. An older queued state from the worker can still land after a newer one set on the GUI thread; that predates this change and affects the badge and footer too.
- **Scheduled check.** At the owner's request an hourly routine ran `tests/test_pill_mode_text.py`. It was deleted the same day, and the routine list is empty.

### Tests

10 new tests in `tests/test_pill_mode_text.py`: each state through `fake_session.emit("state", …)`, the reset to `Live Copilot` after a meeting, `Demo` with no session, and mute without a session. Temp folders stay inside the repo with `TMPDIR="$PWD/.pytest_cache/tmp"`.

**Suite: 638 passed, 0 failed, 0 skipped** in about 4.6 seconds, offline (`TMPDIR="$PWD/.pytest_cache/tmp" ./.venv/bin/pytest -q`).

### Status at the end of the session

- **Committed:** the phase 4 tree, as `c37c6be` on `main`.
- **Not committed:** this change (`ui/notch.py`, `tests/test_pill_mode_text.py` and the three living files).

## 2026-11-26 — Phase 4: non-blocking Stop, `.env` paths, quote de-duplication, packaging research

Three items left open by phase 3 were approved by the owner and done, each with tests. A packaging comparison was researched; nothing was built.

### Stop Listening no longer blocks the window

| Before | After |
| :--- | :--- |
| `NotchWindow.stop_listening()` called `Session.stop()`, which stopped the audio device, joined the worker thread (up to 5 seconds while a Groq call was in flight) and wrote the meeting's end, all on the GUI thread | It calls `Session.stop(wait=False)`, which returns at once |
| The window froze until the join finished | A helper thread (`alfred-session-stop`) releases the device, waits for the worker and ends the meeting row; the session is in a new "stopping" state until then |
| | The button reads "Stopping…" and is disabled, the badge reads "● Stopping", and "stopped" arrives through the bridge like any other state |

Decisions:

- **Nothing more is captured or stored from the click.** `stop()` clears the running flag and freezes the elapsed time before it returns, so a result that arrives afterwards is dropped exactly as before. The device itself is released first thing on the helper thread.
- **`start()` raises `RuntimeError` while a stop is under way** rather than waiting. Both would share the one audio device, and a silent wait would bring the freeze back. `start_listening()` checks for "stopping" first and shows a toast.
- **`stop()` with no argument still waits**, and also waits for a stop already under way. `main()` uses it on quit, so the meeting is ended before the database closes.
- **State changes are delivered in order.** A lock is held while a state is set and announced, so "stopping" always reaches subscribers before the helper's "stopped", and an "error" from the worker cannot land after "stopping".
- **The footer says "● Mic: Stopping"**, not "Off", until the device is actually released.

Remaining limit: quitting while a call is in flight keeps the process alive for up to 5 seconds after the window has closed. A late failure after Stop still shows a toast.

### Relative paths in `.env`

A relative `ALFRED_DB_PATH` or `ALFRED_CONTEXT_DIR` written in the env file is now joined to that file's folder, so `ALFRED_DB_PATH=data/alfred.db` means the same database wherever the app is launched from. Absolute and `~` paths are unchanged. A relative value from the real environment is left as written, relative to the launch folder, as a shell would treat it. A symlinked env file anchors to the folder the link is in. `.env.example` says so.

### Repeated services in `quote()`

A service named more than once is charged once. Unknown names are still rejected first. The UI could not produce a repeat (the services are checkboxes), so no visible behaviour changed.

### Packaging research

PyInstaller and Nuitka were compared from their own documentation, PyPI, and Apple's and Microsoft's signing pages. The summary and sources are in `PROJECT_WALKTHROUGH_AND_LESSONS.md`. Outcome: PyInstaller in one-folder mode, built separately on each OS. Three things it turned up need the owner: PyQt6's licence (GPL v3 or commercial) constrains how a build may be distributed, a packaged app should not read `.env` from beside its code, and neither tool cross-compiles, so a Windows build needs a Windows machine or CI runner.

### Licence decision

The owner chose to **keep PyQt6 and distribute ALFRED under GPL v3**. A Riverbank commercial licence and a move to PySide6 were the alternatives. It is recorded under the standing decisions in `TODO_CHECKLIST.md`. Not done yet: the `LICENSE` file, the licence field in `pyproject.toml`, and a check that every bundled dependency is GPL v3-compatible.

### Scheduled test watch (trial, removed)

At the owner's request a helper script, `scripts/ci_watch.sh`, ran the full suite and appended one PASS or FAIL line to `ci_watch.log`, and an Ink routine ran it every 2 minutes. The script was first checked by hand against a throwaway log: PASS on the green suite, and FAIL with the test named when a deliberately failing test was added (and removed again). The routine then ran twice on schedule:

```
2026-11-26T12:12:10-0800 PASS exit=0 628 passed in 4.59s
2026-11-26T12:14:10-0800 PASS exit=0 628 passed in 4.58s
```

The owner then asked for it to be taken down. The routine was deleted (the routine list is empty), and the script, its `scripts/` folder and the log were removed, so nothing runs in the background. Real CI on macOS and Windows runners is still an open item.

### Tests

23 new tests: 13 in `tests/test_nonblocking_stop.py`, 7 for `.env` paths in `tests/test_config.py`, 1 in `tests/test_main.py` and 2 in `tests/test_quoter.py`. Four existing tests that asserted "stopped" immediately after a click now wait for it, and the `FakeSession` double's `stop()` gained the `wait` argument. Each change was removed in turn to confirm a test fails without it, and the thread tests were run 25 times in a row without a failure.

**Suite: 628 passed, 0 failed, 0 skipped** in about 4.7 seconds, offline, same environment as before.

### Status at the end of the session

- **Code:** the notch app is wired end to end (settings, SQLite store, session, UI); Stop Listening is non-blocking; `.env` paths are anchored; `quote()` de-duplicates services.
- **Tests:** 628 passing, offline, on macOS with the offscreen Qt platform.
- **Decisions on record:** pytest with everything external mocked; local-first SQLite; macOS and Windows; mockup palette; capture only from Start Listening; hidden from screen shares by default on Windows; GPL v3 with PyQt6.
- **Not verified:** anything on real Windows, a real microphone, real Groq calls, and any packaged build.
- **Not committed:** everything since `c88a452` is in the working tree only.
- **Next, in the order the checklist suggests:** commit; add the GPL v3 `LICENSE`; a manual run with a real key and microphone; a Windows check of screen-share hiding and the hotkey; CI; the PyInstaller build; the dashboard.

## 2026-11-26 — Phase 3: owner decisions and independent review

### Owner decisions

- **Explicit Start Listening.** Audio capture must not begin until the user asks for it.
- **Screen shares.** The notch stays hidden from screen shares by default on Windows (`ALFRED_HIDE_FROM_SCREEN_SHARE=1`).
- **Context7.** The unused documentation MCP server entry was removed from the Ink account. It never connected.

### Start Listening

| Before | After |
| :--- | :--- |
| `main()` called `session.start()` at launch whenever the session had an audio source | `main()` never starts the session |
| No way to start or stop a meeting from the UI | `StartListeningBtn` on the Live copilot tab calls `NotchWindow.start_listening()` / `stop_listening()`; it reads "Start Listening" or "Stop Listening" from the session state |
| Nothing said what pressing start would do | The button's tooltip says that microphone audio, the transcript and context files go to Groq |
| | With no audio source (no key or packages) the button is disabled and says why; `start_listening()` refuses and shows a toast |

Stopping ends the meeting row; starting again creates a new meeting. A failing `start()` or `stop()` is logged and shown as a toast. Covered by `tests/test_listening_consent.py` (11 tests), including one with a real `Session` and database that shows no meeting row, no audio start and no transcript exist before the button is pressed.

Suite after this change: 557 passed.

### Independent review

A second agent on a different model (Opus 5.5), with no knowledge of how the code was written, cross-checked the changed files and the 557 tests against `TODO_CHECKLIST.md` and the `features/` specs. It was told to distrust the passing suite, fix only what was validly wrong, and add a test for each fix. The coordinator then read every change, re-ran the suite and dealt with what the reviewer had found but left alone.

Bugs the reviewer fixed (tests in `tests/test_review_fixes.py`):

| Bug | Where | Fix |
| :--- | :--- | :--- |
| A call that failed after Stop moved the session from "stopped" to "error"; the button then read "Stop Listening" and did nothing, so listening could never be started again | `Session._report()` | The state changes to "error" only while the session is running |
| A chunk transcribed during Stop and restart was saved into the new meeting | `Session.step()` / `_process()` | Each cycle carries the stop event of its own run and drops its result if that run has ended |
| Quitting while listening logged two tracebacks | `SessionBridge._forward()` | The signal lookup moved inside the guard that handles a deleted Qt object |
| Mute pressed before Start Listening was not shown and could not be undone; listening then began muted | `NotchWindow._show_session_state()` | The mute button also follows `session.muted` |
| Ctrl+C in the terminal aborted the process (exit code -6), leaving the meeting open and the store unclosed | `run_app()` | A `SIGINT` handler quits through Qt and the previous handler is restored afterwards |
| A database path that is a folder, read-only, not SQLite or from a newer version gave a traceback | `main.main()` | One line on stderr and exit code 2 |
| Text containing `{}` after the model's JSON reply made the whole reply appear as the cue | `core/llm.py` `_json_object()` | `raw_decode` reads the first JSON object and ignores what follows |

The reviewer also seeded 25 deliberate bugs into a scratch copy. Thirteen were not noticed by the 557 tests, including removing the audio stop from mute and the 64-bit window-handle declaration for the Windows call. It added tests until all 25 were caught.

Fixed by the coordinator from the reviewer's "found, not fixed" list, each with a test:

- **A microphone that fails to start** left a meeting row and a button reading "Stop Listening". `NotchWindow.start_listening()` now ends the meeting again and says so.
- **An empty `choices` list from Groq** raised `IndexError`. `GroqAdvisor.advise()` treats it as no advice.
- **`money_short(1_000_000)`** returned "$1000k"; it now returns "$1M".
- **`parse_money()`** rounded halves to even and accepted `1,,2`. It now uses `Decimal`, rounds halves up and accepts commas only as thousands separators.
- **Transcript text had no length limit on screen.** The label shows at most 600 characters; the database keeps the full text.

Left open (now in `TODO_CHECKLIST.md`): Stop and quit can freeze the window for up to 5 seconds while a call is in flight; a late failure after Stop still shows a toast; Ctrl+C is not handled promptly in the UI-only preview; relative paths in `.env` resolve against the launch folder; `quote()` charges a repeated service twice.

Corrections the reviewer asked for in the living documents were made: the margin-guard warning cannot trigger with today's fixed numbers; screen-share hiding by default applies only when started through `main.py`; private file modes apply only to newly created files; the claim that a dropped connection "cannot freeze the UI" was too strong.

**Suite after the review: 605 passed, 0 failed, 0 skipped** in about 4.3 seconds, offline, on the same environment as before. A real offscreen run of `main.main()` exits with code 0 and creates no meeting row at launch.


## 2026-11-26 — Phase 2: parallel implementation

First code changes since the scaffold commit `c88a452`. The static notch prototype becomes a wired application: the UI reads and writes through `core`, and a `Session` drives the audio → transcript → advice pipeline. Without an API key or the optional packages the app runs with an idle session and no network use.

This entry was drafted from the phase contract while the code was landing, then corrected against the files in the tree. Its author did not run the tests. Full-suite result after the combine step:

**546 passed, 0 failed, 0 skipped** in about 3.5 seconds: `QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` on Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0 and pytest-qt 4.5.0, macOS, offscreen platform. The app was also started for real through `main.main()` and through `python ui/notch.py`; both quit with exit code 0, where the prototype aborted with 134. Nothing was run on Windows, against Groq or against a microphone.

### How the work was organised

1. **Contract first.** One written interface contract fixed the package layout, every module's public names and signatures, the widget object names that tests look up, file ownership and the owner's standing rules.
2. **Five agents in parallel, one working tree, disjoint files.**

| Agent | Owns |
| :--- | :--- |
| Frontend | `ui/notch.py`, `ui/__init__.py`, and the new `ui/tabs.py`, `ui/widgets.py`, `ui/theme.py`, `ui/formatting.py`, `ui/bridge.py` |
| Backend and database | `core/store.py`, `core/quoter.py`, `core/audio.py`, `core/stt.py`, `core/llm.py`, `core/session.py`, `core/__init__.py`, `main.py`, `context/*.md` |
| Testing | `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`, `tests/` |
| Security and code quality | `core/config.py`, `core/platform_support.py`, `.env.example`, `.gitignore` |
| Journaling | `PROJECT_JOURNAL.md`, `PROJECT_WALKTHROUGH_AND_LESSONS.md` |

3. **Shared-tree rules.** Edit only your own files. Ask for a change to someone else's file in your report instead of making it. No git command that changes state. No database or scratch files in the repo.
4. **Combine step.** The coordinator collects the five reports, applies cross-owner change requests, runs the full suite and updates `TODO_CHECKLIST.md`, which no agent edits.

### Architecture changes

- **Packages.** `core/` and `ui/` each have an `__init__.py`. Everything imports from the repo root (`from core.store import Store`, `from ui.notch import NotchWindow`). pytest gets the root through `pythonpath = ["."]` in `pyproject.toml`.
- **Entry point.** `main.py`: `main()` calls `load_settings()`, opens `Store(settings.db_path)` as a context manager, calls `build_session()`, starts the session only if it has an audio source, then hands store, session and settings to `ui.notch.run_app()`. The session is stopped and the store closed on the way out. Importing `main` has no side effects; PyQt is imported inside `main()`. A bad setting prints one line and returns exit code 2.
- **Dependency injection.** `NotchWindow(store=None, session=None, settings=None, hotkeys=None)`. With nothing injected the window shows the mockup's demo text and touches no disk, network or OS hook. `run_app()` is the only place that creates a real `HotkeyManager`.
- **`core/` is free of Qt.** `ui/` imports `core`; never the reverse.
- **UI split by role.** `ui/notch.py` keeps the window, the two views and the wiring. The four pages moved to `ui/tabs.py`; they own widgets and emit signals, and `NotchWindow._connect_views()` connects them. `ui/widgets.py` has the small factories (`label`, `button`, `card`, `row`), `ui/formatting.py` has `money`, `money_short`, `parse_money` and `clock`.
- **Settings from the environment.** `core/config.py`: a frozen `Settings` dataclass built by `load_settings(env, env_file)`. Real environment variables win over the `.env` file. `repr()` shows the key as `'***'`. Invalid values raise `ValueError` that names the variable and never echoes the value.
- **One guarded home for Windows-only calls.** `core/platform_support.py`: `set_capture_excluded(hwnd, excluded)` and `HotkeyManager`. `ctypes.windll` and the `keyboard` package are touched only inside functions and only when `sys.platform == "win32"`, read at call time. `ui/` no longer mentions `ctypes` or `keyboard`.
- **Pluggable providers.** Three `Protocol` interfaces, each with a fake and a real implementation whose optional package is imported inside a method:

| Interface | Fake | Real | Optional package |
| :--- | :--- | :--- | :--- |
| `AudioSource` (`core/audio.py`) | `FakeAudioSource` | `SoundDeviceAudioSource` | `sounddevice` |
| `Transcriber` (`core/stt.py`) | `FakeTranscriber` | `GroqTranscriber` | `groq` |
| `Advisor` (`core/llm.py`) | `FakeAdvisor` | `GroqAdvisor` | `groq` |

- **Groq classes.** Both accept an injected `client`, and both strip the API key from any exception message before re-raising.
- **`Session` orchestrator** (`core/session.py`, no Qt). `subscribe(event, callback)` for `transcript`, `advice`, `state` and `error`. `start()` creates the meeting row and, when there is an audio source, a daemon worker thread named `alfred-session`. `step()` runs one synchronous cycle: read chunk, transcribe, store, advise, store, callbacks. `set_muted()` stops the audio source, so nothing said while muted is captured. `stop()` joins the worker and ends the meeting; it is idempotent. Provider errors are caught, sent to `error` subscribers and do not kill the worker. `build_session(settings, store)` returns a plain `Session(store)` with no audio when the key, `groq` or `sounddevice` is missing; it does not raise.
- **UI bridge.** `ui/bridge.py`: `SessionBridge(QObject)` subscribes to the four events and re-emits each as a Qt signal (`transcript(str, str)`, `advice(object)`, `state(str)`, `error(str)`). The callbacks may arrive on the worker thread; the slots run on the GUI thread. `SessionBridge.stop()` drops later callbacks, because `Session` has no unsubscribe.
- **Theme.** `ui/theme.py` holds the palette tokens and builds `GLOBAL_STYLE` from them. Widgets pick a style through properties (`role`, `tone`, `variant`, `card`) instead of inline style strings.
- **Sizing and placement.** The hard-coded `TAB_HEIGHTS` table is gone. `ExpandedView.content_height()` adds up the header, tab bar, current page, toast and footer with `natural_height()`. The window is centred on `availableGeometry()` including the screen's x and y offset.
- **Negotiation model.** `core/quoter.py` gained `SERVICES`, `TIMELINES`, `RETAINERS`, `LEVERS`, and `negotiate(applied, target, floor)` returning a frozen `Negotiation` (current price, concession, headroom, ARR bonus, `below_floor`). Prices are unchanged.
- **Store schema.** Version 2 adds `meetings` and `deals` tables and a `meeting_id` column on `transcripts`, `advice` and `quotes`. New methods: `start_meeting`, `end_meeting`, `list_meetings`, `log_quote`, `recent_transcripts`, `latest_advice`, `list_quotes`, `save_deal`, `list_deals`, `pipeline_summary`, `schema_version`, `close`.
- **Context.** `context/context.md` now holds sample services, pricing rules and negotiation limits copied from `core/quoter.py` and the mockup. `build_system_prompt()` puts every `*.md` file in the folder into the system prompt.
- **Project files.** `pyproject.toml` (project metadata, optional extras, pytest settings), `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `.env.example`, and a wider `.gitignore` (SQLite sidecar files, audio captures, key material, logs, caches).

### Bugs fixed

| Bug | Cause | Fix |
| :--- | :--- | :--- |
| Process abort on quit, exit code 134 | `app.aboutToQuit.connect(notch.closeEvent)` called `closeEvent()` with no event. That raised `TypeError`, and PyQt6 turns an unhandled exception in a slot into a process abort. | `NotchWindow.shutdown()` takes no arguments and is idempotent: it stops the timers and the animation, stops the bridge and unregisters hotkeys. `run_app()` connects `aboutToQuit` to `shutdown`; `closeEvent(event)` calls it too. |
| Four dead buttons | `Open Matrix`, `Negotiate & Estimate`, `Save Deal` and `Save to Deals Database & Pipeline` were drawn but never connected. | `OpenMatrixBtn` and `EstimateBtn` call `open_negotiation()`, which is `show_tab(TAB_NEGOTIATION)`. `SaveDealBtn` and `CommitDealBtn` call `save_deal()`: read the form, `store.save_deal()`, emit `deal_saved(id)`, show a toast. |
| Screen-share toggle could say "hidden" while visible | `toggle_screen_share()` wrapped the Windows call in `except Exception: pass` and ignored its return value. | `set_capture_excluded()` returns `True` only when `SetWindowDisplayAffinity` reported success, and `False` off Windows. `toggle_screen_share()` returns the real state. On failure the toggle is unchecked again and `ScreenShareStatus` reads "Hiding is unavailable on this platform." |
| Hotkey setup removed other hooks | `keyboard.unhook_all()` removes every hook in the process, not only ALFRED's. A system-wide `esc` hook also fired on every Esc press in any application. | `HotkeyManager.unregister_all()` removes only the hotkeys that manager added. The only global hotkey registered is `ctrl+k`. Esc is an in-app `QShortcut` with a `keyPressEvent` fallback. |
| Store unusable from a second thread, never closed | One `sqlite3` connection made in `__init__`; with the default `check_same_thread=True` any other thread gets `ProgrammingError`. There was no `close()`. | One connection per thread, kept in `threading.local`. `Store.close()` closes all of them and is idempotent; `Store` is a context manager. |
| `quotes` table had no writer | Only `log_transcript()` and `log_advice()` existed. | `Store.log_quote()` and `list_quotes()` exist. `NotchWindow._record_quote()` calls `log_quote()` when the user acts on a quote (`LogDealBtn` or `CopyQuoteBtn`); this was added in the combine step. |
| `quote()` raised `KeyError` and priced unknown services at $0 | `WEEK[timeline]` and `RET[retainer]` were bare lookups; `BASE.get(s, 0)` hid unknown services. | An unknown service, timeline or retainer raises `ValueError` naming the bad value. An empty selection is valid and returns `(0, 0, 0, 0)`. |

### SQLite decisions

Each decision answers a gotcha that was confirmed by running it here (Python 3.15.2, SQLite 3.54.1) during the phase 1 research.

| Gotcha | What `core/store.py` does |
| :--- | :--- |
| With `autocommit=False` a transaction is open from the moment of connecting. `PRAGMA journal_mode=WAL` then raises `OperationalError`, and `PRAGMA foreign_keys=ON` is silently ignored. | `_open()` connects with `autocommit=True`, issues both PRAGMAs, runs the migration, and only then sets `conn.autocommit = False`. |
| A schema created with `executescript` under `autocommit=False` is lost unless it is committed. | The store no longer uses `executescript`. `_migrate()` runs each statement inside an explicit `BEGIN IMMEDIATE` … `COMMIT` while still in autocommit mode, and rolls back on any error. |
| The default connection raises `ProgrammingError` when used from another thread. | One connection per thread. The session worker and the GUI thread each get their own. They are opened with `check_same_thread=False` only so that `close()` can close them from any thread; each is still used by one thread, behind a per-connection lock. |
| `with conn:` commits or rolls back. It does not close. | `_write()` wraps every write in `with conn:`. Closing is separate: `Store.close()`, plus cleanup of connections whose thread has ended. |
| The schema will keep changing. | `PRAGMA user_version` holds the schema version (`SCHEMA_VERSION` is 2) and is set in the same transaction as each migration step. A database from the scaffold code is version 0 with the three old tables; it gets the new tables and columns in place. A database newer than the app is refused with `RuntimeError`. |

Two more choices in the same file: reads end with `conn.rollback()`, so the next read on that connection sees fresh data; and `Store(":memory:")` raises `ValueError`, because an in-memory database is private to one connection.

### Technical decisions and why

- **Contract-first parallel work.** Code, tests and docs were written at the same time. They only fit together if names and signatures are fixed beforehand.
- **Local-first SQLite.** The owner's rule. No server and no login, and it works offline. WAL lets a future dashboard read while the notch writes. The default database location is the per-user data folder, not the working directory.
- **Platform guards behind `sys.platform == "win32"`.** A guard here is an explicit platform check plus a truthful return value. The app no longer depends on swallowed exceptions to run on macOS, and a failed call on Windows is reported to the user.
- **No new runtime dependency beyond PyQt6.** `keyboard`, `sounddevice` and `groq` are optional and imported inside functions. Missing packages lead to an idle session, not an import error at startup. The `.env` reader is a small built-in parser instead of `python-dotenv`.
- **Fakes instead of real services.** `FakeAudioSource`, `FakeTranscriber` and `FakeAdvisor` ship in `core`, and the Groq classes take an injected client, so tests need no API key, microphone or network.
- **Mockup palette as the single theme.** `design/screen.png` and `design/code.html` win over `DESIGN.md`. Colours are named once in `ui/theme.py`.
- **Secrets stay out of output.** The key is read only from the environment or `.env`, masked in `repr()`, left out of error messages and stripped from provider exceptions.

### Checked against the tree

Read at 11:21 PST, after the other four agents' files had stopped changing: `ui/*.py`, `core/*.py`, `main.py`, `tests/`, `pyproject.toml`, `requirements*.txt`, `.env.example`, `.gitignore` and `context/context.md`. Every module, function, signal and widget object name in the contract was found. The coordinator's later edits are listed under "Combine step".

Where the code differs from the contract:

- `ui/` has three more modules than planned: `tabs.py`, `widgets.py`, `formatting.py`.
- `main()` reads `.env` from the folder that holds `main.py`, not from the working directory.
- `core/store.py` avoids `executescript` altogether and opens connections with `check_same_thread=False` (see "SQLite decisions").
- `SoundDeviceAudioSource` takes an extra `source` argument; `FakeTranscriber` and `FakeAdvisor` also accept exceptions to raise.

Verified only through test doubles:

- **Windows and live-service behaviour.** `SetWindowDisplayAffinity`, the `keyboard` hotkey, `sounddevice` capture and the Groq calls exist in code and are exercised only through doubles.

### Combine step

Done by the coordinator after all five agents reported.

- **One agent had to be resumed.** The testing agent stopped part-way on a tool error (a file write with a malformed escape), with three files written. It was resumed with its remaining list and finished the suite.
- **State before any coordinator change:** 505 tests passing.
- **Contract deviations accepted:** `requires-python` is `>=3.12`, because `sqlite3.connect(autocommit=...)` needs it; `run_app()` creates the real `HotkeyManager`; `Settings` fields have defaults; an unknown `meeting_id` raises `sqlite3.IntegrityError`.
- **Security audit:** no hard-coded secrets or key-shaped strings in the tree or in git history. Thirteen findings, none of which the auditing agent could fix itself because they were in other owners' files.

Fixed in the combine step, each with a regression test in `tests/test_hardening.py` (41 tests):

| Finding | Fix |
| :--- | :--- |
| Every `QLabel` used Qt's auto-detected rich text, so HTML in a transcript, in model output or in an error message would be rendered | `ui/widgets.py` `label()` sets `Qt.TextFormat.PlainText` on every label |
| `parse_advice()` had no limits: an injected 20,000-character cue made the panel 6,139 px tall, and any `target` or `leverage` text reached the screen | `core/llm.py` caps the cue (400 characters), each item (240) and each list (6 items); `leverage` must be High, Medium or Low; a `target` above $10,000,000 or below zero is dropped |
| "Copy Quote Summary" put the internal target, floor and concession on the clipboard | `NegotiationTab.quote_summary()` now carries only the quote range and the live quote |
| The UI said "Mic + system" while only the microphone is captured, and never said where audio goes | Session status reads "Mic: On/Muted/Off"; a window with no session shows "● Demo" and "Sample content · not listening"; the Privacy tab shows "System audio: Not captured yet" and a `PrivacyDisclosure` line naming Groq and local storage |
| "Deals CRM [Sync]" promised a sync that does not exist | The tab is titled "Deals CRM" |
| The database and its `-wal` and `-shm` files were created world-readable | `Store` creates its folder with mode 0700 and the file with 0600 on POSIX; SQLite gives the sidecar files the same mode |
| `.env` was read from the working directory, so the launch folder could swap the configuration | `main.ENV_FILE` is the `.env` beside `main.py` |
| A `Tool` window hides on macOS when another application is active | `WA_MacAlwaysShowToolWindow` is set on the notch |
| Huge deal values raised `OverflowError` | `parse_money()` and `Store.save_deal()` reject amounts above 10**12; the deal inputs are limited to 120 characters |
| A session error was shown in full in the toast; context files had no size limit | The toast shows at most 160 characters of the error; `load_context()` reads at most 64,000 characters per file |
| The `quotes` table still had no writer in the running app | `NotchWindow._record_quote()`, as described above |

`TODO_CHECKLIST.md` was then brought up to date: 144 items done, 105 open.

Audit findings left open, now in `TODO_CHECKLIST.md`:

- **Consent.** `main()` starts capture at launch whenever a key and the audio packages are present. There is no explicit "start listening" step. This is a product decision for the owner.
- **Retention.** No method deletes a meeting or purges old transcripts.
- **LLM request limits.** `GroqAdvisor` sends no token limit and does not ask for JSON mode; the parameter names need checking against Groq's current API.
- **Hotkey.** The result of `HotkeyManager.register()` is ignored, and `ctrl+k` clashes with shortcuts in common applications.
- **Model targets and the margin guard.** A model-suggested target below the deal's floor is still displayed; the floor is per deal, and nothing connects the two yet.
- **Duplicate helper.** `_without_secret()` exists in both `core/stt.py` and `core/llm.py`.

### Open items and known limits

The full list is in `TODO_CHECKLIST.md`. These follow directly from this phase:

- **Not run on Windows.** Screen-share exclusion and the global `ctrl+k` hotkey are covered only by doubles. Both need a manual check on a real Windows machine.
- **macOS has no screen-share hiding and no global hotkey.** The Privacy tab says hiding is unavailable; Esc and Enter work only while the notch has focus.
- **The live path has not been exercised with real services.** No Groq key or audio device was used. The default model IDs (`whisper-large-v3-turbo`, `llama-3.3-70b-versatile`) were not checked against what Groq serves today.
- **Microphone only.** `build_session()` creates one `SoundDeviceAudioSource` on the default input with `source="mic"`, so every line is labelled "you". System-audio loopback needs a loopback device passed with `source="system"`; nothing does that yet.
- **Without a key the session is never started.** `main()` skips `session.start()` when there is no audio source: no meeting row, the timer stays at `00:00`, and deals are saved with no `meeting_id`. There is no control in the UI to start or stop a meeting.
- **Quotes are stored only when acted on.** Changing the Smart Quoter controls updates `QuoteRangeLabel`; a row is written only on `LogDealBtn` or `CopyQuoteBtn`.
- **Advice is requested for every transcribed chunk.** There is no debounce or rate limiting yet.
- **Prices live in two places.** `core/quoter.py` and `context/context.md` hold the same sample numbers and must be kept in step by hand.
- **Still missing:** `ui/dashboard.py` (stub), a way to quit from the frameless window, real device names on the Privacy tab, bundled fonts, README, CI and linting.

## 2026-11-26 — Phase 1: audit, decisions and research

### Repository audit

- Read every file in `features/` and `design/` and compared them with the code at commit `c88a452` (the only commit).
- Result: `ui/notch.py` is a static notch prototype; `core/quoter.py` and `core/store.py` work but are unused; audio, transcription, LLM, session and dashboard are stubs. No tests, dependency manifest or README.
- Wrote `TODO_CHECKLIST.md` (39 items done, 163 open at the time).
- Checked by running the notch offscreen with PyQt6 on macOS and calling `quote()` and `Store` directly. Windows-only behavior was not run.

### Problems found

- The app aborts on quit (exit code 134): `aboutToQuit` is connected to `closeEvent`, which needs an event argument.
- Four buttons have no handlers: `Open Matrix`, `Negotiate & Estimate`, `Save Deal`, `Save to Deals Database & Pipeline`.
- The screen-share toggle hides failures, so the UI can say "hidden" when it is not.
- The `quotes` table has no writer; unknown services are silently priced at $0.

### Decisions made by the project owner

- **Testing:** pytest for everything. External LLM, audio and OS-specific calls are mocked, so no API keys, microphones or logins are ever needed. Run the full suite after every code change.
- **Architecture:** local-first with SQLite through `core/store.py`.
- **Platforms:** macOS and Windows. Windows-only APIs (screen-share hiding, global hotkeys) go behind `sys.platform == "win32"` with fallbacks.
- **Design:** follow the primary mockup's palette and theme across the whole UI.
- **Docs:** keep `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` current at the repo root.

### Follow-up

- Updated `TODO_CHECKLIST.md` for these decisions: three spec conflicts closed (platform, colors, database), new items added for platform guards and mocked test fixtures.
- Created this journal and `PROJECT_WALKTHROUGH_AND_LESSONS.md`.
- No code changed today.

### Documentation lookup and research

- Added the Context7 documentation server (`https://mcp.context7.com/mcp`) to the Ink account. Ink could not connect to it ("error sending request", four attempts), so the same server was queried directly over HTTP from this machine instead.
- Looked up pytest-qt, the Python `sqlite3` module and SQLite's own docs, then confirmed the key points by running them here: Python 3.15.2, SQLite 3.54.1, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, macOS, offscreen platform.
- A seven-test trial against the real `ui/notch.py` (kept outside the repo) showed pytest-qt reports the quit-crash `TypeError` as a normal test failure instead of aborting the run.
- Findings are written up in `PROJECT_WALKTHROUGH_AND_LESSONS.md` under "Researched practices"; the checklist's database and testing items were tightened to match.
