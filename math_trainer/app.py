import argparse
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

from fastapi import Request
from nicegui import ui

from . import hub, quiz_ui
from .items import load_bank
from .paths import PATHS, destination
from .practice import Event, advance, learner_view
from .review import choose, quick_items
from .store import Session, Stale, Store
from .study import NEXT, load_units
from .ui import render_attempt
from .topics import EXTRA_GUIDANCE, RELATED
from .validate import AREAS, validate_bank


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
    root = Path(__file__).resolve().parents[1]
    bank = load_bank(root / "content")
    groups = load_units(root / "study")
    if errors := validate_bank(bank):
        parser.error("\n".join(errors))
    store = Store(args.db)
    guided = quick_items(bank)
    quizzes_by_id = {unit.id: unit for group in groups.values() for unit in group}

    def finish(session):
        try:
            store.end(session, now())
        except Stale:
            pass
        ui.navigate.to(hub.return_url(session))

    def end(session):
        if session.quick or session.attempt.screen == "finished" or not session.available(bank):
            finish(session)
            return
        with ui.dialog() as dialog, ui.card().classes("confirm-end"):
            ui.label("End this exercise?").classes("topic-title")
            ui.label(hub.WARNING)
            with ui.row().classes("actions"):
                ui.button("Keep practising", on_click=dialog.close).props("unelevated no-caps")
                ui.button("Abandon exercise", on_click=lambda: finish(session)).props("flat no-caps")
        dialog.open()

    def launch(family, role):
        item = guided[f"{family}.{role}"]
        try:
            store.begin(item.area, item.minutes, now(), item=item, quick=True)
        except Stale:
            ui.notify("Resume or end your current session first.")
            return
        ui.navigate.to("/practice")

    def begin(area, minutes):
        stamp = now()
        item = choose(bank, store.history(), Session(area, minutes), stamp)
        if not item:
            ui.navigate.reload()
            return
        try:
            store.begin(area, minutes, stamp, item=item)
        except Stale:
            ui.navigate.reload()
            return
        ui.navigate.to("/practice")

    @ui.page("/")
    @ui.page("/concepts")
    @ui.page("/trainer")
    @ui.page("/learn")
    @ui.page("/session")
    def home(request: Request, topic: str = ""):
        path = request.url.path
        style()
        with ui.element("div").classes("hub"):
            hub.header(path)
            session = store.resume()
            progress = store.quizzes(quizzes_by_id)
            if path == "/":
                hub.home_notice(bank, store.history(), session, progress, quizzes_by_id, now(), end)
            else:
                pending = hub.resume(session, end)
            if path == "/session":
                with ui.element("section").classes("sheet schedule"):
                    hub.scheduled(bank, store.history(), now, begin, pending)
            else:
                hub.catalogue(path, guided, launch, topic, groups, quizzes_by_id, progress, store.lesson_checks())

    @ui.page("/learn/{key}")
    def learn(key: str, topic: str = ""):
        style()
        with ui.element("div").classes("hub"):
            target = destination(topic, key)
            hub.header("/learn", target or key)
            hub.resume(store.resume(), end)
            if key not in hub.LESSONS or f"{key}.bridge" not in guided or f"{key}.drill" not in guided:
                ui.label("Lesson unavailable.")
                ui.link("Browse lessons", "/learn")
                return
            def viewed():
                if key in AREAS:
                    store.viewed(key, now())

            viewed()
            hub.lesson(key, launch, store, quizzes_by_id, target, viewed)

    @ui.page("/quizzes")
    @ui.page("/quizzes/{key}")
    def quizzes(key: str = "", q: str = "", topic: str = ""):
        style()
        with ui.element("div").classes("hub"):
            target = destination(topic, key)
            hub.header("/quizzes", target)
            hub.resume(store.resume(), end)
            if unit := quizzes_by_id.get(key):
                def viewed():
                    # The learner can request help in a tab opened before a delayed check.
                    for family in AREAS:
                        if key == RELATED[family] or key in EXTRA_GUIDANCE.get(family, ()):
                            store.viewed(family, now())

                viewed()
                following = NEXT.get(key)
                if target and key != PATHS[target][-1]:
                    route = PATHS[target]
                    following = route[route.index(key) + 1]
                quiz_ui.quiz(unit, quizzes_by_id.get(following), store, target, quizzes_by_id,
                             launch, bank, now, viewed)
            else:
                quiz_ui.library(groups, store.quizzes(quizzes_by_id), q)

    @ui.page("/practice")
    def practice():
        style()
        session = store.resume()
        if not session:
            ui.navigate.to("/")
            return
        if not session.available(bank):
            with ui.element("div").classes("sheet"):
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

            def another():
                stamp = now()
                following = choose(bank, store.history(), current, stamp)
                if following:
                    try:
                        store.another(current, following, stamp)
                    except Stale:
                        pass
                ui.navigate.reload()

            render_attempt(learner_view(item, current.attempt), dispatch)
            if current.attempt.screen == "finished":
                with ui.element("section").classes("sheet follow-up"):
                    hub.follow_up(current, bank, store.history(), now(), another, launch)
            with ui.row().classes("sheet actions"):
                if current.attempt.screen != "finished":
                    ui.button("Save and leave", on_click=lambda: ui.navigate.to(hub.return_url(current))).props("flat no-caps")
                ui.button("End session", on_click=lambda: end(current)).props("flat no-caps")
            if not current.quick and current.attempt.screen != "finished":
                ui.label(hub.WARNING).classes("sheet note leave-note")

        display()

    print("Progress saves automatically. Press Ctrl+C to stop Math Trainer.", flush=True)
    try:
        ui.run(host="127.0.0.1", port=args.port, title="Math Trainer",
               show=not args.no_browser, reload=False, language="en-US", tailwind=False)
    except KeyboardInterrupt:
        # Uvicorn replays the interrupt after shutting down its server.
        pass
    print("Math Trainer closed. Progress saved.")


if __name__ == "__main__":
    main()
