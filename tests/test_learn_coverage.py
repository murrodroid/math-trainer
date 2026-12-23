"""The lesson, lookup panel and audit share one set of reviewed sections."""

from pathlib import Path

import pytest
from playwright.sync_api import expect

from math_trainer.catalogue import INDEX, SIGNALS, reference_url
from math_trainer.intuition import DECKS
from math_trainer.rotation import CALCULATION_BASE, issue


def test_learn_coverage():
    from math_trainer.learn_coverage import LESSONS, audit, validate
    assert LESSONS.keys() == INDEX.keys() - SIGNALS.keys()
    assert len(LESSONS) == 144
    assert validate() >= 3 * len(LESSONS)
    assert Path("docs/learn-audit.md").read_text() == audit()
    for key, (_, sections) in LESSONS.items():
        questions = [t for form in (1, 3) for t in DECKS[key, form]]
        questions += [issue(key, form, CALCULATION_BASE + seed)
                      for form in (0, 2) for seed in range(32)]
        questions.append(issue(key, 4, 0))
        text = " ".join(body for _, body in sections)
        assert not any(t.ask in text for t in questions), key


@pytest.mark.parametrize("key,mode", [
    ("vectors", "intuition"), ("attention-heads", "calculations"),
    ("signal-sampling", "intuition"), ("signal-kalman", "calculations"),
])
def test_read_sections_from_lesson_and_prompt(key, mode, server, local_page):
    from math_trainer.learn_coverage import sections
    page = local_page
    page.set_viewport_size({"width": 360, "height": 800})
    page.goto(server + reference_url(key) + "#topic-2")
    expect(page.locator("#topic-2")).to_be_in_viewport()
    section = sections(key)[-1][0]
    page.get_by_text("More in this lesson", exact=True).click()
    page.get_by_role("link", name=section, exact=True).click()
    expect(page.get_by_role("heading", name=section, exact=True)).to_be_in_viewport()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.goto(f"{server}/{mode}?skill={key}")
    task = page.locator(".task-text").inner_text()
    expect(page.get_by_text(section, exact=True)).to_have_count(0)
    page.get_by_role("button", name="Learn", exact=True).click()
    panel = page.locator(".learn-panel")
    for title, _ in sections(key):
        expect(panel.get_by_text(title, exact=True)).to_have_count(1)
    panel.get_by_text(section, exact=True).click()
    expect(panel.locator("details[open]").filter(has_text=section)).to_be_visible()
    page.get_by_role("button", name="Close Learn").click()
    expect(page.locator(".task-text")).to_have_text(task)
    expect(page.get_by_text("Help used on this question.", exact=True)).to_be_visible()
