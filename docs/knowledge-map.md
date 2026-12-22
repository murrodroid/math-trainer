# What to learn for mathematical modelling

Choose a modelling decision first. Work through the maths needed to defend it, then use the same skill in a different setting. The course numbers at the end identify sources for authors. They say nothing about a learner’s background or what they remember.

## Where to start

| When you want to… | Learn these in order | Test yourself without the topic label |
| --- | --- | --- |
| Understand a prerequisite for the first time | List possible outcomes, negate a statement, exhibit a counterexample, then count paths in a graph. | Can two histories at the same position require different future decisions? |
| Tell whether a model can be fitted | Row reduction, rank and kernel, projection, weighted least squares and singular values. | Which additional measurement will distinguish two equally good fits? |
| Train a network by hand | Matrix shapes, chain rule, shared derivatives, gradient updates, then validation. | Which weight changes when one output target changes? How will you tell whether this helps on new data? |
| Turn evidence into a decision | Counts, conditional probability, expectation, variance, likelihood and error costs. | Can a model keep the same predictions while the best decision threshold moves? |
| Represent a signal | Sampling, frequency, filtering, local operators, embeddings and attention. | Which distinction was lost before the model ever saw the data? |
| Predict and control a system | Continuous motion, stability, discrete steps, state, conditional costs and learned values. | Would a better sensor change the optimal decision if it reported a step later? |

## How to use this map

