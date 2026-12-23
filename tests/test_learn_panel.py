"""An intentional request for teaching material must leave the problem intact."""

from playwright.sync_api import expect


def button(page, title):
    return page.get_by_role("button", name=title, exact=True)


def open_lesson(page, key):
    button(page, "Learn").click()
    panel = page.locator(".learn-panel")
    expect(panel).to_be_visible()
    link = panel.get_by_role("link", name="Open full lesson")
    expect(link).to_have_attribute("href", "/reference/" + key)
    expect(link).to_have_attribute("target", "_blank")
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    return panel


def close_lesson(page):
    button(page, "Close Learn").click()
    expect(page.locator(".learn-panel")).not_to_be_visible()
    expect(button(page, "Learn")).to_be_focused()


def test_reference_does_not_replace_the_problem(server, local_page):
    page = local_page
    page.goto(server + "/reference/vectors")
    button(page, "Mix question types").click()
    button(page, "I have a method").click()
    expect(page.locator("main a[href^='/reference']")).to_have_count(0)
    page.get_by_text("Optional scratchpad").click()
    page.get_by_label("Scratchpad").fill("use a displacement")
    page.get_by_label("Your answer").fill("123")
    prompt = page.locator(".task-text").inner_text()
    panel = open_lesson(page, "vectors")
    with page.expect_popup() as popup:
        panel.get_by_role("link", name="Open full lesson").click()
    expect(popup.value).to_have_url(server + "/reference/vectors")
    popup.value.wait_for_load_state("networkidle")
    expect(popup.value.get_by_role("link", name="Resume practice")).to_be_visible()
    popup.value.close()
    close_lesson(page)
    assert page.locator(".task-text").inner_text() == prompt
    expect(page.get_by_label("Scratchpad")).to_have_value("use a displacement")
    expect(page.get_by_label("Your answer")).to_have_value("123")
    button(page, "Compare on paper").click()
    for _ in range(2):
        button(page, "Yes").click()
    expect(page.get_by_text("Setup · Independent Work · Needs review")).to_be_visible()


def test_mobile_quiz_and_lesson(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 360, "height": 780})
    page.goto(server + "/quizzes/event-dependence")
    page.get_by_text("Optional scratchpad").click()
    page.get_by_label("Scratchpad").fill("P(A)")
    open_lesson(page, "event-dependence")
    close_lesson(page)
    expect(page.get_by_label("Scratchpad")).to_have_value("P(A)")
    expect(page.get_by_text("Help used this run", exact=True)).to_be_visible()
    button(page, "Compare on paper").click()
    button(page, "Next question").click()
    page.get_by_label("Your answer").fill("0.4")
    open_lesson(page, "event-dependence")
    close_lesson(page)
    expect(page.get_by_label("Your answer")).to_have_value("0.4")
    page.wait_for_load_state("networkidle")
    page.goto(server + "/learn/backpropagation")
    page.get_by_text("Check your understanding", exact=True).click()
    open_lesson(page, "shared-gradients")
    close_lesson(page)
    expect(page.get_by_text("Check your understanding")).to_be_visible()


def test_reading_between_questions_counts_for_the_quiz_run(server, local_page):
    page = local_page
    page.goto(server + "/quizzes/event-dependence")
    button(page, "Compare on paper").click()
    expect(button(page, "Next question")).to_be_visible()
    expect(page.get_by_text("Help used this run", exact=True)).not_to_be_visible()
    open_lesson(page, "event-dependence")
    close_lesson(page)
    button(page, "Next question").click()
    expect(page.get_by_label("Your answer")).to_be_visible()
    page.reload()
    expect(page.get_by_text("Help used this run", exact=True)).to_be_visible()
    expect(page.get_by_text("Question 2 of 3")).to_be_visible()


def test_reading_during_a_lab_preserves_the_prediction_and_controls(server, local_page):
    page = local_page
    page.goto(server + "/reference/matrix-calculus")
    open_lesson(page, "positive-definite")
    expect(page.get_by_role("slider")).to_have_count(0)
    close_lesson(page)
    button(page, "I have a prediction").click()
    status = page.locator(".geometry").get_by_role("status")
    before = status.inner_text()
    page.get_by_role("slider").first.locator('[tabindex="0"]').press("ArrowRight")
    expect(status).not_to_have_text(before)
    reading = status.inner_text()
    open_lesson(page, "positive-definite")
    close_lesson(page)
    expect(status).to_have_text(reading)


def test_application_offers_the_matching_lesson_and_reference_on_request(server, local_page):
    page = local_page
    page.goto(server + "/?topic=linear-maps")
    button(page, "Guided drill").click()
    expect(button(page, "Learn")).to_have_attribute("aria-expanded", "false")
    assert "/reference/matrix-calculus" not in page.content()
    panel = open_lesson(page, "matrix-calculus")
    expect(panel).to_contain_text("gradient in the original coordinates")
    expect(panel.get_by_role("link", name="Open application lesson")).to_have_attribute("href", "/learn/linear-maps")
    expect(panel).to_be_focused()
    page.keyboard.press("Escape")
    expect(button(page, "Learn")).to_be_focused()


def test_scheduled_help_saves_without_refreshing_inputs(server, local_page):
    page = local_page
    page.goto(server + "/session")
    button(page, "Start 10 minutes").click()
    button(page, "Type here").click()
    expect(page.locator("main a[href^='/reference']")).to_have_count(0)
    page.get_by_label("Scratchpad").fill("my starting point")
    open_lesson(page, "covariance-and-prediction")
    close_lesson(page)
    expect(page.get_by_label("Scratchpad")).to_have_value("my starting point")
    button(page, "I have an answer").click()
    expect(page.get_by_text("Can the stored", exact=False)).to_be_visible()
    page.reload()
    button(page, "I have an answer").click()
    button(page, "Compare").click()
    for phase in ("Goal", "Method"):
        expect(page.get_by_text(f"{phase} / Review", exact=True)).to_be_visible()
        button(page, "Met the criteria").click()
    button(page, "I have an answer").click()
    button(page, "Compare").click()
    button(page, "Met the criteria").click()
    button(page, "I have an answer").click()
    button(page, "Compare").click()
    button(page, "Met the criteria").click()
    expect(page.get_by_text("Assisted", exact=True)).to_have_count(2)
    expect(page.get_by_text("Independent", exact=True)).to_have_count(2)
