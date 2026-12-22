"""Construct small reproducible problems from admissible integer data.

Each skill has a calculation, a diagnosis, a changed or inverse calculation,
a proof or contrast, and a separate application. The last is held back by
the caller. Paper tasks use None for the numeric answer.
"""

from random import Random


def _vectors(a, b, c):
    u, v = f"({a},{b})", f"({c},-1)"
    dot = a*c-b
    return (
        (f"A robot moves by ${u}$, then by ${a}$ times ${v}$. What is the squared distance from its start?",
         (a+a*c)**2+(b-a)**2, "Combine displacements before measuring.",
         f"The final displacement is $({a+a*c},{b-a})$. Squaring both components and adding gives "
         f"${(a+a*c)**2+(b-a)**2}$. This measures the endpoint, independent of the order."),
        (f"A force ${u}$ acts through displacement ${v}$. Can you tell from the two positive first entries "
         "whether the force does positive work? Determine the sign here.", None,
         "Can the second component cancel the first contribution?",
         f"Work is the dot product ${a}({c})-{b}={dot}$, so it is "
         f"{'positive' if dot>0 else 'negative' if dot<0 else 'zero'}. Both component products matter."),
        (f"Find $t$ so that $(t,{b})$ has dot product ${a*c+b}$ with $({c},1)$.",
         a, "Separate the contribution from the known component.",
         f"Subtract ${b}$ and divide by ${c}$. The result ${a}$ gives ${a*c}+{b}={a*c+b}$."),
        (f"Two nonzero moves have lengths ${a}$ and ${b}$. Prove the largest possible final distance "
         "from the start and describe every way to attain it.", None, "Compare the angle between the moves.",
         f"For angle $\\theta$ between moves the squared distance is ${a*a+b*b}+{2*a*b}\\cos\\theta$. "
         f"Cosine reaches one exactly for aligned moves in the same direction. The maximum distance is ${a+b}$. "
         "The triangle inequality with its equality case gives the same result."),
        (f"A warehouse trolley starts at $({a},{b})$ metres. In each of ${c}$ seconds it moves "
         f"2 m east and 1 m south. East and north are positive. Report the squared length of the shortest "
         "straight return to the origin in square metres.", (a+2*c)**2+(b-c)**2,
         "Which position would the return start from?",
         f"After motion the trolley is at $({a+2*c},{b-c})$. Negating these coordinates returns it to zero. "
         f"The two squared components sum to ${(a+2*c)**2+(b-c)**2}$."),
    )


def _span(a, b, c):
    p, q = f"(1,0,{a})", f"(0,1,{b})"
    z = a*c+b
    offset = c % 2
    return (
        (f"For what $z$ does $({c},1,z)$ belong to the span of ${p}$ and ${q}$?",
         z, "The first two coordinates determine the weights.",
         f"The weights must be ${c}$ and 1. Their third coordinates give ${a}({c})+{b}={z}$."),
        (f"Can the three vectors ${p}$, ${q}$ and $({c},1,{z+offset})$ generate all real triples? Justify.",
         None, "Remove the part of the last vector accounted for by its first two entries.",
         f"Subtract ${c}$ copies of the first vector and one of the second. The remainder is $(0,0,{offset})$. "
         + ("This supplies the missing axis, so all triples are possible." if offset else
            "The third adds nothing. The first two generate only a plane.")),
        (f"The span of $(1,t)$ and $({a},{a*b})$ has dimension one. Find $t$.", b,
         "Compare first entries to get the required scale.",
         f"Both are nonzero and the second must be ${a}$ times the first. Thus ${a}t={a*b}$ and $t={b}$."),
        (f"Replace a pair $u,v$ by $u+{a}v,v$. Prove that the span cannot change. "
         "Does the argument require independence?", None, "Obtain the old generators from the new ones.",
         f"Both new generators are combinations of the old. Conversely $u=(u+{a}v)-{a}v$ reconstructs "
         "the only missing generator. Both inclusions hold even if the original pair was dependent."),
        (f"Two controls generate changes ${p}$ and ${q}$ per unit, with arbitrary real settings. "
         f"The first two channels must change by ${c}$ and $-{a}$. What change in the third is unavoidable?",
         a*(c-b), "Which settings are forced by the first two channels?",
         f"The first control is set to ${c}$, the second to $-{a}$. The third change is "
         f"${a}({c})-{b}({a})={a*(c-b)}$. Neither setting can vary while keeping both targets."),
    )


def _linear_maps(a, b, c):
    k = (c % 2)*c
    return (
        (f"A linear map sends $(1,0)$ to $({a},1)$ and $(0,1)$ to $(-1,{b})$. "
         f"Find the second component of the image of $({c},{a})$.", c+a*b,
         "Use the same weights on the two known images.",
         f"The image is $({a*c-a},{c+a*b})$ by linearity. The second row computes ${c}+{b}({a})$."),
        (f"Is $F(x,y)=({a}x+y,{b}y+{k})$ a linear map? Justify either conclusion.", None,
         "First test the origin, then check whether the expression is a matrix product.",
         (f"It maps zero to $(0,{k})$, ruling out linearity. Subtracting the offset would fix this." if k else
          f"Both outputs are homogeneous linear combinations. The rows $({a},1)$ and $(0,{b})$ "
          "give a matrix whose product preserves addition and scaling.")),
        (f"For a linear functional $f$, $f(1,1)={a+b}$ and $f(1,-1)={a-b}$. Find $f(0,{c})$.",
         b*c, "Subtract the input pairs.",
         f"Subtraction gives $f(0,2)={2*b}$. Scale by ${c}/2$ to obtain ${b*c}$."),
        (f"Consider $S(x,y)=(x+{a}y,y)$ and $D(x,y)=({b}x,y)$. Does order matter? Prove it.",
         None, "Test a vector with a nonzero second component.",
         f"On $(0,1)$, applying $S$ first gives final output $({a*b},1)$. Applying $D$ first gives "
         f"$({a},1)$. One witness suffices to show these maps do not commute."),
        (f"A mixer's response adds across signals and scales with amplitude. Inputs $(1,1)$ give "
         f"${a+b}$ volts, opposite unit inputs $(1,-1)$ give ${a-b}$ volts. What voltage will inputs "
         f"$({c},2)$ produce?", a*c+2*b, "Recover the isolated channel responses.",
         f"Adding and subtracting the readings, then halving, gives gains ${a}$ and ${b}$. "
         f"Combining them gives ${a*c}+{2*b}={a*c+2*b}$ volts. Substitution recovers both test readings."),
    )


