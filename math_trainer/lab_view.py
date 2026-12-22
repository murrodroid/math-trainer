"""Only instantiated after a meaning prediction or an explicit pass."""

from math import radians

from nicegui import ui

from .diagrams import GOLD, INK, _dot, _path
from .labs import descent, flow, variance


def _plot(bounds, labels, curves, markers):
    left, right, low, high = bounds

    def position(x, y):
        return 42 + (x-left) * 376 / (right-left), 168 - (y-low) * 146 / (high-low)

    svg = ['<svg viewBox="0 0 450 210" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">']
    for value in sorted({low, high, 0}):
        y = position(left, value)[1]
        svg.append(_path([(42, y), (418, y)], "#80958b" if value == 0 else "#ccd7cf", 1))
        svg.append(f'<text x="30" y="{y+5}" text-anchor="end">{value}</text>')
    for x, label in labels:
        svg.append(f'<text x="{position(x, low)[0]}" y="193" text-anchor="middle">{label}</text>')
    for points, colour in curves:
        svg.append(_path([position(x, y) for x, y in points], colour, 3))
    for x, y, colour in markers:
        svg.append(_dot(*position(x, y), 5, colour))
    return "".join(svg) + "</svg>"


def _covariance(c, angle):
    value = variance(c, radians(angle))
    curve = [(a, variance(c, radians(a))) for a in range(-90, 91)]
    chart = _plot((-90, 90, 0, 4), [(a, f"{a}°") for a in range(-90, 91, 45)],
                  [(curve, INK)], [(angle, value, GOLD)])
    return chart, (f"At {angle:g}° the retained variance is {value:.2f} and the error is {4-value:.2f}. "
                   f"At −45° and 45° the variances are {2-c:.2f} and {2+c:.2f}.")


def _phase(b):
    paths = [([flow(b, (1, y), i / 40) for i in range(81)], colour)
             for y, colour in [(0, INK), (.5, GOLD)]]
    chart = _plot((0, 1, 0, 4), [(0, "0"), (.5, "0.5"), (1, "1")], paths,
                  [(*path[-1], colour) for path, colour in paths])
    x, y = paths[1][0][-1]
    return chart, (f"From (1, 0) to ({x:.2f}, 0) along the axis. "
                   f"From (1, 0.5) to ({x:.2f}, {y:.2f}) off the axis. Dots mark time 2.")


def _descent(eta):
    values = descent(eta, (1, 1), 6)
    paths = [([(n, p[i]) for n, p in enumerate(values)], colour)
             for i, colour in enumerate((INK, GOLD))]
    chart = _plot((0, 6, -3, 3), [(n, n) for n in range(7)], paths,
                  [(x, y, colour) for path, colour in paths for x, y in path])
    return chart, (f"The first coordinate multiplies by {1-eta:.2f} and the second by {1-4*eta:.2f}. "
                   f"After six steps the point is ({values[-1][0]:.3f}, {values[-1][1]:.3f}).")


LABS = {
    "covariance": ("Variance by direction", _covariance,
                   [("Covariance", -1.5, 1.5, .1, 1), ("Angle in degrees", -90, 90, 5, 45)]),
    "phase": ("Paths in the x–y plane", _phase, [("Vertical rate", -1, 1, .1, 0)]),
    "descent": ("First (green) and second (orange) coordinates by step", _descent,
                [("Step size", 0, .55, .01, .5)]),
}


def render_lab(lab: str):
    title, model, parameters = LABS[lab]
    sliders = []
    with ui.element("section").classes("lab"):
        ui.label(title).classes("rating")
        plot = ui.html()
        readout = ui.label().classes("readout").props("aria-live=polite")

        def update():
            svg, text = model(*(slider.value for slider in sliders))
            plot.set_content(svg)
            readout.set_text(text)

        for label, low, high, step, default in parameters:
            text = ui.label().classes("note")
            slider = ui.slider(min=low, max=high, step=step, value=default, on_change=update)
            slider.props(f'aria-label="{label}"')
            text.bind_text_from(slider, "value", lambda value, name=label: f"{name} · {value:g}")
            sliders.append(slider)
        update()
