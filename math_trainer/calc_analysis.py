"""Additional calculations for calculus, probability, optimisation and dynamics."""

AUDIT = {
    "limits": ("Scale a sine limit", "Rationalise a radical"),
    "derivative": ("Evaluate a polynomial slope", "Recover input from slope"),
    "chain-rule": ("Rate along a path", "Recover inner rate"),
    "taylor-error": ("Lower endpoint from third derivative", "Infer required curvature"),
    "level-sets": ("Find a contour ordinate", "Intersect a tangent with an axis"),
    "curvature": ("Directional second derivative", "Bound a mixed entry for semidefiniteness"),
    "shared-gradients": ("Differentiate tied factors", "Recover missing branch slope from update"),
    "integral": ("Integrate a linear rate", "Recover a constant from area"),
    "change-of-variables": ("Area under a linear map", "Integrate a transformed coordinate"),
    "fields": ("Closed work on a triangle", "Outward flux of a rectangle"),
    "potential-work": ("Endpoint potential difference", "Enforce matching cross derivatives"),
    "outcome-mass": ("Fraction of favourable sectors", "Normalise relative masses"),
    "event-dependence": ("Condition on a negative test", "Minimum possible overlap"),
    "finite-sampling": ("Matching colours without replacement", "Expected sample count"),
    "bayes": ("Precision from alert counts", "Recover total from precision"),
    "conditional-means": ("Mean on a triangular slice", "Recover missing group mean"),
    "count-models": ("Binomial point probability", "Recover success chance from moments"),
    "success-counts": ("Mean time to several successes", "Variance of first success time"),
    "rare-counts": ("Exact chance of one rare event", "Variance change under Poisson approximation"),
    "waiting-times": ("Residual exponential survival", "Infer competing rate"),
    "hazard": ("Conditional failure over an interval", "Accumulate piecewise hazard"),
    "normal-scores": ("Convert score to reading", "Recover variance from score"),
    "order-statistics": ("Minimum before deadline", "Mean uniform minimum"),
    "transformed-variables": ("Probability under folding", "Median under monotone map"),
    "sums-of-variables": ("Triangle probability for continuous sum", "Count discrete pairs at fixed sum"),
    "ratios": ("Area under a ratio threshold", "Mean reciprocal with two masses"),
    "gaussian-radius": ("Annulus probability", "Mean squared distance with drift"),
    "sums-and-variation": ("Variance of a difference", "Infer covariance from sum variance"),
    "averages-and-approximation": ("Standard error", "Pool unequal batches"),
    "shared-noise": ("Variance of a clustered mean", "Infer shared variance from covariance"),
    "tail-bounds": ("Markov upper bound", "Sharp lower bound from bounded support"),
    "intervals": ("Mean interval margin", "Sample size for precision"),
    "covariance-and-prediction": ("Linear denoising gain", "Centre an affine predictor"),
    "gaussian-conditioning": ("Conditional Gaussian mean", "Infer squared correlation"),
    "flat-extrema": ("Attain a boundary lower bound", "Optimise a double well"),
    "convexity": ("Tangent gap", "Minimum convexifying penalty"),
    "constraints": ("Split a fixed total under quadratic costs", ""),
    "gradient-step": ("Step on quadratic loss", "Infer the applied gradient"),
    "penalty-step": ("Change loss scaling before an update", "Infer shrinkage strength"),
    "ode-modes": ("Recover initial state around equilibrium", "Infer decay constant"),
    "oscillators": ("Critical damping", "Infer stiffness from period"),
    "jordan-chains": ("Iterate a shear", "Expand a shifted nilpotent cube"),
    "sampled-feedback": ("Propagate held commands", "Infer sampled gain"),
    "pid-control": ("Backward derivative term", "Bumpless integral reset"),
    "control-effort": ("Minimum tracking cost", "Infer effort penalty"),
    "local-linearisation": ("Product linearisation error", "Infer input from tangent prediction"),
}


