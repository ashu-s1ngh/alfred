"""ALFRED notch: a collapsed pill that expands into the four-tab sales copilot panel."""

import logging
import signal
import sys
from pathlib import Path

if __package__ in (None, ""):  # run as `python ui/notch.py`
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PyQt6.QtCore import QAbstractAnimation, QEvent, QPropertyAnimation, QRect, Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QColor, QCursor, QFont, QKeySequence, QShortcut
from PyQt6.QtWidgets import (
    QWIDGETSIZE_MAX, QApplication, QButtonGroup, QFrame, QGraphicsDropShadowEffect, QHBoxLayout,
    QStackedWidget, QVBoxLayout, QWidget,
)

from core import quoter
from core.config import default_context_dir
from core.llm import context_problem
from ui import motion, theme
from ui.bridge import SessionBridge
from ui.formatting import money, money_short
from ui.tabs import CopilotTab, DealsTab, NegotiationTab, PrivacyTab
from ui.widgets import StatusDot, TabMarker, Veil, button, label, natural_height, row, scrolling

log = logging.getLogger(__name__)

TAB_COPILOT, TAB_NEGOTIATION, TAB_DEALS, TAB_PRIVACY = 0, 1, 2, 3
TAB_TITLES = ("Live copilot", "Negotiation •", "Deals CRM", "Privacy")

# Content sizes; SHADOW_PAD is added on every side for the drop shadow.
# The expanded height is only a fallback: the real one comes from the current tab's layout.
BASE_SIZES = {"collapsed": (380, 42), "expanded": (560, 580)}
SHADOW_PAD = 20
TOP_OFFSET = 5
TOAST_MS = 3200
TOAST_ERROR_CHARS = 160
SIGNAL_POLL_MS = 200
TOGGLE_HOTKEY = "ctrl+k"  # system-wide, in the `keyboard` library's spelling (Windows only)
# In-window toggle. Qt maps Ctrl to the Command key on macOS, so this one sequence is ⌘K there.
TOGGLE_SHORTCUT = "Ctrl+K"
RUNNING_STATES = ("listening", "muted", "error")  # session states in which a meeting is under way

DEMO_TITLE = "Acme · SaaS discovery & MVP negotiation"
LIVE_CUE = "Cues appear here once the conversation starts."
LIVE_LEVERAGE = ("Pending", "No leverage signal yet.")
LIVE_TRANSCRIPT = "Waiting for the conversation to start."

# session state -> (header badge, colour tone, copilot status line, footer line)
STATE_VIEWS = {
    "listening": ("● Listening", "emerald", "Listening to client discussion", "● Mic: On"),
    "muted": ("● Muted", "amber", "Listening is muted", "● Mic: Muted"),
    "idle": ("● Idle", "neutral", "Not listening", "● Mic: Off"),
    # Nothing more is stored; the device is released and the meeting closed off the GUI thread.
    "stopping": ("● Stopping", "neutral", "Ending the meeting…", "● Mic: Stopping"),
    "stopped": ("● Stopped", "neutral", "Meeting ended", "● Mic: Off"),
    "error": ("● Error", "red", "Audio or model error", "● Mic: Error"),
    # No session attached: the mockup's sample content is shown and nothing is captured.
    "demo": ("● Demo", "neutral", "Sample content · not listening", "● Mic: Off"),
}

# A call that failed during a meeting: the microphone is still on, so the state returns to
# "listening" at once. The pill and the status line keep showing the failure until a call works.
CALL_FAILED_PILL = ("Error", "red")
CALL_FAILED_STATUS = "Listening, but the last call failed"

# Collapsed pill mode text; idle, stopped and unknown states show the product mode.
PILL_MODE = "Live Copilot"
PILL_MODES = {"listening": "Listening", "muted": "Muted", "stopping": "Stopping", "error": "Error",
              "demo": "Demo"}

# The pill's dot fades to PULSE_MIN_OPACITY and back once per PULSE_MS, the Template's `animate-pulse`.
# It moves only while audio is being captured, so a moving dot always means "listening now".
PULSE_STATES = ("listening",)
PULSE_MS = motion.PULSE
PULSE_MIN_OPACITY = 0.5


