"""Browse topics, choose guided work, or start a scheduled session."""

from functools import partial
from urllib.parse import urlencode

from nicegui import ui

from .diagrams import diagram
from .lab_view import LESSON_LABS, render_lab
from .lessons import LESSONS
from .maths import render_math
from .review import choose, next_due, summary
from .store import Session
from .topics import RELATED, TOPICS

NAV = {"/": "Home", "/concepts": "Concepts", "/trainer": "Paper trainer", "/learn": "Learn", "/quizzes": "Quizzes"}
AREAS = {"machine-learning": "Machine learning", "mlsp": "Signal processing",
         "dynamical-systems": "Dynamical systems"}
FILTERS = {"all": "All topics", "linear-algebra": "Linear algebra",
           "discrete-maths": "Discrete maths", "probability": "Probability", **AREAS}


def icon(name):
    ui.icon(name).props("aria-hidden=true")


def header(path):
    with ui.element("header").classes("topbar"):
        with ui.link(target="/").classes("brand"):
            icon("functions")
            ui.label("Math Trainer")
        with ui.element("nav").props('aria-label="Main"'):
            for url, label in NAV.items():
                link = ui.link(label, url)
                if path == url:
                    link.props('aria-current="page"')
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
        return True
    return False


def _action(title, description, glyph, time, callback):
    with ui.element("button").classes("path").props(f'aria-label="{title}"').on("click", callback):
        icon(glyph)
        with ui.element("span"):
            ui.label(title).classes("action-title")
            ui.label(description).classes("action-text")
        ui.label(time).classes("minutes")
        icon("arrow_forward")


def _detail(key, launch):
    topic = TOPICS[key]
    with ui.element("section").classes("detail").props("aria-live=polite"):
        ui.html(diagram(key)).classes("illustration").props("aria-hidden=true")
        with ui.element("div").classes("detail-inner"):
            ui.label(topic.title).classes("topic-title").props('role=heading aria-level=2')
            ui.label(topic.description).classes("description")
            _action("Learn", "Worked example and a quick check", "auto_stories", "4 min",
                    lambda: ui.navigate.to(f"/learn/{key}"))
            _action("Concepts", topic.concept, "lightbulb", "3 min", partial(launch, key, "bridge"))
            _action("Paper trainer", topic.drill, "edit", "2 min", partial(launch, key, "drill"))
            _action("Quiz", "Three questions with hints and explanations", "quiz", "3 min",
                    lambda: ui.navigate.to(f"/quizzes/{RELATED[key]}"))


