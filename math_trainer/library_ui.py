"""One directory, shared by study and practice. All skill links are bookmarkable."""

from functools import partial
from urllib.parse import urlencode

from nicegui import ui

from . import algebra_labs, hub
from .catalogue import APPLICATIONS, FIELDS, INDEX, MEMBERS, PREPARE
from .diagrams import diagram
from .maths import render_math
from .rotation import evidence
from .topics import TOPICS


FIELD_ART = {
    "algebra": ("linear-maps", "Explore vectors and transformations, then use them to solve systems and approximate data."),
    "foundations": ("counting", "Build an argument, count possibilities and connect objects through graphs."),
    "calculus": ("invariance", "Describe local change, approximate functions and add up small contributions."),
    "probability": ("conditioning", "Turn observations into probabilities and quantify uncertainty in predictions."),
    "optimisation": ("gradient-descent", "Find better solutions and decide when a local optimum is enough."),
    "dynamics": ("linear-flow", "Follow a system through time and see how feedback changes its behaviour."),
    "ml": ("backpropagation", "Fit and evaluate models, from a straight line to a network with attention."),
    "signals": ("sampling", "Follow information through sampling, transformation and filtering."),
    "decisions": ("bellman", "Weigh present costs against future outcomes and learn from observations."),
}

# Several fields can lead to the same application without duplicating its history.
ALSO = {"algebra": ("projection", "linear-flow"), "ml": ("regression", "backpropagation", "gradient-descent"),
        "signals": ("filter-fit", "online-update"), "probability": ("regression", "risk-decision"),
        "dynamics": ("invariance", "bellman")}
MODES = {"/concepts": "concept", "/trainer": "paper"}
TITLES = {"/": "Choose a topic", "/learn": "Learn", "/concepts": "Concepts", "/trainer": "Paper trainer"}
ALIASES = {
    "qr": "Gram-Schmidt Gram Schmidt orthonormalisation",
    "elimination": "row reduction row echelon Gauss Jordan",
    "rank-nullity": "null space kernel dimension theorem",
    "conditional-means": "conditional expectation tower property",
    "averages-and-approximation": "expected value expectation law of large numbers",
    "fourier-bins": "Fourier transform DFT",
    "fft-scaling": "fast Fourier transform",
    "gradient-step": "loss update learning rate",
    "shared-gradients": "backpropagation backprop chain rule",
    "bayes": "posterior prior conditional probability",
    "pca": "principal components",
    "bellman-step": "Bellman equation optimal control",
    "constraints": "Lagrange multipliers",
}


def normalise(s):
    return s.casefold().replace("–", "-").replace("-", " ").replace("ization", "isation").strip()


def button(label, fn, style="unelevated"):
    return ui.button(label, on_click=fn).props("no-caps " + style)


