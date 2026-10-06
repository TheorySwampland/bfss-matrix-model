# Exact quartic tilt review

The complete [exact quartic tilt derivation](exact-quartic-tilt18.md), including all thirty numbered equations, passes independent review. No mathematical correction is required. The source proves an absolute actual-law weighted, source-inclusive log-heat difference of order \(O(1)\), an exact-family pin moment of order \(O(\sqrt N)\), and a complete exact-block record of order \(O(\sqrt N)\) while retaining the positive tangent-pin label law. The optional finite exact-source comparison also passes.

The final reviewed source has 414 lines and SHA-256 `1372a6341686652318adf94d531de9c1b1a547c11710e69271bba31f98e50559`. Its sole change from the initially reviewed version, SHA-256 `218481bf84738b9a6f1559a808d70ffc5c5a1220923a46d85f3f09004bfe0d22`, is the final review-status paragraph recording the completed reviews. That paragraph was read, and restoring its original text reproduces the initial hash exactly, verifying that all preceding mathematics is unchanged. The [entry](../ENTRY.md), [problem](../input/problem.md), and complete [label Gram source task](label-gram-source-task18.md), including the exact-tilt caution, were read in full. The relevant actual-instrument and physical-domain inputs were checked against the [joint pinned comparison](../work/joint-pinned-rank-comparison.md) and [weak Gram response](weak-gram-joint-response18.md). This review accepts their established physical positivity, moment, entropy, and separated-excess estimates as inputs; it independently checks every new inference in the exact-tilt source. A separate reviewer also read the complete source and independently checked equations (26)–(30), with the same passing verdict.

## Equation check

