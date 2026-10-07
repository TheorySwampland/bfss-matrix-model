# Charged inertia form review

The complete [source](charged-inertia-form28.md), including every paragraph and all twenty-five numbered displays, passes review without a mathematical correction. Along sufficiently large odd ranks, its normalized even charged test has all original positive component moments and absolute Yukawa mean bounded by \(C_m n^2\). Every covariant pointwise isometry acting only on its external carrier satisfies

\[
H_{n,m}[W\psi_n]-H_{n,m}[\psi_n]
\ge \frac{(n-1)^2}{32}-\frac{n-1}{9},
\]

when the output form is finite; an infinite output kinetic form also obstructs a uniform small-cost comparison. The representation has adjoint tensor degree \(n-1\), Casimir \(2n(n-1)\), and logarithmic dimension \(O(n)\). The result concerns this class of pointwise carrier maps. It makes no assertion about the test's weight in the actual Gibbs corner ensemble.

Lacia read the complete source and its final provenance paragraph, the [entry](../ENTRY.md), [problem](../input/problem.md), the relevant actual-state interface in the [complete defect comparison](../work/complete-defect-rank-comparison.md), and the complete [deleted-corner charge theorem](../work/deleted-corner-charge-shape.md). The full-Fock Yukawa estimate was checked against the [operator audit](../work/operator-audit.md); the [full inverse-inertia Hardy theorem](full-inertia-logdet-hardy27.md) had already received this reviewer's complete audit. The reviewer participated in the exact Gauss and polarized-line mechanism checks before reading this completed proof. Root and the rank-pressure branch contributed the spectral slice and packet development and their checks. This record is the sole focused complete-source audit, distinct from those development checks, and does not claim blind discovery.

## Exact charge identity

Displays (1)–(4) use the original trace-orthonormal coordinates and kinetic coefficient \(1/(2n)\). Differentiating the section and frame covariance gives the signs in (3). The inertia is exactly the orbit tangent Gram matrix. Resolving the Euclidean gradient into orbit and orthogonal directions gives the first integral of (4), including its factor two and its full fermion charge. Horizontally, \(dW=WA+D\) with orthogonal summands, giving precisely the three terms displayed there. In particular \(D(L_Xt)=0\): the nonnegative normal frame term is horizontal. Neither the fermion–carrier contraction nor the horizontal mixed term has a sign forced by actual charge averaging. No conditional isotropy is used.

## Polarized line

For (5), the wedge of the \(q=n-1\) matrix units \(E_{1j}\) is a nonzero highest-weight vector of weight \((q,-1,\ldots,-1)\). Fewer than \(q\) adjoint weights cannot attain its first coordinate, proving the stated minimum degree. Its quadratic and Weyl-linear Casimir contributions are each \(nq\). The dimension formula and bound follow from the symmetric power. The opposite wedge realizes the conjugate representation in the complete fermion Fock space, with even parity for the selected odd ranks.

The conjugacy in (6) is essential and correct. The phase of \(p\) cancels between its two degree-\(n\) tensor powers, giving a global smooth equivariant unit vector on projective space. Their Berry scalars cancel exactly. In a horizontal lift, the two derivative norms add to \(2n\|dp\|^2=n\|dP\|_{\mathrm{HS}}^2\).

Display (7) has the correct original-coordinate factor. For each complement eigenvector, the two real trace-orthonormal cross matrices each contribute \((a-\lambda_j)^{-2}\). All other directions contribute zero. These cross matrices are already traceless; neither the trace constraint nor degeneracy inside the complement changes the result.

## Packet and coordinate estimate

The coordinates in (8) give \(\rho^2\) as the actual total Hilbert–Schmidt cross-block norm. Their spectral gap exceeds three, and all nine matrix operator norms are bounded independently of rank. The cross dimension is exactly \(16q\).

The Jacobian in (9) is correct. The selected-eigenvector differential in \(X_9\) is complex multiplication by \(\mathsf D\), hence has real determinant \(\det_{\mathbb C}(\mathsf D)^2\). Ordering \(X_9\) first makes the additional moving-frame contributions in the other eight matrices triangular. The trace metric contributes only the stated constant \(n/q\) in each scalar coordinate. Its volume factors, the cross-coordinate convention, and normalized projective measure belong in \(c_n\), which has no coordinate dependence. No complement eigenvalue Jacobian is missing because \(C_9\) is not diagonalized.

