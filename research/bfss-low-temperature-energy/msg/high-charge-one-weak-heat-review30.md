# Growing-charge one-weak-inertia review

**Verdict: pass.** Lacia read every paragraph and checked all 33 numbered displays of [the source](high-charge-one-weak-heat30.md), including its final actual-charge-law corollary, form-domain arguments, and scope. No mathematical correction is required.

The reviewed source has SHA-256 `87d0bde647526ea94145df9b7ec1df663b6f19c0d15cb631bc6d875e3ca98b4e`. Its final change only records the completed review provenance; that introduction was read back and the hash checked before this review was written. This is the separate complete-file audit by the same focused collaborator who checked parts of the shared development. It does not claim blind discovery or a second independent review chain.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread. The audit also checked the relevant low-logarithm, two-block rounding, unordered normal-tube, radial-transfer, full-carrier-frame, fixed-mass energy, and actual charge-moment premises cited by the source.

## Statement and low-spectrum estimate

Displays (1)–(3) retain the original coefficientwise charged Hamiltonian on the ordinary Dirichlet region \(\mathcal D_g=\{\lambda_2>g\}\), the full fermion space, and the unrestricted same-rank singlet denominator. The invariant tensor-product trace is the multiplicity trace; no carrier dimension divides it or multiplies the final comparison. The bound \(\log\dim E\le s\log d\) is used only where an ambient trace is needed. The fixed-mass coercivity shift is uniform in the coefficient space and supplies compactness and heat finiteness without a charged-Gibbs kinetic assumption.

For (4), the reduced-resolvent eigenvector formula gives the extra factor \((g-\lambda)^{-1}\), hence \(S/(g-\lambda)\le128N/(25g)\). The operator norm of a normalized local lowest eigenvector is insensitive to its sign and is Lipschitz, so its weak derivative obeys the same row bound.

The two gradient estimates in (5) have distinct valid uses. Retaining \(\|\operatorname{ad}_t\|\le2M\) gives \(16M^2\lambda\); the universal \(8\lambda\) estimate gives the displayed lower Laplacian of the regularized logarithm. The subtraction \(36N-48N/5-8\ge18N\) is valid in the stated rank range.

For (6), on \(M^2<4/K\), the exponent \(9NK/64\) gives

\[
\frac{9NK}{64}\,18N
-\left(\frac{9NK}{64}\right)^2\frac{64}{K}
=\frac{81N^2K}{64}.
\]

Division by \(2N\), followed by \(\lambda<2c_0g/K\), yields exactly the displayed Hardy coefficient and \(\Lambda_N\). The positive regularizer permits \(\lambda=0\) in the open set. Monotone convergence and Dirichlet form closure apply componentwise to the entire original fermion and carrier fiber.

Displays (7)–(8) spend half of this kinetic floor and leave \((T+M_m)/2\). Its oscillator frequency is \(m/2\), so its full scalar heat factor is \([2\sinh(\beta m/4)]^{-9d}\). The full fermion dimension is \(2^{8d}\). The physical singlet Gaussian lower bound and \(\log\dim E=O(N\log N)\) therefore give the stated exponentially small relative heat trace, since \(NK^2=N^{7/3}\).

## Rounding and partition

For (9)–(10), the quadratic residual is orthogonal to both the identity and the lowest eigenvector. Its energy is at most \(4M^2\lambda\), while the strong inertia lower bound gives its squared norm estimate. If \(M\ge2\Delta\), the scalar polynomial at an eigenvalue of absolute value \(M\) has absolute value at least \(7M^2/16\); squaring gives \(M^2\le1024\delta/49\), contradicting \(M>1/\sqrt K\) at the chosen \(c_0\).

The nearest-root argument in (11) bounds the total squared error by \(64\delta\). It incurs no additional factor of \(N\). Both roots must be occupied because a single-root approximation to a traceless unit vector has squared error at least one. Projection to cluster means preserves the total-error estimate. The mean-gap and within-cluster estimates then give all three rank and cross-gap bounds in (12), including \(pq/N\le16K\) and \(\rho_0^2\le128c_0g\).

Display (13) uses a nearest tuple in the complete reducible locus. The inertia singular-value perturbation bound retains the second gap at both candidate bases. Conditional expectation and projector rounding have squared error at most \(16\rho_0^2/g<1\), preserving the unordered ranks. Block projection and stationarity give the actual normality conditions. The numerical radius lies strictly within the stated \(G=g/2\) cone. The cited global unordered tube theorem then gives one smooth nearest-base map on the larger tube, so no unresolved chart or rank multiplicity enters.

Displays (14)–(16) form an exact three-term quadratic partition. The eigenvector-dependent factors are used only in the simple-eigenvalue region, and zero extension avoids any crossing ambiguity. The angular derivative identity has no mixed term. Its physical IMS allowance is \(O_g(K)\), with the operator-norm cutoff contribution \(O(K/g)\) retained. The positive truncations \((\chi-\epsilon)_+\) justify membership in the respective ordinary Dirichlet form domains without regularity assumptions on their boundaries. The weak derivative vanishes almost everywhere on a cutoff's zero set; bounded cutoff rows and multiplication-form domination complete the closure argument.

## Radial comparison

