# ALFRED — Project Completion Checklist

Status as of 2026-11-26, at the end of phase 4 (non-blocking Stop, `.env` paths, quote de-duplication, packaging research and the GPL v3 licence decision). Added since: the pill mode text (§1.1, 2026-11-26) the in-window toggle shortcut (§2.10, 2026-11-27) and four fixes from an audit against the official Python, Qt/PyQt6 and SQLite documentation (2026-11-27). No scheduled routine or background job is running (an hourly routine for `tests/test_best_practice_audit.py` was created and deleted on 2026-11-27). `main` is at `16f2d78`; the toggle shortcut and the audit fixes are in the working tree, not committed.

**Legend:** `[x]` done in the code · `[ ]` still to do. Source tags: **PRD** = `features/agency_copilot_prd (1).md`, **Manual** = `features/alfred_feature_architecture_manual.md`, **Design** = `design/DESIGN.md` (identical copy in `features/`), **Template** = `design/code.html`, **Mockup** = `design/screen.png`.

## Standing project decisions (set 2026-11-26)

- **Tests:** pytest, with every external LLM, audio and OS-specific call mocked, so the suite needs no API keys, microphone or logins. The full suite runs after every code change.
- **Data:** local-first, SQLite through `core/store.py`.
- **Platforms:** macOS and Windows. Windows-only APIs (screen-share hiding, global hotkeys) sit behind `sys.platform == "win32"` with fallbacks.
- **Look:** the Mockup's palette and theme, applied consistently; it overrides Design where they disagree.
- **Consent:** audio capture starts only from an explicit Start Listening button, never at launch.
- **Screen shares:** the notch is hidden from screen shares by default on Windows.
- **Licence:** ALFRED keeps PyQt6 and is distributed under GPL v3. No Riverbank commercial licence and no move to PySide6.
- **Living docs:** `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` at the repo root.

## Where the project stands

The notch is now a wired application. `python main.py` loads settings, opens the SQLite store, builds a session and shows the notch; every button works, quotes and deals are calculated by `core/quoter.py` and saved through `core/store.py`, and the quit crash is fixed. The audio → transcription → advice pipeline exists behind pluggable interfaces and is proven with fakes, but it has never run against a real microphone or Groq. Without an API key the app runs idle and makes no network calls. The dashboard is still a stub.

| PRD §4 implementation step | Status |
| :--- | :--- |
| 1. Native notch shell (frameless, top-center, expand/collapse) | Done |
| 2. Audio and transcription pipeline | Written and tested with fakes; not run on a real device or against Groq; microphone only |
| 3. LLM brain reading the context folder | Written and tested with a fake client; not run against Groq |
| 4. Route advice into the notch UI | Done (session events reach the labels through `ui/bridge.py`) |
| 5. Quoter view in the notch | Done (Smart Quoter and lever matrix on the Negotiation tab) |

**How the `[x]` items were checked:** the full pytest suite (652 tests, offline, Qt offscreen platform, macOS, Python 3.15.2, PyQt6 6.12.1); a real start and quit of `main.py` and of `ui/notch.py` with exit code 0; and offscreen renders of the pill and all four tabs compared with the Mockup by eye. **Not checked:** anything on Windows (screen-share exclusion, the global hotkey), real audio capture, and real Groq calls. These exist in code, are exercised only through test doubles, and have manual-check items under Testing. The same holds for a real `⌘K` press on a Mac display: the shortcut is checked by tests on the offscreen platform only.

---

## 1. Frontend / UI

### 1.1 Notch window shell (PRD §2.1, step 1)

