"""One reading unit with an ungraded, paper-friendly self-check."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Chapter:
    title: str
    intro: str
    sections: tuple[tuple[str, str], ...]
    example: tuple[str, ...]
    pitfall: str
    question: str
    answer: str
    related: tuple[str, ...]
