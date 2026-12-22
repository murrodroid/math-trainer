"""Independent checks for the two fixed dynamical systems families."""

from math import exp, log
from pathlib import Path

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank
from math_trainer.practice import Event, advance, learner_view, start
from math_trainer.validate import validate_bank


@pytest.fixture(scope="module")
def dynamics():
    return {key: item for key, item in load_bank(Path("content")).items()
            if item.area == "dynamical-systems"}


def test_dynamics_coverage(dynamics):
    assert set(dynamics) == {
        f"{family}.{role}" for family in ("linear-flow", "invariance")
        for role in ("case", "contrast", "transfer", "drill", "bridge")
    }
    assert not validate_bank(dynamics)
    assert dynamics["invariance.transfer"].mode == "prove"
    assert all("dynamics" in item.skills for item in dynamics.values())


def test_checked_values(dynamics):
    # Resolve (0,4) along (1,0) and (3,1) and evolve to t = log(2).
    case_x = -12 * exp(-2 * log(2)) + 4 * 3 * exp(-log(2))
    # Determinant ratio gives the coefficient along (2,1) in (1,5).
    drill_b = (1 * 5 - 2 * 1) / (1 * 1 - 2 * 2)
    # Forward displacement along (5,8) at (2,6) gives the rate of the gap.
    h = 1e-7
    x, y = 2 + 5 * h, 6 + 8 * h
    gap_rate = (y - (x**3 - x)) / h
    # On a unit total the first population grows by p times the other share.
    values = {
        "linear-flow.case": case_x,
        "linear-flow.drill": drill_b,
        "linear-flow.bridge": -1 / (4**0.5),
        "invariance.drill": gap_rate,
        "invariance.transfer": 0.25 * 0.75,
    }
    checks = {key: step.numeric for key, item in dynamics.items()
              for step in item.steps if step.numeric}
    assert checks.keys() == values.keys()
    for key, value in values.items():
        target = checks[key]
        assert target.expected == pytest.approx(value, abs=0.0001)
        assert check_number(str(value), target.expected, target.atol) == "correct"
        assert check_number(str(-value), target.expected, target.atol) == "wrong"


@pytest.mark.parametrize("decision", ["commit", "pass"])
def test_phase_lab_waits_for_prediction(dynamics, decision):
    item = dynamics["linear-flow.bridge"]
    attempt = start(item)
    for event in (Event("commit"), Event("compare"), Event("rate", "correct"),
                  Event("hint"), Event(decision), Event("compare")):
        assert "lab" not in learner_view(item, attempt)
        attempt = advance(item, attempt, event)
    assert learner_view(item, attempt)["lab"] == "phase"
    assert attempt.stages["meaning"].commitment == decision


def test_alternative_invariance_proof(dynamics):
    """Check the proposed explicit solution independently of the signed gap equation."""
    case = dynamics["invariance.case"]
    assert any("uniqueness" in criterion for criterion in case.steps[2].criteria)
    for initial in (-1, 0, 3):
        for t in (0, .5, 1):
            # x = (1 + x0) exp(t) - 1, y = x². The field is affine, so unique.
            dx = (1 + initial) * exp(t)
            x = dx - 1
            y, dy = x**2, 2 * x * dx
            if t == 0:
                assert (x, y) == (initial, initial**2)
            assert dx == pytest.approx(1+x)
            assert dy == pytest.approx(2*x+2*y)
