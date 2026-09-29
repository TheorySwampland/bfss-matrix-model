# Adaptive Gaussian review

The [adaptive Gaussian entropy theorem](adaptive-gaussian-entropy.md) passes independent review, including its exact actual-singlet corollary and the form-closure inclusion of the earlier Gaussian block construction. The quartic coefficient, excitation comparison, entropy constants, and physical-coordinate normalization are correct. The bound concerns the precisely specified trial family; it is not an upper bound on the BFSS spectral entropy.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source note were inspected, together with the relevant [frozen normal-fiber definition](normal-fiber-completion.md) and [multi-block spectral-coordinate construction](multi-block-entropy.md). A separate reviewer independently checked the frozen calculation and all entropy constants. The proof below supplies an analytic audit; it does not independently reproduce the numerical samples reported by the author.

## Quartic normalization

An orthonormal real root coordinate has variance \((2N\sigma_{ab})^{-1}\). Since the Hermitian root generators have off-diagonal entries of magnitude \(1/\sqrt2\), the associated proper complex matrix entry has covariance \(P_{ab}/(2N\sigma_{ab})\), as stipulated in the source. This conversion introduces no further factor of two.

For independent proper complex vectors with real symmetric covariances \(C,D\), direct expansion of the exterior product gives

\[
\mathbb E\|z\wedge w\|^2
=\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD).
\]

For a backtracking path, the second vector is instead \(\overline z\). The identities

\[
\mathbb E|z|^4=(\operatorname{Tr}C)^2+\operatorname{Tr}C^2,
\qquad
\mathbb E|z^{\mathsf T}z|^2=2\operatorname{Tr}C^2
\]

give its coefficient \((\operatorname{Tr}C)^2-\operatorname{Tr}C^2\). Distinct nonbacktracking paths cannot pair their independent centered root variables. Distinct backtracking paths also have zero cross expectation because each individual wedge has zero mean for real symmetric covariance.

Every root projector has rank eight. Therefore the diagonal-output coefficient is \(8^2-8=56\), whereas a path through two different roots has coefficient

\[
64-\operatorname{Tr}(P_{ca}P_{cb})
=57-(n_{ca}\cdot n_{cb})^2\in[56,57].
\]

The physical quartic coefficient is \(N/2\) for the sum over unordered spatial pairs. Multiplying by two root covariance factors gives \((N/2)(2N)^{-2}=1/(8N)\). The ordered output-entry sums in the source already include both off-diagonal orientations and all diagonal outputs. Their conversion to a lower bound is consequently

\[
\langle V_4\rangle\ge\frac7N\sum_a s_a^2,
\qquad
s_a=\sum_{b\ne a}\sigma_{ab}^{-1}.
\]

As a direct small-rank normalization check, at \(N=2\) only the two diagonal backtracking outputs occur. The result is \(14/(N\sigma_{12}^2)=7/\sigma_{12}^2\), equal to the displayed bound. No trace-subtraction term occurs because the normal matrices have identically zero diagonal.

With \(A=N^{-2}\sum_{a<b}\sigma_{ab}^{-1}\), the identity \(\sum_a s_a=2N^2A\) and Cauchy–Schwarz give

\[
\frac{\langle V_4\rangle}{N^2}\ge28A^2.
\]

The matching upper estimate with \(57/(8N)\) and equality of the lower estimate for parallel root directions also check.

## Excitation comparison

There are sixteen real normal bosonic oscillators and sixteen complex fermion excitation modes per positive root. The background fermion ground energy is \(-8\omega_{ab}\), and there are \(8(N-1)\) complex Cartan zero modes. Thus the pure Gaussian root energy is exactly

\[
4\sigma+4\omega^2/\sigma-8\omega+\omega q
=\sigma\bigl[4(1-x)^2+xq\bigr],
\qquad x=\omega/\sigma,\quad 0\le q\le16.
\]

The cubic bosonic term has zero Gaussian expectation. The normal Yukawa expectation vanishes because the fermion factor is independent of the centered normal coordinates. No fermion product assumption across different roots is used.

