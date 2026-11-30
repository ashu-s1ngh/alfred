"""Palette tokens and the global stylesheet, taken from design/screen.png and design/code.html."""

from string import Template

PILL = "#0a0a0d"
PANEL_RGBA = (14, 14, 18, 250)  # as numbers for what is painted in the panel's fill
PANEL = "rgba(%d, %d, %d, %d)" % PANEL_RGBA
CARD = "#141418"
CARD_RAISED = "#1b1c22"
INSET = "rgba(0, 0, 0, 0.4)"
CHROME = "rgba(0, 0, 0, 0.2)"
FILL = "rgba(255, 255, 255, 0.06)"
HOVER = "rgba(255, 255, 255, 0.1)"
HOVER_RGBA = (255, 255, 255, 25)  # as numbers for what is painted in that fill: Qt reads the 0.1 as 25
BORDER = "rgba(255, 255, 255, 0.1)"
HAIRLINE = "rgba(255, 255, 255, 0.06)"

TEXT = "#e5e1e4"
STRONG = "#ffffff"
MUTED = "#a3a3a3"
FAINT = "#737373"
ON_PRIMARY = "#000000"
PRIMARY_HOVER = "#e5e5e5"
PRIMARY_PRESSED = "#d4d4d4"

EMERALD = "#34d399"
EMERALD_FILL = "rgba(16, 185, 129, 0.1)"
EMERALD_BORDER = "rgba(16, 185, 129, 0.2)"
AMBER = "#fbbf24"
AMBER_FILL = "rgba(251, 191, 36, 0.1)"
AMBER_BORDER = "rgba(251, 191, 36, 0.25)"
RED = "#f87171"
RED_FILL = "rgba(248, 113, 113, 0.1)"
RED_BORDER = "rgba(248, 113, 113, 0.25)"

SANS = "'Inter', 'Segoe UI', 'Helvetica Neue', sans-serif"
MONO = "'JetBrains Mono', 'Menlo', 'Consolas', monospace"
DISPLAY = "'Manrope', 'Inter', 'Segoe UI', sans-serif"

SHADOW = (0, 0, 0, 255)

# The `signal` tones as colours, for widgets that paint themselves (same values as QLabel[signal=...]).
SIGNAL_COLORS = {"emerald": EMERALD, "amber": AMBER, "red": RED, "neutral": MUTED}

_TOKENS = {name.lower(): value for name, value in list(globals().items())
           if name.isupper() and isinstance(value, str)}

