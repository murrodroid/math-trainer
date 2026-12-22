"""Seeded proofs, inverse problems and changed assumptions for the foundations skills."""

from math import comb


def build(key, form, rng):
    if form not in (1, 2, 3):
        raise ValueError(f"Unknown form {form}")
    a, b = rng.randint(2, 13), rng.randint(2, 13)
    for group in (_reasoning, _counting, _algebra, _calculus, _fields, _systems):
        tasks = group(key, a, b)
        if tasks:
            return tasks[form - 1]
    raise KeyError(key)


def _reasoning(key, a, b):
    n = a + b
    if key == "logic-tables":
        return (
            (f"If a reading exceeds {a}, a light comes on. If the light comes on, a bell rings. The bell is silent. What can you deduce about the reading?",
             None, "Work backwards from the last rule.",
             f"A lit lamp would force sound, so it is off. A reading above {a} would force light. The reading is at most {a}, and equality is possible."),
            (f"In a row of {n} bits, a 1 forces the next bit to be 1 whenever a next bit exists. How many different rows obey the rule?",
             n+1, "After the first 1, how many choices remain?",
             f"All remaining bits must be 1. The initial run of zeros can have any length from 0 to {n}, including the whole row. That gives {n+1}."),
            (f"A reading above {a} always triggers a beep. A beep occurs. Can you infer the reading exceeds {a}? Give a rule change that would guarantee the inference.",
             None, "Could a timer trigger a beep too?",
             f"A timer beep at {a} would obey the rule and defeat the inference. Require that a beep occurs only if the reading exceeds {a}. Together the implications give equivalence."),
        )
    if key == "quantifiers":
        return (
            (f"Over the integers, does every x admit a y with y > x + {a}? What if y must be chosen first?",
             None, "For a fixed proposed y, you may choose x in response.",
             f"After x, use y = x + {a+1}. For a fixed y, take x = y. This would require y > y + {a}, which is impossible."),
            (f"Find the least integer radius r such that some integer c satisfies |x − c| ≤ r for every integer x from {a} through {a+2*b+1}.",
             b+1, "How far apart can the two extremes be for a given radius?",
             f"The extremes are {2*b+1} apart, so 2r ≥ {2*b+1} and r ≥ {b+1} for integers. The centre {a+b} works at that radius, including every interior point."),
            (f"Negate ‘There exists a real c such that every real x satisfies x² + {a} ≥ c’. Which statement is true?",
             None, "Pass the negation through both quantifiers and then the inequality.",
             f"The negation says every real c admits a real x with x² + {a} < c. The original holds by choosing c = {a}, since squares are nonnegative."),
        )
    if key == "counterexamples":
        return (
            (f"For all real x and y, does x² < y² imply x + {a} < y + {a}? Defend your verdict.",
             None, "What information about y disappears on squaring?",
             f"Take x = 0 and y = −{a}. Then 0 < {a*a} but the proposed conclusion reads {a} < 0. A single such pair refutes the claim."),
            (f"Find the smallest positive integer k refuting the claim that k² ≤ {a}(k + 1) for every positive integer k.",
             a+1, "For which k is k² already bounded by the first term on the right?",
             f"For k ≤ {a}, k² ≤ {a}k. At k = {a+1}, the two sides are {(a+1)**2} and {a*(a+2)}. The claim fails here for the first time."),
            (f"A proof of ‘xy = {a}x implies y = {a}’ cancels x over the reals. Test the claim and give a sufficient repair.",
             None, "Which inputs make that division undefined?",
             f"At x = y = 0 the premise holds and y differs from {a}. Requiring x ≠ 0 permits division. Equivalently, the original premise gives x = 0 or y = {a}."),
        )
    if key == "functions-and-sets":
        return (
            (f"For f(x) = (x − {a})² on the reals, can images of disjoint sets overlap? Prove your answer.",
             None, "Compare inputs on opposite sides of the vertex.",
             f"The singletons containing {a-1} and {a+1} are disjoint. Both images contain exactly 1. The function identifies inputs equally far from {a}."),
            (f"A function maps the integers 1 through {a*b} to their remainders on division by {a}. How many inputs map into the set {{0, 1}}?",
             2*b, "Divide the domain into consecutive blocks of equal length.",
             f"Each block of {a} inputs contains every remainder once, including 0 and 1. There are {b} blocks, so the preimage has size {2*b}."),
            (f"The map x ↦ {a}x + {b} acts from the integers to the integers. Does changing both sets to the reals affect invertibility?",
             None, "Solve for x given an arbitrary output y.",
             f"The only possible input is (y − {b})/{a}. At y = {b+1} this fails to be an integer. It is a unique real input for every real y, so the real map is invertible."),
        )
    if key == "infinite-lists":
        return (
            (f"Can a list indexed by positive integers cover all infinite binary streams formed by repeating a block of length {a}? What if any positive block length is allowed?",
             None, "Count possible starting blocks for each period.",
             f"A block of length {a} determines the stream, giving {2**a} possibilities including shorter repeating patterns. List blocks by increasing length for arbitrary periods. Every periodic stream occurs, possibly repeatedly."),
            (f"List integers 0, 1, −1, 2, −2, … with 0 in position 1. Which integer occupies position {a*b}?",
             a*b//2 if a*b % 2 == 0 else -(a*b//2), "Group the entries after zero into pairs.",
             f"Positive k occurs at 2k and its negative at 2k + 1. Position {a*b} belongs to pair {a*b//2} and gives {a*b//2 if a*b%2 == 0 else -(a*b//2)}."),
            (f"The first {a} bits of an infinite binary stream must be ones. All later bits are free. Could one stream per positive integer cover all allowed streams? Give a construction or obstruction.",
             None, "Which coordinates can still be changed freely?",
             f"Keep the first {a} ones. For each k ≥ 1, set bit k + {a} opposite to that bit of stream k in the proposed list. The resulting legal stream differs from every listed one."),
        )
    if key == "induction":
        return (
            (f"Suppose P({a}) is true and P(k) implies P(k + 2) for every integer k ≥ {a}. Which later indices are guaranteed?",
             None, "Can truth propagate between the two parities?",
             f"Repeated steps reach exactly {a} + 2j for integers j ≥ 0. The predicate ‘k has the parity of {a}’ satisfies both assumptions while missing every other index."),
            (f"For every integer n ≥ 1, the sum of the first n positive multiples of {2*a} equals c n(n + 1). Find c and check the step on paper.",
             a, "Compare what each expression gains when n increases by one.",
             f"At n = 1, 2c = {2*a}, so c = {a}. The proposed sum gains {a}(n + 1)((n + 2) − n) = {2*a}(n + 1), exactly the next term."),
            (f"Start at u₀ = {a}. At each step square the current integer and add {b}. Does every term have the starting parity? Prove a pattern for all steps.",
             None, "Compare the parity of an integer with that of its square.",
             f"Every integer k has the parity of k² because k(k − 1) is even. Starting from {a}, " +
             (f"adding the odd number {b} after squaring flips parity each time. It alternates, returning to the starting parity exactly at even steps."
              if b % 2 else f"adding the even number {b} after squaring preserves parity at each step. Induction therefore gives the starting parity for every term.")),
        )


