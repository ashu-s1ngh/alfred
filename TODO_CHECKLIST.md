# ALFRED — Project Completion Checklist

Status as of 2026-11-27, after a documentation audit of the whole tree (`core/`, `ui/`, `tests/`, `features/`, `design/`, `main.py`) against this file. **217 items are done and 185 are open, of 402** (the steps listed under a finding are not counted). A read-only scan on 2026-11-27 found 22 bugs and vulnerabilities, listed in §4.1 (2 high, 6 medium, 14 low); three are fixed, all on 2026-11-27 (both high ones, the panel sized one update behind and the closed window that kept listening, and the first medium one, the session state that could be wrong after a failed call), and 19 are open (5 medium, 14 low). The code baseline is the end of phase 4 (non-blocking Stop, `.env` paths, quote de-duplication, packaging research and the GPL v3 licence decision). Added since: the pill mode text (§1.1, 2026-11-26), the in-window toggle shortcut (§2.10, 2026-11-27), four fixes from an audit against the official Python, Qt/PyQt6 and SQLite documentation (2026-11-27) and the pulse on the pill's listening dot (§1.1, 2026-11-27). One scheduled routine is running, set up at the owner's request on 2026-11-28: every hour at :51 it runs the full suite and the Semgrep scan in this chat, changes nothing, and reports only when a test fails or a new finding appears (routine `d6dedc6e321d5ca4c8c3a24a59fb37d6`; it expires after 7 days unless renewed). An earlier hourly routine for `tests/test_best_practice_audit.py` was created and deleted on 2026-11-27. `7edb4a5` adds the notch following screen changes (§1.1; 707 tests), the record of the scan and the panel-sizing fix (§4.1; 715 tests) to `84cb282` (the toggle shortcut, the audit fixes, the pulse on the dot and the documentation audit). Checked 2026-11-27 in a fresh checkout, `a.l.f.r.e.d-try`: clean working tree, 715 passed. Built there on top of it, and committed as `686eb20`: the closed-window fix (§4.1, 2026-11-27; all three steps, 727 tests), which leaves one manual check on real Windows and a real Mac display (§3); and the session-state fix (§4.1 medium, 2026-11-27; all three steps, 734 tests). A second check on 2026-11-27, of those two fixes and of the rest of the code, found 20 more items, listed in §4.2: the 5 that were defects or weak tests in the two fixes themselves were fixed at once (746 tests), and 15 are open (3 medium, 12 low). `main` is at `686eb20`, which holds all of that. Checked 2026-11-27 in a fresh checkout, `alfred` (origin `ashu-s1ngh/alfred`): clean working tree, new `.venv`, 746 passed, no code edited; the candidates for the next item are in the journal entry of that setup. Built there on top of `686eb20`, in the working tree and not committed: three privacy fixes in one session capped at an hour (2026-11-27; 772 tests). A double-click on Mute, Stop or the screen-share toggle no longer undoes itself (§4.2 medium), a new meeting no longer opens on the last client's cue, target, leverage and transcript (§4.2 medium), and a failed call stays on the pill until a call works (§4.1 medium). That leaves §4.1 at 4 of 22 fixed (18 open: 4 medium, 14 low) and §4.2 at 7 of 20 fixed (13 open: 1 medium, 12 low); the three fixes left two new open lines, one under the pill finding in §4.1 and one manual check in §3. A follow-up turn the same day closed the first of those two (a "recovered" event from the session, so silence after one failed call no longer keeps "Error" on the pill) and did step 1 of 3 of the Save finding in §4.2 (a double-click on either Save button stores one deal); 778 tests, not committed. The manual check needs a person at a real mouse and stays open. A third turn the same day finished the Save finding (steps 2 and 3: an unchanged form is saved once, and a saved form is not carried into the next meeting), which puts §4.2 at 8 of 20 fixed (12 open, all low); 790 tests, not committed. No medium finding of the second check is open; §4.1 still has 4 (a failed database write hiding the transcript, dropdown lists and tooltips in screen shares, a model target on the pill, a panel taller than the screen). A fourth turn the same day did the first step of two of those four (802 tests, not committed): a model target below the agency floor is refused and never shown, which also closes the margin-guard item in §2.6; and a transcript line or advice whose database write fails is still shown, with the failure kept on the pill. A fifth turn the same day closed both (807 tests, not committed). The pill and the cue badge were made to always show the matrix's own target, with a model's figure never displayed; that was the option recommended to the owner, and "okay go on" was read as agreement. It was not: the owner then asked to discuss, wants the model's judgement kept, and chose a third design, built in a sixth turn (817 tests, not committed). The model's price is shown as a labelled suggestion beside the target when it is at or above the floor, and a Use button makes it the target of the matrix, the live quote and the deal value; a new meeting goes back to the agency's target. A meeting whose end could not be written is ended at the next start, stop or quit, with its real end time. That puts §4.1 at 6 of 22 fixed (16 open: 2 medium, 14 low). The two medium ones left are the panel taller than the screen and the dropdown lists and tooltips in screen shares, which needs real Windows. All six of those turns are committed as `f5174ee`, where `main` now is. Checked 2026-11-27 in a fresh checkout, `alfred-alt` (origin `ashu-s1ngh/alfred`): clean working tree, new `.venv`, 817 passed, no code edited; the candidates for the next item are in the journal entry of that setup. How the totals are counted: open is the number of lines that start with `- [ ]`; done is the lines that start with `- [x]` (210) plus the one indented "Was left open" line under the pill finding in §4.1, which was counted as an item when it was opened. Built in `alfred-alt` on top of `f5174ee`, in the working tree and not committed (2026-11-27; 825 tests): step 1 of 3 of the panel taller than the screen (§4.1 medium). The window now stops at the bottom of the screen, so the buttons, the toast and the footer stay in view; text in the cards that does not fit is cut until step 2 lets the tab area scroll. The finding stays open, so §4.1 stays at 6 of 22 fixed; the one new done line is the test line in §3 (212 done with the rule above: 211 lines that start with `- [x]` plus the one indented line). Steps 2 and 3 of that finding are the item in progress. A third scan the same day, by an agent given no project history and kept from these three files (no code changed; its full report is `INDEPENDENT_BUG_SCAN_2026-11-27.md` at the repo root), made 17 findings, listed in §4.3: 11 were already in this file and 7 open lines are new (1 medium, 5 low and one line for three weak tests), which is where the 7 added open items come from. It rates two known findings higher than this file does. The owner's answer, 2026-11-27: leave them, so the screen-share popups stay Medium (§4.1) and the quote summary stays Low (§4.1). A turn after it did step 1 of 3 of the scan's medium finding (829 tests, not committed): a new meeting unticks every trade lever, so the next client's live quote, deal form and Save Deal start from the agency's target. The Smart Quoter's choices are still carried over (step 2). Totals unchanged; two findings are now in progress, the tall panel (§4.1, steps 2 and 3) and this one (§4.3, steps 2 and 3). A further turn did step 2 of it (832 tests, not committed): a new meeting also empties the Smart Quoter (no service, the first timeline and retainer), so "Copy Quote Summary" in the next meeting cannot hold or store the last client's quote. Step 3 of it, the test over every control, is left. All of that (step 1 of the tall panel, the scan and its report, steps 1 and 2 of the levers finding) is committed as `7cbd97c`, where `main` now is. Checked 2026-11-27 in a fresh checkout, `alfred-dev` (origin `ashu-s1ngh/alfred`): clean working tree, new `.venv`, 832 passed, no code edited; the totals were recounted and are unchanged. The candidates for the next item are in the journal entry of that setup: the tall panel's step 2 (§4.1), the levers finding's step 3 (§4.3) and the meeting end that is not retried on the quit path (§4.3 low, not started). The owner then said to go ahead with all three, one step each (2026-11-27; 850 tests, not committed). Tall panel, step 2: each tab sits in a scroll area, so on a capped panel the text that was cut is reached by scrolling while the header, tab bar, toast and footer stay put, and a panel that fits shows no scroll bar. The finding stays open for step 3. Levers finding, step 3: one test over every control on the tabs and the pill; the finding is closed, the one item that moved from open to done (§4.3 at 1 of 7). The meeting end not retried at quit was split into two steps and step 1 done: the stop made at quit waits for the stop under way and then retries. Two things noticed on the way are new open lines, which is where 385 comes from: a toast of the last meeting that can outlive it (§4) and a test double that starts un-muted when muted (§3). The owner then asked for big tasks to be cut into bite-sized ones on this list and done one at a time (2026-11-27; 862 tests, not committed). The tall panel's step 3 was cut into steps 3 to 9 and only step 3 done: the opening bounce no longer carries a capped or nearly full panel below the screen. Totals unchanged (steps are not counted). Next in line: tall panel step 4, and step 2 of the meeting end at quit. Asked for recommendations, the lead gave eight; the owner had them put on this list for later (§6, 2026-11-27; no code changed). Seven were already open lines and are pointed at, not counted again; one is new (slimming the living files, §5), which is where 386 comes from. The owner also said not to focus on commits (standing decisions). On "okay continue" one more step was done (2026-11-27; 867 tests): tall panel step 4, a tab always opens at its top (on opening the panel, on a tab switch, in a new meeting). Totals unchanged. Next in line: step 2 of the meeting end at quit, then tall panel step 5. The owner then asked whether the documents are up to date and for a new feature to be written down (2026-11-27; no code changed). The documents were checked against the code: 867 tests collected in 27 files, each file's count equal to its row in §3, the totals recounted. The feature is screen awareness (§2.11): a look at the screen on a key outside a meeting, automatic looks in a meeting with a setting to make them key-only, and only when the screen has changed, because each look sent to a vision model costs seconds and tokens. It is 13 new open lines, 3 of them decisions for the owner, which is where 399 comes from. Nothing of it is built. The owner then took all three proposals (2026-11-27): the key is `Ctrl+Shift+K`, a look gives a cue marked "From your screen" and in a meeting feeds the next advice, and the feature is off until switched on and then automatic in meetings. The three lines are ticked as decided, which moves 3 from open to done; the ten build lines stay open and are not to be started yet. All of the `alfred-dev` work (tall panel steps 2 to 4, step 3 of the levers finding, step 1 of the meeting end at quit, §6 and §2.11) is committed as `f9993e1`, where `main` now is. Checked 2026-11-28 in a fresh checkout, `alfred-main` (origin `ashu-s1ngh/alfred`): clean working tree, new `.venv`, 867 passed, no code edited; the totals were recounted and are unchanged. The candidates for the next item are in the journal entry of that setup: step 2 of the meeting end at quit (§4.3), then tall panel steps 5 and 6 (§4.1). The owner said to go on, one task at a time (2026-11-28; 869 tests, not committed): step 2 of the meeting end at quit is done, two tests that take a quit while listening through the window and `main()` with an end that fails once (the meeting is ended) and twice (it stays open, which is the launch repair's case, §2.5). No source file changed. The finding is closed, the one item that moved from open to done (§4.3 at 2 of 7). Next in line: tall panel step 5, then step 6. The owner then asked for any relevant MCP server or research to be used to bring the code in line with best practices (2026-11-28; no code changed). It is a second round after the audit of 2026-11-27 and is one new open line in §7, cut into ten steps, which is where 400 comes from. Step 1 is done: the plan, and the tools. The Context7 and Semgrep MCP servers are configured in Ink and signed out; a path that works was proven for each (Context7's HTTP API, the Semgrep command-line tool from PyPI). Next in that line: step 2, the Semgrep scan. Step 2 was done the same day (no code changed; 869 tests, not rerun): 405 Semgrep rules over the application code found no defect, one false positive (`_importable()` in `core/session.py`) and no secret anywhere; the report is `SEMGREP_SCAN_2026-11-28.md`. Totals unchanged. Next in that line: step 3, the lint and type baseline. Step 3 was done the same day (no code changed): ruff and mypy find no defect; 54 findings of ruff's standard rules and 30 type errors in the application were each read and are style, deliberate choices or limits of the tools. The report is `LINT_TYPE_BASELINE_2026-11-28.md`; its proposal (ruff's standard and security rules at 110 columns, no formatter yet, mypy on `core/` first) is under §4 and waits for the owner. Totals unchanged. Next in that line: step 4, the Groq calls. The owner then accepted the lint proposal and asked for the next step and for a testing manual (2026-11-28; 869 tests). Lint, step 1 of 7 (§4): the ruff settings are in `pyproject.toml`, nothing fixed yet, 67 findings to clear in later steps. §7 step 4: the Groq calls read beside Groq's documentation, no code changed, report `GROQ_CALLS_REVIEW_2026-11-28.md`. Its main finding is that the default advice model was retired for ordinary keys on 2026-08-16 (§2.4, not yet fixed); two findings are new open lines (§2.3, §2.4), which is where 402 comes from. An agent was started to write `TESTING_MANUAL.md`. Next in the §7 line: step 5, audio capture.

**Legend:** `[x]` done in the code · `[ ]` still to do. On a line that is a decision and not a feature (the spec conflicts in §5), `[x]` means decided, not built; the build item is listed separately. A *Tests:* line under a heading names the test files and the number of collected tests that cover that section (`pytest --collect-only`, 869 in all; a file can serve several sections). Source tags: **PRD** = `features/agency_copilot_prd (1).md`, **Manual** = `features/alfred_feature_architecture_manual.md`, **Design** = `design/DESIGN.md` (identical copy in `features/`), **Template** = `design/code.html`, **Mockup** = `design/screen.png`.

## Standing project decisions (set 2026-11-26)

- **Tests:** pytest, with every external LLM, audio and OS-specific call mocked, so the suite needs no API keys, microphone or logins. The full suite runs after every code change.
- **Data:** local-first, SQLite through `core/store.py`.
- **Platforms:** macOS and Windows. Windows-only APIs (screen-share hiding, global hotkeys) sit behind `sys.platform == "win32"` with fallbacks.
- **Look:** the Mockup's palette and theme, applied consistently; it overrides Design where they disagree.
- **Consent:** audio capture starts only from an explicit Start Listening button, never at launch.
- **Screen shares:** the notch is hidden from screen shares by default on Windows.
- **Licence:** ALFRED keeps PyQt6 and is distributed under GPL v3. No Riverbank commercial licence and no move to PySide6.
- **Living docs:** `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` at the repo root, updated with every change and detailed enough that a reader can follow the whole project: decisions, trade-offs, debugging steps and lessons.
- **Screen awareness (2026-11-27):** ALFRED may look at the screen. `Ctrl+Shift+K` (`⌘⇧K`) asks for a look; outside a meeting the answer is a cue marked "From your screen", in a meeting the screen is context for the next advice. Off until switched on; once on, automatic in meetings (sent only when the screen has changed), with a setting for key-only. Not built (§2.11).
- **Commits (2026-11-27):** not a focus. Work stays in the working tree; nothing is committed or pushed unless the owner asks, and no reply or plan is built around committing.
- **Working rules (restated 2026-11-27):** tests are concise and offline, with network and audio mocked; everything, including `TMPDIR`, the `.venv` and pip's temp files, stays inside the repo root. Added the same day: one checklist item at a time; a heavy or long item is split into steps under its line and done step by step; at most two agents at once, each reporting in at most three points; and, set later that day, never more than four agents, after which the work is done without them. Restated again in the `a.l.f.r.e.d-try` checkout: no code is edited until the owner picks the item, and any next step a reply mentions goes in its own named section at the end of that reply. Restated once more in the `alfred` checkout: a large or multi-part task is never done in one turn; it is split into atomic subtasks under its line here, and a turn completes only the immediate step.

