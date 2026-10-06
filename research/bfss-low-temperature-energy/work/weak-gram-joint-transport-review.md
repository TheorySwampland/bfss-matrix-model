# Weak Gram joint transport review

The complete [promoted source](weak-gram-joint-transport.md), all twenty-two equations, and all supporting prose pass this review. The primary choice \(g_N=\kappa_0/\sqrt N\) gives summable \(O_k(N^{-3/2})\) allowances for the full separated physical record, finite source steps in either reference family, and canonical corner replacement on the source band. The canonical allowance at zero source is \(O_k(N^{-2})\). The proof removes the need for an additional single-trace moment for these reference costs; it does not prove that moment or control the remaining leading rank comparison.

The [entry](../ENTRY.md), [problem](../input/problem.md), and [weak-strength task](../msg/weak-gram-joint-transport-task18.md) were read. This review includes a complete independent read of the actual promoted source, the preceding [assembly](../msg/weak-gram-joint-response18.md), the seven-equation [direct source calculation](../msg/weak-gram-source-root18.md), and the sixteen-equation [canonical accounting](../msg/weak-gram-canonical18.md). The complete thirty-four-equation message derivation of the [uniform Yukawa bound](uniform-yukawa-corner-variance.md) was read, and its promoted all-rank interface (28)–(34) was checked directly. The source also records the completed independent reviews of its source and separation companions. No mathematical correction to the promoted source is required.

## Equation audit

The numbers in this table refer to the source.

| Equation | Verification | Result |
| --- | --- | --- |
| (1) | The reference strength varies with rank; the actual instrument, probabilities, states, and full physical Hilbert space do not. The range includes \(\delta=1/2\). | Pass |
| (2) | Substituting \(d\le N^2\), the radius bound, and the kinetic bound into the joint work formula gives the displayed \(w_0,w_1\). | Pass |
| (3) | The centers use the target strengths and remain fixed under auxiliary scaling by \(\eta\). The original scalar Gram pin commutes with the Yukawa pin. | Pass |
| (4) | The forty-five Gram coordinates contribute \(45\delta\log N/2\); the uniform constant uses \(\beta_-\). | Pass |
| (5) | The two actual mean-bias bounds give the linear source terms. The explicit Gram completion term is \(b_G^2N^\delta/(4\kappa_0)\). | Pass |
| (6) | The half-strength trial keeps its exact factor two and uses \(H(p)+\delta S\ge0\). Every term is bounded by the displayed \(C_P\sqrt N\), also at the endpoint. | Pass |
| (7) | The scalar variance gives \(32g_N(n-n^{-1})C_4/(1+x)\), bounded by \(16\kappa_0C_4N^{1-\delta}\). The new uniform Yukawa bound gives \(C_Y\kappa_FC_R\) on the actual ensemble. | Pass |
| (8) | Each finite positive \(g_N\) gives the same Hamiltonian form domain. Uniform coercivity in \(N\) is unnecessary. Ambient squares precede physical restriction. | Pass |
| (9) | Each family has its own genuine positive-pin heat law. Actual energy and entropy bounds make the complete countable record finite before subtraction. | Pass |
| (10) | Replacing the reference preserves the complete total heat ratio. The old-label variant has a different, explicitly retained per-label heat ratio. | Pass |
| (11) | The constants \(C_I,C_S\) follow from the displayed finite bounds and \(\sqrt N\le N^{1-\delta}\). The separated budget already includes its input cost. | Pass |
| (12) | The binwise scalar belongs to the linear-source heat, while only positive-pin heat defines the normalized label law. The fixed-label source record uses \(p\). | Pass |
| (13) | Temperature convexity and the actual trial give coefficient two on the unshifted separation expectation and coefficient four on the original pin expectation. The larger band supplies an integrable dominator. | Pass |
| (14) | Half-strength comparison is applied within the chosen family. Min–max bounds its auxiliary heat by the original positive-pin lattice sum. Its moment is \(P_{b,N}+2B^\diamond\). | Pass |
| (15) | Weighted pin-square control bounds the centered first moment. The translated-center difference is positive and integrates to \(+\beta N^2A_\Delta/4\). The exact source heat identity remains. | Pass |
| (16) | Substitution gives \(N^{1/4+\delta/2}+N^\delta\) for the original family and \(\sqrt N+N^\delta\) for the separated family. The reverse segment has the same bound. | Pass |
| (17) | Subtracting actual-state Gibbs identities gives the displayed negative linear heat term. Nonnegativity of each endpoint divergence gives a maximum endpoint bound, without adding both budgets. | Pass |
| (18) | Natural dilation gives strengths \(g_N/c_G,\kappa_F/c_G\) and Yukawa center \(c_G\sqrt x\,c_r(u)\). No undilated coefficient is substituted as a normalized center. | Pass |
| (19) | Haar cancellation gives factors \(1-\alpha\) and \(1-a\) on the full separation costs. The Gram simplification \(k\alpha/x\) proves the explicit zero-source and band bounds. | Pass |
| (20) | The charged heat and both relative entropies change together. Charged multiplicity ratios cancel, leaving the nonpositive singlet heat ratio with the correct sign. | Pass |
| (21) | The exact target/inherited ratio is \(c_Gx^{-\delta}\). The log-integral proof gives its eventual ordering, with all matching heat terms retained. | Pass |
| (22) | The bounds \(n/N\ge2/(k+2)\) and \(d_n\ge3n^2/4\) give the all-rank normalization, including the finite prefix. | Pass |

