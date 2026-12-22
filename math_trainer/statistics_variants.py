"""Alternative calculations and arguments for the probability and modelling reference."""


def build(key, form, rng):
    """Return a seeded argument, calculation or changed-assumption problem."""
    if form not in (1, 2, 3):
        raise ValueError(f"Unknown form {form}")
    a, b = rng.randint(2, 16), rng.randint(2, 16)
    for group in (_probability, _estimation, _models):
        tasks = group(key, a, b)
        if tasks:
            return tasks[form - 1]
    raise KeyError(key)


def _probability(key, a, b):
    c = a + b
    if key == "penalty-step":
        return (
            (f"Replace x by {a}x in the predictor wx. Keep all predictions fixed. How does λw² change?",
             None, "Match coefficients of x.",
             f"The new coefficient is w/{a}, so its penalty is λw²/{a*a}. The same prediction costs less for nonzero w and positive λ."),
            (f"One gradient step of size 0.1 on λw²/2 takes w from {20*a} to {a*(20-b)}. Find λ.",
             b / 2, "Divide the new weight by the old one.",
             f"The derivative is λw. Hence 1 − 0.1λ = {20-b}/20. Solving gives λ = {b/2}."),
            (f"A data loss has derivative {a} at zero. Can adding {b}w² make zero a local minimum on the real line? Explain.",
             None, "Check the necessary condition at an interior minimum.",
             f"The added derivative {2*b}w vanishes there. The total derivative stays {a}, so a small move left reduces the loss."),
        )
    if key == "outcome-mass":
        return (
            (f"A fair draw from {c} tickets reports only the colour. {a} tickets are blue and the rest gold. Are the two reports equiprobable? Why?",
             None, "Count the tickets producing each report.",
             f"The two masses are {a}/{c} and {b}/{c}. They are {'equal' if a==b else 'different'} because the colour counts {'match' if a==b else 'differ'}."),
            (f"Three mutually exclusive, exhaustive outcomes have probabilities t, {a}t and {b}t. Find 1/t.",
             c+1, "Sum the masses.",
             f"The total probability is ({a} + {b} + 1)t = 1. Thus 1/t = {c+1}."),
            (f"A ticket with probability 1/{a} is split into {b} equally likely subtypes. Show how to assign their masses without changing any other ticket.",
             None, "The old outcome becomes a disjoint union.",
             f"Each gets 1/{a*b}. Summing {b} copies recovers 1/{a}, leaving all unaffected outcomes with their old mass."),
        )
    if key == "event-dependence":
        return (
            (f"Independent events A and B have probabilities 1/{a} and 1/{b}. Does ruling out B change the chance of A? Derive it.",
             None, "Subtract the intersection from A.",
             f"P(A and not B) = 1/{a} − 1/{a*b} = {b-1}/{a*b}. Divide by {b-1}/{b} to recover 1/{a}."),
            (f"In a group of {2*c}, {c+a} play chess and {c+b} play bridge. Find the smallest possible number who play both.",
             c, "Maximise the number playing at least one.",
             f"Memberships total {3*c}. At most {2*c} people can account for a first membership. Exactly {c} overlaps work with {a} chess-only and {b} bridge-only players."),
            (f"Roll two independent fair {a}-sided dice labelled 1 through {a}. Are the events first die shows 1, second shows 1, and dice match mutually independent? Check pairwise too.",
             None, "Compare all three intersections of pairs with the triple intersection.",
             f"Each event has chance 1/{a}. Every pair intersects only at (1,1), with mass 1/{a*a}, so pairs are independent. The triple also has mass 1/{a*a}, not 1/{a**3}."),
        )
    if key == "finite-sampling":
        return (
            (f"Sample {a} of {c} discs uniformly without replacement, with {b} red in stock. Derive the possible range for the red count.",
             None, "Check both colour stocks.",
             f"All {a} non-red discs could be chosen. At most min({a}, {b}) = {min(a,b)} reds fit. Every integer between these limits leaves enough non-red discs."),
            (f"Sample {a} of {5*c} bulbs uniformly without replacement. Exactly {c} are faulty. What is the expected faulty count?",
             a/5, "Use a separate indicator for each draw position.",
             f"Each position has marginal fault probability {c}/{5*c} = 1/5 by symmetry. Expectations add without independence, giving {a}/5 = {a/5}."),
            (f"A uniform sample of {a} objects from {c} contains R red objects. There are {b} reds in stock. Compare the variance of R with the variance of the number of reds left.",
             None, "Express the remainder in terms of R.",
             f"The remainder is {b} − R. A constant shift and a sign reversal preserve variance, so the two variances agree."),
        )
    if key == "count-models":
        return (
            (f"An event count has population mean {a} and variance {c}. Could either a single Poisson or a binomial law explain both? Justify.",
             None, "Compare the variance-to-mean ratios.",
             f"A Poisson law would give variance {a}. A binomial would give {a}(1 − p) ≤ {a}. Both fall short of {c}."),
            (f"A binomial count has mean {20*b} and variance {b*(20-b)}. Recover its success probability.",
             b/20, "Eliminate the trial count from the two moments.",
             f"Dividing np(1 − p) by np gives 1 − p = {20-b}/20. Thus p = {b/20}."),
            (f"X and Y each have Poisson mean {a}. Compare the variance of X + Y under independence and under Y = X.",
             None, "Rewrite the sum for identical counts.",
             f"Independent variances add to {2*a}. Identical counts give 2X, with variance 4 times {a}, or {4*a}. Knowing the marginals alone is insufficient."),
        )
    if key == "success-counts":
        return (
            (f"Independent trials succeed with probability 1/{a}. After {b} failures, derive the chance of waiting more than two additional trials for a success.",
             None, "Focus on the next two outcomes.",
             f"Both future trials must fail. Independence gives ({a-1}/{a})² = {(a-1)**2}/{a*a}, unchanged by past failures."),
            (f"Independent attempts succeed with probability 1/{a}. The first success occurs on trial T. Find Var(T).",
             a*(a-1), "Condition on the first attempt. On failure a fresh wait begins, with mean equal to the original mean.",
             f"Write p = 1/{a}, q = 1 − p. The mean is 1 + qE[T] = E[T], so E[T] = {a}. Given the first result, the two conditional means differ by {a}. Total variance gives V = qV + pq × {a*a}, or V = {a*(a-1)}."),
            (f"On independent attempt j the chance of success is 1/({a} + j), starting at j = 1. Can the remaining wait after {b} failures have the original law? Explain.",
             None, "Compare the probability of immediate success.",
             f"Initially it is 1/{a+1}. After {b} failures it is 1/{c+1}. The probabilities differ, so the wait does not restart with the same law."),
        )
    if key == "rare-counts":
        return (
            (f"Each of {100*a} chips fails with probability 0.01, but failures always occur together. Assess a Poisson approximation by comparing the chances of no failures.",
             None, "Can exactly one chip fail?",
             f"Only 0 and {100*a} are possible, so the chance of none is 0.99. A Poisson law with the same mean {a} gives exp(−{a}), below 0.14. The approximation misses the shared failure."),
            (f"A binomial count with {100*a} trials and p = 0.01 is replaced by a Poisson count of equal mean. By how much does variance increase?",
             a/100, "Compare np with np(1 − p).",
             f"The mean is {a}. The variance gap is np² = {a} × 0.01 = {a/100}."),
            (f"Keep the expected count at {a} but increase independent trials from {100*a} to {1000*a}, with a common chance per trial. Explain why the chance of no events increases.",
             None, "Split one old trial into ten smaller trials and compare their no-event probabilities.",
             f"The old no-event chance per block is 0.99. The new one is (0.999)¹⁰ > 1 − 10 × 0.001 = 0.99 by strict convexity. Raising both to {100*a} preserves the inequality."),
        )
    if key == "waiting-times":
        return (
            (f"Two independent exponential clocks have rates {a} and {b} per hour. Derive the waiting law until either rings.",
             None, "Both must survive to time t.",
             f"For t ≥ 0 the survival is exp(−{a}t) exp(−{b}t) = exp(−{c}t). This is exponential with rate {c} per hour."),
            (f"Two independent exponential clocks race. The first clock has rate {a} per minute and wins with probability {a}/{c}. Find the other rate per minute.",
             b, "Integrate the first density times the second survival.",
             f"For rate r the win chance is the integral of {a} exp(−({a} + r)t) from zero to infinity, or {a}/({a} + r). Matching {a}/{c} gives r = {b}."),
            (f"A relay must finish two independent exponential stages with rates {a} and {b} per hour in sequence. Can the total time be exponential? Use the density near zero.",
             None, "Integrate over the end time of stage one.",
             f"At time t the convolution integrates a product bounded by {a*b} over [0,t]. The density tends to zero as t decreases to zero. An exponential density tends to its positive rate."),
        )
    if key == "hazard":
        return (
            (f"A lifetime has survival exp(−{a}t²) for t ≥ 0. Is its instantaneous failure rate constant? Derive the rate.",
             None, "Differentiate the negative log survival.",
             f"The cumulative hazard is {a}t². Its derivative {2*a}t increases with age."),
            (f"A continuous lifetime has constant hazard {a} per hour for two hours and then {b} per hour. Find the cumulative hazard at hour five.",
             2*a+3*b, "Accumulate rate times exposure for each interval.",
             f"The first interval contributes {2*a} and the second {3*b}. The cumulative hazard is {2*a+3*b}, which can exceed one."),
            (f"Of units still working, 1/{a} fail on day one and 1/{b} of survivors fail on day two. Why does adding those hazards overstate the chance of failure by day two?",
             None, "Track the fraction still exposed each day.",
             f"The second day contributes ({a-1}/{a})(1/{b}) of the original units. The sum overcounts by 1/{a*b}."),
        )
    if key == "order-statistics":
        return (
            (f"An ordered sample of {2*a+1} distinct values has its largest {min(b,2*a+1)} values replaced by values above the original maximum. Must its median stay fixed? Explain.",
             None, "Which rank is the median?",
             f"Rank {a+1} determines the median. The lowest {max(0,2*a+1-b)} original values remain. The median {'stays fixed' if b<=a else 'moves above the original maximum'}."),
            (f"Take {a} independent uniform draws on [0, {b*(a+1)}]. Find the expected minimum.",
             b, "Integrate the survival probability over the interval.",
             f"All {a} draws must exceed t, giving survival $(1 - t/{b*(a+1)})^{{{a}}}$. Its integral from 0 to {b*(a+1)} is {b*(a+1)}/{a+1} = {b}."),
            (f"From {c} distinct positive values take reciprocals. Which original rank becomes rank {a} among the reciprocals in ascending order? Justify.",
             None, "Track how order changes for two positive values.",
             f"Reciprocals reverse the order. The original value must have {a-1} larger values, so its rank is {c} − {a-1} = {b+1} from the bottom."),
        )
    if key == "normal-scores":
        return (
            (f"A normal variable has mean {a}. Its lower {b}% quantile is {a-b}. Locate the cutoff for the upper {b}% and explain.",
             None, "Reflect around the centre.",
             f"Normal symmetry reflects the lower {b}% into the upper {b}%. The cutoff is {a} + {b} = {c}."),
            (f"A normal reading of {a+2*b} has standard score 2 relative to mean {a}. Find the variance.",
             b*b, "Recover the standard deviation first.",
             f"The distance above the mean is {2*b}, which is two standard deviations. Squaring {b} gives {b*b}."),
            (f"The standard score of X is {a} for one observation. What score does it have after replacing every value by {b} − {b}X? Explain.",
             None, "Track the signed deviation and the positive scale separately.",
             f"The centred value is multiplied by −{b} and the standard deviation by {b}. Their ratio changes sign, giving −{a}."),
        )
    if key == "transformed-variables":
        return (
            (f"X is uniform on [0,{c}]. A display caps readings at {a}. Can its output be described entirely by an ordinary density? Explain.",
             None, "Check the probability of displaying exactly the cap.",
             f"The full interval from {a} to {c} displays {a}, giving mass {b}/{c} at one point. Integrating a density over a singleton gives zero."),
            (f"X is uniform on [0,{2*a}]. Find the median of X³ + {b}.",
             a**3+b, "Locate the halfway point before the transformation.",
             f"Half the original mass lies on either side of {a}. The increasing transformation preserves that split at {a}³ + {b} = {a**3+b}."),
            (f"A continuous X has density f. For Y = {a} − {b}X, derive the density and explain its sign.",
             None, "Start with P(Y ≤ y) and reverse the inequality.",
             f"The CDF is 1 − F(({a} − y)/{b}), with F the CDF of X. Differentiating gives f(({a} − y)/{b})/{b} almost everywhere. The two negatives cancel."),
        )
    if key == "sums-of-variables":
        return (
            (f"X and Y each have a uniform law on [0,{a}]. Must X + Y have a density? Give a construction or proof.",
             None, "Try making one variable decrease as the other increases.",
             f"Set Y = {a} − X. Reflection preserves the uniform law, yet X + Y is always {a}. A point mass has no ordinary density."),
            (f"Two independent fair dice are each labelled 1 through {c}. How many ordered outcomes give sum {a+1}?",
             a, "For each feasible first face the second is fixed.",
             f"The first face can run from 1 to {a}. The complementary face then runs from {a} to 1, all within range. There are {a} ordered outcomes."),
            (f"X and Y are independent integer variables with possible values 0 through {a} and 0 through {b}, respectively. Explain how to compute P(X + Y = {c-1}) from their separate masses.",
             None, "Start at the maximum sum and remove one unit.",
             f"Only ({a-1},{b}) and ({a},{b-1}) work. Multiply the corresponding marginal masses within each pair by independence, then add the disjoint probabilities."),
        )
    if key == "ratios":
        return (
            (f"X is uniform on [0,{a}]. Which X give 1/(X − {b}) > 1? Explain any empty set.",
             None, "Separate positive and negative denominators.",
             f"A negative denominator cannot work and zero is undefined. A positive denominator must be below one, giving {'the open interval ('+str(b)+', '+str(b+1)+')' if b<a else 'no values since X cannot exceed '+str(b)}."),
            (f"Y equals 1 or {a} with equal probability. Find the mean of {2*a*b}/Y.",
             b*(a+1), "Average the two possible quotients.",
             f"The values are {2*a*b} and {2*b}. Their average is {b*(a+1)}. Dividing by the average denominator would change the result."),
            (f"Y is uniform on [0,{a}]. Is the mean of {b}/Y finite even though P(Y = 0) = 0? Justify.",
             None, "Integrate down to a small positive cutoff.",
             f"Above cutoff ε the contribution is ({b}/{a}) log({a}/ε), which diverges as ε approaches zero. Values very near zero matter despite no atom there."),
        )
    if key == "gaussian-radius":
        return (
            (f"X and Y are independent centred normals with standard deviations {a} and {b}. Does rotating the pair by 90 degrees preserve its law? Justify.",
             None, "A quarter turn gives (−Y,X).",
             f"The coordinate variances swap from ({a*a},{b*b}) to ({b*b},{a*a}). {'They agree, and independent centred normal components retain their laws.' if a==b else 'They differ, so the joint law changes.'}"),
            (f"A Gaussian point has coordinate means {a} and {b}, both with unit variance. Find the expected squared distance from the origin.",
             a*a+b*b+2, "Expand each second moment separately.",
             f"Each second moment is variance plus squared mean. Adding gives (1 + {a*a}) + (1 + {b*b}) = {a*a+b*b+2}, regardless of covariance."),
            (f"Two independent centred normal coordinates have common standard deviation {a}. The joint density peaks at the origin. Does the radius density also peak at zero? Derive its mode.",
             None, "Include the circumference of a thin ring.",
             f"The radial density is proportional to r exp(−r²/{2*a*a}) for r ≥ 0. It starts at zero and the derivative changes from positive to negative at 1 − r²/{a*a} = 0, so its mode is {a}."),
        )


