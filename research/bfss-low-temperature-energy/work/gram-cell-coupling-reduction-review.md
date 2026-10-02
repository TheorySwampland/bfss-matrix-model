# Gram cell coupling reduction review

**PASS.** All twenty-six numbered equations and the intervening arguments of [Gram cell coupling reduction](gram-cell-coupling-reduction.md) were independently rederived. The actual-corner map, the bounded-core cell comparison, and the full-Gibbs conditional virial estimate use different hypotheses; the source keeps those hypotheses separate. No mathematical correction is required.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and source were read. The normalization of the added quartic was checked against [Corner coupling flow](corner-coupling-flow.md). The finite charged-sector identities and retained rank defect were checked against [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md) and [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md). The [single-dilation comparison](corner-dilation-slack.md) and the statement of [Radial core reduction](radial-core-reduction.md) were also read. This review does not assume that a charged corner is a physical lower-rank Gibbs state.

## Gram identity and partition

Equations (1)–(3) pass. The ordered Gram determinant sum in the coupling-flow source is

\[
G_r=r^2\bigl[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)\bigr]
=2r^2w(Q).
\]

Substitution in \(W_r=(r^2G_r-4V_r)/(2(r^2-4))\) gives precisely \(W_r=a_rr^2w(Q)-b_rV_r\). The rank restriction \(r\ge3\) is necessary for this identity; the geometric partition itself has no such denominator and remains valid at rank two.

Polarization of the quadratic polynomial \(w\) proves the affine expansion at \(Z\). For a symmetric \(9\)-by-\(9\) matrix \(D\), the inequalities \(0\le(\operatorname{tr}D)^2\le9\|D\|_{\mathrm F}^2\) give the stated lower coefficient \(-1/2\) and upper coefficient \(4\). In a symmetric direction \(E\), the adjoint of the Gram differential is \(2r^{-1}EX\); its squared norm is \(4r^{-2}\operatorname{tr}(E^2R)\), with \(R=rQ\). This proves the differential bound, including all factors of \(r\).

Equations (4)–(6) pass. The space of real symmetric \(9\)-by-\(9\) matrices has dimension \(45\). An \(\epsilon\)-separated net in the compact positive cone slice gives the stated covering count. Bumps equal to one on the covering balls and supported within radius \(3\epsilon/2\) have bounded overlap by Euclidean packing. Normalizing by their squared sum gives a smooth squared partition on a neighborhood of the compact set, with gradient square sum \(O(\epsilon^{-2})\). No regularity of the cone boundary or Gram eigenvectors is needed.

In the physical coordinate partition, differentiation gives exactly

\[
\sum_j|\nabla\chi_j|^2+|\nabla\chi_\infty|^2
=\cos^2\vartheta\sum_j|\nabla(\psi_j\circ Q)|^2
+|\vartheta'(\operatorname{tr}Q)|^2|\nabla\operatorname{tr}Q|^2.
\]

The cross term vanishes because \(\sum_j\psi_j\nabla\psi_j=0\). On the active region \(\operatorname{tr}Q\le2K\), the Gram differential supplies \(O(K/(r\epsilon^2))\); the radial transition supplies \(O(1/(Kr))\). The physical kinetic coefficient \(1/(2r)\) yields (6). Smoothness across the outer boundary follows from the flat plateau of the angle cutoff. The exterior branch is retained with unit action outside the cutoff region.

At \(\epsilon=r^{-1}\), the IMS multiplier is bounded by an absolute \(C_K\), while \(H(p)\le\log(J+1)\le45\log r+C_K\). These bounds do not require the exterior probability to be small.

## Actual corner and extracted work

Equations (7)–(10) pass on the full ambient corner form domain. At positive mass, the pointwise fermion bound gives

\[
|F_n|\le M_n/2+32(n^2-1)/m^2,
\qquad
H_{n,m}\ge T_n+V_n+M_n/2-32(n^2-1)/m^2.
\]

Consequently the regulated form domain is the intersection of the finite kinetic, quartic, and mass form domains. The smooth bounded cutoffs with bounded gradients preserve it. All multiplication expectations sum exactly under the squared partition, and the kinetic expectation sums with the exact IMS increment. Every nonzero normalized branch has finite separate expectations of \(T_n,V_n,M_n,|F_n|\).

A bosonic dilation multiplies these four terms by \(s^{-2},s^4,s^2,s\), respectively. It leaves all fermions and the signed Yukawa expectation in the calculation. Normalizability implies \(T_j,M_j>0\). Thus \(q_j\) diverges at both endpoints, and its positive second derivative gives a unique finite minimizing scale. Each dilation preserves the relevant form domain. There are finitely many branches, so the remixed output has finite separate form expectations.

The certificate in (9) has the correct constants. On \([1/2,3/2]\),

\[
q_j''(s)\le96T_j+2M_j+27V_j=L_j.
\]

With \(D_j=\max\{L_j,2|g_j|\}\), the trial displacement \(-g_j/D_j\) remains in that interval. Taylor's inequality gives

