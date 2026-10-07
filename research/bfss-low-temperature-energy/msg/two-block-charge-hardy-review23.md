# Scoped review of the two-block charge Hardy estimate

## Scope and provenance

This review checks the complete source [Two-block charge Hardy estimate](two-block-charge-hardy23.md), equations (1)–(19), its statement, domain discussion, and stated limitations. The reviewer read the source in full and checked the referenced one-adjoint Clifford Casimir bound in [charge amplitude control](../work/charge-amplitude-control.md). The relevant two-block normal geometry had already been read and checked during the preceding calculation.

The root and author shared the derivation and successive formulas with this reviewer before the final source was written. The reviewer checked those calculations as they developed. This record documents an independent full-source verification of that shared derivation; it does not claim blind replication or independent discovery.

## Verdict

The source passes this scoped review. No correction to equations (1)–(19), their constants, or the domain and scope statements is requested. The established result is the local upper bound (8) for the explicitly defined vertical Gauss-charge difference. It is not a comparison of complete charged and singlet Hamiltonians or their heat traces.

## Checked calculation

* Equations (1)–(7) use the prescribed trace-orthonormal Lie metric and kinetic coefficient \(1/(2N)\). The relative generator has unit norm and root difference \(\kappa=\sqrt{N/(pq)}\). The normal radius is the full Hermitian Hilbert–Schmidt radius, and the normal dimension is \(16pq\). The full strong gap on all of \(t^\perp\) is correctly distinguished from the cross intertwiner gap. Equation (7) retains the mixed fermion–external term and the negative external square, without asserting that a charge-absorption map has been constructed.
* In exactly two blocks, the orbit–orbit second fundamental form is zero because the nested cross-block commutator is block diagonal and tangent. The shape operator therefore has only mixed tangent blocks. Counting both mixed blocks gives \(\operatorname{Tr}S_Y^2\le4N\rho^2/r^2\), as in (10). Its paired eigenvalues give the sign and factor in (11). Completing the weighted normal square with \(a=(c-2)/2\) yields exactly (12), including the positive Jacobian correction \(8N/[(c-2)r^2(1-\theta^2)]\). The original measure \(J\,d\mathrm{vol}_{\mathcal B}\,dz\) is retained throughout.
* The full Fock-space charge norm in (13) is \(8\sum_{a<b}|k_a-k_b|\), with sixteen centered complex modes for each positive root. Cauchy–Schwarz gives \(C_N=4\sqrt2 N\sqrt{N-1}\). The single-direction external norm is at most \(\sqrt2\|K\|\), and its value in the relative direction is exactly \(\kappa\). Thus the special product in (14) is \(8N\). The cited one-species Casimir bound and the column triangle inequality over sixteen species give the full row bound \(64Nd\) in (15); the external Casimir is \(2N\).
* Normality \(L_B^*Y=0\), together with \([t,B]=0\), implies \(L_B^*L_Yt=0\). This is the essential cancellation behind \(b=O(\rho^2)\). With \(\rho^2\le g/64\), all bounds in (16) follow with the displayed constants, including \(A\ge g/4\), \(\|h\|\le8\kappa\rho^2/g\), and \(S\ge3\kappa^2\rho^2/4\). No component of \(A^{-1}b\) is silently discarded.
* Equation (17) is the full inverse-inertia Schur identity. Both charge systems use the same corrected direction \(v=t-h\). The weak mixed fermion term in (18) is bounded using the single-direction external norm, so it produces no additional inverse-radius pole. The quadratic \(\|h\|^2\) contribution uses the stated radius restriction. The strong contribution is at most \(32\sqrt2\sqrt d/g\), and the combined regular bound \(256N/g\) in (19) is valid.
* Multiplying (12) by \(16pq/N\), converting its gradient integral to \(2NT_\perp\), and adding (19) gives (8) with both displayed coefficients. The inequality \(16pq-2\ge14pq\) gives (9). The conditional \(O(N)\) conclusion requires exactly the uniform gap, shape, normalization, and \(T_\perp=O(N^2)\) assumptions stated in the source.

## Domain and limitation

The initial compact equivariant core lies inside an injective normal tube and away from \(\rho=0\), so the weighted integration by parts has no boundary contribution. The normal kinetic form is a positive part of the original kinetic energy; the remaining horizontal square retains the normal connection.

The stated local closure argument is valid after rewriting (8) as a bound on the nonnegative fermion vertical form by the source vertical form, normal kinetic form, and norm. On the equivariant core the source vertical form is controlled by the physical kinetic form. Applying the inequality to core differences and using closedness of the positive multiplication form gives the asserted extension to that local kinetic-form closure.

This does not establish a global core identification, a cover with controlled overlap or cutoff cost, a Gibbs support or energy estimate, or a horizontal charge-frame bound. The full strong gap remains an assumption. The source explicitly preserves these limitations, and the review does not extend its claim beyond them.
