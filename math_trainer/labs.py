"""Analytic models for the predictions and lesson demonstrations."""

from math import exp, sin


def variance(c: float, angle: float) -> float:
    return 2 + c * sin(2 * angle)


def flow(b: float, initial: tuple[float, float], t: float) -> tuple[float, float]:
    return initial[0] * exp(-t), initial[1] * exp(b * t)


def descent(eta: float, initial: tuple[float, float], steps: int) -> list[tuple[float, float]]:
    points = [initial]
    for _ in range(steps):
        x, y = points[-1]
        points.append((x - eta * x, y - eta * 4 * y))
    return points


def gradient(weight, target):
    """Separate the two derivative paths in the ReLU lesson."""
    if weight == 0:
        return None
    h = max(0, 2 * weight)
    local = 2 if weight > 0 else 0
    first = (h - 1) * local
    second = (2 * h - target) * 2 * local
    return first, second, first + second


def alarm(percent):
    true = 8 * percent * .75
    false = 8 * (100 - percent) * .125
    return true, false, true / (true + false)


def returns(steps):
    from math import comb
    if steps % 2:
        return 0, 0
    free = comb(steps, steps // 2)
    return free, free // (steps // 2 + 1)


def sampled(rate):
    return tuple(abs((f + rate/2) % rate - rate/2) for f in (18, 42))


def backups(fee):
    return fee, 4, min(fee, 4)
