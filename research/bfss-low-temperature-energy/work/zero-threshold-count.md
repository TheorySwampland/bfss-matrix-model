# Zero-threshold count

This note proves a lower spectral count for the exact BFSS singlet Hamiltonian in [the problem](../input/problem.md). At each fixed rank, the one-matrix infrared multiplicity occurs in every positive physical energy window, with an explicit leading lower coefficient. No energy subtraction or restriction of the physical trace is made. The result supplies no relative upper count, no upper heat-ratio estimate, and no uniform estimate for the prescribed rank-first limit.

The later [full Cartan construction](fixed-rank-cartesian-infrared.md) strengthens this fixed-rank lower bound by using all nine matrix directions and every Cartan fermion state. With \(k=9(N-1)\), it proves \(\liminf m^k\mathscr N_{N,m}(u)\ge256^{N-1}u^k/(N!k!)\). The one-matrix proof below remains a separate exact-compression argument. Matching full-trace upper bounds and relative thermal limits are established in the [rank-two theorem](relative-spectral-bound.md) only.

## Statement

Write \(r=N-1\) and define the unshifted count

\[
\mathscr N_{N,m}(u)
=\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m}),
\qquad u\ge0.
\]

For every fixed \(N\ge2\) and \(u>0\),

\[
\boxed{
\liminf_{m\downarrow0}m^{N-1}\mathscr N_{N,m}(u)
\ge\frac{u^{N-1}}{(N-1)!N!}.
}
\tag{1}
\]

Consequently, for every fixed \(N\ge2\) and \(\beta>0\),

\[
\boxed{
\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)
\ge\frac1{N!\beta^{N-1}}.
}
\tag{2}
\]

The mass limit in both statements is at fixed rank. In particular, (1) means that for every \(c<u^{N-1}/((N-1)!N!)\), one has \(\mathscr N_{N,m}(u)\ge c m^{-(N-1)}\) at all sufficiently small masses, with the mass threshold allowed to depend on \(N,u,c\).

## Exact compression

