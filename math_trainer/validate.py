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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    try:
        bank = load_bank(args.root)
        if args.release:
            groups = load_units(args.root.parent / "study")
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    errors = validate_bank(bank, release=args.release)
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"Validated {len(bank)} exercise(s).")
    if args.release:
        units = [u for group in groups.values() for u in group]
        print(f"Validated {len(units)} quizzes with {sum(len(u.questions) for u in units)} questions.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
