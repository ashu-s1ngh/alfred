# ALFRED — Project Journal

A dated log of what was done and decided, newest entry first. Open work lives in `TODO_CHECKLIST.md`; explanations and lessons live in `PROJECT_WALKTHROUGH_AND_LESSONS.md`.

Dates are Pacific time, where the work was done. The commits carry a +05:30 clock, so a commit can show the next calendar day; Appendix A gives both. Three appendices at the end collect what the dated entries spread out: the repository history, every problem with its cause, fix and proof, and how the test suite grew.

## Timeline at a glance

Oldest first. "Tests" is the size of the passing suite at the end of the step.

| # | Date | Milestone | What it produced | Tests | Commit |
| :--- | :--- | :--- | :--- | ---: | :--- |
| 0 | 2026-11-26 | Baseline scaffold | A static notch prototype, a 20-line store, a 10-line quoter, one-line stubs, the specs | 0 | `c88a452` |
| 1 | 2026-11-26 | Phase 1: audit, decisions, research | The first checklist, the owner's five standing decisions, verified pytest-qt and SQLite practices | 0 | none (documents only) |
| 2 | 2026-11-26 | Phase 2: parallel implementation | The wired application: `core/`, `ui/`, `main.py`, the test suite; seven prototype bugs and eleven audit findings fixed | 546 | in `9deec14` |
| 3 | 2026-11-26 | Phase 3: owner decisions and independent review | Explicit Start Listening; seven bugs found by a second model; tests for 13 seeded bugs the suite had missed | 605 | in `9deec14` |
| 4 | 2026-11-26 | Phase 4: non-blocking Stop, `.env` paths, quote de-duplication | Stop on a helper thread, anchored paths, packaging research, the GPL v3 decision | 628 | `9deec14`, merged as `c37c6be` |
| 5 | 2026-11-26 | Pill mode text | The pill's label follows the session | 638 | `16f2d78` |
| 6 | 2026-11-27 | In-window toggle shortcut | `Ctrl+K` / `⌘K` while the notch is active | 647 | in `78dfc1f` |
| 7 | 2026-11-27 | Audit against the official documentation | Four fixes: exception hook, Ctrl+C wake-up, no-screen guard, single-writer lock | 652 | `78dfc1f` |
| 8 | 2026-11-27 | New checkout set up | A fresh environment, a proven baseline, the next task chosen | 652 | none (documents only) |
| 9 | 2026-11-27 | Pulse on the listening dot | A self-painted dot that pulses only while listening; an opacity-effect bug found and avoided | 672 | in `84cb282` |
| 10 | 2026-11-27 | Documentation audit of the whole tree | The three living files checked against every source file and deepened | 672 | `84cb282` |
| 11 | 2026-11-27 | New checkout set up (`a.l.f.r.e.d-base`) | A fresh environment, a proven baseline, the next item proposed | 672 | none (documents only) |
| 12 | 2026-11-27 | The notch follows screen changes | `reposition()` wired to four screen signals; built by two agents against one contract | 707 | not committed |
| 13 | 2026-11-27 | Bug and vulnerability scan (no code changed) | 22 findings listed in checklist §4.1: 2 high, 6 medium, 14 low | 707 | not committed |
| 14 | 2026-11-27 | Panel-sizing fix (§4.1, first high finding) | `natural_height()` drops stale cached sizes before measuring; the panel fits new text at once | 715 | not committed |

## 2026-11-27 — The open panel fits new text at once (checklist §4.1)

The first of the scan's two high-severity findings, chosen by the owner. Done by the lead alone: the owner capped agents at four, and four had been used (two for the screen-change work, two for the scan).

### The bug, reproduced first

A probe opened the panel, changed one thing at a time, waited 600 ms each time and compared the panel's height with what its content needs:

```
idle:            panel 551 needs 551
long cue:        panel 551 needs 605   CueText 35px tall, needs 89
long transcript: panel 605 needs 650   CueText 53/89, TranscriptText 66/75
short cue:       panel 650 needs 578
details shown:   panel 624 needs 624
details hidden:  panel 684 needs 578
expanded before first show: 562, after show needs 551
```

Every row but "details shown" is one step behind: the panel has the height the previous content needed.

### The cause

`set_cue()` calls `setText()` and emits `content_changed`; `ExpandedView.refresh_size()` then calls `content_height()`, which sums `natural_height()` over the header, the tab bar, the current page and the footer. `natural_height()` invalidated every `QLayout` under the widget and asked `heightForWidth()`. That is not enough. A layout keeps, for each child widget, a cached size in the child's layout item. The label's own item is dropped by `setText()`, but the card around the label keeps its cached height until the card's `LayoutRequest` event is delivered, which happens a turn of the event loop later. The page therefore added up the card's old height. "Show details" worked only because showing a widget takes a different path.

### The fix (`ui/widgets.py`, 4 lines)

Before invalidating the layouts, `natural_height()` calls `updateGeometry()` on every widget under the one it measures. `updateGeometry()` drops that widget's cached size in its parent's layout, so the next `heightForWidth()` is computed from the current content.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to get a fresh height | `updateGeometry()` on each descendant, then measure | `QCoreApplication.sendPostedEvents(None, QEvent.Type.LayoutRequest)` before measuring | A walk over the panel's widgets on every measurement (36 on the Live copilot tab; the function already walked the layouts). The other way delivers queued layout events for the whole application in the middle of a setter, which can run resize handlers re-entrantly, and it left a panel expanded before its first show 11px too tall. |
| When to measure | In the same turn as the change | Measure again on the next turn with a zero timer | None found. A second measurement would resize twice and leave the text cut off for one frame. |
| Where to fix | In `natural_height()`, the one function that measures | In each setter of `CopilotTab` | None; every caller, including the toast and the Negotiation tab, gets the fix. |

Both candidates were tried against the probe before choosing; with the chosen one every row reads "panel N needs N" and no label is shorter than its text.

### Tests

`tests/test_panel_sizing.py`, 8 tests: each of the four text setters (cue, transcript, leverage, rationale with the details open) makes the resize animation head for a taller panel in the same turn, and once it has finished the panel equals `content_height()` and no wrapped label is shorter than its text; shorter text shrinks the panel back; "Hide details" returns to the height before "Show details"; a window expanded before its first `show()` ends at the same height as one expanded after; and `natural_height()` on a page holding a card holding a label grows and shrinks with the label's text with no event-loop turn in between.

- **Revert check:** with the four lines taken out by a reverse patch, all 8 fail.
- **Why the old suite missed it:** the one resize test, `test_window_grows_when_the_content_does`, uses "Show details", the single case that measured correctly.
- **Suite:** 715 passed in 5.9 seconds. `main.py` and the preview were started for real and quit with Ctrl+C: exit code 0, nothing logged.

### Status at the end of the session

- **Checklist totals:** 192 done and 155 open, of 347 (the finding ticked, plus a done line for its tests). 21 of the scan's 22 findings remain open; the other high one is the closed window that keeps listening.
- **Not committed:** `ui/notch.py`, `ui/widgets.py`, `tests/test_screen_changes.py`, `tests/test_panel_sizing.py` and the three living files, on top of `84cb282`.
- **Not verified:** the panel on a real display with real advice arriving. The measurement is the same code offscreen and on screen, but fonts differ, so the manual check with a real microphone and key (checklist §3) should include a long cue.

