"""Recompute the scalar checkpoints from independent representations."""

import json
from itertools import combinations, product
from math import exp, fsum
from pathlib import Path
from statistics import mean, pvariance

import pytest

from math_trainer.study import Unit


def scalar_checks():
    # Use counts for a population of 100 and enumerate all unordered samples.
    flagged = [True] * 18 + [False] * 4
    draws = list(combinations([1] * 3 + [0] * 5, 2))
    # Sum the non-empty count probabilities rather than subtracting the empty one.
    term = exp(-0.5)
    nonempty = 0.0
    for k in range(1, 25):
        term *= 0.5 / k
        nonempty += term
    # Fair bits with a repeated sensor and independent centred signs.
    totals = [a + b + a for a, b in product((0, 1), repeat=2)]
    pairs = [(a + b, 2 * a - b) for a, b in product((-2, 2), (-3, 3))]
    # Equal-width bins count mass in the transformed uniform and the conditional slice.
    uniform = [-1 + (i + 0.5) / 100 for i in range(400)]
    slice_y = [(i + 0.5) / 100 for i in range(25, 100)]
    # Integrate the second-arrival density 4t exp(-2t) up to one hour.
    times = [(i + 0.5) / 10000 for i in range(10000)]
    next_arrival = 1 - fsum(4 * t * exp(-2 * t) for t in times) / len(times)
    # Construct members with a common component of variance 3 and private variance 6.
    averages = [shared * 3**0.5 + mean(noise) * 6**0.5
                for shared, *noise in product((-1, 1), repeat=5)]
    neighbours = sorted([(0, 20), (3, 7), (5, 5), (7, 12), (12, 32)],
                        key=lambda pair: abs(pair[0] - 4))
    return {
        "event-dependence": mean(flagged),
        "finite-sampling": mean(a != b for a, b in draws),
        "count-models": nonempty,
        "sums-and-variation": pvariance(totals),
        "averages-and-approximation": (65 * 16 - 60 * 16) / (16 * 8**2)**0.5,
        "transformed-variables": mean(u**2 <= 4 for u in uniform),
        "waiting-times": next_arrival,
        "conditional-means": mean(slice_y),
        "covariance-and-prediction": mean(x * y for x, y in pairs),
        "likelihood-and-loss": (0.8 / 0.4) * (0.75 / 0.5),
        "validation-design": mean([1] * 2 + [0] * 3 + [1] * 3 + [0] * 12),
        "decision-costs": mean([10] * 8 + [1] * 28 + [0] * 964),
        "distance-and-features": mean(y for _, y in neighbours[:3]),
        "ensembles-and-variance": pvariance(averages),
        "clusters-and-mixtures": 1 / (1 + 3 * (0.1 / 0.6)),
        "density-and-alerts": mean(0.25 if abs(x - 0.5) <= 2 else 0
                                   for x in (0, 1, 1.5, 4, 10)),
    }


def test_statistics_calculations():
    rows = json.loads(Path("study/statistics.json").read_text(encoding="utf-8"))
    assert len(rows) == 42
    checks = scalar_checks()
    units = [Unit.model_validate(row) for row in rows if row["id"] in checks]
    assert len(units) == 16
    assert {unit.id for unit in units} == set(checks)
    for unit in units:
        value = checks[unit.id]
        question, = (q for q in unit.questions if q.choices is None)
        assert question.answer == pytest.approx(value, abs=1e-8), unit.id
        assert question.check(f"{value:.3f}") == "correct", unit.id
        assert question.check(f"{value + .002:.3f}") == "wrong", unit.id
