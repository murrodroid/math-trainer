# How practice works

The skill to develop is starting from a messy situation and knowing what to try next. A learner may understand every line once it is shown and still struggle to choose the first line. A session gives repeated opportunities to make that decision.

A good outcome is being able to explain, days later, why an unfamiliar problem calls for a particular method and what would make that choice change.

## The first minute

The home screen offers **Start 10 minutes**, alternatives of 5 and 20 minutes, and an optional area filter. The default mixes all three [application areas](curriculum.md). Show one situation immediately after starting. No mandatory lecture, sign-in or topic selection.

**Quick practice** opens a single drill, guided exercise or experiment by choice. This lets a learner play with a phase portrait or do a calculation even when no review is due. Only drills and bridges appear here. Keep cases, contrasts and transfers in the scheduled path.

For instance, an engineer needs to correct a sensor reading. They know some averages about the input and target. They have lost the original samples. Can they still build a predictor? The information available gives the mathematics a purpose.

Ask one question at a time. In a method-selection exercise, the learner sees a situation with the necessary assumptions and constraints. Give the objective in everyday language when the application requires it. Leave its mathematical formulation to the learner.

| Stage | Learner’s decision | What a useful comparison explains |
| --- | --- | --- |
| Goal | What must improve? What quantity captures it? | Why this objective answers the practical question and what a tempting proxy misses |
| Method | Which facts make an approach possible? What would rule it out? | A defensible route, one plausible alternative and the assumption that separates them |
| Work | What first line uses the information available? Carry it through. | Why that transformation helps, intermediate steps, conditions and a check |
| Meaning | Predict the effect of one change. What decision would you make now? | A consequence, limit, counterexample or interactive check |

A method name alone is insufficient. A justified derivation without the standard name can be fully correct. A learner who needs an algebra hint after proposing the right method keeps credit for that decision.

## Paper and browser

**On paper** is the default. **Type here** opens an optional plain-text scratchpad for each stage. Switching keeps drafts in memory for the active exercise. Explain that leaving or reloading clears drafts. Render authored equations locally. Treat typed text as text. Never require retyping a handwritten derivation, a photo or an account.

1. At each prompt offer **I have an answer**, **Hint** and **I’m stuck**. Two hints per stage progress from a question about the constraint to a concrete next move. Asking for a hint records assistance only on its stage.
2. Collect both goal and method commitments before showing either reference. A goal comparison can reveal the method. If stuck, allow the learner to move on and mark that stage missed. Keep a direct path to comparison.
3. Show the two comparisons and self-rate each. Then handle work and meaning separately, committing before each comparison. Short guided tasks start at work. Keep later answers hidden. Returning to an earlier comparison retains recorded help.
4. For a numerical check, allow a short value even when working on paper. Give targeted feedback and a retry or a reveal. A paper user may compare directly and self-rate. Distinguish self-review from a verified number. A right number cannot establish the quality of a proof.
5. On experiments, require a prediction or an explicit pass before revealing the plot and controls. After exploring, ask what changed and why.

No model grades free text in the first release. Only the current prompt and permitted feedback reach the browser. Hide future steps and method-bearing metadata from titles, URLs, navigation, accessible labels, source links and charts. A learner can always inspect this open project. The purpose is to avoid accidental hints during practice.

## Evidence and feedback

Record the result of each applicable stage. Keep the original result across retries.

| Result | Rule |
| --- | --- |
| `independent` | The first committed response met the criteria without help. A normal comparison afterwards is fine. |
| `assisted` | A hint, guess or correction was involved, even if the final response was right. |
| `missed` | The learner passed, could not justify the result or needed the reference to finish. |

A revealed answer before committing counts as a pass. A failed numeric check caps that stage at assisted. After an incorrect check, revealing without a correct retry gives missed. Record whether each result came from self-review or a numeric check. Numeric success still requires self-review of any reasoning criteria. Use the weaker result. An abandoned exercise is unfinished, with no fabricated grade.

The summary shows **Goal**, **Method**, **Work** and **Meaning** separately, reports the earliest difficulty and describes the next practice. Omit inapplicable stages. A guided calculation never proves independent method choice.

## Review and session selection

Use the [five roles](curriculum.md) per family. These intervals are initial product defaults to evaluate during the pilot.

- Begin a new family with `case`. Cycle through `case → contrast → transfer → case`. Schedule the next one after 1, 3 and 7 days respectively, measured from the preceding completion in UTC. One day means 24 hours.
- If any stage of a case, contrast or transfer needed help, schedule a short repair for the next session. Pick `drill` for a first difficulty in work and `bridge` for goal, method or meaning. After one completed repair, keep the next scheduled challenge and allow at least 24 hours after the repair. A repair never advances the cycle or earns transfer credit.
- A completed quick practice task can satisfy the matching pending repair. Otherwise it leaves the cycle untouched. Allow at least 24 hours between any guided practice in that family and a reserved transfer. Record voluntary practice separately.
- At each selection, restrict to the chosen area, remaining minutes and families unused in this session. Prefer outstanding repairs, then due challenges, then unseen families. Break ties by oldest due time, then stable family ID. Never show a transfer early. If nothing fits, offer a clean finish and the next due time when known.
- Minutes are estimates. Deduct an item’s planned minutes once, on completion. Never cut off a proof on a timer. Resume an unfinished attempt before choosing a new one, or let the learner abandon it and end the session. Keep revealed material and hint use recorded on resume.

## How to measure progress

Show raw counts with denominators. For each family, reserve its first `transfer` for a delayed check. Count the first completed attempt only if the exercise had no earlier exposure and it was due. A resumed attempt is the same exposure. A prior abandoned attempt disqualifies that item from this measure. Keep ordinary practice available afterwards.

Report **independent method choices** on those checks, and separately how many had both independent goal and method. Count assisted and missed checks in the denominator. No eligible attempts means **No delayed checks yet**. With six families, display the individual cases alongside counts. This small pilot can reveal patterns, but cannot establish long-term mastery.
