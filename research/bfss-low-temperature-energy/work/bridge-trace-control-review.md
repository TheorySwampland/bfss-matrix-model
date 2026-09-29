# Bounded transverse heat review

This independent audit read [bounded transverse heat control](bridge-trace-control.md) in full, including its final Hilbert–Schmidt cylinder, exact chamber trace, and energy-envelope statements. The complete [entry](../ENTRY.md), [problem](../input/problem.md), exact [spectral metric](dilute-geometry-review.md), [fermion normalization](pressure-limit.md#fermion-estimate), and [bridged Dirichlet pressure](bridged-complement-pressure.md) fix the conventions and applications.

**Result: pass.** The source proves an actual full-singlet Dirichlet heat bound, including collisions and every fermion state. The fixed Dirichlet fiber projections and physical collision-core argument close the trace passage. No lower spectral gap or normal-tube injectivity assumption is needed.

## Physical core

At each fixed rank, the smallest adjacent eigenvalue gap \(g(X_1)\) is Lipschitz in the ordinary Hilbert–Schmidt metric. On a bounded set of traceless Hermitian matrices, Weyl integration gives

\[
\operatorname{vol}\{g(X_1)<2\epsilon\}\le C_{N,R}\epsilon^3.
\]

For each adjacent pair, its squared gap is a factor of the Vandermonde square. Integrating that gap over length \(2\epsilon\) gives the third power; all other eigenvalue differences are bounded on the compact set. The trace-zero hyperplane still has this gap as a nondegenerate linear coordinate. Intersections of several collision conditions do not worsen the upper bound, because a finite union over single adjacent gaps already covers the set.

A compact smooth physical vector is bounded, as is its gradient. Multiplication by an invariant gap cutoff with gradient \(O(\epsilon^{-1})\) therefore has added gradient-square cost \(O(\epsilon)\). Its remaining kinetic and potential differences vanish on the fixed compact support. Invariant smoothing can preserve a smaller positive gap margin. Thus collision-free compact singlet vectors are a form core for either cylinder's physical Dirichlet realization.

No constant in this capacity argument is required to be uniform in rank. The argument justifies the exact chart at each rank; the final heat estimate has its own explicit uniform constants. It does not impose a positive gap on the completed physical domain.

## Spectral geometry and cancellation

After diagonalizing \(X_1\) in the ordered chamber, the transformed transverse matrices range over a fixed domain independent of the eigenvalues. The inverse metric has the flat eigenvalue and transverse kinetic forms plus the complete nonnegative angular square, including both transverse bosonic and fermionic gauge generators. The source retains this complete square until it is dropped. In particular, it does not discard the transverse bosonic term from an angular covariant derivative.

The Jacobian is a constant times \(\Delta(\lambda)^2\). Multiplication by the positive Vandermonde on the chamber is unitary after constant normalization. Its scalar kinetic correction vanishes because \(\Delta\) is harmonic. One proof is that its Laplacian is an alternating polynomial of degree two below the smallest possible nonzero alternating degree. Removing the center coordinate leaves this identity unchanged, since \(\Delta\) is invariant under common translation.

For every positive root \(a<b\), the eight transverse matrices give sixteen real oscillator coordinates of frequency \(\omega_{ab}=\lambda_b-\lambda_a\). Their total ground energy is \(8\omega_{ab}\). The complete longitudinal fermion operator has lower endpoint \(-8\omega_{ab}\). Hence replacing the latter by its scalar lower endpoint yields the nonnegative full oscillator excitation operator, including all transverse Cartan zero-frequency coordinates.

This replacement is an all-state form bound, not a projection onto the fermion or boson ground state. The later multiplication by \(2^{8(N^2-1)}\) counts the entire original fermion space after residual torus equivariance is forgotten. The ordered chart supplies no additional permutation or gauge-volume factor.

The collision-free physical core maps into the chamber Dirichlet form core. Since the retained base and fiber forms are nonnegative, the physical lower comparison plus its bounded scalar shift controls their sum. Closedness consequently extends the comparison to the actual cylinder form domain.

## Transverse fermion constant

The established one-particle estimate applies to eight matrices by setting its first matrix to zero. With \(d=N^2-1\) and \(Y=(X_2,\ldots,X_9)\), its real antisymmetric matrix has dimension \(16d\) and

\[
\|\mathsf A_Y\|_{\rm HS}^2=32N|Y|^2,
\qquad
\|F(Y)\|=\frac14\|\mathsf A_Y\|_1
\le\sqrt{32Nd}\,|Y|.
\]

All sixteen spinor components remain present; omitting a spatial component does not change the fermion dimension. On the Hilbert–Schmidt cylinder \(|Y|^2<NL^2\), this is at most \(4\sqrt2N\sqrt d\,L\le4\sqrt2N^2L\). On the operator cylinder, \(|Y|^2<8NM^2\), it is at most \(16MN\sqrt d\le16MN^2\). Thus the final coefficient \(16\beta M\), replacing the initial coarser \(64\beta M\), is correct.

## Mehler bound

For one frequency \(\omega>0\), with kinetic coefficient \(1/(2N)\), the shifted Mehler diagonal is exactly

\[
k_\omega(\beta;y,y)
=\left[\frac{N\omega}{\pi(1-e^{-2\beta\omega})}\right]^{1/2}
e^{-N\omega\tanh(\beta\omega/2)y^2}.
\]

At \(\omega=0\), its limit is the free diagonal \((N/(2\pi\beta))^{1/2}\). Direct Gaussian integration with \(x=\beta\omega\) gives

\[
\int e^{-Ny^2/\beta}k_\omega(\beta;y,y)\,dy
=\left[(1-e^{-x})^2+\frac{1-e^{-2x}}x\right]^{-1/2}\le1.
\]

The denominator is at least \(1+e^{-2x}\), because \(\sinh x\ge x\). Its zero-frequency integral is \(1/\sqrt2\), so no limiting divergence appears.

For a Dirichlet domain inside \(|y|^2<R^2\), insert \(1_E\le e^{N(R^2-|y|^2)/\beta}\) into the full-space diagonal integral. Multiplying the one-dimensional bounds gives

\[
\operatorname{Tr}e^{-\beta Q_E^D}\le e^{NR^2/\beta}
\]

in any finite dimension, uniformly over arbitrary nonnegative frequencies. The constant ground-energy shift multiplies both the killed and full kernels by the same positive scalar, so ordinary scalar Dirichlet kernel domination remains applicable.

The resulting fiber factors are \(e^{N^2L^2/\beta}\) and \(e^{8N^2M^2/\beta}\) for the two cylinders. There is no omitted volume, mode-count, or small-gap factor.

## Trace passage

The transverse domain is fixed and bounded. Its Dirichlet Laplacian has compact resolvent, and finite spectral spans exhaust its form domain. These projections preserve the Dirichlet condition and commute with eigenvalue differentiation. Fixed whole-space Hermite projections would not provide that boundary property; the source correctly uses Dirichlet eigenfunctions instead.

For every base point, compression of the nonnegative transverse form has heat trace no larger than the complete fiber heat trace, by min–max. Finite-dimensional Feynman–Kac and Schatten Hölder then bound the coupled trace by this uniform fiber trace times the scalar chamber heat trace. Hölder uses the full time \(\beta\) in each factor's trace after its exponent is multiplied by the number of time steps; no growing \(\beta/n\) trace factor appears.

The same finite-bundle estimate follows from ordinary trace Golden–Thompson and the scalar diagonal base kernel. Neither route needs the varying fiber potential to commute with the base kinetic operator.

On compact base sets the fiber potential is bounded on the fixed transverse domain, so the fiber form norm is equivalent, after a bounded shift, to its Dirichlet-Laplacian form norm. Projection convergence controls transverse derivatives, and commutation controls base derivatives. Compact base exhaustion and embedded Galerkin strong convergence therefore reach the full comparison form. Lower semicontinuity of the positive trace passes the uniform bound and proves trace class.

## Chamber and final constant

With \(z=e^{-\beta m}\), antisymmetric extension identifies the full \(N\)-coordinate chamber oscillator with \(N\) distinct occupied one-dimensional oscillator levels. Its trace is \(z^{N^2/2}/\prod_{j=1}^N(1-z^j)\). Removing the independent center-of-mass oscillator gives exactly

\[
Z_{\rm chamber}(\beta,m)
=\frac{e^{-\beta m(N^2-1)/2}}{\prod_{j=2}^N(1-e^{-j\beta m})}.
\]

This is bounded above by the unrestricted trace-zero oscillator factor \([2\sinh(\beta m/2)]^{-(N-1)}\). Combining the checked constants yields

\[
Z^D_{\mathcal C_{N,L},N,m}(\beta)
\le2^{8d}e^{(4\sqrt2\beta L+L^2/\beta)N^2}
Z_{\rm chamber}(\beta,m).
\]

The operator cylinder is contained in this cylinder at \(L=\sqrt8M\), giving the stated exponent \((16\beta M+8M^2/\beta)N^2\). At fixed positive mass, the looser scalar factor has subplanar logarithm; the exact chamber factor can instead improve the pressure bound by \(-\beta m/2\). Both statements are consistent with the prescribed subsequent mass limit.

## Bridge and energy scope

The entire previously defined bridged region, including its exterior-radius restriction when imposed, lies inside the operator cylinder with \(M=1/8\). Thus its ordered upper pressure is at most

\[
8\log2+2\beta+\frac1{8\beta}.
\]

This is a finite actual Dirichlet upper bound for that dense spectral regime. It does not require moving the bridge trial into a small normal cone or proving a new injective block chart.

The positive bridged lower pressure makes the cylinder pressure at \(\beta\) eventually nonnegative, at each sufficiently small fixed mass. Convexity gives the actual finite-rank cylinder energy bound \(E/N^2\le(2/\beta)[p(\beta/2)-p(\beta)]\). Using the proved heat upper bound at \(\beta/2\) gives the ordered energy upper envelope

\[
2+\frac{16\log2}{\beta}+\frac1{2\beta^2}.
\]

The mass-dependent rank threshold is compatible with the stated order of limits. This conclusion concerns the Dirichlet cylinder Gibbs state. It supplies no full-space energy upper bound, no equality of pressures, and no existence of a rank or mass limit. Configurations whose transverse normalized Hilbert–Schmidt radius is unbounded remain outside the present theorem.
