"""Practice across fields, subjects and skills with a separately reserved application."""

import json
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timedelta
from random import Random
from secrets import randbits

from . import algebra_problems, core_skills
from .catalogue import ALGEBRA, INDEX, MEMBERS, SIGNALS
from .store import Stale


@dataclass(frozen=True)
class Task:
    ask: str
    target: float | None
    hint: str
    why: str

    @property
    def tolerance(self):
        return 0 if self.target is None or round(self.target, 3) == self.target else .0005

    @property
    def answer(self):
        return f"{self.target:.3f}" if self.tolerance else str(self.target)


# Separate the new deck from the original 48-bit seeds used in saved and mixed rounds.
CALCULATION_BASE = 1 << 48


def issue(key, form, seed):
    if key in SIGNALS:
        from .signal_practice import build
        return Task(*build(key, form, seed))
    if form in (0, 2) and seed >= CALCULATION_BASE:
        from .calculations import build
        return build(key, form, seed)
    rng = Random(seed)
    if key in ALGEBRA:
        return Task(*algebra_problems.build(key, form, rng))
    if key in core_skills.CORE:
        return Task(*core_skills.build(key, form, rng))
    from . import foundation_notes, statistics_notes, application_notes
    book = next(m for m in (foundation_notes, statistics_notes, application_notes) if key in m.NOTES)
    if form == 0:
        return Task(*book.build(key, rng))
    if form == 4:
        ask, solution = book.NOTES[key][-2:]
        return Task(ask, None, "State what is known at the decision point. What would change the result?", solution)
    if book is foundation_notes:
        from .foundation_variants import build
    elif book is statistics_notes:
        from .statistics_variants import build
    else:
        from .application_variants import build
    return Task(*build(key, form, rng))


@dataclass(frozen=True)
class Round:
    key: str
    scope: str
    form: int
    seed: int
    task: Task
    mode: str
    started: str
    id: int = 0
    version: int = 0
    screen: str = "goal"
    helped: bool = False
    first: str = ""
    method: bool | None = None
    work: bool | None = None
    result: str = ""
    ended: str = ""
    repeat: bool = False
    hint: bool = False
    last_read: str = ""
    work_helped: bool = False
    setup: bool | None = None
    named: bool = False
    reasoning: str = ""  # Stable identity across changes of givens.
    shared_at: str = ""  # Own feedback shown to a parallel checkpoint.

    @property
    def label(self):
        if self.mode == "redo":
            return "Redo"
        if self.form == 4:
            return "Delayed check"
        if self.repeat:
            return "Review"
        return "Challenge" if self.mode == "challenge" else "Practice"


def transition(a, event, now):
    """Only accepted work changes this state. A number never grades the method."""
    if a.result:
        raise Stale
    focused = a.mode in ("intuition", "calculations")
    if event == "abandon":
        return replace(a, result="abandoned", screen="done", ended=now.isoformat())
    if a.screen == "goal" and event in ("commit", "pass"):
        return replace(a, screen="work", helped=a.helped or event == "pass")
    if a.screen == "work":
        if focused and event == "read":
            return replace(a, work_helped=True, last_read=now.isoformat())
        if event == "hint":
            return replace(a, hint=True)
        if event in ("correct", "wrong", "compare"):
            compare = {"intuition": "rating", "calculations": "setup"}.get(a.mode, "method")
            return replace(a, screen="work" if event == "wrong" else compare, first=a.first or event)
    if event in ("yes", "no"):
        if a.screen == "setup":
            return replace(a, screen="rating", setup=event == "yes" and not a.work_helped and not a.hint)
        if a.screen == "method":
            if a.named:
                return replace(a, screen="rating", setup=event == "yes" and not a.helped)
            return replace(a, screen="rating", method=event == "yes" and not a.helped)
        if a.screen == "rating":
            work = event == "yes" and a.first != "wrong" and not (a.hint or a.work_helped)
            valid = a.mode == "intuition" or (a.setup if focused or a.named else a.method)
            result = "independent" if work and valid else "assisted"
            if a.mode == "redo":
                result = "redo"
            return replace(a, work=work, screen="done", result=result, ended=now.isoformat())
    raise Stale


@dataclass(frozen=True)
class Evidence:
    status: str
    independent: int
    transfer: bool
    attempts: int
    method: int
    work: int
    method_attempts: int


