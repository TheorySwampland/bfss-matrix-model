# Ordered bosonic squeeze review

Lacia independently checked the [ordered bosonic squeeze source](ordered-bosonic-squeeze.md), including the complete baseline derivation, the charged frozen refinement, the row/column Riccati extension, and the resulting physical squeeze constant. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The checked inputs are the [live curl comparison](ordered-live-curl-comparison.md), [Gaussian precision calculation](ordered-gaussian-fisher.md), [complete child supersquare](coherent-curvature-form.md), and the earlier [bosonic squeeze](two-block-bosonic-squeeze.md).

**Verdict: passed.** The arbitrary-box estimate is uniform when the smaller block rank is bounded. Under the additional transverse-size condition \(b\le[32(a+1)]^{-1}\), its excitation coefficient is independent of both block ranks. The charged frozen excitation controls the reference number with coefficient \(\gamma_b=(1+b^2)^{-1/2}\). These statements concern the stated local forms and their actual Dirichlet domains.

The independent audit first checked every claim in the [dressing derivation](../msg/live-boson-dressing18.md) and the [row/column derivation](../msg/live-boson-rc18.md). A separate checker also verified the all-state connection estimate and joint closure; another independently checked all directional and fractional derivatives in the row/column argument.

The final canonical source was then checked against both audited derivations. All 42 main displays and all 26 row/column displays are unchanged, with the latter equation tags relabeled consistently. Equations (1)–(31) and (R1)–(R18), their cross-references, the physical normalization, and all relative file links passed this final transcription check.

## Exact squeeze

The physical real half-density is \(\det_{\mathbb R}(S)^{1/2}\), with \(S=\sqrt r\,A^{-1/2}\). Since \(AS=rS^{-1}\), conjugation sends the actual annihilation column to \(S^{-1}b_0\). Consequently the transformed excitation is exactly

\[
a_0^*\mathcal L a_0,\qquad \mathcal L=A^{1/2}GA^{1/2}.
\]

The two Gram matrices \(\mathcal L\) and \(\Omega=G^{1/2}AG^{1/2}\) have identical spectra. The bounds \(rI\le\Omega\le k\sqrt g\,rI\) therefore give the stated two-sided reference-number comparison. This proves preservation of the reference occupation grading on the entire fast bosonic space.

Residual covariance passes through positive functional calculus and the real determinant. The reference vacuum is residual trivial. The transformed cap remains exactly \(\rho(Sz)\le L/\sqrt r\). Only the weaker Hilbert--Schmidt consequence \(|z|^2\le2kqL^2/r\) follows from the arbitrary-box spectral estimates alone.

## Complete derivative

Including the axial and relative-center derivatives gives the curl column sum \(8NI\). The curl row bound stays \(2NI\): the new axial output lies in the eight axial rows, disjoint from the transverse curl rows. Thus the coefficient \(\sqrt2+\sqrt8\) is correct.

The axial derivative of \(M=De^{-1}\) has the required order \(-MT_ae^{-1}\). Summing its two orientations gives the added squared constants \(b^2\) in the derivative column and \(b^2\) in the adjoint column. This verifies the constants \(\sqrt{8+b^2}\), \(\sqrt g\), and the stated Riccati coefficient \(c_9\). Self-adjointness of each \(\partial_iA\) supplies the corresponding row bound without a scalar sum of operator norms.

For fixed supercharge index, the slow coefficients satisfy the asserted CAR. The relative-center contribution to \(M_I^2\) is \(N/(2pq)\); it anticommutes with both child-traceless contributions. The bound \(\|M_I\|\le2\sqrt N\) therefore includes rank-one children. The contracted curl has squared norm at most \(4N+56N=60N\), giving the stated \(c_{\rm Cl}\) after Riccati inversion.

The ordered negative-half-power derivative and its scalar majorant are correct. Applying the same resolvent formula to both operator orientations and the Clifford contraction proves the constants \(\lambda\) and \(\mu\). The separate directional bound \(d_A=k^2\sqrt g(2+\sqrt2b)\) is valid in the physical block normalization.

## All-state connection and closure

Direct differentiation gives \(T_i=-S^{-1}\partial_iS\) and the half-density generator \((T_i z)\cdot\nabla_z+\tfrac12\operatorname{Tr}_{\mathbb R}T_i\). Its anti-Hermitian property does not require \(T_i\) to be skew.

The exact annihilation identity includes the half-density trace in a centered quadratic multiplication operator. The resulting contribution is

\[
\left(v_*^2+\frac{2\lambda^2}{r^3}\right)N_0
+\frac{\lambda^2n_{\rm f}}{r^2}.
\]

The Clifford commutator coefficient has norm at most \((32\mu^2+16\lambda^2)N/r^2\). Its matrix trace is zero, so the linear-vector-field estimate adds

\[
\frac{\mu^2+\lambda^2/2}{r^3}
\left(N_0+\frac{n_{\rm f}r}{2}\right).
\]