GLOBAL_STYLE = Template("""
QWidget { background-color: transparent; color: $text; font-family: $sans; }

#IslandCollapsed { background-color: $pill; border-radius: 21px; border: 1px solid $border; }
#IslandCollapsed[hovered="true"] { border-color: rgba(255, 255, 255, 0.2); }
#IslandExpanded { background-color: $panel; border-radius: 24px; border: 1px solid $border; }
#Header { background: $chrome; border-bottom: 1px solid $hairline;
          border-top-left-radius: 24px; border-top-right-radius: 24px; }
#Footer { background: $chrome; border-top: 1px solid $hairline;
          border-bottom-left-radius: 24px; border-bottom-right-radius: 24px; }
#TabBar { background: rgba(0, 0, 0, 0.5); border-radius: 12px; border: 1px solid $hairline; }

#Glyph { background: $strong; color: $on_primary; border-radius: 6px; font-weight: 900; font-size: 12px; }
#HeaderTitle { font-size: 12px; font-weight: 600; color: $strong; }
#HeaderSub { font-size: 11px; color: $muted; }
#PillTitle { font-family: $display; font-weight: 700; font-size: 12px; color: $strong; }
#PillSub { font-size: 11px; color: $muted; border-left: 1px solid $border; padding-left: 8px; }

QLabel[role="title"] { font-size: 13px; font-weight: 600; color: $strong; }
QLabel[role="caption"] { font-size: 10px; font-weight: 600; color: $muted; }
QLabel[role="muted"] { font-size: 11px; color: $muted; }
QLabel[role="faint"] { font-size: 10px; color: $faint; }
QLabel[role="body"] { font-size: 12px; color: $text; }
QLabel[role="figure"] { font-size: 20px; font-weight: 700; color: $strong; }
QLabel[role="figure-muted"] { font-size: 20px; font-weight: 700; color: $muted; }
QLabel[role="figure-amber"] { font-size: 20px; font-weight: 700; color: $amber; }
QLabel[role="mono"] { font-size: 11px; font-family: $mono; color: $muted; }
QLabel[role="mono-emerald"] { font-size: 11px; font-family: $mono; color: $emerald; }
QLabel[role="status"] { font-size: 11px; }
QLabel[role="hint"] { font-size: 10px; font-family: $mono; color: $muted; }

QLabel[signal="emerald"] { color: $emerald; }
QLabel[signal="amber"] { color: $amber; }
QLabel[signal="red"] { color: $red; }
QLabel[signal="neutral"] { color: $muted; }

QLabel[tone] { border-radius: 4px; padding: 2px 6px; font-size: 10px; }
QLabel[tone="emerald"] { background-color: $emerald_fill; color: $emerald; border: 1px solid $emerald_border; }
QLabel[tone="amber"] { background-color: $amber_fill; color: $amber; border: 1px solid $amber_border; }
QLabel[tone="red"] { background-color: $red_fill; color: $red; border: 1px solid $red_border; }
QLabel[tone="neutral"] { background-color: $fill; color: $muted; border: 1px solid $border; }

#TimerLabel { font-size: 11px; font-family: $mono; color: $muted; }
#CueText { font-size: 13.5px; font-weight: 500; color: $strong; }
#LeverageText { font-size: 12px; color: $text; }
#TranscriptText { font-size: 12px; color: $text; font-style: italic; }
#WhyDetails { font-size: 12px; color: $text; border-top: 1px solid $hairline; padding-top: 8px; }
#QuoteRangeLabel { font-size: 18px; font-weight: 700; color: $strong; }
#LiveQuoteLabel { font-size: 11px; font-family: $mono; font-weight: 700; color: $strong; }
#ConcessionLabel { font-size: 11px; font-family: $mono; color: $amber; }
#MarginWarning { font-size: 11px; color: $red; background-color: $red_fill;
                 border: 1px solid $red_border; border-radius: 8px; padding: 6px 8px; }
#ScreenShareStatus { font-size: 11px; color: $muted; }
#ScreenShareStatus[state="hidden"] { color: $emerald; }
#ScreenShareStatus[state="unavailable"] { color: $amber; }
#ToastLabel { font-size: 12px; color: $strong; background-color: $card;
              border: 1px solid $emerald_border; border-radius: 10px;
              padding: 8px 12px; margin: 0px 16px 10px 16px; }

QFrame[card="dark"] { background-color: $card; border: 1px solid $border; border-radius: 12px; }
QFrame[card="raised"] { background-color: $card_raised; border: 1px solid $border; border-radius: 12px; }
QFrame[card="inset"] { background-color: $inset; border: 1px solid $hairline; border-radius: 12px; }
QFrame[card="ghost"] { background-color: rgba(255, 255, 255, 0.02); border: 1px solid $hairline; border-radius: 12px; }

QPushButton { background-color: $fill; color: $text; border: 1px solid $border; border-radius: 8px;
              font-size: 12px; font-weight: 500; padding: 8px 12px; }
QPushButton:hover { background-color: $hover; }
QPushButton:enabled:pressed { background-color: rgba(255, 255, 255, 0.2); }
QPushButton:checked { background-color: rgba(255, 255, 255, 0.2); border-color: rgba(255, 255, 255, 0.3);
                      color: $strong; font-weight: 600; }
QPushButton:checked:enabled:pressed { background-color: rgba(255, 255, 255, 0.3); }
QPushButton[variant="primary"] { background-color: $strong; color: $on_primary; font-weight: 600; }
QPushButton[variant="primary"]:hover { background-color: $primary_hover; }
QPushButton[variant="primary"]:enabled:pressed { background-color: $primary_pressed; }
QPushButton[variant="compact"] { padding: 4px 10px; font-size: 11px; }
QPushButton:disabled { color: $faint; border-color: $hairline; }
QPushButton[variant="link"] { background-color: transparent; border: none; color: $muted;
                              font-size: 11px; padding: 0px; }
QPushButton[variant="link"]:hover { color: $strong; }
QPushButton[variant="link"]:enabled:pressed { background-color: rgba(255, 255, 255, 0.05); color: $strong; }
QPushButton[variant="tab"] { background-color: transparent; border: none; border-radius: 6px;
                             padding: 6px; color: $muted; font-size: 11px; }
QPushButton[variant="tab"]:hover { background-color: rgba(255, 255, 255, 0.05); color: $strong; }
QPushButton[variant="tab"]:enabled:pressed { background-color: rgba(255, 255, 255, 0.2); color: $strong; }
QPushButton[variant="tab"]:checked { background-color: $hover; color: $strong; font-weight: 600; }
QPushButton[variant="tab"][sliding="true"]:checked { background-color: transparent; }
QPushButton[variant="tab"]:checked:enabled:pressed { background-color: rgba(255, 255, 255, 0.3); }
#CloseBtn { border-radius: 12px; padding: 0px; font-weight: 700; color: $muted; }
#CloseBtn:hover { color: $strong; }
#CloseBtn:enabled:pressed { color: $strong; }

QLineEdit, QComboBox { background-color: $card; color: $strong; border: 1px solid $border;
                       border-radius: 8px; padding: 6px 10px; font-size: 12px;
                       selection-background-color: rgba(255, 255, 255, 0.25); }
QLineEdit:focus, QComboBox:focus { border-color: rgba(255, 255, 255, 0.3); }
#DealValueInput { font-family: $mono; }
QComboBox::drop-down { border: none; width: 22px; }
QComboBox::down-arrow { width: 0px; height: 0px; border-left: 4px solid $card;
                        border-right: 4px solid $card; border-top: 5px solid $muted; }
QComboBox QAbstractItemView { background-color: $card; color: $text; border: 1px solid $border;
                              selection-background-color: $hover; selection-color: $strong; outline: 0; }

QCheckBox { font-size: 12px; font-weight: 500; color: $text; spacing: 8px; }
QCheckBox::indicator { width: 14px; height: 14px; border-radius: 4px;
                       background-color: #171717; border: 1px solid rgba(255, 255, 255, 0.2); }
QCheckBox::indicator:hover { border-color: rgba(255, 255, 255, 0.4); }
QCheckBox::indicator:checked { background-color: $emerald; border-color: $emerald; }

QScrollBar:vertical { background: transparent; border: none; width: 8px; margin: 2px 2px 2px 0px; }
QScrollBar::handle:vertical { background-color: rgba(255, 255, 255, 0.2); border-radius: 3px; min-height: 24px; }
QScrollBar::handle:vertical:hover { background-color: rgba(255, 255, 255, 0.4); }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0px; }
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: transparent; }

QProgressBar { background-color: #262626; border: none; border-radius: 3px; }
QProgressBar::chunk { background-color: $emerald; border-radius: 3px; }
""").substitute(_TOKENS)


def set_property(widget, name, value):
    """Set a dynamic property and re-apply the stylesheet rules that select on it."""
    if widget.property(name) == value:
        return
    widget.setProperty(name, value)
    widget.style().unpolish(widget)
    widget.style().polish(widget)
