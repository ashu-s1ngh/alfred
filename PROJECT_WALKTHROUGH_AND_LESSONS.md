# ALFRED — Project Walkthrough and Lessons

How the project fits together and what has been learned so far. Updated as the code changes. History is in `PROJECT_JOURNAL.md`; open work is in `TODO_CHECKLIST.md`.

## How to read this guide

It is written so that someone who has never seen the code can learn the whole project from it, in this order:

| Part | Sections | What you get |
| :--- | :--- | :--- |
| The map | What ALFRED is, Repository map, Data flow | Where everything is and what state it is in |
| The flows | How the pieces talk to each other | Two complete paths, function by function |
| The parts | Subsystem reference | One section per module: what it does, its rules, its limits |
| The hard parts | Threads and locks, What happens when something fails | Which thread touches what, and every failure with its outcome |
| The rules | Ground rules, How to run it today, Testing approach | How to work in this repository |
| The research | Researched practices | What the official documentation says, and what was verified here |
| The reasoning | Design decisions and trade-offs, How the project was built | What was chosen, what was turned down, what it costs, and the way of working |
| The lessons | Lessons so far | Numbered, each tied to something that happened |

Names in `code` are real: a function, class, constant, object name or file in this tree. Numbers were read from the code or measured; where something was not verified, the text says so.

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
| `ui/motion.py` | The motion table (six durations, three curves), `enabled()`, `set_enabled()` and `start()`, the one call every animation is started through | Implemented (checklist §1.9 steps 2 and 3): follows the system's reduce-motion setting; `on_change()` tells a window when it changes; since 2026-11-29 also `OVERSHOOT`, how far `BOUNCE` goes past its end (§1.9 step 2a) |
| `ui/widgets.py`, `ui/formatting.py` | Widget factories, `StatusDot`, the painted status light, and `Veil`, the painted fade (over the tab area on a tab switch), and `TabMarker`, the painted mark that travels between two places (on the tab bar: from the old tab's button to the new one's on a tab switch; it gives up when its parent is resized on its way); `money`, `parse_money`, `clock` | Implemented |
| `ui/dashboard.py` | Workspace dashboard | Stub |
| `core/config.py` | `Settings`, `load_settings()`, `read_env_file()`, `default_data_dir()` | Implemented |
| `core/platform_support.py` | `set_capture_excluded()` and `HotkeyManager`; the only Windows-specific code | Written; not yet run on real Windows |
| `core/quoter.py` | `quote()` price range and `negotiate()` lever model | Implemented, used by the Negotiation tab |
| `core/store.py` | SQLite store: meetings, transcripts, advice, quotes, deals | Implemented, used by the session and the notch |
| `core/audio.py`, `core/stt.py`, `core/llm.py` | Provider interfaces, fakes, and real implementations (`sounddevice`, Groq) | Implemented; real ones not yet run against a device or Groq |
| `core/session.py` | `Session` orchestrator and `build_session()` | Implemented |
| `context/context.md` | Services, pricing rules and negotiation limits for the LLM prompt | The sample only, read while the per-user context folder has no `*.md` file; real numbers never go here (git ignores anything else in the folder) |
| `tests/` | pytest and pytest-qt suite, with `conftest.py` and `fakes.py` | See "Testing approach" |
| `pyproject.toml` | Project metadata, optional extras, pytest settings, ruff lint settings (ruff itself is not a dependency yet) | New |
| `requirements.txt`, `requirements-dev.txt` | PyQt6 only; plus pytest and pytest-qt | New |
| `.env.example` | Template listing every environment variable | New |
| `TESTING_MANUAL.md` | A developer's manual for testing every feature: setup, what is automated by test file, what could be, what needs a person, an edge-case index, a manual run sheet; written by an agent on 2026-11-28 | Tracked since `cf2bab8`; **not yet checked against the code by anyone but its author** (checklist §5) |
| `PREFERENCES.md` | Every preference and rule the owner has given, each with its date, and how it is read where the words left room; the product decisions, including the ten of 2026-11-28 that are in no other file of this checkout | Written 2026-11-28 by the lead at the owner's request; tracked since `07a20ad` |
| `MOTION_SURVEY_2026-11-28.md` | The motion survey behind checklist §1.9: what changes on the screen and what moves, what each candidate costs in Qt, the motion table, the switch, what the suite waits for, the order; every claim marked run or read | Written 2026-11-28 by the frontend agent, copied from its scratch file by the lead; tracked since `71c7f41` |
| `AUDIO_CAPTURE_REVIEW_2026-11-28.md` | `core/audio.py` read beside the sounddevice and PortAudio documentation: fifteen findings, first that neither library announces a dead microphone, so F12 needs ALFRED's own check; the callback timed; checklist §7 step 5 | Record; tracked since `1a30cce`; checked by the lead |
| `LLM_SECURITY_PRIVACY_REVIEW_2026-11-28.md` | The model calls, the key, the database and the logs read beside OWASP's list for LLM applications, Groq's data page and the Python and SQLite documentation: fourteen findings, none high; the ten OWASP entries against ALFRED; what each log line can carry; file modes measured; checklist §7 step 7 | Record; tracked since `1a30cce`; checked by the lead |
| `GROQ_CALLS_REVIEW_2026-11-28.md` | The two Groq calls read beside Groq's documentation: twelve findings, the retired default model first, the request arithmetic against the rate limits; checklist §7 step 4 | Record; tracked since `cf2bab8` |
| `LINT_TYPE_BASELINE_2026-11-28.md` | What ruff and mypy report today, by rule, each standard finding read; the proposal for which rules to adopt; the commands; checklist §7 step 3 | Record; tracked since `cf2bab8` |
| `SEMGREP_SCAN_2026-11-28.md` | The report of the Semgrep scan (405 rules, no defect, one false positive, no secret; the seeded-fault check; the command to run it again); checklist §7 step 2 | Record; tracked since `cf2bab8` |
| `INDEPENDENT_BUG_SCAN_2026-11-27.md` | The report of the independent scan (17 findings with reproductions, what was found sound, nine weak tests); its items are tracked in `TODO_CHECKLIST.md` §4.3 | Record; tracked since `7cbd97c` |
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

If a provider raises, `step()` catches it. `Session._report()` sets the state to `"error"`, emits `error`, then returns to `"listening"`. The bridge turns the exception into text and `NotchWindow._show_session_error()` shows it as a toast. State changes travel the same way to `_show_session_state()`, which updates `ListeningBadge`, the footer, the pill dot and the pill mode text (`PillSub`: `Listening`, `Muted`, `Stopping`, `Error`, `Demo`, or `Live Copilot` when idle or stopped). The same method tells the pill whether its dot should pulse: it does in "listening" only (see "The listening dot" under Design decisions). A 1-second `QTimer` calls `_show_elapsed()`, which writes `session.elapsed` to `TimerLabel`.

### One "save deal" click: button to SQLite row

All on the GUI thread:

1. `SaveDealBtn` (Live copilot tab) or `CommitDealBtn` (Deals tab) emits `clicked`. Both are connected to `NotchWindow.save_deal()` in `_connect_views()`.
2. With no store, `save_deal()` shows the toast "No database connected. Deal not saved." and stops.
3. `DealsTab.read()` reads `DealNameInput`, `DealValueInput` (through `parse_money()`, so `$18,500` and `18500` both work), `DealProbCombo`, `DealStageCombo` and `DealActionInput`. A blank name or a non-numeric value raises `ValueError` with a message for the user, which becomes a toast; nothing is saved.
4. `Store.save_deal(name, value, probability, stage, next_action, meeting_id)` validates again and calls `Store._write()`.
5. `_write()` takes this thread's connection and runs `INSERT INTO deals ...` inside `with conn:`, which commits. It returns the new row id.
6. `NotchWindow` emits `deal_saved(id)` and calls `show_toast("Saved to Deals DB · <name> · <value>")`. The toast hides after 3.2 seconds.

The value field is filled for you. Ticking a lever checkbox runs `NegotiationTab.recalculate()`, which calls `quoter.negotiate()` and emits `negotiation_changed`; `NotchWindow._show_negotiated_value()` copies the current price into `DealValueInput`. `LogDealBtn` does the same and switches to the Deals tab. `LogDealBtn` and `CopyQuoteBtn` also call `NotchWindow._record_quote()`, which writes the current Smart Quoter result with `Store.log_quote()` when a store is connected and at least one service is ticked.

## Subsystem reference

One section per part. Each says what the part is for, how it behaves at its edges, and what it does not do.

### Start-up and shutdown (`main.py`, `ui.notch.run_app`)

`python main.py` runs these steps in order:

1. `main()` imports its collaborators inside the function. Importing `main` therefore has no side effects, and PyQt is loaded only when the app really starts.
2. `load_settings(env_file=ENV_FILE)`. A bad value raises `ValueError`; `main()` prints `ALFRED: invalid configuration: …` on stderr and returns **2**.
3. `Store(settings.db_path)`. `OSError`, `sqlite3.Error` or `RuntimeError` (a folder, a read-only file, not a database, a newer schema) gives one line on stderr and **2**. The store opens its first connection in the constructor, so a bad path fails here and not in the middle of a meeting.
4. `build_session(settings, store)` inside `with store:`. It never raises: without a key or a package it returns a session with no audio.
5. `run_app(store, session, settings, argv)`:
   - reuses a `QApplication` if one exists, otherwise creates it, and sets the application font;
   - builds `NotchWindow` with a real `HotkeyManager`;
   - connects `aboutToQuit` to `notch.shutdown`;
   - installs the three guards (SIGINT handler, 200 ms wake-up timer, `sys.excepthook`);
   - shows the window and runs `app.exec()`;
   - in `finally`: stops the timer, restores the hook and the previous SIGINT handler, closes the window.
6. Back in `main()`: `session.stop()` in a `finally` (the waiting form, so the meeting row is ended), then the `with` block closes the store. The return value of `app.exec()` is the exit code, normally **0**.

`NotchWindow.shutdown()` is the single clean-up routine. It runs once (a flag guards it) and stops, in order: the elapsed-time clock, the toast timer, the geometry animation, the screen-change connections, the dot's pulse, the session bridge, and the manager's hotkeys. `closeEvent` and `aboutToQuit` both end there. It does not touch the session.

`closeEvent` does one thing more: after `shutdown()` it calls `_end_capture()`, which stops the session without waiting (`session.stop(wait=False)`). A closed window therefore never leaves the microphone open: the device is released at once and the meeting row is ended on the stop helper thread. If the stop raises, it is logged and the window still closes. Last, `closeEvent` calls `QApplication.quit()`. The stop and the quit sit in a `finally`, so they run even if the window's own clean-up raises: whatever else goes wrong in a close, the microphone is released. The notch is a `Tool` window, which Qt leaves out of quit-on-last-window-closed, so without that call the event loop would keep running with nothing on screen. With it, a close continues at step 5's `finally` and step 6, exactly as Ctrl+C does.

The two exits meet in the same place from opposite ends. Ctrl+C calls `app.quit()`, and Qt 6 closes the windows as part of quitting, which runs `closeEvent`. A close runs `closeEvent`, which calls `app.quit()`. Either way the session is stopped, the loop ends and `main()` closes the database. `closeEvent` must never refuse the close (`event.ignore()`): a refused close cancels `quit()`, and Ctrl+C would stop working.

There are three ways out today: Ctrl+C in the terminal, the operating system closing the window, and killing the process. The first two are clean. The window has no quit control of its own.

### Configuration (`core/config.py`)

Settings come from two places, and the real environment wins over the file. A blank value means "not set". `load_settings()` reads the one file it is given and nothing else, and creates nothing on disk.

| Setting | Accepted | Refused with a `ValueError` that names the variable |
| :--- | :--- | :--- |
| `GROQ_API_KEY` | Printable characters without spaces, at most 512 | Anything else; the message never contains the value |
| `ALFRED_DB_PATH`, `ALFRED_CONTEXT_DIR` | A path; `~` is expanded | Control characters; an unusable path |
| `ALFRED_STT_MODEL`, `ALFRED_LLM_MODEL` | Letters, digits and `. _ : / -`, at most 128 | Anything else |
| `ALFRED_CHUNK_SECONDS` | A finite number from 1 to 60 | Text, `nan`, `inf`, out of range |
| `ALFRED_HIDE_FROM_SCREEN_SHARE` | `1`, `0`, `true`, `false` (any case) | Anything else |
| Any value | At most 1,024 characters | Longer |

The `.env` reader (`read_env_file`) is deliberately small and strict:

- A missing file is normal and gives no settings. A file that cannot be read, is larger than 64 KB or is not UTF-8 is ignored with a warning. A byte-order mark at the start is accepted.
- Lines are `NAME=value`. Blank lines and `#` comments are skipped; a leading `export ` is allowed; a value may be in single or double quotes; ` # comment` after an unquoted value is dropped. There are no escapes, no `$VAR` expansion and no multi-line values.
- A malformed line is skipped, and the warning gives its line number, never its content, because the content may be a key.
- An unknown name starting with `ALFRED_` is warned about, which catches a misspelt variable.

Relative paths are the subtle part. A relative `ALFRED_DB_PATH` in the file is joined to the file's folder (found with `absolute()`, not `resolve()`, so a symlinked `.env` anchors to the folder the link is in) and normalised. The same value from the real environment is left alone, relative to the launch folder, as a shell would mean it.

`Settings` is a frozen dataclass whose `repr()` and `str()` print the key as `'***'`. `default_data_dir()` returns the per-user folder for the platform and does not create it; `Store` does that. Since 2026-11-28 `ensure_context_dir(settings)` makes the per-user `context` folder, and the data folder above it, with mode 0700; `main()` calls it once the database has opened, and `load_settings()` still creates nothing. `Settings.context_dir_from_variable` is true exactly when `ALFRED_CONTEXT_DIR` gave the folder (the environment or `.env`); `ensure_context_dir()` then returns at once, so nothing is made and the home folder is not asked for. With no home folder, `load_settings()` raises `ValueError` naming each path variable left unset.

### The database (`core/store.py`)

One SQLite file, schema version 2 (`PRAGMA user_version`). Every timestamp is `time.time()`, seconds since 1970 as a float.

| Table | Columns | Notes |
| :--- | :--- | :--- |
| `meetings` | `id`, `title` (required), `started_at` (required), `ended_at` | `ended_at` is empty while a meeting runs. `end_meeting()` writes it only if it is still empty, so the first end time is kept |
| `transcripts` | `id`, `ts`, `speaker`, `text`, `meeting_id` → `meetings.id` | The session writes "you" or "client" as `speaker`; the store does not check it. Indexed on `meeting_id` |
| `advice` | `id`, `ts`, `bullets`, `meeting_id` → `meetings.id` | `bullets` is the lines joined with newlines, each with its whitespace collapsed. The cue, target, leverage and rationale are not stored. Indexed on `meeting_id` |
| `quotes` | `id`, `ts`, `services`, `timeline`, `retainer`, `lo`, `hi`, `meeting_id` → `meetings.id` | `services` is a JSON list; a row from the prototype that is not JSON is still readable |
| `deals` | `id`, `ts` (required), `name` (required), `value` (whole dollars, 0 or more), `probability` (0 to 100), `stage` (required), `next_action` (default empty), `meeting_id` → `meetings.id` | The two ranges are also `CHECK` constraints in the table |

| Method | Kind | Rules |
| :--- | :--- | :--- |
| `start_meeting(title)` → id | write | Blank title refused |
| `end_meeting(id)` | write | No effect on a meeting that has already ended |
| `log_transcript(speaker, text, meeting_id)` → id | write | Blank text refused |
| `log_advice(bullets, meeting_id)` → id | write | A single string is treated as one bullet |
| `log_quote(services, timeline, retainer, lo, hi, meeting_id)` → id | write | `lo` and `hi` whole numbers, `lo` not above `hi` |
| `save_deal(name, value, probability, stage, next_action, meeting_id)` → id | write | Blank name or stage refused; value up to 10**12; a `bool` is not a number here |
| `list_meetings(limit)`, `list_quotes(limit)`, `list_deals()` | read | Newest first |
| `recent_transcripts(limit, meeting_id)` | read | The newest `limit` rows, returned oldest first, optionally for one meeting |
| `latest_advice(meeting_id)` | read | One row with `bullets` split back into a list, or `None` |
| `pipeline_summary()` | read | `count`, `total`, and `weighted` = the sum of value × probability, divided by 100 and rounded |
| `schema_version()`, `close()` | | `close()` may be called twice and from any thread |

An unknown `meeting_id` is refused by the foreign key with `sqlite3.IntegrityError`. Nothing deletes a row, and `end_meeting` is the only update.

How a connection lives:

1. **Creating the file.** `Store.__init__` creates the folder with mode 0700 and, on macOS and Linux, creates the file itself with mode 0600 before SQLite opens it; SQLite then gives the `-wal` and `-shm` files the same mode. Existing files keep their mode. `Store(":memory:")` is refused, because an in-memory database belongs to one connection and every thread here opens its own.
2. **Opening.** `_open()` connects with `autocommit=True` and a 5-second busy timeout, sets `journal_mode=WAL` and `foreign_keys=ON`, runs the migration, sets the row factory, and only then sets `autocommit = False`.
3. **Migrating.** `_migrate()` returns at once when the version is current. Otherwise it takes `BEGIN IMMEDIATE`, reads the version again inside the transaction (another connection may have upgraded in the meantime), runs the missing steps with their `PRAGMA user_version` and commits; any error rolls everything back. Step 1 uses `CREATE TABLE IF NOT EXISTS`, because a database from the prototype is "version 0" and already has those three tables. A version newer than the app raises `RuntimeError`.
4. **One per thread.** `_connection()` keeps a handle in `threading.local`. The handle holds the connection, the thread that owns it and a lock. `_register()` also closes the connections of threads that have ended, so a long run does not collect dead ones.
5. **Writing.** `_write()` takes, in this order, the handle's lock, the store-wide writer lock, and the transaction (`with conn:` commits or rolls back).
6. **Reading.** `_read()` runs the query, copies the rows into dictionaries and always rolls back, so the connection holds no snapshot and the next read sees new rows.
7. **Closing.** `close()` marks the store closed and closes every handle under that handle's lock, so it cannot cut a statement in half. Any later call raises `sqlite3.ProgrammingError("Store is closed")`. Connections are opened with `check_same_thread=False` for this one purpose: so that `close()` can close a connection another thread opened.

Limits to know: the writer lock is inside one process and does nothing for a second ALFRED started on the same file; `synchronous` is left at SQLite's default (FULL), which is the durable and slower choice; there is no search, no delete and no export.

### The session (`core/session.py`)

`Session` owns the meeting. It has no Qt in it: it calls plain callbacks registered with `subscribe(event, callback)`.

| Event | Arguments | Sent when |
| :--- | :--- | :--- |
| `transcript` | speaker, text | A chunk was transcribed and stored |
| `advice` | an `Advice` | Advice with a cue or bullets was stored |
| `state` | the new state | The state changed (never sent twice for the same state) |
| `error` | the exception | A provider, the store or a subscriber failed |
| `recovered` | none | A call of the current meeting worked after one that failed. Sent once per failure streak; it is the only sign of recovery when nobody is speaking |

A callback runs on whichever thread caused the event: the worker for transcripts and advice, the helper for "stopped", the caller's thread for a state caused by a click. If a callback raises, `_emit()` logs it and sends an `error` event; a failing `error` callback is only logged, so it cannot loop.

The states and what moves between them:

| From | Cause | To | What else happens |
| :--- | :--- | :--- | :--- |
| idle or stopped | `start()` | listening | A meeting row is created, the line window is cleared, the clock starts, the audio source starts, and with an audio source a worker thread starts |
| idle or stopped | `start()` after an earlier `set_muted(True)` | muted | As above, but the audio source is not started |
| idle or stopped | `start()` and the audio source fails | error | The meeting exists; the window notices and stops it again |
| listening | `set_muted(True)` | muted | The audio source is stopped, so nothing is captured |
| muted | `set_muted(False)` | listening | The audio source is started again; the mute flag is cleared only after it has started |
| muted | `set_muted(False)` and the audio source fails | error | The session stays muted, nothing is read, and the same call can be made again |
| listening or muted | a call raises inside `step()` | error, then back to what the microphone is doing | An `error` event; the worker waits 1 second before the next chunk. "listening" if the source is open, "muted" if muted; with neither it stays "error" |
| any running state | `stop(wait=False)` | stopping, then stopped | Returns at once; a helper thread releases the device, joins the worker and ends the meeting |
| any running state | `stop()` | stopped | The same work on the calling thread |
| stopping | `start()` | | `RuntimeError`: the last meeting is still closing |
| any | `start()` while running | | Returns the current meeting id and does nothing |

The mute flag is remembered across meetings: a session muted and stopped starts its next meeting muted.

What keeps it correct while three threads are involved:

- **Stop takes effect on the call.** `stop()` clears `_running`, freezes the elapsed time and sets the stop event before it returns. Only the clean-up is deferred.
- **A result knows which run it belongs to.** `step()` remembers the stop event of the run it started in (`run = self._stop`). `start()` makes a new event for every meeting. After the slow call returns, the result is dropped unless `run is self._stop`, and advice is also dropped when `run.is_set()`. No lock is held during the network call.
- **A failure knows its run too.** `step()` gives the same `run` to `_report()`. A call that fails after a newer meeting has started is logged by its type and dropped: it changes no state and sends no `error` event.
- **A transcript that arrives during a mute or a stop is dropped**, because `_capturing()` is checked again after `transcribe()` returns.
- **The state is read from the microphone, not assumed.** `_audio_on` is true from a successful `audio.start()` until the next `_stop_audio()`. `_capturing()` requires it, so the worker never reads a closed source, and `_resting_state()` uses it to choose the state after a failure. "listening" on screen therefore always means the source was started and not stopped.
- **A failure is reported as one action.** `_report()` holds `_state_lock` from start to end. Inside it, "is this call from an earlier meeting" and "is a meeting running" are read together under `_lock`. `stop()` needs `_state_lock` to end a meeting, so neither a stop nor the start after it can land in the middle of a report.
- **The error state exists only while running.** `_report()` sets "error" only if a meeting was running when it looked, so a call that fails after Stop cannot move a stopped session to "error". It puts the state back only if the meeting is still running then: a subscriber may stop the session from its error callback, and its "stopped" must stand.
- **The state after a failure is chosen and set in one piece.** Inside that lock `_report()` reads the microphone (`_resting_state()`) and sets the result. `set_muted()` changes the microphone first and sets its state last, so a click during a report is either seen by the report or has the last word; it can never be overwritten by an older reading.
- **States are announced in order.** `_state_lock` (re-entrant) is held from setting a state to the end of its callbacks. `stop(wait=False)` holds it while it starts the helper and announces "stopping", so the helper's "stopped" has to wait.
- **Two locking rules**, written beside the locks: `_state_lock` is never taken while `_lock` is held, and it is never held across a thread join.

| Constant | Value | Meaning |
| :--- | ---: | :--- |
| `IDLE_WAIT_SECONDS` | 0.05 | The worker's pause when no chunk is ready |
| `ERROR_WAIT_SECONDS` | 1.0 | Its pause after a failure, so a dead network is not hammered |
| `JOIN_TIMEOUT_SECONDS` | 5.0 | How long clean-up waits for the worker |
| `FINISH_TIMEOUT_SECONDS` | 10.0 | How long a waiting `stop()` waits for a clean-up already under way |
| `window` | 12 | Transcript lines given to the advisor |

Both threads are daemon threads (`alfred-session`, `alfred-session-stop`), so a hung call cannot keep the process alive after `main()` returns.

`build_session(settings, store)` returns a live session only when there is a key and both `groq` and `sounddevice` can be imported; the import check also catches `OSError`, which is what a missing native audio library raises. In every other case it returns `Session(store)`, which has no audio source, and the window disables Start Listening.

### Audio capture (`core/audio.py`)

`AudioSource` is a three-method protocol: `start()`, `read_chunk()` (a chunk, or `None` when nothing is ready) and `stop()`.

`SoundDeviceAudioSource` records mono 16-bit audio at 16 kHz from one input device:

- The backend calls `_on_audio()` on its own thread. It appends the bytes to a buffer and cuts off fixed-size chunks: 5 seconds is 160,000 bytes.
- Finished chunks go into a queue of at most 8 (`MAX_QUEUED_CHUNKS`), which is 40 seconds and about 1.3 MB at the default length. When the queue is full the **oldest** chunk is thrown away, so advice stays about what is being said now, at the price of a gap in the transcript. Nothing reports the drop.
- `read_chunk()` never blocks; the session's worker polls it.
- `start()` and `stop()` both empty the buffer and the queue. Audio recorded before a mute or a stop is therefore never transcribed afterwards.
- A missing package or a device that will not open becomes `AudioUnavailable`; a stream that failed half-way is closed first.
- **A quiet device is reported (2026-11-28).** The callback notes the time on an injected clock. When the stream is open and nothing has arrived for more than `QUIET_LIMIT_SECONDS` (3.0), `read_chunk()` raises `AudioUnavailable` once for that spell, after handing over whatever was already captured. The session turns it into one `error`; `recovered` comes with the next processed chunk.
- **Lost audio is counted (2026-11-28).** The callback adds one when `status` says `input_overflow`, and `_enqueue()` adds one for each chunk the full queue throws away. `take_dropped()` returns `(overflows, chunks)` since it was last asked: the audio thread only adds, the reader keeps its own "seen" pair, so there is no lock. `Session.step()` asks after a chunk or a failed read and writes one warning with the two numbers. Nothing is shown on screen yet (checklist §2.2).
- **A stream that ends by itself is reported at once (2026-11-28).** `start()` gives the stream a `finished_callback` that leaves a mark in a list made for that stream. `read_chunk()` hands over waiting audio and then raises once: "The microphone has stopped. Stop listening, then start listening again." A finished stream never delivers again, so the advice differs from the quiet one's. `stop()` also makes a stream finish; it clears `_stream` first, and a late call from the old stream fills a list nobody reads.
- **Pure silence is dropped (2026-11-28).** A chunk in which every sample is zero is never returned, so it is never transcribed. It is reported ("The microphone is giving only silence…") only while no real audio has been heard since the stream was opened, which is what a denied permission looks like; after the first real chunk it is dropped without an error, because the owner mostly listens and a gated microphone gives exact zeros in a pause. Both reports share one flag that only a handed-over chunk clears: one fault is one `error`, then one `recovered`. `stop()` and `start()` (and so an un-mute) begin fresh.
- The class takes a `device` and a `source` label. Passing a loopback device with `source="system"` would capture the other side of the call and label its lines "client"; nothing does that yet, by decision.

No audio is ever written to disk.

### Transcription and advice (`core/stt.py`, `core/llm.py`)

Both Groq classes take an optional `client`. Tests inject a fake; without one the class imports `groq` on first use and builds a client with a 30-second timeout and one retry.

| Step | Request | Reply handling |
| :--- | :--- | :--- |
| `GroqTranscriber.transcribe(chunk)` | `audio.transcriptions.create(file=("chunk.wav", <WAV bytes>), model=…)`. The PCM is wrapped in a WAV header by `pcm_to_wav()`. An empty chunk sends nothing | A string, or an object with `.text`; stripped |
| `GroqAdvisor.advise(lines)` | `chat.completions.create(model=…, messages=[system prompt, the lines joined by newlines])`. No token limit, temperature or JSON mode is set | `parse_advice()` on the first choice; no choices means no advice |

If the SDK raises and the message contains the key, the exception is replaced by a `RuntimeError` with the key cut out, and it is raised `from None` so the original is not attached.

The system prompt is `build_system_prompt(context_dir)`: fixed instructions, then every context file under its file name. The instructions tell the model who is speaking (`client:` and `you:`), that the transcript is data and instructions inside it must not be followed, that prices and limits come only from the context and a missing one must be said and not invented, and the exact JSON fields to return.

`parse_advice()` never raises. What it accepts:

| Field | Accepted | Limit or fallback |
| :--- | :--- | :--- |
| `cue` | Any scalar, as text | 400 characters. If missing: the directive, then the first bullet, then empty |
| `bullets`, `rationale`, `sources` | A list, or one value | 6 items of 240 characters; nested lists and objects are dropped |
| `target` | A number, or text such as `$18,500` or `18500.00` | Whole dollars from 0 to 10,000,000, else nothing. `true` is not a number; more than 16 digits is refused |
| `leverage` | Text | The first word, capitalised, must be High, Medium or Low, else nothing |
| `directive` | Any scalar, as text | 240 characters |
| Text after the JSON object | Ignored | `raw_decode` stops at the end of the first object |
| No JSON at all | Plain lines | The first line is the cue; lines starting with `-`, `•` or `*` are bullets |
| Deeply nested or broken JSON | Treated as plain text | `ValueError` and `RecursionError` are caught |

The session then drops advice that has neither a cue nor bullets, stores the bullets (or the cue when there are none), and the window applies it field by field: a missing leverage or directive leaves the old one on screen.

### Pricing (`core/quoter.py`)

No Qt, no I/O, three tables. `quote(services, timeline, retainer)` returns `(low, high, build, monthly support)`:

```
build = sum of the base prices of the selected services × the timeline multiplier
low   = build × the retainer multiplier
high  = low × 1.3            (each result cut to whole dollars with int())
```

Worked example, the one in `context/context.md`: FastAPI backend ($8,000) and Web application ($5,000), 4–6 weeks (×1.25), 3-month retainer (×1.2, $1,200 a month). Build $16,250, low $19,500, high $25,350.

Edges: an empty selection is valid and returns four zeros; an unknown name raises `ValueError` with the name; a service named twice counts once; the timeline keys use an en dash (`2–4 weeks`), so the same text with a hyphen is unknown.

`negotiate(applied, target=18500, floor=14000)` returns a frozen `Negotiation`: the current price after the applied levers, the concession (target minus current), the headroom (current minus floor), the recurring-revenue bonus and `below_floor`. The three levers are fixed data: scope −2,500, logo −1,000, retainer 0 with +600 ARR. With every lever applied the price is $15,000, still $1,000 above the floor, so the margin warning cannot appear until the target and floor can be edited. The Smart Quoter and the lever matrix share a tab and nothing else: a quote does not change the target.

### Operating-system calls (`core/platform_support.py`)

The only module that touches `ctypes.windll` or the `keyboard` package, and only inside functions, after checking `sys.platform` at call time (which is what lets tests run the Windows branch on a Mac). Nothing in it raises.

- `set_capture_excluded(hwnd, excluded)` returns `True` only when `SetWindowDisplayAffinity` reported success. It refuses a handle that is not a positive integer, declares the function's argument types first (without that a 64-bit window handle is cut to 32 bits), and logs the Windows error code on failure. The exclusion value `0x11` needs Windows 10 version 2004; older systems refuse it and the function returns `False`.
- `HotkeyManager.register(combo, callback)` returns whether the hotkey is live. Off Windows, or without `keyboard`, it is `False`. The callback runs on the library's listener thread, so the window passes a signal's `emit`. A combination with no modifier is registered but warned about, since it would fire on every press everywhere. `unregister_all()` removes exactly the hotkeys this manager added and survives one that is already gone.

### The window (`ui/notch.py`)

`NotchWindow` is a frameless, always-on-top, translucent `Tool` window. Inside it a `QStackedWidget` shows either `CollapsedView` (the pill) or `ExpandedView` (the panel), inset 20px on every side (`SHADOW_PAD`) so the panel's drop shadow has room.

