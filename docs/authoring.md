# Creating synthetic training exercises

Use this procedure for a single item or a batch. For the staged bank, one exercise is one reviewed, fixed example. Generate variants while authoring. The learner should never depend on a live model producing a correct solution.

## 1. Choose a decision worth practising

Read [curriculum coverage](curriculum.md) and the existing family if present. Identify the operation or decision that has too little practice. Write a one-sentence brief that answers three questions.

- What practical decision does the learner face?
- Which fact makes a mathematical move useful?
- What single change would make the learner reconsider it?

For example, a device must track a drifting gain using each new input and target once. It has a fixed step budget and cannot store a matrix. A later variant changes the scale of the incoming signal. The decision is how to update weights cheaply, then how to control sensitivity to input energy.

## 2. Establish the mathematical basis

Use the [source guide](sources.md). Read the setup and ordinary question before looking at any reference answer. Record the known quantities, unknowns, dimensions, time indices, assumptions and expected justification in working notes. Note whether the original task supplies a method name. Close the original prompt before writing a new one.

For a new synthetic exercise, change the scenario and structure of the data or the unknown. Changing only numbers, variable names or sentence order does not produce a new task. Use invented data. Keep an identifiable academic locator only for material actually checked.

## 3. Solve the new problem first

Write a complete independent solution and an alternative check. Work backwards to identify the first consequential choice. Keep a reason beside each non-obvious line. For each equality, check whether you used a definition, a model assumption or an algebraic identity.

| Risk | Check |
| --- | --- |
| Ambiguous estimator | List the data available at decision time, objective, resource limits and acceptable alternatives. If several methods fit, reward a justified choice or refine the constraints. |
| Invalid signal statistics | Verify symmetry and positive semidefiniteness of the joint moment matrix. Require positive definiteness when claiming a unique unconstrained minimiser. Distinguish covariance from second moment. |
| Ambiguous update | Specify the time order, residual sign and loss scaling. Half squared error and squared error give different gradient factors. Give a stabiliser for normalised updates when zero energy is possible. |
| Invalid proof | State the quantifiers and hypotheses. Separate necessity from sufficiency and local from global behaviour. Check a counterexample at a dropped hypothesis. |
| Fragile number | Compute without rounding intermediate steps. Check signs, units, limiting cases and a second representation. Justify the absolute tolerance from the displayed precision. |
| Misleading plot | Check at least two parameter values and a boundary against the formula. Expose a text equivalent and keep the result hidden until prediction. |

For a parameterised family, save the seed and generation rule in a reproducible author check. For fixed items the published givens and independent check suffice. Do not select only examples where a common shortcut happens to give the right answer.

## 4. Write the learner’s side

**Start with a consequence.** A model is too expensive, a sensor drifts, a safe region may be left, or a feature must be discarded. Explain what depends on the decision. Include the data necessary to reason, including a diagram description if needed.

**Remove method cues.** Keep names and distinctive formulas out of the scenario, early hints, heading, route, filenames delivered to the browser, badges, alt text and response options. A problem titled “LMS practice” assesses execution even with a neutral body. Ask the learner to produce a route before showing named choices.

**Do not remove the evidence.** “The system changes. Which algorithm?” is underdetermined. A better question describes paired observations arriving once, memory constraints, a linear prediction, a loss and an update budget. Ask for one defensible rule and why it fits. If a single answer is required, specify the distinguishing property.

**Use hints sparingly.** For each stage write two prompts. First direct attention to the goal or missing quantity. Then suggest a useful intermediate quantity or smaller case. Neither should supply the answer to that stage. A later hint can build on a comparison already visible.

**Let the learner do the work.** Use short prompts that work on paper. Keep a single main difficulty per item. Ask for the next justified line before long algebra. End by changing one condition and asking for a prediction or a decision.

## 5. Write the comparison and feedback

For each stage supply a compact reference, observable criteria and a common mistake. Describe why a plausible shortcut fails. State acceptable alternatives, including equivalent notation. Record only what can be inferred from an answer. Silence, time spent and the absence of typed work do not identify a misconception.

An example of useful feedback is “The units are correct, but which of these terms depends on the weights?” A learner should be able to resume from that point. Avoid giving away the next stage in an earlier reference.

For a prediction, ask what would change before revealing the experiment. For a proof, require a reason at the step that connects the hypothesis to the claim. A numeric example can refute a universal claim. It cannot certify one.

## 6. Build a family that tests transfer

Use the roles in the [curriculum](curriculum.md). Keep a case and a contrast close enough that one changed condition is visible. Give the delayed transfer a different application, surface vocabulary and data representation. Preserve the underlying decision. Write its full reference independently. Do not mention the earlier exercise.

