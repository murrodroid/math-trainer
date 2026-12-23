"""One attempt. Raw submissions live only in events, never in the state."""

from dataclasses import dataclass, replace
from typing import Literal

from .checks import Check, check_number
from .items import Item, Phase, Step

Result = Literal["independent", "assisted", "missed"]


@dataclass(frozen=True)
class Event:
    action: Literal["hint", "read", "commit", "pass", "submit", "compare", "rate"]
    value: str = ""


@dataclass(frozen=True)
class Stage:
    hints: int = 0
    commitment: Literal["commit", "pass"] | None = None
    first_check: Check | None = None
    last_check: Check | None = None
    retries: int = 0
    result: Result | None = None
    read: bool = False

    @property
    def evidence(self) -> str:
        return "numeric" if self.first_check else "self"


@dataclass(frozen=True)
class Attempt:
    item_id: str
    revision: int
    phase: Phase
    stages: dict[Phase, Stage]
    screen: Literal["prompt", "ready", "review", "finished"] = "prompt"
    feedback: Check | None = None


def start(item: Item) -> Attempt:
    return Attempt(item.id, item.revision, item.steps[0].phase,
                   {step.phase: Stage() for step in item.steps})


def _current_step(item: Item, attempt: Attempt) -> Step:
    if (item.id, item.revision) != (attempt.item_id, attempt.revision):
        raise ValueError("This exercise has changed. Start a new attempt.")
    return next(s for s in item.steps if s.phase == attempt.phase)


def _result(stage: Stage, rating: str) -> Result:
    if stage.commitment == "pass" or stage.last_check == "wrong" or rating == "missed":
        return "missed"
    if stage.hints or stage.read or stage.first_check == "wrong" or rating == "guess":
        return "assisted"
    return "independent"


def advance(item: Item, attempt: Attempt, event: Event) -> Attempt:
    step = _current_step(item, attempt)
    phase = step.phase
    stage = attempt.stages[phase]
    screen = attempt.screen
    action, value = event.action, event.value
    if not isinstance(value, str) or (value and action not in ("submit", "rate")):
        raise ValueError("Unexpected event value")

    if screen == "prompt" and action == "read":
        stages = {**attempt.stages, phase: replace(stage, read=True)}
        if phase == "goal":
            # The related chapter also identifies a method before it has been chosen.
            stages["method"] = replace(stages["method"], read=True)
        return replace(attempt, stages=stages)

    feedback = None
    next_phase = phase
    if screen == "prompt" and action == "hint" and stage.hints < len(step.hints):
        stage = replace(stage, hints=stage.hints + 1)
    elif screen == "prompt" and action in ("commit", "pass"):
        stage = replace(stage, commitment=action)
        if phase == "goal":
            next_phase = "method"
        else:
            screen = "ready"
    elif action == "submit" and step.numeric and (
        screen == "prompt" or (screen == "ready" and stage.last_check == "wrong")
    ):
        feedback = check_number(value, step.numeric.expected, step.numeric.atol)
        if feedback in ("correct", "wrong"):
            stage = replace(stage, commitment="commit", first_check=stage.first_check or feedback,
                            last_check=feedback, retries=stage.retries + int(bool(stage.first_check)))
            screen = "ready"
    elif screen == "ready" and action == "compare":
        next_phase = "goal" if phase == "method" else phase
        screen = "review"
    elif screen == "review" and action == "rate" and value in ("correct", "guess", "missed"):
        stage = replace(stage, result=_result(stage, value))
        if phase == "meaning":
            screen = "finished"
        elif phase == "goal":
            next_phase = "method"
        else:
            next_phase = "work" if phase == "method" else "meaning"
            screen = "prompt"
    else:
        raise ValueError(f"Cannot {action} during {phase} {screen}")

    return replace(attempt, phase=next_phase, screen=screen, feedback=feedback,
                   stages={**attempt.stages, phase: stage})


def _comparison(step: Step) -> dict:
    criteria = step.criteria.copy()
    if step.phase == "method":
        criteria.append("State a valid first step and explain why it applies to these givens.")
    return dict(reference=step.reference, criteria=criteria, pitfall=step.pitfall)


def learner_view(item: Item, attempt: Attempt) -> dict:
    step = _current_step(item, attempt)
    if attempt.screen == "finished":
        results = {p: s.result for p, s in attempt.stages.items()}
        return {
            "screen": "finished",
            "results": results,
            "difficulty": next((p for p, r in results.items() if r != "independent"), None),
            "evidence": {p: s.evidence for p, s in attempt.stages.items()},
            "sources": [s.locator for s in item.sources],
            "skills": item.skills.copy(),
        }

    stage = attempt.stages[step.phase]
    view = dict(screen=attempt.screen, scenario=item.scenario, phase=step.phase, ask=step.ask)
    if step.phase == "method" and attempt.screen != "review":
        view["first_step"] = "Write your first mathematical step and explain why it fits."
    view["earlier"] = [
        dict(phase=s.phase, result=attempt.stages[s.phase].result, **_comparison(s))
        for s in item.steps if attempt.stages[s.phase].result
    ]
    if attempt.screen == "review":
        view.update(_comparison(step), passed=stage.commitment == "pass", check=stage.last_check)
        if step.phase == "meaning" and item.lab:
            view["lab"] = item.lab
    else:
        if stage.hints:
            view["hint"] = step.hints[stage.hints - 1]
        view["can_hint"] = stage.hints < len(step.hints)
        if step.numeric and (attempt.screen == "prompt" or stage.last_check == "wrong"):
            view["numeric"] = step.numeric.label
        if attempt.feedback:
            view["feedback"] = attempt.feedback
    return view