def _elimination(a, b, c):
    gap = c % 2
    return (
        (f"Solve $x+{a}y={a*b+c}$ and ${b}x+{a*b+1}y={b*c+a*b*b+b}$. Report $y$.",
         b, "Cancel x without dividing by the larger coefficient.",
         f"Subtract ${b}$ times the first row from the second. The remaining coefficient is one, "
         f"so $y={b}$. Substitution gives $x={c}$ and checks both equations."),
        (f"How many solutions are there to $x+{a}y={c}$ and ${b}x+{a*b}y={b*c+gap}$ over the reals?",
         None, "Check the right sides as well as the coefficients.",
         f"After subtracting ${b}$ times the first row the second says $0={gap}$. "
         + ("This is inconsistent." if gap else f"Every $y$ gives one $x={c}-{a}y$, so there are infinitely many.")),
        (f"Choose $t$ so that ${b}x+y={a}$ and ${b*c}x+{c}y=t$ are consistent.", a*c,
         "Compare the coefficient rows.",
         f"The second row is ${c}$ times the first, requiring $t={c}({a})={a*c}$. "
         f"Then $x=0$, $y={a}$ works."),
        (f"Can swapping two equations change the solution set? What about replacing the first by "
         f"${a}$ times the second?", None, "Which operations can be undone?",
         f"Swapping twice restores both rows. Replacing the first with ${a}$ times the second loses "
         f"information in general. For $x={b}$ and $y={c}$ it frees $x$ completely."),
        (f"A lab buys ${a}$ vials and one case for ${a*b+c}$ credits. Another order of "
         f"${2*a+1}$ vials and two cases costs ${(2*a+1)*b+2*c}$. Unit prices are fixed. "
         "How many credits does one case cost?", c, "Compare the second invoice with two first invoices.",
         f"The excess ${b}$ credits pays for a single vial. The case costs "
         f"${a*b+c}-{a}({b})={c}$ credits. These prices reproduce the second total."),
    )


def _determinants(a, b, c):
    det = a*b-c
    return (
        (f"A plane map has columns $({a},1)$ and $({c},{b})$. Find its signed area factor.",
         det, "Preserve column order in the cross products.",
         f"The determinant is ${a}({b})-1({c})={det}$. Its magnitude scales area and zero means collapse."),
        (f"Someone says the map with columns $({a},1)$ and $({c},{b})$ preserves orientation "
         "because its diagonal is positive. Assess the conclusion and argument.", None,
         "How large is the contribution from the other diagonal?",
         f"The determinant is ${a*b}-{c}={det}$. "
         + ("It preserves orientation here, but positive diagonals alone allow large off-diagonal products."
            if det>0 else "It reverses orientation." if det<0 else "It collapses the plane, losing orientation.")),
        (f"A map with columns $(1,{a})$ and $({b},t)$ reverses orientation and multiplies areas by ${c}$. "
         "Find $t$.", det, "Assign a sign to the required determinant.",
         f"The signed factor is $-{c}$. Solving $t-{a*b}=-{c}$ gives $t={det}$."),
        (f"Explain why adding ${a}$ copies of column one to column two leaves every two-by-two "
         "determinant unchanged.", None, "Expand the changed column into two contributions.",
         f"By linearity in the second column, the change is ${a}$ times a determinant with identical columns. "
         "This vanishes. Direct expansion also works because the two extra products cancel."),
        (f"A flat triangular plot has vertices $(0,0),({a},1),({c},{b})$ in metres. "
         "Find its area in square metres, allowing a degenerate plot.", abs(det)/2,
         "What parallelogram would two copies of the plot fill?",
         f"The edge vectors span signed area ${a*b}-{c}={det}$. Taking the magnitude and halving gives "
         f"${abs(det)/2:g}$ square metres. Reordering the corners cannot change this area."),
    )


def _rank_nullity(a, b, c):
    n = a+b+c
    return (
        (f"A linear map on ${n}$ real coordinates has image dimension ${b+c}$. "
         "How many vectors are in a basis of its kernel?", a,
         "Extend a kernel basis to one of the domain.",
         f"The added vectors map to a basis of the image. This leaves ${n}-{b+c}={a}$ invisible directions."),
        (f"A linear map from ${a+b}$ real coordinates to ${a+c}$ measurements is claimed injective solely "
         "from these sizes. Is injectivity even possible? Is it guaranteed?", None,
         "How many independent columns can fit in the output?",
         (f"Rank is at most ${a+c}$, leaving at least ${b-c}$ kernel dimensions. Injectivity is impossible."
          if b>c else f"The outputs can hold ${a+b}$ independent columns, for example by padding "
          "the identity with zero rows. The zero map of the same size still fails, so sizes alone do not suffice.")),
        (f"A real matrix has nullity ${c}$ and its transpose has nullity ${b}$. "
         f"There are ${a+b}$ rows. Find the number of columns.", a+c,
         "The matrix and its transpose have equal ranks.",
         f"The transpose has input dimension ${a+b}$ and rank ${a+b}-{b}={a}$. "
         f"Adding the original nullity gives ${a+c}$ columns."),
        (f"A linear map has kernel dimension ${c}$. Prove the greatest possible reduction in that dimension "
         "when you append one scalar linear observation.", None, "Restrict the new observation to the kernel.",
         f"A scalar functional on this ${c}$-dimensional kernel has rank zero or one. Choose a functional "
         "nonzero on some kernel vector by measuring one of its nonzero coordinates. Its rank is one, "
         f"so the dimension falls to ${c-1}$. Redundant observations leave it unchanged."),
        (f"A scanner senses a vector of ${n}$ real settings through ${a+b}$ independent linear readings. "
         "You may add any scalar linear sensors. How many more are necessary and sufficient to distinguish "
         "every setting?", c, "What changes would all old readings miss?",
         f"The current readings miss a space of dimension ${n}-{a+b}={c}$. Each sensor removes at most "
         f"one dimension. Extend the existing rows to a basis of all row vectors using ${c}$ more sensors."),
    )


def _basis_change(a, b, c):
    return (
        (f"In the ordered basis $(1,0),({a},1)$, find the first coordinate of $({b},{c})$.",
         b-a*c, "Start with the vertical coordinate.",
         f"The second weight is ${c}$. It contributes ${a*c}$ horizontally, so the first weight "
         f"is ${b}-{a*c}={b-a*c}$."),
        (f"A learner takes ordinary dot products with $(1,0),({a},1)$ to get coordinates of "
         f"$(0,{b})$. Check by reconstruction and give the correct coordinates.", None,
         "Rebuild the original using the proposed weights.",
         f"Dot products give $(0,{b})$, rebuilding $({a*b},{b})$. Weights $(-{a*b},{b})$ "
         "cancel that extra horizontal part. The basis is skew."),
        (f"The vector $({a+b*c},{c})$ has coordinates $({a},{c})$ in the basis $(1,0),(t,1)$. "
         "Recover $t$.", b, "Equate horizontal components after reconstruction.",
         f"Solving ${a}+{c}t={a+b*c}$ gives $t={b}$. The vertical component already matches."),
        (f"Scale the first vector of a basis by ${a}$. What happens to the coordinates "
         f"$({a*b},{c})$ of a fixed vector? Prove the general rule.", None,
         "Which coefficient must compensate for the scale change?",
         f"New coordinates are $({b},{c})$. Dividing the first coefficient by ${a}$ cancels the scale "
         "and leaves the expansion unchanged. Independence makes the new representation unique."),
        (f"One press of key A moves a plotter by $(1,{a})$ mm. Key B moves it by $(0,1)$ mm. "
         f"Reverse presses count negatively. For displacement $({c},{b})$, how many net B presses "
         "are needed?", b-a*c, "Which key controls the first coordinate?",
         f"Exactly ${c}$ net A presses supply ${a*c}$ mm vertically. The remaining ${b-a*c}$ "
         "net B presses correct the difference, with a negative sign requiring reversal."),
    )


