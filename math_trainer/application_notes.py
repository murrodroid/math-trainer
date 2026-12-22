"""Guided readings, separate delayed situations and reproducible calculations.

Each key shares its primary explanation, worked example and reading with the
corresponding applications quiz. Keep the final prompt and solution out of Learn.
"""

NOTES = {
    "shared-gradients": (
        "Derivatives of shared weights",
        "A single gain can affect a system in several places. An adjustment that fixes one error can make a second error worse.",
        r"Temporarily give each use its own variable $w_j$. Tying them together imposes $w_j=w$ for every $j$. For differentiable loss $L$, each change $dw_j$ now equals $dw$. Collecting the coefficient of $dw$ gives $dL/dw=\sum_j\partial L/\partial w_j$. This also works when one use feeds another.",
        "Accumulate contributions at the same parameter value. Updating between branches changes the function evaluation.",
        r"A conveyor passes a signal through the same adjustable amplifier twice. Input 3 gives output $3g^2$. A service note claims that a tiny dial increase $h$ from $g=2$ raises the output by about $6h$. Is that estimate sound?",
        r"The local slope is $6g=12$. Expanding $3(2+h)^2$ gives $12+12h+3h^2$. A slope of six accounts for only one of the two uses. A valid explanation identifies both effects or computes the full slope."),
    "sampled-feedback": (
        "Sampled feedback and stability",
        "A controller repeatedly reads an error and issues a correction. Slow sampling may let each correction run too long, even with exact sensors.",
        r"For an integrator $\dot x=u$ holding $u=-kx_j$ fixed between readings, integrating over $h$ gives $x_{j+1}=(1-hk)x_j$ exactly. Convergence from every initial error requires $0<hk<2$. The same multiplier arises in an Euler simulation of continuously changing feedback, for a different reason.",
        r"Distinguish a sampled actuator from a numerical approximation. Continuous feedback on this plant gives the positive factor $e^{-kh}$.",
        "A lift reads its height error once a second and holds the commanded speed for the next second. It moves at three times the measured error per second toward the target, with no speed limit. Can it settle from a nonzero offset?",
        r"An offset $x$ becomes $x-3x=-2x$. The sign flips and the magnitude doubles every second. Show the factor or a general recurrence. Continuous readjustment would change the argument."),
    "pid-control": (
        "Proportional, integral and derivative action",
        "A heater can respond to a temperature deficit, remember a long cold spell and react to a rapidly approaching target. These signals have different units.",
        r"Approximate the area under the error curve by rectangles of width $h$. Each contributes $he$. Approximate the slope by the change over that same interval, $\Delta e/h$. A persistent constant error adds equal areas at every step while producing zero slope after the initial change.",
        "When an actuator saturates, continuing to accumulate error can keep the requested command high even after the error changes sign.",
        "A pump is stuck at maximum output. Its controller stores one extra unit every second of positive unit error. After 20 seconds the error becomes a steady minus two, so the store falls by two per second. How long before this contribution reaches zero if it began at zero? Why might the pump keep running hard?",
        "The store peaks at 20 and reaches zero after ten more seconds. With a positive gain on the store it keeps requesting positive output while it drains. Mention accumulation despite saturation. Exact pump output also depends on the other terms."),
    "control-effort": (
        "Quadratic control costs",
        "A steering correction has a cost even when it removes all tracking error. Ask how much error reduction the next unit of effort buys.",
        r"For unrestricted scalar $u$ and $r>0$, complete the square in $(x+bu)^2+ru^2$. The result is $(b^2+r)(u+bx/(b^2+r))^2+rx^2/(b^2+r)$. The square vanishes at the unique optimum. Under an interval constraint choose the feasible point closest to it.",
        "Clipping works here because there is one strictly convex scalar square. Coupled commands generally need a joint constrained solve.",
        r"A satellite can reduce drift 9 by any nonnegative amount $d$ up to 4. Each manoeuvre incurs $2d^2$ units of wear. A further cost equals the square of the remaining drift. Is using the full allowance sensible?",
        r"Minimise $(9-d)^2+2d^2=3(d-3)^2+54$. The feasible minimum at 3 costs 54 versus 57 at 4. Check feasibility and justify optimality by a square or positive curvature."),
    "local-linearisation": (
        "Local models of nonlinear motion",
        "A simulator can be expensive to run at every proposed command. A tangent model predicts nearby outcomes cheaply and helps choose a step worth testing.",
        r"For differentiable $f$, the tangent prediction is exact up to a remainder small compared with the step length as the step shrinks. For $f(x,u)=xu$ expansion leaves the product $\Delta x\Delta u$. A bounded second derivative near the base point generally gives a remainder of order at most the squared step length.",
        "A small error in the local state can grow over multiple steps. Test a proposed sequence on the original dynamics with the same initial conditions.",
        "A tank receives flow 4 for 3 minutes. A planner raises flow by 2 and shortens the interval by one minute. It adds the two changes computed separately and predicts two extra units delivered. Should a delivery of at least 13 be promised?",
        r"The new volume is $6\cdot2=12$ versus the original $4\cdot3=12$. Separate changes give $6-4=2$ but miss the product $2(-1)=-2$. Reject the promise and explain the interaction."),
    "learning-curves": (
        "Validation and early stopping",
        "An extra hour of training may improve fit to familiar recordings while harming predictions at another site. First specify which future cases should count equally.",
        r"For site errors $e_i$ and site probabilities $p_i$, the expected error is $\sum_i p_i e_i$. Pooling all frames weights sites by sample counts. Equal site weights answer a different deployment question. Compare checkpoints under the same chosen weights on held-out sites, then evaluate the chosen rule on untouched test sites.",
        "Repeated selection on the same validation split can favour chance fluctuations. Reporting the best validation result as a final estimate conceals that selection.",
        "Two hospitals should count equally. On separate development data, one model makes 1 error in 10 patients and 18 in 90. A later model makes 4 in 10 and 9 in 90. Which would you deploy under this criterion, and how would you check performance?",
        r"Average within-hospital error rates with equal weights. The first scores $(0.1+0.2)/2=0.15$, the second $(0.4+0.1)/2=0.25$. Choose the first and assess on fresh representative data. Pooling reverses the order by giving the larger site more influence."),
    "fourier-bins": (
        "DFT frequencies and phase",
        "A repeating signal can have the same energy and frequency content after a delay. A timing estimate needs information about where each oscillation starts.",
        r"With the negative exponent convention, replacing $x[n]$ by $x[(n-d)\bmod N]$ contributes a factor $e^{-2\pi i kd/N}$ to coefficient $k$. Substitute $m=n-d$ in the sum. Periodicity lets the index run over any complete period, leaving the original coefficient times a unit phasor.",
        "A measured phase is only defined modulo a full turn. A vanishing coefficient carries no phase information. Cutting off a tail also breaks the circular shift assumption.",
        r"An eight-sample looping beacon has a nonzero coefficient at bin 2. A recorder circularly delays it by an integer number of samples from 0 to 7. That coefficient changes sign. Can you infer a unique delay?",
        r"A sign reversal requires a half turn modulo full turns. Each sample contributes a quarter turn at bin 2. Both 2 and 6 samples work. Identify both and explain the four-sample ambiguity."),
    "fft-scaling": (
        "Amplitude and Fourier normalisation",
        "A longer measurement of the same steady tone can double a displayed spectral peak. Before attributing the change to the source, inspect the transform convention.",
        r"Write a cosine as two complex exponentials with amplitude $A/2$. At an exact interior bin the matching exponential sums to $N$ after demodulation, and the other sums to zero over the record. At DC and, for even $N$, Nyquist, the two frequency indices coincide modulo $N$.",
        "Doubling every bin in a one-sided amplitude display doubles DC incorrectly. Off-bin tones and window weights also change peak heights.",
        "A meter displays the magnitude of the unscaled sum at zero frequency. A constant positive voltage gives 48 over 16 samples. A second constant positive voltage gives 96 over 48 samples. Which voltage is larger?",
        r"Zero frequency sums the samples with equal weights. Divide by the respective lengths to get $48/16=3$ and $96/48=2$. The first is larger. No paired negative frequency needs to be added."),
    "frequency-filtering": (
        "Circular and linear convolution",
        "A filter applied to one isolated recording should respect where the recording ends. Periodic arithmetic can quietly move late contributions to the start.",
        r"Expanding a product of two DFT sums gives terms indexed by $i+j$. The inverse contributes an average of unit phasors that equals one when $i+j$ matches the output index modulo the transform length and zero otherwise. To preserve all distinct sums, allow indices from zero through $N+M-2$.",
        "Padding the already wrapped result cannot separate contributions that have been added to the same entry.",
        "A circular display has six lamps numbered 0 through 5. A flash of strength 3 at lamp 5 leaves its own brightness and twice that brightness two positions ahead. A straight strip should continue into newly attached lamps. Which reading on the circle gets misplaced on the strip, and how many lamps are needed in all?",
        r"The delayed contribution is $2\cdot3=6$ at position $5+2=7$. The circle puts it at lamp 1. The strip needs lamps 0 through 7, eight total. Show where the tail goes under both boundaries."),
    "filter-before-decimating": (
        "Aliasing during downsampling",
        "Reducing a recording to fewer samples saves space. Frequencies that were distinct in the original can then produce exactly the same stored sequence.",
        r"Keeping every $M$th sample from time zero changes the rate to $F=f_s/M$. Unit cosines at $f$ and $F-f$ starting at their peaks then agree because $\cos(2\pi n-\theta)=\cos\theta$ for integer $n$. Remove unwanted components above the new half-rate before discarding samples, allowing room for the filter transition.",
        "A two-point average suppresses its exact cancellation frequency but leaves most other high tones partly present. Once components coincide, a later filter cannot untangle them from samples alone.",
        "A scanner records 180 evenly spaced readings per second, then archives every third reading from time zero. Two possible unit cosine vibrations start at their peaks, at 22 and 38 Hz. Could the archive distinguish the two?",
        r"The archive has 60 readings per second. At time $n/60$ the angles add to $2\pi n$, so the cosines agree at every retained point. Show equality or the common observed frequency. Inspect the original before thinning to distinguish them."),
    "spectrograms": (
        "Time and frequency resolution",
        "A short whistle and a sustained note need different analysis windows. The length of the observed segment controls the frequency detail available within each column.",
        r"For a rectangular segment of $N$ samples, a frequency offset $\Delta f$ produces successive phase increments $2\pi\Delta f/f_s$. At offset $f_s/N$ the phasors form a complete regular polygon for $N>1$, summing to zero. A smaller hop moves this same averaging window more often.",
        "More columns can mean overlapping views of nearly the same data. Adding zeros between the record end and transform boundary samples the same spectral curve more densely.",
        "Two stationary tones are separated by 8 Hz in data sampled at 960 Hz. Choose between 60 and 120 actual samples per rectangular segment if you want the first spectral zero of either isolated complex tone at the other frequency. Can appending zeros to the shorter segment achieve it?",
        r"Use 120 actual samples since $960/120=8$ Hz. The shorter window has a first zero at 16 Hz. Appending zeros leaves its nonzero phasor sum unchanged. Distinguish the position of a zero from the spacing of plotted bins."),
    "image-histograms": (
        "Intensity histograms and cumulative maps",
        "A brightness transformation can be planned from the occupancy of each intensity level. Rearranging the same pixels may leave these statistics intact while changing the picture.",
        r"If level $g$ occurs $h_g$ times among $N>0$ pixels, the cumulative mass increases at that level by $h_g/N$. A monotone map based on this mass preserves weak ordering. A whole intensity level moves together under a deterministic lookup, so an occupied bin cannot be split into several output levels.",
        "Integer rounding can merge nearby outputs. A cumulative remapping of discrete data need not give a perfectly flat distribution.",
        "A six-pixel strip has four pixels with exactly the same input level and two others. A device applies the same deterministic scalar lookup to each pixel. Could the resulting strip use three levels exactly twice each?",
        "No. At least four outputs coincide because all four equal inputs must map to the same level. Each desired group has room for only two. Use that count to rule out every possible lookup."),
    "image-distance": (
        "Distance and illumination",
        "A camera may change exposure between frames. Decide whether brightness itself is evidence, or whether the relative pattern across pixels is what matters.",
        r"For nonzero vectors, let $u=x/\|x\|$ and $v=y/\|y\|$. Expanding their squared distance gives $\|u-v\|^2=2-2u^Tv$. Thus cosine ranking agrees with Euclidean ranking after normalisation. A positive overall gain cancels, while a common additive offset can change direction.",
        "A black patch cannot be normalised this way. Even for nonzero patches, clipping can destroy proportionality between brightened and original values.",
        "A label reader should treat proportional positive intensity patterns as identical. A reference scan is (2,4). One candidate is (5,10) and another is (3,5). A technician favours the smaller raw pixel changes. Which scan satisfies the stated goal?",
        r"Choose $(5,10)$ because it equals $2.5(2,4)$. Ratios in the other scan differ. Show proportionality, identical unit directions or cosine one. The smaller unscaled distance favours the wrong invariance."),
    "convolution-or-correlation": (
        "Kernel orientation",
        "Two filters can use the same coefficient list and give opposite edge responses. Label which end of the list multiplies the newest sample.",
        r"With causal lags $j$, mathematical convolution uses $h[j]x[n-j]$. Listing the window from oldest to newest therefore reverses the coefficients. For a real kernel that equals its reversal the aligned inner product agrees. Otherwise a single nonzero input at a differing coefficient exposes the convention.",
        "An antisymmetric kernel changes sign on reversal. A general asymmetric kernel may change both magnitude and sign.",
        "A device reports one weighted sum for each complete three-sample patch. With the list (1,3,7), the engineers disagree about which weight touches the oldest sample. Design one patch that resolves this from a single output.",
        "Use (1,0,0) from oldest to newest. The reported value is 1 if the first weight touches the oldest sample and 7 if the last does. Any patch with different predictions under the two arrangements works."),
    "shared-kernels": (
        "Weight sharing in convolutional layers",
        "A learned edge detector can recognise a pattern at many locations. How much memory it needs for coefficients and how much work it does per image are separate questions.",
        r"For dense spatial kernels with $C$ input channels, each filter of area $K$ uses $KC$ weights. With $F$ output channels and $P$ positions, direct evaluation uses $PKCF$ weight products but only $KCF$ distinct weights. One shared bias per filter adds $F$ parameters.",
        "Grouped and depthwise layers restrict the input channels seen by each filter. Check the connectivity before using a dense count.",
        "A scanner has one learned rule with nine coefficients and a constant offset. It reuses that rule on each of 100 sites. A replacement learns a separate unrestricted rule of the same size for every site. How much extra storage in scalars is required?",
        r"The shared rule costs $9+1=10$ scalars. Independent rules cost $100\cdot10=1000$. The increase is 990. Count the offset once per distinct rule and distinguish reuse from separate learning."),
    "stride-and-pooling": (
        "Stride and spatial pooling",
        "A spatial detector can lose a feature even when that feature dominates its immediate neighbourhood. Trace which positions are actually inspected before interpreting the output.",
        r"On an axis of padded length $L\ge k$, the final complete window must start at $js\le L-k$. The allowable indices are zero through $\lfloor(L-k)/s\rfloor$. Apply this count separately at each layer. If the stride exceeds the window width, gaps appear even between windows.",
        "A block maximum retains the value but discards its location unless an index is saved. Moving a peak across a block boundary can change several outputs.",
        "An instrument keeps the largest reading in positions 0 and 1, then 3 and 4, then 6 and 7 of an eight-position row. All three reports are zero. Could a positive fault still be present, and where?",
        "Yes. Positions 2 and 5 never enter a comparison. Put a positive reading at either position and zeros elsewhere. All observed maxima stay zero. Identify both blind positions and give a compatible example."),
    "sequence-counts": (
        "Empirical transition probabilities",
        "A machine log can reveal which command usually follows another. Its start and stop boundaries decide which continuations are genuine observations.",
        r"For a fixed observed context, let $n_j$ count observed successors of type $j$. The unsmoothed estimate $n_j/\sum_i n_i$ is the share among observed transitions. These shares sum to one when there is at least one successor. Enlarging the context partitions the counts into smaller groups.",
        "Joining separate runs can create artificial transitions. If a context has no successors at all, its conditional proportions are undefined without a modelling convention.",
        "A technician logs two separate runs, ‘red blue red’ and ‘blue green red’. No stop symbols are recorded. Of the observed moves leaving red, how many lead to blue? Would joining the runs change the count?",
        "There is one move out of red, and it leads to blue. Joining runs adds a second red-to-blue move across the boundary. The proportion stays one even though the count doubles. Report both counts and explain the boundary."),
    "word-representations": (
        "Word and subword vectors",
        "A short document can be reduced to a fixed-size vector by pooling its token vectors. This saves space at the cost of information about who did what.",
        r"Let the embedding table have columns $e_j$, and let $c_j$ count occurrences of token $j$. For a nonempty document, the mean is $\sum_j c_j e_j/\sum_j c_j$. Both sums depend only on counts. Reordering the document or repeating the entire document leaves the mean unchanged.",
        "A learned vector for an unfamiliar form can be useful through shared spelling fragments. Similar spelling alone cannot establish equal meaning.",
        "A dispatcher stores only the mean of fixed token vectors. A lone ‘wait’ requests one minute and ‘wait wait wait’ requests three. Can any deterministic decoder of the stored vector distinguish these requests? Suggest a minimal repair.",
        "If the vector for ‘wait’ is $v$, the codes are $v$ and $(v+v+v)/3=v$. Their equality forces identical outputs. Store token count alongside the mean to recover the duration for these commands."),
    "latent-semantics": (
        "Latent semantic analysis",
        "A large term table often contains repeated patterns. A short representation can approximate frequent patterns well while losing a rare distinction needed to route documents.",
        r"In an SVD each term $\sigma_i u_i v_i^T$ has squared Frobenius norm $\sigma_i^2$ for unit singular vectors. Different terms have zero entrywise inner product because their singular directions are orthogonal. Pythagoras therefore makes the squared error of a truncation the sum of omitted squared singular values.",
        "Large raw counts can dominate squared error. Validate a compressed representation on its actual task rather than selecting rank from retained energy alone.",
        r"A support tool stores one coordinate of each document vector. Both $(100,1)$ and $(100,-1)$ occur once. Urgency depends on the sign of the second coordinate. Which coordinate minimises squared reconstruction error when the missing coordinate is set to zero? Which would you keep for routing?",
        r"Keeping the first coordinate loses $1^2+(-1)^2=2$ across the pair. Keeping the second loses $2(100)^2=20000$. Reconstruction favours the first, but the second alone distinguishes these labels. A decoder of the identical first coordinates cannot recover urgency."),
    "relative-embeddings": (
        "Relative embeddings",
        "Two encoders may assign different coordinate axes to the same geometry. Comparing each point with a fixed set of landmarks can give compatible descriptions.",
        r"For an orthogonal matrix $Q$, $(Qx)^T(Qa)=x^TQ^TQa=x^Ta$. Setting $a=x$ gives length preservation too. Thus each cosine survives a common orthogonal transformation when both vectors are nonzero. After normalisation the scores are projections onto anchor directions, so an unobserved direction can hide differences.",
        "Keep the correspondence and order of landmarks fixed. Reusing the same coordinate positions with a different landmark order scrambles the comparisons.",
        r"A tracker stores only directional cosines to east and west, represented by $(1,0)$ and $(-1,0)$. Can it distinguish a flight along $(3,4)$ from one along $(3,-4)$? Suggest a new reference.",
        r"Both have length five and scores $(3/5,-3/5)$. Their vertical components differ. A north reference $(0,1)$ returns $4/5$ and $-4/5$. Any reference with nonzero vertical component works."),
    "embedding-transfer": (
        "Embedding transfer and coverage",
        "A model that can read more spellings in a new industry may still misunderstand the ones it already knows. Separate availability of a vector from the usefulness of its predictions.",
        r"Let $c$ denote coverage among token occurrences. If the error rates on covered and uncovered groups are $e_c,e_u$, the overall error is $ce_c+(1-c)e_u$ when both groups occur. Raising coverage moves examples between groups and can change both rates. Compare models on the same held-out items.",
        "Counting each distinct form once answers a vocabulary question. Repeated occurrences matter for the average error experienced by users.",
        "A new dictionary supplies vectors for all 100 words in a technical sample and mislabels 12. An older system covers 90, mislabels five of those and uses a fallback that misses six of the rest. Which performs better on this sample under equal cost per mistake?",
        "The old system misses 11 of 100, versus 12 for the new one. It performs better on this sample despite lower coverage. Include the fallback errors and avoid concluding that the difference must persist on new data."),
    "attention-mask": (
        "Masked softmax attention",
        "A weighted summary should contain only information the query is allowed to see. Removing a source also changes the contribution of every remaining source.",
        r"For a nonempty allowed set $S$, the weight on $j\in S$ is $e^{s_j}/\sum_{k\in S}e^{s_k}$. Subtracting a common maximum from the allowed scores cancels between numerator and denominator and prevents overflow. Dropping a weight after normalisation without redistributing its mass changes the scale.",
        "If every key is excluded there is no denominator. Handle an empty row explicitly before taking a weighted average.",
        r"A routing rule averages two readings 12 and 4 with weights $3/4$ and $1/4$. The first sensor is disconnected. The implementation outputs 1. Is this a valid average of the available readings?",
        r"No. Only 4 remains, so a normalised average must give 4. The value 1 comes from keeping just $4/4$ without renormalisation. Require the remaining weight to sum to one."),
    "attention-heads": (
        "Multi-head attention",
        "Several heads allow one query to combine different kinds of evidence. A head can use many comparison coordinates and return only a few value coordinates.",
        r"Suppose the $d$ products of matching query and key components are independent with mean zero and variance one. The dot product then has variance $d$. Dividing by $\sqrt d$ restores variance one. This scale concerns the comparison. Concatenation instead puts value outputs side by side before a learned linear map.",
        "The variance argument depends on the assumptions about the products. Correlations can change the scale. The concatenated width need not equal the model width.",
        "Three modules each compare records in 16 dimensions and return a weighted average of vectors of identical width. A final dense linear map takes the concatenated outputs to seven numbers using 105 coefficients with no bias. Can you infer the width of the averaged vectors?",
        r"The map uses seven coefficients per input coordinate. This gives $105/7=15$ inputs in total and $15/3=5$ coordinates per module. The 16 dimensions are used to compare records before the averaging step."),
    "transformer-context": (
        "Sequence context and position",
        "A model predicting the next event should have the same information during training as it will have when the event is still unknown.",
        r"With full attention, shared pointwise maps and no position signals, reordering rows permutes queries, keys and values together. The score matrix is permuted along both axes. Row normalisation respects this permutation. Reordering the paired weights and values leaves each corresponding weighted sum unchanged, so outputs follow the input permutation.",
        "A fixed causal mask changes which keys are visible after a permutation. The unrestricted symmetry argument no longer applies.",
        "A system predicts tomorrow’s demand from the vector stored at today’s date. During training every date can read every other date including tomorrow’s observed demand. Engineers add precise date labels. Does this correct the evaluation?",
        "No. Date labels identify future records but leave them readable. Restrict every information path into today’s prediction to available history, or build examples from prefixes alone. Evaluate with the same information cutoff as deployment."),
    "state-and-horizon": (
        "State and planning horizon",
        "A useful state is a compact summary of what could affect the next decision. If the same summary hides different consequences for an action, it has dropped relevant history.",
        r"Suppose every pair of histories with the same summary and remaining horizon admits the same actions and gives the same conditional distribution of immediate cost and next summary for each action. Then each action has the same expected cost plus any fixed continuation function of that summary. With terminal costs also determined by the summary, backward induction gives matching values at equal remaining horizons.",
        "Equal current rewards alone cannot establish state sufficiency. Compare future possibilities and the time available as well.",
        "A shop records only the total number of meals on the shelf. Each lasts for two selling days and expires after its second day. Today there are five meals, no deliveries and no sales. Can this record determine tomorrow’s opening stock? What extra information suffices?",
        "If all five meals are on their first day, five remain tomorrow. If all five are on their second day, none remain. Tracking the number due to expire tonight together with the total distinguishes the two cases."),
    "policy-returns": (
        "Returns and policy values",
        "A route can look excellent on a lucky run. To price a repeated decision rule, include both the chance of selecting each action and the randomness after selection.",
        r"Condition first on the chosen action. A policy assigning probability $\pi(a\mid s)$ to action $a$ gives $V(s)=\sum_a\pi(a\mid s)Q(s,a)$, where $Q$ includes following the same policy thereafter. Each action value averages all its downstream outcomes with their conditional probabilities.",
        "Averaging all leaves equally assumes equally likely complete paths. Count a branch’s probability once for each decision along the path.",
        "A dispatch rule sends half of all packages by rail for 4 credits each. The rest go by road for 2 credits unless delayed. One road trip in four costs 14 instead. Is a budget of 5 credits per package sufficient on average?",
        r"The conditional road mean is $(3\cdot2+14)/4=5$. The full mean is $(4+5)/2=4.5$, within budget on average. A single delayed road package still exceeds the budget. Account for both branch probabilities."),
    "value-and-policy-iteration": (
        "Value iteration and policy iteration",
        "A planner can repeatedly reassess one decision rule before changing it, or repeatedly compare available actions using the current estimates. The intermediate numbers have different meanings.",
        r"For a finite discounted model with bounded rewards and $0\le\gamma<1$, consider two value tables differing by at most $d$. For each action the expected discounted continuation differs by at most $\gamma d$. Maximisation cannot enlarge this bound. Repeated optimality sweeps therefore converge to a unique fixed point.",
        "One sweep from a rough table need not identify the optimal action. Repeated evaluation sweeps for a fixed policy may approach its value without ever reaching it exactly. In a finite discounted model the corresponding linear equations give the exact value.",
        "A kiosk alternates between quiet and busy days. Operating earns 1 on a quiet day and 6 on a busy one. Retiring today earns 4 and ends the process. Tomorrow’s rewards count half. Starting on a quiet day, should you retire? Justify the long-run comparison.",
        r"Operating forever gives $Q=1+B/2$ on quiet days and $B=6+Q/2$ on busy ones. Solving gives $Q=16/3$ and $B=26/3$. Both exceed 4, so the proposed values satisfy the optimality equations in both states. Keep operating."),
    "exploring-actions": (
        "Exploration and greedy actions",
        "An experiment can gather evidence only about the option it actually tries. Deliberate randomisation prevents a currently unpopular option from being completely ignored.",
        r"With $k$ actions and a fixed unique leader, each nonleader has chance $\epsilon/k$ on each independent draw under uniform exploration. The probability of never trying a specified nonleader in $n$ draws is $(1-\epsilon/k)^n$. The chance of at least one trial is its complement.",
        "The leader can change after a reward update. A probability computed under fixed rankings need not apply to a learning run with changing estimates.",
        "Each evening a venue independently rolls a fair six-sided die. On six it tries a new menu. Otherwise it keeps the original. Over two evenings, is the chance of trying the new menu at least once exactly one third?",
        r"No. Both evenings keep the original with probability $(5/6)^2$. Subtracting from one gives $11/36$. Adding two chances of $1/6$ would count the two-trial event twice."),
    "returns-and-bootstraps": (
        "Monte Carlo and temporal differences",
        "Learning from an unfinished route requires a guess about what happens beyond the observed steps. The quality of that guess matters even if the latest reward is known exactly.",
        r"Compare a complete return $r+\gamma G'$ with a one-step target $r+\gamma V(s')$ on the same path. Their difference is $\gamma(G'-V(s'))$. Even a correct conditional mean can differ from a realised tail. At true termination both continuations vanish.",
        "A recording budget can expire in a continuing process. Treating every such cutoff as a terminal state systematically removes the continuation from those targets.",
        "A service contract pays 3 today. Its record stops at midnight although the contract continues. From tomorrow onward its estimated value at tomorrow’s prices is 10. Money one day later is discounted by half. Should a current estimate based on these figures be 3?",
        r"The estimate is $3+10/2=8$. A recording cutoff does not end the payments. Identify the remaining amount as an estimate. A genuinely terminated contract would be worth only 3."),
    "on-and-off-policy": (
        "Sarsa and Q-learning",
        "Experience may come from an exploratory operator while the rule being evaluated would make another choice. Specify whose future behaviour the update should represent.",
        r"For one observed nonterminal transition with the same reward and same estimates, subtract the Sarsa target from the Q-learning target. The result is $\gamma(\max_b Q(s',b)-Q(s',a'))$. For nonnegative discount it cannot be negative. A positive discount and a strictly inferior sampled action make the difference positive.",
        "The comparison assumes fixed identical estimates on both sides. A higher target on one transition does not establish a better learned policy.",
        "A courier earns 2 on the last leg. Its next options have estimated returns 7 and 3. It chooses the higher one with probability 0.75. Future returns count half. Before the next choice is recorded, compare the expected target using that choice with the target using the highest estimate.",
        r"The expected chosen continuation is $0.75(7)+0.25(3)=6$. The expected target is $2+6/2=5$. The maximum-based target is $2+7/2=5.5$. The gap reflects the possibility of choosing the lower estimate."),
    "multistep-returns": (
        "Multi-step targets",
        "When another reward arrives you can replace one estimated part of a return with evidence, moving the point where prediction takes over.",
        r"On a continuing path with fixed estimates, extending an $n$-step target adds $\gamma^n(r_{n+1}+\gamma V(s_{n+1})-V(s_n))$. Earlier rewards cancel in the subtraction. This shows why even a positive new reward can lower the target when the replaced estimate was optimistic.",
        "Keep the terminal reward once. A reset begins a different episode and contributes no continuation to the previous one.",
        "A club values future weekly points at half per week. It expects 12 points of remaining value one week from now. A revised forecast replaces that part with 2 points then and a further value of 8 the following week. How does today’s estimate change?",
        r"The old contribution today was $12/2=6$. The new one is $2/2+8/4=3$. The change is $-3$. Compare both at today’s prices and remove the old estimate rather than adding to it."),
    "shared-features": (
        "Linear value approximation",
        "A prediction for one situation can change after training on a different one. Shared coordinates allow generalisation and can also cause interference.",
        r"An update $\Delta w=\alpha(G-w^Tx)x$ changes the estimate for another feature vector $z$ by $z^T\Delta w=\alpha(G-w^Tx)z^Tx$. With a positive learning rate and positive prediction error, aligned features raise the second estimate, perpendicular features leave it fixed and a negative dot product lowers it.",
        "A shared intercept acts like an extra feature equal to one. Include it when checking whether updates affect another prediction.",
        r"An estimator reports $ax_1+bx_2$ with no intercept. New data increase $a$ by 2 and decrease $b$ by 3. A technician claims all predictions on positive inputs will change. Find a counterexample.",
        r"The prediction change is $2x_1-3x_2$. Choose $(3,2)$ to cancel it. Any strictly positive pair with $2x_1=3x_2$ works. Check cancellation without assuming particular initial weights."),
    "eligibility-traces": (
        "Accumulating eligibility traces",
        "When an outcome arrives late, recent inputs can share credit with the current one. A decaying record controls the extent of this influence.",
        r"Set $c=\gamma\lambda$ and initialise the trace at zero. Expanding $z_t=x_t+cz_{t-1}$ gives $x_t+cx_{t-1}+c^2x_{t-2}+\cdots$ back to the episode start. Each additional step multiplies an earlier feature’s influence by $c$. Repeated visits can reinforce one another.",
        "Reset an episodic trace before a new independent episode. Otherwise the next episode’s first error may change weights for the last episode’s inputs.",
        "A fault logger halves its stored number before adding each reading. From zero it sees 1, 0, 0. A new independent test then starts with a reading of zero. Compare the first stored number of that test with and without clearing the logger.",
        r"The first run ends at $1/4$. With clearing the next value is zero. Without clearing it is $1/8$, entirely due to the earlier test. Show the repeated halving and identify the unintended carryover."),
    "model-replay": (
        "Models and experience replay",
        "A stored observation can be reused cheaply. A simulator can generate alternatives. Which of them represents the process operating today depends on how its probabilities were obtained.",
        r"For a buffer of $n$ recorded targets, uniform sampling with replacement has mean $\sum_i y_i/n$. A model with outcome probabilities $p_j$ and targets $g_j$ gives mean $\sum_j p_j g_j$. Matching these means does not imply matching individual outcomes, and neither mean must match a changed environment.",
        "Drawing more samples reduces random error about the source you use. It cannot remove a systematic discrepancy between that source and deployment.",
        "A factory log contains 8 defective parts in 100. After a redesign a calibrated simulator gives a defect chance of 2%. A manager estimates today’s rate by averaging equal numbers of uniformly replayed old records and simulated outcomes. What rate should that estimate approach?",
        r"The sources contribute expected rates $0.08$ and $0.02$. Equal weighting gives $0.05$, three percentage points above the calibrated current rate. Reuse changes the data mixture even when each source is sampled faithfully."),
    "replay-targets": (
        "Frozen targets in deep Q-learning",
        "A learner can chase its own changing estimates when it predicts both sides of an update. A separate snapshot lets many stored examples keep the same target during training.",
        r"For a fixed target $y$ and online estimate $q_\theta$, differentiating half the squared difference gives $(q_\theta-y)\nabla_\theta q_\theta$. No derivative passes into the frozen network. After a snapshot refresh, the same nonterminal record can acquire a different target.",
        "In standard DQN both the maximum and its value come from the target network. Selecting with the online network and evaluating with the target network is a different update.",
        "A stored nonterminal event pays 4. Its assigned label is the payout plus half the largest next estimate from a frozen table. The table changes from (6,2) to (1,4) at a refresh. The current predictor still outputs 6 for the recorded event. Does the signed label-minus-prediction error change?",
        r"The first label is $4+6/2=7$ and the refreshed label is $4+4/2=6$. The error drops from 1 to 0 despite the unchanged prediction. Identify which table controls the label and apply the maximum after each refresh."),
}


