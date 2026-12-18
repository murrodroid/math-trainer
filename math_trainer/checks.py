import math
import re
from decimal import Decimal
from fractions import Fraction
from typing import Literal

Check = Literal["blank", "invalid", "wrong", "correct"]


def check_number(raw: str, expected: float, atol: float) -> Check:
    text = raw.strip().replace(",", ".")
    if not text:
        return "blank"
    if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", text):
        return "invalid"
    if not math.isfinite(float(text)):
        return "invalid"
    # Preserve the inclusive decimal boundary, e.g. 1.1 - 1 = 0.1.
    error = abs(Fraction(Decimal(text)) - Fraction(str(expected)))
    return "correct" if error <= Fraction(str(atol)) else "wrong"