def extra(key, n):
    if key == "limits":
        return (
            (f"Find the limit of (x² − {n*n})/(x − {n}) as x approaches {n}.", 2*n, "Factor the numerator.", f"Off the hole the quotient is x + {n}, approaching {2*n}."),
            (f"As x grows without bound, where does ({2*n}x² + 3)/(2x² − 1) tend?", n, "Scale by the highest power.", f"Divide by x². The constant terms vanish after scaling, leaving {2*n}/2."),
            (f"Find the right limit of ({n+2}|x| − x)/x at zero.", n+1, "Fix the side first.", f"For x positive, |x|/x is one. Subtract one from {n+2}."),
            (f"Set f(1) to make f continuous if f(x) = {n}x + 2 + x² sin(1/(x−1)) × (x−1) elsewhere.", n+2, "Bound the oscillatory part.", f"Its magnitude is at most x²|x−1|, tending to zero. The remaining terms tend to {n+2}."),
            (f"Along y = {n}x², find the limit of y/(x² + y) at the origin.", n/(n+1), "Substitute before taking limits.", f"Cancel x² to obtain {n}/{n+1} along this path."),
            (f"Find the largest radius r such that |x−2| < r guarantees |3x−6| < {3*n}.", n, "Factor the output error.", f"Distances triple, so the sharp radius is {3*n}/3."),
        )
    if key == "derivative":
        return (
            (f"Find the derivative of (x + {n+1})/(x + 1) at zero.", -n, "Differentiate the reciprocal term.", f"The ratio equals 1 + {n}/(x+1), with slope {-n} at zero."),
            (f"Find the slope of x sin(x) at {2*n}π radians, divided by π.", 2*n, "Differentiate both factors.", f"At a full turn sin vanishes and cos is one. The slope is {2*n}π."),
            (f"Find the second derivative of x³ − 2x at x = {n}.", 6*n, "Differentiate twice.", f"The first derivative is 3x² − 2 and the second is 6x, giving {6*n}."),
            (f"At x = 2 a tangent passes through (2,5) with slope {n}. Find its vertical intercept.", 5-2*n, "Extend the line back to zero.", f"Subtract twice the slope from five to get {5-2*n}."),
            (f"A differentiable increasing function has derivative 1/{n+1} at 3 and value 8 there. Find its inverse slope at 8.", n+1, "Differentiate the identity after composition.", f"The slopes multiply to one. Invert 1/{n+1}."),
            (f"Find a so 2ax for x ≤ 0 joins exp({n+1}x) − 1 for x > 0 differentiably at zero.", (n+1)/2, "Match one-sided slopes.", f"Values agree at zero. The right slope is {n+1}exp(0), so 2a must match it."),
        )
    if key == "chain-rule":
        return (
            (f"Find the slope of ln(1 + {n}x²) at x = 1.", 2*n/(1+n), "Divide the inner slope by the inner value.", f"The inner value is {n+1} and its slope is {2*n}. Take their ratio."),
            (f"At zero, u = 2, u′ = {n}, u″ = 1. Find the second derivative of u² there.", 2*n*n+4, "Differentiate 2uu′.", f"Use 2(u′)² + 2uu″ = {2*n*n} + 4."),
            (f"Find dy/dx on x² + y² = {n*n+1} at ({n},1).", -n, "The total derivative of the level is zero.", f"Divide 2x + 2y y′ = 0 by 2y to obtain y′ = {-n}."),
            (f"Let z = f(x,t) for differentiable f, with x = 2t. At t = 1 the total rate of z is {3*n+5}, with partial derivative in x of {n+1}. Find the partial derivative in t at fixed x.", n+3, "Remove transport through x.", f"Subtract twice the spatial slope {n+1} from {3*n+5}."),
            (f"A path obeys dx/dt = 2 and dy/dt = {2*n+4}. Find its slope dy/dx.", n+2, "Eliminate time locally.", f"Divide the vertical speed {2*n+4} by two."),
            (f"A two-stage map first applies matrix rows (1,2), ({n},1), then reads out with row (3,−2). Find the derivative in the first input.", 3-2*n, "Track the first column through the readout.", f"Multiply (3,−2) by (1,{n}) to obtain {3-2*n}."),
        )
    if key == "taylor-error":
        return (
            (f"At zero f = 1, f′ = 2 and f″ = {2*n}. Find the quadratic Taylor estimate at 2.", 5+4*n, "Include the factorial.", f"The terms are 1, 4 and {n} × 4."),
            (f"At the expansion point the fifth derivative is {120*n}. Find the coefficient of the fifth power of the offset.", n, "Use factorial scaling.", f"Divide {120*n} by 5! = 120."),
            (f"Find the exact signed error (true minus estimate) of the tangent prediction for x³ at x = {n+1}, expanding about 1.", (n+1)**3-1-3*n, "Subtract the full tangent line.", f"The estimate is 1 + 3 × {n}. Subtract it from {(n+1)**3}."),
            (f"A Taylor remainder bound scales as the fourth power of step length. It is {16*n} at step 2. What is it at step 1 with the same derivative bound?", n, "Keep the constant fixed.", f"Halving the step divides the bound by 16, giving {n}."),
            (f"A linear approximation has error bound h²/2. What largest positive h keeps this bound at most {n*n/2}?", n, "Invert the quadratic.", f"The boundary is h² = {n*n}. Take the positive root."),
            (f"The Taylor series of f at zero starts with 2 + 3x + {n+1}x³. Find the limit of (f(2x) − 2 − 6x)/x³ at zero.", 8*(n+1), "Track the first surviving order.", f"The cubic term is {n+1} times (2x)³. Dividing by x³ gives {8*(n+1)} in the limit."),
        )
    if key == "level-sets":
        return (
            (f"For f = x² + 3y, find the gradient magnitude squared at ({n},2).", 4*n*n+9, "Compute the normal vector.", f"The gradient is ({2*n},3). Sum its squared entries."),
            (f"Find the enclosed area divided by π for x²/4 + y² = {n}.", 2*n, "Identify the semiaxes.", f"Their product is 2√{n} × √{n} = {2*n}."),
            (f"Find the minimum level of (x−2)² + (y+3)² meeting x = {n+2}.", n*n, "Move to the closest point on the line.", f"Choose y = −3, leaving horizontal distance squared {n*n}."),
            (f"How far apart are the parallel contours 3x + 4y = 2 and 3x + 4y = {5*n+2}?", n, "Normalise the common normal.", f"The level gap is {5*n}. Divide by the normal length five."),
            (f"At (1,2) a contour of ax + y² has slope −{n}. Find a.", 4*n, "Differentiate along the contour.", f"Use a + 2y y′ = 0 to get a = 4 × {n}."),
            (f"Two points ({n},1) and (0,2) share a level of x² + ay. Find a.", n*n, "Equate the two readings.", f"The equation {n*n} + a = 2a gives a = {n*n}."),
        )
    if key == "curvature":
        return (
            (f"For f = {n}x²y + y³ find f_xy at (2,1).", 4*n, "Differentiate once in each variable.", f"First get {2*n}xy in x. Differentiating in y gives {2*n}x."),
            (f"The Hessian has diagonal 10,10 and mixed entry {n}. Find the smallest second derivative over unit directions.", 10-n, "Use eigenvectors (1,1) and (1,−1).", f"The eigenvalues are 10 ± {n}. Take the smaller."),
            (f"At a stationary point the Hessian is diag({n},2). Find the quadratic Taylor change for displacement (2,1).", 2*n+1, "Use half the quadratic form.", f"The change is ({4*n} + 2)/2."),
            (f"A real symmetric Hessian has trace {n+7} and eigenvalue 4. In two dimensions find its determinant.", 4*(n+3), "Use both spectral identities.", f"The missing eigenvalue is {n+3}. Multiply it by four."),
            (f"The second derivative along (1,1) is {2*n+6}, using that exact velocity. The Hessian trace is six. Find the mixed derivative.", n, "Expand the quadratic form.", f"The two mixed contributions total {2*n}. Divide by two."),
            (f"Along a curved path the Hessian term in the second time derivative is {n}. The gradient is (2,3) and acceleration (1,2). Find the total second derivative.", n+8, "Include the acceleration contribution.", f"Add the gradient dotted with acceleration, 2 + 6, to {n}."),
        )
    if key == "shared-gradients":
        return (
            (f"A shared feature feeds two outputs with local derivatives 2 and −3. Their loss sensitivities are {n} and 1. Find the feature sensitivity.", 2*n-3, "Combine downstream paths.", f"Sum the two products {2*n} and −3."),
            (f"One weight w predicts w and 2w. At w = {n} find the derivative of half the sum of squared errors against targets 1 and 3.", 5*n-7, "Weight each residual by its local slope.", f"Add ({n} − 1) to twice ({2*n} − 3)."),
            (f"An embedding row occurs {n+1} times with scalar gradient 2 each time in a summed loss. A regulariser separately contributes −1. Find the total gradient.", 2*n+1, "Count all uses but only one penalty.", f"Sum {n+1} copies of two and subtract one."),
            (f"At z = 2, z is shared by z² and {n}z. Find a making z² + a × {n}z stationary there.", -4/n, "Balance path derivatives.", f"Set 4 + {n}a = 0, giving a = −4/{n}."),
            (f"At (1,−1) the gradient of f is ({n},2). Find the derivative of f(w,−w) at w = 1.", n-2, "Account for the sign of the second use.", f"Project the gradient onto (1,−1), giving {n} − 2."),
            (f"Two batch mean gradients for a shared bias are {3*n} and 3, from groups of sizes 2 and 4. Find the combined example mean gradient.", n+2, "Weight by group size.", f"The gradient sum is {6*n} + 12. Divide by six."),
        )
    if key == "integral":
        return (
            (f"Find the integral of |x| from −{n} to 2.", (n*n+4)/2, "Split at the sign change.", f"Two triangular areas add to ({n*n} + 4)/2."),
            (f"Find the average value of x² on [0,{3*n}].", 3*n*n, "Divide area by width.", f"The area is {(3*n)**3}/3. Divide by {3*n}."),
            (f"Find the derivative at x = {n} of the integral of t² from 1 to 2x.", 8*n*n, "Use the upper endpoint speed.", f"The derivative is twice (2x)², giving {8*n*n}."),
            (f"The integral of 2x from zero to a positive b is {n*n}. Find b.", n, "Use the area of a triangle.", f"The area is b², so b = √{n*n}."),
            (f"On [0,2], the integral of f is {n}, and on [1,3] it is 5. On [1,2] it is 2. Find the integral from 3 to 0.", -n-3, "Remove the overlap and reverse direction.", f"Forward area is {n} + 5 − 2. Negate it."),
            (f"Integrate {n+1}/x² from 2 to infinity.", (n+1)/2, "Take a limit at the upper endpoint.", f"The primitive −{n+1}/x tends to zero and starts at −{n+1}/2."),
        )
    if key == "change-of-variables":
        return (
            (f"For x = u² and y = uv find the area scale at u = {n}, v = 2.", 2*n*n, "Differentiate both coordinates.", f"The triangular Jacobian has diagonal {2*n}, {n}. Multiply them."),
            (f"Integrate x²+y² over the disk centred at zero of radius {n}, then divide by π.", n**4/2, "Include the polar area factor.", f"The radial integral of r³ is {n**4}/4. Multiply by two after cancelling π."),
            (f"An annular sector has radii 1 and {n+1}, with angle one radian. Find its area.", ((n+1)**2-1)/2, "Subtract inner sector area.", f"Integrate r from 1 to {n+1} for one radian, giving ({(n+1)**2} − 1)/2."),
            (f"A planar linear map triples one axis and scales the other by positive b. An area of 2 becomes {6*n}. Find b.", n, "Area scales by the absolute determinant.", f"Solve 2 × 3b = {6*n}."),
            (f"Take u = x + y, v = x − y. What original area maps to a rectangle with sides {n} and 6?", 3*n, "Use the inverse area factor.", f"The forward determinant is −2. Divide {6*n} by two."),
            (f"Density {2*n} per unit area is transported by (x,y) = (2u,−4v). Find the new density.", n/4, "Preserve mass under stretching.", f"Each area grows eightfold. Divide {2*n} by eight."),
        )
    if key == "fields":
        return (
            (f"For F = (x²y,3y), find divergence at ({n},2).", 4*n+3, "Sum the corresponding partial derivatives.", f"Use 2xy + 3 = {4*n+3}."),
            (f"Find the scalar curl ∂Q/∂x − ∂P/∂y of (P,Q) = (2y,x²) at ({n+2},1).", 2*n+2, "Measure local rotation.", f"Subtract two from 2x = {2*n+4}."),
            (f"Find the work of (y,x) on r(t) = (t,t²) from t = 0 to {n}.", n**3, "Dot with the path velocity.", f"Integrate t² + 2t² to get {n}³."),
            (f"A smooth planar field has constant scalar curl 3. Its clockwise circulation around a simple loop is −{3*n}. Find the enclosed area.", n, "Check the orientation in Green’s theorem.", f"Clockwise work is −3 times area. Divide −{3*n} by −3."),
            (f"A straight fence from (0,0) to (3,4) has right unit normal (4,−3)/5. Find flux of ({n},2) through it toward that normal.", 4*n-6, "Multiply normal component by length.", f"Length five cancels the normal denominator, giving {4*n} − 6."),
            (f"Find a making (ax,−{n}y,−2z) divergence-free.", n+2, "Impose zero net local expansion.", f"Set a − {n} − 2 = 0."),
        )
    if key == "potential-work":
        return (
            (f"Potential φ = x²y + {n}y² generates F = ∇φ. Find its vertical component at (2,1).", 4+2*n, "Differentiate in y.", f"Use x² + {2*n}y = {4+2*n}."),
            (f"At the start φ = {n} and at the finish φ = 10. Find work of −∇φ.", n-10, "Track the minus sign.", f"Work is initial minus final potential, {n} − 10."),
            (f"F = ∇φ has φ = x² + g(y) and second component {2*n}y. If g(0) = 2 find g(2).", 4*n+2, "Integrate the missing derivative.", f"g(y) = {n}y² + 2. Substitute two."),
            (f"A conservative field does work {n} from A to B and −3 from B to C. Find the work from C to A.", 3-n, "Close the loop.", f"The three works sum to zero. Negate {n} − 3."),
            (f"F = ∇φ is (3,4) at a point. How fast does φ change per second at velocity ({n},−1)?", 3*n-4, "Use the gradient along the path.", f"Dot the two vectors to get {3*n} − 4."),
            (f"The planar field (−y,x)/(x²+y²) surrounds a hole. Find its work divided by π over {n} counterclockwise turns of the unit circle centred at zero.", 2*n, "Parametrise by angle.", f"The field equals the unit tangent there. The total length is {2*n}π."),
        )
    if key == "outcome-mass":
        return (
            (f"Disjoint events have probabilities 0.1 and {n/10}. What probability lies outside both?", (9-n)/10, "Use the complement.", f"Subtract their sum {(n+1)/10} from one."),
            (f"A die shows 1 with probability {n/10}, otherwise 3. Find its expected score.", (30-2*n)/10, "Weight each value.", f"Start at three and deduct two times {n/10}."),
            (f"Two events have probabilities 0.5 and 0.4 with overlap {n/20}. Find the probability of exactly one.", (9-n)/10, "Exclude the overlap twice.", f"Subtract {n/10} from 0.9."),
            (f"A discrete CDF jumps from 0.1 to {(n+1)/10} at four. Find the mass at four.", n/10, "Measure the jump.", f"Subtract 0.1 from {(n+1)/10}."),
            (f"Odds in favour of winning are {n} to 2. Find the winning probability.", n/(n+2), "Include both kinds of outcomes.", f"The winning share is {n}/{n+2}."),
            (f"A fair coin selects a wheel. One wheel always wins and the other wins with chance {n/10}. Find the total win chance.", (10+n)/20, "Partition by wheel.", f"Average one and {n/10}."),
        )
    if key == "event-dependence":
        return (
            (f"Independent A and B have probabilities {n/10} and 0.4. Find their joint probability.", n/25, "Factor the joint law.", f"Multiply {n/10} by 0.4."),
            (f"P(A) = 0.5 and P(B|A) = {n/10}. Find P(A without B).", (10-n)/20, "Complement within A.", f"Take half of {(10-n)/10}."),
            (f"Both events have probability 0.5 and overlap {n/20}. Find the covariance of their indicators.", (n-5)/20, "The indicator product records overlap.", f"Subtract 0.25 from {n/20}."),
            (f"Across 100 equally likely records, A occurs 20 times and A with B occurs {2*n} times. Under independence how many records have B?", 10*n, "Equate conditional and marginal frequencies.", f"Scale the joint count {2*n} by 100/20."),
            (f"Mutually exclusive events have probabilities 0.2 and {n/10}. Find the chance of the second given that the first did not happen.", n/8, "Restrict the sample space.", f"Divide {n/10} by 0.8."),
            (f"P(A) = 0.9 and P(B) = {n/10}. What largest possible value can P(A|B) − P(B|A) take?", (9-n)/9, "Maximise the common numerator.", f"Nest B inside A to get 1 − {n}/9."),
        )
    if key == "finite-sampling":
        return (
            (f"From {n+3} distinct items choose two without order. How many different samples exist?", (n+3)*(n+2)//2, "Remove ordering.", f"Divide {n+3} × {n+2} by two."),
            (f"A random permutation of 10 cards contains {n} marked ones. Given a marked first card, find the chance the second is marked.", (n-1)/9, "Remove the known card.", f"There are {n-1} marked among nine left."),
            (f"Choose a uniform subset of {n+1} out of ten distinct labels. Find the probability both labels A and B appear.", (n+1)*n/90, "Condition on A being included.", f"Multiply {n+1}/10 by {n}/9."),
            (f"Among 12 items, {n} are good. How many distinct items must you inspect to guarantee one good item?", 13-n, "Allow all bad items first.", f"Pass {12-n} bad items and take one more."),
            (f"How many ways can two distinct prizes be assigned among {n+2} people with no repeat winner?", (n+2)*(n+1), "Keep the prize order.", f"Multiply {n+2} by {n+1}."),
            (f"A simple random sample of {n} from 10 is taken without replacement. What factor multiplies the with-replacement variance of its mean for a nonconstant population?", (10-n)/9, "Use the finite population correction for variance.", f"The remaining count {10-n} is divided by population size minus one, nine."),
        )
    if key == "bayes":
        return (
            (f"Prior odds A against B are {n} to 2. Evidence is four times as likely under A. Find posterior odds A against B as a ratio.", 2*n, "Update odds multiplicatively.", f"Multiply {n}/2 by four."),
            (f"A condition has prevalence {n/10}. Test sensitivity is 0.9 and false alarm rate 0.1. Find the marginal positive probability.", (10+8*n)/100, "Split by condition.", f"Use 0.1 + (0.9 − 0.1) × {n/10}."),
            (f"A screening test detects every case. Prevalence is 0.1 and positive predictive value is 10/{10+n}. Find the false positive rate among healthy people.", n/90, "Construct counts for 100 people.", f"Ten true positives require {10+n} total positives. Divide {n} false positives by 90 healthy people."),
            (f"Prior odds are 1 to 3, posterior odds {n} to 1 in the same direction. Find the likelihood ratio.", 3*n, "Undo the prior.", f"Divide {n} by 1/3."),
            (f"A test detects all cases and flags one tenth of healthy people. What prevalence yields posterior odds {n} to 1 of illness after a positive?", n/(10+n), "Convert back through the positive likelihood ratio.", f"Divide the odds by ten, then normalise {n} to 10 into a probability."),
            (f"Under each of the only two hypotheses A and B, two results are independent. The results have likelihood ratios 2 and {n+1} for A versus B. Starting with equal odds for these two alternatives, find posterior P(B).", 1/(2*n+3), "Combine evidence then take the opposite share.", f"Updated odds A to B are {2*n+2} to one. B takes 1/{2*n+3}."),
        )
    if key == "conditional-means":
        return (
            (f"Within a selected group, Y equals 2 with probability {n/10} and 7 otherwise. Find its conditional mean.", (14-n)/2, "Average only within the group.", f"Start at seven, subtract 5 × {n/10}."),
            (f"Given X, the mean of Y is 2X + 1. Find E[Y] if E[X] = {n}.", 2*n+1, "Average the conditional mean.", f"Use linearity to get 2 × {n} + 1."),
            (f"The conditional mean of Y at X = 2 is {n} and conditional variance is 4. Find E[Y² | X = 2].", n*n+4, "Undo centring.", f"Add the squared mean {n*n} to four."),
            (f"The conditional mean is 10. Under squared loss how much excess conditional risk comes from predicting {10+n}?", n*n, "The centred residual averages to zero.", f"Only the squared bias remains, {n}²."),
            (f"Two equally likely groups have means 0 and {2*n} and each has variance 3. Find total variance.", 3+n*n, "Separate within and between groups.", f"The means differ from the grand mean by ±{n}. Add {n*n} to three."),
            (f"X is uniform on [0,20]. If E[X | X > a] = {10+n} with 0 < a < 20, find a.", 2*n, "Average the remaining endpoints.", f"Set (a + 20)/2 equal to {10+n}."),
        )
    if key == "count-models":
        return (
            (f"Each of {n} independent bits is equally likely to be zero or one. Find the probability of at least one bit equal to one.", 1-2**(-n), "Exclude the all-zero string.", f"One of {2**n} equiprobable strings is excluded."),
            (f"Find the variance of the count of heads in {4*n} independent fair tosses.", n, "Sum Bernoulli variances.", f"Each variance is 1/4. Multiply by {4*n}."),
            (f"For {n+2} independent trials with success probability 0.5, find the ratio P(two successes)/P(one success).", (n+1)/2, "Cancel common sequence probabilities.", f"The combination counts divide to give {n+1}/2."),
            (f"A binomial count has success probability 0.25 and mean {n}. Find the number of trials.", 4*n, "Undo the mean formula.", f"Divide {n} by 0.25."),
            (f"For {n+3} independent trials with success chance 0.5 find the expected number of unordered pairs of successful trials.", (n+3)*(n+2)/8, "Use a success indicator per pair.", f"Each of {(n+3)*(n+2)//2} pairs succeeds with probability 0.25. Multiply and sum."),
            (f"A machine reports a count of successes from {n+1} independent trials with probability 0.75 each. Find the expected number of failures.", (n+1)/4, "Switch the counted outcome.", f"Multiply {n+1} by the failure rate 0.25."),
        )
    if key == "success-counts":
        return (
            (f"Toss a fair coin independently until heads. Find the probability of waiting beyond toss {n}.", 2**(-n), "Count initial failures.", f"All {n} tosses must be tails, chance 1/{2**n}."),
            (f"Independent attempts have success probability 1/{n+1}. How many failures are expected before the first success?", n, "Exclude the successful attempt.", f"The expected total is {n+1}, so subtract one."),
            (f"With independent fair tosses, how many sequences end at toss {n+2} with the second head appearing there?", n+1, "Fix the last toss.", f"Place the first head in any of {n+1} positions."),
            (f"Given {n} initial failures, what is the expected absolute trial index of the first success with independent success chance 0.25 per trial?", n+4, "Restart the waiting clock.", f"Add four expected additional trials to {n}."),
            (f"The mean trial count to the third success is {3*n+3} for independent identical attempts. Find the success probability.", 1/(n+1), "Invert the sum of three waiting means.", f"Divide three by {3*n+3}."),
            (f"With independent fair tosses find the variance of the number of attempts through head number {n}.", 2*n, "Separate independent waiting intervals.", f"Each geometric variance is 0.5/0.25 = 2. Sum {n} copies."),
        )
    if key == "rare-counts":
        return (
            (f"Poisson events arrive at {3*n} per hour. Find the expected count in 20 minutes.", n, "Match time units.", f"A third of an hour gives {3*n}/3 events on average."),
            (f"A Poisson count has mean {2*n}. Find P(count = 2) divided by P(count = 1).", n, "Cancel the exponential factor.", f"The remaining ratio is {2*n}/2."),
            (f"Independent Poisson counts have means {n} and 3. Find the negative natural log probability that both vanish.", n+3, "Multiply the two zero probabilities.", f"The exponents add to −{n+3}. Negate this log."),
            (f"Defects occur independently with probability 0.002 per item. How many items give a mean of {n} defects?", 500*n, "Use the mean count.", f"Divide {n} by 0.002."),
            (f"Poisson arrivals have mean 10 per day. Each is independently marked with probability {n/10}. Find the daily marked count variance.", n, "Identify the thinned distribution.", f"The marked count is Poisson with mean 10 × {n/10}. Its variance is the same."),
            (f"Independent Poisson counters have rates {n} and 10 per hour. Given exactly two events in an hour, what is the expected count from the first?", 2*n/(n+10), "Allocate observed events by rate share.", f"Each event has first-source probability {n}/{n+10}. Double it."),
        )
    if key == "waiting-times":
        return (
            (f"In a Poisson process at {n} events per minute, find the mean wait to event three in seconds.", 180/n, "Sum exponential means.", f"Convert 3/{n} minutes by multiplying by 60."),
            (f"Independent exponential clocks have rates {n} and 2 per hour. Find the mean time to the first ring in hours.", 1/(n+2), "Joint survival multiplies.", f"The minimum has rate {n+2}. Take its reciprocal."),
            (f"Interarrival times are independent exponentials of mean {n} seconds. Find the variance in seconds squared of the time to the fourth event.", 4*n*n, "Add variances of the four gaps.", f"Each variance is {n*n}, so multiply by four."),
            (f"An exponential wait has survival exp(−{2*n}) at two minutes. Find its rate per minute.", n, "Match exponents.", f"Two times the rate equals {2*n}."),
            (f"An exponential wait has mean {n+1} hours. Find its upper quartile in hours divided by ln 2.", 2*(n+1), "Set survival equal to a quarter.", f"The upper quartile is {n+1} ln 4. Use ln 4 = 2 ln 2."),
            (f"A homogeneous Poisson process has exactly one arrival in a ten-minute window. Find the conditional chance it occurs after minute {n}.", (10-n)/10, "Use uniformity within the window.", f"The remaining interval covers {10-n}/10 of the window."),
        )
    if key == "hazard":
        return (
            (f"At time two, density is {n/100} per hour and survival 0.2. Find hazard per hour.", n/20, "Condition the density on survival.", f"Divide {n/100} by 0.2."),
            (f"A lifetime has cumulative hazard {n}t². Find instantaneous hazard at t = 2.", 4*n, "Differentiate the cumulative hazard.", f"The derivative is {2*n}t. Substitute two."),
            (f"Two independent failure causes have constant hazards {n} and 3 per year. Find the mean time to failure in years.", 1/(n+3), "Combine competing hazards.", f"Total constant hazard is {n+3}. Invert it."),
            (f"Survival at year one is 0.9 and at year three is {n/10}. Find the probability of surviving to three given survival to one.", n/9, "Divide nested survival probabilities.", f"The surviving fraction is {n/10}/0.9."),
            (f"Hazard equals 2t for t ≥ 0. At what positive time does survival reach exp(−{n*n})?", n, "Match accumulated hazard.", f"Integrating gives t² = {n*n}. Take the positive root."),
            (f"A treatment multiplies a baseline hazard by {n+1} at all times. Untreated survival at one year is 0.5. Find treated survival then.", 2**(-n-1), "The cumulative hazard scales too.", f"Raise baseline survival to power {n+1}, giving 1/{2**(n+1)}."),
        )
    if key == "normal-scores":
        return (
            (f"X is normal with mean 5 and standard deviation 2. Find the standard score of 3X − 1 at value {14+6*n}.", n, "Transform both centre and spread.", f"The new mean is 14 and standard deviation six. Divide the deviation {6*n} by six."),
            (f"A standard normal variable exceeds a positive z with probability {n/20}. What probability lies between scores −z and z?", (10-n)/10, "Reflect the upper tail.", f"Remove two tails of size {n/20}."),
            (f"Independent normal readings have means {5*n+2} and 2, standard deviations 3 and 4. Find the standard score of zero for first minus second.", -n, "Add variances for independent differences.", f"The difference has mean {5*n} and standard deviation five. Standardising zero gives {-n}."),
            (f"A normal variable has median 12. Its quantile of order 0.9 is {12+n}. Find the quantile of order 0.1.", 12-n, "Reflect around the median.", f"Move {n} below 12."),
            (f"A normal density at a positive standard score z has ratio exp(−{n*n/2}) to its peak. Find z.", n, "Match the Gaussian exponent.", f"The ratio is exp(−z²/2). Thus z² = {n*n}."),
            (f"A raw score of 30 has standard score {n} in a population with standard deviation three. Find the population mean.", 30-3*n, "Undo the shift.", f"Subtract {n} standard deviations from 30."),
        )
    if key == "order-statistics":
        return (
            (f"For {n} independent uniform draws on [0,1], find the probability that the maximum is below 0.5.", 2**(-n), "Every draw must pass.", f"Multiply {n} copies of one half."),
            (f"Find the expected second smallest of nine independent uniform draws on [0,{10*n}].", 2*n, "Use equally spaced mean ranks.", f"Rank two has expected fraction 2/10 of the interval. Multiply by {10*n}."),
            (f"In a uniform random ordering of {n+2} distinct numbers, how likely is position one to hold the largest?", 1/(n+2), "Use exchangeability.", f"All {n+2} positions have equal probability."),
            (f"For two independent observations from one continuous CDF F, the probability both fall below t is {n*n/100:g}. Find F(t).", n/10, "Invert the maximum distribution.", f"Take the nonnegative square root of {n*n/100:g}."),
            (f"Three independent sensors each report below a threshold with probability {n/10}. How likely is the median to be below it?", (30*n*n-2*n**3)/1000, "Count at least two passes.", f"Add three ways for exactly two passes and one for three. With p = {n/10} this gives 3p² − 2p³."),
            (f"The minimum of independent unit-rate exponential waits has mean 1/{2*n}. How many waits are compared?", 2*n, "Recover the combined rate.", f"The minimum rate is the sum of rates. The reciprocal mean gives {2*n}."),
        )
    if key == "transformed-variables":
        return (
            (f"X is uniform on [0,1]. Find the density of {n+1}X + 1 at 2.", 1/(n+1), "Track the image length.", f"The image is uniform of length {n+1}, so density is 1/{n+1}."),
            (f"X has density 2x on [0,1]. Find P(√X ≤ {(n+1)/10}).", (n+1)**4/10000, "Square the threshold first.", f"The CDF is x² on the interval. Apply it at {(n+1)/10} squared."),
            (f"X equals ±1 with probability {n/20} each and zero otherwise. Find E[X²].", n/10, "Merge the two nonzero outcomes.", f"Both signs contribute one with total probability {n/10}."),
            (f"X is uniform on [−10,10]. Find the density of X² at {n*n}.", 1/(20*n), "Sum the two inverse Jacobian terms.", f"Both roots have slope magnitude {2*n} and input density 1/20. Add twice 1/{40*n}."),
            (f"X has variance {n}. Find the variance of 1 − 3X.", 9*n, "Translation leaves variance fixed.", f"Square the multiplier and multiply by {n}."),
            (f"X is uniform on [0,10]. Its display clips at {n}. What point mass is created at the cap?", (10-n)/10, "Count the interval collapsing to the cap.", f"The last {10-n} units out of ten all display {n}."),
        )
    if key == "sums-of-variables":
        return (
            (f"Independent counts are Poisson with means {n} and 4. Find P(sum = 1)/P(sum = 0).", n+4, "Identify the law of the sum.", f"The sum is Poisson. Its ratio at one versus zero equals its mean {n+4}."),
            (f"Two independent uniform variables on [0,10] are added. Find the density at sum {20-n}.", n/100, "Measure the overlap of shifted supports.", f"Overlap length is {n} and the density product is 1/100."),
            (f"Two independent Bernoulli variables have probabilities {n/10} and 0.2. Find the chance their sum is one.", (10+3*n)/50, "Separate which one succeeds.", f"Add 0.8 × {n/10} and 0.2 × {(10-n)/10}."),
            (f"Independent X and Y have lower support endpoints −2 and {n}, respectively. Find the lower support endpoint of 3X + Y.", n-6, "Positive weights preserve the lower ends.", f"Both lower endpoints can be approached together. Add −6 to {n}."),
            (f"Two independent nonnegative counts have sum zero with probability {n/20}. The first vanishes with probability 0.5. How likely is the second to vanish?", n/10, "Zero requires both counts to vanish.", f"Divide {n/20} by 0.5."),
            (f"A fair bit B is added to an independent uniform variable on [0,{n+1}]. Find the density of the sum at 0.5.", 1/(2*(n+1)), "Only one shifted interval reaches the point.", f"Only B = 0 contributes. Weight density 1/{n+1} by a half."),
        )
    if key == "ratios":
        return (
            (f"X is uniform on [0,1] and Y independently uniform on [1,2]. Find the upper support endpoint of {n+1}X/Y.", n+1, "Use support endpoints.", f"The largest support value occurs at X = 1 and Y = 1, giving {n+1}."),
            (f"Independent X and Y are uniform on [0,1]. Find P(X/Y > {n+1}).", 1/(2*(n+1)), "Restrict the denominator before integrating.", f"The favourable triangle has base 1/{n+1} and height one. Halve their product."),
            (f"For U = X/Y, V = Y find the absolute inverse Jacobian determinant at (2,−{n+1}).", n+1, "Write X and Y in terms of U,V.", f"X = UV, Y = V. The determinant V has magnitude {n+1}."),
            (f"X is uniform on [1,2]. Find E[({n}X + 2X²)/X].", n+3, "The numerator shares the denominator.", f"Cancel X then average {n} + 2X using E[X] = 1.5."),
            (f"Independent positive X and Y satisfy E[X²] = {n+2} and E[1/Y²] = 3. Find E[(X/Y)²].", 3*(n+2), "Factor moments of functions of independent variables.", f"Multiply {n+2} by three."),
            (f"X is uniform on [1,5]. Find the lower quartile of {2*n}/X.", n/2, "A decreasing map reverses ranks.", f"Use the upper quartile of X, four. Divide {2*n} by four."),
        )
    if key == "gaussian-radius":
        return (
            (f"A centred isotropic two-dimensional Gaussian has independent coordinates of variance {n}. Find the variance of squared radius.", 4*n*n, "Scale a chi-squared variable with two degrees of freedom.", f"The unit-scale variance is four. Multiply by {n}²."),
            (f"A vector has {n+4} independent standard normal components. Project onto the orthogonal complement of a fixed two-dimensional subspace. How many degrees of freedom does its squared projected length have?", n+2, "Rotate into an adapted orthonormal basis.", f"The components remain independent standard normals. Discard two and sum the remaining {n+2} squares."),
            (f"Independent Gaussian coordinates have means 1 and 2, standard deviations 2 and 3. Find squared standardised distance at ({2*n+1},5).", n*n+1, "Centre and scale separately.", f"The standardised coordinates are {n} and 1. Sum their squares."),
            (f"In a standard bivariate Gaussian, a centred disk leaves exp(−{n*n/2}) probability outside. Find its radius.", n, "Use the squared-radius survival law.", f"Set r²/2 = {n*n/2} and take the nonnegative root."),
            (f"For a standard isotropic Gaussian in the plane, find the probability of falling in a sector with vertex at the origin and angle {n}π/5 extending to infinity.", n/10, "Use rotational symmetry.", f"The angle covers {n}/10 of a full turn."),
            (f"An isotropic centred Gaussian in the plane has coordinate variance {(n+1)**2}. At what radius is its radial density maximal?", n+1, "Include the radial area factor.", f"The log derivative is 1/r − r/{(n+1)**2}. Its sign changes at {n+1}."),
        )
    if key == "sums-and-variation":
        return (
            (f"Independent observations each have variance 3. Find the variance of the sum of {n+2} observations.", 3*(n+2), "Cross covariances vanish.", f"Add {n+2} copies of three."),
            (f"X,Y have variances {n} and 10. Find Cov(X+Y,X−Y).", n-10, "Expand bilinearly.", f"Mixed covariances cancel, leaving {n} − 10."),
            (f"Centred X,Y have variances {n} and 4 and covariance 1. Find E[(2X+Y)²].", 4*n+8, "Include the cross term.", f"Add {4*n} + 4 + 4."),
            (f"X,Y have standard deviations {n} and 2. What is the largest possible standard deviation of their sum?", n+2, "Find the extremal correlation.", f"Perfect positive correlation attains the sum {n} + 2."),
            (f"Var(Y) = 10 and Cov(X,Y) = {n}. Which a minimises Var(X−aY) for finite variance X?", n/10, "Remove correlation with Y.", f"Set {n} − 10a = 0."),
            (f"Independent X and Y have identical variance. Their sum has variance {2*n}. Find Var(3X).", 9*n, "Split the sum variance equally.", f"Each variance is {n}. Scaling by three multiplies variance by nine."),
        )
    if key == "averages-and-approximation":
        return (
            (f"A sample of size {n+2} has mean 4. Adding one value 10 changes the mean by how much?", 6/(n+3), "Spread the deviation across the new batch.", f"Divide 10 − 4 by {n+3}."),
            (f"Independent observations have mean 5 and standard deviation 2. For a sample of 16, find the standard score of sample mean {5+n/2}.", n, "Standardise using the mean’s spread.", f"The standard error is 0.5. Divide the deviation {n/2} by it."),
            (f"An estimator of a fixed mean has bias 2 and variance {n}. Find its mean squared error.", n+4, "Separate bias and fluctuation.", f"Add squared bias four to {n}."),
            (f"By what factor must the independent sample size grow to reduce standard error by a factor {n+1} for identically distributed observations of positive finite variance?", (n+1)**2, "Use inverse square-root scaling.", f"Square {n+1}."),
            (f"Independent Bernoulli trials have success probability 0.2. A normal approximation estimates P(count ≤ {n}) for 100 trials. With continuity correction find the upper standard score.", (n-19.5)/4, "Move to the next half integer.", f"Subtract mean 20 from {n+0.5} and divide by standard deviation four."),
            (f"The mean of 10 observations was reported as 5. One value recorded as 2 should have been {n+2}. Find the corrected mean.", 5+n/10, "Adjust the old total.", f"Add {n} to 50 and divide by ten."),
        )
    if key == "shared-noise":
        return (
            (f"X = S + U and Y = S + V. Independent S,U,V have variances {n},1,2. Find Var(X+Y).", 4*n+3, "Group by underlying source.", f"The doubled S contributes {4*n}. Add one and two."),
            (f"Two readings share an offset and each adds independent noise of variance {n}. Find the variance of their difference.", 2*n, "Subtract before measuring variability.", f"The offset cancels and the noise variances sum to {2*n}."),
            (f"Two readings share an offset of variance {n} and each has private noise of variance {10-n}. All three sources are independent. Find their correlation.", n/10, "Normalise shared variance.", f"Each variance totals ten. Divide covariance {n} by ten."),
            (f"X = S + U and Y = {n+1}S + V. What weight on Y cancels S in X + wY?", -1/(n+1), "Set the shared coefficient to zero.", f"Solve 1 + {n+1}w = 0."),
            (f"Independent additive noise has variance 10 per reading, with an independent common offset variance {n}. Find the limiting variance of the mean as the reading count grows.", n, "Separate averaging from persistent noise.", f"The private term tends to zero, leaving {n}."),
            (f"Two readings measure one constant with a shared random offset and independent private noises of variances {n} and {10-n}, independent of the offset. Find w minimising variance of wX + (1−w)Y, with X first.", (10-n)/10, "The offset is unaffected by w.", f"Balance {n}w = {10-n}(1−w)."),
        )
    if key == "tail-bounds":
        return (
            (f"Variance is {n}. Find the Chebyshev bound on deviation from the mean by at least 4.", n/16, "Apply Markov to squared deviations.", f"Divide {n} by 4²."),
            (f"Independent readings each have variance {n}. Find the Chebyshev bound on the chance their average over 10 readings differs from its expectation by at least 2.", n/40, "First reduce the variance.", f"Divide {n} by ten, then by four."),
            (f"Events have probabilities 0.1 and {n/10}. Find the union bound on occurrence of either.", (n+1)/10, "No independence required.", f"Add 0.1 to {n/10}."),
            (f"A nonnegative variable has mean 2. What smallest threshold gives a Markov bound of at most 1/{n+1} for reaching it?", 2*(n+1), "Invert the bound.", f"Set 2/t = 1/{n+1}."),
            (f"The probability |X| ≥ 3 is {n/10}. What smallest possible E[X²] is compatible?", 9*n/10, "Place tail mass on the boundary.", f"Use mass {n/10} at three and the rest at zero. Each tail value costs at least nine."),
            (f"Chebyshev must bound P(|X−E[X]| ≥ {n}) by 0.25. What largest standard deviation is allowed?", n/2, "Use a ratio of squared distances.", f"The standard deviation may be half the threshold {n}."),
        )
    if key == "intervals":
        return (
            (f"A symmetric mean interval ranges from {n} to 12. Find its point estimate.", (n+12)/2, "Use symmetry.", f"Average the endpoints {n} and 12."),
            (f"A normal mean interval uses estimated standard error 2 and critical value {n/2}. At sample mean 10 find the lower endpoint.", 10-n, "Subtract the margin.", f"The margin is 2 × {n/2} = {n}."),
            (f"A normal sample has {n+3} observations. How many degrees of freedom does its usual one-sample t interval use?", n+2, "One degree estimates the mean.", f"Subtract one from {n+3}."),
            (f"A symmetric interval has total width {4*n} and standard error two. Find the critical multiplier.", n, "Width includes both tails.", f"Divide width {4*n} by twice the standard error."),
            (f"Each tail outside a central normal interval has probability {n/20}. What is its coverage?", (10-n)/10, "Remove both tails.", f"Subtract {n/10} from one."),
            (f"A mean difference uses independent sample means with standard errors {n} and 2. Find the squared margin with critical multiplier two.", 4*(n*n+4), "Add the two variances.", f"Multiply {n*n} + 4 by the squared critical value four."),
        )
    if key == "covariance-and-prediction":
        return (
            (f"Var(X) = 1, Var(Y) = 100 and Cov(X,Y) = {n}. Find minimum mean squared error predicting Y affinely from X.", 100-n*n, "Subtract the explained variance.", f"The fit explains {n}²/1. Remove this from 100."),
            (f"A fitted affine predictor has slope 2 and intercept −1. Find the residual, observed minus predicted, when X = {n}, Y = 5.", 6-2*n, "Include the intercept.", f"Subtract {2*n-1} from five."),
            (f"A prediction residual is Y − 3X. Given Cov(X,Y) = {n} and Var(X) = 4, find its covariance with X.", n-12, "Expand covariance linearly.", f"Subtract 3 × 4 from {n}."),
            (f"Correlation is {n/10}. What fraction of target variance is explained by optimal affine prediction using that single feature?", n*n/100, "Compare explained and total variance.", f"Square the correlation {n/10}."),
            (f"Best affine prediction of Y from X has slope 2. Var(X) = {n} and Var(Y) = 40. Find the reverse regression slope.", n/20, "Recover covariance first.", f"Covariance is {2*n}. Divide by 40."),
            (f"Centred predictors have covariance matrix with rows (2,1) and (1,2). Their covariances with a centred target are ({2*n+1},{n+2}). Find the first optimal squared-loss linear coefficient.", n, "Solve the two normal equations.", f"Twice the first equation minus the second gives 3w₁ = {3*n}."),
        )
    if key == "gaussian-conditioning":
        return (
            (f"Independent centred normal signal and noise have variances {n} and {20-n}. Find the conditional signal variance given their sum.", n*(20-n)/20, "Remove explained variance.", f"Subtract {n}²/20 from {n}."),
            (f"A jointly Gaussian pair has Var(X) = 2 and Cov(X,Y) = {n}. What coefficient a makes Y − aX independent of X?", n/2, "For joint Gaussians remove covariance.", f"Solve {n} − 2a = 0."),
            (f"A normal signal has mean 2 and variance 1. The signal plus independent standard normal noise is observed to be {2*n}. Find the posterior mean.", n+1, "Equal precisions give equal weights.", f"Average two and {2*n}."),
            (f"Conditional on X, Y is normal with mean 3 and variance {n}. Find E[Y² | X].", n+9, "Undo centring within the conditional law.", f"Add 3² to {n}."),
            (f"A centred jointly normal pair has regression slope −2 for Y given X. Which X gives conditional mean −{2*n}?", n, "Invert the conditional line.", f"Solve −2X = −{2*n}."),
            (f"A Gaussian prior variance is 1. Each independent unit variance Gaussian measurement of the same quantity given its true value adds one unit of precision. Find the posterior variance after {n} readings.", 1/(1+n), "Add precisions before inverting.", f"Total precision is {n+1}. Take its reciprocal."),
        )
    if key == "flat-extrema":
        return (
            (f"At zero, find the order of the first nonzero derivative of (1−cos x)^{n+1}.", 2*n+2, "Expand the base first.", f"The base starts with x²/2. Raising to power {n+1} gives leading order {2*n+2}."),
            (f"Evaluate the determinant of the Hessian of x² + y⁴ at (0,{n}).", 24*n*n, "Compute diagonal curvatures.", f"The diagonal entries are 2 and {12*n*n}, with zero mixed entry. Multiply."),
            (f"For f = (x−y²)² − {n+1}y⁶, find f along x = y² at y = 2.", -64*(n+1), "Follow the valley of the square.", f"The square vanishes, leaving −{n+1} × 64."),
            (f"How many distinct real global minima does the product of (x−j)² over integer j from 0 to {n} have?", n+1, "Locate every zero of a nonnegative product.", f"Each integer from zero through {n} gives a zero. Count both endpoints."),
            (f"For f = x² − {2*n}xy² + ay⁴, find the least a making the origin a local minimum.", n*n, "Complete the square in x.", f"After squaring x − {n}y² the remaining coefficient is a − {n*n}. It must be nonnegative along the valley."),
            (f"A flat loss is x⁴. By what factor does loss increase when a nonzero x is multiplied by {n+1}?", (n+1)**4, "Compare ratios of losses.", f"The x⁴ cancels, leaving {n+1} to the fourth power."),
        )
    if key == "convexity":
        return (
            (f"For f(x) = x², find the average of f(0) and f({2*n}) minus f({n}).", n*n, "Evaluate the chord at its midpoint.", f"The endpoint average is {2*n*n}. Subtract {n*n}."),
            (f"For f(x) = x⁴ + {n}x², find the greatest global lower bound on f″.", 2*n, "Minimise the curvature.", f"The curvature is 12x² + {2*n}, smallest at zero."),
            (f"Find the right derivative of max(2x, {n+2}x) at zero.", n+2, "Check the active branch for positive x.", f"The larger slope {n+2} controls the right side."),
            (f"A convex f has values 0 at zero and {2*n} at two. What smallest possible value can it have at four?", 4*n, "Secant slopes cannot decrease.", f"The next slope is at least {n}. A straight line attains {4*n}."),
            (f"Find the smallest a making ax² + {2*n}xy + y² convex on the plane.", n*n, "Test the two-dimensional quadratic form.", f"The determinant condition is a ≥ {n*n} with the y coefficient positive."),
            (f"At x = 0 which largest supporting slope is possible for {n} |x| + 3x?", n+3, "Use the upper endpoint of the subgradient interval.", f"Add the linear slope three to the right slope {n} of the absolute term."),
        )
    if key == "constraints":
        return (
            (f"Find the largest 3x + 4y on x² + y² ≤ {n*n}.", 5*n, "Align with the objective vector.", f"The vector length five times radius {n} is attainable by parallel alignment."),
            (f"Minimise (x−10)² on 0 ≤ x ≤ {n}. Find the minimum cost.", (10-n)**2, "Project the free optimum onto the interval.", f"The closest feasible point is {n}, leaving distance {10-n}. Square it."),
            (f"Minimise x² + y² subject to xy = {n}. Find the minimum value.", 2*n, "Use the square of the difference.", f"The sum equals (x−y)² + {2*n}. Take x = y = √{n}."),
            (f"Minimise x² with constraint x ≥ {n} using L = x² + λ({n}−x). Find the optimal multiplier.", 2*n, "The lower bound is active.", f"Stationarity requires λ = 2x at x = {n}."),
            (f"At (1,1) move tangent to {n}x + y = {n+1} with horizontal velocity 2. Find vertical velocity.", -2*n, "Differentiate the equality.", f"Vertical velocity cancels {n} × 2."),
            (f"Maximise xy over x,y ≥ 0 with x + 2y = {4*n}. Find optimal x.", 2*n, "Substitute the equality.", f"The concave quadratic x({4*n}−x)/2 peaks at {2*n}."),
            (f"Minimise x + 2y subject to x + y ≥ {n+2}, 0 ≤ x ≤ 2 and y ≥ 0. Find the minimum value.", 2*n+2, "Use the cheaper input first.", f"Take x = 2 and y = {n}. The cost is 2 + {2*n}."),
        )
    if key == "gradient-step":
        return (
            (f"At ({n},2), take one gradient descent step with rate 0.5 on loss (x+y)². Find the new y.", -n, "Include both coordinates in the gradient.", f"The y slope is {2*n+4}. Subtract half from two."),
            (f"On loss w²/2, start at {4*n} and take two descent steps of size 0.5. Find the final weight.", n, "Recompute after the first step.", f"Each step halves w. Divide {4*n} by four."),
            (f"A batch has scalar gradients {3*n}, 3 and −6. From weight zero, take a mean-gradient step of size two. Find the result.", 2-2*n, "Average before stepping.", f"The mean slope is {n-1}. Multiply by −2."),
            (f"Which gradient descent learning rate reaches the minimum of {n}w² in one step from any nonzero w?", 1/(2*n), "Set the contraction factor to zero.", f"The gradient is {2*n}w, requiring a reciprocal step of 1/{2*n}."),
            (f"A quadratic loss has constant Hessian diag(1,{n+1}). Find the supremum of positive constant step sizes giving gradient descent convergence from every start.", 2/(n+1), "Control the stiffest direction.", f"Each factor must have magnitude below one. The largest eigenvalue {n+1} gives boundary 2/{n+1}."),
            (f"At w = {n}, use gradient descent on w² with rate 0.25. How much does loss decrease?", 3*n*n/4, "Compare objective values rather than weights.", f"The weight halves. The loss drops by three quarters of {n*n}."),
        )
    if key == "penalty-step":
        return (
            (f"At w = {n}, data gradient is −3. Find the full gradient including penalty 2w².", 4*n-3, "Differentiate the penalty once.", f"Add 4 × {n} to −3."),
            (f"Minimise (w−{3*n})² + 2w² over real w. Find the optimum.", n, "Balance data and penalty slopes.", f"Set 6w − {6*n} = 0. Positive curvature ensures a minimum."),
            (f"Regularise only weights in a model with weight {n} and bias 4. Find the penalty value for half the squared penalised norm.", n*n/2, "Leave the bias out.", f"Halve the square of {n}."),
            (f"Find the smallest λ ≥ 0 making zero optimal for (w−{n})² + λ|w|.", 2*n, "Compare the slope at zero with the subgradient interval.", f"The data slope is −{2*n}. The interval must reach {2*n}."),
            (f"Reparametrise w = {n+1}v. Which coefficient on v² preserves the original penalty 2w²?", 2*(n+1)**2, "Substitute before collecting factors.", f"Square the scale {n+1} and double it."),
            (f"A pure penalty w² uses two gradient steps of size 0.25. Which initial weight leads to {n}?", 4*n, "Undo both shrinkage operations.", f"Each step halves the weight, so start at {4*n}."),
        )
    if key == "ode-modes":
        return (
            (f"For y′ = {3*n} − 3y find the equilibrium.", n, "Set the drift to zero.", f"Divide {3*n} by three."),
            (f"Two independent modes start at 4 and 2 with exponential rates −2 and {n}. Find their sum at t = ln 2.", 1+2**(n+1), "Propagate each mode separately.", f"The decaying term becomes one. The other becomes 2 × {2**n}."),
            (f"A scalar satisfies y′ + y = {n}exp(−t), y(0)=0. Find y(2) multiplied by exp(2).", 2*n, "Use an integrating factor.", f"The derivative of exp(t)y is {n}. Integrate for two units."),
            (f"A real two-state linear system has trace −{n+2} and eigenvalue −1. Find the other exponential rate.", -n-1, "Trace sums the rates.", f"Subtract −1 from −{n+2}."),
            (f"A mode starts at {2**n} and halves every three hours. How many hours until its value is one?", 3*n, "Count halvings.", f"It needs {n} halvings, each three hours."),
            (f"A stable mode y′ = −2y has total integral from zero to infinity of {n}. Find its initial amplitude.", 2*n, "Integrate the exponential decay.", f"Area equals half the initial amplitude. Double {n}."),
        )
    if key == "oscillators":
        return (
            (f"For x″ + 4x′ + {n+5}x = 0 at x = 1, x′ = −1 find x″.", -n-1, "Isolate acceleration.", f"The damping adds four and the spring contributes −{n+5}."),
            (f"An undamped oscillator has angular frequency 2, initial position zero and initial velocity {2*n}. Find amplitude.", n, "Match a sine solution.", f"The initial velocity equals twice its sine amplitude. Divide {2*n} by two."),
            (f"For x″ + 2x′ + {n*n+1}x = 0, find the damped angular frequency.", n, "Complete the characteristic square.", f"The roots satisfy (r+1)² = −{n*n}. Take the positive imaginary magnitude."),
            (f"A damped oscillation has envelope 5exp(−{n}t). Find the damping coefficient in x″ + dx′ + kx = 0.", 2*n, "Use the real part of conjugate roots.", f"The decay rate d/2 equals {n}."),
            (f"At an instant x′ = {n} in x″ + 3x′ + 4x = 0. Find dE/dt for E = (x′)²/2 + 2x².", -3*n*n, "Factor the velocity from the energy derivative.", f"Substitute the equation to obtain −3(x′)² = {-3*n*n}."),
            (f"An undamped oscillator obeys x″ + 9x = {n+9} cos(t). Find a giving a particular solution a cos(t).", (n+9)/8, "Match cosine coefficients.", f"Substitution gives (9−1)a = {n+9}."),
        )
    if key == "jordan-chains":
        return (
            (f"Let A = −I + N with N² = 0 and N nonzero. Find the coefficient of N in exp({n}A) multiplied by exp({n}).", n, "Factor the scalar exponential.", f"The remaining exponential truncates to I + {n}N."),
            (f"A nilpotent Jordan block N of size {n+3} has ones on its first superdiagonal. Find rank of N².", n+1, "Follow the shifted coordinate axes.", f"Two axes vanish, leaving {n+1} independent images."),
            (f"Let N³ = 0 and N² nonzero. Find the coefficient on N² in (I + N)^{n+2}.", (n+2)*(n+1)//2, "Choose two factors for N.", f"The binomial coefficient is {n+2} × {n+1}/2."),
            (f"For A with rows (2,{n+1}) and (0,2), find the second coordinate of v solving (A−2I)v = (2,0).", 2/(n+1), "Read the surviving equation.", f"The upper row gives {n+1}v₂ = 2."),
            (f"At eigenvalue 3 the only Jordan blocks have sizes 2 and {n+2}. The only other eigenvalue has one block of size 3. Find the degree of the minimal polynomial.", n+5, "Identify the longest chain for each eigenvalue.", f"The required exponents are {n+2} and 3. Add them for the degree."),
            (f"N² = 0 with N nonzero. Find the coefficient on N in the inverse of I + {n}N.", -n, "Multiply by a candidate I + aN.", f"The linear term vanishes for a = −{n}. The square term is zero."),
        )
    if key == "sampled-feedback":
        return (
            (f"An integrator x′ = u starts at 3. Input {n} is held for 0.5 seconds, then −2 for one second. Find the final state.", 1+n/2, "Sum held-input increments.", f"Add {n}/2 and −2 to three."),
            (f"A sampled system follows x_next = 0.5x + {n}. Find its steady state.", 2*n, "Equate consecutive states.", f"Set 0.5x = {n}."),
            (f"At x = {n+1}, feedback u = −2x is held for ln 2 seconds in x′ = −x + u. Find the next x.", -(n+1)/2, "Relax halfway toward the held equilibrium.", f"The next state is the average of {n+1} and {-2*(n+1)}."),
            (f"An integrator x′ = u uses held feedback u = −{n+1}x sampled at period h. Find the supremum of periods giving decay to zero from all states.", 2/(n+1), "Bound the magnitude of the discrete multiplier.", f"Require |1 − {n+1}h| < 1. The upper boundary is 2/{n+1}."),
            (f"One sample of delay gives x[k+1] = x[k] − 0.5x[k−1]. Given x[0] = 4 and x[1] = {n}, find x[2].", n-2, "Keep the delayed state separate.", f"Subtract half of four from {n}."),
            (f"A feedback loop samples a plant x′ = u once per second. It applies u = −0.5x for the first half of each interval using the sampled x, then sets u to zero. Find the next x if the sample was {4*n}.", 3*n, "Account for the duty cycle.", f"Subtract half of {2*n} from {4*n}."),
        )
    if key == "pid-control":
        return (
            (f"Error means setpoint minus measurement. With setpoint 10, measurement {n} and proportional gain three, find the proportional term.", 3*(10-n), "Form the signed error.", f"Multiply 10 − {n} by three."),
            (f"A trapezoidal integrator has stored value 2. Error samples {n} and 2 are half a second apart. Find the new stored integral.", 2+(n+2)/4, "Multiply interval length by average error.", f"Add ({n} + 2)/4 to two."),
            (f"A controller outputs 2e + 3I − D, with e = {n}, I = 1 and D = 4. Find its unclipped command.", 2*n-1, "Keep the derivative sign.", f"Combine {2*n} + 3 − 4."),
            (f"An actuator clips at 10 and receives command {n+10}. Find the signed tracking correction 0.5 times applied minus requested, with the difference taken first.", -n/2, "Find the saturation mismatch.", f"Halve 10 − {n+10}."),
            (f"The derivative filter satisfies D_new = 0.5D_old + 0.5D_raw. Find D_raw if D_new = {n} and D_old = 2.", 2*n-2, "Invert the smoothing step.", f"Double {n} and subtract two."),
            (f"For constant error 2 and zero initial integral, the integral contribution reaches {6*n} after three seconds. Find the integral gain.", n, "Separate area from gain.", f"Divide {6*n} by the accumulated area six."),
        )
    if key == "control-effort":
        return (
            (f"Commands {n} and −2 last one and three seconds respectively. Find the integral of squared command.", n*n+12, "Weight each square by duration.", f"Add {n}² and 3 × 4."),
            (f"With u + v = {2*n}, find the minimum effort u² + v².", 2*n*n, "Equalise commands.", f"Both equal {n} at the minimum. Sum the squares."),
            (f"A command changes from 2 to {n+2}. Find its slew penalty 3 times squared change.", 3*n*n, "Subtract the old command first.", f"The change is {n}, so the penalty equals 3 × {n}²."),
            (f"Effort cost is 2u². What largest positive command fits a budget {2*n*n}?", n, "Use the boundary.", f"Divide by two then take √{n*n}."),
            (f"Minimise ({n+3}−u)² + u² with u ≤ 1. Find the optimal residual target minus command.", n+2, "Test the unconstrained optimum against the cap.", f"The free optimum {(n+3)/2} exceeds one. Use one and subtract from {n+3}."),
            (f"An actuator allows a choice between no action and a fixed action correcting {n} units of error. The initial error is 10. What fixed effort cost on the action makes the two options tie under squared residual plus effort?", 100-(10-n)**2, "Equate the two total costs.", f"The saved squared error is 100 − {10-n}². This can be spent on effort."),
        )
    if key == "local-linearisation":
        return (
            (f"For x′ = 2 − x², find the linearised state coefficient about x = {n}.", -2*n, "Differentiate the drift.", f"The derivative −2x gives {-2*n}."),
            (f"Approximate √{100+n} using the tangent at 100.", 10+n/20, "Use the local derivative.", f"Add the increment {n} times 1/20 to ten."),
            (f"For dynamics x′ = xu² find the input coefficient of the linearisation at (x,u) = ({n},3).", 6*n, "Hold the state fixed.", f"The input derivative 2xu equals {6*n}."),
            (f"A scalar nonlinear update has slope −0.5 at its fixed point. Find the predicted signed deviation after three iterations from initial deviation {8*n}.", -n, "Propagate the local multiplier.", f"Apply (−0.5)³ to {8*n}."),
            (f"At what positive equilibrium does x′ = u − x² have equilibrium input {n*n}?", n, "Set the constant drift to zero.", f"Solve x² = {n*n} and choose the positive root."),
            (f"A linearised continuous model has Jacobian rows (−2,1) and (0,−{n+2}). Find the sum of the two exponential decay rates expressed as positive numbers.", n+4, "Read the triangular eigenvalues.", f"Negate the trace −2 − {n+2} to obtain {n+4}."),
        )
    raise KeyError(key)
