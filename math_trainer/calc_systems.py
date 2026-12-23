"""Spectral analysis, imaging and sequential decisions."""

AUDIT = {
    "fourier-modes": ("DC of circular convolution", "Recover odd-index sum from two modes"),
    "fourier-bins": ("Phase from delay", "Sample count from cycles"),
    "fft-scaling": ("DC from offset", "Parseval energy"),
    "spectrograms": ("Count complete frames", "Minimum record for a frame count"),
    "frequency-filtering": ("Wraparound error", "Sum after circular filtering"),
    "filter-before-decimating": ("Fold a tone", "Bound the decimation factor"),
    "image-histograms": ("Average after CDF mapping", "Recover a median"),
    "image-distance": ("Normalise and measure squared distance", "Recover cosine from distance"),
    "convolution-or-correlation": ("Effect of reversal", "Identify a tap from symmetric input"),
    "state-and-horizon": ("Break-even horizon", "Count reachable inventories"),
    "policy-returns": ("Gain over a discounted lottery", "Recover a conditional return"),
    "bellman-step": ("Minimum expected cost", "Break-even probability"),
    "value-and-policy-iteration": ("Two greedy sweeps", "Solve a policy fixed point"),
    "exploring-actions": ("Expected nonleader count", "Infer exploration probability"),
    "returns-and-bootstraps": ("Complete versus one-step target", "Recover bootstrap value"),
    "on-and-off-policy": ("Difference of Q and Sarsa updates", "Undo a Sarsa update"),
    "multistep-returns": ("Difference between horizons", "Infer a missing reward"),
    "shared-features": ("Cross-prediction after gradient step", "Infer residual from prediction change"),
    "eligibility-traces": ("Accumulated trace update", "Undo a decay step"),
    "model-replay": ("Model versus buffer expectation", "Weighted replay count"),
    "replay-targets": ("Frozen-target loss", "Differentiate the online loss"),
}


