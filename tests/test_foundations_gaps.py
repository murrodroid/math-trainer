"""Independent calculations for the foundations topics added after the coverage audit."""

import json
from itertools import combinations, product
from math import prod, sqrt
from pathlib import Path

import pytest

from math_trainer.study import Unit


def expected_values():
    yield "logic-tables", sum(
        (not (a or b) or c) and (not c or d)
        for a, b, c, d in product((False, True), repeat=4)
    )
    yield "euclid", max(d for d in range(1, 199) if 198 % d == 270 % d == 0)
    # A tree has one fewer edge than vertices. Count outgoing edges by arity.
    yield "recursive-trees", next(
        23 - 6 - binary for binary in range(24) if 6 + 2 * binary == 22
    )
    yield "counting-identities", sum(
        len(set(team) & {0, 1, 2}) == 1 for team in combinations(range(9), 4)
    )
    pairs = sorted(product(range(7), repeat=2), key=lambda p: (sum(p), p[0]))
    yield "infinite-lists", 1 + pairs.index((4, 2))
    # The quadratic has distinct roots. Keep precisely the roots of the cubic.
    shared = [r for r in (-1, 2) if r**3 - 2*r**2 + r - 2 == 0]
    yield "polynomial-gcd", prod(7 - root for root in shared)
    edges = {"A": "BC", "B": "ACD", "C": "BD", "D": "A"}
    yield "adjacency", sum(
        "D" in edges[k] for i in edges["A"] for j in edges[i] for k in edges[j]
    )

    # Shoelace formula in the original coordinates.
    vertices = [(2, 1), (3, 5), (5, -1)]
    yield "determinants", sum(
        x*v - y*u for (x, y), (u, v) in zip(vertices, vertices[1:] + vertices[:1])
    ) / 2

    def polynomial(x):
        return 3*x*x - 5*x + 8

    yield "polynomial-bases", (polynomial(3) - polynomial(1)) / 2
    # In a quarter period (frequency 2) the initial position rotates to -v/2.
    yield "oscillators", -2 * 3
    yield "level-sets", next(x for x in range(1, 6) if sqrt(25 - x*x) == 3)
    # For u = y^2, minimise first at x = 0, then minimise -u^2 on [0,4].
    yield "flat-extrema", min(-u**2 for u in (0, 4))

    # Each free coordinate determines its opposite in the same pair. Restricting
    # entries to -1, 0, 1 therefore gives three choices per free coordinate.
    count = sum(
        a+b == c+d == e+f == a+b+c+d+e+f == 0
        for a, b, c, d, e, f in product((-1, 0, 1), repeat=6)
    )
    yield "rank-nullity", next(n for n in range(7) if 3**n == count)
    # Largest eigenvalue of the Gram matrix from its trace and determinant.
    trace = 1**2 + 2**2 + 2**2 + 1**2
    determinant = (1*1 - 2*2)**2
    yield "matrix-norms", (trace + sqrt(trace**2 - 4*determinant)) / 2

    # After x fits the middle entry, project the target onto (3,4)/5.
    # Perpendicularity to (0,1,-1) forces y and z to share the result equally.
    yield "minimum-norm", (2.5 * 3 / 5) / 2
    a = ((1, 1j), (0, 2))
    yield "normal-matrices", sum(abs(row[1])**2 for row in a) - sum(abs(x)**2 for x in a[1])

    # The squared final pivot is a ratio of leading principal determinants.
    det = 4*(10*21 - 1) - 2*(2*21 + 4) - 4*(2 + 40)
    yield "cholesky", sqrt(det / (4*10 - 2**2))
    # Entry of A X B^T evaluated as one row of a Kronecker product.
    yield "block-products", sum(
        u*v*x for (u, v), x in zip(product((2, -1), (3, -2, 1)), (1, 0, 2, 2, -1, 3))
    )
    # Integrate the scaled first component's constant derivative over two time units.
    yield "jordan-chains", 1 + 2 * (3 * 2)

    # Quadratic interpolation gives the minimising slope from three loss samples.
    def fitted(weight):
        def loss(w):
            return weight*(4-w)**2 + (4-2*w)**2

        return (loss(-1) - loss(1)) / (2*(loss(1) + loss(-1) - 2*loss(0)))

    yield "metric-fit", fitted(4) - fitted(1)

    # Integrate directly along (1+t, 2t) by Simpson's rule, exact for this quadratic.
    def power(t):
        x, y = 1+t, 2*t
        return (y + 2*x) + 2*(x + 3*y*y)

    yield "potential-work", (power(0) + 4*power(0.5) + power(1)) / 6


EXPECTED = dict(expected_values())


@pytest.fixture(scope="module")
def units():
    records = json.loads(Path("study/foundations.json").read_text(encoding="utf-8"))
    return {row["id"]: Unit.model_validate(row) for row in records if row["id"] in EXPECTED}


@pytest.mark.parametrize(("key", "value"), EXPECTED.items())
def test_foundations_gap_calculation(units, key, value):
    unit = units[key]
    numeric, = (q for q in unit.questions if q.choices is None)
    assert numeric.answer == pytest.approx(value, rel=1e-12)
    assert numeric.check(str(round(value, 3))) == "correct"
    assert numeric.check(str(round(value + 0.001, 3))) == "wrong"
    for question in unit.questions:
        if question.choices:
            for index, hint in enumerate(question.hint):
                assert question.check(index) == ("correct" if hint is None else "wrong")
                assert not hint or "$" not in hint
        else:
            assert "$" not in question.hint
