import json
import subprocess
import sys
from pathlib import Path

import pytest

from math_trainer.items import Item, load_bank
from math_trainer.validate import validate_bank

ROOT = Path("content")
CASE = ROOT / "filter-fit/case.json"


def test_example():
    bank = load_bank(ROOT)
    item = bank["filter-fit.case"]
    assert item.id == "filter-fit.case"
    assert item.revision == 1
    assert [s.phase for s in item.steps] == ["goal", "method", "work", "meaning"]
    assert item.steps[2].numeric.expected == pytest.approx(1 / 3)
    assert validate_bank(bank) == []
    errors = validate_bank({item.id: item}, release=True)
    assert sum("missing slot" in e for e in errors) == 47
    assert any("projection.bridge" in e for e in errors)


@pytest.fixture
def record():
    return json.loads(CASE.read_text())


@pytest.mark.parametrize("filename, duplicate", [("drill.json", False), ("other.json", True)])
def test_bad_path(tmp_path, filename, duplicate):
    folder = tmp_path / "filter-fit"
    folder.mkdir()
    if duplicate:
        (folder / "case.json").write_bytes(CASE.read_bytes())
    (folder / filename).write_bytes(CASE.read_bytes())
    with pytest.raises(ValueError, match="duplicate" if duplicate else "id"):
        load_bank(tmp_path)


@pytest.mark.parametrize(("path", "value"), [
    ("steps.1.phase", "work"), ("steps.2.numeric.expected", float("inf")),
    ("steps.2.numeric.atol", -1), ("steps.2.numeric.expected", True),
    ("steps.2.numeric.expected", "0.5"), ("steps.0.numeric", None),
    ("scenario", "<b>raw</b>"), ("steps.2.reference", r"$\href{javascript:evil}{x}$"),
    ("steps.0.ask", "$x"), ("steps.1.hints.0", " \t"),
    ("version", True), ("revision", 1.0), ("area", "stats"), ("minutes", 3),
    ("steps.1.criteria", []), ("skills", ["dynamics", "dynamics"]),
    ("extra", True), ("lab", "phase"), ("mode", "explore"), ("sources", []),
])
def test_invalid_record(record, tmp_path, path, value):
    fields = path.split(".")
    target = record
    for field in fields[:-1]:
        target = target[int(field) if field.isdigit() else field]
    last = fields[-1]
    target[int(last) if last.isdigit() else last] = value
    file = tmp_path / "filter-fit/case.json"
    file.parent.mkdir()
    file.write_text(json.dumps(record))
    with pytest.raises(ValueError, match=r"filter-fit/case.json") as error:
        load_bank(tmp_path)
    assert fields[-1] in str(error.value) or fields[-2] in str(error.value)


def test_disclosure(record, tmp_path):
    record["steps"][0]["hints"][1] = "Try (WiEnEr)."
    record["steps"][1]["ask"] = "Normal-equations? NLMS?"
    item = Item.model_validate(record)
    errors = validate_bank({item.id: item})
    assert len(errors) == 2
    file = tmp_path / "filter-fit/case.json"
    file.parent.mkdir()
    file.write_text(json.dumps(record))
    result = subprocess.run([sys.executable, "-m", "math_trainer.validate", str(tmp_path)],
                            capture_output=True, text=True)
    assert result.returncode != 0
    assert "filter-fit/case.json" in result.stderr
    assert "hints" in result.stderr and "ask" in result.stderr


def test_inequalities_in_separate_formulas(record):
    record["scenario"] = "Suppose $0<x$ and $y>0$."
    assert Item.model_validate(record).scenario == record["scenario"]


def test_discrete_skill(record):
    record["skills"] = ["reasoning", "discrete-maths"]
    assert "discrete-maths" in Item.model_validate(record).skills
