"""Regression tests for the security and privacy fixes made when phase 2 was combined."""

import json
import os
import stat
from pathlib import Path

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QCheckBox, QLabel, QLineEdit, QPushButton

import main as main_module
from core import llm, quoter
from core.llm import Advice, load_context, parse_advice
from core.store import MAX_DEAL_VALUE
from ui import formatting
from ui.notch import TAB_DEALS, TAB_TITLES, TOAST_ERROR_CHARS
from ui.widgets import label

MARKUP = '<img src="x"><b>bold</b>'


def child(window, name, kind):
    widget = window.findChild(kind, name)
    assert widget is not None, name
    return widget


def select_service(window, index=0):
    child(window, f"Service_{index}", QCheckBox).setChecked(True)


# --- untrusted text is never rendered as HTML ------------------------------------------------

def test_label_factory_forces_plain_text(qapp):
    assert label(MARKUP).textFormat() == Qt.TextFormat.PlainText


def test_every_label_in_the_window_is_plain_text(notch):
    rich = [w.objectName() or w.text() for w in notch.findChildren(QLabel)
            if w.textFormat() != Qt.TextFormat.PlainText]
    assert rich == []


def test_markup_in_transcript_and_advice_is_shown_literally(notch):
    notch.set_transcript("client", MARKUP)
    notch.apply_advice(Advice(cue=MARKUP, leverage="High", directive=MARKUP, rationale=(MARKUP,)))
    assert MARKUP in child(notch, "TranscriptText", QLabel).text()
    assert child(notch, "CueText", QLabel).text() == MARKUP
    assert child(notch, "LeverageText", QLabel).text() == MARKUP


# --- model output is bounded before it reaches the UI ----------------------------------------

def test_parse_advice_caps_lengths_and_counts():
    advice = parse_advice(json.dumps({
        "cue": "c" * 5000, "bullets": ["b" * 5000] * 50, "directive": "d" * 5000,
        "rationale": ["r" * 5000] * 50, "sources": ["s" * 5000] * 50}))
    assert len(advice.cue) == llm.MAX_CUE_CHARS
    assert len(advice.directive) == llm.MAX_ITEM_CHARS
    for items in (advice.bullets, advice.rationale, advice.sources):
        assert len(items) == llm.MAX_ITEMS
        assert all(len(item) <= llm.MAX_ITEM_CHARS for item in items)


def test_parse_advice_caps_plain_text_replies():
    advice = parse_advice("\n".join("- " + "x" * 5000 for _ in range(50)))
    assert len(advice.cue) <= llm.MAX_CUE_CHARS
    assert len(advice.bullets) == llm.MAX_ITEMS
    assert all(len(item) <= llm.MAX_ITEM_CHARS for item in advice.bullets)


@pytest.mark.parametrize("raw, expected", [
    ("High", "High"), ("high", "High"), ("LOW", "Low"), ("Medium", "Medium"),
    ("High Power", "High"), ("Extreme", None), (MARKUP, None), ("", None), (None, None), (5, None),
])
def test_parse_advice_accepts_only_known_leverage_levels(raw, expected):
    assert parse_advice(json.dumps({"cue": "x", "leverage": raw})).leverage == expected


@pytest.mark.parametrize("raw, expected", [
    (18500, 18500), ("$18,500", 18500), (0, 0), (llm.MAX_TARGET, llm.MAX_TARGET),
    (llm.MAX_TARGET + 1, None), (-1, None), (1e300, None), ("9" * 40, None), ("soon", None),
])
def test_parse_advice_drops_implausible_targets(raw, expected):
    assert parse_advice(json.dumps({"cue": "x", "target": raw})).target == expected


def test_load_context_caps_each_file(tmp_path):
    (tmp_path / "big.md").write_text("x" * (llm.MAX_CONTEXT_FILE_CHARS + 500), encoding="utf-8")
    assert len(load_context(tmp_path)["big.md"]) == llm.MAX_CONTEXT_FILE_CHARS


def test_session_error_toast_is_truncated(wired_notch, fake_session, qtbot):
    fake_session.emit("error", RuntimeError("e" * 5000))
    toast = child(wired_notch, "ToastLabel", QLabel)
    qtbot.waitUntil(lambda: not toast.isHidden(), timeout=1000)
    assert len(toast.text()) <= TOAST_ERROR_CHARS + len("Session error: ")


# --- internal numbers stay internal ----------------------------------------------------------

def test_quote_summary_leaves_out_target_floor_and_concession(notch):
    select_service(notch)
    child(notch, "Lever_scope", QCheckBox).setChecked(True)
    summary = notch.negotiation.quote_summary()
    live = quoter.negotiate(["scope"])
    assert f"${live.current:,}" in summary
    for secret in (f"${quoter.DEFAULT_FLOOR:,}", f"${quoter.DEFAULT_TARGET:,}", f"${live.concession:,}"):
        assert secret not in summary
    for word in ("floor", "target", "conceded"):
        assert word not in summary.lower()


# --- the UI says what is really captured and stored ------------------------------------------

def test_privacy_tab_discloses_where_audio_goes(notch):
    text = child(notch, "PrivacyDisclosure", QLabel).text()
    assert "Groq" in text and "microphone" in text.lower() and "this computer" in text