| Source equation | Independent check |
| --- | --- |
| (1) | The strengths, observed centers, Frobenius lattice normalization, and two positive pin terms agree with the unchanged instrument. In particular the Gram coordinates are orthonormal in the 45-dimensional symmetric-matrix space. |
| (2) | The pointer constants, actual work bound, finite entropy averages, and sign \(H(p)+\delta S\ge0\) are the appropriate established inputs. Preservation is asserted only for integrable scalar multiplication observables here. |
| (3) | The separated excess is positive on the full physical form space and includes both complete excess terms. The Gram cost is \(16\kappa_0C_4\sqrt N\), and the Yukawa coefficient is \(C_Y=16\cdot213888/9\). The positive families have the stated common quartic form domain. |
| (4) | The eigenvalues of \(\mathsf L\) are \(8\) and \(-1\), giving \(\lVert\mathsf L\rVert=8\) and \(\lvert w(C)\rvert\le4\lVert C\rVert^2\). The center estimate is \(2C_4+2J/N^2\le2C_4+225/4\), and multiplication by \(64\) gives \(M_L\). |
| (5) | The rank threshold gives \(4b/(\kappa_0\sqrt N)\le1/4\) and \(8b/(\kappa_0\sqrt N)\le1/2\), including equality at the endpoint. The finite prefix is explicitly excluded. |
| (6) | Both square completions and the scalar sign pass. The tangent scalar is exactly \(hNw(C_j)-h^2\lVert\mathsf LC_j\rVert^2/(4g)\). The difference of exact and affine source Hamiltonians is exactly \(R_j=hNw(Q-C_j)\). |
| (7) | Since the least singular value of the one common map \(M_h\) is at least \(3/4\), the weaker factor \(1/2\) follows. The target point \(M_h^{-1}q\) may be arbitrary; no arbitrary independent translation of lattice sites is used. |
| (8) | Squaring (7) replaces \(g\) by \(g/4\), producing the factor \(2\) in the Gram Gaussian sum. Joint spectral calculus applies to the original commuting pins; physical Golden–Thompson bounds their heat sum. Positive form ordering removes the complete scaled excess. The logarithmic coefficient is \(45/4\). |
| (9) | The cross term is \(hN\langle\mathsf LC_j,Q-C_j\rangle\). Cauchy–Schwarz under the actual joint law bounds its absolute average by \(b\sqrt{JM_L}\). The squared shift has mean at most \(b^2M_L\sqrt N/(4\kappa_0)\). All constants agree. |
| (10) | The half-strength Gibbs comparison yields the factors \(2/(\beta\eta)\), \(2/\eta\), and \(2\). This is a moment proved in the selected positive family itself. |
| (11) | All three variational/log-sum inequalities have the correct direction. The entropy contribution after averaging is \(-H(p)-\delta S\le0\); no positive label-entropy loss remains. |
| (12) | For \(\eta\in[1/2,3/2]\), one has \(1/\eta\le2\) and \(\ell_{\eta/2,N}\le\ell_{1/4,N}\). The resulting common moment bound is valid and \(O(\sqrt N)\). |
| (13) | Only the positive tangent-pin total heat defines the label law. Its total mass is finite and strictly positive by (8). The original actual law \(p\) is unchanged. |
| (14) | Direct expansion of the classical and block relative entropies gives exactly the complete record identity and the stated upper bound. The record includes the selected full excess once. |
| (15) | Both norm-square estimates are correct. In particular \(r=2\varepsilon\), \(d_j=2\varepsilon D_j\), and \(\overline d\le2\lvert h\rvert^3M_L/\kappa_0^2\). The latter constant uses \(g^2N=\kappa_0^2\). |
| (16) | The form sandwich follows directly from (15). Relative form bound \(r\le1/2<1\) proves closedness and semiboundedness of the exact form on the same domain. The lower bound also gives finite exact heat traces. |
| (17) | The scalar shifts and all heat-order signs are correct. The two variational slope bounds use the Gibbs state at the lower strength of the respective interval, as required. |
| (18) | Monotonicity of the positive-family pin moment makes the \(1-r\) moment dominate both one-sided errors. Averaging the absolute difference gives \(\beta(r\mathcal P_N^\diamond+\overline d)\), before passing to the signed pressure difference. |
| (19) | The displayed uniform constant dominates every term of (12): \(4\ell_{1/4,N}/\beta\) contributes \((4L_{1/4}+45)\sqrt N/\beta_-\). Multiplication by \(r\le8b/(\kappa_0\sqrt N)\) gives the asserted uniform heat allowance. |
| (20) | With \(\theta=(1-r)/2\), subtracting \(\theta P\) from the lower bound leaves exactly \(H+\theta P-d_j\). The subtracted form is still closed. |
| (21) | The exact Gibbs state used as a trial for \(L-\theta P\) proves the first inequality. The positive lower form bound for this new heat and the actual branch trial for \(L\) prove the second. |
| (22) | The absolute actual remainder is at most \(4\lvert h\rvert N\,J/N^2=450\lvert h\rvert/N\). This is stronger than averaging the reference comparison bound and uses only the original pointer estimate. |
| (23) | The averaged entropy cancellation is the same as in (11). Since \(\theta\ge1/4\), both the factor \(4\) and the use of \(\ell_{1/4,N}\) are valid. This is a fresh exact-family moment, not a transferred tangent moment. |
| (24) | The fixed tangent law cancels in the difference of the two records. The remaining terms are \(+\beta\overline R\) and \(+\Psi_{\mathrm e}-\Psi_{\mathrm a}\), with the signs shown. Every term is finite before subtraction. |
| (25) | The forward block divergence is \(\beta\langle R\rangle_{\mathrm a}+\Psi_{\mathrm e}-\Psi_{\mathrm a}\); the reverse has both signs reversed and the exact expectation. Equations (15), (18), and (23) give the two stated bounds separately. |
| (26) | Subtracting \(P/4\) leaves at least \(H+P/4-d_j^*\) throughout the larger band. Expanding the resulting actual trial gives exactly the six terms and coefficients in \(M_\xi\). Its average is finite. |
| (27) | The two norm-square bounds give \(16(M_\xi+D_j^*)/(gN)+8N\lVert C_j\rVert^2\). This is an absolute insertion-expectation bound uniform on the larger band and summable under \(p\) at each fixed rank. |
| (28) | Expanding around \(C_j(h)\) gives exactly the drift \(-h\mu_L/(2g)\). Weighted Cauchy–Schwarz gives \(\sqrt{M_L\mathcal E_N^\diamond/g}\), and the original-to-translated pin comparison gives \(8(\mathcal E_N^\diamond+\overline D_b)/(gN)\). No division by \(h\) is needed. |
| (29) | The Gibbs Bregman orientation is correct. Integrating the drift gives the positive coefficient \(\beta(\Delta h)^2\mu_L/(4g)\). Bounding each endpoint error separately gives precisely the two factors \(2\). Reversing the segment yields the same upper estimate. |
| (30) | Subtracting the finite actual-state Gibbs identities and preserving \(w(Q)\) gives the exact actual quartic term. The two endpoint block divergences are individually nonnegative and bounded by their own full records, so the absolute difference is bounded by the larger endpoint budget. |

## Form and finiteness check

Write \(A_\xi(h)=H+P_\xi(h)\) and \(L_\xi(h)=A_\xi(h)+R_j(h)\). The source establishes

\[
|\langle R_j(h)\rangle_v|
\le r\langle P_\xi(h)\rangle_v+d_j\|v\|^2
\le r\langle A_\xi(h)\rangle_v+d_j\|v\|^2,
\qquad r\le\tfrac12.
\]

The perturbation therefore has relative form bound strictly below one. This is enough for the exact closed form on the same physical domain, and no commutation of the separated excess with the remainder is required. To form \(L_\xi-\theta P_\xi\), one can use \(P_\xi\le(L_\xi+d_j)/(1-r)\); the subtraction has relative bound \(\theta/(1-r)=1/2\). Thus the heat in (21) is a genuine closed-form heat trace, not just a formal expression.

