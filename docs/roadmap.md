# Roadmap

The [initial plan](superpowers/plans/2026-12-18-initial-app.md) covers a single local learner, explicit self-review, numerical checks, short sessions, three experiments and 30 scheduled exercises. The [study hub](superpowers/plans/2026-12-22-study-hub.md) adds topic-first navigation, 18 guided exercises, lessons, demonstrations and short quizzes. The [learning flow plan](superpowers/plans/2026-12-22-learning-flow.md) adds a seventh scheduled family, Decision costs, plus guided routes and recommendations. Compare the [playable curriculum](curriculum.md) with the broader [knowledge map](knowledge-map.md) when choosing the next set of independent problems. The following two-week pilot and longer-term ideas remain open.

The [skill practice plan](superpowers/plans/2026-12-22-skill-practice.md) adds a navigable reference, problems that vary their demands and separate evidence for choosing and executing a method. In the pilot, compare repeated practice on a single skill with mixed practice across its subject. Check which assumptions learners can identify when the wording and data change. A skill has one reserved application. Revisit the size of that reserve when learners have used it.

[Learn while solving](superpowers/plans/2026-12-23-learn-panel.md) lets the learner consult teaching material during an attempt. The [four study tabs](superpowers/plans/2026-12-23-study-tabs.md) implement the [section map](section-map.md). The usability pilot and measurement of learning outcomes are still open.

The [first Intuition expansion](superpowers/plans/2026-12-23-intuition-variety.md) addresses the 27 skills with the fewest verbal questions. The [next expansion](superpowers/plans/2026-12-23-intuition-coverage.md) covers the remaining 117 by [auditing the argument behind each question](intuition-audit.md). In the pilot, check whether learners can explain a different assumption or construct a counterexample after recognising a familiar topic.

The [signal processing guide](superpowers/plans/2026-12-24-signal-reference.md) connects sampling, filtering and inference. The [practice expansion](superpowers/plans/2026-12-24-signal-practice.md) adds both practice tabs to every chapter. The [coverage review](superpowers/plans/2026-12-24-signal-coverage.md) connects each chapter to the techniques those questions require. In the pilot, check whether readers can move from a worked example to a decision about a different signal.

The [calculation expansion](superpowers/plans/2026-12-24-calculation-variety.md) applies the eight-type rotation to the remaining 144 skills. During the pilot, check whether solving a changed problem improves later method selection.

The [Learn coverage review](superpowers/plans/2026-12-24-learn-coverage.md) connects practice requirements to explanations in the original 144 chapters. During the pilot, check whether a student can use a section to set up a different example and explain the assumptions afterwards.

## First decision after the pilot

For two weeks, use the app alongside ordinary problem solving. Keep a few genuinely new, unlabelled problems outside regular practice. For each, record whether the learner could state the goal, select a method with a reason, write a first step and interpret the result before consulting a reference.

Compare those observations with the [delayed checks](learning-design.md#how-to-measure-progress). Look at missed stages and explanations alongside raw counts. Seven families provide limited evidence. Do not equate time spent, a long streak or familiarity with one question with transfer.

| Observed difficulty | Next change to try | How to evaluate it |
| --- | --- | --- |
| The purpose of a derivation is unclear | Show the consequence of a poor decision, then let the learner formulate the objective. | On an unseen case the learner can explain what the loss measures and why. |
| A method is recognisable only when named | Add pairs where the same situation calls for different actions after one assumption changes. | The learner names the decisive fact and can reject a plausible alternative. |
| The setup is correct but algebra breaks down | Add a short prerequisite drill, then return to the original decision in a new setting. | Work improves without losing the independent method score. |
| Paper review is too generous or too slow | Refine the comparison criteria and support marking the first divergent line. | A second reading of the same attempt yields a consistent assessment. |
| Practice becomes familiar too quickly | Expand reviewed variants, reserve new transfer items and record exposure across revisions. | A larger share of the bank remains genuinely unseen for delayed checks. |

## Likely next features

1. **More mathematical connections.** Link PCA, covariance-weighted errors, quadratic optimisation and linear flow through shared skill tags. After attempting a case, offer a new one in another area. Keep method names hidden during the next attempt.
2. **More MLSP decisions.** Add partial observation and tracking, state estimation, RLS versus fixed-step updates, sparse recovery, kernel choice and time-frequency analysis. Include cases where the right response is to ask for a missing measurement.
3. **More Machine Learning and Dynamical Systems.** Turn guided work on validation, probabilistic classification and linearisation into unlabelled transfer families. Extend equilibria and nonlinear stability with proofs, counterexamples and qualitative predictions.
4. **Procedural variation.** Use seeded generators with domain restrictions and independent checks. Validate singular cases, repeated eigenvalues and contradictory evidence deliberately. Keep fresh transfer examples separate from numeric rerolls.
5. **Personal practice history.** Show trends by stage and skill, uncertainty flags and time since an independent success. Add local export, import and deletion before account sync.

## Features that need a separate design

| Feature | When it is worth building | Design question to resolve first |
| --- | --- | --- |
| Login and cross-device sync | Practice on several devices becomes routine | How do local profiles migrate, merge and remain exportable and private? |
| Mathematical input and symbolic checking | Equivalent answers are awkward to self-check | Which expression classes, domains and assumptions can be checked reliably? Never execute arbitrary input. |
| Optional handwriting feedback | Comparing a paper solution is the main friction | Can a learner confirm transcription, limit retention and delete an upload? Keep paper-only use available. |
| Optional AI tutor | Fixed hints repeatedly miss the point of confusion | Can it identify the first divergent step, accept valid alternatives and abstain when uncertain? Keep reference answers and numeric checks independent of a model. |
| Additional interactive labs | Predictions show a persistent conceptual gap | Which parameter can the learner change, what must they predict first and how will the plot be checked numerically? |

Keep an optional exam rehearsal separate from everyday practice if demand emerges. The core product should reward recognising and applying a method in a fresh situation.
