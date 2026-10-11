# Full classical obstruction

Date: 2026-10-12. Status: a new complete derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note completes the classical SU(3) comparison left open by [the paired four-color obstruction](four-color-obstruction.md). It uses the normalization of [the research problem](../input/69-bfss-higher-rank-excited-states.md).

## Result

Let $X_i,P_i$, $1\le i\le9$, be arbitrary traceless Hermitian $3\times3$ matrices, and define

$$
H(X,P)=\frac12\sum_i\operatorname{Tr}P_i^2
 +\frac12\sum_{i<j}\|[X_i,X_j]\|_{\mathrm{HS}}^2,
\qquad
L_{ij}=\operatorname{Tr}(X_iP_j-X_jP_i).
$$

Write the nonnegative skew singular values of the real antisymmetric matrix $L$ as $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$. Then

$$
\boxed{
H(X,P)\ge F(\lambda_2,\lambda_3,\lambda_4),
\qquad
F(b,c,d)=\inf_{r_i>0}\left[
\frac{b^2}{2r_1}+\frac{c^2}{2r_2}+\frac{d^2}{2r_3}
+r_1r_2+r_1r_3+r_2r_3
\right].
}
\tag{1}
$$

No Gauss constraint is needed for this lower bound. It therefore holds on the physical classical phase space. If $\lambda_3>0$, every finite configuration has strict inequality. The known Gauss-constrained SU(2)+1 separating sequence approaches the right side, so the exact global constrained classical infimum is

$$
\inf_{\substack{\operatorname{spec}_{\mathrm{skew}}L=\lambda\\
\sum_i[X_i,P_i]=0}}H(X,P)
=F(\lambda_2,\lambda_3,\lambda_4).
\tag{2}
$$

Thus no classical SU(3) shape, momentum assignment, or angular anisotropy can beat the lowest classical breakup energy. This is a statement about the leading classical coefficient. It neither establishes nor excludes a positive-energy quantum eigenvalue below the exact quantum threshold.

## Coordinate reduction

If $X=0$, or if every angular summand below has $y_i=0$, then $L=0$ and the lower bound is simply $H\ge0$. More generally, when $\lambda_3=0$ one has $F(\lambda_2,0,0)=0$, so nonnegativity already proves (1). The nontrivial proof can therefore assume $\lambda_3>0$; after deletion of zero-$y$ columns it still has at least three columns, and the harmonic radius used below is positive.

Use the trace inner product to identify the color algebra with $\mathbb R^8$. An orthogonal change of color basis diagonalizes the positive matrix $X^TX$. This is only a choice of orthonormal coordinates in the color vector space; it is not assumed to preserve the SU(3) bracket tensor as a fixed array. In the chosen basis $E_\alpha$, write

$$
X_i=\sum_{\alpha=1}^m x_{i\alpha}E_\alpha,
\qquad
x_\alpha\cdot x_\beta=q_\alpha\delta_{\alpha\beta},
\qquad q_\alpha>0,
\qquad m\le8.
$$

Let $p_\alpha\in\mathbb R^9$ be the corresponding column of $P$, and put

$$
y_\alpha=\sqrt{q_\alpha}\,\|p_\alpha\|,
\qquad Q=\sum_\alpha q_\alpha.
$$

Momentum components in the unused color directions contribute nonnegative kinetic energy and no angular momentum. Therefore

$$
T\ge\frac12\sum_{\alpha=1}^m\frac{y_\alpha^2}{q_\alpha},
\qquad
L=\sum_{\alpha=1}^m x_\alpha\wedge p_\alpha.
\tag{3}
$$

A spatial orthogonal rotation can put the nonzero coordinate rows in the form $A_\alpha=\sqrt{q_\alpha}E_\alpha$. These are trace-orthogonal color matrices. The polarized SU(3) fourth-power identity then gives, for any $m\le8$,

$$
V=\frac{Q^2}{4}-\frac12\sum_\alpha q_\alpha^2
 +\frac32\left\|\sum_\alpha
 \left(A_\alpha^2-\frac{q_\alpha}{3}\mathbf1\right)\right\|_{\mathrm{HS}}^2.
\tag{4}
$$

Each summand inside the norm has length $q_\alpha/\sqrt6$. The reverse triangle inequality yields the scalar lower bound

$$
\boxed{
V\ge B(q):=\frac{Q^2}{4}-\frac12\sum_\alpha q_\alpha^2
 +\frac14(2q_{\max}-Q)_+^2.
}
\tag{5}
$$

