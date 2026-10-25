# Gap-free commutator fiber cover

A bounded exact Hermitian commutator fiber with common curvature support of dimension \(r\) has an operator-norm cover modulo \(SU(n-r)\) with

\[
\boxed{
\log M\le C_d n^2+
C_d(nr+n)\log\left(1+\frac R\varepsilon\right).
}
\]

The estimate is uniform in the prescribed curvature and requires no spectral gap, singular-value bound, or rank-times-\(\log n\) correction. Every center is an actual point of the same exact fiber, with the same operator-radius bound.

The proof combines the actual-matrix slices in [core spectral fiber slice](core-spectral-fiber-slice.md) with [algebraic entropy in an arbitrary norm](algebraic-norm-entropy.md). The strict eigenvalue ordering in each slice is retained by the entropy theorem. Neither a rational reconstruction nor a Euclidean-to-operator-norm comparison is needed.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new geometric consequence of those two proved inputs. It supplies an exact-center orbit cover for later localization. No IMS or heat comparison is asserted here.

## Theorem

Fix \(d\ge1\), \(n\ge2\), a subspace \(W\subset\mathbb C^n\) of dimension \(0\le r<n\), and

\[
Q=W^\perp,\qquad m=n-r,\qquad H=SU(Q).
\tag{1}
\]

Let \(F_{ij}=-F_{ji}\) be fixed skew-Hermitian matrices satisfying

\[
QF_{ij}Q=\gamma_{ij}I_Q,
\qquad QF_{ij}P_W=0.
\tag{2}
\]

Thus \(H\) centralizes the source. Condition (2) includes raw curvature supported on \(W\) and its tracefree projection. With the convention
\(-i[B_i,B_j]=-K_{ij}\), one has \(F_{ij}=-iK_{ij}\).

For \(R>0\), define

\[
\begin{aligned}
\mathcal M_F(R)=\{B\in\operatorname{Herm}(n)^d:\;&
\operatorname{Tr}B_i=0,\ [B_i,B_j]=F_{ij},\\
&\|B\|_{\rm op,\infty}:=\max_i\|B_i\|_{\rm op}\le R\}.
\end{aligned}
\tag{3}
\]

Assume the set is nonempty. For every \(\varepsilon>0\), there are centers
\(B^{(1)},\ldots,B^{(M)}\in\mathcal M_F(R)\) such that

\[
\boxed{
\mathcal M_F(R)\subset
\bigcup_{j=1}^M
H\left(B^{(j)}+\mathbb B_{\rm op,\infty}(\varepsilon)\right),
}
\tag{4}
\]

and

\[
\boxed{
\begin{aligned}
\log M
&\le C_d n^2+
d(2nr-r^2+n-r-1)
\log\left(1+\frac R\varepsilon\right)\\
&\le C_d n^2+
C_d(nr+n)\log\left(1+\frac R\varepsilon\right).
\end{aligned}}
\tag{5}
\]

The constant \(C_d\) depends only on the fixed number of matrices \(d\). In particular, it is independent of \(F\), \(W\), \(R\), \(\varepsilon\), the ranks of the individual commutators, and every eigenvalue gap.

The balls in (4) can be taken closed. For an open-radius statement, construct the net at \(\varepsilon/2\); the resulting fixed change in the logarithmic scale is absorbed by the \(C_dn^2\) term.

Equivalently, (4) is an internal net for the quotient metric

\[
d_H(B,C)=
\inf_{h\in H}\max_i\|B_i-hC_ih^\dagger\|_{\rm op}.
\tag{6}
\]

The empty-fiber case is vacuous.

## Exact slice input

The core-slice construction supplies a finite family \(S_\alpha\) in the original real vector space

\[
\mathcal V=\{B\in\operatorname{Herm}(n)^d:
\operatorname{Tr}B_i=0\},
\qquad
\dim_{\mathbb R}\mathcal V=d(n^2-1).
\tag{7}
\]

For clarity, its precise input to the covering argument is:

* Every \(S_\alpha\) is contained in the exact fiber \([B_i,B_j]=F_{ij}\).
* Every \(H\)-orbit in the fiber meets at least one \(S_\alpha\).
* Each \(S_\alpha\) is defined by finitely many equations of degree at most two, and by \(b_\alpha\le m-1\) strict linear inequalities.

For a label whose core spectral multiplicities have \(s_\alpha\) blocks,

\[
\dim_{\mathbb R}S_\alpha
\le k_\alpha
:=
d(2nr-r^2+s_\alpha-1)
\le d(2nr-r^2+m-1).
\tag{8}
\]

The number of labels is at most

\[
L\le2^{m-1}(m(m-1)+1)^d.
\tag{9}
\]

These are slices in the actual \(B_i\) entries, not only parameters for an abstract quotient. Their bounded parts are obtained simply by intersecting with the original norm ball \(\mathbb B_{\rm op,\infty}(R)\).

The strict inequalities order the distinct eigenvalues of a maximal-spectrum linear combination of the complementary compressions \(QB_iQ\). They must remain in the definition. Replacing them by weak ordering in the displayed polynomial equations can add higher-dimensional collision components; that replacement is not used here.

