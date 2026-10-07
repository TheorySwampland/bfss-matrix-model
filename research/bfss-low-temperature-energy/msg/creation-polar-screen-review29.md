# Creation polar screen review

Lacia read every paragraph and all fourteen numbered displays of the final [creation polar screen](creation-polar-screen29.md). The verdict is **PASS**. The tree witness, homogeneous covariant frame, injective number-block polar map, quadratic domain transport, entropy accounting, carrier cancellation, and physical \(SU(2)\) CCR test are correct. No mathematical correction remains.

This is the sole consolidated full-source review. Its author participated in developing the creation-row construction and the tree witness, with a focused collaborator checking that construction. The parent investigator derived the interaction accounting, and root also read the entire source. This review records shared development followed by complete verification, not blind independent discovery. The [entry](../ENTRY.md), [problem](../input/problem.md), [charged pointwise obstruction](charged-inertia-form28.md), and [earlier nonlocal projection](../work/nonlocal-singlet-projection.md) were read. The carrier convention was additionally checked against [complete defect rank comparison, (22)–(23)](../work/complete-defect-rank-comparison.md).

The reviewed source has SHA256:

    b14c72b68fc9c80b8b64b5bcac35e1dd217c06f16c765b5a48ce06675f496f5f

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The annihilation and creation coefficients are those of mass \(N\), frequency \(m\). Their number operator gives exactly the prescribed kinetic-plus-mass Hamiltonian and zero-point constant \(9dm/2\). The physical source and target retain the complete fermion fiber. | Pass |
| (2) | A downward root-path word sends \(e_1\) to \(e_u\); its reversed upward counterpart, after multiplication by \(E_{11}\), selects \(e_v\). Their product is \(E_{uv}\). The binary-tree depth is \(\lfloor\log_2N\rfloor\), giving the two degree bounds. | Pass |
| (3) | Traceless projected word values span \(\mathfrak{sl}_N\) at the witness. Tensoring and applying the equivariant surjection spans \(E^*\). Selecting \(J=\dim E\) independent values gives a nonzero determinant and retains homogeneity and the stated maximum degree. | Pass |
| (4) | The bilinear dual pairing and covariance give a singlet in each output row. Creation multiplication raises number by the row degree. The ancillary energies are nonnegative. No holomorphic variable is conjugated. | Pass |
| (5) | Each row has number \(\ell+d_j\); adding its ancillary energy makes the total eigenvalue independent of \(j\). Generic full rank makes every nonzero finite source block Gram matrix strictly positive. | Pass |
| (6) | Each finite block polar map is an isometry. Different number blocks have orthogonal output ranges, so their direct sum is a bounded full isometry despite possible small Gram eigenvalues. | Pass |
| (7) | The exact block eigenvalue relation gives the displayed intertwining. The spectral theorem extends it to the operator domain and the corresponding quadratic-form statement. Its allowance is \(mD\), without a hidden rank-dependent scalar. | Pass |
| (8) | Isometry preserves entropy. The finite label factor gives the stated conditional-entropy loss. Taking the expectation of (7) yields the exact ancillary subtraction and hence the quadratic-energy upper bound. | Pass |
| (9) | The finite-block expression is the exact transported interaction, including both Gram inverse factors. The original quartic and signed Yukawa terms remain present. Their number changes are at most four and one. | Pass |
| (10) | Substituting \(D(\rho\Vert\Gamma_E)=-S(\rho)+\beta\operatorname{Tr}\rho H_E+\log Z_E\) and the energy relation gives every sign, including the negative ancillary term and positive conditional label entropy. | Pass |
| (11) | The singlet variational principle gives the first inequality. The bound \(S(\mathrm{label}\mid\mathrm{system})\le\log J=\log d_E\) and ancillary positivity give the second. The actual source relative entropy is retained with exactly the displayed negative sign on the left. | Pass |
| (12) | CCR gives \(G_{ab}=\sum_j a_{ja}a_{jb}^\dagger=3\delta_{ab}+\sum_j a_{jb}^\dagger a_{ja}\). Summing the polynomial derivatives gives \(3I_E\). The normal-ordered carrier matrix need not be positive. | Pass |
| (13) | Each \(\eta_c\) is normalized, has even fermion parity, and transforms as the adjoint. The six nonzero epsilon terms are orthogonal, giving norm one. The invariant epsilon tensor proves exact physical support. | Pass |
| (14) | On this one-boson state the normal-ordered part of \(G\) swaps the bosonic and external colors. Their epsilon coupling is antisymmetric, so its eigenvalue is \(-1\), giving \(G\Psi=2\Psi\). The derivative sum is \(3\), while \(D\|\mathsf T_E\Psi\|^2=2\). | Pass |