## 2026-11-27 — Bug and vulnerability scan of the whole codebase (no code changed)

The owner asked for the codebase to be scanned for bugs and vulnerabilities and for whatever was found to be added to the checklist, not fixed. Nothing in `core/`, `ui/`, `tests/` or `main.py` was edited.

### How it was done

- **Two agents, read-only, in parallel.** One read every line of `main.py` and `core/` (about 1,500 lines), the other every line of `ui/` (about 1,580) plus the `core/` calls it makes. Each got the list of open checklist items so it would not report them again, was told to prove each candidate with a throwaway probe built on the suite's fakes, and wrote its findings to a file under `.pytest_cache/tmp/` (ignored by git, temporary).
- **The lead checked the findings.** `core/session.py` and `main.py` were read in full beforehand; eleven findings were re-run with fresh probes (start-up with `:memory:`, the two JSON cases, the sources, the `.env` cut and its timing, the context size, the stale panel height, the window attributes, the model target on the pill, mute in the preview, Enter with no cue), and the session findings were confirmed against the code. All agreed with the agents' reports. The rest are recorded with the agents' own probe output.
- **Limits.** Everything ran offscreen on macOS with Python 3.15.2. Four findings depend on real Windows behaviour and are marked "by reading" in the checklist. A scan by two readers is not a proof that nothing else is wrong.

### What was found: 22 items, none already listed

| # | Severity | Finding | Where | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| 1 | High | The open panel is sized one update behind, so new advice is cut off | `natural_height()` in `ui/widgets.py` | After a long cue and a 1 s wait: panel 551, content needs 605; cue label 35px tall, needs 89 |
| 2 | High | Closing the window leaves the app running and listening | `closeEvent`, `run_app()` | `WA_QuitOnClose` is False on the `Tool` window; after `close()` the state stayed "listening" with 0 audio stops and no visible window |
| 3 | Medium | Session state wrong after a failed call | `Session._report` | `state=listening mic.open=False` after a failed un-mute; an old meeting's call put the new meeting in "error" |
| 4 | Medium | A failed database write hides the transcript and advice; a failed `end_meeting` is not retried | `Session._process`, `_finish` | With the write lock held elsewhere: 1 transcriber call, 0 advisor calls, no transcript event, `ended_at=None` after stop |
| 5 | Medium | Screen-share hiding skips dropdown lists and tooltips | `toggle_screen_share` | Handles passed to `set_capture_excluded`: only the notch's; the combo list and the tooltip are separate top-level windows |
| 6 | Medium | A failing call is invisible while collapsed | `_show_session_error`, the toast | 4 failed transcriptions; the pill showed only ("Listening", emerald, pulsing) |
| 7 | Medium | A model target goes onto the pill unchecked | `apply_advice` | `Target: $9k` on the pill, `$18,500` in the matrix, no margin warning; target 0 gives `Target: $0` |
| 8 | Medium | The panel can be taller than the screen | `_target_rect`, `content_height` | 834px with the details open against 728 usable on a 1366×768 screen |
| 9 | Low | Three start-up failures print a traceback | `main.py` | `ALFRED_DB_PATH=:memory:` gives `ValueError` and exit code 1 |
| 10 | Low | Almost-JSON replies are shown raw | `_json_object` in `core/llm.py` | A trailing comma makes the whole reply the cue |
| 11 | Low | `.env`: slow on long whitespace, values cut at ` #` | `_parse_env_value` | 60,000 spaces: 3.2 s; `/data/Client #2/alfred.db` becomes `/data/Client` |
| 12 | Low | No cap on the number of context files; a missing folder is silent | `load_context` | 40 files: a prompt of 2,561,340 characters |
| 13 | Low | Stop helper thread failing to start leaves the microphone open | `Session.stop(wait=False)` | With `Thread.start` patched to raise: 0 audio stops, `start()` refuses for ever |
| 14 | Low | Model-named sources are not checked | `parse_advice` | `('signed_contract_2026.md', '/etc/passwd')` passed through |
| 15 | Low | Unreliable Windows error number in the log | `_last_error` | By reading |
| 16 | Low | Enter with no cue copies the placeholder | `copy_cue` | Clipboard became "Cues appear here once the conversation starts." |
| 17 | Low | Mouse wheel changes a closed dropdown on Windows | `ui/tabs.py` combo boxes | Fusion style: 75% became 50% with one wheel notch; unchanged on the macOS style |
| 18 | Low | Mute with nothing to mute shows "Muted" | `set_muted` | Preview: badge "● Muted", pill "Muted" |
| 19 | Low | Copy Quote Summary carries two unrelated prices | `quote_summary` | "Quote range: $8,000 – $10,400" and "Live quote: $18,500"; three clicks stored three rows |
| 20 | Low | Unbroken text is clipped | `label()` word wrap | A 400-character URL stays on one line, cut at the card's edge |
| 21 | Low | The length limit can split an emoji; the deal cannot be saved | `setMaxLength`, `save_deal` | Tail `'a\ud83d'`; the toast shows the codec error |
| 22 | Low | Holding Ctrl+K on Windows may flap the notch | global hotkey callback | By reading |

### Checked and found sound

SQL parameters, commits and lock order in the store; bad database files; file permissions (0600 and 0700); the key in `repr()`, logs and provider errors; hostile values in the configuration; the limits on model output; the quoter's arithmetic over all 63 combinations; bounded audio memory; stale results from a stopped meeting being dropped; no transcript or model text reaching a rich-text label, tooltip or the clipboard as HTML; worker callbacks reaching widgets only on the GUI thread; timers and animations stopped by `shutdown()`; and today's `reposition()` code, which ended at the right rectangle in 12,000 random steps once finding 1 was set aside.

### Status at the end of the session

- **Suite: 707 passed**, unchanged; no code file was touched.
- **Checklist totals:** 190 done and 156 open, of 346 (22 new open items in the new §4.1).
- **Not committed:** the screen-change work and the three living files, on top of `84cb282`.

## 2026-11-27 — The notch follows screen changes (checklist §1.1)

The owner confirmed the item proposed in the entry below and set two more working rules: at most two agents at a time, each replying in at most three points, and a heavy task is split into steps in the checklist instead of being done in one go. The item was split into four steps under its checklist line (window code, tests, verification, documents) and each was ticked as it finished.

### The problem

`_target_rect()` centres the notch at the top of `QApplication.primaryScreen().availableGeometry()`, but it ran only inside `update_geometry()`: on expand, collapse and a tab resize. Nothing listened to the screens. After a change of resolution, a monitor plugged in or removed, or a new primary screen, the notch stayed at its old coordinates, possibly off the visible area, until the user next expanded or collapsed it.

### What was built (`ui/notch.py`, 45 lines)

