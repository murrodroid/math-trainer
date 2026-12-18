# Exercise format v1

This is the proposed contract for the initial implementation. See [the full example](examples/filter-fit.md) for a valid record and [learning design](learning-design.md) for how it is shown.

## Files and identity

Store each reviewed item in `content/<family>/<role>.json`, UTF-8, one JSON object. The first six family IDs are listed in the [curriculum](curriculum.md). Identify the exercise by `<family>.<role>`. Use the same ID when fixing a typo. Increment `revision` for any published content change. A different reasoning task deserves a new family or a new ID scheme agreed in this document. Do not silently reuse a progress record for different maths.

For the first release, each family has one exercise per role. Validate individual records separately from coverage so a small development bank can run. Full release checks enforce all 30 slots.

| Key | Type | Constraints |
| --- | --- | --- |
| `version` | integer | Exactly `1` |
| `id`, `family`, `role` | strings | ID matches the path. Family uses lowercase ASCII words separated by hyphens. Role is `case`, `drill`, `bridge`, `contrast` or `transfer`. |
| `revision` | positive integer | Starts at 1 |
| `area` | string | `mlsp`, `machine-learning` or `dynamical-systems` |
| `skills` | array of strings | Unique, nonempty subset of the six [skill tags](curriculum.md#areas-and-skills) |
| `mode` | string | `model`, `derive`, `calculate`, `prove` or `explore` |
| `minutes` | integer | 2 for drill, 3 for bridge, 5 for all other roles |
| `scenario` | string | Learner-visible situation, givens and constraints. Use plain text with optional inline maths. |
| `method_terms` | array of strings | Nonempty list of answer-bearing names and aliases to check for accidental disclosure |
| `steps` | array of objects | In order, `goal`, `method`, `work`, `meaning` for case, contrast and transfer. Drill and bridge use `work`, `meaning`. |
| `sources` | array of objects | Nonempty list of `{locator, skill}` strings identifying the academic reference and reasoning borrowed. Use `original` for a fully independent construction. |
| `verification` | string | A reproducible independent check for authors, never sent to the learner |
| `lab` | optional string | `covariance`, `phase` or `descent`. Required exactly for `explore` mode. Only available after the meaning prediction. |

## A step

| Key | Purpose |
| --- | --- |
| `phase` | One of the ordered stages above |
| `ask` | One focused question |
| `hints` | Exactly two distinct, progressively stronger strings |
| `reference` | A compact worked comparison, displayed on explicit reveal |
| `criteria` | One or more short statements of what counts, including acceptable equivalent reasoning where relevant |
| `pitfall` | One likely mistake and the reason it matters |
| `numeric` | Optional scalar check on `work` only, with `label`, finite `expected` and strictly positive finite `atol` |

Reject unknown keys, missing required keys, duplicate IDs, whitespace-only strings, invalid enumerations, non-finite numbers and unexpected types. Do not coerce strings or booleans to numbers. Report the file, offending field and reason. Text uses single dollar delimiters for inline LaTeX. JSON requires doubled backslashes. Reject raw HTML and executable content. Escape plain text and render only supported maths. Never insert a learner’s draft as markup.

## What crosses the interface

Before comparison, send only the scenario, current phase, current question, explicitly requested hint and optional numeric label. Keep a generic attempt URL. On case, contrast and transfer, check the scenario and the goal and method questions and hints for `method_terms` using case-insensitive whole phrases. Handle punctuation and avoid matching `LMS` inside `NLMS`. Flag formulas and other cues in human review. Mechanical matching alone cannot detect an answer implied by a heading.

Do not serialize the whole item and hide it with CSS. Only return the reference, criteria and pitfall of phases ready for comparison. The method comparison can name the method. Keep the work solution, numeric target and lab hidden until their own comparisons. Once finished, offer the source locators and skill tags.

## Checking answers

- Compare a finite decimal value using $|a-b|\leq\mathrm{atol}$. Accept a single decimal comma or decimal point and surrounding whitespace. Treat a blank as no submission. Reject invalid syntax, infinities, NaN and mixed separators with a retry message. Never evaluate expressions.
- A well-formed wrong answer counts as a failed check. Retain the first outcome after retry. The learner may explicitly skip numeric entry and compare on paper. Keep that evidence separate from automatic checks.
- Mark free-form algebra, method choices and proofs by self-comparison. A valid alternative can meet the criteria. Never require exact LaTeX matching.
- Pin an attempt to `id` and `revision`. Preserve completed history after edits. If an open revision is unavailable, explain the change, end that attempt without a grade and offer the current one. Never compare old working to a silently changed target.
