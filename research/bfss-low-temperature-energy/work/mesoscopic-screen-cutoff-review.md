# Mesoscopic screen cutoff review

The complete [source](mesoscopic-screen-cutoff.md), equations (1)–(25), passes independent review. Its common Gram normalization and vertical kinetic bound hold on an entire finite oscillator occupation band, including superpositions of different occupations and arbitrary external correlations. The full normal construction uses one Gaussian precision, one cutoff, and one Gram matrix. No flavor average is needed.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual carrier was checked against [Adaptive partial screen](radial-screen-control.md), the frame covariance against [Normal screen frame](normal-screen-frame.md), and the normal dimension and physical metric against [Normal cutoff Gram](normal-cutoff-gram.md#full-normal-support-and-scale). This construction does not prove the weighted polynomial-gradient estimate left open in [Native screen energy](native-screen-energy.md).

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | A complex Hilbert–Schmidt isometry is a real Euclidean isometry; its adjoint is a contraction. |
| (2) | Pass | There are \(2d\) real oscillators of mass \(2M\), frequency \(\omega\), and vacuum energy \(\omega/2\) each. The vacuum normalization is correct. |
| (3) | Pass | The finite band permits any carrier isometry and coherent superpositions of occupations. |
| (4) | Pass | The frequency dominates the polynomial factor and both sphere-net entropies with margin \(2n\). |
| (5) | Pass | A uniform vectorwise tail estimate is an operator Gram estimate; its inverse square root gives an exact common isometry. |
| (6) | Pass | The band spectral norm, multiplication form identity, and operator conjugation give precisely the stated coefficient. |
| (7) | Pass | The circular Gaussian variance is at most \(1/(2M\omega)\). |
| (8) | Pass | Two \(1/4\)-nets have total cardinality at most \(9^{2(n+s)}\), and approximation loses a factor two. |
| (9) | Pass | Hypercontractivity applies to a finite sum of Hermite degrees and to Hilbert-valued polynomials. |
| (10) | Pass | Cauchy–Schwarz squares the \(L^4/L^2\) factor and takes the square root of the Gaussian tail. |
| (11) | Pass | The cutoff is Lipschitz with the claimed weak gradient and bad-set support. |
| (12) | Pass | The form identity has a positive cutoff-gradient term with the physical coefficient \(1/(4M)\). |
| (13) | Pass | Cauchy–Schwarz uses only the spectral norm on the full band; no cutoff/occupation commutation is assumed. |
| (14) | Pass | The gradient contribution is bounded by \(9\delta/(4Ma^2)\). |
| (15) | Pass | The actual harmonic bosonic degree is bounded by \(2C_\lambda/n\) and gives that exact oscillator occupation. |
| (16) | Pass | \(8nq+64q^2\le16nq\) under \(9q\le n\); the frequency supplies \(1+q^2/n\). |
| (17) | Pass | \(q^2\le A_0n\) makes the extra factor uniformly bounded by \(1+A_0\). |
| (18) | Pass | Coordinate covariance gives the displayed order of Gram conjugation, including its inverse square root. |
| (19) | Pass | A measurable pointwise isometry gives the exact direct-integral isometry and diagonal marginal preservation. |
| (20) | Pass | The full real kinetic normalization, normal dimension, Gaussian normalization, and cross-coordinate factor all agree. |
| (21) | Pass | The single full-space frequency, cutoff, Gram, and normalized map are consistently defined. |
| (22) | Pass | The real Gaussian tail, Hermitian sphere net, and nine-species union give the factor \(18\) and exponent denominator \(16\). |
| (23) | Pass | The full-band charged tail is at most \(e^{-2n}\), including its \(\sqrt{18}\) prefactor. |
| (24) | Pass | The same band argument with kinetic coefficient \(1/(2M)\) gives the full normal Gram and kinetic bounds. |
| (25) | Pass | \(D/2+64q^2=8nq+68q^2+1/2\le16nq\), including the smallest permitted ranks. |

## Cross Gaussian and Gram

The squared vacuum in source (2) has variance \(1/(4M\omega)\) in each real coordinate, hence second moment \(1/(2M\omega)\) in each complex coordinate. For
\[
\ell_{u,v}(Y)=u^*(VY)v,
\]
the coefficient vector is \(V^*(uv^*)\), of norm at most one. Complex linearity gives circularity. The exact tail of a nondegenerate circular Gaussian is \(\exp(-t^2/\mathbb E|\ell_{u,v}|^2)\), proving (7); the degenerate case satisfies the same bound.

For an arbitrary output matrix, approximate a maximizing pair of unit vectors by the two \(1/4\)-nets. The two errors total at most half the operator norm. A norm above \(a/2\) therefore forces a net functional above \(a/4\). Substitution in (7) and the union bound give (8), with exponent \(-M\omega a^2/8\).

The scalar hypercontractive theorem and its finite-dimensional tensorization were checked directly in [Gross, “Logarithmic Sobolev Inequalities,” Corollaries 4.1–4.2](https://doi.org/10.2307/2373688), using the [available copy of the original paper](https://studylib.net/doc/27852139/gross-1975). At \(t=(\log3)/2\), the Ornstein–Uhlenbeck semigroup contracts \(L^2\) to \(L^4\). Apply it to \(\sum_{\ell\le L_*}e^{\ell t}P_\ell\); orthogonality of Hermite degrees bounds that input norm by \(3^{L_*/2}\|P\|_2\). Positivity gives \(\|T_tF\|_{\mathcal F}\le T_t\|F\|_{\mathcal F}\), proving the Hilbert-valued version. Finite-rank approximation handles an arbitrary external Hilbert factor.

The exponent after Cauchy–Schwarz is
\[
L_*\log3+(n+s)\log9-\frac{M\omega a^2}{16}.
\]
Using \(s\le n\), \(M\ge n\), and source (4), it is at most
\[
L_*\log3+2n\log9
-n\left(\frac{L_*}{n}\log3+2\log9+2\right)
=-2n.
\]
This verifies every factor of two in (10). The estimate is proved for every vector, with the same constant, rather than by summing over a basis. Therefore it proves the operator Gram bound without a carrier-dimension, fermion-dimension, or charge-count penalty.

## Whole-band energy and domain

Expanding the kinetic form of \(\chi\psi\) and integrating the cross term gives
\[
q_{h_\omega}(\chi\psi)
=\operatorname{Re}\langle\chi^2\psi,h_\omega\psi\rangle
+\frac1{4M}\int|\nabla\chi|^2|\psi|^2.
\]
The potential is a multiplication operator and adds no derivative. The source correctly estimates its first term by
\[
\|\chi^2\psi\|\,\|h_\omega\psi\|
\le \omega(d+L_*)\|\psi\|^2.
\]
This requires neither a single occupation nor commutation of \(\chi\) with the occupation operator. Replacing that term by an eigenvalue times \(\|\chi\psi\|^2\) would not be valid on the whole band; the source uses that stronger identity only for a single exact occupation.

The gradient is bounded by \(3/a\) and vanishes almost everywhere below the inner cutoff radius. The uniform tail estimate controls its integral. Conjugating the resulting form inequality by \(G_V^{-1/2}\) uses only \(G_V^{-1}\le(1-\delta)^{-1}1\). In particular, the Gram need not commute with charge projections or occupation. Discarding the positive oscillator potential gives (6).

The domain \(\{\|VY\|_{\rm op}<a\}\) is a bounded convex neighborhood of zero. Indeed, its closure has \(\|Y\|_{\rm HS}\le\sqrt{s}\,a\), and it contains a Hilbert–Schmidt ball. It has Lipschitz boundary. The cutoff is Lipschitz and zero on that boundary; every band vector is a smooth polynomial Gaussian. Their product lies in \(H^1\), has zero trace, and hence belongs to the stated \(H_0^1\) space. The weak product rule or smooth form approximation justifies the identity without differentiating the operator norm at a repeated singular value.

## Actual charge and covariance

The actual clipped carrier has \(L_\lambda\le2C_\lambda/n\). Its disjoint positive and negative flavor supports make the position polynomial harmonic; the Cartan subspace and unchanged fermion factors preserve this statement. Direct computation gives
\[
h_\omega(P\Omega_\omega)
=\Omega_\omega\left[
-\frac{\Delta P}{4M}
+\omega\,Y\cdot\nabla P+\omega dP
\right].
\]
A homogeneous harmonic polynomial of degree \(L_\lambda\) therefore lies in occupation \(L_\lambda\). A common scalar frequency change is unitary and commutes with the retained color and relative phase actions. The orthogonal direct sum of the selected carrier types supplies the single isometry \(J\).

In this application \(E\) consists only of screen bosonic and physical cross-fermion carriers. The original corner-fermion space \(\mathcal F_n\) is an external factor, and the map on it is \(1_{\mathcal F_n}\otimes\mathcal I_A\), or \(1_{\mathcal F_n}\otimes\mathcal I_A^{\rm f}\) for the full normal construction. The Gram acts only on \(E\); mixing screen charge labels does not act on original corner fermions. This explicit factorization justifies preservation of their diagonal marginal and of the corner Yukawa expectation.

For \(L_*=64q^2\), \(q\le n/9\) gives the endpoint bound in (16). Also \((1-e^{-2n})^{-1}\le(1-e^{-2})^{-1}\). These facts control all constants uniformly. The source correctly retains the extra factor \(1+q^2/n\) outside the mesoscopic regime.

For covariance, denote the input coordinate action by \(U(h)\), with \(U(h)J=J\rho_E(h)\). The actual frame covariance and unitary invariance of the output norm imply
\[
\chi_{hA}=U(h)\chi_AU(h)^*.
\]
This gives \(G_{hA}=\rho_E(h)G_A\rho_E(h)^*\), in precisely the order displayed in (18). Positive functional calculus gives the inverse-square-root identity. Scalarity of the Gram on an individual charge type at a nonsymmetric fixed corner is not needed.

Dominated convergence gives continuity of the finite Gram matrices for continuous frames; measurable frames give measurable Grams. Their uniform spectral lower bound gives the corresponding measurability of the inverse square root. Pointwise isometry then proves (19) and preserves every density operator's nonzero spectrum and entropy. At each corner position it also preserves the reduced density matrix of every untouched external factor, including corner fermions. Consequently the diagonal corner marginal and expectations of corner multiplication observables are unchanged. No off-diagonal corner or kinetic conclusion follows from this argument.

## Full normal state

The full normal construction assumes both a positive corner cross gap and a fixed spectator \(B\) with positive adjoint gap on traceless Hermitian \(q\times q\) matrices. The latter condition is vacuous at \(q=1\). These are the regularity assumptions needed for the normal dimension in source (20); a cross gap alone would not justify its spectator contribution \(8(q^2-1)\).

The physical cross metric is twice the complex Hilbert–Schmidt metric. Thus its orthonormal real coordinates contribute \(2\|Y\|_{\rm HS}^2\) to \(|\eta|^2\), and its factor in the full Gaussian is exactly \(\exp(-M\omega_{\rm f}\|Y\|_{\rm HS}^2)\). This verifies compatibility of (20) with the preceding cross normalization. The spectator and relative scalar coordinates have the same physical precision, and the full oscillator has ground energy \(\omega_{\rm f}D/2\).

The full vacuum covariance is \((2M\omega_{\rm f})^{-1}1_D\). A real Hermitian quadratic test \(v^*(\mathscr V_A\eta)_Iv\) has coefficient norm at most \(\|vv^*\|_{\rm HS}=1\), since projection onto the species, traceless subspace, and normal subspace are contractions. Its real Gaussian tail is therefore at most \(2e^{-M\omega_{\rm f}t^2}\).

A \(1/4\)-net of the complex \(M\)-sphere controls a Hermitian operator norm within a factor two. The threshold \(a/2\) consequently gives \(t=a/4\). The net size \(9^{2M}\), real tail factor two, and nine species prove (22). Hypercontractivity and Cauchy–Schwarz give its charged version with prefactor \(\sqrt{18}\). After inserting (21), its logarithm is at most
\[
\frac12\log18
+\left(1-\frac Mn\right)L_*\log3
-M(\log9+4)
\le \frac12\log18-n(\log9+4)
<-2n.
\]
The last strict inequality holds already at \(n=1\). This independently checks (23).

The maximum of the nine operator norms is one-Lipschitz in the full physical Euclidean norm. Hence the cutoff gradient is again at most \(3/a\), but now the physical kinetic coefficient is \(1/(2M)\). The same whole-band Cauchy–Schwarz argument proves (24), including its doubled gradient coefficient. The full cutoff domain is bounded because
\[
|\eta|^2
=\sum_I\|(\mathscr V_A\eta)_I\|_{\rm HS}^2
\le9Ma^2
\]
on its closure. It is a convex neighborhood of zero, so the same zero-trace and \(H_0^1\) reasoning applies.

The dimension satisfies
\[
D/2+64q^2=8nq+68q^2+\frac12.
\]
Since \(9q\le n\) and \(q\ge1\), \(8nq-68q^2\ge4q^2\ge1/2\); hence the expression is at most \(16nq\). Together with the frequency, this proves (25). The construction has every normal coordinate present and does not tensor different cutoff prescriptions after normalization.

Finally, any real skew-adjoint matrix \(B\) satisfies
\[
(B\eta)\cdot\nabla_\eta
e^{-M\omega_{\rm f}|\eta|^2/2}
=-M\omega_{\rm f}(\eta\cdot B\eta)
e^{-M\omega_{\rm f}|\eta|^2/2}=0.
\]
Thus the common-precision vacuum has the stated exact cancellation under normal-coordinate rotation. It gives no bound for the charged polynomial, the moving full cutoff, or the Gram derivative.

## Scope

The source proves compact charged support, a common operator Gram lower bound, an exact controlled isometry, diagonal corner marginal and entropy preservation, and a vertical kinetic bound \(Cnq(1+q^2/n)/a^2\). The \(Cnq/a^2\) scale is uniform when \(q^2/n\) is bounded. It is compatible with the earlier cutoff obstruction, whose permitted high-occupation sequence lies outside this regime.

The source does not assert a determinant-weight Bernstein inequality, a corner derivative bound, a bound on the actual thermal charge distribution, or a complete interacting state with all geometric costs controlled. The orbit connection, tube metric and Jacobian, and complete BFSS energy remain separate. No claim about the prescribed full limits or coefficient has been inferred.