Decided by the owner on 2026-11-26 in answer to the first audit's open questions, and written into this file on 2026-11-27 (the build state of each is in the section named):

- **Fonts:** standard system sans-serif and monospace fonts, with Inter and SF Pro preferred in the fallback chain. Manrope, Hanken Grotesk and JetBrains Mono are not bundled or downloaded. Not applied yet (§1.8).
- **Pricing:** the three-tier table in `core/quoter.py` stays as it is, and the code never invents a price, service or rate. **Revised by the owner 2026-11-27:** the model may suggest a price. It is shown as a labelled suggestion ("AI suggests $21k") beside the agency's target, only when it is at or above the floor, and it becomes the target only when the owner presses Use; nothing the model returns moves the matrix by itself. The owner's reason: the model can judge a price per call where a table cannot, and will do so better once it is given the agency's past deals (§2.8, open). In force (§1.3, §2.6, `apply_advice` and `use_suggested_target` in `ui/notch.py`). Before the revision the rule read "no price is ever invented, by the code or by the model".
- **Toggle hotkey:** `Ctrl+K`, `⌘K` on macOS. No `Alt+Space`. Built (§2.10); its clash with other applications' `Ctrl+K` is accepted.
- **Audio:** microphone only for now. System-audio capture stays an open item (§2.2).
- **Meeting titles:** generate a timestamped title automatically, with an optional field the user can edit. Not built (§1.2).
- **Button labels:** every literal `&` in a Qt button or checkbox label is written `&&`, because a single `&` marks a keyboard mnemonic and is drawn as an underline. Done in the code; the guarding test is still open (§3).

## Where the project stands

The notch is now a wired application. `python main.py` loads settings, opens the SQLite store, builds a session and shows the notch; every button works, quotes and deals are calculated by `core/quoter.py` and saved through `core/store.py`, and the quit crash is fixed. The audio → transcription → advice pipeline exists behind pluggable interfaces and is proven with fakes, but it has never run against a real microphone or Groq. Without an API key the app runs idle and makes no network calls. The dashboard is still a stub.

| PRD §4 implementation step | Status |
| :--- | :--- |
| 1. Native notch shell (frameless, top-center, expand/collapse) | Done |
| 2. Audio and transcription pipeline | Written and tested with fakes; not run on a real device or against Groq; microphone only |
| 3. LLM brain reading the context folder | Written and tested with a fake client; not run against Groq |
| 4. Route advice into the notch UI | Done (session events reach the labels through `ui/bridge.py`) |
| 5. Quoter view in the notch | Done (Smart Quoter and lever matrix on the Negotiation tab) |

**How the `[x]` items were checked:** the full pytest suite (869 tests, offline, Qt offscreen platform, macOS, Python 3.15.2, PyQt6 6.12.1); a real start and quit of `main.py` and of `ui/notch.py` with exit code 0; and offscreen renders of the pill and all four tabs compared with the Mockup by eye. **Not checked:** anything on Windows (screen-share exclusion, the global hotkey), real audio capture, and real Groq calls. These exist in code, are exercised only through test doubles, and have manual-check items under Testing. The same holds for a real `⌘K` press on a Mac display: the shortcut is checked by tests on the offscreen platform only.

---

## 1. Frontend / UI

### 1.1 Notch window shell (PRD §2.1, step 1)

