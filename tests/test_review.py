from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from math_trainer.items import load_bank
from math_trainer.practice import Attempt, Stage, start
from math_trainer.review import choose, home_action, next_due, quick_items, scheduled_advice, summary
from math_trainer.store import Entry, QuizProgress, Session, Store

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)
DAY = timedelta(days=1)
CASE = load_bank(Path("content"))["filter-fit.case"]
SESSION = Session(None, 10)


def family(name="f", area="mlsp"):
    return {f"{name}.{r}": CASE.model_copy(update={
        "id": f"{name}.{r}", "family": name, "role": r, "area": area,
        "minutes": {"drill": 2, "bridge": 3}.get(r, 5),
    }) for r in ("drill", "bridge", "case", "contrast", "transfer")}


def done(role, day, *, difficulty=None, result="assisted", name="f", quick=False, abandoned=False):
    stages = {p: Stage(result=result if difficulty == p else "independent")
              for p in ("goal", "method", "work", "meaning")}
    attempt = Attempt(f"{name}.{role}", 1, "meaning", stages, "finished")
    return Entry(1, quick, attempt, NOW + day * DAY, NOW + day * DAY,
                 "abandoned" if abandoned else "finished")


def test_cycle():
    bank = family()
    history = []
    for day, role in [(0, "case"), (1, "contrast"), (4, "transfer"), (11, "case")]:
        if history:
            assert choose(bank, history, SESSION, NOW + day * DAY - timedelta(seconds=1)) is None
            assert next_due(bank, history, None, NOW + (day - 1) * DAY) == NOW + day * DAY
        assert choose(bank, history, SESSION, NOW + day * DAY).role == role
        history.append(done(role, day))


@pytest.mark.parametrize("phase,role", [("work", "drill"), ("method", "bridge"),
                                       ("goal", "bridge"), ("meaning", "bridge")])
def test_repair(phase, role):
    bank = family()
    history = [done("case", 0, difficulty=phase)]
    assert choose(bank, history, Session(None, 5, id=1), NOW) is None
    assert choose(bank, history, SESSION, NOW).role == role
    history.append(done(role, 2, difficulty="work"))
    assert not choose(bank, history, SESSION, NOW + 2 * DAY)
    assert choose(bank, history, SESSION, NOW + 3 * DAY).role == "contrast"


def test_transfer_counts():
    history = [done("case", 0), done("contrast", 1)]
    assert not summary(history + [done("transfer", 3)])
    assert not summary(history + [done("transfer", 4, abandoned=True), done("transfer", 5)])
    assert not summary(history + [done("drill", 4, quick=True)])
    assert summary(history + [done("transfer", 4, difficulty="method"),
                              done("transfer", 5)]) == {"f": (False, False)}
    assert summary(history + [done("transfer", 4, difficulty="goal")]) == {"f": (True, False)}
    assert summary(history + [done("transfer", 4)]) == {"f": (True, True)}


def test_quick_practice():
    bank = family()
    assert set(quick_items(bank)) == {"f.drill", "f.bridge"}
    history = [done("case", 0, difficulty="work"), done("drill", 1, quick=True)]
    assert choose(bank, history, SESSION, NOW + DAY) is None
    assert choose(bank, history, SESSION, NOW + 2 * DAY).role == "contrast"
    history.extend([done("contrast", 2), done("bridge", 5, quick=True)])
    assert not choose(bank, history, SESSION, NOW + 5.5 * DAY)
    assert choose(bank, history, SESSION, NOW + 6 * DAY).role == "transfer"
    assert not summary(history + [done("transfer", 5.5)])


def test_order():
    bank = family("a") | family("b") | family("c")
    history = [done("case", 0, name="b"), done("case", 1, name="a")]
    assert choose(bank, history, SESSION, NOW + 2 * DAY).id == "b.contrast"
    history.append(done("case", 2, difficulty="goal", name="c"))
    assert choose(bank, history, SESSION, NOW + 2 * DAY).id == "c.bridge"


def test_delayed_guidance():
    contrast = replace(done("contrast", 1), guided_at=NOW + 4 * DAY)
    history = [done("case", 0), contrast]
    assert not choose(family(), history, SESSION, NOW + 4.99 * DAY)
    assert choose(family(), history, SESSION, NOW + 5 * DAY).role == "transfer"
    assert not summary(history + [done("transfer", 4)])
    assert summary(history + [done("transfer", 5)]) == {"f": (True, True)}


