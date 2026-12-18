# Math Trainer Initial App Implementation Plan

> **For agentic workers** — Use `superpowers:executing-plans` or `superpowers:subagent-driven-development` when available for task-by-task implementation. Track completed steps with the checkboxes. Follow [AGENTS.md](../../../AGENTS.md) for publication.

**Goal** — Give a learner five to twenty minutes of practice choosing a mathematical goal and method, doing the work and testing the interpretation on fresh problems.

**Architecture** — A local NiceGUI app reads original, versioned JSON exercises. Pure Python handles decisions, comparisons, checks and review timing. SQLite stores sessions and attempts. Separate the view sent to a browser from the complete exercise.

**Tech stack** — Python 3.11+, uv, NiceGUI, Pydantic, latex2mathml, SQLite, NumPy, pytest and Playwright for browser checks. Use a committed lockfile. NiceGUI and local maths rendering follow the existing DLCV trainer. The separate package keeps practice independent of the course checkout.

**Spec** — Read the [learning design](../../learning-design.md), [exercise format](../../exercise-format.md) and [curriculum](../../curriculum.md) together. The repository currently contains documentation. All code paths below are relative to the project root and describe future work.

## Global constraints

- Local single-user practice with a mixed default and optional Machine Learning, MLSP or Dynamical Systems filter. Target 5, 10 or 20 minutes. Default to 10.
- Paper must work from start to finish. Typed drafts are optional and transient. Never persist free text in attempt history or log it.
- Conceal method cues through both commitments. Keep independent goal and method evidence separate from arithmetic.
- No network, external model, account or course checkout at runtime after installation. Keep public content original and progress local.
- Use UTC and an injectable clock. Time estimates cannot stop an attempt. Never silently consume an unseen transfer as a demo.

## Review focus

| Failure to prevent | Acceptance test | Task |
| --- | --- | --- |
| An early hint, heading or payload gives away the answer | Inspect the learner view and page after each pre-comparison action, including accessibility text | 1–3 |
| An empty draft becomes a failure or a correct retry erases assistance | Finish on paper and retry a failed numeric check | 2–3 |
| Refresh, double-click or a changed item creates misleading history | Resume at the same disclosure level, reject stale writes and preserve earlier results | 4 |
| A prompted drill or exposed transfer boosts independent recall | Advance a fake clock and test the denominator, early access and prior abandonment | 5 |
| A plot misrepresents a boundary or reveals an answer before a prediction | Check analytical endpoints, an interior point and the visibility gate | 6 |

## File map and milestones

| Paths | Responsibility |
| --- | --- |
| `pyproject.toml`, `uv.lock`, `.gitignore`, `math_trainer/__init__.py` | Package, entry point and local data exclusions |
| `math_trainer/items.py`, `math_trainer/validate.py`, `content/<family>/<role>.json` | Content types, file loading and bank validation |
| `math_trainer/practice.py`, `math_trainer/checks.py` | Attempt transitions, permitted views, grading |
| `math_trainer/app.py`, `math_trainer/ui.py`, `math_trainer/maths.py` | Launch, practice screens and local maths rendering |
| `math_trainer/store.py`, `math_trainer/review.py` | Persistent evidence, session selection and delayed checks |
| `math_trainer/labs.py`, `math_trainer/lab_view.py` | Numerical models and interactive views |
| `tests/` | Unit, content, persistence and browser tests with temporary data |

**First playable milestone** — Tasks 1–3 deliver one complete paper or browser exercise. Run it before scaling. **Pilot** — Tasks 4–5 add local history and delayed practice. **Initial release** — Tasks 6–7 deliver the full bank and experiments. Verify each task locally. Push the implementing change once after its checks, never between steps.

---

### Task 1 · Load one verified exercise

**Files** — Create the package files, `math_trainer/items.py`, `math_trainer/validate.py`, `content/filter-fit/case.json` and `tests/test_items.py`.

**Interface** — `load_bank(root: Path) -> dict[str, Item]` produces strictly validated `Item` and `Step` models. `validate_bank(bank: dict[str, Item], *, release: bool = False) -> list[str]` returns all coverage and disclosure errors.

