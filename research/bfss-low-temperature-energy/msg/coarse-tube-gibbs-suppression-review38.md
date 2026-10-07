# Coarse tube Gibbs suppression review

The [actual Gibbs suppression proof](coarse-tube-gibbs-suppression38.md) passes the complete-source audit. Lacia read every paragraph and all 19 numbered displays, the complete 34-display [coarse geometry and physical-transfer dependency](coarse-block-normal-transfer37.md), and the complete 24-display [actual charged Gibbs energy dependency](growing-charge-gibbs-energy30.md). The operative inherited word construction, Jacobian, radial calculation, physical interaction estimate, and domain passage were also checked in their sources.

The reviewer checked the cutoff, capped gain, coherent channel, and scale orders during development, then separately read the assembled source and its dependencies. This is shared development followed by a complete-source audit, not a claim of blind rediscovery. The sole correction clarified that a commuting large tuple has a zero minimum inertia eigenvalue; its inertia operator need not vanish. No mathematical formula or domain argument required correction.

## Display check

| Display | Check |
| --- | --- |
| (1) | The original kinetic coefficient, scalar mass, full fermion fiber, signed interaction, and charged multiplicity trace are retained. The external representation has no additional Hamiltonian or trace normalization. |
| (2) | The coarse gap, true normal fiber, dimension \(16nk\), canonical inverse, and disjoint rank components match the geometry theorem. The large block need only satisfy \(n>N/2\). No internal small-block gap is assumed. |
| (3) | The capped radius is positive at every permitted rank. The core is measurable and lies strictly within the canonical tube. The weighted observable is well defined by zero extension. |
| (4) | The constant \(C_0\) can be chosen absolute because it absorbs only the geometric scalar error. The quantitative bound is uniform for \(N\ge3\), \(e\ge1\), and \(C_0e\le F\le4N\), with no fixed-rank restriction. |
| (5) | The two leading rates vanish separately. The assumptions imply \(F/e\to\infty\), the eventual quantitative hypotheses, and vanishing of all remaining rates. Fixed \(0<G\le1\) is included. |
| (6) | The actual Gibbs theorem supplies the positive means on the unchanged charged space. Coercivity converts its mass mean to \(NR_X^2\) with a constant allowed to depend on \(m\). |
| (7) | Square-root gaps have intrinsic gradient at most two. Orbit invariance eliminates the orbit tangent contribution. The nearest-base differential and the exact shape estimate give the ambient bound four on the deeper source. Fixed-rank distance has gradient at most one. |
| (8) | The angles give one on the closed core thresholds and zero at the outer source boundary. The radial cap contributes \(4/(\delta^2F)\), with no growing rank factor. The derivative estimate is used only where the radial factor can be nonzero. |
| (9) | The coefficient inequality controls both true Kraus cutoffs and the auxiliary complement. The apparent singularities at \(\chi=1\), including \(k=1\), have the stated weak continuation. The physical factor is \(1/(2N)\). |
| (10) | Every source point has \(r<a_k\), and every image has \(r'<\sqrt G/256<\sqrt G/128\). The enlarged upper range \(F\le4N\) still gives \(a_k\le2\delta<1\). |
| (11) | The exact half-density uses the source-to-target normal Jacobian ratio. The entire normal angular derivative is retained. The scalar centrifugal lower bounds have the stated constants \(3/2\) and \(3/8\). |
| (12) | The complete horizontal metric, both density drifts, normal connection, and original interaction are included. The negative vertical term retains coefficient one. The geometric scalar constant is independent of \(m\). |
| (13) | Dividing the scalar error by \(Nk^2/a_k^2\) gives the displayed uniform ratio. An absolute \(C_0\) leaves the stated \(3/16\) gain without absorbing any state-dependent form mean. |
| (14) | The weights cancel the square-root rank growth of both positive coefficients while retaining \(\sqrt k\) in the negative term, also when the radius cap is active. |
| (15) | The global radial map is isometric on the range of \(f\). The trial has trace one, and two-slot pinching followed by concavity loses at most \(\log2\). No rank measurement occurs. |
| (16) | The rank decomposition evaluates local quadratic integrals. The auxiliary exact IMS controls their kinetic sum. The last line applies \(w_ka_k/\sqrt G\) before taking a maximum and preserves the vanishing coefficient. |
| (17) | Exact IMS supplies the displayed equality for the original signed Hamiltonian. All positive transport errors are paid by actual source moments. The additional IMS term and weighted Yukawa scalar have the stated orders. |
| (18) | Gibbs minimality has the correct sign. The lower inverse-temperature endpoint pays the constant entropy cost. Since \(\chi=1\) on the core, the weighted event is bounded by the retained negative-term expectation. |
| (19) | The commutator norm bounds every inertia eigenvalue in the small ball. Orthogonality of the base and cross normal forces \(R_X^2\ge G\) on the core. The corrected commuting example excludes membership in the entire strong canonical union. |

## Dependency

The coarse geometry proof gives nearestness in the full closed locus \(\mathcal R_k\) at fixed \(k\), even against singular or ungapped competitors. Its two-sided projection-rounding argument separates different strong large-block ranks. The associated-bundle chart retains every block-diagonal variation, so a change in the small tuple's internal commutant creates no singular boundary. These are exactly the geometric facts used here; no nearest-point assertion in the unrestricted union of all reducible loci is needed.

The same dependency's full physical calculation uses only the cross gap after the chart is established. Its shape, inverse Gram trace, normal determinant, horizontal drift, vertical Jacobian potential, and physical measure remain valid for arbitrary \(k<N/2\). The source and image in (10) meet its explicit \(\sqrt G/128\) cone. The low-spectral-band radius argument and fixed-weak rounding input in that dependency are not hypotheses of the present theorem.

The actual-energy dependency proves its moment bound for all ranks and every fixed linear adjoint-degree budget using a physical polynomial-Gaussian trial, the original interacting heat trace, and convexity. Its operator-valued Yukawa coercivity retains the complete original fermion space. The supplementary fermion-only trial and later spectral-localization corollary are unnecessary for (6).

The inherited passages checked directly were [creation polar screen, (1)–(3)](creation-polar-screen29.md#short-polynomial-frame), the complete [Jacobian and radial sections, (4)–(12)](radial-charge-transfer29.md#normal-jacobian), and the complete [shrinking-gap geometry and physical/domain passages, (8)–(14)](shrinking-gap-charge-heat31.md#explicit-normal-geometry). The tree witness supplies a nonzero homogeneous covariant of the required degree. The physical passages keep the induced base measure and the complete coefficient fiber, give the cap-free drift contraction, and justify the original multiplication and form-domain estimates.

## Cutoff

For a base tangent \(H+L_BZ\), the two summands are orthogonal. Both square-root gaps are invariant under conjugation, so their orbit derivative vanishes. Along the fixed-block variation \(H\), singular-value perturbation is bounded by \(2|H|\). This proves the intrinsic bound without differentiating a minimizing eigenvector or introducing a base-norm factor.

On the deeper source, the inverse tangent differential obeys

\[
\|D\pi\|\le(1-4\delta)^{-1}<2.
\]

Together with \(r=\operatorname{dist}(X,\mathcal R_k)\), this gives the two ambient weak-gradient bounds. The cutoff vanishes at the base-gap boundary and before the outer canonical radius. Its zero extension is therefore compatible with the ambient weak derivative. The rank is locally constant wherever the cutoff can be nonzero.

The capped radius gives

\[
\frac1{NR_k^2}
=\max\left\{\frac1{ke},\frac4{\delta^2F}\right\}
\le\frac1e+\frac4{\delta^2F}.
\]

Thus the full physical IMS cost is uniform over all ranks. The coefficient Cauchy–Schwarz inequality in (9) controls the complementary square roots as well as \(\chi\). In particular, no derivative of a discontinuous rank indicator or unbounded inverse complement enters the form estimate.

## Physical gain

The scalar normal map uses the entire \(16nk\)-dimensional fiber. It commutes with the full orthogonal normal connection, including at internal degenerations of the small tuple. Hence restoring the physical metric does not spend any part of the negative vertical term to control the horizontal form.

Since \(r<a_k\) and \(a_k^2\le4ke/N\),

\[
\mathcal G_k
\ge\frac32\frac{Nk^2}{a_k^2}\|\psi\|^2
\ge\frac38\frac{N^2k}{e}\|\psi\|^2.
\]

The geometric scalar allowance divided by \(Nk^2/a_k^2\) is bounded by

\[
C\left[\frac{a_k^2}{kG}+\frac{a_k}{k\sqrt G}\right]
\le C\left[\frac eF+\sqrt{\frac eF}\right].
\]

This proves the uniform absorption, including ranks for which the cap is active. The remaining relative kinetic and multiplication terms are paid only after returning to the actual Gibbs state. The proof makes no scalar bound on these positive forms for arbitrary high-energy vectors.

## Coherence and entropy

Each \(U_k\) is one isometry on its whole ordinary source, with no flag or internal-type choice. The canonical inverse gives injectivity within a rank; different strong rank tubes give disjoint images. The assembled partial isometry \(U\) therefore satisfies \(U^*U=1\) on the range of \(f\).

Consequently the map

\[
\psi\longmapsto(b\psi,Uf\psi)
\]

is an isometry into two output slots. Pinching those slots loses at most their binary entropy when the slots are subsequently summed. This proves the entropy bound in (15), even when the two final densities have overlapping support.

The density is never pinched by \(k\). Source and image rank supports are disjoint open sets, so the local differential and multiplication forms have no cross terms between them. This permits the rankwise calculations in (16) while the channel retains off-diagonal coherence. Weighting before the kinetic maximum is essential:

\[
\sum_k\frac{a_k}{\sqrt G}T[f_k\rho_Ef_k]
=\sum_k\frac{w_ka_k}{\sqrt G}T[\chi_k\rho_E\chi_k]
\le4\sqrt{\frac eF}\bigl(\langle T\rangle_{\rho_E}+w_N\bigr).
\]

The multiplication calculation similarly uses \(w_ka_k\le2\sqrt{e/N}\). The negative coefficient becomes \(\sqrt k\), proving the weighted conclusion rather than only an unweighted probability estimate.

## Domain and range

Positive cutoff truncation, compact exhaustion, and the weak-gradient bounds place \(f\psi\) and \(\chi\psi\) in their ordinary open-source Dirichlet domains. The complementary multiplier \(b\) preserves the original ambient form domain. The normal origin has codimension \(16nk>2\) at each fixed rank. Capacity approximation and the ordinary Hardy inequality justify the exact radial identity and its retained inverse-square decrease without requiring physical states to vanish at that origin.

The translated half-density has zero trace at its new inner boundary. The complete form bound, base exhaustion, gauge averaging, and ambient zero extension put its image in the original charged Hamiltonian form domain. No rank-uniform capacity constant is required. Finite actual source moments and the transport bound give finite target means; positive mass and the oscillator heat comparison give finite entropies. These facts justify the pinching, concavity, form traces, and Gibbs variational argument.

The upper range \(F\le4N\) is sufficient for \(a_k\le2\delta<1\); shrinking \(G\) is unnecessary. Under (5), both \(e^3/F\) and \(e^3/N\) vanish, \(F/e\to\infty\), and the quantitative assumptions hold eventually. Every rate in (4) then tends to zero. The constants remain uniform in the original representations and the compact inverse-temperature interval, with the stated dependence on positive mass.

## Coverage

The source proves suppression of the capped strong coarse core. It does not extend that estimate to the remaining annulus of the canonical tube, or prove that low inertia configurations admit a strong coarse representation.

Both deterministic examples pass. The small ball has all inertia eigenvalues below \(e/N\), but the core requires \(R_X^2\ge G\). A commuting tuple belongs to every fixed-rank reducible locus; nearestness would force its normal displacement to vanish. Its large commuting block has a nonzero traceless commuting direction and therefore fails the positive minimum-gap condition.

These examples establish noncoverage, without assigning the omitted sets any positive Gibbs probability. The final scope correctly leaves actual control of the all-low complement, unrestricted growing-charge heat comparison, the complete rank defect, pressure uniqueness, and the prescribed rank, mass, and low-temperature limits unresolved.

## Accepted source

The final source changes only its verification paragraph relative to the audited, clarified version with SHA-256 `cc234b39bc1ca427a581f3a6914ee299166add5a4f3bf3657d826bdd21435d64`. Reconstructing that previous paragraph reproduces this hash exactly. Lacia checked the final provenance against the completed reads reported by the author, root, and both physical collaborators, and against the reviewer's own complete reads. The account accurately distinguishes shared development from separate complete-source verification.

The accepted SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| [Main proof](coarse-tube-gibbs-suppression38.md) | `e111e13690fe8f5e76d341b550c68b9f9f20182ab7e90f7f800d71ddec8f9f68` |
| [Complete coarse geometry and physical transfer](coarse-block-normal-transfer37.md) | `ef38c1e0d674b0f7811bb0f77a186b8852547449e5faaa832a338ec782fd75d9` |
| [Complete actual charged Gibbs energy source](growing-charge-gibbs-energy30.md) | `a80a1dbcf0928a8d23319a060bee6736489d4a49bb7e46f2fda683a0ec8d7c6e` |
| [Inherited word-construction passage](creation-polar-screen29.md) | `b14c72b68fc9c80b8b64b5bcac35e1dd217c06f16c765b5a48ce06675f496f5f` |
| [Inherited Jacobian and radial passage](radial-charge-transfer29.md) | `613df84e9f51eb7d5e244bbe09e9d6d4ae0f298488cc757c651d30f97817cfd7` |
| [Inherited physical and domain passage](shrinking-gap-charge-heat31.md) | `10dc9a392825a4eb978060ff0f36b59a38e1ddb3a42a2d9c55d064e9272930fb` |

The hashes of the inherited passage sources identify their whole files; the audit scope for those three files is the operative passage specified above. No canonical result, status, or journal file is changed by this review.
