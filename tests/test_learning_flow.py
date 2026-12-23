from pathlib import Path

import pytest
from playwright.sync_api import expect

from math_trainer.items import load_bank
from math_trainer.practice import Event, advance, learner_view, start
from math_trainer.study import load_units
from math_trainer.topics import RELATED, TOPICS


def test_first_move_every_challenge():
    for item in load_bank(Path("content")).values():
        if item.role in ("bridge", "drill"):
            continue
        a = advance(item, start(item), Event("commit"))
        view = learner_view(item, a)
        assert "first mathematical step" in view["first_step"]
        assert "reference" not in view
        for action in (Event("commit"), Event("compare"), Event("rate", "correct")):
            a = advance(item, a, action)
        assert any("first step" in c for c in learner_view(item, a)["criteria"])


def test_prerequisites_valid():
    from math_trainer.paths import PATHS, destination
    units = {u.id: u for group in load_units(Path("study")).values() for u in group}
    assert PATHS.keys() == TOPICS.keys()
    for topic, steps in PATHS.items():
        assert steps[-1] == RELATED[topic]
        assert len(set(steps)) == len(steps) >= 2
        for key in steps:
            assert key in units or key in TOPICS
            assert destination(topic, key) == topic
    assert destination("bogus", "svd") is None
    assert destination("bellman", "svd") is None