def directory(path, field, subject, query, chapters, units, log, start, launch):
    field = field if field in FIELDS else "algebra"
    mode = MODES.get(path, "practice")
    rows = log.history()
    with ui.element("div").classes("page-title"):
        ui.label(TITLES[path]).props("role=heading aria-level=1").classes("display")
        search = ui.input(placeholder="Find a skill or application", value=query, on_change=lambda: body.refresh())
        search.props('type=search outlined dense aria-label="Search topics"').classes("search")
        with search.add_slot("prepend"):
            hub.icon("search")
    if path == "/learn":
        ui.label("Open a skill for its derivation, worked example and practice.").classes("intro")
    elif path in MODES:
        ui.label("Choose a skill to explain a decision or test a claim." if mode == "concept" else
                 "Choose a skill for a calculation. Use paper or check your answer here.").classes("intro")

    def activate(key):
        nonlocal field, subject
        field, subject = key, ""
        ui.navigate.history.replace(f"{path}?field={key}")
        body.refresh()
        ui.run_javascript("document.querySelector('.field-name')?.focus({preventScroll:true})")

    def link(key):
        title = chapters[key][0]
        record = evidence(rows.get(key, []))
        with ui.element("div").classes("skill-line"):
            if path in MODES:
                button(title, partial(start, key, mode), "flat").classes("skill-name")
            else:
                ui.link(title, "/reference/" + key).classes("skill-name")
            if record.attempts or key in rows:
                ui.label(record.status).classes("note")
            if path not in MODES:
                button("Practise", partial(start, key), "flat").props(f'aria-label="Practise {title}"')

    def applications(topics):
        if not topics:
            return
        ui.html("Guided applications", tag="h3")
        with ui.element("div").classes("applications"):
            for key in topics:
                if path in MODES:
                    fn = partial(launch, key, "bridge" if mode == "concept" else "drill")
                else:
                    url = f"/learn/{key}" if path == "/learn" else f"/?topic={key}"
                    fn = partial(ui.navigate.to, url)
                button(TOPICS[key].title, fn, "outline")

    @ui.refreshable
    def body():
        q = (search.value or "").strip().casefold()
        if q:
            hits = {}
            for key, (area, branch) in INDEX.items():
                title, subjects = FIELDS[area]
                unit = units.get(key)
                words = [title, subjects[branch][0], chapters[key][0], key.replace("-", " ")]
                if unit:
                    words.append(unit.title)
                words.extend((ALIASES.get(key, ""), "discrete maths" if area == "foundations" else ""))
                if normalise(q) in normalise(" ".join(words)):
                    hits.setdefault((area, branch), []).append(key)
            topics = [k for k, t in TOPICS.items() if q in f"{t.title} {t.description}".casefold()]
            with ui.element("section").classes("search-results"):
                button("Clear search", lambda: search.set_value(""), "flat")
                if not hits and not topics:
                    ui.label("No matching topics").classes("rating").props("role=status")
                if any(q in (u.title + " " + u.idea + " " + u.id.replace("-", " ")).casefold()
                       for u in units.values()):
                    ui.link("Search the quiz library", "/quizzes?" + urlencode({"q": q}))
                applications(topics)
                for (area, branch), keys in hits.items():
                    title, subjects = FIELDS[area]
                    ui.label(f"{title} / {subjects[branch][0]}").classes("rating")
                    for key in keys:
                        link(key)
            return

        with ui.element("div").classes("atlas"):
            with ui.element("div").classes("fields"):
                for key, (title, _) in FIELDS.items():
                    with ui.element("button").classes("topic").props(
                            f'aria-label="{title}" aria-pressed="{str(key == field).lower()}"'
                    ).on("click", partial(activate, key)):
                        hub.icon(TOPICS[FIELD_ART[key][0]].icon)
                        ui.label(title)
                        hub.icon("chevron_right")
            ui.select({k: v[0] for k, v in FIELDS.items()}, label="Field", value=field,
                      on_change=lambda e: activate(e.value)).classes("mobile-picker").props("outlined")
            with ui.element("section").classes("field-index"):
                title, subjects = FIELDS[field]
                illustration, description = FIELD_ART[field]
                with ui.element("div").classes("field-intro"):
                    with ui.element("div"):
                        ui.label(title).props("role=heading aria-level=2 tabindex=-1").classes("field-name")
                        ui.label(description).classes("description")
                        button("Practise this field", partial(start, field, mode))
                    ui.html(diagram(illustration)).classes("field-art").props("aria-hidden=true")
                for i, (branch, (name, keys)) in enumerate(subjects.items()):
                    with ui.element("details").classes("subject") as section:
                        if branch == subject or (not i and subject not in subjects):
                            section.props("open")
                        with ui.element("summary"):
                            ui.label(name)
                            ui.label(str(len(keys))).classes("note")
                            hub.icon("expand_more")
                        with ui.element("div").classes("subject-start"):
                            button("Practise this subject", partial(start, branch, mode), "outline").props(
                                f'aria-label="Practise {name}"')
                        for key in keys:
                            link(key)
                primary = [k for k, v in APPLICATIONS.items() if INDEX[v][0] == field]
                applications(list(dict.fromkeys(primary + list(ALSO.get(field, ())))))
    body()


