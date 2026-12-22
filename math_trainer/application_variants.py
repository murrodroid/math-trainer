"""Paper reasoning, inverse calculations and contrasts for applications."""


def build(key, form, rng):
    if form not in (1, 2, 3):
        raise ValueError(form)
    return _forms(key, rng.randint(2, 16), rng.randint(2, 16))[form - 1]


def _forms(key, a, b):
    if key == "shared-gradients":
        return (
            (f"Two loss terms have slopes {a} and −{b} for one weight. Switch from their sum to their mean. How should the plain gradient step size change to preserve the update?",
             None, "Compare the coefficients of both slopes.",
             f"The summed slope is {a-b} and the mean slope is {(a-b)/2:g}. Doubling the rate cancels the halving. If the slopes cancel, any rate gives zero."),
            (f"Two branches contribute to a summed loss. Plain gradient descent at rate 0.25 moves the shared weight from {a+b} to {a}. One branch contributes slope {a}. Find the other slope.",
             4*b-a, "Recover the total slope from the signed step.",
             f"The weight fell by {b}, so the slope was {4*b}. Subtracting {a} leaves {4*b-a}."),
            (f"Two inputs to a differentiable loss have partial derivatives {a} and {b}. Tie the inputs to $w$ and $-2w$ respectively at this point. Which way does increasing the weight push the loss to first order?",
             None, "Track the signed change of each input.",
             f"A change $h$ produces changes $h$ and $-2h$. The first-order loss change is $({a}-2({b}))h={a-2*b}h$, so it {'rises' if a>2*b else 'falls' if a<2*b else 'has no linear change'}."),
        )
    if key == "sampled-feedback":
        return (
            (fr"An integrator $\dot x=u$ holds $u=-{a}x$ from the latest reading, with time in seconds. Design a sample interval that halves the error magnitude with a sign reversal on each step. Explain why it works.",
             None, "Decide what signed multiplier is wanted.",
             f"Over time $h$ the state becomes $(1-{a}h)x$. Equating the multiplier to $-1/2$ gives $h=3/{2*a}$ seconds."),
            (fr"For $\dot x=u$ a controller samples every 0.25 s and holds $u=-kx$ from that reading. The state goes from 8 to −{a} in one interval. Find $k$.",
             (8+a)/2, "Use the old state throughout the hold.",
             f"The change is $-8k/4=-2k$. Hence $8-2k=-{a}$ and $k={(8+a)/2:g}$."),
            (fr"A biased sensor reports $x+{a}$. Each second, $\dot x=u$ receives a held command equal to minus half this reading. Where does the true state settle? Justify convergence.",
             None, "Follow the sensor reading over one interval.",
             f"The next reading is $x+{a}-(x+{a})/2$. Repeated halving drives the reading to zero, so the state approaches $-{a}$."),
        )
    if key == "pid-control":
        return (
            (f"A setpoint jumps by {a} and a sensor reading rises by {b} in one second. Compare differentiating the error (setpoint minus reading) with using minus the measurement slope. Use unit gain and backward differences.",
             None, "Separate the two sources of error change.",
             f"The error changes by {a-b}, giving {a-b} per second. The other term is −{b} per second. The difference of {a} comes entirely from moving the setpoint."),
            (f"A PI command must stay at {a+b} while its proportional gain switches to 2. Current error is {a}. What stored integral is needed immediately after switching if integral gain is 4?",
             (b-a)/4, "Find how much command the integral must supply.",
             f"Require ${2*a}+4I={a+b}$. The integral must be $I={b-a}/4={(b-a)/4:g}$."),
            (f"An error falls linearly from {a} to zero over two seconds. A controller credits the final error for the whole interval. How should you correct the integral record and why?",
             None, "Sketch the error over time.",
             f"The final-value rectangle has area zero. The actual triangle contributes $2({a})/2={a}$ error-seconds. Add that amount to the record."),
        )
    if key == "control-effort":
        return (
            (f"A device requires a total correction of {a} over two unrestricted pulses. Wear is the sum of squared pulse sizes. Is a single pulse optimal? Justify a better split if possible.",
             None, "Express the second pulse using the first.",
             f"Wear is $u^2+({a}-u)^2=2(u-{a/2:g})^2+{a*a/2:g}$. Equal pulses of {a/2:g} halve the single-pulse wear of {a*a}."),
            (f"For any real command $u$, the cost is $({a*b+b}-u)^2+ru^2$ with positive $r$. The optimum is {b}. Infer $r$.",
             a, "At the minimum, marginal tracking benefit balances marginal wear.",
             f"Half the slope is $(1+r)u-{a*b+b}$. At {b} it vanishes when $1+r={a+1}$, so $r={a}$. Positive curvature ensures a minimum."),
            (f"The cost $({a}+u)^2+{b}u^2$ is rewritten using a control dial $v=2u$. Which coefficients must change to preserve the trade-off?",
             None, "Check the physical command produced by one dial unit.",
             f"Substitute $u=v/2$ throughout. This gives $({a}+v/2)^2+({b}/4)v^2$. Keeping the original wear coefficient would charge four times the actual wear."),
        )
    if key == "local-linearisation":
        return (
            (f"A sensor reports $f(x)={a}x^2$. Near zero a tangent model predicts a flat signal. Can it distinguish zero from an input of 0.1? Compare with the true reading.",
             None, "Evaluate the slope at the operating point.",
             f"The slope ${2*a}x$ vanishes at zero, so the tangent predicts zero at either input. The true reading rises by ${a}/100={a/100:g}$."),
            (f"A sensor has response $f(x)=x^2$. Starting at $x={a}$, what signed input increment produces a rise of {a*b} in the tangent prediction?",
             b/2, "Relate the desired output change to the local slope.",
             f"The slope is ${2*a}$. Solve ${2*a}h={a*b}$ for $h={b/2:g}$. The true rise also includes $h^2$."),
            (f"A controller models $f(u)={a}|u|$ at zero by a single straight line. Can one slope match the first-order behaviour for both command signs?",
             None, "Compare equal steps to either side.",
             f"The right slope is {a} and the left slope is −{a}. Any single slope leaves an error proportional to step size on at least one side."),
        )
    if key == "learning-curves":
        return (
            (f"A lab checks {a} checkpoints on its test set and reports the lowest test error. How would you redesign evaluation for an honest estimate?",
             None, "Identify where the choice of checkpoint entered the reported score.",
             f"Choosing the minimum among {a} estimates can reward chance fluctuations. Treat these data as validation, freeze the selected checkpoint, then measure on a fresh representative holdout."),
            (f"At a checkpoint, site A error is {a}% and site B error is {a+20}%. Deployment error is {a+b}%. Assuming these are the only sites and their rates hold, what percentage of cases comes from B?",
             5*b, "Express the excess over A as a fraction of the full site gap.",
             f"B raises average error by {b} percentage points out of a possible 20. Its share is ${b}/20$, or {5*b}%."),
            (f"Stop after two successive validation losses without a strict new minimum. Losses from epoch {b} onward are {a+2}, {a}, {a}, {a+1}, {a-1}. Monitoring starts at {b}. Which weights would be restored online if you save only strict improvements?",
             None, "Walk the sequence without looking past the stopping point.",
             f"Epoch {b+1} lowers loss to {a}. The tie and rise use both chances, so training ends at epoch {b+3} and restores epoch {b+1}. The loss of {a-1} is never observed."),
        )
    if key == "fourier-bins":
        n = 4*a
        frequency = a + (b % 2)/2
        return (
            (f"A real {4*a}-sample trace has DFT coefficient $2+{b}i$ at bin {a}. An editor blanks this bin alone. Can the inverse still be entirely real?",
             None, "Inspect the partner bin.",
             f"Bin {3*a} still holds $2-{b}i$. Real signals require conjugate pairs, so the partner must also be blanked."),
            (f"A tone at {a*b} Hz completes exactly {b} cycles during a recording sampled at {64*a*b} Hz. Include the start and exclude the endpoint. How many samples are in the record?",
             64*b, "One cycle occupies the reciprocal of the tone frequency in seconds.",
             f"The duration is ${b}/{a*b}=1/{a}$ seconds. Multiplying by {64*a*b} samples per second gives {64*b}."),
            (fr"Record $e^{{2\pi i({frequency:g})t}}$ for one second at {n} Hz from time zero, excluding the endpoint. Use an unscaled negative-exponent DFT with no window taper or padding. Which bins from 0 to {n-1} are nonzero?",
             None, "At bin $k$, find the phase change between successive terms of the Fourier sum.",
             f"Each step turns by $({frequency:g}-k)/{n}$ revolutions. "
             + (f"The ratio $r$ satisfies $r^{{{n}}}=-1$. The sum $2/(1-r)$ is nonzero at every bin."
                if b % 2 else f"At $k={a}$ all terms are 1. Elsewhere the ratio $r$ satisfies $r^{{{n}}}=1$ with $r$ different from one, so the sum vanishes. Thus only bin {a} survives.")),
        )
    if key == "fft-scaling":
        return (
            (f"A length-{a} FFT uses an unscaled forward sum. A developer uses the opposite sign and no scaling to reconstruct a unit impulse at zero. What signal results and what correction is needed?",
             None, "Each forward coefficient is one.",
             f"At zero, all {a} terms add to {a}. Elsewhere the roots of unity cancel. Divide the reconstruction by {a}."),
            (f"An unscaled {a}-point DFT has sum of squared magnitudes {a*b}. Find the sum of squared sample magnitudes.",
             b, "Each unscaled Fourier basis vector has squared length equal to the record length.",
             f"Orthogonality makes spectral energy {a} times sample energy under this scaling. Divide {a*b} by {a} to obtain {b}."),
            (f"An unscaled {a}-point FFT has magnitude {b} at bin 1. Join two copies of the record end to end. What happens to this feature in the longer unscaled transform?",
             None, "Track cycles over the entire new record.",
             f"It moves to bin 2. At this bin both copies have identical phase weights, so the coefficient doubles and magnitude becomes {2*b}."),
        )
    if key == "frequency-filtering":
        return (
            (f"A length-{a} circular filter multiplies every DFT coefficient by 1 except bin zero, which it clears. What happens in time to a record with mean {b}?",
             None, "Which samples depend on the zero bin?",
             f"The zero bin contributes the constant {b} to every sample. Each output is its input minus {b}, so the result has zero mean."),
            (f"A circular filter with taps $({a},-1,2)$ acts on a record whose sample sum is {b}. Find the sum of all outputs.",
             (a+1)*b, "Each tap sees every sample once.",
             f"Each shift preserves the sum, so the total is $({a}-1+2){b}={(a+1)*b}$."),
            (f"A circular filter adds each sample to its predecessor on a loop of {a} samples. Can you recover every input from its output? Justify your answer.",
             None, "What must the difference of two inputs with equal outputs look like?",
             "Equal outputs force consecutive input differences to be negatives of each other. "
             + (f"After {a} steps the sign flips. Periodicity forces the difference to vanish, so the input is unique."
                if a % 2 else "An even loop allows alternating 1 and −1, which gives the same output as all zeros. Recovery is ambiguous.")),
        )
    if key == "filter-before-decimating":
        return (
            (f"A recorder at {12*a} Hz keeps every third reading starting at time zero. A vibration at {2*a} Hz has unknown phase. Must its amplitude survive correctly?",
             None, "Consider sampling a sine at its zero crossings.",
             f"The new rate is {4*a} Hz, exactly twice the tone frequency. A zero-phase sine vanishes at every retained time. A cosine can survive, so phase matters."),
            (f"An ideal low-pass filter leaves frequencies through {a} Hz inclusive. From {2*a*b+a} samples per second, what largest integer decimation factor leaves the new Nyquist frequency strictly above the band?",
             b, "Impose the strict inequality before rounding.",
             f"For factor $d$, require ${2*a*b+a}/d>{2*a}$, or $d<{b+0.5}$. Thus {b} works and {b+1} fails."),
            (f"An input alternates {a} and −{a} starting positive at index zero. Compare smoothing adjacent pairs before keeping even indices with applying the same average after keeping even indices. Ignore edges.",
             None, "Write down the sequence immediately after each first operation.",
             f"Smoothing first produces zero everywhere. Decimating first leaves a constant {a}, so later averaging preserves the spurious constant."),
        )
    if key == "spectrograms":
        return (
            (f"At {100*a} samples per second a spectrogram uses {4*a} samples per frame and hop {b}. A reader claims successive columns describe disjoint events. How much data do they share?",
             None, "Compare frame width and start spacing.",
             f"Each hop moves the frame by {b} samples. The overlap is the positive part of width minus hop, giving {max(4*a-b, 0)} shared samples."),
            (f"A spectrogram uses complete unpadded frames of width {2*a} and hop {a}. Starts begin at zero. Find the shortest record giving {b} columns, in samples.",
             a*(b+1), "Place the start of the final frame.",
             f"The final start is $({b}-1){a}={(b-1)*a}$. Including its {2*a} samples requires {a*(b+1)} samples in all."),
            (f"A display shows only DFT magnitudes of disjoint rectangular frames of {a} samples. One sample is {b} in an otherwise silent frame. Can you locate it within that frame?",
             None, "How does the position of a single impulse enter each Fourier sum?",
             f"Moving the pulse changes only phase. Every unscaled magnitude equals {b} at any position, so only the containing frame is identifiable."),
        )
    if key == "image-histograms":
        level = a if a >= b+2 else a+1 if a+2 >= b else a+2
        return (
            (f"A strip has {a} pixels at 0 and {b} at 2. If every pixel is replaced by the mean, is the histogram preserved? Assume real output levels.",
             None, "Find the mean using the counts.",
             f"The mean is ${2*b}/{a+b}$, strictly between the two levels. All {a+b} pixels now share one new level. The mean survives while the distribution changes."),
            (f"A grey image has {a} pixels at {a}, 2 at {a+1} and {b} at {a+2}. What is the smallest observed level whose cumulative count reaches at least half the image?",
             level, "Track the count through each level.",
             f"The cumulative counts are {a}, {a+2} and {a+b+2}. The first one reaching {(a+b+2)/2:g} pixels occurs at level {level}."),
            (f"Two strips have {a} and {b} pixels. The first is entirely black and the second entirely white. When does averaging their normalised histograms reproduce the combined histogram?",
             None, "Compare the black fraction under both rules.",
             f"Averaging gives black fraction $1/2$. Pooling pixels gives ${a}/{a+b}$. They agree exactly for equal lengths, which {'holds' if a==b else 'fails'} here."),
        )
    if key == "image-distance":
        return (
            (f"Compare scans $(1,{a})$ and $({b+1},{a+b})$. A uniform additive brightness shift should be ignored. Propose a preprocessing step and verify it.",
             None, "Look at the difference within each pair.",
             f"Subtract each scan’s own mean. Both reduce to $({(1-a)/2:g},{(a-1)/2:g})$, so their distance becomes zero."),
            (f"The squared distance between two unit-normalised patches is {a/10:g}. What is their cosine similarity?",
             (20-a)/20, "Expand the squared difference of the vectors.",
             f"Unit lengths give $2-2c={a/10:g}$ for cosine $c$. Hence $c={(20-a)/20:g}$."),
            (f"A detector compares $(0,0)$ to patches $({a},0)$ and $({b},{b})$. Could replacing Euclidean distance by its square change which patch is nearest? Justify with these values.",
             None, "Check order on nonnegative numbers.",
             f"The squared distances are {a*a} and {2*b*b}. The first patch is {'nearer' if a*a<2*b*b else 'farther'}. Taking square roots preserves the order."),
        )
    if key == "convolution-or-correlation":
        return (
            (f"On the ordered patch $(1,{a},{b})$, compare the sign of the dot product with $(-1,0,1)$ to that with the reversed kernel. What edge interpretation changes?",
             None, "Which endpoint is subtracted?",
             f"The first gives {b-1}, indicating a rise. Reversal gives {1-b}. A positive-response detector would now favour a fall."),
            (f"A real kernel $(1,c,{b})$ gives response {2*a+1+b} on the full patch $(1,2,1)$. Find $c$ even though the kernel orientation is unknown.",
             a, "Both endpoints carry equal input.",
             f"Either orientation gives $1+2c+{b}={2*a+1+b}$. Removing the endpoints leaves $2c={2*a}$, so $c={a}$."),
            (f"A trained layer takes aligned dot products with $(1,{a},-{b})$. A replacement reverses its stored kernel before applying it. What should you store to preserve every full-window output?",
             None, "Match each coefficient after the library’s reversal.",
             f"Store $(-{b},{a},1)$. Reversing twice recovers the original weights on every patch."),
        )
    if key == "shared-kernels":
        return (
            (f"A shared width-{a} filter scans a circular row at stride one. The input shifts right by {b} cells. Explain how the outputs move and which assumption matters.",
             None, "Identify the patch now seen by each output.",
             f"Output $j$ sees the old patch at $j-{b}$ modulo row length. Shared coefficients and bias give its old response, shifted right by {b}. Position-specific weights could break this."),
            (f"A layer uses {a} shared one-dimensional filters. Each has width 3, spans all input channels and has one bias. The total parameter count is {a*(3*b+1)}. How many input channels?",
             b, "Remove the biases before counting weights per offset.",
             f"Each filter has {3*b+1} scalars. Removing one bias leaves {3*b} weights over three offsets, hence {b} channels."),
            (f"The same scalar bias is added to {a} outputs with loss derivative 1 each and one more with derivative −{b}. How should these sites influence a descent step on the bias?",
             None, "Differentiate the same bias at each output.",
             f"Each local derivative of output with respect to bias is one. The loss slope is {a-b}, so a positive-rate step {'lowers' if a>b else 'raises' if a<b else 'leaves unchanged'} the bias."),
        )
    if key == "stride-and-pooling":
        return (
            (f"A disjoint max-pooling layer takes the row $({a},0,0,{b})$ in pairs. Shift the row right by one with circular wraparound. Explain any change in the maxima.",
             None, "Rebuild the pairs after shifting.",
             f"The original outputs are $({a},{b})$. Now $({b},{a})$ share a pair and the other is empty of peaks, giving $({max(a,b)},0)$."),
            (f"Complete windows of width {a} begin at zero and advance by three. What largest unpadded row length yields exactly {b} windows?",
             a+3*b-1, "Locate the first window that must fail to fit.",
             f"An extra window would start at index {3*b} and require length {3*b+a}. The largest safe length is {3*b+a-1}."),
            (f"A pool takes the maximum of $(-{a},-{b})$ at an edge. What happens if a third, missing entry is padded with zero? How could you exclude it?",
             None, "Check whether zero is neutral for a maximum.",
             f"The real maximum is $-{min(a,b)}$. Zero wins if inserted. Mask the missing entry or use negative infinity to preserve the real maximum."),
        )
    if key == "sequence-counts":
        if a == b:
            endpoints = "The counts agree. Start and end on the same token, either A or B."
        elif abs(a-b) == 1:
            start, end = ("A", "B") if a > b else ("B", "A")
            endpoints = f"The extra {start}{end} forces a start at {start} and an end at {end}."
        else:
            endpoints = f"The difference of {abs(a-b)} exceeds one, so this log is impossible."
        return (
            (f"A log repeats the block A B A C exactly {a} times. Can the previous token alone always predict the next observed token? Would the previous two suffice?",
             None, "Inspect both occurrences of A in the repeating block.",
             f"A leads to B and C {a} times each. With two predecessors, CA leads to B and BA to C. AB and AC both lead to A whenever followed. Two suffice where available."),
            (f"A context has {a} observed successors X and some Y, the only alternatives. After adding one count to each alternative, the estimate for X is 0.25. How many Y were observed?",
             3*a+2, "Recover the adjusted total, then remove the added counts.",
             f"The adjusted X count is {a+1}. The adjusted total is {4*(a+1)}, giving {3*(a+1)} adjusted Y and {3*a+2} observed Y."),
            (f"A single log containing only A and B has {a} adjacent AB pairs and {b} adjacent BA pairs. Could these counts be correct? If so, what can you infer about its endpoints?",
             None, "Ignore consecutive copies of the same token. What kind of switch can follow an AB switch?",
             "The switches must alternate, so the two counts differ by at most one. " + endpoints),
        )
    if key == "word-representations":
        return (
            (f"A token consists of {a} copies of fragment X and one Y. Their scalar codes are 1 and −{b}. Does removing duplicates before averaging change the sign?",
             None, "Compare occurrence weights with equal weights per distinct fragment.",
             f"The occurrence mean is $({a}-{b})/{a+1}$, which is {'positive' if a>b else 'negative' if a<b else 'zero'}. Deduplication gives $(1-{b})/2$, always negative here."),
            (f"A document averages {a} scalar token codes to {b}. After one more token the mean rises by 1. Find the new token’s code.",
             a+b+1, "Recover both sums using the appropriate lengths.",
             f"The old sum is {a*b}. The new sum is $({a+1})({b+1})={(a+1)*(b+1)}$. Their difference is {a+b+1}."),
            (f"Token vectors are $A=(0,{a})$, $B=({2*b},0)$ and $C=({b},{a/2:g})$. Could a classifier using only mean vectors separate AB from CC? Would adding length help?",
             None, "Compare their sums and token counts.",
             f"Both sums are $({2*b},{a})$ over two tokens. Neither mean nor length separates them. A count of C would distinguish these documents."),
        )
    if key == "latent-semantics":
        return (
            (f"A two-by-two term matrix is {a} times the identity. A program keeps one singular direction. Must independent runs retain the same direction? Give two candidates and compare squared Frobenius errors.",
             None, "Check whether the two singular values differ.",
             f"Both singular values equal {a}. Keeping either coordinate discards one entry of size {a}, giving the same optimal squared error {a*a}. The direction is ambiguous."),
            (f"A document matrix has squared Frobenius norm {a*a+b*b} and just two nonzero singular values. One is {b}. Find the other.",
             a, "Express total squared entry size in singular coordinates.",
             f"Subtract ${b}^2$ to leave {a*a}. Singular values are nonnegative, so the missing value is {a}."),
            (f"A term direction $u$ gives a document score of {a}. Another implementation returns $-u$. How should the score change to preserve the reconstructed component?",
             None, "Write the contribution as score times direction.",
             f"Use score −{a} because $(-{a})(-u)={a}u$. A simultaneous sign flip preserves the component, so score signs require a shared convention."),
        )
    if key == "relative-embeddings":
        return (
            (f"Compare the vector $({a},1)$ by cosine to anchors $(1,0)$ and $(0,1)$ in that order. The classifier subtracts the second score from the first. What happens if you reverse the anchor order at prediction?",
             None, "Compare numerators with the same positive denominator.",
             f"The numerator changes from {a-1} to {1-a}. The length is unchanged, so the margin reverses sign. Restore the original order or exchange the classifier weights."),
            (f"A code has length {a}. Its cosine similarity to an anchor of length {b} is 0.5. Recover the dot product.",
             a*b/2, "Undo both length normalisations.",
             f"The cosine divides the dot product by {a*b}. Multiplication restores the dot product {a*b/2:g}."),
            (f"A code $(1,1)$ and anchor $(1,0)$ both have their first coordinate multiplied by {a}. Explain whether their cosine remains invariant.",
             None, "Compare squared cosines to avoid square roots.",
             f"The squared cosine changes from $1/2$ to ${a*a}/{a*a+1}$. Both cosines are positive, so the score increases. Unequal axis scaling can distort angles."),
        )
    if key == "embedding-transfer":
        return (
            (f"A domain has {a} occurrences of one known word and {b} different unseen words used once each. Why might coverage by word type and by occurrence give different impressions?",
             None, "Count distinct spellings separately from positions.",
             f"Type coverage is $1/{b+1}$. Occurrence coverage is ${a}/{a+b}$, higher because the recognised type repeats {a} times."),
            (f"A test sample contains 100 token occurrences, with {a+b} errors overall. Covered occurrences account for {a} errors. Among 20 uncovered occurrences, what percentage did the fallback get wrong?",
             5*b, "Separate error counts before choosing a denominator.",
             f"The fallback made {a+b} minus {a}, or {b}, errors. Dividing by 20 and multiplying by 100 gives {5*b}%."),
            (f"A frozen word table maps {a} different new product names to one vector. Each has a distinct label and occurs once in an identical sentence frame. Bound the number a deterministic classifier of these vectors alone can get right.",
             None, "Count distinct input representations and distinct desired outputs.",
             f"Every input is identical, so there is one predicted label. It can match at most one of the {a} names. Preserving spelling could remove this collision."),
        )
    if key == "attention-mask":
        return (
            (f"All {a} keys for a padding query should be excluded. A developer replaces every score by the same finite negative number before softmax. What weights result, and how should a required zero output be enforced?",
             None, "Subtract the row maximum before exponentiating.",
             f"All shifted scores are zero, yielding weights $1/{a}$. The average can be nonzero. Skip this row and emit zero explicitly."),
            (f"Only two keys are visible. The second softmax weight is {a} times the first. Scalar values are {b} and $v$, and the weighted output is {a+b}. Find $v$.",
             a+b+1, "Normalise the ratio, then undo the weighted average.",
             f"The weights are $1/{a+1}$ and ${a}/{a+1}$. Solve ${b}+{a}v={(a+b)*(a+1)}$ to get $v={a+b+1}$."),
            (f"In softmax attention a valid key with score zero competes with {a} padding keys. Their scores are also zero and their values vanish. Is clearing padding values enough to preserve a valid value of {b}?",
             None, "Count every term in the denominator.",
             f"Without a score mask, the output is ${b}/{a+1}$. Masking padding before normalisation restores the valid key’s full weight and output {b}."),
        )
    if key == "attention-heads":
        return (
            (f"Two heads produce scalar outputs {a} and −{b}. A final map computes twice the first minus the second. How can you exchange the heads while preserving the map’s output for every query?",
             None, "Follow the weight attached to each head.",
             f"Reorder the coefficients from $(2,-1)$ to $(-1,2)$. The result remains {2*a+b}. Reordering only the heads would give {-2*b-a}."),
            (f"An attention head divides each query–key dot product by the square root of the common width. A raw score of {a*b} becomes {b}. Recover the width.",
             a*a, "What does the ratio of raw to scaled scores measure?",
             f"The divisor is ${a*b}/{b}={a}$. Squaring gives width {a*a}."),
            (f"Two heads both use weights $(1/2,1/2)$ over two tokens. Their respective scalar value pairs are $(0,{2*a})$ and $(0,-{2*b})$. Can one head’s output simply replace the other?",
             None, "Distinguish where a head reads from what it reads.",
             f"The first output is {a} and the second is −{b}. Equal attention patterns alone cannot guarantee equal outputs because the value projections differ."),
        )
    if key == "transformer-context":
        return (
            (f"An encoder processes two unrelated documents of lengths {a} and {b} as a single stream. Does allowing all earlier positions keep their contexts separate? Specify a repair.",
             None, "Consider the first row of the second document.",
             f"Position {a+1} can read all {a} earlier tokens from another document. Require the same document ID as well as a nonfuture key at every layer."),
            (f"Each of {a} attention layers can read its own position and the {b} previous positions. Other operations are tokenwise. Numbering from one, what earliest input can affect the final output at position {a*b+a}?",
             a, "Trace the longest possible backward jump at each layer.",
             f"The maximum reach is {a*b} positions. Taking every full jump reaches position {a*b+a} minus {a*b}, or {a}."),
            (f"In a sequence of {a} tokens each row receives its own token embedding and must predict that same token. Attention excludes current and future keys and returns zero for empty rows. Can the token still leak through a residual connection?",
             None, "Trace the original input embedding through the skip path.",
             f"Yes. Even at position {a} the current embedding can reach the predictor through the residual path. Shift inputs so that the row receives the preceding token, with a start marker for the first."),
        )
    if key == "state-and-horizon":
        return (
            (f"At a depot sell now for {a} or spend one day shipping to a buyer who pays {a+b} tomorrow. No discount, costs or salvage. Should days remaining enter the decision if tomorrow could fall outside the horizon?",
             None, "Compare the last day with the day before.",
             f"On the last day only selling yields revenue. With tomorrow included, shipping earns {b} more. Identical inventory requires different decisions depending on time left."),
            (f"A warehouse starts with {a+b} units. After {b} days, each with a choice to sell one unit or none and no replenishment, how many distinct stock levels are reachable?",
             b+1, "Group histories by number of units sold.",
             f"Every sales total from 0 to {b} is feasible. Remaining stock ranges from {a} through {a+b} inclusive, giving {b+1} possibilities."),
            (f"A robot earns {a} points only for its first visit to a beacon. It can reach the same location and battery level with or without a past visit, then move to the beacon. What minimal extra memory preserves reward predictions?",
             None, "Compare a first visit with a return.",
             f"A single visited flag distinguishes an available {a}-point bonus from a spent one. Set it after entering the beacon. Further visit counts cannot affect this reward."),
        )
    if key == "policy-returns":
        return (
            (f"One policy earns {a} for sure. Another earns zero or {2*a} with equal probability. Which minimises the chance of earning less than {b}, and would mean return decide?",
             None, "Compare each payout with the strict threshold.",
             f"Both means are {a}. The shortfall probabilities are {int(a<b)} and {0.5 if b<=2*a else 1:g}. "
             + ("The first is safer." if b<=a else "The second is safer." if b<=2*a else "Both always fall short.")),
            (f"A policy chooses route A with probability 0.25, otherwise route B. Mean return is {a+b} overall and {a+4*b} on A. Infer the mean return on B.",
             a, "Separate the contribution from route A.",
             f"Multiply the mixture equation by four. Then ${4*(a+b)}={a+4*b}+3B$, giving $B={a}$."),
            (f"Two policies currently tie on total undiscounted return. One episode lasts {a} steps and the other {b}, both deterministically. Each step now earns a bonus of one. Does the tie survive?",
             None, "Count bonus payments under each policy.",
             f"The first gains {a} and the second {b}. The new first-minus-second difference is {a-b}, so {'they tie' if a==b else 'the first wins' if a>b else 'the second wins'}."),
        )
    if key == "value-and-policy-iteration":
        return (
            (f"The only moves are A to B for zero and B to terminal for {a}. Both values start at zero. With discount 0.5, does one simultaneous sweep agree with updating B then A in place?",
             None, "Which version of B does A read?",
             f"Both give B value {a}. Simultaneous updates use old B, giving A zero. In place A reads the new B and becomes {a/2:g}."),
            (f"A fixed policy pays {a} now and ends with probability 0.5. Otherwise it returns to the same state to repeat. With discount 0.75, what is the infinite-horizon expected value?",
             8*a/5, "Continuation requires both survival and discounting.",
             f"The equation is $V={a}+0.375V$. Dividing {a} by 0.625 gives {8*a/5:g}."),
            (f"A one-state process pays {a} on every step forever. An engineer removes discounting and still tries to solve for finite total value. Show what happens to successive sweeps from zero.",
             None, "Write the undiscounted recurrence.",
             f"Each sweep adds {a}. After $n$ sweeps the value is ${a}n$, which diverges. No finite number can satisfy $V={a}+V$."),
        )
    if key == "exploring-actions":
        return (
            (f"A policy has {a} actions and two tied leaders. With probability 0.2 it samples uniformly from all actions, otherwise it takes the first leader. What changes if ties are instead split fairly?",
             None, "Separate the exploratory share from the remaining mass.",
             f"Every action keeps its $0.2/{a}$ exploration share. The first leader’s extra 0.8 becomes 0.4 each for both leaders."),
            (f"A policy explores uniformly over {a} actions and otherwise takes a unique leader. One specified nonleader is chosen with probability 0.05. What percentage of choices use exploration?",
             5*a, "Each action gets the same share of exploration.",
             f"The specified action takes one of {a} equal shares. Total exploration probability is ${a}(0.05)={a/20:g}$, or {5*a}%."),
            (f"Exactly {a} exploratory trials are available for {a} actions. Compare sampling uniformly with replacement to trying a random permutation. Which guarantees coverage and why?",
             None, "Consider the possibility of a duplicate trial.",
             f"A permutation visits each action once. Independent draws with replacement can all select the same action, leaving {a-1} unseen. Only the permutation guarantees coverage."),
        )
    if key == "returns-and-bootstraps":
        return (
            (f"A process pays {a} now, then either 0 or {2*b} with equal probability and ends. The intermediate state has exact value {b}. At discount 0.5 compare the mean and variability of the full return and one-step target.",
             None, "List both possible full returns.",
             f"Full returns are {a} and {a+b}, averaging {a+b/2:g}. The one-step target always equals {a+b/2:g}, so it has the same mean and zero variance."),
            (f"A one-step target for a continuing transition was logged as {a+b}, including immediate reward {a}. At discount 0.5, which successor value was used?",
             2*b, "Isolate the discounted part.",
             f"The continuation contributes {b}. Undo the factor of one half to obtain {2*b}."),
            (f"A deterministic process pays {a} then {b} and ends. The intermediate estimate is too high by {a}. How does this bias the starting one-step target at discount 0.25? Would waiting for both rewards help?",
             None, "Separate the actual second reward from the estimation error.",
             f"The actual return is {a+b/4:g}. The target uses {a+b} in place of {b}, so it overshoots by {a/4:g}. Waiting removes this estimation error."),
        )
    if key == "on-and-off-policy":
        return (
            (f"Three next actions have values $({a},{a},1)$. The behaviour takes the second, while a greedy implementation picks the first. Must Sarsa and Q-learning use different targets?",
             None, "Compare selected values separately from action identities.",
             f"Both continuations equal {a}, the maximum. Equal reward and discount produce the same target despite different actions."),
            (f"A nonterminal move paid {a}. The sampled next action was valued at {b} and the best at {b+2}. A tabular Sarsa step at learning rate 0.5 and discount 0.5 left the current estimate at {a+b}. Recover its value before the step.",
             a+1.5*b, "Determine which action supplies the continuation, then undo the averaging step.",
             f"The sampled action gives target ${a}+{b}/2={a+b/2:g}$. The new value is halfway from the old value to the target, so the old one was ${2*(a+b)}-{a+b/2:g}={a+1.5*b:g}$."),
            (f"A replay log stores reward {a} and a nonterminal successor with estimates {b} and {b+1}. The action actually selected there was lost. With discount 0.5, which of the sampled Sarsa and Q-learning targets can be reconstructed?",
             None, "Identify what depends on the missing sample.",
             f"Q-learning gives {a+(b+1)/2:g} from the maximum. Sampled Sarsa could give that or {a+b/2:g}, so these records cannot identify its target."),
        )
    if key == "multistep-returns":
        return (
            (f"An estimate at the end of a three-step target is too high by {a}. How much does that alone distort the target at discounts 0.5 and 1?",
             None, "Count the discount factors applied to the final estimate.",
             f"The error passes through three factors, giving ${a}/8={a/8:g}$ at 0.5. With discount one, all {a} units pass through."),
            (f"A continuing path pays 0 then an unknown reward. Its two-step target is {a+b} with discount 0.5 and a value estimate of {4*a} after both moves. Recover the second reward.",
             2*b, "Peel off the twice-discounted estimate first.",
             f"The estimate contributes {a}. That leaves {b} as half the second reward, so the reward was {2*b}."),
            (f"An agent receives {a} now and {b} on each of the next two steps. The value estimate after step three is {a}. Set discount to zero. Can collecting three rewards change the starting target compared with using one?",
             None, "Which reward carries no discount?",
             f"Only the first reward contributes. Later rewards and both possible bootstrap terms carry a positive power of zero, so both targets are {a}."),
        )
    if key == "shared-features":
        return (
            (f"Two states have identical nonzero features but desired values {a} and −{b}. Can a shared linear predictor fit both? Find the best common prediction under equal squared penalties.",
             None, "Optimise over one common scalar prediction.",
             f"Both states get the same prediction. For prediction $p$, the summed loss has slope $2(p-{a})+2(p+{b})$. The unique best prediction is their mean {(a-b)/2:g}."),
            (f"A linear predictor has one feature of value 2 and no bias. One gradient step on half-squared error at rate 0.125 raises the same prediction by {a}. What was target minus old prediction?",
             2*a, "The feature enters both the weight change and the resulting prediction change.",
             f"With residual $e$, the weight changes by $0.125(2)e$. Multiplying by 2 gives $0.5e={a}$, so $e={2*a}$."),
            (f"Two linear predictions use features $({a},0)$ and $(0,{b})$. Append a constant 1 to both. Explain how a plain gradient step on the first half-squared error with target minus prediction {a} affects the second at rate 0.5.",
             None, "Check the new feature dot product.",
             f"The dot product rises from zero to one. The shared intercept increases by {a/2:g} and the weight on the second coordinate is unchanged. The second prediction therefore rises by {a/2:g}."),
        )
    if key == "eligibility-traces":
        return (
            (f"An accumulating trace retains half its old value and adds the current feature. Starting at zero, it sees {2*a}, then −{a}. Must a nonzero second prediction error change this weight?",
             None, "Evaluate the signed trace before multiplying by the error.",
             f"The first trace is {2*a}. Half of it cancels −{a}, leaving zero. The trace-weighted second update vanishes even with nonzero error."),
            (f"A scalar trace retains half its old value before adding each input. A reading of {a} leaves trace {a+b}. Recover the trace immediately before processing this reading.",
             2*b, "Remove the current contribution first.",
             f"The retained part is {b}. Doubling gives the previous trace {2*b}."),
            (f"An accumulating trace starts at zero and receives {a} every step. Compare long-run behaviour when the retained fraction is 0.5 versus 1.",
             None, "Compare a geometric sum with repeated addition.",
             f"With half retained the trace approaches ${a}/(1-0.5)={2*a}$. Full retention adds {a} forever, giving ${a}n$ after $n$ steps with no finite limit."),
        )
    if key == "model-replay":
        return (
            (f"A buffer holds {a} terminal moves paying 0 and {b} continuing moves paying 1. A simulator samples reward and termination independently from their recorded frequencies. Can it generate a terminal move paying 1? Compare with uniform replay.",
             None, "Write down the two marginal probabilities. How does a replay draw pair those observations?",
             f"The simulator combines a terminal flag with probability ${a}/{a+b}$ and a payout of 1 with probability ${b}/{a+b}$. Independence gives ${a*b}/{(a+b)**2}$ for this pair. Replay preserves each recorded pair, so its probability is zero."),
            (f"A replay buffer contains {a} successes and {b} failures. Each success gets twice the sampling weight of a failure. In {2*a+b} draws with replacement, what is the expected number of successes?",
             2*a, "Sum the sampling weights of each outcome type.",
             f"Successes carry {2*a} of {2*a+b} total weight. Multiplying that probability by the draw count gives {2*a}."),
            (f"A buffer contains {a} observations from one action and none from another. Could {100*b} uniform draws reveal how the missing action behaves? What extra information could help?",
             None, "Identify the possible outcomes of a replay draw.",
             f"The missing action has probability zero on every draw. Collect its outcomes or use a model with justified assumptions that relate the actions. Reuse alone provides no evidence about it."),
        )
    if key == "replay-targets":
        error = b/2-a
        return (
            (f"A terminal DQN record pays {a}. A reset state has frozen maximum {b}. At discount 0.5 a trainer assigns label {a+b/2:g}. Diagnose the label.",
             None, "Does a new episode contribute to the old return?",
             f"The terminal target is {a}. The excess {b/2:g} comes from bootstrapping across the reset. Mask continuation at a true terminal."),
            (f"A frozen DQN target equals {a+b}. The online prediction is $2w$ at $w={a}$. What is the derivative with respect to $w$ of half the squared difference?",
             2*(a-b), "Differentiate the online prediction while holding the label fixed.",
             f"The prediction minus label is {a-b}. Multiplying by prediction slope 2 gives {2*(a-b)}."),
            (f"A prediction $w$ is trained on half the squared difference from a frozen label ${a}+0.5({b})$. At $w={b}$ a developer uses ${a}+0.5w$ instead and differentiates through both sides. Does matching the label here preserve the gradient?",
             None, "Compare the slopes of the two prediction errors.",
             f"Prediction minus label is ${error:g}$ in both cases. With the label held fixed the error slope is one, so the frozen gradient is ${error:g}$. Differentiating both sides halves the slope and gives ${error/2:g}$. "
             + ("The gradients agree here only because the error vanishes." if error == 0 else "The current labels agree but the gradients differ.")),
        )
    raise KeyError(key)