## Explicit strength and physical domain

There is no substitution of a rank-varying strength into an unspecified fixed-strength constant. The source displays the lattice logarithm, actual pin mean, reference pin moment, and separation cost. The central estimates are
\[
\begin{gathered}
\ell_{\eta,N}\le L_\eta+\frac{45\delta}{2}\log N,\qquad
U_{b,N}=A_0N^{-\delta}+B_b+C_bN^\delta,\\
B_G\le16\kappa_0C_4N^{1-\delta},\qquad
B_F\le C_Y\kappa_FC_R,\qquad
P_{b,N}\le C_P\sqrt N .
\end{gathered}
\tag{1}
\]
All constants on the right are explicitly given in the source in terms of the fixed parameters and established moments. The endpoint inequalities \(\log N\le\sqrt N\) and \(N^\delta\le\sqrt N\) include \(\delta=1/2\).

The new Yukawa input is an ambient bound on the full centered variance. Its all-rank flag proof retains both orders of the cross terms, which vanish by conditional martingale centering, and uses the telescoping ratio \((r+1)^2/[3r(r-2)]\le16/9\). Physical invariance then identifies the fixed-corner expectation with the twirl, while the actual channel preserves the radius mean. No equality of input and output Yukawa variances is needed.

At every finite rank and fixed label, the positive Gram coefficient controls \(R^4\) up to a finite scalar, and the separated Gram terms have the converse quartic upper bound. The ambient estimates \(F^2\le32NdR^2I\) and \(F_A^2\le32nd_nR^2I\), together with \(H\ge Nm^2R^2/2\) on the full singlet space, control every Yukawa square. Hence the original and separated Hamiltonian forms are closed on
\[
\mathcal D_N=\mathcal Q_{\rm phys}(H)\cap\mathcal Q(R^4),\qquad
0<\widehat Z_\xi^{\rm sep}(z)\le\widehat Z_\xi^{\rm pin}(z)\le Z .
\tag{2}
\]
Compact embedding and min–max give the heat ordering, also at a smaller inverse temperature, and therefore faithful Gibbs states with finite energy. The constants defining equivalent form norms may depend on the finite ranks. No uniform positive lower bound on \(g_N\), monotonicity of the operator exponential, projected ambient Gibbs formula, or factorized heat operator is used.

The actual branch trial gives \(-\beta\langle H+U_\xi(z)+V^\diamond\rangle_{\sigma_\xi}\le\log\widehat Z_\xi^\diamond(z)\le\log Z\). Its actual mean is finite by (1), the unchanged work estimate, and the input energy. Thus the heat logs are absolutely summable under \(p\). The existing actual label, full, cut, and charge entropy means make all classical and quantum terms in source (9) finite. This establishes both versions of the exact record before taking their differences.

## Moment and countable source

