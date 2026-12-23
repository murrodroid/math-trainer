# Documentation guide

## Development tools

- **Superpowers** guides implementation from the [plan](superpowers/plans/2026-12-18-initial-app.md). Write a failing test, implement the behaviour and verify each checkpoint.
- **Ponytail** keeps changes small. Reuse existing code and dependencies, cover the affected paths and record any limitations.
- **Playwright** runs the browser tests in Chromium. They cover paper practice, draft handling, keyboard access, disclosure and numerical retries.

Superpowers and Ponytail are optional coding skills. Only the browser tests require Playwright and its Chromium installation. From the project root, run these commands to set up and check the app.

```sh
uv sync --locked
uv run python -m playwright install chromium
uv run python -m math_trainer.validate content
uv run pytest -q
```

Use `uv run python -m math_trainer.validate content --release` to check all 53 exercise slots, the sibling quiz bank, reference coverage, one generated sample of every problem form, the 3,520 Intuition slots, 32 signal processing chapters and all 11,264 calculation examples. The [single-checkout workflow](parallel-work.md) explains how to assign files, review decisions independently and run these checks before integrating on main.

## Building the trainer

1. [Learning design](learning-design.md) defines the session, what counts as an independent attempt and when to revisit a skill.
2. The [skill index](skill-index.md) links to every mathematical reference. [Curriculum](curriculum.md) lists the additional guided applications, experiments and quiz paths. The [knowledge map](knowledge-map.md) includes teaching advice, source limitations and ideas for further practice.
3. [Initial implementation plan](superpowers/plans/2026-12-18-initial-app.md) and [study hub](superpowers/plans/2026-12-22-study-hub.md) describe the implementation and testable milestones. The [learning flow plan](superpowers/plans/2026-12-22-learning-flow.md) records six independently reviewed changes. The [skill practice plan](superpowers/plans/2026-12-22-skill-practice.md) covers the hierarchy, reference and generated problems.
4. [Guest launch and dark mode](superpowers/plans/2026-12-23-launch-and-theme.md) describes temporary progress and browser theme checks.
5. [Learn while solving](superpowers/plans/2026-12-23-learn-panel.md) covers in-question reading, disclosure and assistance.
6. [Four study tabs](superpowers/plans/2026-12-23-study-tabs.md) covers the [section map](section-map.md), named checkpoints and modelling decisions. The [roadmap](roadmap.md) lists ideas to test later.
7. [Intuition coverage](superpowers/plans/2026-12-23-intuition-coverage.md) covers the [audit of generated questions](intuition-audit.md) and how to keep repeated reasoning out of the rotation.
8. [Signal processing in Learn](superpowers/plans/2026-12-24-signal-reference.md) covers the guide, interactive experiments and ungraded checks. The [practice expansion](superpowers/plans/2026-12-24-signal-practice.md) adds reasoning questions and calculations to every chapter.
9. [Learn coverage](superpowers/plans/2026-12-24-learn-coverage.md) explains the [review of the original 144 skills](learn-audit.md) against both practice tabs. The [signal guide review](superpowers/plans/2026-12-24-signal-coverage.md) links to the [chapter findings](signal-learn-audit.md).

## Adding synthetic practice

1. Pick a gap in the [curriculum](curriculum.md).
2. Use [source lookup](sources.md) to identify a real reasoning demand and verify the maths.
3. Follow the [authoring procedure](authoring.md) to design an original problem, alternative approaches, hints and a delayed variation.
4. Match the [exercise format](exercise-format.md) and compare with the [worked example](examples/filter-fit.md).
5. Run the checks in the authoring guide. Record what you verified and any gaps.

## Maintaining the documents

The learning design owns learner-facing rules. The exercise format owns data fields. The curriculum owns coverage. The plan owns the implementation order. Link to the owning document instead of copying a second version of a rule.

When a decision changes, update the owning document, affected examples and tests in the same change. Keep future proposals in the roadmap until scoped. When replacing a plan, retain the old one as history and update the links here, in [AGENTS.md](../AGENTS.md) and in the [project overview](../README.md).

See the [calculation audit](calculation-audit.md) for the mathematical demands behind the example counts.
