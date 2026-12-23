"""Calculation demands in the original bank and new exercises with eight data sets each."""

from math import comb, factorial

AUDIT = {
    "vectors": ("Squared net displacement", "Recover a component from a dot product"),
    "span": ("Complete a vector in a plane", "Enforce dependence of two directions"),
    "basis-change": ("Extract a coordinate", "Recover a basis entry from coordinates"),
    "polynomial-bases": ("Match a shifted linear coefficient", "Recover a shift from a monomial coefficient"),
    "linear-maps": ("Apply images of standard basis vectors", "Isolate a coordinate response from two probes"),
    "elimination": ("Solve by row reduction", "Test consistency of dependent rows"),
    "rank-nullity": ("Count free directions", "Infer shape from both nullities"),
    "determinants": ("Signed area multiplier", "Recover a matrix entry from orientation and area"),
    "block-products": ("Infer Kronecker dimensions by the product rule", ""),
    "orthogonality": ("Enforce a zero dot product", "Remove a parallel component"),
    "orthogonal-fit": ("Fit a slope through zero", "Recover a data coordinate from a projection"),
    "qr": ("Compute a projection coefficient", "Back substitute after rotating the target"),
    "metric-fit": ("Weighted constant fit", "Infer relative reliability from the fit"),
    "minimum-norm": ("Find one shortest solution coordinate", "Recover the constraint from a shortest solution"),
    "eigenvectors": ("Read a multiplier from an eigenpair", "Enforce an eigenvector by completing a matrix"),
    "spectrum": ("Maximise a symmetric quadratic form", "Infer its minimum from trace and maximum"),
    "diagonalisation": ("Propagate a pair of eigenmodes", "Recover a multiplier from two passes"),
    "spectral-bounds": ("Locate the right edge of row discs", "Find a strict stability threshold"),
    "adjoints": ("Apply a complex scalar adjoint", "Reconstruct an entry from the transpose action"),
    "matrix-structure": ("Reflect across a line", "Recover a reflected entry from length and sign"),
    "normal-matrices": ("Compare row and column energies for normality", ""),
    "positive-definite": ("Choose a diagonal entry by a minor test", "Lift the spectrum by a uniform shift"),
    "matrix-norms": ("Sum squared entries", "Recover a magnitude from a Frobenius norm"),
    "cholesky": ("Extract a triangular pivot", "Rebuild a diagonal from a partially known factor"),
    "svd": ("Rank truncation error", "Recover a singular value from volume"),
    "polar-factors": ("Trace of the positive stretch", "Recover a stretch from an output length"),
    "matrix-calculus": ("Differentiate a squared residual", "Recover an output error from a weight derivative"),
    "logic-tables": ("Count assignments satisfying an implication", "Count monotone bit strings"),
    "quantifiers": ("Bound an input-dependent witness", "Choose a shared centre"),
    "counterexamples": ("Count modular counterexamples", "Locate the first failed inequality"),
    "induction": ("Sum odd increments", "Match an inductive sum coefficient"),
    "recursive-trees": ("Leaf count by edge balance", "Sum complete binary levels"),
    "functions-and-sets": ("Count functions with a given image size", "Count a modular preimage"),
    "relations": ("Count strict subset pairs", "Count proper multiples"),
    "infinite-lists": ("Rank a binary string", "Unrank a signed integer"),
    "pigeonhole": ("Minimise worst occupancy", "Force a repeated coordinate pair"),
    "counting-identities": ("Count marked subsets", "Combine two groups by team size"),
    "overlap": ("Count a union of multiples", "Recover overlap from exclusive counts"),
    "adjacency": ("Count closed triples", "Recover edge count from a matrix trace"),
    "graph-walks": ("Count variable-length walks recursively", "Count monotone lattice routes"),
    "euclid": ("Synchronise cycles", "Recover a factor using gcd and lcm"),
    "congruences": ("Count linear congruence solutions", "Find a modular inverse"),
    "complex-roots": ("Use a conjugate root pair", "Rationalise a reciprocal"),
    "polynomial-division": ("Evaluate a linear remainder", "Match a quotient coefficient"),
    "polynomial-gcd": ("Evaluate a monic common factor", "Force a shared root"),
}


