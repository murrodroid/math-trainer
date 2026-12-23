"""Bridges between existing chapters. Each example is an original calculation."""

CORE = {
    "derivative": (
        "Derivatives and local change",
        "Two cyclists can have the same average speed over a minute and very different speeds at the finish. Shrink the time interval to isolate what is happening at one instant.",
        r"At an interior point $a$ the derivative is the finite two-sided limit of $(f(a+h)-f(a))/h$ as $h\to 0$. It is the slope of the local straight-line model.",
        r"Subtract the proposed line $f(a)+mh$ from $f(a+h)$ and divide the error by $h$. The quotient tends to zero exactly when $m=f'(a)$. For $f(x)=x^2$, cancelling $h$ in the difference quotient leaves $2a+h$, giving slope $2a$.",
        r"At $a=3$ the line predicts $9+6(0.1)=9.6$ at $3.1$. The actual square is $9.61$. Halving the step quarters this error because the omitted term is $h^2$.",
        r"Continuity alone is insufficient. At zero the two slopes of $|x|$ approach opposite signs, so there is no derivative.",
        "Original derivation from the limit definition"),
    "integral": (
        "Accumulation and integration",
        "A meter reports flow in litres per minute. To find the change in tank volume you need the contributions over time, including negative flow when the tank drains.",
        r"For a continuous function $f$ on $[a,b]$, define $F(x)=\int_a^x f(t)\,dt$. Then $F'(x)=f(x)$ in the interior. Any antiderivative $G$ gives total change $G(b)-G(a)$.",
        r"The difference quotient of $F$ is the average of $f$ on the short interval. Continuity squeezes that average to $f(x)$ as the interval shrinks. Hence $F-G$ has zero derivative and is constant by the mean value theorem.",
        r"If the rate is $2t-2$ from time 0 to 3, the net change is $[t^2-2t]_0^3=3$ litres. The negative part contributes $-1$ and the positive part contributes $4$.",
        "Net change can hide reversals. Integrate the absolute rate to count total throughput, five litres in this example.",
        "Original derivation of the fundamental theorem of calculus"),
    "bayes": (
        "Bayes’ rule",
        "An alarm often rings on defective parts. To decide whether to discard one flagged part, ask how many flags come from ordinary production.",
        r"For events $A,B$ with positive probabilities, $P(A\mid B)=P(B\mid A)P(A)/P(B)$. The denominator includes every route to the observation.",
        r"Write the joint probability of $A$ and $B$ in either order. Equating the two products and dividing by $P(B)$ reverses the conditioning. Partitioning by $A$ and its complement gives the total probability of the observation.",
        r"Of 1,000 parts, 20 are faulty. If 18 faulty and 49 sound parts trigger an alarm, the share faulty among alarms is $18/67$. The detection rate among faulty parts is $18/20$.",
        "A detection rate alone cannot give a posterior. Changing prevalence generally changes the answer even with fixed detection and false-alarm rates.",
        "Probability · conditional probability and the product rule"),
    "intervals": (
        "Confidence intervals for a mean",
        "A sample mean varies between batches. An interval procedure expresses how far it typically moves from a fixed population mean.",
        r"With independent normal observations, common mean $\mu$ and known standard deviation $\sigma>0$, a two-sided interval is $\bar X\pm z\sigma/\sqrt n$, where a standard normal falls between $-z$ and $z$ with the desired coverage.",
        r"Independence gives variance $\sigma^2/n$ for the mean. Standardising makes the mean standard normal after centring. Solve the central probability inequality for $\mu$ to get the interval. Its random endpoints cover the fixed mean at the specified rate across repetitions.",
        r"With known $\sigma=6$, $n=36$ and observed mean 14, the standard error is 1. Using $z=1.96$ gives an approximate 95% interval from 12.04 to 15.96.",
        "Coverage describes the procedure. It gives no probability distribution for the fixed mean after this interval is observed. An estimated standard deviation changes the exact pivot.",
        "Original derivation from the distribution of a normal sample mean"),
    "convexity": (
        "Convexity and supporting lines",
        "A local slope is useful for finding a global minimum only with some control of the rest of the landscape. Convexity supplies one such guarantee.",
        r"On a convex domain the graph of a convex function lies below its chords. For differentiable convex $f$ on an open convex set, $f(y)\ge f(x)+\nabla f(x)^T(y-x)$.",
        r"Apply the chord bound at $x+t(y-x)$ with $0<t<1$. Subtract $f(x)$ and divide by $t$. As $t$ approaches zero the left quotient becomes the directional derivative. Therefore a zero gradient supplies a global lower bound attained at that point.",
        r"For $f(x)=x^2$, the tangent at 2 has value $4x-4$. Subtract it from the function to find the gap $(x-2)^2$. The tangent at zero is horizontal and certifies the minimum.",
        r"Convexity alone allows ties. The function $f(x,y)=x^2$ is minimised along an entire line. Strict convexity gives uniqueness if a minimum exists.",
        "Original derivation of the first-order convexity bound"),
    "constraints": (
        "Equality constraints",
        "A budget limits feasible changes. A direction that improves the objective in the plane may be impossible once you stay on the budget line.",
        r"At a regular constrained extremum of smooth $f$ subject to $g=0$, $\nabla f=\lambda\nabla g$. Regularity requires $\nabla g\ne0$. Also enforce the constraint.",
        "Differentiate the constraint along a feasible curve. Its tangent is perpendicular to the constraint gradient. At a local extremum the objective derivative along every such tangent is zero too. With one regular equation the normal space has dimension one, forcing parallel gradients.",
        r"Minimise $x^2+y^2$ subject to $x+y=6$. Both $2x$ and $2y$ must equal the same multiplier, so $x=y=3$. Substitution gives $2(x-3)^2+18$, verifying global minimality.",
        "The multiplier equations find candidates. Compare values or prove a bound and check singular points separately.",
        "Multivariable calculus · regular equality constraints"),
    "gradient-step": (
        "Gradient descent",
        "When recomputing a fit is expensive, a local change to the current weights may be useful. Both the direction and the length of the step matter.",
        r"With differentiable loss $L$, update $w$ to $w-\eta\nabla L(w)$ for step size $\eta>0$. The negative gradient gives steepest local decrease under the Euclidean norm when the gradient is nonzero.",
        r"The linear change along a unit vector $u$ is proportional to $\nabla L(w)^Tu$. Cauchy–Schwarz bounds this below by $-\|\nabla L(w)\|$. The unit vector opposite the gradient attains the bound.",
        r"For $L(w)=2(w-3)^2$ at $w=1$, the slope is $-8$. A step size of $1/8$ moves to 2, reducing the loss from 8 to 2. A step size of 1 moves to 9 and increases it to 72.",
        "A favourable local direction does not guarantee improvement for a large finite step. Check loss scaling when changing the batch reduction.",
        "Optimisation · first-order expansion and Cauchy–Schwarz"),
    "pca": (
        "Principal component analysis",
        "A one-dimensional recording of a cloud of measurements should retain a direction of meaningful variation. Choosing units is part of that decision.",
        r"For centred real data with covariance $C$, maximise $u^TCu$ over unit vectors $u$. A top eigenvector is optimal. The orthogonal projection onto that line is $uu^T$.",
        r"Expand $u$ in an orthonormal eigenbasis. The objective becomes a weighted average of eigenvalues with squared coordinates as weights summing to one. The largest eigenvalue bounds the average and is attained by its eigenvector. The squared residual is total squared length minus the retained square.",
        r"With equal marginal variances 3 and covariance 1, the sum and difference directions have eigenvalues 4 and 2. Keeping the normalised sum captures $4/6$ of the total variance.",
        "A repeated largest eigenvalue allows several best directions. Variance also ignores labels, so a good compression direction can be poor for classification.",
        "Linear algebra and fitting · spectral theorem for covariance matrices"),
    "bellman-step": (
        "Bellman backups",
        "An inexpensive action can leave you in an expensive state. Compare actions by adding the immediate cost to what you expect to pay later if you continue optimally.",
        r"For a finite horizon, finite states and actions and additive costs, $V_t(s)=\min_a E[c_t+V_{t+1}(S')\mid s,a]$. Start from the specified terminal cost. The state must retain all information relevant to future decisions.",
        "Fix the first action. Conditional on the next observed state, the cheapest remaining policy has that state's continuation value. Average these values under the transition law for the chosen action. Taking the best current action finishes one step of backward induction.",
        r"An inspection costs 2. With probability $1/4$ you then pay 8 and otherwise zero. Skipping costs 5 in total. Inspection costs $2+8/4=4$ on average, so it wins under expected cost.",
        "Averaging a separate best action for each outcome assumes you see that outcome before acting. Check when information actually arrives.",
        "Sequential decision-making · finite-horizon dynamic programming"),
}

