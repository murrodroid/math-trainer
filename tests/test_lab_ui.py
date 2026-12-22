import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize(("topic", "parameter", "count"), [
    ("Projections & PCA", "Covariance", 2),
    ("Linear systems", "Vertical rate", 1),
    ("Weighted regression", "Step size", 1),
])
def test_prediction_before_exploration(server, local_page, topic, parameter, count):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(server + "/concepts")
    page.get_by_role("button", name=topic, exact=True).click()
    page.get_by_role("button", name="I’m stuck").click()
    page.get_by_role("button", name="Compare", exact=True).click()
    page.get_by_role("button", name="Continue", exact=True).click()
    expect(page.get_by_text("Meaning", exact=True)).to_be_visible()
    assert not page.locator(".lab").count()
    page.get_by_role("button", name="I have an answer").click()
    expect(page.get_by_role("slider")).to_have_count(0)
    page.get_by_role("button", name="Compare", exact=True).click()
    expect(page.get_by_role("slider")).to_have_count(count)
    slider = page.get_by_role("slider", name=parameter, exact=True)
    label = page.locator(".readout")
    initial = label.inner_text()
    slider.locator('[tabindex="0"]').press("ArrowRight")
    expect(label).not_to_have_text(initial)
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("button", name="Met the criteria").click()
    expect(page.get_by_text("Independent", exact=True)).to_have_count(1)
