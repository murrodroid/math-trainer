from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import pytest

from math_trainer.items import load_bank
from math_trainer.practice import Event, advance
from math_trainer.store import Stale, Store

NOW = datetime(2026, 12, 1, tzinfo=timezone.utc)
CASE = load_bank(Path("content"))["filter-fit.case"]


def test_resume_after_hint(tmp_path):
    path = tmp_path / "test.sqlite3"
    db = Store(path)
    assert db.resume() is None and not db.history()
    session = db.begin(None, 10, NOW, item=CASE)
    updated = advance(CASE, session.attempt, Event("hint"))
    saved = db.save(replace(session, attempt=updated), session.version, NOW)
    assert Store(path).resume() == saved
    assert saved.attempt.stages["goal"].hints == 1
    assert saved.remaining == 10
    assert db.history()[0].started == NOW
    with pytest.raises(Stale):
        db.begin(None, 10, NOW, item=CASE)
    db.end(saved, NOW)
    assert not db.resume()
    assert db.history()[0].status == "abandoned"
    assert db.history()[0].attempt.stages["goal"].result is None


def test_stale_finish(tmp_path):
    db = Store(tmp_path / "test.sqlite3")
    session = db.begin("mlsp", 10, NOW, item=CASE)
    a = session.attempt
    for action in ("commit", "commit", "compare", "rate", "rate", "submit", "compare",
                   "rate", "commit", "compare", "rate"):
        value = {"rate": "correct", "submit": "0.333123"}.get(action, "")
        a = advance(CASE, a, Event(action, value))
    done = replace(session, attempt=a)
    saved = db.save(done, session.version, NOW)
    with pytest.raises(Stale):
        db.save(done, session.version, NOW)
    assert len(db.history()) == 1
    assert db.resume() == saved and saved.remaining == 5
    assert db.history()[0].attempt == a
    assert b"0.333123" not in db.path.read_bytes()
    db.end(saved, NOW)
    assert db.history()[0].status == "finished"
    assert not db.resume()


def test_revision_unavailable(tmp_path):
    db = Store(tmp_path / "test.db")
    session = db.begin(None, 5, NOW, item=CASE)
    assert session.available({CASE.id: CASE})
    assert not session.available({CASE.id: CASE.model_copy(update={"revision": 2})})
    assert not session.available({})
    db.end(session, NOW)
    with pytest.raises(Stale):
        db.save(session, session.version, NOW)
    assert db.history()[0].status == "abandoned"


def test_quiz_save_checks_revision_and_version(tmp_path):
    from math_trainer.store import QuizProgress
    from math_trainer.study import load_units

    unit = load_units(Path("study"))["foundations"][0]
    db = Store(tmp_path / "quiz.db")
    initial = QuizProgress(screen="choices")
    first = db.save_quiz(unit, initial)
    with pytest.raises(Stale):
        db.save_quiz(unit, initial)
    updated = db.save_quiz(unit, replace(first, screen="wrong"))
    with pytest.raises(Stale):
        db.save_quiz(unit, first)
    assert db.quizzes({unit.id: unit}) == {unit.id: updated}
    revised = unit.model_copy(update={"revision": 2})
    assert not db.quizzes({unit.id: revised})
    db.save_quiz(revised, initial)
    assert db.quizzes({unit.id: unit})[unit.id] == updated


def test_old_quiz_schema_migrates_without_losing_results(tmp_path):
    import sqlite3
    from math_trainer.study import load_units

    path = tmp_path / "existing.db"
    unit = load_units(Path("study"))["foundations"][0]
    db = sqlite3.connect(path)
    with db:
        db.execute("""CREATE TABLE quizzes(unit TEXT, revision INTEGER, version INTEGER, updated TEXT,
                      screen TEXT, results TEXT, previous TEXT, PRIMARY KEY(unit, revision))""")
        db.execute("INSERT INTO quizzes VALUES(?,?,?,?,?,?,?)",
                   (unit.id, 1, 7, NOW.isoformat(), "feedback", '["first","missed"]', "[]"))
    db.close()
    states = Store(path).quizzes({unit.id: unit})
    saved = states[unit.id]
    assert saved.version == 7 and saved.position == 1 and not saved.used_help
    assert saved.results == ("first", "missed")
    assert Store(path).quizzes({unit.id: unit}) == states