def evidence(rows):
    completed = [a for a in rows if a.result in ("independent", "assisted") and not a.repeat]
    forms = {a.form for a in completed if a.form != 4 and a.result == "independent"}
    transfer = any(a.form == 4 and a.result == "independent" for a in completed)
    if completed and completed[-1].result == "assisted":
        status = "Needs review"
    elif transfer and len(forms) >= 3:
        status = "Strong"
    elif len(forms) >= 2:
        status = "Developing"
    elif rows:
        status = "Introduced"
    else:
        status = "Unexplored"
    return Evidence(status, len(forms), transfer, len(completed),
                    sum(bool(a.method) for a in completed), sum(bool(a.work) for a in completed),
                    sum(a.method is not None for a in completed))


DAY = timedelta(days=1)


def ready_at(rows, read=None):
    if any(a.form == 4 for a in rows):
        return None
    if evidence(rows).independent < 3:
        return None
    last = max(datetime.fromisoformat(a.ended or a.started) for a in rows)
    return max(last + 3*DAY, (read or last) + DAY)


def select(keys, history, now, rng):
    """Prioritise spaced repairs, then rotate unused skills and least recent practice."""
    def priority(key):
        rows = history.get(key, [])
        if not rows:
            return 1, 0
        a = rows[-1]
        age = now - datetime.fromisoformat(a.ended or a.started)
        if age >= DAY and evidence(rows).status == "Needs review":
            return 0, a.id
        if age >= 7*DAY:
            return 0, a.id
        return 2, a.id

    return min(rng.sample(keys, len(keys)), key=priority)


FORMS = {"practice": (0, 1, 2, 3), "concept": (1, 3), "paper": (0, 2),
         "intuition": (1, 3), "calculations": (0, 2), "challenge": (3, 1), "delayed": (4,)}


def generate(scope, key, mode, rows, now, *, views=()):
    if mode == "intuition":
        from .intuition import draw
        form, seed, task, group, repeat = draw(key, rows, views, Random(randbits(48)))
        return Round(key, scope, form, seed, task, mode, now.isoformat(), repeat=repeat,
                     reasoning=group if group != task.ask else "")
    # Rotate mathematical demands first. Within each, prefer an unrecognised prompt.
    recent = {a.form: i for i, a in enumerate(rows, 1)}
    forms = sorted(FORMS[mode], key=lambda f: recent.get(f, 0))
    if mode == "calculations" or (key in SIGNALS and forms[0] in (0, 2)):
        from .calculations import draw_calculation, method
        requested = None if mode == "calculations" else forms[0]
        form, seed = draw_calculation(rows, views, Random(randbits(48)), form=requested)
        if key not in SIGNALS:
            seed += CALCULATION_BASE
        group = method(form, seed)
        from .intuition import rated_groups
        repeat = group in rated_groups(rows)
        return Round(key, scope, form, seed, issue(key, form, seed), mode, now.isoformat(),
                     repeat=repeat, reasoning=group)
    seen = {a.task.ask: i for i, a in enumerate(rows, 1)}
    if key in SIGNALS and forms[0] in (1, 3):
        # Exhaust the requested verbal form before reusing its oldest question.
        form = forms[0]
        rng = Random(randbits(48))
        seed = min(range(10), key=lambda s: (seen.get(issue(key, form, s).ask, 0), rng.random()))
        task = issue(key, form, seed)
        return Round(key, scope, form, seed, task, mode, now.isoformat(), repeat=task.ask in seen)
    fallback = None
    for form in forms:
        for _ in range(32):
            seed = randbits(48)
            task = issue(key, form, seed)
            fresh = task.ask not in seen
            case = Round(key, scope, form, seed, task, mode, now.isoformat(), repeat=not fresh)
            if fresh:
                return case
            if fallback is None or seen[case.task.ask] < seen[fallback.task.ask]:
                fallback = case
    return fallback


def _unpack(row):
    fields = json.loads(row["payload"])
    task = fields.pop("task")
    return replace(Round(task=Task(**task), **fields), id=row["id"])


