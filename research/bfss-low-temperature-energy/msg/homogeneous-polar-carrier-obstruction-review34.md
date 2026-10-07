# Homogeneous polar carrier obstruction review

Lacia read every paragraph, all 11 numbered displays, and the additional inline formulas of the final [homogeneous polar carrier obstruction](homogeneous-polar-carrier-obstruction34.md). The verdict is **PASS**. The exact reducing blocks, normalized polar limits, three commutator bounds, finite-parameter counterexamples, carrier average, and stated scope are correct. No mathematical or prose correction was required.

This is the sole consolidated full-source review. The source author proposed the carrier family and reducing block; the reviewer independently checked those formulas, the polar limit, both creator orientations, and the carrier average during development, then read the complete assembled source. Root also read the complete source and checked the derivations. The provenance is shared development followed by complete verification. The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the unchanged research scope; the previously audited [creation polar screen](creation-polar-screen29.md) supplies the motivation, not an assumption needed for this self-contained oscillator counterexample.

The final provenance-only change was read. The frozen source SHA256 is

    cf81ce26d6a61632845d06d8f7e2d1d3a61e862bdd934722bfd6c858cb900448

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | Both summands raise the total boson number by one. The upper-shift carrier convention gives exactly the stated degree-one symbol. | Pass |
| (2) | The determinant argument proves injectivity on every finite number sector. The strictly positive finite Gram matrix therefore gives an exact isometric polar map, and their direct sum is an isometry. | Pass |
| (3) | The annihilator column, creator column, and literal creator row are distinct positive quadratic forms. Their finite-core definitions are valid without assuming bounded commutators. | Pass |
| (4) | The source and target occupations are nonnegative for precisely the indicated indices and have numbers \(r-1\) and \(r\). | Pass |
| (5) | Both oscillator square-root factors and carrier indices are correct. At the two endpoints the extra terms vanish, including when \(r<L\). This proves the paired reduction, not merely an invariant source subspace. | Pass |
| (6) | The exact block is square upper-bidiagonal with the displayed positive determinant. Its full Gram normalization is retained. | Pass |
| (7) | Compactness of finite-dimensional polar unitaries and \(W|S|=S\) fix columns \(2,\ldots,r\). The determinant fixes the remaining cyclic phase. The argument includes \(r=1\). | Pass |
| (8) | Applying the two exact adjacent polar blocks gives annihilator squared norms tending to \(L\) and \(L-1\), hence total expectation \(2L-1\). | Pass |
| (9) | The lower-number block has size \(L-1\). The two creator terms have different carrier components and squared norms \(1\) and \(L-1\), giving exactly \(L\). | Pass |
| (10) | The normalized target vector is on the common core. Positivity of the other row summand and Cauchy–Schwarz give the literal creator-row lower bound without interchanging row and column. | Pass |
| (11) | On every carrier \(j\ge2\), the leading polar map is the direct second-mode shift. The indicated expectations and normalized average follow, and \((L-1)(\sqrt L-\sqrt{L-1})^2\le1\) gives the stated upper bound. | Pass |

## Reduction and domain audit

Injectivity is needed only sector by sector. A homogeneous number sector consists of vector-valued polynomials, so invertibility of the symbol on \(z_1\ne0\) proves the claim by the polynomial identity principle. Each inverse Gram matrix in (2) is consequently well-defined. The direct-sum polar isometry does not require their inverse norms to be uniformly bounded.

The source and target spans in (4) are a reducing pair because both lines of (5) hold. In particular, no other source vector contributes to the specified target span through the adjoint. When \(r<L\), a possible carrier \(e_{r+1}\) term in \(M_\kappa^*g_r^{(r)}\) is killed by its zero second-mode occupation. This verifies the square lower-number block used in the creator witness and excludes an omitted rectangular output.

The polar limit is taken at fixed finite block size. Along a convergent subsequence, continuity of the positive square root gives \(W|S|=S\). The nonzero weighted-shift singular values determine its polar action on columns \(2,\ldots,r\); unitarity and determinant \(+1\) then determine column one uniquely. For \(r=1\), the block is the positive scalar \(1\), so the same formula holds directly. This proves convergence of the whole sequence on the specified finite blocks.

All source vectors, their polar images, and all vectors obtained by the displayed creators, annihilators, and adjoints lie in finitely many number sectors. The algebraic finite-number space is therefore a valid common core for every calculation. The positive-form witnesses remain meaningful if a global commutator is unbounded. No global operator-norm convergence, uniform inverse-Gram estimate, or artificial oscillator truncation is used.

## Commutator and quantifier audit

The annihilator and creator calculations use the exact polar operators at finite \(\kappa\), followed by finite-block limits. For any proposed coefficient- and carrier-dimension-independent constant, one first chooses \(L\) large and then chooses a finite \(\kappa\) so that the relevant expectation exceeds that constant. The singular limiting multiplier is not itself used as the counterexample. Since the homogeneous degree remains \(D=1\), the construction disproves all three asserted universal degree-only bounds for general matrix multipliers.

The source also handles the row orientation correctly. On the finite core, creation invariance of the multiplier image implies \(C_i=U_\kappa B_i^*U_\kappa\). Therefore an annihilator-column bound would imply the literal creator-row bound after inserting the range projection \(U_\kappa U_\kappa^*\le I\). It does not imply the creator-column bound. The direct calculation (9) verifies the latter, while the target test vector in (10) separately verifies the former.

## Carrier average and scope

For \(j\ge2\), the leading operator \(a_2^\dagger\otimes J\) has no kernel on the carrier-\(j\) subspace. Its finite-sector polar action is the normalized second-mode creation shift. This gives (11) on the fixed bosonic vector and its annihilated vector. The normalized carrier average remains bounded in this coefficient limit even though the exceptional carrier expectation grows. The source correctly restricts this statement to that witness and that limit; it proves no general normalized-trace estimate or bound on correlated states.

The example is a matrix multiplier with a general auxiliary carrier. It does not resolve the scalar polar inequality, furnish a covariant BFSS counterexample, or control the original quartic and signed Yukawa transport. The source accurately leaves actual charged heat comparison, the rank defect, and the prescribed limits unresolved.

The frozen source needs no further correction. Only this review file was added by the reviewer; no canonical result, status record, or commit was changed.
