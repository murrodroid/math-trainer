"""Numerical and display checks for prediction labs in the reference."""

from itertools import product
from math import cos, radians, sin
from xml.etree import ElementTree

import pytest

from math_trainer.algebra_labs import LABS


def reading(key, *values):
    return LABS[key].draw(*values)[1]


def test_images_include_rank_changes():
    # The two columns of R(90°) diag(1,2) are (0,1) and (-2,0).
    text = reading("svd", 1, 2, 90)
    assert "rank 2" in text and "2, 1" in text
    assert "(0, 1)" in text and "(−2, 0)" in text
    assert "rank 1" in reading("svd", 0, 3, 10)
    assert "rank 0" in reading("svd", 0, 0, 0)
    assert "rank 1" in reading("span", 2, 0)
    assert "area 2" in reading("span", -2, -2)
    assert "determinant −2" in reading("span", 0, -2)


def test_projection_and_residual_lengths():
    assert "distance 0" in reading("orthogonality", 45, 1)
    assert "distance 1.41" in reading("orthogonality", -45, 1)
    for angle, y in product(range(-90, 91, 5), [-2, -1, 0, 1, 2]):
        # Component in the perpendicular direction gives the distance.
        expected = abs(y * cos(radians(angle)) - sin(radians(angle)))
        text = reading("orthogonality", angle, y)
        assert f"distance {round(expected, 2):g}" in text


def test_eigenvector_sign_and_zero():
    assert "eigenvalue 2" in reading("eigenvectors", 0, -1)
    assert "eigenvalue −1" in reading("eigenvectors", 90, -1)
    assert "eigenvalue 0" in reading("eigenvectors", 90, 0)
    assert "eigenvalue 2" in reading("eigenvectors", 35, 2)
    assert "changes line" in reading("eigenvectors", 45, -2)


def test_quadratic_boundary_and_tangent():
    assert "indefinite" in reading("positive-definite", 0, -1)
    assert "semidefinite" in reading("positive-definite", 1, -1)
    assert "positive definite" in reading("positive-definite", 2, 0)
    assert "slope 0" in reading("positive-definite", 1, -1)
    assert "slope −2" in reading("positive-definite", 2, -2)


def test_all_lab_controls_include_endpoints():
    labs = set(LABS.values())
    assert len(labs) == 5
    for lab in labs:
        ranges = [(low, initial, high) for _, low, high, _, initial in lab.controls]
        for values in product(*ranges):
            svg, text = lab.draw(*values)
            assert ElementTree.fromstring(svg).tag.endswith("svg")
            assert text and "nan" not in svg.lower() and "inf" not in svg.lower()


@pytest.mark.parametrize("key", ["svd", "orthogonality", "eigenvectors", "span", "positive-definite"])
def test_reference_lab_requires_prediction(server, local_page, key):
    from playwright.sync_api import expect

    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(f"{server}/reference/{key}")
    lab = page.locator(".geometry")
    expect(lab).to_be_visible()
    expect(lab.locator(".geometry-display > :first-child svg")).to_have_count(0)
    expect(lab.get_by_role("slider")).to_have_count(0)
    assert LABS[key].reason not in page.content()
    lab.get_by_role("button", name="I have a prediction").click()
    expect(lab.locator(".geometry-display > :first-child svg")).to_be_visible()
    reading = lab.get_by_role("status")
    before = reading.inner_text()
    lab.get_by_role("slider").first.locator('[tabindex="0"]').press("ArrowRight")
    expect(reading).not_to_have_text(before)
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    lab.get_by_role("button", name="Show reasoning").click()
    expect(lab.get_by_text(LABS[key].reason)).to_be_visible()
    lab.get_by_role("button", name="Predict again").click()
    expect(lab.get_by_role("slider")).to_have_count(0)
    lab.get_by_role("button", name="Skip prediction").click()
    expect(lab.locator(".geometry-display > :first-child svg")).to_be_visible()
