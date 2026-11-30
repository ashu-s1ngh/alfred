"""The four pages of the expanded notch. Pages own widgets and emit signals; NotchWindow wires them."""

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QCheckBox, QComboBox, QGridLayout, QLineEdit, QProgressBar, QVBoxLayout, QWidget

from core import quoter
from core.llm import CONTEXT_EMPTY, CONTEXT_MISSING, CONTEXT_UNREADABLE
from ui.formatting import clock, money, money_short, parse_money, wrappable
from ui.theme import set_property
from ui.widgets import ClickGuard, Dropdown, button, card, label, row, set_checked_silently

MAX_INPUT_CHARS = 120
MAX_TRANSCRIPT_CHARS = 600

DEMO_CUE = ("“A six-week MVP is completely achievable at $18,500. Let's confirm your core "
            "workflows and API integrations first before finalizing scoping.”")
DEMO_LEVERAGE = ("High Power", "Client has firm 6-week launch. Hold target price; trade scope if pushed.")
DEMO_TRANSCRIPT = ("Client", "Could you build the platform in six weeks? "
                             "And what kind of budget would we be looking at?")
DEMO_RATIONALE = ("Anchors client at $18,500 target while protecting agency $14,000 floor.",
                  "Confirm core workflows and existing API requirements before granting concessions.")
DEMO_DEAL_NAME = "Acme · SaaS MVP Build & Retainer"
DEMO_DEAL_ACTION = "Send SOW with $18.5k Anchor"
NO_RATIONALE = "No rationale yet."

PROBABILITIES = ((90, "90% - Verbal Commit"), (75, "75% - In Negotiation"),
                 (50, "50% - Discovery"), (25, "25% - Lead Qualified"))
DEFAULT_PROBABILITY = 75
STAGES = ("Negotiation / Scoping", "Proposal Sent", "Contract Out", "Closed Won")


def _page_layout(page, spacing=12) -> QVBoxLayout:
    layout = QVBoxLayout(page)
    layout.setContentsMargins(16, 8, 16, 16)
    layout.setSpacing(spacing)
    return layout


def _leverage_tone(level: str) -> str:
    level = level.lower()
    for word, tone in (("high", "emerald"), ("med", "amber"), ("low", "red")):
        if word in level:
            return tone
    return "neutral"


def _lever_effect(lever) -> str:
    if lever.arr:
        return f"+ {money(lever.arr)} ARR"
    return f"{'-' if lever.delta < 0 else '+'} {money(abs(lever.delta))}"


