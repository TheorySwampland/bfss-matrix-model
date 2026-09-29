# Physical block-dressing review

The complete [physical block dressing](physical-block-dressing.md), equations (1)–(25), passes independent review after correction of the sign in the exact dressed angular operator. The stated two-sided form estimate holds for the specified Gaussian slow family, uniformly in both block ranks and every invariant slow fermion label. The proof includes the full physical spectral-coordinate metric and form-domain passage. It does not prove an extension to arbitrary correlated slow states or to an increasing number of blocks.

The [entry](../ENTRY.md), [problem](../input/problem.md), complete source, [block-coordinate geometry](dilute-geometry-review.md), [first-correction review](fast-first-correction-review.md), and [unitary remainder review](unitary-fast-correction-review.md) were read. The scalar, Clifford, derivative, and angular estimates below were checked directly. A separate full audit by the author of the [physical two-block review](physical-two-block-correction-review.md) independently passed source equations (1)–(25), including the noncommuting covariance order, all Yukawa sectors, derivative-family constants, and the cutoff domain.

## Actual coordinate and internal energy

The gap condition on \(A_1\) implies \(3R/4\le\Omega\le5R/4\). This gives both the exact spectral-block chart and a uniform bound for its inverse orbital metric. Transverse matrices require no cutoff for this chart: diagonalizing the distinguished matrix fixes the spectral subspaces independently of the other eight matrices.

The partial Vandermonde is harmonic for the complete block-matrix Laplacian, including the relative scalar variable. Its inverse half-density therefore leaves precisely the flat slice form and the orbital square of source equation (8). Omitting the relative scalar would invalidate that harmonic identity; the source retains it.

The nine slow matrices have \(d_{\mathrm s}=n_1^2+n_2^2-1\) real color coordinates apiece and covariance \((2Nw)^{-1}\). Their kinetic expectation is \(9d_{\mathrm s}w/4\). For each block and each spatial pair the commutator square has expectation \(n_i(n_i^2-1)/(2N^2w^2)\). Multiplication by \(N/2\) and summation over 36 pairs gives

\[
\frac9{Nw^2}\sum_{i=1}^2n_i(n_i^2-1),
\]

which verifies every term of \(E_{\mathrm G}\). The relative scalar contributes kinetic energy but no internal commutator.

The unrotated fast boson energy is \(8\operatorname{Tr}_W\Omega\). Positivity of the complete gap makes the fixed sea its exact cancelling fermion ground state even when \(A_1\) is nonzero. Conditional normalization leaves the slow Gaussian marginal unchanged.

## Scalar coefficient

For normalized Gaussian precision \(N\Omega\), the derivative metric is \(\frac18\operatorname{Tr}(\Omega^{-1}d\Omega\,\Omega^{-1}d\Omega)\) in each real spatial copy. Eight copies and

\[
\sum_{e\in\mathfrak s}
\operatorname{Tr}_{\mathfrak m}\Lambda(e)^2=2Nh
\]

give \(h/R^2\) after the kinetic prefactor. The difference from \(R^{-1}\) in either resolvent is bounded by \(Ca_1/R^2\); hence the stated error \(Ch\,\mathbb Ea_1/R^3\) follows without commuting \(d\Omega\) with \(\Omega\).

For the mixed quartic each slow transverse matrix occurs in seven spatial pairs. Gaussian contraction of the corresponding cross matrix gives \(1/(2N)\) times its \(\Omega^{-1}\) covariance, so the potential coefficient is exactly \(7/4\). Pairing an internal commutator with a cross commutator averages to zero because the two cross spatial matrices are independent and centered. The block grading kills the remaining forbidden pairings.

For the scalar orbital term, the map from a cross generator to \(C_tA\) is \(-C_A\). The covariance of \((\Omega-w)Y\) is

\[
\frac1{2N}(\Omega-w)\Omega^{-1}(\Omega-w)
=\frac1{2N}(\Omega-2w+w^2\Omega^{-1}).
\]

Consequently the exact order is

\[
\frac14\operatorname{Tr}_{\mathfrak m}
\bigl[\Omega^{-2}C_A^*
(\Omega-2w+w^2\Omega^{-1})C_A\bigr].
\]