## Frame and domain audit

The complex tree tuple is a valid algebraic witness for Bargmann polynomials; it is not being used as a physical Hermitian configuration. Each matrix unit is a linear combination of two pure words. Applying the traceless projection preserves the homogeneity of each separate word. Consequently the selected \(J\) rows require neither an additional homogenization variable nor extra labels.

The determinant in (3) is nonzero at the explicit witness. If the creation row annihilates a Bargmann section, invertibility on a nonempty open set makes every coefficient in the complete fermion fiber vanish there. Holomorphic uniqueness then makes the section zero. This proves injectivity before physical restriction as well as on the physical source. It does not require a lower bound for the determinant on typical configurations.

The union of physical finite-number spaces is dense because gauge transformations commute with bosonic number. Each number space is finite dimensional after including the finite fermion and carrier factors. The block definition of \(U\) therefore avoids all uniform inverse-Gram and unbounded-polar-domain assumptions. Its exact total oscillator eigenvalue on each source block proves the claimed quadratic-form extension. The map changes the source wavefunction nonlocally in Schrödinger coordinates, so the external-carrier pointwise-isometry obstruction does not apply.

Finite quadratic energy is the standing hypothesis for the entropy and energy extension in this section. The oscillator Gibbs trace, with the finite fermion, carrier, and label dimensions, bounds all relevant entropies. For the interacting identities, a finite source oscillator range gives a finite target oscillator range and finite expectations of the original polynomial interactions. Formula (9) is therefore valid with all cross-block matrix elements retained. Extending it to an unrestricted input additionally requires separately finite original and transported interaction forms. The source explicitly does not infer quartic integrability from finite quadratic mean alone.

The complete fermion fiber is retained throughout. Creation rows act on the bosonic and external factors, and their polar construction does not discard fermion modes or impose a fermion vacuum. The even state in (13) is a legitimate particular test vector in this full space.

## Thermal accounting audit

Write \(F_s(\sigma)=S(\sigma)-\beta\operatorname{Tr}\sigma H_s\). The exact identity (10) has the form
\[
\log Z_E-F_s(\sigma)
=D(\rho\Vert\Gamma_E)+\beta mD-\beta\operatorname{Tr}\tau A_{\rm anc}
+\beta\operatorname{Tr}\rho\Delta\mathcal V
+S(\mathrm{label}\mid\mathrm{system})_\tau.
\]
Since \(F_s(\sigma)\le\log Z_s\), subtracting \(D(\rho\Vert\Gamma_E)+\log d_E\) gives precisely the first line of (11). The inequality direction is correct. Since \(J=d_E\), the worst possible label entropy cancels the carrier logarithm already present in \(\log[Z_E/(d_EZ_s)]\). For a general actual sector state, its relative entropy must remain in this inequality; treating that state as Gibbs would change the left side without justification.

The canonical comparison uses this same carrier normalization explicitly in its equation (22), which feeds its retained rank inequality (23). The new bound controls this particular charged heat-minus-relative-entropy combination, subject to its explicit signed interaction cost. It does not estimate other terms of the complete rank comparison. Sector averaging is correctly conditioned on integrability; finite oscillator compression retains its own relative entropy rather than asserting that the compression is an interacting Gibbs state.

For \(q=O(N)\), the degree allowance is \(O(N\log N)\); for \(\log\dim E=O(N)\), the raw label entropy allowance is \(O(N)\). These conclusions concern fixed positive \(m\). The construction preserves the quadratic sum, not its kinetic and mass summands individually.

## CCR and scope audit

In the \(SU(2)\) example, the three linear rows are generically independent and belong to the same covariant frame class. On the one-boson sector occupied in (13), the operator with matrix entries \(\sum_j a_{jb}^\dagger a_{ja}\) exchanges the bosonic color and the external color. The epsilon tensor changes sign under that exchange while the fermionic adjoint factor remains fixed. This proves the eigenvalue calculation directly in the physical even sector, with the original trace-orthonormal color normalization.

Thus the example disproves the direct scalar derivative inequality with its exact scalar coefficient \(D\). It does not exclude a larger estimate with useful dependence on degree or rank. A fixed-rank example also supplies no extensive large-rank lower bound for the transported interaction.

The final scope is accurate: the source establishes a full same-rank isometry, exact quadratic transport, and the actual-state inequality with carrier cancellation. An upper bound on the original quartic-plus-Yukawa transport, and unrestricted actual-state integrability, remain unproved. No high-charge interacting heat theorem, rank amplification, combined leading rank-defect estimate, or prescribed thermal limit follows from the result. This review changes no canonical source, status record, or commit.