def _counting(key, a, b):
    n = a + b
    if key == "recursive-trees":
        return (
            (f"Each node in a finite rooted tree has at most {a} children. Prove an upper bound on the number of nodes at depth {b} and show it is sharp. The root has depth zero.",
             None, "Compare each level with the one before it.",
             f"Depth zero contains one node. Each level has at most {a} times as many as its predecessor, hence the bound is ${a}^{{{b}}}$. Giving every earlier node exactly {a} children attains it."),
            (f"Starting with one root, give every node at depth less than {a} two children and stop at depth {a}. Counting the root at depth zero, how many nodes are there in total?",
             2**(a+1)-1, "The size of each new level doubles.",
             f"Sum 1 + 2 + … + {2**a}. Doubling the sum and subtracting the original cancels all but {2**(a+1)} − 1, giving {2**(a+1)-1}."),
            (f"A root points to {a} intermediate nodes. Each points to the same {b} terminal nodes. Why might a recursive leaf count be misleading? Compare paths with distinct terminals.",
             None, "Do the child substructures have disjoint leaves?",
             f"Each of {a} parents contributes {b} paths, giving {a*b}. Every terminal appears once per parent, so there are only {b} distinct terminals. Shared children violate the tree assumption."),
        )
    if key == "relations":
        return (
            (f"On the integers let x relate to y if x − y is a multiple of {a}. Prove that this partitions the integers and describe the groups.",
             None, "Which feature of an integer stays fixed after adding a multiple?",
             f"Writing each integer as {a}q + r with 0 ≤ r < {a} gives a unique remainder. Two integers are related exactly when their remainders agree. The {a} nonempty remainder classes are disjoint and exhaustive."),
            (f"On integers 1 through {a*b}, write xRy when x divides y. How many y satisfy {a}Ry while yR{a} is false?",
             b-1, "Which positive integers divide each other in both directions?",
             f"The multiples of {a} are {a}k for k = 1 through {b}. Only the first divides {a} in return, leaving {b-1}."),
            (f"On the integers order x before or equal to y when |x| ≤ |y|. Does this give a partial order? Would restricting to integers ≥ {a} help?",
             None, "Check the consequence of comparing in both directions.",
             f"Both directions hold for {a} and −{a}, yet these differ. Antisymmetry fails. On integers ≥ {a}, absolute value equals the input, giving the usual reflexive, antisymmetric, transitive order."),
        )
    if key == "pigeonhole":
        return (
            (f"Choose {a+1} distinct integers from 1 through {2*a}. Must two chosen numbers sum to {2*a+1}? Prove your answer.",
             None, "Pair the smallest number with the largest and continue inward.",
             f"The {a} complementary pairs are disjoint and exhaust the set. Taking at most one per pair would allow just {a} choices, so some pair is complete."),
            (f"Draw points with two integer coordinates, each from 0 through {a-1}. Repeats are allowed. How many draws first guarantee some point appears at least twice?",
             a*a+1, "Count possible coordinate pairs and exhibit a longest collision-free list.",
             f"Both coordinates have {a} choices, giving {a*a} possible points. Listing each once avoids repetition. Draw {a*a+1} must repeat one."),
            (f"Distribute {a*b+1} tokens freely among {a} boxes. A manager claims box 1 must contain at least {b+1} tokens. Assess the claim and give the strongest guaranteed minimum for box 1.",
             None, "Does a lower bound for the busiest box identify it?",
             f"Box 1 can be empty because all tokens can go in box 2. Hence its guaranteed minimum is zero. Some box must exceed {b} since {a} boxes holding at most {b} fit only {a*b}."),
        )
    if key == "counting-identities":
        return (
            (f"From {n+a} labels, explain without factorials why there are equally many subsets of size {a} and size {n}.",
             None, "Record which labels were left out.",
             f"Complementation takes a size-{a} selection to its {n} omitted labels. Taking the complement again recovers the selection, pairing the two collections one to one."),
            (f"Two disjoint groups each have {a} people. Sum, over k from 0 to {a}, the number of ways to choose a team of {a} with exactly k from the first group. Find the total.",
             comb(2*a, a), "How many times does a particular team occur in the sum?",
             f"Each team fixes its own k and occurs once. Choose any {a} of the {2*a} people. The count is ({2*a})!/({a}!)² = {comb(2*a,a)}."),
            (f"A list records {a} different names from {n} in order. A colleague divides the list count by {a}! to count teams with the first name retained as captain. Is this valid?",
             None, "Which permutations preserve the captain?",
             f"For a fixed team and captain only the {a-1} other names can be permuted. Divide by ({a-1})! instead. Dividing by {a}! undercounts by a factor of {a}."),
        )
    if key == "overlap":
        return (
            (f"Of {2*n} trials, tests A and B each flag {n+a}. Could their flagged sets be disjoint? Give the sharp minimum overlap.",
             None, "Compare total flags with the largest possible union.",
             f"There are {2*n+2*a} flags and at most {2*n} flagged trials. At least {2*a} trials receive both flags. Put {2*a} in both and {b} in each single-test group to attain this bound."),
            (f"Tests A and B flag {n} and {2*b} samples respectively. Exactly {n} samples are flagged by only one test. How many receive both flags?",
             b, "How many flags does each doubly flagged sample contribute?",
             f"Total flags are {n+2*b}. Removing {n} single flags leaves {2*b} flags in pairs, so {b} samples receive both."),
            (f"Among three clubs, {a} people belong to exactly two and {b} to all three. What does adding the three pairwise intersection sizes count? Explain the overcount relative to membership in at least two.",
             None, "Follow one member of all three clubs.",
             f"Each two-club member contributes once. Each three-club member contributes three times, once per pair. The sum is {a+3*b} versus {n} members, an excess of {2*b}."),
        )
    if key == "adjacency":
        return (
            (f"For the adjacency matrix M of a simple undirected graph, a row contains {a} ones. Explain the diagonal entry of M² for this vertex. Must it count triangles?",
             None, "Where can a two-edge return go first?",
             f"Each of the {a} neighbours gives one way out and straight back. Thus the entry is {a}. A star with that centre has the same entry and no triangles."),
            (f"In a simple undirected graph with adjacency matrix M, the diagonal entries of M² sum to {2*a*b}. How many edges are there?",
             a*b, "How many length-two returns does one edge support?",
             f"Each two-step return traverses one edge in both directions. Each edge supports two such walks, one per starting endpoint. Halve {2*a*b} to get {a*b}."),
            (f"With sources as rows, a directed graph has {a} arrows out of P and {b} into P. After transposing its adjacency matrix, what is the row sum at P? What happens to walks?",
             None, "Read the new row as an old column.",
             f"The old column sums to {b}. Transposition reverses every arrow. Each walk corresponds to one of the same length traversed in reverse between the swapped endpoints."),
        )
    if key == "graph-walks":
        return (
            (f"In a graph split into red and blue vertices every edge joins opposite colours. Can a walk of {n} edges that starts red end red? Give an example or obstruction.",
             None, "Track the colour after each pair of steps.",
             f"Each step switches colour. After {n} steps the colour must be " +
             ("blue, ruling out red." if n % 2 else "red. Traversing one undirected edge back and forth suffices.")),
            (f"Starting at (0,0), each step moves one unit east or north. How many walks reach ({a},{b})?",
             comb(n, a), "Which positions in the step sequence specify a walk uniquely?",
             f"Every walk uses {a} east and {b} north steps. Choose {a} positions for east among {n}, forcing the rest. The count is {n}!/({a}! × {b}!) = {comb(n,a)}."),
            (f"In each of {a} rounds a walker at any integer may stay or move one unit right. Starting at zero, compare the number of walks with the number of possible endpoints.",
             None, "Several step orders can give the same total displacement.",
             f"Two choices each round give {2**a} walks. Endpoints depend only on how many right moves occurred. Every count from 0 through {a} works, giving {a+1} endpoints."),
        )