For \(q\le8\), minimization over \(x\ge0\) gives \(q-q^2/16\ge q/2\). For \(q\ge8\), the minimum is \(4\ge q/4\). Therefore

\[
u\ge\frac{E_\sigma}{4N^2}+28A^2,
\qquad E_\sigma=\sum_{a<b}\sigma_{ab}q_{ab}.
\]

The optional scalar mass expectation has now been included explicitly in the source's exact energy identity. It is nonnegative and changes none of these inequalities.

For thermal Gaussian bosons, let \(b=16\mu\). The root energy divided by \(\sigma\) is

\[
\frac{b+8}{2}(1+x^2)-8x+xq.
\]

For \(q\le8\), its minimum is \((b+q)(b+16-q)/(2(b+8))\ge(b+q)/2\). For \(q\ge8\), the minimum is \((b+8)/2\ge(b+q)/4\). Hence the same comparison holds with \(E_\sigma=\sum\sigma_{ab}(b_{ab}+q_{ab})\). The thermal position covariance multiplies each reciprocal precision by \(2\mu+1\ge1\); every coefficient in the exact quartic expression is positive. The bound \(28A^2\) with the original reciprocal precisions remains valid.

## Entropy constant

The fermion mode count is consistent with the full Hilbert space:

\[
16\binom N2+8(N-1)=8(N^2-1).
\]

Gibbs variation for the effective excitation operator therefore gives, with \(s_0=8(N-1)\log2\),

\[
\frac{S-s_0}{N^2}
\le\beta e+\frac{kA}{\beta},
\qquad e=E_\sigma/N^2,
\]

where \(k=16/e_{\rm Euler}\) for pure bosons and arbitrary fermions, and \(k=4\pi^2/e_{\rm Euler}\) for thermal bosons and arbitrary fermions. Here \(e_{\rm Euler}=\exp(1)\) distinguishes the numerical constant from the excitation energy density.

The first coefficient uses \(\log(1+e^{-x})\le1/(e_{\rm Euler}x)\). For the thermal coefficient,

\[
x\log\coth(x/2)
=2\sum_{j\ {\rm odd}}\frac{xe^{-jx}}j
\le\frac2{e_{\rm Euler}}\sum_{j\ {\rm odd}}j^{-2}
=\frac{\pi^2}{4e_{\rm Euler}}.
\]

All terms are positive, so the series manipulation is legitimate. Minimizing in \(\beta\), then using \(e\le4u\) and \(A\le\sqrt{u/28}\), gives exactly

\[
\frac{S-s_0}{N^2}\le
\begin{cases}
\displaystyle\frac{16}{\sqrt{e_{\rm Euler}}\,28^{1/4}}u^{3/4},&\text{pure bosons},\\[5pt]
\displaystyle\frac{8\pi}{\sqrt{e_{\rm Euler}}\,28^{1/4}}u^{3/4},&\text{thermal bosons}.
\end{cases}
\]

Keeping \(e\le4(u-28A^2)\), the optimized product is controlled by

\[
\max_A A(u-28A^2)=\frac{2u^{3/2}}{3\sqrt{84}},
\qquad A=\sqrt{u/84}.
\]

This verifies both improved coefficients in the source. When pure-state precisions equal the geometric gaps, the effective excitation energy has coefficient one instead of one quarter; the two pure-state constants are then halved. Conditional averaging uses a common \(\beta\) and \(\mathbb EA^2\ge(\mathbb EA)^2\), so it preserves these constants whenever the entropy of the transported label density is constant.

## Actual singlet construction

The actual-energy corollary does not rely on a tube approximation. In the ordered single-matrix Weyl chamber, the stabilizer of a simple spectrum is the diagonal torus. The root-isotropic bosonic Gaussian is torus invariant, and the image of \(V_\lambda\) is torus fixed. Consequently the formula for the full wavefunction is independent of the residual choice of diagonalizer. The ordered chamber removes Weyl multiplicity without an additional matching condition on its interior.

The Jacobian is \(c_N\Delta(\lambda)^2\), while conjugation preserves the measure of each transverse matrix. The factors \(c_N^{-1/2}\Delta^{-1}\), normalized common envelope, normalized conditional Gaussian, and pointwise isometry \(V_\lambda\) give an exact label-space isometry. Thus the full mixed state's nonzero eigenvalues are precisely those of \(\rho_0\). The equality of entropies does not require an entropy-continuity estimate.

