"""Browse topics, choose guided work, or start a scheduled session."""

from functools import partial

from nicegui import ui

from . import learn_panel
from .catalogue import APPLICATIONS, INDEX, lesson_reference
from .diagrams import diagram
from .lab_view import LESSON_LABS, render_lab
from .lessons import LESSONS
from .maths import render_math
from .paths import PATHS, step_url
from .review import choose, home_action, next_due, scheduled_advice, summary
from .store import Session
from .topics import RELATED, TOPICS

NAV = {"/": "Home", "/concepts": "Concepts", "/trainer": "Paper trainer", "/learn": "Learn", "/quizzes": "Quizzes"}
AREAS = {"machine-learning": "Machine learning", "mlsp": "Signal processing",
         "dynamical-systems": "Dynamical systems"}
WARNING = ("Saving and resuming keeps your attempt. Abandoning it or opening related help "
           "can permanently exclude a first delayed check from your score.")


def icon(name):
    ui.icon(name).props("aria-hidden=true")


def return_url(session):
    return f"/?topic={session.attempt.item_id.split('.')[0]}" if session.quick else "/"


def header(path, topic=None):
    home = f"/?topic={topic}" if topic in TOPICS else "/"
    with ui.element("header").classes("topbar"):
        with ui.link(target=home).classes("brand"):
            icon("functions")
            ui.label("Math Trainer")
        with ui.element("nav").props('aria-label="Main"'):
            for url, label in NAV.items():
                link = ui.link(label, home if url == "/" else url)
                if path == url:
                    link.props('aria-current="page"')
        with ui.element("div").classes("topbar-tools"):
            ui.element("theme-switch")
            with ui.link(target="/session").classes("session-link"):
                icon("shuffle")
                ui.label("Mixed session")


def resume(session, end):
    if session and not session.quick and session.attempt.screen == "finished":
        ui.link("Return to session summary", "/practice").classes("other-lessons")
    if session and session.attempt.screen != "finished":
        with ui.row().classes("resume"):
            ui.label("You have an unfinished exercise.")
            ui.button("Resume", on_click=lambda: ui.navigate.to("/practice")).props("no-caps unelevated")
            ui.button("End session", on_click=lambda: end(session)).props("flat no-caps")
            if not session.quick:
                ui.label(WARNING).classes("note warning")
        return True
    return False


def home_notice(bank, history, session, quizzes, units, now, end):
    action, key = home_action(bank, history, session, quizzes, now)
    if action == "resume":
        resume(session, end)
        return
    with ui.row().classes("home-line"):
        if action == "continue":
            ui.label(f"Mixed session · {session.remaining} minutes left")
            ui.link("Continue session", "/practice")
        elif action == "quiz":
            ui.label(units[key].title)
            ui.link("Resume quiz", step_url(key, quizzes[key].topic))
        elif action in ("repair", "due"):
            ui.label("A short follow-up is ready." if action == "repair" else "A review is due.")
            ui.link("Open mixed session", "/session")
        else:
            due = next_due(bank, history, None, now)
            if due:
                ui.label(f"Next review · {due.astimezone():%a %d %b, %H:%M %Z}")
            elif action == "new":
                ui.label("Choose the method in a mixed session.")
            else:
                ui.label("Nothing due. Choose a topic to practise at your own pace.")
        if action != "continue" and session and not session.quick:
            ui.link("Return to session summary", "/practice")


def _action(title, description, glyph, time, callback):
    with ui.element("button").classes("path").props(f'aria-label="{title}"').on("click", callback) as button:
        icon(glyph)
        with ui.element("span"):
            ui.label(title).classes("action-title")
            ui.label(description).classes("action-text").props(f"id=desc-{button.id}")
        button.props(f"aria-describedby=desc-{button.id}")
        ui.label(time).classes("minutes")
        icon("arrow_forward")


