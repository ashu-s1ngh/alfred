# ALFRED — the owner's preferences and rules

Every preference and rule the owner has given for this project, in one place, each with the day it was said. It is the file to read before doing anything here. Where the owner's words left room, the line says how they are read. Product decisions (what ALFRED does) are listed in section 8 and live in `TODO_CHECKLIST.md`, "Standing project decisions".

Created 2026-11-28 at the owner's request ("make a prefrences.md it should have all the prefrences and rules i told you"). New rules are added here with their date; a rule the owner changes is corrected in place, with the date of the change.

## 1. The four working rules

Given at the start of every checkout, last on 2026-11-28 for `alfred-base`, in these words:

1. "Always write concise, offline tests (using `pytest` or the repo's test runner) with mocked external network, API, and hardware/I/O calls. Keep `.venv` and `TMPDIR` strictly inside this repo root without reading or creating files outside it, and keep replies concise without offering unsolicited future actions."
2. "Keep `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md`, and `PROJECT_WALKTHROUGH_AND_LESSONS.md` continuously updated in detail—capturing architectural decisions, trade-offs, debugging steps, and lessons learned so anyone reading them can follow the complete project lifecycle and the builder's learning journey." If one is missing, create it.
3. "Never attempt a large or multi-part task in a single turn. Break complex work into small, atomic subtasks, log them in `TODO_CHECKLIST.md`, and complete only the immediate scoped step while leaving the remaining subtasks for later turns."
4. "Whenever you promise or mention any next task or follow-up step, always place it inside its own clearly named section at the very end of your response so it is never missed."

## 2. Tests