- **`reposition()`**: if the window has not been shut down, compute `_target_rect(current_state)`; if the geometry animation is running or the window is somewhere else, stop the animation and `setGeometry(target)` at once.
- **`_watch_screens()`**, called in `__init__` just before the first `update_geometry()`: connects the application's `primaryScreenChanged` and `screenRemoved` to `_on_screen_change(*_)`, `screenAdded` to `_on_screen_added(screen)`, and every existing screen's `availableGeometryChanged` through `_watch_screen(screen)`.
- **`_on_screen_added(screen)`** watches the new screen and repositions; **`_on_screen_change(*_)`** ignores what the signal carries and repositions.
- **`_unwatch_screens()`**, called from `shutdown()`: disconnects the three application signals and the live screens' signals, and tolerates `TypeError` (not connected) and `RuntimeError` (the screen object is already deleted).

### Decisions and what they cost

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Which screens to watch | Every screen, and every signal recomputes from whatever the primary is now | Track "the screen I am on" and re-connect when it changes | A change on a non-primary screen calls `reposition()` for nothing (it compares two rectangles and returns). In return there is no state to keep and no disconnect from a `QScreen` that Qt has deleted. |
| Which signal on a screen | `availableGeometryChanged` | `geometryChanged` | None found: the available area is what `_target_rect()` reads, and it also changes when a menu bar, taskbar or dock changes size. |
| How to move | At once | With the 350 ms animation | No motion to soften the jump. A screen change is not a gesture by the user, and a slide from one monitor's coordinates to another's crosses the gap between them. |
| A screen change during an expand or collapse | Stop the animation and jump to its end size at the new place | Let it finish, then move | The last part of an opening animation is lost in that rare moment. Letting it finish would animate towards a position on the old screen. |
| Stopping at shutdown | Disconnect, and a `_shut_down` guard in `reposition()` as well | The guard alone | A helper of twelve lines. The `QApplication` outlives every window, and the suite builds hundreds of windows on one application, so connections left behind would pile up. |
| Which screen the notch belongs on | Still the primary screen | The screen under the pointer, or the one with the meeting window | Unchanged; it is the open decision in the checklist's multi-monitor item. |

### How the work was organised

The lead read the geometry code and wrote one contract (method names, what each does, what `shutdown()` must guarantee) into both prompts. One agent owned `ui/notch.py`, the other owned the new `tests/test_screen_changes.py`; both worked at once in the same tree and neither edited the other's file. The implementing agent finished first, with the suite at 672 because the test file did not exist yet; the test agent then ran its file against the finished code. The lead read both diffs, ran the suite and did the revert check below. No contract mismatch was found, and the one name outside the contract is `_unwatch_screens()`.

### Tests

`tests/test_screen_changes.py`: 9 functions, 35 tests after parametrizing over the four signals and the two states. A screen change is simulated by emitting Qt's own signals from the test (`qapp.primaryScreenChanged.emit(screen)`, `screen.availableGeometryChanged.emit(QRect(...))`), and a second monitor by patching `QApplication.primaryScreen` to return a stand-in whose `availableGeometry()` is `QRect(1920, 40, 1280, 720)`. They check: each signal re-centres a displaced window without an animation; the window lands on the new area with its size kept, collapsed and expanded; a running expand animation is cut short; no screen means no move and no error; a stub screen passed to `_on_screen_added` is connected and its signal re-centres; a window already in place is left alone; after `shutdown()` nothing moves and the application signals no longer reach the window; a second `shutdown()` is safe.

- **Revert check:** with the change to `ui/notch.py` taken out by a reverse patch, the file gives 23 failed and 12 passed. The 12 are the cases whose expected result is "nothing moves" (already in place, no screen), which are true of a window that follows nothing; they have value only next to the 23.
- **Mutations tried by the test agent** (in memory, nothing left behind): `reposition()` doing nothing, an animated move, no shutdown guard, no per-screen watch, no disconnect at shutdown. Each made tests fail.

### Smoke checks, and a check of these documents

Run after the work, at the owner's request, all on the offscreen platform:

- **Suite:** 707 passed in 5.7 seconds; all 37 Python files parse.
- **Real start and quit:** `main.py` (with `ALFRED_DB_PATH` pointing at a throwaway database inside the repo and no API key) and the `ui/notch.py` preview were each started as a process and sent Ctrl+C after 2 seconds. Both exited with code 0 and logged no error. The database file was created and then removed with the logs.
- **Screen follow in a real process:** a displaced window re-centred on `primaryScreenChanged`; expanded, it snapped to its target on `availableGeometryChanged` with the animation stopped; after `shutdown()` a `screenAdded` did not move it.
- **Documents against the tree:** the per-file test table in the checklist equals `pytest --collect-only` file by file (16 files, 707); the done and open counts equal the ticked and unticked lines (190 and 134); lessons run 1 to 81 without a gap. Three statements were stale and were corrected in the walkthrough: the list of what `shutdown()` stops (it lacked the screen connections), the "what happens when something fails" table (no row for a screen change, and the no-screen row did not say a returning screen re-centres the notch), and the no-screen trade-off that said the window waits for the next resize. The new working rules (one item at a time in steps, two agents at most) were added to the walkthrough's ground rules and to the checklist's standing decisions.

### Status at the end of the session

- **Suite: 707 passed, 0 failed, 0 skipped**, offline, in 5.8 seconds, after the last code change.
- **Not committed:** `ui/notch.py`, `tests/test_screen_changes.py` and the three living files, on top of `84cb282`.
- **Checklist totals:** 190 done and 134 open, of 324 (the item ticked, a done line for its tests and a new open manual check).
- **Not verified:** a real screen change. The tests prove the wiring from Qt's signals to the window. That macOS and Windows make Qt emit those signals, and that the new available area is already in place when they fire, has not been seen on hardware; it is a new manual-check item in checklist §3.

## 2026-11-27 — New checkout set up, next item proposed (no code changed)

A setup session in a fresh checkout, `a.l.f.r.e.d-base`, with `main` at `84cb282` and a clean working tree. No code file was edited.

- **What `84cb282` contains.** The pulse on the dot and the documentation audit, which the two entries below record as "not committed" (`git diff --stat 78dfc1f 84cb282`: `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/test_pulse_dot.py` and the three living files). The status line of `TODO_CHECKLIST.md` and the last bullet of Appendix A still said otherwise and were corrected.
- **Environment.** A new `.venv` in the repo root, built with the recipe in the walkthrough (`python3 -m venv`, `pip --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **672 passed, 0 failed, 0 skipped** in 5.8 seconds, offline.
- **Working rules restated by the owner.** Concise offline pytest tests with network and audio mocked; nothing read or created outside the repo root; replies under five bullets with no offers; one checklist item at a time.

### Proposing the next item

Same rule as before: the first unchecked item, top to bottom, that can be finished and proven offline in this environment. One item only; the owner confirms before any code is edited.

| Order | Item (§1.1) | Verdict | Why |
| :--- | :--- | :--- | :--- |
| 1 | Check placement on real multi-monitor and high-DPI setups | Skipped | A manual check on real hardware, plus an owner decision on which screen the notch belongs on. |
| 2 | **Follow screen changes** | **Proposed** | Self-contained in `ui/notch.py`: `_target_rect()` reads `QApplication.primaryScreen()` only when `update_geometry()` runs (expand, collapse, tab resize), and no `QScreen` or `QGuiApplication` signal is connected. Testable offscreen by emitting the signals with a patched screen. |

Questions the item has to settle when it is built: which signals to follow (`primaryScreenChanged`, `screenAdded`, `screenRemoved`, and the primary screen's `availableGeometryChanged`), re-connecting to the new screen when the primary changes, moving at once or with the animation, not interrupting an expand or collapse that is running, and disconnecting on `shutdown()`.

### Status at the end of the session

- **Committed:** everything through the documentation audit, as `84cb282`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md`. The walkthrough needed no change.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).

