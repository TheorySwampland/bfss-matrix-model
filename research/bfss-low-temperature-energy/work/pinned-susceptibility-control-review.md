# Pinned susceptibility control review

## Verdict

**PASS.** Lacia independently read the complete [source](pinned-susceptibility-control.md), all 25 numbered equations and every supporting paragraph, and checked the assembled argument against the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The genuine-reference translated pin bound, the finite Gram-source band, the integrated Yukawa estimate, and the common-coefficient summability statement are proved with the stated hypotheses. The prescribed Yukawa coefficient may still be exceptional. The connected Clifford term is correctly presented as a sufficient criterion for further progress.

The source now states that the constants after (8) have upper bounds independent of rank: its displayed \(P_b\) retains the actual rank-dependent IMS energy \(e\). The nonnegative choice of oscillator constant before (14) and the explicit coefficient endpoints before (16) also make the relevant hypotheses clear. No displayed formula requires correction.

The complete [finite Gram-band derivation](../msg/pinned-gram-source-band18.md) and its [independent check](../msg/pinned-gram-source-band-check18.md), the [pin-strength mechanism](../msg/pinned-susceptibility-mechanism18.md), the [pointwise calculation](../msg/pinned-susceptibility-pointwise18.md), and the [integrated calculation](../msg/pinned-susceptibility-integrated18.md) were read. The review below checks the complete assembled source directly.

## Equation audit

| Source equation | Checked conclusion | Result |
| --- | --- | --- |
| (1) | Fine-resolution IMS energy, raw-center moment, finite entropy, and retained actual law | Pass |
| (2) | Positive translated physical pins and the translated lattice constant | Pass |
| (3) | Actual translated-pin mean from the joint \(L^2\) triangle inequality | Pass |
| (4) | Physical heat sum, countable log-sum upper bound, and original-branch lower bound | Pass |
| (5) | Two-strength genuine-reference pin moment, with the factor two | Pass |
| (6) | Within-reference Gram covariance and transported mean Gram matrix | Pass |
| (7) | Center translation and both signs of the label-dependent scalar | Pass |
| (8) | Uniform finite-band pin and covariance bounds | Pass |
| (9) | Source pressure including its scalar curvature and fixed weights | Pass |
| (10) | Common-domain differentiation with a summable compact envelope | Pass |
| (11) | Finite countable Gibbs remainder, either orientation, and factor \(1/2\) | Pass |
| (12) | Adjacent-rank summability of the numerical Gram-source allowances | Pass |
| (13) | Yukawa coercivity and \(F^2\) normalization, including \(|\lambda|>1\) | Pass |
| (14) | Actual-label reference moment and derivative dominators | Pass |
| (15) | Even \(C^2\) weighted pressure, extensive slope, and order-\(N^4\) curvature bound | Pass |
| (16) | Additive Yukawa Bregman identity with the correct orientation | Pass |
| (17) | Sharp triangular-window constant and exceptional-parameter consequence | Pass |
| (18) | Genuine multiplicative deletion and exact corner-normalized weight | Pass |
| (19) | One common almost-everywhere coefficient for the whole countable chain | Pass |
| (20) | Separate first-order heat change and physical-point bounds | Pass |
| (21) | Symmetric connector and indispensable three-point correction | Pass |
| (22) | Selection-and-return optimization retaining first-order scale | Pass |
| (23) | Positive unpinned coefficient-change divergence in the pin bound | Pass |
| (24) | Scalar CAR contraction, disjoint-pair signs, and factor two | Pass |
| (25) | Conditional centering, finite connected term, and sufficient-only criterion | Pass |

## Translated physical pin

The source uses the actual coefficient-one Gaussian law throughout. At \(\epsilon=1/N\), its multiplication identity and raw-center estimate give a joint classical \(L^2\) norm at most \(\sqrt{b_0}\) for \(N(Q-C_J)\). Translating by \(Nz\) proves source (3), including non-positive-semidefinite centers. Neither the centers nor the probabilities are projected, discarded, or reweighted.

