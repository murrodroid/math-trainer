from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from random import Random

import pytest

from math_trainer.store import Store, Stale
from math_trainer.study import load_units
from math_trainer.rotation import Rotation, evidence, generate, issue, select
from math_trainer.catalogue import INDEX, MEMBERS

NOW = datetime(2026, 12, 1, tzinfo=timezone.utc)
DAY = timedelta(days=1)
UNITS = {u.id: u for group in load_units(Path("study")).values() for u in group}


def play(log, scope="vectors", day=0, events=("commit", "compare", "yes", "yes"), **options):
    now = NOW + DAY * day
    a = log.begin(scope, now, **options)
    for event in events:
        a = log.move(a, event, now)
    return a


def test_reproduction_and_rotation(tmp_path):
    store = Store(tmp_path/"data.db")
    log = Rotation(store)
    a = play(log, events=("commit", "hint"))
    assert a.hint and Rotation(Store(store.path)).current() == a
    b = log.move(a, "compare", NOW)
    with pytest.raises(Stale):
        log.move(a, "compare", NOW)
    assert log.move(log.move(b, "yes", NOW), "yes", NOW).result == "assisted"
    more = [play(log) for _ in range(7)]
    assert len({a.form, *(x.form for x in more[:3])}) == 4
    assert len({a.task.ask, *(x.task.ask for x in more)}) == 8
    last = more[-1]
    redo = play(log, redo=last.id)
    assert redo.task == last.task and redo.result == "redo"
    assert evidence(log.history()["vectors"]).independent == 4


def test_progress_separates_method_and_work(tmp_path):
    log = Rotation(Store(tmp_path/"b.db"))
    a = play(log, events=("commit", "wrong", "correct", "yes", "yes"))
    assert a.method and not a.work and a.result == "assisted"
    assert a.first == "wrong" and a.screen == "done"
    assert log.current() is None
    with pytest.raises(Stale):
        log.move(a, "compare", NOW)
    assert evidence([a]).status == "Needs review"


def test_holdout_timing_and_exposure(tmp_path):
    log = Rotation(Store(tmp_path/"history.db"))
    for _ in range(3):
        play(log)
    assert log.due(NOW + 3*DAY - timedelta(seconds=1)) == []
    assert log.due(NOW + 3*DAY) == ["vectors"]
    log.read("vectors", NOW + 3*DAY)
    assert not log.due(NOW + 3.5*DAY)
    delayed = play(log, "all", day=4, events=(), mode="delayed")
    assert delayed.form == 4 and delayed.key == "vectors"
    log.move(delayed, "abandon", NOW + 4*DAY)
    assert not log.due(NOW + 20*DAY)
    assert not evidence(log.history()["vectors"]).transfer
    with pytest.raises(Stale):
        log.begin("all", NOW + 20*DAY, mode="delayed")


def test_reading_during_transfer(tmp_path):
    log = Rotation(Store(tmp_path/"a.db"))
    for _ in range(3):
        play(log)
    a = play(log, "all", day=4, events=(), mode="delayed")
    log.read("vectors", NOW + 4*DAY)
    for action in ("commit", "compare", "yes", "yes"):
        a = log.move(a, action, NOW + 4*DAY)
    assert not evidence([a]).transfer


def test_all_levels_and_forms(tmp_path):
    log = Rotation(Store(tmp_path/"c.db"))
    rows = [play(log, "spaces") for _ in range(4)]
    assert {row.key for row in rows} == set(MEMBERS["spaces"])
    assert play(log, "algebra", mode="concept").form in (1, 3)
    assert play(log, "algebra", mode="paper").form in (0, 2)
    assert play(log, "vectors", mode="challenge").form == 3
    for _ in range(3):
        play(log, "svd")
    a = play(log, "all", day=4, mode="delayed")
    assert a.key == "svd" and evidence(log.history()["svd"]).transfer


