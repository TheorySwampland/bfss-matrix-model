# Quartic corner moment review

Verdict: PASS for all twenty-five numbered equations of [Quartic corner moment](quartic-corner-moment18.md), read in full. Lacia independently checked the complete proof while deriving the separate spike obstruction. The [entry](../ENTRY.md), [problem](../input/problem.md), and [task](quartic-corner-variance-task18.md) govern the fixed-mass physical statement. No existing file was edited for this review.

## Domain check

The cutoff lemma uses precisely two prior integrabilities: \(f\in L^2(|\psi|^2)\) and \(\nabla f\in L^2(|\psi|^2)\). A locally Lipschitz gauge-invariant function times a smooth radial cutoff is bounded and globally Lipschitz at each fixed cutoff radius. It therefore preserves the separated physical form domain. Its Lipschitz constant need not be uniform in the cutoff radius.

The identity for the compactly supported multiplier follows by testing the weak eigenvalue equation against its square. The potential terms commute with this scalar test; no derivative of the Yukawa matrix is involved. Both weighted gradient terms converge: the direct term by dominated convergence and the cutoff derivative by its explicit \(c/L\) bound times the already finite \(L^2\) norm of \(f\). Applying the same identity to the difference of two cutoffs proves Cauchy convergence in the nonnegative physical \(H\)-form norm. This establishes the unbounded multiplier's form domain before its positive potential energy is used.

The function \(\sqrt V\) is the norm of a quadratic polynomial map and is locally Lipschitz, including its zero set. Its almost-everywhere gradient obeys \(|\nabla\sqrt V|^2\le4NR^2\). On its zero set, every differentiability point is a minimum and has zero derivative. The preexisting eigenstate \(V\) and \(R^2\) moments therefore satisfy the cutoff lemma's hypotheses. This resolves the precise defect of a potential-level cutoff, whose gradient would not be globally bounded in the flat valleys.

Applying the retained-quartic lower form bound only after that domain argument gives
\[
\langle V^2\rangle_\psi
\le(E+C_N)\langle V\rangle_\psi+2\langle R^2\rangle_\psi
\le(E+C_N)^2+\frac{4E}{Nm^2}.
\]
The signs, factors of two, and the omitted nonnegative kinetic and half-mass terms in source (9) are correct. Gibbs averaging gives source (10); no arbitrary-state operator-square inequality has been inserted.

## Spectral and radial check

Integrating the spectral tail at \(2A_\beta/\beta\) yields
\[
\langle H^r\rangle\le r!(2/\beta)^r\sum_{j=0}^r A_\beta^j/j!.
\]
For \(r=4\), the resulting polynomial is exactly the one stated in source (11). Only the heat trace at \(\beta/2\) is needed for each fixed order; the argument does not repeatedly halve the inverse temperature. The uniform \(O(N^{2r})\) scale follows from \(A_\beta=O(N^2)\).

Applying the multiplier lemma to \(R^p\) uses only the two preceding radial moments and gives
\[
M_{p+1}\le a_E M_p+p^2b_NM_{p-1},\qquad
a_E=2E/(Nm^2),\quad b_N=1/(N^2m^2).
\]
The first three iterations are \(M_2\le a_E^2+b_N\), \(M_3\le a_E^3+5a_Eb_N\), and \(M_4\le a_E^4+14a_E^2b_N+9b_N^2\). Thus every coefficient in source (14), including 16, 56, and 9, is correct. Applying the retained-quartic floor to the same justified form vector also proves source (15), in particular \(\langle R^4V\rangle=O(N^4)\).

## Mixed induction check

For \(f=R^pV^{q/2}\), the cross gradient term is \(4pqR^{2p-2}V^q\), because \(X\cdot\nabla V=4V\). Together with the radial derivative this gives precisely \(p(p+4q)\), and the force bound gives the second coefficient \(4q^2N\) in source (16). The positive-set interpretation and omission of zero-coefficient terms avoid negative-power expressions at the zero sets.

The derivative moment indices are \((p-1,q)\) and \((p+1,q-1)\), of total index \(p+q-1\) and \(p+q\). Consequently the complete preceding index layer supplies both integrabilities needed by the cutoff lemma. The two positive lower bounds then yield every moment of the next layer. This is a noncircular induction, including the cases \(p=0\) and \(q=0\).

The envelope \(M_{p,q}\le B_{p+q}N^{-p}(E+C_N+1)^{p+q}\) is consistent with both recurrences. The derivative coefficients satisfy
\[
\frac{p(p+4q)}2+2q^2=\frac{(p+2q)^2}{2}\le2(p+q)^2.
\]
The second derivative-moment contribution has an additional favorable factor \(1/[N(E+C_N+1)]\) relative to the next-layer envelope. The constants in source (19) therefore suffice. Spectral averaging gives \(\langle R^{2p}V^q\rangle=O(N^{p+2q})\) for each fixed pair, as claimed.

## Consequence and scope check

For \(N\ge3\), the ratio \(N^2/[2(N^2-4)]\) is at most \(9/10\). Hence the stated bounds for \(W^2\) and \(VW\) follow from the proved radial and mixed moments. Hilbert–Schmidt Cauchy–Schwarz gives \(\operatorname{Tr}K^2\le R^2\|\nabla V\|^2\le16NR^4V\); the resulting original-Gibbs scale is only \(O(N^5)\), which does not close the required \(O(N^4)\) tensor correlation.

The label consequence is derived after the moment theorem, without circular use of the instrument. Gaussian rounding gives \(\mathbb E s^2\le3\langle V^2\rangle/w^2+15/4=O(N^{3/2})\), hence \(\mathbb E v_s^2=O(N^4)\). Preservation of scalar multiplication moments proves the actual branch conclusion. For the chosen references, source (25) uses their own already established centered pin moment. Its first term is \(O(N^3)\), the raw-center term is \(O(N^4)\), and the translated-center square contributes only \(O(N^3)\). The final \(O(N^4)\) bound is valid.

All source claims remain fixed-positive-mass statements on a compact positive inverse-temperature interval. The proof improves available actual scalar moments without proving the tensor correlation, corner-potential pin transport, or a thermodynamic limit. These limitations are retained accurately.