def reference(key, chapters, units, log, start, guidance):
    field, branch = INDEX[key]
    title, subjects = FIELDS[field]
    subject, keys = subjects[branch]
    name, intro, principle, reasoning, example, error, source = chapters[key]
    rows = log.history().get(key, [])
    with ui.element("article").classes("sheet lesson chapter"):
        with ui.element("nav").classes("crumbs").props('aria-label="Study path"'):
            ui.link(title, f"/learn?field={field}")
            hub.icon("chevron_right")
            ui.link(subject, f"/learn?field={field}&subject={branch}")
        ui.label(name).classes("display").props("role=heading aria-level=1")
        ui.html(render_math(intro)).classes("lead")
        with ui.row().classes("actions"):
            button("Practise", partial(start, key))
            button("Concepts", partial(start, key, "concept"), "outline")
            button("Paper trainer", partial(start, key, "paper"), "outline")
            if key in units:
                ui.link("Quiz", "/quizzes/" + key)
        if rows:
            status = evidence(rows)
            with ui.element("details").classes("evidence"):
                ui.html(f"Practice record · {status.status}", tag="summary")
                ui.label(f"{status.independent} different problem types solved independently. "
                         f"Method {status.method}/{status.attempts} · Work {status.work}/{status.attempts}.")
                ui.label("Method and reasoning are self-assessed. A wrong number caps Work. "
                         "Exact repeats and redos are excluded. Strong requires three types and a delayed check.").classes("note")
        before = PREPARE.get(key, ())
        if before:
            with ui.element("div").classes("links"):
                ui.label("Prerequisites").classes("note")
                for prereq in before:
                    ui.link(chapters[prereq][0], f"/reference/{prereq}")
        for label, text in (("The rule", principle), ("Why it works", reasoning), ("Worked example", example)):
            ui.html(label, tag="h2")
            ui.html(render_math(text))
        if key in algebra_labs.LABS:
            algebra_labs.render(key, chapters, guidance)
        ui.html("Watch for", tag="h2")
        ui.html(render_math(error))
        ui.label(source).classes("source note")
        ui.html("Put it to work", tag="h2")
        with ui.row().classes("actions"):
            button("Practise this skill", partial(start, key))
            button("Challenge me", partial(start, key, "challenge"), "outline")
        for topic, skill in APPLICATIONS.items():
            if skill == key:
                ui.link("Apply it · " + TOPICS[topic].title, f"/?topic={topic}").classes("next-link")
        connections = [k for k, prereqs in PREPARE.items() if key in prereqs]
        if connections:
            with ui.element("div").classes("links"):
                ui.label("Used in").classes("note")
                for other in connections:
                    ui.link(chapters[other][0], "/reference/" + other)
        if keys.index(key) + 1 < len(keys):
            later = keys[keys.index(key) + 1]
            ui.link("Read next · " + chapters[later][0], "/reference/" + later).classes("next-link")
        ui.link("Back to " + subject, f"/learn?field={field}&subject={branch}").classes("next-link")


def skill_summary(log, chapters):
    ui.html("Skill practice", tag="h2")
    rows = log.history()
    attempts = [a for series in rows.values() for a in series if a.form == 4 and a.result]
    if attempts:
        passed = sum(a.result == "independent" for a in attempts)
        ui.label(f"Unseen applications solved independently · {passed} / {len(attempts)}")
        ui.label("Includes every reserved problem opened and finished or abandoned.").classes("note")
    if rows:
        with ui.element("details").classes("worked"):
            ui.html("My skill history", tag="summary")
            for key, series in sorted(rows.items(), key=lambda pair: -pair[1][-1].id):
                stats = evidence(series)
                ui.link(chapters[key][0], "/reference/" + key)
                ui.label(f"{stats.status} · Method {stats.method}/{stats.attempts} · Work {stats.work}/{stats.attempts}").classes("note")
