"""Saving a form that has not changed since it was saved does not write a second deal."""

import sqlite3

import pytest
from PyQt6.QtWidgets import QLabel, QLineEdit, QPushButton


def save(window, name="CommitDealBtn"):
    window.findChild(QPushButton, name).click()  # a click made in code: the double-click guard passes it
    return window.findChild(QLabel, "ToastLabel").text()


def type_into(window, name, text):
    window.findChild(QLineEdit, name).setText(text)


@pytest.fixture
def window(make_notch, store, fake_session):
    fake_session.meeting_id = store.start_meeting("Acme discovery call")
    return make_notch(store=store, session=fake_session)


def test_a_second_save_of_the_same_form_writes_nothing(window, store):
    seen = []
    window.deal_saved.connect(seen.append)
    assert save(window).startswith("Saved to Deals DB")
    assert save(window).startswith("Already saved")
    assert save(window, "SaveDealBtn").startswith("Already saved")  # the Live copilot tab's button
    assert len(store.list_deals()) == 1 and store.pipeline_summary()["count"] == 1
    assert seen == [store.list_deals()[0]["id"]]


@pytest.mark.parametrize("field, text", [("DealNameInput", "Globex"), ("DealValueInput", "$21,000"),
                                         ("DealActionInput", "Call on Friday")])
def test_a_changed_form_is_a_new_deal(window, store, field, text):
    save(window)
    type_into(window, field, text)
    assert save(window).startswith("Saved to Deals DB")
    assert len(store.list_deals()) == 2


def test_the_same_form_in_another_meeting_is_a_new_deal(window, store, fake_session):
    save(window)
    first = fake_session.meeting_id
    fake_session.meeting_id = store.start_meeting("Globex discovery call")
    assert save(window).startswith("Saved to Deals DB")
    assert [deal["meeting_id"] for deal in store.list_deals()] == [fake_session.meeting_id, first]


def test_a_save_that_failed_is_not_remembered(window, store, monkeypatch):
    real = store.save_deal

    def locked(**deal):
        monkeypatch.setattr(store, "save_deal", real)
        raise sqlite3.OperationalError("database is locked")

    monkeypatch.setattr(store, "save_deal", locked)
    assert save(window).startswith("Could not save")
    assert save(window).startswith("Saved to Deals DB")
    assert len(store.list_deals()) == 1


def test_only_the_last_save_is_remembered(window, store):
    save(window)
    type_into(window, "DealNameInput", "Globex")
    save(window)
    type_into(window, "DealNameInput", "Acme · SaaS MVP Build & Retainer")
    save(window)
    assert len(store.list_deals()) == 3


# --- a new meeting does not inherit the deal saved in the last one ---------------------------

def deal_form(window):
    return window.deals.read()


def fill_and_save(window):
    type_into(window, "DealNameInput", "Globex · website rebuild")
    type_into(window, "DealValueInput", "$9,000")
    type_into(window, "DealActionInput", "Send Globex the SOW")
    window.deals.prob_combo.setCurrentIndex(0)
    window.deals.stage_combo.setCurrentIndex(2)
    save(window)


def test_a_saved_form_is_cleared_when_the_next_meeting_starts(window, fake_session):
    fresh = deal_form(window)
    fill_and_save(window)
    assert window.start_listening()
    assert deal_form(window) == fresh
    assert fresh["name"] == fake_session.title and fresh["next_action"] == ""


def test_save_deal_in_the_next_meeting_does_not_store_the_last_client(window, store, fake_session):
    fill_and_save(window)
    fake_session.meeting_id = store.start_meeting("Initech discovery call")
    window.start_listening()
    save(window, "SaveDealBtn")
    newest = store.list_deals()[0]
    assert newest["meeting_id"] == fake_session.meeting_id
    assert "Globex" not in newest["name"] + newest["next_action"] and newest["value"] != 9000


def test_a_form_edited_after_the_save_is_kept(window):
    fill_and_save(window)
    type_into(window, "DealNameInput", "Initech · typed before the call")
    window.start_listening()
    assert deal_form(window)["name"] == "Initech · typed before the call"


def test_a_form_that_was_never_saved_is_kept(window):
    type_into(window, "DealNameInput", "Globex · not saved yet")
    window.start_listening()
    assert deal_form(window)["name"] == "Globex · not saved yet"


def test_a_start_that_is_refused_keeps_the_saved_form(window, fake_session):
    fill_and_save(window)
    fake_session.state = "stopping"
    assert not window.start_listening()
    assert deal_form(window)["name"] == "Globex · website rebuild"
