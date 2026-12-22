"""Small, optional routes from a prerequisite back to the intended application."""

from .topics import RELATED, TOPICS

PREREQUISITES = {
    "backpropagation": ("linear-maps", "chain-rule"),
    "gradient-descent": ("chain-rule", "taylor-error"),
    "linear-maps": ("elimination",),
    "projection": ("basis-change", "spectrum"),
    "regression": ("averages-and-approximation", "metric-fit"),
    "logistic-regression": ("event-dependence", "likelihood-and-loss"),
    "risk-decision": ("conditioning", "conditional-means"),
    "filter-fit": ("conditional-means", "sums-and-variation"),
    "online-update": ("chain-rule", "shared-gradients"),
    "linear-flow": ("basis-change", "spectrum"),
    "invariance": ("ode-modes",),
    "rank": ("functions-and-sets", "rank-nullity"),
    "counting": ("counting-identities", "adjacency"),
    "conditioning": ("event-dependence",),
    "sampling": ("complex-roots", "fourier-modes"),
    "bellman": ("counting", "conditional-means"),
}
PATHS = {key: steps + (RELATED[key],) for key, steps in PREREQUISITES.items()}


def destination(topic, step):
    return topic if step in PATHS.get(topic, ()) else None


def step_url(key, topic=None):
    page = "learn" if key in TOPICS else "quizzes"
    return f"/{page}/{key}" + (f"?topic={topic}" if destination(topic, key) else "")