class NotchWindow(QWidget):
    deal_saved = pyqtSignal(int)
    quote_changed = pyqtSignal(int, int)
    trigger_collapse = pyqtSignal()
    trigger_toggle = pyqtSignal()

    def __init__(self, store=None, session=None, settings=None, hotkeys=None):
        super().__init__()
        self.store = store
        self.session = session
        self.settings = settings
        self.hotkeys = hotkeys
        self.bridge = None
        self.current_state = "collapsed"
        self._capture_hidden = False
        self._shown_once = False
        self._shut_down = False
        self._call_failed = False
        self._saved_deal = None  # the form and meeting of the last deal written, to save it once

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
                            | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_MacAlwaysShowToolWindow)
        self.setStyleSheet(theme.GLOBAL_STYLE)

        self.stack = QStackedWidget(self)
        self.view_collapsed = CollapsedView()
        self.view_expanded = ExpandedView()
        self.stack.addWidget(self.view_collapsed)
        self.stack.addWidget(self.view_expanded)
        self.copilot = self.view_expanded.copilot_tab
        self.negotiation = self.view_expanded.negotiation_tab
        self.deals = self.view_expanded.deals_tab
        self.privacy = self.view_expanded.privacy_tab

        self.anim = QPropertyAnimation(self, b"geometry", self)
        self.clock = QTimer(self)
        self.clock.setInterval(1000)
        self.clock.timeout.connect(self._show_elapsed)
        self.toast_timer = QTimer(self)
        self.toast_timer.setSingleShot(True)
        self.toast_timer.setInterval(TOAST_MS)
        self.toast_timer.timeout.connect(self.hide_toast)

        self._connect_views()
        self._connect_keys()
        self.view_expanded.show_db_state(store is not None)
        self.deals.set_value(self.negotiation.negotiation.current)
        if settings is not None:
            sample, from_variable = settings.context_is_sample, settings.context_dir_from_variable
            try:  # asked for only where it is shown: the place for the real file, which a start would read
                real_folder = default_context_dir() if sample and not from_variable else None
            except RuntimeError:  # no home folder: both paths came from variables, and the app runs
                real_folder = None
            self.privacy.show_context(settings.context_dir, sample, from_variable, real_folder,
                                      context_problem(settings.context_dir))
        if session is not None:
            self._attach_session()
        else:
            self._show_session_state("demo")
        if hotkeys is not None and hotkeys.register(TOGGLE_HOTKEY, self.trigger_toggle.emit):
            # The system-wide hotkey also fires while the notch is active; two toggles would cancel out.
            self.shortcut_toggle.setEnabled(False)
        self._watch_screens()
        motion.on_change(self._on_motion_change)
        self.update_geometry("collapsed", first=True)

    # ---- wiring

    def _connect_views(self):
        view = self.view_expanded
        self.trigger_collapse.connect(self.collapse)
        self.trigger_toggle.connect(self.toggle_from_keyboard)
        view.request_resize.connect(self.handle_tab_resize)
        view.close_btn.clicked.connect(self.collapse)
        self.copilot.open_matrix_btn.clicked.connect(self.open_negotiation)
        self.copilot.estimate_btn.clicked.connect(self.open_negotiation)
        self.copilot.save_deal_btn.clicked.connect(self.save_deal)
        self.copilot.listen_btn.clicked.connect(self.toggle_listening)
        self.copilot.use_suggestion_btn.clicked.connect(self.use_suggested_target)
        self.negotiation.quote_changed.connect(self.quote_changed)
        self.negotiation.negotiation_changed.connect(self._show_negotiated_value)
        self.negotiation.log_deal_btn.clicked.connect(self.log_deal_from_quote)
        self.negotiation.copy_quote_btn.clicked.connect(self.copy_quote_summary)
        self.deals.commit_btn.clicked.connect(self.save_deal)
        self.privacy.share_toggle.toggled.connect(self.toggle_screen_share)
        self.privacy.mute_btn.toggled.connect(self.set_muted)
        self.privacy.back_btn.clicked.connect(self.back_to_meeting)
        for opener in (self.copilot.open_matrix_btn, self.copilot.estimate_btn, self.negotiation.log_deal_btn,
                       self.privacy.back_btn, *view.tab_buttons):
            opener.installEventFilter(self)

    def _connect_keys(self):
        self.shortcut_esc = QShortcut(QKeySequence(Qt.Key.Key_Escape), self)
        self.shortcut_esc.activated.connect(self.collapse)
        self.shortcut_copy = [QShortcut(QKeySequence(key), self) for key in (Qt.Key.Key_Return, Qt.Key.Key_Enter)]
        for shortcut in self.shortcut_copy:
            shortcut.activated.connect(self.copy_cue)
        self.shortcut_toggle = QShortcut(QKeySequence(TOGGLE_SHORTCUT), self)
        self.shortcut_toggle.setAutoRepeat(False)  # holding the keys must not flap the notch
        self.shortcut_toggle.activated.connect(self.toggle_from_keyboard)
        native = self.shortcut_toggle.key().toString(QKeySequence.SequenceFormat.NativeText)
        self.view_collapsed.setToolTip(f"Expand ({native})")

    def _attach_session(self):
        session = self.session
        self.bridge = SessionBridge(session, self)
        self.bridge.transcript.connect(self.set_transcript)
        self.bridge.advice.connect(self.apply_advice)
        self.bridge.state.connect(self._show_session_state)
        self.bridge.error.connect(self._show_session_error)
        # Not on a transcript or advice: a line is shown even when storing it failed.
        self.bridge.recovered.connect(self._call_worked)

        title = getattr(session, "title", "")
        if title:
            self.view_expanded.subtitle.setText(title)
            self.deals.name_input.setText(title)
        self.deals.action_input.clear()
        self._clear_live_view()
        self._show_session_state(getattr(session, "state", "idle"))
        self._show_elapsed()
        self.clock.start()

    # ---- window geometry

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.stack.setGeometry(SHADOW_PAD, SHADOW_PAD, self.width() - 2 * SHADOW_PAD, self.height() - 2 * SHADOW_PAD)

    def moveEvent(self, event):
        super().moveEvent(event)
        # A window that moves and keeps its size (the screen changes under the closed pill) sends the
        # pill no resize and no enter or leave: the pill would stay as it was until the pointer moves.
        # Behind the open panel the pill is at rest and stays so.
        # A minimised window's pill counts as visible, and nothing is seen: that window does not ask.
        if self.view_collapsed.isVisible() and not self.isMinimized():
            self.view_collapsed.sync_hover()

    def event(self, event):
        handled = super().event(event)
        # A window shown again with the cursor resting on the pill sends it no enter. Asked here, not in
        # the pill's showEvent: a window moved while hidden is at its new place only once it is shown.
        # A window restored from minimised gets a Show from the system and no ShowToParent.
        if (event.type() in (QEvent.Type.ShowToParent, QEvent.Type.Show)
                and self.view_collapsed.isVisible()):
            self.view_collapsed.sync_hover()
        return handled

    def _target_rect(self, state, height=None) -> QRect:
        if state == "collapsed":
            width, height = BASE_SIZES["collapsed"]
        else:
            width = BASE_SIZES["expanded"][0]
            height = height or self.view_expanded.content_height()
        width += 2 * SHADOW_PAD
        height += 2 * SHADOW_PAD
        screen = QApplication.primaryScreen()
        if screen is None:  # no display: a headless session, or every monitor unplugged
            return QRect(self.x(), self.y(), width, height)
        area = screen.availableGeometry()
        # Stop at the bottom of the screen. The layout takes the shortfall out of the tab area alone,
        # so the header, the buttons, the toast and the footer stay in view.
        height = max(min(height, area.height() - TOP_OFFSET), BASE_SIZES["collapsed"][1] + 2 * SHADOW_PAD)
        return QRect(area.x() + (area.width() - width) // 2, area.y() + TOP_OFFSET, width, height)

    def _fit_view(self, target: QRect) -> None:
        if self.current_state == "expanded":
            self.view_expanded.set_scrollable(
                target.height() - 2 * SHADOW_PAD < self.view_expanded.content_height())

    def update_geometry(self, state, custom_height=None, first=False):
        self.current_state = state
        target = self._target_rect(state, custom_height)
        self._fit_view(target)
        if first:
            self.setGeometry(target)
            return
        running = self.anim.state() == QPropertyAnimation.State.Running
        if target == (self.anim.endValue() if running else self.geometry()):
            return
        self.anim.stop()
        opening = state == "expanded" and not custom_height
        # The bounce carries the window past its end size. It is kept only where that stays on the
        # screen: a capped panel, or one that nearly fills the screen, would dip below the bottom.
        room = self._target_rect(state, height=QWIDGETSIZE_MAX).bottom() - target.bottom()
        bounce = opening and (target.height() - self.height()) * motion.OVERSHOOT <= room
        self.anim.setDuration(motion.RESIZE if custom_height else motion.OPEN)
        self.anim.setEasingCurve(motion.BOUNCE if bounce else motion.SETTLE)
        self.anim.setStartValue(self.geometry())
        self.anim.setEndValue(target)
        motion.start(self.anim)  # with motion off the window is at `target` now

    def reposition(self) -> None:
        """Snap to where the current primary screen puts the notch; a screen change is not a gesture to animate.

        A shorter screen takes its room from the open tab, as a toast does and through no act of the
        user: the control with the focus is kept in view, unless it was out of view already."""
        if self._shut_down:
            return
        self._play_out()  # first: an opening from the keyboard has put the tab right for the size it ends at
        in_view = self._focus_in_view()
        target = self._target_rect(self.current_state)
        self._fit_view(target)
        if target != self.geometry():
            self.setGeometry(target)
            if in_view:
                self._scroll_to_focus()

    def _play_out(self) -> None:
        """Put a window animation that is running at its end: the window is at its target, nothing runs."""
        if self.anim.state() == QPropertyAnimation.State.Running:
            self.anim.setCurrentTime(self.anim.duration())

    def _on_motion_change(self) -> None:
        """The system's reduce-motion setting changed while the app runs; no restart is needed."""
        if not motion.enabled():
            # Every one under the window that has an end, found and not named, as at shutdown().
            for animation in self.findChildren(QAbstractAnimation):
                if animation.state() != QAbstractAnimation.State.Stopped and animation.totalDuration() >= 0:
                    forward = animation.direction() == QAbstractAnimation.Direction.Forward
                    animation.setCurrentTime(animation.totalDuration() if forward else 0)
        self.view_collapsed._sync_pulse()  # steady with motion off; running again where it would run

    def _focus_in_view(self) -> bool:
        control = self.focusWidget()
        return control is not None and control.visibleRegion().boundingRect() == control.rect()

    def _watch_screens(self):
        # Every screen is watched and every signal recomputes from the current primary, so there is no
        # "my screen" to track and nothing to disconnect from a QScreen that Qt has already deleted.
        app = QApplication.instance()
        app.primaryScreenChanged.connect(self._on_screen_change)
        app.screenRemoved.connect(self._on_screen_change)
        app.screenAdded.connect(self._on_screen_added)
        for screen in app.screens():
            self._watch_screen(screen)

    def _watch_screen(self, screen):
        screen.availableGeometryChanged.connect(self._on_screen_change)

    def _on_screen_added(self, screen):
        self._watch_screen(screen)
        self.reposition()

    def _on_screen_change(self, *_):
        self.reposition()

    def _unwatch_screens(self):
        # The QApplication outlives the window, so its connections would otherwise pile up.
        app = QApplication.instance()
        if app is None:
            return
        signals = [(app.primaryScreenChanged, self._on_screen_change), (app.screenRemoved, self._on_screen_change),
                   (app.screenAdded, self._on_screen_added)]
        signals += [(screen.availableGeometryChanged, self._on_screen_change) for screen in app.screens()]
        for sig, slot in signals:
            try:
                sig.disconnect(slot)
            except (TypeError, RuntimeError):  # not connected, or the C++ object is already gone
                pass

    def handle_tab_resize(self, new_height):
        if self.current_state == "expanded":
            self.update_geometry("expanded", custom_height=new_height)

    def toggle_expand(self):
        if self.current_state == "collapsed":
            self.view_expanded.scroll_to_top()
            self.stack.setCurrentWidget(self.view_expanded)
            self.update_geometry("expanded")
            self.view_expanded.open_veil.lift()
        else:
            self.collapse()

    def toggle_from_keyboard(self):
        """The toggle shortcut of the window, or the system-wide hotkey that replaces it."""
        self.toggle_expand()
        # Opening gives the focus back to the control that had it, which may lie below the part in
        # view, and the place holds while the tab grows to it. A click on the pill is not looking for
        # the focus, and nobody types into a window that is not the active one; collapsing leaves the
        # focus on the pill, where there is nothing to scroll to.
        if self.isActiveWindow():
            self._scroll_to_focus()

    def _scroll_to_focus(self) -> None:
        """`scroll_to_focus()` in a panel given for the moment the size the window is on its way to, so
        that the place is right at once and nothing moves when the window gets there."""
        view, end = self.view_expanded, self._target_rect(self.current_state)
        now = view.size()
        view.resize(end.width() - 2 * SHADOW_PAD, end.height() - 2 * SHADOW_PAD)
        view.scroll_to_focus()
        view.resize(now)

    def collapse(self):
        if self.current_state == "collapsed":
            return
        self.stack.setCurrentWidget(self.view_collapsed)
        self.update_geometry("collapsed")

    def show_tab(self, index: int) -> None:
        self.view_expanded.switch_tab(index)
        if self.current_state == "collapsed":
            self.toggle_expand()

    def current_tab(self) -> int:
        return self.view_expanded.tab_stack.currentIndex()

    def open_negotiation(self):
        self.show_tab(TAB_NEGOTIATION)

    def back_to_meeting(self):
        self.show_tab(TAB_COPILOT)

    def log_deal_from_quote(self):
        self._record_quote()
        self.deals.set_value(self.negotiation.negotiation.current)
        self.show_tab(TAB_DEALS)

    def _record_quote(self):
        """Store the current Smart Quoter result. Called when the user acts on a quote, not on every change."""
        services = self.negotiation.selected_services()
        if self.store is None or not services:
            return
        lo, hi, _, _ = self.negotiation.quote
        try:
            self.store.log_quote(services, self.negotiation.timeline_combo.currentData(),
                                 self.negotiation.retainer_combo.currentData(), lo, hi,
                                 meeting_id=getattr(self.session, "meeting_id", None))
        except Exception:
            log.exception("Recording the quote failed")

    # ---- copilot content

    def set_cue(self, text: str, target: int | None = None) -> None:
        self.copilot.set_cue(text)
        if target is not None:
            self.copilot.set_target(target)
            self.view_collapsed.set_target(target)

    def set_transcript(self, speaker: str, text: str) -> None:
        self.copilot.set_transcript(speaker, text)

    def set_leverage(self, level: str, directive: str) -> None:
        self.copilot.set_leverage(level, directive)

    def set_rationale(self, lines, sources=()) -> None:
        self.copilot.set_rationale(lines, sources)

    def _clear_live_view(self) -> None:
        """Placeholders in place of the cue, target, leverage, rationale and transcript."""
        self.set_cue(LIVE_CUE, self.negotiation.negotiation.target)
        self.copilot.set_suggestion(None)
        self.set_leverage(*LIVE_LEVERAGE)
        self.set_rationale(())
        self.copilot.set_transcript_text(LIVE_TRANSCRIPT)

    def apply_advice(self, advice) -> None:
        # Model output is untrusted: what it reads is whatever is said on the call. Its price is
        # shown as a labelled suggestion and never replaces the target, which stays the matrix's.
        # One under the floor is refused and called out, since the cue beside it may lean on it.
        target, own = advice.target, self.negotiation.negotiation
        if target is not None and target < own.floor:
            log.warning("Ignored a suggested target of %s: below the agency floor of %s", target, own.floor)
            self.show_toast(f"Ignored a suggested target of {money(target)}: below the agency floor.")
            target = None
        self.copilot.set_suggestion(None if target == own.target else target)
        self.set_cue(advice.cue or self.copilot.cue_text.text())
        if advice.leverage or advice.directive:
            self.set_leverage(advice.leverage or self.copilot.leverage_badge.text(),
                              advice.directive or self.copilot.leverage_text.text())
        self.set_rationale(advice.rationale or advice.bullets, advice.sources)

    def use_suggested_target(self):
        """The owner accepts the model's price: the matrix, the quote and the deal value follow."""
        amount = self.copilot.suggested_amount
        if amount is None or amount < self.negotiation.negotiation.floor:
            return
        self.negotiation.set_target(amount)
        self.copilot.set_suggestion(None)
        self.set_cue(self.copilot.cue_text.text(), amount)
        self.show_toast(f"Target set to {money(amount)}")

    def copy_cue(self):
        if self.current_state == "expanded" and self.current_tab() != TAB_COPILOT:
            return
        QApplication.clipboard().setText(self.copilot.cue_text.text())
        self.show_toast("Cue copied to clipboard")

    def copy_quote_summary(self):
        self._record_quote()
        QApplication.clipboard().setText(self.negotiation.quote_summary())
        self.show_toast("Quote summary copied to clipboard")

    def _show_negotiated_value(self, negotiation):
        self.deals.set_value(negotiation.current)

    # ---- deals

    def save_deal(self):
        if self.store is None:
            self.show_toast("No database connected. Deal not saved.")
            return
        meeting_id = getattr(self.session, "meeting_id", None)
        try:
            deal = self.deals.read()
            if (deal, meeting_id) == self._saved_deal:  # every save is a new row: do not repeat it
                self.show_toast(f"Already saved · {deal['name']} · {money(deal['value'])}")
                return
            deal_id = self.store.save_deal(**deal, meeting_id=meeting_id)
        except ValueError as exc:
            self.show_toast(str(exc))
            return
        except Exception as exc:
            log.exception("Saving the deal failed")
            self.show_toast(f"Could not save the deal ({type(exc).__name__}).")
            return
        self._saved_deal = (deal, meeting_id)
        self.deal_saved.emit(int(deal_id))
        self.show_toast(f"Saved to Deals DB · {deal['name']} · {money(deal['value'])}")

    def _start_clean(self) -> None:
        """Nothing of the last client is carried into a new meeting: not the live view, not a
        target the owner applied or a lever ticked for them, not their quote, not the place a tab
        was scrolled to, and not their saved deal, which Save Deal would store again. A deal form that was edited since, or never
        saved, is the user's and stays."""
        try:
            saved = self._saved_deal is not None and self.deals.read() == self._saved_deal[0]
        except ValueError:
            saved = False
        value = self.deals.value_input.text()
        typed = value != money(self.negotiation.negotiation.current)  # else it only mirrors the matrix
        self.negotiation.clear_levers()  # this and the next line also rewrite the deal value
        self.negotiation.set_target(quoter.DEFAULT_TARGET)
        if saved:
            self.deals.reset(getattr(self.session, "title", ""), self.negotiation.negotiation.current)
        elif typed:
            self.deals.value_input.setText(value)
        self.negotiation.clear_quote()
        self._clear_live_view()
        self.view_expanded.scroll_to_top()

    def show_toast(self, message: str) -> None:
        # Where the panel cannot grow, the toast takes its room from the open tab. The control with
        # the focus, often the button that caused the toast, is kept in view, unless it was out of
        # view already: the user had scrolled away from it.
        in_view = self._focus_in_view()
        self.view_expanded.toast.setText(message)
        self.view_expanded.toast.show()
        self.view_expanded.refresh_size()
        if in_view:
            self._scroll_to_focus()
        if not self._shut_down:
            self.toast_timer.start()

    def hide_toast(self):
        self.view_expanded.toast.hide()
        self.view_expanded.refresh_size()

    # ---- session state, mute, privacy

    def _show_elapsed(self):
        self.copilot.set_elapsed(self.session.elapsed)

    def _show_session_state(self, state):
        badge, tone, status, footer = STATE_VIEWS.get(state, STATE_VIEWS["idle"])
        self.view_expanded.show_listening_state(badge, tone, footer)
        failing = self._call_failed and state == "listening"
        mode = PILL_MODES.get(state, PILL_MODE)
        if failing:
            (mode, tone), status = CALL_FAILED_PILL, CALL_FAILED_STATUS
        self.view_collapsed.show_tone(tone)
        self.view_collapsed.show_mode(mode)
        self.view_collapsed.set_pulsing(state in PULSE_STATES and not failing and not self._shut_down)
        self.copilot.set_status(status)
        self.copilot.show_listening(state in RUNNING_STATES, self.listening_available(),
                                    stopping=state == "stopping")
        # A session muted before Start Listening is still idle, but the button must show the mute.
        self.privacy.show_muted(state == "muted" or bool(getattr(self.session, "muted", False)))

    def _show_session_error(self, message):
        self.show_toast(f"Session error: {message[:TOAST_ERROR_CHARS]}")
        if self.is_listening():
            self._call_failed = True
            self._show_session_state(self.session.state)

    def _call_worked(self, *_):
        if self._call_failed:
            self._call_failed = False
            self._show_session_state(self.session.state)

    def listening_available(self) -> bool:
        return getattr(self.session, "audio", None) is not None

    def is_listening(self) -> bool:
        return getattr(self.session, "state", "idle") in RUNNING_STATES

    def toggle_listening(self):
        if self.is_listening():
            self.stop_listening()
        else:
            self.start_listening()

    def start_listening(self) -> bool:
        """Begin capture. This is the only place the app starts the session: never at launch."""
        if not self.listening_available():
            self.show_toast("Listening is not set up. Nothing is being captured.")
            return False
        if self.session.state == "stopping":
            self.show_toast("Still ending the last meeting. Try again in a moment.")
            return False
        # Before start(), so nothing from the last client is on screen under "Listening" and
        # nothing the new meeting says is wiped.
        self._start_clean()
        self._call_failed = False
        try:
            self.session.start()
        except Exception as exc:
            log.exception("Starting the session failed")
            self.show_toast(f"Could not start listening ({type(exc).__name__}).")
            return False
        if self.session.state == "error":  # the audio source failed to start: end the meeting again
            self.stop_listening()
            self.show_toast("Could not start the microphone. Nothing is being captured.")
            return False
        self._show_session_state(self.session.state)
        self._show_elapsed()
        return self.is_listening()

    def stop_listening(self) -> None:
        """End capture without blocking the window; "stopped" arrives through the bridge."""
        if self.session is None:
            return
        try:
            self.session.stop(wait=False)
        except Exception as exc:
            log.exception("Stopping the session failed")
            self.show_toast(f"Could not stop listening ({type(exc).__name__}).")
        self._show_session_state(self.session.state)
        self._show_elapsed()

    def set_muted(self, muted: bool) -> None:
        state = "muted" if muted else "demo"
        if self.session is not None:
            self._call_failed = False  # a failure before this click says nothing about what follows
            self.session.set_muted(bool(muted))
            state = getattr(self.session, "state", state)
        self._show_session_state(state)

    def toggle_screen_share(self, hidden: bool) -> bool:
        """Ask the OS to hide the window from screen capture; return whether it is really hidden now."""
        from core import platform_support

        hidden = bool(hidden)
        if platform_support.set_capture_excluded(int(self.winId()), hidden):
            self._capture_hidden = hidden
        if self._capture_hidden:
            state = "hidden"
        else:
            state = "unavailable" if hidden else "visible"
        self.privacy.show_share_state(state)
        self.view_expanded.show_share_state(self._capture_hidden)
        self.view_expanded.refresh_size()
        return self._capture_hidden

    # ---- lifecycle

    def showEvent(self, event):
        super().showEvent(event)
        if self._shown_once:
            return
        self._shown_once = True
        if getattr(self.settings, "hide_from_screen_share", False):
            self.toggle_screen_share(True)

    def mousePressEvent(self, event):
        # The pill leaves presses unhandled, so they arrive here; the shadow margin is not clickable.
        if self.current_state == "collapsed" and self.stack.geometry().contains(event.position().toPoint()):
            self.toggle_expand()
        else:
            super().mousePressEvent(event)

    def keyPressEvent(self, event):
        # Reached when the window is not the active one, so the QShortcuts did not fire.
        if event.key() == Qt.Key.Key_Escape:
            self.collapse()
        elif event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.copy_cue()
        elif (self.shortcut_toggle.isEnabled() and not event.isAutoRepeat()
              and QKeySequence(event.keyCombination()) == self.shortcut_toggle.key()):
            self.toggle_expand()
        else:
            super().keyPressEvent(event)

    def eventFilter(self, watched, event):
        # On the buttons that open a tab, the tab bar's too. A button does not say what pressed it, so
        # the release of the mouse is delivered from here: a tab opened with the mouse opens at its top
        # wherever the focus went, since nobody is looking for the focus then.
        if event.type() != QEvent.Type.MouseButtonRelease:
            return super().eventFilter(watched, event)
        watched.event(event)
        # A button accepts the release that clicks it and no other, but a disabled one is not asked. A
        # click on the open tab's own button counts: without the focus on it (a Mac) it would scroll too.
        if event.isAccepted() and watched.isEnabled():
            self.view_expanded.scroll_to_top()
        return True

    def focusNextPrevChild(self, forward):
        # Tab, Shift+Tab and an arrow key on a button all end here. Qt scrolls a tab to the control
        # that takes the focus only when the focus was already in that tab, not when it comes in from
        # the tab bar or the header.
        moved = super().focusNextPrevChild(forward)
        area = self.view_expanded.tab_stack.currentWidget()
        if moved and area.isAncestorOf(self.focusWidget()):
            area.ensureWidgetVisible(self.focusWidget())
        return moved

    def report_unhandled(self, exc_type, exc, traceback) -> None:
        """`sys.excepthook` while the app runs: log and tell the user instead of aborting."""
        log.error("Unhandled error in the notch", exc_info=(exc_type, exc, traceback))
        try:
            self.show_toast(f"Something went wrong ({exc_type.__name__}). ALFRED is still running.")
        except Exception:
            log.exception("Could not show the error")

    def shutdown(self) -> None:
        if self._shut_down:
            return
        self._shut_down = True
        self.clock.stop()
        self.toast_timer.stop()
        self._unwatch_screens()
        motion.off_change(self._on_motion_change)  # as the screens: the application outlives the window
        self.view_collapsed.set_pulsing(False)  # not wanted any more, and the dot is left at full opacity
        # Every animation under the window, found and not named: one added later needs no line here.
        for animation in self.findChildren(QAbstractAnimation):
            animation.stop()
        if self.bridge is not None:
            self.bridge.stop()
        if self.hotkeys is not None:
            self.hotkeys.unregister_all()

    def _end_capture(self) -> None:
        """Stop the session when the window goes away: nothing is left on screen to stop it with."""
        if self.session is None:
            return
        try:
            self.session.stop(wait=False)
        except Exception:
            log.exception("Stopping the session while closing the window failed")

    def closeEvent(self, event):
        try:
            self.shutdown()
            super().closeEvent(event)
        finally:
            # Whatever the clean-up above did, the window is going: release the microphone.
            self._end_capture()
            # A Tool window does not count for Qt's quit-on-last-window-closed, so the app would
            # stay alive with nothing on screen. Never refuse the close instead: that cancels quit().
            QApplication.quit()


class CollapsedView(QFrame):
    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setObjectName("IslandCollapsed")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.dot = StatusDot("emerald", name="PillDot")
        self.pulse = QPropertyAnimation(self.dot, b"opacity", self)
        self.pulse.setDuration(motion.PULSE)
        self.pulse.setStartValue(1.0)
        self.pulse.setEndValue(PULSE_MIN_OPACITY)
        self.pulse.setEasingCurve(motion.BREATHE)  # there and back within one loop: no jump at its seam
        self.pulse.setLoopCount(-1)
        self._pulsing = False
        self.target_badge = label(name="PillTarget", tone="emerald")
        self.set_target(quoter.DEFAULT_TARGET)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.sub_label = label(PILL_MODE, name="PillSub")
        for widget in (self.dot, label("ALFRED", name="PillTitle"), self.sub_label, self.target_badge):
            layout.addWidget(widget)
        layout.addStretch()

    def set_target(self, target: int):
        self.target_badge.setText(f"Target: {money_short(target)}")

    def show_tone(self, tone: str):
        self.dot.set_tone(tone)

    def show_mode(self, text: str):
        self.sub_label.setText(text)

    def set_pulsing(self, pulsing: bool):
        self._pulsing = pulsing
        self._sync_pulse()

    def _sync_pulse(self):
        # The animation timer runs only while the pill is on screen; behind the expanded panel
        # or in a hidden window it would wake the app 60 times a second to draw nothing.
        if self._pulsing and self.isVisible():
            motion.start(self.pulse)  # no effect on a pulse that is already running; steady with motion off
        else:
            self.pulse.stop()
            self.dot.opacity = 1.0

    def showEvent(self, event):
        super().showEvent(event)
        self._sync_pulse()

    def hideEvent(self, event):
        super().hideEvent(event)
        self._sync_pulse()
        # The panel opens over the pill at the click, and nothing says the pointer has left: a pill
        # shown again later would still be lit.
        theme.set_property(self, "hovered", False)

    def enterEvent(self, event):
        super().enterEvent(event)
        self.sync_hover()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        # A panel closed under the pointer shows the pill at the panel's size, and Qt says the pointer
        # is over it. The window then shrinks away from the pointer, and nothing says it has left.
        self.sync_hover()

    def sync_hover(self):
        """Lit only while the cursor is really over the pill. A state the stylesheet draws at once: not motion."""
        theme.set_property(self, "hovered", self.rect().contains(self.mapFromGlobal(QCursor.pos())))

    def leaveEvent(self, event):
        super().leaveEvent(event)
        theme.set_property(self, "hovered", False)


class ExpandedView(QFrame):
    request_resize = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setObjectName("IslandExpanded")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setColor(QColor(*theme.SHADOW))
        shadow.setOffset(0, 10)
        self.setGraphicsEffect(shadow)

        self.copilot_tab = CopilotTab()
        self.negotiation_tab = NegotiationTab()
        self.deals_tab = DealsTab()
        self.privacy_tab = PrivacyTab()
        self.tab_stack = QStackedWidget()
        for page in (self.copilot_tab, self.negotiation_tab, self.deals_tab, self.privacy_tab):
            self.tab_stack.addWidget(scrolling(page))
        self.tab_veil = Veil(self.tab_stack, QColor(*theme.PANEL_RGBA))  # a child, not a page
        self.copilot_tab.content_changed.connect(self.refresh_size)
        self.negotiation_tab.content_changed.connect(self.refresh_size)

        self.toast = label(name="ToastLabel", wrap=True)
        self.toast.hide()
        self.header = self.build_header()
        self.nav = self.build_tabs()
        self.footer = self.build_footer()

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        for widget in (self.header, self.nav, self.tab_stack, self.toast, self.footer):
            self.main_layout.addWidget(widget)
        self.open_veil = Veil(self, QColor(*theme.PANEL_RGBA), 24)  # 24: the panel rule's border-radius

    def build_header(self):
        header = QFrame()
        header.setObjectName("Header")
        glyph = label("A", name="Glyph")
        glyph.setFixedSize(24, 24)
        glyph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.listening_badge = label("● Listening", name="ListeningBadge", tone="emerald")
        self.db_badge = label(name="DbBadge", tone="neutral")
        self.subtitle = label(DEMO_TITLE, name="HeaderSub")
        self.close_btn = button("✕", "CloseBtn")
        self.close_btn.setFixedSize(24, 24)
        self.close_btn.setToolTip("Collapse (Esc)")

        text = QVBoxLayout()
        text.setSpacing(2)
        text.addLayout(row(label("ALFRED", name="HeaderTitle"), self.listening_badge, self.db_badge, None))
        text.addWidget(self.subtitle)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.addWidget(glyph)
        layout.addSpacing(8)
        layout.addLayout(text, 1)
        layout.addWidget(self.close_btn)
        return header

    def build_tabs(self):
        nav = QFrame()
        bar = QFrame()
        bar.setObjectName("TabBar")
        bar_layout = QHBoxLayout(bar)
        bar_layout.setContentsMargins(2, 2, 2, 2)
        bar_layout.setSpacing(2)

        self.tab_group = QButtonGroup(self)
        self.tab_buttons = []
        for index, title in enumerate(TAB_TITLES):
            tab = button(title, variant="tab", checkable=True)
            tab.setChecked(index == TAB_COPILOT)
            self.tab_group.addButton(tab, index)
            self.tab_buttons.append(tab)
            bar_layout.addWidget(tab)
        self.tab_group.idClicked.connect(self.switch_tab)
        self.tab_marker = TabMarker(bar, QColor(*theme.HOVER_RGBA), 6)  # 6: the tab rule's border-radius
        self.tab_marker.travel.stateChanged.connect(self._on_marker_travel)  # bound: it goes with the view

        layout = QHBoxLayout(nav)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.addWidget(bar)
        return nav

    def _on_marker_travel(self, state) -> None:
        """While the marker travels the checked tab paints no fill of its own: the marker is that fill."""
        travelling = state != QAbstractAnimation.State.Stopped
        for tab in self.tab_buttons:
            theme.set_property(tab, "sliding", travelling and tab.isChecked())

    def build_footer(self):
        footer = QFrame()
        footer.setObjectName("Footer")
        self.mic_label = label("● Mic + system: On", "status")
        self.mic_label.setProperty("signal", "emerald")
        self.share_label = label(role="muted")
        self.show_share_state(False)
        layout = QHBoxLayout(footer)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.setSpacing(8)
        for widget in (self.mic_label, label("•", "faint"), self.share_label):
            layout.addWidget(widget)
        layout.addStretch()
        layout.addWidget(label("Esc to collapse", "hint"))
        return footer

    def switch_tab(self, idx):
        shown = self.tab_stack.currentIndex()
        arrives = idx != shown and self.isVisible()
        self.tab_stack.setCurrentIndex(idx)
        self.tab_buttons[idx].setChecked(True)
        self.scroll_to_top()
        self.refresh_size()
        self.scroll_to_focus()
        if arrives:  # another tab in the open panel; an opening panel is not veiled
            self.tab_veil.lift()
            self.tab_marker.slide(  # a marker on its way goes on from where it is: no jump
                (self.tab_marker if self.tab_marker.isVisible() else self.tab_buttons[shown]).geometry(),
                self.tab_buttons[idx].geometry())

    def scroll_to_focus(self) -> None:
        """The open tab scrolled to the control with the keyboard focus, where Qt has just put the focus
        on one that may lie below the part in view: the stack moves the focus of a button that opened
        a tab to the control that had it there last, or to the first, and gives it back to the control
        that had it when the panel is opened again.

        ensureWidgetVisible() does nothing for a control in view, for one outside the tab and for none.
        A panel that fits is left alone: it is shorter than its tab only while it grows to it."""
        area = self.tab_stack.currentWidget()
        if area.verticalScrollBarPolicy() != Qt.ScrollBarPolicy.ScrollBarAlwaysOff:
            area.ensureWidgetVisible(self.window().focusWidget())

    def scroll_to_top(self) -> None:
        """A tab always opens at its top: when the panel opens, on a tab switch, in a new meeting.
        Start/Stop Listening and the cue are there. scroll_to_focus() may then take it lower."""
        for index in range(self.tab_stack.count()):
            self.tab_stack.widget(index).verticalScrollBar().setValue(0)

    def content_height(self) -> int:
        """Height the panel needs for its chrome plus the current tab only."""
        self.ensurePolished()
        margins = self.contentsMargins()
        width = BASE_SIZES["expanded"][0] - margins.left() - margins.right()
        parts = [self.header, self.nav, self.tab_stack.currentWidget().widget(), self.footer]
        if not self.toast.isHidden():
            parts.append(self.toast)
        return margins.top() + margins.bottom() + sum(natural_height(part, width) for part in parts)

    def refresh_size(self):
        self.request_resize.emit(self.content_height())

    def set_scrollable(self, capped: bool) -> None:
        """A scroll bar only when the panel ends at the screen's bottom with content left over.
        A panel that fits is also shorter than its content while it animates open, and shows none."""
        policy = Qt.ScrollBarPolicy.ScrollBarAsNeeded if capped else Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        for index in range(self.tab_stack.count()):
            self.tab_stack.widget(index).setVerticalScrollBarPolicy(policy)

    def show_db_state(self, connected: bool):
        self.db_badge.setText("Deals DB Connected" if connected else "Deals DB Offline")

    def show_listening_state(self, badge: str, tone: str, footer: str):
        self.listening_badge.setText(badge)
        theme.set_property(self.listening_badge, "tone", tone)
        self.mic_label.setText(footer)
        theme.set_property(self.mic_label, "signal", tone)

    def show_share_state(self, hidden: bool):
        self.share_label.setText("Hidden from screen shares" if hidden else "Visible in screen shares")


def run_app(store=None, session=None, settings=None, argv=None) -> int:
    from core.platform_support import HotkeyManager

    app = QApplication.instance() or QApplication(list(sys.argv if argv is None else argv))
    app.setFont(QFont("Inter", 10))
    notch = NotchWindow(store=store, session=session, settings=settings, hotkeys=HotkeyManager())
    app.aboutToQuit.connect(notch.shutdown)
    # Ctrl+C in the terminal: quit through Qt instead of raising KeyboardInterrupt inside a slot,
    # which PyQt6 turns into an abort that skips every clean-up.
    previous = signal.signal(signal.SIGINT, lambda *_: app.quit())
    # Python runs a signal handler only between bytecodes and Qt's event loop is C++, so without
    # a Python slot firing now and then, Ctrl+C would wait for the next event that reaches Python.
    wake = QTimer()
    wake.timeout.connect(lambda: None)
    wake.start(SIGNAL_POLL_MS)
    # Without a hook, PyQt6 aborts the process when an exception escapes a slot, which would skip
    # ending the meeting and closing the database.
    previous_hook, sys.excepthook = sys.excepthook, notch.report_unhandled
    notch.show()
    try:
        return app.exec()
    finally:
        wake.stop()
        sys.excepthook = previous_hook
        signal.signal(signal.SIGINT, previous if previous is not None else signal.SIG_DFL)
        notch.close()


if __name__ == "__main__":
    sys.exit(run_app())
