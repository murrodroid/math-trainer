"""Direct Intuition is a prediction or explanation, never a calculation gate."""

import re

import pytest

from math_trainer.catalogue import INDEX
from math_trainer.intuition import CONTRASTS, DECKS, EXTENSIONS, baseline, question
from math_trainer.maths import render_math
from math_trainer.rotation import Task, issue


def test_all_skills_have_two_verbal_forms_and_replayable_variation():
    calculation = re.compile(r"\b(calculate|compute|derive|prove|evaluate|solve for)\b", re.I)
    for key in INDEX:
        prompts = set()
        for form in (1, 3):
            variants = set()
            for seed in range(max(8, len(DECKS.get((key, form), ())))):
                task = question(key, form, seed)
                assert isinstance(task, Task)
                assert task == question(key, form, seed)
                assert task.target is None
                assert not calculation.search(task.ask), (key, form, task.ask)
                assert task.ask != issue(key, 4, seed).ask
                variants.add(task.ask)
            assert len(variants) >= 2, (key, form)
            assert not prompts & variants
            prompts.update(variants)


def test_every_contrast_has_distinct_matched_feedback_and_renders():
    for (key, form), (hint, first, second) in CONTRASTS.items():
        assert key in INDEX and form in (1, 3)
        assert first[0] != second[0] and first[1] != second[1]
        pair = {Task(ask, None, hint, why) for ask, why in (first, second)}
        if (key, form) in EXTENSIONS:
            assert {baseline(key, form, seed) for seed in range(8)} == pair
        else:
            assert pair <= set(DECKS[key, form])
        for text in (hint, *first, *second):
            assert text.strip() and render_math(text)


def test_least_squares_distinguishes_training_from_unseen_data():
    variants = [question("orthogonal-fit", 1, 10 * n) for n in range(8)]
    training = next(task for task in variants if "training" in task.ask)
    assert "zero" in training.why and "predictor" in training.ask
    assert any("unseen" in task.ask for task in variants)


def test_calculations_and_reserved_questions_are_never_requested():
    for form in (0, 2, 4):
        with pytest.raises(ValueError):
            question("vectors", form, 0)
