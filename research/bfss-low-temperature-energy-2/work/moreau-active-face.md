# Moreau active face

The normalized Moreau field has an exact variance budget for its active nearest points. At almost every differentiability point, every active-face direction is a saturated Hessian eigenvector. For commuting active points, these facts give a pointwise commutator bound with a dimension-independent constant and a positive covariance-weighted normal-image bound. The resulting quartic estimate retains its explicit factor of \(N\); it is not an estimate of the normalized Gibbs expectation uniform in rank. These results do not yet give the unweighted normal-image estimate needed for the full horizontal-contact argument.

The [entry](../ENTRY.md) was read in full. The continuous commuting construction is [regularized commuting probe](regularized-commuting-probe.md); the normal-image and projection-defect quantities occur in [gauge horizontal contact](gauge-horizontal-contact.md). The variance and saturation arguments below also apply to a closed quantized commuting set. No frozen prior note is changed.

## Closed-set variance

Let \(S\) be any nonempty closed subset of a finite-dimensional Euclidean space, and define

\[
\Phi_S(Z)
=\sup_{D\in S}\left\{Z\cdot D-\frac12|D|^2\right\}
=\frac12\left[|Z|^2-\operatorname{dist}(Z,S)^2\right].
\tag{1}
\]

Fix \(\lambda>0\), and use its Moreau envelope, proximal point, and normalized gradient:

\[
\begin{aligned}
Z&=\operatorname*{argmin}_Y
\left\{\Phi_S(Y)+\frac{|X-Y|^2}{2\lambda}\right\},\\
q&=\nabla(\Phi_S)_\lambda(X)=\frac{X-Z}{\lambda},\\
B&=(1+\lambda)q,\qquad
r=X-B=Z-q.
\end{aligned}
\tag{2}
\]

The active set \(\mathcal A_Z\) consists of nearest points in \(S\) to \(Z\). It is nonempty and compact. The subgradient condition says

\[
q\in\operatorname{conv}\mathcal A_Z.
\tag{3}
\]

Choose any probability representation \(q=\mathbb E D\), supported on \(\mathcal A_Z\), and set

\[
w=D-q,\qquad
\Sigma=\mathbb E(w\otimes w),\qquad
\nu=\operatorname{Tr}\Sigma=\mathbb E|D-q|^2.
\tag{4}
\]

A finite representation is always available. All active points have the same distance from \(Z\), so

\[
\boxed{
\operatorname{dist}(Z,S)^2=|r|^2+\nu.
}
\tag{5}
\]

Let \(D_0\) be a nearest point in \(S\) to \(X/(1+\lambda)\), and write

\[
\delta=q-D_0,\qquad
d=\operatorname{dist}\!\left(X,(1+\lambda)S\right).
\tag{6}
\]

Comparison with \(D_0\) in the nearest-point problem at \(Z\) gives

\[
|r|^2+\nu
\le|Z-D_0|^2
=|r+\delta|^2.
\tag{7}
\]

Since \(X-(1+\lambda)D_0=r+(1+\lambda)\delta\), equation (7) proves the stronger budget

\[
\boxed{
|r|^2+(1+\lambda)\nu
+\lambda(1+\lambda)|\delta|^2
\le d^2.
}
\tag{8}
\]

In particular,

\[
|r|\le d,\qquad
\nu\le\frac{d^2}{1+\lambda},
\qquad
\operatorname{dist}(Z,S)\le d,
\qquad
|D-q|\le2d\quad(D\in\mathcal A_Z).
\tag{9}
\]

The final bound follows by inserting \(Z\) between \(D\) and \(q\). These statements require neither homogeneity nor a regular active branch. They therefore apply to closed lattice-constrained commuting sets, with the scaled target set \((1+\lambda)S\) retained as in (6).

For the original commuting cone \(S=\mathcal M\), scaling leaves the set unchanged, so \(d=\operatorname{dist}(X,\mathcal M)\). Cone stationarity supplies \(|D|^2=Z\cdot D=2\Phi_{\mathcal M}(Z)\) for every active \(D\). Consequently there is also the exact identity

