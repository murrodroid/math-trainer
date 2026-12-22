"""Enumerate action histories independently of the short counting arguments."""

from collections import Counter
from itertools import accumulate, product
from pathlib import Path

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank


@pytest.fixture(scope="module")
def bank():
    return load_bank(Path("content"))


def test_wall_return():
    walks = [tuple(accumulate(actions)) for actions in product((-1, 1), repeat=4)]
    assert len(walks) == 16
    assert {path[-1] for path in walks} == {-4, -2, 0, 2, 4}
    returns = [path for path in walks if path[-1] == 0]
    assert len(returns) == 6
    assert sum(min(path) >= 0 for path in returns) == 2  # Lesson choice C.


def test_counting_bridge(bank):
    item = bank["counting.bridge"]
    assert item.area == "machine-learning" and "discrete-maths" in item.skills
    walks = [tuple(accumulate(actions)) for actions in product((-1, 1), repeat=2)]
    states = {(path[-1], 1 in path) for path in walks}
    assert len({x for x, _ in states}) == 3
    assert {int(x + 1 == 1 and not seen) for x, seen in states if x == 0} == {0, 1}
    check = item.steps[0].numeric
    assert check.expected == len(states)
    assert check_number("3", check.expected, check.atol) == "wrong"


def test_counting_drill(bank):
    item = bank["counting.drill"]
    assert item.area == "machine-learning" and "discrete-maths" in item.skills
    waits = Counter(seq.count(0) for seq in product((-1, 0, 1), repeat=6) if sum(seq) == 1)
    check = item.steps[0].numeric
    assert check.expected == waits[1] == 60
    assert waits[2] == 0
    assert check_number("60", check.expected, check.atol) == "correct"
    assert check_number("10", check.expected, check.atol) == "wrong"