def catalogue(path, bank, launch, initial):
    home = path == "/"
    selected = initial if initial in TOPICS else next(iter(TOPICS))
    titles = {"/": "Choose a topic", **{k: v for k, v in NAV.items() if k != "/"}}
    with ui.element("div").classes("page-title"):
        ui.label(titles[path]).props("role=heading aria-level=1").classes("display")
        search = ui.input(placeholder="Search topics", on_change=lambda: results.refresh())
        search.props('type=search outlined dense clearable aria-label="Search topics"').classes("search")
        with search.add_slot("prepend"):
            icon("search")
    if not home:
        ui.label({
            "/learn": "Follow a worked example, then test your understanding.",
            "/concepts": "What would you do? Think it through or type a draft before comparing.",
            "/trainer": "Solve one problem on paper. Check the number or compare your working.",
        }[path]).classes("intro")
    if path == "/learn":
        ui.link("Explore more skills in the quiz library", "/quizzes").classes("other-lessons")
    filters = ui.toggle(FILTERS, value="all", on_change=lambda: results.refresh())
    filters.props("flat no-caps").classes("filters")

    def activate(key):
        nonlocal selected
        if home:
            selected = key
            results.refresh()
            ui.run_javascript("document.querySelector('.path')?.focus({preventScroll:true})")
        elif path == "/learn":
            ui.navigate.to(f"/learn/{key}")
        else:
            launch(key, "bridge" if path == "/concepts" else "drill")

    @ui.refreshable
    def results():
        query = (search.value or "").strip().casefold()
        matches = []
        for key, topic in TOPICS.items():
            item = bank.get(f"{key}.drill")
            if not item or f"{key}.bridge" not in bank:
                continue
            skills = set(item.skills) | set(bank[f"{key}.bridge"].skills)
            if filters.value not in ("all", item.area, *skills):
                continue
            keywords = (topic.title, topic.description, topic.concept, topic.drill,
                        AREAS[item.area], *(tag.replace("-", " ") for tag in skills))
            if query in " ".join(keywords).casefold():
                matches.append(key)
        if not matches:
            ui.label("No matching topics").classes("rating").props("role=status")
            ui.label("Try a different search or select All topics.").classes("note")
            ui.link("Search the quiz library", "/quizzes?" + urlencode({"q": query}))
            return
        current = selected if selected in matches else matches[0]
        with ui.element("div").classes("catalogue" if home else "directory"):
            if home:
                ui.select({k: TOPICS[k].title for k in matches}, label="Topic", value=current,
                          on_change=lambda e: activate(e.value)).classes("mobile-picker").props("outlined")
            with ui.element("div").classes("topics"):
                for key in matches:
                    topic = TOPICS[key]
                    button = ui.element("button").classes("topic").props(f'aria-label="{topic.title}"')
                    button.on("click", partial(activate, key))
                    if home:
                        button.props(f'aria-pressed="{str(key == current).lower()}"')
                    with button:
                        icon(topic.icon)
                        ui.label(topic.title)
                        if not home:
                            ui.label({"/concepts": topic.concept, "/trainer": topic.drill,
                                      "/learn": topic.description}[path]).classes("action-text")
                        icon("chevron_right")
            if home:
                _detail(current, launch)
    results()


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
    ui.html("Delayed checks", tag="h2")
    scores = summary(history)
    if not scores:
        ui.label("No delayed checks yet")
    else:
        for i, label in enumerate(("Independent method", "Independent goal and method")):
            ui.label(f"{label} · {sum(pair[i] for pair in scores.values())} / {len(scores)}")
        for family, (method, both) in scores.items():
            outcome = "Both independent" if both else "Method independent" if method else "Method needed help"
            ui.label(f"{TOPICS[family].title} · {outcome}").classes("note")
    ui.label("Only the first unseen, due transfer in each topic counts. Opening its lesson or "
             "linked quiz puts this check off for at least 24 hours.").classes("note")


def follow_up(session, bank, history, now, another, launch):
    if session.quick:
        family, role = session.attempt.item_id.split(".")
        alternate = "drill" if role == "bridge" else "bridge"
        with ui.row().classes("actions"):
            ui.button("Try again", on_click=partial(launch, family, role)).props("unelevated no-caps")
            ui.button("Paper trainer" if alternate == "drill" else "Concepts",
                      on_click=partial(launch, family, alternate)).props("outline no-caps")
            ui.link("Review lesson", f"/learn/{family}")
    else:
        if choose(bank, history, session, now):
            ui.button("Next exercise", on_click=another).props("no-caps unelevated")
        else:
            ui.label("Session complete. No more questions fit this session.")
        _next_review(bank, history, session.area, now)


def lesson(key, launch, store):
    note = LESSONS[key]
    with ui.element("article").classes("sheet lesson"):
        ui.link("All lessons", "/learn")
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
        ui.html("Practise this topic", tag="h2")
        _action("Concepts", TOPICS[key].concept, "lightbulb", "3 min", partial(launch, key, "bridge"))
        _action("Paper trainer", TOPICS[key].drill, "edit", "2 min", partial(launch, key, "drill"))
        ui.link("Related quiz", f"/quizzes/{RELATED[key]}").classes("other-lessons")
