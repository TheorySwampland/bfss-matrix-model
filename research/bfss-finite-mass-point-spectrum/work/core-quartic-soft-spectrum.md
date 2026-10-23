# Classical quartic free energy from a soft adjoint spectrum

The harmonic regulator can be removed under a uniform logarithmic small-eigenvalue condition on an explicit, actual eight-matrix marginal. A positive lower bound on the adjoint spectrum is not required. The spectral-tail condition can hold even when the associated bound on the classical second moment diverges as the regulator vanishes.

This batch-79 derivation starts from the normalization in [the coherent regulator calculation](core-quartic-coherent-regulator.md) and targets the unresolved classical constant in [the joint Gibbs bound](core-child-quartic-gibbs.md). The condition below is sufficient and has not been proved for the actual marginal. The unit entry was read in full; no other unit, forum, or `AGENTS2.md` was accessed.

## Conditional Gaussian

Let $k\ge2$, $d=k^2-1$, and use trace-orthonormal Cartesian measure on nine traceless Hermitian matrices. Put

$$
V_0(x)=\sum_{i<j}\|[x_i,x_j]\|_{\rm HS}^2,
\qquad V(x)=\frac dkV_0(x),
\qquad r^2=\sum_i\|x_i\|_{\rm HS}^2.
\tag{1}
$$

For $\varepsilon>0$ define

$$
A_k(\varepsilon)=
\left(\frac d{4\pi}\right)^{9d/2}
\int e^{-dV(x)-8d\varepsilon r^2}\,dx,
\qquad \mathbb E_{k,\varepsilon}=\text{expectation under this normalized density}.
\tag{2}
$$

The constant $A_k(0)$ is exactly the unregulated $A_k$ in the Gibbs note. Write $z=(x_1,\ldots,x_8)$ and $R_8(z)=\sum_{i=1}^8\|x_i\|^2$. On the real Hilbert space $\operatorname{Herm}_0(k)$ define the nonnegative operator $L_z$ by

$$
\langle u,L_zu\rangle
=\sum_{i=1}^8\|[x_i,u]\|^2,
\qquad \Lambda_z=\frac dkL_z.
\tag{3}
$$

This definition avoids any sign convention for the adjoint generator. If $V_8=(d/k)\sum_{1\le i<j\le8}\|[x_i,x_j]\|^2$, then

$$
dV(x)+8d\varepsilon r^2
=dV_8(z)+8d\varepsilon R_8(z)
+d\langle x_9,(\Lambda_z+8\varepsilon I)x_9\rangle.
\tag{4}
$$

Thus the conditional law of $x_9$ given $z$ is a centered Gaussian with covariance

$$
\operatorname{Cov}(x_9\mid z)
=\frac1{2d}(\Lambda_z+8\varepsilon I)^{-1}.
\tag{5}
$$

Its exact marginal for $z$ is

$$
d\pi_{k,\varepsilon}(z)
=\frac{e^{-dV_8(z)-8d\varepsilon R_8(z)}
\det(\Lambda_z+8\varepsilon I)^{-1/2}}{J_k(\varepsilon)}\,dz,
\qquad
A_k(\varepsilon)=2^{-d}\left(\frac d{4\pi}\right)^{4d}J_k(\varepsilon).
\tag{6}
$$

All determinants in this note are over the $d$-dimensional real color space. The factor $2^{-d}$ follows by performing the $d$-dimensional Gaussian integral in (4).

For almost every $z$, $\Lambda_z$ is positive definite. Its kernel is the common traceless Hermitian commutant of the eight matrices. To see that its determinant is not the zero polynomial, take $x_1$ diagonal with distinct entries and take $x_2$ with every off-diagonal entry nonzero. A matrix commuting with both is scalar, hence zero in $\operatorname{Herm}_0(k)$. The exceptional zero set therefore has Lebesgue measure zero. This observation does not bound how much mass lies near that zero set.

The marginal (6) includes the inverse square-root determinant. It is not the ordinary eight-matrix Gibbs measure, an independent Gaussian ensemble, or a measure with an unweighted common-centralizer exclusion.

## Actual spectral measure

Define the averaged probability measure on $[0,\infty)$ by

$$
\nu_{k,\varepsilon}(B)
=\mathbb E_{\pi_{k,\varepsilon}}
\left[\frac1d\operatorname{Tr}\mathbf1_B(\Lambda_z)\right],
\qquad
I_k(\varepsilon)=\int_0^\infty\frac{d\nu_{k,\varepsilon}(\lambda)}{\lambda+8\varepsilon}.
\tag{7}
$$

Spatial rotation symmetry, (5), and differentiation of (2) give the exact identities

$$
\boxed{\quad
\mathbb E_{k,\varepsilon}r^2=\frac92I_k(\varepsilon),
\qquad
-\frac1d\frac{d}{d\varepsilon}\log A_k(\varepsilon)
=36I_k(\varepsilon).
\quad}
\tag{8}
$$

For any $\varepsilon_0>0$, monotone convergence as $\varepsilon\downarrow0$ gives

$$
\boxed{\quad
\frac1d\log\frac{A_k(0)}{A_k(\varepsilon_0)}
=36\int_0^{\varepsilon_0}I_k(\varepsilon)\,d\varepsilon.
\quad}
\tag{9}
$$

This equality holds in the extended sense even before unregulated finiteness is invoked. At each fixed rank, finiteness of $A_k(0)$ is supplied by the accepted Yang–Mills integral convergence theorem. Formula (9) does not by itself make its right side uniform in rank.