def _algebra(key, a, b):
    if key == "euclid":
        return (
            (f"Can two consecutive integers beginning at {a*b} share a factor larger than one? Extend your argument to any consecutive pair.",
             None, "A shared divisor divides every difference.",
             f"A shared factor of {a*b} and {a*b+1} must divide 1. This leaves 1 as the only positive choice. The same subtraction works for k and k + 1."),
            (f"Two positive integers have greatest common divisor {a} and least common multiple {a*b*(b+1)}. One integer is {a*b}. Find the other.",
             a*(b+1), "Compare the product with the product of the greatest divisor and least multiple.",
             f"Each prime exponent in the product equals the sum of its smaller and larger exponents. Thus the missing integer is {a} × {a*b*(b+1)} / {a*b} = {a*(b+1)}. Removing {a} leaves consecutive, coprime factors."),
            (f"Suppose {a} divides the product {a-1}k for an integer k. Must it divide k? What if the multiplier is {a} instead?",
             None, "Try subtracting the given product from a known multiple.",
             f"Subtract {a-1}k from {a}k to obtain k, so divisibility follows. With multiplier {a} the premise holds for every k, including k = 1, which fails the conclusion."),
        )
    if key == "congruences":
        return (
            (f"An integer x leaves remainder {a} on division by {a+b}. Explain why replacing x by {a} before squaring preserves the remainder of the square.",
             None, "Compare the two squares by factoring their difference.",
             f"The difference x² − {a*a} equals (x − {a})(x + {a}). The first factor is divisible by {a+b}, so the squares have the same remainder."),
            (f"Find the least positive integer x such that {a}x gives remainder 1 on division by {a*b-1}.",
             b, "What is the first multiple of the modulus whose successor is divisible by the coefficient?",
             f"The first possible product above 1 is {a*b-1} + 1 = {a*b}. This equals {a} × {b}, so x = {b}. Smaller positive products lie strictly between 1 and {a*b}."),
            (f"Can you always cancel {a} from {a}x ≡ {a}y modulo {a*b} while keeping that modulus? Find the exact condition on x − y for integers x,y.",
             None, "Write divisibility of the difference explicitly.",
             f"{a}(x − y) must equal {a*b}k for an integer k. This is equivalent to x − y = {b}k. The difference {b} works even though it is nonzero modulo {a*b}."),
        )
    if key == "polynomial-division":
        return (
            (f"A real polynomial p satisfies p({a}) = 0. Does this guarantee zero remainder upon division by (x − {a})²? Give a precise additional test.",
             None, "Write p as one known factor times a polynomial q.",
             f"Take p(x) = x − {a} as a counterexample. In general p(x) = (x − {a})q(x), so p′({a}) = q({a}). The second factor occurs exactly if this derivative vanishes."),
            (f"Dividing x³ + cx² + {a}x + {b} by x + {a} gives a quotient with x coefficient {b}. Find c.",
             a+b, "Rebuild the dividend from the quotient, divisor and a constant remainder.",
             f"The quotient starts with x² + {b}x. Multiplying by x + {a} gives x² coefficient {b} + {a} = {a+b}. No constant in the quotient or remainder can change it, so c = {a+b}."),
            (f"Real polynomials satisfy p(x) = (x² + 1)q(x) + {a}x² + {b}. How should q and the reported remainder be adjusted to give a valid division?",
             None, "Remove another multiple of the divisor.",
             f"Write the reported term as {a}(x² + 1) + ({b-a}). Use quotient q(x) + {a} and remainder {b-a}. The remainder is now zero or of degree below two."),
        )
    if key == "polynomial-gcd":
        return (
            (f"Real polynomials f and g share a nonconstant factor. Could f − {a}xg be the constant {b}? Justify your answer.",
             None, "Which divisibility relation survives the subtraction?",
             f"Every common divisor also divides f − {a}xg. A nonconstant polynomial cannot divide the nonzero constant {b}, since a nonzero product has degree at least that of each factor."),
            (f"For which c do the real polynomials x − {a} and x² + {b}x + c have a nonconstant gcd?",
             -a*(a+b), "What is the only possible common monic factor of positive degree?",
             f"The factor must be x − {a}. Plugging {a} into the quadratic gives {a*a} + {a*b} + c = 0, so c = −{a*(a+b)}. The other factor is x + {a+b}."),
            (f"Two nonzero real polynomials have monic gcd x − {a}. Multiply both by {b}(x + 1). What is the new monic gcd and why?",
             None, "Consider multiplicities in both polynomials and the leading coefficient.",
             f"The common multiplicity of x + 1 rises by one. All other factor multiplicities in the gcd stay fixed. The nonzero scalar {b} disappears on making it monic, giving (x − {a})(x + 1)."),
        )


