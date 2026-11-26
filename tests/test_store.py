"""core/store.py: the local SQLite store, on a temp file per test."""

import gc
import sqlite3
import threading
import warnings
from contextlib import closing
from pathlib import Path

import pytest

from core.store import SCHEMA_VERSION, Store

MEETING_KEYS = {"id", "title", "started_at", "ended_at"}
TRANSCRIPT_KEYS = {"id", "ts", "speaker", "text", "meeting_id"}
ADVICE_KEYS = {"id", "ts", "bullets", "meeting_id"}
DEAL_KEYS = {"id", "ts", "name", "value", "probability", "stage", "next_action", "meeting_id"}

# The schema written by the first prototype (commit c88a452), before meetings and deals existed.
PROTOTYPE_SCHEMA = """
CREATE TABLE IF NOT EXISTS transcripts(id INTEGER PRIMARY KEY, ts REAL, speaker TEXT, text TEXT);
CREATE TABLE IF NOT EXISTS advice(id INTEGER PRIMARY KEY, ts REAL, bullets TEXT);
CREATE TABLE IF NOT EXISTS quotes(id INTEGER PRIMARY KEY, ts REAL, services TEXT,
  timeline TEXT, retainer TEXT, lo INT, hi INT);
"""


def raw(path, sql, params=()):
    """Run one statement on a separate, short-lived connection."""
    with closing(sqlite3.connect(path)) as conn:
        rows = conn.execute(sql, params).fetchall()
        conn.commit()
        return rows


def tables(path):
    return {row[0] for row in raw(path, "SELECT name FROM sqlite_master WHERE type = 'table'")}


def in_thread(func):
    """Run func on another thread and return its result, re-raising what it raised."""
    box = {}

    def run():
        try:
            box["value"] = func()
        except BaseException as exc:
            box["error"] = exc

    thread = threading.Thread(target=run)
    thread.start()
    thread.join(timeout=20)
    assert not thread.is_alive()
    if "error" in box:
        raise box["error"]
    return box["value"]


def unclosed_connection_warnings(action):
    """ResourceWarnings raised by sqlite3 finalizers while `action` runs and its garbage is freed."""
    gc.collect()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        action()
        gc.collect()
    return [w for w in caught if issubclass(w.category, ResourceWarning)]


# --- opening ------------------------------------------------------------------------------

def test_creates_the_database_file_and_tables(store, db_path):
    assert db_path.is_file()
    assert {"meetings", "transcripts", "advice", "quotes", "deals"} <= tables(db_path)


def test_path_is_a_path_object(make_store, tmp_path):
    target = tmp_path / "as-string.db"
    store = make_store(str(target))
    assert isinstance(store.path, Path)
    assert store.path == target


def test_schema_version_is_recorded_in_user_version(store, db_path):
    assert isinstance(SCHEMA_VERSION, int) and SCHEMA_VERSION >= 1
    assert store.schema_version() == SCHEMA_VERSION
    assert raw(db_path, "PRAGMA user_version") == [(SCHEMA_VERSION,)]


def test_database_in_a_missing_subdirectory_is_created(make_store, tmp_path):
    target = tmp_path / "not" / "yet" / "there" / "alfred.db"
    store = make_store(target)
    assert target.is_file()
    assert store.save_deal("Acme", 100) >= 1


def test_wal_mode_is_active(store, db_path):
    store.log_transcript("you", "hello")
    assert raw(db_path, "PRAGMA journal_mode") == [("wal",)]


def test_reopening_keeps_data_and_version(make_store, db_path):
    first = make_store()
    first.save_deal("Acme MVP", 18500, 60)
    first.log_transcript("client", "hello")
    first.close()
    second = make_store()
    assert second.schema_version() == SCHEMA_VERSION
    assert [d["name"] for d in second.list_deals()] == ["Acme MVP"]
    assert [t["text"] for t in second.recent_transcripts()] == ["hello"]


def test_two_stores_on_one_file_see_each_others_writes(make_store):
    writer, reader = make_store(), make_store()
    assert reader.list_deals() == []
    writer.save_deal("Acme", 5000)
    assert [d["name"] for d in reader.list_deals()] == ["Acme"]
    reader.save_deal("Globex", 7000)
    assert [d["name"] for d in writer.list_deals()] == ["Globex", "Acme"]


# --- foreign keys -------------------------------------------------------------------------

