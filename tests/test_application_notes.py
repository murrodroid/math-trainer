"""Cross-check application practice, its explanations and unseen situations."""

from pathlib import Path
from random import Random

import pytest

from math_trainer.application_notes import NOTES, build
from math_trainer.maths import render_math
from math_trainer.study import load_units


def test_note_coverage():
    units = load_units(Path("study"))["applications"]
    assert {u.id for u in units} == NOTES.keys()
    assert len({note[4] for note in NOTES.values()}) == len(units)
    for unit in units:
        note = NOTES[unit.id]
        assert isinstance(note, tuple) and len(note) == 6
        assert all(render_math(part.strip()) for part in note)
        assert not any(note[4] == question.ask for question in unit.questions)


def test_control_cost_shows_the_exact_minimum():
    # Drift 13 + 15/2 gives a cost needing seven significant digits.
    _, target, _, solution = build("control-effort", Random(188))
    assert target == 315.1875
    assert f"={target}$" in solution


@pytest.mark.parametrize("key", NOTES)
def test_application_variants(key):
    prompts = set()
    for seed in range(32):
        rng = Random(seed)
        instance = build(key, rng)
        assert instance == build(key, Random(seed))
        ask, target, hint, solution = instance
        prompts.add(ask)
        assert all(render_math(field.strip()) for field in (ask, hint, solution))
        assert target == pytest.approx(independent_answers(seed)[key])
    assert len(prompts) >= 10


def independent_answers(seed):
    """Use a separate route where possible, including direct simulations."""
    from math import cos, exp, hypot, log, pi

    rng = Random(seed)
    a, b = rng.randint(2, 13), rng.randint(2, 15)
    state = b
    for _ in range(2):
        speed = -a * state
        state += 0.25 * speed
    drift = a + b/2
    cost = min((drift + i/8)**2 + 3*(i/8)**2 for i in range(-60, 1))
    first = [1] * (a-1) + [a+1]
    second = [2] * (b-1) + [b-1]
    wrapped = sum(x*y for i, x in enumerate(first) for j, y in enumerate(second)
                  if (i+j) % (a+b-2) == 0)
    rate = 4*b + 40
    sample = cos(2*pi*(rate//2+a)/rate)
    tone = next(f for f in range(rate//2+1) if abs(cos(2*pi*f/rate)-sample) < 1e-10)
    windows = range(0, 4*a+b-2, 2)
    pixels = [0]*a + [1]*b + [2]*5
    logbook = "A"*a + "B"*b + "A"
    east, north = a / hypot(a, b), -b / hypot(a, b)
    two_moves = max(b, a + 0.5*b, a + 0.5*a)
    q_old = 3
    q_new = q_old + (a + (a+b)/2 - q_old)/4
    sarsa_new = q_old + (a + 0.5 - q_old)/4
    trace = 0
    for x in (a, 0, b):
        trace = trace/2 + x
    return {
        "shared-gradients": ((b+1)*(b+1+a) - (b-1)*(b-1+a))/2,
        "sampled-feedback": state,
        "pid-control": ((-a*b) - a*b)/0.25,
        "control-effort": cost,
        "local-linearisation": 1.5*a*0.75*b - (a*b + (a/2)*b - (b/4)*a),
        "learning-curves": (a/20 + b/40)/2,
        "fourier-bins": sum(-2*pi*a/32 for _ in range(b))/pi,
        "fft-scaling": sum(a+3*cos(2*pi*n/(2*b)) for n in range(2*b)),
        "frequency-filtering": wrapped - first[0]*second[0],
        "filter-before-decimating": tone,
        "spectrograms": sum(i+4*a <= 10*a+b for i in range(0, 10*a+b, b)),
        "image-histograms": sum(x <= y for x in pixels for y in pixels)/len(pixels)**2,
        "image-distance": (a/hypot(a, 1)-1/hypot(1, b))**2 + (1/hypot(a, 1)-b/hypot(1, b))**2,
        "convolution-or-correlation": (-a+3*b) - (3*a-b),
        "shared-kernels": sum(1 for _ in range(b) for _ in range(a) for _ in range(4)),
        "stride-and-pooling": len(list(zip(*[iter(windows)]*3))),
        "sequence-counts": sum(x == y for x, y in zip(logbook, logbook[1:]))/(len(logbook)-1),
        "word-representations": (3*a+2*b)/(a+b) + (a-2*b)/(a+b),
        "latent-semantics": sum(t*t for t in (a+b, b, 1)) - (a+b)**2,
        "relative-embeddings": east - north,
        "embedding-transfer": 100*((a+b)/(a+b+2) - a/(a+b+2)),
        "attention-mask": exp(log(b))/(exp(log(a))+exp(log(b))),
        "attention-heads": sum(1 + a*b for _ in range(8)),
        "transformer-context": sum(0 <= i-j < a for i in range(a+b) for j in range(a+b)),
        "state-and-horizon": next(n for n in range(40) if a*n > a*b+b),
        "policy-returns": (a+b) - ((a+b)+b/2)/2,
        "value-and-policy-iteration": two_moves,
        "exploring-actions": b - b*(0.6+0.4/a),
        "returns-and-bootstraps": (1+a/2+2/4) - (1+b/2),
        "on-and-off-policy": q_new - sarsa_new,
        "multistep-returns": (1+0.5+a/4+4/8) - (1+0.5+b/4),
        "shared-features": b - a*b/2,
        "eligibility-traces": 0.25*2*trace,
        "model-replay": 2 - 4*a/(a+b),
        "replay-targets": ((1+max(a, b)/2)-2)**2/2,
    }