def _estimation(key, a, b):
    c = a + b
    if key == "conditional-means":
        return (
            (f"Groups A and B are equally likely. Within each group a residual takes either sign equally often, with magnitude {a} in A and {b} in B. Is it independent of group? Compare conditional means too.",
             None, "Compare both the centres and the supports.",
             f"Both conditional means vanish by symmetry. {'The entire laws agree, so the residual is independent.' if a==b else 'The magnitude identifies the group. The residual is dependent despite its zero conditional means.'}"),
            (f"One third of a population has conditional mean {a}. The overall mean is {a+2*b}. Find the mean in the remaining group.",
             a+3*b, "Weight each group by its probability.",
             f"Write the missing mean as m. Then {a} + 2m = 3 × {a+2*b}, so m = {a+3*b}."),
            (f"For square-integrable Y, a forecast reports its true conditional mean m(X). Does adding {a} to every forecast improve expected squared error? Prove it.",
             None, "Expand the new squared residual.",
             f"The error changes by {a*a} − {2*a}(Y − m(X)). The residual has conditional mean zero, so the expected error increases by {a*a}."),
        )
    if key == "sums-and-variation":
        return (
            (f"X and Y have standard deviations {a} and {b}. Could their covariance be {a*a}? Explain.",
             None, "Normalise to a correlation.",
             f"The implied correlation is {a}/{b}. {'This exceeds one, which is impossible.' if a>b else 'This is feasible. Use standardised variables U and rU + √(1 − r²)V for independent unit normals U,V and this r, then scale by the stated deviations.'}"),
            (f"X and Y both have variance {c}. Their sum has variance {2*c+2*a}. Find their covariance.",
             a, "Expand the variance of the sum.",
             f"Subtracting the marginal contributions gives {2*c+2*a} − {2*c} = {2*a}. This is twice the covariance, giving {a}."),
            (f"Two readings X and Y have variances {a} and {b}. Can their sum and difference X − Y be uncorrelated? Justify without assuming independence.",
             None, "Expand the covariance using bilinearity.",
             f"Cov(X + Y, X − Y) = Var(X) − Cov(X,Y) + Cov(Y,X) − Var(Y) = {a-b}. The mixed terms cancel, so the two combinations are {'uncorrelated' if a==b else 'correlated'}."),
        )
    if key == "averages-and-approximation":
        return (
            (f"Each independent reading has mean θ + {a} and variance {b}. Will averaging ever more such readings recover θ in probability? Justify.",
             None, "Check the centre as well as the spread.",
             f"The average has mean θ + {a} and variance {b}/n. Chebyshev gives convergence in probability to θ + {a}, so the bias persists."),
            (f"One batch of {a} readings has mean {b}. Another batch of {2*a} has mean {b+3*a}. Find the mean of all readings.",
             b+2*a, "Reconstruct totals or use batch-size weights.",
             f"The batches carry weights 1/3 and 2/3. Their weighted mean is ({b} + 2 × {b+3*a})/3 = {b+2*a}."),
            (f"A sample mean of {100*a} independent fair bits is modelled by a continuous normal law. Explain the problem with using that law directly for P(mean = 0.5). Suggest a repair.",
             None, "What count corresponds to the requested point?",
             f"A continuous law gives zero even though exactly {50*a} ones is possible. Use the binomial mass there or approximate the count over [{50*a-0.5}, {50*a+0.5}] with a matching normal."),
        )
    if key == "shared-noise":
        return (
            (f"Readings X = S + U and Y = S + V share an offset of variance {a}. U and V have variance {b}. All three sources are independent. How does changing the offset variance affect the spread of X − Y?",
             None, "Subtract before taking variances.",
             f"The offset cancels, leaving U − V with variance {2*b}. The value {a} could change freely without affecting this contrast."),
            (f"X = S + U and Y = {a}S + V use independent finite-variance sources S, U, V. Their covariance is {a*b}. Find Var(S).",
             b, "Only cross terms containing the same source survive.",
             f"Cov(X,Y) = {a} Var(S). Dividing {a*b} by {a} gives {b}."),
            (f"Two readings are X = {a}S + U and Y = {b}S + V. Choose w so X − wY cancels the shared noise S. Show the resulting contrast.",
             None, "Set the total coefficient of S to zero.",
             f"The shared term is ({a} − {b}w)S, giving w = {a}/{b}. The remaining noise is U − ({a}/{b})V."),
        )
    if key == "tail-bounds":
        return (
            (f"A signed variable takes values ±{a} with equal probability. A colleague bounds P(X ≥ {a}) by E[X]/{a}. Diagnose and repair the argument.",
             None, "Compare X with its positive part.",
             f"The proposed bound is zero, yet the event has probability 1/2. Markov needs nonnegativity. The positive part has mean {a/2}, yielding 1/2 at this threshold."),
            (f"A nonnegative loss is at most {2*c} and has mean {2*a+b}. Find the smallest possible probability that it exceeds {b}.",
             2*a/(2*a+b), "Maximise the loss inside and outside the event separately.",
             f"For exceedance probability p, the mean is at most {b}(1 − p) + {2*c}p. This requires p ≥ {2*a}/{2*a+b}. Putting mass at {b} and {2*c} attains equality."),
            (f"Construct a mean-zero, variance-one variable achieving equality in Chebyshev’s bound at distance {a} or greater.",
             None, "Use a symmetric pair of extremes and mass at zero.",
             f"Place mass 1/{2*a*a} at each of ±{a} and the remainder at zero. Symmetry gives mean zero. The second moment is {a*a}/{a*a} = 1, with tail mass 1/{a*a}."),
        )
    if key == "covariance-and-prediction":
        return (
            (f"X and Y have finite second moments and X has positive variance. A fitted line has residual R (Y minus prediction) with mean zero and Cov(X,R) = {a}. Could it minimise expected squared error over affine predictors? Explain how to improve it.",
             None, "Perturb the prediction by t(X − E[X]).",
             f"The MSE change is t² Var(X) − {2*a}t. A sufficiently small positive t lowers it, so the original residual fails the orthogonality condition."),
            (f"The affine predictor of Y from X minimising mean squared error has slope {a}. The means of X and Y are {b} and {a*b+c}. Find the intercept.",
             c, "The optimal residual has mean zero.",
             f"Optimising the intercept sets E[Y] − {a}E[X] − intercept to zero. The intercept is {a*b+c} − {a*b} = {c}."),
            (f"A least-squares line on nonconstant inputs has slope {a} and an intercept. Refit after replacing X by {b} − {b}X. Explain the new slope and whether fitted values change.",
             None, "Express X in terms of the new input Z.",
             f"Since X = 1 − Z/{b}, substitution gives slope −{a}/{b} and adds {a} to the intercept. The same lines are available, preserving fitted values."),
        )
    if key == "gaussian-conditioning":
        return (
            (f"Let X be standard normal and S an independent random sign with equal chances. Y = {a}SX. Are X and Y jointly normal? Explain using covariance and dependence.",
             None, "Compare the magnitudes and calculate E[XY].",
             f"Y is normal by symmetry and E[XY] = {a}E[S]E[X²] = 0. But |Y| = {a}|X| gives dependence. Joint normality with zero covariance would imply independence."),
            (f"A jointly Gaussian pair has Var(Y) = 20 and Var(Y given X) = {20-a}, with Var(X) positive. Find the squared correlation.",
             a/20, "What fraction of variance remains after conditioning?",
             f"The conditional variance is 20(1 − ρ²). Thus ρ² = 1 − {20-a}/20 = {a/20}."),
            (f"Centred jointly Gaussian X and Y have standard deviations 1 and {a} respectively and correlation −1. Describe the Gaussian conditional law of Y given X = {b} without inverting the joint covariance.",
             None, "Find a linear combination with zero variance.",
             f"Var(Y + {a}X) = {a*a} + {a*a} − {2*a*a} = 0. Its mean is zero, so Y = −{a}X almost surely. The conditional law is a point mass at −{a*b}."),
        )
    if key == "prediction-time":
        return (
            (f"Forecasts target events within {a} days. Data collection ended {b} days after a forecast with no observed event. Can this be labelled negative? Justify assuming immediate reporting.",
             None, "Compare follow-up with the full outcome window.",
             f"{b} days of follow-up {'cover the window, so the negative is known' if b>=a else 'leave '+str(a-b)+' days unobserved, so the label is censored'}."),
            (f"A day-d example needs outcomes through day d + {a}, released {b} days later. Retrain at the end of day 100. What is the latest eligible day d?",
             100-c, "Work backwards from label availability.",
             f"The label arrives on day d + {c}. Requiring arrival by day 100 gives d ≤ {100-c}."),
            (f"A training log has {a} delayed shipments and {b} on-time shipments. Each misclassification costs one. Which constant prediction minimises training error? Give its error rate and explain how to test a new model against it.",
             None, "Count mistakes for each of the two constant predictions. Freeze the choice before evaluation.",
             f"Always predicting delay misses {b} cases. Always predicting on time misses {a}. "
             f"{'Predict delay' if a>b else 'Predict on time' if a<b else 'Either choice is optimal'} with training error {min(a,b)}/{c}. Compare this frozen baseline and the model on the same unseen shipments."),
        )
    if key == "data-audit":
        return (
            (f"{a} people each contribute one score. A join repeats one person's row {b} additional times. Show that person's new weight in the row average and give a repair.",
             None, "Count rows per person after the join.",
             f"The weight becomes {b+1}/{c} instead of 1/{a}. Validate join keys and restore one score per person before taking the mean."),
            (f"The recorded mean of {a} readings was {b}. One reading of {b+a} was then deleted. Find the new mean.",
             (a*b-c)/(a-1), "Subtract the removed reading from the original total.",
             f"The remaining sum is {a*b} − {b+a} = {a*b-b-a}. Divide by {a-1} for mean {a*b-b-a}/{a-1}."),
            (f"Every training row has sensor value {a}, yet a validation row has {b+a}. Explain the issue with z-scores and how to handle it.",
             None, "Examine the training scale.",
             f"The training standard deviation is zero. Omit the constant feature using a training-only rule and investigate why the new value differs by {b}. Validation cannot supply the fitting scale."),
        )
    if key == "array-axes":
        return (
            (f"X has {c} observation rows and {a} feature columns. Which product gives pairwise dot products of observations? Explain the shape and entries.",
             None, "Trace the index being summed out.",
             f"XXᵀ is {c} by {c}. Entry (i,j) sums products from rows i and j over the {a} features. XᵀX compares features."),
            (f"Stack {a} batches, each with {b} samples and {c} features, along the sample axis. How many scalar entries are in the resulting feature-by-feature covariance matrix?",
             c*c, "Identify the surviving feature dimension.",
             f"The stacked array has {a*b} rows and {c} columns. Each ordered feature pair contributes an entry, giving {c}² = {c*c}."),
            (f"A NumPy array has shape ({a}, {a}). Subtracting a vector of shape ({a},) should centre each row by its own mean. Explain the silent bug and give a correction.",
             None, "Which axis aligns with a rank-one vector?",
             f"Trailing-axis alignment subtracts mean j from column j. The square shape hides the mistake. Reshape the row means to ({a}, 1) so each row gets its own mean."),
        )
    if key == "line-fit":
        return (
            (f"Data lie exactly on y = {a} + {b}x at two distinct positive inputs. What happens to the least-squares slope if the line must pass through zero? Justify the direction.",
             None, "Substitute into the origin-constrained normal equation.",
             f"The slope is Σxy/Σx² = {b} + {a}Σx/Σx². The extra term is positive, so the constrained slope exceeds {b}."),
            (f"Fit y = wx without intercept by least squares to (1, {a}) and (2, {2*b}). Find w.",
             (a+4*b)/5, "Set the derivative of the sum of two squared errors to zero.",
             f"The normal equation is (1 + 4)w = {a} + 2 × {2*b}. Thus w = {a+4*b}/5."),
            (f"A least-squares fit with intercept has {a} residuals (observed − fitted) summing to {b}. Can this be an unconstrained optimum? Show how to lower the loss.",
             None, "Change only the intercept.",
             f"Adding the mean residual {b}/{a} to the intercept centres the residuals and drops the squared-error sum by {b*b}/{a}. The proposed fit is suboptimal."),
        )
    if key == "likelihood-and-loss":
        return (
            (f"A discrete model assigns probability zero to one of {a} independent observed outcomes. Can high probabilities for the rest rescue its likelihood? Explain the log-loss consequence.",
             None, "Write the joint probability as a product.",
             f"One zero factor makes the whole product zero, regardless of the other {a-1} factors. Negative log-likelihood is infinite."),
            (f"Among {c} independent trials with common success probability p, {a} succeed. Find its maximum likelihood estimate.",
             a/c, "Differentiate the log-likelihood for 0 < p < 1.",
             f"The score is {a}/p − {b}/(1 − p). Equating it to zero gives p = {a}/{c}. Both counts are positive, so strict concavity and zero likelihood at the endpoints establish the maximum."),
            (f"Independent residuals have density proportional to exp(−|r|/{a}) at fixed scale {a}. Which fitting loss matches the likelihood? Explain the effect of doubling the scale.",
             None, "Take the negative log of the product of densities.",
             f"Up to a constant the loss is Σ|r|/{a}. Doubling the fixed scale halves this term and changes the additive constant. The same parameters minimise absolute error."),
        )
    if key == "naive-bayes":
        return (
            (f"In two classes A and B a binary feature is present with probabilities 1/{a} and 1/{c}. What factor does an observed absence contribute to odds A:B? Explain why absence differs from missing data.",
             None, "Use the complementary class-conditional probabilities.",
             f"The factor is ({a-1}/{a})/({c-1}/{c}), below one. Observed absence favours B. Marginalising an unobserved binary outcome under ignorable missingness gives factor one."),
            (f"A class has {c} examples, of which {a} show a binary feature. Estimate its presence probability by adding one pseudo-count to each possible outcome.",
             (a+1)/(c+2), "Adjust both the numerator and the total.",
             f"Presence has count {a+1}, absence {b+1}. The smoothed estimate is {a+1}/{c+2}."),
            (f"A two-class model gives evidence likelihood ratio A to B of {a}. Prior odds A to B change from 1 to 1/{b}. Compare the winning classes under equal costs and unchanged class-conditional laws.",
             None, "Multiply each set of prior odds by the same likelihood ratio.",
             f"Initially odds {a} favour A. New odds {a}/{b} {'still favour A' if a>b else 'favour B' if a<b else 'give a tie'}."),
        )
    if key == "softmax":
        return (
            (f"In a two-class softmax model, the logits differ by ln({a}) in favour of A. Explain how halving both logits affects the odds for A and the ranking.",
             None, "Cancel the normalising sum in the probability ratio.",
             f"The odds for A fall from {a} to exp(log({a})/2) = √{a}. They remain above one, and positive scaling preserves the entire ranking."),
            (f"Class A has logit ln({a}) and softmax probability {a}/{c}. All other classes have logit zero. How many other classes are there?",
             b, "Recover the sum of all exponentiated scores.",
             f"A contributes weight {a}. Its probability implies a total weight of {c}. Each other class contributes one, so there are {c} − {a} = {b} others."),
            (f"A softmax classifier has {a} identical top logits and {b} lower logits. What happens to their probabilities as every logit is multiplied by a factor tending to positive infinity? Explain.",
             None, "Subtract the top logit before exponentiation.",
             f"The {a} top weights all become one after centring. Each of the {b} others tends to zero, so the top classes split the mass equally at 1/{a} each."),
        )


