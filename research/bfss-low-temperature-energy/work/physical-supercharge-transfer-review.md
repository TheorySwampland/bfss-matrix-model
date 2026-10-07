# Physical supercharge transfer review

This canonical review preserves the complete frozen [independent review](../msg/gibbs-stress19-review.md), whose SHA256 is `d2b399d408a821461f02f110fe2dea48831a8e35efb4958d6332a38109da7131`. Only this provenance paragraph and relative links were adjusted. Its coverage is 104 display blocks and all prose across the three frozen sources: 98 numbered displays and six unnumbered displays. The [canonical derivation](physical-supercharge-transfer.md) preserves the reviewed synthesis; the original supporting sources and their exact hashes remain recorded below.

**Verdict: PASS.** Lacia's independent `odd_spectral_check` review task read the complete final versions of all three sources below, including every numbered and unnumbered display, proof paragraph, domain argument, and scope statement. The new actual-Gibbs cubic lower bound and the resulting sufficient sixth-transfer criterion are correct. No mathematical correction is required before promotion of these frozen versions. The sixth-transfer estimate itself remains unproved.

The reviewer independently derived the odd multiplier square, physical supercharge transfer identities, force-current commutators, and cubic cross expression before reviewing the assembled sources. The later 81-multiplier argument was checked independently for its CAR lift, kinetic first-order term, one-species Casimir, thermal sign, and domain passage. This final review checks the complete integration of those calculations. The established actual-state radial, weighted-gradient, force-current, and Haar transfer results are used as already reviewed inputs.

## Source coverage

| Source | Numbered display | Unnumbered display | Total display block | Coverage |
| --- | ---: | ---: | ---: | --- |
| [Physical odd force probe](../msg/gibbs-odd19.md) | 44, labels (1)–(44) | 5 | 49 | Complete source, including the final cutoff identity and scope paragraph |
| [Physical odd cross bound](../msg/gibbs-odd-cross19.md) | 26, labels (1)–(26) | 0 | 26 | Complete source, including explicit constants and the pointwise diagnostic |
| [Physical supercharge transfer reduction](../msg/gibbs-stress19.md) | 28, labels (1)–(28) | 1 | 29 | Complete synthesis, including conditional Haar consequences and check record |

The total coverage is 104 display blocks: 98 numbered displays and six unnumbered displays. Labels are contiguous within each source. Prose and inline identities are included in the review; the display count is a coverage record rather than a restriction on it.

## Normalization

The three sources consistently use the original ordinary full-singlet Gibbs state, positive scalar mass, sixteen adjoint Majoranas with the prescribed CAR normalization, and ordered spatial-pair sums. The cross source's adjoint matrices \(D_I\) equal the other sources' \(L_I\). Its lift \(q(A)=-(i/2)\psi^{\mathsf T}A\psi\) has the opposite sign to the odd source's \(\mathcal Q(A)\); each source consistently adjusts its Yukawa coefficient and CAR commutator. These different notations produce identical operator identities.

The fixed-spin square \(\mathcal B_\alpha(f)^2=|f|^2/2\), the two mass commutators, and the physical \(K,W,Q\) matrix-element relations all pass. The positive even measure includes both Gibbs weights, so its total mass is \(2\langle H_0\rangle\). The second and fourth moments have exactly the stated factors \(Nm^4\langle R^2\rangle\) and \(2m^4\langle T+4V-2F\rangle\). Substitution into the kinetic square recovers the massive virial identity with the stated normalization.

In particular, the factor \(1/8\) in the summed force-current square and the factor \(N/(9m^4)\) multiplying \(\mathcal P_6\) agree across the odd source and synthesis. Expanding the square contributes exactly \(U=\langle|G|^2\rangle\), one eighth of the positive \(\mathcal R^2\) sum, and one eighth of the cubic cross expectation. The differential coefficients in \(\mathcal R\) are never treated as commuting scalar coefficients.

The ordinary Duhamel identity, fermionic-frequency resolvent relation, and special gradient anticommutator have the stated signs and contact term. Their scope is correctly limited: stationarity gives the gradient anticommutator expectation, while no generic vanishing of ordinary odd anticommutators or physical transfer gap is inferred.

## Thermal mechanism

The full color and gamma contraction of the cross term agrees among the sources. The traceless-coefficient qualification in the synthesis is correct: taking the antisymmetric coefficient part does not silently discard a scalar CAR contraction. The decomposition into \(-F(G)\), the one-gamma cubic current, and the three-gamma term passes.

All 81 operators \(Y_{IJ}=x_J^a\partial_{Ia}F\) are Hermitian physical multipliers. Their double-commutator sum gives the cubic identity with coefficient \(-9/2\) on \(F(G)\). Ordinary physical spectral positivity then applies without a supertrace, charged intermediate state, or conditional fermion-equilibrium assumption.

