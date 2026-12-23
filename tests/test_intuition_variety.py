"""The original two pairs per skill should not be the whole Intuition experience."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from random import Random

import pytest
from playwright.sync_api import expect

from math_trainer.intuition import CONTRASTS, DECKS, question
from math_trainer.rotation import Rotation, evidence, generate, issue
from math_trainer.store import Stale, Store
from math_trainer.study import load_units
from math_trainer.validate import validate_intuition


NOW = datetime(2026, 12, 23, tzinfo=timezone.utc)
SKILLS = """vectors span basis-change orthogonality metric-fit minimum-norm spectrum
matrix-structure normal-matrices positive-definite polar-factors matrix-calculus fields
event-dependence rare-counts normal-scores sums-of-variables covariance-and-prediction
jordan-chains sampled-feedback pid-control naive-bayes decision-costs fft-scaling
image-distance returns-and-bootstraps shared-features""".split()


@pytest.mark.parametrize("key", SKILLS)
def test_twenty_distinct_prompts_before_review_even_with_constant_randomness(key, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", lambda _: 0)
    rows = []
    for _ in range(20):
        a = generate(key, key, "intuition", rows, NOW)
        assert not a.repeat
        assert question(key, a.form, a.seed) == a.task
        assert a.task.target is None
        assert a.task.ask != issue(key, 4, a.seed).ask
        rows.append(replace(a, result="independent"))
    assert [a.form for a in rows] == [1, 3] * 10
    assert len({a.task.ask for a in rows}) == 20
    for form in (1, 3):
        _, first, second = CONTRASTS[key, form]
        assert {first[0], second[0]} <= {a.task.ask for a in rows if a.form == form}
    review = generate(key, key, "intuition", rows, NOW)
    assert review.repeat and review.task in [a.task for a in rows[:-8]]


def test_skips_rotate_across_restarts_without_creating_attempts(tmp_path, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", lambda _: 0)
    db = tmp_path / "practice.db"
    log = Rotation(Store(db))
    a = log.focus("vectors", "intuition", NOW)
    original = a
    asks = []
    for _ in range(20):
        assert a.task.ask not in asks
        asks.append(a.task.ask)
        log = Rotation(Store(db))
        assert log.focus("vectors", "intuition", NOW) == a
        a = log.fresh(a, NOW)
    assert a.task.ask in asks[:-8]
    assert not a.repeat
    assert log.history() == {}
    with pytest.raises(Stale):
        log.fresh(original, NOW)
    for event in ("compare", "yes"):
        a = log.act(a, event, NOW)
    assert evidence(log.history()["vectors"]).attempts == 1
    assert log.fresh(a, NOW).task.ask != a.task.ask


def test_ratings_and_skips_share_rotation_but_only_ratings_affect_evidence(tmp_path):
    log = Rotation(Store(tmp_path / "study.db"))
    a = log.focus("naive-bayes", "intuition", NOW)
    other = log.focus("naive-bayes", "calculations", NOW)
    asks = []
    for i in range(20):
        assert a.task.ask not in asks
        asks.append(a.task.ask)
        now = NOW + timedelta(minutes=i)
        if i not in (2, 5):
            for event in ("compare", "yes"):
                a = log.act(a, event, now)
        a = log.fresh(a, now + timedelta(seconds=1))
    assert a.task.ask in asks[:-8]
    for _ in range(2):
        if not a.repeat:
            assert a.task.ask in (asks[2], asks[5])
            a = log.fresh(a, now + timedelta(seconds=2))
    assert a.repeat
    for event in ("compare", "yes"):
        a = log.act(a, event, now + timedelta(minutes=1))
    record = evidence(log.history()["naive-bayes"])
    assert record.attempts == 18
    assert record.independent == 2 and record.method_attempts == 0
    assert not log.schedule()
    assert log.focus("naive-bayes", "calculations", now) == other
    assert log.fresh(a, now + timedelta(minutes=2)).task.ask != a.task.ask


def test_repeated_cycles_change_order_and_leave_space_between_repeats(tmp_path, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(92).getrandbits)
    path = tmp_path / "long-run.db"
    log = Rotation(Store(path))
    a = log.focus("jordan-chains", "intuition", NOW)
    prompts, rated = [], set()
    for i in range(60):
        now = NOW + timedelta(minutes=i)
        if i % 10 == 5:
            log = Rotation(Store(path))
            assert log.focus(a.key, a.mode, now) == a
        assert a.form == (1, 3)[i % 2]
        assert a.task.ask not in prompts[-8:]
        assert a.repeat == (a.task.ask in rated)
        prompts.append(a.task.ask)
        if i % 3:
            rated.add(a.task.ask)
            for event in ("compare", "yes"):
                a = log.act(a, event, now)
        a = log.fresh(a, now + timedelta(seconds=1))
    blocks = [tuple(prompts[i:i+20]) for i in (0, 20, 40)]
    assert len(set(blocks)) == 3
    assert all(len(set(block)) == 20 for block in blocks)
    assert evidence(log.history()["jordan-chains"]).attempts == len(rated)


def test_release_catches_missing_duplicate_and_reserved_prompts(monkeypatch):
    units = {u.id: u for group in load_units(Path("study")).values() for u in group}
    assert validate_intuition(units) == 2880
    slot = ("vectors", 1)
    tasks = DECKS[slot]
    monkeypatch.setitem(DECKS, slot, tasks[:-1])
    with pytest.raises(ValueError, match="vectors.*ten questions"):
        validate_intuition(units)
    for duplicate in (tasks[0], issue("vectors", 4, 27)):
        monkeypatch.setitem(DECKS, slot, tasks[:-1] + (duplicate,))
        with pytest.raises(ValueError, match="vectors.*duplicates"):
            validate_intuition(units)


def test_another_question_and_resume_in_the_browser(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 360, "height": 780})
    page.goto(server + "/intuition?skill=vectors")
    task = page.locator(".task-text")
    seen = set()
    for i in range(20):
        prompt = task.inner_text()
        assert prompt not in seen
        seen.add(prompt)
        if i == 9:
            page.reload()
            expect(task).to_have_text(prompt)
        if i == 19:
            break
        page.get_by_role("button", name="Another intuition question").click()
        expect(task).not_to_have_text(prompt)
    expect(page.get_by_label("Your answer")).to_have_count(0)
    expect(page.locator(".success")).to_have_count(0)
    page.get_by_role("button", name="Compare my reasoning").click()
    expect(page.locator(".success")).to_be_visible()
    page.get_by_role("button", name="I explained it").click()
    expect(page.get_by_text("Reasoning · Independent")).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