class Rotation:
    """One local checkpoint. Store the generated material, never the learner's input."""

    def __init__(self, store):
        self.store = store

    @staticmethod
    def _history(db):
        by_key = {}
        for row in db.execute("SELECT id,payload FROM skill_rounds ORDER BY id"):
            a = _unpack(row)
            by_key.setdefault(a.key, []).append(a)
        for rows in by_key.values():
            rows.sort(key=lambda a: (a.ended or a.started, a.id))
        return by_key

    def history(self):
        with self.store._connect() as db:
            return self._history(db)

    def current(self):
        with self.store._connect() as db:
            row = db.execute("SELECT id,payload FROM skill_rounds WHERE active=1").fetchone()
            return _unpack(row) if row else None

    def prompts(self):
        with self.store._connect() as db:
            return [_unpack(r) for r in db.execute("SELECT id,payload FROM study_prompts ORDER BY updated DESC,id DESC")]

    @staticmethod
    def _new_prompt(db, key, mode, now, previous=None):
        rows = Rotation._history(db).get(key, [])
        views = []
        if previous and mode == "intuition":
            from .intuition import identity
            name = identity(previous)
            skipped = not previous.result
            if skipped and not previous.reasoning and name != previous.task.ask:
                # A pending pre-expansion reroll belongs to the same old visit.
                skipped = not any(r.mode == "intuition" and identity(r) == name for r in rows)
            # One row per reasoning task, including skips. Never grade a view.
            db.execute("""
                INSERT INTO intuition_views(id,skill,prompt,skips) VALUES(?,?,?,?)
                ON CONFLICT(skill,prompt) DO UPDATE SET id=excluded.id, skips=skips+excluded.skips
            """, (previous.id, key, name, int(skipped)))
            views = db.execute("SELECT prompt,skips FROM intuition_views WHERE skill=? ORDER BY id",
                               (key,)).fetchall()
        elif previous and mode == "calculations" and previous.reasoning:
            db.execute("""
                INSERT INTO signal_calculation_views(id,skill,form,seed,visits) VALUES(?,?,?,?,1)
                ON CONFLICT(skill,form,seed) DO UPDATE SET id=excluded.id, visits=visits+1
            """, (previous.id, key, previous.form, previous.seed % 32))
            views = db.execute("SELECT form,seed,visits FROM signal_calculation_views WHERE skill=? ORDER BY id",
                               (key,)).fetchall()
        elif previous and not previous.result and mode != "calculations":
            rows.append(previous)
        a = replace(generate(key, key, mode, rows, now, views=views), screen="work")
        cursor = db.execute("INSERT INTO study_prompts(skill,mode,payload,updated) VALUES(?,?,?,?)",
                            (key, mode, json.dumps(asdict(a)), now.isoformat()))
        return replace(a, id=cursor.lastrowid)

    def focus(self, key, mode, now):
        """One resumable prompt per named skill and tab. Browsing adds no evidence."""
        if key not in INDEX or mode not in ("intuition", "calculations"):
            raise ValueError("Invalid study topic or tab")
        with self.store._connect(write=True) as db:
            row = db.execute("SELECT id,payload FROM study_prompts WHERE skill=? AND mode=?", (key, mode)).fetchone()
            return _unpack(row) if row else self._new_prompt(db, key, mode, now)

    @staticmethod
    def _verify_prompt(db, a):
        row = db.execute("SELECT id,payload FROM study_prompts WHERE id=?", (a.id,)).fetchone()
        if not row or _unpack(row) != a:
            raise Stale

    def fresh(self, a, now):
        with self.store._connect(write=True) as db:
            self._verify_prompt(db, a)
            db.execute("DELETE FROM study_prompts WHERE id=?", (a.id,))
            return self._new_prompt(db, a.key, a.mode, now, a)

    def _check_repeat(self, db, changed):
        # A saved checkpoint can predate grouping or a rating in another tab.
        if changed.result not in ("independent", "assisted"):
            return changed
        from .intuition import identity, rated_groups
        rows = self._history(db).get(changed.key, [])
        if changed.mode in ("intuition", "calculations") or changed.key in SIGNALS:
            return replace(changed, repeat=identity(changed) in rated_groups(rows))
        if changed.form in (0, 2):
            # Preserve the existing unlabelled method-selection assessment. A named
            # calculation already rated on this same demand still counts as review.
            direct = rated_groups(r for r in rows if r.mode == "calculations")
            return replace(changed, repeat=changed.repeat or identity(changed) in direct)
        return changed

    def act(self, a, event, now):
        """Keep guided work separate from the single unlabelled session checkpoint."""
        with self.store._connect(write=True) as db:
            self._verify_prompt(db, a)
            read = db.execute("SELECT opened FROM skill_reading WHERE skill=?", (a.key,)).fetchone()
            if a.screen == "work" and read and read[0] >= a.started:
                a = replace(a, work_helped=True, last_read=read[0])
            changed = replace(transition(a, event, now), version=a.version + 1)
            changed = self._check_repeat(db, changed)
            if event in ("read", "hint", "compare", "correct"):
                # This display can reveal the method in a parallel, unlabelled attempt.
                db.execute("INSERT OR REPLACE INTO skill_reading VALUES (?,?)", (a.key, now.isoformat()))
            payload = json.dumps(asdict(changed))
            db.execute("UPDATE study_prompts SET payload=?,updated=? WHERE id=?", (payload, now.isoformat(), a.id))
            if changed.result:
                db.execute("INSERT INTO skill_rounds(payload, active) VALUES(?,0)", (payload,))
            return changed

    @staticmethod
    def _schedule(db, history):
        times = {r["skill"]: datetime.fromisoformat(r["opened"])
                 for r in db.execute("SELECT * FROM skill_reading")}
        return sorted((due, key) for key, rows in history.items()
                      if (due := ready_at(rows, times.get(key))))

    def schedule(self):
        with self.store._connect() as db:
            return self._schedule(db, self._history(db))

    def due(self, now):
        return [key for due, key in self.schedule() if due <= now]

    def revisit(self, now):
        """Return spaced practice separately from the one-shot delayed checks."""
        scheduled = {key for _, key in self.schedule()}
        review = []
        for key, rows in self.history().items():
            last = rows[-1]
            if key in scheduled or not last.ended or not evidence(rows).attempts:
                continue
            interval = DAY if evidence(rows).status == "Needs review" else 7 * DAY
            due = datetime.fromisoformat(last.ended) + interval
            if due <= now:
                review.append((due, key))
        return [key for _, key in sorted(review)]

    def read(self, key, now):
        with self.store._connect() as db:
            db.execute("INSERT OR REPLACE INTO skill_reading VALUES (?,?)", (key, now.isoformat()))

    def begin(self, scope, now, mode="practice", redo=None, *, named=False):
        with self.store._connect(write=True) as db:
            if (db.execute("SELECT 1 FROM skill_rounds WHERE active=1").fetchone()
                    or db.execute("SELECT 1 FROM attempts WHERE status='active'").fetchone()):
                raise Stale
            rows = self._history(db)
            if redo is not None:
                row = db.execute("SELECT * FROM skill_rounds WHERE id=?", (redo,)).fetchone()
                if not row:
                    raise Stale
                old = _unpack(row)
                if old.form == 4 or old.result == "abandoned":
                    raise Stale
                a = Round(old.key, old.scope, old.form, old.seed, old.task, "redo", now.isoformat(),
                          repeat=True, named=old.named)
            else:
                if mode == "delayed":
                    due = [k for date, k in self._schedule(db, rows) if date <= now]
                    if scope != "all" or not due:
                        raise Stale
                    key = due[0]
                else:
                    key = select(MEMBERS[scope], rows, now, Random(randbits(48)))
                a = generate(scope, key, mode, rows.get(key, []), now)
                # Ordinary signal drills can specify an algorithm even in a mixed session.
                a = replace(a, named=named or (a.key in SIGNALS and a.form != 4))
            cursor = db.execute("INSERT INTO skill_rounds(payload, active) VALUES (?,1)",
                                (json.dumps(asdict(a)),))
            return replace(a, id=cursor.lastrowid)

    def move(self, a, event, now):
        with self.store._connect(write=True) as db:
            row = db.execute("SELECT * FROM skill_rounds WHERE id=? AND active=1", (a.id,)).fetchone()
            if not row or _unpack(row) != a:
                raise Stale
            # A reference in another tab counts once, against the open stage.
            read = db.execute("SELECT opened FROM skill_reading WHERE skill=?", (a.key,)).fetchone()
            if read and read[0] >= a.started and read[0] > max(a.last_read, a.shared_at):
                a = replace(a, last_read=read[0])
                if a.screen == "goal":
                    a = replace(a, helped=True)
                elif a.screen == "work" or a.form == 4:
                    a = replace(a, work_helped=True)
            changed = replace(transition(a, event, now), version=a.version+1)
            changed = self._check_repeat(db, changed)
            if event in ("hint", "compare", "correct") and db.execute(
                    "SELECT 1 FROM study_prompts WHERE skill=?", (a.key,)).fetchone():
                # Inform an open named prompt without treating this solution as its own hint.
                changed = replace(changed, shared_at=now.isoformat())
                db.execute("INSERT OR REPLACE INTO skill_reading VALUES (?,?)", (a.key, changed.shared_at))
            db.execute("UPDATE skill_rounds SET payload=?,active=? WHERE id=?",
                       (json.dumps(asdict(changed)), not changed.result, a.id))
            return changed
