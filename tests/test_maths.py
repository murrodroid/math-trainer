from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

from math_trainer.items import load_bank
from math_trainer.maths import render_math


def test_signed_mixed_term():
    reference = load_bank(Path("content"))["filter-fit.case"].steps[2].reference
    xml = ET.fromstring(f"<p>{render_math(reference)}</p>")
    assert xml[0].tag == "{http://www.w3.org/1998/Math/MathML}math"
    assert "J=1−2w1+2w12+2w1w2+2w22" == "".join(xml[0].itertext())
    assert len(xml[0].findall(".//{*}msub")) == 3


def test_escape_prose():
    assert render_math("<b> & x") == "&lt;b&gt; &amp; x"
    assert "math" in render_math(r"Cost $\frac{1}{3}$.")


@pytest.mark.parametrize("text", ["$x", "$$x$$", r"$\href{javascript:evil}{x}$",
                                  r"$\text{<img src=x>}$", r"$\unknown{x}$", "$x^$"])
def test_unsupported_math(text):
    with pytest.raises(ValueError):
        render_math(text)
