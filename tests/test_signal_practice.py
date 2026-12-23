"""Every signal chapter has direct practice, mixed practice and a separate transfer."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
from random import Random

from playwright.sync_api import expect

from math_trainer.catalogue import INDEX, MEMBERS, SIGNALS
from math_trainer.rotation import Rotation, evidence, generate, issue
from math_trainer.signal_book import BOOK
from math_trainer.store import Store

NOW = datetime(2026, 12, 24, tzinfo=timezone.utc)


def test_signal_banks():
    from math_trainer.signal_practice import validate

    assert validate() == (640, 2048, 32)
    assert set(SIGNALS.values()) == BOOK.keys()
    for key in SIGNALS:
        assert key in MEMBERS["signals"]
        assert INDEX[key][0] == "signals"


def test_calculations_cycle_through_methods_then_parameters(monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", Random(39).getrandbits)
    for key in SIGNALS:
        rows, seen, methods = [], set(), []
        for i in range(65):
            a = generate(key, key, "calculations", rows, NOW)
            assert a.form == (i % 2)*2
            assert a.task == issue(key, a.form, a.seed)
            assert a.repeat == (i >= 8)
            assert (a.task.ask in seen) == (i >= 64)
            assert a.reasoning not in methods[-3:]
            if not i % 8:
                methods.clear()
            assert a.reasoning not in methods
            methods.append(a.reasoning)
            seen.add(a.task.ask)
            rows.append(replace(a, result="independent"))
        assert evidence(rows).attempts == 8


def test_signal_skips_and_ratings_survive_restarts(tmp_path):
    db = tmp_path / "practice.db"
    key = "signal-rls"
    log = Rotation(Store(db))
    a = log.focus(key, "calculations", NOW)
    b = log.focus(key, "intuition", NOW)
    seen, rated, methods = set(), set(), []
    for i in range(64):
        now = NOW + timedelta(minutes=i)
        log = Rotation(Store(db))
        assert log.focus(key, a.mode, now) == a
        assert log.focus(key, b.mode, now) == b
        assert a.task.ask not in seen
        assert a.reasoning not in methods[-3:]
        assert a.repeat == (a.reasoning in rated)
        seen.add(a.task.ask)
        methods.append(a.reasoning)
        if i % 3:
            for event in ("compare", "yes", "yes"):
                a = log.act(a, event, now)
            rated.add(a.reasoning)
        a = log.fresh(a, now)
    assert all(len(set(methods[i:i+8])) == 8 for i in range(0, 64, 8))
    assert evidence(log.history()[key]).attempts == len(rated)


def test_chapter_tab_connections(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(server + "/learn/signals/kalman")
    nav = page.get_by_role("navigation", name="Main")
    expect(nav.get_by_role("link", name="Calculations")).to_have_attribute("href", "/calculations?skill=signal-kalman")
    page.get_by_role("link", name="Try intuition", exact=True).click()
    prompt = page.locator(".task-text").inner_text()
    expect(page.get_by_label("Your answer")).to_have_count(0)
    page.get_by_role("button", name="Learn", exact=True).click()
    panel = page.locator(".learn-panel")
    expect(panel.get_by_role("link", name="Open full lesson")).to_have_attribute("href", "/learn/signals/kalman")
    expect(panel.get_by_text(BOOK["kalman"].title, exact=True)).to_be_visible()
    page.get_by_role("button", name="Close Learn").click()
    nav.get_by_role("link", name="Calculations").click()
    page.get_by_label("Your answer").fill("-99999999")
    page.get_by_role("button", name="Check answer").click()
    expect(page.get_by_text("Try again.", exact=False)).to_be_visible()
    page.get_by_role("button", name="Compare on paper").click()
    expect(page.locator(".success")).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    nav.get_by_role("link", name="Intuition").click()
    expect(page.locator(".task-text")).to_have_text(prompt)
    expect(nav.get_by_role("link", name="Learn")).to_have_attribute("href", "/learn/signals/kalman")


def test_mixed_and_focused_share_one_rating_per_method(tmp_path, monkeypatch):
    # Reproducibly create parallel checkpoints before either can influence selection.
    monkeypatch.setattr("math_trainer.rotation.randbits", lambda _: 42)
    key = "signal-dft"
    for first in ("mixed", "focused"):
        log = Rotation(Store(tmp_path / (first + ".db")))
        direct = log.focus(key, "calculations", NOW)
        mixed = log.begin(key, NOW)
        assert direct.reasoning == mixed.reasoning and direct.reasoning
        mixed = log.move(mixed, "commit", NOW)
        tasks = [("mixed", mixed, log.move), ("focused", direct, log.act)]
        for label, a, step in sorted(tasks, key=lambda x: x[0] != first):
            for event in ("compare", "yes", "yes"):
                a = step(a, event, NOW)
            assert a.repeat == (label != first)
        assert evidence(log.history()[key]).attempts == 1


def test_new_chapter_links_and_subjects(server, local_page):
    page = local_page
    page.goto(server + "/?q=RLS")
    title = BOOK["rls"].title
    page.get_by_role("link", name=title, exact=True).click()
    expect(page.get_by_role("link", name="Open lesson")).to_have_attribute("href", "/learn/signals/rls")
    page.get_by_role("link", name="Solve a calculation", exact=True).click()
    expect(page.locator(".task-text")).to_be_visible()
    page.goto(server + "/learn?field=signals&subject=sp-lms")
    expect(page.get_by_role("link", name=title, exact=True)).to_be_visible()
    page.get_by_role("button", name="Mixed practice for Adaptive filters").click()
    expect(page).to_have_url(server + "/work")
    expect(page.locator(".learn-panel")).to_have_count(0)
    expect(page.get_by_text(title, exact=True)).to_have_count(0)


def test_mixed_solution_is_help_for_open_calculation(tmp_path, monkeypatch):
    monkeypatch.setattr("math_trainer.rotation.randbits", lambda _: 42)
    key = "signal-dft"
    log = Rotation(Store(tmp_path / "help.db"))
    direct = log.focus(key, "calculations", NOW)
    mixed = log.begin(key, NOW)
    assert direct.task == mixed.task
    for event in ("commit", "compare"):
        mixed = log.move(mixed, event, NOW + timedelta(seconds=1))
    for event in ("correct", "yes", "yes"):
        direct = log.act(direct, event, NOW + timedelta(seconds=2))
    assert direct.result == "assisted"
    for event in ("yes", "yes"):
        mixed = log.move(mixed, event, NOW + timedelta(seconds=3))
    assert mixed.repeat and mixed.setup and mixed.method is None and mixed.work
    redo = log.begin(key, NOW + timedelta(seconds=4), redo=mixed.id)
    assert redo.named and redo.task == mixed.task


def test_inline_signal_chapter_marks_prerequisite_work(server, local_page):
    page = local_page
    page.goto(server + "/intuition?skill=fourier-bins")
    expect(page.locator(".task-text")).to_be_visible()
    other = page.context.new_page()
    other.goto(server + "/calculations?skill=signal-sampling")
    other.get_by_role("button", name="Learn", exact=True).click()
    expect(other.locator(".learn-panel")).to_be_visible()
    page.get_by_role("button", name="Compare my reasoning").click()
    page.get_by_role("button", name="I explained it").click()
    expect(page.get_by_text("Reasoning · Needs review")).to_be_visible()
    other.close()
