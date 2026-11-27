# Independent bug scan of ALFRED, 2026-11-27

## 1. What was reviewed and how

**Scope.** I read every line of `main.py`, `core/*.py` (`audio`, `config`, `llm`, `platform_support`, `quoter`, `session`, `store`, `stt`), `ui/*.py` (`bridge`, `dashboard`, `formatting`, `notch`, `tabs`, `theme`, `widgets`), `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`, `.env.example`, `.gitignore` and `context/context.md`. `ui/notch.py` was reviewed as it is in the working tree, including its uncommitted change. I read `tests/conftest.py`, `tests/fakes.py` and the parts of the test files named in section 5, and skimmed `features/` for intended behaviour.

**Not opened, as instructed:** `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md`, `PROJECT_WALKTHROUGH_AND_LESSONS.md`, `git log` and old diffs. This review had no knowledge of earlier findings, so some items below may already be known.

**How.** Reading first, then throwaway scripts under `.pytest_cache/tmp/scan/` (deleted afterwards), all run as
`TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python <script>`.
The optional packages `groq` and `sounddevice` were replaced by small stand-in modules placed in `sys.modules` (a fake `Groq` client and a fake `RawInputStream`); nothing touched the network, a microphone or a real key. `main.py` was started eight times, always with `ALFRED_DB_PATH` under `.pytest_cache/tmp/scan/`. Five runs exited on their own at startup (F9, F10 and three configuration checks). Three stayed up and were stopped by process id (79292 with SIGTERM, 79411 and 79600 with SIGINT); each was confirmed gone, and no process of this review was left running.

**Suite result.** `TMPDIR="$PWD/.pytest_cache/tmp" QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q` printed `825 passed`, before the review and again after it. Environment: Python 3.15.2, PyQt 6.12.1 (Qt 6.12.0), SQLite 3.54.1, macOS.

**What could not be checked.**

- Real Windows: `SetWindowDisplayAffinity`, the `keyboard` hook, `%APPDATA%` paths. F1 and F17 rest on reading plus what could be shown off Windows.
- A real microphone and PortAudio (device loss, macOS microphone permission), and the real Groq service. F12 rests on reading.
- A real display: every Qt run used the offscreen platform, so focus, multi-monitor behaviour and macOS panel behaviour were not exercised.
- Packaging: nothing was installed or built, so F16 is by reading.

**`git status --short` when I started**

```
 M PROJECT_JOURNAL.md
 M PROJECT_WALKTHROUGH_AND_LESSONS.md
 M TODO_CHECKLIST.md
 M ui/notch.py
?? tests/test_panel_fits_screen.py
```

**`git status --short` when I finished**

```
 M PROJECT_JOURNAL.md
 M PROJECT_WALKTHROUGH_AND_LESSONS.md
 M TODO_CHECKLIST.md
 M ui/notch.py
?? INDEPENDENT_BUG_SCAN_2026-11-27.md
?? tests/test_panel_fits_screen.py
```

## 2. Summary

17 findings: 1 High, 4 Medium, 12 Low.

