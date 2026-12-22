"""Recompute the decision costs from small, equally likely sets of outcomes."""

from fractions import Fraction
from pathlib import Path
from statistics import mean

import pytest

from math_trainer.checks import check_number
from math_trainer.items import load_bank
from math_trainer.validate import validate_bank


@pytest.fixture(scope="module")
def family():
    return {item.role: item for item in load_bank(Path("content")).values()
            if item.family == "risk-decision"}


def check_target(item, value):
    target = next(step.numeric for step in item.steps if step.phase == "work")
    assert target.atol == 0
    assert check_number(str(value), target.expected, target.atol) == "correct"
    assert check_number(str(value + 0.001), target.expected, target.atol) == "wrong"


def test_decision_family(family):
    assert set(family) == {"case", "contrast", "transfer", "bridge", "drill"}
    assert all(item.area == "machine-learning" and "probability" in item.skills
               for item in family.values())
    assert not validate_bank({item.id: item for item in family.values()})


def test_scan_reversal_and_tie(family):
    # One page with text and three blanks. Only the time to recover text varies.
    case, contrast = family["case"], family["contrast"]
    assert case.scenario.replace("10 minutes", "4 minutes") == contrast.scenario
    pages = [True, False, False, False]
    keep = mean(0 if text else 2 for text in pages)
    for recovery, item in [(10, case), (6, None), (4, contrast)]:
        discard = mean(recovery if text else 0 for text in pages)
        cutoff = Fraction(2, 2 + recovery)
        chance = mean(pages)
        assert (keep < discard) == (chance > cutoff)
        if item is None:
            assert keep == discard and cutoff == chance
        else:
            assert (keep < discard) == (item is case)
            assert chance < 0.5
            check_target(item, min(keep, discard))


def test_queue_accuracy_and_time(family):
    # Ten messages with the stated mix. Routine wins on accuracy either way.
    urgent, routine = 3, 7
    express_time = routine * 3
    assert routine > urgent
    assert urgent * 9 > express_time > urgent * 3
    check_target(family["bridge"], (urgent * 9 - express_time) / (urgent + routine))


def test_merge_cutoff(family):
    # Enumerate batches of twenty pairs with every possible number of duplicates.
    gaps = [12 * (20 - n) - 4 * n for n in range(21)]
    tied, = [n for n, gap in enumerate(gaps) if gap == 0]
    assert gaps[14] > 0 and gaps[16] < 0
    check_target(family["drill"], tied / 20)


def test_room_booking(family):
    def surcharges(bookings):
        room = mean(4 if n > 40 else 0 for n in bookings)
        hall = mean(18 if n <= 40 else 0 for n in bookings)
        return room, hall

    bookings = [36, 40, 43, 45, 50, 51, 56, 57]
    room, hall = surcharges(bookings)
    assert room < hall
    check_target(family["transfer"], room)
    bookings[1] = 41
    assert surcharges(bookings) == (3.5, 2.25)