- [x] Frameless, always-on-top, translucent `Tool` window
- [x] Anchored to the top center of the primary screen
- [x] Collapsed pill (380×42) with pulse dot, `ALFRED`, `Live Copilot`, `Target: $18.5k`
- [x] Expanded panel (560 wide) with drop shadow and rounded corners
- [x] Animated expand (350 ms, OutBack) and collapse (OutCubic)
- [x] Click on the pill to expand
- [x] Close `✕` button collapses the panel
- [x] `Esc` collapses while the notch has focus (`QShortcut`)
- [x] Global `Ctrl+K` toggle on Windows through `HotkeyManager` and the optional `keyboard` library (the system-wide `Esc` hook was removed)
- [x] Animated window resize when switching tabs
- [x] Quit crash fixed: `aboutToQuit` connects to a no-argument, idempotent `shutdown()`; the app exits with code 0, including on Ctrl+C in the terminal and when quitting while listening
- [x] Ctrl+C quits within about 200 ms everywhere, including the UI-only preview (`python ui/notch.py`): `run_app()` keeps a small wake-up `QTimer` so Python gets to run its signal handler while Qt's event loop is idle
- [x] No screen attached (headless session, every monitor unplugged): the window keeps its position instead of raising in `_target_rect()`
- [x] Window sized from each tab's real content (`ExpandedView.content_height()`)
- [x] Placement uses the screen's x/y offset
- [ ] Check placement on real multi-monitor and high-DPI setups, and decide which screen the notch belongs on (it always uses the primary screen)
- [ ] Expand automatically on voice activity (PRD §2.1)
- [ ] Pulse animation on the listening dot (Template uses `animate-pulse`; currently a static `●`)
- [ ] Replace emoji and text glyphs (`🎤`, `•`, `→`, `▾`) with a real icon set as in the Mockup
- [x] Pill dot colour and target follow the live session
- [x] Pill mode text follows the session (`Listening`, `Muted`, `Stopping`, `Error`, `Demo`; `Live Copilot` when idle or stopped)
- [ ] Add a way to quit the app (tray icon or menu); today the frameless window has no exit control

### 1.2 Notch header and tabs (Manual §1.1–1.2)

- [x] `A` monogram and `ALFRED` title
- [x] `● Listening` badge
- [x] Meeting context subtitle
- [x] Four tabs: Live copilot, Negotiation, Deals CRM, Privacy, with active-state styling (the `[Sync]` label was dropped: there is no sync)
- [x] `Deals DB Connected` / `Deals DB Offline` badge from the injected store
- [x] Listening badge bound to session state (listening, muted, idle, stopped, error); `● Demo` when no session is attached
- [x] Subtitle shows `session.title`
- [ ] A real meeting title: the session title is always "Live meeting" until calendar import or manual entry exists

### 1.3 Live copilot tab (Manual §1.3–1.4)

- [x] Status row with listening status and elapsed time
- [x] `SAY THIS NEXT · REAL-TIME CUE` card with target pill
- [x] `LEVERAGE DETECTED` card with level badge and tactical directive
- [x] `LIVE TRANSCRIPT` card (long text is shortened on screen; the database keeps it all)
- [x] `Negotiate & Estimate →` and `Save Deal` buttons
- [x] Footer: capture status (`● Mic: On/Muted/Off`), screen-share state and `Esc to collapse`
- [x] Live meeting timer from `session.elapsed`
- [x] Cue, target, leverage and directive shown from session advice (`apply_advice`, through `SessionBridge`)
- [x] Show the latest transcript chunk from the live session
- [x] `WHY THIS SUGGESTION` accordion with rationale and source documents
- [ ] `Open full ↗` link and searchable full-transcript window
- [x] `Open Matrix →` opens the Negotiation tab
- [x] `Negotiate & Estimate →` opens the Negotiation tab with the Smart Quoter
- [x] `Save Deal` saves the deals form through `Store.save_deal()` and shows a toast
- [ ] `Visible in screen shares ▾` dropdown in the footer (the footer shows the state; changing it is on the Privacy tab)
- [x] `Enter` copies the current cue to the clipboard (from the Live copilot tab only)
- [x] Idle, muted, stopped and error states shown; errors and invalid input reported as toasts
- [ ] Loading state while a transcription or advice request is in flight
- [x] `Start Listening` / `Stop Listening` button on the Live copilot tab; capture never starts at launch, and the button is disabled when no audio source is configured
- [ ] Start a meeting without audio (timer, meeting row and deal link when no key is configured)

