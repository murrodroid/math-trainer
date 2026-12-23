import argparse
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi import Request
from nicegui import ui

from . import focused_ui, home_ui, hub, learn_panel, library_ui, modelling, quiz_ui, signal_ui, work_ui
from .catalogue import reference_url, SIGNALS, APPLICATIONS, INDEX, lesson_reference, references
from .items import load_bank
from .paths import PATHS, destination
from .practice import Event, advance, learner_view
from .review import choose, quick_items
from .rotation import Rotation
from .store import Session, Stale, Store
from .study import NEXT, load_units
from .ui import render_attempt
from .topics import EXTRA_GUIDANCE, RELATED
from .validate import AREAS, validate_bank


def now():
    return datetime.now(timezone.utc)


def main() -> None:
    parser = argparse.ArgumentParser(description="Practise mathematical modelling locally.")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--port", type=int, default=8080)
    progress = parser.add_mutually_exclusive_group()
    progress.add_argument("--db", type=Path, help="Use a specific progress database.")
    progress.add_argument("--guest", action="store_true",
                          help="Start fresh and discard guest progress when the server stops.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    bank = load_bank(root / "content")
    groups = load_units(root / "study")
    if errors := validate_bank(bank):
        parser.error("\n".join(errors))
    if args.guest:
        with TemporaryDirectory(prefix="math-trainer-guest-") as directory:
            serve(args, Store(Path(directory) / "practice.sqlite3"), bank, groups)
        print("Math Trainer closed. Guest progress discarded.")
    else:
        path = args.db or Path.home() / ".math-trainer" / "practice.sqlite3"
        serve(args, Store(path), bank, groups)
        print("Math Trainer closed. Progress saved.")


def serve(args, store, bank, groups):
    assets = Path(__file__).parent
    ui.add_head_html(f"<script>{(assets / 'theme.js').read_text()}</script>", shared=True)

    def style():
        for sheet in ("practice.css", "library.css", "theme.css", "learn_panel.css", "study_tabs.css", "modelling.css"):
            ui.add_css(assets / sheet)
        if args.guest:
            ui.label("Guest session · Progress clears on exit.").classes("note guest-notice")

    guided = quick_items(bank)
    quizzes_by_id = {unit.id: unit for group in groups.values() for unit in group}
    chapters = references(quizzes_by_id)
    rotation = Rotation(store)

    def guidance(key, *, external=True, chapter=False):
        if external:
            rotation.read(key, now())
            if chapter and key in SIGNALS:
                for related in signal_ui.BOOK[SIGNALS[key]].related:
                    guidance(related)
        for family in AREAS:
            if key in (APPLICATIONS[family], RELATED[family], *EXTRA_GUIDANCE.get(family, ())):
                store.viewed(family, now())

    def start(scope, mode="practice", redo=None, *, review=False):
        try:
            a = rotation.begin(scope, now(), mode, redo, named=scope in INDEX and not review)
        except Stale:
            if rotation.current():
                ui.navigate.to("/work")
            elif store.resume():
                ui.navigate.to("/practice")
            else:
                ui.navigate.to("/")
            return
        guidance(a.key, external=False)
        ui.navigate.to("/work")

    @ui.page("/work")
    def work():
        style()
        a = rotation.current()
        if not a:
            ui.navigate.to("/")
            return
        with ui.element("div").classes("hub"):
            hub.header("/")
            work_ui.exercise(a, rotation, now, start, chapters, lambda: guidance(a.key, chapter=True))

    @ui.page("/reference/{key}")
    def reference(key: str):
        if key in SIGNALS:
            return ui.navigate.to(reference_url(key))
        style()
        if key == "orthogonal-fit":
            ui.add_head_html(f"<script>{(assets / 'least_squares.js').read_text()}</script>")
        with ui.element("div").classes("hub"):
            hub.header("/learn", skill=key)
            if key not in INDEX:
                ui.link("Browse all skills", "/learn")
                return
            guidance(key)
            if rotation.current():
                ui.link("Resume practice", "/work")
            else:
                hub.resume(store.resume(), end)
            library_ui.reference(key, chapters, quizzes_by_id, rotation, start, guidance)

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
            guidance(APPLICATIONS[family])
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

    def resume():
        if rotation.current():
            with ui.row().classes("resume"):
                ui.label("Your problem is saved.")
                ui.link("Resume practice", "/work")
            return True
        session = store.resume()
        if (session and not session.quick and session.attempt.screen == "finished"
                and session.available(bank) and choose(bank, store.history(), session, now())):
            with ui.row().classes("resume"):
                ui.label(f"Mixed session · {session.remaining} minutes left")
                ui.link("Continue session", "/practice")
            return False
        return hub.resume(session, end)

    def preferred(skill, mode=None):
        if skill in INDEX:
            return skill
        prompts = rotation.prompts()
        return next((a.key for a in prompts if not a.result and a.mode == mode),
                    prompts[0].key if prompts else "orthogonal-fit")

    @ui.page("/")
    def home(topic: str = "", skill: str = "", field: str = "", subject: str = "", q: str = ""):
        style()
        with ui.element("div").classes("hub"):
            if topic in hub.TOPICS:
                hub.header("/", topic)
                resume()
                hub.topic_detail(topic, launch, quizzes_by_id, store.quizzes(quizzes_by_id),
                                 store.lesson_checks(), start)
                return
            key = preferred(skill)
            home_ui.render(key, q, chapters, quizzes_by_id, store.quizzes(quizzes_by_id),
                           store, rotation, bank, now(), start, resume, skill in INDEX)

    @ui.page("/learn")
    def library(field: str = "", subject: str = "", q: str = ""):
        style()
        with ui.element("div").classes("hub"):
            hub.header("/learn")
            resume()
            library_ui.directory(field, subject, q, chapters, quizzes_by_id, rotation, start)

    @ui.page("/learn/signals/{key}")
    def signal_chapter(key: str):
        style()
        with ui.element("div").classes("hub"):
            hub.header("/learn", skill="signal-" + key if key in signal_ui.BOOK else None)
            if key not in signal_ui.BOOK:
                ui.link("Browse signal processing", "/learn?field=signals")
                return
            resume()
            signal_ui.read(key, chapters, rotation, guidance, start)

    @ui.page("/intuition")
    @ui.page("/calculations")
    @ui.page("/concepts")
    @ui.page("/trainer")
    def study(request: Request, skill: str = ""):
        path = request.url.path
        mode = "intuition" if path in ("/intuition", "/concepts") else "calculations"
        key = preferred(skill, mode)
        if path != "/" + mode:
            ui.navigate.to(f"/{mode}?skill={key}")
            return
        style()
        with ui.element("div").classes("hub"):
            hub.header(path, skill=key)
            # A named question is a cue for an open unlabelled check of the same skill.
            active = rotation.current()
            guidance(key, external=bool(active and active.key == key))
            a = rotation.focus(key, mode, now())
            if a.result:
                try:
                    a = rotation.fresh(a, now())
                except Stale:
                    ui.navigate.reload()
                    return
            if a.screen != "work" or a.hint:
                guidance(key)
            focused_ui.render(a, rotation, now, chapters, guidance)

    @ui.page("/modelling")
    def modelling_case():
        style()
        with ui.element("div").classes("hub"):
            hub.header("/intuition")
            modelling.render(store, chapters, guidance)

    @ui.page("/session")
    def mixed():
        style()
        with ui.element("div").classes("hub"):
            hub.header("/")
            pending = resume()
            if not pending:
                schedule = rotation.schedule()
                if schedule and schedule[0][0] <= now():
                    with ui.row().classes("home-line"):
                        ui.label("An unseen application is ready.")
                        library_ui.button("Start delayed check", lambda: start("all", "delayed"), "outline")
                elif schedule:
                    ui.label(f"Next skill check · {schedule[0][0].astimezone():%a %d %b, %H:%M %Z}").classes("note")
            with ui.element("section").classes("sheet schedule"):
                hub.scheduled(bank, store.history(), now, begin, pending)
                library_ui.skill_summary(rotation, chapters)
                ui.label("Mix skills from all fields. After three different problem types solved independently, "
                         "an unseen application becomes available after three days. Related reading delays it by at least 24 hours.").classes("note")
                if not pending:
                    library_ui.button("Practise across fields", lambda: start("all"))

    @ui.page("/learn/{key}")
    def learn(key: str, topic: str = ""):
        style()
        with ui.element("div").classes("hub"):
            target = destination(topic, key)
            hub.header("/learn", target or key, skill=lesson_reference(key) if key in APPLICATIONS else None)
            if rotation.current():
                ui.link("Resume practice", "/work")
            else:
                hub.resume(store.resume(), end)
            if key not in hub.LESSONS or f"{key}.bridge" not in guided or f"{key}.drill" not in guided:
                ui.label("Lesson unavailable.")
                ui.link("Browse lessons", "/learn")
                return
            def viewed():
                guidance(APPLICATIONS[key])

            viewed()
            hub.lesson(key, launch, store, quizzes_by_id, target, viewed, rotation, chapters,
                       lambda: guidance(lesson_reference(key)))

    @ui.page("/quizzes")
    @ui.page("/quizzes/{key}")
    def quizzes(key: str = "", q: str = "", topic: str = ""):
        style()
        with ui.element("div").classes("hub"):
            target = destination(topic, key)
            hub.header("/learn", target, skill=key)
            if rotation.current():
                ui.link("Resume practice", "/work")
            else:
                hub.resume(store.resume(), end)
            if unit := quizzes_by_id.get(key):
                def viewed():
                    guidance(key)

                viewed()
                following = NEXT.get(key)
                if target and key != PATHS[target][-1]:
                    route = PATHS[target]
                    following = route[route.index(key) + 1]
                quiz_ui.quiz(unit, quizzes_by_id.get(following), store, target, quizzes_by_id,
                             launch, bank, now, viewed, start, rotation, chapters)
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
        with ui.element("div").classes("hub"):
            hub.header("/")
        item = bank[session.attempt.item_id]
        reference_key = lesson_reference(item.family, item.role)

        @ui.refreshable
        def display():
            current = session

            def save_event(event: Event):
                nonlocal session
                if current is not session:
                    return False
                updated = advance(item, current.attempt, event)
                try:
                    session = store.save(replace(current, attempt=updated), current.version, now())
                except Stale:
                    ui.navigate.reload()
                    return False
                return True

            def dispatch(event: Event):
                if save_event(event):
                    display.refresh()

            def open_learn():
                nonlocal current
                if current is not session:
                    return False
                if current.attempt.screen == "prompt":
                    if not save_event(Event("read")):
                        return False
                    # Keep this set of controls and the learner's inputs intact.
                    current = session
                guidance(APPLICATIONS[item.family])
                if reference_key != APPLICATIONS[item.family]:
                    guidance(reference_key)
                return True

            def mini_tab():
                notice = ""
                if current.attempt.screen == "prompt":
                    if current.attempt.stages[current.attempt.phase].read:
                        notice = "Help used on this step."
                    elif current.attempt.phase == "goal":
                        notice = "Opening Learn counts as help on Goal and Method."
                    else:
                        notice = "Opening Learn counts as help on this step."
                learn_panel.render(reference_key, chapters, open_learn, notice=notice, family=item.family)

            def another():
                stamp = now()
                following = choose(bank, store.history(), current, stamp)
                if following:
                    try:
                        store.another(current, following, stamp)
                    except Stale:
                        pass
                ui.navigate.reload()

            if current.attempt.screen in ("review", "finished"):
                rotation.read(APPLICATIONS[item.family], now())
            render_attempt(learner_view(item, current.attempt), dispatch, mini_tab)
            if current.attempt.screen == "finished":
                with ui.element("section").classes("sheet follow-up"):
                    hub.follow_up(current, bank, store.history(), now(), another, launch, start)
            with ui.row().classes("sheet actions"):
                if current.attempt.screen != "finished":
                    ui.button("Save and leave", on_click=lambda: ui.navigate.to(hub.return_url(current))).props("flat no-caps")
                ui.button("End session", on_click=lambda: end(current)).props("flat no-caps")
            if not current.quick and current.attempt.screen != "finished":
                ui.label(hub.WARNING).classes("sheet note leave-note")

        display()

    message = "Guest session. Progress clears on exit." if args.guest else "Progress saves automatically."
    print(f"{message} Press Ctrl+C to stop Math Trainer.", flush=True)
    try:
        ui.run(host="127.0.0.1", port=args.port, title="Math Trainer",
               show=not args.no_browser, reload=False, language="en-US", tailwind=False)
    except KeyboardInterrupt:
        # Uvicorn replays the interrupt after shutting down its server.
        pass


if __name__ == "__main__":
    main()
