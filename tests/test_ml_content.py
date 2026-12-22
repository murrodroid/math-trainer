"""Independent checks for the fixed Machine Learning exercises."""

from math import sqrt
from pathlib import Path

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank
from math_trainer.validate import validate_bank


@pytest.fixture(scope="module")
def bank():
    return {key: item for key, item in load_bank(Path("content")).items()
            if item.area == "machine-learning"}


def test_machine_learning_families(bank):
    for family, lab in (("projection", "covariance"), ("regression", "descent")):
        roles = {item.role for item in bank.values() if item.family == family}
        assert roles == {"case", "drill", "bridge", "contrast", "transfer"}
        assert bank[f"{family}.bridge"].lab == lab
    assert not validate_bank(bank)


def check_target(bank, key, answer):
    work = next(step for step in bank[key].steps if step.phase == "work")
    target = work.numeric
    assert target.expected == pytest.approx(answer)
    assert check_number(f"{answer:.3f}", target.expected, target.atol) == "correct"
    assert check_number(f"{answer + .001:.3f}", target.expected, target.atol) == "wrong"


def test_independent_and_correlated_runs(bank):
    # Divide each time by the number of cuts. Find the minimum-variance
    # unbiased blend of the two resulting estimates, allowing for covariance.
    for role, covariance in (("case", 0), ("contrast", 1)):
        v1, v2, cross = 1, 4 / 9, covariance / 3
        share = (v2 - cross) / (v1 + v2 - 2 * cross)
        check_target(bank, f"regression.{role}", share * 2 + (1 - share) * 5)


def test_weighted_update(bank):
    # Central differences are exact on this quadratic.
    def loss(a, b):
        x, y = a + b - 3, 2 * b - 1
        return x * x + x * y + y * y

    da = (loss(2, 0) - loss(0, 0)) / 2
    db = (loss(1, 1) - loss(1, -1)) / 2
    check_target(bank, "regression.drill", loss(1 - da / 10, -db / 10))
    check_target(bank, "regression.bridge", sum((1 / sd)**2 for sd in (1, .5)) / 2)


def test_depth_gradient(bank):
    # Fitting all equally precise independent pulses gives the same slope
    # as fitting three means with the intercept left free.
    depths = [0] * 4 + [1] * 4 + [2]
    temps = [10] * 4 + [14] * 4 + [14]
    mean = sum(depths) / len(depths)
    slope = sum((x - mean) * y for x, y in zip(depths, temps)) / sum(
        (x - mean)**2 for x in depths)
    check_target(bank, "regression.transfer", slope)


def test_image_scores(bank):
    # Undo the change of units, then solve the two-dimensional problem.
    x, y, cross = 500 / 10**2, 2, 20 / 10
    largest = (x + y + sqrt((x - y)**2 + 4 * cross**2)) / 2
    ratio = (largest - x) / cross
    check_target(bank, "projection.case", largest)
    check_target(bank, "projection.contrast", 10 * ratio)


def test_projection_drills(bank):
    # x1=2a and x2=(a+sqrt(7)b)/2 for independent unit signs a,b.
    scores = [(6 * a - 2 * (a + sqrt(7) * b)) / 5 for a in (-1, 1) for b in (-1, 1)]
    check_target(bank, "projection.drill", sum(s * s for s in scores) / len(scores))
    # The discarded unit direction is (1,-1)/sqrt(2).
    check_target(bank, "projection.bridge", (2 + 2 - 2 * .5) / 2)


def test_robot_reconstruction(bank):
    p, q = (2, -1, 2), (1, 2, 0)
    assert sum(a * b for a, b in zip(p, q)) == 0
    pp, qq = sum(a * a for a in p), sum(b * b for b in q)
    assert qq < pp < 2 * qq
    check_target(bank, "projection.transfer", qq / 2)
