# Shrinking-gap charge-heat review

**Verdict: pass.** Lacia read every paragraph and checked all 21 numbered displays of [the source](shrinking-gap-charge-heat31.md), including the complete form domains, original-Hamiltonian comparison, actual charge-law corollary, and final scope. No mathematical correction is required.

The frozen source SHA-256 is 10dc9a392825a4eb978060ff0f36b59a38e1ddb3a42a2d9c55d064e9272930fb. Its final provenance-only introduction was read back and the hash confirmed before this review was written. The same focused collaborator checked the gap dependence during development and then performed this separate complete-file audit; this is not a claim of blind discovery.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread. The review also rechecked the exact radial metric, trace-gradient contraction, moving-normal derivative, full-carrier frame, cap removal, and original interaction estimates used from the preceding sources. The proof is assessed at the concrete threshold \(g_N=N^{-1/2}\).

## Spectral argument

Displays (1)–(3) keep the original kinetic coefficient, positive mass regulator, complete fermion space, and coefficientwise external carrier. The source is an ordinary Dirichlet restriction, and its trace is the invariant-tensor-product multiplicity trace. The denominator is the original unrestricted full-singlet trace at the same rank, mass, and final temperature. The original ambient coercivity shift is independent of the inertia gap.

The choices in (2) obey \(a/\sqrt g=N^{-1/24}\to0\), so the radial shift eventually fits strictly inside the larger normal cone. The radial Young parameter \(\eta=N^{-1/24}\) is correctly separated from \(a=N^{-7/24}\). No coordinate dilation is used.

In (4), the reduced-resolvent eigenvector formula supplies the additional denominator \(g-\lambda\), giving \(128N/(25g)\). The operator norm of the local lowest eigenvector is sign-independent and Lipschitz. The two bounds on \(\nabla\lambda\) respectively retain its operator norm and give the uniform logarithmic Laplacian. Their constants depend only on the ratio condition \(\lambda<g/16\).

For (5), the exponent \(9NK/64\), together with \(M^2<4/K\), gives auxiliary potential \(81N^2K/[64(\lambda+\delta)]\). Division by \(2N\), regularizer removal, and \(\lambda<2c_0g/K\) give the displayed Hardy floor. Its size is \(NK^2/g=N^{13/6}\). Splitting off half this floor leaves \((T+M_m)/2\), whose ambient heat factor is exactly \((\dim E)2^{8d}[2\sinh(\beta m/4)]^{-9d}\). The singlet Gaussian lower bound then yields the claimed exponentially small relative bad-branch heat trace, without any charged-Gibbs moment.

The rounding in (6) is scale invariant in \(\lambda_1/g\). The total nearest-root error, the lower root separation \(1/(2\sqrt K)\), and the lower unit block-scalar gap \(1/(4\sqrt K)\) give \(pq/N\le16K\) with no extra rank factor. The nearest-projector error remains below one, preserving unordered ranks. The bound \(128c_0g<r_0^2=g/(2\cdot256^2)\) is valid. The global unordered tube theorem applies at the scaled radius and supplies the actual unique nearest base and true normality.

Display (7) retains both spectral cutoff costs. The physical row is bounded by \(32/(Nh)+12K/g=O(K/g)=O(N^{5/6})\). Eigenvector-dependent cutoffs occur only in the simple-eigenvalue region. Positive cutoff truncations and source form approximation establish the ordinary branch Dirichlet domains without a boundary regularity hypothesis or an eigenvector extension through a crossing.

## Gap-dependent geometry

Displays (8)–(9) expose all inverse-gap factors in the Jacobian calculation. The normal dimension is \(D=16pq\), the cross-resolvent trace is at most \(2pq/G\), and the larger cone has \(s_0\le1/64\). Summing the shape contraction over the complete normal basis gives

\[
|\Delta_Y\ell|\le\frac{4ND}{G(1-s_0)^2}.
\]

Minimality gives the displayed normal-gradient bound. Since \(|Y|^2<G/128^2\) and \(pq\ge N-1\), both contributions to the physical Jacobian potential are bounded by \(C pq/G\), hence \(CNK/g\). There is no remaining factor \(g^{-2}\).

The free horizontal derivative is a bound on one complete linear functional. The exact moving-normal derivative has norm at most \(2|Y|/\sqrt G\) times the block tangent norm, and its orbital terms cancel. Thus the full horizontal bound is

\[
\left(36+\frac{96|Y|^2}{G}\right)\sqrt{N\mathcal R}
\le37\sqrt{N\mathcal R}.
\]

The numerical inequality follows from \(96/128^2<1\). Squaring gives \(CNpq/G\), hence \(CN^2K/g\). No tangent-dimension factor, derivative of a base density, or further inverse gap is omitted.

Display (10) retains the induced base measure and flattens only the normal Jacobian. The exact radial half-density is an isometry. Its angular and centrifugal contributions decrease because \(D>3\), and the metric-compatible normal connection commutes with radial translation. Direct comparison of the two inverse tangent metrics gives \(2a/[\sqrt G(1-s_0)]\); using separate ellipticity bounds would not give this small relative error.