[Home](http://127.0.0.1:8080/) groups the [mathematical reference](skill-index.md) by field, subject and skill. Practise a whole field, narrow the scope to one skill or follow a guided application. [Quizzes](http://127.0.0.1:8080/quizzes) offer shorter worked examples and checks across the broader topics. [Mixed sessions](http://127.0.0.1:8080/session) reserve applications for unprompted reasoning. The [coverage table](curriculum.md) and [quiz files](../study/) record what is playable. The [curriculum audit](curriculum-audit.md) explains the 46 additions following an independent review. The tables here also include suggested extensions and follow-ups. A single correct answer is limited evidence.

Each topic received a teaching review independent of the original authors. The priorities below reflect the mathematical dependencies, the kinds of mistakes a check can distinguish and how easily a skill transfers. Start with a concrete decision, work an example, then change one assumption. Use exact counts for discrete outcomes. For a proof, ask for a reason or a counterexample on paper before offering any alternatives.

- [Mathematical foundations](#mathematical-foundations) includes discrete maths from first principles, algebra and calculus.
- [Probability, modelling and evaluation](#probability-modelling-and-evaluation) connects uncertainty to fitting and testing models.
- [Signals, networks, control and reinforcement learning](#signals-networks-control-and-reinforcement-learning) connects data representations to decisions.
- [Reading and source limits](#reading-and-source-limits) identifies the material behind the examples.

**Author notes below include worked answers.** For spoiler-free practice, open the [quiz library](http://127.0.0.1:8080/quizzes).

## Mathematical foundations

Start with three short routes. A newcomer to discrete maths can list outcomes, state a guarantee and find a counterexample before using symbols. For fitting, teach elimination and rank before weighted regression. For dynamics, teach scalar growth and the chain rule before moving constraints. Each route should be optional.

### Core lessons and their exercises

| Topic | Judgement on the example and key | What the follow-up should test |
| --- | --- | --- |
| Counting paths and states | Keep the walk. List the four two-step histories first. Four moves give 16 histories, five endpoints, six returns and two legal returns with the wall. | The camera count is 60 with one wait and zero with two. Ask why. For rewards, make the learner exhibit two histories at the same position that force different predictions. |
| Rank and identifiability | Define rank as the number of independent constraints. Show two fits before naming their difference a kernel vector. Adding the baseline row raises rank from two to three. | The fixed predictions of 48 watts and 15 minutes each follow by combining observed rows. Ask for two fits that disagree on a changed row, then introduce conflicting data. |
| Linear maps | Move a unit vector through the shear and stretch before reversing sensitivities. The input gradient is $(2,1)^T$. The rectangular drill gives $(1,-8,9)^T$. | Give a square weight matrix. Require an off-diagonal perturbation that distinguishes two transposed gradients of identical shape. |
| Linear systems | Begin with scalar decay, then the phase experiment and signed mode coefficients. The spiral radius is 1 because rotation cancels from the derivative of squared radius. | Ask whether eventual decay prevents a temporary limit violation. Keep the separate check where the slow component vanishes. |
| Invariant sets | Start with the straight scanner path. The circle drift gives $\dot g=-4$, which proves immediate departure. A zero rate at one point leaves the question open. | Require a gap equation or uniqueness argument over an interval. For a bounded set, check endpoints, admissibility and continuation too. |

### Discrete maths and proof

Use the [01017 weekly plan, 2025](https://www2.imm.dtu.dk/courses/01017/2025/) for the week numbers. The [week 13 supplement](https://www2.imm.dtu.dk/courses/01017/2025/book/discrete_math_book.pdf#page=65) supplies chapter 6. These are proposed teaching steps.

| Topic | Teach first | Check under a change | Week |
| --- | --- | --- | --- |
| Logic and quantifiers | Build a truth table for a controller guarantee and negate it in words. | Swap “for every start” and “there exists a command”. Can one command serve everyone? | 1 |
| Proof strategies | Identify assumptions and conclusion. Compare a direct argument with its contrapositive. | Spot a converse error. Disprove a universal claim with one admissible witness or derive a contradiction. | 2 |
| Sets and functions | List subsets, ordered pairs and the image of a tiny sensor map. | Restrict the domain or codomain. Which outputs have zero, one or several preimages? | 2–3 |
| Divisibility and schedules | Find a greatest common divisor by prime factorisation and check it with Euclid’s algorithm. | Shift one clock. Test whether the offset difference is divisible by the gcd before solving simultaneous congruences. | 4–6 |
| Recursion and induction | Prove an interval survives every update using a base case and a step. | Change the step size. For recursively built trees, justify every constructor. For a two-step recurrence, check both seeds. | 6–7 |
| Counting rules | Add disjoint alternatives, multiply successive choices and explain repeated arrangements. | Switch from ordered assignments to subsets. Derive a binomial identity by splitting on one chosen slot. | 8–9 |
| Pigeonhole principle | Explain why six samples cannot all have different labels if only five labels exist. | Remove one sample and construct a collision-free assignment. | 8 |
| Inclusion–exclusion | Count observations flagged by either of two detectors. | Introduce a third flag. Explain why the triple overlap must be restored. | 10 |
| Relations and orders | Group histories by equal state. Order feature sets by inclusion. | Change the reward memory, then find two incomparable feature sets. | 11 |
| Graphs | Draw a transition graph and encode its adjacency matrix. | Reverse one edge. Recheck reachability and distinguish walks of fixed length from distinct endpoints. | 12 |
| Infinite sets | Enumerate finite strings by length. Explain how injections both ways imply equal cardinality. | Allow infinite binary streams and challenge any proposed enumeration with a diagonal argument. | 12 |
| Polynomial arithmetic | Divide with remainder and verify the identity by multiplication. | Use extended Euclid to exhibit a common factor as a polynomial combination. Track excluded inputs after cancellation. | 13 |

### Algebra, calculus and differential equations

Chapter and section references use [01001 Mathematics 1a, 2025](https://mat1a.compute.dtu.dk/_assets/mat1a_l%C3%A6rebog_v2025.pdf) and [01002 Mathematics 1b, 2026](https://01002.compute.dtu.dk/_assets/textbook_mat1b_en.pdf).

| Topic | First task and check in a new setting | Reading |
| --- | --- | --- |
| Complex numbers and roots | Predict a rotation and scale from polar form. Switch to a real polynomial and explain why nonreal roots pair up. | 1a chs. 4–5 |
| Systems and determinants | Reduce an augmented system. Separate inconsistent data from free parameters. For square maps, interpret a zero determinant as lost dimension. | 1a chs. 6–8 |
| Spaces and coordinates | Reconstruct a vector from an ordered basis. Change to a skew basis, then represent a polynomial by coordinates. | 1a chs. 9–11 |
| Eigenvectors and motion | Solve one scalar mode, then convert an oscillator to a first-order system. With a repeated root, check the eigenspace dimension. | 1a chs. 12–13 |
| Functions and continuity | Sketch a level set and mark the domain boundary. Test a claimed limit by approaching on two paths. Agreement alone is inconclusive. | 1b ch. 1, §§2.2, 3.1–3.2 |
| Gradients and Jacobians | Predict a directional change. Compose two maps and verify by a small displacement. At a kink, test differentiability again. | 1b §§3.3–3.8 |
| Taylor approximation | Compare linear and quadratic predictions. Halve the step and explain how a remainder bound depends on smoothness. | 1b ch. 4 |
| Optimisation | Classify a stationary point. Give a singular Hessian where higher orders matter, then constrain the domain and inspect the boundary. | 1b ch. 5 |
| Integration | Build mass from density times cell size. Switch to polar coordinates and explain the radius factor. Test constant density against known area. | 1b ch. 6 |
| Paths and flux | Compare scalar exposure with work along a path. Reverse orientation, test for a potential, then reverse a surface normal and predict the flux sign. | 1b ch. 7 |

### Advanced linear algebra

Use [01020 course scope](https://kurser.dtu.dk/course/01020) and [Treil, 2017](https://www.math.brown.edu/~treil/papers/LADW/LADW_2017-09-04.pdf). Prioritise projection and solving a fit before specialised matrix forms.

| Topic | First task and check in a new setting | Reading |
| --- | --- | --- |
| Dimension and rank | Extend a kernel basis to prove rank–nullity. Ask which new measurement would remove an ambiguity. | Treil ch. 2 §§5–8 |
| Norms and adjoints | Compare maximum stretch with Frobenius norm. Move to complex data and test the conjugate transpose in the inner product. | 1b §2.1, Treil ch. 5 §5, 01020 |
| Orthogonal projection | Use Gram–Schmidt and verify residual orthogonality. Change the metric and recompute the nearest point. | 1b §§2.3–2.6, 2.10 |
| Least squares | Build a Householder reflection and solve by QR. Lose a column direction and distinguish the minimum-norm pseudoinverse fit from other minimisers. | 01020, Treil ch. 5 §4, ch. 6 §4 |
| Spectral theorem | Prove unitary diagonalisation for a complex normal matrix. Drop normality and test whether an orthonormal eigenbasis survives. | Treil ch. 6 §§1–2 |
| Positive forms | Find a flat direction. For a positive definite matrix distinguish a triangular Cholesky factor from its positive square root. | 1b §2.9, Treil ch. 7 §§4–5, 01020 |
| Singular values and polar factors | Derive the SVD from the Gram matrix and recover the polar factors. Handle zero singular values separately. Test uniqueness of a low-rank reconstruction at a tied cutoff. | Treil ch. 6 §§3–4 |
| Matrix structure | Compare independent blocks in a direct sum with a separable transformation on a grid. Predict dimensions before computing a Kronecker product. | 01020 |
| Spectral bounds and forms | Bound eigenvalues with Gershgorin discs. For a defective matrix, compare a Schur triangular form with the Jordan chain needed for the motion. | 01020, Treil ch. 6 §1, ch. 9 §§3–5 |
| Fourier methods | Diagonalise a circular shift, check convolution and DFT scaling on an impulse, then compare an FFT result. Replace wraparound with zero padding. | 01020 |

## Probability, modelling and evaluation

**Start with a decision.** Ask what one row represents, what is known at prediction time and what a mistake costs. For a first encounter with probability, use counts, then fractions, then symbols. Build the route from conditioning to expected loss, a simple baseline and a fair test on new observations. Add covariance before weighted fitting and PCA, and local slopes before gradient updates. Keep the routes optional.

### Review of existing lessons and exercises

The section numbers below refer to Pitman’s *Probability*. Weeks refer to the 02451 teaching schedule.

| Topic | What to keep or change | Next check | Reading |
| --- | --- | --- | --- |
| Conditioning | Put the counts behind the change from $3/5$ to $6/7$ in a table. Show how both routes into the flagged group form the denominator. | The job prediction moves from 7 to 9 minutes under absolute error. Ask why the evidence stayed fixed. | §§1.4–1.5, 6.2 |
| Weighted regression | Tripling the standard deviation requires nine independent readings to match the original precision. Teach the variance of a mean first. | Perturb two reports separately by the same amount. Distinguish each residual’s weight from its effect on the fitted slope. | Pitman §6.4, 02451 week 5 |
| Decision costs | Keep the probability fixed and change one cost. Accept direct conditional loss and an equivalent justified cutoff. The scanner decisions tie at six minutes of recovery. | Give a list of possible booking counts in place of a probability. Verify that changing one count can reverse the preferred room. | [Elkan, §1](https://cseweb.ucsd.edu/~elkan/rescale.pdf), 02451 week 7 |
| Logistic regression | Keep the odds update to $3/5$. Connect the loss derivative $dL/dz=-3/4$ with respect to the logit $z$ to the observed label before multiplying by features. | Hold probabilities fixed and change error costs. Explain a changed classification with unchanged log loss. | Weeks 5, 7 |
| Projection and PCA | Derive the variance of 4 along the positive diagonal from the four sign pairs before introducing eigenvectors. Connect retained variance to orthogonal reconstruction. | Give a tied leading eigenvalue, then change units. Specify the metric and accept equivalent directions. | Week 3 |
| Gradient descent | Keep the equal-loss step of $1/2$ and the penalised loss of $0.925$. Separate crossing a minimum from moving farther away. | Switch from mean to sum while keeping a penalty fixed. Explain why one learning-rate adjustment need no longer match all updates. | Weeks 5, 8 |
| Backpropagation | The changed target gives $-2$ because the two paths have different slopes. First trace one path and label the saved values. | Replace a branch by a constant of equal current value. Explain the unchanged prediction and changed gradient. | Week 8 |

### Probability foundations

Section numbers refer to Jim Pitman, *Probability*, as used in the [02405 teaching plan](https://www2.imm.dtu.dk/courses/02405/). The [02405 course description](https://lifelonglearning.dtu.dk/en/compute/single-course/probability-theory/) also covers tail bounds, hazard rates, order statistics and radial distributions.

| Topic | Teach first | Change to test understanding | Reading |
| --- | --- | --- | --- |
| Sample spaces and events | Assign mass to individual outcomes before grouping labels. | Let two groups overlap. Recover the union by counting shared outcomes once. | §§1.1, 1.3 |
| Independence and sequences | Multiply successive conditional probabilities on a tree. | Compare disjoint positive-probability events with independent ones. | §§1.4–1.6 |
| Counts in a fixed sample | Check constant success probability and independent trials before choosing a binomial law. | Draw without replacement. Recover the hypergeometric probability of no successes by counting subsets. | §§2.1, 2.5 |
| Waiting for success | Count trials through the first success in a geometric model. | Wait for the third success. Identify the earliest stopping time under the negative binomial model. | §3.4 |
| Poisson counts and approximations | Match rate to exposure and check independent increments. | Compare exact binomial tails with Poisson and continuity-corrected normal approximations as the event becomes rare. | §§2.2, 2.4, 3.5 |
| Random variables and expectation | Build a distribution by grouping outcomes. Sum indicators to count expected failures. | Introduce dependence while preserving marginal rates. Predict which expectation stays fixed. | §§3.1–3.2 |
| Variance and sample means | Compare one reading’s spread with the standard error of an independent average. | Add shared noise. Identify the variance that survives averaging. | §§3.3, 6.4 |
| Bounds and limiting arguments | Use Markov for a nonnegative quantity and Chebyshev for deviation from a mean. | Compare a bound with a normal approximation. Explain what the law of large numbers and central limit theorem each establish. | §§2.2, 3.3 |
| Continuous observations | Compute interval area for a uniform density and standardise a normal observation. | Change units and track density height, interval probability and the cumulative distribution. | §§4.1, 4.5 |
| Waiting times and risk | Use an exponential rate in events per unit time. Relate survival to conditional failure rate. | Wait for several arrivals in a homogeneous Poisson process. Check whether the gamma waiting time is memoryless. | §§4.2–4.3 |
| Transformations and order | Map an event back through a function, including both branches of a square. | Derive the maximum’s distribution from independent draws. Replace them by copies. | §§4.4–4.6 |
| Joint and conditional laws | Sketch support, integrate a marginal and normalise a slice where its density is positive. | Change a rectangle to a triangle. Recompute the conditional mean and check the integration limits. | §§5.1–5.2, 6.1–6.3 |
| Functions of pairs | Find the support of a sum before integrating. | Switch to a ratio. Explain how values near a zero denominator affect possible outputs. | §5.4 |
| Gaussian geometry | For two independent standard normals, connect radius to Rayleigh and squared radius to chi-square. | Rescale one coordinate and identify the lost rotational symmetry. | §§5.3–5.4 |
| Dependence and prediction | Compare a uniform draw from $-1,0,1$ with its square. Check zero covariance despite dependence. | For a new jointly normal pair, explain how correlation changes the conditional mean and variance. | §§6.4–6.5 |

### Model building and evaluation

Weeks refer to the [02451 spring 2026 schedule](https://www2.imm.dtu.dk/courses/02451/). The [02451 course description](https://lifelonglearning.dtu.dk/en/compute/single-course/introduction-to-machine-learning/) gives the broader scope. The checks below are teaching proposals. Prioritise data preparation, validation and decision costs before adding more model families.

| Topic | Teach first | Change to test understanding | Reading |
| --- | --- | --- | --- |
| Problem framing | Choose the target, prediction time, unit of observation and baseline. | Move the decision earlier. Identify features now unavailable. | Week 1 |
| Summaries and features | Inspect a plot, missing values, units and categorical encodings. | Insert an extreme value. Compare mean, median and the plot. | Weeks 1–2 |
| Similarity and neighbours | Compute distances and use neighbours for a vote or local average. | Rescale an axis or add irrelevant features. Reconsider the metric and neighbourhood size. | Week 2 |
| Representation | Centre training data and use singular values to account for reconstruction loss. | Put the class signal in a low-variance coordinate. Compare compression and prediction goals. | Weeks 3, 12 |
| Likelihood and inference | Hold observations fixed and compare two parameter values under an explicit noise law. | Introduce a prior and compare likelihood and posterior rankings. | Weeks 4–5 |
| Naïve Bayes | Use independence given the class to multiply feature likelihoods, then weight by the class prior. | Duplicate a feature and explain when the model counts evidence twice. | Week 4 |
| Linear regression | Fit a line with an intercept and check residual orthogonality. | Duplicate a column. Separate uniqueness of fitted values from uniqueness of coefficients. | Week 5 |
| Multiclass prediction | Normalise competing class scores with softmax. | Shift every score equally, then add a competing class. Explain which probabilities change. | Week 5, course description |
| Decision trees | Compare split gains using child sizes and an appropriate classification or regression loss. | Grow another level. Compare training gain with held-out performance. | Week 6 |
| Validation and leakage | Learn preprocessing inside each training fold. Tune inside validation and reserve an untouched test set or outer folds. | Switch from independent rows to repeated devices or future observations. Redesign the split to match deployment. | Week 6 |
| Error and uncertainty | Compare paired losses on the same held-out units against a baseline. | Add repeated observations per unit. Identify the independent units for uncertainty estimates. | Week 7 |
| Classification costs | Fill a confusion table and compare precision, recall and expected cost. | Change the cost of a miss and recompute the threshold. Separately change prevalence and revisit calibration. | Week 7 |
| Ranking and calibration | Count correctly ordered positive–negative pairs for ROC AUC with half credit for ties. | Square every predicted probability. Check ranking, log loss and decisions separately. | Week 7 |
| Networks | Trace a forward pass and match the output and loss to the target. | Remove every nonlinear activation. Explain why stacked affine layers collapse to one affine map. | Week 8 |
| Regularisation and generalisation | Compare fits across repeated training samples under squared error. | Increase the penalty and measure changes in bias, variability and held-out error separately. | Weeks 5, 9 |
| Ensembles | Compare one predictor with an average of fitted predictors. | Make the members’ errors identical. Explain why averaging loses its variance benefit. | Week 9 |
| Clustering | Assign points and update a centroid using squared Euclidean distance. | Change initial centres, then compare single and complete linkage on a chain of points. | Week 10 |
| Mixtures and EM | Normalise prior-weighted component densities into responsibilities and update one mean. | Increase overlap and compare soft assignments with a hard partition. | Week 11 |
| Density and anomalies | Compare kernel density estimates at two bandwidths. | Introduce a small legitimate cluster. Decide how to validate an alert threshold. | Week 11, course description |
| Implementation and communication | Match a small calculation to a Python array operation and explain the result with units. | Change array orientation or aggregation. Locate the first divergent value and communicate its practical effect. | Course description |

## Signals, networks, control and reinforcement learning

### Core applications

All five lesson keys and the related practice calculations agree with independent checks. Only linear filters and online updates have scheduled transfer exercises among these five. The other three have guided practice.

| Topic | What to teach first and retain | What to test next | Source |
| --- | --- | --- | --- |
| Sampling and aliasing | Mark one cycle and the sample times. The 18 and 42 Hz cosines coincide at 60 samples/s. Of the choices, 96 Hz gives a margin for the whole band. | Ask why 84 Hz separates this pair yet loses a 42 Hz sine starting at zero. Keep the stripe exercise’s distinction between original pixels and stored samples. | 02462 lecture 4, slides 9, 17–18 |
| Linear filters | Expand one squared residual before introducing orthogonality. Increasing noise variance changes the best gain from $3/8$ to $1/4$. The microphone example explains a negative weight. | Remove a paired moment and ask what remains identifiable. Require a power budget to be compared in squared units. | 02471 lecture 3, E22 §2.3 |
| Online updates | Predict, observe and update using the old weights. The two successive weights are $0.1$ and $-0.2$. Keep the exercise that reverses the residual sign. | Change input energy with fixed initial error. Explain why a weight step can overshoot and why adding a stabiliser relaxes exact fractional correction. | 02471 lecture 4 |
| Backpropagation | Show one local slope before branching. The changed target gives gradient $-2$. In the drill, making a branch constant preserves the prediction but changes the gradient from 20 to 16. | Reuse a weight at two spatial locations. Require both signed contributions before an update. Check against a small perturbation away from activation corners. | Bishop & Bishop §§8.1–8.2 |
| Bellman backups | Draw what is known at each decision. Keep the drone’s changed optimum of 2 credits. The queue’s optimal cost falls from 4.5 to 3.25 when the terminal penalty drops. | Ask which actions can depend on a reading. The scanner’s best cost rises from 3 to 4 when observation comes too late. Then change the delay in a different setting. | Herlau §§5.1.4, 6.2 |

### Proposed practice for signals and representations

Prioritise the link from samples to spectra and from a shared weight to a convolutional network. Introduce dot products, shape checks and weighted averages before attention. The lecture numbers below refer to 02462. Bishop & Bishop refers to *Deep Learning — Foundations and Concepts*.

| Topic | First task | Change to test understanding | Source |
| --- | --- | --- | --- |
| Images and intensity | Count grey levels and use cumulative proportions to remap a tiny image. | Swap two pixels. The histogram survives while an edge may move. Repeat by colour channel. | Lecture 1, slides 15–24, 30–37 |
| Distance and similarity | Double the nonzero vector $(3,4)$. Its distance from the original is 5 and cosine similarity is 1. | Compare document counts after adding a common word. Ask when magnitude matters and how to handle an empty vector. | Lecture 1, slides 40–48 |
| Convolution and correlation | Apply $(-1,0,1)$ to $(1,4,2)$. The aligned dot product gives 1 and reversing the kernel gives $-1$. | Try a symmetric kernel. Ask why that test alone cannot reveal which convention a library uses. | Lecture 2, slides 13–25 |
| Channels, stride and pooling | Count two shared $3\times3$ RGB filters with one bias each, giving 56 parameters. | Change padding, stride or pooling. Recompute the output size and explain which parameter counts stay fixed. | Lecture 3, slides 5–18, Bishop & Bishop §10.2 |
| Generalisation | Compare training and validation losses across epochs before choosing a stopping point. | Split by camera instead of frame. Investigate distribution shift before attributing a gap to excess capacity. | Lecture 3, slides 27–30, Bishop & Bishop §9.3 |
| Harmonics and the discrete Fourier transform | Pair sine and cosine projections. For eight samples at 80 Hz, bins 2 and 6 represent $+20$ and $-20$ Hz. State the amplitude convention. | Delay a unit cosine at bin 2 by one sample. Its phase falls by $\pi/2$ and its amplitude stays fixed. | Lectures 4–5 |
| Filtering and downsampling | Predict the output of a two-sample average on constant and alternating inputs. | Decide what to suppress before halving the rate. Check a tone just above the new half-rate to expose incomplete suppression. | Lectures 4, 6 |
| Filtering with the Fourier transform | Compare direct filtering with multiplication of spectra using a short impulse near the record boundary. | Change circular to zero boundaries. Justify padding lengths $N,M$ to at least $N+M-1$ for linear convolution. | Lecture 6, slides 19–24 |
| Spectrograms | Locate a short tone in successive windows. | Bring two tones closer. Explain how a longer window trades timing precision for frequency resolution. | Lecture 6, slides 25–27 |
| Word counts and sequences | Reverse who acts on whom in a sentence. Compare unigram counts and ordered pairs. | Increase the context length. Explain how an unseen sequence can receive zero empirical probability. | Lecture 7, fastText lecture |
| Latent semantic analysis | Label rows and columns of a term–document matrix. Drop the smaller singular value from $\operatorname{diag}(3,1)$ and find squared reconstruction error 1. | Make the discarded term decisive for classification. Ask what low reconstruction error fails to guarantee. | Lecture 7, slides 18–26 |
| Word embeddings | Compare a [GloVe](https://aclanthology.org/D14-1162/) vocabulary lookup with the character fragments used by [fastText](https://aclanthology.org/Q17-1010/). | Try an unseen inflection, then a familiar word with a new meaning. Evaluate both on held-out examples from the new domain. | FastText lecture, slides 27–30 |
| Relative representations | Express a code by cosine similarities to two training anchors. Rotate codes and anchors together. | Duplicate an anchor and exhibit two distinct codes with identical similarities. Test a new encoder on held-out data. | Lecture 10, slides 24–34 |
| Attention | Check query and key widths. For scaled scores $(0,\ln 3)$ and scalar values $(2,6)$, row weights $(1/4,3/4)$ give output 5. | Mask the second key before normalising. Explain why the output becomes 2. Track output widths when concatenating heads. | Lecture 11, slides 41–49 |
| Transformer context | Mark the positions visible to each token in bidirectional encoding and causal decoding. | Swap two words, remove position information or reveal a future token. Explain which prediction could change and where leakage occurs. | Lecture 12, slides 23–46, Bishop & Bishop §12.3 |

### Proposed practice for control and reinforcement learning

Start with a two-step decision tree and conditional averages. Prioritise the distinction between planning with known probabilities and updating from one observed transition. Teach feedback and discrete stability before controller tuning. Sources follow the [02465 reading list](https://www2.compute.dtu.dk/courses/02465/#course-schedule), using Herlau’s *Sequential Decision-Making* (2025) and Sutton & Barto’s *Reinforcement Learning* (2nd ed.).

| Topic | First task | Change to test understanding | Source |
| --- | --- | --- | --- |
| State and horizon | Give two histories with the same remaining resources. Decide whether future actions, costs and transition probabilities agree. | Add a switching cost. Include the previous action in the state and explain why it matters. | Herlau §§5.1–5.2 |
| Open-loop and feedback control | Compare a fixed action sequence with a rule that uses the measured state. | Introduce a disturbance after the first command. Identify the first decision able to respond. | Herlau §§5.1.4, 10.3 |
| Discretisation and stability | For $\dot x=-2x$, one forward Euler step multiplies the state by $1-2h$. | At $h=1$ the sign alternates with no decay. Compare with $e^{-2h}$ and diagnose a numerical artefact. | Herlau §§11.2, 13.1 |
| PID control | Separate current, accumulated and changing error on a short trace. State the time step. | Add constant bias, then noisy measurements. Predict which term keeps growing and which amplifies rapid fluctuations. | Herlau ch. 14 |
| Linear-quadratic control | Minimise $(x+u)^2+ru^2$ for $r>0$. The best command is $-x/(1+r)$. | Increase the price of effort. Explain why a larger residual can now be optimal. | Herlau §16.1 |
| Linearisation and iterative control | Use a Jacobian to predict a small deviation from a nominal trajectory. | Increase the deviation. Compare predicted cost with a nonlinear rollout and decide when to linearise again. | Herlau §§17.1–17.2 |
| Bandits | With two actions and a unique best estimate, explore uniformly 20% of the time. The greedy action is chosen 90% of the time. | Change rewards over time. Compare a running mean with a constant gain and explain why sampling alternatives matters. | Sutton & Barto §§2.2–2.7 |
| Returns and policies | List states, actions, transitions and rewards. Distinguish the return along one path from a policy’s expected value. | Turn rewards into negative costs and change the discount. Check which comparisons reverse. | Sutton & Barto §§3.1–3.6 |
| Exact planning | Evaluate a fixed policy, then compare actions using its values. | Compare full evaluation before improving the policy with one sweep of optimality updates. Explain why intermediate values can differ. | Sutton & Barto §§4.1–4.4 |
| Monte Carlo and temporal differences | For rewards 2 and 4 followed by termination and discount $1/2$, the return is 4. With next value 2 the one-step target is 3. | Stop the recording after one reward. Identify what can still be estimated and distinguish a recording cutoff from termination. | Sutton & Barto §§5.1, 6.1 |
| Sarsa and Q-learning | With estimate 4, reward 2, discount 0.8 and gain 0.5, next sampled value 1 and maximum 5 give targets 2.8 and 6. | Updated estimates are 3.4 and 5. Make the transition terminal. Both targets become 2 and both estimates become 3. | Sutton & Barto §§6.4–6.5 |
| Multi-step returns | Sum two discounted rewards and add the value two steps ahead with factor $\gamma^2$. | End the episode after the first reward. Remove the unavailable reward and future value. | Sutton & Barto §§7.1–7.2 |
| Eligibility traces | Track two active features through a later reward. Decay the previous accumulating trace by $\gamma\lambda$ before adding current features. | Set $\lambda=0$ and identify which earlier features lose credit. | Sutton & Barto §§12.1–12.2 |
| Linear value estimates | Update weights along the current features while holding the target fixed. | Give a second state overlapping features. Predict its changed estimate despite receiving no new observation there. | Sutton & Barto §§9.3–9.4, 10.1 |
| Models and replay | Label a real transition, a stored transition and a simulated transition. | Change one transition probability. Decide which updates can be biased by stale data or a stale model. | Sutton & Barto §§8.1–8.3 and §16.5 |
| Deep Q-networks | Trace a replayed transition through a current prediction and a separate target network. | Change only the current weights. Identify which side of a standard fixed-target update changes and when the target refreshes. | Sutton & Barto §16.5, 02465 week 13 |

## Reading and source limits

The [DTU course catalogue](https://kurser.dtu.dk/print/courses) provides 2026–27 scope. Some individual course links open a sign-in screen. The teaching plans and editions below make the section references reproducible where possible. Different years can have different readings.

| Course | Material checked and what to take from it |
| --- | --- |
| [01001](https://kurser.dtu.dk/course/01001) | [Mathematics 1a teaching plan](https://mat1a.compute.dtu.dk/intro.html) and [Beelen, 2025](https://mat1a.compute.dtu.dk/_assets/mat1a_l%C3%A6rebog_v2025.pdf), chs. 4–13. Use elimination, coordinates and characteristic roots together. The older English notes put vector spaces through differential equations in chs. 9–12. |
| [01002](https://kurser.dtu.dk/course/01002) | Christensen and Lemvig, *Functions of Several Variables* (2024), §§2.9, 3.8, 5.2 for definiteness, Jacobians and optimisation. The archived text ends at ch. 5. Use the [2026 textbook](https://01002.compute.dtu.dk/_assets/textbook_mat1b_en.pdf#page=160), chs. 6–7, and the [teaching plan](https://mat1b.compute.dtu.dk/) for integrals and fields. |
| [01017](https://kurser.dtu.dk/course/01017) | [Autumn 2025 plan](https://www2.imm.dtu.dk/courses/01017/2025/), weeks 1–13. Treat this as a first introduction to proofs, counting and graphs. Rosen’s *Discrete Mathematics and Its Applications* is a syllabus pointer. Its full text was unavailable. The [linked supplement](https://www2.imm.dtu.dk/courses/01017/2025/book/discrete_math_book.pdf) is labelled 01019. Its ch. 1 offers additional counting examples, while 01017 assigns ch. 6. |
| [01020](https://kurser.dtu.dk/course/01020) | The public catalogue and Treil, [*Linear Algebra Done Wrong*, 2017](https://www.math.brown.edu/~treil/papers/LADW/LADW_2017-09-04.pdf), chs. 2, 5–7 and 9 support the matrix topics. The catalogue supplies the Fourier and Householder scope. No dedicated local course collection was found. |
| [02405](https://kurser.dtu.dk/course/02405) | [DTU’s probability plan](https://www2.imm.dtu.dk/courses/02405/) and Pitman, *Probability*, §§1.1–1.6, chs. 2–5 and §§6.1–6.5. Use the book’s parameter conventions, especially rates versus scales. |
| [02451](https://kurser.dtu.dk/course/02451) | [Spring 2026 schedule and FAQ](https://www2.imm.dtu.dk/courses/02451/), weeks 1–12. The local notes are Herlau, Schmidt and Mørup, *Introduction to Machine Learning and Data Mining*, 02450, spring 2023, v1.0, especially chs. 3, 5–6, 8–11 and 16–20. DTU identifies this as a predecessor. The current full teaching pack was unavailable. |
| [02462](https://kurser.dtu.dk/course/02462) | Lectures 1–3 on images and convolution, 4–6 on sampling and transforms, 7 and 9–12 on text, embeddings and attention. Use Bishop and Bishop, *Deep Learning — Foundations and Concepts*, chs. 8–10 and 12 for gradient calculation, learning curves and network structure. |
| [02465](https://kurser.dtu.dk/course/02465) | [Spring 2026 schedule](https://www2.compute.dtu.dk/courses/02465/#course-schedule), Herlau, *Sequential Decision-Making* (2025), chs. 5–6 and 10–17, and Sutton and Barto, *Reinforcement Learning* (2nd ed.), chs. 2–10, 12 and §16.5. Compare a planned conditional average with a sampled update. |

For a new skill, [check the source](sources.md), close it, then [write an original exercise](authoring.md) and verify the calculation independently. Retain the academic locator and the reasoning demand.
