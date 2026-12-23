"""Direct Calculations groups numerical examples by the step being practised."""

from collections import Counter
from functools import lru_cache
from math import isfinite

from . import calc_algebra, calc_analysis, calc_ml, calc_systems
from .catalogue import INDEX, SIGNALS
from .rotation import CALCULATION_BASE as BASE, Task, issue

BANKS = (calc_algebra, calc_analysis, calc_ml, calc_systems)
SOURCE = {key: bank for bank in BANKS for key in bank.AUDIT}


def method(form, seed):
    return f"calculation-{2*form + seed%4}"


def draw_calculation(rows, views, rng, *, form=None):
    """The named tab advances only on its own visits. Mixed sessions use their own history."""
    counts = Counter()
    last = []
    if views:
        for f, seed, visits in views:
            counts[f, seed] = visits
            last.append((f, seed % 4))
    else:
        for a in rows:
            if a.form in (0, 2) and (form is not None or (a.mode == "calculations" and a.reasoning)):
                counts[a.form, a.seed % 32] += 1
                last.append((a.form, a.seed % 4))
    if form is None:
        form = 2 if last and last[-1][0] == 0 else 0

    def priority(index):
        visits = sum(counts[form, index + 4*i] for i in range(8))
        return visits, (form, index) in last[-3:], rng.random()

    index = min(range(4), key=priority)
    seen = {a.seed % 32 for a in rows if a.form == form and a.reasoning}
    seed = min(range(index, 32, 4), key=lambda s: (counts[form, s], s in seen, rng.random()))
    return form, seed


def original_group(key, form):
    return "calculation-4" if form == 2 and SOURCE[key].AUDIT[key][1] else "calculation-0"


@lru_cache(maxsize=None)
def originals(key, form):
    """Select eight different examples, interleaving both generators for merged pairs."""
    forms = (0, 2) if not SOURCE[key].AUDIT[key][1] else (form,)
    examples = {}
    for seed in range(128):
        for f in forms:
            task = issue(key, f, seed)
            examples.setdefault(float(task.answer), task)
            if len(examples) == 8:
                return tuple(examples.values())
    raise ValueError(f"{key} form {form} lacks distinct examples")


def build(key, form, seed):
    example, slot = divmod(seed - BASE, 4)
    if slot == 0 and (form == 0 or SOURCE[key].AUDIT[key][1]):
        return originals(key, form)[example]
    # The first three additions complete form zero. A merged pair frees all of form two.
    index = slot - 1 if form == 0 else 3 + slot - bool(SOURCE[key].AUDIT[key][1])
    return Task(*SOURCE[key].extra(key, example + 1)[index])


def validate():
    from .checks import check_number
    from .maths import render_math

    if SOURCE.keys() != INDEX.keys() - SIGNALS.keys() or sum(len(b.AUDIT) for b in BANKS) != len(SOURCE):
        raise ValueError("Check calculation coverage")
    total = 0
    for key, bank in SOURCE.items():
        seen = {issue(key, 4, 0).ask}
        expected = 8 - sum(map(bool, bank.AUDIT[key]))
        if any(len(bank.extra(key, n)) != expected for n in range(1, 9)):
            raise ValueError(f"{key} needs {expected} additions")
        for form in (0, 2):
            for slot in range(4):
                answers = set()
                for n in range(8):
                    task = issue(key, form, BASE + 4*n + slot)
                    label = f"{key} form {form} slot {slot} example {n+1}"
                    if task.ask in seen or not all(render_math(t.strip()) for t in (task.ask, task.hint, task.why)):
                        raise ValueError(f"{label} duplicated or incomplete")
                    if not isfinite(task.target) or check_number(task.answer, task.target, task.tolerance) != "correct":
                        raise ValueError(f"{label} rejects {task.answer}")
                    seen.add(task.ask)
                    answers.add(float(task.answer))
                    total += 1
                if len(answers) != 8:
                    raise ValueError(f"{key} form {form} slot {slot} needs eight distinct results")
    return total


def audit():
    rows = []
    before = 0
    for key in INDEX:
        if key in SIGNALS:
            continue
        first, second = SOURCE[key].AUDIT[key]
        count = 1 + bool(second)
        before += count
        prompts = {issue(key, f, seed).ask for f in (0, 2) for seed in range(128)}
        rows.append(f"| [{key}](http://127.0.0.1:8080/calculations?skill={key}) | {len(prompts)} | "
                    f"{first} | {second or 'Same demand'} | {count} | {8-count} | 8 |")
    return f"""# Calculation variety audit

The {len(rows)} skills outside the signal processing guide originally covered {before} calculation types.
The expansion adds {8*len(rows)-before}, for {8*len(rows)} in total. Each now rotates through eight types.

We compared both original calculation generators per skill. A different unknown counts
when it requires a different step, such as solving backwards for a missing input. Changes of
numbers, wording or setting alone count together. The classifications are editorial judgements.
Totals count types within each skill. Related skills can share mathematics.
For example, the two block-product questions use the same dimension rule,
even though one divides where the other multiplies.
Text counts sample seeds 0 through 127 for each original form.

The [rotation](learning-design.md#skill-practice) keeps eight numerical examples per type.
The [coverage tests](../tests/test_calculation_variety.py) compare this table with the live bank.

| Skill | Original texts sampled | First demand | Second demand | Before | Added | Now |
| --- | ---: | --- | --- | ---: | ---: | ---: |
""" + "\n".join(rows) + "\n"
