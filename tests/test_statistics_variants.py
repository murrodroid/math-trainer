"""Fresh calculations, arguments and changed assumptions for each probability and ML skill."""

from itertools import product
from math import isfinite
from random import Random

import pytest

from math_trainer.checks import check_number
from math_trainer.maths import render_math
from math_trainer.statistics_notes import NOTES
from math_trainer.statistics_variants import build


class Parameters:
    """Supply one admissible pair in the generator's draw order."""

    def __init__(self, a, b):
        self.values = iter((a, b))

    def randint(self, lower, upper):
        assert (lower, upper) == (2, 16)
        return next(self.values)


@pytest.mark.parametrize("key", sorted(NOTES))
def test_three_distinct_forms(key):
    for form in (1, 2, 3):
        prompts = set()
        for seed in range(90):
            case = build(key, form, Random(seed))
            assert case == build(key, form, Random(seed))
            ask, target, hint, why = case
            assert ask not in NOTES[key] and ask and hint and why
            prompts.add(ask)
            if seed < 4:
                for text in (ask, hint, why):
                    assert render_math(text)
            if form == 2:
                assert isfinite(target)
                exact = round(target, 3) == target
                shown = str(target) if exact else f"{target:.3f}"
                assert check_number(shown, target, 0 if exact else .0005) == "correct"
            else:
                assert target is None
        assert len(prompts) >= 8


def test_numeric_constraints():
    # Exhaust the shared parameter domain. Check answers against the question's
    # constraints or an alternative computation, independently of its explanation.
    for a, b in product(range(2, 17), repeat=2):
        c = a + b
        answers = {key: build(key, 2, Parameters(a, b))[1] for key in NOTES}

        def answer(key):
            return answers.pop(key)

        assert 20*a - 2*a*answer("penalty-step") == a*(20-b)
        assert (1+a+b)/answer("outcome-mass") == 1
        assert c+a + c+b - answer("event-dependence") == 2*c
        assert answer("finite-sampling") * (5*c) == pytest.approx(c*a)
        assert 20*b * (1-answer("count-models")) == pytest.approx(b*(20-b))
        p = 1/a
        assert answer("success-counts") == pytest.approx((1-p)/p**2)
        assert a*.99 + answer("rare-counts") == pytest.approx(a)
        assert a/(a+answer("waiting-times")) == pytest.approx(a/c)
        assert answer("hazard") == sum([a]*2 + [b]*3)
        assert answer("order-statistics") * (a+1) == b*(a+1)
        assert (a+2*b-a)/answer("normal-scores")**.5 == 2
        assert (answer("transformed-variables")-b)**(1/3) == pytest.approx(a)
        faces = range(1, c+1)
        assert answer("sums-of-variables") == sum(x+y == a+1 for x in faces for y in faces)
        assert answer("ratios") == sum(2*a*b/y for y in (1, a))/2
        assert answer("gaussian-radius") - a*a - b*b == 2
        assert (a+2*answer("conditional-means"))/3 == a+2*b
        assert 2*(c+answer("sums-and-variation")) == 2*c+2*a
        assert answer("averages-and-approximation") == sum([b]*a + [b+3*a]*(2*a))/(3*a)
        assert a*answer("shared-noise") == a*b
        p = answer("tail-bounds")
        assert p*2*c + (1-p)*b == pytest.approx(2*a+b)
        assert a*b + answer("covariance-and-prediction") == a*b+c
        assert 20*(1-answer("gaussian-conditioning")) == pytest.approx(20-a)
        assert answer("prediction-time") + a + b == 100
        assert answer("data-audit") == (a*b-c)/(a-1)
        assert answer("array-axes") == sum(1 for _ in faces for _ in faces)
        w = answer("line-fit")
        assert (a-w) + 2*(2*b-2*w) == pytest.approx(0)
        p = answer("likelihood-and-loss")
        assert a/p == pytest.approx(b/(1-p))
        assert (c+2)*answer("naive-bayes") == pytest.approx(a+1)
        assert a/(answer("softmax")+a) == pytest.approx(a/c)
        assert answer("network-output") == a*b + b + 3*b + 3
        assert answer("validation-design") + 4*b + a*b == 5*a*b
        assert answer("paired-errors") == pytest.approx((c+a)/100-(b+a)/100)
        assert (a/c)*answer("decision-costs") == pytest.approx((1-a/c)*a)
        labels = [1]*b + [0]*(20-b)
        assert answer("ranking-and-calibration") == pytest.approx(sum((y-a/20)**2 for y in labels)/20)
        assert answer("distance-and-features") == sum(v*v for v in (a, b, a))
        assert answer("tree-splits") == len(range(b, a*b, b))
        t = answer("regularisation")
        assert a*a*(1-t) == pytest.approx(t*a*b)
        p = a/20
        assert answer("ensembles-and-variance") == pytest.approx(1-(1-p)**3-3*p*(1-p)**2)
        points = [0, a, c]
        assert answer("cluster-starts") == min(points, key=lambda x: sum(abs(x-y) for y in points))
        assert answer("clusters-and-mixtures") == sum([a]+[a+4*b]*3)/4
        assert answer("mixture-update") == sum([.75]*a+[.25]*b)/c
        assert 2*a*answer("density-and-alerts")/2 == pytest.approx(1)
        assert not answers


def test_changed_assumptions():
    for a, b in product(range(2, 17), repeat=2):
        _, _, _, why = build("paired-errors", 3, Parameters(a, b))
        covariance = b - a
        comparison = "overestimate" if covariance > 0 else "underestimate" if covariance < 0 else "agree"
        assert comparison in why
        _, _, _, why = build("prediction-time", 3, Parameters(a, b))
        assert f"{min(a, b)}/{a+b}" in why
