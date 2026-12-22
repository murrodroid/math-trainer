import argparse
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

from nicegui import ui

from .items import load_bank
from .practice import Event, advance, learner_view
from .store import Stale, Store
from .ui import render_attempt
from .validate import validate_bank


def now():
    return datetime.now(timezone.utc)


def style():
    ui.colors(primary="#136348")
    ui.add_css(Path(__file__).with_name("practice.css"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Practise mathematical modelling locally.")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--db", type=Path, default=Path.home() / ".math-trainer" / "practice.sqlite3")
    args = parser.parse_args()
    bank = load_bank(Path(__file__).resolve().parents[1] / "content")
    if errors := validate_bank(bank):
        parser.error("\n".join(errors))
    store = Store(args.db)

    def end(session):
        try:
            store.end(session, now())
        except Stale:
            pass
        ui.navigate.to("/")

    @ui.page("/")
    def home():
        style()
        session = store.resume()

        def begin():
            try:
                store.begin(None, 10, now(), item=bank["filter-fit.case"])
            except Stale:
                pass
            ui.navigate.to("/practice")

        with ui.element("main").classes("sheet"):
            ui.html("Math Trainer", tag="h1")
            if session and session.attempt.screen != "finished":
                ui.button("Resume", on_click=lambda: ui.navigate.to("/practice")).props("no-caps")
                ui.button("End session", on_click=lambda: end(session)).props("flat no-caps")
            else:
                ui.button("Start 10 minutes", on_click=begin).props("no-caps")

    @ui.page("/practice")
    def practice():
        style()
        session = store.resume()
        if not session:
            ui.navigate.to("/")
            return
        if not session.available(bank):
            with ui.element("main").classes("sheet"):
                ui.label("The exercise changed. Your unfinished work won’t be graded.")
                ui.button("Return home", on_click=lambda: end(session)).props("no-caps")
            return
        item = bank[session.attempt.item_id]

        @ui.refreshable
        def display():
            current = session

            def dispatch(event: Event):
                nonlocal session
                if current is not session:
                    return
                updated = advance(item, current.attempt, event)
                try:
                    session = store.save(replace(current, attempt=updated), current.version, now())
                except Stale:
                    ui.navigate.reload()
                    return
                display.refresh()

            render_attempt(learner_view(item, current.attempt), dispatch)
            with ui.row().classes("sheet actions"):
                if current.attempt.screen != "finished":
                    ui.button("Save and leave", on_click=lambda: ui.navigate.to("/")).props("flat no-caps")
                ui.button("End session", on_click=lambda: end(current)).props("flat no-caps")

        display()

    ui.run(host="127.0.0.1", port=args.port, title="Math Trainer",
           show=not args.no_browser, reload=False, language="en-US", tailwind=False)


if __name__ == "__main__":
    main()