No commutation between \(\Omega\) and \(C_A\) is used. The source's order is correct.

The radius contributions from this expression and the mixed quartic sum to \(2\mathcal M(A)/R\). Every first resolvent correction is linear in \(A_1\); it integrates to zero under the even cutoff law, independently of the other eight slow matrices. The second correction is bounded by \(Ca_1^2\mathcal M(A)/R^3\), and \(\mathcal M(A)\le CN^2a^2\).

The slow color Casimir on the cross space is

\[
\sum_{e\in\mathfrak s}C_e^*C_e=N1_{\mathfrak m}.
\]

It includes the relative scalar generator. Thus the eight Gaussian slow matrices give \(\mathbb E\sum_I C_{A_I}^*C_{A_I}=4w^{-1}1_{\mathfrak m}\). The middle term of the orbital expression is exactly \(-2\operatorname{Tr}_{\mathfrak m}\Omega^{-2}\), whose leading value is \(-4h/R^2\). The last term is bounded by \(Chw/R^3\).

Finally, the pure-cross quartic has value \(7h/R^2\) at scalar covariance. It is a sum of squared bilinear maps in independent spatial Gaussians; covariance order therefore bounds its change by \(Ch a_1/R^3\). This argument remains valid with noncommuting color covariance.

## Fast Clifford variance and rotation

On the complex fast one-particle space write

\[
k_\perp=\sum_{I=2}^9\Gamma^I\otimes D_I,
\qquad D_I=A_{I,2}\otimes1-1\otimes A_{I,1}^{\mathsf T}.
\]

The sea has projector \(P_-\), and each \(\Gamma^I\) exchanges its occupied and empty subspaces. The variance is

\[
\operatorname{Tr}(P_-k_\perp P_+k_\perp)
=8\sum_{I=2}^9\operatorname{Tr}_WD_I^2
=4\mathcal M(A).
\]

Indeed \(\operatorname{tr}_{16}(P_-\Gamma^I\Gamma^J)=8\delta_{IJ}\). No spatial cross term or internal color commutator survives this spin trace. The factor four in source equation (18) is correct.

The fast-fast gap is \(2R\), so

\[
[F_{0,R},T]=-F_{\perp,\mathrm f},
\qquad
TP_F=-F_{\perp,\mathrm f}P_F/(2R).
\]

The leading expectation change is \(-2\mathcal M(A)/R\). Spin conjugation by \(\Gamma^1\) preserves the center and sea and reverses every transverse coefficient. This removes the retained odd terms. One-particle unitary Taylor remainders then give \(Cd a^4/R^3\); the estimate needs no small Fock-space norm.

For the \(S\) correction, the leading center and Yukawa changes remain \(-24h/R^2\). Replacing the scalar \(Y\) covariance by \((2N\Omega)^{-1}\) changes the quadratic contraction by at most \(Cd a_1/R^3\). The full square bound \(\sum B_j^2\le240Nd\) controls this error as an operator on the slow labels.

All additional operators in the source are accounted for. The residual fast-fast term after \(T\) is \(O(a^2/R)\) at one-particle level; its first \(S\) commutator has zero sea compression, and the second gives \(Cd a^2y^2/R^3\). The \(T\)-change of the slow-fast Yukawa term is \(O(ay/R)\), whose subsequent \(S\) difference is \(Cd ay^2/R^2\). The longitudinal fast term has zero unrotated average by the even \(A_1\) law and gives \(Cd a_1y^2/R^2\) after \(S\). The complete slow internal Yukawa term commutes with \(T\), averages to zero before \(S\), and has the same \(Cd ay^2/R^2\) bound. Conditional \(y^2=O(R^{-1})\) makes all of these admissible remainders.

## Flat derivative family

The normalized partial trace over slow fermions extracts the fast-fast part of each transverse slow Yukawa coefficient. It is a unital completely positive map, so the column norm of that coefficient family cannot increase. Both required coefficient families are consequently bounded by \(240Nd\).

Their quarter-period center rotations give

\[
\sum_j(\partial_jT)^*(\partial_jT)\le60Nd/R^2,
\qquad
\sum_j(\partial_jS)^*(\partial_jS)\le60Nd/R^2.
\]