The source horizontal square is bounded by \(T+CNK/g\). The full horizontal drift difference has squared row \(CN^2K/g\); division by the physical \(2N\) and Young's inequality give (11). Consequently the relative geometric error is \(C(a/\sqrt g+\eta)\), while its scalar allowance is \(C(1+\eta^{-1})NK/g\). These bounds include the complete normal connection and both Jacobian terms.

## Hamiltonian and domain

For (12), true normality cancels the linear mixed inertia term on the relative block scalar. Spending half the weak diagonal costs at most \(8|Y|^2\) from the strong block. The remaining strong block dominates the retained weak value on the stated cone. This proves the lower bound for the actual shifted tuple and the strict threshold \(h_{\rm t}=N^{-11/12}/64\).

Displays (13)–(14) use only the displacement norm \(a\) and \(B\perp Y\) for the original quartic, mass, and full-Fock Yukawa estimates. Their constants have no gap dependence. Coercivity pays the relative errors while retaining the signed Hamiltonian. With the chosen \(\eta\), the geometric Young term is \(NK/(g\eta)=N^{15/8}\); the metric and Young relative shifts cost \(N^{47/24}\). The interaction terms have the stated smaller powers \(N^{41/24}\) and \(N^{29/24}\). Also \(R_{X+\Delta}^2-R_X^2=2a|Y|+a^2\le Cg\le C\), which is sufficient for the ancillary estimate.

The source can first be approximated away from the normal origin because its codimension is \(16pq>2\). The translated half-density has zero trace at the inner annulus boundary. The radial estimate, compact-base exhaustion, gauge averaging, and zero extension give the complete source and target form domains. Each approximation is performed at fixed finite rank. Its convergence does not require capacity constants uniform as \(N\to\infty\).

## Frame and heat

Displays (15)–(17) use a full-carrier operator-row estimate with constant independent of the cap and the actual positive-gap threshold. The tensor argument retains orthogonal normal insertions and the total Casimir bound. Sampling parameters are fixed before differentiation; the suppressed residual introduces no additional inverse-gap power.

For both explicit thresholds \(h=c_0N^{-5/6}\) and \(h_{\rm t}=N^{-11/12}/64\), the shell caps give \(\log P_{R_j}\le C(L_N+j)\). The derivative row from the scalar shell partition is \(C/N\), and its mixed term vanishes by the skew-Hermitian frame connection. All label dimensions are retained in the target Hamiltonian. The specified energies make their heat trace at most one and their expected energy at most \(C(NL_N+R_X^2)\). Original mass coercivity and (14) control that expectation before and after radial transport.

The balance in (18) is correct. The high-branch physical frame row \(N^{11/6}L_N\), with \(\epsilon_{\rm h}=N^{-1/12}\sqrt{L_N}\), costs \(N^{23/12}\sqrt{L_N}\). The tube row \(N^{23/12}L_N\), with \(\epsilon_{\rm t}=N^{-1/24}\sqrt{L_N}\), costs \(N^{47/24}\sqrt{L_N}\). All radial and ancillary allowances are smaller or of this order. The resulting relative tube coefficient is \(O(N^{-1/24}\sqrt{L_N})\to0\). The form closure and locally finite shell construction preserve the isometries, the full original fermion space, and the nonzero spectra of transferred density operators.

Displays (19)–(20) use variational min--max through the isometries, with \(u_j=\beta/(1+\alpha_j)\). The explicit label heat bound applies on the retained interval \(u_j\ge\beta_-/2\). The original singlet energy bound restores the temperature and has no inertia-gap dependence. The final three-branch IMS comparison costs only \(O(N^{5/6})\). The unscreened bad summand is bounded by its Dirichlet floor. Thus the final \(O(N^{47/24}\sqrt{L_N})\) estimate includes every carrier, label, and branch multiplicity and uses the original same-temperature singlet denominator.

## Actual law and scope

Display (21) passes with the new rate \(N^{-1/24}\sqrt{L_N}\). The arbitrary-degree ambient estimate is independent of the Dirichlet region and retains \(\dim E\le d^{q_E}\). The second moment gives tail probability at most \(C_q/B^2\) and tail first moment at most \(C_qN/B\). Applying (1) to the head proves the quantitative positive-part bound. The limit follows by taking \(N\to\infty\) at fixed \(B\), then \(B\to\infty\), uniformly when the moment bound is uniform.

The cited actual charge-length moment supplies a realizing adjoint degree at most that length, which is unchanged by conjugation. For a fixed number of deleted colors, corner-rank relabeling therefore gives the required second moment without replacing the actual law by a reference Gibbs law.

The result concerns the concrete region \(\lambda_2>N^{-1/2}\). It does not establish the actual Gibbs or corner state's weight in that region, control its complement, or complete the leading rank defect. The source correctly makes no claim for another shrinking threshold, the prescribed planar or mass-removal limits, or the low-temperature exponent and coefficient.