Use the scalar-envelope isometry \(I_a\), \(a>0\), from [smooth-frequency multiplicity](smooth-multiplicity.md#scalar-envelope). Its range consists of genuine gauge singlets, and its exact compressed quadratic form is

\[
I_a^*H_{N,m}I_a
=-\frac1{2N}\Delta_X+\frac{Nm^2}{2}\operatorname{Tr}X^2+W_{N,a,m}(X),
\qquad
W_{N,a,m}
=2(a^2+m^2)\operatorname{Tr}_{\rm ad}R_X+\frac8N\mathcal B(X).
\tag{3}
\]

This identity holds on conjugation-invariant scalar envelopes. It is a compression of forms, not an assertion that the range is invariant under the full Hamiltonian.

Let

\[
\mathfrak h=\{\lambda\in\mathbb R^N:\textstyle\sum_i\lambda_i=0\},
\qquad
\mathcal C=\{\lambda\in\mathfrak h:\lambda_1<\cdots<\lambda_N\},
\]

with the Euclidean metric induced by \(\operatorname{Tr}X^2=\sum_i\lambda_i^2\). The invariant matrix measure is a constant times \(\Delta(\lambda)^2d\lambda\) on \(\mathcal C\), where \(\Delta=\prod_{i<j}(\lambda_j-\lambda_i)\). Multiplication by \(\Delta\), with the constant normalization included, is unitary from invariant scalar envelopes to \(L^2(\mathcal C,d\lambda)\).

For envelopes supported away from the chamber walls, the transformed kinetic form is exactly that of \(-\Delta_{\mathfrak h}/(2N)\). Indeed, the radial Laplacian is \(\Delta^{-2}\operatorname{div}(\Delta^2\nabla)\), and \(\Delta_{\mathfrak h}\Delta=0\). To verify the last equality, note that the Laplacian preserves alternation under permutations but lowers polynomial degree by two; every alternating polynomial on \(\mathfrak h\) is divisible by the Vandermonde, so the resulting polynomial must vanish. Direct differentiation then gives the claimed kinetic conjugation. The proof below only uses interior compact support and its form closure; it requires no assertion about an unrestricted chamber-wall domain.

## Scaled potential

Fix \(a>0\) independently of \(m\), and put \(z=m\lambda\). The scalar-envelope compression, after the chamber transform and this unitary rescaling, has the form

\[
-\frac{m^2}{2N}\Delta_{\mathfrak h}
+\frac N2|z|^2+W_{N,a,m}(z/m).
\tag{4}
\]

On every compact subset of \(\mathcal C\),

\[
W_{N,a,m}(z/m)\longrightarrow2a(N-1)
\quad\text{uniformly as }m\downarrow0.
\tag{5}
\]

Here is an explicit check. Suppose all gaps on the compact subset satisfy \(|z_i-z_j|\ge\eta>0\). At \(\lambda=z/m\), write

\[
r_{ij}=((\lambda_i-\lambda_j)^2+a^2)^{-1/2}\le m/\eta.
\]

The exact adjoint spectral formulas, including the Cartan contribution and its cancellation in \(\mathcal B\), are

\[
\operatorname{Tr}_{\rm ad}R_X=\frac ra+\sum_{i\ne j}r_{ij},
\qquad
\mathcal B(X)
=\frac2a\sum_{i\ne j}r_{ij}
+\sum_i\left(\sum_{j\ne i}r_{ij}\right)^2.
\tag{6}
\]

Thus

\[
\begin{aligned}
2(a^2+m^2)\frac ra
\le W_{N,a,m}(z/m)
&\le2(a^2+m^2)\left(\frac ra+\frac{Nr m}{\eta}\right)
+\frac{16r m}{a\eta}+\frac{8r^2m^2}{\eta^2}.
\end{aligned}
\tag{7}
\]

Both sides tend to \(2ar\). Constants in this convergence may depend on \(N,a,\eta\).

## Box count

We give the lower semiclassical count by elementary Dirichlet boxes, so no global spectral asymptotic for BFSS is being assumed. Let \(Q_1,\ldots,Q_J\) be finitely many disjoint open cubes in orthonormal coordinates on \(\mathfrak h\), with closures contained in \(\mathcal C\). Let \(\ell_j\) be the side of \(Q_j\), and set

\[
v_j=\sup_{z\in Q_j}\frac N2|z|^2.
\]

For every \(\epsilon>0\), (5) gives \(W_{N,a,m}(z/m)\le2ar+\epsilon\) on their union at all sufficiently small masses. On \(Q_j\), take the Dirichlet kinetic spectral subspace with energies at most

\[
s_j=(u-2ar-\epsilon-v_j)_+,
\]

omitting the cube when the expression before the positive part is nonpositive. Every vector in the direct sum of these subspaces has Rayleigh quotient at most \(u\) for (4).

Zero extension from a cube gives a chamber \(H^1\) function supported away from the walls. Such functions are approximable in form norm by smooth functions supported in the cube. Their inverse Vandermonde transforms are legitimate invariant one-matrix form-domain envelopes. Applying \(I_a\) produces an isometric finite-dimensional subspace of the exact BFSS singlet form domain. Disjoint support makes all inter-cube inner products and form cross terms vanish. Min–max therefore bounds the full physical count from below by the sum of the cube kinetic counts.

The kinetic eigenvalues on a cube of side \(\ell_j\) are

\[
\frac{\pi^2m^2}{2N\ell_j^2}\sum_{k=1}^r n_k^2,
\qquad n_k\in\mathbb N.
\]

Counting lattice points in the positive orthant of a ball, by a Riemann sum whose boundary has zero volume, gives

\[
\lim_{m\downarrow0}m^r
\#\left\{n\in\mathbb N^r:
\frac{\pi^2m^2}{2N\ell_j^2}|n|^2\le s\right\}
=\frac{|Q_j|}{(2\pi)^r}\,\omega_r(2Ns)_+^{r/2},
\tag{8}
\]

where \(\omega_r\) is the unit-ball volume. Hence

\[
\liminf_{m\downarrow0}m^r\mathscr N_{N,m}(u)
\ge\frac1{(2\pi)^r}
\sum_{j=1}^J|Q_j|\omega_r
\bigl(2N(u-2ar-\epsilon-v_j)_+\bigr)^{r/2}.
\tag{9}
\]

