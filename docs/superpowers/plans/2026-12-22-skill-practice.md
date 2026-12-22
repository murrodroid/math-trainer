# Practise a mathematical skill in different settings

Use [the knowledge map](../../knowledge-map.md) and [the learning rules](../../learning-design.md). The earlier release had 16 lessons, 16 paper tasks and 16 concept exercises. Only 28 of 126 quizzes appeared on their preparation paths. A learner could repeat a quiz from memory. Expose the [full reference](../../skill-index.md) and ask for fresh reasoning before repeating a familiar answer.

## Acceptance checks

- [x] Give each skill one stable home in a field and subject. Index the previous lessons and quizzes. Check coverage, aliases, optional prerequisites, cross-links, phone and keyboard navigation. A learner can practise at any of the three levels.
- [x] Finish linear algebra first. Teach each of the 27 entries from vectors through decompositions and derivatives. Check definitions, assumptions, derivations, examples, errors, interactive predictions and connections. Validate parameterised calculations and paper problems independently.
- [x] Rotate reasoning tasks before repeating. Pin the task and seed, record exposures, protect first attempts from retries and restore after interruption. Check numeric, hint, paper, abandonment and stale-tab paths. Never save a draft.
- [x] Expand each remaining quiz into a reference with a purpose, derivation, worked example, pitfalls and practice. Check each group independently of the author.
- [x] Track calculation and reasoning separately. Select review based on previous difficulty, recency and breadth. Keep a held-out problem per skill behind a delay. Block reuse after exposure, including abandonment. Check past, present and future due times.
- [x] Review the combined flow and academic content, run release validation and the full suite. Require the [tested integration procedure](../../parallel-work.md) for the final commit.

Each check concerns a working route, mathematical claim or behaviour. The outcome of self-assessment remains the learner's judgement. Independent review can catch errors but cannot establish improved learning without a pilot.

## Independent review and limits

- Reviewers checked the 27 linear algebra chapters, derivations, assumptions, calculations, experiments and held-out examples. Numerical sweeps included singular, repeated-eigenvalue and zero-result cases where the problem admits them.
- Independent reviews covered the other 117 references and the calculations, diagnoses, alternatives and reserved problems attached to them. Corrections included the even-length Nyquist condition, a conditional residual assumption, punctured domains and the distinction between a fixed training target and differentiating through it.
- Repeating the original quizzes inside practice exhausted the available reasoning tasks. Replacing those prompts with separate generators restored rotation. The [rotation tests](../../../tests/test_rotation.py) check twelve successive tasks in each skill and force an exhausted pool separately. The available problems are finite. A familiar argument may still be useful even when its numbers change.
- Integration review caught cross-tab help being attributed to the wrong stage. The [browser checks](../../../tests/test_skill_ui.py) cover an external reference during Work, intentional redo, a restart after a wrong answer, mobile navigation and a delayed check.
