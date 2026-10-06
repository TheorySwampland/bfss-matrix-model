# Ordered imbalance tree heat review

**Verdict: passed.** Lacia checked all twenty-three numbered equations and the intervening statements of [ordered imbalance tree heat](ordered-imbalance-tree-heat.md) against the completed [imbalance and tree audit](../msg/live-imbalance-review18.md). The independent [scaling and tree check](../msg/live-imbalance-scaling-check18.md) supplies a second verification of the ambient factors, both gap rules, path losses, fast positivity, and scalar sum. Every constant, mass convention, threshold, and representation normalization in the final source agrees with those audits. No correction remains.

The [entry](../ENTRY.md), [problem](../input/problem.md), and continuation instruction were read in the preceding work. The completed [live local comparison](ordered-live-reference-heat.md), [curvature squeeze](ordered-curvature-squeeze.md), and [charged terminal/tree estimate](charged-cluster-tree-budget.md) are accepted dependencies. This final check concerns the new transcription and its application of those results; their settled proofs were not repeated.

## Local repair

Equations (1)–(4) correctly separate the angular Young loss \(\tau\) from the coherent-curvature loss \(\varepsilon\). The relation \(\delta_0^2/\tau=\varepsilon\) gives the kinetic subtraction \(\kappa\varepsilon T_B\). Since \(\varepsilon=\tau/z^2<1/4\), both parameters and the retained child coefficient are admissible.

The complete-child repair is exact, with

\[
c_0=1-(1+\kappa)\varepsilon,
\qquad
(1-\varepsilon)H_{\rm ch}-\kappa\varepsilon T_B
=c_0H_{\rm ch}+\kappa\varepsilon(V_{\rm int}+F_s).
\]

The source correctly retains the quartic and signed Yukawa terms before bounding their negative contribution. Its weaker displayed lower bound \(c_0>1/2\) is valid; the passed derivation actually gives \(c_0>3/4\). No bare-kinetic domination by complete child energy is assumed.

Equations (5)–(7) correctly retain both scalar mass coefficients at one. The full fast rearrangement incurs \(\tau E_B\) and discards only \(\tau T_Y\) and \(\tau V_{\rm lin}\). The four scalar terms in (6) and their simplification give

\[
C_{\rm imb}=8L(a+16b)+16Lk\sqrt g+\frac74L^3,
\qquad
R_{\rm imb}\le C_{\rm imb}\frac{N\sqrt{pq}}{\sqrt r}
+\frac{32pqL^2}{\eta r^2}.
\]

The stronger imbalance-dependent requirement \(\tau<1\) remains an explicit local hypothesis. Complete fast states, slow–fast correlations, external factors, and the physical Dirichlet closure are retained.

## Dressing and mass

Equations (8)–(10) correctly replace the old child coefficient by \(c_0\) throughout the sequential complete dressings. The fermionic scalar term carries \(c_0\theta_F/(1-\theta_F)\), while the bosonic scalar and excitation terms carry \(c_0\theta_F\theta_B/(1-\theta_B)\). No extra \(\theta_B\) multiplies the first error. The curvature defect is kept separately as \(c_{\rm curv}pq/r\).

The bosonic constant is used only on a domain satisfying its proved hypotheses. In the broad-curvature case the value condition is explicitly \(r^2\ge2C_1(a,b)c_{\rm curv}\). The dressed comparison also explicitly requires \(\gamma_B>0\). The physical cross cap is transported by the actual positive squeeze; it is not replaced by an assumed fixed cap on reference coordinates.

For positive inverse temperature and mass, the local heat factor in (10) has the correct complete occupation exponent \(16pq\), representation normalization, and center multiplicity \(256\). Child envelopes retain the original mass \(m\) and are evaluated at inverse temperature \(uc\). This uses the nonnegative child mass surplus, not a hidden change of regulator. The center keeps its complete mass and has frequency \(m\sqrt c\); the transformed fast mass is discarded only when forming the larger heat comparator. No child-singlet substitution occurs.

## Ambient factor

Equations (11)–(12) faithfully use

\[
H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma},
\qquad\gamma=(n/K)^{1/3}.
\]

The canonical gap is \(r/\gamma\), and the physical row/column cap is \(L\gamma^{3/2}/\sqrt r\). The leading scalar allowance therefore has factor \(\gamma^{3/2}/\sqrt r\); quartic/mixed and dressing scalar terms have factor \(\gamma^3/r^2\). The bosonic excitation subtraction has factor \(\gamma^3/r^3\).

