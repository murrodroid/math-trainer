"""Reconstruct the schedule from immutable evidence, never from drafts."""

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta

from .items import Item
from .store import Entry, Session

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


def choose(bank: dict[str, Item], history: list[Entry], session: Session, now: datetime) -> Item | None:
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
    return min(candidates)[-1] if candidates else None


def next_due(bank, history, area, now):
    progress = _replay(history)
    return min((state.due for family, state in progress.items()
                if not state.repair and state.due and state.due > now
                and (item := bank.get(f"{family}.{state.role}"))
                and (not area or item.area == area)), default=None)


def summary(history):
    return {family: state.score for family, state in _replay(history).items() if state.score}


def quick_items(bank):
    return {key: item for key, item in bank.items() if item.role in GUIDED}
