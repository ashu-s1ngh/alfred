import sys
import ctypes
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QStackedWidget, QGraphicsDropShadowEffect, QGridLayout
)
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, QEasingCurve, pyqtSignal
from PyQt6.QtGui import QFont, QColor, QShortcut, QKeySequence

try:
    import keyboard
    HAS_KEYBOARD = True
except Exception as e:
    HAS_KEYBOARD = False

# ==========================================
# NATIVE WINDOWS SCREEN-SHARE HIDING
# ==========================================
def hide_from_screen_share(win_id):
    try:
        WDA_EXCLUDEFROMCAPTURE = 0x00000011
        hwnd = int(win_id)
        ctypes.windll.user32.SetWindowDisplayAffinity(hwnd, WDA_EXCLUDEFROMCAPTURE)
        return True
    except Exception:
        return False

# ==========================================
# GEOMETRY & STYLES
# ==========================================
# Base sizes (Padding of 40px is added later for the shadow)
BASE_SIZES = {
    "collapsed": (380, 42),
    "expanded": (560, 580) # Default max height, but will change dynamically
}

# Estimated heights for each tab based on content
TAB_HEIGHTS = {
    0: 580, # Live Copilot (Tallest)
    1: 520, # Negotiation
    2: 440, # Deals CRM (Shortest)
    3: 440  # Privacy
}

GLOBAL_STYLE = """
QWidget {
    background-color: transparent;
    color: #e5e1e4;
    font-family: 'Inter', 'Segoe UI', sans-serif;
    letter-spacing: -0.015em;
}
#IslandCollapsed {
    background-color: #0a0a0d;
    border-radius: 21px;
    border: 1px solid rgba(255, 255, 255, 0.1);
}
#IslandExpanded {
    background-color: rgba(14, 14, 18, 250);
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.1);
}
#HeaderTitle { font-size: 12px; font-weight: 600; color: #ffffff; }
#HeaderSub { font-size: 11px; color: #a3a3a3; }
#CardTitle { font-size: 10px; font-weight: 600; color: #a3a3a3; letter-spacing: 0.05em; }
#SuggestionText { font-size: 13.5px; font-weight: 500; color: #ffffff; }
#MutedText { font-size: 11px; color: #a3a3a3; }

#BadgeListening { background-color: rgba(16, 185, 129, 0.1); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 4px; padding: 2px 6px; font-size: 10px; }
#BadgeTarget { background-color: rgba(16, 185, 129, 0.1); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 4px; padding: 2px 6px; font-size: 10px; }

#DarkCard { background-color: #141418; border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 12px; }
#SuggestionCard { background-color: #1b1c22; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; }
#QuoteCard { background-color: rgba(0, 0, 0, 0.4); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 12px; }

QPushButton { background-color: rgba(255, 255, 255, 0.06); color: #e5e1e4; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 8px; font-size: 12px; font-weight: 500; padding: 8px 12px; }
QPushButton:hover { background-color: rgba(255, 255, 255, 0.1); }
QPushButton#PrimaryBtn { background-color: #ffffff; color: #000000; font-weight: 600; }
QPushButton#PrimaryBtn:hover { background-color: #e5e5e5; }
QPushButton#TabBtn { background-color: transparent; border: none; border-radius: 6px; padding: 6px; color: #a3a3a3; }
QPushButton#TabBtn:hover { background-color: rgba(255, 255, 255, 0.05); color: #ffffff; }
QPushButton#TabBtnActive { background-color: rgba(255, 255, 255, 0.1); border: none; border-radius: 6px; padding: 6px; color: #ffffff; font-weight: 600; }
"""

