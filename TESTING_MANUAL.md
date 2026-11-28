# ALFRED testing manual

Written 2026-11-28 against the working tree on top of commit `f9993e1`. It tells a developer who has never seen the code how to test every feature of ALFRED, which checks are already automated, which could be automated and are not, and which need a person.

Amended 2026-11-28 (the definition of APP under Conventions, and sections 1.4, 1.6 and 1.7). Since that day ALFRED reads the owner's context from a per-user folder and `main.py` makes that folder at start-up, so the APP command as first written made a folder in the tester's home, against this manual's own rule. Every command here that starts `main.py` for testing now also sets `ALFRED_CONTEXT_DIR`, and section 1.6 says where real context goes. Nothing else was revisited: the commit, the counts and everything outside those places are as first written. Amended again 2026-11-28 (section 1.5): the rehearsal script's settings now name its database and the sample context, because `load_settings(env={})` looked for `*.md` files in the real per-user context folder and stopped on an account with no home folder; the two sentences on the Privacy tab's card and the last sentence of that section are new.

**How this manual was made, and what that means for you.** Every file in `core/`, `ui/` and `main.py` was read in full, with `tests/conftest.py`, `tests/fakes.py` and the test files. Every command, setting name, label, limit and number below comes from the code or from something that was run while writing. What was run: the full suite (869 passed in 10.5 s), `main.py` and `ui/notch.py` on Qt's offscreen platform, and throwaway probe scripts against the real window, store and session. Nothing was run on a real display, with a real microphone, against Groq, or on Windows. Where a statement rests on reading only, or could not be checked, it says so at that place with the words **not verified**.

Environment the checks ran in: macOS, Python 3.15.2, PyQt6 6.12.1 (Qt 6.12.0), pytest 9.2.0, pytest-qt 4.5.0, SQLite 3.54.1.

## Contents

