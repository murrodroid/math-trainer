"""One unlabelled task, with method and execution assessed separately."""

from functools import partial

from nicegui import ui

from .catalogue import reference_url, SIGNALS
from . import learn_panel
from .checks import check_number
from .library_ui import button, signal_record
from .maths import render_math
from .rotation import evidence
from .store import Stale
from .ui import FEEDBACK


def exercise(a, log, clock, start, chapters, viewed):
    draft = ""

    def change(event, version):
        nonlocal a
        if a.version != version:
            return
        try:
            a = log.move(a, event, clock())
        except Stale:
            ui.navigate.reload()
            return
        if event == "abandon":
            ui.navigate.to("/")
            return
        show.refresh()

    def remember(event):
        nonlocal draft
        draft = event.value

    def abandon(send):
        with ui.dialog() as dialog, ui.card().classes("confirm-end"):
            ui.label("Leave this problem unfinished?").classes("topic-title")
            ui.label("It will count as seen. A delayed check cannot be repeated. Save and leave to keep working later.")
            with ui.row().classes("actions"):
                button("Keep practising", dialog.close)
                button("Abandon problem", partial(send, "abandon"), "flat")
        dialog.open()

    @ui.refreshable
    def show():
        task = a.task
        send = partial(change, version=a.version)
        with ui.element("article").classes("sheet lesson exercise"):
            ui.label(a.label).classes("display").props("role=heading aria-level=1")
            if a.form == 4:
                ui.label("One unseen application. Opening related help or abandoning the task rules out independent credit.").classes("note")
            ui.html(render_math(task.ask)).classes("task-text")
            if not a.result:
                notice = ""
                if a.screen in ("goal", "work") and a.form != 4:
                    notice = "Opening Learn or the related quiz counts as help on this step."
                learn_panel.render(a.key, chapters, viewed, notice=notice)
            if a.screen in ("goal", "work"):
                if a.screen == "goal":
                    ui.label("Identify the goal and justify your first step." if a.named and a.key in SIGNALS else
                             "What is the goal? Choose a method and justify your first mathematical step.").classes("rating")
                with ui.element("details"):
                    ui.html("Optional scratchpad", tag="summary")
                    ui.textarea("Scratchpad", value=draft, on_change=remember).props("outlined rows=3 autocomplete=off")
                    ui.label("Clears when you leave or reload.").classes("note")
                if a.screen == "goal":
                    with ui.row().classes("actions"):
                        button("I have a first step" if a.named and a.key in SIGNALS else "I have a method", partial(send, "commit"))
                        button("I’m stuck", partial(send, "pass"), "outline")
                else:
                    if a.hint:
                        ui.html(render_math(task.hint)).classes("hint")
                    if a.first == "wrong":
                        ui.label("Try again. The first answer is recorded as incorrect.").classes("rating")
                    if task.target is not None:
                        ui.label("Round to three decimal places." if task.tolerance else
                                 "Enter an exact integer or decimal.").classes("note")
                        field = ui.input("Your answer").props("outlined inputmode=decimal autocomplete=off")
                        feedback = ui.label().props("role=status")

                        def check():
                            outcome = check_number(field.value or "", task.target, task.tolerance)
                            if outcome in ("invalid", "blank"):
                                feedback.set_text(FEEDBACK[outcome])
                            else:
                                send(outcome)

                        field.on("keydown.enter", check)
                        button("Check answer", check)
                    else:
                        ui.label("Finish your argument on paper or in the scratchpad, then compare.")
                    with ui.row().classes("actions"):
                        button("Compare on paper", partial(send, "compare"), "outline")
                        if not a.hint:
                            button("Hint", partial(send, "hint"), "flat")
                with ui.row().classes("actions"):
                    button("Save and leave", lambda: ui.navigate.to("/"), "flat")
                    button("Abandon", lambda: abandon(send), "flat")
                return

            ui.html("Solution", tag="h2")
            if a.last_read:
                ui.label("Related material opened during this problem.").classes("note")
            if task.target is not None:
                ui.label("Answer · " + task.answer).classes("rating")
            if a.first:
                ui.label({"wrong": "First answer incorrect", "correct": "Correct first answer",
                          "compare": "Compared on paper"}[a.first]).classes("note")
            ui.html(render_math(task.why)).classes("success")
            if draft:
                with ui.element("details"):
                    ui.html("Your working", tag="summary")
                    ui.label(draft).classes("draft-copy")
            if a.screen in ("method", "rating"):
                if a.screen == "method":
                    ui.label("Did you identify the right goal and justify a valid first step before seeing help?").classes("rating")
                    ui.label("A different valid argument counts. A later calculation hint only affects Work.").classes("note")
                else:
                    ui.label("Did your original working reach the result with valid steps and assumptions?").classes("rating")
                    ui.label("Count a guess or an unsupported answer as needing work.").classes("note")
                with ui.row().classes("actions"):
                    button("Yes", partial(send, "yes"))
                    button("Needs work", partial(send, "no"), "outline")
                return

            ui.html("Practice complete", tag="h2")
            ui.label(chapters[a.key][0]).classes("rating")
            step, result = ("Setup", a.setup) if a.named else ("Method", a.method)
            ui.label(f"{step} · {'Independent' if result else 'Assisted'}"
                     f"     Work · {'Independent' if a.work else 'Needs review'}")
            if a.repeat:
                ui.label("This calculation type has already been rated. This review adds no new evidence."
                         if a.key in SIGNALS and a.task.target is not None
                         else "This problem was seen before and adds no new evidence.").classes("note")
            state = evidence(log.history()[a.key])
            progress = (signal_record(state) if a.key in SIGNALS else
                        f"{state.independent} different problem types solved independently")
            ui.label(f"{state.status} · {progress}").classes("note")
            if not result:
                ui.label("Revisit why the method works, then try another problem.")
            elif not a.work:
                ui.label("Try the reasoning again." if task.target is None else
                         "Keep your method. Try the calculation again on paper.")
            with ui.row().classes("actions"):
                mode = a.mode if a.mode in ("paper", "concept") else "practice"
                scope = a.key if a.form == 4 else a.scope
                button("Practise another", partial(start, scope, mode))
                if scope != a.key:
                    button("Same skill", partial(start, a.key), "outline")
                if a.form != 4:
                    button("Redo this problem", partial(start, a.key, redo=a.id), "outline")
                button("Challenge me", partial(start, a.key, "challenge"), "flat")
            ui.link("Review the reference", reference_url(a.key)).classes("next-link")
            ui.link("Choose a topic", "/").classes("next-link")
    show()