# ==========================================
# MAIN WINDOW
# ==========================================
class NotchWindow(QWidget):
    trigger_collapse = pyqtSignal()
    trigger_toggle = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet(GLOBAL_STYLE)
        
        self.current_state = "collapsed"

        self.stack = QStackedWidget(self)
        
        self.view_collapsed = CollapsedView(self)
        self.view_expanded = ExpandedView(self)

        self.stack.addWidget(self.view_collapsed)
        self.stack.addWidget(self.view_expanded)

        self.trigger_collapse.connect(self.collapse)
        self.trigger_toggle.connect(self.toggle_expand)

        # Connect the dynamic resize signal from the tabs
        self.view_expanded.request_resize.connect(self.handle_tab_resize)

        self.shortcut_esc = QShortcut(QKeySequence("Esc"), self)
        self.shortcut_esc.activated.connect(self.collapse)

        self.update_geometry("collapsed", first=True)
        
        if HAS_KEYBOARD:
            try:
                keyboard.unhook_all()
                keyboard.add_hotkey('ctrl+k', self.trigger_toggle.emit)
                keyboard.add_hotkey('esc', self.trigger_collapse.emit)
            except Exception:
                pass

    def resizeEvent(self, event):
        super().resizeEvent(event)
        padding = 20
        self.stack.setGeometry(padding, padding, self.width() - (padding*2), self.height() - (padding*2))

    def update_geometry(self, state, custom_height=None, first=False):
        self.current_state = state
        
        if state == "collapsed":
            w, h = BASE_SIZES["collapsed"]
        else:
            w, h = BASE_SIZES["expanded"]
            if custom_height:
                h = custom_height

        # Add 40px for shadow padding
        w += 40
        h += 40
        
        if hasattr(self, 'anim') and self.anim.state() == QPropertyAnimation.State.Running:
            self.anim.stop()

        screen = QApplication.primaryScreen().availableGeometry()
        x = (screen.width() - w) // 2
        y = 5
        target = QRect(x, y, w, h)

        if first:
            self.setGeometry(target)
            return

        self.anim = QPropertyAnimation(self, b"geometry")
        # Faster animation when switching tabs, slightly slower for open/close
        self.anim.setDuration(250 if custom_height else 350)
        
        if state == "expanded" and not custom_height:
            self.anim.setEasingCurve(QEasingCurve.Type.OutBack)
        else:
            self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)

        self.anim.setStartValue(self.geometry())
        self.anim.setEndValue(target)
        self.anim.start()

    def handle_tab_resize(self, new_height):
        """Called when a tab is clicked to smoothly resize the window."""
        if self.current_state == "expanded":
            self.update_geometry("expanded", custom_height=new_height)

    def toggle_expand(self):
        if self.current_state == "collapsed":
            self.stack.setCurrentWidget(self.view_expanded)
            # Start with the height of the currently selected tab
            current_tab_idx = self.view_expanded.tab_stack.currentIndex()
            self.update_geometry("expanded", custom_height=TAB_HEIGHTS[current_tab_idx])
        else:
            self.collapse()

    def collapse(self):
        if self.current_state == "collapsed":
            return
        self.stack.setCurrentWidget(self.view_collapsed)
        self.update_geometry("collapsed")

    def toggle_screen_share(self, checked):
        try:
            if not hasattr(self, 'win_id'):
                self.win_id = self.winId()
            if checked:
                hide_from_screen_share(self.win_id)
            else:
                ctypes.windll.user32.SetWindowDisplayAffinity(int(self.win_id), 0)
        except Exception:
            pass

    def closeEvent(self, event):
        if HAS_KEYBOARD:
            try:
                keyboard.unhook_all()
            except Exception:
                pass
        event.accept()

# ==========================================
# COLLAPSED VIEW
# ==========================================
class CollapsedView(QFrame):
    def __init__(self, window):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.window = window
        self.setObjectName("IslandCollapsed")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        
        dot = QLabel("●")
        dot.setStyleSheet("color: #34d399; font-size: 10px; background: transparent;")
        title = QLabel("ALFRED")
        title.setStyleSheet("font-family: 'Manrope'; font-weight: 700; font-size: 12px; color: white; letter-spacing: 1px; background: transparent;")
        sub = QLabel("Live Copilot")
        sub.setStyleSheet("font-size: 11px; color: #a3a3a3; border-left: 1px solid rgba(255,255,255,0.1); padding-left: 8px; background: transparent;")
        badge = QLabel("Target: $18.5k")
        badge.setObjectName("BadgeTarget")
        
        layout.addWidget(dot)
        layout.addWidget(title)
        layout.addWidget(sub)
        layout.addWidget(badge)
        layout.addStretch()

    def mousePressEvent(self, e):
        self.window.toggle_expand()