\[
\boxed{
|X|^2-X\cdot B
=|r|^2+(1+\lambda)\nu
\le d^2.
}
\tag{10}
\]

Thus both the residual and the active variance are controlled by the actual nearest-commuting error.

## Saturated derivative

The normalized gradient \(B\) is globally Lipschitz. At almost every point, its symmetric derivative \(H=DB\) exists and satisfies

\[
0\le H\le LI,
\qquad
L=\frac{1+\lambda}{\lambda}.
\tag{11}
\]

At such a point,

\[
J:=DZ=I-\frac{\lambda}{1+\lambda}H.
\tag{12}
\]

The Moreau value identity is

\[
(\Phi_S)_\lambda(X)
=\Phi_S(Z(X))+\frac{\lambda}{2}|q(X)|^2.
\tag{13}
\]

Its rightmost term is differentiable wherever \(B\) is differentiable. Hence the composed scalar \(\Phi_S(Z(X))\) is differentiable there, with gradient \(Jq\). On the other hand, the convex directional derivative and differentiability of \(Z(X)\) give

\[
\left.\frac{d}{dt}\right|_{t=0+}
\Phi_S(Z(X+tv))
=\max_{D\in\mathcal A_Z}D\cdot Jv
=q\cdot Jv.
\tag{14}
\]

Applying this identity to both \(v\) and \(-v\) shows that \((D-q)\cdot Jv=0\) for every active \(D\) and every \(v\). Since \(J\) is symmetric,

\[
\boxed{
J(D-q)=0,\qquad
H(D-q)=L(D-q)
\quad(D\in\mathcal A_Z).
}
\tag{15}
\]

Let \(\mathcal F_Z=\operatorname{span}\{D-q:D\in\mathcal A_Z\}\), and let \(P_{\mathcal F}\) be its orthogonal projection. Equation (15) implies

\[
HP_{\mathcal F}=P_{\mathcal F}H=LP_{\mathcal F}.
\tag{16}
\]

In particular,

\[
(H-H^2)_+P_{\mathcal F}=0,
\qquad
(H-H^2)P_{\mathcal F}
=-\frac{1+\lambda}{\lambda^2}P_{\mathcal F}.
\tag{17}
\]

For any nonnegative weight matrix \(Q\), the active-face part of the signed trace is therefore exactly

\[
\operatorname{Tr}\!\left[QP_{\mathcal F}(H-H^2)\right]
=-\frac{1+\lambda}{\lambda^2}
\operatorname{Tr}(QP_{\mathcal F})\le0.
\tag{18}
\]

This transfers to arbitrary closed \(S\), because the proof uses only the active slopes and Moreau differentiability. It is not a rank bound for the full derivative \(H\).

## Commuting mixture

Now assume \(S\) consists of commuting Hermitian tuples. Write

\[
\mathcal B(Y)_{ij}=[Y_i,Y_j]/i,\qquad
(\ell_YU)_{ij}=([Y_i,U_j]+[U_i,Y_j])/i,
\qquad i<j.
\tag{19}
\]

Since \(\mathcal B(D)=0\) for every active \(D=q+w\), quadratic expansion and \(\mathbb E w=0\) give

\[
\boxed{
\mathcal B(q)=-\mathbb E\mathcal B(w),
\qquad
\ell_qw=\mathbb E\mathcal B(w)-\mathcal B(w).
}
\tag{20}
\]

The elementary bound \(\|[U,V]\|_{\rm HS}\le2|U||V|\) implies

\[
\|\mathcal B(Y)\|\le\sqrt2\,|Y|^2.
\tag{21}
\]

Equations (8), (20), and \(B=(1+\lambda)q\) therefore yield a global quartic estimate:

\[
\boxed{
\|\mathcal B(B)\|
\le\sqrt2(1+\lambda)d^2,
\qquad
V(B)\le N(1+\lambda)^2d^4.
}
\tag{22}
\]

Here \(V(Y)=N\|\mathcal B(Y)\|^2/2\). No minimum gap, active-set cardinality, or rank restriction enters. In normalized variables \(e=d^2/(2N)\), the estimate reads \(V(B)/N^2\le4(1+\lambda)^2N e^2\); it does not by itself provide an expectation bound uniform in rank.

