"""Practice tabs should be safe to switch and independent of unlabelled challenges."""

from datetime import datetime, timezone

import pytest
from playwright.sync_api import expect

from math_trainer.rotation import Rotation, evidence
from math_trainer.store import Store, Stale


NOW = datetime(2026, 12, 24, tzinfo=timezone.utc)


def test_separate_checkpoints_and_method_evidence(tmp_path):
    log = Rotation(Store(tmp_path / "tabs.db"))
    case = log.begin("all", NOW)
    a = log.focus("vectors", "calculations", NOW)
    assert a.screen == "work" and a.task.target is not None
    wrong = log.act(a, "wrong", NOW)
    with pytest.raises(Stale):
        log.act(a, "correct", NOW)
    b = log.focus("vectors", "intuition", NOW)
    assert b.task.target is None and b.screen == "work"
    assert log.focus("vectors", "calculations", NOW) == wrong
    log = Rotation(Store(tmp_path / "tabs.db"))
    assert log.current() == case
    assert log.focus("vectors", "intuition", NOW) == b
    for event in ("compare", "yes"):
        b = log.act(b, event, NOW)
    assert b.result == "independent" and b.method is None and b.work
    for event in ("correct", "yes", "yes"):
        wrong = log.act(wrong, event, NOW)
    assert wrong.result == "assisted" and not wrong.work
    assert log.current() == case
    record = evidence(log.history()["vectors"])
    assert record.independent == 1 and record.method == 0
    other = log.fresh(b, NOW)
    assert other.form != b.form
    with pytest.raises(Stale):
        log.fresh(b, NOW)


def test_navigation_and_topic_continuity(server, local_page):
    page = local_page
    page.goto(server)
    nav = page.get_by_role("navigation", name="Main")
    expect(nav.get_by_role("link")).to_have_text(["Home", "Learn", "Intuition", "Calculations"])
    page.get_by_role("searchbox").fill("Least squares")
    page.locator(".search-results").get_by_role("button", name="Least squares", exact=True).click()
    page.get_by_role("link", name="Open lesson").click()
    expect(page.get_by_role("heading", name="Least squares", exact=True)).to_be_visible()
    page.get_by_role("link", name="Jump to the rule").click()
    expect(page.get_by_role("heading", name="The rule")).to_be_in_viewport()
    page.get_by_role("link", name="Try intuition", exact=True).click()
    expect(page.get_by_role("heading", name="Intuition")).to_be_visible()
    prompt = page.locator(".task-text").inner_text()
    expect(page.get_by_label("Your answer")).to_have_count(0)
    nav.get_by_text("Calculations").click()
    expect(page.get_by_label("Your answer")).to_be_visible()
    expect(page.get_by_text("I have a method")).to_have_count(0)
    page.get_by_label("Your answer").fill("-19762")
    page.get_by_role("button", name="Check answer").click()
    expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
    nav.get_by_text("Intuition").click()
    expect(page.locator(".task-text")).to_have_text(prompt)
    page.get_by_role("button", name="Compare my reasoning").click()
    page.get_by_role("button", name="I explained it").click()
    expect(page.get_by_text("Reasoning · Independent")).to_be_visible()
    nav.get_by_text("Calculations").click()
    expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
    expect(page.locator("nav[aria-label=Main] a[aria-current=page]")).to_have_text("Calculations")
    page.goto(server)
    expect(page.get_by_role("link", name="Resume calculation", exact=True)).to_be_visible()


def test_reading_in_a_previously_open_tab_disqualifies_delayed_check(tmp_path, local_page):
    from datetime import timedelta
    from conftest import running_server

    log = Rotation(Store(tmp_path / "tabs.db"))
    earlier = datetime.now(timezone.utc) - timedelta(days=5)
    for i, mode in enumerate(("calculations", "intuition", "calculations")):
        stamp = earlier + timedelta(minutes=i)
        a = log.focus("orthogonal-fit", mode, stamp)
        if a.result:
            a = log.fresh(a, stamp)
        for event in (("compare", "yes") if mode == "intuition" else ("compare", "yes", "yes")):
            a = log.act(a, event, stamp)
    page = local_page
    with running_server(log.store.path) as server:
        page.goto(server)
        expect(page.get_by_text("Least squares", exact=True)).to_have_count(0)
        expect(page.get_by_role("button", name="Start delayed check")).to_be_visible()
        page.goto(server + "/intuition?skill=orthogonal-fit")
        expect(page.get_by_role("button", name="Compare my reasoning")).to_be_visible()
        now = datetime.now(timezone.utc)
        check = log.begin("all", now, "delayed")
        page.get_by_role("button", name="Compare my reasoning").click()
        expect(page.get_by_role("button", name="I explained it")).to_be_visible()
        for event in ("commit", "compare", "yes", "yes"):
            check = log.move(check, event, datetime.now(timezone.utc))
        assert not check.method and check.result == "assisted"
        page.get_by_role("button", name="I explained it").click()
        expect(page.get_by_text("Reasoning · Independent")).to_be_visible()


def test_interleaved_completion_order_and_named_scope(tmp_path):
    from datetime import timedelta

    log = Rotation(Store(tmp_path / "tabs.db"))
    attempt = log.begin("vectors", NOW, named=True)
    b = log.focus("vectors", "intuition", NOW)
    for event in ("compare", "yes"):
        b = log.act(b, event, NOW + timedelta(minutes=1))
    for event in ("commit", "compare", "yes", "yes"):
        attempt = log.move(attempt, event, NOW + timedelta(minutes=2))
    assert attempt.method is None and not attempt.setup
    rows = log.history()["vectors"]
    assert rows[-1] == attempt
    assert evidence(rows).method_attempts == 0
    assert log.revisit(NOW + timedelta(days=2)) == ["vectors"]


def test_fit_diagram_and_mobile_selector(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 320, "height": 780})
    page.goto(server + "/reference/orthogonal-fit")
    slider = page.get_by_role("slider", name="Prediction t")
    expect(page.get_by_text("Squared error 6.5", exact=True)).to_be_visible()
    for _ in range(15):
        slider.press("ArrowRight")
    expect(page.get_by_text("Squared error 2", exact=True)).to_be_visible()
    expect(page.get_by_text("Minimum error.", exact=False)).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("link", name="Solve a calculation", exact=True).click()
    page.get_by_role("combobox").fill("singular value decomposition")
    page.get_by_role("option", name="Singular value decomposition", exact=True).click()
    expect(page).to_have_url(server + "/calculations?skill=svd")
    expect(page.get_by_label("Your answer")).to_be_visible()
    page.get_by_label("Your answer").fill("7")
    page.get_by_role("button", name="Learn", exact=True).click()
    expect(page.locator(".learn-panel")).to_be_visible()
    page.get_by_role("button", name="Close Learn", exact=True).click()
    expect(page.get_by_label("Your answer")).to_have_value("7")
    assert page.evaluate("document.body.scrollWidth <= innerWidth")


def test_old_practice_bookmarks_open_the_matching_tab(server, local_page):
    page = local_page
    for old, new in (("trainer", "calculations"), ("concepts", "intuition")):
        page.goto(f"{server}/{old}?skill=vectors")
        expect(page).to_have_url(f"{server}/{new}?skill=vectors")
        expect(page.get_by_role("heading", name=new.capitalize())).to_be_visible()
        expect(page.get_by_label("Your answer")).to_have_count(int(new == "calculations"))
        expect(page.locator(".task-text")).to_be_visible()
        expect(page.get_by_role("navigation", name="Main").get_by_text("Learn")).to_have_attribute(
            "href", "/reference/vectors")
