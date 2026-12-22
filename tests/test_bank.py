from collections import Counter
from pathlib import Path
from typing import get_args

from math_trainer.items import Mode, Role, load_bank
from math_trainer.validate import AREAS, LABS, validate_bank


def test_release_coverage():
    bank = load_bank(Path("content"))
    assert not validate_bank(bank, release=True)
    scheduled = [item for item in bank.values() if item.family in AREAS]
    assert len(AREAS) == 6 and len(scheduled) == 30
    assert {item.id for item in scheduled} == {f"{f}.{r}" for f in AREAS for r in get_args(Role)}
    assert Counter(item.area for item in scheduled) == {
        "machine-learning": 10, "mlsp": 10, "dynamical-systems": 10,
    }
    assert {item.mode for item in scheduled} == set(get_args(Mode))
    assert {item.id: item.lab for item in scheduled if item.lab} == LABS