The curvature-column size scales quadratically, so both its physical defect \(c_{\rm curv}pq/r\) and the physical condition \(r^2\ge2C_1c_{\rm curv}\) have the stated dilation behavior. Returning to physical variables restores original mass \(m\), inverse temperature \(uc\), inherited coefficient \(K\) in both children, and center frequency \(m\sqrt c\). No rank-dependent mass factor has been lost.

## Tree threshold and path loss

Equations (13)–(18) consistently orient \(p_v\ge q_v\) and use the same ambient rank \(N\) throughout the tree. The three size conditions are exactly those required by the passed audit:

\[
R^{3/2}\ge48L,
\qquad
R^3\ge\frac{12\beta_{\rm sq}\sqrt g}{d_0},
\qquad
R^2\ge2C_1C_{\rm curv}
\quad\text{in the broad-curvature version}.
\]

Together with \(0<d_0\le1/8\), they ensure all local parameters are admissible. The stronger gap \(r_v\ge R\max(1,\gamma_vz_v^2)\) bounds the actual angular losses by (15). The cube-root loss to the larger child is no larger than the actual drop along either child path, so its sum is at most one. This is the precise telescoping comparison behind (16), including paths that repeatedly choose the smaller child.

The product-loss estimate then gives

\[
b_*\beta\le\beta_v\le\beta,
\qquad c_v\ge b_*\ge\frac12.
\]

Equation (18) correctly bounds the full bosonic subtraction after dropping its numerator coefficient, which is at most one. The resulting rates are \(\gamma_{B,v}\ge1/(4\sqrt g)\) and \(\gamma_F=1/2\), with no depth or balance restriction.

## Scalar and heat product

Equations (19)–(20) combine the correct node estimates with \(\sum_vp_vq_v\le N^2/2\). Both complete dressing errors are bounded using the same \(d_v\); their sum supplies
\(3(C_F+8C_{\rm sq})/(2d_0R^2)\). The mixed term uses \(\eta=1/2\), producing \(32L^2/R^2\). Thus the final scalar allowance is exactly

\[
A_R=\frac{C_{\rm imb}}{2\sqrt R}
+\frac{32L^2}{R^2}
+\frac{C_{\rm curv}}{2R}
+\frac{3(C_F+8C_{\rm sq})}{2d_0R^2},
\]

and tends to zero at fixed parameters.

Equation (21) is the established bounded-terminal envelope with its inherited ambient factor retained. The bounds \(b_*\beta\le\beta_\ell\le\beta\), \(\sum_\ell n_\ell=N\), and \(\sum_\ell n_\ell^2\le N^2\) give the stated \(C_{\rm leaf}\). Rank-one terminal envelopes remain one.

The fast factor in (22) uses the correct lower arguments \(b_*\beta R/2\) and \(b_*\beta R/(4\sqrt g)\); its exponent sums to at most \(8N^2\). The center argument is bounded below by \(b_*^{3/2}\beta m\), accounting for both inherited temperature and the factor \(\sqrt{c_v}\). The chosen upper center factor exceeds one, so using at most \(N-1\) centers is valid even when an exact oscillator trace is smaller than one.

These facts give exactly equation (23). Its planar coefficient is independent of mass and tree ranks when the stated geometric and terminal parameters are fixed. The remaining center factor has vanishing logarithm per \(N^2\) at fixed positive mass; no uniform mass-removal conclusion is asserted.

## Physical scope

The minimum-gap statement \(r_v/n_v\le2R\) is correct. It gives a conditional \(O(RN)\) localization allowance only if the actual complete physical gradient hypothesis is supplied. The source expressly requires a new sum bound when gaps are enlarged, so it does not overextend this minimum-gap estimate.

The distinction between the actual local theorem and the global recursive product is maintained. Applying the product to the full physical trace still requires the invariant cover, every complement, compatible retained child products, fixed terminal caps, and controlled label and gradient costs. The axial box, bounded transverse ratio, cross cap, curvature restriction where used, and positive ordered gap remain genuine domain hypotheses. The fixed-gap directional obstruction is explicitly preserved.

No rank limit, mass-removal limit, low-temperature law, or strict negation is inferred from this algebraic tree budget.
