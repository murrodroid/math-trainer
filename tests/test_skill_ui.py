from playwright.sync_api import expect


def test_discover_and_learn(server, local_page):
    page = local_page
    page.goto(server)
    page.get_by_role("link", name="All lessons").click()
    page.get_by_text("Matrix decompositions", exact=True).click()
    page.locator('a[href="/reference/svd"]').first.click()
    expect(page.get_by_role("heading", name="Why it works", exact=True)).to_be_visible()
    expect(page.get_by_role("slider")).to_have_count(0)
    page.get_by_role("button", name="I have a prediction").click()
    expect(page.get_by_role("slider").first).to_be_visible()
    page.get_by_role("button", name="Show reasoning").click()
    expect(page.locator(".geometry-reason")).not_to_be_empty()
    page.get_by_role("button", name="Mix question types", exact=True).click()
    expect(page).to_have_url(server + "/work")
    expect(page.locator(".task-text")).to_be_visible()
    assert "svd" not in page.title().lower()
    assert "Solution" not in page.locator("main").inner_text()


def test_numeric_resume_and_rotate(tmp_path, local_page):
    from conftest import running_server
    from math_trainer.rotation import Rotation
    from math_trainer.store import Store
    store = Store(tmp_path / "session.db")
    log = Rotation(store)
    page = local_page
    with running_server(store.path) as server:
        page.goto(server + "/reference/vectors")
        page.get_by_role("button", name="Mix question types", exact=True).click()
        page.get_by_role("button", name="I have a method").click()
        first = log.current()
        page.get_by_label("Your answer").fill("abc")
        page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_role("status")).to_contain_text("decimal")
        page.get_by_label("Your answer").fill("-18591")
        page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
        page.get_by_role("button", name="Hint", exact=True).click()
        expect(page.locator(".hint")).to_be_visible()
    with running_server(store.path) as server:
        page.goto(server)
        page.get_by_role("link", name="Resume practice").click()
        expect(page.locator(".hint")).to_be_visible()
        assert log.current().task == first.task
        page.get_by_label("Your answer").fill(first.task.answer)
        page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_text("Solution", exact=True)).to_be_visible()
        for _ in range(2):
            page.get_by_role("button", name="Yes", exact=True).click()
        page.get_by_role("button", name="Practise another").click()
        expect(page.get_by_role("button", name="I have a method")).to_be_visible()
        assert log.current().task != first.task
        assert "-18591" not in store.path.read_bytes().decode("latin1")


def test_search_phone_field_and_subject(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(server + "/learn")
    page.get_by_role("searchbox").fill("bellman")
    expect(page.locator('a[href="/reference/bellman-step"]')).to_be_visible()
    page.get_by_role("button", name="Clear search", exact=True).click()
    page.get_by_role("combobox").click()
    page.get_by_role("option", name="Sequential decisions", exact=True).click()
    expect(page.get_by_text("Dynamic programming", exact=True)).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("button", name="Mixed practice for Dynamic programming", exact=True).click()
    expect(page.locator(".task-text")).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")


def test_delayed_application_and_resume_links(tmp_path, local_page):
    from datetime import datetime, timedelta, timezone

    from conftest import running_server
    from math_trainer.rotation import Rotation
    from math_trainer.store import Store

    store = Store(tmp_path / "session.db")
    log = Rotation(store)
    earlier = datetime.now(timezone.utc) - timedelta(days=4)
    for _ in range(3):
        a = log.begin("vectors", earlier)
        for event in ("commit", "compare", "yes", "yes"):
            a = log.move(a, event, earlier)

    page = local_page
    with running_server(store.path) as server:
        page.goto(server + "/session")
        page.get_by_role("button", name="Start delayed check").click()
        expect(page.get_by_role("heading", name="Delayed check")).to_be_visible()
        assert log.current().form == 4
        expect(page.locator("main a[href^='/reference']")).to_have_count(0)
        expect(page.get_by_text("Solution", exact=True)).to_have_count(0)
        page.get_by_role("button", name="Save and leave").click()
        expect(page.get_by_role("link", name="Resume practice")).to_be_visible()
        page.wait_for_load_state("networkidle")
        for path in ("/learn/backpropagation", "/quizzes/svd"):
            page.goto(server + path)
            expect(page.get_by_role("link", name="Resume practice")).to_be_visible()
            expect(page.get_by_role("button", name="Apply on paper")).to_have_count(0)
            page.wait_for_load_state("networkidle")
        page.get_by_role("link", name="Resume practice").click()
        page.get_by_role("button", name="I have a method").click()
        page.get_by_role("button", name="Compare on paper").click()
        for _ in range(2):
            page.get_by_role("button", name="Yes", exact=True).click()
        expect(page.get_by_text("Strong ·", exact=False)).to_be_visible()
        expect(page.get_by_role("button", name="Redo this problem")).to_have_count(0)
        page.wait_for_load_state("networkidle")
        page.goto(server + "/session")
        expect(page.get_by_text("Unseen applications solved independently · 1 / 1")).to_be_visible()
        expect(page.get_by_role("button", name="Start delayed check")).to_have_count(0)
        page.get_by_text("My skill history").click()
        expect(page.get_by_text("Strong · Method 4/4 · Work 4/4")).to_be_visible()


def test_reference_during_work_then_deliberate_redo(server, local_page):
    page = local_page
    page.goto(server + "/learn")
    page.get_by_role("searchbox").fill("Gram–Schmidt")
    entry = page.locator('a[href="/reference/qr"]')
    entry.click()
    page.get_by_role("button", name="Mix question types", exact=True).click()
    page.get_by_role("button", name="I have a method").click()
    expect(page.get_by_role("button", name="Compare on paper")).to_be_visible()
    prompt = page.locator(".task-text").inner_text()
    reference = page.context.new_page()
    reference.goto(server + "/reference/qr")
    expect(reference.get_by_text("Why it works", exact=True)).to_be_visible()
    page.get_by_role("button", name="Compare on paper").click()
    expect(page.get_by_text("Related material opened", exact=False)).to_be_visible()
    for _ in range(2):
        page.get_by_role("button", name="Yes", exact=True).click()
    expect(page.get_by_text("Setup · Independent Work · Needs review")).to_be_visible()
    page.get_by_role("button", name="Redo this problem").click()
    expect(page.get_by_role("heading", name="Redo", exact=True)).to_be_visible()
    assert page.locator(".task-text").inner_text() == prompt
    page.get_by_role("button", name="Abandon", exact=True).click()
    page.get_by_role("button", name="Abandon problem").click()
    expect(page.get_by_role("heading", name="Choose a topic")).to_be_visible()
    expect(page.get_by_role("link", name="Resume practice")).to_have_count(0)
