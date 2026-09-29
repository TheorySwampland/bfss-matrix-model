# Supercharge corrector review

The complete [common supercharge corrector](supercharge-corrector.md), equations (1)–(22), passes independent review with its explicit self-adjoint-square and working-domain assumptions. The least-squares correction, compatibility defect, second-order Schur form, graded effective-charge algebra, and frozen-projection discrepancy all have the stated signs and coefficients. The result does not supply a rank-uniform physical Born–Oppenheimer remainder.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and [Cartesian operator audit](operator-audit.md) were read. The following checks distinguish closed-operator consequences from identities of forms on the working domain.

## Domain and reduced inverse

The source assumes \(H_0\) nonnegative and self-adjoint and \(q_\alpha^2=H_0\) as self-adjoint operator identities. This is sufficient to identify every \(\operatorname{Dom}q_\alpha\) with the \(H_0\) form domain and to obtain spectral commutation. It is stronger than an equality of formal differential expressions on a core whose closure properties have not been specified.

The gap gives bounded operators

\[
R=H_0^{-1}(1-P),
\qquad
q_\alpha R,
\qquad
\|q_\alpha R\|\le g^{-1/2}.
\]

The notation \(Rq_\alpha\) correctly denotes the bounded extension \(q_\alpha R\). For \(v\in\operatorname{Dom}q_\alpha\),

\[
(q_\alpha R)(q_\alpha v)=(1-P)v.
\]

Thus the residual proof requires \(q_\alpha v_\alpha\) to exist but does not require \(v_\alpha\in\operatorname{Dom}H_0\). Also,

\[
(q_\alpha R)^*(q_\alpha R)=R.
\]

The source separately assumes that the minimizing correction lies in the domains of the perturbing charges before asserting its exact residual formula. Its additional second-order charge terms require the corresponding \(s_\alpha\) domain membership. Neither fact follows merely from \(\eta_\ast\in\operatorname{Dom}H_0\), and the source does not claim otherwise.

The Schur and projected-charge products are explicitly forms on the indicated vacuum-sector working domain. This avoids an unproved assertion that \(R\), \(P\), or the perturbing operators preserve every stronger product domain.

## Least-squares correction

Since all squared charge norms equal the \(H_0\) form,

\[
\frac1{16}\sum_\alpha
\|q_\alpha\eta+v_\alpha\|^2
=
\|H_0^{1/2}\eta\|^2
+2\operatorname{Re}\langle\eta,\bar h\rangle
+\frac1{16}\sum_\alpha\|v_\alpha\|^2.
\]

Every \(h_\alpha=q_\alpha v_\alpha\) is orthogonal to the kernel. Completing the square on \((1-P)\mathcal H\) gives the unique minimizer \(-R\bar h\). The gap supplies strict convexity there; no uniformity of the gap in rank is needed.

The bounded inverse identity yields

\[
q_\alpha\eta_\ast+v_\alpha
=
Pv_\alpha+(q_\alpha R)(h_\alpha-\bar h).
\]

Its two terms occupy orthogonal kernel and complement sectors. The identity \((q_\alpha R)^*(q_\alpha R)=R\) therefore gives precisely the two positive terms in source equation (8). Positivity of \(R\) on the complement proves that a common off-vacuum cancellation is possible exactly when all \(h_\alpha\) agree. The remaining kernel residuals are independently required to vanish for complete cancellation.

For the exact two-term charge split, expansion on the stated domains gives source equation (9) without approximation. Orthogonality of \(\psi\) and \(\eta_\ast\) gives the normalization \(1+\varepsilon^2\|\eta_\ast\|^2\). This is an exact normalization, not a rank-uniform smallness statement.

## Second-order Schur form

The averaged sum of squares gives

\[
H_1P\psi=\bar h,
\qquad
\langle\psi,H_2\psi\rangle
=\frac1{16}\sum_\alpha\|r_\alpha\psi\|^2
\]

