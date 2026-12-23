"""Small geometric experiments for the algebra reference, with a paper prediction gate."""

from collections.abc import Callable
from dataclasses import dataclass
from math import cos, hypot, radians, sin
from pathlib import Path

from nicegui import ui

from . import learn_panel
from .diagrams import GOLD, INK

Point = tuple[float, float]
ORIGIN = (0, 0)


def _number(value):
    return f"{round(value, 2) or 0:g}".replace("-", "−")


def _pair(p):
    return f"({_number(p[0])}, {_number(p[1])})"


def _unit(degrees):
    return cos(radians(degrees)), sin(radians(degrees))


def _scale(s, p):
    return s * p[0], s * p[1]


def _line(a, b, colour=INK, dashed=False):
    style = ' stroke-dasharray=".13 .1"' if dashed else ""
    return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
            f'stroke="{colour}" stroke-width=".08"{style}/>')


def _point(p, colour=INK):
    return (f'<circle cx="{p[0]}" cy="{p[1]}" r=".12" fill="{colour}" '
            'stroke="var(--surface)" stroke-width=".035"/>')


def _plane(*marks, vertical="y"):
    # Positive y points up. One grid spacing equals one unit on either axis.
    lines = []
    for n in range(-3, 4):
        colour = "#80978c" if n == 0 else "var(--grid)"
        lines.append(f'<path d="M -3.4 {n} H 3.4 M {n} -3.4 V 3.4" stroke="{colour}" stroke-width=".025"/>')
    return ('<svg viewBox="0 0 300 288" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<g transform="translate(150 144) scale(37 -37)">'
            + "".join(lines) + "".join(marks) + '</g>'
            '<g fill="var(--prose)" font-size="13" text-anchor="middle">'
            f'<text x="288" y="149">x</text><text x="150" y="13">{vertical}</text>'
            '<text x="39" y="284">−3</text><text x="150" y="284">0</text>'
            '<text x="261" y="284">3</text></g></svg>')


def _stretch(a, b, angle):
    u, v = _scale(a, _unit(angle)), _scale(b, _unit(angle + 90))
    if a and b:
        image = (f'<ellipse rx="{a}" ry="{b}" transform="rotate({angle})" '
                 f'fill="var(--pine)" fill-opacity=".09" stroke="{INK}" stroke-width=".075"/>')
    else:
        end = u if a else v
        image = _line(_scale(-1, end), end)
    svg = _plane(image, '<circle r="1" stroke="var(--muted)" stroke-width=".045" '
                        'stroke-dasharray=".12 .1" fill="none"/>',
                 _line(ORIGIN, u), _line(ORIGIN, v, GOLD), _point(u), _point(v, GOLD))
    return svg, (f"Singular values {_number(max(a, b))}, {_number(min(a, b))} · rank {int(a > 0) + int(b > 0)}. "
                 f"The horizontal and vertical unit vectors land at {_pair(u)} and {_pair(v)}, respectively.")


def _project(angle, y):
    u = _unit(angle)
    source = (1, y)
    foot = _scale(u[0] + y * u[1], u)
    distance = hypot(1 - foot[0], y - foot[1])
    svg = _plane(_line(_scale(-3.3, u), _scale(3.3, u), "#80978c"),
                 _line(ORIGIN, foot), _line(foot, source, GOLD, True),
                 _point(source, GOLD), _point(foot))
    return svg, (f"Closest point {_pair(foot)} · distance {_number(distance)}. "
                 f"The dashed residual from that point to {_pair(source)} has zero dot product with the line direction.")


def _eigen(angle, k):
    x = _unit(angle)
    image = (2 * x[0], k * x[1])
    svg = _plane(_line(_scale(-3, x), _scale(3, x), "#80978c", True),
                 _line(ORIGIN, image, GOLD), _line(ORIGIN, x), _point(x), _point(image, GOLD))
    if angle % 90 and k != 2:
        result = "The vector changes line."
    else:
        result = f"The input is an eigenvector with eigenvalue {_number(k if angle % 180 else 2)}."
    return svg, f"Input {_pair(x)} · output {_pair(image)}. {result}"


