"""Calculations for supervised learning, evaluation, representations and sequence models."""

AUDIT = {
    "prediction-time": ("held-out absolute loss after median fit", "latest eligible training date"),
    "data-audit": ("mean after unit conversion", "mean after deleting a reading"),
    "array-axes": ("standardise with training moments", "covariance matrix size"),
    "distance-and-features": ("inverse-distance prediction", "distance after copying a coordinate"),
    "line-fit": ("intercept with centred inputs", "slope through the origin"),
    "likelihood-and-loss": ("Gaussian loss difference", "Bernoulli probability estimate"),
    "naive-bayes": ("posterior from independent indicators", "smoothed feature probability"),
    "softmax": ("stable probability from logits", "infer competing class count"),
    "tree-splits": ("Gini reduction", "count distinct partitions"),
    "decision-costs": ("risk threshold", "infer a miss cost at indifference"),
    "validation-design": ("site-balanced error", "inner training size"),
    "learning-curves": ("deployment-weighted error", "recover site share"),
    "paired-errors": ("standard error of paired differences", "error gap from disagreement counts"),
    "ranking-and-calibration": ("calibration gap", "binary Brier score"),
    "regularisation": ("infer ridge penalty", "optimal bias-variance shrinkage"),
    "ensembles-and-variance": ("variance of independent average", "majority error probability"),
    "pca": ("maximal projected variance", "fraction of discarded variance"),
    "cluster-starts": ("complete-link distance", "absolute-distance medoid"),
    "clusters-and-mixtures": ("density ratio for equal responsibilities", "mixture mean"),
    "mixture-update": ("updated component variance", "updated mixture share"),
    "density-and-alerts": ("uniform-kernel density", "normalise triangular kernel"),
    "network-output": ("piecewise derivative", "dense parameter count"),
    "shared-kernels": ("multiplication count", "infer input channels"),
    "stride-and-pooling": ("two-stage output size", "largest compatible input"),
    "sequence-counts": ("repeated-token frequency", "invert smoothed successor probability"),
    "word-representations": ("aggregate mean coordinates", "recover appended token"),
    "latent-semantics": ("best rank-one error", "recover singular value"),
    "relative-embeddings": ("difference of anchor cosines", "dot product from cosine"),
    "embedding-transfer": ("coverage improvement", "fallback error rate"),
    "attention-mask": ("masked probability", "recover missing value"),
    "attention-heads": ("output projection parameters", "recover key width"),
    "transformer-context": ("visible pair count", "earliest reachable input"),
}


