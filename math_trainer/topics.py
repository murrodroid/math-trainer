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
}
