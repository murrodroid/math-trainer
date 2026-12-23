"""Reviewed extensions to the original Learn chapters and their coverage index."""

from . import learn_analysis, learn_decisions, learn_foundations, learn_models, learn_systems, signal_coverage
from .catalogue import INDEX, SIGNALS
from .maths import render_math


BANKS = (learn_foundations, learn_analysis, learn_models, learn_systems, learn_decisions)
LESSONS = {key: entry for bank in BANKS for key, entry in bank.LESSONS.items()}


def sections(key):
    if key in SIGNALS:
        return signal_coverage.LESSONS[SIGNALS[key]][1]
    return LESSONS[key][1]


def validate():
    if LESSONS.keys() != INDEX.keys() - SIGNALS.keys() or sum(len(b.LESSONS) for b in BANKS) != len(LESSONS):
        raise ValueError("Check Learn coverage against the skill catalogue")
    count = 0
    for key, (gap, entries) in LESSONS.items():
        headings = {heading for heading, _ in entries}
        if not gap.strip() or len(entries) < 3 or len(headings) != len(entries):
            raise ValueError(f"{key} needs a gap summary and distinct sections")
        for heading, paragraph in entries:
            if not heading.strip() or not render_math(paragraph.strip()):
                raise ValueError(f"{key} has an incomplete Learn section")
            count += 1
    return count


def audit():
    rows = []
    for key in INDEX:
        if key in SIGNALS:
            continue
        gap, entries = LESSONS[key]
        lesson = f"http://127.0.0.1:8080/reference/{key}"
        links = [f"[{title}]({lesson}#topic-{i})" for i, (title, _) in enumerate(entries, 1)]
        rows.append(f"| [{key}]({lesson}) | {gap} | {' · '.join(links)} |")
    return """# Learn coverage audit

For each of the 144 skills outside the signal processing guide we compared the original
lesson against 20 Intuition questions and eight Calculations types. We looked for
missing assumptions, counterexamples, procedures and ways to work backwards.
A numerical change within one procedure counts once. The middle column records
the main gaps we found. The links open the corresponding teaching sections.

The review assumes the [listed prerequisites](skill-index.md) and basic arithmetic.
It is a judgement about what the lessons explain. Tests check the index, rendering
and navigation. Whether learners can transfer these ideas needs observation in use.

| Skill | Previously missing or implicit | New teaching sections |
| --- | --- | --- |
""" + "\n".join(rows) + "\n"
