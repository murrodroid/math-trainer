"""Short verbal practice. Keep the longer proofs and computations in the main bank."""

from collections import Counter
from random import Random

from . import (
    core_skills, intuition_algebra, intuition_calculus, intuition_counting, intuition_decisions,
    intuition_estimation, intuition_evaluation, intuition_geometry, intuition_logic,
    intuition_models, intuition_networks, intuition_probability, intuition_signals,
    intuition_statistics, intuition_systems,
)
from .catalogue import SIGNALS
from .rotation import Task, issue


def baseline(key: str, form: int, seed: int) -> Task:
    """Reproduce an example from the pre-expansion forms for the 117 audited skills."""
    if form not in (1, 3):
        raise ValueError("Intuition requires form 1 or 3")
    pair = CONTRASTS.get((key, form))
    if pair is None:
        return issue(key, form, seed)
    hint, first, second = pair
    ask, why = Random(seed).choice((first, second))
    return Task(ask, None, hint, why)


# Each hint applies to both scenarios. Keep each prompt and its feedback together.
Scenario = tuple[str, str]
CONTRASTS: dict[tuple[str, int], tuple[str, Scenario, Scenario]] = {
    # Linear algebra
    ("vectors", 1): (
        "Which part of the force acts along the displacement?",
        ("A sled moves east while a steady force pulls north. Does this force do positive work?",
         "It does zero work. The force has no component along the motion."),
        ("A sled moves east while a steady force pulls northwest. Does this force do positive work?",
         "It does negative work. The westward component opposes the motion.")),
    ("vectors", 3): (
        "Compare the straight route with a route that turns.",
        ("Two nonzero steps point the same way. Could turning the second step take you farther from the start?",
         "No. The straight path already attains the sum of the two lengths, the largest possible distance."),
        ("Two nonzero steps point in opposite directions. Could turning the second step take you farther from the start?",
         "Yes. Part of the route retraces the first step. Aligning the two steps avoids that cancellation.")),
    ("span", 1): (
        "Which directions can the old pair already produce?",
        ("Two vectors span a plane through the origin in three-dimensional space. A third lies in that plane. Can the three reach every point?",
         "No. Every combination stays in the same plane."),
        ("Two vectors span a plane through the origin in three-dimensional space. A third points out of that plane. Can the three reach every point?",
         "Yes. Use the third vector to match the required height, then the original pair to cover the remaining planar offset.")),
    ("span", 3): (
        "Can the original generators be recovered?",
        ("Replace independent vectors u and v by u + v and v. Is any direction lost?",
         "No. Subtract v from the new first vector to recover u."),
        ("Replace independent vectors u and v by u + v and twice that sum. Is any direction lost?",
         "Yes. Both new vectors lie along a single line, while the old pair spans a plane.")),
    ("basis-change", 1): (
        "Does one basis direction contribute to a projection onto another?",
        ("A basis consists of perpendicular unit vectors. Do dot products with them give the coordinates of any vector?",
         "Yes. Each dot product isolates just one coefficient, because the other vectors are perpendicular."),
        ("A basis consists of two unit vectors meeting at an acute angle. Do dot products with them give every vector’s coordinates?",
         "No. The first basis vector has zero second coordinate but a positive dot product with the second vector.")),
    ("basis-change", 3): (
        "Hold the vector represented by the coordinates fixed.",
        ("Double the length of one basis vector. Must the magnitude of its nonzero coefficient grow or shrink?",
         "Shrink. The same contribution now takes half as many units along this direction."),
        ("Reverse one basis vector without changing its length. Must the magnitude of its nonzero coefficient change?",
         "No. The sign of the coefficient reverses, leaving its magnitude and the represented vector unchanged.")),
    ("polynomial-bases", 3): (
        "How many distinct zeros could the difference of two proposed polynomials have?",
        ("Two distinct sample locations give exact values of a polynomial of degree at most two. Is it uniquely determined?",
         "No. Adding a nonzero quadratic with roots at both locations leaves those samples unchanged."),
        ("Three distinct sample locations give exact values of a polynomial of degree at most two. Is it uniquely determined?",
         "Yes. A nonzero difference of degree at most two cannot vanish at all three locations.")),
    ("linear-maps", 3): (
        "What happens to the direction that gets stretched?",
        ("In the plane, does it matter whether a uniform doubling comes before or after a quarter turn about the origin?",
         "No. Every direction gets the same stretch, so the final length and direction agree."),
        ("In the plane, does it matter whether a horizontal doubling comes before or after a quarter turn about the origin?",
         "Yes. A horizontal input doubles if stretched first. If rotated first it becomes vertical and escapes the stretch.")),
    ("elimination", 1): (
        "What would the second equation look like after eliminating both variables?",
        ("Two real equations in two unknowns describe the same line. Does the second pin down one solution?",
         "No. The second repeats the first constraint. Every point on the line still works."),
        ("Two real equations in two unknowns describe distinct parallel lines. Can both be satisfied?",
         "No. The constraints never intersect. Elimination leaves a contradiction.")),
    ("rank-nullity", 3): (
        "Look for changes invisible to the original sensors.",
        ("A linear measurement leaves two independent directions invisible. Can a single extra scalar linear sensor remove all ambiguity?",
         "No. One scalar reading removes at most one dimension of the kernel."),
        ("A linear measurement leaves exactly one independent direction invisible. Could one extra scalar linear sensor remove all ambiguity?",
         "Yes. A sensor that changes along the remaining invisible direction detects every nonzero change in the kernel.")),
    ("determinants", 1): (
        "Which operations flip a right-handed frame?",
        ("Reflect the plane in a line through the origin. Does preserving all lengths guarantee the orientation is preserved?",
         "No. A reflection interchanges the two handednesses and has negative determinant."),
        ("Reflect the plane successively in two lines through the origin. What happens to orientation?",
         "Each reflection flips orientation. The second restores it, even when the lines differ.")),
    ("block-products", 3): (
        "Can both component transformations be undone?",
        ("Two square factors are invertible. Can their Kronecker product lose information?",
         "No. The Kronecker product of their inverses undoes the combined transformation."),
        ("One square factor kills a nonzero vector. Can its Kronecker product with an invertible matrix be invertible?",
         "No. A product vector with that first component and any nonzero second component maps to zero.")),
    ("orthogonality", 1): (
        "Look at the sign of the component parallel to the other vector.",
        ("Two nonzero real vectors form an obtuse angle. What sign does their dot product have?",
         "Negative. The projection of one points against the other."),
        ("Two nonzero real vectors form an acute angle. What sign does their dot product have?",
         "Positive. The projection of one points along the other.")),
    ("orthogonality", 3): (
        "Compare what happens to the cross term when one vector is reversed.",
        ("Two nonparallel real vectors have equally long sum and difference. Could the angle between the vectors be acute?",
         "No. Equal lengths force the dot product to vanish, so the angle is a right angle."),
        ("Two nonparallel real vectors have a longer sum than difference. Could the angle between the vectors be acute?",
         "Yes. The sum wins exactly when the dot product is positive, which means an acute angle.")),
    ("orthogonal-fit", 1): (
        "Which data were used to fit the coefficients? Can the new model reproduce the old predictions?",
        ("Add one predictor and refit on the same observations by unrestricted least squares. Could the minimum training error increase?",
         "No. Set the new coefficient to zero to recover every old prediction. The larger model can match or improve the previous minimum."),
        ("Add one predictor and refit on the same observations by unrestricted least squares. Could the squared error on unseen data increase?",
         "Yes. The new predictor may fit noise in the observed sample. Only the training error is minimised.")),
    ("metric-fit", 1): (
        "Look at how the contributions to the inner product cancel.",
        ("Two perpendicular vectors lie along the coordinate axes. Do unequal positive diagonal weights destroy their orthogonality?",
         "No. Each coordinate product vanishes separately, whatever its weight."),
        ("Two perpendicular vectors in the plane each have two nonzero components. Do unequal positive diagonal weights destroy their orthogonality?",
         "Yes. Two nonzero contributions used to cancel. Unequal weights break that balance.")),
    ("metric-fit", 3): (
        "Can the change reverse the ordering of two candidate fits?",
        ("Double every weight in a weighted sum of squared residuals. Can the set of best fits change?",
         "No. Every candidate cost doubles, so rankings and ties are preserved."),
        ("Double one weight in a weighted sum of squared residuals. Can the set of best fits change?",
         "Yes. A constant fitted to two distinct readings will move towards the reading given greater weight.")),
    ("minimum-norm", 1): (
        "Can you move closer to the origin and still satisfy the equations?",
        ("The solutions form a line through the origin. Can a nonzero solution have minimum Euclidean norm?",
         "No. The origin is feasible and has strictly smaller norm."),
        ("The solutions form a line missing the origin. A solution is perpendicular to the line’s direction. Does it minimise Euclidean norm?",
         "Yes. Moving along the line adds a perpendicular component, increasing squared distance by Pythagoras.")),
    ("minimum-norm", 3): (
        "Think about the midpoint of two points on a circle.",
        ("Two distinct solutions of a linear system have the same Euclidean norm. Could they both be shortest?",
         "No. Their midpoint is another solution closer to the origin."),
        ("The only feasible points are two distinct points at the same distance from the origin. Could both have minimum Euclidean norm?",
         "Yes. Their closer midpoint is unavailable, so the two feasible points tie.")),
    ("eigenvectors", 3): (
        "A line through the origin has only one scaling factor under a fixed linear map if it is invariant.",
        ("Two eigenvectors of the same matrix have different eigenvalues. Could they be parallel?",
         "No. A multiple of one eigenvector is scaled by the same factor as that vector."),
        ("Two eigenvectors of the same matrix have the same eigenvalue. Must they be parallel?",
         "No. The identity matrix fixes every vector, including vectors pointing in independent directions.")),
    ("spectrum", 1): (
        "Try a direction outside the coordinate axes.",
        ("A real symmetric matrix has positive diagonal entries. Does that alone rule out a negative eigenvalue?",
         "No. With ones on the diagonal and twos elsewhere in two dimensions, the difference direction has eigenvalue −1."),
        ("A real symmetric matrix gives positive quadratic energy in every nonzero direction. Could any eigenvalue be negative?",
         "No. A negative eigenvalue would give negative energy along its eigenvector.")),
    ("spectrum", 3): (
        "Which assumption lets you move the matrix between the two sides of an inner product?",
        ("Two eigenvectors of a real symmetric matrix have distinct eigenvalues. Must they be perpendicular?",
         "Yes. Symmetry gives the same inner product whichever vector the matrix acts on. Different scale factors then force a zero dot product."),
        ("Two eigenvectors of a real symmetric matrix have equal eigenvalues. Must they be perpendicular?",
         "No. Two oblique directions can both be fixed by the identity. You can choose an orthogonal basis without every pair being orthogonal.")),
    ("diagonalisation", 3): (
        "What cancels between two consecutive applications in an eigenbasis?",
        ("A square diagonal matrix is squared. Is squaring its entries individually sufficient?",
         "Yes. Coordinate directions evolve separately in this basis, and the off-diagonal entries stay zero."),
        ("A matrix swaps the two coordinates. Is squaring its entries individually sufficient to get the square of the map?",
         "No. Two swaps restore the input, while squaring each zero or one leaves the swap unchanged.")),
    ("spectral-bounds", 3): (
        "A row disc bounds how far an eigenvalue can lie from a diagonal entry.",
        ("All row discs of a real square matrix lie strictly in the left half-plane. Could the matrix have a positive eigenvalue?",
         "No. Every eigenvalue belongs to at least one of the discs."),
        ("One row disc reaches the positive real axis. Must a real square matrix have a positive eigenvalue?",
         "No. A triangular matrix can have a large entry above the diagonal and entirely negative diagonal eigenvalues.")),
    ("adjoints", 3): (
        "How does the squared length of an output relate to the inner product with the input?",
        ("A vector is invisible to A. Could applying the adjoint to the output recover a nonzero signal?",
         "No. A sends the vector to zero, which the adjoint also sends to zero."),
        ("A vector survives A. Could applying the adjoint of A to that output erase it?",
         "No. The inner product of the result with the original input equals the squared length of the nonzero output.")),
    ("matrix-structure", 1): (
        "A mirror acts on the component perpendicular to its surface.",
        ("A point lies off a mirror line. An algorithm removes its perpendicular offset once. Has it reflected the point?",
         "No. It has projected the point onto the line. Reflection must continue by the same distance on the other side."),
        ("A point lies off a mirror line. An algorithm reverses only the perpendicular offset. Has it reflected the point?",
         "Yes. The tangential position is fixed and the signed distance from the line changes sign.")),
    ("matrix-structure", 3): (
        "Which part of the normal determines the mirror?",
        ("A mirror through the origin is specified by a normal vector. Does reversing the normal change the reflection?",
         "No. Both normals define the same perpendicular plane, so the reflection stays the same."),
        ("A mirror through the origin is specified by a normal vector. Does turning the normal through a right angle change the reflection map?",
         "Yes. The old normal used to reverse. Now it lies in the mirror and stays fixed.")),
    ("normal-matrices", 1): (
        "An orthonormal eigenbasis over the complex numbers is equivalent to normality.",
        ("A complex matrix and its adjoint commute. Can its eigenvectors be chosen orthonormal?",
         "Yes. This is the normality condition in the spectral theorem for complex matrices."),
        ("A complex square matrix has distinct eigenvalues but fails to commute with its adjoint. Can its eigenvectors be chosen orthonormal?",
         "No. Distinct eigenvalues give a basis, while failure of normality rules out an orthonormal eigenbasis.")),
    ("normal-matrices", 3): (
        "Consider what happens in an orthonormal eigenbasis.",
        ("Add a complex scalar times the identity to a normal matrix. Can the result lose normality?",
         "No. The same orthonormal eigenbasis works, with each eigenvalue shifted by the scalar."),
        ("Add a matrix with a single nonzero entry strictly above the diagonal to the identity. Must the result be normal?",
         "No. The result has only eigenvalue one but is not the identity. It cannot have a complete eigenbasis.")),
    ("positive-definite", 1): (
        "What would a zero or negative value mean for a quadratic form at the origin?",
        ("A quadratic form is positive on both coordinate axes away from zero. Does this certify a strict minimum at the origin?",
         "No. A form such as $(x-y)^2$ is zero along a diagonal even though it passes both axis checks."),
        ("A quadratic form is positive on every unit vector. Does this certify a strict minimum at the origin?",
         "Yes. Scaling a unit vector multiplies the value by the squared scale, preserving positivity away from zero.")),
    ("positive-definite", 3): (
        "Which inputs could have output of length zero?",
        ("A real matrix B has more columns than rows. Could the quadratic form of $B^TB$ be positive definite?",
         "No. Some nonzero input maps to zero. The quadratic form equals the squared output length."),
        ("A real matrix B has independent columns. Could the quadratic form of $B^TB$ vanish at a nonzero input?",
         "No. Its value is the squared output length and independent columns give zero output only at zero input.")),
    ("matrix-norms", 1): (
        "Compare the largest singular value with the combined size of all singular values.",
        ("A nonzero matrix has rank one. Does the Frobenius norm equal the maximum Euclidean stretch?",
         "Yes. Only one singular value is nonzero, so its size gives both norms."),
        ("A matrix has two positive singular values. Does the Frobenius norm equal the maximum Euclidean stretch?",
         "No. The Frobenius norm combines both squares, making it larger than the largest singular value.")),
    ("cholesky", 3): (
        "Can a triangular factor with positive diagonal be singular?",
        ("A real symmetric positive semidefinite matrix has a nonzero null vector. Could it have a positive-diagonal Cholesky factor?",
         "No. A triangular factor with positive diagonal is invertible, so its product with its transpose would also be invertible."),
        ("A real symmetric positive semidefinite matrix has trivial kernel. Does a positive-diagonal Cholesky factor exist?",
         "Yes. With no zero eigenvalue it is positive definite, exactly the condition for this factorisation.")),
    ("svd", 3): (
        "Which direction carries the largest singular value?",
        ("A matrix has two equal positive leading singular values. Is its best rank-one approximation unique under Frobenius error?",
         "No. Keeping either of the tied leading singular components discards the same squared error."),
        ("A matrix has a strictly largest positive singular value. Is its best rank-one approximation unique under Frobenius error?",
         "Yes. The leading singular component is unique. Simultaneous sign flips of its vectors leave the product unchanged.")),
    ("polar-factors", 1): (
        "Which factor is responsible for reversing direction?",
        ("A real diagonal matrix has only negative diagonal entries. Can it be its own positive semidefinite polar stretch?",
         "No. The stretch uses absolute values and the orthogonal factor reverses the axes."),
        ("A real diagonal matrix has only positive diagonal entries. Can it be its own polar stretch?",
         "Yes. It already stretches without reversing axes, so the orthogonal factor can be the identity.")),
    ("polar-factors", 3): (
        "Which directions reach the orthogonal factor after the stretch?",
        ("A square real map collapses one direction to zero. Must the orthogonal factor in its right polar decomposition be unique?",
         "No. Its action on the orthogonal complement of the stretch’s image can vary freely among orthogonal extensions."),
        ("A square real map is invertible. Must the orthogonal factor in its right polar decomposition be unique?",
         "Yes. The stretch reaches every direction, so the original map determines the action of the orthogonal factor everywhere.")),
    ("matrix-calculus", 1): (
        "Track which output each row of a weight matrix controls.",
        ("In a real square layer with half squared error, can shapes alone tell the weight gradient from its transpose?",
         "No. Both fit the shape. A row’s sensitivity depends on its own output residual and the input to each weight."),
        ("In a real rectangular layer with unequal input and output sizes, can shapes alone distinguish the weight gradient from its transpose?",
         "Yes. The gradient must match the weight matrix. Transposition swaps the two unequal dimensions.")),
    ("matrix-calculus", 3): (
        "Transpose the scalar quadratic form.",
        ("Can adding a real skew-symmetric part to a quadratic form’s matrix change its gradient?",
         "No. The skew part contributes a scalar equal to its own negative, so its value and gradient vanish everywhere."),
        ("Can adding a positive multiple of the identity to a quadratic form’s matrix change its gradient?",
         "Yes. It adds a multiple of the squared input length, with nonzero gradient away from the origin.")),

    # Foundations and calculus
    ("induction", 3): (
        "Does squaring alter the parity of an integer?",
        ("At each step square the current integer and add an even number. Will the starting parity persist?",
         "Yes. Squaring preserves parity, as does adding any even number. Each step passes the property on."),
        ("At each step square the current integer and add an odd number. Will the starting parity persist?",
         "No. Squaring preserves parity but adding an odd number flips it, so parity alternates.")),
    ("recursive-trees", 1): (
        "Which level supplies the children on the next level?",
        ("Every node before the last level has two children in a finite rooted tree. Can a level have fewer than twice as many nodes as its predecessor?",
         "No. Each child has one parent, so every node at the preceding level contributes two distinct children."),
        ("Every node in a finite rooted tree has at most two children. Must level sizes double until the final level?",
         "No. A node may have just one child, or it may already be a leaf.")),
    ("functions-and-sets", 1): (
        "What would a shared output tell you about the two inputs?",
        ("Can two disjoint sets of real numbers have overlapping images under squaring?",
         "Yes. Singletons containing opposite nonzero numbers have the same image."),
        ("Can disjoint sets of nonnegative real numbers have overlapping images under squaring?",
         "No. Squaring is strictly increasing on this domain, so a shared output would require a shared input.")),
    ("relations", 1): (
        "Could one item belong to two groups that ought to be distinct?",
        ("Group integers by agreement of their remainders modulo five. Does each integer belong to exactly one group?",
         "Yes. Every integer has a unique remainder between zero and four."),
        ("Group integers by declaring numbers at distance at most one equivalent. Does that define a partition?",
         "No. Zero is close to one and one is close to two, but zero and two fail the rule. Transitivity breaks.")),
    ("pigeonhole", 1): (
        "How many objects can be placed without any shared box?",
        ("A drawer contains socks of four colours. Could the first five drawn all have different colours?",
         "No. Five socks occupy only four colour groups, so at least one group repeats."),
        ("A drawer contains socks of four colours. Could the first four drawn all have different colours?",
         "Yes. Choosing one from each colour uses all the groups without repeating any.")),
    ("overlap", 1): (
        "Would the flagged groups fit side by side in the same batch?",
        ("Two detectors each flag more than half of the same batch. Could their flagged sets be disjoint?",
         "No. Disjoint groups of those sizes would require more items than the batch contains."),
        ("Two detectors each flag exactly half of the same batch. Could their flagged sets be disjoint?",
         "Yes. One detector could flag precisely the items missed by the other.")),
    ("graph-walks", 3): (
        "Can two different histories merge?",
        ("On a line, each step moves right or stays put. After two steps does the endpoint identify the walk?",
         "No. Moving then waiting gives the same endpoint as waiting then moving."),
        ("On a rooted tree, every step moves to a child. Starting at the root, does the endpoint identify the walk?",
         "Yes. Each child has one parent, so tracing back gives a unique path.")),
    ("congruences", 3): (
        "A multiplier is reversible modulo a number if it has a multiplicative inverse there.",
        ("A multiplier is coprime to the modulus. Can you cancel it from both sides of a congruence without changing the modulus?",
         "Yes. Multiply both sides by its modular inverse to recover the original residues."),
        ("You multiply both sides of a congruence by the modulus itself, which is greater than one. Can you recover the original residues from those products?",
         "No. Every product has remainder zero, so even different residues become indistinguishable.")),
    ("polynomial-division", 3): (
        "Could a leading term still be absorbed into the quotient?",
        ("After division by a quadratic, the proposed remainder is linear. Is the degree condition satisfied?",
         "Yes. The degree is strictly below that of the divisor. The multiplication identity still needs checking."),
        ("After division by a quadratic, the proposed remainder is quadratic too. Is division finished?",
         "No. Subtract another multiple of the divisor to remove the leading term and adjust the quotient.")),
    ("polynomial-gcd", 3): (
        "The monic convention removes freedom to choose a constant scale.",
        ("Multiply two nonzero real polynomials by the same nonzero constant. Does their monic greatest common divisor change?",
         "No. A nonzero scalar can be divided out, so the common polynomial factors remain the same."),
        ("Multiply two nonzero real polynomials by the same monic linear factor. Does their monic greatest common divisor change?",
         "Yes. The multiplicity of that factor increases by one in both polynomials and therefore in their common divisor.")),
    ("limits", 1): (
        "Which approaches to the point does the evidence cover?",
        ("A function of two variables approaches zero along every straight line through the origin. Does this settle the limit?",
         "No. The function could equal one on a parabola away from its vertex and zero elsewhere. Every line eventually misses those points."),
        ("A function’s absolute value is bounded by the distance to the origin nearby. Does this settle the limit there?",
         "Yes. The distance tends to zero along every approach, squeezing the function to zero.")),
    ("derivative", 3): (
        "Which way does the graph bend?",
        ("Can the tangent to a differentiable convex function sit above the graph somewhere inside its interval?",
         "No. A tangent to a convex graph supports it from below, with possible equality."),
        ("Can the tangent to a differentiable strictly concave function sit above the graph elsewhere on its interval?",
         "Yes. Strict concavity puts the graph below its tangent away from the contact point.")),
    ("chain-rule", 1): (
        "A first-order signal passes through each local slope in turn.",
        ("The inner function has zero slope at a point. Can a smooth outer function restore a nonzero first-order response there?",
         "No. A finite outer slope multiplies a zero inner slope. Higher-order changes may remain."),
        ("Both smooth functions have nonzero slopes at the corresponding points. Could their composition have zero slope there?",
         "No. The two local slopes multiply, so neither stage erases the first-order response.")),
    ("taylor-error", 3): (
        "Compare later slopes with the slope at the expansion point.",
        ("A function’s second derivative stays strictly negative. Will a tangent prediction to the right overestimate or underestimate it?",
         "Overestimate. The true slope falls below the slope used by the tangent."),
        ("A function’s second derivative stays strictly positive. Will a tangent prediction to the right overestimate or underestimate it?",
         "Underestimate. The true slope rises above the slope used by the tangent.")),
    ("curvature", 3): (
        "Only displacements that respect the constraint matter.",
        ("Near a saddle the loss increases along one axis and decreases along the other. If only the rising axis is feasible, can the saddle become a constrained minimum?",
         "Yes. The downhill direction is excluded and every small feasible displacement increases the loss."),
        ("Near a saddle the loss increases along one axis and decreases along the other. If both axes are feasible, can the saddle be a constrained minimum?",
         "No. Even a single feasible direction of decrease rules out a local minimum.")),
    ("shared-gradients", 3): (
        "Follow the sign of each path from the weight to the loss.",
        ("Both inputs to a loss have positive derivatives with respect to a shared weight. Both partial derivatives of the loss are positive. Can the two first-order contributions cancel?",
         "No. Both paths contribute positively, so their effects reinforce each other."),
        ("Increasing a shared weight raises one input and lowers another equally fast. Both partial derivatives are equal and positive. Can the first-order contributions cancel?",
         "Yes. The two paths have opposite signs and equal magnitudes. Other effects can still appear at higher order.")),
    ("change-of-variables", 3): (
        "Consider separately the area and the directions of the edges.",
        ("An area-preserving horizontal shear tilts the vertical edges of a rectangle. Can you integrate over the new region in the original axes with the same rectangular bounds?",
         "No. The slanted edges make the allowed horizontal range depend on height, despite unchanged area."),
        ("An area-preserving transformation is a pure translation. Do rectangular integration limits have to become dependent on each other?",
         "No. The endpoints shift, but the sides remain parallel to the coordinate axes.")),
    ("fields", 1): (
        "The tangent and outward normal pick out different components.",
        ("A field points straight outwards everywhere on a circle. Which vanishes around the circle, circulation or outward flux?",
         "Circulation vanishes. The field has no tangential component, while the outward component is positive."),
        ("A field points counterclockwise along a circle everywhere. Which vanishes, circulation or outward flux?",
         "Outward flux vanishes. The field is entirely tangential, so counterclockwise circulation is positive.")),
    ("fields", 3): (
        "What does the integrand measure per unit of path length?",
        ("A sensor accumulates positive exposure per metre based only on position. Does walking the same path once at a different speed change its total?",
         "No. The same lengths at the same positions contribute, regardless of traversal speed."),
        ("A sensor accumulates positive exposure per metre based only on position. Does retracing the entire path after the first traversal cancel the total?",
         "No. Arc length is unsigned, so the return adds another full contribution.")),

    # Probability and statistics
    ("outcome-mass", 3): (
        "Combine the probabilities of the disjoint subtypes.",
        ("A ticket is split into two subtypes that each inherit its full positive probability. Can every other probability stay fixed?",
         "No. The total mass of the subtypes exceeds the original ticket’s share."),
        ("A ticket is split into two subtypes whose probabilities sum to its old probability. Can every other probability stay fixed?",
         "Yes. The same total mass is now distributed across more detailed outcomes.")),
    ("event-dependence", 1): (
        "What does learning that the second event did not occur tell you about the first?",
        ("Two events with probabilities strictly between zero and one are independent. If the second is ruled out, does the first become more likely?",
         "No. The first is independent of the second event’s complement too, so its probability stays fixed."),
        ("Two events with probabilities strictly between zero and one are mutually exclusive. If the second is ruled out, does the first become more likely?",
         "Yes. All outcomes in the first event remain possible, but the total remaining probability mass has shrunk.")),
    ("event-dependence", 3): (
        "Ask whether knowing both flips together determines the report.",
        ("Two independent fair coins are tossed. Does knowing only the first result change the chance that the coins match?",
         "No. Whatever the first coin shows, the second is equally likely to match or differ."),
        ("The events ‘first coin heads’, ‘second coin heads’ and ‘coins match’ are pairwise independent for two fair independent coins. Are they mutually independent?",
         "No. Knowing both heads guarantees a match, which was uncertain before learning those results.")),
    ("finite-sampling", 1): (
        "What happens to the stock of red discs after a red draw?",
        ("An urn contains red and blue discs. A random red draw is kept out. Is a second uniform draw less likely to be red than the first was?",
         "Yes. The red share drops when a red disc is removed while all blue discs remain."),
        ("An urn contains red and blue discs. After drawing red, you replace the disc and mix thoroughly. Is the next uniform draw less likely to be red?",
         "No. Replacement restores the original red share.")),
    ("conditional-means", 3): (
        "Does the forecast leave any predictable average residual?",
        ("A forecast equals the true conditional mean of a square-integrable target. Could adding the same positive constant to every forecast reduce expected squared error?",
         "No. The residual already averages to zero within each group. A uniform shift adds squared bias."),
        ("A forecast is always one unit below the true conditional mean of a square-integrable target. Could a uniform shift reduce expected squared error?",
         "Yes. Raising each forecast by one removes its conditional bias without increasing the within-group variability.")),
    ("success-counts", 1): (
        "What can a streak tell you about the next attempt under these assumptions?",
        ("Independent trials have the same known success probability. Does a run of failures make success more likely on the next trial?",
         "No. Independence keeps the next chance unchanged, however long the run."),
        ("A shuffled deck has exactly one winning card. After a run of losing draws without replacement, is the next draw more likely to win than the first was?",
         "Yes. The winning card is still present among fewer remaining cards.")),
    ("rare-counts", 1): (
        "Do failures arrive separately or all at once?",
        ("Thousands of independent components each have a tiny failure probability. Is a Poisson approximation for their total failures plausible?",
         "Yes. Many independent rare events suit a Poisson approximation with the same expected count."),
        ("Thousands of components each have a tiny failure probability, but one common fault makes them fail together. Is an ordinary Poisson count model convincing?",
         "No. Failures occur in one large cluster, so the count variance far exceeds its mean. A Poisson law has equal mean and variance.")),
    ("rare-counts", 3): (
        "Which count model permits several occurrences in the same interval?",
        ("An interval never contains more than one arrival, and sometimes contains one. Can a Poisson count be an exact model for it?",
         "No. A positive-mean Poisson law gives some probability to two or more arrivals."),
        ("A total adds independent Poisson counts from several sensors. Does the total itself follow a Poisson law?",
         "Yes. Independent Poisson counts add to another Poisson count, with the component means added.")),
    ("waiting-times", 1): (
        "What has to be true for you to still be waiting?",
        ("Two independent exponential clocks of positive rates start together. Could the first ring take longer than waiting for the first clock alone?",
         "No. The earlier ring is the minimum, so it can only shorten the wait or leave it unchanged."),
        ("Two independent exponential clocks of positive rates start together. You need both to ring. Could the wait exceed the first clock’s time?",
         "Yes. When the second clock takes longer, the required waiting time is its later ring.")),
    ("hazard", 1): (
        "Compare units that have already survived to different ages.",
        ("A lifetime has constant positive hazard. Does a unit that survived longer face a higher instantaneous failure rate?",
         "No. Conditional on survival, a constant hazard gives the same instantaneous rate at every age."),
        ("Failure is equally likely at any time within a fixed warranty period and always occurs in that period. Is the hazard constant?",
         "No. Among survivors the remaining time window shrinks. The conditional rate rises towards the end.")),
    ("normal-scores", 1): (
        "Think of the two tails as mirror images about the mean.",
        ("A lower-tail cutoff lies below the mean of a normal distribution. Can its mirror about the mean cut off the same probability above?",
         "Yes. The normal curve is symmetric, so the two tails have equal area."),
        ("A lower-tail cutoff lies below the mean of a skewed distribution. Must its mirror about the mean cut off the same probability above?",
         "No. The mean fixes a balance point, but there is no general mirror symmetry.")),
    ("normal-scores", 3): (
        "A standard score measures signed distance from the mean in standard deviations.",
        ("Every reading is multiplied by the same positive constant. With positive variance, do the standard scores change?",
         "No. Deviations and the standard deviation scale together."),
        ("Every reading is negated. With positive variance, do the standard scores of observations above the original mean stay positive?",
         "No. The order reverses, so the deviations flip sign while the standard deviation stays positive.")),
    ("order-statistics", 3): (
        "Which transformations preserve order?",
        ("Take reciprocals of distinct positive measurements. Does the smallest value stay smallest?",
         "No. Reciprocation reverses the order on positive inputs, so it becomes the largest."),
        ("Take logarithms of distinct positive measurements. Does the smallest value stay smallest?",
         "Yes. The natural logarithm is strictly increasing on positive inputs.")),
    ("transformed-variables", 3): (
        "A density describes probability per unit of horizontal width.",
        ("Measurements with a continuous density are reflected about zero. Must the density values become negative?",
         "No. Reflection reverses order while preserving interval widths and probabilities. Density heights remain nonnegative."),
        ("Measurements with a continuous density are stretched horizontally by a factor above one. Can positive density heights stay unchanged at matching points?",
         "No. The same mass now covers wider intervals, so their corresponding density heights must fall.")),
    ("sums-of-variables", 1): (
        "Consider whether one measurement can cancel all variation in the other.",
        ("Two random variables each have a uniform distribution on the same interval. Could their sum be constant?",
         "Yes. Reflect the first draw about the interval’s midpoint to obtain the second. Its distribution is unchanged and the sum is fixed."),
        ("Two independent random variables are uniform on the same nontrivial interval. Could their sum be constant?",
         "No. Both have positive variance. Independence makes the variances add.")),
    ("sums-of-variables", 3): (
        "How do you assign probability to a pair of outcomes?",
        ("Two integer-valued variables are independent. Are their separate probability tables enough to determine the distribution of their sum?",
         "Yes. Multiply the marginal masses for each pair and add the contributions for each possible sum."),
        ("Two integer-valued variables have unknown dependence. Are their separate probability tables always enough to determine the distribution of their sum?",
         "No. Two fair bits can be identical or always opposite. Only the second pairing gives a constant sum.")),
    ("ratios", 1): (
        "A denominator that rarely gets very small can still have a large effect.",
        ("A positive denominator is bounded away from zero. Can its reciprocal have an infinite mean?",
         "No. The lower bound on the denominator gives a finite upper bound on the reciprocal."),
        ("A denominator is uniform on the open unit interval. Does avoiding zero guarantee a finite mean reciprocal?",
         "No. Each successive halving interval towards zero contributes the same positive amount to the expectation. Those contributions never run out.")),
    ("gaussian-radius", 3): (
        "Equal radial widths correspond to rings of different area.",
        ("Two independent standard normal coordinates have their highest joint density at the origin. Must the distance from the origin also have its highest density at zero?",
         "No. Near radius zero there is almost no circumference to carry probability. The radius density peaks at a positive distance."),
        ("For two independent standard normal coordinates, does rotating a fixed sector about the origin change its probability?",
         "No. The joint density depends only on distance from the origin and rotation preserves area.")),
    ("sums-and-variation", 1): (
        "Compare the proposed correlation with the range allowed by the covariance bound.",
        ("Two measurements have positive finite standard deviations. Could their covariance be larger than the product of those deviations?",
         "No. That would give a correlation above one, violating the Cauchy–Schwarz bound."),
        ("Two measurements have positive finite standard deviations. Could their covariance equal the product of those deviations?",
         "Yes. An exact increasing linear relationship gives perfect positive correlation.")),
    ("shared-noise", 3): (
        "How strongly does the common disturbance enter each channel?",
        ("Two sensors pick up the same unknown offset with equal gain. Does subtracting their readings eliminate it?",
         "Yes. Equal contributions cancel in the difference, although individual sensor noise may remain."),
        ("Two sensors pick up the same unknown offset with different gains. Does subtracting their readings eliminate it?",
         "No. A contribution proportional to the gain difference remains. Match the gains before subtracting.")),
    ("tail-bounds", 3): (
        "Consider what part of the second moment goes towards meeting the tail threshold.",
        ("A mean-zero variable has positive finite variance. Can Chebyshev’s bound at two standard deviations be exact if some probability lies strictly farther out?",
         "No. Those outcomes contribute more squared deviation than the minimum used in the bound."),
        ("A mean-zero variable puts equal probability at its two opposite nonzero values and all remaining mass at zero. Is Chebyshev’s bound exact at the magnitude of the nonzero values, including equality?",
         "Yes. Every tail outcome contributes exactly the threshold squared, and all other outcomes contribute zero.")),
    ("covariance-and-prediction", 1): (
        "Which way is the line missing the observations on average as the input rises?",
        ("An affine fit has mean-zero residuals (observed minus predicted) with positive covariance with the input. Which small slope change reduces squared error?",
         "Increase the slope. The line tends to underpredict at higher inputs relative to lower ones. A small upward tilt corrects that trend."),
        ("An affine fit has mean-zero residuals (observed minus predicted) with negative covariance with the input. Which small slope change reduces squared error?",
         "Decrease the slope. The line tends to overpredict at higher inputs relative to lower ones. A small downward tilt corrects that trend.")),
    ("covariance-and-prediction", 3): (
        "Can the new intercept and slope reproduce every old prediction?",
        ("Translate a nonconstant input by a constant and refit ordinary least squares with an intercept. Could the fitted values change?",
         "No. Adjusting the intercept absorbs the translation, so the achievable predictions remain identical."),
        ("Translate a nonconstant input by a constant and refit ordinary least squares without an intercept. Could the fitted values change?",
         "Yes. Without an intercept the line must pass through the new origin. An old perfect fit with nonzero slope can be lost.")),
    ("gaussian-conditioning", 3): (
        "How much uncertainty remains after observing one coordinate?",
        ("Two jointly Gaussian measurements of positive variance have correlation −1. Can the second still vary after you know the first exactly?",
         "No. Perfect negative correlation forces a decreasing affine relationship, leaving zero conditional variance."),
        ("Two jointly Gaussian measurements of positive variance have correlation zero. Does knowing the first reduce uncertainty in the second?",
         "No. For jointly Gaussian variables zero correlation implies independence, leaving the full original variance.")),

    # Optimisation, dynamics and control
    ("flat-extrema", 1): (
        "What happens on opposite sides of the origin along each axis?",
        ("A smooth cost is $x^2+y^4$. Does zero curvature in the y direction at the origin rule out a strict minimum?",
         "No. Both powers are even and nonnegative. Every nonzero displacement makes at least one term positive."),
        ("A smooth cost is $x^2+y^3$. Does zero curvature in the y direction at the origin guarantee a minimum?",
         "No. The cubic term changes sign. Moving along the negative y axis gives smaller values.")),
    ("convexity", 3): (
        "Consider the chord joining equal minima on the graph.",
        ("A convex function on an interval has two distinct minima. Could it rise between them?",
         "No. Convexity keeps the graph at or below the horizontal chord, and the minimum keeps it at or above that chord."),
        ("A strictly convex function on an interval has a minimum. Could another point attain the same minimum?",
         "No. The midpoint between two different minimisers would lie strictly below the supposed minimum.")),
    ("constraints", 1): (
        "A multiplier scales the constraint gradient.",
        ("A single equality constraint has zero gradient at an optimum where the objective gradient is nonzero. Can a multiplier match the two gradients?",
         "No. Every multiple of the zero vector stays zero. The usual regularity condition fails."),
        ("A single equality constraint has nonzero gradient at an optimum where the objective gradient is zero. Can a multiplier match the two gradients?",
         "Yes. A zero multiplier gives the zero objective gradient.")),
    ("gradient-step", 1): (
        "Compare the distances to the bottom of the quadratic bowl.",
        ("A step on the scalar loss $(w-c)^2$ crosses the minimum and lands equally far away. Did the loss improve?",
         "No. Equal distances from the minimum give equal squared losses."),
        ("A step on the scalar loss $(w-c)^2$ crosses the minimum but lands closer to it. Did the loss improve?",
         "Yes. The error changed sign but shrank in magnitude, reducing its square.")),
    ("penalty-step", 1): (
        "To preserve predictions, how must a coefficient compensate for a unit change?",
        ("A nonzero feature column is scaled up. Keep its nonzero contribution fixed. Does its squared coefficient penalty rise or fall?",
         "It falls. A larger feature needs a smaller coefficient to contribute the same prediction."),
        ("A feature column changes sign. Keep its contribution fixed. Does its squared coefficient penalty change?",
         "No. Reversing the sign of the coefficient restores the predictions without changing its square.")),
    ("oscillators", 3): (
        "Can an unforced oscillation supply a nonzero forcing term?",
        ("An undamped linear spring is driven at its natural frequency. Could a fixed-amplitude copy of the drive be a particular solution?",
         "No. A sinusoid at that frequency already solves the homogeneous equation, so it leaves no forcing term."),
        ("An undamped linear spring is driven sinusoidally away from its natural frequency. Could a fixed-amplitude multiple of the drive be a particular solution?",
         "Yes. Inertia and restoring force no longer cancel. The nonzero response factor can be matched by scaling the sinusoid.")),
    ("jordan-chains", 1): (
        "Look for a direction besides the eigenvector itself.",
        ("A two-dimensional system has a repeated eigenvalue and only one independent eigenvector. Can two independent pure exponential modes span all initial states?",
         "No. Each pure exponential needs an eigenvector. A generalised eigenvector supplies the missing direction."),
        ("A two-dimensional system has a repeated eigenvalue and two independent eigenvectors. Do all initial states need a generalised eigenvector beyond that basis?",
         "No. Every initial state already decomposes into the two eigenvectors, which share the same exponential factor.")),
    ("jordan-chains", 3): (
        "How does the extra time factor compete with the exponential?",
        ("A mode of a continuous-time linear system is proportional to time times a decaying exponential. Can it initially grow despite eventually disappearing?",
         "Yes. The time factor grows from zero. Later the exponential decay dominates any fixed polynomial."),
        ("A mode of a linear system grows proportionally to time with no decay factor. Does a zero exponential growth rate ensure bounded motion?",
         "No. A nonzero linear term grows without bound even without exponential growth.")),
    ("sampled-feedback", 1): (
        "Compare the held command with what is needed after a zero crossing.",
        ("A controller pushes an integrator towards zero and holds the command until the next sample. Can the state overshoot?",
         "Yes. Once the state reaches zero the held command keeps pushing in the old direction."),
        ("A controller pushes an integrator towards zero and sets the command to zero exactly when it arrives. Can the stale command still cause overshoot?",
         "No. With zero input a pure integrator holds its state, so there is no further motion.")),
    ("sampled-feedback", 3): (
        "What quantity does the controller actually observe?",
        ("A feedback loop drives a reading to zero. The sensor adds a constant positive bias. Where does the true state settle relative to zero?",
         "Below zero. The true state must offset the sensor’s positive bias for the reading to vanish."),
        ("A feedback loop drives a reading to zero. The sensor doubles the true state without adding an offset. Where does the true state settle?",
         "At zero. The positive gain changes the scale but leaves the zero point unchanged.")),
    ("pid-control", 1): (
        "Which signal changes abruptly when the reference moves?",
        ("A setpoint jumps while the measured value stays fixed. Does differentiating the tracking error produce a kick?",
         "Yes. The tracking error jumps with the setpoint, producing a sharp derivative response."),
        ("A setpoint jumps while the measured value stays fixed. Does using the negative measurement derivative produce a kick?",
         "No. This derivative sees only the unchanged measurement, so the setpoint jump does not enter directly.")),
    ("pid-control", 3): (
        "Compare the area under the error curve with the rectangle using its final height.",
        ("A positive tracking error falls linearly to zero. Does crediting the last error for the whole interval overstate or understate accumulated error?",
         "Understate. The final rectangle has zero area but the earlier errors were positive."),
        ("A tracking error rises linearly from zero to a positive value. Does crediting the last error for the whole interval overstate or understate accumulated error?",
         "Overstate. The final height exceeds every earlier value, so the rectangle covers extra area.")),
    ("control-effort", 3): (
        "A change of units changes the numerical command even when the physical effort stays fixed.",
        ("A control dial now reads twice as much for the same physical pulse. If wear is proportional to the squared dial reading, should its coefficient rise or fall to preserve physical cost?",
         "Fall. Squaring a larger reading would otherwise overcharge the identical physical pulse."),
        ("A control dial now reads half as much for the same physical pulse. If wear is proportional to the squared dial reading, should its coefficient rise or fall to preserve physical cost?",
         "Rise. Squaring a smaller reading would otherwise undercharge the identical physical pulse.")),
    ("local-linearisation", 1): (
        "Which parts of the original function survive in its tangent?",
        ("A sensor measures the square of its input. Can its tangent model at zero distinguish a small positive input from zero?",
         "No. The tangent at zero is flat. The actual change is second order."),
        ("A sensor measures the square of its input. Can its tangent model at a positive input distinguish a small increase from no change?",
         "Yes. The positive slope there produces a nonzero first-order response.")),

    # Modelling, prediction and evaluation
    ("prediction-time", 3): (
        "Identify which errors the baseline is penalised for.",
        ("Missed delays and false alarms cost the same. Most training shipments arrive on time. Which constant prediction minimises training error?",
         "Predict on time. This makes errors only on the less frequent delayed shipments."),
        ("Most training shipments arrive on time, but missing a delay is much more costly than raising a false alarm. Is the majority label alone enough to choose a constant prediction?",
         "No. Compare the total cost of missed delays with the total cost of false alarms. A rare but costly event may dominate.")),
    ("data-audit", 1): (
        "Count how often each person contributes relative to the others.",
        ("A join duplicates one participant’s score in a table with one row per person. Does the row average still weight everyone equally?",
         "No. The duplicated participant now counts twice. Restore one row per person or use compensating weights."),
        ("A join duplicates every participant’s score once in a table with one row per person. Does the row average still weight everyone equally?",
         "Yes. Every score has the same multiplicity. The copies still provide no additional independent information.")),
    ("distance-and-features", 3): (
        "Which operation preserves all pairwise displacements?",
        ("Translate every point and query by the same vector. Can exact Euclidean nearest-neighbour identities change?",
         "No. The common shift cancels from every displacement, preserving distances and ties."),
        ("In two dimensions stretch only the horizontal coordinate of every point and query. Can exact Euclidean nearest-neighbour identities change?",
         "Yes. A neighbour directly to the side may become farther away than one directly above.")),
    ("naive-bayes", 1): (
        "Is an absence observed, or is the feature unobserved?",
        ("A symptom is more common in class A than in B, with both probabilities strictly between zero and one. You confirm its absence. Which class does this evidence favour?",
         "B. Absence is more likely in class B, so the evidence shifts the odds towards B."),
        ("A symptom is more common in class A than in B. You have no measurement and missingness is uninformative. Does that absence of data favour B?",
         "No. Both symptom values remain possible. Marginalising over them leaves the odds unchanged.")),
    ("naive-bayes", 3): (
        "Compare what the evidence says with how common the classes were beforehand.",
        ("Two classes are equally likely beforehand. An observation is more likely under A than B. Under equal error costs which class should you choose?",
         "A. The prior odds are even, so the likelihood advantage gives A the larger posterior probability."),
        ("An observation is twice as likely under A as under B, but A is extremely rare. Must A be the more probable class afterwards?",
         "No. The prior disadvantage can outweigh a modest likelihood advantage.")),
    ("decision-costs", 1): (
        "Compare the certain cost of protection with the expected damage it prevents.",
        ("A fixed-price intervention prevents all damage. If potential damage grows at a fixed positive event probability, does protection become more or less attractive under expected cost?",
         "With positive event probability it becomes more attractive. The expected damage avoided rises while the intervention cost stays fixed."),
        ("A fixed-price intervention prevents all damage if an event occurs. If its price rises while risk and damage stay fixed, does protection become more or less attractive under expected cost?",
         "Less attractive. The benefit in expected damage avoided stays fixed and the action costs more.")),
    ("decision-costs", 3): (
        "Does an event’s probability describe the whole consequence?",
        ("One of two sites can be protected for free. Each would suffer the same positive loss if hit. To minimise expected damage, should the higher-risk site be protected?",
         "Yes. With equal damage, the larger probability gives the larger expected saving."),
        ("One of two sites can be protected for free. The lower-risk site faces much greater damage if hit. Is higher risk alone enough to decide?",
         "No. Compare expected savings. A lower probability can be outweighed by larger damage.")),
    ("paired-errors", 1): (
        "Does winning a case say how large the advantage was?",
        ("A model wins on most cases but loses badly on a few. Must it have the lowest mean loss of the two models?",
         "No. A few severe losses can outweigh many narrow wins."),
        ("Two models differ by exactly the same absolute amount on every case. One wins on most cases. Must it have lower mean loss with equal case weights?",
         "Yes. Every advantage has the same size, so the majority of wins decides the sign of the average difference.")),
    ("regularisation", 3): (
        "Can the intercept absorb a change without changing the penalty?",
        ("Every response rises by the same amount in a linear least-squares model with a positive ridge penalty on all slopes and an unpenalised intercept. Do the fitted slopes change?",
         "No. Moving the intercept by that amount restores every residual at the same penalty. With a positive ridge penalty the optimal slopes are unique."),
        ("Every response rises by the same amount in a ridge model without an intercept. Could the fitted slopes change?",
         "Yes. The shift can project onto a noncentred feature, changing the coefficient that best balances error and penalty.")),

    # Learning systems and representations
    ("ensembles-and-variance", 3): (
        "Which estimate adds more noise for the same weight?",
        ("Two unbiased estimates have independent errors of unequal positive variance. In a minimum-variance unbiased linear combination, should the noisier estimate carry more weight?",
         "No. Independent errors call for weights proportional to inverse variance, favouring the more precise estimate."),
        ("Two unbiased estimates have independent errors of equal positive variance. Can unequal weights lower the variance below that of the simple average while preserving unbiasedness for every target?",
         "No. The weights must sum to one. With equal variances their squared contributions are smallest when balanced.")),
    ("density-and-alerts", 1): (
        "Which side of the physical boundary does the kernel reach?",
        ("A symmetric uniform kernel around a positive measurement has half-width greater than that measurement. Can the estimate assign probability to negative values?",
         "Yes. Part of the kernel crosses zero. A boundary correction may be needed for nonnegative data."),
        ("A symmetric uniform kernel around a positive measurement has half-width smaller than that measurement. Can this kernel assign probability to negative values?",
         "No. Even its left edge stays above zero.")),
    ("shared-kernels", 3): (
        "Every use of the same parameter contributes to the same derivative.",
        ("A shared convolution bias receives equally strong but opposite loss derivatives from its only two sites. Will plain gradient descent change it?",
         "No. The signed contributions cancel in the derivative of the total loss."),
        ("A shared convolution bias receives positive loss derivatives from every site. Which way does plain gradient descent move it?",
         "Downwards. The positive contributions add and descent moves opposite to their sum.")),
    ("stride-and-pooling", 1): (
        "Does the shift preserve the boundaries of each pooling window?",
        ("A circular row of even length is max-pooled in non-overlapping pairs. A shift by two cells is applied before pooling. Can the set of output values change?",
         "No. Whole pairs move together, so only the locations of the pooled values change."),
        ("A circular row of even length is max-pooled in non-overlapping pairs. A shift by one cell is applied before pooling. Can the set of output values change?",
         "Yes. Two adjacent peaks can move from separate pairs into the same pair, hiding the smaller peak.")),
    ("word-representations", 1): (
        "Which information does a mean over tokens discard?",
        ("An encoder averages fixed token vectors. Its input is reversed without changing any tokens. Can the representation change?",
         "No. A plain mean ignores order, so the sum and token count stay unchanged."),
        ("An encoder averages fixed token vectors. One token is repeated while others stay fixed. Can the representation change?",
         "Yes. Repetition pulls the mean towards that token unless its vector already equals the old mean.")),
    ("latent-semantics", 1): (
        "A rank-one approximation retains one singular component.",
        ("A term matrix has two equally strong leading singular directions. Must separate rank-one fits retain the same direction?",
         "No. Retaining either leading component gives the same squared reconstruction error, so the direction is ambiguous."),
        ("A term matrix has one singular value strictly larger than all others. Can exact best rank-one fits disagree on the leading left singular line under squared error?",
         "No. The leading line is unique. Sign flips of the singular vectors may still occur.")),
    ("relative-embeddings", 1): (
        "A classifier expects each score in a particular position.",
        ("A classifier compares two unequal anchor scores by subtracting the second from the first. What happens if prediction reverses just the anchor order?",
         "The sign flips. The old second score is now first, reversing the comparison."),
        ("A classifier adds two anchor scores with equal weights. What happens if prediction reverses just the anchor order?",
         "The sum stays unchanged. Equal weights make the combination insensitive to order.")),
    ("attention-heads", 3): (
        "An attention pattern selects a weighted combination of values.",
        ("Two attention heads use identical weights but their value vectors can differ. Must their weighted outputs match?",
         "No. Even identical weights can pick out different information when applied to different values."),
        ("Two attention heads use identical weights and identical value vectors at every token. Can their outputs differ before any later projection?",
         "No. They apply the same weighted sum to the same vectors. A later projection may treat them differently.")),

    # Signal processing and imaging
    ("fourier-modes", 3): (
        "A real signal has conjugate symmetry in its discrete Fourier transform.",
        ("A real sequence has a nonzero Fourier coefficient at a bin distinct from its negative-frequency partner. Could that partner be zero?",
         "No. The two coefficients are conjugates, so they have equal magnitude."),
        ("A complex sequence has a nonzero Fourier coefficient at a bin distinct from its negative-frequency partner. Could that partner be zero?",
         "Yes. A complex exponential centred on just that bin needs no matching opposite-frequency component.")),
    ("fourier-bins", 3): (
        "How many whole cycles of the complex tone fit inside the record?",
        ("A noiseless complex tone sits exactly on a DFT bin. With a rectangular window and no padding, must its energy spread to other bins?",
         "No. The matching Fourier basis vector is orthogonal to the others, so a single bin suffices."),
        ("A noiseless complex tone sits halfway between two DFT bins. With a rectangular window and no padding, can a single bin reproduce it?",
         "No. A single bin would complete an integer number of cycles over the record. The mismatch causes spectral leakage.")),
    ("fft-scaling", 1): (
        "Check the normalisation of the forward and inverse sums together.",
        ("For a nonzero record longer than one sample, both FFT directions use opposite signs and no scaling. Is the reconstruction amplitude correct?",
         "No. The pair multiplies the signal by the record length. Divide by that length once."),
        ("A forward FFT divides by record length and its inverse uses the opposite sign without scaling. Is another division needed?",
         "No. The forward transform has already supplied the required normalisation.")),
    ("fft-scaling", 3): (
        "Repeated copies combine coherently at an original bin frequency.",
        ("An exact record is repeated twice end to end. In an unnormalised DFT, does the magnitude of a nonzero component at the same physical bin frequency grow?",
         "Yes. Both copies contribute in phase at that frequency, doubling the magnitude."),
        ("An exact record is repeated twice end to end. In a DFT divided by total sample count, does the magnitude at an original bin frequency grow?",
         "No. The doubled raw sum is offset by the doubled sample count.")),
    ("spectrograms", 1): (
        "Compare the distance between frame starts with the frame width.",
        ("The hop in a spectrogram is shorter than its frame width. Can adjacent columns use some of the same samples?",
         "Yes. The next frame begins before the previous frame has ended, so the frames overlap."),
        ("The hop in a spectrogram equals its frame width. Can adjacent complete frames use any of the same samples?",
         "No. The next frame begins immediately after the previous frame’s last sample.")),
    ("filter-before-decimating", 1): (
        "Which phases of the wave are observed on the retained grid?",
        ("Retained samples fall exactly twice per cycle of a sinusoid with unknown phase. Must its amplitude be recoverable?",
         "No. The samples might all land on zero crossings, hiding the amplitude."),
        ("Retained samples fall exactly four times per cycle of a single sinusoid of known frequency. Can a nonzero amplitude vanish in every noiseless sample over a full cycle?",
         "No. Consecutive samples span a quarter cycle, so they cannot both lie on zero crossings.")),
    ("image-distance", 1): (
        "Compare each image’s deviation from its own mean.",
        ("Two unclipped images differ only by a uniform additive brightness offset. Will subtracting each image’s own mean make them identical?",
         "Yes. The mean shifts by exactly the same amount as every pixel, so the offset cancels."),
        ("Two nonconstant unclipped images differ only by a doubling of every intensity. Will subtracting each image’s own mean make them identical?",
         "No. Doubling scales the deviations as well as the mean. Centring alone leaves the scale difference.")),
    ("image-distance", 3): (
        "What happens to ordering when distances are squared?",
        ("For a fixed query image, could squaring every Euclidean distance change the nearest neighbours in exact arithmetic?",
         "No. Squaring is strictly increasing on nonnegative values. Both ordering and ties are preserved."),
        ("For a fixed query image, could rounding every Euclidean distance to a whole number change the set of nearest neighbours?",
         "Yes. Two distinct distances may round to the same number, creating a new tie.")),

    # Sequential decisions
    ("policy-returns", 1): (
        "Compare a certain reward with a gamble of the same mean.",
        ("One policy guarantees the target return. Another pays zero or twice that positive target with equal probability. Which best avoids falling below the target?",
         "The guarantee. Both policies have the same mean, but the gamble falls short half the time."),
        ("One policy guarantees the target return. Another pays zero or twice that positive target with equal probability. Which is better if only expected return matters?",
         "They tie. The gamble’s equal upside and downside cancel in expectation.")),
    ("value-and-policy-iteration", 3): (
        "Does the weight assigned to each future payment shrink?",
        ("A state pays the same positive reward forever. With no discounting, can repeated value updates from zero settle at a finite value?",
         "No. Each sweep adds the same positive amount, so the estimates grow without bound."),
        ("A state pays the same positive reward forever. With a discount strictly between zero and one, can repeated value updates from zero settle at a finite value?",
         "Yes. Each new contribution is a smaller fraction of the preceding one, giving a convergent geometric sum.")),
    ("returns-and-bootstraps", 1): (
        "Which target still contains randomness from future rewards?",
        ("The first reward and successor are fixed. Later rewards are random. With positive discount and the exact successor value, does a one-step target add uncertainty compared with the full return?",
         "No. The one-step target uses a fixed conditional expectation. It has the same mean and removes the later reward noise."),
        ("The first reward and successor are fixed. With positive discount and an overestimated successor value, is the one-step target unbiased for the expected full return?",
         "No. Substituting a value that is too high pushes the target upwards, even when the first transition is known.")),
    ("returns-and-bootstraps", 3): (
        "Where does the estimated continuation enter?",
        ("A two-step episode uses a successor estimate that is too high. With positive discount, could waiting for the actual second reward remove that estimation error?",
         "Yes. The full return uses the observed reward in place of the faulty estimate, though reward noise can remain."),
        ("A two-step episode uses a successor estimate that is too high. With discount zero, does this bias the starting one-step target?",
         "No. A zero discount removes the continuation entirely. Only the immediate reward matters.")),
    ("multistep-returns", 1): (
        "Trace the effect of an equal error in the value estimate used at each horizon.",
        ("With discount strictly between zero and one, does a fixed bootstrap error affect a longer nonterminal target more or less?",
         "Less. The same error passes through more factors smaller than one."),
        ("With discount one, does using a longer nonterminal target automatically attenuate a fixed bootstrap error?",
         "No. Every discount factor equals one, so the error passes through unchanged.")),
    ("shared-features", 1): (
        "Can the predictor distinguish the inputs at all?",
        ("Two states have identical features but different desired values. Can a single linear predictor fit both exactly?",
         "No. Identical feature vectors give the same prediction for every choice of weights."),
        ("Two states have linearly independent feature vectors. Can an unrestricted linear predictor fit arbitrary desired values on these two states?",
         "Yes. The two independent rows give full row rank, so every pair of outputs is attainable.")),
    ("shared-features", 3): (
        "A plain gradient step on one linear prediction points along its feature vector.",
        ("Two linear predictions use orthogonal features and no intercept. Can a plain gradient step on the first squared error change the second prediction?",
         "No. The weight change lies along the first feature and has zero projection on the second."),
        ("Two linear predictions originally use orthogonal features. Append a shared constant feature of one. Can a plain gradient step on the first squared error now change the second prediction?",
         "Yes. The shared intercept creates a nonzero inner product. A nonzero update now affects both predictions.")),
    ("eligibility-traces", 1): (
        "A trace-weighted update uses the current trace as well as the prediction error.",
        ("A new feature exactly cancels the retained part of an accumulating trace. Must a nonzero prediction error change this weight?",
         "No. The new trace is zero, so even a large error gives no trace-weighted change."),
        ("A new feature reinforces a nonzero retained trace. With a positive learning rate and nonzero prediction error, does the ordinary scalar trace update change this weight?",
         "Yes. The reinforced trace and the error are both nonzero, giving a nonzero update.")),
    ("replay-targets", 3): (
        "Compare which quantities can change when taking a derivative.",
        ("A frozen target and a target depending on the trained weight have the same current value. Must their squared-error gradients agree?",
         "No. At nonzero error, a moving target’s derivative can change the gradient even when the two losses currently match."),
        ("A frozen target and a target depending on the trained weight have the same current value. If both are differentiated as constants, do their squared-error gradients agree for the same prediction?",
         "Yes. Once both targets are treated as constants, only the prediction derivative enters, with the same current error.")),
}


