"""One local learner. Only assessment state crosses the storage boundary."""

import json
import sqlite3
from contextlib import closing, contextmanager
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path

from .items import Item
from .practice import Attempt, Stage, start
from .study import Unit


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


@dataclass(frozen=True)
class QuizProgress:
    """Keep outcomes and position. Never retain the selected option or typed answer."""
    screen: str = "prompt"
    results: tuple[str, ...] = ()
    previous: tuple[str, ...] = ()
    version: int = 0
    used_help: bool = False
    topic: str | None = None
    retries: int = 0

    @property
    def in_progress(self):
        return (self.screen != "summary" and
                (self.screen != "prompt" or bool(self.results) or self.used_help))

    @property
    def position(self):
        return len(self.results) - int(self.screen == "feedback")

    @property
    def completed(self):
        return bool(self.previous) or self.screen == "summary"


SCHEMA = """
CREATE TABLE IF NOT EXISTS skill_rounds (
    id INTEGER PRIMARY KEY, payload TEXT NOT NULL, active INTEGER NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS one_skill ON skill_rounds(active) WHERE active=1;
CREATE TABLE IF NOT EXISTS study_prompts (
    id INTEGER PRIMARY KEY AUTOINCREMENT, skill TEXT NOT NULL, mode TEXT NOT NULL,
    payload TEXT NOT NULL, updated TEXT NOT NULL, UNIQUE(skill, mode)
);
CREATE TABLE IF NOT EXISTS intuition_views (
    id INTEGER PRIMARY KEY, skill TEXT NOT NULL, prompt TEXT NOT NULL,
    skips INTEGER NOT NULL, UNIQUE(skill, prompt)
);
CREATE TABLE IF NOT EXISTS signal_calculation_views (
    id INTEGER PRIMARY KEY, skill TEXT NOT NULL, form INTEGER NOT NULL,
    seed INTEGER NOT NULL, visits INTEGER NOT NULL, UNIQUE(skill, form, seed)
);
CREATE TABLE IF NOT EXISTS skill_reading (
    skill TEXT PRIMARY KEY, opened TEXT NOT NULL
);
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
    read_help INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (attempt_id, phase)
);
CREATE TABLE IF NOT EXISTS guidance (
    contrast_id INTEGER PRIMARY KEY, viewed TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS signal_readings (
    chapter TEXT PRIMARY KEY, explained INTEGER
);
CREATE TABLE IF NOT EXISTS lesson_checks (
    topic TEXT PRIMARY KEY, passed INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS quizzes (
    unit TEXT, revision INTEGER, version INTEGER, updated TEXT,
    screen TEXT, results TEXT, previous TEXT,
    PRIMARY KEY (unit, revision)
);
"""


def _attempt(db, row):
    stages = db.execute("SELECT * FROM stages WHERE attempt_id=? ORDER BY rowid", (row["id"],))
    return Attempt(row["item_id"], row["revision"], row["phase"],
                   {s["phase"]: Stage(s["hints"], s["commitment"], s["first_check"], s["last_check"],
                                      s["retries"], s["result"], bool(s["read_help"])) for s in stages},
                   row["screen"], row["feedback"])


