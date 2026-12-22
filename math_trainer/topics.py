"""Public catalogue for guided study. Never render this on a challenge page."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Topic:
    title: str
    icon: str
    description: str
    concept: str
    drill: str


TOPICS = {
    "backpropagation": Topic(
        "Backpropagation", "hub",
        "Trace a loss backwards through a network to see how each weight affects the result.",
        "Combine signals from two outputs", "Differentiate through a shared hidden unit"),
    "gradient-descent": Topic(
        "Gradient descent", "trending_down",
        "Use the slope of a loss to improve a model one step at a time.",
        "Switch from mean loss to summed loss", "Update a weight and recompute the loss"),
    "linear-maps": Topic(
        "Linear maps", "grid_on",
        "Connect the geometry of a matrix transformation to the dimensions of its gradients.",
        "Choose a gradient for a batch of vectors", "Pass a sensitivity through a matrix"),
    "projection": Topic(
        "Projections & PCA", "scatter_plot",
        "Find a direction that keeps as much of a cloud’s variation as possible.",
        "Predict how a rotation changes the error", "Calculate the variance of a projection"),
    "regression": Topic(
        "Weighted regression", "show_chart",
        "Fit a model when some measurements are more reliable than others.",
        "Predict when a step will overshoot", "Update two parameters of a quadratic loss"),
    "logistic-regression": Topic(
        "Logistic regression", "ssid_chart",
        "Translate a linear score into a probability and measure the cost of a confident mistake.",
        "Compare two equally accurate classifiers", "Calculate log loss and its derivative"),
    "risk-decision": Topic(
        "Decision costs", "balance",
        "Use a predicted probability and the costs of two mistakes to choose an action.",
        "Compare accuracy with time saved", "Find the cutoff for merging records"),
    "filter-fit": Topic(
        "Linear filters", "graphic_eq",
        "Combine noisy measurements to recover a signal using their shared variation.",
        "Decide whether a second microphone helps", "Compute output power from time lags"),
    "online-update": Topic(
        "Online updates", "waves",
        "Adapt a predictor to new observations without keeping the whole recording.",
        "Predict the effect of rescaling an input", "Correct two weights from one sample"),
    "linear-flow": Topic(
        "Linear systems", "multiline_chart",
        "Resolve motion into independent directions and predict where a trajectory will go.",
        "Predict which paths settle at the origin", "Resolve a state along two eigenvectors"),
    "invariance": Topic(
        "Invariant sets", "gesture",
        "Test whether motion along a curve keeps a system inside a constraint.",
        "Choose a command that keeps a scanner on track", "Differentiate a moving constraint"),
    "rank": Topic(
        "Rank & identifiability", "view_column",
        "Decide what the data tell you when several sets of weights fit equally well.",
        "Separate the effects of two motors", "Predict with dependent features"),
    "counting": Topic(
        "Counting paths & states", "alt_route",
        "Build discrete maths from a robot walk. Count possible histories and decide what to remember.",
        "Decide when histories can share a state", "Count commands that reach a target"),
    "conditioning": Topic(
        "Conditional probability", "call_split",
        "Use prior rates and new evidence to update a prediction.",
        "Interpret a factory alarm", "Predict a job’s duration after a flag"),
    "sampling": Topic(
        "Sampling & aliasing", "equalizer",
        "Find which signals become indistinguishable after sampling.",
        "Recognise false stripes in an image", "Find a lower frequency with identical samples"),
    "bellman": Topic(
        "Bellman backups", "account_tree",
        "Work backwards from future costs to choose an action under uncertainty.",
        "Decide whether to buy a reading", "Plan two cycles with an uncertain backlog"),
}

RELATED = {
    "backpropagation": "shared-gradients",
    "gradient-descent": "curvature",
    "linear-maps": "basis-change",
    "projection": "svd",
    "regression": "orthogonal-fit",
    "logistic-regression": "decision-costs",
    "risk-decision": "decision-costs",
    "filter-fit": "covariance-and-prediction",
    "online-update": "shared-features",
    "linear-flow": "ode-modes",
    "invariance": "chain-rule",
    "rank": "elimination",
    "counting": "graph-walks",
    "conditioning": "conditional-means",
    "sampling": "fourier-bins",
    "bellman": "state-and-horizon",
}

# Other quizzes which directly rehearse the decision in a reserved transfer.
EXTRA_GUIDANCE = {
    "projection": ("spectrum", "distance-and-features", "latent-semantics"),
    "filter-fit": ("conditional-means", "gaussian-conditioning"),
    "regression": ("likelihood-and-loss", "averages-and-approximation", "tail-bounds",
                   "metric-fit", "shared-noise", "line-fit"),
    "risk-decision": ("outcome-mass",),
    "linear-flow": ("spectrum", "jordan-chains", "oscillators"),
    "online-update": ("shared-gradients",),
}
