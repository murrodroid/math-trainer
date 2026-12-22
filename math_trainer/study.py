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
        "quantifiers", "counterexamples", "functions-and-sets", "induction", "pigeonhole",
        "overlap", "relations", "congruences", "polynomial-division", "graph-walks"),
    "Linear algebra and fitting": (
        "elimination", "basis-change", "adjoints", "orthogonal-fit", "matrix-structure",
        "spectrum", "spectral-bounds", "svd", "polar-factors"),
    "Calculus and optimisation": (
        "limits", "chain-rule", "shared-gradients", "taylor-error", "curvature"),
    "Integration and vector fields": ("change-of-variables", "fields"),
    "Differential equations and control": (
        "ode-modes", "sampled-feedback", "pid-control", "control-effort", "local-linearisation"),
    "Probability and counting": (
        "event-dependence", "finite-sampling", "count-models", "waiting-times", "order-statistics"),
    "Expectations and uncertainty": (
        "transformed-variables", "sums-of-variables", "gaussian-radius", "conditional-means",
        "sums-and-variation", "averages-and-approximation", "tail-bounds", "covariance-and-prediction"),
    "Machine learning and evaluation": (
        "likelihood-and-loss", "naive-bayes", "softmax", "validation-design", "paired-errors",
        "decision-costs", "ranking-and-calibration", "distance-and-features", "tree-splits",
        "regularisation", "ensembles-and-variance"),
    "Unsupervised learning": ("clusters-and-mixtures", "density-and-alerts"),
    "Signals and sampling": (
        "complex-roots", "fourier-modes", "fourier-bins", "frequency-filtering",
        "filter-before-decimating", "spectrograms"),
    "Image processing": (
        "image-distance", "convolution-or-correlation", "shared-kernels", "stride-and-pooling"),
    "Text representations and attention": (
        "word-representations", "latent-semantics", "relative-embeddings", "attention-mask"),
    "Planning and reinforcement learning": (
        "state-and-horizon", "value-and-policy-iteration", "exploring-actions",
        "returns-and-bootstraps", "on-and-off-policy", "multistep-returns", "shared-features",
        "eligibility-traces", "replay-targets"),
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
