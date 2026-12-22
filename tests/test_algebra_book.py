"""Check the reference as the reader consumes it, including inline equations."""

from xml.etree import ElementTree

import pytest

from math_trainer.algebra_book import BOOK
from math_trainer.maths import render_math
from math_trainer.study import ROUTES


def test_algebra_coverage():
    quizzes = set(ROUTES["Linear algebra and fitting"]) | set(ROUTES["Linear algebra and matrix structure"])
    core = {"vectors", "span", "linear-maps", "orthogonality", "qr", "eigenvectors",
            "diagonalisation", "positive-definite", "matrix-calculus"}
    assert BOOK.keys() == quizzes | core
    assert len({entry[0] for entry in BOOK.values()}) == len(BOOK)


@pytest.mark.parametrize("key", BOOK)
def test_readable_entry(key):
    entry = BOOK[key]
    assert isinstance(entry, tuple) and len(entry) == 7
    assert all(isinstance(part, str) and part.strip() for part in entry)
    title, picture, rule, derivation, example, boundary, source = entry
    assert "$" not in title + source
    for part in (picture, rule, derivation, example, boundary):
        xml = ElementTree.fromstring(f"<p>{render_math(part)}</p>")
        assert all(node.tag == "{http://www.w3.org/1998/Math/MathML}math" for node in xml)
        if part in (rule, derivation, example):
            assert len(xml) > 0
