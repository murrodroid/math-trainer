# Proposed section map

This is a proposal for a usability pilot. Today, Home, Learn, Concepts and Paper trainer share the same directory. The choice of tab changes what clicking a skill does. A learner looking up an idea in Concepts can start an exercise by accident. The [in-question Learn panel](learning-design.md#reading-while-solving) is already implemented.

## What each section promises

| Section | Opening view | What the learner does | How it ends |
| --- | --- | --- | --- |
| Home | Search for a topic, resume work, see what is due | Pick a subject, then choose Learn, Intuition or Calculations. Offer one short modelling decision too. | Return to the exact unfinished problem, or start the selected activity. |
| Learn | A searchable reference with the full field, subject and skill hierarchy | Open an explanation. Start with intuition, show a useful diagram, state assumptions, derive the result, work an example and show where it fails. Include jump links for a quick refresh. | Finish reading, follow a connection or choose **Try intuition** or **Solve a calculation** at the bottom. |
| Intuition | One short question with a visible topic selector | Predict an effect, explain a constraint, give a counterexample or choose a method. Think on paper or type before revealing choices or reasoning. No calculation is required. | Compare the reason with explicit criteria. Vary an assumption or switch deliberately to a calculation. |
| Calculations | Givens, a precise target and space to work | Set up the mathematics, derive or compute the answer and check it. Support paper, optional working and deterministic numerical checks where appropriate. No preliminary quiz is required. | Compare steps with a worked solution. Separate setup mistakes from arithmetic, then offer a changed problem. |

Keep the selected topic when changing activities. Label every activity explicitly. A skill title in the library always opens its explanation. Retain the old quiz questions as guided checks, classified by the thinking each one requires. A choice of paper or keyboard belongs inside an activity.

## Two routes through practice

**Modelling** starts on Home or in Intuition. For example, two independent unbiased sensors report different measurements with known, unequal variances. Which should carry more weight in a minimum-variance unbiased linear estimate, and why? Let the learner choose **Check my decision** or **Solve the full case**. Carry the same measurements into the calculation. Derive the weights, compute the estimate and check how correlated errors would change the argument. If the learner opens feedback first, mark the continuation as guided.

**Review** is a queue on Home. Show the amount due and the kind of work without giving away the method. If nothing is due, offer ordinary topic practice. Start with focused examples and mix earlier topics in later sessions. Solving an exercise labelled “least squares” shows different evidence from choosing that method for an unfamiliar situation. Report assisted work, execution and delayed method selection separately.

## Why these activities

- [Barbieri and colleagues](https://doi.org/10.1007/s10648-023-09745-1) found an average benefit for worked examples across 55 mathematics studies. Give learners a correct, followable solution before asking them to solve a new version.
- [Schoenherr and colleagues](https://www.sciencedirect.com/science/article/pii/S1747938X24000484) found benefits that varied across 41 visualisation studies. Show what a change means mathematically. For least squares, move the fitted point along a line and watch the residual and squared error change together.
- In [a university probability study](https://www.sciencedirect.com/science/article/pii/S0959475222000044), students who mixed problem types during practice did better on a later test than those who practised only in blocks. [Murray and colleagues](https://doi.org/10.1007/s10648-025-10035-1) found more consistent evidence for spacing mathematics practice than for testing over restudy. Offer optional checks now and another opportunity later.
- [SIAM and COMAP's modelling guidelines](https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/) emphasise assumptions, interpretation and validation. A full case should end with a decision about the original situation.

These sources inform the activities. The labels and number of sections are product choices to test.

## Pilot with least squares

1. Ask a new learner to find the derivation of the normal equations. They should be able to read it and leave without starting a question.
2. Ask for a prediction about the residual when the fit improves. The learner should encounter a conceptual question without a numerical submission.
3. Ask the learner to fit a coefficient from a new pair of observations. They should reach a calculation directly, consult Learn and keep their working.
4. Start a sensor decision. Verify that stopping after feedback and solving the complete case are both clear choices.
5. In a later session offer an unlabelled problem with different data and constraints. Check whether the learner can justify the objective, method and first step before consulting help. Record where they got stuck.