| Id | Severity | Area | Title | Where | Evidence |
| :-- | :-- | :-- | :-- | :-- | :-- |
| F1 | High | Privacy, Windows | "Hidden from screen shares" covers only the main window; dropdown lists and tooltips are separate windows and stay visible | `ui/notch.py` `toggle_screen_share`; `core/platform_support.py` `set_capture_excluded` | By reading, partly reproduced |
| F2 | Medium | Privacy, threads | The window can say "Muted" while the microphone is open, because an older state from the worker thread overwrites a newer one | `ui/notch.py` `_attach_session`, `_show_session_state`; `ui/bridge.py` `_forward` | Reproduced |
| F3 | Medium | Core function, untrue text | Only the microphone is captured, every line is labelled "you", and the model is told "you" is the owner; the status says "Listening to client discussion" | `core/session.py` `build_session`, `_process`; `core/llm.py` `_INSTRUCTIONS`; `ui/notch.py` `STATE_VIEWS` | Reproduced |
| F4 | Medium | Money | "Copy Quote Summary" puts two unrelated prices in one client-facing text, and "Log Deal" ignores the quote it just recorded | `ui/tabs.py` `quote_summary`; `ui/notch.py` `log_deal_from_quote` | Reproduced |
| F5 | Medium | Money, wrong data saved | The last client's trade levers and quoter choices carry into the next meeting, so its deal is pre-filled and saved at the discounted price | `ui/notch.py` `_start_clean` | Reproduced |
| F6 | Low | Wrong data saved | A deal value the user typed is silently replaced when any lever is ticked or an AI target is accepted | `ui/notch.py` `_show_negotiated_value` | Reproduced |
| F7 | Low | Shutdown, data | SIGTERM, a crash or power loss leaves the meeting without an end time for ever; nothing repairs it at the next launch | `ui/notch.py` `run_app`; `core/session.py` | Reproduced |
| F8 | Low | Shutdown, data | An end-of-meeting write that fails while the app is quitting is never retried | `core/session.py` `stop` | Reproduced |
| F9 | Low | Crash | `ALFRED_DB_PATH=:memory:` ends in a traceback instead of the configuration message | `main.py` `main`; `core/store.py` `Store.__init__` | Reproduced |
| F10 | Low | Crash | One unreadable `.md` file in the context folder stops the app at startup with a traceback | `core/llm.py` `_read_capped`; `main.py` `main` | Reproduced |
| F11 | Low | Input parsing | A model reply whose JSON is slightly malformed is shown raw as the "say this next" cue | `core/llm.py` `parse_advice`, `_json_object` | Reproduced |
| F12 | Low | Untrue text, audio | A microphone that stops delivering audio is not noticed; the window keeps saying "Listening" | `core/audio.py` `SoundDeviceAudioSource` | By reading (logic simulated) |
| F13 | Low | Data, file handling | Any SQLite file with `user_version` 0 is accepted as ALFRED's and altered | `core/store.py` `_migrate` | Reproduced |
| F14 | Low | Wrong data saved | The advice record keeps the tips but not the cue, target or directive the user was actually shown | `core/session.py` `_process` | Reproduced |
| F15 | Low | Privacy on disk | An existing database file keeps loose permissions, and its new sidecar files inherit them | `core/store.py` `Store.__init__` | Reproduced |
| F16 | Low | Packaging | An installed copy has no context folder, looks for `.env` in site-packages, and installs top-level modules named `core`, `ui` and `main` | `pyproject.toml`; `core/config.py`; `main.py` | By reading |
| F17 | Low | Windows hotkey | The system-wide Ctrl+K has no guard against key repeat, so holding it flaps the notch | `core/platform_support.py` `HotkeyManager.register` | By reading, medium confidence |

## 3. Findings

### F1 (High) "Hidden from screen shares" covers only the main window

**What happens and to whom.** On Windows the owner shares their screen with a client and the notch says "Hidden from screen shares". The hiding is applied to one window handle. Qt shows every combo-box list and every tooltip in a separate top-level window, and those windows are never excluded. Viewers of the share therefore see a floating list such as "90% - Verbal Commit / 75% - In Negotiation / 50% - Discovery / 25% - Lead Qualified" when the owner opens the win-probability dropdown, and floating tooltips whenever the pointer rests on a control. The tooltips include "Starts microphone capture. Audio, the transcript and your context files are sent to Groq…" and "Removes WebGL preview pipeline · Saves engineering hours". Even the collapsed pill has a tooltip ("Expand (Ctrl+K)"), so simply resting the pointer at the top of the screen reveals the tool. The hidden copilot is disclosed while the app tells its user it is hidden.

**Where.** `ui/notch.py` `toggle_screen_share` (lines 530–544) and `showEvent` (548–554) pass only `self.winId()`. `core/platform_support.py` `set_capture_excluded` (34–65) acts on that one handle. The separate windows come from `ui/tabs.py` `_build_combo` (301–307 and 426–433) and the tooltips set in `ui/tabs.py` (89–94, 102, 261) and `ui/notch.py` (169, 724).

**Evidence: by reading, partly reproduced.** The effect on a real Windows capture could not be run here. `SetWindowDisplayAffinity` is documented as acting on one top-level window, and owned popups do not inherit it. What I could show off Windows is that the popups are separate top-level windows with their own native ids, and that only the notch's id is ever passed to the exclusion call:

