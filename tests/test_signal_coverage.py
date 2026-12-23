"""Audit the signal guide against both practice modes and the reserved items."""

from pathlib import Path

from math_trainer import signal_book, signal_practice


def test_signal_coverage():
    from math_trainer import signal_coverage

    assert signal_coverage.validate() == sum(len(s) for _, s in signal_coverage.LESSONS.values())
    assert Path("docs/signal-learn-audit.md").read_text() == signal_coverage.audit()
    for slug, (_, sections) in signal_coverage.LESSONS.items():
        bank = signal_practice.SOURCE[slug]
        for heading, _ in sections:
            assert slug in signal_book.search(heading)
        prompts = [q for q, *_ in bank.VERBAL[slug]]
        prompts.extend(q for n in range(1, 9) for q, *_ in bank.calculations(slug, n))
        prompts.append(bank.TRANSFER[slug][0])
        text = " ".join(f"{h} {p}" for h, p in sections)
        assert not any(prompt in text for prompt in prompts), slug