The second identity in (20) gives a more precise positive normal-image statement:

\[
\boxed{
\ell_q\Sigma\ell_q^*
=\operatorname{Cov}\bigl(\mathcal B(w)\bigr),
\qquad
\|\ell_q\Sigma^{1/2}\|_{\rm HS}^2
=\mathbb E\left\|
\mathcal B(w)-\mathbb E\mathcal B(w)
\right\|^2.
}
\tag{23}
\]

Using \(|w|\le2d\), followed by (8), gives

\[
\boxed{
\|\ell_q\Sigma^{1/2}\|_{\rm HS}^2
\le2\mathbb E|w|^4
\le8d^2\nu
\le\frac8{1+\lambda}d^4.
}
\tag{24}
\]

This estimate controls the active covariance itself, without dividing by any covariance eigenvalue.

## Remaining normal image

Let \(\mathcal K=\operatorname{ran}\Sigma\subseteq\mathcal F_Z\). The exact relation

\[
\ell_q\Sigma
=-\mathbb E\!\left[\mathcal B(w)\otimes w\right]
\tag{25}
\]

implies

\[
\ell_qP_{\mathcal K}
=-\mathbb E\!\left[\mathcal B(w)\otimes w\right]\Sigma^\dagger.
\tag{26}
\]

The pseudoinverse in (26) identifies the missing conditioning step; no uniform bound for it is asserted. A representation whose mean lies on the relative boundary of the active convex hull need not have \(\mathcal K=\mathcal F_Z\), so the distinction between these two subspaces is retained.

Saturation also gives an exact alternative charge to the opposite projection-defect sign:

\[
\boxed{
\|\ell_XHP_{\mathcal F}\|_{\rm HS}^2
=L^2\|\ell_XP_{\mathcal F}\|_{\rm HS}^2
\le(1+\lambda)
\operatorname{Tr}\!\left[
\ell_X^*\ell_X(H^2-H)_+
\right].
}
\tag{27}
\]

Indeed \((H^2-H)_+\ge L(L-1)P_{\mathcal F}\) and \(L/(L-1)=1+\lambda\).

On an open regular branch with a unique active nearest point, \(B\) is commuting valued. Differentiating \(\mathcal B(B)=0\) gives \(\ell_BH=0\). Since \(\ell_X=\ell_B+\ell_r\) and \(\|\ell_r\|_{\rm HS}^2=16N|r|^2\),

\[
\boxed{
\|\ell_XH\|_{\rm HS}^2
\le16NL^2|r|^2
\le16NL^2d^2
\quad\text{on such a branch}.
}
\tag{28}
\]

The desired extension is the same type of bound at general transition points. A concrete missing subproblem is a rank-uniform estimate for \(\|\ell_XP_{\mathcal F}\|_{\rm HS}^2\) by \(C_\lambda Nd^2\), without an inverse active-covariance eigenvalue. Equation (24) controls a covariance-weighted version; it does not prove that projector estimate. Controlling the remaining derivative on \(\mathcal F_Z^\perp\) would also be needed for a full global estimate of \(\ell_XH\).

## Exact rank-two example

For the original continuous commuting cone at \(SU(2)\), identify a tuple with its real \(9\times3\) coefficient matrix in the orthonormal Pauli basis. At

\[
X=\operatorname{diag}(s_1,s_2,0),
\qquad
s_1>(1+\lambda)s_2>0,
\tag{29}
\]

embedded into the first three rows, the [explicit Moreau formula](su2-moreau-potential.md) gives \(B=\operatorname{diag}(s_1,0,0)\). On the two-dimensional space spanned by the entries \((1,2)\) and \((2,1)\), the Hessian is

\[
\frac1{s_1^2-s_2^2}
\begin{pmatrix}
s_1^2&s_1s_2\\
s_1s_2&s_1^2
\end{pmatrix},
\tag{30}
\]

with eigenvalues

\[
h_+=\frac{s_1}{s_1-s_2}>1,
\qquad
h_-=\frac{s_1}{s_1+s_2}<1.
\tag{31}
\]

Every other Hessian eigenvalue is zero or one. Consequently