```python
# offscreen; core.platform_support.set_capture_excluded replaced by a recorder that returns True
w = NotchWindow(store=store, session=session, settings=SimpleNamespace(hide_from_screen_share=True)); w.show()
w.show_tab(2); combo = w.deals.prob_combo; combo.showPopup(); pop = combo.view().window()
print(calls, int(w.winId()), pop.metaObject().className(), pop.isWindow(), pop is w, int(pop.winId()))
```

```
exclusion calls: [(1, True)] | notch winId: 1
footer: Hidden from screen shares | privacy: Hidden from screen shares.
prob_combo popup class: QComboBoxPrivateContainer isWindow: True visible: True is notch: False winId: 2
stage_combo popup class: QComboBoxPrivateContainer isWindow: True visible: True is notch: False winId: 3
exclusion calls now: [(1, True)]
```

Seven widgets carry tooltips, each shown in its own `QTipLabel` window. Confidence is high that these are separate native windows; the on-Windows result should be confirmed with a real screen share.

**Suggested fix.** Apply the same exclusion to every top-level window the app shows (for example an application event filter that calls `set_capture_excluded` on each popup and tooltip window when it is shown), or drop native popups and tooltips while hidden. Report "hidden" only if all of them succeeded.

### F2 (Medium) The window can say "Muted" while the microphone is open

**What happens and to whom.** Session state changes made on the GUI thread reach the window at once, but those made on the worker thread are queued. The window paints whatever state the event carries, so a queued older state can arrive after a newer one and stay on screen. If a transcription or advice request that was already in flight when the user muted fails at the moment the user un-mutes, the worker queues "error" then "muted"; the un-mute opens the microphone and shows "Listening"; then the queued "muted" is painted. The badge, footer, pill, status line and Mute button all say muted while audio is being captured and sent to Groq. It stays wrong until the next state change. The opposite case also occurs (the window says "Listening" while really muted), and after Stop the window can briefly go back to "Listening" until "stopped" arrives.

The timing is narrow: the failure has to land while the click is being handled, which includes opening the audio device. That is why this is Medium and not High; the consequence, when it happens, is the most serious kind for this app.

**Where.** `ui/notch.py` `_attach_session` line 176 connects `bridge.state` to `_show_session_state` (445–459), which trusts its argument. `ui/bridge.py` `_forward` (45–53) emits directly on the GUI thread and queued from other threads. The queued states come from `core/session.py` `_report` (267–288).

**Evidence: reproduced.** Public API only; a real `Session`, `Store` and `NotchWindow`, a fake microphone, and a transcriber that waits and then raises:

```python
class SlowFailingStt:
    def __init__(self): self.entered = threading.Event(); self.release = threading.Event()
    def transcribe(self, chunk):
        self.entered.set(); self.release.wait(10); raise TimeoutError("Request timed out.")

s = Session(store, audio=mic, transcriber=stt); w = NotchWindow(store=store, session=s); w.show()
w.start_listening(); app.processEvents(); stt.entered.wait(5); before = s._failures
w.privacy.mute_btn.click(); app.processEvents()       # the user mutes
stt.release.set()                                     # the old request now fails on the worker thread
while s._failures == before: time.sleep(0.01)
w.privacy.mute_btn.click()                            # the user un-mutes before the GUI handled that
for _ in range(5): app.processEvents(); time.sleep(0.02)
```

```
after Mute  : badge='● Muted' footer='● Mic: Muted' pill='Muted' ... || session.state='muted' session.muted=True mic open=False
after unmute: badge='● Muted' footer='● Mic: Muted' pill='Muted' status='🎤 Listening is muted' mute button='Resume listening' || session.state='listening' session.muted=False mic open=True
```

The mirror case (failure queued, then the user mutes) printed `badge='● Listening' footer='● Mic: On' ... || session.state='muted' session.muted=True mic open=False`.

**Suggested fix.** In `_show_session_state`, when a session is attached, treat the event only as a prompt and paint `self.session.state` as read at that moment, which is what `_show_session_error` and `_call_worked` already do.

### F3 (Medium) Only the microphone is captured and every line is labelled "you"

