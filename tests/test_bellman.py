"""Check the Bellman targets by enumerating complete policies."""

from itertools import product
from pathlib import Path
from statistics import mean

from math_trainer.checks import check_number
from math_trainer.items import load_bank


def test_value_of_observing_first():
    bridge = load_bank(Path("content"))["bellman.bridge"]
    # A policy specifies an exposure in each light condition. Without a
    # timely reading, only constant policies are feasible.
    costs = {(bright, dim): mean([bright, dim])
             for bright, dim in product((1, 5), (9, 3))}
    without = min(costs[1, 9], costs[5, 3])
    with_reading = 1 + min(costs.values())
    assert without == 4 and with_reading == 3
    assert bridge.steps[0].numeric.expected == min(without, with_reading)


def test_two_cycle_control():
    drill = load_bank(Path("content"))["bellman.drill"]

    def best_plan(penalty):
        # Four equally likely outcomes for each first action.
        plans = {}
        for price, backlog in [(1, (1, 1, 1, 0)), (3, (1, 0, 0, 0))]:
            for charge in (6, penalty):
                plans[price, charge] = mean(price + b * charge for b in backlog)
        return min(plans.items(), key=lambda plan: plan[1])

    assert best_plan(9) == ((3, 6), 4.5)
    assert best_plan(3) == ((1, 3), 3.25)
    target = drill.steps[0].numeric
    assert target.expected == best_plan(9)[1]
    assert check_number("4,50", target.expected, target.atol) == "correct"
    assert check_number("5.50", target.expected, target.atol) == "wrong"
