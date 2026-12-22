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


def test_lesson_interactions():
    from math_trainer.labs import alarm, backups, gradient, returns, sampled
    assert gradient(1, 5) == pytest.approx((2, -4, -2))
    assert gradient(-1, 5) == (0, 0, 0)
    assert gradient(0, 5) is None
    assert gradient(1, 3) == pytest.approx((2, 4, 6))
    assert returns(4) == (6, 2)
    assert returns(8) == (70, 14)
    assert returns(1) == (0, 0)
    assert alarm(20) == pytest.approx((120, 80, .6))
    assert alarm(50)[2] == pytest.approx(6/7)
    assert backups(2) == (2, 4, 2)
    assert backups(4) == (4, 4, 4)
    assert backups(7) == (7, 4, 4)
    assert sampled(60) == (18, 18)
    assert sampled(90) == (18, 42)


def test_alarm_illustration():
    from math_trainer.diagrams import diagram, GOLD
    from xml.etree import ElementTree

    drawing = ElementTree.fromstring(diagram("conditioning"))
    outline = [tuple(map(float, s.split(","))) for s in drawing[-1].get("points").split()]
    flagged = []
    for dot in drawing[:-1]:
        x, y = float(dot.get("cx")), float(dot.get("cy"))
        # Count crossings of the ray pointing right.
        if sum((a[1] > y) != (b[1] > y) and a[0] > x for a, b in zip(outline, outline[1:])) % 2:
            flagged.append(dot.get("fill"))
    assert (len(flagged), flagged.count(GOLD)) == (10, 6)
