"""Audit mathematical demands separately from changes in data."""

from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from random import Random

from math_trainer.catalogue import INDEX, SIGNALS
from math_trainer.rotation import Rotation, evidence, generate, issue
from math_trainer.store import Store

NOW = datetime(2026, 12, 24, tzinfo=timezone.utc)
KEYS = [k for k in INDEX if k not in SIGNALS]


def test_calculation_audit_and_release():
    from math_trainer.calculations import audit, validate
    assert len(KEYS) == 144
    assert validate() == 144 * 64
    assert Path("docs/calculation-audit.md").read_text() == audit()


def test_cycle_includes_eight_demands_and_sixty_four_examples(monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(54).getrandbits)
    for key in KEYS:
        rows, seen, types = [], set(), []
        for i in range(65):
            a = generate(key, key, "calculations", rows, NOW)
            assert a.task == issue(key, a.form, a.seed)
            assert a.form == 2*(i%2)
            assert a.reasoning and a.reasoning not in types[-3:]
            assert a.repeat == (i >= 8)
            assert (a.task.ask in seen) == (i >= 64)
            rows.append(replace(a, result="independent"))
            seen.add(a.task.ask)
            types.append(a.reasoning)
        assert all(len(set(types[i:i+8])) == 8 for i in range(0, 64, 8))
        assert evidence(rows).attempts == 8


def test_skips_survive_reopening_and_do_not_earn_credit(tmp_path):
    key = "normal-matrices"
    db = tmp_path / "practice.db"
    seen = set()
    for i in range(64):
        log = Rotation(Store(db))
        a = log.focus(key, "calculations", NOW)
        assert a.task.ask not in seen
        seen.add(a.task.ask)
        if i >= 8:
            for event in ("compare", "yes", "yes"):
                a = log.act(a, event, NOW)
            assert a.repeat == (i >= 16)
        log.fresh(a, NOW)
    assert evidence(log.history()[key]).attempts == 8


def test_pre_expansion_prompt_cannot_skip_a_new_type(tmp_path):
    import json
    from dataclasses import asdict
    from math_trainer.rotation import Round

    log = Rotation(Store(tmp_path / "old.db"))
    key = "vectors"
    legacy = Round(key, key, 0, 1, issue(key, 0, 1), "calculations", NOW.isoformat(), screen="work")
    with log.store._connect(write=True) as db:
        db.execute("INSERT INTO study_prompts(skill,mode,payload,updated) VALUES(?,?,?,?)",
                   (key, legacy.mode, json.dumps(asdict(legacy)), legacy.started))
    a = log.focus(key, legacy.mode, NOW)
    assert a.task == legacy.task
    for event in ("compare", "yes", "yes"):
        a = log.act(a, event, NOW)
    seen = set()
    for _ in range(64):
        a = log.fresh(a, NOW)
        assert a.repeat == (a.reasoning == "calculation-0")
        seen.add(a.task.ask)
    assert len(seen) == 64


def test_mixed_and_focused_share_ratings_for_original_demands(tmp_path):
    key = "vectors"
    for direct_first in (True, False):
        log = Rotation(Store(tmp_path / str(direct_first)))
        direct = log.focus(key, "calculations", NOW)
        while direct.reasoning != "calculation-0":
            direct = log.fresh(direct, NOW)
        mixed = log.begin(key, NOW)
        assert mixed.form == 0
        attempts = [(direct, log.act), (log.move(mixed, "commit", NOW), log.move)]
        if not direct_first:
            attempts.reverse()
        for i, (a, step) in enumerate(attempts):
            for event in ("compare", "yes", "yes"):
                a = step(a, event, NOW)
            assert a.repeat == bool(i)
        assert evidence(log.history()[key]).attempts == 1
