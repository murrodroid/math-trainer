from random import Random

import pytest

from math_trainer.core_skills import CORE, build
from math_trainer.maths import render_math


@pytest.mark.parametrize("key", CORE)
def test_core_skills(key):
    for text in CORE[key]:
        render_math(text)
    for form in range(5):
        cases = [build(key, form, Random(k)) for k in range(50)]
        assert len({c[0] for c in cases}) >= 8
        for ask, number, hint, solution in cases[:3]:
            for text in (ask, hint, solution):
                assert render_math(text)
            assert (number is None) == (form in (1, 3))
