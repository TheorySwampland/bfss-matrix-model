# Spectral-filter heat review

The complete [source](spectral-filter-heat.md), including all twenty-five numbered equations, passed independent review. The [entry](../ENTRY.md), [problem](../input/problem.md), [bounded transverse heat proof](bridge-trace-control.md), [local cluster trace](cluster-local-trace.md), and the coefficient and oscillator estimates in [cluster trace upper control](cluster-trace-upper.md) were read. A separate independent check confirmed the full-fermion annihilator estimate and the arbitrary-root localization at collisions.

The theorem concerns the actual full-singlet Dirichlet operator on the stated spectral-filter region. All fermions and bosonic excitations remain included. It establishes a mass-independent ordered upper envelope for this region's normalized logarithmic heat trace. It does not assert existence of a planar limit or bound the complementary region.

## Equation ledger

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(2) | Smooth even functional calculus, gauge invariance, and interpretation on the Hermitian subspace | Pass |
| (3)–(5) | Exact chamber factor, enlarged-gap constants, complete root-set sum, and ordered upper limit | Pass |
| (6)–(8) | Regular spectral chart, fixed orthogonal root split, and physical local domain | Pass |
| (9)–(10) | Full longitudinal fermion sea and exact scalar zero-point cancellation | Pass |
| (11)–(12) | Full-fermion norm and Casimir normalization for arbitrary root subsets | Pass |
| (13)–(16) | Ordinary-annihilator square, physical form inequality, and retained base operator | Pass |
| (17)–(20) | Bounded Mehler integral, unrestricted excitation trace, infinite-fiber passage, and base trace | Pass |
| (21)–(23) | Rootwise partition, exact summed gradient, and local-domain inclusion | Pass |
| (24)–(25) | Physical min–max localization and complete extensive label cost | Pass |

## Physical domain

For Hermitian \(D\), the map \([D,\cdot]\) is self-adjoint on complex matrix Hilbert–Schmidt space. It is not an endomorphism of the real Hermitian space by itself. The source correctly uses its complex functional calculus: a real even function acts on an entry \(Y_{ab}\) by the real factor \(\phi((\lambda_a-\lambda_b)/r)\), preserving Hermitian symmetry and trace zero. Smooth finite-dimensional functional calculus makes the radius in (2) well defined and smooth at repeated eigenvalues. Conjugation covariance proves gauge invariance.

In the regular ordered chart, the root subset \(S\) determines fixed real coordinate subspaces: both real directions of each selected root belong to \(Z\), and every other root and Cartan direction belongs to \(A\). The residual torus preserves each such space. Neither subspace needs to be a Lie algebra. The radius predicate in (7) is independent of the residual choice of eigenvector phases, so the domain is a genuine gauge-invariant open subset of the regular physical configuration space.

An arbitrary selected-root projector need not extend through collisions. The source does not assume such an extension. For a consecutive block partition, the block-projector interpretation does extend through internal collisions because the block boundaries remain spectrally separated. The fixed-rank collision-capacity argument then gives the same physical form closure for that subcase.

The full one-matrix chart is essential. Multiplication by the Vandermonde removes its squared scalar density, and harmonicity of that polynomial removes the corresponding scalar drift potential. The remaining angular kinetic term is the complete nonnegative square containing both bosonic and fermionic color generators. Dropping this square leaves exactly the stated flat kinetic energy. No bosonic angular term or gauge-orbit volume is omitted separately.

## Fermion and oscillator

With the problem's normalization, each positive root has sixteen complex fermion modes, with longitudinal excitation energy \(\omega_{ab}\) and balanced ground energy \(-8\omega_{ab}\). The sixteen real transverse oscillator coordinates on that root have total zero point \(8\omega_{ab}\). Thus (9) cancels the entire bosonic zero point before any fraction of the number operator is reserved. Cartan bosons have zero frequency. Restricting the resulting nonnegative scalar oscillator to the bounded \(A\)-ball preserves its nonnegativity.