\[
q_j(1-g_j/D_j)
\le q_j(1)-\frac{g_j^2}{D_j}
+\frac{L_jg_j^2}{2D_j^2}
\le q_j(1)-\frac{g_j^2}{2D_j}.
\]

This includes \(g_j=0\), since \(D_j>0\). The exterior identity branch has no extracted work. Summing the exact branch energies proves (10).

For fixed chosen scales the Kraus operators are \(U_{s_j}\chi_j\), and their adjoint squares sum to the identity. Each commutes with every corner charge projection. Therefore the total charge probabilities are preserved exactly. Selecting the scales from the input expectations makes this an input-dependent optimization followed by a valid channel; it is not a universal channel that optimizes every input.

## Entropy and retained sector term

Equations (11)–(14) pass. The outcome isometry preserves the input spectrum. Pinching its finite outcome factor increases entropy by \(c\ge0\); copying that outcome into an environment gives \(c\le H(p)\). The finite-mixture inequalities give \(0\le\chi_{\rm out}\le H(p)\). The branch dilations preserve branch entropy, so

\[
S(\sigma')-S(\sigma)=c+\chi_{\rm out}-H(p).
\]

All entropies in this formula are finite. The oscillator entropy bound uses both kinetic and mass expectations, which are available for every branch and the output. It does not require a uniform normalized energy bound on each separately conditioned branch.

The unchanged charge probabilities preserve the absolutely integrable carrier and multiplicity partition-function terms. The finite-energy, finite-entropy argument in the relative-entropy source therefore applies to \(\sigma'\) as well as \(\sigma\), including the countable charge sum. In particular, no difference of infinite relative entropies occurs. Direct subtraction gives

\[
R_{\rm sec}(\sigma)-R_{\rm sec}(\sigma')
=\beta\bigl(E(\sigma)-E(\sigma')\bigr)
+S(\sigma')-S(\sigma),
\]

which proves every sign in (12). Dropping the nonnegative output sector relative entropy, \(c\), and \(\chi_{\rm out}\) gives (13).

The sector term enters the combined rank defect with a minus sign. Replacing it exactly as specified in the source therefore changes the defect by

\[
\frac{\beta e_{\rm IMS}+H(p)-c-\chi_{\rm out}}{n^2-1}.
\]

Since \(|H(p)-c-\chi_{\rm out}|\le H(p)\), the uniform absolute estimate in (14) follows. The work and output relative entropy are not independent new gains: both come from the original retained sector term. Keeping the original interaction and overlap expectations is essential to the stated identity.

The added [boundary-preserving extension](overlap-carrier-compensation.md#boundary-preserving-corner-map) was checked through its equations (27)–(29). Sectorwise completeness of the corner Kraus operators preserves every conditional boundary state and the joint reference. Both marginal and joint relative-entropy differences contain the same energy drop, while both entropy changes are bounded below by the negative outcome entropy. Their weights sum to one, so the extracted work has coefficient one and the allowance is exactly the stated IMS cost plus outcome entropy. The output has embedded corner-singlet support; the extension does not use it as a physical full-rank Gibbs trial. This check covers the linked application, rather than constituting a separate full review of the overlap source.

## Dirichlet cell comparison

Equations (15)–(18) pass. The radial core is a bounded open set at every fixed rank. Every polynomial multiplication potential, including the finite fermion matrix, is bounded there. Thus real coefficients of either sign define lower-bounded closed Dirichlet forms with finite heat trace. Negative effective mass or quartic coefficients on a bounded cell do not invalidate this construction.

The Gram cutoff support lies strictly inside its open cell. Multiplying invariant compact-core approximations by that cutoff puts the localized branch in the cell Dirichlet form domain, even if a Gram level set is singular. Zero extension embeds each cell form into the core form. No boundary smoothness assertion is required.

Substituting the affine Gram expansion gives exactly the mass matrix \(m^2I+2ua_rB_{Z_j}\), quartic coefficient \(v-b_ru\), and scalar constant \(-ua_rr^2w(Z_j)\). On the cell, \(\|Q-Z_j\|_{\mathrm F}<2\epsilon\), so the absolute remainder is bounded by \(16|u|a_rr^2\epsilon^2\), as in (16).

Because \(0\le B_{Z_j}\le KI\), the shifted mass bounds in (17) follow. Their smallness condition is sufficient, not necessary. The source correctly distinguishes failure of that sufficient condition from the presence of an actual negative mass eigenvalue. It retains the cell in either case and makes no unconfined heat-trace claim for an unstable effective potential.

The IMS map is an isometry from the core into the finite direct sum of cell spaces. Its form inequality gives

\[
Z_{\rm core}\le e^{\beta\mathcal I_{\rm c}}
\sum_j Z_{{\rm core}|\mathcal O_j}.
\]

Replacing a cell potential by its frozen comparison costs at most \(e^{\beta\mathcal E_{\rm fr}}\). Conversely, domain monotonicity bounds the core trace below by any one cell trace. These two directions yield exactly (18). At \(\epsilon=r^{-1}\) and fixed parameters, the normalized error is \(O((1+\log r)/r^2)\); the exact cells, anisotropic mass matrices, and signed fermion coefficient remain present.

## Entropic cell identity and backward secant

Equations (19)–(20) pass. The localized original energies sum to \(E(\rho)+e_{\rm IMS}\), while the frozen energies sum to \(E(\rho)+e_{\rm IMS}-\overline{\mathcal R}\). Expanding the classical relative entropy and every cell Gibbs relative entropy, then using the definition of \(c\), gives

\[
D(p\Vert\widetilde q)+\sum_jp_jD(\rho_j\Vert\widetilde\gamma_j)+c
=\log\sum_j\widetilde Z_j-\mathcal F_\beta(\rho)
+\beta e_{\rm IMS}-\beta\overline{\mathcal R}.
\]

All terms are finite: on a bounded Dirichlet domain finite form energy controls kinetic energy and entropy, and each comparison differs by bounded multiplication. For the actual core Gibbs state, the lower half of (18) gives \(\log\sum_j\widetilde Z_j-f_r^{\rm c}\le\log J+\beta\mathcal E_{\rm fr}\). Together with \(|\overline{\mathcal R}|\le\mathcal E_{\rm fr}\), this proves (20), including its second freezing-error term. A different input retains exactly the additional deficit \(D(\rho\Vert\gamma^{\rm c})\).

Equations (21)–(23) pass on the same core. The perturbation \(K_x\) is bounded at fixed rank, so both Gibbs states exist for negative as well as positive interpolation parameter. The logarithm identity is

\[
D(\gamma_0^{\rm c}\Vert\gamma_{-h}^{\rm c})
=f_{\rm c}(-h)-f_{\rm c}(0)
-\beta h\langle K_x\rangle_{\gamma_0^{\rm c}},
\]

which confirms the useful minus-relative-entropy sign in (22). At the backward point, \(v-b_ru=1+h(1-x)(1+b_r)>0\). The choice \(h\le m^2/(8K)\), with \(a_r\le9/5\), actually gives \(\mathsf M_j\ge(11/20)m^2I\), and therefore implies the claimed half-mass bound.

The explicit error after inserting the upper cell comparison into the secant is

\[
\frac{\log J+\beta\bigl(\mathcal I_{\rm c}+\mathcal E_{\rm fr}(-h)\bigr)}h.
\]

Thus (23) is \(O_{m,\beta,K,h}(\log r)\) for fixed \(h>0\). It is not uniform as \(h\downarrow0\). The comparison establishes neither a negative-\(W\) Gibbs state on the full space nor a sign for the remaining cell-pressure increment.

## Full Gibbs conditional virial bound

Equations (24)–(26) pass for the original untruncated full-singlet Gibbs input. At rank \(N\), every cutoff and every dilation commutes with the full \(SU(N)\) action, so every output branch remains a physical singlet. Gibbs variational optimality therefore gives

\[
0\ge\mathcal F_\beta(\sigma')-\mathcal F_\beta(\rho_N)
=\beta\mathcal W-\beta e_{\rm IMS}
+c+\chi_{\rm out}-H(p).
\]

This proves (24), including the retained entropy corrections. No conditional branch is assumed to satisfy a Gibbs virial identity, and the exterior branch is left untouched.

The constants in (25) follow directly from

\[
D_j\le L_j+2|g_j|
\le100T_j+35V_j+6M_j+2\langle|F_N|\rangle_j.
\]

The positive multiplication expectations sum exactly over the complete partition; kinetic expectations sum with IMS. Removing the exterior outcome can only decrease these sums. The established fixed-mass Gibbs moment bounds then give the uniform \(O(N^2)\) estimate on compact positive inverse-temperature intervals.

Finally, (9) implies \(\sum_jp_jg_j^2/D_j\le2\mathcal W\). Weighted Cauchy–Schwarz gives

\[
\sum_{j=1}^Jp_j|g_j|
\le\left(\sum_{j=1}^Jp_jD_j\right)^{1/2}
\left(\sum_{j=1}^Jp_jg_j^2/D_j\right)^{1/2}
\le C_{m,I,K}N\sqrt{1+\log N}.
\]

This is the stated weighted interior bound. It requires neither Gram concentration nor a lower bound on individual outcome probabilities. It does not control the excluded exterior residual or an individually normalized rare branch.

The full-rank singlet condition is decisive. An operation commuting with the corner \(SU(n)\) action need not preserve the original full \(SU(N)\) singlet constraint, and the corner is not generally a Gibbs minimizer for \(H_{n,m}\). Consequently the passivity argument is not transferred to the actual charged corner.

## Conclusion and scope

The source establishes a computable extraction from retained corner relative entropy, a preserved-domain finite Gram-cell comparison with logarithmic entropy cost, and a new weighted conditional virial bound for the untruncated physical Gibbs state. The remaining combined rank defect and cross-rank cell pressure increment are not assigned an unproved sign.

The radial-core theorem applies separately at fixed positive mass and compact inverse-temperature interval, with a core size depending on those parameters. It identifies full and core pressure and energy envelopes but does not supply their unique rank limit. Neither the reviewed result nor its small normalized allowances prove full pressure uniqueness, energy convergence at every temperature, thermal mass removal, or the target low-temperature coefficient.
