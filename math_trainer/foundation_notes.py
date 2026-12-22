"""Reference companions and separate applications for the foundations quizzes."""

from math import comb, gcd
from random import Random

NOTES = {
    "logic-tables": (
        "Implication and truth tables",
        "A specification can require a response to an event while leaving other behaviour open.",
        r"To check $P\Rightarrow Q$, separate the rows by $P$. If $P$ is false the rule makes no demand. Otherwise it requires $Q$. This gives $\neg P\lor Q$, with the same truth values as $\neg Q\Rightarrow\neg P$. For several requirements, keep only rows passing every one.",
        "The word ‘or’ includes the case where both alternatives hold unless explicitly excluded.",
        "A parcel may leave only if signed. Express parcels must leave today. An unsigned express parcel is still here at the dispatch deadline. Can both rules have been met for that parcel? Could shipping it unsigned have helped?",
        "Keeping it misses the express deadline. Shipping it unsigned breaks the signature rule. Exhausting both choices proves incompatibility without a signature."),
    "quantifiers": (
        "Quantifiers and their order",
        "A design chosen before measurements has to work across all possible readings. An adaptive rule may pick a different design after each reading.",
        r"Negating $\forall x\,\exists y\,P(x,y)$ means there is an $x$ for which every candidate $y$ fails. Reversing the original order demands a single witness. For a finite table with rows indexed by $x$, contrast a tick somewhere in each row with a whole column of ticks.",
        "A witness depending on the input cannot by itself establish a uniform choice.",
        "A shop can replace each of three components with some stocked part. A planner says a single stocked part can replace all three. What inventory evidence would refute that conclusion?",
        "One valid inventory has parts A and B. A fits the first two components only, B fits the third only. Every component has a replacement, yet each part fails on at least one component. Any inventory satisfying both checks suffices."),
    "counterexamples": (
        "Proof and counterexample",
        "Testing a proposed rule means deciding what evidence could overturn it before collecting examples.",
        r"The denial of $\forall x\,(P(x)\Rightarrow Q(x))$ is $\exists x\,(P(x)\land\neg Q(x))$. This reduces the search to allowed inputs meeting all assumptions. Boundary values, repeated entries and changes of sign often expose hidden assumptions.",
        "An example outside the stated domain gives no evidence against a claim restricted to that domain.",
        "A sorter accepts any real list with median zero. Its designer says a three-entry accepted list always has mean zero. Can this be relied on?",
        "No. The sorted list −1, 0, 4 has middle value zero and mean 1. Any accepted triple with nonzero sum defeats the proposed guarantee."),
    "functions-and-sets": (
        "Functions, images and inverse images",
        "Recovering a measurement from a compressed code requires knowing which inputs could have produced that code.",
        r"For $f:A\to B$, the inverse images of individual outputs partition $A$ after empty sets are removed. A recovery map on the image exists exactly when every occupied part has one element. Two distinct inputs in one part would demand two different outputs from the recovery map.",
        "Changing the codomain to the image ensures surjectivity. Collisions between inputs persist.",
        "An encoder stores the absolute difference between two labelled gauges, each reading 0 or 1. Could a decoder reconstruct every ordered reading? Would retaining the signed difference suffice?",
        "No in both cases. Readings (0,0) and (1,1) give zero under both encodings. The signed difference distinguishes the two unequal pairs but still leaves the equal pairs ambiguous."),
    "infinite-lists": (
        "Countability and diagonal arguments",
        "A numbered catalogue can cover every finite binary recording. What happens when recordings can continue forever?",
        r"For a proposed enumeration of all infinite binary streams, build a new stream whose $n$th bit differs from bit $n$ of entry $n$. It disagrees with each entry somewhere and so escapes the list. This argument relies on the new object still being an allowed stream.",
        "When only eventually zero streams are allowed, flipping a diagonal could leave that class.",
        "A scheduler runs a separate numbered job for each possible finite set of outage days, chosen from all positive integer days. Can it cover every such set? What if outages may occur on an arbitrary set of days?",
        "Encode a finite set by adding distinct powers of two, using exponent day minus one. Binary expansion recovers every such set from one nonnegative integer. Arbitrary sets correspond to infinite bit streams. Flipping job n’s decision on day n produces a schedule missing from any proposed list."),
    "induction": (
        "Induction and invariants",
        "A repeated process can run much longer than any test. An invariant certifies a property throughout the run.",
        r"If a property holds initially and a valid state always leads to another valid state, there cannot be a first failure. Such a failure would have a valid predecessor, contradicting the update rule. For a recurrence using several earlier values, prove the property for the whole initial window.",
        "Checking the preservation rule without checking the initial condition can certify a region that is never entered.",
        "A battery starts at 60%. Each hour the controller takes three quarters of its previous percentage plus one quarter of a command between 20% and 80%. Is a reading outside that range ever possible in this exact model?",
        "The starting charge is within range. Any weighted average of two in-range values with these nonnegative weights summing to one stays in range. This covers every hour regardless of how commands vary."),
    "recursive-trees": (
        "Structural induction on trees",
        "A hierarchy built by joining smaller pieces can often be understood by reasoning about each join.",
        r"Let $I$ be the number of binary joins and $L$ the leaf count in a full binary tree. A lone leaf gives $L=I+1$. When joining disjoint trees, the new leaf count is $I_1+1+I_2+1$ and the new join count is $I_1+I_2+1$. The difference stays one.",
        "If two branches reuse one physical component, adding the two counts may count that component twice.",
        "A production plan starts from single parts. Each construction uses three disjoint subassemblies to make one larger assembly. A drawing shows 10 original parts in one final assembly. Could it be valid?",
        "No. Each join reduces the number of separate pieces by two. Starting at ten cannot end at one. Equivalently a single part has odd size and adding three odd sizes preserves oddness."),
    "relations": (
        "Equivalence and partial order",
        "A grouping rule should give a unique class for each record. A ranking rule may legitimately leave records incomparable.",
        r"With reflexivity, symmetry and transitivity, two equivalence classes sharing an element must coincide. Travel through that shared element to show any member of either class belongs to the other. In a partial order, antisymmetry instead forces mutually comparable elements related both ways to be equal.",
        "A symmetric similarity score can fail transitivity, so a threshold on similarity need not define classes.",
        "Three timestamps are 0, 4 and 8 seconds. Two readings must share a folder exactly when their timestamps differ by at most five seconds. Can each reading go in exactly one folder?",
        "The first and second must share, as must the second and third. This forces the first and third together, violating the five-second limit. The two requirements conflict."),
    "pigeonhole": (
        "Capacity and unavoidable repetition",
        "Even when individual assignments are unknown, a capacity argument can identify congestion that no rearrangement can prevent.",
        r"For $n$ objects assigned to $m>0$ bins, the largest occupancy is at least the average $n/m$. Since occupancies are integers, round that bound up. If all assignments are allowed, distribute one object per bin in rounds to attain the bound.",
        "The guarantee concerns some bin. The argument does not identify which one fills first.",
        "A dispatcher has four vans. A load of five or more crates requires an extra inspection. Vans can carry any of the 17 crates. Is an inspection avoidable? How would one fewer crate change your answer?",
        "At most four crates per van avoids inspection and accommodates only 16. An inspection is unavoidable for 17. With 16, four per van meets the limit."),
    "counting-identities": (
        "Double counting and binomial coefficients",
        "The same selection can be built in a different order to make a difficult sum simpler.",
        r"Choose $k$ people from $n$ and distinguish one of them. Choosing the group first gives $k\binom{n}{k}$. Choosing its distinguished member first gives $n\binom{n-1}{k-1}$. Every outcome is a pair consisting of the group and one member, so the counts agree when $1\le k\le n$.",
        "If roles differ, exchanging people between roles may create a new outcome despite leaving the selected set unchanged.",
        "A sample tray holds eight labelled vials. Select any nonempty subset and mark one selected vial as the control. How many different marked selections can a technician prepare?",
        "Choose the control in eight ways, then include or exclude each remaining vial independently. This gives 8 × 128 = 1024. Grouping by size and adding the counts of marked subsets gives the same answer."),
    "overlap": (
        "Inclusion and exclusion",
        "Union counts are useful when several screening procedures can flag the same item.",
        "With three sets, summing their sizes counts a member of all three three times. Subtract the three pairwise intersections and its count drops to zero. Restore the triple intersection once. Members of one or two sets now also contribute exactly once.",
        "A pairwise intersection includes members of the third set unless the report explicitly says ‘exactly two’.",
        "Visitors at three exhibits total 8, 10 and 9 respectively, counting each visitor once per exhibit. Each pair shares three visitors and one person saw all three. How many people visited at least one?",
        "The 27 visits include three pairwise overlaps of three. Subtracting these removes every count for the visitor at all three, so add one back. The union has 19 people."),
    "adjacency": (
        "Adjacency matrices",
        "A transport table can record both immediate connections and the ways to connect through intermediate stops.",
        r"With rows as sources, suppose $(M^k)_{ij}$ counts walks of length $k$. Appending one arrow gives $\sum_j (M^k)_{ij}M_{j\ell}$ ways to end at $\ell$. Each walk has a unique penultimate vertex, justifying the sum and the matrix power for the next length.",
        "Changing the row convention reverses the interpretation. A nonzero entry counts routes of that length, with no claim about shortest distance.",
        "A delivery system permits A to B, B to C, A to C and C to A, with no other hops. Someone reports two ways to start at A and be back there after exactly three hops. Is the report possible?",
        "The final hop must be C to A. From A the only two-hop way to C is via B. Starting via C returns to A too early. There is exactly one three-hop return."),
    "graph-walks": (
        "Walk counts and reachability",
        "Different histories can arrive at the same state and still count as distinct outcomes.",
        r"For a start vertex $s$, initialise $c_0(s)=1$ and zero elsewhere. With one arrow per allowed transition, $c_{k+1}(v)$ adds $c_k(u)$ over all predecessors $u$. There is no overlap because every nonempty walk has one final edge. Counting positive entries instead gives the number of reachable endpoints at that step.",
        "Counting ways by current position alone works only when the permitted next moves depend solely on the stored state and step.",
        "A robot starts at 0 and moves one unit left or right three times. The operator bans two consecutive left moves. After two moves, can the planner keep just the current position when deciding which next moves are legal?",
        "Left then right and right then left both end at zero. Only the former permits left next. Retain at least whether the last move was left, or another state that distinguishes those histories."),
    "euclid": (
        "Common divisors and common multiples",
        "Two machines can share both a smallest joint cycle and a largest common time unit. These quantities answer different scheduling questions.",
        r"Measure both periods in whole ticks. Write the positive integers $a=gu$ and $b=gv$ with $g=\gcd(a,b)$. Then $u,v$ are coprime. A common multiple must contain $g$ times a multiple of both $u$ and $v$, hence a multiple of $guv$. Thus the least positive common multiple is $ab/g$.",
        "Multiplying periods counts a shared factor twice. Check whether a shorter cycle already resets both machines.",
        "Two reels contain 72 and 108 labels respectively. A shop wants identical kits, each using the same positive whole number of labels from reel A and the same positive whole number from reel B. Use both reels fully. What is the largest possible number of kits?",
        "The kit count must divide both reel sizes, so it divides their difference 36. Making 36 kits with two labels from A and three from B attains the upper bound."),
    "congruences": (
        "Periodicity and congruences",
        "Different starting phases can prevent two repeating signals from ever lining up.",
        r"For positive integer periods $p,q$ and integer offsets $a,b$, equality requires $kp-\ell q=b-a$. Bézout’s identity says the possible integer combinations are the multiples of $\gcd(p,q)$. A solution can be advanced by whole joint cycles until both event counts are nonnegative.",
        "Cancelling a factor shared with the modulus may discard solutions. Divide the modulus by the same common factor when reducing the congruence.",
        "An inspection starts on day 1 and repeats every 8 days. A delivery starts on day 4 and repeats every 12 days. Is waiting for a shared day a workable plan?",
        "Inspection days are all 1 modulo 4. Delivery days are all 0 modulo 4. The residue classes never meet. An exhaustive check over one joint cycle of 24 days also suffices."),
    "polynomial-division": (
        "Polynomial division and remainders",
        "Replacing a high-degree polynomial by a remainder can preserve exactly the values a calibration test observes.",
        r"While the dividend is nonzero and its degree is at least that of the nonzero divisor, subtract a multiple of the divisor that cancels the leading term. Over the reals each step lowers the degree or gives zero. The remainder is zero or has degree below that of the divisor. Two such remainders would differ by a multiple of the divisor, which forces their difference to vanish.",
        "The values of the original fraction at cancelled roots still need an explicit extension, even if a limit exists there.",
        "A meter displays $(s^2-9)/(s-3)$. An engineer wants to replace its rule by a straight line and keep the original behaviour at every input. What extra information must the implementation retain?",
        "Away from 3 the line is $s+3$ by factorisation. The original rule is undefined at 3. Preserve that exception explicitly. Returning 6 there would supply a continuous extension and change the behaviour."),
    "polynomial-gcd": (
        "Common polynomial factors",
        "A repeated zero can survive cancellation when two expressions contain it to different orders.",
        r"For a common root $a$ of multiplicities $r,s$, powers of $x-a$ divide both polynomials up to the smaller multiplicity. For polynomials factored into irreducibles, taking each minimum exponent produces a common divisor containing every shared factor. Choose leading coefficient one for uniqueness.",
        "Over the reals a shared quadratic factor may have no real roots. Checking only real zeros can miss a common factor.",
        "Two response curves are $(t^2+4)(t-1)$ and $(t^2+4)(t+1)$. They never vanish together for real inputs. An analyst concludes that no nonconstant real polynomial divides both. Assess the conclusion and identify the largest possible shared degree.",
        "Both have the factor $t^2+4$, which is positive on the real line. Their difference is a nonzero constant times this quadratic, so any common divisor has degree at most two. The maximum is two."),
    "limits": (
        "Multivariable limits",
        "Convergence along a few chosen trajectories can conceal a narrow ridge near the target.",
        r"A limit $L$ at the origin requires that for every tolerance $\epsilon>0$, one radius works for every allowed point within it except the origin. A bound $|f-L|\le Cr^\alpha$ with $r$ the distance to the origin and $C,\alpha>0$ suffices. Choose the radius at most $(\epsilon/C)^{1/\alpha}$.",
        "Allowing a different radius on every ray can lose control of paths whose direction varies with distance.",
        "A two-input detector reads $xy/(x^2+y^2)$ away from zero. Both one-input tests settle at zero when the other input is switched off. Can the display be assigned a value at the origin so small perturbations always give small changes?",
        "No. Along an axis the output stays zero, while equal nonzero inputs always give one half. Both can approach the origin, ruling out any common limiting value."),
    "level-sets": (
        "Contours and level sets",
        "A single measurement often constrains several unknowns without determining each one.",
        r"For a differentiable response $f$ constant along a smooth path $r(t)$, the chain rule gives $\nabla f(r(t))\cdot r'(t)=0$. At a point with nonzero gradient, this gives a normal to the contour. A zero gradient provides no direction through this equation.",
        "The zero set of a sum of squares can be an isolated point. Drawing a smooth curve through every solution can misrepresent the geometry.",
        "A sensor reports $x^2+4y^2$. At (2,1) it must remain unchanged to first order. If the horizontal speed is 2, which vertical speed is needed? Would holding those speeds constant keep the reading exactly fixed?",
        "The first rate is 4 × 2 plus eight times the vertical speed. Setting it to zero gives −1. Along (2 + 2t, 1 − t) the reading is $8+8t^2$, so exact constancy fails."),
    "chain-rule": (
        "Jacobians and the chain rule",
        "A shared control may influence several intermediate quantities. Their effects on the output can reinforce or cancel.",
        r"Write $f(x+h)=f(x)+J_f(x)h+o(\|h\|)$. Substitute this increment into the first-order expansion of differentiable $g$ at $f(x)$. Since the increment is at most proportional to $\|h\|$ locally, the composite linear term is $J_g(f(x))J_f(x)h$. The order follows the dimensions.",
        "The existence of coordinate partial derivatives alone does not guarantee a valid linear approximation in every direction.",
        "A platform’s power is the product of torque and speed. At one instant these are 3 and 5, changing per second at 2 and −4 respectively in consistent units. Is power rising or falling? Explain the competing effects.",
        "Torque contributes 2 × 5 = 10 and speed contributes 3 × (−4) = −12. The net rate is −2, hence power falls. An expansion over a small time step gives the same linear coefficient."),
    "taylor-error": (
        "Taylor remainders",
        "An error tolerance can determine how far a local model is safe to extrapolate.",
        r"For $g$ three times continuously differentiable on the segment from 0 to $s>0$, the quadratic remainder is $\int_0^s g'''(t)(s-t)^2/2\,dt$. This follows by integrating the third derivative three times. Bounding its magnitude by $M$ throughout and integrating the weight gives $Ms^3/6$.",
        "A derivative bound at the starting point alone gives no control over a long step.",
        "A quadratic calibration at zero uses a uniform bound on the magnitude of the third derivative. At distance 2, the resulting Taylor error bound equals 0.08. How far can that same estimate certify error at most 0.01?",
        "The estimate scales as distance cubed. Reducing the bound eightfold halves the distance, from 2 to 1. This is the largest distance certified by this estimate. Actual error may be smaller."),
    "curvature": (
        "The Hessian and local curvature",
        "At a flat first-order fit, the sign of a second-order change distinguishes directions that improve the objective from directions that worsen it.",
        r"Along $x+tu$, the second derivative of a twice continuously differentiable function at $t=0$ is $u^TH(x)u$. At a stationary point the linear term disappears. Opposite signs of this quantity give both increases and decreases sufficiently close to the point.",
        "Checking the diagonal entries alone misses mixed terms. A loss can rise along both coordinate axes and fall along a diagonal.",
        "An unconstrained fit has zero gradient and the local loss change is exactly $h^2+4hk+k^2$. Both single-knob tests increase loss. Should the team stop because it has a local minimum?",
        "No. Move the knobs in opposite directions with $k=-h$. The change is $-2h^2$, negative for arbitrarily small nonzero moves. A single-knob change is positive, establishing a saddle."),
    "flat-extrema": (
        "Degenerate stationary points",
        "A model can appear insensitive in one direction while higher-order terms decide whether small moves help.",
        r"For $f=x^2+2axy^2+by^4$, completing the square gives $(x+ay^2)^2+(b-a^2)y^4$. At the origin the Hessian is unchanged as $a,b$ vary. The sign of $b-a^2$ decides between a strict minimum, a valley of minima at equality and a saddle for negative sign.",
        "Looking only at coordinate axes can miss a lower value along a curved path.",
        "A calibration’s extra cost is $(u-v^2)^2-v^6$ near the origin. Each individual control appears safe for small changes. Can both be varied together to reduce cost arbitrarily close to zero?",
        "Set $u=v^2$. Then the change is $-v^6$, negative for every nonzero small v. Along $v=0$ the change is positive for nonzero u. Thus the origin is a saddle, even though neither axis alone reveals the decrease."),
    "change-of-variables": (
        "Area and coordinate changes",
        "Uniform spacing in a grid of parameters can produce unequal area cells in the measured plane.",
        r"A smooth map $T(u,v)$ sends the sides of a tiny rectangle approximately to its two derivative columns times the side lengths. Their parallelogram has area scale $|\det J_T|$. For a one-to-one smooth change with nonsingular derivative on the interior, integrate the transformed density times this factor.",
        "A map wrapping twice around a region can double the integral. Check the parameter ranges as well as local area scaling.",
        r"A flat panel is swept out by $(x,y)=(2u+v,u-2v)$ for $0\le u\le3$ and $0\le v\le1$. Each square metre weighs 2 kg. What mass should a support carry if x and y are metres?",
        "The two unit sides become (2,1) and (1,−2), perpendicular and each of length √5. Area grows by five. The panel covers 15 square metres and weighs 30 kg. The absolute determinant gives the same scale."),
    "fields": (
        "Scalar and vector line integrals",
        "A route can accumulate exposure along its entire length, while a force can give energy on one leg and take it back on the next.",
        r"On a small segment, distance is approximately $\|r'(t)\|\Delta t$ and displacement is approximately $r'(t)\Delta t$. Summing the local contributions and taking the limit for continuous data and a piecewise smooth path gives the scalar and vector line integrals. Reversal changes the displacement sign while preserving distance.",
        "A closed trip has zero net displacement. Work may still be nonzero if the force changes with position.",
        "A surveyor walks 3 metres east and then retraces the route. Dust exposure is 2 units per metre and wind exerts a constant eastward force of 4 newtons. What do the two accumulated measurements show for the round trip?",
        "The route length is six metres, so exposure is 12 units. The wind does 12 joules outbound and −12 on return. The net work is zero. Distinguish length from directed displacement."),
    "potential-work": (
        "Potentials and path independence",
        "An endpoint formula can replace thousands of logged positions when the field admits a potential.",
        r"In the plane, if $F=(P,Q)$ has a smooth potential, equality of mixed partials requires $P_y=Q_x$. To construct one, integrate $P$ in $x$ and retain an unknown function of $y$. Differentiate in $y$ and match $Q$. Check the resulting potential across the whole domain.",
        "Matching cross derivatives is only a local test on an arbitrary open domain. A hole can prevent a global potential.",
        "A force has components $(-y,x)$. A planner wants to charge energy by start and finish alone. Starting at the origin, compare a direct diagonal trip to (1,1) with going horizontally to (1,0) then vertically to (1,1).",
        "On the diagonal the force is perpendicular to motion, giving zero work. The horizontal segment also gives zero, but on the vertical segment the upward component is 1, giving work 1. Identical endpoints give different totals."),
    "ode-modes": (
        "Forced scalar equations",
        "A constant source can shift the eventual level of a process without changing how fast deviations decay.",
        r"For $y'=ay+b$ and $a\ne0$, subtract the constant solution $y_*$ from $y$. Differentiating $e^{-at}(y-y_*)$ gives zero, so this product stays fixed. The sign of $a$ determines whether perturbations shrink or grow. With $a=0$ the solution instead has constant slope $b$.",
        "A negative rate means deviations decay toward the equilibrium. The measured level can rise if it starts below that equilibrium.",
        "A reservoir gains six units per hour and loses half its current contents per hour continuously. It starts at eight units. Could it reach 13 units in this model?",
        "The balance level is 12. The gap below it starts at four and decays as $4e^{-t/2}$, staying positive. Thus the contents approach 12 from below and never reach 13. A justified uniqueness argument also works."),
    "oscillators": (
        "Second-order oscillators",
        "A spring can pass through its equilibrium with enough speed to overshoot. Its state needs both position and velocity.",
        r"For mass $m>0$ and stiffness $k>0$, differentiate the energy $E=(mv^2+kx^2)/2$. Substituting $mv'=-cv-kx$ and $x'=v$ cancels the spring terms, giving $E'=-cv^2$. Nonnegative damping prevents energy gain and zero damping conserves energy.",
        "Zero instantaneous velocity can occur at a turning point. Check acceleration before calling it equilibrium.",
        "A frictionless slider satisfies $x''=-9x$. Released from rest at position 2, how fast is it when it first crosses position zero? Which way is it moving?",
        r"The acceleration initially points toward zero. Conservation of $(x')^2+9x^2=36$ gives speed 6 at the crossing, with signed velocity −6. Solving $x=2\cos(3t)$ gives the same direction."),
    "jordan-chains": (
        "Repeated modes and Jordan chains",
        "Identical decay rates can hide temporary growth when one channel continuously feeds another.",
        r"If $A=\lambda I+N$ with $N^2=0$, set $z(t)=e^{-\lambda t}x(t)$ for $x'=Ax$. Then $z'=Nz$ and $z''=N^2z=0$, so $z=z(0)+tNz(0)$. The linear factor vanishes for initial states in the kernel of $N$.",
        "A repeated eigenvalue alone cannot establish a nontrivial chain. Count the independent eigenvectors or inspect the coupling.",
        "Two stores start with zero and one units respectively. Their amounts obey $u'=v-u$ and $v'=-v$. Can the first store peak at a positive time despite both loss terms? When?",
        "The second amount is $e^{-t}$. Multiplying the first equation by $e^t$ gives $(e^tu)'=1$. Thus $u=te^{-t}$ and its derivative changes from positive to negative at time 1, the unique peak for nonnegative time."),
    "complex-roots": (
        "Complex multiplication and roots",
        "Repeated planar rotations become simple when each step is recorded as a change of angle and length.",
        r"Let $n$ be a positive integer. For $re^{i\theta}$ with $r>0$, an $n$th root must have magnitude $r^{1/n}$. Its angle $\alpha$ satisfies $n\alpha=\theta+2\pi k$. The integers $0,\ldots,n-1$ give all distinct roots because increasing $k$ by $n$ adds one full turn to the root.",
        "A principal angle gives only one root. The remaining choices can correspond to physically different rotations.",
        "A calibration step rotates the plane by a fixed angle and preserves lengths. After three identical steps every arrow points exactly opposite its initial direction. Which single-step angles between 0° inclusive and 360° exclusive are possible?",
        "Three turns must give 180° plus an integer number of complete revolutions. In the stated range the total can be 180°, 540° or 900°. Dividing by three gives 60°, 180° and 300°."),
    "fourier-modes": (
        "Fourier modes and circular shifts",
        "On a ring of equally spaced sensors, the same local update can act independently on each wave.",
        r"For $u_n=e^{2\pi i kn/N}$ a right shift gives $u_{n-1}=e^{-2\pi i k/N}u_n$, including at the wrap because $k$ is an integer. A weighted sum of circular shifts therefore multiplies each mode by the corresponding weighted sum of phase factors.",
        "Zero padding at the boundary changes the shift. A periodic wave need not retain its shape after that change.",
        "An even ring of sensors alternates readings 5 and 1. Each sensor simultaneously replaces its value with the average of its old reading and its left neighbour’s old reading. What survives after one update and after ten?",
        "Every adjacent pair sums to six, so after one update all readings equal three. Subsequent averages preserve three. Equivalently the constant part is unchanged while the alternating part cancels against its shift."),
}