def _models(key, a, b):
    c = a + b
    if key == "network-output":
        return (
            (f"Each image can have any subset of {a} tags, including none. Compare one softmax over these tags with {a} sigmoid outputs for reporting marginal tag probabilities.",
             None, "Can the sum of true probabilities exceed one?",
             f"The marginals sum to the expected tag count, potentially as high as {a}. A softmax forces one. Separate sigmoid outputs allow the required range, though they do not specify a joint law."),
            (f"A fully connected network maps {a} inputs to {b} hidden units and then three outputs. Each hidden and output unit has its own bias. Count all weights and biases.",
             (a+1)*b+(b+1)*3, "Count incoming connections and a bias for each unit.",
             f"The hidden layer has {b} × {a+1} parameters. The output layer adds 3 × {b+1}, giving {(a+1)*b+(b+1)*3}."),
            (f"A unit is max(0, {a}x − {a*b}). A library returns derivative zero at x = {b}. Is this the unique mathematical derivative? Justify.",
             None, "Compare left and right slopes.",
             f"The inner value vanishes at {b}. Slopes 0 and {a} disagree, so no classical derivative exists there. Zero is one valid subgradient."),
        )
    if key == "validation-design":
        return (
            (f"A team standardises all {10*a} records before making {a} equal validation folds. No labels enter the scaling. Assess the protocol for predicting unseen records and repair it.",
             None, "Which observations influence the mean and scale?",
             f"Each held-out group of ten affects its own preprocessing. Fit the scaler on the other {10*(a-1)} records in each fold, then apply those parameters to the held-out group."),
            (f"Split {5*a*b} observations into five equal outer folds. Split each outer training set into {a} equal inner folds. How many observations train one model in an inner split?",
             4*(a-1)*b, "Remove the outer test fold first.",
             f"Outer training keeps {4*a*b} observations. Inner validation sets aside {4*b}, leaving {4*(a-1)*b} to fit the model."),
            (f"A team compares {a} hyperparameter settings on one validation split and reports the lowest validation error as future performance. Explain the risk and propose a fair estimate.",
             None, "Think about what happens to random errors when selecting a minimum.",
             f"Choosing the smallest of {a} noisy estimates favours lucky runs. Freeze the choice before a fresh test or repeat the entire selection inside each outer training fold."),
        )
    if key == "paired-errors":
        return (
            (f"Two methods are compared on {c} cases. A has lower loss by 1 on {a} cases. B has lower loss by {a} on the rest. Explain whether most wins and lowest mean loss agree.",
             None, "Compare the total loss differences.",
             f"A wins {a} times and B wins {b} times. Total loss A minus B is {a*b-a}, so B has lower mean loss. {'A wins more often.' if a>b else 'B also wins more often.' if b>a else 'The win counts tie.'}"),
            (f"On 100 shared cases only A is wrong on {c} and only B is wrong on {b}. Both are wrong on {a}. Find A’s error rate minus B’s as a fraction.",
             a/100, "Which pairs cancel?",
             f"Joint errors and joint successes contribute zero. The difference is ({c} − {b})/100 = {a/100}."),
            (f"On ten independent cases two losses each have variance {c} and within-case covariance {b-a}. How does treating them as unpaired affect the calculated variance of their mean difference? Explain.",
             None, "Keep the covariance term when subtracting.",
             f"Pairing gives ({2*c} − 2 × ({b-a}))/10 = {4*a}/10. Ignoring covariance gives {2*c}/10. "
             f"{'This is an overestimate.' if b>a else 'This is an underestimate.' if b<a else 'Both calculations agree.'}"),
        )
    if key == "decision-costs":
        return (
            (f"Acting costs {a} whether or not an event occurs and prevents all damage. Inaction costs {c} only if it occurs. Derive when to act to minimise expected cost given event probability p.",
             None, "Compare expected costs at the same p.",
             f"Acting costs {a} and inaction costs {c}p in expectation. Act for p > {a}/{c}, take no action below it and allow either at equality."),
            (f"Correct decisions are free. A false alarm costs {a}. At event probability {a}/{c}, acting and ignoring have equal expected cost. Find the cost of a miss.",
             b, "Match false-alarm and missed-event costs weighted by their probabilities.",
             f"At indifference the false-alarm cost is {a} × {b}/{c}, equal to the miss cost times {a}/{c}. The miss cost is {b}."),
            (f"Only one of two sites can be protected for free. Site A faces risk 1/{a} of a loss of {a*b}. B faces risk 1/{c} of a loss of {c*a}. Protection eliminates that loss. Which site minimises total expected loss? Explain.",
             None, "Rank the expected losses avoided.",
             f"Protecting A saves {b} in expectation and B saves {a}. {'Choose A.' if b>a else 'Choose B.' if a>b else 'Either choice works.'} The risk alone ignores the loss size."),
        )
    if key == "ranking-and-calibration":
        return (
            (f"An evaluation set has {a} positives and {b} negatives, all scored {a}/{c}. Each positive row is duplicated once. Explain the effect on measured calibration and AUC.",
             None, "Compare the event fraction before and after duplication. Track tied pairs separately.",
             f"The observed rate rises from {a}/{c} to {2*a}/{c+a}. The forecast now underestimates that fraction. All pairs still tie, so AUC stays 0.5."),
            (f"All 20 cases receive event probability {a/20}. Exactly {b} events occur. Find the binary Brier score, the mean squared error of the event probabilities.",
             (b*(20-a)**2+(20-b)*a*a)/8000, "Sum the squared losses for events and non-events.",
             f"Event loss is ({20-a}/20)² and non-event loss is ({a}/20)². Weighting by {b}/20 and {20-b}/20 gives {b*(20-a)**2+(20-b)*a*a}/8000."),
            (f"Scores rank {a} positives at 0.51 above {b} negatives at 0.49. A team rounds every score to one decimal place. Explain the effect on AUC.",
             None, "Count strict wins and ties before and after rounding.",
             f"All {a*b} pairs initially rank correctly, so AUC is one. Rounding gives 0.5 for both scores, and half credit for each tie reduces AUC to 0.5."),
        )
    if key == "distance-and-features":
        return (
            (f"Two nonzero feature vectors are u and {a}u. Compare their cosine similarity with their Euclidean distance. Which ignores overall size?",
             None, "Factor the positive multiplier out of the norm.",
             f"The cosine is {a}‖u‖²/({a}‖u‖²) = 1. Euclidean distance is {a-1}‖u‖. Only cosine ignores this rescaling."),
            (f"Two records differ by {a} in feature one and {b} in feature two. Copy the first feature once as a third coordinate. Find the new squared Euclidean distance.",
             2*a*a+b*b, "Count the squared contribution of each coordinate.",
             f"The copied coordinate adds another {a*a}. The squared distance is {a*a} + {b*b} + {a*a} = {2*a*a+b*b}."),
            (f"Every point and query in {a} dimensions has the same vector subtracted from it. Can Euclidean nearest-neighbour identities change in exact arithmetic? Prove it, including ties.",
             None, "Compare the new difference vector with the old one.",
             f"For any of the {a} coordinates, (xᵢ − mᵢ) − (qᵢ − mᵢ) = xᵢ − qᵢ. All distances stay identical, including every tie."),
        )
    if key == "tree-splits":
        return (
            (f"Positive feature values take {a} distinct levels. Apply a logarithm before fitting a threshold split. Does this change which training partitions are possible? Explain.",
             None, "Consider the ordering and equality of adjacent levels.",
             f"Log is strictly increasing, so all {a-1} gaps between distinct levels still separate the same training groups. Numerical thresholds and predictions in empty gaps need not coincide."),
            (f"A feature has {a} distinct finite levels, each repeated {b} times. A split sends x ≤ t left. How many distinct partitions have two nonempty children?",
             a-1, "Tied values cannot be separated.",
             f"Only gaps between successive distinct levels matter. There are {a-1} such gaps irrespective of the {b} repetitions."),
            (f"Each binary input pair occurs {a} times. The label is one exactly when the two bits differ. Would a tree testing one bit per split and requiring a positive Gini gain at every split find a perfect solution? Justify.",
             None, "Compare the label balance before and after testing either single bit.",
             f"The parent is balanced and each child still has {a} cases of each label. The first gain is zero, so the tree stops. Allowing one zero-gain split then testing the other bit yields pure leaves."),
        )
    if key == "regularisation":
        return (
            (f"A design has {a} identical feature columns. Under squared loss plus {b} times the sum of squared coefficients, how are coefficients distributed for a fixed total? Show why.",
             None, "What happens if two unequal coefficients are replaced by their average?",
             f"Predictions depend only on the sum. Averaging unequal values lowers the penalty by {b}/2 times their squared difference. At the minimum each coefficient equals the total divided by {a}."),
            (f"An unbiased estimate X of the true level {a} has variance {a*b}. Which multiplier t on X gives minimum mean squared estimation error?",
             a/c, "Combine squared bias with the variance after scaling.",
             f"The error is {a*a}(1 − t)² + {a*b}t². Differentiating gives {2*a*c}t − {2*a*a}. Positive curvature makes the zero t = {a}/{c} the minimum."),
            (f"Each response rises by {a}. A linear model uses squared loss, an unpenalised intercept and ridge weight {b} on slopes. How does the optimum change? Prove it.",
             None, "Match the residuals in the old and new problems.",
             f"Adding {a} to the intercept restores every residual without touching the slope penalty. Reversing this shift maps every candidate back, so the optimal slopes stay unchanged."),
        )
    if key == "ensembles-and-variance":
        return (
            (f"Each of {a} models has mean signed error {b} (prediction minus target) on the same target. Can the equal-weight average eliminate this bias? Explain whether independence matters.",
             None, "Apply linearity of expectation.",
             f"The mean error is {a*b}/{a} = {b}. Independence could reduce variance, but the shared bias remains."),
            (f"Three binary classifiers err independently on a fixed case, each with probability {a/20}. Find the probability that majority vote is wrong.",
             a*a*(60-2*a)/8000, "Count exactly two errors and all three.",
             f"With p = {a}/20, the probability is 3p²(1 − p) + p³ = {a*a*(60-2*a)}/8000."),
            (f"Two unbiased forecasts have independent errors of variances {a} and {c}. Show which deserves greater weight in the minimum-variance weighted mean.",
             None, "Write weights w and 1 − w.",
             f"Variance is {a}w² + {c}(1 − w)². Differentiating and setting to zero gives w = {c}/{a+c} > 1/2 for the first forecast. Positive curvature confirms the minimum."),
        )
    if key == "cluster-starts":
        return (
            (f"Two k-means centres start at the same point for {a} observations. Ties always go to the first centre. What goes wrong in the update? Give a remedy.",
             None, "Count assignments to the second centre.",
             f"All {a} observations go to the first centre. The second has no mean to compute. If distinct locations exist, reseed it at a different observed location and reassign."),
            (f"A cluster on a line contains 0, {a} and {c}. Choose a centre from these points to minimise total absolute distance. What centre wins?",
             a, "Compare the distance sums at each candidate.",
             f"The sums in order are {a+c}, {c} and {b+c}. The minimum is attained at {a}, the median."),
            (f"All data and initial centres are multiplied by {a} before a fixed number of k-means iterations. Explain how assignments and squared-error sums change, assuming nonempty clusters and the same tie rule.",
             None, "Track both the assignment and the mean update.",
             f"Squared distances all gain factor {a*a}, preserving comparisons. Averages scale by {a}, so this repeats each iteration. Assignments match and the error sum scales by {a*a}."),
        )
    if key == "clusters-and-mixtures":
        return (
            (f"A two-component mixture has distinct component means {a} and {c} and weights 0.3 and 0.7. What changes if the component labels are swapped consistently? Explain the implication for comparing fits.",
             None, "Write the two weighted density terms in reverse order.",
             f"The same terms add to the same density. The mean reported for component one changes from {a} to {c}. Align labels before comparing components across fits."),
            (f"A mixture draws from a component of mean {a} with probability 0.25 and one of mean {a+4*b} otherwise. Find its mean.",
             a+3*b, "Condition on the chosen component.",
             f"Weight the means by the component probabilities. The result is ({a} + 3 × {a+4*b})/4 = {a+3*b}."),
            (f"Two components both follow N({a}, 1). Can unlabelled observations identify whether the first weight is 1/{b} or 1/{c}? Justify.",
             None, "Factor out the common density.",
             f"For either weight w the density is wf + (1 − w)f = f. The two weights give identical likelihoods even with arbitrarily many observations from this mixture."),
        )
    if key == "mixture-update":
        return (
            (f"One Gaussian component gets zero total responsibility across {a} observations. Which ordinary mean update fails, and what happens to its fitted mixture weight?",
             None, "Inspect the denominator in the weighted mean.",
             f"Every responsibility is zero. The mean update becomes 0/0, while the weight updates to 0/{a} = 0. Remove or reinitialise the component before continuing."),
            (f"Among {c} observations, {a} assign responsibility 0.75 to a component and {b} assign 0.25. Find its updated mixture weight in ordinary maximum-likelihood EM.",
             (3*a+b)/(4*c), "Divide the effective count by the sample size.",
             f"The fractional count is (3 × {a} + {b})/4. The new weight is {3*a+b}/{4*c}."),
            (f"A Gaussian mixture fitted to {a} real observations holds one broad component and its positive weight fixed. It centres another component of fixed positive weight on one observation. What risk arises as the second variance tends to zero?",
             None, "Compare the density at the captured point with the contributions elsewhere.",
             f"The narrow density at its mean grows like 1/σ. The broad component keeps the other {a-1} likelihood factors bounded away from zero. The likelihood diverges, motivating a variance floor."),
        )
    if key == "density-and-alerts":
        return (
            (f"A nonnegative measurement of {a} is smoothed by a uniform kernel of half-width {c}. Explain how much probability it places outside the physical range.",
             None, "Locate the left edge and divide the length below zero by the full width.",
             f"The left edge is −{b}. The kernel is constant over length {2*c}, so {b}/{2*c} of its mass lies below zero."),
            (f"A symmetric triangular kernel has support from −{a} to {a} and zero height at its ends. Find the peak height needed for unit mass.",
             1/a, "Use the area of a triangle.",
             f"With height h the area is {2*a}h/2. Equating this to one gives h = 1/{a}."),
            (f"An alert fires when a one-dimensional density estimate lies below 0.01. Every measurement and bandwidth is multiplied by {a}. How should the threshold change to preserve decisions? Explain.",
             None, "Conserve probability on corresponding intervals.",
             f"Widths grow by {a}, so densities shrink by the same factor to keep areas fixed. Use threshold 0.01/{a} at the transformed points."),
        )