## 2026-11-27 — Documentation audit of the whole tree (no code changed)

The owner asked for the whole codebase to be read against the three living files, to catch everything that was missing or only summarised. No Python or test file was edited; the working tree's code changes are still only the pulse from the entry below.

### What was read

- Every line of `main.py`, `core/` (8 modules, 1,450 lines) and `ui/` (7 modules, 1,539 lines).
- `tests/conftest.py`, the outline of `tests/fakes.py`, and the name of every collected test (672, by `pytest --collect-only`), grouped by file and, for `tests/test_notch_ui.py`, by its 15 sections.
- `features/` (the PRD and the Manual), `design/DESIGN.md` (byte-identical to the copy in `features/`), the handlers and structure of `design/code.html`, `context/context.md`, `pyproject.toml`, `.env.example`, `.gitignore`.
- The five commits, with the tree of the scaffold commit.

### What the audit found, and what was done about it

| Finding | Evidence | Action |
| :--- | :--- | :--- |
| The checklist gave one total for the tests and no count per file or per feature. | Only "652 tests" and later "672 tests". | A table of the 15 test files with their counts in §3, and a *Tests:* line under each feature heading. The counts add up to 672. |
| Six owner decisions of 2026-11-26 were not in this checkout's files: fonts, pricing source, toggle hotkey, audio scope, meeting titles and the `&&` rule. Two were still listed as open spec conflicts, and one open item ("choose a hotkey that does not clash") contradicted the decision. | The project notes carry them as decided; `TODO_CHECKLIST.md` said "confirm before bundling fonts". | Written into the standing decisions and the spec-conflict list as settled, each with a separate open item where the code does not follow it yet. |
| Two decisions are not applied in the code. | `ui/theme.py` asks for `Manrope` and `JetBrains Mono` first, and `run_app()` for `Inter`; `Session.title` is the constant "Live meeting". | Reworded as explicit open items (§1.8, §1.2). |
| Behaviour that exists had no checklist line. | The macOS always-show flag, the shadow margin that ignores clicks, the strict `.env` parser, per-setting validation, the bounded audio queue that drops the oldest chunk, the discard of buffered audio on stop, the one-second wait after a failure, the prompt's "transcript is data" rule, the plain-text fallback of `parse_advice`, subscriber isolation in `Session._emit`. | Added as done items, each naming where it lives. |
| Twenty-five gaps had no open item. | Found by reading the code against the specs. Among them: nothing re-centres the notch when the screen changes; no single-instance guard; no logging set-up (no handler is ever added); a crash leaves a meeting open for ever; dropped audio is silent; the context is read once per launch; six store read methods have no caller outside tests; leftover strings and a signal nothing emits. | Added as open items in the section they belong to. |
| Three behaviours the code relies on have no test. | No test fails if a button label gets a single `&`, if the two safety lines leave the system prompt, or if a session subscriber raises. | Three open items in §3. Not fixed, because this pass changes no test file. |
| Three statements in the checklist were inexact. | The Deals heading is "Log Deal to Agency CRM & Ledger"; Enter also copies the cue while the notch is collapsed; the suite's declared Python range (3.12 and newer) has been run on 3.15.2 only. | Corrected, and the Python range became an open test item. |
| The journal had no overview, no entry for the scaffold, no account of the commits and no single list of problems. | A reader had to read every entry to learn what broke and why. | The timeline above, a baseline entry at the bottom, and Appendices A to C. |
| The walkthrough explained the flows but not the parts. | No schema reference, no state machine, no list of threads and locks, no table of what happens when something fails. | A subsystem reference, a threading and locking section, a failure-mode table, a shortcut reference, a context-file guide and a data map; lessons 64 to 76. |

### Checked and found accurate

The audit also looked for claims that the code no longer supports. These held: the window flags, sizes and animation timings in §1.1; the four tabs and their widgets; every button having a handler; the quoter's tables and totals; the schema (version 2) and its migration; one connection per thread with a writer lock; the 30-second timeouts and single retry on both Groq clients; all SQL parameterised; the only style sheet being `theme.GLOBAL_STYLE`; no `ctypes` or `keyboard` use in `ui/`; `main()` never starting the session.

### Verification

- **Counts:** `pytest --collect-only` gives 672 tests; the per-file numbers in the checklist sum to 672 and the 15 section counts of `tests/test_notch_ui.py` sum to 186.
- **History:** `git diff 9deec14 c37c6be` is empty, so the merge added nothing to the phase 4 tree.
- **Suite:** run again after the documents were written; the result is in the status below.
- **Limits of this audit:** it is one careful reading by one reader. Nothing was run on Windows, on a real display, with a microphone or against Groq, and the 25 new open items are what was noticed, not a proof that nothing else is missing.

### Status at the end of the session

- **Suite: 672 passed, 0 failed, 0 skipped**, offline, after the last edit.
- **Not committed:** the pulse (`ui/notch.py`, `ui/widgets.py`, `ui/theme.py`, `tests/test_pulse_dot.py`) and the three living files.
- **Checklist totals:** 188 done and 134 open, of 322 (165 and 112 at `78dfc1f`; 167 and 115 after the pulse).

## 2026-11-27 — Pulse on the pill's listening dot (checklist §1.1)

One checklist item, the one chosen in the entry below. The Template gives every status dot Tailwind's `animate-pulse`; the pill's dot was a static `●` character. Work ran in the `a.l.f.r.e.d-lab` checkout on `78dfc1f`.

| Before | After |
| :--- | :--- |
| `PillDot` was a `QLabel("●")`, coloured by the style sheet rule `QLabel[signal=…]`. | `PillDot` is a `StatusDot` (`ui/widgets.py`): an 8px circle it paints itself, in a colour looked up in `theme.SIGNAL_COLORS`, with an `opacity` property. |
| Nothing on the pill moved. | `CollapsedView.pulse`, a `QPropertyAnimation` on that opacity: 1.0 down to 0.5 and back in 2 seconds, looping. `NotchWindow._show_session_state()` switches it on for the states in `PULSE_STATES`, which is "listening" only. |
| | The pulse stops, and the dot returns to full opacity, when the state changes, when the pill is hidden behind the expanded panel or the window is hidden, and at `shutdown()`. |

### Decisions and what they cost