Displays (17)–(18) correctly replace the rank-one normal dimension by \(D=16pq\) and keep \(\mathcal R\le2pq/G\) explicit. The shape operator remains off diagonal, with \(\operatorname{Tr}S_Z^2\le4N|Z|^2/G\). Summing over the normal directions gives a physical vertical Jacobian allowance \(O_g(pq)=O_g(NK)\). The horizontal derivative is a bound on the complete linear functional: the moving-normal identity cancels the orbital terms, giving \(O_g(N^2K)\) for its squared row without an extra block-dimension factor.

Display (19) is the exact kinetic form after flattening only the normal Jacobian. It retains the base volume and the fixed Cartesian coefficient frame. In (20), the radial half-density is an exact isometry; \(D>3\) makes the centrifugal coefficient nonnegative, so translation decreases the full vertical form. The normal connection acts by rotations and commutes with the translation. Comparing \(A_{Y+a\omega}^{-1}A_Y\) directly gives \(1+O_g(a)\), which is the small relative error needed for (21). The horizontal drift allowance and the two-sided Jacobian potential bound give the stated \(O_g((1+\eta^{-1})NK)\) scalar cost.

For (22), the first-line cancellation follows from true normality and \([B_I,t_B]=0\). The weak diagonal is \(\kappa^2|Y|^2\), the mixed column is bounded by \(2\kappa|Y|^2\), and spending half the weak diagonal costs at most \(8|Y|^2\) from the strong block. The cone margin therefore gives the actual inertia lower bound, independent of the original weak eigenvector. Since \(\kappa^2\ge1/(16K)\), the shifted configuration has inertia greater than \(a^2/(32K)\), with the strict frame margin \(h_{\rm t}=a^2/(64K)\).

Displays (23)–(24) retain the quartic term, mass term, and signed full-Fock Yukawa multiplier. The displacement has norm \(a\), and normality makes the mass change depend only on the normal radius. The exact half-density transports their expectations. Coercivity pays the relative kinetic and interaction errors with the displayed \(N^2\), \(NK/\eta\), and \(aN^{3/2}\) allowances.

The zero section has codimension \(16pq>2\), hence zero \(H^1\) capacity. Omitting it first, translating the zero radial trace to \(r'=a\), and using (21) gives extension to the complete source form domain. Compact-base exhaustion and the strict larger-tube margin justify zero extension into the original ambient domain. Unordered rank data are locally constant and introduce no derivative or label count.

## Carrier and heat comparison

Displays (25)–(27) use the complete carrier operator-row estimate. Its tensor proof uses orthogonality of the normal insertions and the total Casimir bound \(C_E\le2s(N+s-1)\); it remains valid with arbitrary full-Fock coefficients. Sampling parameters and word lists are fixed before differentiation.

The shell partition removes the matrix-norm cap. The product-rule cross term vanishes by the skew-Hermitian frame connection, and the derivative row remains uniform. The label dimension and energy bounds include the entire ancillary multiplicity: the target Hamiltonian explicitly tensors each summand with \(I_{\mathbb C^{d_j}}\). The chosen energies make its label heat trace at most one on the needed temperature interval. Their expected cost is bounded by \(O(NL_N+R_X^2)\), controlled by the original mass form. The frame commutes with all original multiplication operators, including the signed Yukawa term.

The parameter balance in (28)–(29) is correct. The high branch costs \(N^{11/6}\sqrt{L_N}\). On the tube branch, the physical frame row before Young's inequality is \(NK L_N/a^2=N^{11/6}L_N\); the factor \((a\sqrt{L_N})^{-1}\) gives \(N^{23/12}\sqrt{L_N}\). The geometric allowance \(NK/a=N^{7/4}\) and the ancillary cost \(NL_N\) are smaller. Coercivity also pays the relative coefficient at the claimed rate. The uniform rows, radial closure, locally finite shells, and mass control prove the complete form-domain statement.

Displays (30)–(32) use min--max through isometries, retaining \(u_j=\beta/(1+\alpha_j)\). The original singlet energy bound restores the temperature on \([\beta_-/2,\beta_+]\). The final IMS isometry has exactly three summands, with scalar allowance \(w_N\); the bad summand remains a charged Dirichlet trace controlled by its Hardy floor. Thus the final estimate uses the original same-temperature singlet denominator, and no chart count, shell entropy, or carrier factor is suppressed.

## Actual charge law and scope

Display (33) also passes. For arbitrary realizing degree \(q_E\), the ambient oscillator estimate contributes \(O(N^2)\) to the logarithm, while \(\dim E\le d^{q_E}\) contributes exactly \(q_E\log d\). On the tail \(q_E>BN\), the second moment gives probability at most \(C_q/B^2\) and first moment at most \(C_qN/B\). Applying (1) on the head and these two bounds on the tail proves the displayed positive-part estimate. Taking \(N\to\infty\) at fixed \(B\), then \(B\to\infty\), proves the limit, uniformly when the stated moment hypothesis is uniform.

The [actual charge-length argument, (10)–(13)](../work/screening-control.md#charge-length) supplies a realizing adjoint degree at most the charge length. The length is unchanged by conjugation, and its actual second moment is \(O(k^2N^2)\). For fixed deleted \(k\), relabeling the corner rank preserves the required bound. This application retains the actual charge distribution.

The conclusion is an \(o(N^2)\) local heat comparison on \(\lambda_2>g\), including the actual-law weighted charge tail under its proved second moment. The threshold \(g\) remains fixed. The source correctly leaves open the actual corner state's weight outside this region, more than one weak inertia direction, shrinking-gap uniformity, and the remaining leading rank defect. It claims no full-sequence planar limit, mass-removal limit, low-temperature exponent, or numerical coefficient.
