# Calculation variety audit

The 144 skills outside the signal processing guide originally covered 285 calculation types.
The expansion adds 867, for 1152 in total. Each now rotates through eight types.

We compared both original calculation generators per skill. A different unknown counts
when it requires a different step, such as solving backwards for a missing input. Changes of
numbers, wording or setting alone count together. The classifications are editorial judgements.
Totals count types within each skill. Related skills can share mathematics.
For example, the two block-product questions use the same dimension rule,
even though one divides where the other multiplies.
Text counts sample seeds 0 through 127 for each original form.

The [rotation](learning-design.md#skill-practice) keeps eight numerical examples per type.
The [coverage tests](../tests/test_calculation_variety.py) compare this table with the live bank.

| Skill | Original texts sampled | First demand | Second demand | Before | Added | Now |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| [vectors](http://127.0.0.1:8080/calculations?skill=vectors) | 240 | Squared net displacement | Recover a component from a dot product | 2 | 6 | 8 |
| [span](http://127.0.0.1:8080/calculations?skill=span) | 204 | Complete a vector in a plane | Enforce dependence of two directions | 2 | 6 | 8 |
| [basis-change](http://127.0.0.1:8080/calculations?skill=basis-change) | 240 | Extract a coordinate | Recover a basis entry from coordinates | 2 | 6 | 8 |
| [polynomial-bases](http://127.0.0.1:8080/calculations?skill=polynomial-bases) | 240 | Match a shifted linear coefficient | Recover a shift from a monomial coefficient | 2 | 6 | 8 |
| [linear-maps](http://127.0.0.1:8080/calculations?skill=linear-maps) | 240 | Apply images of standard basis vectors | Isolate a coordinate response from two probes | 2 | 6 | 8 |
| [elimination](http://127.0.0.1:8080/calculations?skill=elimination) | 240 | Solve by row reduction | Test consistency of dependent rows | 2 | 6 | 8 |
| [rank-nullity](http://127.0.0.1:8080/calculations?skill=rank-nullity) | 207 | Count free directions | Infer shape from both nullities | 2 | 6 | 8 |
| [determinants](http://127.0.0.1:8080/calculations?skill=determinants) | 240 | Signed area multiplier | Recover a matrix entry from orientation and area | 2 | 6 | 8 |
| [block-products](http://127.0.0.1:8080/calculations?skill=block-products) | 204 | Infer Kronecker dimensions by the product rule | Same demand | 1 | 7 | 8 |
| [orthogonality](http://127.0.0.1:8080/calculations?skill=orthogonality) | 168 | Enforce a zero dot product | Remove a parallel component | 2 | 6 | 8 |
| [orthogonal-fit](http://127.0.0.1:8080/calculations?skill=orthogonal-fit) | 165 | Fit a slope through zero | Recover a data coordinate from a projection | 2 | 6 | 8 |
| [qr](http://127.0.0.1:8080/calculations?skill=qr) | 204 | Compute a projection coefficient | Back substitute after rotating the target | 2 | 6 | 8 |
| [metric-fit](http://127.0.0.1:8080/calculations?skill=metric-fit) | 168 | Weighted constant fit | Infer relative reliability from the fit | 2 | 6 | 8 |
| [minimum-norm](http://127.0.0.1:8080/calculations?skill=minimum-norm) | 92 | Find one shortest solution coordinate | Recover the constraint from a shortest solution | 2 | 6 | 8 |
| [eigenvectors](http://127.0.0.1:8080/calculations?skill=eigenvectors) | 204 | Read a multiplier from an eigenpair | Enforce an eigenvector by completing a matrix | 2 | 6 | 8 |
| [spectrum](http://127.0.0.1:8080/calculations?skill=spectrum) | 168 | Maximise a symmetric quadratic form | Infer its minimum from trace and maximum | 2 | 6 | 8 |
| [diagonalisation](http://127.0.0.1:8080/calculations?skill=diagonalisation) | 204 | Propagate a pair of eigenmodes | Recover a multiplier from two passes | 2 | 6 | 8 |
| [spectral-bounds](http://127.0.0.1:8080/calculations?skill=spectral-bounds) | 204 | Locate the right edge of row discs | Find a strict stability threshold | 2 | 6 | 8 |
| [adjoints](http://127.0.0.1:8080/calculations?skill=adjoints) | 240 | Apply a complex scalar adjoint | Reconstruct an entry from the transpose action | 2 | 6 | 8 |
| [matrix-structure](http://127.0.0.1:8080/calculations?skill=matrix-structure) | 168 | Reflect across a line | Recover a reflected entry from length and sign | 2 | 6 | 8 |
| [normal-matrices](http://127.0.0.1:8080/calculations?skill=normal-matrices) | 131 | Compare row and column energies for normality | Same demand | 1 | 7 | 8 |
| [positive-definite](http://127.0.0.1:8080/calculations?skill=positive-definite) | 131 | Choose a diagonal entry by a minor test | Lift the spectrum by a uniform shift | 2 | 6 | 8 |
| [matrix-norms](http://127.0.0.1:8080/calculations?skill=matrix-norms) | 201 | Sum squared entries | Recover a magnitude from a Frobenius norm | 2 | 6 | 8 |
| [cholesky](http://127.0.0.1:8080/calculations?skill=cholesky) | 240 | Extract a triangular pivot | Rebuild a diagonal from a partially known factor | 2 | 6 | 8 |
| [svd](http://127.0.0.1:8080/calculations?skill=svd) | 204 | Rank truncation error | Recover a singular value from volume | 2 | 6 | 8 |
| [polar-factors](http://127.0.0.1:8080/calculations?skill=polar-factors) | 168 | Trace of the positive stretch | Recover a stretch from an output length | 2 | 6 | 8 |
| [matrix-calculus](http://127.0.0.1:8080/calculations?skill=matrix-calculus) | 240 | Differentiate a squared residual | Recover an output error from a weight derivative | 2 | 6 | 8 |
| [logic-tables](http://127.0.0.1:8080/calculations?skill=logic-tables) | 87 | Count assignments satisfying an implication | Count monotone bit strings | 2 | 6 | 8 |
| [quantifiers](http://127.0.0.1:8080/calculations?skill=quantifiers) | 154 | Bound an input-dependent witness | Choose a shared centre | 2 | 6 | 8 |
| [counterexamples](http://127.0.0.1:8080/calculations?skill=counterexamples) | 27 | Count modular counterexamples | Locate the first failed inequality | 2 | 6 | 8 |
| [induction](http://127.0.0.1:8080/calculations?skill=induction) | 122 | Sum odd increments | Match an inductive sum coefficient | 2 | 6 | 8 |
| [recursive-trees](http://127.0.0.1:8080/calculations?skill=recursive-trees) | 70 | Leaf count by edge balance | Sum complete binary levels | 2 | 6 | 8 |
| [functions-and-sets](http://127.0.0.1:8080/calculations?skill=functions-and-sets) | 154 | Count functions with a given image size | Count a modular preimage | 2 | 6 | 8 |
| [relations](http://127.0.0.1:8080/calculations?skill=relations) | 98 | Count strict subset pairs | Count proper multiples | 2 | 6 | 8 |
| [infinite-lists](http://127.0.0.1:8080/calculations?skill=infinite-lists) | 119 | Rank a binary string | Unrank a signed integer | 2 | 6 | 8 |
| [pigeonhole](http://127.0.0.1:8080/calculations?skill=pigeonhole) | 107 | Minimise worst occupancy | Force a repeated coordinate pair | 2 | 6 | 8 |
| [counting-identities](http://127.0.0.1:8080/calculations?skill=counting-identities) | 27 | Count marked subsets | Combine two groups by team size | 2 | 6 | 8 |
| [overlap](http://127.0.0.1:8080/calculations?skill=overlap) | 198 | Count a union of multiples | Recover overlap from exclusive counts | 2 | 6 | 8 |
| [adjacency](http://127.0.0.1:8080/calculations?skill=adjacency) | 68 | Count closed triples | Recover edge count from a matrix trace | 2 | 6 | 8 |
| [graph-walks](http://127.0.0.1:8080/calculations?skill=graph-walks) | 103 | Count variable-length walks recursively | Count monotone lattice routes | 2 | 6 | 8 |
| [euclid](http://127.0.0.1:8080/calculations?skill=euclid) | 196 | Synchronise cycles | Recover a factor using gcd and lcm | 2 | 6 | 8 |
| [congruences](http://127.0.0.1:8080/calculations?skill=congruences) | 198 | Count linear congruence solutions | Find a modular inverse | 2 | 6 | 8 |
| [complex-roots](http://127.0.0.1:8080/calculations?skill=complex-roots) | 154 | Use a conjugate root pair | Rationalise a reciprocal | 2 | 6 | 8 |
| [polynomial-division](http://127.0.0.1:8080/calculations?skill=polynomial-division) | 198 | Evaluate a linear remainder | Match a quotient coefficient | 2 | 6 | 8 |
| [polynomial-gcd](http://127.0.0.1:8080/calculations?skill=polynomial-gcd) | 198 | Evaluate a monic common factor | Force a shared root | 2 | 6 | 8 |
| [limits](http://127.0.0.1:8080/calculations?skill=limits) | 179 | Scale a sine limit | Rationalise a radical | 2 | 6 | 8 |
| [derivative](http://127.0.0.1:8080/calculations?skill=derivative) | 176 | Evaluate a polynomial slope | Recover input from slope | 2 | 6 | 8 |
| [chain-rule](http://127.0.0.1:8080/calculations?skill=chain-rule) | 198 | Rate along a path | Recover inner rate | 2 | 6 | 8 |
| [taylor-error](http://127.0.0.1:8080/calculations?skill=taylor-error) | 198 | Lower endpoint from third derivative | Infer required curvature | 2 | 6 | 8 |
| [level-sets](http://127.0.0.1:8080/calculations?skill=level-sets) | 198 | Find a contour ordinate | Intersect a tangent with an axis | 2 | 6 | 8 |
| [curvature](http://127.0.0.1:8080/calculations?skill=curvature) | 198 | Directional second derivative | Bound a mixed entry for semidefiniteness | 2 | 6 | 8 |
| [shared-gradients](http://127.0.0.1:8080/calculations?skill=shared-gradients) | 185 | Differentiate tied factors | Recover missing branch slope from update | 2 | 6 | 8 |
| [integral](http://127.0.0.1:8080/calculations?skill=integral) | 176 | Integrate a linear rate | Recover a constant from area | 2 | 6 | 8 |
| [change-of-variables](http://127.0.0.1:8080/calculations?skill=change-of-variables) | 198 | Area under a linear map | Integrate a transformed coordinate | 2 | 6 | 8 |
| [fields](http://127.0.0.1:8080/calculations?skill=fields) | 154 | Closed work on a triangle | Outward flux of a rectangle | 2 | 6 | 8 |
| [potential-work](http://127.0.0.1:8080/calculations?skill=potential-work) | 198 | Endpoint potential difference | Enforce matching cross derivatives | 2 | 6 | 8 |
| [outcome-mass](http://127.0.0.1:8080/calculations?skill=outcome-mass) | 151 | Fraction of favourable sectors | Normalise relative masses | 2 | 6 | 8 |
| [event-dependence](http://127.0.0.1:8080/calculations?skill=event-dependence) | 151 | Condition on a negative test | Minimum possible overlap | 2 | 6 | 8 |
| [finite-sampling](http://127.0.0.1:8080/calculations?skill=finite-sampling) | 151 | Matching colours without replacement | Expected sample count | 2 | 6 | 8 |
| [bayes](http://127.0.0.1:8080/calculations?skill=bayes) | 102 | Precision from alert counts | Recover total from precision | 2 | 6 | 8 |
| [conditional-means](http://127.0.0.1:8080/calculations?skill=conditional-means) | 151 | Mean on a triangular slice | Recover missing group mean | 2 | 6 | 8 |
| [count-models](http://127.0.0.1:8080/calculations?skill=count-models) | 70 | Binomial point probability | Recover success chance from moments | 2 | 6 | 8 |
| [success-counts](http://127.0.0.1:8080/calculations?skill=success-counts) | 70 | Mean time to several successes | Variance of first success time | 2 | 6 | 8 |
| [rare-counts](http://127.0.0.1:8080/calculations?skill=rare-counts) | 70 | Exact chance of one rare event | Variance change under Poisson approximation | 2 | 6 | 8 |
| [waiting-times](http://127.0.0.1:8080/calculations?skill=waiting-times) | 151 | Residual exponential survival | Infer competing rate | 2 | 6 | 8 |
| [hazard](http://127.0.0.1:8080/calculations?skill=hazard) | 151 | Conditional failure over an interval | Accumulate piecewise hazard | 2 | 6 | 8 |
| [normal-scores](http://127.0.0.1:8080/calculations?skill=normal-scores) | 151 | Convert score to reading | Recover variance from score | 2 | 6 | 8 |
| [order-statistics](http://127.0.0.1:8080/calculations?skill=order-statistics) | 151 | Minimum before deadline | Mean uniform minimum | 2 | 6 | 8 |
| [transformed-variables](http://127.0.0.1:8080/calculations?skill=transformed-variables) | 151 | Probability under folding | Median under monotone map | 2 | 6 | 8 |
| [sums-of-variables](http://127.0.0.1:8080/calculations?skill=sums-of-variables) | 151 | Triangle probability for continuous sum | Count discrete pairs at fixed sum | 2 | 6 | 8 |
| [ratios](http://127.0.0.1:8080/calculations?skill=ratios) | 151 | Area under a ratio threshold | Mean reciprocal with two masses | 2 | 6 | 8 |
| [gaussian-radius](http://127.0.0.1:8080/calculations?skill=gaussian-radius) | 151 | Annulus probability | Mean squared distance with drift | 2 | 6 | 8 |
| [sums-and-variation](http://127.0.0.1:8080/calculations?skill=sums-and-variation) | 151 | Variance of a difference | Infer covariance from sum variance | 2 | 6 | 8 |
| [averages-and-approximation](http://127.0.0.1:8080/calculations?skill=averages-and-approximation) | 151 | Standard error | Pool unequal batches | 2 | 6 | 8 |
| [shared-noise](http://127.0.0.1:8080/calculations?skill=shared-noise) | 151 | Variance of a clustered mean | Infer shared variance from covariance | 2 | 6 | 8 |
| [tail-bounds](http://127.0.0.1:8080/calculations?skill=tail-bounds) | 151 | Markov upper bound | Sharp lower bound from bounded support | 2 | 6 | 8 |
| [intervals](http://127.0.0.1:8080/calculations?skill=intervals) | 176 | Mean interval margin | Sample size for precision | 2 | 6 | 8 |
| [covariance-and-prediction](http://127.0.0.1:8080/calculations?skill=covariance-and-prediction) | 151 | Linear denoising gain | Centre an affine predictor | 2 | 6 | 8 |
| [gaussian-conditioning](http://127.0.0.1:8080/calculations?skill=gaussian-conditioning) | 70 | Conditional Gaussian mean | Infer squared correlation | 2 | 6 | 8 |
| [flat-extrema](http://127.0.0.1:8080/calculations?skill=flat-extrema) | 198 | Attain a boundary lower bound | Optimise a double well | 2 | 6 | 8 |
| [convexity](http://127.0.0.1:8080/calculations?skill=convexity) | 176 | Tangent gap | Minimum convexifying penalty | 2 | 6 | 8 |
| [constraints](http://127.0.0.1:8080/calculations?skill=constraints) | 102 | Split a fixed total under quadratic costs | Same demand | 1 | 7 | 8 |
| [gradient-step](http://127.0.0.1:8080/calculations?skill=gradient-step) | 176 | Step on quadratic loss | Infer the applied gradient | 2 | 6 | 8 |
| [penalty-step](http://127.0.0.1:8080/calculations?skill=penalty-step) | 151 | Change loss scaling before an update | Infer shrinkage strength | 2 | 6 | 8 |
| [ode-modes](http://127.0.0.1:8080/calculations?skill=ode-modes) | 122 | Recover initial state around equilibrium | Infer decay constant | 2 | 6 | 8 |
| [oscillators](http://127.0.0.1:8080/calculations?skill=oscillators) | 78 | Critical damping | Infer stiffness from period | 2 | 6 | 8 |
| [jordan-chains](http://127.0.0.1:8080/calculations?skill=jordan-chains) | 78 | Iterate a shear | Expand a shifted nilpotent cube | 2 | 6 | 8 |
| [sampled-feedback](http://127.0.0.1:8080/calculations?skill=sampled-feedback) | 104 | Propagate held commands | Infer sampled gain | 2 | 6 | 8 |
| [pid-control](http://127.0.0.1:8080/calculations?skill=pid-control) | 185 | Backward derivative term | Bumpless integral reset | 2 | 6 | 8 |
| [control-effort](http://127.0.0.1:8080/calculations?skill=control-effort) | 185 | Minimum tracking cost | Infer effort penalty | 2 | 6 | 8 |
| [local-linearisation](http://127.0.0.1:8080/calculations?skill=local-linearisation) | 185 | Product linearisation error | Infer input from tangent prediction | 2 | 6 | 8 |
| [prediction-time](http://127.0.0.1:8080/calculations?skill=prediction-time) | 151 | held-out absolute loss after median fit | latest eligible training date | 2 | 6 | 8 |
| [data-audit](http://127.0.0.1:8080/calculations?skill=data-audit) | 151 | mean after unit conversion | mean after deleting a reading | 2 | 6 | 8 |
| [array-axes](http://127.0.0.1:8080/calculations?skill=array-axes) | 151 | standardise with training moments | covariance matrix size | 2 | 6 | 8 |
| [distance-and-features](http://127.0.0.1:8080/calculations?skill=distance-and-features) | 151 | inverse-distance prediction | distance after copying a coordinate | 2 | 6 | 8 |
| [line-fit](http://127.0.0.1:8080/calculations?skill=line-fit) | 151 | intercept with centred inputs | slope through the origin | 2 | 6 | 8 |
| [likelihood-and-loss](http://127.0.0.1:8080/calculations?skill=likelihood-and-loss) | 151 | Gaussian loss difference | Bernoulli probability estimate | 2 | 6 | 8 |
| [naive-bayes](http://127.0.0.1:8080/calculations?skill=naive-bayes) | 151 | posterior from independent indicators | smoothed feature probability | 2 | 6 | 8 |
| [softmax](http://127.0.0.1:8080/calculations?skill=softmax) | 151 | stable probability from logits | infer competing class count | 2 | 6 | 8 |
| [tree-splits](http://127.0.0.1:8080/calculations?skill=tree-splits) | 151 | Gini reduction | count distinct partitions | 2 | 6 | 8 |
| [decision-costs](http://127.0.0.1:8080/calculations?skill=decision-costs) | 151 | risk threshold | infer a miss cost at indifference | 2 | 6 | 8 |
| [validation-design](http://127.0.0.1:8080/calculations?skill=validation-design) | 151 | site-balanced error | inner training size | 2 | 6 | 8 |
| [learning-curves](http://127.0.0.1:8080/calculations?skill=learning-curves) | 185 | deployment-weighted error | recover site share | 2 | 6 | 8 |
| [paired-errors](http://127.0.0.1:8080/calculations?skill=paired-errors) | 151 | standard error of paired differences | error gap from disagreement counts | 2 | 6 | 8 |
| [ranking-and-calibration](http://127.0.0.1:8080/calculations?skill=ranking-and-calibration) | 151 | calibration gap | binary Brier score | 2 | 6 | 8 |
| [regularisation](http://127.0.0.1:8080/calculations?skill=regularisation) | 151 | infer ridge penalty | optimal bias-variance shrinkage | 2 | 6 | 8 |
| [ensembles-and-variance](http://127.0.0.1:8080/calculations?skill=ensembles-and-variance) | 70 | variance of independent average | majority error probability | 2 | 6 | 8 |
| [pca](http://127.0.0.1:8080/calculations?skill=pca) | 176 | maximal projected variance | fraction of discarded variance | 2 | 6 | 8 |
| [cluster-starts](http://127.0.0.1:8080/calculations?skill=cluster-starts) | 151 | complete-link distance | absolute-distance medoid | 2 | 6 | 8 |
| [clusters-and-mixtures](http://127.0.0.1:8080/calculations?skill=clusters-and-mixtures) | 151 | density ratio for equal responsibilities | mixture mean | 2 | 6 | 8 |
| [mixture-update](http://127.0.0.1:8080/calculations?skill=mixture-update) | 151 | updated component variance | updated mixture share | 2 | 6 | 8 |
| [density-and-alerts](http://127.0.0.1:8080/calculations?skill=density-and-alerts) | 70 | uniform-kernel density | normalise triangular kernel | 2 | 6 | 8 |
| [network-output](http://127.0.0.1:8080/calculations?skill=network-output) | 151 | piecewise derivative | dense parameter count | 2 | 6 | 8 |
| [shared-kernels](http://127.0.0.1:8080/calculations?skill=shared-kernels) | 185 | multiplication count | infer input channels | 2 | 6 | 8 |
| [stride-and-pooling](http://127.0.0.1:8080/calculations?skill=stride-and-pooling) | 142 | two-stage output size | largest compatible input | 2 | 6 | 8 |
| [sequence-counts](http://127.0.0.1:8080/calculations?skill=sequence-counts) | 104 | repeated-token frequency | invert smoothed successor probability | 2 | 6 | 8 |
| [word-representations](http://127.0.0.1:8080/calculations?skill=word-representations) | 185 | aggregate mean coordinates | recover appended token | 2 | 6 | 8 |
| [latent-semantics](http://127.0.0.1:8080/calculations?skill=latent-semantics) | 185 | best rank-one error | recover singular value | 2 | 6 | 8 |
| [relative-embeddings](http://127.0.0.1:8080/calculations?skill=relative-embeddings) | 185 | difference of anchor cosines | dot product from cosine | 2 | 6 | 8 |
| [embedding-transfer](http://127.0.0.1:8080/calculations?skill=embedding-transfer) | 185 | coverage improvement | fallback error rate | 2 | 6 | 8 |
| [attention-mask](http://127.0.0.1:8080/calculations?skill=attention-mask) | 185 | masked probability | recover missing value | 2 | 6 | 8 |
| [attention-heads](http://127.0.0.1:8080/calculations?skill=attention-heads) | 185 | output projection parameters | recover key width | 2 | 6 | 8 |
| [transformer-context](http://127.0.0.1:8080/calculations?skill=transformer-context) | 185 | visible pair count | earliest reachable input | 2 | 6 | 8 |
| [fourier-modes](http://127.0.0.1:8080/calculations?skill=fourier-modes) | 154 | DC of circular convolution | Recover odd-index sum from two modes | 2 | 6 | 8 |
| [fourier-bins](http://127.0.0.1:8080/calculations?skill=fourier-bins) | 185 | Phase from delay | Sample count from cycles | 2 | 6 | 8 |
| [fft-scaling](http://127.0.0.1:8080/calculations?skill=fft-scaling) | 185 | DC from offset | Parseval energy | 2 | 6 | 8 |
| [spectrograms](http://127.0.0.1:8080/calculations?skill=spectrograms) | 185 | Count complete frames | Minimum record for a frame count | 2 | 6 | 8 |
| [frequency-filtering](http://127.0.0.1:8080/calculations?skill=frequency-filtering) | 185 | Wraparound error | Sum after circular filtering | 2 | 6 | 8 |
| [filter-before-decimating](http://127.0.0.1:8080/calculations?skill=filter-before-decimating) | 185 | Fold a tone | Bound the decimation factor | 2 | 6 | 8 |
| [image-histograms](http://127.0.0.1:8080/calculations?skill=image-histograms) | 185 | Average after CDF mapping | Recover a median | 2 | 6 | 8 |
| [image-distance](http://127.0.0.1:8080/calculations?skill=image-distance) | 104 | Normalise and measure squared distance | Recover cosine from distance | 2 | 6 | 8 |
| [convolution-or-correlation](http://127.0.0.1:8080/calculations?skill=convolution-or-correlation) | 185 | Effect of reversal | Identify a tap from symmetric input | 2 | 6 | 8 |
| [state-and-horizon](http://127.0.0.1:8080/calculations?skill=state-and-horizon) | 185 | Break-even horizon | Count reachable inventories | 2 | 6 | 8 |
| [policy-returns](http://127.0.0.1:8080/calculations?skill=policy-returns) | 185 | Gain over a discounted lottery | Recover a conditional return | 2 | 6 | 8 |
| [bellman-step](http://127.0.0.1:8080/calculations?skill=bellman-step) | 176 | Minimum expected cost | Break-even probability | 2 | 6 | 8 |
| [value-and-policy-iteration](http://127.0.0.1:8080/calculations?skill=value-and-policy-iteration) | 104 | Two greedy sweeps | Solve a policy fixed point | 2 | 6 | 8 |
| [exploring-actions](http://127.0.0.1:8080/calculations?skill=exploring-actions) | 104 | Expected nonleader count | Infer exploration probability | 2 | 6 | 8 |
| [returns-and-bootstraps](http://127.0.0.1:8080/calculations?skill=returns-and-bootstraps) | 185 | Complete versus one-step target | Recover bootstrap value | 2 | 6 | 8 |
| [on-and-off-policy](http://127.0.0.1:8080/calculations?skill=on-and-off-policy) | 185 | Difference of Q and Sarsa updates | Undo a Sarsa update | 2 | 6 | 8 |
| [multistep-returns](http://127.0.0.1:8080/calculations?skill=multistep-returns) | 185 | Difference between horizons | Infer a missing reward | 2 | 6 | 8 |
| [shared-features](http://127.0.0.1:8080/calculations?skill=shared-features) | 104 | Cross-prediction after gradient step | Infer residual from prediction change | 2 | 6 | 8 |
| [eligibility-traces](http://127.0.0.1:8080/calculations?skill=eligibility-traces) | 185 | Accumulated trace update | Undo a decay step | 2 | 6 | 8 |
| [model-replay](http://127.0.0.1:8080/calculations?skill=model-replay) | 185 | Model versus buffer expectation | Weighted replay count | 2 | 6 | 8 |
| [replay-targets](http://127.0.0.1:8080/calculations?skill=replay-targets) | 185 | Frozen-target loss | Differentiate the online loss | 2 | 6 | 8 |