- **Only "listening" pulses.** The Template pulses always, but it is a still picture of a live call. Here a moving dot means "audio is being captured now" and a steady one means it is not; "muted", "error", "idle", "stopped" and the no-session "demo" are steady in their own colour. This follows the ground rule that the UI states only what the code does. Cost: the demo preview shows no motion.
- **Same numbers as the Template.** `animate-pulse` is opacity 1 → 0.5 → 1 over 2 seconds. `PULSE_MS = 2000`, `PULSE_MIN_OPACITY = 0.5`.
- **One loop that returns to its start.** `QEasingCurve.Type.SineCurve` maps progress 0 → 1 → 0 across one loop (checked: 0, 0.5, 1, 0.5, 0 at the quarter points), so the animation goes from the start value to the end value and back inside each loop. The alternatives were three key frames with a linear ramp (a visible corner at the dimmest point) or two animations chained in a group (more objects for the same curve).
- **It runs only while it can be seen.** `CollapsedView.showEvent` and `hideEvent` call `_sync_pulse()`, which starts the animation only if pulsing is wanted and the pill is visible. Otherwise Qt's animation timer would wake the process about 60 times a second to redraw a hidden widget.
- **`start()` is not a restart.** A session error goes "error" and straight back to "listening"; a repeated "listening" state must not snap the dot back to full brightness mid-fade. `QAbstractAnimation.start()` does nothing on a running animation, and a test holds that.
- **Cost measured.** In an offscreen event loop the pulsing pill used about 38 ms of CPU per 4 seconds (about 1% of one core); steady, about 2 ms. Offscreen has no real compositor, so this is an order of magnitude, not a battery figure.

### A bug found on the way: the opacity effect lost the dot

The first version kept the `QLabel` and put a `QGraphicsOpacityEffect` on it, the usual Qt way to fade a widget, with the animation on the effect's `opacity`. All 14 tests written for it passed, and 13 deliberate breakages of the code were each caught. Then two offscreen renders of the pill were saved to look at them, one at full opacity and one at the dimmest point. The full-opacity picture had **no dot at all**.

How it was narrowed down:

1. The pixel test in the suite did the same thing (pause, go to time 0, `grab()`) and passed, so the difference had to be in what came before the grab.
2. A probe that grabbed the pill in over a dozen situations always found the dot. The one thing the failing run had and the probe did not: the event loop had run, so the window had really been painted while the dot was partly faded.
3. A four-line reproduction confirmed it. Pause the pulse at a quarter of the cycle, call `QApplication.processEvents()` once, go to time 0, grab: the brightest green in the dot's rectangle was 10 (the pill's background) instead of 211. Without the `processEvents()` it was 211.

Cause, as far as Qt's behaviour shows it: below full opacity the effect renders the label into a pixmap and remembers it together with its offset on the device it was drawn for. At exactly full opacity it takes a shortcut and replays that remembered pixmap instead of painting the label. A change of opacity alone does not throw the pixmap away, because the label's content has not changed. After an on-screen paint the remembered offset belongs to the window (the pill sits 20px in, inside the shadow margin); replayed into a `grab()` of the pill it lands outside the dot's clip, and nothing is drawn. The live window was not seen to fail, since there the device and the offset stay the same, but the saved picture was wrong, this project compares such pictures with the Mockup, and anything that later moves the pill inside its window could meet the same stale offset.

Fix: no effect at all. `StatusDot` paints one ellipse with `QPainter.setOpacity()`, so there is nothing cached and every paint is computed from the current tone and opacity. It also draws the dot as the Template does, a real 8px circle, where the glyph's size and shape depended on the font. Cost: the dot's colour is no longer chosen by the style sheet, so `theme.SIGNAL_COLORS` repeats the four `signal` colours for widgets that paint themselves. The rule `#PillDot { font-size: 10px; }` was removed with the label.

The pixel test now paints the window for real mid-fade before it checks the full-opacity picture, which is the sequence that failed.

### Tests

20 new tests in `tests/test_pulse_dot.py`: the dot pulses while listening and loops for ever; the opacity at 0, ¼, ½ and ¾ of the cycle; the drawn pixel at the dot's centre is the theme colour at full opacity and halfway to the pill's background at the dimmest point; the drawn colour in four states; a change of opacity or tone repaints the dot on screen; six other states stop the pulse and restore full opacity, and "listening" starts it again; a repeated "listening" does not restart it; no pulse without a session, also after mute and unmute; the pulse stops while the panel is expanded or the window hidden and resumes afterwards; a state that arrives while expanded is applied on collapse; and `shutdown()` stops it for good.

Each of 17 deliberate breakages of `ui/notch.py`, `ui/widgets.py` and `ui/theme.py` makes at least one test fail. Two of them first survived (no repaint after a change of opacity, no repaint after a change of tone), because a `grab()` always paints afresh; the repaint test, which counts real paint events on the shown window, was added for them. The file was run 20 times in a row without a failure.

**Suite: 672 passed, 0 failed, 0 skipped** in about 5.5 seconds, offline (`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`). The UI-only preview was also started for real and quit with Ctrl+C: exit code 0. Offscreen renders of the pill in five states were looked at: a clean circle in emerald, dimmed emerald, amber, red and grey.

### Also recorded, not built

At the owner's request the checklist has a new open item in §1.1: **drag to move the island**, press and hold it and drag it like a tab or a window. Nothing was implemented. The item lists what has to be settled first: the distance that turns a press into a drag (a click must still expand the pill), which part of the expanded panel is the handle, whether the position is remembered, how to get back to the top centre, and keeping the island on screen. Two smaller open items came out of this task: the dot inside the header's `Listening` badge does not pulse (it is a character in the badge text), and the pulse does not yet honour the system's reduce-motion setting.

### Status at the end of the session

- **Committed:** everything through the documentation audit, as `78dfc1f`.
- **Not committed:** `ui/notch.py`, `ui/widgets.py`, `ui/theme.py`, `tests/test_pulse_dot.py` and the three living files.
- **Not verified:** the pulse on a real display (smoothness, and whether it distracts during a call), and anything on Windows. Both are manual-check items.

## 2026-11-27 — New checkout set up, next task chosen (no code changed)

A setup session in a fresh checkout, `a.l.f.r.e.d-lab`, with `main` at `78dfc1f` and a clean working tree. No code file was edited.

- **What `78dfc1f` contains.** The toggle shortcut and the documentation audit that the two entries below record as "not committed" are now committed in it (`ui/notch.py`, `core/store.py`, the two test files and the three living files). The status line at the top of `TODO_CHECKLIST.md` still said otherwise and was corrected.
- **Environment.** A new `.venv` in the repo root: Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0. Built with `python3 -m venv` and `pip --no-cache-dir`, with `TMPDIR` pointing at a `.venv-tmp` folder inside the repo that was deleted afterwards, so pip wrote nothing outside the repo root. `uv` is installed on this machine but was not used, because its cache lives in the home folder.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **652 passed, 0 failed, 0 skipped** in 5.6 seconds, offline. This matches the last recorded result, so the checkout and the environment are sound before any change.
- **Working rules restated by the owner.** Concise offline pytest tests with network and audio mocked; `TMPDIR` and everything else inside the repo root; short replies with no unasked offers; the three living files kept current in detail; and any promised follow-up in its own named section at the end of a reply.

### Choosing the next task

The rule used: take the first unchecked item in `TODO_CHECKLIST.md`, top to bottom, that can be finished and proven in this environment (offline, no display, no Windows machine, no microphone). One item only.

| Order | Item (§1.1) | Verdict | Why |
| :--- | :--- | :--- | :--- |
| 1 | Check placement on real multi-monitor and high-DPI setups | Skipped | A manual check on real hardware, plus an owner decision on which screen the notch belongs on. An agent session has no display at all (`primaryScreen()` is `None` on the native platform). |
| 2 | Expand automatically on voice activity | Skipped | Needs voice-activity detection, which is itself an open item (§2.2). Building it first would be two tasks. |
| 3 | **Pulse animation on the listening dot** | **Chosen** | Self-contained in `ui/notch.py` and `ui/theme.py`, testable offscreen, and it closes a visible gap with the Template, whose dots all carry `animate-pulse`. |

