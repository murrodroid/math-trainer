"""Guided study with a resumable local checkpoint for each quiz."""

from dataclasses import replace
from functools import partial

from nicegui import ui

from .maths import render_math
from .store import QuizProgress, Stale
from .study import GROUPS, ROUTES, SUBJECT, Unit
from .ui import FEEDBACK


def library(groups, progress, query=""):
    index = {u.id: (u, group) for group, units in groups.items() for u in units}
    with ui.element("div").classes("page-title"):
        ui.label("Quiz library").props("role=heading aria-level=1").classes("display")
        search = ui.input(placeholder="Find a skill", value=query, on_change=lambda: listing.refresh())
        search.props('type=search outlined dense clearable aria-label="Find a skill"').classes("search")
        with search.add_slot("prepend"):
            ui.icon("search")
    ui.label("Each quiz has three questions. Try them from memory or open the worked example first.").classes("intro")
    if progress:
        ui.label(f"{sum(s.completed for s in progress.values())} of {len(index)} quizzes complete").classes("note")
    filters = ui.toggle({"all": "All skills", **GROUPS}, value="all", on_change=lambda: listing.refresh())
    filters.props("flat no-caps").classes("filters")

    @ui.refreshable
    def listing():
        query = (search.value or "").strip().casefold()
        any_hits = False
        for title, route in ROUTES.items():
            hits = []
            for key in route:
                unit, group = index[key]
                keywords = (key.replace("-", " "), unit.title, unit.idea, title, GROUPS[group])
                if filters.value in ("all", group) and query in " ".join(keywords).casefold():
                    hits.append(unit)
            if not hits:
                continue
            with ui.element("details").classes("collection") as section:
                if query or not any_hits:
                    section.props("open")
                any_hits = True
                with ui.element("summary"):
                    ui.label(title).classes("topic-title")
                    ui.label("1 quiz" if len(hits) == 1 else f"{len(hits)} quizzes").classes("note")
                for unit in hits:
                    with ui.element("div").classes("unit-row"):
                        ui.label(unit.title).classes("action-title").props(f"id=title-{unit.id}")
                        state = progress.get(unit.id)
                        action = "View results" if state and state.screen == "summary" else "Resume quiz" if state else "Start quiz"
                        ui.button(action, on_click=partial(ui.navigate.to, f"/quizzes/{unit.id}")).props(
                            f"outline no-caps aria-describedby=title-{unit.id}")
        if not any_hits:
            ui.label("No matching quizzes. Try another word or select All skills.").props("role=status")
    listing()


