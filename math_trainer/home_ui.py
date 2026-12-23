"""Choose a topic and activity, or return to an existing piece of work."""

from functools import partial

from nicegui import ui

from . import hub, library_ui, modelling, signal_ui
from .catalogue import APPLICATIONS, FIELDS, INDEX, MEMBERS
from .maths import render_math
from .paths import step_url
from .review import due_count, next_due
from .topics import TOPICS


def _results(q, chapters, units, clear):
    hits, topics = library_ui.matches(q, chapters, units)
    with ui.element("section").classes("search-results"):
        with ui.row().classes("search-tools"):
            library_ui.button("Clear search", clear, "flat")
            library_ui.quiz_search(q, units)
        if not signal_ui.search_results(q, home=True) and not hits and not topics:
            ui.label("No matching topics").classes("rating").props("role=status")
        for topic in topics:
            label = TOPICS[topic].title
            if any(chapters[k][0] == label for keys in hits.values() for k in keys):
                label += " · Application"
            library_ui.button(label, partial(ui.navigate.to, "/?topic=" + topic), "outline")
        for (area, branch), keys in hits.items():
            ui.label(FIELDS[area][1][branch][0]).classes("rating")
            for key in keys:
                library_ui.button(chapters[key][0], partial(ui.navigate.to, "/?skill=" + key), "flat").classes("match")


def _browse(key, chapters):
    field, subject = INDEX[key]
    with ui.element("details").classes("browse-picker"):
        ui.html("Browse topics by field", tag="summary")
        with ui.row().classes("scope-pickers"):
            area = ui.select({k: v[0] for k, v in FIELDS.items()}, label="Field", value=field,
                             on_change=lambda: subjects.refresh()).props("outlined dense")

            @ui.refreshable
            def subjects():
                branches = FIELDS[area.value][1]
                branch = ui.select({k: v[0] for k, v in branches.items()}, label="Subject",
                                   value=subject if subject in branches else next(iter(branches)),
                                   on_change=lambda: skills.refresh()).props("outlined dense")

                @ui.refreshable
                def skills():
                    with ui.element("div").classes("browse-list"):
                        if area.value == "signals":
                            ui.link("Signal processing guide", "/learn?field=signals")
                        for skill in MEMBERS[branch.value]:
                            ui.link(chapters[skill][0], "/?skill=" + skill)
                        primary = [k for k, v in APPLICATIONS.items() if INDEX[v][0] == area.value]
                        extras = library_ui.ALSO.get(area.value, ())
                        if primary or extras:
                            ui.label("Guided applications").classes("note")
                            for topic in dict.fromkeys(primary + list(extras)):
                                ui.link(TOPICS[topic].title, "/?topic=" + topic)
                skills()
            subjects()


def _review(log, history, bank, now, pending, start, checks, ordinary, cases):
    ui.html("Due for review", tag="h2")
    if not (checks or ordinary or cases):
        ui.label("Nothing due yet. Practise a topic at your own pace.")
        dates = [d for d, _ in log.schedule()]
        if following := next_due(bank, history, None, now):
            dates.append(following)
        if dates:
            ui.label(f"Next check · {min(dates).astimezone():%a %d %b, %H:%M %Z}").classes("note")
    else:
        if checks:
            ui.label(f"Unseen applications · {len(checks)}")
            if not pending:
                library_ui.button("Start delayed check", lambda: start("all", "delayed"))
        if ordinary:
            ui.label(f"Skills to revisit · {len(ordinary)}")
            if not pending:
                library_ui.button("Start review", lambda: start(ordinary[0], review=True))
        if cases:
            ui.label(f"Modelling follow-ups · {cases}")
            if not pending:
                ui.link("Open mixed session", "/session")
        if pending:
            ui.label("Finish your saved exercise to start a review.").classes("note")
    ui.link("Mixed session and history", "/session").classes("home-more")


def render(key, query, chapters, units, quizzes, store, log, bank, now, start, resume, selected):
    prompts = log.prompts()
    history = store.history()
    checks, ordinary, cases = log.due(now), log.revisit(now), due_count(bank, history, now)
    session = store.resume()
    neutral = bool(checks or ordinary or cases or log.current() or
                   (session and session.attempt.screen != "finished"))
    hub.header("/", skill=key if selected or not neutral else None, learn_index=not selected)
    pending = resume()
    with ui.element("div").classes("home-layout"):
        with ui.element("section").classes("home-main"):
            ui.label("Choose a topic").props("role=heading aria-level=1").classes("display")
            search = library_ui.search_box(query, lambda: selection.refresh())
            search.props("autocapitalize=none")

            @ui.refreshable
            def selection():
                q = (search.value or "").strip().casefold()
                if q:
                    _results(q, chapters, units, lambda: search.set_value(""))
                    return
                if neutral and not selected:
                    ui.label("Related reading counts as help on a saved problem." if pending else
                             "For a fresh check, try your review before looking up a topic.").classes("note")
                    return
                field, branch = INDEX[key]
                name, subjects = FIELDS[field]
                with ui.element("section").classes("spotlight"):
                    with ui.row().classes("crumbs"):
                        ui.link(name, "/learn?field=" + field)
                        hub.icon("chevron_right")
                        ui.link(subjects[branch][0], f"/learn?field={field}&subject={branch}")
                    ui.label(chapters[key][0]).classes("topic-title").props("role=heading aria-level=2")
                    if not neutral:
                        ui.html(render_math(chapters[key][1])).classes("topic-intro")
                    library_ui.practice_links(key, home=True)
                _browse(key, chapters)
            selection()
            with ui.row().classes("home-options"):
                ui.link("All lessons", "/learn")
                ui.link("Guided quizzes", "/quizzes")
        with ui.element("aside").classes("home-side"):
            saved = {}
            for prompt in prompts:
                if not prompt.result:
                    saved.setdefault(prompt.mode, prompt)
            quiz = next((k for k, value in quizzes.items() if value.in_progress), None)
            if not pending and (saved or quiz):
                ui.html("Continue", tag="h2")
                for mode, prompt in saved.items():
                    label = "Resume calculation" if mode == "calculations" else "Resume intuition"
                    with ui.element("div").classes("resume-prompt"):
                        ui.link(label, f"/{mode}?skill={prompt.key}")
                        if not neutral:
                            ui.label(chapters[prompt.key][0]).classes("note")
                if quiz:
                    ui.link("Resume quiz", step_url(quiz, quizzes[quiz].topic))
                    if not neutral:
                        ui.label(units[quiz].title).classes("note")
                ui.separator()
            _review(log, history, bank, now, pending, start, checks, ordinary, cases)
            ui.separator()
            ui.html("Modelling decision", tag="h2")
            ui.label("Choose an approach from a situation. Stop after the decision or solve the full case.")
            label = "Resume modelling case" if modelling.pending(store) else "Try a modelling decision"
            ui.link(label, "/modelling").classes("secondary-link")