def build(key: str, rng: Random) -> tuple[str, int | float, str, str]:
    """Draw small valid inputs for one calculation, independent of any learner state."""
    a, b, c = rng.randint(2, 11), rng.randint(2, 9), rng.randint(1, 5)
    n = a + b
    if key == "logic-tables":
        total = (2**a + 1) * 2**b
        return (f"A panel has {a} input bits, one report bit and {b} other bits. Any active input requires the report bit to be on. How many bit patterns satisfy this single rule?",
                total, "Split by the value of the report bit.",
                f"With reporting on, all {2**a} input patterns work. With reporting off, only all zeros works. Each case permits all {2**b} settings of the other bits, giving {total}.")
    if key == "quantifiers":
        return (f"Find the least integer K such that for every integer x from −{a} to {a} there exists an integer y between 0 and K inclusive with $y=x^2+{b}$.",
                a*a+b, "Which input needs the largest witness?",
                f"The endpoints require y = {a*a+b}. Every other input gives a nonnegative value at most this large, so this bound suffices.")
    if key == "counterexamples":
        return (f"For ordered pairs of integers x,y from 0 to {n-1}, how many refute the claim that if x+y is divisible by {n} then x is divisible by {n}?",
                n-1, "Fix x first. Which y makes the premise true?",
                f"Each nonzero x has exactly one partner, y = {n} − x. Zero cannot violate the conclusion. This gives {n-1} counterexamples.")
    if key == "functions-and-sets":
        count = comb(b, 2)*(2**a-2)
        return (f"How many functions from {a} labelled inputs to {b} labelled outputs have exactly two distinct values in their image?",
                count, "Select the output pair, then exclude constant functions.",
                f"There are {comb(b,2)} unordered pairs. For each, the {2**a} assignments include two constants. Removing them leaves {count} functions in total.")
    if key == "infinite-lists":
        length = a + 2
        tag = format(b, f"0{length}b")
        return (f"List finite binary strings by length, breaking ties lexicographically with 0 before 1. Position 1 is empty. At what position does {tag} appear?",
                2**length+b, "Count all shorter strings first.",
                f"The shorter lengths contain {2**length-1} strings by the geometric sum. Exactly {b} same-length strings come first by binary value. Add one to get {2**length+b}.")
    if key == "induction":
        return (f"Start at $x_0={b}$ and use $x_{{k+1}}=x_k+{c}(2k+1)$ for integers k ≥ 0. What is $x_{{{a}}}$?",
                b+c*a*a, "Compare each increment with the difference of consecutive squares.",
                f"Since $(k+1)^2-k^2=2k+1$, the formula $x_k={b}+{c}k^2$ has the correct start and increments. At {a} it gives {b+c*a*a}.")
    if key == "recursive-trees":
        return (f"A finite rooted tree has {n} internal nodes. Each has exactly {c+1} children. How many leaves are there?",
                1+n*c, "Grow the tree one branch point at a time.",
                f"Start with one leaf. Each expansion replaces one leaf by {c+1}, a net gain of {c}. The {n} expansions give {1+n*c} leaves.")
    if key == "relations":
        return (f"On the subsets of {a} distinct items, how many ordered pairs (S,T) satisfy strict inclusion $S\\subsetneq T$?",
                3**a-2**a, "What three membership states allow ordinary inclusion?",
                f"Each item is in neither, T only, or both. Of the {3**a} pairs, {2**a} have S = T. Strict inclusion leaves {3**a-2**a}.")
    if key == "pigeonhole":
        loads = 2*a*b+c
        high = (loads+n-1)//n
        return (f"Distribute {loads} files across {n} servers, assigning each file once with no other restrictions. What is the smallest possible largest file count on any server?",
                high, "Compare the maximum load to the average.",
                f"The average is {loads}/{n}. Round up to {high}. Assigning files cyclically reaches that bound because any two loads differ by at most one.")
    if key == "counting-identities":
        return (f"Evaluate the sum of $k\\binom{{{n}}}{{k}}$ over k = 1 through {n}.",
                n*2**(n-1), "Interpret k as the number of ways to distinguish one selected item.",
                f"Each term counts subsets of size k with one distinguished member. Choose that member first in {n} ways, then include or exclude each remaining item, giving {n*2**(n-1)}.")
    if key == "overlap":
        end = 10*a+b*c
        both = end // (a*b//gcd(a,b))
        count = end//a + end//b - both
        return (f"How many integers from 1 through {end} are divisible by {a} or {b} or both?",
                count, "When is an integer counted by both divisibility tests?",
                f"First count {end//a} and {end//b} multiples. The {both} multiples of {a*b//gcd(a,b)} are counted twice. Subtract them once to get {count}.")
    if key == "adjacency":
        result = (n-1)*(n-2)
        return (f"In a directed graph on {n} vertices there is one arrow from each vertex to every other vertex, with no loops. For its adjacency matrix M, what is the first diagonal entry of $M^3$?",
                result, "The walk must return to the start in exactly three moves.",
                f"Choose any of {n-1} first stops. The second must differ from both the first stop and the start, leaving {n-2} choices. The return is forced, giving {result}.")
    if key == "graph-walks":
        x, y = 1, 1
        for _ in range(n-1):
            x, y = y, x+y
        return (f"Vertices are the integers from 0 to {n}. Moves add either 1 or 2 without passing {n}. How many walks start at zero and end at {n}, allowing any length?",
                y, "Split the walks by the length of their last jump.",
                f"Zero and one each have one route, counting the empty walk. Each next count is the sum of the previous two. The last two before the target are {y-x} and {x}, giving {y}.")
    if key == "euclid":
        x, y = a*c, b*c
        return (f"Two lamps flash together at time zero. Their periods are {x} and {y} seconds. At what positive time in seconds do they first flash together?",
                x*y//gcd(x,y), "The time must be a whole multiple of each period.",
                f"The periods have greatest common divisor {gcd(x,y)}. Divide their product by that common factor to get the least common multiple {x*y//gcd(x,y)}.")
    if key == "congruences":
        m, step = n*c, b*c
        d = gcd(step,m)
        return (f"For how many integers x from 0 to {m-1} does {step}x leave the same remainder as {step*b} on division by {m}?",
                d, "Find one solution, then determine the spacing between solutions.",
                f"One solution is {b}. A change in x must make {step} times the change divisible by {m}. Dividing out the common factor {d} gives spacing {m//d}, hence {d} solutions in this range.")
    if key == "polynomial-division":
        value = a**3-b*a+c
        return (f"Find the constant remainder when $x^3-{b}x+{c}$ is divided by $x-{a}$.",
                value, "Where does the entire quotient term vanish?",
                f"At x = {a} the divisor is zero, so the remainder equals the dividend there, {a**3} − {a*b} + {c} = {value}.")
    if key == "polynomial-gcd":
        value = (a+3)*2**min(b,c)
        return (f"Find the value at {a+2} of the monic gcd of $(x-{a})^{b}(x+1)$ and $(x-{a})^{c}(x+1)^{{{a}}}$.",
                value, "Compare multiplicities of each shared root.",
                f"The two factors are distinct. Their smaller exponents are {min(b,c)} and 1, so at {a+2} the product is {2**min(b,c)} × {a+3} = {value}.")
    if key == "limits":
        return (f"As (x,y) approaches (0,0) with x nonzero, find the limit of $\\sin({a*b}x)/x + {c}y$ with angles in radians.",
                a*b, "Separate the vanishing term and scale the argument of the sine.",
                f"The sine ratio is {a*b} times $\\sin(u)/u$ for $u={a*b}x$. That ratio tends to one as u tends to zero, and the y term tends to zero independently. The answer is {a*b}.")
    if key == "level-sets":
        return (f"At x = {a}, what positive y lies on the contour $x^2+{c}y^2={a*a+c*b*b}$?",
                b, "Rearrange for the square of y.",
                f"Subtract {a*a} and divide by {c}, giving $y^2={b*b}$. Choose the positive solution {b}.")
    if key == "chain-rule":
        return (f"At one point the gradient of f is ({a},{b}). A path passes through it with velocity ({c},−1). Find the instantaneous rate of change of f along this path, assuming differentiability.",
                a*c-b, "Keep the actual velocity when computing a rate per unit time.",
                f"Take the dot product of gradient and velocity. The two contributions give {a*c} − {b} = {a*c-b}.")
    if key == "taylor-error":
        bound = c*a**3
        return (f"A quadratic Taylor prediction from zero at x = {a} is {b}. The absolute third derivative is continuous and bounded by {6*c} throughout the segment. What lower endpoint does the standard remainder bound give for the true value?",
                b-bound, "Subtract the maximum absolute remainder from the model value.",
                f"The error bound is {6*c} × {a**3}/6 = {bound}. Subtract it from {b} to obtain {b-bound}.")
    if key == "curvature":
        value = a+2*b*c+2*c*c
        return (f"At the origin a smooth function has Hessian rows ({a},{b}) and ({b},2). For $g(t)=f(t,{c}t)$, compute $g''(0)$.",
                value, "Use the given velocity twice in the quadratic form.",
                f"The diagonal terms contribute {a} and {2*c*c}. The two mixed terms contribute {2*b*c}. The total is {value}, with no Taylor factor of one half.")
    if key == "flat-extrema":
        return (f"Find the global minimum value of $(x-{a}y^2)^2+{b}y^4$ for real x and $y\\ge {c}$.",
                b*c**4, "Can the square vanish at the smallest allowed y?",
                f"The first term is nonnegative. The second is at least {b*c**4}. Take y = {c} and x = {a*c*c} so the square vanishes, proving this lower bound is attained.")
    if key == "change-of-variables":
        return (f"The unit square in (u,v) maps to $(x,y)=({a}u+v,u-{b}v)$. Find the integral of the constant {c} over its image in the plane.",
                c*(a*b+1), "Account for the image area and ignore orientation.",
                f"The determinant is −{a*b+1}. Its magnitude scales the unit area. Multiplying by the constant gives {c*(a*b+1)}.")
    if key == "fields":
        return (f"Find the work of $F(x,y)=(y,0)$ around the straight segments from (0,0) to ({a},0), then ({a},{b}) and back to (0,0).",
                -a*b/2, "Track the signed horizontal motion on each segment.",
                f"Only the diagonal contributes since y is zero on the first leg and x is fixed on the second. The average y there is {b}/2 and horizontal displacement is −{a}. Work is {-a*b/2:g}.")
    if key == "potential-work":
        result = a*a*b+c*b
        return (f"Find the work along any smooth path from (0,0) to ({a},{b}) in the field $(2xy,x^2+{c})$.",
                result, "Integrate the first component in x and check the remaining derivative.",
                f"A potential is $x^2y+{c}y$, as differentiating verifies. The start gives zero and the endpoint gives {result}.")
    if key == "ode-modes":
        return (f"A scalar satisfies $y'={a*c}-{a}y$. If $y(\\ln 2)={b+c}$, find $y(0)$.",
                c+b*2**a, "Recover the earlier deviation from equilibrium.",
                f"The equilibrium is {c}. The offset decays by a factor of {2**a} over this time. The final offset {b} started at {b*2**a}, giving initial level {c+b*2**a}.")
    if key == "oscillators":
        return (f"In ${a}x''+d x'+{a*b*b}x=0$, which positive d makes the characteristic roots coincide?",
                2*a*b, "Set the discriminant to zero.",
                f"The discriminant is $d^2-{4*a*a*b*b}$. Its positive zero is {2*a*b}. Equivalently the characteristic polynomial there is ${a}(r+{b})^2$.")
    if key == "jordan-chains":
        return (f"Start at (1,{b}) and repeat $(x,y)\\mapsto(x+{a}y,y)$ exactly {n} times. What is the final first coordinate?",
                1+n*a*b, "Track which coordinate stays fixed.",
                f"The second coordinate remains {b}, so each step adds {a*b} to the first. After {n} steps that gives {1+n*a*b}. This linear growth comes from the coupling.")
    if key == "complex-roots":
        return (f"A monic real quadratic has root ${a}+{b}i$. Find its constant term.",
                a*a+b*b, "Determine the second root before multiplying.",
                f"The conjugate is also a root. Their product is {a*a} + {b*b} = {a*a+b*b}, the constant term.")
    if key == "fourier-modes":
        return (f"Two real sequences of length {n} have sums {a} and −{b}. What is the sum of their circular convolution using an ordinary sum of products with no scaling?",
                -a*b, "How often does each pair of input entries contribute across all output indices?",
                f"Each input pair appears once. Summing all products gives the product of sums, −{a*b}. This is also the zero-frequency product for an unnormalised DFT.")
    raise KeyError(key)