At each occupied label, the lower comparison with a positive pinned Hamiltonian gives finite exact heat at both \(\beta\) and \(\beta/2\). Since \(L_\xi+d_j\ge0\), this implies finite exact Gibbs energy and hence finite exact pin expectation before that state is used as a variational trial. This removes a possible circularity from (21).

The countable logarithms are also finite before subtraction. Positive-pin form ordering supplies \(F_\xi(\eta)\le\log Z\). The actual trial supplies an integrable lower bound, because the averaged actual energy and translated pin mean are finite. The full source scalar is absolutely summable:

\[
\sum_\xi p_\xi|s_j(h)|
\le4|h|N\sum_\xi p_\xi\|C_j\|^2
+\frac{h^2}{4g}\sum_\xi p_\xi\|\mathsf LC_j\|^2<\infty.
\]

Equation (18) then establishes absolute summability of the exact source logarithms. The exact-state record follows from finite actual energy, finite actual entropy, and these finite logarithms. No cancellation of two undefined infinite quantities is used.

The label-dependent scalar \(d_j\) is averaged as a scalar only. In particular the proof does not infer finiteness of \(\sum_\xi e^{\beta d_j}Z_{\xi,1-r}\), does not normalize the unrestricted source-inclusive exact heat sum, and does not exponentiate the second-center-moment estimate. Both source signs are covered with the same positive tangent law.

## Derivative check

For the optional finite-source argument, use \(b'>b\) and \(N\ge N_{b'}\), exactly as the source specifies. At each fixed label the exact source family is affine,

\[
K_{\xi,\mathrm e}(h)=H+U_\xi(0)+V^\diamond+hT,
\qquad T=Nw(Q).
\]

The estimate

\[
|T|\le\frac{8}{gN}U_{G,j}(0)+8N\|C_j\|^2I
\]

makes its insertion form bounded on the common positive quartic domain. The local exact lower comparisons keep the affine family semibounded and give a heat trace at a smaller inverse temperature throughout a neighborhood of every \(h\in[-b,b]\). These are the hypotheses for fixed-label Gibbs first differentiation of an affine closed-form family; its logarithmic derivative is \(-\beta\langle T\rangle_{\Gamma_{\xi,\mathrm e}(h)}\). The derivative is continuous locally. No assertion of a uniform rank or label bound for a second derivative is needed.

For countably many labels, set

\[
B_\xi=\frac{16}{gN}(M_\xi+D_j^*)+8N\|C_j\|^2.
\]

Equation (27) gives \(|f_\xi'(h)|\le\beta B_\xi\) with \(\sum p_\xi B_\xi<\infty\) uniformly on the larger band. The pressure is already absolutely finite at one point by (18). Uniform convergence of the weighted derivative series therefore proves that the weighted pressure is \(C^1\) on \([-b,b]\), with derivative equal to the weighted individual derivatives. Integration over the segment and the pointwise Gibbs relative-entropy identity are then legitimate. The same dominator also makes the weighted insertion at the initial endpoint finite, so the Bregman expression is finite before its terms are combined.

Every term in \(M_\xi\) is an actual branch energy, an actual pin/excess expectation, a fixed scalar, or a quadratic function of the center. The estimate for \(e(h)\) uses

\[
\sum_\xi p_\xi\|\mathsf LC_j\|
\sqrt{\langle P_\xi(h)\rangle_{\Gamma_{\xi,\mathrm e}(h)}}
\le
\sqrt{\left(\sum_\xi p_\xi\|\mathsf LC_j\|^2\right)
\left(\sum_\xi p_\xi\langle P_\xi(h)\rangle_{\Gamma_{\xi,\mathrm e}(h)}\right)}.
\]

It does not estimate a product of center and pin moments label by label and then require its mean. This is the decisive reason that no fourth label moment enters either the finite-source bound or the derivative justification.

The enlarged threshold supports equations (26)–(29). The endpoint actual-pressure identity (30) itself requires only the original threshold \(N\ge N_b\), because it follows by finite endpoint subtraction without differentiation.

## Scope check

The complete separated physical form is retained at coefficient one in every selected reference; the temporary positive strength scaling is only used to prove its own moment. The argument neither factorizes that reference nor replaces its mixed Yukawa remainder or full physical support. All occupied labels and the original actual branch law remain.

For fixed deletion, the heat replacement cost divides to \(O_k(N^{-2})\), and the complete-record and finite-source costs divide to \(O_k(N^{-3/2})\). These are summable auxiliary allowances. The exact actual-pressure formula still contains \(-\beta\Delta h\,N\langle w(Q)\rangle_\rho\), and the physical commutator interaction and remaining modular/rank terms remain open. The source correctly does not promote these comparisons to a full pressure limit, energy limit, regulator-removal theorem, or low-temperature coefficient.

Only this new review file was written. The source, old file, status, journal, and commit were not changed by this review.