def _polynomial_bases(a, b, c):
    return (
        (f"Write $x^2+{b}x+{c}$ in the ordered basis $1,x-{a},(x-{a})^2$. "
         "Report the coefficient of the middle term.", 2*a+b, "Substitute a shifted variable.",
         f"With $x=u+{a}$, the square contributes ${2*a}u$ and the linear term adds ${b}u$. "
         f"The coefficient is ${2*a+b}$, also the derivative at ${a}$."),
        (f"Do $1,x-{a},x^2-{b}x$ form a basis for real polynomials of degree at most two? "
         "Justify without testing individual targets.", None, "Look at the highest power that can survive.",
         "Yes. In a vanishing combination, the quadratic coefficient forces the last weight to zero, "
         "then the linear and constant terms force the rest to zero. The space has dimension three."),
        (f"For $p(x)={a}+{b}(x-t)+(x-t)^2$ the coefficient of $x$ is ${b-2*c}$. Find $t$.",
         c, "Which two terms contribute to the first power?",
         f"The coefficient equals ${b}-2t$, so ${b}-2t={b-2*c}$ gives $t={c}$."),
        (f"Do evaluations at $0$ and ${a}$ determine every real quadratic uniquely? "
         "Construct a counterexample or prove uniqueness.", None, "Try changing the curve while fixing both points.",
         f"No. Add $x(x-{a})$ to $x^2$. Both curves agree at the measured locations but differ elsewhere. "
         "Three distinct inputs would suffice since a nonzero quadratic has at most two roots."),
        (f"A quadratic calibration curve has readings ${a}$ at zero, ${a+b+c}$ at one "
         f"and ${a+2*b+4*c}$ at two. What reading does it predict at three?", a+3*b+9*c,
         "How do successive increases change for a quadratic?",
         f"First differences are ${b+c}$ and ${b+3*c}$, increasing by ${2*c}$. The next is ${b+5*c}$, "
         f"so the reading is ${a+3*b+9*c}$. Equivalently fit ${a}+{b}x+{c}x^2$."),
    )


def _orthogonality(a, b, c):
    dot = a*c-b
    return (
        (f"Find $t$ so $({a},1)$ and $({b},t)$ are perpendicular.", -a*b,
         "Use the two products of matching components.",
         f"The dot product is ${a*b}+t$. Setting it to zero requires $t=-{a*b}$."),
        (f"An angle between $({a},1)$ and $({c},-{b})$ is labelled obtuse. Check the label.",
         None, "Which sign would the cosine have?",
         f"The dot product is ${a*c}-{b}={dot}$. The lengths are positive, so the cosine has this sign. "
         f"The angle is {'obtuse' if dot<0 else 'acute' if dot>0 else 'right'}."),
        (f"Remove the component of $({a},{b})$ parallel to $(1,1)$. "
         "What is the first coordinate of the perpendicular remainder?", (a-b)/2,
         "Subtract equal amounts until the components sum to zero.",
         f"Subtract $({a}+{b})/2$ from each component. The first is ${(a-b)/2:g}$ "
         "and the second is its negative, checking perpendicularity."),
        (f"Real vectors of lengths ${a}$ and ${b}$ have equal sum and difference lengths. "
         "Prove what follows about their angle.", None, "Expand both squared lengths.",
         f"The two expansions share ${a*a+b*b}$ and differ by four times the dot product. "
         "Equality forces that product to vanish. Both lengths are nonzero, so the angle is a right angle."),
        (f"A pair of channel readings $({a},{b})$ acquires the same unknown offset on each channel. "
         f"A linear report gives the first channel weight ${c}$. What offset-independent value must "
         "it report if it has no intercept?", c*(a-b), "What total weight cancels every common shift?",
         f"The weights must sum to zero, forcing the second to be $-{c}$. The report is "
         f"${c}({a}-{b})={c*(a-b)}$. Adding any common shift leaves the difference unchanged."),
    )


def _orthogonal_fit(a, b, c):
    return (
        (f"Find the real slope $m$ minimising total squared vertical errors through the origin "
         f"for $(1,{a}),(2,{b})$.", (a+2*b)/5, "What must be perpendicular to the input column?",
         f"Residual orthogonality gives $({a}-m)+2({b}-2m)=0$. Thus $m={(a+2*b)/5:g}$. "
         "Differentiating gives the same condition and positive curvature."),
        (f"Is ${c}$ a least-squares constant for real observations ${a}$ and ${b}$? "
         "Check it without comparing a list of candidates.", None,
         "Test the residual in the direction in which the fit can move.",
         f"The residual sum is ${a+b-2*c}$. A constant fit needs zero sum, so this is "
         f"{'optimal' if a+b==2*c else 'not optimal'}. The unique minimiser is the mean ${(a+b)/2:g}$."),
        (f"The closest point to $({a},t)$ on the line $y=x$ is $({c},{c})$. Find $t$.",
         2*c-a, "How does the residual meet the line?",
         f"Perpendicularity gives $({a}-{c})+(t-{c})=0$, hence $t={2*c-a}$. "
         f"The average of the two original coordinates is then ${c}$."),
        (f"A design matrix consists of two identical columns of length ${a}$. Can two least-squares solutions give "
         "different fitted vectors? Explain what can vary.", None,
         "Separate the weights from their effect on the output.",
         "Only the sum of the weights matters. Its squared-error objective is strictly convex since the column "
         "is nonzero. The fitted vector is unique, but equal and opposite weight changes preserve it."),
        (f"A camera has noisy pixels and a shared offset. Against three known targets its readings are high "
         f"by ${a}, {b}, {3*c-a-b}$ units, with negative values meaning low. What offset should you subtract "
         "to minimise total squared error?", c, "Which direction can all three corrected readings move?",
         f"The three errors sum to ${3*c}$. After subtracting ${c}$ each, the errors sum to zero. "
         "A further shift by any nonzero amount adds three times its square to the loss."),
    )


def _metric_fit(a, b, c):
    return (
        (f"Fit one real constant to values ${a}$ and ${b}$ by squared error with respective weights 3 and 1. "
         "Report the fit.", (3*a+b)/4, "Balance weighted residuals.",
         f"The stationary equation is $3({a}-m)+({b}-m)=0$, so $m={(3*a+b)/4:g}$. "
         "The positive weights ensure a unique minimum."),
        (f"Under the metric with diagonal weights $(1,{a})$, is $({b},1)$ perpendicular to $(-1,{c})$? "
         "Would the ordinary dot product always give the same result?", None, "Weight each component product.",
         f"The weighted product is $-{b}+{a*c}={a*c-b}$, so "
         f"{'they are perpendicular' if a*c==b else 'they are not perpendicular'}. "
         f"The ordinary product is ${c-b}$. The tests can differ, as for $(1,1)$ and $(-1,1)$."),
        (f"To fit one number by weighted squared error, give value ${a}$ weight 1 and value "
         f"${a+b+1}$ an unknown positive weight. Which weight gives fit ${a+b}$?", b,
         "At the optimum the weighted residuals must cancel.",
         f"The residuals are $-{b}$ and 1. Cancellation requires weight ${b}$ on the second. "
         "Both weights are positive, so this stationary fit is unique."),
        (f"Every squared residual weight in a least-squares fit is multiplied by ${a}$. "
         "Prove whether the minimisers change. What if only one weight changes?", None,
         "Compare two candidates before and after the common scaling.",
         f"The positive factor ${a}$ preserves every objective ordering. Scaling just the second of two "
         f"unit weights for observations 0 and 1 shifts the best constant from $1/2$ to ${a}/{a+1}$."),
        (f"Two gauges read ${a}$ and ${b}$. Each unit of squared error costs 4 credits on the first "
         "and 1 on the second. What common real setting minimises the total cost?", (4*a+b)/5,
         "Compare the change in each bill from a small common adjustment.",
         f"The derivative divided by two is $4(x-{a})+(x-{b})$. Its zero is $x={(4*a+b)/5:g}$. "
         "The increasing derivative verifies a minimum. The more expensive gauge exerts more influence."),
    )


