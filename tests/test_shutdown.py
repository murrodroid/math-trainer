"""Stop the real local server the way an interactive terminal does."""

from playwright.sync_api import expect

from conftest import running_server


def test_close_with_ctrl_c(tmp_path, local_page):
    path = tmp_path / "terminal.db"
    page = local_page
    with running_server(path) as server:
        page.goto(server + "/session")
        page.get_by_role("button", name="Start 10 minutes").click()
        page.get_by_role("button", name="Hint", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
    with running_server(path) as server:
        page.goto(server)
        page.get_by_role("button", name="Resume", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()


def test_quiz_and_lesson_across_interrupts(tmp_path, local_page):
    path = tmp_path / "guidance.db"
    page = local_page
    with running_server(path) as server:
        page.goto(server + "/learn/backpropagation")
        page.locator("button.choice").nth(1).click()
        expect(page.get_by_role("status")).to_contain_text("Correct.")
        page.goto(server + "/quizzes/event-dependence")
        page.get_by_text("Optional scratchpad").click()
        page.get_by_label("Scratchpad").fill("sensitive working")
        page.get_by_role("button", name="Show principle").click()
        page.get_by_role("button", name="Show choices").click()
        page.locator("button.choice").first.click()
        expect(page.get_by_role("status")).to_contain_text("Try again")
    with running_server(path) as server:
        page.goto(server)
        page.get_by_role("link", name="Resume quiz").click()
        expect(page.get_by_text("Help used this run", exact=True)).to_be_visible()
        expect(page.get_by_role("status")).to_contain_text("Try again")
        page.get_by_text("Optional scratchpad").click()
        expect(page.get_by_label("Scratchpad")).to_have_value("")
        page.locator("button.choice").nth(1).click()
        expect(page.get_by_text("Correct after a retry.", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question").click()
        page.get_by_label("Your answer").fill("12345.654321")
        page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_role("status")).to_contain_text("Try again")
        page.get_by_role("button", name="Compare on paper").click()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
    with running_server(path) as server:
        page.goto(server + "/quizzes/event-dependence")
        expect(page.get_by_text("Question 2 of 3")).to_be_visible()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question").click()
        page.get_by_role("button", name="Compare on paper").click()
        page.get_by_role("button", name="See results").click()
        expect(page.get_by_text("0 of 2 correct on the first try")).to_be_visible()
        expect(page.get_by_text("1 after a retry · 1 missed · 1 compared on paper")).to_be_visible()
        page.reload()
        expect(page.get_by_text("0 of 2 correct on the first try")).to_be_visible()
        page.goto(server + "/learn/backpropagation")
        expect(page.get_by_text("Check passed", exact=False)).to_be_visible()
        assert not page.get_by_role("slider").count()
        page.goto(server + "/quizzes")
        expect(page.get_by_text("1 of 126 quizzes complete", exact=False)).to_be_visible()
    data = path.read_bytes()
    assert b"sensitive working" not in data and b"12345.654321" not in data