**What happens and to whom.** The live session is built with a single default-input microphone source. Its source tag is "mic", which the session maps to the speaker "you". Every transcript line is therefore stored and shown as "You: …", including anything the client says that the microphone picks up from the speakers, and the model is told in its instructions that `"you:"` is the agency owner. Advice is built on the premise that the owner said the client's words. With headphones the client is not heard at all. Meanwhile the status line reads "Listening to client discussion". The Privacy tab does say "System audio: Not captured yet", so the limit is acknowledged in one place, but the status line, the speaker labels and the prompt all say otherwise.

**Where.** `core/session.py` `build_session` line 325, `_SPEAKERS` line 22, `_process` lines 224–227; `core/llm.py` `_INSTRUCTIONS` line 23; `ui/notch.py` `STATE_VIEWS` line 50.

**Evidence: reproduced** with the stand-in `groq` and `sounddevice` modules, where the fake transcription returns a client's question:

```python
sess = build_session(Settings(groq_api_key="gsk_FAKE", db_path=db, chunk_seconds=1.0), store)
sess.start(threaded=False); stream.feed(1.0); sess.step()
```

```
audio source: SoundDeviceAudioSource source = mic device = None
transcript event: [('you', 'Could you build the platform in six weeks?')]
user message sent to the model: you: Could you build the platform in six weeks?
prompt line: You receive the latest transcript lines: "client:" is the prospect, "you:" is the agency owner.
stored transcript: [('you', 'Could you build the platform in six weeks?')]
```

**Suggested fix.** Until system audio is captured, label microphone lines neutrally (for example "call"), change the instructions to say the speaker is unknown, and change the status to "Listening to the microphone".

### F4 (Medium) "Copy Quote Summary" contains two unrelated prices

**What happens and to whom.** The Negotiation tab holds two pricing models that never meet: the Smart Quoter (services × timeline × retainer) and the margin guard (target minus levers). The text copied for the client contains both, so it can state a range of $41,760 – $54,288 and, two lines later, a "Live quote" of $18,500, or a range of $5,000 – $6,500 with a live quote nearly three times its top. The owner pastes this into a chat or email. "Log Deal to CRM & Pipeline" records the quote and then fills the deal value from the margin guard, so the deal never reflects the quote just produced. The docstring says the internal target is left out, but with no lever ticked the "Live quote" is the target.

**Where.** `ui/tabs.py` `quote_summary` (362–376); `ui/notch.py` `log_deal_from_quote` (305–308) and `copy_quote_summary` (380–383).

**Evidence: reproduced.**

```python
for box in w.negotiation.service_boxes: box.setChecked(True)
w.negotiation.timeline_combo.setCurrentIndex(2); w.negotiation.retainer_combo.setCurrentIndex(2)
w.copy_quote_summary(); print(QApplication.clipboard().text())
```

```
Quote range: $41,760 – $54,288 for FastAPI backend, Web application, 3D rendering (8+ weeks, retainer: 6 months)
Support: $2,400/mo
Live quote: $18,500
```

With one service: `Quote range: $5,000 – $6,500 for 3D rendering (2–4 weeks, retainer: None)` followed by `Live quote: $18,500`; then `log_deal_from_quote()` left the deal value at `$18,500`.

**Suggested fix.** Decide which number is the price. Either derive the target from the quote, or leave "Live quote" out of the summary when a service is selected and warn when it lies outside the quoted range.

### F5 (Medium) The last client's levers carry into the next meeting

**What happens and to whom.** `_start_clean` promises that nothing of the last client is carried into a new meeting. It resets the target and the live view but not the trade-lever checkboxes or the Smart Quoter choices. A second meeting therefore opens with the first client's concessions still applied: the live quote is $15,000, the deal form is reset to that value, and Save Deal on the Copilot tab (where the form is not visible) stores the new client's deal at the old client's discounted price. The pill still shows "Target: $18.5k", so nothing on the collapsed view hints at it.

**Where.** `ui/notch.py` `_start_clean` (412–427).

**Evidence: reproduced.**

```python
w.start_listening()
w.negotiation.lever_boxes["scope"].setChecked(True); w.negotiation.lever_boxes["logo"].setChecked(True)
w.deals.name_input.setText("Client A"); w.save_deal(); session.stop(wait=True)
w.start_listening(); w.save_deal()
```

