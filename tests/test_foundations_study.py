"""Independent checks for the foundations study set."""

import cmath
import json
from itertools import combinations, product
from math import exp, log, pi, sqrt
from pathlib import Path

import pytest

from math_trainer.items import plain_text


def expected_values():
    # Enumerate sets, pairs, calendar events and graph walks directly.
    yield "quantifiers", len(set(range(10)) - {x*x for x in range(-3, 4)})
    yield "induction", 2**5 - 1  # Adding one to every term gives a doubling sequence.
    yield "overlap", sum(bool({0, 1}.intersection(pair)) for pair in combinations(range(6), 2))
    yield "relations", len({frozenset(s) for s in product("ABC", repeat=3)})
    yield "congruences", min(set(range(2, 60, 6)).intersection(range(5, 60, 9)))
    edges = {"A": "BC", "B": "C", "C": "AB"}
    yield "graph-walks", sum("B" in edges[c] for b in edges["A"] for c in edges[b])

    yield "complex-roots", ((1 + 1j)**4).real
    # Cramer's rule checks the two coordinate solves independently of elimination.
    yield "elimination", (19 - 3 * 7) / (5 - 3 * 2)
    yield "basis-change", (-11 - 2 * 2) / (-1 - 2)
    # A unit normal to both columns is (1,-1,-1)/sqrt(3).
    yield "orthogonal-fit", ((1 - 0 - 2) / sqrt(3))**2
    yield "spectrum", (10 + sqrt(10**2 - 4 * (25 - 4))) / 2
    # Construct one matrix with the specified squared singular values.
    delta = (5 - 5, 3, 2)
    yield "svd", sum(d*d for d in delta)
    yield "fourier-modes", sum(x * cmath.exp(-2j*pi*2*n/4)
                               for n, x in enumerate([3, -1, 2, -2])).real

    t = log(2)
    yield "ode-modes", exp(-2*t) * (7 + 3 * (exp(2*t) - 1))
    # The central difference is exact on this quadratic.
    def cost(h):
        x, y = 2 + h, -1 + 2*h
        return x*y + (x+y)**2
    yield "chain-rule", (cost(1) - cost(-1)) / 2
    x, y = 0.2, 0.1
    yield "curvature", 3 + x - 2*y + x*x + 3*x*y + 2*y*y
    # The squared radius is uniform on [0,4] under uniform disc area.
    yield "change-of-variables", pi * 2**2 * ((0 + 4) / 2)

    # Simpson's rule integrates the field dotted with the velocity exactly here.
    def work(t):
        x, y = 2*t, t*t
        return -y*2 + x*(2*t)
    yield "fields", (work(0) + 4*work(0.5) + work(1)) / 6


@pytest.fixture(scope="module")
def units():
    records = json.loads(Path("study/foundations.json").read_text())
    assert len(records) == 28
    return {entry["id"]: entry for entry in records}


@pytest.mark.parametrize(("key", "value"), list(expected_values()))
def test_foundations_unit(units, key, value):
    unit = units[key]
    numeric, = [q for q in unit["questions"] if "choices" not in q]
    assert numeric["answer"] == pytest.approx(value, rel=1e-12)
    for field in ("title", "idea", "example", "source"):
        assert plain_text(unit[field])
    for q in unit["questions"]:
        for text in (q["ask"], q["why"], *q.get("choices", [])):
            assert plain_text(text)
