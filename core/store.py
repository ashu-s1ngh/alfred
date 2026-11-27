"""Local SQLite store: meetings, transcripts, advice, quotes and deals.

One connection per thread. Connections are opened with check_same_thread=False only so
that close() can close them from any thread; each one is still used by a single thread,
and a per-connection lock keeps close() from interrupting a statement.
"""

import json
import os
import sqlite3
import threading
import time
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

BUSY_TIMEOUT_SECONDS = 5.0
MAX_DEAL_VALUE = 10**12

# Each entry upgrades the schema by one version and records it in the same transaction.
# Version 0 is either an empty file or a database from the first prototype, which already
# has the three version-1 tables.
_MIGRATIONS: tuple[tuple[str, ...], ...] = (
    (
        "CREATE TABLE IF NOT EXISTS transcripts(id INTEGER PRIMARY KEY,"
        " ts REAL, speaker TEXT, text TEXT)",
        "CREATE TABLE IF NOT EXISTS advice(id INTEGER PRIMARY KEY, ts REAL, bullets TEXT)",
        "CREATE TABLE IF NOT EXISTS quotes(id INTEGER PRIMARY KEY, ts REAL, services TEXT,"
        " timeline TEXT, retainer TEXT, lo INT, hi INT)",
        "PRAGMA user_version = 1",
    ),
    (
        "CREATE TABLE meetings(id INTEGER PRIMARY KEY, title TEXT NOT NULL,"
        " started_at REAL NOT NULL, ended_at REAL)",
        "CREATE TABLE deals(id INTEGER PRIMARY KEY, ts REAL NOT NULL, name TEXT NOT NULL,"
        " value INTEGER NOT NULL CHECK(value >= 0),"
        " probability INTEGER NOT NULL CHECK(probability BETWEEN 0 AND 100),"
        " stage TEXT NOT NULL, next_action TEXT NOT NULL DEFAULT '',"
        " meeting_id INTEGER REFERENCES meetings(id))",
        "ALTER TABLE transcripts ADD COLUMN meeting_id INTEGER REFERENCES meetings(id)",
        "ALTER TABLE advice ADD COLUMN meeting_id INTEGER REFERENCES meetings(id)",
        "ALTER TABLE quotes ADD COLUMN meeting_id INTEGER REFERENCES meetings(id)",
        "CREATE INDEX transcripts_meeting ON transcripts(meeting_id)",
        "CREATE INDEX advice_meeting ON advice(meeting_id)",
        "PRAGMA user_version = 2",
    ),
)
SCHEMA_VERSION = len(_MIGRATIONS)


@dataclass
class _Handle:
    conn: sqlite3.Connection
    thread: threading.Thread
    lock: threading.Lock = field(default_factory=threading.Lock)


def _open(path: Path) -> sqlite3.Connection:
    # PRAGMAs and the migration need autocommit mode: inside a transaction WAL is refused
    # and foreign_keys is silently ignored.
    conn = sqlite3.connect(path, timeout=BUSY_TIMEOUT_SECONDS, autocommit=True,
                           check_same_thread=False)
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        _migrate(conn)
        conn.row_factory = sqlite3.Row
        conn.autocommit = False
    except BaseException:
        conn.close()
        raise
    return conn


def _version(conn: sqlite3.Connection) -> int:
    return conn.execute("PRAGMA user_version").fetchone()[0]


def _migrate(conn: sqlite3.Connection) -> None:
    if _version(conn) == SCHEMA_VERSION:
        return
    conn.execute("BEGIN IMMEDIATE")
    try:
        version = _version(conn)
        if version > SCHEMA_VERSION:
            raise RuntimeError(
                f"database schema version {version} is newer than this app ({SCHEMA_VERSION})")
        for statements in _MIGRATIONS[version:]:
            for sql in statements:
                conn.execute(sql)
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise


def _text(value: object, what: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} must not be blank")
    return value.strip()


def _whole(value: object, what: str, high: int | None = None) -> int:
    valid = isinstance(value, int) and not isinstance(value, bool) and value >= 0
    if not valid or (high is not None and value > high):
        limit = "0 or more" if high is None else f"from 0 to {high}"
        raise ValueError(f"{what} must be a whole number {limit}")
    return value


def _services(text: str | None) -> list[str]:
    try:
        value = json.loads(text or "[]")
    except ValueError:
        return [text]
    return [str(item) for item in value] if isinstance(value, list) else [str(value)]