def mean_interval(width, *, coverage):
    if coverage:
        return (f"An exact 95% confidence procedure for a mean gives an interval of width {width}. "
                "Under its assumptions, is the long-run coverage of the fixed mean 95%?",
                None, "Identify what varies under repetition.",
                "Yes. Across repetitions the endpoints vary while the mean stays fixed. "
                "The coverage rate describes the procedure.")
    return (f"Can a mean confidence interval of width {width} imply all future observations lie inside?",
            None, "What varies in a future individual?",
            "No. An interval for the mean only targets that parameter. "
            "Individual variation remains even for large samples.")


def build(key, form, rng):
    a, b = rng.randint(2, 15), rng.randint(2, 12)
    c = a + b
    # Vary a decisive assumption in the conceptual question as well as its numbers.
    alternate = b % 2 == 0
    if key == "derivative":
        tasks = (
            (f"Find the slope of x² + {b}x at {a}.", 2*a+b, "Track both terms.",
             f"The derivative is 2x + {b}, so the slope is {2*a+b}."),
            (f"Does |x − {a}|² have a horizontal tangent at its minimum?", None, "Compare left and right slopes.",
             f"Yes. Squaring removes the corner. The derivative 2(x − {a}) vanishes at {a}.") if alternate else
            (f"Does |x − {a}| have a horizontal tangent at its minimum?", None, "Compare left and right slopes.",
             f"No. At {a} the one-sided slopes are −1 and 1. A minimum alone need not have a tangent."),
            (f"At what input does x² − {b}x have slope {2*a-b}?", a, "Equate the derivative to the target.",
             f"Solving 2x − {b} = {2*a-b} gives {a}."),
            (f"Prove the tangent to x² at {a} never exceeds the graph.", None, "Look at the vertical gap.",
             f"The tangent has slope {2*a} and intercept −{a*a}. Subtracting it leaves (x − {a})², nonnegative everywhere."),
            (f"A position in metres is {b}t² + {a} at time t seconds. How fast is it changing at {a} seconds in m/s?",
             2*a*b, "Consider the displacement over a shrinking interval.",
             f"Divide the displacement by elapsed time and take the limit. The velocity is {2*b}t, giving {2*a*b} m/s."))
    elif key == "integral":
        tasks = (
            (f"Integrate 2x + {b} from 0 to {a}.", a*c, "Find an antiderivative.",
             f"Evaluate x² + {b}x at both ends. The difference is {a*c}."),
            (f"On [−{a},{a}], does the integral of |x| equal the total geometric area?", None, "Compare signs.",
             f"Yes. Both triangles lie above the axis. Together they contribute {a*a} to both measurements.") if alternate else
            (f"On [−{a},{a}], does the integral of x equal the total geometric area?", None, "Compare signs.",
             f"No. Odd symmetry cancels signed areas. The triangles together have area {a*a}."),
            (f"The integral of the constant k from {a} to {c} is {a*b}. Find k.", a,
             "What is the interval length?", f"The signed rectangle has width {b}, so k = {a*b}/{b} = {a}."),
            (f"Why do x² + {a} and x² − {b} give the same integral of 2x when used as primitives?", None,
             "Subtract endpoint values.", f"They differ by the constant {c}. It cancels between the endpoints."),
            (f"A pump delivers 2t litres per minute from minute {a} to {c}. How many litres arrive?",
             c*c-a*a, "Account for increasing flow.", f"The area under the rate is the change in t², giving {c*c-a*a} litres."))
    elif key == "bayes":
        tasks = (
            (f"{a} genuine alerts and {b} false alerts arrive. What is the probability a uniformly sampled alert is genuine?",
             a/c, "Count all alerts.", f"There are {c} alerts. The genuine fraction is {a}/{c}."),
            (f"All {a} faulty devices trigger a flag. No sound device does. In this batch, does every flag imply a fault?",
             None, "Consider sound devices.", f"Yes. All {a} flags come from faulty devices. Ruling out false alarms is essential.") if alternate else
            (f"All {a} faulty devices trigger a flag. Is this fact alone enough to conclude that every flag implies a fault?",
             None, "Consider sound devices.", f"No. With one false alarm the fraction of true flags would be {a}/{a+1}."),
            (f"Exactly half the alerts are true. There are {a} false alerts. How many alerts are there in total?", 2*a,
             "Split into equal parts.", f"The true count is also {a}, giving {2*a} alerts."),
            (f"A test with both sensitivity and false positive rate {a}% gives a positive result. How does a nonzero prior below one change?",
             None, "Compare the likelihoods.", "The identical likelihood cancels in Bayes’ rule. The posterior equals the prior."),
            (f"Bin A has {a} red beads out of 20 and bin B has {b} red out of 20. Pick a bin uniformly then draw uniformly from it. Seeing red, what is the probability of bin B?",
             b/c, "Are the individual beads equally likely?", f"All 40 beads have equal chance. Of {c} red beads, {b} are from B, so the probability is {b}/{c}."))
    elif key == "intervals":
        tasks = (
            (f"For an independent normal sample of size {a*a} with known standard deviation {a*b}, find the mean interval half-width at critical value 2.",
             2*b, "Scale by the square root of the size.", f"The standard error is {b}, giving half-width {2*b}."),
            mean_interval(a, coverage=alternate),
            (f"Independent normal readings have known standard deviation {a*b}. What minimum sample size gives standard error of the mean at most {b}?",
             a*a, "Solve the inequality before squaring.", f"The square root of sample size must reach {a}, so take {a*a}."),
            (f"Would copying each of {a} readings four times halve the uncertainty of their mean?", None,
             "Compare the two means as random variables.", "No. The mean is identical for every sample. Exact copies violate independence."),
            (f"An instrument has independent normal errors with known standard deviation {a*b} and zero bias. The average of {a*a} readings is {c}. Find the upper endpoint of a two-sided interval for the fixed signal using critical value 2.",
             c+2*b, "Find the noise scale of the average.", f"The averaged error has standard deviation {b}. Add {2*b} to {c} to get {c+2*b}."))
    elif key == "convexity":
        tasks = (
            (f"Find the gap between x² and its tangent at {a}, evaluated at {c}.", b*b, "Subtract the affine model.",
             f"The gap is (x − {a})², here {b*b}."),
            (f"Does f(x,y) = (x − {a})² + (x − y)² have a unique minimiser?", None, "When do both squares vanish?",
             f"Yes. Both must vanish to attain zero. This forces x = {a} and y = x, giving a single point.") if alternate else
            (f"Does f(x,y) = (x − {a})² have a unique minimiser?", None, "Vary one coordinate.",
             f"No. Every point ({a},y) attains zero and no smaller value is possible."),
            (f"Find the least k making kx² − {a}x² + {b}x convex on the real line.", a,
             "Use the second derivative.", f"The curvature 2(k − {a}) must be nonnegative. At {a} the function is affine."),
            (f"Prove the set of minimisers of a convex function with minimum {a} is convex.", None,
             "Bound the value on a segment from both sides.", f"The chord bounds every segment value above by {a}, and the minimum bounds it below by the same value."),
            (f"Production cost is convex and differentiable. At {a} units it is 100 with slope {b}. What is the sharp guaranteed lower bound at {c} units?",
             100+b*b, "What information does the local slope give globally?", f"The supporting line gives 100 + {b} × {b} = {100+b*b}. A constant slope of {b} from {a} to {c} units attains this bound."))
    elif key == "constraints":
        tasks = (
            (f"Minimise x² + y² with x + y = {2*a}. Give the optimal x.", a, "Equalise marginal costs.",
             f"Substitution gives 2(x − {a})² + {2*a*a}, minimised at {a}."),
            (f"Minimise x subject to x − {a} = 0. Can a multiplier match the derivatives at the optimum?",
             None, "Evaluate both derivatives at the feasible point.", f"Yes. At {a} both derivatives are 1, so the multiplier 1 works.") if alternate else
            (f"Minimise x subject to (x − {a})² = 0. Can a multiplier match the derivatives at the optimum?",
             None, "Evaluate both derivatives at the feasible point.", f"No. At {a} the constraint derivative vanishes but the objective derivative is 1. No multiplier can equate them."),
            (f"Minimise x² + {b}y² with x + y = {a*(b+1)}. Give the optimal y.", a,
             "Match derivatives along the constraint.", f"Stationarity requires x = {b}y. Thus y = {a}, a minimum by positive curvature."),
            (f"Is the stationary point along x + y = {a} necessarily a minimum of −x² − y²?", None,
             "Examine curvature along the line.", "No. Substitution gives second derivative −4, so the stationary point is a maximum."),
            (f"A fixed perimeter of {4*a} metres encloses a rectangular garden. Find the largest area in square metres.", a*a,
             "Express the feasible widths in terms of length.", f"Area is x({2*a} − x) = {a*a} − (x − {a})². The square achieves {a*a}."))
    elif key == "gradient-step":
        tasks = (
            (f"Update w = {c} once with loss (w − {a})² and learning rate 0.25.", c-b/2,
             "Differentiate before substituting.", f"The gradient is {2*b}. Subtract one quarter of it to obtain {c-b/2}."),
            (f"For loss w² and initial w = {a}, will learning rate 0.75 improve the loss?", None,
             "Compare magnitudes.", f"Yes. The weight becomes −{a/2:g}. Halving its magnitude cuts the loss to a quarter.") if alternate else
            (f"For loss w² and initial w = {a}, will learning rate 1 improve the loss?", None,
             "Compare magnitudes.", f"No. The update negates the weight to −{a}, leaving the square unchanged."),
            (f"One gradient step takes a scalar from {c} to {a} at rate 0.5. What was the gradient?", 2*b,
             "Undo the scaling.", f"The decrease was {b}, so the gradient was {2*b}."),
            (f"Replacing a mean loss over {a} samples with the sum changes a step. How can you recover it if no penalty is present?", None,
             "Compare gradients at the same weights.", f"The sum scales all terms by {a}. Divide the learning rate by {a} to keep the update."),
            (f"A controller subtracts one quarter of the slope of its energy 2(x − {a})² from the current setting {c}. What setting results?",
             a, "Calculate sensitivity at the current setting.", f"The slope is {4*b} and the correction is {b}. This reaches the minimum {a}."))
    elif key == "pca":
        tasks = (
            (f"Two centred variables have variances {c} each and covariance {b}. What is the largest variance of a unit projection?",
             c+b, "Consider the sum and difference axes.", f"The eigenvalues are {c+b} and {a}. Take the larger one."),
            (f"For a two-dimensional covariance with diagonal entries {a} and {a+1} and zero off-diagonal entries, is the leading line unique?",
             None, "Evaluate a unit quadratic form.", f"Yes. Only the vertical line captures variance {a+1}. Reversing its unit vector keeps the same line.") if alternate else
            (f"For covariance {a} times the identity in two dimensions, is the leading line unique?", None, "Evaluate a unit quadratic form.",
             f"No. Every unit direction retains {a}, so any line is optimal."),
            (f"A two-dimensional covariance matrix has eigenvalues {c} and {a}. What fraction of total variance is lost by optimal rank-one compression?", a/(c+a),
             "Use the sum as the denominator.", f"The total variance is {c} + {a} = {c+a}. Keep {c} and discard {a}, losing the fraction {a}/{c+a}."),
            (f"An input has variance {a}. If its units change by multiplying readings by {b}, must the best one-dimensional direction in a dataset stay the same?",
             None, "Compare with an uncorrelated feature.", f"No. Its variance grows to {a*b*b}. A second uncorrelated feature with variance strictly between the two loses its previous lead."),
            (f"A centred sensor pair has uncorrelated channels with variances {a} and {c}. Transmit one unit-direction score and reconstruct by orthogonal projection. What minimum expected squared distance is lost?",
             a, "Relate squared error to energy retained.", f"The best axis keeps the larger variance {c}. The other channel contributes residual energy {a}."))
    elif key == "bellman-step":
        tasks = (
            (f"Action A costs {a} now then {2*b} with probability 0.5 and zero otherwise. B costs {c+1} total. Find the minimum expected cost.", c,
             "Average the future cost before comparing.", f"A costs {a} + {b} = {c} in expectation, one less than B."),
            (f"You select a route after seeing a fair coin toss. Two routes cost either zero or {a} in opposite outcomes. Can you ensure zero cost?", None,
             "When is the outcome observed?", "Yes. Choose the free route for the observed outcome. The action can depend on that information.") if alternate else
            (f"You select a route before a fair coin toss. Two routes cost either zero or {a} in opposite outcomes. Can you ensure zero cost?", None,
             "When is the outcome observed?", f"No. Each fixed route costs {a}/2 on average. Zero would require observing the coin first."),
            (f"A safe action costs {a}, another costs {c} with probability p and zero otherwise. Find p at equal expected cost.",
             a/c, "Equate expected costs.", f"Solving {c}p = {a} gives {a}/{c}."),
            (f"With {a} periods remaining, does a stock level alone encode all timing in a finite-horizon model?", None,
             "Compare identical inventory at two different times.", "In general no. Demand before expiry depends on time left. Include time in the state or index the value by time."),
            (f"Before dispatch, choose a carrier charging {c+2} total or pay {a} to inspect. After inspection you may pick the cheaper quote. Equally likely quote pairs are (0,{b}) and ({2*b},{3*b}). Find the minimum expected total charge.",
             c, "Separate decisions before and after the observation.", f"After inspection the minima are zero and {2*b}, averaging {b}. Adding {a} gives {c}, below the fixed charge."))
    else:
        raise KeyError(key)
    return tasks[form]