def _calculus(key, a, b):
    if key == "limits":
        return (
            (f"How small must the positive distance from (x,y) to zero be to guarantee {a}|xy| < 1? Give a sufficient radius with justification.",
             None, "Bound each coordinate by the distance.",
             f"With r the distance, both |x| and |y| are at most r. Then {a}|xy| ≤ {a}r² < 1 for r < 1/√{a}. Any radius with a valid uniform estimate works."),
            (f"Find the limit of (√({a*a} + {2*a*b}x) − {a})/x as real x tends to zero.",
             b, "Can a product remove the subtraction of nearly equal quantities?",
             f"Multiply numerator and denominator by √({a*a} + {2*a*b}x) + {a}. After cancelling x the numerator is {2*a*b} and the denominator tends to {2*a}, giving {b}."),
            (f"A function equals {a} + x² + y² away from the origin. At the origin set its value to {b}. Determine the limit there and decide continuity.",
             None, "Check separately what happens nearby and at the point.",
             f"The squared distance tends to zero, so the limit is {a}. The assigned value {b} " +
             ("equals that limit, giving continuity." if a == b else "differs from it, so the function is discontinuous there.")),
        )
    if key == "level-sets":
        return (
            (f"Describe the real contours xy = {a} and xy = −{a}. Can one move continuously between the two branches of the positive contour while staying on it?",
             None, "Consider the signs of both coordinates and the coordinate axes.",
             f"The positive hyperbola has branches in quadrants I and III. The negative one lies in II and IV. Connecting the positive branches would force x through zero, impossible when xy = {a}."),
            (f"The tangent to x² + y² = {a*a+a*a*b} at ({a}, {a}√{b}) crosses the x-axis. Find its x-coordinate there.",
             a*(b+1), "Which vector is perpendicular to a circle's tangent?",
             f"The radius is normal, so the tangent satisfies {a}x + {a}√{b} y = {a*a*(b+1)}. With y = 0 this gives x = {a*(b+1)}."),
            (f"The gradient of x² + {a}y² vanishes at the origin. Does its zero contour have a tangent line there? Compare with the zero contour of x² − {a}y².",
             None, "Solve each zero equation before trying to divide by a partial derivative.",
             f"The positive sum vanishes only at the origin, leaving no curve to follow. The difference vanishes on the two crossing lines x = ±√{a} y. Neither gives a unique contour tangent there."),
        )
    if key == "chain-rule":
        return (
            (f"A smooth real function f has f′(0) = {a}. For g(t) = f(t²), a student predicts g′(0) = {a}. Assess this and find g″(0).",
             None, "Track the speed of the inner input at zero.",
             f"g′(t) = 2t f′(t²), giving zero at t = 0. Differentiate again to get 2f′(t²) + 4t² f″(t²). At zero this is {2*a}."),
            (f"A differentiable scalar function f satisfies f′({a}) = {b}. A differentiable signal u has u(0) = {a}, and f(u(t)) has slope {a*b+b} at zero. Find u′(0).",
             a+1, "Which two local slopes combine into the reported slope?",
             f"The slope is f′(u(0))u′(0) = {b}u′(0). Dividing {a*b+b} by {b} gives {a+1}."),
            (f"Along y = {a}x a report uses only the x partial derivative of F(x,y) = x + {b}y to predict change per unit x. Explain what it misses.",
             None, "Is the second coordinate held fixed?",
             f"The partial derivative gives 1. Along the line, y changes by {a} per unit x, contributing another {a*b}. Substitution gives F(x,{a}x) = {a*b+1}x, confirming the full slope."),
        )
    if key == "taylor-error":
        return (
            (f"A smooth function has f(0) = f′(0) = 0. Can those data certify that the tangent prediction at x = 1 errs by at most {a}? Explain.",
             None, "Try changing the quadratic coefficient while fixing both data.",
             f"The tangent predicts zero. The function f(x) = {a+1}x² matches both data but gives error {a+1}. A bound controlling curvature along the step could give a guarantee."),
            (f"A smooth function differs from its tangent at zero by {a*b*b} in absolute value at x = {b}. What is the smallest possible maximum of |f″| on that segment?",
             2*a, "Use the tangent remainder, then look for an example attaining equality.",
             f"With maximum M the error is at most M × {b*b}/2, requiring M ≥ {2*a}. The quadratic f(x) = {a}x² attains the stated error with constant second derivative {2*a}."),
            (f"Throughout [0,1] a smooth function satisfies −{a+b} ≤ f″(x) ≤ −{a}. Does its tangent at zero overestimate or underestimate f(1)? Bound the gap.",
             None, "Keep the sign when expressing the second-order remainder.",
             f"The true value minus the tangent prediction is f″(ξ)/2 for some interior ξ. It lies between −{a+b}/2 and −{a}/2. The tangent overestimates by between {a}/2 and {a+b}/2."),
        )
    if key == "curvature":
        return (
            (f"A smooth cost has gradient ({a},0) and Hessian {b}I at the origin. Can it have an unconstrained local minimum there? Justify.",
             None, "Which term controls a sufficiently small step along the negative x-axis?",
             f"At (−t,0) the leading change is −{a}t while the quadratic term is {b}t²/2. For small positive t the linear term dominates, so the cost falls."),
            (f"At a point a smooth function has a Hessian with diagonal entries {a*a}, {b*b} and both off-diagonal entries c. Find the largest c for which every directional second derivative there is nonnegative.",
             a*b, "What must happen to the determinant at the upper boundary?",
             f"With a positive first diagonal entry the condition is a nonnegative determinant, {a*a*b*b} − c² ≥ 0. At the upper endpoint {a*b} the quadratic form is ({a}x + {b}y)²."),
            (f"A smooth loss has a stationary point at the origin with Hessian diag(−{a},{b}). What can you conclude about the origin when only points (t,t) are allowed?",
             None, "Evaluate the second derivative on the allowed direction.",
             f"The restricted slope vanishes and its second derivative is {b} − {a} = {b-a}. " +
             ("This gives a strict local minimum." if b > a else "This gives a strict local maximum." if b < a
              else f"Higher terms decide. The quadratic {a}(y² − x²)/2 vanishes on the line. Adding ±x⁴ keeps the given data but gives opposite strict extrema there.")),
        )
    if key == "flat-extrema":
        return (
            (f"Classify the origin for f(x,y) = x² + {a}y⁴ and for g(x,y) = x² + {a}y³. Explain why the Hessians agree.",
             None, "Inspect both signs on the y-axis.",
             f"Both Hessians at zero are diag(2,0), since the higher powers lose two degrees. The even term makes f strictly positive off zero, giving a strict minimum. The odd term changes sign, so g has a saddle."),
            (f"For f(x,y) = {b}x² + y⁴ − {2*a}y² on the plane, find the global minimum value.",
             -a*a, "Treat y² as a nonnegative variable and complete a square.",
             f"Rewrite as {b}x² + (y² − {a})² − {a*a}. Both squares vanish at x = 0 and y = ±√{a}, attaining −{a*a}."),
            (f"Does f(x,y) = (x − {a}y)⁴ have a strict local minimum at zero? What changes if you add {b}y⁶?",
             None, "Identify all points where each nonnegative term vanishes.",
             f"The original vanishes on the whole line x = {a}y, so the minimum is non-strict. The new term vanishes only for y = 0. Joint equality then forces x = 0, making the minimum strict."),
        )
    if key == "change-of-variables":
        return (
            (f"Map −{a} ≤ u ≤ {a}, 0 ≤ v ≤ 1 by (x,y) = (u²,v). Why does integrating |2u| over this rectangle overstate the area of its image?",
             None, "How many preimages does a point with positive x have?",
             f"Both signs of √x give the same point. Each half covers the whole rectangle of area {a*a}, so the integral gives {2*a*a}. Restricting to u ≥ 0 counts it once."),
            (f"Map 0 ≤ u,v ≤ 1 by x = {2*a}u, y = {b}v. Find the integral of x over the image with respect to area.",
             2*a*a*b, "Transform the integrand as well as the area element.",
             f"The area factor is {2*a*b}. The integrand {2*a}u averages {a} on the unit square. Their product gives {2*a*a*b}."),
            (f"Under the shear x = u + {a}v, y = v, describe the preimage of 0 ≤ x ≤ {b}, 0 ≤ y ≤ 1. Does preserving area preserve rectangular bounds?",
             None, "Solve for u while keeping v fixed.",
             f"The bounds are 0 ≤ v ≤ 1 and −{a}v ≤ u ≤ {b} − {a}v. The determinant is one, yet the two sloping sides make this a parallelogram with v-dependent horizontal limits."),
        )


