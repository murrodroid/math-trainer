# Intuition audit of the remaining 117 skills

These are the skills outside the [first 27 sets](curriculum.md#expanded-intuition-practice). The audit covers the two verbal forms in the Intuition tab on revision `7eb6227`. Calculations, quizzes, mixed challenges and delayed checks have different purposes and are excluded.

The median skill produced 141 different question texts in the sample but asked for only two kinds of reasoning. We counted **232 decisions across the 117 skills**. Adding 2,108 questions brings the total to 2,340.

| Decisions before | Skills | New questions per skill | Decisions now per skill |
| ---: | --- | ---: | ---: |
| 1 | Gershgorin discs, ratios and shared noise | 19 | 20 |
| 2 | 113 skills | 18 | 20 |
| 3 | Confidence intervals for a mean | 17 | 20 |

## How to read the counts

**Texts** counts different prompt strings from seeds 0 through 255 in each form, pooled per skill. It measures visible variation in that sample. Seventy-five skills used one contrasting pair and one generator. The other 42 used two generators.

**Before** counts the decisions a learner had to justify. We read the prompts and solutions and grouped cases where the same argument works after replacing numbers, names or signs. We also grouped contrasting cases when checking the same condition explains both outcomes. For instance, knowing when a test result changes the prior is a different demand from reversing an implication about faults. Both lie within Bayes’ rule.

Three skills repeated one decision in both forms. A row disc reaching into the right half-plane cannot by itself establish the existence of an eigenvalue there. Avoiding a zero denominator still allows a divergent reciprocal mean. Matching gains cancel a common offset on subtraction. Each skill now rotates those versions together. For Gaussian error ellipses, the two questions about rotations belong together and the question about probability in a thin ring has its own place. The interval generator mixed two questions about different targets. Long-run coverage of the mean and variability of a future observation now rotate separately.

For example, the old least-squares regression generator produced 316 texts. They asked what forcing a line through the origin does to its slope, or whether the residual sum rules out an optimum. The expanded set also asks how noise in the input affects the fitted slope, why swapping input and response changes the fit and when a residual plot suggests curvature. Each needs a different explanation.

**Added** counts original prompts with their own explanations. Each new decision asks for a prediction, diagnosis, comparison or counterexample. **Now** counts the 20 reasoning tasks in one rotation. A generated case may look different on its next appearance. The [rotation](learning-design.md#skill-practice) treats it as the same task.

These are editorial judgements about what the prompt requires. Related decisions still use shared theory. The counts measure the practice available, and learner testing would be needed to measure improvement. The [author checks](../tests/test_intuition_coverage.py) pin the baseline sample and check every rotation against the catalogue. Open a skill below while [the app is running](../README.md#run-locally).

## Linear algebra

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Polynomial coordinates](http://127.0.0.1:8080/intuition?skill=polynomial-bases) | 114 | 2 | Triangular independence of polynomials | Uniqueness from distinct samples | 18 | 20 |
| [Linear maps and composition](http://127.0.0.1:8080/intuition?skill=linear-maps) | 209 | 2 | Test a map at the origin | Which transformations commute | 18 | 20 |
| [Gaussian elimination](http://127.0.0.1:8080/intuition?skill=elimination) | 13 | 2 | Parallel versus coincident constraints | Reversible row operations | 18 | 20 |
| [Rank and nullity](http://127.0.0.1:8080/intuition?skill=rank-nullity) | 166 | 2 | Dimensions can rule out injectivity | How many new readings remove ambiguity | 18 | 20 |
| [Determinants and volume](http://127.0.0.1:8080/intuition?skill=determinants) | 13 | 2 | Reflections and orientation | Volume under a column shear | 18 | 20 |
| [Direct sums and Kronecker products](http://127.0.0.1:8080/intuition?skill=block-products) | 114 | 2 | Stacking versus pairing coordinates | Invertibility of a tensor product | 18 | 20 |
| [Least squares](http://127.0.0.1:8080/intuition?skill=orthogonal-fit) | 13 | 2 | Training versus unseen error | Unique fits with redundant columns | 18 | 20 |
| [QR factorisation](http://127.0.0.1:8080/intuition?skill=qr) | 123 | 2 | Reconstruction versus orthonormality | Breakdown on dependent columns | 18 | 20 |
| [Eigenvalues and eigenvectors](http://127.0.0.1:8080/intuition?skill=eigenvectors) | 237 | 2 | Directions preserved by a diagonal map | Whether eigenvectors can be parallel | 18 | 20 |
| [Diagonalisation and powers](http://127.0.0.1:8080/intuition?skill=diagonalisation) | 74 | 2 | Defective repeated eigenvalue | Entrywise versus matrix powers | 18 | 20 |
| [Gershgorin discs](http://127.0.0.1:8080/intuition?skill=spectral-bounds) | 237 | 1 | What a row disc permits versus forces | — | 19 | 20 |
| [Adjoints and complex inner products](http://127.0.0.1:8080/intuition?skill=adjoints) | 114 | 2 | Conjugation in the adjoint | Recoverability after applying the adjoint | 18 | 20 |
| [Matrix norms and amplification](http://127.0.0.1:8080/intuition?skill=matrix-norms) | 114 | 2 | Frobenius versus largest stretch | Column alignment and amplification | 18 | 20 |
| [Cholesky factorisation](http://127.0.0.1:8080/intuition?skill=cholesky) | 237 | 2 | Positive diagonal convention | Null vectors obstruct a factor | 18 | 20 |
| [Singular value decomposition](http://127.0.0.1:8080/intuition?skill=svd) | 237 | 2 | Exact compression requires rank | Ties in best rank-one fits | 18 | 20 |

## Mathematical foundations

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Implication and truth tables](http://127.0.0.1:8080/intuition?skill=logic-tables) | 24 | 2 | Contrapositive along a chain | Repair an invalid converse | 18 | 20 |
| [Quantifiers and their order](http://127.0.0.1:8080/intuition?skill=quantifiers) | 24 | 2 | Who chooses a witness first | Negate alternating quantifiers | 18 | 20 |
| [Proof and counterexample](http://127.0.0.1:8080/intuition?skill=counterexamples) | 24 | 2 | Order lost by squaring | Repair cancellation at zero | 18 | 20 |
| [Induction and invariants](http://127.0.0.1:8080/intuition?skill=induction) | 14 | 2 | Which indices a step reaches | Parity under iteration | 18 | 20 |
| [Structural induction on trees](http://127.0.0.1:8080/intuition?skill=recursive-trees) | 131 | 2 | Conditions for doubling level sizes | Shared leaves versus paths | 18 | 20 |
| [Functions, images and inverse images](http://127.0.0.1:8080/intuition?skill=functions-and-sets) | 131 | 2 | Images under a noninjective function | Invertibility depends on the domain | 18 | 20 |
| [Equivalence and partial order](http://127.0.0.1:8080/intuition?skill=relations) | 14 | 2 | Tests for a partition | Antisymmetry after restricting a relation | 18 | 20 |
| [Countability and diagonal arguments](http://127.0.0.1:8080/intuition?skill=infinite-lists) | 24 | 2 | List periodic streams | Diagonalise beyond a fixed prefix | 18 | 20 |
| [Capacity and unavoidable repetition](http://127.0.0.1:8080/intuition?skill=pigeonhole) | 131 | 2 | Capacity forces a collision | A crowded box need not be a named box | 18 | 20 |
| [Double counting and binomial coefficients](http://127.0.0.1:8080/intuition?skill=counting-identities) | 258 | 2 | Complement bijection | Symmetry broken by a captain | 18 | 20 |
| [Inclusion and exclusion](http://127.0.0.1:8080/intuition?skill=overlap) | 131 | 2 | Forced intersection by size | Triple members in pair counts | 18 | 20 |
| [Adjacency matrices](http://127.0.0.1:8080/intuition?skill=adjacency) | 141 | 2 | Diagonal entries of a squared adjacency matrix | Transposition and edge direction | 18 | 20 |
| [Walk counts and reachability](http://127.0.0.1:8080/intuition?skill=graph-walks) | 24 | 2 | Walk parity | Whether endpoints identify paths | 18 | 20 |
| [Common divisors and common multiples](http://127.0.0.1:8080/intuition?skill=euclid) | 75 | 2 | Consecutive numbers are coprime | Divisibility through a coprime multiplier | 18 | 20 |
| [Periodicity and congruences](http://127.0.0.1:8080/intuition?skill=congruences) | 131 | 2 | Squaring representatives | When cancellation is valid | 18 | 20 |
| [Complex multiplication and roots](http://127.0.0.1:8080/intuition?skill=complex-roots) | 24 | 2 | Ambiguity from roots of unity | Root multiplicity at zero | 18 | 20 |
| [Polynomial division and remainders](http://127.0.0.1:8080/intuition?skill=polynomial-division) | 14 | 2 | Repeated roots and derivatives | Degree bound on a remainder | 18 | 20 |
| [Common polynomial factors](http://127.0.0.1:8080/intuition?skill=polynomial-gcd) | 131 | 2 | Common divisors survive linear combinations | Common factors versus constant scaling | 18 | 20 |

## Calculus

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Multivariable limits](http://127.0.0.1:8080/intuition?skill=limits) | 131 | 2 | Uniform control versus selected paths | Point value versus limit | 18 | 20 |
| [Derivatives and local change](http://127.0.0.1:8080/intuition?skill=derivative) | 30 | 2 | Smooth versus sharp minima | Supporting tangents and curvature | 18 | 20 |
| [Jacobians and the chain rule](http://127.0.0.1:8080/intuition?skill=chain-rule) | 131 | 2 | Zero sensitivity in a composition | Missing an indirect path | 18 | 20 |
| [Taylor remainders](http://127.0.0.1:8080/intuition?skill=taylor-error) | 14 | 2 | Insufficient local data for an error bound | Curvature and sign of error | 18 | 20 |
| [Contours and level sets](http://127.0.0.1:8080/intuition?skill=level-sets) | 24 | 2 | Connected branches of contours | Singular levels and missing tangents | 18 | 20 |
| [The Hessian and local curvature](http://127.0.0.1:8080/intuition?skill=curvature) | 131 | 2 | Stationarity before curvature | Feasible directions at a saddle | 18 | 20 |
| [Derivatives of shared weights](http://127.0.0.1:8080/intuition?skill=shared-gradients) | 160 | 2 | Sum versus mean gradients | Cancellation along shared paths | 18 | 20 |
| [Accumulation and integration](http://127.0.0.1:8080/intuition?skill=integral) | 161 | 2 | Signed versus geometric area | Constants in primitives | 18 | 20 |
| [Area and coordinate changes](http://127.0.0.1:8080/intuition?skill=change-of-variables) | 14 | 2 | Area counted more than once | Transformed limits of integration | 18 | 20 |
| [Potentials and path independence](http://127.0.0.1:8080/intuition?skill=potential-work) | 141 | 2 | Potentials differ by a constant | Circulation around a hole | 18 | 20 |

## Probability and statistics

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Sample spaces and events](http://127.0.0.1:8080/intuition?skill=outcome-mass) | 160 | 2 | Equally likely tickets versus outcomes | Mass conservation after splitting | 18 | 20 |
| [Sampling without replacement](http://127.0.0.1:8080/intuition?skill=finite-sampling) | 160 | 2 | How replacement affects the next draw | Complementary counts share variance | 18 | 20 |
| [Bayes’ rule](http://127.0.0.1:8080/intuition?skill=bayes) | 42 | 2 | Reverse a diagnostic implication | Equal likelihoods leave the prior unchanged | 18 | 20 |
| [Conditional means and loss](http://127.0.0.1:8080/intuition?skill=conditional-means) | 160 | 2 | Equal means can hide dependence | Optimality under squared loss | 18 | 20 |
| [Binomial and Poisson counts](http://127.0.0.1:8080/intuition?skill=count-models) | 173 | 2 | Dispersion rules out count models | Dependence in Poisson sums | 18 | 20 |
| [Waiting for successes](http://127.0.0.1:8080/intuition?skill=success-counts) | 160 | 2 | Replacement versus independent trials | Waiting laws under varying success rates | 18 | 20 |
| [Exponential and gamma waiting times](http://127.0.0.1:8080/intuition?skill=waiting-times) | 160 | 2 | First versus last arrival | Sequential stages and density near zero | 18 | 20 |
| [Survival and hazard rates](http://127.0.0.1:8080/intuition?skill=hazard) | 160 | 2 | Uniform failure versus constant hazard | Survival weights conditional risks | 18 | 20 |
| [Order statistics](http://127.0.0.1:8080/intuition?skill=order-statistics) | 141 | 2 | Median under changes in the upper tail | Monotone transformations of order | 18 | 20 |
| [Distributions under transformations](http://127.0.0.1:8080/intuition?skill=transformed-variables) | 160 | 2 | Clipping creates an atom | Density heights and change of scale | 18 | 20 |
| [Ratios and joint support](http://127.0.0.1:8080/intuition?skill=ratios) | 160 | 1 | A denominator near zero can break integrability | — | 19 | 20 |
| [Gaussian error ellipses](http://127.0.0.1:8080/intuition?skill=gaussian-radius) | 160 | 2 | Rotational invariance and unequal scales | Radial density versus joint density | 18 | 20 |
| [Means and variances of sums](http://127.0.0.1:8080/intuition?skill=sums-and-variation) | 160 | 2 | Covariance upper bound | Correlation of sum and difference | 18 | 20 |
| [Sampling distributions of means](http://127.0.0.1:8080/intuition?skill=averages-and-approximation) | 173 | 2 | Bias persists under averaging | Discrete point mass versus normal approximation | 18 | 20 |
| [Common errors and averaging](http://127.0.0.1:8080/intuition?skill=shared-noise) | 160 | 1 | Cancellation of shared noise by subtraction | — | 19 | 20 |
| [Distribution-free bounds](http://127.0.0.1:8080/intuition?skill=tail-bounds) | 17 | 2 | Nonnegativity in Markov’s inequality | Equality in Chebyshev’s bound | 18 | 20 |
| [Confidence intervals for a mean](http://127.0.0.1:8080/intuition?skill=intervals) | 42 | 3 | Long-run coverage of the mean | Predicting an individual observation · Duplicates cannot increase precision | 17 | 20 |
| [Conditioning a Gaussian pair](http://127.0.0.1:8080/intuition?skill=gaussian-conditioning) | 17 | 2 | Normal marginals versus joint normality | Residual uncertainty under conditioning | 18 | 20 |

## Optimisation

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Degenerate stationary points](http://127.0.0.1:8080/intuition?skill=flat-extrema) | 131 | 2 | Higher-order terms in a flat direction | Strictness along a valley | 18 | 20 |
| [Convexity and supporting lines](http://127.0.0.1:8080/intuition?skill=convexity) | 30 | 2 | Free directions in squared losses | Geometry of multiple minima | 18 | 20 |
| [Equality constraints](http://127.0.0.1:8080/intuition?skill=constraints) | 16 | 2 | Constraint regularity for multipliers | Stationarity versus minimisation | 18 | 20 |
| [Gradient descent](http://127.0.0.1:8080/intuition?skill=gradient-step) | 16 | 2 | Overshoot versus improvement | Compensating for summed losses | 18 | 20 |
| [Loss scaling and penalties](http://127.0.0.1:8080/intuition?skill=penalty-step) | 160 | 2 | Rescaling coefficients and penalties | Regulariser slope at the origin | 18 | 20 |

## Dynamics

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Forced scalar equations](http://127.0.0.1:8080/intuition?skill=ode-modes) | 258 | 2 | Stable initial subspace | Reversing time and stability | 18 | 20 |
| [Second-order oscillators](http://127.0.0.1:8080/intuition?skill=oscillators) | 131 | 2 | Damping precludes repetition | Resonance and forcing | 18 | 20 |
| [Quadratic control costs](http://127.0.0.1:8080/intuition?skill=control-effort) | 17 | 2 | Distribute quadratic effort | Adjust cost for a change of units | 18 | 20 |
| [Local models of nonlinear motion](http://127.0.0.1:8080/intuition?skill=local-linearisation) | 17 | 2 | Lost first-order sensitivity | No single tangent at a kink | 18 | 20 |

## Machine learning

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Prediction targets and baselines](http://127.0.0.1:8080/intuition?skill=prediction-time) | 160 | 2 | Incomplete follow-up | Majority versus cost-sensitive baseline | 18 | 20 |
| [Data quality and robust summaries](http://127.0.0.1:8080/intuition?skill=data-audit) | 160 | 2 | Duplicate rows change weights | Scaling a constant feature | 18 | 20 |
| [Feature axes and scaling](http://127.0.0.1:8080/intuition?skill=array-axes) | 173 | 2 | Row Gram matrix | Silent broadcasting errors | 18 | 20 |
| [Distances and neighbours](http://127.0.0.1:8080/intuition?skill=distance-and-features) | 17 | 2 | Cosine and scale | Changes in neighbour ordering | 18 | 20 |
| [Least-squares regression](http://127.0.0.1:8080/intuition?skill=line-fit) | 316 | 2 | Effect of forcing a zero intercept | Residual sum at an optimum | 18 | 20 |
| [Likelihood and log loss](http://127.0.0.1:8080/intuition?skill=likelihood-and-loss) | 30 | 2 | Zero likelihood | Absolute loss from Laplace noise | 18 | 20 |
| [Softmax and score differences](http://127.0.0.1:8080/intuition?skill=softmax) | 173 | 2 | Odds versus ranking | Limiting mass on tied logits | 18 | 20 |
| [Decision-tree splits](http://127.0.0.1:8080/intuition?skill=tree-splits) | 30 | 2 | Monotone recoding of thresholds | Interactions block a greedy split | 18 | 20 |
| [Validation and deployment](http://127.0.0.1:8080/intuition?skill=validation-design) | 30 | 2 | Fitting preprocessing inside folds | Selection bias in reported performance | 18 | 20 |
| [Validation and early stopping](http://127.0.0.1:8080/intuition?skill=learning-curves) | 173 | 2 | Choosing checkpoints on the test set | Online stopping and ties | 18 | 20 |
| [Paired prediction errors](http://127.0.0.1:8080/intuition?skill=paired-errors) | 160 | 2 | Win counts versus loss magnitudes | Within-pair covariance | 18 | 20 |
| [Ranking and calibration](http://127.0.0.1:8080/intuition?skill=ranking-and-calibration) | 316 | 2 | Class duplication and calibration | Rounding introduces ranking ties | 18 | 20 |
| [Ridge shrinkage and bias](http://127.0.0.1:8080/intuition?skill=regularisation) | 160 | 2 | Sharing a penalty across duplicate columns | Shifting responses with an intercept | 18 | 20 |
| [Ensemble averages](http://127.0.0.1:8080/intuition?skill=ensembles-and-variance) | 160 | 2 | Averaging does not remove common bias | Weighting unequal error variances | 18 | 20 |
| [Principal component analysis](http://127.0.0.1:8080/intuition?skill=pca) | 161 | 2 | Uniqueness of the leading line | Dependence on measurement units | 18 | 20 |
| [Clustering and linkage](http://127.0.0.1:8080/intuition?skill=cluster-starts) | 30 | 2 | Empty clusters after tied starts | Scaling the whole dataset | 18 | 20 |
| [Mixture membership probabilities](http://127.0.0.1:8080/intuition?skill=clusters-and-mixtures) | 316 | 2 | Permuting component labels | Indistinguishable components | 18 | 20 |
| [Gaussian mixture updates](http://127.0.0.1:8080/intuition?skill=mixture-update) | 30 | 2 | Empty responsibilities | Variance collapse | 18 | 20 |
| [Kernel density estimates](http://127.0.0.1:8080/intuition?skill=density-and-alerts) | 17 | 2 | Boundary leakage | Density thresholds under unit changes | 18 | 20 |
| [Network outputs and activations](http://127.0.0.1:8080/intuition?skill=network-output) | 173 | 2 | Multilabel output constraints | Derivative convention at a kink | 18 | 20 |
| [Weight sharing in convolutional layers](http://127.0.0.1:8080/intuition?skill=shared-kernels) | 160 | 2 | Equivariance of a shared filter | Accumulation of bias gradients | 18 | 20 |
| [Stride and spatial pooling](http://127.0.0.1:8080/intuition?skill=stride-and-pooling) | 160 | 2 | Shift alignment with pooling | Padding can dominate negative inputs | 18 | 20 |
| [Empirical transition probabilities](http://127.0.0.1:8080/intuition?skill=sequence-counts) | 173 | 2 | Memory length for prediction | Balance of directed transitions | 18 | 20 |
| [Word and subword vectors](http://127.0.0.1:8080/intuition?skill=word-representations) | 160 | 2 | Mean embeddings lose order | Different documents with identical averages | 18 | 20 |
| [Latent semantic analysis](http://127.0.0.1:8080/intuition?skill=latent-semantics) | 17 | 2 | Leading singular direction ties | Sign ambiguity in reconstruction | 18 | 20 |
| [Relative embeddings](http://127.0.0.1:8080/intuition?skill=relative-embeddings) | 17 | 2 | Sensitivity to anchor ordering | Cosine under anisotropic scaling | 18 | 20 |
| [Embedding transfer and coverage](http://127.0.0.1:8080/intuition?skill=embedding-transfer) | 173 | 2 | Type versus token coverage | Information lost in unknown tokens | 18 | 20 |
| [Masked softmax attention](http://127.0.0.1:8080/intuition?skill=attention-mask) | 173 | 2 | All keys masked | Zero values still consume attention | 18 | 20 |
| [Multi-head attention](http://127.0.0.1:8080/intuition?skill=attention-heads) | 160 | 2 | Compensating for head permutations | Equal attention versus equal outputs | 18 | 20 |
| [Sequence context and position](http://127.0.0.1:8080/intuition?skill=transformer-context) | 173 | 2 | Context crossing document boundaries | Leakage through residual paths | 18 | 20 |

## Signals and images

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [Fourier modes and circular shifts](http://127.0.0.1:8080/intuition?skill=fourier-modes) | 14 | 2 | Aliasing of sampled waves | Real-signal conjugate symmetry | 18 | 20 |
| [DFT frequencies and phase](http://127.0.0.1:8080/intuition?skill=fourier-bins) | 160 | 2 | Reality after editing one bin | Leakage for off-grid tones | 18 | 20 |
| [Time and frequency resolution](http://127.0.0.1:8080/intuition?skill=spectrograms) | 160 | 2 | Overlap from hop and frame length | Timing lost in magnitudes | 18 | 20 |
| [Circular and linear convolution](http://127.0.0.1:8080/intuition?skill=frequency-filtering) | 173 | 2 | Removing the zero bin | Invertibility of a circular sum | 18 | 20 |
| [Aliasing during downsampling](http://127.0.0.1:8080/intuition?skill=filter-before-decimating) | 17 | 2 | Sampling phase at the Nyquist boundary | Filtering before versus after decimation | 18 | 20 |
| [Intensity histograms and cumulative maps](http://127.0.0.1:8080/intuition?skill=image-histograms) | 316 | 2 | Averaging changes the distribution | Weighting histograms by population | 18 | 20 |
| [Kernel orientation](http://127.0.0.1:8080/intuition?skill=convolution-or-correlation) | 316 | 2 | Sign reversal of an edge detector | Converting stored kernel order | 18 | 20 |

## Sequential decisions

| Skill | Texts | Before | First decision | Other decisions | Added | Now |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| [State and planning horizon](http://127.0.0.1:8080/intuition?skill=state-and-horizon) | 173 | 2 | Deadline changes a feasible payoff | Remembering prior visits | 18 | 20 |
| [Returns and policy values](http://127.0.0.1:8080/intuition?skill=policy-returns) | 160 | 2 | Expected value versus shortfall | Per-step bonuses and episode length | 18 | 20 |
| [Bellman backups](http://127.0.0.1:8080/intuition?skill=bellman-step) | 42 | 2 | Information before a decision | Time remaining in the state | 18 | 20 |
| [Value iteration and policy iteration](http://127.0.0.1:8080/intuition?skill=value-and-policy-iteration) | 17 | 2 | Update order and propagation | Discount and convergence | 18 | 20 |
| [Exploration and greedy actions](http://127.0.0.1:8080/intuition?skill=exploring-actions) | 30 | 2 | Tie-breaking under exploration | Coverage with versus without replacement | 18 | 20 |
| [Sarsa and Q-learning](http://127.0.0.1:8080/intuition?skill=on-and-off-policy) | 173 | 2 | Tied actions in sampled and greedy targets | Missing next action in a log | 18 | 20 |
| [Multi-step targets](http://127.0.0.1:8080/intuition?skill=multistep-returns) | 160 | 2 | Attenuation of bootstrap error | Zero discount discards later rewards | 18 | 20 |
| [Accumulating eligibility traces](http://127.0.0.1:8080/intuition?skill=eligibility-traces) | 17 | 2 | Cancellation in signed traces | Long-run accumulation with retention | 18 | 20 |
| [Models and experience replay](http://127.0.0.1:8080/intuition?skill=model-replay) | 316 | 2 | Joint versus independent simulated outcomes | Missing action coverage | 18 | 20 |
| [Frozen targets in deep Q-learning](http://127.0.0.1:8080/intuition?skill=replay-targets) | 160 | 2 | True termination versus reset | Differentiating a moving target | 18 | 20 |
