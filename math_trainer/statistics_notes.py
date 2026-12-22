"""Probability and learning companions to the worked examples in study/statistics.json.

Each entry gives a title, motivation, derivation and pitfall, then a separate
application and reasoning criteria reserved for an unseen check.
"""

from math import comb, exp

NOTES = {
    "penalty-step": (
        "Loss scaling and penalties",
        "Changing batch size can quietly change the trade-off between fitting the data and keeping weights small.",
        r"Write the objective as $D/n+\lambda R$, where $D$ sums differentiable data losses. Multiplying the entire objective by $n>0$ preserves minimisers. With ordinary gradient descent, divide the step size by $n$ to preserve the update too. This requires the summed objective to contain $n\lambda R$.",
        "A smaller learning rate scales the update while leaving the gradient at the current point unchanged. It cannot undo a change in direction.",
        "A fitter sums squared residuals and adds a fixed charge for large weights. An import error duplicates every observation once. Should the fitted weights stay unchanged? Explain how to recover the original trade-off.",
        "Only the residual contribution doubles. The penalty now has half its relative weight, so the optimum can move. Double the penalty too, or halve the new data term. A change to the stopping rule alone gives no such guarantee."),
    "outcome-mass": (
        "Sample spaces and events",
        "A report can count the same object under two headings. Start from the objects that could actually be selected.",
        r"Split a union into disjoint pieces. Adding $P(A)$ and $P(B)$ counts their intersection twice, so $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. This uses additivity and needs no assumption about dependence.",
        "Counting distinct labels works only when those labels have equal probability.",
        "A gallery lists 30 paintings, 14 landscapes and 12 oils. Five are both. A screen shows one uniformly chosen painting. How often will it be neither, and why?",
        "Subtract the five double listings once, leaving 21 distinct paintings in at least one group. Nine remain, so the chance is 9/30. A disjoint table gives the same count."),
    "event-dependence": (
        "Conditional probability and independence",
        "A warning can be sensitive to an event while remaining unreliable when the event is rare.",
        r"For $P(B)>0$, divide the mass shared by $A$ and $B$ by the mass of $B$. Substituting $P(A\cap B)=P(B\mid A)P(A)$ when $P(A)>0$ reverses the direction of conditioning. Independence reduces the joint mass to the product of the marginals.",
        "Two mutually exclusive events of positive probability cannot be independent.",
        "A theatre admits 100 guests, each with a single ticket. Of 50 regular ticket holders, 20 use the side door. Of 50 student ticket holders, ten use it. If a uniformly chosen guest used that door, should you still give even odds on a student ticket?",
        "Ten of the 30 side-door guests have student tickets. The fraction falls from 1/2 to 1/3. Compare the correct groups or show that the two door-use rates differ."),
    "finite-sampling": (
        "Sampling without replacement",
        "A quality audit removes tested objects. Later draws therefore reflect what earlier draws left behind.",
        r"With $K$ marked objects among $N$, each unordered sample of size $n$ has the same number of draw orders. Of the $\binom{N}{n}$ possible samples, $\binom{K}{k}\binom{N-K}{n-k}$ contain exactly $k$ marks. Both selections must fit their available stocks.",
        "Using the same success probability after each observed draw assumes replenishment or another source of independence.",
        "Exactly one of five keys opens a locker. A caretaker shuffles all five keys uniformly and tries the first three. A colleague predicts a 48.8% chance of success. Assess that estimate.",
        "The correct key has a uniformly random position among five, so three attempts succeed with probability 3/5. The estimate 1 − (4/5)³ allows repeated keys. Multiplying the changing failure fractions also works."),
    "count-models": (
        "Binomial and Poisson counts",
        "First identify what limits a count. A fixed number of devices imposes a ceiling. Arrivals over time need a model for the exposure.",
        r"For exactly $k$ successes, a particular ordering has probability $p^k(1-p)^{n-k}$ under independent equal-chance trials. There are $\binom nk$ such orderings. By contrast, a Poisson count with mean $m$ assigns mass $e^{-m}m^k/k!$ to every nonnegative integer for $m>0$.",
        "A mean count alone cannot identify its distribution.",
        "A hall has 12 bookable seats. Each is occupied independently with chance one half. A dashboard using the correct average predicts a nonzero chance of 13 occupied seats. What would you change?",
        "The count is a sum of 12 independent binary indicators with common chance 1/2. Use a binomial law with mean six and maximum 12. An unbounded count model can match the mean while violating capacity."),
    "success-counts": (
        "Waiting for successes",
        "A production run stops at its target yield. The number of attempts is the uncertain quantity.",
        r"If each independent trial succeeds with probability $p>0$, the first success takes more than $j$ trials with probability $(1-p)^j$. Summing these tail probabilities gives mean $1/p$. Restarting after each success gives expected trial count $r/p$ through success $r$.",
        "Counting only failures subtracts the number of successes from the trial count.",
        "A robot needs two working clips. Each attempt independently produces one with chance 1/2. Is the chance of reaching the goal on attempt three for the first time equal to the chance of exactly two working clips in a fixed run of three attempts?",
        "No. Success must end the run. Only success–failure–success and failure–success–success finish on three, giving 2/8. A fixed three attempts also allow success–success–failure, giving 3/8 for exactly two."),
    "rare-counts": (
        "Rare-event approximations",
        "When failures are unusual, an approximation must still respect how much probability sits at zero.",
        r"Hold the expected count $m$ fixed and take $p=m/n$. The zero-count probability $(1-m/n)^n$ tends to $e^{-m}$. For fixed $k$, dividing the binomial mass at $k$ by the mass at zero gives a ratio tending to $m^k/k!$. This explains the Poisson limit.",
        "A very large number of trials can still give a very small expected count and a pronounced right tail.",
        "A catalogue checks 50,000 independent entries. Each has a 1 in 100,000 chance of a typo. An editor proposes a symmetric continuous error curve to estimate how often the catalogue is clean. What would you use?",
        "The expected count is only 0.5. Compute the probability of no typos as 0.99999 raised to 50,000, or approximate by exp(−0.5), about 0.607. A symmetric curve puts substantial mass on impossible negative counts."),
    "waiting-times": (
        "Exponential and gamma waiting times",
        "Distinguish time until one arrival from time to fill a batch. Only the first target forgets elapsed waiting in a homogeneous Poisson process.",
        r"For rate $r>0$, the $k$th arrival occurs after $t$ precisely when fewer than $k$ events have occurred by then. Its survival probability is $e^{-rt}\sum_{j=0}^{k-1}(rt)^j/j!$ for $t\ge0$. For $k=1$, surviving another $u\ge0$ given survival to $t$ has probability $e^{-r(t+u)}/e^{-rt}=e^{-ru}$, independent of $t$.",
        "A constant average rate across a day need not imply stationary independent increments.",
        "A kiosk promotion ends with visitor two. Visitors arrive as a homogeneous Poisson process at one per minute. At minute one the promotion is still running. Would learning that one visitor has already arrived change your estimate of the chance that it lasts another minute?",
        "Without the count, the chance is the ratio of survival to minutes two and one, (3/e²)/(2/e) = 3/(2e). Given one visitor, the next minute must have no arrivals, with probability 1/e. The extra information lowers the estimate."),
    "hazard": (
        "Survival and hazard rates",
        "A maintenance plan needs the failure risk of units still running at a given age.",
        r"For a continuously differentiable positive survival function $S$, the density is $-S'$. Hence $h=-(\log S)'$. Integrating from age $s$ to $t$ gives conditional survival $\exp(-\int_s^t h(u)\,du)$. A constant rate produces exponential survival.",
        "An instantaneous rate has inverse-time units. It can exceed one without implying an impossible probability.",
        "Of 100 filters, 80 are still working at week two and 60 at week four. None were removed for other reasons. A supervisor says the second interval was safer because the same number failed. Assess this.",
        "Twenty failed in each interval. The first fraction is 20/100 and the second is 20/80. The second interval has a higher observed conditional failure fraction. The counts alone do not identify instantaneous rates within either interval."),
    "order-statistics": (
        "Order statistics",
        "A system that accepts the first response has a different deadline risk from one that waits for everyone.",
        r"Let $F$ be the common completion-time distribution for $n$ independent jobs. The earliest time exceeds $t$ when every job is late, with probability $(1-F(t))^n$. The latest time is at most $t$ with probability $F(t)^n$. These products depend on independence.",
        "Copies of one finishing time cannot deliver the reliability gain of independent replicas.",
        "Two servers each reply by noon on 80% of days, but both are always late on exactly the same days. Would accepting either reply give 96% on-time service?",
        "No. The shared late days occupy 20% of days, so either reply arrives in time on 80%. The 96% figure assumes the two late events have joint probability 0.2²."),
    "normal-scores": (
        "Normal scores and quantiles",
        "A threshold measured in standard deviations transfers across devices with different offsets and units.",
        r"For $X=\mu+\sigma Z$ with $Z$ standard normal and $\sigma>0$, solve the inequality for $Z$. Inverting the cumulative probability gives quantile $x_p=\mu+\sigma\Phi^{-1}(p)$ for $0<p<1$. A positive change of units rescales both deviations and spread.",
        "Standardisation gives mean zero and variance one for any finite positive variance. It does not impose a normal shape.",
        "A normally distributed machining error has mean 3 and standard deviation 2 micrometres. A technician scraps every part above 7 micrometres. If readings are converted to nanometres, should the rejected fraction change?",
        "No. Multiply the threshold, mean and standard deviation by 1,000. The cutoff stays two standard deviations above the mean, so the same upper tail is rejected. An equivalent comparison in original units is valid."),
    "transformed-variables": (
        "Distributions under transformations",
        "Instrumentation may report energy or absolute deviation. Several signed inputs can appear as one output.",
        r"Suppose $X$ has a density. For $Y=X^2$ and $y>0$ we have $F_Y(y)=F_X(\sqrt y)-F_X(-\sqrt y)$. Differentiation adds the two density contributions, each divided by $2\sqrt y$. Outside the support, the corresponding input density vanishes.",
        "A decreasing branch changes the direction of an inequality. Ignoring it can discard half the mass.",
        "A device records only the magnitude of an error uniform from −4 to 2. A technician assumes that recorded values are uniform from 0 to 4. How would you check this?",
        "Magnitudes below 2 can come from either sign. They cover four of the original six units and have probability 2/3, whereas a uniform output would give 1/2. An equivalent comparison of density heights works."),
    "sums-of-variables": (
        "Convolution and support",
        "A shipment passes through two queues. A proposed total time must be achievable by both queues together.",
        r"Change coordinates from $(x,y)$ to $(x,s=x+y)$. The absolute Jacobian determinant is one. When $X$ ranges from 0 to $a$ and $Y$ from 0 to $b$, feasible $x$ for total $s$ run from $\max(0,s-b)$ to $\min(a,s)$. An empty interval contributes zero.",
        "A density value describes probability per unit. Integrate over an interval to obtain probability.",
        "Two independent stages each take a uniform time from zero to one hour. A supervisor says finishing within half an hour happens a quarter of the time. Check the estimate geometrically.",
        "The two times fill a unit square uniformly. Their sum is at most 1/2 in a triangle with legs 1/2, of area 1/8. Requiring each stage separately to take at most 1/2 gives a larger square."),
    "ratios": (
        "Ratios and joint support",
        "A rate can take extreme values because its denominator is small, even when both measured quantities stay bounded.",
        r"For positive $Y$, condition on $Y=y$. At a threshold $r$ the event $X/Y\le r$ becomes $X\le ry$. Average this conditional probability over $Y$. If $X$ is independent of $Y$, the integrand is simply $F_X(ry)$.",
        "A denominator that can be negative demands a separate inequality for each sign. Check for mass at zero too.",
        "A task moves a random distance uniform from 0 to 1 metre in an independent duration uniform from 0 to 1 second. What is the chance that distance divided by duration exceeds 100 metres per second on a single task?",
        "A duration t below 0.01 allows distances above 100t. The feasible region has triangular area 0.01 × 1/2 = 0.005 in the unit square. Bounded distances alone do not bound speed."),
    "gaussian-radius": (
        "Gaussian error ellipses",
        "A tolerance region should reflect the spread in each measured direction.",
        r"For a centred Gaussian vector with positive definite covariance $C=LL^T$, solving $Lz=x$ gives standard normal coordinates with identity covariance. Thus $x^TC^{-1}x=z^Tz$. In two dimensions the standard circular probability contours map back to ellipses.",
        "Separate division by marginal standard deviations leaves correlation intact. Rotational symmetry requires removing that correlation too.",
        "Two independent centred normal position errors have standard deviations 1 and 4 metres. An engineer wants a region with equally likely boundary points in the sense of equal density. Should a circle centred at zero suffice?",
        "No. Points (4, 0) and (0, 4) have standardised radii 4 and 1, hence different densities. Equal-density boundaries satisfy x² + y²/16 = constant. The long semiaxis lies along the second coordinate."),
    "conditional-means": (
        "Conditional means and loss",
        "A prediction is useful only relative to the consequences of its errors.",
        r"Let $m=E[Y\mid X=x]$ and assume a finite conditional second moment. Expanding $(Y-a)^2$ around $m$ kills the cross term on averaging because $E[Y-m\mid X=x]=0$. The expected squared loss equals the conditional variance plus $(m-a)^2$.",
        "Absolute error favours a conditional median. The best report can change even when no new information arrives.",
        "Under today's conditions a dispatch takes 2 minutes with chance 0.8 or 12 minutes otherwise. One planner pays squared minutes of error, another pays absolute minutes. Should they report the same value?",
        "The first reports the weighted average 4. The second reports 2 because 80% of the mass is there. Check by expanding the quadratic and comparing the slopes of absolute loss on either side of 2."),
    "sums-and-variation": (
        "Means and variances of sums",
        "Changing the sign of one sensor can turn common fluctuations into cancellation.",
        r"Expand the square of the centred sum. Each unordered pair contributes twice, so $\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)+2\mathrm{Cov}(X,Y)$ for finite second moments. Reversing the sign of $Y$ reverses the cross term but preserves its own variance.",
        "A coefficient multiplies the mean once and the variance by its square.",
        "Two counters record exactly the same random number of pulses, with mean 6 and variance 4 each. How much does their total fluctuate compared with their difference?",
        "Write the counts as X and X. Their total is 2X with variance 16, while their difference is identically zero. Adding their variances would assume a zero cross term, contradicted by exact copying."),
    "averages-and-approximation": (
        "Sampling distributions of means",
        "A concentrated sample average can still have a visibly skewed sampling distribution for a small batch.",
        r"For independent draws from a common distribution with finite positive variance, the sample mean has variance $\sigma^2/n$. This shrinking spread implies concentration about the population mean. The central limit theorem makes a distinct claim about shape after dividing the centred mean by $\sigma/\sqrt n$.",
        "A larger sample affects precision. It does not make the original observation distribution Gaussian.",
        "An examiner sees sharply skewed individual completion times with finite positive variance. She averages 100 independent times from that distribution instead of 25. What changes exactly, and what remains approximate?",
        "The expected average stays fixed, its variance falls to one quarter and standard deviation halves. Standardised averages approach a normal law under the stated assumptions, but no exact normal distribution follows at either sample size."),
    "shared-noise": (
        "Common errors and averaging",
        "An entire batch can drift together. A fresh calibration can be more valuable than another observation in the same batch.",
        r"With $d$ independent days and $m$ repeats per day, average all $dm$ measurements equally. Each daily offset has weight $1/d$, whereas each private error has weight $1/(dm)$. Independent components of respective variances $b,v$ give variance $b/d+v/(dm)$.",
        "The common error survives even if each individual error has mean zero.",
        "Four readings are available. Each day introduces a new independent zero-mean offset of variance 9 and each reading adds independent zero-mean noise of variance 4, independent of all offsets. Would you take all four today or one per day to estimate a fixed level?",
        "One per day gives variance (9+4)/4 = 3.25 for the mean. All four today have the same offset, leaving 9 + 4/4 = 10. Either design is unbiased, so compare those variances."),
    "tail-bounds": (
        "Distribution-free bounds",
        "When the tail shape is unknown, a guaranteed upper limit may be more defensible than a model-based estimate.",
        r"On the event $Z\ge t>0$, a nonnegative $Z$ contributes at least $t$. Elsewhere it contributes at least zero. Taking expectations gives $E[Z]\ge tP(Z\ge t)$. Use the same argument on a squared error to control deviations in either direction.",
        "An upper bound above one is vacuous. A small bound still leaves the exact probability unknown.",
        "Only the mean of a nonnegative repair time is known, 12 minutes. Can the manager promise that no more than 10% of repairs take at least two hours? Could that fraction actually occur?",
        "Yes to both. The long repairs alone contribute at least 120 times their probability to the mean. At most 12/120 qualify. A population with 10% at 120 minutes and 90% at zero attains the limit."),
    "covariance-and-prediction": (
        "Best linear prediction",
        "A linear predictor balances the part of a signal shared with its input against unrelated noise in that input.",
        r"Centre both variables and minimise $E[(Y-bX)^2]$. For finite second moments and positive input variance, the derivative vanishes at $b=\mathrm{Cov}(X,Y)/\mathrm{Var}(X)$. Positive curvature ensures a unique slope. Restore the means using the intercept $E[Y]-bE[X]$.",
        "The best linear prediction can miss a fully deterministic nonlinear dependence.",
        "A rotor state is equally likely to be −1, 0 or 1. Its heat output equals the state squared. An engineer says a fitted straight line with intercept cannot improve on a constant under average squared error. Does this mean the state is useless?",
        "No. The opposite states have equal heat, so the centred cross-product cancels and the best slope is zero. The constant 2/3 still has error. Squaring the state predicts heat exactly."),
    "gaussian-conditioning": (
        "Conditioning a Gaussian pair",
        "Predicting one channel from a second leaves uncertainty in the component the second cannot explain.",
        r"For a jointly normal pair with positive variances, subtract the best affine prediction based on $X$ from $Y$ by forming the residual $R=Y-E[Y]-b(X-E[X])$, where $b=\mathrm{Cov}(X,Y)/\mathrm{Var}(X)$. Its covariance with $X$ vanishes. Joint normality gives independence, so observing $X$ leaves the law of $R$ unchanged.",
        "Normal marginal distributions alone cannot justify independence of the residual.",
        "Two centred jointly normal signals have unit variance and correlation −0.8. A controller sees the first equal to 2. How much uncertainty remains in the second, and which way should its squared-error forecast move?",
        "The best forecast is −1.6. Removing the slope −0.8 leaves an independent Gaussian residual with variance 1 − 0.8² = 0.36, so the remaining standard deviation is 0.6. Distinguish units of spread from variance."),
    "prediction-time": (
        "Prediction targets and baselines",
        "Choose what the customer will actually know at the decision point, including delays between recording and publication.",
        r"For a constant squared-error forecast $c$, the mean of $(y_i-c)^2$ splits into the mean squared deviation about $\bar y$ plus $(c-\bar y)^2$. The cross term vanishes. Thus the training mean is a fair constant baseline when fitted before seeing evaluation labels.",
        "A feature timestamp can describe when something happened rather than when the system could read it.",
        "At 07:00 a port assigns crews for the next hour. A highly accurate model uses vessel counts recorded at 06:55 but released at 07:10. What would you change before comparing it with the current roster?",
        "Use only counts actually available by 07:00, such as a prior release. Fit on earlier shifts and compare both forecasts on the same future shifts under the staffing loss. The 06:55 timestamp alone cannot justify availability."),
    "data-audit": (
        "Data quality and robust summaries",
        "A remote observation may be a rare real case, a unit error or a placeholder. Each has a different remedy.",
        r"Replacing one value $x$ by $x+d$ shifts the arithmetic mean by $d/n$. Once that observation is already the largest, increasing it further leaves the median unchanged for $n\ge3$. The median therefore answers a different question about a long-tailed population.",
        "Removing inconvenient observations without checking their origin can erase the population the model must handle.",
        "A survey stores trip durations in minutes. One response is 999, a possible overseas journey and the software’s missing-value code. Should the team discard every 999 or include them all? Give a defensible workflow.",
        "Check original records and missingness metadata to separate valid trips and placeholders. Where unresolved, compare summaries under both interpretations and disclose sensitivity. A robust summary does not recover the unknown count of real long trips."),
    "array-axes": (
        "Feature axes and scaling",
        "A model interprets each column relative to the population used to train it. Keep those coordinates meaningful for one future row.",
        r"Let the rows of $X$ be observations. The mean of column $j$ is $\mu_j=\sum_i X_{ij}/n$. Subtraction gives column sum zero in training. For a positive scale $s_j$, replacing each entry by $(X_{ij}-\mu_j)/s_j$ also puts its deviation into units of $s_j$.",
        "A constant training feature has zero standard deviation. Drop it or choose an explicit policy before division.",
        "An app subtracts the mean of each incoming batch from every temperature reading in that batch. The classifier was trained on temperatures centred using the entire training set. What happens when one reading arrives alone?",
        "A singleton is always sent to zero, so the classifier loses absolute temperature information. Reuse the saved training mean for every batch. Then a fixed reading gives the same input regardless of its neighbours."),
    "line-fit": (
        "Least-squares regression",
        "The intercept absorbs a common shift. The slope should be identified from variation around that shift.",
        r"Differentiating $\sum_i(y_i-a-bx_i)^2$ with respect to $a$ gives $a=\bar y-b\bar x$. Substitution leaves residuals $(y_i-\bar y)-b(x_i-\bar x)$. Differentiating the reduced quadratic gives the centred slope formula and exposes its zero denominator when every input agrees.",
        "A unique fitted value on the training rows does not imply a unique extrapolation.",
        "A test rig is calibrated only at input 5, where it reads 8 and 10. A technician fits a straight line with intercept by minimising squared error and reports its prediction at input 6 as uniquely determined. Is it?",
        "All optimal lines have value 9 at input 5, so a + 5b = 9. At input 6 the fitted value is 9 + b, which depends on the free slope. A second distinct input would identify the slope."),
    "likelihood-and-loss": (
        "Likelihood and log loss",
        "Probabilistic assumptions determine how an unusual observation changes the fit.",
        r"For independent Gaussian errors with fixed variances $v_i>0$, each density contributes $(y_i-\mu_i)^2/(2v_i)$ plus $\log(2\pi v_i)/2$ to negative log likelihood. Only the first term depends on a fitted mean. Estimating the variances makes the second term essential.",
        "A density can exceed one. It describes mass per unit rather than the probability of one exact continuous reading.",
        "Two independent Gaussian instruments measuring a fixed level report 0 and 10. Their standard deviations are 1 and 3. A technician proposes reporting 5 because both instruments are unbiased. Which level best explains the readings under this model?",
        "Minimise the sum of squared residuals divided by their variances. The derivative condition is x + (x−10)/9 = 0, giving x = 1. The first reading carries nine times the weight. A plain mean ignores the unequal precision."),
    "naive-bayes": (
        "Naïve Bayes classification",
        "Combining evidence is useful only when one measurement supplies information beyond what the others already reveal.",
        r"For two classes with positive weights, divide the class scores. Under conditional independence this gives posterior odds equal to prior odds times one likelihood ratio per feature. Taking logarithms turns the product into a sum whenever all likelihoods are positive.",
        "Independence is a claim within each class. A duplicated signal usually violates it even when the data table contains two distinct columns.",
        "Two lights are equally likely to be on or off individually, both on faulty machines and on healthy ones. They always match on faulty machines and always disagree on healthy ones. One in ten machines is faulty. Both lights are on. What does multiplying the individual likelihoods miss?",
        "Within each group the product would be 1/4, leaving the estimated fault chance at 1/10. In fact both lights are on half the time on faulty machines and never on healthy ones. A fault is certain. The dependence itself carries the information."),
    "softmax": (
        "Softmax and score differences",
        "Raising a competing score changes the probability assigned to the correct class even if its own score stays fixed.",
        r"Divide two softmax probabilities to cancel their common denominator. The log odds are $z_i-z_j$. For label $k$, differentiation of $\log\sum_j e^{z_j}-z_k$ gives $p_i$ for every competing score and $p_k-1$ for the observed one. These derivatives sum to zero.",
        "Adding a common score leaves probabilities unchanged. Multiplying scores generally changes confidence.",
        "A router sends traffic to two depots in proportion to the exponentials of their scores. One receives three times as much traffic as the other. How much must you add to the smaller score for both to receive equal shares? Could adding the same amount to both scores work?",
        "The odds 3 to 1 imply a score gap of ln(3). Adding ln(3) to the smaller score multiplies its weight by three and closes that gap. A shared shift preserves the gap and both shares."),
    "network-output": (
        "Network outputs and activations",
        "A model for an unrestricted response needs room for negative predictions. A model for mutually exclusive events must respect probability constraints.",
        r"Two successive affine layers give $B(Ax+a)+b=BAx+(Ba+b)$. Inserting a rectifier changes the active rows as the input crosses zero preactivations. Within a fixed activation pattern the prediction before any final nonlinear output remains affine.",
        "At zero the rectifier’s left and right derivatives are 0 and 1, so it has no derivative there. A training algorithm must specify which value it uses at the corner.",
        "A sensor model uses only matrix multiplications and bias additions. On a scalar input it should return 1, 0 and 1 at inputs −1, 0 and 1 respectively. Can more layers of the same kind achieve this exactly?",
        "No. Their composition is affine, so the middle prediction must average the two endpoints and equal 1. A nonlinear hidden layer can implement absolute value as max(0, x) + max(0, −x)."),
    "validation-design": (
        "Validation and deployment",
        "The useful error estimate answers a question about future observations. Start by naming what will be new.",
        "A validation loss compares fitted models on data excluded from fitting. Selecting the smallest of many noisy estimates favours configurations with lucky errors. An outer test partition evaluates the entire selection process, provided every transformation and tuning decision stayed inside the training portion.",
        "Disjoint rows can share subjects, recordings or information from the future.",
        "A translation service has many sentences from each writer. Its first deployment will serve only new writers. The team randomly splits sentences and picks a vocabulary using every writer. Which part of the evaluation would you redesign?",
        "Hold out whole writers and fit the vocabulary inside each training partition. Tune on separate writers within training and reserve unseen writers for final scoring. Random sentence splits can reward recognising a writer already seen."),
    "paired-errors": (
        "Paired prediction errors",
        "When both models face the same hard cases, subtracting their losses within each case can remove much of that variation.",
        r"For two losses with finite second moments, $\mathrm{Var}(A-B)=\mathrm{Var}(A)+\mathrm{Var}(B)-2\mathrm{Cov}(A,B)$. A positive covariance reduces the variance of their difference. Estimate uncertainty using the differences across independent evaluation units.",
        "Resampling each model separately breaks the pairing. Treating every frame as an independent camera can understate uncertainty.",
        "Six factories each supply a hundred strongly related sensor traces. Both detectors are tested on the same traces. A manager wants uncertainty for the mean improvement per new factory. What would you resample?",
        "Compute a paired improvement for each factory by averaging its trace differences. Assuming factories are independent and representative, resample factories with replacement and recompute the mean. Keep both models together and acknowledge the limited evidence from six factories."),
    "decision-costs": (
        "Classification under unequal costs",
        "Choosing an action requires both a prediction and a statement about what the mistakes cost.",
        r"With positive false-alert and miss costs $F,M$ and zero cost for correct actions, alerting is cheaper when $(1-p)F<pM$. Rearranging gives $p>F/(F+M)$. At equality the two conditional costs tie. This comparison assumes the probabilities apply to the current population.",
        "A score ordered by risk need not be a probability. A numeric threshold derived for probabilities cannot automatically be applied to arbitrary scores.",
        "A ferry can add a cabin before departure. On 3 of 10 equally likely manifests the cabin would be needed. An unused extra cabin wastes 4 units and a shortage costs 12. Other outcomes cost zero. What should the operator do to minimise average cost, and what if shortages cost 7?",
        "Adding the cabin costs 0.7 × 4 = 2.8 on average. Declining costs 0.3 × 12 = 3.6 initially and 0.3 × 7 = 2.1 after the change. Add it initially and decline later. The same probabilities support different actions."),
    "ranking-and-calibration": (
        "Ranking and calibration",
        "A priority queue needs good ordering. A budget based on expected demand also needs accurate probability levels.",
        "For a group of events all assigned chance p, summing individual expectations gives an expected count equal to group size times p when calibrated. Compare that forecast with actual counts over many observations. A strictly increasing transformation preserves every pairwise ranking but can change the total forecast.",
        "A small group can depart from its predicted frequency through sampling variation. A single observed gap does not prove a systematic defect.",
        "Of 50 visitors in each of two queues, ten return from the first and 40 from the second. A model assigns everyone probability 0.5. A developer says the forecast is accurate because exactly half returned. How would using each queue’s return rate instead affect the predicted count and ROC AUC on this sample?",
        "The single forecast matches the overall frequency but ties every pair. The queue-specific rates 0.2 and 0.8 also match the total and rank visitors in the second queue higher. Among 2,500 positive–negative pairs this wins 1,600 and ties 800, giving AUC 0.8 versus 0.5. Assess any fitted rates on fresh visitors."),
    "distance-and-features": (
        "Distances and neighbours",
        "A neighbourhood is a modelling choice about which differences should matter.",
        r"With feature scales $s_j>0$, squared Euclidean distance after standardisation is $\sum_j(x_j-z_j)^2/s_j^2$. The centring offsets cancel. Rescaling a raw feature and its fitted scale together by the same positive factor preserves this distance.",
        "Duplicating one feature increases its effective weight even after separate column standardisation.",
        "A matching service uses raw Euclidean distance on height and age. From the query, candidate A differs by 1 metre and 0 years. B differs by 0 metres and 3 years. A release converts all heights to centimetres. Is the match stable?",
        "Originally the distances are 1 and 3, so A wins. They become 100 and 3, so B wins. Define meaningful feature scales and convert those too to preserve the intended comparison."),
    "tree-splits": (
        "Decision-tree splits",
        "A split can improve prediction by producing children with different class proportions.",
        r"For a binary split with child weights $w,1-w$ and positive fractions $p,q$, the parent fraction is $wp+(1-w)q$. Expand the parent Gini impurity and subtract weighted child impurities. The gain simplifies to $2w(1-w)(p-q)^2$.",
        "A small pure subgroup can give little overall gain. Parent and child impurity values must use consistent weights.",
        "A decision rule classifies ten objects, five of each type. It splits off two objects of one type. Both children now use their majority type. A colleague claims this perfect tiny group eliminates errors. How many training mistakes remain?",
        "The tiny group has none. The larger one contains three of the first type and five of the other, so predicting its majority misses three. The unsplit node missed five under either tie choice."),
    "regularisation": (
        "Ridge shrinkage and bias",
        "A coefficient estimated from noisy data can move greatly when the sample changes. Shrinkage trades this variability against systematic error.",
        r"If an unbiased scalar estimate $X$ has variance $v$ and targets $\theta$, multiplying by $c$ gives mean squared estimation error $(1-c)^2\theta^2+c^2v$. As $c$ falls from one to zero, variance falls if $v>0$. Squared bias grows only when $\theta$ is nonzero. The optimum depends on unknown signal and noise.",
        "Shrinkage may improve held-out performance even though training error rises. Tune its strength without seeing the test outcomes.",
        "A machine’s true level is zero. Across repeated samples a fitted estimate is equally likely to be −6 or 6. A second rule halves either prediction. Which rule gives lower expected squared error, and what bias does it introduce here?",
        "The original error is 36 and the new error is 9. Symmetry about the true zero keeps both rules unbiased in this particular case. Halving an estimate for a nonzero level can introduce bias."),
    "ensembles-and-variance": (
        "Ensemble averages",
        "The value of an additional model depends on which of its errors the current models already make.",
        r"For $m$ predictions with equal variance $v$ and common pairwise correlation $\rho$, the sum has $m$ variance terms and $m(m-1)$ ordered covariance terms. Dividing by $m^2$ gives $v(\rho+(1-\rho)/m)$ for the mean.",
        "The same persistent bias in every model survives averaging. Shared training data can also induce correlated prediction errors.",
        "Four forecasts each have centred error with variance 16. A supplier offers either four exact copies of one forecast or four independent forecasts of that quality. Compare the typical size of the error after averaging.",
        "Copies reproduce the original error with standard deviation 4. For independent errors the variance of the mean is 4 × 16 / 16 = 4, so the standard deviation is 2. Specify whether the comparison uses variance or standard deviation."),
    "cluster-starts": (
        "Clustering and linkage",
        "A group defined by a chain of short links can contain two objects very far apart.",
        r"For a cluster with mean $\bar x$, expanding $\sum_i\|x_i-c\|^2$ about the mean adds $n\|c-\bar x\|^2$ to the sum at $\bar x$. Each nonempty centre update therefore minimises the fixed-assignment loss. Changing assignments can still lead to different final partitions.",
        "A nonincreasing training objective does not establish a globally best partition.",
        "A field team groups stations at positions 0, 3 and 6 km by linking every pair at most 4 km apart and joining connected stations. Does the resulting group meet a requirement that every pair be within 4 km?",
        "No. The middle station links both neighbours, so all three are connected. Yet the extremes are 6 km apart. Check the farthest pair when the requirement concerns every pair."),
    "clusters-and-mixtures": (
        "Mixture membership probabilities",
        "An observation near the boundary between two groups can support both explanations.",
        r"Let component $j$ have prior share $\pi_j$ and density $f_j$. The marginal density is the weighted sum over components. Where it is positive, dividing $\pi_j f_j(x)$ by this sum gives the conditional component probability. These probabilities sum to one at a fixed observation.",
        "Comparing raw densities silently omits unequal prior shares. Densities alone need not lie between zero and one.",
        "A packing plant produces 80% of parcels on line A. A measured mass has twice the density under B as under A, with both densities positive. A technician concludes B is the more likely source. Is this correct?",
        "No. Relative contributions are 0.8 × 1 and 0.2 × 2, favouring A by two to one. Normalising gives probability 2/3 for A. The measured evidence favours B but is insufficient to reverse the prior ordering."),
    "mixture-update": (
        "Gaussian mixture updates",
        "A partially assigned observation can still pull a fitted centre. Its influence is measured relative to the component’s total membership.",
        r"For fixed nonnegative weights $r_i$ with positive sum and a common positive variance within a component, differentiating $\sum_i r_i(x_i-\mu)^2$ gives $2\sum_i r_i(\mu-x_i)$. Setting this to zero determines the weighted mean. Updating the variance uses weighted squared deviations about this new centre.",
        "The denominator is the component’s total membership. Using the full sample count instead can pull the centre towards zero. A zero total weight leaves the update undefined.",
        "Two possible source readings are 3 and 15. Their contributions to one centre carry weights 0.6 and 0.2. A software change halves both weights. Does the location that minimises the weighted sum of squared deviations change?",
        "The whole objective is multiplied by one half, so its minimiser stays at (0.6 × 3 + 0.2 × 15)/0.8 = 6. Scaling only one contribution would generally move the centre."),
    "density-and-alerts": (
        "Kernel density estimates",
        "An anomaly rule needs a notion of neighbourhood size. Smoothing changes which observations support a new reading.",
        r"A nonnegative kernel $K$ with unit integral contributes $K((x-x_i)/h)/h$ for bandwidth $h>0$. Substituting $u=(x-x_i)/h$ shows the area stays one. Averaging over observations preserves that area even as peaks flatten or overlap.",
        "An unusual reading can be a rare legitimate mode. Evaluate the alert rule on relevant held-out examples before treating rarity as a fault.",
        "A monitor places equal unit-area rectangles around readings 0, 3 and 4 and averages their heights. At position zero a technician predicts that increasing every half-width from 2 to 5 will lower the estimate. Is that guaranteed?",
        "Initially only one rectangle contributes, giving (1/4)/3 = 1/12. Afterwards all three contribute, giving (3/10)/3 = 1/10. The height rises because extra overlaps outweigh the drop in each rectangle’s height."),
}


