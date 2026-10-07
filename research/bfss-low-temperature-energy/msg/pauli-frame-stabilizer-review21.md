# Pauli frame stabilizer review

Lacia read the complete [ten-display derivation](pauli-frame-stabilizer21.md), the [specified two-boson frame](pauli-bosonic-frame20.md), and the relevant canonical [Pauli selection theorem](../work/pauli-polar-selection.md). The full [entry](../ENTRY.md) and [problem](../input/problem.md) were already read in this research thread. The scalar heat bound, physical supercharacter identity, and finite-energy domain estimates are established dependencies. This is the single focused review of the new stabilizer argument.

The derivation passes. The following checks cover every display.

| Display | Check | Result |
| --- | --- | --- |
| (1) | Normalized quadratic insertion, adjoint order, and finite-sector meaning | Pass |
| (2)–(3) | Actual special-unitary element, adjoint rotation, and exact auxiliary phase | Pass |
| (4)–(6) | Graded source implementation, involution, initial-support restriction, and Yukawa-sum compression | Pass |
| (7)–(8) | Commuting full physical comparator, trace zero, conditional normalization, and exact relative entropy | Pass |
| (9) | Inherited mass/temperature range, extensive constant, and actual finite-cutoff normalization | Pass |
| (10) | Complete auxiliary exterior action and unchanged reference replacement | Pass |

The matrix in (2) is a proper rotation: it is minus the exchange of axes 2 and 3 and has determinant one. Its lift is \(i(\sigma_2-\sigma_3)/\sqrt2\), which has determinant one; therefore its tensor extension belongs to \(SU(2n)\). The two minus signs in every quadratic creation monomial cancel. The first two frame vectors are fixed and the last two are exchanged, so the real equal superposition is fixed exactly.

The source implementation must include the graded fermion swap as stated. It conjugates an even operator in copy 2 to the corresponding operator in copy 3 without another sign. Since \(R_1R_2R_3\) commutes with that swap, \(\mathscr D\) is a self-adjoint involution. Thus \(T_\chi\mathscr D=T_\chi\) removes its minus sector from the initial polar support. The resulting compression kills \(F_n^1\) and \(F_n^2+F_n^3\). It need not kill the last two summands separately; the draft preserves this distinction.

For the comparator, both swapped states are the same even density matrix \(\gamma_B\), and each commutes with \(R\). The trace with \(\mathscr D\) factors off the independent copy-1 factor \(\operatorname{Tr}(\gamma_B R)=0\). Any graded-swap convention in the remaining trace therefore leaves the conclusion unchanged. Its absolute value is finite because the remaining operator is a unitary times a density matrix. The conditional comparator consequently has weight \(1/2\), giving the positive \(\log2\) term in (8).

The first bound in (9) uses \(\beta\ge c_b^{-1}\), as stated immediately after the display. Under the stronger displayed conditions, the bracket is at least \(\beta c_b/2\). Multiplying by \(3n^2\) gives \(3\beta c_bM^2/8\). The fixed positive mass and finite oscillator range justify the selected state's separate energy expectations; the nonzero vacuum image ensures every stated finite cutoff can be normalized.

For the enlarged auxiliary fermion space, the exterior action \(V_F(h)\) squares to the identity because the adjoint action of \(h\) does. The source involution tensored with this action still reverses the same Yukawa sum. The maximally mixed auxiliary reference commutes with it, while the already vanishing source trace again gives conditional weight \(1/2\). No auxiliary dimension term survives the difference of reference logarithms.

The scope statements are essential and correct. Unequal phases on the exchanged frame vectors remove this particular stabilizer while leaving the Klein-frame overlaps unchanged. Finite ambient \(SU(2)\) spin by itself does not place the source polar support in a finite-spin subspace: the independent source singlet projection does not commute with general copy rotations. Finally, an extensive source-selection cost alone does not determine the combined cost, because the transported target interaction remains uncontrolled.

All ten displays, accompanying paragraphs, and the scope qualification were checked on 2026-10-07. No mathematical correction is required.
