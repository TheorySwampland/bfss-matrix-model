# Thermal test low inertia obstruction review

Lacia freshly read every paragraph, all 22 numbered displays, and every inline calculation in the complete [thermal test low inertia obstruction](thermal-test-low-inertia-obstruction40.md). The verdict is **PASS**, with no correction requested. The constructed physical singlet states retain the original positive moment bounds and fixed-index low-inertia concentration after a bounded dilation. They also satisfy the scalar position-current identities, all linear flavor virial identities, and the nonnegative double-commutator form for the stated Hermitian multipliers of definite inversion parity.

The reviewer participated in the bounded development and separately checked the lower moments, dilation constants, flavor symmetry, full matrix-valued cancellation, weak domains, and scope before reading the assembled proof in full. The author and root also freshly read the entire written source. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [moment obstruction](low-inertia-moment-obstruction38.md), [thermal current calculation](gibbs-stress19.md), and [Gaussian count theorem](gaussian-inertia-count39.md) were read during this task. This is shared development followed by separate complete-source verification, not blind independent discovery.

After the full audit passed, only the final verification paragraph changed. That paragraph was read back, and the frozen source SHA256 was verified:

    77376184c5104086cf7195ee940e62ebf7967e988cb8dcbfe49d6ba3c44b41f9

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The sequence assumptions give eventual \(1\le\sqrt{f_N}\le N\). The rank threshold may depend on the sequence while the constants do not. | Pass |
| (2) | The ambient dimension, physical singlet space, full fermion fiber, kinetic normalization, ordered quartic sum, mass, signed Yukawa operator, and inertia are the prescribed ones. | Pass |
| (3) | The bounded dilation preserves all four moment orders and multiplies the seed probability constant by at most \(a_+^2\). The fixed-index quantifier is retained. | Pass |
| (4) | The scalar commutator and matrix double commutator have correct sesquilinear form definitions. The generator is symmetric in the original Cartesian coordinates. | Pass |
| (5) | The explicit \(r(j)\) gives \(r^2-1\ge j\). The seed precision, normal-space dimension, Haar projection, and normalization agree with the complete seed proof. | Pass |
| (6) | Every seed constant is copied with the original physical kinetic coefficient and unnormalized color trace. The position mixture is not used for kinetic expectations. | Pass |
| (7) | The intersection has codimension at most \(2w\), and both precisions act as \(N\) on it. | Pass |
| (8) | Self-adjointness makes the intersection reducing, giving \(C\ge N^{-1}P_U\), the radius lower bound, and the mass lower bound. | Pass |
| (9) | The unit-vector adjoint Casimir is \(2N\). Polarization yields both bracket partial traces and their full trace \(2Nd\). | Pass |
| (10) | The two lost tensor factors cost at most \(4Nc\). Covariance tensor order and the 72 ordered distinct-flavor pairs give \(V_0\ge36(d-4w)\). | Pass |
| (11) | The \(D\)-dimensional integration-by-parts uncertainty inequality gives \(T_0\ge D^2/(8N\langle R^2\rangle_0)\ge9d/8\). | Pass |
| (12) | The original dilation scales \(T,V,M_m\) by \(a^{-2},a^4,a^2\), respectively. Evenness keeps the signed Yukawa mean zero. | Pass |
| (13) | The right side is strictly increasing from zero to infinity, giving one positive solution and exactly the massive virial relation. | Pass |
| (14) | Both explicit bounds follow with the stated constants; the cases \(a\le1\) and \(a\ge1\) are treated correctly. | Pass |
| (15) | Homogeneity of inertia and of the absolute Yukawa operator gives every displayed bound. For \(j=5\), \(r=3\) indeed permits \(a_+=1\) and probability constant \(72\). | Pass |
| (16) | Bosonic \(O(9)\) invariance makes each expected rank-two flavor tensor scalar. Parity kills the differentiated Yukawa mean; arbitrary real, including nonsymmetric, \(L\) is covered. | Pass |
| (17) | The kinetic cross form is real. The full Hermitian multiplication term also has real expectation against a real scalar test. | Pass |
| (18) | Both kinetic expansions have the correct factor \(1/N\), integration measure, and mixed terms. No commutation of coefficient matrices is used. | Pass |
| (19) | The weak product rule \(\partial(Y^2)=\{Y,\partial Y\}\) cancels the mixed terms exactly. Scalar potentials cancel pointwise. | Pass |
| (20) | Either definite inversion parity of \(Y\) makes the full Yukawa double commutator odd, so the even position density gives zero expectation. | Pass |
| (21) | The ordinary Gibbs spectral form has the correct sign and no missing factor. It is invoked only when finite, and is not assigned to the trial state. | Pass |
| (22) | Gauge covariance makes \(Y\Psi_a\) and \(Y^2\Psi_a\) physical. The stated finite-dimensional weak regularity and growth hypotheses suffice for all form products. | Pass |

