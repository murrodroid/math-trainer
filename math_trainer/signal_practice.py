"""Signal practice uses independent rotations of methods and of their numerical data."""

from collections import Counter
from math import isfinite

from . import (signal_practice_adaptive, signal_practice_basics, signal_practice_inference,
               signal_practice_sparse)
from .catalogue import SIGNALS
from .signal_book import BOOK


BANKS = (signal_practice_basics, signal_practice_adaptive, signal_practice_sparse, signal_practice_inference)
SOURCE = {slug: bank for bank in BANKS for slug in bank.VERBAL}


def build(key, form, seed):
    slug = SIGNALS[key]
    bank = SOURCE[slug]
    if form in (0, 2):
        example, index = divmod(seed % 32, 4)
        return bank.calculations(slug, example + 1)[2*form + index]
    if form in (1, 3):
        ask, hint, why = bank.VERBAL[slug][5*(form-1) + seed % 10]
    elif form == 4:
        ask, hint, why = bank.TRANSFER[slug]
    else:
        raise ValueError("Invalid signal problem form")
    return ask, None, hint, why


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
            if a.form in (0, 2) and (form is not None or a.mode == "calculations"):
                counts[a.form, a.seed % 32] += 1
                last.append((a.form, a.seed % 4))
    if form is None:
        form = 2 if last and last[-1][0] == 0 else 0

    def priority(index):
        visits = sum(counts[form, index + 4*i] for i in range(8))
        return visits, (form, index) in last[-3:], rng.random()

    index = min(range(4), key=priority)
    seen = {a.seed % 32 for a in rows if a.form == form}
    seed = min(range(index, 32, 4), key=lambda s: (counts[form, s], s in seen, rng.random()))
    return form, seed


def validate():
    """Exhaust the finite domain, including the reserved item and every displayed answer."""
    from .checks import check_number
    from .maths import render_math
    from .rotation import issue

    if set(SOURCE) != BOOK.keys() or sum(len(bank.VERBAL) for bank in BANKS) != len(BOOK):
        raise ValueError("Check signal practice coverage")
    seen = {c.question for c in BOOK.values()}
    counts = [0, 0, 0]
    for key, slug in SIGNALS.items():
        bank = SOURCE[slug]
        if len(bank.VERBAL[slug]) != 20 or bank.TRANSFER.keys() != bank.VERBAL.keys():
            raise ValueError(f"{key} needs 20 reasoning tasks and a transfer")
        if any(len(bank.calculations(slug, n)) != 8 for n in range(1, 9)):
            raise ValueError(f"{key} needs eight calculation types")
        targets = {i: set() for i in range(8)}
        for form, size in enumerate((32, 10, 32, 10, 1)):
            for seed in range(size):
                a = issue(key, form, seed)
                label = f"{key} form {form} seed {seed}"
                if a.ask in seen or not all(render_math(t.strip()) for t in (a.ask, a.hint, a.why)):
                    raise ValueError(f"{label} is incomplete or duplicated")
                seen.add(a.ask)
                if form in (0, 2):
                    if not isfinite(a.target) or check_number(a.answer, a.target, a.tolerance) != "correct":
                        raise ValueError(f"{label} rejects its answer")
                    targets[2*form + seed%4].add(float(a.answer))
                    counts[1] += 1
                else:
                    counts[2 if form == 4 else 0] += 1
        if any(len(values) != 8 for values in targets.values()):
            raise ValueError(f"{key} needs eight distinct answers per calculation")
    return tuple(counts)
