from pathlib import Path

import pytest
from playwright.sync_api import expect

from math_trainer.study import Question, load_units


def test_study_scope():
    groups = load_units(Path("study"))
    assert set(groups) == {"foundations", "statistics", "applications"}
    units = [u for group in groups.values() for u in group]
    assert len({u.id for u in units}) == len(units) == 126
    for unit in units:
        assert len(unit.questions) == 3
        assert sum(q.choices is None for q in unit.questions) == 1


def test_precision():
    number = Question(ask="Count", answer=2, why="Two possibilities.", hint="Count both cases.")
    for raw, outcome in [("2,0", "correct"), ("2.00001", "wrong"), ("", "blank"), ("2+0", "invalid")]:
        assert number.check(raw) == outcome
    rounded = Question(ask="Rate", answer=2/3, why="Two in three.", hint="Divide before rounding.")
    assert rounded.check("0.667") == "correct"
    assert rounded.check("0.666") == "wrong"


def test_invalid_choice():
    for choices, answer in [(["a", "b", "c"], -1), (["a", "a", "c"], 1), (["a", "b"], 0),
                            (["a", "b", "c"], 0.1), (["a", "b", "c"], 3)]:
        with pytest.raises(ValueError):
            Question(ask="Choose", choices=choices, answer=answer, why="Check the given condition.",
                     hint=[None, "First clue", "Second clue"])


@pytest.mark.parametrize("hint", ["One clue", [None, "x"], ["x", None, "y"],
                                  [None, "x", "x"], [None, None, "y"]])
def test_invalid_hints(hint):
    with pytest.raises(ValueError):
        Question(ask="Choose", choices=["a", "b", "c"], answer=0, why="Compare.", hint=hint)


def test_quiz_flow(server, local_page):
    page = local_page
    page.goto(server + "/quizzes")
    page.get_by_role("button", name="Start quiz", exact=True).first.click()
    unit = load_units(Path("study"))["foundations"][0]
    for i, question in enumerate(unit.questions):
        expect(page.get_by_text(f"Question {i+1} of 3")).to_be_visible()
        assert "Explanation" not in page.locator("main").inner_text()
        if question.choices:
            assert not page.locator("button.choice").count()
            page.get_by_role("button", name="Show choices").click()
            page.locator("button.choice").nth(question.answer).click()
        else:
            field = page.get_by_role("textbox", name="Your answer")
            field.fill("2*2")
            page.get_by_role("button", name="Check answer").click()
            expect(page.get_by_role("status")).to_contain_text("decimal")
            field.fill(str(question.answer+10))
            page.get_by_role("button", name="Check answer").click()
            expect(page.get_by_role("status")).to_contain_text("Try again")
            field.fill(str(round(question.answer, 3)))
            page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question" if i < 2 else "See results").click()
    expect(page.get_by_text("2 of 3 correct on the first try")).to_be_visible()
    page.get_by_role("button", name="Retry quiz", exact=True).click()
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()


def test_next_steps_and_paper(server, local_page):
    page = local_page
    page.goto(server + "/learn/counting")
    expect(page.get_by_role("link", name="Related quiz")).to_have_accessible_description(
        "Walks and reachable endpoints")
    page.get_by_role("link", name="Related quiz").click()
    expect(page).to_have_url(server + "/quizzes/graph-walks?topic=counting")
    page.get_by_text("Worked example", exact=True).click()
    for i in range(3):
        page.get_by_role("button", name="Compare on paper").click()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question" if i < 2 else "See results").click()
    expect(page.get_by_text("3 compared on paper", exact=False)).to_be_visible()
    assert "correct on the first try" not in page.locator("main").inner_text()
    page.get_by_role("button", name="Next quiz").click()
    expect(page).to_have_url(server + "/quizzes/state-and-horizon")
    expect(page.get_by_role("heading", name="Build a Markov state")).to_be_visible()
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()


def test_quiz_links():
    from math_trainer.topics import EXTRA_GUIDANCE, RELATED, TOPICS
    from math_trainer.validate import AREAS
    ids = {u.id for group in load_units(Path("study")).values() for u in group}
    assert set(RELATED) == set(TOPICS)
    assert set(RELATED.values()) <= ids
    assert EXTRA_GUIDANCE.keys() <= AREAS.keys()
    assert {q for quizzes in EXTRA_GUIDANCE.values() for q in quizzes} <= ids