def _minimum_norm(a, b, c):
    return (
        (f"Among solutions of $x+2y={a}$, find $y$ for the shortest vector.", 2*a/5,
         "What changes leave the constraint untouched?",
         f"The shortest solution is perpendicular to the free direction $(2,-1)$. Thus $y=2x$ "
         f"and $5x={a}$, giving $y={2*a/5:g}$. Minimising the squared length by substitution also works."),
        (f"For $x+y={a+b}$ someone proposes $({a},{b})$ as the minimum-length solution. "
         "Is feasibility enough? Test the proposal.", None, "Try moving along the line of solutions.",
         f"The shortest solution has equal coordinates because $(1,-1)$ is a free direction. "
         f"The candidate is {'optimal' if a==b else 'feasible but longer'}. "
         f"The difference in squared length from the minimum is ${(a-b)**2/2:g}$."),
        (f"The minimum-length solution of ${a}x+y=t$ has $y={c}$. Recover $t$.",
         (a*a+1)*c, "The solution must point along the constraint normal.",
         f"Perpendicularity to $(1,-{a})$ gives $x={a*c}$. Substitution yields $t={(a*a+1)*c}$."),
        (f"Two distinct solutions of the same linear system each have length ${b}$. "
         "Prove that neither minimises length.", None, "Where does their midpoint lie?",
         f"The midpoint is feasible by linearity. Its squared length is ${b*b}$ minus one quarter "
         "the squared distance between the solutions. This is strictly smaller because the points differ."),
        (f"Two motors with real commands produce a combined push of twice the first command plus the second. "
         f"A push of ${a}$ is required. What is the lowest possible sum of squared commands?",
         a*a/5, "Which parts of a command pair cancel in the output?",
         f"Cauchy–Schwarz bounds the squared push by five times the cost. Commands "
         f"$({2*a}/5,{a}/5)$ attain the required push at cost ${a*a/5:g}$, proving optimality."),
    )


def _qr(a, b, c):
    return (
        (f"Find $R_{{12}}$ in a QR factorisation with $R_{{11}}>0$ for a matrix with columns "
         f"$(3,4)$ and $({a},{b})$. Only the first orthogonalisation step is needed.",
         (3*a+4*b)/5, "Normalise the first column before taking inner products.",
         f"The first unit column is $(3,4)/5$. Its dot product with the second input gives "
         f"$({3*a}+{4*b})/5={(3*a+4*b)/5:g}$. This coefficient is fixed even for dependent columns."),
        (f"A QR routine returns first column $({a},0)$ of $Q$ and "
         f"$R_{{11}}={b}$. It reconstructs the first data column $({a*b},0)$. Is this enough?", None,
         "Which additional condition must Q satisfy?",
         f"The column has length ${a}$, so it is not unit. Divide it by ${a}$ and multiply the "
         f"first row of $R$ by ${a}$ to preserve the product. Other columns still require checks."),
        (f"In a full column rank least-squares problem, $R$ has rows $(1,{a})$ and $(0,2)$, "
         f"and $Q^Ty=({b},{2*c})^T$. Find the first fitted coefficient.", b-a*c,
         "Use the last row first.",
         f"The fitted coefficients solve $Rx=Q^Ty$. The second is ${c}$, leaving "
         f"$x_1={b}-{a*c}={b-a*c}$ in the first equation."),
        (f"Two columns are $u$ and ${b}u$ with $u$ nonzero. Explain exactly where standard "
         "Gram–Schmidt stalls and whether an orthonormal pair spanning their span exists.", None,
         "Examine the remainder after the first projection.",
         f"The projection of ${b}u$ onto the first direction is the whole column. Zero remains and "
         "cannot be normalised. Their span is one-dimensional, so two orthonormal vectors cannot span it."),
        (f"A fitting routine uses two perpendicular unit waveform templates. The first raw waveform is "
         f"${a}$ times template one. The second is ${b}$ times template one plus template two. "
         f"To reproduce target template amplitudes $({a*c+b},1)$, what weight goes on the first raw waveform?",
         c, "Which raw waveform alone reaches template two?",
         f"Template two forces unit weight on the second waveform. Its contribution ${b}$ to template one "
         f"leaves ${a*c}$ for the first, requiring weight ${c}$. Independence makes the weights unique."),
    )


def _matrix_structure(a, b, c):
    return (
        (f"Reflect $({a},{b})$ across the line through zero with normal $(1,-1)$. "
         "Find the first coordinate of the image.", b, "Reverse the perpendicular part and retain the parallel part.",
         f"Subtract twice the projection onto $(1,-1)$, which means subtracting "
         f"$({a-b},{b-a})$ from the input. The output is $({b},{a})$. The reflection swaps coordinates."),
        (f"Someone reflects $({a},{b})$ across the horizontal axis using the rule "
         f"$x-v(v^Tx)/(v^Tv)$ with $v=(0,{c})$. Diagnose the result.", None,
         "Compare the distance from the mirror before and after.",
         f"This removes the vertical part once and leaves $({a},0)$ on the mirror. "
         f"Reflection removes it twice to give $({a},-{b})$, preserving length."),
        (f"A reflection across a line through zero sends $({a},{b})$ to $(-{a},t)$, with $t<0$. "
         "Recover $t$.", -b, "A reflection preserves squared length.",
         f"Equal lengths imply $t^2={b*b}$. Thus $t=-{b}$. Reflection in the line perpendicular "
         "to the original vector indeed negates it."),
        (f"Prove the reflector with normal $({a},{b})$ is unchanged if its normal is multiplied "
         f"by $-{c}$. Why does applying the reflector twice restore every vector?", None,
         "Separate components parallel and perpendicular to the normal.",
         f"The factor ${c*c}$ cancels between numerator and denominator of the normal projection. "
         "The reflector leaves the perpendicular component fixed and negates the parallel one twice."),
        (f"A ray with velocity $({a},{b})$ hits a straight mirror along $y=-x$. The component "
         "along the mirror stays fixed and the perpendicular one reverses. Find the outgoing vertical velocity.",
         -a, "What component lies along the direction (1,1)?",
         f"The perpendicular part is ${a+b}(1,1)/2$. Removing it twice gives $(-{b},-{a})$. "
         "The speed and the component along the mirror are unchanged."),
    )


