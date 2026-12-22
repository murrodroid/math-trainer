import pytest
from test_review import NOW, done, family

from math_trainer.review import choose
from math_trainer.store import Session


@pytest.mark.parametrize("minutes", [5, 10, 20])
def test_budget(minutes):
    bank = family("a") | family("b", "machine-learning")
    assert choose(bank, [], Session(None, minutes), NOW).id == "a.case"
    assert choose(bank, [], Session("machine-learning", minutes), NOW).id == "b.case"
    assert not choose(bank, [], Session("dynamical-systems", minutes), NOW)
    assert not choose(bank, [], Session(None, 4), NOW)
    assert not choose(bank, [done("case", 0, name="a")], Session("mlsp", minutes), NOW)
    del bank["a.case"]
    assert not choose(bank, [], Session("mlsp", minutes), NOW)


def test_full_session(server, local_page):
    from playwright.sync_api import expect

    page = local_page
    page.goto(server + "/session")
    expect(page.get_by_text("No delayed checks yet")).to_be_visible()
    for minutes in (5, 20, 10):
        page.get_by_role("button", name=f"{minutes} min", exact=True).click()
        expect(page.get_by_role("button", name=f"Start {minutes} minutes")).to_be_visible()
    page.get_by_role("button", name="Start 10 minutes").click()
    expect(page.get_by_text("A greenhouse", exact=False)).to_be_visible()
    for i in range(2):
        for stage in range(4):
            if stage != 1:
                page.get_by_role("button", name="I’m stuck").click()
                if not stage:
                    page.get_by_role("button", name="I’m stuck").click()
                page.get_by_role("button", name="Compare", exact=True).click()
            page.get_by_role("button", name="Continue", exact=True).click()
        expect(page.get_by_role("heading", name="Practice complete")).to_be_visible()
        if not i:
            page.get_by_role("button", name="Next exercise").click()
            expect(page.get_by_text("A greenhouse", exact=False)).not_to_be_visible()
    expect(page.get_by_role("button", name="Next exercise")).not_to_be_visible()
    page.get_by_role("button", name="End session").click()
    expect(page.get_by_role("heading", name="Choose a topic")).to_be_visible()


@pytest.mark.parametrize("minutes", [5, 20])
def test_filtered_session(server, local_page, minutes):
    from playwright.sync_api import expect

    page = local_page
    page.goto(server + "/session")
    page.get_by_text("All areas", exact=True).click()
    page.get_by_role("option", name="Machine learning").click()
    page.get_by_role("button", name=f"{minutes} min", exact=True).click()
    page.get_by_role("button", name=f"Start {minutes} minutes").click()
    expect(page.get_by_text("An image archive", exact=False)).to_be_visible()
    assert "eigenvector" not in page.locator("main").inner_text().lower()
    expect(page).to_have_url(server + "/practice")