# ==========================================
# EXPANDED VIEW
# ==========================================
class ExpandedView(QFrame):
    request_resize = pyqtSignal(int)

    def __init__(self, window):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.window = window
        self.setObjectName("IslandExpanded")
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setColor(QColor(0, 0, 0, 255))
        shadow.setOffset(0, 10)
        self.setGraphicsEffect(shadow)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.main_layout.addWidget(self.build_header())
        self.main_layout.addWidget(self.build_tabs())

        # Removed QScrollArea so the window can dynamically size itself to the content
        self.tab_stack = QStackedWidget()
        self.tab_stack.addWidget(CopilotTab())
        self.tab_stack.addWidget(NegotiationTab())
        self.tab_stack.addWidget(DealsTab())
        self.tab_stack.addWidget(PrivacyTab(self.window))
        
        self.main_layout.addWidget(self.tab_stack)
        self.main_layout.addWidget(self.build_footer())

    def build_header(self):
        header = QFrame()
        header.setStyleSheet("border-bottom: 1px solid rgba(255, 255, 255, 0.06); background: rgba(0,0,0,0.2); border-top-left-radius: 24px; border-top-right-radius: 24px;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(16, 12, 16, 12)
        
        glyph = QLabel("A")
        glyph.setFixedSize(24, 24)
        glyph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        glyph.setStyleSheet("background: white; color: black; border-radius: 6px; font-weight: 900; font-size: 12px;")
        
        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        top_row = QHBoxLayout()
        title = QLabel("ALFRED")
        title.setObjectName("HeaderTitle")
        badge = QLabel("● Listening")
        badge.setObjectName("BadgeListening")
        
        top_row.addWidget(title)
        top_row.addWidget(badge)
        top_row.addStretch()
        
        sub = QLabel("Acme · SaaS discovery & MVP negotiation")
        sub.setObjectName("HeaderSub")
        text_layout.addLayout(top_row)
        text_layout.addWidget(sub)

        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 24)
        close_btn.setStyleSheet("border-radius: 12px; padding: 0; font-weight: bold; color: #a3a3a3;")
        close_btn.clicked.connect(self.window.collapse)

        layout.addWidget(glyph)
        layout.addSpacing(8)
        layout.addLayout(text_layout)
        layout.addStretch()
        layout.addWidget(close_btn)
        return header

    def build_tabs(self):
        nav = QFrame()
        nav.setStyleSheet("background: transparent;")
        layout = QHBoxLayout(nav)
        layout.setContentsMargins(16, 8, 16, 8)
        
        tab_container = QFrame()
        tab_container.setStyleSheet("background: rgba(0,0,0,0.5); border-radius: 12px; border: 1px solid rgba(255,255,255,0.05);")
        tab_layout = QHBoxLayout(tab_container)
        tab_layout.setContentsMargins(2, 2, 2, 2)
        tab_layout.setSpacing(2)

        self.tab_buttons = []
        tabs = ["Live copilot", "Negotiation •", "Deals CRM [Sync]", "Privacy"]
        
        for i, name in enumerate(tabs):
            btn = QPushButton(name)
            btn.setObjectName("TabBtnActive" if i == 0 else "TabBtn")
            btn.clicked.connect(lambda checked, idx=i: self.switch_tab(idx))
            tab_layout.addWidget(btn)
            self.tab_buttons.append(btn)

        layout.addWidget(tab_container)
        return nav

    def switch_tab(self, idx):
        self.tab_stack.setCurrentIndex(idx)
        for i, btn in enumerate(self.tab_buttons):
            btn.setObjectName("TabBtnActive" if i == idx else "TabBtn")
            btn.style().unpolish(btn)
            btn.style().polish(btn)
            
        # TRIGGER DYNAMIC RESIZE
        self.request_resize.emit(TAB_HEIGHTS[idx])

    def build_footer(self):
        footer = QFrame()
        footer.setStyleSheet("border-top: 1px solid rgba(255, 255, 255, 0.06); background: rgba(0,0,0,0.2); border-bottom-left-radius: 24px; border-bottom-right-radius: 24px;")
        layout = QHBoxLayout(footer)
        layout.setContentsMargins(16, 8, 16, 8)
        
        mic = QLabel("● Mic + system: On")
        mic.setStyleSheet("color: #34d399; font-size: 11px;")
        esc = QLabel("Esc to collapse")
        esc.setStyleSheet("color: #a3a3a3; font-size: 10px; font-family: monospace;")
        
        layout.addWidget(mic)
        layout.addStretch()
        layout.addWidget(esc)
        return footer