\[
\boxed{
\operatorname{Tr}(H-H^2)_+
=\frac{s_1s_2}{(s_1+s_2)^2},
\qquad
\|\ell_XH\|_{\rm HS}^2=18s_2^2=9N\,d^2.
}
\tag{32}
\]

The first formula with \(s_1=1\), \(s_2=\varepsilon\) is of order \(\varepsilon\), while \(d^2/|X|^2\) is of order \(\varepsilon^2\). Therefore a scale-invariant quadratic-distance bound for the positive projection defect is false even on a unique regular branch. The normal-image estimate itself holds in this example.

In fact the normal-image estimate holds globally almost everywhere at \(N=2\), with \(C_\lambda=16L^2[(1+\lambda)^2+1]\) in \(\|\ell_XH\|_{\rm HS}^2\le C_\lambda Nd^2\). The one-active region is covered by (28). In every other region of the explicit formula, the ordered singular values obey \(s_1<(1+\lambda)s_2\), so \(|X|^2\le[(1+\lambda)^2+1](s_2^2+s_3^2)\); the general bound \(\|\ell_XH\|_{\rm HS}^2\le16NL^2|X|^2\) then suffices.

The signed soft horizontal defect behaves better. The gauge vector in the block (30) is proportional to \((-s_1,s_2)\), whose quadratic form against \(H-H^2\) is zero. The remaining gauge directions have Hessian eigenvalues zero or one. Thus for every soft inertia scale \(a>0\), with \(Q_a=I-A_X(\mathcal I_X+a)^{-1}A_X^*\),

\[
\boxed{
\operatorname{Tr}\!\left[Q_a(H-H^2)\right]
=-\frac{4s_1^2s_2^2}{(s_1^2-s_2^2)^2}
\le0.
}
\tag{33}
\]

This example supports retaining the signed weighted defect rather than replacing it by its positive part.

## Gaussian change

Let \(H_\sigma(X)=\mathbb E H(X+Z)\), with \(\operatorname{Cov}(Z)=\sigma^2I/2\). There is an exact matrix identity

\[
\boxed{
H_\sigma-H_\sigma^2
=\mathbb E(H-H^2)
+\mathbb E(H-H_\sigma)^2.
}
\tag{34}
\]

The arguments on the right are \(X+Z\), except for the fixed mean \(H_\sigma(X)\). In particular,

\[
\operatorname{Tr}(H_\sigma-H_\sigma^2)_+
\le\mathbb E\operatorname{Tr}(H-H^2)_+
+\mathbb E\|H-H_\sigma\|_{\rm HS}^2.
\tag{35}
\]

For any fixed nonnegative matrix \(Q(X)\), the signed version is

\[
\operatorname{Tr}\!\left[Q(H_\sigma-H_\sigma^2)\right]
=\mathbb E\operatorname{Tr}\!\left[Q(H-H^2)\right]
+\mathbb E\|(H-H_\sigma)Q^{1/2}\|_{\rm HS}^2.
\tag{36}
\]

Thus smoothing adds a positive covariance term even when an unsmoothed signed defect is favorable. The weight \(Q(X)\) in (36) is fixed at \(X\); it has not been replaced by \(Q(X+Z)\).

If a global unsmoothed estimate \(\|\ell_YH(Y)\|_{\rm HS}^2\le C_\lambda N\operatorname{dist}(Y,\mathcal M)^2\) is proved, its Gaussian transfer follows directly from \(\ell_X=\ell_{X+Z}-\ell_Z\), Jensen, and (11):

\[
\boxed{
\|\ell_XH_\sigma(X)\|_{\rm HS}^2
\le2C_\lambda N d(X,\mathcal M)^2
+(C_\lambda+16L^2)ND\sigma^2,
\qquad D=9(N^2-1).
}
\tag{37}
\]

Here \(\mathbb E d(X+Z,\mathcal M)^2\le d(X,\mathcal M)^2+D\sigma^2/2\) follows by testing a fixed nearest point to \(X\). Equation (37) is conditional on the unsmoothed global normal-image bound; equations (8), (15), (22)–(27), and (34)–(36) are unconditional.