For \(T\), the variance above gives
\(\|\partial_{e,I}T\,\Omega_F\|^2
=\operatorname{Tr}_{\mathfrak m}\Lambda(e)^2/R^2\).
Summing eight directions yields \(8h/R^2\) in the kinetic form. The exact slow-fast coefficient identity yields another \(8h/R^2\) for \(S\).

Since \(S\) is independent of the slow coordinates and \(T\) of the cross coordinates, the two derivative families occupy disjoint coordinate sets. Their full logarithmic derivatives have the stated column bound by common unitary conjugation and the quadratic-family commutator inequality. The scalar derivative has zero real cross term with every anti-Hermitian logarithmic derivative. The remaining difference of squared family norms is bounded by

\[
\frac{Cd}{R^3}(a+y)+\frac{Cd}{R^4}(a+y)^2.
\]

This verifies both the leading constants and the claimed uniform error.

## Exact dressed angular square

With the convention \(\mathcal L_t=-iV_t\), source equation (8) contains \(Q_t+iV_t\). Thus its consistent dressed Hermitian operator is

\[
H_t=U^*Q_tU+iU^*V_tU.
\]

The draft initially had the opposite sign here; the author corrected it before this review was completed. This correction does not change the subsequent norm estimates.

After factoring the unitary, the scalar derivative is purely imaginary and each expectation \(\langle\xi,H_t\xi\rangle\) is real. The inverse metric is real symmetric. Hence the entire mixed scalar-operator term vanishes, even when the matrix \(\Omega^{-2}\) is not scalar. This proves source equation (22) exactly for its stated amplitude.

The coefficient \(700\) in (23) is sufficient. The quadratic conjugation contribution is at most

\[
\frac{4(9a+18y)\sqrt{72}\,N^{3/2}}R,
\]

while the coordinate derivative map contributes at most
\(6\sqrt{120}\,N^{3/2}(a+y)/R\).
Their sum is bounded by the claimed constant because

\[
4\cdot18\sqrt{72}+6\sqrt{120}<700.
\]

The inverse-metric estimate follows from
\(\sup_{x\ge3R/4}|(x^{-2})'|\,2a_1
=(256/27)a_1/R^3\).
The exact cross Casimir compression is \(8Nh\), giving \(4h/R^2\) after the kinetic and metric factors. The difference-of-squares bound then gives the stated \(O_w(N^2/R^3)\) error.

## Uniformity and domain

The Gaussian operator-norm moment bounds are independent of the block partition. The cutoff law retains evenness in \(A_1\), has normalization bounded uniformly away from zero for the chosen \(R_0(w)\), and differs from the full Gaussian by an exponentially small tail in \(N\). Conditional cross moments obey the same bounds because \(\Omega\ge3R/4\). The errors involve only the stated finite moments and \(w\); they are bounded by \(CN^2R^{-3}(1+w^2+w^{-4})\) for \(R\ge R_0(w)\).

Cutoff derivative errors have polynomial prefactors in rank and exponentially small Gaussian tails. They are therefore \(o_{R,w}(N^2)\) uniformly over all block partitions. The proof takes rank first at fixed \(R,w\); it does not need an approximation uniform while \(R\) changes with rank.

Pointwise unitary dressing, normalized conditional Gaussian fibers, and the scalar cutoff normalization give an exact isometry on \(\mathcal F_{\mathrm s}^K\). Equivariance gives the actual singlet lift. At fixed rank, smooth approximation of the invariant Lipschitz cutoff within the gap and compact truncation of the Gaussian tails converge in the full flat-plus-angular form. This justifies the physical form domain and the compressed self-adjoint finite matrix. Uniform quadratic-form estimates over all normalized slow labels give its operator-norm bound.

The scalar radius is unchanged by either rotation. The center radius is \(hR^2/N\), the slow radius is \(O(N/w)\), and the cross radius is \(O(h/(NR))\). Evenness kills the center–slow cross term, verifying the mass estimate.

The radius terms cancel, and the remaining coefficients sum to

\[
7+1+8+8-24-4+4=0.
\]

Every retained term is part of the actual physical form, and every discarded contribution has the stated bound. No further mathematical correction remains necessary.
