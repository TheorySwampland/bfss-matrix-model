# Bounded transverse heat control

The full singlet heat trace on a cylinder with bounded transverse Hilbert–Schmidt radius admits a rank-uniform upper bound with only \(N-1\) infrared oscillator coordinates. The operator-norm cylinder is a special case. No spectral gap, normal cone, selected vacuum, or block decomposition is required. In particular, this controls the dense spectral bridge region that lies outside the current adapted normal tubes.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), exact [single-matrix spectral geometry](dilute-geometry-review.md), [macroscopic spectral chart](multi-block-entropy.md), and [finite-bundle heat argument](regular-tube-heat.md) were read. The proof below combines the exact chart with a uniform bounded-domain Mehler estimate. Collision removal is justified at the physical form-core level before the chart is used. All nineteen equations, including the Hilbert–Schmidt extension and energy envelope, passed the [complete independent review](bridge-trace-control-review.md).

## Statement

Let \(N\ge2\), \(d=N^2-1\), and \(M,m,\beta>0\). Define the open gauge-invariant cylinder

\[
\mathcal T_{N,M}
=\left\{X:\max_{2\le I\le9}\|X_I\|_{\rm op}<M\right\}.
\tag{1}
\]

Let \(H^D_{\mathcal T_{N,M},N,m}\) be the Dirichlet restriction of the original regulated BFSS Hamiltonian to this cylinder, on its full singlet Hilbert space. Then

\[
\boxed{
\operatorname{Tr}_{\rm singlet}
e^{-\beta H^D_{\mathcal T_{N,M},N,m}}
\le
2^{8d}
\exp\!\left[\left(16\beta M+\frac{8M^2}{\beta}\right)N^2\right]
\left[2\sinh\!\left(\frac{\beta m}{2}\right)\right]^{-(N-1)}.
}
\tag{2}
\]

The same bound holds for every gauge-invariant open subdomain of \(\mathcal T_{N,M}\), by Dirichlet form-domain inclusion. The estimate retains every fermion state and all bosonic excitations. Its constants are independent of the eigenvalue gaps and amplitude of \(X_1\).

For fixed \(M,\beta,m>0\), and also after taking the mass upper limit following the rank upper limit,

\[
\limsup_{N\to\infty}\frac1{N^2}
\log Z^D_{\mathcal T_{N,M},N,m}(\beta)
\le16\beta M+\frac{8M^2}{\beta}+8\log2.
\tag{3}
\]

At \(M=1/8\), the [bridged complement](bridged-complement-pressure.md) is a subdomain of this cylinder. Its heat trace is therefore controlled by (2), despite the absence of any admissible separated adapted tube.

## Physical collision core

The exact spectral chart is first used only where \(X_1\) has simple spectrum. Removing the collision set does not change the physical Dirichlet form closure.

To verify this directly at each fixed rank, start with a compactly supported smooth singlet vector in the cylinder. Let \(g(X_1)\) be the smallest adjacent eigenvalue gap. Eigenvalue Lipschitz bounds give a gauge-invariant cutoff \(\chi_\varepsilon(X_1)\), zero for \(g\le\varepsilon\) and one for \(g\ge2\varepsilon\), with

\[
|\nabla\chi_\varepsilon|\le C_N\varepsilon^{-1}
\]

almost everywhere. Smooth invariant approximation may be taken within slightly wider gap margins. On any compact matrix set,

\[
\operatorname{vol}\{g(X_1)<2\varepsilon\}
\le C_{N,R}\varepsilon^3.
\tag{4}
\]

Indeed, the Hermitian spectral measure contains the squared Vandermonde. A union over adjacent pairs reduces (4) to integrating one squared gap over an interval of length \(O(\varepsilon)\); all other eigenvalue factors and the remaining compact integrations are bounded. The center-of-mass constraint leaves that relative coordinate unchanged.

The cutoff-gradient contribution on the compact smooth vector is therefore \(O(\varepsilon^{-2}\varepsilon^3)=O(\varepsilon)\). All other kinetic terms converge by dominated convergence, and every multiplication term is bounded on the compact support. Thus collision-free invariant compact cores are dense in the prescribed Dirichlet form domain. This is the relevant codimension-three capacity statement, proved without imposing a positive spectral gap on the final domain.

## Exact spectral comparison

Write \(X_1=gDg^{-1}\), with

\[
D=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),
\qquad \lambda_1<\cdots<\lambda_N,
\qquad \sum_a\lambda_a=0.
\]

Let \(\mathcal W_N\) denote this ordered chamber in the flat \((N-1)\)-dimensional trace-zero hyperplane, and write \(Y_I=g^{-1}X_Ig\), \(2\le I\le9\). The fiber domain

