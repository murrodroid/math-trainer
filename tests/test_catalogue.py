from pathlib import Path

import pytest

from math_trainer.catalogue import FIELDS, MEMBERS, INDEX, PREPARE, APPLICATIONS, ALGEBRA, SIGNALS
from math_trainer.study import SUBJECT
from math_trainer.topics import TOPICS


def test_curriculum_index():
    assert len(FIELDS) == 9
    assert len(ALGEBRA) == 27
    assert set(SUBJECT) <= INDEX.keys()
    assert len(INDEX) == sum(len(keys) for _, subjects in FIELDS.values() for _, keys in subjects.values())
    assert all(keys and set(keys) <= INDEX.keys() for keys in MEMBERS.values())
    assert set(APPLICATIONS) == TOPICS.keys()
    assert all(key in INDEX for key in APPLICATIONS.values())
    assert INDEX[APPLICATIONS["bellman"]][1] == "planning"
    def visit(key, ancestors):
        assert key in INDEX and key not in ancestors
        for other in PREPARE.get(key, ()):
            visit(other, ancestors | {key})
    for key in PREPARE:
        visit(key, set())


def test_linked_material():
    from math_trainer.study import load_units
    from math_trainer.catalogue import references
    units = {u.id: u for group in load_units(Path("study")).values() for u in group}
    chapters = references(units)
    assert chapters.keys() == INDEX.keys()
    for entry in chapters.values():
        assert len(entry) == 7 and all(entry)


def test_release_catches_missing_skill(monkeypatch):
    from math_trainer.algebra_book import BOOK
    from math_trainer.study import load_units
    from math_trainer.validate import validate_skills

    units = {u.id: u for group in load_units(Path("study")).values() for u in group}
    monkeypatch.delitem(BOOK, "vectors")
    with pytest.raises(ValueError, match="vectors"):
        validate_skills(units)


def test_reference_index_matches_reading_order():
    import re
    from math_trainer.catalogue import references
    from math_trainer.study import load_units

    chapters = references({u.id: u for group in load_units(Path("study")).values() for u in group})
    links = re.findall(r"\[([^\]]+)\]\(http://127\.0\.0\.1:8080/reference/([\w-]+)\)",
                       Path("docs/skill-index.md").read_text())
    assert links == [(chapters[key][0], key) for key in INDEX if key not in SIGNALS]
