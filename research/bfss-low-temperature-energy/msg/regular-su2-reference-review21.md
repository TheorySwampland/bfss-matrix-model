# Regular SU(2) reference review

Lacia read all ten equations and the complete [derivation](regular-su2-reference21.md), using the established physical tensor-color map, local singlet Yukawa compression, and actual Gibbs moment bounds. The root contributed the common-occupation representation construction and checked the author's completed proof separately. This is the sole focused review of this compact continuation; it does not re-audit the inherited estimates.

The derivation passes within its stated subgroup scope.

| Equation | Check | Result |
| --- | --- | --- |
| (1) | Ambient rotation generator, product covariances, fermion signs, and actual Casimir moment | Pass |
| (2) | Common occupation, sufficient multiplicity, and independence of polynomial intertwiners | Pass |
| (3) | Reference normalization, dimension sum, and character coefficient | Pass |
| (4) | Full subgroup Haar integral, compressed source Gram, and actual Casimir tail | Pass |
| (5) | Normalized filtered state, true success probability, and auxiliary support | Pass |
| (6) | Subgroup invariance, local physical compression, and complete Yukawa square bound | Pass |
| (7) | Auxiliary cancellation, exact expectation formula, and trace Cauchy inequality | Pass |
| (8)–(9) | Normalization error, rank order, and sign of the Yukawa deficit | Pass |
| (10) | Oscillator intertwining, additive quadratic shift, and limits of that identity | Pass |

The bosonic Casimir estimate avoids a mixed position–momentum stationarity assumption. Each of the two bilinears between independent copies has square mean \(r_2p_2/(9d)\); the quadratic-form triangle inequality supplies the stated factor four. The Majorana rotation generator has square mean \(16d/4=4d\). Mixed terms vanish by the separate fermion parity of each physical Gibbs factor. Thus only the already controlled radius and kinetic means are needed. The ambient source action and the physical inclusion remain distinct throughout.

For the common-number construction, \(Q=6J+6\) and the chosen parity give \(r_j\ge2j\) for every \(j\le J\). The determinant factor is an invariant nonzero polynomial. Cancelling that common factor in a proposed linear relation and varying \(u\cdot u\) and \(v\cdot v\) independently proves that all \(2j+1\) harmonic-polynomial coefficients vanish. Schur's lemma therefore gives a positive multiplicity Gram matrix, whose orthonormalization preserves occupation and representation type. The normalization in (3) follows from summing \(d_j^2\), not \(d_j\). Haar integration of \(d_j\operatorname{char}_j\) is the spin-\(j\) central projector; the characters are real. Compressing only after that integral proves (4) without commuting an ambient spin projector through the independent source singlet projection.

The source-only Yukawa operator is invariant under this continuous subgroup, which is the decisive feature in (7). Its square is bounded by pointwise compression of the complete target square; the radius factor \(1/2\) comes from the actual Pauli dilation. Terms omitted from this operator have zero expectation because the subgroup preserves both auxiliary occupation and the exterior vacuum. In particular, the possible term containing one source boson and two auxiliary fermions has a zero color coefficient, rather than merely being assumed to have odd parity. The Hilbert–Schmidt pairing of \(\mathcal OE\sqrt\rho\) with \((I-P_J)E\sqrt\rho\) then gives the tail estimate directly. No unproved weighted Casimir moment enters.

The actual projection probability is \(a_J/\mathcal D_J\). A small defect of the scaled Gram does not make this probability tend to one. The estimate in (8) concerns the explicitly normalized subgroup-filtered state and does not describe the global polar map. Equation (10) supplies an additive auxiliary term only; filtering can still change the source quadratic expectation. The proof correctly makes no entropy or quartic claim. Subsequent full \(SU(2n)\) projection need not preserve the auxiliary number or vacuum and is outside all the cancellation arguments used here.

All ten equations, the domain qualifications, and the complete scope paragraph were checked on 2026-10-07. No mathematical correction is required.