```
meeting 1 deal: Client A 15000
meeting 2 after Start Listening -> levers checked: ['scope', 'logo'] | live quote: $15,000 | deal form: Live meeting $15,000 | services still ticked: ['3D rendering'] | pill: Target: $18.5k
meeting 2 Save Deal stored: Live meeting 15000 meeting 2
```

**Suggested fix.** In `_start_clean`, untick the levers and reset the quoter controls before resetting the deal form.

### F6 (Low) A typed deal value is silently replaced

**What happens.** Every recalculation of the margin guard writes its figure into the deal's value field. A value the user typed is lost when they tick any lever (even the one with a $0 price effect) or press "Use" on an AI suggestion, and Save Deal on the Copilot tab then stores the replaced value. `_start_clean` goes out of its way to keep a typed value, so the two paths disagree.

**Where.** `ui/notch.py` `_show_negotiated_value` (385–386), connected at line 151; triggered from `ui/tabs.py` `recalculate` (346).

**Evidence: reproduced.** After typing `$21,000`: ticking the retainer lever printed `$18,500`; typing `$21,000` again and pressing Use on a suggestion of $19,000 printed `$19,000`; Save Deal stored `Globex 19000`.

**Suggested fix.** Track whether the value field was edited by the user and stop mirroring the matrix into it once it was, as `_start_clean` already tries to.

### F7 (Low) A killed or crashed app leaves the meeting open for ever

**What happens.** Only SIGINT is handled. On SIGTERM (the default `kill`, and what many process managers send), a crash or power loss, the running meeting keeps `ended_at` NULL. The list of meetings whose end could not be written lives only in memory, and nothing at the next launch closes meetings left open, so the row looks like a meeting still in progress for ever.

**Where.** `ui/notch.py` `run_app` line 817 (SIGINT only); `core/session.py` `_unended` (line 54) and `_end_unended` (193–205); `core/store.py` has no repair step.

**Evidence: reproduced** with the real `main.py`, stand-in packages and a timer that presses Start Listening:

```
== run 1: start listening, then SIGTERM
pid 79292
STARTED True listening meeting 1
pid 79292 gone
meetings (id, ended?): [(1, False)]
== run 2: launch again (no listening), quit cleanly with SIGINT
pid 79411 gone
EXIT 0
meetings (id, ended?): [(1, False)]
== run 3 (control): start listening, then SIGINT
STARTED True listening meeting 2
pid 79600 gone
EXIT 0
meetings (id, ended?): [(1, False), (2, True)]
```

