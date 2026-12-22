"""Recompute the signals and decisions quiz answers from their givens."""

import cmath
import json
from itertools import product
from math import atan2, cos, dist, pi, tau
from pathlib import Path
from statistics import mean

import pytest

from math_trainer.study import Unit


def spectrum_peak():
    # Project onto all signed Fourier modes and find the matching frequency.
    samples = [cmath.exp(1j * tau * 13 * n / 16) for n in range(16)]

    def magnitude(hz):
        return abs(sum(x * cmath.exp(-1j * tau * hz * n / 160)
                       for n, x in enumerate(samples)))

    return max(range(-80, 80, 10), key=magnitude)


def filtered_gain():
    # Compare RMS amplitudes over a full period, including the preceding sample.
    x = [cos(tau * 45 * n / 120) for n in range(8)]
    y = [mean([value, x[i - 1]]) for i, value in enumerate(x)]
    return dist(y, [0] * 8) / dist(x, [0] * 8)


def two_site_loss(w):
    return dist([3 * w, -w], [4, -3])**2 / 2


def euler_simulation():
    x = 2
    for _ in range(2):
        u = -x
        x += 0.5 * (-2 * x + u)
    return x


def targets():
    # Coefficient of z² in the product of the patch and kernel polynomials.
    convolution = sum(x * k for i, x in enumerate((3, 1, 5))
                      for j, k in enumerate((2, -1, 0)) if i + j == 2)
    kernels = list(product(range(4), range(3), range(3), range(3)))
    states = list(product(range(5), ("A", "B"), range(1, 4)))
    # Four of five equally likely branches exploit. Within each, enumerate
    # every possible uniform random draw, including the greedy arm itself.
    arms = [0 if branch else draw for branch, draw in product(range(5), range(4))]
    return {
        "image-distance": cos(atan2(2, 1)),
        "convolution-or-correlation": convolution,
        "shared-kernels": len(kernels) + 4,
        "fourier-bins": spectrum_peak(),
        "filter-before-decimating": filtered_gain(),
        "word-representations": mean([3, -2, 5]),
        "attention-mask": mean([-3, 5, 5, 5]),
        "shared-gradients": (two_site_loss(2.001) - two_site_loss(1.999)) / 0.002,
        "state-and-horizon": len(states),
        "value-and-policy-iteration": sum(3 * 0.75**n for n in range(200)),
        "sampled-feedback": euler_simulation(),
        # Complete the square to check the minimiser of (6+2u)² + 2u².
        "control-effort": -24 / (2 * 6),
        "exploring-actions": arms.count(0) / len(arms),
        "returns-and-bootstraps": 1 + 0.5 * (-2 + 0.5 * 6),
        "on-and-off-policy": mean([4, 2 + 0.8 * 1]),
        # Change in prediction = step size times error times feature overlap.
        "shared-features": 2 + 0.25 * (5 - 1) * (2 - 1),
    }


@pytest.fixture(scope="module")
def units():
    records = json.loads(Path("study/applications.json").read_text(encoding="utf-8"))
    return {row["id"]: Unit.model_validate(row) for row in records}


def test_application_coverage(units):
    assert len(units) == 26
    assert units.keys() >= targets().keys()


@pytest.mark.parametrize(("key", "expected"), targets().items())
def test_application_calculation(units, key, expected):
    question, = (q for q in units[key].questions if q.choices is None)
    assert question.answer == pytest.approx(expected, abs=1e-10)
    assert question.check(f"{expected:.3f}") == "correct"
    assert question.check(f"{expected + 0.001:.3f}") == "wrong"
