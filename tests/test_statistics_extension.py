"""Check probability and model evaluation quizzes by alternative calculations."""

import json
from itertools import product
from math import exp, fsum, log, sqrt
from pathlib import Path
from statistics import covariance, mean, variance

import pytest

from math_trainer.study import Unit


def scalar_checks():
    # Find the first sample size whose 96% Chebyshev interval fits the tolerance.
    size = next(n for n in range(1, 100) if 5 / sqrt(n * 0.04) <= 3)

    # Integrate the mass inside the standardised disk using midpoint annuli.
    dr = sqrt(3) / 20000
    radii = ((i + 0.5) * dr for i in range(20000))
    inside = fsum(r * exp(-r**2 / 2) * dr for r in radii)

    # In the upper corner of the 2 by 3 rectangle the excluded area is triangular.
    def cdf(t):
        return 1 - (5 - t)**2 / (2 * 6)

    # Each uniform time falls in one of five equally likely one-minute bins.
    bins = product(range(5), repeat=4)
    second_arrival = mean(sorted(draw)[1] < 2 for draw in bins)
    odds = (1 / 4) * (0.8 / 0.1) * (0.75 / 0.25)

    # Divide every exponential by that of the observed class before taking logs.
    def loss(delta):
        return log(1 + exp(-delta) / 3 + 2 * exp(-delta) / 3)

    # Gini impurity equals mean squared distance to the two-class probability vector.
    def brier(labels):
        p = mean(labels)
        return mean((y - p)**2 + ((1 - y) - (1 - p))**2 for y in labels)

    left, right = [1, 1, 1, 0], [1, 0, 0, 0, 0, 0]
    split_loss = mean([brier(left)] * len(left) + [brier(right)] * len(right))
    a, b = [5, 11, 4, 8], [3, 8, 5, 8]
    paired_variance = variance(a) + variance(b) - 2 * covariance(a, b)

    # Integrate the empirical ROC curve, stepping tied scores together.
    positives, negatives = [0.8, 0.4, 0.3], [0.6, 0.4, 0.1, 0.2]
    roc = [(0, 0)]
    for cutoff in sorted(set(positives + negatives), reverse=True):
        roc.append((mean(s >= cutoff for s in negatives), mean(s >= cutoff for s in positives)))
    auc = sum((x1 - x0) * (y0 + y1) / 2 for (x0, y0), (x1, y1) in zip(roc, roc[1:]))

    # An independent two-point outcome law with mean 5 and variance 4.
    risk = mean((x / 2 - y)**2 for x, y in product((2, 8), (3, 7)))
    return {
        "tail-bounds": size,
        "gaussian-radius": 1 - inside,
        "sums-of-variables": (cdf(4.26) - cdf(4.24)) / 0.02,
        "order-statistics": second_arrival,
        "naive-bayes": odds / (1 + odds),
        "softmax": (loss(1e-5) - loss(-1e-5)) / 2e-5,
        "tree-splits": brier(left + right) - split_loss,
        "paired-errors": sqrt(paired_variance / len(a)),
        "ranking-and-calibration": auc,
        "regularisation": risk,
    }


def test_statistics_extension_calculations():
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