## Apply the arbitrary-norm entropy theorem

Use on \(\mathcal V\) the norm whose unit ball is

\[
K_{\rm op}
=\{B:\max_i\|B_i\|_{\rm op}\le1\}.
\tag{10}
\]

This is a symmetric convex norm ball in the real vector space (7). The entropy theorem applies to every basic semialgebraic slice above with degree \(D=2\), ambient dimension \(d(n^2-1)\), \(b_\alpha\le m-1\), and real dimension \(k_\alpha\). Its internal-center conclusion gives

\[
\boxed{
\log N_{\alpha}^{\rm in}(\varepsilon)
\le C_d n^2+
k_\alpha\log\left(1+\frac R\varepsilon\right).
}
\tag{11}
\]

The constant is independent of the polynomial coefficients, so it does not depend on the source \(F\) or the fixed direction selected for that slice. The number of polynomial equalities is arbitrary in that theorem; combining them or estimating their coefficients is unnecessary.

Every center counted in (11) lies in
\(S_\alpha\cap\mathbb B_{\rm op,\infty}(R)\), and hence in the actual exact fiber (3). There is no rounding of a rational formula and no approximate-curvature center.

If \(B\in\mathcal M_F(R)\), choose \(h\in H\) with \(hBh^\dagger\in S_\alpha\). Conjugation preserves the tuple operator norm, so the bounded slice net supplies a center \(B^{(j)}\) with

\[
\max_i\|hB_ih^\dagger-B_i^{(j)}\|_{\rm op}\le\varepsilon.
\tag{12}
\]

Conjugating back gives exactly (4). Summing the finite slice covers and using (8)–(9) gives

\[
\begin{aligned}
\log M
&\le \log L+\max_\alpha\log N_\alpha^{\rm in}(\varepsilon)\\
&\le C_d n^2+
d(2nr-r^2+m-1)\log\left(1+\frac R\varepsilon\right),
\end{aligned}
\tag{13}
\]

which is (5).

## Boundary rank

For \(r=0\), a nonempty fiber under (2) is the commuting fiber, because a commutator has zero trace. The theorem gives the valid sharper dimension coefficient \(d(n-1)\) in (5).

For \(r=n\), take \(H\) trivial and use the full ambient operator ball. A maximal \(\varepsilon\)-separated subset of the actual fiber has cardinality at most

\[
\left(1+\frac{2R}{\varepsilon}\right)^{d(n^2-1)}
\tag{14}
\]

by the norm-ball volume argument. Its points form an internal net. Thus the coarse form
\[
\log M\le C_d n^2+C_d(nr+n)\log(1+R/\varepsilon)
\]
also holds for full support, without using a complementary core or the sharper coefficient in the first line of (5).

No step requires that \(W^\perp\) reduce the matrices \(B_i\).

## Fixed-width neighborhood

Let \(w>0\), and consider the ordinary operator-norm neighborhood of the exact bounded fiber inside \(\mathcal V\):

\[
\mathcal U_w=
\{X\in\mathcal V:\operatorname{dist}_{\rm op,\infty}(X,\mathcal M_F(R))<w\}.
\tag{15}
\]

It is \(H\)-invariant because the fiber and the norm are \(H\)-invariant. Choose

\[
\varepsilon=\min\{R,w/4,1/4\}.
\tag{16}
\]

The same exact centers then give

\[
\boxed{
\mathcal U_w\subset
\bigcup_{j=1}^M
H\left(B^{(j)}+\mathbb B_{\rm op,\infty}^{\,\circ}(2w)\right).
}
\tag{17}
\]

Indeed, each point is within \(w\) of a fiber point, which is within quotient distance \(\varepsilon\le w/4\) of a center. The total distance is strictly below \(w+\varepsilon<2w\).

For fixed \(w\), the number of centers obeys

\[
\boxed{
\log M\le C_{d,w}n^2+
C_d(nr+n)\log(\mathrm e+R).
}
\tag{18}
\]

Every center satisfies the exact prescribed commutator equations and
\[
|B^{(j)}|_{\rm HS}\le\sqrt{dn}\,R.
\tag{19}
\]

This form of the result supplies an actual finite family of fixed-width ordinary tubes, with the same fixed residual group and no gap restriction. Constructing a smooth equivariant partition, paying its kinetic cost, and bounding the local interacting heat are separate operations.

## Scope of the advance

The estimate removes the gap hypothesis of [gapped commutator fiber cover](gapped-commutator-fiber-cover.md). It also avoids the rank-times-\(\log n\) loss that can arise from Euclidean covering of a rational reconstruction.

The reason is specific: the complementary-core spectral construction produces low-dimensional fixed-degree strict strata directly in the original matrix coordinates, and the entropy theorem works in their original norm. This is stronger than a bare dimension count and does not follow from homogeneity of the commutator map.

The result concerns the exact prescribed-curvature fiber and a fixed-width neighborhood of it. It does not show that a small commutator residual places a tuple in such a neighborhood with a uniform constant. Nor does it cover all matrix configurations or prove a global shifted heat comparison without an additional reduction to these neighborhoods.
