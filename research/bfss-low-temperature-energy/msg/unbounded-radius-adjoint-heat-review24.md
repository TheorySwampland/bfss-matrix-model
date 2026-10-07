# Unbounded radius adjoint heat review

Lacia read the entire final [source](unbounded-radius-adjoint-heat24.md), including all seventeen numbered displays and every proof and scope paragraph. The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read in this assignment. The root proposed the countable radial construction and wrote the proof; this collaborator independently checked the proposed construction before the manuscript and then audited the complete written argument. This is a focused independent verification of a shared construction, not a claim of discovery without prior knowledge.

The [unitary word theorem](unitary-word-adjoint-heat23.md) and its [complete review](unitary-word-adjoint-heat-review23.md) supply the local frame, derivative estimate, and full-fermion covariance. Their exact constants were compared with their uses here. The [ambient confinement bound](../work/operator-audit.md#confinement-estimate) and [original singlet energy bound, equation (4)](../work/interacting-rank-control.md#gibbs-moment) were checked in their source files and are reused as established inputs.

**Verdict.** All seventeen displays and the complete argument pass. The unbounded Dirichlet inertia region has the claimed original-singlet heat upper bound with logarithmic cost \(O_{m,g,I}(N^{3/2}\log N)\). Two textual points were corrected before this verdict: the confinement display in the operator audit is unnumbered, and smooth zero extension of the cutoff frame itself is only across its operator-norm cap within \(\Omega_g\). Extension of wavefunctions across the inertia boundary instead uses the compact core and Friedrichs form closure, as the final source now explicitly states. No formula correction is required.

## Statement and partition

Equations (1)–(2) specify an invariant open domain because the smallest eigenvalue of the finite-dimensional inertia operator depends continuously on the coordinates. The adjoint is irreducible and self-dual, so the invariant external-adjoint realization is the adjoint multiplicity space. The heat trace therefore has no additional factor \(d=N^2-1\). Removing a radial cap does not remove the positive inertia condition or its Dirichlet boundary.

In (3)–(4), each \(u\ge0\) has a nonnegative integer within distance \(1/2\). Positivity of \(f\) on the larger closed interval gives a uniform positive lower bound for the partition denominator. Since the support of \(f\) lies strictly inside \((-1,1)\), at most two translates are nonzero at any point. Their derivatives, including derivatives of the normalized denominator, are uniformly bounded as functions of \(u\). The exact radial derivative is

\[
|\nabla u|^2
=\frac{4r_X^2}{(\log2)^2(a_N+r_X^2)^2}
\le\frac1{a_N(\log2)^2}.
\]

This proves the rank-independent partition derivative constant. On the closed support of the \(j\)-th cutoff, \(u<j+1\), with a strict margin inherited from the compact support of \(f\). Thus \(r_X^2<2^{j+1}a_N=R_j^2/2\). Conversely, a nonzero cutoff has \(u>j-1\), so \(R_j^2<8(a_N+r_X^2)\); the non-strict bound in (4) is valid. All cutoffs are smooth at the origin and invariant under the physical gauge action.

For (5), \(R_j^2=4\,2^j(N+g)>4g\) puts every \(\delta_j\) strictly between zero and one, including low shells. Put \(x=R_j^2\ell_N/g\). Since \(x>2\), the ceiling estimate gives

\[
L_j\le 2+\frac{36}{\sin^2(1)}x
\le\left(1+\frac{36}{\sin^2(1)}\right)x=b_0x.
\]

Equation (6) is precisely the earlier derivative bound \(8NL_j^2/R_j^2\), followed by this length estimate. No shell parameter is differentiated. The radial support provides a strict margin inside every operator-norm cap because \(\|X_I\|_{\mathrm{op}}\le r_X\). Multiplication by the cutoff therefore removes that cap boundary within \(\Omega_g\); it does not remove the inertia boundary.

## Isometry and derivative

Equation (7) follows pointwise from \(\sum_j\chi_j^2=1\) and \(W_j^*W_j=I\). The direct sum is countable, but locally only finitely many terms occur. The previously proved covariance makes each scalar word component a full physical singlet. The external frame commutes with the entire fermion fiber, so the quartic, mass, and signed Yukawa multiplication forms are preserved exactly. There is no change of fermion sector.

For (8), differentiating \(W_j^*W_j=I\) makes \(W_j^*\partial_\alpha W_j\) skew Hermitian. Since the cutoffs are real, the cutoff/frame cross term has zero real part for every fiber vector, also after tensoring with the full fermion space. This proves the exact first line of (8). Its second line uses

\[
\sum_j\chi_j^2R_j^2\le8(a_N+r_X^2),
\]

so the coefficient is \(8\cdot8\,b_0^2/g^2=64b_0^2/g^2\). No overlap factor is lost.

The product rule for \(V\Psi\), the pointwise isometry, and the squared-norm inequality with parameter \(\varepsilon\) give (9). Dividing (8) by the original kinetic factor \(2N\) produces \(32b_0^2/g^2\) for the growing radial term. The remaining \(c_f/(2Na_N)\) term is dominated by \(c_f\ell_N^2(a_N+r_X^2)\) for \(N\ge2\). Thus the proposed \(c_g=32b_0^2/g^2+c_f\) is sufficient. Every original coordinate derivative remains present; no angular kinetic term or charged-state moment is discarded.

## Auxiliary energy and form comparison

Equation (10) includes the full block multiplicity. If \(\theta\ge\beta_-/2\), then

\[
K_j e^{-\theta\alpha_j}
\le K_j e^{-\log K_j-2\log(j+1)}
=(j+1)^{-2}.
\]

The sum is less than two, and \(\alpha_j\to\infty\). For (11), the bounds on \(L_j\) and \(\log(j+1)\le2^j=R_j^2/(4a_N)\) give \(\alpha_j\le C_{g,I}R_j^2\ell_N\). The weighted shell estimate above then proves the asserted radial bound. Constants may depend on the fixed positive \(g\) and the inverse-temperature interval, but not on rank or shell.

Adding the ancillary energy to the exactly preserved multiplication terms gives (12). The confinement display in the operator audit is exactly (13), including the retained coefficient \(Nm^2/4\) and scalar \(B_N=32d/m^2\). The pointwise bound used there holds on the full fermion fiber, so it survives the external adjoint tensor factor and Dirichlet restriction.

For (14), set \(c=Nm^2/4\). The choices of coefficients satisfy \(\eta_N\ge\varepsilon\) and \(\eta_Nc\ge b_N(\varepsilon)\). Therefore

\[
\varepsilon T+b_N(\varepsilon)r_X^2
\le\eta_N(T+cr_X^2)
\le\eta_N(H_{\mathrm{adj}}^{\Omega_g}+B_N).
\]

The remaining scalar contribution is \(b_N(\varepsilon)a_N\), giving exactly the displayed \(c_N\). Both the kinetic and radial terms in the confinement estimate are needed and are retained. The target physical Hamiltonian has the original mass.

## Domain and heat trace

On an invariant compact smooth source vector, only finitely many shells occur. Its support is a compact subset of \(\Omega_g\), and the cap margins already checked make each target component smooth. Zero extension then gives compact smooth full singlets. Haar averaging supplies equivariant core approximants on this invariant open set without requiring boundary regularity.

The confinement estimate controls both kinetic energy and the radial second moment in the source form norm. The pointwise Yukawa estimate also gives

\[
H_{\mathrm{adj}}^{\Omega_g}+B_N
\ge T+V+\frac{Nm^2}{4}r_X^2
\]

on the core, so the positive quartic term and the signed multiplication forms are controlled as claimed. Applying (14) to differences of core approximants makes their images Cauchy in the closed target form norm. The Hilbert-space isometry identifies the limit, giving the claimed map of the entire source form domain into the target form domain, including the countable ancillary energy. No smooth extension of the bare frame across the inertia boundary is used.

At fixed rank, the source oscillator lower bound, zero extension, and local Rellich compactness give compact resolvent and finite heat trace. On the target, finite multiplicities and \(\alpha_j\to\infty\) imply compact ancillary resolvent. Together with the full singlet compact resolvent, this gives compact resolvent for their tensor sum. Equation (10) supplies the heat summability needed below.

The indexed min–max inequality in (15) has the correct direction because \(V\) is an isometry of the source form domain into the target form domain. With \(\theta=\beta/(1+\eta_N)\), it gives

\[
e^{-\beta\lambda_k(H_{\mathrm{adj}}^{\Omega_g})}
\le e^{\theta c_N}e^{-\theta\lambda_k(\mathbb H)}.
\]

Summation factorizes the target trace as \(Z_s(\theta)\operatorname{Tr}_{\mathcal A}e^{-\theta A}\). The condition \(\eta_N\le1\) puts \(\theta\) in the interval where (10) applies. This proves (15) with factor two, without an extra representation dimension and without invoking operator monotonicity of the exponential.

## Normalization and scope

The cited singlet energy estimate applies uniformly on \([\beta_-/2,\beta_+]\). Integrating it gives

\[
\log Z_s(\theta)-\log Z_s(\beta)
\le\mathcal E_{m,I}N^2(\beta-\theta)
=\theta\eta_N\mathcal E_{m,I}N^2.
\]

This reproduces (16), with the full prescribed singlet denominator at the original inverse temperature.

For (17), \(\ell_N\asymp\log N\) and \(\varepsilon=\ell_N/\sqrt N\) give
\((1+\varepsilon^{-1})\ell_N^2=\ell_N^2+\sqrt N\,\ell_N=O(\sqrt N\log N)\).
Since \(a_N=N+g=O_g(N)\) and \(B_N=O_m(N^2)\), the stated orders of \(b_N\), \(\eta_N\), and \(c_N\) follow. In particular \(\eta_N\to0\), so the threshold in (15) is satisfied for all sufficiently large ranks. The energy normalization term is also \(O(N^{3/2}\log N)\), proving (2) uniformly on the stated temperature interval.

The final scope is accurate. The theorem removes the radial and operator-norm caps from the source Dirichlet domain, but retains its positive inertia threshold and boundary. It supplies no estimate for the small-inertia complement, no boundary gluing, no unrestricted or higher-representation heat comparison, and no mass-uniform bound. No large-rank limit, regulator-removal limit, or low-temperature coefficient follows from this result alone.

This review changed no source, canonical result, status, journal, or commit. No additional reviewer was spawned.