\[
\mathcal D_{N,M}
=\left\{(Y_2,\ldots,Y_9):
Y_I\text{ traceless Hermitian},\quad \|Y_I\|_{\rm op}<M\right\}
\tag{5}
\]

is fixed, independent of \(\lambda\), and bounded in its \(8d\) real coordinates.

The exact spectral measure is \(c_N\Delta(\lambda)^2d\lambda\,dY\,d\mu_{SU(N)/T}\), where \(\Delta=\prod_{a<b}(\lambda_b-\lambda_a)>0\). A singlet is a residual-torus-equivariant section of the complete transverse and fermion space. Multiplication by \(c_N^{1/2}\Delta\) gives its flat-measure isometry. The scalar polynomial \(\Delta\) is harmonic on the trace-zero hyperplane. Therefore the exact kinetic form after this transformation is

\[
\frac1{2N}\int\left(|\nabla_\lambda u|^2+|\nabla_Yu|^2\right)
+\frac1{2N}\int\sum_{a<b,\,\sigma=1,2}
\frac{\|(Q_B(t_{ab}^\sigma)+Q_F(t_{ab}^\sigma))u\|^2}
{(\lambda_b-\lambda_a)^2}.
\tag{6}
\]

All measures in (6) are flat \(d\lambda\,dY\). This is the exact one-matrix inverse metric, including its bosonic angular generator. Its last term is nonnegative and will be dropped as a complete square. No connection cross term is omitted.

Put \(\omega_{ab}=\lambda_b-\lambda_a\). The part of the potential containing \(D\) is

\[
\frac N2\sum_{I=2}^9\|[D,Y_I]\|_{\rm HS}^2.
\]

In orthonormal real color coordinates this is a harmonic oscillator potential of frequency \(\omega_{ab}\) on sixteen coordinates per positive root; the \(8(N-1)\) transverse Cartan coordinates have frequency zero. The bosonic zero point is

\[
E_B(D)=8\sum_{a<b}\omega_{ab}.
\tag{7}
\]

The exact longitudinal fermion operator satisfies \(F(D)\ge-E_B(D)1\) on its complete Fock space. Define the nonnegative scalar transverse Dirichlet operator

\[
\mathcal Q_D^D
=-\frac{\Delta_Y}{2N}
+\frac N2\sum_{I>1}\|[D,Y_I]\|_{\rm HS}^2-E_B(D)
\quad\text{on }\mathcal D_{N,M}.
\tag{8}
\]

Nonnegativity follows by ordinary oscillator square completion on the whole transverse space and subsequent Dirichlet restriction. It holds however small the frequencies are.

For the remaining Yukawa multiplication operator, use the complete-fermion Hilbert–Schmidt bound. Its real antisymmetric one-particle matrix \(\mathsf A_Y\) has dimension \(16d\) and obeys \(\|\mathsf A_Y\|_{\rm HS}^2=32N|Y|^2\), by the color Casimir and \(\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ}\). The Majorana normal form gives \(\|F(Y)\|=\|\mathsf A_Y\|_1/4\). Therefore

\[
\left\|\sum_{I=2}^9 F_I(Y_I)\right\|
\le\sqrt{32Nd}\,|Y|
\le16MN\sqrt d\le16MN^2.
\tag{9}
\]

This is an all-state operator bound. Drop the positive transverse quartic and transverse regulator, but retain the longitudinal regulator. Equations (6)–(9) give on the collision-free physical core

\[
\widetilde H^D_{\mathcal T_{N,M},N,m}
\ge
-\frac{\Delta_\lambda}{2N}
+\frac{Nm^2}{2}|\lambda|^2
+\mathcal Q_D^D-16MN^2.
\tag{10}
\]

The retained scalar form is nonnegative. The core approximation above and closed-form extension therefore preserve (10) on the full physical Dirichlet domain. Forgetting residual torus equivariance enlarges the comparison Hilbert space. The complete fermion factor then contributes its dimension \(2^{8d}\). The ordered chamber introduces no permutation factorial.

## Uniform bounded-domain Mehler estimate

The needed fiber statement is independent of matrix structure. Let

\[
Q_{\boldsymbol\omega}
=\sum_{j=1}^{D}
\left[-\frac{\partial_j^2}{2N}
+\frac{N\omega_j^2}{2}y_j^2-\frac{\omega_j}{2}\right],
\qquad \omega_j\ge0.
\]

For every bounded open \(E\subset\{|y|^2<R^2\}\), its Dirichlet heat trace satisfies

\[
\boxed{
\operatorname{Tr}e^{-\beta Q_{\boldsymbol\omega,E}^D}
\le\exp\!\left(\frac{NR^2}{\beta}\right).
}
\tag{11}
\]