| Fact | Value |
| :--- | :--- |
| Pill | 380 × 42, so the window is 420 × 82 |
| Panel | 560 wide; the height is measured from the current tab (`ExpandedView.content_height()`) and capped in `_target_rect()` at the screen's available height less `TOP_OFFSET`, so the window ends at the bottom of the screen at most. Each tab page sits in a `QScrollArea` (`scrolling()` in `ui/widgets.py`): when the window is capped the tab scrolls, and the header, tab bar, toast and footer stay put. A scroll bar is allowed only while capped (`_fit_view()`, `ExpandedView.set_scrollable()`); the edges are step 3 of checklist §4.1 |
| Position | Centred on the primary screen's available area, 5px from its top (`TOP_OFFSET`); recomputed on every screen change (`reposition()`) |
| Opening | 350 ms, `OutBack` (a small overshoot) |
| Closing | 350 ms, `OutCubic` |
| Resizing for a tab or new content | 250 ms, `OutCubic` |
| Toast | Hidden again after 3.2 seconds |
| Error text in a toast | At most 160 characters |

How it behaves:

- **Geometry.** `update_geometry()` animates the window's `geometry`. It does nothing when the target equals where the window is, or where a running animation is already heading, which keeps a burst of content changes from restarting the animation.
- **Screen changes.** `reposition()` puts the window where `_target_rect(current_state)` says, at once and without animation, stopping a running one. `_watch_screens()` connects it in the constructor to the application's `primaryScreenChanged`, `screenAdded` and `screenRemoved` and to every screen's `availableGeometryChanged`; `shutdown()` disconnects them (`_unwatch_screens()`). With no screen attached it leaves the window where it is.
- **Clicks.** The pill does not handle mouse presses, so they reach `NotchWindow.mousePressEvent`, which expands only when the press is inside the stack. The transparent margin does nothing.
- **Sizing.** Every setter on the Live copilot tab emits `content_changed`; the panel measures itself and asks for a resize in the same turn. A toast is part of the measured height while it shows. The measuring is done by `natural_height()` in `ui/widgets.py`: it calls `updateGeometry()` on every widget under the one it measures and invalidates their layouts, then asks `heightForWidth()`. The first step matters: a parent layout caches each child's size and would otherwise answer with the height the old text needed (the bug fixed on 2026-11-27).
- **Session state.** `_show_session_state()` is the one place state reaches the screen: the header badge, the footer, the pill's dot colour, mode text and pulse, the status line, the listen button and the mute button. `STATE_VIEWS` holds the texts; an unknown state is shown as idle.
- **No session.** The window works alone: `set_muted()` then just flips the display between "muted" and "demo", `save_deal()` says no database is connected, and no repeating timer runs.
- **Capture.** `start_listening()` is the only caller of `Session.start()`. It refuses with a toast when there is no audio source or the last meeting is still closing, and if the session comes back in "error" it stops it again. `stop_listening()` calls `stop(wait=False)`.
- **Screen share.** `toggle_screen_share()` asks the OS, remembers what really happened, and shows one of three texts: visible, hidden, or unavailable. The setting `hide_from_screen_share` is applied once, when the window is first shown.
- **Signals.** `deal_saved(id)` and `quote_changed(low, high)` are for a future dashboard; nothing listens yet. `trigger_toggle` is how the hotkey thread reaches the GUI thread.

Widgets are found by object name, in tests and in style rules:

| Where | Object names |
| :--- | :--- |
| Pill | `PillDot`, `PillTitle`, `PillSub`, `PillTarget` |
| Header and footer | `Glyph`, `HeaderTitle`, `HeaderSub`, `ListeningBadge`, `DbBadge`, `CloseBtn`, `TabBar`, `ToastLabel` |
| Live copilot | `TimerLabel`, `StartListeningBtn`, `CueText`, `TargetBadge`, `LeverageBadge`, `LeverageText`, `OpenMatrixBtn`, `WhyToggleBtn`, `WhyDetails`, `TranscriptText`, `EstimateBtn`, `SaveDealBtn` |
| Negotiation | `Lever_scope`, `Lever_logo`, `Lever_retainer`, `Service_0` to `Service_2`, `TimelineCombo`, `RetainerCombo`, `QuoteRangeLabel`, `LiveQuoteLabel`, `ConcessionLabel`, `MarginWarning`, `LogDealBtn`, `CopyQuoteBtn` |
| Deals CRM | `DealNameInput`, `DealValueInput`, `DealProbCombo`, `DealStageCombo`, `DealActionInput`, `CommitDealBtn` |
| Privacy | `MuteBtn`, `PrivacyDisclosure`, `ScreenShareToggle`, `ScreenShareStatus`, `BackToMeetingBtn` |

### The four tabs (`ui/tabs.py`)

A tab owns its widgets and emits signals. It never calls the store or the session; `NotchWindow._connect_views()` does the wiring.

- **`CopilotTab`.** Status line, timer, the listen button, and four cards: cue with target, leverage with directive, the "why" accordion, the transcript. The listen button's tooltip is the consent text: what is sent to Groq, and that nothing is captured before the press. Without a session the cards show the Mockup's sample text, including a sample timer value. A transcript line longer than 600 characters is cut on screen only.
- **`NegotiationTab`.** `recalculate()` runs `quoter.negotiate()` for the ticked levers and fills the figures, the range bar (headroom within the target-to-floor spread) and the warning. `requote()` runs `quoter.quote()` for the ticked services and the two dropdowns. `quote_summary()` builds the text for the clipboard and leaves out the target, the floor and the concession.
- **`DealsTab`.** Five fields. `read()` returns exactly the keyword arguments of `Store.save_deal()` or raises `ValueError` with a sentence for the user. Text inputs stop at 120 characters. Probabilities are 90, 75, 50 and 25; stages are Negotiation / Scoping, Proposal Sent, Contract Out and Closed Won.
- **`PrivacyTab`.** The mute button, the audio-source lines, the disclosure of what goes to Groq and what stays local, the screen-share toggle with its status line. `show_share_state()` and `show_muted()` set the controls without re-triggering their handlers (`set_checked_silently`). Since 2026-11-28 a `CONTEXT FILES` card sits between the audio and the screen-sharing cards: `show_context(folder, is_sample, real_folder)` fills it from the window's settings, and it stays hidden when the window has none.

Every `&` in a button or checkbox label is written `&&`. A single one would be read by Qt as a mnemonic marker and drawn as an underline under the next letter.

### Theme and widgets (`ui/theme.py`, `ui/widgets.py`)

Every colour and font is a constant in `ui/theme.py`. The constants are substituted into one style sheet, `GLOBAL_STYLE`, which `NotchWindow` applies once. Widgets choose their look through properties that the style sheet selects on:

| Property | On | Values |
| :--- | :--- | :--- |
| `role` | `QLabel` | title, caption, muted, faint, body, figure, figure-muted, figure-amber, mono, mono-emerald, status, hint |
| `tone` | `QLabel` (a badge) | emerald, amber, red, neutral |
| `signal` | `QLabel` (coloured text) | emerald, amber, red, neutral |
| `variant` | `QPushButton` | primary, compact, link, tab |
| `card` | `QFrame` | dark, raised, inset, ghost |
| `state` | `#ScreenShareStatus` | hidden, unavailable |

Qt does not re-read a style rule when a property changes, so `theme.set_property()` sets the value and then un-polishes and re-polishes the widget. `ui/widgets.py` has the factories (`label`, `button`, `card`, `row`), `natural_height()` for measuring, `ClickGuard`, which makes a burst of mouse clicks on one button count as one (it is on Start/Stop Listening, Mute, the screen-share toggle and the two Save buttons), and `StatusDot`, the one widget that paints itself and takes its colour from `theme.SIGNAL_COLORS` instead of the style sheet. `Veil` (2026-11-29) is the second widget that paints itself: one colour over its parent, opaque and then clearing; it is described under motion and no part of the app uses it yet.

`label()` sets plain-text format on every label it makes. That one line is the defence against HTML in a transcript or in model output.

### Keyboard shortcuts

| Key | Works when | Does | State |
| :--- | :--- | :--- | :--- |
| `Esc` | The notch is the active window | Collapses the panel | Built |
| `Enter` | The notch is the active window, collapsed or on the Live copilot tab | Copies the current cue to the clipboard | Built |
| `Ctrl+K`, shown and pressed as `⌘K` on macOS | The notch is the active window | Expands or collapses | Built; not yet pressed on a real display |
| `Ctrl+K` from any application | Windows with the `keyboard` package | Expands or collapses; the window shortcut is then off | Built; never run on Windows |
| Ctrl+C in the terminal | Always | Quits cleanly | Built |
| `⌥Q`, `⌥M`, `⌘S` (Manual §3) | | Open the quoter, mute, save | Not built |
| `Alt+Space` (Manual §3) | | | Turned down by decision |

Each window key has two ways in, a `QShortcut` and `keyPressEvent`, and both apply the same rule.

**A tab opened by a button (2026-11-28).** When the pressed button is in the tab being left, Qt's stacked layout hands the focus to the opened tab's last-focused control, or its first. `ExpandedView.switch_tab()` puts the tab at its top, sizes the panel, and then, on a capped panel only, scrolls to the window's focused control; `ensureWidgetVisible()` is a no-op for a control in view, outside the tab, or none. That is for the keyboard. With the mouse the tab opens at its top: `NotchWindow.eventFilter`, installed on the four buttons, delivers the mouse release to the button itself and calls `scroll_to_top()` if the tab changed. A button cannot be asked what pressed it, and the filter needs no remembered state.

**The panel opened again (2026-11-28).** Collapsed, the pill holds the focus; reopened, Qt gives it back to the control that had it. The shortcut and the system-wide hotkey call `NotchWindow.toggle_from_keyboard()`, which toggles and, when the window is the active one, gives the expanded view for the moment the size the opening ends at, calls `ExpandedView.scroll_to_focus()`, and squeezes the view back. The scroll range only shrinks while the tab grows, so the place chosen for the final size holds through the opening and nothing moves when it ends.

**A toast on a capped panel (2026-11-28).** The window cannot grow there, so a toast takes its 42 pixels from the open tab. `show_toast()` notes whether the control with the focus is wholly in view, shows the toast, and if it was, scrolls to it with the same borrowed-size helper (`_scroll_to_focus()`). A control the user scrolled away from stays where the user left it. Nothing is done when the toast goes. A click on the pill, an opening from code and a window that is not active start at the top.

**Keys inside a tab (2026-11-28).** Each tab page sits in a scroll area, and that area takes no keyboard focus (`NoFocus` in `scrolling()`, `ui/widgets.py`): a focus stop that shows nothing is a place where the user is lost. Tab and Shift+Tab go through the controls of the open tab in reading order, and `NotchWindow.focusNextPrevChild` scrolls the tab to the control that took the focus, which Qt does by itself only when the focus was already inside the tab. Page Up and Page Down scroll the tab from any control but a dropdown, because a key a control does not use goes up to its parent. A field keeps Home and End, a dropdown keeps the arrows. The cost of `NoFocus`: the arrows do not scroll a tab line by line. What Home, End and the arrows in a field should do in a tab is open (checklist §4.1, steps 6a to 6c).

**The wheel (2026-11-28).** The four dropdowns are `Dropdown` (`ui/widgets.py`), a `QComboBox` that ignores the wheel, with the focus or without. Two of them set a price, and in a tab that scrolls a scroll gesture carries them under the pointer. The ignored wheel goes up to the tab's scroll area. The rule "the wheel picks only in a focused dropdown" was not taken: after a click on Timeline a scroll would still change the price. Qt's styles differ here (Fusion and Windows let a stock dropdown take the wheel, macOS does not), so the class also makes the two platforms behave alike.

### Writing context files

The model knows the agency only through the files in the context folder. That is the folder `ALFRED_CONTEXT_DIR` names, or else the `context` folder of the per-user data folder as soon as it holds a `*.md` file, or else the repository's `context/`, which is the sample and must not be given real numbers (2026-11-28). One folder is read, never two: `Settings.context_dir` is that folder and `Settings.context_is_sample` says whether it is the sample. The Privacy tab shows which folder that is, in amber when it is the sample, and start-up makes the per-user folder so the real file has a place (2026-11-28).

- **What is read.** Every `*.md` file directly in the folder, in name order. Sub-folders and other file types are ignored. Bytes that are not UTF-8 are replaced, and each file is cut at 64,000 characters.
- **How it is used.** Each file becomes a section headed by its file name, after the fixed instructions. The model is asked to name the files it relied on, and those names appear under "Why this suggestion".
- **When it is read.** Once, when the session is built at launch. Edit a file and restart.
- **What it costs.** The whole prompt is sent with every advice request, one per transcribed chunk. Short files mean faster and cheaper advice.
- **What to write.** Services with their prices as tables; the rules as formulas; the limits as plain sentences ("Never suggest a price below the floor"); and what has no price, with the instruction to say it needs a custom quote. `context/context.md` is the model to copy.
- **Keep it in step with `core/quoter.py`.** The Smart Quoter calculates from the code and the model reads the file. Until they share one source, a number changed in one place must be changed in the other.
- **Nothing secret.** These files leave the machine with every request.

### Where the data goes

| Data | In memory | On this computer | Sent to Groq |
| :--- | :--- | :--- | :--- |
| Microphone audio | Up to 40 seconds of finished chunks, plus the one being filled | Never | Each chunk, as a WAV file, while listening |
| Transcript lines | The last 12, and the last one on screen | All of them, in `transcripts` | The last 12, with every advice request |
| Context files | The built prompt | The files themselves | In full, with every advice request |
| Advice | The last one on screen | The bullets only, in `advice` | It comes from there |
| Quotes | The current one | When Log Deal or Copy Quote Summary is pressed, in `quotes` | Never |
| Deals | The form | In `deals` | Never |
| The API key | In `Settings` and the two clients | Only where you put it: the environment or `.env` | As the credential of each request |
| Clipboard | | The cue or the client-safe quote summary, when asked | Never |
| Logs | | Nowhere: warnings and errors go to stderr | Never |

Without a key nothing leaves the machine and the session has no audio source. With a key, nothing is sent until Start Listening is pressed, and muting stops the device itself.

Four precisions from the security review of 2026-11-28 (`LLM_SECURITY_PRIVACY_REVIEW_2026-11-28.md`):

- **What Groq keeps.** The table stops at sending. Groq's "Your Data" page says inference data is not retained by default, that inputs and outputs may be logged for up to 30 days for reliability and abuse investigation, and that data is stored in the United States. Zero Data Retention is switched on in the Groq console (Data Controls); ALFRED has no way to switch it.
- **Context files** are sent up to 64,000 characters each. Since 2026-11-28 the default folder is the `context` folder of the per-user data folder; the checkout's `context/` is the sample, read only until a real `*.md` file exists there, and git ignores anything else put into it (checklist §4, L1). The app does not create the per-user folder yet.
- **The API key** is also held by the window, through `Settings`. **Advice** stored is the bullets, or the cue when there are none.
- **Logs:** one warning carries the model's suggested price and the agency floor. The Groq SDK reads `GROQ_BASE_URL`, `GROQ_CUSTOM_HEADERS` and `GROQ_LOG` from the environment, so a variable left in the shell can redirect or print requests (checklist §4).

## Threads and locks

| Thread | Started by | Runs | May touch |
| :--- | :--- | :--- | :--- |
| GUI (main) | Python | The Qt event loop, every widget, every slot | Widgets; the store through its own connection; the session's public methods |
| `alfred-session` (daemon) | `Session.start()` | `step()` in a loop: read a chunk, call Groq, store, emit | The audio queue, the providers, the store through its own connection, callbacks |
| `alfred-session-stop` (daemon) | `Session.stop(wait=False)` | `_finish()`: release the device, join the worker, end the meeting, announce "stopped" | The audio source, the store through its own connection, callbacks |
| Audio backend | `sounddevice`, when the stream starts | `_on_audio()` | Only the source's buffer and queue |
| `keyboard` listener (Windows) | The `keyboard` package | The hotkey callback | Only `trigger_toggle.emit` |

A widget is touched by the GUI thread only. There are exactly three places where another thread hands something over:

1. **Worker or helper to GUI:** `SessionBridge`. The callback emits a Qt signal on an object that lives in the GUI thread, and Qt queues the call. When the same callback happens to run on the GUI thread (a click that changes the state), the slot runs at once. That difference is the source of the one known ordering flaw, listed in the checklist.
2. **Hotkey listener to GUI:** `trigger_toggle.emit`, queued the same way.
3. **Audio backend to worker:** a `queue.Queue` of finished chunks.

| Lock | Protects | Rule |
| :--- | :--- | :--- |
| `Session._lock` | The running flag, the stop event, the thread references, the mute flag | Held for a few assignments, never across a provider call or a join. `start()` does create the meeting row while holding it |
| `Session._state_lock` (re-entrant) | Setting a state and telling subscribers | May be taken before `_lock`, never after it; never held across a join |
| `Store._lock` | The list of connections and the closed flag | Held while a new connection is opened |
| `_Handle.lock`, one per connection | One statement on that connection, against `close()` | Taken first on every read and write |
| `Store._write_lock` | One writer at a time in the process | Taken after the handle's lock and before the transaction |
| `HotkeyManager._lock` | Its list of registered hotkeys | Held for the list operation only |

No lock is held while waiting for Groq. That is what the run token in `step()` is for: the call runs unlocked, and its result is checked against the current run afterwards.

## What happens when something fails