def test_phone_topic_navigation(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(server)
    page.get_by_text("Browse topics by field").click()
    page.get_by_role("combobox").first.click()
    page.get_by_role("option", name="Probability and statistics", exact=True).click()
    expect(page.get_by_text("Probability and statistics", exact=True)).to_be_visible()
    page.get_by_role("link", name="Weighted regression", exact=True).click()
    expect(page.get_by_role("heading", name="Weighted regression")).to_be_visible()
    expect(page.get_by_role("button", name="Quiz", exact=True)).to_be_in_viewport()
    page.reload()
    expect(page.get_by_role("heading", name="Weighted regression")).to_be_visible()
    page.get_by_role("button", name="Guided scenario", exact=True).click()
    page.get_by_role("button", name="End session").click()
    expect(page.get_by_role("heading", name="Weighted regression")).to_be_visible()


def test_topic_or_quiz_search(server, local_page):
    page = local_page
    page.goto(server)
    search = page.get_by_role("searchbox")
    quiz_link = page.get_by_role("link", name="Search the quiz library")
    search.fill("sampling")
    expect(quiz_link).to_be_visible()
    page.get_by_role("button", name="Sampling & aliasing").click()
    expect(page.get_by_role("button", name="Quiz", exact=True)).to_have_accessible_description(
        "Read a spectrum and its phase")
    page.get_by_role("link", name="Choose a topic").click()
    search.fill("Weighted regression")
    expect(quiz_link).not_to_be_visible()
    expect(page.get_by_role("button", name="Weighted regression")).to_be_visible()
    search.fill("no topic like this")
    expect(page.get_by_role("button", name="Clear search", exact=True)).to_be_visible()
    expect(quiz_link).not_to_be_visible()


def test_topic_progress_needs_a_selection(server, local_page):
    page = local_page
    title = TOPICS["backpropagation"].title
    page.goto(server + "/learn/backpropagation")
    page.get_by_text("Check your understanding", exact=True).click()
    page.locator("button.choice").nth(1).click()
    expect(page.get_by_role("status")).to_contain_text("Correct.")
    page.get_by_role("link", name="Related quiz").click()
    page.get_by_role("button", name="Show choices").click()
    expect(page.locator("button.choice").first).to_be_visible()
    page.goto(server)
    learn = page.get_by_role("button", name="Learn", exact=True)
    quiz = page.get_by_role("button", name="Quiz", exact=True)
    expect(page.get_by_text("Check passed", exact=False)).to_have_count(0)
    expect(quiz).to_have_count(0)
    page.get_by_role("searchbox").fill(title)
    page.get_by_role("button", name=title, exact=True).click()
    expect(learn).to_contain_text("Check passed")
    expect(quiz).to_contain_text("Resume")
    page.get_by_role("link", name="Choose a topic").click()
    page.get_by_role("searchbox").fill(title)
    expect(page.get_by_role("button", name=title)).to_be_visible()
    expect(page.get_by_text("Check passed", exact=False)).to_have_count(0)
    expect(quiz).to_have_count(0)


@pytest.mark.parametrize(("topic", "lesson", "quiz", "related", "paper"), [
    ("backpropagation", "Linear maps", "chain-rule", "shared-gradients", "One hidden value"),
    ("bellman", "Counting paths & states", "conditional-means", "state-and-horizon", "A computing service"),
])
def test_prerequisite_route(server, local_page, topic, lesson, quiz, related, paper):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(f"{server}/?topic={topic}")
    page.get_by_text("Prerequisites", exact=True).click()
    page.get_by_role("link", name=lesson, exact=True).click()
    expect(page.get_by_role("heading", name=lesson, exact=True)).to_be_visible()
    page.wait_for_load_state("networkidle")
    page.reload()
    for key in (quiz, related):
        page.locator(f'a[href*="/quizzes/{key}?topic={topic}"]').first.click()
        expect(page).to_have_url(f"{server}/quizzes/{key}?topic={topic}")
        expect(page.get_by_text("Question 1 of 3")).to_be_visible()
        page.wait_for_load_state("networkidle")
        page.reload()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("button", name="Apply on paper", exact=True).first.click()
    expect(page).to_have_url(server + "/practice")
    expect(page.get_by_text(paper, exact=False)).to_be_visible()


def test_confirm_abandon_in_both_places(server, local_page):
    page = local_page
    page.goto(server + "/session")
    page.get_by_role("button", name="Start 10 minutes").click()
    page.get_by_role("button", name="I have an answer").click()
    expect(page.get_by_text("first mathematical step", exact=False)).to_be_visible()
    page.get_by_role("button", name="End session").click()
    page.get_by_role("button", name="Keep practising").click()
    expect(page.get_by_text("first mathematical step", exact=False)).to_be_visible()
    page.get_by_role("button", name="Save and leave").click()
    expect(page.get_by_text("related help", exact=False)).to_be_visible()
    page.get_by_role("button", name="End session").click()
    page.get_by_role("button", name="Abandon exercise").click()
    expect(page.get_by_role("heading", name="Choose a topic")).to_be_visible()
    page.wait_for_load_state("networkidle")
    expect(page.get_by_role("button", name="Resume", exact=True)).not_to_be_visible()


def test_quiz_help_and_retry(server, local_page):
    page = local_page
    page.goto(server + "/quizzes/event-dependence")
    unit = next(u for u in load_units(Path("study"))["statistics"] if u.id == "event-dependence")
    start = unit.idea.split("$")[0][:24]
    assert start not in page.locator("main").inner_text()
    page.get_by_text("Optional scratchpad").click()
    page.get_by_label("Scratchpad").fill("my idea")
    page.get_by_role("button", name="Show principle").click()
    expect(page.get_by_label("Scratchpad")).to_have_value("my idea")
    expect(page.get_by_text(start, exact=False)).to_be_visible()
    page.reload()
    expect(page.get_by_text("Help used this run", exact=False)).to_be_visible()
    page.get_by_role("button", name="Show choices").click()
    options = page.locator("button.choice")
    expect(options).to_have_count(3)
    original = options.all_inner_texts()
    page.locator("button.choice").nth(1).click()
    page.get_by_role("button", name="Next question").click()
    page.get_by_label("Your answer").fill("100")
    page.get_by_role("button", name="Check answer").click()
    page.get_by_role("button", name="Worked example", exact=True).click()
    page.get_by_role("button", name="Compare on paper").click()
    page.get_by_role("button", name="Next question").click()
    page.get_by_role("button", name="Compare on paper").click()
    page.get_by_role("button", name="See results").click()
    expect(page.get_by_text("1 of 2 correct on the first try")).to_be_visible()
    expect(page.get_by_text("1 missed", exact=False)).to_be_visible()
    expect(page.get_by_text("Help used this run", exact=False)).to_be_visible()
    page.get_by_role("button", name="Retry quiz", exact=True).click()
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()
    assert "Help used this run" not in page.locator("main").inner_text()
    expect(page.get_by_text("Previous run", exact=False)).to_be_visible()
    page.get_by_role("button", name="Show choices").click()
    expect(options).to_have_count(3)
    retry = options.all_inner_texts()
    assert sorted(retry) == sorted(original)
    assert retry[1] != original[1]
    page.reload()
    expect(options).to_have_text(retry)
    options.nth(retry.index(original[0])).click()
    expect(page.get_by_role("status")).to_contain_text(unit.questions[0].hint[0])
    options.nth(retry.index(original[1])).click()
    expect(page.get_by_text("Correct after a retry.", exact=True)).to_be_visible()


def test_new_cost_family_and_context(server, local_page):
    page = local_page
    for topic in ("logistic-regression", "risk-decision"):
        page.goto(f"{server}/?topic={topic}")
        page.get_by_role("button", name="Quiz", exact=True).click()
        expect(page).to_have_url(server + f"/quizzes/decision-costs?topic={topic}")
        page.get_by_role("link", name="Back to topic", exact=True).click()
        expect(page).to_have_url(f"{server}/?topic={topic}")
        expect(page.get_by_role("heading", name=TOPICS[topic].title)).to_be_visible()
        page.wait_for_load_state("networkidle")
    page.goto(server + "/quizzes/svd?topic=bogus")
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()
    assert not page.get_by_role("button", name="Apply on paper").count()


def test_clean_guided_followup_and_resume(server, local_page):
    page = local_page
    page.goto(server + "/?topic=counting")
    page.get_by_role("button", name="Guided drill", exact=True).click()
    for _ in range(2):
        page.get_by_role("button", name="I have an answer").click()
        page.get_by_role("button", name="Compare", exact=True).click()
        page.get_by_role("button", name="Met the criteria").click()
    page.get_by_role("button", name="Mixed session").click()
    page.get_by_role("button", name="Start 10 minutes").click()
    for stage in range(4):
        if stage != 1:
            page.get_by_role("button", name="I have an answer").click()
            if stage == 0:
                page.get_by_role("button", name="I have an answer").click()
            page.get_by_role("button", name="Compare", exact=True).click()
        page.get_by_role("button", name="Met the criteria").click()
    expect(page.get_by_text("Revisit this decision", exact=False)).to_be_visible()
    page.goto(server)
    page.get_by_role("link", name="Continue session").click()
    page.get_by_role("button", name="Next exercise").click()
    expect(page.get_by_text("Goal", exact=True)).to_be_visible()


def test_quiz_without_successor_can_review(server, local_page):
    page = local_page
    page.goto(server + "/quizzes/potential-work")
    for i in range(3):
        page.get_by_role("button", name="Compare on paper").click()
        page.get_by_role("button", name="Next question" if i < 2 else "See results").click()
    page.get_by_text("Review answers").click()
    expect(page.get_by_text("1 · Compared on paper")).to_be_visible()
    expect(page.get_by_role("button", name="Next quiz")).to_have_count(0)
    page.get_by_role("button", name="Retry quiz", exact=True).click()
    expect(page.get_by_text("Question 1 of 3")).to_be_visible()


def test_quiz_followup_uses_available_practice(tmp_path, local_page):
    from dataclasses import replace
    from datetime import datetime, timezone
    from conftest import running_server
    from math_trainer.store import QuizProgress, Store
    from math_trainer.validate import AREAS

    page = local_page
    bank = load_bank(Path("content"))
    db = Store(tmp_path / "follow.db")
    for units in load_units(Path("study")).values():
        for unit in units:
            if unit.id in ("potential-work", "shared-gradients"):
                db.save_quiz(unit, QuizProgress(screen="summary", results=("first",) * 3))
    with running_server(db.path) as server:
        page.goto(server + "/quizzes/potential-work")
        mixed = page.locator("article").get_by_role("link", name="Mixed session")
        expect(mixed).to_be_visible()
        now = datetime.now(timezone.utc)
        for family in AREAS:
            session = db.begin(None, 5, now, item=bank[f"{family}.case"])
            stages = {phase: replace(stage, result="independent")
                      for phase, stage in session.attempt.stages.items()}
            completed = replace(session.attempt, screen="finished", stages=stages)
            db.end(db.save(replace(session, attempt=completed), session.version, now), now)
        page.reload()
        expect(page.get_by_text("Review answers")).to_be_visible()
        expect(mixed).to_have_count(0)
        expect(page.get_by_text("Practise choosing", exact=False)).to_have_count(0)
        db.begin(None, 5, now, item=bank["backpropagation.drill"], quick=True)
        for route in ("potential-work", "shared-gradients?topic=backpropagation"):
            page.goto(server + "/quizzes/" + route)
            expect(page.get_by_text("Resume your unfinished exercise", exact=False)).to_be_visible()
            expect(page.get_by_role("button", name="Apply on paper")).to_have_count(0)
            expect(mixed).to_have_count(0)
        page.get_by_role("link", name="Resume exercise", exact=True).click()
        expect(page.get_by_text("One hidden value", exact=False)).to_be_visible()


def test_revealing_guidance_in_a_previously_open_tab(tmp_path, local_page):
    from dataclasses import replace
    from test_review import NOW, DAY
    from conftest import running_server
    from math_trainer.store import Store

    bank = load_bank(Path("content"))
    db = Store(tmp_path / "help.db")
    with running_server(db.path) as server:
        local_page.goto(server + "/quizzes/svd")
        local_page.get_by_role("button", name="Show principle").click()
        expect(local_page.get_by_role("button", name="Close help")).to_be_visible()
        session = db.begin(None, 5, NOW, item=bank["projection.contrast"])
        completed = replace(session.attempt, screen="finished")
        db.end(db.save(replace(session, attempt=completed), session.version, NOW), NOW)
        db.begin(None, 5, NOW + 3 * DAY, item=bank["projection.transfer"])
        assert db.history()[0].guided_at is None
        local_page.get_by_role("button", name="Close help").click()
        local_page.get_by_role("button", name="Worked example", exact=True).click()
        expect(local_page.get_by_role("button", name="Close help")).to_be_visible()
        assert db.history()[0].guided_at is not None


def test_risk_schedule():
    from datetime import timedelta
    from test_review import NOW, done
    from math_trainer.review import choose, summary
    from math_trainer.store import Session
    bank = {k: v for k, v in load_bank(Path("content")).items() if v.family == "risk-decision"}
    history = []
    for day, role in [(0, "case"), (1, "contrast"), (4, "transfer")]:
        stamp = NOW + timedelta(days=day)
        if day:
            assert choose(bank, history, Session(None, 5), stamp - timedelta(seconds=1)) is None
        assert choose(bank, history, Session(None, 5), stamp).role == role
        assert not summary(history)
        history.append(done(role, day, name="risk-decision"))
    assert summary(history) == {"risk-decision": (True, True)}


def test_mapped_and_unrelated_reading(tmp_path, local_page):
    """Check direct URLs and a second tab against actual pending contrast records."""
    from dataclasses import replace
    from test_review import NOW
    from conftest import running_server
    from math_trainer.store import Store

    bank = load_bank(Path("content"))
    db = Store(tmp_path / "topics.db")
    families = ("online-update", "linear-flow", "regression", "risk-decision")
    for topic in families:
        item = bank[f"{topic}.contrast"]
        session = db.begin(None, 5, NOW, item=item)
        completed = replace(session.attempt, screen="finished")
        db.end(db.save(replace(session, attempt=completed), session.version, NOW), NOW)

    def primed():
        return {r.attempt.item_id.split(".")[0] for r in db.history() if r.guided_at}

    with running_server(db.path) as server:
        local_page.goto(server)
        tab = local_page.context.new_page()
        tab.goto(server + "/quizzes/graph-walks")
        tab.goto(server + "/quizzes/curvature")
        assert not primed()
        tab.goto(server + "/quizzes/spectrum")
        assert primed() == {"linear-flow"}
        tab.goto(server + "/quizzes/shared-gradients")
        assert primed() == {"linear-flow", "online-update"}
        tab.goto(server + "/quizzes/decision-costs?topic=logistic-regression")
        assert primed() == {"risk-decision", "linear-flow", "online-update"}
        tab.goto(server + "/quizzes/tail-bounds")
        assert primed() == set(families)
        tab.close()