The logarithmic cap (10) is smooth and lies within \(1/8\) of the operator norm. Its gradient is a signed convex spectral average with Hilbert–Schmidt norm at most one; restriction to traceless matrices contracts that norm. Under the squared Gaussian in (11), the variance of every quadratic insertion \(u^*Cu\) is at most \(1/(2\alpha n)\). The complex-sphere net and its Hermitian norm estimate therefore give the exact bound in (12). With \(\alpha=128\) and \(q=n-1\), its right side is decreasing and below \(1/2\) already at \(n=2\). Thus the cutoff normalization loses at most a factor two, and the Gaussian and cutoff derivatives give \(O(n^3)\) with uniform constants.

For (13), the \(16q\) real Gaussian variances give exactly the displayed mean and variance of \(n\rho^2\). The interval on which the cutoff equals one retains probability bounded below at large rank. Its derivative adds only \(O(n)\) before normalization, while the Gaussian derivative is \(O(n^3)\). The product in (14) is consequently normalized in the flat coefficient measure with the stated derivative bound. Residual invariance makes it a globally defined function on the associated bundle. Multiplication by \(c_n^{-1/2}J^{-1/2}\) normalizes the ambient packet exactly. The strict support margins and the selected spectral gap justify smooth extension by zero, including across complement eigenvalue coincidences.

Displays (15)–(16) control the entire inverse coordinate differential, not one coordinate at a time. The spectral gap bounds the off-diagonal frame velocity by one third of the corresponding ambient variation. Each remaining coefficient differential is the contracting block decomposition of \(\delta X_I-[K,X_I]\); the uniform operator caps and the fixed number of matrices bound the combined operator norm independently of rank. This includes variation of the first eight cross blocks as the selected projector moves. The derivatives of \(\log J\) have squared norm \(O(n^2)\). In the gradient integral the ambient factor \(c_nJ\) cancels its inverse exactly, so neither its magnitude nor an unestimated normalization constant enters the final \(T_n[\phi_n]\le Cn^2\).

## Full signed cost

The test (17) is normalized, even, and physically equivariant. Reality of its scalar amplitude removes the derivative cross term; the additional orientation energy is at most \(q/9\). The operator caps and radius bound give the quartic and mass bounds in (18). The cited full-Fock Yukawa norm gives the absolute Yukawa bound with the original coefficient. The trial selects a vector in the complete Fock space without projecting or changing the Hamiltonian.

Displays (19)–(20) use the actual relative-phase orbit direction. Its squared norm is \((n/q)\rho^2\), and the external charge square is \(nq\). It fixes the selected projector, so the derivative of \(v\) in that direction vanishes exactly. Covariance then forces the derivative of \(Wv\), and directional Cauchy–Schwarz gives \(q^2/\rho^2\). No identification with an inertia eigenvector, collective gap assumption, or omitted Schur mixing enters this step.

Normalization of both coefficient vectors makes the scalar-amplitude terms cancel between the complete kinetic forms in (21). Its lower bound therefore retains all horizontal mixed terms. The upper radius bound \(\rho^2<16/n\) and the gap exceeding three give exactly \(q^2/32-q/9\). Every original multiplication operator commutes with the external-only map pointwise; its isometry preserves their expectations. This proves (22), including the signed Yukawa term, with no label trace assumption.

## Domain and scope

The common-commutant exceptional set in (23) is null, and positive-inertia tuples exist inside the stated spectral support. The ambient Hardy estimate applies to the scalar packet and the finite-fiber section. It gives the inverse-eigenvalue integrability needed for the cutoff in (24). Absolute continuity handles the cutoff derivative, while domination handles the remaining kinetic term. The cutoff is invariant and retains the spectral gap and radial annulus. Rankwise normalization and sufficiently small cutoff parameters preserve the source \(O(n^2)\) bound; the pointwise lower estimate is unchanged. Invariant scalar smoothing can stay inside the original support margins and the positive-inertia open set. This yields ordinary smooth regular form-core tests. For each locally smooth \(W\), its derivatives are bounded on such a compact support; the uncut output is separately allowed to have infinite kinetic cost.

Display (25) gives an actual center-zero boundary module: one fundamental bosonic species supplies \(\operatorname{Sym}^n F\), and a filled antifundamental fermionic species supplies \(\det^{-1}\). Its central charges cancel, its boson occupation is \(n\), and its highest weight obeys the deleted-boundary shape restriction. The neutral deleted fermion can change parity without altering this corner representation. This is a representation-support statement, not a quantitative assertion about the actual joint branch/charge probabilities.

The odd subsequence suffices to obstruct a uniform subquadratic transfer estimate for the specified pointwise external-carrier isometries. The source correctly leaves open a bound for the actual mixture, a state-dependent nonlocal transfer, cancellation with another defect term, and all prescribed BFSS limits.

No correction is requested. The final reviewed source SHA-256 is `ee3590b7eef607598020bf5bb7294c3377ecb85270584a0254d7466795957b99`.
