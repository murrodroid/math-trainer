"""Signal estimation, hidden dynamics and nonlinear prediction."""

from .signal_types import Chapter


CHAPTERS = {
    "bayesian": Chapter(
        "Bayesian signal estimation and MAP",
        "A strain gauge reports a sudden jump. Earlier measurements make that jump surprising, but the "
        "gauge itself is noisy. Keep the plausible strain values and their relative support until you "
        "know what a wrong estimate will cost.",
        (
            ("Update a distribution",
             r"Let $X$ denote the unknown strain and $Y$ the reading. The prior density $p(x)$ describes "
             r"uncertainty before this reading. The sensor model gives a likelihood $p(y\mid x)$ at the "
             r"observed $y$. Multiplying and normalising gives $p(x\mid y)=p(y\mid x)p(x)/p(y)$, where "
             r"$p(y)=\int p(y\mid u)p(u)\,du$ must be positive and finite. For discrete alternatives, "
             "use masses and a sum."),
            ("Choose what to report",
             r"The maximum a posteriori estimate (MAP) maximises $p(x\mid y)$. For a discrete state it "
             "minimises the probability of reporting the wrong state. For a continuous signal it selects "
             r"a density peak in the chosen coordinates. Maximum likelihood maximises $p(y\mid x)$ alone. "
             "Under absolute error a posterior median is optimal."),
            ("Why squared error selects the mean",
             r"With finite second moment, write $m=E[X\mid y]$. Expand $X-a=(X-m)+(m-a)$. The cross term "
             r"averages to zero conditional on $y$, so $E[(X-a)^2\mid y]=\mathrm{Var}(X\mid y)+(m-a)^2$. "
             "The minimum mean square error estimate (MMSE) is therefore the posterior mean. Its remaining "
             "conditional risk is the posterior variance."),
            ("Combine independent Gaussian errors",
             r"Suppose $X\sim N(m_0,P)$ and $Y=X+V$ with independent $V\sim N(0,R)$ and positive variances. "
             r"Twice the negative log posterior, up to a constant, is $(x-m_0)^2/P+(y-x)^2/R$. "
             r"Completing the square gives posterior variance $S=(1/P+1/R)^{-1}$ and mean "
             r"$S(m_0/P+y/R)$. The sharper source receives more weight. The Gaussian mode equals its mean."),
        ),
        (
            r"Take a prior mean of 2 and variance 4. A sensor with noise variance 8 reports 8. "
            r"The prior precision is $1/4$, twice the sensor precision $1/8$.",
            r"Adding precisions gives $3/8$, so $S=8/3$. The updated estimate is "
            r"$(8/3)(2/4+8/8)=4$. It moves one third of the distance from the prior mean to the reading.",
            r"For another reading of the same strain with fresh independent noise, the predictive mean "
            r"is still 4. The predictive variance is $8/3+8=32/3$ because both strain uncertainty and "
            "new sensor noise contribute.",
        ),
        "A mean can fall in a valley between two posterior peaks. Check the loss and the shape of the "
        "distribution before interpreting the estimate as a likely signal value.",
        "A pulse has posterior mass 0.7 at amplitude 0 and 0.3 at amplitude 10. Which unrestricted "
        "numerical estimate minimises squared error, and which state minimises the chance of a wrong label?",
        r"The mean is $0.7(0)+0.3(10)=3$. Its expected squared error is 21, compared with 30 at zero. "
        "For a state label, choose 0. It is correct with probability 0.7.",
        ("bayes", "conditional-means", "gaussian-conditioning"),
    ),
    "em": Chapter(
        "Expectation maximisation for Gaussian mixtures",
        "A microphone records quiet and busy periods. You have the energy of each frame but no labels. "
        "A frame between the two typical levels could come from either regime. Let it contribute to both "
        "fits in proportion to the current evidence.",
        (
            ("Model a hidden label",
             r"Treat frames $x_i$ as independent draws. A hidden label $z_i=k$ has probability $\pi_k$, "
             r"with nonnegative shares summing to one. Component $k$ has Gaussian density $g_k$ with "
             r"mean $\mu_k$ and positive definite covariance $\Sigma_k$. The observed log likelihood "
             r"$\ell=\sum_i\log\sum_k\pi_k g_k(x_i)$ couples all components inside each logarithm."),
            ("E step · assign fractional counts",
             r"With current parameters, Bayes’ rule gives the responsibility "
             r"$r_{ik}=\pi_k g_k(x_i)/\sum_j\pi_j g_j(x_i)$. Each row sums to one. For distant points, "
             "compute log contributions and subtract their maximum before exponentiating and normalising. "
             "The common factor cancels."),
            ("M step · refit with fixed weights",
             r"Maximise $\sum_{i,k}r_{ik}\log(\pi_k g_k(x_i))$. With $n$ frames and $N_k=\sum_i r_{ik}>0$, "
             r"the share constraint gives $\pi_k=N_k/n$. Differentiating the weighted quadratic in the mean "
             r"gives $\mu_k=\sum_i r_{ik}x_i/N_k$. With $d_{ik}=x_i-\mu_k$ using the new mean, the free "
             r"covariance update is $\Sigma_k=\sum_i r_{ik}d_{ik}d_{ik}^T/N_k$ when this is positive definite."),
            ("Why the likelihood can only improve or stay flat",
             r"Inside each log, write the mixture as a weighted average of $\pi_k g_k(x_i)/r_{ik}$ "
             "for positive responsibilities. Concavity of log gives a lower bound by averaging the logs. "
             "The E step makes those ratios equal across components, so the bound touches the current "
             "likelihood. The M step raises or maintains that bound. Repeat until improvement is small."),
        ),
        (
            r"Use two scalar readings 0 and 2, starting means 0 and 2, equal shares and a common variance "
            r"held fixed at $1/\log 2$ with natural log. At 0, the far density divided by the near one is "
            r"$\exp(-2\log 2)=1/4$.",
            r"The first reading gives weights $(4/5,1/5)$, the second $(1/5,4/5)$. Each component receives "
            "one effective observation, so both shares remain one half.",
            r"The first new mean is $0(4/5)+2(1/5)=0.4$ and the other is 1.6. Both move inward because "
            "neither assignment was certain.",
        ),
        "Monotone likelihood gives no global optimality guarantee. A free covariance can collapse around "
        "one frame, driving mixture density arbitrarily high. Compare starts and constrain variances when needed.",
        "Two components start with identical means, covariances and positive shares equal to each other. "
        "Will exact ordinary EM separate them if their updates exist?",
        "No. They receive equal responsibilities on every frame, hence identical weighted statistics. "
        "Each iteration preserves the symmetry. Distinct initial means can break it.",
        ("clusters-and-mixtures", "mixture-update", "likelihood-and-loss"),
    ),
    "state-space": Chapter(
        "State-space models and smoothing",
        "A receiver drops several position readings. A tracker can still predict where the transmitter "
        "might be. Later, the full recording may let you reconstruct the missing stretch more accurately. "
        "The difference is which observations are available at the time of the estimate.",
        (
            ("Choose a state that carries the past",
             r"Let $x_t$ be a hidden state and $y_t$ an observation. For a moving source, position alone "
             "may be insufficient because two sources at the same point can have different velocities. "
             r"Choose a state so that given $x_t$, the next state is independent of the earlier history "
             "and the current observation depends only on the current state with fresh noise."),
            ("Factor the sequence",
             r"With an initial law $p(x_1)$, transitions $p(x_t\mid x_{t-1})$ and conditionally independent "
             r"observations $p(y_t\mid x_t)$, multiply the initial law by one transition per step after "
             "the first and one observation factor per time. A discrete hidden state gives a hidden Markov "
             "model. With linear state transitions and linear observations, a Gaussian initial state and "
             "independent additive Gaussian noises, a Kalman filter gives the exact filtered mean and covariance."),
            ("Predict and filter",
             r"Write $y_{1:t}$ for all readings through time $t$. To predict, average the transition "
             r"$p(x_t\mid x_{t-1})$ over the filtered law $p(x_{t-1}\mid y_{1:t-1})$ by integration or "
             r"summation. Multiply the predicted law by $p(y_t\mid x_t)$ and normalise to get "
             r"$p(x_t\mid y_{1:t})$. If the reading is missing for reasons independent of the state "
             "and signal, keep the prediction."),
            ("Revisit the past",
             r"For a recording ending at $T>t$, a smoother uses $p(x_t\mid y_{1:T})$. Given the state, "
             "the future evidence is independent of past observations. Multiply the filtered law by "
             r"$p(y_{t+1:T}\mid x_t)$ and normalise. This backward likelihood can favour trajectories "
             "that looked unlikely when only the early data were available."),
        ),
        (
            "A transmitter is active with filtered probability 0.6. It stays active with probability "
            "0.8 and switches from idle to active with probability 0.2. The next predicted active "
            r"probability is $0.6(0.8)+0.4(0.2)=0.56$.",
            "A detector fires with probability 0.75 when active and 0.25 when idle. It fires at the next "
            r"step. The total probability of this event was $0.56(0.75)+0.44(0.25)=0.53$. The new filtered "
            r"active probability is $0.42/0.53\approx0.792$.",
            r"Looking back, the firing probability given earlier activity was $0.8(0.75)+0.2(0.25)=0.65$. "
            r"The earlier probability revises to $0.6(0.65)/0.53\approx0.736$. This is a smoothed estimate.",
        ),
        "Reporting smoothed accuracy for a real-time alarm allows future data into its evaluation. Track "
        "the time of the state and the last usable observation separately.",
        "A recorder drops a frame precisely when the signal exceeds its range. Can the tracker simply "
        "skip the observation update?",
        "No. The missing frame reports a threshold event. Weight each candidate state by the probability "
        "of exceeding the range in that state, then normalise.",
        ("prediction-time", "bayes", "state-and-horizon"),
    ),
    "hmm": Chapter(
        "Hidden Markov models and Viterbi decoding",
        "A motor switches between two operating modes. A brief change in sound may be a genuine switch "
        "or an unusual frame in the same mode. Ask whether you need the probability of each mode at one "
        "instant or the most plausible sequence for the entire recording.",
        (
            ("Sum over possible histories",
             r"Use initial probabilities $\pi_i$, transition rows $A_{ij}=P(z_{t+1}=j\mid z_t=i)$ and "
             r"emission masses $b_i(y)=P(y_t=y\mid z_t=i)$ for a hidden Markov chain $z_t$. The current "
             "state determines the distribution of the next. Observations are independent given the "
             r"state sequence. The forward mass $\alpha_t(i)=P(y_{1:t},z_t=i)$ "
             r"starts at $\pi_i b_i(y_1)$. Collecting paths by predecessor gives "
             r"$\alpha_{t+1}(j)=b_j(y_{t+1})\sum_i\alpha_t(i)A_{ij}$. Summing the final masses gives "
             "the probability of the recording."),
            ("Bring future evidence backwards",
             r"Set $\beta_T(i)=1$ at the final time. The probability of future readings from state $i$ is "
             r"$\beta_t(i)=\sum_j A_{ij}b_j(y_{t+1})\beta_{t+1}(j)$. Normalise $\alpha_t(i)\beta_t(i)$ "
             r"across states to obtain the smoothed probabilities $\gamma_t(i)$ for a possible recording. "
             "For long sequences use scaled messages or log probabilities to avoid underflow."),
            ("Recover a single path",
             r"Viterbi keeps the best joint path mass ending at each state. Start with $\delta_1=\alpha_1$ "
             r"and update $\delta_{t+1}(j)=b_j(y_{t+1})\max_i\{\delta_t(i)A_{ij}\}$. Save each winning "
             "predecessor. Trace backwards from the largest final score. This works because histories ending "
             "in the same state share the same future factors."),
            ("Learn the transition law",
             r"Baum–Welch applies EM. Normalise $\alpha_t(i)A_{ij}b_j(y_{t+1})\beta_{t+1}(j)$ across "
             r"all pairs to get expected transition indicators $\xi_t(i,j)$. Sum over $t<T$ and normalise "
             r"each positive-total row to refit $A$. Refit discrete emission probabilities from symbol "
             r"counts weighted by $\gamma_t(i)$ and the initial law from $\gamma_1$."),
        ),
        (
            "Start equally likely in modes A and B. Each mode persists with probability 0.75. The first "
            "observed symbol has emission probabilities 0.8 and 0.2 respectively. The second symbol has "
            "probabilities 0.2 and 0.8. The forward masses after the first symbol are 0.4 and 0.1.",
            r"At the second frame the masses are $(0.4(0.75)+0.1(0.25))0.2=0.065$ for A and "
            r"$(0.4(0.25)+0.1(0.75))0.8=0.14$ for B. Hence the probability of ending in B given both "
            r"readings is $0.14/0.205\approx0.683$.",
            r"The four paths AA, AB, BA and BB carry masses $0.06,0.08,0.005,0.06$. The best path AB "
            r"has posterior probability $0.08/0.205\approx0.390$. Other paths together hold more mass.",
        ),
        "Choosing the most probable state separately at each time can give a forbidden transition. "
        "Use path decoding when the whole trajectory has to be feasible.",
        "If both modes give a new observation the same positive probability, can the filtered mode "
        "probabilities still change from the previous frame?",
        "Yes. The transition step may change the predicted probabilities. The common emission factor "
        "then cancels during normalisation, leaving that new prediction unchanged.",
        ("bayes", "bellman-step", "mixture-update"),
    ),
    "kalman": Chapter(
        "Kalman filtering and uncertainty",
        "A range sensor sees position but misses velocity. If a tracker predicts a position that is "
        "consistently too low, it may also be underestimating speed. The Kalman gain decides how far a "
        "single position surprise should move each part of the state.",
        (
            ("Predict the hidden state",
             r"Model $x_t=F x_{t-1}+w_t$ and $y_t=H x_t+v_t$ with a Gaussian initial state. Take "
             r"independent, zero-mean Gaussian process and measurement noises with covariances $Q$ and "
             r"$R$, independent over time and of the initial state. Starting with filtered mean $m$ and "
             r"covariance $P$, linearity gives $m^-=Fm$. Independence gives $P^-=FPF^T+Q$."),
            ("Measure the surprise",
             r"The innovation $e=y_t-Hm^-$ is the unexpected part of the reading. Its covariance is "
             r"$S=HP^-H^T+R$. The cross-covariance between the prediction error $x_t-m^-$ and $e$ "
             r"is $P^-H^T$ because the new measurement noise is independent of the state."),
            ("Derive the gain",
             r"Try a correction $m^+=m^-+Ke$. At a least-squares optimum the corrected error must be "
             r"orthogonal in expectation to the innovation, so $P^-H^T-KS=0$. For invertible $S$, "
             r"$K=P^-H^TS^{-1}$. In software solve a linear system. Joint Gaussianity makes this "
             "linear correction the exact conditional mean."),
            ("Update the uncertainty",
             r"Subtracting $Ke$ removes covariance $KSK^T$, leaving $P^+=P^--KSK^T$. Equivalently, "
             r"write the corrected error as $(I-KH)(x_t-m^-)-Kv_t$. Its covariance is "
             r"$(I-KH)P^-(I-KH)^T+KRK^T$. This Joseph form reduces the risk of losing positive "
             "semidefiniteness through subtraction in finite precision."),
        ),
        (
            r"Take position and velocity with prior mean $(1,2)^T$ and covariance $I$. Over one time "
            r"unit add velocity to position and keep velocity unchanged, so $F$ has rows $(1,1)$ and "
            r"$(0,1)$. With $Q=I$ the prediction is $(3,2)^T$ and $P^-$ has rows $(3,1)$ and $(1,2)$.",
            r"Observe position 7 with $H=(1,0)$ and $R=1$. The innovation is $7-3=4$, its variance "
            r"is $3+1=4$ and $K=(3/4,1/4)^T$. The corrected state mean is $(6,3)^T$.",
            r"The new position variance is $3-4(3/4)^2=3/4$. The velocity variance falls to "
            r"$2-4(1/4)^2=7/4$ because the predicted errors were correlated.",
        ),
        "The innovation is a realised error in observation units. Its covariance is a model prediction "
        "in squared units. Substituting the squared current residual for that covariance changes the filter.",
        "In a scalar model with unit observation gain, keep the predicted variance positive and fixed. "
        "What happens as measurement noise variance grows without bound?",
        r"The gain $P^-/(P^-+R)$ tends to zero. For a fixed reading the posterior mean approaches the "
        "prediction and the posterior variance approaches the predicted variance.",
        ("gaussian-conditioning", "covariance-and-prediction", "matrix-structure"),
    ),
    "kernels": Chapter(
        "Kernels and feature spaces",
        "Two short signal frames may differ by an overall sign, yet carry the same energy pattern. A "
        "linear predictor on raw samples treats a frame and its negative as opposites. A feature map "
        "built from products of samples can give both frames the same representation.",
        (
            ("Work through inner products",
             r"Map an input $x$ to a vector $\phi(x)$ in a real Hilbert space, a complete inner product "
             r"space. A kernel evaluates $k(x,z)=\langle\phi(x),\phi(z)\rangle$. A method expressed "
             "through inner products can now use nonlinear features without writing out each coordinate. "
             r"The training Gram matrix has entries $K_{ij}=k(x_i,x_j)$."),
            ("Check that a similarity is valid",
             r"A real kernel must be symmetric and produce a positive semidefinite Gram matrix on every "
             r"finite input list. Indeed $c^TKc=\|\sum_i c_i\phi(x_i)\|^2\geq0$. Conversely this "
             "condition lets us construct a feature space. Use formal combinations of input symbols, "
             "take their inner products by bilinear extension of the kernel, identify zero-distance "
             "vectors and complete the resulting space."),
            ("Recover a value by taking an inner product",
             r"In the canonical feature space take $\phi(x)=k(x,\cdot)$. A finite sum "
             r"$f=\sum_i a_i k(x_i,\cdot)$ satisfies $\langle f,k(x,\cdot)\rangle=\sum_i a_i k(x_i,x)=f(x)$. "
             r"Cauchy–Schwarz gives $|f(x)|\leq\|f\|\sqrt{k(x,x)}$, so evaluation extends to limits. "
             r"The completed function space is called a reproducing kernel Hilbert space (RKHS)."),
            ("Keep only useful directions",
             r"Consider $f(x)=\langle w,\phi(x)\rangle$ with loss depending on training predictions and "
             r"a strictly increasing penalty on $\|w\|$. Split $w$ into its projection onto the span of "
             "training features and an orthogonal remainder. Dropping the remainder preserves every "
             "training prediction and strictly reduces the penalty if the remainder is nonzero. This "
             r"representer argument gives $f(x)=\sum_i a_i k(x_i,x)$ at an optimum."),
            ("Set a scale for local similarity",
             r"The Gaussian radial basis kernel $k(x,z)=\exp(-\|x-z\|^2/(2s^2))$ uses bandwidth $s>0$. "
             "Narrow kernels connect close frames, while broad kernels can make all columns nearly alike. "
             "Scale channels with different units using training data before selecting a bandwidth."),
        ),
        (
            r"For two samples per frame, take $k(x,z)=(x^Tz)^2$. Expanding the square gives an explicit "
            r"map $\phi(x)=(x_1^2,\sqrt{2}x_1x_2,x_2^2)^T$. The middle factor supplies the coefficient "
            "two on the cross term.",
            r"Take $x=(1,2)^T$ and $z=(2,-1)^T$. Their dot product vanishes, and both squared lengths "
            r"equal 5. The Gram matrix for these frames is therefore $25I$.",
            r"Replace $z$ with $-x$. Both features now coincide, so all four entries become 25. "
            r"The direction $(1,-1)^T$ has zero quadratic form. The kernel is valid even though the "
            "matrix is singular.",
        ),
        "A successful check on one dataset gives evidence for that matrix only. A single negative "
        "quadratic form on any dataset suffices to rule out the kernel.",
        "A proposed symmetric similarity assigns self-similarity 1 to both frames and cross-similarity 2. "
        "Can it be an inner product after a feature map?",
        r"No. For $c=(1,-1)^T$, the quadratic form is $1+1-2(2)=-2$. It would represent a negative "
        "squared distance between the features.",
        ("positive-definite", "orthogonality", "distance-and-features"),
    ),
    "kernel-ridge": Chapter(
        "Kernel ridge regression",
        "A calibration curve bends as the input level rises. You want nearby signal frames to share "
        "information while resisting accidental fluctuations in individual labels. A kernel sets the "
        "notion of similarity. A penalty decides how much the fitted function can follow the labels.",
        (
            ("Set up a regularised fit",
             r"For $n$ labelled frames $(x_i,y_i)$ use $f(x)=\langle w,\phi(x)\rangle$ with no separate "
             r"intercept. Minimise $\sum_i(y_i-f(x_i))^2+\lambda\|w\|^2$ for $\lambda>0$. "
             r"A component of $w$ perpendicular to every training feature can only increase the cost. "
             r"Thus take $w=\sum_i a_i\phi(x_i)$. With $K_{ij}=k(x_i,x_j)$ the predictions are $Ka$ "
             r"and the squared norm is $a^TKa$."),
            ("Solve without cancelling a singular matrix",
             r"The coefficient objective is $\|y-Ka\|^2+\lambda a^TKa$. Its gradient is "
             r"$2K((K+\lambda I)a-y)$ by symmetry. A sufficient way to set it to zero is to solve "
             r"$(K+\lambda I)a=y$. The shifted matrix is positive definite because $K$ is positive "
             "semidefinite. Convexity ensures a minimum. Even if other coefficient vectors minimise "
             "the objective, their differences in the null space of the Gram matrix represent zero "
             "change in the fitted function."),
            ("See which directions shrink",
             r"For an eigenvector $u$ of $K$ with eigenvalue $d$, the fitted component is "
             r"$u^TKa=d\,u^Ty/(d+\lambda)$. Large eigenvalues preserve most of the corresponding "
             "label component. Small eigenvalues receive strong shrinkage. A component with zero "
             "eigenvalue cannot be fitted at all."),
            ("Predict a new response",
             r"For a new frame $x$ construct $k_x$ with entries $k(x_i,x)$ in training order. "
             r"Return $k_x^Ta$. Select bandwidth and penalty together on held-out recordings. "
             "Keep overlapping frames from a recording together if the goal is performance on new recordings."),
        ),
        (
            r"Take two training frames with Gram matrix rows $(2,1)$ and $(1,2)$, labels $(4,0)^T$ "
            r"and $\lambda=1$. The system becomes $3a_1+a_2=4$ and $a_1+3a_2=0$.",
            r"The second equation gives $a_1=-3a_2$. Substitution gives $a=(1.5,-0.5)^T$. The fitted "
            r"training values are $(2.5,0.5)^T$. Their residual vector equals $\lambda a$, a quick check "
            "from the shifted system.",
            r"With a linear kernel, a frame halfway between the training inputs has kernel vector $(1.5,1.5)^T$. Its "
            r"prediction is $1.5(1.5-0.5)=1.5$, the average of the two fitted values.",
        ),
        r"Replacing the sum of squared errors by their mean changes the relative penalty. With a mean "
        r"and coefficient $\lambda$, the shifted matrix is $K+n\lambda I$.",
        "Two identical frames have labels 1 and 5. Can a very small positive penalty fit both exactly? "
        "Assume the common feature vector is nonzero and these are the only observations.",
        "No. Every function gives identical predictions at identical inputs. As the penalty tends to zero "
        "the common fitted value approaches 3, which minimises the sum of their squared residuals.",
        ("regularisation", "eigenvectors", "validation-design"),
    ),
    "svr": Chapter(
        "Support vector regression",
        "A sensor has a known tolerance. Fitting every small deviation consumes model capacity without "
        "improving the engineering decision. Support vector regression (SVR) lets you specify a band "
        "of acceptable errors and charge for departures beyond it.",
        (
            ("Give the residual a tolerance",
             r"Use $f(x)=\langle w,\phi(x)\rangle+b$ with unpenalised intercept $b$. For residual "
             r"$r_i=y_i-f(x_i)$ and tolerance $\epsilon\geq0$, the loss is "
             r"$\max(0,|r_i|-\epsilon)$. Inside the tube the loss is flat. Beyond it each extra unit "
             "costs the same, which limits the marginal penalty for a large vertical error."),
            ("Write the constrained problem",
             r"Introduce nonnegative slacks $\xi_i,\xi_i^*$ and require $r_i\leq\epsilon+\xi_i$ and "
             r"$-r_i\leq\epsilon+\xi_i^*$. Minimise $\|w\|^2/2+C\sum_i(\xi_i+\xi_i^*)$ for $C>0$. "
             "For fixed predictions each slack takes its smallest feasible value, reproducing the "
             "tube loss. Increasing the cost of violations favours a closer fit."),
            ("Identify the support vectors",
             r"Assign multipliers $\alpha_i,\alpha_i^*$ to the two inequalities in that order. "
             r"Stationarity in $w$ gives $w=\sum_i d_i\phi(x_i)$ with $d_i=\alpha_i-\alpha_i^*$. "
             r"Stationarity in $b$ requires $\sum_i d_i=0$. Nonnegative slacks give the dual bounds "
             r"$0\leq\alpha_i,\alpha_i^*\leq C$. A point strictly inside the tube has both inequalities "
             "slack, so both multipliers vanish by complementary slackness."),
            ("Fit using a kernel",
             r"Substituting the stationarity conditions into the Lagrangian leaves a dual problem. "
             r"With Gram matrix $K_{ij}=k(x_i,x_j)$ maximise "
             r"$y^Td-d^TKd/2-\epsilon\sum_i(\alpha_i+\alpha_i^*)$ over the multipliers subject to "
             "the bounds and zero-sum condition above. Positive semidefiniteness makes this objective "
             "concave. Strict feasibility follows by choosing sufficiently large slacks."),
            ("Reconstruct the prediction",
             r"Only support vectors with $d_i\neq0$ contribute to $f(x)=\sum_i d_i k(x_i,x)+b$. "
             r"For positive tolerance, $0<\alpha_j<C$ forces $r_j=\epsilon$, so "
             r"$b=y_j-\epsilon-\sum_i d_i k(x_i,x_j)$. A point with a strictly interior starred "
             "multiplier lies on the opposite wall. If neither kind exists, use the inequalities to "
             "bound admissible intercepts."),
        ),
        (
            r"Use a scalar linear kernel, training pairs $(-1,-3)$ and $(1,3)$, tolerance 1 and "
            r"$C=2$. Symmetry and convexity allow $b=0$. With fixed slope, opposite intercepts have "
            "the same cost, so their midpoint is at least as good.",
            r"For $w<2$, the objective is $w^2/2+4(2-w)$ with derivative $w-4<0$. For "
            r"$2\leq w\leq4$ both predictions are inside or on the tube and the cost is $w^2/2$. "
            "Beyond 4 the penalty and the slack cost both increase. The optimum is therefore 2.",
            r"The residuals are $-1$ and $1$. Coefficients $d=(-1,1)^T$ sum to zero and reconstruct "
            r"the slope $(-1)(-1)+1(1)=2$. Both frames support the fit.",
        ),
        "A point touching the wall can have a zero multiplier. Only points strictly outside the tube "
        "are guaranteed to incur a positive slack charge.",
        "A third observation lies strictly inside the fitted tube. If you add it with the same summed "
        "objective and keep all settings fixed, must the optimum move?",
        "No. The old solution pays zero extra loss. Every competing solution has its previous objective "
        "plus a nonnegative amount, so the old solution is still optimal.",
        ("constraints", "convexity", "regularisation"),
    ),
}
