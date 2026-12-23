"""Reading order, search and connections between signal processing and skill practice."""

import re
import unicodedata

from . import signal_adaptive, signal_basics, signal_coverage, signal_inference, signal_sparse
from .maths import render_math


GROUPS = {
    "Signals and systems": ("sampling", "periodicity", "lti"),
    "Fourier analysis and filtering": ("fourier-series", "fourier-transform", "reconstruction",
                                       "dft", "convolution", "filters", "stft"),
    "Estimation and linear prediction": ("random-signals", "estimation", "least-squares", "constraints", "wiener"),
    "Adaptive filters": ("lms", "nlms", "rls"),
    "Sparse signals and source separation": ("sparsity", "pursuit", "shrinkage", "k-svd", "nmf", "ica"),
    "Inference and tracking": ("bayesian", "em", "state-space", "hmm", "kalman"),
    "Nonlinear regression": ("kernels", "kernel-ridge", "svr"),
}
BOOK = {k: v for source in (signal_basics, signal_adaptive, signal_sparse, signal_inference)
        for k, v in source.CHAPTERS.items()}
GROUP = {k: name for name, keys in GROUPS.items() for k in keys}
TERMS = {
    "sampling": "quantization quantisation ADC DAC aliasing clipping",
    "periodicity": "complex exponentials phasors",
    "lti": "linear time invariant convolution LTI",
    "fourier-transform": "CTFT DTFT continuous time Fourier transform",
    "reconstruction": "Nyquist Shannon sinc interpolation aliasing decimation",
    "dft": "discrete Fourier transform FFT fast Fourier transform zero padding",
    "filters": "difference equations poles zeros frequency response",
    "stft": "short time Fourier transform window hop overlap add",
    "random-signals": "autocorrelation power spectral density PSD WSS random processes stationarity",
    "estimation": "maximum likelihood MLE Cramer Rao Fisher information",
    "wiener": "MMSE LMMSE",
    "lms": "least mean squares",
    "nlms": "normalized least mean squares",
    "sparsity": "sparse coding LASSO basis pursuit",
    "pursuit": "OMP",
    "shrinkage": "threshold ISTA FISTA proximal gradient",
    "nmf": "non negative matrix factorization",
    "ica": "whitening FastICA",
    "em": "expectation maximization GMM",
    "kernels": "RKHS reproducing kernel Hilbert space",
    "kernel-ridge": "KRR",
}


def _words(text):
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", text.casefold()))


def search(query):
    term = _words(query)
    if not term:
        return []
    hits = []
    for key, chapter in BOOK.items():
        labels = [key, chapter.title, GROUP[key], TERMS.get(key, ""), *(h for h, _ in chapter.sections)]
        gap, sections = signal_coverage.LESSONS[key]
        labels.extend([gap, *(heading for heading, _ in sections)])
        if GROUP[key] == "Adaptive filters":
            labels.append("adaptive filtering")
        words = _words(" ".join(["digital signal processing DSP", *labels]))
        if term in words.split() or (len(term) > 3 and term in words):
            hits.append(key)
    return hits


def validate():
    from .catalogue import INDEX
    if list(BOOK) != [k for keys in GROUPS.values() for k in keys]:
        raise ValueError("Check signal chapter order and coverage")
    for key, c in BOOK.items():
        if not c.related or not set(c.related) <= INDEX.keys() or len(c.sections) < 3 or len(c.example) < 2:
            raise ValueError(f"{key} needs related skills, derivations and a worked example")
        fields = [c.title, c.intro, *c.example, c.pitfall, c.question, c.answer]
        fields.extend(t for section in c.sections for t in section)
        for field in fields:
            if not render_math(field.strip()):
                raise ValueError(f"{key} has an empty section")
    return len(BOOK)
