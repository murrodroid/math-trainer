# Finding and checking source material

Use the course library to find a reasoning task, check the notation and discover realistic constraints. The app must run without the library. This public project contains original practice and short academic locators only.

The [reading log](knowledge-map.md#reading-and-source-limits) records editions, public course descriptions, prerequisite material and access gaps for eight sources of modelling skills. A course code identifies a reference, never a learner’s enrolment.

## Locate the library

1. Prefer two sibling checkouts, `repos/math-trainer/` and `repos/dtu-courses/`. An explicit `COURSE_ROOT` overrides the default `../dtu-courses`. If this project lives inside the course checkout, use `COURSE_ROOT=..` after confirming the course folders are there. Keep the choice local to the author. Treat the library as read-only and check its current branch, revision and any local changes before relying on it.
2. With no checkout, use the connected GitHub account to find the authorised `dtu-courses` repository. Verify the owner, branch and directory listing. Fetch the specific files below at the same resolved commit. A PDF may require the file API’s base64 encoding. Decode it in private scratch space outside this project.
3. Re-list each relevant directory. The table below describes a known layout. If paths changed, search by course number, year, topic or exercise identifier. Read any applicable course instructions before working with the material.
4. If access is missing, record which reference could not be checked. Either use a verifiable public reference or derive an original general-maths exercise and verify it independently. Omit unverified course attributions. Keep an item out of a course-specific batch if its alignment is uncertain.

For a local checkout, the commands below inspect the original question sheet and preserve page boundaries. Run them from the project root using Bash.

```bash
library="$(printenv COURSE_ROOT || printf '%s' ../dtu-courses)"
git -C "$library" rev-parse HEAD
git -C "$library" status --short
mlsp="$library/02471_mlSignalProcessing"
find "$mlsp/exams" -maxdepth 1 -name '*_exam.pdf' -print
pdftotext -layout -f 4 -l 4 "$mlsp/exams/02471_E22_exam.pdf" -
```

Read the problem setup on the preceding page too. Verify diagrams, signs, matrix entries, indices and transposes against the rendered PDF. Use an image of the relevant page if the notes are handwritten. Keep any working extracts outside Git. Never run downloaded notebooks or scripts just to inspect them.

## Choose a small set of sources

Each path below is relative to the named folder. Start with one use case, one source for the underlying mathematics and one independent way to check the result.

### MLSP · `02471_mlSignalProcessing/`

| Need | Fetch | What to extract |
| --- | --- | --- |
| Assessment demand | `exams/02471_E21_exam.pdf` through `exams/02471_E25_exam.pdf` | Givens, target, information withheld, whether a method is named, and the reasoning the student supplies |
| Ordinary exercise | `exercises/week04/ex4.pdf`, with the same pattern for weeks 02–13 | Setup and preceding parts. Read `4.2.6` as week 4, exercise 2, subquestion 6. Check which assumptions carry over. |
| Practical convention | `exercises/week04/python/Week_4.ipynb`, `lms.py` and `nlms.py` in that folder | Signal order, update timing and where learners supply missing operations. Starter code can have placeholders. Paper work need not appear in a notebook. |
| Filter theory | `lectures/02471_lec3_linear_filtering.pdf`, `lectures/02471_lec4_adaptive_lms.pdf` and `lectures/02471_lec5_adaptive_rls_2024.pdf` | Define the desired signal, error sign, gain convention, population assumptions and data available at each step. |
| Prerequisites | `preliminaries/preliminaries-matrix-derivatives.pdf`, `preliminaries/preliminaries-probability.pdf` and `preliminaries/preliminaries-lagrange-multipliers.pdf` | Find one identity that can become a drill or the second hint. |
| Longer derivations | `exercises/week05/ex5.pdf` `5.1`, `problem_sets/ps1/problem_set_1.tex` `1.10` and `problem_sets/ps3/problem_set_3.tex` | Recursion, constrained projection and probabilistic modelling. Extract a prerequisite or a changed assumption. Avoid reproducing assessed tasks. |

Look for annotated lectures only when notation or an omitted step needs clarification. Consult corresponding `_sol` material only when permitted and necessary to verify an independently derived result. Keep questions, lecturer solutions and learner work distinct. Never treat silence in a notebook as evidence of a learning gap.

### What the five MLSP papers show

The set contains both explicitly named methods and problems where the learner must infer the useful relationship. A section heading can still reveal the broad topic. Hiding that heading for transfer practice is an intentional design choice.

| Paper and problem | Reasoning demand observed | Original practice to design |
| --- | --- | --- |
| E21 `3.1–3.2` | Use available moments, then reason about tracking under an explicitly specified update | Have the learner decide what can be recovered from aggregate information and what needs a stream. |
| E22 `2.3–2.4` | Select a relationship from correlation data, then carry out a named LMS step | Separate choosing an estimator from implementing a supplied update. |
| E23 `1.2` and `3.3` | Account for noise structure or turn a performance requirement into a constraint | Change an independence assumption and ask which part of the argument fails. |
| E24 `2.4–2.6` and `7.1` | Infer a parameter or a bound, execute a named NLMS step, justify a kernel from geometry | Change what is unknown. Require a reason a plausible alternative would fail. |
| E25 `3.3–3.5` | Work backwards from a fitted model, carry out named LMS, then interpret an error budget | Reverse the direction of a familiar calculation and ask which measurements are still missing. |

These are pointers for authors. Do not copy prompts, figures, constants, answer choices or solutions. A deliberately unnamed update must provide enough constraints for the requested decision. A changing system alone does not uniquely imply LMS.

### Dynamical Systems · `01617_dynamicalSystems/`

- Start with `plans/week1.pdf` for one-dimensional flow, `plans/week2.pdf` for linear systems and invariant subspaces, `plans/week3.pdf` for well-posedness and invariance, and `plans/week4.pdf` and `plans/week5.pdf` for local behaviour and hyperbolicity.
- Use matching `notes/notes_w02.pdf` through `notes/notes_w05.pdf` as needed. Check the theorem and hypotheses in `book.pdf` using the sections identified by the plan. Distinguish the definition, local hypotheses and global claims.
- For a proof, look at the kind of justification requested in `assignments/a1.pdf`. Invent a different field or constraint. Test a boundary case and check tangency or uniqueness before asserting invariance.

### Machine Learning · `00000_oldCourses/02450_introMachineLearning/`

- Look in `02450_Book.pdf` and `exercise_pdfs/` for the definition, prerequisites and notation. Verify the section before citing it.
- Inspect `02450Toolbox_Python/Scripts/ex5_2_1.py` for a linear relation with noise and `02450Toolbox_Python/Scripts/ex6_1_1.py` for model complexity and held-out evaluation. Design fresh data and a new decision.
- For a shared skill, compare the MLSP PCA problem `1.10` with a dimensionality reduction example. Ask what centring, scaling and the chosen metric change. Test the result in a new feature space.

### Optional implementation reference · `02516_introDLCV/trainer/`

Read `README.md`, `coach.py`, `learning.py`, `progress.py` or `labs/core.js` for one relevant idea such as delayed practice, state transitions or a lab control. Keep the new app independent. Exam points, timed papers and course-specific priority weights do not belong in its learning measure.

## Record provenance without publishing private material

For each item retain a minimal locator, for example `02471 · E22 · 2.3`, and a short description of the skill borrowed. Record private revision hashes, local paths and verification notes only in a private working log when needed. Never commit an account name, private URL, raw extract, course file or learner data. Keep all references hidden until the exercise is complete.

Finish with [the authoring checks](authoring.md).

## Signal processing reference

Use the [DSP primer](https://github.com/philgzl/dsp-primer) to check the scope of signal acquisition, convolution, Fourier analysis and digital filtering. The [prerequisite list](https://courses.compute.dtu.dk/02471/prereq/) and [public outline](https://courses.compute.dtu.dk/02471/overview/) provide the background and application topics. The [guide](skill-index.md#signal-processing) follows mathematical dependencies. Its examples are original.

| Source locator | Teaching decision | Implementation |
| --- | --- | --- |
| DSP primer and 02471 preliminaries | Separate a clock error from clipping, choose a transform, interpret a windowed spectrum and compare filter responses. | [Signals, transforms and filters](../math_trainer/signal_basics.py) |
| 02471 lectures 2–5 | Distinguish population moments from observed data and select a batch, adaptive or recursive estimator. | [Estimation and adaptation](../math_trainer/signal_adaptive.py) |
| 02471 lectures 6–8 | Identify the sparse representation, choose a shrinkage rule or learn components under explicit assumptions. | [Sparse recovery and source models](../math_trainer/signal_sparse.py) |
| 02471 outline, modules 9–13 | Separate posterior inference from path decoding and compare state estimation with nonlinear regression. | [Inference and kernels](../math_trainer/signal_inference.py) |

For additional mathematical checks see [Beck and Teboulle on shrinkage](https://www.cs.cmu.edu/~airg/readings/2012_02_21_a_fast_iterative_shrinkage-thresholding.pdf), [Aharon, Elad and Bruckstein on K-SVD](https://www.khoury.northeastern.edu/home/eelhami/courses/EE290A/K-SVD_Elad.pdf), [overlap-add reconstruction](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.stft.html#notes), [kernel spaces](https://web.stanford.edu/class/stats305c/lectures/RKHS.html) and [Smola and Schölkopf on support vector regression](https://alex.smola.org/papers/2004/SmoSch04.pdf). Match the chosen loss scaling and transform conventions before comparing formulae. For whitening, scale ambiguity and the fixed-point update see [Hyvärinen and Oja on independent component analysis](https://www.cs.helsinki.fi/u/ahyvarin/papers/NN00new.pdf).
