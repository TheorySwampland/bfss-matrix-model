# Block normal heat review

This independent audit covers the complete [block normal heat theorem](block-normal-heat.md), including its physical kinetic comparison, quotient measure, full fiber trace, domain enlargement, infinite-fiber passage, and scalar volume. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The nonlinear input was checked against [block normal completion](block-normal-completion.md), and the finite-bundle argument against [regular-tube heat](regular-tube-heat.md#finite-bundle-heat-estimate).

The theorem passes under its stated assumptions. It is an actual singlet Dirichlet heat bound on the specified injective adapted tube, with bounded internal amplitudes, unrestricted relative centers, and a mass-independent separation condition. It is not a global collision decomposition or a bound on the multiplication-weighted Gibbs probability of the tube.

## Geometric and physical comparison

The partial-branch horizontal argument does not assume commuting frequency operators. Along a block-diagonal variation \(H\), an orthonormal orbit frame can be chosen with \(U^*U'=0\). Since its derivative is cross block and orthogonal to the orbit space, it is intrinsically normal. Differentiating \(\mathcal L_BK=U\) then gives exactly

\[
K'=-\mathcal L_B^+\mathcal L'_HK,
\qquad U'=(1-UU^*)\mathcal L'_HK.
\]

The fixed block-diagonal frame and this orbit frame are intrinsically parallel along the chosen base curve. Thus differentiating the displayed shape matrix computes its covariant derivative. The estimates for \(W'\) and \(\mathsf S_Y'\) follow from the inverse-gap bound, the full color Casimir, and \(\|C_Y\mathcal L_B^+\|\le6a/r\). No largest background amplitude or frequency ratio enters.

The bound on the internal derivative applies to the complete linear functional of an arbitrary \(H\), so no additional factor equal to the tangent dimension belongs in the squared gradient. The orbital part follows from gauge invariance with its compensating normal drift retained. These facts give the source's horizontal Jacobian bound with the same constant as the regular-stratum calculation.

On \(a\le r/32\), the shape bound gives \(\kappa_{\mathrm{shape}}=5/16\). Removing the real horizontal Jacobian drift therefore retains \(64/(441N)\) times the unitary-connection derivative norm and costs at most \(N^2/(40r^2)\). Rounding to \(1/(8N)\) and using \(N^2\le4d/3\) gives precisely the source's error \(d/(30r^2)\). The connection remains in the retained form; it has not been replaced by an ordinary derivative or identified with a frozen internal Hamiltonian.

The amplitude hypothesis \(M\le r/100\) implies

\[
\|2\mathscr C\|\le64M^2<r^2/2,
\qquad
\|\mathcal C_{\mathrm{Clifford}}\|\le144M^2<r^2/2.
\]

The first constant uses eight off-diagonal spatial blocks in each row; the second uses 36 Clifford two-forms. Thus both fast excitation gaps are at least \(r/2\). The normal cone \(a<r/(64\sqrt2)\) is exactly the cone required by the nonlinear theorem with \(\rho_{\mathrm f}=r/\sqrt2\).

That theorem retains \((5/16)N_b+F_{\mathrm{exc}}\), costs \(2064d/r^2\), and loses at most \(2(1+2\sqrt2)V_{\mathrm{int}}/r^3\). Since \(r\ge2\), the remaining internal quartic coefficient is nonnegative. Dropping it is legitimate here because the internal Yukawa operator is bounded separately, rather than treated as an unchanged supersymmetric internal Hamiltonian.

The bound \(\|F_{\mathrm{int}}\|\le72M\sum_pn_p^2\le72Md\) retains the complete internal fermion space. It follows from the one-particle trace norm and the prescribed CAR normalization. It uses \(k\ge2\) in the last inequality and introduces no inverse power of the mass.

The scalar mass splits orthogonally into center, internal, and normal terms. Retaining the full center mass and dropping the other two is favorable. The three geometric and nonlinear errors satisfy

\[
2064d+11q+d/30\le2076d.
\]

Consequently the physical comparison in equation (13) of the source has the claimed uniform shift. Every retained form on its right is nonnegative.

## Quotient and density

For one unordered block pair, the real cross-orbit Gram matrix is the realification of \(S_{ps}\). Its determinant is \((\det_{\mathbb C}S_{ps})^2\), so the orbit-volume density is

\[
J_0(B)=\prod_{p<s}\det_{\mathbb C}S_{ps}.
\]

There is no further factor one half in \(\log J_0\). A singlet becomes a section equivariant under the residual block group and finite label transformations, over all labeled block-diagonal coordinates. Internal gauge orbits remain inside those coordinates. Fixed Haar and covering constants change the normalization of the quotient isometry, not the spectrum or heat trace. Forgetting equivariance enlarges the comparison space; an additional permutation factorial must not be inserted.

After dropping the positive cross-orbit derivative squares, the remaining base connection is unitary. Flattening \(J_0\) at kinetic coefficient \(1/(8N)\) gives exactly

\[
V_0=\frac{\Delta_B\log J_0}{16N}
+\frac{|\nabla_B\log J_0|^2}{32N}.
\]

The determinant positivity proof was independently derived. For one pair, write \(R=S^{-1}\), \(c=n_p+n_s\), and

\[
\Phi(X)=\sum_\alpha T_\alpha XT_\alpha
=1_{n_p}\otimes\operatorname{Tr}_pX
+(\operatorname{Tr}_sX)\otimes1_{n_s}.
\]

This map is positive on Hilbert–Schmidt space and commutes with \(\operatorname{ad}_{D_I}\). Those properties, not complete positivity alone, imply

\[
\operatorname{Tr}\Phi(R)\sum_I D_IRD_I-c\operatorname{Tr}R
=-\frac12\sum_I
\langle[D_I,R],\Phi([D_I,R])\rangle_{\mathrm{HS}}\le0.
\]

The positive Laplacian term is \(18c\operatorname{Tr}R\), while the negative Hessian term is at most \(4c\operatorname{Tr}R\). Thus

\[
\Delta_B\log J_0
\ge14\sum_{p<s}(n_p+n_s)\operatorname{Tr}S_{ps}^{-1}>0,
\qquad V_0\ge0.
\]

Removing the global scalar base direction changes nothing because its induced \(T_\alpha\) is zero. The unitary connection contributes no extra scalar drift when differentiating the fiber norm. The finite noncommuting checks reported in the source verify this identity and its normalization; the operator proof is the partial-trace calculation above.

## Full fiber trace

The real cross-color dimension is \(q\). The adapted normal space therefore has \(8q\) real bosonic coordinates, and the cross fermions have \(8q\) complex excitation modes. The remaining fermions contribute exactly \(2^{8d_0}\). No internal singlet trace, neutral fast sector, or selected vacuum replaces these spaces.

The retained bosonic excitation gap is at least \((5/16)(r/2)=5r/32\); the fermionic gap is at least \(r/2\). Lowering both to the former value gives

\[
\operatorname{Tr}_{\mathcal E_B}
e^{-\beta((5/16)N_b+F_{\mathrm{exc}})}
\le2^{8d_0}\coth(5\beta r/64)^{8q}.
\]

This verifies both the exponent and the argument in the source. Varying fast eigenbases need not commute with the base connection.

Compact-core sections on the physical normal domain may be extended by zero to full normal fibers over its open base projection. This is a favorable Dirichlet form-domain enlargement. The subsequent residual-group and finite-label enlargement is also in the correct min–max direction. The connection stays on the original separated base throughout these steps; it is not extended through a collision locus.

Total-level projections of an isotropic normal oscillator are intrinsic to the Euclidean normal fibers and commute with their orthogonal parallel transport. Tensoring with the entire fermion space preserves this property. The resulting finite-rank bundles are parallel, even though their projections need not commute with the varying-frequency fast operator. Fiber Rayleigh–Ritz bounds each compressed fast heat trace by the complete fiber bound above.

On a finite bundle, the Feynman–Kac loop expression contains unitary transports, including possible endpoint holonomy. Schatten Hölder bounds its matrix trace by the complete fiber heat bound, rather than by the bundle dimension. Integrating against the scalar Dirichlet loop measure proves the claimed finite-bundle comparison. No operator-valued monotonicity of the exponential is used.

The infinite-fiber passage is justified on compact base sets, where the fast form is bounded above and below by fixed isotropic oscillator forms up to bounded constants. Parallel Hermite projections converge in both fast and horizontal form norms. Radial normal cutoffs approximate finite-Hermite sections in the **enlarged full-fiber comparison form**; they are not being asserted to approximate them inside the original bounded physical normal cone. Compact base exhaustion and Galerkin convergence then give strong convergence of the embedded semigroups. Lower semicontinuity of the positive trace passes the uniform estimate to the complete fibers and establishes trace class.

## Scalar factor and closure

Only after the bundle trace estimate is established is the scalar base domain enlarged. The center metric is \(\sum_pn_p|dc_p|^2\), with its global center removed. In orthonormal coordinates it has dimension \(9(k-1)\), and

\[
-\frac{\Delta_C}{8N}+\frac{Nm^2}{2}|C|^2
\]

has frequency \(m/2\). Its exact heat factor is \([2\sinh(\beta m/4)]^{-9(k-1)}\), without a further block-rank determinant.

The internal operator-norm ball lies in the Hilbert–Schmidt ball of radius \(\sqrt{n_p}M\). Multiplying that volume by the free diagonal kernel at coefficient \(1/(8N)\) gives exactly

\[
\left[
\frac{(2Nn_pM^2/\beta)^{d_p/2}}
{\Gamma(1+d_p/2)}
\right]^9.
\]

The gamma-function bound and \(d_p\ge3n_p^2/4\) give the stated base constant \(4\sqrt{e/3}\,M/\sqrt\beta\). The remaining rank factor is controlled by
\(\sum_p n_p^2\log(N/n_p)\le N^2/e\), producing \(e^{9N^2/(2e)}\). Rank-one factors have exponent zero. This checks every scalar factor in equation (4), including the absence of an \(N^2\log N\) term.

Unlike the earlier comparison with unbounded internal amplitudes, the present internal signed multiplication term has a uniform scalar lower bound. The retained connection form, fast excitation, and center mass are nonnegative. The physical compact-core comparison therefore extends by Friedrichs closure over the stated base even when its relative centers are unbounded. Compact exhaustion supplies the later Galerkin argument without requiring globally bounded fast frequencies or connection coefficients.

All hypotheses concerning the selected embedded branch, normal-map injectivity, internal amplitude, gap, and normal cone remain necessary to this conclusion. The sole mass-dependent factor has exponent at most \(9(N-1)\), so it is subplanar at each fixed positive mass before taking the outer mass limit. This establishes the asserted local mass-uniform pressure envelope, but does not prove global coverage, IMS overlap control, Gibbs position weights, or any requested full-sequence thermal limit.