1. [Setup](#1-setup)
2. [Coverage overview](#2-coverage-overview)
3. [Feature by feature](#3-feature-by-feature)
4. [Edge-case index](#4-edge-case-index)
5. [Manual run sheet](#5-manual-run-sheet)
6. [Automation backlog](#6-automation-backlog)
7. [The hourly routine and the read-only scans](#7-the-hourly-routine-and-the-read-only-scans)
8. [Known open defects: do not report these as new](#8-known-open-defects-do-not-report-these-as-new)
9. [Reference: states, labels and limits](#9-reference-states-labels-and-limits)

## Conventions

| Mark | Meaning |
| :--- | :--- |
| **A** | Automated today. The test file is named; a test name is given where it helps you find the check. |
| **P-nn** | Could be automated and is not. The number points to the backlog in section 6, which names the fake and the fixture to use. |
| **M-AREA-n** | A manual case. Each has preconditions, steps and an expected result. |
| **Today / Intended** | Where a known open defect changes a result, the case gives both and names the checklist section (`TODO_CHECKLIST.md` §4, §4.1, §4.2, §4.3). Section 8 lists them all. |

The "Needs" column of a manual case says what it takes:

| Needs | Meaning |
| :--- | :--- |
| T | A terminal only. Works with `QT_QPA_PLATFORM=offscreen`; no display, key or microphone. |
| D | A real display, mouse and keyboard. No key or microphone: the app runs idle. |
| R | A real display plus the rehearsal script of section 1.5, which plays a scripted call through the real window, session and database. No key, microphone or network. |
| K | A real microphone, a real Groq key and the optional packages (section 1.6). |
| W | A Windows machine. |
| H | Extra hardware or a second program: a second monitor, a trackpad, a meeting app that shares the screen. |

Short names for the three ways to start ALFRED, defined in section 1.4 and 1.5: **APP** (`main.py` with its database inside the repo and the repository's sample context named), **PREVIEW** (`ui/notch.py`, the window alone) and **REHEARSAL** (the scripted call).

---

## 1. Setup

### 1.1 What you need

- The repository, and Python 3.12 or newer (`core/store.py` uses sqlite3's `autocommit` parameter; only 3.15.2 has ever been tried, see `TODO_CHECKLIST.md` §3).
- The test suite needs nothing else: no API key, microphone, network or login.
- A real call needs a Groq API key, a microphone and two optional packages (section 1.6).
- All commands are run from the repo root. The owner's rule is that nothing is read or written outside it, so every command below keeps temp files and the database inside the repo. Scratch files go under `.pytest_cache/manual-scratch/`, which git ignores.

### 1.2 Create the environment

Skip this if `.venv/` exists. Do not use `uv` (its cache is in the home folder).

```
mkdir -p .venv-tmp
TMPDIR="$PWD/.venv-tmp" python3 -m venv .venv
TMPDIR="$PWD/.venv-tmp" .venv/bin/python -m pip install --isolated --no-cache-dir -r requirements-dev.txt
rm -rf .venv-tmp
```

`requirements-dev.txt` installs PyQt6, pytest and pytest-qt. This recipe is the one recorded in `PROJECT_WALKTHROUGH_AND_LESSONS.md` ("How to run it today"); it was **not re-run** for this manual, because the environment already existed and nothing may be installed.

### 1.3 Run the test suite

1. Create the temp folder once (Python ignores a `TMPDIR` that does not exist):
   `mkdir -p .pytest_cache/tmp`
2. Run everything (about 11 seconds, expect `869 passed`):
   `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q`
3. Run one file, one test, or tests by keyword (all four forms were run):

```
TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q tests/test_quoter.py
TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q "tests/test_quoter.py::test_default_target_and_floor"
TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -k "double_click and mute"
TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q tests/test_double_click.py tests/test_save_deal_once.py
```

4. List the tests without running them, for per-file counts or exact test ids: add `--collect-only -q`.

Tests per file, from `--collect-only` on 2026-11-28:

| File | Tests | File | Tests |
| :--- | ---: | :--- | ---: |
| `tests/test_notch_ui.py` | 186 | `tests/test_pulse_dot.py` | 20 |
| `tests/test_config.py` | 70 | `tests/test_target_guard.py` | 18 |
| `tests/test_providers.py` | 68 | `tests/test_session_state_truth.py` | 16 |
| `tests/test_store.py` | 64 | `tests/test_call_failure_visible.py` | 14 |
| `tests/test_quoter.py` | 59 | `tests/test_new_meeting_clean.py` | 14 |
| `tests/test_review_fixes.py` | 48 | `tests/test_double_click.py` | 13 |
| `tests/test_hardening.py` | 41 | `tests/test_nonblocking_stop.py` | 13 |
| `tests/test_panel_fits_screen.py` | 41 | `tests/test_main.py` | 12 |
| `tests/test_screen_changes.py` | 35 | `tests/test_save_deal_once.py` | 12 |
| `tests/test_session.py` | 33 | `tests/test_listening_consent.py` | 11 |
| `tests/test_platform_support.py` | 32 | `tests/test_store_failure_visible.py` | 11 |
| `tests/test_pill_mode_text.py` | 10 | `tests/test_close_quits.py` | 8 |
| `tests/test_panel_sizing.py` | 8 | `tests/test_close_ends_capture.py` | 7 |
| `tests/test_best_practice_audit.py` | 5 | **Total** | **869** |

**What keeps the suite offline.** The `hermetic` fixture in `tests/conftest.py` runs for every test. It removes `GROQ_API_KEY` and every `ALFRED_*` variable, points `HOME`, `USERPROFILE` and `APPDATA` at a temp folder, changes into a temp working directory, makes `import groq`, `import sounddevice` and `import keyboard` fail, blocks socket connections (a test that tries one fails), and fails any test that leaves a thread running. `pyproject.toml` turns a leaked SQLite connection into a failure (`error::ResourceWarning`).

**The offscreen platform.** `tests/conftest.py` sets `QT_QPA_PLATFORM=offscreen` if it is not set, so the variable on the command line is a belt beside the braces. On this platform Qt has one 800 × 800 screen, uses the Fusion style, and reports a double-click interval of 400 ms (all three measured here). Two lines it prints are harmless: `This plugin does not support raise()` and `qt.qpa.fonts: Populating font family aliases took … ms`. What offscreen cannot show: whether the window is really on top, really focused, really hidden from a screen share, or drawn as designed. That is why sections 3 and 5 keep manual cases.

A test run on a real display platform has never been tried and is **not verified**; the screen tests patch `QApplication.primaryScreen`, so there is little to gain.

### 1.4 Start the app for a manual session

The default database is `alfred.db` in the per-user data folder (`~/Library/Application Support/ALFRED` on macOS, `%APPDATA%\ALFRED` on Windows, `~/.local/share/alfred` elsewhere), which is outside the repo. For testing, always name a database inside the repo.

Since 2026-11-28 a start of `main.py` also makes the per-user context folder, `context` inside that data folder, as the place for the owner's real context files; it and the data folder above it are made for the owner only (mode 0700). That is outside the repo too. When `ALFRED_CONTEXT_DIR` is set, start-up makes no folder at all, whatever the variable names. So for testing always set it as well: `$PWD/context` is the repository's sample (demo services and prices), which is also what a start with no real context file reads.

| Name | Command | What you get |
| :--- | :--- | :--- |
| **APP** | `mkdir -p .pytest_cache/manual-scratch` then `ALFRED_DB_PATH="$PWD/.pytest_cache/manual-scratch/alfred.db" ALFRED_CONTEXT_DIR="$PWD/context" .venv/bin/python main.py` | The real application. Reads `.env` beside `main.py` if there is one, opens the database, makes no folder, shows the pill. Without a key and the optional packages it is idle: every tab works, Start Listening is disabled. |
| **PREVIEW** | `.venv/bin/python ui/notch.py` | The window alone: no database, no session, the mockup's sample text, badge `● Demo`, "Deals DB Offline". Touches no disk. |
| **APP, offscreen** | Put `QT_QPA_PLATFORM=offscreen` in front of the APP command | The same process with no window on screen; for the terminal-only cases (start-up errors, exit codes, signals). |

To stop it: press Ctrl+C in the terminal that started it. The window has no quit control of its own (open item, `TODO_CHECKLIST.md` §1.1). From another terminal, or for a background start, keep the process id and send the same signal:

```
QT_QPA_PLATFORM=offscreen ALFRED_DB_PATH="$PWD/.pytest_cache/manual-scratch/alfred.db" \
  ALFRED_CONTEXT_DIR="$PWD/context" .venv/bin/python main.py &
pid=$!
sleep 3; kill -INT $pid; wait $pid; echo "exit=$?"      # expect exit=0
```

This was run, and run again on 2026-11-28 with the context variable: exit code 0, a 32,768-byte `alfred.db` with mode `-rw-------`, schema version 2, WAL mode, no meeting row. Do not rely on `pkill -f 'python main.py'`; the venv interpreter can show under another process name.

**What a start creates (T).** The second start below leaves the context variable out on purpose, so both are given a scratch home inside the repo. Keep the `HOME=` part: without it the second start makes the folder in your own home.

```
home="$PWD/.pytest_cache/manual-scratch/home"; db="$PWD/.pytest_cache/manual-scratch/alfred.db"
mkdir -p "$home"
HOME="$home" QT_QPA_PLATFORM=offscreen ALFRED_DB_PATH="$db" ALFRED_CONTEXT_DIR="$PWD/context" .venv/bin/python main.py &
pid=$!; sleep 3; kill -INT $pid; wait $pid; echo "exit=$?"
find "$home" -type d -exec ls -ld {} \;      # expect one line: the scratch home itself
HOME="$home" QT_QPA_PLATFORM=offscreen ALFRED_DB_PATH="$db" .venv/bin/python main.py &
pid=$!; sleep 3; kill -INT $pid; wait $pid; echo "exit=$?"
find "$home" -type d -exec ls -ld {} \;      # expect drwx------ on ALFRED and on ALFRED/context
rm -rf "$home"
```

This was run on 2026-11-28 on macOS. With the variable: exit code 0 and nothing under the scratch home. Without it: exit code 0, and `Library/Application Support/ALFRED` and `ALFRED/context` both `drwx------`; `Library` and `Library/Application Support` were made on the way with the default mode, only because the scratch home was empty.

**Reading the database afterwards.** No `sqlite3` command-line tool is assumed. This one-liner was run:

```
.venv/bin/python -c "import sqlite3,sys; c=sqlite3.connect(sys.argv[1]); [print(r) for r in c.execute(sys.argv[2])]" \
  .pytest_cache/manual-scratch/alfred.db "SELECT id, title, started_at, ended_at FROM meetings"
```

Useful queries: `SELECT speaker, text, meeting_id FROM transcripts`, `SELECT bullets, meeting_id FROM advice`, `SELECT services, timeline, retainer, lo, hi, meeting_id FROM quotes`, `SELECT id, name, value, probability, stage, next_action, meeting_id FROM deals`. A meeting that ended properly has a number in `ended_at`; `None` means it was left open.

**A clean slate between cases:** stop the app, then `rm -f .pytest_cache/manual-scratch/alfred.db*` (the `-wal` and `-shm` sidecars exist only while the app runs or after a kill).

### 1.5 Rehearsal: a scripted call through the real window

Most of what happens during a meeting (the states, the pulsing dot, cues, the model's price, a failed call, Stop, a new meeting, quitting while listening) cannot be reached in APP without a key and a microphone. The script below is a scratch helper, not part of ALFRED. It builds the real `Session`, `Store` and window, and replaces only the three outside things: the microphone, the transcriber and the advisor. It makes no network call and opens no device.

Save it as `.pytest_cache/manual-scratch/rehearsal.py` (ignored by git) and delete it when you are done.

```python
"""Rehearsal: the real window, database and Session with a scripted microphone, transcriber and advisor.
No key, no microphone, no network. Run from the repo root. Scratch file, not part of ALFRED."""
import os, sys, time
from pathlib import Path

sys.path.insert(0, os.getcwd())
from core.audio import AudioChunk
from core.config import load_settings
from core.llm import Advice
from core.session import Session
from core.store import Store
from ui.notch import run_app

PACE = float(os.environ.get("REHEARSAL_PACE", "4"))  # seconds between "chunks"
SCRIPT = [  # (what is "heard", what the "model" answers; an exception is raised; "" is silence)
    ("Could you build it in six weeks?", Advice(cue="Six weeks works at $18,500.", bullets=("Confirm scope",),
        leverage="High", directive="Hold the target.", rationale=("Firm deadline.",), sources=("context.md",))),
    ("Our budget is nearer fifteen.", Advice(cue="We can look at scope.", target=16000)),
    ("Could you do nine thousand?", Advice(cue="Not at that price.", target=9000)),
    ("Hello, are you there?", RuntimeError("simulated network failure")),
    ("", None),
    ("A-very-long-unbroken-word-" + "x" * 200 + " and <b>markup</b> 🙂 déjà vu", Advice(cue="Say 🙂 – déjà vu " + "y" * 500)),
]


class Mic:
    def __init__(self):
        self.open, self.due = False, 0.0

    def start(self):
        if os.environ.get("REHEARSAL_MIC_FAILS"):
            raise RuntimeError("simulated: no input device")
        self.open, self.due = True, time.monotonic() + PACE

    def read_chunk(self):
        if not self.open or time.monotonic() < self.due:
            return None
        self.due += PACE
        return AudioChunk(b"\0\0")

    def stop(self):
        self.open = False


class Script:
    def __init__(self):
        self.step = -1

    def transcribe(self, chunk):
        self.step += 1
        return SCRIPT[self.step][0] if self.step < len(SCRIPT) else ""

    def advise(self, transcript):
        answer = SCRIPT[self.step][1]
        if isinstance(answer, Exception):
            raise answer
        return answer


script = Script()
db = Path(".pytest_cache/manual-scratch/rehearsal.db")
# Both paths are named, so nothing is looked up in the home folder; `context` is the repository's sample.
# `env` stands in for the real environment and no `.env` is read: a key of yours cannot get in.
settings = load_settings(env={"ALFRED_DB_PATH": str(db), "ALFRED_CONTEXT_DIR": "context"})
with Store(db) as store:
    session = Session(store, audio=Mic(), transcriber=script, advisor=script)
    try:
        code = run_app(store=store, session=session, settings=settings)
    finally:
        session.stop()
sys.exit(code)
```

**REHEARSAL** = `.venv/bin/python .pytest_cache/manual-scratch/rehearsal.py`. Quit with Ctrl+C, as for APP.

During a rehearsal the Privacy tab's `CONTEXT FILES` card says that the sample is in use and that `ALFRED_CONTEXT_DIR` set it, and names no folder. That is the script's doing and not a defect: it names the repository's sample itself so that nothing in your home folder is looked at, and the scripted "model" is sent no context at all.

What it plays once you press Start Listening, one step every `REHEARSAL_PACE` seconds (4 by default):

| Step | "Heard" | "Model" answers | What the window must show |
| ---: | :--- | :--- | :--- |
| 1 | Could you build it in six weeks? | A cue, leverage High, a directive, one rationale line, one source | Cue "Six weeks works at $18,500.", badge `High`, transcript `You: “Could you build it in six weeks?”` |
| 2 | Our budget is nearer fifteen. | A cue and a target of 16000 | `AI suggests $16k` and a `Use` button beside `Target $18.5k` |
| 3 | Could you do nine thousand? | A cue and a target of 9000 | Toast "Ignored a suggested target of $9,000: below the agency floor."; no suggestion |
| 4 | Hello, are you there? | The call fails | Toast "Session error: simulated network failure"; pill `Error` with a steady red dot; status "Listening, but the last call failed"; header badge still `● Listening` |
| 5 | silence | nothing asked | About a second later than the pace (the worker waits 1 s after an error): the pill goes back to `Listening` and pulses |
| 6 | A 226-character word, markup, an emoji, accents | A 500-character cue with an emoji | The markup shown as typed, not rendered; the cue cut to 400 characters; the long word clipped at the card's edge (known, §4.1) |
| 7 on | silence for ever | | Nothing changes: `● Listening` stays on |

The step counter is not reset by Stop, so a second meeting continues the script where the first stopped. Restart the script to start over. `REHEARSAL_MIC_FAILS=1` in front of the command makes the microphone fail to open.

This script was run on the offscreen platform with a driver that pressed Start Listening and read the window after each step: every row above was seen, and the database held one meeting (ended), five transcript rows and four advice rows. Ending it with Ctrl+C, with a close request, and with the Stop button each left the meeting ended and exit code 0; ending it with `kill -TERM` left the meeting open with exit code 143 (the known defect of §4.2). It has **not** been run on a real display. The script as amended on 2026-11-28 was run again offscreen, with `HOME` pointed at a scratch folder and without that driver, so the rows above were not played again: once with nothing pressed and ended by Ctrl+C's signal (exit code 0, no meeting row), and once under a probe that printed its settings and read the card (the sample, named by the variable; no key, with a made-up `GROQ_API_KEY` in the shell; the same with no home folder).

### 1.6 What a real call needs

None of this was run for the manual (no installs, no key, no microphone, no network were allowed). The package names and versions are from `pyproject.toml`; the variables are from `.env.example` and `core/config.py`.

1. Install the optional packages into the project environment:
   `TMPDIR="$PWD/.pytest_cache/tmp" .venv/bin/python -m pip install --isolated --no-cache-dir "groq>=0.9" "sounddevice>=0.4.6"`
   On Windows add `"keyboard>=0.13.5"` for the system-wide `Ctrl+K`. `pyproject.toml` also declares these as extras (`ai`, `audio`, `hotkeys`, `live`), but it has no `[build-system]` table and `pip install .` has never been tried (`TODO_CHECKLIST.md` §2.1), so install by name.
2. Create `.env` beside `main.py`: `cp .env.example .env`, then `chmod 600 .env`. It is ignored by git. Fill in at least:
   - `GROQ_API_KEY=` your key (printable characters, no spaces, at most 512).
   - `ALFRED_DB_PATH=.pytest_cache/manual-scratch/call.db` (a relative path in `.env` is taken from the folder `.env` is in, so this stays inside the repo).
   - Your real context for the call (services, prices, the floor) goes in `*.md` files in one of two places, before you start: the per-user `context` folder that start-up makes when `ALFRED_CONTEXT_DIR` is blank (section 1.4; it is outside the repo), or a folder you name in `ALFRED_CONTEXT_DIR`, for example `ALFRED_CONTEXT_DIR=.pytest_cache/manual-scratch/context`, which stays inside the repo by the same rule. Never the repository's `context/`: it is the sample, git ignores everything in it but `context.md`, and a file put there is sent together with the sample's demo prices.
   - Leave the rest: `ALFRED_STT_MODEL=whisper-large-v3-turbo`, `ALFRED_LLM_MODEL=llama-3.3-70b-versatile`, `ALFRED_CHUNK_SECONDS=5`. Whether Groq still serves these two model ids is an open check (`TODO_CHECKLIST.md` §2.4); a wrong id shows as a "Session error" toast on the first chunk.
3. Start with `.venv/bin/python main.py`. The Start Listening button is enabled only when the key is set and both `groq` and `sounddevice` import.
4. macOS will ask for microphone permission for the terminal program on the first capture. What ALFRED shows when it is denied is **not verified**; by reading `core/audio.py` a stream that delivers silence or nothing is not noticed (§4.3, F12).
5. While listening, microphone audio (5-second WAV chunks), the last 12 transcript lines and every `*.md` file in the context folder in use go to Groq. The Privacy tab's `CONTEXT FILES` card says when that folder is the sample, and names it when it is your own. The Privacy tab and the Start Listening tooltip say that these are sent. Tell the other party before you record them; there is no written policy yet (`TODO_CHECKLIST.md` §4).
6. After the session, remove the key from `.env` or delete the file, and uninstall nothing unless you want to: the suite hides the optional packages from itself.

The real environment wins over `.env`, so `ALFRED_DB_PATH="$PWD/…" ALFRED_CONTEXT_DIR="$PWD/context" .venv/bin/python main.py` still works with a `.env` present, and makes no folder.

### 1.7 Windows

**Not verified:** the suite has never run on Windows, and no Windows branch has been reached except by patching `sys.platform` (`TODO_CHECKLIST.md` §3). By reading the walkthrough and the code:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
$env:QT_QPA_PLATFORM = "offscreen"; .venv\Scripts\python -m pytest -q
$env:ALFRED_DB_PATH = "$PWD\.pytest_cache\manual-scratch\alfred.db"; $env:ALFRED_CONTEXT_DIR = "$PWD\context"; .venv\Scripts\python main.py
```

The first Windows run of the suite is itself a test (section 5, part E). Report every failure: it is new information.

<!-- APPEND -->
