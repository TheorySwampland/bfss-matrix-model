# Unitary word normal derivative review

Lacia independently read the entire [source](unitary-word-normal-derivative25.md), including all twenty numbered displays, both unnumbered heat inequalities, and every paragraph. The full [entry](../ENTRY.md) and [problem](../input/problem.md) were already read during this assignment. The finalized [adjoint frame](unitary-word-adjoint-heat23.md) and [charge frame](unitary-word-charge-heat24.md), together with their previously completed reviews, supply the explicitly reused frame, polar, domain, and original-singlet energy inputs. No additional reviewer was spawned. Only this review file was written; no source, canonical file, status, journal, or commit was changed by the reviewer.

**Verdict.** All displayed estimates and both heat consequences pass. The author corrected the prose sign after (16) to \(-d\rho_\lambda(C_{M,\alpha})\), as required by (15), and corrected “norm” to “squared norm” in the tangent definition. Both corrections were verified; no outstanding correction remains. The primary normal derivative estimate, the inverse-inertia Casimir gain, the universal constant \(10^4\), and the fixed-cap \(O(N^{3/2}\sqrt{\log N})\) heat cost are valid. The source correctly retains the word-copy entropy and makes no cap-removal claim.

## Domain and projection

Equations (1)–(3) use the same operator cap and unscaled collective inertia as the preceding frame theorem. Nonempty \(\Omega\) gives \(g<36R^2\), hence \(0<\delta<1\). The choice of \(M,L\) gives \(r^M\le P^{-20}\), and \(P\ge900\) implies the older Choi and polar thresholds. The parameters remain fixed under coordinate differentiation. The selected irreducible inclusion is one constant isometric intertwining copy, with the original Casimir convention.

For (4)–(5), on the weighted real anti-Hermitian letter space,

\[
\mathcal B^*\mathcal B
=\mathbb E(2I-\operatorname{Ad}_u-\operatorname{Ad}_{u^*})
=2(I-\Phi),
\qquad
\mathcal B^*k=\mu-\nu=2\mu.
\]

The inverse on the traceless space therefore gives the orthogonal projection exactly. The two zero means in (6) follow separately from \((I-\Phi)C_\infty=\mu\) and \(\nu=-\mu\); they do not follow merely by equating the two means. Their adjoint versions, used later in the word cancellation, are correct.

The original tangent-to-letter map has squared norm at most \(1/(18R^2)\): each spatial tangent has two letters of probability \(1/36\), and the Duhamel derivative has Hilbert–Schmidt norm at most \(\|H_I\|/R\). Orthogonal projection and letterwise right multiplication preserve this bound. Expressing the projected values in the real orthonormal basis \(it^a\) makes complexification norm preserving. Right multiplication is then a complex Hilbert–Schmidt isometry. Thus the complex operator inequality (7) is justified without a factor two or a rank factor.

The two moment inequalities in (8) are genuine partial-trace bounds. Starting with \(\mathcal D\mathcal D^*\le I/(18R^2)\), tracing out the nineteen-dimensional letter space and one \(N\)-dimensional matrix index gives \(19N/(18R^2)\) times identity. A transpose in the other partial trace does not affect that order bound. In contrast, the scalar Hilbert–Schmidt sum comes from tracing \(\mathcal D^*\mathcal D\) on its \(9d\)-dimensional domain, giving \(d/(2R^2)\). These dimension counts are correct and distinct. The zero identity-letter innovation could improve the first constant, but the stated nineteen-letter bound is valid.

## Word cancellation and normal operator

Equation (9) telescopes exactly with the same pointwise \(C_{\infty,\alpha}\) at each position. No derivative of this field is taken. Its dependence on \(X\) is harmless because the finite word averages are evaluated at fixed \(X\).

For two positions \(i<j\), the product of their contributions to \(FF^*\) contains \(u_jD_{u_j,\alpha}^*\) after the final suffix cancels. Its average is zero. The corresponding product in \(F^*F\) contains \(D_{u_i,\alpha}^*u_i\), also of zero mean. This works for each coordinate before summation. Each diagonal term is a unitary transport of a moment in (8), yielding the two operator bounds in (10). The last line uses the weaker, but valid, Cauchy–Schwarz bound over positions and the scalar moment in (8); its \(h^2\) rather than \(h\) is a conservative allowance.

The normal identity (11) has the correct sign. Since \(\operatorname{ad}_{C_\infty}\) is anti-Hermitian as a Hilbert–Schmidt operator,

\[
\partial B^*=B_F^*-B^*\operatorname{ad}_{C_\infty}.
\]

Both the commutator term and \(B^*\partial S^{-1/2}\) lie in \(\operatorname{Ran}B^*=\operatorname{Ran}W\), so the normal projection kills them. This argument does not require a polar derivative estimate or differentiation of \(C_\infty\).

For (12), conditioning on the untouched half gives a left or right multiplication of \(S_M\). Its leading \(I/N\) term is bounded by \(Ma/N\) using the respective operator moment of (10). Its remainder is bounded by \(Nr^M\) times the summed squared operator norms, and hence by \(Nr^MM^2d/(2R^2)\). These are bounds on the full matrix Hilbert space, not bounds obtained only after tracing it.

The full covariance of \(F_{UV}=F_UV+UF_V\) is bounded by four times one half's allowance. Dropping the normal projection and multiplying by \(\|S^{-1/2}\|^2\le2N\) therefore gives

\[
8N\left[\frac{19M}{18R^2}
+\frac{Nr^MM^2d}{2R^2}\right]
=\frac{38}{9}\frac{NL}{R^2}
+\frac{N^2dL^2}{R^2}r^M.
\]

