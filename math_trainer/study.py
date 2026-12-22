"""Guided checkpoints are separate from delayed evidence of method choice."""

import json
from pathlib import Path

from pydantic import Field, model_validator

from .checks import check_number
from .items import Record, Text

GROUPS = {
    "foundations": "Mathematical foundations",
    "statistics": "Probability & learning",
    "applications": "Signals & decisions",
}

# Follow a mathematical dependency even when the next example changes application.
ROUTES = {
    "Discrete maths and proof": (
        "logic-tables", "quantifiers", "counterexamples", "functions-and-sets", "infinite-lists",
        "induction", "recursive-trees", "relations"),
    "Discrete maths and counting": (
        "pigeonhole", "counting-identities", "overlap", "adjacency", "graph-walks"),
    "Divisibility and polynomials": (
        "euclid", "congruences", "polynomial-division", "polynomial-gcd"),
    "Linear algebra and fitting": (
        "elimination", "determinants", "rank-nullity", "basis-change", "polynomial-bases",
        "orthogonal-fit", "metric-fit", "minimum-norm", "svd"),
    "Linear algebra and matrix structure": (
        "matrix-norms", "adjoints", "matrix-structure", "spectrum", "normal-matrices",
        "spectral-bounds", "cholesky", "polar-factors", "block-products"),
    "Calculus and optimisation": (
        "limits", "level-sets", "chain-rule", "shared-gradients", "taylor-error", "curvature",
        "flat-extrema", "penalty-step"),
    "Integration and vector fields": ("change-of-variables", "fields", "potential-work"),
    "Differential equations and control": (
        "ode-modes", "oscillators", "jordan-chains", "sampled-feedback", "pid-control",
        "control-effort", "local-linearisation"),
    "Probability and counting": (
        "outcome-mass", "event-dependence", "finite-sampling", "count-models", "success-counts",
        "rare-counts", "waiting-times", "hazard", "order-statistics"),
    "Distributions and transformations": (
        "normal-scores", "transformed-variables", "sums-of-variables", "ratios", "gaussian-radius"),
    "Expectations and uncertainty": (
        "conditional-means", "sums-and-variation", "averages-and-approximation", "shared-noise",
        "tail-bounds", "covariance-and-prediction", "gaussian-conditioning"),
    "Machine learning and data preparation": (
        "prediction-time", "data-audit", "array-axes", "line-fit", "likelihood-and-loss",
        "naive-bayes", "softmax", "network-output"),
    "Machine learning and evaluation": (
        "validation-design", "learning-curves", "paired-errors", "decision-costs",
        "ranking-and-calibration", "distance-and-features", "tree-splits", "regularisation",
        "ensembles-and-variance"),
    "Unsupervised learning": (
        "cluster-starts", "clusters-and-mixtures", "mixture-update", "density-and-alerts"),
    "Signals and sampling": (
        "complex-roots", "fourier-modes", "fourier-bins", "fft-scaling", "frequency-filtering",
        "filter-before-decimating", "spectrograms"),
    "Image processing": (
        "image-histograms", "image-distance", "convolution-or-correlation", "shared-kernels",
        "stride-and-pooling"),
    "Text representations and attention": (
        "sequence-counts", "word-representations", "latent-semantics", "relative-embeddings",
        "embedding-transfer", "attention-mask", "attention-heads", "transformer-context"),
    "Planning and reinforcement learning": (
        "state-and-horizon", "policy-returns", "value-and-policy-iteration", "exploring-actions",
        "returns-and-bootstraps", "on-and-off-policy", "multistep-returns", "shared-features",
        "eligibility-traces", "model-replay", "replay-targets"),
}
SUBJECT = {key: title for title, route in ROUTES.items() for key in route}
NEXT = {a: b for route in ROUTES.values() for a, b in zip(route, route[1:])}
NEXT["graph-walks"] = "state-and-horizon"


class Question(Record):
    ask: Text
    choices: list[Text] | None = None
    answer: float | int
    why: Text
    hint: Text | list[Text | None]

    @model_validator(mode="after")
    def check_choices(self):
        if self.choices is not None:
            if len(self.choices) != 3 or len({s.strip() for s in self.choices}) != 3:
                raise ValueError("expected three distinct choices")
            if type(self.answer) is not int or self.answer not in range(3):
                raise ValueError("invalid answer index")
            if (not isinstance(self.hint, list) or len(self.hint) != 3
                    or self.hint[self.answer] is not None or len(set(self.hint)) != 3):
                raise ValueError("each incorrect choice needs its own hint")
        elif not isinstance(self.hint, str):
            raise ValueError("a calculation needs one hint")
        return self

    @property
    def exact(self):
        return round(self.answer, 3) == self.answer

    def check(self, raw):
        if self.choices is not None:
            return "correct" if raw == self.answer else "wrong"
        return check_number(raw, self.answer, 0 if self.exact else .0005)


class Unit(Record):
    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    revision: int = Field(default=1, ge=1)
    title: Text
    source: Text
    idea: Text
    example: Text
    questions: list[Question] = Field(min_length=3, max_length=3)

    def matches(self, query: str, group: str) -> bool:
        keywords = (self.id.replace("-", " "), self.title, self.idea, SUBJECT[self.id], GROUPS[group])
        return query.strip().casefold() in " ".join(keywords).casefold()

    @model_validator(mode="after")
    def check_format(self):
        if sum(q.choices is None for q in self.questions) != 1:
            raise ValueError("each unit needs one calculation and two choices")
        return self


def load_units(root: Path) -> dict[str, list[Unit]]:
    seen = set()
    groups = {}
    for key in GROUPS:
        path = root / f"{key}.json"
        try:
            rows = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(rows, list) or not rows:
                raise ValueError("expected study units")
            groups[key] = []
            for row in rows:
                unit = Unit.model_validate(row)
                if unit.id in seen:
                    raise ValueError(f"duplicate unit {unit.id}")
                seen.add(unit.id)
                groups[key].append(unit)
        except (ValueError, OSError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
    if seen != SUBJECT.keys():
        raise ValueError(f"{root}: check quiz routes for {sorted(seen ^ SUBJECT.keys())}")
    return groups
