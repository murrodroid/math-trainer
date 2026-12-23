"""The audit counts different arguments, even when a generator can print many texts."""

import json
import re
from dataclasses import asdict, replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from random import Random

import pytest
from playwright.sync_api import expect

from math_trainer.catalogue import INDEX, SIGNALS
from math_trainer.intuition import (
    CONTRASTS, DECKS, EXTENSIONS, baseline, identity, question,
)
from math_trainer.rotation import Round, Rotation, evidence, generate, issue
from math_trainer.store import Store


NOW = datetime(2026, 12, 24, tzinfo=timezone.utc)


def test_audit_covers_every_previously_generated_skill():
    audit = Path("docs/intuition-audit.md").read_text()
    rows = re.findall(r"intuition\?skill=([a-z0-9-]+)\) \| (\d+) \| (\d+) \| (.*?) \| (.*?) \| (\d+) \| 20 \|", audit)
    original = {key for key in INDEX if all((key, form) in CONTRASTS for form in (1, 3))}
    assert len(rows) == 117
    assert {row[0] for row in rows} == INDEX.keys() - original - SIGNALS.keys() == {k for k, _ in EXTENSIONS}
    for key, texts, before, first, second, added in rows:
        sample = {baseline(key, form, n).ask for form in (1, 3) for n in range(256)}
        assert len(sample) == int(texts), key
        assert first and first != second
        assert int(before) == 1 + (second != "—") + second.count(" · ")
        assert int(added) == sum(len(EXTENSIONS[key, f]) for f in (1, 3)) == 20 - int(before)
    assert sum(int(row[-1]) for row in rows) == 2108


def test_all_legacy_variants_stay_reachable_in_their_reasoning_group():
    for key in {key for key, _ in EXTENSIONS}:
        available = {}
        for form in (1, 3):
            # A merged slot alternates its two sources before advancing the seed.
            for index in range(2 if (key, form) == ("intervals", 3) else 1):
                for seed in range(512):
                    task = question(key, form, seed * 10 + index)
                    a = Round(key, key, form, seed, task, "intuition", NOW.isoformat())
                    available[task.ask, task.why] = identity(a)
        for form in (1, 3):
            for seed in range(256):
                task = baseline(key, form, seed)
                old = Round(key, key, form, seed, task, "intuition", NOW.isoformat())
                assert identity(old) in {"original-1", "original-3", "original-prediction"}
                assert available[task.ask, task.why] == identity(old), (key, form, task)


def test_reshuffle_reasoning_instead_of_parameters(monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(501).getrandbits)
    for key in INDEX:
        rows, groups = [], []
        for i in range(60):
            a = generate(key, key, "intuition", rows, NOW)
            assert a.form == (1, 3)[i % 2]
            assert a.task == question(key, a.form, a.seed)
            assert a.repeat == (i >= 20)
            group = identity(a)
            assert group not in groups[-8:]
            assert group not in groups[i - i % 20:]
            groups.append(group)
            rows.append(replace(a, result="independent"))
        assert len(set(groups)) == 20, key
        assert groups[:20] != groups[20:40] != groups[40:]


@pytest.mark.parametrize("key,old_form,combined", [
    ("shared-noise", 1, 3), ("ratios", 3, 1), ("spectral-bounds", 1, 3),
])
def test_old_variants_do_not_count_twice(key, old_form, combined):
    s = NOW.isoformat()
    first = Round(key, key, old_form, 42, baseline(key, old_form, 42), "intuition", s)
    assert identity(first) == identity(Round(key, key, combined, 3, baseline(key, combined, 3), "intuition", s))
    rows = [first]
    for _ in range(19):
        a = generate(key, key, "intuition", rows, NOW)
        assert not a.repeat and identity(a) != identity(first)
        rows.append(a)
    assert len({identity(a) for a in rows}) == 20


def test_pre_expansion_question_keeps_its_work_and_joins_the_correct_group(tmp_path):
    log = Rotation(Store(tmp_path / "before.db"))
    key = "gaussian-radius"
    sector = next(q for n in range(10) if "sector" in (q := baseline(key, 3, n)).ask)
    old = Round(key, key, 3, 0, sector, "intuition", NOW.isoformat(), screen="work")
    with log.store._connect(write=True) as db:
        db.execute("INSERT INTO study_prompts(skill,mode,payload,updated) VALUES(?,?,?,?)",
                   (key, old.mode, json.dumps(asdict(old)), NOW.isoformat()))
    a = log.focus(key, old.mode, NOW)
    assert a.task == old.task and identity(a) == "original-1"
    for event in ("compare", "yes"):
        a = log.act(a, event, NOW)
    groups = []
    for _ in range(19):
        a = log.fresh(a, NOW)
        groups.append(identity(a))
    assert "original-1" not in groups
    assert "original-3" in groups
    assert len(set(groups)) == 19