class Store:
    def __init__(self, path: str | os.PathLike = "alfred.db"):
        if str(path) == ":memory:":
            raise ValueError("Store needs a file path: every thread opens its own connection")
        self.path = Path(path)
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        if os.name == "posix":
            os.close(os.open(self.path, os.O_CREAT | os.O_RDWR, 0o600))
        self._local = threading.local()
        self._lock = threading.Lock()
        # One writer at a time in this process. SQLite allows a single writer anyway, and before
        # 3.51.3 two connections that write or checkpoint at the same instant can corrupt a WAL file.
        self._write_lock = threading.Lock()
        self._handles: list[_Handle] = []
        self._closed = False
        with self._connection():
            pass

    def close(self) -> None:
        with self._lock:
            self._closed = True
            handles, self._handles = self._handles, []
        for handle in handles:
            with handle.lock:
                handle.conn.close()

    def __enter__(self) -> "Store":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def schema_version(self) -> int:
        with self._connection() as conn:
            try:
                return _version(conn)
            finally:
                conn.rollback()

    # --- meetings

    def start_meeting(self, title: str) -> int:
        return self._write("INSERT INTO meetings(title, started_at) VALUES(?, ?)",
                           (_text(title, "meeting title"), time.time()))

    def end_meeting(self, meeting_id: int, ended_at: float | None = None) -> None:
        """`ended_at` is for an end that could not be written when it happened. The first end wins."""
        self._write("UPDATE meetings SET ended_at = ? WHERE id = ? AND ended_at IS NULL",
                    (time.time() if ended_at is None else ended_at, meeting_id))

    def list_meetings(self, limit: int = 20) -> list[dict]:
        return self._read("SELECT id, title, started_at, ended_at FROM meetings"
                          " ORDER BY id DESC LIMIT ?", (max(0, limit),))

    # --- transcripts, advice, quotes

    def log_transcript(self, speaker: str, text: str, meeting_id: int | None = None) -> int:
        return self._write(
            "INSERT INTO transcripts(ts, speaker, text, meeting_id) VALUES(?, ?, ?, ?)",
            (time.time(), speaker, _text(text, "transcript text"), meeting_id))

    def log_advice(self, bullets: Iterable[str], meeting_id: int | None = None) -> int:
        bullets = [bullets] if isinstance(bullets, str) else bullets
        lines = [" ".join(str(bullet).split()) for bullet in bullets]
        return self._write("INSERT INTO advice(ts, bullets, meeting_id) VALUES(?, ?, ?)",
                           (time.time(), "\n".join(line for line in lines if line), meeting_id))

    def log_quote(self, services: Iterable[str], timeline: str, retainer: str, lo: int, hi: int,
                  meeting_id: int | None = None) -> int:
        services = [services] if isinstance(services, str) else list(services)
        _whole(lo, "quote low")
        _whole(hi, "quote high")
        if lo > hi:
            raise ValueError("quote low must not be above quote high")
        return self._write(
            "INSERT INTO quotes(ts, services, timeline, retainer, lo, hi, meeting_id)"
            " VALUES(?, ?, ?, ?, ?, ?, ?)",
            (time.time(), json.dumps(services, ensure_ascii=False), timeline, retainer, lo, hi,
             meeting_id))

    def recent_transcripts(self, limit: int = 20, meeting_id: int | None = None) -> list[dict]:
        rows = self._read(
            "SELECT id, ts, speaker, text, meeting_id FROM transcripts"
            " WHERE ?1 IS NULL OR meeting_id = ?1 ORDER BY id DESC LIMIT ?2",
            (meeting_id, max(0, limit)))
        return rows[::-1]

    def latest_advice(self, meeting_id: int | None = None) -> dict | None:
        rows = self._read(
            "SELECT id, ts, bullets, meeting_id FROM advice"
            " WHERE ?1 IS NULL OR meeting_id = ?1 ORDER BY id DESC LIMIT 1", (meeting_id,))
        if not rows:
            return None
        row = rows[0]
        row["bullets"] = row["bullets"].split("\n") if row["bullets"] else []
        return row

    def list_quotes(self, limit: int = 20) -> list[dict]:
        rows = self._read(
            "SELECT id, ts, services, timeline, retainer, lo, hi, meeting_id FROM quotes"
            " ORDER BY id DESC LIMIT ?", (max(0, limit),))
        for row in rows:
            row["services"] = _services(row["services"])
        return rows

    # --- deals

    def save_deal(self, name: str, value: int, probability: int = 50,
                  stage: str = "Negotiation / Scoping", next_action: str = "",
                  meeting_id: int | None = None) -> int:
        return self._write(
            "INSERT INTO deals(ts, name, value, probability, stage, next_action, meeting_id)"
            " VALUES(?, ?, ?, ?, ?, ?, ?)",
            (time.time(), _text(name, "deal name"), _whole(value, "deal value", MAX_DEAL_VALUE),
             _whole(probability, "probability", 100), _text(stage, "deal stage"),
             (next_action or "").strip(), meeting_id))

    def list_deals(self) -> list[dict]:
        return self._read("SELECT id, ts, name, value, probability, stage, next_action,"
                          " meeting_id FROM deals ORDER BY id DESC")

    def pipeline_summary(self) -> dict:
        row = self._read("SELECT COUNT(*) AS count, COALESCE(SUM(value), 0) AS total,"
                         " COALESCE(SUM(value * probability), 0) AS weighted FROM deals")[0]
        row["weighted"] = round(row["weighted"] / 100)
        return row

    # --- connections

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        handle = getattr(self._local, "handle", None)
        if handle is None:
            handle = self._local.handle = self._register()
        with handle.lock:
            if self._closed:
                raise sqlite3.ProgrammingError("Store is closed")
            yield handle.conn

    def _register(self) -> _Handle:
        with self._lock:
            if self._closed:
                raise sqlite3.ProgrammingError("Store is closed")
            for handle in [h for h in self._handles if not h.thread.is_alive()]:
                handle.conn.close()
                self._handles.remove(handle)
            handle = _Handle(_open(self.path), threading.current_thread())
            self._handles.append(handle)
            return handle

    def _write(self, sql: str, params: tuple) -> int:
        with self._connection() as conn, self._write_lock, conn:
            return conn.execute(sql, params).lastrowid

    def _read(self, sql: str, params: tuple = ()) -> list[dict]:
        # The rollback ends the read transaction so the next read sees fresh data.
        with self._connection() as conn:
            try:
                return [dict(row) for row in conn.execute(sql, params)]
            finally:
                conn.rollback()
