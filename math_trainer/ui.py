from collections.abc import Callable

from nicegui import app, ui

from .lab_view import render_lab
from .maths import render_math
from .practice import Event

FEEDBACK = {
    "blank": "Enter a number to check it.",
    "invalid": "Use a decimal point or comma, without units or expressions.",
    "wrong": "Outside tolerance.",
    "correct": "Within tolerance. Compare your reasoning next.",
}


def render_attempt(view: dict, dispatch: Callable[[Event], None], mini_tab: Callable[[], None]) -> None:
    screen = view["screen"]
    memory = app.storage.client
    with ui.element("div").classes("sheet"):
        with ui.row().classes("masthead"):
            with ui.row().classes("brand"):
                ui.icon("functions").props("aria-hidden=true")
                ui.label("Math Trainer")
            ui.element("theme-switch")
            if screen != "finished":
                mode = ui.toggle(["On paper", "Type here"], value=memory.get("mode", "On paper"),
                                 on_change=lambda e: memory.update(mode=e.value))
                mode.props("no-caps unelevated")

        if screen == "finished":
            memory.clear()
            _summary(view)
            return

        with ui.element("section").classes("scenario"):
            ui.label("Scenario").classes("eyebrow")
            ui.html(render_math(view["scenario"]))
            if view["earlier"]:
                with ui.element("details"):
                    ui.html("Earlier comparisons", tag="summary")
                    for earlier in view["earlier"]:
                        heading = f"{earlier['phase'].capitalize()} · {earlier['result'].capitalize()}"
                        ui.label(heading).classes("rating")
                        _comparison(earlier)

        phase = view["phase"]
        with ui.element("section").classes("question"):
            title = phase.capitalize() + ("  /  Review" if screen == "review" else "")
            ui.label(title).classes("eyebrow")
            ui.html(render_math(view["ask"]), tag="h1").props("aria-live=polite")
            if "first_step" in view:
                ui.label(view["first_step"]).classes("method-note")
            mini_tab()
            with ui.column().classes("draft").bind_visibility_from(mode, "value", lambda v: v == "Type here"):
                draft = ui.textarea("Scratchpad", value=memory.get(phase, ""),
                                    on_change=lambda e: memory.update({phase: e.value}))
                draft.props('outlined rows=3 autocomplete=off aria-label="Scratchpad"')
                if screen != "prompt":
                    draft.props("readonly")
                ui.label("Optional. Leaving or reloading clears your drafts.").classes("note")

            if screen == "review":
                _review(view, dispatch)
                return
            if "hint" in view:
                ui.html(render_math(view["hint"])).classes("hint").props("role=note")
            if "numeric" in view:
                if screen == "prompt":
                    ui.label("Optional number check. Choose “I have an answer” to skip it.").classes("note")
                with ui.row().classes("number"):
                    field = ui.input(view["numeric"]).props('outlined inputmode=decimal autocomplete=off')
                    ui.button("Check number", on_click=lambda: dispatch(Event("submit", field.value))
                              ).props("outline no-caps")
            if "feedback" in view:
                message = FEEDBACK[view["feedback"]]
                if screen == "ready" and "numeric" in view:
                    message += " Try again for assisted credit. Choose Compare now to mark Work as missed."
                ui.label(message).classes("hint").props("role=status")

            with ui.row().classes("actions"):
                if screen == "ready":
                    ui.button("Compare", on_click=lambda: dispatch(Event("compare"))).props("unelevated no-caps")
                    return
                ui.button("I have an answer", on_click=lambda: dispatch(Event("commit"))).props("unelevated no-caps")
                if view["can_hint"]:
                    ui.button("Hint", on_click=lambda: dispatch(Event("hint"))).props("outline no-caps")
                ui.button("I’m stuck", on_click=lambda: dispatch(Event("pass"))).props("flat no-caps")


def _comparison(view: dict) -> None:
    ui.html(render_math(view["reference"]))
    with ui.element("ul"):
        for criterion in view["criteria"]:
            ui.html(render_math(criterion), tag="li")
    ui.html(render_math("Watch for this. " + view["pitfall"])).classes("hint")


def _review(view: dict, dispatch: Callable[[Event], None]) -> None:
    ui.label("Compare your reasoning").classes("eyebrow")
    _comparison(view)
    if "lab" in view:
        render_lab(view["lab"])
    if view["passed"] or view["check"] == "wrong":
        ui.label("This stage counts as missed.").classes("note")
        ui.button("Continue", on_click=lambda: dispatch(Event("rate", "missed"))).props("no-caps unelevated")
        return
    ui.label("How did your first answer compare?").classes("rating")
    with ui.row().classes("actions"):
        ui.button("Met the criteria", on_click=lambda: dispatch(Event("rate", "correct"))).props("no-caps unelevated")
        ui.button("Guessed or corrected", on_click=lambda: dispatch(Event("rate", "guess"))).props("no-caps outline")
        ui.button("Missed it", on_click=lambda: dispatch(Event("rate", "missed"))).props("no-caps flat")


def _summary(view: dict) -> None:
    ui.html("Practice complete", tag="h1")
    for phase, result in view["results"].items():
        with ui.row().classes("result"):
            ui.label(phase.capitalize())
            ui.label(result.capitalize()).classes(result)
            numeric = view["evidence"][phase] == "numeric"
            ui.label("Number + self-review" if numeric else "Self-review").classes("note")
    difficulty = view["difficulty"]
    if difficulty:
        ui.label(f"Earliest difficulty · {difficulty.capitalize()}").classes("rating")
    else:
        ui.label("All stages independent on this attempt.")
    ui.label("Skills and sources").classes("eyebrow")
    ui.label(" · ".join(view["skills"]))
    ui.label(" · ".join(view["sources"])).classes("note")
