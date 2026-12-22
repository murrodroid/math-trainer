"""Author checks for alternate problems in the foundations reference."""

from itertools import product
from math import gcd, isclose, lcm, log, pi, sqrt
from pathlib import Path
from random import Random

import pytest

from math_trainer import foundation_notes, foundation_variants
from math_trainer.maths import render_math
from math_trainer.study import load_units

QUIZZES = {u.id: {q.ask for q in u.questions} for u in load_units(Path("study"))["foundations"]}


@pytest.mark.parametrize("key", sorted(foundation_notes.NOTES))
def test_distinct_foundation_forms(key):
    seen = QUIZZES[key] | set(foundation_notes.NOTES[key])
    for form in (1, 2, 3):
        prompts, targets = set(), set()
        for seed in range(60):
            item = foundation_variants.build(key, form, Random(seed))
            assert item == foundation_variants.build(key, form, Random(seed))
            ask, target, hint, why = item
            assert ask not in seen and ask != foundation_notes.build(key, Random(seed))[0]
            assert ask and hint and why
            prompts.add(ask)
            if seed < 4:
                for text in (ask, hint, why):
                    assert render_math(text)
            if form == 2:
                assert round(target, 3) == target
                targets.add(target)
            else:
                assert target is None
        assert len(prompts) >= 8
        seen.update(prompts)
        if form == 2:
            assert len(targets) >= 8


class FixedPair:
    def __init__(self, a, b):
        self.values = iter((a, b))

    def randint(self, lo, hi):
        assert (lo, hi) == (2, 13)
        return next(self.values)


def test_changed_assumptions_change_the_conclusion():
    for a, b in product(range(2, 14), repeat=2):
        def problem(key, form):
            return foundation_variants.build(key, form, FixedPair(a, b))

        ask, _, _, why = problem("induction", 3)
        assert f"u₀ = {a}" in ask
        assert ("alternates" in why) == ((a*a + b) % 2 != a % 2)
        ask, _, _, why = problem("curvature", 3)
        assert "(t,t)" in ask and "origin" in ask
        assert ("strict local minimum" in why) == (b > a)
        assert ("strict local maximum" in why) == (b < a)
        assert ("Higher terms" in why) == (b == a)


@pytest.mark.parametrize("a", range(2, 14))
def test_alternate_calculations(a):
    for b in range(2, 14):
        _check_calculations(a, b)


def _check_calculations(a, b):
    n = a + b

    # Extend legal bitstrings by one digit, excluding the transition 10.
    rows = [(0,), (1,)]
    for _ in range(n-1):
        rows = [row + (bit,) for row in rows for bit in (0, 1) if row[-1] <= bit]
    zigzag = [0] + [v for k in range(1, a*b+1) for v in (k, -k)]
    counts = [1]
    for _ in range(a):
        counts = [1] + [x+y for x, y in zip(counts, counts[1:])] + [1]
    paths = [1]*(a+1)
    for _ in range(b):
        for i in range(1, a+1):
            paths[i] += paths[i-1]
    # Build a rectangle's side integrals directly by midpoint evaluation.
    sides = [(0, b/2, -b, 0), (a, b/2, b, 0), (a/2, 0, 0, -a), (a/2, b, 0, a)]
    # Apply the two-dimensional Jordan block to its second basis vector.
    x, y = 0, 1
    for _ in range(3):
        x, y = a*x+y, a*y
    samples = [2]*a
    signal = [v for pair in zip(samples, [b]+[0]*(a-1)) for v in pair]
    assert sum(signal) == 2*a+b and sum((-1)**j*v for j, v in enumerate(signal)) == 2*a-b

    def quotient(c):
        coeffs = [1, c, a, b]
        for i in range(3):
            coeffs[i+1] -= a*coeffs[i]
        return coeffs[:-1]

    def route_work(c):
        # Compare work on horizontal-first and vertical-first routes across the unit square.
        return c + b/2, b/2 + a/2

    checks = {
        "logic-tables": len(rows),
        "quantifiers": min(max(abs(c-x) for x in range(a, a+2*b+2))
                           for c in range(a, a+2*b+2)),
        "counterexamples": next(k for k in range(1, 100) if k*k > a*(k+1)),
        "functions-and-sets": sum(x%a in (0, 1) for x in range(1, a*b+1)),
        "infinite-lists": zigzag[a*b-1],
        "induction": sum(2*a*k for k in range(1, n+1))/(n*(n+1)),
        "recursive-trees": sum(2**i for i in range(a+1)),
        "relations": sum(y%a == 0 and a%y != 0 for y in range(1, a*b+1)),
        "pigeonhole": len(set(product(range(a), repeat=2)))+1,
        "counting-identities": sum(x*y for x, y in zip(counts, reversed(counts))),
        "overlap": next(k for k in range(n+1) if n-k + 2*b-k == n),
        "adjacency": sum(1 for _ in product(range(a), range(b))),  # complete bipartite graph
        "graph-walks": paths[-1],
        "euclid": next(y for y in range(1, 200) if gcd(y, a*b) == a and lcm(y, a*b) == a*b*(b+1)),
        "congruences": next(x for x in range(1, a*b) if a*x % (a*b-1) == 1),
        "polynomial-division": next(c for c in range(30) if quotient(c)[1] == b),
        "polynomial-gcd": next(c for c in range(-400, 1) if a*a+b*a+c == 0),
        "limits": (sqrt(a*a + 2*a*b*1e-7) - a)/1e-7,
        "level-sets": a+(a*sqrt(b))**2/a,  # slope perpendicular to radius
        "chain-rule": next(v for v in range(1, 16) if b*v == a*b+b),
        "taylor-error": a*1**2 - 2*a*0**2 + a*(-1)**2,  # quadratic central difference
        "curvature": max(c for c in range(200) if a*a*b*b-c*c >= 0),
        "flat-extrema": min(t*t-2*a*t for t in (0, a)),  # stationary y²
        "change-of-variables": sum((i+0.5)*b for i in range(2*a)),
        "fields": sum(x*nx+2*y*ny for x, y, nx, ny in sides),
        "potential-work": next(c/2 for c in range(20) if len(set(route_work(c/2))) == 1),
        "ode-modes": log(2**a)/log(2),
        "oscillators": next(k for k in range(1, 200) if isclose(2*pi/sqrt(k), 2*pi/a)),
        "jordan-chains": x,
        "complex-roots": ((a*a+b*b)/complex(a, b)).imag,
        "fourier-modes": sum(signal[1::2]),
    }
    assert set(checks) == set(foundation_notes.NOTES)
    for key, expected in checks.items():
        target = foundation_variants.build(key, 2, FixedPair(a, b))[1]
        assert target == pytest.approx(expected), (key, a, b)
