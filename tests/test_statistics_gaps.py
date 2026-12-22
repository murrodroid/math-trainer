"""Recompute the statistics and modelling checks independently of the answer keys."""

import json
from itertools import product
from math import comb, fsum
from pathlib import Path
from statistics import NormalDist, linear_regression, mean, median, pvariance

import pytest

from math_trainer.study import Unit


def scalar_checks():
    # Represent the two routes by equally likely parcels and average their times directly.
    route_a = [3] * 6 + [1] * 6
    route_b = [3] * 2 + [1] * 6
    # Two of five equally likely symbols mean success in each transmission.
    runs = product((0, 0, 0, 1, 1), repeat=5)
    # Sum all the upper tail masses, avoiding subtraction of nearly equal probabilities.
    tail = fsum(comb(100, k) * 99**(100 - k) / 100**100 for k in range(2, 101))
    normal = NormalDist(34, 4)

    lifetimes = [35] * 50 + [25] * 30 + [15] * 20
    # Average conditional lengths at midpoints on the denominator axis.
    widths = [max(0, 1 - 2 * (i + 0.5) / 100) for i in range(100)]
    # Construct Y from the standardised X and an independent standard normal.
    shared_scale = -0.75 * 4
    noise_variance = 4**2 - shared_scale**2
    constant = mean([2, 3, 7])
    times = [2, 3, 3, 4, 43]
    # On this region only the second hidden unit contributes, giving 1 - (2 - x)/2.
    x = -2
    assert 3 * x + 1 < 0 and -x + 2 > 0
    # Tenths of a responsibility become replicated unit-weight observations.
    copies = [0] * 2 + [4] * 7 + [10] * 6
    temperatures = [10, 12, 20]
    averages = [shared + mean(noises)
                for shared in (-2, 2) for noises in product((-3, 3), repeat=4)]

    def objective(w):
        return ((w - 4)**2 + (w - 8)**2 + w**2) / 2

    h = 1e-5
    gradient = (objective(2 + h) - objective(2 - h)) / (2 * h)
    # Sum all ordered squared differences and divide by twice the cluster size.
    points = [0, 1, 4, 8, 10]
    groups = [[p for p in points if abs(p - c) < abs(p - (10 - c))] for c in (0, 10)]
    return {
        "outcome-mass": mean(route_a + route_b),
        "success-counts": mean(sum(bits) == 3 and bits[-1] == 1 for bits in runs),
        "rare-counts": tail,
        "normal-scores": normal.cdf(38) - normal.cdf(30),
        "hazard": mean(t > 30 for t in lifetimes if t > 20),
        "ratios": mean(widths),
        "gaussian-conditioning": noise_variance,
        "prediction-time": mean((y - constant)**2 for y in (3, 9)),
        "data-audit": mean(times) - median(times),
        "line-fit": linear_regression([0, 1, 3], [2, 2, 7]).slope,
        "network-output": x / 2,
        "mixture-update": mean(copies),
        "array-axes": len(temperatures) * pvariance(temperatures),
        "shared-noise": pvariance(averages),
        "penalty-step": 2 - 0.1 * gradient,
        "cluster-starts": sum(sum((a - b)**2 for a, b in product(g, repeat=2)) / (2 * len(g))
                              for g in groups),
    }


def test_statistics_gap_calculations():
    rows = json.loads(Path("study/statistics.json").read_text(encoding="utf-8"))
    checks = scalar_checks()
    units = [Unit.model_validate(row) for row in rows if row["id"] in checks]
    assert len(units) == len(checks)
    assert {unit.id for unit in units} == set(checks)
    for unit in units:
        value = checks[unit.id]
        question, = (q for q in unit.questions if q.choices is None)
        assert question.answer == pytest.approx(value, abs=1e-8), unit.id
        assert question.check(f"{value:.3f}") == "correct", unit.id
        assert question.check(f"{value + .002:.3f}") == "wrong", unit.id