def build(key, rng):
    """Build a calculation independently from the quiz and delayed example."""
    a, b = rng.randint(2, 13), rng.randint(2, 15)
    if key == "shared-gradients":
        return (
            f"One scalar appears twice in $f(w)=w(w+{a})$. What is the derivative at $w={b}$?",
            2*b + a, "Hold each occurrence fixed in turn and add the two contributions.",
            f"The product rule gives $(w+{a})+w$. The paths contribute ${a+b}$ and ${b}$, giving ${2*b+a}$.")
    if key == "sampled-feedback":
        m = 1 - a/4
        return (
            fr"An integrator $\dot x=u$ starts at ${b}$. Every quarter second set $u=-{a}x$ using the current state and hold it fixed until the next sample. Find $x$ after two intervals.",
            b*m*m, "Use a fresh reading for the second command.",
            f"The state changes by a quarter of the held command. The multiplier is $1-{a}/4={m:g}$. From ${b}$ the readings are ${b*m:g}$ then ${b*m*m:g}$.")
    if key == "pid-control":
        return (
            f"A controller uses an unfiltered backward difference with gain ${b}$. Error falls from ${a}$ to $-{a}$ over a quarter second. What is the signed derivative contribution to the command?",
            -8*a*b, "Divide the change by the interval before applying the gain.",
            fr"The change is $-{2*a}$. Dividing by $1/4$ gives $-{8*a}$. The term is ${b}(-{8*a})={-8*a*b}$.")
    if key == "control-effort":
        x = a + b/2
        return (
            f"A tracker can command any real $u$. Its error starts at ${a}$ and drifts by an additional ${b}/2$. What minimum cost can it achieve for $({x:g}+u)^2+3u^2$?",
            3*x*x/4, "Find the command first, then evaluate the cost.",
            fr"The slope $2({x:g}+u)+6u$ vanishes at $u={-x/4:g}$. The curvature is eight. The minimum cost is $3({x:g})^2/4={3*x*x/4:.12g}$.")
    if key == "local-linearisation":
        return (
            fr"For $f(x,u)=xu$ near $({a},{b})$, increase $x$ by ${a}/2$ and decrease $u$ by ${b}/4$. Find the true value minus the first-order prediction.",
            -a*b/8, "Expand the product of the perturbed factors and isolate the term of order two.",
            fr"The omitted product is $\Delta x\Delta u=({a}/2)(-{b}/4)={-a*b/8:g}$.")
    if key == "learning-curves":
        return (
            f"A classifier makes ${a}$ errors in 20 validation photos at one site and ${b}$ errors in 40 at another. What error probability do you estimate if each site is equally likely and photos are uniform within sites?",
            (2*a+b)/80, "Average the two error proportions using equal site weights.",
            f"The estimate is $({a}/20+{b}/40)/2={2*a+b}/80$. Pooling all 60 photos would favour the larger site.")
    if key == "fourier-bins":
        return (
            fr"A nonzero bin ${a}$ in a 32-point DFT uses the negative exponent convention. A circular delay of ${b}$ samples adds what phase in units of $\pi$, before reducing modulo a full turn?",
            -a*b/16, "Find the bin's cycles per sample. A delay contributes a negative phase.",
            fr"The shift is $-2\pi({a})({b})/32$ radians. Dividing by $\pi$ gives ${-a*b/16:g}$.")
    if key == "fft-scaling":
        return (
            fr"A real {2*b}-sample record has constant offset ${a}$ plus a cosine of amplitude 3 completing one full cycle in the record. What is the real part of its unscaled DFT coefficient at index zero?",
            2*b*a, "The zero index adds the samples with equal weights.",
            fr"The cosine sums to zero over the cycle. The constant contributes ${2*b}\cdot{a}={2*b*a}$, with no second DC bin.")
    if key == "frequency-filtering":
        return (
            f"Two real sequences start at index zero, have lengths ${a}$ and ${b}$ and end with values ${a+1}$ and ${b-1}$ respectively. Zero-pad as needed to length $L={a+b-2}$. Multiply their unscaled DFTs and invert with factor $1/L$. By how much does the result at index zero exceed the linear convolution there?",
            (a+1)*(b-1), "Find the largest possible sum of two indices and compare it with the transform length.",
            fr"The product of the first samples appears in both results. Only the product at the final index ${a-1}+{b-1}={a+b-2}$ wraps onto zero, adding ${a+1}\cdot{b-1}={(a+1)*(b-1)}$.")
    if key == "filter-before-decimating":
        rate = 4*b + 40
        return (
            f"A cosine starting at its peak has frequency ${rate//2+a}$ Hz. A recorder samples at ${2*rate}$ Hz and keeps every other sample from time zero, without filtering. Find the equivalent frequency in $[0,{rate//2}]$ Hz.",
            rate//2-a, "The retained rate is half the original. Find the distance from that rate to the tone.",
            fr"The new rate is ${rate}$ Hz. At the retained times the two phases add to whole turns. The equivalent frequency is ${rate}-{rate//2+a}={rate//2-a}$ Hz.")
    if key == "spectrograms":
        return (
            f"A record contains ${10*a+b}$ samples. A spectrogram uses complete unpadded windows of length ${4*a}$ starting at zero and advancing by ${b}$ samples. How many time columns result?",
            2 + 6*a//b, "Count all legal start positions, including zero.",
            fr"The final legal start is at most ${10*a+b}-{4*a}={6*a+b}$. Including zero gives $1+\lfloor {6*a+b}/{b}\rfloor={2+6*a//b}$ columns.")
    if key == "image-histograms":
        return (
            f"A patch has ${a}$ pixels at level 0, ${b}$ at level 1 and 5 at level 2. Map each level to the fraction of pixels at or below it, with no rounding during the map. What is the mean output intensity?",
            (a*a+b*(a+b)+5*(a+b+5))/(a+b+5)**2, "Average the mapped levels with weights given by their original pixel counts.",
            fr"Of ${a+b+5}$ pixels, the cumulative counts are ${a},{a+b},{a+b+5}$. The mean is $({a*a}+{b*(a+b)}+{5*(a+b+5)})/{a+b+5}^2$.")
    if key == "image-distance":
        return (
            fr"Two real patches are $({a},1)$ and $(1,{b})$. Find the squared Euclidean distance after dividing each by its own length.",
            2 - 2*(a+b)/((a*a+1)*(b*b+1))**0.5, "Use the dot product of the two unit vectors.",
            fr"The raw dot product is ${a+b}$. The squared distance is $2-2({a+b})/\sqrt{{{(a*a+1)*(b*b+1)}}}$ after normalisation.")
    if key == "convolution-or-correlation":
        return (
            f"On a real window $({a},0,{b})$ listed oldest first, use kernel $(-1,2,3)$. Find the aligned dot product minus the dot product with the kernel reversed.",
            4*(b-a), "Subtract the reversed weights from the listed weights.",
            fr"The difference kernel is $(-4,0,4)$, so the result is $4({b}-{a})={4*(b-a)}$.")
    if key == "shared-kernels":
        return (
            fr"A single dense $2\times2$ filter covers ${a}$ input channels. It runs at ${b}$ spatial positions. How many scalar multiplications of weights and inputs are evaluated directly, without counting bias?",
            4*a*b, "Weights are reused, but each location requires its own products.",
            fr"Each position needs ${4*a}$ multiplications. In all ${4*a}\cdot{b}={4*a*b}$ products are evaluated.")
    if key == "stride-and-pooling":
        return (
            f"A signal of length ${4*a+b}$ is scanned by a width-3 filter at stride 2. Pool the resulting single channel in complete disjoint triples from the start. Without padding at either stage, how many pooled values remain?",
            ((4*a+b-3)//2+1)//3, "Count the filtered positions first. Discard a trailing incomplete triple.",
            fr"Filtering gives $1+\lfloor({4*a+b}-3)/2\rfloor={(4*a+b-3)//2+1}$. There are ${((4*a+b-3)//2+1)//3}$ whole triples.")
    if key == "sequence-counts":
        return (
            f"In one log, ${a}$ consecutive A tokens are followed by ${b}$ consecutive B tokens and one final A. Without end markers or smoothing, what fraction of adjacent pairs have identical tokens?",
            (a+b-2)/(a+b), "Count within each run. Each boundary gives one unequal pair.",
            f"Among ${a+b}$ pairs, ${a-1}$ are AA and ${b-1}$ are BB. Thus the fraction is ${a+b-2}/{a+b}$.")
    if key == "word-representations":
        return (
            f"A document has ${a}$ copies of token A with vector $(3,1)$ and ${b}$ copies of B with vector $(2,-2)$. What is the sum of coordinates of the mean token vector?",
            4*a/(a+b), "Add the coordinates of each token vector before averaging over occurrences.",
            fr"A contributes 4 and B contributes zero to the coordinate sum. Their mean contribution is ${4*a}/{a+b}$.")
    if key == "latent-semantics":
        return (
            fr"An uncentred term matrix has singular values ${a+b},{b},1$ and no others. Find the squared Frobenius error of the best rank-one approximation.",
            b*b+1, "The given values are stretches, not squared stretches.",
            fr"Keep the largest direction ${a+b}$. The other two contribute ${b}^2+1^2={b*b+1}$ to squared error.")
    if key == "relative-embeddings":
        return (
            fr"For a code $({a},-{b})$, subtract its cosine score against the north anchor $(0,1)$ from its cosine score against the east anchor $(1,0)$. What is the result?",
            (a+b)/(a*a+b*b)**0.5, "Use a common code length for both unit anchors.",
            fr"The respective numerators for east and north are ${a}$ and $-{b}$. The difference is ${a+b}/\sqrt{{{a*a+b*b}}}$.")
    if key == "embedding-transfer":
        return (
            fr"One domain contains ${a}$ known token occurrences, ${b}$ unseen occurrences recovered by a fragment model and two further occurrences still missing. By how many percentage points does coverage rise after adding the fragment model?",
            100*b/(a+b+2), "Keep the original total number of occurrences in the denominator.",
            fr"Only the ${b}$ recovered occurrences add coverage. The increase is $100\cdot{b}/{a+b+2}$ percentage points.")
    if key == "attention-mask":
        return (
            fr"Three scaled scores are $(0,\ln {a},\ln {b})$. A mask hides the first key. What normalised softmax weight goes to the last key?",
            b/(a+b), "Use only exponentials of scores whose keys remain visible.",
            fr"Allowed exponentials are ${a}$ and ${b}$. The last weight is ${b}/{a+b}$.")
    if key == "attention-heads":
        return (
            fr"Each of ${a}$ heads returns ${b}$ value coordinates per query. Their concatenation passes through a dense map to width 8 with one bias per output. How many trainable scalars are in this final map alone?",
            8*(a*b+1), "Each output reads every concatenated coordinate.",
            fr"The input width is ${a}\cdot{b}={a*b}$. Each of the eight outputs uses that many weights and one bias. The total is $8({a*b}+1)={8*(a*b+1)}$.")
    if key == "transformer-context":
        total = a+b
        return (
            f"A length-{total} sequence has no padding. Each query can read itself and up to ${a-1}$ immediately preceding keys. Count allowed ordered pairs for one head.",
            a*(a+1)//2+a*b, "Count the rows that can see fewer keys than the full window.",
            fr"Row counts rise from 1 through ${a}$, then remain at ${a}$ for ${b}$ more rows. The total is ${a*(a+1)//2}+{a*b}={a*(a+1)//2+a*b}$.")
    if key == "state-and-horizon":
        return (
            f"A machine can save ${a}$ credits each remaining day, including today, after an immediate fee of ${a*b+b}$ credits. What smallest positive integer number of days makes the undiscounted net saving strictly positive?",
            (a*b+b)//a+1, "Break-even is insufficient. Count the first whole day above it.",
            fr"For $n$ days require ${a}n>{a*b+b}$. The smallest integer is $\lfloor {a*b+b}/{a}\rfloor+1={(a*b+b)//a+1}$.")
    if key == "policy-returns":
        return (
            fr"One route ends with payout ${a+b}$ today. The other pays nothing today and ${b}$ tomorrow, then ends. They are equally likely. With daily discount $1/2$, how much does taking the first route for sure increase expected return?",
            a/2 + b/4, "Price both routes today and compare the first with their mean.",
            fr"The route values are ${a+b}$ and ${b}/2$. Replacing the equal mixture by the first gains half the difference, ${a/2+b/4:g}$.")
    if key == "value-and-policy-iteration":
        return (
            f"In one state a stay action earns ${a}$ and returns to that state. Exit earns ${b}$ and ends the process. Starting with value zero, perform two reward-maximising sweeps with discount 0.5. What is the second value?",
            max(b, a+max(a,b)/2), "Exit has no continuation. Stay uses the value from the preceding sweep.",
            fr"The first value is ${max(a,b)}$. The second is the larger of ${b}$ and ${a}+{max(a,b)}/2$, giving ${max(b,a+max(a,b)/2):g}$.")
    if key == "exploring-actions":
        return (
            f"Among ${a}$ actions, a unique leader stays fixed for ${b}$ rounds. Each round chooses uniformly among all actions with probability 0.4 and otherwise takes the leader. What is the expected number of nonleader choices?",
            2*b*(a-1)/(5*a), "A random draw can include the leader. Compute the probability of another choice.",
            fr"Each round picks a nonleader with probability $0.4({a-1}/{a})$. Multiplying by ${b}$ gives ${2*b*(a-1)}/{5*a}$ expected choices.")
    if key == "returns-and-bootstraps":
        return (
            fr"A path earns 1, then ${a}$, then 2 and terminates. The value estimate just after earning 1 was ${b}$. With discount $1/2$, find the complete return minus the one-step target at the start.",
            (a+1-b)/2, "The first reward cancels. Discount both tails from the same starting point.",
            fr"The true tail pays ${a}+2/2={a+1}$ one step in. The difference today is $({a+1}-{b})/2={(a+1-b)/2:g}$.")
    if key == "on-and-off-policy":
        return (
            f"A nonterminal move earns ${a}$. The sampled next action has estimated value 1 and the best is worth ${a+b}$. From identical estimates, use discount 0.5 and learning rate 0.25. What is the Q-learning updated estimate minus the Sarsa updated estimate for this move?",
            (a+b-1)/8, "The old estimate and reward cancel. Scale the continuation gap twice.",
            fr"The target gap is $({a+b}-1)/2$. The updated estimate gap is a quarter of that, ${(a+b-1)/8:g}$.")
    if key == "multistep-returns":
        return (
            f"With discount 0.5 and fixed estimates, a continuing path gives two rewards of 1 each, then ${a}$. Values after two and three moves are ${b}$ and 4. Find the three-step target minus the two-step target.",
            (a+2-b)/4, "Compare continuations at the second step, then discount back to the start.",
            fr"The old continuation at step two was ${b}$. The new one is ${a}+4/2={a+2}$. The current difference is $({a+2}-{b})/4={(a+2-b)/4:g}$.")
    if key == "shared-features":
        return (
            f"Start a linear value model without bias at zero weights. For features $(1,{a})$ and fixed target ${b}$, take one gradient step on half-squared error at rate 0.5. Find the prediction for $(2,-1)$.",
            b*(2-a)/2, "Compute the new weights first, then take their dot product with the second vector.",
            fr"The update gives $({b}/2,{a*b}/2)$. The second prediction is ${b}-{a*b}/2={b*(2-a)/2:g}$.")
    if key == "eligibility-traces":
        return (
            fr"An accumulating trace starts at zero and takes scalar inputs ${a},0,{b}$. At each step halve the old trace then add the input. On step three the target exceeds the prediction by 2. At rate $1/4$, what weight change comes from the third update alone?",
            a/8 + b/2, "The first input has been halved twice before the third update.",
            fr"The trace reaches ${a}/4+{b}$. Multiply by the rate and third error to get ${a/8+b/2:g}$.")
    if key == "model-replay":
        return (
            f"A buffer has ${a}$ terminal wins and ${b}$ terminal losses. A win pays 4 and a loss zero. A model predicts a win with probability one half. Find the model’s expected payout minus that under uniform replay.",
            2*(b-a)/(a+b), "Compute each source's expected terminal reward separately.",
            fr"The model mean is 2. Replay gives ${4*a}/{a+b}$. The difference is ${2*(b-a)}/{a+b}$.")
    if key == "replay-targets":
        return (
            f"Standard DQN uses frozen next values $({a},{b})$ on a nonterminal move with reward 1 and discount 0.5. The recorded action has online prediction 2. What is the half-squared prediction error?",
            (max(a,b)-2)**2/8, "Use the larger frozen next value in the label. Square the error before halving.",
            fr"The target is $1+{max(a,b)}/2$. The target minus prediction is ${(max(a,b)-2)/2:g}$. Half its square gives ${(max(a,b)-2)**2/8:g}$.")
    raise KeyError(key)
