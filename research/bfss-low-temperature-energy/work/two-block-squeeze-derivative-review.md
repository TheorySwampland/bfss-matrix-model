# Two-block squeeze derivative review

The complete [derivative source](two-block-squeeze-derivative.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The audit also checked the geometric and Clifford inputs against [canonical connection comparison](two-block-canonical-connection.md), [normal quadratic comparison](block-normal-quadratic.md), and the [covariant kinetic source](two-block-covariant-kinetic.md).

**Verdict: passed.** All twenty-five numbered equations are consistent. The source proves both row and column bounds \(9N/r_0^2\), the Clifford contraction \(7\sqrt N/r_0\), and the physical operator-cone row \(720a_Y/r_0\), for the actual compressed Hessian in the radial Kato frame. No mathematical correction was required.

The algebra was independently rederived from the detailed formulas before the source was written. This review then checked the complete final document, including its real normalization, fractional-power ordering, residual equivariance, and fixed-center scope.

## Real normalization and frame

The full real cross-matrix Hilbert–Schmidt norm is \(\sqrt2\) times the rectangular complex Hilbert–Schmidt norm. The same factor occurs in both orbit and normal coordinates, so the singular values and adjoint relations used for \(L_X\) are unchanged. Internal basis vectors retain their prescribed full block Hilbert–Schmidt normalization. In particular, the rectangular internal Casimir is bounded by \(N\), not by \(2N\).

The physical Hessian is \(Q^*\mathcal H Q\), with the full curvature term \(2\mathscr C\). The numerical bound in (7) follows from
\[
2(3/32)+(3/32)^2+128/64^2
=\frac{233}{1024}<\frac14.
\]
Thus both ends of the Hilbert-space spectral interval are valid.

Differentiating normality and \(Q^*Q=I\) gives the two terms in (8). Their ranges are orthogonal for the column sum. This proves the smaller column bound in (9); the row sum instead uses Minkowski and the separate \(9N/\rho^2\) and \(144Na^2/\rho^4\) estimates. The source correctly uses the weaker common bound \(16N/r_0^2\) when a later calculation needs both orientations.

The Clifford contraction commutes through all geometric matrices. Its adjoint has the same norm. The existing bounds \(6\sqrt N/\rho\) and \(36a\sqrt N/\rho^2\) give the displayed constant \(8\) with a strict margin.

## Hilbert-space derivative

For the derivative of \(S=\sum_I D_I^2\), the center term costs \(2r_0\sqrt N\). Each of the two internal products contributes \(6a\sqrt N\): square and sum the color insertion using \(\sum_bJ_b^2\le N I\), and then sum the nine spatial components. This verifies the coefficient \(12\).

Equation (11) contains both curvature derivative terms with the correct indices and signs. For its first term, splitting the commutator costs \(4\sqrt p\,a\sqrt N\) before the repeated output index is summed; that repetition contributes \(\sqrt p\), giving \(4p a\sqrt N\). The second term costs \(4\sqrt p\,a\sqrt N\). At \(p=9\), the sum is \(48a\sqrt N\), and the physical factor \(2\mathscr C\) doubles it to \(96a\sqrt N\). Hence \(12+96=108\), as in (12).

The scalar part \(r_0^2Q^*Q\) differentiates to zero because the center is fixed. This cancellation is essential in (13); differentiating the two frame factors while retaining an uncancelled \(r_0^2\) term would give a weaker bound. The three remaining contributions have row and column norms at most \(1,4,1\) times \(r_0\sqrt N\), proving \(36Nr_0^2\).

## Clifford derivative

For one fixed spatial index, the left and right fundamental-color Clifford estimates give \(\|M_I\|\le2\sqrt N\). The center linear combination is one normalized Majorana species, so it costs \(4r_0\sqrt N\), without an additional sum over nine directions.

The internal anticommutators cost \(72a\sqrt N\). Every off-diagonal spatial entry of the contracted curvature derivative has norm at most \(16a\sqrt N\), while the diagonal cancels exactly. The scalar Schur row and column bounds therefore cost \(8\cdot16=128\), doubled to \(256\) for the physical curvature term. This verifies the coefficient \(328\).

The frame derivatives each cost \(2r_0\sqrt N\), so the final bound \(14r_0\sqrt N\) in (15) is valid. All of these are operator estimates on the full internal Clifford space; no choice of a fermion vacuum is used.

## Fractional-power ordering

Equation (16) is the differentiated resolvent representation of the negative quarter power, followed by left multiplication by \(\mathcal K^{1/4}\). Its order is correct. The derivative \(\partial_i\mathcal K\) need not commute with any resolvent, and the proof never assumes that it does.

The scalar integral in (17) is the derivative bound for \(x^{-1/4}\) at the lower spectral edge, multiplied by the upper-edge bound for \(\mathcal K^{1/4}\). It is strictly less than \(1/(2r_0^2)\).

Applying Minkowski to both operator orientations gives
\[
36Nr_0^2\left(\frac1{2r_0^2}\right)^2
=\frac{9N}{r_0^2}.
\]
Moving the fixed internal Clifford coefficients through the common resolvent factors instead gives
\[
14r_0\sqrt N\frac1{2r_0^2}
=\frac{7\sqrt N}{r_0}.
\]
The source records both orientations because the squeeze logarithmic derivative is generally nonnormal.

## Physical operator cone

The row-column norm in (18) is invariant under spatial orthogonal changes, and the center-normal spatial projection is contractive in it. This last property justifies using \(Q^*=P_0U^{-1}\) without an additional dimension-dependent projection bound.

The safe curvature constant \(192a^2\) is appropriate for this norm. It follows by estimating the eight off-diagonal outputs componentwise and converting the maximum component to the nine-tuple norm. The total perturbation is
\[
\frac{201+48}{1024}r_0^2
=\frac{249}{1024}r_0^2<\frac14r_0^2.
\]
Combined with the Kato bounds on \(Q\) and \(Q^*\), it gives the claimed normalized Hessian perturbation below \(3/4\).

The Neumann resolvent bound follows in this Banach norm even though the norm is not Hilbertian. The absolute binomial sums in (20) are correct for both signs of the quarter power. Hence both the squeeze and its inverse preserve the row-column norm with factor at most two.

For (21), the tangent term costs \(2/\rho\), and the normal connection contributes \(30a/r_0^2\), times the physical row-column norm. Their sum is less than \(3/r_0\). For (22), the tangent term uses \(S^{-1}L_X^*\) in operator norm, while the normal term uses \(QQ^*=P\); this gives the stated \(2(1+\delta)/(g_1r_0)+75a/r_0^2<4/r_0\).

The direct Hessian derivative in (23) has three contributions: \(4r_0\) from the scalar center, \(24a\) from internal anticommutators, and \(144a\) from the differentiated physical curvature. The estimate
\[
\|([H,Y_I])_I\|_{\rm HS}
\le2\|Y\|_{\rm rc}\|H\|_{\rm HS}
\]
is valid in the full real normalization, including different left and right blocks. It prevents a color-dimension factor.

The three terms of (13) then cost \(2,14,3/2\) times \(r_0\), proving the conservative constant \(20\). In the final resolvent integral, applying the right factor in row-column norm and the left factors in Hilbert operator norm is legitimate. Even replacing both lower scales by \(r_0^2/4\) leaves a scalar majorant below \(3/r_0^2\). This proves the constant \(60\), and the conversion
\[
z=T^{-1}Q^*Y,\qquad
\|z\|_{\rm rc}\le4\|Y\|_{\rm rc}\le12a_Y
\]
gives \(720\).

## Scope

The cap \(a\) and center parameter are fixed during the internal differentiations. The source makes no assertion about center derivatives. Residual block conjugation commutes with the algebraic operations, the Kato construction, and positive functional calculus, so the squeeze is equivariant.

The source does not identify the anisotropic excitation operator with a scalar oscillator of identical spectrum. It supplies derivative estimates for the unitary transformation that identifies their Gaussian vacua; the accompanying [bosonic squeeze proof](two-block-bosonic-squeeze.md) retains the actual frequencies in the transformed excitation operator.

These results are compatible with all fast states and residual charge sectors. They do not by themselves supply a projected heat bound, a global collision cover, or any prescribed thermal limit.
