"""Learn owns the full directory. Each skill opens a bookmarkable explanation."""

from functools import partial
from urllib.parse import urlencode

from nicegui import ui

from . import algebra_labs, hub, learn_coverage, signal_ui
from .catalogue import reference_url, SIGNALS, SIGNAL_SUBJECTS, APPLICATIONS, FIELDS, INDEX, MEMBERS, PREPARE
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
    "signals": ("sampling", "Turn samples into spectra, remove noise, separate sources and track changing signals."),
    "decisions": ("bellman", "Weigh present costs against future outcomes and learn from observations."),
}

# Several fields can lead to the same application without duplicating its history.
ALSO = {"algebra": ("projection", "linear-flow"), "ml": ("regression", "backpropagation", "gradient-descent"),
        "signals": ("filter-fit", "online-update"), "probability": ("regression", "risk-decision"),
        "dynamics": ("invariance", "bellman")}
ALIASES = {
    "orthogonal-fit": "least squares normal equations residual",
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


def matches(q, chapters, units):
    hits = {}
    for key, (area, branch) in INDEX.items():
        if key in SIGNALS:  # The guide handles titles, abbreviations and section keywords.
            continue
        title, subjects = FIELDS[area]
        unit = units.get(key)
        words = [title, subjects[branch][0], chapters[key][0], key.replace("-", " ")]
        gap, sections = learn_coverage.LESSONS[key]
        words.extend([gap, *(heading for heading, _ in sections)])
        if unit:
            words.append(unit.title)
        words.extend((ALIASES.get(key, ""), "discrete maths" if area == "foundations" else ""))
        if normalise(q) in normalise(" ".join(words)):
            hits.setdefault((area, branch), []).append(key)
    topics = [k for k, t in TOPICS.items() if normalise(q) in normalise(f"{t.title} {t.description}")]
    return hits, topics


def quiz_search(q, units):
    if any(q in (u.title + " " + u.idea + " " + u.id.replace("-", " ")).casefold() for u in units.values()):
        ui.link("Search the quiz library", "/quizzes?" + urlencode({"q": q}))


def search_box(query, refresh):
    search = ui.input(placeholder="Find a skill or application", value=query, on_change=refresh)
    search.props('type=search outlined dense aria-label="Search topics"').classes("search")
    with search.add_slot("prepend"):
        hub.icon("search")
    return search


def directory(field, subject, query, chapters, units, log, start):
    field = field if field in FIELDS else "algebra"
    rows = log.history()
    with ui.element("div").classes("page-title"):
        ui.label("Learn").props("role=heading aria-level=1").classes("display")
        search = search_box(query, lambda: body.refresh())
    with ui.row().classes("read-intro"):
        ui.label("Explore a field or look up a result. Each lesson starts with the idea behind it.").classes("intro")
        ui.link("Guided quizzes", "/quizzes")

    def activate(key):
        nonlocal field, subject
        field, subject = key, ""
        ui.navigate.history.replace(f"/learn?field={key}")
        body.refresh()
        ui.run_javascript("document.querySelector('.field-name')?.focus({preventScroll:true})")

    def link(key):
        title = chapters[key][0]
        record = evidence(rows.get(key, []))
        with ui.element("div").classes("skill-line"):
            ui.link(title, reference_url(key)).classes("skill-name")
            if record.attempts or key in rows:
                ui.label(record.status).classes("note")
            hub.icon("chevron_right")

    def applications(topics):
        if not topics:
            return
        ui.html("Guided applications", tag="h3")
        with ui.element("div").classes("applications"):
            for key in topics:
                button(TOPICS[key].title, partial(ui.navigate.to, f"/learn/{key}"), "outline")

    @ui.refreshable
    def body():
        q = (search.value or "").strip().casefold()
        if q:
            hits, topics = matches(q, chapters, units)
            with ui.element("section").classes("search-results"):
                button("Clear search", lambda: search.set_value(""), "flat")
                if not signal_ui.search_results(q) and not hits and not topics:
                    ui.label("No matching topics").classes("rating").props("role=status")
                quiz_search(q, units)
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
                    ui.html(diagram(illustration)).classes("field-art").props("aria-hidden=true")
                if field == "signals":
                    signal_ui.directory(log.store, subject, start)
                for i, (branch, (name, keys)) in enumerate(subjects.items()):
                    if branch in SIGNAL_SUBJECTS:
                        continue
                    with ui.element("details").classes("subject") as section:
                        if branch == subject or (not i and subject not in subjects):
                            section.props("open")
                        with ui.element("summary"):
                            ui.label(name)
                            ui.label(str(len(keys))).classes("note")
                            hub.icon("expand_more")
                        for key in keys:
                            link(key)
                        with ui.element("div").classes("subject-start"):
                            button("Mixed practice for this subject", partial(start, branch), "flat").props(
                                f'aria-label="Mixed practice for {name}"')
                button("Mixed practice across " + title, partial(start, field), "flat").classes("field-practice")
                primary = [k for k, v in APPLICATIONS.items() if INDEX[v][0] == field]
                applications(list(dict.fromkeys(primary + list(ALSO.get(field, ())))))
    body()


def practice_links(key, *, home=False):
    with ui.row().classes("study-actions"):
        if home:
            ui.link("Open lesson", reference_url(key)).classes("primary-link")
        ui.link("Try intuition", "/intuition?skill=" + key).classes("secondary-link" if home else "primary-link")
        ui.link("Solve a calculation", "/calculations?skill=" + key).classes("secondary-link")


def practice_actions(key, start, rows, *, quiz=False):
    practice_links(key)
    with ui.row().classes("actions extra-practice"):
        button("Mix question types", partial(start, key), "flat")
        button("Challenge me", partial(start, key, "challenge"), "flat")
        if quiz:
            ui.link("Guided quiz", "/quizzes/" + key)
    if rows:
        status = evidence(rows)
        with ui.element("details").classes("evidence"):
            ui.html(f"Practice record · {status.status}", tag="summary")
            if key in SIGNALS:
                ui.label(signal_record(status))
                ui.label("The delayed check tests method selection after three independent forms and a wait. "
                         "New numbers for the same calculation add no extra credit.").classes("note")
            else:
                ui.label(f"{status.independent} different problem types solved independently. "
                         f"Method {status.method}/{status.method_attempts} · Work {status.work}/{status.attempts}.")
                ui.label("Method and reasoning are self-assessed. A wrong number caps Work. "
                         "Repeated calculation types in Calculations and redos add no evidence. Strong requires three forms and a delayed check.").classes("note")


def signal_record(status):
    selection = f" · Method {status.method}/{status.method_attempts}" if status.method_attempts else ""
    return (f"{status.independent} of 4 practice forms solved independently"
            f" · Work {status.work}/{status.attempts}{selection}")



def topic_menu(key):
    with ui.element("details").classes("chapter-topics"):
        with ui.element("summary"):
            ui.label("More in this lesson")
            hub.icon("expand_more")
        with ui.element("nav").props('aria-label="Lesson sections"'):
            for i, (heading, _) in enumerate(learn_coverage.sections(key), 1):
                ui.link(heading, f"#topic-{i}")


def topic_reading(key):
    for i, (heading, paragraph) in enumerate(learn_coverage.sections(key), 1):
        ui.html(heading, tag="h2").props(f"id=topic-{i} tabindex=-1")
        ui.html(render_math(paragraph)).classes("topic-reading")


def reference(key, chapters, units, log, start, guidance):
    field, branch = INDEX[key]
    title, subjects = FIELDS[field]
    subject, keys = subjects[branch]
    name, intro, principle, reasoning, example, error, source = chapters[key]
    rows = log.history().get(key, [])
    with ui.element("article").classes("sheet lesson chapter"):
        fit = key == "orthogonal-fit"
        with ui.element("div").classes("illustrated-opening" if fit else "chapter-opening"):
            with ui.element("div"):
                with ui.element("nav").classes("crumbs").props('aria-label="Study path"'):
                    ui.link(title, f"/learn?field={field}")
                    hub.icon("chevron_right")
                    ui.link(subject, f"/learn?field={field}&subject={branch}")
                ui.label(name).classes("display").props("role=heading aria-level=1")
                if fit:
                    ui.label("Two readings are 2 and 4. Your model must predict the same value for both. "
                             "How close can it get?").classes("lead")
                    ui.label("Imagine the readings as one point in a plane. Every prediction the model can make "
                             "lies on the diagonal. The shortest route to that line meets it at a right angle.")
                    ui.label("Move the prediction along the line. Watch the orange error segment.")
                else:
                    ui.html(render_math(intro)).classes("lead")
                with ui.row().classes("chapter-jumps"):
                    ui.link("Jump to the rule", "#rule")
                    ui.link("Derivation", "#why")
                    ui.link("Worked example", "#example")
                    ui.link("Practice", "#practice")
                topic_menu(key)
            if fit:
                ui.element("fit-illustration")
        before = PREPARE.get(key, ())
        if before:
            with ui.element("div").classes("links"):
                ui.label("Prerequisites").classes("note")
                for prereq in before:
                    ui.link(chapters[prereq][0], f"/reference/{prereq}")
        for anchor, label, text in (("rule", "The rule", principle), ("why", "Why it works", reasoning),
                                    ("example", "Worked example", example)):
            ui.html(label, tag="h2").props(f"id={anchor} tabindex=-1")
            if fit and anchor == "example":
                ui.html(render_math("For the two readings, the residual $(2-t,4-t)$ is perpendicular to "
                                    "$(1,1)$ when $(2-t)+(4-t)=0$. This gives $t=3$ and squared error $2$. "
                                    "Now try a model with a different direction.")).classes("fit-example")
            ui.html(render_math(text))
        topic_reading(key)
        if key in algebra_labs.LABS:
            algebra_labs.render(key, chapters, guidance)
        ui.html("Watch for", tag="h2")
        ui.html(render_math(error))
        ui.label(source).classes("source note")
        if field == "signals":
            with ui.element("div").classes("links"):
                ui.link("Signal processing guide", "/learn?field=signals")
        ui.html("Test your understanding", tag="h2").props("id=practice tabindex=-1")
        practice_actions(key, start, rows, quiz=key in units)
        for topic, skill in APPLICATIONS.items():
            if skill == key:
                ui.link("Apply it · " + TOPICS[topic].title, f"/?topic={topic}").classes("next-link")
        connections = [k for k, prereqs in PREPARE.items() if key in prereqs]
        if connections:
            with ui.element("div").classes("links"):
                ui.label("Used in").classes("note")
                for other in connections:
                    ui.link(chapters[other][0], reference_url(other))
        if keys.index(key) + 1 < len(keys):
            later = keys[keys.index(key) + 1]
            ui.link("Read next · " + chapters[later][0], reference_url(later)).classes("next-link")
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
                ui.link(chapters[key][0], reference_url(key))
                details = (signal_record(stats) if key in SIGNALS else
                           f"Method {stats.method}/{stats.method_attempts} · Work {stats.work}/{stats.attempts}")
                ui.label(f"{stats.status} · {details}").classes("note")