def quiz(unit: Unit, following: Unit | None, store):
    state = store.quizzes({unit.id: unit}).get(unit.id, QuizProgress())

    def save(**fields):
        nonlocal state
        try:
            state = store.save_quiz(unit, replace(state, **fields))
            return True
        except Stale:
            ui.navigate.reload()
            return False

    with ui.element("article").classes("sheet lesson"):
        ui.link("Quiz library", "/quizzes")
        ui.label(unit.title).classes("display").props("role=heading aria-level=1")
        ui.label(SUBJECT[unit.id]).classes("note")
        ui.html(render_math(unit.idea))
        with ui.element("details").classes("worked"):
            ui.html("Worked example", tag="summary")
            ui.html(render_math(unit.example))

        @ui.refreshable
        def display():
            results = state.results
            index = state.position
            if state.screen == "summary":
                ui.html("Quiz complete", tag="h2")
                checked = index - results.count("paper")
                if checked:
                    ui.label(f"{results.count('first')} of {checked} correct on the first try").classes("rating")
                ui.label(f"{results.count('retry')} after a retry · {results.count('missed')} missed · "
                         f"{results.count('paper')} compared on paper")
                ui.label("Saved locally. Guided practice is separate from delayed checks.").classes("note")
                ui.label(unit.source).classes("note")

                def restart():
                    if state.screen == "summary" and save(screen="prompt", previous=results, results=()):
                        display.refresh()

                with ui.row().classes("actions"):
                    ui.button("Retry quiz", on_click=restart).props("outline no-caps")
                    if following:
                        ui.label(f"Up next · {following.title}").classes("note")
                        ui.button("Next quiz", on_click=partial(ui.navigate.to, f"/quizzes/{following.id}")).props(
                            "unelevated no-caps")
                return

            q = unit.questions[index]
            def respond(value=None):
                if state.screen in ("feedback", "summary") or state.position != index:
                    return
                result = "paper" if value is None else q.check(value)
                if result in ("invalid", "blank"):
                    feedback.set_text(FEEDBACK[result])
                    return
                if result == "wrong":
                    if not save(screen="wrong"):
                        return
                    hint = q.hint[value] if q.choices else q.hint
                    feedback.set_text(f"Try again. {hint}")
                    return
                mistakes = state.screen == "wrong"
                if result == "paper":
                    status = "missed" if mistakes else "paper"
                else:
                    status = "retry" if mistakes else "first"
                if save(screen="feedback", results=results + (status,)):
                    explanation(status)

            def explanation(status):
                controls.clear()
                with controls:
                    ui.label("Explanation").classes("rating")
                    answer = q.choices[q.answer] if q.choices else f"{q.answer:g}" if q.exact else f"{q.answer:.3f}"
                    ui.html(render_math(answer)).classes("success")
                    ui.html(render_math(q.why))
                    if status == "missed":
                        ui.label("The incorrect attempt still counts in your score.")
                    elif status != "paper":
                        ui.label("Correct on the first try." if status == "first" else "Correct after a retry.")

                    def proceed():
                        if state.position != index or state.screen != "feedback":
                            return
                        if save(screen="summary" if index + 1 == len(unit.questions) else "prompt"):
                            display.refresh()

                    label = "Next question" if index + 1 < len(unit.questions) else "See results"
                    ui.button(label, on_click=proceed).props("no-caps unelevated")

            with ui.element("section").classes("check"):
                ui.label(f"Question {index + 1} of {len(unit.questions)}").classes("note")
                ui.html(render_math(q.ask)).classes("prompt").props("aria-live=polite")
                with ui.element("details"):
                    ui.html("Optional scratchpad", tag="summary")
                    ui.textarea("Scratchpad").props("outlined rows=2 autocomplete=off")
                    ui.label("Cleared on the next question or when you leave.").classes("note")
                with ui.column().classes("quiz-actions") as controls:
                    if state.screen == "feedback":
                        explanation(results[-1])
                        return
                    feedback = ui.label().props("role=status")
                    if state.screen == "wrong":
                        feedback.set_text("Try again. Your previous answer was incorrect.")
                    if q.choices:
                        ui.label("Give a reason on paper before looking at the options.").classes("note")

                        def offer_choices():
                            if state.screen == "prompt" and not save(screen="choices"):
                                return
                            reveal.set_visibility(False)
                            options.clear()
                            with options:
                                for i, choice in enumerate(q.choices):
                                    with ui.element("button").classes("choice").on("click", partial(respond, i)):
                                        ui.html(render_math(choice))

                        reveal = ui.button("Show choices", on_click=offer_choices).props("unelevated no-caps")
                        options = ui.column().classes("quiz-options")
                        if state.screen in ("choices", "wrong"):
                            offer_choices()
                    else:
                        ui.label("Enter the exact value as a decimal or integer." if q.exact else "Round to three decimal places.").classes("note")
                        field = ui.input("Your answer").props("outlined inputmode=decimal autocomplete=off")
                        field.on("keydown.enter", lambda: respond(field.value or ""))
                        ui.button("Check answer", on_click=lambda: respond(field.value or "")).props("unelevated no-caps")
                    ui.button("Compare on paper", on_click=lambda: respond()).props("flat no-caps")
        display()