The full derivation of (4) is in [four-color-obstruction.md](four-color-obstruction.md). Two elementary properties of $B$ are useful below. If no coordinate exceeds $Q/2$, its formula is the first two terms of (5). If one coordinate $q_h$ exceeds $Q/2$, then

$$
B(q)=\sum_{\substack{i<j\\i,j\ne h}}q_iq_j.
\tag{6}
$$

The formulas and their first derivatives agree on $q_h=Q/2$. In particular, $B$ is continuously differentiable on the nonnegative orthant and nondecreasing in every coordinate: in the first region $\partial_{q_i}B=Q/2-q_i\ge0$, while in the second this is immediate from (6). Terms with $y_i=0$ can consequently be deleted, decreasing $B$ without changing the kinetic lower bound or the angular momentum. The remaining indices have $q_i,y_i>0$.

## Nuclear majorization

For any subset $I$ of $k$ color columns, $\sum_{i\in I}x_i\wedge p_i$ has rank at most $2k$. The nuclear-norm best-rank approximation bound for $L$ therefore gives

$$
2\sum_{j>k}\lambda_j
\le\left\|L-\sum_{i\in I}x_i\wedge p_i\right\|_*
\le\sum_{i\notin I}\|x_i\wedge p_i\|_*
\le2\sum_{i\notin I}y_i.
\tag{7}
$$

The factor two occurs because each nonzero skew singular value appears twice among the ordinary singular values. The final inequality uses

$$
\|x\wedge p\|_*=2\sqrt{\|x\|^2\|p\|^2-(x\cdot p)^2}
\le2\|x\|\|p\|.
$$

Choose $I$ to contain the $k$ largest $y_i$. If $y^\downarrow$ is the decreasing rearrangement and $S_y=\sum_i y_i$, then

$$
\sum_{i>k}y_i^\downarrow\ge\sum_{j>k}\lambda_j
\qquad(k=0,1,\ldots,m-1).
\tag{8}
$$

If $m<4$, rank $L\le2m$ makes $\lambda_{m+1},\ldots,\lambda_4$ zero. Define a vector of length $m$ by

$$
\Lambda=(S_y-\lambda_2-\lambda_3-\lambda_4,
\lambda_2,\lambda_3,\lambda_4,0,\ldots,0),
\tag{9}
$$

omitting the forced zero trailing entries when $m<4$. The $k=0$ inequality makes $\Lambda_1\ge\lambda_1$, so this vector is decreasing. Equation (8), together with equality of the total sums, says exactly that

$$
y\prec\Lambda.
\tag{10}
$$

Equivalently, $y$ belongs to the permutahedron $\mathcal P_\Lambda$, the convex hull of all coordinate permutations of $\Lambda$. Crucially, the last three nonzero entries of $\Lambda$ are the original $\lambda_2,\lambda_3,\lambda_4$; any excess in the nuclear triangle bound has been absorbed into its first entry.

## Exchange concavity

Fix the positive numbers $a_i=y_i/q_i$, and on the nonnegative orthant define

$$
f(z)=\frac12\sum_i a_i z_i
 +B\left(\frac{z_1}{a_1},\ldots,\frac{z_m}{a_m}\right).
\tag{11}
$$

At $z=y$, equations (3) and (5) imply $H\ge f(y)$. The central observation is that $f$ is concave along every coordinate-exchange line

$$
z(t)=z+t e_i-t e_j.
\tag{12}
$$

To verify this, write $r_i=1/a_i$, $r_j=1/a_j$, so the corresponding radii vary as $q_i(t)=q_i+r_it$, $q_j(t)=q_j-r_jt$. The kinetic term in (11) is affine. Away from a change of region in (5), the second derivative of its potential term is

$$
\frac{d^2B}{dt^2}
=\begin{cases}
-\tfrac12(r_i+r_j)^2,& q_{\max}\le Q/2,\\
-2r_ir_j,& q_h>Q/2\text{ for }h\notin\{i,j\},\\
0,& q_h>Q/2\text{ for }h\in\{i,j\}.
\end{cases}
\tag{13}
$$

All are nonpositive. Since $B$ is continuously differentiable at the region boundary, no upward jump of the first derivative occurs there. This proves concavity on the entire allowed line segment, including its endpoints.

Every edge of a permutahedron is parallel to some $e_i-e_j$. Consequently a continuous function with the exchange-concavity property attains a minimum on a permutahedron at a vertex. For completeness, take any nonvertex point and its smallest containing face. A line through that point parallel to an edge of the face has a nontrivial segment in the face, with both endpoints in proper faces. Concavity puts at least one endpoint at a value no greater than that of the original point. Iteration strictly decreases face dimension until a vertex is reached. The edge assertion follows directly from the ordered-partition description of permutahedron faces: a one-dimensional face exchanges two coordinate positions while all others are fixed.