def test_session_status_does_not_claim_system_audio(wired_notch, fake_session, qtbot):
    for state in ("listening", "muted", "error", "stopped"):
        fake_session.emit("state", state)
        qtbot.waitUntil(lambda: wired_notch.view_expanded.listening_badge.text().lower().endswith(state),
                        timeout=1000)
        assert "system" not in wired_notch.view_expanded.mic_label.text().lower()


def test_standalone_window_does_not_claim_to_listen(notch):
    assert child(notch, "ListeningBadge", QLabel).text() == "● Demo"
    assert "on" not in notch.view_expanded.mic_label.text().lower().split()
    assert "not listening" in notch.copilot.status_label.text().lower()
    mute = child(notch, "MuteBtn", QPushButton)
    mute.click()
    mute.click()
    assert child(notch, "ListeningBadge", QLabel).text() == "● Demo"


def test_deals_tab_title_does_not_promise_a_sync():
    assert "sync" not in TAB_TITLES[TAB_DEALS].lower()


# --- bounded input ---------------------------------------------------------------------------

def test_parse_money_rejects_absurd_amounts():
    assert formatting.parse_money(f"${formatting.MAX_AMOUNT:,}") == formatting.MAX_AMOUNT
    for text in ("9" * 400, str(formatting.MAX_AMOUNT + 1), "1" + "0" * 12 + ".9"):
        with pytest.raises(ValueError):
            formatting.parse_money(text)


def test_store_rejects_deal_values_above_the_cap(store):
    assert store.save_deal("Big", MAX_DEAL_VALUE)
    with pytest.raises(ValueError):
        store.save_deal("Too big", MAX_DEAL_VALUE + 1)
    assert len(store.list_deals()) == 1


def test_deal_inputs_are_length_limited_and_huge_values_save_nothing(make_notch, fake_store):
    window = make_notch(store=fake_store)
    for name in ("DealNameInput", "DealValueInput", "DealActionInput"):
        assert 0 < child(window, name, QLineEdit).maxLength() <= 200
    child(window, "DealValueInput", QLineEdit).setText("9" * 60)
    child(window, "CommitDealBtn", QPushButton).click()
    assert fake_store.deals == []
    assert not child(window, "ToastLabel", QLabel).isHidden()


# --- configuration and files -----------------------------------------------------------------

def test_env_file_is_beside_main_not_in_the_working_directory(monkeypatch, tmp_path):
    import core.config

    assert main_module.ENV_FILE == Path(main_module.__file__).resolve().parent / ".env"

    seen = []

    def spy(env=None, env_file=None):
        seen.append(env_file)
        raise ValueError("stop here")

    monkeypatch.setattr(core.config, "load_settings", spy)
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".env").write_text("ALFRED_DB_PATH=/planted/alfred.db\n", encoding="utf-8")
    assert main_module.main([]) == 2
    assert seen == [main_module.ENV_FILE]


@pytest.mark.skipif(os.name != "posix", reason="POSIX file modes")
def test_database_files_are_private_to_the_user(make_store, tmp_path):
    path = tmp_path / "private" / "alfred.db"
    store = make_store(path)
    store.save_deal("Acme", 18500)
    assert stat.S_IMODE(path.parent.stat().st_mode) == 0o700
    for file in path.parent.iterdir():
        assert stat.S_IMODE(file.stat().st_mode) == 0o600, file.name


# --- quotes reach the database ---------------------------------------------------------------

def test_acting_on_a_quote_records_it(wired_notch, fake_store, fake_session):
    select_service(wired_notch, 0)
    child(wired_notch, "LogDealBtn", QPushButton).click()
    child(wired_notch, "CopyQuoteBtn", QPushButton).click()
    assert len(fake_store.quotes) == 2
    row = fake_store.quotes[0]
    lo, hi, _, _ = quoter.quote(row["services"], row["timeline"], row["retainer"])
    assert row["services"] == [quoter.SERVICES[0]]
    assert (row["lo"], row["hi"]) == (lo, hi)
    assert row["meeting_id"] == fake_session.meeting_id


def test_no_quote_is_recorded_without_a_service_or_a_store(make_notch, fake_store):
    window = make_notch(store=fake_store)
    child(window, "LogDealBtn", QPushButton).click()
    assert fake_store.quotes == []
    standalone = make_notch()
    select_service(standalone)
    child(standalone, "CopyQuoteBtn", QPushButton).click()  # must not raise


def test_a_failing_quote_log_does_not_block_the_user(make_notch, fake_store, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("disk full")

    monkeypatch.setattr(fake_store, "log_quote", boom)
    window = make_notch(store=fake_store)
    select_service(window)
    child(window, "LogDealBtn", QPushButton).click()
    assert window.current_tab() == TAB_DEALS


def test_quote_reaches_a_real_database(make_notch, store):
    window = make_notch(store=store)
    select_service(window, 0)
    child(window, "LogDealBtn", QPushButton).click()
    quotes = store.list_quotes()
    assert len(quotes) == 1 and quotes[0]["services"] == [quoter.SERVICES[0]]


# --- macOS window behaviour ------------------------------------------------------------------

def test_notch_stays_visible_when_another_mac_app_is_active(notch):
    assert notch.testAttribute(Qt.WidgetAttribute.WA_MacAlwaysShowToolWindow)
