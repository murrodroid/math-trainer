"""Cross-check the contributor guide, public examples and live quiz links."""

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from math_trainer.items import Item
from math_trainer.study import ROUTES, load_units
from math_trainer.topics import TOPICS


def test_local_links():
    pages = [*Path(".").glob("*.md"), *Path("docs").rglob("*.md")]
    for page in pages:
        for href in re.findall(r"\]\(([^)]+)\)", page.read_text()):
            url = urlsplit(href)
            if url.scheme:
                continue
            target = page.parent / unquote(url.path) if url.path else page
            assert target.exists(), (page, href)
            if url.fragment:
                headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
                anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                assert unquote(url.fragment) in anchors, (page, href)


def test_example_matches_bank():
    text = Path("docs/examples/filter-fit.md").read_text()
    example = json.loads(text.split("```json")[1].split("```")[0])
    assert Item.model_validate(example) == Item.model_validate_json(
        Path("content/filter-fit/case.json").read_text())


def test_playable_index():
    curriculum = Path("docs/curriculum.md").read_text()
    ids = re.findall(r"127\.0\.0\.1:8080/quizzes/([\w-]+)", curriculum)
    assert ids == [key for path in ROUTES.values() for key in path]
    audit = Path("docs/curriculum-audit.md").read_text()
    additions = re.findall(r"\[([\w-]+)\]\(http://127\.0\.0\.1:8080/quizzes/([\w-]+)\)", audit)
    assert len(additions) == len(set(additions)) == 46
    assert all(label == key and key in ids for label, key in additions)
    for group in load_units(Path("study")).values():
        for unit in group:
            assert f"[{unit.title}](http://127.0.0.1:8080/quizzes/{unit.id})" in curriculum
    for key in re.findall(r"127\.0\.0\.1:8080/learn/([\w-]+)", curriculum):
        assert key in TOPICS
