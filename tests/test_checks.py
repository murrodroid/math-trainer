import pytest

from math_trainer.checks import check_number


def test_rounded_minimum():
    assert check_number("0.333", 1 / 3, 0.0005) == "correct"
    assert check_number("0,333", 1 / 3, 0.0005) == "correct"
    assert check_number("0.334", 1 / 3, 0.0005) == "wrong"


@pytest.mark.parametrize("raw", ["1,2.3", "1.2.3", "--1", "nan", "-inf", "∞", "2/6", "1_0",
                                 "1e2", "0 1", ".", ",", "9" * 400])
def test_invalid(raw):
    assert check_number(raw, 0, 0.1) == "invalid"


def test_blank_and_boundary():
    assert check_number("  ", 0, 1) == "blank"
    assert check_number(" -1,1 ", -1, 0.1) == "correct"
    assert check_number("+.9", 1, 0.1) == "correct"
    assert check_number("-1.10001", -1, 0.1) == "wrong"


def test_just_beyond_tolerance():
    assert check_number("1.10000000000000000000000000000001", 1, 0.1) == "wrong"


def test_exact_counts():
    from pathlib import Path
    from math_trainer.items import load_bank

    bank = load_bank(Path("content"))
    for role, value in (("drill", 60), ("bridge", 4)):
        number = bank[f"counting.{role}"].steps[0].numeric
        assert check_number(str(value) + ",0", number.expected, number.atol) == "correct"
        assert check_number(str(value - .0001), number.expected, number.atol) == "wrong"