In this example sequence for an online filter, the method names guide the author.

- **Case** — One observation arrives at a time. Derive a fixed-step gradient update from half the instantaneous squared residual. Accept a justified LMS-equivalent expression.
- **Drill** — Supply the update. Check sign, vector order and one numerical step.
- **Bridge** — Scale an input. Predict how the correction depends on input energy and what assumption is held fixed.
- **Contrast** — Ask for an update whose fraction of the current prediction error removed is independent of nonzero input energy. Derive normalisation and discuss the zero-input case.
- **Transfer** — Replace the audio problem with a load sensor. Require an efficient adaptation rule and a justification from the new constraints.

## 7. Check before adding to the bank

- [ ] The item follows the [exercise format](exercise-format.md), has a stable ID and fits its time budget. Compare it with the [complete example](examples/filter-fit.md).
- [ ] A reader seeing only the learner’s view can solve it. A reader who recognises the topic still has a genuine choice to justify.
- [ ] An independent calculation, derivation or counterexample checks the reference. Add a regression test for new numerical or visual behaviour.
- [ ] Each hint advances one step. The reference explains why the chosen method works and how to recognise alternatives.
- [ ] The transfer changes the setting or representation, and no earlier feedback spoils it. The item is original and safe for public release.
- [ ] Run `uv run python -m math_trainer.validate content --release` and `uv run pytest -q`. Check the paper and typed paths, hint use, an incorrect answer and a correct alternative in the app.
- [ ] Update the coverage table for new families, document any new source locations and report item IDs, verification performed and remaining ambiguities. Keep the whole implementation together for publication.

## 8. Add shorter guided quizzes

Start with the [knowledge map](knowledge-map.md). Select a specific skill, explain the idea and work a different example from each question. Follow the [quiz format](exercise-format.md#guided-quizzes). Write a hint for the particular error behind each distractor. Keep the correct answer out of the hint. State assumptions and units in the question, even when the example uses the same convention.

Give a separate reviewer the questions and source locators. Have them recompute the example and all three answers, check alternate interpretations and try the displayed rounding rule. Add a numerical regression test, update the quiz path and [curriculum](curriculum.md), and check whether opening the unit rehearses a pending transfer.

## Adding a reference and varied practice

1. Place the skill once in [the catalogue](../math_trainer/catalogue.py). Connect optional prerequisites in both directions through the prerequisite mapping. Check the [skill index](skill-index.md), common search terms and any related application routes.
2. Start with a concrete intuition. State the rule with all hypotheses, derive the useful step, work through an example and diagnose a common error. Give a short source locator. Keep the example different from the reserved problem.
3. Write the [five problem forms](exercise-format.md#reference-and-skill-problems). Change which quantity is unknown, which assumption holds or which approach is justified. Look for data that flip the answer. Reject invalid combinations by construction. Make the explanation specific to the sampled case. Never reuse a quiz or a public worked example as the delayed check.
4. Check the entire finite parameter domain where practical. Recompute results with an independent identity or forward substitution, render the maths, try degenerate cases and compare prompts for accidental answer reuse. Ask an independent reviewer to check the teaching choices and calculations. Correct issues and retest.
5. Run the release validator and full suite. Check the skill in the browser, including a paper comparison and a new problem after resuming. Keep the source archive and practice databases outside version control.

## Maintaining Learn coverage

When a practice question changes, compare its reasoning and prerequisites with the existing explanation. Check each Intuition argument and each distinct calculation procedure, including the constraints on the inputs. Teach a missing step with an original example or counterexample. Keep reserved applications out of the reference. Ask a separate reviewer to verify the explanation against the questions.

For the original 144 skills, update the gap summary and ordered heading and paragraph pairs in the relevant [Learn bank](../math_trainer/learn_coverage.py). Keep section order stable for links. Regenerate the [audit](learn-audit.md) with the command below and check the [coverage tests](../tests/test_learn_coverage.py).

```sh
uv run python -c "from math_trainer.learn_coverage import audit; print(audit(), end='')" > docs/learn-audit.md
```

For the 32 signal lessons, use the chapter slug in the relevant [signal bank](../math_trainer/signal_coverage.py). Check all verbal prompts and each calculation method against the original chapter and its additional sections. Keep the order stable, run the [signal coverage checks](../tests/test_signal_coverage.py) after regenerating the [chapter audit](signal-learn-audit.md), and check both practice tabs.

```sh
uv run python -c "from math_trainer.signal_coverage import audit; print(audit(), end='')" > docs/signal-learn-audit.md
```