The full-fermion estimate in (11) uses the one-particle matrix identity \(\|\mathsf A_A\|_{\rm HS}^2=32N|A|^2\) and its dimension \(16d\). The Majorana normal form gives \(\|F(A)\|=\|\mathsf A_A\|_1/4\), hence \(\sqrt{32Nd}\,|A|\). Substituting the actual radius \(|A|\le\sqrt N L\) gives \(4\sqrt2\,N\sqrt d\,L\le4\sqrt2\,N^2L\). This estimate applies to all fermion states; it does not require \(A\) to belong to a subalgebra.

The coefficient constant in (12) can be checked independently. For one spatial index, diagonalize its gamma matrix into eight positive and eight negative real Majorana species. Each set is four complex adjoint species, whose gauge Casimir is at most
\[
C_2(8\rho)=80\|\rho\|^2=\frac{20}{3}Nd,
\qquad \|\rho\|^2=\frac{Nd}{12}.
\]
The Yukawa coefficient is \(B_a=\pm(Q_+^a-Q_-^a)\), without an extra numerical factor. The square inequality for these self-adjoint generators gives
\[
\sum_a B_a^2\le\frac{80}{3}Nd.
\]
Eight transverse indices give \(640Nd/3\). Restricting an orthonormal color basis to any selected subset only removes positive squares. This verifies (12) even for a root set that is not closed under commutators.

Expanding the square in (13) gives the mixed coefficient
\[
\frac{\sqrt{\varepsilon\omega_\nu}}
{\sqrt{2\varepsilon N\omega_\nu^2}}
=\frac1{\sqrt{2N\omega_\nu}},
\]
which is precisely the ordinary coordinate coefficient. Each \(B_\nu\) commutes with the bosonic oscillator; different \(B_\nu\) need not commute with one another. Summing the independent positive squares therefore proves
\[
F(Z)\ge-\varepsilon N_Z
-\frac1{2\varepsilon N}\sum_{\nu\in Z}\frac{B_\nu^2}{\omega_\nu^2}
\ge-\varepsilon N_Z-\frac{320d}{3\varepsilon s^2}.
\]
The coefficient sum is \(O(N^3)\), and the oscillator normalization contributes the needed \(1/N\). The final error is \(O(N^2)\). No subtraction of \(\varepsilon\) times the oscillator zero point occurs. The bound is fiberwise in \(D\) and differentiates no \(D\)-dependent annihilator.

After dropping only the nonnegative transverse quartic, transverse regulator, and complete angular square, these inequalities prove (15). The unshifted comparison form \(A_{\mathcal W_S}+Q_A+\gamma N_Z\) is nonnegative. Closed-form extension and physical min–max, rather than operator monotonicity of the exponential, justify the subsequent trace comparison.

## Heat trace

For the Gaussian integral in (18), write \(z=e^{-x}\). Its inverse square obeys
\[
(1-z)^2+\frac{1-z^2}{x}
\ge(1-z)^2+2z=1+z^2\ge1.
\]
The limit at \(x=0\) is \(1/\sqrt2\). The bounded-domain estimate consequently includes all free Cartan coordinates and arbitrarily small unselected-root frequencies. Since the ball has squared radius \(NL^2\), its exponential allowance is exactly \(N^2L^2/\beta\), independently of the dimension of the selected complement.

Every selected root has sixteen ordinary oscillator excitation coordinates. Their unrestricted trace is \((1-e^{-\gamma\beta\omega_{ab}})^{-16}\), with no scalar zero-point factor. This proves both lines of (19). The complete fermion dimension is retained separately as \(2^{8d}\); no selected vacuum or discarded charge sector is used.

The infinite-fiber argument has a fixed comparison Hilbert space. Dirichlet-Laplacian eigenfunctions on the fixed \(A\)-ball and fixed Hermite functions in \(Z\) define nested finite-dimensional spaces independent of \(D\), so their projections commute with the base derivative. Fiber min–max bounds each compressed fiber heat trace by the complete trace in (19).

For a finite compression, the scalar base heat kernel supplies a loop integral of ordered finite-matrix exponentials. Schatten Hölder, with exponents corresponding to the time slices, bounds the absolute value of each ordered matrix trace by the uniform complete fiber trace. This uses positivity of the scalar base kernel; it assumes no positivity for the original fermion kernel.