Every translated pin is gauge invariant and nonnegative on the original physical Hilbert space. At fixed label, translation changes only lower-degree terms in a positive radial quartic. Thus all positive strengths and all finite translations have the same form domain. Physical \(H\ge0\), form ordering, and the heat trace at \(\beta/2\) give

\[
0\le aW_{j,z}\le H_{j,a,z},\qquad
\langle H_{j,a,z}\rangle_{\Gamma_{j,a,z}}<\infty,\qquad
S(\Gamma_{j,a,z})<\infty .
\tag{1}
\]

In particular the reference pin moment exists before it is used in a variational bound. The strength-\(\kappa\) reference is an admissible finite-energy trial at strength \(\kappa/2\).

The uniform lattice estimate is unchanged by the shift \(Nz\). Its physical Golden–Thompson application uses operators that preserve the full singlet space. There is no interchange between projection and exponentiation of a non-invariant operator. The original trial lower bound and the common heat upper bound make all \(p_jf_{j,a,z}\) absolutely summable. Finite \(H_J\) then justifies the countable log-sum inequality in source (4).

Writing \(\overline W_z=\sum_jp_j\langle W_{j,z}\rangle_j\), the exact signs in the two-strength comparison are

\[
\begin{aligned}
\frac{\beta}{2}\sum_jp_j
\langle\kappa W_{j,z}\rangle_{\Gamma_{j,\kappa,z}}
&\le\sum_jp_j(f_{j,\kappa/2,z}-f_{j,\kappa,z})\\
&\le\ell_{\kappa/2}-(H_J+\delta S_N)
 +\beta(e+\kappa\overline W_z).
\end{aligned}
\tag{2}
\]

Discarding the nonnegative entropy combination and using \(\overline W_z\le B_z\) gives source (5). Both the constant \(2e\) and the term \(2\kappa B_z\) are correct. The different normalized heat laws at the two pin strengths are never substituted for the actual \(p_j\).

For \(q_{A,j,z}=N^2\operatorname{tr}(A(C_j+z))\), pointwise Cauchy–Schwarz gives

\[
(G_A-q_{A,j,z})^2
\le N^2\|A\|_{\mathrm F}^2W_{j,z}.
\tag{3}
\]

The logarithmic mean in Kubo–Mori covariance is at most the arithmetic mean. Its covariance is therefore at most the ordinary variance, which is at most the deviation from the scalar in (3). This proves source (6) with exactly \(N^2P_z\|A\|^2/\kappa\). Centering is within each reference; no covariance of a mixture is used.

For the mean Gram matrix at \(z=0\), insert the same \(C_j\) in the reference and actual averages. Cauchy–Schwarz bounds the two deviations by \(\sqrt{P_0/\kappa}/N\) and \(\sqrt{b_0}/N\). The original multiplication identity identifies the latter actual Gram average with \(\langle Q\rangle_\rho\). Taking the trace costs at most a factor three. Thus the radius difference is \(O(1)\), as claimed.

## Finite Gram-source remainder

Direct expansion verifies source (7):

\[
\kappa N^2\|Q-C_j+hA/(2\kappa)\|^2
 =\kappa N^2\|Q-C_j\|^2+hG_A
 -hN^2\operatorname{tr}(AC_j)
 +\frac{h^2N^2\|A\|^2}{4\kappa}.
\tag{4}
\]

The translated center is \(C_j-hA/(2\kappa)\), and the scalar \(s_j(h)\) has the source's stated signs. During the auxiliary-strength comparison the translation is held fixed at this target-\(\kappa\) value. It is not recomputed using the auxiliary strength.

The scalar cancels from the normalized density but not from the heat logarithm. More explicitly, if \(F_j^{\rm tr}(h)=f_{j,\kappa,z(h)}\) and \(f_j^{\rm src}(h)=\log\operatorname{Tr}e^{-\beta K_j(h)}\), then

