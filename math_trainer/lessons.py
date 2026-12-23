"""Short worked examples and independent follow-up questions for Learn."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Lesson:
    principle: str
    example: tuple[str, ...]
    question: str
    choices: tuple[tuple[str, str], ...]
    correct: int


LESSONS: dict[str, Lesson] = {
    "backpropagation": Lesson(
        principle=(
            "A network can have millions of weights and one scalar loss. Reverse-mode "
            "differentiation finds all the weight gradients in one backward pass. Multiply "
            "by the local derivative at each operation and add contributions where paths meet."
        ),
        example=(
            r"One hidden unit feeds two predictions. In the forward pass, $x=2$ and $w=1$ "
            r"give $z=wx=2$ and $h=\max(0,z)=2$. Save these values. The outputs are "
            r"$a=h=2$ and $b=2h=4$.",
            r"For targets 1 and 3, the loss is $L=((a-1)^2+(b-3)^2)/2=1$. "
            r"Start the backward pass with the two output derivatives $a-1=1$ and $b-3=1$.",
            r"The local slopes from $h$ to the outputs are 1 and 2. Add both paths to get "
            r"$\partial L/\partial h=1+2\cdot1=3$. The activation has slope 1 at $z=2$.",
            r"Since $\partial z/\partial w=x$, the weight gradient is $3\cdot1\cdot2=6$. "
            r"With step size $0.05$, update the weight to $1-0.05\cdot6=0.7$.",
        ),
        question=(
            r"Return to $w=1$ and change the second target from 3 to 5. "
            r"What is $\partial L/\partial w$ now?"
        ),
        choices=(
            ("$0$", "The output errors cancel only before weighting the second path by its slope of 2."),
            ("$-2$", r"The two paths give $1+2(-1)=-1$ at $h$. Multiplying by the input gives $-2$."),
            ("$2$", "The first prediction contributes 2. The second contributes $-4$ through the shared weight."),
        ),
        correct=1,
    ),
    "linear-maps": Lesson(
        principle=(
            r"A graphics pipeline can change a point by a matrix $M$. A small displacement $v$ "
            r"becomes $Mv$. If the loss has output gradient $g$, its first-order change is "
            r"$g^TMv=(M^Tg)^Tv$. Thus $M^Tg$ is the gradient in the original coordinates."
        ),
        example=(
            r"Let $A(x,y)=(x+2y,y)$ shear a point horizontally and $B(x,y)=(x,3y)$ "
            r"stretch it vertically. Treat each pair as a column vector.",
            r"Apply $A$ first. The point $(1,2)$ goes to $(5,2)$, then $B$ gives $(5,6)$. "
            r"This is the action of $BA$.",
            r"To pass the gradient back, use $(BA)^T=A^TB^T$. The stretch triples the "
            r"vertical sensitivity. The shear adds twice the horizontal sensitivity to it.",
            r"For $g=(1,1)^T$, first obtain $B^Tg=(1,3)^T$, then $A^TB^Tg=(1,5)^T$. "
            r"A unit vertical input change affects both output coordinates.",
        ),
        question="For the same pipeline, what input gradient corresponds to $g=(2,-1)^T$?",
        choices=(
            ("$(2,9)^T$", "This applies the transposes in forward order. The gradient encounters the stretch first."),
            ("$(2,-3)^T$", "This accounts for the stretch alone. Changing the input height also shifts the point sideways."),
            ("$(2,1)^T$", r"The stretch gives $(2,-3)^T$. The shear then adds $2\cdot2$ to the second entry."),
        ),
        correct=2,
    ),
    "gradient-descent": Lesson(
        principle=(
            r"For a differentiable loss $J$, a small step against its gradient reduces the loss "
            r"when the gradient is nonzero. The step size $\eta$ controls how far you move. "
            r"Curvature determines how far the local slope is useful."
        ),
        example=(
            r"A model has loss $J(w)=2(w+1)^2$ with minimum at $w=-1$. "
            r"The slope is $J'(w)=4(w+1)$, so at $w=2$ the slope is 12 and the loss is 18.",
            r"Use $w^+=w-\eta J'(w)$. At $\eta=0.125$ this gives $w^+=2-0.125\cdot12=0.5$. "
            r"The new loss is $2(1.5)^2=4.5$.",
            r"Subtract the minimiser from both sides of the update to get $w^++1=(1-4\eta)(w+1)$. "
            r"The sign tells you whether the step crosses the minimum. The magnitude tells you how the distance changes.",
        ),
        question=r"From $w=2$, which step size lands across the minimum with exactly the original loss?",
        choices=(
            ("$0.5$", r"The factor is $-1$. The new weight is $-4$, equally far from $-1$ on the other side."),
            ("$0.25$", "The factor is zero, so the step lands at the minimum with zero loss."),
            ("$1$", r"The factor is $-3$. Tripling the distance multiplies this quadratic loss by nine."),
        ),
        correct=0,
    ),
    "logistic-regression": Lesson(
        principle=(
            r"Logistic regression models the log odds $z=\log(p/(1-p))$ as a linear score. "
            r"A change of $\Delta z$ multiplies the odds by $e^{\Delta z}$. "
            r"The probability change depends on the starting point."
        ),
        example=(
            r"A spam classifier starts with probability $p=1/5$. The odds of spam are "
            r"$p/(1-p)=1/4$, one spam message per four ordinary messages.",
            r"A feature adds $\ln 3$ to the score. Exponentiating gives new odds "
            r"$3\cdot(1/4)=3/4$.",
            r"For odds $o$, solve $o=p/(1-p)$ to get $p=o/(1+o)$. "
            r"The new probability is $3/(3+4)=3/7$.",
            r"If this message is spam, the log loss falls from $-\ln(1/5)$ to $-\ln(3/7)$. "
            r"For an ordinary message the loss rises, because its probability fell from $4/5$ to $4/7$.",
        ),
        question=r"A second feature adds $\ln 2$ to the updated score. What probability does the model report?",
        choices=(
            ("$6/7$", "This doubles the probability directly. The score change doubles the odds."),
            ("$1/2$", "A probability of one half requires equal odds. The new odds exceed one."),
            ("$3/5$", r"The odds become $2\cdot3/4=3/2$. Three parts spam out of five gives $3/5$."),
        ),
        correct=2,
    ),
    "regression": Lesson(
        principle=(
            r"Independent Gaussian measurements with known standard deviations $\sigma_i$ "
            r"give a least-squares fit in units of uncertainty. Squaring each standardised "
            r"residual gives the weight $1/\sigma_i^2$, called the precision."
        ),
        example=(
            r"Two telescopes measure the same brightness $\mu$. They report 20 and 30, "
            r"with independent Gaussian errors of mean zero and standard deviations 1 and 3.",
            r"Up to a positive factor and a constant, the negative log likelihood is "
            r"$(20-\mu)^2+(30-\mu)^2/9$. The second reading gets one ninth the weight of the first.",
            r"At the minimum, $(\mu-20)+(\mu-30)/9=0$. Hence $\mu=(9\cdot20+30)/10=21$, "
            r"closer to the more precise reading.",
        ),
        question=(
            "How many independent readings from the second telescope, including its first, "
            "would carry the same total weight as one reading from the first?"
        ),
        choices=(
            ("$3$", "Three readings give weight $3/9$. The standard deviation enters the weight squared."),
            ("$9$", "The precisions add. Nine readings of precision $1/9$ contribute total precision 1."),
            ("$27$", "This gives total precision $27/9=3$, three times the required weight."),
        ),
        correct=1,
    ),
    "projection": Lesson(
        principle=(
            r"A centred vector $x$ with covariance $C$ has variance $u^TCu$ along a unit "
            r"direction $u$. This follows by averaging $(u^Tx)^2$. The off-diagonal entries "
            r"tell you how much the coordinates tend to move together."
        ),
        example=(
            r"Two features share a fluctuation $s$. Write $x=(s,s+2t)^T$, where $s,t$ "
            r"are independent and each takes $-1$ and $1$ with equal probability.",
            r"The coordinate variances are 1 and 5. Their covariance is "
            r"$E[s(s+2t)]=1$, so $C=\begin{pmatrix}1&1\\1&5\end{pmatrix}$.",
            r"Project onto $u=(1,-1)^T/\sqrt{2}$. The shared fluctuation cancels and "
            r"$u^Tx=-\sqrt{2}t$. The variance is $2$, matching $(1-2+5)/2$ from the matrix.",
            r"Principal component analysis seeks the unit direction of greatest variance. "
            r"In the eigenbasis of $C$, the variance is an average of eigenvalues weighted by "
            r"squared coordinates of $u$. A top eigenvector attains the largest value.",
        ),
        question=r"What is the variance along $(1,1)^T/\sqrt{2}$ instead?",
        choices=(
            ("$4$", r"The covariance terms now add. The variance is $(1+2+5)/2=4$."),
            ("$3$", "Averaging the two coordinate variances drops their shared fluctuation from the cross terms."),
            ("$8$", r"This is the variance of the unscaled sum. Dividing by $\sqrt{2}$ halves its variance."),
        ),
        correct=0,
    ),
    "filter-fit": Lesson(
        principle=(
            r"A fixed gain $a$ can estimate a centred signal $s$ from a centred noisy observation $r$. "
            r"Minimising $E[(s-ar)^2]$ gives $E[r(s-ar)]=0$. Any residual correlation "
            r"with the observation would point to a way to improve the gain."
        ),
        example=(
            r"A radio amplifies a pulse before adding noise. The observation is $r=2s+n$, "
            r"where $s,n$ are independent, centred and have variances 3 and 4.",
            r"Independence gives $E[rs]=2E[s^2]=6$ and $E[r^2]=4E[s^2]+E[n^2]=16$.",
            r"Set $6-16a=0$ to get $a=3/8$. The positive input power makes this the unique "
            r"minimum. A smaller gain than $1/2$ admits some signal attenuation to reduce noise.",
        ),
        question="The noise variance rises to 12 with the same signal and amplifier. Which gain now minimises mean squared error?",
        choices=(
            ("$1/2$", "This inverts the amplifier exactly and passes on half the noise amplitude."),
            ("$1/4$", r"The cross moment stays at 6. Input power rises to $12+12=24$, so $a=6/24$."),
            ("$3/8$", "This gain was fitted at noise variance 4. The new observation has greater power."),
        ),
        correct=1,
    ),
    "online-update": Lesson(
        principle=(
            r"When examples arrive one by one, adjust a predictor after each observed target. "
            r"For prediction $wx$ and error $e=d-wx$, the loss $e^2/2$ has derivative $-ex$. "
            r"Gradient descent therefore gives $w^+=w+\eta ex$."
        ),
        example=(
            r"A forecaster maps a signed wind reading $x$ to a change in power output $d$. "
            r"Start at $w=0.5$ with step size $\eta=0.1$.",
            r"The first reading is $x=-2$. Predict $-1$, then observe $d=1$. "
            r"The prediction falls short by $e=1-(-1)=2$.",
            r"Update to $w^+=0.5+0.1\cdot2\cdot(-2)=0.1$. The weight decreases because "
            r"the input is negative. The same input would now give a closer prediction of $-0.2$.",
        ),
        question=r"The next pair is $x=3$ and $d=-0.7$. What is the weight after processing this pair?",
        choices=(
            ("$0.4$", "This moves in the direction of increasing loss. The new prediction is already too high."),
            ("$-0.3$", "This is the change in the weight. Apply it to the value carried over from the first pair."),
            ("$-0.2$", r"Predict $0.3$, giving error $-1$. The new weight is $0.1+0.1(-1)3=-0.2$."),
        ),
        correct=2,
    ),
    "linear-flow": Lesson(
        principle=(
            r"For a planar linear flow, split velocity into motion towards or away from the origin "
            r"and motion around it. Differentiating $r^2=x^2+y^2$ removes any component perpendicular "
            r"to the position and isolates changes in distance. "
            r"Along a real eigenvector $Av=\lambda v$, the flow $x'=Ax$ starting at $v$ gives "
            r"$x(t)=e^{\lambda t}v$. A negative eigenvalue gives decay. In discrete steps "
            r"$A^k v=\lambda^k v$, the same negative eigenvalue reverses direction at every step."
        ),
        example=(
            r"A point spirals under $\dot{x}=-x-2y$ and $\dot{y}=2x-y$. "
            r"The velocity combines inward motion $(-x,-y)$ with rotation $2(-y,x)$.",
            r"Differentiate to get $2x(-x-2y)+2y(2x-y)=-2r^2$. The mixed terms cancel, "
            r"so $r^2(t)=r^2(0)e^{-2t}$.",
            r"From $(3,4)$ the initial radius is 5. Taking the square root gives $r(t)=5e^{-t}$, "
            r"so the distance halves after $\ln 2$ time units.",
        ),
        question=r"Double the rotation coefficient from 2 to 4. From the same start, what is the radius at $t=\ln 5$?",
        choices=(
            ("$1$", r"The mixed terms still cancel. The radius is $5e^{-\ln 5}=1$."),
            ("$5$", "Rotation preserves distance by itself. The inward motion continues to shrink the orbit."),
            ("$0.2$", r"The decay rate of 2 applies to the squared radius. Take the square root for distance."),
        ),
        correct=0,
    ),
    "invariance": Lesson(
        principle=(
            r"A constraint $g(x,y)=0$ is invariant if a solution starting on it stays there. "
            r"Differentiate $g$ along the motion. If the result is a continuous multiple of $g$, "
            r"an initial zero stays zero throughout the solution."
        ),
        example=(
            r"A rotating platform should trace a circle of radius 2. Write $g=x^2+y^2-4$. "
            r"Its motion is $\dot{x}=-y-gx$ and $\dot{y}=x-gy$.",
            r"The chain rule gives $\dot{g}=2x\dot{x}+2y\dot{y}=-2(x^2+y^2)g$. "
            r"The rotational terms cancel.",
            r"Along any solution this is a linear equation for the gap with a continuous "
            r"coefficient. From $g(0)=0$ its unique solution is zero, so the rotating point "
            r"remains on the circle.",
        ),
        question=r"Add a constant drift of $+1$ to $\dot{x}$. At $(-2,0)$, what is the initial value of $\dot{g}$?",
        choices=(
            ("$0$", "The rotational terms still cancel. The extra horizontal drift has a radial component here."),
            ("$-4$", r"The drift adds $2x\cdot1=-4$ to the gap rate. The point immediately moves inside."),
            ("$-2$", r"Differentiating $x^2$ contributes $2x$. Omitting the factor of 2 halves the rate."),
        ),
        correct=1,
    ),
    "counting": Lesson(
        principle=(
            "A history records every action in order. A state keeps the information needed "
            "to predict what happens next. Several histories can lead to the same state."
        ),
        example=(
            "A robot starts at 0 on a line. Each command moves it one unit left or right. "
            "Either move is always possible and future motion depends only on position. "
            "The two-step histories are LL, LR, RL and RR. Both LR and RL end at 0.",
            r"Take four steps from the start. Each step doubles the number of histories, "
            r"giving $2^4=16$. If $r$ steps go right, the final position is "
            r"$r-(4-r)=2r-4$. The five possible values of $r$ give just five positions, "
            r"$-4,-2,0,2,4$.",
            r"To return to 0, choose two of the four slots for right steps. There are "
            r"$4\cdot3$ ways to pick the slots one after the other. Each pair is counted "
            r"twice because swapping the order of selection gives the same two slots. "
            r"That leaves $4\cdot3/2=6$ return histories.",
        ),
        question=(
            "A wall now forbids any step into a negative position. "
            "How many legal four-step histories start and end at 0?"
        ),
        choices=(
            ("$6$", "This counts every return, including histories that go left immediately."),
            ("$3$", "Starting right is necessary. A right followed by two left steps still crosses the wall."),
            ("$2$", "The only legal returns are right, right, left, left and right, left, right, left."),
        ),
        correct=2,
    ),
    "rank": Lesson(
        principle=(
            r"Rank counts independent constraints. A linear model predicts $Xw$ on the training data. If a nonzero vector $v$ "
            r"satisfies $Xv=0$, then $w$ and $w+v$ make identical predictions there. "
            r"The data identify all weights only when the columns of $X$ are independent."
        ),
        example=(
            r"A bakery models batch time as $b+aA+cB$, where $A$ and $B$ indicate recipes. "
            r"Every recorded batch used exactly one of them. Recipe A takes 6 minutes and B takes 9.",
            r"The design rows are $(1,1,0)$ and $(1,0,1)$. They are independent, so the rank "
            r"is 2. Changes invisible to both predictions form a kernel of dimension $3-2=1$.",
            r"Adding $t$ to the baseline $b$ and subtracting $t$ from both recipe effects "
            r"preserves both predictions. The observations determine $c-a=3$ minutes, "
            r"even though the baseline is unknown.",
        ),
        question=(
            r"The bakery adds a third recipe as the baseline, keeping the same three columns. "
            r"Its row is $(1,0,0)$. What is the rank after observing all three recipes?"
        ),
        choices=(
            ("$2$", "The original dependence used the fact that the indicators always summed to one. The new row breaks that equality."),
            ("$1$", "Even before the new observation, the two distinct recipe rows were linearly independent."),
            ("$3$", "Subtract the new row from each original row. Together with the new row, these give all three coordinate directions."),
        ),
        correct=2,
    ),
    "conditioning": Lesson(
        principle=(
            "After observing a flag, restrict attention to flagged cases. Bayes’ rule asks "
            "what fraction of that smaller group came from each possible cause. "
            "A detector’s hit rate answers a different question about cases whose cause is known."
        ),
        example=(
            r"A detector flags three quarters of faulty packages and one eighth of sound ones. "
            r"One package in five is faulty. Imagine 40 packages with these proportions.",
            r"Of the 8 faulty packages, expect $8·3/4=6$ flags. Of the 32 sound ones expect $32/8=4$.",
            r"Among all flags, the probability of a fault is $6/(6+4)=3/5$. "
            r"In symbols, for fault $F$ and alarm $A$, $P(F\mid A)=P(A\mid F)P(F)/P(A)$.",
        ),
        question="Half the packages are now faulty. With unchanged detection rates, what fraction of flagged packages are faulty?",
        choices=(
            ("$6/7$", "For every eight faulty and eight sound packages, six true flags accompany one false flag on average."),
            ("$3/4$", "This is the fraction flagged among faulty packages. Count false flags too."),
            ("$3/5$", "That value used the original mix. The ratio of faulty to sound packages has quadrupled."),
        ),
        correct=0,
    ),
    "sampling": Lesson(
        principle=(
            r"Samples only show a wave at certain instants. Two waves can agree at every instant "
            r"you measure and differ in between. This is aliasing. To preserve a real baseband signal limited to "
            r"$B$ Hz regardless of phase, sample uniformly and strictly faster than $2B$ Hz."
        ),
        example=(
            r"A shaft vibrates at either 18 or 42 Hz. Assume a unit cosine, zero phase and "
            r"a sampling rate of 60 Hz. Sample $n$ occurs at $t=n/60$ seconds.",
            r"The two sample angles are $2\pi·18n/60$ and $2\pi·42n/60$. Their sum is $2\pi n$. "
            r"Cosines agree under reflection and a whole number of turns.",
            r"A longer recording at 60 Hz still cannot distinguish them. At 90 Hz, both frequencies "
            r"fall below half the sample rate and their samples at $n=1$ already differ.",
        ),
        question="Which sample rate in Hz guarantees a margin above twice the highest frequency in a band up to 42 Hz?",
        choices=(
            ("$80$", "Frequencies above 40 Hz can fold into the lower band."),
            ("$96$", "Half the rate is 48 Hz, above the entire band."),
            ("$84$", "At equality a 42 Hz sine starting at zero can vanish at every sample."),
        ),
        correct=1,
    ),
    "bellman": Lesson(
        principle=(
            r"A Bellman backup turns tomorrow’s best costs into today’s best cost. "
            r"Set the value at the horizon to the final penalty. Working backwards, "
            r"add each action’s immediate cost to the expected value of its next state. "
            r"Minimise over feasible actions. For known transitions, no discount and immediate costs $c_t$ this gives "
            r"$V_t(s)=\min_a\{c_t(s,a)+E[V_{t+1}(S')\mid s,a]\}$."
        ),
        example=(
            r"A drone must cover two deliveries with one battery charge. Flying uses the "
            r"charge and costs nothing. A courier costs 4 credits for the first delivery "
            r"and 7 for the second. There is no recharging or reward for spare charge.",
            r"Let $V_t(b)$ be the minimum cost from delivery $t$ onwards with $b$ charges. "
            r"After both deliveries $V_3(b)=0$. For the last delivery, $V_2(0)=7$ "
            r"and $V_2(1)=0$.",
            r"For the first delivery, flying costs $0+V_2(0)=7$ in total. "
            r"Booking the courier costs $4+V_2(1)=4$. So $V_1(1)=4$. "
            r"Save the charge for the more expensive trip.",
        ),
        question=(
            r"The courier lowers the second fee to 2 credits. Starting again with one charge, "
            r"what is the minimum total cost for both deliveries?"
        ),
        choices=(
            ("$0$", "Flying both deliveries would require a second charge."),
            ("$4$", "This saves the charge for the second trip. Compare which courier fee the drone can now avoid."),
            ("$2$", r"Fly first and pay the courier second. The new value is $\min(0+2,4+0)=2$."),
        ),
        correct=2,
    ),
    "risk-decision": Lesson(
        principle=(
            "A forecast tells you how likely an event is. To choose an action, list what "
            "it costs in each outcome, multiply by that outcome’s probability and add. "
            "Choose the action with the smaller expected cost. Either works in a tie."
        ),
        example=(
            "A market crew can cover a stall or leave it open. Given today’s forecast, "
            "the chance of rain is 40%. A cover on a dry day wastes 2 staff hours. "
            "Rain on an open stall costs 6 hours of cleanup. Otherwise no time is lost.",
            r"Covering costs time only on dry days, so the average loss is $0.6\cdot2=1.2$ hours. "
            r"Leaving the stall open costs $0.4\cdot6=2.4$ hours. Cover it even though dry "
            r"weather is more likely.",
            r"At rain probability $p$, covering saves time when $2(1-p)<6p$. "
            r"Solving gives $p>1/4$. The cutoff would be $1/2$ if both mistakes took the same time.",
        ),
        question=(
            "Keep the rain probability at 40% and the dry-day loss at 2 hours. "
            "How many hours of cleanup in rain would make the two actions equally good?"
        ),
        choices=(
            ("$1.2$", "This is the average loss from covering. Cleanup happens only when it rains."),
            ("$2$", "Equal times per mistake still leave one mistake more frequent than the other."),
            ("$3$", r"At 3 hours per cleanup, $0.4\cdot3=1.2$ hours on average, matching the cost of covering."),
        ),
        correct=2,
    ),
}
