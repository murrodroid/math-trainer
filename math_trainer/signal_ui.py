"""Signal processing in Learn. Reading and reflection never award a practice grade."""

from functools import partial

from nicegui import ui

from . import hub, signal_labs
from .maths import render_math
from .signal_book import BOOK, GROUP, GROUPS, search


def url(key):
    return "/learn/signals/" + key


def search_results(q, *, home=False):
    hits = search(q)
    if hits:
        ui.link("Signal processing guide", "/learn?field=signals").classes("next-link")
        if len(hits) == len(BOOK):
            return True
        for key in hits:
            with ui.element("div").classes("skill-line"):
                ui.link(BOOK[key].title, "/?skill=signal-" + key if home else url(key)).classes("skill-name")
                hub.icon("chevron_right")
    return bool(hits)


def directory(store, subject, start):
    from .library_ui import button

    progress = store.signal_progress()
    latest = next((k for k in progress if k in BOOK), None)
    selected = GROUP.get(subject.removeprefix("sp-"), GROUP.get(latest, GROUP["sampling"]))
    with ui.element("div").classes("signal-index"):
        ui.html("Reading guide", tag="h3")
        with ui.row().classes("read-intro signal-start"):
            ui.label(f"{len(BOOK)} chapters in suggested order").classes("note")
            if latest:
                ui.link("Return to " + BOOK[latest].title, url(latest))
        for name, keys in GROUPS.items():
            with ui.element("details").classes("subject") as section:
                if selected == name:
                    section.props("open")
                with ui.element("summary"):
                    ui.label(name)
                    ui.label(str(len(keys))).classes("note")
                    hub.icon("expand_more")
                for key in keys:
                    with ui.element("div").classes("skill-line"):
                        ui.link(BOOK[key].title, url(key)).classes("skill-name")
                        if key in progress:
                            ui.label({None: "Opened", False: "Review again", True: "Explained"}[progress[key]]).classes("note")
                        hub.icon("chevron_right")
                with ui.element("div").classes("subject-start"):
                    button("Mixed practice for this subject", partial(start, "sp-" + keys[0]), "flat").props(
                        f'aria-label="Mixed practice for {name}"')
    ui.html("Related skills", tag="h3")


def check(key, chapter, store, viewed):
    ui.html("Check your understanding", tag="h2").props("id=check tabindex=-1")
    ui.html(render_math(chapter.question))
    ui.label("Try it on paper or explain it aloud. This self-check is ungraded.").classes("note")

    @ui.refreshable
    def feedback(shown=False):
        if not shown:
            def reveal():
                viewed()
                feedback.refresh(True)

            ui.button("Compare reasoning", on_click=reveal).props("unelevated no-caps")
            return
        ui.html(render_math(chapter.answer)).classes("signal-answer").props("role=status")

        def save(value):
            store.signal_read(key, value)
            status.set_text("Saved · Explained" if value else "Saved · Review again")

        with ui.row().classes("actions"):
            ui.button("I explained it", on_click=partial(save, True)).props("unelevated no-caps")
            ui.button("Review again", on_click=partial(save, False)).props("outline no-caps")
            ui.button("Try again", on_click=lambda: feedback.refresh(False)).props("flat no-caps")
        status = ui.label().classes("note").props("role=status")

    feedback()


def read(key, chapters, log, guidance, start):
    from .library_ui import practice_actions, topic_menu, topic_reading

    store = log.store

    skill_key = "signal-" + key
    c = BOOK[key]
    keys = list(BOOK)
    i = keys.index(key)
    store.signal_read(key)

    def viewed():
        guidance(skill_key, chapter=True)

    viewed()
    with ui.element("article").classes("sheet lesson chapter signal-reading"):
        with ui.element("nav").classes("crumbs").props('aria-label="Study path"'):
            ui.link("Signal processing", "/learn?field=signals")
            hub.icon("chevron_right")
            ui.link(GROUP[key], "/learn?field=signals&subject=" + key)
        ui.label(c.title).classes("display").props("role=heading aria-level=1")
        ui.html(render_math(c.intro)).classes("lead")
        with ui.row().classes("chapter-jumps"):
            ui.link("Worked example", "#example")
            if key in signal_labs.LABS:
                ui.link("Experiment", "#experiment")
            ui.link("Self-check", "#check")
            ui.link("Practice", "#practice")
        topic_menu(skill_key)
        for title, paragraph in c.sections:
            ui.html(title, tag="h2")
            ui.html(render_math(paragraph))
        ui.html("Worked example", tag="h2").props("id=example tabindex=-1")
        with ui.element("ol"):
            for step in c.example:
                with ui.element("li"):
                    ui.html(render_math(step))
        topic_reading(skill_key)
        ui.html("Watch for", tag="h2")
        ui.html(render_math(c.pitfall))
        if key in signal_labs.LABS:
            signal_labs.render(key, viewed)
        with ui.element("section").classes("signal-check"):
            check(key, c, store, viewed)
        ui.html("Practise this topic", tag="h2").props("id=practice tabindex=-1")
        practice_actions(skill_key, start, log.history().get(skill_key, []))
        ui.html("Practise the underlying maths", tag="h2")
        for skill in c.related:
            with ui.element("div").classes("signal-practice"):
                name = chapters[skill][0]
                ui.link(name, "/reference/" + skill)
                for mode in ("Intuition", "Calculations"):
                    ui.link(mode, f"/{mode.lower()}?skill={skill}").props(f'aria-label="{mode} for {name}"')
        with ui.element("nav").classes("signal-next").props('aria-label="Reading order"'):
            ui.label(f"Chapter {i+1} of {len(keys)}").classes("note")
            if i + 1 < len(keys):
                ui.link("Next · " + BOOK[keys[i+1]].title, url(keys[i+1]))
            if i:
                ui.link("Previous · " + BOOK[keys[i-1]].title, url(keys[i-1]))
            ui.link("All signal processing chapters", "/learn?field=signals")