def _span(x, y):
    a, b = (1, 0), (x, y)
    shape = (f'<polygon points="0,0 1,0 {1+x},{y} {x},{y}" fill="var(--pine)" fill-opacity=".12" '
             f'stroke="{INK}" stroke-width=".045" stroke-dasharray=".1 .1"/>')
    svg = _plane(shape, _line(ORIGIN, a), _line(ORIGIN, b, GOLD), _point(a), _point(b, GOLD))
    return svg, (f"Second column {_pair(b)} · determinant {_number(y)} · area {_number(abs(y))} "
                 f"· rank {1 + int(y != 0)}.")


def _quadratic(k, x):
    # q(x, 1) = x² + 2x + k, tangent at the chosen abscissa.
    def q(t):
        return t*t + 2*t + k

    slope = 2 * (x + 1)
    points = " ".join(f"{i/100},{q(i/100)}" for i in range(-225, 26, 5))
    svg = _plane(f'<polyline points="{points}" stroke="{INK}" stroke-width=".08" fill="none"/>',
                 _line((x, 0), (x, q(x)), "var(--muted)", True),
                 _line((x-.3, q(x)-.3*slope), (x+.3, q(x)+.3*slope), GOLD),
                 _point((x, q(x)), GOLD), vertical="q(x, 1)")
    kind = "positive definite" if k > 1 else "indefinite" if k < 1 else "positive semidefinite and singular"
    return svg, (f"At x = {_number(x)}, q(x, 1) = {_number(q(x))} with tangent slope {_number(slope)}. "
                 f"The full form is {kind}.")


@dataclass(frozen=True)
class Experiment:
    reference: str
    title: str
    predict: str
    draw: Callable[..., tuple[str, str]]
    controls: tuple[tuple[str, float, float, float, float], ...]
    interpret: str
    reason: str


STRETCH = Experiment(
    "svd",
    "Transform the unit circle",
    "Stretch the horizontal axis by 2 and the vertical axis by 1. Rotate the result by 30°. "
    "Sketch the image of the circle. What shape survives if the vertical factor falls to zero?",
    _stretch, (("Horizontal stretch", 0, 3, .25, 2), ("Vertical stretch", 0, 3, .25, 1),
               ("Rotation in degrees", 0, 180, 5, 30)),
    "Compare the image with the dashed unit circle. Can rotation recover a lost dimension?",
    "Each positive stretch gives one independent column. With one zero stretch the image of the circle "
    "is a line segment, and with two it is a point. Rotation preserves lengths and rank. "
    "For this map the singular values are the two stretch factors in descending order.")
PROJECT = Experiment(
    "orthogonal-fit",
    "Find the closest point",
    "A line through the origin starts horizontal. At what angle will the point (1, 1) lie on the line? "
    "At what angle will its closest point be the origin?",
    _project, (("Line angle in degrees", -90, 90, 5, 0), ("Point height", -2, 2, .25, 1)),
    "Change the point height. Why does moving away from the foot along the line always increase the distance?",
    "For (1, 1), the line at 45° contains the point. At −45° the line is perpendicular to (1, 1). "
    "For any point, the residual at the foot is perpendicular to the line. Moving a distance d along it "
    "adds d² to the squared distance by Pythagoras.")
EIGEN = Experiment(
    "eigenvectors",
    "Track a direction",
    "A map sends (x, y) to (2x, ky). For k = −1, which lines through the origin stay on themselves? "
    "Predict what changes at k = 2.",
    _eigen, (("Input angle in degrees", 0, 180, 5, 40), ("Vertical factor k", -2, 2, .25, -1)),
    "Set the input angle to 90° and move k through zero. Does an eigenvector need to point the same way after the map?",
    "A nonzero input v is an eigenvector when its output is λv. A negative λ reverses direction and λ = 0 "
    "sends v to the origin. With distinct diagonal entries only the two coordinate axes are invariant lines. "
    "At k = 2 every line through the origin is invariant.")
