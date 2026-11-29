# Motion survey (checklist §1.9, step 1)

Written by the frontend agent on 2026-11-28 as a scratch file (`.pytest_cache/motion/SURVEY.md`); copied here by the lead the same day, this paragraph alone changed, so that the measurements behind checklist §1.9 are kept with the project. No tracked file was edited for the survey. The lead reran `probe_fade_nested.py`, `probe_frame_cost.py` and `motion_pref.py` and looked at `frames/open_000.png`; the rest is the agent's. The scripts it names are in `.pytest_cache/motion/`, which git ignores.
Every claim is marked **run** (measured here, offscreen unless it says native; script named) or **read** (from the code, the Template or reasoning).
All timings are from Qt's offscreen raster backend on this Mac: they rank the cases, they are not what a real display takes.

## 0. Headlines

1. **`QGraphicsOpacityEffect` cannot be used anywhere inside the open panel.** (run, `probe_fade.py`, `probe_fade_nested.py`) The panel already carries a `QGraphicsDropShadowEffect`; an opacity effect nested inside it draws the tab page about 40 px right and 137 px down, over the toast and footer, as soon as anything under it changes. It does so in `grab()` and in the backing store alike, at opacity 1.0 as well as 0.5, with or without a resize. With the panel's shadow taken off, all 8 cases are pixel-equal. Removing the effect afterwards still leaves 21,782 stale pixels in the backing store. This is the `StatusDot` trap, worse.
2. **A painted veil does the same fade safely.** (run, `probe_fade.py`) A child widget that paints the panel's colour over the tab area at a falling alpha looks the same as the effect at 0.5, costs the same as any repaint (1.54 against 1.52 ms), lets clicks and the focus through, changes no layout, and once hidden the `grab()` is pixel-equal to today.
3. **The shadow makes every frame in the panel cost about ten times more.** (run, `probe_frame_cost.py`) One changed label: 1.61 ms with the shadow, 0.15 ms without; at 2x scale 3.92 against 0.17 ms. Short animations fit a 16.7 ms frame easily. A pulse that never stops (the header badge, step 8) would re-render and re-blur the whole panel 60 times a second for as long as the panel is open.
4. **Today's opening and closing have rough frames.** (run, `frames.py`, PNGs in `frames/`) The first frame of an opening is the whole panel squeezed into the 380x42 pill (`open_000.png`). A closing is the pill's content alone on a large black slab that shrinks (`close_020.png`). A toast is drawn at once over the bottom of the tab, covering the button that caused it until the panel has grown (`toast_show_000.png`).
5. **There is no pressed state and no focus mark on buttons at all.** (run, `inventory.py`) A held button and a button with the keyboard focus change 0 pixels. The pill changes 0 pixels under the pointer. Hover colours do show, also when the notch is not the active window (`probe_hover_inactive.py`).
6. **The Template moves less than its 40 `transition` classes suggest.** (read, `design/code.html` 900-1040) It shows and hides with `classList.add('hidden')`: opening, closing, tab switch, toast and details are instant there too. What it really animates is hover colours, the pill's hover, the details chevron, the concession bar's width and the pulse.
7. **The switch saves the suite about 1.2 s of 17, from three tests.** (run, `suite_timing.py`) Its real use for tests is that a grab never lands mid-fade. Twelve tests need an opening that is really running and must keep motion on.
8. **The system setting is readable and has a changed signal.** (run, `motion_pref.py`) `QGuiApplication.styleHints().accessibility().motionPreference()` and `motionPreferenceChanged` exist; both platforms report `NoPreference` here.

## 1. Inventory

"Animated today" is measured: after the trigger and one turn of the event loop, is a `QAbstractAnimation` under the window running, and do the pixels at once equal the pixels at the end (`inventory.py`, full table in `inventory.md`, 55 rows). Template lines are `design/code.html`.