This verifies every coefficient in (13). The resulting row inequality is an operator inequality and therefore remains valid on arbitrary entangled inputs after tensoring with the full fermion fiber. No positivity assumption on a fermion path weight or a Gibbs conditional measure is used.

## Lie and tensor estimate

The coordinate-block identity \(\mu_I=-f(\operatorname{ad}_{X_I})/18\) in (14) follows by integrating the difference of the two conjugations in the Duhamel formula. The function has the stated continuous value at zero. Since

\[
f(a)^2\le\frac{1-\cos(a/R)}{2R^2},
\qquad
I-\Phi=\frac1{18}\sum_I(1-\cos(\operatorname{ad}_{X_I}/R)),
\]

the covariance bound \(\mu\mu^*\le(I-\Phi)/(36R^2)\) has exactly the displayed constant. Multiplying by the finite geometric sum on both sides gives \((I-\Phi^M)^2(I-\Phi)^{-1}/(36R^2)\). Positivity of the lazy channel and its traceless gap bound this by \(I/(36R^2\delta)\). The corresponding infinite-sum inequality is also valid. Thus the Casimir row estimate improves from \(\delta^{-2}\) to \(\delta^{-1}\), with no commutativity assumption on representation generators.

The older finite boundary-word and polar remainder (15) remains valid at the new even length. Its weaker coefficient estimate follows from (14) because \(\delta<1\), and all of its mixing thresholds hold. The finite \(C_M\) used for the tangential connection and infinite \(C_\infty\) used for the normal projection estimate different components of the same actual derivative; no equality between those coefficient fields is assumed.

In (16), the normal insertions are mutually orthogonal and orthogonal to the full tensor-frame range, by \(W^*\mathcal N_\alpha=0\). Their cost is therefore at most \(s q_{\rm nor}\). On the fixed irreducible copy the Lie contribution is \(-d\rho_\lambda(C_M)\), as the corrected prose now states. Its residual may leave that copy but is controlled in the ambient tensor space. Using twice the squared Lie and residual bounds proves (17), including the coefficient \(C_\lambda/(18R^2\delta)\) and the residual \(2s^2e^2\). Entanglement with the fermion fiber does not change these operator-row bounds.

## Parameter accounting

The sum defining \(P\) is at least nine, so \(P\ge900\). The elementary estimate \(\sin1\ge5/6\) gives \(\delta^{-1}\le52R^2/g\); the factor one hundred in \(P\) then supplies \(\delta^{-1}\le P^4\). Also \(L\le40P^4\log P+2\le P^6\) for \(P\ge900\). With the individual parameters bounded by \(P\), the normal remainder in (18) has exponent \(1+2+2+12+2-20=-1\). The Berry residual satisfies \(e\le2P^{-6}\), hence \(2s^2e^2\le8P^{-10}\). Their sum is less than one.

The word-length estimate follows from \(L\le40\delta^{-1}\log P+2\) and \(g<36R^2\), giving the stated \(1440/\sin^2(1)+72\) coefficient. Substitution into (17) proves (19). Numerically bounding only rational constants,

\[
\frac{38}{9}\left(1440\frac{36}{25}+72\right)=9059.2<9060,
\qquad \frac2{\sin^2(1)}\le\frac{72}{25}<3.
\]

Therefore the universal choice \(C=10^4\) is valid. This simplification controls the derivative cost when cap and gap vary; it does not change the number of word coefficients.

## Physical heat and scope

The source correctly identifies its external-\(V_\lambda\) invariant trace as the physical \(V_\lambda^*\) multiplicity trace, with no representation-dimension factor. The fixed intertwining inclusion introduces no coordinate derivative. Frame covariance gives \(K^s\) ordinary singlet copies, and all scalar and full fermionic multiplication expectations are preserved. At fixed parameters, boundedness of the region and potentials, smoothness of the frame, and (17) justify extension from the compact equivariant core to the invariant \(H_0^1(\Omega)\) form domain. Haar averaging supplies the approximants; no boundary regularity or frame extension is required.

The kinetic coefficient \(1/(2N)\) gives the stated scalar allowance \(a_{\lambda,s}\). The ambient form bound persists with the external factor and Dirichlet restriction. The first unnumbered heat inequality follows in the correct direction from form min–max, with \(\vartheta=\beta/(1+\varepsilon)\), and then Dirichlet monotonicity. Integrating the original-singlet energy bound between \(\vartheta\) and \(\beta\) yields exactly (20). Its denominator retains the original rank, mass, coupling, full fermion fiber, and inverse temperature.

For the second unnumbered heat consequence, fixed \(R,g,B\), degree \(s\le BN\), and Casimir \(C_\lambda\le BN^2\) give \(L=O(\log N)\) and \(Q_{\lambda,s}=O(N^2L)\). The choice \(\varepsilon=\sqrt{L/N}\) yields thermal and shifted derivative costs \(O(N^{3/2}\sqrt L)\); the bare derivative and word-copy terms are \(O(NL)\), which are smaller eventually. The asserted \(O(N^{3/2}\sqrt{\log N})=o(N^2)\) rate follows uniformly on the fixed temperature interval.

The final scope statements are accurate. The full copy term \(sL\log19\) remains in (20), particularly when the cap grows. Neither this improved derivative estimate nor its local heat consequence proves cap removal, Gibbs localization, a small-inertia-complement estimate, or an unrestricted representation mixture bound. This completes the sole full-source review; the source and review are frozen for handoff.
