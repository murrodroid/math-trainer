"""Original short decisions with optional calculations on the same data.

Key, revision and turn reconstruct a saved problem. Bump the revision
when editing a generator. These cases are separate from the delayed bank.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    title: str
    reference: str
    scenario: str
    decision: str
    feedback: str
    calculation: str
    label: str
    target: int
    solution: tuple[str, ...]
    revision: int = 1


def water(turn):
    a = 12 + 3 * turn % 11
    b = a + 5
    s, t = (2, 1) if turn % 2 else (1, 2)
    w = t**2 / 5
    estimate = a + s**2
    better = "second" if s > t else "first"
    return Case(
        "Two sensors, one reading", "metric-fit",
        f"Two sensors measure the same water level. One reads {a} cm and the other {b} cm. "
        f"Their errors are independent and unbiased, with standard deviations of {s} cm and {t} cm respectively. "
        "You want a fixed linear combination that is unbiased at every water level and has the smallest variance.",
        "A colleague suggests splitting the weight equally. Would you?",
        f"Favour the {better} sensor. Equal weights preserve the mean but give too much influence to the noisier "
        "reading. Require weights to sum to one, then minimise the variance. Independence removes the covariance term.",
        "Derive both weights, the reported level and its variance. Compare with equal weights. "
        "What could invalidate your recommendation?",
        "Water level in cm", estimate,
        (
            "Let the first weight be $w$. The second must be $1-w$ to preserve the mean. "
            "The variance in square centimetres is the sum of the variances of the weighted readings.",
            f"$V(w)={s**2}w^2+{t**2}(1-w)^2$. Completing the square gives "
            f"$V(w)=5(w-{w})^2+0.8$. Equivalently, set the derivative to zero and check positive curvature.",
            f"Use weights ${w}$ and ${1-w:.1f}$. The level is ${w}({a})+{1-w:.1f}({b})$ or {estimate} cm. "
            "The variance is 0.8 cm², compared with $5/4=1.25$ cm² for equal weights.",
            "Check paired measurements against a reference level. A common error could introduce a covariance term. "
            "A constant sensor bias could also break the guarantee that the reported level is unbiased.",
        ),
    )


def inspection(turn):
    a, b = 8 + turn % 2, 3 + turn % 4
    accuracy = 5 * (a + b)
    return Case(
        "A detector for two sites", "validation-design",
        "A fixed image classifier was trained at other sites. For a new job, one of two sites is chosen "
        "with equal probability, then one image is sampled at random there. On representative test images "
        f"it classified {a} of 10 correctly at the first site and {9*b} of 90 at the second.",
        "Does the accuracy across all 100 images fairly estimate performance for one new job?",
        "Estimate success at each site first, then weight by the chance of visiting it. "
        "Pooling would give the larger test set nine times as much influence, although jobs visit both sites equally often.",
        "Estimate the probability of a correct prediction as a percentage. Compare with pooling the images. "
        "What change to the job mix would justify pooling?",
        "Estimated accuracy in percent", accuracy,
        (
            f"The site accuracies are ${a}/10={a/10}$ and ${9*b}/90={b/10}$. "
            "The appropriate weights come from the job distribution.",
            f"The estimate is $({a/10}+{b/10})/2={accuracy/100}$ or {accuracy}%. Equivalently, "
            "imagine an equal number of jobs at each site and add the expected counts of correct predictions.",
            f"Pooling gives $({a}+{9*b})/100$ or {a+9*b}%. That is appropriate if 10% of jobs go to the first "
            "site and 90% to the second, assuming the same within-site distributions.",
            "Before deploying, compare the actual site mix with the planned mix. Ten examples give a particularly "
            "uncertain estimate at the first site. Test more images there before relying on a small performance gap.",
        ),
    )


def cart(turn):
    h = .5 if turn % 2 else .75
    error = 16 + 8 * (turn % 4)
    rate = 1 - 3 * h
    final = int(rate**2 * error)
    trend = "shrinks" if abs(rate) < 1 else "grows"
    action = "Keep this timing for the stated objective." if abs(rate) < 1 else "Reduce the interval below two thirds of a second."
    return Case(
        "A cart that crosses its mark", "sampled-feedback",
        "A cart starts to the right of a target. Every time the controller samples its signed position error "
        "$e$ in metres, it sets the velocity to $-3e$ metres per second and holds it until the next sample. "
        f"The initial error is {error} m. Samples are {h} s apart and the velocity changes instantly.",
        "Does pointing towards the target at every update guarantee a smaller distance at the next sample "
        "for every choice of sampling interval?",
        "No. During a long hold the cart can cross the target and travel farther away on the other side. "
        "Compare the magnitude of the next error with the current one. A sign change alone does not establish growth.",
        "Find the signed error after two intervals and the range of sample intervals for which every nonzero "
        "error shrinks in magnitude. Should this controller keep its present timing?",
        "Error after two intervals in m", final,
        (
            "Over an interval of $h$ seconds the displacement is velocity times duration. "
            "The new error is $e-3he=(1-3h)e$.",
            f"Here the multiplier is ${rate}$. After the first interval the error is ${rate*error:g}$ m, "
            f"then ${final}$ m. Direct integration of the constant velocity on each interval gives the same values.",
            "Strict shrinkage requires $|1-3h|<1$, hence $0<h<2/3$. At the upper limit the sign flips "
            "while the distance stays constant.",
            f"At {h} s the distance {trend}. {action} Recheck the model if the cart needs time to change velocity.",
        ),
    )


def recording(turn):
    lo = 14 + (3 * turn) % 10
    hi = 50 - lo
    rate = 4 * hi + 1
    return Case(
        "A smaller recording", "filter-before-decimating",
        f"A microphone records a pure cosine tone of either {lo} Hz or {hi} Hz at 100 samples per second. "
        "Both candidates have amplitude one and start at their maximum. An export keeps every second sample, "
        "beginning with the first. There is no noise or filtering.",
        "Can a longer export settle which tone played? Explain what you would compare.",
        "No. Compare the phases at the retained instants. The frequencies sum to the exported sample rate, "
        "so one tone accumulates the opposite phase of the other up to complete turns. A cosine cannot distinguish them.",
        "Prove your claim at every retained instant. Still keeping alternate samples, find the smallest integer "
        "recording rate for which the exported rate is strictly greater than twice the higher frequency.",
        "Recording rate in samples/s", rate,
        (
            f"Retained samples occur at $n/50$ seconds. The higher tone has frequency ${hi}=50-{lo}$ Hz.",
            rf"Its samples are $\cos(2\pi n-2\pi {lo}n/50)$. Periodicity and evenness give "
            rf"$\cos(2\pi {lo}n/50)$, matching the lower tone for every integer $n$.",
            f"With a source rate $R$, require $R/2>2({hi})$, so $R>{4*hi}$. The least integer rate is "
            f"{rate} samples per second. Its exported rate is {rate/2} samples per second.",
            "This is a sufficient sampling rule for the whole band. Some lower rates would also separate just "
            "these two candidates. A filter that removes the higher tone would lose information we want to keep.",
        ),
    )


def routes(turn):
    trips = 3 + turn % 4
    count = 2**trips - 2
    return Case(
        "A robot’s missing log", "graph-walks",
        "At a junction a robot chooses either the left or the right bay, visits it and returns directly. "
        f"It made exactly {trips} trips. Both bays were visited at least once. The log recorded the ordered "
        "sequence of bay choices, including repetitions.",
        "A search program merges paths whenever the robot returns to the junction, keeping one path. "
        "Will this count all possible logs?",
        "No. The robot can arrive at the junction after different histories. A merged state needs the number "
        "of histories reaching it and, for the visit requirement, which bays have been visited so far.",
        "Count the possible logs. Then suppose the robot was forbidden to choose the same bay on consecutive trips. "
        "How many logs would remain?",
        "Log count with repeats allowed", count,
        (
            f"Each trip has two choices. Without the visit requirement there are $2^{{{trips}}}={2**trips}$ logs.",
            f"Exclude the all-left and all-right logs, leaving {count}. Alternatively, track counts by visited "
            "set and add the incoming counts whenever paths merge.",
            "With consecutive repeats forbidden, the first choice fixes the rest. Both alternating logs visit both "
            "bays, so exactly two remain. Check this by writing down the two possible starts and extending them.",
        ),
    )


def allocation(turn):
    total = 16 + 4 * (turn % 5)
    a, b = (3, 1) if turn % 2 else (1, 3)
    x = b * total // 4
    cost = 3 * total**2 // 4
    direction = "second" if a > b else "first"
    return Case(
        "Sharing a pumping load", "constraints",
        f"Two pumps must move a total of {total} cubic metres in an hour. They can share the load continuously. "
        f"For nonnegative volumes $x$ and $y$, their energy costs in kWh are ${a}x^2$ and ${b}y^2$. "
        "Both pumps have enough capacity to take the whole load.",
        "Is an equal split best for energy use? Describe a small change that would test the proposal.",
        f"Move a little volume to the {direction} pump. At an equal split it has the lower marginal cost. "
        "The energy saved on the other pump initially exceeds the cost of the extra work.",
        "Derive the energy-minimising split, compare its cost with an equal split and explain how a capacity limit "
        "on the preferred pump could change the decision.",
        "First pump volume in cubic metres", x,
        (
            f"Substitute $y={total}-x$. On $0\\le x\\le {total}$ the total cost is "
            f"$C(x)={a}x^2+{b}({total}-x)^2$.",
            f"Completing the square gives $C(x)=4(x-{x})^2+{cost}$. The unique minimum occurs at $x={x}$ "
            f"and $y={total-x}$. Equating marginal costs ${2*a}x={2*b}y$ gives the same interior solution.",
            f"The minimum is {cost} kWh. At equal loads of {total//2} cubic metres each the pumps would use "
            f"{total**2} kWh in total.",
            "Check actual capacity. If the preferred pump cannot take its optimal share, use it up to that limit "
            "and assign the remainder to the other pump. The feasible point closest to the minimum wins.",
        ),
    )


CASES = {make.__name__: make for make in (water, inspection, cart, recording, routes, allocation)}
