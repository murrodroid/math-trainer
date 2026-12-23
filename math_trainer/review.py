"""Reconstruct the schedule from immutable evidence, never from drafts."""

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta

from .items import Item
from .store import Entry, QuizProgress, Session

CYCLE = {"case": ("contrast", 1), "contrast": ("transfer", 3), "transfer": ("case", 7)}
GUIDED = ("bridge", "drill")


@dataclass
class Progress:
    role: str = "case"
    due: datetime | None = None
    repair: str | None = None
    last_challenge: datetime | None = None
    exposed: bool = False
    score: tuple[bool, bool] | None = None

    def observe(self, entry: Entry, role: str):
        finished = entry.status == "finished"
        stages = entry.attempt.stages
        if role == "transfer" and not self.exposed:
            self.exposed = True
            if (finished and not entry.quick and self.role == "transfer" and not self.repair
                    and self.due is not None and entry.started >= self.due):
                method = stages["method"].result == "independent"
                self.score = method, method and stages["goal"].result == "independent"

        if role in GUIDED:
            repaired = finished and role == self.repair
            if repaired:
                self.repair = None
            if repaired or self.role == "transfer":
                self.due = max(self.due, (entry.ended or entry.started) + timedelta(days=1))
        elif finished and not entry.quick:
            self.role, days = CYCLE[role]
            self.last_challenge = entry.ended
            self.due = entry.ended + timedelta(days=days)
            if role == "contrast" and entry.guided_at:
                self.due = max(self.due, entry.guided_at + timedelta(days=1))
            first = next((p for p, s in stages.items() if s.result != "independent"), None)
            self.repair = ("drill" if first == "work" else "bridge") if first else None


def _replay(history: list[Entry]):
    progress = defaultdict(Progress)
    for entry in history:
        family, role = entry.attempt.item_id.split(".")
        progress[family].observe(entry, role)
    return progress


def _selection(bank, history, session, now) -> tuple[str, Item | None]:
    progress = _replay(history)
    used = {e.attempt.item_id.split(".")[0] for e in history if e.session_id == session.id}
    candidates = []
    for item in bank.values():
        if item.family in used or item.minutes > session.remaining:
            continue
        if session.area and item.area != session.area:
            continue
        state = progress[item.family]
        if item.role != (state.repair or state.role):
            continue
        if state.repair:
            priority = (0, state.last_challenge)
        elif not state.due:
            priority = (2, now)
        elif state.due <= now:
            priority = (1, state.due)
        else:
            continue
        candidates.append((*priority, item.family, item))
    if not candidates:
        return "empty", None
    rank, _, _, item = min(candidates)
    return ("repair", "due", "new")[rank], item


def choose(bank: dict[str, Item], history: list[Entry], session: Session, now: datetime) -> Item | None:
    return _selection(bank, history, session, now)[1]


def home_action(bank: dict[str, Item], history: list[Entry], session: Session | None,
                quizzes: dict[str, QuizProgress], now: datetime) -> tuple[str, str | None]:
    """Prefer a saved checkpoint. Only a quiz needs a public destination ID."""
    if session and session.attempt:
        if session.attempt.screen != "finished":
            return "resume", None
        if not session.quick and session.available(bank) and choose(bank, history, session, now):
            return "continue", None
    for key, quiz in quizzes.items():
        if quiz.in_progress:
            return "quiz", key
    action, _ = _selection(bank, history, Session(None, 10), now)
    return action, None


def scheduled_advice(bank: dict[str, Item], history: list[Entry], session: Session, now: datetime) -> str:
    """Explain the finished decision's schedule without naming upcoming material."""
    family, _ = session.attempt.item_id.split(".")
    state = _replay(history)[family]
    if state.due is None or f"{family}.{state.repair or state.role}" not in bank:
        return "Further practice for this decision is currently unavailable."
    if state.repair:
        focus = "calculation" if state.repair == "drill" else "concept"
        return f"A short repair focused on the {focus} is ready for your next mixed session."
    if state.due > now:
        return f"Revisit this decision in a mixed session from {state.due.astimezone():%a %d %b, %H:%M %Z}."
    return "This decision is due again in a new mixed session."


def next_due(bank, history, area, now):
    progress = _replay(history)
    return min((state.due for family, state in progress.items()
                if not state.repair and state.due and state.due > now
                and (item := bank.get(f"{family}.{state.role}"))
                and (not area or item.area == area)), default=None)


def due_count(bank, history, now):
    """Unseen cases belong to free practice. Only returning work is due."""
    return sum(1 for family, state in _replay(history).items()
               if (state.repair or (state.due and state.due <= now))
               and f"{family}.{state.repair or state.role}" in bank)


def summary(history):
    return {family: state.score for family, state in _replay(history).items() if state.score}


def quick_items(bank):
    return {key: item for key, item in bank.items() if item.role in GUIDED}
