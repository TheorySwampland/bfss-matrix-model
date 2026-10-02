# Native screen inverse moment review

This independently reviews all eighteen numbered equations, the boundary argument, and the scope of [Native screen inverse moment](native-screen-inverse-moment.md). The complete [entry](../ENTRY.md), [Native screen energy](native-screen-energy.md), and its [review](native-screen-energy-review.md) were read before the calculation.

**Verdict: pass.** The source proves the full ambient Fisher inequality for an even determinant density restricted to an arbitrary central complex linear section. It consequently proves the inverse-moment bound needed for the uncharged native vacuum, without any right-invariance assumption on the section. This review does not establish a charged operator-Gram estimate or a complete physical recovery map.

## Setup

Equations (1)–(2) use real Lebesgue measure on a complex subspace of complex dimension \(d\), hence real dimension \(2d\). Its intersection with the open matrix operator-norm ball contains a neighborhood of zero and is bounded. The normalization integral is therefore finite and strictly positive. The condition \(p>\max\{s,2\}\) supplies both the eventual positive absorption coefficient \(p-s\) and the convenient \(C^2\) boundary extension.

The distinction between the full ambient gradient and its restriction to \(W\) is maintained throughout. In particular neither (12) nor (14) replaces the unprojected score by the section score.

## Marginal argument

For (7)–(8), the Schur complement of the upper identity block is \(1_s-Z^*Z\), so the displayed block matrix is positive definite exactly on the operator-norm ball and has determinant \(g\). The second derivative of minus the log determinant of a positive definite Hermitian matrix in an affine Hermitian direction \(B\) is
\[
\operatorname{Tr}(H^{-1}BH^{-1}B)
=\operatorname{Tr}\!\left[(H^{-1/2}BH^{-1/2})^2\right]\ge0.
\]
This proves the required real convexity. The support is convex, so extension by zero preserves log-concavity; global sign reversal preserves \(g\).

The external marginal theorem was independently checked against Theorem 6 on printed page 342 of [Prékopa's original 1973 paper](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf). It applies after identifying the real ambient space with \(W\oplus W^\perp\), integrating over the entire convex factor \(W\). Thus the marginal in (9) is log-concave. The substitution \(Z\mapsto -Z\) proves that it is even. Midpoint log-concavity then gives \(h(0)\ge\sqrt{h(y)h(-y)}=h(y)\), including when either side is zero.

The regularity claim does not require a smooth boundary stratum. On the bounded closure of the ball, the determinant polynomial and its first two derivatives are bounded. Since \(g\) vanishes on the boundary, its interior values satisfy \(0\le g(Z)\le C\,\operatorname{dist}(Z,\partial\mathcal D)\). The value, first derivative, and second derivative of \(g^p\) therefore vanish toward the boundary at least as fast as positive powers with exponents \(p\), \(p-1\), and \(p-2\), respectively. Their zero extensions form a \(C^2\) function on the full ambient space. This justifies taking two derivatives under the integral in (9).

For every fixed real ambient vector \(v=v_W+v_\perp\), translation of the integration variable by \(tv_W\) proves (10) exactly. Because \(h\) has a maximum at zero, the second derivative there is nonpositive. Formula (11) follows by differentiating \(e^{-pu}\) twice in that fixed ambient direction.

Both terms in (11) are individually integrable after restriction to \(W\). The inverse matrices can be expressed by polynomial adjugates divided by \(g\); multiplication by \(g^p\) leaves bounded polynomial expressions times \(g^{p-1}\) or \(g^{p-2}\). Thus no cancellation of divergent quantities is used.

Dividing the integrated form of (11) by \(p h(0)\) gives
\[
p\,\mathbb E_W(D_vu)^2\le\mathbb E_WD_v^2u
\]
for every real ambient \(v\). This is precisely the matrix inequality (12). If \(v\in W\), the right side of (10) is constant, proving the stated equality in tangential directions. Taking the trace over an ambient real orthonormal basis proves (13), including the previously uncontrolled transverse components.

## Resolvent calculation

The Wirtinger derivative in (14) is correct:
\[
\partial_{\bar z_{ia}}u=(ZR)_{ia}.
\]
For a real scalar function of complex variables, the real squared gradient is four times the squared norm of this Wirtinger derivative. Since \(Z^*Z=1_s-R^{-1}\), this gives
\[
|\nabla u|^2
=4\operatorname{Tr}(RZ^*ZR)
=4\operatorname{Tr}(R^2-R).
\]

Direct differentiation of \(ZR\), followed by the sum over all \(n s\) complex entries, gives
\[
\frac14\Delta u
=n\operatorname{Tr}R+
\operatorname{Tr}(Z^*ZR)\operatorname{Tr}R
=(n-s)\operatorname{Tr}R+(\operatorname{Tr}R)^2.
\]
Replacing \(\operatorname{Tr}R\) by \(s+T\) yields (15), with its coefficients \(ns\), \(n+s\), and one. This is the full ambient Laplacian.

The radial direction belongs to every linear section. Differentiating \(u(tZ)\) at \(t=1\) gives \(2T\), while the radial divergence on \(W\) is \(2d\). The compactly supported \(C^1\) density therefore gives \(p\,\mathbb E_WT=d\), proving (16) without a boundary contribution.

All eigenvalues \(t_a\) of \(R-1_s\) are nonnegative. Their squared sum is exactly \(U-T\), so the finite-dimensional Cauchy–Schwarz inequality gives \(T^2\le s(U-T)\). This verifies (17) and its useful subtraction of \(sT\).

Using (14)–(17) in the ambient Fisher trace inequality gives
\[
p\,\mathbb E_WU
\le ns+(n+s)\frac d p+\mathbb E_WT^2
\le ns+n\frac d p+s\,\mathbb E_WU.
\]
Absorption is valid because \(p>s\), yielding exactly (3). There is no presumed inverse-moment bound anywhere in this deduction.

## Constant and scale

For \(s=9q\), \(d=8nq\), and \(p=18q\),
\[
\frac{ns+nd/p}{p-s}
=\frac{9nq+4n^2/9}{9q}
=n+\frac{4n^2}{81q}.
\]
The hypothesis \(9q\le n\) implies \(n\le9n^2/(81q)\); hence (5) has the stated coefficient \(13/81\). Equations (4)–(5) therefore pass with all factors retained.

The coordinate change \(Z=a\widetilde Z\) preserves the dimensionless resolvent distribution on the linear section. Its normalization acquires the factor \(a^{2d}\), which cancels in expectation. A real gradient acquires the factor \(a^{-1}\), proving (6) and its \(4/a^2\) prefactor.

## Scope

The result uses only central linearity, the complex dimension in the Euler identity, and the ambient determinant density. It requires neither a lower bound on the scalar normalization nor a color or flavor action preserving the individual section.

The actual cross normal space has complex dimension \(8nq\) inside \(M_{n,9q}(\mathbb C)\), so the pointwise application claimed in the source is valid. Derivatives of a moving normalized state require an additional geometric derivative estimate and the derivative of its normalization; those do not follow merely by naming the present inverse moment.

Multiplication by a charged polynomial changes the density and generally destroys the log-concavity used in the marginal argument. The source therefore correctly leaves the charged polynomial-gradient estimate and charged operator-Gram derivatives open. Its exclusions concerning orbit connection, Jacobian, entropy, full energy, and the prescribed thermal limits are justified.