Compact support in the chamber gives a positive gap at each fixed rank. Smooth covariance and label maps, with Gaussian transverse decay, give finite quadratic-form energy. The Vandermonde is harmonic on the trace-free hyperplane: its full Laplacian is alternating of inadmissibly low degree, and its center derivative is zero. Integration by parts gives the stated flattened radial kinetic identity for the vector-valued functions. The normalized root generators have orbit metric \((\lambda_b-\lambda_a)^2\), so the two inverse-gap orbital squares have exactly the coefficient \(1/(2N)\) in the source. Both the radial and complete orbital contributions are nonnegative, regardless of the parameter dependence of the Gaussian or fermion isometry.

The transverse kinetic splits into the stated root oscillator contribution and a nonnegative Cartan part. The background commutator annihilates the Cartan matrices, and the transverse Yukawa expectation vanishes by conditional centering and independence from the fermion labels. For the transverse quartic, condition on the off-diagonal variables. The mixed Cartan/off-diagonal commutator is linear in the independent centered Cartan Gaussian, so its interference with the off-diagonal-only commutator vanishes. Its own squared norm is nonnegative, including any correlations among Cartan coordinates. The complete quartic therefore dominates the off-diagonal-only quartic used above.

Every scalar regulator term is nonnegative. These facts prove the actual-energy comparison in equation (39) of the source, with no negative metric or projection error. Averaging the entropy inequality and optimizing gives equation (40), including its improved constant, for all masses covered by the stated physical form.

## Gaussian block closure

The added inclusion of the original Gaussian multi-block state is valid at each fixed rank. Diagonalizing inside each separated block converts the partial-Vandermonde factor into the full spectral factor multiplied by the product of internal Vandermondes. Thus the flattened common envelope is exactly of the form stated in equation (41).

Internal and cross transverse Gaussians have rootwise constant precisions, and their Cartan factors form an independent centered Gaussian. The fixed internal fermion singlets, cross sea, and relative vacuum give a pointwise isometric torus-neutral label space. The full internal orbital charge annihilates these factors: internal boson Gaussians and the cross Gaussian are block invariant, and the fermion factors are invariant under the same stabilizer.

After ordinary smooth approximation, each internal collision wall has a gap coordinate \(s\) with envelope vanishing at least linearly. A cutoff removing \(s<\varepsilon\) has derivative \(O(\varepsilon^{-1})\), so its extra radial cost is bounded at fixed rank by

\[
O_N\left(\varepsilon^{-2}\int_0^{2\varepsilon}s^2\,ds\right)
=O_N(\varepsilon).
\]

There are finitely many internal walls at fixed rank; simultaneous collisions do not weaken the Vandermonde vanishing. Internal orbital denominators multiply zero charges, while interblock gaps remain positive. The remaining Gaussian moments give convergence of the other form terms. Normalization preserves the exact label eigenvalues along the approximating family. Passing to the limit in mean energy therefore extends the entropy inequality to the original Gaussian block family without any rank-uniform approximation requirement.

## Scope

The frozen theorem allows arbitrary root-dependent scalar precisions, root directions, fermion correlations across roots, and thermal bosonic populations. Its factorization assumption excludes normal-coordinate-dependent fermion states. The actual-singlet theorem additionally requires a common slow envelope, pure conditional bosonic Gaussians, and pointwise isometric fermion labels. It does not count independent slow-envelope labels or entropy created by filtering.

The thermal extension is not asserted to be an actual-singlet construction, because a thermal root density need not be supported on torus-neutral states. The momentum-correlated block family is also outside the theorem's product assumption. Within the original Gaussian block family the upper entropy exponent matches its established lower exponent, but neither statement bounds the full BFSS spectral entropy. These distinctions are explicit in the source and are necessary for the stated conclusion.

The only clarification requested in this audit was the explicit nonnegative mass term in the frozen energy identity; it is now present. No unresolved coefficient, normalization, or domain defect was found.