def _write_stages(db, attempt_id, attempt):
    db.executemany("""INSERT OR REPLACE INTO stages
                      (attempt_id, phase, hints, commitment, first_check, last_check, retries, result, read_help)
                      VALUES(?,?,?,?,?,?,?,?,?)""", [
        (attempt_id, phase, s.hints, s.commitment, s.first_check, s.last_check, s.retries, s.result, s.read)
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
            if "read_help" not in {r["name"] for r in db.execute("PRAGMA table_info(stages)")}:
                db.execute("ALTER TABLE stages ADD COLUMN read_help INTEGER NOT NULL DEFAULT 0")
            columns = {r["name"] for r in db.execute("PRAGMA table_info(quizzes)")}
            if "used_help" not in columns:
                db.execute("ALTER TABLE quizzes ADD COLUMN used_help INTEGER NOT NULL DEFAULT 0")
            if "topic" not in columns:
                db.execute("ALTER TABLE quizzes ADD COLUMN topic TEXT")
            if "retries" not in columns:
                db.execute("ALTER TABLE quizzes ADD COLUMN retries INTEGER NOT NULL DEFAULT 0")

    @contextmanager
    def _connect(self, *, write=False):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.row_factory = sqlite3.Row
            db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield db

    def begin(self, area, minutes, now, *, item: Item, quick=False) -> Session:
        with self._connect(write=True) as db:
            if db.execute("SELECT 1 FROM skill_rounds WHERE active=1").fetchone():
                raise Stale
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
        with self._connect(write=True) as db:
            if db.execute("SELECT 1 FROM skill_rounds WHERE active=1").fetchone():
                raise Stale
            _claim(db, session, session.version)
            return _attach(db, replace(session, version=session.version + 1), item, now)

    def end(self, session, now):
        with self._connect() as db:
            _claim(db, session, session.version)
            db.execute("UPDATE sessions SET active=0 WHERE id=?", (session.id,))
            db.execute("""UPDATE attempts SET status='abandoned', ended=?
                          WHERE session_id=? AND status='active'""", (now.isoformat(), session.id))

    def check_lesson(self, topic: str, passed: bool):
        with self._connect() as db:
            db.execute("""INSERT INTO lesson_checks VALUES(?, ?)
                          ON CONFLICT(topic) DO UPDATE SET passed=max(passed, excluded.passed)""",
                       (topic, passed))

    def signal_read(self, chapter: str, explained: bool | None = None):
        """Keep reading order and optional self-assessment separate from practice grades."""
        with self._connect(write=True) as db:
            db.execute("""
                INSERT OR REPLACE INTO signal_readings(chapter, explained)
                VALUES (?, COALESCE(?, (SELECT explained FROM signal_readings WHERE chapter=?)))
            """, (chapter, explained, chapter))

    def signal_progress(self) -> dict[str, bool | None]:
        with self._connect() as db:
            return {r["chapter"]: None if r["explained"] is None else bool(r["explained"])
                    for r in db.execute("SELECT * FROM signal_readings ORDER BY rowid DESC")}

    def lesson_checks(self) -> dict[str, bool]:
        with self._connect() as db:
            return {r["topic"]: bool(r["passed"]) for r in db.execute("SELECT * FROM lesson_checks")}

    def quizzes(self, units: dict[str, Unit]) -> dict[str, QuizProgress]:
        with self._connect() as db:
            return {
                row["unit"]: QuizProgress(row["screen"], tuple(json.loads(row["results"])),
                                          tuple(json.loads(row["previous"])), row["version"],
                                          bool(row["used_help"]), row["topic"], row["retries"])
                for row in db.execute("SELECT * FROM quizzes ORDER BY updated DESC")
                if (unit := units.get(row["unit"])) and unit.revision == row["revision"]
            }

    def save_quiz(self, unit: Unit, progress: QuizProgress) -> QuizProgress:
        with self._connect() as db:
            if not progress.version:
                # Claim a new revision once, even if another tab opened it earlier.
                db.execute("INSERT OR IGNORE INTO quizzes(unit, revision, version) VALUES(?, ?, 0)",
                           (unit.id, unit.revision))
            result = db.execute("""
                UPDATE quizzes SET version=version+1, updated=?, screen=?, results=?, previous=?,
                                   used_help=?, topic=?, retries=?
                WHERE unit=? AND revision=? AND version=?
            """, (datetime.now(timezone.utc).isoformat(), progress.screen, json.dumps(progress.results),
                  json.dumps(progress.previous), progress.used_help, progress.topic, progress.retries, unit.id,
                  unit.revision, progress.version))
            if not result.rowcount:
                raise Stale
            return replace(progress, version=progress.version + 1)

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