What was read to scope it, without editing: the pill dot is `CollapsedView.dot`, a `QLabel("●")` named `PillDot` whose colour comes from a `signal` style property set by `show_tone()`; `_show_session_state()` is the one place that sets it. The Template pulses four dots (`design/code.html` lines 92, 111, 672, 840). Questions the task has to settle when it is built: which states pulse (only "listening", or "demo" too), how to animate a style-sheet-coloured label (an opacity effect driven by a `QPropertyAnimation`, or a timer), and how the animation stops on shutdown so the suite's leak checks stay green.

### Status at the end of the session

- **Committed:** everything through the documentation audit, as `78dfc1f`.
- **Not committed:** this entry and the matching edits to the other two living files.
- **Not verified:** unchanged from the entry below (nothing on Windows, on a real display, with a microphone or against Groq).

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

## 2026-11-26 — Baseline: the scaffold commit `c88a452`

Written on 2026-11-27 from the commit itself, so that the journal starts where the code did. `c88a452` ("Initialize ALFRED project scaffold") holds 16 files and 2,356 lines, most of them specification:

| Part | Files | State in the scaffold |
| :--- | :--- | :--- |
| Specs | `features/agency_copilot_prd (1).md`, `features/alfred_feature_architecture_manual.md`, `features/DESIGN.md`, `design/DESIGN.md` (the same file twice), `design/code.html` (1,045 lines), `design/screen.png` | Complete, and in conflict with each other on platform, colours, fonts and database |
| Notch | `ui/notch.py`, 635 lines | A static prototype: the window, the pill, four tabs of sample text, inline style strings, a table of hard-coded tab heights, `ctypes` and `keyboard` calls inside `try/except: pass`, four buttons with no handler, and `aboutToQuit` connected to `closeEvent` |
| Store | `core/store.py`, 20 lines | One `sqlite3` connection made in `__init__`, three tables created with `executescript`, `log_transcript()` and `log_advice()` only, no `close()` |
| Quoter | `core/quoter.py`, 10 lines | The three price tables and `quote()`, with `BASE.get(s, 0)` and bare dictionary lookups |
| Stubs | `core/audio.py`, `core/stt.py`, `core/llm.py`, `core/session.py`, `ui/dashboard.py` | One line each |
| Other | `context/context.md` (3 lines), `.gitignore` (8 lines) | No tests, no `main.py`, no dependency list, no README |

What ran: `python ui/notch.py` showed the notch and aborted on quit with exit code 134. Nothing else was connected to anything. Every later entry is measured against this.

## Appendix A — Repository history

| Commit | Commit clock (+05:30) | Pacific time | Parents | Subject | Contents |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `c88a452` | 2026-11-26 22:14 | 2026-11-26 08:44 | none | Initialize ALFRED project scaffold | The baseline above: 16 files, 2,356 lines |
| `9deec14` | 2026-11-27 04:39 | 2026-11-26 15:09 | none | Add current ALFRED project files | The whole phase 4 tree in one commit: 48 files, 11,494 lines, 628 tests |
| `c37c6be` | 2026-11-27 04:39 | 2026-11-26 15:09 | `9deec14`, `c88a452` | Merge GitHub scaffold into current ALFRED project | Nothing new: its tree is identical to `9deec14` |
| `16f2d78` | 2026-11-27 06:09 | 2026-11-26 16:39 | `c37c6be` | Sync collapsed pill mode label with session state (§1.1) | `ui/notch.py`, `tests/test_pill_mode_text.py`, the three living files; 638 tests |
| `78dfc1f` | 2026-11-27 15:39 | 2026-11-27 02:09 | `16f2d78` | Sync A.L.F.R.E.D. updates from a.l.f.r.e.d-next | The toggle shortcut and the documentation-audit fixes: `ui/notch.py`, `core/store.py`, two test files, the three living files; 652 tests |
| `84cb282` | 2026-11-27 16:58 | 2026-11-27 03:28 | `78dfc1f` | Sync A.L.F.R.E.D. updates from a.l.f.r.e.d-lab | The pulse on the listening dot and the documentation audit: `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/test_pulse_dot.py`, the three living files; 672 tests |

Things a reader of `git log` should know:

- **Phases 1 to 4 have no commits of their own.** The work was done in the working tree on top of `c88a452` and committed once, as `9deec14`. The journal entries, not the history, are the record of those phases.
- **`9deec14` has no parent.** It was created as a new root and then joined to the scaffold by the merge `c37c6be`. The merge kept the phase 4 side for every file, so `git diff 9deec14 c37c6be` prints nothing. The cost is a history that cannot show, file by file, how the scaffold became the application.
- **The entries below this point were written before the commits existed**, which is why several end with "not committed". Those lines were true when written; this table is where to look for what is committed now.
- **The pulse and the documentation audit are committed as `84cb282`** (corrected 2026-11-27; this bullet used to say they were in the working tree only).

## Appendix B — Every problem, with its cause, its fix and its proof

In the order they were found. "Proof" names the test that fails when the fix is taken out, or the check that was run. Test files are in `tests/`.

### Bugs in the prototype (found in phase 1, fixed in phase 2)

| # | Problem | Root cause | Fix | Proof |
| :--- | :--- | :--- | :--- | :--- |
| 1 | The app aborted on quit, exit code 134 | `aboutToQuit`, a signal with no arguments, was connected to `closeEvent(event)`. The call raised `TypeError`, and PyQt6 turns an unhandled exception in a slot into `qFatal()` | `NotchWindow.shutdown()`: no arguments, safe to call twice; `aboutToQuit` and `closeEvent` both call it | `test_notch_ui.py`: `test_about_to_quit_is_never_connected_to_close_event`, the two `test_quit_regression_…` tests, `test_run_app_starts_and_quits_cleanly`; `test_main.py`: `test_the_real_app_starts_and_quits_cleanly` (a real process) |
| 2 | Four buttons did nothing | They were created and never connected | `_connect_views()` wires every button; pages emit, the window connects | `test_every_button_has_a_handler`, `test_clicking_every_button_raises_nothing` |
| 3 | The screen-share toggle could say "hidden" while the window was visible | The Windows call sat in `try/except: pass` and its return value was ignored | `set_capture_excluded()` returns `True` only when Windows reported success; the toggle shows the real state and reverts on failure | `test_toggle_reverts_when_the_platform_refuses`, `test_toggle_always_matches_the_true_state_at_startup`; `test_platform_support.py`: `test_a_refused_call_returns_false` |
| 4 | Setting up hotkeys removed other programs' hooks, and Esc was hooked system-wide | `keyboard.unhook_all()` clears every hook in the process; a global `esc` hook fires in every application | `HotkeyManager` removes only what it added; Esc is a window shortcut | `test_unregister_all_removes_only_this_managers_hotkeys`, `test_two_managers_do_not_touch_each_others_hotkeys` |
| 5 | The store failed on a second thread and was never closed | One connection, and `sqlite3` refuses a connection used from another thread; no `close()` | One connection per thread; `close()` closes them all; `Store` is a context manager | `test_store.py`: `test_a_second_thread_can_write_and_read`, `test_concurrent_writers_lose_no_rows`, `test_close_releases_the_connections_of_every_thread` |
| 6 | Quotes were never stored | The table existed; no method wrote to it | `Store.log_quote()`, called when the user acts on a quote | `test_hardening.py`: `test_acting_on_a_quote_records_it`, `test_quote_reaches_a_real_database` |
| 7 | `quote()` raised `KeyError`, and priced an unknown service at $0 | Bare dictionary lookups, and `BASE.get(s, 0)` | Unknown names raise `ValueError` naming the value | `test_quoter.py`: the three `test_unknown_…_raises_value_error_naming_it` tests, `test_bad_inputs_are_not_reported_as_key_errors` |