def test_chapter_task_generation():
    from math_trainer.maths import render_math
    from math_trainer.checks import check_number
    for key in INDEX:
        tasks = [issue(key, form, 27) for form in range(5)]
        assert len({q.ask for q in tasks}) == 5
        for form, task in enumerate(tasks):
            assert task == issue(key, form, 27)
            for s in (task.ask, task.why, task.hint):
                assert render_math(s)
            if task.target is not None:
                assert check_number(task.answer, task.target, task.tolerance) == "correct"
        assert [q.target is not None for q in tasks[:4]] == [True, False, True, False]
        assert {t.ask for t in tasks}.isdisjoint(q.ask for u in UNITS.values() for q in u.questions)


def test_hint_after_method_only_caps_work(tmp_path):
    log = Rotation(Store(tmp_path/"hint.db"))
    a = play(log, events=("commit", "hint", "compare", "yes", "yes"))
    assert a.method and not a.work
    a = play(log, events=("pass", "compare", "yes", "yes"))
    assert not a.method and a.work


def test_repeated_skills_do_not_collapse_to_calculation(monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(42).getrandbits)
    for key in INDEX:
        rounds = []
        for i in range(12):
            task = generate(key, key, "practice", rounds, NOW)
            rounds.append(replace(task, id=i+1))
        assert [a.form for a in rounds] == [0, 1, 2, 3] * 3
        assert len({a.task.ask for a in rounds}) == 12


def test_exhausted_prompts_are_labelled_and_earn_no_evidence(tmp_path, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", lambda _: 0)
    log = Rotation(Store(tmp_path / "finite.db"))
    for _ in range(4):
        play(log)
    repeat = play(log)
    assert repeat.repeat and repeat.label == "Review"
    assert evidence(log.history()["vectors"]).attempts == 4


def test_repair_then_untouched_then_oldest(tmp_path):
    log = Rotation(Store(tmp_path / "priority.db"))
    play(log, events=("commit", "compare", "yes", "no"))
    keys = ("vectors", "span")
    rng = Random(23)
    assert select(keys, log.history(), NOW, rng) == "span"
    assert select(keys, log.history(), NOW + DAY, rng) == "vectors"
    play(log, day=1)
    assert select(keys, log.history(), NOW + 2*DAY, rng) == "span"
    assert select(keys, log.history(), NOW + 8*DAY, rng) == "vectors"
    play(log, "span", day=2)
    assert select(keys, log.history(), NOW + 3*DAY, rng) == "vectors"


@pytest.mark.parametrize("delayed", [False, True])
@pytest.mark.parametrize("before", [False, True])
def test_external_guidance_affects_only_the_stage_in_progress(tmp_path, delayed, before):
    log = Rotation(Store(tmp_path / "read.db"))
    if delayed:
        for _ in range(3):
            play(log)
    t = NOW + 4*DAY
    a = log.begin("all", t, "delayed") if delayed else log.begin("vectors", t)
    if before:
        log.read("vectors", t + timedelta(seconds=1))
    a = log.move(a, "commit", t + timedelta(seconds=2))
    if not before:
        log.read("vectors", t + timedelta(seconds=3))
    log = Rotation(Store(log.store.path))
    for event in ("compare", "yes", "yes"):
        a = log.move(log.current(), event, t + timedelta(seconds=4))
    assert a.method is not before and a.work is before
    assert a.result == "assisted" and not a.hint
    assert not evidence(log.history()["vectors"]).transfer


def test_staged_and_skill_practice_share_one_active_session(tmp_path):
    from math_trainer.items import load_bank
    store = Store(tmp_path / "lock.db")
    log = Rotation(store)
    item = load_bank(Path("content"))["filter-fit.case"]
    a = log.begin("vectors", NOW)
    with pytest.raises(Stale):
        store.begin(None, 10, NOW, item=item)
    log.move(a, "abandon", NOW)
    store.begin(None, 10, NOW, item=item)
    with pytest.raises(Stale):
        log.begin("vectors", NOW)
    assert log.current() is None