class CopilotTab(QWidget):
    content_changed = pyqtSignal()

    LISTEN_TEXT = {False: "Start Listening", True: "Stop Listening"}
    LISTEN_STOPPING = "Stopping…"
    LISTEN_CONSENT = ("Starts microphone capture. Audio, the transcript and your context files are sent "
                      "to Groq. Nothing is captured until you press this.")
    LISTEN_UNAVAILABLE = ("Listening needs GROQ_API_KEY and the optional groq and sounddevice packages. "
                          "Nothing is captured.")

    def __init__(self):
        super().__init__()
        layout = _page_layout(self, spacing=10)
        layout.addLayout(self._build_status_row())
        layout.addWidget(self._build_cue_card())
        layout.addWidget(self._build_leverage_card())
        layout.addWidget(self._build_why_card())
        layout.addWidget(self._build_transcript_card())
        layout.addLayout(self._build_actions())
        layout.addStretch()

    def _build_status_row(self):
        self.status_label = label("🎤 Listening to client discussion", "muted")
        self.timer_label = label("01:24 elapsed", name="TimerLabel")
        self.listen_btn = button(self.LISTEN_TEXT[False], "StartListeningBtn", "compact")
        ClickGuard(self.listen_btn)  # a double-click on Stop must not start a new meeting
        self.show_listening(False, False)
        return row(self.status_label, None, self.timer_label, self.listen_btn)

    def show_listening(self, running: bool, available: bool, stopping: bool = False):
        """`running`: capture is on. `available`: a session with an audio source is attached.

        `stopping`: Stop was pressed and the meeting is being closed in the background.
        """
        self.listen_btn.setText(self.LISTEN_STOPPING if stopping else self.LISTEN_TEXT[running])
        self.listen_btn.setEnabled(available and not stopping)
        if not available:
            self.listen_btn.setToolTip(self.LISTEN_UNAVAILABLE)
        elif stopping:
            self.listen_btn.setToolTip("Nothing more is being stored. The meeting is being closed.")
        else:
            self.listen_btn.setToolTip("Stops microphone capture and ends the meeting." if running
                                       else self.LISTEN_CONSENT)

    def _build_cue_card(self):
        frame, layout = card("raised", margin=14, spacing=8)
        self.target_badge = label(f"Target {money_short(quoter.DEFAULT_TARGET)}", name="TargetBadge", tone="emerald")
        # The model's price is shown apart from the agency's target and labelled as the model's.
        self.suggested_target = label(name="SuggestedTarget", tone="neutral")
        self.use_suggestion_btn = button("Use", "UseSuggestionBtn", "compact")
        self.use_suggestion_btn.setToolTip("Make this the target for the quote and the deal.")
        self.cue_text = label(DEMO_CUE, name="CueText", wrap=True)
        layout.addLayout(row(label("● SAY THIS NEXT · REAL-TIME CUE", "caption"), None,
                             self.suggested_target, self.use_suggestion_btn, self.target_badge))
        self.set_suggestion(None)
        layout.addWidget(self.cue_text)
        return frame

    def _build_leverage_card(self):
        frame, layout = card("dark", horizontal=True, spacing=10)
        level, directive = DEMO_LEVERAGE
        self.leverage_badge = label(level, name="LeverageBadge", tone=_leverage_tone(level))
        self.leverage_text = label(directive, name="LeverageText", wrap=True)
        # Its width comes from its text, as the mockup's does: a width in pixels fits one font only.
        self.open_matrix_btn = button("Open Matrix →", "OpenMatrixBtn")
        text = QVBoxLayout()
        text.setSpacing(4)
        text.addLayout(row(label("LEVERAGE DETECTED", "caption"), self.leverage_badge, None))
        text.addWidget(self.leverage_text)
        layout.addLayout(text, 1)
        layout.addWidget(self.open_matrix_btn)
        return frame

    def _build_why_card(self):
        frame, layout = card("ghost", spacing=8)
        self.why_btn = button("Show details ▾", "WhyToggleBtn", "link")
        self.why_btn.clicked.connect(self.toggle_why)
        self.why_details = label(name="WhyDetails", wrap=True)
        self.why_details.hide()
        layout.addLayout(row(label("WHY THIS SUGGESTION", "caption"), None, self.why_btn))
        layout.addWidget(self.why_details)
        self.set_rationale(DEMO_RATIONALE)
        return frame

    def _build_transcript_card(self):
        frame, layout = card("inset")
        self.transcript_text = label(name="TranscriptText", wrap=True)
        layout.addWidget(label("LIVE TRANSCRIPT", "caption"))
        layout.addWidget(self.transcript_text)
        self.set_transcript(*DEMO_TRANSCRIPT)
        return frame

    def _build_actions(self):
        self.estimate_btn = button("Negotiate && Estimate →", "EstimateBtn", "primary")
        self.save_deal_btn = button("Save Deal", "SaveDealBtn")
        ClickGuard(self.save_deal_btn)  # a double-click must not store the deal twice
        actions = row(spacing=8)
        actions.addWidget(self.estimate_btn, 3)
        actions.addWidget(self.save_deal_btn, 2)
        return actions

    def toggle_why(self):
        show = self.why_details.isHidden()
        self.why_details.setVisible(show)
        self.why_btn.setText("Hide details ▴" if show else "Show details ▾")
        self.content_changed.emit()

    def set_status(self, text):
        self.status_label.setText(f"🎤 {text}")

    def set_elapsed(self, seconds):
        self.timer_label.setText(clock(seconds))

    def set_cue(self, text):
        self.cue_text.setText(text)
        self.content_changed.emit()

    def set_target(self, target):
        self.target_badge.setText(f"Target {money_short(target)}")

    def set_suggestion(self, amount: int | None):
        """The price the model suggests with the current advice; None hides it."""
        self.suggested_amount = amount
        self.suggested_target.setVisible(amount is not None)
        self.use_suggestion_btn.setVisible(amount is not None)
        self.suggested_target.setText("" if amount is None else f"AI suggests {money_short(amount)}")
        self.content_changed.emit()  # the button makes the row a little taller

    def set_transcript(self, speaker, text):
        if len(text) > MAX_TRANSCRIPT_CHARS:
            text = text[:MAX_TRANSCRIPT_CHARS].rstrip() + "…"
        self.set_transcript_text(f"{speaker[:1].upper()}{speaker[1:]}: “{text}”")

    def set_transcript_text(self, text):
        self.transcript_text.setText(text)
        self.content_changed.emit()

    def set_leverage(self, level, directive):
        self.leverage_badge.setText(level)
        set_property(self.leverage_badge, "tone", _leverage_tone(level))
        self.leverage_text.setText(directive)
        self.content_changed.emit()

    def set_rationale(self, lines, sources=()):
        parts = [f"{number}. {line}" for number, line in enumerate(lines, 1)]
        if sources:
            parts.append("Sources: " + ", ".join(sources))
        self.why_details.setText("\n".join(parts) or NO_RATIONALE)
        self.content_changed.emit()