def _fields(key, a, b):
    if key == "fields":
        return (
            (f"On the circle of radius {a} centred at zero, compare the work of F(x,y) = (x,y) on one circuit with its outward flux across the circle.",
             None, "Compare the field with the tangent and unit normal.",
             f"The field is radial, so the tangential component vanishes and work is zero. Its outward component is {a} everywhere. Multiplying by circumference {2*a}π gives flux {2*a*a}π."),
            (f"Compute the outward flux of F(x,y) = (x,2y) across the boundary of [0,{a}] × [0,{b}].",
             3*a*b, "Determine the normal component on each of the four sides.",
             f"The left and bottom contribute zero. On the right the normal component is {a} over length {b}. On top it is {2*b} over length {a}. The total is {3*a*b}."),
            (f"An exposure integral accumulates x per unit length along the segment from (0,0) to ({a},0). Compare traversals x = {a}t and x = {a}t² for 0 ≤ t ≤ 1.",
             None, "Which factor converts a time increment to distance travelled?",
             f"The speeds are {a} and {2*a}t. The time integrands are thus {a*a}t and {2*a*a}t³. Both integrate to {a*a}/2 because each traversal covers the same segment once."),
        )
    if key == "potential-work":
        return (
            (f"On the plane a field is the gradient of both U and V. If U(0,0) − V(0,0) = {a}, what can be said about their difference at ({b},1)?",
             None, "Follow a straight segment between the two points.",
             f"The gradient of U − V vanishes everywhere. Its derivative along the segment is zero, so the difference stays {a}. This applies to every endpoint in the plane."),
            (f"Find c making F(x,y) = ({a}xy, cx² + {b}y) the gradient of a scalar function on the whole plane.",
             a/2, "Differentiate the two components with respect to the opposite variables.",
             f"The cross derivatives must agree, giving {a}x = 2cx everywhere, so c = {a/2:g}. The function ({a}x²y + {b}y²)/2 has precisely that gradient."),
            (f"A smooth field on the punctured plane has equal cross derivatives everywhere in that domain. Its work around the unit circle is {a}. Could it have a single-valued potential there? Explain.",
             None, "Consider the difference of potential values after one circuit.",
             f"No. A potential difference would vanish because start and end coincide, contradicting work {a}. The missing origin prevents relying on the equal-derivatives test alone throughout this domain."),
        )


