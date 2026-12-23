"""Random signals, estimation and adaptive filtering, using real column vectors."""

from .signal_types import Chapter


CHAPTERS = {
    "random-signals": Chapter(
        "Random signals and power spectra",
        "Two microphones record the same average noise power. One produces a hiss, the other a low rumble. "
        "To explain the difference, compare each sample with a delayed copy. Persistent similarities reveal "
        "where the power sits in frequency.",
        (
            ("What stays constant?",
             r"One recording is a realisation of a random process. Imagine repeating the experiment and averaging "
             r"across recordings at the same instant. A real, wide-sense stationary process has finite second "
             r"moments, a constant mean $\mu=E[x_n]$ and autocorrelation $r[k]=E[x_n x_{n-k}]$ that depends "
             r"only on lag $k$. Its autocovariance is $c[k]=r[k]-\mu^2$. At zero lag, $r[0]$ gives mean "
             r"square power and $c[0]$ gives variance."),
            ("When can a single recording stand in for many?",
             r"Estimate the lag product by averaging pairs $x_n x_{n-k}$ within one record. For this average "
             r"to converge to the ensemble value you need ergodicity for that statistic. Consider a random "
             r"offset chosen once per record and held forever. It is stationary, yet the time average gives "
             r"the chosen offset even if the ensemble mean is zero."),
            ("Read correlation in frequency",
             r"For a zero-mean process with absolutely summable autocorrelation, the power spectral density "
             r"is $S_x(\omega)=\sum_{k=-\infty}^{\infty}r[k]e^{-i\omega k}$ in radians per sample. "
             r"The inverse transform at lag zero gives $r[0]=\frac{1}{2\pi}\int_{-\pi}^{\pi}S_x(\omega)\,d\omega$. "
             r"White noise has zero correlation at every nonzero lag, so each frequency receives the same density. "
             r"Whiteness alone gives no guarantee of independence."),
            ("Predict what a filter does to noise",
             r"For a stable real linear time-invariant filter with impulse response $h$, expand both factors "
             r"of the output lag product. Each pair of taps $h[a]h[b]$ multiplies $r[k-a+b]$. "
             r"Transforming the two shifts supplies opposite phase signs, giving "
             r"$S_y(\omega)=|H(\omega)|^2 S_x(\omega)$. Squaring the gain accounts for power."),
        ),
        (
            r"Take independent zero-mean samples $v_n$ of variance four. Smooth them with "
            r"$x_n=(v_n+v_{n-1})/2$. Its variance is $(4+4)/4=2$.",
            r"Adjacent outputs share one input with weight one half in both, so $r[1]=r[-1]=1$. "
            r"No inputs overlap at larger lags.",
            r"Adding the two complex exponentials gives $S_x(\omega)=2+2\cos\omega$. "
            r"The density is four at zero and vanishes at $\pi$. Its average over a period is two, "
            r"agreeing with the variance calculation.",
        ),
        "A power spectrum computed from a finite recording fluctuates. A high bin in one periodogram need "
        "not indicate a persistent tone. Average estimates over comparable segments and check the frequency "
        "resolution lost by shortening them.",
        r"Replace the sum in the smoother by a difference, $y_n=(v_n-v_{n-1})/2$. "
        "What happens to total power and to the dominant frequencies?",
        r"Power stays at two. The shared sample now enters adjacent outputs with opposite signs, "
        r"so $r_y[1]=-1$. The density $2-2\cos\omega$ favours high frequencies and vanishes at zero.",
        ("covariance-and-prediction", "frequency-filtering", "spectrograms"),
    ),
    "estimation": Chapter(
        "Parameter estimation and uncertainty",
        "A reference source holds a fixed voltage while a sensor reports a different value on every trial. "
        "The voltage is fixed, yet your estimate changes if you repeat the experiment. Separating those "
        "roles makes it possible to measure how much accuracy the data allow.",
        (
            ("Choose a model for the observations",
             r"Let $\theta$ be the unknown voltage and $y_i=\theta+v_i$, where the errors are independent "
             r"normal variables with mean zero and known variance $\sigma^2>0$. For fixed data the likelihood "
             r"is their joint density viewed as a function of $\theta$. Taking logs turns products into sums. "
             r"Up to a constant the log likelihood is "
             r"$\ell(\theta)=-\sum_{i=1}^{N}(y_i-\theta)^2/(2\sigma^2)$."),
            ("Find and assess an estimator",
             r"The score is the slope $s=\ell'(\theta)=\sum_i(y_i-\theta)/\sigma^2$. "
             r"It vanishes at the sample mean and the second derivative is strictly negative. "
             r"For any estimator $T$ of finite variance, expand the error around its expectation to obtain "
             r"$E[(T-\theta)^2]=\mathrm{Var}(T)+(E[T]-\theta)^2$. "
             r"The cross term vanishes because $T-E[T]$ has zero mean. Accepting a little bias can reduce "
             r"total error if the variance falls enough."),
            ("How precise could an unbiased estimate be?",
             r"For a regular scalar model with fixed support, differentiating the total probability gives "
             r"$E[s]=0$. If $T$ is unbiased throughout a neighbourhood, differentiating $E[T]=\theta$ gives "
             r"$E[(T-\theta)s]=1$. Both steps require moving the derivative through the integral. "
             r"By Cauchy–Schwarz, $\mathrm{Var}(T)\,E[s^2]\geq 1$. The reciprocal of the positive finite "
             r"Fisher information $I=E[s^2]$ is the Cramér–Rao lower bound."),
            ("Bring in calibration history",
             r"A prior density changes the question. Multiplying it by the likelihood and normalising gives "
             r"the posterior. Its mode gives a maximum a posteriori estimate. Its mean minimises posterior "
             r"expected squared error when the second moment exists. A skewed posterior can separate those choices."),
        ),
        (
            r"Four readings in volts are $3,5,4,6$. With $\sigma=2$ volts the maximum likelihood estimate is "
            r"$18/4=4.5$ volts.",
            r"The score sums four independent errors divided by four. Its variance is $4\cdot4/16=1$, "
            r"so the lower bound is one square volt. The unbiased sample mean has variance $4/4=1$ "
            r"and attains the bound.",
            r"With a normal prior of mean four volts and variance one square volt, the log posterior adds "
            r"$-(\theta-4)^2/2$ to the log likelihood. Equal precisions put the posterior mean and mode "
            r"halfway between four and 4.5, at 4.25 volts.",
        ),
        "The lower bound concerns variance across repetitions. It gives no hard limit on the error "
        "of one reading or one fitted value.",
        "If a logger writes four identical copies of each reading, does the available Fisher information quadruple?",
        "No. The copied records are deterministic functions of the originals. The score for the actual "
        "experiment still contains just four independent noise terms. Treating copies as new observations "
        "would overstate precision.",
        ("likelihood-and-loss", "averages-and-approximation", "bayes"),
    ),
    "least-squares": Chapter(
        "Matrix derivatives and batch least squares",
        "You have recorded the signal sent to a loudspeaker and the response at a microphone. "
        "A short filter should reproduce the echo. Put one row per prediction time into a table, "
        "then ask which changes to the filter could still reduce the total squared error.",
        (
            ("Build the design matrix",
             r"Write $x_n=(u_n,u_{n-1},\ldots,u_{n-p+1})^T$ for the current and previous playback samples. "
             r"Stack $N$ rows $x_n^T$ into $X$ of size $N\times p$. For desired microphone readings $d$ "
             r"and real coefficients $w$, set $e=d-Xw$ and $J(w)=e^Te/2$. One coefficient vector must "
             r"explain the entire batch."),
            ("Identify a column gradient",
             r"Perturb $w$ by $t v$. The residual changes by $-tXv$, giving "
             r"$J(w+tv)-J(w)=-t e^TXv+t^2\|Xv\|^2/2$. "
             r"The coefficient of $t$ must equal $(\nabla J)^Tv$ for every direction $v$. "
             r"Thus $\nabla J=-X^Te$ and the Hessian is $X^TX$. The gradient has one entry per coefficient."),
            ("Solve and check",
             r"Setting the gradient to zero gives $X^TXw=X^Td$. The remaining quadratic term is nonnegative, "
             r"so any solution minimises the loss. The residual is orthogonal to every column of $X$. "
             r"Full column rank makes the minimiser unique. With redundant columns the fitted signal is still "
             r"unique and a singular value decomposition can select the minimum-length solution."),
            ("Protect the estimate",
             r"Forming $X^TX$ squares the spectral condition number for full column rank. A QR solve avoids "
             r"that step. If weakly excited directions produce extreme coefficients, adding "
             r"$\lambda\|w\|^2/2$ for $\lambda>0$ adds $\lambda I$ to the Hessian. This ridge fit trades "
             r"bias for stability. For future prediction, tune on later blocks and keep overlapping target "
             r"windows out of training."),
        ),
        (
            r"Take three successive two-tap input rows $(1,0),(1,1),(0,1)$ and targets $(2,4,1)^T$. "
            r"Each column has squared length two and their inner product is one.",
            r"The target inner products are six and five. Solve $2w_1+w_2=6$ and $w_1+2w_2=5$ "
            r"to get $w=(7/3,4/3)^T$.",
            r"The residual is $(-1,1,-1)^T/3$. Its first two entries sum to zero and so do the last two. "
            r"These are precisely the two column checks.",
        ),
        "Lagged rows often share samples. Randomly splitting overlapping recordings can make an echo model "
        "appear to generalise to new rooms when it only recognises familiar recordings.",
        "If every input row is a multiple of the same nonzero two-tap row, what can the data determine?",
        "Only the component along that row affects predictions. Any perpendicular shift leaves all fitted "
        "values intact. A unique ridge solution would reflect the penalty as well as the observations.",
        ("matrix-calculus", "orthogonal-fit", "qr"),
    ),
    "constraints": Chapter(
        "Constrained filtering and beamforming",
        "Two microphones pick up the same speaker amid different background noise. Minimising output "
        "power alone invites a useless solution that mutes both microphones. Insist that the speaker "
        "passes with unit gain, then reduce the remaining noise as far as that promise permits.",
        (
            ("Specify the response to preserve",
             r"For aligned real sensor channels let $x=a s+v$, where $s$ is the desired signal and "
             r"the known nonzero vector $a$ gives its gain at each sensor. The noise $v$ has zero mean "
             r"and positive definite covariance $R$. The combined output $w^Tx$ preserves $s$ exactly "
             r"in its signal component when $a^Tw=1$. The remaining noise variance is $w^TRw$."),
            ("Use the constraint to set the scale",
             r"Minimise $w^TRw/2$ under the unit response constraint. Add the multiplier term "
             r"$\nu(1-a^Tw)$ to the cost. The derivative in $w$ gives $Rw=\nu a$, so first solve $Ru=a$. "
             r"Now $w=\nu u$. Substitution gives $\nu=1/(a^Tu)$ and hence "
             r"$w=u/(a^Tu)$. Positive definiteness makes the denominator positive."),
            ("Why no feasible adjustment helps",
             r"A feasible displacement $z$ satisfies $a^Tz=0$. Expanding the new noise power leaves a "
             r"cross term $2z^TRw=2\nu z^Ta=0$ and an increase $z^TRz>0$ for every nonzero displacement. "
             r"The minimum variance itself is $w^TRw=\nu$. This is a minimum variance distortionless "
             r"response beamformer, often called MVDR."),
            ("Protect more than one direction",
             r"To suppress a known interferer with sensor pattern $b$, also require $b^Tw=0$. "
             r"Collect the two columns in $A=[a\ b]$ and use $f=(1,0)^T$. For independent columns, "
             r"the same argument gives $w=R^{-1}A(A^TR^{-1}A)^{-1}f$. "
             r"For narrowband complex data with Hermitian covariance use conjugate transposes throughout."),
        ),
        (
            r"Each microphone receives the full speech signal, so $a=(1,1)^T$. Independent noise variances "
            r"are one and nine. Solving $Ru=a$ gives $u=(1,1/9)^T$.",
            r"Divide by $10/9$ to obtain $w=(0.9,0.1)^T$. The speaker gain is one. "
            r"The noise variance is $0.9^2+9(0.1)^2=0.9$, below even the quieter microphone’s variance.",
            r"An equal mix also preserves speech but leaves $(1+9)/4=2.5$ units of noise variance.",
        ),
        "A steering vector describes how the desired source reaches the sensors. Alignment or calibration "
        "errors can make a unit response to the assumed source suppress part of the actual one.",
        r"What fails if the interferer reaches the microphones with $b=2a$?",
        r"Preserving the speaker forces $b^Tw=2a^Tw=2$. A zero response is then infeasible. "
        "Even a perfect noise estimate cannot make the sensor patterns distinguishable.",
        ("constraints", "positive-definite", "metric-fit"),
    ),
    "wiener": Chapter(
        "Wiener filtering and linear prediction",
        "A motor monitor knows how adjacent vibration readings co-vary. The recordings that produced "
        "those statistics are gone. Can you still predict the next sample? For a linear filter under "
        "squared error, the right second moments contain everything needed to choose the coefficients.",
        (
            ("Decide what the filter may see",
             r"Let $x_n$ contain the present and past noisy measurements available at time $n$. "
             r"To estimate a clean signal $s$, choose a target $d_n$. Filtering targets $s_n$, prediction "
             r"targets $s_{n+D}$ and fixed-lag smoothing targets $s_{n-D}$ for $D>0$. "
             r"The target determines which cross-correlations are needed. At deployment the filter "
             r"only needs $x_n$ to produce $w^Tx_n$."),
            ("Find the best linear estimate",
             r"Assume finite second moments, constant across prediction times, and suppress the time index. "
             r"Define $R=E[xx^T]$ and $p=E[xd]$. Expanding the mean squared error gives "
             r"$J=E[d^2]-2w^Tp+w^TRw$. The gradient $2(Rw-p)$ vanishes at the Wiener equations $Rw=p$. "
             r"Then $E[x(d-w^Tx)]=0$. Any linear correction adds its own mean square with no compensating "
             r"cross term. If $R$ is positive definite the solution is unique."),
            ("Interpret the residual",
             r"Substituting the optimum gives $J_{\min}=E[d^2]-w^Tp$. A negative result signals inconsistent "
             r"moments or arithmetic. The best unrestricted predictor under squared loss is $E[d\mid x]$. "
             r"Linear filtering attains this if that conditional mean is linear in the chosen inputs. "
             r"Include a constant input for an intercept, or centre both variables and add the target mean back."),
            ("Separate signal from noise by frequency",
             r"Let $x=s+v$ where $s$ and $v$ are zero-mean stationary processes with power spectral densities "
             r"and are uncorrelated at every lag. For estimating $s$ from $x$, "
             r"an unrestricted two-sided frequency response incurs error density "
             r"$|1-H|^2S_s+|H|^2S_v$. Minimising it gives $H=S_s/(S_s+S_v)$ wherever total power "
             r"density is positive. A real-time filter may lack the future samples this solution uses."),
        ),
        (
            r"For a zero-mean stationary sequence $u$, suppose $r[0]=5$, $r[1]=2$ and $r[2]=1$. "
            r"Predict $u_{n+1}$ from $x_n=(u_n,u_{n-1})^T$.",
            r"Both diagonal entries of $R$ equal five, the off-diagonal entries equal two, and "
            r"$p=(2,1)^T$. Solving $5w_1+2w_2=2$ and $2w_1+5w_2=1$ gives $w=(8,1)^T/21$.",
            r"The error power falls from five for a zero prediction to $5-17/21=88/21$. "
            r"The positive reduction measures how much the two past readings explain.",
        ),
        "A covariance matrix describes centred fluctuations. For a fit through the origin on uncentred data "
        "use raw second moments. Mixing the two can change both coefficients and error power.",
        "With the same two inputs, what new information would you need to predict two steps ahead?",
        r"The input matrix stays fixed. The target lies two and three lags from the inputs, so "
        r"$p=(r[2],r[3])^T$. The missing third-lag moment prevents a unique numerical answer from the supplied data.",
        ("covariance-and-prediction", "orthogonality", "conditional-means"),
    ),
    "lms": Chapter(
        "Least mean squares and step size",
        "A moving microphone changes its echo path during a call. You can compare the current microphone "
        "sample with your predicted echo, adjust the filter once and move on. Least mean squares (LMS) "
        "uses that one mismatch to estimate a direction of improvement.",
        (
            ("Start with the exact gradient",
             r"For a real input vector $x$ and scalar target $d$, minimise $J(w)=E[(d-w^Tx)^2]/2$. "
             r"With $R=E[xx^T]$ and $p=E[xd]$, the gradient is $Rw-p$. "
             r"Steepest descent adds $\mu(p-Rw)$ to the weights. Subtract the optimum $w_*$ satisfying "
             r"$Rw_*=p$ to see that each step multiplies the weight error by $I-\mu R$."),
            ("Estimate it one observation at a time",
             r"Use the old weights to predict $\hat d_n=w_{n-1}^Tx_n$. Compute the prior error "
             r"$e_n=d_n-\hat d_n$ and update $w_n=w_{n-1}+\mu x_ne_n$. "
             r"The update uses one product per coefficient for the correction and needs no matrix. "
             r"A positive error increases the prediction on that input by $\mu\|x_n\|^2 e_n$."),
            ("Distinguish two stability questions",
             r"For positive definite $R$, an eigenvector with eigenvalue $\lambda$ has exact descent factor "
             r"$1-\mu\lambda$. All factors have magnitude below one precisely when "
             r"$0<\mu<2/\lambda_{\max}(R)$. Small eigenvalues can make some modes painfully slow. "
             r"This analysis also describes the LMS mean weight error for fresh independent identically "
             r"distributed input-target pairs. Overlapping tapped inputs can violate that independence. "
             r"Mean-square stability requires further control of fluctuations."),
            ("Measure the cost of tracking",
             r"With fresh independent pairs the expected extra squared prediction error above the Wiener "
             r"minimum is $E[(w_{n-1}-w_*)^TR(w_{n-1}-w_*)]$. "
             r"Even at the optimum a noisy target can drive a nonzero update. A smaller stable step "
             r"typically reduces this steady fluctuation but slows adaptation after a change."),
            ("When drift changes the best step",
             r"Take $x_n=1$, $d_n=a_n+v_n$ and $a_{n+1}=a_n+q_n$. The noises are independent across time "
             r"and of each other with zero means and variances $1$ and $Q$ respectively. Starting from fixed "
             r"values, the gap to the true level $g_n=a_n-w_{n-1}$ follows $g_{n+1}=(1-\mu)g_n-\mu v_n+q_n$. "
             r"Squaring and averaging gives the steady mean square $P=(1-\mu)^2 P+\mu^2+Q$ for $0<\mu<2$. "
             r"Raising $\mu$ from $1/4$ to $1/2$ raises $P$ from $1/7$ to $1/3$ for a fixed level ($Q=0$), "
             r"but lowers it from $17/7$ to $5/3$ when $Q=1$."),
        ),
        (
            r"Take $w_{n-1}=(1,-1)^T$, $x_n=(2,1)^T$, $d_n=3$ and $\mu=0.1$. "
            r"The prediction is $2-1=1$, so $e_n=2$.",
            r"Add $0.1(2,1)^T\cdot 2=(0.4,0.2)^T$. The updated filter is $(1.4,-0.8)^T$.",
            r"Reusing the same input gives $2.8-0.8=2$. This confirms the predicted increase "
            r"$0.1\cdot5\cdot2=1$. The error actually observed before learning remains two.",
        ),
        "Differentiating squared error without the half introduces a factor of two. Compare the coefficient "
        "multiplying the input times the error before reusing a published step size.",
        r"An exact descent mode has $\lambda=8$ and $\mu=1/4$. Does its weight error decay?",
        r"No. Its factor is $1-8/4=-1$. A nonzero component reverses sign each iteration while retaining "
        "its magnitude. The upper endpoint of the step interval is excluded.",
        ("gradient-step", "eigenvectors", "covariance-and-prediction"),
    ),
    "nlms": Chapter(
        "Normalised LMS and affine projection",
        "A loudspeaker alternates between a whisper and a shout. With a fixed LMS step, loud passages "
        "can produce violent corrections. Instead, choose how much of the current error to remove, "
        "then ask for the smallest change to the filter that achieves it.",
        (
            ("Project onto a measurement",
             r"For one real nonzero input vector $x$, desired value $d$ and old weights $w$, set "
             r"$e=d-w^Tx$. A correction $\Delta$ fits this pair exactly if $x^T\Delta=e$. "
             r"A component perpendicular to $x$ adds length without changing the prediction. "
             r"Setting $\Delta=cx$ therefore gives the shortest correction, with $c=e/\|x\|^2$."),
            ("Relax the correction",
             r"Normalised least mean squares (NLMS) takes "
             r"$w_n=w_{n-1}+\mu x_ne_n/(\epsilon+\|x_n\|^2)$ with "
             r"$e_n=d_n-w_{n-1}^Tx_n$. The positive constant $\epsilon$ has units of input energy "
             r"and limits sensitivity near silence. For a nonzero input with $\epsilon=0$, "
             r"the same-pair error becomes $(1-\mu)e_n$. Hence $0<\mu<2$ strictly reduces its magnitude "
             r"when the initial error is nonzero."),
            ("Handle silence and competing signals",
             r"With $\epsilon>0$ the fraction removed is $\mu\|x_n\|^2/(\epsilon+\|x_n\|^2)$. "
             r"At zero input even a large mismatch gives no information about the coefficients. "
             r"In echo cancellation, local speech can also contaminate the microphone target. "
             r"Reducing or pausing adaptation during simultaneous speech can protect a useful echo estimate."),
            ("Fit several recent measurements together",
             r"Stack recent input rows into $X$ and their targets into $d$. Recompute $e=d-Xw$ "
             r"for every row using the same current weights $w$. The shortest correction "
             r"with $X\Delta=e$ lies in the row space, so write $\Delta=X^Tc$. For independent rows "
             r"solve $XX^Tc=e$. This affine projection method becomes the single-pair projection for one row. "
             r"Nearly dependent rows can make the solve unstable. Adding a small diagonal term trades exact "
             r"agreement for smaller corrections."),
        ),
        (
            r"Start with $w=(0,0)^T$, $x=(3,4)^T$ and $d=10$. The squared length is 25 and the error is ten.",
            r"With $\mu=1$ and $\epsilon=0$, add $10(3,4)^T/25=(1.2,1.6)^T$. "
            r"The new response is $3.6+6.4=10$.",
            r"Repeat from zero with $\epsilon=5$. The response becomes $25\cdot10/30=25/3$. "
            r"The remaining error is $5/3$, exactly one sixth of the original.",
        ),
        "A perfect fit to the current pair can fit its noise. The single-pair step bound alone gives no "
        "guarantee that future errors will decrease.",
        r"With $\epsilon=0$, multiply a nonzero input and its target by the same positive factor. "
        "How do NLMS and ordinary LMS corrections change at the same old weights?",
        "The error scales along with the input. Their product gains the square of the factor. "
        "NLMS divides by an energy that gains the same factor squared, leaving its correction unchanged. "
        "The ordinary LMS correction scales quadratically.",
        ("minimum-norm", "orthogonality", "gradient-step"),
    ),
    "rls": Chapter(
        "Recursive least squares and forgetting",
        "A filter has seen thousands of readings in one direction and very few in another. A new measurement "
        "in the poorly explored direction deserves particular attention. Recursive least squares (RLS) "
        "keeps a matrix of past input information so the correction can depend on direction.",
        (
            ("Choose what the past is worth",
             r"For real data starting at $i=1$, minimise "
             r"$J_n(w)=\sum_{i=1}^n\beta^{n-i}(d_i-w^Tx_i)^2+\delta\beta^n\|w\|^2$. "
             r"The initial penalty $\delta>0$ makes the first solve unique. The forgetting factor "
             r"$0<\beta\leq1$ discounts each observation once per subsequent step. "
             r"At $\beta=1$ all samples retain equal weight. Smaller values let the estimate track drift "
             r"at the cost of greater sensitivity to recent noise."),
            ("Update the normal equations",
             r"Start with $A_0=\delta I$, $b_0=0$ and $w_0=0$. Differentiating gives $A_n w_n=b_n$ "
             r"where $A_n=\beta A_{n-1}+x_nx_n^T$ and $b_n=\beta b_{n-1}+x_nd_n$. "
             r"Subtract $A_n w_{n-1}$ from both sides. The old terms cancel and leave "
             r"$A_n(w_n-w_{n-1})=x_n e_n$ for $e_n=d_n-w_{n-1}^Tx_n$."),
            ("Reuse the inverse",
             r"With $P_n=A_n^{-1}$ and $P_0=I/\delta$, the matrix inversion lemma gives "
             r"$k_n=P_{n-1}x_n/(\beta+x_n^TP_{n-1}x_n)$ and "
             r"$P_n=(P_{n-1}-k_n x_n^TP_{n-1})/\beta$. "
             r"Multiplying the latter by $x_n$ gives $P_nx_n=k_n$, so $w_n=w_{n-1}+k_ne_n$. "
             r"For $p$ taps the matrix update takes order $p^2$ work. LMS needs order $p$."),
            ("Connect to Newton’s method",
             r"The Hessian is $2A_n$ and the gradient at the previous fit is $-2x_ne_n$. "
             r"One exact Newton step therefore gives the same correction. The quadratic objective makes "
             r"that single step sufficient. In finite precision, square-root implementations can help keep "
             r"the information matrix positive definite."),
        ),
        (
            r"Use one coefficient, $\delta=1$, $\beta=1/2$ and two observations with input one. "
            r"For $d_1=3$ the gain is $1/(1/2+1)=2/3$, giving $w_1=2$ and $P_1=2/3$.",
            r"Now $d_2=9$. The prior error is seven. The gain is $(2/3)/(1/2+2/3)=4/7$. "
            r"The updated coefficient is $2+(4/7)7=6$.",
            r"Check with the batch equations. The weighted input-target sum is $3/2+9=10.5$, "
            r"and the input energy plus the decayed penalty is $1/2+1+1/4=1.75$. Their ratio is six.",
        ),
        "Initialising the inverse with a large diagonal means weak initial regularisation. The inverse "
        "and the penalty use reciprocal scales.",
        r"If $x_n=0$ and $\beta<1$, what happens to the weights and the inverse information matrix?",
        r"The gain vanishes, so the weights stay fixed regardless of the target. Past information still "
        r"decays. The inverse grows to $P_{n-1}/\beta$, increasing sensitivity when useful inputs return.",
        ("positive-definite", "orthogonal-fit", "regularisation"),
    ),
}
