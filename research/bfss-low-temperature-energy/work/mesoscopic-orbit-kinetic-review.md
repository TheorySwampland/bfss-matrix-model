# Mesoscopic orbit kinetic review

The complete equations (1)–(26) of [Mesoscopic orbit kinetic estimate](mesoscopic-orbit-kinetic.md) pass this independent analytic review after correction of the sign in equation (9) and adoption of the actual normalization in each branch. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The geometric assembly was checked against [Fixed spectator tube](fixed-spectator-tube.md), [Fixed spectator reach](fixed-spectator-reach.md), [Spectator volume control](spectator-volume-control.md), and [Spectator horizontal Jacobian](spectator-horizontal-jacobian.md). The common Gaussian and cutoff construction was checked against [Mesoscopic screen cutoff](mesoscopic-screen-cutoff.md).

## Equation audit

| Source equation | Result and independent check |
| --- | --- |
| (1)–(6) | Pass. The cross and spectator orbit spaces are orthogonal, and their complement has the stated real dimension. The common physical precision preserves total oscillator degree. Each actual branch Gram inverse gives the exact output norm in that branch and a uniform bound on its uncut input norm. Pairing sixteen Majoranas into eight complex species gives the full fermion dimension; the adjoint action has zero trace and introduces no scalar charge. |
| (7)–(10) | Pass after the sign correction below. Conjugating normal parallel transport into the fixed block frame gives the complete projected normal drift. The cutoff derivative is one functional composed with the shape operator, so its squared norm has no orbit-dimension factor. |
| (11)–(12) | Pass. Normal angular second quantization is the compression of the full ambient angular generator under the complementary-vacuum embedding. Compression decreases each squared norm. The inverse inertia costs at most \(h^{-1}\), and enlarging the gauge basis adds nonnegative squared norms. In oscillator degree \(\ell\), positive and negative highest-weight masses are each at most \(\ell\); hence the quadratic weight term is at most \(2\ell^2\) and the Weyl term at most \(2(M-1)\ell\). This gives exactly \(2L(L+M-1)/h\). |
| (13)–(18) | Pass. The invariant trace-vacuum embedding retains the complete ambient fermion space. The left and right exterior representations each have \(8M\) flavors, with highest-weight coordinates bounded by their row occupations. The \(U(M)\) row Casimir difference, interlacing expansion, and positive enlargement over spectator rows give the stated constant \(576\). The spectator Casimir and two-term squared-norm inequality give \(288\). The cross and spectator inertia blocks then give the displayed weighted estimate. |
| (19)–(21) | Pass. All three derivative terms concern the same cutoff and the same normalized state in each branch. The fermion term uses its exact branch output normalization; only the uncut polynomial and cutoff-gradient bounds pay \(s_0^{-1}\). Integrating these uniform branch estimates gives (19), with all constants unchanged. Each branch inverse Gram is constant along the selected orbit curve in its moving block representative. The physical coefficient is \(1/(2M)\). The bound \(L\le64q^2\) with \(q^2\le A_0n\) gives the stated mesoscopic estimate. |
| (22)–(26) | Pass with the stated residual-equivariance and form-domain assumptions. The two half-density factors agree with the established base and tube measures. The successive vertical Jacobian, horizontal Jacobian, and base-density bounds give precisely (24). Substitution of the separate corner estimate gives the coefficient in (26), including the favorable factor \(n/M\) when compared with the rank-\(n\) kinetic form. |

## Sign correction

The original equation (9) had the opposite sign. The corrected equation is

\[
\mathcal D_{O_DK}\chi=-d\chi_Y(S_YO_DK).
\]

Indeed, \(P_T[K,Y]=-S_YO_DK\), so \(P_N[K,Y]=[K,Y]+S_YO_DK\). Equation (8), together with \(d\chi_Y([K,Y])=0\), gives the displayed minus sign. Direct differentiation along normal parallel transport, whose ambient velocity is \(-S_YO_DK\), gives the same result. This correction does not change any subsequent squared estimate.

## Assembly check

The state in (4)–(5) uses \(\mathsf G_g=S_g^*\chi^2S_g\) and \(w_g=\mathsf G_g^{-1/2}v\), with a lower bound uniform in the branch label. This gives \(\|u_g\|^2=\|v\|^2\) separately in every branch before averaging. An earlier formulation used the inverse of an averaged Gram operator; although that gives a different valid orbit estimate, it does not identify the state used by the separate corner construction. The revised branch normalization removes that mismatch. The revision of (4)–(5) and the proof of (19) was reread and checked.

Flatten the vertical Jacobian first. Its scalar allowance is \(72\mathcal R\), with no horizontal metric multiplier. Apply the horizontal Jacobian estimate to the section \(f^{-1/2}u\); this multiplies its complete bare horizontal form by

\[
p_{\kappa,\delta}=\frac{1+\delta}{(1-\kappa)^2}
\]

and adds \(288(1+\delta^{-1})(1-\kappa)^{-2}\mathcal R\). The bare horizontal form splits into the corner form and the orbit form. The base density is constant along the orbit direction used in the source. Its corner half-density identity is valid for the metric-compatible connection and adds at most \(5R_{AB}\), inside the same multiplier \(p_{\kappa,\delta}\). This proves the placement of every term in (24); no factor is omitted or counted twice.

The source now states the normalized scalar estimate as \(O((1+\delta+\delta^{-1})\Lambda^{-2})\), which also covers arbitrarily large \(\delta>0\). In the intended range \(0<\delta\le1\), this reduces to \(O((1+\delta^{-1})\Lambda^{-2})\). The condition \(\delta\Lambda^2\to\infty\) therefore controls these scalar terms while \(\delta\downarrow0\).

## Scope

The orbit estimate is proved for every source satisfying the common-precision finite-degree hypothesis and the uniform branch Gram lower bound (4). It permits arbitrary fermion and external correlations. Its complementary-vacuum embeddings are comparison devices; they do not project physical fermions or omit physical normal coordinates.

The full physical kinetic comparison additionally requires residual equivariance of the sections used in (22), the stated Dirichlet approximation and weighted integrability, and the actual corner estimate (25) for this same cutoff and these branch Gram inverses. The note does not prove that corner estimate by controlling the orbit derivative. It also does not establish the interacting potential estimate or a complete recovery theorem. The earlier common-normal construction supplies a compatible route to Gram and vertical estimates, but their application must retain the identical state and parameters.

This is an analytic review of the complete source and its invoked geometric form identities. No numerical experiment or additional asymptotic physical assumption was used.