| Change | Trigger | Today (run) | Where | Template (read) |
|---|---|---|---|---|
| Panel opens | click on the pill, `Ctrl+K`, `show_tab()` | geometry 350 ms `OutBack` (overshoot 0.1); `OutCubic` where the bounce would leave the screen. Content swapped at once | `ui/notch.py` `update_geometry`, `toggle_expand` | instant: `hidden` removed (954); `.island-transition` 0.38 s (65) has nothing to act on |
| Panel closes | Esc, close button, toggle | geometry 350 ms `OutCubic`; pill view shown at once in the big window | `collapse` | instant (944) |
| Tab switch | tab button, Open Matrix, Negotiate, Log Deal, Back | content and checked button at once; geometry 250 ms `OutCubic` | `ExpandedView.switch_tab`, `handle_tab_resize` | instant swap (913-917); buttons carry `transition-all` (132-143) |
| Toast shown, replaced, hidden | copy, save, errors; hidden after 3200 ms | label at once; geometry 250 ms. A second toast with the same text changes 0 pixels | `show_toast`, `hide_toast` | instant (1019-1023) though classed `transition-all duration-300` (80) |
| New cue, same length | advice | at once, no animation | `CopilotTab.set_cue` | static sample text |
| New cue or transcript, longer | advice, transcript | text at once; geometry 250 ms | `set_cue`, `set_transcript_text` | none |
| Leverage badge tone and text | advice | at once | `set_leverage` | none |
| AI suggestion appears or goes | advice | at once; geometry 250 ms (6 px) | `set_suggestion` | none |
| Show or hide details | link button | at once; geometry 250 ms | `toggle_why` | instant; chevron rotates 180° in 200 ms (196, 931) |
| Elapsed clock | every second | at once | `set_elapsed` | none |
| Session state, panel open (badge, status line, footer, button) | bridge | at once, all five states | `_show_session_state` | header dot `animate-pulse` (111) |
| Session state on the pill (dot colour, mode text) | bridge | at once | `CollapsedView.show_tone`, `show_mode` | none |
| Listening pulse on the pill's dot | state `listening` | opacity 1 to 0.5 and back, 2000 ms `SineCurve`, loop, only while the pill is on screen | `CollapsedView._sync_pulse` | `animate-pulse` (92) |
| Pointer over the pill | hover | 0 pixels change (cursor only) | none | border brightens, scale 1.02, 200 ms (90) |
| Pointer over a button, tab button, close button | hover | at once, 5 stylesheet rules | `ui/theme.py` 110-125 | colour over the default transition time (124, 186, 222, 226 ...) |
| Pointer over a lever's box, scroll handle | hover | at once, 2 rules | `ui/theme.py` 141, 146 | lever row border (303-325) |
| Button held down | press | 0 pixels change: no `:pressed` rule | none | none |
| Keyboard focus on a button | Tab | 0 pixels change: no `:focus` rule for buttons | none | none |
| Focus in a field or dropdown | Tab, click | border at once | `ui/theme.py` 130 | none |
| Lever ticked, target changed (figures, bar, warning) | checkbox, Use | at once | `NegotiationTab.recalculate` | bar width over 300 ms (286) |
| Service ticked (quote range) | checkbox, dropdowns | at once | `requote` | none |
| Deal saved | Save buttons | toast only | `save_deal` | toast |
| Mute, screen-share toggle | Privacy buttons | at once | `set_muted`, `toggle_screen_share` | CSS toggle, no transition |
| Screen changes | Qt screen signals | snap, by decision | `reposition` | none |

Template counts (run, by script): `transition*` classes on elements: toast 1, pill 1, island 19, page behind the island 19; total 40, plus the one `.island-transition` rule. `animate-pulse`: pill dot, header dot, and 2 in the page behind. The hover arrow (`group-hover:translate-x-0.5`, 808) is in the page behind, not in the notch. The default time and curve of a bare `transition` class come from Tailwind, loaded from a CDN (line 12): not verifiable offline.

## 2. Cost in Qt of each candidate

Frame costs, one frame, median (run, `probe_frame_cost.py`):

| Case | 1x, shadow on | 1x, shadow off | 2x, shadow on | 2x, shadow off |
|---|---|---|---|---|
| One label changes in the panel | 1.61 ms | 0.15 ms | 3.92 ms | 0.17 ms |
| Veil over the tab area repaints | 1.97 ms | 0.39 ms | 4.23 ms | 0.49 ms |
| Opening, one 16 ms step (worst) | 2.03 (4.26) ms | 0.80 (0.96) ms | 3.72 (9.35) ms | 0.84 (1.03) ms |
| Pill dot, collapsed | 0.01 ms | 0.01 ms | 0.03 ms | 0.03 ms |