**Suggested fix.** Handle SIGTERM the way SIGINT is handled, and when the store opens, end any meeting that has no end time (for example at its last transcript's time).

### F8 (Low) A failed end-of-meeting write is not retried when quitting

**What happens.** Closing the window while listening calls `stop(wait=False)`, and `main.py` then calls `stop()`. That second call finds the helper thread still running, waits for it, and returns; the retry of failed end writes ("the last chance before the application quits") runs only when no helper is pending. If the helper's write fails, for example because the database is locked, the meeting is never ended. If the helper takes longer than the 10-second wait, `main.py` closes the store under it with the same result.

**Where.** `core/session.py` `stop` lines 167–172; `_finish` 174–191.

**Evidence: reproduced.**

```python
class FlakyStore:                      # end_meeting fails once with "database is locked"
    ...
class SlowAudio:                       # stop() takes 0.3 s, as releasing a device does
    ...
s = Session(FlakyStore(), audio=SlowAudio()); s.start()
s.stop(wait=False)                     # NotchWindow._end_capture
s.stop()                               # main.py
```

```
errors: ['database is locked'] | meetings ended in the store: [] | still queued in memory: [(1, 1795817826.410754)]
control (helper already finished before the final stop): ended = [1] queued = []
```

**Suggested fix.** After `pending.join(...)` in `stop`, call `_end_unended()` as the last branch does.

### F9 (Low) `ALFRED_DB_PATH=:memory:` crashes with a traceback

**What happens.** `Store` rejects `:memory:` with `ValueError`, which `main` does not catch; it catches `OSError`, `sqlite3.Error` and `RuntimeError` only. The user gets a traceback and exit code 1 instead of the one-line message and exit code 2 that every other bad path gets.

**Where.** `main.py` lines 24–29; `core/store.py` lines 122–123.

**Evidence: reproduced.** `ALFRED_DB_PATH=":memory:" .venv/bin/python main.py` ended with
`ValueError: Store needs a file path: every thread opens its own connection` and exit code 1. For comparison, a folder as the path printed `ALFRED: cannot open the database (Is a directory); check ALFRED_DB_PATH` and exit code 2.

**Suggested fix.** Reject `:memory:` in `load_settings`, or add `ValueError` to the `except` in `main`.

### F10 (Low) One unreadable context file stops the app at startup

**What happens.** With a key and the live packages present, `build_session` reads every `*.md` file in the context folder. A file the user cannot read (wrong permissions, a file locked by an editor on Windows) raises `OSError`, which nothing catches, so the app exits with a traceback before any window appears.

**Where.** `core/llm.py` `load_context` and `_read_capped` (52–63); `core/session.py` line 327; `main.py` line 31.

**Evidence: reproduced** with a context folder holding one `chmod 000` file, a fake key and the stand-in packages: `PermissionError: [Errno 13] Permission denied: '…/ctx/private.md'`, exit code 1.

**Suggested fix.** Skip a file that cannot be read with a warning that names it, or catch `OSError` in `main` and print the usual one-line message.

### F11 (Low) Malformed model JSON is shown raw as the cue

**What happens.** `_json_object` tries only the first `{` and a strict parse. A trailing comma, a reply cut off mid-object, prose containing a brace before the object, or single quotes all fall through to the plain-text path, which takes the first line as the cue. The "say this next" card then shows a code fence or a slab of raw JSON, and Enter copies it.

**Where.** `core/llm.py` `parse_advice` (72–94), `_json_object` (97–105).

**Evidence: reproduced.**

```
'```json\n{"cue": "Say hi", "target": 18500,}\n```' -> cue: '```json'
'{"cue": "A six-week MVP is achievable at $18,500.", "bullets": ["Confirm workflows"' -> cue: the same raw text
'Sure {draft}: {"cue": "Hold the price"}' -> cue: 'Sure {draft}: {"cue": "Hold the price"}'
"{'cue': 'Hold the price'}" -> cue: "{'cue': 'Hold the price'}"
```

**Suggested fix.** Ask Groq for JSON output (`response_format`), try each `{` in turn, and when the text looks like JSON but does not parse, show no advice instead of the raw text.

### F12 (Low) A microphone that stops delivering audio is not noticed

**What happens.** The capture callback ignores its `status` argument, no finished-callback is registered, and nothing checks `stream.active` or how long it has been since the last chunk. If the device is unplugged, or macOS denies microphone permission and delivers silence, the session sees "no chunk yet" for ever. The window keeps showing "● Listening", "Mic: On" and the pulsing dot.

**Where.** `core/audio.py` `start` (67–86), `read_chunk` (88–93), `_on_audio` (105–111).

**Evidence: by reading.** It needs a real device to observe. The logic was simulated with the stand-in stream marked inactive and delivering nothing: after 1.2 s with a 1 s chunk, `state: listening | errors: [] | stream.active: False`.

**Suggested fix.** In `read_chunk`, raise `AudioUnavailable` when the stream is no longer active or no audio has arrived for a few chunk lengths, so the existing error path shows it.

### F13 (Low) Any SQLite file with `user_version` 0 is taken over

**What happens.** Version 0 is treated as "empty or first prototype". Most SQLite databases made by other programs also have `user_version` 0. If `ALFRED_DB_PATH` points at one by mistake, ALFRED adds its tables, adds a `meeting_id` column to any existing table named `transcripts`, `advice` or `quotes`, switches the file to WAL and sets `user_version` to 2, without a word. The other program's own upgrade logic may then misfire, and ALFRED's later writes to the mismatched table fail.

**Where.** `core/store.py` `_migrate` (80–95), `_MIGRATIONS` (24–48).

**Evidence: reproduced.** A file with tables `notes` and `quotes(id, author, saying)`:

```
opened without complaint; schema version 2
tables now: ['advice', 'deals', 'meetings', 'notes', 'quotes', 'transcripts'] user_version 2 journal wal
```

**Suggested fix.** Set and check `PRAGMA application_id`, and at version 0 refuse a file that has tables other than the three prototype ones.

### F14 (Low) The advice record omits what the user was shown

**What happens.** The session stores `advice.bullets`, and the cue only when there are no bullets. The window shows the cue, the suggested target, the leverage and the rationale; the bullets are shown only when there is no rationale. The stored record of a call therefore does not contain the sentence the owner was told to say or the price that was suggested.

**Where.** `core/session.py` `_process` lines 233–234; `core/store.py` `log_advice` (181–185).

**Evidence: reproduced.** With a reply of cue "Hold the target.", two bullets, target 18500 and a rationale, the stored row was `['tip one', 'tip two']`.

**Suggested fix.** Store the whole advice (for example as JSON in a new column, with a migration), or at least put the cue first in the stored lines.

### F15 (Low) An existing database keeps loose permissions

**What happens.** The 0600 mode is applied only when the file is created, and 0700 only to a folder the store creates. A database restored from a backup, copied from another machine or created by another tool keeps its mode (commonly 0644 in a 0755 folder), and SQLite gives the new `-wal` and `-shm` files the same mode. Client transcripts are then readable by other accounts on the machine. On macOS the default location sits under `~/Library`, which is private, so this mainly affects a custom `ALFRED_DB_PATH`.

**Where.** `core/store.py` `Store.__init__` lines 125–127.

**Evidence: reproduced.**

```
pre-existing: {'old.db': '0o644', 'old.db-shm': '0o644', 'old.db-wal': '0o644'} dir 0o755
new: {'new.db': '0o600', 'new.db-shm': '0o600', 'new.db-wal': '0o600'} dir 0o700
```

**Suggested fix.** On POSIX, `chmod` the database file to 0600 on every open before SQLite opens it, or warn when its mode is wider.

### F16 (Low) An installed copy is missing its context and looks for `.env` in site-packages

**What happens.** `pyproject.toml` installs the packages `core` and `ui` and the module `main`. The default context folder is computed as the parent of `core/` plus `context`, and the env file as the folder of `main.py` plus `.env`. After `pip install .` both point into site-packages, where there is no `context` folder (it is not packaged), so the model is told "(no context files found)" while also being told to take prices only from the context, with no warning. The top-level names `core`, `ui` and `main` are generic enough to collide with other distributions, there is no `[build-system]` table, and no console entry point.

**Where.** `pyproject.toml` lines 26–29; `core/config.py` lines 38 and 66–67; `main.py` line 8; `core/llm.py` line 68.

**Evidence: by reading.** Nothing may be installed here. Running from a checkout, which is how the project is used today, is not affected.

**Suggested fix.** Either state that ALFRED runs only from a checkout and remove the setuptools table, or move the code under one package name, ship the sample context as package data, and warn in the window when no context file was loaded.

### F17 (Low) Holding the system-wide Ctrl+K flaps the notch

**What happens.** The in-window shortcut sets `setAutoRepeat(False)` with the comment "holding the keys must not flap the notch". When the `keyboard` package registers the system-wide hotkey, the in-window shortcut is disabled and the global one has no such guard. `keyboard.add_hotkey` fires on key-down events, and Windows sends repeated key-down events while a key is held, so holding Ctrl+K should toggle the notch open and shut repeatedly. The hotkey is also not suppressed, so Ctrl+K still reaches the foreground app (insert link, command palette), and every such press in another program toggles the notch.

**Where.** `core/platform_support.py` `HotkeyManager.register` line 121; `ui/notch.py` lines 38, 131–133 and 166.

**Evidence: by reading, medium confidence.** The `keyboard` package is not installed and runs only on Windows; the repeat behaviour is from my knowledge of that library, not from a run. Please confirm on Windows before acting.

**Suggested fix.** Debounce in the window: ignore a toggle that arrives within a few hundred milliseconds of the previous one, or toggle on key release (`trigger_on_release=True`).

## 4. Checked and found sound

- **No capture before consent.** `main.py` never starts the session; in run 2 above the app was launched and quit without a meeting row being created. Importing `sounddevice` at startup opens no stream.
- **Clean quit on Ctrl+C while listening.** Run 3 above: exit code 0 and the meeting ended.
- **Mute and stop release the device and drop buffered audio.** `Session.set_muted` and `_finish` stop the source before reporting the state; `SoundDeviceAudioSource.stop` clears the buffer and the queue. A result that arrives after mute, stop or a new meeting is dropped (`_process` checks `_capturing()` and the run token).
- **Lock order in `Session`.** `_lock` is never held while `_state_lock` is taken, and no lock is held across a join; I found no inversion (by reading). An un-mute racing a stop could reopen the microphone only if the two ran on different threads, and the window calls both from the GUI thread.
- **SQL.** Every statement uses bound parameters; no SQL is built from input.
- **Store.** One connection per thread, a single writer lock, safe `close()` from another thread. A newer schema is refused. A file that is not SQLite is refused and left byte-for-byte unchanged (checked). New database files, sidecars and a newly created folder are private (0600 / 0700).
- **Secrets.** `Settings.__repr__` masks the key; configuration errors never echo a value (checked with a bad key); provider errors are redacted if they contain the key; no log call includes the key or transcript text. `.env` and database files are in `.gitignore`.
- **Env file parsing.** BOM, `export`, quotes, trailing comments and malformed lines behave as documented. An invalid `ALFRED_HIDE_FROM_SCREEN_SHARE` stops the app with exit code 2 before any database file is created.
- **Model output.** Labels are plain text, so markup is shown literally. Lengths and counts are capped. A target that is NaN, infinite, negative, a boolean or above $10M is dropped; one below the floor is refused; no model price is applied without the user pressing "Use".
- **Quote arithmetic.** All 63 combinations of services, timeline and retainer were compared with exact decimal arithmetic. The only differences are six cases where a true half-dollar is truncated ($9,062.50 shown as $9,062); there is no floating-point error.
- **Money formatting and parsing.** `money_short` at the thousand and million boundaries, and `parse_money` with commas, cents, junk and oversized input, behave as their docstrings say.
- **Screen-share state of the main window.** Off Windows the app says "Visible in screen shares" and the toggle reverts; the state shown follows what the OS call returned. (F1 is about the windows this does not cover.)
- **Sample context.** The numbers in `context/context.md` match `core/quoter.py`, including the worked example.

## 5. Weak or misleading tests

- `tests/test_hardening.py::test_quote_summary_leaves_out_target_floor_and_concession` ticks a lever first, so the live quote differs from the target. With no lever ticked the summary contains `$18,500`, which is the target; the test would fail in that case. It does not prove what its name says (see F4).
- `tests/test_hardening.py::test_session_status_does_not_claim_system_audio` checks only the footer label. The status line "Listening to client discussion" is not examined (see F3).
- `tests/test_store_failure_visible.py::test_it_is_also_ended_by_the_stop_made_at_quit` makes the first stop with `wait=True`. The app's quit path makes it with `wait=False`, and on that path the retry is skipped (see F8).
- `tests/test_session_state_truth.py::test_a_reported_failure_cannot_overwrite_a_newer_mute_or_unmute` proves the ordering inside `Session` only. No test drives the window with a state queued from the worker thread, which is where F2 lives.
- `tests/test_new_meeting_clean.py` compares seven labels before and after a new meeting. The lever checkboxes, the live quote and the deal value are not among them (see F5).
- `tests/test_hardening.py::test_database_files_are_private_to_the_user` covers a newly created database only (see F15).
- `tests/test_review_fixes.py::test_a_microphone_that_fails_to_start_leaves_no_half_started_meeting` asserts that a meeting row exists and is ended. The name suggests no meeting is left; an empty, ended meeting is.
- `tests/test_platform_support.py` and the screen-share tests in `tests/test_notch_ui.py` run against a fake `ctypes.windll` and a patched `set_capture_excluded`. They prove the call is made with the right arguments for the main window, not that anything is hidden on Windows, and nothing covers popup or tooltip windows (see F1).
- `tests/test_notch_ui.py::test_shutdown_of_a_standalone_window` and `::test_quit_regression_about_to_quit_can_be_connected_to_shutdown` contain no assertion; they pass as long as nothing raises.
