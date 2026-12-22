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


def test_guided_topics():
    from math_trainer.topics import TOPICS
    from math_trainer.validate import SUPPLEMENTAL

    bank = load_bank(Path("content"))
    assert set(TOPICS) == AREAS.keys() | SUPPLEMENTAL.keys()
    assert len(bank) == 48
    for key in TOPICS:
        assert bank[f"{key}.bridge"].role == "bridge"
        assert bank[f"{key}.drill"].role == "drill"


def test_probability_and_sampling():
    from math import cos, tau, isclose

    bank = load_bank(Path("content"))
    # A fixture of 100 jobs. Twenty long and ten short jobs are marked.
    assert bank["conditioning.drill"].steps[0].numeric.expected == (20*9 + 10*3)/30
    for key, f, rate in [("sampling.drill", 73, 100), ("sampling.bridge", .4, .5)]:
        alias = bank[key].steps[0].numeric.expected
        assert 0 < alias < rate/2
        for n in range(50):
            assert isclose(cos(tau*f*n/rate), cos(tau*alias*n/rate), abs_tol=1e-12)


def test_topic_diagrams():
    from xml.etree import ElementTree
    from math_trainer.diagrams import diagram

    drawings = [diagram(key) for key in ("sampling", "rank", "counting", "bellman",
                                         "conditioning", "invariance", "projection", "regression")]
    for drawing in drawings:
        ElementTree.fromstring(drawing)
    assert len(set(drawings)) == len(drawings)
