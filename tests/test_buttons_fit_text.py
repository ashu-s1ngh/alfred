"""A button is never narrower than its text needs, whatever face and size the stylesheet resolves to.
A width fixed in pixels is a guess about one font: the next face, or the same one on another system,
is wider and the text is cut."""

import re

import pytest
from PyQt6.QtWidgets import QPushButton

from ui import theme
from ui.notch import TAB_TITLES

# Wider text without naming a family, so the same on every system: each size in the stylesheet, plus this.
LARGER = 2


def resized(sheet: str, pixels: int) -> str:
    sheet, changed = re.subn(r"font-size: ([\d.]+)px",
                             lambda size: f"font-size: {float(size[1]) + pixels}px", sheet)
    assert changed > 20, "the stylesheet no longer gives its sizes as `font-size: Npx`"
    return sheet


def settle(window, qapp):
    window.anim.setCurrentTime(window.anim.duration())
    qapp.processEvents()


def cut(window) -> list:
    """(name, width, width its text needs) of every button in view that is narrower than its text."""
    buttons = [button for button in window.findChildren(QPushButton) if button.isVisibleTo(window)]
    assert len(buttons) > len(TAB_TITLES) + 1, "no button of the open tab is in view"
    return [(button.objectName() or button.text(), button.width(), button.sizeHint().width())
            for button in buttons if button.width() < button.sizeHint().width()]


def notch_at(make_notch, monkeypatch, pixels: int):
    """The window built from the stylesheet with every size `pixels` larger."""
    monkeypatch.setattr(theme, "GLOBAL_STYLE", resized(theme.GLOBAL_STYLE, pixels))
    window = make_notch()
    window.copilot.set_suggestion(18_500)  # the Use button is hidden until the model suggests a price
    return window


@pytest.fixture(params=[0, LARGER], ids=["today's sizes", "larger sizes"])
def window(request, make_notch, monkeypatch):
    return notch_at(make_notch, monkeypatch, request.param)


@pytest.mark.parametrize("tab", range(len(TAB_TITLES)), ids=TAB_TITLES)
def test_no_button_is_narrower_than_its_text(window, qapp, tab):
    window.show_tab(tab)
    settle(window, qapp)
    assert cut(window) == []


def test_a_button_beside_text_grows_with_its_own_text(make_notch, monkeypatch, qapp):
    """Its width is its text's, not a number that happens to be large enough for the sizes tried here."""
    def width(pixels):
        window = notch_at(make_notch, monkeypatch, pixels)
        window.show_tab(0)
        settle(window, qapp)
        return window.copilot.open_matrix_btn.width()

    assert width(0) < width(LARGER)