def extra(key, n):
    if key == "prediction-time":
        return (
            (f"At noon tomorrow a delivery arrives. The forecast runs at {n} pm today. What is its horizon in hours?", 24-n, "Count from one noon to the next.", f"Remove the first {n} hours from a full day."),
            (f"Training targets are 2, 4 and {3*n+3}. Which constant minimises squared prediction loss?", n+3, "Balance signed residuals.", f"Setting their sum to zero gives the mean {3*n+9}/3."),
            (f"On future cases a baseline has mean squared loss 20 and a model has {20-2*n}. By what percentage does loss fall?", 10*n, "Use the baseline denominator.", f"Divide the drop {2*n} by 20 and multiply by 100."),
            (f"Forecasts run at hours 1 through 20. A feature first appears at hour {n+2}, before that forecast. How many forecasts can use it?", 19-n, "Include the release hour.", f"Exclude the first {n+1} forecasts from 20."),
            (f"A forecast issued at minute 60 uses the previous {n+2} complete five-minute blocks ending at 60. At what minute does its input start?", 50-5*n, "Work back by the entire window.", f"Subtract {5*(n+2)} from 60."),
            (f"An alarm must leave {n+4} minutes to intervene before minute 80. Processing takes three minutes. What is the latest minute to start processing?", 73-n, "Reserve both intervals.", f"Start by 80 − {n+4} − 3."),
        )
    if key == "data-audit":
        return (
            (f"Of 100 records, {2*n} lack age, 15 lack height and {n} lack both. How many are complete on both fields?", 85-n, "Count the union of missing sets.", f"Remove {2*n} + 15 and restore the {n} double removals."),
            (f"An export has 80 rows. Exactly {n} IDs appear three times each. Every other ID appears once. How many distinct IDs?", 80-2*n, "Keep one per repeated ID.", f"Discard two extra copies per group, {2*n} total."),
            (f"Values are 0, {n}, 10 and a missing entry. Replace the missing entry with the observed median. What is the resulting mean?", (10+2*n)/4, "Sort before filling.", f"The median {n} occurs twice after filling. Divide {10+2*n} by four."),
            (f"Twenty readings average 10. One was entered as 30 instead of {n}. What is the corrected mean?", (170+n)/20, "Repair the total without dropping a row.", f"The corrected total is 200 − 30 + {n}, still across 20 rows."),
            (f"Of 20 invited people, three responded yes and {n} no. What is the largest possible yes fraction among all invitees?", (20-n)/20, "Bound the missing outcomes.", f"Treat all missing replies as yes. Only {n} are definite no, leaving {20-n} of 20."),
            (f"Using the upper fence Q3 + 1.5 IQR, a report flags values above {20+5*n}. Q1 is 20. Recover Q3.", 20+2*n, "Express Q3 as Q1 plus the spread.", f"The fence exceeds Q1 by 2.5 IQR. Divide {5*n} by 2.5 then add 20."),
        )
    if key == "array-axes":
        return (
            (f"An array has shape ({n+2}, 4, 3) for samples, time and channels. Average over time. How many scalars remain?", 3*(n+2), "Remove the reduced axis.", f"Each of {n+2} samples retains three channels."),
            (f"A column of shape ({n+1},1) is added to a row of shape (1,5) by broadcasting. How many output entries?", 5*(n+1), "Expand singleton axes.", f"All pairs combine in {n+1} rows of five."),
            (f"A row-major array has {n+2} columns. In zero-based indexing what is the flat index of row 3, column 2, given at least four rows?", 3*(n+2)+2, "Skip three whole rows.", f"Each row takes {n+2} entries, then move two more."),
            (f"A matrix of 20 samples by d features multiplies a d by 4 weight matrix with {4*n} entries. What is the sample matrix entry count?", 20*n, "Recover the shared dimension.", f"Divide {4*n} by four to find d, then multiply by 20."),
            (f"A column is centred over all rows. Its first three centred entries are 2, −1 and {n}. Find its fourth and last entry.", -1-n, "Sum the column.", f"The last entry cancels the partial sum {1+n}."),
            (f"An array holds {24*n} scalars shaped as batches by 3 channels by 4 times. How many batches?", 2*n, "Reshaping preserves size.", f"Each batch contains 12 entries. Divide {24*n} by 12."),
        )
    if key == "distance-and-features":
        return (
            (f"From (1,2) to ({n+1},−2), what is the Manhattan distance?", n+4, "Add absolute differences.", f"The displacements have lengths {n} and 4."),
            (f"Feature gaps are {2*n} and 6. Training standard deviations are 2 and 3. What is the squared Euclidean distance after standardisation?", n*n+4, "Rescale each gap first.", f"The scaled gaps are {n} and 2. Add their squares."),
            (f"A polynomial expansion keeps all linear terms and products of two distinct features from {n+1} inputs. No squares or bias. How many terms?", (n+1)*(n+2)//2, "Use unordered pairs.", f"Add {n+1} linear terms to {(n+1)*n//2} pairs."),
            (f"On a line, prototypes at 2 and {2*n+2} are equally far from a query. Where is the query?", n+2, "Use the perpendicular bisector in one dimension.", f"The midpoint is {2*n+4}/2."),
            (f"Squared distance weights the first squared gap by w and the second by one. Gaps (2,1) give distance squared {4*n+1}. Find w.", n, "Remove the second contribution.", f"Subtract one then divide {4*n} by four."),
            (f"A binary query has {n+2} active coordinates. A candidate has five active and shares two. How many mismatched coordinates?", n+3, "Exclude shared ones from each support.", f"Only the query has {n}, only the candidate has three. Add these counts."),
        )
    if key == "line-fit":
        return (
            (f"At input 3 the line y = {n}x − 1 predicts a reading. The observation is 20. Find observation minus prediction.", 21-3*n, "Use the signed residual.", f"The fit gives {3*n-1}. Subtract it from 20."),
            (f"A regression with intercept has centred input sum of squares 10 and centred input-output cross sum {5*n}. What is the slope?", n/2, "Use the centred normal equation.", f"The cross sum equals ten times the slope. Divide {5*n} by ten."),
            (f"A fitted line with intercept has residual sum of squares {n} and total centred sum of squares 10. Find R².", (10-n)/10, "Remove the unexplained share.", f"Subtract {n}/10 from one."),
            (f"A fitted least-squares line with intercept has slope 2 and passes through the data centroid with mean response {2*n+5}. Its intercept is 5. Find the mean input.", n, "Use the centroid equation.", f"Remove five from {2*n+5} and halve the remainder."),
            (f"An unweighted least-squares line with intercept on three points has residuals {n}, −2 and one unknown. Find the last residual.", 2-n, "Use orthogonality to the constant column.", f"The residuals must sum to zero. Negate {n} − 2."),
            (f"A fitted predictor is y = {n+1}x + 4. Rewrite it using u = 2x + 6. What is the intercept in u?", 1-3*n, "Set u to zero.", f"At x = −3 the line gives 4 − 3 × {n+1}."),
        )
    if key == "likelihood-and-loss":
        return (
            (f"Independent observations each have model probability 0.01. For {n} observations find the negative base-ten log likelihood.", 2*n, "Logs turn products into sums.", f"Each contributes two to the loss. Add this over {n} observations."),
            (f"Independent zero-mean Gaussian errors observed at {n} and −{n} share unknown variance. Find its maximum likelihood estimate.", n*n, "The mean is known.", f"Average both squared errors, each {n*n}."),
            (f"For one positive label with predicted probability 1/{2**n}, find log loss in bits.", n, "Use a base-two logarithm.", f"Take log₂ of the reciprocal {2**n}."),
            (f"One independent Poisson sample has four counts 0, 1, 3 and c. The common maximum likelihood rate is {n+1}. Find c.", 4*n, "Recover total count from sample mean.", f"The total is {4*(n+1)}. Subtract four."),
            (f"A Laplace error model with scale b gives likelihood ratio exp({n}) favouring a perfect fit over absolute error {n*n+2*n}. Find b.", n+2, "Take natural logs.", f"The log ratio is error divided by scale. Divide {n*n+2*n} by {n}."),
            (f"Ten independent Bernoulli predictions all use probability 0.9. The derivative of summed natural-log loss with respect to the shared logit is {n}. How many labels are positive?", 9-n, "Sum probability minus label.", f"The derivative equals nine minus the positive count. Subtract {n} from nine."),
        )
    if key == "naive-bayes":
        return (
            (f"Given a class, independent indicators have activation chances 0.{n} and 0.5. Find the probability both are absent.", (10-n)/20, "Use complements.", f"Multiply the absence chances {(10-n)/10} and 0.5."),
            (f"Prior odds A:B are 2. Two conditionally independent features give likelihood ratios {n} and 3 in favour of A. Find posterior odds A:B.", 6*n, "Multiply independent evidence factors.", f"Multiply 2 by {n} and 3."),
            (f"In a multinomial word model a word contributes log likelihood ratio −2 per occurrence. Initial log odds are 5. Find final log odds after {n} occurrences alone.", 5-2*n, "Repeated tokens repeat their contributions.", f"Subtract {2*n} from five."),
            (f"Three binary features supply identical likelihood ratios of {n+1} favouring A. If only one carries independent information and the others are exact copies, by what factor does multiplying all three inflate the correct odds?", (n+1)**2, "Cancel one valid factor.", f"The duplicate pair contributes two extra factors of {n+1}."),
            (f"A vocabulary has {n+2} words. After add-one smoothing a previously unseen word has probability 1/30 in class C. How many token occurrences came from C?", 28-n, "Undo the denominator adjustment.", f"Subtract {n+2} pseudo-counts from 30."),
            (f"A class-conditional Bernoulli model has three classes, {3*n+2} free probabilities including two for class priors, and no tying. How many binary features?", n, "Each feature needs one probability per class.", f"Subtract two and divide {3*n} by three."),
        )
    if key == "softmax":
        return (
            (f"A labelled class has softmax probability {n}/10. Find the derivative of negative natural log probability with respect to its own logit.", (n-10)/10, "Subtract the one-hot target.", f"The normaliser contributes {n}/10 and the target contributes −1."),
            (f"Softmax odds A:B are {n+1}. Divide both logits by temperature 0.5. Find the new odds.", (n+1)**2, "Track the logit difference.", f"The log odds double, squaring {n+1}."),
            (f"A softmax assigns mass {n}/10 to a class paying 5 and all remaining mass to classes paying −5. Find expected payoff.", n-5, "Start with the low payout.", f"Add ten times {n}/10 to −5."),
            (f"Two softmax classes have probability ratio exp({n+2}) favouring A. If B has logit 4, find A’s logit.", n+6, "Take logs of the ratio.", f"Add the gap {n+2} to four."),
            (f"Two logit gradients in a three-class cross-entropy loss are {n}/10 and 0.1. Find the last gradient.", -(n+1)/10, "A shared shift changes no probabilities.", f"The gradients sum to zero. Negate {n}/10 + 0.1."),
            (f"After removing one class, another class with original probability {n}/20 now has probability 0.5 with remaining logits unchanged. What original mass was removed?", (10-n)/10, "Recover the retained mass.", f"The remaining mass was twice {n}/20. Subtract it from one."),
        )
    if key == "tree-splits":
        return (
            (f"A regression leaf holds values 1, 3 and {3*n+2}. What constant minimises summed squared error?", n+2, "Balance residuals.", f"Average the three values with sum {3*n+6}."),
            (f"A split sends five values of zero left and five values of {n} right. What reduction in total squared error follows from fitting leaf means?", 2.5*n*n, "The children are pure.", f"All ten parent residuals have magnitude {n}/2 and child errors vanish."),
            (f"A binary classification leaf has {n} positives and ten negatives. Each positive has weight three and each negative weight one. What weighted error does predicting negative incur in total?", 3*n, "Count only misclassified weight.", f"Each of {n} positives contributes three."),
            (f"A binary tree has {n+2} internal nodes each with two children. How many leaves?", n+3, "Each split replaces one leaf with two.", f"Start at one and add {n+2}."),
            (f"At a node with {2*n+5} distinct ordered inputs, how many threshold partitions leave at least three cases per child?", 2*n, "Count legal left child sizes.", f"Sizes run from 3 to {2*n+2} inclusive."),
            (f"Replacing one leaf with a subtree of four leaves reduces training loss by {3*n}. What per-leaf penalty makes the penalised totals tie?", n, "Count the net extra leaves.", f"Three extra penalties must offset the gain of {3*n}. Divide by three."),
        )
    if key == "decision-costs":
        return (
            (f"A detector makes {n} false alarms costing three each and two misses costing five each. Correct decisions are free. What is total loss?", 3*n+10, "Sum losses over mistakes.", f"Add {3*n} for alarms to ten for misses."),
            (f"At event probability {n}/10, intervention costs 4 and always prevents damage of 20. What is expected saving relative to doing nothing?", 2*n-4, "Subtract the fixed intervention cost.", f"Expected damage avoided is {2*n}. Subtract four."),
            (f"At event probability {n}/10, predicting positive costs 7 when wrong and predicting negative costs 5 when wrong. Correct predictions are free. What is the lowest expected cost?", min(5*n,7*(10-n))/10, "Compare both conditional risks.", f"Positive costs 7 × {10-n}/10 and negative costs 5 × {n}/10. Choose the smaller risk."),
            (f"A perfect test reveals the outcome before action. With no test the optimal expected cost is {n+4}. Even correct action costs two. What maximum test fee still breaks even?", n+2, "Subtract risk that information cannot remove.", f"Remove two from {n+4}."),
            (f"An event occurs with probability 0.25. Acting costs {4*n} only on non-events. Inaction costs 100 only on events. A review costs two and avoids either error. Find the saving from review over the cheaper immediate choice.", 3*n-2, "Compare both immediate risks first.", f"The risks are {3*n} and 25. Review saves the smaller risk minus two."),
            (f"On 100 cases, detector A avoids {2*n} more misses but adds four false alarms compared with B. Each miss costs six. Which false-alarm cost gives equal total loss?", 3*n, "Balance extra costs and savings.", f"Split {12*n} saved units across four extra alarms."),
        )
    if key == "validation-design":
        return (
            (f"With five outer folds and three inner folds, compare {n+1} settings in every inner split. Count model fits including one refit per outer fold but no final model.", 5*(3*(n+1)+1), "Count work per outer fold.", f"Each of five folds needs {3*(n+1)} candidate fits and one refit."),
            (f"Ten subjects provide {n+1} rows each. Three whole subjects are reserved for testing. How many training rows?", 7*(n+1), "Keep subject groups intact.", f"Seven subjects remain with {n+1} rows each."),
            (f"Rolling validation uses blocks of five on {5*n+12} ordered records. Training starts with 12 records and expands by five each split. How many complete successive test blocks fit?", n, "Remove the initial prefix.", f"Divide the {5*n} remaining records by five."),
            (f"Two folds contain 10 and 30 predictions. The smaller has two errors. The pooled error fraction is {n+2}/40. How many errors in the larger fold?", n, "Recover total errors first.", f"Subtract two from {n+2}."),
            (f"Three folds must each have four positive cases. Currently {n+3} positives are available. How many more are required?", 9-n, "Count the total quota.", f"Subtract {n+3} from twelve."),
            (f"On a validation set of 40 predictions, a selected model makes two errors. Its independent test error is {n+1}/20. How much higher is test error in percentage points?", 5*n, "Compare rates on a common denominator.", f"Validation error is 5%. Subtract this from {5*(n+1)}%."),
        )
    if key == "learning-curves":
        return (
            (f"Training error is 4% and validation error {n+5}%. What is validation minus training error in percentage points?", n+1, "Use a difference of rates.", f"Subtract four from {n+5}."),
            (f"Validation loss goes from {2*n+4} to 4 after adding 200 samples. How much does loss fall per 100 added samples on average?", n, "Count hundred-sample increments.", f"Divide the drop {2*n} by two increments."),
            (f"After epoch {n+1} achieves a new best validation loss, loss worsens every epoch. Stop after three consecutive failures. At which epoch do you stop?", n+4, "Count failures after the best epoch.", f"Add three to {n+1}."),
            (f"Expected error follows 0.1 + 1/√N. How many training examples make the excess over the floor exactly 1/{n+1}?", (n+1)**2, "Remove the floor.", f"√N must equal {n+1}. Square it."),
            (f"At a checkpoint, four equally weighted runs average loss {n+3}. Three sum to {3*n+8}. Find the fourth.", n+4, "Undo averaging across runs.", f"Subtract {3*n+8} from the total {4*n+12}."),
            (f"At epoch 1 validation loss is {2*n+6}. It drops by two per epoch until reaching four. What is the first epoch with loss four?", n+2, "Count changes from the first measurement.", f"The drop {2*n+2} takes {n+1} steps after epoch one."),
        )
    if key == "paired-errors":
        return (
            (f"On paired runs, loss variances are 9 and 16 and covariance {n}. What is the variance of the difference?", 25-2*n, "Expand the centred square.", f"Subtract twice {n} from 9 + 16."),
            (f"Of 40 paired cases A fails on 12 and B on 10. Both fail on {n}. How many cases have exactly one failure?", 22-2*n, "Remove shared failures from each margin.", f"Subtract {2*n} from 22."),
            (f"Paired loss differences on four sites are −1, {n}, 2 and 0. A bootstrap replicate selects the second site twice and third twice. Find its mean.", (n+2)/2, "Respect repeated selections.", f"The two selected values have equal weights. Average {n} and 2."),
            (f"A symmetric interval for mean paired loss difference has endpoints −2 and {2*n}. Recover its centre.", n-1, "Use equal distances to both endpoints.", f"Halve the sum {2*n-2}."),
            (f"The standard deviation of independent paired differences is {n}. How many pairs give a standard error of 0.5 for the mean?", 4*n*n, "Solve the square-root scaling law.", f"The square root of the count must be {2*n}."),
            (f"A wins on {n} paired trials and B wins on {10-n}. There are five ties. What fraction of non-ties does A win?", n/10, "Exclude tied outcomes.", f"Divide {n} wins by ten decisive trials."),
        )
    if key == "ranking-and-calibration":
        return (
            (f"One positive scores above {n} of ten negatives and below all others. Find ROC AUC.", n/10, "Count correctly ordered pairs.", f"The positive wins {n} of ten comparisons."),
            (f"The first ten ranked cases contain {n} positives out of twenty positives overall. Find recall at ten.", n/20, "Use all actual positives as denominator.", f"Divide {n} hits by twenty positives."),
            (f"Calibration bins contain 20 and 80 cases with absolute forecast gaps {n}/10 and 0.1. Find the sample-weighted mean absolute gap.", (n+4)/50, "Weight each gap by bin share.", f"Add 0.2 × {n}/10 and 0.08."),
            (f"A threshold predicts positive on 20 cases with precision {n}/10. How many predicted positives are false?", 20-2*n, "Find the true positives first.", f"Remove {2*n} true positives from twenty."),
            (f"An empirically perfectly calibrated bin has 100 cases all scored {n}/10. Ten positives leave the bin. How many positives remain?", 10*n-10, "Use exact empirical calibration.", f"The initial event count is {10*n}. Subtract ten."),
            (f"Of 40 negative cases, {n+2} score above a threshold and three tie it. If ties count as positive, find the specificity.", (35-n)/40, "Count actual negatives predicted negative.", f"Exclude {n+5} false positives and divide the rest by forty."),
        )
    if key == "regularisation":
        return (
            (f"At weights ({n},−2) find the penalty 0.5 times the squared Euclidean norm.", (n*n+4)/2, "Square before summing.", f"Halve {n*n} + 4."),
            (f"An estimate has bias {n} and variance 3. Find its mean squared estimation error.", n*n+3, "Separate random fluctuation and bias.", f"Add variance three to squared bias {n*n}."),
            (f"Minimise half the squared distance to {n+2} plus twice the absolute value of a scalar weight. Find the weight.", n, "Use the positive branch and check its sign.", f"The stationary point is {n+2} − 2, positive and globally optimal by convexity."),
            (f"Summed data loss plus {10*n} times a penalty is changed to mean loss over ten samples. Which penalty multiplier preserves the optimum?", n, "Scale both objective terms together.", f"Divide {10*n} by ten."),
            (f"Ridge fit A has loss 2 and squared norm 5. B has loss {3*n+2} and squared norm 2. What multiplier on squared norm ties them?", n, "Balance loss and penalty gaps.", f"B saves three squared-norm units against {3*n} more loss."),
            (f"One predictor column is multiplied by {n+1}. To preserve its effect the coefficient is divided by that factor. Which multiplier on the new squared coefficient preserves the old unit-weight penalty?", (n+1)**2, "Track the square of the scaling.", f"Undo the shrinkage by multiplying by {n+1}²."),
        )
    if key == "ensembles-and-variance":
        return (
            (f"Two forecast errors have variance 10 each and covariance {n}. Find the variance of their sum.", 20+2*n, "Include cross terms.", f"Add twice {n} to twenty."),
            (f"An ensemble weights predictions {2*n} and 4 by 0.25 and 0.75. What is its prediction?", n/2+3, "Use the weighted sum.", f"Add a quarter of {2*n} to three."),
            (f"Among 21 binary voters, {n+11} vote yes. How many yes voters must switch at minimum to reverse the majority?", n+1, "Leave at most ten yes votes.", f"Subtract ten from {n+11}."),
            (f"Independent errors each have variance {4*n}. How many equally weighted models are needed for average variance exactly two?", 2*n, "Variance shrinks inversely with count.", f"Divide {4*n} by two."),
            (f"Unbiased independent errors have variances {n} and {10-n}. Which weight on the first gives the lowest variance among weights summing to one?", (10-n)/10, "Differentiate the weighted variance.", f"The first weight is the opposite variance {10-n} divided by the sum ten."),
            (f"An equally weighted pair has bias 1. The first model has bias {n}. Find the second bias.", 2-n, "Bias combines linearly.", f"Both biases must sum to two. Subtract {n}."),
        )
    if key == "pca":
        return (
            (f"A sample ({5*n},4) has training mean (0,1). Find its score on the unit direction (0.6,0.8).", 3*n+2.4, "Centre before projecting.", f"The dot product is {3*n} + 0.8 × 3."),
            (f"Centred data have leading singular value {2*n} and five samples. Find the corresponding sample covariance eigenvalue with divisor four.", n*n, "Square before dividing.", f"Divide {4*n*n} by four."),
            (f"On the unit direction (0.8,0.6) a centred sample has score {5*n}. With mean (1,2), find its first coordinate after rank-one reconstruction.", 4*n+1, "Scale the direction then restore the mean.", f"Add one to 0.8 × {5*n}."),
            (f"The sum of all feature variances is {n+12}. Two principal variances are 10 and 2. There are exactly three components. Find the remaining variance.", n, "Trace is invariant under rotation.", f"Subtract twelve from {n+12}."),
            (f"All {10*n} feature variances are one and features are uncorrelated. How many PCs retain at least 90% of variance at minimum?", 9*n, "Every component carries equal variance.", f"Take nine tenths of {10*n}."),
            (f"Whitening divides a PC score by its positive standard deviation. The whitened value is 2 and the raw score is {2*n}. Find the original PC variance.", n*n, "Undo scaling then square.", f"The scale is {2*n}/2. Its square is {n*n}."),
        )
    if key == "cluster-starts":
        return (
            (f"On a line, groups (0,2) and ({n+3},{n+5}) merge under single linkage. Find the merge distance.", n+1, "Use the nearest cross pair.", f"Subtract two from {n+3}."),
            (f"Squared-distance clustering assigns 0, 3 and {3*n+3} to one centre. Where should the updated centre be?", n+2, "Use the centroid.", f"Divide their sum {3*n+6} by three."),
            (f"With one seed at zero and remaining candidates {n} and {2*n} on a line, find the sum of squared distances used to normalise the next k-means++ draw.", 5*n*n, "Square distances to the selected seed.", f"Add {n*n} and {4*n*n}."),
            (f"An agglomerative procedure starts with {n+4} singletons and merges one pair at a time. How many merges leave three groups?", n+1, "Each merge removes one group.", f"Subtract three from {n+4}."),
            (f"Two groups initially contain {n+1} and 2 points. Their average pairwise cross-distance is 4. What is the sum of all cross-distances?", 8*(n+1), "Each point pairs with every point across the split.", f"Multiply four by {2*(n+1)} pairs."),
            (f"A group of three has mean 2. One new point raises the mean to {n+2}. Where is the new point?", 4*n+2, "Recover both sums.", f"Subtract six from {4*n+8}."),
        )
    if key == "clusters-and-mixtures":
        return (
            (f"Two equally likely components have variance 1 each and means ±{n}. Find total variance.", n*n+1, "Combine within and between variation.", f"The overall mean is zero. Add {n*n} to one."),
            (f"Component densities are {n} and 2 at a point. Prior shares are 0.25 and 0.75. Find mixture density.", (n+6)/4, "Weight each density by its prior.", f"Add {n}/4 to 1.5."),
            (f"Points at ±{n} are currently assigned to a single centre at zero. What reduction in squared loss follows from giving each its own centre?", 2*n*n, "Compare errors before and after splitting.", f"Both errors of {n*n} disappear."),
            (f"Two mixture components have means 0 and 10. The mixture mean is {n}. Find the share of the second.", n/10, "Only the second component contributes.", f"Divide {n} by ten."),
            (f"What minimum number of hard assignments must change to turn cluster sizes {10+n} and {10-n} into two equal groups?", n, "Move points from the larger group.", f"The larger group exceeds ten by {n}."),
            (f"A point at {n+1} is equally distant from two distinct centres on a line. One is 1. Find the other.", 2*n+1, "Reflect around the midpoint.", f"Add the gap {n} to {n+1}."),
        )
    if key == "mixture-update":
        return (
            (f"Three frames assign weights 0.5, 0.3 and {n}/10 to a component. Find its effective sample count.", (8+n)/10, "Add fractional memberships.", f"The first two contribute 0.8. Add {n}/10."),
            (f"At a frame two components contribute {n} and {10-n} to the density including prior weights. Find the first responsibility.", n/10, "Normalise the contributions.", f"Divide {n} by their sum ten."),
            (f"For one Gaussian component, samples 0 and {4*n} have responsibilities 0.75 and 0.25. What is the updated mean?", n, "Use fractional counts.", f"The weights sum to one. The second sample contributes {4*n}/4."),
            (f"Two samples 0 and 10 have total responsibility one for a component. The updated mean is {n}. Recover the responsibility at zero.", (10-n)/10, "Find the other responsibility first.", f"The sample at ten carries {n}/10. Subtract this from one."),
            (f"A component has updated weight 0.25 and effective count {n}. How many observations were used in ordinary maximum-likelihood EM?", 4*n, "The share divides by sample count.", f"Divide {n} by 0.25."),
            (f"At a Gaussian mean update the weighted sum of squared deviations falls from {2*n+5} to 5. For fixed unit variance, how much does the expected complete log likelihood rise?", n, "Only the negative half squared term changes.", f"Halve the decrease of {2*n}."),
        )
    if key == "density-and-alerts":
        return (
            (f"A density is constant at {n}/10 on [0,1]. Find probability mass between 0.2 and 0.7.", n/20, "Integrate the height across the interval.", f"Multiply {n}/10 by 0.5."),
            (f"An alert triggers below density 0.1. Of 200 ordinary cases {n} score below and five exactly at that level. Find the false alert fraction.", n/200, "Exclude ties.", f"Only {n} of 200 meet the strict rule."),
            (f"A sensor density at a reading is {n} per metre. Express it per centimetre.", n/100, "Preserve mass under a unit change.", f"One centimetre spans 0.01 metres. Divide {n} by 100."),
            (f"A symmetric uniform kernel puts 0.5 of its mass in [−{n},{n}] around its centre zero. Find its full width.", 4*n, "Match interval and support lengths.", f"The interval spans {2*n}, half the full support."),
            (f"A histogram bin of width two has density {n}/20 and contains {4*n*n} observations. Find the total sample size.", 40*n, "Bin area is relative frequency.", f"Divide {4*n*n} by the area {n}/10."),
            (f"Alert if distance to the third nearest training sample exceeds 1.5 times a baseline distance b. Sorted distances are 1, 2, {3*n}, 30. What is the smallest b that avoids an alert?", 2*n, "Equality does not trigger.", f"The threshold must reach the third distance {3*n}. Divide by 1.5."),
        )
    if key == "network-output":
        return (
            (f"For input {n}, find max(0, x − 3) + 2x.", max(0,n-3)+2*n, "Evaluate both paths.", f"The rectified path contributes {max(0,n-3)}. Add {2*n}."),
            (f"A sigmoid unit has logit ln({n}/{10-n}). Find its activation.", n/10, "Exponentiating gives odds.", f"The odds are {n} to {10-n}. The positive share is {n}/10."),
            (f"A scalar weight w multiplies input 3. For half squared error the output minus target is {n}. Find the loss derivative in w.", 3*n, "Chain through multiplication.", f"Multiply residual {n} by the input three."),
            (f"A neuron has preactivation 2x + b. Its ReLU switches at x = {n}. Find b.", -2*n, "Set preactivation to zero.", f"The bias cancels {2*n}."),
            (f"Two affine layers implement h = ax + 1 and y = 4h − 2. Their combined slope is {4*n}. Find a.", n, "Slopes multiply.", f"Divide the combined slope {4*n} by four."),
            (f"A dropout mask keeps each of 20 hidden units independently with probability {n}/10. How many are active in expectation if each was nonzero?", 2*n, "Sum the survival probabilities.", f"Multiply twenty by {n}/10."),
        )
    if key == "shared-kernels":
        return (
            (f"A width-two cross-correlation with weights (2,−1) and bias 3 sees patch ({n},4). Find its output.", 2*n-1, "Use the given order.", f"Compute {2*n} − 4 + 3."),
            (f"A shared weight multiplies inputs 2 and {n} at two sites. Upstream derivatives are 3 and −1 respectively. Find the total weight gradient.", 6-n, "Accumulate both paths.", f"Add six and −{n}."),
            (f"A convolution has {n+1} groups. Each group sees two input channels and has three width-four output filters. Count all weights excluding biases.", 24*(n+1), "Count within one group first.", f"Each group uses 2 × 3 × 4 weights. Multiply by {n+1}."),
            (f"Three tied taps each equal w. A patch (2,1,1) gives response {4*n+3} with bias three. Find w.", n, "Factor out the common coefficient.", f"Remove three then divide by the patch sum four."),
            (f"A shared bias receives a total derivative {3*n+1} from three sites. Two site derivatives are 2 and −1. Find the third.", 3*n, "Every site contributes once.", f"Remove the known net derivative one from {3*n+1}."),
            (f"Two stride-one convolution layers have effective receptive width {n+5}. The first has width three. With no dilation, find the second width.", n+3, "Adjacent windows overlap.", f"The first layer adds two to the second width. Subtract two from {n+5}."),
        )
    if key == "stride-and-pooling":
        return (
            (f"Two overlapping max pools cover the first two and last two entries of (1,5,2). Their upstream derivatives are {n} and −4. Find the gradient at the middle input.", n-4, "Find the winner of each pool.", f"The centre wins twice. Add {n} and −4."),
            (f"Mean pool (0, {n}, 3, 5) in a single window. What is the output?", (n+8)/4, "Weight entries equally.", f"The sum {n+8} is divided by four."),
            (f"Width-three windows start at zero with stride {n+3}. How many positions between successive windows go uncovered?", n, "Compare stride with width.", f"Subtract three from {n+3}."),
            (f"An input has length 20. A stride-one filter of width {2*n+1} must preserve length. Find symmetric padding per side.", n, "Replace the width lost at both boundaries.", f"Split {2*n} padded positions evenly."),
            (f"Five successive windows of width three begin at index zero and advance by a constant stride. The fifth ends at index {4*n+2} inclusive. What is the stride?", n, "Recover the final start index.", f"The last start is {4*n}. Divide by four intervals."),
            (f"A mean pool of width four and stride two takes two overlapping windows. Their outputs are 3 and {n+3}. The first two inputs sum to 5. Find the sum of the last two inputs.", 4*n+5, "Subtract the window totals to cancel their overlap.", f"The total rises by {4*n}. Add this to the outgoing sum five."),
        )
    if key == "sequence-counts":
        return (
            (f"Two separate logs have lengths {n+3} and 5. Count contiguous triples within logs without boundary markers.", n+4, "Lose two starts per log.", f"The first gives {n+1} and the second three triples."),
            (f"A binary Markov source starts at A. Each A is followed by A with probability 0.5. If the probability that the next {n} tokens are all A is 1/d, find d.", 2**n, "Multiply transition probabilities.", f"The probability is one half raised to {n}. Its denominator is {2**n}."),
            (f"A vocabulary has {n+1} symbols. How many different ordered pairs including repeats are possible?", (n+1)**2, "Choose each position separately.", f"There are {n+1} choices twice, so square the vocabulary size."),
            (f"A string has {n+3} contiguous windows of width four with stride one and no padding. How many tokens?", n+6, "The last start needs three later tokens.", f"Add three to {n+3}."),
            (f"One sequence contains {n+2} occurrences of A and ends in A. Without end markers, how many transitions have A as predecessor?", n+1, "The last occurrence has no successor.", f"Subtract one from {n+2}."),
            (f"A language model assigns four held-out tokens total negative log probability {4*n} bits by summing conditional losses. What is perplexity?", 2**n, "Exponentiate mean loss in bits.", f"The mean is {n} bits. Raise two to this power."),
        )
    if key == "word-representations":
        return (
            (f"A bag of words has {n} instances of A and {10-n} of B. A linear classifier uses weights 2 and −1 on raw counts. Find its score without bias.", 3*n-10, "Keep token multiplicity.", f"Subtract {10-n} from {2*n}."),
            (f"A document contains one copy each of {n+1} distinct words and a second copy of the first word. Find the squared Euclidean norm of the sum of their one-hot vectors.", n+4, "Group repeated words before squaring.", f"One entry equals two and {n} entries equal one. Add four to {n}."),
            (f"A trainable embedding table has 20 tokens and dimension {n+1}. How many scalar parameters?", 20*(n+1), "Each token owns a row.", f"Multiply 20 rows by {n+1} columns."),
            (f"Two document count vectors are ({n+1},1) and (1,1). How many individual token deletions from the first would make counts identical?", n, "Compare coordinates.", f"Only the first count differs, by {n}."),
            (f"A term occurs in 2 of {2**(n+1)} documents. What is its unsmoothed inverse document frequency using log base two?", n, "Take the log of total over document frequency.", f"The ratio is {2**n}, giving {n} bits."),
            (f"Two scalar embeddings are 0 and 10. A ten-token document has mean embedding {n}. How many tokens used code zero?", 10-n, "Recover the count of tens.", f"The sum {10*n} needs {n} tens, leaving {10-n} zero codes."),
        )
    if key == "latent-semantics":
        return (
            (f"A term vector ({5*n},5) projects onto unit semantic direction (0.8,0.6). Find the signed coordinate.", 4*n+3, "Use the inner product.", f"Add {4*n} and three."),
            (f"A rank-one term model has left entry 0.6, singular value {10*n} and right entry −0.5 for one pair. Reconstruct that matrix entry.", -3*n, "Multiply the three factors.", f"Multiply {10*n} by −0.3."),
            (f"A term matrix has {5*n} equal positive singular values and no others. How many directions must be retained at minimum to preserve 80% of its squared Frobenius norm?", 4*n, "Compare energy per direction.", f"All directions carry equal energy. Keep four fifths of {5*n}."),
            (f"Two-factor compression of a 100 by 50 matrix stores {150*n} numbers with singular values absorbed into one factor. Find the retained rank.", n, "Count one column and one row per direction.", f"Divide {150*n} by 150."),
            (f"Document coordinates are obtained by multiplying right singular vector entries by their singular values. A coordinate is {n} for singular value 10. Find the corresponding vector entry.", n/10, "Undo the scaling.", f"Divide {n} by ten."),
            (f"A term-document matrix has {n+5} columns and rank four. How many independent document combinations map to the zero term vector at most?", n+1, "Use rank plus nullity.", f"Subtract four from {n+5} columns."),
        )
    if key == "relative-embeddings":
        return (
            (f"A code ({n},2) receives common translation (3,1) along with anchor (0,0). Find the squared distance between translated points.", n*n+4, "The translation cancels.", f"Square and add {n} and two."),
            (f"An anchor map sends x to dot products with (1,1) and (1,−1). For x = ({n},3), find the product of those coordinates.", n*n-9, "Use the difference of squares.", f"Multiply ({n}+3) by ({n}−3)."),
            (f"An anchor system uses {n+2} independent references in dimension 12. What dimension remains invisible to all raw dot products?", 10-n, "Take the orthogonal complement.", f"Subtract the span dimension {n+2} from twelve."),
            (f"A vector has dot products {2*n+3} and 3 with anchors (1,1) and (1,−1). Find its first component.", n+3, "Add to cancel the second component.", f"Halve the sum {2*n+6}."),
            (f"On a line, x has squared distances to anchors 0 and 2 whose first minus second is {4*n}. Find x.", n+1, "Expand both squares.", f"The difference is 4x − 4, so add four to {4*n} and divide by four."),
            (f"An embedding and all anchors undergo the same positive scaling. A nonzero dot product grows by a factor of {(n+1)**2}. Find the scale.", n+1, "Each vector supplies one factor.", f"Take the positive square root of {(n+1)**2}."),
        )
    if key == "embedding-transfer":
        return (
            (f"A new domain has {n+2} known word types and five unseen types. One known word repeats ten times. How many distinct types require a lookup including missing types?", n+7, "Count types once each.", f"Add five to {n+2}. Repetitions add no type."),
            (f"Fine-tuning unfreezes {n} embedding rows of width 16 and a four-parameter readout. How many scalars can change?", 16*n+4, "Count trainable rows only.", f"Add four to {16*n} embedding entries."),
            (f"A transferred embedding uses an orthogonal alignment. Two source words differ by ({n},4). Find squared distance after alignment.", n*n+16, "Orthogonal maps preserve length.", f"Add {n*n} to sixteen."),
            (f"A dense bias-free projection has {8*n} weights mapping source embeddings to dimension eight. Infer source width.", n, "Each output uses a full source vector.", f"Divide {8*n} by eight."),
            (f"On 100 target examples an old model is wrong on 20. The transferred model repairs {n+2} of these and introduces two mistakes. Find its new error percentage.", 20-n, "Account for regressions as well as fixes.", f"Subtract {n+2} from twenty and add two."),
            (f"Every uncovered term splits into three fragments instead of one token. A 40-token input grows to {40+2*n} tokens. How many terms were split?", n, "Each replacement adds two positions.", f"Divide the increase {2*n} by two."),
        )
    if key == "attention-mask":
        return (
            (f"Equal logits accompany values ({2*n},4,100). The last key is hidden. Find the attended value.", n+2, "Average only visible values.", f"Halve {2*n} + 4."),
            (f"One real key and {n} padding keys have equal logits before masking. By what factor does the real attention weight increase when padding is excluded?", n+1, "Compare weight before and after.", f"Weight rises from 1/{n+1} to one. The ratio is {n+1}."),
            (f"A causal mask allows the current and earlier positions. In a length-{n+2} sequence, how many future keys does the second query exclude?", n, "Only two positions are available.", f"Remove two from {n+2}."),
            (f"After masking, two visible readings 0 and 10 yield attention output {n}. Recover the weight on zero.", (10-n)/10, "Solve the weighted sum then complement.", f"The ten gets {n}/10, leaving {(10-n)/10}."),
            (f"A mask discards keys carrying total softmax mass {n}/10. A remaining key has new weight 0.5. Find its original weight.", (10-n)/20, "Undo renormalisation.", f"Take half the available original mass {10-n}/10."),
            (f"A real key with value {3*n} competes with two zero-valued padding keys at equal scores. How much does properly masking the padding increase the output?", 2*n, "Compare the full and restricted means.", f"Subtract the diluted output {n} from {3*n}."),
        )
    if key == "attention-heads":
        return (
            (f"One head compares a query of width four with {n+2} keys. Count direct scalar multiplications for all raw dot products.", 4*(n+2), "Each key needs one dot product.", f"Multiply {n+2} comparisons by four."),
            (f"Head outputs ({n},2) and (1,3) are concatenated in that order. Apply projection row (2,1,−1,1). Find the scalar result.", 2*n+4, "Preserve head order.", f"Add {2*n}, two, minus one and three."),
            (f"A head attends to values 4 and 14 with second weight {n}/10. Another outputs 6. Find the first output minus the second.", n-2, "Start with the lower value.", f"The first returns 4 + {n}. Subtract six."),
            (f"An equal split of {4*n} channels allocates four per head. How many heads?", n, "Use concatenated width.", f"Divide {4*n} by four."),
            (f"Three heads store dense square self-attention score matrices requiring {12*n*n} bytes total at four bytes per score. How many tokens are in the sequence?", n, "Find the number of scores per head.", f"Divide by twelve to get {n*n} scores per head. Take the positive square root."),
            (f"Two scalar head outputs are 2 and 3. Their linear combination with coefficients 1 and w gives {3*n+2}. Find w.", n, "Remove the known contribution.", f"Subtract two and divide {3*n} by three."),
        )
    if key == "transformer-context":
        return (
            (f"A token vector ({n},1) receives positional offset (2,−1). What is the resulting squared norm?", (n+2)**2, "Add position before squaring.", f"The sum is ({n+2},0). Square its first coordinate."),
            (f"A next-token task uses {n+3} observed tokens with no external boundary tokens. How many input-target pairs arise by shifting one place?", n+2, "The final token has no observed successor.", f"Subtract one from {n+3}."),
            (f"Sequences of length 10 and {n} are padded to the longer length. How many padding positions must be excluded from a tokenwise loss?", 10-n, "Compare actual and padded lengths.", f"Only the shorter sequence needs 10 − {n} pads."),
            (f"Each layer can read itself and the two previous positions. All other operations are tokenwise. To connect tokens {2*n-1} positions apart by causal attention, how many layers are necessary at minimum?", n, "Round the distance divided by reach upward.", f"Each layer bridges two. Round {2*n-1}/2 up to {n}."),
            (f"Exactly {2*n} consecutive output positions each need a full history of three earlier tokens. How many consecutive input tokens suffice at minimum including the outputs’ own positions?", 2*n+3, "Only the first window needs an extra prefix.", f"Add a shared prefix of three to {2*n}."),
            (f"A context limit of 32 includes a four-token system prompt. Reserve {n} positions for generated tokens. How many user tokens can fit?", 28-n, "Subtract both reservations.", f"Remove four and {n} from 32."),
        )
    raise KeyError(key)