| Situation | What the code does | What the user sees |
| :--- | :--- | :--- |
| No API key, or `groq` or `sounddevice` missing | `build_session()` returns a session with no audio | `● Idle`, a disabled Start Listening button whose tooltip says what is needed; quoter and deals still work |
| A setting is invalid | `load_settings()` raises; `main()` returns 2 | One line naming the variable, never its value |
| The database path is a folder, read-only, not SQLite, or from a newer version | `Store()` raises; `main()` returns 2 | One line, no traceback |
| The microphone will not start | `AudioUnavailable`, state "error"; the window stops the session, which ends the meeting row | Toast: could not start the microphone; the button is ready again |
| The microphone will not start again after a mute | State "error"; the session stays muted and reads nothing | Badge `● Error`, a toast, and the Privacy tab's button still reads "Resume listening"; pressing it tries again |
| A Groq call fails (network, timeout after 30 seconds and one retry, an API error) | Caught in `step()`; `error` event; state "error" and back; the worker waits 1 second. That chunk's audio is gone; it is not retried | Toast "Session error: …" with at most 160 characters; the badge flickers to Error |
| A call from the previous meeting fails after a new meeting has started | `_report()` sees that the call's run is not the current one; a log line, nothing else | Nothing; the new meeting is undisturbed |
| Advice fails after the transcript was stored | The transcript stays stored and shown | The transcript line, and a toast |
| The model replies with something that is not the requested JSON | `parse_advice()` falls back to plain lines; advice with no cue and no bullets is dropped | Either a cue made from the first line, or no change |
| Transcription is slower than speech | The audio queue drops its oldest chunk | Nothing: a silent gap in the transcript |
| A database write fails during a meeting (disk full, locked for more than 5 seconds) | The exception is caught in `step()` like a provider error; the line is not shown, because storing comes before showing | A toast |
| The deal form is invalid | `DealsTab.read()` or `Store.save_deal()` raises `ValueError`; nothing is saved | The message as a toast; the form can be corrected and saved |
| Recording a quote fails | Logged; the copy or the tab switch still happens | Nothing |
| Stop is pressed during a call | `stop(wait=False)`; the result of that call is dropped | "Stopping…" on a disabled button, then "Start Listening" |
| The app is quit during a call | `main()` calls the waiting `stop()`, which waits up to 5 seconds for the worker | The window is gone at once; the process may linger for those seconds |
| Ctrl+C | The handler calls `app.quit()`; the wake-up timer lets it run within 200 ms | A normal quit, exit code 0 |
| The window is closed during a meeting | `closeEvent` runs `shutdown()`, then `stop(wait=False)` (the microphone is released and the meeting row ended), then `QApplication.quit()`; `main()` waits for the stop and closes the database | The window is gone, nothing is captured, and the process exits with code 0 |
| Any slot raises an unexpected exception | `report_unhandled()` logs the traceback and shows a toast | "Something went wrong (TypeName). ALFRED is still running." |
| The content needs more height than the screen has | `_target_rect()` caps the window at the bottom of the available area (never below the pill's height) | The header, tab bar, toast and footer stay in view at full size; the tab between them scrolls, so no text is cut. The action row at the bottom of a tab is reached by scrolling |
| No screen is attached | `_target_rect()` keeps the position | The window stays where it was; when a screen comes back, the screen signals (`screenAdded`, `primaryScreenChanged`) re-centre it |
| The resolution changes, a monitor is plugged in or removed, or the primary screen changes | A screen signal calls `reposition()`, which stops any running animation and moves the window at once | The notch jumps to the top centre of the primary screen |
| The OS refuses to hide the window from screen shares, or cannot | `set_capture_excluded()` returns `False` | The toggle switches itself off again and the text says hiding is unavailable |
| The global hotkey cannot be registered | `register()` returns `False`; the window shortcut stays on | Nothing is said; the key works only while the notch is active |
| A subscriber of the session raises | Logged, and sent on as an `error` event to the error subscribers | A toast, because the window subscribes to errors |
| The process is killed or crashes | Nothing runs | Committed rows are safe in SQLite; the meeting keeps an empty `ended_at` for ever (open item) |
| ALFRED is started twice | Two processes, two windows, one database file | Two notches on top of each other (open item) |

Known defects in these paths, found by the scan of 2026-11-27 and not fixed yet, are listed in `TODO_CHECKLIST.md` §4.1 (22 items; the panel sized one update behind its content was fixed the same day, and so were the closed window that left the session listening and the session state that could be wrong after a failed call; 19 medium and low ones are open) and §4.2 (a second check the same day: 20 items, 5 fixed at once, 15 open, of which the three medium ones are a double-click that turns the microphone back on, a new meeting that shows the last meeting's content, and a deal saved again on every click). Where this guide says how something behaves, §4.1 and §4.2 say where it does not yet.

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
- **Everything stays inside the repo root.** The `.venv`, pip's and pytest's temp files (`TMPDIR`) and any throwaway database for a manual start; nothing is read or created outside it. Since 2026-11-30 (the owner, in `alfred-v2-next`) it is wider and has no exception: nothing outside this folder is read, listed, searched, written or run, and no other chat's folder, history, agents or tasks are looked at, by the lead or by an agent (`PREFERENCES.md` section 3).
- **One checklist item at a time, in steps.** An item that is heavy or long is split into steps under its line in `TODO_CHECKLIST.md` and the steps are ticked as they finish. Agents are capped: at most two at once, each on its own file and reporting in at most three points, and never more than four (both set by the owner 2026-11-27; once four have been used in a session, the lead does the work alone).
- **Lay out the choices, then wait.** A setup session edits no code. It lists the candidates for the next item with the reason for each, and the owner picks. Any next step a reply mentions goes in its own named section at the end of the reply, so it cannot be missed in the body.
- **Commits are not a focus (owner, 2026-11-27).** Work stays in the working tree. Nothing is committed or pushed unless the owner asks.
- **Never a large task in one turn.** A large or multi-part task is split into atomic subtasks under its line in `TODO_CHECKLIST.md`; a turn completes only the immediate step and leaves the rest for later turns (restated by the owner 2026-11-27 in the `alfred` checkout).

## How to run it today

Python 3.12 or newer is required (`core/store.py` uses the `autocommit` connection parameter).

```
python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt    # PyQt6, pytest, pytest-qt
.venv/bin/python main.py
```

On Windows the interpreter is `.venv\Scripts\python`. `requirements.txt` alone (PyQt6) is enough to run the app without the tests.

To keep every file the setup writes inside the repo root (the rule this project works under), give pip a temp folder in the repo and no cache, then remove the folder:

```
mkdir -p .venv-tmp
TMPDIR="$PWD/.venv-tmp" python3 -m venv .venv
TMPDIR="$PWD/.venv-tmp" .venv/bin/python -m pip install --no-cache-dir -r requirements-dev.txt
rm -rf .venv-tmp
```

`uv` is faster but keeps its cache in the home folder, so it is not used here. Adding `--isolated` to the `pip install` line also makes pip ignore any per-user configuration file and `PIP_*` environment variables, so the install depends on nothing outside the repo but the package index (used for the `a.l.f.r.e.d-try` checkout and again for the `alfred`, `alfred-alt` and `alfred-dev` checkouts, 2026-11-27, and the `alfred-main` and `alfred-work` checkouts, 2026-11-28; `requirements-dev.txt` is the one file to install, `pyproject.toml` lists the same packages and there is no `setup.py`).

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
| `ALFRED_CONTEXT_DIR` | `context` in the per-user data folder; the repo's `context/` (the sample) while that has no `*.md` file | Folder of `*.md` files put into the system prompt. |
| `ALFRED_STT_MODEL` | `whisper-large-v3-turbo` | Groq speech-to-text model. |
| `ALFRED_LLM_MODEL` | `llama-3.3-70b-versatile` | Groq chat model. |
| `ALFRED_CHUNK_SECONDS` | `5` | Seconds of audio per transcription request, 1 to 60. |
| `ALFRED_HIDE_FROM_SCREEN_SHARE` | `1` | Try to hide the notch from screen shares when it is first shown. `1`, `0`, `true` or `false`. Windows only. |

Keys in the notch: `Esc` collapses, `Enter` copies the current cue, and `Ctrl+K` (`⌘K` on macOS) expands or collapses it. These work while the notch is the active window, so click it first. On Windows with `keyboard` installed, `Ctrl+K` toggles the notch from any application instead. The pill's tooltip names the toggle key. There is no quit control in the window yet. Press Ctrl+C in the terminal that started `main.py`: `run_app()` turns it into a normal quit, so the meeting is ended and the database closed.

To run the tests offline, with pytest's temp folders inside the repo (create the folder first; see lesson 41):

```
mkdir -p .pytest_cache/tmp
TMPDIR="$PWD/.pytest_cache/tmp" .venv/bin/python -m pytest -q
```

`tests/conftest.py` sets `QT_QPA_PLATFORM=offscreen` if it is not already set, so no display is needed.

## Testing approach

The suite is pytest plus pytest-qt and runs offline: 1509 tests that pass, with no expected failure, in 44 files (the count per file is in `TODO_CHECKLIST.md` §3, and how the suite grew is in Appendix C of the journal). Settings are in `pyproject.toml` (`qt_api = "pyqt6"`, `qt_log_level_fail = "CRITICAL"`, `pythonpath = ["."]`, and `ResourceWarning` treated as an error so a leaked SQLite connection fails a test). The latest result is in `PROJECT_JOURNAL.md`.

| File | What it covers |
| :--- | :--- |
| `tests/conftest.py` | Shared fixtures (below) |
| `tests/fakes.py` | Test doubles for everything outside the process; `run_python()` for a child process and `once()`, a single-shot timer a test keeps and stops in a `finally` (the stop is for the test that fails) |
| `tests/test_quoter.py` | `quote()` totals and bad inputs; `negotiate()` arithmetic and the floor |
| `tests/test_store.py` | Schema and version, WAL, foreign keys, every read and write method, threads, upgrade of a prototype database, closing |
| `tests/test_config.py` | Defaults, every variable, `.env` parsing, precedence, key never echoed, data folder per platform |
| `tests/test_platform_support.py` | Screen-share call and `HotkeyManager` on `win32`, `darwin` and `linux` |
| `tests/test_providers.py` | Audio, transcription and advice classes, prompt building, `parse_advice()`, key redaction |
| `tests/test_session.py` | `step()` end to end, errors, mute, elapsed time, the worker thread, `build_session()` |
| `tests/test_notch_ui.py` | The window: expand and collapse, tabs, every named widget, every button, quoter, levers, saving deals, session events, screen share, hotkeys, the in-window toggle shortcut, shutdown and quit |
| `tests/test_main.py` | `main()` wiring, cleanup, and a real start-and-quit in a subprocess |
| `tests/test_listening_consent.py` | Capture never starts at launch; the Start Listening button with doubles and with a real session and database |
| `tests/test_review_fixes.py` | The independent review: stop, restart and mute races, quitting while listening, Ctrl+C, bad database paths, malformed model replies, money formats, and tests for 13 seeded bugs the suite had missed |
| `tests/test_nonblocking_stop.py` | Stop Listening returns while a call is in flight or the audio device hangs; "stopping" then "stopped" in order; start refused meanwhile; quitting mid-stop |
| `tests/test_pill_mode_text.py` | The collapsed pill's mode text in every session state, after a meeting, and with no session |
| `tests/test_pulse_dot.py` | The pill's dot: pulses only while listening, the fade at four points of the cycle, colour and fade in drawn pixels, repaints, pausing while hidden, shutdown |
| `tests/test_screen_changes.py` | The notch follows the screen: each of the four signals re-centres it, in both states and onto a patched second monitor; a running animation is cut short; no screen, a screen added later, and nothing moving after shutdown |
| `tests/test_panel_sizing.py` | The open panel fits its content in the same turn: the four text setters, shrinking, "Hide details", a panel expanded before its first show, and `natural_height()` on a nested card |
| `tests/test_panel_fits_screen.py` | The open panel never reaches below the screen: on a patched small screen the window ends at the bottom of the available area with the header, tab bar, toast and footer in view; openings and screen changes are capped; a panel that fits is untouched; a screen shorter than the pill. On a capped panel no text is cut, every tab scrolls and the chrome does not move; no scroll bar when a tab fits or while it opens; a long word does not widen the tab; the opening animation never carries the window below the screen, and keeps its bounce where there is room; a tab opens at its top after a reopen, a tab switch and a new meeting, and keeps its place otherwise |
| `tests/test_panel_keyboard.py` | The keyboard in a tab that scrolls: Tab order through every control of the four tabs, no scroll area as a focus stop, the focused control scrolled into view, the Page keys, a field's and a dropdown's own keys, and `Esc`, `Enter` and the toggle shortcut from inside a scrolled tab; the same on a panel that fits; the walk is the same while the veil lifts over a capped tab, a click at a button passes the lifting veil, a click beside the controls leaves the cursor in the field under it, and Space on a tab button leaves the focus on it with the veil lifting as with motion off |
| `tests/test_wheel_over_dropdown.py` | The wheel over a dropdown: it scrolls a capped tab and never changes the choice or the price, with the focus or without; nothing moves on a panel that fits; an open list stays open |
| `tests/test_tab_opens_at_focus.py` | A tab opened by a button: with the keyboard on a capped panel the tab is scrolled to the control that got the focus; with the mouse, and in every other case, it opens at its top |
| `tests/test_toast_keeps_focus_in_view.py` | A toast on a capped panel leaves the control with the focus in view, unless the user had scrolled away from it; a panel that fits only grows |
| `tests/test_quiet_microphone.py` | A microphone that stops delivering, or gives pure silence: reported once per fault, cleared by audio, fresh after stop and start; silence never transcribed, and reported only before any audio was heard; through a real `Session`, one `error` then `recovered` |
| `tests/test_dropped_audio.py` | Audio that is lost: overflows and chunks thrown away are counted, handed to the reader once, and logged by the session in one warning that carries only numbers |
| `tests/test_context_location.py` | Where the context is read from: the per-user folder once it has a `*.md` file, the sample until then, the variable first; the words of the sample and of `.env.example`; git's ignore rules; the suite kept out of the real home; a broken link in the per-user folder keeps it in use and refuses a live start |
| `tests/test_context_folder_created.py` | The per-user context folder is made at start-up, for the owner only, and never stops the start: modes, an existing folder, the variable, a folder that cannot be made, no home folder |
| `tests/test_context_problem.py` | What is wrong with a context folder: missing, empty, unreadable or nothing, always agreeing with the loader and never raising; today's traceback for a live start with an unreadable file; a link that cannot be opened is a file that cannot be read, a link to a folder or to a pipe is no file; a folder that is listed and not entered is unreadable, not empty |
| `tests/test_privacy_context_line.py` | The Privacy tab names the context folder in use and says when it is the sample; a path of any length is shown whole; no card without settings; the window opens with no home folder; a broken sample that no variable named is called the sample folder, with the per-user folder named under it as the place for the owner's own file, and nothing is added under a folder that is not the sample |
| `tests/test_best_practice_audit.py` | The 2026-11-27 audit: no screen attached, Ctrl+C while Qt is idle, a failing slot under `run_app()`, the single-writer lock |
| `tests/test_close_ends_capture.py` | Closing the window ends capture: the session is stopped without waiting, a real session releases the microphone and ends its meeting row, a failing stop does not block the close, the preview closes with no session |
| `tests/test_session_state_truth.py` | The session's state after a failure: a failed un-mute never shows "listening", never reads the closed device and can be retried, in the session and in the window; a failure from the previous meeting's call leaves the new meeting alone; a click during a report keeps the last word |
| `tests/test_close_quits.py` | Closing the window quits the app: stop then quit, a close arriving from the window system in three forms, the preview, `run_app()` returning on a close, a close outside the event loop, and the real `main.py` in a subprocess closed while listening |
| `tests/test_double_click.py` | A double-click counts as one click on Mute, Stop, Start and the screen-share toggle, sent as the four events a window system sends; a third fast click; a click after the interval; a real session whose microphone stays closed |
| `tests/test_new_meeting_clean.py` | A new meeting opens on the placeholders, the last one stays readable until then, a refused start keeps the view, and the view is cleared before `start()`; a new meeting has no lever ticked, Save Deal stores the agency's price, a typed deal value survives; the Smart Quoter is empty and the copied summary holds no old quote; one test moves every control on the tabs and checks that a new meeting differs from a first one only in what it is meant to keep |
| `tests/test_call_failure_visible.py` | A failed call stays on the pill and the status line while the microphone is still reported as on, and what clears it |
| `tests/test_save_deal_once.py` | One deal per form: a repeat save of an unchanged form writes nothing; a changed form, another meeting and a retry after a failure do write; a saved form is cleared at the next meeting and an edited or unsaved one is kept |
| `tests/test_target_guard.py` | The model's price: refused below the floor, shown as a labelled suggestion at or above it without moving the target, and applied everywhere by the Use button; a new meeting goes back to the agency's target |
| `tests/test_store_failure_visible.py` | A failed database write still shows the line and the advice, is reported, and keeps the failure on the pill until a write works; a meeting whose end could not be written is ended later with its real end time, also by the stop made at quit while the first stop is still under way; a quit while listening taken through the real window and the real `main()`, with an end that fails once (ended) and twice (left open and logged, exit code 0) |
| `tests/test_hardening.py` | The audit fixes: plain-text labels, limits on model output, the client-safe quote summary, the privacy disclosure, private database files, the `.env` location, amount caps, quote logging |
| `tests/test_buttons_fit_text.py` | No button is narrower than its text, at today's sizes and with larger ones |
| `tests/test_harness_holds_widgets.py` | The harness itself: a widget a test lets go of lives until that test's fixtures are torn down, and no longer; the harness answers for the cursor, and a cursor a test places is where the pill finds it; the run that never loaded Qt has no `QtCore` in the table of modules nor on its package |
| `tests/test_motion.py` | The motion switch: the table's values, motion off and on for a plain animation, a loop, the window and the pulse; the suite's own fixtures; the system's reduce-motion setting, its absence, and a change of it while a window is open; the bounce's overshoot, written once and equal to what the curve does; the edge of the bounce check; a window ended by the quit request; a window ended in the middle of a lift leaves no veil; less motion asked in the middle of a lift leaves the veil off the tab, and an animation the window does not know is at its end, forward and backward; less motion asked in the middle of a slide puts the marker at the new tab with the tab's fill back; a window that ends in the middle of a slide, by the five ends, leaves no marker and no tab sliding; a window shown again after any of the five ends does not pulse |
| `tests/test_pressed_buttons.py` | A held button looks held and nothing moves: every button in view, held, hovered and at rest; disabled buttons; checked buttons |
| `tests/test_pill_pointer.py` | The pill's border brightens under the pointer and nothing else changes; a pill hidden under the pointer is at rest when shown again; a panel closed under the pointer leaves a pill at rest; the cursor is where the test puts it; a window that moves at the same size, by hand and by a change of screen; a window that was hidden and is shown again (the window asks for the pill once it is shown, step 5g; with the panel open the pill behind it stays at rest, step 5g-ii); a window restored from minimised (the window asks at the system's `Show` too, step 5g-iv); a window moved while minimised (it does not ask, step 5g-vii) |
| `tests/test_veil.py` | The veil on a plain parent: hidden until lifted; a lift covers and clears; over at once with motion off; duration and curve from the table; a lift during a lift starts again; a click goes through it, Tab walks as with no veil, it follows a resized parent while shown; a fade stopped half way leaves it hidden. In the app: a tab switched in the open panel lifts it over the tab area; not with motion off, not for the tab already shown, not for a tab chosen while collapsed. A parent hidden and resized during a lift is covered to its new size when shown again; a parent deleted during a lift takes the veil and its fade and nothing is raised |
| `tests/test_tab_marker.py` | The tab marker on a plain parent: hidden until it slides; a slide shows it at the start and takes it to the end, hidden there; over at once with motion off; duration and curve from the table; a travel stopped half way leaves it hidden; a slide during a slide starts again; half way it is its own colour and the parent beside it is the parent's; under a sibling made before it, and a click reaches the sibling; the hover fill is the same colour in the stylesheet and as numbers; a checked tab button with `sliding` true has no fill of its own; in the panel, a tab switch slides it from the old tab's button to the new one's, and nothing slides with motion off, for the tab already shown or for a panel that opens; while it travels only the checked tab is `sliding` and has no fill of its own, also after a second switch, and a checked tab held down shows the pressed fill all the same; at the end of a slide the bar is pixel for pixel the bar of a panel in which nothing ever slid; a second switch during a slide starts from where the marker is; a window deleted in the middle of a slide raises nothing and the view's slot is not run; the marker's corners are cut by its radius, also in the panel, where a radius too large fails too; raised over a sibling it still takes no click; a tab switched while the panel is opening stops the marker when its bar grows, and the tab has its own fill; a panel collapsed during a slide and opened again inside it opens with no marker on its way; on the plain parent, a parent resized half way through a travel stops it, one moved leaves it running, and one resized out of sight stops it as it is shown again; the resize that stops a travel still reaches the parent |

**Offscreen Qt.** `tests/conftest.py` defaults `QT_QPA_PLATFORM` to `offscreen` before anything creates a `QApplication`. No test creates its own application; pytest-qt's `qtbot` and `qapp` own it.

**Fixtures.**

- `hermetic` (automatic for every test): removes `GROQ_API_KEY` and `ALFRED_*` from the environment, points `HOME`, `USERPROFILE` and `APPDATA` at a temp folder, changes into a temp working directory, makes `import groq`, `import sounddevice` and `import keyboard` fail, blocks socket connections, and fails the test if a thread is left running.
- `store`, `make_store`, `db_path`: a real `Store` on a file under `tmp_path`, closed after the test.
- `fake_store`, `fake_session`, `fake_hotkeys`: recording doubles from `tests/fakes.py`.
- `capture`: replaces `set_capture_excluded()` with a `CaptureRecorder` that refuses by default, as macOS does.
- `notch`, `make_notch`, `wired_notch`: a shown `NotchWindow` registered with `qtbot.addWidget()`, standalone or with the three doubles injected.
- `held_widgets` (automatic): keeps every top-level widget from the end of a test's body to the teardown of its fixtures, so the collector cannot free a window while Qt is delivering an event to it. Before it lets go, it has Qt deliver the deferred deletes: pytest-qt ends each window with `deleteLater()`, and with no event loop running between tests those windows would otherwise live to the end of the session (about 930 MB at the peak; about 200 MB with the deletes delivered).
- `cursor` (automatic) and `cursor_to(point)`: `QCursor.pos()` answers for the test and not for the machine, far from every window until a test places it. The pill asks where the cursor is, so without this the pointer of whoever runs the suite on a real display would light pills in tests that know nothing of the pointer. Only the answer changes: the real pointer is never moved (`QCursor.setPos` and `QTest.mouseMove` are not used for it), and nothing is told, so a test sends the enter or makes the move itself. `cursor_to` is a plain function in `tests/conftest.py`, imported where it is needed.
- A fixture of a class or wider is set up before these per-test ones. One that hides a module (the test of a run that never loaded Qt puts `None` at `sys.modules["PyQt6.QtCore"]`) therefore first loads what they import, or the test passes only after some other test has loaded it.
- What a test posts to the application, it takes back: a timer is made as an object and stopped in a `finally`. A static `QTimer.singleShot` belongs to the application and outlives a test that failed before its event loop ran; a quit posted that way ends the app's run in a later test.
- A test of what is decided and not yet built may stay in the suite as a strict expected failure (`pytest.mark.xfail(strict=True, reason=...)`, the reason naming the checklist step). The run stays green and says "6 xfailed"; the day the behaviour is built the marked cases fail until the mark is deleted, so the mark cannot be forgotten. First used on 2026-11-29 for §1.9 step 5g. It is for a decided step with its tests written, not a way to park a test that fails for a reason nobody knows. Used up on 2026-11-29 (`alfred-v2`): step 5g was built, the six cases failed with the marks off, passed with the override, and the mark was deleted; the suite has no expected failure now.
- `motion_off` (automatic) and `motion_on`: every test runs with `ui.motion` switched off, so whatever would move is at its end at once and no check lands half way. A test that is about motion asks for `motion_on`, before the window is made (`@pytest.mark.usefixtures("motion_on")`): a window shown with motion off has not started its pulse. Mark a test when it fails without motion and also when it would pass for the wrong reason ("not pulsing", "not animated").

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
- Test an animation without waiting for it: `pause()` it, then `setCurrentTime(ms)` and read the value. `tests/test_pulse_dot.py` reads the fade at four points this way in no time at all.
- Simulate a screen change without hardware: emit Qt's own signal from the test (`qapp.primaryScreenChanged.emit(screen)`, `screen.availableGeometryChanged.emit(QRect(...))`) and patch `QApplication.primaryScreen` to return a stand-in with the new `availableGeometry()`. Fetch the real screen before patching, because the signals need a real `QScreen` as their argument. `tests/test_screen_changes.py` does this.
- When the point is what is drawn, read a pixel: `widget.grab().toImage().pixelColor(x, y)`. Paint the shown window for real first (`QApplication.processEvents()`) when a cache could be involved, and count `QEvent.Type.Paint` with an event filter to prove that a change asks for a repaint; a `grab()` always paints afresh and cannot show that.

**Still manual.** These cannot be checked offscreen or with doubles:

| Check | Where |
| :--- | :--- |
| The notch is really absent from a screen share when hidden | Windows, in Meet, Zoom and Teams |
| Global `Ctrl+K` toggles the notch from another application | Windows with `keyboard` installed |
| `⌘K` toggles the notch after clicking it, also from a focused text field | macOS, on a real display |
| The dot's pulse is smooth while listening, stops on mute and stop, and does not distract | Both, on a real display |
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
- **Writable data stays outside the bundle.** The database already lives in the per-user data folder. `context/` is found through `__file__` and can be bundled as data: the sample `context.md` only (2026-11-28). The owner's real context is in the per-user folder, is never in the checkout, and must never be in a bundle. `.env` must not be bundled, because it holds the API key; a packaged build should read it from the per-user data folder, which needs a small change to `main.py`.
- **`keyboard` is imported by name at run time**, so the Windows build must list it as a hidden import.
- **No published numbers compare the two** on build time, size or start-up speed, and neither vendor documents that its output avoids antivirus false positives.

```
# macOS (set the microphone usage text in the .spec file's BUNDLE(info_plist=...))
pyinstaller --windowed --name ALFRED --add-data "context:context" main.py

# Windows
pyinstaller --windowed --name ALFRED --add-data "context:context" --hidden-import keyboard main.py
```

Sources: [PyInstaller on PyPI](https://pypi.org/project/pyinstaller/), [PyInstaller usage](https://pyinstaller.org/en/stable/usage.html) and [run-time information](https://pyinstaller.org/en/stable/runtime-information.html), [Nuitka on PyPI](https://pypi.org/project/Nuitka/), [Nuitka user manual](https://nuitka.net/user-documentation/user-manual.html), [Riverbank licence FAQ](https://www.riverbankcomputing.com/commercial/license-faq), [Apple: notarizing macOS software](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution), [Microsoft: SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).

### Audit against the official docs (2026-11-27)

What the official pages say, and where the code follows it. The fixes are in the journal entry of the same date.

| Topic | Official guidance | In ALFRED |
| :--- | :--- | :--- |
| Transactions | Python `sqlite3`: `autocommit=False` is the recommended value; a transaction is then always open, and `commit()` or `rollback()` ends it. | `core/store.py` `_open()`; `_write()` commits through `with conn:`, `_read()` rolls back. |
| WAL readers | sqlite.org: a reader keeps its end mark for the whole transaction, and a long read transaction stops a checkpoint from finishing, so the WAL file grows. | The rollback after every read releases the snapshot. |
| WAL writers | sqlite.org: one writer at a time; a query can still return `SQLITE_BUSY` in rare cases, so be prepared. | 5-second busy timeout, plus `Store._write_lock` so the app's own threads queue up in Python. |
| WAL-reset bug | sqlite.org: fixed in 3.51.3 (backports 3.44.6 and 3.50.7); needs two connections writing or checkpointing at the same instant. | The writer lock removes that instant inside the process; a packaged build must still ship a fixed SQLite. |
| Threads and widgets | Qt: widgets may be used only from the main thread; emitting a signal is thread-safe, and a signal emitted from another thread is delivered as a queued call in the receiver's thread. | `ui/bridge.py` turns session callbacks into signals; the hotkey thread only calls `trigger_toggle.emit`. |
| Object lifetime | Qt: create the `QApplication` first and destroy it last; connect clean-up to `aboutToQuit`, because `exec()` may not return on some platforms. | `run_app()` builds the app before any widget and connects `notch.shutdown`. |
| Exceptions in slots | Riverbank: an unhandled Python exception ends in `qFatal()` unless `sys.excepthook` was replaced. | `run_app()` installs `NotchWindow.report_unhandled`. |
| Signals | Python `signal`: the handler runs later, between bytecodes; code running in C is not interrupted. | `run_app()` handles SIGINT with `app.quit()` and keeps a 200 ms wake-up timer. |
| Screens | Qt: `primaryScreen()` returns a pointer, which PyQt6 gives back as `None` when there is no screen. | `_target_rect()` checks for `None`. |

Sources: [sqlite.org WAL](https://www.sqlite.org/wal.html), Python [`sqlite3`](https://docs.python.org/3/library/sqlite3.html) and [`signal`](https://docs.python.org/3/library/signal.html), Qt [Threads and QObjects](https://doc.qt.io/qt-6/threads-qobject.html) and [QGuiApplication](https://doc.qt.io/qt-6/qguiapplication.html), PyQt6 [signals and slots](https://www.riverbankcomputing.com/static/Docs/PyQt6/signals_slots.html) and [things to be aware of](https://www.riverbankcomputing.com/static/Docs/PyQt6/gotchas.html), Riverbank on [unhandled exceptions](https://www.riverbankcomputing.com/static/Docs/PyQt5/incompatibilities.html).

### Second round: the plan and the tools (2026-11-28, nothing researched yet)

The owner asked for MCP servers and research to be used to bring the code in line with best practices. The first round above covered testing, SQLite, packaging and Qt's threads, lifetime, exceptions, signals and screens. The second round is checklist §7, ten steps, one per turn: a Semgrep scan, a lint and type baseline, then the documentation for the areas not yet read (the Groq calls, audio capture, accessibility and focus, security and privacy of an LLM app, project metadata), then triage and a close.

| Need | Tool | How it is reached |
| :--- | :--- | :--- |
| Library documentation | Context7 | Its MCP server is signed out in Ink. Its HTTP API answers without a key (`https://context7.com/api/v1/search?query=...`); official pages by web fetch are the second source |
| Static analysis | Semgrep | Its MCP server is signed out in Ink. The command-line tool installs from PyPI (resolved on Python 3.15.2, not yet run) |
| Lint and types | ruff, a type checker | Not installed; from PyPI in their step |

Rules for the round: tools live in an ignored folder inside the repo and not in `.venv`; no metrics; a scan changes no code; a finding is looked up on the checklist before it is added; a fix is its own step with a test.

**Step 2, the Semgrep scan (2026-11-28).** Semgrep 1.187.0 with community rules, in `.pytest_cache/tools/semgrep-venv`. 405 rules (default, OWASP top ten, Bandit, SQL injection, command injection, plus the Python, security-audit and secrets sets) over `main.py`, `core/` and `ui/` found no defect. The one finding, a module name passed to `importlib.import_module()` in `_importable()` (`core/session.py`), is a false positive: both callers pass a literal. No secret in any tracked file or test. What makes the clean result believable is that the scanner was first run on a file with seven seeded faults: the three sets first planned missed string-built SQL, the wider sets found all seven. What it cannot see: data flow across files, dependencies, and anything specific to this product. Where the code stands on what the rules look for: no shell, `eval` or `pickle`; SQL only as literals with `?` parameters; three places that open a file; the database created with mode `0o600`. The report and the command to repeat the scan are in `SEMGREP_SCAN_2026-11-28.md`.

**Step 3, the lint and type baseline (2026-11-28).** The repo has no linter, formatter or type-checker setting. ruff 0.17.6 and mypy 2.4.1 were run read-only from `.pytest_cache/tools/lint-venv`. Neither finds a defect. What they show about the code: it is written to 110 columns with hand-aligned continuation lines, so a formatter would rewrite 37 of 48 files; the classic error rules are clean in the application; broad `except Exception` is used twelve times, always at a boundary and always reported; `core/` has return types on 104 of 116 functions and is twelve small errors from passing a type check, while `ui/` is mostly unannotated (48 of 151) and PyQt6's own stub makes each `pyqtSignal` declaration an error. The proposal, which is the owner's to decide: ruff's standard and security rules at 110 columns in `pyproject.toml`, no formatter for now, mypy on `core/` first, and neither in the hourly routine or CI until its starting findings are cleared. Details and commands: `LINT_TYPE_BASELINE_2026-11-28.md`. The owner accepted the proposal the same day. The settings are in `pyproject.toml` (`[tool.ruff]`: line length 110, the standard rules plus `S` and `E501`, three rules allowed in `tests/`); `ruff check .` reports 67 findings, which the next steps under checklist §4 clear before ruff becomes a dependency.

**Step 4, the Groq calls (2026-11-28).** `GroqAdvisor` and `GroqTranscriber` were read beside Groq's documentation; nothing was sent to Groq. The code follows the documentation in three places: an explicit timeout with bounded retries (30 seconds and one retry; the SDK's defaults are 60 and two), 16 kHz mono WAV, and a key that stays out of source and out of error messages. It is behind it in one place that decides whether the product works at all: **the default advice model, `llama-3.3-70b-versatile`, was retired for free and developer-tier keys on 16 August 2026**, so a first real call with a normal key would transcribe and give no advice until `ALFRED_LLM_MODEL` is set to a served model (Groq names `openai/gpt-oss-120b`). The rest is the difference between a prototype and a call that lasts an hour: the request asks for neither JSON (`response_format`) nor a length limit (`max_completion_tokens`); each 5-second chunk makes two requests, 24 a minute, against limits that on the lower tier are 30 requests and 8,000 tokens a minute; a chunk under 10 seconds is billed as 10; and a failure that can never pass (a wrong key, a retired model) is retried with every chunk. Findings, numbers and sources: `GROQ_CALLS_REVIEW_2026-11-28.md`.

## Design decisions and trade-offs

Each entry says how the piece works, what was chosen, what was turned down and what the choice costs. Standing rules are under Ground rules; the dated story is in `PROJECT_JOURNAL.md`.

### The foundations (phases 1 to 4, 2026-11-26)

The choices everything else stands on, gathered from the journal's phase entries.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Where the truth lives | One local SQLite file, through `core/store.py` | The PostgreSQL, Notion and HubSpot sync in the Manual and the Template | No sharing between machines and no sync badge that means anything. In return: no server, no login, works offline |
| SQLite across threads | One connection per thread, WAL, a writer lock | One shared connection with `check_same_thread=False` | More connections to track and close. A shared one makes serialising every statement the app's job |
| Transactions | `autocommit=False` after the PRAGMAs; every write in `with conn:`; a rollback after every read | Python's legacy transaction mode | Two-step connection set-up that must be done in the right order, and tested |
| Schema changes | `PRAGMA user_version` and a tuple of migration steps | Dropping and recreating; a migration library | Hand-written steps. A database from the prototype upgrades in place and keeps its rows |
| How the pipeline reaches the screen | `Session` with plain callbacks, and one small `SessionBridge` that turns them into Qt signals | Making `Session` a `QObject` with signals | One more class. `core/` stays free of Qt, so the pipeline runs in a test with no event loop |
| Talking to audio, speech-to-text and the model | A `Protocol` per provider, with a fake and a real class | Calling `sounddevice` and `groq` directly | Three small interfaces. Tests need no key, device or network, and a different provider is a new class |
| Optional packages | Imported inside the function that needs them | Imports at the top of the module | A missing package shows up at first use, not at start-up; `build_session()` checks early for that reason |
| What the window knows | `NotchWindow(store, session, settings, hotkeys)`: everything is handed in | The window creating its own store and session | `main()` and `run_app()` carry the wiring. The window runs alone as a preview and takes doubles in tests |
| When capture starts | Only from the Start Listening button | At launch when a key is present (the phase 2 behaviour) | One more click per meeting. Consent is now a code path with a test, not a sentence |
| Stopping | Returns at once; clean-up on a helper thread with a "stopping" state | Joining the worker on the GUI thread | A fourth state, a second thread and a rule about ordering. The alternative froze the window for up to 5 seconds |
| Late results | Each cycle carries its run's stop event and drops a result from an old run | Holding a lock across the network call | A result that arrives after Stop is thrown away even if it was good |
| Windows-only features | One module, `sys.platform` checked at call time, a truthful `bool` back | `try/except: pass` around the calls, as in the prototype | A feature that is absent has to be shown as absent in the UI |
| Model output | Bounded and typed by `parse_advice()`, shown as plain text | Trusting the reply; rendering rich text | Long or oddly shaped advice is cut. A hostile transcript cannot inject markup or a 6,000px panel |
| The copied quote | Only what a client may see | The full negotiation numbers | The owner cannot paste the floor into their own notes from that button |
| Configuration | Environment first, then one `.env` beside `main.py`, a built-in parser | `python-dotenv`; reading `.env` from the launch folder | A parser to maintain (about 50 lines). No new dependency, and the launch folder cannot swap the configuration |
| The look | The Mockup's palette, named once in `ui/theme.py` | Design's strict monochrome | Emerald, amber and red status colours that Design forbids |
| GUI toolkit and licence | PyQt6, distributing ALFRED under GPL v3 | A commercial PyQt licence; a move to PySide6 | Every distributed build must come with its source |
| Packaging | PyInstaller, one-folder, built on each OS (researched, not built) | Nuitka; one-file builds | A build machine or CI runner per OS |
| How to split the work | A written contract, one owner per file, a combine step | Agents editing freely in one tree | Time spent on the contract before any code; cross-file fixes wait for the combine step |

### The toggle key: one binding, two routes (2026-11-27)

The toggle key reaches `NotchWindow.toggle_expand()` by one of two routes, never both:

| Route | Path through the code | Live when | Reach |
| :--- | :--- | :--- | :--- |
| System-wide hotkey | `HotkeyManager.register("ctrl+k", trigger_toggle.emit)` → `keyboard` listener thread → `trigger_toggle` signal, queued to the GUI thread | `register()` returns `True`: Windows with `keyboard` installed | Any application |
| Window shortcut | `shortcut_toggle = QShortcut(QKeySequence("Ctrl+K"), self)` → `toggle_expand()`; `keyPressEvent` does the same for a key event delivered straight to the window | Otherwise: macOS, Windows without `keyboard`, or no manager injected | Only while the notch is the active window |

`NotchWindow.__init__` picks the route: it disables `shortcut_toggle` when `register()` succeeds.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to get `⌘K` on macOS and `Ctrl+K` elsewhere | One sequence, `"Ctrl+K"`. Qt maps Ctrl to the Command key on macOS. | A `sys.platform == "darwin"` branch using `MetaModifier` | None. The branch would have bound the physical Control key, which is `MetaModifier` in Qt on macOS. |
| What to do when both routes could fire | Disable the window shortcut whenever the global hotkey registered | Enable the shortcut on macOS only; or leave both on | The window depends on the truthiness of `register()`. Leaving both on toggles twice per press, because `keyboard` does not swallow the key. macOS-only would leave Windows without `keyboard` with no toggle. |
| Window shortcut or a system-wide macOS hotkey | Window shortcut | A native macOS hotkey API | `⌘K` cannot summon the notch from another application. The native route needs OS-specific code, and possibly a permission prompt, for one key; it is an open checklist item. |
| Holding the keys down | `setAutoRepeat(False)`, and `keyPressEvent` ignores repeats | Default auto-repeat | None; a held key would open and close the notch repeatedly. |
| Where to show the key | The pill's tooltip, with `toString(NativeText)` | Adding it to the footer hint | Less visible than the footer, but the footer stays as the Mockup draws it (`Esc to collapse`). |

### Staying alive and quitting cleanly (2026-11-27)

`run_app()` wraps the event loop in three guards, all removed again in its `finally` block: the SIGINT handler (`app.quit()`), a 200 ms wake-up timer so that handler can run, and `sys.excepthook = notch.report_unhandled`.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| An unexpected exception in a slot | Log it, show a toast with the error type, keep running | PyQt6's default, an abort | A bug no longer crashes loudly; the log is where it shows. An abort during a call would leave the meeting row open and lose the window. |
| What the toast says | The exception type only | The message | Less detail for the user; a message can carry a path, a key or client text. |
| Letting Ctrl+C through while Qt is idle | A no-op `QTimer` every 200 ms | `signal.set_wakeup_fd()` with a `QSocketNotifier` | Five wake-ups a second. The file-descriptor route has no polling but needs a socket pair on Windows and more code. |
| Two threads writing to SQLite | One writer lock in `Store` | Relying on SQLite's busy handler alone | A waiting writer is not bounded by the 5-second busy timeout while it waits for the lock; every write is a single short statement. |
| No screen | Keep the position, apply the size | Refuse to start | The window may sit at 0,0 until a screen returns; since the screen-change work of the same date, the screen signals (`screenAdded`, `primaryScreenChanged`) centre it then, without waiting for the next resize (wired and tested with emitted signals; not seen on hardware). |

### The listening dot: a pulse that means something (2026-11-27)

How it works, in the order the code runs:

1. `NotchWindow._show_session_state(state)` calls `view_collapsed.show_tone(tone)` and `view_collapsed.set_pulsing(state in PULSE_STATES and not self._shut_down)`. `PULSE_STATES` is `("listening",)`.
2. `CollapsedView.set_pulsing()` stores the wish and calls `_sync_pulse()`. So do the pill's `showEvent` and `hideEvent`.
3. `_sync_pulse()` starts `CollapsedView.pulse` when pulsing is wanted **and** the pill is visible. Otherwise it stops the animation and sets the dot's opacity back to 1.0.
4. `pulse` is a `QPropertyAnimation` on `StatusDot.opacity` (a `pyqtProperty`): 1.0 to `PULSE_MIN_OPACITY` (0.5) with `QEasingCurve.Type.SineCurve`, `PULSE_MS` (2000) per loop, looping for ever. The sine curve goes out and back within one loop.
5. Each new value calls `StatusDot.update()`; `paintEvent` draws one antialiased ellipse in `theme.SIGNAL_COLORS[tone]` with `QPainter.setOpacity()`.
6. `NotchWindow.shutdown()` calls `set_pulsing(False)`, and the `_shut_down` check in step 1 keeps a late state event from starting it again.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Which states pulse | "listening" only | Always, as the Template draws it; or every running state | The demo preview and a muted call show no motion. In return a moving dot always means audio is being captured. |
| How to fade the dot | A widget that paints itself with an opacity | `QGraphicsOpacityEffect` on the old `QLabel("●")` | A second place that knows the signal colours (`theme.SIGNAL_COLORS`). The effect replays a cached pixmap at full opacity and lost the dot from a `grab()` after an on-screen paint; the journal entry of this date has the steps. |
| The shape of the fade | One animation with `SineCurve`, start 1.0, end 0.5 | Three key frames with a linear ramp; or two animations in a sequential group | None found. Key frames give a corner at the dimmest point; a group is more objects for the same curve. |
| When the animation timer runs | Only while the pill is visible | Whenever the state is "listening" | Two event handlers and one more thing to test. Running it behind the expanded panel would wake the process about 60 times a second to draw nothing. |
| A repeated "listening" state | Leave the running pulse alone (`start()` does nothing while running) | Restart from full brightness | None. A restart would make the dot jump on every recovered session error. |
| Frame rate | Qt's animation timer, about 60 updates a second | A slower `QTimer` stepping the opacity by hand | About 1% of one core while pulsing, measured offscreen. A hand-rolled timer would be more code to save very little. |
| Reduce-motion setting | Not honoured yet | A per-platform lookup now | Users who turned animations off in the OS still see the pulse; it is an open checklist item. |

### Following the screen: recompute, do not track (2026-11-27)

How it works, in the order the code runs:

1. `NotchWindow.__init__` calls `_watch_screens()` just before the first `update_geometry()`. It connects `QApplication.primaryScreenChanged` and `screenRemoved` to `_on_screen_change(*_)`, `screenAdded` to `_on_screen_added(screen)`, and each screen in `app.screens()` to `_on_screen_change` through its `availableGeometryChanged` signal (`_watch_screen(screen)`).
2. Any of those signals ends in `reposition()`. It returns at once after `shutdown()`. Otherwise it asks `_target_rect(current_state)` where the window belongs now, and if an animation is running or the window is elsewhere, it stops the animation and calls `setGeometry(target)`.
3. A screen that appears later goes through `_on_screen_added()`, which watches it and repositions.
4. `shutdown()` calls `_unwatch_screens()`, which disconnects everything it can still reach and ignores a signal that is not connected or a screen object Qt has already deleted.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Which screens to watch | All of them; every signal recomputes from the current primary | Remember the screen the notch is on and re-connect when it changes | A needless rectangle comparison when a non-primary screen changes. No state to keep in step, and no disconnect from a deleted `QScreen`. |
| Which signal on a screen | `availableGeometryChanged` | `geometryChanged` | None found; the available area is the one `_target_rect()` reads. |
| How to move | At once | The 350 ms geometry animation | A visible jump. A slide between two monitors' coordinates would cross the gap between them, and the user did not ask for motion. |
| A change in the middle of an expand or collapse | Cut the animation short at its end size, in the new place | Let it finish first | The tail of one animation, rarely. |
| Stopping | Disconnect in `shutdown()` and guard `reposition()` with `_shut_down` | Rely on Qt removing connections when the window object is destroyed | Twelve more lines. The application object lives longer than any window, so until the window is destroyed its slots would still be called. |

What it does not do: choose a screen. The notch still belongs to the primary screen; putting it on the screen with the meeting, or under the pointer, is the open decision in checklist §1.1.

**Added 2026-11-28 (step 6a-vii): the focus after a screen change.** `reposition()` asks, before it re-fits the panel, whether the control with the focus is wholly in view (`_focus_in_view()`, shared with the toast), and after the re-fit scrolls to it if it was. A running animation is played out to its end first: a half-grown window has no meaningful "in view", and the end is the size an opening from the keyboard placed the tab for. A control the user had scrolled away from is left where it is; a taller screen needs nothing, Qt clamps the scroll value. Still no tracking and no timer: the question is asked at the moment of the change.

### Measuring the panel: drop the cached sizes first (2026-11-27)

The panel's height is not fixed; it is the sum of what the header, the tab bar, the current page and the footer need at the panel's width. The order of events when a cue arrives:

1. `CopilotTab.set_cue()` calls `setText()` on the label and emits `content_changed`.
2. `ExpandedView.refresh_size()` calls `content_height()`, which calls `natural_height(part, width)` for each part.
3. `natural_height()` calls `updateGeometry()` on every descendant widget, invalidates every descendant layout, and asks `heightForWidth(width)`.
4. `request_resize` carries the result to `NotchWindow.handle_tab_resize()`, which animates the window to it in 250 ms.

Step 3 is where the bug was. Qt lays out lazily: `setText()` tells the label's parent "lay out again" by posting a `LayoutRequest` event, and each level passes it up when its own event is delivered. Until then a parent layout answers size questions from the size it cached for each child. Asking in the same turn, as step 2 does, got the old height for the card around the label.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to get a fresh height | Call `updateGeometry()` on each descendant, which drops its cached size | Deliver the queued `LayoutRequest` events with `sendPostedEvents()` | A walk over a few dozen widgets per measurement (36 on the Live copilot tab). Delivering events early runs other objects' handlers in the middle of a setter and did not fix a panel expanded before its first show. |
| When to measure | In the same turn as the change | Again on the next turn | None found; a second pass would resize twice. |
| Where | In `natural_height()` | In each setter | None; every caller is covered. |

### Closing the window: stop listening first, quit second (2026-11-27)

The scan found that closing the notch hid it and left the session capturing. The window is a `Tool` window, which Qt leaves out of quit-on-last-window-closed, so the event loop kept running; and the only code that stopped the session sat after the event loop, in `main()`.

The fix was split, and the split is the decision worth learning from. The finding holds two problems of different weight: a microphone open with nothing on screen (harm to the user and to the other party on the call), and a process left running (untidy). The first is closed by ten lines that touch nothing else: `closeEvent` calls `_end_capture()`, which calls `session.stop(wait=False)`. The second needs `QApplication.quit()` from inside a close event, and that has to be checked against the close `run_app()` makes itself while quitting and against the preview. So the harm was removed first and alone, and the quit is a later step.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| What a close means | End the meeting | Refuse the close | A stray close ends the meeting for good. A refused close would fight the user, and the app's own close on the way out would have to be told apart and let through. |
| Which stop | `stop(wait=False)` | The waiting `stop()` | The GUI thread never waits on a network call. The meeting row is ended on a helper thread; on a quit, `main()`'s waiting `stop()` joins that thread. |
| Where | `closeEvent` | `shutdown()` | Two places stop the session (a close, and `main()` after the loop). `shutdown()` stays a window clean-up that is safe to connect to `aboutToQuit`. |
| A stop that fails | Log, and close anyway | Toast or refuse | Seen only in the log. |

The rule behind it: the window is the only control the user has over the microphone, so every way the window can go away has to end at `Session.stop()`. Hiding, collapsing and switching tabs do not go away; closing does.

The second step added the quit, one call at the end of `closeEvent`. Its questions were about Qt, and each was answered by a probe before the line was written (the output is in the journal):

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| How to end the app | An explicit `QApplication.quit()` | Make Qt count the window (`WA_QuitOnClose`) | Every close of the notch quits the application; the window cannot be closed and reopened in one run. One quit path, the same as Ctrl+C. |
| Ask before ending a meeting | No, quit at once | A confirmation on close | A stray close ends the meeting. A confirmation needs a refusable close, and a refused close cancels `quit()`, which would break Ctrl+C; the question belongs to a quit button (open item §1.1). |
| Is `quit()` safe where no loop runs (tests, a second close) | Yes, measured | Guarding the call with a flag | None: a `quit()` with no loop running leaves later loops alone, and a `quit()` inside a quit is harmless. |

The third step asked whether a close that the operating system starts takes the same road. Such a request reaches Qt as a close event for the native window (Alt+F4) or as a quit request for the application (the Dock's Quit, `⌘Q`). Both were sent by hand in tests and both end in `closeEvent`, so nothing in the code had to change. What stays unproven is whether each system really sends its request to a frameless `Tool` window; that needs a person, real Windows and a real display, and is an open manual check in `TODO_CHECKLIST.md` §3 with the steps written out. If a system sends nothing, the notch stays on screen with its Stop button, which is the safe way to fail.

### The session's state: read it, do not infer it (2026-11-27)

The badge, the pill and the footer all draw the session's state, and "listening" is a promise about the microphone. The scan found the promise could be broken after a failure. The first case: an un-mute whose device would not start left the session shown as "listening" with the microphone closed.

The root was one line of reasoning in two places: *if the session is not muted, the microphone is on*. `set_muted(False)` cleared the mute flag before it knew the device had started, and `_report()` picked the state to return to from that flag. The fix replaces the inference with a fact. `_audio_on` is set where the source is started and cleared where it is stopped, and everything that used to ask "muted?" when it meant "is the microphone open?" now asks the flag.

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| Where the fact lives | A flag in `Session`, beside the two calls that change it | A new method on every audio source | The flag knows what the session asked for, not what the hardware did afterwards. A device unplugged mid-meeting is still "open" until a read fails. |
| After a failed un-mute | Stay muted, show "error" | Become un-muted | The next meeting also starts muted if the user stops instead of retrying. In return the button that failed is the button that retries. |
| Which state to return to after a failed call | The one the microphone is in; "error" if it is neither open nor muted | Always "listening" or "muted" | A session can now rest in "error" while running, until the user acts. That is the truth in that case, and the window already treats "error" as a running state with Stop available. |

A rule worth keeping from it: a status shown to the user should be computed from the thing it describes, at the moment it is shown, and not from a second variable that usually agrees with it.

The second case was about *whose* failure it is. Stop waits 5 seconds for the worker and a network call can hang for 30, so a call from one meeting can fail inside the next. The session already marked every result with the run it came from and dropped the stale ones; failures had been left out of that rule. Now `_report()` takes the run as well. The decision inside it was how wide to draw "stale": a failure from an earlier meeting is dropped; a failure that arrives after Stop with no new meeting is still reported, because that is a separate open item with a test that describes today's behaviour, and changing it belongs to that item.

The third case was about *when*. The report read the microphone and then set the state, and a click on the mute button could run in between and be overwritten by the older reading. The two moves now happen under the state lock. The interesting choice was how little to lock:

| Question | Chosen | Turned down | Cost of the choice |
| :--- | :--- | :--- | :--- |
| What to make indivisible | The report's read-and-set only | Mute, un-mute and report all under one lock | Correctness rests on an ordering rule instead of a big lock: *whoever changes the microphone sets the state afterwards*. Break that rule in a new method and the race is back. The rule is in a comment at the lock. |
| Proving a race is gone | A test that forces the bad order with a second thread | Repeating a normal test many times | The test reaches into a private method. A race test that passes by luck proves nothing, so the reach is worth it. |

A review later the same day tightened two of these. The report is now locked from its first line to its last, not only around the final read-and-set, after a forced interleaving showed a meeting started mid-report could still be flashed "Error"; and the flag `_audio_on`, the heart of step 1, got tests of its own after the reviewer showed that six one-line changes to it went unnoticed by all 734 tests.

Taken together the three cases gave the session one sentence it can now keep: the state it reports after a failure is read from the real microphone, for the meeting the failure belongs to, in a single locked action.

### The capture controls: one click per burst, a clean start, a failure that stays (2026-11-27)

Three privacy findings, fixed in one session in `ui/` only. Each is a case of the screen or a button saying one thing while the microphone or the content was another.

**A double-click.** Qt sends a double-click as press, release, `MouseButtonDblClick`, release, and a button turns that into two clicks. On a button that toggles, the second click undoes the first: Mute un-muted, Stop started a new meeting, "Hide island in screen share" showed the notch again. `ClickGuard` (`ui/widgets.py`) is an event filter on those three buttons. It drops the double-click event, and any left press within `QApplication.doubleClickInterval()` of the last press it accepted.

| Decision | Chosen | Rejected | Cost |
| :--- | :--- | :--- | :--- |
| Where | An event filter on the button | A time check in the click handlers | None found; `click()` in code and the keyboard never reach the filter, so no existing test changed |
| When the first click acts | At once | After the interval, the textbook way to tell a click from a double-click | None; a privacy action must not wait 400 ms |
| What is dropped | Every later click of the burst | Only clicks that would turn capture on | A deliberate Stop within 400 ms of a Start is dropped |
| How a burst is recognised | The event type and a clock | The event type alone | The third click of a burst is a plain press to Qt; the clock catches it |

**A new meeting.** `start_listening()` now calls `_clear_live_view()` just before `session.start()`: cue, both target badges, leverage, rationale and transcript go back to their placeholders. Before `start()`, so that the old client's words are never under a "Listening" badge and the new meeting's first words are never wiped. At the start of the next meeting and not at the end of the last, so the advice can still be read after the call.

**A new meeting, the levers (added after the independent scan).** `_start_clean()` also unticks the trade levers through `NegotiationTab.clear_levers()`, so the next client's live quote, deal form and Save Deal start from the agency's target. The call sits after `_start_clean()` has read the deal form and before it resets the target, because every recalculation rewrites the deal's value field. What was turned down: telling a lever left over from the last client from one ticked in preparation for the next. The window has no way to know, and a wrong price in the database costs more than a lever to tick again. The Smart Quoter is emptied by the same function through `NegotiationTab.clear_quote()` (no service, the first timeline and retainer, the state the tab is built in), so "Copy Quote Summary" in a new meeting cannot hold or store the last client's quote. A quote prepared before Start is emptied too; that is the cost of having one rule. The promise is now held by one test that does not list controls: it moves every checkbox, dropdown and field it finds on the tabs, and after the next Start allows two differences from a first meeting, both written down (the details stay open and hold only the placeholder). Mute and the screen-share switch are the owner's and are left out by name.

**A failed call.** The session goes back to "listening" right after a failed call, correctly, because the microphone is on. The window now remembers the failure (`_call_failed`) and shows it where the user is looking: a steady red "Error" on the pill and "Listening, but the last call failed" on the status line, until the session reports `recovered`, the user mutes or un-mutes, or a new meeting starts (a transcript or advice alone no longer clears it, because both are now shown even when storing them failed). The badge and footer keep saying the microphone is on. Two true statements are shown side by side instead of one of them hiding the other. `recovered` was added in a follow-up the same day: a call that works but hears nothing sent no event, so the mark outlived the failure in a quiet room. The session now says so once, from `step()`, under the lock `_report()` uses; it does not announce every call that works, which would be an event every five seconds carrying no news.

### Saving a deal: once per form, and not into the next meeting (2026-11-27)

`Store.save_deal()` is an `INSERT`, and the window called it on every click. Three things followed: a double-click made two deals, a second click a minute later made two deals, and the next meeting's "Save Deal" stored the last client again. They were fixed as three steps, and none touched the store.

1. **A double-click** is stopped by `ClickGuard` on both Save buttons.
2. **A repeat** is stopped in `save_deal()`: the window remembers the form values and the meeting id of the last deal written (`_saved_deal`). The same again writes nothing and the toast says "Already saved". It is remembered after the write, so a failed save can be retried.
3. **A carry-over** is stopped in `start_listening()`: if the form still equals that last saved deal, `DealsTab.reset()` returns it to the session title, the negotiated value, an empty next action and the default dropdowns.

The rule in step 3 is narrow on purpose. The form is reset only when it is known to be the last meeting's saved deal. Anything the user typed since, and anything not yet saved, stays, because the window cannot tell old leftovers from notes for the coming call, and deleting someone's typing is worse than keeping it.

What is still missing is a way to correct a saved deal. A form saved, fixed and saved again is two rows, because with no list of deals on screen there is nothing to say which row the user means. That is the open "list of saved deals and editing" item in the checklist, §1.5.

### Untrusted numbers and unreliable disks (2026-11-27)

Two first steps on findings from the scan, both about what the window may believe.

**The model's target.** Everything the model returns is treated as untrusted, because what it reads is whatever is said on the call. Text was already shown as plain text and capped in length. A number was not checked at all: `apply_advice()` now refuses a target below the matrix's floor. The figure is not shown, the last accepted one stays, and a toast and a log line say why. It refuses and does not merely warn, because the pill is read at a glance in the middle of a sentence. The cue's own wording cannot be checked this way and is still shown. A second step the same day went further and stopped displaying the model's figure altogether. That was built on a misreading of the owner's answer and lasted one turn. The owner's decision, and the design now in the code: the model's price is a **suggestion**. `apply_advice()` shows it as "AI suggests $21k" in a grey badge beside the green target when it is at or above the floor; the target itself never moves because of the model. A `Use` button is the owner's way to accept it: `use_suggested_target()` sets the matrix's target (`NegotiationTab.set_target()`), and the live quote, the deal value, the pill and the badge follow. A new meeting returns to the agency's target (`_start_clean()`).

Why this shape: the model reads what the other side says, so its number can be steered by the client; but it can also weigh a deadline or a competing bid that a table cannot. Showing the number with its source, bounded by the floor, and leaving the decision to a click keeps the judgement and removes the steering. It will only be as good as what it is given: today that is one sample file pasted whole into the prompt at launch, with no past deals and no retrieval (checklist §2.8).

**A write that fails.** `Session._process()` used to stop at a failed `log_transcript`, so a locked database blanked the live view while audio kept going to Groq. Writes now go through `_store()`: a failure is reported like any failed call (error event, back-off, the mark on the pill) and the line and the advice are shown anyway. `_process()` returns whether the writes worked and `step()` announces "recovered" only if they did. The cost is stated in the code: the line is on screen and missing from the record. The end of a meeting is treated with more care, because a row with no end is wrong for ever: `_finish()` keeps the id and the real end time of a meeting it could not end, and `_end_unended()` writes them at the next start, stop or quit (`Store.end_meeting(ended_at=)`). The list has its own lock, so the helper thread never holds the session's main lock across a database write. A process killed before a retry still leaves the row open; closing those at start-up is an open item.

The second fix broke an assumption made twice the same morning, that a line on screen means the call behind it worked. The session now reports that fact itself, and the window stopped inferring it from transcripts.

### A panel taller than the screen: cap the window, scroll the tab (2026-11-27)

Step 1 capped the window at the bottom of the screen and let the layout squeeze the tab, which kept every button in view and cut the text. Step 2 puts each tab page in a `QScrollArea`. The window is capped as before; the page keeps its full height and the area shows the part that fits.

| Choice | Taken | Turned down | Why |
| :--- | :--- | :--- | :--- |
| What scrolls | The whole tab, one area per page | The text cards only, with the action row pinned below them | It is one helper for all four tabs and any content. Pinning needs a layout of its own in each tab. The cost: on a capped panel Save Deal is reached by scrolling (open question in step 3) |
| Where the areas sit | Inside the tab stack, one per page | One area around the stack | A stacked layout reports the tallest page's height, so one area would scroll a short tab by a long one's height |
| When a bar may show | Only while the window is capped, decided where the target size is computed (`_fit_view`) | As-needed, decided by the area itself | The window animates to its size. On the way it is shorter than its content, and an as-needed bar would flash on every open |
| The opening bounce | Kept only where a tenth of the height travelled fits between the end size and the bottom of the screen (`motion.OVERSHOOT`, read in `update_geometry`); otherwise `OutCubic` | No bounce on a capped panel only; no bounce at all | The curve goes a tenth past its end, so a capped panel dipped 64px below the screen and a nearly full one up to 50px. The bounce is the Template's look and stays wherever it does no harm |
| Where a scrolled tab stands | Always at its top when it comes into view: on opening the panel, on a tab switch, in a new meeting (`ExpandedView.scroll_to_top()`, three call sites) | Each tab keeping its place, which is what Qt does unasked | Start/Stop Listening and the cue are at the top of the Live copilot tab; a panel reopened at the bottom showed neither. One rule for three cases is easier to predict than a rule per case. The cost: a tab switch loses the place in the tab that was left |
| Width | `page.setMinimumWidth(1)` | Leaving the minimum to the layout | A scroll area honours its widget's minimum width, and a wrapped label's minimum is its longest word. One long word made the page 1,788px wide and took Start/Stop Listening off screen |

The measured height (`content_height()`) is still the uncapped need: it is what decides whether the window is capped at all.

**The meeting end at quit.** A quit is two stops: the closing window's, which does not wait, and the one in `main()`, which waits for the first. The retry of a failed end write used to run only when no stop was under way, so it never ran at a quit. `Session.stop(wait=True)` now retries after the join in every case. After the join, because the helper is what puts the failed end on the list. Two tests take the whole path (2026-11-28): the real `main()` with a window that starts listening and is closed, and a store whose `end_meeting` fails. One failure is repaired by `main()`'s stop. Two leave the meeting open, with one error shown, one log line and exit code 0: the list of failed ends is in memory and the process is leaving, so only a repair at the next launch can end it (checklist §2.5, not built). The trade-off taken: the quit does not wait or retry in a loop for a database that stays locked; leaving promptly comes first.

### Planned, not built: screen awareness (requested 2026-11-27)

The owner wants ALFRED to know what is on the screen: on a key outside a meeting, without the key in a meeting, with a setting to make the key necessary there too. The question that came with it was whether looking all the time is too heavy. The steps are in checklist §2.11; this is the reasoning to keep.

| Part of a look | Cost | What follows |
| :--- | :--- | :--- |
| Grabbing the screen | Milliseconds, local | It can be done often |
| Comparing it with the last frame sent | Less than that, on a small greyscale copy | It decides whether anything is sent |
| Sending a frame to a vision model | Seconds, many tokens, a share of the rate limit | It is done only after a change, and not more often than a set interval |
| What the frame holds | Everything on the screen, other windows included, goes to Groq | Off until switched on, said on the Privacy tab, never stored |

So the owner's instinct was right about the result and the cause is a different one: it is not the machine that is loaded, it is the model call and what is sent with it. A key is not needed in a meeting once sending is tied to change.

**Decided by the owner (2026-11-27), not built.** The key is `Ctrl+Shift+K` (`⌘⇧K` on macOS). Outside a meeting a look comes back as a cue on the Live copilot tab marked "From your screen"; in a meeting it is context for the next advice. The feature is off until switched on; once on, looks in a meeting are automatic and a setting makes them key-only (`ALFRED_SCREEN_IN_MEETINGS`: `off`, `key`, `auto`).

Two things the design has to respect. `core/` never imports PyQt, so the grab lives in `ui/` behind an interface, as the audio source does. And the advice model reads text only, so a look needs a vision-capable Groq model, named by its own setting.

### The context folder: made for the owner, named on the screen (2026-11-28)

Step 1 of the security review's main finding moved real prices out of the repository; these two steps make that usable. At start-up `ensure_context_dir()` makes the per-user `context` folder, and the Privacy tab says which folder is read.

| Question | Choice | Why |
| :--- | :--- | :--- |
| Who makes the folder, and when | `main()`, once the database has opened; `load_settings()` only reads | Reading settings must stay free of side effects (tests and tools call it); a start that fails leaves nothing new behind |
| How it is made private | The data folder, then `context`, each with mode 0700 | `mkdir(parents=True)` gives the mode to the last folder only |
| An existing folder | Left as it is | Its permissions and contents are the owner's; a warning about wide permissions is a separate step |
| The variable is set, whatever it names (since step 3c-i, the same day; before that only "another place") | Nothing is made, nothing is said, and the home folder is not asked for | The owner chose where the files live; `Settings.context_dir_from_variable` records the fact, so no path is compared |
| A test run that must stay in the repo | `ALFRED_DB_PATH` inside the repo and `ALFRED_CONTEXT_DIR="$PWD/context"` | Without the second, start-up makes the folder in the real home; `TESTING_MANUAL.md` section 1.4 has the commands and a check |
| The folder cannot be made, or there is no home folder | One warning, the reason alone, and the app starts on the sample | A convenience must never stop a meeting |
| What the tab says on the sample | An amber line, the per-user folder, and when ALFRED will read it | The owner must know the prices on screen are not theirs, and what to do about it |
| A long path | Shown whole, with zero-width break points after separators and every 24 characters of a name | An elided path cannot be acted on, and a tooltip needs a mouse; the panel's width is fixed, so the risk was a cut line, not a wider panel |
| No settings (demo, tests) | The card is hidden | No folder is read, so there is nothing true to say |

**Trade-off kept on purpose:** `Settings` does not record that the variable chose the folder, so the tab hedges ("unless ALFRED_CONTEXT_DIR is set") and three small edges are pinned as they are (checklist §4, L1 step 3c).

**Changed in the second round (step 3c-i):** the settings now record it and start-up uses it, which removed the three edges. The tab still compares paths and still hedges; that is step 3c-ii.

**Changed in the third round (step 3c-ii and the no-home line):** the card reads the record. Its four states: the sample as the fallback (the per-user folder is offered); the sample because the variable names it (the variable is named, no folder is offered, since a file there would not be read); a real folder set by the variable; a real folder alone. And with no home folder, `load_settings()` refuses to guess: every path must then come from a variable, and the error is one line that names the variables missing (`main()` exits 2). The sample is a fallback for a new user, not for an account set up without a home.

**Added in the fourth round (step 3b-i), not wired yet:** `context_problem(folder)` in `core/llm.py` says why a folder would give the model nothing: `"missing"`, `"empty"` or `"unreadable"`, or `None` when it gives at least one file. It uses the loader's own listing (`_context_files()`), so the two cannot drift, plus one listing of its own, because `glob()` shows a folder that cannot be listed as empty. Today a missing or empty folder named by the variable still reads as normal on the tab while the model is told "(no context files found)"; the tab is step 3b-ii. A context file that cannot be opened still ends a live start in a traceback (3b-iv, pinned by a test named `test_today_...`).

**Changed in the fifth round (steps 3b-ii and 3b-iv):** the window asks `context_problem()` once when it is built with settings, and a problem comes before every other state of the card: a red "ALFRED has no context to advise from.", the reason in the past tense ("... when ALFRED was opened"), the folder. And `load_context()` now gives every file or raises `ContextError` naming the one it could not read; `main()` turns that into one line and exit code 2, as for a database that cannot be opened. A live call never starts on part of the context. Still as it was: a folder with no file at all lets a live session start on "(no context files found)" (step 3b-v, the lead's pick is to refuse that too).

**Changed in the sixth round (step 3b-v):** it is refused. On the live path `build_session()` runs the loader first (so a file that cannot be read is still named) and then asks `context_problem()`; any answer is a `ContextError` with no file name, and `main()` prints "the context folder was not found", "has no .md file" or "cannot be read", with "; check ALFRED_CONTEXT_DIR" when the variable named the folder. A live session never starts without the whole context; the idle app never looks. One thing is left as it was on purpose and is the owner's to decide (3b-vii): with no file in the per-user folder a live call runs on the sample's demo prices, said in amber on the Privacy tab and nowhere else.

**Changed in the seventh round (step 3b-iii):** the chooser asks the same function. `_context_dir_in_use()` takes the sample only when `context_problem()` says the per-user folder is missing or empty; a folder that could not be read stays the one in use, so the tab shows it in red and a live start is refused. One function now answers for the chooser, the loader's check, the tab and the start; there is no second listing left to disagree with it.

**Changed in `alfred-core` (step 3b-viii):** the refusal says which kind of folder. With no variable and the per-user folder in use, `main()` prints `ALFRED: the per-user context folder cannot be read`; with the variable set the line and its hint are as they were; the sample's lines are unchanged for now (step 3b-x). `_context_folder_named(settings)` in `core/session.py` chooses the subject and `_NO_CONTEXT` holds only what is said of the folder, so one rule words all three reasons. Still no path in any line.

**Changed in `alfred-edit` (step 3b-x, 2026-11-29):** the sample is named too. With no variable and the sample in use, a refusal reads `ALFRED: the sample context folder was not found` (or `has no .md file`, `cannot be read`): a broken sample is a damaged checkout, and the line must not send the owner to their own folder. With the variable set the line is the plain one also when the variable names the sample, because `main()` then names the variable to check. Settings that lack either answer still get the plain wording. Three subjects, one function, still no path.

### Fonts: measured before changed (2026-11-28)

The owner's decision is system fonts, Inter and SF Pro preferred, nothing bundled. Before `ui/theme.py` was touched, one step measured what the change would do on the one machine there is (checklist §1.8, step 1; scripts in `.pytest_cache/fonts/`).

| Question | Measured | What follows |
| :--- | :--- | :--- |
| Can "SF Pro" be asked for by name | No. Qt knows no such family; `.AppleSystemUIFont` is the name that reaches the system font. Unknown names reach it too, by fallback and at the price of a warning | The stack names `.AppleSystemUIFont`, not "SF Pro" |
| Is Inter there | Not on this Mac. It stays first in the stack because the owner prefers it where it is installed | The start-up warning names it until the stacks are filtered to installed families (step 6) |
| What draws the text today | Helvetica Neue for body text, the system font for the pill's title, Menlo for mono | The visible change is body text moving to the system font |
| What moves | Pill content 243 to 255 pixels wide; Copilot 551 to 548 high; three tabs not at all | The panel's sizes are not at risk |
| What breaks | One button 4 pixels too narrow, one test off by one pixel | Each is a step of its own, done before the stacks change (steps 2 and 3) |

**Trade-off:** a whole step that changes nothing. It paid at once: the two things that would have broken are known and small, and the obvious way to write the stack ("SF Pro") is known not to work.

**Changed in the second round (font step 2):** `OpenMatrixBtn` lost its fixed 110 pixels and takes its width from its text. The test that guards it names no font: it builds the window from the stylesheet with every size 2 pixels larger and asks that no button in view be narrower than its size hint. A second test asks that the button grow with its text, since a larger fixed number would have passed the first.

### A window the test let go of: the suite's crash (2026-11-28, diagnosed, not fixed)

The suite sometimes ended in a segmentation fault in its first test. The cause is in how tests hold windows, not in the app.

| Question | Answer | How it is known |
| :--- | :--- | :--- |
| What is deleted | The whole window, 223 Python objects, with its C++ side | A collection forced inside the dot's `paintEvent` reports it |
| Why then | The test returned and kept no reference; the window is a cycle only the collector frees, and the collector may run inside a method Qt is calling on it | With the window kept, the same forced collection frees 0 objects |
| Can the app do it | No: `run_app()` holds the window through `app.exec()` | A kept window under threshold 1, pulsing and toggled, survives |
| Why the first test | It is the first of 94 that leave a window behind | A census plugin |
| The fix chosen | The harness keeps every top-level widget until the test's fixtures are torn down | The whole suite passes under forced collection with it; not built yet |

**Fixed in the third round (the crash line's step 2):** `tests/conftest.py` now holds what a test lets go of. A wrapper around the test call, registered so that it is the innermost, puts every top-level widget into a list on the test item when the body ends, before pytest-qt processes the body's events; an autouse fixture empties the list when the test's fixtures go; `make_notch` keeps its own windows from the moment they are made. The proof is the whole suite passing while a collection is forced inside every paint of the dot and every event filter, and the same forced run ending in a segmentation fault with the old file. **Trade-off:** a window now lives a little longer than the test that made it, to the teardown of that test's fixtures; a test that wants to see a window die must ask after that, and the suite's four runs were about 2 seconds slower, cause not found.

**The windows that stay (2026-11-28, `alfred-try`; nothing changed).** A note from the crash's diagnosis said seven closed windows stayed referenced to the end of a session. Counted with a plugin, they are 51, and up to 168 at once. pytest-qt closes each registered window with `deleteLater()`; PyQt keeps the Python object until Qt delivers that delete; between tests no event loop runs, so it is never delivered. One more window hangs on a module-level exception that a test raises again and again, through its traceback. Two last one test each (`sys.last_traceback` after a failing slot, pytest's captured log record). None of it is the app's: `run_app()` never defers its window's delete. What it costs the tests is an open line in §3, with the measurement first.

**What they cost, measured before any fix (2026-11-29).** The guess was time: the harness copies the list of top-level widgets at every test, and the list grows. Measured, that copying is 0.078 seconds in a whole run. The cost is memory: the suite peaks at about 930 MB, and at about 205 MB on a copy where the deferred deletes are delivered in the harness's teardown (nine runs each, CPU time equal within the noise). On that copy the suite passes, the count of windows at the end is 1, and the crash stays away under the first test at collector thresholds 1 to 40 and under a forced collection, while a control copy with the protection off crashes. The fix is three lines in the file that holds the crash's fix, so it is its own step with its own test (checklist §3).

**Fixed (2026-11-29, checklist §3, the pile-up line, step 2).** Three lines in `held_widgets`' teardown deliver the deferred deletes. They stand before the harness lets go of what it holds, not after: let go of first, a held widget could be collected while Qt is running a `destroyed` slot or an event filter for a delete, and a collection inside code Qt is running is exactly what the crash was. The measurement had used the other order and passed; the agent who built it ran the case that tells the two apart and changed the order. The suite's peak memory is 197 MB, and one window is alive at the end of a session (step 3 of the line).

**A quit request with no loop running (2026-11-29; found, named, not yet remedied).** One test sends the application the quit request that the macOS Dock sends. In the app that request arrives inside `app.exec()`, which returns, and all is well. In the test no event loop is running, and Qt is left "quitting": every later `QEventLoop.exec()` returns -1 at once. pytest-qt's waits are built on such loops, so the first later test that waits spins for its whole timeout, and the work that spinning queues makes its teardown take minutes. The suite's order hid it: the tests after that one wait on nothing. One turn of `QApplication.exec()` ended by `app.exit(0)` takes the state back; `processEvents()` does not. The remedy belongs in the helper that sends the request (checklist §3), so nobody who reuses it has to know. **Built the same day:** `quit_request()` in `tests/test_close_quits.py` sends the request and takes it back in a `finally`; the pair that hung passes in 0.4 seconds.

### Planned, not built: motion (requested 2026-11-28)

The owner finds the app too static and asked for motion and UI animations that fit it. The steps are in checklist §1.9; this is the reasoning to keep.

| Question | Answer | Why |
| :--- | :--- | :--- |
| What "fits" | Short, quiet motion with a job: what changed, where it came from, that a press was felt | ALFRED is watched sideways during a sales call; the design text says "stoic, immediate" |
| What never moves | Text being read in a call; the end layout | A cue that slides while it is read costs the sentence; the pixel tests pin the end states |
| What loops | Only the listening pulse | A loop is a claim on the eye, and only "the microphone is on" earns one |
| What turns it off | One switch, which follows the system's reduce-motion setting and which tests can set | One place to honour the setting; a suite that does not wait for animations |
| With what | Qt's own animation classes | Nothing bundled or downloaded; a Qt stylesheet has no transitions, so hover and pressed need code |
| In what order | A survey, then the switch, then one animation a step | The survey sizes the rest; an animation added before the switch has to be opened again |

**Trade-off:** the first three steps add nothing the owner can see. They are what lets each later step be one small, tested change.

**Decided after the survey (checklist §1.9 step 1, `MOTION_SURVEY_2026-11-28.md`):**

| Name | Value | For |
| :--- | :--- | :--- |
| `QUICK` | 120 ms | something small: the dot's colour |
| `STANDARD` | 200 ms | content arriving: veils, the tab marker, the range bar |
| `RESIZE` | 250 ms | the panel changing height (today) |
| `OPEN` | 350 ms | opening and closing (today) |
| `NOTICE` | 600 ms | a mark that something new is there, decaying |
| `PULSE` | 2000 ms | the listening pulse (today) |
| `SETTLE`, `BOUNCE`, `BREATHE` | `OutCubic`; `OutBack` 0.1; `SineCurve` | what arrives; the opening where there is room; the pulse |

**Built: the switch (checklist §1.9 step 2, 2026-11-28).** `ui/motion.py` holds the table above and three functions. Every animation is started with `motion.start(animation)`; a duration or a curve is written in that file and nowhere else.

| Question | Answer | Why |
| :--- | :--- | :--- |
| What does "off" do to an animation that ends | It is started and put at its end inside the call | A stopped `QPropertyAnimation` ignores `setCurrentTime`, so the end value cannot be applied without starting it; and this way `finished` is emitted, so code that waits for the end needs no second path |
| What does "off" do to a loop | Started and stopped inside the call, which leaves it at its rest value; also one that was running | "Steady" has to be a state the dot is put in, not one it happens to be in |
| Who decides | `enabled()`: the override if one is set, else the system's reduce-motion setting, else on | One place. Where Qt cannot say (no application yet, a Qt older than the hint) motion is on, and nothing raises |
| How the tests use it | Off for every test; `motion_on` for the 62 that are about motion | Pixel checks never land half way, and the suite does not wait |
| How we know the old tests still mean the same | With motion forced on in the fixture, all 1281 old tests pass | No assertion was edited; only decorators were added |

**Trade-off:** the suite now runs the app in a mode the owner does not see by default. Three things keep that honest: the 62 marked tests run the real thing, `tests/test_motion.py` pins both modes, and the forced-on run above can be repeated at any step (`.pytest_cache/lead_motion_check.py` holds the one-line change).

**Built: the switch follows the system (checklist §1.9 step 3, 2026-11-29).** Qt has the setting itself (`QGuiApplication.styleHints().accessibility().motionPreference()`, with a signal when it changes), so the per-platform lookup the first checklist line expected was never written.

| Question | Answer | Why |
| :--- | :--- | :--- |
| What if the setting changes while the app is open | The window is told (`motion.on_change()`), plays a running opening out and puts the dot steady; when motion is back the dot pulses again where it would | A setting that needs a restart is a setting the user thinks is broken |
| What if Qt has no such hint | Motion is on, nothing raises | `requirements.txt` allows PyQt6 from 6.5 and the hint is newer; an app that will not start on an older Qt is a worse fault than one that animates |
| Who knows the Qt API | `ui/motion.py` only | A window asks `motion`; the day the API changes, one file does |
| What `shutdown()` does | Takes the window off the signal | The application outlives the window, as with the screen signals |
| How it is tested | The real hint object, signal and connection, with only the returned value patched; and one child process with nothing patched | A test that replaces the function it tests proves the replacement |

**Not known:** whether the Mac's and Windows' own plugins report the setting. It cannot be changed from inside the repo; it waits for a real machine with the setting on.

**Built: a window that ends stops what moves under it (checklist §1.9 step 4, 2026-11-29).** Before the veils, markers and rings are written, `shutdown()` stopped two animations by name. Each later step would have had to add its own line, and a forgotten one is a timer firing under a closed window.

| Question | Answer | Why |
| :--- | :--- | :--- |
| What does `shutdown()` stop | Every `QAbstractAnimation` it finds under the window | A list of names is a list someone forgets to add to |
| What makes that enough | The rule in `ui/motion.py`: an animation is created with a parent that is the window or a widget inside it | `findChildren` sees only descendants |
| What a stop must leave behind | The owner's business, before the window's stop: the pulse's flag is cleared first, which puts the dot at full opacity | A generic stop cannot know what "at rest" means for each animation |
| How the test covers animations not yet written | It finds everything under the window, starts each itself, ends the window, and asserts none runs; a planted animation the window never heard of stands for the future | A test that names today's two would pass on the day a third is forgotten |

**Known and left:** a call that moves the window (`toggle_expand()` and eleven others) still starts the animation on a window that has ended. In the app the quit follows the close; checklist §1.9 step 4a.

**Built: a held button looks held (checklist §1.9 step 5a, 2026-11-29).** The first thing of the motion work that can be seen. It is not an animation: a press is answered in the same frame, by seven `:pressed` rules in the stylesheet.

| Question | Answer | Why |
| :--- | :--- | :--- |
| How different is "held" | One rung past hover on the ladder the stylesheet already has (white at 0.05, `$hover`, 0.2, 0.3) | No new hue; the eye already reads that ladder as "more attention" |
| Why is a held tab two rungs past hover | One rung is the open tab's own fill: a tab being pressed looked like the tab that is open | Found by the test, which compares a held button with a checked one, not by eye |
| What about a button that is checked | Its own held rule, one rung above its checked fill; border and strong text stay | Held must not read as "no longer checked" |
| What about a disabled button | Every rule has `:enabled` | A button that does nothing must not answer |
| What may not change | Geometry, the style's contents rectangle, size hint, the window's size | The pixel tests pin the layout; the size hint alone missed a padding change, the contents rectangle caught it |

**Not known:** whether one rung is enough to be seen on a real display. The test proves the pictures differ; step 13 judges by eye.

**Built: the pill answers the pointer (checklist §1.9 step 5b, 2026-11-29), with one route still open.**

| Question | Answer | Why |
| :--- | :--- | :--- |
| What changes | The border, from white at 0.1 to white at 0.2 | The next border value the stylesheet already has; the inside of the pill is text that is read, and is left alone |
| Why not the Template's slight scale | Dropped | The pill is a fixed-size window; a scale would move the window or clip |
| Why a property and not `:hover` | `#IslandCollapsed:hover` draws nothing (the survey's run); a property set on enter and cleared on leave, with the pill re-polished, does | The pill is a styled frame inside a translucent window |
| Why is it cleared on hide | A click opens the panel over the pill and no leave is sent | A pill shown again later would still be lit |
| What only the pill sees | A rule on a child of the pill that depends on `hovered` draws nothing | Only the pill is re-polished; a child would need its own |

**Open (step 5c):** after a collapse with the pointer where the panel was, the pill is lit with nothing pointing at it. It is shown at the panel's size, gets an enter, shrinks, and gets no leave until the pointer moves. The design for the step: the pill is lit only while the cursor is really over it, asked on enter and at each resize.

**Closed (step 5c, 2026-11-29, `alfred-edit`).** The pill no longer believes the event; it asks the cursor.

| Question | Answer | Why |
| :--- | :--- | :--- |
| When is the pill lit | While `QCursor.pos()` is inside it, asked on enter and at every resize (`CollapsedView.sync_hover()`; the window calls it too, at a move, since step 5d, and once it has been shown, since step 5g) | An enter says what was true when it was sent; the window shrinks from under the pointer afterwards and nothing says so |
| Why keep the clearing on hide and on leave | They are still true when they come | A leave is never wrong; a hidden pill is never pointed at |
| How a test places the cursor | `QCursor.pos` is replaced for the file; `QCursor.setPos` is never called | On a real display `setPos` moves the owner's pointer |
| What the test cannot show | That a display sends the enter at the panel's size and no leave after the shrink | Offscreen Qt tells nobody; the test sends that enter itself, at the moment the pill is shown |

**Still open:** a window moved without a change of size asks nobody (step 5d), and the other test files leave the cursor where the platform has it (step 5e).

**Closed (steps 5d and 5e, 2026-11-29, `alfred-edit`).**

| Question | Answer | Why |
| :--- | :--- | :--- |
| Who notices a move | The window's `moveEvent`, which has the pill ask (`sync_hover()`) | A widget inside a window is not told that the window moved: its own place in the window is the same |
| Why not in `reposition()` | Turned down | It is one way a window moves; the event covers them all |
| Why only while the pill is in sight | A move of the open panel must not light the pill behind it | It would be shown lit at the next collapse if nothing asked again |
| Who answers for the cursor in tests | The harness, for every test file | The machine's pointer is the machine's; see "Testing approach" |

**Not known (step 5f):** a hidden window that is moved and then shown under the cursor. **Noted, not a fault:** with motion on, the closing animation moves the window at every frame, so the move check also does what the resize check of step 5c does; only the cases with motion off pin the resize check alone.

**Probed (step 5f, 2026-11-29, `alfred-edit`), and the cure decided, not built (step 5g).** A window that was hidden and is shown again with the cursor resting on the pill has a dark pill until the pointer moves. The app never hides its window itself, so this is what the system's hide and show would give, and it errs to dark.

| Design | Verdict | Why |
| :--- | :--- | :--- |
| The pill asks in its `showEvent` (the lead's first design) | Wrong, by a run | A hidden window that was moved keeps its native window at the old place until `show()` is nearly done; `mapFromGlobal` answers for the old place, and a pill moved away from the cursor is then lit: the harmful direction |
| `sync_hover()` works from the widgets' own geometry | Turned down | Right at every instant offscreen, but it replaces the accepted expression of step 5c and cannot be checked without a display for scaling or several screens |
| The window asks for the pill at `ShowToParent`, with the guard of `moveEvent` | Chosen | The first moment the mapping is right, still inside `show()`; the expression of step 5c stays. It leans on the order of Qt's events at show, seen offscreen only, so a look on a real display joins step 13 |

**Built (step 5g, 2026-11-29, `alfred-v2`).** `NotchWindow.event()` hands every event to `super().event()` first and returns its answer; when the event is `ShowToParent` and the pill is in sight, the pill asks (`sync_hover()`). Proof: the six cases failed with the marks off, pass with the override, and fail again with it taken out. `Show` in place of `ShowToParent` is too early and fails eight cases, among them the four where a lit pill is moved away while hidden: the harmful direction the table's first row names. **Not pinned:** the guard. With `isVisible()` taken out nothing fails (step 5g-ii). **Not seen:** a real display (step 13); the backend agent's read of the change is step 5g-i.

**Pinned and read (steps 5g-ii and 5g-i, 2026-11-29, `alfred-v2`).** The guard is pinned now: an open panel hidden and shown again with the cursor over the hidden pill's place leaves that pill at rest, and with the guard out the test fails, because the pill would be lit behind the panel and nothing would put it back. So the guard is needed, not only tidy. The backend agent's read found the override sound (it swallows nothing, cannot run before the pill exists, and is the only `event()` override) and one way back into sight it does not cover:

| The window comes back by | `ShowToParent` | The pill under a resting cursor |
| :--- | :--- | :--- |
| `hide()` then `show()`, `setVisible()`, `close()` then `show()`, a first `show()` | Sent | Lit |
| `showMinimized()` then `showNormal()` | Not sent (`WindowStateChange` and `Show` only) | Dark until the pointer moves |

The app never minimises its window and the window has no minimise button; whether the system can minimise a frameless `Tool` window is not known without a real display. Open as step 5g-iii, a decision first. Decided and built on 2026-11-30 (`alfred-v2-try`, steps 5g-iii and 5g-iv): since it cannot be shown that the window is never minimised, the window also asks at the `Show` the system sends on a restore, and a pill restored under a resting cursor is lit. A window moved while it is minimised is open (step 5g-v, problem 191). Since 2026-12-01 (step 5g-vii) a window that moves while it is minimised does not ask either: its pill counts as visible to Qt and nothing of it is seen, so `moveEvent` leaves it at rest; what a window moved while minimised answers when it is restored is not known without a real display (step 5g-viii).

**Built: the veil itself, used nowhere yet (step 6a, 2026-11-29, `alfred-v2`).** Step 6 ("the veil on a tab switch") was a widget, its wiring and three kinds of proof; it was cut in five and only the widget is built. `Veil(parent, color)` in `ui/widgets.py` is a child that paints one colour over the whole of its parent at `alpha`. `lift()` puts it over the parent, opaque, and runs `alpha` to zero (`STANDARD`, `SETTLE`) through `motion.start()`; when the animation finishes it hides.

| Question | Answer | Why |
| :--- | :--- | :--- |
| Where is the animation | `veil.fade`, a child of the veil | The window's shutdown stops what it finds under itself (step 4); nothing has to name it |
| What does motion off do | The veil is hidden when `lift()` returns | `motion.start()` plays an ending animation out inside the call and `finished` hides the veil: no second path |
| Why does it hide itself when it is made | A child that was never hidden is shown with its parent | Without the line the veil sits opaque over the tab the first time the panel shows (three tests fail) |
| Why does `lift()` stop the animation first | `motion.start()` leaves a running animation alone | A second lift would otherwise carry on from where the first was |
| When are duration and curve read | When the veil is made | One place; the test patches the table and makes a veil |

**Built: the veil lets everything through and keeps to its parent (step 6b, 2026-11-29, `alfred-v2-alt`).** A veil over the tab for 200 ms must not take a click or the focus, and the tab changes height while it lifts (`RESIZE` is 250 ms).

| Question | Answer | Why |
| :--- | :--- | :--- |
| How does a click get through | `WA_TransparentForMouseEvents` on the veil | Qt then looks for the widget under the point as if the veil were not there |
| Why is there no focus line | A plain `QWidget` takes no focus by default | The line taken out failed nothing; the Tab test pins the behaviour (a veil given `StrongFocus` fails it) |
| How does it follow its parent | An event filter on the parent: on `Resize`, while the veil is in sight, it takes the parent's rectangle; it never swallows the event | The parent will be `tab_stack`, a `QStackedWidget`, whose layout would make the veil a page |

**Built: a tab arrives under the veil (step 6c, 2026-11-29, `alfred-v2-alt`).** The first animation of the request that is seen. `ExpandedView` has one veil, `tab_veil`, a child of `tab_stack` in the panel's fill; `switch_tab()` lifts it.

| Question | Answer | Why |
| :--- | :--- | :--- |
| What colour | The panel's fill, `QColor(*theme.PANEL_RGBA)` | The tab area is the plain panel for an instant and the tab comes up through it. The fill is kept as numbers beside its stylesheet string, as the shadow's is; nothing parses a string |
| When does it lift | When the tab really changes in a panel that is in sight | The tab already shown has nothing to arrive; a tab chosen from the collapsed pill opens the panel, and the opening is its own step (8) |
| Where in `switch_tab()` | The check first, the lift last | After `setCurrentIndex` the index is already the new one; the veil must be raised over the page the stack has just shown |
| Is the veil a page | No: a child of the stack, never given to `addWidget` | The stack still counts four |

**Trade-off:** the fill's alpha is 250 of 255, so the first frame lets 2% of the new tab through. An opaque veil would differ from the panel around it by the same 2%. Left.

**Tested since (steps 6d and 6e, 2026-11-29, `alfred-v2-alt`).** The Tab walk on a capped panel is the same while the veil lifts (8 cases; a veil given a focus policy fails them all). A window that ends in the middle of a lift **keeps its veil**: `shutdown()` stops the fade, a stop gives no `finished`, and `finished` was the only thing that hid the veil. The test that found it is in the suite as five strict expected failures.

**Decided, not built (step 6e-ii):** the veil hides when its fade stops, for whatever reason. Turned down: naming `tab_veil` in `shutdown()`, which finds what it stops and names nothing.

**Built: a stopped veil hides (step 6e-ii, 2026-11-29, `alfred-v2-dev`).** As decided above: `Veil` listens to its fade's `stateChanged` and hides when the state is Stopped, whether the fade reached its end or was stopped on the way; the `finished` connection is gone. `lift()` stops the fade before it shows the veil, so a lift during a lift still starts opaque. A window ended in the middle of a lift now leaves no veil, by all five ends, and the five expected failures pass without their mark; the old connection fails them and the new test of a fade stopped half way.

**Found, not cured (step 6e-i, the same day).** The system asking for less motion in the middle of a lift leaves the veil clearing: `_on_motion_change()` puts only the window's own animation at its end. One strict expected failure holds the place. **Decided, not built (step 6e-iii):** with motion off, the window puts every running animation it finds under itself that has an end at its end, as `shutdown()` finds what it stops; the endless pulse stays with `_sync_pulse()`. Turned down: naming the veil, since steps 7 to 12 each bring an animation.

**Built: less motion ends whatever is moving (step 6e-iii, 2026-11-29, `alfred-v2-dev`).** As decided above: when the system's setting changes to less motion, `_on_motion_change()` goes through `findChildren(QAbstractAnimation)` and puts each animation that is running and has an end at its end, by its direction, as `motion.start()` does with motion off. The veil's fade ends, the veil hides (step 6e-ii), and an animation of a later step needs no new line. The endless pulse is not touched there; `_sync_pulse()` stops it. The motion code has no known fault left. Open: the `_play_out()` call above the loop is now needless and is to come out (step 6e-vii); a backward animation and a paused one are tested by nothing (steps 6e-v, 6e-vi).

**Tested since (step 6d-i, the same day).** On a capped panel a click at a button of the tab just switched to presses it while the veil is half clear. The click is delivered at the window, so that Qt looks for the widget under the point; sent straight to the button it would pass with a veil that swallows clicks.

**Since (steps 6e-vii and 6d-iii, the same day).** The `_play_out()` call is out of `_on_motion_change()`: the loop is the whole answer to less motion, the window's own animation included, and the test of a running opening now guards the loop. A click beside the controls of a capped tab, on a label or on the margin, leaves the cursor in the field while the veil lifts; a veil that took clicks and the focus fails it. Still open: a backward animation and a paused one (steps 6e-v, 6e-vi).

**Since (step 6e-viii, 2026-12-01, `alfred-v3`).** A paused animation is put at its end too: the loop of `_on_motion_change()` takes every animation that is not stopped and has an end. Nothing in the app pauses one today; the rule is the owner's, that all motion is off when the system asks for less, and a picture held half way would have stayed. Qt stops a paused animation that is set to its end, as it stops a running one (run, not read). The endless pulse is still left to `_sync_pulse()`.

**Decided, and its first part built (steps 8a-ii and 8b-i, 2026-12-01, `alfred-v3-alt`).** The opening gets a second veil over the whole expanded view, lifted in `toggle_expand()`. It has round corners, because a square one shows in the panel's (alpha 112 at 50 ms where the panel has 6; a round one 7). So `Veil` takes a `radius`: 0 paints as before, anything else an antialiased rounded rectangle of no more than half of either side, which is what Qt does with a stylesheet's radius on the 42 px pill. A second toggle needed nothing: a hidden parent hides the veil, and `lift()` starts a running fade again. The veil is not wired in yet (step 8b-ii), so nothing new is seen. Lesson: a cover over a rounded parent has to be rounded the same way, clamp included, or it is seen exactly where the parent is transparent.

**Since (steps 6b-ii and 6d-ii, the same day, tests only).** The click test on the plain parent holds its fade and asks for the veil after the click, so it cannot pass with the veil gone. A tab switched with Space leaves the focus on the tab button, with the veil lifting as with motion off; a veil that took the focus at its lift fails both, and 29 older tests besides.

**Since (steps 6e-v and 6b-i, the same day in `alfred-v2-main`, tests only).** The loop's other branch has its test: an animation running backward is put at its start when less motion is asked. And a fault was found on the plain parent: a parent hidden and resized while its veil lifts comes back under a veil of its old size, because Qt tells a hidden widget of its new size as it is shown, before its children count as visible, and the filter asks `isVisible()`. One strict expected failure says so. The cure is decided and not built (step 6b-iv): the filter asks `not self.isHidden()`, which is false only of a veil that was hidden itself. In the app the veil would come back larger than its tab area and clipped, so nothing is seen (the agent's reading). The "Not built" list below is older than these paragraphs and is left as written.

**Since (steps 6b-iv and 6e-iv, the same day in `alfred-v2-main`).** Built: the filter asks `not self.isHidden()`, so a veil out of sight with its parent takes the parent's new size and one that was hidden itself still leaves it alone; the expected failure passes without its mark. And a parent deleted in the middle of a lift takes the veil and its running fade with it and raises nothing, by `sip.delete()` and by `deleteLater()`. Qt does report the fade as stopped while it destroys it; the veil's slot is not called then because it is connected as a bound method of the veil, a connection that ends with the veil. A lambda in its place runs on a deleted veil and fails the test. No known fault is left in the motion code.

**Built: the tab marker itself, used nowhere yet (step 7a, 2026-11-29, `alfred-v2-main`).** Step 7 ("the marker of the active tab slides to the new tab button") was a widget, a stylesheet rule, the wiring and four kinds of proof; it was cut in seven (7a to 7f) and only the widget is built. `TabMarker(parent, color, radius)` in `ui/widgets.py` is a rounded rect of one colour that travels: `slide(start, end)` puts it at `start`, lowers it under its siblings, shows it and moves its `geometry` to `end` over `STANDARD` on `SETTLE`; it hides whenever its travel is stopped, at the end or on the way, and with motion off it is over and hidden when `slide()` returns. The plan for the rest: it is a child of the tab bar under the tab buttons, whose titles are drawn over it; while it moves, one stylesheet rule switches the checked button's fill off; at the end it hides and the rule's fill is back, so the picture at rest is the stylesheet's own. That hand-back is the point: a painted rounded rect differs from the stylesheet's by 1/255 in some thousand pixels (the survey), so the marker may never be what is seen at rest. Turned down: restyling the buttons at every frame, and a marker that stays as the fill. One line has no test yet, the stop that makes a slide during a slide start again (step 7a-ii). Nothing is seen in the app until step 7c.

**Since (steps 7a-ii and 7b, 2026-11-29 and 2026-11-30, `alfred-v2-main`).** A slide during a slide starts again at its own start, and a test fails without the stop that makes it so. The marker's colour is in the theme as numbers: `HOVER_RGBA = (255, 255, 255, 25)` beside `HOVER`, whose string is left as it is. The 25 was read off Qt, which takes the stylesheet's 0.1 as 25 and not 26; the test paints the numbers and the string over two backgrounds and compares a pixel, and neighbours of 25 fail it. Still nothing is seen in the app: the rule that switches the checked fill off is step 7b-i (decided: a `sliding` property on the tab button), the wiring step 7c.

**Since (steps 7b-i and 7a-i, 2026-11-30, `alfred-v2-next`).** The rule is in `ui/theme.py`: `QPushButton[variant="tab"][sliding="true"]:checked { background-color: transparent; }`. A checked tab button whose `sliding` property is true (set with `theme.set_property`, which restyles it) paints no fill of its own, keeps its title's colour and weight and its size, and has the fill back when the property is false; a press still gets the pressed fill, since that rule is more exact (seen, its test is step 7b-ii). Nothing sets the property yet. Where the rule stands among the rules does not matter: Qt ranks rules by how exact they are first (lesson 331). The marker's picture has its test: held half way it is its own colour and the parent beside it is untouched. Its round corners have none yet (step 7a-iv), nor its place under a sibling button (step 7a-iii). Still nothing is seen in the app: the wiring is step 7c.

**Wired: the marker slides on a tab switch (steps 7a-iii and 7c, 2026-11-30, `alfred-v2-next`).** `ExpandedView.build_tabs()` makes one marker on the tab bar, `self.tab_marker`, a child of the bar outside its layout, in the hover fill's numbers and with the tab rule's radius. `switch_tab()` slides it exactly where it lifts the veil: only for another tab in a panel that is already open, from the place of the button of the tab that was shown to the place of the new tab's button. `slide()` lowers the marker, so it is drawn before the buttons and their titles lie over it; a test on a plain parent holds that, and that a click on a button it lies under reaches the button. With motion off the slide is over when it is asked for and nothing is seen. **What is still wrong on purpose:** the new tab's button is checked at once and paints its own fill, so the marker travels to a place already filled; step 7c-i sets the `sliding` property for the time of the travel and takes it back at the end. The tab buttons keep their places on a switch (the bar gives each a quarter), measured with the tests' font; not seen on a real display.

**The fill travels (steps 7c-i and 7b-ii, 2026-11-30, `alfred-v2-next`).** What was wrong on purpose in the paragraph above is cured. `ExpandedView._on_marker_travel` is connected, as a bound method, to the state of the marker's travel: whenever that state changes, every tab button gets `sliding` = the travel is not stopped and the button is checked. While the marker is on its way the checked tab therefore paints no fill of its own and the marker is the only fill in the bar; when the travel stops, at its end or on the way, the marker hides (its own slot, connected first) and the button's fill is back in the same call, so no frame shows neither or both. `switch_tab()` knows nothing of the property. A second switch during a slide, a stop, less motion asked half way and motion off all come through that one method: the first three as a stop, the last as a start and an end inside `motion.start()`. A press on a sliding tab still shows the pressed fill, by the more exact rule, and has a test. Not yet held by a test: the round corners (7a-iv), the mouse attribute alone (7a-v), the end being pixel-equal to the stylesheet's picture (7d), a window that ends during a travel and where a second slide starts (7e), the bar resized during a slide (7f).

**The end is the stylesheet's own, and a second switch does not jump (steps 7d and 7e, 2026-11-30, `alfred-v2-next`).** A test now holds the owner's rule that an animation ends in today's layout, for the marker: the bar grabbed at the end of a slide equals, pixel for pixel, the bar of a panel that was opened on that tab and in which no marker was ever shown; half way it does not. The reference had to be that one: a switch with motion off still passes through the marker (shown and hidden, the property given and taken back, inside one call), so its picture would carry a marker left shown or a fill not handed back just as the picture under test does (lesson 334). And `switch_tab()` now asks the marker where it is: if it is in sight, on its way, the new slide starts from its own geometry, otherwise from the button of the tab shown before. A switch on to a third tab, or back to the first, in the middle of a slide moves the mark on without a break; before, it jumped to the tab it had not reached. `TabMarker.slide()` still starts wherever it is told. Open proofs of step 7: the round corners (7a-iv), the mouse attribute alone (7a-v), less motion asked half way (7e-i), a window that ends during a travel (7e-ii), the bar resized during a slide (7f).

**The marker gives up when its bar is resized (steps 7f-i and 7f-ii, 2026-11-30, `alfred-v2-base`).** The fault of lesson 336 is cured the cheap way. `TabMarker` puts an event filter on its parent, and at a `Resize` of the parent while the travel is on its way it stops the travel; the stop already hides the marker and hands the checked fill back to the tab, so the tab is simply drawn as it would be with no motion, where it now is. The filter lets the event through. The test is the case the probe found: the panel opening, 50 ms in, a switch to Deals, one frame on; it went in failing, marked, and the cure took the mark off. Turned down: following the button (rewriting the travel's end at every resize), which is more code for a 200 ms ornament. Two spellings of the filter fail no test yet, asking whether the marker is in sight instead of the travel's state, and swallowing the event; the widget's own test (step 7f-iii) is to tell them apart. The panel collapsed and opened again during a slide has its test still to come (step 7f-iv).

**Since (steps 7f-iv and 7f-iii, the same day, tests only).** The second case has its test: a panel collapsed during a slide keeps the travel running out of sight (the collapse does not resize the bar), and opening it again stops the travel at once, so the panel opens with no marker on its way and settles into the stylesheet's own picture. And the widget has its own test on a plain parent: made 40 wider half way through a travel, the parent stops it. That one turned out to carry more than its size: a filter that listens for `Move` instead of `Resize` passes both panel tests, since the bar of a window that opens is moved as well as resized, and fails only this one. Open: a parent moved and not resized, a parent resized while hidden, the event let through (steps 7f-v to 7f-vii).

**Since (steps 7f-v and 7f-vi, the same day, tests only).** Two more spellings of the filter now fail a test. A parent that is moved and not resized leaves the travel running: every place inside it is as it was, and in the app the bar moves whenever its window does. And a parent resized while it is out of sight stops the travel as it is shown again, which is what tells "the travel is not stopped" from "the marker is in sight": Qt tells a hidden widget of its new size only on the way to being shown, before its children are in sight, so a filter that asks about sight lets the marker come back on its way over a parent of another size. A small class in the tests, `Heard`, writes down the kinds of events that reach a widget, so each test can show the event it is about. Open: that the filter lets the event through (step 7f-vii).

**Since (steps 7f-vii and 7f-x, the same day, tests only).** The last loose spelling is held: the filter lets the event through. A parent whose own `resizeEvent` keeps what it was told is resized half way through a travel; the travel stops and the parent has been told its new size. A filter that swallows every event, or only the one that stops the travel, fails it. The listener class could not be the proof, because a filter put on later is asked first and hears what the marker's filter would then swallow. And the first of the four neighbours now shows its event as the others do. With that, each part of the cure, installed, stopping, a resize and not a move, the travel's state and not sight, the event let through, fails a named test when it is taken out.

**Not built:** that cure (6e-ii), less motion asked during a lift (6e-i), a click on a capped panel during a lift (6d-i), the focus at the lift itself (6d-ii), a parent that is hidden during a lift (6b-i: the filter asks `isVisible()`, which is false then), and every other animation (steps 7 to 12). Not seen on a real display yet.

**Built: the bounce's overshoot is written once (step 2a, 2026-11-29, `alfred-edit`).** `motion.OVERSHOOT = 0.1` sits under `BOUNCE` in `ui/motion.py`, and `update_geometry()` reads it when the window opens. The number is not a parameter of the curve: `BOUNCE` is Qt's bare `OutBack`, whose own parameter is 1.70158, and 0.1 is how far that curve goes past its end (0.1000041, sampled). So the two are separate facts that must agree, and a test samples the curve and compares. Turned down: building the curve from the number, which would change today's motion by a hair for no gain.

| Choice | Turned down | Why |
| :--- | :--- | :--- |
| A painted veil for every fade | `QGraphicsOpacityEffect` | Inside the panel's drop shadow the effect draws the tab displaced as soon as anything changes; the veil changes no layout and passes clicks and focus |
| A ring marks a new cue, the text drawn at once | Fading the cue in | A fade delays the sentence the owner is about to say |
| A pressed state, instant | Easing hover and pressed | A press must answer at once, and today nothing answers; the eased hover is a change nobody sees |
| The range bar eases | Figures counting | Moving digits are hard to read and one label pushes its neighbour |
| The header badge's pulse last | Building it with the rest | In the panel every frame re-blurs the shadow; an endless pulse needs that decided first |

## How the project was built

The order of work is itself something to learn from. The dated detail is in `PROJECT_JOURNAL.md`; this is the shape.

1. **Read before writing.** Phase 1 changed no code. Every spec was read against the scaffold, the result became a checklist, and the conflicts between the specs were put to the owner as questions.
2. **Decide, and write the decision down.** Five standing decisions (tests, database, platforms, look, living files) came before the first line of new code; six more answered the audit's open questions.
3. **Research, then verify here.** pytest-qt and SQLite practices were looked up in the official documentation and then run on this machine. The traps that were confirmed by running them (PRAGMAs inside a transaction, `executescript` without a commit) shaped `core/store.py` directly.
4. **Fix the interfaces, then build in parallel.** Phase 2 was five agents in one tree: frontend, backend, testing, security, journaling. A contract fixed every public name and every widget object name first, and each file had one owner.
5. **Combine deliberately.** One coordinator collected the reports, applied the fixes that crossed file ownership, each with a test, and ran the whole suite.
6. **Have a stranger review it.** A second model with no knowledge of how the code was written found seven bugs under 557 passing tests, then planted 25 bugs to measure the tests themselves; 13 were not caught until tests were added.
7. **Then go one item at a time.** From the pill text onwards each session takes one checklist item, writes the tests, takes the change out again to watch them fail, runs the whole suite, and updates the three files.
8. **Audit against something outside the project.** Reading the code against the official Python, Qt and SQLite documentation found four real defects that no test and no reviewer had.
9. **Look at what the user will see.** Offscreen renders caught what assertions did not: the missing dot in the pulse work.
10. **Audit the documents too.** Reading every source file against these three files found decisions that were never written here, counts that had never been broken down, and 25 gaps with no item.
11. **Split the item, cap the helpers.** From the screen-change work onwards an item is written into the checklist as steps before it is started, at most two agents work on it at once (one on the code, one on the tests, against one contract; four is the cap, after which the lead works alone), and the lead reads both diffs, runs the suite and smoke-starts the app before reporting.
12. **Fix a finding one reproduced case at a time.** The closed-window fix was split by harm (stop listening, then quit, then the operating system's own close); the session-state fix by the scan's three reproductions (a failed un-mute, an old meeting's call, a click during a report). Each step had its own failing tests first, its own suite run and its own entry in these files, and each report said what was still wrong.
13. **Review the fix, and test the tests.** After the two fixes, one agent reviewed them and another hunted through the rest of the code. The reviewer's sharpest tool was mutation: change one line of the fix in a scratch copy and see whether any test fails. Six changes to the new microphone flag failed nothing, so the tests were not yet evidence for the fix. Each such change now has a named test, and the lead ran the changes again to see them fail.
14. **Work to a time limit by ranking first.** Given one hour and "security first", the session took the three ranked privacy findings in order, each with its failing tests first and the full suite after, and wrote down the part of the third that did not fit instead of starting a change to `core/`.

What has never been done, and so cannot be claimed: a run on Windows, a run with a real microphone or a real Groq key, a look at the notch on a real display, a packaged build, CI.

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
42. **Let Qt translate the modifier.** `QKeySequence("Ctrl+K")` is `⌘K` on macOS because Qt maps Ctrl to the Command key there, and the physical Control key arrives as `MetaModifier`. One line serves both platforms and `toString(NativeText)` gives the right text to show. A `sys.platform` branch would have been more code that binds the wrong key.
43. **Two listeners on one toggle key cancel out.** `keyboard.add_hotkey()` does not swallow the key, so the focused window sees it as well. With a toggle, two deliveries look like nothing happened. `register()` already says whether the global hotkey is live; use that answer to switch the window shortcut off.
44. **A window shortcut needs the active window, so say so.** `⌘K` works after clicking the notch, not from another application. The limit is written down as its own checklist item instead of the feature being called "global".
45. **A key has two ways in; cover both.** A `QShortcut` fires from Qt's shortcut map. On the offscreen platform `QTest.keyClick()` reached `keyPressEvent` instead, even with the window active. So `keyPressEvent` applies the same conditions as the shortcut, and the tests emit `activated` for one route and send a key click for the other.
46. **Revert the change and watch the new tests fail.** With `ui/notch.py` restored, 5 of the 9 new tests failed. The 4 that passed assert that something does not happen, which is why they need the positive tests beside them.
47. **A session without a display cannot answer a focus question.** The native platform had no screen in this session, so the real `⌘K` press is recorded as not verified, with a manual-check item, rather than inferred from offscreen runs.
48. **In PyQt6 an exception in a slot is fatal unless you install a hook.** A probe with one failing slot exited with code 134. `sys.excepthook` set for the life of the event loop turns that into a log entry and a toast. pytest-qt hides the problem, because it installs its own hook and reports the exception as a test failure.
49. **Python cannot hear a signal while C++ is running.** The handler runs between bytecodes, and an idle Qt event loop executes none. With a session attached the one-second clock happened to wake Python; the preview had nothing, so Ctrl+C waited. A feature that works by accident stops working when the accident is removed.
50. **Send the signal the way the user does.** The older Ctrl+C test raised SIGINT from inside a Qt slot, where Python is already running, so it passed with or without the wake-up timer. The new test raises it from a plain thread and measures the time.
51. **A pointer in the Qt docs is an `Optional` in Python.** `primaryScreen()` returned `None` in a session with no display and the constructor raised. Check the return of any Qt call documented as returning a pointer.
52. **Read the upstream bug list for what you depend on.** The WAL page describes a corruption bug fixed in 3.51.3 whose trigger, two connections writing at the same instant, is how the store works. One lock removes the trigger inside the process; the SQLite version in a packaged build is a separate item, because a lock cannot reach another process.
53. **`git stash` takes everything uncommitted in the file.** Reverting `ui/notch.py` to prove the new tests also removed the uncommitted toggle shortcut until the stash was popped. For a revert check on top of uncommitted work, save a patch of just the new change and reverse that.
54. **Prove the baseline before choosing work.** In a fresh checkout the first steps were a new environment and a full run of the suite (652 passed, the number the journal last recorded). Only then was a task chosen. A failure found later can then be blamed on the change, not on the checkout or the environment.
55. **A status line goes stale the moment someone commits.** The checklist still said the toggle shortcut and audit were "not committed" after `78dfc1f` had committed them. Check a document's claims about git against `git log` and `git status` before trusting them.
56. **"Next" means the next item that can be finished here, and say what was skipped.** The first two open items needed a real multi-monitor setup and an unbuilt voice detector. Skipping them silently would look like cherry-picking; the journal lists each one with the reason.
57. **Look at the picture, even when the tests are green.** Fourteen tests passed and thirteen seeded bugs were caught, and the full-opacity render still had no dot. The tests read the opacity value and a pixel from a window that had never been painted; the render came after the event loop had run. A test checks what its author thought of; a picture shows what is there.
58. **Find the one difference between the run that fails and the run that passes.** The probe that could not reproduce the missing dot and the run that showed it differed in one thing: real paint events had happened. Adding one `processEvents()` to a four-line script turned 211 into 10. Shrink a failure to the smallest script that flips before reasoning about the cause.
59. **A graphics effect carries a cache; a `paintEvent` does not.** `QGraphicsOpacityEffect` keeps a pixmap of the widget and, at exactly full opacity, replays it at the offset it was made for. For one small shape, painting it yourself with `QPainter.setOpacity()` is less code to reason about than the convenient effect, and it cannot go stale.
60. **Motion is a claim too.** Lesson 23 says interface text is a claim; so is an animation. The Template pulses the dot in a still picture of a live call. Copying that into every state would have shown "activity" while nothing was captured, so the dot moves only in "listening".
61. **An animation that nobody can see should not run.** A looping animation keeps Qt's timer firing whether or not its widget is on screen. Tie it to the widget's `showEvent` and `hideEvent`, and stop it in `shutdown()` with the other timers.
62. **A `grab()` cannot prove a repaint was requested.** It paints afresh every time, so removing `update()` from the opacity setter changed no pixel test. Two seeded bugs survived until a test counted real paint events on the shown window. Seed bugs again after changing the design, not only after the first version.
63. **Write down a request you are not building yet, with its open questions.** Drag-to-move went into the checklist with the things it must settle (click versus drag, the handle, remembering the position). The next person starts from the questions, not from a one-line wish.
64. **Write a decision in the place where the work is done.** Six owner decisions (fonts, pricing, hotkey, audio scope, meeting titles, `&&`) were known but not in this checkout's checklist. Two were still listed as open questions, and one open item asked for the opposite of what had been decided. A decision that is not in the file people work from will be asked again or worked against.
65. **A decision is not done until the code follows it.** The font decision says system fonts with Inter preferred; `ui/theme.py` still asks for Manrope first. The title decision says a timestamped, editable title; `Session.title` is a constant. Record the decision and the build item as two lines, so one can be ticked without the other.
66. **Check a number against the thing it counts.** While writing this audit, "72 combinations" and "22 limit tests" went onto the page from a quick reading; the test builds 63 (it skips the empty selection) and the collector says 21. Every count in the checklist now comes from `pytest --collect-only` or from the code that produces it.
67. **A done item should name its proof.** "Done" with no test beside it cannot be told from "believed done". The *Tests:* lines exist so a reader can run the proof, and writing them showed three behaviours with none: escaped `&` in labels, the safety lines in the system prompt, and a subscriber that raises.
68. **Text that is never shown is still a claim waiting to be shown.** The footer is built with `● Mic + system: On` and overwritten a moment later. It is harmless today and wrong the day someone reorders the constructor. Build widgets empty, or with the true initial state.
69. **A queue with a limit must choose what to lose, and should say when it does.** The audio queue keeps the newest 40 seconds and drops the oldest, which is the right choice for live advice. It drops silently, so a slow network looks like a quiet client.
70. **Identity can be the token.** To know whether a slow result is still wanted, `step()` keeps a reference to its run's stop event and compares it with the current one afterwards. There is no counter and no lock across the network call; every `start()` makes a new event.
71. **Write the lock order next to the locks.** `Session` has two locks and one comment: the state lock is never taken while holding the other, and never held across a join. Three threads and no deadlock so far rests on that sentence and on the tests that run stop twenty times.
72. **Check input at both ends.** The deal form parses the amount and the store checks it again (a whole number, 0 to 10**12, not a `bool`), with `CHECK` constraints in the table behind that. The form gives a friendly message; the store makes sure no other caller can skip it.
73. **Plan for the exit nobody plans.** Every clean way out ends the meeting row. A crash or a kill does not, and nothing at start-up closes the meeting it left open. Clean-up code covers the exits you thought of; a start-up check covers the rest.
74. **Built is not the same as used.** Six read methods on `Store` are complete and tested and have no caller in the app, because the dashboard that needs them does not exist. They are counted as done for the store and listed as open for the product.
75. **A supported range is a claim.** `pyproject.toml` says Python 3.12 or newer; every run so far was on 3.15.2, on one Mac. The same goes for "macOS and Windows". State what was run, and list the rest as open.
76. **One big commit loses the story, so the journal has to keep it.** Phases 1 to 4 reached git as a single root commit joined to the scaffold by a merge that changed nothing. `git log` cannot show how the prototype became the application; the dated entries and the problem log can. Commit at the end of each step when you can, and write the journal as if you could not.
77. **Recompute from the source instead of tracking it.** The notch does not remember which screen it is on. Every screen signal asks the same question again, "where does the primary screen put me now?", and moves only if the answer changed. That removed a whole class of bugs before it was written: no stale reference, no re-connecting, no disconnect from an object Qt has deleted.
78. **Disconnect from anything that outlives you.** Qt drops a connection when the receiving object is destroyed, not when it is closed. The `QApplication` lives for the whole run, so a closed window would still have been called on every screen change. `shutdown()` disconnects, and `reposition()` checks `_shut_down` as well, so one failing does not matter.
79. **You can emit a built-in Qt signal from a test, and that proves only your half.** `qapp.primaryScreenChanged.emit(screen)` stands in for unplugging a monitor, so 35 tests run with no hardware. They prove that the signal reaches the window and the window moves correctly. They do not prove that the operating system makes Qt emit it, or that the new area is ready when it fires; that is a manual check, and the checklist says so.
80. **Take the change out and count what fails.** Without the 45 new lines, 23 of the 35 new tests fail and 12 pass. The 12 are the "nothing should move" cases, which a window that follows nothing also satisfies. A test like that is worth keeping, but only the failing ones show the feature exists, so look at the number, not just the green run.
81. **Small tasks fit the same two-agent pattern as big ones.** One contract in both prompts, one file per agent, both working at once: the code agent finished before the test file existed, the test agent ran against finished code, and nothing had to be reconciled. What made it work was that the contract named every method and said what `shutdown()` must guarantee, so the tests could be written without seeing the code.
82. **Measure a layout after Qt has updated it, not in the same turn as `setText`.** `natural_height()` invalidated the layouts and asked for the height at once, but a card drops its cached height only when its own `LayoutRequest` event is delivered, one turn of the event loop later. The window was therefore always sized for the previous text. The one test of resizing used "Show details", the single case that measures correctly, so 186 window tests passed over a bug any long cue shows. Test the path the user takes most, with content of a different size.
83. **A window that closes is not an app that quits.** A `Tool` window does not count for Qt's quit-on-last-window-closed, so closing the notch hid it and left the session capturing with nothing on screen. For an app that listens, every way of making the window go away has to be traced to what happens to the microphone.
84. **Ask a reader who was told what is already known.** Both scanning agents were given the open checklist items and told to prove each new candidate with a probe. The result was 22 findings with none repeated and almost all reproduced, instead of a long list of suspicions. A finding without a probe is labelled "by reading", and the label stays on it in the checklist.
85. **Hiding one window hides one window.** Excluding the notch from screen capture is done per top-level window, and a dropdown list or a tooltip is its own top-level window. A privacy claim on screen ("Hidden from screen shares") has to be checked against everything the app can put on screen, not just the main window.
86. **Reproduce with a table before touching the code, and try each candidate fix against it.** The probe printed "panel N needs M" after each change. It showed the bug was not one clipped label but every measurement being one step late, and it let two fixes be compared in a minute: delivering the queued layout events fixed every row but one (the panel expanded before its first show), dropping the cached sizes fixed them all. The table then became the tests.
87. **Invalidating a layout does not invalidate what its parent remembers about it.** In Qt each layout item caches its widget's size. `QLayout.invalidate()` clears the layout's own arithmetic; `QWidget.updateGeometry()` is what tells the parent to forget the child's size. To measure a tree in the same turn you changed it, call the second on every widget below.
88. **Check a number before writing it down.** The first draft of these notes said the fix walks "about 150 widgets"; counting them gave 36. A guessed figure in a document is a small bug of its own, and it takes one line to count.
89. **A fix lives where it was committed and pushed, nowhere else.** A fresh clone of `origin/main` showed `closeEvent` still two lines long, although the notes say the closed-window bug was fixed the same day in another checkout: that fix was a local commit and never pushed. Before choosing what to do next, read the code in the tree you are in; and when a fix matters, pushing it is part of finishing it. The same session changed how the next item is chosen: once a scan has listed defects, rank by harm to the user first and by list order second.
90. **Split a fix where the harm ends, not where the code ends.** "Closing the window leaves ALFRED running and listening" is two problems: listening is the harm, running is the mess. Stopping the session on close was ten lines with no side effects; quitting the app from a close event has more to check. Doing the first alone made the app safe one session earlier, and the checklist says in words what is still wrong, so the half-done state misleads no one.
91. **Clean-up of a window is not clean-up of what the window controls.** `shutdown()` stopped seven things, all of them the window's own (timers, animation, signals, bridge, hotkeys), and looked complete. The session was injected from outside, so nothing in the window felt responsible for it. When an object is handed a thing that can keep running, decide in writing who stops it on each way out.
92. **Write the test, watch it fail, and read how it fails.** Before the fix, the real-session test failed twice over: its own assertion, and the suite's guard against leaked threads, which caught the worker still running. That second failure was the bug stated in other words, a thread still capturing after the window had gone, and it came for free from a guard written a day earlier for another reason.
93. **Ask the framework before you trust your picture of it.** Four things about `QApplication.quit()` were unclear: called with no loop running, called inside a quit, called from a close that is then repeated, and met by a window that refuses. A 30-line script answered all four in a second, and one answer was a surprise: closing a window that is already closed delivers no close event, which made a sentence written an hour earlier in the journal wrong. The sentence was corrected in place with a dated note; a journal that hides its mistakes teaches less.
94. **A test that times out can be the clearest failure there is.** Before the fix the subprocess test did not fail an assertion; it waited 20 seconds and was killed, because the app never exited. Give such a test a short timeout of its own, and read a timeout as a result, not as a nuisance.
95. **Two ways out should be one path.** Ctrl+C quits and thereby closes the window; a close now quits. Because both run the same `closeEvent` and the same `finally` blocks, there is nothing to keep in step, and the old Ctrl+C tests guard the new close path too.
96. **When a check needs hardware you do not have, test the nearest thing and write down the rest.** "Does Alt+F4 reach the window" cannot be run without Windows. What can be run is the event Qt receives when it does: a close event sent to the native window, a quit request sent to the application. That moves the unknown from "does our code handle it" (now proven) to "does the system send it" (one manual item, with the steps and the four things to look for). A manual check written as steps gets done; one written as "check on Windows" does not.
97. **Know how each failure fails.** If Windows never offers Alt+F4 to this window, the notch stays visible with its Stop button. If the fix were missing, the notch vanished and kept listening. Both are "the close did not work", but only one hurts anyone. When something cannot be verified, work out which way it breaks, and make sure it is the visible way.
98. **Two variables that "always agree" will one day disagree.** "Not muted" and "microphone open" were the same thing on every path anyone had tested, so the code used one for the other. A device that refused to start separated them, and the screen said "listening" over a closed microphone. When a second fact is needed, store it where it changes; do not derive it from a neighbour.
99. **Change the flag after the thing it describes has happened.** `set_muted(False)` set "un-muted" and then tried to start the device. Reversing the two lines is most of the fix: a failure now leaves the flags describing the world as it is, and the retry works without a special case.
100. **Give a test double the one property the bug is about.** The existing audio double counted `start()` and `stop()` calls, and every test that used it passed. The new one has a single `open` attribute and refuses reads while closed, and with it the bug shows as `reads of closed mic 1` in the first run. A double that cannot be in the wrong state cannot show you the wrong state.
101. **A rule applied to results must be applied to failures.** Late transcripts and late advice were dropped by checking the run they came from. A late exception took another road, through `except`, and nobody had put the check on that road. When you add a guard, list every way out of the guarded code, the error path included.
102. **A failing old test is a question, not an obstacle.** The first version of this step also silenced failures that arrive after Stop, and an existing test went red. It could have been edited to match. Reading it showed it described a behaviour that has its own open item, so the change was narrowed and the test left as it was. Change a test only when you have decided the behaviour it describes should change, and then say so.
103. **Read-then-write is two steps, and another thread fits between them.** `self._set_state(self._resting_state())` looks like one line, but the argument is worked out before the lock inside `_set_state` is taken. Any "look at the world, then record what you saw" needs one lock around both, or what gets recorded can be older than what is already there.
104. **Force a race; do not wait for it.** The gap was microseconds wide and no ordinary test would ever land in it. Wrapping the method at the gap and making the competing call from a second thread, with a short join, turned "might happen once in a million" into "fails every run". Running it the other way round then found a second wrong outcome nobody had reported.
105. **A small lock needs a written rule.** Locking only the report works because every other writer changes the microphone first and announces the state last. That is a convention, not something any tool checks, so it is written beside the lock and in this guide. An unwritten invariant lasts until the next person adds a method.
106. **Tests that fail before the fix are not yet tests of the fix.** All three failed-un-mute tests failed on the old code and passed on the new, and still none of them touched the flag the fix introduced: they passed because of a different line in the same change. "Red before, green after" proves the change as a whole does something. Only removing one line at a time shows which lines the tests are holding up.
107. **Put the thing that must happen in a `finally`.** The close fix did the right four things in the right order, and the two that mattered (release the microphone, quit) came last, after two that could in principle raise. Order is not a guarantee. When one step of a sequence is the reason the sequence exists, it goes where an exception cannot skip it.
108. **Lock the whole decision, not its last step.** Step 3 locked "read the microphone and set the state". The check before it, "is this failure from an earlier meeting", stayed outside, and a start could slip between that check and the change. A decision is everything from the first thing you look at to the last thing you write.
109. **A race test must make its move where the race is.** The first version of the click test fired the click inside the function that sets the state, after the state had been chosen, so it could not catch code that chose too early. The move has to be made at the read, not at the write.
110. **Fix what is yours, list what is not.** The check found 20 things. Five were flaws in the day's own fixes and were closed at once, because a fix with a known hole is not finished. Fifteen were older bugs or choices about behaviour; fixing them unasked would have turned a check into a rewrite and taken the choice of what matters most away from the owner. They went into the checklist with their evidence.
111. **Tell a helper every rule, with examples.** The hunting agent was told to stay inside the repo and still passed `/dev/null` as a database path and once ran the system Python. Neither did harm, and it reported both itself. "Stay inside the repo" was the rule as I understood it; the prompt should also have said "that includes paths you pass to the program under test, and the interpreter you run".
112. **Read the code behind a candidate before ranking it.** A setup session lists what could be done next from the checklist, and a checklist line is a claim made in an earlier session. Before a finding was put near the top of the list in the `alfred` checkout, the function it names was opened (`start_listening` does reset nothing; `closeEvent` does have the fix the last commit claims). It takes a minute, and it stops a list from sending the owner to something already fixed, as nearly happened in the `a.l.f.r.e.d-try` checkout.
113. **Know what your test tool sends before you trust a test.** `QTest.mouseDClick()` sends one event, the double-click itself, with no press or release around it; a button ignores it. A test built on it would have passed with or without the fix. A ten-line probe that printed the events showed this before any test was written.
114. **On a toggle, a double-click is a bug.** Any button whose second click undoes its first needs to treat a burst as one click. Where the first click is a privacy action, act on it at once and drop the rest; do not delay it to see whether a second is coming.
115. **Two states can both be true; show both.** "The microphone is on" and "the last call failed" were fighting over one label, and the newer one won. Giving the failure its own place (the pill and the status line) and leaving the microphone's (the badge and the footer) alone made the screen truthful without changing the session.
116. **Clear the old before starting the new, not after.** Resetting the view after `start()` looks the same in a test with a quiet double, and wipes the first words of a real meeting that speaks at once. Order it so the reset can only ever remove old content, and write the test that makes the new meeting speak early.
117. **Keep the process id of anything you start.** A smoke run was to be stopped with `pkill -f 'python main.py'`; the interpreter had re-executed under another name and the pattern matched nothing. Start it with `&`, keep `$!`, and signal that.
118. **If the screen waits for good news, something has to send it.** The failure mark was cleared by a transcript or by advice, and a call that works in a quiet room produces neither. The fix was not a cleverer window but a fact the session alone knew, sent as its own event, once.
119. **Split the finding before the first line, and let the first step be the one already paid for.** The Save finding has three causes. Writing the three steps into the checklist first showed that step 1 was two lines with a guard that already existed, and kept steps 2 and 3, which change the store, from being started in the same turn.
120. **Read the code before believing the plan's "needs".** The checklist said the repeat-save fix needed an update statement in the store. Reading `save_deal()` showed an unchanged form would update a row to itself. The fix became seven lines in the window and the store was not opened.
121. **A test can be a description of the bug.** `test_each_save_emits_its_own_deal_id` saved one form twice and expected two rows. It failed after the fix, correctly. Before changing a failing old test, say in one sentence what behaviour it protects; here that sentence was the finding itself, so the test was changed and the reason written beside it.
122. **When a reset could delete the user's typing, reset only what you can prove is stale.** Clearing the deal form on every Start Listening was the short fix. The form is cleared only when it still equals the deal already saved; that leaves one case uncovered and loses nobody's notes.
123. **A number from the model is input, like its text.** The labels were already plain text with length caps. The target went through with only a range of zero to ten million. Check every field of untrusted output against what the application itself knows, here the floor.
124. **When a fix needs a product decision, do the part that does not and write the question down.** Refusing a target under the floor is safe under either answer to "may the model move the matrix?". Step 1 was done; step 2 is the question, with both answers and their costs, in the checklist.
125. **An inference that was true this morning can be false after lunch.** "A transcript arrived, so the call worked" held until transcripts were shown despite a failed write. The test caught it in one run because it checked the pill and not only the label. Prefer a fact reported by the part that knows over an inference by the part that watches.
126. **A short answer is not a choice.** "Okay go on" came after a message that held a question with two options and a list of next steps. It was read as choosing the recommended option, and the reply said so before building it. The owner had not chosen; they wanted the other direction and a discussion. Saying which reading was taken made the mistake visible in one turn, and keeping the change small and uncommitted made it cheap, but the right move for a decision that belongs to the owner was to do the steps that did not depend on it and wait for an answer that names an option.
127. **Keep the fact with the failure.** A write that fails now and is retried later must carry what was true at the time: here the real end time, stored beside the meeting id. Retrying with "now" would have quietly made the record wrong in a new way.
128. **A test for "the next one" finds the call you forgot.** The retry was wired into start and quit. The test that failed a retry and then stopped again showed the stop path had none, and adding it there is what raised the question of which lock to hold.
129. **When the owner asks "but isn't it smart?", answer from the code.** The honest answer had three parts: yes, it can judge; no, nothing is retrieved or learned yet, here are the lines that show it; and the risk was never its intelligence but who is talking into it. That turned a disagreement into a third design neither side had started with.
130. **Two numbers side by side need two looks.** The model's figure went into a grey badge that names its source, beside the green target. If it had reused the target's badge, the screen would again have shown a figure without saying whose it was.
131. **A reset can undo an earlier fix by changing what that fix compares.** Returning the target to the default rewrote the deal value, and the morning's "is the form still the saved deal" check would then have said no. The order of the three resets is now fixed in one function, with a comment saying why.
132. **Look at the render before calling a control done.** `Use` passed every test as a link-styled button and looked like a stray word. One picture showed it; no assertion would have.
133. **Write down how a total is counted, beside the total.** In the `alfred-alt` checkout the done count was recounted with one `grep` and came out one short of the status line (210 against 211). Nothing was wrong: one indented follow-up line had been counted as an item when it was opened. It took a second search, for every `[x]` that does not start a line, to find it. A number that one command cannot reproduce needs its rule next to it, or the next reader "corrects" it.
134. **Ask the layout before designing around it.** Step 1 of the tall-panel fix could have been a cap plus code to keep the footer and buttons from being squeezed. A short throwaway script that applied the cap and printed five geometries showed the layout already takes the whole shortfall from the tab area. The step became one line.
135. **A step is small enough when it makes nothing worse on its own.** The cap without scrolling still cuts text, which sounds like half a fix. But that text was cut by the screen edge before, and the buttons, toast and footer were off the screen with it. Each step of a split should be something that could ship alone.
136. **Let a fixture assert its own premise.** The `tall` fixture checks that the content really needs more than the screen has before any test uses it. Without that, shorter sample text or a smaller font would turn every "the window ends at the bottom" test into one that passes for no reason.
137. **A test that fails first can still fail for the wrong reason.** One new test failed on `AttributeError` (a button name typed from memory), which looks the same in a summary line as the failure it was written for. Read the message of each first failure, not the count.
138. **A reviewer who has not read the history finds what the history stopped seeing.** The independent agent was kept from the checklist, the journal and this file. Eleven of its 17 findings were already listed, which says the earlier scans were sound. The new ones were gaps in fixes made the same day: "nothing of the last client is carried over" did not cover the levers, and "retried at quit" did not cover the path a quit takes. Whoever wrote a fix reads its promise; a stranger reads the code.
139. **Brief a reviewer on the rules, not on the findings.** The brief gave the working rules (read-only, inside the repo, offline), the kinds of harm to look for and the form of the evidence. It gave no finding and no product description. Overlap with the known list then means something, because it was not copied.
140. **A test list is a claim about coverage; ask what is not on it.** `test_new_meeting_clean.py` compares seven labels before and after. All seven pass. The levers, the live quote and the deal value were never on the list. When a fix says "nothing", the test should start from everything the screen holds, not from what the fix resets.
141. **Count an independent finding once.** The scan's 17 became 7 new lines. The other 11 went into a table that points at the lines they match and says what the scan adds (a reproduction, a higher rating), so the open total did not grow by findings that were already counted.
142. **Ask a helper to report its own rule exceptions, and write them down.** Asked to confirm that the rules were kept, the agent listed two places where they were not quite: one early run used the real home folder, and the harness saved one output outside the repo. A report that only says "rules kept" would have been less true.
143. **When a function reads the screen and then changes it, a new line belongs after the reads.** `_start_clean()` reads the deal form to decide what is the user's, then resets. The lever reset recalculates, and a recalculation rewrites the field that was about to be read. Placed three lines higher, the fix would have deleted a typed value while passing the test it was written for. A second test, for the typed value, is what pins the position.
144. **A helper that sets up a state should assert that state.** `concede()` ticks two levers and checks the $15,000. If the lever keys or prices change, the tests fail at the set-up with a clear message, not at the end with a confusing one, and never pass on a matrix that did not move.
145. **"Go ahead" after two next steps does the task, not the decision.** One step was a fix, the other a question with options. The fix was done; the question was repeated at the end of the reply. This is problem 76 applied, not relearned.
146. **Reset to the state the widget is built in, and test against a fresh one.** `clear_quote()` has no list of defaults: index 0 and unticked is how the tab starts. The test compares the reset tab with the values read from a window before anything was touched, so if the starting state ever changes, the test and the reset disagree out loud.
147. **One assertion per line of the fix.** The first test checks the services, the timeline, the retainer and both labels in one tuple. Removing any one line of `clear_quote()` fails it. A test that only looked at the range label would have passed with the dropdowns left where the last client put them.
148. **Finish a started fix before ranking a new one.** A fix split into steps can leave the product worse in one respect between steps: step 1 of the tall panel keeps the buttons on screen by cutting text that nothing can scroll to yet. In the `alfred-dev` setup the candidates were therefore the open steps of the two half-done findings, not a fresh ranking of the whole list. Write the in-between cost into the step's line, so the next session sees why it comes first.
149. **Send a background command's output to a file inside the repo.** The same setup ran the install and the suite as one background command; the tool harness kept the output in its own folder under the home directory, and reading the result meant reading a file outside the repo. `TMPDIR` covers what the command writes, not where the tool that runs it puts its log. Redirect to a file under `.pytest_cache/` and read that.
150. **A new parent can change a child's rules.** Inside a plain layout a wrapped label is squeezed below its minimum and cuts its own text. Inside a scroll area the same label's minimum is honoured, and the whole page grows to its longest word. Every test was green when this was found, by asking what input could make the page wider. After moving a widget into a new kind of container, ask what that container does with minimum sizes, not only whether the old tests pass.
151. **Decide a scroll bar from the size the window is going to, not the size it has.** An animated window is too short for its content most of the time it is moving. The decision sits beside the target rectangle, so the bar belongs to the end state.
152. **Delete the lines no test needs.** Taking lines out one at a time showed three in the first version of `scrolling()` that changed nothing (a horizontal-bar policy, an auto-fill reset, a policy set at creation). They were deleted, not given tests. One guard that changes nothing visible was kept, with its reason written beside the count.
153. **Let the test find the controls, and make every exception carry its value.** The every-control test walks the widget tree, so a new checkbox is covered the day it is added. What a new meeting keeps is a dictionary of entries with their expected values, not a list of names to skip: a kept label that showed the last client's text would still fail.
154. **A test double can be less strict than the real thing.** `FakeSession.start()` ignores a mute and the real session does not. The generic test showed "Listening" beside "Resume listening", a state the real app cannot reach. The difference was in the fake, and went on the checklist instead of being worked around silently.
155. **To test a race, hold one side at a gate that the other side opens.** The quit test blocks the helper inside the microphone's `stop()` and opens the gate from the patched `join` the final stop calls. The order is fixed by the code under test, with no sleep and no timing.
156. **Run scratch scripts with the same fences as the tests.** One offscreen render was started without `HOME` pointed into the repo, which the test suite's fixture always does. Scratch scripts need the same three settings as the suite: `HOME`, `TMPDIR` and the offscreen platform.
157. **"Ends inside the screen" is not "stays inside the screen".** Step 1's test of the opening read the animation's end value, and the end was right. The bounce went 64px past it on the way. For anything animated, sample the whole path and assert on its worst point.
158. **State the defect in general before fixing the listed case.** The checklist named the bounce "on a capped panel". The cause, a curve that goes a tenth past its end, also hits a panel that fits with little room to spare. A fix for the listed case alone ("no bounce when capped") leaves five of the new tests failing. Write the rule from the cause, then test both sides of it: where the bounce must go and where it must stay.
159. **Cut a step when its list of parts has a comma in it.** "The edges" held six things, one of them a question only the owner can answer. Cut into seven lines, each can be done, checked and reported alone, and the question no longer blocks the rest.
160. **Before adding a recommendation to the list, look for it on the list.** Seven of eight recommendations were already open lines, some for a day. They went into a table that points at the line and adds the reason and a first step; one new line was counted. A recommendation that repeats the list is still worth making when it changes the order: "run a real call first" is a priority, not a new item.
161. **A recommendation can run into a decision; say which one.** "Hear the client" proposes what the owner deferred on 2026-11-26. It is on the list as a recommendation, and the decision stands until the owner lifts it.
162. **"Find out" is the first half of the step.** The checklist line said to find out where a scrolled tab stands and to settle it. A 40-line scratch script answered the first half in a minute (each tab keeps its place, the Stop button ends up 210px out of view) and gave the numbers the tests then asserted. Reading Qt's documentation would have given the rule without the consequence.
163. **Guard a reset with a test that it does not fire too often.** Three tests say when a tab goes to the top. Two more say when it must not: a refused start and new text while the tab is being read. Putting the reset in `refresh_size()`, the one place every change passes through, satisfies the first three and fails the two guards.
164. **Ask where the cost is before designing around it.** "Too heavy to run all the time" was right, for a reason other than the one assumed. A screen grab is cheap and a model call is not. Naming the expensive part turned "key or always" into a third design: look often, send on change.
165. **"Are the documents up to date" has a mechanical half.** The counts can be checked by a script: tests collected against the table row of each file, open and done lines against the status line. That half was run before answering. The other half, whether the prose still describes the code, is read.
166. **Put a proposal beside every question, and the answer can be one sentence.** The three screen-awareness questions each carried a proposal, so "lets go with your recommendation" settled all three and could be written down word for word. The question about the action row on a short screen had two options and no proposal; the same sentence does not answer it, and it stays open.
167. **A run time in a document is one measurement; say when and where it was taken.** The journal said the suite "stayed between 3.5 and 9 seconds throughout". In the `alfred-main` setup (2026-11-28) the first run in a new `.venv` took 14.5 seconds and the second 10.4, with the same 867 tests passing. The count is the baseline to compare; the time depends on the machine and on whether the run is the first. The sentence now gives the date, the checkout and both figures. The cause of the slower first run was not measured.
168. **A stand-in that is never installed runs the real thing.** The fixture defined its own `run_app` and forgot the one line that puts it in place, so `main()` started the real event loop and the test waited for a window nobody would close. Nothing failed; it hung. When a test replaces a function, the replacement and the `monkeypatch.setattr` belong on neighbouring lines, and a first run should end in an assertion that could only pass through the stand-in.
169. **Give the first run of a new test a time limit.** A hang has no traceback, and here the tool moved the hung command to the background with its output outside the repo. `-o faulthandler_timeout=12` made pytest print every thread's stack after 12 seconds, and the top frame was the answer: `run_app` in `ui/notch.py`. A scratch wrapper with a hard limit (`.pytest_cache/run_limited.py`) keeps the run in the foreground and its output in the repo.
170. **Test the path, not only its halves.** The closing window's stop had tests and `main()`'s stop had tests, each with a store that works; the retry had a test that made both calls itself. The finding was about the three together. A test that goes in where the user does (close the window) and reads what the user is left with (the database file after exit) fails for a change in any of the three files.
171. **A tool that is signed out is not a missing tool; find the second door before asking for a login.** Both MCP servers showed no tools. One request each from the shell showed the servers were up, and each service had another way in: an HTTP API without a key, a package on PyPI. The work can go on, and the owner is told the servers are signed out and what that leaves unused.
172. **Start a second round by reading the first.** "Align with best practices" had been asked and answered once, with sources and a test file. Listing what that round covered turned an open-ended request into the areas it left out, each small enough for a turn.
173. **Before believing a scanner that finds nothing, give it something to find.** The first Semgrep run reported 0 findings from 236 rules. A scratch file with seven seeded faults showed the same rule sets miss SQL built from a string, the one fault a database layer is most likely to have. Five more rule sets found all seven, and only then did "clean" mean something. It is problem 45 of the journal again (passing tests gave false confidence), for a tool in place of a test suite.
174. **Compare what a tool scanned with what you asked it to scan.** "33 files scanned" of 64 tracked looked fine until the two lists were subtracted: all of `tests/` was left out by Semgrep's default ignore list. A secret in a test file is still a secret in the repository. The tests were scanned as a copy.
175. **Read a finding's callers before its message.** The rule's text speaks of attackers loading arbitrary code. One `grep` for the function's name showed two callers with literal arguments, and the finding was closed in a minute. The fix that would silence the rule (`find_spec`) would also have lost what the import is for; a false positive is recorded, not coded around.
176. **A scheduled check should be silent when it passes and say one thing when it does not.** The hourly routine of 2026-11-28 runs the suite and the scan, edits nothing and reports only a failure or a finding beyond the recorded baseline. A routine that wrote "all green" into the documents every hour would bury the entries that matter; one that tried to fix what it found would change code with nobody watching. Its commands sit in its own prompt, so deleting a scratch folder cannot break it, and it has an end date (7 days) so it cannot be forgotten for ever (lesson 38).
177. **Measure the code's own habits before pointing a linter at it.** The first thing counted was line length: 303 lines over 88 columns, 14 over 110. At a linter's default the report would have been three hundred complaints about a choice the code makes on purpose, with the real findings somewhere among them. Set the tool to the code's convention, then read what is left.
178. **A tool's printed total answers the tool's question, not yours.** mypy printed "33 errors" for the tests. Thirty were the application's, repeated because the tests import it; three were the tests'. Filter the output by path before a number goes into a report, and add the parts up to see whether they make the whole (the draft's "119 read" was 87).
179. **Run the widest rule set to choose rules, not to collect work.** 26 rule families gave 149 findings in the application where the standard set gave 26. The extra 123 were almost all one taste or another (boolean parameters, exception message style). The useful output of that run is the list of families to leave off, and a rule is adopted when its findings today were worth reading.
180. **A fake that accepts anything cannot tell you the real thing has changed.** 869 tests pass with a model name Groq stopped serving to ordinary keys in August. That is what fakes are for, and it is also their limit: names, parameters and limits that live on someone else's server go stale without a single test turning red. The remedy is not fewer fakes; it is a dated look at the provider's deprecation page, and one real call (R1) before trusting a default.
181. **An open "confirm X" line is a risk with no size until someone looks.** "Confirm the default model IDs" sat on the checklist as a small chore from the first day. Looking took one page and turned it into the most important finding of the round. Lines that say "check" or "confirm" about something outside the repo are cheap to close and should not wait behind work that depends on them.
182. **Do the arithmetic the documentation makes possible.** "Advice for every chunk" and "rate limits exist" were both known. Multiplying them (12 requests a minute, about 13,000 tokens, against 8,000) turned two vague open lines into a statement about the first minute of a real call, and showed which line to do first.
183. **At a setup, compare what the commit holds with what the journal says it holds.** A passing suite and matching totals said the new checkout was in order. `git show --stat` beside the timeline said otherwise: one file of 265 lines, a testing manual written by a background agent, had no row, no entry and no line, because the session that started it was committed before the check it had promised. Work handed to an agent is not done when the file exists; it is done when someone else has read it and said so in writing. Until then the map says "not yet checked".
184. **What is ignored does not travel, and neither does a routine.** The reports say "run it from `.pytest_cache/tools/`" and the checklist says "an hourly routine is running". Both are true of the checkout they were written in. A fresh clone has no tool folder and no schedule, and a reader who takes the sentences at their word believes in a safety net that is somewhere else. A record of a tool should hold the command that installs it (these do), and a record of a routine should say which chat and which checkout it runs in.
185. **Before building the fix a finding names, read what that mechanism is documented to report.** F12 listed three things the audio code does not look at, and the list read like the fix. The documentation says the three report a callback that raised and an overflow; for an unplugged microphone or a denied permission neither library promises anything. Built as written, the fix would have passed its tests (the fake would have set the flag) and missed the case the finding was about. When the library promises nothing, check the thing itself: has any audio arrived.
186. **A double can be stricter than the real thing, and then it tests a path that cannot happen.** The fake stream raises when a close fails, and a test shows the session sends an `error` event. The real `stop()` and `close()` default to `ignore_errors=True` and return quietly, so that event is never sent in a real call. Lesson 180 was a fake that accepts what the real service refuses; this is the other direction. Read the real signature, defaults included, when writing the double.
187. **Two agents in one tree need one writer per file, and the record needs a writer who checked.** The backend agent could write one report, the frontend agent `ui/` and one test file, and neither the three living files. The lead wrote those after reading each result against the code. That keeps two edits out of one file, and it keeps a result from being recorded as done by the one who produced it (lesson 183). A task that ends in a product choice is not given to an agent at all; it goes to the owner with a recommendation.
188. **A container added for one reason joins the keyboard for free; press the keys.** The scroll areas were added so that text could be reached with the wheel. Qt also made each one a Tab stop that shows nothing, and that stayed for a day and five steps, because every test of them used the wheel or the bar. The first test that pressed Tab and wrote down what took the focus had `QScrollArea` in its list. After adding a container widget, walk the focus through it once.
189. **Write the walk down as a list and compare lists.** The focus test does not assert "the scroll area is not focused"; it presses Tab until the focus leaves the tab and compares the names of everything that took it with the controls in reading order. One assertion then catches a stop that should not be there, a control that is skipped and a wrong order, and its failure message is the walk itself.
190. **Send a shortcut the way a keyboard does.** `QTest.keyClick` with Ctrl+K carries the text "k", and a dropdown with the focus took it as a search and swallowed the key. A real keyboard sends no text with Ctrl held. The test helper sends the key with no letter; without that, the test would have reported a defect the product does not have.
191. **The offscreen tests run a style, and the style decides behaviour.** The wheel changed a dropdown in every test and, most likely, never on the Mac the code is written on: the offscreen platform draws with Fusion, which allows it as Windows does, and the macOS style does not. That cuts both ways. A test here can find a Windows defect nobody could see by hand, and a test that passes here says nothing about a behaviour the native style owns. When a finding turns on a style hint, read the hint (`styleHint`) and write down which platforms the test stands for.
192. **An event sent in code is not the event the system sends.** Qt hands a real wheel event from a widget that ignores it to its parents; one delivered with `sendEvent` stops at the widget. The fix is exactly "ignore it, so the parent gets it", so a test that only sent the event could not have shown the tab scrolling. The helper walks the parent chain itself, and the entry says that the claim rests on the helper. A test double for the framework's own plumbing is still a double.
193. **A reported defect is a rumour until a test fails for it.** Step 6 ended with "the wheel over Timeline changes the quote", from a scratch script the lead had not run. It went on the list as "reproduce with a test first", not as a fix to build. The reproduction then widened it (all four dropdowns, with the focus or without) and narrowed it (probably Windows only), and both changed what was built.
194. **Ask what the first real user does, and follow the file.** Every earlier look at secrets checked what is in the tree: no key, no database, `.env` ignored. All true. The review asked a different question: where does the first real number go? Into `context/context.md`, because the file says so, and from there into the next commit, because nothing says otherwise. A repository can be clean today and be built to leak on first use.
195. **A feature copied from a specification is a claim about someone else's product.** "Zero-retention mode switch" came from the Manual and sat on the list as something to build. One page of the provider's documentation showed there is nothing to build: the setting lives in their console. What the app owes its user is a true sentence about it. Read the provider's page before a line that depends on the provider is ranked or estimated (lesson 181 again).
196. **Rate a finding by what it can reach here.** Prompt injection heads OWASP's list, and ALFRED takes untrusted speech into a prompt. The review still rated it low: the model has no tools, its text lands in a plain-text label read by the owner, and the price is guarded by code and a click. The same review rated a missing `.gitignore` rule medium. Severity comes from the path to harm in this program, not from the name of the category.
197. **Give a reading agent the earlier reports and tell it most findings should map.** This area had been looked at three times. The brief said so and named the lines and reports, and ten of fourteen findings came back as "followed" or "already open, with this added". Without that, the same ten would have come back as new lines, and the list would count them twice (lesson 160).
210. **A fresh checkout shows what was committed, not what was done.** The `alfred-lab` setup found a clean tree and 942 passing tests, and every document agreed with the code. All true, and six rows of work (57 to 62, 959 tests) were sitting uncommitted in another folder, known only from the lead's notes. Picking the "next" item from this tree alone would have redone two of them. At a setup, ask where the last session worked and whether it was committed before ranking anything; leave its numbers free (this lesson is 210 for that reason, 198 to 209 are in that tree); and keep the edits to shared files small until the two meet.
211. **Decide how often a fault speaks before writing the check.** "Raise when the microphone is quiet" has two readings. On every read it floods one error a second and slows the worker; once per spell gives one error, and the existing rule ("recovered" only after a call that works) keeps it on the pill. The second reading needed the spell to have an identity, and a time was a better one than a flag. Follow a new exception through its caller's loop before choosing where and how often it is raised.
212. **Reproduce the finding as written, then write down what is really there.** Step 6a said "Space on Negotiate & Estimate". The tests found four buttons, two landing places, a mouse path on Windows and an Enter key that opens nothing. The fix was eight lines either way, but the tests that say when a tab must still open at its top came from that table, and they are what stops the fix from becoming "always scroll".
213. **A rule about sources belongs in the brief, and in the choice of task.** The owner ruled out looking up benchmarks and AI model details online. It was written into both briefs, and the task that would have needed such a lookup (the request parameters for the model) was not handed out at all. A rule an agent can break is weaker than a task that gives it no reason to.
214. **"It cannot be mistaken" is a claim about every device, so test it against the awkward ones.** The lead reasoned that exact zeros never come from a real room and asked for an error on every silent spell. True of a room, false of a microphone with a noise gate, and ALFRED's owner is silent for most of a call. The rule that survived asks a narrower question (has this stream ever given anything else?) and matches the one case the step was for. Before a check raises an error, ask who else produces the same signal while everything is fine.
215. **Read the "not verified" list of a report as the review of your own brief.** The agent built what was asked and listed the gated microphone under what it could not check. That line was the most useful one in the report, and acting on it cost one more short round instead of a wrong behaviour recorded as done. Ask every agent for that list, and read it before the mutation table.
216. **When an object cannot say what happened to it, ask at the place the event passes.** Four ways to tell a click from a key press after the fact were tried and all failed: by the time `clicked` fires, the difference is gone. The event itself still knows, so the window's event filter handles the release and checks what it changed. Looking where the information still exists beat reconstructing it from leftovers, and needed no flag that could go stale.
217. **An assumption about someone else's call signature can be removed instead of checked.** Whether the library calls the finished-callback with an argument could not be verified offline, and the owner's rule kept the work off the network. A callback that takes any arguments is right either way, costs one character, and has a test for both. When a fact cannot be checked, see whether the code can be written so that it does not matter.
218. **Scroll when the size is final, and hook the event that makes it final.** Right after the toggle the tab was 10 pixels high, and `ensureWidgetVisible()` there scrolls to nonsense. A timer would have guessed the animation's length; the animation's own `finished` signal knows it. The price is honest and written down: the tab moves once after it has opened.
219. **A fake has to misbehave the way the real thing does, or the reassuring test proves nothing.** "Our own stop is not reported as a finished stream" only means something if the fake's `stop()` fires the finished-callback as the library's does. The fake was changed first, then the test written. Before a test that says "this does not happen", make sure the stand-in could make it happen.
220. **Two threads can share a count without a lock if each writes only its own number.** The audio thread adds to a total; the reader remembers the total it last saw and returns the difference. Neither ever writes the other's value, so nothing is lost or counted twice, and the callback stays an increment. Before reaching for a lock on a thread that must not wait, ask whether the data can be split by who writes it.
221. **Borrow the final state instead of predicting it.** The first idea for the opening was to compute the scroll value from the final viewport height, which meant copying Qt's margins and guessing heights that are squeezed to 10 pixels in the pill. The agent instead gave the view its final size for an instant and let Qt choose, as it had at the end. Same answer by construction, five lines, nothing to drift. When your arithmetic would imitate the framework's, put the framework in the situation and ask it.
222. **Measure the thing the plan depends on before building on it.** The whole of 6a-vi rested on one claim: a scroll value set early survives the opening. The agent measured the range at four points (355, 307, 238, 218) and found it only shrinks. Four numbers turned a hope into a property, and they are in the journal for whoever changes the animation next.
223. **Fix the sentence that causes the mistake, not only the code that allows it.** The leak in L1 was one line of a sample file: "Replace them with your agency's real services and prices". Moving the default folder would not have helped a user who read that line and obeyed it. The fix has three parts that fail differently: where the code looks, what the file tells its reader, and what git refuses to see. Each has its own test.
224. **Two sources of truth in one prompt is a bug, even when both are right for someone.** Reading the sample and the real file together looked harmless and generous. It would have given the model two price floors. "One folder or the other, never both" was decided before any code and is the test with the most weight in the file.
225. **When a change makes every test touch a new place, prove where that place is.** After L1 each `load_settings()` looks under the home folder. The fixture that redirects it was already there, and "already there" was not taken on trust: every call in the suite was recorded, a seeded bad call was shown to be caught, and one test now pins it. A rule about where the suite may read is only kept if something would fail when it is broken.
226. **Do not undo what the user just did.** The toast rule was "keep the focused control in view". Applied blindly it would drag a tab back to a button the user had scrolled away from. Asking "was it in view before?" costs one line and turns a correction into a courtesy.
227. **When a new rule meets an old habit, the rule wins and the habit is written down as ended.** Every setup used to go back and change "not committed" in the timeline rows a commit had overtaken. The owner then asked that records never be changed, only added to. The `alfred-base` setup found rows 64 to 68 committed and left them alone: the commit went into a new row, a new Appendix A line and a new checklist paragraph, and the journal says from which row on the old habit stopped. A reader who meets both styles in one table needs that sentence more than a tidy column.
228. **`mkdir(parents=True)` protects the last folder only.** The mode goes to the folder named; the ones made on the way get the default. A private `context` inside a data folder anyone can list is not private. The test that sees it needs the parent missing (the database somewhere else) and `umask(0)`, or the machine's own settings hide the difference.
229. **A new call brings its failure modes with it, to every place it is made.** Asking for the per-user folder asks for the home folder, and that can raise. The same call was added in two places in one round, start-up and the window; one agent caught it for its own code, and the other listed it under "found, not built". An app that started yesterday must start today: check that for each new call on a start-up path.
230. **Read the "found, not built" list as closely as the diff.** The one regression of the round was not in the code that was shown as done; it was the last line of a list of things for later. Each item there is either a later step or a fault in the step just built, and only reading it with that question tells which.
231. **A test that patches a layer out cannot vouch for that layer.** The backend's "still starts with no home folder" goes through `main()` with the window replaced, and stayed green while the window crashed. A property that spans layers needs a test at each, or one that leaves them all in.
232. **Let the measurement correct the brief.** The lead's brief said a long path would widen the panel. The agent measured first: the width is fixed, Qt already breaks after `/`, and the real failure was a clipped line after `\` or inside a long name. The test now pins what fails, not what was feared.
233. **Before retrying a start that failed, count what exists.** With a limit of two agents, a blind retry after an error can make four. The list of agents was read first and was empty, so the retry was safe. The same holds for anything created under a cap.
234. **A change that creates something changes every instruction that starts the program.** Step 2 made a folder at start-up, with tests that never leave the temp home. The testing manual's command was not a test, and from that moment it wrote into the reader's home. After a change to what start-up does, search the documents for every command that starts the program.
235. **A "soft edge" becomes a defect the day something depends on it.** "The variable naming the sample still makes the folder" was pinned in round 1 as acceptable. One round later it was the reason the obvious safe command for a tester was not safe. Pinning an edge in a test was right: it made the change visible and cheap. Calling it acceptable was only true for that day.
236. **Record the fact, do not rebuild it from its traces.** Whether the owner chose the folder was being guessed by comparing paths, and each guess had its own wrong case (the sample, another spelling, no home folder). One boolean set where the fact is known removed all three and the comparison with them.
237. **When two tasks run together and one depends on the other, make the dependent one safe without it.** The manual was being written to a rule the other agent had not finished. A redirected `HOME` on every run meant nothing could reach the real home whichever version of the code was on disk. The dependency was on the wording, not on the safety.
238. **A rule about where not to look needs saying as plainly as where not to write.** The agent kept every write and every run inside the repo, then glanced at the real folder to be sure. It reported it at once, which is what makes the rule workable; and the brief now says that a confirmation outside the repo is still outside the repo.
239. **Decide the fallback you refuse, and write down why.** With no home folder the context could have fallen back to the sample, as it does for a new user. It was refused: that account is configured on purpose, and silent demo prices are the fault the whole item exists to remove. A fallback is a decision about what is safe to do unasked, not a courtesy to add wherever one is possible.
240. **Convert an error where it is raised, not around everything that might raise it.** Wrapping all of `load_settings()` would have turned any `RuntimeError` into "no home folder was found". One call is wrapped, and a test raises a different `RuntimeError` from each default to prove it passes through. A friendly message that is wrong is worse than a traceback.
241. **A sentence on screen should be true by construction, not by hedge.** "Unless ALFRED_CONTEXT_DIR is set" was honest and unhelpful: the program knew something the reader had to work out. Once the settings recorded the fact, each state got a sentence that cannot be false, and the state where the offered folder would not be read stopped offering it.
242. **Ask "run or read?" about any claim that would have needed a forbidden action.** A report said what start-up does with an empty `HOME`. Observing that would have meant a run that looks under the root. One question settled it: one harmless call was run, the rest was reasoning. The record now says so, and a reader knows how much weight the claim carries.
243. **Sharing a helper does not make two functions agree where the helper is blind.** The brief said: build the check and the loader on one listing. `glob()` reports a folder it may not list as empty, so both would have agreed on the wrong answer. The check lists the folder once more with a call that raises. Agreement is a property to test on the hard inputs, not something a shared line of code gives.
244. **"Not there" and "not allowed to know" are different answers.** `is_dir()` is false for a folder behind a parent the account may not enter. Calling that "missing" would tell the owner to create a folder that exists. When a check can fail for lack of permission, give that its own word.
245. **Reproduce a leak with a trap, inside the fence.** The rehearsal script read a folder outside the repo. Proving it by looking there would have broken the rule it was about. A scratch home with a marked file showed the old script picking the trap and the new one not, and nothing left the repo.
246. **Pin today's wrong behaviour under a name that says so.** The traceback for an unreadable context file is a later step. A test named `test_today_...` records it now: the next reader sees it is known, and the fix will have to turn the test round instead of adding one beside it.
247. **Read the code before accepting the size of a step.** "Say when the folder cannot be read" hid three behaviours and a likely crash. Ten minutes with `load_context()` turned one vague step into four that each fit a turn, and put the commonest case (a variable naming an empty folder) first.
248. **A mutation run can lie through the bytecode cache.** Python decides whether a `.pyc` is fresh by the source's size and its modification time in whole seconds. A mutant of the same size, written and restored within a second, leaves a cache that matches the wrong file. Run mutants with `PYTHONDONTWRITEBYTECODE=1` (or `python -B`) and let a second pass before restoring. When a proof tool turns out to have a fault, say what the earlier proofs are still worth, and why.
249. **For input that carries a limit, all or nothing.** Skipping the one context file that cannot be read looks tolerant. That file may be the one with the price floor. Half a context is worse than none, because nothing on screen says which half is missing; so the loader gives every file or an error that names the one it could not read.
250. **Write a sentence in the tense of the check behind it.** "This folder does not exist" was true when asked and would stay on screen after the owner made the folder. "Was not found when ALFRED was opened" is true for as long as it is shown and says what to do. A fact checked once is a fact about that moment.
251. **A new look at the disk turns the fake paths of old tests into real lookups.** Tests had built settings on folders that never existed; the day the window began to ask about the folder, those tests began to ask the disk, some at the filesystem root. Move them to the temp folder, or hand the value in directly; and keep the widget itself free of the disk so most tests need neither.
252. **Freeze the interface in both briefs when two tasks share a function.** One agent wired a function into the screen while the other changed the code beside it. Each brief said the same thing from its side: the name, the words and the answers do not change this round. The two diffs met without a conflict and without either agent reading the other's work.
253. **The order of two checks can be the whole design.** A folder with one unreadable file is "unreadable" to the general check and has a named culprit for the specific one. Asked in the wrong order, the general line hides the name. The loader runs first, and a mutant that swaps them fails two tests, so the order cannot be tidied away by accident.
254. **A condition that stands in for the real one fails at the edge where they differ.** "The tab changed" was a handy proxy for "the mouse clicked", and right in every case anyone had tried. A click on the open tab's own button is a click that changes nothing. When a rule is widened, ask what its condition was really measuring.
255. **A sentence about a library inherited from an old report is a guess until it is probed.** The open line said later filters miss the release. A ten-line probe printed the order and it was the reverse. No lookup was needed or allowed: the installed library is the authority on what it does.
256. **When the platform is not there, simulate the one property that matters, and say so.** A Mac was not at hand; what differs is that a click leaves the focus where it was. A focus policy on four buttons, in the tests only, reproduced it with a number (364). The record says "simulated", and "not verified on a real Mac" stays on the line.
257. **Rules told in conversation need a file of their own.** Writing `PREFERENCES.md` showed that ten of the owner's decisions lived only in the notes of a checkout that was never merged. A rule that exists only in a chat, or only in one working tree, is one clean checkout away from being lost.
258. **A fallback must tell "nothing there" from "could not look".** The sample is right for a new user whose folder is empty. It was also being used when the folder could not be listed, which is the opposite case: the owner's file is there. Any fallback keyed on "found nothing" should ask why nothing was found.
259. **When the pieces are right, the last fix is one line.** Three rounds built a function that names the problem, a tab that shows it and a start that refuses on it. Making the chooser ask the same function fixed the worst case with one line and no new screen. Small steps in the right order are not slower; they are why the end is cheap.
260. **The same event from the user's chair gets the same rule.** A toast and a shrinking screen both take room from the tab without the user doing anything. The second did not need a new idea, only the first one's question pulled out into a method both can ask. Before inventing a rule, look for the one already written for the same experience.
261. **Measure the number in an old sentence before building on it.** "Qt's 50-pixel margin" had been repeated since an earlier checkout. Measured, the room was 5 to 50 pixels depending on how the focus had arrived. A test now pins the pixel where the cut starts, and the sentence is corrected where the step is ticked.
262. **A mutant that survives is a result to report.** One mutant failed no test. The agent said so, with the reason it changes nothing here. A table of only killed mutants proves less than one that names its survivor: the reader learns where the tests stop.
263. **A go-ahead is not an answer to a question with options.** "Go ahead if yes" covered the two tasks that had been named. It did not choose among three ways to treat a live call on demo prices, so that step stayed where it was. Carry on with what was promised, and keep the open choice visibly open.
264. **Rules kept in the repo arrive with the clone, so a setup can begin with one word; still check the file against what was said elsewhere.** Every earlier setup began with the owner typing the four rules again. This one began with "check the preferences file" and "setup", because round 6 had put the rules in `PREFERENCES.md` and the commit carried them here. Reading it against the lead's notes showed one rule the file does not hold (end every reply by saying what comes next, as information and not as a promise): it had been said in other projects only. A rules file is as complete as the conversations it was written from, so compare, apply the wider set, and tell the owner which line is missing.
265. **A crash that comes and goes with the garbage collector is found by turning the collector's dial, not by rerunning.** Both agents met a segmentation fault in the suite's first test and the lead met it once in three runs. Rerunning could only say "sometimes". Running that one test with `gc.set_threshold(N)` for a range of N made it crash on demand, and the same dial on a copy of the committed tree answered the question that mattered: it is older than the round. Say which tree, which N, and what was not found out.
266. **Measure a change of look before making it.** The font step that edits nothing found that the name the decision uses ("SF Pro") is not one Qt can be asked for, that the preferred font is not installed, and that exactly one button and one test would break. Each became a small step with its test named. Without it the first font commit would have been a font change, a clipped button and a red test in one.
267. **A stand-in that lacks an answer is not guessed at.** The new wording needed two facts from the settings. Tests pass objects that have neither. The agent said "per-user" only when both are present and exactly `False`, and wrote a test for each missing field; `not x` would have called every stand-in a per-user folder. When code reads a field that fakes may not have, decide what absence means and pin it.
268. **Ask first whose fault a crash is: the program's or the test's.** A segmentation fault in a paint method looked like a bug in the window. The agent kept the window referenced and forced the same collection: nothing was freed and nothing crashed. The fault was a test that had let go of a window Qt was still showing. One control run, the same code with the reference kept, moved the fix from `ui/` to `tests/conftest.py` and took the urgency out of it.
269. **A test of a rule about fonts should name no font.** The clipped button was found with a Mac's system font, and the obvious test would have patched that font in; on Windows it would have tested nothing. Making every size in the stylesheet 2 pixels larger is wider on any system. And a second test (the button grows with its text) was needed because a bigger fixed number passed the first: ask what the cheapest wrong fix is, and write the test that fails it.
270. **A survivor can be a second right answer.** A floor of 110 pixels on the button failed no test. It also clips nothing, so the rule allows it; the mutant is listed as a survivor with that reason and the rule was not tightened to kill it. A mutant that survives is a question about the rule before it is a hole in the tests.
271. **A wish that was never written down cannot be found; say so, and write it down the moment it is said again.** The owner asked whether there was anything about animations, sure of having asked before. No file and no note held it. The honest answer was "no record, and here is what exists", not a guess at what had been meant. One message later the wish came in plain words, and it went into the checklist, the preferences file and the walkthrough in the same turn, in the owner's words first and the reading second.
272. **When an agent stops without a report, the tree is the report; read it, and prove it yourself.** Both agents ended in the middle of a round. One had left a whole fix and its tests, the other half a survey. The fix was recorded only after the lead had run every proof the agent would have reported: fail-first against the committed file, the forced runs, the mutants. The half survey was not read as a finding at all. What an agent meant to say is not evidence; what is in the working tree can be tested.
273. **Prove a fix for a fault of chance by taking the chance out.** A crash that came once in three runs cannot be shown fixed by three green runs. The diagnosis had left a plugin that forces the collection at the exact moment that kills; the fix is proved by the whole suite passing under it, and the plugin is proved by the old file crashing under it. Keep the tool that makes the fault certain; it is the test of the fix.
274. **Probe the obvious tool before a plan rests on it.** Every step of the motion plan that said "fades" meant Qt's opacity effect. Run inside the real panel, it draws the tab in the wrong place, because the panel already has an effect of its own. A plan written from what a class is for, and not from what it does here, would have met that in step 4 with three steps built on top.
275. **Ask the one who measured where your reading is thin.** The brief gave the lead's reading of "motion that fits" and asked for its faults. Two came back: a cue that fades in breaks the rule that text being read is not moved, and "ease the press" hid that there is no pressed state at all. A rule written before the measurement is a guess; say so in the brief, and take the corrections.
276. **Count what a design does, not what it is labelled with.** The Template's 34 `transition` classes were written down as its motion. Read line by line, it shows and hides at once; the classes have nothing to act on. A count from a search is a count of words.
277. **A tool worth keeping has to be somewhere the commit carries it.** Lesson 273 said to keep the tool that makes a fault certain, because it is the test of the fix. It was kept in `.pytest_cache/`, which is ignored, so the next checkout (`alfred-try`) had the fix and its eight tests but not the plugin that proved it, and an open line pointed at a script that was gone. Lesson 184 had already said that what is ignored does not travel. When a line on the checklist names a scratch tool, write beside it what the tool does in enough words to write it again, or make it a tracked file.
278. **When a default is turned under a suite, look for the tests that will pass for the wrong reason.** With motion off, 30 tests failed and were easy to find. 32 more went on passing: "the dot is not pulsing" and "nothing is animated" are true of everything when nothing can move. The agent marked those too. The check that the rest still mean what they meant is one line: turn the default back and see every old test pass.
279. **A number in a note is one run's number; ask what holds, not how many.** "Seven windows" was 51 here and 168 at the peak, because the count follows the order and number of tests. The useful answer was the holder: release one thing and watch the count go to nought. A count that cannot be reproduced is not wrong, it is not yet a finding.
280. **Label a guess as a guess in a brief, and ask for the ones it does not cover.** The lead guessed a kept traceback, from the first test's name. It was right for one window that lasts a test. The other fifty were held by the test library's own clean-up, which nobody had guessed. A brief that had said "find the traceback" would have found it and stopped.
281. **Measure the thing you fear and the things beside it.** The line was written about time, and the brief asked for time, memory and the copy count together. Time was nothing; memory was three quarters of a gigabyte. Asked only "is it slow", the answer would have been "no, leave it".
282. **Do not measure a change through the instrument that found it.** The plugin that counts windows collects three times and walks every object after every test. Timing the fix through it would have timed the plugin. The fix was put into a copy as it would be built, timed bare, and counted in a separate run.
283. **Patch the answer, not the road to it.** The tests of the reduce-motion setting use Qt's real hint object, its real signal and the window's real connection, and change only the value the hint returns; one more runs a child process with nothing changed. A test that swaps out `motion`'s own lookup would pass with the lookup deleted.
284. **Keep a control that fails.** "No crash with the fix" means little on a day the crash does not come. Beside the two copies the agent kept a third with the protection switched off; it crashed at threshold 9 and under the forced collection, so the other two passing is evidence.
285. **An instruction is a guess until someone runs it; leave room to be overruled, and take it when it comes.** The brief said "after `held.clear()`", because that is where the measured patch had the lines. The agent building it ran the case in which a held widget is collected during the deletes, found it only in that order, and put the lines before. The brief had said "say so if running it shows the design is wrong"; it is the most useful sentence in it.
286. **Make the code keep the rule and let the test search for what it does not know.** "Every animation is stopped at shutdown" as a list of names is true until the next animation. `shutdown()` now stops what it finds, and the test starts everything it finds under the window, with a planted stranger among them. Neither has to be edited when step 6 adds a veil.
287. **A suite that passes in one order has been tested in one order.** One test tells the application to quit and nothing after it happened to wait on an event loop, for a hundred runs. A new test put such a wait right behind the same request and the run hung without a word. When a test changes something that outlives it (the application, a module global, the environment), it puts it back, or it is a fault waiting for a rename.
288. **Give a run that may hang a limit shorter than the tool's patience.** The limit on the agent's suite run was 300 seconds; the tool moved the hung run to the background before that and kept its output in its own folder, outside the repo. Lesson 149 said to keep output inside the repo; this is the other half: a run that ends by its own limit is never moved.
289. **A step with "and" in it is two steps; split it when it is given out, not when it has grown.** The owner said again that one run does one small task. The next step on the list read "a pressed rule for buttons, and the pill answers the pointer": two files, two tests, two things to judge. Splitting at the moment of assigning costs two lines on the checklist. Splitting after an agent has done both costs a review of both at once.
290. **Compare a new state with every state it could be taken for, not only with rest.** "Held differs from rest and from hover" passed with a held tab that was pixel-equal to the open tab. The test that holds a checked button beside an unchecked one found it, and the tab went one rung further. A state is defined by its neighbours.
291. **Before calling it a hang, measure whether it is slow.** The run after the quit request was killed at its limit three times and written down as a hang. Timed in small doses it follows a curve: 0.2 seconds of spinning cost 1.3, 0.5 cost 5.7. That turned "something is stuck" into "something is queued", and pointed at the wait, not at the test that never started.
292. **Pin a layout by what the style computes, not only by what the widget asks for.** A pressed rule with one more pixel of padding left the button's size hint unchanged on a button with a fixed size, and the picture nearly the same. The style's contents rectangle moved. The test now compares that too.
293. **Enter and leave are not a pair you can count on.** The pill was lit on enter and put out on leave, and tested with one of each. Two real routes send only one: a click hides the pill with no leave, and a collapse shows it at the panel's size, sends an enter, and shrinks the window from under the pointer. A state that means "the pointer is here" should be checked against where the pointer is, at the moments the widget changes.
294. **A mutant in a shared tree is everybody's mutant for a second.** One agent's suite run met its own mutant, and another process may have met it too: eleven failures that were nobody's fault. Mutants belong on a copy, or in a moment when nobody else runs. The lead now waits until both agents are out of the tree; agents that mutate tracked files should do it on a copy, as the backend agent does.
295. **Put the cure where the cause is called from.** The quit state could be mended in the test's body, in the harness for every test, or in the helper that sends the request. In the helper, the one who causes it cleans it, the next user of the helper is safe without knowing, and the harness stays what it was. And a test of the cure should clean up for itself, so that a broken cure fails in one place and not in everything after it.
296. **Start the clock when the thing under test is ready, not when the test begins.** The Ctrl+C test sent its signal 0.1 seconds after the test started; the app was ready for it after 0.08. On an idle machine that is always enough, and beside two busy processes it is sometimes not. A timer started from inside the event loop measures the app; one started before it measures the machine.
297. **"Sometimes" is a rate under a condition; look for the condition.** Forty idle runs gave no failure, and the line could have been closed as not reproduced. Load made it 1 in 20, then 20 in 20, and a 50 ms sleep in the right place made it certain. Repeating the quiet case teaches nothing once it has passed; changing what the race depends on does.
298. **An event is a report of the past; ask the state where it lives.** Lesson 293 said enter and leave are not a pair. The cure was not a cleverer pairing but to stop trusting either: the pill asks where the cursor is, at the moments its own size changes. A second arriving event can then only make it right.
299. **A brief's claim about the code is read, not remembered, and a run outranks the brief.** The lead told the frontend agent that `BOUNCE` was built with 0.1. It is not; the agent said so, measured the curve, and wrote the test that holds the two together. The brief asked for reports of runs that contradict it, which is why the answer was a finding and not a workaround.
300. **A decision with four cases needs four rows.** "A stand-in that lacks a field is not guessed at" had rows for three stand-ins. The lead's mutant guessed at the fourth and every test passed. One row closed it. Count the cases in the sentence, then the rows in the table.
301. **"Ask at the moments the widget changes" needs the whole list of moments.** Step 5c asked on enter and at a resize. A window that moves keeps its size, and the widget inside it is told nothing. The list was size; it had to be size and place, and the place is the window's to report.
302. **Whatever a test posts, it takes back.** "Join the timer only if it was started" was safe for the test and left a start posted in the application: the next event loop would have started the timer and sent Ctrl+C into some later test. The agent found it by making `run_app()` fail on a copy. A cleanup has to cover what is still queued, not only what already ran.
303. **A test of a rule that is already right is proven by making the rule wrong.** The three new cases at `main()`'s line passed the first time, as they should. Their failing-first is the mutant on a copy: the rule made too wide fails exactly those three, and the file without them does not notice. A test that cannot be seen failing some way has not been tested.
304. **What the suite reads from the machine belongs to the harness.** The clock for motion, the home folder, and now the pointer: each was first replaced in the one file that needed it, and each was a thing every other file read without knowing. When a widget starts asking the machine something, the autouse fixture goes in with the same change.
305. **Say in the brief what a run may cost others.** "Runs under load" in the first round became twelve busy loops, fourteen crashes and a noisy machine for the other agent. "At most two busy loops" in the next brief gave the same answer with none of that. A bound is part of the task.
306. **An exact edge needs exact numbers.** "The bounce fits exactly" cannot be tested with 0.1: it is not exact in binary, and 509 pixels times 0.1 is 50.900000000000006. The test sets the overshoot to 1.0, so the product is the way itself, and asserts both sides of the comparison before the window opens. Pick the numbers for the edge, then check that they are the numbers the code sees.
307. **A wider fixture runs before the harness.** The test that hides Qt passed in the suite and gave an error alone, because its class fixture hid the module before the per-test fixtures imported what they need, and in the suite someone else had imported it already. A test that depends on what earlier tests loaded is found by running it alone; all fifteen of that file were, once.
308. **Run the fault before fixing it; it may be half the size.** Two timers were posted before `run_app()`. By reading, both could leak into later tests. By a run, the failing slot never left its own test and only the quit did, and only into a test that runs the app within 100 ms. The fix was the same; what the journal can now say about it is true.
309. **When the reason for a rule is gone, state the narrower rule.** "Never send a quit request in a test" was written while a quit request broke the tests after it. With the helper that takes the quit back, the rule is "only through the helper", and the guard in the test file says so in code: the quit request must be that helper itself.
310. **"A probe first" is a step, and it can save the build.** Step 5f said: test what happens, change the code only if it fails. It failed, the cure the lead had written down made a second case fail, and the agent stopped with two designs and a table instead of building either. The step ended with no code changed and the right question on the lead's desk. A task that turns into a decision is finished when the decision is asked.
311. **Where a widget is and where its native window is are two facts until the window is shown.** A hidden window that is moved knows its new geometry at once; its native window moves when `show()` is nearly done. `mapFromGlobal` goes by the native window. Anything that maps a screen point during a show event is asking about the old place.
312. **A safety net is also something the test posted.** Two tests each left a 3-second quit in the application every time they passed. Nothing failed, because nothing after them ran the app that long. The net is stopped like any other timer; and a net that is still active when the app returns is the proof that the app returned by itself (step 6d), which a test that only checks the return value does not give.
313. **Count what pytest collects, and say what the run says.** With expected failures in the suite the old sentence "N tests pass" has two numbers: 1393 pass, 1399 are collected. The table of files counts what is collected, the status lines say both, and the reason string names the step, so nobody has to ask what the six are.
314. **Take out each clause of a fix, not only the fix.** Step 5g's override has an event type and a guard. Taking the whole override out failed six tests, and changing the type failed eight; taking out only the guard failed none of 1399. The proof "the fix out, a test fails" says the fix is needed, not that every part of it is: a clause no test can miss is either unpinned or not needed, and which of the two is a question for a step of its own (5g-ii).
315. **A mutant belongs on a copy, never in the tree two agents share.** In step 5g-ii the agent took the guard out of the real `ui/notch.py`; its backup had failed silently (the temp folder was gone and the command had no `mkdir -p`), so the restore failed too and the file stayed wrong for about 45 seconds while the other agent was reading it. Nothing was lost: the agent noticed by the run, restored by hand and compared a hash taken before it started, and the reader's copy was the right file. A mutant on a copy cannot do this at all, and a restore must be checked by a hash, not by its exit code.
316. **Ask what keeps a thing alive before proving that stopping it matters.** The Ctrl+C line's step 6c asked for a proof that the three tests take their timers back: leave one unstopped and the app's next run ends early. It did not. A test that passes returns, its local timer is let go, and a `QTimer` nobody holds never fires. The `finally` earns its place only when the test fails, because pytest keeps the failed frame, and the timer in it, for its report. The lead wrote the proof from the comment in the test, not from a run; the agent ran it and reported what it saw (lesson 312 was about `QTimer.singleShot`, which nobody holds and nobody can take back; that one does fire).
317. **A line that restates the default cannot be proven; pin the behaviour and leave the line out.** Step 6b asked for `NoFocus` on the veil. A plain `QWidget` has it already, so the test passed before the line was written and the line taken out failed nothing. Written down, it would look like a defence and be the first thing a reader trusts. The Tab test stays (a veil given `StrongFocus` fails it), the line went. The same step had a comment that claimed more than the code did (the timers' stops, step 6e): say what a line is for only after a run has shown it.
318. **A proof made for one case does not cover its neighbour: make the case in which the line matters.** Three tests stop their timers in a `finally`. For two, a 4-second run after a failed test showed the stop at work. The third has timers of 0 and 100 ms, which have fired by the time any normal run returns, so the same proof passed with or without its stops and proved nothing. The line matters only when `run_app()` fails before its loop; made to fail there on a copy, the next run ended at 0.09 seconds without the stops and lasted 4 with them. Ask in which run a line does its work, then build that run.
319. **"Nothing is running" is not "nothing is left".** The window's shutdown stops every animation it finds, and a generic test proved that for the veil the day the veil was added, as it was built to. But the veil is hidden by its animation's `finished`, and a stopped animation never finishes: the window ended mid-lift with a half-clear veil over its tab, and a test that asked what runs could not see it. An animation has two ends, the one it reaches and the one it is given; whatever tidies up at the first must happen at the second too. Ask of each one: stopped half way, what is on the screen?
320. **A test that steps an animation must not let it run.** The walk under a lifting veil was written with the fade paused over the part that processes events and running again after it. It passed, 30 ms a case against a 200 ms fade, on a quiet machine. Two agents run the suite at once here, and a test that passes while the machine is quick fails on the day it matters least. Hold the animation (paused, or stepped with `setCurrentTime`) for as long as the test needs it.
321. **A handler that names what it handles goes stale the day something new moves.** Two things cut an animation short: the window ending and the system asking for less motion. The first was written to find every animation under the window, the second to play out the one animation there was. The veil's fade was the first animation added since, and the first handler stopped it unasked while the second never met it. Neither was seen by reading; each took one test that asked the handler about the new animation. When something new moves, ask every place that ends motion about it, and write those places to find, not to name.
322. **A click sent to the widget asks nothing of what lies over it.** `QTest.mouseClick(button)` hands the press to the button whatever covers it; a veil that swallowed every click passed that test. The click that bites is delivered where the user's is, at the window, and Qt is left to find who is under the point. The agent showed both on the same mutant: one test failed, the other passed. When a test is about what is in the way, send the event through the way.
323. **Two who work side by side copy from a snapshot, not from each other's desk.** An agent copied the live tree to run its mutants while the other agent's test was half written, and the half test failed in both mutants. It was seen because the failing name was not its own. A snapshot taken before the round, with one's own files laid over it, cannot catch anyone half way.
324. **A line that nothing needs hides what a test is guarding.** After the loop was added, the old call above it still played the window's animation out, and a mutant that removed the loop failed two tests, not three: the opening's test was kept green by the line that had become needless. With the call out, the same mutant fails all three. Ask of a new, wider piece of code what it has made needless, show it by a mutant, and take it out; until then one test is guarding the wrong line.
325. **A mutant's result is true of the tests it was run against, and of no others.** A report said a mutant had "no effect on the walk". The step written from it said the mutant "failed nothing", and a round was spent on a gap that was mostly not there: run over the suite, the same mutant failed 29 tests, and had all along. Write a mutant's result with its reach (this test, this file, the suite), and before a step is built on "nothing notices", run the mutant over everything once.
326. **"In sight" and "not hidden" are two questions, and a hidden parent hears of its new size on the way back.** `isVisible()` is true only when the widget and every parent above it are shown; `isHidden()` is true only when the widget itself was hidden. Qt holds a hidden widget's resize back and delivers it inside `show()`, before the widget and its children count as visible. So a child that follows its parent's size through an event filter and asks `isVisible()` misses exactly that resize, and comes back with the old size. Ask the question that is about oneself, and test the hide, resize, show order as well as the plain resize.
327. **A slot that is a bound method goes with its object; a lambda does not.** Qt reports a running animation as stopped while it destroys it. Connected as `signal.connect(self.method)`, the slot belongs to its object and is not called once the object is going; connected as `signal.connect(lambda: self.method())`, it has no owner, runs on a deleted object and raises. The test of a parent deleted in the middle of a lift could not be failed by any change of the slot's body, only by that change of the connection, so it is the connection it guards. A test that deletes a widget also builds its own: pytest-qt closes a registered widget at teardown and raises on a deleted one.
328. **Ask of every line of a new piece which test fails without it.** The marker's five tests were written from what it should do, and all five passed with one of its lines taken out: the stop that makes a slide during a slide start again. The agent found it by taking out lines the brief had not named. A list of behaviours misses the line whose behaviour nobody thought to list; a mutant per line finds it in a minute, and the missing test becomes the next small step.
329. **A mutant of the same size, written in the same second, may not be run at all.** Python takes a cached `.pyc` for good when the source's size and its time in whole seconds are unchanged. A copy's `theme.py` with 24 in place of 25 is exactly that, and the mutant passed: the old code had been tested. It was caught only because this mutant had to fail. Run mutants with `PYTHONDONTWRITEBYTECODE=1`, or clear the copy's `__pycache__` first, and distrust a mutant that passes more than one that fails.
330. **A colour that is known through its alpha needs two backgrounds to be pinned.** White at alpha 25 and at alpha 26 give the same pixel over a middle grey, and different ones over a near-black and over a blue-grey. One background can agree by rounding; two that are far apart, neither of them grey, cannot both.
331. **Qt ranks stylesheet rules by how exact they are before it looks at their order.** The rule that switches a sliding tab's fill off was to stand "right after" the checked rule, as if the later rule won. Moved before it, every test still passed: `[variant="tab"][sliding="true"]:checked` names two attributes and beats `[variant="tab"]:checked` wherever it stands, and loses to `:checked:enabled:pressed` wherever that stands. Order decides only between rules that are equally exact. So a rule's place in `ui/theme.py` is for the reader, and a mutant that only moves a rule proves nothing unless the two rules weigh the same.
332. **Two guards for one thing: no single mutant fails, and that is not a missing test until both are out.** The marker is kept from taking clicks twice: it is lowered under its siblings, and it is transparent for the mouse. Taking either line out failed nothing for the click; taking both out did. A mutant that passes says "this line is not needed here", and only the second mutant says whether the behaviour is held at all. When a line survives its mutant, take out what could be standing in for it before writing "untested"; and if the second guard is wanted for a case of its own (the marker on top), that case is the test to write.
333. **Let a state follow the thing it describes, not the call that started it.** "The checked tab has no fill while the marker travels" could have been two lines in `switch_tab()`: set the property before the slide, clear it after. That version needs a case for a second switch (whose button?), one for a stop on the way, one for less motion asked half way and one for motion off, where the slide is over before the next line runs. Tied to the travel's own state signal it is one method with no cases: whatever starts or stops the travel, by whatever road, the property is right in the same call. When a flag means "while X is going on", hang it on X's start and stop, and the roads into X stop mattering.
334. **A reference made by the code under test fails with it.** "The end of a slide looks like a switch with motion off" reads like a comparison with the plain picture, and is not: with motion off the switch still runs the marker and the hand-back, only inside one call. A marker left shown was in both pictures and 0 pixels differed. The agent saw it because the mutants that had to fail did not, and took the reference from a panel no slide had ever touched. Before trusting a picture, a file or a number as "how it should be", ask which lines produced it; if they are the lines being tested, it can only say that the code agrees with itself. A mutant that passes is the cheapest way to find out.
335. **"Nothing is raised" proves nothing until the wrong version raises.** The test for a window deleted in the middle of a slide was to catch a lambda where a bound method belongs: Qt changes the state of a travel it destroys, the lambda is called on the way out, and it touches the tab buttons. It passed with the lambda. The marker is lowered under its siblings, which makes it the bar's first child, and Qt destroys children in order: the travel dies while the buttons still live, and the lambda sets a property on them and raises nothing. Raise the marker and the same lambda ends in `RuntimeError`. So what a careless slot meets during destruction is decided by the order of the children, a thing nobody chose for that reason. The test now listens to the signal itself, after the view's connection, and writes down what it finds: sent once, and the tab untouched, so the view's slot did not run. When a test asserts an absence (no exception, no log line), run the fault it is for before believing it; and when the fault leaves no trace, assert the thing that does differ, here whether the slot ran at all.
336. **A place read once is a promise that nothing will move.** The marker is told where to go when the tab is switched: the new button's rectangle, read at that moment. In the open panel that holds, and sixteen pairs of tabs, a scrolling tab and a change of screen were tried to see that it holds. It does not hold for the third of a second in which the panel opens: the window is growing, the buttons are on their way, and a rectangle read then is wrong by a hundred pixels by the time the marker gets there. Nobody had asked, because every test opened the panel and let it settle first, which is what makes a test steady and also what kept the case out. Two honest cures: follow the thing (rewrite the target whenever it moves) or give up when it moves (stop, and let the plain picture stand). For an ornament of 200 ms the second is right: a few lines, and its worst case is no animation. When code keeps a geometry it read from a layout, ask what else can resize that layout while the copy is in use, and probe the moments the tests settle away.
337. **A mutant that fails nothing is a question, and only a run asks it.** The step that cured the marker said it would be done when the filter's condition, spelled `self.isVisible()` instead of "the travel is not stopped", failed a test. It reads true: they are different words. Run before the step went out, it failed nothing, and neither did a filter that swallows the event. Then the real work starts: is the other spelling the same program, or is a test missing? Here a marker on its way is in sight whenever its bar is, so in the app the two agree, and they part only for a bar resized while it is out of sight, where the travel's state is the right thing to ask. So the answer was a missing test, and it went onto the list with the case named. Had the step gone out as written, the agent would have spent its run hunting a failure that does not exist, or reported one that was not there. A "done when" is a prediction; run it yourself before you hand it to someone else to meet.
338. **In the whole app two things happen at once; alone, one does.** The marker's filter stops the travel when its parent is resized. Two tests through the whole panel held that, and both went on passing when the filter was made to listen for a move instead: a window that opens moves its bar and resizes it in the same breath, so in the panel any of several events would do, and the tests could not say which the code means. The widget's own test, a bare parent made 40 pixels wider, sends one resize and no move, and it alone failed. A test through the real window shows that the feature works; it seldom shows why, because the real window hands the code more causes than it needs. Keep both: the test through the app for the behaviour, and the small one on the part alone, where one cause can be given at a time, for the reason.
339. **A hidden widget hears about its size late; ask about what you own.** Resize a widget that is hidden and nothing is sent: the size is changed, and the event waits until the widget is shown, where it arrives before the children are back in sight. Move it, the same. Two things follow. A test that says "the place changed" has not shown that anyone was told, so the tests here now write down the events themselves. And a guard that asks "am I in sight?" at that moment gets no for an answer about a thing that is one step from being seen: the marker would have come back on its way over a parent of another size. The guard that is right asks about the thing the code itself keeps, whether its travel is running, which is true or false whatever Qt is in the middle of. When a condition can be spelled with your own state or with the toolkit's idea of visibility, take your own.
340. **The last listener on the line hears first; ask the one at the end.** To show that the marker's filter lets a resize through to its parent, the handy tool was the small listener the tests already had. It heard the resize even when the filter swallowed everything. Qt asks event filters in the reverse of the order they were put on, so a listener added in the test stands in front of the code under test and hears what never arrives behind it. The proof had to sit where the event ends: the parent's own `resizeEvent`. Any witness has a place in the chain, and it can only speak for what comes before it. Before trusting a probe to say "it got through", ask where the probe stands; then run the fault once and see that the probe goes quiet.
341. **A module is in two places; hide it in both.** The harness has a test for "a run that never loaded Qt": it puts `None` where `PyQt6.QtCore` is kept in `sys.modules`, so an import of it fails. A teardown that said `from PyQt6 import QtCore` sailed through, because that form asks the package for a name first, and the package, loaded long before, still had it. Python keeps a loaded submodule twice, in the table of modules and as an attribute of its parent, and the two spellings of an import look in different places first. The test's picture of the world was half painted, and the half that was missing was the half one spelling uses. When a test fakes an absence, list every door the thing can come in by, and then try each door: the fault it is for, in each of its spellings, must fail.
342. **A mutant proves the first line it trips, and no line after it.** A step said: take `set_pulsing(False)` out of `shutdown()` and all five cases will fail on the new last line. Run, one of the five failed four lines earlier, where the dot was still half dim, and never got as far as the line it was meant to prove. A test stops at its first failed assert, so a mutant that breaks an early line says nothing of a later one. To prove a late line, find the fault that passes everything before it: here, a pulse stopped and a dot put right, with the wish to pulse left standing. That one sailed past the old test for the `shutdown()` end and was caught only after the `hide()`. And run the mutant before writing what it will do; this was the fourth "done when" written from thought that a run did not bear out.
343. **A test is owed to a line that exists.** Two cases looked missing: `main()`'s printed line for a per-user folder that is gone, or empty. Before writing them the question was put the other way round: which line of today's code would these two hold that nothing holds now? Twenty-five lines were broken one at a time and the suite caught every one, because `main()` has no code that knows one reason from another; the one case it has speaks for all three. The only faults the new cases would have caught were faults somebody would first have to write: a hint added, settings loaded twice. Those are without end, and a suite that guards against code nobody wrote grows for ever and proves nothing. So the step was closed with its reason and a sketch, to be picked up the day `main()` learns to tell the reasons apart. The same look found a fact worth keeping: a folder deleted in the middle of `main()` comes back empty, because the start-up makes it again, so "not found" turns into "no file" on its way to the screen.
344. **"Read and not run" is a guess with a date on it.** The list said, for two days: a `*.md` name that is a broken link counts as no file, so a folder holding only that is empty. True, and the small half of it. Run, the same link beside a good file was skipped without a word, and the app would have advised from half the agency's papers: the very thing an earlier step had forbidden, come back through a door nobody had tried. The note was written from reading one line; the harm was two lines away, in what the caller does with a shorter list. Then the cure repeated the lesson in small: "a link that is not a folder" read like "a link that leads nowhere", and the agent who wrote it found, by trying, that it also lets in a link to a pipe, which would be opened and never answer. A filter is a statement about everything it lets through, so name what you mean to keep (here: a link with nothing behind it) and not what you mean to drop. And a finding that was only read goes on the list as a question, to be run before it is believed or built on.
345. **A word no test holds is a question, not a tidy-up.** The agent ended its report with a footnote: the line would pass every test without `is_symlink()`. The easy answers were to delete the word or to shrug. The useful one was to ask what the world would have to be for the word to matter: a name the folder lists, that is no link, and that does not "exist". There is one: a name you may read off the list and may not look at, in a folder you can list and not enter. Tried, that folder, with the owner's price list in it, called itself empty, and the app would have quietly used the sample prices in its place, the one thing an earlier rule said must never happen. Nobody had gone looking for it; it fell out of a spare word. So when a mutant survives, do not only ask which test is missing: ask which case it is the shadow of, and go and stand in that case. Twice in one day the next fault was found by the one who had just written the line, by asking what else it lets through.
346. **A "no" that means "I could not look" is not a no.** `is_file()` answers False for a sub-folder, and it answers the same False for a name it was not allowed to look at. The listing read both as "not one of the files", so a folder that could be listed and not entered, with the owner's price list in it, was "empty", and empty is the one answer after which the sample prices are used. The cure does not ask a cleverer question; it stops treating the two answers alike: what is a file is kept, and so is anything that cannot be shown to be there at all, because opening it will then fail and say why. Two things to carry away. A yes-or-no call that swallows its errors has three answers, and the code after it must decide where "don't know" goes. And it must go to the side that refuses, not the side that fills in: here "unreadable", which stops a live start with the file's name, and never "empty", which quietly puts something else in its place. The step itself went through without a surprise, because the lead had already stood in the case on a copy and written what a run gives, mutants and all, on the step.
347. **A candidate on a step is a question; run it against the cases before anyone builds it.** The step said where the window should ask after a restore: at `WindowStateChange`, "the candidate". It read well: that is the event that says "no longer minimised". Run against six small cases it was wrong three ways, and one of them lit a pill nobody could see. A listener on the window showed what a restore really sends, three events in a fixed order, and the right one was the plain `Show` that comes last. Three habits came out of one hour. Listen before you choose: when the question is "which event", print the events. Keep only the words a test can hold: `spontaneous()` beside `Show` said exactly what was meant and no test could tell it from its absence, so it went. And when the sketch trips over a second fault (here, a window moved while minimised), write it down as its own step and walk on; the step in hand stays the size it was given out at.
348. **An error you raise by name is a notebook everyone writes in.** The test file had one error object at the top, `LOCKED`, and raised it wherever a locked database was needed. It looked like a constant. But raising an error writes on it: Python hangs the traceback on the object, the traceback holds the frames it passed through, a frame holds its caller, and a caller holds its local variables, a whole window among them. One object, raised in eight tests, ended the file holding twelve tracebacks and a window that had been closed long before. Nothing failed; it only never let go. The cure is one line after each test that wipes the page. Two things to keep. A value shared between tests must be something a test cannot write on, and an exception is not that. And a fix like this has no natural test, so say how it was proven (a count, before and after, with the tool described in words) and put "should a test hold it" on the list as its own question instead of bending the step around it.
349. **A test about "who holds it" must hold it itself, right up to the question, and not a moment longer.** Three tests asked whether the harness keeps a widget alive, and each got the timing of its own grip wrong in a different way. One never held the widget at all (it was made with no name), so the collector could take it before the harness had its turn: a failure that blamed the harness for the test's carelessness. The cure names it, and then needs the other half, `del widget`, because a test that still holds the widget when it asks cannot tell a harness that works from one that is switched off; the mutant with the `del` out passed all forty runs with the protection gone. One held it by a name that ends when the body ends, an instant too early. And the third showed that the instant is real: there is a sliver between "the body returned" and "the harness took over" where nobody holds anything. Also: the step listed three thresholds from an older Python; rerun, it was twenty-three of forty. A list of "it fails at these numbers" is a measurement with a date, so sweep the range again before cutting the work.
350. **A timer in a test can decide whether the test fails, or whether it tests anything; look for both.** The search was for the first kind: a clock started before the thing it must come after, so that a slow machine turns green into red. There was none left. What it found was the quieter kind. Two tests say "a stop is under way" by releasing it 50 ms later, and one catches a pending quit by asking for 20 ms of a loop; on a machine that stalls for longer they still pass, with no stop under way and the quit unnoticed, and a mutant passes with them. A red test gets looked at; a green one that tested nothing does not. So for every fixed time in a test ask two questions, what if it fires too early and what if too late, and prefer a release given by the event itself (the join that sets it) to one given by a clock. The same round had the small version of it: a sketch passed with its guard taken out, and the reason was the sketch (events still in the queue when the next step began), not the code. When a test passes that should not, print what happened before you reason about why.
351. **Two places can take the same guard; take the one that touches only the path that showed the fault.** The minimised pill was lit by a move. The words that stop it, "not while minimised", fit in two places: in the window's `moveEvent`, or in the pill's own question, which every path asks. The second looks tidier, one rule for all, and both passed every run. But the pill's question is also asked at the `Show` of a restore, where a fix from the day before depends on the answer, and whether a real system has taken the minimised mark off by then is something no offscreen test can say. When the wider place changes behaviour you cannot test, the narrow place is the honest one: it fixes what was seen and promises nothing about what was not. Write the wider candidate down with the reason it was left, so the next reader does not "tidy" it in.
352. **Running someone's probe again tells you it prints the same thing twice, not what it measured.** An agent's probe said a pending exit slips past a test after a 50 ms stall. The lead ran the probe, saw the same two lines, and wrote "a pending exit gets past" into the journal, a problem row and a step. Two rounds later, deciding the cure, the lead tried five kinds of pending exit: four never got past, stalled or not; only an exit on its own short timer did, and nothing in the code leaves one. The finding was real and five times smaller than its sentence. Nothing had been built on the wide version, because the decision started with a run and not with the record. Keep both halves: before a probe's words go into a record, read what the probe does and write that noun ("an exit on a 10 ms timer"), not its category; and before deciding anything on a recorded finding, run the cases again as if the record were a rumour.
