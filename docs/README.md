# Documentation guide

## Building the trainer

1. [Learning design](learning-design.md) defines the session, what counts as an independent attempt and when to revisit a skill.
2. [Curriculum](curriculum.md) describes the initial bank and three experiments.
3. [Initial implementation plan](superpowers/plans/2026-12-18-initial-app.md) lists the proposed files, interfaces, tests and milestones.
4. [Roadmap](roadmap.md) separates the first release from ideas to test later.

## Adding synthetic practice

1. Pick a gap in the [curriculum](curriculum.md).
2. Use [source lookup](sources.md) to identify a real reasoning demand and verify the maths.
3. Follow the [authoring procedure](authoring.md) to design an original problem, alternative approaches, hints and a delayed variation.
4. Match the [exercise format](exercise-format.md) and compare with the [worked example](examples/filter-fit.md).
5. Run the checks in the authoring guide. Record what you verified and any gaps.

## Maintaining the documents

The learning design owns learner-facing rules. The exercise format owns data fields. The curriculum owns coverage. The plan owns the implementation order. Link to the owning document instead of copying a second version of a rule.

When a decision changes, update the owning document, affected examples and tests in the same change. Keep future proposals in the roadmap until scoped. When replacing a plan, retain the old one as history and update the links here, in [AGENTS.md](../AGENTS.md) and in the [project overview](../README.md).