| Candidate | How | Risk found | Size |
|---|---|---|---|
| Step 4, tab content fades in | A `Veil` child widget over the tab stack, `QVariantAnimation` on its alpha, hidden at the end | None found: clicks pass (run), focus stays (run), no layout touched, `grab()` equal when hidden (run). Backing store differs by at most 1/255 in 659 px until the next full repaint (run): call `update()` on the panel at the end | Veil about 25 lines, use about 10 |
| Step 4 with `QGraphicsOpacityEffect` | effect on the page, scroll area or stack | **Unusable**: content drawn displaced after any change (run, headline 1). Focus and scrolling under it are fine (run: Tab reached 6 of 6 controls, none out of view) | not to be built |
| True cross-fade of old and new tab | snapshot of the old tab painted by the veil | `QWidget.grab()` of the tab stack is 0.30 ms (run). Not needed: the veil alone reads as a fade | +10 lines |
| New: marker slides under the tab buttons | a painted child of the tab bar animated between button rects; the `:checked` background off while it moves | A painted rounded rect differs from the rule's by 1/255 in 3162 px (run): the marker must hand back to the rule at the end; then pixel-equal (run). Tab buttons are 129, 128, 129, 128 wide | about 40 lines and one stylesheet rule |
| New: opening and closing | the same veil over the arriving view | none beyond the veil's | about 15 lines |
| Step 5, pressed | a `:pressed` stylesheet rule, instant | none: it draws (run, 6704 px on Save Deal), sizes unchanged | 2 to 3 rules |
| Step 5, pill hover | `enterEvent`/`leaveEvent` setting a property the stylesheet selects on | A plain `#IslandCollapsed:hover` rule drew nothing, with and without `WA_Hover` (run). The property route is how `tone` works today (read) | about 10 lines and one rule |
| Step 5, hover colours eased | on hover-enter, the button's own stylesheet rewritten per frame, cleared at the end | Works: 1.69 ms a frame, 2 layout requests a frame but nothing moves, end pixel-equal to today's `:hover` (run, `probe_hover_ease.py`). Needs each variant's two colours in code, and must stop when the button is checked or disabled mid-way (read). The change is white at 0.06 to white at 0.10: hard to see | about 60 lines |
| Step 5, hover as a painted wash | subclass paints over itself | no layout requests, but the end differs from today's rule in 6723 px (run) | about 40 lines, not advised |
| Step 6, toast eases in and out | veil over the toast lifts; on hide the veil closes, then today's hide | The toast covers the pressed button for the first frames on a panel that fits (run, frame) whatever the fade does. A repeated toast needs its own sign | about 20 lines |
| Step 7, new cue | a painted ring on the cue card that decays; text drawn at once | none beyond the veil's. Fading the text itself would delay reading it | about 30 lines |
| Step 8, dot colour eases | `QVariantAnimation` on a colour in `StatusDot`, which paints itself | none: 0.01 ms a frame on the pill (run) | about 15 lines |
| Step 8, header badge pulses | the badge is one `QLabel` with the text `● Listening` (run): the dot is a character. Needs a `StatusDot` beside the text, or a widget that paints both | 13 test lines in 5 files pin the `● ` text (run, grep). Cost is headline 3: about 1.6 ms a frame at 1x, 3.9 ms at 2x, for as long as the panel is open | about 40 lines, and a decision on cost |
| Step 9, figures count | `QVariantAnimation` setting the text | The three large figures keep their width (73 px, Helvetica Neue) and the mono figure too (47 px, Menlo), but the concession label goes 14, 34, 47 px and pushes "Conceded" along (run, `probe_misc.py`). Digits in motion are harder to read | about 30 lines, not advised |
| New: range bar eases | `QPropertyAnimation(bar, b"value")` | none: 6 even frames from 4500 to 2000, end pixel-equal (run) | about 10 lines |
| Enabler: paint the shadow instead of using an effect | pre-rendered shadow drawn by the window | Not probed. Would make every frame about ten times cheaper and lift the opacity-effect ban | 60 to 80 lines (read) |

## 3. Proposed motion table

Names and values:

| Name | Value | For |
|---|---|---|
| `QUICK` | 120 ms | feedback on something small: the dot's colour |
| `STANDARD` | 200 ms | content arriving: veils, the tab marker, the range bar |
| `RESIZE` | 250 ms | the panel changing height (today) |
| `OPEN` | 350 ms | opening and closing (today) |
| `NOTICE` | 600 ms | a mark that something new is there, decaying |
| `PULSE` | 2000 ms | the listening pulse (today) |
| `SETTLE` | `OutCubic` | everything that arrives or settles (today's resize and close) |
| `BOUNCE` | `OutBack`, overshoot 0.1 | the opening only, where the screen has room (today) |
| `BREATHE` | `SineCurve` | the pulse (today) |

| # | Animation | Duration, easing | Job |
|---|---|---|---|
| 1 | Panel opens: its content arrives under a lifting veil, with today's growth | `STANDARD`, `SETTLE`; geometry `OPEN`, `BOUNCE` | hides the squeezed first frame; shows where the panel came from |
| 2 | Panel closes: the pill's content arrives under a lifting veil over the last part | `STANDARD`, `SETTLE`; geometry `OPEN`, `SETTLE` | hides the slab with stray pill text |
| 3 | Tab switch: the tab area's veil lifts | `STANDARD`, `SETTLE`; geometry `RESIZE` | what changed |
| 4 | Tab switch: the marker slides to the new tab button | `STANDARD`, `SETTLE` | where I was, where I am |
| 5 | Toast: its veil lifts; a repeated toast flashes its ring | `STANDARD`, `SETTLE`; ring `NOTICE` | something happened, also the second time |
| 6 | New cue: a ring on the cue card decays; the text is drawn at once | `NOTICE`, `SETTLE` | what changed, without costing the sentence |
| 7 | Pill dot: colour eases between states; the pulse starts after | `QUICK`, `SETTLE` | the state changed |
| 8 | Range bar: eases to its new value | `STANDARD`, `SETTLE` | how much headroom a lever cost |
| 9 | Pressed button, pointer over the pill | instant (stylesheet) | a press was felt; the pill can be clicked |
| 10 | Header badge pulses with the pill's dot | `PULSE`, `BREATHE` | listening now. Last, after a decision on its cost |

Not animated, and why:

- **Cue and transcript text:** read during the call; never dimmed, slid or delayed.
- **Figures' digits:** the concession label moves its neighbour, and moving digits are hard to read; the bar carries the change.
- **Hover colours:** a 4-point alpha change over 150 ms is not seen; it costs the most code of any candidate.
- **Scroll position and screen changes:** standing decisions (a tab opens at its top; a screen change snaps).
- **Details chevron, pill scale:** the chevron is a text glyph and the pill is a fixed-size window.
- **Dropdown lists, tooltips:** left to Qt and the platform.

## 4. The switch

- **Where (read):** a new `ui/motion.py` holding the names above and one function, `enabled()`. It returns the override if one is set, else whether the system preference is not `ReducedMotion`.
- **How animations ask (read):** one helper, `motion.start(animation)`. With motion on it starts the animation. With motion off it applies the end value and starts nothing; a loop is not started and its rest value is set. Today's three animations go through it: `update_geometry`, and `_sync_pulse` for the dot.
- **How tests turn it off (read):** `motion.set_enabled(False)` from an autouse fixture in `tests/conftest.py`, and a `motion_on` fixture for the tests that test motion.
- **Which tests need motion on (run, `suite_timing.py nomotion`):** 12 fail when every non-looping animation jumps to its end: 2 in `test_panel_fits_screen.py`, 6 in `test_screen_changes.py`, 4 in `test_tab_opens_at_focus.py`. The 11 pulse tests were not run with the pulse off.
- **The system's setting (run, `motion_pref.py`):** `QAccessibilityHints` is in `QtGui`; `styleHints().accessibility()` has `motionPreference()` (values `NoPreference`, `ReducedMotion`) and the signal `motionPreferenceChanged`, which connects. Offscreen: `NoPreference`. Native plugin, no window, 0 screens: `NoPreference`.
- **A change while running (read):** `motionPreferenceChanged` connected to a slot that stops the pulse and plays out anything running.
- **Not measured:** whether the native plugin reports `ReducedMotion` when the Mac's setting is on (it cannot be changed from inside the repo), and anything on Windows.

## 5. What tests wait for animations today

(run, `suite_timing.py`, both modes; 1281 tests)

- **Animations started in one suite run:** 1327: 667 of 350 ms, 107 of 250 ms, 553 pulse loops.
- **Time:** the test bodies sum to 8.92 s today and 7.75 s with every non-looping animation jumping to its end: about 1.2 s saved.
- **Where it goes:** three tests wait in real time: `test_target_guard.py::test_the_panel_is_sized_for_the_row_with_and_without_the_button` (0.43 s), `test_notch_ui.py::test_expanded_window_is_larger_than_the_pill` (0.40 s), `test_notch_ui.py::test_window_grows_when_the_content_does` (0.39 s). Every other test plays the animation out with `setCurrentTime(duration)`.
- **That helper only knows `window.anim`:** a new animation is not played out by any `settle()` in the tests. Without the switch, every pixel check after a tab switch would land mid-fade.
- **Held windows and teardown:** 131 tests end their body with an animation still running (49 an opening or closing, 88 the pulse). After teardown, 0 of 1281 have one running: pytest-qt closes the held window and `closeEvent` calls `shutdown()`, which stops `anim` and the pulse. So the switch need not stop animations at teardown, as long as every new animation is stopped in `shutdown()`.

## 6. Order, and the test written first

| # | Step | Test first |
|---|---|---|
| 1 | §1.9 step 2: `ui/motion.py`, names and switch; today's three animations use it | Motion off: `toggle_expand()` leaves the window at its end rectangle with nothing running, and the dot is steady while listening. The names pin 350/`OutBack`, 250/`OutCubic`, 2000/`SineCurve` |
| 2 | §1.9 step 3: follows the system | A patched hint that reports `ReducedMotion` turns `enabled()` off; emitting the changed signal stops a running pulse |
| 3 | New: after a window is closed nothing under it is running | Generic: no `QAbstractAnimation` under a closed window is `Running`; it guards every later step |
| 4 | Step 5, split: pressed rule and pill hover, instant | A held button's pixels differ from the hovered ones; the pill's border differs under the pointer; sizes unchanged |
| 5 | Step 4: the veil, on a tab switch | Mid-way the tab area differs from the end; at the end the grab equals motion-off; Tab walk and click-through on a capped panel unchanged |
| 6 | New: the tab marker | Mid-way the marker lies between the two buttons; at the end the grab equals motion-off |
| 7 | New: opening and closing under the veil | The first frame of an opening shows no squeezed content; the end equals motion-off |
| 8 | Step 6: toast, with the repeated-toast ring | A second toast with the same text changes pixels; the focus-in-view rule holds at each sampled frame |
| 9 | Step 7, re-read: cue ring, text at once | The cue's text is at full colour in the first frame; the ring is gone at the end |
| 10 | Step 8a: dot colour; step 9 replaced: range bar | The dot's colour mid-way lies between the two tones; the bar's value mid-way lies between old and new |
| 11 | Step 8b: header badge pulse | After the cost decision |
| 12 | Step 10: by eye on a real display | waits |

Drop: easing of hover colours, counting figures. Split: step 5 (pressed and pill hover now, easing dropped), step 8 (dot colour now, badge last). Merge: nothing.

## 7. Where the lead's reading is thin

- **"A new cue fades in" (step 7):** it conflicts with "text being read is never moved" and with "immediate". A mark around the text does the job and costs no reading time.
- **"Hover and pressed ease in" (step 5):** a press must answer at once, and today nothing answers at all. The gap is the missing state, not the missing easing.
- **"Nothing loops except the listening pulse":** the header badge is the same pulse in a second place, but there it is not cheap (headline 3).
- **"Ends in exactly today's layout":** every row of the table does. Rows 1 and 2 change frames in flight only.

## 8. Not measured

- Anything on a real display: smoothness, whether 200 ms reads as quiet or as slow, the real frame cost.
- Windows.
- The native plugin with the Mac's reduce-motion setting on.
- The Template's default transition time and curve (Tailwind, from a CDN).
- The 11 pulse tests with the pulse off.
- A painted shadow in place of the effect.
- Figures counting under the trial fonts (system font digits may not be tabular).

## 9. Found, not built

- A button held down, and a button with the keyboard focus, look exactly like one at rest.
- A toast covers the button that caused it for the first frames on a panel that fits.
- A second toast with the same text gives no sign.
- The first frame of an opening is the panel squeezed into the pill's size.
- Offscreen, `QTest.mouseMove` on a `QWindow` leaves hover stuck, and only the first window made tracks the pointer; the probes use the `QWidget` form in one window.
- Assigning `__class__` on a PyQt widget ends the process with exit 139 (my probe's mistake, fixed).

## 10. Scripts

All in `.pytest_cache/motion/`, run from the repo root, each with `perl -e 'alarm 200; exec @ARGV' .venv/bin/python -B <script>`.

| Script | What it answers | Output |
|---|---|---|
| `inventory.py` | item 1 | `inventory.md` |
| `frames.py` | today's animations in flight | `frames/*.png` |
| `probe_fade.py` | opacity effect against a veil | printed |
| `probe_fade_nested.py` | why the effect fails: the panel's shadow | printed |
| `probe_frame_cost.py` (also with `QT_SCALE_FACTOR=2`) | frame costs, shadow on and off | printed |
| `probe_hover_ease.py` | three ways to ease hover | printed |
| `probe_hover_inactive.py` | hover in a window that is not active | printed |
| `probe_misc.py` | pressed rule, pill hover, marker, figures, bar, dot, badge | printed |
| `motion_pref.py` (with `QT_QPA_PLATFORM=offscreen`, or `cocoa` plus `QT_MAC_DISABLE_FOREGROUND_APPLICATION_TRANSFORM=1`) | item 4 | printed |
| `suite_timing.py` and `suite_timing.py nomotion` | item 5 | `suite_today.json`, `suite_nomotion.json` |
| `harness.py` | shared set-up, imported by the probes | |