The measure in (7) depends on $\varepsilon$. Consequently the right side of (9) cannot be replaced by a logarithmic moment under one fixed regulator-free or regulator-positive law without a further comparison of the actual marginals.

## A uniform logarithmic criterion

Fix $\varepsilon_0>0$ and suppose there is a nonnegative function $F$ on $(0,1]$ such that

$$
\nu_{k,\varepsilon}([0,s])\le F(s)
\quad(k\ge2,\ 0<\varepsilon\le\varepsilon_0,\ 0<s\le1),
\qquad
\mathcal D_F:=\int_0^1\frac{F(s)}s\,ds<\infty.
\tag{10}
$$

Then

$$
\boxed{\quad
\sup_{k\ge2}\frac{\log A_k(0)}d
\le-\frac92\log(32\varepsilon_0)
+36\varepsilon_0+\frac92\mathcal D_F.
\quad}
\tag{11}
$$

To prove this, let $F_{k,\varepsilon}(s)=\nu_{k,\varepsilon}([0,s])$. Tonelli's theorem gives the distribution-function identity

$$
I_k(\varepsilon)
=\int_0^\infty\frac{F_{k,\varepsilon}(s)}{(s+8\varepsilon)^2}\,ds
\le\frac1{1+8\varepsilon}
+\int_0^1\frac{F(s)}{(s+8\varepsilon)^2}\,ds.
\tag{12}
$$

Integrating the last display over the regulator yields

$$
\begin{aligned}
\int_0^{\varepsilon_0}I_k(\varepsilon)\,d\varepsilon
&\le\varepsilon_0+
\frac18\int_0^1F(s)
\left(\frac1s-\frac1{s+8\varepsilon_0}\right)ds\\
&\le\varepsilon_0+\frac18\mathcal D_F.
\end{aligned}
\tag{13}
$$

Discarding the nonnegative quartic term in (2) gives $A_k(\varepsilon_0)\le(32\varepsilon_0)^{-9d/2}$. Equations (9) and (13) prove (11). In particular, the choice $\varepsilon_0=1/32$ gives the simple bound

$$
\boxed{\qquad
A_k(0)\le\exp\left[d\left(\frac98+\frac92\mathcal D_F\right)\right].
\qquad}
\tag{14}
$$

Any uniform power estimate $F(s)=Cs^\alpha$ with $\alpha>0$ is sufficient: $\mathcal D_F=C/\alpha$. A logarithmic estimate $F(s)=C[\log(e/s)]^{-1-\delta}$ with $\delta>0$ is sufficient as well, with $\mathcal D_F=C/\delta$. These conditions allow arbitrarily small positive eigenvalues and need no spectral gap.

For comparison, the power premise with $0<\alpha<1$ gives $I_k(\varepsilon)=O(1+\varepsilon^{\alpha-1})$, and $\alpha=1$ gives $O(1+|\log\varepsilon|)$. Both allow the classical second moment in (8) to diverge in a rank-uniform estimate as the regulator vanishes, while its regulator integral remains bounded. Thus the new criterion is strictly weaker than imposing a uniform bounded second moment through this same spectral-tail method. No implication in the reverse direction is asserted for arbitrary actual marginals.

## Virial and trace check

At positive regulator all polynomial integrations by parts are justified by the Gaussian factor. Homogeneity of the action gives

$$
9=4\mathbb E_{k,\varepsilon}V
+16\varepsilon\mathbb E_{k,\varepsilon}r^2.
\tag{15}
$$

The trace-normalized adjoint Casimir identity is $\operatorname{Tr}L_z=2kR_8(z)$. Hence

$$
\int\lambda\,d\nu_{k,\varepsilon}(\lambda)
=2\mathbb E R_8
=\frac{16}{9}\mathbb E r^2
=8I_k(\varepsilon).
\tag{16}
$$

Equations (15) and (8) reproduce the elementary upper estimate $I_k(\varepsilon)\le(8\varepsilon)^{-1}$. It is not integrable at zero. Jensen or Cauchy–Schwarz applied to (7) and (16) instead gives only a lower estimate:

$$
I_k(\varepsilon)\bigl(8I_k(\varepsilon)+8\varepsilon\bigr)\ge1,
\qquad
\mathbb E r^2\ge\frac94\left(\sqrt{\varepsilon^2+\frac12}-\varepsilon\right).
\tag{17}
$$

Thus these first-moment identities do not establish (10). They fix the normalization and expose the missing small-eigenvalue information.

## Scope of the remaining estimate

The sufficient premise (10) is a normalized eigenvalue-count estimate under the determinant-tilted marginal (6), uniform both in rank and in the regulator interval. A high-probability lower bound for a fixed independent Gaussian adjoint Laplacian would not prove it. Neither does the fact that the common centralizer is almost surely trivial.

The primary paper [Li–Su, arXiv:2510.06704v1](https://arxiv.org/html/2510.06704v1), Section 2.1, replaces double-trace expectations by products in the large-rank loop equations. Its analytic length-four and length-six constraints in Sections 3.3.1–3.3.2 give lower radius bounds; the upper allowed regions at higher cutoff are numerical large-rank bounds. These statements do not supply the finite-rank, regulator-uniform condition (10). This distinction is the only use of that source here.

If (10) is proved, (11) closes the classical free-energy constant in the existing quartic Gibbs estimate with an explicit order-$d$ remainder. It does not remove the surviving positive coefficient of $\log L$ or bound the full returned environment and fallback entropy. No massive-window point-spectrum exclusion follows from this conditional reduction alone.
