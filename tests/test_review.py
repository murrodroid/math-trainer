from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from math_trainer.items import load_bank
from math_trainer.practice import Attempt, Stage
from math_trainer.review import choose, next_due, quick_items, summary
from math_trainer.store import Entry, Session

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)
DAY = timedelta(days=1)
CASE = load_bank(Path("content"))["filter-fit.case"]
SESSION = Session(None, 10)


def family(name="f", area="mlsp"):
    return {f"{name}.{r}": CASE.model_copy(update={
        "id": f"{name}.{r}", "family": name, "role": r, "area": area,
        "minutes": {"drill": 2, "bridge": 3}.get(r, 5),
    }) for r in ("drill", "bridge", "case", "contrast", "transfer")}


def done(role, day, *, difficulty=None, name="f", quick=False, abandoned=False):
    stages = {p: Stage(result="assisted" if difficulty == p else "independent")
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
    from dataclasses import replace
    contrast = replace(done("contrast", 1), guided_at=NOW + 4 * DAY)
    history = [done("case", 0), contrast]
    assert not choose(family(), history, SESSION, NOW + 4.99 * DAY)
    assert choose(family(), history, SESSION, NOW + 5 * DAY).role == "transfer"
    assert not summary(history + [done("transfer", 4)])
    assert summary(history + [done("transfer", 5)]) == {"f": (True, True)}