def rejects_unknown_meeting(store):
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        store.log_transcript("you", "orphan line", meeting_id=987654)
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        store.save_deal("Orphan deal", 100, meeting_id=987654)
    return True


def test_foreign_keys_are_enforced(store):
    assert rejects_unknown_meeting(store)
    assert store.recent_transcripts() == []
    assert store.list_deals() == []


def test_foreign_keys_are_enforced_on_a_second_threads_connection(store):
    assert in_thread(lambda: rejects_unknown_meeting(store))
    assert store.recent_transcripts() == []
    assert store.list_deals() == []


def test_store_still_works_after_a_rejected_write(store):
    rejects_unknown_meeting(store)
    assert store.log_transcript("you", "still fine") >= 1
    assert [t["text"] for t in store.recent_transcripts()] == ["still fine"]


# --- meetings -----------------------------------------------------------------------------

def test_start_meeting_returns_distinct_ids(store):
    first, second = store.start_meeting("Acme discovery"), store.start_meeting("Globex pricing")
    assert isinstance(first, int) and isinstance(second, int)
    assert first != second


def test_list_meetings_is_newest_first_with_the_documented_keys(store):
    ids = [store.start_meeting(f"Call {n}") for n in range(3)]
    meetings = store.list_meetings()
    assert [m["id"] for m in meetings] == ids[::-1]
    assert [m["title"] for m in meetings] == ["Call 2", "Call 1", "Call 0"]
    for meeting in meetings:
        assert set(meeting) == MEETING_KEYS
        assert meeting["started_at"] is not None
        assert meeting["ended_at"] is None


def test_list_meetings_honours_the_limit(store):
    ids = [store.start_meeting(f"Call {n}") for n in range(5)]
    assert [m["id"] for m in store.list_meetings(limit=2)] == ids[:-3:-1]
    assert store.list_meetings(limit=50)[-1]["id"] == ids[0]


def test_list_meetings_on_an_empty_store(store):
    assert store.list_meetings() == []


def test_end_meeting_sets_ended_at_for_that_meeting_only(store):
    first, second = store.start_meeting("One"), store.start_meeting("Two")
    assert store.end_meeting(first) is None
    by_id = {m["id"]: m for m in store.list_meetings()}
    assert by_id[first]["ended_at"] is not None
    assert by_id[first]["ended_at"] >= by_id[first]["started_at"]
    assert by_id[second]["ended_at"] is None


@pytest.mark.parametrize("title", ["", "   "])
def test_blank_meeting_title_is_rejected(store, title):
    with pytest.raises(ValueError):
        store.start_meeting(title)
    assert store.list_meetings() == []


# --- transcripts --------------------------------------------------------------------------

def test_log_transcript_and_read_it_back(store):
    meeting = store.start_meeting("Acme")
    row_id = store.log_transcript("client", "Could you build it in six weeks?", meeting_id=meeting)
    assert isinstance(row_id, int)
    (row,) = store.recent_transcripts()
    assert set(row) == TRANSCRIPT_KEYS
    assert (row["id"], row["speaker"], row["text"], row["meeting_id"]) == (
        row_id, "client", "Could you build it in six weeks?", meeting)
    assert row["ts"] is not None


def test_positional_log_transcript_still_works(store):
    store.log_transcript("you", "We can start Monday.")
    (row,) = store.recent_transcripts()
    assert (row["speaker"], row["text"], row["meeting_id"]) == ("you", "We can start Monday.", None)


def test_recent_transcripts_are_oldest_to_newest_within_the_limit(store):
    for n in range(5):
        store.log_transcript("you", f"line {n}")
    assert [t["text"] for t in store.recent_transcripts()] == [f"line {n}" for n in range(5)]
    assert [t["text"] for t in store.recent_transcripts(limit=3)] == ["line 2", "line 3", "line 4"]
    assert [t["text"] for t in store.recent_transcripts(1)] == ["line 4"]


def test_recent_transcripts_filter_by_meeting(store):
    acme, globex = store.start_meeting("Acme"), store.start_meeting("Globex")
    store.log_transcript("client", "acme one", acme)
    store.log_transcript("client", "globex one", globex)
    store.log_transcript("you", "acme two", acme)
    store.log_transcript("you", "no meeting")
    assert [t["text"] for t in store.recent_transcripts(meeting_id=acme)] == ["acme one", "acme two"]
    assert [t["text"] for t in store.recent_transcripts(meeting_id=globex)] == ["globex one"]
    assert len(store.recent_transcripts()) == 4


