"""Sparse recovery and factor models for signals. Real-valued conventions throughout."""

from .signal_types import Chapter


CHAPTERS = {
    "sparsity": Chapter(
        "Sparse signals and compressed sensing",
        "A short recording may contain thousands of samples but only three sustained tones. If their frequencies "
        "lie on a known grid, specifying which tones occur and their amplitudes can be cheaper than storing every sample. "
        "Can we also use fewer measurements at acquisition?",
        (
            ("Separate the signal from the measurements",
             r"Write $x=D a$ with $n$ samples and $p$ candidate patterns, the columns of $D$. A sparse code $a$ "
             r"has only $s$ nonzero entries. For tones, use sine and cosine columns to allow unknown phase. "
             r"A sensor makes $m$ linear measurements $y=Mx+e=Aa+e$, where $A=MD$ and $e$ is noise. "
             r"Choose a representation in which the source is sparse, then ask what the sensor can distinguish."),
            ("When is a sparse explanation unique?",
             r"Suppose two codes with at most $s$ active entries have identical noiseless measurements. Their "
             r"difference is in the null space of $A$ and uses at most $2s$ columns. Independence of every set "
             r"of up to $2s$ columns rules this out. Conversely a nonzero null vector that sparse can be split "
             r"into the difference of two admissible codes. With $p>m$ this requires at least $2s$ rows for "
             r"uniform uniqueness. Row count alone does not ensure uniqueness. If two columns remain identical, their locations are indistinguishable."),
            ("Choose an objective",
             r"Minimising the count $\|a\|_0$ under $Aa=y$ can require a combinatorial search. Basis pursuit "
             r"minimises $\sum_j |a_j|$ under the same constraint. Its corners favour zeros. In noise, allow "
             r"$\|Aa-y\|_2\leq\epsilon$ based on a bound on the noise norm. Alternatively, LASSO trades half "
             r"the squared residual against $\lambda\|a\|_1$. Larger penalties favour smaller codes and can bias large amplitudes."),
            ("Design for stability",
             r"Nearly parallel measured patterns make support decisions fragile. One useful design goal is that $A$ "
             r"approximately preserve lengths of all $2s$-sparse vectors. This keeps competing explanations apart. "
             r"Suitably normalised independent Gaussian measurements of a fixed orthonormal representation often "
             r"need on the order of $s\log(ep/s)$ rows for stable recovery, up to constants. This scaling is no "
             r"guarantee for a particular sampling mask."),
        ),
        (
            r"Take a one-spike signal of length three. Two sensors measure $y=(x_1+x_3,x_2+x_3)$. "
            r"The three possible spike locations produce multiples of $(1,0)$, $(0,1)$ and $(1,1)$ respectively.",
            r"Reading $(4,4)$ forces a spike of height four at position three under the one-spike model. "
            r"Without sparsity, $(4-t,4-t,t)$ works for every $t$.",
            r"Basis pursuit here costs $2|4-t|+|t|$. Its slope is negative up to four and positive afterwards. "
            r"The convex fit agrees with the sparse solution in this case.",
        ),
        "A unique sparsest solution need not minimise the sum of absolute coefficients. Column scaling also changes that sum.",
        "If both sensors instead report the sum of all three samples, can they locate a single positive spike?",
        "No. Every column is identical. The observations determine the height, but every location gives that same pair.",
        ("rank-nullity", "minimum-norm", "convexity"),
    ),
    "pursuit": Chapter(
        "Orthogonal matching pursuit",
        "A vibration contains short bursts. You have a library of candidate waveforms and a budget of two bursts "
        "per record. Start by finding the waveform that could remove the most residual energy on its own.",
        (
            ("Score the next candidate",
             r"Begin with residual $r=y$ and no selected columns. For a unit column $d$, adding amplitude $c$ "
             r"gives $\|r-cd\|^2=\|r\|^2-2c d^Tr+c^2$. The best amplitude is $d^Tr$, so the decrease is "
             r"$(d^Tr)^2$. Choose an unused column with largest absolute inner product. With unequal norms "
             r"compare $|d^Tr|/\|d\|$ for each nonzero column."),
            ("Refit the whole support",
             r"Let $S$ collect the selected indices and $D_S$ their columns. Orthogonal matching pursuit (OMP) "
             r"solves $\min_b\|y-D_S b\|^2$ afresh after every selection. For independent columns, a thin "
             r"QR factorisation $D_S=QR$ reduces the fit to $Rb=Q^Ty$. Set $r=y-D_S b$. "
             r"Stationarity gives $D_S^Tr=0$, a useful diagnostic in code."),
            ("Why an earlier amplitude can change",
             r"Ordinary matching pursuit subtracts one projection at a time. If two patterns overlap, the second "
             r"subtraction can restore a component along the first. The joint fit prevents this. The greedy "
             r"selection score still measures a single-column improvement before refitting. It need not pick "
             r"the best possible enlarged subspace."),
            ("Stop before fitting noise",
             r"Stop at the sparsity budget, at a residual norm consistent with measurement noise, or when no "
             r"candidate reduces the error. A small residual alone cannot certify the true support. Two similar "
             r"bursts may explain each other, and standard OMP never drops an earlier index."),
        ),
        (
            r"Take $y=(3,1)$, $d_1=(1,0)$ and $d_2=(3,4)/5$. The scores are $3$ and $13/5$. "
            r"Choose the first column with weight three, leaving $(0,1)$.",
            r"The second column now scores $4/5$. In the joint fit its vertical component must supply one, "
            r"so $b_2=5/4$. Its horizontal contribution is $3/4$, leaving $b_1=9/4$.",
            r"The reconstruction is exact. Keeping the original first weight of three would overshoot horizontally.",
        ),
        "Rank candidates by absolute normalised correlation. Its sign before taking the absolute value gives the initial polarity, which a later joint refit can reverse.",
        "If every candidate is orthogonal to the current nonzero residual, can a linear combination of them remove it?",
        "No. The residual is perpendicular to their entire span, so adding any nonzero vector from that span increases squared error.",
        ("orthogonal-fit", "qr", "orthogonality"),
    ),
    "shrinkage": Chapter(
        "Soft thresholding and ISTA",
        "A wavelet transform can concentrate a sharp edge in a few coefficients while small fluctuations fill the rest. "
        "A useful denoiser should remove weak coefficients and control how much it distorts the strong ones.",
        (
            ("Solve for one coefficient",
             r"Given $z$, minimise $\frac12(u-z)^2+\tau|u|$ with $\tau\geq0$. On the positive side "
             r"the derivative vanishes at $z-\tau$. On the negative side it vanishes at $z+\tau$. "
             r"When neither solution lies strictly on its side, zero is optimal because the left slope there "
             r"is nonpositive and the right slope nonnegative. Together these cases give "
             r"$S_\tau(z)=\operatorname{sign}(z)\max(|z|-\tau,0)$."),
            ("Move to signal coordinates",
             r"For a real orthonormal basis $D$, the squared residual $\|Da-y\|^2$ equals $\|a-D^Ty\|^2$. "
             r"Soft thresholding each transformed reading therefore solves LASSO with a half-squared loss in "
             r"one pass. Hard thresholding keeps large values unchanged and jumps at the threshold. It solves "
             r"a different trade-off involving the count of active entries."),
            ("Iterate for a general dictionary",
             r"For $f(a)=\frac12\|Da-y\|^2$, the gradient is $D^T(Da-y)$. Its Lipschitz constant is "
             r"$L=\|D\|_2^2$, the squared largest singular value. For $0<t\leq1/L$ and $L>0$, bound $f$ "
             r"above by its tangent plus a squared displacement divided by $2t$. Completing the square centres "
             r"this bound at $z=a-t\nabla f(a)$. Minimising it plus $\lambda\|a\|_1$ gives the ISTA step "
             r"$a^+=S_{t\lambda}(z)$, applied entry by entry."),
            ("Check convergence",
             r"At a solution the residual correlation $D^T(y-Da)$ equals $\lambda$ times the sign on active "
             r"entries and has magnitude at most $\lambda$ elsewhere. This follows from the one-sided slopes. "
             r"FISTA applies the same step from an extrapolated point based on the last two iterates. Its faster "
             r"convex objective guarantee allows occasional increases in the objective."),
        ),
        (
            r"Take $D$ diagonal with entries $2,1$, $y=(3,-1)$ and $\lambda=1/2$. Here $L=4$, so choose $t=1/4$.",
            r"From zero, $z=tD^Ty=(1.5,-0.25)$. Shrink by $1/8$ to get $(1.375,-0.125)$. "
            r"The first coordinate now fits a value of $2.75$, leaving residual $0.25$.",
            r"Its residual correlation is $2(0.25)=0.5$, already optimal. The second correlation is $-0.875$, "
            r"so the negative coefficient still has to grow in magnitude.",
        ),
        "Changing from a sum to a mean loss changes both curvature and the relative penalty. Recheck the step and threshold together.",
        "At the all-zero code, how large must the penalty be for another ISTA step to keep every entry zero?",
        r"At least $\max_j |(D^Ty)_j|$. Both the gradient move and the threshold contain the same positive step length.",
        ("penalty-step", "gradient-step", "matrix-norms"),
    ),
    "k-svd": Chapter(
        "Dictionary learning with K-SVD",
        "A recording of machine noise may contain the same impact at many strengths and times. Instead of choosing every "
        "pattern in advance, learn a set of short waveforms from training patches. Each patch can then reuse a handful of them.",
        (
            ("What is being fitted?",
             r"Stack patches as columns of $Y$. Fit a dictionary $D$ with unit columns and a coefficient matrix $A$ "
             r"by minimising $\|Y-DA\|_F^2$, the sum of squared residuals over all entries. Each column of $A$ may "
             r"have at most $s$ nonzero entries. Unit lengths remove the freedom to enlarge an atom and shrink "
             r"its weights. With only one active atom per patch and a free signed weight, a patch selects a line through the origin."),
            ("Alternate two easier problems",
             r"Hold the dictionary fixed and find sparse codes, for example by orthogonal matching pursuit. Then "
             r"refine one dictionary column $d_k$ and its coefficient row $a_k^T$ together. Subtract the contributions "
             r"of every other atom to form $E_k=Y-\sum_{j\ne k}d_j a_j^T$. This restores the part that the old "
             r"atom used to explain."),
            ("Restrict before taking the SVD",
             r"Select only columns whose current code uses atom $k$. On those columns approximate the restricted "
             r"residual matrix by one outer product. For fixed unit direction $d$, the best weights are the "
             r"projections onto $d$. Maximising captured squared length therefore selects the leading left singular "
             r"vector $u_1$. Put $\sigma_1 v_1^T$ back into the active entries of the row and leave the rest zero."),
            ("Evaluate the learned patterns",
             r"If an atom has no users, this update cannot learn its direction. A poorly reconstructed training patch "
             r"can supply a fresh direction for the next coding pass. Alternation does not ensure a global optimum. "
             r"Compare reconstruction at the same sparsity budget on recordings kept out of training, separating "
             r"recordings before extracting overlapping patches."),
        ),
        (
            r"Three patches have residuals $(0,3)$, $(0,-4)$ and $(9,0)$ after removing all atoms except the one to update. "
            r"Only the first two currently use it.",
            r"On those columns the leading direction is $(0,1)$ with singular value five. The corresponding right "
            r"singular vector is $(3/5,-4/5)$. The updated row is $(3,-4,0)$.",
            r"The two active residuals are fitted exactly. The third stays unchanged. Including it in the SVD "
            r"would favour the horizontal direction and could activate a forbidden new coefficient.",
        ),
        "A learned atom can change sign or trade places with another atom. Compare reconstructions before comparing column numbers.",
        "If the active residual has two equal largest positive singular values, is the updated atom determined even up to sign?",
        "No. Every unit direction in the leading left singular subspace captures the same energy. Update the weights to match the chosen direction.",
        ("svd", "orthogonal-fit", "validation-design"),
    ),
    "nmf": Chapter(
        "Nonnegative matrix factorisation",
        "A spectrogram can show several notes sounding together. A simple model gives each note a nonnegative spectral "
        "shape and a time-varying loudness. A quiet note contributes less of its shape. It cannot subtract another note’s energy.",
        (
            ("Choose the measured quantity",
             r"Let $V$ be a nonnegative matrix with frequency bins as rows and frames as columns. Seek $V\approx WH$ "
             r"with $W,H\geq0$. The $r$ columns of $W$ are templates, and column $t$ of $H$ gives their activations "
             r"in frame $t$. This models additive contributions in the chosen representation. Complex spectra add "
             r"exactly, but magnitudes generally do not because phase affects cancellation."),
            ("Fit one side at a time",
             r"For a squared-error model minimise $\frac12\|V-WH\|_F^2$. Fixing one factor turns the other fit into "
             r"nonnegative least squares. The gradient in $H$ is $W^TWH-W^TV$. For positive factors and positive "
             r"denominators, choosing the step on entry $ij$ as $H_{ij}/(W^TWH)_{ij}$ gives the multiplicative "
             r"update $H\leftarrow H\odot(W^TV)/(W^TWH)$, with entrywise multiplication and division."),
            ("Update the templates",
             r"Using the fresh activations, the analogous step is $W\leftarrow W\odot(VH^T)/(WHH^T)$. "
             r"Check for unused components and zero denominators before division. Multiplication can trap a zero "
             r"entry at zero. Positive initial values avoid locking out entries at the start. Different initialisations "
             r"can still lead to different fits because the joint problem is nonconvex."),
            ("Return to audio",
             r"Group components attributed to one source and divide their fitted contribution by the total fit where "
             r"positive. Apply that soft mask to the complex mixture spectrogram and reconstruct by inverse STFT. "
             r"Choose a convention for silent bins. Sharing the mixture phase makes this an approximation to separation."),
        ),
        (
            r"Take a single template $w=(1,2)^T$ and two measured columns $(3,6)^T$ and $(1,0)^T$. "
            r"Start both activations at one. Then $w^TV=(15,1)$ and $w^Tw=5$.",
            r"The multiplicative update gives activations $(3,0.2)$. The first fit is exact. The second gives "
            r"$(0.2,0.4)^T$ and leaves $(0.8,-0.4)^T$, perpendicular to the template.",
        ),
        "Without a scale convention, comparing raw activation sizes across components can be misleading. Normalise each template and compensate its activation row.",
        "Why might subtracting the mean in every frequency bin make ordinary NMF a poor choice?",
        "A varying row then contains negative entries. A product of two nonnegative factors can never reproduce those entries exactly.",
        ("matrix-calculus", "constraints", "spectrograms"),
    ),
    "ica": Chapter(
        "Independent component analysis",
        "Two microphones each hear a different mixture of two speakers. A rotation of the recordings might recover the "
        "speakers, but the mixing may also have stretched and correlated the channels. Separate those two effects first.",
        (
            ("What independence buys",
             r"Use the ideal instantaneous model $x=As$ with a square invertible mixing matrix and mutually independent, "
             r"nondegenerate sources of finite variance. Centre each channel. Scale the sources to unit variance by "
             r"absorbing their scales into $A$. The source covariance is now the identity. Under the standard ICA "
             r"assumptions, at most one source may be Gaussian for identification up to scale and permutation."),
            ("Whiten the channels",
             r"Write the positive definite observation covariance as $C=U\Lambda U^T=AA^T$, with orthonormal "
             r"eigenvectors. Set $z=\Lambda^{-1/2}U^Tx$. The covariance of $z$ is the identity by cancellation. "
             r"Consequently the remaining mixing $B=\Lambda^{-1/2}U^TA$ satisfies $BB^T=I$. "
             r"Whitening leaves an unknown orthogonal transformation. Every further rotation still gives identity covariance."),
            ("Find a direction with distinctive statistics",
             r"Look for a unit vector $w$ such that $w^Tz$ is strongly non-Gaussian. One contrast for unit variance "
             r"and finite fourth moment is absolute excess kurtosis $|E[(w^Tz)^4]-3|$. Independent contributions "
             r"add their fourth cumulants with fourth powers of the mixing weights. Spreading a unit vector over "
             r"several sources thus tends to dilute this contrast. Some non-Gaussian sources have zero excess kurtosis."),
            ("Iterate and check the model",
             r"A one-unit FastICA step uses $v=E[z g(w^Tz)]-E[g'(w^Tz)]w$, for example with $g=\tanh$. "
             r"Replace expectations by averages, remove components along earlier recovered directions and normalise "
             r"the remainder if nonzero. Check convergence up to sign. Echoes introduce delayed copies that can "
             r"violate the instantaneous model even when the original speakers are independent."),
        ),
        (
            r"Take independent sources $s_1,s_2$ each equally likely to be $1$ or $-1$. Observe $x_1=s_1+s_2$ "
            r"and $x_2=s_1-s_2$. Each variance is two and the covariance vanishes.",
            r"Divide both channels by $\sqrt{2}$ to whiten. Exactly one whitened channel is zero at each instant, "
            r"so knowing one still tells us something about the other. Each fourth moment is two.",
            r"Project onto $(1,1)/\sqrt{2}$ and $(1,-1)/\sqrt{2}$ to recover the sources. Their fourth moments "
            r"are one. Absolute excess kurtosis rises from one to two, distinguishing the source axes.",
        ),
        "For two independent standard Gaussian sources every orthogonal mixture has exactly the same joint distribution. No statistical contrast can recover the original axes from those data alone.",
        "Can independent outputs tell you which microphone originally had the larger gain for the physically louder speaker?",
        "Independence alone cannot establish the louder speaker. Multiplying one source by any positive factor and dividing its mixing column by that factor leaves the observations unchanged. Physical calibration would help.",
        ("pca", "event-dependence", "covariance-and-prediction"),
    ),
}