def _eigenvectors(a, b, c):
    return (
        (f"A linear map has rows $({a},{b})$ and $(0,{a+b})$. Find the eigenvalue for $(1,1)$.",
         a+b, "Check the scale factor in both components.",
         f"Both row sums equal ${a+b}$. Thus the image is ${a+b}(1,1)$ and the scale is ${a+b}$."),
        (f"Is $(1,{c})$ an eigenvector of the diagonal map with entries ${a},{b}$? Justify.",
         None, "A single multiplier must work in both nonzero components.",
         f"The component ratios are ${a}$ and ${b}$. "
         + ("They agree, giving an eigenvector." if a==b else "They differ, ruling out an eigenvector.")),
        (f"A matrix with rows $({a},t)$ and $(0,{a+b*c})$ has eigenvector $({c},1)$. Find $t$.",
         b*c*c, "The second row determines the shared multiplier.",
         f"The multiplier is ${a+b*c}$. In the first row, ${a*c}+t={c}({a+b*c})$ gives $t={b*c*c}$."),
        (f"Suppose $u,v$ are eigenvectors of the same matrix with eigenvalues ${a}$ and ${a+c}$ respectively. "
         "Prove they are linearly independent.", None, "What would happen if one were a multiple of the other?",
         f"Both are nonzero. If $v=tu$, linearity gives $Av={a}v$. Comparing with $Av={a+c}v$ "
         f"would force ${c}v=0$, impossible."),
        (f"One pass through a linear processor sends the nonzero pattern $({a},1)$ to $(-{a*b},-{b})$. "
         "Applying the same processor three times to the original pattern, what is the final second entry?",
         -b**3, "Is the first output a scaled copy of the input?",
         f"One pass scales the original by $-{b}$. By linearity, each repetition multiplies this "
         f"pattern by the same factor. After three passes the second entry is $(-{b})^3={-b**3}$."),
    )


def _diagonalisation(a, b, c):
    k = (c % 2)*c
    return (
        (f"A linear operator scales $(1,1)$ by ${a}$ and $(1,-1)$ by ${b}$. Find the second coordinate "
         f"after two applications to $({c+1},{c-1})$.", c*a*a-b*b,
         "Use coordinates in the two given directions.",
         f"The initial weights are ${c}$ and 1. After two steps they are ${c*a*a}$ and ${b*b}$. "
         f"Subtracting reconstructs the second coordinate ${c*a*a-b*b}$."),
        (f"A matrix has rows $({a},{k})$ and $(0,{a})$. Is it diagonalisable? Is repetition alone decisive?",
         None, "How many independent directions does it scale?",
         (f"Subtract ${a}I$. The condition ${k}y=0$ leaves just one eigendirection, too few "
          "for a basis. Repetition alone would not prove this." if k else
          f"This is ${a}I$. Every nonzero vector is an eigenvector, so the standard basis already works.")),
        (f"A real two-dimensional map has eigenbasis $(1,1),(1,-1)$ with respective multipliers "
         f"${a}$ and positive $t$. After two passes, $(1,0)$ has first component ${(a*a+b*b)/2:g}$. Find $t$.",
         b, "Find the initial weights of the two directions.",
         f"Both weights start at one half. Hence $({a*a}+t^2)/2={(a*a+b*b)/2:g}$. "
         f"Positivity selects $t={b}$."),
        (f"If $A=PDP^{{-1}}$ with $D$ diagonal, explain why raising every entry of $A$ to power "
         f"${a}$ generally fails to compute the matrix power. Give the correct rule.", None,
         "What factors cancel between consecutive copies?",
         f"Adjacent $P^{{-1}}P$ cancel, leaving $A^{{{a}}}=PD^{{{a}}}P^{{-1}}$. "
         "Individual powers work on the diagonal of D. The two-by-two all-ones matrix doubles "
         "when squared and keeps growing, whereas entrywise powers leave it fixed."),
        (f"Two temperature deviations change by a fixed linear rule. Their sum doubles and their difference "
         f"(first minus second) is multiplied by ${a}$ per step. Starting at $({b+c},{b})$, "
         "what is the first deviation after two steps?",
         (4*(2*b+c)+a*a*c)/2, "Track the two reported summaries separately.",
         f"The sum becomes ${4*(2*b+c)}$ and the difference ${a*a*c}$. Half their sum gives "
         f"${(4*(2*b+c)+a*a*c)/2:g}$ for the first. Subtract half the difference from half the sum to check the second."),
    )


def _spectrum(a, b, c):
    return (
        (f"A real symmetric matrix has rows $({a},{b})$ and $({b},{a})$. "
         "Find the largest possible value of its quadratic form on unit vectors.",
         a+b, "Try equal components and opposite components.",
         f"Along $(1,1)$ and $(1,-1)$ the eigenvalues are ${a+b}$ and ${a-b}$. "
         f"In the normalised basis the form is a weighted average, attaining ${a+b}$ on the first axis."),
        (f"Does a symmetric matrix with diagonal entries ${a}$ and off-diagonal entries ${b}$ "
         "in two dimensions necessarily have strictly positive eigenvalues? Decide for these data.", None,
         "Test the vector with entries 1 and negative 1.",
         f"The eigenvalues are ${a+b}$ and ${a-b}$ from equal and opposite components. "
         + ("Both are positive." if a>b else "A positive diagonal alone does not suffice.")),
        (f"A real symmetric matrix has largest eigenvalue ${a+b}$ and trace ${2*a+b}$ "
         "in two dimensions. Find the smallest value of its quadratic form on the unit circle.", a,
         "The trace counts both eigenvalues.",
         f"The other eigenvalue is ${2*a+b}-{a+b}={a}$. Expansion in orthonormal eigenvectors "
         "shows this lower bound is attained by its own unit direction."),
        (f"Real symmetric $A$ scales nonzero vectors $u,v$ by ${a}$ and ${a+b}$. Prove these "
         "directions are perpendicular.", None, "Move the matrix between the two sides of a dot product.",
         f"Symmetry gives $(Au)^Tv=u^TAv$. Hence ${a}(u^Tv)={a+b}(u^Tv)$, "
         f"forcing zero dot product since ${b}$ is nonzero."),
        (f"Two centred signals each have variance ${a+b}$ and their covariance is $-{b}$. "
         "Combine them with real weights whose squares sum to one. What is the greatest possible variance?",
         a+2*b, "How negative can the product of the weights become?",
         f"Variance equals ${a+b}-{2*b}xy$ for weights $x,y$. Since $(x+y)^2$ is nonnegative, "
         f"$xy$ cannot fall below $-1/2$. Equal magnitudes with opposite signs attain ${a+2*b}$."),
    )