The kinetic calculation retains its matrix-coefficient first-order term. Its sign is \(+(9/N)Q_B\cdot Q_F\), which becomes \(-(9/N)C_F\) on singlets. The one-species Casimir is exactly \(Nd/4\): the scalar contraction is one eighth of \(\sum_{abc}(f^{abc})^2=2Nd\), and Jacobi removes the Clifford degree-four term. Operator Cauchy therefore gives the stated current bounds \(64Nd\), \(576Nd\), and the kinetic upper bound \(5184d\). The resulting lower-bound remainder \(2592Nd\) is correct.

The Yukawa absorption coefficient \(162Nd/\eta\) also passes. For the three-gamma term, the adjoint Hilbert–Schmidt normalization and Schatten Cauchy give the explicit cross-source constant \(672\sqrt2\,N^{3/2}R\sqrt V\). The multiplicities 56 and seven in its spatial Cauchy step are correct. The known second-radius and potential moments consequently place its absolute expectation at order \(N^3\).

These checks establish the new actual-state statement \(\langle\mathcal C_G\rangle\ge-\eta U-C_{\eta,m,I}N^3\) for every fixed positive \(\eta\). The commuting-configuration diagnostic is compatible with this thermal statement. Its explicit norm and the separate adjoint quartic trace identity also pass; neither is used to replace the thermal lower bound by an unavailable absolute pointwise estimate.

## Domain

The final cutoff identity is correct in odd-source (44), cross-source (19), and its synthesized form. For \(Z=h_L(R)Y_{IJ}\), homogeneity gives \(X\cdot\nabla Y_{IJ}=Y_{IJ}\). The derivative-square term is therefore exactly

\[
\frac1N\left((h_L')^2+\frac{2h_Lh_L'}R\right)\sum_{I,J}Y_{IJ}^2.
\]

The possible Laplacian coefficient commutator vanishes because its radial contraction is proportional to \(Y_{IJ}\). The matrix-coefficient first-order term is precisely \(h_L^2\) times the uncut term; no extra momentum term is omitted.

The bound \(\sum_{I,J}Y_{IJ}^2\le576NdR^2\mathbf1\) makes the cutoff error bounded by \(Cd\) on its annulus. At each fixed rank its actual Gibbs expectation tends to zero. The Gauss reduction makes the remaining kinetic coefficient a bounded Clifford expression, and the cubic Yukawa terms are dominated by the established radial moments. Thus bounded physical spectral positivity passes to the uncut lower bound. No new weighted-gradient estimate is needed for this thermal-sign proof.

The separate spectral-transfer identities use the already established radial and weighted first-derivative bounds to justify polynomial multipliers, first-order currents, and their physical eigenbasis matrix elements. These give finite moments at each fixed positive mass and rank; their use does not establish the missing improved rank order for the sixth moment. No cyclic manipulation of an unbounded trace is needed.

## Remaining gap

Taking \(\eta=4\) in the proved cubic lower bound and retaining the nonnegative \(\mathcal R^2\) term yields the stated unconditional reduction

\[
U\le\frac{2N}{9m^4}\mathcal P_6+C_{m,I}N^3.
\]

The equivalence of order-\(N^2\) bounds for \(\mathcal P_6\) and \(\mathfrak m_6\) uses only the already controlled second and fourth moments. The remaining force implication is sufficient; no converse or separate upper control of every antisymmetric momentum component is asserted. The synthesis's positive-measure example correctly excludes a generic sixth-moment inference from the lower moments without claiming to construct BFSS spectral data.

The force, radius-weighted force, matrix response, and fixed-deletion Haar variance improvements remain conditional on the sixth-transfer bound. The sources correctly refrain from claiming mass-uniform control, potential-pin transport, full-sequence rank limits, regulator removal, or the low-temperature coefficient. The thermal cubic lower bound is established; the high-transfer estimate is the outstanding task in this route.

## Frozen source

The SHA256 hashes below identify the exact reviewed bytes. They were computed after the final full-source read and checked again after creating this review.

| Source | SHA256 |
| --- | --- |
| `gibbs-odd19.md` | `4677f2c49b3c341400658b55f582479da4b0f8674444936503323b311decc119` |
| `gibbs-odd-cross19.md` | `9627a30abf9dc4d4033e323b2de50ead5bcf6c648cbc9c16ca78c4fb44bfecc1` |
| `gibbs-stress19.md` | `347709c980cb9214a0daf56b446727c1095a51e91d4885cef1eb624f3c26be0f` |

Only this review file was created by the review task. The three sources, canonical result, status record, and commit state were left unchanged.
