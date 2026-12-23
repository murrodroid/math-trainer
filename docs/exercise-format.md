# Exercise format v1

This is the contract for the initial implementation. See [the full example](examples/filter-fit.md) for a valid record and [learning design](learning-design.md) for how it is shown.

## Files and identity

Store each reviewed item in `content/<family>/<role>.json`, UTF-8, one JSON object. The scheduled family IDs are listed in the [curriculum](curriculum.md). Identify the exercise by `<family>.<role>`. Use the same ID when fixing a typo. Increment `revision` for any published content change. A different reasoning task deserves a new family or a new ID scheme agreed in this document. Do not silently reuse a progress record for different maths.

Seven scheduled families have five exercises each. Nine additional topics have a drill and a bridge each. Development checks accept incomplete coverage. Release checks enforce all 53 slots, the three prediction labs and the quiz paths.

| Key | Type | Constraints |
| --- | --- | --- |
| `version` | integer | Exactly `1` |
| `id`, `family`, `role` | strings | ID matches the path. Family uses lowercase ASCII words separated by hyphens. Role is `case`, `drill`, `bridge`, `contrast` or `transfer`. |
| `revision` | positive integer | Starts at 1 |
| `area` | string | `mlsp`, `machine-learning` or `dynamical-systems` |
| `skills` | array of strings | Unique, nonempty subset of the seven [skill tags](curriculum.md#areas-and-skills) |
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
| `numeric` | Optional scalar check on `work` only, with `label`, finite `expected` and nonnegative finite `atol` (zero for exact counts) |

Reject unknown keys, missing required keys, duplicate IDs, whitespace-only strings, invalid enumerations, non-finite numbers and unexpected types. Do not coerce strings or booleans to numbers. Report the file, offending field and reason. Text uses single dollar delimiters for inline LaTeX. JSON requires doubled backslashes. Reject raw HTML and executable content. Escape plain text and render only supported maths. Never insert a learner’s draft as markup.

## What crosses the interface

Before comparison, send only the scenario, current phase, current question, explicitly requested hint and optional numeric label. Keep a generic attempt URL. On case, contrast and transfer, check the scenario and the goal and method questions and hints for `method_terms` using case-insensitive whole phrases. Handle punctuation and avoid matching `LMS` inside `NLMS`. Flag formulas and other cues in human review. Mechanical matching alone cannot detect an answer implied by a heading.

Do not serialize the whole item and hide it with CSS. Only return the reference, criteria and pitfall of phases ready for comparison. The method comparison can name the method. Keep the work solution, numeric target and lab hidden until their own comparisons. Once finished, offer the source locators and skill tags.

The optional Learn panel draws on the [application lesson](../math_trainer/lessons.py) and [skill reference](../math_trainer/catalogue.py) after a deliberate request. Keep its chapter metadata out of the initial challenge payload. A staged prompt stores `read_help` separately from the hint count. Apply the [reading rules](learning-design.md#reading-while-solving) before returning the teaching material.

## Checking answers

- Compare a finite decimal value using $|a-b|\leq\mathrm{atol}$. Accept a single decimal comma or decimal point and surrounding whitespace. Treat a blank as no submission. Reject invalid syntax, infinities, NaN and mixed separators with a retry message. Never evaluate expressions.
- A well-formed wrong answer counts as a failed check. Retain the first outcome after retry. The learner may explicitly skip numeric entry and compare on paper. Keep that evidence separate from automatic checks.
- Mark free-form algebra, method choices and proofs by self-comparison. A valid alternative can meet the criteria. Never require exact LaTeX matching.
- Pin an attempt to `id` and `revision`. Preserve completed history after edits. If an open revision is unavailable, explain the change, end that attempt without a grade and offer the current one. Never compare old working to a silently changed target.

## Guided quizzes

The [study directory](../study/) contains one UTF-8 array per subject group. Each unit has a globally unique lowercase hyphenated `id`, a `title`, a source locator in `source`, an `idea`, a worked `example` and three `questions`. The optional positive integer `revision` defaults to 1. Increase it when changing published questions, grading or answer order. A previous revision’s outcomes cannot resume against the new key. Add its ID to one path in [study.py](../math_trainer/study.py). [topics.py](../math_trainer/topics.py) declares lesson links and overlaps with delayed material.

- Each question has `ask`, `answer`, `hint` and `why`. The explanation should show a check or resolve a plausible mistake.
- Two questions have three distinct `choices` each. The integer answer is the zero-based index. Supply three hint entries in choice order with `null` at the correct index and distinct hints at the other two.
- The calculation omits `choices`, stores a finite numerical answer and has one hint string. A value with at most three decimal places requires an exact match. For other values, ask for three decimal places and accept an absolute error of at most 0.0005.
- Use plain text for hints and the same safe inline maths as staged exercises elsewhere. The [learning design](learning-design.md#guided-learning) defines scoring and paper comparisons.

## Reference and skill problems

[The catalogue](../math_trainer/catalogue.py) gives each skill one stable key, field and subject. Cross-links share that identity. Keep prerequisites acyclic. A reference supplies a title, intuition, formal statement, derivation, worked example, common mistake and source. For skills with guided quizzes the statement, example and source may come from the corresponding unit.

[The practice engine](../math_trainer/rotation.py) constructs a task from a skill key, a form and an integer seed. Return a tuple containing the question, numeric target or `None`, hint and worked reasoning. Use the supplied random generator. Keep generated data inside the mathematical domain. Exact answers must have a finite decimal representation. Otherwise ask for three decimals and use the inclusive tolerance 0.0005. Test the displayed answer through the same checker as learner input.

| Form | Main reasoning demand | Availability |
| --- | --- | --- |
| 0 | Calculate from the givens | Mixed practice and Calculations |
| 1 | Explain, diagnose or predict | Mixed practice, Intuition and challenges |
| 2 | Change the givens, apply in another setting or solve in reverse | Mixed practice and Calculations |
| 3 | Contrast cases, justify a claim or produce a counterexample | Mixed practice, Intuition and challenges |
| 4 | Choose a method in a fresh application | One delayed check per skill |

Persist a snapshot of the task with its seed, scope, mode, first outcome, help flags, ratings and timestamps. Use the saved snapshot for resume and redo. Reject stale actions by checking the active row and version in a write transaction. Store no scratch work or submitted values. Track the latest related reading separately. For quizzes, save the retry count so choice positions stay stable across a reload and each hint retains its original choice index.

Direct [Intuition](../math_trainer/intuition.py) uses a verbal variant if the corresponding mixed form requires algebra, a numerical result or a long proof. For each contrasting pair, change an assumption, provide a question and a reasoned comparison for each version, and check both against the same concept. Each direct calculation needs a deterministic target. Run [the verbal checks](../tests/test_intuition.py) and [tab tests](../tests/test_study_tabs.py). Save each named prompt independently by skill and mode. Only a completed rating enters the shared history.

For skills with two fixed pairs, extend each form with eight original `(ask, hint, why)` entries in [geometry](../math_trainer/intuition_geometry.py), [statistics](../math_trainer/intuition_statistics.py) or [systems](../math_trainer/intuition_systems.py). Each entry should test a different decision, misconception or boundary case. Keep the two original questions first. The seed indexes the resulting form. Store the prompt text, skip count and last checkpoint ID separately from ratings for [rotation after skips](learning-design.md#skill-practice). The [coverage checks](../tests/test_intuition_variety.py) exercise three rounds, including restarts.

The [other 117 skills](intuition-audit.md) keep one slot for each distinct prior argument. In each form, add enough original entries to reach ten slots. [Intuition](../math_trainer/intuition.py) uses the seed remainder modulo ten to select a slot and the quotient to vary an existing example. When two prior forms rely on the same argument, put them in the same slot and supply a new task in the vacated position. For a fixed prompt, the text identifies the task. For a group of examples, its label identifies the task across changes of numbers and conditions. Save the actual question and solution for resume.

Use the [coverage tests](../tests/test_intuition_coverage.py) to check the published audit, rotation and reachability of previous examples. A distinct string is insufficient evidence of a new task. Compare the decisive argument against every other entry in the skill, its existing prompts and its reserved application.

For the [audited calculations](calculation-audit.md) describe the two prior demands in the relevant module’s `AUDIT` table. Leave the second description empty when both forms use the same argument. In `extra(key, n)` supply three forward tasks and enough changed problems to reach eight types including retained originals. Use eight different inputs and numerical answers for each type. Keep slot order stable. The [deck builder](../math_trainer/calculations.py) uses a separate seed range for the new deck. Regenerate the table with `uv run python -c "from math_trainer.calculations import audit; print(audit(), end='')"` and run the [coverage tests](../tests/test_calculation_variety.py).

For [signal practice](../math_trainer/signal_practice.py), keep the chapter slug and prefix the practice key with `signal-`. Supply ten verbal tasks per form, a separate delayed application, and eight calculations with a changed unknown, method or constraint. For each integer from one through eight supply a set of givens and a different scalar answer for each calculation. The first four calculations use form 0 and the other four use form 2. In each form the seed remainder modulo four selects the calculation and the quotient selects the example. Keep the order stable so that stored ratings retain their meaning. [The bank checks](../tests/test_signal_practice.py) exercise the entire domain. Independently recompute from the displayed givens and compare reasoning before accepting additions.

For [modelling decisions](../math_trainer/modelling_cases.py), define an original situation, a short decision, feedback, a calculation on the same data, a numeric target and a worked solution with a practical check. Keep these cases separate from scheduled transfers. Change the revision if a stored turn would reproduce a different problem. Check the target independently in [the case tests](../tests/test_modelling.py).