\[
(F_j^{\rm tr})''(h)
=\beta^2\operatorname{Cov}_{{\rm KM},\widehat\Gamma_j(h)}(G_A,G_A)
-\frac{\beta N^2\|A\|^2}{2\kappa},
\qquad
(f_j^{\rm src})''(h)
=\beta^2\operatorname{Cov}_{{\rm KM},\widehat\Gamma_j(h)}(G_A,G_A).
\tag{5}
\]

This explicitly checks the scalar-curvature qualification after source (10). Source (9) differentiates the correct linear-source pressure.

The source's countable differentiability argument has a valid explicit dominator. Choose \(b'>b\), put \(E_j=\langle H\rangle_j\), \(V_j^0=\langle W_{j,0}\rangle_j\), and define

\[
\mathcal M_j=
\frac2\beta[\log Z_N^s(\beta/2)]_+
+2E_j+4\kappa V_j^0+\frac{(b')^2\|A\|^2}{\kappa}.
\tag{6}
\]

The positive translated reference obeys, uniformly on \(|h|\le b'/N\),

\[
\begin{aligned}
\langle H_{j,\kappa,z(h)}\rangle_{\widehat\Gamma_j(h)}
&\le\mathcal M_j,\qquad \sum_jp_j\mathcal M_j<\infty,\\
\langle G_A^2\rangle_{\widehat\Gamma_j(h)}
&\le2N^4\|A\|^2\|C_j+z(h)\|^2
 +\frac{2N^2\|A\|^2}{\kappa}\mathcal M_j,\\
\|C_j+z(h)\|^2
&\le2\|C_j\|^2+\frac{(b')^2\|A\|^2}{2\kappa^2N^2}.
\end{aligned}
\tag{7}
\]

For the first line, temperature convexity and the original-branch trial use
\(\langle W_{j,z(h)}\rangle_j\le2V_j^0+(b')^2\|A\|^2/(2\kappa^2)\).
The second line uses the finite pin moment and (3). These inequalities give summable compact envelopes for the absolute first derivative and the nonnegative second derivative. The original trial, positive-pin upper bound, and finite scalar average also dominate the heat logarithms themselves.

At fixed rank and label, the quadratic source is infinitesimally form bounded by the positive quartic pin. Its squared centered insertion is bounded by the pin, so the insertion times the shifted positive heat semigroup has an \(O(t^{-1/2})\) norm bound. The two insertion singularities in the Duhamel integral are integrable, with the smaller-temperature trace controlling the remaining trace factor. The common form domain therefore supports the two fixed-bin derivatives. Equation (7) permits their countable differentiation and continuity. Using a larger band also handles the endpoints of the stated closed band.

Only the translated positive-pin heat sum needs normalization. The linear-source heat logarithms are averaged with the fixed \(p_j\); the unrestricted sum of their exponentials is unnecessary. The source correctly retains this distinction when an unpinned anisotropic mass might lose positivity.

Let \(\delta=h_1-h_0\). Both endpoints lie in the band, and so does their connecting segment. The exact Gibbs identity gives the forward remainder and its integral representation

\[
\sum_jp_jD(\widehat\Gamma_j(h_0)\Vert\widehat\Gamma_j(h_1))
=\delta^2\int_0^1(1-t)\Psi''(h_0+t\delta)\,dt .
\tag{8}
\]

This proves source (11), including its factor \(1/2\), for either sign of \(\delta\). Interchanging the endpoints proves the reverse estimate. Countable cross energies are finite by the same envelopes, and the common-label direct-sum records introduce no label divergence between endpoints.

Since \(|\delta|\le2b/N\), each remainder is \(O(1)\). For adjacent ranks,

\[
\sum_{N\ge3}\frac1{(N-1)^2-1}
=\sum_{N\ge3}\frac1{N(N-2)}
=\frac34.
\tag{9}
\]

Thus source (12) is a genuine summable numerical allowance, with each rank using its own actual law. It does not require a relative-entropy chain identity between different Hilbert spaces and does not sum the separate first-order heat change.

## Yukawa compact and integrated estimate

The CAR estimate gives \(\|F(X)\|^2\le32NdR^2\). Since \(M=Nm^2R^2/2\), the \(F^2\) factor in source (13) is \(64d/m^2\). Young's inequality applied to \(|\lambda|\sqrt{32Nd}\,R\) gives exactly the lower shift \(32L^2d/m^2\). This controls the common form family beyond \(|\lambda|=1\), without assuming supersymmetric positivity there.

The nonnegative oscillator constant in source (14), the original trial energy, and temperature convexity give its stated per-label envelope \(a_j\). In particular \(M/2\le T+V+M/2+U_j\), yielding
\(\langle F^2\rangle_{\Gamma_{j,\lambda}}\le128da_j/m^2\).
The original absolute Yukawa mean, pin mean, and energy mean make \(\sum p_ja_j\) finite. The pin also gives

\[
\sup_{|\lambda|\le L}\sum_jp_j
\langle\|Q\|_{\mathrm F}^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{2\mathcal A_L}{\kappa N^2}
+2\sum_jp_j\|C_j\|_{\mathrm F}^2 .
\tag{10}
\]

Thus all coefficient-dependent reference moments used in the source exist before relative-entropy subtraction. The envelopes justify the fixed-law \(C^2\) pressure in source (15), with slope \(O(d)\) and the proved pointwise curvature \(O(d^2)\). Bosonic inversion preserves each pin and interchanges \(\lambda\) and \(-\lambda\), proving evenness. No derivative of a parameter-dependent label law occurs.

For source (16), \(\log\Gamma_{j,\lambda}-\log\Gamma_{j,\lambda-u}\) has the energy term \(-\beta uF\). Because \(g_N'=-\beta\sum p_j\langle F\rangle\), this gives the displayed positive \(u g_N'(\lambda)\) and the forward kernel \(t-\lambda+u\).

For a fixed curvature point \(t\), its kernel as a function of the starting coefficient is \(u-(\lambda-t)\) on \([t,t+u]\). Its largest integral over a window of length \(r\) is
\(\omega(u,r)=u\min(u,r)-\min(u,r)^2/2\).
This proves source (17), including the sharper short-window constant. A positive interval has slope span at most \(S_Ld\); an interval crossing zero has span at most \(2S_Ld\). The selected-parameter and Markov statements follow directly. The reverse divergence has the reflected triangular kernel and the same integral bound.

At a positive starting coefficient, actual cross-term deletion changes \(\lambda\) to \((1-c)\lambda\). The source correctly uses this multiplicative step. The relevant monotonicity checks, for both directions, are

\[
\begin{aligned}
\partial_u\{g_N(\lambda-u)-g_N(\lambda)+u g_N'(\lambda)\}
&=g_N'(\lambda)-g_N'(\lambda-u)\ge0,\\
\partial_u\{g_N(\lambda)-g_N(\lambda-u)-u g_N'(\lambda-u)\}
&=u g_N''(\lambda-u)\ge0.
\end{aligned}
\tag{11}
\]

For \(\lambda\in[a,b]\), each multiplicative remainder is consequently dominated by the corresponding additive remainder with step \(bc\). This verifies source (18) and the reverse-direction assertion in (19). Its exact normalization is
\(c^2d/d_n=9((N-n)/N)^2d_n/d\); comparable ranks are not assumed.

On any fixed positive compact interval near one, choose one coefficient domain containing every enlarged interval. The constants are then uniform along a countable rank chain. Tonelli on the sum of the nonnegative forward and reverse remainders proves one full-measure set of common coefficients. The integral of each tail is bounded by a fixed constant times the tail of \(\sum c_\ell^2d_{N_\ell}/d_{n_\ell}\). The adjacent-rank weight is \(O(N^{-2})\). This is precisely source (19); the exceptional set need not omit coefficient one.

## Physical-point return

Source (20) is the exact decomposition of \(cg_N'(1)\) into a nonnegative reference remainder and a nonnegative heat change. The integral theorem controls only the remainder after parameter integration. Its pointwise upper bounds follow respectively from the positive slope range and the available \(O(d^2)\) curvature.

The three-point term in source (21) has the correct sign. For example, returning from a selected \(a<1\) and then taking an additive step \(c\) produces the nonnegative term \(c[g_N'(1)-g_N'(a)]\). It cannot be removed by a triangle inequality. The symmetric connector has the stated \(O(d|a-1|)\) and \(O(d^2|a-1|^2)\) upper bounds.

Direct differentiation of the remainder gives the translation identity

\[
R_u(v)-R_u(w)
=u[g_N'(v)-g_N'(w)]
-\int_w^v[g_N'(s)-g_N'(s-u)]\,ds .
\tag{12}
\]

On the positive controlled domain this implies the first line of source (22). Averaging it over \(h\in[0,r]\) adds \(rS_Ld/2\). The bracket in its second line equals \(u\) for \(r\le u\), and equals \((u^2/r+r)/2\ge u\) for \(r\ge u\). Its optimized first-order scale is therefore correct, including the short-window case.

The subsequent dense-good-set pressure paragraph is conditional in exactly the necessary way. Uniform Lipschitz bounds and a future proof of pressure convergence on a dense good set would allow two endpoint comparisons and then a limit in the coefficient distance. The present component theorem supplies neither that pressure convergence nor a complete rank comparison. It is therefore consistent to retain this future possibility while keeping the finite-rank return cost explicit.

For source (23), the upper heat sum uses the unpinned partition function at \(\lambda\), whereas the original-branch trial uses the coefficient-one state. Their additional difference is

\[
\log Z_N(\lambda)-\log Z_N(1)
+\beta(\lambda-1)\langle F\rangle_{\rho_1}
=D(\rho_1\Vert\rho_\lambda)\ge0 .
\tag{13}
\]

The same entropy combination \(H_J+\delta S_N\) is nonnegative. The two-strength step therefore inserts this divergence with coefficient \(2/\beta\), as written. The coefficient compact estimates also apply without a pin, giving its \(O(d|\lambda-1|)\) allowance. Dividing by \(\kappa N^2\) yields only the stated \(O(N^{-2}+|\lambda-1|)\) Gram error. This is a different variation from the narrow linear Gram-source band.

## Connected CAR term and scope

Write \(F=i\sum_{a<b}\mathsf M_{ab}\psi_a\psi_b\), with the source's Clifford normalization. An identical pair squares to \(\mathsf M_{ab}^2/4\), so its scalar contribution is

\[
\frac14\sum_{a<b}\mathsf M_{ab}^2
=\frac18\operatorname{Tr}\mathsf M^{\mathsf T}\mathsf M
=4NR^2 .
\tag{14}
\]

Pairs sharing one index have zero anticommutator. The three disjoint pairings of four ordered indices give the signs \(+,-,+\) inside the Pfaffian combination and the prefactor \(-2\) from the two factors of \(i\). This independently verifies source (24). The identity holds before physical restriction; every term subsequently used is integrable by
\(|\mathcal F_4|\le(32Nd+4N)R^2\) and source (14).

In source (25), the subtraction is \(\sum p_j\langle F\rangle_j^2\), not \((\sum p_j\langle F\rangle_j)^2\). Thus no classical label variance has been inserted. The exact ordinary-variance identity follows from (24), and the logarithmic-mean comparison gives the Kubo–Mori upper bound. Its scalar part is \(O(N^2)\) uniformly on a coefficient compact; at one, source (6) transports it up to an \(O(N)\) error.

An \(O(N^2)\) upper bound on the connected term would therefore suffice for an extensive Yukawa covariance at the coefficient or coefficient interval where that bound holds. It is not a necessary characterization, because ordinary variance may be larger than Kubo–Mori covariance. A finite Yukawa Bregman step would require adequate control along its connecting coefficient interval, not just at one isolated coefficient. The source makes no contrary pointwise or finite-step claim.

The complete proof establishes the finite Gram-source theorem, the integrated Yukawa theorem, and their stated limitations. It retains the prescribed full physical space, every fermion, the raw lattice centers, and the actual label law. It proves no missing full pressure, energy, mass-removal, or low-temperature limit. All 25 source equations and the complete finite/countable accounting pass.
