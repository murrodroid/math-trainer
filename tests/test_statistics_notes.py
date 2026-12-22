"""Cross-check generated problems independently of their calculation text."""

import json
from itertools import combinations, product
from math import exp, isfinite, sqrt
from pathlib import Path
from random import Random
from statistics import linear_regression, mean, median, pstdev, pvariance, stdev

import pytest

from math_trainer.maths import render_math
from math_trainer.statistics_notes import NOTES, build


def expected(a, b):
    bag = [1] * a + [0] * b
    outcomes = product([True, False], repeat=a)
    g = lambda p: 1 - p**2 - (1-p)**2
    inputs = [a, a + 2*b]
    return {
        "penalty-step": 8 - .1*(a+a+a-b),
        "outcome-mass": mean([1]*a + [0]*(5+b)),
        "event-dependence": mean([0]*(20-a) + [1]*(20-b)),
        "finite-sampling": mean(x == y for x, y in combinations(bag, 2)),
        "count-models": sum((b/10)**2*(1-b/10)**(a-2) for run in outcomes if sum(run) == 2),
        "success-counts": sum(1/(b/10) for _ in range(a)),
        "rare-counts": a * b / 10 * ((1000-b)/1000)**(100*a-1),
        "waiting-times": exp(-(a+5)*b/60) / exp(-5*b/60),
        "hazard": 1 - exp(-a/100)**b,
        "order-statistics": sum(b/10 * (1-b/10)**i for i in range(a)),
        "normal-scores": 100 + b * a/2,
        "transformed-variables": mean(abs(x+.5)>2 for x in range(-a, b)),
        "sums-of-variables": sum(2-(i+.5)/100 for i in range(200)) / (100*a*b),
        "ratios": mean((a-1+(i+.5)/100)*b/100 for i in range(100)),
        "gaussian-radius": exp(-a*a/200)-exp(-b*b/8),
        "conditional-means": mean([0,b]),
        "sums-and-variation": pvariance([a*x-b*(x+sqrt(3)*y)/2 for x,y in product([-1,1],repeat=2)]),
        "averages-and-approximation": sqrt(a*a*b*b) / (a*a),
        "shared-noise": 2*a*(.5**2) + 4*b*(.25**2),
        "tail-bounds": 1-a/(a+b),
        "covariance-and-prediction": linear_regression(
            [x*sqrt(a)+y*sqrt(b) for x,y in product([-1,1],repeat=2)],
            [x*sqrt(a) for x,y in product([-1,1],repeat=2)]).slope,
        "gaussian-conditioning": 10 + a*(-.5*2*b)/4,
        "prediction-time": mean(abs(median([0,a,a+b])-t) for t in (a+b,b)),
        "data-audit": mean([a,b/100]),
        "array-axes": (12-mean(inputs))/pstdev(inputs),
        "line-fit": linear_regression([-1,0,1],[a,3,b]).intercept,
        "likelihood-and-loss": (a-b)*(a+b)/8,
        "naive-bayes": 1/(1+(2*b*.25)/(a*.5)),
        "softmax": 1/(1+1/b+a/b),
        "network-output": (max(0,b+.6-a)-max(0,b+.4-a))*5*(a+b)+b,
        "validation-design": mean([a/10,b/20]),
        "paired-errors": stdev([a,-b,0])/sqrt(3),
        "decision-costs": 1/(1+b/a),
        "ranking-and-calibration": b/20-a/10,
        "distance-and-features": (5/a+12/b)/(1/a+1/b),
        "tree-splits": g((a+b)/20) - mean([g(a/10),g(b/10)]),
        "regularisation": (a+b)/a-1,
        "ensembles-and-variance": pvariance([(x*sqrt(a)+y*sqrt(b))/2 for x,y in product([-1,1],repeat=2)]),
        "cluster-starts": max(abs(x-y) for x in [0,a] for y in [a+b,a+b+2]),
        "clusters-and-mixtures": b/a,
        "mixture-update": pvariance([0]*a+[10]*b),
        "density-and-alerts": mean([1/(2*a)]*b+[0]*(12-b)),
    }


def test_full_statistics_reference():
    rows = json.loads(Path("study/statistics.json").read_text())
    assert {row["id"] for row in rows} == NOTES.keys() == expected(3, 5).keys()
    assert len({note[4] for note in NOTES.values()}) == len(rows)
    for note in NOTES.values():
        assert len(note) == 6
        for line in note:
            assert render_math(line.strip())


def test_calculation_variety_and_keys():
    seen = {key: set() for key in NOTES}
    for seed in range(128):
        r = Random(seed)
        for key, answer in expected(r.randint(2, 9), r.randint(2, 9)).items():
            ask, target, hint, solution = build(key, Random(seed))
            assert isfinite(target) and target == pytest.approx(answer, abs=1e-10), (seed, key)
            if ask not in seen[key]:
                for line in (ask, hint, solution):
                    assert render_math(line.strip())
                seen[key].add(ask)
    for key, prompts in seen.items():
        assert len(prompts) >= 30, key