def _svd(a, b, c):
    return (
        (f"The eigenvalues of $A^TA$ are ${(a+b+c)**2},{(a+b)**2},{a*a}$ for real $A$. "
         "Find the minimum squared Frobenius error of a rank-one approximation.",
         (a+b)**2+a*a, "Which squared stretches must be discarded?",
         f"Keep the largest singular direction. The two remaining eigenvalues are already squared "
         f"singular values. Their sum ${(a+b)**2+a*a}$ is the optimal truncation error."),
        (f"Can a real matrix with singular values ${a+b},{a},{c}$, in arbitrary order, "
         "always be compressed exactly to rank two? Explain.", None,
         "Count independent output directions with positive stretch.",
         f"All three stretches are nonzero. Even the smallest, ${min(a,c)}$, contributes a "
         f"squared Frobenius loss of ${min(a,c)**2}$ when optimally discarded. Exact rank two is impossible."),
        (f"A real two-by-two matrix has largest singular value ${a+b}$ and absolute determinant "
         f"${a*(a+b)}$. Find the other singular value.", a,
         "How does the map scale area?",
         f"Orthogonal factors preserve area magnitude. The stretches multiply to ${a*(a+b)}$, "
         f"so the other stretch is ${a*(a+b)}/{a+b}={a}$."),
        (f"Show that the best rank-one approximation to ${a}I$ in two dimensions is not unique "
         "under Frobenius error.", None, "Try retaining different axes. Why can no approximation do better?",
         f"Retain just the first or just the second diagonal entry. Both errors have norm ${a}$. "
         f"Any rank-one map kills a unit vector on which the original has length ${a}$, "
         "so its largest directional error is at least this large. The Frobenius norm bounds it from above."),
        (f"On three perpendicular unit inputs a scanner gives mutually perpendicular outputs "
         f"of lengths ${a+b}, {a}, {a+b+c}$. A replacement must encode each input linearly in two real "
         "numbers then decode linearly. What is the smallest total squared output error over the three inputs?",
         a*a, "How many independent directions can survive the bottleneck?",
         f"Two channels permit rank at most two. The stated axes already give independent orthogonal "
         f"stretches. Keeping the two largest drops length ${a}$ and incurs the minimum squared error ${a*a}$."),
    )


def _matrix_norms(a, b, c):
    return (
        (f"Find the squared Frobenius norm of the matrix with rows $({a},-{b})$ and $(0,{c})$.",
         a*a+b*b+c*c, "Square entries before summing.",
         f"The squared row lengths are ${a*a+b*b}$ and ${c*c}$. Their sum is ${a*a+b*b+c*c}$."),
        (f"Someone uses the Frobenius norm as the largest Euclidean stretch of "
         f"the diagonal map with entries ${a},-{b}$. Diagnose.", None, "Which single unit input could realise both extremes?",
         f"The squared output length is ${a*a}x^2+{b*b}y^2$ with $x^2+y^2=1$. "
         f"The maximum stretch is ${max(a,b)}$, strictly below the Frobenius norm $\\sqrt{{{a*a+b*b}}}$."),
        (f"A diagonal matrix has entries ${a}$ and real $t$. Its squared Frobenius norm is "
         f"${a*a+c*c}$. Find $|t|$.", c, "Remove the known squared entry.",
         f"$t^2={a*a+c*c}-{a*a}={c*c}$. Either sign works, so the magnitude is ${c}$."),
        (f"A matrix has ${a}$ columns, each of Euclidean length ${b}$. Must its largest unit-input "
         "stretch equal that length? Give contrasting examples.", None, "Compare parallel and perpendicular columns.",
         f"Scaled identity columns give stretch ${b}$. Identical columns add coherently for equal unit-vector "
         f"components, giving stretch ${b}\\sqrt{{{a}}}$. Cauchy–Schwarz bounds the sum by this factor."),
        (f"A two-channel recorder outputs ${a}$ times the input on one axis and $-{b}$ times it on "
         f"the other, without mixing. The input vector length is at most ${c}$. What output length "
         "must the recorder allow in the worst case?", c*max(a,b), "Can all input amplitude go to one axis?",
         f"Each component grows by at most factor ${max(a,b)}$ in magnitude. Concentrating the entire "
         f"input along a largest-gain axis attains the bound ${c*max(a,b)}$."),
    )


def _adjoints(a, b, c):
    return (
        (f"For complex scalar multiplication by ${a}+{b}i$, use the standard Hermitian inner product. "
         f"Find the imaginary part of the adjoint acting on ${c}+i$.", a-b*c,
         "Which factor changes under conjugation?",
         f"The adjoint multiplies by ${a}-{b}i$. Expanding its product with ${c}+i$ gives "
         f"imaginary part ${a}-{b*c}={a-b*c}$."),
        (f"A complex row matrix has entries ${a}, {b}i$. Is its transpose its adjoint in the standard "
         "Hermitian product? Exhibit the discrepancy.", None, "Test against the second coordinate vector.",
         f"The adjoint column is $({a},-{b}i)^T$. For input $(0,1)^T$ and test scalar 1, "
         f"the inner product conjugate-linear in its first slot gives $-{b}i$, whereas transpose gives ${b}i$."),
        (f"A real map has rows $({a},t)$ and $(1,{b})$. Its Euclidean adjoint sends $(1,2)$ "
         f"to $({a+2},{2*b+c})$. Find $t$.", c, "Use column two of the original map.",
         f"Transpose multiplication gives $t+{2*b}={2*b+c}$, so $t={c}$. The first entry also checks."),
        (f"Let $A$ be a complex ${a}$ by ${b}$ matrix. Show $A^*A$ and $A$ have the same kernel.",
         None, "Use the squared length of Ax.",
         "If $Ax=0$, applying the adjoint still gives zero. Conversely $A^*Ax=0$ implies "
         "$0=x^*A^*Ax=(Ax)^*(Ax)$. A zero squared norm requires $Ax=0$."),
        (f"A linear device turns one real input $x$ into $({a}x,{b}x)$. A differentiable cost has output "
         f"partial derivatives ${c},-1$ at the operating point. What is its derivative with respect to the input?",
         a*c-b, "How would both outputs move under the same small input change?",
         f"An input change $h$ produces $({a}h,{b}h)$. Pair with the cost sensitivities to obtain "
         f"first-order change $({a*c}-{b})h$, so the derivative is ${a*c-b}$."),
    )


def _normal_matrices(a, b, c):
    return (
        (f"A real matrix $A$ has rows $(1,{a})$ and $({b},{c})$. Compute the first diagonal entry "
         "of $A^TA-AA^T$.", b*b-a*a, "Compare the first column and first row lengths.",
         f"The squared lengths are ${1+b*b}$ and ${1+a*a}$. Their difference is ${b*b-a*a}$."),
        (f"Does the real matrix with rows $(0,{a})$ and $({b},0)$ admit an orthonormal eigenbasis "
         "over the complex numbers?", None, "Compute both products with the adjoint.",
         f"The products are diagonal with orders $({a*a},{b*b})$ and $({b*b},{a*a})$. "
         + ("They agree. The matrix is normal and admits such a basis." if a==b else
            "They differ. A nonnormal matrix cannot have such a basis.")),
        (f"A normal matrix has rows $(1,{a}i)$ and $(t,1)$ for real $t$. Find $|t|$.", a,
         "What must hold for corresponding row and column lengths?",
         f"Equal first diagonal entries of the two adjoint products require $1+t^2={1+a*a}$. "
         f"The magnitude is ${a}$. Equal real diagonal entries also make the off-diagonal tests agree."),
        (f"Prove the sum of a complex normal matrix and ${b}iI$ is normal.", None,
         "Expand the product with the new adjoint in both orders.",
         f"The adjoint adds $-{b}iI$. Scalar matrices commute with everything, so the cross terms "
         "and scalar terms match. The remaining products agree by the given normality."),
        (f"A processor has complex modes forming an orthonormal basis. It scales them by "
         f"${a}+{b}i$ and ${c}i$. If the two input coefficients have squared magnitudes 1 and 2, "
         "find the total squared output length.", a*a+b*b+2*c*c, "Which signal components can interfere?",
         f"Orthogonality removes cross terms. Multiply squared input amplitudes by squared gain magnitudes "
         f"to get ${a*a+b*b}+{2*c*c}={a*a+b*b+2*c*c}$."),
    )