For the selected family, set \(A_\xi^\diamond(z)=H+U_\xi(z)+V^\diamond\) in this paragraph. Temperature convexity and the actual branch trial bound its reference energy by
\[
\begin{aligned}
\langle A_\xi^\diamond(z)\rangle_{\Gamma_\xi^\diamond(z)}
&\le\frac2\beta[\log Z(\beta/2)]_+
+2\langle H+U_\xi(z)+V^\diamond\rangle_{\sigma_\xi}\\
&\le\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond
+\frac{(b'_G)^2}{g_N}+\frac{(b'_F)^2}{\kappa_F}.
\end{aligned}
\tag{3}
\]
Only the original pin is translated, so the separation expectation has coefficient two. The last line is the source's \(M_\xi^\diamond\), with finite actual mean on a slightly larger band. Weighted pin-square control bounds squared source insertions by this dominator and the actual center second moments. It also bounds absolute first derivatives; the branch trial and retained source scalar bound the heat functions. Consequently the countable sum may be differentiated along the closed segment using the larger band. The common domain and smaller-temperature trace provide the finite-rank Duhamel justification. The direct bound below needs only the first derivative.

The source moment is not transferred from one reference family to another. Applying the auxiliary strength argument to \(H+\eta[U_\xi(z)+V^\diamond]\), with the same centers, gives
\[
\sum_\xi p_\xi\langle U_\xi(z)+V^\diamond\rangle_{\Gamma_\xi^\diamond(z)}
\le\frac{2\ell_{1/2,N}}{\beta}+2W_N+2U_{b,N}+2B^\diamond
=P_{b,N}^\diamond .
\tag{4}
\]
The positive separated addition permits min–max comparison with the original auxiliary heat sum. Since \(U_\xi(z)\le U_\xi(z)+V^\diamond\), this bounds the original translated pin in the actual chosen reference family. In particular \(P^{\rm sep}_{b,N}=O(N^{1-\delta})\).

Let \(L_\xi(t)=N^2[\operatorname{tr}(\Delta S C_j(S_t))+\Delta u\,c_r(u_t)]\). The key source sign and finite comparison are
\[
\begin{gathered}
L_\xi(0)-L_\xi(t)=\frac{tN^2A_\Delta}{2},\qquad
|e^\diamond(t)|\le N\sqrt{P_{b,N}^\diamond A_\Delta},\\
D(\mathcal P_{z_0}^\diamond\Vert\mathcal P_{z_1}^\diamond)
=\beta\int_0^1[e^\diamond(0)-e^\diamond(t)]\,dt
+\frac{\beta N^2A_\Delta}{4}\\
\le2\beta N\sqrt{P_{b,N}^\diamond A_\Delta}
+\frac{\beta N^2A_\Delta}{4}.
\end{gathered}
\tag{5}
\]
The weighted square estimate is applied to the two commuting original pin observables, which preserve the physical space. Thus it introduces no compressed-square error. The exact quadratic term comes from the source scalar; its sign is positive. The reverse segment uses the same argument. This finite comparison is stronger than the separated Hessian allowance \(O(N)\) and does not assert a sharper local susceptibility. At \(\delta=1/2\), \(P^\diamond=O(\sqrt N)\) and \(N^2A_\Delta=O(\sqrt N)\), yielding \(O(\sqrt N)\) in both directions.

## Actual input heat

The actual-state pressure identity in source (17) is independent of the centered-reference derivative estimate. With \(A^\diamond(z)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(z))\), subtraction of finite Gibbs identities gives
\[
\begin{gathered}
A^\diamond(z_1)-A^\diamond(z_0)
=\beta\langle G_\Delta\rangle_\rho
+\Psi^\diamond(z_1)-\Psi^\diamond(z_0),\\
-\mathcal C_N^\diamond(z_0)\le
A^\diamond(z_1)-A^\diamond(z_0)
\le\mathcal C_N^\diamond(z_1).
\end{gathered}
\tag{6}
\]
Here preservation of the actual \(Q,F\) means replaces their forgotten-state means by the original Gibbs means. Each conditional divergence satisfies \(0\le A^\diamond(z)\le\mathcal C_N^\diamond(z)\), because it is part of the full record. Therefore the absolute difference is at most the larger endpoint budget. Adding the two budgets is unnecessary. The linear heat contribution \(-\beta\langle G_\Delta\rangle_\rho\) remains in the pressure identity and is not replaced by a second-order remainder.

## Canonical heat and matching

