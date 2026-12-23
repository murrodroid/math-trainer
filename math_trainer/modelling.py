"""Short modelling decisions and opt-in calculations with a shared checkpoint."""

from dataclasses import dataclass, replace
from functools import partial

from nicegui import ui

from . import learn_panel
from .checks import check_number
from .library_ui import button
from .maths import render_math
from .modelling_cases import CASES
from .store import Stale
from .ui import FEEDBACK


@dataclass(frozen=True)
class Attempt:
    id: int
    key: str
    turn: int
    revision: int
    version: int = 0
    stage: str = "decision"
    compared: bool = False
    helped: bool = False
    first: str = ""
    result: str = ""


def pending(store):
    with store._connect() as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='modelling'").fetchone():
            return False
        return bool(db.execute("SELECT 1 FROM modelling WHERE stage != 'finished'").fetchone())


def begin(store):
    """Continue the one open case or rotate through the least practised situations."""
    with store._connect(write=True) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS modelling (
            id INTEGER PRIMARY KEY, key TEXT, turn INTEGER, revision INTEGER, version INTEGER DEFAULT 0,
            stage TEXT DEFAULT 'decision', compared INTEGER DEFAULT 0, helped INTEGER DEFAULT 0,
            first TEXT DEFAULT '', result TEXT DEFAULT '')""")
        saved = db.execute("SELECT * FROM modelling WHERE stage != 'finished'").fetchone()
        if saved:
            return Attempt(**saved)
        visits = dict(db.execute("SELECT key, count(*) FROM modelling GROUP BY key"))
        key = min(CASES, key=lambda k: visits.get(k, 0))
        turn = visits.get(key, 0)
        revision = CASES[key](turn).revision
        row = db.execute("INSERT INTO modelling (key, turn, revision) VALUES (?,?,?)", (key, turn, revision))
        return Attempt(row.lastrowid, key, turn, revision)


def save(store, current, **changes):
    updated = replace(current, version=current.version + 1, **changes)
    with store._connect(write=True) as db:
        result = db.execute("""UPDATE modelling SET version=?, stage=?, compared=?, helped=?, first=?, result=?
                               WHERE id=? AND version=? AND stage != 'finished'""",
                            (updated.version, updated.stage, updated.compared, updated.helped, updated.first,
                             updated.result, current.id, current.version))
        if not result.rowcount:
            raise Stale
    return updated


def render(store, chapters, guidance):
    current = begin(store)
    case = CASES[current.key](current.turn) if current.key in CASES else None
    draft = ""
    number = ""

    def update(version, **changes):
        nonlocal current
        if version != current.version:
            return False
        try:
            current = save(store, current, **changes)
        except Stale:
            ui.navigate.reload()
            return False
        return True

    def finish(version, path):
        if update(version, stage="finished"):
            ui.navigate.to(path)

    if not case or case.revision != current.revision:
        with ui.element("article").classes("sheet lesson"):
            ui.label("The case has changed. This attempt will remain ungraded.")
            button("Start another case", partial(finish, current.version, "/modelling"))
        return

    def remember(event):
        nonlocal draft
        draft = event.value or ""

    def edit(event):
        nonlocal number
        number = event.value or ""

    @ui.refreshable
    def show(focus=""):
        version = current.version
        full = current.stage in ("full", "solution")
        solved = current.stage == "solution"

        def change(target, **changes):
            if update(version, **changes):
                show.refresh(target)

        def read():
            nonlocal version
            if not solved:
                if not update(version, helped=True):
                    return False
                version = current.version
                note.set_text("Guided continuation · Learn opened." if full else "Learn opened. A full case will be guided.")
            guidance(case.reference)
            return True

        def check():
            result = check_number(field.value or "", case.target, 0)
            if result in ("blank", "invalid"):
                message.set_text(FEEDBACK[result])
            elif result == "wrong":
                change("retry", first="wrong")
            else:
                change("solution", stage="solution", first=current.first or result, result=result)

        def stop(path):
            finish(version, path)

        def close_actions():
            with ui.row().classes("actions"):
                button("Another decision", partial(stop, "/modelling"))
                button("Finish the case" if solved else "Finish here",
                       partial(stop, "/" if solved else "/intuition"), "outline")

        def heading(title, name):
            h = ui.html(title, tag="h2").props("tabindex=-1")
            if focus == name:
                h.client.run_javascript(
                    f"requestAnimationFrame(() => document.getElementById('{h.html_id}')?.focus())")

        with ui.element("article").classes("sheet lesson model-case"):
            ui.label(case.title).classes("display").props("role=heading aria-level=1")
            ui.html(render_math(case.scenario)).classes("case-givens")
            heading("Make the decision", "decision")
            ui.html(render_math(case.decision)).classes("prompt")
            if not full and not current.compared:
                ui.label("State your goal and justify a first step. No calculation required yet.").classes("case-prompt")
            if current.compared or solved:
                guidance(case.reference)
                heading("Compare your reasoning", "feedback")
                ui.html(render_math(case.feedback)).classes("case-comparison")
            if full:
                heading("Full calculation", "full")
                ui.html(render_math(case.calculation)).classes("case-prompt")

            if solved:
                heading("Worked case", "solution")
                if current.first == "wrong":
                    result = "Correct after a retry." if current.result == "correct" else "First answer incorrect."
                else:
                    result = "Correct on the first try." if current.result == "correct" else "Compared on paper."
                if current.compared or current.helped:
                    result += " Guided continuation."
                ui.label(result + " Check your reasoning and assumptions too.").classes("note").props("role=status")
                if draft:
                    with ui.element("details"):
                        ui.html("Your working", tag="summary")
                        ui.label(draft).classes("case-draft")
                with ui.element("ol"):
                    for step in case.solution:
                        ui.html(render_math(step), tag="li")
                learn_panel.render(case.reference, chapters, read)
                close_actions()
                return

            learn_panel.render(case.reference, chapters, read)
            if full and (current.compared or current.helped):
                status = "Guided continuation · You opened help on this case."
            elif current.helped:
                status = "Learn opened. A full case will be guided."
            else:
                status = "Opening Learn counts as help."
            note = ui.label(status).classes("note case-help").props("role=status")

            with ui.element("details") as pad:
                if draft:
                    pad.props("open")
                ui.html("Optional scratchpad", tag="summary")
                ui.textarea("Case notes", value=draft, on_change=remember).props("outlined rows=3 autocomplete=off")
                ui.label("Clears when you leave or reload.").classes("note")

            compare = partial(change, "feedback", compared=True)
            if not full:
                with ui.row().classes("actions"):
                    if not current.compared:
                        button("Check my decision", compare)
                    button("Solve the full case", partial(change, "full", stage="full"), "outline")
                if current.compared:
                    close_actions()
                return

            with ui.row().classes("number"):
                field = ui.input(case.label, value=number, on_change=edit).props("outlined inputmode=decimal autocomplete=off")
                field.on("keydown.enter", check)
                button("Check answer", check)
            message = ui.label("Try again. Your first answer was incorrect." if current.first == "wrong"
                               else "Enter an exact number or compare on paper.").classes("note").props("role=status")
            if focus == "retry":
                field.run_method("focus")
            with ui.row().classes("actions"):
                button("Compare the full worked case", partial(change, "solution", stage="solution",
                       first=current.first or "paper", result="paper"), "outline")
                if not current.compared:
                    button("Check my decision", compare, "flat")

    show()
