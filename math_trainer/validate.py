"""Check disclosure in development and curriculum coverage for release."""

import argparse
import re
import sys
from pathlib import Path
from typing import get_args

from .items import Item, Mode, Role, load_bank
from .study import load_units

AREAS = {
    "filter-fit": "mlsp", "online-update": "mlsp",
    "linear-flow": "dynamical-systems", "invariance": "dynamical-systems",
    "risk-decision": "machine-learning",
    "regression": "machine-learning", "projection": "machine-learning",
}
SUPPLEMENTAL = dict.fromkeys(("backpropagation", "linear-maps", "gradient-descent",
                              "logistic-regression", "conditioning", "rank", "counting",
                              "bellman"), "machine-learning") | {"sampling": "mlsp"}
LABS = {"projection.bridge": "covariance", "linear-flow.bridge": "phase",
        "regression.bridge": "descent"}


def disclosure_errors(item: Item) -> list[str]:
    if item.role in ("bridge", "drill"):
        return []
    fields = {"scenario": item.scenario}
    for i, step in enumerate(item.steps[:2]):
        fields[f"steps.{i}.ask"] = step.ask
        for j, hint in enumerate(step.hints):
            fields[f"steps.{i}.hints.{j}"] = hint
    errors = []
    for term in item.method_terms:
        phrase = r"\W+".join(map(re.escape, term.strip().split()))
        pattern = re.compile(rf"(?<!\w){phrase}(?!\w)", re.I)
        for name, value in fields.items():
            if pattern.search(value):
                errors.append(f"{item.family}/{item.role}.json: {name} discloses {term!r}")
    return errors


def validate_bank(bank: dict[str, Item], *, release: bool = False) -> list[str]:
    errors = [error for item in bank.values() for error in disclosure_errors(item)]
    if release:
        slots = {f"{family}.{role}" for family in AREAS for role in get_args(Role)}
        slots.update(f"{family}.{role}" for family in SUPPLEMENTAL for role in ("drill", "bridge"))
        errors.extend(f"missing slot {key}" for key in sorted(slots - bank.keys()))
        errors.extend(f"unexpected slot {key}" for key in sorted(bank.keys() - slots))
        for key, item in bank.items():
            if item.area != (AREAS | SUPPLEMENTAL).get(item.family):
                errors.append(f"{item.family}/{item.role}.json: area does not match curriculum")
            if item.lab != LABS.get(key):
                errors.append(f"{item.family}/{item.role}.json: lab does not match curriculum")
        for mode in get_args(Mode):
            if not any(item.mode == mode for item in bank.values()):
                errors.append(f"missing mode {mode}")
    return errors


def validate_skills(units):
    """Exercise all five builders per reference before integrating the bank."""
    from .catalogue import INDEX, references
    from .checks import check_number
    from .maths import render_math
    from .rotation import issue

    chapters = references(units)
    if chapters.keys() != INDEX.keys() or not units.keys() <= chapters.keys():
        missing = (chapters.keys() ^ INDEX.keys()) | (units.keys() - chapters.keys())
        raise ValueError(f"Check reference coverage for {sorted(missing)}")
    guided = {q.ask for unit in units.values() for q in unit.questions}
    for key, chapter in chapters.items():
        seen = set()
        try:
            for text in chapter:
                if not render_math(text.strip()):
                    raise ValueError("empty reference section")
            for form in range(5):
                task = issue(key, form, seed=27)
                if task.ask in seen or task.ask in guided:
                    raise ValueError(f"form {form} duplicates an existing prompt")
                seen.add(task.ask)
                if not all(render_math(s.strip()) for s in (task.ask, task.hint, task.why)):
                    raise ValueError(f"form {form} is incomplete")
                if task.target is not None and check_number(task.answer, task.target, task.tolerance) != "correct":
                    raise ValueError(f"form {form} rejects its displayed answer")
        except (KeyError, ValueError) as exc:
            raise ValueError(f"{key}: {exc}") from exc
    return len(chapters)


def validate_intuition(units):
    """Render every reasoning task and check the complete Intuition index."""
    from .catalogue import INDEX
    from .intuition import DECKS
    from .maths import render_math
    from .rotation import issue

    expected = {(key, form) for key in INDEX for form in (1, 3)}
    if expected != DECKS.keys():
        raise ValueError(f"Check Intuition coverage for {sorted(expected ^ DECKS.keys())}")
    seen = {q.ask for unit in units.values() for q in unit.questions}
    seen.update(issue(key, 4, seed=27).ask for key in INDEX)
    count = 0
    for (key, form), deck in DECKS.items():
        if len(deck) != 10:
            raise ValueError(f"{key}: Intuition form {form} needs ten questions")
        for i, task in enumerate(deck):
            slot = f"{key}: Intuition form {form}, question {i + 1}"
            if task.ask in seen:
                raise ValueError(f"{slot} duplicates another question")
            seen.add(task.ask)
            if task.target is not None or not all(render_math(t.strip()) for t in (task.ask, task.hint, task.why)):
                raise ValueError(f"{slot} needs a verbal prompt, hint and explanation")
            count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    try:
        bank = load_bank(args.root)
        if args.release:
            groups = load_units(args.root.parent / "study")
            units = [u for group in groups.values() for u in group]
            by_key = {u.id: u for u in units}
            count = validate_skills(by_key)
            from . import calculations, learn_coverage, signal_book, signal_coverage, signal_practice
            additions = learn_coverage.validate() + signal_coverage.validate()
            examples = calculations.validate()
            readings = signal_book.validate()
            verbal, numeric, reserved = signal_practice.validate()
            questions = validate_intuition(by_key)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    errors = validate_bank(bank, release=args.release)
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"Validated {len(bank)} exercise(s).")
    if args.release:
        print(f"Validated {len(units)} quizzes with {sum(len(u.questions) for u in units)} questions.")
        print(f"Validated {count} references and sampled {count * 5} problem forms.")
        print(f"Validated {readings} signal processing chapters.")
        print(f"Checked {verbal} signal reasoning tasks, {numeric} calculations and {reserved} delayed checks.")
        print(f"Validated {additions} additional Learn sections.")
        print(f"Validated {examples} further calculation examples.")
        print(f"Validated {questions} Intuition slots including one example per generated group.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
