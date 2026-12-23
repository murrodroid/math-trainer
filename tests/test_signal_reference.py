import re
from pathlib import Path

from playwright.sync_api import expect

from math_trainer.catalogue import INDEX
from math_trainer.signal_book import BOOK, GROUPS, search, validate
from math_trainer.store import Store


def test_signal_curriculum():
    assert validate() == 32
    links = re.findall(r"\[([^\]]+)\]\(http://127\.0\.0\.1:8080/learn/signals/([\w-]+)\)",
                       Path("docs/skill-index.md").read_text())
    assert links == [(c.title, key) for key, c in BOOK.items()]
    assert list(BOOK) == [key for group in GROUPS.values() for key in group]
    assert all(chapter.related and set(chapter.related) <= INDEX.keys() for chapter in BOOK.values())
    for term, key in [("adaptive", "lms"), ("Nyquist", "reconstruction"), ("K-SVD", "k-svd"),
                      ("short time Fourier", "stft"), ("ICA", "ica"), ("RLS", "rls"),
                      ("support vector", "svr"), ("DTFT", "fourier-transform"),
                      ("power spectral density", "random-signals"), ("Cramér–Rao", "estimation"),
                      ("adaptive filtering", "rls"), ("Fisher information", "estimation")]:
        assert key in search(term)


def test_signal_reading_is_a_self_check_not_independent_credit(tmp_path):
    db = tmp_path / "store.db"
    store = Store(db)
    store.signal_read("sampling")
    assert store.signal_progress() == {"sampling": None}
    store.signal_read("sampling", False)
    store.signal_read("lms", True)
    store.signal_read("sampling")
    assert list(Store(db).signal_progress().items()) == [("sampling", False), ("lms", True)]
    assert store.lesson_checks() == {}


def test_signal_lesson(server, local_page):
    page = local_page
    page.goto(server + "/learn?field=signals")
    page.get_by_role("link", name=BOOK["sampling"].title, exact=True).first.click()
    expect(page.get_by_role("heading", level=1, name=BOOK["sampling"].title)).to_be_visible()
    expect(page.locator(".signal-answer")).to_have_count(0)
    page.get_by_role("button", name="Compare reasoning").click()
    expect(page.locator(".signal-answer")).to_be_visible()
    page.get_by_role("button", name="Review again").click()
    expect(page.get_by_role("status").filter(has_text="Saved")).to_be_visible()
    page.reload()
    expect(page.locator(".signal-answer")).to_have_count(0)
    page.goto(server + "/learn?field=signals")
    expect(page.locator(".signal-index").get_by_text("Review again", exact=True)).to_be_visible()
    page.get_by_role("searchbox").fill("Kalman")
    page.get_by_role("link", name=BOOK["kalman"].title, exact=True).click()
    expect(page.get_by_role("heading", level=1, name=BOOK["kalman"].title)).to_be_visible()


def test_old_chapter_reveal_only_marks_related_work(server, local_page):
    page = local_page
    page.goto(server + "/learn/signals/sampling")
    expect(page.get_by_role("button", name="Compare reasoning")).to_be_visible()
    related, unrelated = page.context.new_page(), page.context.new_page()
    for tab, key in [(related, "fourier-bins"), (unrelated, "vectors")]:
        tab.goto(server + "/intuition?skill=" + key)
        expect(tab.locator(".task-text")).to_be_visible()
    page.get_by_role("button", name="Compare reasoning").click()
    expect(page.locator(".signal-answer")).to_be_visible()
    for tab, outcome in [(related, "Needs review"), (unrelated, "Independent")]:
        tab.get_by_role("button", name="Compare my reasoning").click()
        tab.get_by_role("button", name="I explained it").click()
        expect(tab.get_by_text("Reasoning · " + outcome)).to_be_visible()
        tab.close()


def test_experiment_extremes_and_known_results():
    from xml.etree import ElementTree
    from math_trainer import signal_labs as labs

    assert len(labs.LABS) == 9
    for slug, (_, _, low, high, _, start, draw) in labs.LABS.items():
        assert slug in BOOK
        for value in (low, start, high):
            svg, report = draw(value)
            assert report and "nan" not in svg
            ElementTree.fromstring(f"<svg>{svg}</svg>")
    assert "100.0%" in labs.spectrum(0)[1]
    assert "0.0%" in labs.spectrum(1)[1]
    assert "0.143" in labs.smoother(.75)[1]
    assert "gain 0.50" in labs.kalman(1)[1]
    assert "dashed 4 Hz" in labs.aliases(8)[1]
    assert "0.0625 V" in labs.quantise(4)[1]
    assert "0.607" in labs.kernel(1)[1]
    assert "0.333" in labs.tracking(.5)[1]
    assert "1.667" in labs.tracking(.5)[1]


def test_mobile_signal_experiment(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 360, "height": 780})
    page.goto(server + "/learn/signals/stft")
    expect(page.locator(".signal-plot")).to_have_count(0)
    page.get_by_role("button", name="I have a prediction").click()
    slider = page.get_by_role("slider", name="Window samples")
    expect(slider).to_be_visible()
    slider.locator('[tabindex="0"]').press("ArrowRight")
    expect(page.locator(".signal-plot [role=status]")).to_contain_text("0.3125 s")
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("button", name="Predict again").click()
    expect(page.locator(".signal-plot")).to_have_count(0)
    page.get_by_role("link", name="Next · " + BOOK["random-signals"].title).click()
    expect(page.get_by_role("heading", level=1, name=BOOK["random-signals"].title)).to_be_visible()
