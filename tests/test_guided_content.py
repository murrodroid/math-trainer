"""Checks for the supplemental paper drills and concept questions."""

from math import exp, log
from pathlib import Path

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank


@pytest.fixture(scope="module")
def bank():
    return load_bank(Path("content"))


def derivative(loss, x):
    h = 1e-5
    return (loss(x + h) - loss(x - h)) / (2 * h)


def weight_loss(w):
    return ((2 * w - 3)**2 + w**2) / 2


def hidden_loss(w):
    h = 2 * w - 1
    return (h**2 + h - 4)**2 / 2


def positive_log_loss(z):
    return -log(1 / (1 + exp(-z)))


@pytest.mark.parametrize(("family", "answer"), [
    ("backpropagation", derivative(hidden_loss, 1.5)),
    # Increasing x2 by one adds the second column of A to the outputs.
    ("linear-maps", 2 * (-1) - 3 * 2),
    ("gradient-descent", weight_loss(1 - .1 * derivative(weight_loss, 1))),
    ("logistic-regression", derivative(positive_log_loss, log(2) - log(6))),
])
def test_guided_pair(bank, family, answer):
    pair = [item for item in bank.values() if item.family == family]
    assert {item.role for item in pair} == {"bridge", "drill"}
    assert all(item.area == "machine-learning" and item.lab is None for item in pair)
    work = bank[f"{family}.drill"].steps[0]
    assert work.numeric.expected == pytest.approx(answer)
    assert check_number(f"{answer:.3f}", work.numeric.expected, work.numeric.atol) == "correct"
    assert check_number(f"{-answer:.3f}", work.numeric.expected, work.numeric.atol) == "wrong"