def test_recent_transcripts_on_an_empty_store(store):
    assert store.recent_transcripts() == []


@pytest.mark.parametrize("text", ["", "   "])
def test_blank_transcript_text_is_rejected(store, text):
    with pytest.raises(ValueError):
        store.log_transcript("you", text)
    assert store.recent_transcripts() == []


def test_unicode_text_round_trips(store):
    text = "Budget is €18,500 — “six weeks”, d'accord? 日本語"
    store.log_transcript("client", text)
    assert store.recent_transcripts()[0]["text"] == text


# --- advice -------------------------------------------------------------------------------

def test_latest_advice_is_none_on_an_empty_store(store):
    assert store.latest_advice() is None


def test_log_advice_and_read_it_back(store):
    meeting = store.start_meeting("Acme")
    bullets = ["Hold at $18,500", "Trade scope, not price", 'Ask: "what is driving six weeks?"']
    row_id = store.log_advice(bullets, meeting_id=meeting)
    assert isinstance(row_id, int)
    advice = store.latest_advice()
    assert set(advice) == ADVICE_KEYS
    assert advice["bullets"] == bullets
    assert (advice["id"], advice["meeting_id"]) == (row_id, meeting)


def test_positional_log_advice_still_works(store):
    store.log_advice(["Anchor high", "Stay quiet after the number"])
    advice = store.latest_advice()
    assert advice["bullets"] == ["Anchor high", "Stay quiet after the number"]
    assert advice["meeting_id"] is None


def test_latest_advice_returns_the_newest_and_filters_by_meeting(store):
    acme, globex, quiet = (store.start_meeting(t) for t in ("Acme", "Globex", "Quiet"))
    store.log_advice(["acme old"], acme)
    store.log_advice(["acme new"], acme)
    store.log_advice(["globex only"], globex)
    assert store.latest_advice()["bullets"] == ["globex only"]
    assert store.latest_advice(meeting_id=acme)["bullets"] == ["acme new"]
    assert store.latest_advice(globex)["bullets"] == ["globex only"]
    assert store.latest_advice(meeting_id=quiet) is None


# --- quotes -------------------------------------------------------------------------------

def test_log_quote_and_read_it_back(store):
    meeting = store.start_meeting("Acme")
    services = ["FastAPI backend", "Web application"]
    row_id = store.log_quote(services, "4–6 weeks", "3 months", 19500, 25350, meeting_id=meeting)
    assert isinstance(row_id, int)
    (quote,) = store.list_quotes()
    assert quote["services"] == services
    assert (quote["timeline"], quote["retainer"]) == ("4–6 weeks", "3 months")
    assert (quote["lo"], quote["hi"]) == (19500, 25350)


def test_list_quotes_is_newest_first_and_honours_the_limit(store):
    for n in range(4):
        store.log_quote(["Web application"], "2–4 weeks", "None", 5000 + n, 6500 + n)
    assert [q["lo"] for q in store.list_quotes()] == [5003, 5002, 5001, 5000]
    assert [q["lo"] for q in store.list_quotes(limit=2)] == [5003, 5002]


def test_quote_with_a_single_service_keeps_a_list(store):
    store.log_quote(["3D rendering"], "8+ weeks", "6 months", 11600, 15080)
    assert store.list_quotes()[0]["services"] == ["3D rendering"]


def test_list_quotes_on_an_empty_store(store):
    assert store.list_quotes() == []


# --- deals --------------------------------------------------------------------------------

def test_save_deal_with_defaults(store):
    deal_id = store.save_deal("Acme SaaS MVP", 18500)
    assert isinstance(deal_id, int)
    (deal,) = store.list_deals()
    assert set(deal) == DEAL_KEYS
    assert deal["id"] == deal_id
    assert (deal["name"], deal["value"]) == ("Acme SaaS MVP", 18500)
    assert (deal["probability"], deal["stage"]) == (50, "Negotiation / Scoping")
    assert (deal["next_action"], deal["meeting_id"]) == ("", None)
    assert deal["ts"] is not None


def test_save_deal_with_every_field(store):
    meeting = store.start_meeting("Acme")
    store.save_deal("Acme SaaS MVP", 16000, probability=75, stage="Proposal Sent",
                    next_action="Send SOW by Friday", meeting_id=meeting)
    (deal,) = store.list_deals()
    assert (deal["value"], deal["probability"], deal["stage"]) == (16000, 75, "Proposal Sent")
    assert (deal["next_action"], deal["meeting_id"]) == ("Send SOW by Friday", meeting)


