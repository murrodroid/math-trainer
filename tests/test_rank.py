"""Cross-check which predictions survive a change of fitted coefficients."""

from pathlib import Path

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank


@pytest.mark.parametrize(("role", "rows", "outputs", "fits", "fixed", "varies"), [
    ("bridge", [(1, 2), (3, 6)], [12, 36], [(2, 5), (8, 2)], (4, 8), (2, 2)),
    ("drill", [(1, 0, 1), (0, 1, 1), (1, 1, 2)], [4, 7, 11],
     [(2, 5, 2), (4, 7, 0)], (2, 1, 3), (2, 1, 2)),
])
def test_rank_predictions(role, rows, outputs, fits, fixed, varies):
    item = load_bank(Path("content"))[f"rank.{role}"]
    assert item.area == "machine-learning"
    assert "linear-algebra" in item.skills

    def predict(row, weights):
        return sum(x * w for x, w in zip(row, weights, strict=True))

    for weights in fits:
        assert [predict(row, weights) for row in rows] == outputs
    assert predict(varies, fits[0]) != predict(varies, fits[1])
    # Each fixed row is the first row plus the last row.
    combined = [a + b for a, b in zip(rows[0], rows[-1], strict=True)]
    assert tuple(combined) == fixed
    target = item.steps[0].numeric
    assert {predict(fixed, weights) for weights in fits} == {target.expected}
    assert check_number(str(target.expected).replace(".", ","), target.expected, target.atol) == "correct"
    assert check_number(str(target.expected + .001), target.expected, target.atol) == "wrong"