- Concise, offline, pytest. Every network, API, audio, hardware and OS-specific call is mocked, so the suite needs no API key, microphone or login (2026-11-26).
- The full suite runs after every code change (2026-11-26).
- A fix is proven, not claimed: its tests are written and seen failing first, then each piece of the fix is taken out to show that a named test fails, and the counts go in the journal (the project's working rule since 2026-11-27).

## 3. Inside the repo, and nowhere else

- `.venv`, `TMPDIR`, pip's temp files and every tool's files stay inside the repo root (2026-11-26, restated at each setup).
- Nothing outside the repo root is read or created. **How it is read:** this covers listing and looking as much as writing, also "just to confirm"; a scratch home inside the repo is the proof. Agents are told the same (made explicit 2026-11-28 after one agent looked once).
- **Never out of this folder, and never into another chat's data, at any cost** (2026-11-30, in `alfred-v2-next`, asked to be written here: "at any cost never get out of this folder (this current directory) or try to access any other chats' data or whatever that might be. Just stay in this chat and never get out of it"). **How it is read:** it has no exception. Nothing outside this checkout's folder is read, listed, searched, written or run: no other project's folder, no other checkout, no home folder, no other chat's folder, history, messages, agents or tasks. A clean-up or a check for things left running looks at this chat's own tasks, routines and agents only. It holds for the lead and for both agents, and is in every brief. Three things are read as inside the rule, and were told to the owner: the Python the `.venv` is made from is called by its one known path and nothing is listed to find it; the packages of a setup are fetched because the owner asked for the setup; and the repository's own origin may be asked which commit it is at. The lead's own memory of the owner's rules is the app's and stays as it is.
- A setup turn edits no source code and ends with a three-bullet next-steps list only (each setup).

## 4. Replies

- Concise: short explanations, under five bullets (2026-11-26).
- **One-liners only** (2026-11-29, in `alfred-v2-dev`: "keep your responses to one-liners only"). **How it is read:** from that message on a reply is one line: the result, and in the same line what is next where there is something next. It stands in this chat until the owner says otherwise; the detail goes into the three living documents, not into the reply. Something that needs the owner's decision is still said, as shortly as it can be.
- **And short ones** (2026-11-30, in `alfred-v2-lab`: "Also keep your replies short", said after a round's report that was one line of some seventy words). **How it is read:** one line is not enough when the line is long. A reply is one short sentence: the result in a few words and the next step by its number; reasons, counts and what the lead cut or decided go into the journal, not into the reply. Something that needs the owner's decision is still said.
- No unsolicited offers of future actions (2026-11-26).
- Any next task or follow-up goes in its own clearly named section at the very end of the reply, never mixed into the body (2026-11-27).
- For agent rounds: say which task goes to which agent, at the start of the round and in the closing section (2026-11-28: "keep telling me which tasks are going to be assigned just like u did now"). The owner may then assign by step number.

## 5. Size of the work

- Never a large or multi-part task in one turn. Split it into small steps on `TODO_CHECKLIST.md`, do only the immediate one, leave the rest for later turns (2026-11-27, restated at each setup).
- A task that turns out too long is split into smaller ones, added to the checklist, and done one at a time (2026-11-28).
- **One small task per run, always** (2026-11-29, in `alfred-try`, asked to be written here: "whenever a task gets a little too big, just split it into multiple small ones and add them to to-do. Never try to do multiple ones, like all of that, in a single run. Do one at a time"). **How it is read:** it holds for the lead and for each of the two agents. Before a task is given out it is looked at for size: a step that has two parts ("this and that") is two steps, each written on `TODO_CHECKLIST.md` so that it can be done cold, and only the first is given. A task that grows while it is being done is stopped at a working state; what is left becomes new steps on the checklist for a later run. An agent gets one such step per run, and a round is one step for each agent, never a batch.
- **Two tasks for each agent, for one round** (2026-11-29, in `alfred-edit`: "assign frontend and backend two tasks each instead of one this time"). **How it is read:** an exception the owner made for that round ("this time"), not a change of the rule above. The two tasks are given one after the other: each is still one small step in its own run, and the second goes out only after the lead has checked the first. Later rounds are one step for each agent again unless the owner says otherwise. **Said again for the next round the same day** ("assign the two tasks to frontend and the two to backend and carry on"): so a round is two tasks for each agent, one after the other, whenever the owner asks for it that way; a plain "continue" is still one step for each.

## 6. The three living documents

- `TODO_CHECKLIST.md`, `PROJECT_JOURNAL.md` and `PROJECT_WALKTHROUGH_AND_LESSONS.md` at the repo root are kept up to date in detail with every change: decisions, trade-offs, debugging steps, lessons (2026-11-26; "keep the docs updated" said again on 2026-11-28 with each "continue"). Said again on 2026-11-29 in `alfred-edit` ("also keep the documents updated").
- **The docs are always kept updated, and that rule is kept in this file** (2026-11-28, in `alfred-core`: "keep it in prefrences to keep the docs upadted, like add this in prefrences.md"). **How it is read:** a turn that changes code, tests, plans, rules or wishes is not finished until the documents say so, in the same turn: the three living documents above, and this file whenever the owner gives or changes a rule or asks for something about the product. Agents do not write the documents; the lead does, after checking their work.
- **History is never changed or contaminated** (2026-11-28, stated as a standing rule). **How it is read:** no rewriting of git history (no amend, rebase, reset, force-push or squash of existing commits); journals and logs are append-only, so earlier rows and entries keep their wording and a later fact is added in a new line; no scratch files, stray commits or unrelated changes mixed in. The owner did not say which history was meant; this reading was told to them.

## 7. Commits, agents, lookups, background work

- **Commits are the owner's.** Work stays in the working tree; nothing is committed or pushed unless the owner asks, and no reply or plan is built around committing (2026-11-27).
- **Agents: exactly two, never more.** One for the frontend and one for the backend, each with a role, each on one task at a time. The same two are reused for every later round; a new pair is never started (2026-11-28, said several times and as a standing rule). Agents work under all the rules in this file, never edit the three living documents, never commit, never start agents; the lead checks their work before it is recorded.
- **Nothing about AI models or benchmarks is looked up online, ever**, by the lead or by an agent: no web search, web pages, docs sites or MCP lookups for them. The repo's own reports are used, and model choices are the owner's (2026-11-28).
- **Nothing is left running in the background** after a turn: no tasks, monitors, routines or agents. The two agents get more work only when the owner says so ("continue") (2026-11-28).
- **Decisions:** open questions are put to the owner in one table, each with its meaning in plain words, the options and the lead's pick; not one at a time (learned 2026-11-28, when "go with ur recommendations" answered such a table at once). A bare "okay go on" after a question with options is not a choice.
- **Parked until the owner brings it up:** anything that needs their credentials (a real Groq key), real hardware (a microphone, a real display, Windows) or personal details (name and year for the licence). Not to be asked again.

## 8. Product decisions the owner has made

Full text and build state: `TODO_CHECKLIST.md`, "Standing project decisions".

- **Data:** local-first, SQLite through `core/store.py` (2026-11-26).
- **Platforms:** macOS and Windows; Windows-only APIs behind a platform check, with fallbacks (2026-11-26).
- **Look:** the mockup's palette and theme; it wins over the design text where they disagree (2026-11-26).
- **Consent:** audio capture starts only from an explicit Start Listening button, never at launch (2026-11-26).
- **Screen shares:** the notch is hidden from screen shares by default on Windows (2026-11-26). Screen-share popups stay rated Medium and the two-price quote summary Low ("leave it", 2026-11-27).
- **Licence:** PyQt6 is kept and ALFRED is distributed under the GPL, version 3 only (2026-11-26, confirmed 2026-11-28).
- **Fonts:** system fonts, Inter and SF Pro preferred; nothing bundled or downloaded (2026-11-26).
- **Pricing:** the code never invents a price, service or rate. The model may suggest a price; it is shown as a labelled suggestion at or above the floor and becomes the target only by the owner's click (2026-11-26, revised 2026-11-27).
- **Toggle hotkey:** `Ctrl+K`, `⌘K` on macOS; no `Alt+Space` (2026-11-26).
- **Audio:** microphone only for now; system audio stays open and is not to be started (2026-11-26).
- **Meeting titles:** a timestamped title, with an optional field the user can edit (2026-11-26).
- **Button labels:** a literal `&` in a button or checkbox label is written `&&` (2026-11-26).
- **Screen awareness:** decided, off until switched on, and not to be implemented yet (2026-11-27).
- **Lint:** ruff's standard rules plus the security rules at 110 columns, no formatter, mypy standard on `core/` only (2026-11-28).
- **The wheel** never changes a dropdown in the tabs; **a tab always opens at its top** when opened with the mouse (2026-11-28).
- **Motion:** the app looks too static; it needs motion and UI animations that fit it (2026-11-28: "i need motion and animations like ui animations which fit our app cus it looks too static rn"). **How it is read:** short, quiet motion with a job (what changed, where it came from, that a press was felt), nothing that distracts in a call, every animation ending in today's layout, all of it off when the system asks for less motion, nothing bundled. Requested, not built: the steps are in `TODO_CHECKLIST.md` §1.9. After the survey of 2026-11-28 the reading has two corrections: a new cue is marked by a ring and its text is never faded, and a press is answered at once, not eased. The motion table is in the walkthrough ("Planned, not built: motion") and the measurements in `MOTION_SURVEY_2026-11-28.md`. Built since, as of 2026-11-29 (`alfred-try`): the switch that turns all motion off and follows the system's setting, a held button that looks held, and the pill answering the pointer; the animations themselves (steps 6 to 12) are not built. As of 2026-11-29 (`alfred-edit`): the pill is no longer left lit when the panel closes under the pointer, and the bounce's overshoot is in the motion table; steps 6 to 12 are still not built. As of 2026-11-29 (`alfred-v2-alt`): the first animation is built: a tab switched in the open panel arrives under a veil that clears in 200 ms (step 6c; steps 6d and 6e, its remaining tests, are open). It has not been seen on a real display. Steps 7 to 12 are not built. As of 2026-11-29 (`alfred-v2-dev`): the veil is hidden whenever its fade is stopped, also under a window that ends, and when the system asks for less motion whatever is moving is put at its end at once; the tests of step 6 are in but for four small ones (steps 6e-v, 6b-i, 6e-iv, 6b-iii) and one decision of the lead's (6e-vi). Still not seen on a real display; steps 7 to 12 are still not built. As of 2026-11-29 (`alfred-v2-main`): the backward case has its test (6e-v), and the test of 6b-i found a fault, a parent resized while hidden comes back under a veil of its old size; the one-line cure is decided and not built (step 6b-iv). Later the same day: that cure is built and the test of a parent deleted during a lift is in (6e-iv); no fault is known in the motion code, one small test (6b-iii) and the lead's decision (6e-vi) are open, steps 7 to 12 are still not built. Later again: 6b-iii is done, and step 7 (the tab marker) is cut in seven; its first piece, the marker widget, is built and used nowhere (7a), so nothing new is seen yet. As of 2026-11-30 (the wrap-up of `alfred-v2-main`): the marker has all its own tests (7a-ii) and its colour is in the theme as numbers (7b); the rule that hides the tab's own fill while the marker moves (7b-i) and the wiring (7c, the first that will be seen) are next; steps 8 to 12 are not built. As of 2026-11-30 (`alfred-v2-next`): that rule is in (7b-i) and the marker is wired (7c): on a tab switch in the open panel it slides from the old tab to the new one, the second animation that is built; for the time being the new tab shows its own fill at once, which step 7c-i cures. Not seen on a real display; steps 8 to 12 are not built. Later the same day: step 7c-i is built, so while the marker travels the checked tab has no fill of its own and gets it back at the end, and a press is still answered at once; five small proofs of step 7 are open (7a-iv, 7a-v, 7d, 7e, 7f). Still not seen on a real display; steps 8 to 12 are not built. Later again: the end of a slide is proven to be the stylesheet's own picture (7d), and a second switch in the middle of a slide goes on from where the marker is, with no jump (7e); the open proofs of step 7 are now 7a-iv, 7a-v, 7e-i, 7e-ii and 7f. As of 2026-11-30 (`alfred-v2-lab`): less motion asked in the middle of a slide is proven to put the marker at the new tab with the tab's fill back (7e-i), and a window deleted in the middle of a slide to raise nothing (7e-ii); the open proofs of step 7 are 7a-iv, 7a-v, 7e-iii and 7f. Still not seen on a real display; steps 8 to 12 are not built. Later the same day: a window that ends in the middle of a slide leaves no marker and no tab sliding, by each of the five ends (7e-iii), and the marker's round corners are proven (7a-iv); the open proofs of step 7 are 7a-v, 7a-vi and 7f. Later again: the marker takes no click even when raised over a sibling (7a-v) and its radius in the panel is the tab rule's (7a-vi); the one open proof of step 7 is 7f. As of the fourth round there: the probe of 7f found a fault, low: a tab switched while the panel is still opening, or a panel collapsed during a slide and opened again inside it, sends the marker to a place the tab is not at, for at most its 200 ms. The cure is decided and not built: the marker gives up when its bar is resized on its way (steps 7f-i to 7f-iii). As of 2026-11-30 (`alfred-v2-base`): that cure is built (7f-ii) and its first case, a tab switched while the panel opens, has its test (7f-i); the second case has its test still to come (7f-iv), and so has the marker alone (7f-iii). Still not seen on a real display; steps 8 to 12 are not built. Later the same day: both cases have their tests (7f-iv) and the marker alone its first (7f-iii); four small proofs of the cure are open (7f-v to 7f-viii) and one assert (7f-ix). Later again: a marker whose bar is only moved travels on (7f-v) and one whose bar is resized out of sight does not come back on its way (7f-vi); open are 7f-vii, 7f-viii, 7f-ix and 7f-x, all small. As of the fourth round there: the cure is proven to take no event from the bar (7f-vii), so every part of it is held by a test; two looks of the lead's are open in step 7 (7f-viii, 7f-ix), and steps 8 to 12 are not built.

The ten decisions of 2026-11-28 ("go with ur recommendations"). They were recorded in the `alfred-next` checkout, whose work is not in `main` yet, so they are repeated here from the lead's notes:

1. Default model `openai/gpt-oss-120b`.
2. Licence `GPL-3.0-only`.
3. The unmaintained `keyboard` package is replaced by the Windows `RegisterHotKey` call.
4. Screen-reader announcements are not a goal for now; the cheap parts (names, titles, focus) are done.
5. The notch does not take the keyboard when it opens.
6. The panel's shadow is shown.
7. Only the faintest text is lightened to a 4.5:1 contrast; borders stay the mockup's.
8. A new cue on a scrolled tab is shown by a mark, not by a jump.
9. The action row is pinned on a capped panel.
10. On a tall panel a tab is scrolled to the focused control; the two alternatives are left as they are.

Not decided: the rounding policy at 125% and 150% scaling (needs a real Windows display).

Decided in this checkout on 2026-11-28, by the lead's pick with the owner's go-ahead: a live call never starts without the whole context (an unreadable context file, or a context folder with no file at all, refuses the start with one line and exit code 2).