def test_save_deal_accepts_positional_arguments_in_contract_order(store):
    store.save_deal("Globex", 9000, 25, "Discovery", "Book a follow-up")
    (deal,) = store.list_deals()
    assert (deal["name"], deal["value"], deal["probability"], deal["stage"], deal["next_action"]) == (
        "Globex", 9000, 25, "Discovery", "Book a follow-up")


def test_list_deals_is_newest_first(store):
    ids = [store.save_deal(f"Deal {n}", 1000 * n) for n in range(4)]
    assert [d["id"] for d in store.list_deals()] == ids[::-1]


@pytest.mark.parametrize("probability", [0, 100])
def test_probability_bounds_are_inclusive(store, probability):
    store.save_deal("Edge", 0, probability)
    (deal,) = store.list_deals()
    assert (deal["value"], deal["probability"]) == (0, probability)


@pytest.mark.parametrize("kwargs", [
    {"name": "", "value": 100},
    {"name": "   ", "value": 100},
    {"name": "Acme", "value": -1},
    {"name": "Acme", "value": 100, "probability": -1},
    {"name": "Acme", "value": 100, "probability": 101},
])
def test_invalid_deals_are_rejected_and_nothing_is_saved(store, kwargs):
    with pytest.raises(ValueError):
        store.save_deal(**kwargs)
    assert store.list_deals() == []
    assert store.pipeline_summary()["count"] == 0


def test_pipeline_summary_on_an_empty_store(store):
    assert store.pipeline_summary() == {"count": 0, "total": 0, "weighted": 0}


def test_pipeline_summary_totals_and_weights(store):
    store.save_deal("Acme", 18500, 60)
    store.save_deal("Globex", 10000, 25)
    store.save_deal("Long shot", 4000, 0)
    summary = store.pipeline_summary()
    assert summary == {"count": 3, "total": 32500, "weighted": 13600}
    assert all(type(summary[key]) is int for key in ("count", "total", "weighted"))


def test_pipeline_summary_rounds_the_weighted_total(store):
    store.save_deal("Odd", 1001, 33)  # 330.33
    assert store.pipeline_summary()["weighted"] == 330
    store.save_deal("Odd too", 1002, 33)  # running total 660.99
    assert store.pipeline_summary()["weighted"] == 661


# --- SQL safety ---------------------------------------------------------------------------

def test_sql_injection_attempts_are_stored_as_plain_text(store, db_path):
    hostile = "Robert'); DROP TABLE deals; --"
    store.save_deal(hostile, 100, 50, "x' OR '1'='1", '"; DELETE FROM deals; --')
    store.log_transcript("client'; DROP TABLE transcripts; --", "'; DROP TABLE advice; --")
    store.log_advice(["'; DROP TABLE quotes; --"])
    store.start_meeting("'); DROP TABLE meetings; --")
    store.log_quote(["' OR 1=1 --"], "'; DROP TABLE quotes; --", "None", 1, 2)

    assert {"meetings", "transcripts", "advice", "quotes", "deals"} <= tables(db_path)
    (deal,) = store.list_deals()
    assert (deal["name"], deal["stage"], deal["next_action"]) == (
        hostile, "x' OR '1'='1", '"; DELETE FROM deals; --')
    (line,) = store.recent_transcripts()
    assert (line["speaker"], line["text"]) == (
        "client'; DROP TABLE transcripts; --", "'; DROP TABLE advice; --")
    assert store.latest_advice()["bullets"] == ["'; DROP TABLE quotes; --"]
    assert store.list_meetings()[0]["title"] == "'); DROP TABLE meetings; --"
    assert store.list_quotes()[0]["services"] == ["' OR 1=1 --"]


def test_hostile_meeting_id_cannot_widen_a_query(store):
    meeting = store.start_meeting("Acme")
    store.log_transcript("you", "private line", meeting)
    assert store.recent_transcripts(meeting_id="1 OR 1=1") == []
    assert store.latest_advice(meeting_id="0 OR 1=1") is None


# --- threads ------------------------------------------------------------------------------

def test_a_second_thread_can_write_and_read(store):
    store.log_transcript("you", "from the main thread")

    def work():
        store.log_transcript("client", "from the worker thread")
        store.save_deal("Worker deal", 4200)
        return [t["text"] for t in store.recent_transcripts()], store.schema_version()

    texts, version = in_thread(work)
    assert texts == ["from the main thread", "from the worker thread"]
    assert version == SCHEMA_VERSION
    assert [d["name"] for d in store.list_deals()] == ["Worker deal"]