def extra(key, n):
    if key == "vectors":
        return (
            (f"Find the work of force ({n},−2) N over displacement (3,4) m in joules.", 3*n-8, "Include signs.", f"The dot product is 3 × {n} − 8."),
            (f"A vector has length 10 and first entry {n}. Find the first entry of its unit direction.", n/10, "Keep its orientation.", f"Divide every component by 10, giving {n}/10."),
            (f"Find the largest possible distance between tips of vectors of lengths {n} and 5 sharing a tail.", n+5, "Compare opposite and parallel directions.", f"Opposite vectors attain the upper bound {n} + 5."),
            (f"The midpoint of A and B is ({n},4) and A=(3,1). Find B’s horizontal coordinate.", 2*n-3, "Use the mean coordinate.", f"Twice {n} equals 3 plus the missing coordinate."),
            (f"Two unit vectors have dot product {n/10}. What is their squared Euclidean distance?", (10-n)/5, "Expand the squared difference.", f"The two self-products sum to 2. Subtract twice {n/10}."),
            (f"A particle starts at (1,2) and moves with velocity (2,−1). When does its second coordinate first reach {1-n}?", n+1, "Use only vertical motion.", f"Set 2 − t equal to {1-n}, giving t = {n+1}."),
        )
    if key == "span":
        return (
            (f"How many vectors are needed at minimum to span the hyperplane of vectors with zero coordinate sum in dimension {n+2}?", n+1, "Choose free coordinates.", f"All but the last coordinate can be chosen independently, giving {n+1}."),
            (f"Subspaces U and V have dimensions {n+1} and {n+2}. Their intersection has dimension 2. Find the dimension of their combined span.", 2*n+1, "Account for shared directions.", f"Subtract two from {n+1} + {n+2} to count the intersection once."),
            (f"A spanning list of {n+6} vectors contains a basis of size 4. How many entries can be removed at most without changing the span?", n+2, "Keep a minimal spanning set.", f"Retain four independent vectors and discard {n+6} − 4."),
            (f"Find the coefficient on (1,2) when ({n+3},{2*n+3}) is written using (1,2) and (1,1).", n, "Cancel the equal-coordinate direction.", f"Subtract the first coordinate from the second. Only the first generator contributes, giving {n}."),
            (f"All linear combinations of (1,−1,0) and (0,1,−1) have zero coordinate sum. For which t does adjoining ({n},2,t) fail to span three dimensions?", -n-2, "Check the dimension of the initial span.", f"Two independent vectors already fill the zero-sum plane. Require {n} + 2 + t = 0."),
            (f"Nonnegative combinations of (1,−2) and (1,3) have first coordinate {n}. What is the greatest possible second coordinate?", 3*n, "Split a fixed coefficient sum.", f"Put all {n} units on the generator with second component 3."),
        )
    if key == "basis-change":
        return (
            (f"Coordinates in basis (1,2),(3,−1) are (2,{n}). Find the standard second component.", 4-n, "Form the weighted sum.", f"The second row contributes 4 − {n}."),
            (f"A vector has coordinates (1,{n}) in basis (1,0),(2,1). Find its first coordinate in basis (1,0),(−1,1).", 1+3*n, "Go through standard coordinates.", f"Standard x is {1+2*n}. The second new basis term contributes −{n}, leaving {1+3*n}."),
            (f"A unit coordinate square uses basis (2,1),(−1,{n}). What is its physical area?", 2*n+1, "Use the basis matrix.", f"The absolute determinant is 2 × {n} + 1."),
            (f"A vector has first coordinate {3*n} in a basis. Triple its first basis vector only. What is the new first coordinate?", n, "Preserve the represented vector.", f"The coefficient must shrink by three, giving {3*n}/3."),
            (f"For basis (1,{n}),(0,1), a row (a,b) extracts the second basis coordinate from a standard vector. Find a.", -n, "Test both basis vectors.", f"The second input forces b=1. The first requires a + {n} = 0."),
            (f"Two basis coordinates are 1 and −2. The basis vectors are unit length with mutual dot product {n/10}. Find the squared physical length.", (25-2*n)/5, "Retain the cross term.", f"The Gram quadratic form gives 1 + 4 − 4 × {n/10}."),
        )
    if key == "polynomial-bases":
        return (
            (f"In basis 1, x, x(x−1), coordinates are (1,2,{n}). Find the value at 3.", 7+6*n, "Evaluate each basis term.", f"The sum is 1 + 6 + 6 × {n}."),
            (f"How many coordinates specify an arbitrary even polynomial of degree at most {2*n}?", n+1, "Include the constant.", f"The allowed exponents run from 0 to {2*n} by twos."),
            (f"In basis 1, x, x(x−1), a quadratic has values 1, 3 and {2*n+5} at 0, 1 and 2. Find its last coordinate.", n, "Build the interpolant one node at a time.", f"The first two terms give 1 + 2x. The remaining {2*n} at x=2 equals twice the last coordinate."),
            (f"A quadratic is written in basis 1, x−3, (x−3)². Its second derivative is {4*n}. Find the last coordinate.", 2*n, "Differentiate the basis twice.", f"Only the last term survives, with multiplier two. Halve {4*n}."),
            (f"In basis 1−x, x, a line has first coordinate 2 and value {n+1} at x=0.5. Find the second coordinate.", 2*n, "Compare the two weights at the midpoint.", f"The coefficients average to {n+1}. Double this and subtract 2."),
            (f"Which t makes 1, x+{n}x² and 2x+t x² linearly dependent?", 2*n, "Compare the nonconstant terms.", f"The last polynomial must be twice the middle one. Thus t=2 × {n}."),
        )
    if key == "linear-maps":
        return (
            (f"Apply x ↦ (x,2x), then (u,v) ↦ u−{n}v. Find the scalar output for x=3.", 3-6*n, "Respect composition order.", f"The intermediate pair is (3,6). Return 3 − 6 × {n}."),
            (f"The linear map T(x,y)=(x+2y,y) sends a point to ({n},3). Find its original x.", n-6, "Undo the shear.", f"The unchanged y equals 3, so subtract 6 from {n}."),
            (f"Linear maps go from dimension {n+1} to dimension 4. How many independent real matrix entries specify one?", 4*(n+1), "Count basis images.", f"Each of {n+1} columns needs four entries."),
            (f"A nonzero real linear map on the plane sends (1,{n}) and (3,0) to the same output. For which y is (4,y) in its kernel?", -2*n, "Find an input in the kernel.", f"The difference (2,−{n}) spans the kernel since the map is nonzero. Doubling it gives (4,−{2*n})."),
            (f"An affine sensor reads {n+6} at input 2 and has slope 3. What constant should be subtracted to make the sensor linear?", n, "Evaluate the original rule at zero.", f"The offset is {n+6} − 6. Removing it makes the reading 3x."),
            (f"A real linear functional vanishes on (1,{n}). Its value at (0,1) is 3. Find its value at (1,0).", -3*n, "Decompose a kernel vector.", f"Zero is the requested value plus {n} times three."),
        )
    if key == "elimination":
        return (
            (f"Rows start with (2,3) and (6,{n+1}). Eliminate the second row’s first entry using the first row. What is its new second entry?", n-8, "Find the pivot multiplier.", f"Subtract three first rows. The new entry is {n+1} − 9."),
            (f"A triangular system has last equation 2z=4 and middle equation 3y+z={3*n+2}. Find y.", n, "Start at the bottom.", f"Use z=2 and divide {3*n+2} − 2 by three."),
            (f"Reduction leaves {n+3} unknowns and two pivots in a consistent system. How many free parameters remain?", n+1, "Separate pivot columns.", f"The {n+3} unknowns include two dependent variables, leaving {n+1} free."),
            (f"Rows (1,{n}) and (3,t) must give second pivot 2 without swapping or scaling. Find t.", 3*n+2, "Undo the elimination.", f"The pivot t − 3 × {n} equals 2."),
            (f"A pivot column starts with −{n}, 10, 1. After partial pivoting, which multiple of the pivot row should be subtracted from the original first row to clear its first entry?", -n/10, "Choose the largest magnitude before dividing.", f"The pivot becomes 10. Divide the old first entry −{n} by 10."),
            (f"In a system reduced to x−2y={n}, z=1, find x when the free variable equals 3.", n+6, "Parameterise the pivot variable.", f"Setting y=3 in x={n}+2y gives {n+6}."),
        )
    if key == "rank-nullity":
        return (
            (f"A matrix has {n+2} nonzero columns. Exactly two are copies of one another and the distinct columns are independent. How many independent rows can be chosen at most?", n+1, "Compare row and column spaces.", f"Removing one copy leaves {n+1} independent columns. Row rank equals column rank."),
            (f"A matrix of rank {n+2} has 15 rows. How many independent compatibility conditions constrain the right-hand side?", 13-n, "Consider the left null space.", f"The image has codimension 15 − {n+2}."),
            (f"A rank-{2*n+3} map is followed by a second map whose kernel meets the first map’s image in dimension 2. Find the composite rank.", 2*n+1, "Restrict the second map.", f"The second map removes two dimensions from {2*n+3}."),
            (f"A square matrix of size 12 has rank {n}. What minimum rank must a correction have to make the sum invertible?", 12-n, "Bound the rank of a sum.", f"A correction must supply 12 − {n} dimensions. Map a kernel basis to an image complement and vanish on a complementary domain."),
            (f"A real matrix A has {2*n+3} columns and nullity three. Find the rank of its Gram matrix AᵀA.", 2*n, "Compare kernels.", f"Since xᵀAᵀAx is the squared length of Ax, the kernels agree. Both ranks are {2*n+3} − 3."),
            (f"A block diagonal matrix has nullity {n+6}. One block has nullity 2. Find the other block’s nullity.", n+4, "Separate the two sets of variables.", f"Independent kernel dimensions add, so subtract two from {n+6}."),
        )
    if key == "determinants":
        return (
            (f"An upper triangular matrix has diagonal −2, 3, {n}. Find its determinant.", -6*n, "Only one permutation survives.", f"Multiply −2, 3 and {n}."),
            (f"Square A and B have determinants {n} and −4. Find det(AᵀB).", -4*n, "Apply the product rule.", f"Transposing preserves {n}, then multiply by −4."),
            (f"A 3 by 3 matrix has determinant {n}. What is the determinant after doubling every entry?", 8*n, "Count scaled rows.", f"Each of three rows doubles the determinant, giving 8 × {n}."),
            (f"Swapping two rows and then multiplying one row by three yields determinant {6*n}. Find the original determinant.", -2*n, "Undo both changes.", f"Divide {6*n} by −3 because the swap reverses the sign."),
            (f"For invertible A, det(A⁻¹)=1/{n+1}. Find det(A²).", (n+1)**2, "Use AA⁻¹=I.", f"The original determinant is {n+1}. Square it."),
            (f"Suppose det(A)=−2 and replacing column two of A by b gives determinant {2*n}. Find the second component of the solution of Ax=b.", -n, "Use multilinearity in the replaced column.", f"Only the original second column contributes without duplication. Divide {2*n} by −2."),
        )
    if key == "block-products":
        return (
            (f"Let A have top row (1,−{n}) and let B have bottom-right entry 3. Find the bottom-right entry of the top-right block of A ⊗ B.", -3*n, "Use one scalar per block.", f"The top-right block is −{n} times B."),
            (f"Square blocks A and D have traces {n} and 5. Find the trace of the block diagonal matrix containing them.", n+5, "Track the main diagonal.", f"The diagonal entries contribute {n} + 5."),
            (f"For square A and B with ranks {n} and 3, find the rank of A ⊗ B.", 3*n, "Pair independent column directions.", f"Products of column bases give {n} × 3 independent directions spanning the product image."),
            (f"A and B have respectively {n+1} and 4 nonzero entries. How many nonzero entries does A ⊗ B contain?", 4*(n+1), "Inspect the nonzero blocks.", f"Each of {n+1} nonzero blocks contains four nonzeros."),
            (f"An upper block triangular matrix has determinant {5*n}. Its first diagonal block has determinant −5. Find the determinant of its only other diagonal block.", -n, "Ignore the off-diagonal block.", f"The diagonal block determinants multiply. Divide {5*n} by −5."),
            (f"The block equations are x + y = {n+4}, 2x + 3y = {3*n+9} for scalar blocks. Eliminate x. Find y.", n+1, "Use the first block equation as pivot.", f"Subtract twice the first equation from the second. The new coefficient is one and the right side is {n+1}."),
            (f"A ⊗ B acts on u ⊗ v with nonzero u and v. Given Au=2u and the output is {2*n+2} times the input, find the multiplier of v under B.", n+1, "Split the tensor action.", f"The two factors multiply their gains. Divide {2*n+2} by two."),
        )
    if key == "orthogonality":
        return (
            (f"Perpendicular vectors have lengths 3 and {n}. Find the squared length of their difference.", n*n+9, "Inspect the cross term.", f"The dot product vanishes. Add 9 and {n}²."),
            (f"Find the scalar component of ({5*n},−5) along the unit direction (3/5,4/5).", 3*n-4, "Keep the signed projection.", f"The dot product is 3 × {n} − 4."),
            (f"Find the dimension of the orthogonal complement of a rank-{n} column space in real dimension 12.", 12-n, "Extend an orthonormal basis.", f"Complete {n} basis directions to twelve."),
            (f"Two unit vectors have dot product {n/10}. What is the squared area of the parallelogram they span?", (100-n*n)/100, "Use a perpendicular height.", f"Height squared is 1 − ({n}/10)² by removing the parallel component. Base length is one."),
            (f"A length-10 vector has coordinates 3 and {n} along two orthonormal axes in three dimensions. Find the square of its third coordinate.", 91-n*n, "Use preservation of squared length.", f"Subtract 9 and {n}² from 100."),
            (f"Under the inner product with diagonal weights (w,1), (1,2) and (1,−{n}) are perpendicular. Find w.", 2*n, "Weight each component product.", f"Set w − 2 × {n} to zero."),
        )
    if key == "orthogonal-fit":
        return (
            (f"Find the minimum squared distance from ({n},2,1) to the plane x=0.", n*n, "Keep coordinates within the plane unchanged.", f"Only the first component remains in the residual, giving {n}²."),
            (f"A linear least-squares design has {n+4} independent columns in 15 dimensions. What is the trace of the residual projector?", 11-n, "Identify the rank of the residual projector.", f"The projector leaves the orthogonal complement unchanged and kills the fitted space. Its trace is 15 − {n+4}."),
            (f"A least-squares target has squared length {n+10}. Its fitted values have squared length 7. Find the residual sum of squares for a linear subspace fit.", n+3, "Use the normal equations.", f"Fit and residual are perpendicular, so subtract seven from {n+10}."),
            (f"A least-squares line with intercept fits x-values 0,1,2. Its residuals are ({n},r,s). Find r.", -2*n, "Use orthogonality to both design columns.", f"The sum of errors vanishes and r+2s=0. Hence s={n} and r={-2*n}."),
            (f"Fit a line with intercept. The mean point is (2,{n+1}) and the fitted slope is 3. Find the intercept.", n-5, "Check the average residual.", f"The line passes through the mean point, giving {n+1} − 6."),
            (f"A no-intercept design has perpendicular columns of squared lengths 4 and 9. The target’s dot product with the second is {9*n}. How much squared error does adding that column to the first remove?", 9*n*n, "Measure the new orthogonal projection.", f"The added coefficient is {9*n}/9. The energy removed is 9 × {n}²."),
        )
    if key == "qr":
        return (
            (f"QR with positive pivots starts from column ({3*n},{4*n}) and an independent second column. Find R₁₁.", 5*n, "Normalise the first column.", f"The column length is {n} times the hypotenuse of a 3–4–5 triangle."),
            (f"A thin QR factorisation of a {n+4} by 3 matrix has full column rank. How many entries are in its Q?", 3*(n+4), "Keep one column per direction.", f"Q has {n+4} rows and three columns."),
            (f"Square A=QR has det(Q)=−1 and diagonal of R equal to 2,3,{n}. Find det(A).", -6*n, "Use triangularity.", f"Multiply the orientation −1 by the diagonal product 6 × {n}."),
            (f"Column two of A=QR has squared norm {n*n+4}. With R₁₂=−2 and positive pivots, find R₂₂.", n, "Compare energies in the orthonormal coordinates.", f"Subtract four from {n*n+4} and take the positive square root."),
            (f"A thin full-rank QR solve gives Qᵀb=(1,2) with squared target norm {n+6}. What residual sum of squares is unavoidable?", n+1, "Measure what falls outside Q.", f"Subtract the captured energy 1 + 4 from {n+6}."),
            (f"For thin QR with first unit column (0.6,0.8) and R₁₁={5*n}, recover the first matrix entry A₁₁.", 3*n, "Rebuild the first column.", f"Only Q’s first column contributes, giving 0.6 × {5*n}."),
        )
    if key == "metric-fit":
        return (
            (f"With diagonal metric ({n},2), find squared distance between (1,2) and (3,1).", 4*n+2, "Take coordinate differences first.", f"The squared differences are four and one. Weight them by {n} and two."),
            (f"A covariance has diagonal ({n+1},4) and zero off-diagonal entries. Find the squared Mahalanobis norm of ({n+1},2).", n+2, "Invert the variances.", f"The first term is {n+1}²/{n+1} and the second is 4/4."),
            (f"Errors (1,−1) are measured by the symmetric metric with diagonal ({n+3},5) and off-diagonal 2. Find the quadratic cost.", n+4, "Include cross terms twice.", f"Diagonal contributions total {n+8} and the cross term subtracts four."),
            (f"A sensor with variance {n*n} is whitened by dividing by a positive scale. Which scale makes variance one?", n, "Variance scales quadratically.", f"Take the positive square root of {n*n}."),
            (f"For a metric with diagonal weights ({n},2), what slope must a line perpendicular to (1,1) have?", -n/2, "Test a direction (1,m).", f"Weighted orthogonality gives {n} + 2m = 0."),
            (f"A quadratic cost is evaluated as the ordinary squared norm of (x+{n}y,2y). Find the coefficient of y² in the equivalent original-coordinate metric.", n*n+4, "Expand both squares.", f"The first square adds {n}² and the second adds four."),
        )
    if key == "minimum-norm":
        return (
            (f"The equations x+y={2*n} and z=1 hold. Find the squared norm of the shortest solution.", 2*n*n+1, "Share the sum equally.", f"The shortest vector is ({n},{n},1). Add its three squared entries."),
            (f"For diagonal A with entries {n},0, find the first component of the minimum-norm least-squares solution to Ax=({n*(n+2)},5).", n+2, "Separate the impossible measurement.", f"Fit the first component by dividing {n*(n+2)} by {n}. Set the unseen variable to zero."),
            (f"A shortest solution has norm 4. Adding a null vector of length {n} gives another solution. Find its squared norm.", 16+n*n, "Use orthogonality to the kernel.", f"The cross term vanishes. Add 16 and {n}²."),
            (f"All solutions are (1,{n},0)+t(1,1,0). Which t minimises length?", -(n+1)/2, "Differentiate the squared length.", f"The optimal vector is perpendicular to (1,1,0). Solve 1+{n}+2t=0."),
            (f"Minimise x²+4y² subject to x+y={5*n}. Find y.", n, "Replace x using the constraint.", f"The derivative equation is 5y={5*n}."),
            (f"A system has shortest solution of norm {n}. Its right-hand side is multiplied by −3. Find the new minimum length.", 3*n, "Scale the full solution set.", f"Every new solution is −3 times an old one. Length scales by three."),
        )
    if key == "eigenvectors":
        return (
            (f"A matrix with rows (1,{2*n}) and (0,3) has eigenvector (x,1) at eigenvalue 3. Find x.", n, "Use the top row.", f"Equate x+{2*n} to 3x."),
            (f"For eigenvector v at eigenvalue −{n} of A, find the multiplier of v under A²+2I.", n*n+2, "Track each term on v.", f"The multiplier is (−{n})² + 2."),
            (f"The matrix A−3I has {n+5} columns and rank four. Find the dimension of the eigenspace at 3 for square A.", n+1, "Use the kernel.", f"Subtract four from {n+5} by rank-nullity."),
            (f"A maps v to {2*n}v for nonzero v. Which scalar t makes v a null vector of A+tI?", -2*n, "Shift the eigenvalue.", f"Require {2*n}+t=0."),
            (f"Real symmetric A has eigenvectors (1,{n}) and (x,2) for distinct eigenvalues. Find x.", -2*n, "Use the symmetry assumption.", f"Distinct eigenspaces are perpendicular, so x + 2 × {n} = 0."),
            (f"For invertible A, its inverse scales v by 1/{n+1}. How much does A stretch a unit vector along this direction?", n+1, "Apply A to both sides.", f"The multiplier of A is the reciprocal of 1/{n+1}."),
        )
    if key == "spectrum":
        return (
            (f"A real symmetric matrix has eigenvalues −{n+4},2,3. What is the greatest absolute value of a unit-vector quadratic form?", n+4, "Inspect both endpoints.", f"The extreme negative magnitude {n+4} exceeds three."),
            (f"The three eigenvalues of A are 2,−1,{n+2}. What is the trace of A²?", (n+2)**2+5, "Square each eigenvalue first.", f"Sum 4, 1 and {n+2}²."),
            (f"A unit vector has squared components 0.2 and 0.8 along orthonormal eigenvectors with eigenvalues −1 and {n}. Find its Rayleigh quotient.", (4*n-1)/5, "Use eigenvalue weights.", f"The weighted sum is −0.2 + 0.8 × {n}."),
            (f"A two-dimensional real symmetric matrix has determinant −{3*n} and largest eigenvalue 3. Find the other eigenvalue.", -n, "Use the eigenvalue product.", f"Divide −{3*n} by three."),
            (f"A real symmetric matrix has eigenvalues 1 and 11 only. A unit vector has quadratic value {n+1}. Find its squared projection length onto the 11-eigenspace.", n/10, "Split unit energy between the spaces.", f"Solve 1 + 10p = {n+1} for the high-space fraction p."),
            (f"For real symmetric A the eigenvalue span is from −{n} to 10. Which scalar t minimises the largest absolute eigenvalue of A+tI?", (n-10)/2, "Balance the shifted endpoints.", f"Require −{n}+t = −(10+t), centring the interval at zero."),
        )
    if key == "diagonalisation":
        return (
            (f"An eigenbasis is (1,0),(1,1) with multipliers 2 and {n+2}. Find entry (1,2) of the standard matrix.", n, "Expand the second standard vector.", f"Subtract the first eigenvector from the second. Its image has first entry {n+2} − 2."),
            (f"An eigenspace of dimension {n+1} and another of dimension 2 belong to distinct eigenvalues. How many eigenvectors can be taken from their union in one independent list?", n+3, "Combine bases of the spaces.", f"The sum is direct, so add {n+1} and two."),
            (f"A real diagonalizable A has eigenvalues −{n}, 0 and 1. Find the spectral radius of A−2I.", n+2, "Shift in the eigenbasis.", f"The shifted values are −{n+2}, −2 and −1. Take the largest magnitude."),
            (f"An operator scales (1,1) by 2 and (1,−1) by 3. Its output is ({2*n+3},{2*n-3}). What was the first input coordinate?", n+1, "Undo the two mode gains.", f"Output coefficients are {2*n} and 3. Divide by two and three, then add."),
            (f"A diagonalizable matrix has only eigenvalues 1 and 2, size 12 and trace {12+n}. How many entries of its diagonal form equal 2?", n, "Start with all ones.", f"Every two adds one above 12. The excess is {n}."),
            (f"A has exactly two distinct eigenvalues, 1 and {n+1}, and is diagonalizable. For what c is A² = cA − {n+1}I?", n+2, "Build an annihilating quadratic.", f"Expand (x−1)(x−{n+1}). The negative linear coefficient has magnitude {n+2}."),
        )
    if key == "spectral-bounds":
        return (
            (f"A matrix has first row (4,−{n},2,−1). Find the radius of its first row disc.", n+3, "Exclude the diagonal.", f"Sum {n}, 2 and 1 in magnitude."),
            (f"For rows (2,1) and (−{n},−5), what is the rightmost real coordinate of the first column disc?", n+2, "Apply the theorem to the transpose.", f"The first column centres at two and has radius {n}."),
            (f"Of {n+4} row discs, three lie strictly in the left half-plane and the rest strictly in the right half-plane. How many eigenvalues have positive real part, counting multiplicities?", n+1, "Use the separated cluster rule.", f"The two unions are disjoint. The right union contains as many eigenvalues as discs, namely {n+4} − 3."),
            (f"Two closed discs of radii {n} and 3 have integer real centres. What is the least separation of centres making them disjoint?", n+4, "Tangency still counts as overlap.", f"Distance must exceed {n} + 3. Take the next integer."),
            (f"A real symmetric matrix has every diagonal entry {n+3}. Off-diagonal absolute row sums are at most two. What sharp lower eigenvalue bound follows from these data by row discs?", n+1, "Use reality of the spectrum.", f"The leftmost possible endpoint is {n+3} − 2."),
            (f"The matrix with rows (0,1), ({n*n},0) is transformed to D⁻¹AD with D diagonal (1,t), t positive. Which t equalises the row radii?", n, "Apply column then row scaling.", f"The radii are t and {n*n}/t. Take the positive square root of {n*n}."),
        )
    if key == "adjoints":
        return (
            (f"Real vectors satisfy Au=(2,{n}) and v=(3,−1). What is the dot product of u with Aᵀv?", 6-n, "Move the operator.", f"Dot the given image with v to get 6 − {n}."),
            (f"A complex matrix has entry {n}+2i at row 1 column 2. Find the imaginary part of entry (2,1) of iA* where * denotes adjoint.", n, "Transpose and conjugate before multiplying by i.", f"The entry is i({n}−2i)=2+{n}i."),
            (f"A column a=({n},2) defines x ↦ ax on real scalars. What multiplier results from composing this map with its adjoint in the order aᵀa?", n*n+4, "Use the Gram product.", f"Sum {n}² and four."),
            (f"A skew-Hermitian matrix has entry {n}−3i at (2,1). Find the real part of its (1,2) entry.", -n, "Require A* = −A.", f"Negate the conjugate, obtaining −{n}−3i."),
            (f"A maps real scalars to real scalars by multiplication by {n}. Domain and range inner products weight ordinary products by 2 and 3 respectively. Find the adjoint multiplier.", 1.5*n, "Match inner products with the correct weights.", f"The multiplier t satisfies 2t = 3 × {n}."),
            (f"For real maps A and B, Aᵀ sends (x,y) to (x−2y,y) and Bᵀ sends (x,y) to ({n}x,y). Find the first coordinate of (BA)ᵀ(1,1).", n-2, "Reverse composition.", f"Apply Bᵀ to obtain ({n},1), then subtract two from the first coordinate via Aᵀ."),
        )
    if key == "matrix-structure":
        return (
            (f"A real two-by-two matrix has off-diagonal entries {n} and 2. Find entry (1,2) of its symmetric part.", (n+2)/2, "Average with the transpose.", f"Both entries contribute equally, giving ({n}+2)/2."),
            (f"In an orthogonal matrix the first row starts with {n/10}. What is the sum of squares of the other entries of this row?", (100-n*n)/100, "Use the row energy.", f"The row is unit length. Subtract ({n}/10)² from one."),
            (f"A square projector satisfies P²=P and Px=({n},−1). Find the sum of components of P applied ten times to x.", n-1, "Powers stabilise.", f"The result stays ({n},−1), giving {n} − 1."),
            (f"An orthogonal projector of size 12 has trace {n}. Find the dimension fixed by the reflection I−2P.", 12-n, "Which vectors have zero correction?", f"The fixed space is the kernel of P, of dimension 12 − {n}."),
            (f"A real skew-symmetric matrix has {n+1} rows. How many independent real scalar entries specify one?", comb(n+1,2), "Inspect the diagonal.", f"Diagonal entries vanish. Choose one entry per unordered pair, giving {n+1} × {n}/2."),
            (f"A lower triangular matrix of size {n+2} has nonzero diagonal. How many nonzero entries can its inverse have at most?", (n+2)*(n+3)//2, "The inverse has the same triangular structure.", f"Count the lower triangle including diagonal, giving {n+2} × {n+3}/2."),
        )
    if key == "normal-matrices":
        return (
            (f"A two-by-two normal matrix has eigenvalues 1+i and −{n+2}i. Find its spectral norm.", n+2, "Use unitary diagonalisation.", f"The larger eigenvalue magnitude is {n+2}, exceeding √2."),
            (f"Normal two-by-two A has eigenvalues {n}+i and 2. Find its squared Frobenius norm.", n*n+5, "Sum squared eigenvalue magnitudes.", f"The contributions are {n}² + 1 and 4."),
            (f"A normal matrix satisfies Ax=({n},2i). Find the squared length of A*x where * denotes adjoint.", n*n+4, "Compare the two Gram products.", f"Normality equates the squared norms, giving {n}² + 4."),
            (f"A normal matrix has eigenvectors (1,i) and ({n},ti) at distinct eigenvalues with real t. Find t.", -n, "Use Hermitian orthogonality.", f"Conjugating the first vector gives {n}+t=0 in the inner product."),
            (f"A normal matrix has eigenvalue 1+{n}i on vector u. Find the imaginary part of its adjoint’s eigenvalue on u.", -n, "Use the same orthonormal eigenbasis.", f"The adjoint takes conjugate multipliers, here 1−{n}i."),
            (f"An invertible normal matrix has extreme eigenvalue magnitudes 2 and {2*n+2}. Find its Euclidean condition number.", n+1, "Relate singular values to eigenvalue magnitudes.", f"Divide the largest magnitude {2*n+2} by two."),
            (f"A normal matrix has the single distinct eigenvalue 7. What is the first coordinate of the output for any input with first coordinate {n}?", 7*n, "Write its unitary diagonal form.", f"The matrix equals 7I, so the first coordinate becomes 7 × {n}."),
        )
    if key == "positive-definite":
        return (
            (f"A symmetric positive definite matrix has eigenvalues 0.01, 0.02 and 1/{n+5}. Find the smallest eigenvalue of its inverse.", n+5, "Invert each eigenvalue.", f"The largest becomes the smallest, giving the reciprocal of 1/{n+5}."),
            (f"Write 3x² + 6xy + {n+4}y² as 3(x+y)² + cy². Find c.", n+1, "Expand the square.", f"Subtract the 3y² contribution from {n+4}y²."),
            (f"A real matrix B maps v to (2,−{n}). Find vᵀBᵀBv.", 4+n*n, "Recognise a Gram form.", f"Add the squared entries 4 and {n}²."),
            (f"A symmetric positive definite A defines a loss xᵀAx−2bᵀx. At its minimiser x, bᵀx={n}. Find the minimum loss.", -n, "Set the gradient to zero.", f"At the unique minimum Ax=b, so the loss equals −bᵀx = −{n}."),
            (f"A positive definite matrix has smallest eigenvalue {n} and largest 10. What is the sharp lower bound for xᵀAx over vectors of length 3, assuming symmetry?", 9*n, "Scale the Rayleigh minimum.", f"The squared length multiplies the minimum eigenvalue by nine."),
            (f"A real positive semidefinite matrix has trace {n+2} and rank one. Find its squared Frobenius norm assuming symmetry.", (n+2)**2, "Count positive eigenvalues.", f"Only one eigenvalue contributes. It equals the trace {n+2} and must be squared."),
        )
    if key == "matrix-norms":
        return (
            (f"Rows of A are (−{n},2) and (1,−1). Find the induced infinity norm.", n+2, "Maximise absolute row sums.", f"The sums are {n+2} and two."),
            (f"Let A=uvᵀ with u=(3,4) and v=(0,{n}). Find the induced Euclidean norm.", 5*n, "Maximise the scalar vᵀx on the unit circle.", f"The maximum magnitude {n} is multiplied by the length five of u."),
            (f"Induced norms of two matrices are bounded by {n} and 3 in the same norm. Find the product bound on the norm of their composition.", 3*n, "Use submultiplicativity.", f"The successive amplification limits multiply to {3*n}."),
            (f"For diagonal A with entries −{n+2} and 2, find its spectral condition number.", (n+2)/2, "Compare gains, ignoring orientation.", f"Divide the larger magnitude {n+2} by two."),
            (f"A perturbation E has squared Frobenius norm {n*n+2} and rank two. Its smaller singular value is 1. Find the squared spectral norm.", n*n+1, "Distribute squared energy over singular values.", f"Subtract one from {n*n+2} to obtain the larger squared singular value."),
            (f"A matrix of rank r has spectral norm 2 and squared Frobenius norm {4*n+1}. What minimum r is possible without a size restriction?", n+1, "Cap the energy per singular value.", f"Each nonzero singular value contributes at most four. Use {n} copies of two and one copy of one."),
        )
    if key == "cholesky":
        return (
            (f"Lower Cholesky factor L has diagonal 2,{n}. Find det(LLᵀ).", 4*n*n, "Both factors have equal determinant.", f"Square the diagonal product {2*n}."),
            (f"Solve Ly=({2*n},3) for lower Cholesky factor L with rows (2,0),(1,2). Find y₂.", (3-n)/2, "Forward substitute.", f"First y₁={n}. Then 2y₂=3−{n}."),
            (f"A lower Cholesky factor has first two rows (2,0,0) and (1,2,0), and third row ({n},3,1). Find entry (3,2) of LLᵀ.", n+6, "Multiply corresponding rows.", f"Dot the last two rows to get {n} + 6."),
            (f"A lower Cholesky factor has rows (1,0) and ({n},1). Find entry (1,1) of the inverse of LLᵀ.", n*n+1, "Reverse the factors when inverting.", f"The first column of the inverse of L is (1,−{n}). Its squared length is {n*n+1}."),
            (f"Cholesky of A has first pivot L₁₁=2. Add uuᵀ to A where u starts with {n}. Find the square of the updated first pivot.", n*n+4, "Inspect only the first entry.", f"The old diagonal entry four increases by {n}²."),
            (f"An order-{n+1} symmetric positive definite tridiagonal matrix has no zero subdiagonal entries. How many nonzero entries are in its lower Cholesky factor?", 2*n+1, "Follow the band during elimination.", f"No fill occurs beyond the first subdiagonal. Add {n+1} pivots and {n} lower neighbours."),
        )
    if key == "svd":
        return (
            (f"A right singular vector v has Av=({3*n},{4*n}). Find its singular value for unit v.", 5*n, "Measure the output.", f"The output length is {n} times five."),
            (f"A real matrix with {n+5} columns has exactly three positive singular values. Find its nullity.", n+2, "Count active input directions.", f"Rank is three, leaving {n+5} − 3 dimensions."),
            (f"A 12 by 10 matrix is encoded by storing {n} singular values and their left and right vectors. How many scalars are stored without packing?", 23*n, "Count both sides per term.", f"Each term uses 12+10+1 values. Multiply by {n}."),
            (f"A left singular direction has coefficient {3*n} in the target. Its paired singular value is 3. What is the corresponding coefficient in the pseudoinverse solution?", n, "Undo the stretch.", f"Divide {3*n} by three."),
            (f"A matrix has singular values 10, {n}, 0. What is its distance in spectral norm to the nearest matrix of rank one?", n, "Consider the largest discarded gain.", f"Truncation drops the second singular value {n}. No rank-one map can preserve both leading directions."),
            (f"A matrix has singular values 1,2,…,10. Keep only values strictly above {n}. Find the rank retained.", 10-n, "Treat equality carefully.", f"The integers from {n+1} through ten remain."),
        )
    if key == "polar-factors":
        return (
            (f"A square real A=QP has orthogonal Q and positive definite P. Given P has rows (2,1) and (1,{n+1}), find entry (1,2) of AᵀA.", n+3, "Cancel the orthogonal factor.", f"Compute P². Row one dotted with column two gives 2 + {n+1}."),
            (f"For real A=QP the right stretch is diagonal (2,3) and Q swaps the axes. Find the first coordinate of A acting on (1,{n}).", 3*n, "Apply the stretch first.", f"The intermediate point (2,{3*n}) becomes ({3*n},2)."),
            (f"An invertible real matrix has determinant −{n+1}. Find the determinant of its positive stretch.", n+1, "Separate volume from orientation.", f"The orthogonal factor has unit absolute determinant. The stretch determinant is {n+1}."),
            (f"In A=QP the positive stretch is diagonal (10,2). Given A₁₁={n}, find Q₁₁.", n/10, "Undo column scaling.", f"The first column was scaled by ten. Divide {n} by ten."),
            (f"A real plane map has a right stretch with diagonal ({n},10) and zero off-diagonal entries. Its orthogonal factor rotates by 90 degrees. Find entry (2,2) of the left stretch.", n, "Conjugate the stretch by the rotation.", f"The first stretch axis moves to the second axis, carrying gain {n}."),
            (f"An invertible A has polar factors Q,P and P is two-dimensional with eigenvalues 2 and {n+1} counting multiplicities. Find the squared Frobenius distance from A to Q.", 1+n*n, "Factor out Q.", f"Measure P−I instead. Square and add the two shifts 1 and {n}."),
        )
    if key == "matrix-calculus":
        return (
            (f"Find the second partial derivative of xᵀAx with respect to x₁ twice for A with rows ({n},1),(0,2).", 2*n, "Isolate the x₁² term.", f"Two derivatives of {n}x₁² give {2*n}."),
            (f"For f(X)=trace(CX), C has rows (0,1),(−{n},2). Find the derivative with respect to X₁₂.", -n, "Expand the diagonal sum.", f"X₁₂ appears in the second diagonal entry with coefficient −{n}."),
            (f"A loss is half the squared Frobenius norm of X. X has rows (1,{n}),(0,2). Find the derivative along the all-ones matrix.", n+3, "Take the inner product with the direction.", f"The gradient X contributes 1 + {n} + 2."),
            (f"For f(x)=xᵀAx, A has rows (1,t),(3,2). The first gradient entry at (0,1) equals {n}. Find t.", n-3, "Use both cross terms.", f"The derivative there is t+3. Subtract three from {n}."),
            (f"The gradient of half squared linear prediction error at weights w is Aᵀ(Aw−b). A regulariser adds c times half the squared norm of w. For w=(2,1) and first unregularised gradient entry −{2*n}, what c makes the first entry zero?", n, "Differentiate the penalty.", f"The added entry is 2c. Set it equal to {2*n}."),
            (f"The Jacobian rows at an input are (1,2) and (0,{n}). The output gradient of a scalar loss is (2,−1). Find the first derivative of the loss with respect to input two.", 4-n, "Pull back with the transpose.", f"Dot the second column with the output gradient, obtaining 4 − {n}."),
        )
    if key == "logic-tables":
        return (
            (f"How many rows of a complete truth table on {n+2} bits make exactly two bits true?", comb(n+2,2), "Choose the two locations.", f"Choose an unordered pair of columns in {n+2} × {n+1}/2 ways."),
            (f"For {n+1} input bits, how many assignments make their XOR true?", 2**n, "Toggle one designated bit.", f"Each setting of the first {n} bits forces the last, giving 2^{n} rows."),
            (f"How many assignments to {n+1} disjoint pairs of bits avoid having both bits true in any pair?", 3**(n+1), "Count allowed settings for each independent pair.", f"Each pair permits three settings. Multiply three by itself across {n+1} pairs."),
            (f"An unrestricted truth table has {2**(n+2)} rows. How many input bits are there?", n+2, "Each bit doubles row count.", f"Since 2^{n+2}={2**(n+2)}, the exponent is {n+2}."),
            (f"Of {4*n+7} tested rows, P is true on {3*n+1}, Q on {2*n+1} and both on {n+1}. How often is P implies Q false?", 2*n, "Isolate P without Q.", f"Subtract the overlap {n+1} from the P count {3*n+1}."),
            (f"With {n+2} bits, how many assignments make ‘some bit is true’ and ‘every bit is true’ disagree?", 2**(n+2)-2, "Identify constant rows.", f"Exclude all-zero and all-one from {2**(n+2)} assignments."),
        )
    if key == "quantifiers":
        return (
            (f"How many integer witnesses x in [0,{2*n+1}] satisfy x>y for every integer y in [0,{n}]?", n+1, "Test the strongest rival.", f"All integers from {n+1} to {2*n+1} qualify."),
            (f"For every x in 1,…,{n+2}, choose a distinct representative y with y=x or x+1. What is the smallest possible sum of representatives?", (n+2)*(n+3)//2, "Check simultaneous attainability.", f"Each y is at least x. Choose y=x throughout and sum 1 through {n+2}."),
            (f"How many integers x in [1,{3*n}] admit an integer y satisfying x=3y?", n, "Convert existence into divisibility.", f"The witnesses y range from 1 through {n}."),
            (f"Find the largest real c for which every real x satisfies x²−{2*n}x ≥ c.", -n*n, "Complete the square.", f"The minimum occurs at x={n} and equals −{n*n}."),
            (f"Find the smallest domain size d allowing a distinct witness y for each of {n+3} inputs x if no two inputs may share a witness and two domain values are forbidden to all.", n+5, "Count usable values.", f"Require d−2 at least {n+3}. Equality allows an injection."),
            (f"A predicate on {n+2} rows and three columns must be true somewhere in each row. How many false entries can it have at most?", 2*(n+2), "Treat each row separately.", f"Each row allows two false entries. Multiply by {n+2}."),
        )
    if key == "counterexamples":
        return (
            (f"Find the largest integer x violating ‘every integer x satisfies x² ≥ {n*n+1}’.", n, "Use the strict opposite.", f"{n}² is below the bound and {n+1}² is above it."),
            (f"How many binary strings of length {n+1} disprove ‘if the first bit is 1 then the last is 1’?", 2**(n-1), "Force premise and negate conclusion.", f"Both endpoints are fixed. The remaining {n-1} bits are free."),
            (f"Find the largest possible product among positive integer pairs disproving ‘every pair with sum {2*n+4} has product at least {2*n+4}’.", 2*n+3, "Bound the failed product then test an extreme pair.", f"The product cannot exceed {2*n+3}. One and {2*n+3} attain that bound."),
            (f"The list (−{n+4},0,t) has median zero and mean −1. Find t so that it refutes ‘median zero forces mean zero’.", n+1, "Fix the sum and check ordering.", f"The required total is −3. Adding {n+4} gives {n+1}."),
            (f"For the claim that f(x)=x² is increasing on integers, compare −{n+1} and −{n}. How much greater is the earlier output?", 2*n+1, "Take a difference of squares.", f"The output drop is {n+1}² − {n}² = {2*n+1}."),
            (f"Machines numbered 1 to {n+1} each refuse jobs i and i+1 for their own index i and accept all other jobs from 1 to 12. How many jobs refute ‘every job is accepted by every machine’?", n+2, "Combine failures across machines.", f"The refusal pairs cover exactly jobs one through {n+2}."),
        )
    if key == "induction":
        return (
            (f"An inductive argument covers k=1 and advances from k to k+2. How many integers from 1 to {2*n+1} remain uncovered?", n, "Track parity.", f"The odd chain is covered. Exactly {n} even integers remain."),
            (f"A sequence starts at a₀=1 and satisfies aₖ₊₁=2aₖ+1. Find a at index {n}.", 2**(n+1)-1, "Shift by one before iterating.", f"Adding one makes the shifted sequence double from two. Subtract one after {n} steps."),
            (f"A proof needs all of the preceding {n+2} consecutive cases to advance one step. Starting from index zero, what highest index must be supplied in the minimal consecutive base block?", n+1, "Include index zero.", f"The first {n+2} cases end at index {n+1}."),
            (f"The inductive claim is aₖ=k³+{n}k. What increment a₃−a₂ is forced?", n+19, "Subtract successive claims.", f"The cubic change is 27−8 and the linear change is {n}."),
            (f"To prove 2ᵏ ≥ k + c inductively for all integers k ≥ {n+2}, what largest real c can the base case permit?", 2**(n+2)-n-2, "Solve the starting inequality.", f"Subtract {n+2} from {2**(n+2)}. The left side grows by at least one per step."),
            (f"A proof of P(k) uses only P(⌊k/2⌋) for k≥2, with P(1) known. How many such reductions establish P({2**(n+1)+1})?", n+1, "Repeatedly halve and round down.", f"The first reduction gives {2**n}. Exactly {n} further halvings reach one."),
        )
    if key == "recursive-trees":
        return (
            (f"A finite full binary tree has every leaf at depth {n} with the root at depth zero. How many leaves?", 2**n, "Track one level at a time.", f"The frontier doubles {n} times from one."),
            (f"A rooted tree has {n} nodes of outdegree two and three nodes of outdegree one. Every other node is a leaf. How many edges?", 2*n+3, "Count outgoing edges.", f"Add two per branching node and one per unary node, giving {2*n+3}."),
            (f"A recursive algorithm splits a size-{2**n} problem into two equal halves down to size one. Each nonleaf costs its size, each leaf costs zero. Find total cost.", n*2**n, "Group by depth.", f"Each of {n} nonleaf levels costs {2**n}."),
            (f"A rooted tree has {n+3} edges along its longest root-to-leaf path. What minimum number of vertices is possible?", n+4, "Keep just one path.", f"A chain of {n+3} edges uses {n+4} vertices."),
            (f"An ordered rooted tree has two subtrees of sizes {n+1} and {n+2}. In preorder starting at position one, where does the second subtree begin?", n+3, "Visit root then the entire first subtree.", f"Skip 1 + {n+1} nodes. The next position is {n+3}."),
            (f"A finite rooted tree has {n+3} leaves and each internal node has exactly two children. Every leaf takes 2 seconds and every internal node 3 seconds, all serially. How long in seconds?", 5*n+12, "Recover the internal count.", f"There are {n+2} internal nodes. Add 3 × {n+2} and 2 × {n+3}."),
        )
    if key == "functions-and-sets":
        return (
            (f"How many injections are there from two labelled inputs to {n+2} outputs?", (n+2)*(n+1), "Avoid the first output on the second choice.", f"Multiply {n+2} by {n+1}."),
            (f"Find the size of the power set of a set with {n} elements.", 2**n, "Decide membership independently.", f"Two choices for each of {n} elements give {2**n}."),
            (f"For f(x)=2x−1 and g(x)=x², find (f ∘ g)({n}).", 2*n*n-1, "Apply g first.", f"Square {n}, then double and subtract one."),
            (f"An injection lands in a set of size {2*n+4} missing 3 values. How large is its domain?", 2*n+1, "Compare the domain and image.", f"Each image point has a unique preimage. Subtract three from {2*n+4}."),
            (f"How many bijections on {n+1} labelled objects fix object one, with other fixed points allowed?", factorial(n), "Permute only the remaining objects.", f"The unrestricted remainder has {n}! orders."),
            (f"A function onto three elements has fibres of sizes {n}, 3 and 2. How many right inverses exist?", 6*n, "Pick an input for each output.", f"The three independent choices give {n} × 3 × 2."),
        )
    if key == "relations":
        return (
            (f"An equivalence relation has classes of sizes 2 and {n+1} only, exactly two classes. How many ordered pairs belong to it?", 4+(n+1)**2, "Count pairs within each class.", f"Add 2² and {n+1}², including diagonal pairs."),
            (f"How many reflexive relations exist on a labelled set of {n+1} elements if all but {n} off-diagonal entries are prescribed?", 2**n, "Which entries are free?", f"All diagonal entries are forced. Each of {n} free entries can be present or absent."),
            (f"A relation consists of {n+5} distinct arrows from smaller to larger integers plus the reverses of three of them. How many pairs must be added to make it symmetric?", n+2, "Check missing reverses.", f"Three pairs already have reverses. Add one for each of the remaining {n+5} − 3."),
            (f"On the chain 1→2→…→{n+2}, how many new arrows are needed for the smallest transitive relation containing the chain?", comb(n+2,2)-n-1, "Include every increasing pair.", f"From {comb(n+2,2)} increasing pairs subtract the {n+1} existing arrows."),
            (f"Under the order by inclusion, what is the size of the largest chain of subsets of {n+2} items?", n+3, "Each strict step increases size.", f"Use one set at each size from zero to {n+2}, adding one item at a time."),
            (f"On integers, xRy means y=x+{n} and ySz means z=2y. If z=20, find x in the composed relation.", 10-n, "Undo S first.", f"Halving gives y=10. Subtract {n}."),
        )
    if key == "infinite-lists":
        return (
            (f"Enumerate nonnegative integer pairs by increasing coordinate sum starting at position one. How many pairs come before sum {n}?", n*(n+1)//2, "Count diagonals.", f"The earlier diagonals have lengths 1 through {n}. Sum them."),
            (f"An infinite list contains three interleaved streams A,B,C repeatedly in that order. At what one-based position is B’s item {n}?", 3*n-1, "Count completed cycles.", f"Skip {n-1} triples and take the second position."),
            (f"An infinite binary table has first {n} diagonal bits zero, then a one. Read the first {n+1} bits of its flipped diagonal as an unsigned binary integer. Find its value.", 2**(n+1)-2, "Flip each diagonal bit.", f"There are {n} ones followed by zero. Double {2**n-1}."),
            (f"A scheduler runs tasks 1 through k once each in round k, starting at k=1. How many times has task 3 run after round {n+3}?", n+1, "Find the first eligible round.", f"Count rounds three through {n+3} inclusive."),
            (f"Encode a finite subset S of nonnegative integers by summing two raised to each member. For code {2**(n+2)+5}, find the largest member.", n+2, "Locate the highest set bit.", f"Subtract five to expose the leading power {2**(n+2)} with exponent {n+2}."),
            (f"A list repeats each positive integer k exactly twice in order. With positions starting at one, which integer appears at position {2*n+3}?", n+2, "Group consecutive pairs.", f"Skip {n+1} pairs. The next pair contains {n+2}."),
        )
    if key == "pigeonhole":
        return (
            (f"Place five points in the closed interval [0,{4*n}]. What is the largest possible minimum distance between any two?", n, "Sort the points and inspect adjacent gaps.", f"Four adjacent gaps total at most {4*n}. At least one is at most {n}, attained by equal spacing."),
            (f"A drawer holds {n+2} blue and ten red socks. How many blind draws without replacement guarantee two reds?", n+4, "Delay the first red.", f"All {n+2} blue socks can come first. Then take two more."),
            (f"Pick distinct integers in 1 through {2*n+2}. How many picks guarantee two sum to {2*n+3}?", n+2, "Group complementary pairs.", f"There are {n+1} pairs. One per pair is safe, one extra forces a match."),
            (f"How many boxes are needed at minimum to pack {4*n+3} objects with no box holding more than four?", n+1, "Count full boxes and any remainder.", f"Fill {n} boxes, then put the last three in another."),
            (f"Discard as few as possible from {5*n+20} items so that the rest can fit into {n+1} bins of capacity 3. How many must be discarded?", 2*n+17, "Compute total capacity.", f"The bins hold {3*n+3}. Subtract this from {5*n+20}."),
            (f"A row of {2*n+3} chairs is filled in arbitrary order. How many occupants guarantee an adjacent pair?", n+3, "Pack the largest nonadjacent set.", f"Alternate chairs can seat {n+2} safely. Pair successive chairs and leave one single to prove that bound."),
        )
    if key == "counting-identities":
        return (
            (f"Sum the binomial coefficients C({n+2},k) over even k from zero through {n+2}.", 2**(n+1), "Pair subsets by toggling one element.", f"Even and odd sizes split {2**(n+2)} subsets equally."),
            (f"Find the sum of C(k,2) for k=2 through {n+2}, with C denoting a binomial coefficient.", comb(n+3,3), "Classify triples by largest element.", f"From {n+3} elements choose any three. A largest element k+1 leaves C(k,2) choices."),
            (f"Sum C({n+2},k) × 2ᵏ over k=0 through {n+2}, where C counts subsets.", 3**(n+2), "Give each selected item two colours.", f"Each item is absent or one of two colours, giving 3^{n+2}."),
            (f"Find x in C({n+3},2)=C({n+2},2)+x, where C counts subsets.", n+2, "Distinguish a newly added element.", f"The new pairs all use the added element and one of {n+2} older ones."),
            (f"A set of {n+4} elements has as many k-subsets as pairs. Given k is greater than half the set size, find k.", n+2, "Pair complementary subsets.", f"Take complements of pairs. Their size is {n+4} − 2. Binomial counts strictly increase up to the middle, so the upper-half choice is unique."),
            (f"Find the ratio C({2*n+1},2) / C({2*n+1},1) for binomial coefficients.", n, "Cancel the common numerator factor.", f"The ratio simplifies to ({2*n+1} − 1)/2."),
        )
    if key == "overlap":
        return (
            (f"Of {n+15} records, 7 fail test A and 6 fail B with 2 failing both. How many pass both?", n+4, "Complement the union.", f"The failure union has size 7 + 6 − 2 = 11. Subtract from {n+15}."),
            (f"Three groups of sizes {n+2}, 6 and 7 share a single member common to all. Every pair has two shared members including that one. How many belong to exactly one group?", n+6, "Count pair-only regions.", f"Memberships total {n+15}. Subtract three for the triple and six for the three doubletons."),
            (f"Two groups have {n+5} and {n+7} members out of {n+10} people. What is the smallest possible intersection?", n+2, "Maximise their union.", f"Use every person. The excess membership count is {2*n+12} − {n+10}."),
            (f"Two sets intersect in {n} elements. How many subsets belong to both power sets?", 2**n, "Count subsets of the intersection.", f"Each shared element can be included independently, giving 2^{n} choices."),
            (f"Each pair among three sets shares {n+1} items. Exactly one item belongs to all three. How many items belong to at least two?", 3*n+1, "Count the triple only once.", f"Remove two copies of the shared item from 3 × {n+1}."),
            (f"Two disjoint groups have 5 and {n+4} members. A third has 6 and overlaps the first by two and the second by three. How many distinct members in total?", n+10, "Can a triple overlap occur?", f"The first two are disjoint. Subtract five overlaps from {n+15} memberships."),
        )
    if key == "adjacency":
        return (
            (f"With sources on rows, a binary adjacency matrix has {n+1} ones in row one and two in column one. What is outdegree minus indegree at vertex one?", n-1, "Follow arrow orientation.", f"Outgoing count is {n+1}, incoming count is two."),
            (f"A simple graph has {n+3} vertices and vertex v has degree two. What degree does v have in the loopless complement?", n, "Exclude v itself.", f"From {n+2} potential neighbours remove two."),
            (f"A complete bipartite graph has parts of sizes 3 and {n}. How many nonzero entries are in its ordinary symmetric adjacency matrix?", 6*n, "Consider both rectangular blocks.", f"Each block contains 3 × {n} ones. Count both."),
            (f"A directed multigraph has {n+1} arrows A→B, two B→C and one A→C only. Using arrow counts with source rows, what is entry (A,C) of the squared adjacency matrix?", 2*(n+1), "Track one intermediate vertex.", f"Only B works as intermediate. Multiply {n+1} by two."),
            (f"A simple undirected graph has trace of its cubed adjacency matrix equal to {6*n}. How many triangles are there?", n, "Count start choices and directions.", f"Each triangle supplies three starts and two orientations. Divide {6*n} by six."),
            (f"An undirected graph is regular of degree {n+1}. Its adjacency matrix acts twice on an all-ones vector. What is the first resulting entry?", (n+1)**2, "Use constant row sums.", f"Each multiplication scales the vector by {n+1}."),
        )
    if key == "graph-walks":
        return (
            (f"Walk on a graph in which every vertex offers exactly three outgoing edges. From one starting vertex, how many edge sequences have length {n}?", 3**n, "Allow revisits.", f"Each of {n} steps has three choices."),
            (f"A star has {n+1} leaves. How many four-step walks begin and end at its centre?", (n+1)**2, "Each excursion lasts two steps.", f"Choose a leaf twice independently from {n+1} choices."),
            (f"Move by ±1 on the integers, starting at zero. How many walks return after {2*n} steps without ever going below zero?", comb(2*n,n)//(n+1), "Reflect the part up to the first visit to −1 for each forbidden walk.", f"Of C({2*n},{n}) returns, the forbidden walks correspond bijectively to walks ending at 2. Reflecting up to the first visit to 1 reverses the construction. Subtract C({2*n},{n+1})."),
            (f"From zero, walk forward by steps of one or two. What is the minimum step count to reach {2*n+3} exactly?", n+2, "Use as many double steps as possible.", f"Use {n+1} double steps and one single step."),
            (f"A tree is regular of degree three and infinite. Starting at a fixed vertex, how many nonbacktracking walks have length {n+1}?", 3*2**n, "Exclude the previous edge after step one.", f"Three initial choices are followed by {n} binary choices."),
            (f"A simple complete graph has {n+4} vertices. How many three-edge walks from A to B visit four distinct vertices for fixed distinct A,B?", (n+2)*(n+1), "Choose ordered intermediates.", f"Exclude the endpoints to leave {n+2} choices then {n+1}."),
        )
    if key == "euclid":
        return (
            (f"Find the remainder after dividing {13*n+9} by 11.", (13*n+9)%11, "Remove whole multiples of eleven.", f"Subtract 11 × {(13*n+9)//11} from {13*n+9}."),
            (f"Find gcd({7*n},{11*n}).", n, "Look for a common scale.", f"Removing a factor of {n} leaves coprime 7 and 11."),
            (f"Find the smallest positive integer of the form {6*n}a+{10*n}b for integers a,b.", 2*n, "Use the difference of two suitable multiples.", f"Every result is divisible by {2*n}. Take a=2 and b=−1 to attain it."),
            (f"Reduce {3*n}/{3*(n+1)} to lowest terms. Find the new denominator.", n+1, "Successive integers share no prime factor.", f"Divide both entries by three to leave consecutive integers ending at {n+1}."),
            (f"A Euclidean division by {n+4} yields quotient 3 and remainder 2. Recover the dividend.", 3*n+14, "Reverse the division.", f"Multiply {n+4} by three and add two."),
            (f"A positive integer divides both {12*n+3} and {20*n+3} with remainder 3. Find the largest possible such divisor.", 4*n, "Subtract the common remainder first.", f"The gcd of {12*n} and {20*n} is {4*n}. This exceeds three as required."),
        )
    if key == "congruences":
        return (
            (f"Starting at hour 10 on a 12-hour dial, where will the hand point after {n+4} hours? Report 12 for the top.", (n+13)%12+1, "Wrap after hour twelve.", f"Reduce {n+14} cyclically on the dial."),
            (f"If x is congruent to {n} modulo 17, find the least nonnegative remainder of 3x+2 modulo 17.", (3*n+2)%17, "Substitute a representative.", f"Remove 17 × {(3*n+2)//17} from {3*n+2}."),
            (f"Find the least nonnegative remainder of 2^{n+1} on division by 11.", 2**(n+1)%11, "Double successive residues.", f"Subtract 11 × {2**(n+1)//11} from {2**(n+1)}."),
            (f"A bus arrives every 9 minutes starting at minute {n}. What is its first arrival strictly after minute 20?", n+9*((20-n)//9+1), "Find the smallest allowed cycle count.", f"Add nine times {(20-n)//9+1} to {n}. One fewer cycle is too early."),
            (f"Two integers {n+2} and {4*n+5} are congruent modulo d. Find the greatest possible positive d.", 3*n+3, "Consider the difference.", f"The modulus must divide {4*n+5} − {n+2}. The full difference works."),
            (f"Find the smallest nonnegative x with x congruent to {n} modulo 9 and x even.", n if n%2==0 else n+9, "Check the parity of the first representative.", f"Adding nine flips parity. Use {n} if even, otherwise {n+9}."),
        )
    if key == "complex-roots":
        return (
            (f"Find the magnitude of (3+4i) × {n}i.", 5*n, "Use multiplicativity.", f"The factors have magnitudes five and {n}."),
            (f"How many solutions of z^{2*n+2}=−1 lie strictly above the real axis?", n+1, "Pair conjugate solutions.", f"The even power rules out real roots. The {2*n+2} distinct roots form conjugate pairs with one above the axis per pair."),
            (f"Find the real part of ({n}+2i)².", n*n-4, "Inspect i squared.", f"The real terms give {n}² − 4."),
            (f"An angle of {2*n} degrees is the smallest positive argument of a square root of a unit complex number. Find the original argument in [0,360) degrees.", 4*n, "Squaring doubles angles.", f"Twice {2*n} degrees is below 360."),
            (f"Write the two square roots of −{n*n} as ±bi with b positive. Find b.", n, "Square the proposed form.", f"Require b²={n*n} and take the positive root."),
            (f"A monic real cubic has roots 2+i, 2−i and one more. Its quadratic coefficient is −{n+4}. Find the real root.", n, "Use the sum of roots.", f"The total is {n+4}. The conjugate pair contributes four."),
        )
    if key == "polynomial-division":
        return (
            (f"Divide x^{n+3}+1 by x²+1. What degree has the quotient?", n+1, "Compare leading powers.", f"Subtract two from {n+3}."),
            (f"Find the x coefficient in the remainder of x³+{n}x+2 upon division by x²+4.", n-4, "Replace x² by −4 modulo the divisor.", f"The cubic contributes −4x. Add {n}x."),
            (f"Find the leading coefficient of the quotient of {3*n}x⁵+2 by 3x²−1.", n, "Match leading terms.", f"Divide the leading coefficients {3*n} and three."),
            (f"Dividing p by x+2 gives quotient x+{n} and remainder 1. Find p(1).", 3*n+4, "Reconstruct before evaluating.", f"At one the divisor is three. Multiply by {n+1} then add one."),
            (f"Choose c so that x²+{n}x+c is divisible by x−2.", -4-2*n, "Enforce zero remainder.", f"Set 4 + {2*n} + c equal to zero."),
            (f"The remainder modulo (x−1)² is a+bx and the original polynomial is x³+{n}x. Find b.", n+3, "Differentiate the division identity at one.", f"The divisible term has derivative zero at one. Thus b=3+{n}."),
        )
    if key == "polynomial-gcd":
        return (
            (f"The gcd of two polynomials over the reals is the monic quadratic with roots {n}+i and {n}−i. Find its linear coefficient.", -2*n, "Form the product of linear factors.", f"Negate the sum of the conjugate roots to obtain {-2*n}."),
            (f"Find the degree of the gcd of p=(x−2)^{n+2}(x+1) and its derivative.", n+1, "Differentiate near each root.", f"The repeated root loses one order. The simple root contributes none, giving degree {n+1}."),
            (f"Polynomials f and g have degrees {n+4} and 5, with gcd degree two. Find the degree of their least common multiple.", n+7, "Count shared factors once.", f"Add {n+4} and five then subtract two."),
            (f"A real polynomial has degree {2*n+3} with no repeated complex roots. Its gcd with another has degree two. How many complex roots of the first polynomial are absent from the second?", 2*n+1, "Count common roots over the complex numbers.", f"Two distinct roots are shared, leaving {2*n+3} − 2."),
            (f"For A=(x+1)B+(x−{n}) and B=(x−{n})(x+2), find the constant coefficient of the monic gcd of A and B.", -n, "Use the Euclidean remainder.", f"The remainder divides B. The monic gcd is x−{n}, with constant −{n}."),
            (f"Two nonzero real polynomials satisfy uf+vg=(x+1)^{n} for some polynomials u,v. What is the largest possible degree of gcd(f,g)?", n, "A common divisor divides every polynomial combination.", f"The right side caps the degree at {n}. Equality holds when f=g=(x+1)^{n} and u=1,v=0."),
        )
    raise KeyError(key)