### SQLite traps (found by experiment in phase 1, designed around in phase 2)

| # | Problem | Root cause | Fix | Proof |
| :--- | :--- | :--- | :--- | :--- |
| 8 | WAL was refused and foreign keys were silently off | With `autocommit=False` a transaction is already open when the PRAGMAs run | Open in autocommit mode, run the PRAGMAs and the migration, then switch | `test_wal_mode_is_active`, `test_foreign_keys_are_enforced`, `test_foreign_keys_are_enforced_on_a_second_threads_connection` |
| 9 | A schema made with `executescript` could vanish | Under `autocommit=False` it is never committed | No `executescript`; each migration step runs inside `BEGIN IMMEDIATE` … `COMMIT` with its version number | `test_creates_the_database_file_and_tables`, `test_reopening_keeps_data_and_version`, `test_prototype_rows_survive_the_upgrade` |

### Findings of the security audit (phase 2, combine step)

| # | Problem | Root cause | Fix | Proof (`test_hardening.py`) |
| :--- | :--- | :--- | :--- | :--- |
| 10 | HTML in a transcript or in model output would be rendered | `QLabel` detects rich text by itself | One label factory forces plain text | `test_every_label_in_the_window_is_plain_text`, `test_markup_in_transcript_and_advice_is_shown_literally` |
| 11 | A 20,000-character cue made the panel 6,139px tall; any target or leverage text reached the screen | `parse_advice()` had no limits | Caps on lengths and list sizes, a fixed set of leverage levels, a target range | `test_parse_advice_caps_lengths_and_counts`, and the leverage (10) and target (9) cases |
| 12 | "Copy Quote Summary" put the floor and the concession on the clipboard | The summary was built from the internal negotiation numbers | A client-safe summary: range, live quote, levers | `test_quote_summary_leaves_out_target_floor_and_concession` |
| 13 | The UI claimed things the app does not do ("Mic + system", "[Sync]") | Text copied from the Mockup | Wording changed to what the code does; a disclosure line on the Privacy tab | `test_session_status_does_not_claim_system_audio`, `test_deals_tab_title_does_not_promise_a_sync`, `test_privacy_tab_discloses_where_audio_goes` |
| 14 | The database was readable by other users | Default file mode | Folder 0700 and file 0600 when created, on macOS and Linux | `test_database_files_are_private_to_the_user` |
| 15 | The launch folder could swap the configuration | `.env` was read from the working directory | `main.ENV_FILE` is the `.env` beside `main.py` | `test_env_file_is_beside_main_not_in_the_working_directory` |
| 16 | The notch vanished on macOS when another app was active | That is what a `Tool` window does there | `WA_MacAlwaysShowToolWindow` | `test_notch_stays_visible_when_another_mac_app_is_active` |
| 17 | A huge deal value raised `OverflowError` | No upper limit before SQLite's 64-bit integer | Amounts capped at 10**12 in the form and in the store; inputs limited to 120 characters | `test_deal_inputs_are_length_limited_and_huge_values_save_nothing`, `test_store_rejects_deal_values_above_the_cap` |
| 18 | An error toast could be arbitrarily long; a context file had no size limit | No limits | 160 characters of the error; 64,000 characters per file | `test_session_error_toast_is_truncated`, `test_load_context_caps_each_file` |

### Bugs found by the independent review (phase 3)

| # | Problem | Root cause | Fix | Proof (`test_review_fixes.py`) |
| :--- | :--- | :--- | :--- | :--- |
| 19 | After a late failure the button read "Stop Listening" and did nothing, for good | `_report()` set the state to "error" even after `stop()` | The error state is set only while the session is running | `test_a_call_that_fails_after_stop_does_not_lock_the_listen_button` |
| 20 | Words from one meeting were saved into the next | A cycle that began before Stop finished after the restart | Each cycle carries the stop event of its own run and drops its result when that is no longer the current one | `test_a_chunk_heard_before_stop_is_not_logged_into_the_next_meeting`, `test_advice_that_arrives_after_stop_is_dropped` |
| 21 | Quitting while listening logged two tracebacks | The bridge looked the signal up on a deleted Qt object before its guard | The lookup moved inside the `try` | `test_session_events_after_the_window_is_deleted_log_no_errors` |
| 22 | Mute before Start Listening was not shown and could not be undone | The mute button followed only the state, and the state was still "idle" | The button also follows `session.muted` | `test_mute_pressed_before_start_listening_shows_and_can_be_undone` |
| 23 | Ctrl+C aborted the process (exit code -6) with the meeting open | `KeyboardInterrupt` raised inside a Qt slot | A SIGINT handler that calls `app.quit()`, restored afterwards | `test_run_app_quits_on_ctrl_c_and_restores_the_previous_handler`, `test_ctrl_c_while_listening_quits_cleanly_and_ends_the_meeting` |
| 24 | A bad database path gave a traceback | `Store()` errors were not caught in `main()` | One line on stderr, exit code 2 | `test_main_reports_an_unusable_database_without_a_traceback` (3 cases) |
| 25 | Text with braces after the model's JSON showed the whole reply as the cue | The reply counted as JSON only when nothing followed the object; otherwise the plain-text fallback used the whole reply | `raw_decode` reads the first object and stops | `test_parse_advice_ignores_text_after_the_json_object` |
| 26 | A microphone that failed to start left a meeting row and a "Stop" button | `start()` had already created the meeting | The window ends the meeting again and says so | `test_a_microphone_that_fails_to_start_leaves_no_half_started_meeting` |
| 27 | An empty `choices` list raised `IndexError` | `choices[0]` without a check | Treated as no advice | `test_an_empty_model_reply_is_no_advice_not_a_crash` |
| 28 | `money_short(1_000_000)` gave "$1000k" | No millions unit | "$1M" | `test_money_short_switches_to_millions` (9 cases) |
| 29 | `$2.50` became $2, and `1,,2` was accepted | `round()` on a float rounds halves to even; a loose pattern | `Decimal` with half-up rounding; commas only as thousands separators | `test_parse_money_accepts_amounts_and_rounds_halves_up` (6), `test_parse_money_rejects_misplaced_commas_and_junk` (9) |
| 30 | A very long transcript line stretched the panel | No limit on screen | 600 characters on screen; the database keeps everything | `test_a_very_long_transcript_is_shortened_on_screen_but_not_in_the_database` |