Refine a cube grid on a bounded region a positive distance from the chamber walls. The right side converges from lower Riemann sums to the corresponding spatial integral. Then exhaust the chamber by such regions. The integrand has bounded support because of \(N|z|^2/2\), and the chamber walls are finitely many hyperplanes of zero measure. Monotone exhaustion and finally \(\epsilon\downarrow0\) yield

\[
\liminf_{m\downarrow0}m^r\mathscr N_{N,m}(u)
\ge\frac1{(2\pi)^r}
\int_{\mathcal C}\!\int_{\mathfrak h}
\mathbf1\!\left\{
\frac{|p|^2}{2N}+\frac N2|z|^2\le u-2ar
\right\}\,dp\,dz.
\tag{10}
\]

The inequality is trivial if \(u\le2ar\). All finite-dimensional trial spaces were constructed before any limit or exhaustion.

## Phase volume

The permutation group has \(N!\) chambers of equal Euclidean measure in \(\mathfrak h\). The momentum integral in (10) depends on \(z\) only through \(|z|\), so restricting \(z\) to \(\mathcal C\) contributes exactly \(1/N!\).

Put \(q=\sqrt N z\) and \(\xi=p/\sqrt N\). Their combined Jacobian is one, and the energy becomes \((|q|^2+|\xi|^2)/2\). The radius-\(\sqrt{2v}\) ball in \(2r\) dimensions has volume \((2\pi)^r v^r/r!\). Therefore (10) becomes

\[
\liminf_{m\downarrow0}m^r\mathscr N_{N,m}(u)
\ge\frac{(u-2ar)_+^r}{r!N!}.
\tag{11}
\]

The physical Hamiltonian on the left does not depend on the trial parameter \(a\). Inequality (11) holds for every fixed \(a>0\); taking \(a\downarrow0\) only after the mass liminf proves (1).

Since \(H_{N,m}\ge0\), Stieltjes integration, including a possible atom at zero, gives

\[
Z_{N,m}(\beta)
=\beta\int_0^\infty e^{-\beta u}\mathscr N_{N,m}(u)\,du.
\]

Fatou's lemma and (1) now prove

\[
\liminf_{m\downarrow0}m^r Z_{N,m}(\beta)
\ge\frac{\beta}{r!N!}\int_0^\infty e^{-\beta u}u^r\,du
=\frac1{N!\beta^r},
\]

which is (2). No uniformity in the energy-dependent small-mass threshold is needed for this application of Fatou's lemma.

## Scope

The earlier [infrared trace lower bound](thermal-infrared-bound.md#actual-singlet-infrared-lower-bound) already proved a logarithmic divergence with coefficient at least \(N-1\). Equation (1) strengthens the location and coefficient of this lower bound: the same one-matrix infrared power occurs in every positive physical energy window, and (2) removes the fixed \(e^{-6\beta(N^2-1)}\) suppression in that earlier coefficient. This does not identify the actual leading infrared pole of the full trace.

In the [homogeneous counterexample](relative-heat-control.md#homogeneous-counterexample), the count in one fixed low-energy window stays bounded while a higher-threshold channel acquires unbounded multiplicity. Equation (1) rules out that bounded-denominator mechanism for the actual BFSS count. It does not exclude additional BFSS channels with a larger infrared multiplicity above some energy, so it does not bound \(\mathscr N_{N,m}(2u)/\mathscr N_{N,m}(u)\). Because \(E_0(N,m)\ge0\), the same lower bound also holds for the count of \(H_{N,m}-E_0(N,m)\).

The construction keeps \(N\) fixed while removing mass. Its compact-region gap and convergence constants depend on rank, and it supplies no estimate valid for fixed mass as \(N\to\infty\). Neither a mass-uniform Gibbs-energy bound nor any of the full-sequence limits in the problem follows from (1)–(2).

## Verification

The derivation uses the previously checked scalar-envelope form identity and its exact \(\mathcal B\) formula. An independent review checked the compression against those source identities, the chamber measure and kinetic transform, cube zero extension and form-domain transfer, min–max orientation, uniform scaled-potential limit, lattice and phase-volume coefficients, compact exhaustion, order of the trial-parameter limit, and Fatou's lemma. A separate geometric and domain audit confirmed these steps. Both reviews passed without a mathematical correction. No numerical or external spectral asymptotic is used.
