"""Independent checks for the additional foundations quizzes."""

import json
from itertools import product
from math import sqrt
from pathlib import Path

import pytest

from math_trainer.study import Unit


def expected_values():
    # For each possible count, put the spikes exactly at threshold and the rest at zero.
    yield "counterexamples", max(
        n for n in range(12) if sum(x*x for x in [4]*n + [0]*(11-n)) / 11 <= 9
    )
    yield "functions-and-sets", sum(
        sum(a != b for a, b in zip(log, log[1:])) == 3
        for log in product((0, 1), repeat=8)
    )
    labels = [(a, b) for a, b in product(range(3), repeat=2) if a != b]
    yield "pigeonhole", 1 + max(map(sum, product(range(4), repeat=len(labels))))

    # The remainder interpolates the dividend at both roots of the divisor.
    def polynomial(t):
        return t**5 - 3*t**3 + 2*t**2 - 4*t + 9

    r = sqrt(2)
    yield "polynomial-division", (polynomial(r) - polynomial(-r)) / (2*r)

    # Equal degrees along this path give the same value at every nonzero scale.
    def response(x, y):
        return 8*x*x*y / (x**4 + 4*y*y)

    yield "limits", response(-0.125, -0.125**2)

    # This cubic attains the stated third derivative bound along the step.
    yield "taylor-error", 2 * (0.6*0.3 - 0.8*(-0.4))**3

    # Centred differences are exact on this quadratic in the real step size.
    def loss(t):
        return abs((3 - 1j) + (2 + 1j)*1j*t)**2 / 2

    yield "adjoints", (loss(1) - loss(-1)) / 2

    # For 2 by 2 positive P, trace(P)^2 = trace(P^2) + 2 det(P).
    # The off-diagonal entry of P^2 equals that of P times trace(P).
    determinant = sqrt(13**2 - 12**2)
    yield "polar-factors", -12 / sqrt(26 + 2*determinant)

    # The second row is perpendicular to (3,4) and the reflector reverses orientation.
    yield "matrix-structure", (-4*2 + 3*(-1)) / 5

    # Maximise each signed row action over corners with its own coordinate fixed to one.
    rows = [(-5, -2, 0), (1, -4, -1), (-0.5, 2, -3.5)]
    yield "spectral-bounds", max(
        sum(a*x for a, x in zip(row, corner))
        for i, row in enumerate(rows)
        for corner in product((-1, 1), repeat=3) if corner[i] == 1
    )


EXPECTED = dict(expected_values())


@pytest.fixture(scope="module")
def units():
    records = json.loads(Path("study/foundations.json").read_text(encoding="utf-8"))
    return {row["id"]: Unit.model_validate(row) for row in records if row["id"] in EXPECTED}


@pytest.mark.parametrize(("key", "value"), EXPECTED.items())
def test_additional_foundations_calculation(units, key, value):
    unit = units[key]
    numeric, = (q for q in unit.questions if q.choices is None)
    assert numeric.answer == pytest.approx(value, rel=1e-12)
    assert numeric.check(str(round(value, 3))) == "correct"
    for q in unit.questions:
        hints = q.hint if isinstance(q.hint, list) else [q.hint]
        assert all("$" not in hint for hint in hints if hint)
