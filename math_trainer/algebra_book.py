"""Linear algebra reference. Readings follow the editions in docs/knowledge-map.md.

Each entry gives a title, intuition, statement, derivation, example, boundary case
and further reading. The examples are independent of the assessment questions.
"""

BOOK = {
    "vectors": (
        "Vectors and length",
        "A movement east and a movement north combine into a single displacement. A list of deviations "
        "from a model works the same way. To compare two lists, first subtract them to get the change, "
        "then decide how to measure that change.",
        r"In $\mathbb{R}^n$ addition and scalar multiplication act coordinate by coordinate. "
        r"The dot product is $x^Ty=\sum_i x_i y_i$. Euclidean length is $\|x\|_2=\sqrt{x^Tx}$, "
        r"and for $x\ne0$ the vector $x/\|x\|_2$ points in the same direction with length one.",
        r"Apply Pythagoras to the first two perpendicular coordinate directions. Adding a third "
        r"perpendicular direction adds its squared component to the squared length. Repeating gives "
        r"the sum of squares. Scaling all components by $a$ multiplies that sum by $a^2$, so "
        r"$\|ax\|_2=|a|\|x\|_2$. This explains the divisor in the unit vector.",
        r"A pen moves from $(2,5)$ to $(-1,9)$ in centimetres. Its displacement is $(-3,4)$ "
        r"and its length is $\sqrt{9+16}=5$. A one-centimetre move in that direction is "
        r"$(-3/5,4/5)$. Five such moves take the pen to the stated endpoint.",
        r"The zero vector has length zero and no preferred direction. Normalising it would require "
        r"division by zero. Also check the units before combining coordinates in a Euclidean distance.",
        "Mathematics 1a (2025) §7.1 · Mathematics 1b (2026) §2.1",
    ),
    "span": (
        "Span, independence and dimension",
        "Two actuators can each contribute a scaled motion. Which positions can they reach from the "
        "origin? Could different commands produce exactly the same motion? These questions concern "
        "the set of attainable outputs and the uniqueness of their descriptions.",
        r"The span of $v_1,\ldots,v_k$ consists of all sums $\sum_i c_i v_i$ over the chosen field. "
        r"The vectors are independent if the only coefficients giving zero are all zero. "
        r"An independent spanning list is a basis. Its size is the dimension.",
        r"Suppose two coefficient lists $a,b$ give the same output. Subtract the representations "
        r"to obtain $\sum_i(a_i-b_i)v_i=0$. Independence forces each difference to vanish. "
        r"Conversely, adding any nonzero list that produces zero changes the coefficients while "
        r"leaving the output unchanged.",
        r"Take $u=(1,1,0)$ and $v=(0,1,1)$. Their combinations are $(a,a+b,b)$. The first and "
        r"last coordinates determine both commands, so they span a plane of dimension two. "
        r"The point $(2,5,3)$ is attainable with $(a,b)=(2,3)$. The point $(2,6,3)$ misses the plane.",
        r"Adding $u+v$ as a third actuator introduces redundancy. The same plane is reachable, "
        r"but one unit of the new actuator replaces one unit of each old one.",
        "Mathematics 1a (2025) ch. 9 · Treil (2017) ch. 2",
    ),
    "linear-maps": (
        "Linear maps and composition",
        "To characterise a linear sensor, test each input channel on its own. The response to every "
        "combination of channels then follows. A matrix stores these responses in its columns.",
        r"A map $T$ is linear if $T(ax+by)=aT(x)+bT(y)$ for every pair of inputs and every pair "
        r"of scalars. In fixed bases, $m$ output coordinates and $n$ input coordinates give an "
        r"$m\times n$ matrix $A$. Applying $A$ and then $B$ gives $BA$.",
        r"Write $x=\sum_j x_j e_j$ in the input basis. By linearity, "
        r"$T(x)=\sum_j x_j T(e_j)$. The coordinates of $T(e_j)$ form column $j$. "
        r"Apply the second map to that sum. Each column becomes $B T(e_j)$ in coordinates, "
        r"which is exactly how matrix multiplication constructs the columns of $BA$.",
        r"A shear sends $(x,y)$ to $(x+2y,y)$. Its columns are $(1,0)$ and $(2,1)$. "
        r"Then doubling the second coordinate sends $(1,3)$ through $(7,3)$ to $(7,6)$. "
        r"Doubling first gives $(1,6)$ and then $(13,6)$. Composition order matters.",
        r"A fixed sensor offset gives $T(x)=Ax+b$. If $b\ne0$, zero input gives nonzero "
        r"output, violating linearity. Such a map is affine. Differences of its outputs still obey the linear rule.",
        "Mathematics 1a (2025) chs. 9–11",
    ),
    "elimination": (
        "Gaussian elimination",
        "Each equation restricts the possible inputs. Combining two equations can isolate one unknown. "
        "A row that loses all its unknowns tells you whether a measurement was redundant or incompatible.",
        r"On the augmented array $[A\mid b]$, swap rows, scale a row by a nonzero number, or add a "
        r"multiple of one row to another. Reduce to echelon form with successive pivots farther right. "
        r"A row $[0\ \cdots\ 0\mid c]$ with $c\ne0$ proves inconsistency.",
        r"Each operation has an inverse of the same kind. For instance, undo $R_2\gets R_2-aR_1$ "
        r"by adding $aR_1$ back. Thus every solution survives in both directions. In a consistent system "
        r"choose the nonpivot variables freely, then determine the pivot variables from the bottom up.",
        r"Consider $x+2y+z=7$ and $2x+5y+3z=17$. Subtract twice the first equation from the second "
        r"to get $y+z=3$. Put $z=t$. Then $y=3-t$ and $x=1+t$. "
        r"The choice $t=2$ gives $(3,1,2)$, which satisfies both measurements.",
        r"A zero pivot candidate may just require a row swap. A zero coefficient row with right side "
        r"zero adds no constraint. With right side one it asserts $0=1$, ruling out every candidate.",
        "Mathematics 1a (2025) §§6.3–6.4",
    ),
    "determinants": (
        "Determinants and volume",
        "Transform a unit square by moving its two edge vectors. The new parallelogram records how "
        "much area survives. Its orientation records whether the transformation reverses handedness.",
        r"For a real square matrix $A$, $|\det A|$ scales volume and the sign records orientation "
        r"when the map is invertible. A zero determinant signals lost dimension. For square matrices "
        r"of the same size, $\det(AB)=\det(A)\det(B)$.",
        r"Signed area is linear in each column with the other fixed. Parallel edges give zero, and "
        r"exchanging two edges reverses the sign. Expand columns $(a,c)$ and $(b,d)$ in the standard "
        r"basis. The two parallel pairs vanish. The two remaining pairs contribute $ad$ and $-bc$, "
        r"giving $ad-bc$.",
        r"A printed grid maps its unit steps to $(2,3)$ and $(4,1)$. The signed area is "
        r"$2\cdot1-4\cdot3=-10$. The image of each unit cell has area ten and reversed orientation. "
        r"Scaling the whole image by one half multiplies each edge by $1/2$, changing the determinant to $-5/2$.",
        r"A determinant of one allows severe distortion. Stretching one axis by $100$ and shrinking "
        r"the other by $1/100$ preserves area while turning a square into a narrow rectangle.",
        "Mathematics 1a (2025) ch. 8",
    ),
    "rank-nullity": (
        "Rank and nullity",
        "A measuring device can return many numbers while missing entire directions in its input. "
        "To locate those blind directions, ask which changes of input leave every reading unchanged.",
        r"For a linear map $T$ from an $n$-dimensional space, the kernel consists of inputs sent to "
        r"zero and the image consists of all attainable outputs. Rank is the dimension of the image. "
        r"Nullity is the dimension of the kernel. Their sum equals $n$.",
        r"Extend a basis of the kernel by vectors $v_1,\ldots,v_r$ to a basis of the domain. "
        r"Every output is a combination of $T(v_i)$ because the kernel part vanishes. A combination "
        r"of these images giving zero would put the corresponding combination of $v_i$ in the kernel. "
        r"Uniqueness of basis coordinates forces every coefficient to vanish. Hence the images form a basis.",
        r"Let $T(x,y,z)=(x+y,y+z)$. Zero readings require $(x,y,z)=t(-1,1,-1)$. "
        r"The nullity is one, so the rank is two. Indeed, input $(a,0,b)$ produces any target $(a,b)$.",
        r"Measuring $x+2y+z$ as well adds no information because it sums the first two readings. "
        r"Measuring $y$ resolves the ambiguity because it detects every nonzero kernel motion.",
        "Treil (2017) ch. 2 §§5–8",
    ),
    "basis-change": (
        "Change of basis",
        "Two navigation systems may report different coordinates for the same displacement. "
        "The coordinate pairs become comparable once you know what one unit along each reported axis means.",
        r"Let $B$ and $C$ have as columns two ordered bases of $\mathbb{R}^n$, expressed in standard "
        r"coordinates. For a vector $v$, write $[v]_B$ for its coordinates in basis $B$. "
        r"Then $v=B[v]_B$ and $[v]_C=C^{-1}B[v]_B$.",
        r"Rebuild the physical vector using the old columns and solve $Cz=B[v]_B$ for the new "
        r"coefficients $z$. The solution is unique because the columns of $C$ form a basis. "
        r"For a linear operator represented by $A$ in standard coordinates, convert out of $B$, "
        r"apply the operator and convert back. Its matrix in basis $B$ is $B^{-1}AB$.",
        r"Take the ordered basis $(1,1),(1,-1)$ and coordinates $(3,2)$. Their weighted sum is "
        r"$(5,1)$. In the new basis $(1,0),(2,1)$, solve $s+2t=5$ and $t=1$. "
        r"Thus $(3,1)$ is the new coordinate pair. Rebuilding gives $(3,0)+(2,1)=(5,1)$.",
        r"Dotting with each basis vector extracts coefficients directly only for an orthonormal basis. "
        r"The second new vector here has dot product $11$ with the displacement, even though its coefficient is one.",
        "Mathematics 1a (2025) §§9.5, 10.2–10.3",
    ),
    "polynomial-bases": (
        "Polynomial coordinates",
        "An approximation near a chosen operating point is easier to interpret in powers of the "
        "displacement from that point. The coefficients then describe local value, slope and curvature.",
        r"Real polynomials of degree at most $n$, together with zero, form a vector space of dimension "
        r"$n+1$. For any fixed $a$, the powers $1,(x-a),\ldots,(x-a)^n$ form an ordered basis. "
        r"The coefficient of $(x-a)^k$ is $p^{(k)}(a)/k!$.",
        r"Substituting $x=t+a$ gives an ordinary polynomial in $t$, proving the shifted powers span. "
        r"Differentiate a proposed expansion $k$ times and set $x=a$. Lower powers have disappeared. "
        r"Higher powers still carry a factor $x-a$. Only the term of order $k$ survives, multiplied by "
        r"$k!$. Each coefficient is therefore uniquely determined.",
        r"Write $p(x)=2x^2-5x+4$ around $a=2$. We get $p(2)=2$, $p'(2)=3$ and "
        r"$p''(2)/2=2$. The new coordinates are $(2,3,2)$. At $x=3$ the shifted expression gives "
        r"$2+3+2=7$, matching the original polynomial.",
        r"Using the raw second derivative as the quadratic coefficient doubles the curvature. "
        r"Also, polynomials of degree exactly two alone fail the vector space test because a polynomial and its negative sum to zero.",
        "Mathematics 1a (2025) chs. 9–11 · Mathematics 1b (2026) ch. 4",
    ),
    "orthogonality": (
        "Orthogonality and projection",
        "Imagine a point above a tilted line through the origin. Its nearest point on the line "
        "is the foot of a perpendicular. This same construction separates a signal into a component "
        "along a known pattern and a residual that the pattern cannot explain.",
        r"For real vectors with the Euclidean inner product, $u\perp v$ means $u^Tv=0$. "
        r"The orthogonal projection of $x$ onto the line through nonzero $u$ is "
        r"$p=u(u^Tx)/(u^Tu)$. For an orthonormal list $q_i$, projection onto its span is "
        r"$\sum_i q_i(q_i^Tx)$.",
        r"Write $p=tu$. Requiring $u^T(x-tu)=0$ gives $t=(u^Tx)/(u^Tu)$. For any other point "
        r"$z$ on the line, $x-p$ is perpendicular to $p-z$. By Pythagoras, "
        r"$\|x-z\|^2=\|x-p\|^2+\|p-z\|^2$. The second term is smallest precisely at $z=p$.",
        r"Project $x=(4,1)$ onto $u=(2,1)$. The coefficient is $9/5$, so $p=(18/5,9/5)$. "
        r"The residual $(2/5,-4/5)$ has dot product $4/5-4/5=0$ with $u$.",
        r"Multiplying $u$ by three divides its coefficient by three, leaving the projected vector "
        r"unchanged. Omitting the denominator makes the result depend on the arbitrary length of the direction vector.",
        "Mathematics 1b (2026) §§2.3–2.6",
    ),
    "orthogonal-fit": (
        "Least squares",
        "A model can have too few parameters to match every observation. Think of its predictions "
        "as points in the column space of its design matrix. Least squares asks for the prediction "
        "nearest to the observations.",
        r"For real $A$ and $b$, a vector $x$ minimises $\|b-Ax\|_2^2$ exactly when "
        r"$A^T(b-Ax)=0$. These normal equations say the residual is orthogonal to every column. "
        r"The fitted vector $Ax$ is unique. The coefficients are unique when the columns are independent.",
        r"Let $r=b-Ax$ and vary $x$ by $th$ for arbitrary $h$. The squared error becomes "
        r"$\|r\|^2-2t r^TAh+t^2\|Ah\|^2$. At a minimum the linear term must vanish, otherwise "
        r"a small step of the right sign improves the fit. When it vanishes for every $h$, "
        r"the remaining quadratic term can only increase the error or leave it unchanged.",
        r"Fit $y=cx$ at input values $(1,2,2)$ with observations $(2,2,5)$. The equation is "
        r"$9c=2+4+10$, so $c=16/9$. The residual is $(2,-14,13)/9$. "
        r"Check that $2-28+26=0$.",
        r"Residuals sum to zero when the model includes a constant column. Here their sum is $1/9$. "
        r"For numerical work, QR can solve the problem without forming $A^TA$.",
        "Treil (2017) ch. 5 §§3–4 · Mathematics 1b (2026) §2.10",
    ),
    "metric-fit": (
        "Weighted least squares",
        "Two measurements can disagree while one is far more precise. A one-unit error in the "
        "precise measurement should then cost more. Weighting changes the geometry used to decide "
        "which model output is closest.",
        r"For a real symmetric positive definite $W$, define $\langle u,v\rangle_W=u^TWv$. "
        r"Minimising $r^TWr$ with $r=b-Ax$ gives $A^TWr=0$. For independent noise with known "
        r"positive variances $\sigma_i^2$, inverse-variance fitting uses $W_{ii}=1/\sigma_i^2$ "
        r"and zero off-diagonal entries.",
        r"Factor $W=C^TC$ with invertible $C$. Then $r^TWr=\|Cb-CAx\|^2$. Ordinary least squares "
        r"on these transformed data forces the residual $Cr$ to be perpendicular to the columns of "
        r"$CA$. Moving the transpose through the product gives the weighted equation.",
        r"Estimate one constant from readings $6$ and $11$ with standard deviations $1$ and $2$. "
        r"The equation is $(6-c)+(11-c)/4=0$. Thus $5c=35$ and $c=7$. "
        r"The two residuals are $-1$ and $4$, whose weighted sum vanishes.",
        r"Dividing a residual by its standard deviation before squaring already gives inverse-variance "
        r"weighting. With correlated noise, a full inverse covariance can couple errors from different readings.",
        "Mathematics 1b (2026) §§2.3–2.6, 2.10 · 02451 week 5",
    ),
    "qr": (
        "QR factorisation",
        "Two predictor columns may mostly describe the same trend. Remove the part of each new "
        "column already represented by earlier ones. The directions left over are easier to measure "
        "against, and the coefficients you removed let you reconstruct the original columns.",
        r"For a real $m\times n$ matrix with independent columns, thin QR gives $A=QR$ with "
        r"$Q^TQ=I_n$. The $n\times n$ factor $R$ is upper triangular and can have positive diagonal. "
        r"Least squares reduces to solving $Rx=Q^Tb$ by back substitution.",
        r"In Gram–Schmidt, take $r_{ij}=q_i^Ta_j$ for $i<j$. Subtract those components to get "
        r"$v_j=a_j-\sum_{i<j}r_{ij}q_i$. Independence makes $r_{jj}=\|v_j\|$ positive. "
        r"Set $q_j=v_j/r_{jj}$. Rearrangement gives column $j$ of $QR$. Since $Q$ spans the "
        r"prediction space, $Q^T(b-QRx)=0$ yields the triangular system.",
        r"Take columns $(0,3,0)$ and $(4,2,0)$. Their orthonormal directions are "
        r"$(0,1,0)$ and $(1,0,0)$. The first row of $R$ is $(3,2)$ and the second is $(0,4)$. "
        r"For $b=(8,7,5)$, solve $4x_2=8$, then $3x_1+4=7$. The fit is $(8,7,0)$.",
        r"A dependent column gives zero remainder at some step. Dividing by its length is undefined. "
        r"Nearly dependent data also invite rounding errors. Householder reflections offer a stable alternative.",
        "01020 · QR factorisation · Treil (2017) ch. 5 §§3–4",
    ),
    "matrix-structure": (
        "Householder reflections",
        "To turn a dense matrix into triangular form, rotate or reflect each remaining column onto "
        "a coordinate axis. A reflection can remove every entry below its pivot in one operation "
        "while preserving the error length in a least-squares problem.",
        r"For a nonzero real column $v$, the reflector $H=I-2vv^T/(v^Tv)$ reverses the component "
        r"parallel to $v$ and fixes the perpendicular component. Thus $H^T=H$ and $H^2=I$, "
        r"so $H$ is orthogonal.",
        r"To send $x$ to a distinct vector $y$ of equal length, choose $v=x-y$. Expanding gives "
        r"$v^Tv=2(\|x\|^2-y^Tx)=2v^Tx$. Therefore $Hx=x-v=y$. Choosing $y$ on the first axis "
        r"creates the required zeros. In later QR steps apply the reflection only to the trailing coordinates.",
        r"Send $x=(3,4)$ to $y=(-5,0)$. Their difference is $(8,4)$, so take the shorter normal "
        r"$v=(2,1)$ along the same line. Here $v^Tx=10$ and $v^Tv=5$. "
        r"Subtract $4v$ from $x$ to obtain $(-5,0)$, keeping length five.",
        r"If $x=y$ the difference gives a zero normal. For nonzero $x$, choosing the target axis "
        r"sign opposite the leading entry avoids subtracting nearly equal numbers. A zero column already needs no work.",
        "01020 · Householder reflections and QR",
    ),
    "minimum-norm": (
        "Minimum norm and the pseudoinverse",
        "When several settings give the same prediction, a second goal can select one of them. "
        "Choosing the shortest coefficient vector avoids spending effort in directions that leave "
        "all fitted values unchanged.",
        r"For real $A$, $A^+b$ is the unique least-squares minimiser of smallest Euclidean length. "
        r"With singular value decomposition $A=U\Sigma V^T$, the pseudoinverse is "
        r"$A^+=V\Sigma^+U^T$. Transpose the rectangular diagonal array and reciprocate only its "
        r"positive singular values.",
        r"Every least-squares solution has the same fitted output. Split one solution into a kernel "
        r"component and a perpendicular component $x_0$. Removing the kernel part preserves the fit. "
        r"All solutions therefore have the form $x_0+z$ with $Az=0$. By orthogonality their squared "
        r"length is $\|x_0\|^2+\|z\|^2$, uniquely smallest when $z=0$. In SVD coordinates, "
        r"divide each attainable component of $U^Tb$ by its positive stretch to fit it exactly. "
        r"Set all unused input coordinates to zero to remove the kernel part. This gives $A^+b$.",
        r"A pair of motors must produce $x_1+2x_2=10$. The kernel is spanned by $(-2,1)$, "
        r"so the shortest command is $c(1,2)$. Substitution gives $5c=10$, hence $(2,4)$. "
        r"Its squared length is $20$, smaller than the $25$ required by $(0,5)$.",
        r"A tiny positive singular value can produce a huge coefficient when inverted. "
        r"Discarding that direction for stability changes the fitting problem and can increase the residual.",
        "Treil (2017) ch. 5 §4 and ch. 6 §4",
    ),
    "matrix-calculus": (
        "Gradients through a matrix",
        "A prediction error lives in output space, but a learning algorithm updates the entries of "
        "a weight matrix. Follow a small change in those entries forward to the loss, then read off "
        "how much each entry contributed.",
        r"For real column vectors $x\in\mathbb{R}^n$, $b\in\mathbb{R}^m$ and "
        r"$W\in\mathbb{R}^{m\times n}$, let $r=Wx-b$ and $L=\|r\|^2/2$. "
        r"Then $\nabla_W L=rx^T$ and $\nabla_x L=W^Tr$. The matrix gradient lists one partial "
        r"derivative per entry of $W$.",
        r"Perturb $W$ to $W+tH$. The residual becomes $r+tHx$. Expanding the squared length gives "
        r"first-order term $t r^THx$. Its coefficient of $tH_{ij}$ is $r_i x_j$, giving the outer "
        r"product. Perturbing $x$ along $v$ instead gives slope $r^TWv=(W^Tr)^Tv$.",
        r"Take $W=I_2$, $x=(1,3)^T$ and $b=(3,2)^T$. The residual is $(-2,1)^T$. "
        r"The first gradient row is $(-2,-6)$ and the second is $(1,3)$. "
        r"Increasing $W_{12}$ by $t$ changes the first residual to $-2+3t$, confirming slope $-6$.",
        r"For square weights the reversed product $xr^T$ also fits the required shape. "
        r"It would predict slope $1$ here. Checking an off-diagonal perturbation exposes the reversal.",
        "Mathematics 1b (2026) §§3.3–3.8 · 02451 week 8",
    ),
    "eigenvectors": (
        "Eigenvalues and eigenvectors",
        "Repeated applications of a matrix can turn an input at each step. An eigenvector picks "
        "out a direction whose entire evolution reduces to multiplying by one scalar. Over the reals "
        "a negative multiplier reverses direction, and a zero multiplier removes it immediately.",
        r"For a square matrix $A$, an eigenvector $v\ne0$ satisfies $Av=\lambda v$. "
        r"The associated eigenvalue $\lambda$ obeys $\det(A-\lambda I)=0$. "
        r"The eigenspace is the kernel of $A-\lambda I$, including its zero vector.",
        r"Rearranging gives $(A-\lambda I)v=0$. A nonzero solution exists exactly when the matrix "
        r"is singular. Once you find a root of the determinant equation, solve that homogeneous system "
        r"to recover its directions. Applying $A$ again gives $A^2v=\lambda^2v$, so by induction "
        r"$A^kv=\lambda^k v$ for positive integers $k$.",
        r"Take $A=\begin{pmatrix}4&1\\-2&1\end{pmatrix}$. The determinant equation is "
        r"$(4-\lambda)(1-\lambda)+2=0$, with roots $2$ and $3$. For $\lambda=2$ the first row "
        r"requires $2x+y=0$. Choose $(1,-2)^T$ and check its image $(2,-4)^T$.",
        r"Over the reals a quarter turn in the plane has no eigenvector. Over the complex numbers "
        r"its eigenvalues are $i$ and $-i$. Always specify which scalars you allow.",
        "Mathematics 1a (2025) §§12.1–12.2",
    ),
    "diagonalisation": (
        "Diagonalisation and powers",
        "In a coupled recurrence, each output may depend on several previous values. If you can "
        "choose coordinates along independent eigenvectors, each new coordinate evolves separately. "
        "This turns a long simulation into a few scalar powers.",
        r"An $n\times n$ matrix is diagonalisable over the chosen field exactly when it has a basis "
        r"of $n$ eigenvectors. Put them into the columns of $S$ and put the corresponding eigenvalues "
        r"in the same order down the diagonal of $D$. Then $A=SDS^{-1}$.",
        r"Column by column the eigenvector equations say $AS=SD$. Independence makes $S$ invertible. "
        r"Multiplying on the right by $S^{-1}$ gives the factorisation. In a product of copies of "
        r"$SDS^{-1}$ each inner pair $S^{-1}S$ cancels. Hence $A^k=SD^kS^{-1}$ for $k\ge1$.",
        r"Let $A(x,y)=(2x+2y,y)$. The vectors $u=(1,0)$ and $v=(-2,1)$ have multipliers "
        r"$2$ and $1$. Write $(0,1)=2u+v$. After four steps the state is "
        r"$2\cdot 2^4u+v=(30,1)$. The first coordinate follows $0,2,6,14,30$.",
        r"The shear $(x,y)\mapsto(x+y,y)$ has eigenvalue one twice but only one independent "
        r"eigenvector. By contrast the identity has the same repeated root and every basis works.",
        "Mathematics 1a (2025) §§12.3–12.5 · Treil (2017) ch. 4 §2",
    ),
    "adjoints": (
        "Adjoints and complex inner products",
        "A sensor maps an input into measurements. A weighted comparison with a reference can be "
        "made in measurement space or pulled back to input space. The adjoint gives the weights "
        "needed on the input side, even when the sensor has no inverse.",
        r"For complex column vectors use $\langle x,y\rangle=x^*y$, conjugating the first argument. "
        r"With this standard inner product the adjoint of $A$ is its conjugate transpose $A^*$. "
        r"It satisfies $\langle Ax,y\rangle=\langle x,A^*y\rangle$ for all compatible vectors.",
        r"Conjugating a sum of products conjugates each factor. Transposing then reverses the order, "
        r"giving $(Ax)^*=x^*A^*$. Multiply by $y$ on the right. To see uniqueness, if two proposed "
        r"adjoints differ on $y$ by a vector $z$, then $x^*z=0$ for every $x$. Choosing $x=z$ forces $z=0$.",
        r"Take the row $A=(1,i)$, $x=(i,1)^T$ and scalar $y=1+i$. Then $Ax=2i$ and "
        r"$\langle Ax,y\rangle=-2i(1+i)=2-2i$. On the input side $A^*y=(1+i,1-i)^T$. "
        r"Its inner product with $x$ in the first slot gives $-i(1+i)+(1-i)=2-2i$.",
        r"An ordinary transpose would leave $i$ unchanged in the second weight. Even squared lengths "
        r"go wrong without conjugation. The vector $(1,i)^T$ has $x^Tx=0$ but $x^*x=2$.",
        "Treil (2017) ch. 5 §5",
    ),
    "spectrum": (
        "The spectral theorem",
        "A real symmetric matrix defines a quadratic measurement such as an energy or a directional "
        "variance. Its eigenvectors supply perpendicular axes on which the cross terms disappear. "
        "This makes the most and least sensitive directions visible.",
        r"Every real symmetric $A$ has an orthogonal eigenvector matrix $Q$ and a real diagonal "
        r"matrix $\Lambda$ with $A=Q\Lambda Q^T$. On the unit sphere, the minimum and maximum "
        r"of $x^TAx$ are the smallest and largest eigenvalues.",
        r"By compactness, $x^TAx$ has a maximiser $u$ on the unit sphere. For any unit $v$ "
        r"perpendicular to $u$, try $x=u\cos t+v\sin t$. The derivative at zero must vanish, "
        r"so $2v^TAu=0$. Thus $Au$ is parallel to $u$. By symmetry $u^TAv=0$ as well, "
        r"so the perpendicular subspace is invariant. Repeat there to construct an orthonormal eigenbasis. "
        r"Set $c=Q^Tx$. Orthogonality preserves length, so $\sum_i c_i^2=1$ for any unit $x$. "
        r"Substituting gives $x^TAx=\sum_i\lambda_i c_i^2$. This is a weighted average of the "
        r"eigenvalues, bounded by the extremes. Choosing a corresponding unit eigenvector puts "
        r"all the weight on one extreme and attains that bound.",
        r"Consider $A=\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$. Multiplication gives eigenvalue "
        r"$2$ on $(1,1)^T$ and $4$ on $(1,-1)^T$. Divide each vector by $\sqrt{2}$ to get unit "
        r"axes. The first coordinate axis has equal squared components along them, giving $(2+4)/2=3$.",
        r"A repeated largest eigenvalue allows every unit vector in its eigenspace to maximise the "
        r"measurement. Even a simple largest eigenvalue leaves two opposite choices of sign.",
        "Mathematics 1b (2026) §§2.8–2.9 · Treil (2017) ch. 6 §2",
    ),
    "normal-matrices": (
        "Normal matrices",
        "A complex matrix can stretch directions and change their phases. An orthonormal eigenbasis "
        "would separate these effects into scalar multipliers while preserving lengths under the "
        "coordinate change. Normality tells you when such a basis exists.",
        r"A complex square matrix $A$ is normal if $A^*A=AA^*$, with $A^*$ the conjugate transpose. "
        r"This is equivalent to $A=UDU^*$ for unitary $U$ and diagonal $D$. Unitary means "
        r"$U^*U=UU^*=I$.",
        r"By the complex Schur theorem, a unitary change of basis makes $A$ upper triangular, say "
        r"$T$, and preserves normality. Comparing the first diagonal entries of $T^*T$ and $TT^*$ "
        r"equates the squared lengths of the first column and first row. The first column has only "
        r"its diagonal entry available, so the first row has zeros beyond it. Repeat on the remaining "
        r"normal block. Conversely a diagonal matrix commutes with its adjoint, even after unitary change of basis.",
        r"The real quarter turn $R(x,y)=(-y,x)$ has $R^*R=RR^*=I$. Over the complex numbers "
        r"$(1,-i)^T$ and $(1,i)^T$ have multipliers $i$ and $-i$. Their inner product is "
        r"$1+i^2=0$. Divide both by $\sqrt{2}$.",
        r"Distinct eigenvalues guarantee diagonalisability over a field containing all of them. "
        r"They do not guarantee perpendicular axes. The map $(x,y)\mapsto(x+y,2y)$ has eigenvectors "
        r"$(1,0)$ and $(1,1)$ for distinct eigenvalues.",
        "Treil (2017) ch. 6 §§1–2",
    ),
    "spectral-bounds": (
        "Gershgorin discs",
        "Before computing a full spectrum, check whether the diagonal terms already dominate the "
        "coupling enough to settle a stability question. Each row gives one region in the complex "
        "plane where an eigenvalue could lie.",
        r"For any complex square matrix, let $R_i=\sum_{j\ne i}|a_{ij}|$. Every eigenvalue "
        r"$\lambda$ lies in at least one disc $|\lambda-a_{ii}|\le R_i$. If every disc lies "
        r"strictly in the left half-plane, every solution of $\dot x=Ax$ decays to zero.",
        r"Choose a nonzero eigenvector $v$ and a component $v_i$ of largest magnitude. The row "
        r"equation is $(\lambda-a_{ii})v_i=\sum_{j\ne i}a_{ij}v_j$. Each term on the right has "
        r"magnitude at most $|a_{ij}||v_i|$. Apply the triangle inequality and divide by $|v_i|>0$.",
        r"Take $A=\begin{pmatrix}-5&2\\-1&-3\end{pmatrix}$. The discs have centres $-5,-3$ "
        r"and radii $2,1$. Their rightmost points are $-3,-2$. Thus every eigenvalue has real part "
        r"at most $-2$, sufficient for continuous-time decay.",
        r"A disc crossing the imaginary axis leaves the test inconclusive. An upper triangular matrix "
        r"with diagonal $(-1,-2)$ and upper entry $10$ still has both eigenvalues negative despite "
        r"the large first disc. For discrete steps the relevant boundary is the unit circle.",
        "01020 · Gershgorin discs and spectral bounds",
    ),
    "positive-definite": (
        "Positive definite quadratic forms",
        "A quadratic cost may increase in every direction away from the origin or leave a direction "
        "completely unpenalised. Testing just the coordinate axes can miss a flat or descending "
        "diagonal direction.",
        r"A real symmetric matrix $A$ is positive definite if $x^TAx>0$ for every nonzero $x$. "
        r"Positive semidefinite allows equality. Equivalently, all eigenvalues are positive or "
        r"nonnegative, respectively. For complex vectors the analogous test uses Hermitian $A$ and $x^*Ax$.",
        r"In orthonormal eigenvector coordinates $c$, the form equals $\sum_i\lambda_i c_i^2$ "
        r"in the real case. With positive eigenvalues, any nonzero coordinate makes the sum positive. "
        r"Conversely, evaluate the form on each unit eigenvector to isolate its eigenvalue. "
        r"A zero eigenvalue therefore exposes a flat direction in a semidefinite cost.",
        r"Study $4x^2+4xy+(1+t)y^2$. Completing the square gives $(2x+y)^2+ty^2$. "
        r"For $t>0$ both terms vanish together only at the origin. At $t=0$ the line "
        r"$y=-2x$ costs zero. For $t<0$, $(1,-2)$ has cost $4t<0$ while $(1,0)$ has cost four.",
        r"At $t=-1/2$ both diagonal entries are positive and yet the form takes negative values. "
        r"Inspecting only diagonal entries overlooks the mixed term.",
        "Mathematics 1b (2026) §2.9 · Treil (2017) ch. 7 §§4–5",
    ),
    "cholesky": (
        "Cholesky factorisation",
        "A symmetric positive definite system appears when fitting independent predictors or working "
        "with a nonsingular covariance matrix. A triangular factor lets you solve many systems with "
        "the same matrix using two triangular substitutions per right-hand side.",
        r"For a real symmetric positive definite $A$ there is exactly one lower triangular $L$ with "
        r"positive diagonal satisfying $A=LL^T$. Solve $Ax=b$ by first solving $Ly=b$, "
        r"then $L^Tx=y$.",
        r"Entries of $A$ are dot products of rows of $L$. In two dimensions, put $(p,0)$ and "
        r"$(q,r)$ in the rows. Matching entries gives $p=\sqrt{a_{11}}$, $q=a_{21}/p$ and "
        r"$r=\sqrt{a_{22}-q^2}$. The final radicand equals $\det(A)/a_{11}>0$. In higher "
        r"dimensions subtract the contribution of the first column and repeat on the trailing block.",
        r"For $A=\begin{pmatrix}9&6\\6&8\end{pmatrix}$ the formula gives $p=3$, $q=2$ and "
        r"$r=\sqrt{8-4}=2$. For $b=(3,6)^T$, forward substitution gives $y=(1,2)^T$. "
        r"Backward substitution gives $x=(-1/3,1)^T$. Direct multiplication returns $b$.",
        r"The factor need not square to $A$. Here $L^2$ has a zero upper-right entry, whereas $A$ "
        r"has six there. The symmetric positive definite square root solves a different equation.",
        "01020 · Cholesky factorisation · Mathematics 1b (2026) §2.9",
    ),
    "svd": (
        "Singular value decomposition",
        "A rectangular matrix may change dimension, so matching input and output directions can "
        "make little sense. Instead, choose perpendicular input axes whose images are perpendicular. "
        "A unit circle then maps to an ellipse, possibly flattened into a line or point.",
        r"Every real $m\times n$ matrix has $A=U\Sigma V^T$ with orthogonal $U,V$ and rectangular "
        r"diagonal $\Sigma$. Its diagonal entries are the singular values, ordered from largest to "
        r"smallest and all nonnegative. The positive ones are "
        r"square roots of the positive eigenvalues of $A^TA$, counted with multiplicity.",
        r"Choose an orthonormal eigenbasis $v_i$ of $A^TA$ in order of decreasing eigenvalue. "
        r"Its eigenvalues are nonnegative because "
        r"$x^TA^TAx=\|Ax\|^2$. The images satisfy $(Av_i)^TAv_j=\lambda_j v_i^Tv_j$. "
        r"Thus nonzero images are perpendicular and have lengths $\sqrt{\lambda_i}$. Divide each "
        r"by its length to obtain $u_i$. Complete the output basis with perpendicular unit vectors.",
        r"For $A(x,y)=(x+y,x-y,2x)$ the columns $(1,1,2)^T$ and $(1,-1,0)^T$ are perpendicular. "
        r"The input axes already work. Their stretches are $\sqrt{6}$ and $\sqrt{2}$. "
        r"The best rank-one approximation in squared entry error keeps the first column and drops the "
        r"second, losing $1+1=2$. Any rank-one map kills some unit input that $A$ stretches by at "
        r"least $\sqrt{2}$. Its squared error on that input alone bounds the squared entry error from below.",
        r"Zero singular values correspond to lost directions and cannot be used as divisors. "
        r"At a tie across a rank cutoff, different retained directions may give equally good approximations.",
        "Treil (2017) ch. 6 §§3–4",
    ),
    "matrix-norms": (
        "Matrix norms and amplification",
        "A sensor array has a small error budget. If all you know is a bound on total input error, "
        "you need the largest possible amplification over directions. Summing the responses to "
        "separate test inputs answers a different question.",
        r"For a real matrix $A$, the induced Euclidean norm is "
        r"$\|A\|_2=\max_{\|x\|_2=1}\|Ax\|_2$. The Frobenius norm satisfies "
        r"$\|A\|_F^2=\sum_{i,j}a_{ij}^2$. It combines the squared lengths of all columns.",
        r"Write a unit input in the right singular vector basis with coefficients $c_i$. "
        r"The squared output length is $\sum_i \sigma_i^2 c_i^2$, padding with zeros for lost "
        r"directions. Since $\sum_i c_i^2=1$, the largest possible length is the largest singular value. "
        r"The squared Frobenius norm sums all squared singular values because orthogonal changes of "
        r"input or output axes preserve the sum of squared entries.",
        r"The map $(x,y)\mapsto(3x,4y)$ has maximum stretch four along the second axis. "
        r"Its Frobenius norm is $\sqrt{9+16}=5$. An input error of length $0.1$ can produce "
        r"an output error of length $0.4$, never $0.5$.",
        r"The largest individual entry can underestimate amplification. The row $(1,1)$ sends "
        r"the unit input $(1,1)^T/\sqrt{2}$ to $\sqrt{2}$ by adding two contributions.",
        "01020 · Matrix norms · Mathematics 1b (2026) §2.1",
    ),
    "polar-factors": (
        "Polar decomposition",
        "Suppose a sheet deforms and then turns. A measurement of distances between marked points "
        "captures the stretch but loses the final orientation. Polar decomposition identifies which "
        "part of the transformation those distances determine.",
        r"Every real square matrix has a right polar decomposition $A=QP$. Here $Q$ is orthogonal "
        r"and $P$ is the unique symmetric positive semidefinite square root of $A^TA$. "
        r"For invertible $A$, $Q=AP^{-1}$ is also unique.",
        r"Substituting gives $A^TA=PQ^TQP=P^2$. Given the SVD $A=U\Sigma V^T$, "
        r"set $P=V\Sigma V^T$ and $Q=UV^T$. Then $P$ stretches along perpendicular axes by "
        r"nonnegative amounts, $Q^TQ=I$, and multiplying the factors gives $A$. "
        r"In particular, $P$ and $A$ send each input to outputs of equal length.",
        r"Let $A(x,y)=(-3y,2x)$. Its perpendicular columns have lengths two and three, so "
        r"$A^TA$ has diagonal $(4,9)$ and zero elsewhere. First apply $P(x,y)=(2x,3y)$, "
        r"then the quarter turn $Q(u,v)=(-v,u)$. The point $(1,2)$ reaches $(-6,2)$.",
        r"For $A(x,y)=(x,0)$ the stretch is $A$ itself. Both identity and reflection in the first "
        r"axis work for $Q$ because the stretch removes the direction where they differ.",
        "Treil (2017) ch. 6 §§3–4",
    ),
    "block-products": (
        "Direct sums and Kronecker products",
        "Two independent channels may each require their own transformation. A grid of measurements "
        "poses another problem when one transformation mixes rows and another mixes columns. "
        "The way the data are organised determines which block matrix belongs in the model.",
        r"The direct sum $A\oplus B$ has diagonal blocks $A,B$ and zero cross blocks. "
        r"The Kronecker product $A\otimes B$ has block $a_{ij}B$ at position $(i,j)$. "
        r"For $A$ of size $m\times n$ and $B$ of size $p\times q$, its size is $mp\times nq$.",
        r"Read an $n\times q$ grid $X$ row by row into a column vector. The row blocks are "
        r"$x_j=X_{j,:}^T$. Multiplication by $A\otimes B$ gives block $i$ equal to "
        r"$\sum_j a_{ij}Bx_j$. This is precisely row $i$ of $AXB^T$, transposed. "
        r"The direct sum instead acts separately on two stacked inputs.",
        r"Take a grid with rows $(1,2)$ and $(4,8)$. Choose $A=(1,1)$ and $B=(1,-1)$. "
        r"Row differences are $-1,-4$. Their sum is $-5$. The single row "
        r"$A\otimes B=(1,-1,1,-1)$ gives the same answer on $(1,2,4,8)^T$.",
        r"Stacking columns first reverses the order of the factors for the same grid operation. "
        r"Using the previous row unchanged on $(1,4,2,8)^T$ gives $-9$ and mixes the wrong neighbours.",
        "01020 · Direct sums and Kronecker products",
    ),
}