def _spectral_bounds(a, b, c):
    return (
        (f"Find the rightmost real coordinate of the row Gershgorin discs for a matrix with "
         f"rows $(-{a},{b})$ and $(-{c},-{a})$.", max(b,c)-a,
         "Radii use absolute values, even for negative entries.",
         f"The common centre is $-{a}$, with radii ${b}$ and ${c}$. The right edge is ${max(b,c)-a}$."),
        (f"An analyst claims a positive eigenvalue for the matrix with rows $(-{a},{a+b})$ "
         f"and $(0,-{c})$ because a row disc crosses zero. Check this.", None,
         "A disc is an enclosure. Can you use additional structure?",
         f"The matrix is triangular. Its eigenvalues are $-{a}$ and $-{c}$. A disc reaching "
         f"${b}$ permits but does not force a positive eigenvalue."),
        (f"A matrix has diagonal entries $-t$ and off-diagonal entries ${a}$ and $-{a+b}$. "
         "What is the smallest positive integer $t$ for which both row discs lie strictly left of zero?",
         a+b+1, "Which row has greater reach?",
         f"The rightmost edge is $-t+{a+b}$. Strict negativity requires $t>{a+b}$, "
         f"hence the smallest integer is ${a+b+1}$."),
        (f"A square matrix has diagonal ${a}$ everywhere and off-diagonal absolute row sums "
         f"at most ${b}$. Prove that each eigenvalue lies within distance ${b}$ of ${a}$.", None,
         "Choose a largest component in magnitude of an eigenvector.",
         f"In that row, $|\\lambda-{a}|$ times the largest component magnitude is at most ${b}$ "
         "times that same magnitude by the triangle inequality. Divide by the nonzero magnitude."),
        (f"In a continuous linear system every diagonal rate is $-{a+b}$ per second. Absolute "
         f"off-diagonal couplings total at most ${b}$ per row. What is the greatest real part "
         "a mode rate can have across all such systems of dimension two?", -a,
         "Use the most extreme component of a mode to bound the effect of other components.",
         f"The row-disc bound gives $-{a+b}+{b}=-{a}$. Two equal positive couplings of ${b}$ "
         f"attain it on the equal-component mode. Every allowed system has strictly decaying modes."),
    )


def _cholesky(a, b, c):
    m = b*b+c*c
    return (
        (f"A symmetric matrix has rows $({a*a},{a*b})$ and $({a*b},{m})$. "
         "Find the second diagonal entry of its lower Cholesky factor.", c,
         "Use the first diagonal and cross term before taking the final square root.",
         f"The first column is $({a},{b})^T$. The remaining squared entry is ${m}-{b*b}={c*c}$, "
         f"so the positive diagonal gives ${c}$."),
        (f"A lower Cholesky candidate has rows $({a},0)$ and $({b},-{c})$. "
         "It reconstructs the matrix when multiplied by its transpose. Why might it be rejected?", None,
         "How are sign ambiguities removed?",
         f"The second diagonal is negative. Negate the second column to obtain positive ${c}$. "
         "Each row dot product stays the same, preserving the reconstruction."),
        (f"The lower factor $L$ of $A=LL^T$ has diagonal ${a},{b}$ and $A_{{12}}={a*c}$ "
         "in two dimensions. Recover $A_{22}$.", c*c+b*b, "Determine the unknown entry of L first.",
         f"The cross term forces $L_{{21}}={c}$. The second row's squared length gives ${c*c}+{b*b}={c*c+b*b}$."),
        (f"A real symmetric matrix has rows $(1,{a})$ and $({a},{a*a})$. Prove that a "
         "positive-diagonal Cholesky factor cannot exist. Can a zero pivot work?", None,
         "Look at the row dependence.",
         f"The determinant is zero, while a positive triangular diagonal gives an invertible product. "
         f"Rows $(1,0)$ and $({a},0)$ give a valid lower factor with zero final pivot."),
        (f"Two devices use independent unit-variance noises $u,v$. Device one outputs ${a}u$. "
         f"Device two uses a linear combination of both, with variance ${m}$ and covariance "
         f"${a*b}$ with device one. What positive gain on $v$ is needed?", c,
         "Which noise can account for the relationship between devices?",
         f"Only $u$ contributes shared variation, requiring gain ${b}$ on it. The remaining variance is "
         f"${m}-{b*b}={c*c}$. A positive gain ${c}$ on $v$ supplies this."),
    )


def _positive_definite(a, b, c):
    gap = b-c
    return (
        (f"Find the smallest integer $t$ making the symmetric matrix with rows $(1,{a})$ "
         f"and $({a},t)$ positive definite.", a*a+1, "Complete the square in the first coordinate.",
         f"The quadratic form is $(x+{a}y)^2+(t-{a*a})y^2$. Strict positivity off the origin "
         f"requires $t>{a*a}$, so choose ${a*a+1}$."),
        (f"Does $x^2+{2*a}xy{a*a+gap:+d}y^2$ have a strict minimum at the origin? Justify.",
         None, "Investigate the line where the first completed square vanishes.",
         f"The expression is $(x+{a}y)^2$ plus ${gap}y^2$. "
         + ("This is nonnegative, and only the origin can attain zero." if gap>0 else
            f"On $x=-{a}y$ it is {'negative for nonzero y' if gap<0 else 'always zero'}, ruling this out.")),
        (f"A symmetric two-by-two matrix has eigenvalues $-{a}$ and ${b}$. "
         "What smallest scalar must be added to both diagonal entries so that all unit directions "
         f"have quadratic value at least ${c}$?", a+c,
         "How do unit vectors interact with a multiple of the identity?",
         f"Every unit value increases by the scalar. The current minimum $-{a}$ must reach "
         f"${c}$, so the exact increase is ${a+c}$."),
        (f"A real matrix $B$ has ${a}$ rows and ${a+b}$ columns. Prove that $B^TB$ "
         "is positive semidefinite but cannot be positive definite.", None, "Write its quadratic form as a squared norm.",
         f"For every $x$ the value is $\\|Bx\\|^2$. The kernel has dimension at least ${b}$ "
         "by rank–nullity, hence some nonzero vectors give zero."),
        (f"Two signed deviations $x,y$ cost $x^2+{2*a}xy+{a*a}y^2$ credits. A second "
         "device adds an integer fee times $y^2$. What smallest fee ensures cost at least "
         f"${b}y^2$ no matter how $x$ is chosen?", b, "Can the other deviation cancel the entire initial cost?",
         f"Initial cost is $(x+{a}y)^2$. It vanishes at $x=-{a}y$. Thus fee ${b}$ "
         "suffices by nonnegativity and is necessary by cancellation with nonzero y."),
    )