def _detail(key, launch, units, progress, checks):
    topic = TOPICS[key]
    with ui.element("section").classes("detail").props("aria-live=polite"):
        ui.html(diagram(key)).classes("illustration").props("aria-hidden=true")
        with ui.element("div").classes("detail-inner"):
            ui.label(topic.title).classes("topic-title").props('role=heading aria-level=2')
            ui.label(topic.description).classes("description")
            learning = "Worked example and a quick check"
            if key in checks:
                learning = "Check passed · Review the example" if checks[key] else "Try the check again"
            _action("Learn", learning, "auto_stories", "4 min",
                    lambda: ui.navigate.to(f"/learn/{key}"))
            _action("Concepts", topic.concept, "lightbulb", "3 min", partial(launch, key, "bridge"))
            _action("Paper trainer", topic.drill, "edit", "2 min", partial(launch, key, "drill"))
            unit = units[RELATED[key]]
            state = progress.get(unit.id)
            status = "Results · " if state and state.screen == "summary" else "Resume · " if state and state.in_progress else ""
            _action("Quiz", status + unit.title, "quiz", "3 min",
                    lambda: ui.navigate.to(step_url(unit.id, key)))
            with ui.element("details").classes("prepare"):
                ui.html("Prerequisites", tag="summary")
                path_links(key, units)


def path_links(topic, units, current=None):
    with ui.element("ol").classes("study-path"):
        for key in PATHS[topic]:
            title = TOPICS[key].title if key in TOPICS else units[key].title
            with ui.element("li"):
                if key == current:
                    ui.label(title).props("aria-current=step")
                else:
                    ui.link(title, step_url(key, topic))


def application(topic, current, units, launch, pending=False):
    ui.html(f"Apply it to {TOPICS[topic].title}", tag="h2")
    path_links(topic, units, current)
    with ui.row().classes("actions"):
        if not pending:
            ui.button("Apply on paper", on_click=partial(launch, topic, "drill")).props("no-caps outline")
        ui.link("Back to topic", f"/?topic={topic}")


def topic_detail(key, launch, units, progress, checks, start):
    skill = APPLICATIONS[key]
    field, branch = INDEX[skill]
    with ui.element("section").classes("sheet focused"):
        ui.link("Choose a topic", f"/?field={field}&subject={branch}")
        _detail(key, launch, units, progress, checks)
        with ui.row().classes("actions"):
            ui.button("Practise another", on_click=partial(start, skill)).props("outline no-caps")
            ui.link("Read the reference", "/reference/" + skill)


def _next_review(bank, history, area, now):
    if due := next_due(bank, history, area, now):
        ui.label(f"Next review · {due.astimezone():%a %d %b, %H:%M %Z}").classes("note")


def scheduled(bank, history, clock, begin, pending):
    ui.html("Mixed session", tag="h1")
    ui.label("Choose a goal and method before you see a solution. The time is an estimate.").classes("intro")
    if not pending:
        area = ui.select({"all": "All areas", **AREAS}, value="all", label="Application area",
                         on_change=lambda: controls.refresh()).props("outlined")
        minutes = ui.toggle({m: f"{m} min" for m in (5, 10, 20)}, value=10,
                            on_change=lambda: controls.refresh()).props("unelevated no-caps")

        @ui.refreshable
        def controls():
            scope = None if area.value == "all" else area.value
            now = clock()
            if choose(bank, history, Session(scope, minutes.value), now):
                ui.button(f"Start {minutes.value} minutes",
                          on_click=partial(begin, scope, minutes.value)).props("unelevated no-caps")
            else:
                ui.label("No exercises due. Choose another area or practise a topic on Home.")
            _next_review(bank, history, scope, now)
        controls()
    ui.html("Application checks", tag="h2")
    scores = summary(history)
    if not scores:
        ui.label("No delayed checks yet for the seven application families.")
    else:
        for i, label in enumerate(("Independent method", "Independent goal and method")):
            ui.label(f"{label} · {sum(pair[i] for pair in scores.values())} / {len(scores)}")
        for family, (method, both) in scores.items():
            outcome = "Both independent" if both else "Method independent" if method else "Method needed help"
            ui.label(f"{TOPICS[family].title} · {outcome}").classes("note")
    ui.label("Only the first unseen, due transfer in a topic counts. Related guidance delays a "
             "pending check by at least 24 hours. Once you start it, abandoning it or opening "
             "related guidance permanently removes that check from the counts.").classes("note")


