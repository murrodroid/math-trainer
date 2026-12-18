"""Exercise format v1 and file identity checks."""

import json
import re
from pathlib import Path
from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, model_validator

Role = Literal["case", "drill", "bridge", "contrast", "transfer"]
Mode = Literal["model", "derive", "calculate", "prove", "explore"]
Phase = Literal["goal", "method", "work", "meaning"]
Skill = Literal["linear-algebra", "matrix-calculus", "probability",
                "optimisation", "dynamics", "reasoning"]


def plain_text(value: str) -> str:
    if not value.strip():
        raise ValueError("empty text")
    if re.search(r"<(?:/?[a-zA-Z][^>]*>|!|\?)|javascript:|\\(?:href|url|html|style|class|include|input|def|require)", value, re.I):
        raise ValueError("HTML and executable content are forbidden")
    parts = value.split("$")
    if len(parts) % 2 == 0 or any(not part.strip() for part in parts[1::2]):
        raise ValueError("use paired single dollars for inline maths")
    return value


Text = Annotated[str, AfterValidator(plain_text)]


class Record(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)


class Source(Record):
    locator: Text
    skill: Text


class Numeric(Record):
    label: Text
    expected: float
    atol: float = Field(gt=0)


class Step(Record):
    phase: Phase
    ask: Text
    hints: list[Text] = Field(min_length=2, max_length=2)
    reference: Text
    criteria: list[Text] = Field(min_length=1)
    pitfall: Text
    numeric: Numeric | None = None

    @model_validator(mode="after")
    def check_step(self):
        if self.hints[0].strip() == self.hints[1].strip():
            raise ValueError("hints must be distinct")
        if "numeric" in self.model_fields_set and (self.phase != "work" or self.numeric is None):
            raise ValueError("numeric must be an object on work only")
        return self


class Item(Record):
    version: int = Field(ge=1, le=1)
    id: str
    family: str = Field(pattern=r"^[a-z]+(-[a-z]+)*$")
    role: Role
    revision: int = Field(gt=0)
    area: Literal["mlsp", "machine-learning", "dynamical-systems"]
    skills: list[Skill] = Field(min_length=1)
    mode: Mode
    minutes: int
    scenario: Text
    method_terms: list[Text] = Field(min_length=1)
    steps: list[Step]
    sources: list[Source] = Field(min_length=1)
    verification: Text
    lab: Literal["covariance", "phase", "descent"] | None = None

    @model_validator(mode="after")
    def check_item(self):
        if self.id != f"{self.family}.{self.role}":
            raise ValueError("id must match family.role")
        if len(set(self.skills)) != len(self.skills):
            raise ValueError("skills must be unique")
        if self.minutes != {"drill": 2, "bridge": 3}.get(self.role, 5):
            raise ValueError("minutes do not match role")
        phases = ["work", "meaning"]
        if self.role not in ("drill", "bridge"):
            phases = ["goal", "method"] + phases
        if [step.phase for step in self.steps] != phases:
            raise ValueError(f"steps require phase order {phases}")
        if (self.mode == "explore") != (self.lab is not None) or (
            "lab" in self.model_fields_set and self.lab is None
        ):
            raise ValueError("lab must be specified exactly for explore mode")
        return self


def load_bank(root: Path) -> dict[str, Item]:
    if not root.is_dir():
        raise ValueError(f"{root}: expected a content directory")
    bank = {}
    errors = []
    for path in sorted(root.rglob("*.json")):
        try:
            item = Item.model_validate(json.loads(path.read_text(encoding="utf-8")))
        except (ValueError, OSError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        if item.id in bank:
            errors.append(f"{path}: duplicate id {item.id}")
        if path != root / item.family / f"{item.role}.json":
            errors.append(f"{path}: id {item.id} does not match path")
        bank[item.id] = item
    if errors:
        raise ValueError("\n".join(errors))
    return bank
