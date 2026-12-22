"""Independent counts and algebra checks for the foundations companion."""

from collections import Counter
from itertools import product
from math import prod, sin
from pathlib import Path
from random import Random

import pytest

from math_trainer.catalogue import ALGEBRA
from math_trainer.foundation_notes import NOTES, build
from math_trainer.maths import render_math
from math_trainer.study import load_units

UNITS = {u.id: u for u in load_units(Path("study"))["foundations"] if u.id not in ALGEBRA}


def test_complete_foundations():
    assert set(NOTES) == set(UNITS)
    assert len(NOTES) == len({row[4] for row in NOTES.values()}) == 31
    for key, entry in NOTES.items():
        assert len(entry) == 6 and all(s.strip() and render_math(s) for s in entry)
        assert entry[4] not in {q.ask for q in UNITS[key].questions}
    with pytest.raises(KeyError):
        build("unknown", Random(10))


@pytest.mark.parametrize("key", sorted(UNITS))
def test_seeded_foundations(key):
    tasks = set()
    answers = set()
    for seed in range(60):
        task = build(key, Random(seed))
        assert task == build(key, Random(seed))
        ask, value, hint, why = task
        assert ask and hint and why
        assert ask != NOTES[key][4]
        assert ask not in {q.ask for q in UNITS[key].questions}
        if seed < 4:
            for text in (ask, hint, why):
                assert render_math(text)
        tasks.add(ask)
        answers.add(value)
    assert len(tasks) >= 8 and len(answers) >= 6


@pytest.mark.parametrize("seed", [0, 1, 7, 8, 10, 12, 14, 24])
def test_independent_calculations(seed):
    rng = Random(seed)
    a, b, c = rng.randint(2, 11), rng.randint(2, 9), rng.randint(1, 5)
    n = a + b
    # Count concrete records, including rows and set pairs, independently of the formulas.
    bitstrings = list(product((0, 1), repeat=a))
    truth = sum(report or not any(bits) for bits in bitstrings for report in range(2))
    changes = [b]
    for k in range(a):
        changes.append(changes[-1] + c*(2*k+1))
    frontier = [1] + [0]*n
    for i in range(n):
        for j in (i+1, i+2):
            if j <= n:
                frontier[j] += frontier[i]
    terms = [1]
    for _ in range(n):
        terms = [1] + [x+y for x, y in zip(terms, terms[1:])] + [1]
    end = 10*a+b*c
    samples = [a] + [0]*(n-1)
    kernel = [0, 1, -b-1] + [0]*(n-3)
    shifted = sum(samples[j] * kernel[(i-j) % n] for i in range(n) for j in range(n))
    roots = Counter([a]*b+[-1]) & Counter([a]*c+[-1]*a)
    initial = b+c
    for _ in range(a):  # back up by one half-life
        initial = 2*initial-c

    def quadratic(t):
        return a*t*t/2 + b*t*(c*t) + (c*t)**2

    checks = {
        "logic-tables": truth * 2**b,
        "quantifiers": max(x*x+b for x in range(-a, a+1)),
        "counterexamples": sum(x != 0 and (x+y) % n == 0 for x, y in product(range(n), repeat=2)),
        "functions-and-sets": sum(len(set(xs)) == 2 for xs in bitstrings) * sum(
            i < j for i, j in product(range(b), repeat=2)),
        "infinite-lists": 1 + sum(2**j for j in range(a+2)) + b,
        "induction": changes[-1],
        "recursive-trees": (c+1)*n+1-n,  # edges + 1 gives all vertices
        "relations": sum(2**sum(bits)-1 for bits in bitstrings),
        "pigeonhole": max(sum(i % n == s for i in range(2*a*b+c)) for s in range(n)),
        "counting-identities": sum(k*count for k, count in enumerate(terms)),
        "overlap": sum(i % a == 0 or i % b == 0 for i in range(1, end+1)),
        "adjacency": sum(0 != i != j != 0 for i, j in product(range(n), repeat=2)),
        "graph-walks": frontier[n],
        "euclid": next(t for t in range(1, a*b*c+1) if t % (a*c) == 0 and t % (b*c) == 0),
        "congruences": sum((x-b)*b*c % (n*c) == 0 for x in range(n*c)),
        "polynomial-division": ((a*a-b)*a)+c,
        "polynomial-gcd": prod((a+2)-root for root in roots.elements()),
        "limits": sin(a*b*1e-8)/1e-8 + c*1e-8,
        "level-sets": next(y for y in range(1, 10) if a*a+c*y*y == a*a+c*b*b),
        "chain-rule": (a*(1+c) + b*0) - (a+b),  # linear test function
        "taylor-error": b+c*(-a)**3,  # sharp lower bound attained by a cubic
        "curvature": quadratic(1) - 2*quadratic(0) + quadratic(-1),
        "flat-extrema": min((x-a*y*y)**2 + b*y**4 for y in (c,c+1)
                            for x in range(a*(c+1)**2+1)),
        "change-of-variables": c*((a*a+1)*(1+b*b)-(a-b)**2)**0.5,
        "fields": -a*b/2,  # signed triangle area
        "potential-work": b*(a*a+c),  # horizontal first, then vertical
        "ode-modes": initial,
        "oscillators": next(d for d in range(1, 200) if d*d == 4*a*(a*b*b)),
        "jordan-chains": 1 + sum(a*b for _ in range(n)),
        "complex-roots": abs(complex(a, b))**2,
        "fourier-modes": shifted,
    }
    assert set(checks) == set(UNITS)
    for key, expected in checks.items():
        assert build(key, Random(seed))[1] == pytest.approx(expected), key