def test_home_priorities():
    bank = family() | family("g") | family("h", "machine-learning")
    history = [done("case", 0), done("case", 0, name="g", difficulty="work")]
    quizzes = {"finished": QuizProgress(screen="summary"), "untouched": QuizProgress(),
               "latest": QuizProgress(screen="choices"), "older": QuizProgress(screen="wrong")}
    paused = Session(None, 5, id=1, attempt=history[-1].attempt)
    now = NOW + DAY
    for quick in (False, True):
        active = replace(paused, quick=quick, attempt=start(bank["h.drill" if quick else "h.case"]))
        assert home_action(bank, history, active, quizzes, now) == ("resume", None)
    assert home_action(bank, history, paused, quizzes, now) == ("continue", None)
    # Both due families already appeared in session 1. Only a new five-minute case fits.
    for stopped in (replace(paused, area="mlsp"), replace(paused, remaining=4),
                    replace(paused, quick=True), None):
        assert home_action(bank, history, stopped, quizzes, now) == ("quiz", "latest")
    assert home_action(bank, history, None, {}, now) == ("repair", None)
    assert home_action(bank, history[:1], None, {}, now) == ("due", None)


def test_home_new_case_and_future_review():
    history = [done("case", 0)]
    untouched = {"retry": QuizProgress(previous=("paper", "first", "first"))}
    assert home_action(family(), [], None, untouched, NOW) == ("new", None)
    assert home_action(family(), history, None, {}, NOW) == ("empty", None)
    bank = family() | family("g")
    assert home_action(bank, history, None, {}, NOW) == ("new", None)
    assert next_due(bank, history, None, NOW) == NOW + DAY
    for quiz in (QuizProgress(used_help=True), QuizProgress(results=("paper",))):
        assert home_action(bank, history, None, {"active": quiz}, NOW) == ("quiz", "active")
    # A cycle returning to case is a review even though the same role opens new families.
    history.extend([done("contrast", 1), done("transfer", 4)])
    assert home_action(bank, history, None, {}, NOW + 11 * DAY) == ("due", None)


@pytest.mark.parametrize("phase,role,focus", [("work", "drill", "calculation"),
                                              ("meaning", "bridge", "concept")])
def test_advice_for_missed_challenge_then_assisted_repair(phase, role, focus):
    bank = family()
    missed = done("case", 0, difficulty=phase, result="missed")
    finished = Session(None, 0, id=1, attempt=missed.attempt)
    advice = scheduled_advice(bank, [missed], finished, NOW)
    assert "next mixed session" in advice and "repair" in advice and focus in advice
    repair = replace(done(role, 2, difficulty="work"), session_id=2)
    history = [missed, repair]
    finished = replace(finished, id=2, attempt=repair.attempt)
    advice = scheduled_advice(bank, history, finished, NOW + 2 * DAY)
    assert "repair" not in advice and f"{(NOW + 3 * DAY).astimezone():%a %d %b, %H:%M %Z}" in advice
    assert home_action(bank, history, finished, {}, NOW + 2 * DAY) == ("empty", None)


def test_advice_uses_finished_family_and_current_time():
    bank = family() | family("g")
    history = [done("case", 0, name="g"), done("case", 0.5)]
    finished = Session(None, 0, id=1, attempt=history[-1].attempt)
    due = NOW + 1.5 * DAY
    advice = scheduled_advice(bank, history, finished, NOW + 0.5 * DAY)
    assert f"{due.astimezone():%a %d %b, %H:%M %Z}" in advice
    assert "due" in scheduled_advice(bank, history, finished, due)
    del bank["f.contrast"]
    assert "unavailable" in scheduled_advice(bank, history, finished, due)


@pytest.mark.parametrize("action", ["resume", "guide", "abandon"])
def test_first_transfer_after_restart(tmp_path, action):
    bank = family()
    db = Store(tmp_path / "restart.db")

    def finish(session, role, day):
        saved = db.save(replace(session, attempt=done(role, day).attempt), session.version, NOW + day * DAY)
        db.end(saved, NOW + day * DAY)

    for day, role in [(0, "case"), (1, "contrast")]:
        finish(db.begin(None, 5, NOW + day * DAY, item=bank[f"f.{role}"]), role, day)
    db.viewed("f", NOW + 4 * DAY)
    now = NOW + 5 * DAY
    assert home_action(bank, db.history(), None, {}, now - timedelta(seconds=1)) == ("empty", None)
    assert home_action(bank, db.history(), None, {}, now) == ("due", None)
    active = db.begin(None, 5, now, item=bank["f.transfer"])
    before = db.history()
    db = Store(db.path)
    # Leaving or cancelling the end dialog makes no new exposure.
    assert home_action(bank, db.history(), db.resume(), {}, now) == ("resume", None)
    assert db.resume() == active and db.history() == before and not summary(before)
    if action == "abandon":
        db.end(db.resume(), now)
        db.begin(None, 5, now, item=bank["f.transfer"])
    elif action == "guide":
        db.viewed("f", now + DAY / 2)
    else:
        db.viewed("other", now + DAY / 2)
    finish(db.resume(), "transfer", 7)
    expected = {"f": (True, True)} if action == "resume" else {}
    assert summary(db.history()) == expected
    for day, role in [(14, "case"), (15, "contrast"), (18, "transfer")]:
        item = choose(bank, db.history(), SESSION, NOW + day * DAY)
        assert item.role == role
        finish(db.begin(None, 5, NOW + day * DAY, item=item), role, day)
    assert summary(db.history()) == expected
