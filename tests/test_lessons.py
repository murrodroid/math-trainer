"""Verify the learner-facing answer keys independently of the explanations."""

import cmath
from fractions import Fraction
from itertools import product
from math import log

import pytest

from math_trainer.lessons import LESSONS
from math_trainer.maths import render_math
from math_trainer.topics import TOPICS


def two_head_loss(w):
    h = max(0, 2 * w)
    return ((h - 1)**2 + (2 * h - 5)**2) / 2


def gap_after_step(t):
    # Displace (-2, 0) along the modified field (1, -2).
    return (-2 + t)**2 + (-2 * t)**2 - 4


def output_change(x, y):
    # Dot the output displacement with (2, -1) after shearing and stretching.
    return 2 * (x + 2 * y) - 3 * y


def derivative(f, x):
    h = 1e-5
    return (f(x + h) - f(x - h)) / (2 * h)


def answers():
    x, y = output_change(1, 0), output_change(0, 1)
    # At equal loss, start and end are reflections about the minimiser.
    reflected = 2 * (-1) - 2
    step = (2 - reflected) / 12
    odds = Fraction(1, 4) * 3 * 2
    # The second instrument's sample mean must have variance one.
    count, = [n for n in range(1, 30) if 3**2 / n == 1]
    signs = list(product((-1, 1), repeat=2))
    variance = sum((s + (s + 2 * t))**2 / 2 for s, t in signs) / len(signs)
    # Rescale both signal and noise by 1/sqrt(3) and exhaust the four outcomes.
    samples = [(s, 2 * s + 2 * t) for s, t in signs]
    gain = Fraction(sum(s * r for s, r in samples), sum(r**2 for _, r in samples))
    w = 0.5
    for feature, target in [(-2, 1), (3, -0.7)]:
        w -= 0.1 * derivative(lambda v: (feature * v - target)**2 / 2, w)
    position = (3 + 4j) * cmath.exp((-1 + 4j) * log(5))
    walks = [w for w in product((-1, 1), repeat=4)
             if sum(w) == 0 and min(sum(w[:i]) for i in range(1, 5)) >= 0]
    # Subtract row three (1,0,0) from the first two to obtain a permuted identity.
    basis = {(1, a, b) for a, b in ((1, 0), (0, 1), (0, 0))}
    assert {(x-int(bool(y or z)), y, z) for x, y, z in basis} == {(1,0,0), (0,1,0), (0,0,1)}
    return {
        "counting": str(len(walks)),
        "rank": str(len(basis)),
        "bellman": str(min(2, 4, 4 + 2)),
        "conditioning": str(Fraction(6, 6 + 1)),
        "sampling": str(min(rate for rate in (80, 84, 96) if rate > 2 * 42)),
        "backpropagation": f"{derivative(two_head_loss, 1):.0f}",
        "linear-maps": f"({x},{y})^T",
        "gradient-descent": str(step),
        "logistic-regression": str(odds / (1 + odds)),
        "risk-decision": str(Fraction(6 * 2, 4)),
        "regression": str(count),
        "projection": f"{variance:g}",
        "filter-fit": str(gain),
        "online-update": f"{w:.1f}",
        "linear-flow": f"{abs(position):.0f}",
        "invariance": f"{derivative(gap_after_step, 0):.0f}",
    }


def test_lesson_coverage():
    assert set(LESSONS) == set(answers()) == set(TOPICS)


@pytest.mark.parametrize(("topic", "answer"), answers().items())
def test_worked_lesson(topic, answer):
    lesson = LESSONS[topic]
    assert 2 <= len(lesson.example) <= 4
    assert len(lesson.choices) == 3
    assert 0 <= lesson.correct < 3
    labels, feedback = zip(*lesson.choices)
    assert len(set(labels)) == len(set(feedback)) == 3
    assert labels[lesson.correct] == f"${answer}$"
    for text in (lesson.principle, *lesson.example, lesson.question, *labels, *feedback):
        assert text.strip()
        assert render_math(text)
