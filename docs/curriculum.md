# Initial curriculum

**Target** — 30 original exercises, six families and three small experiments. The bank currently contains the filter-fit case. The other 29 slots are planned.

An **area** is where the problem arises. A **skill** is the maths used. A **family** groups problems that practise the same decision. A **mode** describes the main action. A **role** determines when an exercise appears.

## Areas and skills

| Area ID | Application | Questions to practise |
| --- | --- | --- |
| `machine-learning` | Machine Learning | What objective matches the data? How should a model generalise? What information is lost by compressing a representation? |
| `mlsp` | Machine Learning for Signal Processing | Which signal is observed, which is desired and what can be learned from the available statistics or samples? |
| `dynamical-systems` | Dynamical Systems | Which trajectories matter? What determines their stability? When does a local argument apply? |

Machine Learning gets equal space in the first bank. Give each exercise one primary area for session selection and one or more skill tags from `linear-algebra`, `matrix-calculus`, `probability`, `optimisation`, `dynamics` and `reasoning`. A shared tag can connect several areas. For instance, a covariance matrix can describe the cost of a prediction error, the spread in a projected direction or the curvature of a quadratic loss.

Use one primary mode from `model`, `derive`, `calculate`, `prove` and `explore`. Method selection is a stage across modes. Selecting a mode or area should never identify the intended answer.

## Five exercises per family

| Role | Time | Purpose | Stages |
| --- | --- | --- | --- |
| `case` | 5 min | Choose a method from an application with no method label | All four |
| `drill` | 2 min | Practise a mathematical operation in isolation | Work, meaning |
| `bridge` | 3 min | Explain a distinction or repair a missing intuition with guidance | Work, meaning |
| `contrast` | 5 min | Change one decisive condition so a previous move needs revisiting | All four |
| `transfer` | 5 min | Recognise the same decision in an unfamiliar setting without prompts naming the method | All four |

The [review rules](learning-design.md#review-and-session-selection) reserve the last two challenges for later sessions. Drills and bridges may name methods and are also available through Quick practice. For a bridge, the work can be an argument about why a method fits. Keep the answer to the later transfer hidden.

## The 30 slots

Each row specifies five distinct original problems. These are author notes, never learner-facing titles.

| Family and area | Case | Drill | Bridge | Contrast | Transfer |
| --- | --- | --- | --- | --- | --- |
| `filter-fit` · MLSP | [Fit a fixed sensor predictor from moments](examples/filter-fit.md) | Build a two-tap correlation matrix with the right lags | Explain why a coefficient can be negative when its input is uncorrelated with the target | Replace population moments with a finite paired recording. State which quantities must be estimated | Decide whether an equaliser can meet a distortion budget from summary statistics |
| `online-update` · MLSP | Track a drifting calibration with one observation, a fixed gain and linear work per sample | Compute one residual and update with a stated sign convention | Predict the effect of scaling input amplitude on a weight update | Require the correction to account for varying input energy | Choose and justify an update for a changing mechanical load with limited memory |
| `linear-flow` · Dynamical Systems | Decide which initial offsets settle in a two-dimensional linear flow | Resolve an initial state along two eigenvectors | Predict a phase portrait from two real eigenvalues | Replace a decaying mode by a growing one. Reassess the set of safe initial states | Infer the long-run direction of a coupled thermal perturbation |
| `invariance` · Dynamical Systems | Test whether a proposed curve can contain a trajectory | Differentiate a graph along a vector field | Explain tangency versus a vanishing component | Construct a counterexample after changing one component of the field | Prove or disprove preservation of a constraint in a two-species model |
| `regression` · Machine Learning | Fit a linear model when measurements have unequal known variances | Differentiate a quadratic loss with fixed symmetric weights | Relate residual weighting to measurement uncertainty | Replace unequal independent errors by correlated noise | Decide how to combine sensor readings in a new regression design and justify the loss |
| `projection` · Machine Learning | Compress centred embeddings to one coordinate while retaining maximum variance | Compute the variance along a unit vector | Compare variance and reconstruction error on a two-dimensional cloud | Introduce unequal feature units and state which metric matters | Find a one-dimensional representation for a new feature space under a length constraint |

Build `filter-fit` first. Then add one case per remaining family before expanding each row. Five-minute cases should have one substantive mathematical move. Split a longer derivation into a case and a linked drill. The first release should include every mode, with an actual proof or counterexample in `invariance`.

## Experiments embedded in the bank

These count toward the 30. Each uses `explore` mode and the meaning stage of a bridge. Start with a prediction. Reveal a numerical readout and a visual. Ask for the condition that changed the outcome.

| Bridge and lab ID | Interaction | Mathematical check |
| --- | --- | --- |
| `projection` · `covariance` | Rotate a unit projection over a centred cloud with covariance $C$. Change the sign of the off-diagonal entries. | For $C=\begin{pmatrix}2&c\\c&2\end{pmatrix}$ and $-1.5\le c\le1.5$, the two diagonal unit directions have variances $2+c$ and $2-c$. They tie at zero. |
| `linear-flow` · `phase` | Change one real eigenvalue. Compare trajectories starting on and off an eigendirection. | With $A=\operatorname{diag}(-1,b)$ the second coordinate is constant for $b=0$, grows in magnitude for $b>0$ if nonzero and decays for $b<0$. |
| `regression` · `descent` | Adjust the step size on a weighted quadratic. Predict which error component oscillates first. | For $J(w)=w^\top\operatorname{diag}(1,4)w/2$, the steep component multiplies by $1-4\eta$. Its magnitude stays constant at $\eta=1/2$. This is deterministic gradient descent. |

A useful optional connection after comparison is to put the same symmetric positive definite $C$ into $\dot v=-Cv$ and ask whether a high-variance direction decays quickly or slowly. Explain the sign and distinguish continuous flow from a discrete update.