The same review seeded 25 bugs; 13 survived the suite and now have tests, among them `test_mute_stops_the_audio_source_and_unmute_restarts_it`, `test_capture_exclusion_declares_the_64_bit_safe_signature`, `test_end_meeting_keeps_the_first_end_time`, `test_the_worker_backs_off_after_each_error` and `test_stopping_the_microphone_discards_buffered_audio`.

### Problems fixed in phase 4 and after

| # | Problem | Root cause | Fix | Proof |
| :--- | :--- | :--- | :--- | :--- |
| 31 | Stop Listening froze the window for up to 5 seconds | `stop()` joined the worker on the GUI thread while a network call was in flight | `stop(wait=False)`: flags set at once, the rest on a helper thread, a "stopping" state in between | `test_nonblocking_stop.py` (13), for example `test_stop_button_does_not_wait_for_a_slow_call` |
| 32 | "stopped" could arrive before "stopping" and leave the button disabled | Two threads announced states with nothing ordering them | `_state_lock` is held while a state is set and announced | `test_stopping_is_always_reported_before_stopped` |
| 33 | A relative path in `.env` meant a different database from each launch folder | It was resolved against the working directory | Anchored to the folder of `.env`; paths from the real environment stay relative to the launch folder | Seven tests in `test_config.py`, for example `test_relative_paths_in_the_env_file_are_anchored_to_its_folder`; `test_main.py`: `test_a_relative_database_path_in_the_env_file_is_beside_the_env_file` |
| 34 | A service named twice was charged twice | `quote()` summed the list as given | Duplicates removed, order kept | `test_a_repeated_service_is_charged_once` |
| 35 | The pill always read "Live Copilot" | Its label was created inline, so nothing could reach it | `CollapsedView.sub_label` and `show_mode()` | `test_pill_mode_text.py` (10) |
| 36 | No keyboard toggle on macOS; with two listeners one press would toggle twice | The only toggle was the Windows global hook, which does not swallow the key | A window shortcut that is switched off when the global hotkey registered | The 9 tests of the in-window toggle section, for example `test_registered_global_hotkey_turns_the_window_shortcut_off` |
| 37 | An exception escaping any slot aborted the process | PyQt6 calls `qFatal()` unless `sys.excepthook` was replaced | `run_app()` installs `NotchWindow.report_unhandled` | `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running` |
| 38 | Ctrl+C did nothing in the preview until some other event woke Python (3.0 seconds in a probe) | Python runs signal handlers between bytecodes, and an idle Qt loop runs none | A 200 ms no-op timer | `test_ctrl_c_quits_while_no_python_code_is_running` |
| 39 | The window raised `AttributeError` with no screen attached | `primaryScreen()` returned `None` | `_target_rect()` keeps the position | `test_window_survives_having_no_screen` |
| 40 | Two of the app's connections could write at the same instant, the trigger of SQLite's WAL-reset bug before 3.51.3 | The worker and the GUI thread each write through their own connection | `Store._write_lock` | `test_writes_wait_for_the_single_writer_lock_and_reads_do_not` |
| 41 | The pulsing dot vanished from a saved render at full opacity | `QGraphicsOpacityEffect` replays a pixmap cached from the last on-screen paint, at that paint's offset | No effect: `StatusDot` paints itself | `test_pulse_is_visible_in_the_drawn_pill`, which paints the window mid-fade first |
| 52 | The notch stayed at its old coordinates after a resolution change, a monitor plugged in or removed, or a new primary screen | The position was computed only on expand, collapse and tab resize; no screen signal was connected | `reposition()` connected to `primaryScreenChanged`, `screenAdded`, `screenRemoved` and each screen's `availableGeometryChanged`; disconnected in `shutdown()` | `test_screen_changes.py` (35); 23 fail without the change |
| 53 | The open panel was sized for the previous content: a longer cue was cut off, "Hide details" left a gap | `natural_height()` invalidated layouts but not the cached size each parent layout keeps for a child widget, which Qt drops only when that child's `LayoutRequest` is delivered a turn later | `natural_height()` calls `updateGeometry()` on every descendant before measuring | `test_panel_sizing.py` (8); all fail without the change |

### Problems with tools and process

| # | Problem | Cause | What was done |
| :--- | :--- | :--- | :--- |
| 42 | The documentation server (Context7) never connected from Ink | "error sending request" on four attempts | Queried over HTTP directly for phase 1; the unused entry was removed in phase 3 |
| 43 | The testing agent stopped part-way through phase 2 | A file write with a malformed escape | Resumed with its remaining list; later agents were told to write in smaller pieces |
| 44 | The security agent could fix none of its 13 findings | Every one was in a file another agent owned | A combine step in which the coordinator applied them, each with a test |
| 45 | Passing tests gave false confidence twice | 557 green tests hid seven bugs; 14 green tests hid the missing dot | An independent review with seeded bugs; looking at rendered pictures |
| 46 | pytest's temp folders landed outside the repo | Python ignores a `TMPDIR` that does not exist | Create `.pytest_cache/tmp` first, then point `TMPDIR` at it |
| 47 | A key press sent by a test did not fire the `QShortcut` | On the offscreen platform `QTest.keyClick` reaches `keyPressEvent`, not the shortcut map | `keyPressEvent` applies the same rule, and tests cover both routes |
| 48 | The native Qt platform had no screen in an agent session | No display is attached | Real-display checks are listed as manual; it also exposed problem 39 |
| 49 | Reverting a file with `git stash` to prove new tests also removed other uncommitted work | A stash takes the whole file | Reverse a patch of just the change, or patch the file in memory and restore it |
| 50 | A status line said work was uncommitted after it had been committed | The line was written before `78dfc1f` and never revisited | Corrected; statements about git are now checked against `git log` |
| 51 | A recurring test routine was set up and removed three times | A local schedule has no owner and keeps costing | Removed each time; hosted CI is the open item |

## Appendix C — How the suite grew

| After | Tests | Added | New test files |
| :--- | ---: | ---: | :--- |
| Scaffold and phase 1 | 0 | | |
| Phase 2, five agents | 505 | 505 | `conftest.py`, `fakes.py`, `test_quoter.py`, `test_store.py`, `test_config.py`, `test_platform_support.py`, `test_providers.py`, `test_session.py`, `test_notch_ui.py`, `test_main.py` |
| Phase 2, combine step | 546 | 41 | `test_hardening.py` |
| Phase 3, Start Listening | 557 | 11 | `test_listening_consent.py` |
| Phase 3, independent review | 605 | 48 | `test_review_fixes.py` |
| Phase 4 | 628 | 23 | `test_nonblocking_stop.py` (13), plus 10 in existing files |
| Pill mode text | 638 | 10 | `test_pill_mode_text.py` |
| In-window toggle | 647 | 9 | none (`test_notch_ui.py`) |
| Audit against the official documentation | 652 | 5 | `test_best_practice_audit.py` |
| Pulse on the dot | 672 | 20 | `test_pulse_dot.py` |
| Following screen changes | 707 | 35 | `test_screen_changes.py` |
| Panel-sizing fix | 715 | 8 | `test_panel_sizing.py` |

The run time stayed between 3.5 and 6 seconds throughout, because nothing waits on a network, a device or a fixed sleep.
