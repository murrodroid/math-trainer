"""Consult a chapter without navigating away or rebuilding the current question."""

from nicegui import ui

from . import learn_coverage
from .catalogue import reference_url, SIGNALS, SIGNAL_BOOK
from .lessons import LESSONS
from .maths import render_math
from .topics import TOPICS


def _focus(element):
    element.client.run_javascript(f"requestAnimationFrame(() => document.getElementById('{element.html_id}')?.focus())")


def _link(label, path):
    with ui.link(label, path, new_tab=True).props("rel=noopener"):
        ui.icon("open_in_new").props("aria-hidden=true")


def _section(label, *paragraphs, expanded=False):
    with ui.element("details") as section:
        if expanded:
            section.props("open")
        with ui.element("summary"):
            ui.label(label)
            ui.icon("expand_more").props("aria-hidden=true")
        for paragraph in paragraphs:
            ui.html(render_math(paragraph))


def render(key, chapters, on_open, *, notice="", family=None, in_lesson=False):
    """Keep the chapter and even its URL server-side until help has been recorded."""
    with ui.element("div").classes("learn-dock"):
        with ui.element("div").classes("learn-tools"):
            with ui.element("button").classes("learn-trigger").props("type=button") as trigger:
                ui.icon("menu_book").props("aria-hidden=true")
                ui.label("Learn")
            if notice:
                note = ui.label(notice).classes("learn-notice")
                trigger.props(f"aria-describedby={note.html_id}")
        slot = ui.element("div")
    trigger.props(f"aria-expanded=false aria-controls={slot.html_id}")

    def close():
        slot.clear()
        trigger.props("aria-expanded=false")
        _focus(trigger)

    def toggle():
        if trigger.props["aria-expanded"] == "true":
            close()
            return
        if on_open() is False:
            return
        title, intro, rule, derivation, example, error, _ = chapters[key]
        with slot, ui.element("aside").classes("learn-panel") as panel:
            with ui.element("div").classes("learn-heading"):
                heading = ui.label(TOPICS[family].title if family else title).props("role=heading aria-level=2")
                with ui.element("button").classes("learn-close").props('type=button aria-label="Close Learn"') as dismiss:
                    ui.icon("close").props("aria-hidden=true")
                dismiss.on("click", close)
            panel.props(f"aria-labelledby={heading.html_id} tabindex=-1")
            panel.on("keydown.esc", close)
            with ui.element("div").classes("learn-reading"):
                if family:
                    note = LESSONS[family]
                    if not in_lesson:
                        _link("Open application lesson", "/learn/" + family)
                    ui.html(render_math(note.principle))
                    _section("Application example", *note.example)
                    ui.label(title).classes("learn-related").props("role=heading aria-level=3")
                _link("Open full lesson", reference_url(key))
                ui.html(render_math(intro))
                if key in SIGNALS:
                    chapter = SIGNAL_BOOK[SIGNALS[key]]
                    for i, (heading, paragraph) in enumerate(chapter.sections):
                        _section(heading, paragraph, expanded=i == 0)
                    _section("Worked example", *chapter.example)
                else:
                    _section("The rule", rule, expanded=True)
                    _section("Why it works", derivation)
                    _section("Worked example", example)
                    for heading, paragraph in learn_coverage.sections(key):
                        _section(heading, paragraph)
                _section("Watch for", error)
        trigger.props("aria-expanded=true")
        _focus(panel)

    trigger.on("click", toggle)
