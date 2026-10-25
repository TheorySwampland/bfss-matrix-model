# Nearest cluster operator width

A globally nearest commuting tuple controls the residual operator norm inside every cluster of its joint eigenspaces, with a constant independent of the cluster rank. If the cluster's center diameter is at most \(D\), then every compressed residual matrix has operator norm at most \(146D\). A smooth short-root Schur cutoff consequently has operator norm \(O(R)\) globally, with no factor \(\sqrt N\).

The result concerns the actual residual of a global nearest point. It does not hold here by inference from a generic Hilbert–Schmidt tube or a merely horizontal normal vector. The cutoff is smooth as a function of the root difference; a sharp indicator is not assigned an operator-norm bound. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The hereditary nearest-point property is taken from [nearest cluster residual width](nearest-cluster-residual-width.md); the argument below is new and has not undergone an independent review.

## Joint diagonal objective

Let \(X=C+Y\) be a traceless Hermitian nine-tuple, with \(C\) a global Hilbert–Schmidt-nearest commuting tuple. Choose any simultaneous eigenbasis,

\[
C_I=\operatorname{diag}(c_1^I,\ldots,c_N^I).
\tag{1}
\]

The previously established first variation gives \((Y_I)_{aa}=0\). Moreover, a compression to any projection commuting with all \(C_I\) remains nearest among commuting tuples with the same component traces.

Fix such a compression of rank \(k\ge2\), and subtract its scalar means. For this section use \(X_I,C_I,Y_I\) for the compressed, centered matrices, so

\[
X_I=C_I+Y_I,\qquad
C_I\text{ diagonal},\qquad
\operatorname{diag}Y_I=0.
\tag{2}
\]

Define

\[
D=\max_I\|C_I\|_{\rm op},\qquad
M=\max_I\|Y_I\|_{\rm op}.
\tag{3}
\]

For any unitary \(U\in U(k)\), the closest tuple diagonal in its basis is
\[
U\operatorname{diag}(U^\dagger X_IU)U^\dagger.
\]
Its components commute and have the required traces. Therefore the hereditary nearest-point property says that the joint diagonal objective

\[
\mathcal F(U)
=\sum_{I=1}^9
\|\operatorname{diag}(U^\dagger X_IU)\|_{\rm HS}^2
\tag{4}
\]

obeys

\[
\boxed{\mathcal F(U)\le\mathcal F(1)
=\sum_I\|C_I\|_{\rm HS}^2.}
\tag{5}
\]

Indeed, the squared error of the best tuple in that basis is
\(\sum_I\|X_I\|_{\rm HS}^2-\mathcal F(U)\).
Scalar mean subtraction contributes the same constant to every objective and does not alter (5).

## Rotation supported in two dimensions

Choose \(I_0\) and a unit eigenvector \(u\) of \(Y_{I_0}\) with eigenvalue of absolute value \(M\). There exists \(U\in SU(k)\) such that

\[
Ue_1=u,\qquad
\operatorname{rank}(U-1)\le2,\qquad
\|U-1\|_1\le4,\qquad
\|U-1\|_{\rm HS}\le2\sqrt2.
\tag{6}
\]

For a direct construction, write \(u=\alpha e_1+\beta w\), where \(w\perp e_1\), \(\|w\|=1\), and \(\beta\ge0\). On the span of \(e_1,w\), the matrix
\[
\begin{pmatrix}\alpha&-\beta\\ \beta&\bar\alpha\end{pmatrix}
\]
is unitary with determinant one and sends \(e_1\) to \(u\); set \(U=1\) on its orthogonal complement. If \(\beta=0\), use any second basis vector for the compensating phase, or choose the phase of the eigenvector so that \(u=e_1\). The norm bounds in (6) follow from rank at most two and \(\|U-1\|_{\rm op}\le2\).