Apply this to $f$ on $\mathcal P_\Lambda$. There is a coordinate permutation $z^*$ of $\Lambda$ such that

$$
H\ge f(y)\ge f(z^*).
\tag{14}
$$

At most four entries of $z^*$ are nonzero. The associated radii $q_i^*=z_i^*/a_i$ have the same support. Thus the scalar lower-bound problem has reduced to at most four radii, even when the original coordinate covariance has rank eight. This is an inequality reduction; it does not assert that the original physical configuration is gauge equivalent to a four-color one.

## Four-radius comparison

Consider the nonzero entries of $z^*$ and append zeros to obtain four entries. Their decreasing arrangement is $(\Lambda_1,b,c,d)$ with $(b,c,d)=(\lambda_2,\lambda_3,\lambda_4)$ and $\Lambda_1\ge b\ge c\ge d$. Order the four associated radii as $q_0\ge q_1\ge q_2\ge q_3\ge0$. Rearrangement gives

$$
\frac12\sum_i\frac{(z_i^*)^2}{q_i^*}
\ge\frac{\Lambda_1^2}{2q_0}+\frac{b^2}{2q_1}
 +\frac{c^2}{2q_2}+\frac{d^2}{2q_3}.
\tag{15}
$$

Zero-over-zero terms are interpreted by the original continuous reduction, or by positive-radius limits. For these four radii the proof in [four-color-obstruction.md](four-color-obstruction.md) uses exactly the scalar bound $B$ and proves

$$
B(q)\ge q_2q_3+h(q_2+q_3),
\qquad h=\frac{q_0q_1}{q_0+q_1}.
\tag{16}
$$

Because $\Lambda_1\ge b$, equations (15) and (16) imply

$$
\begin{aligned}
f(z^*)
&\ge\frac{b^2}{2h}+\frac{c^2}{2q_2}+\frac{d^2}{2q_3}
 +h(q_2+q_3)+q_2q_3\\
&\ge F(b,c,d).
\end{aligned}
\tag{17}
$$

Together with (14), this proves (1) for arbitrary coordinate rank and arbitrary momenta. The entire argument precedes imposition of Gauss law.

## Strictness and sharpness

If $c=\lambda_3>0$, all vertices involved in (14) have at least three positive entries and finite positive associated radii. The scalar four-radius comparison is strict for every such vertex. Indeed, equality in (16), with $q_2>0$, forces $q_0=q_1=q_2=q_3=q>0$. If (17) were also an equality, the effective radii $(h,q_2,q_3)=(q/2,q,q)$ would minimize $F(b,c,d)$. The stationarity equations would then imply $b^2=q^3$ and $c^2=3q^3$, contrary to $b\ge c>0$. If $d=0$, a positive third effective radius cannot minimize the same function, and equality in (16) already contradicts the zero support of that vertex. There are only finitely many vertices, so $f(y)\ge\min_{z^*}f(z^*)>F(b,c,d)$. This proves finite-configuration strictness.

The infimum is nevertheless sharp. Choose a normalized U(1) matrix commuting with an SU(2) block. In a spatial two-plane put a U(1) coordinate of norm $R$ and its transverse momentum of norm $\lambda_1/R$. In three disjoint two-planes put the minimizing SU(2) paired rotator for angular values $(b,c,d)$. All cross commutators vanish, Gauss law holds termwise, and the angular spectrum is exactly $\lambda$. The energy is

$$
F(b,c,d)+\frac{\lambda_1^2}{2R^2},
$$

using minimizing sequences if some internal angular value vanishes. Sending $R\to\infty$ proves (2). It agrees with the [exact classical breakup calculation](anisotropic-binding.md) and the matching leading ordinary-sector quantum threshold in [su2-semiclassical-trial.md](su2-semiclassical-trial.md).

## Spectral implication

This closes the search for a strictly favorable leading classical coefficient in SU(3): the fully constrained classical infimum equals the lowest breakup coefficient, and every finite positive-threshold configuration lies strictly above it. In particular, broader numerical searches over classical color shape and momentum cannot supply a missing subthreshold coefficient.

The proof does not transfer to a pointwise positive quantum remainder after fermions and operator ordering. Nor is its classical strictness uniform near a separating channel. It therefore leaves open binding determined by lower-order quantum effects, channel mixing, or a genuinely quantum variational mechanism. It makes no assertion about the existence or absence of higher-rank BFSS excited eigenvalues, and it has not been extended here to SU($N$) with $N>3$.