def test_saved_generated_question_rotates_as_one_even_after_skips_and_restart(tmp_path, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(398).getrandbits)
    db = tmp_path / "test.db"
    log = Rotation(Store(db))
    a = log.focus("line-fit", "intuition", NOW)
    seen, attempts = [], {}
    for i in range(60):
        now = NOW + timedelta(minutes=i)
        group = identity(a)
        assert group not in seen[i - i % 20:]
        assert group not in seen[-8:]
        assert a.repeat == (group in attempts)
        seen.append(group)
        if i % 4 or group.startswith("original-"):
            attempts.setdefault(group, set()).add(a.task.ask)
            for event in ("compare", "yes"):
                a = log.act(a, event, now)
        log = Rotation(Store(db))
        assert log.focus(a.key, a.mode, now) == a
        a = log.fresh(a, now + timedelta(seconds=1))
    assert len(attempts["original-1"]) > 1
    assert evidence(log.history()["line-fit"]).attempts == len(attempts)
    with log.store._connect() as conn:
        assert conn.execute("SELECT count(*) FROM intuition_views").fetchone()[0] == 20


@pytest.mark.parametrize("mode,result", [
    ("practice", ""), ("challenge", "abandoned"), ("practice", "independent"),
    ("intuition", "assisted"),
])
def test_legacy_and_mixed_rerolls_cannot_crowd_out_a_group(mode, result):
    key = "line-fit"
    rows = [Round(key, key, 1, n, issue(key, 1, n), mode, NOW.isoformat(), result=result)
            for n in range(10)]
    # Only the old Intuition rotation has already shown one of the twenty.
    groups = ["original-1"] if mode == "intuition" else []
    rated = {"original-1"} if result in ("independent", "assisted") else set()
    while len(groups) < 60:
        a = generate(key, key, "intuition", rows, NOW)
        name = identity(a)
        assert a.repeat == (name in rated)
        assert name not in groups[-8:]
        groups.append(name)
        rated.add(name)
        rows.append(replace(a, result="independent"))
    assert all(len(set(groups[start:start+20])) == 20 for start in range(0, 60, 20))


@pytest.mark.parametrize("rate", [False, True])
def test_saved_reroll_counts_once_after_a_skip_or_rating(tmp_path, monkeypatch, rate):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(501).getrandbits)
    log = Rotation(Store(tmp_path / "saved.db"))
    key = "shared-noise"
    prior = Round(key, key, 1, 0, baseline(key, 1, 0), "intuition", NOW.isoformat(),
                  screen="done", result="independent")
    pending = replace(prior, form=3, task=baseline(key, 3, 0), screen="work", result="")
    with log.store._connect(write=True) as db:
        db.execute("INSERT INTO skill_rounds(payload, active) VALUES (?,0)", (json.dumps(asdict(prior)),))
        db.execute("INSERT INTO study_prompts(skill,mode,payload,updated) VALUES(?,?,?,?)",
                   (key, pending.mode, json.dumps(asdict(pending)), NOW.isoformat()))
    a = log.focus(key, pending.mode, NOW)
    assert a.task == pending.task and not a.repeat
    if rate:
        for event in ("compare", "yes"):
            a = log.act(a, event, NOW)
        assert a.repeat
    groups = [identity(a)]
    for _ in range(59):
        a = log.fresh(a, NOW)
        groups.append(identity(a))
    assert all(len(set(groups[start:start+20])) == 20 for start in range(0, 60, 20))
    assert evidence(log.history()[key]).attempts == 1


def test_mixed_and_reserved_problems_keep_their_own_builders():
    for key in INDEX:
        for mode in ("practice", "calculations", "challenge", "delayed"):
            a = generate(key, key, mode, [], NOW)
            assert a.task == issue(key, a.form, a.seed)
            assert (a.form == 4) == (mode == "delayed")
        assert all(len(DECKS[key, form]) == 10 for form in (1, 3))


def test_generated_skill_in_browser_uses_the_same_twenty_groups(server, local_page):
    page = local_page
    page.goto(server + "/intuition?skill=line-fit")
    task = page.locator(".task-text")
    ask = page.get_by_role("button", name="Another intuition question")
    prompts = set()
    for i in range(20):
        text = task.text_content()
        assert text and text not in prompts
        prompts.add(text)
        if i == 8:
            page.reload()
            expect(task).to_have_text(text)
        if i < 19:
            ask.click()
            expect(task).not_to_have_text(text)
    assert {q.ask for f in (1, 3) for q in EXTENSIONS["line-fit", f] if "$" not in q.ask} <= prompts
    expect(page.get_by_label("Your answer")).to_have_count(0)
    expect(page.locator(".success")).to_have_count(0)
    page.get_by_role("button", name="Compare my reasoning").click()
    expect(page.locator(".success")).to_be_visible()
    page.get_by_role("button", name="I explained it").click()
    expect(page.get_by_text("Reasoning · Independent")).to_be_visible()
