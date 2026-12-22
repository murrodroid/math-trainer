"""Recompute the nine applied quiz calculations from their stated data."""

import json
from bisect import bisect_right
from cmath import exp
from itertools import pairwise, product
from math import pi, sqrt
from pathlib import Path
from statistics import mean

import pytest

from math_trainer.study import Unit


def expected_values():
    levels = sorted([0, 2, 3, 1, 0, 3, 2, 1])
    yield "image-histograms", 7 * bisect_right(levels, 1) // len(levels)
    yield "learning-curves", (43 - 18) / 100

    # Invert the two conjugate bins with zero phase to measure the peak.
    samples = [sum(12 * exp(2j * pi * k * n / 8) for k in (2, 6)).real / 8
               for n in range(8)]
    yield "fft-scaling", (max(samples) - min(samples)) / 2

    lines = ["up down up up", "up left up down", "down up"]
    yield "sequence-counts", mean(b == "down" for line in lines
                                  for a, b in pairwise(line.split()) if a == "up")
    yield "transformer-context", sum(k <= q for q, k in product(range(6), repeat=2))

    # Enumerate equally likely outcomes, expanding both the policy and its reward law.
    paths = [(1, 8), (1, 0)] + [(2, 6)] * 6
    yield "policy-returns", mean(first + second / 2 for first, second in paths)
    outcomes = [(-4, 0)] + [(2, 5)] * 3
    yield "model-replay", mean(r + 0.8*v for r, v in outcomes)

    forms = "foam foamed suds foamed foamer foamed foam".split()
    yield "embedding-transfer", mean(t in {"foamed", "foamer"} for t in forms if t != "foam")

    # Recover the inner product from the difference of squared lengths.
    q, k = (2, -1, 0, 3), (-1, 2, 7, 3)
    difference = sum((a + b)**2 - (a - b)**2 for a, b in zip(q, k))
    yield "attention-heads", difference / (4 * sqrt(len(q)))


EXPECTED = dict(expected_values())


@pytest.fixture(scope="module")
def units():
    rows = json.loads(Path("study/applications.json").read_text(encoding="utf-8"))
    return {row["id"]: Unit.model_validate(row) for row in rows if row["id"] in EXPECTED}


@pytest.mark.parametrize(("key", "value"), EXPECTED.items())
def test_applications_gap_calculation(units, key, value):
    unit = units[key]
    numeric, = (q for q in unit.questions if q.choices is None)
    assert numeric.answer == pytest.approx(value, abs=1e-12)
    assert numeric.check(f"{value:.3f}") == "correct"
    assert numeric.check(f"{value + .001:.3f}") == "wrong"
    assert "$" not in numeric.hint
    for question in unit.questions:
        if question.choices:
            for index, hint in enumerate(question.hint):
                assert question.check(index) == ("correct" if hint is None else "wrong")
                assert not hint or "$" not in hint