SPAN = Experiment(
    "span",
    "Move a column",
    "Start with columns (1, 0) and (1, 1). Move the second tip horizontally, then vertically. "
    "Which motion can make the columns lose a dimension?",
    _span, (("Second column x", -2, 2, .25, 1), ("Second column y", -2, 2, .25, 1)),
    "Cross the horizontal axis. Why does the determinant change sign while area stays nonnegative?",
    "Subtracting x times the first column from (x, y) gives (0, y). The signed height y is the determinant "
    "and its magnitude is the area for this unit base. Only at y = 0 does the span shrink to a line.")
QUADRATIC = Experiment(
    "positive-definite",
    "Inspect a quadratic form",
    "Consider q(x, y) = x² + 2xy + ky². Hold y = 1. Where is the minimum along this slice? "
    "Predict when it first touches zero as k drops from 2.",
    _quadratic, (("Coefficient k", 0, 2, .25, 1.5), ("Position x", -2.25, .25, .25, -1.5)),
    "The vertical axis shows q(x, 1). Why can this slice and the line y = 0 settle the sign of the whole form?",
    "For y ≠ 0, q(x, y) = y²q(x/y, 1). The slice equals (x + 1)² + k − 1, so its minimum is k − 1 "
    "at x = −1. Along y = 0 the value is x². Hence k > 1 gives strict positivity away from the origin. "
    "At k = 1 the whole line x = −y has value zero, and below 1 both signs occur.")

LABS = {
    key: lab
    for lab, keys in (
        (STRETCH, ("linear-maps", "svd", "matrix-norms", "polar-factors")),
        (PROJECT, ("vectors", "orthogonality", "orthogonal-fit", "qr")),
        (EIGEN, ("spectrum", "eigenvectors", "diagonalisation", "normal-matrices")),
        (SPAN, ("span", "determinants", "rank-nullity", "basis-change", "elimination")),
        (QUADRATIC, ("positive-definite", "cholesky", "matrix-calculus")),
    )
    for key in keys
}


def render(key, chapters, guidance):
    """Offer an ungraded paper prediction before constructing any controls or results."""
    lab = LABS[key]
    ui.add_css(Path(__file__).with_name("algebra_labs.css"))

    @ui.refreshable
    def activity(opened=False):
        if not opened:
            with ui.row().classes("actions"):
                def reveal():
                    guidance(key)
                    activity.refresh(True)

                ui.button("I have a prediction", on_click=reveal).props("unelevated no-caps")
                ui.button("Skip prediction", on_click=reveal).props("flat no-caps")
            return

        with ui.element("div").classes("geometry-display"):
            chart = ui.html()
            with ui.element("div"):
                sliders = []
                reading = ui.label().classes("geometry-reading").props("role=status")

                def update():
                    svg, text = lab.draw(*(slider.value for slider in sliders))
                    chart.set_content(svg)
                    reading.set_text(text)

                for name, low, high, step, default in lab.controls:
                    label = ui.label().classes("note")
                    slider = ui.slider(min=low, max=high, step=step, value=default, on_change=update)
                    slider.props(f'aria-label="{name}"')
                    label.bind_text_from(slider, "value", lambda value, name=name: f"{name} · {_number(value)}")
                    sliders.append(slider)
                update()
        ui.label(lab.interpret)

        def explain():
            guidance(key)
            explanation.set_text(lab.reason)
            show.delete()

        explanation = ui.label().classes("geometry-reason")
        with ui.row().classes("actions"):
            show = ui.button("Show reasoning", on_click=explain).props("outline no-caps")
            ui.button("Predict again", on_click=lambda: activity.refresh(False)).props("flat no-caps")

    with ui.element("section").classes("lab geometry"):
        ui.label(lab.title).classes("rating").props("role=heading aria-level=3")
        ui.label(lab.predict)
        learn_panel.render(lab.reference, chapters, lambda: guidance(lab.reference))
        activity()