def _systems(key, a, b):
    if key == "ode-modes":
        return (
            (f"For x′ = −{a}x and y′ = {b}y, identify exactly the initial points whose trajectories approach zero as time tends to infinity.",
             None, "Separate the two independent components.",
             f"The x component decays as exp(−{a}t) times its initial value. The y component grows in magnitude as exp({b}t) unless initially zero. Exactly the x-axis converges."),
            (f"The equation y′ = −ky starts at y(0) = {2**a} and reaches 1 at time ln 2. Find k.",
             a, "Express the surviving fraction as an exponential.",
             f"The value at ln 2 is {2**a} times 2 raised to −k. It equals one exactly for k = {a}, since {2**a} is 2 raised to {a}."),
            (f"In y′ = {a}({b} − y), reverse the sign of the whole right side. Does this change the equilibrium or its stability?",
             None, "Write the equation for the offset from equilibrium.",
             f"Both equations vanish at y = {b}. The offset originally decays by exp(−{a}t). After the sign reversal it scales by exp({a}t), making the same equilibrium unstable."),
        )
    if key == "oscillators":
        return (
            (f"For x″ + {a}x′ + {b}x = 0, can a nonconstant solution repeat periodically? Justify using energy or the characteristic roots.",
             None, "Track the derivative of (x′² + spring constant × x²)/2.",
             f"The derivative of (x′² + {b}x²)/2 is x′(x″ + {b}x) = −{a}x′². Over a period this would integrate to zero, forcing continuous velocity to vanish throughout."),
            (f"For x″ + kx = 0, a nonzero solution has least positive period 2π/{a}. Find k.",
             a*a, "Relate one full turn in phase to elapsed time.",
             f"Only positive k gives a nonconstant periodic mode. Its angular frequency √k times 2π/{a} must equal 2π for the first return of the full state. Thus k = {a*a}."),
            (f"For x″ + {a*a}x = cos({a}t), could a trial x = C cos({a}t) work? Show how to get a particular solution.",
             None, "Test a sine multiplied by time to break the cancellation.",
             f"Any constant multiple of that cosine gives zero on the left. For x = t sin({a}t) the terms proportional to t cancel and leave {2*a} cos({a}t). Divide the trial by {2*a}."),
        )
    if key == "jordan-chains":
        return (
            (f"For a linear operator N on a real vector space, Nv₁ = 0, Nv₂ = {a}v₁ and Nv₃ = v₂ with v₁ nonzero. Explain why these three vectors are independent.",
             None, "Apply powers of N to a proposed zero combination.",
             f"Applying N² leaves only the third coefficient times {a}v₁, forcing that coefficient to vanish. Applying N then forces the second to vanish. Since v₁ is nonzero the first must vanish too."),
            (f"Let A = {a}I + N for a nonzero real matrix N with N² = 0. Find the coefficient of N in A³ when written using I and N.",
             3*a*a, "In the product of three factors, how many terms can contain exactly one N?",
             f"All terms containing two or more copies of N vanish. There are three possible positions for a single N, each contributing {a*a}N. The coefficient is {3*a*a}."),
            (f"For A = {a}I + N with N² = 0 and Nv ≠ 0, a student proposes x(t) = exp({a}t)v for x′ = Ax, x(0) = v. Diagnose and repair the formula.",
             None, "Divide out the common exponential and solve for the remaining factor.",
             f"The proposed derivative misses exp({a}t)Nv. For x = exp({a}t)z the equation becomes z′ = Nz. Take z = v + tNv, since Nz = Nv by N² = 0. This also gives x(0) = v."),
        )
    if key == "complex-roots":
        return (
            (f"Nonzero complex numbers z and w satisfy $z^{{{a}}}=w^{{{a}}}$. Must they coincide? Describe all possible ratios z/w.",
             None, "Consider the magnitude and argument of the quotient.",
             f"The ratio raised to {a} is 1. Its magnitude is one and its angle is 2πk/{a} for k = 0 through {a-1}. Any such ratio works, including values other than 1."),
            (f"The reciprocal of {a} + {b}i equals (u + vi)/{a*a+b*b} for real u and v. Find v.",
             -b, "Which multiplier makes the denominator real?",
             f"Multiplying by the conjugate gives denominator {a*a} + {b*b} = {a*a+b*b} and numerator {a} − {b}i. Thus v = −{b}."),
            (f"Over the complex numbers compare the distinct roots and multiplicities of $z^{{{a}}}=1$ and $z^{{{a}}}=0$.",
             None, "Check when the polynomial and its derivative can vanish together.",
             f"The first polynomial has {a} roots counting multiplicity. Its derivative vanishes only at zero, which is not a root, so all are distinct. The second has just zero with multiplicity {a}."),
        )
    if key == "fourier-modes":
        return (
            (f"For integer sample indices j, compare the sequences cos(2πj/{a}) and cos(2π({a+1})j/{a}). Can their sampled values distinguish the frequencies?",
             None, "Subtract the angles at an arbitrary integer index.",
             f"The difference is 2πj, a whole number of turns. Both sequences coincide at every integer despite the frequency change. Between samples the continuous cosines can differ."),
            (f"A real sequence of length {2*a} has unnormalised DFT X with $X_0={2*a+b}$ and $X_{{{a}}}={2*a-b}$. Indices start at zero. Find the sum of the odd-index samples.",
             b, "What weight does the half-length frequency give to each odd index?",
             f"X₀ adds all entries. At frequency {a} the weights alternate +1 and −1 because the phase changes by π. Subtracting gives twice the odd sum, {2*a+b} − ({2*a-b}) = {2*b}, so the sum is {b}."),
            (f"A real sequence has length {2*a+b}. Its unnormalised DFT coefficient at index {a} is 1 + {b}i. Identify a different coefficient forced by these data and explain why. Use indices starting at zero.",
             None, "Which frequency reverses every phase modulo a full turn?",
             f"Index {a+b} equals the length minus {a}. Its exponential weights are the conjugates of those at {a}. Since samples are real, conjugation passes through the sum, giving 1 − {b}i."),
        )