def build(key, rng):
    """Two independent digits give small hand-solvable variants of each calculation."""
    a, b = rng.randint(2, 9), rng.randint(2, 9)

    def problem(ask, target, hint, derivation):
        # Strip float noise from exact short decimals while preserving the rounding test.
        target = round(target, 12)
        value = f"{target:g}" if round(target, 3) == target else f"approximately {target:.3f}"
        return ask, target, hint, f"{derivation} The result is {value}."

    if key == "penalty-step":
        return problem(
            f"At weight 8, the mean data loss over three items has derivative {a}. The single penalty has derivative −{b}. "
            "Switch to the sum of data losses, keeping one penalty. Find the new weight after one descent step of size 0.1.",
            (80-3*a+b)/10, "Which derivative changes with the number of items?",
            f"The summed derivative including the penalty is 3 × {a} − {b} = {3*a-b}. "
            f"Subtract 0.1 times this derivative from 8.")
    if key == "outcome-mass":
        return problem(
            f"A wheel has {a} red, {b} blue and 5 white sectors of equal probability. Red alone earns admission. "
            "What is the chance of admission?",
            a/(a+b+5), "Count sectors with the same probability.",
            f"The {a} red sectors each carry 1/{a+b+5} of the probability.")
    if key == "event-dependence":
        return problem(
            f"Of 20 faulty and 20 working bulbs, a test flags {a} faulty and {b} working ones. "
            "Choose uniformly from the unflagged bulbs. What is the probability of a working bulb?",
            (20-b)/(40-a-b), "Form the group that remains after all flags are removed.",
            f"There are {20-b} working bulbs among {20-b} + {20-a} = {40-a-b} unflagged bulbs. Divide those counts.")
    if key == "finite-sampling":
        return problem(
            f"Draw two tokens uniformly without replacement from {a} red and {b} blue. "
            "What is the probability of matching colours?",
            (comb(a, 2)+comb(b, 2))/comb(a+b, 2), "Count the unordered pairs of each colour.",
            f"Add {comb(a,2)} red pairs and {comb(b,2)} blue pairs. Divide by the {comb(a+b,2)} possible pairs.")
    if key == "count-models":
        return problem(
            f"Each of {a} independent switches closes with probability 0.{b}. What is the probability exactly two close?",
            comb(a,2)*(b/10)**2*(1-b/10)**(a-2), "Fix the pair that closes and count the possible pairs.",
            f"There are {comb(a,2)} pairs, each requiring two closures and {a-2} nonclosures. "
            f"Multiply that count by 0.{b}² and by 0.{10-b} raised to {a-2}.")
    if key == "success-counts":
        return problem(
            f"A machine independently produces an acceptable part with chance 0.{b} per attempt. "
            f"How many attempts on average are needed to obtain {a} acceptable parts?",
            10*a/b, "Break the run into waits for one more success.",
            f"The mean wait through one success is 1/0.{b} attempts. Multiply by {a}.")
    if key == "rare-counts":
        return problem(
            f"Each of {100*a} independent stamps has chance 0.00{b} of a misprint. "
            "Find the probability of exactly one using the exact count law.",
            100*a*(b/1000)*(1-b/1000)**(100*a-1), "Specify which one misprints and require all others to print correctly.",
            f"Each of {100*a} choices requires one misprint with chance 0.00{b} and {100*a-1} successes. "
            f"Multiply {100*a} × 0.00{b} by {(1-b/1000):.3f} raised to {100*a-1}.")
    if key == "waiting-times":
        return problem(
            f"Requests arrive as a homogeneous Poisson process at {b} per hour. After five quiet minutes, "
            f"what is the probability of no requests in the next {a} minutes?",
            exp(-a*b/60), "Match the rate to the length of the future interval.",
            f"Independent increments leave the new count unaffected. Its mean is {a*b}/60, so the zero probability is exp(−{a*b}/60).")
    if key == "hazard":
        return problem(
            f"Surviving units face a constant hazard of 0.0{a} per year. What fraction of today's survivors "
            f"are expected to fail in the next {b} years?",
            1-exp(-a*b/100), "First compute the fraction that survives.",
            f"The integrated hazard is {a*b}/100. Subtract the survival fraction exp(−{a*b}/100) from one.")
    if key == "order-statistics":
        return problem(
            f"{a} independent searches each finish before noon with probability 0.{b}. "
            "What is the probability the first result arrives before noon?",
            1-(1-b/10)**a, "What must happen to every search for the first one to be late?",
            f"The probability none finishes before noon is 0.{10-b} raised to {a}. Take the complement.")
    if key == "normal-scores":
        return problem(
            f"A normal measurement has mean 100 and standard deviation {b}. What reading has standard score {a/2:g}?",
            100+a*b/2, "Convert standard deviations back into the original units.",
            f"Multiply the score {a/2:g} by {b}, then add the mean of 100.")
    if key == "transformed-variables":
        return problem(
            f"An error is uniform from −{a} to {b}. A warning fires when its absolute value exceeds 2. "
            "What is the warning probability?",
            (a+b-4)/(a+b), "Which signed errors avoid the warning?",
            f"The safe interval [−2, 2] has length four. The two tails together have length {a+b-4} out of {a+b}.")
    if key == "sums-of-variables":
        return problem(
            f"Independent delays in minutes are uniform from 0 to {a} and from 0 to {b}. "
            "What is the probability their sum is at most two minutes?",
            2/(a*b), "Sketch the allowed pairs under a line of slope −1.",
            f"The right triangle with legs 2 has area 2. It fits in the rectangle of area {a*b}. Divide these areas.")
    if key == "ratios":
        return problem(
            f"X is uniform on (0, 10) and Y is independently uniform on ({a-1}, {a}). "
            f"What is the probability that X/Y is below 0.{b}?",
            b*(a-.5)/100, "At a fixed y, how long is the allowed interval for X?",
            f"For fixed y, the probability is 0.{b} × y / 10 because the cutoff never exceeds 10. "
            f"Average using the midpoint {a-.5:g} for y.")
    if key == "gaussian-radius":
        return problem(
            f"Two independent standard normal coordinates give distance R from the origin. "
            f"What is the probability R lies between 0.{a} and {b/2:g}?",
            exp(-a*a/200)-exp(-b*b/8), "Subtract the probabilities outside the two circles.",
            f"The tail beyond radius r is exp(−r²/2). Subtract exp(−{b*b}/8) from exp(−{a*a}/200).")
    if key == "conditional-means":
        return problem(
            f"A point is uniform on the triangle with vertices (0, 0), ({a+b}, 0) and (0, {a+b}). "
            f"After observing x = {a}, find the mean of y along the conditional slice.",
            b/2, "The upper edge has slope −1.",
            f"At x = {a}, the height runs from zero to {a+b} − {a} = {b}. The slice is uniform, so use its midpoint.")
    if key == "sums-and-variation":
        return problem(
            f"Two readings have standard deviations {a} and {b} and correlation 0.5. Find the variance of their difference.",
            a*a+b*b-a*b, "How does the cross term enter a squared difference?",
            f"The covariance is {a*b}/2. Subtract twice this from {a*a} + {b*b}.")
    if key == "averages-and-approximation":
        return problem(
            f"Each of {a*a} independent observations has standard deviation {b}. "
            "Find the standard deviation of their mean.",
            b/a, "Compute variance first. The mean divides the sum by the sample size.",
            f"The variance of the mean is {b*b}/{a*a}. Its positive square root is {b}/{a}.")
    if key == "shared-noise":
        return problem(
            f"Two readings per day for two days measure a constant. Each day adds an independent offset with variance {a}. "
            f"Each reading also adds independent noise of variance {b}, independent of all offsets. Find the variance of the four-reading mean.",
            a/2+b/4, "Write the weight on each daily offset before squaring it.",
            f"The mean averages two offsets and four private errors. Add {a}/2 and {b}/4.")
    if key == "tail-bounds":
        return problem(
            f"A nonnegative delay has mean {b} minutes. What upper bound does Markov give for a delay of at least {a+b} minutes?",
            b/(a+b), "Compare the mean with the contribution from long delays alone.",
            f"Each long delay contributes at least {a+b} minutes. Divide {b} by {a+b}.")
    if key == "covariance-and-prediction":
        return problem(
            f"Independent centred signal S and noise N have variances {a} and {b}. "
            "What slope best predicts S from S + N under expected squared loss using a linear rule?",
            a/(a+b), "Find the covariance of the observed sum and the desired signal.",
            f"Only S contributes to the covariance, giving {a}. Divide by the input variance {a+b}.")
    if key == "gaussian-conditioning":
        return problem(
            f"Jointly normal X and Y have means 0 and 10, standard deviations 2 and {b}, and correlation −0.5. "
            f"Find the conditional mean of Y given X = {a}.",
            10-a*b/4, "Express the observed X in standard deviation units.",
            f"The observed score is {a}/2. Multiply by −0.5 and by {b}, then add 10.")
    if key == "prediction-time":
        return problem(
            f"A constant forecast minimises training absolute error on observations 0, {a} and {a+b}. "
            f"Find its mean absolute error on held-out values {a+b} and {b}.",
            (b+abs(a-b))/2, "Which constant minimises absolute error on the training data?",
            f"Use the training median {a}. The held-out errors in magnitude are {b} and {abs(a-b)}. Average them.")
    if key == "data-audit":
        return problem(
            f"A validated survey logs one length of {a} metres and one of {b} centimetres. "
            "Find the mean in metres with equal weights.",
            (100*a+b)/200, "Choose one unit before adding.",
            f"The total in centimetres is {100*a+b}. Divide by two for the mean and by 100 for metres.")
    if key == "array-axes":
        return problem(
            f"A training column contains {a} and {a+2*b}. Subtract its mean and divide by its population standard deviation "
            "(variance divisor two). What value replaces a new observation of 12?",
            (12-a-b)/b, "Fit both transformations on the two training entries.",
            f"The mean is {a+b} and the deviations are ±{b}. Divide 12 − {a+b} by {b}.")
    if key == "line-fit":
        return problem(
            f"Fit a straight line with intercept by unweighted least squares to (−1, {a}), (0, 3) and (1, {b}). "
            "Find the intercept.",
            (a+3+b)/3, "Where does the fitted line pass relative to the means?",
            f"The mean input is zero, so the intercept equals the mean response ({a} + 3 + {b})/3.")
    if key == "likelihood-and-loss":
        return problem(
            f"On a single reading, models A and B have residuals {a} and {b}. Each assumes centred Gaussian noise "
            "of standard deviation 2. Find A’s negative log likelihood minus B’s, using natural logs.",
            (a*a-b*b)/8, "The common normalisation cancels.",
            f"Subtract the squared residuals in order, {a*a} − {b*b}, and divide by twice the common variance, 8.")
    if key == "naive-bayes":
        return problem(
            f"A device is faulty with chance 1/3. Two lights are conditionally independent given fault status. "
            f"Their activation chances are 0.{a} and 0.5 if faulty, 0.{b} and 0.25 otherwise. "
            "Both light up. Find the probability of a fault.",
            a/(a+b), "Weight the joint likelihood under each state by its prior.",
            f"The two joint weights are {a}/60 and {b}/60. Divide the first by their sum.")
    if key == "softmax":
        return problem(
            f"A softmax classifier has scores 1200, 1200 + ln({a}) and 1200 + ln({b}). "
            "What is the probability of class three?",
            b/(1+a+b), "Remove the shared offset before exponentiating.",
            f"Shift by −1200 to get weights 1, {a}, {b}. Divide {b} by {1+a+b}.")
    if key == "network-output":
        return problem(
            f"A network has output {a+b} max(0, x − {a}) + {b}x. Find its derivative at x = {b+.5:g}.",
            b + (a+b if b >= a else 0), "Check the rectifier before adding the two path derivatives.",
            f"The inner value is {b+.5-a:g}. Add the direct slope {b} and the rectified path's slope "
            f"{a+b if b >= a else 0}.")
    if key == "validation-design":
        return problem(
            f"A test has two sites. The first has {a} errors in 10 predictions and the second has {b} in 20. "
            "Give each site equal weight. What mean error fraction results?",
            (2*a+b)/40, "Compute one rate per site.",
            f"The two rates are {a}/10 and {b}/20. Add them and divide by two.")
    if key == "paired-errors":
        return problem(
            f"On three independent sites drawn from the same population, paired loss differences are {a}, −{b} and 0. "
            "Estimate the standard error of their mean using sample variance with divisor two.",
            ((a*a+a*b+b*b)/9)**.5, "Start with the three deviations from their mean.",
            f"The mean is ({a} − {b})/3. The sum of squared deviations is {a*a+b*b} − {((a-b)**2)}/3. "
            "Divide by two for the sample variance, divide by three for the mean, then take the square root.")
    if key == "decision-costs":
        return problem(
            f"A false alarm costs {a} units and a miss costs {b}. Correct actions are free. "
            "At which event probability do the two expected costs tie?",
            a/(a+b), "Write the cost of each action as a function of event probability p.",
            f"Solve {a}(1 − p) = {b}p, so {a+b}p = {a}.")
    if key == "ranking-and-calibration":
        return problem(
            f"Twenty cases all receive probability 0.{a}. Exactly {b} events occur. "
            "What is the observed event fraction minus the forecast probability?",
            (b-2*a)/20, "Keep the sign when comparing the observed rate with the forecast.",
            f"The observed fraction is {b}/20. Subtract {2*a}/20.")
    if key == "distance-and-features":
        return problem(
            f"Two neighbours have responses 5 and 12 at distances {a} and {b} respectively. "
            "Predict using their weighted mean with weights inversely proportional to distance.",
            (5*b+12*a)/(a+b), "Divide the weighted sum by the total weight.",
            f"Multiplying both inverse distances by {a*b} gives equivalent weights {b} and {a}. "
            f"Divide {5*b+12*a} by {a+b}.")
    if key == "tree-splits":
        return problem(
            f"Two children of a binary split each contain ten rows, with {a} and {b} positives respectively. "
            "With equal row weights, compute the reduction in Gini impurity.",
            (a-b)**2/200, "Compare the parent impurity with the equally weighted average of the children.",
            f"The positive rates are {a}/10 and {b}/10. For equal groups, expanding the Gini reduction gives "
            f"half the squared difference of these rates, or {(a-b)**2}/200.")
    if key == "regularisation":
        return problem(
            f"Minimise $(w-{a+b})^2/2+" + r"\lambda w^2/2$ over real w. "
            f"Which nonnegative penalty coefficient makes the solution equal to {a}?",
            b/a, "Set the derivative to zero at the required weight.",
            f"The data derivative there is −{b}. The penalty derivative must be {b}, so divide {b} by {a}.")
    if key == "ensembles-and-variance":
        return problem(
            f"Two independent prediction errors have variances {a} and {b}. Find the variance of their unweighted mean.",
            (a+b)/4, "The mean is half their sum. How does halving affect variance?",
            f"Independence gives sum variance {a+b}. Multiply by the square of 1/2.")
    if key == "cluster-starts":
        return problem(
            f"Two groups on a line are (0, {a}) and ({a+b}, {a+b+2}). "
            "What is their complete-link distance using absolute distance?",
            a+b+2, "Which cross-group pair is farthest apart?",
            f"The two extreme points lie in different groups. Subtract 0 from {a+b+2}.")
    if key == "clusters-and-mixtures":
        return problem(
            f"A two-component mixture has prior shares {a}/{a+b} for A and {b}/{a+b} for B. "
            "At a point with positive density in both components, what density ratio A to B makes the responsibilities equal?",
            b/a, "Set the two prior-weighted densities equal.",
            f"The density ratio must cancel the prior odds {a}/{b}. Take the reciprocal.")
    if key == "mixture-update":
        return problem(
            f"Measurements 0 and 10 have responsibilities 0.{a} and 0.{b} for a Gaussian component. "
            "After updating the mean, find the weighted mean squared deviation about that new mean. Divide by the sum of weights.",
            100*a*b/(a+b)**2, "Use the same responsibilities in the first and second moments.",
            f"The mean is {10*b}/{a+b}. Subtract its square from the weighted second moment {100*b}/{a+b}.")
    if key == "density-and-alerts":
        return problem(
            f"A one-dimensional estimate averages 12 equal-area uniform kernels of unit mass, each with half-width {a}. "
            f"A point lies inside exactly {b} kernels and on no boundary. Find its estimated density.",
            b/(24*a), "Each kernel spreads unit mass over its full width.",
            f"Add {b} contributions of height 1/{2*a}, then divide by 12.")
    raise KeyError(key)