Their sum is exactly \(C_{\rm sq}=\tfrac52\lambda^2+\mu^2\), with scalar allowance \(8C_{\rm sq}pq/r^2\). This calculation applies to arbitrary slow/fast correlations and every fast occupation sector.

Conjugation adds this connection to each complete child supercharge. The Young coefficient \(\theta/(1-\theta)\) is correct, and the nonnegative block mass is compatible with the same child coefficient. No bare child kinetic term is used separately.

For closure, the nonnegative conjugated auxiliary form first controls the reference number. The child lower comparison then controls the complete reference child form. The reverse estimate follows from \(\|Q+L\|^2\le2\|Q\|^2+2\|L\|^2\) and the excitation upper bound. The two joint form norms are therefore equivalent on the transformed compact equivariant core at each fixed rank and parameter set. This does not require a positive final number coefficient, boundary regularity, or a product domain. The assertion concerns the joint form closure, rather than a separate domain identification for the child form alone.

## Charged frozen coercivity

Write \(S_{\rm ang}=E+D^*D\), where \(E=e^2\). For arbitrary evaluated columns \(u\) and \(\ell f\), the exact algebraic completion is

\[
\|G^{1/2}(u-DS_{\rm ang}^{-1}\ell f)\|^2
+\|S_{\rm ang}^{-1/2}\ell f\|^2
=\|u\|^2+\|E^{-1/2}(\ell f-D^*u)\|^2.
\]

It follows from \(GD S_{\rm ang}^{-1}=DE^{-1}\) and the associated Woodbury identity. It remains an identity when the charge components do not commute: the proof operates on the evaluated columns and introduces no derivative or charge commutator.

Taking \(u=(P_Y-iNAY)f\) verifies both the charged annihilation formula and its lower bound. The exact relation \(\mathcal U_Ba_A\mathcal U_B^{-1}=-ia_0\), together with \(A\ge rI/\sqrt g\), gives

\[
\mathcal U_BN_{\rm b}^{\ell}\mathcal U_B^{-1}
\ge\frac1{\sqrt g}N_0.
\]

No charge norm enters this comparison. A block-dependent finite fermion dressing preserves it because the frozen form contains no block derivative. Combining it with the child estimate gives the stated charged number coefficient and unchanged scalar allowance. The lower-bound closure argument uses this coercivity before controlling the child form.

## Row and column extension

The elementary difference-operator estimate is valid for rectangular tuples of every spatial length. A common scalar shift of the two Hermitian blocks realizes the Hilbert difference norm as the sum of their shifted operator norms. Scalar spatial matrices act with their ordinary operator norm on both tuple row and column norms. Consequently the bounds \(8br\) for the transverse column, curl, and their adjoints are valid.

The corrected Riccati ball estimate is

\[
\frac r2\left[s\left(1+(a+\tfrac12)^2\right)+\frac14\right]
\le\frac{5r}{32},\qquad s=64b^2.
\]

An earlier draft omitted the first \(+s\); restoring it leaves the stated threshold and constants unchanged. The Lipschitz constant is below one. Iteration preserves Hilbert self-adjointness, and the spectral-radius bound converts the row/column control of the fixed point to Hilbert positivity. This identifies it with the actual Riccati precision. The bounded-perturbation semigroup argument and both half-power bounds then follow.

The directional coefficient estimates retain the physical block norm while using rectangular output norm. This accounts for each \(\sqrt2\) in the elementary derivative bounds. The curl constants \(2\) and \(\sqrt{18}\), the ordered derivatives of \(M^*\), and the mixed-norm Sylvester integral all check. The latter gives \(16\sqrt g\,d_R/23\); the coarser constant follows from \(\sqrt g\,d_R\le95a/8<12a\). Both fractional derivative constants follow from the resolvent integrals at lower scale \(r/2\).

Converting the negative-half-power derivative output to the physical real norm gives \(24\sqrt k\,a\,\rho(z)\|H\|_{\rm phys}/r\). The additional bound \(\|S^{-1}\|_{\rm rc}\le\sqrt2(a+1/2)\) therefore yields exactly

\[
D_{\rm sq}=24\sqrt{2k}\,a(a+\tfrac12).
\]

On the exact moved cap this replaces \(v_*^2\) by \(D_{\rm sq}^2L^2/r^3\). Hence \(\beta_*=C_{\rm sq}+D_{\rm sq}^2L^2\), the scalar allowance, and the final separation threshold \(r^3\ge2\kappa\beta_* /(\nu\gamma_b)\) are correct and independent of both block ranks.

## Scope

The stronger conclusion requires the explicit small-transverse condition. The proof permits arbitrary fixed axial width and noncommuting blocks; it does not prove the corresponding row/column estimate for arbitrary transverse size. It also retains the exact transformed cap and residual equivariance. A full live comparison, heat-trace argument, global cover, and the prescribed thermal limits require their own remaining inputs.