To prove this, Dirichlet heat-kernel domination by the full-space scalar kernel gives an upper bound by the integral of its diagonal over \(E\). For one coordinate of positive frequency, the shifted Mehler diagonal is

\[
k_\omega(\beta;y,y)
=\left[\frac{N\omega}{\pi(1-e^{-2\beta\omega})}\right]^{1/2}
\exp[-N\omega\tanh(\beta\omega/2)y^2].
\tag{12}
\]

For \(\omega=0\) this is the free diagonal \((N/(2\pi\beta))^{1/2}\). Insert

\[
1_E(y)\le\exp\left[\frac N\beta(R^2-|y|^2)\right].
\]

The resulting full-space integral factorizes. With \(x=\beta\omega\), each one-dimensional factor is

\[
\begin{aligned}
I(x)
&=\int_{\mathbb R}e^{-Ny^2/\beta}k_\omega(\beta;y,y)\,dy\\
&=\left[(1-e^{-x})^2+\frac{1-e^{-2x}}x\right]^{-1/2}
\le1.
\end{aligned}
\tag{13}
\]

Indeed, \((1-e^{-2x})/x=2e^{-x}\sinh(x)/x\ge2e^{-x}\), so the bracket is at least \(1+e^{-2x}\ge1\). At \(x=0\) its continuous value is \(I(0)=1/\sqrt2\). This proves (11), including zero modes, with no factor depending on dimension or frequency ratios.

The fiber domain (5) obeys \(|Y|^2\le8NM^2\). Applying (11) to its \(8d\) oscillator coordinates gives the uniform estimate

\[
\boxed{
\sup_{D\in\mathcal W_N}
\operatorname{Tr}e^{-\beta\mathcal Q_D^D}
\le\exp\!\left(\frac{8N^2M^2}{\beta}\right).
}
\tag{14}
\]

There is no small-gap denominator and no hidden \(N^2\log N\) factor. The scalar Dirichlet kernel comparison is legitimate even though the oscillator includes a constant negative shift: that shift multiplies both kernels by the same positive factor at fixed \(D\).

## Base and fiber trace

Let \(P_R\) project onto the first \(R\) Dirichlet-Laplacian eigenfunctions of the fixed bounded domain \(\mathcal D_{N,M}\). These projections are independent of \(D\), so they commute with all base derivatives. Compress the nonnegative fiber form to

\[
B_R(D)=P_R\mathcal Q_D^D P_R\ge0.
\]

Fiber min–max and (14) give

\[
\operatorname{tr}e^{-\beta B_R(D)}
\le\exp(8N^2M^2/\beta).
\tag{15}
\]

On this finite trivial bundle, use the scalar base operator

\[
A_{\mathcal W_N}
=-\frac{\Delta_\lambda}{2N}+\frac{Nm^2}{2}|\lambda|^2
\]