def test_distractor_feedback():
    for units in load_units(Path("study")).values():
        # A learner who recalls the position in one question cannot predict the next.
        pairs = {tuple(q.answer for q in u.questions if q.choices) for u in units}
        assert len(pairs) == 9
        for unit in units:
            for q in unit.questions:
                if q.choices:
                    assert q.hint[q.answer] is None
                    assert len(set(q.hint)) == 3
                    assert all(q.hint[i] for i in range(3) if i != q.answer)
                else:
                    assert isinstance(q.hint, str) and q.hint.strip()


def test_choice_retry(server, local_page):
    page = local_page
    page.goto(server + "/quizzes/event-dependence")
    page.get_by_role("button", name="Show choices").click()
    page.locator("button.choice").first.click()
    status = page.get_by_role("status")
    expect(status).to_contain_text("Look at the orders")
    assert not page.get_by_text("Explanation", exact=True).count()
    page.locator("button.choice").nth(1).click()
    expect(page.get_by_text("Correct after a retry.", exact=True)).to_be_visible()


def test_wrong_then_reveal_stays_checked(server, local_page):
    page = local_page
    page.goto(server + "/quizzes/event-dependence")
    page.get_by_role("button", name="Show choices").click()
    page.locator("button.choice").first.click()
    expect(page.get_by_role("status")).to_contain_text("Try again")
    for i in range(3):
        page.get_by_role("button", name="Compare on paper").click()
        page.get_by_role("button", name="Next question" if i < 2 else "See results").click()
    expect(page.get_by_text("0 of 1 correct on the first try")).to_be_visible(timeout=1200)
    expect(page.get_by_text("1 missed", exact=False)).to_be_visible()


def test_skill_search(server, local_page):
    page = local_page
    page.goto(server + "/quizzes")
    for term, title in [("SVD", "Singular values and lost information"),
                        ("graph", "Walks and reachable endpoints"),
                        ("discrete maths", "Who needs a guarantee?"),
                        ("induction", "Prove an update keeps working"),
                        ("reinforcement learning", "Sarsa and Q-learning")]:
        page.get_by_role("searchbox").fill(term)
        expect(page.get_by_text(title, exact=False)).to_be_visible(timeout=1800)
        expect(page.get_by_text("Compare images under changing light", exact=True)).not_to_be_visible()
    page.get_by_role("searchbox").fill("no such quiz")
    expect(page.get_by_text("No matching quizzes", exact=False)).to_be_visible()


def test_study_routes():
    from math_trainer.study import ROUTES, NEXT
    ids = {u.id for group in load_units(Path("study")).values() for u in group}
    routes = [key for path in ROUTES.values() for key in path]
    assert set(routes) == ids and len(routes) == len(ids)
    assert NEXT["graph-walks"] == "state-and-horizon"
    assert NEXT["chain-rule"] == "shared-gradients"


def test_release_includes_study(tmp_path, monkeypatch, capsys):
    import sys
    from math_trainer.validate import main
    (tmp_path / "content").symlink_to(Path("content").resolve())
    monkeypatch.setattr(sys, "argv", ["validate", str(tmp_path / "content"), "--release"])
    assert main() == 1
    assert "foundations.json" in capsys.readouterr().err


def test_browse_and_open_path(server, local_page):
    page = local_page
    page.goto(server + "/quizzes")
    page.get_by_text("Linear algebra and fitting", exact=False).first.click()
    expect(page.get_by_text("Singular values and lost information")).to_be_visible(timeout=1200)
    page.goto(server)
    page.get_by_role("searchbox").fill("svd")
    page.get_by_role("link", name="Search the quiz library").click()
    expect(page.get_by_role("searchbox")).to_have_value("svd")
    expect(page.get_by_text("Singular values and lost information")).to_be_visible()
    page.wait_for_load_state("networkidle")
    page.goto(server + "/?topic=counting")
    page.get_by_role("button", name="Quiz", exact=True).click()
    expect(page).to_have_url(server + "/quizzes/graph-walks?topic=counting")
    expect(page.get_by_role("heading", name="Walks and reachable endpoints")).to_be_visible()
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()