### 1.4 Negotiation tab and Smart Quoter (PRD §2.3, step 5; Template tab 2)

- [x] "Negotiation Matrix & Margin Guard" heading
- [x] Quote target, agency floor and max concession figures from `core.quoter.negotiate()`
- [x] Three trade levers with amounts and descriptions
- [x] Smart Quoter: service checkboxes, timeline and retainer dropdowns calling `core.quoter.quote()`, with the price range shown instantly
- [ ] Subtitle and `Power: High` badge
- [ ] Captions under the figures ("Suggested anchor", "Hard bottom", "24.3% buffer")
- [x] Range bar (floor, live quoted, target)
- [x] Lever checkboxes recalculate the live quote and concession and prefill the deal value
- [ ] `READ ALOUD COUNTER-OFFERS` prompts with click-to-copy
- [x] `Log Deal to CRM & Pipeline` and `Copy Quote Summary` buttons (the copied text leaves out the target, floor and concession)
- [x] Margin-guard warning when the live quote drops below the floor (it cannot trigger with today's fixed sample numbers: all levers together cut $3,500 of the $4,500 gap)
- [ ] Target and floor editable per deal (both are fixed sample values, $18,500 and $14,000)
- [ ] Connect the Smart Quoter range to the negotiation target (the two cards are independent today)
- [ ] Trade-off matrix deep-dive modal (Manual §1.3)

### 1.5 Deals CRM tab (Manual §1.2, §1.4; Template tab 3)

- [x] "Log Deal to Agency CRM" heading
- [x] Deal name and expected value fields
- [x] `Save to Deals Database & Pipeline` button
- [x] Editable inputs, with the value prefilled from the negotiation and the name from the session title
- [x] Win probability and stage dropdowns, next-action field
- [ ] Database sync status card
- [x] Save button writes to SQLite, emits `deal_saved` and shows a toast; invalid input saves nothing
- [ ] List of saved deals with stage and probability, and editing a saved deal

### 1.6 Privacy tab (Manual §1.2, §1.4; Template tab 4)

- [x] "Stay in control." heading
- [x] Screen-sharing toggle through `core.platform_support.set_capture_excluded()` (Windows only)
- [x] Audio sources card (microphone: default input; system audio: not captured yet)
- [ ] Show real device names and status; let the user pick input and loopback devices
- [x] Toggle shows the true state: it reverts and says hiding is unavailable when the system call fails
- [x] Clear "unavailable on this platform" state on macOS
- [ ] macOS screen-share hiding (`NSWindowSharingNone`)
- [x] Mute control (stops the audio source, so nothing said while muted is captured; a mute set before Start Listening is shown and can be undone)
- [ ] `⌥M` mute shortcut
- [ ] LLM zero-retention mode switch
- [x] Disclosure of what is sent to Groq and what stays local, and `Back to meeting` button

### 1.7 Workspace dashboard (Manual §2; Template lower half) — nothing built, `ui/dashboard.py` is a stub

- [ ] Decide the dashboard technology (PyQt window or web view of the Template)
- [ ] Top bar: logo and tagline, date, `Deals Ledger Active`, `Toggle Copilot`, `Deals Database`, `+ New meeting`
- [ ] Sidebar navigation: Overview, Meetings, Deals & Pipeline, Projects, Quotes, Knowledge, Preferences
- [ ] Sidebar connection indicators: local context, CRM sync, margin guard
- [ ] KPI cards: revenue this month, active projects, pipeline value with `LIVE SYNC`
- [ ] Deals ledger table with weighted value, `Open Notch CRM ↗`, next action and HUD sync columns
- [ ] Revenue chart with 3-month, 6-month and full-year selector and current-deal marker
- [ ] Current active engagement card with `Open Negotiation Matrix →`
- [ ] Recent meetings table with status tags and `View all →`
- [ ] Bottom status bar
- [ ] Pages behind each sidebar link (Meetings archive, Deals, Projects, Quotes, Knowledge)
- [ ] `+ New meeting` flow (ad-hoc session, calendar import, audio test)
- [ ] Live updates when the notch saves a deal
- [ ] Responsive layout per Design (mobile, tablet, desktop breakpoints) if the dashboard is web-based

### 1.8 Design system (Design)

- [x] Dark theme with near-black surfaces and hairline white borders
- [x] Notch views follow the Mockup palette (emerald status accents, white primary buttons, near-black cards); checked by rendering each tab offscreen
- [x] Colours and styles centralized in `ui/theme.py`; no inline style strings remain in the views
- [ ] Bundle the chosen fonts (`Inter` and `Manrope` are requested but not shipped, so Qt falls back to system fonts)
- [ ] Apply the specified button, badge, chip, input, switch and card styles, including focus and pressed states
- [ ] Keyboard focus order and accessible names for controls

---

## 2. Backend / Database

### 2.1 Project foundation

- [x] Folder layout: `core/` and `ui/` packages, `context/`, `tests/`, `design/`, `features/`
- [x] Dependency manifest: `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`. PyQt6 is the only required package; `groq`, `sounddevice` and `keyboard` are optional extras
- [x] Single entry point `main.py` (settings → store → session → notch); `python ui/notch.py` still works as a UI-only preview
- [x] Configuration loading in `core/config.py` from environment variables and a `.env` beside `main.py` (API key, models, database path, context folder, chunk length, screen-share default)
- [x] Logging instead of `print`
- [x] Windows-only code lives only in `core/platform_support.py`, behind `sys.platform == "win32"`, with truthful return values

### 2.2 Audio capture (PRD §2.2, step 2)

- [x] Microphone capture (`SoundDeviceAudioSource`; written and tested with a fake device, not yet run on a real one)
- [ ] System audio loopback capture on both platforms (WASAPI on Windows; CoreAudio or a loopback device on macOS)
- [x] Background worker thread reading chunks of `ALFRED_CHUNK_SECONDS` (default 5)
- [ ] Device discovery, selection and disconnect handling
- [x] Mute and unmute
- [x] Pluggable `AudioSource` interface with `FakeAudioSource`
- [ ] Voice-activity detection to skip silence and trigger the notch

### 2.3 Transcription (PRD §2.2, step 2)

- [x] Groq Whisper client sending WAV-wrapped chunks (`GroqTranscriber`; tested with a fake client, not yet run against Groq)
- [x] Transcribed text delivered to the notch and the database (replaces the PRD's console print)
- [x] Speaker label from the audio source (`system` → client, `mic` → you)
- [ ] Real speaker attribution: only the microphone is captured, so every line is labelled "you"
- [ ] Stitch overlapping chunks and drop duplicates
- [x] Request timeout, one retry, and provider errors reported without stopping the session
- [ ] Rate-limit back-off and behaviour when offline for a long time

### 2.4 LLM guidance (PRD §2.2, step 3)

- [x] System-prompt builder that reads the `context/` folder
- [x] Groq chat call producing advice (`GroqAdvisor`; tested with a fake client, not yet run against Groq)
- [ ] Confirm the default model IDs (`whisper-large-v3-turbo`, `llama-3.3-70b-versatile`) against what Groq serves today
- [ ] Token limit and JSON response mode on the chat request (check the parameter names in Groq's current API)
- [x] Structured output parsed by `parse_advice()`: cue, bullets, target, leverage, directive, rationale, sources, all length-limited
- [x] Rolling transcript window (last 12 lines)
- [ ] Debounce: advice is requested for every transcribed chunk
- [x] Timeout and one retry on the chat request; an empty reply or text after the JSON object is handled

### 2.5 Session orchestration (PRD step 4)

- [x] Pipeline: audio → transcription → store → LLM → store → UI (`Session.step()`)
- [x] Qt signals delivering transcript, advice, state and errors from the worker thread (`ui/bridge.py`)
- [x] Meeting lifecycle: start, stop, mute, elapsed time, title, meeting row in the database
- [x] Persist every transcript chunk and advice set through `Store`
- [x] Stop, restart and mute are race-safe: a result that arrives after Stop or from the previous meeting is dropped, and a late failure cannot leave the session in "error"
- [x] A microphone that fails to start ends the meeting again and re-enables Start Listening
- [x] Stop Listening returns at once: `Session.stop(wait=False)` releases the microphone, waits for the worker and closes the meeting on a helper thread, with a "stopping" state until it is done; `start()` is refused meanwhile
- [ ] Persist the full advice (cue, target, leverage, rationale); only the bullets are stored
- [ ] End-of-meeting summary and action items

### 2.6 Pricing engine (PRD §2.3)

- [x] `core/quoter.py`: `quote(services, timeline, retainer)` returning low, high, build cost and monthly support (3 services, 3 timelines, 3 retainer lengths)
- [x] Input validation: unknown service, timeline or retainer raises `ValueError`
- [x] A service named more than once in `quote()` is charged once (decided 2026-11-26)
- [ ] Cover the full service catalog in PRD §1 (B2B SaaS, internal tools, custom apps, video editing, marketing, 3D modeling)
- [ ] Rush multipliers and margin calculation (Manual §1.4)
- [x] Negotiation model: `negotiate()` with target, floor, concession, headroom and three trade levers
- [x] Margin guard: `below_floor` on the negotiation result
- [ ] Margin guard for model-suggested targets (an advice target below the deal's floor is still displayed)
- [ ] Load prices from `context/` so the quoter and the LLM share one source

### 2.7 Local database

- [x] `core/store.py`: SQLite database with `transcripts`, `advice`, `quotes`, `meetings` and `deals` tables (schema version 2)
- [x] `log_transcript()` and `log_advice()`
- [x] `log_quote()`, called when the user acts on a quote (`Log Deal` or `Copy Quote Summary`)
- [x] `meetings` table, with transcripts, advice and quotes linked to a meeting
- [x] `deals` table (name, value, probability, stage, next action, meeting)
- [ ] `action_items` table
- [x] Read methods: `list_meetings`, `recent_transcripts`, `latest_advice`, `list_quotes`, `list_deals`, `pipeline_summary`
- [ ] Transcript search
- [x] Safe use from worker threads: one connection per thread; four threads writing at once lose no rows
- [x] Connection setup in one place: PRAGMAs (`journal_mode=WAL`, `foreign_keys=ON`) in autocommit mode, then `autocommit=False`, with a 5-second busy timeout
- [x] One writer at a time inside the process (`Store._write_lock`); reads are not blocked. This also keeps two of the app's own connections from writing or checkpointing at the same instant, the trigger of SQLite's WAL-reset bug before 3.51.3
- [x] Every write wrapped in `with conn:`; `Store.close()` and context-manager support so connections never leak
- [x] Schema versioning and migrations with `PRAGMA user_version`; a prototype database upgrades in place without losing rows
- [x] Configurable database location (`ALFRED_DB_PATH`); default is the per-user data folder

### 2.8 Context and retrieval (PRD §3)

- [x] `context/context.md` filled with sample services, pricing rules and negotiation limits (taken from `core/quoter.py` and the Mockup; replace with real data)
- [ ] Add `pricing_rules.md`, `agency_services.md` and `past_deals.md` named in the Manual
- [ ] Save past meeting summaries into `context/`
- [ ] Lightweight retrieval over the context folder (today every file goes into the prompt whole, up to 64,000 characters each)

### 2.9 Deals, CRM and dashboard data (Manual §1.4, §2)

- [x] Save Deal: record with name, value, probability, stage, next action and meeting link
- [ ] Attach the quoted range, a transcript snapshot and action items to a saved deal
- [x] Deals ledger in local SQLite through `core/store.py`; the header badge reflects whether a database is connected
- [x] Pipeline value, weighted value and deal counts (`Store.pipeline_summary()`; not shown anywhere yet)
- [ ] Revenue history and projection series
- [ ] Next-action queue with sync state
- [ ] Recent meetings index with status tags
- [ ] Calendar or meeting-URL integration for the meeting title and `+ New meeting`
- [ ] Projects, quote templates and knowledge data behind the sidebar pages

### 2.10 Shortcuts (Manual §3)

- [x] In-app toggle shortcut for macOS: `NotchWindow.shortcut_toggle`, a window-level `QShortcut` on `Ctrl+K`, which Qt delivers as `⌘K` on macOS. It works while the notch is the active window, on every platform, and is switched off when the system-wide hotkey registered, so one press never toggles twice. The pill's tooltip names the key.
- [ ] System-wide toggle on macOS: `⌘K` reaches the notch only while it is the active window; a toggle from another application needs a macOS hotkey API (and possibly the Accessibility permission)
- [ ] Handle a failed hotkey registration (the result of `HotkeyManager.register()` is ignored)
- [ ] `⌥Q` opens the Smart Quoter
- [ ] `⌥M` mutes and unmutes capture
- [ ] `⌘S` saves the active proposal

---

## 3. Testing

652 tests pass offline in about 6 seconds (`QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`). No test needs an API key, microphone, network or login. There is no CI yet.

- [x] pytest and pytest-qt set up: `qt_api`, `qt_log_level_fail = CRITICAL` and leak-as-error warnings in `pyproject.toml`; `QT_QPA_PLATFORM=offscreen` defaulted in `tests/conftest.py`
- [x] Store tests use a `tmp_path` database per test and a two-thread write test
- [x] Shared fixtures and doubles for Groq, audio devices, `ctypes.windll`, `keyboard` and `sys.platform`; an automatic guard fails any test that touches the network or leaves a thread running
- [x] Platform tests on `win32`, `darwin` and `linux` values of `sys.platform`, with Windows-only features disabled cleanly elsewhere
- [x] Unit tests for `quote()`: known totals, empty selection, unknown inputs
- [x] Unit tests for `Store`: schema, WAL and foreign keys, every method, threads, migration of a prototype database, closing
- [x] Notch UI tests: starts collapsed, expands, collapses on Esc, switches tabs, quits cleanly (regression test for the quit crash, plus a real start-and-quit in a subprocess)
- [x] Tests that every visible button has a working handler
- [x] Audio capture tests with fake devices
- [x] Transcription and LLM tests against a fake Groq client, including errors and key redaction
- [ ] Tests for rate-limit responses once back-off exists
- [x] Prompt-builder tests against sample context files
- [x] End-to-end test with fakes: audio chunk → transcript → advice → database and labels
- [ ] End-to-end test from a recorded audio file
- [x] Negotiation and margin-guard calculation tests
- [x] Deal save tests (doubles and a real database)
- [x] Regression tests for the security fixes (`tests/test_hardening.py`), the consent step (`tests/test_listening_consent.py`) and the independent review (`tests/test_review_fixes.py`)
- [x] Non-blocking Stop tests (`tests/test_nonblocking_stop.py`): a call in flight, a hanging audio device, start refused while stopping, state order, quitting mid-stop
- [x] Tests for relative paths in `.env` (anchored to its folder from any launch folder) and for a repeated service in `quote()`
- [x] Independent review with seeded bugs: 25 deliberate bugs in a scratch copy, 13 missed by the suite at first, all 25 caught after new tests
- [ ] Dashboard refresh tests
- [ ] Manual check on Windows: global hotkeys (`keyboard` library), top-center placement, always-on-top over Meet, Zoom and Teams
- [ ] Manual check on Windows: the notch is actually invisible in screen shares when hidden
- [ ] Manual check on macOS: the notch stays on top of other apps, and the Privacy tab reports hiding as unavailable
- [ ] Manual check on macOS: `⌘K` expands and collapses the notch on a real display after clicking it, including while a text field on the Deals tab has focus
- [ ] Manual check with a real microphone and a real Groq key
- [ ] Latency measurement from speech to on-screen advice
- [ ] Visual comparison of the notch and dashboard against the Mockup
- [ ] CI workflow running lint and tests on every push, on macOS and Windows runners with the offscreen platform (no Xvfb needed there)

---

## 4. Security / Maintenance

- [x] `.gitignore` excludes secrets and key files, databases and their `-wal`/`-shm` sidecars, audio captures, logs, caches and build output
- [x] `.env.example` with every supported variable and no real values
- [x] Groq API key read only from the environment or `.env`; masked in `repr()`, kept out of error messages, stripped from provider exceptions
- [x] Screen-share hiding failures are reported: the toggle reflects the real result
- [x] Hidden from screen shares by default on Windows when started through `main.py` (`ALFRED_HIDE_FROM_SCREEN_SHARE=1`); confirmed by the owner 2026-11-26. The UI-only preview does not hide
- [x] Explicit consent step: capture begins only when Start Listening is pressed; its tooltip and the Privacy tab say what is sent to Groq (owner decision, 2026-11-26)
- [ ] Documented policy for capturing client audio, including telling the other party
- [ ] Retention controls: delete a meeting, purge old transcripts, and the zero-retention mode
- [x] Database in the per-user data folder; a new database is created with mode 0600 and a new folder with 0700 on macOS and Linux (existing ones keep their mode)
- [ ] Database protection on Windows (ACLs) and optional encryption at rest
- [x] Privacy tab and status wording match what the app does (microphone only, audio and context sent to Groq, storage local)
- [x] `keyboard.unhook_all()` and the system-wide `Esc` hook removed; `HotkeyManager` removes only its own hotkeys
- [x] Replace bare `except Exception: pass` blocks with handled, logged errors
- [ ] Pin dependency versions and add vulnerability scanning
- [ ] Linting, formatting and type checking
- [x] Network calls run on the session worker thread with a 30-second timeout
- [x] Stop Listening no longer waits on the GUI thread for a call still in flight (the button reads "Stopping…" until the meeting is closed)
- [x] An exception that escapes a Qt slot no longer aborts the process: `run_app()` installs `NotchWindow.report_unhandled` as `sys.excepthook`, which logs the traceback and shows a toast with the error type only, so the meeting can still be ended and the database closed
- [ ] Close the Groq clients explicitly at shutdown (each provider keeps one HTTP client for the life of the process; it is released only at exit)
- [ ] Quitting while a call is in flight still keeps the process alive for up to 5 seconds after the window has closed, so the meeting row can be ended
- [ ] A call that fails after Stop still shows a "Session error" toast
- [x] Transcript and model text shown as plain text only (no HTML rendering in labels)
- [x] Model output bounded before display: lengths, list sizes, leverage levels, target range
- [x] Input limits: deal amounts capped at 10**12, text inputs at 120 characters, context files at 64,000 characters
- [x] All SQL uses `?` parameters; no hard-coded secrets found in the tree or git history (audit of 2026-11-26)
- [x] Unusable database path (a folder, read-only, not SQLite, newer schema) reported in one line with exit code 2
- [x] Relative `ALFRED_DB_PATH` and `ALFRED_CONTEXT_DIR` values written in `.env` are resolved against the folder of `.env`; values from the real environment stay relative to the launch folder
- [ ] Choose a global hotkey that does not clash with common app shortcuts (`Ctrl+K` does)
- [ ] Merge the duplicated `_without_secret()` helper in `core/stt.py` and `core/llm.py`
- [ ] Keep prices in one place (`core/quoter.py` and `context/context.md` hold the same numbers)
- [ ] Remove the duplicate `DESIGN.md` (same file in `design/` and `features/`)
- [ ] Rename `features/agency_copilot_prd (1).md` to a clean file name
- [x] Packaging research: PyInstaller versus Nuitka for PyQt6 and SQLite (summary in `PROJECT_WALKTHROUGH_AND_LESSONS.md`; nothing built yet)
- [ ] Packaging for Windows and macOS: PyInstaller one-folder build on each OS (and each macOS architecture)
- [x] Qt licence route chosen (2026-11-26): keep PyQt6 under GPL v3, so distributed builds of ALFRED are GPL v3 with source available
- [ ] Packaged build: ship or require SQLite 3.51.3 or later (or the 3.44.6 / 3.50.7 backports), which fixes the WAL-reset corruption bug; check `sqlite3.sqlite_version` in the build. The in-process writer lock does not cover a second process opening the same file
- [ ] Packaged build: read `.env` from the per-user data folder instead of beside `main.py`, bundle `context/`, and declare `keyboard` as a hidden import on Windows
- [ ] macOS build: `NSMicrophoneUsageDescription`, the audio-input entitlement, Developer ID signing and notarization
- [ ] Windows build: code signing (SmartScreen warns on unsigned files) and an installer
- [ ] Add the GPL v3 `LICENSE` file and the licence field in `pyproject.toml`
- [ ] Before the first distributed build: confirm each bundled dependency's licence is GPL v3-compatible (`groq`, `sounddevice` and PortAudio, `keyboard`) and decide how recipients get the source

---

## 5. Documentation

- [x] Product requirements document
- [x] Feature and architecture manual
- [x] Design system specification
- [x] HTML reference template and screen mockup
- [x] `TODO_CHECKLIST.md` (this file)
- [x] `PROJECT_JOURNAL.md` started
- [x] `PROJECT_WALKTHROUGH_AND_LESSONS.md` started
- [ ] Keep all three living files updated with every change (ongoing)
- [ ] `README.md`: what ALFRED is, screenshot, current status
- [x] Setup and run instructions, in `PROJECT_WALKTHROUGH_AND_LESSONS.md` (move into the README when it exists)
- [ ] Supported platforms and known limitations, as a user-facing page (the journal lists them)
- [x] Architecture overview and data flow, in `PROJECT_WALKTHROUGH_AND_LESSONS.md`
- [ ] Guide to writing `context/` files (pricing rules, services, past deals)
- [ ] Database schema reference
- [ ] Keyboard shortcut reference that matches the implemented bindings
- [ ] Privacy and data-handling statement
- [ ] Contribution notes and changelog

### Spec conflicts to settle and write down

- [x] **Platform:** settled 2026-11-26. The app supports macOS and Windows, with Windows-only APIs guarded. (The PRD targets Windows only; the Manual also describes macOS.)
- [x] **Colors:** settled 2026-11-26. The Mockup palette and theme win, including its emerald status accents; Design's strict-monochrome rule is superseded.
- [ ] **Fonts:** Design specifies Manrope and Hanken Grotesk; the Template and `ui/notch.py` use Inter, Manrope and JetBrains Mono. Presumably the Mockup wins here too, but confirm before bundling fonts.
- [x] **Quoter versus negotiation matrix:** built as one Negotiation tab holding both the lever matrix and the Smart Quoter. Say so if you want them separated.
- [x] **Database:** settled 2026-11-26. Local-first SQLite through `core/store.py`; the PostgreSQL, Notion and HubSpot sync described in the Manual and Template is not part of the architecture.
- [ ] **Pricing source:** no document contains real pricing rules. `core/quoter.py` and `context/context.md` hold the same sample numbers; the other service lines in PRD §1 have no prices at all.
- [x] **Toggle hotkey:** settled 2026-11-26. `Ctrl+K`, and `⌘K` on macOS; no `Alt+Space`. Built 2026-11-27 (§2.10).
- [ ] **Dashboard scope:** the Template includes "Revenue this month" and "Active projects" cards that the Manual does not describe, and the PRD's MVP does not include a dashboard at all.