def _decks():
    """Keep the original scenarios alongside the new standalone questions."""
    decks = {}
    for bank in (intuition_geometry, intuition_statistics, intuition_systems):
        for slot, cards in bank.CARDS.items():
            if slot in decks:
                raise ValueError(f"Duplicate Intuition set {slot}")
            hint, first, second = CONTRASTS[slot]
            pair = tuple(Task(ask, None, hint, why) for ask, why in (first, second))
            decks[slot] = pair + tuple(Task(ask, None, clue, why) for ask, clue, why in cards)
    return decks


# Both earlier forms turned on the same condition in these skills. The source
# form moves into the destination's pool, leaving space for a new question.
MERGED = {("spectral-bounds", 1): 3, ("ratios", 3): 1, ("shared-noise", 3): 1}


# One old interval form interleaved two different questions. Give prediction
# its own place in the challenge form alongside the old duplicate-data task.
def _interval(seed, coverage):
    return Task(*core_skills.mean_interval(Random(seed).randint(2, 15), coverage=coverage))


PREDICTIONS = {core_skills.mean_interval(n, coverage=False)[0] for n in range(2, 16)}


def _original(key, form, seed):
    """Choose one example of a previous reasoning task, preserving seeded variety."""
    if (key, form) == ("intervals", 1):
        return _interval(seed, True)
    other = 4 - form
    if (key, other) in MERGED:
        return baseline(key, other if seed % 2 else form, seed // 2)
    if key == "gaussian-radius":
        # The old contrast mixed a rotation question with a radial-density question.
        hint, radial, sector = CONTRASTS[key, 3]
        if form == 3:
            return Task(radial[0], None, hint, radial[1])
        if seed % 2:
            return Task(sector[0], None, "Compare the density before and after the rotation.", sector[1])
        seed //= 2
    return baseline(key, form, seed)


def _extensions():
    banks = (intuition_algebra, intuition_logic, intuition_counting, intuition_calculus,
             intuition_probability, intuition_estimation, intuition_models, intuition_evaluation,
             intuition_networks, intuition_signals, intuition_decisions)
    cards = {}
    for bank in banks:
        for slot, entries in bank.CARDS.items():
            if slot in cards or slot in DECKS:
                raise ValueError(f"Duplicate Intuition set {slot}")
            cards[slot] = tuple(Task(ask, None, clue, why) for ask, clue, why in entries)
    return cards


DECKS = _decks()
DECKS.update({(key, form): tuple(issue(key, form, i) for i in range(10))
              for key in SIGNALS for form in (1, 3)})
EXTENSIONS = _extensions()
NEW_QUESTIONS = {task.ask for cards in EXTENSIONS.values() for task in cards}
for slot, cards in EXTENSIONS.items():
    first = () if slot in MERGED else (_original(*slot, 0),)
    if slot == ("intervals", 3):
        first += (_interval(0, False),)
    DECKS[slot] = first + cards


def question(key: str, form: int, seed: int) -> Task:
    """The low part of a seed selects the decision, the rest its example."""
    if form not in (1, 3):
        raise ValueError("Intuition requires form 1 or 3")
    deck = DECKS[key, form]
    example, index = divmod(seed, len(deck))
    if (key, form, index) == ("intervals", 3, 1):
        return _interval(example, False)
    if index == 0 and (key, form) in EXTENSIONS and (key, form) not in MERGED:
        return _original(key, form, example)
    return deck[index]


def _group(key, form, ask):
    if (key, form) not in EXTENSIONS or ask in NEW_QUESTIONS:
        return ask
    if key == "intervals" and ask in PREDICTIONS:
        return "original-prediction"
    if key == "gaussian-radius" and ask == CONTRASTS[key, 3][2][0]:
        form = 1
    return f"original-{MERGED.get((key, form), form)}"


def identity(a):
    """Keep number changes and paired cases together, including saved snapshots."""
    if a.reasoning:
        return a.reasoning
    if a.form in (0, 2) and a.key not in SIGNALS:
        from .calculations import original_group
        return original_group(a.key, a.form)
    if a.mode != "intuition" and (a.key, a.form) in CONTRASTS:
        return a.task.ask  # A separate mixed challenge replaced in direct Intuition.
    return _group(a.key, a.form, a.task.ask)


def rated_groups(rows):
    return {identity(a) for a in rows if a.result in ("independent", "assisted")}


def draw(key, rows, views, rng):
    """Balance exposures, alternate forms and reshuffle without immediate repeats."""
    cards = {_group(key, form, task.ask): (form, index) for form in (1, 3)
             for index, task in enumerate(DECKS[key, form])}
    # Mixed work can establish evidence, but only direct visits advance this deck.
    # Repeated numerical examples saved before grouping count as one old visit.
    history = []
    counts = Counter()
    for row in rows:
        if row.mode != "intuition":
            continue
        name = identity(row)
        if name in cards:
            history.append(name)
            if row.reasoning or name == row.task.ask:
                counts[name] += 1
            else:
                counts[name] = 1
    for name, skips in views:
        if name in cards:
            counts[name] += skips
            history.append(name)
    last_form = cards[history[-1]][0] if history else 3
    recent = set(history[-8:])

    def priority(name):
        return counts[name], cards[name][0] == last_form, name in recent, rng.random()

    selected = min(cards, key=priority)
    form, index = cards[selected]
    seed = index + len(DECKS[key, form]) * rng.getrandbits(40)
    return form, seed, question(key, form, seed), selected, selected in rated_groups(rows)
