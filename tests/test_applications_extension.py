"""Recompute the ten application quiz targets independently of the answer keys."""

import cmath
import json
from itertools import product
from math import atan2, cos, tau
from pathlib import Path
from statistics import mean

import pytest

from math_trainer.study import Unit


def pooled_size():
    # Enumerate valid starts in each padded axis, then form disjoint pairs.
    def pairs(length):
        starts = iter(i for i in range(0, length + 2, 2) if i + 3 <= length + 2)
        return zip(starts, starts)

    return len(list(product(pairs(17), pairs(21), range(4))))


def first_filtered_sample():
    # Inverse DFT at index zero is the mean of the products of coefficients.
    def coefficient(samples, k):
        return sum(x * cmath.exp(-1j * tau * k * n / 5) for n, x in enumerate(samples))

    return sum(coefficient([1, 0, 0, 2, 3], k) * coefficient([2, -1, 3], k)
               for k in range(5)).real / 5


def lost_fraction():
    # The two columns have equal norms and a positive dot product, so the
    # dominant right singular vector is proportional to (1, 1).
    rows = [(3, 3), (2, 0), (0, 2)]
    loss = sum((x - mean(row))**2 for row in rows for x in row)
    return loss / sum(x**2 for row in rows for x in row)


def local_prediction():
    # A symmetric difference along the proposed step is exact for a quadratic.
    def rollout(t):
        return (3 - 0.25 * t)**2 - 4 + 0.5 * t

    return rollout(0) + (rollout(1) - rollout(-1)) / 2


def targets():
    burst = set(range(91, 123))
    windows = [range(i, i + 96) for i in range(0, 241, 24) if i + 96 <= 241]
    # Expand the PID command in the previous integral and the two errors.
    current_gain = 2 + 0.5 * 0.25 + 0.75 / 0.25
    previous_gain = -0.75 / 0.25
    # Sum the contribution of every previous activation to the current trace.
    credit = sum((0.8 * 0.5)**(2 - t) * x for t, x in enumerate([1, 1, 0]))
    return {
        "stride-and-pooling": pooled_size(),
        "frequency-filtering": first_filtered_sample(),
        "spectrograms": sum(burst.issubset(window) for window in windows),
        "latent-semantics": lost_fraction(),
        "relative-embeddings": cos(atan2(4, -3) - atan2(-12, 5)),
        "pid-control": current_gain * 2 + previous_gain * 4 + 0.5 * 1.5,
        "local-linearisation": local_prediction(),
        "multistep-returns": -1 + 0.5 * (3 + 0.5 * (2 + 0.5 * 10)),
        "eligibility-traces": 0.25 * -3 * credit,
        "replay-targets": max(-2 + 0.75 * value - 5.5 for value in (1, 8)),
    }


@pytest.fixture(scope="module")
def units():
    records = json.loads(Path("study/applications.json").read_text(encoding="utf-8"))
    keys = targets().keys()
    return {row["id"]: Unit.model_validate(row) for row in records if row["id"] in keys}


@pytest.mark.parametrize(("key", "expected"), targets().items())
def test_application_extension_calculation(units, key, expected):
    question, = (q for q in units[key].questions if q.choices is None)
    assert question.answer == pytest.approx(expected, abs=1e-10)
    assert question.check(f"{expected:.3f}") == "correct"
    assert question.check(f"{expected + 0.001:.3f}") == "wrong"
