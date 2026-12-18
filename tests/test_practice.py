import json
from pathlib import Path

import pytest

from math_trainer.items import Item, load_bank
from math_trainer.practice import Event, advance, learner_view, start


@pytest.fixture
def case():
    return load_bank(Path("content"))["filter-fit.case"]


def play(item, attempt, *actions):
    for action in actions:
        event = action if isinstance(action, Event) else Event(action)
        attempt = advance(item, attempt, event)
    return attempt


def at_work(item):
    return play(item, start(item), "commit", "commit", "compare",
                Event("rate", "correct"), Event("rate", "correct"))


def test_hidden_until_both_commit(case):
    a = start(case)
    for step in case.steps[:2]:
        for count in range(3):
            view = learner_view(case, a)
            assert view["phase"] == step.phase
            assert view["ask"] == step.ask
            if count:
                assert view["hint"] == step.hints[count - 1]
            hidden = [case.id, case.verification, "02471", "0.333", "minimum average cost",
                      *case.method_terms, *(s.reference for s in case.steps)]
            assert all(text.lower() not in json.dumps(view).lower() for text in hidden)
            if count < 2:
                a = play(case, a, "hint")
        with pytest.raises(ValueError):
            play(case, a, "hint")
        a = play(case, a, "commit")
    assert "reference" not in learner_view(case, a)
    a = play(case, a, "compare")
    assert learner_view(case, a)["reference"] == case.steps[0].reference
    a = play(case, a, Event("rate", "correct"))
    assert learner_view(case, a)["reference"] == case.steps[1].reference
    assert "0.333" not in json.dumps(learner_view(case, a))
    a = play(case, a, Event("rate", "correct"))
    assert a.stages["goal"].result == a.stages["method"].result == "assisted"


def test_drill(case):
    data = case.model_dump(exclude_none=True)
    data.update(id="filter-fit.drill", role="drill", minutes=2, steps=data["steps"][2:])
    drill = Item.model_validate(data)
    a = start(drill)
    assert a.phase == "work"
    assert list(a.stages) == ["work", "meaning"]


@pytest.mark.parametrize("event", [Event("compare"), Event("submit", "1"), Event("rate", "correct"),
                                   Event("commit", "draft"), Event("unknown")])
def test_rejected_event_is_atomic(case, event):
    a = play(case, start(case), "commit")
    before = repr(a)
    with pytest.raises(ValueError):
        advance(case, a, event)
    assert repr(a) == before


def test_changed_revision(case):
    a = start(case)
    changed = case.model_copy(update={"revision": 2})
    with pytest.raises(ValueError):
        advance(changed, a, Event("commit"))
    with pytest.raises(ValueError):
        learner_view(changed, a)


def test_help_stays_local(case):
    original = at_work(case)
    a = play(case, original, Event("submit", "0.334"))
    assert original.stages["work"].first_check is None
    assert "0.333" not in json.dumps(learner_view(case, a))
    a = play(case, a, Event("submit", "0.333"), "compare", Event("rate", "correct"),
             "commit", "compare", Event("rate", "correct"))
    assert a.stages["work"].first_check == "wrong"
    assert a.stages["work"].retries == 1
    assert a.stages["work"].evidence == "numeric"
    assert "0.334" not in repr(a)
    view = learner_view(case, a)
    assert view["results"] == {"goal": "independent", "method": "independent",
                               "work": "assisted", "meaning": "independent"}
    assert view["difficulty"] == "work"
    assert view["sources"] == [s.locator for s in case.sources]
    assert view["skills"] == case.skills
    with pytest.raises(ValueError):
        play(case, a, "commit")


@pytest.mark.parametrize("event, rating, result, evidence", [
    (Event("pass"), "correct", "missed", "self"),
    (Event("commit"), "guess", "assisted", "self"),
    (Event("commit"), "correct", "independent", "self"),
    (Event("submit", ".2"), "correct", "missed", "numeric"),
    (Event("submit", ".333"), "missed", "missed", "numeric"),
    (Event("submit", ".333"), "correct", "independent", "numeric"),
])
def test_work_evidence(case, event, rating, result, evidence):
    a = play(case, at_work(case), event, "compare", Event("rate", rating))
    assert a.stages["work"].result == result
    assert a.stages["work"].evidence == evidence
    assert a.phase == "meaning"
    assert "Removing it raises" not in json.dumps(learner_view(case, a))


def test_invalid_and_blank_are_not_failed_checks(case):
    a = play(case, at_work(case), Event("submit", "no"), Event("submit", " "))
    assert a.stages["work"].first_check is None
    a = play(case, a, "commit", "compare", Event("rate", "correct"))
    assert a.stages["work"].result == "independent"


def test_pass_does_not_skip_other_decision(case):
    a = play(case, start(case), "pass")
    assert a.phase == "method"
    a = play(case, a, "commit", "compare", Event("rate", "correct"), Event("rate", "correct"))
    assert a.stages["goal"].result == "missed"
    assert a.stages["method"].result == "independent"