def test_concurrent_writers_lose_no_rows(store):
    writers, rows_each = 4, 40
    meeting = store.start_meeting("Busy call")
    start = threading.Barrier(writers)
    errors = []

    def write(worker):
        try:
            start.wait(timeout=10)
            for n in range(rows_each):
                store.log_transcript(f"speaker-{worker}", f"w{worker}-line{n}", meeting)
                store.save_deal(f"w{worker}-deal{n}", n, worker)
        except BaseException as exc:
            errors.append(exc)

    threads = [threading.Thread(target=write, args=(w,)) for w in range(writers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=30)
    assert not any(thread.is_alive() for thread in threads)
    assert errors == []

    lines = store.recent_transcripts(limit=10_000)
    expected = {f"w{w}-line{n}" for w in range(writers) for n in range(rows_each)}
    assert {line["text"] for line in lines} == expected
    assert len(lines) == len({line["id"] for line in lines}) == writers * rows_each
    for worker in range(writers):  # each writer's own lines stay in the order it wrote them
        mine = [line["text"] for line in lines if line["speaker"] == f"speaker-{worker}"]
        assert mine == [f"w{worker}-line{n}" for n in range(rows_each)]
    deals = store.list_deals()
    assert len(deals) == len({deal["id"] for deal in deals}) == writers * rows_each
    assert store.pipeline_summary()["count"] == writers * rows_each


def test_reader_thread_sees_rows_written_while_it_was_open(store):
    ready, written = threading.Event(), threading.Event()
    seen = {}

    def read():
        seen["before"] = len(store.recent_transcripts())
        ready.set()
        assert written.wait(timeout=10)
        seen["after"] = len(store.recent_transcripts())

    reader = threading.Thread(target=read)
    reader.start()
    assert ready.wait(timeout=10)
    store.log_transcript("you", "written after the reader's first query")
    written.set()
    reader.join(timeout=10)
    assert not reader.is_alive()
    assert seen == {"before": 0, "after": 1}


# --- migration from the first prototype's schema ------------------------------------------

@pytest.fixture
def prototype_db(db_path):
    """A database exactly as the first prototype wrote it: three tables, no meeting_id, version 0."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.executescript(PROTOTYPE_SCHEMA)
        conn.execute("INSERT INTO transcripts VALUES(NULL,?,?,?)",
                     (1700000001.5, "client", "Could you build it in six weeks?"))
        conn.execute("INSERT INTO transcripts VALUES(NULL,?,?,?)",
                     (1700000002.5, "you", "Yes, for a focused MVP."))
        conn.execute("INSERT INTO advice VALUES(NULL,?,?)",
                     (1700000003.5, "Hold at $18,500" + chr(10) + "Trade scope, not price"))
        conn.execute("INSERT INTO quotes VALUES(NULL,?,?,?,?,?,?)",
                     (1700000004.5, '["FastAPI backend", "Web application"]', "4–6 weeks",
                      "3 months", 19500, 25350))
        conn.commit()
    assert raw(db_path, "PRAGMA user_version") == [(0,)]
    assert tables(db_path) == {"transcripts", "advice", "quotes"}
    return db_path


def test_prototype_database_opens_and_is_upgraded(prototype_db, make_store):
    store = make_store()
    assert store.schema_version() == SCHEMA_VERSION
    assert raw(prototype_db, "PRAGMA user_version") == [(SCHEMA_VERSION,)]
    assert {"meetings", "deals", "transcripts", "advice", "quotes"} <= tables(prototype_db)
    assert raw(prototype_db, "PRAGMA journal_mode") == [("wal",)]


def test_prototype_rows_survive_the_upgrade(prototype_db, make_store):
    store = make_store()
    lines = store.recent_transcripts()
    assert [(t["speaker"], t["text"], t["ts"], t["meeting_id"]) for t in lines] == [
        ("client", "Could you build it in six weeks?", 1700000001.5, None),
        ("you", "Yes, for a focused MVP.", 1700000002.5, None),
    ]
    advice = store.latest_advice()
    assert advice["bullets"] == ["Hold at $18,500", "Trade scope, not price"]
    assert (advice["ts"], advice["meeting_id"]) == (1700000003.5, None)
    (quote,) = store.list_quotes()
    assert quote["services"] == ["FastAPI backend", "Web application"]
    assert (quote["timeline"], quote["retainer"], quote["lo"], quote["hi"]) == (
        "4–6 weeks", "3 months", 19500, 25350)
    assert store.list_meetings() == [] and store.list_deals() == []


def test_upgraded_database_accepts_new_writes_next_to_old_rows(prototype_db, make_store):
    store = make_store()
    meeting = store.start_meeting("Follow-up call")
    store.log_transcript("client", "One more question.", meeting)
    store.log_advice(["Offer the retainer"], meeting)
    store.log_quote(["3D rendering"], "8+ weeks", "None", 8000, 10400, meeting)
    store.save_deal("Acme MVP", 18500, 60, meeting_id=meeting)

    assert [t["text"] for t in store.recent_transcripts()] == [
        "Could you build it in six weeks?", "Yes, for a focused MVP.", "One more question."]
    assert [t["text"] for t in store.recent_transcripts(meeting_id=meeting)] == ["One more question."]
    assert store.latest_advice()["bullets"] == ["Offer the retainer"]
    assert [q["lo"] for q in store.list_quotes()] == [8000, 19500]
    assert store.pipeline_summary() == {"count": 1, "total": 18500, "weighted": 11100}
    with pytest.raises((sqlite3.IntegrityError, ValueError)):
        store.log_transcript("you", "orphan", meeting_id=424242)


def test_upgrade_happens_once(prototype_db, make_store):
    make_store().close()
    again = make_store()
    assert again.schema_version() == SCHEMA_VERSION
    assert len(again.recent_transcripts()) == 2
    assert len(again.list_quotes()) == 1
    assert raw(prototype_db, "SELECT COUNT(*) FROM advice") == [(1,)]


def test_empty_prototype_database_is_upgraded_too(db_path, make_store):
    with closing(sqlite3.connect(db_path)) as conn:
        conn.executescript(PROTOTYPE_SCHEMA)
        conn.commit()
    store = make_store()
    assert store.schema_version() == SCHEMA_VERSION
    assert store.recent_transcripts() == [] and store.latest_advice() is None
    assert store.save_deal("First deal", 1) >= 1


# --- closing ------------------------------------------------------------------------------

def test_close_is_idempotent(db_path):
    store = Store(db_path)
    store.save_deal("Acme", 100)
    assert store.close() is None
    store.close()
    store.close()
    assert raw(db_path, "SELECT name, value FROM deals") == [("Acme", 100)]


def test_context_manager_returns_the_store_and_closes_it(db_path):
    def use():
        with Store(db_path) as store:
            assert isinstance(store, Store)
            store.log_transcript("you", "inside the with block")

    assert unclosed_connection_warnings(use) == []
    assert raw(db_path, "SELECT text FROM transcripts") == [("inside the with block",)]


def test_context_manager_closes_when_the_block_raises(db_path):
    def use():
        with pytest.raises(RuntimeError, match="boom"):
            with Store(db_path) as store:
                store.save_deal("Saved before the error", 1)
                raise RuntimeError("boom")

    assert unclosed_connection_warnings(use) == []
    assert raw(db_path, "SELECT name FROM deals") == [("Saved before the error",)]


def test_close_releases_the_connections_of_every_thread(db_path):
    def use():
        store = Store(db_path)
        store.log_transcript("you", "main thread")
        for worker in range(3):
            in_thread(lambda: store.log_transcript("client", f"worker {worker}"))
        store.close()

    assert unclosed_connection_warnings(use) == []
    assert raw(db_path, "SELECT COUNT(*) FROM transcripts") == [(4,)]


def test_close_from_another_thread_than_the_one_that_opened_it(db_path):
    def use():
        store = Store(db_path)
        store.save_deal("Opened on the main thread", 1)
        in_thread(store.close)

    assert unclosed_connection_warnings(use) == []


def test_database_file_can_be_reopened_after_close(db_path):
    with Store(db_path) as first:
        first.save_deal("Acme", 100)
    with Store(db_path) as second:
        assert [d["name"] for d in second.list_deals()] == ["Acme"]


def test_the_leak_detector_itself_notices_an_unclosed_connection(db_path):
    def leak():
        conn = sqlite3.connect(db_path)
        conn.execute("SELECT 1").fetchall()
        del conn

    assert len(unclosed_connection_warnings(leak)) == 1