*Tests:* `tests/test_notch_ui.py` sections window shell (23), shutdown (9) and `run_app` (3); `tests/test_pill_mode_text.py` (10); `tests/test_pulse_dot.py` (20); `tests/test_screen_changes.py` (35); `tests/test_panel_fits_screen.py` (41); `tests/test_best_practice_audit.py` (4 of its 5); `tests/test_close_ends_capture.py` (4); `tests/test_close_quits.py` (8); two Ctrl+C tests in `tests/test_review_fixes.py`.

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
- [x] The window stays visible on macOS while another application is active (`WA_MacAlwaysShowToolWindow`; a `Tool` window would otherwise hide)
- [x] Only the pill itself is clickable: the 20px transparent shadow margin around it ignores presses
- [ ] Check placement on real multi-monitor and high-DPI setups, and decide which screen the notch belongs on (it always uses the primary screen)
- [x] Follow screen changes: a change of resolution, a monitor plugged in or removed, or a new primary screen moves the notch to the top centre of the primary screen at once (`NotchWindow.reposition()`), in either state and without animation; a running expand or collapse is cut short at its end size. Before, the position was computed only when the notch resized. Done 2026-11-27 in four steps:
  - [x] Step 1: `NotchWindow.reposition()` and the screen signals in `ui/notch.py` (`primaryScreenChanged`, `screenAdded`, `screenRemoved`, each screen's `availableGeometryChanged`), disconnected in `shutdown()`
  - [x] Step 2: `tests/test_screen_changes.py` (35 tests), offscreen, with a patched screen
  - [x] Step 3: full suite (707 passed), a check that the new tests fail without the change (23 of 35 do), and a review of both
  - [x] Step 4: the three living files
- [ ] Pointer feedback on the pill (the Template brightens the border and scales the pill slightly on hover; today only the cursor changes)
- [ ] Blur behind the panel (Template `backdrop-blur-2xl`, Design "Level 4"); Qt has no cross-platform blur-behind, so the panel is a nearly opaque fill instead
- [ ] Expand automatically on voice activity (PRD §2.1)
- [x] Pulse animation on the pill's listening dot: `PillDot` is now a painted 8px circle (`ui.widgets.StatusDot`) that fades to half opacity and back every 2 seconds, as the Template's `animate-pulse`. It pulses only in the "listening" state and only while the pill is on screen; in every other state it is steady in that state's colour
- [ ] Pulse the dot in the header's `Listening` badge as well (Template line 111). There the `●` is a character inside the badge text, so it needs its own widget first
- [ ] Honour the system's reduce-motion setting: hold the dot steady when the user has asked the OS for less animation (needs a per-platform lookup)
- [ ] Replace emoji and text glyphs (`🎤`, `•`, `→`, `▾`, and the `●` in the header badge and the footer) with a real icon set as in the Mockup; the pill's dot is already a drawn circle
- [x] Pill dot colour and target follow the live session
- [x] Pill mode text follows the session (`Listening`, `Muted`, `Stopping`, `Error`, `Demo`; `Live Copilot` when idle or stopped)
- [ ] Add a way to quit the app (tray icon, menu or a quit button with a shortcut); today the frameless window has no exit control of its own. The clean exits are Ctrl+C in the terminal and, since 2026-11-27, a close request from the operating system, which ends the meeting and quits (§4.1). Quitting during a meeting should ask first
- [ ] Single-instance guard: a second launch opens a second notch on top of the first, and both write to the same database
- [ ] Drag to move the island (requested by the owner 2026-11-27, not built): press and hold the island, pill or expanded panel, and drag it to a new place, the way a tab or a window is dragged. Today a press on the pill expands it and the window is pinned to the top centre. To settle when it is built: how far the pointer must travel before a press counts as a drag (a plain click must still expand the pill), which part of the expanded panel is the handle (the header, so buttons and text fields keep their clicks), whether the position is remembered across launches and per screen, how to return to the top centre, and keeping the island fully on screen

### 1.2 Notch header and tabs (Manual §1.1–1.2)

*Tests:* `tests/test_notch_ui.py` sections object names and wiring (53, of which 39 check one named widget each), navigation buttons (6) and session bridge (8).

- [x] `A` monogram and `ALFRED` title
- [x] `● Listening` badge
- [x] Meeting context subtitle
- [x] Four tabs: Live copilot, Negotiation, Deals CRM, Privacy, with active-state styling (the `[Sync]` label was dropped: there is no sync)
- [x] `Deals DB Connected` / `Deals DB Offline` badge from the injected store
- [x] Listening badge bound to session state (listening, muted, idle, stopped, error); `● Demo` when no session is attached
- [x] Subtitle shows `session.title`
- [ ] A real meeting title, as decided: a timestamped title generated at Start Listening, plus an optional field to edit it. Today `Session.title` is the constant "Live meeting", so every meeting row and the default deal name carry the same text

### 1.3 Live copilot tab (Manual §1.3–1.4)

*Tests:* `tests/test_notch_ui.py` sections setters (9), session bridge (8) and timer (7); `tests/test_listening_consent.py` (11); `tests/test_panel_sizing.py` (8); in `tests/test_review_fixes.py` the Enter-to-copy, long-transcript and mute-before-start tests; in `tests/test_hardening.py` the plain-text and wording tests.

- [x] Status row with listening status and elapsed time
- [x] `SAY THIS NEXT · REAL-TIME CUE` card with target pill
- [x] `LEVERAGE DETECTED` card with level badge and tactical directive
- [x] `LIVE TRANSCRIPT` card (long text is shortened on screen; the database keeps it all)
- [x] `Negotiate & Estimate →` and `Save Deal` buttons
- [x] Footer: capture status (`● Mic: On/Muted/Off`), screen-share state and `Esc to collapse`
- [x] Live meeting timer from `session.elapsed`
- [x] Cue, leverage and directive shown from session advice (`apply_advice`, through `SessionBridge`); the target on the card and the pill is the matrix's own
- [x] The model's price as a labelled suggestion beside the target ("AI suggests $21k", at or above the floor only) with a `Use` button that makes it the target of the matrix, the live quote and the deal value (owner decision 2026-11-27; `tests/test_target_guard.py`). The collapsed pill does not show the suggestion
- [x] Show the latest transcript chunk from the live session
- [x] `WHY THIS SUGGESTION` accordion with rationale and source documents
- [ ] `Open full ↗` link and searchable full-transcript window
- [x] `Open Matrix →` opens the Negotiation tab
- [x] `Negotiate & Estimate →` opens the Negotiation tab with the Smart Quoter
- [x] `Save Deal` saves the deals form through `Store.save_deal()` and shows a toast
- [ ] `Visible in screen shares ▾` dropdown in the footer (the footer shows the state; changing it is on the Privacy tab)
- [x] `Enter` copies the current cue to the clipboard (while collapsed, or from the Live copilot tab; not from the other tabs, where Enter belongs to the form)
- [x] Advice that lacks a field keeps what is on screen: a reply with only a cue leaves the leverage card alone, and the rationale falls back to the bullets
- [ ] Advice history: only the latest cue is shown; earlier cues of the meeting cannot be looked at again
- [x] Idle, muted, stopped and error states shown; errors and invalid input reported as toasts
- [ ] Loading state while a transcription or advice request is in flight
- [x] `Start Listening` / `Stop Listening` button on the Live copilot tab; capture never starts at launch, and the button is disabled when no audio source is configured
- [ ] Start a meeting without audio (timer, meeting row and deal link when no key is configured)

### 1.4 Negotiation tab and Smart Quoter (PRD §2.3, step 5; Template tab 2)

*Tests:* `tests/test_notch_ui.py` sections smart quoter (10) and trade levers (8); `tests/test_quoter.py` (59); the quote-summary and quote-logging tests in `tests/test_hardening.py`; `test_max_concession_and_range_bar_follow_the_template` in `tests/test_review_fixes.py`.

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
- [ ] Quick-type commands for the quoter (PRD §2.3 allows "dropdowns or quick-type commands"; only checkboxes and dropdowns exist)

### 1.5 Deals CRM tab (Manual §1.2, §1.4; Template tab 3)

*Tests:* `tests/test_notch_ui.py` section saving deals (25); the deal-limit tests in `tests/test_hardening.py` and `tests/test_store.py`.

- [x] "Log Deal to Agency CRM & Ledger" heading, with a line saying the deal is saved to the local database
- [x] Deal name and expected value fields
- [x] `Save to Deals Database & Pipeline` button
- [x] Editable inputs, with the value prefilled from the negotiation and the name from the session title
- [x] Win probability and stage dropdowns, next-action field
- [ ] Database sync status card
- [x] Save button writes to SQLite, emits `deal_saved` and shows a toast; invalid input saves nothing
- [ ] List of saved deals with stage and probability, and editing a saved deal

### 1.6 Privacy tab (Manual §1.2, §1.4; Template tab 4)

*Tests:* `tests/test_notch_ui.py` sections mute (3) and screen-share toggle (9); `tests/test_platform_support.py` (32); the disclosure test in `tests/test_hardening.py`.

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

*Tests:* the plain-text label tests in `tests/test_hardening.py`. Nothing automated compares the look with the Mockup; that is done by eye on offscreen renders.

- [x] Dark theme with near-black surfaces and hairline white borders
- [x] Notch views follow the Mockup palette (emerald status accents, white primary buttons, near-black cards); checked by rendering each tab offscreen
- [x] Colours and styles centralized in `ui/theme.py`; no inline style strings remain in the views
- [ ] Apply the font decision: system fonts with Inter and SF Pro preferred, nothing bundled. Today `ui/theme.py` still asks for `Manrope` first in `DISPLAY` and `JetBrains Mono` first in `MONO`, and `run_app()` sets `QFont("Inter", 10)`; none of these is shipped, so Qt falls back silently (on this machine it also logs a slow lookup for a missing family, "Sans Serif", at start-up)
- [ ] Type scale: Design gives sizes, weights and letter-spacing per text role; `ui/theme.py` uses hand-picked pixel sizes close to the Template
- [ ] Apply the specified button, badge, chip, input, switch and card styles, including focus and pressed states
- [ ] Keyboard focus order and accessible names for controls

---

## 2. Backend / Database

### 2.1 Project foundation

*Tests:* `tests/test_main.py` (12), `tests/test_config.py` (70), and the import checks in `tests/test_providers.py` and `tests/test_platform_support.py` (importing `core` pulls in no optional package and no Qt).

- [x] Folder layout: `core/` and `ui/` packages, `context/`, `tests/`, `design/`, `features/`
- [x] Dependency manifest: `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`. PyQt6 is the only required package; `groq`, `sounddevice` and `keyboard` are optional extras
- [x] Single entry point `main.py` (settings → store → session → notch); `python ui/notch.py` still works as a UI-only preview
- [x] Configuration loading in `core/config.py` from environment variables and a `.env` beside `main.py` (API key, models, database path, context folder, chunk length, screen-share default)
- [x] Logging instead of `print` (the two `print` calls left are `main()`'s one-line errors on stderr before exit code 2)
- [x] The `.env` reader is strict and quiet: at most 64 KB, UTF-8 (a byte-order mark is accepted), `export` prefix, quoted values, trailing comments; a malformed line is skipped with a warning that gives the line number and never the content; an unknown `ALFRED_*` name is warned about
- [x] Every setting is validated with an error that names the variable and never echoes the value: key (printable, at most 512 characters), model ids (at most 128), paths (no control characters), chunk length (1 to 60 seconds, finite), the screen-share flag (`1`, `0`, `true`, `false`)
- [ ] Configure logging: nothing calls `logging.basicConfig()` or adds a handler, so warnings and errors reach stderr through Python's last-resort handler and `info` messages are lost; there is no log file
- [ ] `pyproject.toml` has no `[build-system]` table, and `pip install .` has never been tried
- [x] Windows-only code lives only in `core/platform_support.py`, behind `sys.platform == "win32"`, with truthful return values

### 2.2 Audio capture (PRD §2.2, step 2)

*Tests:* the audio tests in `tests/test_providers.py` (fake `sounddevice` module), and in `tests/test_review_fixes.py` the mute, buffered-audio and speech-after-mute tests.

- [x] Microphone capture (`SoundDeviceAudioSource`; written and tested with a fake device, not yet run on a real one)
- [x] Bounded memory: at most 8 finished chunks wait in a queue (40 seconds at the default length); when transcription falls behind, the oldest chunk is dropped and the newest kept
- [x] Stopping or muting throws away audio that was buffered but not yet transcribed, and a failed device start is reported as `AudioUnavailable`
- [ ] Tell the user when audio is being dropped because transcription is behind (it is silent today, with no log line and no counter)
- [ ] System audio loopback capture on both platforms (WASAPI on Windows; CoreAudio or a loopback device on macOS). Deferred by decision: microphone only for now
- [x] Background worker thread reading chunks of `ALFRED_CHUNK_SECONDS` (default 5)
- [ ] Device discovery, selection and disconnect handling
- [x] Mute and unmute
- [x] Pluggable `AudioSource` interface with `FakeAudioSource`
- [ ] Voice-activity detection to skip silence and trigger the notch

### 2.3 Transcription (PRD §2.2, step 2)

*Tests:* `tests/test_providers.py` (68 across audio, transcription, advice and context).

- [x] Groq Whisper client sending WAV-wrapped chunks (`GroqTranscriber`; tested with a fake client, not yet run against Groq)
- [x] Transcribed text delivered to the notch and the database (replaces the PRD's console print)
- [x] Speaker label from the audio source (`system` → client, `mic` → you)
- [ ] Real speaker attribution: only the microphone is captured, so every line is labelled "you"
- [ ] Stitch overlapping chunks and drop duplicates
- [x] Request timeout, one retry, and provider errors reported without stopping the session
- [x] An empty chunk makes no request; the worker waits 1 second after any failure before the next chunk
- [ ] Rate-limit back-off and behaviour when offline for a long time
- [ ] Language hint for transcription (no `language` is sent, so Whisper detects it for every chunk)
- [ ] Chunks shorter than 10 seconds are billed as 10 (§7 step 4, G5): Groq's minimum billed length for a transcription is 10 seconds and the default chunk is 5 (`DEFAULT_CHUNK_SECONDS` in `core/config.py`), so the audio is paid for twice. To be decided together with the latency measurement (§3, §6 R5): a longer chunk costs less and answers later

### 2.4 LLM guidance (PRD §2.2, step 3)

*Tests:* `tests/test_providers.py`, the `parse_advice` limit tests in `tests/test_hardening.py` (21), and the trailing-text and empty-reply tests in `tests/test_review_fixes.py`.

- [x] System-prompt builder that reads the `context/` folder
- [x] Groq chat call producing advice (`GroqAdvisor`; tested with a fake client, not yet run against Groq)
- [ ] Confirm the default model IDs (`whisper-large-v3-turbo`, `llama-3.3-70b-versatile`) against what Groq serves today. **Answered 2026-11-28 (§7 step 4, G1), not yet fixed:** `whisper-large-v3-turbo` is current; `llama-3.3-70b-versatile` was shut down for free and developer-tier keys on 2026-08-16 and is listed as an enterprise model, so with a normal key every advice request would fail. Groq's replacement is `openai/gpt-oss-120b` (or the cheaper `openai/gpt-oss-20b`). To change: `DEFAULT_LLM_MODEL` in `core/config.py`, `.env.example`, and the tests and documents that name the model. `ALFRED_LLM_MODEL` in `.env` overrides it today
- [ ] Token limit and JSON response mode on the chat request (check the parameter names in Groq's current API)
- [x] Structured output parsed by `parse_advice()`: cue, bullets, target, leverage, directive, rationale, sources, all length-limited
- [x] The system prompt tells the model that the transcript is data and not instructions, and to take services and prices only from the context and say so when the context is silent (the wording itself has no test; see §3)
- [x] A reply that is not JSON still works: the first line becomes the cue and lines starting with `-`, `•` or `*` become bullets
- [x] Rolling transcript window (last 12 lines), cleared at the start of each meeting
- [ ] Debounce: advice is requested for every transcribed chunk
- [ ] Tell a failure that will not pass from one that may (§7 step 4, G6): `GroqAdvisor.advise` and `GroqTranscriber.transcribe` catch every exception alike, and the worker tries again with the next chunk after 1 second. A wrong key (401), a model that is not served (404, 400) or a bad request fails the same way for the whole meeting, about 12 times a minute, with the provider's text in a toast. The SDK raises typed errors (`AuthenticationError`, `NotFoundError`, `BadRequestError`; `RateLimitError`, `APIConnectionError`, `APITimeoutError`). To do: stop asking after a failure that cannot pass and say which it is (the key, the model); keep the present behaviour for the rest
- [x] Timeout and one retry on the chat request; an empty reply or text after the JSON object is handled

### 2.5 Session orchestration (PRD step 4)

*Tests:* `tests/test_session.py` (33), `tests/test_nonblocking_stop.py` (13), `tests/test_review_fixes.py` (48 in all, most of them about stop, restart, mute and quit), `tests/test_session_state_truth.py`, and the worker-thread test in `tests/test_notch_ui.py`.

- [x] Pipeline: audio → transcription → store → LLM → store → UI (`Session.step()`)
- [x] Qt signals delivering transcript, advice, state, errors and "recovered" from the worker thread (`ui/bridge.py`)
- [x] Meeting lifecycle: start, stop, mute, elapsed time, title, meeting row in the database
- [x] Persist every transcript chunk and advice set through `Store`
- [x] Stop, restart and mute are race-safe: a result that arrives after Stop or from the previous meeting is dropped, and a late failure cannot leave the session in "error"
- [x] A microphone that fails to start ends the meeting again and re-enables Start Listening
- [x] Stop Listening returns at once: `Session.stop(wait=False)` releases the microphone, waits for the worker and closes the meeting on a helper thread, with a "stopping" state until it is done; `start()` is refused meanwhile
- [x] A subscriber that raises is logged and reported as an `error` event; it cannot stop the pipeline or the other subscribers (in the code; no test raises from a subscriber yet, see §3)
- [ ] Close meetings left open by a crash: a meeting whose process died keeps `ended_at` empty for ever, and nothing at start-up ends or marks it. The same repair is the only thing that ends a meeting whose end write failed and whose retry at quit failed too: the process is gone and the list of failed ends was in memory (§4.3 F8, pinned by `test_a_quit_whose_retry_fails_too_exits_and_leaves_the_meeting_open`)
- [ ] `Session` has no unsubscribe; the UI bridge drops late callbacks itself
- [ ] `start()`, `stop()` and `set_muted()` are safe only when one thread calls them (noticed 2026-11-27 while fixing the session state, by reading; not reproduced). `set_muted(False)` reads "running", releases the lock and then starts the audio source; a `stop()` from a second thread in that gap would be followed by the source starting again after the meeting has ended. Today all three are called from the GUI thread only, so it cannot happen; it matters the day a hotkey thread or a second window calls them
- [ ] Persist the full advice (cue, target, leverage, rationale); only the bullets are stored
- [ ] End-of-meeting summary and action items

### 2.6 Pricing engine (PRD §2.3)

*Tests:* `tests/test_quoter.py` (59), including all 63 combinations of a non-empty service selection, a timeline and a retainer against the prototype's formula.

- [x] `core/quoter.py`: `quote(services, timeline, retainer)` returning low, high, build cost and monthly support (3 services, 3 timelines, 3 retainer lengths)
- [x] Input validation: unknown service, timeline or retainer raises `ValueError`
- [x] A service named more than once in `quote()` is charged once (decided 2026-11-26)
- [ ] Cover the full service catalog in PRD §1 (B2B SaaS, internal tools, custom apps, video editing, marketing, 3D modeling)
- [ ] Rush multipliers and margin calculation (Manual §1.4)
- [x] Negotiation model: `negotiate()` with target, floor, concession, headroom and three trade levers
- [x] Margin guard: `below_floor` on the negotiation result
- [x] Margin guard for model-suggested targets: an advice target below the floor is refused in `apply_advice` (`ui/notch.py`) and never displayed (done 2026-11-27; §4.1, the model-target finding, step 1)
- [ ] Load prices from `context/` so the quoter and the LLM share one source

### 2.7 Local database

*Tests:* `tests/test_store.py` (64), the single-writer test in `tests/test_best_practice_audit.py`, and the file-mode test in `tests/test_hardening.py`.

- [x] `core/store.py`: SQLite database with `transcripts`, `advice`, `quotes`, `meetings` and `deals` tables (schema version 2)
- [x] `log_transcript()` and `log_advice()`
- [x] `log_quote()`, called when the user acts on a quote (`Log Deal` or `Copy Quote Summary`)
- [x] `meetings` table, with transcripts, advice and quotes linked to a meeting
- [x] `deals` table (name, value, probability, stage, next action, meeting)
- [ ] `action_items` table
- [x] Read methods: `list_meetings`, `recent_transcripts`, `latest_advice`, `list_quotes`, `list_deals`, `pipeline_summary`
- [ ] Transcript search
- [ ] Use the read methods somewhere: `list_meetings`, `recent_transcripts`, `latest_advice`, `list_quotes`, `list_deals` and `pipeline_summary` are called only by tests until the dashboard or a deals list exists
- [ ] Export or back up: a meeting (transcript and advice) as a file, and a copy of the database
- [x] Safe use from worker threads: one connection per thread; four threads writing at once lose no rows
- [x] Connection setup in one place: PRAGMAs (`journal_mode=WAL`, `foreign_keys=ON`) in autocommit mode, then `autocommit=False`, with a 5-second busy timeout
- [x] One writer at a time inside the process (`Store._write_lock`); reads are not blocked. This also keeps two of the app's own connections from writing or checkpointing at the same instant, the trigger of SQLite's WAL-reset bug before 3.51.3
- [x] Every write wrapped in `with conn:`; `Store.close()` and context-manager support so connections never leak
- [x] Schema versioning and migrations with `PRAGMA user_version`; a prototype database upgrades in place without losing rows
- [x] Configurable database location (`ALFRED_DB_PATH`); default is the per-user data folder

### 2.8 Context and retrieval (PRD §3)

*Tests:* the `load_context` and `build_system_prompt` tests in `tests/test_providers.py` and the size-cap test in `tests/test_hardening.py`.

- [x] `context/context.md` filled with sample services, pricing rules and negotiation limits (taken from `core/quoter.py` and the Mockup; replace with real data)
- [ ] Add `pricing_rules.md`, `agency_services.md` and `past_deals.md` named in the Manual
- [ ] Save past meeting summaries into `context/`
- [ ] Re-read the context while running: the prompt is built once, in `build_session()`, so an edited file takes effect only at the next launch
- [ ] Lightweight retrieval over the context folder (today every file goes into the prompt whole, up to 64,000 characters each)

### 2.9 Deals, CRM and dashboard data (Manual §1.4, §2)

- [x] Save Deal: record with name, value, probability, stage, next action and meeting link
- [ ] Attach the quoted range, a transcript snapshot and action items to a saved deal
- [ ] Decide whether call audio is ever kept (the Manual's Meetings page lists audio recordings); today audio exists only in memory and is never written to disk
- [x] Deals ledger in local SQLite through `core/store.py`; the header badge reflects whether a database is connected
- [x] Pipeline value, weighted value and deal counts (`Store.pipeline_summary()`; not shown anywhere yet)
- [ ] Revenue history and projection series
- [ ] Next-action queue with sync state
- [ ] Recent meetings index with status tags
- [ ] Calendar or meeting-URL integration for the meeting title and `+ New meeting`
- [ ] Projects, quote templates and knowledge data behind the sidebar pages

### 2.10 Shortcuts (Manual §3)

*Tests:* `tests/test_notch_ui.py` sections hotkeys (4) and in-window toggle shortcut (9); the `HotkeyManager` tests in `tests/test_platform_support.py`.

- [x] In-app toggle shortcut for macOS: `NotchWindow.shortcut_toggle`, a window-level `QShortcut` on `Ctrl+K`, which Qt delivers as `⌘K` on macOS. It works while the notch is the active window, on every platform, and is switched off when the system-wide hotkey registered, so one press never toggles twice. The pill's tooltip names the key.
- [ ] System-wide toggle on macOS: `⌘K` reaches the notch only while it is the active window; a toggle from another application needs a macOS hotkey API (and possibly the Accessibility permission)
- [ ] Handle a failed hotkey registration (the result of `HotkeyManager.register()` is ignored)
- [ ] `⌥Q` opens the Smart Quoter
- [ ] `⌥M` mutes and unmutes capture
- [ ] `⌘S` saves the active proposal

### 2.11 Screen awareness (requested by the owner 2026-11-27; nothing built, no tests yet)

**What the owner asked for.** ALFRED should know what is on the screen. Outside a meeting it looks when a shortcut key is pressed. In a meeting it looks without the key, and a setting can make the key necessary in meetings too. The owner asked whether looking all the time would be too heavy.

**The answer on cost, which shapes the design.** Taking a picture of the screen is cheap: it takes milliseconds and stays on the machine (not measured here yet). What costs is each look that is sent: an image upload and a call to a vision model, which takes seconds, uses far more tokens than a line of transcript, and counts against Groq's rate limits. It also sends whatever is on the screen to Groq, other windows included. So "all the time" is wasteful and "only on a key" is not necessary: in a meeting ALFRED takes a small picture often, compares it with the last one, and sends a look only when the screen has changed and not more often than a set interval.

**What it needs that is not there today.** The advice model (`llama-3.3-70b-versatile`) reads text only, so a look needs a vision-capable Groq model; the stack stays PyQt6 and Groq. There is no settings screen: settings come from `.env`, and the Privacy tab holds the switches. On macOS there is no system-wide hotkey yet (§2.10) and a screen grab needs the Screen Recording permission.

Settled by the owner on 2026-11-27 ("lets go with your recommendation", in answer to these three proposals; `[x]` here means decided, not built):

- [x] **The key:** `Ctrl+Shift+K` (`⌘⇧K` on macOS), beside the toggle's `Ctrl+K`
- [x] **What a look gives back:** outside a meeting, a short cue on the Live copilot tab about what is on screen, marked "From your screen"; in a meeting, the screen as extra context for the next advice
- [x] **The starting state:** the feature is off until switched on, because the screen goes to Groq; once on, looks in a meeting are automatic, and the setting turns them back to key-only

To build, one bite at a time, each with fakes and no real screen or network in the tests. Not started: the owner said to write the decisions down and not to implement yet (2026-11-27):

- [ ] A screen source: an interface in `core/` that returns one frame as image bytes, with a fake for tests; the real one grabs the primary screen through Qt and lives in `ui/`, because `core/` never imports PyQt. The frame is scaled down before it leaves the function
- [ ] A vision provider beside the advisor in `core/llm.py`: one frame and the system prompt to a vision-capable Groq model named by a new setting (`ALFRED_VISION_MODEL`; check the name against Groq's current list), with the 30-second timeout and the key-stripping the other providers have
- [ ] The key, `Ctrl+Shift+K`: an in-window shortcut, the system-wide hotkey on Windows through `HotkeyManager`, and a button on the notch for macOS, where the key works only while the notch is active
- [ ] Show a look: outside a meeting its text as a cue on the Live copilot tab, marked "From your screen"; in a meeting the look goes into the next advice request as context and is not shown by itself; treated as untrusted text like everything a model returns
- [ ] Looks in a meeting without the key: a timer that compares a small greyscale copy of the screen with the last one sent and sends a look only after a change, at most once per interval; never while muted, stopping or stopped
- [ ] The setting: `ALFRED_SCREEN_IN_MEETINGS` (`off`, `key`, `auto`) in `.env`, `off` when it is not set, and a switch on the Privacy tab that shows the state in words; switched on, it starts at `auto`
- [ ] Privacy: the Privacy tab's disclosure and the Start Listening tooltip say that the screen is sent to Groq when the feature is on; a mark on the pill while a look is being sent; frames are never written to disk; the notch itself is kept out of the frame; "Where the data goes" in the walkthrough updated
- [ ] macOS: notice a grab the system refused (the Screen Recording permission) and say so in the window; the permission text for a packaged build
- [ ] A cost guard: the longest side of a frame capped, JPEG, a cap on looks per minute, and the number of looks and their time written to the log
- [ ] The real numbers: seconds and tokens per look, measured in the real call of §6 R1; the interval and the caps set from them

---

## 3. Testing

869 tests pass offline in about 10 seconds on a quiet machine (`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`). No test needs an API key, microphone, network or login. There is no CI yet, and the suite has only ever run on macOS with Python 3.15.2.

| Test file | Tests | What it proves |
| :--- | ---: | :--- |
| `tests/test_notch_ui.py` | 186 | The window: shell 23, object names and wiring 53, navigation 6, Smart Quoter 10, levers 8, saving deals 25, setters 9, session bridge 8, timer 7, mute 3, screen-share toggle 9, hotkeys 4, in-window toggle 9, shutdown 9, `run_app` 3 |
| `tests/test_config.py` | 70 | Defaults, every variable, the `.env` parser, precedence, anchored paths, secrets never echoed, data folder per platform |
| `tests/test_providers.py` | 68 | Audio source, transcriber, advisor, prompt builder, `parse_advice`, key redaction, lazy imports |
| `tests/test_store.py` | 64 | Schema, WAL, foreign keys, every method, threads, migration, closing, hostile input |
| `tests/test_quoter.py` | 59 | `quote()` and `negotiate()` arithmetic, bad inputs, immutability |
| `tests/test_review_fixes.py` | 48 | The independent review: races around stop, restart, mute and quit; money formats; bad database paths; seeded bugs |
| `tests/test_hardening.py` | 41 | The security audit: plain-text labels, bounded model output, client-safe summary, wording, file modes, caps |
| `tests/test_screen_changes.py` | 35 | The notch follows the screen: each of four signals, both states, a new screen area, a running animation, no screen, a screen added later, shutdown |
| `tests/test_session.py` | 33 | The pipeline step by step, errors, mute, elapsed time, the worker thread, `build_session()` |
| `tests/test_platform_support.py` | 32 | The Windows calls on `win32`, `darwin` and `linux`, and `HotkeyManager` |
| `tests/test_pulse_dot.py` | 20 | The pill's pulsing dot |
| `tests/test_nonblocking_stop.py` | 13 | Stop Listening without blocking the window |
| `tests/test_main.py` | 12 | `main()` wiring, exit codes, a real start and quit in a subprocess |
| `tests/test_listening_consent.py` | 11 | Capture starts only from the button |
| `tests/test_pill_mode_text.py` | 10 | The pill's mode text |
| `tests/test_panel_sizing.py` | 8 | The open panel fits new text in the same turn: cue, transcript, leverage, rationale, shrinking, "Hide details", a panel expanded before its first show, `natural_height()` on a nested card |
| `tests/test_best_practice_audit.py` | 5 | No screen, Ctrl+C while idle, a failing slot, the single-writer lock |
| `tests/test_close_ends_capture.py` | 7 | Closing the window ends capture: the session is stopped without waiting, a real session releases the microphone and ends its meeting row (listening, muted, or in "error" after a failed un-mute), a stop that raises does not block the close, a clean-up that raises still ends capture and quits, the preview closes without a session |
| `tests/test_close_quits.py` | 8 | Closing the window quits the app: stop then quit in that order, the three ways a close arrives from the window system, the preview, `run_app()` returning on a close, a close outside the event loop leaving the next loop alone, and the real `main.py` in a subprocess closed while listening (exit code 0, meeting row ended) |
| `tests/test_session_state_truth.py` | 16 | The state says what the microphone is doing after a failure: a call that fails after a mute ends "muted", a microphone that failed at start is never read, the three-row rule of `_resting_state()`, the microphone flag checked against the microphone after each of six steps, a subscriber that stops the session on an error, a meeting started while an old failure is being reported; a failed un-mute never shows "listening" and never reads the closed device, it can be tried again, and the window shows the error and resumes on the next click; a failure from the previous meeting's call changes nothing in the new meeting, listening or muted; a mute or un-mute that lands while a failure is being reported keeps the last word, in both directions |
| `tests/test_double_click.py` | 13 | A double-click counts as one click on Mute, Stop, Start, the screen-share toggle and the two Save buttons (one deal row): the event sequence a window system sends, a third fast click, a click after the interval, a dropped click not restarting the interval, a real session's microphone staying closed |
| `tests/test_new_meeting_clean.py` | 14 | A new meeting opens on the placeholders: all seven labels, Enter not copying the old cue, the last meeting readable until then, a refused start keeping the view, the view cleared before `start()`, a real second meeting. The trade levers (4, §4.3 step 1): none ticked in a new meeting, Save Deal storing the agency's price, a typed deal value kept, a refused start keeping the levers. The Smart Quoter (3, §4.3 step 2): empty in a new meeting, the copied summary holding no old quote and storing no quote row, a refused start keeping the quote. Every control (1, §4.3 step 3): after every checkbox, dropdown and field on the tabs was moved and a deal saved, a new meeting differs from a first one only in the open details |
| `tests/test_call_failure_visible.py` | 14 | A failed call stays on the pill and the status line, the microphone still reported as on, cleared by the session's "recovered" event (announced once, never without a failure or without a call, never carried into a new meeting) and not by a transcript or advice alone, by a mute or un-mute and by a new meeting, nothing marked outside a meeting, a real session that fails and then works |
| `tests/test_save_deal_once.py` | 12 | One deal per form: a second save of an unchanged form writes nothing and says so, a changed form or another meeting is a new deal, a failed save is not remembered; a saved form is cleared when the next meeting starts, while an edited or never-saved one, and a refused start, keep it |
| `tests/test_target_guard.py` | 18 | The model's price: refused below the floor (toast, log, cue kept); shown as "AI suggests …" at or above it without moving the pill, the badge or the matrix; not shown when it equals the target; gone with the next advice and with a new meeting. The Use button: there only with a suggestion; one click moves the target in all five places; the levers trade from it; a forced figure below the floor is not applied; a new meeting returns to the agency's target and keeps a typed deal value; the panel is sized for the row with and without the button |
| `tests/test_store_failure_visible.py` | 11 | A failed `log_transcript` or `log_advice` still shows the line and the advice and still asks the advisor; the error is reported; the step is not announced as recovered; the window shows the line and keeps "Error" on the pill until a write works; a meeting whose end failed is ended at the next start, at a later stop and by the stop made at quit while the first is still under way (§4.3, F8 step 1), with its real end time, quietly if the retry fails; `Store.end_meeting(ended_at=)`; a quit while listening taken through the window and the real `main()`: an end that fails once is written by `main()`'s stop, one that fails twice leaves the meeting open with a log line and exit code 0 (§4.3, F8 step 2) |
| `tests/test_panel_fits_screen.py` | 41 | The open panel never reaches below the screen: the window ends at the bottom of the available area, the header, tab bar, toast and footer stay in view at full size, an opening and a move to a smaller screen are capped, a panel that fits keeps its natural height, a bigger screen gives the height back, a screen shorter than the pill. Scrolling (16, §4.1 step 2): no text cut on a capped panel, the whole tab reachable by scrolling, the chrome not moving, each of the four tabs scrolling on a 330px screen, no scroll bar when a tab fits or while a fitting panel opens, the bar going when the screen grows or the content shrinks, a 300-character word not widening the tab. The opening (12, §4.1 step 3): a capped panel and a nearly full one never dip below the screen on the way open, the bounce is kept where there is room, a content change does not bounce. The scroll position (5, §4.1 step 4): a reopened panel, a tab that is switched to and a new meeting start at the top; a refused start and new text keep the place |
| **Total** | **869** | Counted with `pytest --collect-only` on 2026-11-28 |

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
- [x] Panel-sizing tests (`tests/test_panel_sizing.py`, 8 tests): each of the four text setters grows the panel in the same turn with no label shorter than its text, shorter text shrinks it back, "Hide details" leaves no gap, a panel expanded before its first show has the same height, and `natural_height()` sees text changed inside a nested card. All 8 fail without the fix
- [x] Close-ends-capture tests (`tests/test_close_ends_capture.py`, 4 tests): a close stops the session with `wait=False`; with a real `Session` and database the microphone is released and the meeting row gets its `ended_at`; a `stop()` that raises is logged and the window still closes; the preview window, which has no session, closes as before. The first three fail without the change; the fourth is a guard
- [x] Session-state tests (`tests/test_session_state_truth.py`, 16 tests from 12 functions after the second check of 2026-11-27 added 9, see §4.2): with a microphone double that knows whether it is open (`FlakyMic`), a failed un-mute leaves the state at "error" and the session muted, with no read from the closed device; a second un-mute opens the microphone and shows "listening"; and in the window the badge reads `● Error`, the button keeps "Resume listening", and the next click resumes. Added in step 2: a meeting is stopped while its call hangs, a new meeting starts, and the old call then times out; the new meeting sees no state change and no error, whether it is listening or muted, and the failure is logged by its type only. Added in step 3: a call fails, and at the instant the report is about to put the state back a second thread un-mutes (or, in the other case, mutes); the click's state must be the one left standing, with the microphone to match. All 7 fail without their change
- [x] Close-quits tests (`tests/test_close_quits.py`, 8 tests from 6 functions): a close stops the session and then asks the application to quit, in that order; the same when the request comes from outside the window's own code, in three forms (a close event sent to the native window, the native window closed, a quit request sent to the application; added in step 3, all three fail without the fix); the preview window asks too; `run_app()` returns 0 when its window is closed; a close made while no event loop runs (as pytest-qt does after each test) does not end the next loop; and the real `main.py`, started in a subprocess and closed while listening, exits with code 0 and an ended meeting row. Seven fail without the change (the subprocess one by timing out: the process never exits); the close outside the event loop is a guard
- [x] Panel-fits-the-screen tests (`tests/test_panel_fits_screen.py`, 8 tests from 7 functions; step 1 of the §4.1 finding): on a patched 1366 × 768 laptop screen with 728 usable pixels, a panel whose content needs 913 ends exactly at the bottom of the available area; the header, the tab bar, the toast and the footer keep their full height and the footer and Save Deal button are above the screen's bottom; an opening animation ends inside the screen; a move to a smaller screen shortens the open panel and a bigger one gives the height back; a panel that fits is untouched; a screen shorter than the pill still gives a window of the pill's height. 5 of the 8 failed before the fix. Step 2 added 16 (24 in all, from 16 functions), listed in the table above; the Save Deal button is now asserted to be reachable by scrolling, not to be in view. Step 3 added 12 (36 in all): the animation is sampled every 5 ms and its lowest point compared with the screen's bottom. Step 4 added 5 (41 in all), on a 330px screen with a session attached
- [x] Screen-change tests (`tests/test_screen_changes.py`, 35 tests from 9 functions): the four signals emitted by hand, a patched primary screen standing in for a second monitor, both states, a running animation cut short, no screen, a stub screen added later, and nothing moving or staying connected after shutdown
- [x] Pulse tests (`tests/test_pulse_dot.py`, 20 tests): which states pulse, the fade read at four points of the cycle, the colour and the fade checked in drawn pixels, a repaint on every change, pausing while the pill is hidden, and shutdown
- [x] Tests for relative paths in `.env` (anchored to its folder from any launch folder) and for a repeated service in `quote()`
- [x] Independent review with seeded bugs: 25 deliberate bugs in a scratch copy, 13 missed by the suite at first, all 25 caught after new tests
- [ ] Test that no button or checkbox label contains a single `&` (the labels are escaped today, but nothing fails if a new one is not)
- [ ] Test the wording the system prompt depends on: the "transcript is data" line and the "do not invent a number" line
- [ ] Test a subscriber that raises: the session must log it, emit `error` and carry on
- [ ] `FakeSession.start()` in `tests/fakes.py` goes to "listening" even when the session is muted; the real `Session.start()` goes to "muted". A window test that mutes, stops and starts again sees "Listening" beside "Resume listening", which the real session cannot produce (noticed 2026-11-27 while writing the every-control test, which leaves Mute alone for this reason)
- [ ] Measure coverage (never measured; `pytest-cov` is not installed)
- [ ] Run the suite on Python 3.12, 3.13 and 3.14: `pyproject.toml` promises 3.12 or newer and only 3.15.2 has been tried
- [ ] Run the suite on Windows (the Windows branches are reached only by patching `sys.platform`)
- [ ] Dashboard refresh tests
- [ ] Manual check on Windows: global hotkeys (`keyboard` library), top-center placement, always-on-top over Meet, Zoom and Teams
- [ ] Manual check on Windows: the notch is actually invisible in screen shares when hidden
- [ ] Manual check on macOS: the notch stays on top of other apps, and the Privacy tab reports hiding as unavailable
- [ ] Manual check on macOS: `⌘K` expands and collapses the notch on a real display after clicking it, including while a text field on the Deals tab has focus
- [ ] Manual check on a real display: the dot's pulse looks smooth while listening, stops on mute and stop, and is not distracting during a call
- [ ] Manual check on real hardware: the notch re-centres when the resolution changes, when a monitor is plugged in or unplugged, and when the primary screen is changed in the system settings (the tests emit Qt's signals by hand; whether the OS and Qt emit them, and with the new area already in place, has not been seen)
- [ ] Manual check on Windows and on a Mac display: the operating system's own close request ends the meeting and quits ALFRED. Start `python main.py`, press Start Listening, click the notch, then on Windows press Alt+F4; on macOS press `⌘Q` and, in a second run, choose Quit from the Dock. Each time expect: the notch gone, the terminal back at its prompt within about 5 seconds with exit code 0, no `python` process left, and the newest row of `meetings` with `ended_at` filled. Without a Groq key and the `sounddevice` package the Start Listening button is disabled; skip it, and the check then covers the quit alone (window gone, prompt back, exit code 0). To keep the database inside the repo for the check, start it as `ALFRED_DB_PATH="$PWD/.pytest_cache/tmp/alfred.db" .venv/bin/python main.py`. If a key does nothing at all (a frameless `Tool` window may not be offered Alt+F4), note that: the notch then stays on screen, which is safe. The tests send these requests by hand on the offscreen platform; whether each system issues them to this window has not been seen
- [ ] Manual check with a real mouse and a trackpad, on Windows and on a Mac display: double-click Mute listening, Stop Listening and "Hide island in screen share"; each must end muted, stopped and hidden. Also hold Space on each while it has focus. The tests send Qt's own event sequence on the offscreen platform only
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
  - Baseline taken 2026-11-28 (§7 step 3, `LINT_TYPE_BASELINE_2026-11-28.md`). **Decided by the owner 2026-11-28** ("go on with ur recommendation"): ruff with its standard rules plus the security rules at line length 110; no formatter for now (it would change 1,523 lines in 37 files); mypy in standard mode on `core/` only, `ui/` left until it is annotated; both into the hourly routine and CI only once their starting findings are cleared
  - [x] Step 1 (done 2026-11-28): the settings. `[tool.ruff]` in `pyproject.toml`: `line-length = 110`, `target-version = "py312"`, `extend-select = ["S", "E501"]`, and in `tests/*` the rules `S101` (assert), `S105` (the fake key) and `S603` (the child process) allowed. Settings only: no file was fixed, and ruff is not yet a dependency (it runs from `.pytest_cache/tools/lint-venv`). With the settings in place `ruff check .` reports 67 findings, 39 in the application and 28 in the tests, the same as the baseline's flags give; the proposal's "69" had allowed only `assert`. Suite 869 passed
  - [ ] Step 2: the automatic fixes (13: import order, two old `typing` imports, three unused imports in tests, an unused `noqa` and two others), applied with `ruff check --fix`, the diff read, the suite run
  - [ ] Step 3: the findings that need a line of judgement, in the application: 14 long lines, 5 strings joined inside a tuple (brackets), 2 class-level tables, `__enter__`'s return type, and `TRY004` in `core/config.py` kept with a written reason
  - [ ] Step 4: the same in the tests: 5 lambdas that use a loop variable, 4 unused unpacked names, 3 long lines and the single ones
  - [ ] Step 5: a written exception with its reason on each of the 12 deliberate `except Exception` (and the 4 `except BaseException` in tests), so a new one stands out; `ruff check .` then reports nothing
  - [ ] Step 6: mypy in standard mode on `core/`: a `[tool.mypy]` section with the three optional packages allowed to be missing, and the 12 errors settled (ten small annotations, the two Windows-only lines)
  - [ ] Step 7: ruff and mypy as development dependencies (`requirements-dev.txt`, the `dev` extra) and in the hourly routine; CI is §3
- [x] Network calls run on the session worker thread with a 30-second timeout
- [x] Stop Listening no longer waits on the GUI thread for a call still in flight (the button reads "Stopping…" until the meeting is closed)
- [x] An exception that escapes a Qt slot no longer aborts the process: `run_app()` installs `NotchWindow.report_unhandled` as `sys.excepthook`, which logs the traceback and shows a toast with the error type only, so the meeting can still be ended and the database closed
- [ ] Close the Groq clients explicitly at shutdown (each provider keeps one HTTP client for the life of the process; it is released only at exit)
- [ ] Quitting while a call is in flight still keeps the process alive for up to 5 seconds after the window has closed, so the meeting row can be ended
- [ ] A call that fails after Stop still shows a "Session error" toast
- [ ] A toast of the last meeting can still be showing when the next one starts (low; `_start_clean` in `ui/notch.py` does not hide it): "Saved to Deals DB" with the last client's deal name and value stays for the rest of its 3.2 seconds. By reading, 2026-11-27
- [ ] State updates can arrive out of order on screen: a state set on the GUI thread (a click) is drawn at once, while one from the worker is queued through the bridge, so an older queued state can land after a newer direct one and leave the badge, footer and pill stale until the next change
- [ ] Remove leftovers that are never shown or used: the footer's first text `● Mic + system: On` and the header badge's first text (both overwritten in the constructor), the `trigger_collapse` signal (nothing emits it since the global Esc hook went), and `platform_support.IS_WINDOWS` (decisions use `sys.platform` at call time)
- [x] Transcript and model text shown as plain text only (no HTML rendering in labels)
- [x] Model output bounded before display: lengths, list sizes, leverage levels, target range
- [x] Input limits: deal amounts capped at 10**12, text inputs at 120 characters, context files at 64,000 characters
- [x] All SQL uses `?` parameters; no hard-coded secrets found in the tree or git history (audit of 2026-11-26)
- [x] Unusable database path (a folder, read-only, not SQLite, newer schema) reported in one line with exit code 2
- [x] Relative `ALFRED_DB_PATH` and `ALFRED_CONTEXT_DIR` values written in `.env` are resolved against the folder of `.env`; values from the real environment stay relative to the launch folder
- [x] Global hotkey choice settled (2026-11-26): `Ctrl+K`, even though other applications use it; the Windows hook does not swallow the key, so the focused application still receives it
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

### 4.1 Bugs and vulnerabilities found by the scan of 2026-11-27 (6 of 22 fixed)

A read-only scan of every line of `main.py`, `core/` and `ui/` by two agents, each finding re-checked by the lead. The scan itself changed nothing in the code; an item is ticked here when it is fixed later. "Reproduced" means a throwaway probe showed it offline with the suite's fakes; "by reading" means it could not be run here (it needs real Windows). Ordered by severity. The journal entry of this date has the probes' output.

**High**

- [x] **Bug, the open panel was sized one update behind** (`natural_height()` in `ui/widgets.py`, used by `ExpandedView.content_height()`): a new cue, transcript line, leverage text or rationale was measured before Qt dropped the card's cached height, so longer text was cut off on screen until some later update arrived, and "Hide details" left a blank gap (a cue label 35px tall where 89 were needed). **Fixed 2026-11-27:** `natural_height()` now calls `updateGeometry()` on every widget under the one it measures, which drops those cached sizes before it asks for the height. The same change makes a panel expanded before its first show the right height (it was 11px too tall). Tests: `tests/test_panel_sizing.py` (8)
- [x] **Privacy, closing the window left ALFRED running and listening** (`closeEvent` and `run_app()` in `ui/notch.py`): the notch is a `Tool` window, which Qt does not count for quit-on-last-window-closed, so a close request runs `shutdown()` and hides the window while the session keeps capturing, with no window or hotkey left to stop it, and the meeting row is never ended. Reproduced with `window.close()`; that Alt+F4 delivers the close on Windows is by reading. Fix: refuse the close, or end the meeting and quit. Extends §1.1 "Add a way to quit the app". **Fixed 2026-11-27:** a close request now ends the meeting and quits the application. Chosen by the owner and split into steps, done one at a time; the item was ticked when step 2 was done:
  - [x] Step 1 (done 2026-11-27): a close request ends capture. `closeEvent` calls the new `NotchWindow._end_capture()`, which stops the session without waiting (`Session.stop(wait=False)`), so the microphone is released at once and the meeting row is ended on the stop helper thread; a stop that raises is logged and the close goes on. Tests in `tests/test_close_ends_capture.py` (4; 3 fail without the change); full suite 719 passed; the three living files. What was still wrong after this step: the process stayed alive with no window, idle, until Ctrl+C (step 2)
  - [x] Step 2 (done 2026-11-27): a close request also quits the application. `closeEvent` ends with `QApplication.quit()`, the call Ctrl+C makes, so `run_app()` returns, `main()` waits for the stop and closes the database, and no hidden process is left; the UI-only preview quits the same way. The close is never refused, because a window that refuses its close cancels `quit()` (probed). Tests in `tests/test_close_quits.py` (5; 4 fail without the change); full suite 724 passed; `main.py` and the preview started for real and quit with exit code 0; the three living files
  - [x] Step 3 (done 2026-11-27, as far as it can be without the hardware): the operating system's own close request. Three tests in `tests/test_close_quits.py` deliver it the way a window system does, to the native window and to the application, and each ends in stop and quit; full suite 727 passed; the three living files. The part no test can do, pressing the real keys on Windows and on a Mac display, is written out as an open manual check in §3

**Medium**

- [x] **Bug and privacy, the session state could be wrong after a failed call** (`Session._report` in `core/session.py`): it sets "listening" or "muted" without checking that the microphone is open or that the failed call belongs to the current meeting. Reproduced: "listening" shown with the microphone closed after a failed un-mute; a call left over from the previous meeting puts the new one in "error"; and, only with a forced interleaving, "muted" with the microphone live. Fix: restore the state under the state lock from the real microphone state, and only for the current meeting. **Fixed 2026-11-27:** the state after a failure is now read from the microphone, set under the state lock, and only for the meeting the failed call belongs to. Chosen by the owner and split into three steps, one per reproduced case, done one at a time:
  - [x] Step 1 (done 2026-11-27): a failed un-mute. The session no longer says "listening" while the microphone is closed, no longer reads from the closed device, and lets the user try again. In `core/session.py`: an `_audio_on` flag set by `_start_audio()` and cleared by `_stop_audio()`; `_capturing()` requires it; `set_muted(False)` clears the mute only after the source has started; and the state restored after a failed call comes from `_resting_state()` ("listening" only with the microphone open, else "muted", else it stays "error"). Tests in `tests/test_session_state_truth.py` (3, all fail without the change); full suite 730 passed; the three living files
  - [x] Step 2 (done 2026-11-27): a call left over from the previous meeting. Its failure no longer changes the state of the new meeting or shows an error in it. `Session.step()` passes the stop event it started under to `_report()`, which logs and drops a failure whose event is no longer the session's (the same test of staleness the transcript and the advice already had). Tests: 2 more in `tests/test_session_state_truth.py` (both fail without the change); full suite 732 passed; the three living files. Left alone on purpose: a call that fails after Stop with no new meeting begun still sends its `error` event; that is the separate open item in §4, and an existing test describes it
  - [x] Step 3 (done 2026-11-27): the forced interleaving. The state restored after a failed call is now chosen and set as one action under `_state_lock`, so it cannot overwrite a newer mute or un-mute. Before, a click landing between the two could leave "muted" on screen with the microphone live, or "listening" with it closed. Tests: 2 more in `tests/test_session_state_truth.py` (one function, both directions; both fail without the change); full suite 734 passed, the new file 15 more times; the three living files
- [x] **Data loss, a failed database write hides the live transcript and advice** (`Session._process` writes before it shows; `_finish` tries `end_meeting` once): with the database locked, the disk full or text SQLite cannot encode, the line never reaches the screen and no advice is requested, although the audio has already gone to Groq; a failed `end_meeting` leaves the meeting open for good. Reproduced with a second connection holding the write lock. Extends §2.5 "Close meetings left open by a crash"
  - [x] Step 1 (done 2026-11-27): the line and the advice are shown although the write failed. `Session._process` stores through the new `_store()`, which reports a failed write (`_report`, so the error event, the back-off and the failure mark all apply) and lets the call go on: the transcript event, the advice request and the advice event follow as usual. `_process` returns whether every write worked, and `step()` announces "recovered" only then, so the pill keeps "Error" while the database is failing; for the same reason the window now clears its mark on "recovered" alone, not on a transcript or advice. What is lost is the record: the line is missing from the database. Tests: `tests/test_store_failure_visible.py` (4; 3 failed first; announcing recovery regardless fails 2, the old direct write fails 2). Suite 802 passed
  - [x] Step 2 (done 2026-11-27): a meeting whose end could not be written is ended later with its real end time. `Session._finish` notes the wall-clock time before it tries and, on failure, keeps the meeting id and that time (`_unended`, under its own lock so no database write is made while `_lock` is held by this path). `_end_unended()` writes them at the next `start()`, at the next stop and in the waiting `stop()` that `main()` makes at quit; a retry that fails is logged and kept, not announced again. `Store.end_meeting()` takes an optional `ended_at`, and the first end still wins. Not covered: a process that dies before any retry, which is the open §2.5 item "Close meetings left open by a crash". Tests: 4 more in `tests/test_store_failure_visible.py` (8; all 4 failed first, and four one-line removals each fail 1). Suite 807 passed; `main.py` started and quit with exit code 0
- [ ] **Privacy, "Hidden from screen shares" does not cover dropdown lists and tooltips** (`toggle_screen_share` passes only the notch's own window handle): a combo box's list and a tooltip are separate top-level windows and are never excluded. Reproduced that their handles are not passed; that Windows then shows them in a capture is by reading
- [x] **Bug, a failing call is never shown while the notch is collapsed**: the only sign of a session error is the toast, which lives in the expanded panel, and "error" is followed at once by "listening", so with a bad key or no network the pill shows a green pulsing "Listening" for the whole meeting while nothing is transcribed. Reproduced. Fix: show the error on the pill until the next successful call. **Fixed 2026-11-27** in `ui/notch.py` (`_show_session_error`, `_call_worked`, `_show_session_state`): an error that arrives during a meeting sets a flag, and while it is set and the state is "listening" the pill reads "Error" with a steady red dot and the status line reads "Listening, but the last call failed". The header badge and the footer still say the microphone is on, because it is. The flag is cleared by the session's "recovered" event (at first by the next transcript or advice; changed the same day, see the database-write finding above), by a mute or un-mute click and by a new meeting. Tests: `tests/test_call_failure_visible.py` (9; each rule taken out in turn fails one). Suite 772 passed
  - [x] Was left open, low: after one failed call followed by silence the pill kept "Error" until someone spoke, because a call that returns no words sends no event. **Fixed 2026-11-27**: the session has a fifth event, "recovered" (no arguments), sent once by `Session.step()` when a call of the current meeting works after one that failed (`_failing`, `_recovered()` in `core/session.py`, 13 lines); `ui/bridge.py` carries it as a signal and `_call_worked` in `ui/notch.py` is connected to it. Tests: 4 more in `tests/test_call_failure_visible.py` (13; all 4 failed first, and four one-line removals each fail 1 to 3). Suite 776 passed
- [x] **Security, a model-supplied target goes straight onto the pill** (`apply_advice` in `ui/notch.py`): any target from 0 to 10,000,000 replaces the figure on the pill and the cue badge, unchecked against the floor, while the matrix, the live quote and the deal value keep the old one. Reproduced (`Target: $9k` on the pill beside `$18,500` in the matrix, no margin warning). Fix: one target everywhere, and refuse or flag one below the floor. Extends §2.6 "Margin guard for model-suggested targets"
  - [x] Step 1 (done 2026-11-27): a target below the agency floor is refused. `apply_advice` compares the model's target with the matrix's floor; one below it is not shown on the pill or the cue badge, the last accepted target stays, a toast says "Ignored a suggested target of $9,000: below the agency floor." and a warning is logged with the two numbers only. The cue is still shown: its wording cannot be checked. Tests: `tests/test_target_guard.py` (7; 5 failed first, and `<=` for `<` or a zero let through each fail 1). Suite 797 passed
  - [x] Step 2 (done 2026-11-27, then replaced the same day by steps 3 and 4): `apply_advice` stopped passing the model's target on, so the pill and the badge always showed the matrix's and the model's figure was not displayed at all. Built on the reading that the owner's "okay go on" agreed to that recommendation. The owner did not agree: the model's judgement is to be kept
  - [x] Step 3 (done 2026-11-27, the owner's choice): the model's price is a labelled suggestion. `CopilotTab.set_suggestion()` in `ui/tabs.py` shows "AI suggests $21k" in a neutral badge left of the target badge; `apply_advice` shows it for a figure at or above the floor that differs from the current target, and hides it with the next advice that has none and with a new meeting. Below the floor it is refused as in step 1. The target itself, on the pill, the badge and the matrix, does not move. Tests: `tests/test_target_guard.py` (10 at this step; all 10 failed first). Suite 809 passed; the row looked at in an offscreen render
  - [x] Step 4 (done 2026-11-27): one click applies it. A `Use` button beside the suggestion calls `use_suggested_target()` in `ui/notch.py`: `NegotiationTab.set_target()` recalculates the matrix from the new target (the floor stays), the deal value follows, the pill and the badge show it, the suggestion goes and a toast says "Target set to $21,000". A figure below the floor cannot be applied even if forced. A new meeting returns to the agency's target (`_start_clean()`, which replaced `_drop_saved_deal_form()`): a deal value that only mirrored the matrix follows it back, one the user typed is kept, and a saved deal form is reset as before. So there is one target everywhere, and the owner is the one who moves it. Tests: 8 more (18; 7 failed first; five one-line removals each fail 1 to 4). Suite 817 passed; `main.py` started and quit with exit code 0
- [ ] **Robustness, the panel can grow taller than the screen**: the height has no upper limit and nothing scrolls, so with the details open, advice inside the existing limits pushes the buttons, toast and footer below the bottom of a small laptop screen (834px needed where 728 are usable). Reproduced by measuring
  - [x] Step 1 (done 2026-11-27): the window stops at the bottom of the screen. One line in `_target_rect` (`ui/notch.py`) caps the height at the primary screen's available height less `TOP_OFFSET`, and never below the pill's height. Every path goes through it: a content change (`handle_tab_resize`), an opening (`toggle_expand`) and a screen change (`reposition`). The layout takes the whole shortfall out of the tab area, so the header, tab bar, buttons, toast and footer stay in view at full size (measured: content needing 873px on a 728px screen gives a 723px window, the tab area 503px where it wants 693). Wrapped text in the cards is cut until step 2. `tests/test_panel_fits_screen.py` (8 tests, 5 failed first; without the line 5 fail, without the floor 2, without `TOP_OFFSET` 4)
  - [x] Step 2 (done 2026-11-27): the tab scrolls. Each of the four tab pages sits in its own `QScrollArea` inside the tab stack (`scrolling()` in `ui/widgets.py`: no frame, and the area gives the page its own width and at least the page's own height). The window is still capped by step 1; what does not fit is reached with the wheel or the bar, and the header, tab bar, toast and footer do not move. A scroll bar is allowed only while the panel is capped: `NotchWindow._fit_view()` compares the capped height with `content_height()` on every geometry change (`update_geometry`, `reposition`), and `ExpandedView.set_scrollable()` switches the bar between as-needed and always-off. So a panel that fits shows none, not even while it animates open and is shorter than its content. `content_height()` measures the page inside the area and still reports the uncapped need. The bar is styled in `ui/theme.py` (8px, no arrows). Found while testing and fixed in the same step: a scroll area never makes its page narrower than the page's minimum width, and a wrapped label's minimum is its longest word, so one unbroken 300-character word widened the page to 1,788px and pushed Start/Stop Listening out of view. `page.setMinimumWidth(1)` keeps the page at the viewport's width; the word is cut inside its own label, as it was before this step. **Trade-off:** the action row at the bottom of a tab (Negotiate & Estimate, Save Deal) scrolls with the tab, where step 1 kept it in view over cut text. Measured on the 728px screen: window 723px, tab viewport 503px, page 693px, 190px to scroll. `tests/test_panel_fits_screen.py` (24 tests, 16 new: the first 14 all failed first, the 2 long-word tests failed against the first version of the fix; one existing test gained an assertion). One-line removals, measured on the final code: no `_fit_view` in `update_geometry` 5 fail, none in `reposition` 1, the bar always as-needed 5, no `setWidgetResizable` 17, no `NoFrame` 6, no `setMinimumWidth` 2. Three lines no test needed were deleted (a horizontal-bar policy, an auto-fill reset, a policy set at creation); the "only when expanded" guard in `_fit_view` changes nothing visible and is kept to skip measuring under the pill. Suite 848 passed; the capped panel looked at in two offscreen renders, at the top and scrolled to the bottom
  - [x] Step 3 (done 2026-11-27): the opening bounce stays on the screen. The opening animation uses `OutBack`, which goes a tenth of the way past its end size before settling. On a capped panel the end is the bottom of the screen, so the window dipped below it: 64px on the 728px screen, footer first. A panel that fits but nearly fills the screen dipped too (50px at the default content, on any screen with less than 50px to spare), which the finding had not listed. `update_geometry` in `ui/notch.py` now keeps the bounce only where it stays on the screen: the room below the end size (where the cap alone would end the window, less where it ends) must hold a tenth of the height travelled (`OUT_BACK_OVERSHOOT`); otherwise the opening uses `OutCubic`, as a content change always has. `tests/test_panel_fits_screen.py` (36 tests, 12 new: a capped opening, eight openings with 1 to 60px to spare, the bounce kept with 60 and 800px to spare, a content change that does not bounce; 6 failed first, the 6 with room for the bounce or no bounce passed before and after). Changes back: a bounce on every opening 6 fail, never a bounce 2, half the overshoot 3, a bounce only when the window is not capped 5, a bounce on content changes 1 (that test was added because the change failed nothing at first). Suite 862 passed; `main.py` started offscreen and quit on Ctrl+C with exit code 0. The old step 3 ("the edges") was too big for one turn and is split into this step and steps 4 to 9 (owner, 2026-11-27: bite-sized, one at a time)
  - [x] Step 4 (done 2026-11-27): a tab always opens at its top. Found first, with a scratch script on a 330px screen: each tab kept its own place, so a Live copilot tab scrolled to the bottom came back at the bottom after a collapse and reopen, after a tab switch and in a new meeting, with Start/Stop Listening 210px above the visible part. `ExpandedView.scroll_to_top()` in `ui/notch.py` puts all four tabs at the top; it is called when the panel opens (`toggle_expand`), on a tab switch (`switch_tab`) and for a new meeting (`_start_clean`), and nowhere else: new text, a toast and a refused start leave the place alone. **Chosen without asking, easy to change:** a tab switch also goes to the top, so the place in a tab is not kept while another tab is looked at. `tests/test_panel_fits_screen.py` (41 tests, 5 new: 3 failed first, 2 are guards). Changes back: not on opening 1 fails, not on a tab switch 1, not in a new meeting 1, also on every content change 2. Suite 867 passed; `main.py` started offscreen and quit on Ctrl+C with exit code 0
  - [ ] Step 5: new advice while the tab is scrolled down. The cue is at the top and would arrive out of view; find out what happens today and settle it (back to the top on a new cue, or a mark that there is one)
  - [ ] Step 6: the keyboard. The scroll area is a new focus stop; check what Tab, the arrow, Page, Home and End keys do in it, and that `Esc`, `Enter` and `Ctrl+K` still work from inside it
  - [ ] Step 7 (the owner's call): whether the action row at the bottom of a tab (Negotiate & Estimate, Save Deal) stays in view on a capped panel or scrolls with the tab as it does now. Nothing is built until the owner names one
  - [ ] Step 8: write out the manual check as an item in §3: a small real display, a real wheel and a trackpad, the bar's look, the opening without a dip
  - [ ] Step 9: close the finding: the line ticked, §4.1's count and the three living files brought to the final state

**Low**

- [ ] **Start-up failures that print a traceback** instead of the one-line error with exit code 2 (`main.py`): `ALFRED_DB_PATH=:memory:` (a `ValueError` from `Store`), an unreadable `*.md` in the context folder (`build_session()` is not guarded), and no home folder (by reading). The first two reproduced
- [ ] **A model reply that is almost JSON is shown as raw JSON** (`_json_object` and the plain-text fallback in `core/llm.py`): a trailing comma, single quotes, a reply cut off mid-object, or a `{` in a sentence before the object. Reproduced. Fix: try the later `{` positions, otherwise drop the advice. Extends §2.4 "Token limit and JSON response mode"
- [ ] **The `.env` reader is slow on long whitespace and cuts unquoted values at ` #`** (`_parse_env_value` in `core/config.py`, `re.split(r"\s+#", ...)`): one line with a 60,000-space run takes about 3 seconds to read, and `ALFRED_DB_PATH=/data/Client #2/alfred.db` silently becomes `/data/Client`. Both reproduced
- [ ] **The context folder has no limit on the number or total size of files, and a missing folder is silent** (`load_context` in `core/llm.py`): 40 files gave a 2.5-million-character prompt sent with every advice request; a missing folder gives "(no context files found)" with no warning; a file cut at the cap is not logged. Reproduced. Extends §2.8 "Lightweight retrieval"
- [ ] **If the stop helper thread cannot start, the microphone stays open** (`Session.stop(wait=False)`): `_running` is cleared and `_finisher` set before `Thread.start()`; if that raises, nothing releases the device, `start()` refuses for ever and the final `stop()` raises too. Reproduced by patching `Thread.start`; needs thread or memory exhaustion in real use
- [ ] **The "sources" the model names are not checked against the real context files** (`parse_advice`): a name that does not exist is shown as the basis of the advice. Reproduced
- [ ] **The Windows error number logged when screen-share hiding fails is unreliable** (`_last_error` in `core/platform_support.py` calls `GetLastError()` through a second foreign call; ctypes needs `use_last_error=True` and `ctypes.get_last_error()`). Diagnostics only. By reading
- [ ] **Enter before any cue copies the placeholder** (`copy_cue`): "Cues appear here once the conversation starts." replaces the user's clipboard and the toast says "Cue copied". Reproduced
- [ ] **On Windows the mouse wheel over a closed dropdown changes its value** (the four `QComboBox` in `ui/tabs.py`): scrolling with the pointer over the open panel changes the win probability or stage of a deal, or the timeline or retainer of a quote, without a click. Reproduced with the Fusion style; unchanged on the macOS style; not run on Windows
- [ ] **Muting with nothing to mute shows untrue states** (`set_muted`): in the preview the header, pill, status and footer all say "Muted"; without an audio source the button turns into "Resume listening". Reproduced. Fix: disable Mute when there is no audio source
- [ ] **"Copy Quote Summary" gives the client two unrelated prices**: the Smart Quoter range and, on the next line, the matrix's "Live quote", which with no lever ticked is the internal target itself; each click also stores one more identical quote row. Reproduced. Extends §1.4 "Connect the Smart Quoter range to the negotiation target"
- [ ] **Text with no place to break is cut at the card's edge**: a URL or a long unbroken run in the cue, transcript, toast or deal name stays on one line and is clipped with no ellipsis. Reproduced
- [ ] **The 120-character limit can cut an emoji in half, and the deal then cannot be saved**: Qt counts UTF-16 units, the half character makes SQLite raise `UnicodeEncodeError`, and the toast shows Python's codec message. Reproduced
- [ ] **Holding Ctrl+K on Windows may flap the notch through the global hotkey**: the window shortcut has auto-repeat off, but the `keyboard` library's callback is called on every repeated key-down. By reading; to be checked on Windows

### 4.2 Bugs found by the second check of 2026-11-27 (8 of 20 fixed)

Asked for by the owner after the two fixes above. Two read-only agents: one reviewed the two fixes and their tests, changing one line at a time in a scratch copy to see whether any test noticed; the other read the rest of `main.py`, `core/` and `ui/` for defects not yet in this file. The lead re-ran a sample (noted on the items) and turned every finding about the two fixes into a test. Findings in the fixes themselves were fixed at once, because they are part of finishing those fixes; everything else is listed and left for the owner to choose from. The journal entry of this date has the probes' output.

**In today's two fixes (5 fixed, 3 open)**

- [x] **A clean-up that raised brought the closed-window bug back** (`closeEvent` in `ui/notch.py`): `_end_capture()` and `QApplication.quit()` came after `shutdown()` with no `finally`, so an exception there hid the window and left the session listening. No real trigger exists today (the clean-up steps catch their own errors). **Fixed:** both now run in a `finally`. Test: `test_a_clean_up_that_raises_still_ends_capture_and_quits`
- [x] **A meeting started at the instant an old failure was being reported could still be shown "Error"** (`Session._report`): the check "is this call from an earlier meeting" and the state change were two separate actions (forced interleaving only; the state corrected itself at once). **Fixed:** the whole report is one action under `_state_lock`, with "stale" and "running" read together; `_set_state()` lost its `while_running` argument. Test: `test_a_meeting_started_while_an_old_failure_is_being_reported_is_left_alone`
- [x] **Weak tests, the `_audio_on` flag was not tested**: six one-line changes to it left all 734 tests green, and two of them brought back "listening" over a closed microphone. **Fixed:** 5 tests (a call that fails after a mute, and after a mute and a failed un-mute, ends "muted"; a microphone that failed at start is never read; the three-row rule of `_resting_state()`; the flag compared with the microphone after each of six steps, a muted start included). Each of the six changes now fails a test, checked by running them
- [x] **Weak test, the click-during-a-report test was half a test**: it made its click after the state had been chosen, so a version that chose the state before taking the lock passed it. **Fixed:** the click is now made at the moment the state is chosen (a hook on `_resting_state`); a test for a subscriber that stops the session from its error callback was added too, since nothing covered it
- [x] **Weak tests, the close tests closed only a listening window**, and the subprocess script was built by a text replacement with no check that the text was found. **Fixed:** the real-session close test also runs for a muted meeting and for one in "error" after a failed un-mute, and `tests/test_close_quits.py` asserts that the replacement happened
- [ ] **After a failed un-mute, Stop and then Start begins a muted meeting with no message** (`Session.set_muted` keeps the mute; `start_listening` says nothing). The badge reads "● Muted", so the state is true; what is missing is a toast such as "Started muted". A side effect of the session-state fix, recorded there as a trade-off. Reproduced by the lead. Low
- [ ] **On quit, the meeting row can be left open if the device takes very long to close** (`closeEvent` with `main()`'s `finally`): every quit now ends the meeting on the stop helper thread, and `main()` waits at most 10 seconds for it before the database closes (`FINISH_TIMEOUT_SECONDS`). Before the closed-window fix `main()` did that work itself, however long it took. Needs a device that takes more than 5 seconds to close; reproduced by the agent with the limits scaled down. Fix: let `main()` wait for the helper without a limit, or end the row there. Low
- [ ] **A device that fails to close is still shown as "Muted" or "Stopped"** (`Session._stop_audio`): only an `error` event is sent. Nothing is read from the device, but the operating system's microphone light would stay on. Not new; the real source closes its stream in a `finally`, so it needs `close()` itself to fail. Reproduced by the agent with a double. Low

**In the rest of the code (3 fixed, 9 open)**

Medium

- [x] **Privacy, a double-click on "Mute listening" or "Stop Listening" turns the microphone back on** (`toggle_listening` and the mute button in `ui/notch.py`, `ui/tabs.py`): Qt delivers a double-click as two clicks. On Mute the second one un-mutes (reproduced by the lead). On Stop the button is disabled only while the stop helper runs, 5 ms with a fake microphone, so a second click 150 ms later starts a new meeting (reproduced by the agent; with the four events sent at once the second click fell on the disabled button). Fix: ignore a second click within the system's double-click interval. **Fixed 2026-11-27** with `ClickGuard` in `ui/widgets.py`, an event filter put on the Start/Stop button, the Mute button and the screen-share toggle in `ui/tabs.py`: the first click acts at once, and the `MouseButtonDblClick` event and any left press within `QApplication.doubleClickInterval()` (400 ms here) of the last accepted press are dropped. Clicks made in code and from the keyboard are not mouse events and pass. Trade-off taken: a double-click on Start starts one meeting and keeps it, so a deliberate Stop inside 400 ms of a Start is dropped too. Tests: `tests/test_double_click.py` (11; each of the guard's three rules taken out in turn fails 3 to 7). Suite 772 passed. The Save buttons are not guarded; that is the Save finding below
- [x] **Privacy, a new meeting opens showing the previous meeting's cue, target, leverage and transcript** (`start_listening` in `ui/notch.py` resets nothing): the last client's content sits under a green "Listening" badge until the first advice of the new call, and Enter copies the old cue. Reproduced by the lead. Fix: put the placeholders back when a meeting starts. **Fixed 2026-11-27** in `ui/notch.py`: `start_listening` calls the new `_clear_live_view()` (also used by `_attach_session`) just before `session.start()`, so the cue, both target badges, the leverage, the rationale and the transcript are back on their placeholders before the badge can say "Listening", and nothing the new meeting says is wiped. The last meeting stays readable until then; a refused start keeps it. The target goes back to the matrix's own target. Tests: `tests/test_new_meeting_clean.py` (6; 3 fail without the change, 1 more with the reset moved after `start()`). Suite 772 passed. The deal form is not reset; that is the Save finding below
- [x] **Data, every Save click writes another deal** (`save_deal` in `ui/notch.py`, always an `INSERT` in `core/store.py`): one double-click stores the deal twice (reproduced by the lead) and the pipeline total counts it twice; "Save Deal" on the Live copilot tab re-saves the previous client's form into the next meeting. Fix: update the row the form last saved while the form is unchanged, and reset the form with the meeting. **Fixed 2026-11-27** in three steps, below. Not covered, and listed in §1.5: a deal saved with a mistake cannot be corrected, so the corrected form is a second deal
  - [x] Step 1 (done 2026-11-27): a double-click on "Save Deal" or "Save to Deals Database & Pipeline" stores one deal. `ClickGuard` on both buttons in `ui/tabs.py` (2 lines). Tests: 2 more in `tests/test_double_click.py` (13; both failed first with two rows in a real store). Suite 778 passed. A second click after the double-click interval still inserts: step 2
  - [x] Step 2 (done 2026-11-27): a second Save of an unchanged form writes nothing. `save_deal` in `ui/notch.py` keeps the form and the meeting of the last deal written (`_saved_deal`) and, when both are the same, shows "Already saved · name · value" instead of inserting. No change in `core/store.py` was needed after all: an update of an identical row would change only its timestamp. A changed form, another meeting, or a save that failed still writes. Tests: `tests/test_save_deal_once.py` (7; 1 failed first, and three weaker comparisons each fail 1 to 3); `test_each_save_emits_its_own_deal_id` in `tests/test_notch_ui.py` pinned the old behaviour and now changes the form between its two saves. Suite 785 passed
  - [x] Step 3 (done 2026-11-27): a form that still holds the deal saved in the last meeting is reset when the next meeting starts (`_drop_saved_deal_form()` in `ui/notch.py`, `DealsTab.reset()` in `ui/tabs.py`): the name back to the session title, the value to the negotiated value, the next action emptied, probability and stage to their defaults. A form edited since the save, or never saved, is kept, because it may be the user's notes for the coming call; so is every form when the start is refused. Tests: 5 more in `tests/test_save_deal_once.py` (12; 2 failed first, and resetting unconditionally fails 2). Suite 790 passed; `main.py` started and quit with exit code 0

Low

- [ ] **A busy database freezes the window for about 5 seconds per click** (Save, Start Listening, Copy Quote Summary write on the GUI thread with a 5-second busy timeout), "Copy Quote Summary" then says "copied" although the quote row was dropped, and the badge keeps reading "Deals DB Connected". Reproduced by the agent with a second connection holding the write lock
- [ ] **Closing the terminal, or `kill`, ends ALFRED without ending the meeting** (`run_app` handles only `SIGINT`): `SIGTERM` and `SIGHUP` leave `ended_at` empty. Reproduced by the agent. Fix: the same quit handler for `SIGTERM`, `SIGHUP` and, on Windows, `SIGBREAK`. Extends §2.5 "Close meetings left open by a crash"
- [ ] **Amounts with a dot or comma are read as the wrong number** (`parse_money` in `ui/formatting.py`, `_dollars` in `core/llm.py`): a deal typed as `18.500` is saved as $19 with a normal toast, and a model target `"18,5"` becomes $185 (both reproduced by the lead); the two parsers also disagree on `18500.99`
- [ ] **JSON `true`, `false` and the word "null" reach the screen as advice** (`_string` in `core/llm.py`): `{"cue": true}` shows the cue "True" (reproduced by the lead); a leverage level with punctuation (`"High."`) is dropped
- [ ] **"High" leverage beside "No leverage signal yet."** (`apply_advice`): a level without a directive keeps the placeholder sentence under the badge
- [ ] **Line breaks pasted into the deal name are stored** (`DealsTab.read` strips only the ends), and the toast grows to several lines
- [ ] **A deal value the user typed is replaced without notice** when a lever is ticked or "Log Deal to CRM & Pipeline" is pressed (`_show_negotiated_value`, `log_deal_from_quote`)
- [ ] **"Log Deal to CRM & Pipeline" does not log a deal**: it stores a quote row and opens the Deals tab; nothing is written to `deals` until the second button is pressed
- [ ] **A misspelt `GROQ_API_KEY` line in `.env` is ignored with no warning** (`load_settings` warns only about unknown `ALFRED_*` names), so the app starts idle with nothing to say why

### 4.3 Findings of the independent scan of 2026-11-27 (2 of 7 new lines fixed)

Asked for by the owner: one agent that knew nothing about the project. It was told the repository's working rules and nothing else, and was kept from this file, the journal, the walkthrough and the git history. It read all of `main.py`, `core/` and `ui/`, ran throwaway scripts and `main.py` itself (offline, with stand-ins for `groq` and `sounddevice`), and changed no existing file. Suite before and after: 825 passed. Its report, with the reproduction of each finding, a "checked and found sound" list and nine weak tests, is `INDEPENDENT_BUG_SCAN_2026-11-27.md` at the repo root; F1 to F17 below are its numbers. The lead re-ran F5 and read the code for F8, F12 and F13 before listing them.

**Already in this file (11 of 17, in ten rows; nothing new to count)**

| Scan | Its rating | Where it is here | What the scan adds |
| :--- | :--- | :--- | :--- |
| F1 dropdown lists and tooltips are not hidden from screen shares | High | §4.1 Medium | A higher rating. Shown offscreen that each popup is its own top-level window with its own id and that only the notch's id reaches the exclusion call; seven widgets carry tooltips, the collapsed pill among them |
| F2 the window can say "Muted" while the microphone is open | Medium | §4 "State updates can arrive out of order on screen" (no rating there) | A rating, the privacy consequence and a reproduction with a real `Session` and window. Fix proposed: `_show_session_state` paints `session.state` as read at that moment |
| F4 "Copy Quote Summary" holds two unrelated prices; "Log Deal" ignores the quote | Medium | §4.1 Low and §4.2 Low | A higher rating; a $41,760 – $54,288 range above a $18,500 "Live quote" in one copied text |
| F6 a typed deal value is replaced | Low | §4.2 Low | Also happens on `Use` |
| F7 `kill`, a crash or power loss leaves the meeting open | Low | §4.2 Low; §2.5 "Close meetings left open by a crash" | Reproduced with the real `main.py` and SIGTERM |
| F9 `ALFRED_DB_PATH=:memory:` gives a traceback; F10 an unreadable context file does | Low | §4.1 Low (one line) | Nothing |
| F11 almost-JSON is shown raw as the cue | Low | §4.1 Low | Suggests Groq's `response_format` |
| F14 the advice record omits the cue, target and directive | Low | §2.5 "Persist the full advice" | Nothing |
| F16 an installed copy | Low | §2.1 "`pyproject.toml` has no `[build-system]` table" | After `pip install .` the context folder is not shipped and `.env` is looked for in site-packages; the top-level names `core`, `ui` and `main` can collide. By reading |
| F17 holding Ctrl+K flaps the notch | Low | §4.1 Low | The hotkey is also not suppressed, so every Ctrl+K in another program toggles the notch |

**New, medium**

- [x] **The last client's levers and quoter choices carry into the next meeting** (F5; `_start_clean` in `ui/notch.py`): it resets the target and the live view but not the lever checkboxes or the Smart Quoter's services, timeline and retainer. A second meeting opens with the live quote and the deal form at the first client's discounted price ($15,000 with two levers ticked), Save Deal on the Copilot tab stores it, and the pill still reads "Target: $18.5k". Reproduced by the agent and again by the lead. `tests/test_new_meeting_clean.py` compares seven labels and none of these. A gap in the clean-new-meeting fix of §4.2
  - [x] Step 1 (done 2026-11-27): the levers. `_start_clean` calls the new `NegotiationTab.clear_levers()` (`ui/tabs.py`) after it has decided whether the deal form is a saved one or holds a typed value, and before the target is reset; each untick recalculates the matrix, which rewrites the live quote and the deal value. A typed deal value is put back as before. Trade-off, accepted for now: levers ticked as preparation before Start are unticked too, the same rule as for an applied target. 4 tests in `tests/test_new_meeting_clean.py` (3 failed first; without the call 3 fail, with the call moved before the typed-value decision 1 fails)
  - [x] Step 2 (done 2026-11-27): the Smart Quoter. `_start_clean` calls the new `NegotiationTab.clear_quote()` (`ui/tabs.py`): every service unticked, the timeline and the retainer back at their first choice, which is how the tab opens. The range label goes back to "Select a service", and "Copy Quote Summary" in the new meeting gives "Live quote: $18,500" alone and stores no quote row. The same trade-off as step 1: choices made as preparation before Start are reset too. 3 tests in `tests/test_new_meeting_clean.py` (2 failed first; without the call 2 fail, without the services loop 2, without the timeline line 1, without the retainer line 1)
  - [x] Step 3 (done 2026-11-27; the finding is closed): one test over everything. `everything()` in `tests/test_new_meeting_clean.py` walks every child widget of the four tabs and the pill and records what each button, checkbox, dropdown, field, progress bar and label shows. `use_everything()` ticks every checkable control, puts every dropdown on its last choice, types into every field, opens the details, applies the model's price and saves the deal, and the test asserts that each of them moved. After the next Start the window may differ from its own first meeting in exactly two entries, written down with their values (`KEPT`): the details stay open, and they hold only the placeholder. Left out by name, with the reason: Mute and the screen-share switch, which are the owner's and stay as set (`OWNERS_SWITCHES`). Not covered: the header, the footer and the toast. No code changed. Proof: taking out any of the five reset lines of `_start_clean`, the stage line of `DealsTab.reset` or the retainer line of `clear_quote` fails it, and so does adding an unlisted checkbox, field or dropdown to a tab (10 changes, 10 failures). Suite 849 passed

**New, low**

- [ ] **The status line and the model's instructions say the client is heard, and only the microphone is** (F3, rated Medium by the scan; `STATE_VIEWS` in `ui/notch.py`, `_INSTRUCTIONS` in `core/llm.py`): the status reads "Listening to client discussion", every line is stored and shown as "You:", and the model is told "you:" is the agency owner, so a client's words picked up by the microphone are advised on as the owner's. The Privacy tab does say system audio is not captured. Reproduced. Real speaker attribution is §2.3; this line is the untrue wording until then
- [x] **A meeting end that fails while quitting is not retried** (fixed 2026-11-27, closed 2026-11-28; F8; `Session.stop` in `core/session.py`): a close calls `stop(wait=False)` and `main()` then calls `stop()`, which waits for the helper and returns; `_end_unended()` runs only when no helper is pending. Reproduced by the agent with a store that fails once; read by the lead. A gap in the retry of §4.1 (step 2 of the database-write finding). `test_it_is_also_ended_by_the_stop_made_at_quit` makes its first stop with `wait=True`, which is not the path a quit takes
  - [x] Step 1 (done 2026-11-27): the stop made at quit retries. `Session.stop(wait=True)` waits for a stop under way and then calls `_end_unended()` in every case; before, the retry ran only when no helper was pending, and at a quit one always is. The order matters: the failed end is put on the list by the helper, so a retry before the join finds nothing. `tests/test_store_failure_visible.py`: the old test made its first stop with `wait=True` and is renamed `test_it_is_also_ended_by_a_later_stop`; the new `test_it_is_also_ended_by_the_stop_made_at_quit` holds the helper inside the microphone's `stop()` until the final stop is waiting for it, without a sleep (failed first: the meeting stayed open). Changes back: the retry before the join 1 fails, the old condition 1, no retry 2, no join 3. Suite 850 passed; `main.py` started offscreen and quit on Ctrl+C with exit code 0
  - [x] Step 2 (done 2026-11-28): the same through the window. Tests only; no source file changed. The `quit_while_listening` fixture in `tests/test_store_failure_visible.py` runs the real `main()` (real settings, `Store` and `Session`, a fake microphone) with `run_app` replaced by a function that builds the real `NotchWindow`, presses Start Listening and closes the window. The window's stop is held inside the microphone's `stop()` until `main()`'s stop is waiting for it, so the order is the one a quit has, without a sleep. Two tests: an end that fails once is written by `main()`'s stop (read back from the database file after `main()` has closed it), and one that fails twice leaves the meeting open, is announced once, logs "still not ended" and still returns exit code 0. That second case is cross-referenced in §2.5 "Close meetings left open by a crash", whose repair at launch is the only thing left to end it. The tests passed when written, because step 1 is the fix; proven by changes back: the old condition (retry only when no stop is under way) 3 fail, no retry at quit 4, the window not stopping the session 2, `main()` not stopping the session 2. The last two were already caught for a store that works (`tests/test_main.py`, `tests/test_close_ends_capture.py`, `tests/test_close_quits.py`); these two tests catch them for one that fails. Suite 869 passed
- [ ] **A microphone that stops delivering audio is not noticed** (F12; `SoundDeviceAudioSource` in `core/audio.py`): `_on_audio` ignores its `status` argument, there is no finished-callback and nothing checks `stream.active`, so an unplugged device or a denied macOS permission leaves "● Listening" and the pulsing dot on for ever. By reading, with the logic simulated; needs a real device to see
- [ ] **Any SQLite file with `user_version` 0 is taken over** (F13; `_migrate` in `core/store.py`): a database of another program named in `ALFRED_DB_PATH` by mistake gets ALFRED's tables, a `meeting_id` column on any table called `transcripts`, `advice` or `quotes`, WAL mode and `user_version` 2, with no message. Reproduced. Fix proposed: `PRAGMA application_id`, and refuse a version-0 file that has other tables
- [ ] **An existing database keeps loose permissions, and its new sidecar files copy them** (F15; `Store.__init__`): 0600 is set only on a file the store creates. §4 records this as known ("existing ones keep their mode"); the scan shows the `-wal` and `-shm` files of a 0644 database are 0644 too, and proposes a `chmod` or a warning on every open. Reproduced
- [ ] **Three weak tests not tied to a finding above**: `test_shutdown_of_a_standalone_window` and `test_quit_regression_about_to_quit_can_be_connected_to_shutdown` in `tests/test_notch_ui.py` have no assertion; `test_a_microphone_that_fails_to_start_leaves_no_half_started_meeting` in `tests/test_review_fixes.py` asserts that an ended meeting row exists, which is not what its name says. The scan's other seven weak tests belong to F1, F2, F3, F4, F5, F8 and F15 and are to be fixed with them (section 5 of the report)

**The two ratings that differ (F1 High, F4 Medium) were put to the owner, who said to leave them (2026-11-27): the lines in §4.1 keep Medium and Low.** **Not checked by the scan:** real Windows (F1 and F17 rest on reading), a real microphone and Groq (F12), a real display, packaging (F16). **Rule exceptions it reported itself:** one early offscreen Qt run used the real home folder before later runs pointed `HOME` into the scratch folder, and the tool harness saved one oversized command output outside the repo, which it did not open.

---

## 5. Documentation

- [x] Product requirements document
- [x] Feature and architecture manual
- [x] Design system specification
- [x] HTML reference template and screen mockup
- [x] `TODO_CHECKLIST.md` (this file)
- [x] `PROJECT_JOURNAL.md` started
- [x] `PROJECT_WALKTHROUGH_AND_LESSONS.md` started
- [x] Documentation audit of the whole tree against the three living files (2026-11-27): test counts recounted, owner decisions written in, 25 gaps added as open items, the journal given a timeline and a problem log, the walkthrough given a subsystem reference
- [ ] Keep all three living files updated with every change (ongoing)
- [ ] `README.md`: what ALFRED is, screenshot, current status
- [x] Setup and run instructions, in `PROJECT_WALKTHROUGH_AND_LESSONS.md` (move into the README when it exists)
- [ ] Supported platforms and known limitations, as a user-facing page (the journal lists them)
- [x] Architecture overview and data flow, in `PROJECT_WALKTHROUGH_AND_LESSONS.md`
- [x] Guide to writing `context/` files, in `PROJECT_WALKTHROUGH_AND_LESSONS.md` ("Writing context files")
- [x] Database schema reference, in `PROJECT_WALKTHROUGH_AND_LESSONS.md` ("The database")
- [x] Keyboard shortcut reference that matches the implemented bindings, in `PROJECT_WALKTHROUGH_AND_LESSONS.md` ("Keyboard shortcuts")
- [x] Map of what data goes where (memory, disk, Groq), in `PROJECT_WALKTHROUGH_AND_LESSONS.md` ("Where the data goes"); the user-facing statement below is still open
- [ ] Privacy and data-handling statement
- [ ] Contribution notes and changelog
- [ ] Slim the living files (recommended 2026-11-27, §6 R7): move the journal's older dated entries into an archive file at the repo root and keep the timeline, the newest entries and the three appendices in `PROJECT_JOURNAL.md`; the three files hold about 550 KB and every small fix adds to all of them

### Spec conflicts to settle and write down

- [x] **Platform:** settled 2026-11-26. The app supports macOS and Windows, with Windows-only APIs guarded. (The PRD targets Windows only; the Manual also describes macOS.)
- [x] **Colors:** settled 2026-11-26. The Mockup palette and theme win, including its emerald status accents; Design's strict-monochrome rule is superseded.
- [x] **Fonts:** settled 2026-11-26. System sans-serif and monospace fonts, with Inter and SF Pro preferred; Manrope, Hanken Grotesk and JetBrains Mono are not bundled or downloaded. (Design specifies Manrope and Hanken Grotesk; the Template and `ui/theme.py` ask for Inter, Manrope and JetBrains Mono.) Applying it is an open item in §1.8.
- [x] **Quoter versus negotiation matrix:** built as one Negotiation tab holding both the lever matrix and the Smart Quoter. Say so if you want them separated.
- [x] **Database:** settled 2026-11-26. Local-first SQLite through `core/store.py`; the PostgreSQL, Notion and HubSpot sync described in the Manual and Template is not part of the architecture.
- [x] **Pricing source:** settled 2026-11-26. The three-tier table in `core/quoter.py` is kept as it is and nothing is invented. `context/context.md` repeats the same numbers for the model; the other service lines in PRD §1 have no price and are quoted as "needs a custom quote".
- [x] **Audio scope:** settled 2026-11-26. Microphone only for now, although the PRD and the Manual describe microphone plus system audio.
- [x] **Meeting title:** settled 2026-11-26. A generated, timestamped title with an optional editable field; the Manual's calendar or meeting-URL title is not part of it. Building it is an open item in §1.2.
- [x] **Toggle hotkey:** settled 2026-11-26. `Ctrl+K`, and `⌘K` on macOS; no `Alt+Space`. Built 2026-11-27 (§2.10).
- [ ] **Dashboard scope:** the Template includes "Revenue this month" and "Active projects" cards that the Manual does not describe, and the PRD's MVP does not include a dashboard at all.

---

## 6. Recommendations of 2026-11-27 (put on the list by the owner, to be worked on later)

The owner asked for recommendations, then said to add them here and to pick from them later; the tech stack stays as it is. Six of the seven were already open lines, so they are not counted twice: the table points at the line and names a first bite-sized step. The one new line is R7, in §5. None is started. When one is picked, it is split into steps under its own line first, and one step is done per turn. "Here" means in this repo, offline, with tests.

| # | Recommendation | Why | Where it is on this list | First bite-sized step | Can be done here |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R1 | Run one real call before more hardening | The audio, transcription and advice path has only run against test doubles; a real call shows which open items matter | §3 "Manual check with a real microphone and a real Groq key" | A run sheet in the walkthrough: what to install, the `.env`, a database inside the repo, what to say, what to write down | The run sheet yes; the call needs the owner's key and microphone |
| R2 | Hear the client | Only the microphone is captured, so advice is given on the owner's words, not the client's | §2.2 "System audio loopback capture" (deferred by the decision of 2026-11-26, which stands until the owner lifts it), §2.3 "Real speaker attribution", §1.6 "let the user pick input and loopback devices", §4.3 F3 (the wording) | Read `core/audio.py` and `core/session.py` and write down what a second audio source needs; prove two sources with fakes | The session side yes; real loopback needs Windows or a macOS loopback device |
| R3 | Advice that learns from the agency | `context/context.md` is sample data pasted whole into the prompt, and nothing is kept between calls | §2.8 (all four open lines), §2.5 "End-of-meeting summary and action items" | The end-of-meeting summary from the stored transcript, with a fake advisor | Yes, with fakes; real `context/` files are the owner's to write |
| R4 | Ask Groq for JSON | A reply that is almost JSON is shown raw as the cue | §2.4 "Token limit and JSON response mode on the chat request"; §4.1 Low, the almost-JSON line (scan F11) | `response_format` in the chat request, with the fake client asserting it is sent | Yes |
| R5 | Measure the time from speech to cue | Five-second audio chunks set a floor nobody has measured | §3 "Latency measurement from speech to on-screen advice" | Timestamps through the session with a fake clock, and a line in the log | The measuring code yes; real numbers need a real call |
| R6 | CI on macOS and Windows | Screen-share hiding and the global hotkey are Windows-only and have never run there | §3 "CI workflow" | A workflow file running the suite offscreen on both runners | The file yes; it runs only once pushed, and commits are not a focus now |
| R7 | Slim the living files | They cost more per fix than the code does | §5, the new line above | Agree what moves to the archive, then move it | Yes |
| R8 | Two privacy items before real client calls | A meeting cannot be deleted, and there is no written rule on telling the other party | §4 "Retention controls", §4 "Documented policy for capturing client audio" | Delete one meeting with its transcript, advice and quotes, in `core/store.py` | Yes |

Not put on the list: "commit after each step". The owner's answer was not to focus on commits (2026-11-27); it is written under the standing decisions.

## 7. Best-practice alignment with tools and research (asked by the owner 2026-11-28)

The owner asked for any relevant MCP server or research to be used to bring the code in line with best practices. That is many tasks, so it is one counted line cut into steps, one step per turn. It is a second round: the first (2026-11-26 and 2026-11-27, walkthrough "Researched practices") covered pytest-qt, SQLite connections and WAL, packaging, and Qt threads, object lifetime, exceptions in slots, signals and screens. Those are not repeated; the steps below are the areas that round left out.

**Tools, as found on 2026-11-28:**

| Tool | For | State | Path that works |
| :--- | :--- | :--- | :--- |
| Context7 MCP server | Current documentation of libraries | Configured in Ink, signed out; Ink reports "error sending request" (the same as problem 42). The server itself answers (HTTP 405 to a plain GET) | Its HTTP API, no key: `https://context7.com/api/v1/search?query=pyqt6` returned the PyQt6 entry. Official pages through web fetch as the second source |
| Semgrep MCP server | Static analysis for bugs and security | Configured in Ink, signed out (HTTP 401 without a login) | The Semgrep command-line tool from PyPI: `pip install --dry-run semgrep` resolves on Python 3.15.2. Not installed and not run yet |
| Web search and fetch | Official documentation, OWASP, PyPA | Available | Used directly |
| ruff, mypy, bandit, pyright | Lint, types | None installed (`command -v`); none in `.venv` | From PyPI when their step comes |

No other MCP server was added: these two are the ones that fit (documentation and code scanning), and both are already configured. Rules for every step: a tool is installed inside the repo in an ignored folder and never into the project's `.venv`, which stays exactly `requirements-dev.txt`; its settings, cache and temp files stay inside the repo; it sends no metrics; a scan or a reading step changes no code; each finding is looked up on this list before it is added (lesson 160), and each fix is its own later step with a test.

- [ ] **Bring the code in line with best practices, second round** (asked 2026-11-28)
  - [x] Step 1 (done 2026-11-28): the plan and the tools. This section; the two MCP servers found signed out and a working path proven for each; the areas the first round covered set aside. No code changed
  - [x] Step 2 (done 2026-11-28): Semgrep scan; no defect found, no code changed, no new line on this list. Semgrep 1.187.0 (community rules, no login) in `.pytest_cache/tools/semgrep-venv`, with its home, settings, cache and temp folder inside the repo and metrics off. The three rule sets planned (Python, security-audit, secrets; 236 rules) gave 0 findings on the 18 files of `main.py`, `core/` and `ui/`. A scratch file with seven seeded faults showed those sets miss SQL built from a string, so five wider sets were added (default, OWASP top ten, Bandit, SQL injection, command injection; 405 rules, all seven seeded faults found): 1 finding, `importlib.import_module(name)` in `_importable()` (`core/session.py:335`), a false positive because both callers pass a literal. Secrets: none in the 33 tracked files Semgrep reads, none in the tests (scanned as a copy, since Semgrep skips `tests/` by default; their 31 findings are `assert` and one `import subprocess`). The same patterns were also searched for by hand. Limits: single-file pattern matching, nothing about dependencies (step 8), nothing about this product's logic. Report: `SEMGREP_SCAN_2026-11-28.md` at the repo root, with the command to run it again
  - [x] Step 3 (done 2026-11-28): lint and type baseline; no defect found, nothing fixed or reformatted, no setting added. ruff 0.17.6 and mypy 2.4.1 in `.pytest_cache/tools/lint-venv`. ruff's standard rules: 26 findings in the application (12 deliberate `except Exception`, 5 strings joined inside a tuple, 3 import order, 2 old imports, 2 class-level tables, 2 others) and 28 in the tests; its security rules add nothing in the application; the classic error rules find only 3 unused imports, all in tests. With 26 rule families on: 149 and 1,686 (1,350 of them `assert`). The formatter would rewrite 37 of 48 files. mypy standard mode: 30 errors in the application, of which 14 are a fault in PyQt6's own stub for `pyqtSignal`, 3 the optional packages, 2 Windows-only, and 11 guards the checker cannot follow; `--strict` 291, nearly all missing annotations in `ui/` (return types on 104 of 116 functions in `core/`, 48 of 151 in `ui/`). All 87 standard findings were read. Report with the tables, the proposal and the commands: `LINT_TYPE_BASELINE_2026-11-28.md`. The proposal is written under §4 "Linting, formatting and type checking" and waits for the owner
  - [x] Step 4 (done 2026-11-28): the Groq calls read beside Groq's documentation; no code changed. Twelve findings in `GROQ_CALLS_REVIEW_2026-11-28.md`. The one that matters, G1: the default advice model `llama-3.3-70b-versatile` was retired for free and developer-tier keys on 2026-08-16, so a first real call would get no advice; written into §2.4 "Confirm the default model IDs". Three practices are followed (an explicit timeout and bounded retries, 16 kHz mono WAV, the key kept out of source and out of error messages). Six findings are lines already open (JSON mode and a token limit, debounce, rate-limit back-off, skipping silence, a language hint), now with Groq's parameter names (`response_format`, `max_completion_tokens`, `language`) and the request arithmetic: 12 transcriptions and 12 advice requests a minute of speech against published limits as low as 30 requests and 8,000 tokens a minute. Two are new lines: chunks under 10 seconds are billed as 10 (§2.3), and failures that cannot pass are retried all meeting (§2.4). Two are notes for the triage (a transcription prompt, two HTTP clients)
  - [ ] Step 5: audio capture against the sounddevice and PortAudio documentation: what a callback may do, status flags, closing a stream (`core/audio.py`). Overlaps §4.3 F12
  - [ ] Step 6: the window against Qt's documentation on accessibility, keyboard focus and high-DPI (`ui/`). Overlaps §1.8 "Keyboard focus order and accessible names" and tall panel step 6
  - [ ] Step 7: security and privacy of an app that sends call audio and local context to a model: OWASP's list for LLM applications, secrets, file permissions, what is logged (`core/config.py`, `core/llm.py`, `core/store.py`)
  - [ ] Step 8: project metadata and dependencies against the PyPA guides: `pyproject.toml`, the licence field for GPL v3, version bounds, a check of known vulnerabilities in dependencies
  - [ ] Step 9: triage. Every finding of steps 2 to 8 on this list once, ranked, with a first bite-sized step; the owner picks
  - [ ] Step 10: close. The practices that can be tested added to `tests/test_best_practice_audit.py`, the walkthrough's "Researched practices" brought up to date. The fixes themselves are their own lines, one per turn