with the base Friedrichs realization. The finite-bundle Feynman–Kac and Schatten Hölder argument from [regular-tube heat](regular-tube-heat.md#finite-bundle-heat-estimate) applies directly. Along a base loop, Hölder bounds the ordered fiber product by the uniform complete trace in (15). Therefore

\[
\operatorname{Tr}e^{-\beta(A_{\mathcal W_N}+B_R)}
\le e^{8N^2M^2/\beta}
\operatorname{Tr}e^{-\beta A_{\mathcal W_N}}
\le e^{8N^2M^2/\beta}
\left[2\sinh(\beta m/2)\right]^{-(N-1)}.
\tag{16}
\]

Only the scalar base domain is enlarged in the last inequality. Its full-space oscillator frequency is \(m\) in \(N-1\) orthonormal coordinates. No connection is continued through a collision: the comparison here is already a scalar flat-base form, with the collision-free physical core embedded into its chamber Friedrichs domain.

One may keep the exact chamber trace instead of the last factor in (16), thereby sharpening (2). It is

\[
\boxed{
\operatorname{Tr}e^{-\beta A_{\mathcal W_N}}
=\frac{e^{-\beta m(N^2-1)/2}}
{\prod_{j=2}^N(1-e^{-j\beta m})}.
}
\tag{17}
\]

For a direct proof, the full \(N\)-coordinate ordered-chamber oscillator is unitarily equivalent, by antisymmetric extension, to the antisymmetric sector of \(N\) one-dimensional oscillators. Summing the distinct occupied levels gives \(z^{N^2/2}/\prod_{j=1}^N(1-z^j)\), where \(z=e^{-\beta m}\). The center-of-mass coordinate separates from the chamber and contributes \(z^{1/2}/(1-z)\). Dividing gives (17). This exact factor is no larger than the full trace-zero-space factor used in (2).

The infinite-fiber passage uses the fixed Dirichlet-Laplacian form core. On every compact subset of the chamber, the fiber potential in (8) is bounded on \(\mathcal D_{N,M}\). The fiber form norm is therefore equivalent, up to a bounded scalar shift, to the Dirichlet-Laplacian form norm. Its spectral projections converge in that norm, and commute with \(\partial_\lambda\). Compact base exhaustion then proves density of the finite projected forms in the full nonnegative comparison form. Galerkin strong convergence and lower semicontinuity of the positive trace pass (16) to the complete fiber operator. This proves trace class as part of the estimate.

Finally, apply physical min–max to (10), multiply by the scalar factor \(e^{16\beta MN^2}\), and retain the full fermion multiplicity \(2^{8d}\). This proves (2). No operator-monotonicity claim for exponentials and no infinite-dimensional bundle Feynman–Kac assertion is needed.

## Hilbert–Schmidt cylinder

The proof only needs a bound on the joint transverse radius. For \(L>0\), define

\[
\mathcal C_{N,L}
=\left\{X:\sum_{I=2}^9\operatorname{Tr}X_I^2<NL^2\right\}.
\]

Its fixed fiber is a Euclidean ball of radius \(\sqrt N L\). The complete-fermion estimate (9) gives \(\|F(Y)\|\le4\sqrt2N\sqrt d\,L\le4\sqrt2N^2L\), while (11) gives the fiber trace bound \(e^{N^2L^2/\beta}\). Every chart, collision-core, and Galerkin step is unchanged. Hence

\[
\boxed{
Z^D_{\mathcal C_{N,L},N,m}(\beta)
\le2^{8d}
e^{(4\sqrt2\beta L+L^2/\beta)N^2}
\frac{e^{-\beta m(N^2-1)/2}}
{\prod_{j=2}^N(1-e^{-j\beta m})}.
}
\tag{18}
\]

The simpler scalar factor in (2) may replace the chamber factor. This estimate allows individual transverse operator norms to grow with rank, provided the joint normalized Hilbert–Schmidt radius remains bounded. Since \(\mathcal T_{N,M}\subset\mathcal C_{N,\sqrt8M}\), (18) also gives the operator-cylinder constants in (2) directly.

## Cylinder energy envelope

At \(M=1/8\), the [bridged Dirichlet lower bound](bridged-complement-pressure.md) is supported inside \(\mathcal T_{N,1/8}\). For each fixed \(\beta>0\), it implies that

\[
p_{N,m}^{\mathcal T}(\beta)
=N^{-2}\log Z^D_{\mathcal T_{N,1/8},N,m}(\beta)\ge0
\]

for all sufficiently large \(N\), at each sufficiently small fixed positive \(m\). The cylinder Dirichlet Hamiltonian is nonnegative because it is a restriction of the original nonnegative singlet form. Convexity in \(\beta\), without any rank-limit differentiability assumption, gives the finite-rank bound

\[
\frac{\operatorname{Tr}(H^D_{\mathcal T,N,m}e^{-\beta H^D_{\mathcal T,N,m}})}
{N^2Z^D_{\mathcal T,N,m}(\beta)}
\le\frac2\beta
\left[p_{N,m}^{\mathcal T}(\beta/2)-p_{N,m}^{\mathcal T}(\beta)\right].
\]

Use (2) at \(\beta/2\) and drop the eventually nonnegative second pressure. The scalar oscillator factor has vanishing normalized logarithm at fixed positive mass. Therefore the actual cylinder energy has the ordered upper envelope

\[
\boxed{
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\frac{\operatorname{Tr}(H^D_{\mathcal T_{N,1/8},N,m}
e^{-\beta H^D_{\mathcal T_{N,1/8},N,m}})}
{N^2Z^D_{\mathcal T_{N,1/8},N,m}(\beta)}
\le2+\frac{16\log2}{\beta}+\frac1{2\beta^2}.
}
\tag{19}
\]

This is an energy-envelope estimate for this Dirichlet cylinder. It asserts neither convergence of its pressure or energy nor an upper bound for the full-space Gibbs energy.

## Scope

The cylinder can contain dense spectra, exact eigenvalue collisions, noncommuting transverse matrices, and arbitrarily large longitudinal amplitude. All are covered by the same actual singlet Dirichlet estimate. It supplies an upper trace comparison for the previously uncovered bridged family, rather than only a variational statement about that family.

This does not cover configurations whose joint transverse normalized Hilbert–Schmidt radius is unbounded for every available choice of distinguished direction. Constructing a global localization with controlled kinetic cost remains a separate task. Neither the full rank and mass limits nor the prescribed low-temperature coefficient follows from this cylinder bound alone.