# ==========================================
# TABS (With addStretch() restored)
# ==========================================
class CopilotTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 16)
        layout.setSpacing(10)

        status_row = QHBoxLayout()
        mic = QLabel("🎤 Listening to client discussion")
        mic.setObjectName("MutedText")
        time = QLabel("01:24 elapsed")
        time.setObjectName("MutedText")
        status_row.addWidget(mic)
        status_row.addStretch()
        status_row.addWidget(time)
        layout.addLayout(status_row)

        say_card = QFrame()
        say_card.setObjectName("SuggestionCard")
        say_layout = QVBoxLayout(say_card)
        say_layout.setContentsMargins(14, 14, 14, 14)
        
        top_row = QHBoxLayout()
        lbl = QLabel("● SAY THIS NEXT · REAL-TIME CUE")
        lbl.setObjectName("CardTitle")
        target = QLabel("Target $18.5k")
        target.setObjectName("BadgeTarget")
        top_row.addWidget(lbl)
        top_row.addStretch()
        top_row.addWidget(target)
        
        quote = QLabel("“A six-week MVP is completely achievable at $18,500. Let's confirm your core workflows and API integrations first before finalizing scoping.”")
        quote.setObjectName("SuggestionText")
        quote.setWordWrap(True)
        
        say_layout.addLayout(top_row)
        say_layout.addWidget(quote)
        layout.addWidget(say_card)

        lev_card = QFrame()
        lev_card.setObjectName("DarkCard")
        lev_layout = QHBoxLayout(lev_card)
        lev_layout.setContentsMargins(12, 12, 12, 12)
        
        lev_text = QVBoxLayout()
        lev_top = QHBoxLayout()
        lev_lbl = QLabel("LEVERAGE DETECTED")
        lev_lbl.setObjectName("CardTitle")
        lev_badge = QLabel("High Power")
        lev_badge.setStyleSheet("color: #34d399; font-size: 10px; font-weight: bold;")
        lev_top.addWidget(lev_lbl)
        lev_top.addWidget(lev_badge)
        lev_top.addStretch()
        
        lev_desc = QLabel("Client has firm 6-week launch. Hold target price; trade scope if pushed.")
        lev_desc.setObjectName("MutedText")
        lev_desc.setWordWrap(True)
        
        lev_text.addLayout(lev_top)
        lev_text.addWidget(lev_desc)
        
        open_btn = QPushButton("Open Matrix →")
        open_btn.setFixedWidth(110)
        
        lev_layout.addLayout(lev_text)
        lev_layout.addWidget(open_btn)
        layout.addWidget(lev_card)

        trans_card = QFrame()
        trans_card.setObjectName("QuoteCard")
        trans_layout = QVBoxLayout(trans_card)
        trans_layout.setContentsMargins(12, 12, 12, 12)
        
        t_title = QLabel("LIVE TRANSCRIPT")
        t_title.setObjectName("CardTitle")
        t_text = QLabel("Client: “Could you build the platform in six weeks? And what kind of budget would we be looking at?”")
        t_text.setObjectName("MutedText")
        t_text.setStyleSheet("font-style: italic;")
        t_text.setWordWrap(True)
        
        trans_layout.addWidget(t_title)
        trans_layout.addWidget(t_text)
        layout.addWidget(trans_card)

        btn_row = QHBoxLayout()
        est_btn = QPushButton("Negotiate & Estimate →")
        est_btn.setObjectName("PrimaryBtn")
        save_btn = QPushButton("Save Deal")
        
        btn_row.addWidget(est_btn, 3)
        btn_row.addWidget(save_btn, 2)
        layout.addLayout(btn_row)
        
        layout.addStretch() # Keeps content top-aligned

class NegotiationTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 16)
        layout.setSpacing(12)
        
        header = QLabel("Negotiation Matrix & Margin Guard")
        header.setStyleSheet("font-size: 13px; font-weight: 600; color: #ffffff;")
        layout.addWidget(header)

        range_card = QFrame()
        range_card.setObjectName("DarkCard")
        r_layout = QVBoxLayout(range_card)
        r_layout.setContentsMargins(16, 16, 16, 16)
        
        r_top = QHBoxLayout()
        r_top.addWidget(QLabel("MARGIN GUARD · SPREAD"))
        r_top.addStretch()
        r_top.addWidget(QLabel("USD"))
        r_layout.addLayout(r_top)

        grid = QGridLayout()
        grid.setSpacing(10)
        
        grid.addWidget(QLabel("QUOTE TARGET"), 0, 0)
        t_val = QLabel("$18,500")
        t_val.setStyleSheet("font-size: 20px; font-weight: bold; color: white;")
        grid.addWidget(t_val, 1, 0)
        
        grid.addWidget(QLabel("AGENCY FLOOR"), 0, 1)
        f_val = QLabel("$14,000")
        f_val.setStyleSheet("font-size: 20px; font-weight: bold; color: #a3a3a3;")
        grid.addWidget(f_val, 1, 1)
        
        grid.addWidget(QLabel("MAX CONCESSION"), 0, 2)
        c_val = QLabel("-$4,500")
        c_val.setStyleSheet("font-size: 20px; font-weight: bold; color: #fbbf24;")
        grid.addWidget(c_val, 1, 2)
        
        r_layout.addLayout(grid)
        layout.addWidget(range_card)

        lev_lbl = QLabel("TACTICAL TRADE LEVERS")
        lev_lbl.setObjectName("CardTitle")
        layout.addWidget(lev_lbl)

        levers = [
            ("Trade scope: Drop 3D modeler", "- $2,500"),
            ("Case study & logo waiver discount", "- $1,000"),
            ("Upfront quarterly retainer lock", "+ $600 ARR")
        ]
        
        for title, val in levers:
            l_card = QFrame()
            l_card.setObjectName("DarkCard")
            l_layout = QHBoxLayout(l_card)
            l_layout.setContentsMargins(12, 12, 12, 12)
            
            l_text = QVBoxLayout()
            l_title = QLabel(title)
            l_title.setStyleSheet("font-size: 12px; font-weight: 500; color: #e5e1e4;")
            l_text.addWidget(l_title)
            
            l_layout.addLayout(l_text)
            l_layout.addStretch()
            
            l_val = QLabel(val)
            color = "#34d399" if "+" in val else "#a3a3a3"
            l_val.setStyleSheet(f"font-size: 12px; font-family: monospace; color: {color};")
            l_layout.addWidget(l_val)
            
            layout.addWidget(l_card)
            
        layout.addStretch()

class DealsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 16)
        layout.setSpacing(12)
        
        title = QLabel("Log Deal to Agency CRM")
        title.setStyleSheet("font-size: 13px; font-weight: 600; color: #ffffff;")
        layout.addWidget(title)

        form_card = QFrame()
        form_card.setObjectName("DarkCard")
        f_layout = QVBoxLayout(form_card)
        f_layout.setContentsMargins(16, 16, 16, 16)
        f_layout.setSpacing(12)
        
        f_layout.addWidget(QLabel("DEAL / CLIENT NAME"))
        name_in = QLabel("Acme · SaaS MVP Build & Retainer")
        name_in.setStyleSheet("background: #141418; border: 1px solid #333; padding: 8px; border-radius: 6px; color: white;")
        f_layout.addWidget(name_in)
        
        f_layout.addWidget(QLabel("EXPECTED VALUE"))
        val_in = QLabel("$18,500")
        val_in.setStyleSheet("background: #141418; border: 1px solid #333; padding: 8px; border-radius: 6px; color: white; font-family: monospace;")
        f_layout.addWidget(val_in)
        
        layout.addWidget(form_card)
        
        save_btn = QPushButton("Save to Deals Database & Pipeline")
        save_btn.setObjectName("PrimaryBtn")
        layout.addWidget(save_btn)
        
        layout.addStretch()

class PrivacyTab(QWidget):
    def __init__(self, window):
        super().__init__()
        self.window = window
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 16)
        layout.setSpacing(12)
        
        title = QLabel("Stay in control.")
        title.setStyleSheet("font-size: 13px; font-weight: 600; color: #ffffff;")
        layout.addWidget(title)

        share_card = QFrame()
        share_card.setObjectName("DarkCard")
        s_layout = QVBoxLayout(share_card)
        s_layout.setContentsMargins(16, 16, 16, 16)
        
        s_layout.addWidget(QLabel("SCREEN-SHARING VISIBILITY"))
        desc = QLabel("Hide sensitive guidance while presenting.")
        desc.setObjectName("MutedText")
        s_layout.addWidget(desc)
        
        toggle_btn = QPushButton("Hide island in screen share")
        toggle_btn.setCheckable(True)
        toggle_btn.setStyleSheet("""
            QPushButton { background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); padding: 10px; }
            QPushButton:checked { background: rgba(255,255,255,0.2); border-color: rgba(255,255,255,0.3); color: white; font-weight: bold; }
        """)
        toggle_btn.toggled.connect(self.window.toggle_screen_share)
        s_layout.addWidget(toggle_btn)
        
        layout.addWidget(share_card)
        
        audio_card = QFrame()
        audio_card.setObjectName("DarkCard")
        a_layout = QVBoxLayout(audio_card)
        a_layout.setContentsMargins(16, 16, 16, 16)
        
        a_layout.addWidget(QLabel("AUDIO SOURCES"))
        a_layout.addWidget(QLabel("Microphone: Default input · Connected"))
        a_layout.addWidget(QLabel("System audio: Windows output · Connected"))
        layout.addWidget(audio_card)
        
        layout.addStretch()

# ==========================================
# MAIN EXECUTION
# ==========================================
if __name__ == "__main__":
    print("Starting ALFRED UI...")
    app = QApplication(sys.argv)
    app.setFont(QFont("Inter", 10))
    
    notch = NotchWindow()
    app.aboutToQuit.connect(notch.closeEvent)
    
    notch.show()
    print("UI Loaded. Waiting for events...")
    sys.exit(app.exec())