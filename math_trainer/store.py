"""One local learner. Only assessment state crosses the storage boundary."""

import sqlite3
from contextlib import closing, contextmanager
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path

from .items import Item
from .practice import Attempt, Stage, start


class Stale(Exception):
    """Another tab has changed the active session."""


@dataclass(frozen=True)
class Session:
    area: str | None
    remaining: int
    id: int = 0
    version: int = 0
    quick: bool = False
    attempt_id: int = 0
    attempt: Attempt | None = None

    def available(self, bank: dict[str, Item]) -> bool:
        item = bank.get(self.attempt.item_id)
        return bool(item and item.revision == self.attempt.revision)


@dataclass(frozen=True)
class Entry:
    session_id: int
    quick: bool
    attempt: Attempt
    started: datetime
    ended: datetime | None
    status: str
    guided_at: datetime | None = None


SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY, area TEXT, remaining INTEGER, quick INTEGER,
    version INTEGER DEFAULT 0, active INTEGER DEFAULT 1
);
CREATE UNIQUE INDEX IF NOT EXISTS one_active ON sessions(active) WHERE active=1;
CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY, session_id INTEGER, item_id TEXT, revision INTEGER,
    minutes INTEGER, started TEXT, ended TEXT, status TEXT, phase TEXT, screen TEXT, feedback TEXT
);
CREATE TABLE IF NOT EXISTS stages (
    attempt_id INTEGER, phase TEXT, hints INTEGER, commitment TEXT,
    first_check TEXT, last_check TEXT, retries INTEGER, result TEXT,
    PRIMARY KEY (attempt_id, phase)
);
CREATE TABLE IF NOT EXISTS guidance (
    contrast_id INTEGER PRIMARY KEY, viewed TEXT NOT NULL
);
"""


def _attempt(db, row):
    stages = db.execute("SELECT * FROM stages WHERE attempt_id=? ORDER BY rowid", (row["id"],))
    return Attempt(row["item_id"], row["revision"], row["phase"],
                   {s["phase"]: Stage(*tuple(s)[2:]) for s in stages},
                   row["screen"], row["feedback"])


def _write_stages(db, attempt_id, attempt):
    db.executemany("INSERT OR REPLACE INTO stages VALUES(?,?,?,?,?,?,?,?)", [
        (attempt_id, phase, s.hints, s.commitment, s.first_check, s.last_check, s.retries, s.result)
        for phase, s in attempt.stages.items()
    ])


def _attach(db, session, item, now):
    if item.minutes > session.remaining or (session.area and session.area != item.area):
        raise ValueError("Exercise does not fit the session")
    attempt = start(item)
    cursor = db.execute("""
        INSERT INTO attempts(session_id,item_id,revision,minutes,started,status,phase,screen)
        VALUES(?,?,?,?,?,'active',?,?)
    """, (session.id, item.id, item.revision, item.minutes, now.isoformat(),
          attempt.phase, attempt.screen))
    _write_stages(db, cursor.lastrowid, attempt)
    return replace(session, attempt_id=cursor.lastrowid, attempt=attempt)


def _claim(db, session, expected_version):
    result = db.execute("""
        UPDATE sessions SET version=version+1 WHERE id=? AND version=? AND active=1
    """, (session.id, expected_version))
    if not result.rowcount:
        raise Stale


class Store:
    def __init__(self, path: Path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.executescript(SCHEMA)

    @contextmanager
    def _connect(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.row_factory = sqlite3.Row
            db.execute("BEGIN")
            yield db

    def begin(self, area, minutes, now, *, item: Item, quick=False) -> Session:
        with self._connect() as db:
            # Starting a fresh session can dismiss a summary, never an unfinished attempt.
            db.execute("""UPDATE sessions SET active=0 WHERE active=1 AND NOT EXISTS
                         (SELECT 1 FROM attempts WHERE session_id=sessions.id AND status='active')""")
            if db.execute("SELECT 1 FROM sessions WHERE active=1").fetchone():
                raise Stale
            cursor = db.execute("INSERT INTO sessions(area,remaining,quick) VALUES(?,?,?)",
                                (area, minutes, quick))
            return _attach(db, Session(area, minutes, cursor.lastrowid, quick=quick), item, now)

    def resume(self) -> Session | None:
        with self._connect() as db:
            session = db.execute("SELECT * FROM sessions WHERE active=1").fetchone()
            if session:
                row = db.execute("SELECT * FROM attempts WHERE session_id=? ORDER BY id DESC LIMIT 1",
                                 (session["id"],)).fetchone()
                return Session(session["area"], session["remaining"], session["id"],
                               session["version"], bool(session["quick"]), row["id"], _attempt(db, row))

    def save(self, session: Session, expected_version: int, now: datetime) -> Session:
        a = session.attempt
        finished = a.screen == "finished"
        with self._connect() as db:
            _claim(db, session, expected_version)
            row = db.execute("""
                UPDATE attempts SET phase=?,screen=?,feedback=?,status=?,ended=?
                WHERE id=? AND session_id=? AND status='active' AND item_id=? AND revision=?
                RETURNING minutes
            """, (a.phase, a.screen, a.feedback, "finished" if finished else "active",
                  now.isoformat() if finished else None, session.attempt_id, session.id,
                  a.item_id, a.revision)).fetchone()
            if not row:
                raise Stale
            _write_stages(db, session.attempt_id, a)
            remaining = session.remaining
            if finished:
                remaining -= row["minutes"]
                db.execute("UPDATE sessions SET remaining=? WHERE id=?", (remaining, session.id))
            return replace(session, remaining=remaining, version=expected_version + 1)

    def another(self, session, item, now) -> Session:
        if session.attempt.screen != "finished" or session.quick:
            raise ValueError("Finish the current session first")
        with self._connect() as db:
            _claim(db, session, session.version)
            return _attach(db, replace(session, version=session.version + 1), item, now)

    def end(self, session, now):
        with self._connect() as db:
            _claim(db, session, session.version)
            db.execute("UPDATE sessions SET active=0 WHERE id=?", (session.id,))
            db.execute("""UPDATE attempts SET status='abandoned', ended=?
                          WHERE session_id=? AND status='active'""", (now.isoformat(), session.id))

    def viewed(self, family: str, now: datetime):
        """Keep only the latest guidance for a pending transfer, even across a restart."""
        with self._connect() as db:
            db.execute("""
                INSERT OR REPLACE INTO guidance(contrast_id, viewed)
                SELECT id, ? FROM (
                    SELECT id, item_id FROM attempts
                    WHERE status='finished' AND item_id IN (?, ?, ?)
                    ORDER BY id DESC LIMIT 1
                ) WHERE item_id=?
            """, (now.isoformat(), f"{family}.case", f"{family}.contrast",
                  f"{family}.transfer", f"{family}.contrast"))

    def history(self) -> list[Entry]:
        with self._connect() as db:
            rows = db.execute("""SELECT a.*,s.quick,g.viewed FROM attempts a
                                 JOIN sessions s ON a.session_id=s.id
                                 LEFT JOIN guidance g ON a.id=g.contrast_id ORDER BY a.id""")
            return [Entry(row["session_id"], bool(row["quick"]), _attempt(db, row),
                          datetime.fromisoformat(row["started"]),
                          datetime.fromisoformat(row["ended"]) if row["ended"] else None,
                          row["status"], datetime.fromisoformat(row["viewed"]) if row["viewed"] else None)
                    for row in rows]