- [ ] Configure uv with a `math_trainer` package, an `app` entry point targeting `math_trainer.app:main` and a test dependency group. Ignore virtual environments, caches, local database files and sidecars. Run `uv sync` and retain `uv.lock`.
- [ ] Copy the [example JSON](../../examples/filter-fit.md#proposed-record) into its indicated bank path. Create `test_example` asserting ID `filter-fit.case`, revision 1, all four ordered phases and work target approximately $1/3$. Add parameterised failures for a wrong filename, duplicate ID, missing phase, non-finite target, raw HTML and an early hint containing “Wiener”.
- [ ] Run `uv run pytest -q tests/test_items.py`. Confirm missing loader behaviour causes the failure.
- [ ] Implement the [v1 contract](../../exercise-format.md) with strict types. Add `python -m math_trainer.validate content`, reporting path and field with nonzero exit on invalid data. `--release` adds full coverage checks. Development mode permits incomplete families.
- [ ] Run the test file and `uv run python -m math_trainer.validate content`. Both pass for the example. Confirm `--release` reports missing slots.
- [ ] Commit this local checkpoint as `feat: validate exercises with typed records`.

### Task 2 · Keep decisions separate from feedback

**Files** — Create `math_trainer/practice.py`, `math_trainer/checks.py`, `tests/test_practice.py` and `tests/test_checks.py`.

**Interface** — `start(item: Item) -> Attempt`, `advance(item: Item, attempt: Attempt, event: Event) -> Attempt` and `learner_view(item: Item, attempt: Attempt) -> dict`. `check_number(raw: str, expected: float, atol: float) -> Check` returns `blank`, `invalid`, `wrong` or `correct`.

- [ ] Write `test_hidden_until_both_commit`. After goal commitment and each possible early hint, assert the serialized view lacks the method reference, ID, sources, later answers and numeric target. Test a drill starting at work and a rejected out-of-order reveal.
- [ ] Write `test_help_stays_local`. Commit goal and method unaided, miss the numeric check, retry correctly and self-rate all stages correct. Expect independent goal and method, assisted work. Cover a pass, guessing and a paper comparison without a numeric entry.
- [ ] Check the example boundary with this test and cover blank, malformed separators, NaN and infinity. Run `uv run pytest -q tests/test_practice.py tests/test_checks.py` and confirm the new tests fail on missing functionality.

```python
def test_rounded_minimum():
    assert check_number("0.333", 1 / 3, 0.0005) == "correct"
    assert check_number("0,333", 1 / 3, 0.0005) == "correct"
    assert check_number("0.334", 1 / 3, 0.0005) == "wrong"
```

- [ ] Implement the [stage rules](../../learning-design.md#paper-and-browser). Use explicit events for hint, commit, pass, numeric submission, comparison and self-rating. Keep attempt metadata, phase, commitments, hint counts, first check, retries, evidence and results. Return a new state on valid actions. Reject impossible actions without changing state.
- [ ] Build the learner view by allowlisting only currently permitted fields. Repeat the test command until all cases pass.
- [ ] Commit as `feat: track reasoning by practice stage`.

### Task 3 · Complete a paper or browser exercise

**Files** — Create `math_trainer/app.py`, `math_trainer/ui.py`, `math_trainer/maths.py`, `tests/test_ui.py` and `tests/test_maths.py`. Update `README.md` with the working launch command.

**Interface** — `main() -> None` launches on loopback. `render_attempt(view: dict, dispatch: Callable[[Event], None]) -> None` consumes only the learner view. `render_math(text: str) -> str` escapes prose and converts delimited authored maths to MathML.

- [ ] Write `test_paper_round` to open `/practice`, leave all drafts empty, commit twice, compare, complete work and meaning and see the separate stage results. Assert no early method terms in the page, accessible labels, title or URL. Check keyboard navigation.
- [ ] Write `test_switch_mode` to keep a draft across paper and typed views, then discard it on leaving. Test that literal markup in a draft cannot execute. Check that the signed mixed term of the example renders in MathML.
- [ ] Install the development browser once with `uv run python -m playwright install chromium`. Run `uv run pytest -q tests/test_ui.py tests/test_maths.py` and confirm the missing screens fail the tests.
- [ ] Wire an in-memory single case to `/practice`. Show the scenario, one focused prompt, the two modes, hint, commitment, pass, comparison and rating controls. Give numeric error messages without disclosing the answer. Display the stage breakdown and earliest difficulty.
- [ ] Repeat the tests. Run `uv run --offline app --no-browser` after sync and complete the sensor case without external requests. Confirm the paper path does not require the scratchpad. Document this milestone accurately.
- [ ] Commit as `feat: support paper practice with staged feedback`.

### Task 4 · Resume without changing the evidence

**Files** — Create `math_trainer/store.py` and `tests/test_store.py`. Integrate with `math_trainer/app.py` and `math_trainer/ui.py`.

**Interface** — `Store(path: Path)` exposes `begin(area: str | None, minutes: int, now: datetime) -> Session`, `resume() -> Session | None`, `save(session: Session, expected_version: int) -> Session` and `history() -> list[Attempt]`. A session carries its current attempt and remaining minutes.

- [ ] Write `test_resume_after_hint` to reopen a temporary database and recover the same item, revision, step and help count. Write `test_stale_finish` to submit the same version twice and assert one completion and one deduction. Cover abandonment, unavailable content revision and an empty database.
- [ ] Run `uv run pytest -q tests/test_store.py` and observe failure before the store exists.
- [ ] Implement SQLite sessions, attempts and per-stage results. Key attempts by unique attempt ID and stage rows by attempt ID plus phase. Store item ID, revision, exposure and finish times, status, hints, commitment state and check outcomes. Persist a versioned state transition and minute deduction in one transaction. Reload on stale writes.
- [ ] Use a local per-user data directory with `--db PATH` for isolation. Resume or abandon the open attempt. Handle revised content as specified in the [exercise format](../../exercise-format.md#checking-answers). Keep drafts and raw answers out of SQLite and logs.
- [ ] Repeat the tests and restart the app mid-case with a temporary database. Verify hints survive, typed drafts do not, and no database files enter Git.
- [ ] Commit as `feat: resume practice with SQLite`.

### Task 5 · Choose the next exercise and measure transfer

**Files** — Create `math_trainer/review.py`, `tests/test_review.py`, `tests/test_sessions.py` and the remaining four `content/filter-fit/` items. Update `app.py` and `ui.py` in `math_trainer/`.

**Interface** — `choose(bank: dict[str, Item], history: list[Attempt], session: Session, now: datetime) -> Item | None` and `summary(history: list[Attempt]) -> Summary`. Use the same functions on the home screen and after an attempt.

- [ ] Create the drill, bridge, contrast and transfer using the [authoring procedure](../../authoring.md). Check each solution independently. Use fabricated test families to exercise filters and tie breaks without showing real reserved content in a development profile.
- [ ] Write `test_cycle` with a fixed UTC clock. After completing a case at day 0, contrast is unavailable just before day 1 and available at day 1. Completing that contrast then makes transfer due on day 4. After transfer, the next case is due seven days later.
- [ ] Write `test_repair` to expect drill for work difficulty, bridge for method difficulty, no second family appearance in the same session and at least 24 hours after repair before another challenge. Write `test_transfer_counts` to exclude named drills, repeats and previously abandoned items. Include an assisted first transfer in the denominator.
- [ ] Write `test_budget` to check all three durations, area isolation, incomplete banks, no early transfers and clean exhaustion. Run `uv run pytest -q tests/test_review.py tests/test_sessions.py` and confirm failures.
- [ ] Implement the [selection and scoring rules](../../learning-design.md#review-and-session-selection). Skip unavailable roles in incomplete development banks without moving the family forward. Treat a missing item as unavailable. Provide a clear empty state if no candidate qualifies.
- [ ] Add `test_quick_practice` to verify that only drills and bridges are selectable, the matching repair can be completed and a fresh transfer remains reserved for at least 24 hours afterwards. Verify that a learner who made no mistakes can still open each experiment.
- [ ] Connect `/` to start, resume and Quick practice. Show the area filter and session length, next review and separate delayed counts. Repeat both test files and walk the five-item family using a test clock.
- [ ] Commit as `feat: schedule practice by missed step`.

### Task 6 · Predict before exploring

**Files** — Create `math_trainer/labs.py`, `math_trainer/lab_view.py`, `tests/test_labs.py` and `tests/test_lab_ui.py`. Connect `math_trainer/ui.py`. Use test items for the three labs until the full bank lands.

**Interface** — `variance(c: float, angle: float) -> float` for a unit vector at an angle in radians, `flow(b: float, initial: tuple[float, float], t: float) -> tuple[float, float]`, `descent(eta: float, initial: tuple[float, float], steps: int) -> list[tuple[float, float]]` and `render_lab(lab: str) -> None`.

- [ ] Test the [lab formulas](../../curriculum.md#experiments-embedded-in-the-bank). At covariance 0 the variances at angles $\pm\pi/4$ both equal 2. At 1 they are 3 and 1, and reversing the sign swaps them. For flow with `b=0` the second coordinate stays fixed. With step size `0.5` in descent, the second coordinate changes sign at constant magnitude.
- [ ] Assert the browser has no lab payload before the prediction or explicit pass. Check that a keyboard change to a parameter changes the numerical description and does not change the recorded prediction. Run `uv run pytest -q tests/test_labs.py tests/test_lab_ui.py` and confirm failures.
- [ ] Implement the numerical functions and three local interactive diagrams. Use labelled controls, text equivalents and a stable scale. Show eigenvector direction, trajectory or loss contours as appropriate. Limit parameter ranges to those supported by the model.
- [ ] Repeat tests and inspect one interior value and both ends of each control. Confirm the display matches the numerical functions.
- [ ] Commit as `feat: connect predictions to interactive maths`.

### Task 7 · Complete the bank and run the pilot

**Files** — Add the other 25 items under `content/online-update/`, `content/linear-flow/`, `content/invariance/`, `content/regression/` and `content/projection/`. Create `tests/test_bank.py` and `tests/test_end_to_end.py`. Update `README.md` and the [curriculum](../../curriculum.md).

- [ ] Write `test_release_coverage` for exactly six families, all five roles each, ten items per area, all five modes represented and the three expected bridge labs. Add `test_filter_fit_moments` enumerating the eight sign triples in the example. Test a valid alternative proof and a deliberately misleading cue in author review.
- [ ] Run `uv run python -m math_trainer.validate content --release` and `uv run pytest -q tests/test_bank.py`. Verify the incomplete bank fails coverage.
- [ ] Author one case per remaining family first. Review these for decision quality before filling the remaining four roles per row. Verify numerical targets independently and check proof conditions, units and hint order. Keep source material out of Git.
- [ ] Exercise the complete journey in `test_end_to_end.py` with a disposable database. Cover a mixed session, a filtered session, restart after a hint, a mistaken calculation and a delayed independent transfer. Verify that only the transfer changes the delayed score.
- [ ] Run `uv sync --locked`, `uv run python -m math_trainer.validate content --release`, `uv run pytest -q` and `git diff --cached --check` after staging. Require zero validation errors, a passing suite and a clean staged diff check.
- [ ] Run the app offline with fresh data. Try all three durations, paper and browser paths, a narrow layout, keyboard access and all three experiments. Confirm no dependency on course files or a remote service. Document the real launch, data location, backup and test commands.
- [ ] Commit as `feat: complete practice bank with transfer cases`. Record remaining limitations and publish according to [AGENTS.md](../../../AGENTS.md).

## Release decision

A learner can open the app, choose a method without a label, complete the mathematics on paper, see exactly where help was used and later face a genuinely different problem. The app can distinguish an unsupported guess from a justified independent choice through explicit self-review. It makes no claim to automatically verify a handwritten proof. Use the [pilot questions](../../roadmap.md#first-decision-after-the-pilot) to decide what to improve next.
