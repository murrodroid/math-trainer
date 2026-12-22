from math import exp, pi

import pytest

from math_trainer.labs import descent, flow, variance


@pytest.mark.parametrize("c", [-1.5, -1, 0, 1, 1.5])
def test_variance(c):
    assert variance(c, pi / 4) == pytest.approx(2 + c)
    assert variance(c, -pi / 4) == pytest.approx(2 - c)
    assert variance(c, pi / 2) == pytest.approx(2)


@pytest.mark.parametrize("b", [-1, 0, 1])
def test_flow(b):
    assert flow(b, (1, .5), 2) == pytest.approx((exp(-2), .5 * exp(2*b)))
    assert flow(b, (1, 0), 2)[1] == 0


@pytest.mark.parametrize("eta", [0, .25, .5, .55])
def test_descent(eta):
    points = descent(eta, (1, 1), 6)
    assert len(points) == 7
    for i, point in enumerate(points):
        assert point == pytest.approx(((1-eta)**i, (1-4*eta)**i))
