"""Reading Learn is independent of hint counts and never advances a prompt."""

import sqlite3
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import pytest

from math_trainer.items import load_bank
from math_trainer.practice import Event, advance, learner_view, start
from math_trainer.store import Stale, Store


NOW = datetime(2026, 12, 1, tzinfo=timezone.utc)
BANK = load_bank(Path("content"))
CASE = BANK["filter-fit.case"]


@pytest.mark.parametrize("phase, assisted", [
    ("goal", {"goal", "method"}),
    ("method", {"method"}),
    ("work", {"work"}),
    ("meaning", {"meaning"}),
])
def test_reading_counts_only_for_decisions_still_to_make(phase, assisted):
    a = start(CASE)
    while a.screen != "finished":
        if a.screen == "prompt" and a.phase == phase:
            before = learner_view(CASE, a)
            a = advance(CASE, a, Event("read"))
            assert a.stages[phase].read and not a.stages[phase].hints
            assert learner_view(CASE, a) == before
            assert advance(CASE, a, Event("read")) == a
        if a.screen == "prompt":
            action = Event("commit")
        else:
            with pytest.raises(ValueError):
                advance(CASE, a, Event("read"))
            action = Event("compare") if a.screen == "ready" else Event("rate", "correct")
        a = advance(CASE, a, action)
    assert learner_view(CASE, a)["results"] == {
        p: "assisted" if p in assisted else "independent" for p in a.stages
    }


def test_reading_preserves_feedback_and_retries():
    a = start(CASE)
    for event in (Event("commit"), Event("commit"), Event("compare"), Event("rate", "correct"),
                  Event("rate", "correct"), Event("hint"), Event("submit", "invalid")):
        a = advance(CASE, a, event)
    a = advance(CASE, a, Event("read"))
    assert a.feedback == "invalid" and a.stages["work"].hints == 1
    assert a.stages["work"].commitment is None
    for event in (Event("submit", ".9"), Event("submit", ".333"), Event("compare"), Event("rate", "correct")):
        a = advance(CASE, a, event)
    stage = a.stages["work"]
    assert stage.read and stage.result == "assisted"
    assert stage.first_check == "wrong" and stage.last_check == "correct" and stage.retries == 1


def test_guided_read_does_not_override_a_pass():
    drill = BANK["filter-fit.drill"]
    a = start(drill)
    for event in (Event("read"), Event("pass"), Event("compare"), Event("rate", "correct")):
        a = advance(drill, a, event)
    assert a.stages["work"].result == "missed"
    assert not a.stages["meaning"].read


def test_reading_survives_restart_and_stale_tabs(tmp_path):
    path = tmp_path / "session.db"
    db = Store(path)
    initial = db.begin(None, 10, NOW, item=CASE)
    opened = advance(CASE, initial.attempt, Event("read"))
    saved = db.save(replace(initial, attempt=opened), initial.version, NOW)
    with pytest.raises(Stale):
        db.save(initial, initial.version, NOW)
    restored = Store(path).resume()
    assert restored == saved and restored.remaining == 10
    assert restored.attempt.stages["goal"].read is True
    assert restored.attempt.stages["method"].read is True
    assert restored.attempt.stages["work"].read is False
    assert db.history()[0].attempt == opened


def test_existing_stage_history_defaults_to_unassisted_reading(tmp_path):
    path = tmp_path / "existing.db"
    db = Store(path)
    started = db.begin(None, 10, NOW, item=CASE)
    hinted = advance(CASE, started.attempt, Event("hint"))
    saved = db.save(replace(started, attempt=hinted), started.version, NOW)
    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute("ALTER TABLE stages DROP COLUMN read_help")
    restored = Store(path).resume()
    assert restored == saved
    assert all(not stage.read for stage in restored.attempt.stages.values())