def _polar_factors(a, b, c):
    return (
        (f"A real map has rows $(0,-{a})$ and $({b},0)$. Find the trace of the stretch "
         "in its right polar decomposition.", a+b, "Find the positive square root of the Gram matrix.",
         f"The columns are perpendicular with lengths ${b},{a}$. The stretch is diagonal with those "
         f"entries, so its trace is ${a+b}$."),
        (f"A negative diagonal matrix has entries $-{a},-{b}$. Can it serve as its own right "
         "polar stretch? Give the correct factors.", None, "Which factor carries the signs?",
         f"A stretch must be positive semidefinite. Take diagonal stretches ${a},{b}$ and orthogonal "
         "factor $-I$. Their product restores both signs."),
        (f"A real map $A=QP$ has orthogonal $Q$ and diagonal $P$ with positive entries. It sends $(1,1)$ "
         f"to a vector of squared length ${a*a+b*b}$. Given $P_{{11}}={a}$, find $P_{{22}}$.",
         b, "Which part can change a length?",
         f"Since $Q$ preserves lengths, ${a*a}+P_{{22}}^2={a*a+b*b}$. Positivity gives ${b}$."),
        (f"For $A$ diagonal with entries ${a},0$, give two different orthogonal factors in "
         "right polar decompositions. Why is the stretch still unique?", None,
         "Which input disappears before the orthogonal action?",
         f"The stretch is the unique positive semidefinite square root of $A^TA$, here $A$ itself. "
         "The identity and the reflection sending $(x,y)$ to $(x,-y)$ both fix the image pointwise."),
        (f"A camera stretches horizontal and vertical coordinates by positive gains, then rigidly rotates "
         f"about zero. A unit square becomes a rectangle of area ${a*b}$ with horizontal input edges now "
         f"of length ${a}$. What length will a vertical input stroke of length ${c}$ have?", b*c,
         "What measurements survive the rotation?",
         f"The rotation changes neither lengths nor area. The other gain is ${a*b}/{a}={b}$. "
         f"The stroke therefore measures ${b*c}$."),
    )


def _block_products(a, b, c):
    return (
        (f"$A$ has shape ${a}$ by ${c}$ and $B$ shape ${b}$ by 2. "
         "How many rows does their Kronecker product have?", a*b,
         "Replace each entry of the first factor by a scaled block of the second.",
         f"There are ${a}$ block rows, each ${b}$ rows high. This gives ${a*b}$ rows and ${2*c}$ columns."),
        (f"A student uses a Kronecker product to apply independent square transforms of sizes "
         f"${a}$ and ${b}$ to two stacked vectors. Explain what construction is needed and why.", None,
         "Which input coordinates can influence the first output group?",
         f"Use a block diagonal direct sum to preserve independence. The size is ${a+b}$, "
         f"while the Kronecker product acts on ${a*b}$ grid entries. Even matching sizes do not imply matching action."),
        (f"A Kronecker product contains ${a*b}$ columns. Its first factor has ${b}$ columns. "
         "How many columns must the second have?", a, "Count columns in each block column.",
         f"Each of the ${b}$ block columns contains the width of the second factor. "
         f"That width is ${a*b}/{b}={a}$."),
        (f"Give a reason the Kronecker product of two invertible square matrices of sizes "
         f"${a}$ and ${b}$ is invertible. State the size of its inverse.", None,
         "Multiply by the product formed from the inverse factors.",
         f"Using the mixed-product identity, $(A\\otimes B)(A^{{-1}}\\otimes B^{{-1}})=I\\otimes I$. "
         f"This identity has size ${a*b}$, as does the inverse. The same multiplication works in reverse."),
        (f"An image has ${a}$ rows and ${b}$ columns. Each original row is transformed into "
         f"${c}$ values. Then every resulting column is transformed into ${a+1}$ values. "
         "How many scalar outputs must storage hold?", c*(a+1), "Draw the shape after each pass.",
         f"The first pass leaves ${a}$ rows with ${c}$ entries each. The second changes the height "
         f"to ${a+1}$, so ${(a+1)*c}$ output positions are needed."),
    )


def _matrix_calculus(a, b, c):
    return (
        (f"Find the derivative with respect to $W_{{12}}$ of half the squared error between "
         f"$Wx$ and a target. The input is $x=({a},{b})^T$ and prediction minus target "
         f"is $({c},-1)^T$.", b*c, "Which residual changes, and by how much per unit change?",
         f"Only the first residual changes, at rate ${b}$. The factor one half cancels the square's "
         f"two, leaving ${c}({b})={b*c}$."),
        (f"For a real ${a}$ by ${a}$ weight matrix, a student proposes $xr^T$ as the weight "
         "gradient of half squared error with column input $x$ and residual $r=Wx-y$. "
         "Can shape checks establish correctness? Test an off-diagonal entry.", None,
         "Perturb one weight while holding the others fixed.",
         f"Both orders have shape ${a}$ by ${a}$. Changing $W_{{12}}$ moves only residual one "
         "by the change times $x_2$. Thus the entry is $r_1x_2$ and the gradient is $rx^T$. "
         "For $x=e_2,r=e_1$ the proposed entry is zero instead of one."),
        (f"For squared error without a half, the slope with respect to $W_{{21}}$ is ${2*a*c}$. "
         f"The prediction is $Wx$ with $x=({a},{b})^T$. Recover the second prediction minus target.",
         c, "Which input coordinate multiplies this weight?",
         f"The derivative equals ${2*a}$ times residual two. Dividing ${2*a*c}$ by ${2*a}$ gives ${c}$."),
        (f"Let $A$ have rows $(1,{a})$ and $(0,1)$. Explain why $2Ax$ is generally wrong "
         "for the gradient of $x^TAx$ and give the correct expression.", None,
         "There are two appearances of x. Differentiate both.",
         f"The first-order change along $h$ is $h^TAx+x^TAh$, giving gradient $(A+A^T)x$. "
         f"At $(0,1)^T$ this is $({a},2)^T$, whereas the proposed answer is $({2*a},2)^T$."),
        (f"One knob adds the same increment to the two diagonal entries of a two-channel linear mixer. "
         f"On input $({a},{b})$ the output errors (prediction minus target) are $({c},-1)$. "
         "What is the initial rate of change of half the sum of squared errors per unit knob change?",
         a*c-b, "What changes in each output for a small turn?",
         f"A turn $h$ adds $({a}h,{b}h)$ to the errors. Expanding the cost, the linear term "
         f"is $({a*c}-{b})h$, giving rate ${a*c-b}$. Both contributions matter because the knob is shared."),
    )


_BUILDERS = {
    "vectors": _vectors, "span": _span, "linear-maps": _linear_maps,
    "elimination": _elimination, "determinants": _determinants, "rank-nullity": _rank_nullity,
    "basis-change": _basis_change, "polynomial-bases": _polynomial_bases,
    "orthogonality": _orthogonality, "orthogonal-fit": _orthogonal_fit,
    "metric-fit": _metric_fit, "minimum-norm": _minimum_norm, "qr": _qr,
    "matrix-structure": _matrix_structure, "eigenvectors": _eigenvectors,
    "diagonalisation": _diagonalisation, "spectrum": _spectrum, "svd": _svd,
    "matrix-norms": _matrix_norms, "adjoints": _adjoints, "normal-matrices": _normal_matrices,
    "spectral-bounds": _spectral_bounds, "cholesky": _cholesky,
    "positive-definite": _positive_definite, "polar-factors": _polar_factors,
    "block-products": _block_products, "matrix-calculus": _matrix_calculus,
}


def build(key: str, form: int, rng: Random) -> tuple[str, float | int | None, str, str]:
    """Sample a reproducible question, numeric target if applicable, hint and comparison."""
    if form not in range(5):
        raise ValueError(f"Unknown form {form}")
    a, b, c = rng.randint(2, 12), rng.randint(2, 12), rng.randint(1, 11)
    return _BUILDERS[key](a, b, c)[form]
