"""Short decisions and their full calculations share givens and a checkpoint."""

from itertools import product

import pytest
from playwright.sync_api import expect

from math_trainer import modelling
from math_trainer.catalogue import INDEX
from math_trainer.checks import check_number
from math_trainer.maths import render_math
from math_trainer.modelling_cases import CASES
from math_trainer.store import Stale, Store


@pytest.mark.parametrize("turn", range(12))
def test_case_answers_and_rendering(turn):
    a, b = 8 + turn % 2, 3 + turn % 4
    step = .5 if turn % 2 else .75
    error = 16 + 8 * (turn % 4)
    for _ in range(2):
        error -= step * 3 * error
    length = 3 + turn % 4
    total = 16 + 4 * (turn % 5)
    price = (3, 1) if turn % 2 else (1, 3)
    x = min(range(total + 1), key=lambda n: price[0] * n**2 + price[1] * (total - n)**2)
    lo = 14 + (3 * turn) % 10
    w = 1 if turn % 2 else 4
    first = 12 + (3 * turn) % 11
    second = first + 5
    expected = {
        "water": (first * w + second * (5 - w)) / 5,
        "inspection": 100 * (a / 10 + (9 * b) / 90) / 2,
        "cart": error,
        "recording": min(rate for rate in range(1, 200) if rate / 2 > 2 * (50 - lo)),
        "routes": sum(len(set(log)) == 2 for log in product("LR", repeat=length)),
        "allocation": x,
    }
    assert CASES.keys() == expected.keys()
    for key, make in CASES.items():
        case = make(turn)
        assert case.reference in INDEX
        assert case.target == pytest.approx(expected[key])
        assert check_number(str(case.target), case.target, 0) == "correct"
        assert check_number(str(case.target + 1), case.target, 0) == "wrong"
        for text in (case.scenario, case.decision, case.feedback, case.calculation, *case.solution):
            assert render_math(text)


def test_checkpoints_rotate_and_refuse_stale_actions(tmp_path):
    path = tmp_path / "practice.db"
    store = Store(path)
    assert not modelling.pending(store)
    for turn in range(2):
        for key in CASES:
            current = modelling.begin(store)
            assert (current.key, current.turn) == (key, turn)
            assert modelling.pending(store)
            compared = modelling.save(store, current, compared=True)
            assert modelling.begin(Store(path)) == compared
            with pytest.raises(Stale):
                modelling.save(store, current, stage="full")
            modelling.save(store, compared, stage="finished")
            assert not modelling.pending(store)
    assert store.history() == []


def button(page, name):
    return page.get_by_role("button", name=name, exact=True)


def test_short_decision_or_guided_extension(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 360, "height": 780})
    page.goto(server + "/")
    page.get_by_role("link", name="Try a modelling decision").click()
    expect(page.get_by_role("heading", name="Two sensors, one reading")).to_be_visible()
    assert "/reference/metric-fit" not in page.content()
    expect(page.get_by_text("Compare your reasoning")).to_have_count(0)
    expect(page.get_by_text("Full calculation")).to_have_count(0)
    button(page, "Check my decision").click()
    expect(page.get_by_text("Compare your reasoning")).to_be_visible()
    expect(button(page, "Finish here")).to_be_visible()
    expect(page.get_by_text("Full calculation")).to_have_count(0)
    page.get_by_role("link", name="Home", exact=True).click()
    page.get_by_role("link", name="Resume modelling case").click()
    expect(page.get_by_text("Compare your reasoning")).to_be_visible()
    button(page, "Solve the full case").click()
    expect(page.get_by_text("Guided continuation", exact=False)).to_be_visible()
    button(page, "Compare the full worked case").click()
    expect(page.get_by_text("13 cm", exact=False)).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    button(page, "Another decision").click()
    expect(page.get_by_role("heading", name="Two sensors, one reading")).to_have_count(0)
    button(page, "Check my decision").click()
    button(page, "Finish here").click()
    expect(page).to_have_url(server + "/intuition")
    page.get_by_role("link", name="Try a modelling decision").click()
    expect(page.get_by_role("heading", name="A cart that crosses its mark")).to_be_visible()


def test_full_case_keeps_input_and_retries(server, local_page):
    page = local_page
    page.goto(server + "/modelling")
    page.get_by_text("Optional scratchpad").click()
    draft = page.get_by_label("Case notes")
    draft.fill("Reason on paper")
    button(page, "Solve the full case").click()
    expect(page.get_by_text("Compare your reasoning")).to_have_count(0)
    expect(page.get_by_text("Guided continuation", exact=False)).to_have_count(0)
    expect(draft).to_have_value("Reason on paper")
    field = page.get_by_label("Water level in cm")
    field.fill("12")
    button(page, "Learn").click()
    expect(page.locator(".learn-panel")).to_be_visible()
    button(page, "Close Learn").click()
    expect(field).to_have_value("12")
    expect(page.get_by_text("Guided continuation", exact=False)).to_be_visible()
    button(page, "Check answer").click()
    expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
    page.reload()
    expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
    expect(page.get_by_text("Guided continuation", exact=False)).to_be_visible()
    expect(field).to_have_value("")
    field.fill("13,0")
    button(page, "Check answer").click()
    expect(page.get_by_text("Correct after a retry.", exact=False)).to_be_visible()
    expect(page.get_by_text("13 cm", exact=False)).to_be_visible()
    button(page, "Finish the case").click()
    expect(page).to_have_url(server + "/")
    expect(page.get_by_role("link", name="Try a modelling decision")).to_be_visible()