def follow_up(session, bank, history, now, another, launch, start):
    if session.quick:
        family, role = session.attempt.item_id.split(".")
        issue = next((p for p, s in session.attempt.stages.items() if s.result != "independent"), None)
        target = "drill" if issue == "work" else "bridge"
        if not issue and choose(bank, history, Session(None, 10), now):
            ui.label("Try choosing a method in a fresh situation without a topic hint.")
            label, action = "Mixed session", partial(ui.navigate.to, "/session")
        elif issue and target == role:
            ui.label("Review the example before trying this step again.")
            label, action = "Review lesson", partial(ui.navigate.to, f"/learn/{family}")
        else:
            if not issue:
                target = "drill" if role == "bridge" else "bridge"
            ui.label("Work through the calculation on paper." if target == "drill" else
                     "Test what your answer means when the assumptions change.")
            label = "Paper trainer" if target == "drill" else "Concepts"
            action = partial(launch, family, target)
        with ui.row().classes("actions"):
            ui.button(label, on_click=action).props("unelevated no-caps")
            ui.button("Practise another", on_click=partial(start, APPLICATIONS[family])).props("no-caps outline")
            ui.button("Try again", on_click=partial(launch, family, role)).props("outline no-caps")
            ui.link("Back to topic", f"/?topic={family}")
    else:
        ui.label(scheduled_advice(bank, history, session, now))
        if choose(bank, history, session, now):
            ui.button("Next exercise", on_click=another).props("no-caps unelevated")
        else:
            ui.label("Session complete. No more questions fit this session.")


def lesson(key, launch, store, units, target, viewed, rotation, chapters, read_reference):
    note = LESSONS[key]
    reference = lesson_reference(key)
    with ui.element("article").classes("sheet lesson"):
        with ui.row().classes("crumbs"):
            ui.link("All lessons", "/learn")
            ui.link("Read the reference", "/reference/" + reference)
        ui.label(TOPICS[key].title).classes("display").props("role=heading aria-level=1")
        previous = store.lesson_checks().get(key)
        saved = ui.label("Check passed" if previous else "Review this check").classes("note")
        saved.set_visibility(previous is not None)
        ui.html(render_math(note.principle))
        ui.html("Worked example", tag="h2")
        with ui.element("ol"):
            for step in note.example:
                ui.html(render_math(step), tag="li")
        with ui.element("section").classes("check"):
            ui.html("Check your understanding", tag="h2")
            ui.html(render_math(note.question))
            learn_panel.render(reference, chapters, read_reference, family=key, in_lesson=True)

            @ui.refreshable
            def quiz(selected=None):
                with ui.row().classes("answers"):
                    for i, (answer, _) in enumerate(note.choices):
                        button = ui.element("button").classes("choice")
                        with button:
                            ui.html(render_math(answer))
                        if selected is None:
                            button.on("click", partial(quiz.refresh, i))
                        else:
                            button.props("disabled")
                            if i == selected:
                                button.classes("picked")
                if selected is not None:
                    viewed()
                    correct = selected == note.correct
                    store.check_lesson(key, correct)
                    saved.set_text("Check passed" if store.lesson_checks()[key] else "Review this check")
                    saved.set_visibility(True)
                    feedback = ("Correct. " if correct else "Try another approach. ") + note.choices[selected][1]
                    ui.html(render_math(feedback)).props("role=status").classes("hint" if not correct else "success")
                    if key in LESSON_LABS:
                        render_lab(key)
                    ui.button("Try again", on_click=lambda: quiz.refresh(None)).props("flat no-caps")
            quiz()
        session = store.resume()
        active = rotation.current()
        pending = active or (session and session.attempt.screen != "finished")
        if target:
            application(target, key, units, launch, pending)
        ui.html("Practise this topic", tag="h2")
        if active:
            ui.label("Finish your saved problem before starting another.").classes("note")
            return
        if pending:
            ui.link("Resume your exercise", "/practice")
            return
        _action("Concepts", TOPICS[key].concept, "lightbulb", "3 min", partial(launch, key, "bridge"))
        _action("Paper trainer", TOPICS[key].drill, "edit", "2 min", partial(launch, key, "drill"))
        with ui.row().classes("actions other-lessons"):
            ui.link("Related quiz", step_url(RELATED[key], key)).props("aria-describedby=related-title")
            ui.label(units[RELATED[key]].title).classes("note").props("id=related-title")
        if not target:
            ui.link("Back to topic", f"/?topic={key}").classes("other-lessons")