Put \(C_I'=U^\dagger C_IU\), \(Y_I'=U^\dagger Y_IU\). Since the \((1,1)\) entry of \(Y_{I_0}'\) has absolute value \(M\),

\[
\sum_I\|\operatorname{diag}Y_I'\|_{\rm HS}^2\ge M^2.
\tag{7}
\]

On the other hand, because \(C_I\) is diagonal,

\[
\begin{aligned}
\|C_I\|_{\rm HS}^2
-\|\operatorname{diag}C_I'\|_{\rm HS}^2
&=\|\operatorname{offdiag}C_I'\|_{\rm HS}^2\\
&\le\|C_I'-C_I\|_{\rm HS}^2\\
&\le4D^2\|U-1\|_{\rm HS}^2
\le32D^2.
\end{aligned}
\tag{8}
\]

The third line follows by expanding
\(C_I'-C_I=U^\dagger C_I(U-1)+(U^\dagger-1)C_I\).
Summing (8) over the nine matrices costs at most \(288D^2\).

The mixed diagonal term has a rank-independent trace-norm bound. Since \(\operatorname{diag}Y_I=0\),

\[
\begin{aligned}
\left|\operatorname{Tr}\!\left(
\operatorname{diag}C_I'\operatorname{diag}Y_I'\right)\right|
&=\left|\operatorname{Tr}\!\left(
\operatorname{diag}C_I'(Y_I'-Y_I)\right)\right|\\
&\le D\|Y_I'-Y_I\|_1\\
&\le2DM\|U-1\|_1
\le8DM.
\end{aligned}
\tag{9}
\]

Here \(\|\operatorname{diag}C_I'\|_{\rm op}\le\|C_I'\|_{\rm op}\le D\). Expanding \(Y_I'-Y_I\) as in (8), now using the trace norm, proves the third line.

Expand (4) into its \(C'\), mixed and \(Y'\) terms. Equations (5), (7)–(9) give

\[
0\ge\mathcal F(U)-\mathcal F(1)
\ge M^2-144DM-288D^2.
\tag{10}
\]

Solving this scalar quadratic proves

\[
\boxed{
M\le(72+\sqrt{5472})D<146D.
}
\tag{11}
\]

The zero case \(D=0\) is included directly in (10). A rank-one compression has zero residual by the diagonal first variation, so the conclusion holds for all cluster ranks.

## Cluster form

Return to the original simultaneous eigenbasis, and let \(S\) be any subset of color labels. After centering the compressed tuple,

\[
D_S=\max_I\left\|
P_SC_IP_S-\bar c_{S,I}P_S
\right\|_{\rm op}
\le\operatorname{diam}\{c_a:a\in S\}.
\]

Equation (11) therefore gives

\[
\boxed{
\max_I\|P_SY_IP_S\|_{\rm op}
\le146\operatorname{diam}\{c_a:a\in S\}.
}
\tag{12}
\]

For example, all centers in a ball of radius \(R\) give a residual compression of operator norm at most \(292R\). If they coincide, the compression is exactly zero. Subsets inside a degenerate joint eigenspace are allowed, and the invariant projection formulation makes the result independent of basis choices inside those eigenspaces.

The proof uses a unitary supported in at most two color dimensions. Its cost depends on the centered operator norm of the cluster, rather than its Hilbert–Schmidt norm or number of colors. This is the step that removes a factor \(\sqrt{|S|}\) from the earlier variance estimate.

## Smooth short-root field

Choose once and for all a real even function \(f\in C_c^\infty(\mathbb R^9)\) with

\[
0\le f\le1,\qquad
f(z)=1\quad(|z|\le1),\qquad
f(z)=0\quad(|z|\ge2).
\tag{13}
\]

Use the Fourier convention
\[
\widehat f(\xi)=\int_{\mathbb R^9}e^{-i\xi\cdot z}f(z)\,dz,
\qquad
A_f=(2\pi)^{-9}\int_{\mathbb R^9}|\widehat f(\xi)|\,d\xi<\infty.
\tag{14}
\]

For \(R>0\), define

\[
(Y_{R,I})_{ab}
=f\!\left(\frac{c_a-c_b}{R}\right)(Y_I)_{ab}.
\tag{15}
\]

This is a Hermitian traceless matrix. In invariant form it is the bounded Schur multiplier

\[
Y_{R,I}
=(2\pi)^{-9}\int_{\mathbb R^9}
\widehat f(\xi)\,
e^{i\xi\cdot C/R}Y_Ie^{-i\xi\cdot C/R}\,d\xi.
\tag{16}
\]

The integral converges in operator norm. Formula (16) makes simultaneous unitary equivariance and invariance under basis changes in degenerate eigenspaces explicit.

For any two joint spectral projections \(P,Q\), the same Fourier representation gives the rectangular bound

\[
\boxed{
\|P Y_{R,I}Q\|_{\rm op}
\le A_f\|P Y_IQ\|_{\rm op}.
}
\tag{17}
\]

Both projections commute with the exponentials in (16). This is a genuine Schur-multiplier estimate; entrywise boundedness of \(f\) alone would not justify (17).

## Grid assembly

Partition \(\mathbb R^9\) into half-open cubes of side \(3R\), indexed by \(\alpha\in\mathbb Z^9\), and let \(P_\alpha\) collect the color centers in a cube. Empty cubes contribute zero. If the cube indices differ by at least two in some coordinate, their points have distance greater than \(2R\), and (13) makes
\[
P_\alpha Y_{R,I}P_\beta=0.
\tag{18}
\]

Thus only offsets \(\beta-\alpha\in\{-1,0,1\}^9\) remain. The union of two such neighboring cubes has diameter at most
\(2\sqrt9(3R)=18R\).
Apply (12) to the union of their color sets, then compress to its rectangular block:

\[
\|P_\alpha Y_IP_\beta\|_{\rm op}
\le146(18R)=2628R.
\tag{19}
\]

For each fixed offset \(e\in\{-1,0,1\}^9\), the operator
\[
T_{e,I}=\sum_\alpha P_\alpha Y_{R,I}P_{\alpha+e}
\]
has pairwise orthogonal domain blocks and pairwise orthogonal range blocks. Therefore its operator norm is the supremum of its block norms. Equations (17), (19) imply
\[
\|T_{e,I}\|_{\rm op}\le2628A_fR.
\]
Finally sum the \(3^9\) offsets:

\[
\boxed{
\max_I\|Y_{R,I}\|_{\rm op}
\le C_f R,\qquad
C_f=2628\cdot3^9 A_f.
}
\tag{20}
\]

The constant is deliberately nonoptimal and depends only on the fixed nine-dimensional cutoff. It is independent of rank, the number of occupied cubes, center multiplicities, total radius and minimum gap.

Because \(0\le f\le1\) and \(f\) is supported on roots of length at most \(2R\), the earlier short-root Hilbert–Schmidt estimate also gives

\[
\boxed{|Y_R|^2\le4C_9NR^2,\qquad C_9<427.}
\tag{21}
\]

## Use and boundary

The decomposition
\[
Y=Y_R+(Y-Y_R)
\]
has two useful exact properties: the first term has operator norm \(O(R)\), and the second has zero matrix entries on all roots of length at most \(R\). Thus a comparison involving strong roots with length at least \(L\gg R\) can use the actual bounded background \(Y_R\), without converting an ambient Hilbert–Schmidt radius into an operator norm.

This statement is about the smooth multiplier (15). No corresponding operator-norm bound is asserted for the sharp cutoff \(\mathbf1_{\{|c_a-c_b|\le R\}}Y_{ab}\), since its Schur-multiplier norm has not been controlled here.

Nor does (20) make \(C(X)\) or \(Y_R(X)\) a smooth coordinate change. A global nearest point can be nonunique, its derivative can be singular, and the eigenprojections move with \(X\). The kinetic and gauge comparison for that moving decomposition remains to be established. In particular, (12), (20) must not be applied to arbitrary vectors in an enlarged fixed normal fiber unless its nearest-point property is retained or separately justified.

The new result is rank-independent operator-norm control of the actual local and smoothly truncated nearest-point residual. It supplies the deterministic width estimate missing from a generic Hilbert–Schmidt tube argument, within this precisely stated nearest-point setting. It does not itself prove the global angular heat bound or the ordered thermal proposition.
