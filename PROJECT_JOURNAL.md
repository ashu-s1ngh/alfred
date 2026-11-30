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
| 12 | 2026-11-27 | The notch follows screen changes | `reposition()` wired to four screen signals; built by two agents against one contract | 707 | in `7edb4a5` |
| 13 | 2026-11-27 | Bug and vulnerability scan (no code changed) | 22 findings listed in checklist §4.1: 2 high, 6 medium, 14 low | 707 | in `7edb4a5` |
| 14 | 2026-11-27 | Panel-sizing fix (§4.1, first high finding) | `natural_height()` drops stale cached sizes before measuring; the panel fits new text at once | 715 | `7edb4a5` |
| 15 | 2026-11-27 | New checkout set up (`a.l.f.r.e.d-try`) | A fresh environment, a proven baseline, the candidates for the next item laid out | 715 | none (documents only) |
| 16 | 2026-11-27 | Closed-window fix, step 1 of 3 (§4.1, second high finding) | Closing the window stops the session: microphone released, meeting row ended. The app does not quit yet (step 2) | 719 | in `686eb20` |
| 17 | 2026-11-27 | Closed-window fix, step 2 of 3 | Closing the window also quits the app; the finding is closed | 724 | in `686eb20` |
| 18 | 2026-11-27 | Closed-window fix, step 3 of 3 | Tests for a close that comes from the window system; the real-key check written out as a manual item | 727 | in `686eb20` |
| 19 | 2026-11-27 | Session-state fix, step 1 of 3 (§4.1, first medium finding) | A failed un-mute is shown truthfully and can be retried; the state after a failure is read from the microphone | 730 | in `686eb20` |
| 20 | 2026-11-27 | Session-state fix, step 2 of 3 | A failure from the previous meeting's call no longer touches the new meeting | 732 | in `686eb20` |
| 21 | 2026-11-27 | Session-state fix, step 3 of 3 | The state after a failure is chosen and set as one action; the finding is closed | 734 | in `686eb20` |
| 22 | 2026-11-27 | Second bug check: a review of the two fixes and a hunt through the rest | 20 findings in checklist §4.2; the 5 in the fixes themselves fixed, 15 listed (3 medium, 12 low) | 746 | `686eb20` |
| 23 | 2026-11-27 | New checkout set up (`alfred`) | A fresh environment, a proven baseline, the candidates for the next item laid out | 746 | none (documents only) |
| 24 | 2026-11-27 | Three privacy fixes in one hour (§4.2 medium twice, §4.1 medium) | A double-click counts as one click on the capture controls; a new meeting opens clean; a failed call stays on the pill | 772 | in `f5174ee` |
| 25 | 2026-11-27 | Follow-ups to the three fixes | A "recovered" event ends the pill's "Error" after a silent call that works; a double-click on Save stores one deal (step 1 of 3 of the Save finding) | 778 | in `f5174ee` |
| 26 | 2026-11-27 | Save finding, steps 2 and 3 (§4.2 medium, closed) | An unchanged form is saved once; a saved form is not carried into the next meeting | 790 | in `f5174ee` |
| 27 | 2026-11-27 | First steps of two §4.1 medium findings | A model target below the floor is refused; a line or advice whose database write fails is still shown | 802 | in `f5174ee` |
| 28 | 2026-11-27 | Both §4.1 findings closed (second steps) | One target everywhere: the model's figure is never displayed; a meeting whose end failed is ended later with its real end time | 807 | in `f5174ee` |
| 29 | 2026-11-27 | The model's price as a suggestion (owner decision; replaces step 2 of row 28) | "AI suggests $21k" beside the target, at or above the floor only; a Use button makes it the target everywhere; the pricing rule revised | 817 | `f5174ee` |
| 30 | 2026-11-27 | New checkout set up (`alfred-alt`) | A fresh environment, a proven baseline, rows 24 to 29 found committed, the candidates for the next item laid out | 817 | none (documents only) |
| 31 | 2026-11-27 | Panel taller than the screen, step 1 of 3 (§4.1 medium) | The window stops at the bottom of the screen; the buttons, the toast and the footer stay in view. Text that does not fit is cut until step 2 | 825 | in `7cbd97c` |
| 32 | 2026-11-27 | Independent scan by an agent with no project history (no code changed) | 17 findings in `INDEPENDENT_BUG_SCAN_2026-11-27.md`: 11 already listed, 7 new open lines in checklist §4.3 (1 medium, 5 low, 3 weak tests) | 825 | in `7cbd97c` |
| 33 | 2026-11-27 | Levers carried into the next meeting, step 1 of 3 (§4.3 medium, scan finding F5) | A new meeting unticks every trade lever; Save Deal stores the agency's price, not the last client's | 829 | in `7cbd97c` |
| 34 | 2026-11-27 | Levers finding, step 2 of 3: the Smart Quoter | A new meeting empties the Smart Quoter; the copied summary holds no old quote. The ratings question closed by the owner ("leave it") | 832 | `7cbd97c` |
| 35 | 2026-11-27 | New checkout set up (`alfred-dev`) | A fresh environment, a proven baseline, rows 31 to 34 found committed, the open steps laid out as candidates | 832 | none (documents only) |
| 36 | 2026-11-27 | Tall panel, step 2 of 3 (§4.1 medium) | Each tab scrolls inside the capped window; no scroll bar when it fits; a long word no longer widens the tab | 848 | in `f9993e1` |
| 37 | 2026-11-27 | Levers finding, step 3 of 3 (§4.3 medium, closed) | One test over every control on the tabs and the pill; no code changed | 849 | in `f9993e1` |
| 38 | 2026-11-27 | Meeting end not retried at quit, step 1 of 2 (§4.3 low, scan finding F8) | The stop made at quit waits for the stop under way, then retries the failed end | 850 | in `f9993e1` |
| 39 | 2026-11-27 | Tall panel, step 3 of 9 (§4.1 medium): the opening bounce | The old step 3 cut into seven; the opening no longer carries a capped or nearly full panel below the screen | 862 | in `f9993e1` |
| 40 | 2026-11-27 | Recommendations put on the list (no code changed) | Eight recommendations in checklist §6: seven point at lines already open, one is new; commits are not a focus | 862 | none (documents only) |
| 41 | 2026-11-27 | Tall panel, step 4 of 9 (§4.1 medium): the scroll position | A tab always opens at its top: on opening the panel, on a tab switch, in a new meeting | 867 | `f9993e1` |
| 42 | 2026-11-27 | Documents checked; screen awareness written down (no code changed) | The three files agree with the code and the counts; a new feature in checklist §2.11, 13 open lines, 3 of them the owner's decisions | 867 | none (documents only) |
| 43 | 2026-11-27 | Screen awareness: the three decisions taken (no code changed) | Key `Ctrl+Shift+K`; a look is a cue or context for advice; off until switched on, then automatic in meetings. Written down, not built | 867 | none (documents only) |
| 44 | 2026-11-28 | New checkout set up (`alfred-main`) | A fresh environment, a proven baseline, rows 36 to 43 found committed, the open steps laid out as candidates | 867 | none (documents only) |
| 45 | 2026-11-28 | Meeting end not retried at quit, step 2 of 2 (§4.3 low, scan finding F8, closed) | Two tests that take a quit while listening through the real window and `main()` with a failing store; no source file changed | 869 | in `cf2bab8` |
| 46 | 2026-11-28 | Best-practice alignment, second round: step 1 of 10, the plan and the tools (no code changed) | Checklist §7: ten steps; the Context7 and Semgrep MCP servers found signed out, a working path proven for each | 869 | none (documents only) |
| 47 | 2026-11-28 | Best-practice alignment, step 2 of 10: the Semgrep scan (no code changed) | 405 rules over the application code: no defect, one false positive, no secret; the scanner itself checked with seven seeded faults; `SEMGREP_SCAN_2026-11-28.md` | 869 | none (documents only) |
| 48 | 2026-11-28 | Hourly routine: the suite and the Semgrep scan (asked by the owner; no code changed) | A routine in this chat every hour at :51; first run by hand: 869 passed, the scan at its baseline of one false positive | 869 | none (documents only) |
| 49 | 2026-11-28 | Best-practice alignment, step 3 of 10: lint and type baseline (no code changed) | ruff and mypy find no defect; 87 standard findings read; a proposal for which rules to adopt; `LINT_TYPE_BASELINE_2026-11-28.md` | 869 | none (documents only) |
| 50 | 2026-11-28 | Lint proposal accepted; step 1 of 7: the ruff settings (§4) | `[tool.ruff]` in `pyproject.toml`: standard and security rules at 110 columns; nothing fixed yet, 67 findings to clear | 869 | `cf2bab8` |
| 51 | 2026-11-28 | Best-practice alignment, step 4 of 10: the Groq calls (no code changed) | The default advice model was retired for ordinary keys in August; 12 findings, 2 new lines; `GROQ_CALLS_REVIEW_2026-11-28.md`. An agent started on a testing manual | 869 | none (documents only) |
| 52 | 2026-11-28 | New checkout set up (`alfred-work`) | A fresh environment, a proven baseline, rows 44 to 51 found committed, a testing manual found committed with no record of a check, the candidates laid out | 869 | none (documents only) |
| 53 | 2026-11-28 | Two agents, one task each; best-practice alignment, step 5 of 10: audio capture (no code changed) | The fix F12 names would catch one of three ways a microphone goes quiet; 15 findings, 2 new lines; `AUDIO_CAPTURE_REVIEW_2026-11-28.md` | 869 | none (documents only) |
| 54 | 2026-11-28 | Tall panel, step 6 of 9 (§4.1 medium): the keyboard in a scrolled tab | The scroll areas are no longer invisible focus stops, and a control that takes the focus from the tab bar or the header is scrolled into view; four open questions listed as steps 6a to 6d | 913 | in `1a30cce` |
| 55 | 2026-11-28 | Tall panel, step 6d (§4.1 medium): the wheel over a dropdown | A scroll past a dropdown no longer changes its choice or the price; the tab scrolls | 942 | `1a30cce` |
| 56 | 2026-11-28 | Best-practice alignment, step 7 of 10: security and privacy of the model calls (no code changed) | Nothing high; real context would sit in a folder git tracks, and zero retention is Groq's setting, not ALFRED's; 14 findings, 4 new lines; `LLM_SECURITY_PRIVACY_REVIEW_2026-11-28.md` | 942 | none (documents only) |
| 63 | 2026-11-28 | New checkout set up (`alfred-lab`) | A fresh environment, a proven baseline, rows 52 to 56 found committed; rows 57 to 62 are not in `main` (they are the uncommitted working tree of `alfred-next`), so the numbers are kept free for them | 942 | none (documents only) |
| 64 | 2026-11-28 | Two agents, one task each: the quiet microphone, step 1 (§4.3, F12), and the tab opened by a button, step 6a (§4.1) | A microphone that delivers nothing for 3 seconds is reported once and the pill keeps "Error" until audio returns; a tab opened by a button is scrolled to the control that got the focus | 976 | not committed |
| 65 | 2026-11-28 | Second round, the same two agents: pure silence (§4.3, F12 step 2) and the mouse click (§4.1, step 6a-i) | Silent chunks are never transcribed, and a microphone silent since it was opened is reported once; the lead's first rule (report every silent spell) was corrected in the same turn. A tab opened with the mouse opens at its top | 999 | not committed |
| 66 | 2026-11-28 | Third round, the same two agents: a stream that ends by itself (§4.3, F12 step 3) and the panel opened again (§4.1, step 6a-ii) | A finished stream is reported at once with the advice that fits it; the panel reopened from the keyboard of the active window is scrolled to the control the focus returns to | 1032 | not committed |
| 67 | 2026-11-28 | Fourth round, the same two agents: lost audio counted and logged (§4.3 F12 step 4, §2.2) and the opening without a jump (§4.1, step 6a-vi) | Overflows and chunks thrown away are counted on the audio thread and logged once by the worker; the panel opened from the keyboard is at the focused control from its first frame | 1061 | not committed |
| 68 | 2026-11-28 | Fifth round, the same two agents: real context out of the repository (§4, security review L1, step 1) and the toast (§4.1, step 6a-iii) | Real context is read from the per-user data folder, the repository's `context/` is the sample and git ignores the rest; a toast no longer pushes the focused control out of view | 1103 | not committed |
| 69 | 2026-11-28 | New checkout set up (`alfred-base`) | A fresh environment and a proven baseline; rows 63 to 68 found committed as `0941428` (their rows above are left as written, see the entry); rows 57 to 62 are still not in `main`, so their numbers stay free | 1103 | none (documents only) |
| 70 | 2026-11-28 | Two agents started in `alfred-base`, one task each: the context folder made at start-up (§4, L1 step 2) and the Privacy tab naming the folder in use (§4, L1 steps 3a and 3a-i) | The per-user `context` folder exists after the first start, for the owner only; the tab says in amber when the sample's prices are in use and where the real file goes; a window that stopped opening with no home folder was caught before it was recorded | 1132 | not committed |
| 71 | 2026-11-28 | Second round, the same two agents: the settings record who chose the context folder (§4, L1 step 3c-i) and the testing manual's commands (§4, L1 step 4a) | `ALFRED_CONTEXT_DIR` set means start-up makes nothing and says nothing; the manual's APP command, which had begun to make a folder in the tester's home, names the sample and stays in the repo | 1147 | not committed |
| 72 | 2026-11-28 | Third round, the same two agents: no home folder at start-up (§4) and the Privacy tab's card by the settings' record (§4, L1 step 3c-ii) | A missing home folder with a path variable unset is one line naming the variable and exit 2, not a traceback; the card has four states, each true by construction, and no hedge; step 3c closed | 1162 | not committed |
| 73 | 2026-11-28 | Fourth round, the same two agents: what is wrong with a context folder (§4, L1 step 3b-i) and the manual's rehearsal script (§4, L1 step 4c) | `context_problem()` answers missing, empty or unreadable and agrees with the loader, not wired yet; a start-up traceback for an unreadable file confirmed and pinned; the rehearsal names its own paths and no longer lists the real per-user folder | 1184 | not committed |
| 74 | 2026-11-28 | Fifth round, the same two agents, assigned by the owner by name: the tab says there is no context (§4, L1 step 3b-ii) and an unreadable context file (§4, L1 step 3b-iv) | A folder that gives the model nothing is said in red with its reason; a file that cannot be read refuses a live start with one line and exit 2; a stale-bytecode fault in the mutation checks found and closed | 1203 | not committed |
| 75 | 2026-11-28 | Sixth round, the same two agents, assigned by name: no context at all (§4, L1 step 3b-v) and the mouse rule on the tab bar (§4.1, step 6a-v); by the lead, `PREFERENCES.md` and L1 step 4b | A live session never starts without the whole context; a click on any button that opens a tab opens it at its top; the owner's rules are in one file; L1 step 4 closed | 1218 | not committed |
| 76 | 2026-11-28 | Seventh round, the same two agents ("any promises left? go ahead"): a per-user folder that cannot be read (§4, L1 step 3b-iii) and a screen that becomes shorter (§4.1, step 6a-vii) | The sample no longer stands in for a folder that could not be read: red on the tab, refused for a live call; after a screen change the focused control is in view if it was | 1255 | not committed |
| 77 | 2026-11-28 | New checkout set up (`alfred-core`) | A fresh environment and a proven baseline; rows 69 to 76 found committed as `07a20ad` (their rows above are left as written, see the entry); the owner's rules were read from `PREFERENCES.md` and not restated; rows 57 to 62 are still not in `main`, so their numbers stay free | 1255 | none (documents only) |
| 78 | 2026-11-28 | Two agents started in `alfred-core`, one task each: the refusal names the kind of folder (§4, L1 step 3b-viii) and the font measurement (§1.8, the font decision, step 1) | A live start refused for the per-user folder says "the per-user context folder"; the font change is sized by numbers (one failing test, one button 4 pixels short, the warning explained); a crash that comes and goes in the suite's first test was found, shown to be older than the round, and listed | 1264 | not committed |
| 79 | 2026-11-28 | Second round, the same two agents: the crash diagnosed (§3) and no button narrower than its text (§1.8, the font decision, step 2) | The crash is the test harness's and not the app's: the collector frees a window a test has let go of while Qt is still delivering an event to it; a repro that crashes every time and three fix options, none built. `OpenMatrixBtn` takes its width from its text, no pixel moved today | 1273 | not committed |
| 80 | 2026-11-28 | The owner's request for motion written down (§1.9, new) | "The app looks too static": the request, how "fit our app" is read, and ten small steps are on the checklist and in `PREFERENCES.md`; nothing built, no agent used | 1273 | none (documents only) |
| 81 | 2026-11-28 | Third round, the same two agents, cut short: the crash's fix (§3, step 2) and the motion survey (§1.9, step 1); and the owner's rule that the docs are kept updated goes into `PREFERENCES.md` | Both agents stopped when the account's model key ran out of credit, with no report. The crash's fix was in the tree and whole; the lead proved it itself and the suite no longer ends in a segmentation fault under forced collection. The survey is half done and stays open | 1281 | not committed |
| 82 | 2026-11-28 | The motion survey finished (§1.9 step 1), the frontend agent alone | What moves today and what does not, measured; an opacity effect is unusable inside the panel and a painted veil is not; a motion table of six durations and three easings; the steps of §1.9 rewritten in the survey's order, two candidates dropped; the report kept as `MOTION_SURVEY_2026-11-28.md` | 1281 | none (documents only) |
| 83 | 2026-11-28 | New checkout set up (`alfred-try`) | A fresh environment and a proven baseline; rows 77 to 82 found committed as `71c7f41` (their rows above are left as written, see the entry); the commit holds what the journal says it holds; the scratch tools of `alfred-core` did not come with it; rows 57 to 62 are still not in `main` | 1281 | none (documents only) |
| 84 | 2026-11-28 | Two agents started in `alfred-try`, one task each: the motion switch (§1.9 step 2) and the closed windows that stay referenced (§3) | `ui/motion.py`: the durations and curves in one place and one switch; the window's animation and the pulse start through it, and the suite runs with motion off except 62 tests that ask for it. The "seven" windows are 51, held by pytest-qt's undelivered `deleteLater()`: the tests' doing, not the app's; nothing fixed, a new line holds the options | 1298 | not committed |
| 85 | 2026-11-29 | Second round, the same two agents: the switch follows the system's reduce-motion setting (§1.9 step 3, and the §1.1 line) and the cost of the piled-up windows is measured (§3, step 1) | With less motion asked of the system the dot is steady and nothing animates, also when the setting changes while the app runs; where Qt cannot say, motion is on. The closed windows cost the suite memory, not time: about 930 MB at the peak against about 205 MB with them deleted; the fix is measured and not built | 1313 | not committed |
| 86 | 2026-11-29 | Third round, the same two agents: a window that ends stops every animation under it (§1.9 step 4) and the harness deletes a test's closed windows at that test's teardown (§3, the pile-up line, step 2) | `shutdown()` stops what it finds, not what it names, and a test that starts everything under the window covers animations not yet written. The suite's peak memory is 197 MB, down from about 930; the crash's protection holds. Found: one existing test leaves the application quitting, which fails and hangs whatever waits on an event loop next | 1326 | not committed |
| 87 | 2026-11-29 | The owner's rule on size, said again and sharper, written into `PREFERENCES.md`; step 5 of §1.9 split by it | One small task per run, for the lead and for each agent; a step with two parts is two steps. Step 5 is now 5a (a pressed look for buttons) and 5b (the pill answers the pointer); no code, no agent | 1326 | none (documents only) |
| 88 | 2026-11-29 | Fourth round, the same two agents, one small step each: a held button looks held (§1.9 step 5a) and the state a quit request leaves behind is named (§3, the quit-request line, step 1) | Seven `:pressed` rules in the stylesheet, one rung past hover, no pixel of geometry moved: the first step of the motion work the owner can see. A quit request answered with no event loop running makes every later event loop return at once; one turn of `app.exec()` takes it back; the app is not affected; nothing built | 1335 | not committed |
| 89 | 2026-11-29 | Fifth round, the same two agents, one small step each: the pill answers the pointer (§1.9 step 5b) and the quit request is taken back by its own helper (§3, the quit-request line, step 2) | The pill's border brightens under the pointer and nothing else changes; one route still leaves it lit (a collapse with the pointer where the panel was), written down as step 5c and not built. The test that left the application quitting now leaves it clean, and the pair that hung passes in 0.4 seconds | 1350 | not committed |
| 90 | 2026-11-29 | The `alfred-try` chat wrapped up | No promise was open; nothing in the background; the suite run once more and the documents read against the code; the state handed over in one entry: what is uncommitted, what is next, what waits for the owner | 1350 | none (documents only) |
| 91 | 2026-11-29 | New checkout set up (`alfred-edit`) | A fresh environment and a proven baseline; rows 83 to 90 found committed as `b9cdb7e` (their rows above are left as written, see the entry); the commit holds the 19 files the wrap-up named; the scratch tools of `alfred-try` did not come with it; rows 57 to 62 are still not in `main` | 1350 | none (documents only) |
| 92 | 2026-11-29 | Two tasks for each agent, one after the other, at the owner's word: the pill is not left lit after a collapse (§1.9 step 5c) and the bounce's overshoot is written once (step 2a); the Ctrl+C test's failure is a race, found (§3, step 1), and a broken sample is named as the sample (L1 step 3b-x) | The pill is lit only while the cursor is really over it, and the §1.1 line is done. `motion.OVERSHOOT` is the one place the 0.1 is written. The Ctrl+C test starts its clock before the app is ready for the signal: 0 of 40 idle, 1 of 20 beside two busy processes, 20 of 20 with every core busy; nothing changed in the tree, the fix is step 2. A refusal with no variable and the sample in use says `the sample context folder` | 1366 | none |
| 93 | 2026-11-29 | A second round of two tasks for each agent: the pill asks when its window moves (§1.9 step 5d) and the harness answers for the cursor in every test (step 5e); the Ctrl+C test no longer races the start (§3, step 2) and `main()`'s line is pinned for a sample the variable names (L1 step 3b-xii) | A window moved at the same size leaves no stale pill, and no test depends on where the machine's pointer is. The Ctrl+C test starts its timer from the event loop and takes back what it posted: with a slowed start the old test fails every time and the new one never; its line is done. Three new cases pass today and fail when the sample rule is made too wide. One new open line: a harness test that errors when selected alone | 1383 | none |
| 94 | 2026-11-29 | A third round, the tasks named by the owner by step, two for each agent, tests only: the edge of the bounce check pinned (§1.9 step 2b) and the quit request among the ends of a window (step 4b); the harness test that gave an error alone (§3, step 1) and the slot-error test's posted timers (§3, the Ctrl+C line, step 5) | A bounce that just fits is kept and one a pixel too long is not, shown by three mutants. A window ended by the quit request leaves nothing running, and the pair that once hung passes in under a second. The test of a run that never loaded Qt passes when selected alone; its line is done. A quit posted before a failed `run_app()` ended the app's run in a later test: the test now stops what it posted. No file of `ui/` or `core/` changed | 1387 | none |
| 95 | 2026-11-29 | A fourth round, the tasks named by the owner: a probe of a hidden window shown under the cursor (§1.9 step 5f) and a bounce half a pixel too long (step 2c); the two tests that left a 3-second quit posted (§3, the Ctrl+C line, steps 6a and 6b) | The probe found the gap (a dark pill under a resting cursor after a hide and show; the app never hides its window) and showed the lead's planned cure wrong; no app code changed, the cure is decided as step 5g, and six tests of it wait as strict expected failures. The bounce check cannot round its need down unseen. An app run right after either of the two tests now lasts its time | 1393 (and 6 expected failures) | none |
| 96 | 2026-11-29 | The `alfred-edit` chat wrapped up | No promise was open; no routine, background task or process of this chat existed to close, and the two agents are idle; the suite run once more and the documents read against the code (two living cells put right); the state handed over in one entry: what is uncommitted, what is next, what waits for the owner | 1393 (and 6 expected failures) | none (documents only) |
| 97 | 2026-11-29 | New checkout set up (`alfred-v2`) | A fresh environment and a proven baseline; rows 91 to 96 found committed as `45feeda` (their rows above are left as written, see the entry); the commit holds the 17 files the wrap-up named; the origin is now `ashu-s1ngh/alfred_v2`; the scratch tools of `alfred-edit` did not come with it; rows 57 to 62 are still not in `main` | 1393 (and 6 expected failures) | none (documents only) |
| 98 | 2026-11-29 | Two agents started in `alfred-v2`, one small step each: a pill shown again asks where the cursor is (§1.9 step 5g) and the Ctrl+C test says the net did not fire (§3, the Ctrl+C line, step 6d) | `NotchWindow.event()` has the pill ask at `ShowToParent`; the six expected failures pass and the mark is gone. One assertion closes a test that a do-nothing handler passed. Step 5g cut in two first (5g-i, the backend's read); a mutant found the override's guard unpinned (5g-ii) | 1399 | none (not committed) |
| 99 | 2026-11-29 | Second round, the same two agents, the steps named by the owner: the override's guard pinned (§1.9 step 5g-ii) and the override read by a second pair of eyes (step 5g-i) | One test, two cases: an open panel hidden and shown again leaves the pill behind it at rest; the guard out fails it. The read found the override sound and one gap: a window restored from minimised is sent no `ShowToParent` (new step 5g-iii, a decision first). An agent's mutant stayed in the real file for 45 seconds | 1401 | none (not committed) |
| 100 | 2026-11-29 | Third round, the same two agents: the veil itself, used nowhere yet (§1.9 step 6a, after step 6 was cut in five) and one `once()` for three tests (§3, the Ctrl+C line, step 6c) | `Veil` in `ui/widgets.py`: a painted child that covers its parent and clears, hidden at its end and at once with motion off; nothing is seen yet. The three copies of `once()` are one in `tests/fakes.py`; the proof the step asked for does not bite, because a passing test's timers die with it (new steps 6e and 6f) | 1406 | none (not committed) |
| 101 | 2026-11-29 | The `alfred-v2` chat wrapped up | No promise was open; no routine, background task or process of this chat existed to close, and the two agents are idle; the suite run once more and the documents read against the code (two living cells put right); the state handed over in one entry: what is uncommitted, what is next, what waits for the owner | 1406 | none (documents only) |
| 102 | 2026-11-29 | New checkout set up (`alfred-v2-alt`) | A fresh environment and a proven baseline; rows 97 to 101 found committed as `9039b22` (their rows above are left as written, see the entry); the commit holds the 11 files the wrap-up named; `PREFERENCES.md` taken as the rule book at the owner's word, not edited; rows 57 to 62 are still not in `main` | 1406 | none (documents only) |
| 103 | 2026-11-29 | Two agents started in `alfred-v2-alt`, one small step each, named by the owner: the veil lets a click through and keeps to its parent (§1.9 step 6b) and the comments say what the stops are for (§3, the Ctrl+C line, step 6e) | `Veil` is transparent for the mouse and follows its parent's size while shown (an event filter); the `NoFocus` line left out as the default, the behaviour pinned; `once()` says the stop is for the test that fails; found: a parent hidden during a lift (new step 6b-i) | 1410 | none (not committed) |
| 104 | 2026-11-29 | Second round in `alfred-v2-alt`, the steps named by the owner: the veil lifts on a tab switch, the first animation that is seen (§1.9 step 6c), and a proof for the third test's stops (§3, the Ctrl+C line, step 6f) | `theme.PANEL_RGBA`; one `tab_veil` over `tab_stack`, lifted in `switch_tab()` when the tab really changes in a panel in sight; no existing test touched; on a copy, a failed test without its stops ends the app's next 4-second run at 0.09 seconds, with them it lasts 4: the stops are needed | 1415 | none (not committed) |
| 105 | 2026-11-29 | Third round in `alfred-v2-alt`, the steps named by the owner, each cut in two first, tests only: the Tab walk on a capped panel is the same while the veil lifts (§1.9 step 6d) and a window that ends in the middle of a lift (§1.9 step 6e) | The walk passes, proven by mutants (8 cases); **found: a window ended mid-lift keeps a half-clear veil over its tab**, by all five ends, kept as 5 strict expected failures; the cure decided (in `Veil`, step 6e-ii) and not built; new steps 6d-i, 6d-ii, 6e-i, 6e-ii | 1423 (and 5 expected failures) | none (not committed) |
| 106 | 2026-11-29 | The `alfred-v2-alt` chat wrapped up | No promise was open; no routine, background task or process of this chat existed to close, and the two agents are idle; the suite run once more and the documents read against the code (no difference); the state handed over in one entry: what is uncommitted, what is next, what waits for the owner | 1423 (and 5 expected failures) | none (documents only) |
| 107 | 2026-11-29 | New checkout set up (`alfred-v2-dev`) | A fresh environment and a proven baseline; rows 102 to 106 found committed as `ba60a99` (their rows above are left as written, see the entry); the commit holds the 14 files the wrap-up named; `PREFERENCES.md` taken as the rule of this chat at the owner's word, not edited; rows 57 to 62 are still not in `main` | 1423 (and 5 expected failures) | none (documents only) |
| 108 | 2026-11-29 | Two agents started in `alfred-v2-dev`, one small step each, named by the lead's list and the owner's word: a veil whose fade is stopped hides (§1.9 step 6e-ii) and less motion asked in the middle of a lift (step 6e-i) | `Veil` hides on its fade's `stateChanged` to Stopped, in place of `finished`: problem 168 fixed, the five expected failures pass without a mark; one new test; proven on a copy. The less-motion test found a fault: the veil goes on clearing after the system asks for less, kept as 1 strict expected failure; the cure decided (in `_on_motion_change`, step 6e-iii) and not built; new steps 6e-iii, 6e-iv | 1429 (and 1 expected failure) | none (not committed) |
| 109 | 2026-11-29 | Second round in `alfred-v2-dev`, one small step each: less motion asked while something moves puts it at its end (§1.9 step 6e-iii) and a click at a button during a lift (step 6d-i, after step 6d-i was cut in two) | `_on_motion_change()` puts every running animation under the window that has an end at its end, found and not named: problem 170 fixed, the expected failure passes without a mark; one new test; proven on a copy. A click at Start Listening on a capped panel passes the lifting veil, delivered at the window; proven by a mutant. New steps 6d-iii, 6b-ii, 6e-v, 6e-vi, 6e-vii | 1432 | none (not committed) |
| 110 | 2026-11-29 | Third round in `alfred-v2-dev`, the steps named by the owner: the needless `_play_out()` call comes out (§1.9 step 6e-vii) and a click beside the controls during a lift (step 6d-iii) | `_on_motion_change()` is the loop alone; with the loop out three tests fail, the opening's among them. A click on a label or on the margin of a capped Deals tab under the lifting veil leaves the cursor in the field, delivered at the window; a veil that takes clicks and the focus fails both cases. No new step | 1434 | none (not committed) |
| 111 | 2026-11-29 | Fourth round in `alfred-v2-dev`, the steps named by the owner, tests only: the plain-parent click test holds its fade (§1.9 step 6b-ii) and the focus at the lift itself (step 6d-ii) | The click test can no longer pass with the veil gone. Space on a tab button leaves the focus on it, with the veil lifting as with motion off; a veil that takes the focus at its lift fails both cases. The reason written on step 6d-ii is corrected: that mutant already failed 29 tests, in `ba60a99` too. New step 6b-iii | 1436 | none (not committed) |
| 112 | 2026-11-29 | The suite run at the owner's word, and a new rule: replies are one-liners | The suite as it stands after row 111, nothing changed in between; the rule written into `PREFERENCES.md` section 4 | 1436 | none (not committed) |
| 113 | 2026-11-29 | Checked for anything left running, at the owner's word | Nothing of this chat is running or scheduled and nothing was there to close; short pytest runs seen on the machine belong to another checkout and were left alone | 1436 | none (not committed) |
| 114 | 2026-11-29 | The `alfred-v2-dev` chat wrapped up | No promise was open; no routine, background task or process of this chat existed to close, and the two agents are idle; the suite run once more and the documents read against the code (one sentence on the state of the motion wish added to `PREFERENCES.md`); the state handed over in one entry: what is uncommitted, what is next, what waits for the owner | 1436 | none (documents only) |
| 115 | 2026-11-29 | New checkout set up (`alfred-v2-main`) | A fresh environment and a proven baseline; rows 107 to 114 found committed as `4d7e484` (their rows above are left as written, see the entry); the commit holds the 9 files the wrap-up named; `PREFERENCES.md` taken as the standing habit of this chat at the owner's word, not edited; rows 57 to 62 are still not in `main` | 1436 | none (documents only) |
| 116 | 2026-11-29 | Two agents started in `alfred-v2-main`, one small step each, named by the owner, tests only: less motion asked while an animation runs backward (§1.9 step 6e-v) and a parent hidden and resized during a lift (step 6b-i, after it was cut in two) | The loop's backward branch is run by a test and a mutant fails it; **a fault found: a parent resized while it is hidden comes back under a veil of its old size**, kept as one strict expected failure; the cure is decided (step 6b-iv, one line), not built | 1437 (and 1 expected failure) | none (not committed) |
| 117 | 2026-11-29 | Second round in `alfred-v2-main`, one small step each, named by the owner: the veil follows a parent resized out of sight (§1.9 step 6b-iv, the cure of problem 174) and a parent deleted in the middle of a lift (step 6e-iv, tests only) | `Veil.eventFilter` asks `not self.isHidden()`; the expected failure passes without its mark; a parent deleted with its veil lifting raises and logs nothing, by both deletions, and what guards that is the kind of the connection: a lambda in its place fails both cases | 1440 | none (not committed) |
| 118 | 2026-11-29 | Third round in `alfred-v2-main`, one small step each: the plain-parent Tab test holds its fade (§1.9 step 6b-iii, tests only) and, after step 7 was cut in seven, the tab marker itself (step 7a) | The Tab test can no longer fail on a slow machine and still fails for a veil that takes the focus; `TabMarker` is in `ui/widgets.py` with five tests in a new file, used nowhere, so nothing is seen yet; one line of it has no test, new step 7a-ii | 1445 | none (not committed) |
| 119 | 2026-11-29 and 2026-11-30 | Fourth round in `alfred-v2-main`, one small step each, named by the owner: a slide during a slide starts again (§1.9 step 7a-ii, tests only) and, after step 7b was cut in two, the marker's fill as numbers (step 7b) | The one line of the marker that had no test has one; `theme.HOVER_RGBA = (255, 255, 255, 25)`, the alpha read off Qt and not guessed, with a test that tells 24 and 26 from it; the round was cut off once by a model error before the frontend's turn ran, and was taken up again at the owner's "Continue" with nothing lost | 1448 | none (not committed) |
| 120 | 2026-11-30 | The suite run once more at the owner's word | The suite as it stands after row 119, nothing changed in between: all pass, none fails, none is skipped or expected to fail | 1448 | none (not committed) |
| 121 | 2026-11-30 | Checked for anything left running, at the owner's word | Nothing of this chat is running or scheduled and nothing was there to close: no routine on the account, no background task or monitor, both agents ended, no pytest alive; the only processes that name this folder are the chat's own program and the terminal command that started it, left alone | 1448 | none (not committed) |
| 122 | 2026-11-30 | The `alfred-v2-main` chat wrapped up | No promise was open; no routine, background task or process of this chat existed to close, and the two agents are idle; the suite run once more and the documents read against the code (one sentence on the state of the motion wish added to `PREFERENCES.md`); the state handed over in one entry: what is uncommitted, what is next, what waits for the owner; **the origin's `main` has moved to `1b53258` since the setup**, not fetched here | 1448 | none (documents only) |
| 123 | 2026-11-30 | New checkout set up (`alfred-v2-next`), and a new rule | A fresh environment and a proven baseline; rows 115 to 122 found committed, as `1b53258` (rows 115 and 116) and `a39ee8c` (rows 117 to 122), both the `alfred-v2-main` chat's own, so no row numbers met (their rows above are left as written, see the entry); **the owner's new rule written into `PREFERENCES.md` section 3: never out of this folder and never into another chat's data, at any cost**; rows 57 to 62 are still not in `main` | 1448 | none (documents only) |
| 124 | 2026-11-30 | Two agents started in `alfred-v2-next`, one small step each, named by the owner: the rule that switches a sliding tab's own fill off (§1.9 step 7b-i) and, after step 7a-i was cut in two, the marker's picture (step 7a-i, tests only) | One line in `ui/theme.py`: a checked tab button with `sliding` true has no fill of its own, its title and size as before, the fill back when the property is false; the marker half way is its own colour and the parent beside it the parent's; the rule's place among the rules does not matter to Qt, and the marker's colour was partly proven already; three new small steps (7a-iii, 7a-iv, 7b-ii) | 1450 | none (not committed) |
| 125 | 2026-11-30 | Second round in `alfred-v2-next`, one small step each, named by the owner: the marker lies under a sibling and a click passes (§1.9 step 7a-iii, tests only) and, after step 7c was cut in two, the wiring of the slide (step 7c) | **The first of step 7 that is seen: on a tab switch in the open panel the marker slides from the old tab's button to the new one's**; none with motion off, none for the tab already shown, none for a panel that opens; no existing test changed; until step 7c-i the new tab shows its own fill at once, known and wanted; the buttons do not move on a switch (measured with the test font only) | 1455 | none (not committed) |
| 126 | 2026-11-30 | Third round in `alfred-v2-next`, one small step each, named by the owner: a press wins while the tab slides (§1.9 step 7b-ii, tests only) and the checked fill off while the marker travels (step 7c-i, after the lead's decision) | **The slide is whole as designed: while the marker travels the checked tab paints no fill of its own, and has it back at the end**; the property follows the marker's travel by one bound method, so a second switch, a stop on the way and motion off need no line of their own; a checked tab held down shows the pressed fill while it slides too; no existing test changed | 1459 | none (not committed) |
| 127 | 2026-11-30 | Fourth round in `alfred-v2-next`, one small step each, named by the owner: the end of a slide is the stylesheet's own picture (§1.9 step 7d, tests only) and, after step 7e was cut in three and decided, a second switch during a slide starts from where the marker is (step 7e) | The bar after a slide is pixel for pixel the bar of a panel in which nothing ever slid, and half way it is not; **the reference the lead had named shared the fault and the agent's mutants showed it** (problem 177); the marker no longer jumps to a tab it never reached when a second switch comes on its way (problem 178), one statement in `switch_tab()`; no existing test changed | 1462 | none (not committed) |
| 128 | 2026-11-30 | Checked for anything left running, at the owner's word | Nothing of this chat is running or scheduled and nothing was there to close: no background task or monitor, no routine of this chat, both agents ended; asked of this chat alone, by the rule of row 123 | 1462 | none (not committed) |
| 129 | 2026-11-30 | Checked for promises left open, at the owner's word | None was open; one thing was behind and is brought up to date: the sentence on the state of the motion wish in `PREFERENCES.md` section 8 did not yet have steps 7d and 7e; the "Next" lists are information and were not started | 1462 | none (documents only) |
| 130 | 2026-11-30 | The `alfred-v2-next` chat wrapped up | No promise was open and nothing of this chat is running or scheduled (rows 128 and 129, asked again); the suite run once more and the documents read against the code, nothing behind; the state handed over in one entry: what is uncommitted, what is next, what waits for the owner; the origin's `main` is at `a39ee8c`, this checkout's `HEAD` | 1462 | none (documents only) |
| 131 | 2026-11-30 | New checkout set up (`alfred-v2-lab`), and how much of the project is done | A fresh environment and a proven baseline; rows 123 to 130 found committed as `402ef30`, the `alfred-v2-next` chat's own, so no row numbers met (their rows above are left as written, see the entry and Appendix A); the owner asked how much is done: by the checklist 240 of 433 lines, 55%, and 45% left | 1462 | none (documents only) |
| 132 | 2026-11-30 | Two agents started in `alfred-v2-lab`, one small step each, named by the owner: less motion asked in the middle of a slide (§1.9 step 7e-i, tests only) and, after step 7e-ii was cut in two, the window deleted in the middle of a slide (step 7e-ii, tests only) | Two proofs of the tab marker: less motion asked half way puts the marker at the new tab, hidden, with the tab's own fill back; a window deleted half way raises and logs nothing, and the view's slot is not run on the way out. **The step's reason was wrong and the agent said so:** the lambda the test was to catch passed it as written (problem 179), and a listener in the test now catches it. New step 7e-iii (the five ends). No code changed | 1465 | none (not committed) |
| 133 | 2026-11-30 | Second round in `alfred-v2-lab`, one small step each, named by the owner: a window that ends in the middle of a slide (§1.9 step 7e-iii, tests only) and, after step 7a-iv was cut in two, the marker's round corners (step 7a-iv, tests only); and a rule: replies are short | Two more proofs of the tab marker: after each of the five ends of a window the travel is stopped, the marker hidden and no tab `sliding`; the marker's four corners show the parent with its radius and the marker's colour with radius 0. Both mutants were run by the lead against a sketch before the steps went out, and behaved the same afterwards. New step 7a-vi (the radius in the panel). The owner's "keep your replies short" is in `PREFERENCES.md` section 4. No code changed | 1472 | none (not committed) |
| 134 | 2026-11-30 | The suite run once and an hourly test routine set up, at the owner's word | The suite as it stands after row 133: all pass, none fails, none is skipped or expected to fail. A routine of this chat runs the same command at 17 minutes past every hour, inside this folder, quiet when all pass (id `19db0f71346ed3b209f9de2f0353069e`) | 1472 | none (not committed) |
| 135 | 2026-11-30 | Third round in `alfred-v2-lab`, one small step each, named by the owner, one after the other: the marker takes no click even on top (§1.9 step 7a-v, tests only), then the marker's radius in the panel (step 7a-vi, tests only) | The last two proofs of the marker's own guards: raised over a sibling it still lets the click through, by its mouse attribute alone; in the panel its corners are cut as the tab rule's are, and the frontend's added pixel also fails a radius that is too large. Both mutants probed by the lead before the steps went out. The routine's first run fell inside the round and passed, quietly. Open under step 7: 7f alone. No code changed | 1474 | none (not committed) |
| 136 | 2026-11-30 | Fourth round in `alfred-v2-lab`, one small step each, named by the owner: the probe of the bar resized or hidden during a slide (§1.9 step 7f, nothing written) and one word in the veil's tests (step 6b-v) | **The probe found a fault (problem 181):** a tab switched while the panel is still opening, or a panel collapsed during a slide and opened again inside it, sends the marker to a place the tab is not at, up to about 100 px off, for the rest of its 200 ms. At rest nothing moves the bar. The cure is decided and probed by the lead, not built: the marker gives up when its bar is resized (steps 7f-i to 7f-iii). One agent listed the machine's processes once (problem 182). `PAUSED` used in `tests/test_veil.py` | 1474 | none (not committed) |
| 137 | 2026-11-30 | The suite run once more and the hourly routine asked for again, at the owner's word | The suite as it stands after row 136: all pass. The routine of row 134 was already there and hourly; the scheduler's list for this chat showed nothing, so a new one was made and the old one removed by its id: one routine, id `f80f41e09a7f8089bca6a61b4295ad05`, at 17 minutes past every hour | 1474 | none (not committed) |
| 138 | 2026-11-30 | The routine deleted and the `alfred-v2-lab` chat wrapped up, at the owner's word | The hourly routine is removed by its id and nothing of this chat is running or scheduled; no promise was open; the suite run once more and the documents read against the code, nothing behind; the state handed over in one entry: what is uncommitted, what is next (the fault of problem 181 first), what waits for the owner; the origin's `main` is at `402ef30`, this checkout's `HEAD` | 1474 | none (documents only) |
| 139 | 2026-11-30 | Checked for promises left open, at the owner's word, after the wrap-up | None was open and nothing was there to fulfil: every reply of this chat read again for something said and not done; the "Next" lists are information and were not started | 1474 | none (documents only) |
| 140 | 2026-11-30 | New checkout set up (`alfred-v2-base`) | A fresh environment and a proven baseline; rows 131 to 139 found committed as `5393288`, the `alfred-v2-lab` chat's own, so no row numbers met (their rows above are left as written, see the entry and Appendix A); the rules read, none given or changed | 1474 | none (documents only) |
| 141 | 2026-11-30 | Two agents started in `alfred-v2-base`, one small step each, picked by the lead, one after the other: a tab switched while the panel opens, as a test that failed (§1.9 step 7f-i, cut in two first), then the cure (step 7f-ii) | **Problem 181 is cured:** a marker whose bar is resized on its way gives up, and the tab has its own fill at once (`ui/widgets.py`, 7 lines); the test of the first case went in as a strict expected failure and lost its mark with the cure. The lead ran the cure's mutants before the step went out: two that the checklist counted on fail nothing (problem 184), and are step 7f-iii's to pin. The second case has its own step, 7f-iv | 1475 | none (not committed) |
| 142 | 2026-11-30 | Second round in `alfred-v2-base`, one small step each, named by the owner, one after the other: the panel collapsed during a slide and opened again inside it (§1.9 step 7f-iv, tests only), then, after step 7f-iii was cut in five, the marker's own test of a parent resized on its way (step 7f-iii, tests only) | Both cases of problem 181 are held by tests, and the filter by a test of the widget alone, the only one that tells a `Resize` from a `Move` (the two panel tests pass with either). Open: four small proofs of the filter (7f-v to 7f-viii) and one assert proposed by the backend (7f-ix). No code changed | 1477 | none (not committed) |
| 143 | 2026-11-30 | Third round in `alfred-v2-base`, one small step each, named by the owner, one after the other: a parent moved and not resized leaves the travel running (§1.9 step 7f-v, tests only), then a parent resized out of sight stops it as it is shown again (step 7f-vi, tests only) | Two of the filter's spellings that failed nothing now fail a named test each: a stop at a `Move` as well, and the condition made `self.isVisible()` (problem 184's). Found on the way: a hidden widget is told of a move or a resize only when it is shown. Open: the event let through (7f-vii), two looks of the lead's (7f-viii, 7f-ix), one proposal (7f-x). No code changed | 1479 | none (not committed) |
| 144 | 2026-11-30 | Fourth round in `alfred-v2-base`, one small step each, named by the owner, one after the other: the resize that stops a travel still reaches the parent (§1.9 step 7f-vii, tests only), then `Heard` in the test of step 7f-iii (step 7f-x, tests only) | The last spelling of the filter that failed nothing, `return True`, now fails a named test, in both its forms; every part of the cure of problem 181 is held by a test. Found on the way: an event filter put on later is asked first, so a listener cannot show that an event got through. Open in step 7: two looks of the lead's (7f-viii, 7f-ix). No code changed | 1480 | none (not committed) |
| 145 | 2026-11-30 | Fifth round in `alfred-v2-base`, one small step each, named by the owner, side by side: the one way past the teardown test (§3, the harness line, step 2, tests only) and what the pulse test checks for each end (§1.9 step 4c, tests only) | The run "that never loaded Qt" now has no `QtCore` on the `PyQt6` package either, so a teardown that takes it from there errors; and a window shown again after its end does not pulse, for each of the five ends, so `set_pulsing(False)` taken out of `shutdown()` fails all five where it failed one. Three small proposals are on the list (harness steps 2a and 2b, §1.9 step 4d). No code changed | 1480 | none (not committed) |
| 146 | 2026-11-30 | The suite run once, at the owner's word | The suite as it stands after row 145: all pass, none fails, none is skipped or expected to fail | 1480 | none (not committed) |
| 147 | 2026-11-30 | The `alfred-v2-base` chat wrapped up, at the owner's word | No promise was open and nothing of this chat is running or scheduled; the suite run once more and the documents read against the code, nothing behind; the state handed over in one entry: what is uncommitted, what is next (two one-line steps for the agents, two looks of the lead's, then step 8), what waits for the owner | 1480 | none (documents only) |
| 148 | 2026-11-30 | New checkout set up (`alfred-v2-core`) | A fresh environment and a proven baseline; rows 140 to 147 found committed as `e5bd5f8`, the `alfred-v2-base` chat's own, so no row numbers met (their rows above are left as written, see the entry and Appendix A); the rules read, none given or changed | 1480 | none (documents only) |
| 149 | 2026-11-30 | Two agents started in `alfred-v2-core`, one small step each, named by the owner, side by side: the teardown test's body says the name is off the package (§3, the harness line, step 2a, tests only) and the pulse test hides the window before it shows it again (§1.9 step 4d, tests only) | Both steps were one line; the lead's runs before they went out found a `NameError` in the first as it was written and a "done when" in the second that no run gives (problem 186), and the mutant that does tell the `hide()`; no code under `ui/` or `core/` changed | 1480 | none (not committed) |
| 150 | 2026-11-30 | Second round in `alfred-v2-core`, one small step each, named by the owner, side by side, both a read and a probe on a copy: whether a missing and an empty per-user folder need a case at `main()`'s line (§4 L1 step 3b-xiii) and what the Privacy tab says of a broken sample (§4 L1 step 3b-xi) | Two answers and no change to the code or the tests: at start-up the two are no refusals, and no line of today's code is held by the two cases alone, so 3b-xiii is closed with no test; the tab shows a broken sample by its path and does not call it the sample, so the change is cut in two new steps (3b-xv, 3b-xvi) | 1480 | none (documents only, not committed) |
| 151 | 2026-11-30 | Third round in `alfred-v2-core`, one small step each, named by the owner, side by side: a `*.md` name that is a broken link is a file that cannot be read (§4 L1 step 3b-ix) and a broken sample is called the sample folder on the Privacy tab (§4 L1 step 3b-xv) | The lead's probe found the link worse than read: beside a good file a live start went ahead on part of the context; one line in `core/llm.py` cures it, four in `ui/tabs.py` name the sample, 9 new tests; the backend found that the cure's line also lists a link to a pipe (problem 187, low, the cure decided and not built: step 3b-xviii) | 1489 | none (not committed) |
| 152 | 2026-11-30 | Fourth round in `alfred-v2-core`, one small step each, named by the owner, side by side: only a link that leads nowhere is one of the folder's files (§4 L1 step 3b-xviii) and the per-user folder is named under a broken sample (§4 L1 step 3b-xvi) | Problem 187 is cured, one line and one test that asks the listing only; the Privacy tab's red card goes on with the place for the owner's own file, 4 new tests. The backend's note that one word of its line is held by no test led the lead to an older fault: a folder that can be listed and not entered answers "empty", so the sample would stand in for the owner's file (problem 189, open: step 3b-xix) | 1494 | none (not committed) |
| 153 | 2026-11-30 | The suite run once, at the owner's word | The suite as it stands after row 152: all pass, none fails, none is skipped or expected to fail | 1494 | none (not committed) |
| 154 | 2026-11-30 | The `alfred-v2-core` chat wrapped up, at the owner's word | No promise was open and nothing of this chat is running or scheduled; the suite run once more and the documents read against the code, nothing behind; the state handed over in one entry: what is uncommitted, what is next (problem 189's step for the backend, one case for the frontend, then the start-up tests and the lead's looks), what waits for the owner | 1494 | none (documents only) |

## 2026-11-30 — The `alfred-v2-core` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "All right start wrapping up the chat now. Any promises that might have been left unfulfilled, fulfill them right away."

- **Promises: none open, nothing to fulfil.** Every reply of this chat was read again for something said and not done. The setup (row 148) was done in its turn. In each of the four rounds (rows 149 to 152) the reply named a step for each agent and both were given out, checked and recorded in that round. The question of how much is done was answered (55%), and the suite was run at the owner's word (row 153). The "next" at the end of the replies is information and was not started, as the owner's rule has it.
- **Nothing is running, nothing is scheduled.** Looked at this chat only: its two agents, `backend` and `frontend`, have both ended their last step and are idle; no routine was made in this chat and its list is empty; no command is in the background; the scratch copies and snapshots under `.pytest_cache/` are deleted (`tmp` and pytest's own `v` are left), and `.venv/tmp` and `.venv/home` are empty.
- **Checked at the end.** The suite once more: **1494 passed, 0 failed, no expected failure**, 24.9 seconds; 44 test files. The file table of the checklist's §3 against what pytest collects, file by file: 44 files, the same count for each, sum 1494. The walkthrough's file table: the same 44 files. The count sentences (two in the checklist, one in the walkthrough) say 1494. Code: 4,058 lines in `core/`, `ui/` and `main.py`. Checklist: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433** (55%), as at the setup: this chat's work was steps under lines that were open or done already.
- **What this chat did (rows 148 to 153).** Set up the checkout. Four rounds, one small step for each agent in each, every step run by the lead on a copy before it went out. Round 1, tests only: the teardown test says the name is off the package (harness step 2a) and the pulse test hides the window before it shows it again (§1.9 step 4d). Round 2, two answers and no code: a missing or empty per-user folder needs no case at `main()`'s line (L1 3b-xiii, closed), and the Privacy tab did not call a broken sample the sample (3b-xi). Round 3: **a `*.md` link that cannot be opened is a file that cannot be read**, where before a live start would have gone ahead on part of the context beside it (3b-ix), and the tab says "The sample folder" (3b-xv). Round 4: only a link that leads nowhere is kept, so a link to a pipe is never opened (3b-xviii, problem 187 cured), and the per-user folder is named under a broken sample (3b-xvi). The suite went from 1480 to 1494; lessons 342 to 345; problems 186 to 189.
- **Open, and the first thing for the next chat (problem 189).** A context folder that can be listed and not entered, with the owner's file in it, answers "empty", so the sample would stand in for the owner's own file. Older than this chat, found in round 4. Step 3b-xix holds the why, the candidate line and the test; the lead's sketch is still to be run before it goes out.
- **Not committed, and the commit is the owner's.** On top of `e5bd5f8`: 10 files modified, none new. Code: `core/llm.py`, `ui/tabs.py`. Tests: `tests/test_context_problem.py` (24 to 31), `tests/test_privacy_context_line.py` (34 to 41), `tests/test_harness_holds_widgets.py`, `tests/test_motion.py`. Documents: the three living files and `PREFERENCES.md` (one clause in section 4, the one-liner rule said again; no rule changed).
- **The origin has not moved.** `git ls-remote origin main` gives `e5bd5f8`, this checkout's `HEAD`; nothing was fetched or pushed; no stash.
- **For the next chat.** A new checkout has this work only if the owner committed and pushed it. `.venv/`, `.pytest_cache/` and the two agents do not travel. Rows 57 to 62 are still not in `main`. The habits that held here: the lead runs a step's sketch and mutants on a copy before the step goes out and writes the result on the step (it put four steps right before they left: problem 186, the `NameError`, the link beside a good file, the tab's test file); a finding that was only read is run before it is built on; a test that could hang asks the listing only and says so; an agent's footnote on a word no test holds is followed to the case behind it.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §4 L1 step 3b-xix: a folder that can be listed and not entered is unreadable, not empty (problem 189; the lead's sketch first) | backend |
| 2 | §4 L1 step 3b-xx: nothing is added for a folder that is not the sample (one case by hand; the lead's mutant first) | frontend |
| 3 | §4 L1 step 3b-xvii: a broken link in the per-user folder at start-up (tests only) | backend |
| 4 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; written only if one is found | the lead |
| 5 | The lead's decision on 6e-vi, then its test; §1.9 step 8 (opening and closing under the veil), to be cut first | the lead, then frontend |
| 6 | Older: 5g-iii, 4a, the harness line step 4, L1 3b-vi, the Ctrl+C line 3 and 4, the pile-up line 3 and 4, the font steps 3 to 7 | as each says |

### What waits for the owner

- The commit and push of rows 148 to 154 (10 files).
- A look on a real display: the veil, the marker, a tab switched while the panel opens, Reduce motion in the middle of a switch.
- The choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1494 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal and one paragraph in the checklist.
- Not committed: 10 files modified on `e5bd5f8`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 155.

## 2026-11-30 — The suite run once in `alfred-v2-core` (no code changed)

The owner: "Okay run the test one time and let me know the results." Read as: run the suite once and say the result in one line; no routine was asked for and none was made.

- **The suite, once, now:** **1494 passed, 0 failed, none skipped, no expected failure**, 23.4 seconds, 44 test files, with the scratch home and `TMPDIR` inside the folder. The figure of row 152.
- **Status:** checklist **240 done, 193 open, of 433**. Changed in this row: the journal and one paragraph in the checklist. Not committed: 10 files modified on `e5bd5f8`, none new. Nothing is running, nothing is scheduled, both agents are idle. What is next is as in row 152. The next row is 154.

## 2026-11-30 — Fourth round in `alfred-v2-core`: only a link that leads nowhere, and the per-user folder named under a broken sample (checklist §4 L1 steps 3b-xviii and 3b-xvi)

The owner: "Okay then L1, step 3: B18 to backend and 3B16 to frontend." Read as L1 steps 3b-xviii and 3b-xvi, the first two of row 151's "What is next". The same two agents, by message, side by side: different files (`core/llm.py` with `tests/test_context_problem.py`; `ui/tabs.py` with `tests/test_privacy_context_line.py`). Before it, the owner asked how much of the project is done: 240 of 433 lines, 55%, said in one line; nothing changed for it.

- **Size.** Each is one small thing; nothing to cut. Step 3b-xviii's sketch was run in row 151 and stood on the step.
- **The lead's sketch of 3b-xvi, before it went out (on a copy).** Inside the sample's condition of step 3b-xv, when the window gave a `real_folder`: "Put your own .md file in:", the folder and the next-start line after the sample's path. Two tests of today pinned "nothing after the path" and were to be turned round; one new test by hand with no `real_folder`, and a 120-character per-user path under a broken sample among the long paths. 7 failed on today's code; with the rule the file gave 41 passed and the suite passed; added with no `real_folder`, with the variable, the last line left out, or the rule out, each failed a named test.
- **L1 step 3b-xviii (backend), done; problem 187 cured (problem 188 in Appendix B).** `_context_files()`: `p.is_file() or (p.is_symlink() and not p.exists())`; the docstring says "A link that leads nowhere is one of them ...; one that leads to a folder or a pipe is not, as a sub-folder or a pipe is not". `tests/test_context_problem.py` 30 to 31: `test_a_link_to_a_pipe_is_no_file_as_a_pipe_named_like_one_is_not`, a pipe named `notes.md` and a link `services.md` to a pipe beside `pricing.md`; **the listing alone is asked**, since a kept link would be opened and wait for ever, and the comment says so. No run hung. On its copy: 1 failed before the line; put back to `not p.is_dir()`, 1 failed; the second half out, the four link cases failed. `exists()` on Python 3.15 answers False and does not raise for a link to itself and for a link into a locked folder: both are kept, found unreadable and named by the loader.
- **The backend's note, and what the lead found behind it (problem 189, open).** "`p.is_file() or not p.exists()` also passes; `is_symlink()` is held by no test." Asked what a name could be that the folder lists, that is no link and that does not exist: a name that cannot be looked at. Run on a copy: **a folder that can be listed and not entered** (mode `r--r--r--`) with the owner's `pricing.md` in it gives an empty listing, `context_problem()` answers **"empty"** and the loader gives nothing. By the rule of step 3b-iii the sample then stands in for the owner's own file, and nothing says so; with no listing right at all the answer is "unreadable", as it should be. It is older than this chat (the listing has asked `is_file()` since step 3b-i). Not cured in this row: step 3b-xix, the lead's sketch still to be run.
- **L1 step 3b-xvi (frontend), done.** `show_context()`: the three lines are made once, as `own_file`, when there is a `real_folder`; the problem branch adds them after the path inside the sample's condition, and the amber branch uses the same `own_file` (its text is unchanged, the older tests hold it). `tests/test_privacy_context_line.py` 37 to 41: the two older tests turned round, `test_a_broken_sample_ends_at_its_path_where_there_is_no_per_user_folder_to_name`, and one more state among the long paths (3 cases). On its copy: 7 failed before; the four mutants fail 1, 1, 4 and 7. On the short screen the card is whole, eight lines of text, and the tab ends at the screen and scrolls to its end. The window gives a `real_folder` only for the sample with no variable (`ui/notch.py` lines 129 to 136, read).
- **The frontend's proposal, on the list, not started.** No test says that nothing is added for a folder that is not the sample when `show_context()` is called by hand with a `real_folder`; a mutant that adds it there passes. The condition is a line that exists, so the case is owed: step 3b-xx, one case by hand.
- **Checked by the lead after both had ended.** Both diffs read; no new line over 110 columns; the suite on the real tree: **1494 passed, 0 failed, no expected failure**, 22.2 seconds (31 and 41 in the two files). On a copy with both rules put back, the two files alone: 8 failed, the pipe test and the seven of the card, 64 passed.
- **Documents.** Checklist: 3b-xviii and 3b-xvi ticked with what was done, 3b-xix and 3b-xx new, the §3 table (31 and 41, total 1494), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433**, unchanged. Walkthrough: the count sentence, the two rows of the file table, lesson 345. `PREFERENCES.md`: not edited. This journal: row 152, this entry, problems 188 and 189 in Appendix B, one row in Appendix C. Code: 4,058 lines in `core/`, `ui/` and `main.py`.
- **Rules kept.** The same two agents, one step each, mutants on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's checks of the round ran after both had ended (the lead's probe of the listing ran on its own copy while the frontend was still at work, and touched nothing of the tree); scratch copies and the snapshot are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §4 L1 step 3b-xix: a folder that can be listed and not entered is unreadable, not empty (problem 189; the lead runs the sketch first) | backend |
| 2 | §4 L1 step 3b-xx: nothing is added for a folder that is not the sample (one case by hand) | frontend |
| 3 | §4 L1 step 3b-xvii: a broken link in the per-user folder at start-up (tests only) | backend |
| 4 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; the lead's decision on 6e-vi; step 8, to be cut first | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1494 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (55%).
- Changed in this row: `core/llm.py`, `ui/tabs.py`, `tests/test_context_problem.py`, `tests/test_privacy_context_line.py`, the three living files.
- Not committed: 10 files modified on `e5bd5f8`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 153.

## 2026-11-30 — Third round in `alfred-v2-core`: a broken link is a file that cannot be read, and a broken sample is called the sample (checklist §4 L1 steps 3b-ix and 3b-xv)

The owner: "Okay L1, step 3: B9 to backend and 3B15 to frontend." Read as L1 steps 3b-ix and 3b-xv, the two of row 150's "What is next". The same two agents, by message, side by side: different files (`core/llm.py` with `tests/test_context_problem.py`; `ui/tabs.py` with `tests/test_privacy_context_line.py`).

- **The lead's probe of 3b-ix, before anything went out (on a copy).** The step was "read and not run": a `*.md` name that is a broken link counts as no file. Run, it is so, and worse: such a link **beside a file that is read** gives no problem and the loader gives the one file, so a live start would go ahead on part of the context, which step 3b-iv forbids; alone it answers "empty" and the sample would be used. A link to itself the same. A sub-folder named `*.md` is no file, as decided; a link to a file is read as that file.
- **The decision and the cut (the lead's).** A `*.md` name that is a link and does not lead to a folder is one of the folder's files, so one that cannot be opened is "unreadable" and the loader raises with its name. Step 3b-ix is the two functions of `core/llm.py` and their own tests; what follows at start-up is step 3b-xvii, tests only, later. Sketch on a copy: one line in `_context_files()`, six tests, four failing today; the suite passed with the cure and three mutants each failed a named test.
- **The lead's sketch of 3b-xv (on a copy).** The reason taken from the table and its "This folder" made "The sample folder" when the folder is the sample and no variable named it; the older test's fallback case turned round and three cases through a real window with a broken sample: 4 failed on today's code, the file 37 passed with the rule, and the rule made too wide either way failed a named test.
- **L1 step 3b-ix (backend), done.** `_context_files()`: `p.is_file() or (p.is_symlink() and not p.is_dir())`, and three lines in its docstring. `tests/test_context_problem.py` 24 to 30: `test_a_link_that_cannot_be_opened_is_a_file_that_cannot_be_read_and_the_loader_names_it` (a link to nothing and to itself, alone and beside `pricing.md`), `test_a_link_to_a_file_is_read_as_that_file_under_the_name_of_the_link`, `test_a_link_to_a_folder_is_no_file_as_a_sub_folder_named_like_one_is_not`; a helper `link()` skips where a link cannot be made. A new test and not rows in the old table, because the table cannot say the file's name. On its copy: 4 failed before the cure; every link kept fails 1, every `*.md` name kept fails 3, only links that lead somewhere fails 5, the cure out fails 4. Every link's target is inside the test's own temp folder.
- **What the backend found in its own line (problem 187, low, not cured in this row).** With `not p.is_dir()` a `*.md` link to a pipe or a device is listed too and would be opened; a pipe with no writer waits for ever. `p.is_symlink() and not p.exists()` keeps only the links that lead nowhere and passes the same tests; nothing tells the two forms apart. The lead ran it on a copy: a test of the listing with a link to a pipe fails on today's line and passes with `not p.exists()`, and the suite passes with it (1486 passed, 4 skipped, with that test). It is step 3b-xviii, written to be done cold, the first of what is next.
- **L1 step 3b-xv (frontend), done.** `show_context()` in `ui/tabs.py`: the reason from `CONTEXT_PROBLEMS`, and `if is_sample and not from_variable` its "This folder" becomes "The sample folder" (four lines in place of one, one sentence in the docstring; the table unchanged). `tests/test_privacy_context_line.py` 34 to 37: the older test's `[the fallback]` case expects the sample's reason, the new `test_a_broken_sample_that_no_variable_named_is_called_the_sample_folder` has the three problems through a real window, and the three sentences are written out in `SAMPLE_REASONS`. On its copy: 4 failed before; the rule for the variable too fails 1, for any folder with no variable 3, always 7, taken out 4. On the short screen with the scroll bar the line is 492 px wide and the longest sentence needs 383. No other test and no code quotes "This folder" for the sample. One slip, said by the agent: a mutant run was put in the background by the tool; it stopped it and ran it again in the foreground.
- **Checked by the lead after both had ended.** Both diffs read; no new line over 110 columns; the suite on the real tree: **1489 passed, 0 failed, no expected failure**, 24.4 seconds (30 and 37 in the two files). On a copy with both rules out at once: 8 failed, the four link cases and the four of the sample, 1477 passed, 4 skipped.
- **Documents.** Checklist: 3b-ix and 3b-xv ticked with what was done, 3b-xvii and 3b-xviii new, the §3 table (`tests/test_context_problem.py` 30, `tests/test_privacy_context_line.py` 37, total 1489), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433**, unchanged. Walkthrough: the count sentence, the two rows of the file table, lesson 344. `PREFERENCES.md`: not edited. This journal: row 151, this entry, problem 187 in Appendix B, one row in Appendix C. Code: 4,052 lines in `core/`, `ui/` and `main.py` (4,044 before).
- **Rules kept.** The same two agents, one step each, mutants on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's checks ran after both had ended; scratch copies and the snapshot are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §4 L1 step 3b-xviii: only a link that leads nowhere is kept, so a link to a pipe is never opened (one line, one test; problem 187) | backend |
| 2 | §4 L1 step 3b-xvi: the per-user folder named under a broken sample | frontend |
| 3 | §4 L1 step 3b-xvii: a broken link in the per-user folder at start-up (tests only; after 3b-xviii) | backend |
| 4 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; the lead's decision on 6e-vi; step 8, to be cut first | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1489 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `core/llm.py`, `ui/tabs.py`, `tests/test_context_problem.py`, `tests/test_privacy_context_line.py`, the three living files.
- Not committed: 10 files modified on `e5bd5f8`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 152.

## 2026-11-30 — Second round in `alfred-v2-core`: two answers, no code (checklist §4 L1 steps 3b-xiii and 3b-xi)

The owner: "Okay L1, step 3: B13 to backend and B11 to frontend." Read as L1 step 3b-xiii and step 3b-xi, the two of row 149's "What is next". The same two agents, by message, side by side: each on its own copy, and neither changes the real tree. No file under `ui/`, `core/` or `tests/` changed in this row.

- **Size.** Step 3b-xiii held two things, the answer and then perhaps two test cases: cut by the lead before it went out, the cases are step 3b-xiv, to be written only if the answer asks for them. Step 3b-xi is a read.
- **The lead's probe and read, before anything went out (on a copy, written on the steps).** `main()` with a key and no variable: a per-user folder missing or empty at start-up is no refusal, `main()` returns 0 with no line and the window gets the sample. The two lines are printed only when the folder changes inside `main()` after `load_settings()` chose it: the file gone, "has no .md file"; the folder gone before `ensure_context_dir()`, the same line, since that call makes the folder again, empty; the folder gone after it, "was not found". For the tab: its tests are in `tests/test_privacy_context_line.py`, not in the file the step named; `show_context()` with a problem gives the reason and the path whatever `is_sample` is.
- **L1 step 3b-xiii (backend), the answer: closed with no test.** The agent ran the lead's probe again, six throwaway cases on its copy: the same on every point. Then 25 mutants of lines that are there today in `main.py` and `core/session.py` (the hint's condition five ways, `exc.strerror`, the `filename is None` branch, `ensure_context_dir()` out or moved, the return code, the stream, the per-user subject six ways, each word of `_NO_CONTEXT`, the words swapped, only the unreadable refused): **each is failed by today's suite**, by 1 to 20 tests. `main()` has no code that tells the per-user folder's missing or empty from its unreadable, so the unreadable case at the line holds the line for all three, and `tests/test_context_location.py` holds the two reasons through `build_session()`. Two mutants that pass today's suite and fail the cases are code that is not there: a hint added for the per-user folder, and settings loaded a second time on a refusal. **The lead's decision:** a test is owed to a line that exists; those two are not counted, 3b-xiii is closed and 3b-xiv with it, not written. Three of the agent's counts run again by the lead on a copy: the per-user subject made plain, 7 failed; the hint never, 6 failed; the added hint, 1476 passed and 4 skipped.
- **L1 step 3b-xi (frontend), the answer: no.** A real window from `load_settings()` with the sample pointed at a temp folder, the three problems, with and without the variable, six cases: `context_is_sample` is True in each, the card says "ALFRED has no context to advise from." in red, then "This folder was not found / had no .md file / , or a file in it, could not be read when ALFRED was opened:" and the folder's path, and "Set by ALFRED_CONTEXT_DIR." with the variable. Nothing on the card is untrue. Missing, without the variable: that the folder is ALFRED's own sample, and the remedy, that a file put in the per-user folder is read at the next start. The agent tried its proposal on the copy: one test fails, `test_a_sample_that_gives_the_model_nothing_is_said_in_red_and_not_as_the_sample[the fallback]`, and the lines stay whole.
- **The lead's decision on the tab, written as two steps, not started.** As the printed line since step 3b-x: a broken sample that no variable named is called the sample. Step 3b-xv: "This folder" becomes "The sample folder" in the three reasons, for that case only. Step 3b-xvi: after the path, the per-user folder as the place for the owner's own file and the line about the next start, when the window gave one. With the variable the card stays as it is, the variable is what to check.
- **Outside the steps, noted.** `ui/tabs.py` has five lines over 110 columns (99, 257, 292, 363, 381; the frontend's note, counted again by the lead: 22 such lines in the code and the tests). They are the lint baseline's and wait for the lint steps of §4.
- **Documents.** Checklist: 3b-xi and 3b-xiii ticked with their answers, 3b-xiv closed with no test, 3b-xv and 3b-xvi new, one paragraph in the head; **240 done, 193 open, of 433**, unchanged. Walkthrough: lesson 343. `PREFERENCES.md`: not edited. This journal: row 150 and this entry; no new problem, no row in Appendix C (no test was added or changed).
- **Rules kept.** The same two agents, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's checks ran after both had ended; scratch copies and the snapshot are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §4 L1 step 3b-ix: a `*.md` name that is a broken link counts as no file (a read and a probe first) | backend |
| 2 | §4 L1 step 3b-xv: a broken sample is called "The sample folder" on the Privacy tab | frontend |
| 3 | §4 L1 step 3b-xvi: the per-user folder named under a broken sample (after 3b-xv, same lines) | frontend |
| 4 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; the lead's decision on 6e-vi; step 8, to be cut first | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files (run after the documents were written). Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the three living files. No code, no test.
- Not committed: 6 files modified on `e5bd5f8`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 151.

## 2026-11-30 — First round in `alfred-v2-core`: the teardown test says the name is off the package, and the pulse test hides the window before it shows it again (checklist §3 harness line step 2a and §1.9 step 4d)

The owner: "Okay give harness step 2A to backend and step 4D to frontend. Also keep your responses to only one-liners." Read as the harness line's step 2a (§3) and §1.9 step 4d, the two of row 148's "What is next". Two agents were started for this chat, `backend` and `frontend`, side by side: the steps are in different files (`tests/test_harness_holds_widgets.py`, `tests/test_motion.py`). Tests only; no file under `ui/` or `core/` changed.

- **The rule said again.** Replies are one-liners: it is section 4 of `PREFERENCES.md` already, and the setup's reply was one short sentence; a clause with today's date is added to that line, nothing else changed.
- **Size.** Each step is one line in one place; nothing to cut.
- **The lead's sketches, before anything went out (on a copy).** Harness: the line as the step has it, `hasattr(PyQt6, "QtCore")`, is a `NameError` in the test's body, since the module has no name `PyQt6` (the fixture imports it for itself); asked of `sys.modules["PyQt6"]` it passed alone, in the file (15) and in the suite on a copy, and with the `delattr` line out of the fixture it failed. Pulse: **the step's "done when" is not what a run gives** (problem 186). With `set_pulsing(False)` out of `shutdown()` the `shutdown()` end fails on the test's earlier line (the dot at 0.5), with the `hide()` and without it, so that mutant never reaches the new line for it. The mutant that tells the `hide()`: the pulse stopped and the dot put at 1.0 in `shutdown()`, the pulse left wanted. Without the `hide()` 4 ends fail and the `shutdown()` end passes, its `show()` showing nothing; with it all five fail on the last line. Both results were written on the steps before they went out, and the old "done when" is left as written.
- **Harness line step 2a (backend), done.** `test_it_has_nothing_to_delete_and_its_teardown_does_not_fail`: a second assert, `assert not hasattr(sys.modules["PyQt6"], "QtCore")`, under the first; the comment above and the fixture are as they were. On the real tree: 1 passed alone (`-k NeverLoadedQt`), 15 in the file, 1480 in the suite. On its copy, the `delattr` line replaced (asserted to occur once): 1 failed alone and 14 passed, 1 failed in the file, at the new line.
- **§1.9 step 4d (frontend), done.** `test_a_window_that_ends_in_the_middle_of_a_pulse_leaves_the_dot_at_full_opacity`: `wired_notch.hide()` before `wired_notch.show()`, with a comment on the line ("shutdown() alone leaves the window on the screen, where show() would show nothing"); the two comment lines above stay true and are unchanged. The agent checked the comment's claim on its copy: only the `shutdown()` end leaves the window in sight. On the real tree: the five pass, 64 in the file, 1480 in the suite. On its copy with the lead's mutant: with the line 5 failed, all on the last assert (the pulse Running); without it 4 failed and the `shutdown()` end passed.
- **Checked by the lead after both had ended.** Both diffs read (one line each); no line over 110 columns; the suite on the real tree: **1480 passed, 0 failed, no expected failure**, 23.0 seconds, the count unchanged (15 and 64 in the two files); `-k NeverLoadedQt` alone passes. On a copy with both mutants at once: 7 failed in the two files, the five ends on the last line, the older `test_after_shutdown_a_window_that_is_shown_again_does_not_pulse`, and the teardown test at its new line; 72 passed.
- **Proposals.** None from either agent.
- **Documents.** Checklist: the two steps ticked with what was done (the lead's sketches were written on them before), a sentence each on the two files in the §3 table (counts unchanged, total 1480), one paragraph in the head; **240 done, 193 open, of 433**, unchanged, since both are steps under lines. Walkthrough: lesson 342. `PREFERENCES.md`: one clause in section 4 (the rule said again). This journal: row 149, this entry, problem 186 in Appendix B, one row in Appendix C.
- **Rules kept.** Two agents, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's checks ran after both had ended; scratch copies and the snapshot are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §4 L1 step 3b-xiii: `main()`'s line for a missing and an empty per-user folder (read first, then the answer or two cases) | backend |
| 2 | §4 L1 step 3b-xi: what the Privacy tab says when the sample itself is broken (a read) | frontend |
| 3 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; written only if one is found | the lead |
| 4 | The lead's decision on 6e-vi; §1.9 step 8, to be cut before any of it goes out | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_harness_holds_widgets.py`, `tests/test_motion.py` (one line each), the three living files, `PREFERENCES.md` (one clause).
- Not committed: 6 files modified on `e5bd5f8`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 150.

## 2026-11-30 — New checkout set up (`alfred-v2-core`); the `alfred-v2-base` rounds are in `main` (no code changed)

A setup session in a fresh checkout, `alfred-v2-core` (origin `ashu-s1ngh/alfred_v2`), `main` at `e5bd5f8`, clean working tree. No code file was edited. The owner sent one message: "Okay let's start with going through the preferences.md file and we are going to treat whatever is written in there as kind of a habit and follow it in this chat. What I want you to do is set up the whole environment based on all those things."

- **The rules were read.** `PREFERENCES.md` (96 lines, eight sections) was read whole and applies here as written, as the habit of this chat. No rule was given or changed, so the file was not edited.
- **What the new commit contains.** `e5bd5f8` (`git show --stat`: 8 files, 477 lines added, 20 removed) is timeline rows 140 to 147: `ui/widgets.py`, `tests/test_tab_marker.py`, `tests/test_motion.py`, `tests/test_harness_holds_widgets.py`, the three living files, `PREFERENCES.md`. They are the eight files the wrap-up entry below names. `git ls-remote origin main` gives `e5bd5f8`; there is no other branch and no stash; 26 commits in all.
- **Rows above are left as written.** Rows 140 to 147 keep "not committed", which was true when they were written. The commit is recorded in row 148, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-base`. No agent exists in this chat, and no routine.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 148; 57 to 62 stay free.
- **Read against the code.** 44 test files; 4,044 lines in `core/`, `ui/` and `main.py`, the figures of row 147. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root, made from `/opt/homebrew/bin/python3` called by its path, nothing listed to find it (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. For every pip call, the one that reads the versions too, `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1480 passed, 0 failed, no expected failure**, offline, 33.9 seconds (the first run in a new `.venv`, which writes its bytecode; the earlier chats' later runs took about 23). It matches row 147.
- **Rules kept.** Nothing outside this folder was read, listed or written by the lead, and no other chat was looked at. No agent was started, nothing was looked up online (the install fetched the packages, and the origin was asked which commit it is at), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433** (55%), the figures of row 147, now the committed ones.
- **The walkthrough.** Its run command and counts (1480, no expected failure, 44 files) agree with the tree; nothing was added, no new lesson.
- **How the reply is read.** One short sentence, as section 4 has it and as the last setups did: the result, and the next step by its number.

### What is next

The order of the `alfred-v2-base` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §3, the harness line, step 2a: the test's body says the name is off the package (one assert) | backend |
| 2 | §1.9 step 4d: a `hide()` before the `show()` in the pulse test (one line) | frontend |
| 3 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; written only if one is found | the lead |
| 4 | The lead's decision on 6e-vi; §1.9 step 8 (to be cut before any of it goes out) | the lead, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (55%).
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat. The next row is 149.

## 2026-11-30 — The `alfred-v2-base` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "Okay start wrapping up the chat now. Also if there are any promises left unfulfilled, then just fulfill them real quick."

- **Promises: none open, nothing to fulfil.** Every reply of this chat was read again for something said and not done. The setup (row 140) was done in its turn. In each of the five rounds (rows 141 to 145) the reply named a step for each agent and both were given out, checked and recorded in that round. The suite was run at the owner's word (row 146). The "Next" lines at the end of the replies are information and were not started, as the owner's rule has it.
- **Nothing is running, nothing is scheduled.** Looked at this chat only: its two agents, `backend` and `frontend`, have both ended their last step and are idle; no routine was made in this chat; no command is in the background; the scratch copies and snapshots under `.pytest_cache/` are deleted (`tmp` and pytest's own `v` are left), and `.venv/tmp` and `.venv/home` are empty.
- **Checked at the end.** The suite once more: **1480 passed, 0 failed, no expected failure**, 23.2 seconds; 44 test files. The file table of the checklist's §3 against what pytest collects, file by file: 44 files, the same count for each, sum 1480. The walkthrough's file table: the same 44 files. The count sentences (two in the checklist, one in the walkthrough) say 1480. Code: 4,044 lines in `core/`, `ui/` and `main.py`. Checklist: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433** (55%), as at the setup: this chat's work was steps under lines that were open or done already.
- **What this chat did (rows 140 to 146).** Set up the checkout. Five rounds, one small step for each agent in each, the steps cut by the lead first where they held two things. **Problem 181 is cured** (row 141): a marker whose bar is resized on its way gives up, 7 lines in `ui/widgets.py`, the one change to the application. Around it nine steps of tests (7f-i, 7f-iv, 7f-iii, 7f-v, 7f-vi, 7f-vii, 7f-x; rows 141 to 144), so that every part of the cure fails a named test when it is taken out; then the harness's run that never loaded Qt made whole and the pulse test made to say what it checks for each end (row 145). The suite went from 1474 to 1480; lessons 337 to 341; problems 183 to 185.
- **Not committed, and the commit is the owner's.** On top of `5393288`: 8 files modified, none new. Code: `ui/widgets.py`. Tests: `tests/test_tab_marker.py` (28 to 34), `tests/test_motion.py`, `tests/test_harness_holds_widgets.py`. Documents: the three living files and `PREFERENCES.md` (sentences added to the motion status in section 8; no rule changed).
- **The origin has not moved.** `git ls-remote origin main` gives `5393288`, this checkout's `HEAD`; nothing was fetched or pushed; no stash.
- **For the next chat.** A new checkout has this work only if the owner committed and pushed it. `.venv/`, `.pytest_cache/` and the two agents do not travel. Rows 57 to 62 are still not in `main`. The habits that held here: the lead runs a step's sketch and mutants on a copy before the step goes out and writes the result on the step; an agent's message goes out only after the check of the step before has ended (problem 185); a mutant is made by a block asserted to occur once, and `TabMarker`'s `installEventFilter` and `hide()` lines are the same as `Veil`'s, so the anchor takes the line above them.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §3, the harness line, step 2a: the test's body says the name is off the package (one assert) | backend |
| 2 | §1.9 step 4d: a `hide()` before the `show()` in the pulse test (one line) | frontend |
| 3 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each; written only if one is found | the lead |
| 4 | The lead's decision on 6e-vi, then its test | the lead, then either |
| 5 | §1.9 step 8 (opening and closing under the veil), to be cut before any of it goes out | the lead, then frontend |
| 6 | Older: 5g-iii, 4a, the harness line step 4, L1 3b-xi and 3b-xiii, the Ctrl+C line 3 and 4, the pile-up line 3 and 4, the font steps 3 to 7 | as each says |

### What waits for the owner

- The commit and push of rows 140 to 147 (8 files).
- A look on a real display: the veil, the marker, a tab switched while the panel opens, Reduce motion in the middle of a switch.
- The choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal and one paragraph in the checklist.
- Not committed: 8 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 148.

## 2026-11-30 — The suite run once (no code changed)

The owner: "Okay let's run the tests for now and keep your response to only one line." Read as: run the suite once and say the result in one line; no routine was asked for and none was made.

- **The suite, once, now:** **1480 passed, 0 failed, none skipped, no expected failure**, 24.9 seconds, 44 test files, with the scratch home and `TMPDIR` inside the folder. The figure of row 145.
- **Status:** checklist **240 done, 193 open, of 433**. Changed in this row: the journal and one paragraph in the checklist. Not committed: 8 files modified on `5393288`, none new. Nothing is running, nothing is scheduled, both agents are idle. What is next is as in row 145. The next row is 147.

## 2026-11-30 — Fifth round in `alfred-v2-base`: the one way past the teardown test, and the pulse test says what it checks for each end (checklist §3 harness line step 2 and §1.9 step 4c)

The owner: "Okay let's give Harnessland step 2 to backend and step 4C to frontend." Read as the harness line's step 2 (§3) and §1.9 step 4c, the two of row 144's "What is next". The same two agents, by message, side by side this time: the steps are in different files (`tests/test_harness_holds_widgets.py`, `tests/test_motion.py`). Tests only; no file under `ui/` or `core/` changed, and `tests/conftest.py` was not edited.

- **Size.** Each step is a few lines in one place; nothing to cut. Step 4c left a choice open (a comment, or a second assertion), which the lead made before it went out.
- **The lead's sketches, before anything went out (on a copy).** Harness: with `held_widgets`' teardown made `from PyQt6 import QtCore as core` and the call made without asking, `-k NeverLoadedQt` passed (the gap); with `patch.delattr(PyQt6, "QtCore")` in `qt_core_not_loaded` the good teardown passed alone, in its file and in the suite, and the broken one gave 1 error. Pulse: **the decision**, a second assertion and not the comment alone, and not "the pulse is stopped", which the loop over every animation gives for all five ends; what `set_pulsing(False)` in `shutdown()` alone gives is that the pulse is not wanted any more, so the window is shown again and must not pulse. With `wired_notch.show()` and the assert added, the five cases and the suite passed; with the `set_pulsing(False)` line out, all five ends failed (one before).
- **Harness line step 2 (backend), done.** `qt_core_not_loaded`: `patch.delattr(PyQt6, "QtCore")` after the `setitem`, one comment ("Nor is it a name of its package, in such a run: `from PyQt6 import QtCore` would take it from there"), and the docstring names the package too. On its copy: with the line in, the broken teardown gives 1 error alone and in the file, with the line out it passes (the gap, shown once), the older broken form still errors; the good teardown passes alone, in the file (15) and in the suite. The two things the lead asked for: **the attribute is back afterwards** (throwaway tests right after the class and in a last file of the suite found `PyQt6.QtCore is sys.modules["PyQt6.QtCore"]`, also after the erroring teardown), and **nothing reads it while it is off** (a recording `__getattr__` on the package, on the copy, heard nothing with the test alone, last in its file, in the file and in the suite; under the broken teardown it heard `held_widgets`; pytest-qt keeps its own references). Each of the file's 15 tests passes when selected alone.
- **§1.9 step 4c (frontend), done.** `test_a_window_that_ends_in_the_middle_of_a_pulse_leaves_the_dot_at_full_opacity`, name unchanged: after its old last line a two-line comment (the pill's own hide gives the full dot for the ends that close the window; that it stays so in a window shown again is `shutdown()`'s alone), then `wired_notch.show()` and the pill in sight, the pulse Stopped, the dot at 1.0. On its copy: `set_pulsing(False)` out, all five ends fail, four on the new line and the `shutdown()` end on the old one; the stop loop made to stop nothing, the five pass (not this test's to catch; 15 others fail). `tests/test_motion.py` right before `tests/test_nonblocking_stop.py`: 77 passed; after the `show()` no timer is active and no animation runs under the window. **What it found that the lead's sketch had not:** for the `shutdown()` end `show()` does nothing, the window never left, so the new line repeats the old one there; and a test that was there already, `test_after_shutdown_a_window_that_is_shown_again_does_not_pulse`, holds exactly this for that end with `hide()` then `show()` (it is the sixth that fails with the mutant). Its proposal, a `hide()` before the `show()`, is step 4d.
- **Checked by the lead after both.** Both diffs read (3 lines and a docstring; 4 lines); no line over 110 columns; the suite on the real tree: **1480 passed, 0 failed, no expected failure**, 21.6 seconds, the count unchanged; `-k NeverLoadedQt` alone passes. On a copy with the broken teardown: the file gives 15 passed, 1 error. On a copy with `set_pulsing(False)` out of `shutdown()`: 6 failed, the five ends and the older test, 1470 passed, 4 skipped.
- **Proposals, on the list, not started.** Harness step 2a (backend's): the test's body could also assert that the name is off the package. Harness step 2b (backend's): the `# noqa: F401` on `import PyQt6.QtGui` in the fixture is stale now that the name `PyQt6` is used; it belongs with the lint steps. §1.9 step 4d (frontend's): a `hide()` before the `show()`.
- **Documents.** Checklist: the two steps ticked with what was done, three proposal steps new, a sentence each on the two files in the §3 table (counts unchanged: 15 and 64, total 1480), one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: the file table, lesson 341. `PREFERENCES.md`: not edited; no rule given or changed, and nothing built in the motion work changed. This journal: row 145, this entry, one row in Appendix C. No new problem.
- **Rules kept.** Two agents, the same two, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's checks ran after both had ended; scratch copies and the snapshot are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §3, the harness line, step 2a: the test's body says the name is off the package (one assert) | backend |
| 2 | §1.9 step 4d: a `hide()` before the `show()` in the pulse test (one line) | frontend |
| 3 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each | the lead |
| 4 | The lead's decision on 6e-vi; §1.9 step 8, to be cut before any of it goes out | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_harness_holds_widgets.py`, `tests/test_motion.py`, the three living files.
- Not committed: 8 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 146.

## 2026-11-30 — Fourth round in `alfred-v2-base`: the resize that stops a travel still reaches the parent, and the four neighbours show their event the same way (checklist §1.9 steps 7f-vii and 7f-x)

The owner: "Okay 7F7 to backend and 7FX to frontend." Steps 7f-vii and 7f-x, the two of row 143's "What is next". The same two agents, by message, one after the other, since both change the first part of `tests/test_tab_marker.py`; the frontend's message went out after the lead's check of the backend's step had ended. Tests only; no file under `ui/` or `core/` changed.

- **Size.** Step 7f-vii is one test and step 7f-x a few lines in one test; nothing to cut.
- **The lead's sketches, before anything went out (on a copy).** 7f-vii: a `QWidget` of the test's own whose `resizeEvent` writes down the size it is told; a marker on it, `slide`, half way, the parent made 240 by 40: the travel Stopped and the parent told `(240, 40)`. Passed. Two mutants, each failed the sketch and nothing else in the suite (1 failed, 1476 passed, 4 skipped): `return True` as the filter's last line, under which the parent is told nothing at all, not even its first size; and `return True` only where the travel is stopped, under which the parent misses that one resize. **Seen on the way:** under the first mutant the class `Heard` still heard the `Resize`; a filter put on later is asked first, so it hears what the marker's filter then swallows. So `Heard` cannot be the proof of this step, and the brief said so. 7f-x: a visible plain parent made 40 wider hears `[Resize]` and nothing else.
- **Step 7f-vii (backend), done.** `test_the_resize_that_stops_a_travel_reaches_the_parent_s_own_resize_event_all_the_same`, right after the frontend's out-of-sight test. The backend took a shorter way than the sketch, as the brief allowed: no new class; `Parent` of `tests/test_veil.py`, whose own `resizeEvent` keeps the size it was told last, with `resized_to` set to None before the resize so that a parent told nothing fails on the assert and not on a missing name. The test asserts the parent in sight and the travel Running, then, after the resize, the travel Stopped and the parent told the new size. It does not ask that the parent was told once only. Its mutants on a copy: each of the two fails this test alone, on its last assert (`None == QSize(240, 40)`), 1 failed, 1475 passed, 4 skipped. The import line gained `Parent`.
- **Checked by the lead after 7f-vii.** The test and `Parent` read; no line over 110 columns; the suite on the real tree: 1480 passed; on a fresh copy each of the two mutants: 1 failed, this test, 1475 passed, 4 skipped.
- **Step 7f-x (frontend), done.** `test_a_parent_resized_half_way_through_a_travel_stops_it_and_leaves_it_hidden` now makes a `Heard(parent)` before the resize and asserts a `Resize` heard and no `Move`, the form of its neighbour of step 7f-v, which the frontend chose over the exact list as less brittle. The check of the size is gone: an event heard at once already says the size changed. `Heard` stands above the test, unchanged. Its mutants on a copy, each still failing this test: `installEventFilter` out and `stop()` out, 5 failed each (this test, the out-of-sight test, the test of 7f-vii and the two panel tests); `Move` in place of `Resize`, 4 failed (this test, the moved-parent test, the out-of-sight test and the test of 7f-vii).
- **Checked by the lead after 7f-x.** The file against the snapshot: 24 lines differ, the test and the place of `Heard`; one `class Heard`; no line over 110 columns; the suite on the real tree: **1480 passed, 0 failed, no expected failure**, 22.7 seconds; `tests/test_tab_marker.py` collects 34. On a copy with `Move` in place of `Resize`: 4 failed, the four named, 1472 passed, 4 skipped.
- **Where the cure of problem 181 stands.** Every part of `TabMarker`'s filter is held by a named test: installed and stopping (five tests), a `Resize` and not a `Move` (four), a `Move` let be (7f-v), the travel's state and not sight (7f-vi), the event let through (7f-vii); both cases in the panel (7f-i, 7f-iv). Open in step 7: the lead's two looks, 7f-viii (a parent resized with no travel on its way) and 7f-ix (the stop at time 0 of the opening), each for a mutant first. Not seen on a real display.
- **Documents.** Checklist: steps 7f-vii and 7f-x ticked with what was done, the §3 table (`tests/test_tab_marker.py` 34, total 1480), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: the count, the file table, one paragraph in the motion part, lesson 340. `PREFERENCES.md`: one sentence added to the motion status in section 8; no rule given or changed. This journal: row 144, this entry, one row in Appendix C. No new problem.
- **Rules kept.** Two agents, the same two, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's scratch copies and snapshots are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so. Step 7 has no step left that an agent can take cold, so the two below are from the older list, in different files, side by side.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §3, the harness line, step 2: the one way past the teardown test (tests only, small) | backend |
| 2 | §1.9 step 4c: what the pulse test checks for each end (tests only, small) | frontend |
| 3 | §1.9 steps 7f-viii and 7f-ix: a look for a mutant each | the lead |
| 4 | The lead's decision on 6e-vi; §1.9 step 8, to be cut before any of it goes out | the lead, then frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1480 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md` (one sentence).
- Not committed: 6 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 145.

## 2026-11-30 — Third round in `alfred-v2-base`: a parent moved leaves the travel running, and a parent resized out of sight stops it as it is shown (checklist §1.9 steps 7f-v and 7f-vi)

The owner: "7FV is going to backend and 7F6 is going to frontend." Steps 7f-v and 7f-vi, the two of row 142's "What is next". The same two agents, by message, one after the other, since both add to the first part of `tests/test_tab_marker.py`; the frontend's message went out only after the lead's check of the backend's step had ended (problem 185). Tests only; no file under `ui/` or `core/` changed.

- **Size.** Each step was one test already (the cut of row 142); nothing to cut.
- **The lead's sketches and probe, before anything went out (on a copy).** 7f-v: `slide`, half way, `parent.move(x + 40, y + 30)`: the parent heard one `Move` at once and no `Resize`; the travel Running, the marker where it was. With the filter made to stop at a `Move` as well the sketch failed and nothing else in the suite did (1 failed, 1474 passed, 4 skipped). 7f-vi, the probe the step asked for: **a hidden plain parent is not sent its `Resize` at once**; after `hide()` and `resize()` the travel was still Running, and the resize came when the parent was shown again. So the test's shape is hide, resize, show. It passed; with the condition made `self.isVisible()` it failed, the travel Running and the marker back in sight, and nothing else in the suite did. Both results were written on the steps before they went out.
- **Step 7f-v (backend), done.** `test_a_parent_moved_half_way_through_a_travel_leaves_it_running_where_it_is`, right after the frontend's test of 7f-iii, with a small class before it, `Heard`: the kinds of the events that reach a widget, in order. The lead had left one thing to the agent, whether the test should show the event itself; it probed and decided yes: a hidden parent that is moved changes its place and is sent no `Move` until it is shown, so the place alone could pass for the wrong reason. The test asserts the parent in sight, a `Move` heard and no `Resize`, the size as it was, then the travel Running and the marker in sight where it was. Its mutant on a copy: the condition made `in (Resize, Move)`, 1 failed, this test alone, 1473 passed, 4 skipped. The import line of the file gained `QEvent, QObject`; no existing test changed.
- **Checked by the lead after 7f-v.** The diff read; no line over 110 columns; the suite on the real tree: 1478 passed; on a fresh copy with the same mutant: 1 failed, this test, 1473 passed, 4 skipped.
- **Step 7f-vi (frontend), done.** `test_a_parent_resized_out_of_sight_stops_the_travel_as_it_is_shown_again`, right after the backend's test, 17 added lines. It holds each moment by name: after `hide()` the travel is Running and the marker out of sight but not hidden itself; after `resize()` the size has changed, `Heard` has no `Resize` and the travel is still Running; after `show()` the `Resize` is heard before the `Show`, the travel is Stopped and the marker hidden. Its probe: the hidden parent hears nothing at `resize()` and `Resize, Show, ShowToParent` at `show()`. Its mutant on a copy: the condition made `self.isVisible()`, 1 failed, this test alone, on its last line. Nothing differed from the brief.
- **Checked by the lead after 7f-vi.** The diff read; no line over 110 columns; the suite on the real tree: **1479 passed, 0 failed, no expected failure**, 22.5 seconds; `tests/test_tab_marker.py` collects 33. On a copy with the condition made `self.isVisible()`: 1 failed, this test, 1474 passed, 4 skipped.
- **Where the filter stands.** Held by a named test each: that it is installed and that it stops (three tests), that it is a `Resize` it listens to (7f-iii), that a `Move` is let be (7f-v), that it asks the travel's state and not sight (7f-vi). Not held: that it lets the event through to the parent (`return True` fails nothing; step 7f-vii).
- **The backend's proposal, on the list as step 7f-x:** `Heard` in the frontend's test of 7f-iii, in place of its check of the size. Not started.
- **Documents.** Checklist: steps 7f-v and 7f-vi ticked with what was done, step 7f-x new, the §3 table (`tests/test_tab_marker.py` 33, total 1479), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: the count, the file table, one paragraph in the motion part, lesson 339. `PREFERENCES.md`: one sentence added to the motion status in section 8; no rule given or changed. This journal: row 143, this entry, two rows in Appendix C. No new problem.
- **Rules kept.** Two agents, the same two, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's scratch copies and snapshots are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f-vii: the parent still gets its own resize event (one test) | backend |
| 2 | §1.9 step 7f-x: `Heard` in the test of 7f-iii (a few lines) | frontend, after 7f-vii (the same test file) |
| 3 | §1.9 steps 7f-viii and 7f-ix: the lead's look for a mutant first, each | the lead, then either |
| 4 | The lead's decision on 6e-vi; §1.9 step 8 (to be looked at for size first) | the lead, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1479 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md` (one sentence).
- Not committed: 6 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 144.

## 2026-11-30 — Second round in `alfred-v2-base`: the panel collapsed during a slide and opened again, and the marker's own test of a parent resized on its way (checklist §1.9 steps 7f-iv and 7f-iii)

The owner: "SF4 to backend and SF3 to frontend." Read as steps 7f-iv and 7f-iii, the two of row 141's "What is next" (said in the reply before anything went out). The same two agents, by message, one after the other, since both add to `tests/test_tab_marker.py`. Tests only; no file under `ui/` or `core/` changed.

- **Cut first.** Step 7f-iii had grown to five cases in row 141, so five steps: the first case alone stayed 7f-iii (a parent resized in the middle of a travel stops it); a parent moved and not resized is 7f-v, a parent resized while hidden 7f-vi, the event let through 7f-vii, and a parent resized with no travel on its way 7f-viii, which the lead looks at first for a mutant it would catch.
- **The lead's sketches, before anything went out (on a copy).** 7f-iv: it begins as step 7d's test does, with motion off, to have the stylesheet's own picture of the bar; then the slide at 60 ms, `collapse()` to its end, `toggle_expand()` and 50 ms. Passed with the cure; failed on the travel's state with the `stop()` taken out. Seen: the collapse does not resize the bar (526 wide before and after) and leaves the travel Running out of sight. 7f-iii: `slide`, half way, `parent.resize(240, 40)`: passed; failed with the `stop()` taken out and with `QEvent.Type.Move` in place of `Resize`. The condition made `self.isVisible()` and `return True` pass both sketches, as row 141 found; they are steps 7f-vi and 7f-vii.
- **Step 7f-iv (backend), done.** `test_a_panel_collapsed_during_a_slide_and_opened_again_inside_it_opens_with_no_marker_on_its_way`, the last test of the file, no mark. It holds what the lead asked for beyond the sketch: after the collapse the travel is still Running and the marker out of sight but not hidden itself (so the test is about a panel opened again inside the travel, and says so if a later change makes the collapse stop it), and at 50 ms of the opening the window's animation is Running and the bar narrower than its open width. Its mutant on a copy: `stop()` out, 2 failed (this test and the test of 7f-i, on the travel's state). **What it found that the brief had wrong:** the travel is stopped by `toggle_expand()` itself, before any step of the animation: the bar is 346 by 0 at time 0 of the opening. The test asks at 50 ms only. Its proposal, one assert for that moment, is step 7f-ix.
- **Checked by the lead after 7f-iv.** The diff read (added lines only, none over 110 columns); the suite on the real tree: 1476 passed; on a fresh copy with the `stop()` taken out: 2 failed, the two named, 1470 passed, 4 skipped.
- **Step 7f-iii (frontend), done.** `test_a_parent_resized_half_way_through_a_travel_stops_it_and_leaves_it_hidden`, in the first part of the file, right after `test_a_travel_stopped_half_way_leaves_it_hidden`: there the travel is stopped by hand, here by the parent's resize. Asked whether the set-up shows that the resize was one, the frontend probed: a visible plain parent hears exactly one `Resize` and no `Move`, and its own size given again sends no event; so the test reads the size, makes the parent 40 wider and asserts the size changed and the parent is in sight. Its mutants on a copy: `installEventFilter` out and `stop()` out, 3 failed each (this test and the two panel tests). **`Move` in place of `Resize`: 1 failed, this test alone; both panel tests pass**, since the bar of a window that opens is moved as well as resized. So until this step the suite did not say which event the filter listens to.
- **Checked by the lead after 7f-iii.** The diff read (12 added lines); the suite on the real tree: **1477 passed, 0 failed, no expected failure**, 22.3 seconds; `tests/test_tab_marker.py` collects 31. On a copy with the `installEventFilter` line of `TabMarker` taken out: 3 failed, the three named, 1470 passed, 4 skipped. The lead's first two tries at that mutant stopped on their own assert: the two lines after it are the same in `Veil` (the count was 2), which is what the assert is for (problem 180).
- **One slip of the lead's, no harm (problem 185).** The message to the frontend was sent in the same block as the lead's rerun of the mutant after 7f-iv, so the frontend began while that run was still going and saw the lead's scratch copy beside its own; it said so and touched nothing. The run passed, so the step went out on a checked tree after all, but by luck of the order. A step goes out after the check before it has ended.
- **Documents.** Checklist: steps 7f-iv and 7f-iii ticked with what was done, steps 7f-v to 7f-ix new, the §3 table (`tests/test_tab_marker.py` 31, total 1477), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: the count, the file table, one paragraph in the motion part, lesson 338. `PREFERENCES.md`: one sentence added to the motion status in section 8; no rule given or changed. This journal: row 142, this entry, problem 185, two rows in Appendix C.
- **Rules kept.** Two agents, the same two, one step each on a copy under `.pytest_cache/`, deleted after; nothing outside this folder, nothing online, no Git that writes, no process list. Both have ended; the lead's scratch copies and snapshots are deleted.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f-v: a parent moved, not resized, leaves the travel running (one test) | backend |
| 2 | §1.9 step 7f-vi: a parent resized while hidden (one test; the lead's probe first) | frontend, after 7f-v (the same test file) |
| 3 | §1.9 step 7f-vii: the parent still gets its resize event; 7f-viii (the lead first); 7f-ix (one assert) | either |
| 4 | The lead's decision on 6e-vi; §1.9 step 8 (to be looked at for size first) | the lead, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1477 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md` (one sentence).
- Not committed: 6 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 143.

## 2026-11-30 — First round in `alfred-v2-base`: a tab switched while the panel opens, and the marker that gives up when its bar is resized (checklist §1.9 steps 7f-i and 7f-ii)

The owner: "All right fire up the two agents as usual and assign them the tasks." Read as: start the two agents of this chat, one small step each, the lead picks (the order of row 140's "What is next"). Two agents were started, `backend` and `frontend`, the only two of this chat; one after the other, since the second step takes the mark off the first step's test.

- **Cut first.** Step 7f-i was two tests, so two steps: the tab switched while the window is opening stayed 7f-i; the panel collapsed during a slide and opened again inside the travel became step 7f-iv, written on the checklist to be done cold. Step 7f-ii's text was corrected before it went out: one mark comes off, not two.
- **The lead's sketch and mutants, before anything went out (on a copy).** The sketch of 7f-i's test: `toggle_expand()`, the window's animation at 50 ms, `show_tab(TAB_DEALS)` (the marker aimed at `(224, 3, 108, 26)`), the animation at 80 ms, the Deals button then at `(252, 3, 122, 26)`. It failed on the travel's state (Running where Stopped is asked) and passed with the cure laid in; the whole suite passed with the cure (1471 passed, 4 skipped on a copy). The cure's mutants: the `stop()` taken out fails the sketch; the `Resize` check taken out fails 12 tests that were there already; **the condition made `self.isVisible()` fails nothing, and `return True` fails nothing.** The checklist's "done when" for 7f-ii had counted on the first of these two (problem 184). Both were written onto step 7f-iii as cases its widget test has to pin, and 7f-ii's "done when" was written again from what was run.
- **Step 7f-i (backend), done.** One test at the end of `tests/test_tab_marker.py`, `test_a_switch_while_the_panel_opens_stops_the_marker_when_its_bar_grows_and_the_tab_has_its_fill`, 18 lines, marked `xfail(strict=True)` with problem 181 and step 7f-ii in the reason. The backend's own checks: without the mark it fails on the travel's state and not in its set-up; with the cure on its copy and no mark it passes (1471 passed, 4 skipped); in the tree with the mark 1474 passed, 1 expected failure. **What it found that the brief had wrong:** `show_tab()` starts the window's animation again (250 ms, to the height of the Deals tab), so the 80 ms are of that new growth and not of the opening; the numbers hold and the test's comment says it. It added two things to the set-up: the unchecked pixel is taken beside the checked one and the two must differ (so the last line cannot pass on the bar's own colour), and the window's animation must be running.
- **Checked by the lead after 7f-i.** The diff read (one file, 18 lines added, none over 110 columns); the suite on the real tree: 1474 passed, 1 expected failure; on a fresh copy with the cure laid in and the mark off: 1471 passed, 4 skipped.
- **Step 7f-ii (frontend), done.** `ui/widgets.py`, `TabMarker`: `parent.installEventFilter(self)` in `__init__`, and `eventFilter`, which at `QEvent.Type.Resize` with the travel not Stopped calls `travel.stop()` and returns False, with one comment ("It gives up: the places it travels between were the parent's before the resize"). 7 lines added, none changed. The stop is all it takes: `_on_travel_state` hides the marker and the view's slot hands the fill back. In `tests/test_tab_marker.py` the mark came off; no other test changed. The frontend's mutants on its copy: `stop()` out, 1 failed (the test of 7f-i); the `Resize` check out, 12 failed, all in `tests/test_tab_marker.py`; `installEventFilter` out, 1 failed (the same test). It saw nothing wrong with the cure.
- **Checked by the lead after 7f-ii.** `git diff ui/widgets.py` is the filter and its comment; no line over 110 columns in either file; the suite on the real tree: **1475 passed, 0 failed, no expected failure**, 22.7 seconds; on a copy with the `stop()` taken out, 1 failed, the test of 7f-i, 1470 passed, 4 skipped. Code: 4,044 lines in `core/`, `ui/` and `main.py` (4,037 before).
- **What is and is not proven.** Proven: the first case of problem 181. The second case (collapsed and opened again inside the travel) was right with this cure in the probe of row 136 and has no test in the suite yet: step 7f-iv. Not pinned by any test: that the filter asks the travel's state and not whether the marker is in sight, and that it lets the event through; step 7f-iii, which grew by those two cases and is to be cut before it goes out. Not seen on a real display.
- **Problems.** 183: problem 181 fixed, first case. 184: a "done when" written from reasoning named a mutant that fails nothing, the third time (173, 179); the rule held, the lead ran it before the step went out.
- **Documents.** Checklist: steps 7f-i and 7f-ii ticked with what was done, step 7f-iv new, notes on 7f-ii and 7f-iii, the §3 table (`tests/test_tab_marker.py` 29, total 1475), the two sentences with the count, one paragraph in the head; **240 done, 193 open, of 433** (steps under a line do not change it). Walkthrough: the count, the file table, the code map's line on `TabMarker`, one paragraph in the motion part, lesson 337. `PREFERENCES.md`: one sentence added to the motion status in section 8; no rule given or changed. This journal: row 141, this entry, problems 183 and 184, two rows in Appendix C.
- **Rules kept.** Two agents, one step each, each on a copy under `.pytest_cache/` and deleted after; nothing outside this folder, nothing online, no Git that writes, no process list; both ran in the foreground and have ended. The scratch copies of the lead are deleted too.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f-iv: the panel collapsed during a slide and opened again inside it (one test) | backend |
| 2 | §1.9 step 7f-iii, its first part after the lead cuts it: a parent resized in the middle of a travel stops it (the widget's own test) | frontend, after 7f-iv (the same test file) |
| 3 | The rest of 7f-iii: resized out of sight, the event let through, moved and not resized | either |
| 4 | The lead's decision on 6e-vi; §1.9 step 8 (to be looked at for size first) | the lead, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1475 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `ui/widgets.py`, `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md` (one sentence).
- Not committed: 6 files modified on `5393288`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle. The next row is 142.

## 2026-11-30 — New checkout set up (`alfred-v2-base`); the `alfred-v2-lab` rounds are in `main` (no code changed)

A setup session in a fresh checkout, `alfred-v2-base` (origin `ashu-s1ngh/alfred_v2`), `main` at `5393288`, clean working tree. No code file was edited. The owner sent one message: "All right let's go to the preferences.markdown file and you will find some rules there that we are going to follow as a habit kind of thing for this chat. Based on that, whatever is written inside of it, set up the environment."

- **The rules were read.** `PREFERENCES.md` (96 lines, eight sections) was read whole and applies here as written, as the habit of this chat. No rule was given or changed, so the file was not edited.
- **What the new commit contains.** `5393288` (`git show --stat`: 7 files, 428 lines added, 19 removed) is timeline rows 131 to 139: `tests/test_motion.py`, `tests/test_tab_marker.py`, `tests/test_veil.py`, the three living files, `PREFERENCES.md`. They are the seven files the wrap-up entry below names; no file under `ui/` or `core/`. `git ls-remote origin main` gives `5393288`; there is no other branch and no stash; 25 commits in all.
- **Rows above are left as written.** Rows 131 to 139 keep "not committed", which was true when they were written. The commit is recorded in row 140, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-lab`. No agent exists in this chat, and no routine.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 140; 57 to 62 stay free.
- **Read against the code.** 44 test files; 4,037 lines in `core/`, `ui/` and `main.py`, the figures of row 138. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root, made from `/opt/homebrew/bin/python3` called by its path, nothing listed to find it (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. For every pip call, the one that reads the versions too, `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1474 passed, 0 failed, no expected failure**, offline, 23.4 seconds. It matches row 138.
- **Rules kept.** Nothing outside this folder was read, listed or written by the lead, and no other chat was looked at. No agent was started, nothing was looked up online (the install fetched the packages, and the origin was asked which commit it is at), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433** (55%), the figures of row 139, now the committed ones.
- **The walkthrough.** Its run command and counts (1474, no expected failure, 44 files) agree with the tree; nothing was added, no new lesson.
- **How the reply is read.** One short sentence, as section 4 has it and as the last setups did: the result, and the next step by its number.

### What is next

The order of the `alfred-v2-lab` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f-i: the two cases of problem 181 as tests that fail today (tests only) | backend |
| 2 | §1.9 step 7f-ii: the cure, the marker gives up when its bar is resized on its way (after 7f-i) | frontend |
| 3 | §1.9 step 7f-iii: the same on a plain parent (one widget test) | either |
| 4 | The lead's decision on 6e-vi; §1.9 step 8 (to be looked at for size first) | the lead, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1474 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (55%).
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat. The next row is 141.

## 2026-11-30 — Checked for promises left open, after the wrap-up: none (documents only)

The owner: "Also make sure there are no promises left unfulfilled. If there are any then fulfill them."

- **Every reply of this chat was read again for something the lead said it would do.** The setup and the percentage (row 131): done in that turn. The four rounds (rows 132, 133, 135, 136): each step named was given out, checked and recorded. The suite run twice at the owner's word and the hourly routine (rows 134, 137): done; the routine deleted at the owner's word (row 138), both ids confirmed removed. The wrap-up (row 138): done.
- **Two things said that reach past this chat, and where they are kept.** "Briefs now forbid process lists by name" (problem 182): no brief went out after it was said, so there was none to change; it is in the handover entry's notes for the next chat and in the lead's notes on this repository. The fault of problem 181 "is decided, not built": that is a statement of the state, with its steps 7f-i to 7f-iii on the checklist; building it was not promised and waits for the owner's word, as every "Next" list does.
- **Nothing was found to fulfil.** No code, no test and no rule changed; the suite was not run again (nothing changed since the 1474 of row 138).
- **Status:** suite **1474 passed**; checklist **240 done, 193 open, of 433**. Changed in this row: the journal and one sentence in the checklist. Not committed: 7 files modified on `402ef30`. Nothing is running, nothing is scheduled, no agent is at work. The next row is 140.

## 2026-11-30 — The routine deleted; the `alfred-v2-lab` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "Okay now what I need to do is delete the automation and all and wrap up the chat."

- **The routine is deleted.** Id `f80f41e09a7f8089bca6a61b4295ad05`, removed by its id; the removal succeeded. The first one (`19db0f71346ed3b209f9de2f0353069e`) went in row 137. This chat made no other.
- **Nothing is running** (asked of this chat's own tools, this chat alone): no background task or monitor; the two agents, `backend` and `frontend`, have ended and are idle; no stash, no branch besides `main`. The scheduler's list for this chat shows nothing, which row 137 found it shows in any case; the two ids above are all this chat created, and both removals were confirmed.
- **Promises.** None is open. The "Next" lists are information, by the owner's rule, and were not started.
- **Checked at the end.** The suite once more: **1474 passed, 0 failed, no expected failure**, 24.4 seconds; 44 test files. The file table of the checklist's §3 against what pytest collects, file by file: 44 rows, the sum 1474, no difference. The walkthrough's table of test files: 44 rows, none missing. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433** (55%). 4,037 lines in `core/`, `ui/` and `main.py`, as at row 131: no code changed in this chat. The sentence on the motion wish in `PREFERENCES.md` section 8 has the fourth round and agrees with the tree. Nothing was behind.
- **What this chat did (rows 131 to 137).** Set up the checkout and told the owner how much is done: 55% by the checklist's lines. Four rounds, one small step for each agent in each, the steps named by the owner, tests only: less motion asked in the middle of a slide (7e-i); a window deleted in the middle of a slide (7e-ii) and ended by each of the five ends (7e-iii); the marker's round corners, on a plain parent (7a-iv) and in the panel (7a-vi); no click even when it is raised (7a-v); one word in the veil's tests (6b-v); and the probe of a bar resized or hidden during a slide (7f). Steps 7e-ii and 7a-iv were cut in two by the lead before they went out. The suite went from 1462 to 1474. Two rules of the owner's: replies are short (section 4, new line), and the hourly routine, made, asked for again and now deleted.
- **One known fault in the motion code, found here and not fixed: problem 181, low.** A tab switched while the panel is still opening, or a panel collapsed during a slide and opened again inside it, sends the tab's marker to a place the tab is not at, for at most 200 ms; then all is right. The cure is decided and was probed on a copy (the whole suite passes with it): `TabMarker` stops its travel when its parent is resized on its way. Steps 7f-i, 7f-ii, 7f-iii on the checklist say it so that it can be done cold.
- **Not committed, and the commit is the owner's.** On top of `402ef30`: 7 files modified, none new. Tests: `tests/test_motion.py` (58 to 64), `tests/test_tab_marker.py` (22 to 28), `tests/test_veil.py` (one word). Documents: the three living files and `PREFERENCES.md` (the new line in section 4, status sentences in section 8). No file under `ui/` or `core/`.
- **The origin has not moved.** `git ls-remote origin main` gives `402ef30`, this checkout's `HEAD`; nothing was fetched or pushed. The next row is 139.
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored). The copies and snapshots are deleted; the entries of rows 132 to 136 say in words what each proof was. The two agents exist in this chat only.
- **For the next chat, from this one's working:** run a step's mutant against a sketch of the test before the step goes out (problem 179; done from the second round on, and it held); make a mutant by replacing a block counted first (problem 180); name process lists in the agents' briefs, `pgrep` and `ps` are a look outside the folder (problem 182); the scheduler's list for a chat can be empty while a routine exists, so write the id down and remove by it (row 137).

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 7f-i: the two cases of problem 181 as tests that fail today | backend | Tests only; the fault seen failing first |
| 2 | §1.9 step 7f-ii: the cure in `TabMarker`, the marks off | frontend | Six lines, decided and probed; after 7f-i is checked |
| 3 | §1.9 step 7f-iii: the widget's own test on a plain parent | backend | Tests only; closes step 7 |
| 4 | The lead's decision on step 6e-vi (a paused animation when less motion is asked), then its test | the lead, backend | Small, not urgent |
| 5 | §1.9 step 8: opening and closing under the veil | frontend | To be looked at for size and cut first |
| 6 | §1.9 step 5g-iii; steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- The commit of rows 131 to 138 and a push, so that the next checkout has this work.
- A look on a real display: the tab switch under its veil and the mark sliding to the new tab; a tab clicked while the panel is still opening (problem 181, as it is today); whether the four tab buttons keep their places when the title turns bold with the real font; a real Mac with "Reduce motion" switched on in the middle of a tab switch.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- The commit of `alfred-next` (rows 57 to 62 are still not in this checkout's `main`).

### Status at the end of the session

- Suite: **1474 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-30 — The suite run once more; the hourly routine asked for again, and one routine left (no code changed)

The owner: "All right let's schedule automated tests for an interval of 1 hour and run them once right now."

- **The suite, once, now:** **1474 passed, 0 failed, none skipped, no expected failure**, 21.8 seconds, 44 test files.
- **The routine was there already** (row 134: hourly, at 17 past, the interval then the lead's choice; the owner has now named the hour). To answer without making a second one the lead asked the scheduler for this chat's routines: **the list was empty.** Read as "it is gone", a new one was made with the same prompt: id `f80f41e09a7f8089bca6a61b4295ad05`. The list asked again straight after was **still empty**, with a routine made a second before: so the list says nothing for this chat, and the first routine was probably alive. It was removed by its exact id (`19db0f71346ed3b209f9de2f0353069e`), and the removal succeeded: it had been there. **One routine is left, the new one**, the same command at 17 minutes past every hour, inside this folder, quiet when all pass.
- **For a later clean-up:** this chat's routines are not found by the list; they are removed by the id written here. The lead did not ask for the account's list, which would show other chats' routines (the rule of section 3).
- **Status:** suite **1474 passed**; checklist **240 done, 193 open, of 433**. Changed in this row: the journal and one paragraph in the checklist. Not committed. One routine of this chat is scheduled; no agent is at work.

## 2026-11-30 — Fourth round in `alfred-v2-lab`: the marker and a bar that is resized on its way, a fault found and its cure decided; one word in the veil's tests (checklist §1.9 steps 7f and 6b-v)

The owner: "7F to frontend and 6BV to backend." Read as steps 7f and 6b-v. The same two agents, by message, side by side: the frontend wrote nothing in the tree.

- **What went out was set first.** Step 7f said "a probe first"; the lead gave out the probe alone, on a copy, with two questions (hidden, resized) and wrote that on the step. Step 6b-v is one word.
- **Step 6b-v (backend), done.** `tests/test_veil.py` line 134 ends `veil.fade.state() == PAUSED`; the one changed line of the file. The file 18 passed, the suite 1474 passed (the agent's runs; the suite rerun by the lead). **The lead's brief said 19 tests for that file; it is 18**, as the checklist's table has it, and the agent said so. Its search: no other test file spells out a state for which it has a constant.
- **Step 7f (frontend), the probe's answers.**
  - *Hidden.* A panel collapsed during a slide: the travel runs on out of sight and stops, the fill is handed back, the bar when it is opened later is the reference picture: right. **Opened again inside the travel's time: wrong, briefly.** The marker is back in sight, aimed at the place the tab had in the 560-wide panel, while the bar is still growing from 380: in the agent's run 58 px to the right of the tab and 19 px wider, 14 px off at the end. The end is right. The window's own `hide()` and `show()`: the app never does it; right anyway.
  - *Resized.* In the open panel at rest nothing moves the bar or a button: all 16 pairs of tabs, a capped and scrolling tab, the toast, a change of height; the bar is `(17, 67, 526, 32)` throughout and the titles' hints (71, 80, 69, 50) are under each button's share of 128, checked or not. A screen change through `reposition()` in the middle of a slide: nothing moves. **A tab switched while the window is opening: wrong.** The view grows from 380 to 560 and overshoots to 577; a switch 50 ms in aims the marker at `(224, 3, 108, 26)` and the Deals button ends at `(264, 3, 129, 26)`; for Privacy 61 px off, at 20 ms 102 px. The fill jumps when the marker hides.
- **Seen by the lead too (problem 181).** A sketch on a copy: the opening at 50 ms, `show_tab(TAB_DEALS)`, one more frame: the travel is running towards `(224, 3, 108, 26)` and the button is on its way to `(264, 3, 129, 26)`. And the second case: collapsed at 60 ms of a travel, opened again: the travel running, the marker in sight, Privacy `sliding`. Both are in the tree since step 7c (row 125). **How bad:** a click on a tab within the third of a second in which the panel opens, or Esc and the shortcut again within a fifth of a second; the mark of the tab is in the wrong place for at most 200 ms and then right. Nothing is lost and nothing stays wrong. Low; a fault all the same, in the one thing step 7 is for.
- **The cure, decided by the lead and probed, not built.** *A marker whose bar is resized on its way gives up:* `TabMarker` watches its parent (an event filter, as `Veil` has) and at a `Resize` while its travel is not stopped it stops the travel; the stop hides the marker and hands the fill back, as a shutdown does, so the tab has its own fill at once, at the right place, because the stylesheet paints it. **Why this and not the others:** the marker following the button's place would be right too, and is three times the code (a target widget, its moves and resizes, the end value rewritten on the way); not sliding while the window's animation runs needs the view to know the window's animation, and does not cover the reopened panel. The filter asks what the travel is doing, not whether the marker is in sight (problem 174's lesson: the resize of a hidden parent arrives inside `show()`). **Probed on a copy:** with those six lines both sketches pass (after one frame the travel is stopped, the marker hidden, no tab `sliding`), and the whole suite passes with them: 1472 passed, 4 skipped, the two sketches among them. In the open panel at rest the bar is never resized, so no slide the owner has seen described changes.
- **On the list, in the order of the project's rule (the test seen failing first):** step 7f-i, the two cases in the panel as tests that fail today, kept as strict expected failures (tests only); step 7f-ii, the cure in `TabMarker` and the marks off; step 7f-iii, the widget's own test on a plain parent. Step 7f itself is ticked: it was the probe.
- **An agent looked outside the folder once (problem 182).** The frontend's last check for processes left over was a machine-wide `pgrep`; it listed a pytest run of another checkout. It touched nothing and said so itself. The briefs said "nothing outside is read or listed" and did not name process lists; the next briefs do: no `pgrep`, `ps` or the like; an agent looks at its own shell's jobs only. The owner is told in the reply.
- **Checked by the lead.** `git diff`: `tests/test_veil.py` one line; no other file of `tests/`, `ui/` or `core/` changed in this round. The whole suite on the real tree: **1474 passed, 0 failed, no expected failure**, 44 test files. Copies and the snapshot deleted; `.pytest_cache/tmp` kept.
- **Documents.** Checklist: steps 6b-v and 7f ticked, steps 7f-i to 7f-iii written, one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: lesson 336. `PREFERENCES.md`: one status sentence in section 8. This journal: row 136, this entry, problems 181 and 182.
- **Rules kept, but for problem 182.** The lead read, listed and wrote nothing outside this folder; nothing was looked up online; nothing was committed. Both agents have ended. The routine of row 134 is scheduled; nothing else runs.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f-i: the two cases in the panel as tests that fail today (tests only, `tests/test_tab_marker.py`) | backend |
| 2 | §1.9 step 7f-ii: the cure in `TabMarker`, the marks off (after 7f-i is checked) | frontend |
| 3 | §1.9 step 7f-iii: the widget's own test on a plain parent (tests only) | backend |
| 4 | The lead's decision on step 6e-vi, then its test; §1.9 step 8 (to be looked at for size and cut first) | the lead, backend, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1474 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_veil.py` (one word); the three living files; one status sentence in `PREFERENCES.md`. No code under `ui/` or `core/`. **One known fault in the motion code: problem 181, low, its cure decided.**
- Not committed: 7 files modified on `402ef30`, none new. One routine of this chat is scheduled (row 134); no agent is at work.

## 2026-11-30 — Third round in `alfred-v2-lab`: the marker takes no click even on top, and its radius in the panel (checklist §1.9 steps 7a-v and 7a-vi)

The owner: "7AV to backend and 7A6 to frontend." (the same message asked for the suite once and the routine, row 134). Read as steps 7a-v and 7a-vi. Tests only; no file under `ui/` or `core/` was touched.

- **Before anything went out.** Each step is one test; neither was cut. Both mutants were run by the lead against a sketch on a copy first and the result written on the step: the click test passes and fails with the attribute's line out; the panel test passes and fails with the 6 made 0.
- **One after the other**, the same two agents by message: both steps add to `tests/test_tab_marker.py`. The backend first; its test read and its mutant rerun by the lead, a fresh snapshot taken, then the frontend. Both were told of the routine, and to write the real file in one edit after the test had passed on the copy.
- **Step 7a-v (backend), done.** `test_on_its_way_it_takes_no_click_even_when_it_is_raised_over_a_sibling` (`tests/test_tab_marker.py`, 26 to 27): the setting of the sibling test, the marker raised after `slide()`; it is after the tab among the parent's children and, the tab given an opaque background by the agent's choice, the marker's colour at the tab's centre can only mean the marker is on top; the click sent to the window reaches the tab. **Proof:** with the marker's attribute line out only this test fails (rerun by the lead on a copy: 1 failed, 1468 passed, 4 skipped). With `self.lower()` out of `slide()` it passes, as it should, and four others fail (the agent's run): the sibling test, the panel's slide test, and both cases of the deleted-window test of row 132, with `heard == []`, which is the dependence that row's entry wrote down.
- **A slip of the lead's in that check.** The first rerun deleted the attribute's line by its text, and `Veil` has the same line: three tests failed, two of them the veil's. Seen at once from the names, rerun with the marker's line alone, the figure above. Nothing real was touched (a copy). A mutant is made by replacing a block that is asserted to occur once, as the lead's other mutants are (problem 180).
- **Step 7a-vi (frontend), done, and made sharper by the agent.** `test_in_the_panel_the_marker_is_the_checked_fill_and_its_corners_are_cut_as_the_tab_rule_s_are` (27 to 28): in the open panel, the travel half way and paused, in the bar's picture a pixel one row under the marker's top edge is the checked fill, its four very corner pixels are the colour of a tab with no fill. **The lead's sketch passed with the 6 made 12** (the corners are cut either way); the agent added one pixel, on the top edge 6 in from the left, the first that a radius of 6 leaves whole, which must be the checked fill. **Proof:** the 6 made 0 and the 6 made 12 each fail this test and nothing else (both rerun by the lead on a copy: 1 failed, 1469 passed, 4 skipped). The agent's further runs: 1, 3, 7 and 8 fail; 5 passes, a pixel's worth of anti-aliasing that no step is written for.
- **The routine's first run** came at 09:17, between the backend's write and its report: 1473 passed; nothing was said and no document touched, as it is written.
- **Checked by the lead.** Both diffs read; no existing test changed, no line over 110 columns (the frontend's first write had one of 112 and mended it in a second write, said in its report). The whole suite on the real tree: **1474 passed, 0 failed, no expected failure**, 22.6 seconds, 44 test files. Copies and snapshots deleted; `.pytest_cache/tmp` kept.
- **Documents.** Checklist: steps 7a-v and 7a-vi ticked, the §3 table (`tests/test_tab_marker.py` 28, total 1474), one paragraph in the head; **240 done, 193 open, of 433**. Walkthrough: the counts and one row of the test-file table. `PREFERENCES.md`: one status sentence in section 8. This journal: row 135, this entry, problem 180, two rows in Appendix C.
- **Rules kept.** Nothing outside this folder was read, listed or written, by the lead or, by their reports, by the agents; nothing was looked up online; nothing was committed. Both agents have ended. The routine of row 134 is scheduled, at the owner's word; nothing else runs.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7f: the bar resized or hidden during a slide (a probe first; it may be that it cannot happen) | frontend |
| 2 | §1.9 step 6b-v: one word in `tests/test_veil.py` (`PAUSED`) | backend |
| 3 | The lead's decision on step 6e-vi (a paused animation when less motion is asked), then its test | the lead, backend |
| 4 | §1.9 step 8: opening and closing under the veil (to be looked at for size and cut first) | frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1474 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_tab_marker.py`; the three living files; one status sentence in `PREFERENCES.md`. No code under `ui/` or `core/`.
- Not committed: 6 files modified on `402ef30`, none new. One routine of this chat is scheduled (row 134); no agent is at work.

## 2026-11-30 — The suite run once, and an hourly test routine set up (no code changed)

The owner, in the message that also named the next round's steps (7a-v and 7a-vi, row 135): "Also set up scheduled automation to run the tests. Keep everything in the same folder, the same project folder, and nothing should go out. Neither should you. Run the tests once here right now."

- **The suite, once, now:** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the scratch home inside the repo: **1472 passed, 0 failed, none skipped, no expected failure**, 22.3 seconds, 44 test files. Run before the round's agents touched anything.
- **The routine.** Made with the app's own scheduler, in this chat: id `19db0f71346ed3b209f9de2f0353069e`, at 17 minutes past every hour, Pacific time. **The interval is the lead's choice:** the owner named none; an hour is what the owner asked for in earlier chats. Each run is the same command from this folder, in the foreground. All pass: nothing is said and no document is touched. A failure: run once more (an agent may have been half way through writing a test file), and if it fails again the owner is told in one short sentence and nothing is changed.
- **Inside the folder, as the owner said.** The routine's prompt names this folder and forbids reading, listing, writing or running anything outside it, looking anything up, starting an agent, editing or committing. Its temporary files are in `.pytest_cache/tmp` and its home is `.venv/home`. The schedule itself is kept by the app, not in a file; nothing was written outside the repo to make it.
- **What it is, by the owner's rule of section 7:** something that runs in the background. It is here because the owner asked for it, and it goes at a word: one call with the id above. The app ends it by itself after seven days unless it is renewed.

### Status at the end of the session

- Suite: **1472 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. One routine of this chat is scheduled (the id above); the round of row 135 is in progress.

## 2026-11-30 — Second round in `alfred-v2-lab`: a window that ends in the middle of a slide, and the marker's round corners; replies are short (checklist §1.9 steps 7e-iii and 7a-iv)

The owner: "Okay, 7E3 to backend and 7A4 to frontend. Also keep your replies short." Read as steps 7e-iii and 7a-iv. Tests only; no file under `ui/` or `core/` was touched.

- **The new rule is in `PREFERENCES.md`, section 4**, one new line (the file is 96 lines). The reply of row 132 was one line, as the rule had it, and some seventy words long. **How it is read:** one line is not enough when the line is long; a reply is one short sentence, the result in a few words and the next step by its number, and what the lead cut, decided or counted is said here and not there.
- **Before anything went out.** Step 7a-iv had two parts, the widget on a plain parent and the marker in the panel: cut in two on the checklist, the first given out, the second written as the new **step 7a-vi**. And, after problem 179, **both steps' mutants were run by the lead against a sketch of the test on a copy before the briefs were written:** the corners test passes and `drawRect` fails its `RADIUS` case; the five-ends test passes and the loop out of `shutdown()` fails all five. The briefs said so, and asked for a word if the agent saw otherwise. Neither did.
- **The same two agents, by message, side by side** (two files; snapshot `.pytest_cache/base-round2`, each on its own copy of it). A message starts an agent in the background, so the round ran over three turns of the lead: the briefs, the frontend's report, the backend's.
- **Step 7e-iii (backend), done.** `test_a_window_that_ends_in_the_middle_of_a_slide_leaves_no_marker_and_no_tab_sliding` in `tests/test_motion.py` (59 to 64), five cases, one for each end in `ENDS`: the panel open, a switch to Deals, the travel half way; after the end the travel is stopped, the marker hidden (`isHidden()`, as for the veil) and no button `sliding`. **Proof:** with the loop out of `shutdown()` all five fail, with the two older tests of that loop: 15 failed (rerun by the lead on a copy: 15 failed, 1453 passed, 4 skipped). The agent's second mutant, `_on_marker_travel` doing nothing at Stopped: 10 failed, the five new cases on `sliding` and five older tests (the agent's run, not rerun).
- **Step 7a-iv (frontend), done.** `test_on_its_way_its_corners_are_cut_by_its_radius_and_the_parent_is_seen_in_them` in `tests/test_tab_marker.py` (24 to 26), cases radius 6 and 0: held half way on a parent of its own colour, the middle of the marker's place is the marker's colour, and its four very corner pixels are the parent's with the radius and the marker's with 0. **Proof:** `drawRect` in place of `drawRoundedRect` fails the radius-6 case and nothing else (rerun by the lead on a copy: 1 failed, 1467 passed, 4 skipped); `self._radius = 0` the same (the agent's run).
- **Checked by the lead.** Both diffs read: one test each, no import added, no existing test changed, no line over 110 columns. The whole suite on the real tree: **1472 passed, 0 failed, no expected failure**, 21.3 seconds, 44 test files. The copies and the snapshot are deleted; `.pytest_cache/tmp` is kept.
- **Documents.** Checklist: steps 7e-iii and 7a-iv ticked, step 7a-vi written, the §3 table (`tests/test_motion.py` 64, `tests/test_tab_marker.py` 26, total 1472), one paragraph in the head; **240 done, 193 open, of 433** (the steps are indented lines). Walkthrough: the counts and the two rows of the test-file table; no new lesson (lesson 335's advice was followed and held). `PREFERENCES.md`: the new line in section 4 and one status sentence in section 8. This journal: row 133, this entry, two rows in Appendix C.
- **Rules kept.** Nothing outside this folder was read, listed or written, by the lead or, by their reports, by the agents; nothing was looked up online; nothing was committed; both agents have ended and nothing is running.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7a-v: the marker takes no click by its mouse attribute alone (one test, `tests/test_tab_marker.py`) | backend |
| 2 | §1.9 step 7a-vi: the marker's radius in the panel (one test, the same file, so after 7a-v is checked) | frontend |
| 3 | §1.9 step 7f: the bar resized or hidden during a slide (a probe first) | frontend |
| 4 | The lead's decision on 6e-vi; step 6b-v; §1.9 step 8 (to be looked at for size first) | the lead, either, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1472 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_motion.py`, `tests/test_tab_marker.py`; the three living files; `PREFERENCES.md` (one rule, one status sentence). No code under `ui/` or `core/`.
- Not committed: 6 files modified on `402ef30`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle.

## 2026-11-30 — First round in `alfred-v2-lab`: less motion asked in the middle of a slide, and the window deleted in the middle of one (checklist §1.9 steps 7e-i and 7e-ii)

The owner: "All right. Step 7E1 to backend and 7E2 to frontend." Read as steps 7e-i and 7e-ii, the first two of the "Next" list of row 131. Tests only; no file under `ui/` or `core/` was touched.

- **Before anything went out, the lead looked at both steps for size.** Step 7e-ii had two parts, the window deleted and the five ends: cut in two on the checklist, the first given out, the second written as the new **step 7e-iii**. Step 7e-i is one test; its file was decided: `tests/test_motion.py`, beside the veil's test of the same case, where the `system` fixture is, with the three helpers imported from `tests/test_tab_marker.py`. That put the two steps in two files, so they went **side by side**; the first line of the reply had said one after the other, which was said before the file was decided.
- **The two agents were started here**, `backend` and `frontend`, the only two of this chat, in the foreground in one call, each with the owner's rules in its brief (inside this folder only, nothing online, no Git that writes, no documents, no agents, nothing left running, one step). A snapshot of the tree (`.pytest_cache/base-round1`) was made first; each agent ran the whole suite and its mutants on its own copy of it with its one file laid over, never on the real files.
- **Step 7e-i (backend), done.** `test_when_the_system_asks_for_less_in_the_middle_of_a_slide_the_fill_is_back_on_the_new_tab` in `tests/test_motion.py` (58 to 59): the panel open, a switch to Deals, the travel half way (running, the marker in sight at neither tab's place, Deals `sliding`); the system asks for less: the travel is stopped, the marker hidden and at the new tab's place, no button `sliding`, and the pixel beside the new tab's title is the checked fill noted before the switch. The agent added `checked != unchecked` to the starting point, so that the last check cannot pass on two equal colours. **Proof:** with the loop taken out of `_on_motion_change` the test fails at its first assert after the change (the travel still running), with the veil's test and the two others of that loop: 5 failed (rerun by the lead on a copy: 5 failed, 1456 passed, 4 skipped). The agent's second mutant, a loop that passes over the marker's travel alone: 1 failed, the new test only (the agent's run, not rerun).
- **Step 7e-ii (frontend), done, and its reason was wrong (problem 179).** `test_a_window_deleted_during_a_slide_takes_the_marker_and_its_running_travel_and_nothing_is_raised` in `tests/test_tab_marker.py` (22 to 24), two cases, `sip.delete` and `deleteLater` (`later` imported from `tests/test_veil.py`): the test's own `NotchWindow` (pytest-qt raises at teardown on a window of its own that is gone), the panel open, a switch, the travel half way, the window deleted with no `shutdown()` before it; the window, the marker and the travel are gone, nothing is raised in a slot and nothing is logged. **As the step and the brief had it, that test passed with the lambda too, 2 of 2.** Why, found by the agent: the marker is lowered, so it is the bar's first child and Qt destroys it, and its running travel, while the tab buttons are still alive; the lambda is called and sets `sliding` to false on live buttons; nothing is raised. So the agent added what does notice: a listener connected after the view's, which writes down the state and which tabs are `sliding`; the test asserts it heard `(Stopped, [Deals])` once: the signal was sent, and the tab is as it was, so the view's slot was not run. **Proof:** with the lambda both cases fail and no other test does (rerun by the lead on a copy: 2 failed, 1459 passed, 4 skipped). The agent's probes: with `marker.raise_()` before the delete the lambda raises `RuntimeError` (a deleted `QPushButton`), in both cases; with motion off the starting point fails.
- **What the test of 7e-ii leans on**, for whoever changes the bar: the listener reads the tab buttons while the window is being destroyed, which holds because the marker goes first. A marker raised above the buttons would make the test's own listener meet deleted buttons; the test would fail, and loudly, which is the right direction.
- **Checked by the lead.** Both diffs read: two tests, imports only besides, no existing test changed, no line over 110 columns. The whole suite on the real tree: **1465 passed, 0 failed, no expected failure**, 23.6 seconds, 44 test files. Both mutants rerun on the lead's own copy, figures above. The copies and the snapshot are deleted; `.pytest_cache/tmp` is kept.
- **Documents.** Checklist: steps 7e-i and 7e-ii ticked with what was done, step 7e-iii written, the §3 table (`tests/test_motion.py` 59, `tests/test_tab_marker.py` 24, total 1465), one paragraph in the head; top-level lines unchanged, **240 done, 193 open, of 433**. Walkthrough: the counts, the two rows of the test-file table, lesson 335. `PREFERENCES.md`: one status sentence on the motion wish in section 8, no rule. This journal: row 132, this entry, problem 179 in Appendix B, two rows in Appendix C.
- **Rules kept.** Nothing outside this folder was read, listed or written, by the lead or, by their reports, by the agents; nothing was looked up online; nothing was committed; both agents have ended and nothing is running.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7e-iii: a window that ends in the middle of a slide, by the five ends (tests only, `tests/test_motion.py`) | backend |
| 2 | §1.9 step 7a-iv: the marker's round corners (one test, `tests/test_tab_marker.py`; another file, so side by side) | frontend |
| 3 | §1.9 step 7a-v (the mouse attribute alone), step 7f (a probe first) | either, frontend |
| 4 | The lead's decision on 6e-vi; step 6b-v; §1.9 step 8 (to be looked at for size first) | the lead, either, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1465 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `tests/test_motion.py`, `tests/test_tab_marker.py`; the three living files and one sentence in `PREFERENCES.md`. No code under `ui/` or `core/`.
- Not committed: 6 files modified on `402ef30`, none new. Nothing is running in the background, nothing is scheduled, and both agents are idle.

## 2026-11-30 — New checkout set up (`alfred-v2-lab`); the `alfred-v2-next` rounds are in `main`; how much is done: 55% by the checklist (no code changed)

A setup session in a fresh checkout, `alfred-v2-lab` (origin `ashu-s1ngh/alfred_v2`), `main` at `402ef30`, clean working tree. No code file was edited. The owner sent one message: "Okay go on and check out the preferences markdown file and we are going to use those as a kind of habit for this chat. Set up the environment according to it and tell me what is done, like in percentage: how much of the project is done and how much is left."

- **The rules were read.** `PREFERENCES.md` (95 lines, eight sections) was read whole and applies here as written, as the habit of this chat. No rule was given or changed, so the file was not edited.
- **How much is done, as the owner asked.** The only count the project keeps is the checklist's: **240 lines done and 193 open, of 433: 55% done, 45% left.** By section (top-level lines, done of all): §1 frontend 72 of 118 (61%), §2 backend 60 of 116 (52%), §3 testing 45 of 69 (65%), §4 security and maintenance 39 of 97 (40%), §5 documentation 23 of 31 (74%), §7 best practice 0 of 1; the 240th done line is the one indented line the earlier counts add. With the steps under the lines counted too (136 done, 68 open) it is 375 of 636, 59%. **What the figure is and is not:** a count of lines, not of work; a line can be one test or a whole feature. Among the open lines are things that wait for the owner and are parked by section 7 (a real Groq key, a real display, Windows, the licence's name and year) and things decided and not to be built yet (system audio, screen awareness). What works today: the whole wired application in demo mode and, with a key, a live call; 1462 tests.
- **What the new commit contains.** `402ef30` (`git show --stat`: 7 files, 584 lines added, 19 removed) is timeline rows 123 to 130: `ui/notch.py`, `ui/theme.py`, `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md`. They are the seven files the wrap-up entry below names. `git ls-remote origin main` gives `402ef30`; there is no other branch and no stash; 24 commits in all.
- **Rows above are left as written.** Rows 123 to 130 keep "not committed", which was true when they were written. The commit is recorded in row 131, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-next`. No agent exists in this chat.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 131; 57 to 62 stay free.
- **Read against the code.** 44 test files; 4,037 lines in `core/`, `ui/` and `main.py`, the figures of row 130. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root, made from `/opt/homebrew/bin/python3` called by its path (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. For the install `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept. One command was run without the scratch home, `pip --version`, to read the version for this entry; it printed one line and wrote nothing. The next chat should set the scratch home for that one too.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1462 passed, 0 failed, no expected failure**, offline, 24.3 seconds. It matches row 130.
- **Rules kept.** Nothing outside this folder was read, listed or written by the lead, and no other chat was looked at. No agent was started, nothing was looked up online (the install fetched the packages), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 130, now the committed ones.
- **The walkthrough.** Its run command and counts (1462, no expected failure, 44 files) agree with the tree; nothing was added, no new lesson.
- **How the reply is read.** One line, as section 4 has it and as the last setup did: the result with the percentage, and what is next.

### What is next

The order of the `alfred-v2-next` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7e-i: less motion asked in the middle of a slide (tests only) | backend |
| 2 | §1.9 step 7e-ii: a window that ends during a slide (tests only; the same test file as 7e-i, so one after the other) | frontend |
| 3 | §1.9 steps 7a-iv and 7a-v (one test each), step 7f (a probe first) | either, frontend |
| 4 | The lead's decision on 6e-vi; step 6b-v; §1.9 step 8 (to be looked at for size first) | the lead, either, frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1462 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (55%).
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-30 — The `alfred-v2-next` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "Okay then start wrapping up the chat now."

- **Promises.** None is open (row 129, nothing said since). The "Next" lists are information, by the owner's rule, and were not started.
- **Nothing is running** (row 128, asked of this chat's tools again here): no background task or monitor, no routine of this chat, the two agents ended and idle; no stash, no branch besides `main`. Asked of this chat alone, as the rule of row 123 has it.
- **Checked at the end.** The suite once more: **1462 passed, 0 failed, no expected failure**, 21.7 seconds; 44 test files. The file table of the checklist's §3 against what pytest collects, file by file: 44 rows, the sum 1462, no difference. The walkthrough's table of test files: 44 rows, none missing. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. 4,037 lines in `core/`, `ui/` and `main.py` (4,024 at row 123). The sentence on the motion wish in `PREFERENCES.md` section 8 was brought up to date in row 129 and agrees with the code. Nothing was behind.
- **What this chat did (rows 123 to 129).** Set up the checkout and wrote the owner's new rule into `PREFERENCES.md` section 3: never out of this folder and never into another chat's data, at any cost. Four rounds, one small step for each agent in each, the steps named by the owner, all on §1.9 step 7, the mark of the active tab: the rule that switches a sliding tab's own fill off (7b-i) and that a press still wins over it (7b-ii); the marker's picture (7a-i) and its place under its siblings (7a-iii); **the wiring, the first of step 7 that is seen: on a tab switch in the open panel the marker slides from the old tab to the new** (7c); the checked tab gives its fill to the marker for the time of the travel (7c-i); the end of a slide is pixel for pixel the stylesheet's own picture (7d); a second switch in the middle of a slide goes on from where the marker is (7e). Steps 7a-i, 7c and 7e were cut by the lead before they went out. The suite went from 1448 to 1462, all of it in `tests/test_tab_marker.py` (8 to 22).
- **What is seen in the app now**, on a tab switch in the open panel: the tab arrives under its veil (since row 104) and the mark of the active tab slides to the new tab in 200 ms. With "Reduce motion" on, neither. **Not seen on a real display by anyone yet.** No known fault is left in the motion code.
- **Not committed, and the commit is the owner's.** On top of `a39ee8c`: 7 files modified, none new. Code: `ui/notch.py` (the marker made in `build_tabs()`, `_on_marker_travel`, the slide in `switch_tab()`), `ui/theme.py` (one rule). Tests: `tests/test_tab_marker.py`. Documents: the three living files and `PREFERENCES.md` (the new rule in section 3, status sentences in section 8).
- **The origin has not moved.** `git ls-remote origin main` gives `a39ee8c`, this checkout's `HEAD`; nothing was fetched or pushed. The next row is 131.
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored). The copies the proofs ran on are deleted; the entries of rows 124 to 127 say in words what each proof was. The two agents exist in this chat only.
- **For the next chat, from this one's working:** two steps that add to the same test file go one after the other, the second after the lead has checked the first; a brief that names a reference picture should say which lines made it (problem 177); a step written on "no test notices" is run as a mutant over the whole suite first (done here for 7a-iv and 7b-ii).

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 7e-i: less motion asked in the middle of a slide | backend | Tests only; the loop of step 6e-iii should find the travel, nothing shows it |
| 2 | §1.9 step 7e-ii: a window that ends during a slide | frontend | Tests only; must fail with a lambda in place of the bound method |
| 3 | §1.9 steps 7a-iv (round corners, with the panel's case) and 7a-v (the mouse attribute alone) | either | One test each; both mutants pass the whole suite today |
| 4 | §1.9 step 7f: the bar resized or hidden during a slide | frontend | A probe first; it may be that it cannot happen |
| 5 | The lead's decision on step 6e-vi, then its test; step 6b-v (one word) | the lead, either | Small, none urgent |
| 6 | §1.9 step 8: opening and closing under the veil | frontend | To be looked at for size first |
| 7 | §1.9 step 5g-iii; steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- The commit of rows 123 to 130 and a push, so that the next checkout has this work.
- A look on a real display: the tab switch under its veil and the mark sliding to the new tab; whether the four tab buttons keep their places when the title turns bold with the real font; the lit pill at a real `show()`, the held buttons; a real Mac with "Reduce motion" switched on in the middle of a tab switch.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- The commit of `alfred-next` (rows 57 to 62 are still not in this checkout's `main`).

### Status at the end of the session

- Suite: **1462 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-30 — Checked for promises left open: none; one sentence in `PREFERENCES.md` brought up to date (documents only)

The owner: "Also check if there are any promises left unfulfilled. If there are then fulfill them."

- **Promises.** None is open. What the lead said it would do in this chat was done in the turn or the round it was said in: each task looked at for size before it went out (steps 7a-i, 7c and 7e cut; 7b-i, 7b-ii, 7c-i, 7a-iii and 7d kept whole), each decision written on its step first (the fill's switch, where a second slide starts), each agent's work checked and a proof of it rerun before it was recorded, the documents written with each round.
- **Not promises, and not started:** the "Next" lists at the end of each reply and each entry (steps 7e-i and 7e-ii first). By the owner's own rule they are information; they wait for the owner's word.
- **One thing was behind.** The sentence on the state of the motion wish in `PREFERENCES.md` section 8 was last added to in row 126 and still listed steps 7d and 7e among the open proofs. One sentence added after it, the earlier ones left as written; no rule changed.
- **What waits for the owner**, unchanged: a look on a real display (the tab switch under its veil, the marker's slide, whether the tab buttons keep their places with the real font); the choice on L1 step 3b-vii; the commit of this chat's work (rows 123 to 129, seven files) and of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1462 passed** (row 127), no expected failure, 44 test files; not run again, no code or test changed. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry) and one sentence in `PREFERENCES.md`. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — Checked for anything left running: nothing of this chat, nothing to close (no code changed)

The owner: "Check to see if there is any background task automation or whatever scheduled task that might be running in the background that we might have started. If there are then close them or delete them."

- **Asked of this chat's own things only**, as the rule of row 123 has it (an earlier chat read such a check account-wide): the list of this chat's background tasks and monitors is empty; the list of this chat's routines is empty (none was ever made here); the two agents, `frontend` and `backend`, both show as ended, and are the only two.
- **In the folder:** no stash; `.pytest_cache/` holds `tmp` and pytest's own `v` and no copy; the working tree is the seven files of rows 123 to 127.
- **Not looked at, on purpose:** other chats' routines and the machine's list of processes, which shows other chats' work too. Every command of this chat ran in the foreground and had ended when its turn ended; the agents' runs ended with their reports.
- Nothing was closed or deleted, because nothing was there.

### Status at the end of the session

- Suite: **1462 passed** (row 127), no expected failure, 44 test files; not run again, nothing changed. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry). No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — Fourth round in `alfred-v2-next`: the end of a slide is the stylesheet's own picture, and a second switch goes on from where the marker is (checklist §1.9 steps 7d and 7e)

The owner: "7D to frontend and the first piece of 7E to backend", read as step 7d and the first of the pieces step 7e was to be cut in; said first.

- **Size, looked at first; step 7e cut in three and its first piece decided.** Step 7d is one test: whole. Step 7e listed three cases: 7e is the second switch, 7e-i is less motion asked half way, 7e-ii is a window that ends during a slide. Written into the checklist before anything went out.
- **The lead's decision on the second switch** (design is the lead's): a slide asked for while the marker is on its way starts from where the marker is. As built in row 125 it started from the button of the tab shown before, where the marker had not arrived: a jump of the only fill in the bar (problem 178; found by reading, before anyone saw it). From where it is, the mark goes on without a break, also when the second switch goes back to the first tab. The view decides it, in `switch_tab()`; `TabMarker.slide()` keeps its contract (a slide starts at the start it is given, step 7a-ii) and the travel takes its whole time again. That is one statement of code in `ui/`, so the piece was no longer tests only; the owner had named the backend, and the backend did it.
- **One after the other**, the same two agents, by message: both steps add to `tests/test_tab_marker.py`. The frontend first this time, checked by the lead, then the backend, whose step changes code. The briefs repeated the rules, the stay-in-this-folder rule first.
- **Frontend, step 7d.** `test_at_the_end_of_a_slide_the_bar_is_the_picture_the_stylesheet_gives_with_no_motion`, one window: the reference is the bar of a panel opened on Deals while collapsed, where no marker was ever shown and no property set; a switch in the open panel with motion off (to Copilot and back to Deals) gives that picture; then, with `motion.set_enabled(True)`, the same switch: half way the bar differs (same size and format, so the difference is a real one, with the marker in sight and Deals sliding), and with the travel at its end the marker is hidden and the bar is the reference, pixel for pixel. `tests/test_tab_marker.py` 19 to 20; suite 1460. No code touched.
- **Process problem 177: the reference the lead named shared the fault.** The brief said: compare the end of a slide with the bar after the same switch with motion off. With motion off the switch still goes through the marker: `motion.start()` starts the travel and puts it at its end, so the marker is shown and hidden and the property given and taken back, in one call. A marker that stays shown, or a fill that is not handed back, is in that reference too: the agent's first version showed 0 differing pixels for the mutant with the marker left shown and passed the mutant with the hand-back gone. The agent changed the reference to a picture no slide had touched, kept the motion-off switch as a second thing compared with it, and said so first in its report. Lesson 334.
- **Its proof, on a copy, the whole suite.** The marker left shown at its end: 9 failed, the new test at its motion-off picture and eight older marker tests (rerun by the lead in that file: 9 failed, 11 passed, the new test among them). The hand-back gone: 4 failed, the three tests of step 7c-i and the new one, on the picture. The marker made with radius 0 in `build_tabs()`: nothing fails, as expected of the end picture, and the half-way assert does not notice either; noted on step 7a-iv.
- **Nothing else differed** between the pictures: no tab button has the focus, nothing is hovered, and the same tab grabbed twice differs by 0 pixels. The 1/255 of the motion survey is not seen at rest, since the marker is not what is seen there.
- **Backend, step 7e.** `ui/notch.py`, `switch_tab()`: the slide's start is `(self.tab_marker if self.tab_marker.isVisible() else self.tab_buttons[shown]).geometry()`, with the comment "a marker on its way goes on from where it is: no jump"; one statement, on three lines for the 110 columns. The geometry is read before `slide()` stops the travel, so the hide at the stop does not disturb it.
- **Its test**, `test_a_second_switch_during_a_slide_starts_from_where_the_marker_is`, two cases, on to Privacy and back to Copilot: a switch to Deals, the travel half way, the marker at neither button's place; the second switch leaves the marker where it is, the travel running from time 0 with that geometry as its start and the second tab's place as its end; at the end hidden and at that place. `tests/test_tab_marker.py` 20 to 22; suite 1462. **No existing test was changed and none failed.**
- **Its proof, on a copy, the whole suite.** The start always the old button's: 2 failed, both cases of the new test (rerun by the lead: 2 failed, 1456 passed, 4 skipped, the same two). The start always the marker's geometry, also when it is hidden: 1 failed, the first test of step 7c (a first slide must start at the old tab).
- **Proposed and not taken:** the backend's picture test "the bar right after the second switch equals the bar just before it". It does not: the checked title changes at the switch, by design; the marker's place is what must not change, and that is asserted. The frontend's "a half-way pixel at the marker's corner in the panel" is the panel's case of step 7a-iv and is written there.
- **Checked by the lead.** Both diffs read; no new line over 110 columns (`ui/notch.py` still has its seven older ones); the suite in the tree after each agent, the last: **1462 passed, 0 failed, no expected failure**, 20.5 seconds, 44 test files; 4,037 lines in `core/`, `ui/` and `main.py`. The copies are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside this folder read, listed or written, by the lead or an agent; no other chat looked at; nothing looked up; no Git command that writes; no document edited by an agent; mutants on copies only.
- **Lesson 334** (walkthrough): a reference made by the code under test fails with it.

### What is next

Information, not a promise; nothing is started before the owner says so. Open under step 7: 7a-iv, 7a-v, 7e-i, 7e-ii, 7f.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7e-i: less motion asked in the middle of a slide (tests only) | backend |
| 2 | §1.9 step 7e-ii: a window that ends during a slide (tests only) | frontend |
| 3 | §1.9 steps 7a-iv and 7a-v (one test each); step 7f (a probe) | either |
| 4 | The lead's decision on step 6e-vi; step 6b-v; then step 8 (to be looked at for size first) | the lead, either |

Waiting for the owner: a look on a real display, now also the marker's slide and whether the tab buttons keep their places with the real font; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1462 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, two new by the cut).
- Changed in this row: `ui/notch.py` (one statement in `switch_tab()`), `tests/test_tab_marker.py`; the three living documents.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — Third round in `alfred-v2-next`: the checked tab gives its fill to the marker while it travels, and a press still wins (checklist §1.9 steps 7c-i and 7b-ii)

The owner: "7CIE to frontend and 7B2 to backend.", read as steps 7c-i and 7b-ii, the first two of the list of row 125; said first.

- **Size, looked at first; both kept whole.** Step 7b-ii is one test. Step 7c-i is one connection and one short method, with three tests.
- **The lead's decision on step 7c-i, written on the step before it went out.** The step had left open which button carries `sliding` when a second switch comes during a slide. Decided: the property follows the marker's travel, not `switch_tab()`. One bound method of `ExpandedView` on `tab_marker.travel.stateChanged` gives every tab button `sliding` = (the travel is not Stopped) and (the button is checked). So the checked button carries it; a second switch needs nothing of its own (the stop inside `slide()` takes it from every button, the start gives it to the one checked now); a travel stopped on the way hands it back as its end does; with motion off `motion.start()` starts the travel and puts it at its end inside one call, so the property is given and taken back before `switch_tab()` returns. `switch_tab()` is not changed. Whether a second slide starts from where the marker is stays step 7e's. Lesson 333.
- **One after the other**, the same two agents, by message: both steps add to `tests/test_tab_marker.py`. The backend first, checked by the lead, then the frontend. The briefs repeated the rules, the stay-in-this-folder rule first.
- **Backend, step 7b-ii.** `test_a_checked_tab_that_is_held_down_shows_the_pressed_fill_while_it_slides_too`, after the test of step 7b-i and built like it: checked `#707e8c`, held down (`setDown(True)`, which does put `:pressed` on in the offscreen run) `#8f9ba6`, the parent `#607080`, three colours told apart; with `sliding` true and still held, the pressed colour; let go, the parent's alone. `tests/test_tab_marker.py` 15 to 16; suite 1456.
- **Its proof, on a copy, the whole suite.** The sliding rule widened so that it wins on a press: 1 failed, the new test (`#607080` for `#8f9ba6`); rerun by the lead, the same. The `:checked:enabled:pressed` rule out: 2 failed, the new test and `test_a_checked_button_that_is_held_still_reads_as_checked` of `tests/test_pressed_buttons.py`.
- **A note to lesson 331, from that second mutant.** With the checked-and-pressed rule out, the sliding rule beat the plain `:enabled:pressed` rule only because it stands later: the two are equally exact (one attribute and two states against two attributes and one state), and there order decides. While the third rule is there it wins over both wherever they stand, so the place still changes nothing that is seen; it would, the day that rule went.
- **Frontend, step 7c-i.** `ui/notch.py`: in `build_tabs()`, after the marker is made, `self.tab_marker.travel.stateChanged.connect(self._on_marker_travel)`; and `ExpandedView._on_marker_travel(state)`, four lines and a docstring. Six lines added, none changed.
- **Its tests**, three, at the end of `tests/test_tab_marker.py`, with two small helpers (`sliding`, the tabs whose button has the property true; `beside_the_title`, the bar's pixel 8 px into a tab's button): in the open panel with motion on, right after a switch only the new tab is sliding and its pixel is what it was before the switch, unchecked (the marker is still at the old tab); at the travel's end none is sliding and the pixel is the checked fill. A second switch half way: only the tab checked now is sliding; at the end none. With motion off: none is sliding after a switch, the new tab has the checked fill and the old one has lost it. `tests/test_tab_marker.py` 16 to 19; suite 1459. **No existing test was changed and none failed.**
- **Its proof, on a copy, the whole suite.** The `connect` out: 2 failed (the first and the second). `travelling` always true, the hand-back gone: 3 failed, all three (rerun by the lead: 3 failed, 1452 passed, 4 skipped, the same three). `and tab.isChecked()` out: 2 failed (the first and the second). The slot connected through a lambda: nothing fails, nothing is logged.
- **A window that ends while the marker travels** (asked of the frontend as a look on the copy, not a test): the five ends of `tests/test_motion.py` and no end at all, each followed by `sip.delete` and by `deleteLater`: nothing raised, nothing logged, the travel stopped and no button sliding after each end. Qt reports the travel stopped while it destroys it; the bound method is not called then, a lambda is, on a view being taken down (it happened to go through). So the bound method is held by no test yet: that is step 7e's third case, and the note is on its line now.
- **Proposed and not taken:** the backend's "the same check with a real press through the window while the panel's marker travels". A real press on a tab is a click, and a click on another tab is the second switch that step 7c-i's test and step 7e have; the stylesheet's part is held by step 7b-ii on a plain parent. No new step.
- **Checked by the lead.** Both diffs read; no new line over 110 columns (`ui/notch.py` still has its seven older ones); the suite in the tree after each agent, the last: **1459 passed, 0 failed, no expected failure**, 21.2 seconds, 44 test files; 4,035 lines in `core/`, `ui/` and `main.py`. The copies are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside this folder read, listed or written, by the lead or an agent; no other chat looked at; nothing looked up; no Git command that writes; no document edited by an agent; mutants on copies only.
- **`PREFERENCES.md`:** one sentence on the state of the motion wish added to section 8; no rule changed.
- **Lesson 333** (walkthrough): let a state follow the thing it describes, not the call that started it.

### What is next

Information, not a promise; nothing is started before the owner says so. Open under step 7: 7a-iv, 7a-v, 7d, 7e, 7f.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7d: the end is the stylesheet's own picture (tests only) | frontend |
| 2 | §1.9 step 7e: what can happen during a slide (to be cut first: three cases, and the lead's decision on where a second slide starts) | backend |
| 3 | §1.9 steps 7a-iv and 7a-v (one test each); step 7f (a probe) | either |
| 4 | The lead's decision on step 6e-vi; step 6b-v; then step 8 (to be looked at for size first) | the lead, either |

Waiting for the owner: a look on a real display, now also the marker's slide and whether the tab buttons keep their places with the real font; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1459 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, none new).
- Changed in this row: `ui/notch.py` (six lines added), `tests/test_tab_marker.py`; the three living documents; one sentence in `PREFERENCES.md`.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — Second round in `alfred-v2-next`: the marker lies under its siblings, and it slides on a tab switch, the first of step 7 that is seen (checklist §1.9 steps 7a-iii and 7c)

The owner: "Okay 7C wiring is going to go for the front end and 7A3 is going for the backend.", read as steps 7c and 7a-iii; said first.

- **Size, looked at first; step 7c cut in two and decided.** Step 7a-iii is one test: whole. Step 7c was the slide and the switch of the checked fill, two parts: 7c is the slide alone, the switch is new step 7c-i. Decided and written on the step before it went out: one marker made in `build_tabs()` after the buttons, a child of the bar and not in its layout, `QColor(*theme.HOVER_RGBA)` and radius 6 (the tab rule's); slid in `switch_tab()` where the veil is lifted, from the old button's geometry to the new one's as they are at that line. **Known and wanted until 7c-i:** the new tab's own fill is there at once, so for 200 ms the marker travels to a place already filled.
- **One after the other**, the same two agents, by message: both steps add to `tests/test_tab_marker.py`. The backend first, checked by the lead, then the frontend. The briefs repeated the rules, the stay-in-this-folder rule first.
- **Backend, step 7a-iii.** `test_on_its_way_it_lies_under_a_sibling_made_before_it_and_takes_no_click`: a button with a transparent fill and a white title, made before the marker; the marker held on its way over the whole button. The button's corner pixel is the marker's colour (seen through it), some pixel in it is not (the title, drawn over the marker), and a click sent to the parent's window at the button's centre, so that Qt finds the widget under the point, reaches the button. `tests/test_tab_marker.py` 10 to 11; suite 1451.
- **Its proof, on a copy, the whole suite each time.** `lower()` out of `slide()`: 1 failed, the new test, on the picture (rerun by the lead: the same). The transparent-for-mouse line out: none fails; the button is on top and takes the click anyway. Both out: the new test fails on the picture, and with the picture's lines taken out of the test, on the click (`[] == ['tab']`). So each of the two lines alone is enough for the click and only `lower()` is needed for the picture: the attribute is a second guard that no test can fail while the marker is lowered. New step 7a-v, its own test with the marker on top. Lesson 332.
- **Frontend, step 7c.** `ui/notch.py`: `TabMarker` on the import line; `self.tab_marker = TabMarker(bar, QColor(*theme.HOVER_RGBA), 6)` after the loop in `build_tabs()`; in `switch_tab()` the index shown before the switch is kept (`shown`) and one line under `self.tab_veil.lift()` slides the marker from `tab_buttons[shown].geometry()` to `tab_buttons[idx].geometry()`. Three lines added, one changed.
- **Its tests**, four, at the end of `tests/test_tab_marker.py` under "In the panel", with `open_panel` and `settle` of `tests/test_veil.py`: a switch in the open panel slides the marker (in sight, the travel running with the old button's place and the new one's; a child of the bar, not in its layout, before every tab button among the bar's children, so drawn first; at its end hidden and at the new place); with motion off the marker is hidden and at the new tab after each of three switches; the tab already shown slides nothing; a tab chosen while the notch is collapsed opens the panel and slides nothing. `tests/test_tab_marker.py` 11 to 15; suite 1455. **No existing test was changed and none failed.**
- **Its proof, on a copy, the whole suite.** The slide line out: 2 failed (the first test and the motion-off one; rerun by the lead: 2 failed, 1449 passed, 4 skipped, the same two). The slide without its condition: 2 failed (the already-shown and the collapsed tests). Start and end swapped: 2 failed (the first and the motion-off one).
- **Do the buttons move on a switch?** Asked of the frontend, since the checked title is weight 600. No: the four stayed at (3, 3, 129, 26), (134, 3, 128, 26), (264, 3, 129, 26), (395, 3, 128, 26) over four switches, at the slide line and after the events had settled; the bar gives each a quarter, whatever its hint. Measured with the font the tests run on, which is not the app's on a real display; the look on a real display that waits for the owner now includes this.
- **Checked by the lead.** Both diffs read; no new line over 110 columns (`ui/notch.py` has seven older ones); the suite in the tree after each agent, the last: **1455 passed, 0 failed, no expected failure**, 20.3 seconds, 44 test files; 4,028 lines in `core/`, `ui/` and `main.py`. The copies are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside this folder read, listed or written, by the lead or an agent; no other chat looked at; nothing looked up; no Git command that writes; no document edited by an agent; mutants on copies only.
- **`PREFERENCES.md`:** one sentence on the state of the motion wish added to section 8 (the marker's slide is built and not yet seen on a real display); no rule changed.
- **Lesson 332** (walkthrough): two guards for one thing; no single mutant fails.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7c-i: the checked fill off while the marker travels (the lead decides the second-switch case first) | frontend |
| 2 | §1.9 step 7b-ii: a press wins while the tab slides (one test) | backend |
| 3 | §1.9 steps 7a-iv and 7a-v (one test each) | either |
| 4 | §1.9 steps 7d to 7f; the lead's decision on step 6e-vi; step 6b-v | either, the lead |

Waiting for the owner: a look on a real display, now also the marker's slide and whether the tab buttons keep their places with the real font; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1455 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, two new).
- Changed in this row: `ui/notch.py` (three lines added, one changed), `tests/test_tab_marker.py`; the three living documents; one sentence in `PREFERENCES.md`.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — First round in `alfred-v2-next`: a sliding tab has no fill of its own, and the marker's picture (checklist §1.9 steps 7b-i and 7a-i)

The owner: "All right, 7 BI to front end and 7 AI to backend.", read as steps 7b-i and 7a-i, the first two of the list of row 123; said first.

- **Size, looked at first; step 7a-i cut in two.** Step 7b-i is one line and one test, decided on its line since row 119: whole. Step 7a-i had two parts, the marker's picture and its place among its siblings (drawn under a button, a click passes): 7a-i is the picture alone, the place is new step 7a-iii. Written into the checklist before anything went out.
- **Two agents started in this chat**, `frontend` and `backend`, the only two; each got one step. **One after the other**, in the foreground: both steps add to `tests/test_tab_marker.py`. The frontend first, checked by the lead, then the backend. The briefs carried the rules, the new one first: never out of this folder, nothing of another chat, nothing online, no Git command that writes, no document edited, mutants on a copy under `.pytest_cache/` only.
- **Frontend, step 7b-i.** `ui/theme.py` line 133, after the `:checked` rule and before the pressed one: `QPushButton[variant="tab"][sliding="true"]:checked { background-color: transparent; }`. Nothing sets the property in the app yet (step 7c), so nothing new is seen. One test, `test_a_checked_tab_that_is_sliding_has_no_fill_of_its_own`: a tab button made by `button(..., variant="tab", checkable=True)`, checked, on a parent of `#607080` under the app's stylesheet; the pixel 8 px in from its left edge, half way down (the title is in its middle third, the corner's radius is 6) is the hover fill over the parent, the same as a widget styled with `HOVER` beside it; with `theme.set_property(tab, "sliding", True)` it is the parent's colour alone; with false the fill is back; the size hint is the same in all three. `tests/test_tab_marker.py` 8 to 9; suite 1449.
- **Its proof, on a copy.** The rule taken out: the new test fails, 1 failed. Rerun by the lead on its own copy: 1 failed, 8 passed in that file. The rule written before the plain `:checked` rule: everything passes. **The place does not matter**: Qt ranks the two rules by how exact they are, and two attribute selectors beat one. The checklist's "right after the `:checked` rule" is a place for the reader, not for Qt. Lesson 331.
- **Seen by the frontend, not tested:** a press on a checked tab that is sliding still gets the pressed fill, as the decision of row 119 expected (the pressed rule is more exact still). A one-off look on the copy; new step 7b-ii, one test.
- **Backend, step 7a-i.** `test_on_its_way_it_is_its_colour_and_the_parent_beside_it_is_the_parent_s`, with the marker's own tests: the parent `#607080`, a slide from `START` to `END` set to half its duration and held; the pixel at the centre of the marker's geometry is `COLOR`, and a pixel half way between the parent's left edge and the marker, further from it than the radius, is the parent's. Both points are taken from the held marker's `geometry()`. `tests/test_tab_marker.py` 9 to 10; suite 1450.
- **Its proof, on a copy.** `painter.setBrush(self._color)` out of `TabMarker.paintEvent`: 3 failed. The brush `#ff0000`: 3 failed. `paintEvent` out altogether: 3 failed. Rerun by the lead (the brush line out): 3 failed, 7 passed in that file.
- **The step's reason was half true.** The three failures are the new test and both cases of step 7b's test, which paints the marker over two backgrounds and compares the pixel: the checklist's "step 7a proves the motion, not the picture" was true of step 7a and no longer of the suite once 7b was in. What the new test adds is the opaque colour itself and the parent left alone beside the marker. The rule of problem 173 (before a step is written on "nothing proves it", run the mutant over the whole suite) was not applied when 7a-i was kept on the list after 7b; no fault came of it, one small test did.
- **Seen by the backend, not tested:** nothing fails when the marker's corners are square (`radius` is run by no test). New step 7a-iv, one test.
- **Checked by the lead.** Both diffs read; no new line over 110 columns (`ui/theme.py` has three older ones, lines 85, 110 and 157 now); the suite in the tree after each agent, the last: **1450 passed, 0 failed, no expected failure**, 20.8 seconds, 44 test files; 4,025 lines in `core/`, `ui/` and `main.py`. The copies are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **The two new steps' reasons, run before they were written** (the rule of problem 173). On one copy, both at once: the marker painted with `drawRect`, and the sliding rule made to win on a press too. The whole suite: 1446 passed, 4 skipped (the copy's four), none failed. So no test holds the round corners (step 7a-iv) or the press during a slide (step 7b-ii).
- **Rules kept.** Nothing outside this folder read, listed or written, by the lead or an agent; no other chat looked at; nothing looked up; no Git command that writes; no document edited by an agent; mutants on copies only.
- **Lesson 331** (walkthrough): Qt ranks stylesheet rules by how exact they are before it looks at their order.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7c: the wiring, the first that is seen (to be looked at for size first: the slide and the property are two parts) | frontend |
| 2 | §1.9 step 7a-iii: the marker under a sibling button, a click passes (tests only) | backend |
| 3 | §1.9 steps 7b-ii and 7a-iv (one test each) | either |
| 4 | §1.9 steps 7d to 7f; the lead's decision on step 6e-vi; step 6b-v | either, the lead |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1450 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, three new).
- Changed in this row: `ui/theme.py` (one line), `tests/test_tab_marker.py`; the three living documents.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — New checkout set up (`alfred-v2-next`); the `alfred-v2-main` rounds are in `main`; a new rule: never out of this folder (no code changed)

A setup session in a fresh checkout, `alfred-v2-next` (origin `ashu-s1ngh/alfred_v2`), `main` at `a39ee8c`, clean working tree. No code file was edited. The owner sent one message: "All right. What we need to do first of all is check out the preferences file. Also we are going to add one more thing into it: at any cost never get out of this folder (this current directory) or try to access any other chats' data or whatever that might be. Just stay in this chat and never get out of it. Add that to preferences. We are going to follow the preferences as kind of a habit for this chat and set up the environment according to it."

- **The rules were read.** `PREFERENCES.md` (94 lines, eight sections) was read whole and applies here as written, as the habit of this chat.
- **The new rule is in `PREFERENCES.md`, section 3**, one new line with the owner's words and the day (the file is 95 lines now; no other line of it was touched). **How it is read:** no exception. Nothing outside this checkout's folder is read, listed, searched, written or run: no other project's folder, no other checkout, no home folder, no other chat's folder, history, messages, agents or tasks. A clean-up or a check for things left running looks at this chat's own tasks, routines and agents only (an earlier chat once read such a check account-wide; not any more). It holds for the lead and both agents and goes into every brief. It is wider than the line above it in section 3, which spoke of the repo root and of files; this one names other chats too.
- **What the reading leaves standing, said to the owner in the reply.** Three things without which there is no setup: the Python the `.venv` is made from is called by its one known path (`/opt/homebrew/bin/python3`), nothing listed to find it; the packages are fetched, since the owner asked for the setup; the repository's own origin is asked which commit it is at (`git ls-remote origin main`). And the lead's memory of the owner's rules, which is the app's and not a folder.
- **How the one-liner rule is read here.** Section 3 says a setup turn ends with a three-bullet list and section 4 says replies are one line. The owner asked for one line again after a setup reply that had the list, so this setup's reply is one line: the result and what is next.
- **What the two new commits contain.** `1b53258` (`git show --stat`: 6 files, 117 lines added, 13 removed) is timeline rows 115 and 116: `tests/test_motion.py`, `tests/test_veil.py`, the three living files, `PREFERENCES.md`. `a39ee8c` (8 files, 412 added, 17 removed) is rows 117 to 122: `ui/widgets.py`, `ui/theme.py`, `tests/test_veil.py`, the new `tests/test_tab_marker.py`, the three living files, `PREFERENCES.md`. Together they are the files the wrap-up entry below names. `git ls-remote origin main` gives `a39ee8c`; there is no other branch and no stash; 23 commits in all.
- **The question the wrap-up left is answered.** It saw the origin at `1b53258` and could not say whose work that was. It is the same chat's first two rows, committed by the owner in the middle of that chat (the journal in `1b53258` has rows 115 and 116 and no later one). No other chat's rows carry the numbers 115 to 122 in `main`, and the three living files did not have to be merged.
- **Rows above are left as written.** Rows 116 to 122 keep "not committed", which was true when they were written. The commits are recorded in row 123, this entry, two new rows and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-main`. No agent exists in this chat.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 123; 57 to 62 stay free.
- **Read against the code.** 44 test files; 4,024 lines in `core/`, `ui/` and `main.py`, the figures of row 122. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 265 MB and ignored. For the install `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1448 passed, 0 failed, no expected failure**, offline, 40.4 seconds (slower than row 122's 24.3 on the same suite; the machine, nothing in the tree differs). It matches row 122.
- **Rules kept.** Nothing outside this folder was read, listed or written, and no other chat was looked at. No agent was started, nothing was looked up online (the install fetched the packages), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 122, now the committed ones.
- **The walkthrough.** Its run command and counts (1448, no expected failure, 44 files) agree with the tree. One sentence was added to the ground rule "Everything stays inside the repo root", for the new rule; no new lesson.

### What is next

The order of the `alfred-v2-main` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7b-i: the rule that switches the checked fill off | frontend |
| 2 | §1.9 step 7a-i: the marker's picture and its place among its siblings (tests only; the same test file as 7b-i, so one after the other) | backend |
| 3 | §1.9 step 7c: the wiring, the first of step 7 that is seen (to be looked at for size first) | frontend |
| 4 | §1.9 steps 7d to 7f; the lead's decision on 6e-vi; step 6b-v | either, the lead |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1448 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `PREFERENCES.md` (one new line, section 3), the journal (this row and entry, Appendix A), one paragraph in the checklist and one sentence in the walkthrough. No code, no test.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-30 — The `alfred-v2-main` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "All right let's start wrapping up the chat. Also if there is any promise left unfulfilled, then just fulfill them."

- **Promises.** None was open. What the lead said it would do was done in the turn or the round it belonged to: each task looked at for size before it went out (steps 6b-i, 7 and 7b cut, the others kept whole), each decision written into the checklist first, each agent's work checked and its proof rerun before it was recorded, the documents written with each round. The "Next" lists at the end of each reply are information, by the owner's own rule, and were not started.
- **Nothing is running** (row 121, asked of the tools again here): no routine on the account, no background task or monitor, the two agents ended and idle, no pytest alive, no stash, no branch besides `main`. One short pytest run was seen on the machine after this chat's last run had ended (`-B -X dev -W error`, a command no test or brief of this repo uses) and was gone three seconds later: another checkout's, left alone.
- **Checked at the end.** The suite once more: **1448 passed, 0 failed, no expected failure**, 24.3 seconds; 44 test files. The file table of the checklist's §3 against what pytest collects, file by file: 44 rows, the sum 1448, no difference. The walkthrough's table of test files: 44 rows. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. 4,024 lines in `core/`, `ui/` and `main.py` (3,984 at row 115). One thing was behind: the sentence on the state of the motion wish in `PREFERENCES.md` section 8 stopped at step 7a; one sentence was added after it, the earlier ones left as written.
- **What this chat did (rows 115 to 121).** Set up the checkout. Four rounds, one small step for each agent in each, the steps named by the owner. Motion, the veil: the backward branch of the less-motion loop has its test (6e-v); a parent resized while hidden came back under a veil of its old size, found by a test (6b-i, problem 174) and cured in the next round by one expression (6b-iv, problem 175); a parent deleted in the middle of a lift raises nothing (6e-iv); the Tab test holds its fade (6b-iii). Motion, the tab marker: step 7 cut in seven with its design; the marker widget built and proven alone (7a, 7a-ii); its colour in the theme as numbers, the alpha read off Qt (7b). One round was cut off by a model error and taken up again with nothing lost (row 119). The suite went from 1436 to 1448.
- **Nothing new is seen in the app yet.** The marker is used nowhere until step 7c. No known fault is left in the motion code.
- **Not committed, and the commit is the owner's.** On top of `4d7e484`: 8 files modified and 1 new. Code: `ui/widgets.py` (the veil's filter, `TabMarker`), `ui/theme.py` (`HOVER_RGBA`). Tests: `tests/test_motion.py`, `tests/test_veil.py`, new `tests/test_tab_marker.py`. Documents: the three living files and `PREFERENCES.md` (status sentences in section 8 only; no rule changed).
- **The origin has moved, and this checkout has not followed it.** `git ls-remote origin main` gives `1b53258` now; at the setup it gave `4d7e484`, which is still this checkout's `HEAD`. Nothing was fetched (a fetch writes Git's records, and Git is the owner's), so what `1b53258` holds is not known here. If it is another chat's work, its journal rows may carry the same numbers as this chat's (115 to 122), and the three living files will not merge by themselves: to be looked at before this work is committed.
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored). The copies and snapshots the proofs ran on are deleted; the entries of rows 116 to 119 say in words what each proof was. The two agents exist in this chat only.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 7b-i: the rule that switches the checked fill off | frontend | One line in `ui/theme.py` and one test; the selector is decided on its line |
| 2 | §1.9 step 7a-i: the marker's picture and its place among its siblings | backend | Tests only; the same test file as step 7b-i, so one after the other |
| 3 | §1.9 step 7c: the wiring | frontend | The first of step 7 that is seen; to be looked at for size again first |
| 4 | §1.9 steps 7d, 7e, 7f | either | The proofs of the marker in the app; 7e needs the lead's decision on a second switch first |
| 5 | §1.9 step 6e-vi (the lead's decision, then a test); step 6b-v (one word) | the lead, either | Small, none urgent |
| 6 | §1.9 step 5g-iii; steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- A look at what the origin's `1b53258` is, then the commit of rows 115 to 122 and a push, so that the next checkout has this work.
- A look on a real display: the tab switch under its veil, the lit pill at a real `show()`, the held buttons; a real Mac with "Reduce motion" switched on in the middle of a tab switch.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- The commit of `alfred-next` (rows 57 to 62 are still not in this checkout's `main`).

### Status at the end of the session

- Suite: **1448 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry), one paragraph in the checklist and one sentence in `PREFERENCES.md`. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-30 — Checked for anything left running: nothing of this chat, nothing to close (no code changed)

The owner: "Alright make sure nothing is running in the background, like the automations and all."

- **Routines (automations):** none, asked for the whole account, not only this chat. This chat never made one.
- **Background tasks and monitors of this chat:** none.
- **Agents:** the two of this chat, `backend` and `frontend`, have both ended; neither has work.
- **Processes:** no pytest alive on the machine. Two things name this folder and both are the chat itself: the chat's own program, and the terminal command that started it (with the helper that keeps the Mac awake while it runs). They are not background work of the project and were left alone; closing them would close the chat.
- **In the repo:** `.pytest_cache/` holds only `tmp` and pytest's own folder; no copy or snapshot is left; no stash, one branch.
- Nothing was closed or deleted, because nothing was there. The suite was not run again (row 120 stands: 1448 passed).

### Status at the end of the session

- Suite: **1448 passed** (row 120), no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry). No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-30 — The suite run once more at the owner's word (no code changed)

The owner: "All right run the tests one final time and give me the results that we are getting out of it."

- **The run.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, with the scratch home inside the repo, once, in the foreground: **1448 passed, 0 failed, 0 skipped, no expected failure**, 20.0 seconds, offline, 44 test files.
- **Against the setup of row 115:** 1436 then, 12 more now, all from this chat's four rounds: step 6e-v 1, step 6b-i 1, step 6e-iv 2, step 7a 5, step 7a-ii 1, step 7b 2. The one expected failure of row 116 (problem 174) passes since row 117.
- Nothing was changed, nothing is running, and no agent was given work.

### Status at the end of the session

- Suite: **1448 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry). No code, no test, no rule.
- Not committed: 8 files modified and the new `tests/test_tab_marker.py`, on top of `4d7e484`.

## 2026-11-29 and 2026-11-30 — Fourth round in `alfred-v2-main`: a slide during a slide starts again, and the marker's fill as numbers; a round cut off and taken up again (checklist §1.9 steps 7a-ii and 7b)

The owner: "7A, 2 for backend and 7B for frontend", read as steps 7a-ii and 7b, the first two of the list of row 118; said first. Later, after the break below: "Continue".

- **Size, looked at first; step 7b cut in two and decided.** Step 7a-ii is one test: whole. Step 7b named the numbers and the rule, two parts: 7b is the numbers alone, the rule is new step 7b-i. Both decisions were written into the checklist before anything went out. On 7b: the string `HOVER` is not rewritten (nine rules use `$hover`; a rewrite could move every hover fill by 1/255), and the alpha is to be read off a run, since 0.1 of 255 is 25.5. On 7b-i: the property is on the tab button, not on the bar (`QPushButton[variant="tab"][sliding="true"]:checked { background-color: transparent; }`): one widget to restyle where the bar would need four; only the fill is named, so the title keeps its colour and weight and nothing changes size; the pressed rule is more specific and still answers a press at once.
- **One after the other**, the same two agents, by message: both steps add tests to `tests/test_tab_marker.py`. The backend first, checked by the lead, then the frontend from a fresh snapshot.
- **Backend, step 7a-ii.** `test_a_slide_during_a_slide_starts_again_at_its_own_start`: slide from `START` to `END`, half way, slide back from `END` to `START`; the marker is in sight at `END`, the travel Running at time 0 with the new end value, and at its end the marker is at `START` and hidden. `tests/test_tab_marker.py` 5 to 6; suite 1446. On a copy with `self.travel.stop()` out of `slide()`: 1 failed, 5 passed, at `marker.geometry() == END`; the marker stood at (15, 4, 62, 30), the travel going on from time 100 with the new values. Rerun by the lead: the same.
- **The round was cut off here.** The frontend's turn did not run: a model error of the chat's (the saved key could not run the model), twice, before the agent had read its brief. Checked at the owner's "Continue", on 2026-11-30: the tree was as the backend had left it (`ui/` and `tests/test_tab_marker.py` the same as the lead's snapshot), the suite 1446 passed, nothing running, nothing half written. The brief was sent again.
- **Frontend, step 7b.** `HOVER_RGBA = (255, 255, 255, 25)` in `ui/theme.py`, the line after `HOVER`, which is untouched. Qt's stylesheet reads the 0.1 as 25: a widget styled with `HOVER` gives `#262629` on `#0e0e12` and `#707e8c` on `#607080`, and so does alpha 25 painted over them. One test, two cases, `test_the_hover_fill_is_the_same_in_the_stylesheet_and_as_numbers` on those two parent colours: the centre pixel under the styled widget is the centre pixel under a `TabMarker` of radius 0 held over the whole parent, and the string is the first three numbers and `0.1`. `tests/test_tab_marker.py` 6 to 8; suite 1448.
- **Its proof, on a copy.** Alpha 26 fails both cases (`#27272a`, `#707f8d`); alpha 24 fails both (`#252528`, `#6f7d8c`). Rerun by the lead: 2 failed, 6 passed, each. A grey parent such as `#404040` cannot tell 25 from 26, which is why there are two colours and neither is grey.
- **Process problem 176: a mutant that was not run.** The agent's first run of alpha 24 passed: the mutated `theme.py` had the same size as the one before it and was written within the same second, so Python took the bytecode it had cached for the old file. Seen because a mutant that had to fail did not; rerun with `PYTHONDONTWRITEBYTECODE=1`. From here the briefs and the lead's own runs on copies set that variable. Lesson 329.
- **Seen, not of this round, nothing done:** `ui/theme.py` has three stylesheet lines over 110 columns (lines 85, 110, 156 now), all in `4d7e484` already; the line added here is 104 columns.
- **Checked by the lead.** Both diffs read; no new line over 110 columns; the suite in the tree: **1448 passed, 0 failed, no expected failure**, 20.3 seconds, 44 test files; 4,024 lines in `core/`, `ui/` and `main.py`. The copies and the snapshot are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside the repo read or written, nothing looked up, no Git command that writes, no document edited by an agent, mutants on copies only.
- **Lessons 329 and 330** (walkthrough): a mutant of the same size in the same second; a colour compared through its alpha needs two backgrounds.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7b-i: the rule that switches the checked fill off (`ui/theme.py`, one line, decided; one test) | frontend |
| 2 | §1.9 step 7a-i: the marker's picture and its place among its siblings (tests; `tests/test_tab_marker.py`, so one after the other) | backend |
| 3 | §1.9 step 7c: the wiring, the first that is seen | frontend |
| 4 | §1.9 steps 7d to 7f; the lead's decision on step 6e-vi; step 6b-v | either, the lead |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1448 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, one new).
- Changed in this row: `ui/theme.py` (one line), `tests/test_tab_marker.py`; the three living documents.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Third round in `alfred-v2-main`: step 7 cut in seven and the marker itself built, and the Tab test holds its fade (checklist §1.9 steps 7a and 6b-iii)

The owner: "Okay 6B34 backend and do whatever you said for the frontend." "6B34" was read as step 6b-iii, the backend's line of the list of row 117; "whatever you said for the frontend" as that list's step 7, "to be looked at for size and cut first". Both readings were said before anything went out.

- **Step 7 cut in seven, by the lead, written into the checklist first.** "The marker of the active tab slides to the new tab button" is a widget, a stylesheet rule, the wiring and four kinds of proof, as step 6 was. The steps: 7a the widget alone; 7a-i its picture and its place among its siblings (tests); 7b the fill as numbers and the rule that switches the checked fill off (the lead decides the selector first); 7c the wiring, the first that is seen; 7d the end is the stylesheet's own picture (tests); 7e what can happen during a slide (tests; the lead decides the second switch first); 7f the bar resized or hidden during a slide (a probe first). Only 7a went out.
- **The design, the lead's (design is delegated).** The marker is a painted child of the tab bar that lies under the tab buttons: their fill is transparent but for the checked one, so the titles are drawn over the marker and it takes no click. It moves by its `geometry` over `STANDARD` on `SETTLE`. While it moves the checked button's fill is switched off by one stylesheet rule; at the end the marker hides and the rule's fill is back. Reason: the survey measured that a painted rounded rect differs from the rule's by 1/255 in 3162 pixels, so the marker may never be what is seen at rest, and the owner's rule is that every animation ends in today's layout. Turned down: animating the buttons' own stylesheet (a restyle per frame), and a marker that stays as the checked fill (the 1/255).
- **Side by side**, the same two agents, by message: the backend in `tests/test_veil.py`, the frontend in `ui/widgets.py` and a new test file. Since `ui/widgets.py` could be half written at any moment, the backend ran its full suite on its copy of the lead's snapshot, not in the tree.
- **Backend, step 6b-iii.** `test_tab_moves_the_focus_as_with_no_veil`: `veil.fade.pause()` after its `lift()`, and the end asks for the fade paused as well as the veil in sight; a `PAUSED` constant beside `RUNNING, STOPPED`. Three lines; `tests/test_veil.py` still 18, three runs in a row. On its copy: the whole suite passes (1436 passed, 4 skipped), and a veil given `StrongFocus` fails that test alone (1 failed, 17 passed). Rerun by the lead: the same.
- **Frontend, step 7a.** `TabMarker(parent, color, radius)` in `ui/widgets.py`, right after `Veil` and written like it, 36 lines: hidden until it slides; transparent for the mouse; `travel`, a `QPropertyAnimation` on its `geometry` with `motion.STANDARD` and `motion.SETTLE`; `slide(start, end)` stops a running travel, puts the marker at `start`, lowers it under its siblings, shows it and starts the travel through `motion.start()`; hidden whenever its travel is Stopped (`stateChanged`, a bound method: lessons 320 and 327); painted as an antialiased rounded rect. `QRect` joins the file's import. Nothing in `ui/notch.py` or `ui/theme.py` uses it: **nothing is seen yet**.
- **Its tests**, new `tests/test_tab_marker.py`, five, on a plain parent, the travel stepped and never waited for: hidden until it slides; a slide shows it at the start and takes it to the end (in sight and strictly between half way, by x and by width; at the end at `end` and hidden); with motion off a slide is over at once (hidden, at `end`, the travel Stopped and found under the parent, as a window's shutdown finds it); the duration and curve are the table's; a travel stopped half way leaves it hidden.
- **Proofs on copies**, by the agent and again by the lead: the state slot's connection taken out fails three tests (the slide, motion off, stopped half way); `motion.start(self.travel)` made `self.travel.start()` fails the motion-off test.
- **Found: one line no test guards.** With `self.travel.stop()` taken out of `slide()` all five pass (the agent's extra mutant, rerun by the lead: 5 passed). The line is what makes a slide during a slide start again. New step 7a-ii, one test; not built in this round, by the owner's rule of one small step.
- **A proposal of the backend's, written down, not done:** the click test still spells `QAbstractAnimation.State.Paused` where the new `PAUSED` would do (new step 6b-v, tests only, one word).
- **Checked by the lead.** Both diffs read; no line over 110 columns; the suite in the tree: **1445 passed, 0 failed, no expected failure**, 20.0 seconds, **44 test files**; 4,023 lines in `core/`, `ui/` and `main.py` (3,985 after row 117). The copies and the snapshot are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside the repo read or written, nothing looked up, no Git command that writes, no document edited by an agent, mutants on copies only.
- **Lesson 328** (walkthrough): ask of every line of a new piece which test fails without it.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 7a-ii: a slide during a slide starts again (one test, `tests/test_tab_marker.py`) | backend |
| 2 | §1.9 step 7b: the fill as numbers and the rule that switches the checked fill off (`ui/theme.py`; the lead decides the selector first) | frontend |
| 3 | §1.9 step 7a-i (the marker's picture and place, tests), then step 7c, the wiring: the first that is seen | either, then frontend |
| 4 | §1.9 steps 7d to 7f; the lead's decision on step 6e-vi; step 6b-v | either, the lead |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1445 passed**, no expected failure, 44 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, nine new).
- Changed in this row: `ui/widgets.py`, `tests/test_veil.py`, new `tests/test_tab_marker.py`; the three living documents; one sentence in `PREFERENCES.md` section 8.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Second round in `alfred-v2-main`: the veil follows a parent resized out of sight, and a parent deleted in the middle of a lift raises nothing (checklist §1.9 steps 6b-iv and 6e-iv)

The owner: "Okay, step 6B4 for frontend and 6E4 for backend. If we were interrupted somewhere in the last turn, then continue them. If the task gets a little too big, then just split it into multiple small ones and add them to to-do. You already know what to do." "6B4" and "6E4" were read as steps 6b-iv and 6e-iv, the first two of the list of row 116, and the reading was said first. Nothing had been interrupted: row 116 was whole, the tree as it left it (the suite run before anything went out: 1437 passed, 1 expected failure).

- **Size, looked at first.** Step 6b-iv is one line and one mark, its change decided in row 116: whole. Step 6e-iv is one test: whole. Neither was cut. Both edit `tests/test_veil.py`, so the two agents of this chat (the same two, by message) worked **one after the other**: the frontend first, checked by the lead, then the backend from a fresh snapshot.
- **Frontend, step 6b-iv: problem 174 is fixed (problem 175).** `ui/widgets.py`, `Veil.eventFilter`: `self.isVisible()` is `not self.isHidden()`, with one line of comment that says why. `tests/test_veil.py`: the `xfail` mark of the test of step 6b-i is deleted, nothing else. The suite went from 1437 passed and 1 expected failure to 1438 passed.
- **Its proof, on a copy.** The old line with the unmarked test: `tests/test_veil.py` 1 failed, 15 passed, that test alone, the veil (0, 0, 60, 40) under a parent of (0, 0, 90, 70). Rerun by the lead on its own copy: the same.
- **Backend, step 6e-iv.** `test_a_parent_deleted_during_a_lift_takes_the_veil_and_its_running_fade_and_nothing_is_raised`, two cases: `sip.delete()`, and `deleteLater()` with the deferred deletes sent (no event loop runs in a test, so they are sent by hand). Lift, the fade stepped half way and Running, the parent deleted; then the parent, the veil and the fade are all deleted, no exception was captured (`qtbot.captureExceptions()`, which also sees one raised in a slot) and nothing new is in Qt's log. `tests/test_veil.py` 16 to 18; the suite 1438 to 1440, three runs in a row by the agent.
- **The test has its own parent.** With the fixture's parent, pytest-qt's teardown called `close()` on a deleted widget, raised `RuntimeError` and broke the next test's set-up; the test builds a `Parent()` that pytest-qt does not know. The fixture is unchanged.
- **What the copy showed, and what the test guards.** A slot made to touch the parent did not fail the test: during both deletions `_on_fade_state` is not called at all. Yet Qt does emit `stateChanged(Stopped)` then: a plain function connected in the test and raising failed both cases. The slot is spared because it is connected as a bound method of the veil, a connection that goes with its receiver. With the connection made a lambda (`connect(lambda state: self._on_fade_state(state))`) the slot ran on the deleted veil and both cases failed; five older tests of the file errored at teardown besides. Rerun by the lead on its own copy: 2 failed, 16 passed, 5 errors. So the step's "which deletion it could not make fail" has this answer: no change of the slot's body fails it, by either deletion; a change of the connection does.
- **Checked by the lead.** Both diffs read; no line over 110 columns; the suite in the tree: **1440 passed, 0 failed, no expected failure**, 21.2 seconds, 43 test files. The copies and both snapshots are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside the repo read or written, nothing looked up, no Git command that writes, no document edited by an agent, mutants on copies only.
- **No known fault is left in the motion code.** Lesson 327 (walkthrough): a slot that is a bound method goes with its object.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6b-iii: the plain-parent Tab test holds its fade (tests only, `tests/test_veil.py`) | backend |
| 2 | §1.9 step 6e-vi: an animation paused when less motion is asked | the lead's decision first, then one test |
| 3 | §1.9 step 7: the marker that slides to the new tab (to be looked at for size and cut first) | frontend |
| 4 | §1.9 step 5g-iii and the older lines of the list of row 114 | either |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1440 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done).
- Changed in this row: `ui/widgets.py`, `tests/test_veil.py`; the three living documents; one sentence in `PREFERENCES.md` section 8.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Two agents started in `alfred-v2-main`, one small step each, tests only: the backward branch has its test, and a parent resized out of sight comes back under a veil of the old size (checklist §1.9 steps 6e-v and 6b-i)

The owner: "Okay set up the environment and assign step 6 EV to backend and 6 BI to frontend." The environment was the one of row 115 (nothing to set up again; said in the reply). "6 EV" and "6 BI" were read as steps 6e-v and 6b-i, the first two of the list of row 115, and that reading was said before anything went out.

- **Size, looked at first.** Step 6e-v is one test: given whole. Step 6b-i named a test and a change of `ui/widgets.py`, two parts, so it was cut before it went out: 6b-i is the test alone, and the cure, if the test fails, is new step 6b-iv. Written into the checklist first, and told to the owner.
- **Two new agents for this chat**, `backend` and `frontend`, started once, in the foreground, side by side: the steps are in different files (`tests/test_motion.py`, `tests/test_veil.py`). Each got the owner's rules in its brief (inside the repo, offline, no document, no Git command that writes, mutants on a copy made from the lead's snapshot `.pytest_cache/base-round1`).
- **Backend, step 6e-v.** `test_when_the_system_asks_for_less_an_animation_the_window_does_not_know_is_at_its_end` is now two cases, `(FORWARD, TO)` and `(BACKWARD, FROM)`: 5 lines added, 2 removed, no new function; `tests/test_motion.py` 57 to 58. The direction is set before `start()`: an animation that runs backward then starts at its last moment, where one turned round after `start()` at time 0 would be over at once. Stepped half way it is Running and between the two values in both cases, and after `system.change(REDUCED)` it is Stopped at its end: `TO` forward, `FROM` backward.
- **Its proof, on a copy.** With the direction ignored in `_on_motion_change()` (always `totalDuration()`), `tests/test_motion.py` gives 1 failed, 57 passed: the backward case alone, the animation still Running after the change. Rerun by the lead on its own copy: the same.
- **Frontend, step 6b-i: a fault (problem 174).** `test_a_parent_hidden_and_resized_during_a_lift_is_covered_to_its_new_size_when_shown_again`, on the plain parent, with the fade held: lift, hide the parent, resize it to 90 by 70, show it. While the parent is hidden the veil is out of sight but not hidden itself, and its fade is not Stopped. After `show()` the veil is in sight and still lifting, and its geometry is (0, 0, 60, 40) under a parent of (0, 0, 90, 70). Kept as **one strict expected failure** whose reason names step 6b-iv; `tests/test_veil.py` 15 to 16. `ui/widgets.py` was not touched.
- **Why.** Qt tells a hidden widget of its new size only when it is shown, and it does so before the widget and its children count as visible. At that moment `Veil.eventFilter` asks `self.isVisible()`, which is false for a child whose parent is not yet in sight, so the resize is let pass.
- **The cure, decided by the lead, not built (step 6b-iv).** In `Veil.eventFilter`, `self.isVisible()` becomes `not self.isHidden()`: `isHidden()` is true only of a veil that was hidden itself (before a lift, after its fade stopped) and false of one that is out of sight with its parent. On the agent's copy and again on the lead's: with that line the new test passes (as an unexpected pass under its mark, and without it under `--runxfail`), and the copy's whole suite gives 1434 passed and 4 skipped (the four that need the documents and Git, which a copy has not). The agent also showed that the condition dropped altogether fails `test_a_hidden_veil_leaves_its_parent_s_resize_alone`, so the cure may not be wider than this.
- **Can it be seen in the app? The agent's reading, not checked by the lead.** A tab switched, the panel collapsed and opened again inside the 200 ms: reachable. On its copy a throwaway test showed the veil come back at 558 by 288 over a tab area of 401 by 22, so larger than what it covers, clipped by its parent, and put right by the next resize. Harmless as far as that goes; the one line is still the right answer, since a veil smaller than its tab would show the new tab at its edge.
- **Checked by the lead.** Both diffs read; no line over 110 columns; the suite in the tree: **1437 passed, 1 strict expected failure, 0 failed**, 21.5 seconds, 1438 collected, 43 test files. Both proofs rerun on one copy of the snapshot. The copies and the snapshot are deleted; `.pytest_cache/tmp` is kept. Nothing is running; both agents have ended and are idle.
- **Rules kept.** Nothing outside the repo read or written, nothing looked up, no Git command that writes, no document edited by an agent. One slip of the lead's, said here: a first attempt at the checklist edit called `python3` from the path, not the `.venv` one; it ran an empty script, wrote nothing and was done again with `.venv/bin/python`.
- **Lesson 326** (walkthrough): "in sight" and "not hidden" are two questions.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6b-iv: the cure of problem 174, one line in `Veil.eventFilter`, and the mark comes off | frontend |
| 2 | §1.9 step 6e-iv: a parent deleted in the middle of a lift raises nothing (tests only; `tests/test_veil.py`, so after step 6b-iv or one after the other) | backend |
| 3 | §1.9 step 6b-iii (tests only), then the lead's decision on step 6e-vi | either, the lead |
| 4 | §1.9 step 7: the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1437 passed, 1 strict expected failure** (problem 174, step 6b-iv), 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, one new).
- Changed in this row: `tests/test_motion.py`, `tests/test_veil.py`; the three living documents; one sentence in `PREFERENCES.md` section 8. No code of the app.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — New checkout set up (`alfred-v2-main`); the `alfred-v2-dev` rounds are in `main` (no code changed)

A setup session in a fresh checkout, `alfred-v2-main` (origin `ashu-s1ngh/alfred_v2`), `main` at `4d7e484`, clean working tree. No code file was edited. The owner sent one message: "We have updated the repository. Check out the preferences one, like the Markdown file, and we are going to use it as a habit. Set up the environment based on that preferences.md file."

- **The rules were read, not restated.** `PREFERENCES.md` (94 lines, eight sections) was read whole and applies here as written, as the habit of this chat. Nothing in it was edited: no rule was given or changed.
- **How the one-liner rule is read here.** Section 4 gives it for the `alfred-v2-dev` chat ("it stands in this chat until the owner says otherwise"), and section 3 says a setup turn ends with a three-bullet next-steps list only. This setup's reply is one line of result and that list; from the next turn on the replies are one-liners, as the owner last asked, until they say otherwise.
- **What `4d7e484` contains.** Timeline rows 107 to 114, the whole working tree of `alfred-v2-dev` (`git show --stat 4d7e484`: 9 files, 442 lines added, 20 removed): `ui/notch.py`, `ui/widgets.py`, `tests/test_motion.py`, `tests/test_panel_keyboard.py`, `tests/test_veil.py`, the three living files and `PREFERENCES.md`, the list of the wrap-up entry file for file. `git ls-remote origin main` gives the same commit; there is no other branch and no stash; 21 commits in all.
- **Rows above are left as written.** Rows 108 to 114 keep "not committed", which was true when they were written. The commit is recorded in row 115, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-dev`. No agent exists in this chat.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 115; 57 to 62 stay free.
- **Read against the code.** 43 test files; 3,984 lines in `core/`, `ui/` and `main.py`, the figures of row 114. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root, made with `/opt/homebrew/bin/python3` called by its path, nothing listed to find it (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. For the install `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1436 passed, 0 failed, no expected failure**, offline, 25.2 seconds. It matches row 114.
- **Rules kept.** Nothing outside the repo was read or written. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 114, now the committed ones.
- **The walkthrough was read where it counts and not changed.** Its run command and counts (1436, no expected failure, 43 files) agree with the tree; no new lesson.

### What is next

The order of the `alfred-v2-dev` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-v: less motion asked while an animation runs backward (tests only) | backend |
| 2 | §1.9 step 6b-i: a parent hidden during a lift (tests only) | frontend |
| 3 | §1.9 steps 6e-iv and 6b-iii (tests only), then the lead's decision on 6e-vi | either, the lead |
| 4 | §1.9 step 7: the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1436 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-29 — The `alfred-v2-dev` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "All right, any promises left hanging? If yes then just fulfill them because I don't want anything left hanging. Also let's wrap up the chat for now."

- **Promises.** None was open. What the lead said it would do was done in the turn it was said or in the round it belonged to: look at each task for size before it went out (6d-i cut in two, the others kept whole with the reason), check each agent's work and rerun its proof before it was recorded, write the documents with each round. The "Next" lists at the end of each reply are information, by the owner's own rule, and were not started.
- **Nothing is running** (row 113, asked of the tools again here): no routine, no background task or monitor, the two agents finished and idle, no pytest of this repo alive, no stash, no branch besides `main`.
- **Checked at the end.** The suite once more: **1436 passed, 0 failed, no expected failure**, 20.9 seconds; 43 test files. The file table of the checklist's §3 against what pytest collects, file by file: 43 rows, the sum 1436, no difference. The walkthrough's table of test files: 43 rows, none missing; its count is 1436. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. 3,984 lines in `core/`, `ui/` and `main.py` (3,976 at row 107). One thing was behind the code: the sentence on the state of the motion wish in `PREFERENCES.md` section 8 still said the tests of steps 6d and 6e were open; one sentence was added after it, the earlier ones left as written.
- **What this chat did (rows 107 to 113).** Set up the checkout. Four rounds, one small step for each agent in each. Motion: a veil whose fade is stopped hides, so a window that ends in the middle of a lift keeps no veil (6e-ii, problem 168 fixed); less motion asked in the middle of a lift left the veil clearing, found by a test (6e-i, problem 170) and cured in the next round by a loop that finds what moves (6e-iii), after which the call it made needless came out (6e-vii). Tests of the veil in the app: a click at a button and a click beside the controls during a lift (6d-i, 6d-iii), the focus at the lift (6d-ii), the plain-parent click test made to hold its fade (6b-ii). One step's reason was found untrue and corrected (problem 173). A rule was given: replies are one-liners (row 112). The suite went from 1423 and 5 expected failures to 1436 and none.
- **No known fault is left in the motion code.**
- **Not committed, and the commit is the owner's.** On top of `ba60a99`, 9 files modified, none new. Code: `ui/notch.py`, `ui/widgets.py`. Tests: `tests/test_motion.py`, `tests/test_panel_keyboard.py`, `tests/test_veil.py`. Documents: the three living files and `PREFERENCES.md` (the one-liner rule in section 4, one sentence in section 8).
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored). The copies and snapshots the proofs ran on are deleted; the entries of rows 108 to 111 say in words what each proof was. The two agents exist in this chat only.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 6e-v: less motion asked while an animation runs backward | backend | Tests only; the one branch of the new loop that no test runs |
| 2 | §1.9 step 6b-i: a parent hidden during a lift | frontend | Tests only; the oldest open guard of the veil |
| 3 | §1.9 steps 6e-iv (a parent deleted during a lift), 6b-iii (the Tab test holds its fade) | either | Tests only, small |
| 4 | §1.9 step 6e-vi: an animation paused when less motion is asked | the lead, then a test | A decision first; nothing in the app pauses one |
| 5 | §1.9 step 7: the marker that slides to the new tab | frontend | The next animation; to be looked at for size first |
| 6 | §1.9 step 5g-iii; steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- The commit of rows 107 to 114, and a push, so that the next checkout has this work.
- A look on a real display: the tab switch under its veil, the lit pill at a real `show()`, the held buttons; a real Mac with "Reduce motion" switched on in the middle of a tab switch.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- The commit of `alfred-next` (rows 57 to 62 are still not in `main`).

### Status at the end of the session

- Suite: **1436 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry), one paragraph in the checklist and one sentence in `PREFERENCES.md`. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-29 — Checked for anything left running: nothing of this chat, nothing to close (no code changed)

The owner: "Check and see if there is any automation, background task, cron job, scheduled task, or whatever it is that is running in the background. I don't want anything in the background. Just close them or delete them."

- **Asked of the tools, not assumed.** Routines: none in this chat and none in the account. Background tasks and monitors of this chat: none. The two agents (`frontend`, `backend`) are finished and idle. No stash; `.pytest_cache/` holds only `tmp` and pytest's own `v`, no copy and no snapshot.
- **Processes.** No process runs in this repo. Short pytest runs came and went on the machine during the check (three seen, each a few seconds old); the working folder of the one that could be asked was not this repo, so they are another checkout's chat at work. Only whether the folder was this repo was looked at, not the folder itself; they were not touched.
- **Nothing was closed or deleted, because nothing was there.** No routine or monitor was ever made in this chat.

### Status at the end of the session

- Suite: **1436 passed** (row 112), not run again. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal. No code, no test, no rule.
- Not committed. Nothing is running in the background and nothing is scheduled.

## 2026-11-29 — The suite run at the owner's word, and a new rule: replies are one-liners (no code changed)

The owner: "All right let's check the tests for now and keep your responses to one-liners only."

- **The suite.** Run once by the lead, the usual command: **1436 passed, 0 failed, no expected failure**, 27.3 seconds, 43 test files. Nothing was changed between row 111 and this run.
- **The rule.** Written into `PREFERENCES.md` section 4 with its date and how it is read: a reply is one line, the result and what is next in the same line; it stands in this chat until the owner says otherwise. The rule of a closing "Next" section is kept inside that line.
- **No agent was given work**; nothing is running in the background and nothing is scheduled.

### What is next

Unchanged from the entry below; information, not a promise: §1.9 step 6e-v (backend), step 6b-i (frontend).

### Status at the end of the session

- Suite: **1436 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: `PREFERENCES.md` (one rule) and the journal. No code, no test.
- Not committed.

## 2026-11-29 — Fourth round in `alfred-v2-dev`, tests only: a click test that can no longer pass without its veil, the focus at the lift, and a step whose reason was not true (checklist §1.9 steps 6b-ii and 6d-ii)

The owner: "All right. Step 6B2 is going for backend and 6D2 is going for front end." Steps 6b-ii and 6d-ii, the two of the "Next" list of the reply before. The same two agents, by message, side by side; the round was written when both reports were in and checked. The tasks were named to the owner before they went out.

- **Size, looked at first: both kept whole.** One existing test changed by a line; one new test.
- **Both agents copied from the lead's snapshot** (`.pytest_cache/base-round4`, removed after).
- **Backend, step 6b-ii.** `test_a_click_under_a_lifting_veil_reaches_the_button_beneath` in `tests/test_veil.py` (223 to 224 lines, 15 tests as before): `veil.fade.pause()` after the lift, and the last assertion also asks for the veil in sight with its fade paused. Three runs of the file alike.
- **Proof on a copy, by the agent; the first rerun by the lead:** the veil without `WA_TransparentForMouseEvents` fails it. What the change is for: with the fade played to its end just before the click, the old version passes with the veil gone and the new one fails at `veil.isVisible()`. A first try showed nothing and was said: with the fade's duration 0 both versions fail at the precondition.
- **Found beside it:** the Tab test below lets its fade run too; it cannot pass without the veil, only fail on a slow machine. New step 6b-iii.
- **Frontend, step 6d-ii.** `test_space_on_a_tab_button_leaves_the_focus_on_it_with_the_veil_lifting_as_with_motion_off` in `tests/test_panel_keyboard.py` (384 to 405 lines, 55 to 57 tests), two cases, motion off and the veil lifting: the capped panel, the focus on the Deals tab button with Live copilot shown, Space; the tab is Deals and the focus is that button, in the lifting case with the veil in sight and its fade held half way. Capped, because only there does `switch_tab()` ask where the focus is. The button keeps the focus because the stack hands on only the focus of a control in the tab that goes, and the tab bar is outside the stack. A mark cannot ask for `motion_on` in one case only, so the test takes its fixtures by `request.getfixturevalue`, `motion_on` before the window. Both cases passed at once: no fault.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** `lift()` calling `self.setFocus()` after `show()` fails both cases. The brief had said the motion-off case would pass; it does not, and rightly: with motion off the veil takes the focus and is hidden in the same call, and Qt moves the focus on to another button. The test bites in both.
- **The step's reason was not true (problem 173).** The checklist said that this mutant "failed nothing". The agent ran it over the whole copy: 31 failed, its 2 and 29 in `tests/test_tab_opens_at_focus.py`. The lead ran it on a copy of the commit `ba60a99`, before this chat: the same 29 fail there. The report of step 6d had said "no effect on the walk", one test; the line written from it said the suite. So the suite was never blind to a veil that takes the focus; what it lacked was the case with the veil lifting, and that is what the step added. The checklist line now says so; the earlier journal entry is left as written.
- **A near miss, said by the agent:** its first draft left `tests/test_panel_keyboard.py` uncollectable for under a minute while the other agent could have been running the suite. The backend agent's full run was clean.
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, no file under `ui/` or `core/` changed by anyone, mutants on copies under `.pytest_cache/`, deleted after; `.pytest_cache/tmp` kept. No line over 110 columns in the two files. Nothing is left running; the two agents are finished and idle. `PREFERENCES.md` was not edited: no rule and no wish was given.
- **Suite.** By the lead: **1436 passed, no expected failure**, 0 failed, 23.1 seconds; 43 test files.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-v: less motion asked while an animation runs backward (tests only) | backend |
| 2 | §1.9 step 6b-i: a parent hidden during a lift (tests only) | frontend |
| 3 | §1.9 steps 6e-iv, 6b-iii (tests); 6e-vi (the lead decides first) | either |
| 4 | §1.9 step 7, the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look at the tab switch on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1436 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, one new).
- Changed in this row: `tests/test_veil.py`, `tests/test_panel_keyboard.py`; the three living files. No code under `ui/` or `core/`, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Third round in `alfred-v2-dev`: the line that nothing needed is out, and a click beside the controls keeps the cursor where it was under the veil (checklist §1.9 steps 6e-vii and 6d-iii)

The owner: "1.9 step 6e, 7 to front end and 1.9 step 63 to backend". **How it is read:** a dictated message for steps 6e-vii and 6d-iii, the first two lines of the "Next" list of the reply before; the owner was told this reading before the tasks went out. The same two agents, by message, side by side; the round was written when both reports were in and checked.

- **Size, looked at first: both kept whole.** Step 6e-vii is one line out and one comment. Step 6d-iii is one test over the two spots of the test it stands beside.
- **Both agents copied from the lead's snapshot** (`.pytest_cache/base-round3`, taken before the round, removed after), their own file laid over it; problem 172 did not come back.
- **Frontend, step 6e-vii.** `ui/notch.py` (1011 to 1010 lines): `self._play_out()` is out of `_on_motion_change()`, and the comment above the loop says "Every one under the window that has an end". `_play_out()` and its caller in `reposition()` are untouched; no test was edited.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** with the loop out, `tests/test_motion.py` gives 3 failed and 54 passed: the opening's less-motion test, the veil's and the planted animation's. In the round before the same mutant failed two; the call that came out had kept the third green.
- **Read by the agent, as asked:** no state in which the old call did what the loop does not. Nothing in `ui/`, `core/` or `main.py` sets a direction or pauses an animation, and only the pulse has a loop count, so for the window's animation `totalDuration()` is `duration()`. One difference in order: the loop meets the veil's fade before the window's animation; nothing listens to the end of either and no test pins the order. Left as it is.
- **Backend, step 6d-iii.** `test_a_click_beside_the_controls_leaves_the_cursor_in_the_field_while_the_veil_lifts` in `tests/test_panel_keyboard.py` (357 to 384 lines, 53 to 55 tests), after the no-veil test, with its two spots: Deals switched to, the fade paused half way and held, the events settled, the focus put in the name field; the veil lies over the spot; the click is delivered at the window; the focus is still the field and the veil still lifting. It passed at once. Settling and taking the focus both work with the fade held.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** a veil with no `WA_TransparentForMouseEvents` and with `ClickFocus` fails both cases, the focus going to the veil (the lead: 3 failed, 52 passed in the file, the third being step 6d-i's click). The agent's others: the attribute alone taken off fails nothing here, since a veil with no focus policy swallows the click and leaves the focus alone (step 6d-i's test fails then); `ClickFocus` with the attribute kept fails nothing, as the click never reaches the veil; a scroll area given `ClickFocus` fails the two new cases and the two old.
- **The older test was left as it is.** It sends its click straight to the label and to the viewport, which is right for what it asks (the scroll area's parts take no focus) and would ask nothing of a veil.
- **A near miss, said by the agent:** a scratch file kept beside its copy under `.pytest_cache/` and not inside it; deleted. Nothing was outside `.pytest_cache/`.
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, mutants on copies under `.pytest_cache/`, deleted after; `.pytest_cache/tmp` kept. No new line over 110 columns. Nothing is left running; the two agents are finished and idle. `PREFERENCES.md` was not edited: no rule and no wish was given.
- **Suite.** By the lead: **1434 passed, no expected failure**, 0 failed, 23.9 seconds; 43 test files; 3,984 lines in `core/`, `ui/` and `main.py`.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6b-ii: the plain-parent click test holds its fade (tests only) | backend |
| 2 | §1.9 step 6d-ii: the focus at the lift itself (tests only) | frontend |
| 3 | §1.9 steps 6e-v, 6b-i, 6e-iv (tests); 6e-vi (the lead decides first) | either |
| 4 | §1.9 step 7, the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look at the tab switch on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1434 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, none new).
- Changed in this row: `ui/notch.py`, `tests/test_panel_keyboard.py`; the three living files. No rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Second round in `alfred-v2-dev`: whatever is moving ends when the system asks for less motion, and a click passes the lifting veil on a capped panel (checklist §1.9 steps 6e-iii and 6d-i)

The owner: "All right continue with those." **How it is read:** the first two lines of the "Next" list of the reply before, one step for each agent. The same two agents, by message; each report came back as its own turn and the round was written when both were in and checked. The tasks were named to the owner before they went out, and again after the cut.

- **Size, looked at first: step 6d-i cut in two.** It named a click at a button and a click beside the controls; by the owner's rule a step with two parts is two steps. The checklist got 6d-iii (the click beside the controls) and only the click at a button went out, with the file decided (`tests/test_panel_keyboard.py`). Step 6e-iii is one cure with its test and went out whole.
- **Side by side this time.** The steps share no file (`ui/notch.py` and `tests/test_motion.py`; `tests/test_panel_keyboard.py`). Each agent was told of the other and what a failure in the other's file would mean. The backend agent's copies were made from a snapshot the lead took before the round (`.pytest_cache/base-round2`, removed after), not from the tree the other agent was editing.
- **Frontend, step 6e-iii: problem 170 is fixed.** `ui/notch.py` (1006 to 1011 lines): in `_on_motion_change()`, with motion off and after `_play_out()`, a loop over `self.findChildren(QAbstractAnimation)` puts each animation that is Running and has an end (`totalDuration() >= 0`) at its end, forward to `totalDuration()` and backward to 0, as `motion.start()` does with motion off. Nothing is named; the endless pulse is left to `_sync_pulse()` on the next line. `tests/test_motion.py` (539 to 550 lines, 56 to 57 tests): `test_when_the_system_asks_for_less_an_animation_the_window_does_not_know_is_at_its_end`, a planted animation deep in the panel, seen failing first (still running after the change); the strict mark is off the test of step 6e-i.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** the loop taken out fails the two tests and no other (the lead: 2 failed, 55 passed in the file).
- **A second mutant found a line that nothing needs.** With the loop in, the `_play_out()` call above it was taken out and the whole suite passed: the window's own animation is among those the loop finds. The call was left in, as the brief said. Decided, not built (step 6e-vii): the call comes out of `_on_motion_change()`; `_play_out()` stays for the keyboard opening.
- **Not covered, said by the agent:** a backward animation (the `else 0` of the loop is run by no test; step 6e-v) and a paused one, which the loop passes by (step 6e-vi; nothing in the app pauses an animation, so the lead decides first).
- **Backend, step 6d-i.** `test_a_click_at_a_button_of_a_capped_tab_presses_it_while_the_veil_lifts` in `tests/test_panel_keyboard.py` (334 to 357 lines, 52 to 53 tests): the short screen, the panel opened at Privacy, Live copilot switched to, the fade paused half way and held, a click on Start Listening. The click is delivered at the window (`QTest.mouseClick(window.windowHandle(), ...)` at the button's centre), so Qt has to find the widget under the point. Before the click: the veil in sight, paused, half clear, over the spot, the button in view. After it: `clicked` once and the veil still lifting. It passed at once. One tab and that direction, because no button of the Privacy tab is wholly in view on the capped panel.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** a veil without `WA_TransparentForMouseEvents` fails it and the plain-parent click test (2 failed, 66 passed in the two files). The agent also showed what does not bite: with the same mutant and the click sent straight to the button, the test passes. Only the click at the window asks anything of the veil.
- **Found beside it:** the plain-parent click test of step 6b lets its fade run against the clock (lesson 320 again); new step 6b-ii.
- **A copy that caught the other agent half way (problem 172).** The frontend agent copied the live tree for its mutants while the backend agent's test was half written; that test failed in both mutants. The agent saw it, made a fresh copy and ran both again; the numbers above are from the second copy and from the lead's own. The backend agent had a snapshot and was not touched by this. From here both agents copy from the lead's snapshot and lay only their own files over it.
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, mutants on copies under `.pytest_cache/`, deleted after; `.pytest_cache/tmp` kept. No new line over 110 columns (`ui/notch.py` has seven older ones, as in `ba60a99`). Nothing is left running; the two agents are finished and idle. `PREFERENCES.md` was not edited: no rule and no wish was given.
- **Suite.** By the lead: **1432 passed, no expected failure**, 0 failed, 22.0 seconds; 43 test files; 3,985 lines in `core/`, `ui/` and `main.py`.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-vii: the `_play_out()` call that the loop makes needless comes out | frontend |
| 2 | §1.9 step 6d-iii: a click beside the controls during a lift (tests only) | backend |
| 3 | §1.9 steps 6b-ii, 6e-v, 6d-ii, 6b-i, 6e-iv (tests); 6e-vi (the lead decides first) | either |
| 4 | §1.9 step 7, the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look at the tab switch on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1432 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, five new).
- Changed in this row: `ui/notch.py`, `tests/test_motion.py`, `tests/test_panel_keyboard.py`; the three living files. No rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Two agents started in `alfred-v2-dev`, one small step each: a stopped veil hides, and a veil that goes on clearing after less motion is asked (checklist §1.9 steps 6e-ii and 6e-i)

The owner: "Okay assign those to an agent each that you mentioned." **How it is read:** the first two lines of the "Next" list of the setup reply, step 6e-ii to a frontend agent and step 6e-i to a backend agent; the tasks were named to the owner again before they went out. Two new agents for this chat, `frontend` and `backend`; no others will be started.

- **Size, looked at first: both kept whole.** Step 6e-ii is one connection in `Veil`, one test and a mark taken off; step 6e-i is one test. Neither has two parts.
- **One after the other, not side by side.** Both steps edit `tests/test_motion.py`, and what step 6e-i finds depends on whether the cure of 6e-ii is in. The frontend agent ran first and was checked, then the backend agent; each ran in the foreground, so nothing was left running between them.
- **Frontend, step 6e-ii: problem 168 is fixed.** `ui/widgets.py` (224 to 228 lines): `Veil.__init__` connects `self.fade.stateChanged` to the new `Veil._on_fade_state(state)`, which hides the veil when the state is Stopped; the `finished` connection is gone, since an end that is reached and an end that is given are the same state. The slot is a method and not `self.hide` because `stateChanged` carries two arguments. `tests/test_veil.py` (212 to 223 lines, 14 to 15 tests): `test_a_fade_stopped_half_way_leaves_the_veil_hidden`, seen failing first against the old code (1 failed, 14 passed). `tests/test_motion.py`: the two lines of the strict mark are off `test_a_window_that_ends_in_the_middle_of_a_lift_leaves_no_veil_over_the_tab`, nothing else.
- **Proof by mutant, on a copy, by the agent and rerun by the lead:** with `self.fade.finished.connect(self.hide)` put back, the two files give 6 failed and 64 passed: the five ends and the new test, no other. The orders the checklist asked about hold: a lift during a lift (the stop hides, the veil is shown again, the fade runs from the start) and a lift with motion off (hidden when `lift()` returns), both pinned by the tests of steps 6a to 6c, which pass.
- **Not pinned, said by the agent:** a parent deleted in the middle of a lift. The slot now runs on every change of state, also the one Qt makes while a running fade is destroyed; three ways of deleting the parent tried by hand raised nothing. No test says so: new step 6e-iv, tests only.
- **Backend, step 6e-i: the test found the fault it was written for.** `test_when_the_system_asks_for_less_in_the_middle_of_a_lift_the_veil_is_off_the_tab` in `tests/test_motion.py` (528 to 539 lines, 55 to 56 tests), beside the opening's less-motion test, with the `system` fixture and `notch`: the panel open and at its size, a tab switched, the fade stepped half way; after `system.change(REDUCED)` the fade is still Running. `_on_motion_change()` calls `_play_out()`, which knows only the window's own animation, so the veil clears for the rest of its 200 ms after the system asked for less (problem 170). The veil's being in sight is the second half of the same assertion and was not reached; a fade that runs has a veil that shows, by step 6e-ii.
- **Kept as a strict expected failure, the app not touched.** The mark names step 6e-iii. The agent on a copy, with its proposed cure in: the mark on fails the test as an unexpected pass, so it cannot stay by accident; the mark off passes, with nothing else failing (1426 passed, 4 skipped; the four skip in any copy that is not a Git checkout).
- **The cure, decided and not built (step 6e-iii).** The lead's decision, on the agent's proposal: in `_on_motion_change()`, with motion off, every running animation found under the window that has an end is put at its end, as `motion.start()` does with motion off; the endless pulse is left to `_sync_pulse()`. Found and not named, as `shutdown()` does it. `_play_out()` stays as it is, since the keyboard opening calls it for the window's animation alone. Turned down: a line that names `tab_veil`; steps 7 to 12 each bring an animation and each would need its line.
- **The same shape as problem 168, and why it was not seen with it.** Both are an animation cut short. `shutdown()` finds what it stops and was right about the veil's fade the day the veil was added (and wrong only about what the stop left on the screen); `_on_motion_change()` names one animation and was wrong about the fade the same day. One test asked of each found each (lesson 321).
- **A repair in the checklist.** The lines of steps 6e-ii and 6e-i were one line in `ba60a99`, the second begun in the middle of the first; they are two lines again, their words as they were, each with its "Done".
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, mutants and trials on copies under `.pytest_cache/`, deleted after; `.pytest_cache/tmp` kept. No line over 110 columns in the three files. Nothing is left running; the two agents are finished and idle. `PREFERENCES.md` was not edited: no rule and no wish was given.
- **Suite.** By the lead after each agent: 1429 passed and no expected failure (21.7 seconds), then **1429 passed, 1 expected failure**, 0 failed, 21.6 seconds; 1430 collected, 43 test files.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-iii: less motion asked while something is moving puts it at its end (the cure; the expected failure goes) | frontend |
| 2 | §1.9 step 6d-i: a click on a capped panel during a lift (tests only) | backend |
| 3 | §1.9 steps 6d-ii (the focus at the lift), 6b-i (a parent hidden during a lift), 6e-iv (a parent deleted during a lift) | frontend or backend, tests |
| 4 | §1.9 step 7, the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look at the tab switch on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1429 passed, 1 strict expected failure**, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, two new).
- Changed in this row: `ui/widgets.py`, `tests/test_veil.py`, `tests/test_motion.py`; the three living files. No rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — New checkout set up (`alfred-v2-dev`); the `alfred-v2-alt` rounds are in `main` (no code changed)

A setup session in a fresh checkout, `alfred-v2-dev` (origin `ashu-s1ngh/alfred_v2`), `main` at `ba60a99`, clean working tree. No code file was edited. The owner sent one message: "Let's begin working with the first: checking the preferences.md file. We are going to use those as the rule for this chat and set up the environment based on that."

- **The rules were read, not restated.** `PREFERENCES.md` (93 lines, eight sections) was read whole and applies here as written. Nothing in it was edited: no rule was given or changed.
- **What `ba60a99` contains.** Timeline rows 102 to 106, the whole working tree of `alfred-v2-alt` (`git show --stat ba60a99`: 14 files, 449 lines added, 38 removed): `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_motion.py`, `tests/test_panel_keyboard.py`, `tests/test_review_fixes.py`, `tests/test_veil.py`, the three living files and `PREFERENCES.md`, the list of the wrap-up entry file for file. `git ls-remote origin main` gives the same commit; there is no other branch and no stash; 20 commits in all.
- **Rows above are left as written.** Rows 103 to 106 keep "not committed", which was true when they were written. The commit is recorded in row 107, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2-alt`. No agent exists in this chat.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 107; 57 to 62 stay free.
- **Read against the code.** 43 test files; 3,976 lines in `core/`, `ui/` and `main.py`, the figures of row 106. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. For the install `TMPDIR` was `.venv/tmp` and `HOME` was `.venv/home`, a scratch home inside the repo; both are empty afterwards and kept.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` with the same scratch home, run once: **1423 passed, 5 strict expected failures, 0 failed**, offline, 23.6 seconds. It matches row 106. The five expected failures are problem 168 (a window that ends in the middle of a lift keeps its veil), whose cure is step 6e-ii.
- **One look outside the repo, said here.** To find the interpreter the lead listed `/opt/homebrew/bin/python3*` once; the path was already in the earlier setups' notes, so the listing was not needed. Nothing else outside the repo was read, and nothing was written there. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed, nothing is left running (the install and the suite ran in the foreground and have ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 106, now the committed ones.
- **The walkthrough was read where it counts and not changed.** Its run command and counts (1423 and 5 expected failures, 43 files) agree with the tree; no new lesson.

### What is next

The order of the `alfred-v2-alt` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-ii: a veil whose fade is stopped hides (the cure of problem 168) | frontend |
| 2 | §1.9 step 6e-i: less motion asked in the middle of a lift (tests only) | backend |
| 3 | §1.9 steps 6d-i, 6d-ii, 6b-i | frontend |
| 4 | §1.9 step 7: the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1423 passed, 5 strict expected failures**, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-29 — The `alfred-v2-alt` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner, in three messages: "Run the test soon, final time. And let me know the results"; "Check for any background task automation or whatever kind of things that might be running in the background and close or delete them"; "Fulfill any kind of promises that you made ... I don't want anything left hanging."

- **Nothing was running, and nothing was there to delete.** Asked of the tools, not assumed: no routine in this chat and none in the account; no background task or monitor in this chat; the two agents (`frontend`, `backend`) are finished and idle; no pytest or script of this repo is alive (one pytest process on the machine belonged to another checkout, ended by itself during the check and was not touched). No routine or monitor was ever made in this chat. No stash, no branch besides `main`.
- **Promises.** None was open. What the lead said it would do was done in the turn it was said: look at each task for size before it went out (6b and 6c kept whole with the reason, 6d and 6e cut in two), decide the veil's colour before 6c, check each agent's work before it was recorded, report when both agents were back, write the documents with each round. The "Next" lists at the end of each reply are information, by the owner's own rule, and were not started.
- **Checked at the end.** The suite twice more: **1423 passed, 5 strict expected failures**, 0 failed, 21.0 and 22.8 seconds; 43 test files. The file table of the checklist's §3 against what pytest collects, file by file: 43 rows, the sum 1428, no difference. The walkthrough's table of test files: 43 rows, none missing. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. 3,976 lines in `core/`, `ui/` and `main.py` (3,964 at row 102).
- **What this chat did (rows 102 to 105).** Set up the checkout. Three rounds, one small step for each agent in each. Motion: the veil lets a click through and follows its parent (6b); **a tab switched in the open panel now arrives under a veil, the first animation that is seen** (6c); the Tab walk holds under it (6d); a window that ends in the middle of a lift keeps its veil, found by a test and not cured (6e, problem 168). The Ctrl+C line: the comments say what the stops are for (6e) and the third test's stops are proven on a copy (6f). The suite went from 1406 to 1423 and 5 expected failures.
- **The one known fault left in the code.** Problem 168, above. The cure is decided on the checklist (step 6e-ii: the veil hides when its fade stops) and is small; the five expected failures turn red if the cure is built and the mark is left on.
- **Not committed, and the commit is the owner's.** On top of `9039b22`, 14 files modified, none new. Code: `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`. Tests: `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_motion.py`, `tests/test_panel_keyboard.py`, `tests/test_review_fixes.py`, `tests/test_veil.py`. Documents: the three living files and one sentence in `PREFERENCES.md` (the state of the motion wish).
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored). The copies the proofs ran on are deleted; the entries of rows 103 to 105 say in words what each proof was. The two agents exist in this chat only.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 6e-ii: a veil whose fade is stopped hides | frontend | The cure of the one known fault; the five expected failures go |
| 2 | §1.9 step 6e-i: less motion asked in the middle of a lift | backend | Tests only; may find the same kind of fault |
| 3 | §1.9 steps 6d-i, 6d-ii, 6b-i | frontend | The rest of the veil's guards |
| 4 | §1.9 step 7: the marker that slides to the new tab | frontend | The next animation; to be looked at for size first |
| 5 | §1.9 step 5g-iii: a window restored from minimised | the lead | A decision; may wait for a real display |
| 6 | §1.9 steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- The commit of rows 102 to 106, and a push, so that the next checkout has this work.
- A look on a real display: the tab switch under its veil, the lit pill at a real `show()`, the held buttons; a real Mac with "Reduce motion" on.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- The commit of `alfred-next` (rows 57 to 62 are still not in `main`).

### Status at the end of the session

- Suite: **1423 passed, 5 strict expected failures**, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-29 — Third round in `alfred-v2-alt`, tests only: the Tab walk holds under a lifting veil, and a window that ends in the middle of a lift keeps its veil (checklist §1.9 steps 6d and 6e)

The owner: "1.9 step 6D to frontend, 1.9 step 6E to backend". The same two agents, by message. The tasks were named to the owner before they went out, and again after the cut.

- **Size, looked at first: both steps cut in two.** Step 6d named the Tab walk and the click; step 6e named the window that ends and the system asking for less motion. By the owner's rule a step with two parts is two steps, so the checklist got 6d-i (the click) and 6e-i (less motion) and only the first halves went out. Step 6e, a frontend line, went to the backend agent as the owner said; it is tests only.
- **Frontend, step 6d.** `test_the_walk_is_the_same_while_the_veil_lifts_over_a_capped_tab` in `tests/test_panel_keyboard.py` (307 to 334 lines, 44 to 52 tests): four tabs, Tab and Shift+Tab, on the short screen with motion on. The walk gives the controls in reading order, the focus ends past the tab, each stop is in view, the veil is over the tab before and after. It passed at once, as step 6b had made the veil nothing to the keyboard; the report said so.
- **Proof by mutant, on a copy, rerun by the lead:** `tab_veil` given `StrongFocus` fails all 8; a veil never lifted fails all 8 (the test cannot pass with no veil). The agent's others: `TabFocus` and the veil as a page of the stack fail all 8; no effect on the walk from `ClickFocus`, the mouse attribute out, the lift moved to the top of `switch_tab()`, the filter returning True, and `lift()` calling `setFocus()`. The last is the gap of new step 6d-ii.
- **One change by the lead to the test.** The agent paused the fade across `settle()` and resumed it, so the walk ran against a real 200 ms clock: 30 ms a case on a quiet machine, but two agents run suites at once here. The fade is now held for the whole walk and the test asks for the veil in sight with its fade paused. Rerun three times and with both mutants.
- **Backend, step 6e: the test found the fault it was written for.** `test_a_window_that_ends_in_the_middle_of_a_lift_leaves_no_veil_over_the_tab` in `tests/test_motion.py` (512 to 528 lines, 50 to 55 tests), over the five ends, beside the pulse's test. All five fail alike: `shutdown()` stops the fade at 100 of 200 ms; Qt's `stop()` gives no `finished`; `finished` is what hides the veil; so the veil is left shown at the alpha it had (0.125). Shown again, the window has a faint veil over its tab and nothing running to clear it; after `shutdown()` alone the window is still up and the veil is in sight at once (problem 168).
- **Kept as a strict expected failure, the app not touched.** The whole test carries the mark, naming step 6e-ii. The lead on a copy: with the mark off (`--runxfail`) all five fail at `veil.isHidden()`; with a cure put in (the veil hidden in `shutdown()`) the strict mark turns all five into failures, so the mark cannot stay on by accident once the cure is built. Known: with the mark on, a failure of the test's first assertion would pass as expected too.
- **The cure, decided and not built (step 6e-ii).** In `Veil`: the veil hides when its fade's state becomes stopped, for whatever reason, in place of the `finished` connection. Turned down: a line in `shutdown()` that names `tab_veil`, since `shutdown()` finds what it stops and does not name it (step 4), and the next veil would need the next line.
- **How it is that the generic test did not see it.** `test_a_window_that_ends_leaves_no_animation_running_under_it` starts every animation under the window, the veil's fade too, and checks that all are stopped. They are. It asks what runs, not what is left on the screen.
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, no file under `ui/` or `core/` changed by anyone, mutants on copies under `.pytest_cache/`, deleted after. Nothing is left running; the two agents are finished and idle.
- **Suite.** By the lead after its own change: **1423 passed, 5 expected failures**, 0 failed, 21.6 seconds.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6e-ii: a veil whose fade is stopped hides (the cure; the five expected failures go) | frontend |
| 2 | §1.9 step 6e-i: less motion asked in the middle of a lift (tests only) | backend |
| 3 | §1.9 steps 6d-i (a click during a lift), 6d-ii (the focus at the lift), 6b-i (a parent hidden during a lift) | frontend |
| 4 | §1.9 step 7, the marker that slides to the new tab (to be looked at for size first) | frontend |

Waiting for the owner, unchanged: a look at the tab switch on a real display; the choice on L1 step 3b-vii; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1423 passed, 5 strict expected failures**, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, four new).
- Changed in this row: `tests/test_panel_keyboard.py`, `tests/test_motion.py`; the three living files. No code under `ui/` or `core/`, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Second round in `alfred-v2-alt`: a tab arrives under a veil, the first animation the owner can see, and the third test's stops are proven (checklist §1.9 step 6c; §3, the Ctrl+C line, step 6f)

The owner: "1.9: Step 6C to frontend and the Control C lines, Step 6F to backend". The same two agents, by message; each report came back as its own turn and the round was written when both were in and checked. The tasks were named to the owner before they went out.

- **Decided before 6c went out, written on the checklist item.** (1) The colour is the panel's fill as numbers, the way the shadow's is: `PANEL_RGBA = (14, 14, 18, 250)` in `ui/theme.py`, `PANEL` built from it, so that nothing parses a stylesheet string and the stylesheet's text does not change. Turned down: a function that reads `rgba(...)` back out of the string (a parser for one caller). (2) The veil lifts only when the tab really changes in a panel that is in sight: not for the tab already shown, not for a tab chosen while the notch is collapsed (the opening is step 8). (3) Size: about six lines after these decisions, so one step, with a stop rule: an existing test that fails with the veil in is reported, not cured.
- **Frontend, step 6c.** `ui/theme.py` (two lines for one), `ui/notch.py` (five lines: the import, `tab_veil` as a child of `tab_stack`, three lines in `switch_tab()`). The check is the first line, before `setCurrentIndex`, since afterwards the index is already the new one; the lift is the last, after `refresh_size()` and `scroll_to_focus()`, so the veil is raised over the page the stack has just shown. No existing test was touched and none failed. `tests/test_veil.py` 9 to 14 tests (146 to 212 lines), in a section of its own on the `notch` fixture.
- **Seen failing first.** All five against the committed code, rerun by the lead on a copy: four for the missing `tab_veil`, one for the missing `PANEL_RGBA`. The agent then built in stages and saw the behaviour fail: a veil made and never lifted fails the lift test; a lift without conditions fails the already-shown and the collapsed test.
- **Mutants on a copy, rerun by the lead, the copy deleted after:** the lift out fails the lift test; the tab-changes check out fails the already-shown test; the in-sight check out fails the collapsed test; the shadow's colour in place of the fill fails the lift test; and one of the lead's own, the check moved after `setCurrentIndex`, fails the lift test.
- **Found and left as it is (the lead's decision).** The fill's alpha is 250 of 255, so the veil's first frame lets 2% of the new tab through. An opaque veil would differ from the panel around it by the same 2%, on the other side. Nobody sees either; the fill is kept, since it is the one number the theme already has.
- **What the owner would see.** With motion on (the default, unless the system asks for less), a click on another tab: the tab area is the panel's plain fill for an instant and the new tab comes up through it in 200 ms. Not seen by anyone yet on a real display.
- **Backend, step 6f: a proof on a copy, no file changed.** `ui.notch.NotchWindow` patched to raise in the copy's test, so the real `run_app()` fails before its loop with both timers posted; a test right after it runs the application's loop for 4 seconds by its own timer. Without the `finally` stops: 0.09 and 0.08 seconds (the lead's rerun on a copy of the committed tree: 0.08 and 0.10), ended by the failed test's 100 ms quit, and the failing slot fired as well and was reported as an error at the failed test's teardown. With the stops: 4.03 and 4.07 seconds (the lead: 4.19 and 4.15), nothing fired. So the comment of step 6e is true for this test too, by a run. The fixture's 5-second timer played no part. **Not measured:** the two stops one at a time; a later loop that starts after more than 100 ms.
- **Rules kept.** Offline, inside the repo, no document edited by an agent, no Git command that writes, mutants and proofs on copies under `.pytest_cache/` (the lead's copy for 6f was made with `git archive HEAD`, which only reads, because the frontend agent was still at work in the tree). Nothing is left running; the two agents are finished and idle.
- **Suite.** By the lead: **1415 passed**, 0 failed, 21.5 seconds. 3,976 lines in `core/`, `ui/` and `main.py`.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6d: the Tab walk and the click-through on a capped panel during a lift (tests only) | frontend |
| 2 | §1.9 step 6e: a veil lifting when the window ends or less motion is asked (tests only, `tests/test_motion.py`) | backend |
| 3 | §1.9 step 6b-i: a parent hidden during a lift | frontend |
| 4 | §1.9 step 7, the next animation (to be looked at for size first) | frontend |

Waiting for the owner: a look at the tab switch on a real display (parked until they bring it up); unchanged, the choice on L1 step 3b-vii and the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1415 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done).
- Changed in this row: `ui/theme.py`, `ui/notch.py`, `tests/test_veil.py`; the three living files; one sentence in `PREFERENCES.md` (the state of the motion wish). No rule changed.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — Two agents started in `alfred-v2-alt`, one small step each: the veil lets a click through and keeps to its parent, and the comments say what the stops are for (checklist §1.9 step 6b; §3, the Ctrl+C line, step 6e)

The owner: "All right, 1.9, step 6B to frontend, and the Control+C lines, step 6E for backend." Two agents were started for this chat, `frontend` and `backend`, the only two; each got one step, run in the foreground at the same time on files that do not overlap. The tasks were named to the owner before they went out.

- **Size, looked at first.** Step 6b names three things (the mouse, the focus, the size). It stayed one step: two are one line each and the third a filter of a few lines, with the rule that the agent stops at the flags if the filter grows. It did not grow. Step 6e is comments.
- **Decided before the tasks went out, written on the checklist items.** 6b: the veil follows its parent by an event filter on the parent, not by the parent's layout, because the parent of step 6c is `tab_stack`, a `QStackedWidget`, whose layout would make the veil a page. 6e: the reason is said once, in the docstring of `once()`, and the three comments point at it.
- **Frontend, step 6b.** In `Veil` (`ui/widgets.py`, 217 to 224 lines): `WA_TransparentForMouseEvents`, `parent.installEventFilter(self)`, and `eventFilter`, which on the parent's `Resize` while the veil is in sight sets the veil to the parent's rectangle and always returns False. `tests/test_veil.py` 5 to 9 tests (90 to 146 lines): a `buttons` fixture (two buttons under the veil) and a `Parent` class that records its own `resizeEvent`.
- **Seen failing first, rerun by the lead against the committed `Veil` on a copy:** the click test (the click never reached the button) and the resize test (veil 60x40, parent 90x70). Two passed before the code and the report said so: the Tab test, because a plain `QWidget` takes no focus by default, and the hidden-veil test, which guards the "while in sight" half of the filter.
- **The lead's decision: the `NoFocus` line is taken out.** The agent wrote `setFocusPolicy(Qt.FocusPolicy.NoFocus)` as the checklist said and reported that taking it out fails nothing. It restates Qt's default; a line no test can miss is not a proven line (lesson 314). The behaviour is pinned instead: a veil given `StrongFocus` fails `test_tab_moves_the_focus_as_with_no_veil`. Removed by the lead, one line, suite rerun.
- **Mutants on a copy under `.pytest_cache/`, rerun by the lead, the copy deleted after:** no transparent attribute fails the click test; no filter installed fails the resize test; a filter that swallows the resize fails the resize test (on `parent.resized_to`, an assertion the agent added after it saw that mutant pass); no `isVisible()` check fails the hidden-veil test; `StrongFocus` fails the Tab test. **Not pinned:** a filter that acts on every event, not only `Resize`, fails nothing; the picture is the same and only the number of calls differs. Left as it is and said here.
- **Found, not fixed (problem 166, new step 6b-i).** `isVisible()` is false while the parent is hidden, so a parent resized while hidden during a lift keeps a veil of the old size until the next `lift()`. Whether the app can do that is not known before step 6c.
- **Backend, step 6e.** Comments and one docstring, nothing else (`git diff`: 11 lines added, 9 removed, in `tests/fakes.py` and the three test files; every changed line is a comment or docstring line; none over 110 columns). `once()` now says the stop is for the test that fails: a test that passes drops its timers at its return and a timer nobody holds never fires, but pytest keeps the frame of a failed test and the timer with it. The three comments begin "Stopped in the `finally` for the test that fails (see `once()`)" and keep what is particular to their test (problem 165).
- **Rules kept.** Both agents worked offline and inside the repo, edited no document, ran no Git command that writes, and made their mutants on copies. Nothing is left running; the two agents are finished and idle.
- **Suite.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -p no:cacheprovider`, by the lead after its own one-line change: **1410 passed**, 0 failed, 21.3 seconds.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6c: the veil lifts on a tab switch (the lead decides the colour first; to be looked at for size) | frontend |
| 2 | The Ctrl+C line, step 6f: a proof on a copy for the third test's stops | backend |
| 3 | §1.9 step 6b-i: a parent hidden during a lift | frontend |
| 4 | §1.9 steps 6d and 6e | frontend |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1410 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps only: two done, one new).
- Changed in this row: `ui/widgets.py`; `tests/test_veil.py`, `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_review_fixes.py`; the three living files. No rule changed.
- Not committed. Nothing is running in the background, nothing is scheduled, and the two agents are idle.

## 2026-11-29 — New checkout set up (`alfred-v2-alt`); the `alfred-v2` rounds are in `main` (no code changed)

A setup session in a fresh checkout, `alfred-v2-alt` (origin `ashu-s1ngh/alfred_v2`), `main` at `9039b22`, clean working tree. No code file was edited. The owner sent one message: "We're going to use the preferences.md file as a rule book, a set of the environments and all." **How it is read:** `PREFERENCES.md` is the rule book of this chat, and "a set of the environments" is "set up the environment" (a dictated message); the owner was told this reading in the reply.

- **The rules were read, not restated.** `PREFERENCES.md` (93 lines, eight sections) was read whole and applies here as written. Nothing in it was edited: no rule was given or changed.
- **What `9039b22` contains.** Timeline rows 97 to 101, the whole working tree of `alfred-v2` (`git show --stat 9039b22`: 11 files, 426 lines added, 53 removed): `ui/notch.py`, `ui/widgets.py`, `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_pill_pointer.py`, `tests/test_review_fixes.py`, the new `tests/test_veil.py` and the three living files, the list of the wrap-up entry file for file. `git ls-remote origin main` gives the same commit; there is no other branch and no stash; 19 commits in all.
- **Rows above are left as written.** Rows 98 to 101 keep "not committed", which was true when they were written. The commit is recorded in row 102, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **What did not travel**, as the wrap-up said: `.venv/`, `.pytest_cache/` and the two agents of `alfred-v2`. No agent exists in this chat.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 102; 57 to 62 stay free.
- **Read against the code.** 43 test files; 3,964 lines in `core/`, `ui/` and `main.py`, the figures of row 101. Dependency files unchanged; `requirements-dev.txt` was installed, the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root (`pip --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`, no `uv`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored. One difference from the walkthrough's recipe: `TMPDIR` was `.venv/tmp` (inside `.venv`, empty afterwards, kept), not `.venv-tmp`; both are inside the repo and ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, run once: **1406 passed, 0 failed, no expected failure**, offline, 22.3 seconds. It matches row 101.
- **No rule exception.** Nothing was written or read outside the repo. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed, nothing is left running (the install and the suite ran as one background command that has ended).
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 101, now the committed ones.
- **The walkthrough was read where it counts and not changed.** Its run command and counts (1406, 43 files) agree with the tree; no new lesson.

### What is next

The order of the `alfred-v2` wrap-up below still stands; information, not a promise; nothing is started before the owner says so.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 6b: the veil lets clicks and the focus through and follows its parent's size | frontend |
| 2 | The Ctrl+C line, step 6e: the comments say what the stops are for | backend |
| 3 | §1.9 step 6c: the veil lifts on a tab switch (the lead decides the colour first) | frontend |
| 4 | The Ctrl+C line, step 6f | backend |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1406 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-29 — The `alfred-v2` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner, in three messages: "give me one final report of what we did"; "check and close and delete whatever background task, automation, scheduled task, agents, or whatever that is in the background"; "also fulfill any kind of promises that you made that you did not do ... nothing should be left hanging."

- **Nothing was running, and nothing was there to delete.** Asked of the tools, not assumed: no background task or monitor in this chat; no routine in this chat and none in the account; the two agents (`frontend`, `backend`) are finished and idle; no pytest or script of this repo is alive (one pytest process on the machine belongs to another checkout and was left alone). No routine or monitor was ever made in this chat. No stash, no branch besides `main`.
- **Promises.** None was open. What the lead said it would do was done in the turn it was said: look at each task for size before it went out and cut it on the checklist (step 5g in two, step 6 in five), check each agent's work before it was recorded, write the documents with each round. The brief rule promised after problem 140 (mutants on a copy) was in the next round's briefs. The "Next" lists at the end of each reply are information, by the owner's own rule, and were not started; step 5g-iii, the lead's decision, is one of them.
- **Checked at the end.** The suite once more: **1406 passed**, 0 failed, no expected failure, 20.1 seconds, peak memory 209 MB; 43 test files. The file table of the checklist's §3 against what pytest collects, file by file: 43 rows, the sum 1406, no difference. The walkthrough's table of test files: 43 rows, none missing. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. 3,964 lines in `core/`, `ui/` and `main.py` (3,913 at row 97).
- **The documents read against the code; two living cells put right.** The walkthrough's row for `tests/fakes.py` did not name `once()`; its design table for the pill said the window asks at a move and did not say at a show. `TESTING_MANUAL.md` was not edited (the open §5 line stands).
- **What this chat did (rows 97 to 100).** Set up the checkout. Three rounds, one small step for each agent in each. The pill: shown again under a resting cursor it is lit (5g), the guard that keeps it dark behind the open panel is pinned (5g-ii), and the change was read by the other agent (5g-i). The Ctrl+C test says it was the Ctrl+C and not the net (6d); three copies of `once()` are one (6c). Motion: step 6 cut in five, and the veil itself built and tested, used nowhere yet (6a). The suite went from 1393 and 6 expected failures to 1406.
- **What the owner asked for and is still not seen.** The animations: the veil exists and nothing in the app lifts it. Step 6c is the first that would be seen.
- **Not committed, and the commit is the owner's.** On top of `45feeda`. Code: `ui/notch.py`, `ui/widgets.py`. Tests: `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_pill_pointer.py`, `tests/test_review_fixes.py`, and the new `tests/test_veil.py`. Documents: the three living files. `PREFERENCES.md` was not changed in this chat.
- **What does not travel.** `.venv/` and `.pytest_cache/` (ignored; the latter holds an empty `tmp`). The copies the proofs ran on are deleted; the entries of rows 98 to 100 say in words what each proof was. The two agents exist in this chat only; a new chat starts its own two.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 6b: the veil lets clicks and the focus through and follows its parent's size | frontend | Needed before the veil can lie over a tab |
| 2 | The Ctrl+C line, step 6e: the comments say what the stops are for | backend | Comments only |
| 3 | §1.9 step 6c: the veil lifts on a tab switch | frontend | The first motion the owner sees; the lead decides the colour first |
| 4 | The Ctrl+C line, step 6f; §1.9 steps 6d and 6e | backend; frontend | Proofs and tests |
| 5 | §1.9 step 5g-iii: a window restored from minimised | the lead | A decision; may wait for a real display |
| 6 | §1.9 steps 4c and 4a; the harness line's step 2; L1 3b-xi and 3b-xiii; the Ctrl+C line's steps 3 and 4; the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent |

### What waits for the owner

- The commit of rows 97 to 101, and a push, so that the next checkout has this work.
- The choice on L1 step 3b-vii (a live call on the sample's demo prices; the lead's pick is to mark it).
- A look on a real display: the lit pill at a real `show()`, whether the notch can be minimised at all, the held buttons; a real Mac with "Reduce motion" on.
- The commit of `alfred-next` (rows 57 to 62 are still not in `main`).

### Status at the end of the session

- Suite: **1406 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry), one paragraph in the checklist, two cells in the walkthrough. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-29 — Third round in `alfred-v2`: step 6 cut in five and the veil itself built; one `once()` for three tests, and a proof that did not bite (checklist §1.9 step 6a; §3, the Ctrl+C line, step 6c)

The owner: "the Control+C line: step C to backend and 1.9 step 6 to frontend. Keep them small. If the task is a little too big then just split them into multiple small ones and add them to to-do." "Step C" was read as the Ctrl+C line's step 6c and told so. The same two agents, by message.

- **Size, looked at before anything went out.** The Ctrl+C line's step 6c is small as written. §1.9 step 6 was not: a new widget, its wiring into the tab switch, and three kinds of proof. It was cut on the checklist into 6a (the veil itself, used nowhere), 6b (it lets clicks and the focus through and follows its parent's size), 6c (it lifts on a tab switch), 6d (the Tab walk and the click-through on a capped panel, tests only) and 6e (a lift when the window ends or less motion is asked, tests only). The owner was told before the tasks were sent. Only 6a went out.
- **The design of 6a, the lead's.** `Veil(parent, color: QColor)` in `ui/widgets.py`: a child that paints one colour over its parent at `alpha`, a property made as `StatusDot.opacity` is; `lift()` covers the parent, opaque, and runs `alpha` to zero with `motion.STANDARD` and `motion.SETTLE` through `motion.start()`; the animation is the veil's child, so the window's shutdown finds it; it hides at `finished`, which with motion off is inside the call. Where the colour comes from is left to step 6c (`theme.PANEL` is a stylesheet string).
- **Frontend, step 6a.** Built as designed, 43 lines, and `ui/notch.py` untouched (the same hash before and after). Two lines the design had not seen, each found by a test: `self.hide()` when the veil is made, because a child that was never hidden is shown with its parent, and `self.fade.stop()` at the start of `lift()`, because `motion.start()` leaves a running animation alone. `tests/test_veil.py`, new, 5 tests on a plain parent; animations stepped with `setCurrentTime`, none waited for. Seen failing first as an import error.
- **Its mutants, on a copy this time.** No hide at the end: 2 tests fail. The alpha not painted: 1. A fixed 200: the table test. No stop in `lift()`: the lift-during-a-lift test. No hide when made: 3. The real files were never changed (hashes compared).
- **Backend, the Ctrl+C line's step 6c.** `once(after_ms, slot)` in `tests/fakes.py` beside `run_python`; `QTimer` is imported inside it, because the module loads no Qt today, and importing it alone still loads none (the agent checked). The three tests import it and their copies are gone; 5, 12 and 48 tests as before; the assertion of step 6d is where it was.
- **Found: the proof the lead asked for does not bite.** The brief said: take `net.stop()` out of one test and a 4-second run after it must end early. It lasted 4.00 seconds. A test that passes returns and lets go of its timer, and a timer nobody holds does not fire. The stop matters when the test fails, since pytest keeps the failed frame: failed and unstopped, the run after it ends at 2.82 seconds; failed and stopped, 4.00. The agent reported this and stretched nothing. So the comments in the three tests say more than is true (new step 6e), and the audit test's stops have no proof at all, its timers of 0 and 100 ms having fired before its run returns (new step 6f). Lesson 316.
- **The lead's check.** Both diffs read; no line over 110 columns; `Veil` is named nowhere in `ui/`, `core/` or `main.py` outside its own file. Suite on the real tree: **1406 passed**, 0 failed, 21.4 seconds. On a copy: four veil mutants (no hide at the end, alpha not painted, fixed 200, `fade.start()` in place of `motion.start()`), each fails a test by name; and a probe of the backend's finding: a timer from `once()` that is dropped does not fire, one that is kept does. The copy is deleted.
- **Not verified.** The lint: ruff is not installed in this checkout (not a dependency yet), so the 110 columns were checked by a count and nothing else was linted. A real display: nothing to see yet.
- **Documents.** Checklist: step 6 marked as cut, 6a to 6e new and 6a ticked; the Ctrl+C line's 6c ticked, 6e and 6f new; the counts (1406; a row for `tests/test_veil.py`; 43 files), one paragraph in the head. Walkthrough: the counts, the repository map and the widgets paragraph, the table of test files, a "Built: the veil itself" section with its table, lesson 316. This journal: row 100, this entry, two rows in Appendix C. `PREFERENCES.md`: not changed.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 6b: the veil lets clicks and the focus through and follows its parent's size | frontend | Needed before the veil can lie over a tab |
| 2 | The Ctrl+C line, step 6e: the comments say what the stops are for | backend | Found in this round; comments only |
| 3 | §1.9 step 6c: the veil lifts on a tab switch | frontend | The first motion the owner sees; the lead decides the colour first |
| 4 | The Ctrl+C line, step 6f; §1.9 steps 6d and 6e | backend; frontend | Proofs and tests |
| 5 | §1.9 step 5g-iii: a window restored from minimised | the lead | A decision; may wait for a real display |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1406 passed**, no expected failure, 43 test files. Checklist: **240 done, 193 open, of 433** (steps under a line are not counted lines).
- Changed in this row: `ui/widgets.py`, `tests/test_veil.py` (new), `tests/fakes.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_review_fixes.py`, and the three living files.
- Not committed. Nothing is running in the background, nothing is scheduled; the two agents are finished and idle.

## 2026-11-29 — Second round in `alfred-v2`: the override's guard is pinned, and a read of the override finds a window restored from minimised (checklist §1.9 steps 5g-ii and 5g-i)

The owner: "1.9 step 5G2 to frontend and 1.9 step 5G1 to backend." Read as steps 5g-ii and 5g-i, and told so before the round. The same two agents were given the steps by message; no new agent. Both steps were small as written and went out unsplit.

- **Frontend, step 5g-ii.** One test in `tests/test_pill_pointer.py`, `test_an_open_panel_hidden_and_shown_again_does_not_light_the_pill_hidden_behind_it`, two cases through the `pill` fixture (motion off, motion on): open the panel, hide the window, put the cursor where the hidden pill sits, show the window; the panel is still open and the pill is not in sight and not lit. No helper added, `ui/notch.py` not changed.
- **The question the step left open is answered: the guard is needed.** With `and self.view_collapsed.isVisible()` out of `NotchWindow.event()` both cases fail on `not pill.property("hovered")`: the hidden pill is lit, and nothing puts it back. The pill's `hideEvent` does not save it, because the override runs after it.
- **Backend, step 5g-i, a read with runs on a copy; no file changed.** Five questions. Nothing is swallowed or reordered (32 event types answer as on a plain `QWidget`; the type is tested before `view_collapsed` is touched). The guard is true for a window shown with the pill as its view and false with the panel open. Three events reach `event()` during `__init__` before the pill exists, none a `ShowToParent`; a show after `shutdown()` or `close()` raises nothing. It is the only `event()` override in `ui/` and `core/`, and both event filters sit on buttons.
- **Found by the read: a window restored from minimised.** `showMinimized()` then `showNormal()` sends `WindowStateChange` and `Show`, no `ShowToParent`: the pill, put at rest by its `hideEvent` at the minimise, stays dark under a resting cursor. Rerun by the lead on a copy: `hovered` False with the cursor inside the pill. It errs to dark. The app never minimises its window, which is a frameless `Tool` window with no button for it; whether a system can is not known here. New step 5g-iii, the lead's decision first; the question is also on step 13's list for a real display.
- **A slip in the frontend's proof.** Its mutant was made on the real `ui/notch.py`. The backup command failed (`.pytest_cache/tmp` was gone between two of its runs and the command had no `mkdir -p`; what removed the folder is not known, the lead's and the other agent's clean-ups both delete it at their end), the mutation went in all the same, and the copy-back failed. The file was without its guard for about 45 seconds, across two runs of the suite, while the backend agent was reading it. The agent saw it in the run (the same 2 failures where none were due), put the line back by hand and compared a SHA-256 taken before it started. Checked by the lead: `git diff -- ui/notch.py` is step 5g's eight lines and nothing else, and the backend's copy was byte for byte the right file. Lesson 315; problem 140.
- **The lead's check.** Suite on the real tree: **1401 passed**, 0 failed, 20.3 seconds. On a copy: the guard out fails the two new cases by name and nothing else (1395 passed, 4 skipped for the documents the copy lacks). The minimise finding rerun as a probe on the same copy. The copy is deleted.
- **Not verified.** Anything on a real display: whether the notch can be minimised at all, and the order of events at a real show.
- **Documents.** Checklist: 5g-i and 5g-ii ticked with what was found, 5g-iii new, step 13's list one item longer, the counts (1401; `tests/test_pill_pointer.py` 43), one paragraph in the head. Walkthrough: the counts, the table of test files, a "Pinned and read" paragraph with the table of ways back into sight, lesson 315. This journal: row 99, this entry, problem 140, a row in Appendix C. `PREFERENCES.md`: not changed.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | The Ctrl+C line, step 6c: one `once()` in `tests/fakes.py` | backend | Three copies of the same six lines |
| 2 | §1.9 step 6: the veil on a tab switch | frontend | The first animation of the owner's motion request that would be seen; the lead looks at its size first |
| 3 | §1.9 step 5g-iii: a window restored from minimised | the lead | A decision, and it may wait for a real display |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1401 passed**, no expected failure, 42 test files. Checklist: **240 done, 193 open, of 433** (steps under a line are not counted lines).
- Changed in this row: `tests/test_pill_pointer.py` and the three living files. `ui/notch.py` as row 98 left it.
- Not committed. Nothing is running in the background, nothing is scheduled; the two agents are finished and idle.

## 2026-11-29 — Two agents started in `alfred-v2`, one small step each: a pill shown again asks where the cursor is, and the Ctrl+C test says its net did not fire (checklist §1.9 step 5g; §3, the Ctrl+C line, step 6d)

The owner: "1.9, step 5G to front end and the one you mentioned for the backend. Keep the tasks small. If they get a little too big then just divide them into multiple small ones and add them to to-do." The one mentioned for the backend was the Ctrl+C line's step 6d. Two agents were started for this chat, `frontend` and `backend`, each with its role, the owner's rules and one step; they ran at the same time in different files and both have finished.

- **Size, looked at before the tasks went out.** Step 6d is one line. Step 5g had two parts: build the override, and have the backend agent read it. It was cut on the checklist first: 5g is the build and its proof, the read is the new step 5g-i for a later round.
- **Frontend, §1.9 step 5g.** `NotchWindow.event()` in `ui/notch.py`, 8 lines: `super().event()` first, its answer returned; at `QEvent.Type.ShowToParent` with the pill in sight (`self.view_collapsed.isVisible()`, the guard of `moveEvent`) the pill asks, `sync_hover()`. `CollapsedView.sync_hover()` is untouched. In `tests/test_pill_pointer.py` the `NOT_BUILT` mark and its two uses are gone and the docstring and the section comment say what is built; the four guard cases are as they were.
- **Its proof, in order.** Before: 35 passed, 6 expected failures in that file. Marks off, no override: 6 failed, 35 passed. Override in: 41 passed; suite 1399 passed. Mutants by the agent on the file, restored after each: the override out, the same 6 fail; `Show` for `ShowToParent`, 8 fail (the four cases of a pill moved under the cursor while hidden, and the four guard cases of a lit pill moved away while hidden); **the `isVisible()` guard out: 1399 pass, nothing fails.**
- **Found: the guard is not pinned.** The agent stopped there and proposed a test, as briefed, and wrote none. It is the new step 5g-ii (frontend, tests only): a window hidden with the panel open and shown with the cursor over the hidden pill's place. It may turn out that the pill's `hideEvent` already puts it at rest and the test cannot fail; the step then says so, and whether the guard is needed is the lead's decision.
- **Backend, the Ctrl+C line's step 6d.** `assert net.isActive()` in `tests/test_review_fixes.py`, inside the `try` right after `run_app()` returns: the `finally` stops the net, so after it the answer would always be no. The gap shown first on a copy with the handler of `ui/notch.py` line 974 made `lambda *_: None`: the old test passed in 2.9 seconds. With the assertion that copy fails at the new line in 3.0 seconds; the real handler passes in 0.1 seconds. 48 tests in the file as before.
- **The lead's check.** Both diffs read. Suite on the real tree: **1399 passed**, 0 failed, no expected failure, 21.0 seconds. On a copy under `.pytest_cache/`: the override out fails the same six cases by name; the do-nothing handler fails the Ctrl+C test at `assert net.isActive()`. The copy is deleted.
- **A slip of the lead's own, for the next copy.** The first two copies stopped at collection: the tests read `.env.example` and `context/context.md`. A copy needs `core/`, `ui/`, `tests/`, `context/`, `main.py`, `pyproject.toml`, `.env.example`, `.gitignore` and the two requirements files; without the documents four tests skip (1395 passed, 4 skipped on an unchanged copy).
- **Seen while one agent ran beside the other.** The backend's full run met the frontend's file mid-change (6 failed, all in `tests/test_pill_pointer.py`); it reported its own file apart, as briefed. The lead's run after both were done is the one counted.
- **Not verified.** A real display: the order of Qt's events at show has been seen offscreen only (added to step 13's list). The backend agent's read of the override (step 5g-i).
- **Documents.** Checklist: steps 5g and 6d ticked with their proof, 5g-i and 5g-ii new, step 13's list one item longer, the four places that named six expected failures put right, one paragraph in the head. Walkthrough: the count, the table of test files, the note on expected failures, a "Built" paragraph under the design table, lesson 314. This journal: row 98, this entry, a row in Appendix C. `PREFERENCES.md`: not changed; the owner's words on size are its section 5 as written.

### What is next

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 5g-ii: pin the guard of `NotchWindow.event()` | frontend | Found in this round; one test |
| 2 | §1.9 step 5g-i: read the override as a second pair of eyes | backend | Cut from step 5g; a read, no code |
| 3 | The Ctrl+C line, step 6c: one `once()` in `tests/fakes.py` | backend | Three copies of the same six lines |
| 4 | §1.9 step 6: the veil on a tab switch | frontend | The first animation of the owner's motion request that would be seen; to be looked at for size first |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1399 passed**, no expected failure, 42 test files. Checklist: **240 done, 193 open, of 433** (steps under a line are not counted lines).
- Changed in this row: `ui/notch.py`, `tests/test_pill_pointer.py`, `tests/test_review_fixes.py`, and the three living files.
- Not committed. Nothing is running in the background, nothing is scheduled; the two agents are finished and idle.

## 2026-11-29 — New checkout set up (`alfred-v2`); the `alfred-edit` rounds are in `main`, and the origin has a new name (no code changed)

A setup session in a fresh checkout, `alfred-v2` (origin `ashu-s1ngh/alfred_v2`), `main` at `45feeda`, clean working tree. No code file was edited. The owner sent two messages: "we should have a preferences file. Look that up and see all the preferences that are stored there. We are going to use those other rules for this chat", then "set up the environment and all".

- **The rules were read, not restated.** `PREFERENCES.md` (93 lines, eight sections) was read whole in the first turn and applies here as written. Nothing in it was edited: no rule was given or changed.
- **What `45feeda` contains.** Timeline rows 91 to 96, the whole working tree of `alfred-edit` (`git show --stat 45feeda`: 17 files, 1,003 lines added, 74 removed): `ui/notch.py`, `ui/motion.py`, `core/session.py`, the ten files under `tests/`, `PREFERENCES.md` and the three living files, the list of the wrap-up entry file for file, none new. `git ls-remote origin main` gives the same commit; there is no other branch and no stash; 18 commits in all.
- **Found: the origin is `ashu-s1ngh/alfred_v2`.** The earlier checkouts had `ashu-s1ngh/alfred`. The history is the same one (`b9cdb7e` is the parent). No living document names the origin in a command, so nothing else was changed for it. **Not verified:** whether the old repository is still kept in step; nothing outside this repo root was opened.
- **Rows above are left as written.** Rows 91 to 96 keep "not committed", which was true when they were written. The commit is recorded in row 97, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **The scratch tools of `alfred-edit` did not travel**, as its wrap-up said they would not: this checkout had no `.pytest_cache/` at all. The entries of rows 92 to 95 say in words what each proof was.
- **`main` still lacks rows 57 to 62.** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. This row is 97 and the next lesson 314; 57 to 62 and 198 to 209 stay free.
- **Read against the code.** 42 test files; 3,913 lines in `core/`, `ui/` and `main.py` (3,891 at row 91).
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts. `.venv` is 266 MB and ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -p no:cacheprovider`, run once in the foreground: **1393 passed, 6 expected failures, 0 failed**, offline, 21.2 seconds, peak memory 210 MB. It matches row 96.
- **No rule exception.** Nothing was written or read outside the repo. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed, nothing is left running.
- **Checklist totals recounted.** 193 open and 239 `[x]` lines, which with the one indented line is 240: **240 done, 193 open, of 433**, the figures of row 96, now the committed ones. By section, open lines: §1 46, §2 56, §3 24, §4 58, §5 8, §7 1.
- **The walkthrough was read where it counts and not changed.** Its setup recipe, run commands and counts (1393 and 6, 42 files) agree with the tree; no new lesson.

### What is next

The order of the `alfred-edit` wrap-up below still stands; nothing is started before the owner says so, and no agent exists in this chat yet.

| Order | Step | Who |
| :--- | :--- | :--- |
| 1 | §1.9 step 5g: the window asks for the pill once it has been shown | frontend |
| 2 | The Ctrl+C line, step 6d: `assert net.isActive()` | backend |
| 3 | The Ctrl+C line, step 6c: one `once()` in `tests/fakes.py` | backend |
| 4 | §1.9 step 6: the veil on a tab switch | frontend |

Waiting for the owner, unchanged: the choice on L1 step 3b-vii; a look on a real display; the commit of `alfred-next` (rows 57 to 62).

### Status at the end of the session

- Suite: **1393 passed, 6 expected failures**, 42 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent exists in this chat.

## 2026-11-29 — The `alfred-edit` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "start wrapping up the project. Check for any background tasks, automations, recurring tests, scheduled tasks, or whatever you made, and don't leave any of them. ... If there is any promise you made, like you will do something and you did not do it, then just fulfill them."

- **Nothing was running, and nothing was there to delete.** Asked of the tools, not assumed: no background task or monitor in this chat; no routine in this chat and none in the account; the two agents (`frontend`, `backend`) are finished and idle; `ps` shows no pytest, busy loop or runner script of this repo. No routine, scheduled test or monitor was ever made in this chat. No stash, no branch besides `main`.
- **Promises.** None was open. What the lead said it would do (check each agent's task before sending the next, write the documents when a round was in) was done in the same round, four times. One conditional offer, to move the harness step to the frontend if the owner had meant that, was not taken up. The "Next" lists at the end of each reply are information, by the owner's own rule, and were not started.
- **Checked at the end.** The suite once more: **1393 passed, 6 expected failures**, 19.9 seconds, peak memory 207 MB; 1399 collected; 42 test files. Checklist recounted: 193 open and 239 `[x]` lines, with the one indented line **240 done, 193 open, of 433**. The file table of §3 sums to 1399. `git status`: 17 files modified, none new, `main` still at `b9cdb7e`.
- **The documents read against the code; two living cells put right.** The walkthrough's design table for the pill still named `CollapsedView._sync_hover()`; the method is `sync_hover()` since step 5d. Its repository map did not name `OVERSHOOT` in `ui/motion.py`. `TESTING_MANUAL.md` says nothing of the cursor fixture or of the expected failures: noted under the open §5 line, not edited.
- **What this chat did (rows 91 to 95).** Set up the checkout. Four rounds of two tasks for each agent, sixteen tasks, each checked by the lead with mutants on a copy. The pill: lit only while the cursor is really over it (asked on enter, at a resize, at a move of the window), and the test harness answers for the cursor in every test. Motion: the bounce's overshoot written once, its check pinned at the edge and at half a pixel, the quit request among the ends of a window. A refusal about a broken sample says it is the sample, also pinned at `main()`'s line. The test suite: the Ctrl+C test's race found and fixed, four tests that left timers posted in the application made to take them back, a harness test that passed only after others made to pass alone. The suite grew from 1350 to 1393.
- **What the owner asked for and is still not built.** The animations themselves (§1.9 steps 6 to 12): this chat built none of them. Of the motion request the app has the switch, the held buttons and the pill's answer to the pointer. Step 6 (the veil on a tab switch) is the first that would be seen.
- **Not committed, and the commit is the owner's.** Modified, code: `ui/notch.py`, `ui/motion.py`, `core/session.py`. Tests: `tests/conftest.py`, `tests/test_best_practice_audit.py`, `tests/test_close_quits.py`, `tests/test_context_location.py`, `tests/test_harness_holds_widgets.py`, `tests/test_main.py`, `tests/test_motion.py`, `tests/test_pill_pointer.py`, `tests/test_review_fixes.py`, `tests/test_session.py`. Documents: `PREFERENCES.md` and the three living files. 13 files of code and tests, 567 lines added and 43 removed; with the documents 17 files.
- **What does not travel.** `.pytest_cache/` (16 MB, ignored): the lead's record scripts `record_row91.py` to `record_row96.py` with their backups, the backend agent's four runner scripts and its logs. The entries of rows 92 to 95 say in words what each proof was, so a later checkout can run them again. The two agents exist in this chat only; a new chat starts its own two.
- **Possibly outside the repo, from row 92:** macOS may hold crash reports of the fourteen runs that ended with exit 139. Nobody looked.

### What is next, in the order the lead would take it

Information, not a promise; nothing is started before the owner says so.

| Order | Step | Who | Why here |
| :--- | :--- | :--- | :--- |
| 1 | §1.9 step 5g: the window asks for the pill once it has been shown (`ShowToParent`) | frontend; the backend reads it | Decided, its ten tests are written, six of them wait as expected failures |
| 2 | The Ctrl+C line, step 6d: `assert net.isActive()` | backend | One line; today a handler that does nothing passes that test |
| 3 | The Ctrl+C line, step 6c: one `once()` in `tests/fakes.py` | backend | Three copies of the same six lines |
| 4 | §1.9 step 6: the veil on a tab switch | frontend | The first animation of the owner's motion request that would be seen |
| 5 | §1.9 steps 4c and 4a; the harness line's step 2; L1 3b-xi (read first) and 3b-xiii | either | Small, each written to be done cold |
| 6 | The Ctrl+C line, steps 3 (the lead decides first) and 4 (a search); the pile-up line's steps 3 and 4; font steps 3 to 7 | either | Older, none urgent; the pile-up tools must be written again first |

### What waits for the owner

- The choice on L1 step 3b-vii (a live call on the sample's demo prices: leave it, mark it during a call, or refuse the start; the lead's pick is to mark it).
- The commit of rows 91 to 96, and a push, so that the next checkout has this work.
- A look on a real display: the held buttons, the lit pill, and what a real `show()` does (step 5g); a real Mac with "Reduce motion" on.
- The commit of `alfred-next` (rows 57 to 62 are still not in `main`).

### Status at the end of the session

- Suite: **1393 passed, 6 expected failures**, 42 test files. Checklist: **240 done, 193 open, of 433**.
- Changed in this row: the journal (this row and entry), one paragraph and one note in the checklist, two cells in the walkthrough. No code, no test, no rule.
- Not committed. Nothing is running in the background, nothing is scheduled, and no agent is at work.

## 2026-11-29 — A fourth round: a probe that stopped a wrong design, half a pixel of bounce, and two safety nets taken back (checklist §1.9 steps 5f and 2c; §3, the Ctrl+C line, steps 6a and 6b)

The owner: "front end gets 1.9, step 5F, and step 2C and the backend gets Control+C line, step 6A, and 6B." The same two agents, by message; each second task after the lead had checked the first. No file under `ui/`, `core/` or `main.py` changed in this round.

### Frontend, first: a hidden window shown under the cursor (§1.9 step 5f, a probe)

- **The step as written:** tests first; `ui/notch.py` only if they fail, and then the pill's `showEvent` asks where the cursor is (the lead's design).
- **What the probe showed (runs).** The app never hides its window: the only `show()` is in `run_app()`; the hotkey opens and closes the panel. `reposition()` does move a hidden window. Hidden, moved under the cursor, shown: the pill stays dark (the window's move arrives at `show()` while the pill is not yet in sight, so the guard of step 5d skips it; the pill then gets a show event and no resize). Hidden, moved away from the cursor, shown: at rest, by the pill's `hideEvent`. Hidden and shown at the same place under a resting cursor: dark.
- **The lead's design is wrong, by a run.** With `sync_hover()` in the pill's `showEvent`, the same-place cases pass, the moved-under cases still fail, and the four moved-away cases, which pass today, fail: the pill is lit with nothing over it. The cause, from a second probe: a hidden window that was moved keeps its native window at the old place until `show()` is nearly done, and `mapFromGlobal` goes by the native window. It is right from the window's `ShowToParent` event on.
- **The agent stopped there,** with the suite green and two designs tried on a copy only (each makes all ten cases and the whole suite pass): X, `sync_hover()` works from the widgets' own geometry; Y, the window asks for the pill at `ShowToParent`, with the guard of `moveEvent`.
- **The lead's decision: Y, as a new step 5g, not built in this round.** Y leaves the accepted expression of step 5c alone; X replaces it and cannot be checked offscreen for scaling or several screens. Y leans on the order of Qt's events at show, seen offscreen only: a look on a real display joins step 13. The gap errs to dark and heals at the first move of the pointer, and the app does not hide its window, so it can wait for its own step.
- **In the suite now.** `tests/test_pill_pointer.py`, 31 to 41 collected. `test_a_lit_pill_whose_window_is_hidden_and_moved_away_is_at_rest_when_shown` (4 cases) passes and guards. `test_a_pill_shown_under_the_pointer_after_its_hidden_window_moved_is_lit` (4) and `test_a_pill_hidden_and_shown_again_under_a_pointer_that_rests_is_lit` (2) are marked `NOT_BUILT`: `pytest.mark.xfail(strict=True)`, new to this repo. The run says "6 xfailed" and stays green; the day step 5g is built those cases fail until the two marks are deleted. The lead changed one word in the reason string, so that it names step 5g.
- **Checked by the lead.** With the `showEvent` line on a copy: 6 failed (the four guard cases, and the two same-place cases as unexpected passes of a strict mark), 31 passed, 4 expected failures: the agent's table. The agent's mutant: with `hideEvent` no longer putting the pill at rest, the guard fails with 14 other cases.

### Backend, first: the window-close test takes back its timers (§3, the Ctrl+C line, step 6a)

- **The change, `tests/test_close_quits.py`, one test.** `test_run_app_returns_when_its_window_is_closed` makes its two timers with a local `once(after_ms, slot)` and stops both in the `finally`, beside the font. Its assertions are unchanged.
- **Proofs, on copies.** A 4-second app run right after the test: 3067 and 3059 ms before, 3983 and 3966 ms after. With a `run_app()` that raises once before its loop: `close_the_notch` raised `StopIteration` in the same test's own event processing (a second report on that test) and reached no later test, before or after the change; after it, no extra error. Alone 10 of 10, the file 5 of 5. With the quit taken out of `closeEvent`: the test fails on `[True] == []` after 2.9 seconds.
- **The agent's full-suite runs failed in `tests/test_pill_pointer.py` only** (8, then 6): the frontend's probe half-done, as the brief had said it might. With that file left out: 1356 passed.
- **Checked by the lead,** when both were out: a 4-second app run after the test, 2 passed as built and cut at about 3 seconds with the old test; the `closeEvent` mutant, 1 failed after 2.92 seconds.

### Frontend, second: a bounce half a pixel longer than the room (§1.9 step 2c)

- **The test.** `test_a_bounce_half_a_pixel_longer_than_the_room_does_not_fit` in `tests/test_motion.py` (48 to 50): the room is the need rounded down (expects `OutCubic`) and rounded up (expects `OutBack`).
- **No skip, on any machine.** The brief offered 0.5 for an odd way, 0.25 for a way that is 2 mod 4, or a skip. The agent wrote the rule in one line: the overshoot is `0.5 / (way & -way)`, half of one over the largest power of two that divides the way. It is always a power of two, so exact in binary, and the need is always a whole number of pixels and a half. Today: way 509, overshoot 0.5, need 254.5, rooms 254 and 255. The test asserts before the window opens that the need's fraction is exactly 0.5, that the code's room expression gives the room, and that the code's left side equals the need.
- **Proof.** Both cases pass on today's code. On a copy: `int(...)` on the left side fails the short case; `math.ceil(...)` fails nothing, as expected (the same rule for whole-pixel rooms); `round(...)` fails the short case; `<` still fails the edge case of step 2b. The lead's two: `int(...)` and `<= room + 0.5` each fail the short case. Suite 1393.

### Backend, second: the Ctrl+C test of `run_app()` takes back its timers (§3, the Ctrl+C line, step 6b)

- **The change, `tests/test_review_fixes.py`, one test.** `test_run_app_quits_on_ctrl_c_and_restores_the_previous_handler`: the same cure, the helper local again. Its three assertions are unchanged.
- **Proofs, on copies.** A 4-second app run right after it: 2888 and 3027 ms before, 4147 and 3943 ms after. With a `run_app()` that raises once: the Ctrl+C posted at 0 ms did not interrupt the run, as had been read; it fired in the same test's event processing, was swallowed there and reported as an error on that test, and the process ended with exit code 130 under a normal pytest summary (3 of 3). After the change: one failure, exit code 1. Alone 10 of 10, the file 5 of 5. With `run_app()` not installing its handler: the test fails on `seen[0] is not before`, at the 3-second net.
- **Checked by the lead.** A 4-second app run after the test: 2 passed as built, cut at 2.9 seconds with the old test.
- **Found by a run:** a handler that is installed and does nothing passes this test, at the net (step 6d).

### Found and not built

- **§1.9 step 5g:** the window asks for the pill at `ShowToParent` (decided above).
- **The Ctrl+C line, step 6c:** one `once()` in `tests/fakes.py` for the three tests that each have their own. **Step 6d:** `assert net.isActive()` after `run_app()` returns.
- **Not on the checklist, said here:** exit code 130 with a normal pytest summary whenever a `KeyboardInterrupt` is swallowed inside a Qt slot (5 of 5 in the agent's runs; the two unexplained 130s of rows 92 and 93 have this shape; where the code is set was not looked for, and it only shows when something has already failed). In `tests/test_close_quits.py`, `take_back_the_quit` and `an_event_loop_runs` post a zero-delay shot and run the loop at once; a leftover is possible only if that loop does not run, and is harmless as read. The bounce test stands on halves: a need with another fraction (50.3 rounded down) is caught by the same rule but not by a case of its own. `reposition()` moves a hidden window, which harms nothing while the app never hides it.

### Status at the end of the session

- Suite: **1393 passed, 6 expected failures** (1399 collected), 42 test files, about 20 seconds, peak memory 208 MB. Checklist: **240 done, 193 open, of 433**.
- Changed since row 94, tests only: `tests/test_pill_pointer.py`, `tests/test_motion.py`, `tests/test_close_quits.py`, `tests/test_review_fixes.py`. Documents: the three living files. `PREFERENCES.md` is unchanged: no rule was given or changed.
- Not committed; the commit is the owner's (rows 91 to 95 are in the working tree: 3 code files, 10 files under `tests/`, the four documents). Nothing is running in the background. The two agents are idle and get more work only at the owner's word.

## 2026-11-29 — A third round, the tasks named by the owner, tests only: the edge of the bounce, the quit request among a window's ends, a harness test that needed others before it, timers a test takes back (checklist §1.9 steps 2b and 4b; §3, the harness line, step 1; §3, the Ctrl+C line, step 5)

The owner: "1. Step 2B and Step 4B to frontend, and Step 1 of the new harness line. 2. Control c line Step 5 to backend." Read as the lead's last list, two tasks for each agent: 2b and 4b to the frontend, the harness step and step 5 to the backend. The owner was told this reading in the first reply, with the offer to move the harness step; no correction came. The same two agents, by message. Each second task went out after the lead had checked the first. The lead's decision for the harness step was written on its checklist line before the task went out. Every task was tests only: no file under `ui/`, `core/` or `main.py` changed in this round.

### Frontend, first: the edge of the bounce check (§1.9 step 2b)

- **Why.** `bounce = opening and (way) * motion.OVERSHOOT <= room`. With `<=` made `<` no test failed (row 92).
- **The test.** `test_a_bounce_that_just_fits_is_kept_and_one_a_pixel_too_long_is_not` in `tests/test_motion.py` (44 to 46): room for exactly the bounce expects `OutBack`, one pixel short expects `OutCubic`.
- **The numbers, and why not the brief's.** The way (open 591 minus pill 82) is 509 pixels, an odd number: 509 times 0.25 or 0.5, which the brief suggested, is no whole number, and 509 times 0.1 is 50.900000000000006. The agent set the overshoot to 1.0: exact in binary, and the product is then the way itself, whatever the way is on another machine. Room 509 and 508; the stand-in screen is 1105 and 1104 pixels high. The test asserts, before the window opens, that the code's own room expression gives the room and that the left side equals the way without rounding; after opening, that nothing was capped.
- **Proof.** Both cases pass on today's code, as they should. On a copy: `<` fails the edge case; `<= room + 1` fails the one-pixel-short case (the agent's two); `<= room - 1` fails the edge case (the lead's third). Suite **1385**.
- **Found:** the left side rounded down with `int(...)` passes every test (step 2c).

### Backend, first: a harness test that passed only after others (§3, the harness line, step 1)

- **The fault.** `-k NeverLoadedQt` gave 1 error: `ModuleNotFoundError` at `ui/motion.py` line 14. The test's class fixture `qt_core_not_loaded` puts `None` at `sys.modules["PyQt6.QtCore"]`; it is set up before the per-test fixtures, and `motion_off` then imports `ui.motion` for the first time. `--setup-show` gives the order: `qt_core_not_loaded`, `cursor`, `held_widgets`, `hermetic`, `motion_off`.
- **The decision (the lead).** The fixture loads what the harness's per-test fixtures need before it hides Qt; `tests/conftest.py` is not made to forgive a missing Qt for one test's sake.
- **The change.** Two imports in `qt_core_not_loaded` (`tests/test_harness_holds_widgets.py`): `PyQt6.QtGui` and `ui.motion`. The second is the cure. The first is for the `cursor` fixture and is not needed today, because the test file loads QtGui at its top; in a process where QtGui is not loaded and QtCore is hidden, `cursor`'s import fails the same way (a scratch run).
- **Checks.** The command: 1 error before, 1 passed after. Each of the file's 15 tests alone, one process each: 15 pass. The file: 15 passed. With the `ui.motion` line out the error is back (also the lead's rerun). The test still tests something: with `held_widgets`' teardown made to use `sys.modules["PyQt6.QtCore"]` without asking for `None`, or to import it, the test errors, alone and in the file.
- **Found:** `from PyQt6 import QtCore as core` in the teardown gets past the test (step 2 of the line).

### Frontend, second: the quit request among the ends of a window (§1.9 step 4b)

- **One rule narrowed for this task.** "Never send a quit request in a test" became "only through `OS_REQUESTS` / `quit_request`", the helper of row 89 that takes the quit back.
- **The change, `tests/test_motion.py` only.** `ENDS` is `close()`, `shutdown()` and all of `OS_REQUESTS`: five ends. The guard: `len(ENDS) == 5` and the quit request is `quit_request` itself, so a request renamed, dropped or added, or a quit request that is no longer the helper, fails at import. The comment says what is true now. Two new cases (46 to 48).
- **What the tests need.** Nothing more. By runs: a plain `app.quit()` with no loop running does no harm; the quit request does, and the helper takes it back (an event loop runs afterwards; with the take-back patched out for one call, none does).
- **Checks.** The two tests for all ends: 10 passed. `tests/test_motion.py` right before `tests/test_nonblocking_stop.py`: 61 passed in 0.72 seconds (the lead: 0.79). The full suite in the default order and with `tests/test_motion.py` first: **1387 passed**, about 20 seconds. On a copy with `shutdown()` stopping no animation: `test_a_window_that_ends_leaves_no_animation_running_under_it` fails for all five ends (the lead's rerun too). On a copy with `take_back_the_quit` a no-op: the pair passes 58, fails `test_stop_button_does_not_wait_for_a_slow_call`, and the test after it hangs until the 100-second limit.
- **Found:** the pulse test fails without `set_pulsing(False)` only for the `shutdown()` end; for the four closing ends the pill's own hide puts the dot right (step 4c).

### Backend, second: the slot-error test takes back what it posts (§3, the Ctrl+C line, step 5)

- **The fault, run before it was fixed.** `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running` posted `QTimer.singleShot(0, failing_slot)` and `QTimer.singleShot(100, qapp.quit)` before `run_app()`. On a copy where `run_app()` raises once before its loop: the failing slot does not reach a later test (it fires in the same test's own event processing and shows as a second report on that test); the quit does nothing to following tests that only wait (3 of 3); it ends the app's run in a following test that runs the app within 100 ms (at 103, 100 and 88 ms where 300 was asked). In today's order the next two tests run no app loop, so nothing is disturbed as things stand.
- **The change, `tests/test_best_practice_audit.py` only.** A local `once(after_ms, slot)` makes a single-shot `QTimer` object; `run_app()` is in a `try` and the `finally` stops both timers. The three assertions and their order are unchanged.
- **Proofs.** On the failing copy after the change the next test runs 316, 305 and 288 ms. Unchanged code: the test alone 10 of 10, the file 5 of 5. With the exception hook not installed in `run_app()`: the test fails 3 of 3 ("Unhandled error" not logged). Suite 1387, twice.
- **Checked by the lead.** A scratch pair on a copy (the slot test's body with a `run_app` that raises, its exception kept as pytest keeps a failed test's traceback; then an app run that asks for 300 ms): as built, 2 passed; with the two stops taken out the app run ends at about 90 ms; with the old test the same. The lead's first try kept no reference to the exception, and then the timers died with the frame and nothing leaked: the stops matter exactly when a test fails, which is when pytest keeps the frame. The hook mutant rerun: 1 failed, 1 error.
- **Found:** two passing tests in other files leave a 3-second safety-net quit posted on every run (steps 6a and 6b).

### Found and not built

- **§1.9 step 2c:** a bounce a fraction of a pixel too long (`int(...)` on the left side passes).
- **§1.9 step 4c:** what the pulse test checks for each end.
- **The harness line, step 2:** `from PyQt6 import QtCore` gets past the test of a run that never loaded Qt.
- **The Ctrl+C line, steps 6a and 6b (by a run):** `tests/test_close_quits.py::test_run_app_returns_when_its_window_is_closed` and `tests/test_review_fixes.py::test_run_app_quits_on_ctrl_c_and_restores_the_previous_handler` each leave a 3-second quit posted: a 4-second app run right after either ended at about 3.04 seconds. The second also posts a Ctrl+C at 0 ms (read).
- **Not on the checklist, said here:** the quit-safety of the suite rests on one helper's `finally`; the subprocess scripts (`tests/fakes.py`, `tests/test_review_fixes.py`) post inside a child process and reach no other test (read); whether other files have tests that fail when selected alone was not searched.

### Status at the end of the session

- Suite: **1387 passed**, 42 test files, about 20 seconds, peak memory 201 MB. Checklist: **240 done, 193 open, of 433**.
- Changed since row 93, tests only: `tests/test_motion.py`, `tests/test_harness_holds_widgets.py`, `tests/test_best_practice_audit.py`. Documents: the three living files. `PREFERENCES.md` is unchanged: no rule was given or changed.
- Scratch, ignored: `.pytest_cache/backend/` now holds only the runner scripts and the logs (the agent deleted its copies of the tree); the lead's record scripts and backups.
- Not committed; the commit is the owner's (rows 91 to 94 are in the working tree: 3 code files, 8 files under `tests/`, the four documents). Nothing is running in the background. The two agents are idle and get more work only at the owner's word.

## 2026-11-29 — A second round of two tasks for each agent: the pill asks when its window moves, the harness answers for the cursor, the Ctrl+C test no longer races, `main()`'s line pinned for a named sample (checklist §1.9 steps 5d and 5e; §3, the Ctrl+C line, step 2; §4, L1 step 3b-xii)

The owner: "assign the two tasks to frontend and the two to backend and carry on. Also keep the documents updated." The same two agents, by message; no new agent. The tasks were named to the owner first. Each agent's second task went out after the lead had checked its first. The lead's decision for step 5d was written on its checklist line before the task went out. The lead ran nothing in the tree while an agent was in it.

### Frontend, first: the pill asks when its window moves (§1.9 step 5d)

- **The gap.** A window moved to a place of the same size (the screen changes under a closed pill) sends the pill no resize, no enter and no leave: a lit pill stayed lit with nothing over it, a dark one stayed dark under the cursor.
- **The decision (the lead).** The window's `moveEvent` asks, not `reposition()`, so every way a window moves is covered; only while the pill is in sight.
- **The change.** `NotchWindow.moveEvent` in `ui/notch.py` calls `view_collapsed.sync_hover()` if the pill `isVisible()`. The pill's method is now public (`sync_hover`), with its two call sites of step 5c.
- **A probe first.** Offscreen, `move()` and `setGeometry()` to a new place deliver the window's `moveEvent` at once, before any `processEvents()`. A hidden window gets it only when it is shown again.
- **The tests.** `tests/test_pill_pointer.py`, 19 to 31. Three tests, each with motion off and on and by two routes: a bare `window.move()`, and the real one (the primary screen replaced, `availableGeometryChanged` emitted, `reposition()` moves the window; the helpers come from `tests/test_screen_changes.py`). A lit pill moved away is at rest with no leave sent; a pill moved under the cursor is lit with no enter sent; a move of the open panel does not light the pill behind it.
- **Failed first.** 8 failed, 23 passed against the old code. The four hidden-pill cases passed then (nothing asked at a move) and failed once `moveEvent` existed without its guard, together with two cases of step 5c.
- **Checked by the lead.** Suite **1378 passed**. Four mutants on a copy: `moveEvent` asks nobody (8 fail), the guard removed (6 fail), the guard inverted (14 fail), the resize check of step 5c removed (2 fail, the motion-off cases).

### Backend, first: the Ctrl+C test starts its clock when the app is ready (§3, the Ctrl+C line, step 2)

- **The change, `tests/test_best_practice_audit.py` only.** `QTimer.singleShot(0, ctrl_c.start)` in place of `ctrl_c.start()`: the 0.1 seconds count from inside the event loop, after `run_app()` has installed its handler, and the signal still comes from a thread that is not Qt's. In the `finally`: `ctrl_c.cancel()`, then `join()` only for a timer that was started. The `< 2.5` bound is measured as before, from before `run_app()`.
- **The `cancel()` is the agent's addition, and it is right.** The brief asked for "join only if started". With only that, a `run_app()` that fails before its loop leaves the start posted in the application; the next event loop starts the timer, and 0.1 seconds later SIGINT reaches a later test with no handler. Shown on a copy where `run_app()` raises once: without `cancel()` the run is cut off with exit 2 (3 of 3); with it one test fails and the others run, exit 1 (3 of 3).
- **Where the slot fires.** Inside `app.exec()` (`ui/notch.py`, `return app.exec()`), handler installed, window shown, 78 to 95 ms after the post (5 of 5, a scratch test). `core/`, `ui/` and `main.py` have no `processEvents`, `sendPostedEvents`, `QEventLoop` or second `exec` (read), so nothing during construction can deliver it early.
- **The agent's proofs, on copies of HEAD with the new test file.** With a 50 ms sleep before the handler is installed: the old test passes 0 of 10 (exit 2 nine times, exit 130 once), the new one 10 of 10. On unchanged code: 20 of 20 alone, 20 of 20 beside two busy loops (the brief's bound). With the wake timer taken out of `run_app()`: 0 of 3, failing the bound at about 5 seconds.
- **Checked by the lead, on a copy of the working tree.** New test 5 of 5; with the sleep 5 of 5; old test with the sleep exit 2 three times of three; wake timer out, 1 failed at 5.28 seconds; the timer started at once again with the sleep, exit 2. Suite 1378.

### Frontend, second: the cursor is where a test says, in every file (§1.9 step 5e; tests only)

- **Why.** The pill asks `QCursor.pos()` on enter, at a resize and at a move. Only the pill's test file answered for it; every other file got the machine's cursor, which on a real display is the pointer of whoever runs the suite.
- **The change.** `tests/conftest.py`: `FAR`, the plain helper `cursor_to(point=None)`, and the autouse fixture `cursor`, which puts the cursor far away and replaces `QCursor.pos` through its own `MonkeyPatch.context()`. The place is kept as plain x and y, so the module still loads no Qt of its own; the `QPoint` is built when the cursor is asked. `tests/test_pill_pointer.py` lost its own fixture and imports `cursor_to`; no assertion changed, still 31.
- **Two new tests, in `tests/test_harness_holds_widgets.py` (13 to 15).** A stand-in for the machine's pointer rests where the pill is: a window made there has an unlit pill and the machine was never asked. A cursor a test places is where the pill finds it (placing alone lights nothing; a move under it does). Both failed first.
- **One point of the brief not met to the letter.** "`QCursor.pos` replaced only in `tests/conftest.py`": the stand-in for the machine is a second replacement, in the harness's own test file, set up under the harness's. The other way to move the machine's cursor is `QTest.mouseMove`, which sets the cursor's position. Accepted.
- **Tests with no window.** `tests/test_quoter.py` and `tests/test_store.py` alone: 123 passed with the old and the new harness, the same six `PyQt6` modules loaded (the autouse `motion_off` already imports `ui.motion`), no application. The suite is not slower (about 20 seconds).
- **Checked by the lead.** Suite **1383 passed**, peak memory 199 MB. Three mutants on a copy, harness and pill files: the replacement taken out (31 fail, both new tests among them), the cursor not put far away at a test's start (18 fail), `cursor_to` placing nothing (30 fail).

### Backend, second: `main()`'s line for a sample that the variable names (§4, L1 step 3b-xii; tests only)

- **The change, `tests/test_main.py` only.** The parameter of `test_a_live_start_is_refused_with_one_line_when_the_context_folder_gives_no_file` is the pair (named by the variable, it is the sample): the old two values keep their names, and the third is `variable names the sample`. 26 to 29. A spy on `core.session.build_session` records what `main()`'s own settings say, asserted in all nine cases; the output carries no temp path.
- **"Failing first" for a rule that is already right.** The three new cases pass on today's code. On a copy with the rule made too wide (`if sample is True:`), exactly those three fail (`ALFRED: the sample context folder was not found; check ALFRED_CONTEXT_DIR`), and the file without them passes. With the rule taken out, the three old no-variable cases fail and the new ones pass.
- **Checked by the lead.** Both mutants rerun on a copy: 3 failed, 26 passed each. Suite 1381 with it.

### Found and not built

- **§1.9 step 5f (read):** a hidden window that is moved and then shown under the cursor; a probe first.
- **The Ctrl+C line, step 5 (read):** `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running` posts two timers before `run_app()` and takes neither back.
- **A new open line in §3 (run, by the agent and by the lead):** `TestARunThatNeverLoadedQt` gives an error when selected alone (`-k NeverLoadedQt`), because `motion_off` imports `ui.motion` while the test hides `PyQt6.QtCore`. Older than this round.
- **L1 3b-xiii (read):** the per-user folder at `main()`'s line is checked for the unreadable case only.
- **Not on the checklist, said here:** the window still reaches into the pill for `_sync_pulse()`, the pattern the rename removed for `sync_hover`; `cursor_to` keeps its place in a module global, which is fine for one process; on a real display Qt's own enter and leave come from the real pointer, but the pill then asks the harness, so nothing is lit (read, not run on a display); the one exit 130 among the old test's failures is an interrupt swallowed in a Python event filter (`ui/widgets.py` line 94), the same shape as in row 92.

### Status at the end of the session

- Suite: **1383 passed**, 42 test files, about 20 seconds, peak memory 199 MB. Checklist: **239 done, 194 open, of 433**.
- Changed since row 92, code: `ui/notch.py`. Tests: `tests/conftest.py`, `tests/test_pill_pointer.py`, `tests/test_harness_holds_widgets.py`, `tests/test_best_practice_audit.py`, `tests/test_main.py`. Documents: the three living files and `PREFERENCES.md` (section 5, two tasks said again; section 6, the documents said again).
- Scratch, ignored: `.pytest_cache/backend/` (seven copies of HEAD for the Ctrl+C proofs, the runner scripts, the logs), the lead's record scripts and backups.
- Not committed; the commit is the owner's (rows 91 to 93 are in the working tree: 3 code files, 8 files under `tests/`, the four documents). Nothing is running in the background. The two agents are idle and get more work only at the owner's word.

## 2026-11-29 — Two tasks for each agent, one after the other: the pill at rest, the overshoot written once, the Ctrl+C race found, the sample named (checklist §1.9 steps 5c and 2a; §3, the Ctrl+C line, step 1; §4, L1 step 3b-x)

The owner: "assign frontend and backend two tasks each instead of one this time." Read as an order to start the round, and as an exception for this round to the rule of one step per agent (it is written into `PREFERENCES.md` section 5 that way). The tasks were named to the owner before anything was sent. Two agents were started, the only two of this chat: `frontend` and `backend`. Each got its first task, the lead checked it, and only then its second. The first two ran side by side with the backend on a snapshot of HEAD (`git archive`), because its task changed no tracked file; the second two ran in the working tree on files that do not overlap. The lead ran nothing in the tree while an agent was in it.

### Frontend, first: the pill is not left lit after a collapse (§1.9 step 5c)

- **What was wrong (problem 149).** A panel closed with the pointer where the panel was showed a lit pill with nothing over it: the pill is shown at the panel's size, is told the pointer is over it, shrinks, and is never told the pointer has left.
- **The change.** `CollapsedView._sync_hover()` in `ui/notch.py` sets `hovered` to whether `QCursor.pos()` is inside the pill. `enterEvent` calls it in place of setting the property, and a new `resizeEvent` calls it too. `hideEvent` and `leaveEvent` are as they were. No size, no animation, no stylesheet rule changed.
- **The tests.** `tests/test_pill_pointer.py`, 11 to 19. An autouse fixture replaces `QCursor.pos` for the file (far away until a test places it; `QCursor.setPos` is never called). The collapse is the real one: Escape, or a click on the close button, through `window.collapse()` and its geometry animation, with motion off and on. The one hand-made part is the enter that a display would send: the test sends it when `stack.currentChanged` fires, when the pill is 560 by 551 (the agent's probe), before the shrink. Two older tests got one line each that puts the cursor away; their assertions are unchanged.
- **Failed first.** Against the old `ui/notch.py`: 6 failed, 13 passed (the lead's rerun on a copy gives the same six). The 2 new cases that passed first are the guard against clearing too much: a panel closed with the pointer where the pill lands leaves it lit.
- **Checked by the lead.** The diff read; the suite: **1358 passed**. Four mutants on a copy, pill file only: enter lights without asking (2 fail, `test_an_enter_that_arrives_once_the_pointer_has_gone_lights_nothing`); the resize check removed (4 fail, `test_a_panel_closed_under_the_pointer_leaves_a_pill_at_rest`); the cursor's place not mapped into the pill (17 fail); never lit (17 fail). The agent's own five mutants also all failed.

### Backend, first: why the Ctrl+C test fails on some starts (§3, the Ctrl+C line, step 1; scratch only)

- **The cause, by runs (problem 147).** `test_ctrl_c_quits_while_no_python_code_is_running` starts a timer that raises SIGINT after 0.1 seconds and then calls `run_app()`. `run_app()` installs its SIGINT handler only after it has built `NotchWindow`. Measured from the timer's start, the handler is in place after 77 to 82 ms on an idle machine and after 88 to 105 ms beside two busy processes. A signal that arrives first is Python's default: `KeyboardInterrupt` in the middle of `NotchWindow.__init__` (`ui/notch.py` line 120 in the one failure on unchanged code). pytest prints "KeyboardInterrupt", "no tests ran", and ends with exit code 2: not a failed test but an interrupted session, so in a full run every later test is skipped.
- **The counts.** Alone in a fresh process, idle: 0 of 40. A fresh copy of the tree for each run: 0 of 20. Beside two busy loops: 1 of 20 (exit 2). Beside twelve, one for each core: 20 of 20 (exit 139 fourteen times, exit 2 five times, exit 130 once). With `time.sleep(0.05)` before the handler is installed, on a copy: 10 of 10 (exit 2). One run takes about 0.7 seconds.
- **The two failures seen in `alfred-try`** fit a slow first start (the Qt libraries read from disk). That is read, not run: the disk cache cannot be emptied from inside the repo.
- **A fix, tried on a copy and not built:** the test starts its timer from inside the event loop (`QTimer.singleShot(0, ctrl_c.start)`), and joins it only if it was started. 20 of 20 pass idle, beside two loops and beside twelve; with the wake timer taken out of `run_app()` it fails 3 of 3, so it still guards what it was written for. It is step 2 of the line.
- **Checked by the lead.** The logs read (`.pytest_cache/backend/logs/`); rerun on the agent's copies: unchanged 3 of 3 pass, the 50 ms sleep 3 of 3 exit 2, the proposed test 5 of 5 pass. `git status` showed no file of the backend's.

### Frontend, second: the bounce's overshoot is written once (§1.9 step 2a)

- **The change.** `OVERSHOOT = 0.1` in `ui/motion.py`, under `BOUNCE`. `OUT_BACK_OVERSHOOT` is gone from `ui/notch.py`, and `update_geometry()` reads `motion.OVERSHOOT` when the window opens.
- **The lead's brief was wrong on one point, and the agent said so by a run.** The brief said `BOUNCE` is built with 0.1. It is Qt's bare `OutBack`, parameter 1.70158; 0.1 is how far that curve goes past its end (0.1000041, sampled at 10,001 points). So the number cannot be the curve's parameter, and the test that holds them together samples the curve.
- **The tests.** `tests/test_motion.py`, 40 to 44: the name is 0.1 in the table and `ui.notch` has no number of its own; the curve goes as far past its end as the table says, and `SETTLE` does not go past it; whether an opening bounces follows the number, both ways (room for 15% of the way: bounces at 0.1, settles at 0.2; room for 7%: settles at 0.1, bounces at 0.05), with the number changed after the window was made.
- **Failed first.** All 4 before any code; 3 with only the constant added.
- **Checked by the lead.** Two mutants on a copy: a literal 0.1 back in `ui/notch.py` (2 fail, the bounce test) and the table at 0.12 (3 fail, one of them `test_the_bounce_is_kept_where_the_screen_has_room_for_it` in `tests/test_panel_fits_screen.py`). A third, `<=` made `<`, fails nothing: the edge of the check was never pinned, before this step or by it. It is step 2b.

### Backend, second: a broken sample is named as the sample (§4, L1 step 3b-x)

- **The decision, written on the checklist line before the task went out (the lead).** With no variable and the sample in use, the subject of a refusal is `the sample context folder`. With the variable set every line stays as it is, also when the variable names the sample. A settings object that lacks either field gets the plain wording. No path. `main.py` is not edited.
- **The change.** `_context_folder_named()` in `core/session.py`: three returns where there were two.
- **The tests.** `tests/test_session.py`: the table's row for the sample expects the new subject, and the test's name says "per-user or the sample". `tests/test_context_location.py`, 43 to 46: a sample that is missing, empty or unreadable, through `load_settings()` and `build_session()` with `config.SAMPLE_CONTEXT_DIR` pointed at a temp folder (the repository's `context/` is not touched), and the same folder named by the variable keeps the plain line. `tests/test_main.py`: its three no-variable cases point the sample at their temp folder, so they are the sample case; their expected line changed, nothing else.
- **Failed first.** 7 failed, 107 passed in the three files.
- **Checked by the lead.** The rule taken out: 7 fail. The rule made too wide (the sample subject also with the variable set): 4 fail. A third mutant passed every test: a stand-in that says it is the sample and has no variable field got the sample subject, against the decision. The lead added that row to the table in `tests/test_session.py` (42 to 43); the mutant now fails it. A fourth (`sample` truthy and not `True`) passes and is left: the real settings give a bool.

### Found and not built

Each is a step on the checklist, written so it can be done cold.

- **§1.9 step 2b:** the edge of the bounce check (`<=`) is not pinned by a test.
- **§1.9 step 5d (read):** a window moved without a change of size asks nobody where the cursor is.
- **§1.9 step 5e:** only the pill's test file replaces `QCursor.pos`; the other files leave the cursor where the platform has it (offscreen: 10, 10).
- **The Ctrl+C line, step 2:** the test's clock starts when the app is ready. **Step 3 (read):** the app itself has the same window of about 80 ms at start; the lead decides first whether it is worth a change. **Step 4:** a search for other tests that race a timer against the start.
- **L1 3b-xi (read):** what the Privacy tab says of a broken sample. **3b-xii:** a test at `main()`'s line for a sample named by the variable.
- **Not on the checklist, said here:** a pill made where the cursor already rests is lit from the start; that follows from the design. The many places in these documents that quote "the context folder" in older entries are left as written.

### Two things that touched the outside of the repo, or may have

- **Fourteen runs ended with exit 139** under the twelve busy loops: the interrupt landed in a Qt constructor (`ui/tabs.py` line 433) and pytest-qt's exception hook crashed the interpreter. macOS may have written crash reports for them outside the repo. Nobody looked. The second brief forbade load runs, and step 2 of the line says to keep them to two loops.
- **Those loops kept every core busy** for about 20 seconds three times while the frontend agent was testing step 5c. Its results were rerun by the lead afterwards on a quiet machine and hold.

### Status at the end of the session

- Suite: **1366 passed**, 42 test files, about 20 seconds, peak memory 207 MB. Checklist: **238 done, 194 open, of 432**.
- Changed, code: `ui/notch.py`, `ui/motion.py`, `core/session.py`. Tests: `tests/test_pill_pointer.py`, `tests/test_motion.py`, `tests/test_session.py`, `tests/test_context_location.py`, `tests/test_main.py`. Documents: the three living files and `PREFERENCES.md` (section 5, the exception for this round; section 8, motion).
- Scratch, ignored: `.pytest_cache/backend/` (five copies of the tree, the run scripts, the logs), the lead's `record_row91.py`, `record_row92.py` and their backups.
- Not committed; the commit is the owner's. Nothing is running in the background. The two agents are idle and get more work only at the owner's word.

## 2026-11-29 — New checkout set up (`alfred-edit`); the `alfred-try` rounds are in `main`, and their scratch tools are not (no code changed)

A setup session in a fresh checkout, `alfred-edit` (origin `ashu-s1ngh/alfred`), `main` at `b9cdb7e`, clean working tree. No code file was edited. The owner sent three messages: "we have a preferences.md file in the repo. Check that out and we will continue based on those rules", then "What is our progress? Give me the numbers", then "let's speed things up. Set up the environment and all first".

- **The rules were read, not restated.** `PREFERENCES.md` (92 lines, eight sections) was read whole in the first turn and applies here as written. Nothing in it was edited: no rule was given or changed. The first turn did only that, the second counted the checklist, and the environment was made in the third.
- **What `b9cdb7e` contains.** Timeline rows 83 to 90, the whole working tree of `alfred-try` (`git show --stat b9cdb7e`: 19 files, 1,519 lines added, 38 removed): the 15 modified files and the 4 new ones (`ui/motion.py`, `tests/test_motion.py`, `tests/test_pressed_buttons.py`, `tests/test_pill_pointer.py`) that the wrap-up entry listed, file for file. `origin/main` is at the same commit, `git fetch --dry-run` printed nothing, there is no other branch and no stash.
- **Rows above are left as written.** Rows 83 to 90 keep "not committed", which was true when they were written. The commit is recorded in row 91, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **Found: the scratch tools of `alfred-try` did not travel (lesson 277 again).** `.pytest_cache/` is ignored, so this checkout has no `.pytest_cache/crash/` (`leakcount.py`, `chains.py`, `measure.py`, `crashcheck.py`, `quitstate.py`, `quitpair.py`), no copies of the tree and none of the lead's record and mutant scripts. What that costs: the pile-up line's steps 3 and 4 (§3) need the counter and the threshold runner written again first; the entries of rows 84 to 89 say in words what each tool does. The two candidates below need none of them.
- **Found: `main` still lacks rows 57 to 62 (unchanged since row 63).** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. **Not verified:** the `alfred-next` folder was not opened (everything stays inside this repo root). This row is 91 and the next lesson 296; 57 to 62 and 198 to 209 stay free.
- **Read against the code.** 42 test files; 3,891 lines in `core/`, `ui/` and `main.py`. `ui/motion.py` is there, as the checklist says (§1.9 steps 2 to 5b done, 5c and 6 to 13 open).
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, under a 300-second hard limit: **1350 passed, 0 failed, 0 skipped**, offline, 15.8 seconds, peak memory 200 MB. It matches row 90. The suite was run twice; the first run's result line was cut off by the lead's own filter, so only the second is counted.
- **No rule exception.** Install and suite ran in the foreground; nothing was written or read outside the repo. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed.
- **Checklist totals recounted.** 195 open and 236 `[x]` lines, which with the one indented line is 237: **237 done, 195 open, of 432**, the figures row 90 gave for `alfred-try`, now the committed ones. By section, open lines: §1 47, §2 56, §3 25, §4 58, §5 8, §7 1.
- **The walkthrough was read and not changed.** Its repository map, run commands and counts (1350, 42) agree with the tree; no new lesson.

### Candidates for the next item

The first two are the tasks named at the end of the `alfred-try` wrap-up. The owner chooses; nothing is started before that, and no agent exists in this chat yet.

| Rank | Candidate | Where | Read today | Offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Motion step 5c: the pill is not left lit after a collapse with the pointer where the panel was (the cursor's place asked on enter and at each resize) | §1.9; `ui/notch.py` (`CollapsedView`), `tests/test_pill_pointer.py` | The step is written out with the lead's design; `QCursor.pos` is patched in tests, never `QCursor.setPos` | Yes |
| 2 | The Ctrl+C test that failed twice when first in a process, step 1: 40 cold runs, scratch only, to see how often and with what output | §3; `tests/test_best_practice_audit.py::test_ctrl_c_quits_while_no_python_code_is_running` | Not chased since it was found | Yes |
| 3 | L1 step 3b-vii: the owner's choice for a live call on the sample's demo prices (leave it, mark it during a call, or refuse the start; the lead's pick is to mark it) | §4, under the L1 line | Asked in `alfred-base` round 6 and not yet answered; not to be built before an answer that names an option | The owner's decision |

### Status at the end of the session

- Suite: **1350 passed**, 42 test files. Checklist: **237 done, 195 open, of 432**.
- Changed: the journal (this row and entry, Appendix A) and one paragraph in the checklist. No code, no test, no rule.
- Not committed; the commit is the owner's. Nothing is running in the background; no agent exists in this chat.

## 2026-11-29 — The `alfred-try` chat wrapped up: what it leaves, for the owner and for the next chat (documents only)

The owner: "start wrapping up the chat and go ahead with any promises that might be left hanging and I might have missed". Just before, at the owner's word, routines, background tasks, agents and processes had been checked: nothing was running and nothing was there to delete.

- **Promises.** None was open. What the lead said it would do in this chat (check each agent's work, write the documents when a round was in) was done in the same round. The "Next tasks" at the end of each reply are information, by the owner's own rule, and were not started.
- **Checked at the end.** The suite once more: **1350 passed**, 17.0 seconds, peak memory 207 MB. 42 test files. Checklist recounted: 195 open and 236 `[x]` lines, with the one indented line **237 done, 195 open, of 432**. The living counts in the checklist and the walkthrough say 1350 and 42. `git status`: 15 files modified and 4 new, no stash, `main` still at `71c7f41`. No process of this repo is alive.
- **What this chat did (rows 83 to 89).** Set up the checkout. Motion (§1.9): the switch (`ui/motion.py`), which follows the system's reduce-motion setting; every animation under a window stopped when the window ends; a held button looks held; the pill answers the pointer. The test suite: its peak memory from about 930 MB to about 200 MB, and a test that left the application quitting made clean. The owner's rule on size, said again, in `PREFERENCES.md`. The suite grew from 1281 to 1350.
- **Not committed, and the commit is the owner's.** Modified: `PREFERENCES.md`, the three living files, `ui/notch.py`, `ui/theme.py`, `tests/conftest.py`, `tests/test_close_quits.py`, `tests/test_harness_holds_widgets.py`, and the six test files that got `motion_on` (`test_call_failure_visible.py`, `test_panel_fits_screen.py`, `test_pulse_dot.py`, `test_screen_changes.py`, `test_tab_opens_at_focus.py`, `test_toast_keeps_focus_in_view.py`). New: `ui/motion.py`, `tests/test_motion.py`, `tests/test_pressed_buttons.py`, `tests/test_pill_pointer.py`. All four new files belong in the commit; without `ui/motion.py` the app does not start.
- **What does not travel.** `.pytest_cache/` (30 MB, ignored): the agents' tools (`crash/`, `motion2/`), eight copies of the tree, the lead's record and mutant scripts with their backups. The entries of rows 84 to 89 say in words what each tool does, so a later checkout can write them again. The two agents exist in this chat only; a new chat starts its own two.

### What is next, in the order the lead would take it

| | Step | Where | Who |
| :--- | :--- | :--- | :--- |
| 1 | Step 5c: the pill is not left lit after a collapse (a fault the owner can see) | §1.9 | frontend |
| 2 | The Ctrl+C test that failed twice on a cold start: 40 runs, rate and cause | §3 | backend, scratch only |
| 3 | Steps 2a, 4a, 4b: small leftovers of the switch | §1.9 | frontend |
| 4 | Step 6: the tab area arrives under a lifting veil, the first real animation | §1.9 | frontend |
| 5 | Pile-up steps 3 and 4: the `LOCKED` traceback, two harness tests that depend on the collector | §3 | backend |
| 6 | Font steps 3 to 7; L1 steps 2a, 2b, 2c, 3b-vi, 3b-ix, 3b-x | §1.8, §4 | either |

### What waits for the owner

- **A choice:** L1 step 3b-vii, a live call on the sample's demo prices (leave it, mark it during a call, or refuse the start; the lead's pick is to mark it). Asked in `alfred-base`, not answered; nothing is built before an answer that names an option.
- **A look on a real display:** the held buttons and the pill's lit border are proved to differ in pixels, not judged by eye (step 13 of §1.9).
- **A real Mac with "Reduce motion" on, and Windows:** whether Qt's plugin reports the setting there.
- **The commit and push** of this checkout, and still the six rows of `alfred-next` (57 to 62), which are in no commit.

### Found at the wrap-up

- **`TESTING_MANUAL.md` knows none of the test files added since it was written** (`test_buttons_fit_text.py`, `test_context_problem.py`, `test_harness_holds_widgets.py`, `test_motion.py`, `test_pressed_buttons.py`, `test_pill_pointer.py`: none is named in it), and nothing of motion. Noted under the open line in §5 that says the manual is to be checked against the code; not edited.
- **`PREFERENCES.md` said of motion "requested, not built".** One clause now says what is built; the wish itself is as the owner gave it.

### Status at the end of the session

- **Not committed:** rows 83 to 90 and everything in them, as listed above.
- **Checklist totals:** 237 done and 195 open, of 432. Suite 1350.
- **Nothing left running:** no routine, no background task, no monitor, no process; both agents idle.

## 2026-11-29 — Fifth round: the pill answers the pointer, with one route left open, and the quit request is taken back (checklist §1.9 step 5b; §3, the quit-request line, step 2)

The owner: "Okay continue." One small step each, named to the owner first. Both agents worked in the working tree on separate files: the frontend agent on `CollapsedView` in `ui/notch.py`, one rule in `ui/theme.py` and a new test file; the backend agent on `tests/test_close_quits.py` alone. Every run had a limit of 100 seconds at most. The lead ran nothing until both were out of the tree.

### Frontend: the pill under the pointer (§1.9 step 5b)

- **What was built.** `ui/notch.py`, `CollapsedView`, 11 lines: `enterEvent` sets a property `hovered`, `leaveEvent` and `hideEvent` clear it, through the existing `theme.set_property`, which re-polishes the pill. `ui/theme.py`, one rule: `#IslandCollapsed[hovered="true"] { border-color: rgba(255, 255, 255, 0.2); }`. 0.2 is the next border value above `$border` (0.1) that the stylesheet already uses; no token was added. It is a state, drawn at once: nothing goes through `ui/motion.py`, and it is the same with motion on and off. The Template's slight scale is dropped on purpose: the pill is a fixed-size window.
- **Why `hideEvent`.** A click opens the panel over the pill, and nothing tells the pill that the pointer has left; shown again later it would still be lit.
- **Tests first.** A new `tests/test_pill_pointer.py` (120 lines, 11 tests from 3 functions, each with motion off and on): the border's pixels differ under the pointer and are back when it leaves, the pixels inside the border are identical, and the window's geometry and the pill's size are the same; a pill hidden under the pointer (clicked, opened from the keyboard, hidden, shut down) is at rest when it is shown again; the pill looks the same with motion on and off. All 11 failed before the code. The pointer is sent as `QEnterEvent` and `QEvent.Type.Leave` to the pill: `QTest.mouseMove` only sets the cursor's position offscreen, and its enter reaches only the first window made (the agent's run).
- **Checked by the lead.** The suite: **1350 passed**, 17.2 seconds. Six mutants (`.pytest_cache/lead_round5_check.py` and `lead_round5b_check.py`, three test files): the pill not told the pointer came, the rule taken out, and the border under the pointer equal to the border at rest each fail all 11; not told that it left, and a border one pixel thicker, fail `test_the_border_brightens_under_the_pointer_and_nothing_else_changes` (both modes); not put at rest when hidden fails 8 cases of `test_a_pill_hidden_under_the_pointer_is_at_rest_when_it_is_shown_again`. The agent ran eleven, all killed, and a twelfth that survived (below).
- **One route still leaves the pill lit (found by the agent with the cursor really moved, offscreen; not built, the step would have grown).** On a collapse the pill is shown while the window still has the panel's size, and Qt sends it an enter if the cursor is anywhere in the panel. The window then shrinks to the pill, and no leave comes until the cursor next moves. So closing the panel with Escape or the close button, pointer resting where the panel was, shows a lit pill that nothing is pointing at. A probe that clears `hovered` in `resizeEvent` when the cursor is outside mended it with motion off. Step 5c holds it; the §1.1 line "Pointer feedback on the pill" stays open until then.

### Backend: the quit request takes itself back (§3, the quit-request line, step 2)

- **What was built.** `tests/test_close_quits.py` only (52 lines added, 1 removed). The `"quit request to the application"` entry of `OS_REQUESTS` is now a named function, `quit_request(window, app)`: it sends the request and then, in a `finally`, runs `take_back_the_quit(app)`, one turn of `app.exec()` ended by `app.exit(0)`. The three keys and the `(window, app)` shape are unchanged, so `tests/test_motion.py`, which imports the dict, is untouched.
- **Tests first.** Four new tests (12 in the file from 8 functions). `test_an_event_loop_still_runs_after_a_close_from_the_window_system`, over all three requests: the quit-request case failed with the old lambda (`exec()` returned -1), the other two passed before and after. `test_the_quit_request_is_taken_back_also_when_sending_it_raises` failed first. Both run the turn themselves in a `finally`, so a helper that stops working fails there and does not hang the tests after it.
- **What the remedy changes.** `order` is `['stop', 'quit']` after the request and still that after the remedy; the window is not visible. `aboutToQuit` is emitted twice, once by the request and once by the remedy; no test counts its emissions (read by the agent; the suite passing is the run).
- **Checked by the lead.** The pair that hung, in the real tree: the quit-request test and then `tests/test_nonblocking_stop.py`, **14 passed in 0.40 seconds**. Three mutants, the file run alone: the request not taken back, and `processEvents()` in place of the turn, each fail 3 (the two event-loop cases and the raising test); not taken back when sending raises fails `test_the_quit_request_is_taken_back_also_when_sending_it_raises`. The line is done.

### Found and not built

- **The stale pill** above: step 5c.
- **A rule on a widget inside the pill that depends on `hovered` draws nothing**, because only the pill itself is re-polished (the agent's surviving twelfth mutant). Nothing needs it today; written into the walkthrough for the day something does.
- **`tests/test_motion.py` leaves the quit request out of its four ends, with a comment that is now out of date.** The helper is safe to use again; step 4b puts the fifth end in.
- **Two runs disturbed each other.** One of the frontend agent's suite runs overlapped its own mutants and showed 11 failures; alone it passed. The backend agent's suite took 33.8 seconds once. Two agents and mutants in one tree: a mutant in a tracked file is seen by whoever runs the suite at that second. Lesson 294.

### Status at the end of the session

- **Not committed:** rows 83 to 89 and everything in them: `ui/motion.py`, `tests/test_motion.py`, `tests/test_pressed_buttons.py` and `tests/test_pill_pointer.py` (new, untracked), `ui/notch.py`, `ui/theme.py`, `tests/conftest.py`, `tests/test_harness_holds_widgets.py`, `tests/test_close_quits.py`, six test files with `motion_on`, `PREFERENCES.md` and the three living files. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals:** 237 done and 195 open, of 432 (the new test file's line; the quit-request line done).
- **Not verified:** the stale pill was seen by the agent and not rerun by the lead; how the brightened border looks on a real display; nothing on Windows, with a microphone or against Groq.
- **Nothing left running:** both agents have finished and reported; every command of the lead ran in the foreground.

## 2026-11-29 — Fourth round: a held button looks held, and the quit request's state has a name (checklist §1.9 step 5a; §3, the quit-request line, step 1)

The owner: "continue with the front end and the back end", after the rule of row 87. One small step each, named to the owner first. The frontend agent worked in the tree (`ui/theme.py` and one new test file); the backend agent on copies under `.pytest_cache/`. Both were told to give every run a limit of 100 seconds at most, after the hang of the round before; nothing was moved to the background this time.

### Frontend: a held button (§1.9 step 5a)

- **What was built.** `ui/theme.py`: seven `:pressed` rules in `GLOBAL_STYLE` and one new token, `PRIMARY_PRESSED = "#d4d4d4"`. Nothing goes through `ui/motion.py`: a press is a state and is answered at once.

| Button | Rest, hover, held | Why that value |
| :--- | :--- | :--- |
| Plain | `$fill`, `$hover`, white at 0.2 | the next rung of the ladder the stylesheet already has |
| Plain, checked | held: white at 0.3 | one above the checked fill (0.2); the border and the strong text stay, so it still reads as checked |
| Primary | `$strong`, `$primary_hover`, `$primary_pressed` | one grey below the hover grey; the one new token |
| Link | held: white at 0.05 behind strong text | hover is already the strong text, so the lowest overlay goes behind it |
| Tab | transparent, white at 0.05, white at 0.2 | at the next rung (`$hover`) a held tab was pixel-equal to the open tab, so it goes one further |
| Tab, open | held: white at 0.3 | above the open tab's own fill |
| Close | held: strong text on the plain button's held fill | as hover, plus the fill |

- **Two things beyond the brief, taken by the lead.** Seven rules and not five: the two `:checked` rules are what keeps a held open tab or toggle readable as checked. And every rule carries `:enabled`, so a button that is disabled does not answer.
- **Tests first.** A new `tests/test_pressed_buttons.py` (146 lines, 9 tests from 3 functions): every button in view in the header and on each of the four tabs, found by search, is held, hovered and at rest; the three pictures differ, and the button's geometry, the style's contents rectangle, its size hint and the window's size are equal in all three. A disabled button's pixels do not change. A checked button held still reads as checked. 5 failed before the rules; the 4 disabled ones passed first and say so. A button is held with `QTest.mousePress` and released beside it, so nothing is clicked (the fake store and session recorded nothing); `setDown(True)` gives the same pixels and stands for the keyboard's hold.
- **Checked by the lead.** The suite: **1335 passed**, 15.6 seconds. Twelve mutants on three test files, none survived (`.pytest_cache/lead_round4_check.py`): each of the seven rules taken out fails `test_every_button_in_view_looks_held_while_it_is_held_and_nothing_moves` (plain, primary, link, tab, close) or `test_a_checked_button_that_is_held_still_reads_as_checked` (the two checked rules); a held button one pixel taller inside, and one with a thicker border, fail the first test on all four tabs; `:enabled` dropped fails `test_a_disabled_button_does_not_answer` on all four; a held tab at the open tab's fill fails the checked test; the primary button held at the hover grey fails the first test. The agent ran 16, all killed.
- **Not judged:** how it looks to the eye. The values are one rung apart and the test proves they differ, not that the difference is the right size; that is step 13, on a real display.

### Backend: the state a quit request leaves (§3, the quit-request line, step 1)

- **The state.** A quit request (`QEvent.Type.Quit` sent to the application) that is answered while no event loop is running leaves Qt "quitting": from then on every `QEventLoop.exec()` returns -1 at once without running. `processEvents()` still delivers. A plain `QApplication.quit()` outside a loop, which is what the window's `closeEvent` does, leaves nothing behind. (`quitstate.py`, rerun by the lead: the same lines.)
- **Why eleven tests later, and why it looked like a hang.** The first eleven tests of `tests/test_nonblocking_stop.py` use no event loop. The twelfth, `test_stop_button_does_not_wait_for_a_slow_call`, waits with `qtbot.waitUntil`, which spins for its five seconds on loops that return at once and then times out: the F. The "hang" is not the next test but that same test's teardown, in pytest-qt's `processEvents()`: it is slow, not stuck. 0.2 seconds of such spinning made the next `processEvents()` take 1.3 seconds and 0.5 seconds made it take 5.7 (the lead's rerun); five seconds would be minutes.
- **The remedy.** One turn of `QApplication.exec()`, ended by `app.exit(0)`, puts the application back (`exit()` and not `quit()`, because that test's `order` fixture has replaced `quit()`). `processEvents()`, removing the posted quit, and another loop's `exit()` do not. Shown in two places on copies, the pair and the whole suite passing in both: at the end of that test, and in the harness's teardown behind a probe for any test. The lead reran the pair: the plain copy hangs after `...........F`; both remedies give 14 passed in under a second. Side effect: `aboutToQuit` is emitted once more.
- **No other test leaves it** (the harness probe acted after that one test only, in a whole run; the other seven tests of `tests/test_close_quits.py` and 35 of 36 from three other files pass when put before the stop test). **The app is not affected:** its only event loop is `app.exec()` in `run_app()`, and a request arriving inside it returns 0 and leaves nothing.
- **The lead's decision for step 2.** The remedy goes into the request itself: the `"quit request to the application"` entry of `OS_REQUESTS` in `tests/test_close_quits.py` becomes a function that sends the request and then takes the state back, so the test and anyone who uses the helper again leaves a clean application. Not the harness: a probe loop in every test's teardown, in the file that holds the crash's fix, for a state one helper makes.

### Found and not built

- **`test_ctrl_c_quits_while_no_python_code_is_running` ended with exit 2 twice when it was the first test in a process**, then 0 of 8 (the backend agent's runs, not chased). A new open line in §3.
- **The open tab's `font-weight: 600` changes no pixel** on this machine (the frontend agent's run): the system font here has no heavier face at that size, or the rule does not reach it. Belongs to the font decision, step 4 of §1.8; noted there.

### Status at the end of the session

- **Not committed:** rows 83 to 88 and everything in them: `ui/motion.py`, `tests/test_motion.py` and `tests/test_pressed_buttons.py` (new, untracked), `ui/notch.py`, `ui/theme.py`, `tests/conftest.py`, `tests/test_harness_holds_widgets.py`, six test files with `motion_on`, `PREFERENCES.md` and the three living files. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals:** 235 done and 196 open, of 431 (the new test file's line; one new open line).
- **Not verified:** how the held buttons look on a real display; the backend agent's whole-suite runs with each remedy; nothing on Windows, with a microphone or against Groq.
- **Nothing left running:** both agents have finished and reported; every command of the lead ran in the foreground. `pytest` processes seen meanwhile belong to another checkout of the owner's.

## 2026-11-29 — The owner's rule on size, said again: one small task per run (documents only; `PREFERENCES.md` section 5, checklist §1.9 step 5 split)

The owner, before the next round: "whenever a task gets a little too big, just split it into multiple small ones and add them to to-do. Never try to do multiple ones, like all of that, in a single run. Do one at a time", with the wish that it go into `PREFERENCES.md` and into the lead's memory.

- **Where it is now.** `PREFERENCES.md` section 5 already had the rule in two lines (2026-11-27 and 2026-11-28). A third line holds today's words and how they are read: the rule is for the lead and for each agent; a task is looked at for size before it is given out; a step with two parts is two steps, each written so that it can be done cold; a task that grows is stopped at a working state and the rest goes on the list; a round is one step for each agent, never a batch.
- **Applied at once.** The step named for the frontend agent, §1.9 step 5, read "a `:pressed` rule for buttons ... and the pill answers the pointer". That is two changes in two files with two tests. It is now step 5a and step 5b, each with its why, files, test and done-when; the frontend agent gets 5a. The step named for the backend agent (the quit-request line, step 1) is one question answered by a run and stays as it is.
- **Looking back with the rule.** Step 2 of §1.9 (the module, the switch, two animations moved, the fixtures, 62 tests marked) was one step and should have been two or three; it went well, and it was the largest piece of the three rounds. The later steps were of the right size.

### Status at the end of the session

- **Not committed:** rows 83 to 87, among them the new line in `PREFERENCES.md`.
- **Checklist totals:** 234 done and 195 open, of 429 (unchanged: steps only). Suite 1326, not rerun: no code or test was touched.
- **Nothing left running** when this was written; the round that follows is row 88.

## 2026-11-29 — Third round: nothing runs under a window that has ended, and the suite's memory is a fifth of what it was (checklist §1.9 step 4; §3, the pile-up line, step 2)

The owner: "have frontend work on motion step 4 and backend work on building the three-line memory fix in the test harness". The same two agents, by message, named to the owner first. This time both worked in the working tree, on separate files: the frontend agent on `ui/notch.py`, `ui/motion.py` and `tests/test_motion.py`, the backend agent on `tests/conftest.py` and `tests/test_harness_holds_widgets.py`. The lead waited until both were out of the tree before running anything, then read both diffs, reran the suite and ran its own mutants.

### Frontend: a window that ends (§1.9 step 4)

- **What was built.** `ui/notch.py` (5 lines added, 2 removed): `shutdown()` clears the pulse's flag as before (`set_pulsing(False)`, which also leaves the dot at full opacity) and then stops every `QAbstractAnimation` it finds under the window (`findChildren`); the line that stopped `self.anim` by name is gone. `ui/motion.py` (docstring, 6 lines): the rule that makes this enough, an animation is created with a parent that is the window or a widget inside it.
- **The test finds what it does not know.** `tests/test_motion.py` (379 to 421 lines, 8 new tests, 40 in the file from 28 functions). The generic test opens a wired window with motion on, plants a looping animation on a widget deep in the panel that the window has never heard of, finds every animation under the window, starts each itself, ends the window and asserts none is running. An animation a later step creates is covered the day it is added, with no edit. It runs for four ends: `close()`, `shutdown()` alone, and the two closes the window system sends to the window. A second test pins the dot at full opacity when a window ends in the middle of a pulse.
- **Tests first.** The generic test failed on all four ends before the change (the planted loop kept running). The four dot tests passed first; they pin today's result.
- **Checked by the lead.** Four mutants (`.pytest_cache/lead_round3_check.py`, five test files, restored and checksums compared): `shutdown()` stopping only the window's own animation, stopping none, and looking only at direct children each fail `test_a_window_that_ends_leaves_no_animation_running_under_it` on all four ends; `shutdown()` leaving the pulse's flag alone fails `test_a_window_that_ends_in_the_middle_of_a_pulse_leaves_the_dot_at_full_opacity[shutdown()]` and `test_after_shutdown_a_window_that_is_shown_again_does_not_pulse`. The agent ran ten, all killed.
- **Asked and answered by a run (22 calls on a window after `shutdown()` and after `close()`).** The window's animation can still be started on an ended window by `toggle_expand()`, `toggle_from_keyboard()`, `collapse()`, `show_tab()`, `handle_tab_resize()`, `copilot.set_cue()`, `apply_advice()`, `show_toast()`, the two hotkey signals, Escape, and a click on the pill or the close button. Nothing is started by a screen change, a session event, `start_listening()`, hide and show, or a change of the system's setting; the pulse never starts. In the app a closed window is followed by the quit, so this is reachable in tests only; step 4a holds it.

### Backend: the harness deletes a test's closed windows (§3, the pile-up line, step 2)

- **What was built.** `tests/conftest.py`, 7 lines in `held_widgets`' teardown (4 of comment, 3 of code): if Qt was loaded, `QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)`. The motion fixtures and the rest of the file are untouched.
- **One deviation from the brief, taken.** The lead had written "after `held.clear()`", the place the measurement used. The agent put the lines before it and showed why by a run: with the lines after, a widget the harness holds is let go of first and can be collected while Qt is still delivering the deletes (a `destroyed` slot, an event filter), which is the crash's own precondition. Everything stays held until the deletes are done. A test tells the two places apart.
- **Tests first.** `tests/test_harness_holds_widgets.py` (103 lines added, none changed; 5 new tests, 13 in the file from 9 functions; the existing eight not edited). Seen failing before the lines: a window given to pytest-qt is deleted when its test is torn down and not before (two cases), and a widget the harness holds is held while the deletes are delivered and gone after. Three cannot fail without a mutant and say so: not deleted too early, a run that never loaded Qt, and a fresh interpreter with Qt loaded and no application.
- **Checked by the lead.** The suite: **1326 passed**, 15.3 seconds, peak memory **196.8 MB** (`/usr/bin/time -l` on the working tree; about 930 MB before). Four mutants: no delete delivered fails the window test and the held-widget test; the deletes after the harness lets go fails `TestAWidgetTheHarnessHolds::test_it_is_held_while_the_deletes_are_delivered_and_gone_after`; every posted event sent in place of the deletes fails both; a run without Qt assumed to have it fails `TestARunThatNeverLoadedQt::test_it_has_nothing_to_delete_and_its_teardown_does_not_fail`. The crash, on a copy of the working tree (`.pytest_cache/tree`, compared with the tree by `diff -r`: equal): the first test alone at collector thresholds 1 to 40 exits 0 every time, and the control with the protection off exits 139 at threshold 9.
- **The agent's runs, not repeated by the lead:** the whole suite under a forced collection (exit 0, 1322 passed and 4 skipped on the copy; the control 139); one `NotchWindow` alive at the end and at the peak (the `LOCKED` one, step 3); 194.8 MB with the lines against 928.6 MB without, on two copies.

### Found and not built

- **One existing test leaves the application quitting (new open line in §3).** `test_a_close_from_the_window_system_stops_the_session_and_quits[quit request to the application]` sends the application a quit event. In the suite's order the tests after it wait on no event loop, so nothing shows. Followed directly by `tests/test_nonblocking_stop.py`, the eleventh test after it fails and the next hangs (the lead's run: `...........F`, then the 60-second limit). The frontend agent met it when its new test sent the same request, and left that request out of its four ends. It is also the likely cause of the backend agent's note that two full runs failed and hung "at about test 388" before it had edited anything: the frontend agent's first version was in the tree then (the lead's reading, not shown by a run).
- **`motion.start()` could warn about an animation with no widget among its ancestors** (the agent's proposal, read). The tests' bare animation would then need a parent. Not on the list yet; the rule is in the docstring.
- **The no-Qt guard in the harness is reachable only by simulation in this tree**, because `motion_off` imports `PyQt6.QtCore` in every test (read).
- **A copy of the tree for the tools needs every tracked file**, not only the code folders: a test reads `.env.example`.

### Two things that touched the outside of the repo, reported to the owner

- **A hung run was moved to the background by the tool.** One of the frontend agent's full-suite runs hung on the quit request; the tool put it in the background, where it keeps the output in its own folder outside the repo. The agent stopped the run and did not read that file.
- **A scratch script of the frontend agent aborted on a Qt assert**, and macOS may have written a crash report in its own place. Nothing of the project is in either.
- **The lead looked up one process.** A `pytest` that had run for six minutes was found by `ps`; its command line and working folder (`lsof`) showed it belongs to another checkout of the owner's, a mutation run there. It was left alone. That lookup named a path outside the repo and read nothing in it.

### Status at the end of the session

- **Not committed:** rows 83 to 86 and everything in them: `ui/motion.py` and `tests/test_motion.py` (new, untracked), `ui/notch.py`, `tests/conftest.py`, `tests/test_harness_holds_widgets.py`, six test files with `motion_on`, and the three living files. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals:** 234 done and 195 open, of 429 (one new open line; the rest are steps).
- **Not verified:** the forced-collection run and the window counts with the fix were the agent's; nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** both agents have finished and reported; every command of the lead ran in the foreground. Scratch copies under `.pytest_cache/` (`head`, `head_fixed`, `head_nohold`, `tree`, `tree_noline`) are kept for steps 3 and 4.

## 2026-11-29 — Second round: the switch follows the system, and the piled-up windows cost memory, not time (checklist §1.9 step 3 and the §1.1 line; §3, the pile-up line, step 1)

The owner: "okkay assign step3 motion to frontend and the other one to backend". The same two agents, by message, named to the owner first. The round began late on 2026-11-28 and ended after midnight. The frontend agent worked in the tree; the backend agent on copies of the snapshot of `HEAD` under `.pytest_cache/`. Both reported; the lead read the diff, reran both and ran its own mutants.

### Frontend: the switch follows the system (§1.9 step 3)

- **What was built.** `ui/motion.py` (56 to 91 lines): `enabled()` is the override if one is set, else off when the system asks for less motion (`QGuiApplication.styleHints().accessibility().motionPreference()` is `ReducedMotion`), else on. It never raises: with no application yet, or a Qt that has no such hint (`requirements.txt` allows PyQt6 from 6.5, and the hint is newer), the answer is on. New `on_change(slot)` and `off_change(slot)` connect a slot to the hint's `motionPreferenceChanged` where it exists. Everything that knows this Qt API is in that one file.
- **A change while the app runs.** `ui/notch.py` (about 17 lines): the window connects `_on_motion_change()` in `__init__` and takes it off in `shutdown()`, as it does with the screen signals. On a change, if motion is now off a running window animation is played out (`_play_out()`, the play-out that `reposition()` already had, now with a name), and the pill's `_sync_pulse()` runs: the dot is steady with motion off and pulses again when motion is back, only where it would pulse anyway (listening, pill in view). No restart is needed.
- **Tests first.** `tests/test_motion.py` (205 to 379 lines): 15 new tests, 32 in the file from 26 functions. 10 failed before the code. Four passed first and say so: the override winning both ways (2), the pulse coming back only where it would run, and a window that is gone not being kept by the connection. One was added afterwards and pins what was already so: a window shown again after `shutdown()` does not pulse.
- **How far the real path is run.** In the tests the application, the hint object, its signal and the connection are the real ones, and the signal is emitted by hand; only the value `motionPreference()` returns is patched, on the class. One test starts a child process and patches nothing: no application, then the real offscreen hint, both answer on. Absence is tested by taking away `accessibility`, `motionPreference`, `Qt.MotionPreference` and the application in turn.
- **Checked by the lead.** The suite: **1313 passed**, 19.8 seconds on a busy machine. Nine mutants on five test files, none survived (`.pytest_cache/lead_motion3_check.py`, files restored and checksums compared): `enabled()` ignoring the system fails 4, among them `test_without_an_override_motion_follows_the_system`; a missing hint that raises fails 5 and no application that raises fails 3 (`test_where_qt_cannot_say_what_the_system_asks_motion_is_on_and_nothing_raises`, `test_before_there_is_an_application_and_with_the_real_hint_motion_is_on`); an override of on that loses to the system fails `test_an_override_wins_over_the_system_also_when_the_system_changes[True-...ReducedMotion]`; a window that is not told fails 3; a change that does not play the opening out fails `test_when_the_system_asks_for_less_a_running_opening_is_at_its_end`; a change that does not touch the pulse fails 2; `shutdown()` that leaves the window on the signal fails `test_after_shutdown_a_change_of_the_system_does_not_reach_the_window_and_starts_nothing`; `off_change()` that raises for a slot never connected fails `test_a_slot_is_told_of_each_change_until_it_is_taken_off`. The agent ran 23 mutants on three test files, all killed.
- **The §1.1 line is done with it.** "Honour the system's reduce-motion setting: hold the dot steady" needed a per-platform lookup when it was written; Qt now has the lookup, and one switch covers the dot and everything later.

### Backend: what the piled-up windows cost (§3, the pile-up line, step 1)

- **What was measured.** Two copies of the snapshot of `HEAD`: as it is (`.pytest_cache/head`) and with the fix as it would be built (`.pytest_cache/head_fixed`, three lines in `held_widgets`' teardown after `held.clear()`: the deferred deletes are delivered; three lines and not one because `tests/conftest.py` does not import Qt at its top and looks the module up in `sys.modules`; the patch is `.pytest_cache/crash/conftest_fix.patch`). Three sets of three runs each, one after the other in turn, each run a child process whose CPU time and peak memory are what the kernel reports for it. The machine was busy (load 3 to 7), so CPU time is trusted over wall time.

| | As it is | With the deletes delivered |
| :--- | :--- | :--- |
| CPU time, nine runs, median | 15.59 s | 14.17 s (faster in 8 of 9 pairs; inside the noise) |
| Peak memory, nine runs | 923 to 935 MB | 198 to 205 MB |
| Windows alive at the end, and at the peak | 51, 168 | 1, 1 |
| Widgets `held_widgets` copies in a whole run | 257,585 (0.078 s in all) | 4,661 (0.003 s) |

- **Rerun by the lead, one pair:** 14.80 s and 933.7 MB as it is, 13.91 s and 204.6 MB fixed; both 1277 passed and 4 skipped.
- **The place is right.** Each test's window is deleted in that test's own teardown. The one left at the end is the `LOCKED` window (step 3 of the line), its C++ object already gone.
- **The crash's protection holds with the line in.** The first test alone at collector thresholds 1 to 40: no exit 139 in either copy, and 139 at threshold 9 in a control copy with the protection switched off (`head_nohold`; the lead reran 8 to 11: the same). The whole suite with a collection forced inside the dot's `paintEvent` and the two `eventFilter`s: both copies pass and the control ends in 139. The fixed copy's eight harness tests pass.
- **The lead's decision: there is a gain, and it is memory.** The guess behind the line was time, from `held_widgets` copying a growing list; that costs 0.078 seconds in a whole run. What the windows cost is about 725 MB of the suite's 930, and it grows with every test that makes a window. Step 2 stays on the list as written, with the three lines above; it is a change to the crash's fix and gets its own step, its test first, and the three checks named here.
- **The tools, in words (lesson 277).** `measure.py N [folder ...]` runs the suite of each named folder under `.pytest_cache/` N times in turn as child processes and prints user and system CPU time, wall time, peak memory (`os.wait4`; bytes on macOS) and the load. `crashcheck.py first LOW HIGH [folder ...]` runs the suite's first test alone under `gc.set_threshold(n)` for each n; `crashcheck.py suite N` the whole suite under one threshold; `crashcheck.py forced` the whole suite with a plugin (`forcegc.py`) that collects inside every `paintEvent` of the pill's dot and every `eventFilter` of `NotchWindow` and `ClickGuard`. `heldcount.py` counts what `held_widgets` copies. All in `.pytest_cache/crash/`, run from the repo root with `.venv/bin/python -B`.

### Found and not built

- **Two harness tests depend on when the collector runs.** `test_a_body_that_raises_has_its_widgets_held_too` fails at thresholds 5, 9 and 10, and `test_it_is_held_before_pytest_qt_processes_the_events_the_body_left` errors at 5 and 9, in both copies: their unnamed `Looped()` is collected before the hook holds it. They pass at the default threshold. Step 4 of the pile-up line.
- **`motion.set_enabled()` at run time tells no window** (read by the agent). Only the tests call it; an in-app setting for motion would have to tell the windows. Not on the list: no such setting is planned.
- **Not tested:** a hint that exists without its changed signal (taking the signal off the class leaves it on the object), and a process with a `QCoreApplication` only.
- **Not verifiable here:** whether the Mac's own plugin reports `ReducedMotion` when the Mac's setting is on, and anything on Windows. Parked with the other real-machine checks.

### Status at the end of the session

- **Not committed:** rows 83 to 85 and everything in them: `ui/motion.py` and `tests/test_motion.py` (new, untracked), `ui/notch.py`, `tests/conftest.py`, six test files with `motion_on`, and the three living files. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals:** 234 done and 194 open, of 428 (the §1.1 reduce-motion line done; steps otherwise).
- **Not verified:** the agents' own mutant runs and the nine timing runs were not all repeated (the lead ran nine mutants, one timing pair and one crash check); the fix of the pile-up is measured on a copy and not built; nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** both agents have finished and reported; every command of the lead ran in the foreground. Scratch copies `.pytest_cache/head`, `head_fixed` and `head_nohold` are kept for step 2.

## 2026-11-28 — Two agents started here: the motion switch is built, and the windows that stay are the tests' (checklist §1.9 step 2; §3, the seven windows)

The owner: "f motion step 2 and the one u mentioned for b". The two agents of this chat were started, `frontend` and `backend`, one task each, named to the owner before they were sent. They ran side by side in one tree: the frontend agent in the working tree, the backend agent on a snapshot of `HEAD` under `.pytest_cache/head/` (`git archive HEAD | tar -x`), so that neither saw the other's half-done work. Both reported; the lead read the diff, reran both and ran its own mutants before writing this.

### Frontend: `ui/motion.py`, the switch (§1.9 step 2)

- **What was built.** A new `ui/motion.py` (56 lines): the six durations (`QUICK` 120, `STANDARD` 200, `RESIZE` 250, `OPEN` 350, `NOTICE` 600, `PULSE` 2000 ms), the three curves (`SETTLE` `OutCubic`, `BOUNCE` `OutBack`, `BREATHE` `SineCurve`), `enabled()`, `set_enabled()` and `start(animation)`. `ui/notch.py` (9 lines added, 10 removed) takes its numbers from there and starts the window's animation and the pill's pulse through `motion.start()`; `PULSE_MS` stays as a name for `motion.PULSE` because tests import it. Nothing new moves, and with motion on the app does exactly what it did.
- **What "off" means, decided in the building (the agent's three choices, taken by the lead).** (1) With motion off an animation that ends is played out inside the call: it is started and put at its end, so `finished` is emitted once and nothing is running on return. A stopped `QPropertyAnimation` ignores `setCurrentTime`, so there is no way to "apply the end value" without starting it. (2) An endless loop is started and stopped inside the call, which writes its rest value, also when it was running. (3) `set_enabled()` returns the override it replaces, so a fixture can put it back. `enabled()` is `True` unless overridden; the system's setting is step 3 and has its one place, the last line of `enabled()`.
- **The suite.** `tests/conftest.py` (21 lines added, the crash's fix untouched): an autouse `motion_off` and a `motion_on` fixture. 29 decorators in six files give `motion_on` to 62 test items. 30 of them fail without it (pulse 11, call failure 7, screen 6, tab opens 4, panel fits 2: the lead's own run with `motion_on` emptied). The other 32 would pass, but for the wrong reason: "not pulsing", "not animated" and half-open scenarios mean nothing when nothing can move. No assertion in an existing test was changed: the diff of the six files is the 29 added lines and no removed one.
- **Tests first.** `tests/test_motion.py`, 17 tests from 15 functions. Before the code there was a collection error; against a skeleton with the names only, the two tests that pin today's values passed and the others failed or errored (the agent's run, not repeated by the lead).
- **Checked by the lead.** The suite: **1298 passed**, 15.5 seconds. Ten mutants, each a full run with `-B`, none survived (`.pytest_cache/lead_motion_check.py`, files restored and checksums compared): `start()` starting with motion off too fails 6 in `test_motion.py`; a loop left running fails 3; an ending animation not played out fails 147 in 12 files; the window's animation going round the switch fails `test_with_motion_off_the_window_is_at_its_end_rectangle_with_nothing_running`; the pulse going round it fails `test_with_motion_off_the_dot_is_steady_while_listening`; `motion_on` doing nothing fails 35 (the 30 above and 5 in `test_motion.py`); the fixture not handing the switch back fails `test_the_switch_is_handed_back_as_it_was_found`; an opening of 300 ms fails 2; the resize on the bounce's curve fails 13. **The tenth is the one that matters most: with the autouse fixture turning motion ON, every one of the 1281 old tests passes and only 8 of the new file fail.** So the old tests still test today's app, and the switch changed nothing they see. The agent ran 34 mutants; one survived and is equivalent (`PULSE_MS = 2000` written out in `ui/notch.py`, the same value).

### Backend: the windows that stay (§3)

- **The note was a number from one run.** "Seven closed `NotchWindow`s" is not reproduced. On the snapshot of `HEAD`, at the end of a session **51** `NotchWindow` objects are alive, 50 of them with a live C++ object; the count rises after 645 tests and peaks at 168. The number depends on the order and number of tests. Rerun by the lead: the same 51 and 50.
- **Who holds them.** Four holders, each shown by a printed chain and by releasing it alone:

| | How many, how long | Holder | Released by |
| :--- | :--- | :--- | :--- |
| A | 50, to the end of the session | pytest-qt closes each registered window with `w.close(); w.deleteLater()` (`pytestqt/qtbot.py`, `_close_widgets`, read by the lead). PyQt keeps the window referenced until the deferred delete is delivered, and with no event loop running it is not | `QApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)`: 50 to 0 |
| B | 1, until the next test (in the app: until the next error) | `sys.last_traceback` (and `sys.last_exc`), then the frame of the failing slot, then `run_app`'s local `notch`; after `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running` and `test_a_clean_up_that_raises_still_ends_capture_and_quits` | deleting `sys.last_*` |
| C | 1, until the next test | pytest's log capture: a record's `exc_info`, then the frame of `_end_capture`, local `self`; after `test_a_failing_stop_is_reported` | resetting the handler |
| D | 1, to the end of the session | the module-level `LOCKED` exception in `tests/test_store_failure_visible.py`: its `__traceback__`, then a test's frame, local `window` | `LOCKED.__traceback__ = None`: 51 to 50 |

- **Does it matter outside the tests (the lead's decision): no.** A, C and D exist only in the tests: the app never calls `deleteLater()` on its window, and inside a running event loop a deferred delete holds nothing (the agent's run). B exists in the app: after a slot raises, Python keeps that one traceback, and through it the frames, until the next error or the exit. It is replaced and not added to, and the app's one window lives for the whole process anyway. Nothing is to be changed in `ui/` or `core/`.
- **With all four released after every test** the count never rises and the snapshot's suite still passes (the agent's run; the lead reran the release at the end of the session: 51, 51, 50, 0).
- **The tools, in words, because they are scratch (lesson 277).** `.pytest_cache/crash/leakcount.py` is a pytest plugin, loaded with `-p leakcount` and `PYTHONPATH` at that folder. In a wrapper around `pytest_runtest_protocol`, so after a test's teardown, it collects three times, takes every object of type `NotchWindow` from `gc.get_objects()`, asks `sip.isdeleted()` for the C++ side, and prints each rise with the test's name. `LEAK_RELEASE` is a comma list of the four holders to release before the last count (`deferred_delete`, `last_exc`, `caplog`, `locked_tb`); `LEAK_RELEASE_EACH=1` does it after every test; `LEAK_CHAIN_EACH=1` prints the chain of referrers from a root to each new survivor. `chains.py` prints such chains; `alone.py` shows six cases without pytest. Command, from `.pytest_cache/head`, with the usual `TMPDIR`, `QT_QPA_PLATFORM` and `perl alarm`: `PYTHONPATH=<repo>/.pytest_cache/crash LEAK_RELEASE=last_exc,caplog,locked_tb,deferred_delete ../../.venv/bin/python -B -m pytest -q -p no:cacheprovider -p leakcount`. The snapshot gives 1277 passed and 4 skipped, the four that need a git checkout.

### Found and not built

- **The windows pile up (new open line in §3).** Up to 168 closed windows sit in `topLevelWidgets()`, and `held_widgets` copies that list at every test. The cost is not measured. The line's first step is to measure it; the fix (deliver the deferred deletes in the harness's teardown, a fresh `LOCKED` per raise) comes only if there is a gain, because it touches the crash's fix.
- **`OUT_BACK_OVERSHOOT = 0.1` is still in `ui/notch.py`** (line 37): the share of the way the bounce goes past its end. It belongs beside `BOUNCE`; step 2a under §1.9.
- **Tests that say less with motion off, and are covered elsewhere.** Unmarked screen tests that use `fitted()` assert "not running" trivially now; a `reposition()` that animates still fails 10 marked tests (the agent's run). 11 tests of the bounce pass unmarked because they read `anim.currentValue()`, which a stopped animation still computes. Two unmarked pulse tests call `pause()` on a pulse that is not running; they are about repaints and colours, not the pulse (read by the lead).
- **One extra reference on every window under pytest** showed in `chains.py` and was not followed (the agent's note).

### Status at the end of the session

- **Not committed:** rows 83 and 84 and everything in them: `ui/motion.py` and `tests/test_motion.py` (new, untracked), `ui/notch.py`, `tests/conftest.py`, six test files with `motion_on`, and the three living files. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals:** 233 done and 195 open, of 428 (the motion tests' line and the seven-windows line done, one new open line).
- **Not verified:** the agent's 34 mutants and its fail-first run were not repeated one by one (the lead ran ten of its own); the windows were counted on the snapshot of `HEAD`, not on the working tree with the motion change; nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** both agents have finished and reported; every command ran in the foreground.

## 2026-11-28 — New checkout set up (`alfred-try`); the `alfred-core` rounds are in `main`, and their scratch tools are not (no code changed)

A setup session in a fresh checkout, `alfred-try` (origin `ashu-s1ngh/alfred`), `main` at `71c7f41`, clean working tree. No code file was edited. The owner sent two messages: "check out prefrencces.md and remember those", then "setup the things".

- **The rules were read, not restated.** `PREFERENCES.md` (91 lines, eight sections) was read whole in the first turn and applies here as written. Nothing in it was edited: no rule was given or changed. The first turn did only that; the environment was made in the second.
- **What `71c7f41` contains.** Timeline rows 77 to 82, the whole working tree of `alfred-core` (`git show --stat 71c7f41`: 13 files, 845 lines added, 18 removed): `core/session.py`, `ui/tabs.py`, `tests/conftest.py`, two new test files (`test_buttons_fit_text.py`, `test_harness_holds_widgets.py`), three test files that grew (`test_context_location.py`, `test_main.py`, `test_session.py`), the new `MOTION_SURVEY_2026-11-28.md`, `PREFERENCES.md` and the three living files. Set beside rows 77 to 82, every file has its row and every row its files (lesson 183). `origin/main` is at the same commit, `git fetch --dry-run` printed nothing, and there is no other branch.
- **Rows above are left as written.** Rows 78, 79 and 81 keep "not committed", which was true when they were written. The commit is recorded in row 83, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **Found: the scratch tools of `alfred-core` did not travel (lesson 184 again, with a cost this time).** `.pytest_cache/` is ignored, so this checkout has no `.pytest_cache/crash/` (`repeat.sh`, the plugin that forces the collection, `leak.py`), no `.pytest_cache/motion/` (the survey's eleven scripts, section 10 of the report), no `.pytest_cache/fonts/` and none of the lead's record and proof scripts. What that costs: (1) the open line "Seven closed `NotchWindow`s" (§3) points at `leak.py`, which has to be written again before the search can start; a step under that line says so. (2) The crash's fix was proved by the whole suite passing under forced collection; that proof cannot be rerun here as it was. What still stands in for it: the eight tests of `tests/test_harness_holds_widgets.py` in the suite, and the one-test repro command written out on the checklist line. (3) The survey's numbers are in the report and cannot be measured again without rewriting the scripts; no step of §1.9 needs that.
- **Found: `main` still lacks rows 57 to 62 (unchanged since row 63).** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and no `QT_WINDOW_REVIEW_2026-11-28.md`. **Not verified:** the `alfred-next` folder was not opened (everything stays inside this repo root). This row is 83 and the next lesson 277; 57 to 62 and 198 to 209 stay free.
- **Read against the code.** 39 test files; 3,762 lines in `core/`, `ui/` and `main.py`. There is no `ui/motion.py`: nothing of §1.9 is built, as the checklist says.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`, `PIP_CONFIG_FILE=/dev/null`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, under a 400-second hard limit: **1281 passed, 0 failed, 0 skipped**, offline, 17.9 seconds (a first run in a new `.venv`). It matches row 82. No segmentation fault.
- **No rule exception.** Install and suite ran in the foreground; nothing was written or read outside the repo. No agent was started, nothing was looked up online about models or anything else (the install fetched the packages, as at every setup), nothing was committed.
- **Checklist totals recounted.** 195 open and 230 `[x]` lines, which with the one indented line is 231: **231 done, 195 open, of 426**, the figures row 82 gave for `alfred-core`, now the committed ones.
- **One living cell corrected.** The walkthrough's repository map said "untracked" for `PREFERENCES.md` and `MOTION_SURVEY_2026-11-28.md`; they are tracked since `07a20ad` and `71c7f41`.

### Candidates for the next item

The first two are the tasks named to the owner at the end of the last `alfred-core` round. The owner chooses; nothing is started before that, and no agent exists in this chat yet.

| Rank | Candidate | Where | Read today | Offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Motion step 2: a new `ui/motion.py` (the six durations and three easings by name, `enabled()`, one helper every animation starts through), today's three animations moved onto it, motion off in tests | §1.9; `ui/motion.py` (new), `ui/notch.py`, `tests/conftest.py` | No such file; the animations in `ui/notch.py` (lines 117 and 716) set their own numbers | Yes |
| 2 | Seven closed `NotchWindow`s stay referenced to the end of a test session: find who holds them | §3; the counter is written again first (it was scratch) | Not looked at since it was found | Yes |
| 3 | L1 step 3b-vii: the owner's choice for a live call on the sample's demo prices (leave it, mark it during a call, or refuse the start; the lead's pick is to mark it) | §4, under the L1 line | Asked in `alfred-base` round 6 and not yet answered; not to be built before an answer that names an option | The owner's decision |

**Not candidates here:** what `alfred-next` already did (§7 steps 6 and 8, the default model, the accessible names) and lint step 2; anything parked (a real key, display, Windows, a real device, the owner's name and year; screen awareness; system audio); model tasks that would need a lookup online. Also open and smaller: font steps 3 to 7 (§1.8), and under L1 2a, 2b, 2c, 3b-vi, 3b-ix, 3b-x.

### Status at the end of the session

- **Committed:** everything through timeline row 82, as `71c7f41`, except rows 57 to 62, which are not in `main`.
- **Not committed:** this entry, timeline row 83, the Appendix A row and bullet, one paragraph and one step in `TODO_CHECKLIST.md`, lesson 277 and two cells of the repository map in `PROJECT_WALKTHROUGH_AND_LESSONS.md`.
- **Checklist totals:** 231 done and 195 open, of 426 (unchanged by this session).
- **Not verified:** the contents of `alfred-next`; the crash's fix under forced collection in this checkout (the tool is not here); and, unchanged, nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** every command ran in the foreground and has exited; this chat has no agents.

## 2026-11-28 — The motion survey: measured before anything is animated, and the plan rewritten from it (checklist §1.9 step 1; no code changed)

The owner: "okay if any promises left hanging then go ahead". One thing was: the survey the owner had ordered in the round before ("okay do those"), cut short at the half when the agents' turns ended. The items listed under "Next tasks" were information and not promises, so nothing else was started; the backend agent got no task. The owner was told so before the frontend agent was messaged.

- **What was asked of the agent.** Finish from its own scratch files, checking each first; the same six questions; the survey written to a file before the report; and one question more, because of the harness fix of row 81: does holding windows until teardown change what a running animation does.
- **Inventory (run).** 24 kinds of change on the screen. Animated today: the panel's growth (350 ms, `OutBack`, or `OutCubic` where the bounce would leave the screen), the resize (250 ms), the pulse (2000 ms). Everything else is at once. A button held down and a button with the keyboard focus change 0 pixels, and so does the pill under the pointer.
- **The Template moves less than row 80 took it to.** Row 80 counted its `transition` classes (34; the survey counts 40 on elements) as motion. Read line by line, the Template shows and hides with `hidden`: its opening, tab switch, toast and details are instant. What it does animate is hover colours, the pill's hover, a chevron and the concession bar's width.
- **The obvious tool does not work here (run; rerun by the lead).** A `QGraphicsOpacityEffect` on a tab page, inside the panel that already carries the drop-shadow effect, draws the page displaced, about 40 pixels right and 137 down, as soon as anything under it changes: 8 of 8 cases differ with the shadow on, 8 of 8 are equal with it off. So no fade inside the open panel may use it.
- **What does (run).** A veil: a child widget over the tab area that paints the panel's colour at a falling alpha. Clicks and the focus pass through, no layout changes, and once it is hidden a `grab()` equals today's.
- **What a frame costs (run; rerun by the lead).** One changed label in the panel: 1.6 ms with the shadow, 0.15 without; 3.9 against 0.17 at twice the scale. Short animations fit a frame easily. An animation that never ends inside the panel, the header badge's pulse, would re-blur the shadow for a whole call.
- **Rough frames today (run; one looked at by the lead).** The first frame of an opening is the whole panel squeezed into the pill's 380 by 42; a closing is the pill's content on a large black slab that shrinks; a toast is drawn over the button that caused it until the panel has grown.
- **The switch (run and read).** `motionPreference()` and its changed signal exist and connect; both platforms report no preference here. Turning every non-looping animation off saves the suite about 1.2 seconds of 17, from three tests; its real use for tests is that a grab never lands in the middle of a fade. Twelve tests need an opening that is really running and must keep motion on.
- **The harness question (run).** 131 tests end with an animation still running; after teardown none of 1281 has one, because closing a held window calls `shutdown()`. So the switch need not stop animations at teardown, as long as every new animation is stopped in `shutdown()`; a generic test for that is step 4.
- **The agent corrected the lead's reading twice, and the lead accepts both.** "A new cue fades in" breaks "text being read is never moved": a ring on the card marks the cue and the text is drawn at once. "Hover and pressed ease in" misses the point: a press must answer at once, and today nothing answers at all, so the gap is the missing pressed state.
- **The lead's decisions.** The survey's motion table is taken as it is: `QUICK` 120 ms, `STANDARD` 200, `RESIZE` 250, `OPEN` 350, `NOTICE` 600, `PULSE` 2000; `SETTLE` (`OutCubic`), `BOUNCE` (`OutBack`, 0.1), `BREATHE` (`SineCurve`). Its order is taken too: the names and the switch, the system's setting, the closed-window guard, then one visible change a step. Dropped: easing of hover colours, counting figures. The header badge's pulse is last and waits for a decision on its cost. The owner finds the app too static, so what is kept is what can be seen: a veil on every arrival, a sliding tab marker, rings, the dot's colour, the range bar.
- **The report is kept.** `.pytest_cache/` is ignored by git, and ten steps now rest on these numbers. The survey was copied to `MOTION_SURVEY_2026-11-28.md` at the repo root, its first paragraph alone changed to say where it came from and what the lead reran.

**The first list of steps 2 to 10, replaced on the checklist by this entry's order and kept here:**

> - [ ] Step 2 (frontend): the durations and easings in one place, and one switch every animation asks ("is motion on"); tests can turn it off, so the suite does not wait for animations
> - [ ] Step 3 (frontend): the switch follows the system's reduce-motion setting. This is the open line in §1.1 ("Honour the system's reduce-motion setting"); PyQt6 6.12.1 has `QAccessibilityHints.motionPreference()` (read here offscreen: no preference), so the per-platform lookup may not be needed. Done before any new animation is added
> - [ ] Step 4 (frontend): a tab's content fades in when the tab changes, while the panel resizes as it does today
> - [ ] Step 5 (frontend): hover and pressed feedback eases in on buttons and tab buttons; on the pill this is the open line in §1.1 ("Pointer feedback on the pill")
> - [ ] Step 6 (frontend): a toast eases in and out; the rule that it does not push the focused control out of view (§4.1, 6a-iii) holds at every frame
> - [ ] Step 7 (frontend): a new cue on the Copilot tab fades in, and the standing decision holds: on a scrolled tab it is a mark, not a jump
> - [ ] Step 8 (frontend): a change of state on the pill (idle, listening, muted, error) eases between colours; the header's `Listening` badge pulses with the pill's dot (the open line in §1.1)
> - [ ] Step 9 (frontend; only if step 1 finds it worth it): figures on the Negotiation tab ease to their new value when a lever changes
> - [ ] Step 10 (waits for a real display): the whole judged by eye during a rehearsal call: smooth, and not distracting; with the pulse's own manual check in §3

**Checked by the lead.** The survey read whole (200 lines). Rerun: `probe_fade_nested.py` (the 8 and 8 above, as reported), `probe_frame_cost.py` (1.63 and 0.15 ms; the veil 1.68; the opening's step 2.09, worst 4.82), `motion_pref.py` offscreen (the signal connects, no preference). `frames/open_000.png` looked at: a 380 by 42 strip with the panel's content squeezed into it. **Taken from the report and not rerun:** the inventory's 55 rows, the hover probes, the marker, bar and figures probes, the suite timing in both modes, the native-plugin reading. `git status` shows nothing of the agent's. No code or test file was touched, so the suite stands at the 1281 of row 81 and was not run again. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **From the survey's own list:** a second toast with the same text gives no sign (step 9); a button with the keyboard focus looks like one at rest (the `:focus` rule of §1.8, done in `alfred-next` only); offscreen, `QTest.mouseMove` on a `QWindow` leaves hover stuck and only the first window made tracks the pointer (a note for whoever writes hover tests).
- **Not measured:** a real display (whether 200 ms reads as quiet or as slow), Windows, a Mac with reduce-motion on, the 11 pulse tests with the pulse off, a painted shadow in place of the effect.

### Status at the end of the session

- **Not committed:** rows 77 to 82 and everything in them, and the new `MOTION_SURVEY_2026-11-28.md` (untracked). Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 231 done and 195 open, of 426 (unchanged: steps only).
- **Not verified:** nothing of the motion plan is built.
- **Nothing left running:** the frontend agent has finished; the backend agent was not messaged.

## 2026-11-28 — Third round, cut short: the crash's fix is in and proved by the lead; the motion survey is half done (checklist §3, the crash line, step 2; §1.9 step 1 still open)

The owner: "okay do those, and also keep it in prefrences to keep the docs upadted, like add this in prefrences.md". "Those" were the two tasks named at the end of row 80: backend the crash's fix, frontend the motion survey. The owner was told which went to which; both agents were messaged.

- **The rule about the docs is in `PREFERENCES.md`** (section 6, a new bullet with the owner's words): the docs are kept updated in the same turn as any change, and that file with them whenever the owner gives a rule or asks for something about the product. The three living documents were already under that rule; what is new is that the preferences file is named, and that the rule is written where the owner asked.
- **Both agents stopped before reporting.** The account's key for the model service ran out of credit (the second message said the key could not run the model). Each agent's turn ended "without delivering a hand-back report"; two turns of the lead failed the same way, so the owner heard nothing until they wrote "hey". The owner was told what to do about the key. Nothing was left running.
- **What the tree held.** Backend: `tests/conftest.py` (+34 −1) and a new `tests/test_harness_holds_widgets.py` (116 lines, 8 tests), no file of `ui/` or `core/`. Frontend: scratch only, in `.pytest_cache/motion/` (an inventory of 55 lines, probes of fades and hover easing, frames); no `SURVEY.md`, no tracked file touched.
- **The lead's decision: prove the fix itself, do not wait for a report.** The code was whole and the suite passed; what was missing was the proof, and the proof is the lead's work in any round. The survey is different: half a survey is not a result, so it is not read as one and step 1 of §1.9 stays open.
- **The fix (built by the backend agent, as chosen in row 79).** An autouse fixture `held_widgets` gives each test a list, kept in the test item's stash and emptied when the test's fixtures go. A `pytest_runtest_call` wrapper, registered `trylast` so that it is the innermost and runs before pytest-qt processes the body's events, puts every top-level widget there is into that list when the body ends, also when the body raised. `make_notch` keeps the windows it makes from the moment they are made, for a window dropped half way through a body. A run that never loaded Qt, and an item without the list, are left alone.
- **Its tests name the faults one by one:** a widget the body lets go of (never shown, shown, closed) lives until the fixtures are torn down; it is held before pytest-qt processes the events the body left; a body that raises has its widgets held too; nothing outlives its own test (a module fixture collects and looks); `make_notch` keeps what it makes while the body still runs.

**Checked by the lead (all of it run by the lead; the agent's own counts never arrived).** The diff and the test file read whole; no line over 110 columns. Fail-first, with the committed `conftest.py` put back: the 8 new tests give 4 failed and 4 errors, and the forced-collection run of two test files ends in a segmentation fault. With the fix: the new file 8 passed; **the full suite under forced collection 1281 passed** (a collection as the first act of the dot's `paintEvent`; 20 seconds), **and 1281 passed with the event filters forced too** (224 seconds). Mutants of `conftest.py`, no bytecode written, a second before each write and restore, the checksum compared at the end: the hook holds nothing, 1 failed and 4 errors; the hook outermost (`tryfirst`), 1 error, the "held before pytest-qt" test; `make_notch` keeps nothing, 1 failed; the list not emptied, 1 error, the "nothing outlives its test" fixture; no `finally`, 1 failed; no survivor. Full suite, the standard command, four runs: **1281 passed** each time (1273 + 8; 16.7, 18.0, 17.0 and 17.6 seconds, 39 test files), no crash. **Said plainly:** the suite took 14.8 to 15.8 seconds before; these four runs are about 2 seconds slower. The agent's prototype had cost nothing in its own measurement; whether the difference is the fix or the machine was not found out. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **The motion survey** (§1.9 step 1): to be finished by the frontend agent when it can run again; its scratch files are where it left them.
- **The seven closed windows** that stay referenced to the end of the session (the crash line's step 3): not looked at; now a line of its own in §3.
- **The run time**, above.

### Status at the end of the session

- **Not committed:** rows 77 to 81 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 231 done and 195 open, of 426 (the crash line and the new test file's line done; one new open line, the seven windows).
- **Not verified:** the agent's own account of its work (it never came); a real display, Windows.
- **Nothing left running:** both agents' turns ended with the error; neither can run until the owner has seen to the key.

## 2026-11-28 — The owner asks for motion: the request, its reading and its steps are written down (checklist §1.9, new; no code changed)

The owner: "okay so add it in docs that i need motion and animations like ui  animations which fit our app cus it looks too static rn". In the round before they had asked whether there was "anything regarding" animations, and no record of an earlier request was found (row 79). This turn writes it down; it builds nothing and starts no agent.

- **Where it is now.** `TODO_CHECKLIST.md` has a new section, §1.9 "Motion and animation", with the owner's words, what moves today, how "fit our app" is read, and one counted open line with ten steps. `PREFERENCES.md` section 8 has the request as a product decision of the owner's, with its reading. The walkthrough has a "Planned, not built: motion" section with the reasoning.
- **What moves today (read in the code).** The expand (350 ms, `OutBack`) and collapse (`OutCubic`), the resize between tabs (250 ms), the pulse of the pill's dot (`ui/notch.py` lines 249, 250 and 716). Instant: the tab's content (`switch_tab()` sets the stack's index), the toast (`show()` and `hide()`), a new cue, and the 7 hover and pressed rules of `ui/theme.py`, since a Qt stylesheet has no transitions. The Template has 34 `transition` classes, 4 `animate-pulse` and an arrow that slides on hover.
- **The lead's reading of "fit our app".** Design is the lead's to decide here and the owner's to overrule, so no question was put. ALFRED sits beside a sales call and the design text calls it "stoic, immediate": motion is short and quiet and has a job; nothing loops for decoration except the listening pulse; text being read in a call is never moved; every animation ends in today's layout, so the pixel tests keep their meaning; all of it stops under the system's reduce-motion setting; only what Qt has is used.
- **Why a survey is step 1 and the switch is steps 2 and 3.** The font round showed what a step that edits nothing can save. And an animation added before there is one switch to turn motion off would have to be revisited for reduce-motion and for the suite's speed (the lead's notes from an earlier repository of this project say twelve waits for the 350 ms opening once cost the suite 4 seconds; that is not in this repo's files and was not measured here).
- **Not counted twice.** Three lines of §1.1 are part of this (pointer feedback on the pill, the pulse on the header badge, reduce-motion) and one of §3 (the pulse judged on a real display). They stay where they are, counted once; the steps of §1.9 point at them.
- **Checked here, one fact.** PyQt6 6.12.1 has `QAccessibilityHints.motionPreference()` (run offscreen: `MotionPreference.NoPreference`), so the reduce-motion line's "needs a per-platform lookup" may no longer hold. Not verified on a real display or on Windows.

**Checked by the lead.** The four files compared with their copies from before: the journal, the walkthrough and `PREFERENCES.md` have additions only, the checklist additions only. Top-level lines recounted: 195 open and 228 `[x]`, with the one indented line **229 done, 195 open, of 424**. No code or test file was touched, so the suite stands at the 1273 of row 79 and was not run again. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Status at the end of the session

- **Not committed:** rows 77 to 80 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 229 done and 195 open, of 424.
- **Not verified:** nothing of §1.9 exists yet.
- **Nothing left running:** no agent was messaged; both wait for the owner's word.

## 2026-11-28 — Second round: the crash is the harness's, not the app's, and a button takes its width from its text (checklist §3, the crash line, step 1; §1.8 font decision step 2)

The owner: "okay assign those tasks", the two named at the end of round 1. The same two agents, by message; each was told its task and the owner was told first. The owner also asked whether there was anything about animations; the answer, from the checklist, is at the end of this entry.

- **Backend: the crash, diagnosis only.** No tracked file was edited. The question was which dot, who deletes it, who still paints it, and whether the real app can crash this way.
- **The mechanism (run by the agent, the repro rerun by the lead).** A test builds a window and returns. The window is still shown, but the test's reference is gone; only pytest-qt's weak reference knows it, and it lives on as a cycle of Python objects that only the garbage collector can free. pytest-qt then processes Qt's events, and Qt calls back into Python: the pill dot's `paintEvent` (`CollapsedView.dot`, `ui/notch.py` line 715, the only `StatusDot` there is), or an `eventFilter` of `NotchWindow` or `ClickGuard`. If the collector happens to run inside that call it frees the window, 223 objects; sip deletes the C++ window with its children, among them the very object whose event is being delivered. The paint path prints "StatusDot has been deleted" first; the filter path faults with no message.
- **Nothing inside a live window is at fault.** With the window referenced, a forced collection in the same place frees 0 objects and the run survives.
- **The app is not exposed, the suite is.** `run_app()` holds the window in a local for the whole of `app.exec()`. The agent's control with the window kept, the collector at threshold 1, the dot pulsing and five toggles in one second survived 5 of 5. No patched screen is needed: a normal screen crashes 10 of 10 once the window is dropped. Not checked on a real display.
- **Why the first test.** It is only the first that leaves a window behind. A census found 94 of 1273 tests in 17 files that leave a top-level widget to the collector, 15 of them a closed one; with a collection forced inside the paint, 9 of 13 other exposed files crash, and 11 of 13 with the filters forced too.
- **A repro that crashes every time.** `sh .pytest_cache/crash/repeat.sh 10 collect-in-paint`: exit 139 ten of ten without pytest, with the same message. Controls `kept`, `no-gc`, `closed-flushed` and `kept-busy` exit 0.
- **Three fixes offered, all in `tests/conftest.py`, none built.** (1) `make_notch` keeps its windows in a list, two lines: a first test fails 3 of 3 today, but under forced collection one test still crashes, a window whose constructor raises. (2) An autouse fixture and a call hook hold every top-level widget from the end of the body to the fixture's teardown, about 12 lines: the whole suite passes under forced collection, at no cost in time. (3) `gc.collect()` after each body, about 6 lines: passes, about 25 seconds against 17. **The lead's choice: option 2 with option 1's two lines beside it** (the agent's pick; option 1 also covers a window dropped in the middle of a body). It is the next step under the checklist line.
- **Not found:** which allocation fires the collector in the plain suite; and why seven closed `NotchWindow`s stay referenced to the end of the session (first after `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running`; `run_app` alone does not hold them).
- **Frontend: font step 2.** `OpenMatrixBtn` was fixed at 110 pixels, which is what its text needs in Helvetica Neue and 4 less than it needs in the system font. **The lead's rule:** a button is never narrower than its text, whatever face the stylesheet resolves to; with today's fonts no pixel moves; the fix is in how the width is asked for, not a bigger number.
- **The fix is one line removed.** `ui/tabs.py` (+1 −1): `setFixedWidth(110)` is gone, a comment says why. Nothing around it depended on the 110: the text beside the button has stretch 1 and takes what the button leaves. The mockup's button has no width either, so no floor was added.
- **The test names no font.** `tests/test_buttons_fit_text.py` (new, 9 tests): every `QPushButton` in view (tab, header, tab bar) on each of the four tabs is at least as wide as its size hint, at today's sizes and with every `font-size` of the stylesheet 2 pixels larger. **The agent's reason:** the trial stacks would test nothing on Windows, where `.AppleSystemUIFont` does not exist; a larger size is wider on any system. A ninth test checks that the button grows with its text, because a fixed 124 would have passed the other eight.

**Checked by the lead.** Frontend: the diff and the test file read; the agent's 7 mutants rerun, both files restored and their checksums compared: the fixed width back fails 2 tests, a fixed 124 fails the grows test only, a cap of 110 fails 2, the three test-side mutants fail 1 each (one with 8 errors); **one survivor, a floor of 110 (`setMinimumWidth`), accepted: a floor never clips, so the rule allows it.** Pixel hashes of the pill and the four tabs under today's stacks are the same with and without the fixed width. `sizes.py` rerun: the "today" rows are as in row 78 (pill 380 by 42, content 243 by 36; 551, 649, 426, 535), and the trial's clipped list is empty in all eight configurations. Fail-first as reported and as the first mutant shows: 2 of 9 against the old line. Backend: `repeat.sh 5 collect-in-paint` rerun, a segmentation fault with "collected 223 objects; dot deleted now: True"; `kept` 0 0 0 0 0 with "collected 0 objects"; `no-gc` survives. **Taken from the agent's report and not rerun:** the census of 94 tests, the forced full-suite runs of the three options, the seven windows. Full suite, the standard command, twice: **1273 passed** (1264 + 9; 15.3 and 14.8 seconds, 38 test files), no crash in either; the frontend agent's four runs had none either. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### The owner's question about animations

No record of an earlier question was found in the three living files, `PREFERENCES.md` or the lead's notes. What the project has: **built**, the notch's expand (350 ms, `OutBack`) and collapse, the animated resize between tabs, the pulse on the pill's listening dot; **open** (§1.1), pointer feedback on the pill, a pulse on the header's `Listening` badge, the system's reduce-motion setting; **waiting for a real display** (§3), the pulse judged by eye. The owner was told this and asked to say if something else was meant. Nothing was added to the checklist.

### Found and not built

- **The crash's fix** (option 2 with option 1's lines), and the seven closed windows that stay referenced: steps under the §3 line.
- **A limit of the button rule (frontend; read):** a tab page may go below its layout's minimum width (`ui/widgets.py` line 160); text wide enough to overflow a row would squeeze buttons whatever their own settings. Two pixels more do not reach it.
- **Mockup mismatch (frontend; read):** the mockup's Open Matrix button is 11 pixels with smaller padding; the app's is 12.
- **Another fixed width:** `CloseBtn`, 24 by 24 (`ui/notch.py` line 813); "✕" needs no more at either size. No other button has one.
- **Lint:** `ui/tabs.py` has five lines over 110 columns that were there before; ruff is not installed here.

### Status at the end of the session

- **Not committed:** rows 77 to 79 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 229 done and 194 open, of 423 (one new counted line, the new test file).
- **Not verified:** a real display, Windows, a Mac with Inter; the crash's fix does not exist yet, so a run that ends with exit 139 is still rerun.
- **Nothing left running:** both agents have finished and wait for the owner's word.

## 2026-11-28 — Two agents started here: a refusal says which kind of folder, and the font change is measured before it is made (checklist §4 L1 step 3b-viii; §1.8 font decision step 1)

The owner: "setup the agents too, and start those tasks". The two agents of this chat were started, `backend` and `frontend`, the only two it may ever have. The tasks were the first two candidates of the setup; the third, step 3b-vii, is the owner's choice and was not built. The owner was told which task went to which agent before either was briefed.

- **Backend: 3b-viii.** A live start refused for a per-user folder that cannot be read printed `ALFRED: the context folder cannot be read`. With no variable to check and no window, nothing said which folder.
- **The lead's rule: the line says the kind of folder, never its path.** With the variable set every line is as it was, hint included. With no variable and the per-user folder in use the subject is "the per-user context folder", for all three reasons, so the wording follows one rule and not one case. The sample's lines are left as they are in this step.
- **How it is built.** `core/session.py` (+20 −5): `_NO_CONTEXT` now holds only what is said of the folder ("was not found", "has no .md file", "cannot be read"); a new `_context_folder_named(settings)` chooses the subject; `build_session()` joins the two. The exception is still `ContextError(None, sentence)` and `main.py` was not touched: it prints what it is given.
- **The agent's care with stand-ins.** Tests hand `build_session()` simple objects that lack `context_dir_from_variable` or `context_is_sample`. "Per-user" is said only when both fields are there and both are exactly `False`; a settings object that lacks an answer is not guessed at and gets the plain "the context folder". **Trade-off said by the agent:** a hand-built `Settings(context_dir=X)` would be called per-user; no production code builds one, so the rule stands.
- **Lines printed (run, except where marked).** Variable: `ALFRED: the context folder was not found; check ALFRED_CONTEXT_DIR`, and the same for "has no .md file" and "cannot be read". Per-user: `ALFRED: the per-user context folder cannot be read` (run); "was not found" and "has no .md file" there are reached only if the folder changes after it was chosen (the sentence run through `build_session()`, the printed line read). Sample: unchanged, `ALFRED: the context folder was not found` and its two sisters.
- **Frontend: the font decision, step 1, a measurement.** The owner decided on 2026-11-26: system fonts, Inter and SF Pro preferred, nothing bundled. The code still asks for `Manrope` and `JetBrains Mono` first. Before any change the agent measured what a change would do. No tracked file was edited; its scripts are in `.pytest_cache/fonts/`.
- **What Qt does with the names on this Mac (run by the agent, offscreen and with the Mac's own plugin, no window shown).** `Inter`, `Manrope`, `JetBrains Mono`, `Segoe UI` and `Consolas` are not installed; each resolves to the system font, like any unknown name. `Helvetica Neue` and `Menlo` are installed. **"SF Pro" cannot be asked for by that name:** `SF Pro`, `SF Pro Text`, `SF Pro Display`, `-apple-system` and `system-ui` are not families Qt knows and reach the system font only by fallback; `.AppleSystemUIFont` is the name that works. `SF Mono`, `ui-monospace` and `monospace` fall back to the system font, which is not fixed pitch; `Menlo` is the mono that exists.
- **So today's stacks give:** body text in Helvetica Neue (124 of 139 text widgets), the pill's title in the system font (Manrope missing), mono text in Menlo (14 widgets).
- **The warning explained.** Qt prints `qt.qpa.fonts: Populating font family aliases took 16-22 ms. Replace uses of missing font family "X"` once per process, for the first missing family it meets. A real start names "Inter" (from `run_app()`'s `QFont("Inter", 10)`). The "Sans Serif" the checklist mentions is the offscreen plugin's own default font and shows only where `setFont` is not called, which is the tests' window. With Inter dropped, walking the tabs names "Segoe UI". Only stacks made of installed families print nothing.
- **The trial.** `SANS` and `DISPLAY` = `'Inter', '.AppleSystemUIFont', 'Segoe UI', sans-serif`; `MONO` = `'Menlo', 'Consolas', monospace`; patched in from outside, `ui/theme.py` unedited. Body text moves from Helvetica Neue to the system font. Sizes on an 800 by 800 offscreen screen, today then trial: pill content 243 by 36 to 255 by 36 (the pill window stays 380 by 42); Copilot 560 by 551 to 548; Copilot with a long cue 635 to 644; Negotiation 649, Deals 426 and Privacy 535 do not move.
- **What the trial breaks.** One button: `OpenMatrixBtn` is fixed at 110 pixels (`ui/tabs.py` line 117) and needs 114; today it has 0 to spare. One test of 1263: `tests/test_panel_keyboard.py::test_a_control_that_takes_the_focus_is_scrolled_into_view[Deals CRM]`, where after Shift+Tab the field's top is 1 pixel above the view (today it sits exactly on the edge): a coincidence of pixels, not a pinned value. No test names a font family or a stack.
- **The split the measurement gives** (on the checklist under the font line): the button's width; the focused field wholly in view; the stacks; `run_app()`'s font; the warning (stacks filtered to installed families at start-up); and what waits for a real display, Windows, or a Mac with Inter installed.

**Checked by the lead.** The backend diff read whole. Fail-first rerun by the lead on a copy of the committed tree with the three new test files: 7 failed of 111, each on the missing "per-user" wording, as reported. The agent's 11 mutants rerun by the lead, no bytecode written, a second before each write and restore, on the three test files (111 tests): never per-user 7 fail, always 14, variable not asked 7, sample not asked 5, a missing variable field read as False 1, a missing sample field read as False 1, falsy for `is False` 3, per-user only for "unreadable" 3, subject reworded 7, missing and empty swapped 15, unreadable said as missing 6; no survivor; the file restored and its checksum compared. No line over 110 columns. Frontend: `sizes.py` rerun by the lead (the size table, the families in use, the clipped button and the three warnings agree with the report) and the trial suite rerun (1 failed, 1262 passed, 1 deselected, the same test). **Taken from the agent's report and not rerun:** the table of what each family name resolves to, and the native-plugin probe. Full suite, the lead's three runs of the standard command: **1264 passed** twice (1255 + 9; 15.4 and 15.8 seconds, 37 test files) and one crash, below. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### The crash that both agents reported

- **What.** `tests/test_best_practice_audit.py::test_window_survives_having_no_screen`, the first test of the suite, sometimes ends the whole run with a segmentation fault (exit 139). Qt's event loop calls `StatusDot.paintEvent` (`ui/widgets.py` line 59) on a dot whose C++ object is already deleted: "wrapped C/C++ object of type StatusDot has been deleted", then the fault, in pytest-qt's event processing after the test body.
- **Who saw it.** Both agents, each on its own, neither having been asked: backend on every run of the standard command with its tests in the tree, frontend on 11 of 11 runs with `-v` or an extra plugin (and 0 of 8 with plain `-q`). The lead: 1 of 3 runs of the standard command, then 0 of 2 with `-B`.
- **It depends on when Python's garbage collector runs.** With the collector off the suite passes; anything that changes the count of objects made before that test (the number of tests collected, a plugin, the cache of last failures) moves it.
- **It is older than this round.** The lead ran that one test alone with `gc.set_threshold(N)` for a range of N: the working tree crashed at N = 10, and a copy of the committed tree (`git archive HEAD`, in `.pytest_cache/`, deleted afterwards) crashed at N = 22. Neither agent's files are involved, and neither agent touched it.
- **Not fixed and not diagnosed further.** It is a counted open line in checklist §3 with the repro. Until then one green run is one sample: a run that ends with exit 139 in that test is this fault, and a rerun is the answer.

### Found and not built

- **3b-x (backend):** the sample's refusal lines have the same gap: with no variable and no window they say "the context folder" for the sample.
- **2c (backend; read, not run):** with the data folder locked, the start-up warning from `ensure_context_dir()` probably prints as a second line beside the refusal.
- **Fonts (frontend):** Helvetica Neue draws weight 600 as 500 and 900 as 700, the system font honours both, so headings get heavier with the change. Not measured: Windows, a Mac with Inter installed, a real window (this session has no screen), tooltips, the two child-process tests under the trial, content other than the default and one long cue.
- **Lint:** ruff and mypy are not installed in this checkout, so neither agent ran them.
- **Still open under L1:** 2a, 2b, 3b-vi, 3b-ix, and the decision 3b-vii.

### Status at the end of the session

- **Not committed:** rows 77 and 78 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 228 done and 194 open, of 422 (one new open line, the crash; the rest are steps).
- **Not verified:** a real display, Windows, a Mac with Inter; an account that can read everything (the permission tests skip there); lint.
- **Nothing left running:** both agents have finished and wait for the owner's word.

## 2026-11-28 — New checkout set up (`alfred-core`); the `alfred-base` rounds are in `main`, and the rules came from a file (no code changed)

A setup session in a fresh checkout, `alfred-core` (origin `ashu-s1ngh/alfred`), `main` at `07a20ad`, clean working tree. No code file was edited. The owner sent two messages: "check the prefrences.md file and add those as the prefrencea in this chat", then "setup".

- **The rules were read, not restated.** This is the first setup in which the owner did not repeat the four working rules: they pointed at `PREFERENCES.md` (89 lines, written in round 6, row 75). It was read whole and applies here as written. Nothing in it was edited.
- **One standing rule is not in that file.** In other projects the owner asked that every reply end by saying what comes next ("keep telling whats next so i dont need to ask"), and later made clear that such a list is information, not a promise and not an offer. `PREFERENCES.md` has the rule about a section for promised steps (section 4) but not this one. It is applied in this chat and the owner was told of the gap; whether the line goes into the file is theirs to say.
- **What `07a20ad` contains.** Timeline rows 69 to 76, the whole working tree of `alfred-base` (`git show --stat 07a20ad`: 21 files, 2,112 lines added, 71 removed): `core/config.py`, `core/llm.py`, `core/session.py`, `main.py`, `ui/formatting.py`, `ui/notch.py`, `ui/tabs.py`, three new test files (`test_context_folder_created.py`, `test_context_problem.py`, `test_privacy_context_line.py`), six test files that grew, `TESTING_MANUAL.md`, the new `PREFERENCES.md` and the three living files. `origin/main` is at the same commit, `git fetch --dry-run` reported nothing new, and there is no other branch.
- **Rows above are left as written.** Rows 70 to 76 keep "not committed", which was true when they were written (the convention of row 69). The commit is recorded in row 77, this entry, a new row and a new bullet in Appendix A, and a new paragraph in the checklist.
- **Found: `main` still lacks rows 57 to 62 (unchanged since row 63).** Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 25) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py`, neither `QT_WINDOW_REVIEW_2026-11-28.md` nor `PROJECT_METADATA_REVIEW_2026-11-28.md` exists. The ten decisions of that checkout are in `PREFERENCES.md` section 8, so the decision "default model `openai/gpt-oss-120b`" reads here as decided and not built. **Not verified:** the `alfred-next` folder was not opened (everything stays inside this repo root). This row is 77 and the next lesson 264; 57 to 62 and 198 to 209 stay free.
- **Read against the code.** 37 test files; 3,747 lines in `core/`, `ui/` and `main.py`. The lines round 7 left open are as the checklist says: the refusal text is still "the context folder cannot be read" with no word on which folder (`core/session.py` line 344; step 3b-viii), and the fonts are still `Manrope` and `JetBrains Mono` first in `ui/theme.py` (lines 34 and 35) with `QFont("Inter", 10)` in `ui/notch.py` line 929 (§1.8, "Apply the font decision").
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, under a 300-second hard limit: **1255 passed, 0 failed, 0 skipped**, offline, 16.7 seconds (a first run in a new `.venv`). It matches row 76.
- **No rule exception.** Install and suite ran in the foreground; nothing was written or read outside the repo. No agent was started, nothing was looked up online about models or anything else (the install fetched the three packages, as at every setup), nothing was committed.
- **Checklist totals recounted.** 193 open and 227 `[x]` lines, which with the one indented line is 228: **228 done, 193 open, of 421**, the figures row 76 gave for `alfred-base`, now the committed ones.

### Candidates for the next item

The first two are the tasks named to the owner at the end of round 7. The owner chooses; nothing is started before that, and no agent exists in this chat yet.

| Rank | Candidate | Where | Read today | Offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | L1 step 3b-viii: a refused live start says "the per-user context folder" when no variable named it, still with no path | §4, under the L1 line; `core/session.py`, `main.py` | The text is one sentence for both cases; with no variable and no window nothing says which folder | Yes |
| 2 | The font decision, first step: measure what changes when `ui/theme.py` asks for system fonts (Inter and SF Pro first, nothing bundled) | §1.8, "Apply the font decision"; `ui/theme.py`, `ui/notch.py` `run_app()` | `Manrope` and `JetBrains Mono` are asked for first and are not shipped; sizes are pinned by tests, so the step is a measurement before any change | Yes; how it looks on a real display stays a manual check |
| 3 | L1 step 3b-vii: the owner's choice for a live call on the sample's demo prices (leave it, mark it during a call, or refuse the start; the lead's pick is to mark it) | §4, under the L1 line | Asked in round 6 and not yet answered; not to be built before an answer that names an option | The owner's decision |

**Not candidates here:** what `alfred-next` already did (§7 steps 6 and 8, the default model, the accessible names) and lint step 2; anything parked (a real key, display, Windows, a real device, the owner's name and year; screen awareness; system audio); model tasks that would need a lookup online. Also open under L1 and smaller: 2a, 2b, 3b-vi, 3b-ix.

### Status at the end of the session

- **Committed:** everything through timeline row 76, as `07a20ad`, except rows 57 to 62, which are not in `main`.
- **Not committed:** this entry, timeline row 77, the Appendix A row and bullet, one paragraph in `TODO_CHECKLIST.md`, lesson 264 in `PROJECT_WALKTHROUGH_AND_LESSONS.md`.
- **Checklist totals:** 228 done and 193 open, of 421 (unchanged by this session).
- **Not verified:** the contents of `alfred-next`; and, unchanged, nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** every command ran in the foreground and has exited; this chat has no agents.

## 2026-11-28 — Seventh round: a folder that could not be read is not replaced by the sample, and a shorter screen keeps the focus in view (checklist §4 L1 step 3b-iii; §4.1 step 6a-vii)

The owner asked "any promises left? go ahead if yes". Two were: the tasks named at the end of round 6. Step 3b-vii is a decision put to the owner, and a go-ahead is not a choice among its three options, so it was not built and still waits.

- **Backend: 3b-iii.** `_context_dir_in_use()` chose the per-user folder "as soon as it holds a `*.md` file" by a `glob` of its own, and `glob` reports a folder it may not list as empty. So when the owner's real context sat in a per-user folder that had lost its permissions, ALFRED read the sample: the Privacy tab said in amber to put a file into the very folder that held one, and a live call would have run on demo prices.
- **The lead's rule: the sample stands in for a folder that is not there or holds no file, never for one that could not be read.** The function now asks `context_problem()`: nothing wrong, or "unreadable", chooses the per-user folder; "missing" and "empty" choose the sample, as before. `core/config.py` +8 −5; the third copy of the listing is gone.
- **The fix is one line because rounds 4 to 6 built the rest.** With the per-user folder kept as the one in use, the tab's red line ("This folder, or a file in it, could not be read when ALFRED was opened:") and the refused live start ("the context folder cannot be read", or the file's name for one file) follow with no new code. The agent showed each through the real window, `build_session()` and `main()`; no file of `ui/` was edited.
- **Trade-offs said.** `load_settings()` now opens each `*.md` file of the per-user folder for one byte; its docstring says so. `core/config.py` imports from `core/llm.py`: no cycle, and the test that importing `core` loads no optional package still passes. With the variable set the per-user folder is not looked at at all; a test makes reading it fail loudly to prove it.
- **Frontend: 6a-vii, a line left by an earlier checkout.** The panel is capped at the screen's height and the tab scrolls inside it. A screen change re-fits the panel and nothing looked at the focus. Reproduced with numbers: Save Deal in view on a 520-pixel screen, scroll value 28; with the screen 40, 60 or 100 pixels shorter the button was cut by 24, 44 and 84 of its 33 pixels and the value had not moved; the same halfway through an opening.
- **The lead's rule: the toast's rule, because it is the same event from the user's chair.** The room for the tab got smaller through no act of theirs, so the control with the focus stays in view if it was wholly in view, and one the user had scrolled away from is not pulled back. `reposition()` (`ui/notch.py`, +16 −5) asks before the re-fit and calls `_scroll_to_focus()` after it. The question "is the focus wholly in view" is now one small method, `_focus_in_view()`, shared with `show_toast()`.
- **During an opening.** A visible-region question means nothing in a window that is half grown. The agent's answer: a running animation is played out to its end first, and that end is the size for which an opening from the keyboard had placed the tab (6a-vi); then the question, the re-fit, the scroll. A panel the mouse opened at its top is, correctly, not scrolled.
- **A number in the old line was measured and corrected.** It spoke of "Qt's 50-pixel margin". The room below a focused control is 5 to 50 pixels: 50 only where Tab had to scroll to reach it, 16 for a tab's last row. The cut starts one pixel past that room, and a test pins the pixel.
- **A surviving mutant, reported as one.** "Scroll by the view, not at the final size" failed no test. The agent's reading, accepted: it is equivalent here, since a screen change snaps the window and the present size is the final one. It is in the record as a survivor with its reason, not left out of the table.

**Checked by the lead.** Both diffs read. Fail-first as reported: 6 of 11 (backend), 17 of 60 (frontend; the file collects 61). Mutants run again by the lead, no bytecode written, a second before each write and restore. Backend, four: the old listing back, 6 fail; unreadable choosing the sample, 8; empty choosing the per-user folder, 4; the per-user folder asked with the variable set, 2. Frontend, five: no scroll after a screen change, 18; the was-in-view condition dropped, 3; the question asked after the re-fit, 18; the animation left running, 6; the toast ignoring was-in-view, 1. Full suite: **1255 passed** (1218 + 11 + 26), 14.9 seconds, 37 test files. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **3b-viii:** a refused live start for a per-user folder prints "the context folder cannot be read" and, with no variable and no window, does not say which folder.
- **2b:** with a data folder that cannot be entered, `ensure_context_dir()` warns that the folder "could not be created"; it exists. Run by the agent in the temp home.
- **3b-ix:** a `*.md` name that is a broken link counts as no file (read, not run).
- **Not verified, and said by the agent:** playing the animation out sets the old end geometry for an instant before the new one; whether a real display shows that frame is unknown.
- **Still open under L1:** 2a, 3b-vi, and the decision 3b-vii.

### Status at the end of the session

- **Not committed:** rows 69 to 76 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 228 done and 193 open, of 421 (unchanged: steps only).
- **Not verified:** a real display or a second monitor; Windows; an account that can read everything (the permission tests skip there); lint.
- **Nothing left running:** both agents are idle and wait for the owner's word.

## 2026-11-28 — Sixth round: no context at all refuses a live start, the tab bar follows the mouse rule, and the owner's rules get a file of their own (checklist §4 L1 steps 3b-v and 4b; §4.1 step 6a-v)

The owner assigned the two steps by name ("lessgo with backend 3b-v, frontend 6a-v") and asked for a file holding every preference and rule given so far.

- **`PREFERENCES.md`, by the lead.** A new file at the repo root: the four working rules in the owner's words, then tests, staying inside the repo, replies, the size of the work, the three living documents and the history rule, commits, the two agents, online lookups, background work, how decisions are asked, what is parked, and the product decisions. Each line carries the day it was said; where the owner's words left room (which "history", whether "outside the repo" covers looking), the line says how it is read. **Found while writing it:** the ten decisions of 2026-11-28 exist in no file of this checkout; they were recorded in `alfred-next`, whose work is not in `main`. They are repeated in the new file from the lead's notes, marked as such. The file name follows the other documents at the root; the owner wrote "prefrences.md".
- **Backend: 3b-v, its own finding, the lead's pick with the owner's go-ahead.** *A live session never starts without the whole context.* Round 5 refused a start on a file that cannot be read; a folder with no file at all still started, on the prompt "(no context files found)". Now any answer of `context_problem()` refuses the live start: `core/session.py` (+29 −3, about 11 of logic), `main.py` (+6 −2).
- **The decisions in it.** *Where:* on the live path of `build_session()` only; `build_system_prompt()` and `load_context()` are untouched, since other callers and the manual's rehearsal use them, and the idle app still does not look at the folder. *One exception:* the same `ContextError`, with no file name and the sentence as its reason, so `main()` keeps one `except` and chooses the line by whether a file is named. *The order is the design:* the loader runs first, then the folder is asked. A folder with files of which one cannot be opened answers "unreadable" too, and asked first it would have hidden the file's name behind the general line; a mutant that swaps the two fails two tests. *The lines:* "the context folder was not found", "... has no .md file", "... cannot be read", each with "; check ALFRED_CONTEXT_DIR" exactly when the variable named the folder. No path. *A test that had to change:* one existing live-session test was given a context file, which a live session now needs.
- **Frontend: 6a-v, a line left by an earlier checkout.** The rule of 6a-i (a tab opened with the mouse opens at its top; only the keyboard scrolls to the focus) held for the four opener buttons only. On a Mac a click does not give a button the focus, so on the tab bar the focus stayed in a tab and the scroll followed it. Offscreen Qt behaves like Windows, so the Mac was simulated by the one property that matters, a focus policy a click does not satisfy, in the tests only. Measured first: scroll value 364 after the click, from another tab and on the open tab's own button; 0 after the change. `ui/notch.py`, about 8 lines: the tab-bar buttons join the loop that installs the filter.
- **The fault the agent found in the design.** The lead said: the same filter, no second mechanism. The filter's condition was "the tab changed", and a click on the open tab's own button changes no tab but, with the focus left in the tab, scrolled all the same. "The tab changed" had been standing in for "the mouse clicked". The condition is now the thing itself: the button accepted the release and is enabled (a disabled button leaves the event accepted without a click, which a test pins).
- **The second half of the line was the wrong way round.** It said a filter installed later on those buttons would not see the release. The lead's brief doubted it and asked for a probe, not a lookup. The probe: a later filter sees the release, then the window's, then the click; an earlier one sees the press only. No button that opens a tab carries a `ClickGuard`, and `ClickGuard` needs presses only, so nothing is lost today. One test pins both directions, and the checklist line now says what holds.
- **Checked for a side effect by the lead.** With the new condition the four openers also go to the top on any click, changed tab or not. Read in `ui/notch.py`: each of their handlers always shows another tab, so no click on them can scroll away the button just pressed. A click on the open tab's own button puts that tab at its top on every platform; that is the rule, applied evenly.
- **Step 4b, by the lead, documents only.** The walkthrough's packaging notes and the checklist's packaging line said "bundle `context/`". Both now say: the sample `context.md` only; the owner's real context is in the per-user folder and must never be in a bundle. That closes L1 step 4.

**Checked by the lead.** Both diffs read. Fail-first as reported: 8 (backend: 6 where `main()` returned 0, 2 where `build_session()` did not raise), 2 of 72 (frontend; the other six new cases guard unchanged behaviour). Mutants run again by the lead, no bytecode written, a second before each write and restore. Backend, six: the check removed, 8 fail; the folder asked before the loader, 2; the hint always, 3; never, 3; "empty" given the line of "missing", 3; exit code 0, 8. Frontend, five: the filter not on the tab bar, 2; never to the top, 10; the release delivered twice, 3; any release to the top, 3; a disabled button counted, 1. Full suite: **1218 passed** (1203 + 7 + 8), 15.5 seconds, 37 test files. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **3b-vii, a decision for the owner.** With no file in the per-user folder a live call starts on the sample's demo prices. On purpose since step 1, and amber on the Privacy tab, but nothing on the pill or the live view says it during the call. Options: leave it; mark it where it is seen during a call; refuse a live start on the sample. The lead's pick: mark it, do not refuse (a new install must be able to be tried).
- Without the variable the refusal line names no remedy; that happens only if the sample folder itself is gone.
- **Still open under L1:** 2a, 3b-iii, 3b-vi.

### Status at the end of the session

- **Not committed:** rows 69 to 75 and everything in them, `PREFERENCES.md` included. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 228 done and 193 open, of 421 (unchanged: steps only).
- **Not verified:** a real Mac display (the Mac is simulated by focus policy); Windows; a real live start; lint.
- **Nothing left running:** both agents are idle and wait for the owner's word.

## 2026-11-28 — Fifth round: the tab says in red that there is no context, and an unreadable file refuses a live start (checklist §4 L1 steps 3b-ii and 3b-iv)

The owner assigned the two steps by name ("give frontend step 3b-ii and the backend 3b-iv") and asked to keep being told which task goes to which agent; that is now said at the start and at the end of every round.

- **Two tasks that touch the same function, kept apart by the brief.** The frontend wires `context_problem()` into the tab while the backend changes the loader beside it. The backend's brief froze that function's name, words, signature and answers for the round; the frontend's said the function would not move under it. Neither needed the other's file.
- **Backend: 3b-iv, the traceback pinned last round.** *The lead's rule: a live start does not go ahead on part of the context.* Skipping the file that cannot be read would let the copilot advise without the prices or the floor that file may hold, in silence. So the start is refused, as it is for a database that cannot be opened. `load_context()` (`core/llm.py`, +22 −1) now reads all the files or raises `ContextError`, carrying the file's name alone and the reason; `main()` (+6 −1) catches that one exception around `build_session()`, prints `ALFRED: cannot read the context file pricing.md (Permission denied)`, and returns 2 with the store closed.
- **Decisions in it.** *Converted where it is raised:* only the reading of a file is wrapped, and a test raises another `OSError` from building the session to show that `main()` does not call it a context problem. *`ContextError` is an `OSError`:* the agent's choice, so a caller or a test that already guards `OSError` is still guarded, and round 4's property holds as written. *The name, not the path:* a path holds the account's name. *The idle app is untouched:* with no key the context is never read, and a test makes sure this fix did not add a read there.
- **Frontend: 3b-ii.** The window asks `context_problem(settings.context_dir)` once, where it fills the card, and passes the answer in; the tab itself touches no disk and stays testable with plain strings. A problem comes before the four states of round 3: the status line is red, "ALFRED has no context to advise from.", then the reason, the folder, and "Set by ALFRED_CONTEXT_DIR." when the variable set it. `ui/notch.py` +3 −1, `ui/tabs.py` about 18 lines.
- **The fault the agent found: the tense.** The lead's reasons were in the present ("This folder does not exist:"). The folder is asked about once; if the owner mends it while ALFRED runs, the sentence turns false and stays on screen. The agent wrote them in the past, tied to the moment of the check: "This folder was not found when ALFRED was opened:", "This folder had no .md file when ALFRED was opened:", "This folder, or a file in it, could not be read when ALFRED was opened:". True for as long as they are shown, and they point to the cure, which is to open ALFRED again.
- **What the new call did to the old tests.** Tests of the neutral states built settings on folders that were never on disk. Through the window those now read, correctly, as missing. The agent moved them to real folders under the temp folder, and sends the 120-character paths straight to `show_context()`, so no test asks the disk about a path at the filesystem root. One test alone patches the function, to prove it is asked exactly once and only with settings.
- **A fault in the mutation checks themselves, found by the backend agent.** Two of its mutants first gave the wrong result: Python reuses a cached `.pyc` when the source has the same size and the same second of modification, and a same-size mutant restored within the second is exactly that. It reran with no bytecode written and a one-second gap. **What it means for rounds 1 to 4:** every mutant there was reported as failing a test; a stale copy of the original would have shown as a mutant that survives, and none did, so no fix was passed on a false proof. The remaining risk is that two neighbouring same-size mutants were told apart wrongly in a table. Not rerun (the scripts no longer match the code); from this round the lead's script writes no bytecode and waits a second before restoring.

**Checked by the lead.** Both diffs read; the render of the missing folder looked at (red line, reason, folder, "Set by"), made by calling `show_context()` directly, so no disk was asked. Fail-first as reported: 4 of 8 (backend), 12 of 34 (frontend). Mutants run again by the lead, no bytecode written. Backend, six: the conversion removed, 4 fail; `main()` not catching, 2; `main()` catching every `OSError`, 1; the path in the message, 4; the file skipped, 11; exit code 0, 2. Frontend, six: the problem ignored in the window, 7; never red, 9; the folder hidden, 11; "Set by" lost, 4; the sample winning over a problem, 2; asked without settings, 1. Full suite: **1203 passed** (1184 + 7 + 12), 17.4 seconds without bytecode, 37 test files. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **3b-v, a decision with the lead's pick.** A folder that gives the model nothing at all (missing, empty, or one that cannot be listed) still lets a live session start on "(no context files found)"; pinned by a test named `test_today_...`. The backend agent's view and the lead's pick are the same: refuse that start too, one line and exit 2. It changes what the app does on a mistake in the set-up, so it is named to the owner before it is built.
- **3b-vi, four small things from the frontend agent:** the pill and the badge do not show a context problem; the unreadable file is not named on the tab; nothing is asked again while ALFRED runs; a broken sample used as the fallback no longer names the per-user folder.
- **Still open under L1:** 2a, 3b-iii, 4b.

### Status at the end of the session

- **Not committed:** rows 69 to 74 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 228 done and 193 open, of 421 (unchanged: steps, no new counted line).
- **Not verified:** Windows; a real live start (the live path runs with stand-in modules); an account that can read everything (the permission tests skip there); lint.
- **Nothing left running:** both agents are idle and wait for the owner's word.

## 2026-11-28 — Fourth round: the code can say what is wrong with a context folder, and the rehearsal stops reading the home folder (checklist §4 L1 steps 3b-i and 4c)

The owner said "continue and keep the docs updated". The two steps named as next went to the same two agents by message.

- **Read first, and step 3b grew.** The line said "a per-user folder that cannot be read is said on the tab". Reading `load_context()` showed the commoner case: `ALFRED_CONTEXT_DIR` naming a folder that does not exist, or one with no `*.md` file, gives the model the prompt "(no context files found)", so the copilot advises with no services, no prices and no floor, while the Privacy tab says "Your context is read from:" as if all were well. A third case was suspected: a file that cannot be opened. So 3b was split into four on the checklist before any work: 3b-i (the code can tell), 3b-ii (the tab says it), 3b-iii (the per-user folder that cannot be listed), 3b-iv (the suspected crash, to confirm).
- **Backend: 3b-i.** `context_problem(context_dir)` in `core/llm.py` (+33 −4, about 24 lines of code): `None` when the folder gives the model at least one file, else one of three fixed words, `"missing"`, `"empty"`, `"unreadable"`, each a constant the tab can import. It never raises and changes nothing; a file is opened and one byte read, to see that it can be, and nothing is kept. **Not wired on purpose:** this round the code learns to tell; saying it is the next step.
- **The property the brief asked for.** The check and the loader must not disagree: `context_problem(folder) is None` exactly when `load_context(folder)` returns something without raising. Both now use one listing, `_context_files()`, and one test asserts the property over ten arranged folders. `load_context()`'s behaviour is unchanged.
- **Two faults the agent found in the design.** (1) The lead's "build both on the same listing" is not enough: `glob()` shows a folder that cannot be listed as an empty one, so the shared listing is blind exactly where "unreadable" matters. The function lists the folder once more itself with `os.scandir`, and a test with real permissions proves it. (2) "Missing" decided by `is_dir()` would also cover a folder behind a parent this account may not enter: it exists, and telling the owner to create it would be wrong. That now answers "unreadable".
- **3b-iv confirmed, and pinned as it is.** A `*.md` file that cannot be opened raises `PermissionError` out of `build_system_prompt()` and `build_session()` for a live session, and `main()` does not guard it: a traceback. Shown by a test with stand-in modules for the optional packages, named `test_today_...`, to be turned round when the fix comes. Without a key the context is never read, so the idle app starts.
- **Frontend: 4c, its own finding, one file.** The rehearsal script in `TESTING_MANUAL.md` section 1.5 built its window's settings with `load_settings(env={})`. An empty mapping hides every variable, so the context default was looked up: a listing of the real per-user folder, by a script whose header says it needs nothing. Since round 3 the same call stops on an account with no home folder. The line is now `load_settings(env={"ALFRED_DB_PATH": str(db), "ALFRED_CONTEXT_DIR": "context"})`, with `db` the path the script's `Store` already used.
- **Proved inside the repo, with a trap.** A scratch home under `.pytest_cache/` held a per-user `context` folder with a `trap.md`. The script was extracted from the manual as printed, not retyped. Old script: the settings chose the trap folder and the prompt held the trap's word (the defect, reproduced without leaving the repo). New script: the sample, the variable recorded, only `context.md`, no trap word; the card shows the state "sample, set by the variable", and a note in the manual says that this is the script's doing and not a defect. A real key cannot reach the rehearsal in either version: an `env` mapping replaces the environment (run, with a made-up key in the shell) and no `.env` is read (read).

**Checked by the lead.** Both diffs read. Fail-first as reported: 22 of 22 (the function did not exist). Mutants run again by the lead with a script of its own, eight: always `None`, 18 fail; files not opened, 8; empty said as missing, 3; missing said as unreadable, 4; no second listing, 3; an `OSError` let through, 8; a folder named `x.md` counted, 2; the loader keeping its own listing, 5. No caller of `context_problem` outside `core/llm.py` (searched). The manual's new settings line and note read. Full suite: **1184 passed** (1162 + 22), 14.5 seconds, 37 test files. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **3b-ii:** the tab does not say any of it yet. **3b-iii:** `_context_dir_in_use()` has its own copy of the listing and still falls back to the sample when the per-user folder cannot be listed. **3b-iv:** the traceback above.
- A limit of the three words, noted by the agent: "unreadable" does not say whether it is the folder or a file, nor which file. Enough for one line on the tab; a file's name would be for a later step.
- **Still open under L1:** 2a, 4b.

### Status at the end of the session

- **Not committed:** rows 69 to 73 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 228 done and 193 open, of 421 (one new test-file line in §3).
- **Not verified:** Windows; an account that can read everything (the permission tests skip there); the rehearsal's seven scripted rows were not replayed after the edit, and nothing was run on a real display; lint.
- **Nothing left running:** both agents are idle and wait for the owner's "continue".

## 2026-11-28 — Third round: no home folder gives one line and not a traceback, and the Privacy tab stops guessing (checklist §4, the no-home line; L1 step 3c-ii)

The owner said "continue". The two steps named as next went to the same two agents by message. Neither needed a split: each was one behaviour.

- **Backend: the line it had found itself.** With no home folder and a path variable left unset, `load_settings()` raised `RuntimeError` from deep inside `Path.home()`, and `main()` catches `ValueError` only: a traceback for a mistake in the set-up. Reproduced first in tests (7 failed on the uncaught error).
- **The lead's rule, and what was decided against.** *With no home folder, every path must come from a variable.* The other choice was to fall back to the sample for the context, as an account with a home does until it has a file. It was refused: an account without a home is set up on purpose (a service, a container), and quietly negotiating on demo prices is what L1 exists to prevent. For the database there is no fallback to offer anyway. One rule for both is easier to say on one line.
- **The fix (`core/config.py`, +9 −1; `main.py` untouched).** When a path variable is unset, `load_settings()` asks for the data folder once, inside a `try`, before the defaults are built, and turns that one `RuntimeError` into `ValueError("no home folder was found: set ALFRED_DB_PATH and ALFRED_CONTEXT_DIR")`, naming exactly the variables that are missing. `main()` then prints its usual `ALFRED: invalid configuration: ...` and returns 2. **Narrow on purpose:** only the one call is wrapped, so a `RuntimeError` from anywhere else is not relabelled as a missing home; a test raises one from each default and sees it pass through. The message holds no path and none of the error's own text.
- **Frontend: step 3c-ii.** The card was deciding "Set by ALFRED_CONTEXT_DIR." by comparing two paths as text, and hedging on the sample ("unless ALFRED_CONTEXT_DIR is set") because it could not know. It now reads `Settings.context_dir_from_variable` (round 2). `ui/notch.py` 6 lines, `ui/tabs.py` about 13 in `show_context(folder, is_sample, from_variable, real_folder=None)`.
- **Four states, each sentence true by construction.** (1) Sample as the fallback: "Put your own .md file in:", the per-user folder, "ALFRED reads it the next time it is opened." (2) Sample because the variable names it: "Set by ALFRED_CONTEXT_DIR. Point it at the folder with your own .md file. ALFRED reads it the next time it is opened.", with no path, because a file put in the per-user folder would not be read and offering that folder would be a lie. (3) A real folder the variable set: the folder and "Set by ALFRED_CONTEXT_DIR.", now also when the variable names the per-user folder itself, in any spelling. (4) A real folder with no variable: the folder alone. The restart sentence in state 2 is the agent's addition: a changed variable also takes effect only at the next start.
- **A side effect worth having.** The window asks for the per-user folder only in state 1, the one state that shows it. With the variable set it no longer asks for the home folder at all; the guard for a missing home stays for settings built by hand.
- **How the two tasks met.** Since this round an account with no home and no context variable never reaches the window (the backend's message stops it), so the card's no-home sentence is reachable only with settings built by hand. It is kept, and tested: the window does not depend on who built its settings.
- **A question the lead asked before recording.** The backend's report said an empty `HOME` gives `/` as the home folder, "and start-up warns". Run or read? Running `main()` that way would have looked for files and tried to make a folder under the root, outside the repo. The agent's answer: only `Path.home()` was run, which touches no disk; the rest was read from the code. Recorded as read, not run.

**Checked by the lead.** Both diffs read; the render of state 2 looked at (amber line, two wrapped lines, no path). Fail-first as reported: 7 of 10 (backend), 11 of 22 (frontend). Mutants run again by the lead with a script of its own. Backend, four: the conversion removed, 7 fail; the message always naming both, 4; every `RuntimeError` relabelled, 2; the home folder asked for with both variables set, 2. Frontend, seven: the flag ignored in the window, 5; the hedge back, 4; "Set by" always, 2; never, 3; state 2 gone, 1; the home folder always asked for, 3; the guard removed, 2. The no-home script of round 1 still prints "window built". Full suite: **1162 passed** (1147 + 10 + 5), 13.9 seconds, 36 test files. Nothing was looked up online, nothing outside the repo was read, nothing was committed.

### Found and not built

- **Under the no-home line:** an empty `HOME` is not "no home"; whether it should count as none is a decision, noted there.
- **Step 3b**, again from the frontend: a folder the variable names that holds no `.md` file still reads "Your context is read from:".
- `Settings()` built by hand still raises `RuntimeError` from its default factories with no home folder; left, nothing in the app builds it that way.
- **Still open under L1:** 2a, 3b, 4b, 4c.

### Status at the end of the session

- **Not committed:** rows 69 to 72 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 227 done and 193 open, of 420.
- **Not verified:** Windows (its branch is tested with `sys.platform` patched); a real account with no home folder (simulated by patching `Path.home`); lint.
- **Nothing left running:** both agents are idle and wait for the owner's "continue".

## 2026-11-28 — Second round: the settings know who chose the folder, and the testing manual stops writing into the home folder (checklist §4 L1 steps 3c-i and 4a)

The owner said "continue, keep the docs updated". The two steps named as next went to the same two agents by message; no new agent was made.

- **Found by the lead while preparing the briefs, and it reshaped both.** Step 4 looked like a wording fix ("the documents that still name `context/`"). Reading `TESTING_MANUAL.md` for it showed more: its APP command starts `main.py` with the database inside the repo and nothing else, and since step 2 of this morning that start makes `context` in the tester's real home. A manual whose first rule is "stay in the repo" told its reader to leave it. The cure for a tester is to name a context folder in the command, and the natural one is the sample; but in round 1 a variable naming the sample still made the folder (a soft edge, pinned). So step 3c stopped being tidiness and became the thing step 4 needs.
- **Split first.** 3c into 3c-i (`core/`: record who chose, and use it at start-up) and 3c-ii (`ui/`: the tab uses it; later). 4 into 4a (the manual; an agent), 4b (the packaging notes; the lead, later) and, found during the round, 4c.
- **Backend: 3c-i.** `Settings.context_dir_from_variable` (`core/config.py`, +5 −3), set by `load_settings()` exactly when `ALFRED_CONTEXT_DIR` gave the folder, from the environment or from `.env`. `ensure_context_dir()` returns first when it is true. **One rule, no exceptions:** the variable set means nothing is made and nothing is said, whether it names the per-user folder itself, the sample or any other place; the owner said where the files are, and a missing place is for the screen to say (step 3b). The early return comes before the home folder is asked for, so an account without one, with the variable set, no longer gets a warning at every start.
- **The agent's two choices, both accepted.** *The path comparison of step 2 is dropped:* after the early return, settings from `load_settings()` can only hold the per-user folder or the sample, so it was dead code for `main()`. The cost: settings built by hand with another folder now get the per-user folder made; only `main()` calls the function, and a test says so. *The `RuntimeError` catch stays:* it is now reachable only with settings built by hand, and has its own test. No fault was found in the design this time.
- **Frontend: 4a, one file.** `TESTING_MANUAL.md` (+30 −8): the definition of APP, the table of section 1.4, the background snippet, the `.env` note of 1.6 and the Windows line of 1.7 all set `ALFRED_CONTEXT_DIR="$PWD/context"`; a paragraph says why; a terminal-only check, "What a start creates", shows both cases in a scratch home inside the repo; 1.6 says where real context goes and that the `CONTEXT FILES` card names the folder; a dated "Amended" line sits under the first paragraph, and the "Written" line is untouched.
- **How the agent was kept inside the repo while the rule was still being built.** The two tasks ran at the same time, so the manual's promise ("with the variable, nothing is made") was not yet true when the agent began. Its brief made every run of its own carry `HOME` pointed at a folder under `.pytest_cache/`, whatever the code did at that moment. By the time it ran its checks the backend's change was in.
- **One slip, reported by the agent itself.** After cleaning up, it ran one `ls -d` on the real per-user data folder to confirm nothing had been made there. That is a look outside the repo, against the owner's rule; it showed no such folder, wrote nothing, and is told to the owner as it is (problem 123). The check it wanted was already answered by the scratch home.

**Checked by the lead.** Both diffs read. Fail-first as reported: 14 of 49 across the backend's two files. Mutants run again by the lead with a script of its own: the early return removed, 9 fail; the field never set, 13; always set, 10; the return after the home lookup, 1; the return not for the sample, 2; the default true, 2. The manual's "What a start creates" was run again verbatim by the lead: with the variable, exit 0 and only the scratch home; without it, exit 0 and `ALFRED` and `ALFRED/context` both `drwx------`; the scratch folder deleted afterwards. Full suite: **1147 passed** (1132 + 15), 14.6 seconds, 36 test files. Nothing was looked up online; nothing was committed.

### Found and not built

- **A new line in §4:** with no home folder and neither path variable set, `load_settings()` raises `RuntimeError` and `main()` shows a traceback (it catches `ValueError` only). Older than today's work; found by the backend agent.
- **Step 4c:** the rehearsal script of the manual's section 1.5 calls `load_settings(env={})`, which looks for `*.md` files in the real per-user folder: a read outside the repo.
- **Under the manual's own line in §5:** the file ends at section 1.7; sections 2 to 9 of its contents list were never written.
- **Still open under L1:** 2a, 3b, 3c-ii, 4b.

### Status at the end of the session

- **Not committed:** rows 69 to 71 and everything in them. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 226 done and 194 open, of 420 (one new open line).
- **Not verified:** Windows (the manual's Windows line, permission bits); a real per-user folder in a real home, on purpose; lint.
- **Nothing left running:** both agents are idle and wait for the owner's "continue".

## 2026-11-28 — Two agents started here: the context folder is made at start-up, and the Privacy tab says whose prices are in use (checklist §4 L1 steps 2, 3a and 3a-i)

The owner asked for two agents, one for the backend and one for the frontend, each with a role and one task at a time; never more than two, the same two reused; a task that is too long split on the checklist. The two candidates of the setup went to them.

- **Starting them.** The first two start calls failed: the machine was offline, and so was the shell. The list of agents was read before trying again and was empty, so the second attempt, once the machine was back, made exactly two: `backend` (role: `core/`, `main.py` and their tests) and `frontend` (role: the window in `ui/`, its look and its tests). Same tree, disjoint files; each brief carried the owner's rules (inside the repo, nothing online, no git writes, no edits to the three living files, tests first, a proof by mutants, stop after the one task).
- **Split first.** L1 step 3 asked for two things: say which folder is in use, and say when the per-user folder cannot be read. The second needs `core/config.py` to notice it, which is the other agent's file. So the step became 3a (`ui/` only, from what `Settings` already holds) and 3b (later), written on the checklist before any agent started.
- **Backend: L1 step 2.** `ensure_context_dir(settings)` in `core/config.py` (+17), one call in `main()` (+2 −1) after the database has opened and before the session is built. The lead's design, built as briefed but for one point: the data folder and then `context`, each `mkdir(mode=0o700)`; nothing when `ALFRED_CONTEXT_DIR` names another place; an existing folder left exactly as it is; a failure is one warning and never stops the start; `load_settings()` stays read-only.
- **The trap named in the brief.** `Path.mkdir(mode=0o700, parents=True)` gives the mode to the last folder only. With the database elsewhere the data folder does not exist yet, and one call would have made a private `context` inside a data folder anyone can list. Two calls, and a test with the database outside the data folder, read under `umask(0)` so the mode seen is the mode asked for.
- **The fault the agent found in the design.** The brief said "catch `OSError` only". The function has to ask for the per-user folder, which asks for the home folder, which raises `RuntimeError` on an account that has none. With both paths in variables nothing asked for the home folder before, so that app started; with the brief as written it would have crashed. `(OSError, RuntimeError)` is caught, and a test pins it.
- **Decisions and trade-offs.** *After the store, not before:* a start that fails on the database leaves no new folder. *No chmod of an existing folder:* its permissions are the owner's choice; saying when they are wide is step 2a. *The reason alone in the warning:* `strerror` or the error's class, no path (a path holds the account name). *Soft edges, pinned as they are:* the variable set to the sample's own path looks like the fallback, so the folder is still made; another spelling of the per-user path in the variable makes nothing; an account with no home folder and the variable set gets the warning at each start, though nothing was going to be made (all three are step 3c).
- **Frontend: L1 step 3a.** A third inset card, `CONTEXT FILES`, between the audio card (whose text already says the context files go to Groq) and the screen-sharing card: `ui/tabs.py` +34 −1 in the end, `ui/formatting.py` +9, `ui/notch.py` +7. Sample in use: "Sample services and prices are in use." in amber, "Put your own .md file in:", the per-user folder, "ALFRED reads it the next time it is opened, unless ALFRED_CONTEXT_DIR is set." A real folder: "Your context is read from:" and the folder, plus "Set by ALFRED_CONTEXT_DIR." when it is not the per-user one. With no settings (the demo, most tests) the card is hidden and the tab is pixel for pixel what it was.
- **Three faults the agent found in the design.** (1) The lead's "reads it at the next start" is false when the variable names the sample, and `Settings` cannot tell that from the fallback: hence "unless ALFRED_CONTEXT_DIR is set". (2) The brief said a long path would widen the panel. Measured: it cannot, the width is fixed and the page's minimum width is 1; the real failure is a line cut off. Qt already breaks a path after `/`, and not after `\` or inside a long name. `wrappable()` adds a zero-width space after each separator and each 24 characters of a name. (3) The colour rule of the screen-share status is tied to that label's name; the footer's `role="status"` with `signal` already has amber and neutral, so no theme change.
- **Measured.** The window is 600×575 before and with no settings; 665 with the per-user folder, 679 with another folder, 693 with the sample; 693 and 707 with 120-character paths. The page is 558 wide throughout. No pinned height of an earlier test was touched; on a short screen the tab scrolls, as the capped panel already does.
- **Caught before it was recorded: step 3a-i.** The agent's own "found, not built" list ended with: with no home folder and both paths in variables, the window raises. That is the same property the backend had just pinned for `main()`, broken one layer up, and the backend's test could not see it because it patches the window out. Reproduced by the lead in a scratch script (`NotchWindow(settings=...)` raised `RuntimeError`), sent back to the same agent as one small task: the window catches that one error and gives the tab no per-user folder; the card then names the folder the variable set, or on the sample says "Set ALFRED_CONTEXT_DIR to the folder with your own .md file. ALFRED reads it the next time it is opened." The agent found one more fault on the way: the comparison was on text, so a folder called `None` would have lost its "Set by" line; it is now `is None`, with a test.

**Checked by the lead.** Both diffs and both test files read; the renders of the sample and of a 120-character Windows path looked at (every line whole, the card between the two others). Fail-first as reported: 8 of 12 (backend), 13 of 14 and then 3 of 4 (frontend). Mutants run again by the lead with scripts of its own. Backend, eight: no call in `main()`, 8 fail; one `mkdir` with parents, 1; the mode dropped, 2; always created, 1; `OSError` not caught, 3; `RuntimeError` not caught, 1; an existing folder chmod-ed, 1; `load_settings()` creating the folder, 9. Frontend, ten: no call in the window, 8; always the real wording, 5; always the sample's, 6; the variable never named, 1; always named, 1; no break points, 5; the card not hidden, 1; the sample pointing at the folder in use, 5; never amber, 2; the path line not wrapped, 7; and after 3a-i a guard that catches the wrong error, 3. The no-home script now prints "window built". Full suite before and after: **1132 passed** (1103 + 12 + 17), 14.1 seconds, 36 test files. Nothing was looked up online by anyone; nothing was committed.

### Found and not built

- **Step 2a:** an existing per-user folder that others can read is not mentioned anywhere.
- **Step 3b:** a folder that cannot be read, or one the variable names that holds no `.md` file, still reads as fine on the tab.
- **Step 3c:** `Settings` does not record that the variable chose the folder; four small untruths hang on that (the tab's "unless", the folder made for a variable that names the sample, the other spelling, the warning with no home folder).
- **Step 4**, unchanged: the documents that still name `context/`.

### Status at the end of the session

- **Not committed:** rows 69 and 70 and everything in them (`core/config.py`, `main.py`, `ui/formatting.py`, `ui/notch.py`, `ui/tabs.py`, two new test files, the three living files). Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 226 done and 193 open, of 419 (two new test-file lines in §3).
- **Not verified:** Windows (no permission bits there, and its fonts); a real per-user folder; the card on a real display; lint (ruff is not installed in this checkout).
- **Nothing left running:** both agents are idle and wait for the owner's "continue".

## 2026-11-28 — New checkout set up (`alfred-base`); the `alfred-lab` rounds are in `main`, six older rows still are not (no code changed)

A setup session in a fresh checkout, `alfred-base` (origin `ashu-s1ngh/alfred`), `main` at `0941428`, clean working tree. No code file was edited; the owner restated the four working rules unchanged and asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `0941428` contains.** Timeline rows 63 to 68, the whole working tree of `alfred-lab` (`git show --stat 0941428`: 17 files, 1,834 lines added, 40 removed): `core/audio.py`, `core/config.py`, `core/session.py`, `ui/notch.py`, `.env.example`, `.gitignore`, `context/context.md`, `tests/fakes.py`, `tests/test_providers.py`, five new test files (`test_quiet_microphone.py`, `test_tab_opens_at_focus.py`, `test_dropped_audio.py`, `test_context_location.py`, `test_toast_keeps_focus_in_view.py`) and the three living files. `git fetch` shows `origin/main` at the same commit and no other branch.
- **A convention changed: earlier rows are no longer rewritten.** Every setup so far corrected the "not committed" in the timeline rows it found committed. The owner has since set a standing rule, in another project and for all work: history is never changed, records are append-only. So rows 64 to 68 keep "not committed", which was true when they were written, and the commit is recorded where a new line can carry it: row 69, this entry, a new row and a new bullet in Appendix A, a new paragraph in the checklist. **Trade-off:** the timeline's commit column is no longer the place to learn what is committed; Appendix A is, and its bullets already said so. The lines changed by earlier setups are left as they are.
- **Found: `main` still lacks rows 57 to 62 (the main finding, unchanged since row 63).** The lead's notes say `alfred-next` holds them uncommitted: §7 steps 6 and 8 with two reports, the ten decisions of 2026-11-28, the default model (§2.4 step 1), the accessible names (§1.8 step 1). Checked here against the code: `DEFAULT_LLM_MODEL` (`core/config.py` line 23) is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py`, neither `QT_WINDOW_REVIEW_2026-11-28.md` nor `PROJECT_METADATA_REVIEW_2026-11-28.md` exists. **Not verified:** the `alfred-next` folder was not opened (everything stays inside this repo root). This row is 69 and the next lesson 227; 57 to 62 and 198 to 209 stay free.
- **Read against the code.** 34 test files. `default_context_dir()` (`core/config.py` line 67) "does not create it" and the only `mkdir(mode=0o700)` in `core/` is the database folder's (`core/store.py` line 125): L1 step 2 is open as §4 says. `Settings.context_is_sample` (line 108) is read by no file of `ui/`, and `PrivacyTab` (`ui/tabs.py` line 470) shows no folder: L1 step 3 is open. 3,557 lines in `core/`, `ui/` and `main.py`.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml` (the same, the optional extras, the pytest and ruff settings). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`, under a 300-second hard limit: **1103 passed, 0 failed, 0 skipped**, offline, 14.8 seconds (a first run in a new `.venv`). It matches row 68.
- **No rule exception.** Install and suite ran in the foreground; nothing was written or read outside the repo. `git fetch` wrote only inside `.git`. No agent was started and nothing was looked up online.
- **Checklist totals recounted.** 193 open and 223 `[x]` lines, which with the one indented line is 224: **224 done, 193 open, of 417**, the figures row 68 gave for `alfred-lab`, now the committed ones.

### Candidates for the next item

The first two are the steps the fifth round named as next. The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Read today | Offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | L1 step 2: create the per-user `context` folder with mode 0700 at start-up | §4, under the L1 line; `core/config.py`, `main.py` or `core/session.py` | Nothing creates it; the owner has no place to put the real file. Tests first, in the temp home `tests/conftest.py` already sets | Yes; a real per-user folder stays a manual check |
| 2 | L1 step 3: the Privacy tab says which context folder is in use, when it is the sample, and when the per-user folder cannot be read | §4, under the L1 line; `ui/tabs.py` `PrivacyTab` | `context_is_sample` exists and no screen reads it; an unreadable folder falls back to the sample's prices without a word | Yes |
| 3 | Bring rows 57 to 62 into `main`, then pull here | The `alfred-next` working tree | Not in `origin/main` at `0941428`. The three living files were edited in both places and will conflict when they meet | The owner's action (a commit and a push) |

**Not candidates here:** what `alfred-next` already did (§7 steps 6 and 8, the default model, the accessible names) and lint step 2; anything parked (a real key, display, Windows, a real device, the owner's name and year; screen awareness; system audio); model tasks that would need a lookup online.

### Status at the end of the session

- **Committed:** everything through timeline row 68, as `0941428`, except rows 57 to 62, which are not in `main`.
- **Not committed:** this entry, timeline row 69, the Appendix A row and bullet, one paragraph in `TODO_CHECKLIST.md`, lesson 227 in `PROJECT_WALKTHROUGH_AND_LESSONS.md`.
- **Checklist totals:** 224 done and 193 open, of 417 (unchanged by this session).
- **Not verified:** the contents of `alfred-next`; and, unchanged, nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** every command ran in the foreground and has exited.

## 2026-11-28 — Fifth round: the real prices leave the repository, and a toast stops hiding the button that caused it (checklist §4 L1 step 1; §4.1 step 6a-iii)

The owner said "continue". The two tasks named as next went to the same two agents by message.

- **Backend: L1 step 1, the security review's main finding.** The default context folder was `context/` in the checkout, its sample file told the reader to replace the numbers with real ones, and git tracked it: the first real user would have committed the negotiation floor. The lead's design, built as briefed (the agent looked for a fault in it and reported none): with `ALFRED_CONTEXT_DIR` unset, `_context_dir_in_use()` in `core/config.py` (+25 −5) returns the `context` folder of the per-user data folder as soon as it holds a `*.md` file, and the repository's sample until then.
- **The decisions in it.** *One folder or the other, never both:* a prompt with sample prices beside real ones gives the model two floors, which is a pricing bug, so the first real file switches wholly. *The sample stays as a fallback:* a fresh checkout still demonstrates the app. *Chosen once, in the settings:* `build_system_prompt` stays a function of one folder and `build_session` is unchanged; `Settings.context_is_sample` is kept for a later screen. *Nothing is created:* this step only reads; the folder with mode 0700 is step 2. *The words:* the sample file and `.env.example` no longer invite real numbers and name the per-user paths, each tested against the code. *Belt and braces:* `.gitignore` ignores `context/*` except the sample, asked of git itself in a test. **Trade-off:** a per-user folder that cannot be listed falls back to the sample's prices without a word (step 3).
- **The trap named in the brief: the suite and the real home.** After this change every `load_settings()` looks at a folder under the home folder. `tests/conftest.py` already points `HOME`, `USERPROFILE` and `APPDATA` into pytest's temp folder; the agent proved it instead of assuming it (a scratch plugin recorded all 186 `default_data_dir()` calls of the suite, none outside; a seeded unprotected call made it fail) and one permanent test pins it.
- **Frontend: step 6a-iii.** Reproduced first, with numbers: a one-line toast is 42 pixels, a two-line one 57, and on a capped panel they come out of the tab's viewport (147 to 105 or 90). Save Deal, Copy Quote, Commit, Negotiate & Estimate and Back to meeting each went out of view under the toast they had caused. The lead's rule: the control with the focus stays in view while a toast shows, keyboard or mouse, active window or not; it is about what is on screen, unlike 6a-i.
- **The mechanism.** `show_toast()` (`ui/notch.py`, net +11) asks before showing whether the focused control is wholly in view, shows the toast, and if it was in view scrolls to it through `_scroll_to_focus()`: 6a-vi's borrowed final size, moved into a helper the keyboard toggle now shares, so a panel that stops fitting because of the toast is in place before it has grown. **The condition matters:** a control the user had scrolled away from is not pulled back; a toast must not undo a scroll the user made. **Trade-off:** nothing is done when the toast goes. A tab at its end comes back exactly (the shorter range had clamped it); a tab moved from half way down stays 73 pixels lower (step 6a-viii). Five toasts move it once.

**Checked by the lead.** Both diffs read. Fail-first as reported: 19 of 22 (backend), 16 of 20 (frontend). Mutants run again by the lead: always the per-user folder, 4 fail; always the sample, 3; `load_settings()` keeping the old default, 3; no ignore rule, 3; no scroll with the toast, 16; a control scrolled away from pulled back, 1; scrolled at the present size, 7. Full suite before and after: **1103 passed** (942 + 17 + 38 + 64 + 22 + 20), 13.3 seconds, 34 test files. Nothing was looked up online by anyone. Found while recording: the walkthrough still named `context/` as the default in four places; corrected. `TESTING_MANUAL.md` and the packaging notes still do (L1 step 4).

### Status at the end of the session

- **Not committed:** rows 63 to 68. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 224 done and 193 open, of 417 (two new test-file lines in §3).
- **Not verified:** a real per-user folder on any platform; the toast on a real display.
- **Nothing left running:** both agents are idle.

## 2026-11-28 — Fourth round: lost audio is counted, and the panel opens where it will stay (checklist §4.3 F12 step 4 with §2.2; §4.1 step 6a-vi)

The owner said "okay continue, keep the docs updated". The two tasks named as next went to the same two agents by message.

- **Backend: F12 step 4 (audio review A2).** Audio is lost in two places and neither was counted: the backend discards input before the callback and says so in `status.input_overflow`, and `_enqueue()` throws away the oldest chunk when eight are waiting. Both are now counted in `SoundDeviceAudioSource` (`core/audio.py`), `take_dropped()` hands the reader what was lost since it last asked, and `Session.step()` (`core/session.py`, +11) writes one warning with the two numbers.
- **The decisions in it.** *No lock between the threads:* the audio thread only adds to two counters; the reader keeps a "seen" pair of its own and returns the difference, so an increment that lands during a read is in the next one, never lost and never counted twice. *Nothing may raise in the callback:* the flag is read inside `contextlib.suppress(Exception)`, because all that is known of the real object is the review's description. *Counts start again in `start()`:* what was not asked for belongs to audio `stop()` discards anyway. *Where the session asks:* after a chunk or a failed read, not on an idle look, so at most one line for each, and what was lost during a slow call is logged when the call returns. *Optional:* the session uses `getattr`, so the protocol and the fakes are unchanged. **Trade-off:** it is a log line only; the owner sees nothing on screen yet (§2.2 steps 2 and 3), and losses during a run of silent chunks wait for the next real chunk.
- **The log rule kept.** The line carries two numbers and no audio, words, name or key; a test reads it with `caplog` and checks that.
- **Frontend: step 6a-vi.** Measured before building: in the opening the tab's viewport grows from 10 to 58, 127 and 147 pixels and the scroll range shrinks from 355 to 218, never the other way. So the value that is right at the end can be set at the start and holds. The header, tab bar and footer are squeezed to 10 pixels each at the pill's size, so the final viewport cannot be worked out from their heights there.
- **The mechanism: borrow the final size instead of computing it.** `toggle_from_keyboard()` resizes the expanded view for the moment to the size the animation ends at (the end value less the shadow), calls `scroll_to_focus()`, and squeezes it back. Qt chooses the place exactly as it did at the end of the opening (the same value for all 24 controls), there is no arithmetic of ours to drift from Qt's, and nothing is painted in between. The connection to the end of the opening is gone, so the leftover after Esc cannot happen. **Trade-off:** a screen that gets shorter during the opening keeps the value (step 6a-vii).
- **Debugging note.** Each agent again saw the other's tests fail in some runs and reran instead of fixing; the lead took the count with both idle.

**Checked by the lead.** Both diffs read. Fail-first as reported: 14 of 16 (backend; 6 on real assertions against a stub), 10 of 64 (frontend). Mutants run again by the lead: overflow never counted, 5 fail; the reader always given the totals, 3; the session never logging, 4; the flag read without protection, 5; no scroll at the start, 6; scrolled at the squeezed size, 6; an inactive window scrolled, 1; the end-of-opening scroll put back, 8. Full suite before and after: **1061 passed** (942 + 17 + 38 + 64), 13.0 seconds, 32 test files. Nothing was looked up online by anyone. One rule exception, the lead's: a check of the walkthrough printed more than expected and the tool saved that output under the home folder; it was not opened.

### Status at the end of the session

- **Not committed:** rows 63 to 67. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 222 done and 193 open, of 415 (one new test-file line in §3).
- **Not verified:** what the real flags object is and how often a real device overflows; how the opening looks on a real display.
- **Nothing left running:** both agents are idle.

## 2026-11-28 — Third round: a stream that ends by itself, and the panel opened again (checklist §4.3 F12 step 3; §4.1 step 6a-ii)

The owner said "continue, keep the docs updated also fulfil any promises made". The two promised tasks went to the same two agents by message. The third promise (the `alfred-next` commit) is still the owner's.

- **Backend: F12 step 3.** The one ending the audio library announces is its finished-callback, "called when the stream becomes inactive" (the quote in the audio review; nothing was looked up). Until now such a stream was caught by step 1 three seconds later, with advice that is wrong for it: nothing a user plugs in brings a finished stream back. Now `start()` gives the stream a `finished_callback` that appends to a list made for that stream; `read_chunk()`, after handing over waiting audio, raises once and at once: "The microphone has stopped. Stop listening, then start listening again." (`core/audio.py`, +64 −8 against `HEAD` for the three steps.)
- **The decisions in it.** *A list for each stream, not one flag:* `stop()` makes a stream finish too, perhaps late and on another thread, and that call must not mark the next stream; it fills a list nobody reads. *Our own stop is not an error:* `stop()` clears `_stream` first and the check runs only on an open stream. *One report:* the flag of steps 1 and 2 is shared, so finished-then-quiet and quiet-then-finished are one `error`; if silence was reported first, that message stays. *No automatic reopening:* it needs a retry limit, a thread and a fresh device list, and no real device has yet shown what makes a stream finish (step 3a).
- **A guess removed by the lead.** The agent wrote under "not verified" that the callback being called with no argument was from memory. If the library passes one, a callback that takes none raises on the audio thread, the mark is never left, and the report falls back to step 1's. The lead made the callback take any arguments (one character) with a test of both calls, seen failing first. Cheaper than finding out on a user's machine, and nothing was looked up for it.
- **The fake.** `_FakeStream` (`tests/fakes.py`, +17 −4) now says it has finished, once, when it becomes inactive by `stop()`, `abort()`, `close()` or its own `finish()`, as the quote describes; otherwise "our own stop is not an error" would have been tested against a fake that never fires.
- **Frontend: step 6a-ii.** Reproduced first: collapsed, the pill holds the focus and Space presses no hidden control; reopened, the focus is back on the control it had (Save Deal, below the view) and the panel was at its top. The rule is 6a's: opened from the keyboard, scrolled to the focus; opened with the mouse, from code, or in a window that is not active, at the top. `NotchWindow.toggle_from_keyboard()` (`ui/notch.py`, +18 −2) is what the shortcut and the hotkey signal now call.
- **Debugging: the scroll had to wait.** Right after the toggle the tab's viewport is 10 pixels high, so `ensureWidgetVisible()` would scroll to the wrong place. The scroll is connected once to the end of the opening animation, where the height is final, not to a timer. **Trade-off:** the tab shows its top for 350 ms and then moves; and an opening cut short by Esc leaves the connection for the next opening (step 6a-vi).
- **The agent's choice, kept.** The system-wide hotkey scrolls too when the window is active: on Windows the hotkey replaces the in-window shortcut, so otherwise the fix would never apply there. With the window not active it opens at the top, which keeps the owner's decision that the notch does not take the keyboard when it opens.

**Checked by the lead.** Both diffs read. Fail-first as reported: 6 of 36 (backend), 2 of 52 (frontend). Mutants run again by the lead: no finished check, 7 fail; one mark for every stream, 4; checked on a stopped source, 2; no hook on the end of the opening, 2; an inactive window scrolled too, 1; every opening scrolled, 12. Full suite before and after: **1032 passed** (942 + 38 + 52), 13.6 seconds. Nothing was looked up online by anyone.

### Status at the end of the session

- **Not committed:** rows 63 to 66. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 221 done and 193 open, of 414 (unchanged: steps are not counted).
- **Not verified:** what makes a real stream finish, and whether an unplugged device fires the callback; real window activation and the real hotkey thread on Windows and macOS.
- **Nothing left running:** both agents are idle.

## 2026-11-28 — Second round: silence that is not speech, and a click that is not a key (checklist §4.3 F12 step 2; §4.1 step 6a-i)

The owner said "continue, fulfil any promises made too". The two promised tasks went to the same two agents by message (no new agent was started): F12 step 2 to `backend`, step 6a-i to `frontend`. The third promise, committing the `alfred-next` work, is the owner's and stays open.

- **Backend: F12 step 2.** A denied microphone permission is expected to give a stream that keeps calling back with every sample at zero, which step 1 cannot see. `read_chunk()` (`core/audio.py`, +46 −8 against `HEAD` for both steps) now compares each chunk with a kept zero chunk (2.6 microseconds for 160,000 bytes; `count` took 34, `any` 259), drops a silent one, and passes every silent chunk waiting in one read, at most a full queue. A silent chunk never reaches the transcriber: no request for nothing, no words invented from silence.
- **The lead's mistake, and its correction.** The brief asked for an error on every spell of silence, on the argument that exact zeros are unmistakable. The agent built it and wrote under "not verified": a noise-gated or virtual microphone may give exact zeros in an ordinary pause. That turned the argument over. ALFRED's microphone hears only its owner, who mostly listens; on such a microphone "Error" would be on the pill for most of every call. Corrected in the same turn, by the same agent: silence is **reported only while nothing real has been heard since the stream was opened** (the signature of a denied permission), and dropped without a word afterwards. **Trade-off:** a microphone muted by its own switch in mid-call is no longer announced, and on a gated microphone the report shows at the start, and after each un-mute (which opens a new stream), until the owner speaks. Both are step 2a, waiting for a real device.
- **One fault, one report.** Step 1 remembered a spell by the time of its last callback. With two checks that would report one dead microphone twice (silence, then nothing). Both now share one flag, cleared only when a chunk is handed over: every `error` is followed by a `recovered` before the next. The case the time was for (a second spell beginning during a slow call) still holds, since a hand-over clears the flag; its test passes unchanged.
- **An existing test fed zeros.** `test_sounddevice_source_captures_from_a_fake_device` expected a chunk of zeros back. It now feeds samples that are not zero; its meaning (bytes in, the same bytes out) is unchanged. The helper of step 1's tests fed zeros too and was changed the same way.
- **Frontend: step 6a-i.** The rule chosen by the lead: activated with the mouse, a tab opens at its top; activated with the keyboard, it is scrolled to the focus. **Debugging:** a button does not say what pressed it. The window's keyboard-focus attribute records how the focus arrived, so it is wrong in both mixed cases (Tab then click, click then Space); `mouseButtons()`, `isDown()` and `underMouse()` are the same for mouse and key when `clicked` fires; a flag set at the press goes stale for `show_tab()` from code. What works with no state: `NotchWindow.eventFilter` on the four buttons hands the mouse release to the button itself and, if the tab changed, calls `scroll_to_top()` (`ui/notch.py`, +15 −1). **Trade-off:** an event filter that delivers an event itself is unusual, and a filter added to those buttons later would not see that release (step 6a-v); it was taken over a flag because it cannot be wrong about which event opened the tab.

**Checked by the lead.** Both diffs read. Fail-first as reported: 9 of 24, then 5 of 26 after the correction (backend); 8 of 30 (frontend). Mutants run again by the lead: always report silence, 5 fail; never report it, 7; a silent chunk returned, 11; filter not installed, 8; no return to the top, 8; a key release treated as a mouse release, 8. Full suite before and after the mutants: **999 passed** (942 + 26 + 31), 12.7 seconds. `git status`: `core/audio.py`, `ui/notch.py`, `tests/fakes.py`, `tests/test_providers.py`, two new test files, the three living files. Nothing was looked up online by anyone.

### Status at the end of the session

- **Not committed:** rows 63 to 65. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 221 done and 193 open, of 414 (unchanged: steps are not counted).
- **Not verified:** what a denied permission, a gated microphone and a hardware mute really deliver; real mouse events on Windows and macOS.
- **Nothing left running:** both agents are idle.

## 2026-11-28 — Two agents, one task each: a quiet microphone is noticed, and a tab opens where the focus is (checklist §4.3 F12 step 1; §4.1 step 6a)

The owner asked for two agents, one for the backend and one for the frontend, one task each, never more than two, and added a rule: no benchmarks and no details of AI models are looked up online. The lead started `backend` and `frontend` once (they are the only two of this chat and get later tasks by message), gave each the rules, disjoint files and one step, and checked both results. Neither task needed anything online.

- **Why these two.** Both are open in this checkout, both avoid what the `alfred-next` work touched (`ui/tabs.py`, `core/config.py`), and neither needs a model or a key. 6a had the owner's choice already (scroll to the focused control). The Groq request parameters were set aside: they are about a model.
- **Backend: F12 step 1.** `SoundDeviceAudioSource` (`core/audio.py`, +29 −5) takes a `clock` and notes the time of every callback; `read_chunk()` hands over audio already captured and then, with the stream open and nothing heard for more than `QUIET_LIMIT_SECONDS = 3.0`, raises `AudioUnavailable` with a sentence a user can act on. `_FakeStream.quiet` (`tests/fakes.py`, +3 −1) is the unplugged device.
- **The decision in it: once per spell, not on every read.** Every read would make the worker wait a second each time and send one `error` a second for as long as the microphone is dead. Once gives one `error` and one back-off; `recovered` needs a processed chunk, and after the report only new callbacks can make one, so the pill keeps "Error" until audio really returns. **The trade-off:** the spell is remembered as the time of its last callback, not as a flag, because a flag misses a second spell that begins while the worker is inside a slow call. **The limit:** 3 seconds is far past a late buffer and under one 5-second chunk; a slow Bluetooth start could give one false report, which the next chunk clears. Not a setting yet.
- **Frontend: step 6a.** Reproduced before anything was built, and wider than the line said: Space on any of the four buttons that open a tab leaves the focus on the opened tab's first control or on the one focused there last (the stacked layout moves it), out of view in 5 of 8 cases on a 330px screen; a click that focuses the button does the same; Enter opens no tab. Fixed in `ExpandedView.switch_tab()` (`ui/notch.py`, +8 −1): after `scroll_to_top()` and `refresh_size()`, a capped panel calls `ensureWidgetVisible()` on the window's focused control. That call does nothing for a control in view, one outside the tab, or none, so "a tab opens at its top" holds everywhere else. "Capped" is read from the scroll-bar policy `set_scrollable()` sets.
- **Left open by 6a (four steps under it):** a mouse click now scrolls too where a click focuses a button (the lead's pick: a click should open at the top); the panel reopened by the shortcut; a toast pushing the focused button out; no focus mark on the control after the switch.
- **Debugging note.** Each agent's full run once showed the other's tests failing (the lead's mutants of `core/audio.py` were also seen by `frontend`). The briefs said rerun and report, not fix; both did, and the lead took the final count.

**Checked by the lead.** Both diffs read. Fail-first as reported: 11 of 13 (backend, once the parameter existed) and 8 of 21 (frontend). Mutants run again by the lead: no time noted in the callback, 4 fail; never raise, 10; raise on every read, 3; no scroll call, 8; no capped condition, 2. Full suite after all were put back: **976 passed** (942 + 13 + 21), 12.3 seconds, 31 test files. `git status`: `core/audio.py`, `tests/fakes.py`, `ui/notch.py`, two new test files, the three living files. One slip: `frontend` added a pitfall line to the lead's notes page, which it was not asked to do; the line is true and stays.

### Status at the end of the session

- **Committed:** everything through timeline row 56, as `1a30cce`. **Not committed:** rows 63 and 64. Rows 57 to 62 are still only in `alfred-next`.
- **Checklist totals in this checkout:** 221 done and 193 open, of 414 (two new test-file lines in §3; steps are not counted).
- **Not verified:** a real microphone unplugged, Bluetooth, sleep and wake; a real small display and keyboard on Windows and macOS.
- **Nothing left running:** both agents are idle; scratch scripts are in `.pytest_cache/` (ignored).

## 2026-11-28 — New checkout set up (`alfred-lab`); six rows of work are not in `main` (no code changed)

A setup session in a fresh checkout, `alfred-lab` (origin `ashu-s1ngh/alfred`), `main` at `1a30cce`, clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `1a30cce` contains.** Timeline rows 52 to 56, the working tree of `alfred-work` (`git show --stat 1a30cce`: 10 files, 937 lines added, 32 removed): `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py` (the keyboard in a scrolled tab and the wheel over a dropdown), `tests/test_panel_keyboard.py`, `tests/test_wheel_over_dropdown.py`, the audio and the security reports, the three living files. Rows 54 and 55 said "not committed" and are corrected, Appendix A has the commit, and the repository map no longer calls the two reports untracked. The entries keep their wording.
- **Found: this checkout is six rows behind the work (the main finding).** The lead's notes from the `alfred-next` chat say that checkout holds, uncommitted, timeline rows 57 to 62: §7 steps 6 and 8 with two reports (`QT_WINDOW_REVIEW_2026-11-28.md`, `PROJECT_METADATA_REVIEW_2026-11-28.md`), the owner's ten decisions of 2026-11-28, the new default model (§2.4 step 1) and the accessible names (§1.8 step 1), with 959 tests, lessons to 209, problems to 105 and a checklist at 220 done, 198 open of 418. None of it is here: `git fetch` shows `origin/main` still at `1a30cce`, `DEFAULT_LLM_MODEL` in `core/config.py` line 23 is still `llama-3.3-70b-versatile`, there is no `tests/test_accessible_names.py` and neither report exists. **Not verified:** the `alfred-next` folder itself was not opened (the rule keeps reading inside this repo root); what it holds is known from notes only.
- **What follows from that.** (1) This row is numbered 63 and the next lesson 210, so the numbers 57 to 62 and 198 to 209 stay free for that work. (2) Nothing that work already did is a candidate here, or it would be done twice and collide. (3) The three living files were edited in both places, so the two will conflict when they meet; the edits here are kept small for that reason, and the checklist's note is a paragraph of its own under the status line instead of more text on line 3, which is one long line and would conflict as a whole. (4) Committing is the owner's (standing rule), so getting that work into `main` is put to the owner, not done.
- **Read against the code.** 29 test files, 942 tests collected, as the legend says. `_on_audio` in `core/audio.py` (line 105) still takes `status` and never reads it, so F12 is open as §4.3 says. `core/llm.py` sets no token limit and no reasoning parameter, as §2.4 says. §7 in this checkout has steps 6, 8, 9 and 10 open.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml` (the same, the optional extras, the pytest and ruff settings). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root by the walkthrough's recipe (`TMPDIR` in `.venv-tmp` inside the repo, deleted afterwards; `pip --isolated --no-cache-dir`): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the versions of the earlier checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **942 passed, 0 failed, 0 skipped**, offline, 12.1 seconds. It matches row 56.
- **No rule exception.** Install and suite ran in the foreground; nothing was written or read outside the repo. `git fetch` wrote only inside `.git`.
- **Checklist totals recounted.** 193 open and 218 `[x]` lines, which with the one indented line is the 219 the status line says: 219 done, 193 open, of 412. Unchanged by this session.

### Candidates for the next item

Each avoids the files and lines the `alfred-next` work touched. The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Read today | Offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Bring rows 57 to 62 into `main`, then pull here | The `alfred-next` working tree | Not in `origin/main`. Until it is, every edit here to the three living files widens the conflict | The owner's action (a commit and a push) |
| 2 | Check `TESTING_MANUAL.md` against the code, one section per turn | §5, open line at 693 | 265 lines, nine sections; it still says 869 tests where the suite has 942. Reading and running only; touches no source file | Yes |
| 3 | The quiet microphone, step 1 (F12): a failing test for "no audio has arrived" with a fake source and a fake clock | §4.3 line 672; `core/audio.py`, `core/session.py` | `_on_audio` ignores `status`; nothing times the gap between chunks. The audio review (A1) says ALFRED's own check is the fix | Yes; a real device stays a manual check |

**Not candidates here:** §7 steps 6 and 8, the default model, the accessible names (done in `alfred-next`); lint step 2 (it rewrites imports in files that work also edited); anything parked (a real key, display, Windows, the owner's name and year; screen awareness).

### Status at the end of the session

- **Committed:** everything through timeline row 56, as `1a30cce`.
- **Not committed:** this entry and the matching edits in `TODO_CHECKLIST.md` (one paragraph under the status line) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (two states in the repository map, lesson 210). Rows 57 to 62: not in this checkout at all.
- **Checklist totals:** 219 done and 193 open, of 412 (unchanged).
- **Not verified:** the contents of `alfred-next`; and, unchanged, nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** every command ran in the foreground and has exited.

## 2026-11-28 — Security and privacy of the model calls, read beside OWASP and Groq (checklist §7, step 7 of 10; backend agent; no code changed)

The second agent of the second pair (the entry below has the frontend one). Step 7 was taken before step 6 because step 6 is about the window. A reading step: one report, no code.

- **How.** `core/config.py`, `core/llm.py`, `core/stt.py`, `core/store.py`, `core/session.py`, `main.py`, `.env.example`, `.gitignore`, the sample context file and the places where model text reaches the screen were read beside OWASP's 2025 list for LLM applications (the list and each of the ten entries), OWASP's secrets and logging cheat sheets, Groq's "Your Data" page, the `groq-python` source, and the Python and SQLite documentation. Every log call and print was listed (26 and 2). File modes were measured on databases created inside the repo; two statements about `parse_advice` were checked with a fake client. Nothing was sent to Groq, no key was used or looked for, and the real per-user data folder was not looked at.
- **Nothing high.** The model can do one thing here: put bounded plain text on its owner's screen. It calls no function, its text reaches no shell, path, HTML or SQL string, and its price is refused below the floor by code and becomes the target only on a click. Seven of the ten OWASP entries come out as followed, not applicable, or a line already open. The report rates by what could happen in a single-user desktop tool, not by the name of the category.
- **The first finding that matters (L1): real numbers would go into a folder git tracks.** The default context folder is `context/` in the checkout. Its sample file says "Replace them with your agency's real services and prices". `.gitignore` protects `.env`, databases, audio and logs, and has no rule for context. So the first thing a real user does puts the negotiation floor into the next commit. §2.8 would add meeting summaries to the same folder. New line in §4: real context in the per-user data folder, the repo's file as the sample.
- **The second (L2): zero retention is not ALFRED's to switch.** Two lines planned a switch in the app. Groq's page says it does not retain inference data by default, may log inputs and outputs for up to 30 days for reliability and abuse investigation, stores in the United States, and that Zero Data Retention is enabled in the console's Data Controls. No request parameter exists. Both lines are reworded: the Privacy tab says what Groq keeps and where the setting is.
- **Followed (4).** Output handling (plain-text labels, bounded fields, `?` parameters); the key (environment or `.env` only, masked, removed from errors); file modes of new files; consent before capture.
- **Lines already open, four with added text.** Logging (§2.1): no line carries the key, a transcript, a cue or a name, and one warning carries the floor. Summaries (§2.8): text from a call must not become instructions. Retention (§4): a delete needs `secure_delete` or `VACUUM`. `_string` (§4.2): control and direction-override characters are kept.
- **Four new lines.** L1 above. The Groq SDK follows `GROQ_BASE_URL`, `GROQ_CUSTOM_HEADERS` and `GROQ_LOG` from the environment, so `base_url` should be passed explicitly (§4). `.env` is not checked for who can read it, and the window is handed the whole `Settings` (§4). A dollar figure inside the cue's text is not compared with the floor; only the `target` field is (§2.4).
- **Measured.** A new folder is 0700, and a new database with its `-wal` and `-shm` 0600, at umask 022 and 000. An existing 0755 folder with a 0644 file keeps both, and the sidecars copy 0644 (F15, confirmed). A parent folder created on the way is 0755.
- **The walkthrough's "Where the data goes"** agrees with the code in every row. Four precisions were added below its table.

### Checked by the lead before this was written

- `git status --short`: the report is the only new file from the agent; its scratch files are under `.pytest_cache/agent-backend/`, ignored.
- Code locations sampled and found as stated: `_default_context_dir()` returns the repo's `context`; the sample file's sentence; no context rule in `.gitignore`; `Store.__init__` (0700 folder, 0600 file on posix); the one sentence of defence in the prompt; `Groq(...)` built with no `base_url`; the window keeping `settings`.
- All twelve checklist lines the report maps to exist with the wording quoted.
- Quotations checked at the source: `base_url = os.environ.get("GROQ_BASE_URL")` in the SDK's `_client.py`; on Groq's page "does not retain customer data for inference requests", "retained for up to 30 days", "Up to 30 days" for the two endpoints, and "located in the United States".
- **Not checked a second time:** the OWASP quotations and the mode measurements (the probe script is in the scratch folder).
- The suite was not rerun for this step: it changed no code, and 942 passed after the step below.

### Status at the end of the session

- **Code changed:** none by this step. New file: `LLM_SECURITY_PRIVACY_REVIEW_2026-11-28.md` (untracked). **Suite:** 942 passed.
- **Checklist totals:** 219 done and 193 open, of 412 (four new open lines). §7 has steps 1 to 5 and 7 done; 6, 8, 9 and 10 are open.
- **Nothing left running:** both agents have finished.
- **Waiting for the owner:** tall panel step 5, steps 6a to 6c, step 7 of the tall panel; the model that replaces the retired default (G1). New, for the owner to do when a real key is used: switch on Zero Data Retention in the Groq console.
- **Not verified:** see the report's own list; in short, no real call, nothing on Windows, and whether the GitHub repository is public.

## 2026-11-28 — A scroll past a dropdown no longer changes the price (checklist §4.1 medium, step 6d; frontend agent)

The owner wrote "continue". The pattern of the entries below was kept: two agents, one checklist line each, no shared file, the lead checks and writes the record. The frontend agent got step 6d, which the keyboard step had reported and nobody had reproduced. The backend agent got §7 step 7 (security and privacy of `core/`), not step 6, because step 6 is about the window and belongs to the frontend agent; its result gets its own entry.

### Reproduced first

A wheel event built in code, on a 330px screen with the tab scrolled to its middle, and on a laptop screen where the panel fits.

| Dropdown | Focus | Panel | Before: the choice / the tab | After |
| :--- | :--- | :--- | :--- | :--- |
| All four | with or without | capped | Changed (second to third on wheel down, to first on wheel up) / did not scroll | Unchanged / scrolls |
| All four | with or without | fits | Changed / nothing to scroll | Unchanged / nothing moves |

For Timeline and Retainer every change also sent a new quote: six in the price test. So on a capped panel, scrolling down the Negotiation tab with the pointer in the wrong place changed the price range shown to the user.

### Settled by the lead, easy to change

The wheel never picks in a dropdown, whether it has the focus or not. The other common rule (the wheel picks only in a focused dropdown) still lets a scroll change a price after a click on Timeline. The keys still pick, and the open list still takes the wheel. Told to the owner as a choice made for them.

### The fix (14 lines)

- `ui/widgets.py`: `Dropdown(QComboBox)`, whose `wheelEvent` calls `event.ignore()`. Qt then offers the wheel to the parents, and the tab's scroll area takes it when there is something to scroll.
- `ui/tabs.py`: `NegotiationTab._build_combo` and `DealsTab._build_combo` build a `Dropdown`.

### Tests

`tests/test_wheel_over_dropdown.py`, new: 4 functions, 29 tests. 25 failed before the fix (the choice was 2 or 0, not 1). The 4 that open the list passed before and after and are pins.

- **A limit, written down.** PyQt6's `QTest` has no wheel, and Qt hands an event up to the parents only when it came from the system. The helper `turn()` sends the event to the widget and, while it is not accepted, to each parent in turn. "The tab scrolls" rests on that helper doing what Qt does with a real wheel.
- **Which platform the tests stand for.** The offscreen platform uses Qt's Fusion style, and Fusion lets a dropdown take the wheel (`SH_ComboBox_AllowWheelScrolling` is 1, checked by the lead), as Windows does. The macOS style has it off. So this was most likely a Windows defect found on a Mac, and it has not been seen on either with a real wheel.

### Checked by the lead before this was written

- `git diff`: `ui/widgets.py` (the class and one import) and `ui/tabs.py` (three lines); `ui/notch.py` unchanged by this step; one new test file.
- Full suite: **942 passed** in 11.8 seconds (913 + 29).
- The fix taken out by hand (the wheel given back to `QComboBox`) and put back: 25 of the 29 fail.
- The test file read: no skipped or expected-to-fail test, no fixed wait; the open list is closed in a `finally`.
- The agent added one line to the repository memory page on its own (how to send a wheel in a test). It is correct and was left.

### Found and not built

One manual check, written into §3: a real wheel and a trackpad over each dropdown on Windows and on a Mac; and on Windows, whether the wheel gives a dropdown the focus (wheel over Timeline, then Down).

### Status at the end of the session

- **Code changed:** `ui/widgets.py`, `ui/tabs.py`; new `tests/test_wheel_over_dropdown.py`. Not committed. **Suite:** 942 passed.
- **Checklist totals:** 219 done and 189 open, of 408 (one done line for the test file and one open manual check, both in §3).
- **Running:** the backend agent (§7 step 7); its entry is the one above.
- **Waiting for the owner:** tall panel step 5, steps 6a to 6c, step 7; the model that replaces the retired default (G1).
- **Not verified:** a real wheel on any platform.

## 2026-11-28 — The keyboard in a scrolled tab (checklist §4.1 medium, step 6 of 9; frontend agent)

The second of the two agents the owner asked for (the entry below has how they were set up). Its one line: check what Tab, the arrows, Page, Home and End do in the scroll areas that step 2 put around the tabs, and that `Esc`, `Enter` and `Ctrl+K` still work from inside them. No test had pressed a key there.

### Found first

Real key events from `QTest`, on a patched 330px screen (capped) and a laptop screen (fits), over every control of the four tabs.

| Key | Focus on | What happened | Verdict |
| :--- | :--- | :--- | :--- |
| Tab, Shift+Tab | the tab bar, the controls, the header | Reading order, but each scroll area was a stop of its own with nothing to show it; a click on a tab's text also gave it the focus; on a panel that fits as well | **Wrong, fixed** |
| Tab from the tab bar or the header | a control below the visible part | The control took the focus and stayed out of view (Shift+Tab inside the tab already scrolled to it) | **Wrong, fixed** |
| Up, Down | a button, a checkbox | The focus moves to the next or previous control, and the tab follows | Right |
| Page Up, Page Down | any control but a dropdown | The tab scrolls one page | Right |
| Arrows, Page, Home, End | a dropdown | The choice changes, the tab does not scroll | Right |
| Home, End | a field | The cursor moves, the tab does not | Right |
| `Esc`, `Return`/`Enter`, `Ctrl+K` | every control of a scrolled tab | Collapse, copy the cue, toggle; as shortcuts and through `keyPressEvent` | Right |

### The two fixes (13 lines)

- **No invisible stop.** `scrolling()` in `ui/widgets.py` sets `Qt.FocusPolicy.NoFocus` on the area. The Page keys still reach it, because a key a control does not use goes up to its parent.
- **The focus is brought into view.** `NotchWindow.focusNextPrevChild` in `ui/notch.py` lets Qt move the focus, then calls `ensureWidgetVisible` on the open tab's area when the control that took it is inside that tab. Qt does this by itself only when the focus was already in the area.
- **Trade-off, told to the owner.** With `NoFocus` the arrow keys no longer scroll a tab line by line (they did only while the area itself had the focus, which nothing showed). The Page keys and the wheel scroll. It is one line to change back.

### Tests

`tests/test_panel_keyboard.py`, new: 15 functions, 44 tests, using the helpers of `tests/test_panel_fits_screen.py`. The toggle shortcut is sent without a letter (`press_toggle`), because `QTest`'s own Ctrl+K carries the text "k", which a dropdown takes as a search. The agent wrote the tests first: 23 of the first 40 failed, with `QScrollArea` in the focus walk.

### Checked by the lead before this was written

- `git diff`: `ui/widgets.py` +3 and `ui/notch.py` +10, nothing else in `ui/`; one new test file; no change to `core/`, `tests/conftest.py`, `tests/fakes.py` or the three living files by the agent.
- Full suite: **913 passed** in 12.0 seconds (869 + 44).
- Each fix taken out by hand and put back: without `NoFocus` 27 of the 44 fail; without `ensureWidgetVisible` 6 fail. The same numbers the agent reported.
- The test file read: no skipped or expected-to-fail test, no fixed wait.
- **Not checked by the lead:** the four things below. They come from the agent's scratch scripts (`.pytest_cache/agent-frontend/`, ignored) and were not run again.

### Found and not built (steps 6a to 6d of the finding)

The brief said: a fix only if it is small and has no product choice in it.

- **6a, the owner's call.** A tab opened by a button starts at its top (step 4), and on a 330px screen the focus then sits on a control below the visible part.
- **6b, the owner's call.** Home and End do nothing in a tab outside a field; the Page keys do nothing from the header or the tab bar.
- **6c, the owner's call.** Up and Down in a text field scroll the tab by 20px.
- **6d, a defect to reproduce first.** The wheel over the Timeline dropdown changes the choice, and so the quote, instead of scrolling the tab.
- Two notes went to §1.8 "Keyboard focus order": no focus mark is visible on buttons and checkboxes in an offscreen render (needs a real display), and Tab still stops on the "Live copilot" tab button after a tab is opened by a button.

### Status at the end of the session

- **Code changed:** `ui/widgets.py`, `ui/notch.py`; new `tests/test_panel_keyboard.py`. Not committed. **Suite:** 913 passed.
- **Checklist totals:** 218 done and 188 open, of 406 (one new done line in §3 for the test file). The tall panel is at 6 of 9 steps, with 6a to 6d added.
- **Waiting for the owner:** step 5 (a mark or a jump for a new cue), 6a to 6c, step 7 (the action row), and the model that replaces the retired default (G1).
- **Nothing left running:** both agents have finished.
- **Not verified:** the keys on a real display with a real keyboard; anything on Windows.

## 2026-11-28 — Two agents, one task each; the backend one reads audio capture beside the documentation (checklist §7, step 5 of 10; no code changed)

The owner wrote: "okay continue, make two agents, one for backend logic and all, and one for frontend and design and such, both should handle only one task each from the check list nothing more, if the task gets too long split it into smaller ones and add into todo and we will do them later keep the docs updated."

### How the two were set up

- **One line each, from the queues already open.** Backend: §7 step 5, the audio capture review, the next step of the line the owner said to work through. Frontend: tall panel step 6, the keyboard in the scroll areas.
- **Why not tall panel step 5 for the frontend.** Step 5 (a new cue while the tab is scrolled down) ends in a choice between two behaviours a user would notice: jump back to the top, or show a mark. Advice can arrive with every 5-second chunk, and a test already pins that new text does not move a tab that is being read. That is the owner's to pick (lesson 166), so it was put to them with a recommendation (a mark, no jump) and step 6, which has no such choice in it, went to the agent.
- **One tree, no shared file.** Both work in this checkout. The backend agent may write one report and nothing else; the frontend agent may edit `ui/` and its test file. Neither edits the three living files: the lead writes them after checking each result, so two writers never meet in one file and nothing is recorded unchecked (lesson 183). Each has its own scratch and temp folder under `.pytest_cache/`, and pytest runs through `.pytest_cache/run_limited.py` (rewritten here; a hard time limit, lesson 169).
- **A size limit in the brief.** A fix is built only if it is small and has no product choice in it; anything else comes back as a proposed checklist step.

### The audio review (backend agent)

- **How.** `core/audio.py`, its caller `core/session.py`, the audio tests and the fake `sounddevice` module were read beside eight pages of the sounddevice documentation and its 0.5.6 source, PortAudio's v19 reference and its hot-plug notes, and Apple's page on capture authorization. No stream was opened and the real package was neither installed nor imported.
- **The finding that matters (A1).** F12 says the code ignores `status`, sets no finished-callback and never looks at `stream.active`, and reads as if doing those three would notice a dead microphone. The documentation says what each reports: a callback that raised, and input overflows. For an unplugged device or a denied macOS permission neither library promises anything; PortAudio lists error reporting on disconnection as work not done. So the three together catch one case of three. The check that works in all three is ALFRED's own: the source notes when the callback last ran, and `read_chunk()` raises when no audio has arrived for longer than a chunk plus a margin. `Session.step()` already shows an exception from `read_chunk()` as the error state. F12 is reworded; nothing is built.
- **What is followed (4).** `stop()` then `close()` is the documented order, and `abort()` has no advantage for an input-only stream. The stream settings (channels and dtype set, block size and latency left at the recommended defaults). Start and import failures end as `AudioUnavailable` with the stream closed. The callback allocates and takes a lock, which PortAudio forbids and a Python callback cannot avoid; it does no file, network, log or PortAudio call, and its body was timed in a scratch script at 0.1 to 0.2 microseconds for the median call and 15 at worst, against a callback period of 10 to 64 milliseconds.
- **Lines already open, now with the facts (7).** Three had their text changed: dropped audio (§2.2) now also covers PortAudio's input overflow, which is the one status flag an input-only stream can get; devices (§2.2) now says the device list is frozen at import, which is at launch, so a headset connected later is not what Start Listening opens; and "a device that fails to close" (§4.2) is corrected, because `stop()` and `close()` default to `ignore_errors=True`, so with the real library not even the `error` event the line describes is sent.
- **Two new lines.** A device that will not give 16 kHz cannot be opened, and no host settings can be passed, which WASAPI loopback will need (§2.2). Mute calls `audio.stop()` on the GUI thread, and nothing limits a stop that never returns (§2.5).
- **Two notes for the triage.** `PortAudioError`'s code could tell why a device failed to open; the capture timestamp could feed the latency work (R5).

### Checked by the lead before this was written

- `git status --short`: the report is the only new file; no tracked file changed by the agent. Its scratch folder holds a timing script and a reference copy of the library's source, never imported, both ignored.
- Every code location sampled is where the report says: `set_muted` calls `_stop_audio()` directly (`core/session.py`), `_stop_audio` sends `error` on an exception, `feed()` in `tests/fakes.py` passes `None` as the status, `_importable("sounddevice")` runs in `build_session`.
- Every checklist line the report maps to exists with the wording quoted (§1.6, §2.2 two lines, §2.5, §4, §4.2 two lines, §4.3 F12).
- Two quotations checked at the source: `stop(self, ignore_errors=True)` and `close(self, ignore_errors=True)` in the library's source, and "frozen when Pa_Initialize() is called" on PortAudio's wiki page.
- **Trade-off recorded.** The other quotations were not fetched a second time. The report lists what it could not fetch (two sounddevice pages, the end of one PortAudio page) and says of each claim about a real device that it rests on documentation alone.

### Status at the end of the session

- **Code changed:** none by this step. New file: `AUDIO_CAPTURE_REVIEW_2026-11-28.md` (untracked). **Suite:** 869 passed at the setup; not rerun for a step that changed no code.
- **Checklist totals:** 217 done and 188 open, of 405 (two new open lines). §7 at step 5 of 10.
- **Running:** the frontend agent (tall panel step 6); its result gets its own entry after it is checked (the entry above).
- **Waiting for the owner:** tall panel step 5 (a mark or a jump), the model that replaces the retired default (G1), step 7 (the action row).
- **Not verified:** anything on a real device; see the report's own list.

## 2026-11-28 — New checkout set up (`alfred-work`), candidates for the next item (no code changed)

A setup session in a fresh checkout, `alfred-work` (origin `ashu-s1ngh/alfred`), with `main` at `cf2bab8` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `cf2bab8` contains.** Timeline rows 44 to 51, everything the `alfred-main` checkout left in its working tree (`git show --stat cf2bab8`: 9 files, 832 lines added, 21 removed): `pyproject.toml` (the ruff settings of row 50), `tests/test_store_failure_visible.py` (the two quit tests of row 45), four reports that are now tracked (`SEMGREP_SCAN_2026-11-28.md`, `LINT_TYPE_BASELINE_2026-11-28.md`, `GROQ_CALLS_REVIEW_2026-11-28.md`, `TESTING_MANUAL.md`) and the three living files. No file of `core/`, `ui/` or `main.py` changed in it. Rows 45 and 50 of the timeline said "not committed" and were corrected, Appendix A has the new commit, and the walkthrough's repository map no longer calls the reports untracked. The entries keep their wording, which was true when written.
- **Read against the code.** The `[tool.ruff]` section is in `pyproject.toml` as row 50 says. `DEFAULT_LLM_MODEL` in `core/config.py` (line 23) is still `llama-3.3-70b-versatile`, so finding G1 of the Groq review is open, as §2.4 says. `_on_audio` in `core/audio.py` still takes `status` and never reads it, so F12 is open, as §4.3 says. 27 test files, 869 tests collected, as the legend says.
- **Found: the testing manual has no record.** `TESTING_MANUAL.md` (265 lines, nine sections) is in the commit. Row 51 says only that an agent was started on it and that "its result is checked before it is reported, and gets its own entry". There is no such entry, the repository map did not list the file, and the checklist had no line for it. Nothing in the three files says anyone but its author read it against the code. It is now in the map, marked as not yet checked, and §5 has a counted open line for the check (problem 95, lesson 183). The check itself was not done here: a setup session changes nothing, and reading 265 lines of claims against the code is a step of its own.
- **What did not travel with the commit.** `.pytest_cache/` is ignored, so this checkout has no `tools/semgrep-venv`, no `tools/lint-venv` and none of the scratch helpers (`mutate.py`, `render.py`, `run_limited.py`). The two reports hold the commands that reinstall the tools; the helpers are described in lesson 169 and in the walkthrough and are rewritten when first needed. The hourly routine of row 48 belongs to the chat of the `alfred-main` checkout and runs there; nothing is scheduled in this one (lesson 184).
- **Dependency files.** `requirements.txt` (PyQt6 only) and `requirements-dev.txt` (adds pytest and pytest-qt) are unchanged. `pyproject.toml` lists the same packages, the optional `ai`, `audio`, `hotkeys` and `live` extras, the pytest settings and, new since the last setup, the ruff settings; ruff itself is not a dependency (lint step 7). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --isolated --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the same versions as the earlier checkouts. `git status` was clean before the document edits: `.venv/` and `.pytest_cache/` are ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **869 passed, 0 failed, 0 skipped**, offline, in 14.1 seconds (the first run in a new environment; lesson 167). This matches the last recorded count.
- **No rule exception.** The install and the suite ran in the foreground, so no output file was written outside the repo and none was read.
- **Checklist totals recounted.** `grep -c '^- \[ \]'` gave 185 open and `grep -c '^- \[x\]'` gave 216, which with the one indented line is the 217 the status line said. With the new line for the testing manual: 217 done and 186 open, of 403.
- **Working rules restated by the owner.** The same four as in the earlier checkouts, unchanged: offline mocked tests and everything inside the repo root, the three living files, one small step per turn, next steps in their own section at the end of a reply.

### Candidates for the next item

No high finding is open. Three lines are part done, and a started piece of work is finished before a new one is ranked (lesson 148). Each file named was opened in this session before the line was written (lesson 112). The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Read today | Can it be done offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | The testing manual, checked and recorded | §5 (new line); `TESTING_MANUAL.md` | Committed, 265 lines; says it was written against the tree on top of `f9993e1` and that the suite, `main.py` and `ui/notch.py` were run. No entry records a check by anyone else. To do: `git status` clean of anything it left, its commands run, a sample of its claims per section read against the code, the faults corrected or listed, then its own journal row | Yes; it is reading and running the suite |
| 2 | Best practices, step 5 of 10: audio capture beside the sounddevice and PortAudio documentation | §7; `core/audio.py` (`SoundDeviceAudioSource`) | `_on_audio` appends to a `bytearray`, slices chunks and puts them on a bounded queue from the backend's thread; it never reads `status`; `stop()` calls `stream.stop()` then `close()` in a `finally`; `start()` closes a stream that failed to start. No finished-callback, nothing reads `stream.active`. A reading step: no code changes, findings mapped to F12 and §2.2 | Yes; the documentation by web fetch, nothing recorded |
| 3 | Lint, step 2 of 7: the 13 automatic fixes | §4 "Linting, formatting and type checking" | The settings are in `pyproject.toml`; ruff is not in this checkout and is installed first into `.pytest_cache/tools/lint-venv` (the baseline report has the commands). Then `ruff check --fix`, the diff read, the suite run | Yes, after one install from PyPI |

**Waiting for the owner, not for a turn:** which model replaces the retired default (G1; Groq names `openai/gpt-oss-120b`, the cheaper one is `openai/gpt-oss-20b`), and whether the action row is pinned on a tall panel (step 7, asked and not answered). Neither is built until an option is named (lesson 166). Left for after the three above: tall panel steps 5 and 6, §7 steps 6 to 10, lint steps 3 to 7, and screen awareness (§2.11), which the owner said not to start yet.

### Status at the end of the session

- **Committed:** everything through timeline row 51, as `cf2bab8`.
- **Not committed:** this entry and the matching edits in `TODO_CHECKLIST.md` (status line, one new line in §5) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (repository map, a line in the setup recipe, lessons 183 and 184).
- **Checklist totals:** 217 done and 186 open, of 403 (one new open line).
- **Not verified:** `TESTING_MANUAL.md` against the code; and, unchanged, nothing on Windows, on a real display, with a microphone or against Groq.
- **Nothing left running:** every command ran in the foreground and has exited.

## 2026-11-28 — Three requests in one message: the lint settings, the Groq calls, and an agent for a testing manual

The owner wrote: "okay go on with ur recommendation, also move on to next Best practices. start an agent that makes a testing manual for a developer to test each and every feature and see if everything works, mention whatever tests that can Be automated, and what requires manual testing. cover all the edgecases." Three things were asked for by name, so one small step of each was done; the rule of one step at a time was applied inside each, not across them.

### 1. The lint proposal is accepted; step 1 of 7, the settings (checklist §4)

- **The decision.** "Your recommendation" answers a proposal that had one recommendation (lesson 166), so it is recorded as decided: ruff's standard and security rules at 110 columns, no formatter for now, mypy on `core/` first, the routine and CI afterwards. The work is seven steps under §4 "Linting, formatting and type checking".
- **What was changed.** `pyproject.toml` only, a `[tool.ruff]` section: `line-length = 110`, `target-version = "py312"`, `extend-select = ["S", "E501"]`, and for `tests/*` the rules `S101`, `S105` and `S603` allowed, each with its reason in a comment. No file was fixed. ruff is not added to `requirements-dev.txt` yet: it still runs from the tools folder, and becomes a dependency in step 7, when a clean run means something.
- **Checked.** `ruff check .` without any flag reads the settings (`--show-settings`: line length 110, target 3.12) and reports 67 findings, 39 in the application and 28 in the tests; the baseline's flags give the same 67. No `.ruff_cache` folder was written (`--no-cache`). No test reads `pyproject.toml` (`grep`), and the suite passes: 869 in 10.5 seconds.
- **A count corrected.** The proposal said 69. That figure allowed only `assert` in the tests; the proposal's own wording also allowed the fake key and the child process, which are 2 findings. The report and the checklist now say 67.

### 2. The Groq calls beside Groq's documentation (checklist §7, step 4 of 10; no code changed)

- **How.** `GroqAdvisor` (`core/llm.py`) and `GroqTranscriber` (`core/stt.py`) were read, then Groq's pages on deprecations, models, rate limits, structured outputs and speech to text, and the `groq-python` README, by web fetch. Two parameter names were looked up through Context7's HTTP API (`/websites/console_groq`), the path proven in step 1. Nothing was sent to Groq.
- **The finding that matters (G1).** `DEFAULT_LLM_MODEL = "llama-3.3-70b-versatile"`. Groq shut that model down for free and developer-tier keys on 16 August 2026 and lists it as an enterprise model. With a normal key the first real call would show a transcript and no advice. The line "Confirm the default model IDs" had been open since phase 1; the suite could never have noticed, because every call in it goes to a fake client that accepts any model name. Groq's replacement is `openai/gpt-oss-120b`. Not fixed in this step: a reading step changes no code, and which model to default to is a choice with a cost (the 20B model is cheaper and faster).
- **What is followed.** An explicit 30-second timeout and one retry where the SDK's defaults are 60 seconds and two; 16 kHz mono WAV, which is what Groq converts audio to and recommends for latency; the key read from the environment and removed from error messages.
- **What was already on the list, now with the facts.** JSON output is `response_format`, and on the GPT-OSS models a strict schema is guaranteed; the reply limit is `max_completion_tokens`; the language hint "will improve accuracy and latency". The request arithmetic was worked out: 12 transcriptions and 12 advice requests for each minute of speech, about 13,000 tokens a minute (the system prompt is 3,205 characters, estimated at 800 tokens), against published limits as low as 30 requests and 8,000 tokens a minute and 1,000 advice requests a day, which is 83 minutes of speech. Groq's two pages give different limits; both are in the report.
- **Two new lines.** Chunks shorter than 10 seconds are billed as 10, and the default is 5 (§2.3). A failure that cannot pass (a wrong key, a retired model) is treated like one that may, so it repeats about 12 times a minute for the whole meeting (§2.4).
- **Trade-off recorded.** The step stayed read-only although G1 is a one-line change, so that the owner chooses the model and the fix gets its own test and its own entry.

### 3. An agent writes the testing manual

- **Started, not finished.** A background agent was briefed to write `TESTING_MANUAL.md` at the repo root: every feature from the code, what is automated (by test file), what could be and is not, what needs a person, and the edge cases. It writes that one file, edits no other tracked file, uses no network, microphone or key, and keeps its scratch files in an ignored folder. Its result is checked before it is reported, and gets its own entry.

### Status at the end of the session

- **Code changed:** `pyproject.toml` (settings only). New file: `GROQ_CALLS_REVIEW_2026-11-28.md` (untracked). **Suite:** 869 passed.
- **Checklist totals:** 217 done and 185 open, of 402 (two new open lines from the Groq review). §7 at step 4 of 10; the lint line at step 1 of 7.
- **Running:** the hourly routine, and the testing-manual agent.
- **Not verified:** anything against Groq itself. The model's retirement is taken from Groq's two pages.

## 2026-11-28 — What a linter and a type checker say today (checklist §7, step 3 of 10; no code changed)

The owner said: "go on with the Best practices." One step: the baseline. The tables are in `LINT_TYPE_BASELINE_2026-11-28.md` at the repo root.

- **The tools.** ruff 0.17.6 and mypy 2.4.1 in `.pytest_cache/tools/lint-venv`, beside the Semgrep environment (the tools folder is now 441 MB, ignored). ruff ran with `--no-cache --isolated`, so it wrote nothing and read no setting from outside; mypy kept its cache in the tools folder and found PyQt6 through `--python-executable .venv/bin/python`. The repo has no lint setting at all: nothing in `pyproject.toml`, no config file.
- **Measured first: the line length.** The code is written to 110 columns: 303 lines of the application are over 88, 14 over 110, one over 120. Running a linter at its default of 88 would have reported the style, not the code.
- **ruff.** Its standard rules: 26 findings in the application and 28 in the tests. All 54 were read. The largest group is twelve `except Exception`, each at a boundary (a third-party call, the worker loop) and each reporting, logging or re-raising without the key; one returns silently and is already on the list (`_last_error()`, §4.1 low). Five strings joined inside a tuple are SQL split over two lines, intended. Five lambdas in tests use a loop variable and are called before the loop moves on. The security rules add nothing in the application. With 26 rule families switched on the numbers are 149 and 1,686, of which 1,350 are `assert` in tests; that run shows which families are noise here (argument style, boolean parameters, exception messages) and is not a to-do list.
- **The formatter.** `ruff format --check` at 110 columns: 37 of 48 files would be rewritten, 1,523 changed lines. The style is consistent and hand-made.
- **mypy.** Standard mode: 30 errors in the application. Fourteen are one fault outside the project: PyQt6 6.12.1's stub declares `pyqtSignal`'s `arguments` with no default (`QtCore.pyi` line 43), so every signal declaration is an error. Three are the optional packages, two are `ctypes.windll` on a Mac (`--platform win32`: 28). The other eleven were read one by one and none is a fault: the check is there, in a helper or a flag where the checker does not look. `--strict`: 291, nearly all missing annotations in `ui/`.
- **Debugging step: a number that was not what it said.** mypy on `tests/` printed 33 errors. Thirty of them are the application's own, reported again because the tests import it; the tests have three. The first draft of the report said "33 errors in the tests" and "119 findings read"; both were corrected to 3 and 87 before the report was finished (lesson 178).
- **The proposal, not acted on.** ruff's standard rules plus security at 110 columns (69 findings to start from, 13 automatic); no formatter for now; mypy on `core/` only; the routine and CI after that. It is the owner's call and is written under checklist §4 "Linting, formatting and type checking". Trade-off behind it: every rule switched on is a cost paid on each later change, so the set is the one whose findings were worth reading today, and the formatter is left out because its one-time cost (a diff in three files of four) buys no fix.

### Status at the end of the session

- **Code changed:** none. New file: `LINT_TYPE_BASELINE_2026-11-28.md` (untracked). The suite was not rerun by hand; the hourly routine runs it.
- **Checklist totals:** unchanged, 217 done and 183 open, of 400. Step 3 of the §7 line is ticked.
- **Waiting on the owner:** the proposal. It does not block step 4.

## 2026-11-28 — An hourly routine for the suite and the scan (asked by the owner; no code changed)

The owner asked for a scheduled automation "with the tests and whatever", one run now, one-hour interval.

- **What it runs.** The full pytest suite (offscreen, `TMPDIR` in `.pytest_cache/tmp`, a 300-second limit so a hang cannot outlive the run, `faulthandler_timeout=120`), then the Semgrep scan of `main.py`, `core/` and `ui/` with the wide rule sets of step 2 plus the secrets set, if the tool is still in `.pytest_cache/tools/`; if that folder was deleted the scan is skipped, not reinstalled.
- **What it may do.** Read only: no edit, no fix, no install, no commit, nothing outside the repo. The commands are written out in the routine's prompt, so it depends on no scratch script.
- **When it speaks.** Only when a test fails or errors, or the scan shows anything beyond its baseline, the one recorded false positive in `_importable()` (`core/session.py`). A passing hour is silent and writes nothing, so the living files do not grow by a line an hour (R7). The test count is not compared with a fixed number, because it grows with the work.
- **The run made now (02:51 Pacific).** 869 passed in 10.3 seconds, exit code 0. Semgrep: exit code 0, 18 files, 0 scan errors, 1 finding, the baseline one.
- **The schedule.** `51 * * * *` Pacific time, routine `d6dedc6e321d5ca4c8c3a24a59fb37d6`, next run 03:51. It lives in this chat, needs the workspace online, and expires after 7 days unless renewed.
- **Trade-off, from problem 51 and lesson 38.** Three earlier routines were set up and removed, because a local schedule costs a run every time and has no owner once the chat is left. This one is the owner's explicit request and is quiet unless something breaks. It checks one machine only; hosted CI on macOS and Windows (§3, R6) is still the open item it does not replace. The scan needs the network for its rules; a registry that cannot be reached is to be reported as a tool problem, not a finding.

### Status at the end of the session

- **Code changed:** none. **Suite:** 869 passed. **Checklist totals:** unchanged, 217 done and 183 open, of 400.
- **Running:** the routine above, and nothing else.

## 2026-11-28 — Semgrep finds nothing, and why that can be believed (checklist §7, step 2 of 10; no code changed)

The owner said: "complete the Best practices, one step at a time." One step was done, the scan. The full account is `SEMGREP_SCAN_2026-11-28.md` at the repo root.

- **The tool.** Semgrep 1.187.0 from PyPI, in its own environment at `.pytest_cache/tools/semgrep-venv` (68 packages; the folder is 313 MB and ignored by git). The project's `.venv` was not touched. `HOME`, the two XDG folders, `SEMGREP_SETTINGS_FILE` and `TMPDIR` all point inside `.pytest_cache/tools/`, and after the runs Semgrep's `.semgrep` and `.cache` folders and `settings.yml` are there and nowhere else. `--metrics=off` and `--disable-version-check` on every run. The rules come from the Semgrep registry over the network; the code does not leave the machine. It runs on Python 3.15.2, which step 1 had left unverified.
- **Run 1, as planned.** `p/python`, `p/security-audit`, `p/secrets` on `main.py`, `core/`, `ui/`: 236 rules, 18 files (all that `git ls-files` lists there), 0 findings.
- **Debugging step: is zero true?** A clean result says as much about the scanner as about the code (problem 45: green results gave false confidence twice). A scratch file with seven faults went through the same rule sets. Five were found; both lines of SQL built from a string were missed. So the planned sets could not have found string-built SQL in `core/store.py` had there been any.
- **Run 2, wider.** `p/default`, `p/owasp-top-ten`, `p/bandit`, `p/sql-injection`, `p/command-injection`: 405 rules, all seven seeded faults found, and on the application code 1 finding.
- **The one finding, read.** `non-literal-import` at `core/session.py:335`: `importlib.import_module(name)` inside `_importable()`. The rule fears that untrusted input picks the module. `grep` shows two callers, both on line 323 of the same file, with the literals `"groq"` and `"sounddevice"`. False positive; nothing changed and no line added to the checklist. Replacing it with `importlib.util.find_spec` would silence the rule and lose the reason for the import, which is to learn whether a native library is missing.
- **Run 3, secrets everywhere.** The whole repo: 33 files scanned, 0 findings. Comparing the scanned list with `git ls-files` showed what was left out: the picture, and all 30 files of `tests/`, which Semgrep ignores by default.
- **Run 4, the tests.** A copy of `tests/*.py` in a folder not named `tests` (deleted afterwards): 31 findings, 30 of them "assert used" and one `import subprocess` in `tests/fakes.py`; no secret.
- **By hand.** The same patterns were searched for with `grep`: no `subprocess`, `eval`, `exec`, `pickle`, `yaml`, `tempfile`, `hashlib`, `random`, `ssl`, `urllib` or `requests` in the application code; every SQL statement in `core/store.py` is a literal with `?` parameters.
- **What the result is worth.** It rules out a class of well-known faults, cheaply, and it would catch one being added later. It does not touch the faults this project actually has on its list, which are about behaviour and privacy; the three scans by reading found those. Trade-off noted for the triage step: the community edition matches patterns in one file; cross-file analysis and more rules need a Semgrep login.

### Status at the end of the session

- **Code changed:** none. New file: `SEMGREP_SCAN_2026-11-28.md` (untracked). The suite was not rerun (869 passed two entries below).
- **Checklist totals:** unchanged, 217 done and 183 open, of 400. Step 2 of the §7 line is ticked; no finding became a line.
- **Left on disk:** `.pytest_cache/tools/` (the Semgrep environment, the JSON results and logs of the four runs, the seeded file). It can be deleted; the report has the command to rebuild it.
- **Not verified:** nothing about dependencies (step 8); no rule beyond the community registry.

## 2026-11-28 — Best practices, second round: the plan and the tools (checklist §7, step 1 of 10; no code changed)

The owner asked: "add any relevant mcp or research, to align the codeBase with the Best practices." Two MCP servers had just appeared in the session, Context7 (library documentation) and Semgrep (static analysis). The request is many tasks, so by the owner's rule it was cut into steps on the checklist and only the first was done.

- **What was already done.** The first round is in the walkthrough under "Researched practices": pytest-qt, SQLite connections and WAL, packaging (2026-11-26), and an audit against the official Python, Qt, PyQt6 and SQLite pages with four fixes and `tests/test_best_practice_audit.py` (2026-11-27, row 7). Read again before planning, so the new steps start where that round stopped (lesson 160).
- **The MCP servers.** Both are configured in Ink and signed out, with no tools to call. Ink also reports "error sending request" for both, the message problem 42 recorded for Context7 on 2026-11-26. Checked from the shell: `https://mcp.context7.com/mcp` answers a plain GET with 405 and `https://mcp.semgrep.ai/mcp` with 401, so both servers are up and the second wants a login. The sign-in was not started: it would pause the turn for the owner, and each server has another path to the same service.
- **The paths that work.** Context7's HTTP API needs no key: `https://context7.com/api/v1/search?query=pyqt6` returned the PyQt6 entry (the Riverbank pages, 53,329 snippets). Semgrep is also a command-line tool on PyPI: `pip install --dry-run semgrep` resolves on Python 3.15.2 (several dozen packages). It was not installed and not run; that is step 2. `ruff`, `mypy`, `bandit` and `pyright` are not on the machine's path and not in `.venv`.
- **No other server added.** Documentation and code scanning are the two kinds of tool this task needs, and those two servers are them. Adding more would add sign-ins and nothing to read.
- **Decisions written into §7.** A tool goes into an ignored folder inside the repo, never into the project's `.venv`, which stays exactly `requirements-dev.txt` (a scanner's several dozen packages would otherwise sit beside PyQt6 and blur what the app needs). Its settings, cache and temp files stay in the repo and it sends no metrics. A scan or reading step changes no code. Every finding is looked up on the list first. Every fix is a later step with a test.
- **The ten steps.** 1 the plan and the tools (done). 2 Semgrep scan. 3 lint and type baseline. 4 the Groq calls. 5 audio capture. 6 the window: accessibility, focus, high-DPI. 7 security and privacy of an LLM app. 8 project metadata and dependencies. 9 triage. 10 close. Steps 3 to 6 overlap lines already open (§4 linting, §2.4 and R4, F12, §1.8 and tall panel step 6); they are pointed at, not repeated.
- **Trade-off.** Reading documentation area by area is slower than one sweep by several agents, which is how the first scan was done. It keeps each turn small enough to check, which is the owner's rule, and it lets a finding be compared with the list while there are few of them.

### Status at the end of the session

- **Code changed:** none; the suite was not rerun (869 passed in the entry below).
- **Checklist totals:** 217 done and 183 open, of 400 (one new open line, §7; its steps are not counted).
- **Not verified:** that Semgrep runs on Python 3.15.2 (only that pip resolves it), and Context7's limits without a key (one request was made).
- **Waiting on the owner, not blocking:** signing in to the two MCP servers in Ink, if they are to be used in place of the two paths above.

## 2026-11-28 — The quit, taken the way a user takes it (checklist §4.3 low, F8 step 2 of 2; tests only)

The owner said to go on, and to cut a task that is too large into small ones on the checklist and do one at a time. The first candidate of the setup below was small enough for one turn and was done whole; the other two were not started.

- **What was missing.** Step 1 (row 38) made `Session.stop(wait=True)` retry a failed meeting end after it has waited for the stop under way. Its test drives the session: `stop(wait=False)`, then `stop()`. A quit is those two calls made by two files: `closeEvent` in `ui/notch.py` (through `_end_capture`) and the `finally` in `main()`. No test made them from there with a store that fails, so either call could be removed without a test about a failed end noticing.
- **What was built.** A fixture and two tests at the end of `tests/test_store_failure_visible.py` (9 to 11 tests). `quit_while_listening` runs the real `main()`: real settings from the environment, a real `Store` on a temp file, a real `Session` with the fake microphone (through `core.session.build_session`), and `ui.notch.run_app` replaced by a function that builds the real `NotchWindow`, presses Start Listening, closes the window and returns 0. `store.end_meeting` fails once or twice with "database is locked". The result is read from the database file with a second connection after `main()` has closed its own.
- **The order without a sleep.** The window's stop runs on a helper thread. Left alone it may finish before `main()`'s stop begins, and then the old code passes too (the scan's "control" case). The fixture holds the helper inside the microphone's `stop()` and lets it go when `main()`'s stop calls `join` on it, the same device as step 1's test, so the retry always comes after a stop that was still under way.
- **The two tests.** `test_a_quit_while_listening_ends_the_meeting_whose_end_failed`: one failure, one `error` event, the meeting has an end time. `test_a_quit_whose_retry_fails_too_exits_and_leaves_the_meeting_open`: two failures, still one `error` event, the log line "is still not ended", `main()` returns 0 and the meeting stays open. The second is a statement of a limit, not a wish: the list of failed ends lives in memory and the process is leaving. Checklist §2.5 "Close meetings left open by a crash" now names this case; the repair at launch is what ends it.
- **Proof.** The tests passed when first run correctly, because the fix is step 1's. So the proof is by changes back, each run and then restored (`git diff --stat -- core ui main.py` empty afterwards):

| Change back | Fails in this file | Fails in the whole suite |
| :--- | ---: | ---: |
| The old condition: retry only when no stop is under way (`core/session.py`) | 3 (step 1's test and the two new ones) | not run |
| No retry at quit (`core/session.py`) | 4 | not run |
| The window does not stop the session (`_end_capture` in `ui/notch.py`) | 2 (the two new ones) | 12 failed and 3 errors |
| `main()` does not stop the session (`main.py`) | 2 (the two new ones) | 5 |

- **Debugging step: the first run hung.** The fixture imported `ui.notch` and never put its `run_app` in place, so `main()` called the real one, which started Qt's event loop on the offscreen platform and waited for a window to be closed. Nothing appeared on screen and nothing was written outside the test's temp folder. The command was moved to the background by the tool harness, which keeps that output under the home folder; it was stopped and that file was not read. The suite was then run through a scratch wrapper with a hard time limit and `-o faulthandler_timeout=12`, and the dump named the line: `run_app` in `ui/notch.py`, called from `main.py`. One `monkeypatch.setattr(ui.notch, "run_app", run_app)` fixed it (problem 90, lessons 168 and 169).
- **A readable failure.** With the window's stop removed, the fixture first failed on `AttributeError: 'NoneType' object has no attribute 'join'`. It now asserts "closing the window did not stop the session" (lesson 137 and problem 86: a failure should be the one the test was written for).
- **Not done, by the owner's rule of one task at a time:** tall panel steps 5 and 6.

### Status at the end of the session

- **Code changed:** `tests/test_store_failure_visible.py` only. No file in `core/`, `ui/` or `main.py`; `main.py` was therefore not smoke-run.
- **Suite:** **869 passed, 0 failed, 0 skipped** in 10.7 seconds, offline.
- **Checklist totals:** 217 done and 182 open, of 399 (the F8 line moved from open to done). §4.3 at 2 of 7.
- **Not committed:** this step and the setup entry below.
- **Scratch:** `.pytest_cache/run_limited.py` (pytest with a time limit) and `.pytest_cache/mutate.py` (one change back, run, restore); both in the ignored cache folder.
- **Nothing left running:** checked with `pgrep` after the hung run was stopped.

## 2026-11-28 — New checkout set up (`alfred-main`), candidates for the next item (no code changed)

A setup session in a fresh checkout, `alfred-main` (origin `ashu-s1ngh/alfred`), with `main` at `f9993e1` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `f9993e1` contains.** Timeline rows 36 to 43, everything the `alfred-dev` checkout left in its working tree (`git show --stat f9993e1`: 10 files, 856 lines added, 51 removed; `core/session.py`, `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/test_panel_fits_screen.py`, `tests/test_new_meeting_clean.py`, `tests/test_store_failure_visible.py` and the three living files): tall panel steps 2 to 4, step 3 of the levers finding, step 1 of the meeting end at quit, the recommendations of §6 and screen awareness as written down and decided. The timeline rows and Appendix A said "not committed" and were corrected; the entries keep their wording, which was true when written.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml` (the same, plus the optional `ai`, `audio`, `hotkeys` and `live` extras and the pytest settings). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --isolated --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the same versions as the earlier checkouts. `git status` stays clean before the document edits: `.venv/` and `.pytest_cache/` are ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **867 passed, 0 failed, 0 skipped**, offline, in 14.5 seconds on the first run in the new environment and 10.4 on the second. This matches the last recorded count. The time is above the 9 seconds recorded so far; Appendix C's sentence on the run time was corrected (lesson 167).
- **No rule exception this time.** The install and the suite ran in the foreground, so no output file was written outside the repo and none was read (lesson 149 applied).
- **Checklist totals recounted.** `grep -c '^- \[ \]'` gives 183 open and `grep -c '^- \[x\]'` gives 215, which with the one indented line is the 216 the status line says. Unchanged: 216 done and 183 open, of 399.
- **Working rules restated by the owner.** The same four as in the earlier checkouts, unchanged: offline mocked tests and everything inside the repo root, the three living files, one small step per turn, next steps in their own section at the end of a reply.

### Candidates for the next item

No high finding is open. Two findings are half done, and a started fix is finished before a new one is ranked (lesson 148). Each function named was opened in this session before the line was written (lesson 112). The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Read in the code today | Can it be proven offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Meeting end at quit, step 2 of 2: the same through the window | §4.3 Low (scan F8); `closeEvent` and `_end_capture` in `ui/notch.py`, the `finally` in `main()` | `closeEvent` calls `_end_capture()`, which calls `session.stop(wait=False)`; `main()` then calls `session.stop()`, which since step 1 joins the helper and retries `_end_unended()`. The tests of `tests/test_store_failure_visible.py` that cover the retry drive the session directly, and the close tests (`tests/test_close_ends_capture.py`, `tests/test_close_quits.py`) use a store that does not fail; no test closes a window while the meeting's end fails. Tests and a cross-reference to §2.5; it closes the finding | Yes, with a store that fails once and the `make_notch` fixture |
| 2 | Tall panel, step 5 of 9: new advice while the tab is scrolled down | §4.1 Medium; `apply_advice`, `set_cue` and `scroll_to_top` in `ui/notch.py` | `apply_advice` sets the cue and never touches the scroll position; `scroll_to_top()` is called only on opening, on a tab switch and in `_start_clean`. So on a capped panel a cue that arrives while the tab is scrolled down is out of view, which is the one thing a user can miss in a call. The line says to find out first, then settle (back to the top, or a mark) | Yes, with the `tall` fixture of `tests/test_panel_fits_screen.py` |
| 3 | Tall panel, step 6 of 9: the keyboard in the scroll area | §4.1 Medium; `scrolling()` in `ui/widgets.py`, `keyPressEvent` in `ui/notch.py` | The four scroll areas are new focus stops; nothing in the tests presses Tab, the arrows, Page, Home or End inside one, or `Esc`, `Enter` and `Ctrl+K` from inside one | Yes, with `QTest` key events |

Left for after these: tall panel step 7 (the owner's call on the action row, asked and not answered; nothing is built until one option is named), steps 8 and 9, the other low lines of §4.1 to §4.3, and screen awareness (§2.11), which the owner said not to start yet.

### Status at the end of the session

- **Committed:** everything through timeline row 43, as `f9993e1`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md` (status line) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (a line in the setup recipe, lesson 167).
- **Checklist totals:** unchanged, 216 done and 183 open, of 399.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).
- **Nothing left running:** every command ran in the foreground and has exited.

## 2026-11-27 — Screen awareness: the owner takes the three proposals (no code changed)

The entry below ended with three questions, each with a proposal. The owner answered: "lets go with your recommendaation, dont implement them yet, just add them in the todo. and other docs."

- **Decided.** The key is `Ctrl+Shift+K` (`⌘⇧K` on macOS). Outside a meeting a look comes back as a cue on the Live copilot tab marked "From your screen"; in a meeting the screen is context for the next advice. The feature is off until switched on, because the screen goes to Groq; once on, looks in a meeting are automatic, and a setting turns them to key-only.
- **Why this answer could be taken as a choice.** Problem 76 says a short answer is not a choice of option. Here each question had one proposal and the answer names "your recommendation", so it settles exactly those three. It does not settle the action-row question of the tall panel (step 7), which was asked with two options and no recommendation; that stays open.
- **Written down.** Checklist §2.11: the three lines ticked as decided (decided, not built), the key, the setting's values and the two forms of a look worked into the build lines, and a note that none is to be started yet. A line under the standing decisions. The planned section of the walkthrough, and lesson 166.
- **Not done, on the owner's word.** No code, no tests, no split of the build lines into steps.

### Status at the end of the session

- **Code changed:** none; the suite was not rerun (867 passed, two entries below).
- **Checklist totals:** 216 done and 183 open, of 399 (three decisions moved from open to done).
- **Open steps, in order, unchanged:** meeting end at quit, step 2; tall panel steps 5 to 9, of which step 7 needs the owner.
- **Not committed**, by the owner's choice. **Nothing left running.** Checked again at the owner's request ("i dont want anything in the background"): no background task or monitor in this chat, no routine in this chat or in the account, no helper agent, and no ALFRED, pytest or scratch-script process alive. Nothing had to be stopped or deleted.

## 2026-11-27 — The documents checked, and screen awareness written down (no code changed)

The owner asked two things: are the documents up to date, and can ALFRED know what is on the screen, on a shortcut key, and without the key during a meeting, with a setting for that, "cus it will be too heavy to run all the time, or am i wrong?". The feature was to be added to the documents. Nothing was built.

### The documents against the code

| Checked | Result |
| :--- | :--- |
| Tests collected (`pytest --collect-only`) | 867 in 27 files; the checklist, the walkthrough and Appendix C say 867 |
| Each test file's count against its row in checklist §3 | All 27 equal; the table adds up to 867 |
| Open and done lines against the status line | 173 open and 212 + 1 done before this entry, as stated |
| Timeline, problems, lessons | Rows to 41, problems to 88, lessons to 163; the last code change (a tab opens at its top) is in all three files |
| Older totals still in the text (832, 850, 862) | Only inside the status line's history and dated entries, where they were true |

Nothing had to be corrected.

### The feature, and the answer on cost

Written into a new §2.11 of the checklist. The owner's worry was answered first, because it decides the design: grabbing the screen costs milliseconds; sending a frame to a vision model costs seconds, tokens and rate limit, and sends everything on the screen to Groq. So a look is sent only when the screen has changed and not more often than an interval. That makes automatic looks in a meeting affordable, and the setting the owner asked for chooses between automatic and key-only.

- **Three decisions for the owner**, each with a proposal: the key (`Ctrl+Shift+K`), what a look gives back (a cue marked "From your screen"; in a meeting, context for the next advice), and the starting state (off until switched on; then automatic in meetings).
- **Ten build lines**, each one bite: a screen source behind an interface, a vision provider, the key, showing a look, looks on change in a meeting, the setting, the privacy wording and marks, the macOS permission, a cost guard, and the real numbers from a real call.
- **What it runs into.** The advice model reads text only, so a vision-capable Groq model is needed (the stack stays PyQt6 and Groq). There is no settings screen, so the setting is a `.env` variable and a switch on the Privacy tab. On macOS the key works only while the notch is active, and a grab needs the Screen Recording permission.
- **Not looked up.** Which Groq models read images today; the checklist says to check the name when that line is built.

### Status at the end of the session

- **Code changed:** none; the suite was not rerun (867 passed at the entry below).
- **Checklist totals:** 213 done and 186 open, of 399 (13 new open lines).
- **Open steps, in order, unchanged:** meeting end at quit, step 2; tall panel steps 5 to 9. Screen awareness waits for the owner's three answers and for its turn.
- **Not committed**, by the owner's choice. **Nothing left running.**

## 2026-11-27 — A tab always opens at its top (checklist §4.1 medium, step 4 of 9)

The owner said "okay continue". One step was done, the next in line.

### Found first

A scratch script opened the panel on a 330px screen with a session attached, scrolled, and printed the bars.

| After | The Live copilot tab stood at |
| :--- | :--- |
| Scrolling to the bottom | 218 of 218 |
| A switch to Negotiation and back | 218 (each tab keeps its own place; Negotiation opened at 0) |
| A collapse and reopen | 218 |
| Stop, then Start Listening | 218, and Negotiation at 364 of 364 |

At 218 the Start/Stop Listening button is 210px above the visible part of the tab, and the cue is out of view with it. So a panel could open, in a new meeting, showing the bottom of the last one's tab.

### Settled

One rule: a tab is at its top whenever it comes into view. It covers the three cases and puts the Stop button and the cue where the panel opens. The tab switch is the one case where keeping the place has something for it (reading the transcript, a look at the matrix, back). It was settled the same way for the sake of one rule, and the owner was told it is easy to change.

### Tests, written first

Five added to `tests/test_panel_fits_screen.py`, on a `short` fixture (an open panel with a session on the 330px screen) and a `scroll_down()` helper that asserts the bar really moved.

| Test | Before the fix |
| :--- | :--- |
| A reopened panel starts at the top, with Start/Stop Listening in view | failed (218) |
| A tab is at its top when it is switched to, both ways | failed (218) |
| A new meeting starts at the top | failed (218) |
| A start that is refused keeps the place | passed (a guard) |
| New transcript text and a toast do not move a tab that is being read | passed (a guard) |

### The fix

`ExpandedView.scroll_to_top()` in `ui/notch.py` sets the four tabs' bars to 0. Three call sites, one line each: `toggle_expand` when opening, `switch_tab`, `_start_clean`. All four tabs are reset each time: a tab that is not showing is reset anyway before it shows.

| Changed back | Failed | Passed |
| :--- | ---: | ---: |
| Not on opening | 1 | 866 |
| Not on a tab switch | 1 | 866 |
| Not in a new meeting | 1 | 866 |
| Also on every content change (`refresh_size`) | 2 | 865 |

### Checks

- **Suite:** 867 passed, 0 failed, 0 skipped in about 10.2 seconds, offline.
- **The scratch script again:** 0 after the switch back, after the reopen and after the new meeting; the Start/Stop button 8px below the top of the visible part.
- **Smoke run:** `main.py` offscreen with `HOME`, `TMPDIR` and the database under `.pytest_cache/`, interrupted by process id after 3 seconds, exit code 0; the database file deleted.
- **Rules:** everything ran in the foreground with `HOME` and `TMPDIR` inside the repo.

### Status at the end of the session

- **Code changed:** `ui/notch.py` (+9: `scroll_to_top()` and three calls, a phrase in a docstring); `tests/test_panel_fits_screen.py` 36 to 41.
- **Checklist totals:** unchanged, 213 done and 173 open, of 386. The tall panel has steps 1 to 4 of 9 ticked.
- **Left for step 5:** a new cue arriving while the tab is scrolled down. The guard above covers transcript text and a toast only, on purpose.
- **Open steps, in order:** meeting end at quit, step 2; tall panel steps 5 to 9 (step 7 needs the owner).
- **Not committed**, by the owner's choice. **Nothing left running.**

## 2026-11-27 — Recommendations put on the list, to be worked on later (no code changed)

The owner asked whether the lead would recommend anything: features, a better approach, anything else, with the tech stack staying as it is. The lead gave five points and a note on privacy. The owner's answer: add them to the to-do list, do not focus on commits, the features will be worked on later, and what is next for now.

- **What went on the list.** A new §6 in the checklist with eight recommendations (R1 to R8): run one real call first; hear the client through system audio; advice that learns from the agency's own files, deals and meeting summaries; Groq's JSON mode; measuring the time from speech to cue; CI on macOS and Windows; slimming the three living files; a delete-meeting control and a written consent policy before real client calls.
- **Counted once.** Each was looked up first. Seven were already open lines (§2.2, §2.3, §2.4, §2.5, §2.8, §3, §4, §4.1), so §6 points at them and adds the reason, a first bite-sized step and whether the step can be done in this repo offline. One line is new: slimming the living files (§5). Totals: 213 done and 173 open, of 386.
- **One runs into a decision.** System audio was deferred by the owner on 2026-11-26. R2 is a recommendation to bring it forward; the decision stands until the owner lifts it.
- **Not on the list.** "Commit after each step" was part of the fifth point. The owner said not to focus on commits. That is now a standing decision in the checklist and a ground rule in the walkthrough: work stays in the working tree, and nothing is committed or pushed unless the owner asks.
- **Nothing started.** None of R1 to R8 is split into steps yet. That happens under its own line when the owner picks it, and one step is done per turn.
- **What is next, as told to the owner.** Tall panel step 4 (the scroll position), then step 2 of the meeting end at quit. Tall panel step 7 still waits for the owner's answer on the action row.

### Status at the end of the session

- **Code changed:** none. Suite not rerun: no code file was touched since the 862 passed of the entry below.
- **Checklist totals:** 213 done and 173 open, of 386.
- **Not committed:** everything since `7cbd97c`, by the owner's choice.
- **Nothing left running.**

## 2026-11-27 — The opening bounce stays on the screen (checklist §4.1 medium, step 3 of 9)

The entry below ended with two next steps: tall panel step 3 and step 2 of the meeting end at quit. The owner answered "okay go ahead", and added a rule: a task that is too big is cut into bite-sized ones on the checklist, and one is done at a time. So one thing was done, not two.

### Cut first

Step 3 was "the edges": the bounce, the scroll position, the keyboard, the action-row question, a manual check and the documents. It is now steps 3 to 9 under the finding, one concern each. Step 7 is the owner's question (should the action row stay in view on a capped panel) and waits for an answer that names an option. Step 2 of the meeting end at quit was already one bite and is untouched.

### The defect, measured before anything was changed

A scratch script sampled the opening animation every 5 ms on three patched screens. `OutBack` goes past its end value by a tenth of the distance (10.0% for Qt's default overshoot of 1.70158).

| Screen | End of the animation | Lowest point on the way |
| :--- | :--- | :--- |
| 728px laptop, capped panel | the screen's bottom | 64px below it |
| 330px, capped panel | the screen's bottom | 24px below it |
| 1400px desktop | well inside | inside (the bounce is harmless) |

Step 1's test of the opening read the end value only, which was right. The dip also happens to a panel that is not capped but nearly fills the screen: at the default content it travels 509px (82 to 591), overshoots 50, and so dips on any screen with less than 50px to spare. The checklist had named the capped case alone.

### Tests, written first

12 added to `tests/test_panel_fits_screen.py`, with a `lowest_bottom()` helper that steps the animation and returns the lowest bottom edge.

| Test | Before the fix |
| :--- | :--- |
| Opening a capped panel never dips below the screen | failed (818 against 752) |
| Opening with 1, 20, 40, 48 or 49px to spare never dips | failed (645 against 596 to 644) |
| Opening with 50, 51 or 60px to spare never dips | passed (the bounce fits) |
| The bounce is kept with 60 and with 800px to spare | passed (guards against removing it everywhere) |
| A panel that grows for new text does not bounce | passed; added after a change back failed nothing |

### The fix

`update_geometry` in `ui/notch.py` (+4 lines, one constant, one import). The room below the end size is where the cap alone would end the window (`_target_rect` asked for `QWIDGETSIZE_MAX`) less where it does end. The opening keeps `OutBack` only if `OUT_BACK_OVERSHOOT` (0.1) times the height travelled fits in that room; otherwise it uses `OutCubic`, which never passes its end. With no screen attached the room is unlimited and nothing changes.

Turned down: no bounce whenever the window is capped (misses the nearly full panel; five tests fail), and no bounce at all (the bounce is the Template's look; two tests fail).

| Changed back | Failed | Passed |
| :--- | ---: | ---: |
| A bounce on every opening (the old code) | 6 | 855 |
| Never a bounce | 2 | 859 |
| Half the overshoot (0.05) | 3 | 858 |
| A bounce only when not capped | 5 | 856 |
| A bounce on content changes too | 0, then 1 of 862 once its test was added | 861 |

A first try used `sys.maxsize` for "no limit". `QRect` holds C integers, so the no-screen path would have overflowed; `QWIDGETSIZE_MAX` is Qt's own largest widget size and was used before the suite was run.

### Checks

- **Suite:** 862 passed, 0 failed, 0 skipped in about 10.2 seconds, offline.
- **Measured again with the scratch script:** 0px below the screen on both capped screens (`OutCubic`), the bounce still there on the desktop screen.
- **Smoke run:** `main.py` offscreen with `HOME`, `TMPDIR` and the database under `.pytest_cache/`, interrupted by process id after 3 seconds, exit code 0, no traceback; the database file deleted.
- **Rules:** every command ran in the foreground with `HOME` and `TMPDIR` inside the repo; nothing outside the repo was read or written.

### Status at the end of the session

- **Code changed:** `ui/notch.py` (`update_geometry`, `OUT_BACK_OVERSHOOT`); `tests/test_panel_fits_screen.py` 24 to 36.
- **Checklist totals:** unchanged, 213 done and 172 open, of 385. The tall panel has steps 1 to 3 of 9 ticked.
- **Open steps, in order:** tall panel step 4 (the scroll position); meeting end at quit, step 2; then tall panel steps 5 to 9, of which step 7 needs the owner.
- **Not committed:** everything since `7cbd97c`.
- **Not verified:** how the opening looks on a real display (step 8).
- **Nothing left running:** the smoke run was ended by its process id.

## 2026-11-27 — Three next steps, one step each: the tab scrolls, every control is tested, the quit retries

The setup entry below ended with three next steps. The owner answered "okay continue, keep the docs updated, also if any promises made then go ahead". Read as the standing rule for that sentence: each of the three, one small step, in the order given. The third was not started before, so it was split into steps in the checklist first.

### 1. Tall panel, step 2 of 3: the tab scrolls (checklist §4.1 medium)

**What was left after step 1.** The window stopped at the bottom of the screen and the layout squeezed the tab: buttons in view, wrapped text cut, nothing to scroll with.

**Tests, written first.** 14 added to `tests/test_panel_fits_screen.py`; all 14 failed. Eight of them failed on `AttributeError` at first (`.widget()` on what was still a bare page), which is not a failure for the right reason (lesson 137). A helper that asserts the type with a message was added and the run repeated against the old code: 14 failed, each on an assertion ("CueText: 37 >= 89", "CopilotTab is not inside a scroll area").

**The fix.**

- `scrolling(page)` in `ui/widgets.py`: a frameless `QScrollArea` that resizes the page to its own width and at least the page's height. `ExpandedView` adds each of the four pages to the tab stack through it, and `content_height()` measures the page inside the area.
- `ExpandedView.set_scrollable(capped)` switches the vertical bar of all four areas between as-needed and always-off. `NotchWindow._fit_view(target)` calls it from `update_geometry` and `reposition`, the two places a target rectangle is used, with "the capped height is less than the content needs".
- `ui/theme.py`: an 8px bar without arrows, in the panel's greys.

**A regression found before it shipped.** With the suite green, one question was tried by hand: what makes the page wider than the panel? A 300-character word in the transcript did. The page became 1,788px wide and the Start/Stop Listening button left the screen. Before this step the layout squeezed the label and only the word was cut. Cause: a scroll area honours its widget's minimum width, and a wrapped label's minimum is its longest word. Two tests were written (both failed, 1788 against 558 and 550) and `page.setMinimumWidth(1)` fixed both.

**Proof by removal**, full suite each time, the file restored after each; the numbers are from a last pass over the finished code (850 tests):

| Removed or changed | Failed | Passed |
| :--- | ---: | ---: |
| `_fit_view` in `update_geometry` | 5 | 845 |
| `_fit_view` in `reposition` (after an assertion was added to the smaller-screen test; before that, 0) | 1 | 849 |
| The bar always as-needed | 5 | 845 |
| `setWidgetResizable` | 17 | 833 |
| `NoFrame` | 6 | 844 |
| `setMinimumWidth(1)` | 2 | 848 |
| The "only when expanded" guard in `_fit_view` | 0 | 850 |

Three lines of the first version failed nothing when removed and were deleted: a horizontal-bar policy, an auto-fill reset after `setWidget()` (Qt 6.12 does not turn it on) and a bar policy set at creation. The guard is kept: without it the result on screen is the same, and the expanded view would be measured each time the pill is shown.

**Trade-off, for the owner to see.** The action row at the bottom of a tab (Negotiate & Estimate, Save Deal) now scrolls with the tab. Step 1 kept it in view over cut text; the test that said so now says it can be scrolled to. Start/Stop Listening is at the top of the tab and is in view when the panel opens. Whether the action row should be pinned is written into step 3 as the owner's call.

**Looked at.** Two offscreen renders of the capped panel on the 728px screen, at the top and scrolled to the bottom: window 723px, tab viewport 503px, page 693px, 190px to scroll; the bar is a thin grey strip at the right edge, the toast and the footer sit below the tab in both.

### 2. Levers finding, step 3 of 3: one test over every control (checklist §4.3 medium, closed)

No code changed. One test added to `tests/test_new_meeting_clean.py`:

- `everything(window)` walks every child widget of the four tabs and the pill and records what each button, checkbox, dropdown, field, progress bar and label shows.
- `use_everything(window, session)` ticks every checkable control, puts every dropdown on its last choice, types "9000" into every field, opens the details, lets the last client's advice arrive, applies the model's price and saves the deal. The test asserts that every control it moved now differs from the first meeting, and that all six of the last client's phrases are on screen.
- After the next Start, the differences from the window's own first meeting must equal `KEPT` exactly: the details button reads "Hide details" and the details label is visible with "No rationale yet.".

Two controls are left out by name (`OWNERS_SWITCHES`): Mute and the screen-share switch. They are the owner's settings and are meant to outlive a meeting; the real session starts a new meeting muted if it was muted.

**Proof.** The fix already existed, so the test cannot fail first. Ten changes were made one at a time and each failed it: the five reset lines of `_start_clean` (`clear_levers`, `set_target`, `deals.reset`, `clear_quote`, `_clear_live_view`), the stage line of `DealsTab.reset`, the retainer line of `clear_quote`, and three controls added without a reset (a checkbox on the Negotiation tab, a field on the Deals tab, a dropdown on the Copilot tab).

**Noticed, and listed in the checklist as open lines.** `FakeSession.start()` goes to "listening" when muted, which the real session does not (§3). A toast of the last meeting can still be showing when the next starts (§4, low). The test does not cover the header, the footer or the toast.

### 3. Meeting end not retried at quit, step 1 of 2 (checklist §4.3 low, scan finding F8)

**Split first.** Step 1: the retry in `Session.stop`, proven at the session. Step 2: the same through the window's close and `main()`, the cross-reference to the repair at launch for a retry that fails again, and the documents.

**The cause, read in the code.** A quit is `stop(wait=False)` from the closing window, then `stop()` in `main()`. The second finds the first's helper pending, joins it and returns. `_end_unended()` ran only in the branch where no helper was pending.

**Test, written first.** `test_it_is_also_ended_by_the_stop_made_at_quit` makes `end_meeting` fail once, blocks the helper inside the microphone's `stop()`, and opens that gate from the helper's patched `join`, which the final stop calls. So the final stop always finds the helper pending and the helper's write always fails after it, without a sleep. It failed: meeting 1 stayed open. The old test of that name made its first stop with `wait=True`; it is kept as `test_it_is_also_ended_by_a_later_stop`.

**The fix.** In `core/session.py`, the two `elif wait and ...` branches became one: join the pending helper if there is one, then `_end_unended()`.

| Changed back | Failed | Passed |
| :--- | ---: | ---: |
| The retry before the join | 1 | 849 |
| The old condition (retry only when no stop is under way) | 1 | 849 |
| No retry | 2 | 848 |
| No join | 3 | 847 |

### Checks

- **Suite:** 850 passed, 0 failed, 0 skipped in about 9.7 seconds, offline, after each of the three steps (848, 849, 850).
- **Smoke run:** `main.py` offscreen with `HOME`, `TMPDIR` and the database under `.pytest_cache/`, interrupted by process id after 3 seconds, exit code 0, no traceback; the database file deleted.
- **Rule exception, reported.** The first of the scratch renders ran without `HOME` pointed into the repo; the later ones and the smoke run set it. No background command was used, so no tool output was saved outside the repo this time. Scratch files (`mutate.py`, `render.py`, the renders) are under `.pytest_cache/`, which git ignores.

### Status at the end of the session

- **Code changed:** `ui/widgets.py` (`scrolling()`), `ui/notch.py` (`_fit_view`, `set_scrollable`, two call sites, `content_height`), `ui/theme.py` (the scroll bar), `core/session.py` (the retry); `tests/test_panel_fits_screen.py` 8 to 24, `tests/test_new_meeting_clean.py` 13 to 14, `tests/test_store_failure_visible.py` 8 to 9.
- **Checklist totals:** 213 done and 172 open, of 385. The levers finding moved from open to done; two noticed problems are new open lines. §4.1 stays at 6 of 22 (the tall panel is open for step 3), §4.3 at 1 of 7.
- **Open steps:** tall panel step 3 (the edges, and the action-row question); F8 step 2.
- **Not committed:** everything since `7cbd97c`.
- **Not verified:** a real display, a real wheel or trackpad on the scroll area, Windows, a microphone, Groq.
- **Nothing left running:** the smoke run was ended by its process id.

## 2026-11-27 — New checkout set up (`alfred-dev`), candidates for the next item (no code changed)

A setup session in a fresh checkout, `alfred-dev` (origin `ashu-s1ngh/alfred`), with `main` at `7cbd97c` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `7cbd97c` contains.** The four entries below that end with "not committed" (timeline rows 31 to 34): step 1 of the tall panel, the independent scan with its report, and steps 1 and 2 of the levers finding (`git show --stat 7cbd97c`: 8 files, 971 lines added, 21 removed; `ui/notch.py`, `ui/tabs.py`, `tests/test_panel_fits_screen.py` (new), `tests/test_new_meeting_clean.py`, `INDEPENDENT_BUG_SCAN_2026-11-27.md` (new, now tracked) and the three living files). The checklist's status line, rows 31 to 34 of the timeline and Appendix A still said "not committed" and were corrected. The entries themselves keep their wording, which was true when written.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml` (the same, plus the optional `ai`, `audio`, `hotkeys` and `live` extras and the pytest settings). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --isolated --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the same versions as the last five checkouts. `git status` stays clean before the document edits: `.venv/` and `.pytest_cache/` are ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **832 passed, 0 failed, 0 skipped** in 9.1 seconds, offline. This matches the last recorded result.
- **Checklist totals recounted.** `grep -c '^- \[ \]'` gives 171 open and `grep -c '^- \[x\]'` gives 211, which with the one indented line is the 212 the status line says. Unchanged: 212 done and 171 open, of 383.
- **Rule exception, reported.** The install and the suite ran as one background command. The tool harness saved its output in its own folder under the home directory, and that file was read once from there to get the result. Nothing else outside the repo was read or written. From now on a background command writes its output to a file inside the repo (lesson 149).
- **Working rules restated by the owner.** The same as in the `alfred-alt` checkout, unchanged.

### Candidates for the next item

No high finding is open. Two findings are half done, and that decides the list this time: a started fix is finished before a new one is ranked (lesson 148). Each function named was opened in this session before the line was written (lesson 112). The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Read in the code today | Can it be proven offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Tall panel, step 2 of 3: the tab area scrolls when the panel is capped | §4.1 Medium; `_target_rect` and `content_height()` in `ui/notch.py` | `_target_rect` caps the height at the screen's bottom; `content_height()` still adds up the uncapped need; there is no `QScrollArea` in `ui/`. So text that step 1 cuts cannot be reached at all today, which is the one harm a user can meet in a call | Yes, with the `tall` fixture of `tests/test_panel_fits_screen.py` |
| 2 | Levers finding, step 3 of 3: a test over every control on the tabs | §4.3 Medium (scan F5); `_start_clean` in `ui/notch.py`, `clear_levers()` and `clear_quote()` in `ui/tabs.py` | `_start_clean` now calls `clear_levers()`, `set_target()`, `clear_quote()` and `_clear_live_view()`; the tests still name the controls one by one. Tests only; it closes the finding | Yes |
| 3 | A meeting end that fails while quitting is not retried | §4.3 Low (scan F8); `Session.stop` in `core/session.py` | The branch for a helper that is still pending joins it and returns; `_end_unended()` runs only in the `pending is None` branch, and a quit takes the first one (`stop(wait=False)`, then `stop()`). Not started; to be split into steps first | Yes, with a store that fails once |

Left for after these: tall panel step 3 (the `OutBack` overshoot, the scroll position, a manual check), the other four low lines of §4.3, and the older candidates of the `alfred-alt` setup (amounts with a dot or comma, `SIGTERM`, Enter before any cue).

### Status at the end of the session

- **Committed:** everything through step 2 of the levers finding, as `7cbd97c`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md` (status line) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (a line in the setup recipe, lessons 148 and 149).
- **Checklist totals:** unchanged, 212 done and 171 open, of 383. §4.1 at 6 of 22 fixed, §4.2 at 8 of 20, §4.3 at 0 of 7.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).
- **Nothing left running:** the background command has exited.

## 2026-11-27 — A new meeting empties the Smart Quoter (checklist §4.3 medium, step 2 of 3)

Two things happened between the entry below and this one. Asked "what two ratings?", the lead showed the owner both bugs with each rating; the owner said "leave it", so the screen-share popups stay Medium and the quote summary stays Low, and that question is closed. Asked "whats next?", the lead named three items with this one as its pick, and the owner said "okay go ahead". Only this step was done.

### What was left after step 1

Step 1 unticked the levers. The Smart Quoter on the same tab still held the last client's services, timeline and retainer. Nothing of it reaches a deal, but "Copy Quote Summary" in the next meeting copied "Quote range: $18,560 – $24,128 for FastAPI backend (8+ weeks, retainer: 6 months)" for a client who had been quoted nothing, and stored a quote row under the new meeting's id.

### Tests, written first

Three tests added to `tests/test_new_meeting_clean.py`. `quote_for_acme()` ticks a service and moves both dropdowns to their third choice, and asserts that a range is shown.

| Test | Before the fix |
| :--- | :--- |
| A new meeting starts with an empty Smart Quoter, equal to a fresh window: no service, both dropdowns at index 0, "Select a service", no detail | failed |
| The next meeting's copied summary is "Live quote: $18,500" alone, and no quote row is stored | failed (the old range and "Support: $2,400/mo" were in it) |
| A start that is refused keeps the quote | passed (a guard) |

### The fix

- `NegotiationTab.clear_quote()` in `ui/tabs.py` (+7): unticks every service and sets both dropdowns to index 0. That is the state the tab is built in; there is no separate list of defaults to keep in step.
- `_start_clean()` in `ui/notch.py` (+1, and one phrase in its docstring): calls it after the deal form has been dealt with. The Smart Quoter does not write to the deal form, so its position does not matter the way the levers' does; it sits with the other resets.

Proof by removal, full suite each time, the files restored after each:

| Removed | Failed | Passed |
| :--- | ---: | ---: |
| The `clear_quote()` call | 2 | 830 |
| The services loop | 2 | 830 |
| The timeline line | 1 | 831 |
| The retainer line | 1 | 831 |

### Trade-off

The same as step 1: a quote put together as preparation before Start is emptied. A quote is more likely than a lever to be prepared ahead, so this one costs more. It was kept for one rule ("a new meeting starts from nothing of the last") over two; the owner was told in the reply.

### Checks

- **Suite:** 832 passed, 0 failed, 0 skipped in about 8.5 seconds, offline.
- **Smoke run:** `main.py` offscreen with the database in `.pytest_cache/tmp`, interrupted by process id after 3 seconds, exit code 0, no traceback; the database file deleted.

### Status at the end of the session

- **Code changed:** `ui/tabs.py` +7, `ui/notch.py` +1 and a docstring; `tests/test_new_meeting_clean.py` +3 tests (10 to 13).
- **Checklist totals:** unchanged, 212 done and 171 open, of 383. The finding stays open with steps 1 and 2 of 3 ticked.
- **Decision recorded:** the two ratings stay as they were (owner, "leave it").
- **Not committed:** everything since `f5174ee`.
- **Nothing left running:** the smoke run was ended by its process id and checked gone. Checked again at the owner's request at the end of the session, after a last full run (832 passed): no background task or monitor in this chat, no routine in this chat or in the account, the scan agent finished and not running, and no ALFRED or pytest process alive. Nothing had to be stopped or deleted.

## 2026-11-27 — A new meeting unticks the last client's levers (checklist §4.3 medium, step 1 of 3)

The entry below ended with two next steps: two severity ratings for the owner to settle, and the levers finding as the fix to do first. The owner answered "okay go ahead". The fix was done. The ratings were not decided: a "go ahead" names no option (problem 76 in Appendix B), so both existing ratings stand and the question is still open.

### The finding

Scan finding F5. `_start_clean()` promised that nothing of the last client is carried into a new meeting and reset the live view, the target and a saved deal form. The trade levers stayed ticked. With "scope" and "logo" ticked for the first client, the second meeting opened with a live quote and a deal value of $15,000, and Save Deal on the Live copilot tab, where neither is visible, stored the second client's deal at that price.

### Split into three steps first

Under the finding in the checklist: (1) the levers; (2) the Smart Quoter's services, timeline and retainer; (3) a test that starts from every control the tabs hold, and the documents. Only step 1 was done. The levers come first because they are what reaches the database: the Smart Quoter's choices change a copied text, not a stored deal.

### Tests, written first

Four tests added to `tests/test_new_meeting_clean.py`, with a `concede()` helper that ticks two levers and asserts the $15,000 it expects, so the tests cannot pass on a matrix that did not move.

| Test | Before the fix |
| :--- | :--- |
| A new meeting starts with no lever ticked; live quote and deal value at $18,500 | failed (`['scope', 'logo']`, $15,000) |
| Save Deal in the next meeting stores the agency's price (real `Store`: 18500, then the first client's 15000) | failed (15000 twice) |
| A deal value the user typed outlives the lever reset | failed (levers still ticked) |
| A start that is refused keeps the levers | passed (a guard) |

### The fix

- `NegotiationTab.clear_levers()` in `ui/tabs.py` (+4): unticks every box. Each one that was ticked fires `toggled`, which recalculates the matrix; at most three recalculations, so no signal blocking was added for it.
- `_start_clean()` in `ui/notch.py` (+1, and its docstring): calls it just before the target is reset.

**The order is the fix's one subtlety.** A recalculation writes the matrix's figure into the deal's value field. `_start_clean()` first reads the form to decide two things, whether it is still the deal that was saved and whether its value was typed by the user, and only then may anything recalculate. The new call sits after both decisions. Moved above them, the typed value is overwritten before it is read and is lost; one test catches exactly that.

Proof by removal, full suite each time, the file restored after each:

| Changed | Failed | Passed |
| :--- | ---: | ---: |
| The `clear_levers()` call removed | 3 | 826 |
| The call moved before the "was it typed" decision | 1 | 828 |

### A trade-off, written down

Levers ticked as preparation, before Start Listening, are unticked too. The window cannot tell a lever left from the last client from one ticked for the next. An applied target already follows the same rule (a new meeting returns to the agency's target), so this is consistent, and the harm on the other side is a wrong price in the database. Telling the two apart, or saying so in a toast, is not built.

### Checks

- **Suite:** 829 passed, 0 failed, 0 skipped in about 8.5 seconds, offline.
- **Smoke run:** `main.py` with `ALFRED_DB_PATH` in `.pytest_cache/tmp` and the offscreen platform, interrupted by process id after 3 seconds, exit code 0, no traceback; the database file deleted.
- **Not looked at in a render:** nothing on screen is new; the levers are the existing checkboxes.

### Status at the end of the session

- **Code changed:** `ui/tabs.py` +4, `ui/notch.py` +1 and a docstring; `tests/test_new_meeting_clean.py` +4 tests (6 to 10).
- **Checklist totals:** unchanged, 212 done and 171 open, of 383. The finding stays open with step 1 of 3 ticked.
- **Open questions for the owner:** the two ratings (screen-share popups High or Medium; quote summary Medium or Low). **Answered the same day:** asked what the two ratings were, the owner was shown both bugs with each rating and the lead's view that the scan was right on both, and said "leave it". The ratings in §4.1 stay Medium and Low; nothing else changed.
- **Not committed:** everything since `f5174ee`.
- **Nothing left running:** the smoke run was ended by its process id and checked gone.

## 2026-11-27 — An independent scan by an agent that knew nothing (checklist §4.3, no code changed)

The owner asked for a separate agent that knows nothing about the project to check for bugs and vulnerabilities and record what it finds.

### How it was set up

- **One agent, no history.** Its brief named the code to read, what kinds of harm to look for, how to give evidence ("Reproduced" with the command and output, or "By reading" with the reason), and the repository's working rules. It gave no finding, no fix and no description of the product.
- **Kept from the record.** It was told not to open `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md`, `PROJECT_WALKTHROUGH_AND_LESSONS.md`, `git log` or old diffs. Those hold 42 earlier findings, and a reviewer who reads them reviews the list, not the code.
- **Read-only.** No existing file edited; scratch scripts under `.pytest_cache/tmp/scan/`, deleted afterwards; the existing `.venv`; no network, installs, keys or microphone; `groq` and `sounddevice` replaced by stand-ins in `sys.modules`.
- **Its own record.** It wrote `INDEPENDENT_BUG_SCAN_2026-11-27.md` at the repo root (396 lines): a header, a summary table, one section per finding, a "checked and found sound" list and a list of weak tests.

### What came back

17 findings: 1 high, 4 medium, 12 low. Suite before and after its work: 825 passed. It started `main.py` eight times with the database in the scratch folder; three stayed up and were stopped by process id.

Compared with the checklist by the lead, finding by finding (the table is in §4.3):

| | Count | Which |
| :--- | ---: | :--- |
| Already listed | 11 | F1, F2, F4, F6, F7, F9, F10, F11, F14, F16, F17 (F9 and F10 are one line here; F14 and F16 are open feature items) |
| New | 6 | F5 (medium), F3, F8, F12, F13, F15 (low) |
| Weak tests | 9 items | Seven belong to findings (F1, F2, F3, F4, F5, F8, F15); two items, three tests, stand alone and got one line |

That is 7 new open lines. Nothing was fixed.

- **The one that matters most is F5.** The clean-new-meeting fix of earlier today promised that nothing of the last client is carried over. It resets the cue, the target, the leverage, the transcript and a saved deal form. It does not untick the trade levers or reset the Smart Quoter, so the next client's deal form opens at the last client's discounted price and Save Deal stores it. The test file for that fix compares seven labels and none of these. The lead reproduced it with the fake session: two levers ticked in meeting 1, still ticked in meeting 2, live quote and deal value $15,000.
- **F8 is a gap in another of today's fixes.** The retry of a failed meeting end runs "at the next start, stop or quit". On the quit path the window calls `stop(wait=False)` and `main()` then calls `stop()`; that second call joins the helper and returns without calling `_end_unended()`. The test named for the quit case makes its first stop with `wait=True`. Read in `Session.stop` by the lead: the retry is in the branch for "no helper pending" only.
- **Two ratings differ from this file's.** The scan rates the dropdown lists and tooltips in screen shares High (Medium in §4.1) and the two prices in "Copy Quote Summary" Medium (Low in §4.1). The existing lines were left as they are; the ratings are recorded beside them in §4.3 for the owner to settle.
- **F3 was listed as low here, medium by the scan.** That only the microphone is captured is the owner's standing decision and a feature item in §2.3. What is new is the wording: the status line says "Listening to client discussion" and the model is told "you:" is the owner. The new line is for the wording.
- **Checked and found sound**, in its words: no capture before consent, a clean quit on Ctrl+C, mute and stop releasing the device, the lock order in `Session`, bound parameters in every SQL statement, the key masked in `repr` and in errors, the env parser, the caps on model output, and all 63 quote combinations against exact decimal arithmetic.

### What the lead checked, and did not

- **Checked:** `git status --short` (the report is the only new file; `ui/notch.py` and the test file are this session's own step 1); no ALFRED or pytest process alive; the scratch folder gone; F5 re-run; the code for F8, F12 (`_on_audio` ignores `status`) and F13 (`_migrate` applies every migration to any version-0 file) read.
- **Not re-run:** F2, F3, F13 and F15, which the report reproduces with output; F1, F12, F16 and F17, which it marks "by reading".
- **Two rule exceptions, reported by the agent itself:** one early offscreen Qt run used the real home folder (later runs set `HOME` inside the scratch folder), and the tool harness saved one oversized command output outside the repo, which the agent did not open. Neither wrote into the project; both are outside the "everything inside the repo root" rule and are recorded here as such.

### Status at the end of the session

- **Code changed:** none.
- **New file:** `INDEPENDENT_BUG_SCAN_2026-11-27.md` (untracked).
- **Checklist totals:** 212 done and 171 open, of 383 (7 new open lines in the new §4.3).
- **Not committed:** everything since `f5174ee`.
- **Nothing left running:** the agent has finished; no background task, routine or process.

## 2026-11-27 — The panel stops at the bottom of the screen (checklist §4.1 medium, step 1 of 3)

The setup entry below ended with three candidates and a recommendation, the panel taller than the screen. The owner answered "okay go ahead". That was read as the recommended item and nothing more: it picks an order for fixing recorded bugs and decides nothing about the product, unlike problem 76 in Appendix B. The other two candidates were not touched.

### The finding, measured again

`ExpandedView.content_height()` adds up what the header, the tab bar, the current tab, the toast and the footer need, and `_target_rect()` made the window that tall whatever the screen. On a patched 1366 × 768 laptop screen with 728 usable pixels, a long cue, leverage line and transcript with the details open and a toast showing need 873px of panel, 913 with the shadow margin. The window ran from y = 5 to y = 917, 190px past the bottom: Save Deal, the toast and the footer were off the screen.

### Split into three steps first

Written under the finding in the checklist before any code: (1) the window stops at the bottom of the screen; (2) the tab area scrolls, so what step 1 cuts can be reached; (3) the edges (the opening animation's overshoot, the scroll position after a tab switch or a new meeting, a manual check on a small real display, the documents). Only step 1 was done.

### A probe before the design

The open question for step 1 was what the layout does with a window shorter than its content. A cap alone could have squeezed the footer or the buttons, which would have needed more code in the same step. A throwaway script in `.pytest_cache/tmp` (deleted afterwards) wrapped `_target_rect` with a cap and printed each part's geometry:

| Part | Wants | Gets with the cap |
| :--- | ---: | ---: |
| Header | 58 | 58 |
| Tab bar | 48 | 48 |
| Tab area | 693 | 503 |
| Toast | 42 | 42 |
| Footer | 30 | 30 |

The layout takes the whole shortfall from the tab area and leaves the rest at full size. Inside the tab area the four cards and the button row keep their places and the wrapped text in the cards is cut top and bottom (looked at in a render). So step 1 could be the cap alone, and it makes nothing worse: what was off the screen and unreachable is now on it, and the text that is cut was cut by the screen edge before.

### The fix

One line in `_target_rect()` (`ui/notch.py`, +3 with its comment), after the screen's available area is read:

```
height = max(min(height, area.height() - TOP_OFFSET), BASE_SIZES["collapsed"][1] + 2 * SHADOW_PAD)
```

- **The cap** is the available height less the 5px the window sits below the top, so the window's bottom edge is the area's bottom edge. The window includes a 20px transparent shadow margin, so the visible panel ends 20px above it.
- **The floor** is the pill's own window height (82). Without it a screen area shorter than that would give a height of 25 or less, or a negative one.
- **One place.** A content change (`handle_tab_resize`), an opening (`toggle_expand`) and a screen change (`reposition`) all ask `_target_rect()`, so none of them needed a change, and a bigger screen gives the height back by the same path.
- **Not done on purpose:** `content_height()` still reports what the content needs. Step 2 needs that number to know whether to scroll.

### Tests, written first

`tests/test_panel_fits_screen.py`, 8 tests from 7 functions, with `QApplication.primaryScreen` patched as in `tests/test_screen_changes.py`. The `tall` fixture asserts its own premise (the content needs more than the screen has), so the tests cannot pass because the sample text got shorter.

| Test | Before the fix |
| :--- | :--- |
| The window ends at the bottom of the screen | failed (bottom 942, screen 752) |
| The header, tab bar, toast and footer keep their full height; the footer and Save Deal are above the bottom | failed (footer at 921) |
| An opening on a small screen ends inside it (the animation's end value and the settled window) | failed |
| A move to a smaller screen shortens the open panel | failed |
| A panel that fits keeps its natural height | passed (a guard) |
| A bigger screen gives the height back | passed (a guard) |
| A screen shorter than the pill, collapsed and expanded | expanded failed (591), collapsed passed |

5 failed and 3 passed before the line was written; 8 passed after. One slip on the way: the second test named `save_btn`, which does not exist (`save_deal_btn`), so its first failure was for the wrong reason. It was corrected and seen to fail on the footer's position before the fix went in.

Proof by removal, full suite each time, the file restored after each:

| Removed | Failed | Passed |
| :--- | ---: | ---: |
| The whole line | 5 | 820 |
| The floor (`max`) | 2 | 823 |
| `- TOP_OFFSET` | 4 | 821 |

### Checks

- **Suite:** 825 passed, 0 failed, 0 skipped in about 8.5 seconds, offline. No existing test changed: the offscreen screen is 800px tall and the panel-sizing tests stay under it.
- **Render:** the capped panel at 600 × 723 on the patched screen, looked at: header, tabs, four cards, both buttons, the toast and the footer are all inside the window; the text in the cards is cut, as the probe showed.
- **Smoke run:** `main.py` with `ALFRED_DB_PATH` in `.pytest_cache/tmp` and the offscreen platform, started, interrupted by process id after 3 seconds, exit code 0, no traceback; the database file deleted.

### What this does not do

- Text that does not fit is cut, not reachable. That is step 2.
- The opening animation uses `OutBack`, which overshoots its end height for a moment; on a capped panel that moment reaches past the bottom. Step 3.
- Nothing was seen on a real small display.

### Status at the end of the session

- **Code changed:** `ui/notch.py` +3; `tests/test_panel_fits_screen.py` new (104 lines, 8 tests).
- **Checklist totals:** 212 done and 164 open, of 376 (one new done line in §3 for the test file). The finding stays open with step 1 of 3 ticked; §4.1 stays at 6 of 22 fixed.
- **Not committed:** this entry, the setup entry below, the code and the test file, on top of `f5174ee`.
- **Not verified:** unchanged, plus the capped panel on a real display.
- **Nothing left running:** the smoke run was ended by its process id and checked gone; the probe script, its two pictures and the smoke database were deleted.

## 2026-11-27 — New checkout set up (`alfred-alt`), candidates for the next item (no code changed)

A setup session in a fresh checkout, `alfred-alt` (origin `ashu-s1ngh/alfred`), with `main` at `f5174ee` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and three next steps.

- **What `f5174ee` contains.** The six entries below that end with "not committed" (timeline rows 24 to 29): the three privacy fixes, their follow-ups, the Save finding, both §4.1 medium findings and the model's price as a suggestion (`git show --stat f5174ee`: 18 files, 1,538 lines added, 60 removed; `core/session.py`, `core/store.py`, `ui/bridge.py`, `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py`, `tests/fakes.py`, six new test files, two changed ones and the three living files). The checklist's status line, rows 24 to 29 of the timeline and Appendix A still said "not committed" and were corrected. The entries themselves keep their wording, which was true when written.
- **Dependency files.** Unchanged: `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt), `pyproject.toml` (the same, plus the optional `ai`, `audio`, `hotkeys` and `live` extras and the pytest settings). No `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --isolated --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, pip 26.2.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the same versions as the last four checkouts. `git status` stays clean: `.venv/` and `.pytest_cache/` are ignored.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **817 passed, 0 failed, 0 skipped** in 9.1 seconds, offline. This matches the last recorded result.
- **Checklist totals recounted.** `grep -c '^- \[ \]'` gives 164 open, as the status line says. `grep -c '^- \[x\]'` gives 210, one fewer than the 211 it says. The difference is one indented line under the pill finding in §4.1 ("Was left open, low … Fixed 2026-11-27"), which the status line counted as an open item when it was added and as a done one when it was closed. The totals stand at 211 and 164 of 375; how they are counted is now written beside them (lesson 133).
- **Working rules restated by the owner.** The same as in the `alfred` checkout, unchanged: concise offline tests with network, API and hardware calls mocked; `.venv` and `TMPDIR` inside the repo root, nothing read or created outside it; concise replies with no unsolicited offers; the three living files kept current in detail; a large or multi-part task split into atomic subtasks in `TODO_CHECKLIST.md`, with only the immediate step done in a turn; any next step in its own named section at the end of a reply. A setup turn ends with three next steps and nothing else.

### Candidates for the next item

No high finding is open, and no medium finding of the second check. The ranking is the one the earlier setup sessions used: harm to the user first, then what can be finished offline. Each function named was opened in this session before the line was written (lesson 112). The owner chooses; nothing is started before that, and the chosen item is split into steps under its checklist line first.

| Rank | Candidate | Where | Read in the code today | Can it be proven offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | The panel can grow taller than the screen | §4.1 Medium; `content_height()` in `ui/notch.py`, `natural_height()` in `ui/widgets.py` | `content_height()` adds up the natural heights of the header, tabs, current tab, footer and toast and emits the sum; nothing compares it with `availableGeometry()`, and there is no `QScrollArea` in `ui/`. The last medium finding that needs no Windows machine | Yes, with a patched screen as in `tests/test_screen_changes.py` |
| 2 | Amounts with a dot or comma are saved as the wrong number | §4.2 Low; `parse_money` in `ui/formatting.py`, `_dollars` in `core/llm.py` | `_MONEY` accepts `18.500` as 18 and a fraction, and the result is rounded: $19, with a normal "saved" toast. Wrong money stored without a word | Yes, pure functions |
| 3 | Closing the terminal, or `kill`, leaves the meeting without an end | §4.2 Low; `run_app` in `ui/notch.py` | Only `signal.SIGINT` is given the quit handler (one `signal.signal` call); `SIGTERM` and `SIGHUP` are not | Yes, by calling the installed handlers; a real `kill` is a manual check |
| 4 | Enter before any cue copies the placeholder sentence over the clipboard | §4.1 Low; `copy_cue` in `ui/notch.py` | `copy_cue` copies `cue_text.text()` whatever it holds | Yes |
| 5 | The dropdown lists and tooltips shown in screen shares | §4.1 Medium | Not opened: the proof needs a real Windows capture | No |
| 6 | Decisions made and not built (meeting title §1.2, system-font chain §1.8, a way to quit §1.1), the missing guard tests (§3), and retrieval over the agency's history (§2.8), which the owner wants for the model's price | §1, §2.8, §3 | `ui/dashboard.py` is still one docstring; §2.8 is all open and needs real `context/` data first | Mostly; fonts need a real display, retrieval needs data |

### Status at the end of the session

- **Committed:** everything through the model's price as a suggestion, as `f5174ee`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md` (status line) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (a line in the setup recipe, lesson 133).
- **Checklist totals:** unchanged, 211 done and 164 open, of 375. §4.1 at 6 of 22 fixed, §4.2 at 8 of 20.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).
- **Nothing left running:** the install and the suite ran as one background command, which has exited.

## 2026-11-27 — The model's price is a suggestion the owner can use (owner decision; replaces the "never displayed" step)

### A short answer read as a choice, and corrected

The entry below records that the owner's "okay go on" was taken as agreement to never display the model's figure. It was not agreement. The owner's next message asked to keep the other option if possible and to discuss first: the model is smart, it can judge a price where a static table cannot, and is the project not using retrieval over the agency's habits, so that it learns and prices better?

Nothing was edited in that turn. The answer given, from the code:

- **There is no retrieval yet.** `build_system_prompt()` pastes every `*.md` file in `context/` whole into the prompt, once, at launch. `context/context.md` is sample data with one fixed target ($18,500) and one floor ($14,000). No past deal and no meeting summary is given to the model, and nothing carries over from one call to the next. Those are open items in §2.8.
- **The caution was never about the model being weak.** It reads what the client says. "Our budget is nine thousand" can become the number on the owner's pill in the middle of a sentence.
- **A third design keeps the judgement and the control:** show the model's figure as its own labelled suggestion beside the agency's target when it is at or above the floor, and let one click make it the target.

The owner chose that design ("ur suggestion"). The standing pricing rule in the checklist was rewritten to match, with the old wording kept beside it.

### Step 3: the suggestion is shown, and moves nothing

`CopilotTab.set_suggestion()` (`ui/tabs.py`) puts "AI suggests $21k" in a neutral badge to the left of the green target badge. `apply_advice()` (`ui/notch.py`) shows it when the model's figure is at or above the floor and differs from the current target; hides it when the next advice has no figure; and refuses a figure below the floor exactly as before (toast, log line, no badge). The pill, the target badge and the matrix do not move.

| Decision | Chosen | Rejected | Why |
| :--- | :--- | :--- | :--- |
| How it looks | A neutral badge that names its source | The same green badge with a new number | Two numbers must not be confusable in a glance: green is the agency's, grey is the model's |
| How long it lasts | As long as the advice it came with | Until replaced | A figure from three exchanges ago beside a new cue would look as if it belonged to it |
| The same figure as the target | Not shown | Shown | There is nothing to suggest |
| The collapsed pill | Unchanged | A second figure on the pill | 380 pixels, read at a glance; the pill shows the target that is in force. Listed as not done |

All 10 tests failed first. Suite 809 passed. An offscreen render was looked at before going on.

### Step 4: Use

A `Use` button beside the suggestion calls `use_suggested_target()`. `NegotiationTab` now holds its target (`set_target()`), and `recalculate()` passes it to `quoter.negotiate()`, which always took a target and was only ever given the default. From that one call the matrix's target, the live quote and, through the existing `negotiation_changed` signal, the deal value follow; the window then sets the pill and the badge, hides the suggestion and says "Target set to $21,000". The floor does not move, so the margin warning still fires if the levers take an applied target under it.

**A new meeting goes back to the agency's target.** A target applied for one client must not be where the next client's quote starts, and there is no other control to change it back. That reset rewrites the deal value, which exposed an ordering problem with the fix made earlier today: the "is this form still the saved deal" check has to be made before the target is reset, or a saved form whose value has just been rewritten no longer matches and is carried over. `_start_clean()` now does the three resets in a fixed order (decide, reset the target, reset or restore the form, clear the live view). A deal value the user typed ahead of the call is put back; one that only mirrored the matrix follows it.

**The first render showed a word, not a button.** With the "link" style `Use` looked like plain text beside the badges. It was changed to the compact button style used by Stop Listening and rendered again. That made the row 6 pixels taller, so `set_suggestion()` now announces a content change and a test checks the panel's height with and without the button; with the announcement removed that test fails.

**Tests.** 8 more, 7 failing first: the button present only with a suggestion; one click moving all five places and nothing moving before it; levers trading from the applied target; the applied target becoming what later suggestions are compared with; a forced figure under the floor not applied; a new meeting back at the agency's target; a typed deal value surviving that; the panel's size. Removed in turn: the floor check in `use_suggested_target()` (1 fails), the target reset (2), the "typed" test (1), the refusal's `target = None` (4), the content-change announcement (1). Suite 817 passed. `main.py` started and quit with exit code 0.

### What this does not do

- It does not make the model's price better. With the sample context it will mostly return $18,500. The improvement the owner is after needs the agency's real numbers in `context/`, past deals with their outcomes, saved meeting summaries and retrieval over them: §2.8, all open.
- The system prompt still says to take prices only from the agency context. That is still right; a suggestion should be grounded in it.
- The suggestion is not on the collapsed pill.

### Status at the end of the session

- **Suite:** 817 passed, 0 failed, 0 skipped in about 8 seconds, offline.
- **Code changed in this entry:** `ui/notch.py` +20 net, `ui/tabs.py` +23 −2; `tests/test_target_guard.py` rewritten (8 to 18 tests).
- **Checklist totals:** 211 done and 164 open, of 375 (one new done line in §1.3). §4.1 stays at 6 of 22 fixed.
- **Decision recorded:** the pricing rule under "Standing project decisions", revised by the owner.
- **Not committed:** today's seven entries in this checkout, on top of `686eb20`.
- **Not verified:** unchanged; how the suggestion row looks on a real display.
- **Nothing left running:** no background task, routine or agent. Checked again at the owner's request after this entry: no background task or monitor in this chat, no routine in this chat or in the account, no agent, and no ALFRED or pytest process alive. Nothing had to be stopped or deleted; two smoke runs and one earlier install were the only background commands of the day and each had already exited.

## 2026-11-27 — One target everywhere, and a meeting that always gets its end (checklist §4.1 medium, both closed)

The owner said go on. The two second steps were taken in order.

### 1. The pill and the badge always show the matrix's target (model-target finding, step 2 of 2)

**The decision, and how it was reached.** Step 1 left a question for the owner: let a model target at or above the floor move the matrix, or never display a model figure. The last reply recommended the second and gave the reason, the standing decision that no price is ever invented by the model. The owner's answer was "okay go on". That is taken as agreement, the reply said so before any code was changed, and the change is one line to reverse (pass `target` to `set_cue` again in `apply_advice`). It is recorded here as assumed and not as stated.

**The fix** (`ui/notch.py`, net +1). `apply_advice()` calls `set_cue()` without a target. The pill, the cue badge, the Negotiation tab's "QUOTE TARGET" and the deal value now all come from `core/quoter.py`. A model figure under the floor still produces the toast and the log line from step 1: the figure is not shown, but the cue beside it may have been written around it, and the owner should know.

**What it costs.** The model's anchor price is no longer visible anywhere. The prompt still asks for it, and it now only feeds the below-floor warning. If the model's anchor is wanted on screen later, it needs its own label that does not look like the agency's target.

**Tests.** `tests/test_target_guard.py` went from 7 to 8: three targets at or above the floor, up to the parser's limit of 10,000,000, leave both badges at $18.5k; pill, badge and matrix show one figure. Four failed first; passing the target on again fails all 8. Two existing tests described the old behaviour: `test_apply_advice_drives_all_four_setters` looked for the model's "20" on the badge and now looks for the matrix's "18.5", and the "last client's secrets" in `tests/test_new_meeting_clean.py` lost their target, which can no longer be on screen. Suite 803 passed.

### 2. A meeting whose end could not be written is ended later (database-write finding, step 2 of 2)

**The bug.** `Session._finish()` tried `end_meeting` once. With the database locked at that moment, the meeting row kept an empty `ended_at` for ever; the error toast was the only trace.

**The fix** (`core/session.py` +23, `core/store.py` +3 −2). `_finish()` reads the wall clock before it tries. On failure it keeps the meeting id and that time in `_unended`. `_end_unended()` writes the kept ends, oldest first, and is called in three places: at the next `start()`, at the start of the next `_finish()`, and in a waiting `stop()` on a session that is not running, which is the call `main()` makes at quit. `Store.end_meeting()` takes an optional `ended_at`; its `WHERE ended_at IS NULL` already made the first end win.

| Decision | Chosen | Rejected | Why |
| :--- | :--- | :--- | :--- |
| When to retry | At the next start, stop and quit | A timer, or a loop with sleeps | A locked database is locked for longer than a sleep is worth, and SQLite has already waited 5 seconds inside the call. The next user action is a natural later moment and needs no thread |
| The end time | The time the meeting really ended, kept with the id | The time of the retry | A meeting retried an hour later would look an hour longer |
| A retry that fails | Logged, kept on the list | Announced again | It was announced when it happened; a second toast at the start of the next meeting says nothing new |
| The lock | Its own small lock, inside which nothing else is taken | `_lock` | `_finish()` runs on a helper thread. Holding `_lock` across a database write there would freeze a Mute click for up to 5 seconds |

**The first version failed its own third test.** The retry was wired into `start()` and the quit path only. The test "a retry that fails is kept for the next one" stopped the second meeting and found the first still open, because `_finish()` did not retry. Adding it there raised the lock question in the table above, which is why the list has its own lock.

**What is left.** A process that is killed before any retry leaves the row open. That is the crash item in §2.5, open, and the reason this step does not claim more than it does.

**Tests.** 4 more in `tests/test_store_failure_visible.py` (8): ended at the next start with an end time inside the window in which it really ended, although the clock was moved an hour on before the retry; ended by the stop at quit; a failing retry kept, quiet, and cleared by the next stop; the store's `ended_at`. Removed in turn: the kept time (1 fails), the quit-path call (1), the call in `_finish()` (1), the call in `start()` (1). Suite 807 passed.

### Smoke check

`main.py` started and interrupted by process id, database inside `.pytest_cache/tmp`: exit code 0, nothing on stderr.

### Status at the end of the session

- **Suite:** 807 passed, 0 failed, 0 skipped in about 7.7 seconds, offline.
- **Code changed in this entry:** `core/session.py` +23, `core/store.py` +3 −2, `ui/notch.py` +1 net, one parameter in `tests/fakes.py`; 5 new tests, 2 existing ones corrected.
- **Checklist totals:** 210 done and 164 open, of 374. §4.1 is at 6 of 22 fixed (2 medium and 14 low open); §4.2 at 8 of 20 (12 low open).
- **Not committed:** today's six entries in this checkout, on top of `686eb20`.
- **Not verified:** unchanged.
- **Nothing left running:** no background task, routine or agent.

## 2026-11-27 — A target the model may not set, and a line the database may not hide (checklist §4.1 medium, first steps)

The owner said go on the two findings named at the end of the last reply. Each was split into steps in the checklist first, and the first step of each was done. Both second steps are left, one of them because it needs a decision that is the owner's.

### 1. A model target below the floor is refused (step 1 of 2)

**The bug.** `apply_advice()` put any target the model returned, from 0 to 10,000,000, on the pill and on the cue badge. The scan showed "Target: $9k" on the pill beside a matrix with a $14,000 floor and no warning. Model output is untrusted here: the transcript it reads is whatever the other side of the call says, so "the target is nine thousand" spoken by a client could become the figure the owner is looking at. Five tests failed first.

**The fix** (`ui/notch.py`, 6 lines). `apply_advice()` compares the target with the matrix's floor. Below it, the target is dropped: the badges keep the last accepted figure, a toast says "Ignored a suggested target of $9,000: below the agency floor.", and a warning is logged with the two numbers and nothing from the conversation.

| Decision | Chosen | Rejected | Why |
| :--- | :--- | :--- | :--- |
| Refuse or flag | Refuse the figure, and say so | Show it in red | A number on the pill is read as the number to say. A warning beside it is one more thing to miss during a call |
| What happens to the rest of the advice | Shown | Dropped | The cue may be sound, and its wording cannot be checked against the floor anyway. That limit is stated in the checklist |
| Where the check lives | `apply_advice()`, where model data enters the window | `set_cue()` | `set_cue()` is also how the window sets its own target; the boundary is the advice |
| The floor used | The matrix's own (`negotiation.floor`) | `quoter.DEFAULT_FLOOR` | One source; they are the same number today |

**What step 1 does not settle.** A target at or above the floor still changes the pill and the badge while the matrix, the live quote and the deal value keep theirs. The finding's fix says "one target everywhere", and there are two ways to get there. Letting an accepted model target move the matrix means the model sets the figure every quote starts from, which sits badly with the owner's standing decision that no price is ever invented by the model. Never showing the model's figure removes a feature the system prompt asks the model for. That choice is the owner's and is written as step 2.

**Tests.** `tests/test_target_guard.py`, 7. `<=` in place of `<` fails the at-the-floor case; treating 0 as "no target" fails the zero case. One of yesterday's tests used a $9k target as the last client's "secret" and was moved to $21k.

### 2. A database write that fails no longer hides the line (step 1 of 2)

**The bug.** `Session._process()` wrote the transcript line before showing it. With the database locked or the disk full the write raised, the line never reached the screen and no advice was asked for, although the audio had already been sent to Groq. Three tests failed first.

**The fix** (`core/session.py`, +20 −7). Both writes go through `_store()`, which catches the failure, reports it through `_report()` and returns False. The call goes on: the line is added to the conversation, shown, advised on, and the advice shown. `_process()` returns whether every write worked.

**The part that took a second look.** The first run of the new window test failed: the pill went red and at once green again. Two rules written earlier today collided with the new behaviour. `step()` announced "recovered" after any `_process()` that returned, and the window cleared its mark on any transcript or advice; both assumed that a line on screen means the call worked. Now a line can be on screen and the write behind it failed. So `step()` announces recovery only when `_process()` says every write worked, and the window clears the mark on "recovered" alone. The session is the only place that knows, and the window no longer guesses. The test that said a transcript clears the mark was replaced by one that says it does not.

| Decision | Chosen | Rejected | Why |
| :--- | :--- | :--- | :--- |
| Show first or store first | Store first, and show even if it fails | Show first, store after | The order on screen and in the record stays the same as before; only the failure path changed |
| How the failure is reported | `_report()`, as any failed call | Only an error event | The back-off and the failure mark come with it, so a failing database is visible on the pill for as long as it fails |
| The unsaved line | Kept in the conversation given to the advisor | Left out | The advice should be about what was said, not about what was stored |

**What is lost, plainly.** The line or the advice is missing from the database. Nothing retries the write. And a failed `end_meeting` still leaves the meeting open: step 2.

**Tests.** `tests/test_store_failure_visible.py`, 4, with a real store whose method is made to raise "database is locked" once. Announcing recovery regardless fails 2; the old direct write fails 2.

### Smoke check

`main.py` started on the offscreen platform with the database inside `.pytest_cache/tmp` and interrupted by process id: exit code 0, nothing on stderr.

### Status at the end of the session

- **Suite:** 802 passed, 0 failed, 0 skipped in about 7.6 seconds, offline.
- **Code changed in this entry:** `core/session.py` +20 −7, `ui/notch.py` +6 −1 net; two new test files (11 tests), one test added and one replaced in `tests/test_call_failure_visible.py`, one value changed in `tests/test_new_meeting_clean.py`.
- **Checklist totals:** 208 done and 166 open, of 374 (the margin-guard item in §2.6 is done). §4.1 stays at 4 of 22 fixed: both findings are open with one step done.
- **Not committed:** today's five entries in this checkout, on top of `686eb20`.
- **Not verified:** unchanged. A really locked or full database was not produced; the tests make the store's method raise.
- **Nothing left running:** no background task, routine or agent.

## 2026-11-27 — One deal per form: the Save finding closed (checklist §4.2 medium, steps 2 and 3 of 3)

The owner said to go on. The two steps left under the Save finding were taken one after the other, each with its tests first and the whole suite after.

### Step 2: an unchanged form is saved once

**The bug.** Step 1 stopped a double-click. A second click a second later still wrote a second row, and the pipeline counted the deal twice. One test failed first.

**The plan changed on reading the code.** The checklist said step 2 "needs an update in `core/store.py`": update the row instead of inserting. But if the form has not changed, the row an update would write is the row already there, apart from its timestamp. So nothing is written at all, and the store is untouched.

**The fix** (`ui/notch.py`, 7 lines). `save_deal()` keeps `_saved_deal`, the form's values and the meeting id of the last deal it wrote. If the form and the meeting are both the same, it shows "Already saved · name · value" and returns. The values are remembered only after the store has returned, so a save that failed can be tried again.

| Decision | Chosen | Rejected | Cost |
| :--- | :--- | :--- | :--- |
| What "the same deal" means | The same five form values and the same meeting | The same name | Two deals for one client in one meeting stay possible, by changing any field |
| | | The same form in any meeting | The same placeholder form in two meetings is two real meetings |
| What a repeat does | Nothing, and says so | An `UPDATE` | None: the content is identical. The toast must differ from "Saved", or the user cannot tell |
| A corrected form | A new row | Updating the saved row | A typo fixed after saving leaves both rows. There is no list or edit screen yet (§1.5, open), so the window cannot ask which the user means. Accepted and written into the finding |

**Tests.** `tests/test_save_deal_once.py`, 7: the repeat from both buttons with one row, one `deal_saved` signal and the new toast; each of three fields changed; another meeting; a failed save; only the last save remembered. Comparing the form without the meeting fails 1, comparing the name alone fails 3, remembering before the write fails 1. One existing test, `test_each_save_emits_its_own_deal_id`, saved the same form twice and expected two rows: it described the bug. It now changes the name between the two saves. Suite 785 passed.

### Step 3: a saved form is not carried into the next meeting

**The bug.** After a meeting whose deal was saved, the form still held that client. "Save Deal" on the Live copilot tab of the next meeting stored it again, under the new meeting. Two tests failed first.

**The fix** (`ui/notch.py` 11 lines, `ui/tabs.py` 8). `start_listening()` calls `_drop_saved_deal_form()` beside `_clear_live_view()`, after the refusals and before `session.start()`. If the form still equals the last deal saved, `DealsTab.reset()` puts it back to what a first meeting shows: the session title, the negotiated value, an empty next action, the default probability and stage.

**The decision that mattered.** Resetting the form on every start would have been four lines shorter and would destroy what the user typed. Someone who fills in the next client's name before pressing Start Listening must not lose it, and neither must someone who typed a deal and has not saved it yet. So the form is reset only when it is provably the last meeting's saved deal. The cost: a form typed in the last meeting and never saved is still there in the next one, and can be saved under it. That is the user's own unsaved text, and losing it is the worse of the two.

**Tests.** 5 more: the form back to its fresh values; "Save Deal" in the next meeting storing nothing of the last client; an edited form kept; a never-saved form kept; a refused start keeping the form. Resetting unconditionally fails 2. Suite 790 passed.

### Smoke check

`main.py` started on the offscreen platform with the database inside `.pytest_cache/tmp`, interrupted by its process id after three seconds (lesson 117): exit code 0, nothing on stderr, nothing left running.

### Status at the end of the session

- **Suite:** 790 passed, 0 failed, 0 skipped in about 7.5 seconds, offline.
- **Code changed in this entry:** `ui/notch.py` +17 −1, `ui/tabs.py` +8; one new test file (12 tests), one existing test corrected.
- **Checklist totals:** 207 done and 167 open, of 374. §4.2 is at 8 of 20 fixed and has no medium finding left; §4.1 is at 4 of 22 with four medium findings open.
- **Not committed:** today's four entries in this checkout, on top of `686eb20`: `core/session.py`, `ui/bridge.py`, `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py`, four new test files, three edited ones and the three living files.
- **Not verified:** unchanged (the manual double-click check, Windows, a real microphone, Groq).
- **Nothing left running:** no background task, routine or agent.

## 2026-11-27 — Follow-ups: the "recovered" event, and one deal per double-click

The owner asked for the next steps named at the end of the last reply to be carried out. There were three. Two could be done here and one cannot be done by an agent at all, so this entry is two small steps and one line that stays open.

### 1. Silence after a failed call no longer keeps "Error" on the pill (§4.1, the open line under the pill finding)

**The gap.** The window cleared its failure mark on a transcript or on advice. A call that works but hears no words sends neither, so one failed call followed by a quiet room left "Error" on the pill until someone spoke.

**The fix** (`core/session.py` 13 lines, `ui/bridge.py` 5, `ui/notch.py` 1). The session has a fifth event, `recovered`, with no arguments. `_report()` sets `_failing`; `step()` calls `_recovered(run)` after a `_process()` that did not raise, and that sends the event once and clears the flag. `start()` clears it too. The bridge carries it as a signal and the window's `_call_worked` is connected to it.

**Decisions.**

| Decision | Chosen | Rejected | Why |
| :--- | :--- | :--- | :--- |
| What to send | A new event, only after a failure, once | An event after every call that works | One event per five seconds for the whole meeting, crossing threads, to carry no news |
| | | Sending "state: listening" again | `_set_state()` sends only changes, by design; the state did not change |
| Where the flag lives | In the session, set and cleared under `_state_lock` | In the window alone | Only the session knows a silent call worked. The lock is the one `_report()` holds, so a failure and a recovery cannot interleave |
| What counts as "worked" | A `_process()` that returned, for the meeting still running | Any `step()` | A `step()` with no audio to send made no call; a call from an earlier meeting says nothing about this one (the same staleness test the transcript uses) |

**Tests.** 4 more in `tests/test_call_failure_visible.py` (13), all failing first: announced once and not twice; never without a failure and never without a call; not carried into a new meeting; and a real session in the window going red and back to green in silence. Removed in turn: the reset in `start()` (1 fails), the clearing in `_recovered()` (1), its condition (3), the connection in the window (1). Two existing tests named the old list of four events and were updated to five (`test_events_constant`, `test_bridge_exposes_the_five_signals`), and the test double gained the event. Suite 776 passed.

### 2. A double-click on Save stores one deal (§4.2 medium, step 1 of 3)

The Save finding has three parts, so it was split in the checklist before anything was written, and only the first was done. It is the part that the guard built an hour earlier already solves: `ClickGuard` on "Save Deal" and "Save to Deals Database & Pipeline" (`ui/tabs.py`, 2 lines). Two tests with a real store failed first with two rows and a pipeline count of 2. Suite 778 passed.

What this does not fix, and the checklist says so: a second click after the double-click interval still inserts a second row (step 2, which needs an update in the store), and the form of the last client can still be saved under a new meeting (step 3).

### 3. The manual double-click check

Not done and cannot be: it needs a person at a real mouse and trackpad on Windows and on a Mac display. The line is in §3 of the checklist with the exact things to press.

### Status at the end of the session

- **Suite:** 778 passed, 0 failed, 0 skipped in about 7.4 seconds, offline, run after each of the two changes.
- **Code changed in this entry:** `core/session.py` +13 −1, `ui/bridge.py` +5, `ui/notch.py` +1, `ui/tabs.py` +2; 6 new tests, 2 updated, one line in `tests/fakes.py`.
- **Checklist totals:** 206 done and 168 open, of 374; steps under a finding are not counted. §4.1 stays at 4 of 22 fixed, §4.2 at 7 of 20, with the Save finding at step 1 of 3.
- **Not committed:** this entry, the entry below and the setup entry, on top of `686eb20`.
- **Not verified:** unchanged, plus the manual check above.
- **Nothing left running:** no background task, routine or agent.

## 2026-11-27 — Three privacy fixes in an hour: double-click, a clean new meeting, a failure that stays visible

The owner said go on the list from the setup entry below, with security first, research allowed and one hour as the limit, and asked that it not become a heavy task. So the three ranked candidates were taken in order, each as its own small step with its tests written and seen failing first, and the session stopped there. All three are in `ui/`; `core/` was not touched.

### Research, and what was probed here

One web search on how Qt reports a double-click on a button, then two probes on this machine, because the answer decides the whole design:

- A window system sends a double-click as four events: press, release, **`MouseButtonDblClick`**, release. `QAbstractButton` treats the third like a press, so `clicked` fires twice. This is the finding in §4.2.
- The usual advice for telling a click from a double-click is to delay the single click with a timer until the double-click interval has passed (the Python wiki's PyQt page and the Qt forum both give it). Rejected: Mute and Stop are privacy actions and must act at once, not 400 ms later.
- `QApplication.doubleClickInterval()` is 400 ms on this machine.
- Probe 1: `QTest.mouseDClick()` sends **only** the `MouseButtonDblClick` event, no press or release around it, and a button that gets it alone emits no click. A test that uses it by itself proves nothing about a double-click. The tests here send the four events one by one.
- Probe 2: two `QTest.mouseClick()` calls are stamped 500 ms apart by QTest, so they are not a double-click either.

### Step 1: a double-click counts as one click (§4.2 medium)

**The bug, reproduced first.** Five tests failed on the old code: a double-click on Mute ended un-muted, on Stop ended with a new meeting started, and with a real `Session` the microphone was open again in both cases.

**The fix.** `ClickGuard` in `ui/widgets.py` (30 lines), an event filter installed on a button. It drops the `MouseButtonDblClick` event, and it drops a left press that comes within the double-click interval of the last press it let through. It is put on three buttons in `ui/tabs.py`: Start/Stop Listening, Mute, and the screen-share toggle (the same bug: a double-click hid the notch and showed it again).

**Decisions and what they cost.**

| Decision | Chosen | Rejected | Cost |
| :--- | :--- | :--- | :--- |
| Where to stop the second click | An event filter on the button, so only real mouse events are judged | A time check inside `toggle_listening()` and `set_muted()` | None found. The handlers stay plain, and `click()` in code and the keyboard are unaffected, so the 746 existing tests did not change |
| When to act | On the first click, at once | Waiting out the interval to see if a second click comes | None for privacy; this is the reason for the design |
| Which clicks to drop | Every click of the burst after the first, whatever it would do | Only clicks that would turn capture on | A deliberate Stop within 400 ms of a Start is dropped. Accepted: nobody reads "Stop Listening" and reacts in 400 ms, and the other rule makes a double-click on Start begin and end a meeting every time |
| Two rules, not one | The event type **and** a clock | The event type alone | Qt reports the third click of a burst as a plain press, so the type alone lets a triple click through. The clock is `time.monotonic`, replaceable on the guard for tests |
| A dropped click | Does not restart the interval | Restarting it | With a restart, a button that bounces could never be clicked |

**Tests.** `tests/test_double_click.py`, 11. Proof that each rule is needed: with the event-type rule removed 7 fail, with the clock rule removed 3 fail, with the accepted time never recorded 3 fail; with the guard taken off the screen-share toggle its test fails.

### Step 2: a new meeting opens clean (§4.2 medium)

**The bug, reproduced first.** After a meeting with a cue, a $9k target, leverage, a rationale with a source name and a transcript line, Start Listening left all of it on screen under "● Listening", and Enter copied the old cue to the clipboard. Three tests failed, one with a real `Session`.

**The fix** (`ui/notch.py`, 11 lines). The four placeholder lines in `_attach_session()` became `_clear_live_view()`, which also puts the target back to the matrix's own target on the cue badge and on the pill. `start_listening()` calls it after the two refusals ("not set up", "still ending the last meeting") and **before** `session.start()`.

**Decisions.** The view is cleared when the next meeting starts, not when the last one stops, so the last advice stays readable for the wrap-up; it is the "Listening" badge over another client's content that is the harm. It is cleared before `start()` and not after, so nothing the new meeting says can be wiped by the reset; a test makes the session speak during `start()` and fails with the two lines swapped. The cost: if the microphone then fails to start, the old content is already gone. The deal form is not reset; that belongs to the open Save finding in §4.2 and was left alone.

**Tests.** `tests/test_new_meeting_clean.py`, 6.

### Step 3: a failed call stays visible (§4.1 medium)

**The bug.** `Session._report()` sends "error", the error, and at once "listening" again, because the microphone is still on. The only lasting sign was a toast in the expanded panel, gone after 3.2 seconds. With a bad key the pill pulsed green for the whole meeting.

**The fix** (`ui/notch.py`, 24 lines). An error that arrives while a meeting is under way sets `_call_failed`. While it is set and the state is "listening", the pill reads "Error" with a steady red dot (the pulse means "listening and working") and the status line reads "Listening, but the last call failed". The header badge and the footer still say "● Listening" and "● Mic: On": the microphone **is** on, and saying otherwise would be the opposite untruth. The flag is cleared by the next transcript or advice, by a mute or un-mute click, and by a new meeting.

**What is left open, and why it was not done.** A call that works but hears no words sends no event, so after one failure followed by silence the pill keeps "Error" until someone speaks. That errs on the safe side, but it is not exact. The exact fix needs a new event from `Session.step()` through `ui/bridge.py` and the test double, which is a change to `core/` and was more than this session's limit allowed. It is an open line under the finding in the checklist.

**Tests.** `tests/test_call_failure_visible.py`, 9, one with a real `Session` whose first call fails and second works. Four one-line removals (the flag never shown, never cleared by a mute click, set outside a meeting, not cleared by advice) each fail one test.

### Smoke check, and a process that outlived it

`main.py` was started for real on the offscreen platform with `ALFRED_DB_PATH` inside `.pytest_cache/tmp`, and quit with SIGINT: exit code 0. The first attempt to send the signal used `pkill -f 'python main.py'` and matched nothing, because the `.venv` interpreter re-executes as the framework's `Python` (capital P); the app ran on for about a minute until it was found with `pgrep`, checked to have this repo as its working folder, and interrupted by process id. The database file was removed afterwards.

### Status at the end of the session

- **Suite:** 772 passed, 0 failed, 0 skipped in about 7.4 seconds, offline (`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`), run after every change.
- **Code changed** (`git diff --numstat`): `ui/notch.py` +35 −6, `ui/widgets.py` +36 −2, `ui/tabs.py` +4 −1; three new test files, 26 tests.
- **Checklist totals:** 205 done and 169 open, of 374. §4.1 is at 4 of 22 fixed, §4.2 at 7 of 20. Two open lines were added: the silence case above, and a manual check of the double-click with a real mouse and trackpad.
- **Not committed:** everything in this entry and the setup entry below, on top of `686eb20`.
- **Not verified:** a real double-click on Windows or on a Mac display (the tests send Qt's own events on the offscreen platform), and everything in the standing list (Windows, a real microphone, Groq).
- **Nothing left running:** no background task, routine or agent; no ALFRED or pytest process.

## 2026-11-27 — New checkout set up (`alfred`), candidates for the next item (no code changed)

A setup session in a fresh checkout, `alfred` (origin `ashu-s1ngh/alfred`), with `main` at `686eb20` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and of the code, and a short list of what to do next.

- **What `686eb20` contains.** The seven entries below that end with "not committed": the closed-window fix (three steps), the session-state fix (three steps) and the second bug check with its five fixes (`git show --stat 686eb20`: `core/session.py`, `ui/notch.py`, `tests/test_close_ends_capture.py`, `tests/test_close_quits.py`, `tests/test_session_state_truth.py` and the three living files; 1,143 lines added, 46 removed). The checklist's status line, rows 16 to 22 of the timeline and Appendix A still said "not committed" and were corrected. Read against the code: `closeEvent` ends capture and quits in a `finally`, and `Session._report` takes `_state_lock`, as the entries say.
- **Dependency files.** `requirements.txt` (PyQt6 only), `requirements-dev.txt` (adds pytest and pytest-qt) and `pyproject.toml` (the same, plus the optional `ai`, `audio`, `hotkeys` and `live` extras, and the pytest settings). There is no `setup.py`. `requirements-dev.txt` was installed; the optional live-call packages were not, since no test needs them.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --isolated --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards): Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0, the same versions as the last three checkouts.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **746 passed, 0 failed, 0 skipped** in 7.6 seconds, offline. This matches the last recorded result.
- **Working rules restated by the owner.** The same four as before (concise offline tests with network, API and hardware calls mocked; `.venv` and `TMPDIR` inside the repo root; concise replies with no unsolicited offers; the three living files kept current in detail; any next step in its own named section at the end of a reply), with one made sharper: a large or multi-part task is never attempted in one turn. It is split into atomic subtasks in `TODO_CHECKLIST.md` and a turn completes only the immediate step.

### Candidates for the next item

No high finding is open. The ranking is the one the last setup session used: harm to the user first, then what can be finished offline. Privacy comes before data, and data before appearance. The owner chooses; nothing is started before that, and the chosen item is split into steps under its checklist line first.

| Rank | Candidate | Where | Why it is here | Can it be proven offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | A double-click on "Mute listening" or "Stop Listening" turns the microphone back on | §4.2 Medium; `toggle_listening` and `set_muted` in `ui/notch.py`, the mute button in `ui/tabs.py` | Privacy, and the easiest to hit by accident: the user believes capture is off while it is on. `toggle_listening` acts on whatever the state is at the second click | Yes, with two clicks through pytest-qt and the fake session |
| 2 | A new meeting opens showing the previous meeting's cue, target, leverage and transcript | §4.2 Medium; `start_listening` in `ui/notch.py` | Privacy between clients. Read in this session: `start_listening` calls `session.start()` and updates the state and the timer, and resets no label | Yes, with the fake session |
| 3 | A failing call is never shown while the notch is collapsed | §4.1 Medium; the pill in `ui/notch.py` | With a bad key or no network the pill shows a green "Listening" for the whole meeting while nothing is transcribed | Yes, with `fake_session.emit("error", …)` |
| 4 | The other open medium findings: a failed database write hiding the transcript (§4.1), every Save click writing another deal (§4.2), a model target on the pill unchecked (§4.1), a panel taller than the screen (§4.1) | §4.1, §4.2 | Data loss or something untrue on screen | Yes. The dropdown lists in screen shares (§4.1) need real Windows |
| 5 | The three missing guard tests (§3), and the decisions made and not built: the meeting title (§1.2), the system-font chain (§1.8), a way to quit (§1.1) | §1, §3 | Small, or already settled by the owner | Yes; fonts need a real display to judge |

### Status at the end of the session

- **Committed:** everything through the second bug check, as `686eb20`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md` (status line, working rules) and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (a ground rule, a line in the setup recipe, lesson 112).
- **Checklist totals:** unchanged, 202 done and 170 open, of 372.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).
- **Nothing left running:** no background task, routine or agent.

## 2026-11-27 — Second bug check: the two fixes reviewed, the rest hunted (checklist §4.2)

The owner asked for any promised work to be finished first and otherwise for a check for bugs. Nothing was promised and unfinished, so this entry is the check.

### How it was done

- **Two read-only agents in parallel**, the first two of this session (the cap is two at once and four in all). Each was told to stay inside the repo root, to change no tracked file, to prove every finding with a throwaway probe, to write its findings to a file under `.pytest_cache/tmp/` and to reply in at most three points.
  - **The reviewer** read `git diff 7edb4a5 -- core/session.py ui/notch.py` and the three new test files, with the intent of each fix written out for it. Besides looking for defects it tested the tests: in a scratch copy of the source under `.pytest_cache/tmp/` it changed one line of a fix at a time and ran the suite, to see whether any test noticed.
  - **The hunter** read everything else in `main.py`, `core/` and `ui/` in full, with this checklist's open items as the list of what not to report.
- **The lead** probed the two fixes itself while the agents ran (a failed un-mute followed by Stop and Start, a threaded meeting through a failed un-mute and a retry, a session with no audio source, a microphone that fails at Start, a close during an animation, a close whose clean-up raises), changed no source file until both agents had finished, and then re-ran a sample of the hunter's findings: the double-click on Mute, the stale content in a second meeting, the duplicate deal, `18.500`, the target `"18,5"` and the cue `true`. All agreed with the report. Every finding about the two fixes was turned into a test before it was fixed.
- **Two slips by the hunter against the rules**, reported by the agent itself, neither of which changed anything: one probe script was edited with the system `python3` instead of the repo's `.venv`, and one start-up probe passed `ALFRED_DB_PATH=/dev/null`, a path outside the repo (SQLite refused it; nothing was created). The next agent prompt should name both.
- **Limits.** Offscreen, macOS, Python 3.15.2, the suite's fakes. Two readers and a sample are not a proof.

### What was found: 20 items

| # | Where | Severity | Finding | Evidence | Now |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | the fixes | Medium (tests) | Nothing tested the `_audio_on` flag | Six one-line changes left 734 tests green; two showed "listening" over a closed, muted microphone | Fixed: 5 tests |
| 2 | the fixes | Low (tests) | The click-during-a-report test made its click after the state was chosen | A version choosing the state before the lock passed it and showed `state='listening' mic_open=False` | Fixed: the click is made where the state is chosen |
| 3 | the fixes | Low | After a failed un-mute, Stop and Start begins a muted meeting with no message | `start_listening()=True state='muted' badge='● Muted' mic_open=False` | Open |
| 4 | the fixes | Low | A clean-up that raises in `closeEvent` leaves the session listening | `window visible=False session state='listening' mic_open=True quit calls=0` | Fixed: `finally` |
| 5 | the fixes | Low | On quit the database can close before the stop helper has ended the meeting | Limits scaled down 50 times, a device taking 0.5 s to close: `ended_at set=False errors=['ProgrammingError']` | Open |
| 6 | the fixes | Low | A meeting started in the middle of an old failure's report is still shown "Error" | Forced interleaving: `states=['listening', 'error', 'listening'] errors=['TimeoutError']` | Fixed: the report is one locked action |
| 7 | the fixes | Low | A device that fails to close is shown as "Muted" or "Stopped" | `after Mute: state='muted' mic_open=True` | Open (not new) |
| 8 | the fixes | Low (tests) | The close tests closed only a listening window; the subprocess script's text replacement was unchecked | A `closeEvent` that ended capture only when "listening" passed everything | Fixed: two more states, one assert |
| 9 | rest | Medium | A double-click on Mute or Stop Listening turns the microphone back on | `double-click on Mute: muted False, mic open True`; Stop button disabled for 5 ms | Open |
| 10 | rest | Medium | A new meeting shows the previous meeting's cue, target and transcript | Meeting 2, nothing said: `cue='Hold at $9,000 for Acme.'` | Open |
| 11 | rest | Medium | Every Save click writes another deal | One double-click: two rows; pipeline `count 3, total 52500` for one deal | Open |
| 12 | rest | Low | A busy database freezes the window 5 seconds per click | `Save click blocked the GUI thread for 5.4s`; badge still "Deals DB Connected" | Open |
| 13 | rest | Low | Closing the terminal or `kill` leaves the meeting open | `SIGTERM -> status 143, ended False`; `SIGHUP -> 129, ended False` | Open |
| 14 | rest | Low | Amounts with a dot or comma are misread | `'18.500' -> 19`, target `"18,5" -> 185` | Open |
| 15 | rest | Low | JSON `true`, `false`, "null" shown as advice | `cue='True'`, `dir='null'` | Open |
| 16 | rest | Low | "High" beside "No leverage signal yet." | `badge: High, text: No leverage signal yet.` | Open |
| 17 | rest | Low | Pasted line breaks stored in the deal name | `stored: 'Acme\nCorp\tLtd\r\nline3'` | Open |
| 18 | rest | Low | A typed deal value is replaced without notice | `$20,000` becomes `$17,500` after ticking a lever | Open |
| 19 | rest | Low | "Log Deal to CRM & Pipeline" logs no deal | `deals rows: 3` before and after | Open |
| 20 | rest | Low | A misspelt `GROQ_API_KEY` in `.env` gives no warning | `groq_api_key=...`: key None, nothing logged | Open |

The reviewer's word on the fixes as a whole: no high finding; 4,000 random walks of 12 operations with one caller thread and 400 walks with a live worker and failing calls ended with the state, the microphone and the threads agreeing every time.

### What was fixed, and why only that

Findings 1, 2, 4, 6 and 8 are flaws in work done earlier today, so they are part of finishing that work. The other 15 are either the owner's call (3, 5, 7 change behaviour) or bugs that were there before today (9 to 20); they are in checklist §4.2 for the owner to pick from, one at a time.

**Finding 4, `closeEvent` (`ui/notch.py`).** `shutdown()` and the base class's `closeEvent` now sit in a `try`, and `_end_capture()` and `QApplication.quit()` in its `finally`. The exception is not swallowed: it still reaches the unhandled-error hook. Test first: a hotkey double whose `unregister_all()` raises; before the change the session's calls were `[]`.

**Finding 6, `Session._report` (`core/session.py`).** The whole report is now one action under `_state_lock`. Inside it, "is this call from an earlier meeting" and "is a meeting running" are read together under `_lock`; the "error" state is set only if a meeting was running; and the state is put back only if it still is (a subscriber may stop the session from its error callback). `stop()` needs the same lock to end a meeting, so neither a stop nor the start after it can land in the middle. `_set_state()` lost its `while_running` argument, which only `_report()` used.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How much of the report to lock | All of it, including the `error` callbacks | Only the state changes, as in step 3 | Error subscribers now run with the state lock held, as state subscribers always have. A subscriber that blocked on another thread waiting for a state change would deadlock; none does (the window's subscriber only emits a queued Qt signal). In return there is one rule instead of two locked islands with a gap between them. |
| A failure after Stop when a new meeting starts mid-report | No state change; the `error` event is still sent | Drop it | That event is the open §4 item about the toast after Stop; kept as it is so one change does one thing. |

**Findings 1, 2 and 8, the tests.** Nine tests added in `tests/test_session_state_truth.py` (7 to 16) and three in `tests/test_close_ends_capture.py` (4 to 7), plus one assert in `tests/test_close_quits.py`. Each was checked against the change it is meant to catch, by loading `core/session.py` with one line altered into a throwaway run of the suite:

| One-line change | Test that now fails |
| :--- | :--- |
| `_stop_audio` no longer clears `_audio_on` | a call that fails after a mute ends "muted" |
| `_start_audio` sets `_audio_on` although `start()` raised | the same, with a failed un-mute |
| `_capturing()` ignores `_audio_on` | a microphone that failed at start is never read |
| `_resting_state()` inferred from the mute flag | the three-row rule |
| `start()` sets `_audio_on` on a muted start | the flag compared with the microphone after each of six steps |
| the report not under the state lock | the click-during-a-report test |
| no check for an earlier meeting | the previous-meeting test |
| the state put back although a subscriber stopped the session | the subscriber test |
| "error" set although no meeting was running | the meeting-started-mid-report test |

The fifth row survived the first round of new tests; running the mutants, and not assuming, is what showed it.

### Status at the end of the session

- **Suite:** 746 passed, three runs (about 7 seconds on a quiet machine; 14 seconds during this session, with the machine's load average at 28 from other work). `main.py` started for real and quit with Ctrl+C: exit code 0.
- **Checklist totals:** 202 done and 170 open, of 372 (20 new lines in §4.2: 5 done, 15 open).
- **Code changed in this entry:** `core/session.py` (`_report`, `_set_state`), `ui/notch.py` (`closeEvent`), three test files. Since `7edb4a5` (`git diff --numstat`): `core/session.py` +48 −21, `ui/notch.py` +18 −2.
- **Not committed:** all of today's work in this checkout.
- **The agents' findings files** under `.pytest_cache/tmp/` were deleted after this entry and §4.2 were written; these two are the record.
- **Nothing left running** (checked at the owner's request at the end of the session): no background task or monitor, no scheduled routine in this chat or in the account, both agents finished, and no ALFRED or pytest process alive. None was ever created in this session apart from the two agents, so there was nothing to stop or delete.

## 2026-11-27 — A click during a failure keeps the last word (checklist §4.1 medium, step 3 of 3)

The third case, the one the scan could show only "with a forced interleaving": "muted" on screen while the microphone is live.

### How it happens

After a failed call, `_report()` put the state back in two moves: work out which state (`_resting_state()`), then set it (`_set_state()`, which takes the state lock). Between the two there was no lock. The worker thread makes the report; the GUI thread handles the mute button. If the click lands in the gap, the click runs to its end, microphone and state both, and then the worker sets the state it worked out *before* the click.

The gap is a few microseconds wide, so it was forced open in a test: `session._set_state` is wrapped so that, on the report's restoring call, a second thread makes the click and is given 0.1 seconds to finish before the real call goes on.

| The call failed while | The click | Before the fix | Truth |
| :--- | :--- | :--- | :--- |
| muted (the user muted during the call) | un-mute | state "muted", microphone open | "listening" |
| listening | mute | state "listening", microphone closed | "muted" |

The first row is the one the scan reported and the worse one: the user is told nothing is captured while it is. The second was found by running the same test the other way round.

### The fix (`core/session.py`, one `with` and a comment)

The two moves are made under `_state_lock`: `with self._state_lock: self._set_state(self._resting_state(), while_running=True)`. The lock is re-entrant, so `_set_state()` taking it again is fine.

Why that is enough, without also locking the mute button's side: `set_muted()` changes the microphone first and sets its own state last. So against the report's now indivisible "read and set", a click is either wholly earlier (the report reads the microphone the click left, and sets the true state) or its final `_set_state()` comes later (and overwrites the report with the true state). Every order of the remaining steps was written out:

| The report's read-and-set happens | The report sets | Then | Final state |
| :--- | :--- | :--- | :--- |
| before an un-mute starts the device | muted | the un-mute sets listening | listening, open |
| after the device started, before the un-mute sets its state | listening | the un-mute sets listening (no change) | listening, open |
| before a mute stops the device | listening (true at that instant) | the mute sets muted | muted, closed |
| after the device stopped, before the mute sets its state | muted | the mute sets muted (no change) | muted, closed |
| around a Stop | nothing after Stop (`while_running`); `stop()` clears "running" under the same lock | stopping, stopped | stopped |

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| What to lock | Only the report's read-and-set | The whole of `set_muted()` and `_report()` under one lock | A wider lock would hold the state lock while a device starts or stops, which can be slow, and every state change on other threads would wait for it. The narrow lock needs the argument in the table above to be right; it is written into the code as a comment. |
| How to test a gap of microseconds | Force it: wrap the private `_set_state` and make the click from a second thread at the exact spot | Run it many times and hope | The test knows about a private method and will need care if `_report()` is reshaped. In return it fails every time without the fix, and passes every time with it (15 runs of the file in a row). |

### Tests

One parametrized function in `tests/test_session_state_truth.py`, two cases (the two rows of the first table). It asserts that the click's mute flag, the microphone and the state all agree afterwards.

- **Fail-first check:** both cases failed before the `with` was added: `'muted' == 'listening'` and `'listening' == 'muted'`.
- **Suite:** 734 passed in about 7 seconds, three runs; the new file 15 more times, always 7 passed. `main.py` started for real and quit with Ctrl+C: exit code 0.

### What the three steps add up to

`core/session.py`: 37 lines added, 13 removed. The rule the finding asked for is now true in each part: the state after a failure comes **from the real microphone** (step 1), **only for the meeting the call belongs to** (step 2), **under the state lock** (step 3).

Noticed on the way and not fixed, each now an open item:

- a call that fails after Stop, with no new meeting begun, still shows a "Session error" toast (§4, already listed);
- `start()`, `stop()` and `set_muted()` are safe only with one calling thread (§2.5, new; by reading). All three are called from the GUI thread today.

### Status at the end of the session

- **Checklist totals:** 197 done and 155 open, of 352 (the finding ticked; one new open item). 3 of the scan's 22 findings are fixed; 19 are open, 5 medium and 14 low.
- **Suite:** 734 tests in 20 files.
- **Not committed:** `core/session.py`, `ui/notch.py`, `tests/test_close_ends_capture.py`, `tests/test_close_quits.py`, `tests/test_session_state_truth.py` and the three living files, on top of `7edb4a5`.
- **Not verified:** a real device that refuses to start or dies mid-meeting, and everything listed before (Windows, a real display, a microphone, Groq).

## 2026-11-27 — An old meeting's failure stays with the old meeting (checklist §4.1 medium, step 2 of 3)

The second case of the session-state finding: a call left over from the previous meeting puts the new one in "error".

### How it happens

Stop gives the worker 5 seconds to finish (`JOIN_TIMEOUT_SECONDS`). A network call can hang for 30 before it times out. So the user can press Stop, wait for "Stopped", press Start Listening for the next meeting, and only then does the first meeting's call fail. Its `except` in `step()` called `_report()`, and `_report()` asked one question, "is a meeting running?". One was: the new one.

Reproduced with a transcriber that hangs until released and then raises `TimeoutError`:

- new meeting listening: its states were `['listening', 'error', 'listening']` and it received one error (one "Session error" toast for a call it never made);
- new meeting muted: `['muted', 'error', 'muted']` and one error.

The state does come back, so this case is a false alarm and a flicker of the badge, not a lasting lie. It is still wrong, and step 3's case builds on the same code.

### The fix (`core/session.py`, 7 lines)

`step()` already remembers the stop event of the meeting it started in (`run = self._stop`; `start()` makes a new event for every meeting), and uses it to drop a transcript or advice that arrives late. It now hands the same `run` to `_report()`, and `_report()` returns at once, with a log line, when `run is not self._stop`.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to tell an old call from a current one | The stop event the call started under | The meeting id, or a counter | The event is already the mark of a run for results; one mark for results and failures. No cost found. |
| What to do with the old failure | Log it at INFO with the exception's type only, and drop it | Send it as an `error` event anyway | The user is not told that the last meeting's final chunk was lost. That chunk was already discarded by Stop, so there is nothing they could do with the news. The type only, because an exception message is provider text. |
| How far to go | Only a failure from an *earlier* meeting | Also drop a failure that arrives after Stop when no new meeting has begun | The wider change was written first and one existing test failed: `test_a_call_that_fails_while_stopping_does_not_show_an_error_state` expects that `error` event. That behaviour is its own open item (§4, "A call that fails after Stop still shows a Session error toast"), so it was put back and left for that item. Cost: the toast after Stop is still there. |

`_report()` is also called by `_start_audio()` when the device will not start. That call passes no `run`: it is made by the current meeting by definition.

### Tests

Two more in `tests/test_session_state_truth.py`, sharing a helper that stops a meeting while its call hangs and returns a `fail_now()` to let it time out:

1. a new listening meeting: state "listening", the only state event is its own "listening", no error; the log has `TimeoutError` and not the message;
2. a new muted meeting: state "muted", no error.

- **Fail-first check:** both fail with step 2 taken out (done by wrapping `_report` so that it ignores `run`, which leaves step 1 in place).
- **Suite:** 732 passed in about 7 seconds, three runs.

### Status at the end of the step

- **Checklist totals:** unchanged, 196 done and 155 open, of 351 (a nested step ticked; the tests joined an existing done line).
- **Not committed:** as before, plus this step.
- **Still wrong:** step 3's case.

## 2026-11-27 — A failed un-mute tells the truth (checklist §4.1 medium, step 1 of 3)

With both high findings closed the owner picked the next most harmful one: after a failed call the session can show a microphone state that is not true. The scan had reproduced three cases, so the item was split into three steps, one per case, written into the checklist before any code. This entry is step 1. No agent was used.

| Step | Case | State |
| :--- | :--- | :--- |
| 1 | A failed un-mute ends up shown as "listening" with the microphone closed | Done in this entry |
| 2 | A call left over from the previous meeting puts the new meeting in "error" | Open |
| 3 | With a forced interleaving, "muted" is shown while the microphone is live | Open |

### The bug, reproduced first

A microphone double that knows whether it is open (`FlakyMic`, with a switch that makes `start()` raise), a running meeting, mute, then un-mute with the device refusing to start. Before the fix:

```
after failed un-mute:   state error      muted False   mic.open False
after one worker step:  state listening  mic.open False   reads of closed mic 1   errors 2
states ['listening', 'muted', 'error', 'listening']
second un-mute:         state listening  mic.open False
```

Three things are wrong in those four lines. The session says "listening" (green, pulsing dot) with the microphone closed. The worker keeps reading a closed device, one failure and one toast per second. And a second un-mute does nothing, so the user cannot recover without muting again first.

### The cause

Two assumptions in `core/session.py`:

1. `set_muted(False)` cleared `_muted` first and started the audio source second. When the start failed, the session was "not muted" with no microphone. `_capturing()` looked only at `_muted`, so the worker carried on, and the next `set_muted(False)` returned early because the flag already said un-muted.
2. After any failed call, `_report()` put the state back with `"muted" if self._muted else "listening"`. It inferred the microphone from the mute flag. Assumption 1 had just made that flag wrong.

### The fix (`core/session.py`, 26 lines added, 11 removed)

- **`_audio_on`**: one flag for "the source was started and not stopped since". `_start_audio()` sets it after a successful start, `_stop_audio()` clears it before it stops the device.
- **`_capturing()`** also requires `_audio_on`, so the worker never reads a source that is not open.
- **`set_muted(False)`** on a running meeting clears `_muted` only after the source has started. If it does not start, the session stays muted, the state is "error", and calling it again tries again.
- **`_resting_state()`**: what `_report()` returns to after a failure. "listening" only if `_audio_on`; otherwise "muted" if muted; otherwise it stays "error".

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How the session knows the microphone is open | Its own flag, set and cleared where it starts and stops the source | Ask the audio source (`audio.is_open`) | The `AudioSource` interface has only `start`, `read_chunk` and `stop`; adding a method would touch the real source, the fakes and every double. Cost: the flag records what the session asked for, so a device that dies by itself (unplugged) still reads as open until a read fails. That is the open item "Device discovery, selection and disconnect handling" (§2.2). |
| What a failed un-mute leaves behind | Still muted, state "error" | Un-muted with state "error" (as before), or back to "muted" with only a toast | "Error" on the badge says something went wrong; the mute flag staying on keeps the Privacy tab's button on "Resume listening", so the same click retries. Cost: the mute flag is kept across meetings, so stopping after a failed un-mute and starting again begins the next meeting muted. It is shown as muted and one click resumes it. |
| Where to stop the worker reading a closed device | In `_capturing()` | In the worker loop | `_capturing()` is the one question "may audio be processed now", asked before a read and again after the slow call. No cost found. |
| When `_audio_on` is cleared | Before `audio.stop()` | After it | If `stop()` raises, the session must not go on reading. Cost: if a device refuses to close, the flag says closed while the device may still be open; the session reads nothing from it and the failure is sent as an `error` event, as before. |

With no audio source at all (no key configured) `_start_audio()` still sets the flag, so such a session keeps reporting "listening" for a running meeting as it did before; `_capturing()` is false there anyway because there is no source.

### Tests

`tests/test_session_state_truth.py`, 3 tests:

1. a failed un-mute, then three worker steps: the state is "error" and was never "listening" again, the session is still muted, one error was sent, and the closed device was read 0 times;
2. a failed un-mute, then a second one with the device working: the microphone is open, the session is not muted, the state goes "error" then "listening";
3. in the window with a real `Session`: mute, a failed un-mute (badge `● Error`, button still "Resume listening", microphone closed), then a click that works (badge `● Listening`, button "Mute listening", microphone open).

- **Fail-first check:** all 3 failed before the change, with the output above.
- **Suite:** 730 passed in about 7 seconds, four runs. No existing test had to change.
- **Not tested:** a real device that refuses to start. The double raises from `start()`; what `sounddevice` does when a microphone is taken by another application has not been seen.

### Status at the end of the step

- **Checklist totals:** 196 done and 155 open, of 351 (one done line for the new tests; the finding stays open until step 3).
- **Not committed:** `core/session.py`, `ui/notch.py`, three new test files and the three living files, on top of `7edb4a5`.
- **Still wrong:** the two other cases of this finding (steps 2 and 3).

## 2026-11-27 — A close that comes from the operating system (checklist §4.1, step 3 of 3)

Step 3 was written as a manual check: does Alt+F4 on Windows, or Quit from the macOS Dock, reach `closeEvent`? It cannot be done here. This machine's sessions have no display, and there is no Windows. So the step was cut once more, into what a test can show and what only a person at the keyboard can.

### What a test can show

Steps 1 and 2 were tested with `window.close()`, which is the window's own code asking. A request from outside arrives another way: the platform plugin hands Qt a close event for the native window, or a quit request for the whole application. Both can be sent by hand on the offscreen platform. A probe first, on a window with a fake session and `QApplication.quit` replaced by a counter:

```
close event to QWindow:  ['stop']  visible False  quits 1
QWindow.close():         ['stop']  visible False  quits 2
Quit event to app:       ['stop']  visible False  quits 3
```

All three end in `closeEvent`, so the fix covers them with no change to the code. The probe became one parametrized test, `test_a_close_from_the_window_system_stops_the_session_and_quits`, with three cases:

| Case | What it stands for | How it is sent |
| :--- | :--- | :--- |
| A close event to the native window | Alt+F4 on Windows, a window manager's Close | `QApplication.sendEvent(window.windowHandle(), QCloseEvent())` |
| The native window closed | The same, through `QWindow` | `window.windowHandle().close()` |
| A quit request to the application | The macOS Dock's Quit and `⌘Q`, a session ending | `QApplication.sendEvent(app, QEvent(QEvent.Type.Quit))`; Qt closes the windows before it quits |

Which system sends which request is from reading about Qt's platform plugins, not from seeing it; the right-hand column is what was run.

- **Fail-first check:** with the fix taken out by a reverse patch, all three cases fail.
- **Suite:** 727 passed in 6.5 seconds, twice.
- **No code changed** in `ui/` or `core/` in this step.

### What only a person can show

Whether Windows offers Alt+F4 to a frameless `Tool` window at all, and whether the Dock's Quit reaches a Python process started from a terminal. If either sends nothing, the notch simply stays on screen, which is safe: the user can still press Stop Listening. The check is written out step by step as an open item in checklist §3 (start, Start Listening, the key, then four things to look for: window gone, prompt back with exit code 0, no process left, `ended_at` filled).

*Added later the same day:* the owner asked what was left for them and whether any promised work was unfinished. None was: steps 1 to 3 are done, and this manual check is the only thing left of the item. One more route to doing the Mac half without the owner was tried, driving the owner's own screen through the computer-use tool, and it is closed too: no device is connected to it. The checklist item gained two practical lines (the button is disabled without a key, and a start command that keeps the database inside the repo).

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to finish a step that needs hardware nobody here has | Test the nearest thing that can be run, and write the rest as a manual item with exact steps | Tick it on the strength of the tests, or leave the whole step open | The nested step is ticked "as far as it can be" and a new open item says what is unproven. One more open line in the totals, and an honest one. |
| Where the new tests live | In `tests/test_close_quits.py`, as cases of one function | A new file | None; they share its `order` fixture. |

### Status at the end of the session

- **The closed-window finding is closed:** a close ends the meeting and quits, from the window's own code and from the three outside routes a test can reach.
- **Checklist totals:** 195 done and 155 open, of 350 (one new open manual check). 2 of the scan's 22 findings are fixed; the 20 open ones are 6 medium and 14 low.
- **Suite:** 727 tests in 19 files.
- **Not committed:** `ui/notch.py` (13 lines), `tests/test_close_ends_capture.py`, `tests/test_close_quits.py` and the three living files, on top of `7edb4a5`.
- **Not verified:** the manual check above, and everything listed before it (Windows, a real display, a microphone, Groq).

## 2026-11-27 — Closing the window quits ALFRED (checklist §4.1, step 2 of 3)

The owner read the report of step 1, which said what was still wrong (a process left alive with no window), and asked for that to be fixed and the remaining steps done, one at a time, with these files kept current. This entry is step 2. No agent was used.

### Probed before writing the code

`QApplication.quit()` from inside a close event raised four questions. A throwaway script (a frameless `Tool` window whose `closeEvent` calls `quit()`, offscreen, Qt 6.12.1) answered them:

```
1 nested loop after quit-with-no-loop: 0   timer ran True
1 app.exec after quit-with-no-loop:    0   ran for 0.15s
2 exec ended by close:                 0   after 0.05s   closes 1
2 second close:                            closes 1
3 exec ended by quit:                  0   after 0.05s   closes 1
4 exec with refusing window:           7   after 0.60s   closes 1
```

| # | Question | Answer |
| :--- | :--- | :--- |
| 1 | pytest-qt closes every window after a test, when no event loop runs. Does that `quit()` end the next loop early? | No. A later `QEventLoop` and a later `app.exec()` both ran their full time. |
| 2 | Does a close end `app.exec()`, and does the `notch.close()` in `run_app()`'s `finally` then run `closeEvent` a second time? | The loop ended 50 ms later with code 0. The second `close()` on the already closed window delivered no close event at all. |
| 3 | `app.quit()` in Qt 6 closes the windows first, so the window's `closeEvent` calls `quit()` inside a quit. Harmful? | No: one close event, exit code 0. |
| 4 | What if `closeEvent` refuses the close? | `app.quit()` is cancelled: the loop ran until a second timer forced `exit(7)`. Ctrl+C goes through `app.quit()`, so a refusing window would make Ctrl+C do nothing. |

Row 2 corrected two sentences in the step 1 entry below (see the note there).

### The fix (`ui/notch.py`, one call and a two-line comment)

`closeEvent` now ends with `QApplication.quit()`, after `shutdown()`, the base class and `_end_capture()`. From there the existing path does the rest: `app.exec()` returns in `run_app()`, its `finally` restores the hook and the signal handler, `main()`'s `finally` calls the waiting `session.stop()`, which joins the stop that `_end_capture()` started, and the `with` block closes the database.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to end the app on a close | `QApplication.quit()` in `closeEvent` | `setQuitOnLastWindowClosed` with the `WA_QuitOnClose` attribute set on the window | The attribute route depends on Qt counting a `Tool` window, which is the thing that failed; an explicit call is one line and is the same call Ctrl+C makes, so there is one quit path to reason about. Cost: every `close()` of the notch now asks the whole application to quit, so the window can never be closed and reopened inside one run. Nothing does that today. |
| Quit at once, or ask first when a meeting is running | Quit at once | A confirmation | The open item §1.1 "Add a way to quit the app" says quitting during a meeting should ask first. That belongs to a quit control the user presses. A close request has no good place for a question: refusing it cancels `quit()` (row 4). Cost: a stray close ends the meeting without asking. |
| Stop before quit, or quit before stop | Stop, then quit | The other order | With `app.exec()` running, `quit()` only marks the loop to end, so either order would work in the app. Stopping first means the microphone is released even if something later in the close raises. |
| The preview | Same code | A separate branch | `python ui/notch.py` runs `run_app()` with no session; `_end_capture()` returns at once and `quit()` ends it. No cost. |

### Tests

`tests/test_close_quits.py`, 5 tests. The in-process ones replace `QApplication.quit` with a recorder, so the order of calls can be read and the test process is left alone.

1. a close on a window with a session records `["stop", "quit"]`, in that order;
2. a close on the preview window records `["quit"]`;
3. `run_app()` returns 0 when its window is closed from a timer; a 3-second safety timer never fires;
4. a close with the real `quit()` and no loop running does not end the next `QEventLoop` (probe row 1, kept as a test because the whole suite depends on it);
5. the real `main.py` in a subprocess, with a fake audio source: Start Listening, a close 100 ms later, then exit code 0, no traceback, and one meeting row with `ended_at` filled. The script is the existing Ctrl+C script with the signal swapped for `notch.close`.

- **Fail-first check:** 4 of the 5 failed before the change. Test 5 failed by timing out after 20 seconds: the process never exited, which is the bug itself. Test 4 is a guard and passed both times.
- **Suite:** 724 passed in 6.5 seconds, three runs. `main.py` and `ui/notch.py` were started for real and quit with Ctrl+C: exit code 0 both.
- **Not tested:** the same as step 1, the operating system's own close request (step 3).

### Status at the end of the step

- **Checklist totals:** 195 done and 154 open, of 349 (the finding ticked, and one done line for the new tests). 2 of the scan's 22 findings are fixed; no high one is open.
- **Not committed:** `ui/notch.py`, `tests/test_close_ends_capture.py`, `tests/test_close_quits.py` and the three living files, on top of `7edb4a5`.
- **Open from this item:** step 3.

## 2026-11-27 — Closing the window ends capture (checklist §4.1, step 1 of 3)

The owner picked the first candidate from the entry below, the closed window that keeps listening, and added a rule for it: if the item is long, split it into steps in the checklist, do one, and leave the rest for later. It was split into three and only step 1 was done. No agent was used.

### The split

| Step | What it does | State |
| :--- | :--- | :--- |
| 1 | A close request ends capture: the microphone is released and the meeting row is ended | Done in this entry |
| 2 | A close request also quits the application, in `main.py` and in the preview, with a real start, close and exit in a subprocess | Open |
| 3 | Manual check that the operating system's own close request (Alt+F4, the Dock's Quit) reaches `closeEvent` | Open, needs real Windows and a real display |

The cut is between harm and tidiness. The harm in the finding is a microphone that stays open with nothing on screen to stop it; step 1 removes that by itself. What step 1 leaves is a process with no window that does nothing until Ctrl+C, which is untidy but captures nothing. Quitting touches more (`QApplication.quit()` from inside a close, the close that `run_app()` itself makes on the way out, the preview), so it gets its own step and its own tests.

### The bug, reproduced first

The three new tests were written and run before the code was touched. With the old `closeEvent`:

- a `FakeSession` in the "listening" state had `calls == []` after `window.close()`;
- a real `Session` over a recording audio source stayed "listening", with 0 audio stops and `ended_at` empty in the database, and the suite's own guard reported its worker thread as leaked;
- nothing was logged when the session could not be stopped, because nothing tried.

### The cause

`closeEvent` called `shutdown()`, and `shutdown()` cleans up the window only: timers, the animation, the screen signals, the pulse, the bridge and the hotkeys. The session is stopped in one other place, `main()`'s `finally` after `run_app()` returns, and `run_app()` returns only when the event loop ends. A `Tool` window does not end the loop when it closes, so a close reached neither place.

### The fix (`ui/notch.py`, 10 lines)

`NotchWindow._end_capture()` calls `session.stop(wait=False)` when a session is attached, and logs an exception instead of raising it. `closeEvent` now runs `shutdown()`, the base class's `closeEvent`, then `_end_capture()`.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Refuse the close, or end the meeting | End the meeting | `event.ignore()` and keep the window | The checklist offered both. A refused close leaves the user with a window they asked to be rid of, and `run_app()` closes the window itself on the way out, so a refusal would have to tell those apart. Cost: a meeting ended by a stray close cannot be resumed; Start Listening would begin a new one, and after step 1 there is no window to press it in. |
| Where to stop the session | In `closeEvent` | In `shutdown()` | `shutdown()` also runs on `aboutToQuit`, where `main()` already stops the session with the waiting form. Keeping it in `closeEvent` leaves `shutdown()` as "clean up the window" and nothing else. Cost: two places stop the session (the close, and `main()` after the loop), which the next row makes harmless. |
| Wait for the stop or not | `stop(wait=False)` | `stop()` | The waiting form can hold the GUI thread for up to 5 seconds while a Groq call is in flight. Without waiting, the microphone is released and the meeting row ended on the `alfred-session-stop` helper thread. Cost: on a quit during a meeting (Ctrl+C), `app.quit()` closes the window, so the stop now starts on the helper thread and `main()`'s waiting `stop()` joins it, where before `main()` did the work itself. The existing test `test_ctrl_c_while_listening_quits_cleanly_and_ends_the_meeting` covers that path and still passes. |
| A session that fails to stop | Log it and let the close go on | Show a toast, or refuse the close | The window is on its way out, so a toast would not be seen. Cost: the failure is visible only in the log, and logging is still not configured (§2.1), so it reaches stderr through Python's last-resort handler. |
| Order inside `closeEvent` | `shutdown()` first, then the stop | Stop first | `shutdown()` stops the bridge, so the "stopping" and "stopped" events from the session are not drawn into a window that is closing. No cost found. |

A second close does no harm. Qt delivers no close event for the `close()` that `run_app()` makes on a window that is already closed (measured in step 2's probe), and if `stop(wait=False)` were called again it would be a no-op on a real `Session`: nothing is running, so no thread is started and no state is emitted.

*Corrected the same day, after step 2's probe:* this paragraph and the "Wait for the stop or not" row first said that `run_app()`'s final `close()` runs `closeEvent` again. It does not; on Ctrl+C the close event comes from `app.quit()` closing the windows.

### Tests

`tests/test_close_ends_capture.py`, 4 tests, all offline with the suite's fakes:

1. a close stops a listening `FakeSession` once, with `wait=False`, and the window is hidden;
2. with a real `Session`, a recording audio source and a real database, a close after Start Listening leaves the state "stopping" or "stopped", reaches "stopped", stops the audio source and fills `ended_at`;
3. a `stop()` that raises `RuntimeError` does not stop the close, and the error is logged;
4. the preview window, which has no session, closes as before.

- **Fail-first check:** 3 of the 4 failed before the change (the fourth is a guard for the no-session path and passed both times).
- **Suite:** 719 passed in 6.1 seconds, three runs. `main.py` was started for real with a database inside the repo and quit with Ctrl+C: exit code 0.
- **Not tested:** the operating system's own close request. `window.close()` in a test sends the same `QCloseEvent`, but that Alt+F4 or the Dock delivers one to a frameless `Tool` window is still "by reading" (step 3).

### Status at the end of the session

- **Checklist totals:** 193 done and 155 open, of 348 (one done line for the new tests; the finding itself stays open until step 2, and the nested step lines are not counted).
- **Not committed:** `ui/notch.py`, `tests/test_close_ends_capture.py` and the three living files, on top of `7edb4a5`.
- **Still wrong:** after a close the process is alive with no window until Ctrl+C. It captures nothing.

## 2026-11-27 — New checkout set up, candidates for the next item (no code changed)

A setup session in a fresh checkout, `a.l.f.r.e.d-try`, with `main` at `7edb4a5` and a clean working tree. No code file was edited; the owner asked for the environment, a reading of the three living files and a list of what could be worked on next.

- **What `7edb4a5` contains.** The three entries below, which each end with "not committed": the notch following screen changes, the record of the scan and the panel-sizing fix (`git diff --stat 84cb282 7edb4a5`: `ui/notch.py` +45, `ui/widgets.py` +4, `tests/test_screen_changes.py`, `tests/test_panel_sizing.py` and the three living files). The checklist's status line, rows 12 to 14 of the timeline and Appendix A still said `84cb282` plus a working tree, and were corrected.
- **Environment.** A new `.venv` in the repo root with the walkthrough's recipe (`python3 -m venv`, `pip --no-cache-dir`, `TMPDIR` in a `.venv-tmp` folder inside the repo, deleted afterwards), this time with pip's `--isolated` as well, so pip reads no per-user configuration: Python 3.15.2, PyQt6 6.12.1, pytest 9.2.0, pytest-qt 4.5.0.
- **Baseline.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`: **715 passed, 0 failed, 0 skipped** in 6.2 seconds, offline.
- **Working rules restated by the owner.** Concise offline pytest tests with network and audio mocked; `TMPDIR` and everything else inside the repo root; concise replies with no unsolicited offers; the three living files kept current in detail; and any next step a reply mentions in its own named section at the end.

### Candidates for the next item

Earlier setup sessions took the first unchecked item from the top that could be proven offline. With the scan's findings in §4.1 that order no longer fits: a defect that harms the user comes before a feature, so the candidates are ranked by harm first and by what can be finished offline second. The owner chooses; nothing is started before that.

| Rank | Candidate | Where | Why it is here | Can it be proven offline |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Closing the window leaves ALFRED running and listening | §4.1 High; `closeEvent` and `run_app()` in `ui/notch.py` | The only open high finding, and a privacy one: `closeEvent` calls `shutdown()`, which never touches the session, and `main()` stops the session only after `run_app()` returns | Yes, with `window.close()` and a fake session; the OS close event on Windows stays a manual check |
| 2 | One of the five medium findings that can be reproduced here: wrong session state after a failed call, a failed database write hiding the transcript, a failing call invisible while collapsed, a model target on the pill unchecked, a panel taller than the screen | §4.1 Medium | Each shows the user something untrue or loses what was said | Yes, each has a probe in the scan entry below. The sixth, dropdown lists in screen shares, needs real Windows |
| 3 | The three missing guard tests: no single `&` in a button label, the system prompt's two safety lines, a subscriber that raises | §3 | Small, tests only, no behaviour changes | Yes |
| 4 | A decision already made and not built: the timestamped, editable meeting title (§1.2), the system-font chain (§1.8), a way to quit (§1.1) | §1 | The owner settled these on 2026-11-26 | Yes; how the fonts look needs a real display |

One thing to know before choosing rank 1 or the first medium finding: the builder's notes say both were already fixed today in another checkout (`a.l.f.r.e.d-core`), the first as a local commit `93769d2` and the second in its working tree, and neither was pushed. This checkout was cloned from `origin/main` and has neither (`closeEvent` here is still two lines). That checkout is outside this repo root and was not looked at, so this is from the notes, not verified.

### Status at the end of the session

- **Committed:** everything through the panel-sizing fix, as `7edb4a5`.
- **Not committed:** this entry and the matching corrections in `TODO_CHECKLIST.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` (a ground rule, a line in the setup recipe, lesson 89).
- **Checklist totals:** unchanged, 192 done and 155 open, of 347.
- **Not verified:** unchanged (nothing on Windows, on a real display, with a microphone or against Groq).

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
| `7edb4a5` | 2026-11-27 18:32 | 2026-11-27 05:02 | `84cb282` | Sync A.L.F.R.E.D. updates from a.l.f.r.e.d-base | The notch following screen changes, the record of the scan and the panel-sizing fix: `ui/notch.py`, `ui/widgets.py`, `tests/test_screen_changes.py`, `tests/test_panel_sizing.py`, the three living files; 715 tests |
| `686eb20` | 2026-11-28 01:07 | 2026-11-27 11:37 | `7edb4a5` | Sync A.L.F.R.E.D. updates from a.l.f.r.e.d-try | The closed-window fix, the session-state fix and the second bug check: `core/session.py`, `ui/notch.py`, `tests/test_close_ends_capture.py`, `tests/test_close_quits.py`, `tests/test_session_state_truth.py`, the three living files; 746 tests |
| `f5174ee` | 2026-11-28 03:10 | 2026-11-27 13:40 | `686eb20` | Sync A.L.F.R.E.D. updates from alfred | The three privacy fixes and their follow-ups, the Save finding, both §4.1 medium findings and the model's price as a suggestion: `core/session.py`, `core/store.py`, `ui/bridge.py`, `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py`, six new test files, the three living files; 817 tests |
| `7cbd97c` | 2026-11-28 04:18 | 2026-11-27 14:48 | `f5174ee` | Sync A.L.F.R.E.D. updates from alfred-alt | Step 1 of the tall panel, the independent scan and its report, steps 1 and 2 of the levers finding: `ui/notch.py`, `ui/tabs.py`, `tests/test_panel_fits_screen.py`, `tests/test_new_meeting_clean.py`, `INDEPENDENT_BUG_SCAN_2026-11-27.md`, the three living files; 832 tests |
| `f9993e1` | 2026-11-28 05:11 | 2026-11-27 15:41 | `7cbd97c` | Sync A.L.F.R.E.D. updates from alfred-dev | Tall panel steps 2 to 4, step 3 of the levers finding, step 1 of the meeting end at quit, the recommendations and screen awareness written down: `core/session.py`, `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/test_panel_fits_screen.py`, `tests/test_new_meeting_clean.py`, `tests/test_store_failure_visible.py`, the three living files; 867 tests |
| `cf2bab8` | 2026-11-28 16:59 | 2026-11-28 03:29 | `f9993e1` | Sync A.L.F.R.E.D. updates from alfred-main | The quit tests of the meeting-end finding, the ruff settings, the Semgrep, lint and Groq reports and the testing manual: `pyproject.toml`, `tests/test_store_failure_visible.py`, `SEMGREP_SCAN_2026-11-28.md`, `LINT_TYPE_BASELINE_2026-11-28.md`, `GROQ_CALLS_REVIEW_2026-11-28.md`, `TESTING_MANUAL.md`, the three living files; no file of `core/`, `ui/` or `main.py`; 869 tests |
| `1a30cce` | 2026-11-28 22:24 | 2026-11-28 08:54 | `cf2bab8` | Sync A.L.F.R.E.D. updates from alfred-work | The keyboard in a scrolled tab, the wheel over a dropdown, the audio and the security reports: `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py`, `tests/test_panel_keyboard.py`, `tests/test_wheel_over_dropdown.py`, `AUDIO_CAPTURE_REVIEW_2026-11-28.md`, `LLM_SECURITY_PRIVACY_REVIEW_2026-11-28.md`, the three living files; 942 tests |
| `0941428` | 2026-11-29 01:42 | 2026-11-28 12:12 | `1a30cce` | Sync A.L.F.R.E.D. updates from alfred-lab | The quiet microphone (F12 steps 1 to 4), the tab that opens at the focus (6a, 6a-i, 6a-ii, 6a-vi, 6a-iii) and the context location (L1 step 1): `core/audio.py`, `core/config.py`, `core/session.py`, `ui/notch.py`, `.env.example`, `.gitignore`, `context/context.md`, `tests/fakes.py`, `tests/test_providers.py`, five new test files, the three living files; 1103 tests |
| `07a20ad` | 2026-11-29 03:18 | 2026-11-28 13:48 | `0941428` | Sync A.L.F.R.E.D. updates from alfred-base | The context folder made at start-up and named on the Privacy tab, what is wrong with a context folder and the refused live starts (L1 steps 2, 3a, 3a-i, 3b-i to 3b-v, 3c, 4), no home folder at start-up, the tab bar's mouse rule and the shorter screen (6a-v, 6a-vii): `core/config.py`, `core/llm.py`, `core/session.py`, `main.py`, `ui/formatting.py`, `ui/notch.py`, `ui/tabs.py`, three new test files, `TESTING_MANUAL.md`, `PREFERENCES.md`, the three living files; 1255 tests |
| `71c7f41` | 2026-11-29 12:14 | 2026-11-28 22:44 | `07a20ad` | Sync A.L.F.R.E.D. updates from alfred-core | A refusal that says which kind of folder (L1 step 3b-viii), no button narrower than its text (font step 2), the harness that holds what a test lets go of (the crash's fix), the motion request and its survey, the rule that the docs are kept updated: `core/session.py`, `ui/tabs.py`, `tests/conftest.py`, `tests/test_buttons_fit_text.py`, `tests/test_harness_holds_widgets.py`, three test files that grew, `MOTION_SURVEY_2026-11-28.md`, `PREFERENCES.md`, the three living files; 1281 tests |
| `b9cdb7e` | 2026-11-29 14:56 | 2026-11-29 01:26 | `71c7f41` | Sync A.L.F.R.E.D. updates from alfred-try | The motion switch that follows the system's setting (§1.9 steps 2 and 3), animations stopped under a window that ends (step 4), held buttons (5a), the pill under the pointer (5b), the harness that deletes a test's closed windows, the quit request that takes itself back, the rule on size: `ui/motion.py`, `ui/notch.py`, `ui/theme.py`, `tests/conftest.py`, `tests/test_motion.py`, `tests/test_pressed_buttons.py`, `tests/test_pill_pointer.py`, `tests/test_close_quits.py`, `tests/test_harness_holds_widgets.py`, six test files that got `motion_on`, `PREFERENCES.md`, the three living files; 1350 tests |
| `45feeda` | 2026-11-29 23:42 | 2026-11-29 10:12 | `b9cdb7e` | Sync A.L.F.R.E.D. updates from alfred-edit | The pill lit only while the cursor is really over it (§1.9 steps 5c and 5d), the harness that answers for the cursor (5e), the probe of a hidden window shown under the cursor and its six expected failures (5f), the bounce's overshoot written once and pinned (2a to 2c), the quit request among a window's ends (4b), a broken sample named as the sample (L1 steps 3b-x and 3b-xii), the Ctrl+C test's race and the tests that left timers posted: `ui/notch.py`, `ui/motion.py`, `core/session.py`, `tests/conftest.py`, nine more test files, `PREFERENCES.md`, the three living files; 1393 tests and 6 expected failures |
| `9039b22` | 2026-11-30 00:22 | 2026-11-29 10:52 | `45feeda` | Sync A.L.F.R.E.D. updates from alfred-v2 | A pill shown again asks where the cursor is and its guard is pinned (§1.9 steps 5g, 5g-ii, the read 5g-i), the veil itself, used nowhere yet (step 6a), the Ctrl+C test that says its net did not fire and one `once()` for three tests (the Ctrl+C line, steps 6d and 6c): `ui/notch.py`, `ui/widgets.py`, `tests/fakes.py`, four more test files, the new `tests/test_veil.py`, the three living files; 1406 tests |
| `ba60a99` | 2026-11-30 00:56 | 2026-11-29 11:26 | `9039b22` | Sync A.L.F.R.E.D. updates from alfred-v2-alt | The veil lets a click through and keeps to its parent (§1.9 step 6b), a tab arrives under the veil, the first animation that is seen (6c), the Tab walk under a lifting veil (6d), a window that ends in the middle of a lift and its five expected failures (6e), the Ctrl+C line's comments and proof (steps 6e and 6f): `ui/notch.py`, `ui/theme.py`, `ui/widgets.py`, `tests/fakes.py`, six more test files, `PREFERENCES.md`, the three living files; 1423 tests and 5 expected failures |
| `4d7e484` | 2026-11-30 01:47 | 2026-11-29 12:17 | `ba60a99` | Sync A.L.F.R.E.D. updates from alfred-v2-dev | A veil whose fade is stopped hides, the cure of the window that ended in the middle of a lift (§1.9 step 6e-ii), less motion asked in the middle of a lift puts whatever moves at its end (6e-i, 6e-iii, 6e-vii), clicks and the focus during a lift (6d-i, 6d-iii, 6d-ii), the plain-parent click test that holds its fade (6b-ii), the rule that replies are one-liners: `ui/notch.py`, `ui/widgets.py`, `tests/test_motion.py`, `tests/test_panel_keyboard.py`, `tests/test_veil.py`, `PREFERENCES.md`, the three living files; 1436 tests |
| `1b53258` | 2026-11-30 02:34 | 2026-11-29 13:04 | `4d7e484` | Sync A.L.F.R.E.D. updates from alfred-v2-main | The first two rows of that chat: its setup, the test of less motion asked while an animation runs backward (§1.9 step 6e-v) and the test that found a parent resized out of sight under a veil of its old size, kept as one expected failure (6b-i): `tests/test_motion.py`, `tests/test_veil.py`, `PREFERENCES.md`, the three living files; 1437 tests and 1 expected failure |
| `a39ee8c` | 2026-11-30 17:02 | 2026-11-30 03:32 | `1b53258` | Sync A.L.F.R.E.D. updates from alfred-v2-main | The veil follows a parent resized out of sight (§1.9 step 6b-iv) and a parent deleted in the middle of a lift raises nothing (6e-iv), the Tab test holds its fade (6b-iii), step 7 cut in seven and the tab marker itself, used nowhere yet (7a, 7a-ii), its fill in the theme as numbers (7b): `ui/widgets.py`, `ui/theme.py`, `tests/test_veil.py`, the new `tests/test_tab_marker.py`, `PREFERENCES.md`, the three living files; 1448 tests |
| `402ef30` | 2026-11-30 18:14 | 2026-11-30 04:44 | `a39ee8c` | Sync A.L.F.R.E.D. updates from alfred-v2-next | The mark of the active tab wired and whole (§1.9 step 7): the rule that switches a sliding tab's own fill off (7b-i) and a press that still wins (7b-ii), the marker's picture and its place under its siblings (7a-i, 7a-iii), the slide on a tab switch in the open panel (7c), the checked fill given to the marker while it travels (7c-i), the end of a slide as the stylesheet's own picture (7d), a second switch that goes on from where the marker is (7e), the rule never out of this folder: `ui/notch.py`, `ui/theme.py`, `tests/test_tab_marker.py`, `PREFERENCES.md`, the three living files; 1462 tests |
| `5393288` | 2026-11-30 23:23 | 2026-11-30 09:53 | `402ef30` | Sync A.L.F.R.E.D. updates from alfred-v2-lab | The last proofs of the tab marker (§1.9 step 7), tests only: less motion asked in the middle of a slide (7e-i), a window deleted in the middle of one (7e-ii) and ended by each of the five ends (7e-iii), the marker's round corners (7a-iv), no click taken even on top (7a-v), its radius in the panel (7a-vi), one word in the veil's tests (6b-v); the probe that found a marker aimed while its bar is resized (7f, problem 181, cure decided and not built); the rule that replies are short: `tests/test_motion.py`, `tests/test_tab_marker.py`, `tests/test_veil.py`, `PREFERENCES.md`, the three living files; 1474 tests |
| `e5bd5f8` | 2026-12-01 00:59 | 2026-11-30 11:29 | `5393288` | Sync A.L.F.R.E.D. updates from alfred-v2-base | The marker that gives up when its bar is resized on its way, the cure of problem 181 (§1.9 step 7f-ii), and the tests that hold every part of it: a tab switched while the panel opens (7f-i), the panel collapsed during a slide and opened again (7f-iv), the marker alone on a plain parent (7f-iii), a parent only moved (7f-v), a parent resized out of sight (7f-vi), the resize that still reaches the parent (7f-vii), the four neighbours' event shown the same way (7f-x); the harness's run that never loaded Qt made whole (§3, the harness line, step 2) and the pulse test that shows the ended window again (4c): `ui/widgets.py`, `tests/test_tab_marker.py`, `tests/test_motion.py`, `tests/test_harness_holds_widgets.py`, `PREFERENCES.md`, the three living files; 1480 tests |

Things a reader of `git log` should know:

- **Phases 1 to 4 have no commits of their own.** The work was done in the working tree on top of `c88a452` and committed once, as `9deec14`. The journal entries, not the history, are the record of those phases.
- **`9deec14` has no parent.** It was created as a new root and then joined to the scaffold by the merge `c37c6be`. The merge kept the phase 4 side for every file, so `git diff 9deec14 c37c6be` prints nothing. The cost is a history that cannot show, file by file, how the scaffold became the application.
- **The entries below this point were written before the commits existed**, which is why several end with "not committed". Those lines were true when written; this table is where to look for what is committed now.
- **The pulse and the documentation audit are committed as `84cb282`** (corrected 2026-11-27; this bullet used to say they were in the working tree only).
- **The screen-change work, the scan record and the panel-sizing fix are committed as `7edb4a5`** (checked 2026-11-27 in the `a.l.f.r.e.d-try` checkout; their entries still end with "not committed", which was true when they were written).
- **The closed-window fix, the session-state fix and the second bug check are committed as `686eb20`** (checked 2026-11-27 in the `alfred` checkout; the same holds for their entries).
- **Timeline rows 24 to 29 are committed as `f5174ee`** (checked 2026-11-27 in the `alfred-alt` checkout; their entries still end with "not committed", which was true when they were written).
- **Timeline rows 31 to 34 are committed as `7cbd97c`** (checked 2026-11-27 in the `alfred-dev` checkout; the same holds for their entries).
- **Timeline rows 36 to 43 are committed as `f9993e1`** (checked 2026-11-28 in the `alfred-main` checkout; the same holds for their entries).
- **Timeline rows 44 to 51 are committed as `cf2bab8`** (checked 2026-11-28 in the `alfred-work` checkout; the same holds for their entries). `TESTING_MANUAL.md` came in with that commit and has no entry of its own (problem 95).
- **Timeline rows 52 to 56 are committed as `1a30cce`** (checked 2026-11-28 in the `alfred-lab` checkout; the same holds for their entries). Rows 57 to 62 were, at that check, in the working tree of `alfred-next` only; row 63 is the `alfred-lab` setup.
- **Timeline rows 63 to 68 are committed as `0941428`** (checked 2026-11-28 in the `alfred-base` checkout). From this check on, the timeline rows and the entries are not corrected afterwards (the owner's rule: records are append-only), so rows 64 to 68 still say "not committed"; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 69 is the `alfred-base` setup.
- **Timeline rows 69 to 76 are committed as `07a20ad`** (checked 2026-11-28 in the `alfred-core` checkout). Rows 70 to 76 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 77 is the `alfred-core` setup.
- **Timeline rows 77 to 82 are committed as `71c7f41`** (checked 2026-11-28 in the `alfred-try` checkout). Rows 78, 79 and 81 still say "not committed", which was true when they were written; this table and these bullets are where to look. The scratch tools those rows name under `.pytest_cache/` are ignored and are not in the commit. Rows 57 to 62 are still not in `main`; row 83 is the `alfred-try` setup.
- **Timeline rows 83 to 90 are committed as `b9cdb7e`** (checked 2026-11-29 in the `alfred-edit` checkout). Rows 83 to 90 still say "not committed", which was true when they were written; this table and these bullets are where to look. The scratch tools those rows name under `.pytest_cache/` are ignored and are not in the commit. Rows 57 to 62 are still not in `main`; row 91 is the `alfred-edit` setup.
- **Timeline rows 91 to 96 are committed as `45feeda`** (checked 2026-11-29 in the `alfred-v2` checkout, whose origin is `ashu-s1ngh/alfred_v2`). Rows 91 to 96 still say "not committed", which was true when they were written; this table and these bullets are where to look. The scratch tools those rows name under `.pytest_cache/` are ignored and are not in the commit. Rows 57 to 62 are still not in `main`; row 97 is the `alfred-v2` setup.
- **Timeline rows 97 to 101 are committed as `9039b22`** (checked 2026-11-29 in the `alfred-v2-alt` checkout). Rows 98 to 101 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 102 is the `alfred-v2-alt` setup.
- **Timeline rows 102 to 106 are committed as `ba60a99`** (checked 2026-11-29 in the `alfred-v2-dev` checkout). Rows 103 to 106 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 107 is the `alfred-v2-dev` setup.
- **Timeline rows 107 to 114 are committed as `4d7e484`** (checked 2026-11-29 in the `alfred-v2-main` checkout). Rows 108 to 114 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 115 is the `alfred-v2-main` setup.
- **Timeline rows 115 to 122 are committed, in two commits** (checked 2026-11-30 in the `alfred-v2-next` checkout): rows 115 and 116 as `1b53258`, made in the middle of the `alfred-v2-main` chat, and rows 117 to 122 as `a39ee8c`. Rows 116 to 122 still say "not committed", which was true when they were written; this table and these bullets are where to look. The `1b53258` that row 122 saw at the origin and could not name is that first commit, the same chat's own. Rows 57 to 62 are still not in `main`; row 123 is the `alfred-v2-next` setup.
- **Timeline rows 123 to 130 are committed as `402ef30`** (checked 2026-11-30 in the `alfred-v2-lab` checkout). Rows 123 to 130 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 131 is the `alfred-v2-lab` setup.
- **Timeline rows 131 to 139 are committed as `5393288`** (checked 2026-11-30 in the `alfred-v2-base` checkout). Rows 131 to 139 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 140 is the `alfred-v2-base` setup.
- **Timeline rows 140 to 147 are committed as `e5bd5f8`** (checked 2026-11-30 in the `alfred-v2-core` checkout). Rows 140 to 147 still say "not committed", which was true when they were written; this table and these bullets are where to look. Rows 57 to 62 are still not in `main`; row 148 is the `alfred-v2-core` setup.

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
| 54 | Closing the window left the session capturing, with nothing on screen to stop it and the meeting row never ended (step 1 of the fix) | `closeEvent` ran `shutdown()`, which cleans up the window only; the session is stopped only after the event loop ends, and closing a `Tool` window does not end it | `closeEvent` calls `_end_capture()`, which runs `session.stop(wait=False)` and logs a failure | `test_close_ends_capture.py` (4); 3 fail without the change |
| 55 | After a close the process stayed alive with no window and no way to reach it but Ctrl+C (step 2 of the same fix) | A `Tool` window is left out of Qt's quit-on-last-window-closed, so closing it never ended the event loop | `closeEvent` ends with `QApplication.quit()`; the close is never refused, because that cancels `quit()` | `test_close_quits.py` (8 after step 3 added three window-system cases); 7 fail without the change, the subprocess one by timing out |
| 56 | After an un-mute whose device would not start, the session showed "listening" with the microphone closed, read the closed device once a second, and ignored a second un-mute | `set_muted(False)` cleared the mute flag before the source had started, and `_report()` inferred "listening" from that flag | An `_audio_on` flag kept by `_start_audio()` and `_stop_audio()`; `_capturing()` requires it; the mute is cleared only after a successful start; the state after a failure comes from `_resting_state()` | `test_session_state_truth.py` (3); all fail without the change |
| 57 | A network call from the previous meeting that failed after the next meeting had started put the new meeting in "error" and showed it a toast | `_report()` asked only whether a meeting was running, not whether the failed call belonged to it | `step()` passes its run's stop event to `_report()`, which logs and drops a failure from an earlier run | `test_session_state_truth.py` (2 more); both fail without the change |
| 58 | A mute or un-mute clicked at the instant a failed call was being reported could be overwritten: "muted" shown with the microphone live, or "listening" with it closed | `_report()` chose the state to return to and then set it, with no lock across the two | The choice and the set are one action under `_state_lock` | `test_session_state_truth.py` (2 more, the gap forced open with a second thread); both fail without the change |
| 59 | An exception in the window's clean-up during a close left the session listening behind a hidden window (found by review of fix 54/55; no real trigger today) | `_end_capture()` and `QApplication.quit()` came after `shutdown()` with nothing to guarantee they ran | Both moved into a `finally` | `test_a_clean_up_that_raises_still_ends_capture_and_quits`; fails without the change |
| 60 | A meeting started at the instant a previous meeting's failure was being reported was shown "Error" for a moment (found by review of fix 57; forced interleaving only) | The staleness check and the state change in `_report()` were separate actions | The whole report is one action under `_state_lock`; "stale" and "running" are read together | `test_a_meeting_started_while_an_old_failure_is_being_reported_is_left_alone`; fails without the change |
| 61 | Tests that passed with the fix half removed (found by changing one line at a time in a scratch copy) | The first tests of the session-state fix exercised the mute flag, not the new microphone flag; the race test clicked after the choice it was meant to race | 12 tests added or reshaped, each run against the one-line change it is for | Nine one-line changes, each now failing a named test |
| 62 | A double-click on Mute, on Stop or on the screen-share toggle undid itself: the microphone came back on, or the notch was shown to the call again | Qt delivers a double-click as two clicks, and all three buttons toggle | `ClickGuard`, an event filter on the three buttons: the `MouseButtonDblClick` event and any left press within the double-click interval of the last accepted press are dropped | `test_double_click.py` (11); 5 failed before the fix, and each of the guard's rules removed in turn fails 3 to 7 |
| 63 | A new meeting opened on the previous client's cue, target, leverage, rationale and transcript, under a green "Listening" badge; Enter copied the old cue | `start_listening()` started the session and reset no label | `_clear_live_view()` called just before `session.start()` | `test_new_meeting_clean.py` (6); 3 fail without the change, 1 more with the reset moved after `start()` |
| 64 | With a bad key or no network the pill pulsed a green "Listening" for the whole meeting while nothing was transcribed | The session returns to "listening" at once after a failed call, since the microphone is still on, and the only lasting sign was a 3-second toast in the expanded panel | A `_call_failed` flag in the window: red "Error" on the pill and a status line until a transcript, advice, a mute click or a new meeting clears it | `test_call_failure_visible.py` (9); four one-line removals each fail one. Silence after one failure kept the mark: problem 67 |
| 67 | After one failed call followed by a quiet room the pill kept "Error" until someone spoke | A call that works but hears no words sent no event, so the window could not know | A fifth session event, `recovered`, sent once by `step()` when a call of the current meeting works after a failure; carried by the bridge to `_call_worked` | 4 more tests in `test_call_failure_visible.py`; all failed first, and four one-line removals fail 1 to 3 each |
| 68 | A double-click on either Save button stored the deal twice and the pipeline counted it twice (step 1 of 3 of the Save finding) | Two clicks, and every save is an `INSERT` | `ClickGuard` on both buttons. A slow second click still inserts: problem 69 | 2 more tests in `test_double_click.py` with a real store; both failed first |
| 69 | A second click on Save, however slow, wrote the same deal again (step 2) | Every save is an `INSERT`, and nothing remembered what had been saved | The window keeps the form and meeting of the last deal written; the same again writes nothing and says "Already saved" | `test_save_deal_once.py` (7); 1 failed first, three weaker comparisons fail 1 to 3 |
| 70 | "Save Deal" in a new meeting stored the previous client's saved deal under it (step 3) | The deal form was filled once, when the session was attached, and never again | A form still equal to the last saved deal is reset when a meeting starts; an edited or unsaved form is kept | 5 more tests in `test_save_deal_once.py`; 2 failed first, an unconditional reset fails 2 |
| 71 | Any target the model returned was shown on the pill and the cue badge, down to $0, beside a matrix with a $14,000 floor | `apply_advice()` passed the target on unchecked | A target below the matrix's floor is refused, with a toast and a log line; the last accepted target stays (step 1; targets above the floor still differ from the matrix: open) | `test_target_guard.py` (7); 5 failed first |
| 72 | With the database locked, a transcribed line never reached the screen and no advice was asked for | `_process()` wrote before it showed, and the write raised | Writes go through `_store()`, which reports the failure and lets the call go on (step 1; a failed `end_meeting` is open) | `test_store_failure_visible.py` (4); 3 failed first |
| 73 | The first version of fix 72 turned the pill red and at once green | Two rules from earlier the same day took "a line on screen" to mean "the call worked": `step()` announced recovery after any call that returned, and the window cleared its mark on any transcript | Recovery is announced only when every write worked; the window clears on "recovered" alone | `test_a_step_whose_write_failed_is_not_announced_as_recovered`, `test_a_line_or_advice_alone_does_not_clear_it` |
| 74 | A model target at or above the floor replaced the figure on the pill and the cue badge while the matrix kept its own (step 2 of fix 71) | `apply_advice()` passed the model's target to `set_cue()` | It passes none: one target everywhere, from `core/quoter.py` | `test_target_guard.py` (8); 4 failed first, and passing it on again fails all 8 |
| 75 | A meeting whose `end_meeting` failed kept an empty end time for ever (step 2 of fix 72) | `_finish()` tried once and only announced the failure | The id and the real end time are kept and written at the next start, stop or quit; `Store.end_meeting(ended_at=)` | 4 more tests in `test_store_failure_visible.py`; all failed first, four removals fail 1 each |
| 77 | Resetting the target for a new meeting made a saved deal form look edited, so it would have been carried into the next meeting (caught while writing the reset, before any test failed) | The reset rewrites the deal value, and the "still the saved deal" check ran after it | `_start_clean()` decides first, then resets the target, then resets or restores the form | `test_a_new_meeting_goes_back_to_the_agency_target`, and the step 3 tests in `test_save_deal_once.py`, which fail with the target reset removed |
| 78 | The open panel could reach below the screen: Save Deal, the toast and the footer were out of view on a small laptop (step 1 of 3 of the §4.1 finding) | `_target_rect()` used the content's height with no upper limit | The height is capped at the available height less `TOP_OFFSET`, with the pill's height as a floor; the layout takes the shortfall from the tab area. Text that does not fit is cut until step 2 | `test_panel_fits_screen.py`, 8 tests, 5 failed first; three removals fail 5, 2 and 4 |
| 79 | A new meeting kept the last client's ticked levers, so its deal was pre-filled and saved at their discounted price (found by the independent scan, F5; step 1 of 3) | `_start_clean()` reset the target and the live view, not the lever checkboxes | `NegotiationTab.clear_levers()`, called after the form has been read and before the target is reset | 4 tests in `test_new_meeting_clean.py`, 3 failed first; removing the call fails 3, moving it before the typed-value decision fails 1 |
| 80 | A new meeting kept the last client's Smart Quoter choices, so the copied summary held their quote and stored it under the new meeting (F5, step 2 of 3) | `_start_clean()` did not touch the services, timeline or retainer | `NegotiationTab.clear_quote()` puts the tab back as it is built | 3 tests in `test_new_meeting_clean.py`, 2 failed first; four removals fail 2, 2, 1 and 1 |
| 81 | On a capped panel the text in the cards was cut and could not be reached (tall panel, step 2 of 3) | Step 1 capped the window and nothing scrolled | Each tab page in a `QScrollArea`; a scroll bar allowed only while the window is capped | 14 tests in `test_panel_fits_screen.py`, all failed first; six removals fail 5, 1, 5, 17, 6 and 2 |
| 82 | One long unbroken word widened the tab to 1,788px and took Start/Stop Listening off screen (introduced and caught inside step 2) | A scroll area never makes its widget narrower than the widget's minimum, and a wrapped label's minimum is its longest word | `page.setMinimumWidth(1)` in `scrolling()` | 2 tests, both failed against the first version of the fix |
| 83 | The tests of "nothing of the last client is carried over" named the controls one by one, so a control added later was not covered (F5, step 3 of 3) | Each test listed what its own fix reset | One test that walks every widget on the tabs and the pill; what a new meeting keeps is written down with its values | Ten changes (seven reset lines removed, three controls added) each fail it |
| 84 | A meeting end that failed while quitting was not retried (F8, step 1 of 2) | `Session.stop(wait=True)` retried only when no stop was under way, and at a quit one always is | The retry runs after the join in every case | `test_it_is_also_ended_by_the_stop_made_at_quit`, failed first; four changes back fail 1, 1, 2 and 3 |
| 87 | The opening animation carried a capped panel 64px below the screen, and a nearly full one up to 50px (tall panel, step 3 of 9) | `OutBack` goes a tenth of the distance past its end value, and the end was the bottom of the screen or close to it | The bounce is kept only where a tenth of the height travelled fits below the end size; otherwise `OutCubic` | 12 tests in `test_panel_fits_screen.py`, 6 failed first; five changes back fail 6, 2, 3, 5 and 1 |
| 88 | A scrolled tab kept its place, so a panel reopened, a tab switched to or a new meeting could show the bottom of the tab with Start/Stop Listening and the cue out of view (tall panel, step 4 of 9) | A scroll area keeps its position until told otherwise, and nothing told it | `ExpandedView.scroll_to_top()` on opening, on a tab switch and in `_start_clean` | 5 tests in `test_panel_fits_screen.py`, 3 failed first; four changes back fail 1, 1, 1 and 2 |
| 89 | No test took a quit the way the app does when the meeting's end fails (F8, step 2 of 2) | Step 1's test called the session's two stops itself; the window's `closeEvent` and `main()`'s `finally` were tested only with a store that works | Two tests through the real window and `main()` with an end that fails once and twice; no source change | Four changes back fail 3, 4, 2 and 2 in the file |
| 94 | The default advice model had been retired for ordinary keys three months earlier, and nothing showed it (found 2026-11-28, not yet fixed) | `DEFAULT_LLM_MODEL` names `llama-3.3-70b-versatile`, shut down on 2026-08-16 for free and developer-tier keys; every test uses a fake client, and no real call has ever been made | Found by reading Groq's deprecation and models pages (§7 step 4, G1). The fix is its own step: the default, `.env.example`, the tests and documents that name it | None yet; a check against Groq's model list needs a key |
| 96 | The fix written into finding F12 would have caught one of the three ways a microphone goes quiet (found by the audio review, step 5) | The scan named what the code does not read (`status`, a finished-callback, `stream.active`) and the line took that as the fix; nobody had read what those three are documented to report | Not fixed; the line is reworded to a check of ALFRED's own (no audio for longer than a chunk plus a margin). Proof is the documentation quoted in the report; no device was used |
| 97 | Each tab's scroll area took the keyboard focus from Tab and from a click on the tab's text, with nothing on screen to show where the focus was (since the tab was put in a scroll area, row 36) | `QScrollArea` accepts focus by default, and no test had pressed a key inside one | `scrolling()` sets `NoFocus`; `test_no_part_of_a_scroll_area_is_a_focus_stop` and `test_tab_goes_through_the_controls_of_the_open_tab_in_reading_order` (27 tests fail without the line) |
| 98 | On a capped panel a control that got the focus by Tab from the tab bar or the header stayed out of view | Qt scrolls a scroll area to the focused child only when the focus was already inside that area | `NotchWindow.focusNextPrevChild` calls `ensureWidgetVisible`; `test_the_focus_coming_into_a_tab_from_the_tab_bar_or_the_header_is_scrolled_to` (6 tests fail without the call) |
| 99 | The wheel with the pointer over a dropdown changed its choice, and for Timeline and Retainer the price, and the tab did not scroll (found by the keyboard step, reproduced in step 6d) | A stock `QComboBox` takes the wheel wherever the style allows it (Fusion and Windows do, macOS does not); once the tabs scrolled, a scroll gesture carried the dropdowns under the pointer | `Dropdown` in `ui/widgets.py` ignores the wheel; `test_a_scroll_past_the_timeline_and_the_retainer_leaves_the_price` and 24 more fail without it |
| 100 | The agency's real prices and floor would be committed with the code (found by the security review, step 7) | The default context folder is `context/` in the checkout, its sample file says to replace the numbers with real ones, and `.gitignore` covers `.env`, databases, audio and logs but not context | Not fixed; a new line in §4 (real context in the per-user data folder, the repo's file as the sample). No real number is in the tree today |
| 101 | Two checklist lines planned a zero-retention switch that cannot be built (found by the security review, step 7) | The Manual lists the switch, and the lines were copied from it without reading Groq's data page: retention is set in the Groq console, and no request parameter exists | Both lines reworded (§1.6, §4): the Privacy tab says what Groq keeps and where the setting is |
| 106 | A microphone that stopped delivering left "Listening" on for ever (F12, step 1; numbers 102 to 105 are in the `alfred-next` tree) | Nothing timed the gap between callbacks, and neither library announces a dead device (audio review A1) | The source notes each callback's time and `read_chunk()` raises `AudioUnavailable` once per quiet spell of more than 3 seconds | 13 tests in `test_quiet_microphone.py`; 11 failed first; three mutants fail 4, 10 and 3 |
| 107 | A tab opened by a button left the keyboard focus on a control out of view (§4.1 step 6a) | The stacked layout moves the focus to the opened tab's last-focused or first control, and the tab had just been put at its top | `switch_tab()` scrolls a capped panel to the focused control after sizing | 21 tests in `test_tab_opens_at_focus.py`; 8 failed first; two mutants fail 8 and 2 |
| 108 | A microphone giving pure digital silence was transcribed again and again under "Listening" (F12, step 2) | Callbacks keep coming, so step 1 sees nothing wrong; nothing looked at the samples | A chunk of zeros is dropped in `read_chunk()`; reported once if nothing else was heard since the stream opened | 13 more tests in `test_quiet_microphone.py`; 9 failed first; mutants fail 5, 7 and 11 |
| 109 | The first rule for silence would have shown "Error" for most of a call on a gated microphone (the lead's brief; caught before it was recorded as done) | "Exact zeros are unmistakable" was reasoned from a quiet room, not from microphones that gate; the agent's "not verified" list named the case | Report only while nothing real has been heard since the start; drop quietly afterwards | 5 tests failed against the first build and pass now |
| 110 | A mouse click on a button that opens a tab opened it part-way down where a click gives the focus (§4.1 step 6a-i; left by problem 107's fix) | The scroll followed the focus whatever had pressed the button | The window's event filter delivers the mouse release and puts a changed tab back at its top | 10 more tests in `test_tab_opens_at_focus.py`; 8 failed first; three mutants fail 8 each |
| 111 | A stream that ended by itself was reported three seconds late, with advice that could not help (F12, step 3) | No `finished_callback` was given, so only the no-audio check saw it | A mark in the stream's own list, read by `read_chunk()`; its own message; the callback takes any arguments | 12 more tests in `test_quiet_microphone.py`; 6 failed first; mutants fail 7, 4 and 2 |
| 112 | The panel opened again from the keyboard left the focus on a control out of view (§4.1 step 6a-ii) | The stack gives the focus back to the control that had it, and the panel had just been put at its top | `toggle_from_keyboard()` scrolls to the focus when the opening animation ends, in the active window only | 21 more tests in `test_tab_opens_at_focus.py`; 2 failed first; mutants fail 2, 1 and 12 |
| 113 | Audio lost before the callback or thrown away by the full queue left no trace (F12 step 4; audio review A2) | `status` was ignored and `_enqueue()` dropped silently | Two counters written by the audio thread, `take_dropped()` for the reader, one warning from the worker | 17 tests in `test_dropped_audio.py`; 14 failed first; mutants fail 5, 3, 4 and 5 |
| 114 | The panel opened from the keyboard showed its top and then moved; an opening cut short by Esc left a scroll for the next (§4.1 step 6a-vi; both left by problem 112's fix) | The scroll waited for the end of the opening on a one-shot connection | The view is given its final size for the moment, scrolled, and squeezed back; no connection | 12 more tests in `test_tab_opens_at_focus.py`; 10 failed first; mutants fail 6, 6, 1 and 8 |
| 115 | Real prices would have been typed into a folder git tracks (security review L1, step 1) | The default context folder was the checkout's `context/`, and its sample file said to replace the numbers | The per-user folder is read once it holds a `*.md` file, the sample until then; the words changed; `context/*` ignored except the sample | 22 tests in `test_context_location.py`; 19 failed first; mutants fail 4, 3, 3 and 3 |
| 116 | A toast on a capped panel pushed the button that caused it out of view (§4.1 step 6a-iii) | The window cannot grow there, so the toast's 42 pixels come out of the tab | `show_toast()` keeps the focused control in view if it was in view before | 20 tests in `test_toast_keeps_focus_in_view.py`; 16 failed first; mutants fail 16, 1 and 7 |
| 117 | Nothing made the per-user context folder, so the owner had to know the path and make it by hand; and the obvious one-line fix would have left the data folder open to others (security review L1, step 2) | Step 1 only read; `mkdir(parents=True)` gives the mode to the last folder only | `ensure_context_dir()`: two `mkdir` calls of 0700, called by `main()` after the store opens; `OSError` and `RuntimeError` are one warning | 12 tests in `test_context_folder_created.py`; 8 failed first; mutants fail 8, 1, 2, 1, 3, 1, 1 and 9 |
| 118 | An owner negotiating on the sample's prices was never told, and no screen said where the real file goes (L1, step 3a) | `Settings.context_is_sample` existed and nothing read it | A `CONTEXT FILES` card on the Privacy tab, amber on the sample; a path gets zero-width break points so no part of it is cut off | 13 tests in `test_privacy_context_line.py`; 13 of 14 failed first; mutants fail 8, 5, 6, 1, 1, 5, 1, 5, 2 and 7 |
| 119 | The window stopped opening on an account with no home folder (made by problem 118's fix, caught the same session; step 3a-i) | The window asked for the per-user folder to show it, and that asks for the home folder | The window catches that `RuntimeError` and the card gives advice instead of a path | 4 more tests; 3 crashed first; the guard removed or catching another error fails 3 |
| 121 | Whether start-up made the per-user folder depended on how the variable spelled its path: made for the sample, not for another spelling of the per-user folder; and a warning at each start with no home folder (L1 step 3c-i; three edges pinned by problem 117's fix) | The settings held a folder and not who had chosen it, so the code guessed by comparing paths | `Settings.context_dir_from_variable`, set by `load_settings()`; `ensure_context_dir()` returns first when it is true | 15 more tests; 14 failed first; mutants fail 9, 13, 10, 1, 2 and 2 |
| 122 | The testing manual's APP command made a folder in the tester's home at every start (L1 step 4a; made by problem 117's fix, found the same day) | The manual names a database inside the repo and nothing else, and start-up now makes the per-user `context` folder | Every command there that starts `main.py` sets `ALFRED_CONTEXT_DIR` to the sample; a terminal check of what a start creates | The check run by the agent and again by the lead in a scratch home: nothing with the variable, two `drwx------` folders without |
| 124 | With no home folder and a path variable unset, ALFRED ended in a traceback (§4; found by the backend agent in round 2, older than the context work) | `Path.home()` raises `RuntimeError`, and `main()` catches `ValueError` only | `load_settings()` asks for the data folder once and turns that one error into a `ValueError` naming the variables to set; nothing else is wrapped | 10 more tests; 7 failed first; mutants fail 7, 4, 2 and 2 |
| 125 | The Privacy tab guessed who had chosen the context folder: "Set by" from a comparison of paths, and a hedge on the sample (L1 step 3c-ii) | The settings did not record it until round 2 | The card reads `context_dir_from_variable`; four states; the per-user folder is not offered where a file there would not be read | 5 more tests, 11 of 22 failed first; mutants fail 5, 4, 2, 3, 1, 3 and 2 |
| 126 | Nothing in the code could tell that a context folder gives the model nothing: a missing or empty folder named by the variable meant advice with no prices and no floor, shown as normal (L1 step 3b-i; the screen is 3b-ii) | `load_context()` returns `{}` for every such case and the prompt says "(no context files found)" | `context_problem()`: `None`, missing, empty or unreadable, on the loader's own listing plus one listing of its own for a folder that cannot be listed | 22 tests in `test_context_problem.py`, all failed first; mutants fail 18, 8, 3, 4, 3, 8, 2 and 5 |
| 127 | The testing manual's rehearsal script listed the real per-user context folder, and since round 3 stopped on an account with no home folder (L1 step 4c) | `load_settings(env={})` hides every variable, so the default folder is looked up | The script's settings name its database and the sample context | A scratch home with a `trap.md`: in the old script's prompt, not in the new one's |
| 128 | A context file that could not be opened ended a live start in a traceback (L1 step 3b-iv; pinned in round 4) | `load_context()` let the `PermissionError` through `build_session()`, and `main()` guarded nothing there | All the files or `ContextError` with the file's name and the reason; `main()` prints one line and returns 2 | 7 more tests; 4 failed first; mutants fail 4, 2, 1, 4, 11 and 2 |
| 129 | A context folder that gave the model nothing read as normal on the Privacy tab (L1 step 3b-ii) | The card showed what the settings held and asked nothing of the disk | The window asks `context_problem()` once; a red line, the reason in the past tense, the folder | 12 more tests; 12 of 34 failed first; mutants fail 7, 9, 11, 4, 2 and 1 |
| 131 | A live call could start with no context at all, on the prompt "(no context files found)" (L1 step 3b-v; pinned in round 5) | Only an unreadable file was refused; a missing, empty or unlistable folder gave an empty dict and went ahead | `build_session()` asks `context_problem()` after the loader on the live path and raises `ContextError`; `main()` prints one of three lines and returns 2 | 7 more tests; 8 failed first; mutants fail 8, 2, 3, 3, 3 and 8 |
| 132 | A mouse click on a tab-bar button scrolled the tab to the focus where a click leaves the focus behind, as on a Mac (§4.1 step 6a-v; left by problem 110's fix) | The filter was on the four opener buttons only, and its condition was "the tab changed" | The filter on every button that opens a tab; to the top when the release made a click | 8 more tests; 2 failed first (scroll value 364, now 0); mutants fail 2, 10, 3, 3 and 1 |
| 134 | A per-user context folder that had lost its permissions was replaced by the sample without a word: amber on the tab, demo prices in a live call (L1 step 3b-iii) | `_context_dir_in_use()` listed the folder with `glob`, which shows a folder it may not list as empty | It asks `context_problem()`; "unreadable" keeps the per-user folder as the one in use, and the tab and the refusal of rounds 5 and 6 do the rest | 11 more tests; 6 failed first; mutants fail 6, 8, 4 and 2 |
| 135 | A screen that became shorter cut off the control with the focus, with the panel open or opening (§4.1 step 6a-vii; left by problem 114's fix) | `reposition()` re-fitted the panel and never looked at the focus | Asked before the re-fit, scrolled after it, a running animation played out first; the question shared with the toast | 26 more tests; 17 failed first (cut by 24, 44, 84 pixels, now none); mutants fail 18, 3, 18, 6 and 1 |
| 136 | The suite sometimes ended in a segmentation fault in its first test, `test_window_survives_having_no_screen` (found 2026-11-28 by both agents of `alfred-core`, each on its own) | Not known yet. Qt paints a `StatusDot` whose C++ object is already deleted (`ui/widgets.py` line 59), and whether it happens depends on when Python's garbage collector runs | Open (checklist §3). Shown to be older than the round: that one test with `gc.set_threshold(22)` crashes on a copy of the committed tree, and with 10 on the working tree; with the collector off the suite passes. A rerun is the answer until it is fixed |
| 137 | The cause of problem 136, found the same day by the backend agent (diagnosis only) | A test lets go of a window that is still shown; it lives on as a cycle only the garbage collector can free. When the collector runs inside a Python method Qt is calling on that window (the pill dot's `paintEvent`, an `eventFilter`), sip deletes the C++ window and the object whose event is being delivered. The test harness, not the app: `run_app()` keeps its window | Not fixed yet. `sh .pytest_cache/crash/repeat.sh 10 collect-in-paint` crashes ten of ten without pytest, and survives with the window kept; 94 of 1273 tests leave such a window. The fix chosen is in `tests/conftest.py` (checklist §3) |
| 138 | Problems 136 and 137 fixed: the harness holds what a test lets go of (checklist §3, the crash line, step 2) | As in 137 | `tests/conftest.py`: every top-level widget is held from the end of a test's body to the teardown of its fixtures, and `make_notch` keeps its windows. Proof by the lead: with the committed `conftest.py` a forced-collection run ends in a segmentation fault and the 8 new tests fail or error; with the fix the whole suite passes under forced collection, 1281, with and without the event filters forced; five mutants, no survivor |
| 139 | Both agents stopped in the middle of a round and reported nothing; two turns of the lead failed too | The account's key for the model service ran out of credit | The owner was told how to mend it. The tree was read for what had been done: a whole fix, proved by the lead itself, and half a survey, left open. Nothing was recorded on an agent's word, because there was none |
| 140 | A note said seven closed windows stay referenced to the end of a test session; counted, they are 51, and up to 168 at once (checklist §3) | pytest-qt closes a registered window with `deleteLater()`, PyQt holds the window until that delete is delivered, and no event loop runs between tests to deliver it (50 windows); one more hangs on a module-level exception's traceback in `tests/test_store_failure_visible.py`; two are held for one test by `sys.last_traceback` and by pytest's log capture | Nothing changed. Shown by a counting plugin and by releasing each holder alone (51 to 0). The app is not affected: it never defers its window's delete. A new open line in §3 measures the cost before any fix |
| 141 | The test suite's peak memory is about 930 MB, and about 725 MB of it is closed windows (checklist §3, the pile-up line) | The cause of problem 140: no window a test closes is deleted before the session ends | Measured on a copy with the deferred deletes delivered in the harness's teardown: 198 to 205 MB, the suite passes, the crash's protection holds. Not built: it is a change to the crash's fix and is its own step |
| 142 | Two tests of the harness fail when the collector runs often (thresholds 5, 9, 10) | Each makes a widget it gives no name to, and the collector frees it before the hook can hold it | Nothing changed; they pass at the default threshold. Step 4 of the pile-up line |
| 143 | Problem 141 fixed: the harness delivers the deferred deletes in each test's teardown (checklist §3, the pile-up line, step 2) | As in 140 and 141 | Three lines in `held_widgets`' teardown, before the harness lets go of what it holds (after it, a held widget could be collected while Qt deletes: the crash's precondition). Proof: five new tests, four mutants of the lead each failing a named one, peak memory 196.8 MB against about 930, the first test at thresholds 1 to 40 without a crash and the control crashing at 9 |
| 144 | A test that sends the application a quit request leaves it quitting: the next test that waits on an event loop fails and the one after hangs | `test_a_close_from_the_window_system_stops_the_session_and_quits[quit request to the application]` ends with that request still in effect; the suite's order happens to put tests after it that wait on nothing | Nothing changed. Reproduced by the lead with `tests/test_nonblocking_stop.py` run right after it. A new open line in §3 |
| 145 | A run that hung was moved to the background by the tool, which keeps its output outside the repo; a scratch script aborted on a Qt assert, which macOS may have logged in its own place | The agent's limit on the run was longer than the tool's patience; the hang was problem 144 | The run was stopped and the file not read; both reported to the owner. A run that may hang gets a limit shorter than the tool's (lesson 288) |
| 146 | The cause of problem 144, found: a quit request answered with no event loop running leaves Qt "quitting", and every later `QEventLoop.exec()` returns -1 at once | The test sends `QEvent.Type.Quit` to the application outside `app.exec()`; the wait in a later test then spins on loops that do not run, and the work it queues makes the next `processEvents()` take minutes, which looked like a hang | Nothing changed in the tree. One turn of `app.exec()` ended by `app.exit(0)` takes it back, shown on copies; the app itself is not affected. Step 2 of the line puts the remedy into the request helper |
| 147 | `test_ctrl_c_quits_while_no_python_code_is_running` ended with exit 2 twice when first in a process, then not in 8 runs | Not known | Nothing changed; a new open line in §3 |
| 148 | Problems 144 and 146 fixed: the quit request takes itself back (checklist §3, the quit-request line, step 2) | As in 146 | `quit_request()` in `tests/test_close_quits.py` sends the request and then runs one turn of `app.exec()` ended by `app.exit(0)`, also when sending raises. Proof: four new tests, two seen failing first; the pair that hung passes in 0.4 seconds; three mutants of the lead each fail a named test |
| 149 | After a collapse with the pointer where the panel was, the pill is lit with nothing pointing at it (found while building §1.9 step 5b) | The pill is shown at the panel's size, Qt sends it an enter, the window shrinks, and no leave comes until the cursor moves | Not fixed: step 5c. A probe that clears the state in `resizeEvent` when the cursor is outside mended it with motion off |
| 150 | The cause of problem 147, found: the Ctrl+C test races the app's start | The test's timer raises SIGINT 0.1 seconds after the test starts; `run_app()` installs its handler only after the window is built, 77 to 82 ms later when idle and 88 to 105 ms beside two busy processes. A signal that comes first is a `KeyboardInterrupt` inside `NotchWindow.__init__`, and pytest ends the session with exit code 2 | Nothing changed in the tree. Shown by runs: 0 of 40 idle, 1 of 20 beside two busy loops, 20 of 20 beside twelve, 10 of 10 with a 50 ms sleep before the handler. Step 2 of the line starts the test's timer from inside the event loop |
| 151 | Problem 149 fixed: the pill is not left lit after a collapse (checklist §1.9 step 5c) | As in 149 | The pill asks where the cursor is, on enter and at every resize, and is lit only while it is inside. Proof: 6 of 8 new test cases failed first; the lead's four mutants each fail a named test; suite 1358 with it |
| 152 | Load runs with every core busy crashed the interpreter fourteen times (exit 139) and ran beside the other agent's tests | The interrupt landed in a Qt constructor and pytest-qt's exception hook crashed; the brief had allowed runs "under load" without a bound | The second brief forbade load runs; the other agent's results were rerun on a quiet machine. Crash reports may exist outside the repo; nobody looked |
| 153 | A rule made wrong passed every test of step 3b-x: a stand-in that says "sample" and has no variable field got the sample wording | The table had rows for three stand-ins and not this one | One row added by the lead to the table in `tests/test_session.py`; the mutant fails it |
| 154 | Problems 147 and 150 fixed: the Ctrl+C test no longer races the start (checklist §3, the Ctrl+C line, step 2) | As in 150 | The test's timer is started by the event loop (`QTimer.singleShot(0, ctrl_c.start)`). Proof: with a 50 ms sleep before the handler the old test fails every time (exit 2) and the new one passes every time; it still fails at the safety net when the wake timer is taken out |
| 155 | The first form of that fix could send Ctrl+C into a later test | "Join only if started" left the start posted when `run_app()` failed before its loop; the next event loop would start the timer | `ctrl_c.cancel()` in the `finally`. Shown on a copy where `run_app()` raises once: without it the run is cut off with exit 2, with it one test fails and the rest run |
| 156 | A window moved at the same size left the pill as it was: lit with nothing over it, or dark under the cursor (found in step 5c, by reading) | The pill is told of a resize, an enter and a leave; a move of its window is none of them | The window's `moveEvent` has the pill ask, while the pill is in sight (§1.9 step 5d). Proof: 8 of 12 new cases failed first; four mutants each fail named tests |
| 157 | `TestARunThatNeverLoadedQt` gives an error when it is the first test selected | It hides `PyQt6.QtCore` from every import, and the autouse `motion_off` then imports `ui.motion` for the first time; in the full suite an earlier test has loaded it | Not fixed: a new open line in §3 |
| 158 | Problem 157 fixed: the test of a run that never loaded Qt passes when selected alone (checklist §3, the harness line, step 1) | As in 157: a class's fixture is set up before the per-test ones | The fixture imports `ui.motion` (and `PyQt6.QtGui`) before it hides `PyQt6.QtCore`. Proof: 1 error before, 1 passed after; the line taken out brings the error back; all 15 tests of the file pass alone |
| 159 | A quit posted before a `run_app()` that fails would end the app's run in a later test (`test_an_error_in_a_slot_is_logged_and_the_app_keeps_running`) | A static `QTimer.singleShot` belongs to the application and outlives the test; a failed test's frame is kept by pytest | The test makes its timers as objects and stops them in a `finally` (the Ctrl+C line, step 5). Proof on a copy: the following app run ended at about 100 ms before and lasts its 300 ms after |
| 160 | Two passing tests leave a 3-second quit posted in the application on every run (`tests/test_close_quits.py`, `tests/test_review_fixes.py`) | The same static `singleShot`, as a safety net that is never taken back | Not fixed: steps 6a and 6b of the Ctrl+C line. Today no test runs the app for 3 seconds right after them |
| 161 | A window that was hidden and is shown with the cursor resting on the pill has a dark pill until the pointer moves (found by the probe of §1.9 step 5f) | At `show()` the window's move arrives while the pill is not yet in sight, and the pill gets a show event and no resize; nothing asks where the cursor is | Not fixed: step 5g (the window asks at `ShowToParent`). The app never hides its window; six strict expected failures in the suite say what is wanted |
| 162 | The cure written on step 5f, asking in the pill's `showEvent`, lit a pill that had been moved away from the cursor | A hidden window that was moved keeps its native window at the old place until `show()` is nearly done, and `mapFromGlobal` goes by the native window | Not built. Shown by the agent on a copy and rerun by the lead; the design was changed before any code was |
| 163 | Problem 160 fixed: the two tests stop the timers they start (the Ctrl+C line, steps 6a and 6b) | As in 160 | Timers as objects, stopped in a `finally`. Proof on copies: a 4-second app run right after either test ended at about 3 seconds before and lasts its time after |
| 164 | A SIGINT handler that does nothing passes `test_run_app_quits_on_ctrl_c_and_restores_the_previous_handler` | The app runs on to the test's own 3-second net, which quits it, and the test checks only the return value and the handlers | Not fixed: step 6d |
| 165 | The comment above the timers of three tests said the stops keep what the test posted from outliving it (the Ctrl+C line, step 6e) | Written from the design, before the run of step 6c showed that a passing test drops its timers anyway; the stop matters only for a test that fails | Fixed 2026-11-29 in `alfred-v2-alt`: said once in the docstring of `once()`, the three comments point at it. Comments only; 1410 tests as before |
| 166 | A veil whose parent is hidden during a lift is not resized with it (found in §1.9 step 6b) | The veil's filter asks `isVisible()`, which is false while the parent is out of sight | Not fixed: step 6b-i. The veil is used nowhere yet |
| 167 | The stops of `test_an_error_in_a_slot_is_logged_and_the_app_keeps_running` had no proof (the Ctrl+C line, step 6f) | Both its timers have fired when a normal run returns, so the proof used for the other two tests says nothing here | Proven 2026-11-29 on a copy, no file changed: with `run_app()` failing before its loop, the app's next 4-second run ends at 0.09 seconds without the stops and lasts 4 with them |
| 168 | A window that ends in the middle of a tab's veil keeps the veil, half clear, over its tab area; shown again it is in sight with nothing running to clear it (found by the test of §1.9 step 6e, all five ends) | `shutdown()` stops every animation; Qt's `stop()` emits no `finished`, and `finished` is the only thing that hides the veil | Not fixed: step 6e-ii (the veil hides when its fade stops). Five strict expected failures in `tests/test_motion.py` hold the place |
| 169 | Problem 168 fixed: a veil whose fade is stopped hides (§1.9 step 6e-ii) | As in 168 | `Veil` hides when its fade's state becomes Stopped (`stateChanged`), in place of the `finished` connection. Proof on a copy: the old connection fails the five ends of `test_a_window_that_ends_in_the_middle_of_a_lift_leaves_no_veil_over_the_tab` and `test_a_fade_stopped_half_way_leaves_the_veil_hidden`, 6 failed and 64 passed in the two files |
| 170 | A veil that is lifting goes on clearing after the system asks for less motion (found by the test of §1.9 step 6e-i) | `_on_motion_change()` plays out only the window's own animation (`_play_out()` knows `self.anim` alone); it was written before anything else in the panel moved | Not fixed: step 6e-iii (with motion off, every running animation under the window that has an end is put at its end). One strict expected failure in `tests/test_motion.py` holds the place |
| 171 | Problem 170 fixed: less motion asked while something moves puts it at its end (§1.9 step 6e-iii) | As in 170 | `_on_motion_change()`, with motion off, puts every running animation under the window that has an end at its end, found and not named. Proof on a copy: the loop taken out fails `test_when_the_system_asks_for_less_in_the_middle_of_a_lift_the_veil_is_off_the_tab` and `test_when_the_system_asks_for_less_an_animation_the_window_does_not_know_is_at_its_end`, and no other |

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
| 65 | `QTest.mouseDClick()` looked like the way to test a double-click and tests nothing of the kind | It sends the `MouseButtonDblClick` event alone; a button needs the press and release before it and the release after | Probed first; the tests send the four events one by one |
| 66 | A smoke run of `main.py` was left running for about a minute | `pkill -f 'python main.py'` matched nothing: the `.venv` interpreter re-executes as the framework's `Python` | Found with `pgrep`, its working folder checked, interrupted by process id. Keep the process id when starting it |
| 76 | A product decision was built on the owner's "okay go on", and was not what the owner wanted | A reply to a message that held both a question with two options and a list of next steps was read as answering the question | The change was small and uncommitted and was replaced a turn later. A question that is the owner's to answer now waits for an answer that names an option |
| 85 | A file outside the repo was read during a setup, and one scratch render ran with the real home folder | The tool harness keeps a background command's output under the home folder; the render script did not set `HOME` as the suite's fixture does | Both reported to the owner. Commands now run in the foreground or write under `.pytest_cache/`, and scratch scripts get `HOME` and `TMPDIR` inside the repo |
| 86 | Eight new tests first failed on `AttributeError`, not on what they were written to show | They called `.widget()` on what was still a bare page | A helper asserts the type with a message; run again against the old code, all 14 failed on an assertion |
| 90 | A new test hung on its first run, and the command was moved to the background with its output under the home folder | The fixture built a stand-in for `run_app` and never installed it, so `main()` ran the real event loop (offscreen, nothing shown); the run had no time limit | Stopped; that output file was not read. Rerun through `.pytest_cache/run_limited.py` with a hard limit and `faulthandler_timeout`, whose dump named the line. The first run of a new test that starts threads or an event loop now has a time limit |
| 91 | The Context7 and Semgrep MCP servers could not be used from Ink | Both are signed out, and Ink reports "error sending request" for both (problem 42 again for Context7); the servers themselves answer (405 and 401) | A second path proven for each: Context7's HTTP API without a key, Semgrep's command-line tool from PyPI. The owner was told both are signed out |
| 92 | The three rule sets planned for the Semgrep scan could not find string-built SQL, and its default run skipped `tests/` | Rule sets overlap less than their names suggest; Semgrep's default ignore list leaves out test folders | Found by scanning a file of seeded faults and by comparing the scanned list with `git ls-files`. Five wider rule sets added; the tests scanned as a copy |
| 93 | A count in a draft report was the tool's printed total, not what it meant: "33 type errors in the tests" | mypy follows imports and prints the application's 30 errors again when the tests are checked; the tests have 3 | Filtered the output by path before counting; the report and the "findings read" total corrected before it was finished |
| 95 | `TESTING_MANUAL.md` was committed with no record that anyone had checked it (found at the `alfred-work` setup) | An agent wrote it in the background; the session that started it ended, and was committed, before the check and the entry that row 51 promised | Found by comparing `git show --stat cf2bab8` with the timeline: one file had no row. Listed in the repository map as not yet checked, and a counted open line in checklist §5; the check is its own step |
| 120 | Both agents failed to start, and the shell with them | The machine the chat runs on had gone offline | Nothing had been created: the list of agents was read and was empty before the second attempt, so the limit of two held. The owner was told how to bring the machine back; the briefs were kept and sent unchanged |
| 123 | An agent looked outside the repo once: one `ls -d` on the real per-user data folder, to confirm nothing had been made there | The brief redirected `HOME` for every run and did not say that the real folder is not to be looked at even to confirm | Reported by the agent itself; nothing was written and the folder did not exist. Told to the owner. Later briefs say it in so many words: no check outside the repo, the scratch home is the proof |
| 130 | Two mutants in an agent's proof gave the wrong result on the first run | Python reuses a cached `.pyc` when the source has the same size and the same second of modification; a same-size mutant restored within the second is that | Rerun with `PYTHONDONTWRITEBYTECODE=1` and a one-second gap; the lead's script does both from round 5. Earlier rounds: every mutant had failed a test and a stale original would have shown as a survivor, so no fix rests on a false proof; not rerun |
| 133 | An open checklist line stated something about Qt the wrong way round ("a second event filter put on those buttons later would not see the mouse release") | Written by an earlier agent from reasoning, never probed | The brief asked for a probe and not a lookup: a later filter sees the release, an earlier one does not. The line is corrected where it is ticked, and a test pins both directions |
| 140 | An agent's mutant stayed in the real `ui/notch.py` for about 45 seconds while the other agent was reading the file (§1.9 step 5g-ii, 2026-11-29) | The mutant was made on the shared tree; its backup failed because `.pytest_cache/tmp` was gone (by whom is not known) and the command had no `mkdir -p`, the mutation went in all the same, and the copy-back failed | The agent restored the line by hand and compared a hash taken before it began; the lead checked the diff and the other agent's copy. From here the briefs say: mutants on a copy under `.pytest_cache/`, never on the real file while two agents work |
| 172 | An agent's copy for its mutants caught the other agent's test half written, and that test failed in both mutants (§1.9 step 6e-iii, 2026-11-29 in `alfred-v2-dev`) | Two agents worked side by side and the copy was made from the live tree | The agent saw it, made a fresh copy and ran both mutants again; the lead ran its own after both agents had ended. From here both agents copy from a snapshot the lead takes before the round and lay only their own files over it |
| 173 | An open checklist step said that a mutant (`Veil.lift()` taking the focus) "failed nothing" in the suite; it fails 29 tests, and did when the line was written (§1.9 step 6d-ii, found 2026-11-29 in `alfred-v2-dev`) | The agent's report of step 6d said "no effect on the walk", the one test it was run against; the line written from it left the test out | The agent of step 6d-ii ran the mutant over the whole suite and said so; the lead ran it on a copy of `ba60a99` (the same 29). The line is corrected with its "Done". From here a mutant's result is written with what it was run against: one test, one file, or the suite |
| 174 | A parent that is hidden and resized while its veil lifts comes back under a veil of its old size: (0, 0, 60, 40) under a parent of (0, 0, 90, 70) (§1.9 step 6b-i, found by a test 2026-11-29 in `alfred-v2-main`) | Qt tells a hidden widget of its new size when it is shown, before it and its children count as visible; `Veil.eventFilter` asks `self.isVisible()`, false at that moment, and lets the resize pass | Not fixed yet: the test is kept as one strict expected failure in `tests/test_veil.py`. The cure is decided, step 6b-iv: `not self.isHidden()`. On a copy that line passes the test and the copy's whole suite (1434 passed, 4 skipped for want of the documents and Git); the condition dropped altogether fails `test_a_hidden_veil_leaves_its_parent_s_resize_alone`. In the app, by the agent's reading, the veil comes back larger than the tab area and clipped, so nothing is seen |
| 175 | Problem 174, fixed (§1.9 step 6b-iv, 2026-11-29 in `alfred-v2-main`) | As problem 174: the filter asked whether the veil was in sight, which it is not at the moment a hidden parent is told of its new size | `Veil.eventFilter` asks `not self.isHidden()`: true of a veil out of sight with its parent, false of one hidden itself. The test of step 6b-i passes without its mark; the suite 1438 passed. On a copy with the old line that test alone fails (1 failed, 15 passed in `tests/test_veil.py`), run by the agent and by the lead |
| 176 | An agent's mutant passed because it was not run: Python used the bytecode cached for the file before it (§1.9 step 7b, 2026-11-30 in `alfred-v2-main`) | The mutated `ui/theme.py` on the copy had the same size as the file it replaced (24 for 25) and was written within the same second; a cached `.pyc` is taken for good when the source's size and time in whole seconds have not changed | Seen by the agent because a mutant that had to fail passed; rerun with `PYTHONDONTWRITEBYTECODE=1`, both mutants fail both cases, and again by the lead. From here runs on a copy set that variable (or the copy's `__pycache__` folders are removed first) |
| 177 | The reference picture the lead named for step 7d shared the fault it was to catch: with the marker left shown at its end 0 pixels differed, and the mutant with the fill not handed back passed (§1.9 step 7d, 2026-11-30 in `alfred-v2-next`) | With motion off a tab switch still runs the marker's slide and the hand-back, inside `motion.start()`; a picture taken after such a switch is made by the code under test | Seen by the frontend agent's mutants before the test was kept. The reference is the bar of a panel opened on the tab while collapsed, where nothing ever slid; the motion-off switch is compared with it too. Then: marker left shown, 9 failed; hand-back gone, 4 failed; rerun by the lead |
| 178 | A second tab switch while the marker was on its way made it jump to the button of the tab it had not reached, and travel on from there (§1.9 step 7e; in the tree since step 7c of the same day, never committed, found by the lead's reading) | `switch_tab()` gave the slide the old tab's button as its start whatever the marker was doing | The start is the marker's own geometry when it is in sight, the old button's otherwise; `TabMarker.slide()` unchanged. Two cases of a new test fail with the old line back (2 failed, rerun by the lead) |
| 179 | The reason written on §1.9 step 7e-ii, and in the lead's brief, was wrong: a test that deletes the window in the middle of a travel and asks that nothing is raised or logged passed with the lambda it was to catch, 2 of 2 (2026-11-30 in `alfred-v2-lab`) | Reasoned from the veil's case (step 6e-iv) and from "a lambda would touch buttons that are gone", never probed: the marker is lowered, so it is the bar's first child, and Qt destroys it and its running travel while the tab buttons are still alive; the lambda is called and sets `sliding` to false on live buttons | The frontend agent saw that the mutant did not fail, said so and did not bend the mutant: a listener connected after the view's shows that the signal was sent and that the tab is still `sliding`, so the view's slot was not run. With the lambda both cases fail (2 failed, 1459 passed, 4 skipped on a copy, rerun by the lead). The second time a step said what a mutant does without the mutant having been run that way (problem 173 was the first): a step that names a mutant is written after the mutant was run against a sketch of the test, or says plainly that it was not |
| 180 | A mutant of the lead's took out two lines where one was meant: three tests failed where one was expected, two of them the veil's (§1.9 step 7a-v, 2026-11-30 in `alfred-v2-lab`) | The line was deleted by its text with `sed`, and `Veil` and `TabMarker` both set `WA_TransparentForMouseEvents` in `ui/widgets.py` | Seen from the failing tests' names before anything was recorded; rerun with the marker's line alone, replaced as a block asserted to occur once: 1 failed, the new test. On a copy, so nothing real was touched. A mutant is a replacement of a block counted first, never a pattern |
| 181 | A tab's marker aimed while its bar is still being resized travels to a place the tab is not at: a tab switched while the panel is opening (about 60 to 100 px off), or a panel collapsed during a slide and opened again inside the travel's 200 ms (§1.9 step 7f; in the tree since step 7c, found 2026-11-30 in `alfred-v2-lab` by the frontend agent's probe, seen again by the lead) | `switch_tab()` reads the new button's place once, at the switch, and the window's opening goes on resizing the view, the bar and the buttons under the marker; a collapsed panel's travel runs on out of sight and is met again half way | Not fixed yet. Decided: `TabMarker` watches its parent and stops its travel at a `Resize` while it is on its way; the stop hides it and hands the fill back. Probed on a copy: both cases right after one frame, the whole suite passes. Steps 7f-i to 7f-iii |
| 182 | An agent listed the machine's processes: a machine-wide `pgrep` as its last check for anything left running showed a pytest run of another checkout (2026-11-30 in `alfred-v2-lab`) | The briefs forbade reading and listing outside the folder and did not name process lists | Reported by the agent itself; nothing was touched. Every brief from here on says: no `pgrep`, `ps` or any list of the machine's processes; an agent looks at its own shell's jobs only. The owner was told |
| 183 | Problem 181 fixed, its first case proven: a tab switched while the panel is opening (§1.9 steps 7f-i and 7f-ii, 2026-11-30 in `alfred-v2-base`) | As in 181 | `ui/widgets.py`: `TabMarker` installs an event filter on its parent and stops its travel at a `Resize` while it is on its way; the stop hides it and hands the fill back. Proof: `test_a_switch_while_the_panel_opens_stops_the_marker_when_its_bar_grows_and_the_tab_has_its_fill` failed before (the travel Running) and passes; the `stop()` or the `installEventFilter` taken out fails it; the `Resize` check taken out fails 12 others. The second case (collapsed and opened again inside the travel) has no test yet: step 7f-iv. 1475 passed |
| 184 | A step's "done when" named a mutant that fails nothing: "the filter's condition made `self.isVisible()` ... fails a named test" (step 7f-ii, written in `alfred-v2-lab`, found 2026-11-30 in `alfred-v2-base`; the third of its kind after 173 and 179) | Written from reasoning, not from a run: a marker on its way is in sight whenever its bar is, so the two conditions agree in every test there is | Found by the lead's run of the mutants before the step went out, which is the rule since 179; the "done when" was written again from the run, and the case that tells the two apart (a parent resized out of sight) went onto step 7f-iii, with `return True`, which fails nothing either |
| 185 | The lead sent an agent its step while the lead's own check of the step before was still running (2026-11-30 in `alfred-v2-base`, row 142): the agent began on a tree whose check had not ended and saw the lead's scratch copy beside its own | The message and the command were given in one block, and an agent starts at once | No harm: the check passed and the agent touched nothing of the lead's and said what it saw. From here on the message goes out in the block after the check has ended |
| 186 | A step's "done when" named a result no run gives: "`set_pulsing(False)` out of `shutdown()` fails all five on the new line" (§1.9 step 4d, written in `alfred-v2-base`, found 2026-11-30 in `alfred-v2-core`; the fourth of its kind after 173, 179 and 184). And the line of the harness step 2a as written, `hasattr(PyQt6, "QtCore")`, is a `NameError` in the test's body | Both written from reasoning, not from a run: for the `shutdown()` end that mutant fails on the test's earlier line, so it never reaches the new one; and the test's module has no name `PyQt6`, only the fixture has | Found by the lead's runs on a copy before the steps went out. Step 4d's proof is another mutant, the pulse stopped and the dot at 1.0 with the pulse left wanted: 4 of 5 fail without the `hide()`, 5 of 5 with it. Step 2a asks `sys.modules["PyQt6"]`. Both results were written on the steps first; the old "done when" is left as written |
| 187 | The cure of the broken link lists a link to a pipe or a device too, and the loader would open it: a pipe with no writer waits for ever (found 2026-11-30 in `alfred-v2-core` by the backend agent in its own line of step 3b-ix; low: only a `*.md` name the owner linked to such a thing) | `_context_files()` keeps a link that does not lead to a folder, which is wider than "a link that leads nowhere"; a pipe that is not a link is left out, as `is_file()` says no | Open. The cure is decided and run on a copy by the lead: `p.is_symlink() and not p.exists()`; a test of the listing with a link to a pipe fails on today's line and passes with it, the suite passes. Step 3b-xviii |
| 188 | Problem 187 fixed: only a link that leads nowhere is one of the folder's files (§4 L1 step 3b-xviii, 2026-11-30 in `alfred-v2-core`) | As in 187 | `core/llm.py`, `_context_files()`: `p.is_symlink() and not p.exists()`. Proof: `test_a_link_to_a_pipe_is_no_file_as_a_pipe_named_like_one_is_not` failed before and passes; it asks the listing only, so a line put back does not hang the run; put back, it fails; the second half out fails the four link cases. 1494 passed |
| 189 | A context folder that can be listed and not entered (mode `r--r--r--`) with the owner's file in it answers "empty", so the sample would stand in for the owner's own file and nothing says so (found 2026-11-30 in `alfred-v2-core` by the lead, from the backend agent's note that `is_symlink()` in its line is held by no test; older than this chat) | `_context_files()` asks `is_file()` of each listed name; a name that cannot be looked at answers no, like a name that is no file, and the folder can still be listed, so `context_problem()` says "empty" | Open. Step 3b-xix: such a name is kept and found unreadable; the form `p.is_file() or not p.exists()` passes today's suite (the agent's run) and is to be run against a test of this case first |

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
| Closed-window fix, step 1 | 719 | 4 | `test_close_ends_capture.py` |
| Closed-window fix, step 2 | 724 | 5 | `test_close_quits.py` |
| Closed-window fix, step 3 | 727 | 3 | none (`test_close_quits.py`) |
| Session-state fix, step 1 | 730 | 3 | `test_session_state_truth.py` |
| Session-state fix, step 2 | 732 | 2 | none (`test_session_state_truth.py`) |
| Session-state fix, step 3 | 734 | 2 | none (`test_session_state_truth.py`) |
| Second bug check: follow-ups to the two fixes | 746 | 12 | none (9 in `test_session_state_truth.py`, 3 in `test_close_ends_capture.py`) |
| Double-click guard | 757 | 11 | `test_double_click.py` |
| A clean new meeting | 763 | 6 | `test_new_meeting_clean.py` |
| A failed call stays visible | 772 | 9 | `test_call_failure_visible.py` |
| The "recovered" event | 776 | 4 | none (`test_call_failure_visible.py`) |
| One deal per double-click | 778 | 2 | none (`test_double_click.py`) |
| An unchanged form is saved once | 785 | 7 | `test_save_deal_once.py` |
| A saved form is not carried over | 790 | 5 | none (`test_save_deal_once.py`) |
| Target guard | 797 | 7 | `test_target_guard.py` |
| A failed write does not hide the line | 802 | 5 | `test_store_failure_visible.py` (4), plus 1 in `test_call_failure_visible.py` |
| One target everywhere | 803 | 1 | none (`test_target_guard.py`: 2 added, 1 removed) |
| A failed meeting end is retried | 807 | 4 | none (`test_store_failure_visible.py`) |
| The model's price as a suggestion | 809 | 2 | none (`test_target_guard.py` rewritten: 8 to 10) |
| The Use button | 817 | 8 | none (`test_target_guard.py`) |
| The panel stops at the screen's bottom | 825 | 8 | `test_panel_fits_screen.py` |
| A new meeting unticks the levers | 829 | 4 | none (`test_new_meeting_clean.py`) |
| A new meeting empties the Smart Quoter | 832 | 3 | none (`test_new_meeting_clean.py`) |
| The tab scrolls on a capped panel | 848 | 16 | none (`test_panel_fits_screen.py`: 8 to 24) |
| One test over every control | 849 | 1 | none (`test_new_meeting_clean.py`) |
| The stop made at quit retries | 850 | 1 | none (`test_store_failure_visible.py`: one renamed, one new) |
| The opening bounce stays on the screen | 862 | 12 | none (`test_panel_fits_screen.py`: 24 to 36) |
| A tab always opens at its top | 867 | 5 | none (`test_panel_fits_screen.py`: 36 to 41) |
| A quit while listening, through the window and `main()` | 869 | 2 | none (`test_store_failure_visible.py`: 9 to 11) |
| The keyboard in a scrolled tab | 913 | 44 | `test_panel_keyboard.py` |
| The wheel over a dropdown | 942 | 29 | `test_wheel_over_dropdown.py` |
| The quiet microphone, step 1 | 955 | 13 | `test_quiet_microphone.py` |
| A tab opened by a button | 976 | 21 | `test_tab_opens_at_focus.py` |
| Pure silence (F12 step 2) | 989 | 13 | none (`test_quiet_microphone.py`: 13 to 26) |
| A tab opened with the mouse (6a-i) | 999 | 10 | none (`test_tab_opens_at_focus.py`: 21 to 31) |
| A stream that ends by itself (F12 step 3) | 1011 | 12 | none (`test_quiet_microphone.py`: 26 to 38) |
| The panel opened again (6a-ii) | 1032 | 21 | none (`test_tab_opens_at_focus.py`: 31 to 52) |
| Lost audio counted and logged (F12 step 4) | 1049 | 17 | `test_dropped_audio.py` |
| The opening without a jump (6a-vi) | 1061 | 12 | none (`test_tab_opens_at_focus.py`: 52 to 64) |
| Where the context is read from (L1 step 1) | 1083 | 22 | `test_context_location.py` |
| A toast and the focused control (6a-iii) | 1103 | 20 | `test_toast_keeps_focus_in_view.py` |
| The context folder made at start-up (L1 step 2) | 1115 | 12 | `test_context_folder_created.py` |
| The Privacy tab names the context folder (L1 step 3a) | 1128 | 13 | `test_privacy_context_line.py` |
| The window with no home folder (3a-i) | 1132 | 4 | none (`test_privacy_context_line.py`: 13 to 17) |
| The settings record who chose the folder (3c-i) | 1147 | 15 | none (`test_context_location.py`: 22 to 31; `test_context_folder_created.py`: 12 to 18) |
| No home folder: a message, not a traceback | 1157 | 10 | none (`test_config.py`: 70 to 77; `test_main.py`: 12 to 15) |
| The card by the settings' record (3c-ii) | 1162 | 5 | none (`test_privacy_context_line.py`: 17 to 22) |
| What is wrong with a context folder (3b-i) | 1184 | 22 | `test_context_problem.py` |
| An unreadable context file refuses a live start (3b-iv) | 1191 | 7 | none (`test_main.py`: 15 to 20; `test_context_problem.py`: 22 to 24) |
| The tab says there is no context (3b-ii) | 1203 | 12 | none (`test_privacy_context_line.py`: 22 to 34) |
| No context at all refuses a live start (3b-v) | 1210 | 7 | none (`test_main.py`: 20 to 25; `test_session.py`: 33 to 35) |
| The mouse rule on the tab bar (6a-v) | 1218 | 8 | none (`test_tab_opens_at_focus.py`: 64 to 72) |
| An unreadable per-user folder is not replaced by the sample (3b-iii) | 1229 | 11 | none (`test_context_location.py`: 31 to 41; `test_main.py`: 25 to 26) |
| A shorter screen keeps the focus in view (6a-vii) | 1255 | 26 | none (`test_screen_changes.py`: 35 to 61) |
| A refusal says which kind of folder (3b-viii) | 1264 | 9 | none (`test_session.py`: 35 to 42; `test_context_location.py`: 41 to 43) |
| No button narrower than its text (font step 2) | 1273 | 9 | `test_buttons_fit_text.py` |
| The harness holds what a test lets go of (the crash's fix) | 1281 | 8 | `test_harness_holds_widgets.py` |
| The motion switch (§1.9 step 2) | 1298 | 17 | `test_motion.py` |
| The switch follows the system's reduce-motion setting (§1.9 step 3) | 1313 | 15 | none (`test_motion.py`: 17 to 32) |
| Nothing runs under a window that has ended (§1.9 step 4) | 1321 | 8 | none (`test_motion.py`: 32 to 40) |
| The harness deletes a test's closed windows at its teardown (the pile-up line, step 2) | 1326 | 5 | none (`test_harness_holds_widgets.py`: 8 to 13) |
| A held button looks held (§1.9 step 5a) | 1335 | 9 | `test_pressed_buttons.py` |
| The quit request takes itself back (the quit-request line, step 2) | 1339 | 4 | none (`test_close_quits.py`: 8 to 12) |
| The pill answers the pointer (§1.9 step 5b) | 1350 | 11 | `test_pill_pointer.py` |
| The pill is not left lit after a collapse (§1.9 step 5c) | 1358 | 8 | none (`test_pill_pointer.py`: 11 to 19) |
| The bounce's overshoot written once (§1.9 step 2a) | 1362 | 4 | none (`test_motion.py`: 40 to 44) |
| A broken sample named as the sample (L1 step 3b-x) | 1366 | 4 | none (`test_context_location.py`: 43 to 46; `test_session.py`: 42 to 43, the lead's row) |
| The pill asks when its window moves (§1.9 step 5d) | 1378 | 12 | none (`test_pill_pointer.py`: 19 to 31) |
| `main()`'s line for a sample the variable names (L1 step 3b-xii) | 1381 | 3 | none (`test_main.py`: 26 to 29) |
| The harness answers for the cursor (§1.9 step 5e) | 1383 | 2 | none (`test_harness_holds_widgets.py`: 13 to 15) |
| The edge of the bounce check (§1.9 step 2b) | 1385 | 2 | none (`test_motion.py`: 44 to 46) |
| The quit request among a window's ends (§1.9 step 4b) | 1387 | 2 | none (`test_motion.py`: 46 to 48) |
| A hidden window shown again, a probe (§1.9 step 5f) | 1391 | 4 | none (`test_pill_pointer.py`: 31 to 41 collected, 6 of them strict expected failures that are not in this column) |
| A bounce half a pixel too long (§1.9 step 2c) | 1393 | 2 | none (`test_motion.py`: 48 to 50) |
| A pill shown again asks where the cursor is (§1.9 step 5g) | 1399 | 6 | none (`test_pill_pointer.py`: 41 collected as before; its 6 strict expected failures lost the mark and pass) |
| The Ctrl+C test says its net did not fire (the Ctrl+C line, step 6d) | 1399 | 0 | none (one assertion in `test_review_fixes.py`) |
| An open panel hidden and shown again (§1.9 step 5g-ii) | 1401 | 2 | none (`test_pill_pointer.py`: 41 to 43) |
| The veil itself (§1.9 step 6a) | 1406 | 5 | `test_veil.py` |
| One `once()` for three tests (the Ctrl+C line, step 6c) | 1406 | 0 | none (a helper in `fakes.py`) |
| The veil lets a click through and keeps to its parent (§1.9 step 6b) | 1410 | 4 | none (`test_veil.py`: 5 to 9) |
| The comments say what the stops are for (the Ctrl+C line, step 6e) | 1410 | 0 | none (comments) |
| The veil lifts on a tab switch (§1.9 step 6c) | 1415 | 5 | none (`test_veil.py`: 9 to 14) |
| A proof for the third test's stops (the Ctrl+C line, step 6f) | 1415 | 0 | none (on a copy) |
| The Tab walk under a lifting veil (§1.9 step 6d) | 1423 | 8 | none (`test_panel_keyboard.py`: 44 to 52) |
| A window that ends in the middle of a lift (§1.9 step 6e) | 1423 and 5 expected failures | 5 | none (`test_motion.py`: 50 to 55) |
| A stopped veil hides (§1.9 step 6e-ii) | 1429 | 1 | none (`test_veil.py`: 14 to 15; the 5 expected failures pass) |
| Less motion asked in the middle of a lift (§1.9 step 6e-i) | 1429 and 1 expected failure | 1 | none (`test_motion.py`: 55 to 56) |
| Whatever moves ends when less motion is asked (§1.9 step 6e-iii) | 1431 | 1 | none (`test_motion.py`: 56 to 57; the expected failure passes) |
| A click at a button during a lift (§1.9 step 6d-i) | 1432 | 1 | none (`test_panel_keyboard.py`: 52 to 53) |
| The needless `_play_out()` call out (§1.9 step 6e-vii) | 1432 | 0 | none |
| A click beside the controls during a lift (§1.9 step 6d-iii) | 1434 | 2 | none (`test_panel_keyboard.py`: 53 to 55) |
| The plain-parent click test holds its fade (§1.9 step 6b-ii) | 1434 | 0 | none |
| The focus at the lift itself (§1.9 step 6d-ii) | 1436 | 2 | none (`test_panel_keyboard.py`: 55 to 57) |
| Less motion asked while an animation runs backward (§1.9 step 6e-v) | 1437 | 1 | none (`test_motion.py`: 57 to 58) |
| A parent hidden and resized during a lift (§1.9 step 6b-i) | 1437 and 1 expected failure | 1 | none (`test_veil.py`: 15 to 16) |
| The veil follows a parent resized out of sight (§1.9 step 6b-iv) | 1438 | 0 (the expected failure passes) | none |
| A parent deleted in the middle of a lift (§1.9 step 6e-iv) | 1440 | 2 | none (`test_veil.py`: 16 to 18) |
| The plain-parent Tab test holds its fade (§1.9 step 6b-iii) | 1440 | 0 | none |
| The tab marker itself, used nowhere (§1.9 step 7a) | 1445 | 5 | `test_tab_marker.py` |
| A slide during a slide starts again (§1.9 step 7a-ii) | 1446 | 1 | none (`test_tab_marker.py`: 5 to 6) |
| The marker's fill as numbers (§1.9 step 7b) | 1448 | 2 | none (`test_tab_marker.py`: 6 to 8) |
| A sliding tab has no fill of its own (§1.9 step 7b-i) | 1449 | 1 | none (`test_tab_marker.py`: 8 to 9) |
| The marker's picture (§1.9 step 7a-i) | 1450 | 1 | none (`test_tab_marker.py`: 9 to 10) |
| The marker under a sibling, a click passes (§1.9 step 7a-iii) | 1451 | 1 | none (`test_tab_marker.py`: 10 to 11) |
| The marker slides on a tab switch (§1.9 step 7c) | 1455 | 4 | none (`test_tab_marker.py`: 11 to 15) |
| A press wins while the tab slides (§1.9 step 7b-ii) | 1456 | 1 | none (`test_tab_marker.py`: 15 to 16) |
| The checked fill off while the marker travels (§1.9 step 7c-i) | 1459 | 3 | none (`test_tab_marker.py`: 16 to 19) |
| The end of a slide is the stylesheet's own picture (§1.9 step 7d) | 1460 | 1 | none (`test_tab_marker.py`: 19 to 20) |
| A second switch starts from where the marker is (§1.9 step 7e) | 1462 | 2 | none (`test_tab_marker.py`: 20 to 22) |
| Less motion asked in the middle of a slide (§1.9 step 7e-i) | 1463 | 1 | none (`test_motion.py`: 58 to 59) |
| The window deleted in the middle of a slide (§1.9 step 7e-ii) | 1465 | 2 | none (`test_tab_marker.py`: 22 to 24) |
| A window that ends in the middle of a slide, by the five ends (§1.9 step 7e-iii) | 1470 | 5 | none (`test_motion.py`: 59 to 64) |
| The marker's round corners (§1.9 step 7a-iv) | 1472 | 2 | none (`test_tab_marker.py`: 24 to 26) |
| The marker takes no click even on top (§1.9 step 7a-v) | 1473 | 1 | none (`test_tab_marker.py`: 26 to 27) |
| The marker's radius in the panel (§1.9 step 7a-vi) | 1474 | 1 | none (`test_tab_marker.py`: 27 to 28) |
| A tab switched while the panel opens (§1.9 step 7f-i; an expected failure until step 7f-ii) | 1475 | 1 | none (`test_tab_marker.py`: 28 to 29) |
| The marker gives up when its bar is resized (§1.9 step 7f-ii; the expected failure passes) | 1475 | 0 | none |
| A panel collapsed during a slide and opened again inside it (§1.9 step 7f-iv) | 1476 | 1 | none (`test_tab_marker.py`: 29 to 30) |
| A parent resized on the marker's way, on a plain parent (§1.9 step 7f-iii) | 1477 | 1 | none (`test_tab_marker.py`: 30 to 31) |
| A parent moved leaves the travel running (§1.9 step 7f-v) | 1478 | 1 | none (`test_tab_marker.py`: 31 to 32) |
| A parent resized out of sight stops the travel as it is shown (§1.9 step 7f-vi) | 1479 | 1 | none (`test_tab_marker.py`: 32 to 33) |
| The resize that stops a travel reaches the parent (§1.9 step 7f-vii; step 7f-x added none) | 1480 | 1 | none (`test_tab_marker.py`: 33 to 34) |
| The teardown test's last gap, and the pulse test for each end (§3 harness line step 2; §1.9 step 4c) | 1480 | 0 | none |
| The teardown test says the name is off the package, and the pulse test hides before it shows (§3 harness line step 2a; §1.9 step 4d) | 1480 | 0 | none |
| A broken link is a file that cannot be read, and a broken sample is called the sample folder (§4 L1 steps 3b-ix and 3b-xv) | 1489 | 9 | none (`test_context_problem.py`: 24 to 30; `test_privacy_context_line.py`: 34 to 37) |
| Only a link that leads nowhere is kept, and the per-user folder is named under a broken sample (§4 L1 steps 3b-xviii and 3b-xvi) | 1494 | 5 | none (`test_context_problem.py`: 30 to 31; `test_privacy_context_line.py`: 37 to 41) |

The run time was between 3.5 and 9 seconds in the checkouts of 2026-11-26 and 2026-11-27, and 10.4 seconds for the 867 tests on 2026-11-28 in the `alfred-main` checkout (14.5 on the first run in a new `.venv`). The 913 tests of the `alfred-work` checkout took 12.0 seconds (14.1 for the first run of 869 in its new `.venv`). It stays short, because nothing waits on a network, a device or a fixed sleep.