Natural dilation, including \(F_n=x^{-1/2}F_A\), gives both strengths divided by \(c_G\) and the distinct Gram and Yukawa center factors of source (18). Haar averaging of each original physical branch kills the centered Gram cross term and the Yukawa anticommutator, so
\[
\overline U_A
=\alpha\overline U_G+(1-\alpha)B_G
+a\overline U_F+(1-a)B_F,\qquad
(1-\alpha)\frac{n-n^{-1}}{1+x}=\frac{k\alpha}{x},\qquad
\alpha/x\le1.
\tag{7}
\]
This proves the source's explicit canonical bounds, including the sharper zero-source Gram mean \(O_k(N^{-\delta})\). The complete pin has mean \(O_k(1)\) at zero source and \(O_k(1+N^\delta)\) on the band.

Each finite-rank canonical pin has the charge-sector domain \(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\) and faithful finite heat states. Actual sector trials control the new multiplicity logarithms. A gauge-invariant Gaussian with the full invariant fermion vacuum controls the singlet negative log by \(Cn^2(1+\|C_j(S)\|^2+c_r(u)^2)\). Both pin strengths are bounded above uniformly, and the source-center shifts have sizes \(O(N^{\delta-1})\) and \(O(N^{-1})\), so the actual center second moments suffice. Actual boundary supports, carrier pairs, probabilities, and possible charge coherence remain fixed.

All relevant cross entropies are therefore finite. The sector and joint relative entropy acquire the same pin-energy and charged-log correction. Changing the heat coefficient simultaneously gives
\[
\mathcal C_{\theta,\xi}
=\mathcal C_{\theta,\xi}^A
+\beta\langle U_{\xi,N}^A\rangle_{\mu_{A,\xi}}
+\log\frac{Z_{s,\xi}^A}{Z_n^s}
\le\mathcal C_{\theta,\xi}^A
+\beta\langle U_{\xi,N}^A\rangle_{\mu_{A,\xi}} .
\tag{8}
\]
This is a one-sided complete-expression replacement. No small absolute bound on the singlet heat difference is proved. Changing the canonical factor leaves the selected true-reference recorded remainder unchanged.

Strength matching is optional and keeps the inherited centers and actual label law. For \(t=c_Gx^{-\delta}\), the exact matching identity retains \(\log(Z_s^{\rm match}/Z_s^{\rm inh})\). Its eventual favorable sign follows from
\[
-\log c_G=\int_n^N\frac{2\,ds}{s(s^2-1)}
\le\frac{2}{n^2-1}\log(N/n),\qquad
\delta\ge\frac{2}{n^2-1}\ \Longrightarrow\ t\ge1.
\tag{9}
\]
For fixed deletion, \(t-1=O_k(N^{-1})\), so the matching pin cost is \(O_k(N^{-1-\delta})\) at zero source or \(O_k(N^{-1+\delta})\) on the band before normalization. At \(\delta=1/2\), the ordering holds for \(n\ge3\). The finite prefix is covered by the exact identity or direct unpinned-to-matched replacement. A small strength mismatch alone is not used to bound an absolute heat change.

## Endpoint and scope

The source's all-rank estimate \(d_n^{-1}\le(k+2)^2/(3N^2)\) proves summability at fixed deletion without discarding low ranks. At \(g_N=\kappa_0/\sqrt N\), both full records, either finite source divergence, and the canonical source-band allowance have \(O_k(N^{-3/2})\) normalization. The zero-source canonical allowance is \(O_k(N^{-2})\), and optional source-band strength matching is smaller, \(O_k(N^{-5/2})\). The source's quarter-power comparison is also correct: its separation record is \(O(N^{3/4})\), although the direct source estimate is already sharper than the former Hessian estimate.

These estimates are alternatives or exact replacements within a selected comparison. The separated record already contains the original input-record cost. The sector and joint modular chain spends the selected full record once, and canonical replacement changes its charged heat and relative entropy together. No second copy of either budget is inserted.

The additional single-trace moment is unnecessary for the proved separation allowance, and is not itself established. The mixed Yukawa remainder, original interaction, and full singlet constraint persist. True reference marginals are not identified with canonical lower-rank Gibbs states. The true boundary modular, charged heat and carrier, interaction, overlap, and first-order pressure terms remain to be controlled as a complete leading expression. The result proves none of the full pressure or energy limits, mass removal, or the specified low-temperature coefficient.

The promoted source and this review were checked for consecutive equation tags, mathematical delimiters, environments, valid local links, control characters, and trailing whitespace. This review task changes only this new review; no earlier source, status, journal, or commit is modified.