def extra(key, n):
    if key == "fourier-modes":
        return (
            (f"On a ring of 24 sites, multiply modes exp(2πi·{16+n}j/24) and exp(2πi·10j/24) pointwise. Which mode index in 0 to 23 results?", n+2, "Add the exponents.", f"The sum {26+n} reduces modulo 24 to {n+2}."),
            (f"A real length-32 sequence has DFT value 3 + {n}i at bin 5. What is the imaginary part at bin 27?", -n, "Pair opposite frequencies.", f"Conjugacy changes the sign of {n}i."),
            (f"An unscaled 20-point DFT has only two nonzero entries, both {10*n}, at bins 3 and 17. Find sample zero.", n, "At zero each synthesis exponential is one.", f"The inverse sum is {20*n} divided by 20."),
            (f"A pure complex mode on {6*n} sites has index 3. What is its smallest positive circular shift period in sites?", 2*n, "Require a whole number of turns.", f"Three divides {6*n}, so the first return is after {2*n} sites."),
            (f"An input mode of amplitude 3 emerges with amplitude {6*n} and reversed sign from a real circular filter. What is the signed eigenvalue?", -2*n, "Compare signed output with input.", f"Divide −{6*n} by three."),
            (f"Project onto the constant mode on {4*n} sites. The mean is 2. How much energy (sum of squared magnitudes) is removed by subtracting this projection?", 16*n, "Use orthogonality.", f"Each of {4*n} entries of the removed vector contributes four."),
        )
    if key == "fourier-bins":
        return (
            (f"A 20-point DFT samples at {20*n} Hz. What signed frequency in Hz does bin 17 represent in the principal interval?", -3*n, "Wrap the bin below zero.", f"Bin −3 times spacing {n} Hz gives {-3*n} Hz."),
            (f"An {8*n}-sample real record uses an equally long DFT. How many bins including DC and Nyquist are kept in a one-sided spectrum?", 4*n+1, "Count both endpoints.", f"Indices run from zero through {4*n}."),
            (f"At 100 Hz sampling, require exactly {n+1} bins per Hz by zero-padding 80 samples. How many zeros are needed?", 100*(n+1)-80, "Divide the sample rate by the actual bin spacing.", f"Length must be {100*(n+1)}. Subtract the 80 samples."),
            (f"A rectangular observation of a complex tone lasts {n}/4 seconds. The tone is 2 Hz above a reference. How many extra turns accumulate over that duration?", n/2, "Integrate the frequency difference.", f"Two turns per second for {n}/4 seconds give {n/2}."),
            (f"A real cosine sampled at 128 Hz lands in bins {n+1} and {63-n} of a 64-point DFT. What is the smallest positive analogue frequency above 64 Hz consistent with these bins?", 2*(63-n), "Reflect around Nyquist.", f"The upper bin is {63-n}. Multiply by the 2 Hz bin spacing."),
            (f"A tone is at fractional index {n+2}.25 on a DFT grid. After quadrupling transform length by padding, which exact index holds its frequency?", 4*n+9, "Spacing falls by four.", f"Multiply {n+2}.25 by four to obtain {4*n+9}."),
        )
    if key == "fft-scaling":
        return (
            (f"A length-20 real record contains a single bin-centred cosine away from DC and Nyquist. Its positive unscaled DFT bin has magnitude {10*n}. Find peak amplitude.", n, "Combine the two conjugate bins.", f"Twice {10*n} divided by 20 gives {n}."),
            (f"A 16-point unitary DFT has coefficient {n+1} at bin 3. What is the corresponding coefficient with no forward scaling?", 4*(n+1), "Undo the square-root normalisation.", f"Multiply {n+1} by √16."),
            (f"A coherent complex sinusoid of amplitude {n} is windowed with weights summing to 15. What is its unscaled DFT magnitude at its exact bin?", 15*n, "At the matching bin the rotations cancel.", f"The weighted sum is {n} × 15."),
            (f"An unscaled forward transform followed by an unscaled positive-exponent sum returns {6*n} at a position originally equal to 3. What is the transform length?", 2*n, "Both sums lack normalisation.", f"The round trip multiplies by length. Divide {6*n} by three."),
            (f"A 10-point forward DFT divides by ten. Two spectra with DC entries {n} and 2 are multiplied. What DC entry should the similarly scaled transform of the ordinary circular convolution have?", 20*n, "Undo both scales and reapply one.", f"Multiply the two means and the length, giving 10 × {n} × 2."),
            (f"A 20-point unscaled real DFT has only a Nyquist bin of {20*n}. Find sample 3.", -n, "The Nyquist mode alternates sign.", f"Divide by 20 then take the negative sign at odd index 3."),
        )
    if key == "spectrograms":
        return (
            (f"At 1000 Hz, uncentred frames of 21 samples start at zero with hop {n+2}. Find the centre time of frame index 3 in ms.", 3*n+16, "Use the midpoint of the sampled indices.", f"Start at {3*(n+2)} ms and add ten."),
            (f"A spectrogram of real data keeps DC through Nyquist with FFT length 32. For {n+2} frames how many scalar magnitudes are stored?", 17*(n+2), "Count frequency rows.", f"Seventeen rows times {n+2} frames."),
            (f"Rectangular frames of length {4*n} overlap by 75%. What is the hop in samples?", n, "Move by the non-overlapping part.", f"A quarter of {4*n} gives {n}."),
            (f"At 200 samples per second, a spectral ridge moves from 5 to {5+n} Hz over four hops of ten samples. Find its average slope in Hz per second.", 5*n, "Convert hops to seconds.", f"The elapsed time is 40/200 seconds. Divide {n} by 0.2."),
            (f"Rectangular windows have length {5*(n+1)} and hop five. Away from boundaries, by what factor must a plain overlap-add sum be divided for exact reconstruction?", n+1, "Count windows covering a sample.", f"The length spans {n+1} hops, so each sample appears {n+1} times."),
            (f"At 800 Hz a rectangular window must have first spectral null 100/{n} Hz from centre. What length in samples is needed?", 8*n, "Use sample rate divided by window length.", f"Divide 800 by 100/{n} to obtain {8*n}."),
        )
    if key == "frequency-filtering":
        return (
            (f"A circular filter has taps (2, {n}, −1) at indices 0 to 2 on an even ring. What signed gain multiplies an alternating input?", 1-n, "Alternate signs of taps.", f"The gain is 2 − {n} − 1."),
            (f"Cascade two filters with responses 2i and {n}i at the same frequency. Find the real part of the combined response.", -2*n, "Multiply the complex gains.", f"The product is {2*n} times i²."),
            (f"An FFT block has length 32. In overlap-save with a {n+2}-tap filter, how many new valid outputs does each full block supply?", 31-n, "Discard the contaminated prefix.", f"Discard {n+1} positions from 32."),
            (f"A circular filter has taps (1, c, 2). What c preserves a constant input after scaling the whole filter by 1/{n+4}?", n+1, "Require unit DC response.", f"The tap sum 3 + c must equal {n+4}."),
            (f"A filter has magnitude 0.5 in a band. The output power there is {n}. What was the input power in that band?", 4*n, "Power uses squared magnitude.", f"Undo the factor 0.25 to get {4*n}."),
            (f"A real filter removes a conjugate frequency pair from a 20-point record and preserves all other bins. Each removed unscaled DFT magnitude is {10*n}. How much signal energy (sum of squared magnitudes) disappears?", 10*n*n, "Apply Parseval to just the removed bins.", f"Divide twice {10*n}² by 20."),
        )
    if key == "filter-before-decimating":
        return (
            (f"A stream sampled at {120*n} Hz is decimated by three then four. What is the final Nyquist frequency in Hz?", 5*n, "Combine both rate changes.", f"Divide {120*n} by 12 and then two."),
            (f"Before decimation an unwanted component of amplitude {n} passes through a filter with magnitude 0.125. What amplitude reaches the downsampler?", n/8, "Scale amplitude by magnitude.", f"The output is {n}/8."),
            (f"Keep indices 2, 5, 8 and so on from {3*n+2} samples indexed from zero. How many are retained?", n, "Stop at the last available index.", f"The final retained index is {3*n-1}. Counting from 2 in threes gives {n}."),
            (f"Before halving the sample rate to 80 Hz, protect the band from DC through {10+n} Hz. At what frequency in Hz must the anti-alias stopband start at the latest?", 70-n, "Reflect the passband edge around the new Nyquist frequency.", f"Frequencies at and above 80 − {10+n} Hz fold into the protected band up to the old Nyquist limit."),
            (f"An unwanted tone has amplitude {n+1}. Its allowed residual amplitude is 0.01. What minimum input-to-output amplitude ratio is required?", 100*(n+1), "Divide the original amplitude by the limit.", f"The required ratio is {n+1}/0.01."),
            (f"After decimation by four a tone has frequency {n}/20 cycles per output sample. Assuming a positive input frequency below the new Nyquist limit, what was its frequency in cycles per input sample?", n/80, "The output interval spans four input intervals.", f"Divide {n}/20 by four."),
        )
    if key == "image-histograms":
        return (
            (f"Counts for levels 0,1,2 are ({n},3,5). After clipping levels above 1 to 1, how many unordered pairs of pixels have different levels?", 8*n, "Combine clipped bins.", f"Pair each of {n} black pixels with any of eight others."),
            (f"A binary image has fraction {n}/20 white, coded one. Find population variance.", n*(20-n)/400, "Squares equal the original pixels.", f"Subtract ({n}/20)² from {n}/20."),
            (f"Histograms (2,12,{n}) and (4,1,{n+9}) give counts. Find the sum of binwise minima.", n+3, "Keep common mass.", f"The minima are 2, 1 and {n}."),
            (f"Among 100 pixels at levels 0 or 5 the mean is {n}/5. How many are at 5?", 4*n, "Recover total intensity.", f"Divide total {20*n} by five."),
            (f"After inversion about 127.5 the maximum becomes {120+n}. Find the old minimum.", 135-n, "Inversion reverses order.", f"Subtract {120+n} from 255."),
            (f"A histogram has {n+12} saturated pixels. Seven lie inside a mask. How many lie outside?", n+5, "Split by region.", f"Subtract seven from {n+12}."),
        )
    if key == "image-distance":
        return (
            (f"Pixels differ by (−{n},2,−1). Find Manhattan distance.", n+3, "Use absolute values.", f"Add {n}, two and one."),
            (f"Two patches have difference ({n+3},{3-n}). Find squared Euclidean distance after subtracting each patch’s own mean.", 2*n*n, "Centre the difference.", f"Subtracting the mean difference of three leaves ({n},−{n}). Sum their squares."),
            (f"Independent residuals ({2*n},3) have variances 4 and 9. Find squared Mahalanobis distance.", n*n+1, "Weight by inverse variance.", f"Standardised residuals are {n} and 1. Sum their squares."),
            (f"What common offset added to (2,4) minimises squared distance to ({n+2},{n+6})?", n+1, "Average the required offsets.", f"The desired offsets are {n} and {n+2}. Their mean is {n+1}."),
            (f"Scale patch (1,2) to approximate ({n},{2*n+5}) in squared distance. What scale is optimal?", n+2, "Project the target.", f"Divide dot product {5*n+10} by squared norm five."),
            (f"Four residuals give mean square {(14+n*n)/4}. Three are 1,2,3. Find the absolute fourth residual.", n, "Undo averaging.", f"Subtract 14 from {14+n*n} and take the square root."),
        )
    if key == "convolution-or-correlation":
        return (
            (f"Correlate a {n+4} by 6 image with a 3 by 2 kernel at unit stride without padding. How many outputs?", (n+2)*5, "Count valid positions.", f"Multiply {n+2} rows by five columns."),
            (f"Linear convolution of unit impulses at indices {n} and 4 peaks at what index?", n+4, "Compose shifts.", f"Indices add to {n+4}."),
            (f"A 3 by 3 window has centre {n+2} and all neighbours 2. Give the centre weight eight and each neighbour minus one. Find the response.", 8*n, "Combine neighbours.", f"Eight times {n+2} minus 16."),
            (f"Match unit impulses at 3 and {n+5}. How far must the second shift left to maximise their dot product?", n+2, "Align supports.", f"Subtract three from {n+5}."),
            (f"A length {2*n+1} kernel slides along a long row. How many zeros per side preserve length at stride one?", n, "Restore lost positions.", f"Split the loss of {2*n} equally."),
            (f"Cascade convolution kernels (1,2) and (3,{n}). Find the equivalent middle tap.", n+6, "Collect terms with index sum one.", f"Cross terms give {n} + 2 × 3."),
        )
    if key == "state-and-horizon":
        return (
            (f"A machine has {n+2} modes and a binary flag. Across five decision times how many time-labelled states exist if all combinations occur?", 10*(n+2), "Include time.", f"Multiply {n+2} by two and five."),
            (f"Stock of {n+2} units expires tonight. Ten more last another day. Sell two oldest units. How many expire unsold tonight?", n, "Separate ages.", f"Remove two from {n+2}."),
            (f"A controller remembers the last {n+1} binary observations. How many full history strings are possible?", 2**(n+1), "Each position has two choices.", f"Multiply two by itself {n+1} times."),
            (f"With budget {6*n+1}, choose one action costing three or zero daily for {2*n-(-1)**n} days. No income arrives. How many paid actions at most?", min(2*n, 2*n-(-1)**n), "Check time and money.", f"The budget allows {2*n} purchases. Take the smaller of this and the number of available days ({2*n-(-1)**n})."),
            (f"A robot must reach {2*n+1} from zero by moving at most two units per turn. Minimum turns?", n+1, "Round up.", f"After {n} maximal moves it is still one unit short."),
            (f"A planner stores {6*(n+1)} values covering six states at every time including terminal time. How many decision stages?", n, "Remove the terminal slice.", f"Divide {6*(n+1)} by six and subtract one."),
        )
    if key == "policy-returns":
        return (
            (f"Pay {n} now and twice that one period later, then stop. Find present cost at discount 0.75.", 2.5*n, "Discount only the second payment.", f"Add {n} to 0.75 × {2*n}."),
            (f"A route pays zero or {2*n} with equal probabilities. Find return variance.", n*n, "Centre outcomes.", f"Both differ from mean {n} by magnitude {n}. Square it."),
            (f"Each visit pays {n+1} and returns to the same state forever. Find value for discount 0.8.", 5*(n+1), "Sum the geometric series.", f"Divide {n+1} by 1 − 0.8."),
            (f"An immediate payment of {n} ties ten paid one period later. What discount factor makes them equal?", n/10, "Equate present values.", f"Ten times the factor equals {n}."),
            (f"A policy selects A with probability {n}/10. Conditional on A, success has probability 0.5. Only successful A pays 30. Expected undiscounted bonus?", 1.5*n, "Multiply branch probabilities.", f"The joint chance is {n}/20. Multiply by 30."),
            (f"Expected discounted return is {3*n+3}. A fee applies today and again tomorrow. At discount 0.5, what fee leaves expected net return three?", 2*n, "Combine present costs.", f"Divide {3*n} by 1.5."),
        )
    if key == "bellman-step":
        return (
            (f"Earn 2 then reach values {4*n} and 4 with probabilities 0.25 and 0.75. Find the target at discount 0.5.", 2+(n+3)*0.5, "Average continuation.", f"Add half the expected value {n+3} to two."),
            (f"Two actions have backed-up rewards {n+4} and 2. The policy uses them equally. What is the gain from acting greedily?", (n+2)/2, "Compare maximum with mean.", f"Recover half the gap of {n+2}."),
            (f"Current value is 3. A maximising backup offers totals {n+3} and 1. Find the absolute Bellman residual.", n, "Compare backup with estimate.", f"Subtract three from {n+3}."),
            (f"An action pays 2 then continues at discount 0.5. Which successor value makes it tie an exit worth {n+4}?", 2*(n+2), "Equate backed-up values.", f"Subtract two from {n+4} and undo the half discount."),
            (f"A terminal move pays {n}. Code wrongly adds half a stored terminal estimate {2*n+4}. Find target overstatement.", n+2, "Terminal continuation vanishes.", f"The spurious term is half of {2*n+4}."),
            (f"Two equally likely observations precede a choice. Action rewards are ({2*n},0) or (0,4) respectively. What is optimal expected reward if you observe before choosing?", n+2, "Maximise separately.", f"Average {2*n} and four."),
        )
    if key == "value-and-policy-iteration":
        return (
            (f"Values start at zero. A earns {n} then goes to B. B earns 2 then goes to A. With discount 0.5 update A then B in place. Find new B.", 2+n/2, "Use fresh A.", f"Add half of {n} to two."),
            (f"A policy takes an exit paying 3. Another action pays {n+2} then returns to this state. At discount 0.5 find its advantage using the old policy value.", n+0.5, "Subtract the old value.", f"Compute {n+2} + 1.5 − 3."),
            (f"A policy alternates rewards {3*n} then 6 forever. At discount 0.5 find value starting with the first reward.", 4*n+4, "Group into pairs.", f"Divide pair value {3*n+3} by 1 − 0.25."),
            (f"Value iteration starts with maximum error {2**(n+1)}. Discount is 0.5. How many sweeps first guarantee error at most two by contraction alone?", n, "Halve the bound each sweep.", f"It takes {n} halvings to reach two."),
            (f"The maximum absolute optimal Bellman residual is {n}. With discount 0.75, what sup-norm error bound follows by summing the geometric series of changes?", 4*n, "Bound each change from the preceding one.", f"Divide {n} by 1 − 0.75."),
            (f"A fixed policy has values 10 here and {n+1} at the deterministic successor. At discount 0.5 what immediate reward is consistent?", 10-(n+1)/2, "Undo the backup.", f"Subtract half of {n+1} from ten."),
        )
    if key == "exploring-actions":
        return (
            (f"With probability {n}/10 explore uniformly across four actions, otherwise split equally between two leaders. Find probability of one specified leader.", .5-n/40, "Include both branches.", f"Add {n}/40 to half of {10-n}/10."),
            (f"Across three rounds exploration probabilities are {n}/10, 0.2 and 0.3. Find expected exploration count.", (n+5)/10, "Sum indicators.", f"Add {n}/10 to 0.5."),
            (f"A nonleader is chosen independently with probability {n}/20 per trial. Find probability it is missed in both of two trials.", (20-n)**2/400, "Multiply miss probabilities.", f"Square {20-n}/20."),
            (f"Exploration occurs independently with probability {n}/20 each round. What is the probability of exploring exactly once in two rounds?", n*(20-n)/200, "Count both orders.", f"Add two equal probabilities of ({n}/20) × ({20-n}/20)."),
            (f"Two actions pay 10 and {10-n}. Explore uniformly half the time and otherwise take the better action. Expected loss versus always taking the better?", n/4, "Multiply gap by worse-action probability.", f"The worse action costs {n} on one quarter of trials."),
            (f"A bonus rule adds c/√(visit count) to each mean. Means are {n+2} and 2 with counts 4 and 1. What c produces a tie?", 2*n, "Compare bonus differences.", f"Half of c must offset the gap {n}."),
        )
    if key == "returns-and-bootstraps":
        return (
            (f"Rewards are 2, −1 and {4*n}, then termination. Discount is 0.5. Find the full return.", n+1.5, "Work backwards.", f"Add 2 − 0.5 to a quarter of {4*n}."),
            (f"A terminal transition pays {n+2} from a state estimated at five. Find the signed TD error.", n-3, "Drop continuation.", f"Subtract five from {n+2}."),
            (f"A continuing transition pays 1 and reaches the same state estimated at {4*n}. With discount and learning rate both 0.5, find the updated value.", 3*n+0.5, "Use the old value in the target.", f"Average {4*n} and {1+2*n}."),
            (f"A one-step target is {n+3} for reward 3 and successor value ten. What discount was used?", n/10, "Isolate discounted continuation.", f"Divide the difference {n} by ten."),
            (f"A target of 24 moves estimate 4 to {4+2*n}. What fraction of the error was applied?", n/10, "Compare change and error.", f"Divide {2*n} by 20."),
            (f"First visits to a state in two episodes gave returns 2 and {n+2}. The only other visit was later in episode one and returned 20. Find the every-visit mean.", (24+n)/3, "Count all visits equally.", f"Divide total {24+n} by three."),
        )
    if key == "on-and-off-policy":
        return (
            (f"Target assigns action A probability {n}/10, behaviour assigns 0.2. Find its importance ratio.", n/2, "Put target above behaviour.", f"Divide {n}/10 by 0.2."),
            (f"Next Q values are {4*n} and 2. Policy probabilities are 0.25 and 0.75. Find expected Sarsa target with reward one and discount 0.5.", 1.75+n/2, "Average first.", f"Add one to half of {n+1.5}."),
            (f"A terminal move pays {n}. Q-learning starts at 12 and uses step 0.25. New estimate?", 9+n/4, "No action follows.", f"Keep nine and add {n}/4."),
            (f"Weighted importance sampling uses returns {2*n} and 4 with weights 3 and 1. Find the estimate.", 1.5*n+1, "Normalise weights.", f"Divide {6*n+4} by four."),
            (f"A greedy target has two next values 1 and an unknown. Reward is 3, discount 0.5 and target {n+4}. Find the unknown.", 2*(n+1), "Recover the maximum.", f"Twice {n+1} exceeds one and must be the unknown."),
            (f"Target always takes A. Behaviour takes A independently with probability 0.5 for {n} steps. Find the all-A trajectory importance weight.", 2**n, "Multiply conditional ratios.", f"Use a factor two for {n} steps."),
        )
    if key == "multistep-returns":
        return (
            (f"A five-step target terminates after rewards 2 and {2*n}. Discount is 0.5. Find the target.", n+2, "Stop at termination.", f"Add two to half of {2*n}."),
            (f"A continuing three-step target uses successor estimate {8*n}. At discount 0.5 find the bootstrap contribution alone.", n, "Count discounts.", f"Divide {8*n} by eight."),
            (f"Two signed TD errors with fixed estimates are {n} and −2. At discount 0.5 find the two-step target minus starting estimate.", n-1, "Telescope discounted errors.", f"Add half of −2 to {n}."),
            (f"Only a terminal reward of {2**(n+1)} is nonzero. Its present value is 2 at discount 0.5. How many times was it discounted?", n, "Count halvings.", f"Halve {2**(n+1)} exactly {n} times."),
            (f"A convex blend of one-step target 2 and two-step target 12 gives {n+2}. What weight was put on the two-step target?", n/10, "Compare distance along the interval.", f"Divide the rise of {n} by ten."),
            (f"Rewards are one each for {n} steps before termination. Discount is one. How much does a full return exceed the one-step target with zero continuation estimate?", n-1, "Count payments beyond the first.", f"Subtract one from {n}."),
        )
    if key == "shared-features":
        return (
            (f"Binary features activate indices 1 and 3 of weights ({n},5,−2) indexed from one. Find linear prediction without bias.", n-2, "Ignore inactive entries.", f"Sum {n} and −2."),
            (f"For a scalar linear predictor with fixed targets, errors (target minus estimate) are 2 and −1 for scalar features {n} and 3. Find gradient of summed half squared errors.", 3-2*n, "Reverse residual signs.", f"Add −2 × {n} and three."),
            (f"A linear model’s weight update (2,−1) acts on features ({n},1). Find signed prediction change.", 2*n-1, "Use linearity.", f"The dot product is twice {n} minus one."),
            (f"In a linear model training feature (1,{n}) updates weights along itself. Which second coordinate paired with first {2*n*n} makes a probe insensitive?", -2*n, "Require perpendicularity.", f"Divide −{2*n*n} by {n}."),
            (f"A no-bias linear fit predicts 4 on (1,1) and {n+6} on (1,2). Find the second weight.", n+2, "Eliminate the common contribution.", f"Subtract four from {n+6}."),
            (f"Features are tripled. What must old step size {9*n} become to keep the same linear prediction change for a fixed residual under half squared loss?", n, "Both gradient and readout scale.", f"Divide {9*n} by nine."),
        )
    if key == "eligibility-traces":
        return (
            (f"Trace starts at zero. Visit the same state {n+1} times with unit retention. Find accumulating trace minus replacing trace.", n, "Replacement resets to one.", f"Subtract one from {n+1}."),
            (f"Trace starts at {4*n}. Discount and lambda are each 0.5. After two inactive steps what remains?", n/4, "Multiply retention factors.", f"Apply one quarter twice to {4*n}."),
            (f"Vector trace is (2,{n}). Error is −2 and rate 0.5. Find change in sum of weights.", -2-n, "Apply common scale.", f"Negate the trace sum {n+2}."),
            (f"In one step without new input a trace falls from 20 to {n}. Discount is 0.5. Find lambda.", n/10, "Divide retention by discount.", f"Double {n}/20."),
            (f"A unit trace halves each step. After how many steps without input does it first reach 1/{2**n}?", n, "Match powers of two.", f"The denominator doubles {n} times."),
            (f"At rate 0.25 a trace of 2 produces weight increment {n}. Recover signed TD error.", 2*n, "Undo rate and eligibility.", f"Divide {n} by 0.5."),
        )
    if key == "model-replay":
        return (
            (f"A FIFO buffer holds ten items. Insert transitions 1 through {n+10} in order. Which index is now oldest?", n+1, "Evict excess items.", f"Remove the first {n}."),
            (f"Draw uniformly twice with replacement from ten records, {n} rare. Probability of at least one rare draw?", (100-(10-n)**2)/100, "Complement two misses.", f"Subtract ({10-n}/10)² from one."),
            (f"Each real step triggers {n+1} batches of four. How many replay samples over five real steps?", 20*(n+1), "Count repeats.", f"Multiply five by {n+1} by four."),
            (f"Planning blends real mean 2 with model mean 12. Find model weight if the convex blend is {n+2}.", n/10, "Compare gaps.", f"Divide {n} by ten."),
            (f"A model predicts equal chances of reward 2 and {2*n+4}. Find reward variance.", (n+1)**2, "Centre outcomes.", f"Each deviation has magnitude {n+1}. Square it."),
            (f"Replay a fixed terminal reward {4*n} twice from estimate zero with rate 0.5. New estimate?", 3*n, "Update each replay.", f"First reach {2*n}, then average with {4*n}."),
        )
    if key == "replay-targets":
        return (
            (f"Online next values (3,1) and frozen values ({2*n},20) disagree on the best action. At discount 0.5 and reward 2 find the Double DQN target.", n+2, "Select online and evaluate frozen.", f"The first action wins online. Add half of {2*n} to two."),
            (f"A batch has one terminal reward {n} and a continuing reward 2 with frozen next maximum 6. Find mean DQN target at discount 0.5.", (n+5)/2, "Mask terminal continuation.", f"Average {n} and five."),
            (f"Frozen parameter 2 moves a quarter of the way towards online parameter {4*n+2}. Find its new value.", n+2, "Use parameter difference.", f"Add a quarter of {4*n} to two."),
            (f"A stored move pays 1. Frozen next maximum is 10. Standard continuing DQN target is {n+1}. Recover discount.", n/10, "Remove reward.", f"Divide {n} by ten."),
            (f"A target network synchronises every ten updates. Starting synchronised, how many updates remain until the next sync after {10*n+n+1} updates?", 9-n, "Find the remainder.", f"The last sync was after {10*n} updates. Subtract the {n+1} updates since then from ten."),
            (f"Two frozen targets 2 and {2*n+4} share the same scalar prediction. What prediction minimises their summed squared errors?", n+3, "Balance residuals.", f"Average 2 and {2*n+4}."),
        )
    raise KeyError(key)
