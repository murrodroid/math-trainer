from playwright.sync_api import expect

from conftest import running_server


def test_restart_after_hint(tmp_path, local_page):
    path = tmp_path / "learning.db"
    page = local_page
    with running_server(path) as server:
        page.goto(server + "/session")
        page.get_by_role("button", name="Start 10 minutes").click()
        page.get_by_role("button", name="Type here").click()
        page.get_by_label("Scratchpad").fill("a private note")
        page.get_by_role("button", name="Hint", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
        page.goto("about:blank")
    with running_server(path) as server:
        page.goto(server + "/session")
        page.get_by_role("button", name="Resume").click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
        page.get_by_role("button", name="Type here").click()
        expect(page.get_by_label("Scratchpad")).to_have_value("")
        assert b"a private note" not in path.read_bytes()
        page.get_by_role("button", name="End session").click()
        page.get_by_role("button", name="Abandon exercise").click()
        expect(page.get_by_role("heading", name="Choose a topic")).to_be_visible()


def test_delayed_transfer(tmp_path):
    """Run a complete family with all timing under test control."""
    from dataclasses import replace
    from datetime import datetime, timedelta, timezone
    from pathlib import Path

    from math_trainer.items import load_bank
    from math_trainer.practice import Event, advance
    from math_trainer.review import choose, summary
    from math_trainer.store import Session, Store

    bank = {k: v for k, v in load_bank(Path("content")).items() if v.family == "filter-fit"}
    db = Store(tmp_path / "pilot.db")
    day = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for index, role in [(0, "case"), (0, "drill"), (1, "contrast"), (2, "bridge"), (4, "transfer")]:
        now = day + timedelta(days=index)
        assert not summary(db.history())
        if role == "transfer":
            assert not choose(bank, db.history(), Session("mlsp", 5), now - timedelta(seconds=1))
        item = choose(bank, db.history(), Session("mlsp", 5), now)
        assert item.role == role
        session = db.begin("mlsp", 5, now, item=item)
        while session.attempt.screen != "finished":
            a = session.attempt
            if a.screen == "review":
                event = Event("rate", "guess" if (role, a.phase) == ("contrast", "method") else "correct")
            elif a.screen == "ready":
                event = Event("compare")
            elif (role, a.phase) == ("case", "work"):
                event = Event("submit", "100")
            else:
                event = Event("commit")
            updated = advance(item, a, event)
            session = db.save(replace(session, attempt=updated), session.version, now)
        db.end(session, now)
    assert summary(db.history()) == {"filter-fit": (True, True)}


def test_reading_during_review(tmp_path, local_page):
    """Check that reading a directly linked lesson or quiz delays only a pending transfer."""
    from dataclasses import replace
    from datetime import datetime, timezone
    from pathlib import Path

    from math_trainer.items import load_bank
    from math_trainer.store import Store

    path = tmp_path / "reading.db"
    db = Store(path)
    past = datetime(2026, 1, 1, tzinfo=timezone.utc)
    bank = load_bank(Path("content"))
    session = db.begin(None, 5, past, item=bank["projection.contrast"])
    finished = replace(session.attempt, screen="finished")
    saved = db.save(replace(session, attempt=finished), session.version, past)
    db.end(saved, past)
    with running_server(path) as server:
        local_page.goto(server + "/learn/counting")
        assert db.history()[0].guided_at is None
        local_page.goto(server + "/learn/projection")
        first = db.history()[0].guided_at
        assert first is not None
        local_page.goto(server + "/quizzes/svd")
        second = db.history()[0].guided_at
        assert second > first
        local_page.goto(server + "/quizzes/latent-semantics")
        assert db.history()[0].guided_at > second
        local_page.goto(server + "/quizzes")
        assert len(db.history()) == 1