On a compact subset of \(\mathcal W_S\), all coefficients are bounded, and the selected frequencies have a positive lower bound. The fiber forms are therefore equivalent, after a bounded scalar shift, to a fixed Dirichlet–Hermite form. Product projections converge in that form norm. Compact base exhaustion followed by this fixed-fiber approximation gives a core for the complete nonnegative comparison. Strong Galerkin convergence and lower semicontinuity of positive traces pass the uniform bound to the full fiber.

The selected-gap restriction is retained throughout that argument. Only after the uniform fiber bound is applied does the scalar base domain enlarge to the full chamber. Thus no frequency lower bound is being asserted on the enlarged base. Antisymmetric extension and removal of the scalar center coordinate give precisely \(\mathcal Z_N(\beta,m)\); there is no additional permutation factorial.

## Localization and collision

Collision removal is an exact fixed-rank form statement. On the compact support of a smooth physical vector, the squared Vandermonde gives gap-volume \(O(\eta^3)\), while a gap cutoff has squared gradient \(O(\eta^{-2})\). The resulting extra kinetic contribution is \(O(\eta)\). All multiplication terms are bounded on that support. Invariant smooth approximation inside slightly wider gap margins is available. A rank-uniform capacity constant is unnecessary.

The rootwise multipliers in (21) themselves are global invariant Lipschitz functions of ordered eigenvalues. The tensor product of their two-component sine/cosine vectors has unit norm. Differentiating that tensor product makes cross terms from different roots vanish, since each derivative is perpendicular to its own unit vector. This proves the exact equality in (22), even though different gap gradients are not orthogonal. For each gap the squared trace-metric gradient is two. With the physical kinetic coefficient \(1/(2N)\), the IMS error is exactly bounded by
\[
\kappa_N=\frac{C_\theta^2p}{Nr^2}.
\]

On the closed support of a localized vector, selected gaps are at least \(r\), and unselected gaps are at most \(2r\). The latter directions and the Cartan directions therefore have filter value one. Orthogonality proves (23). A compact core vector in (2), after collision removal, has a strict radius margin and a positive regularity margin. The selected-gap enlargement to \(r/2\) supplies the remaining open-domain margin. Consequently each localized vector belongs to the stated physical local Dirichlet form domain.

Completion of this map is justified by the exact IMS identity and nonnegativity of the original physical Dirichlet forms. The direct-sum Rayleigh quotient is at most the original one plus \(\kappa_N\), so min–max gives (24) with the sign and exponential factor shown.

Using the enlarged gap \(s=r/2\) multiplies the annihilator error by four:
\[
\frac{320\beta d}{3\varepsilon(r/2)^2}
=\frac{1280\beta d}{3\varepsilon r^2}.
\]
The selected-root factor is correspondingly \(h^{16|S|}\), with \(h\) as defined in (3). Summing over all subsets gives \((1+h^{16})^p\), including every one of the \(2^p\) labels. This label cost is extensive. Only the IMS contribution is subplanar. These calculations verify all constants in (4).

At fixed positive mass, the full-space oscillator upper bound for the chamber factor has normalized logarithm tending to zero. Also \(d/N^2\to1\), \(p/N^2\to1/2\), and \(\kappa_N/N^2\to0\). These facts prove (5) in the stated order without assuming a planar limit or differentiability of a limiting pressure.

## Scope

The coverage examples are valid. A root of frequency greater than \(3r\) has filter value zero, so its transverse amplitude can grow without affecting the defining radius. The dense-bridge example has adjacent gaps \(r/2\) and a highest-root gap greater than \(3r\) for \(N\ge8\). It is therefore covered even though those adjacent gaps do not give separated blocks at threshold \(r\).

Every transverse component commuting with \(X_1\) has filter value one. The theorem consequently leaves the sector with unbounded low-frequency transverse radius unresolved. It supplies neither a controlled global cover nor a bound for the full-space Gibbs energy, and it does not establish any of the prescribed full-sequence limits or the \(14/5\) coefficient.