## Moment and dilation

For each component of the seed position mixture, \(C=2(A_g+A_{g'})^{-1}\) equals \(N^{-1}I\) on \(U=W_g^\perp\cap W_{g'}^\perp\). Thus it dominates \(N^{-1}P_U\) as a positive operator, even when the two precisions do not commute. If \(c=\operatorname{codim}U\), the bracket contraction satisfies

\[
\operatorname{Tr}\bigl[\mathcal B^*\mathcal B(P_U\otimes P_U)\bigr]
\ge2Nd-4Nc
\ge2N(d-4w).
\]

The partial-trace computation uses the real trace-orthonormal Hermitian color space. There is no extra real or complex dimension factor. The component Gaussians have independent flavors, and the inequalities are uniform in their two group labels, so they survive the positive overlap weights. Together with the uncertainty estimate, they give positive upper and lower multiples of \(N^2\) for \(T_0,V_0,M_0\) at fixed \(r,m\).

The lower dilation constant follows exactly from

\[
a^4\ge
\frac{9/8}{72+9m^2/2}
=\frac1{64+4m^2}
\quad\text{when }a\le1.
\]

For \(a\ge1\), the hypothesis \(d\ge8w\) gives \(V_0\ge18d\), hence \(T_0\ge36a^6d\). The seed upper bound and \(N^2/d\le4/3\) give \(T_0\le3(1+2r)d\). This proves \(a^6\le(1+2r)/12\). The complementary cases are supplied by \(a_-\le1\le a_+\). These constants do not depend on \(f_N\), and the probability estimate after dilation follows directly from the seed expectation of \(\lambda_j\).

## Thermal test and symmetry

The bosonic Gaussian uses the same color precision in every flavor. Its Haar average, normalization, and dilation are therefore \(O(9)\)-invariant. This suffices to make the expected kinetic and scalar-potential flavor stresses proportional to \(\delta_{IJ}\). A flavor-linear variation of \(F\) is still linear in \(X\), so its expectation vanishes against the even bosonic density. No Spin(9) invariance of the fermion vacuum is assumed, and none is needed. The trace-free flavor variations have zero expectation, while the trace part is the already adjusted scalar virial.

The matrix multiplier identity is stronger than a computation for linear currents. In the form expansion, the terms containing \(|\nabla\phi_a|^2\) cancel, and

\[
\langle\Omega_F,\partial(Y^2)\Omega_F\rangle
=2\operatorname{Re}\langle Y\Omega_F,\partial Y\,\Omega_F\rangle
\]

cancels the remaining mixed terms. This holds for complex \(\Omega_F\) and noncommuting Hermitian coefficient matrices. It retains all terms that a differential-operator expansion of a matrix-valued double commutator would produce. The resulting kinetic form is nonnegative, and parity eliminates only the integrated signed Yukawa contribution. The Hamiltonian itself continues to contain the original \(F\).

The crossed Yukawa currents are physical odd multipliers. Multiplying them by an admissible even gauge-invariant inertia cutoff preserves the relevant parity and covariance. They consequently belong to the same tested class, including their cutoff derivative terms. The source correctly concludes that these spectrally localized signs do not distinguish the constructed states from thermal states.

## Domain and scope

At fixed rank, the seed and every derivative have Gaussian decay with polynomial prefactors. Dilation retains the Schwartz property. The polynomial Hamiltonian and each linear flavor generator act on this vector within the original physical domain. Even invariant smooth radial cutoffs justify the form approximations and integrations by parts without deleting a singular inertia stratum.

The scalar class needs only weak first derivatives, since its statement is a cross-form identity. For the matrix class, local \(W^{1,\infty}\) regularity and polynomial bounds on \(Y,\nabla Y\) imply the same bounds for \(Y^2,\nabla(Y^2)\). Thus both products with the Schwartz state lie in the original form domain, and every integral in the proof is finite. A real even radial convolution kernel preserves Hermiticity, gauge covariance, and either inversion parity; an even invariant radial cutoff preserves them as well. This verifies the stated smooth approximation rather than assuming unproved regularity of spectral eigenvectors.

The construction supplies only the three stated test families. Scalar multiplier stationarity does not imply \([H,\sigma_N]=0\), and the multiplier sign does not supply the Gibbs spectral representation for this pure state. Mixed-parity multipliers, general differential probes, nonlinear coordinate variations, complete stationarity, KMS, unrestricted passivity, and Gibbs minimality remain outside the conclusion.

The result therefore obstructs inference from the listed moment bounds and thermal tests, already in the degree-zero singlet sector. It neither disproves actual Gibbs low-inertia suppression nor contradicts the variational tube estimates or the growing-count theorem. It proves none of the prescribed rank, mass-removal, or low-temperature limits. The frozen source requires no correction.