on the working vacuum domain. The \(q_\alpha s_\alpha+s_\alpha q_\alpha\) terms vanish after compression because \(q_\alpha P=0\). Subtracting the reduced-resolvent form gives

\[
\langle\psi,\mathcal K_2\psi\rangle
=
\frac1{16}\sum_\alpha\|r_\alpha\psi\|^2
-\|R^{1/2}\bar h\|^2,
\]

which is exactly the least-squares minimum. Consequently both the projected-charge energy and compatibility defect are retained, and \(\mathcal K_2\) is nonnegative under the actual sum-of-squares hypothesis.

The diagonal first-order supersymmetry identity implies \(q_\alpha r_\alpha P=H_1P\) for every \(\alpha\). It removes the compatibility defect and gives

\[
\mathcal A=-RH_1P,
\qquad
q_\alpha\mathcal A=-(1-P)r_\alpha P.
\]

The second-order diagonal identity then yields

\[
PH_2P=Pr_\alpha^2P,
\qquad
PH_1RH_1P=Pr_\alpha(1-P)r_\alpha P.
\]

Their difference is the square of the projected first charge, as a form.

The off-diagonal effective algebra also checks. The part eliminated from the first-charge anticommutator is, by the preceding common-correction identity,

\[
\mathcal A^*\{q_\alpha,q_\beta\}\mathcal A
=
2\delta_{\alpha\beta}\,PH_1RH_1P.
\]

Subtract this from the compressed second-order physical identity. The result is exactly source equation (17). The leading anticommutator extends from the common core to the relevant \(H_0\) forms because all leading charge graph norms equal the same form norm.

The literature attribution is accurate: [Lin–Yin, Section 4.1](https://arxiv.org/html/1402.0055v2#S4.SS1) gives the common inverse-charge correction in its anti-Hermitian convention, while [Konechny, Sections 3–4](https://arxiv.org/pdf/hep-th/9805046) computes the leading asymptotic cancellation to the free slow Hamiltonian. These fixed-rank calculations are not a substitute for the uniform physical remainder absent from the source.

## Frozen projection

For a constant real bosonic projection \(\Pi\), the projected kinetic square gives \(T_\Pi\): the spin trace contracts the orthonormal projected coordinate vectors with coefficient \(8/N\), and division by sixteen gives \(1/(2N)\). The multiplication square of \(W_\alpha\) remains the complete scalar quartic \(V\); restricting the derivative directions does not change that square.

In the mixed square, the first-order differential coefficient is

\[
\sum_\alpha\{G_{\alpha,e_j},W_\alpha\}=0,
\]

by the trace of one gamma matrix against an antisymmetric two-gamma matrix. Commuting the momentum through \(W_\alpha\) leaves

\[
-\frac{i}{16\sqrt N}
\sum_{\alpha,\mu,\nu}
G_{\alpha,\mu}\Pi_{\mu\nu}\partial_\nu W_\alpha.
\]

This verifies both the sign and normalization in source equation (21). Differentiating the vanishing anticommutator makes the summed product anti-Hermitian before multiplication by \(-i\), so the resulting operator is Hermitian.

The same calculation at \(\Pi=1\) is the full Yukawa term. Subtraction proves equation (22), including its Clifford-valued discrepancy. Ambient differentiation must precede restriction, as the source states.

At a commuting background, differentiating the vanishing commutator along an actual commuting-manifold tangent gives zero. A fixed-orbit tangent is such a tangent. Thus the discrepancy vanishes at the background for both projections stated in the source and is linear in the normal variable. This does not remove the discrepancy away from the background or include the physical orbital derivatives.

The final scope is correct. An isometric coordinate pullback preserves the physical algebra on its smooth equivariant core, but does not supply a valid graded fast/slow expansion or its analytic remainder estimates. The source retains internal slow variables, the projected slow-charge energy, physical geometry, normalization, and the scalar regulator as separate requirements. No mathematical correction remains necessary.
