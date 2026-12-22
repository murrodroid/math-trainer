"""Small analytic models for the three prediction checks."""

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