class NegotiationTab(QWidget):
    quote_changed = pyqtSignal(int, int)
    negotiation_changed = pyqtSignal(object)
    content_changed = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.negotiation = None
        self.target = quoter.DEFAULT_TARGET
        self.quote = (0, 0, 0, 0)
        layout = _page_layout(self, spacing=10)
        layout.addWidget(label("Negotiation Matrix & Margin Guard", "title"))
        layout.addWidget(self._build_margin_card())
        layout.addWidget(self._build_levers_card())
        layout.addWidget(self._build_quoter_card())
        layout.addLayout(self._build_actions())
        layout.addStretch()
        self.recalculate()
        self.requote()

    def _build_margin_card(self):
        frame, layout = card("dark", spacing=8)
        self.target_label = label(role="figure")
        self.floor_label = label(role="figure-muted")
        self.max_concession_label = label(role="figure-amber")
        figures = QGridLayout()
        figures.setHorizontalSpacing(10)
        figures.setVerticalSpacing(2)
        columns = (("QUOTE TARGET", self.target_label), ("AGENCY FLOOR", self.floor_label),
                   ("MAX CONCESSION", self.max_concession_label))
        for column, (caption, figure) in enumerate(columns):
            figures.addWidget(label(caption, "caption"), 0, column)
            figures.addWidget(figure, 1, column)

        self.range_bar = QProgressBar()
        self.range_bar.setTextVisible(False)
        self.range_bar.setFixedHeight(6)
        self.live_quote_label = label(name="LiveQuoteLabel")
        self.arr_label = label(role="mono-emerald")
        self.concession_label = label(name="ConcessionLabel")
        self.margin_warning = label(name="MarginWarning", wrap=True)
        self.margin_warning.hide()

        layout.addLayout(row(label("MARGIN GUARD · SPREAD", "caption"), None, label("USD", "caption")))
        layout.addLayout(figures)
        layout.addWidget(self.range_bar)
        layout.addLayout(row(label("Live quoted", "mono"), self.live_quote_label, self.arr_label, None,
                             label("Conceded", "mono"), self.concession_label))
        layout.addWidget(self.margin_warning)
        return frame

    def _build_levers_card(self):
        frame, layout = card("inset", spacing=8)
        layout.addLayout(row(label("TACTICAL TRADE LEVERS", "caption"), None, label("Apply give-to-gets", "faint")))
        self.lever_boxes = {}
        for lever in quoter.LEVERS:
            box = QCheckBox(lever.label.replace("&", "&&"))
            box.setObjectName(f"Lever_{lever.key}")
            box.setToolTip(lever.note)
            box.toggled.connect(self.recalculate)
            self.lever_boxes[lever.key] = box
            text = QVBoxLayout()
            text.setSpacing(1)
            text.addWidget(box)
            if lever.note:
                text.addWidget(label(lever.note, "faint"))
            effect = label(_lever_effect(lever), "mono-emerald" if lever.arr or lever.delta > 0 else "mono")
            layout.addLayout(row(text, None, effect))
        return frame

    def _build_quoter_card(self):
        frame, layout = card("ghost", spacing=8)
        self.service_boxes = []
        services = row(spacing=14)
        for index, service in enumerate(quoter.SERVICES):
            box = QCheckBox(service.replace("&", "&&"))
            box.setObjectName(f"Service_{index}")
            box.setProperty("service", service)
            box.toggled.connect(self.requote)
            self.service_boxes.append(box)
            services.addWidget(box)
        services.addStretch()

        self.timeline_combo = self._build_combo("TimelineCombo", quoter.TIMELINES)
        self.retainer_combo = self._build_combo("RetainerCombo", quoter.RETAINERS)
        self.quote_range_label = label(name="QuoteRangeLabel")
        self.quote_detail_label = label(role="mono")

        layout.addLayout(row(label("SMART QUOTER", "caption"), None, label("Estimate from services", "faint")))
        layout.addLayout(services)
        options = row(label("TIMELINE", "caption"), self.timeline_combo, label("RETAINER", "caption"),
                      self.retainer_combo, spacing=8)
        options.setStretchFactor(self.timeline_combo, 1)
        options.setStretchFactor(self.retainer_combo, 1)
        layout.addLayout(options)
        layout.addLayout(row(self.quote_range_label, None, self.quote_detail_label))
        return frame

    def _build_combo(self, name, options):
        combo = Dropdown()
        combo.setObjectName(name)
        for option in options:
            combo.addItem(option, option)
        combo.currentIndexChanged.connect(self.requote)
        return combo

    def _build_actions(self):
        self.log_deal_btn = button("Log Deal to CRM && Pipeline", "LogDealBtn", "primary")
        self.copy_quote_btn = button("Copy Quote Summary", "CopyQuoteBtn")
        actions = row(spacing=8)
        actions.addWidget(self.log_deal_btn, 1)
        actions.addWidget(self.copy_quote_btn, 1)
        return actions

    def applied_levers(self) -> list[str]:
        return [key for key, box in self.lever_boxes.items() if box.isChecked()]

    def selected_services(self) -> list[str]:
        return [box.property("service") for box in self.service_boxes if box.isChecked()]

    def clear_levers(self):
        for box in self.lever_boxes.values():
            box.setChecked(False)  # each one that was ticked recalculates

    def clear_quote(self):
        """The Smart Quoter as it opens: no service, the first timeline and retainer."""
        for box in self.service_boxes:
            box.setChecked(False)
        self.timeline_combo.setCurrentIndex(0)
        self.retainer_combo.setCurrentIndex(0)

    def set_target(self, amount: int):
        """The price the levers trade down from. The floor does not move with it."""
        if amount != self.target:
            self.target = amount
            self.recalculate()

    def recalculate(self):
        result = quoter.negotiate(self.applied_levers(), target=self.target)
        self.negotiation = result
        spread = max(result.target - result.floor, 1)
        self.target_label.setText(money(result.target))
        self.floor_label.setText(money(result.floor))
        self.max_concession_label.setText(money(result.floor - result.target))
        self.live_quote_label.setText(money(result.current))
        self.concession_label.setText(money(-result.concession))
        self.arr_label.setText(f"+ {money(result.arr_bonus)} ARR")
        self.arr_label.setVisible(result.arr_bonus > 0)
        self.range_bar.setRange(0, spread)
        self.range_bar.setValue(min(max(result.headroom, 0), spread))
        self.margin_warning.setText(
            f"Below the agency floor: {money(result.current)} is {money(-result.headroom)} "
            f"under {money(result.floor)}. Trade scope instead of price.")
        self.margin_warning.setVisible(result.below_floor)
        self.negotiation_changed.emit(result)
        self.content_changed.emit()

    def requote(self):
        services = self.selected_services()
        self.quote = quoter.quote(services, self.timeline_combo.currentData(), self.retainer_combo.currentData())
        lo, hi, build, support = self.quote
        if services:
            self.quote_range_label.setText(f"{money(lo)} – {money(hi)}")
            detail = f"Build {money(build)}"
            self.quote_detail_label.setText(f"{detail} · Support {money(support)}/mo" if support else detail)
        else:
            self.quote_range_label.setText("Select a service")
            self.quote_detail_label.setText("")
        self.quote_changed.emit(lo, hi)

    def quote_summary(self) -> str:
        """Client-safe text: the internal target, floor and concession are left out."""
        lines = []
        services = self.selected_services()
        if services:
            lo, hi, _, support = self.quote
            lines.append(f"Quote range: {money(lo)} – {money(hi)} for {', '.join(services)} "
                         f"({self.timeline_combo.currentData()}, retainer: {self.retainer_combo.currentData()})")
            if support:
                lines.append(f"Support: {money(support)}/mo")
        lines.append(f"Live quote: {money(self.negotiation.current)}")
        applied = [lever.label for lever in quoter.LEVERS if lever.key in self.applied_levers()]
        if applied:
            lines.append("Levers applied: " + "; ".join(applied))
        return "\n".join(lines)


class DealsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = _page_layout(self, spacing=10)
        heading = QVBoxLayout()
        heading.setSpacing(2)
        heading.addWidget(label("Log Deal to Agency CRM & Ledger", "title"))
        heading.addWidget(label("Saved to the local deals database and pipeline", "muted"))
        layout.addLayout(heading)
        layout.addWidget(self._build_form())
        self.commit_btn = button("Save to Deals Database && Pipeline", "CommitDealBtn", "primary")
        ClickGuard(self.commit_btn)
        layout.addWidget(self.commit_btn)
        layout.addStretch()

    def _build_form(self):
        frame, _ = card("inset", margin=0)
        self.name_input = self._build_input("DealNameInput", DEMO_DEAL_NAME)
        self.value_input = self._build_input("DealValueInput", money(quoter.DEFAULT_TARGET))
        self.action_input = self._build_input("DealActionInput", DEMO_DEAL_ACTION)
        self.prob_combo = self._build_combo("DealProbCombo", PROBABILITIES)
        self.prob_combo.setCurrentIndex(self.prob_combo.findData(DEFAULT_PROBABILITY))
        self.stage_combo = self._build_combo("DealStageCombo", ((stage, stage) for stage in STAGES))

        grid = QGridLayout()
        grid.setContentsMargins(14, 14, 14, 14)
        grid.setHorizontalSpacing(10)
        grid.setVerticalSpacing(4)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        grid.addWidget(label("DEAL / CLIENT NAME", "caption"), 0, 0, 1, 2)
        grid.addWidget(self.name_input, 1, 0, 1, 2)
        fields = (("EXPECTED VALUE (USD)", self.value_input), ("WIN PROBABILITY", self.prob_combo),
                  ("STAGE", self.stage_combo), ("NEXT ACTION", self.action_input))
        for index, (caption, field) in enumerate(fields):
            grid_row, column = 2 + 2 * (index // 2), index % 2
            grid.addWidget(label(caption, "caption"), grid_row, column)
            grid.addWidget(field, grid_row + 1, column)
        frame.layout().addLayout(grid)
        return frame

    def _build_input(self, name, text):
        field = QLineEdit(text)
        field.setObjectName(name)
        field.setMaxLength(MAX_INPUT_CHARS)
        return field

    def _build_combo(self, name, options):
        combo = Dropdown()
        combo.setObjectName(name)
        combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        combo.setMinimumContentsLength(10)
        for data, text in options:
            combo.addItem(text, data)
        return combo

    def set_value(self, amount: int):
        self.value_input.setText(money(amount))

    def reset(self, name: str, amount: int):
        """The form as a new meeting finds it: its title, the negotiated value, nothing else."""
        self.name_input.setText(name)
        self.set_value(amount)
        self.action_input.clear()
        self.prob_combo.setCurrentIndex(self.prob_combo.findData(DEFAULT_PROBABILITY))
        self.stage_combo.setCurrentIndex(0)

    def read(self) -> dict:
        """The form as `Store.save_deal` keyword arguments. ValueError carries a message for the user."""
        name = self.name_input.text().strip()
        if not name:
            raise ValueError("Enter a deal name before saving.")
        try:
            value = parse_money(self.value_input.text())
        except ValueError:
            raise ValueError("Enter the deal value as a number, for example $18,500.") from None
        return {"name": name, "value": value, "probability": self.prob_combo.currentData(),
                "stage": self.stage_combo.currentData(), "next_action": self.action_input.text().strip()}


class PrivacyTab(QWidget):
    SHARE_TEXT = {
        "visible": "Visible in screen shares.",
        "hidden": "Hidden from screen shares.",
        "unavailable": "Hiding is unavailable on this platform. The island stays visible in screen shares.",
    }

    DISCLOSURE = ("While listening, microphone audio, the transcript and your context files are sent to "
                  "Groq for transcription and advice. Transcripts, quotes and deals are stored only on "
                  "this computer.")

    # Why the context folder gave the model nothing. Past tense: it is looked at once, at start-up.
    CONTEXT_PROBLEMS = {
        CONTEXT_MISSING: "This folder was not found when ALFRED was opened:",
        CONTEXT_EMPTY: "This folder had no .md file when ALFRED was opened:",
        CONTEXT_UNREADABLE: "This folder, or a file in it, could not be read when ALFRED was opened:",
    }

    def __init__(self):
        super().__init__()
        layout = _page_layout(self, spacing=10)
        heading = QVBoxLayout()
        heading.setSpacing(2)
        heading.addWidget(label("Stay in control.", "title"))
        heading.addWidget(label("Your audio, your visibility, your pace.", "muted"))
        layout.addLayout(heading)
        layout.addWidget(self._build_audio_card())
        layout.addWidget(self._build_context_card())
        layout.addWidget(self._build_share_card())
        self.back_btn = button("Back to meeting", "BackToMeetingBtn")
        layout.addWidget(self.back_btn)
        layout.addStretch()

    def _build_audio_card(self):
        frame, layout = card("inset", spacing=8)
        self.mute_btn = button("Mute listening", "MuteBtn", checkable=True)
        ClickGuard(self.mute_btn)  # a double-click on Mute must not un-mute
        layout.addWidget(label("AUDIO SOURCES", "caption"))
        layout.addLayout(row(label("Microphone", "body"), None, label("Default input", "muted")))
        layout.addLayout(row(label("System audio", "body"), None, label("Not captured yet", "muted")))
        layout.addWidget(self.mute_btn)
        layout.addWidget(label(self.DISCLOSURE, "muted", name="PrivacyDisclosure", wrap=True))
        return frame

    def _build_context_card(self):
        self.context_card, layout = card("inset", spacing=8)
        self.context_status = label(role="status", wrap=True)
        self.context_where = label(role="muted", wrap=True)
        layout.addWidget(label("CONTEXT FILES", "caption"))
        layout.addWidget(self.context_status)
        layout.addWidget(self.context_where)
        self.context_card.hide()  # until show_context(): with no settings no folder is read
        return self.context_card

    def _build_share_card(self):
        frame, layout = card("inset", spacing=8)
        self.share_toggle = button("Hide island in screen share", "ScreenShareToggle", checkable=True)
        ClickGuard(self.share_toggle)  # a double-click must not show the notch to the call again
        self.share_status = label(self.SHARE_TEXT["visible"], name="ScreenShareStatus", wrap=True)
        layout.addWidget(label("SCREEN-SHARING VISIBILITY", "caption"))
        layout.addWidget(label("Hide sensitive guidance while presenting.", "muted"))
        layout.addWidget(self.share_toggle)
        layout.addWidget(self.share_status)
        return frame

    def show_share_state(self, state: str):
        """`state` is visible, hidden or unavailable; the toggle is checked only when really hidden."""
        set_checked_silently(self.share_toggle, state == "hidden")
        self.share_status.setText(self.SHARE_TEXT[state])
        set_property(self.share_status, "state", state)

    def show_context(self, folder, is_sample: bool, from_variable: bool, real_folder=None, problem=None):
        """`folder` is the one that is read, and `from_variable` says that ALFRED_CONTEXT_DIR named it.
        `real_folder` is the per-user one, for the owner's own file: None where a file put there would
        not be read, and on an account with no home folder. `problem` is `core.llm.context_problem`'s
        answer for `folder`: the model has nothing, which is said before anything else. The folder is then
        called the sample folder if it is the sample and no variable named it: a damaged checkout, under
        which `real_folder` is named as it is under a sample in use."""
        restart = "ALFRED reads it the next time it is opened."  # the folder is chosen once, at start-up
        named = wrappable(folder) + ("\nSet by ALFRED_CONTEXT_DIR." if from_variable else "")
        own_file = None  # the place for the owner's own file: said under a sample that no variable named
        if real_folder is not None:
            own_file = f"Put your own .md file in:\n{wrappable(real_folder)}\n{restart}"
        if problem:
            status = "ALFRED has no context to advise from."
            reason, remedy = self.CONTEXT_PROBLEMS[problem], ""
            if is_sample and not from_variable:  # with the variable, the variable is what to check
                reason = reason.replace("This folder", "The sample folder", 1)
                if own_file is not None:  # the remedy: a file put there is read at the next start
                    remedy = f"\n{own_file}"
            where = f"{reason}\n{named}{remedy}"
        elif not is_sample:
            status = "Your context is read from:"
            where = named
        else:
            status = "Sample services and prices are in use."
            if from_variable:  # the variable overrides the per-user folder: a file there is not read
                where = f"Set by ALFRED_CONTEXT_DIR. Point it at the folder with your own .md file. {restart}"
            elif real_folder is None:
                where = f"Set ALFRED_CONTEXT_DIR to the folder with your own .md file. {restart}"
            else:
                where = own_file
        self.context_status.setText(status)
        set_property(self.context_status, "signal", "red" if problem else "amber" if is_sample else "neutral")
        self.context_where.setText(where)
        self.context_card.show()

    def show_muted(self, muted: bool):
        set_checked_silently(self.mute_btn, muted)
        self.mute_btn.setText("Resume listening" if muted else "Mute listening")
