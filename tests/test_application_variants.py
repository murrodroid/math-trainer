"""Author checks for the extra application prompts."""

import random

import pytest

from math_trainer import application_notes, application_variants
from math_trainer.maths import render_math


@pytest.mark.parametrize("key", application_notes.NOTES)
def test_application_variants(key):
    for form in (1, 2, 3):
        prompts = set()
        targets = set()
        for seed in range(32):
            item = application_variants.build(key, form, random.Random(seed))
            assert item == application_variants.build(key, form, random.Random(seed))
            question, target, hint, reasoning = item
            assert question != application_notes.build(key, random.Random(seed))[0]
            assert question != application_notes.NOTES[key][-2]
            if seed < 3:
                for part in (question, hint, reasoning):
                    assert render_math(part).strip()
            prompts.add(question)
            targets.add(target)
            if form == 2:
                assert round(target, 3) == target
            else:
                assert target is None
        assert len(prompts) >= 8
        if form == 2:
            assert len(targets) >= 8


def test_numeric_solutions_satisfy_each_problem():
    """Substitute solutions or enumerate possibilities across the entire parameter grid."""
    for a in range(2, 17):
        for b in range(2, 17):
            answer = {
                key: application_variants._forms(key, a, b)[1][1]
                for key in application_notes.NOTES
            }
            assert a + b - (a + answer["shared-gradients"]) / 4 == a
            assert 8 * (1 - 0.25 * answer["sampled-feedback"]) == -a
            assert 2*a + 4*answer["pid-control"] == a+b
            assert (a*b+b) / (1 + answer["control-effort"]) == b
            h = answer["local-linearisation"]
            assert (a+h)**2 - h*h - a*a == a*b
            percentage = answer["learning-curves"]
            assert a*(100-percentage) + (a+20)*percentage == 100*(a+b)
            assert answer["fourier-bins"] * (a*b) == 64*a*b*b
            assert a * answer["fft-scaling"] == a*b
            assert answer["frequency-filtering"] == sum(t*b for t in (a, -1, 2))
            assert answer["filter-before-decimating"] == max(
                d for d in range(1, 32) if (2*a*b + a) / d > 2*a
            )
            assert answer["spectrograms"] == len(range((b-1)*a)) + 2*a
            pixels = [a]*a + [a+1]*2 + [a+2]*b
            assert answer["image-histograms"] == pixels[(len(pixels)-1)//2]
            assert 2 - 2*answer["image-distance"] == pytest.approx(a/10)
            assert 1 + 2*answer["convolution-or-correlation"] + b == 2*a+1+b
            assert a * (3*answer["shared-kernels"] + 1) == a*(3*b+1)
            n = answer["stride-and-pooling"]
            assert len(range(0, n-a+1, 3)) == b
            assert len(range(0, n-a+2, 3)) == b+1
            assert (a+1)/(a + answer["sequence-counts"] + 2) == 0.25
            assert (a*b + answer["word-representations"]) / (a+1) == b+1
            assert answer["latent-semantics"]**2 + b*b == a*a+b*b
            assert answer["relative-embeddings"]/(a*b) == 0.5
            assert 20*answer["embedding-transfer"]/100 + a == a+b
            assert (b + a*answer["attention-mask"]) / (a+1) == a+b
            assert a*b / answer["attention-heads"]**0.5 == b
            start = a*b+a
            for _ in range(a):
                start = max(start-b, 1)
            assert answer["transformer-context"] == start
            states = {a+b}
            for _ in range(b):
                states |= {s-1 for s in states}
            assert answer["state-and-horizon"] == len(states)
            assert (a+4*b)*0.25 + 0.75*answer["policy-returns"] == a+b
            value = answer["value-and-policy-iteration"]
            assert 0.5*a + 0.5*(a+0.75*value) == pytest.approx(value)
            assert answer["exploring-actions"] / a == 5
            assert a + 0.5*answer["returns-and-bootstraps"] == a+b
            old = answer["on-and-off-policy"]
            assert old + 0.5*(a + 0.5*b - old) == a+b
            assert (answer["multistep-returns"] + 4*a*0.5) * 0.5 == a+b
            assert 2 * (0.125*answer["shared-features"]*2) == a
            assert 0.5*answer["eligibility-traces"] + a == a+b
            assert answer["model-replay"] == sum([1, 1]*a + [0]*b)

            def loss(w):
                return (2*w - (a+b))**2 / 2

            assert answer["replay-targets"] == (loss(a+1)-loss(a-1))/2


def test_contrasts_include_both_sides_and_exact_ties():
    from cmath import exp, pi

    for a in range(2, 17):
        for b in range(2, 17):
            def reasoning(key):
                return application_variants._forms(key, a, b)[2][-1]

            # Count nonzero coefficients directly for both integer and half-bin offsets.
            n = 4*a
            frequency = a + (b % 2)/2
            spectrum = [sum(exp(2j*pi*(frequency-k)*t/n) for t in range(n)) for k in range(n)]
            nonzero = sum(abs(x) > 1e-8 for x in spectrum)
            assert ("every bin" in reasoning("fourier-bins")) == (nonzero == n)
            assert (f"only bin {a}" in reasoning("fourier-bins")) == (nonzero == 1)

            # Each crossing flips the token. Check both possible starting tokens.
            possible = []
            for first in "AB":
                log = (first + ("A" if first == "B" else "B")) * (a+b)
                log = log[:a+b+1]
                if log.count("AB") == a and log.count("BA") == b:
                    possible.append(first + log[-1])
            assert ("impossible" in reasoning("sequence-counts")) == (not possible)
            if len(possible) == 1:
                first, last = possible[0]
                assert f"start at {first} and an end at {last}" in reasoning("sequence-counts")

            # Independently replay the two columns by enumerating every ordered draw.
            records = [(0, True)]*a + [(1, False)]*b
            favourable = sum(flag and reward for _, flag in records for reward, _ in records)
            explanation = application_variants._forms("model-replay", a, b)[0][-1]
            assert f"${favourable}/{len(records)**2}$" in explanation

            def slope(loss):
                return (loss(b+1) - loss(b-1)) / 2

            frozen = slope(lambda w: (w - a - b/2)**2 / 2)
            tied = slope(lambda w: (w - a - w/2)**2 / 2)
            assert f"frozen gradient is ${frozen:g}$" in reasoning("replay-targets")
            assert f"gives ${tied:g}$" in reasoning("replay-targets")
            assert ("agree here" in reasoning("replay-targets")) == (frozen == tied)


def test_rejects_unknown_application_or_form():
    with pytest.raises(KeyError):
        application_variants.build("unknown", 1, random.Random(1))
    with pytest.raises(ValueError):
        application_variants.build("shared-gradients", 0, random.Random(1))
