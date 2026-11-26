# core/store.py — SQLite, written by notch, read by dashboard later
import sqlite3, time
class Store:
    def __init__(self, path="alfred.db"):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
          CREATE TABLE IF NOT EXISTS transcripts(id INTEGER PRIMARY KEY,
            ts REAL, speaker TEXT, text TEXT);
          CREATE TABLE IF NOT EXISTS advice(id INTEGER PRIMARY KEY,
            ts REAL, bullets TEXT);
          CREATE TABLE IF NOT EXISTS quotes(id INTEGER PRIMARY KEY,
            ts REAL, services TEXT, timeline TEXT, retainer TEXT,
            lo INT, hi INT);
        """)
    def log_transcript(self, sp, tx):
        self.db.execute("INSERT INTO transcripts VALUES(NULL,?,?,?)",
                        (time.time(), sp, tx)); self.db.commit()
    def log_advice(self, bullets):
        self.db.execute("INSERT INTO advice VALUES(NULL,?,?)",
                        (time.time(), "\n".join(bullets))); self.db.commit()