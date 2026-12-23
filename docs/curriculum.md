# Playable curriculum

[Learn](http://127.0.0.1:8080/learn) groups 176 skills into 41 subjects in nine fields. The [reference index](skill-index.md) lists every skill, including discrete maths prerequisites. Each has four rotating forms of practice and one reserved application. Five interactive experiments cover span, projection, stretching, eigenvectors and quadratic forms across 20 linear algebra skills. The least-squares lesson also lets you move a fitted point and track squared error.

[Intuition](http://127.0.0.1:8080/intuition) and [Calculations](http://127.0.0.1:8080/calculations) each have two forms per skill. Intuition rotates 20 questions per skill, alternating explanations and challenges. Review questions add no new evidence.

Six [modelling decisions](http://127.0.0.1:8080/modelling) cover combining noisy measurements, evaluating a classifier across sites, a feedback controller, downsampling, counting paths and allocating a constrained resource. Each can expand into a calculation with an interpretation.

The following 16 guided application topics add a separate route through the material. Each has a lesson, a check with feedback, a concept scenario and a paper drill. The bank has **53 staged exercises**. Seven families fill all 35 scheduled slots, including the 14 drills and bridges you can repeat on demand. Nine more topics contribute 18 guided exercises.

The [quiz paths](#quiz-paths) cover additional skills. The [knowledge map](knowledge-map.md) includes source notes, teaching recommendations and possible extensions. Course numbers identify readings. Discrete maths is taught from the beginning as a prerequisite.

An **area** is where the problem arises. A **skill** is the maths used. A **family** groups problems that practise the same decision. A **mode** describes the main action. A **role** determines when an exercise appears.

## Signal processing guide

The [32-chapter reading order](skill-index.md#signal-processing) connects seven groups of ideas, from digitising a signal to nonlinear regression. Each chapter includes a worked example and a separate self-check. Nine include an interactive prediction. The 32 topics add 640 Intuition questions and 256 calculation types. Each calculation has eight sets of givens. The 32 delayed applications stay out of both tabs. Links to the [underlying maths](learning-design.md#skill-practice) remain available for prerequisite review.

The [signal processing audit](signal-learn-audit.md) maps gaps to additional explanations after each worked example. For instance, the K-SVD chapter shows how to recover the leading singular value from the change in reconstruction error.

## Learn coverage

The [chapter audit](learn-audit.md) links the additional explanations for each of the original 144 skills. It compares the lessons against 2,880 Intuition positions and 1,152 Calculations types. For instance, the chapter on attention heads now explains how the size of the score matrix determines memory use. The density chapter covers threshold decisions and false alarms.

## Calculation variety

The [skill-by-skill audit](calculation-audit.md) covers the 144 skills outside the signal guide. Each now has eight calculation types. The original 285 demands and 867 additions give 1,152 types across these skills. The 9,216 numerical examples include eight sets of givens per type. Related topics sometimes use the same mathematics.

## Expanded Intuition practice

The [audit of the other 117 skills](intuition-audit.md) groups number changes and paired examples by what the learner must explain. It lists each skill’s original decisions and the additions. These sets contain 2,340 reasoning tasks across nine fields. The original generators still provide examples when their turn comes around.

The first 27 sets below contain 540 fixed questions. Each skill keeps its four original scenarios and adds eight prompts about predictions or explanations and eight about contrasts or counterexamples. The original pairs in these sets still rotate as individual questions. Both expansions use the principles in the linked [reference chapters](skill-index.md), which give the readings for each topic. The [rotation rules](learning-design.md#skill-practice) keep them separate from reserved checks.

| Area | Skills with expanded sets |
| --- | --- |
| Vectors and geometry | Vectors and length, span and independence, change of basis, orthogonality and projection, weighted least squares, minimum norm and the pseudoinverse |
| Matrices | Spectral theorem, Householder reflections, normal matrices, positive definite quadratic forms, polar decomposition, gradients through a matrix |
| Calculus and probability | Scalar and vector line integrals, conditional probability and independence, rare-event approximations, normal scores and quantiles, convolution and support, best linear prediction |
| Dynamics and control | Repeated modes and Jordan chains, sampled feedback and stability, proportional, integral and derivative action |
| Classification and signals | Naïve Bayes, unequal decision costs, Fourier amplitude and normalisation, image distance and illumination |
| Reinforcement learning | Monte Carlo and temporal differences, linear value approximation |

## Areas and skills

| Area ID | Application | Questions to practise |
| --- | --- | --- |
| `machine-learning` | Machine Learning | What objective matches the data? How should a model generalise? What information is lost by compressing a representation? |
| `mlsp` | Machine Learning for Signal Processing | Which signal is observed, which is desired and what can be learned from the available statistics or samples? |
| `dynamical-systems` | Dynamical Systems | Which trajectories matter? What determines their stability? When does a local argument apply? |

The scheduled bank includes 15 Machine Learning exercises, 10 in signal processing and 10 in dynamical systems. Give each exercise one primary area for session selection and one or more skill tags from `linear-algebra`, `matrix-calculus`, `probability`, `optimisation`, `dynamics`, `reasoning` and `discrete-maths`. A shared tag can connect several areas. For instance, a covariance matrix can describe the cost of a prediction error, the spread in a projected direction or the curvature of a quadratic loss.

Use one primary mode from `model`, `derive`, `calculate`, `prove` and `explore`. Method selection is a stage across modes. Selecting a mode or area should never identify the intended answer.

## Five exercises per family

| Role | Time | Purpose | Stages |
| --- | --- | --- | --- |
| `case` | 5 min | Choose a method from an application with no method label | All four |
| `drill` | 2 min | Practise a mathematical operation in isolation | Work, meaning |
| `bridge` | 3 min | Explain a distinction or repair a missing intuition with guidance | Work, meaning |
| `contrast` | 5 min | Change one decisive condition so a previous move needs revisiting | All four |
| `transfer` | 5 min | Recognise the same decision in an unfamiliar setting without prompts naming the method | All four |

The [review rules](learning-design.md#review-and-session-selection) reserve the last two challenges for later sessions. Drills and bridges may name methods and are also available as guided drills and scenarios from application topics. For a bridge, the work can be an argument about why a method fits. Keep the answer to the later transfer hidden.

## The 35 scheduled slots

Each row specifies five distinct original problems. These are author notes, never learner-facing titles.

| Family and area | Case | Drill | Bridge | Contrast | Transfer |
| --- | --- | --- | --- | --- | --- |
| `filter-fit` · MLSP | [Fit a fixed sensor predictor from moments](examples/filter-fit.md) | Build a two-tap correlation matrix with the right lags | Explain why a coefficient can be negative when its input is uncorrelated with the target | Replace population moments with a finite paired recording. State which quantities must be estimated | Decide whether an equaliser can meet a distortion budget from summary statistics |
| `online-update` · MLSP | Track a drifting calibration with one observation, a fixed gain and linear work per sample | Compute one residual and update with a stated sign convention | Predict the effect of scaling input amplitude on a weight update | Require the correction to account for varying input energy | Choose and justify an update for a changing mechanical load with limited memory |
| `linear-flow` · Dynamical Systems | Decide which initial offsets settle in a two-dimensional linear flow | Resolve an initial state along two eigenvectors | Predict a phase portrait from two real eigenvalues | Replace a decaying mode by a growing one. Reassess the set of safe initial states | Infer the long-run direction of a coupled thermal perturbation |
| `invariance` · Dynamical Systems | Test whether a proposed curve can contain a trajectory | Differentiate a graph along a vector field | Explain tangency versus a vanishing component | Construct a counterexample after changing one component of the field | Prove or disprove preservation of a constraint in a two-species model |
| `regression` · Machine Learning | Fit a linear model when measurements have unequal known variances | Differentiate a quadratic loss with fixed symmetric weights | Predict overshoot on a weighted loss | Replace unequal independent errors by correlated noise | Decide how to combine sensor readings in a new regression design and justify the loss |
| `projection` · Machine Learning | Compress centred embeddings to one coordinate while retaining maximum variance | Compute the variance along a unit vector | Predict the effect of rotating the direction on a two-dimensional cloud | Introduce unequal feature units and state which metric matters | Find a one-dimensional representation for a new feature space under a length constraint |
| `risk-decision` · Machine Learning | Act on a scan when a mistake has unequal consequences | Find a cutoff for merging records | Compare accuracy with time saved | Change one recovery cost at fixed probability and check the tie | Choose a room using a list of possible booking counts |

The seven families cover all five modes. Invariance asks for a proof or counterexample. The solution criteria allow both a gap equation and a construction using uniqueness.

## Experiments embedded in the bank

These count toward the 35. Each uses `explore` mode and the meaning stage of a bridge. Start with a prediction. Reveal a numerical readout and a visual. Ask for the condition that changed the outcome.

| Bridge and lab ID | Interaction | Mathematical check |
| --- | --- | --- |
| `projection` · `covariance` | Rotate a unit projection over a centred cloud with covariance $C$. Change the sign of the off-diagonal entries. | For $C=\begin{pmatrix}2&c\\c&2\end{pmatrix}$ and $-1.5\le c\le1.5$, the two diagonal unit directions have variances $2+c$ and $2-c$. They tie at zero. |
| `linear-flow` · `phase` | Change one real eigenvalue. Compare trajectories starting on and off an eigendirection. | With $A=\operatorname{diag}(-1,b)$ the second coordinate is constant for $b=0$, grows in magnitude for $b>0$ if nonzero and decays for $b<0$. |
| `regression` · `descent` | Adjust the step size on a weighted quadratic. Predict which error component oscillates first. | For $J(w)=w^\top\operatorname{diag}(1,4)w/2$, the steep component multiplies by $1-4\eta$. Its magnitude stays constant at $\eta=1/2$. This is deterministic gradient descent. |

A useful optional connection after comparison is to put the same symmetric positive definite $C$ into $\dot v=-Cv$ and ask whether a high-variance direction decays quickly or slowly. Explain the sign and distinguish continuous flow from a discrete update.

## Additional guided topics

These pairs are available from Home without scheduling a case or consuming an unseen transfer. Links in this document use the default local port.

| Topic and lesson | Guided scenario | Guided drill |
| --- | --- | --- |
| [Backpropagation](http://127.0.0.1:8080/learn/backpropagation) | Combine signals from two outputs | Differentiate through a shared hidden unit |
| [Gradient descent](http://127.0.0.1:8080/learn/gradient-descent) | Switch from mean loss to summed loss | Update a weight and recompute the loss |
| [Linear maps](http://127.0.0.1:8080/learn/linear-maps) | Choose a gradient for a batch of vectors | Pass a sensitivity through a matrix |
| [Logistic regression](http://127.0.0.1:8080/learn/logistic-regression) | Compare two equally accurate classifiers | Calculate log loss and its derivative |
| [Rank & identifiability](http://127.0.0.1:8080/learn/rank) | Separate the effects of two motors | Predict with dependent features |
| [Counting paths & states](http://127.0.0.1:8080/learn/counting) | Decide when histories can share a state | Count commands that reach a target |
| [Conditional probability](http://127.0.0.1:8080/learn/conditioning) | Interpret a factory alarm | Predict a job’s duration after a flag |
| [Sampling & aliasing](http://127.0.0.1:8080/learn/sampling) | Recognise false stripes in an image | Find a lower frequency with identical samples |
| [Bellman backups](http://127.0.0.1:8080/learn/bellman) | Decide whether to buy a reading | Plan two cycles with an uncertain backlog |

Five lessons add a demonstration after the learner answers. Trace two gradient contributions in backpropagation, vary the allowed length of a walk, change the prevalence behind a flag, vary the sampling rate, or compare the costs of two actions in a Bellman backup. Together with the three prediction experiments these make eight interactive activities.

## Quiz paths

The [quiz library](http://127.0.0.1:8080/quizzes) offers 126 quizzes with 378 questions. Each quiz has a worked example, two reasoning questions with a choice of answers and a checked calculation. The paths below list the current quizzes in suggested order. Graph walks lead into state and horizon as a step from counting to decision-making. See the [gap audit](curriculum-audit.md) for what the last 46 additions cover.

### Discrete maths and proof

- [Which rows break a guarantee?](http://127.0.0.1:8080/quizzes/logic-tables)
- [Who needs a guarantee?](http://127.0.0.1:8080/quizzes/quantifiers)
- [Test a claim with a counterexample](http://127.0.0.1:8080/quizzes/counterexamples)
- [Can every record be recovered?](http://127.0.0.1:8080/quizzes/functions-and-sets)
- [When do two infinite sets have the same size?](http://127.0.0.1:8080/quizzes/infinite-lists)
- [Prove an update keeps working](http://127.0.0.1:8080/quizzes/induction)
- [Prove a count for every tree](http://127.0.0.1:8080/quizzes/recursive-trees)
- [Groups and partial orders](http://127.0.0.1:8080/quizzes/relations)

### Discrete maths and counting

- [When must a state repeat?](http://127.0.0.1:8080/quizzes/pigeonhole)
- [Count subsets by splitting on a label](http://127.0.0.1:8080/quizzes/counting-identities)
- [Count selections without duplicates](http://127.0.0.1:8080/quizzes/overlap)
- [Read a directed graph from a matrix](http://127.0.0.1:8080/quizzes/adjacency)
- [Walks and reachable endpoints](http://127.0.0.1:8080/quizzes/graph-walks)

### Divisibility and polynomials

- [Find a common interval by taking remainders](http://127.0.0.1:8080/quizzes/euclid)
- [When do two schedules meet?](http://127.0.0.1:8080/quizzes/congruences)
- [Divide a polynomial and track missing inputs](http://127.0.0.1:8080/quizzes/polynomial-division)
- [Write a common polynomial factor as a combination](http://127.0.0.1:8080/quizzes/polynomial-gcd)

### Linear algebra and fitting

- [Independent equations and the kernel](http://127.0.0.1:8080/quizzes/elimination)
- [Read area and orientation from a determinant](http://127.0.0.1:8080/quizzes/determinants)
- [Why do rank and nullity add up?](http://127.0.0.1:8080/quizzes/rank-nullity)
- [Coordinates in a new basis](http://127.0.0.1:8080/quizzes/basis-change)
- [Find coordinates of a polynomial](http://127.0.0.1:8080/quizzes/polynomial-bases)
- [Project data and solve by QR](http://127.0.0.1:8080/quizzes/orthogonal-fit)
- [How does reweighting change a projection?](http://127.0.0.1:8080/quizzes/metric-fit)
- [Choose the shortest least-squares fit](http://127.0.0.1:8080/quizzes/minimum-norm)
- [Singular values and lost information](http://127.0.0.1:8080/quizzes/svd)

### Linear algebra and matrix structure

- [Measure the worst amplification](http://127.0.0.1:8080/quizzes/matrix-norms)
- [Pass a sensitivity through a complex map](http://127.0.0.1:8080/quizzes/adjoints)
- [Use a reflector to clear a column](http://127.0.0.1:8080/quizzes/matrix-structure)
- [When do eigenvectors give perpendicular axes?](http://127.0.0.1:8080/quizzes/spectrum)
- [When does a complex matrix have an orthonormal eigenbasis?](http://127.0.0.1:8080/quizzes/normal-matrices)
- [Bound eigenvalues with Gershgorin discs](http://127.0.0.1:8080/quizzes/spectral-bounds)
- [Which factor reconstructs a positive definite matrix?](http://127.0.0.1:8080/quizzes/cholesky)
- [Separate stretch from rotation or reflection](http://127.0.0.1:8080/quizzes/polar-factors)
- [Combine separate channels or two grid directions](http://127.0.0.1:8080/quizzes/block-products)

### Calculus and optimisation

- [When do directional limits miss a discontinuity?](http://127.0.0.1:8080/quizzes/limits)
- [Which parts of a contour are allowed?](http://127.0.0.1:8080/quizzes/level-sets)
- [Pass a change through a model](http://127.0.0.1:8080/quizzes/chain-rule)
- [Backpropagation with a shared weight](http://127.0.0.1:8080/quizzes/shared-gradients)
- [How accurate is a quadratic prediction?](http://127.0.0.1:8080/quizzes/taylor-error)
- [Predict a loss and test a minimum](http://127.0.0.1:8080/quizzes/curvature)
- [Classify a stationary point with a flat direction](http://127.0.0.1:8080/quizzes/flat-extrema)
- [Switch from mean loss to sum with a fixed penalty](http://127.0.0.1:8080/quizzes/penalty-step)

### Integration and vector fields

- [Integrate in a better coordinate system](http://127.0.0.1:8080/quizzes/change-of-variables)
- [Work, exposure and direction](http://127.0.0.1:8080/quizzes/fields)
- [When do endpoints determine work?](http://127.0.0.1:8080/quizzes/potential-work)

### Differential equations and control

- [Decay, forcing and temporary growth](http://127.0.0.1:8080/quizzes/ode-modes)
- [Turn a spring equation into a state model](http://127.0.0.1:8080/quizzes/oscillators)
- [Predict motion with one missing eigenvector](http://127.0.0.1:8080/quizzes/jordan-chains)
- [Check a controller’s time step](http://127.0.0.1:8080/quizzes/sampled-feedback)
- [Read the three terms of a PID controller](http://127.0.0.1:8080/quizzes/pid-control)
- [Balance tracking error and effort in LQR](http://127.0.0.1:8080/quizzes/control-effort)
- [Check a local model against nonlinear motion](http://127.0.0.1:8080/quizzes/local-linearisation)

### Probability and counting

- [From individual outcomes to events](http://127.0.0.1:8080/quizzes/outcome-mass)
- [What changes after a flag?](http://127.0.0.1:8080/quizzes/event-dependence)
- [Sampling a finite batch](http://127.0.0.1:8080/quizzes/finite-sampling)
- [Fixed trials or elapsed time?](http://127.0.0.1:8080/quizzes/count-models)
- [Wait for the third success](http://127.0.0.1:8080/quizzes/success-counts)
- [Compare approximations for rare counts](http://127.0.0.1:8080/quizzes/rare-counts)
- [Waiting for the next arrival](http://127.0.0.1:8080/quizzes/waiting-times)
- [Failure rates among survivors](http://127.0.0.1:8080/quizzes/hazard)
- [When is the second result ready?](http://127.0.0.1:8080/quizzes/order-statistics)

### Distributions and transformations

- [Standardise an individual reading](http://127.0.0.1:8080/quizzes/normal-scores)
- [Track events through a transformation](http://127.0.0.1:8080/quizzes/transformed-variables)
- [The density of a total delay](http://127.0.0.1:8080/quizzes/sums-of-variables)
- [What values can a ratio reach?](http://127.0.0.1:8080/quizzes/ratios)
- [Circular and elliptical Gaussian errors](http://127.0.0.1:8080/quizzes/gaussian-radius)

### Expectations and uncertainty

- [Read a slice of a joint density](http://127.0.0.1:8080/quizzes/conditional-means)
- [Add means and track shared noise](http://127.0.0.1:8080/quizzes/sums-and-variation)
- [How precise is an average?](http://127.0.0.1:8080/quizzes/averages-and-approximation)
- [Which noise survives averaging?](http://127.0.0.1:8080/quizzes/shared-noise)
- [A guarantee for the mean](http://127.0.0.1:8080/quizzes/tail-bounds)
- [When sensors move together](http://127.0.0.1:8080/quizzes/covariance-and-prediction)
- [Predict from a correlated Gaussian reading](http://127.0.0.1:8080/quizzes/gaussian-conditioning)

### Machine learning and data preparation

- [Define the prediction before fitting](http://127.0.0.1:8080/quizzes/prediction-time)
- [Inspect missing values, outliers and units](http://127.0.0.1:8080/quizzes/data-audit)
- [Centre a feature table along the right axis](http://127.0.0.1:8080/quizzes/array-axes)
- [Fit a slope and an intercept](http://127.0.0.1:8080/quizzes/line-fit)
- [Choose a loss from the data model](http://127.0.0.1:8080/quizzes/likelihood-and-loss)
- [When can you multiply the evidence?](http://127.0.0.1:8080/quizzes/naive-bayes)
- [How one score affects every class](http://127.0.0.1:8080/quizzes/softmax)
- [Choose a network output and trace a prediction](http://127.0.0.1:8080/quizzes/network-output)

### Machine learning and evaluation

- [Test on the right observations](http://127.0.0.1:8080/quizzes/validation-design)
- [Choose a training epoch for new cameras](http://127.0.0.1:8080/quizzes/learning-curves)
- [How uncertain is the change in loss?](http://127.0.0.1:8080/quizzes/paired-errors)
- [Choose an alert threshold](http://127.0.0.1:8080/quizzes/decision-costs)
- [Can a good ranking give poor probabilities?](http://127.0.0.1:8080/quizzes/ranking-and-calibration)
- [Which neighbours count?](http://127.0.0.1:8080/quizzes/distance-and-features)
- [What does a tree split gain?](http://127.0.0.1:8080/quizzes/tree-splits)
- [When does shrinkage improve prediction?](http://127.0.0.1:8080/quizzes/regularisation)
- [When averaging models helps](http://127.0.0.1:8080/quizzes/ensembles-and-variance)

### Unsupervised learning

- [Change the starting centres or the linkage](http://127.0.0.1:8080/quizzes/cluster-starts)
- [Hard clusters and soft assignments](http://127.0.0.1:8080/quizzes/clusters-and-mixtures)
- [Update a Gaussian mixture mean](http://127.0.0.1:8080/quizzes/mixture-update)
- [From local density to anomaly alerts](http://127.0.0.1:8080/quizzes/density-and-alerts)

### Signals and sampling

- [Rotations and complex roots](http://127.0.0.1:8080/quizzes/complex-roots)
- [Fourier modes and circular shifts](http://127.0.0.1:8080/quizzes/fourier-modes)
- [Read a spectrum and its phase](http://127.0.0.1:8080/quizzes/fourier-bins)
- [Recover a tone’s amplitude from FFT bins](http://127.0.0.1:8080/quizzes/fft-scaling)
- [Keep Fourier filtering from wrapping around](http://127.0.0.1:8080/quizzes/frequency-filtering)
- [Filter before reducing the sample rate](http://127.0.0.1:8080/quizzes/filter-before-decimating)
- [Locate a burst in a spectrogram](http://127.0.0.1:8080/quizzes/spectrograms)

### Image processing

- [Remap grey levels with a histogram](http://127.0.0.1:8080/quizzes/image-histograms)
- [Compare images under changing light](http://127.0.0.1:8080/quizzes/image-distance)
- [Which way does the filter face?](http://127.0.0.1:8080/quizzes/convolution-or-correlation)
- [Count parameters in a CNN](http://127.0.0.1:8080/quizzes/shared-kernels)
- [Stride, pooling and the location of a feature](http://127.0.0.1:8080/quizzes/stride-and-pooling)

### Text representations and attention

- [Predict the next token from a log](http://127.0.0.1:8080/quizzes/sequence-counts)
- [How much context does a vector keep?](http://127.0.0.1:8080/quizzes/word-representations)
- [Latent semantic analysis and lost labels](http://127.0.0.1:8080/quizzes/latent-semantics)
- [Compare embeddings through shared anchors](http://127.0.0.1:8080/quizzes/relative-embeddings)
- [Test embeddings on new words and meanings](http://127.0.0.1:8080/quizzes/embedding-transfer)
- [Calculate one row of attention](http://127.0.0.1:8080/quizzes/attention-mask)
- [Track scores and widths across attention heads](http://127.0.0.1:8080/quizzes/attention-heads)
- [Which tokens can a transformer read?](http://127.0.0.1:8080/quizzes/transformer-context)

### Planning and reinforcement learning

- [Build a Markov state](http://127.0.0.1:8080/quizzes/state-and-horizon)
- [From one trajectory to a policy’s value](http://127.0.0.1:8080/quizzes/policy-returns)
- [Evaluate a policy or improve it?](http://127.0.0.1:8080/quizzes/value-and-policy-iteration)
- [Exploration in a bandit problem](http://127.0.0.1:8080/quizzes/exploring-actions)
- [Learn before a trajectory ends](http://127.0.0.1:8080/quizzes/returns-and-bootstraps)
- [Sarsa and Q-learning](http://127.0.0.1:8080/quizzes/on-and-off-policy)
- [Choose where a multi-step return stops](http://127.0.0.1:8080/quizzes/multistep-returns)
- [Linear value approximation](http://127.0.0.1:8080/quizzes/shared-features)
- [Give earlier features credit with eligibility traces](http://127.0.0.1:8080/quizzes/eligibility-traces)
- [Where did this transition come from?](http://127.0.0.1:8080/quizzes/model-replay)
- [Trace a replayed transition through a DQN](http://127.0.0.1:8080/quizzes/replay-targets)
