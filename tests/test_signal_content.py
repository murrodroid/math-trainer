"""Reproduce the MLSP targets from the givens, independently of the worked steps."""

from itertools import product
from pathlib import Path
from statistics import mean

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank


@pytest.fixture(scope="module")
def signals():
    return {key: item for key, item in load_bank(Path("content")).items()
            if item.family in ("filter-fit", "online-update")}


def test_signal_slots(signals):
    assert all(item.area == "mlsp" for item in signals.values())
    assert set(signals) == {
        f"{family}.{role}" for family in ("filter-fit", "online-update")
        for role in ("case", "drill", "bridge", "contrast", "transfer")
    }


def check_target(item, value):
    target = next(step.numeric for step in item.steps if step.phase == "work")
    assert target.expected == pytest.approx(value)
    assert check_number(f"{value:.3f}", target.expected, target.atol) == "correct"
    assert check_number(f"{value + .001:.3f}", target.expected, target.atol) == "wrong"


def test_filter_fit_moments(signals):
    samples = [(a + b, b + c, a) for a, b, c in product((-1, 1), repeat=3)]
    x, y, d = zip(*samples)
    assert [mean(t * t for t in col) for col in (x, y, d)] == [2, 2, 1]
    assert [mean(a * b for a, b in zip(u, v)) for u, v in ((x, y), (x, d), (y, d))] == [1, 1, 0]
    assert_fit(signals["filter-fit.case"], samples, 2 / 3, -1 / 3)


def assert_fit(item, samples, first, second):
    residuals = [d - first * x - second * y for x, y, d in samples]
    x, y, _ = zip(*samples)
    for column in (x, y):
        assert sum(t * e for t, e in zip(column, residuals)) == pytest.approx(0)
    check_target(item, mean(e * e for e in residuals))


def test_two_tap_power(signals):
    samples = [(2 * a - b, 2 * b - c, 2 * c - d) for a, b, c, d in product((-1, 1), repeat=4)]
    assert [mean(row[0] * row[i] for row in samples) for i in range(3)] == [5, -2, 0]
    check_target(signals["filter-fit.drill"], mean((x + 2 * y)**2 for x, y, z in samples))
    assert mean((x + 2 * z)**2 for x, y, z in samples) == 25


def test_motor_cancellation(signals):
    item = signals["filter-fit.bridge"]
    samples = [(s + 3 * m, 2 * m, s) for s, m in product((-1, 1), repeat=2)]
    assert all(x - 1.5 * y == d for x, y, d in samples)
    check_target(item, mean((d - x) / y for x, y, d in samples))
    assert mean((d - x - 1.5 * y)**2 for x, y, d in samples) == 36


def test_finite_recording(signals):
    recording = [(1, 0, 1), (0, 1, 3), (1, 1, 7)]
    assert_fit(signals["filter-fit.contrast"], recording, 2, 4)
    assert_fit(signals["filter-fit.contrast"], [(1, 0, 3), (0, 1, 1), (1, 1, 7)], 4, 2)


def test_equaliser(signals):
    channel = [(2 * b + a, 2 * c + b, b) for a, b, c in product((-1, 1), repeat=3)]
    assert mean(x * y for x, y, d in channel) == 2
    assert mean(x * d for x, y, d in channel) == 2
    assert mean(y * d for x, y, d in channel) == 1
    assert_fit(signals["filter-fit.transfer"], channel, 8 / 21, 1 / 21)
    assert 4 / 21 < .195 < mean((d - .4 * x)**2 for x, y, d in channel)


@pytest.mark.parametrize("role, weights, x, d, gain, expected, index", [
    ("case", (1, -.5), (2, 1), .5, .1, (.8, -.6), 0),
    ("drill", (.5, -.25), (3, -1), .25, .05, (.275, -.175), 1),
    ("transfer", (.6, .2, .3), (2, 0, 1), 1, .1, (.5, .2, .25), 2),
])
def test_weight_update(signals, role, weights, x, d, gain, expected, index):
    # A centred difference is exact on this quadratic even for a unit step.
    def loss(w):
        return (sum(a * b for a, b in zip(w, x)) - d)**2 / 2

    updated = []
    for i, wi in enumerate(weights):
        plus, minus = list(weights), list(weights)
        plus[i] += 1
        minus[i] -= 1
        updated.append(wi - gain * (loss(plus) - loss(minus)) / 2)
    assert updated == pytest.approx(expected)
    assert loss(updated) < loss(weights)
    check_target(signals[f"online-update.{role}"], updated[index])


def test_scaling(signals):
    def output(scale):
        return sum(.1 * t * t for t in (scale, scale))

    check_target(signals["online-update.bridge"], output(3))
    assert abs(1 - output(3)) == pytest.approx(abs(1 - output(1)))
    assert abs(1 - output(4)) > 1


def test_shortest_correction(signals):
    # The shortest displacement satisfies both the output target and orthogonality
    # to the level line, whose direction is (4, -3).
    first, second = 1.24, -.18
    original_error = 6 - (3 * 1 - 4 * .5)
    assert 6 - (3 * first + 4 * second) == pytest.approx(.6 * original_error)
    assert 4 * (first - 1) - 3 * (second + .5) == pytest.approx(0)
    check_target(signals["online-update.contrast"], second)
