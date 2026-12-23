"""One named skill, two independent checkpoints. No method-selection gate."""

from functools import partial

from nicegui import ui

from . import learn_panel
from .catalogue import reference_url, SIGNALS, FIELDS, INDEX
from .checks import check_number
from .library_ui import button
from .maths import render_math
from .store import Stale
from .ui import FEEDBACK


ABBREVIATIONS = {
    "lti": "LTI", "stft": "STFT", "fourier-transform": "CTFT, DTFT", "random-signals": "PSD",
    "lms": "LMS", "nlms": "NLMS", "rls": "RLS", "pursuit": "OMP", "nmf": "NMF", "ica": "ICA",
    "em": "EM", "hmm": "HMM", "kernel-ridge": "KRR", "svr": "SVR",
}


def _topic(key, title):
    slug = SIGNALS.get(key)
    return f"{title} ({ABBREVIATIONS[slug]})" if slug in ABBREVIATIONS else title


def render(a, log, clock, chapters, guidance):
    thinking = a.mode == "intuition"
    title = "Intuition" if thinking else "Calculations"
    another = "Another intuition question" if thinking else "Another calculation"
    field, branch = INDEX[a.key]
    draft = ""
    number = ""

    def change_topic(event):
        if event.value in INDEX and event.value != a.key:
            ui.navigate.to(f"/{a.mode}?skill={event.value}")

    def remember(event):
        nonlocal draft
        draft = event.value or ""

    def edit(event):
        nonlocal number
        number = event.value or ""

    def move(event, version, refresh=True):
        nonlocal a, draft, number
        if a.version != version:
            return False
        try:
            if event == "fresh":
                a = log.fresh(a, clock())
                draft = number = ""
            else:
                a = log.act(a, event, clock())
                if event in ("hint", "compare", "correct"):
                    guidance(a.key, external=False)
        except Stale:
            ui.navigate.reload()
            return False
        if refresh:
            show.refresh()
        return True

    @ui.refreshable
    def show():
        version = a.version

        def send(event):
            return move(event, version)

        def read():
            nonlocal version
            if a.screen == "work":
                if not move("read", version, refresh=False):
                    return False
                version = a.version
                note.set_text("Help used on this question.")
            guidance(a.key, chapter=True)
            return True

        with ui.element("article").classes("sheet lesson exercise focused-task"):
            with ui.element("div").classes("task-bar"):
                ui.label(title).classes("display").props("role=heading aria-level=1")
                options = {k: _topic(k, chapters[k][0]) for k in sorted(INDEX, key=lambda k: chapters[k][0])}
                ui.select(options, label="Topic", value=a.key, with_input=True,
                          on_change=change_topic).props("outlined dense options-dense").classes("topic-picker")
            ui.label(FIELDS[field][1][branch][0] + (" · Explain in words" if thinking else
                                                   " · Work on paper or in the scratchpad")).classes("note")
            ui.html(render_math(a.task.ask)).classes("task-text")
            if not a.result:
                learn_panel.render(a.key, chapters, read)
            if a.screen == "work":
                note = ui.label("Help used on this question." if a.work_helped or a.hint else
                                "Opening Learn counts as help.").classes("support-note")
                with ui.element("details") as pad:
                    if draft:
                        pad.props("open")
                    ui.html("Optional scratchpad", tag="summary")
                    ui.textarea("Scratchpad", value=draft, on_change=remember).props("outlined rows=3 autocomplete=off")
                    ui.label("Clears when you leave or reload.").classes("note")
                if a.hint:
                    ui.html(render_math(a.task.hint)).classes("hint")
                if thinking:
                    ui.label("Give a reason or an example before comparing.").classes("reason-prompt")
                else:
                    if a.first == "wrong":
                        ui.label("Try again. The first answer is recorded as incorrect.").classes("rating")
                    ui.label("Round to three decimal places." if a.task.tolerance else
                             "Enter an exact integer or decimal.").classes("note")

                    def check():
                        outcome = check_number(field_input.value or "", a.task.target, a.task.tolerance)
                        if outcome in ("invalid", "blank"):
                            feedback.set_text(FEEDBACK[outcome])
                        else:
                            send(outcome)

                    with ui.row().classes("number"):
                        field_input = ui.input("Your answer", value=number, on_change=edit)
                        field_input.props("outlined inputmode=decimal autocomplete=off").on("keydown.enter", check)
                        button("Check answer", check)
                    feedback = ui.label().props("role=status")
                with ui.row().classes("actions"):
                    button("Compare my reasoning" if thinking else "Compare on paper",
                           partial(send, "compare"), "unelevated" if thinking else "outline")
                    if not a.hint and not thinking:
                        button("Hint", partial(send, "hint"), "flat")
            else:
                ui.html("Compare your reasoning" if thinking else "Worked solution", tag="h2")
                if not thinking:
                    ui.label("Answer · " + a.task.answer).classes("rating")
                    ui.label({"correct": "Correct on the first try.", "wrong": "First answer incorrect.",
                              "compare": "Compared on paper."}[a.first]).classes("note")
                if draft:
                    with ui.element("details"):
                        ui.html("Your working", tag="summary")
                        ui.label(draft).classes("draft-copy")
                ui.html(render_math(a.task.why)).classes("success")
                if a.screen in ("setup", "rating"):
                    if a.work_helped or a.hint:
                        ui.label("Help used on this question.").classes("note")
                    if thinking:
                        ui.label("Did your explanation include the decisive reason?").classes("rating")
                    elif a.screen == "setup":
                        ui.label("Did you set up the right relationship before comparing?").classes("rating")
                    else:
                        ui.label("Did your calculation reach the answer with valid steps?").classes("rating")
                    ui.label("An equivalent argument counts. Mark a guess for review.").classes("note")
                    with ui.row().classes("actions"):
                        button("I explained it" if thinking else "Yes", partial(send, "yes"))
                        button("Needs work", partial(send, "no"), "outline")
                else:
                    def score(label, result):
                        ui.label(label + (" · Independent" if result else " · Needs review")).classes("rating")
                    if thinking:
                        score("Reasoning", a.work)
                    else:
                        score("Setup", a.setup)
                        score("Calculation", a.work)
                    if a.repeat:
                        ui.label("You’ve practised this reasoning before. This review adds no new evidence."
                                 if thinking else "You’ve practised this calculation type before. New numbers add no extra credit.").classes("note")
            with ui.row().classes("task-footer"):
                if a.screen in ("work", "done"):
                    button(another, partial(send, "fresh"), "flat" if not a.result else "unelevated")
                if thinking:
                    ui.link("Switch to calculations", "/calculations?skill=" + a.key)
                    ui.link("Try a modelling decision", "/modelling")
                else:
                    ui.link("Switch to intuition", "/intuition?skill=" + a.key)
                if a.result:
                    ui.link("Read the lesson", reference_url(a.key))
                else:
                    ui.link("Save and leave", "/?skill=" + a.key)

    show()
