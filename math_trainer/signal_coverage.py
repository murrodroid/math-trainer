"""Practice requirements for the signal guide, keyed by chapter slug."""

from . import signal_extra_adaptive, signal_extra_basics, signal_extra_inference, signal_extra_sparse
from .maths import render_math


BANKS = (signal_extra_basics, signal_extra_adaptive, signal_extra_sparse, signal_extra_inference)
LESSONS = {slug: entry for bank in BANKS for slug, entry in bank.LESSONS.items()}


def validate():
    from .signal_book import BOOK

    if LESSONS.keys() != BOOK.keys() or sum(len(bank.LESSONS) for bank in BANKS) != len(BOOK):
        raise ValueError("Check signal Learn coverage against the guide")
    count = 0
    for slug, (gap, entries) in LESSONS.items():
        headings = {title for title, _ in BOOK[slug].sections}
        if not gap.strip() or not entries:
            raise ValueError(f"{slug} needs a gap summary and teaching sections")
        for heading, paragraph in entries:
            if not heading.strip() or heading in headings or not render_math(paragraph.strip()):
                raise ValueError(f"{slug} has a repeated heading or incomplete section")
            headings.add(heading)
            count += 1
    return count


def audit():
    from .signal_book import BOOK, GROUPS

    lines = ["""# Signal processing Learn audit

We compared each original chapter with its 20 Intuition prompts and eight
calculation types. Across the guide that covers 640 reasoning prompts and
256 calculation types. Each calculation type has eight sets of numbers.
We counted a method once and checked the reasoning with representative examples.

The middle column records what was missing or implicit. The links open the
new sections when [Math Trainer is running](../README.md). Read the earlier
chapters and the linked maths skills for background. The same explanations
are available through Learn during practice. The review assesses what the
guide explains. Transfer to unfamiliar problems still needs learner testing."""]
    for group, slugs in GROUPS.items():
        lines.extend(["", f"## {group}", "", "| Chapter | Gaps found | New explanations |", "| --- | --- | --- |"])
        for slug in slugs:
            gap, sections = LESSONS[slug]
            url = f"http://127.0.0.1:8080/learn/signals/{slug}"
            links = [f"[{title}]({url}#topic-{i})" for i, (title, _) in enumerate(sections, 1)]
            lines.append(f"| [{BOOK[slug].title}]({url}) | {gap} | {' · '.join(links)} |")
    return "\n".join(lines) + "\n"
