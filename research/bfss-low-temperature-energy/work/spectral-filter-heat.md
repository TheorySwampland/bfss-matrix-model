# Spectral-filter heat control

The full singlet Dirichlet heat trace has a mass-independent planar upper bound on a region where only the transverse components with small longitudinal spectral frequency have bounded normalized Hilbert–Schmidt radius. Components with large frequency have unrestricted amplitude. This strictly enlarges the [bounded transverse cylinder](bridge-trace-control.md), permits dense longitudinal spectral bridges, and retains the complete fermion space and every bosonic excitation.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The proof uses the exact one-matrix geometry and collision-core argument from [bounded transverse heat control](bridge-trace-control.md), the ordinary-annihilator estimate from [cluster trace upper control](cluster-trace-upper.md#cross-coordinate-yukawa-estimate), and a rootwise IMS partition. All twenty-five equations and the complete domain and heat-trace argument passed the [independent review](spectral-filter-heat-review.md). Unlike the earlier block partition, the rootwise partition has an explicitly extensive \(O(N^2)\) label entropy. Its coefficient is independent of mass.

## Region and theorem

Let \(N\ge2\), \(d=N^2-1\), \(p=N(N-1)/2\), and \(L,r,m,\beta>0\). Fix an even smooth function \(\phi:\mathbb R\to[0,1]\) such that

\[
\phi(s)=1\quad (|s|\le2),\qquad
\phi(s)=0\quad (|s|\ge3).
\tag{1}
\]

The operator \(\operatorname{ad}_{X_1}=[X_1,\cdot]\) is self-adjoint on the complex Hilbert–Schmidt matrix space. Since \(\phi\) is even, \(\phi(\operatorname{ad}_{X_1}/r)\) preserves the real Hermitian subspace. Define the open gauge-invariant region

\[
\mathcal B_{N,L,r}
=\left\{X:\sum_{I=2}^9
\left\|\phi(\operatorname{ad}_{X_1}/r)X_I\right\|_{\rm HS}^2
<NL^2\right\}.
\tag{2}
\]

Smooth matrix functional calculus makes this a smooth defining function even at repeated eigenvalues. Let \(H^D_{\mathcal B,N,m}\) be the Dirichlet restriction of the original regulated BFSS Hamiltonian to this region, on the complete singlet Hilbert space.

Choose a smooth nondecreasing function \(\theta:[0,\infty)\to[0,\pi/2]\) which is zero on \([0,1]\), equals \(\pi/2\) on \([2,\infty)\), and obeys \(\|\theta'\|_\infty=C_\theta\). Fix \(0<\varepsilon<1\), and write \(\gamma=1-\varepsilon\). Define

\[
\begin{aligned}
\mathcal Z_N(\beta,m)
&=\frac{e^{-\beta m(N^2-1)/2}}
{\prod_{j=2}^N(1-e^{-j\beta m})},\\
h&=(1-e^{-\gamma\beta r/2})^{-1},\qquad
\kappa_N=\frac{C_\theta^2p}{Nr^2}.
\end{aligned}
\tag{3}
\]

Then the actual local trace satisfies

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\mathcal B,N,m}}
\le{}&2^{8d}\mathcal Z_N(\beta,m)(1+h^{16})^p\\
&\times\exp\!\left[
\left(4\sqrt2\,\beta L+\frac{L^2}{\beta}\right)N^2
+\frac{1280\beta d}{3\varepsilon r^2}
+\beta\kappa_N\right].
\end{aligned}}
\tag{4}
\]

In particular, the ordered rank-first, mass-second upper envelope is finite:

\[
\boxed{
\begin{aligned}
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\mathcal B,N,m}}
\le{}&8\log2+4\sqrt2\,\beta L+\frac{L^2}{\beta}
+\frac{1280\beta}{3\varepsilon r^2}\\
&+\frac12\log(1+h^{16}).
\end{aligned}}
\tag{5}
\]

Every constant on the right is independent of mass. The sharper chamber factor in (3) may be replaced by \([2\sinh(\beta m/2)]^{-(N-1)}\). Thus the remaining explicit infrared factor has only \(N-1\) coordinates. No planar limit is asserted.

## Fixed root set

The local ingredient does not require a Lie subalgebra or a color-block partition. Work first where \(X_1\) has simple spectrum, and order its eigenvalues:

\[
X_1=gDg^{-1},\qquad
D=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),\qquad
\lambda_1<\cdots<\lambda_N,\qquad
\sum_a\lambda_a=0.
\tag{6}
\]

Write \(Y_I=g^{-1}X_Ig\) for \(I>1\), and let \(S\) be any subset of the \(p\) positive roots \((a,b)\), \(a<b\). Set \(q=|S|\). Let \(Z_I\) contain both real color coordinates on roots in \(S\), and let \(A_I=Y_I-Z_I\). Thus \(A_I\) includes every Cartan coordinate and all roots outside \(S\). This is a fixed orthogonal decomposition in the ordered spectral chart, preserved by the residual torus.

For \(s>0\), define the physical open domain \(\Omega_{S,L,s}\) in the regular locus by

\[
\lambda_b-\lambda_a>s\quad ((a,b)\in S),\qquad
|A|^2:=\sum_{I=2}^9\|A_I\|_{\rm HS}^2<NL^2.
\tag{7}
\]

There is no bound on \(Z\) or on any longitudinal amplitude. Defining this domain in the regular locus avoids asserting that an arbitrary selected-root projector extends smoothly through eigenvalue collisions. Its Hamiltonian is the genuine physical singlet Dirichlet restriction. If \(S\) consists of cross roots for a consecutive block partition, the block projectors do extend through internal collisions; the collision-core argument below identifies the same form closure on that enlarged domain.

For every \(S\), the fixed-root estimate is

\[
\boxed{
\begin{aligned}
Z^D_{\Omega_{S,L,s},N,m}(\beta)
\le{}&2^{8d}\mathcal Z_N(\beta,m)
(1-e^{-\gamma\beta s})^{-16q}\\
&\times\exp\!\left[
\left(4\sqrt2\,\beta L+\frac{L^2}{\beta}\right)N^2
+\frac{320\beta d}{3\varepsilon s^2}\right].
\end{aligned}}
\tag{8}
\]

When \(S\) is empty, the final error is zero and the excitation factor is one. In that case the proof gives exactly the Hilbert–Schmidt cylinder estimate.

## Exact form comparison

Multiplication by the positive Vandermonde, with the fixed spectral-measure normalization, is the exact flat-measure isometry for singlets. Since the Vandermonde is harmonic on the trace-zero eigenvalue hyperplane, the transformed kinetic form is the flat kinetic form in \(\lambda,A,Z\), plus the full nonnegative gauge-orbit square. In the notation of [the exact chart](bridge-trace-control.md#exact-spectral-comparison), that last term contains \(Q_B+Q_F\); its bosonic angular generator is retained until the complete square is dropped. Forgetting residual torus equivariance later enlarges the comparison Hilbert space.

Put \(\omega_{ab}=\lambda_b-\lambda_a>0\). The sixteen real transverse oscillator coordinates on each positive root have frequency \(\omega_{ab}\), and their zero point is \(8\omega_{ab}\). On the complete fermion space the longitudinal Yukawa term therefore obeys

\[
F(D)\ge-8\sum_{a<b}\omega_{ab}\,1.
\tag{9}
\]

Drop the nonnegative transverse quartic and transverse regulator, and retain the full longitudinal regulator. Split the zero-point-shifted transverse oscillator into \(Q_A(D)\) and \(N_Z(D)\). The first acts on the bounded ball \(E_S=\{A:|A|^2<NL^2\}\), has Dirichlet boundary condition, and includes the free transverse Cartan coordinates. The second is the unrestricted scalar number operator on the \(16q\) selected-root coordinates:

\[
\begin{aligned}
Q_A(D)&=-\frac{\Delta_A}{2N}
+\frac N2\sum_{I>1}\|[D,A_I]\|_{\rm HS}^2
-8\sum_{(a,b)\notin S}\omega_{ab},\\
N_Z(D)&=\sum_{\nu\in Z}\omega_\nu a_\nu^\dagger a_\nu,\qquad
Q_A(D)\ge0,\quad N_Z(D)\ge0.
\end{aligned}
\tag{10}
\]

Nonnegativity of \(Q_A\) follows first on the whole \(A\) space by oscillator square completion, and then on its Dirichlet form restriction. Write \(F(Y)=F(A)+F(Z)\) using linearity in the bosonic coordinate; both summands still act on all fermions.

The full-fermion Hilbert–Schmidt estimate gives

\[
\|F(A)\|\le\sqrt{32Nd}\,|A|
\le4\sqrt2\,N\sqrt d\,L
\le4\sqrt2\,N^2L.
\tag{11}
\]

For the remaining term, write \(F(Z)=\sum_{\nu\in Z}z_\nu B_\nu\). Each \(B_\nu\) is self-adjoint on the complete fermion space and commutes with bosonic operators. The [reviewed Casimir estimate](cluster-trace-upper.md#cross-coordinate-yukawa-estimate), summed over eight transverse directions and restricted to the selected real color coordinates, gives

\[
\sum_{\nu\in Z}B_\nu^2\le\frac{640}{3}Nd\,1.
\tag{12}
\]

No closure of the selected color space under commutators is used. For every selected coordinate, \(z_\nu=(a_\nu+a_\nu^\dagger)/\sqrt{2N\omega_\nu}\), and

\[
\begin{aligned}
&\varepsilon\omega_\nu a_\nu^\dagger a_\nu
+z_\nu B_\nu+\frac{B_\nu^2}{2\varepsilon N\omega_\nu^2}\\
&\quad=\left(\sqrt{\varepsilon\omega_\nu}\,a_\nu
+\frac{B_\nu}{\sqrt{2\varepsilon N\omega_\nu^2}}\right)^\dagger
\left(\sqrt{\varepsilon\omega_\nu}\,a_\nu
+\frac{B_\nu}{\sqrt{2\varepsilon N\omega_\nu^2}}\right)\ge0.
\end{aligned}
\tag{13}
\]

As \(\omega_\nu>s\), this yields

\[
F(Z)\ge-\varepsilon N_Z(D)-\frac{320d}{3\varepsilon s^2}.
\tag{14}
\]

The subtraction uses the oscillator number operator, so it incurs no loss proportional to the longitudinal zero point. Combining (9)–(14) proves the actual physical form comparison

\[
\widetilde H^D_{\Omega_{S,L,s},N,m}
\ge A_{\mathcal W_S}+Q_A(D)+\gamma N_Z(D)
-4\sqrt2\,N^2L-\frac{320d}{3\varepsilon s^2},
\tag{15}
\]

where \(\mathcal W_S\) is the ordered trace-zero chamber with the selected gaps greater than \(s\), and

\[
A_{\mathcal W_S}
=-\frac{\Delta_\lambda}{2N}+\frac{Nm^2}{2}|\lambda|^2
\quad\text{with its Dirichlet realization}.
\tag{16}
\]

The nonconstant comparison operator on the right of (15) is nonnegative. The inequality extends from compact physical cores by closed-form approximation. It is not an operator-monotonicity claim for the exponential.

## Fiber and base trace

For zero-point-shifted scalar oscillators of arbitrary nonnegative frequencies, the bounded-domain Mehler estimate is

\[
\operatorname{Tr}e^{-\beta Q_E^D}
\le\exp(NR^2/\beta)
\quad\text{if }E\subset\{|y|^2<R^2\}.
\tag{17}
\]

For completeness, dominate the Dirichlet kernel by the full-space shifted Mehler kernel and insert \(1_E\le e^{N(R^2-|y|^2)/\beta}\). Each one-dimensional Gaussian integral is

\[
\left[(1-e^{-x})^2+\frac{1-e^{-2x}}x\right]^{-1/2}\le1,
\qquad x=\beta\omega\ge0,
\tag{18}
\]

with continuous value \(1/\sqrt2\) at zero. The inequality follows from \(\sinh x\ge x\). Thus (17) includes all zero frequencies and is independent of dimension and frequency ratios.

Apply (17) to \(Q_A\), and take the exact unrestricted number-operator trace for \(Z\). On the fixed fiber \(L^2(E_S)\otimes L^2(\mathbb R^{16q})\), this gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta[Q_A(D)+\gamma N_Z(D)]}
&\le e^{N^2L^2/\beta}
\prod_{(a,b)\in S}(1-e^{-\gamma\beta\omega_{ab}})^{-16}\\
&\le e^{N^2L^2/\beta}(1-e^{-\gamma\beta s})^{-16q}.
\end{aligned}
\tag{19}
\]

The fiber is fixed, while its nonnegative scalar operator depends on \(D\). To justify the full trace bound, compress the fiber using a fixed increasing product basis of Dirichlet-Laplacian eigenfunctions on \(E_S\) and unit-frequency Hermite functions on the \(Z\) space. Fiber min–max bounds each finite compression by (19). The finite-bundle heat estimate, proved by scalar base Feynman–Kac and Schatten Hölder along each loop, then bounds its full trace by (19) times \(\operatorname{Tr}e^{-\beta A_{\mathcal W_S}}\).

These projections commute with base derivatives. On compact subsets of \(\mathcal W_S\), the bounded \(A\)-potential and the positive quadratic \(Z\)-potential have form norms equivalent, up to bounded shifts, to the fixed Dirichlet–Hermite form norm. Consequently the product projections form a core after compact base exhaustion. Galerkin convergence and lower semicontinuity of positive heat traces pass the estimate to the infinite fiber. This proves trace class and does not assume an infinite-dimensional matrix-valued Feynman–Kac formula.

Only now enlarge the scalar base from \(\mathcal W_S\) to the full ordered chamber \(\mathcal W_N\). Its exact trace is

\[
\operatorname{Tr}e^{-\beta A_{\mathcal W_S}}
\le\operatorname{Tr}e^{-\beta A_{\mathcal W_N}}
=\mathcal Z_N(\beta,m)
\le[2\sinh(\beta m/2)]^{-(N-1)}.
\tag{20}
\]

Antisymmetric extension identifies the full chamber oscillator with \(N\) one-dimensional fermionic oscillators, and removing its scalar center coordinate gives the exact expression (3). In particular there is no extra permutation factorial or orbit-volume factor. Finally apply physical min–max to (15), forget residual torus equivariance, and retain the full fermion multiplicity \(2^{8d}\). This proves (8).

## Collision core and localization

The region (2) is defined on the original matrix space, including collisions. At fixed \(N\), its smooth compactly supported singlet form core can be approximated by such vectors avoiding repeated eigenvalues of \(X_1\). On a compact matrix set, the volume where the smallest eigenvalue gap is below \(2\eta\) is \(O_{N,R}(\eta^3)\), by the squared Vandermonde. A gauge-invariant gap cutoff has gradient \(O_N(\eta^{-1})\), so its extra kinetic form on a compact smooth vector is \(O_{N,R}(\eta)\). The bounded multiplication terms converge by dominated convergence. This proves the required collision-free core density; the constants need not be uniform in rank because this is an exact form-domain statement at each rank.

On that core, for every subset \(S\) of positive roots define

\[
\chi_S(X_1)
=\prod_{(a,b)\in S}\sin\theta((\lambda_b-\lambda_a)/r)
\prod_{(a,b)\notin S}\cos\theta((\lambda_b-\lambda_a)/r).
\tag{21}
\]

The multipliers are gauge invariant and Lipschitz, \(\sum_S\chi_S^2=1\), and their almost-everywhere derivative satisfies

\[
\sum_S|\nabla\chi_S|^2
=\frac2{r^2}\sum_{a<b}
\theta'((\lambda_b-\lambda_a)/r)^2
\le\frac{2C_\theta^2p}{r^2}.
\tag{22}
\]

Here \(\nabla(\lambda_b-\lambda_a)=P_b-P_a\) has squared Hilbert–Schmidt norm two. Cross terms disappear because the derivative of each unit sine/cosine vector is orthogonal to that vector; pairwise gap gradients need not be orthogonal. Lipschitz continuation suffices for the physical IMS identity.

If \(\chi_S\ne0\), each selected gap is greater than \(r\), while each unselected gap is less than \(2r\). The latter root coordinates, and every Cartan coordinate, have filter value exactly one. Orthogonality therefore gives

\[
|A|^2\le
\sum_{I=2}^9\|\phi(\operatorname{ad}_{D}/r)Y_I\|_{\rm HS}^2
<NL^2.
\tag{23}
\]

Thus \(\chi_S\) sends the collision-free compact core of (2) into the physical Dirichlet form domain of \(\Omega_{S,L,r/2}\). The strict gap enlargement supplies a margin at its selected-gap boundary. Compact support in (2) supplies a margin for the radius in (23). No extension of the individual root projectors through collisions is used. Completion gives an isometry into the direct sum of these local form domains, and the exact IMS identity implies

\[
\boxed{
Z^D_{\mathcal B,N,m}(\beta)
\le e^{\beta\kappa_N}
\sum_{S\subset\{(a,b):a<b\}}
Z^D_{\Omega_{S,L,r/2},N,m}(\beta).
}
\tag{24}
\]

This follows from min–max, or from the corresponding counting-function inequality, and does not use operator monotonicity of heat exponentials. Applying (8) with \(s=r/2\), and using a common error bound including the empty set, gives

\[
\sum_S h^{16|S|}=(1+h^{16})^p.
\tag{25}
\]

Equations (24)–(25) prove (4). There are \(2^p\) labels: their logarithm is of order \(N^2\), not subplanar. Equation (25) keeps their entire cost explicitly. The normalized IMS error is at most \(\beta C_\theta^2/(2Nr^2)\), which vanishes in the first limit. The simpler last factor in (20) has vanishing normalized logarithm at every fixed positive mass. These facts prove (5).

## Coverage and remaining sector

Because the filter is a Hilbert–Schmidt contraction, the complete bounded transverse cylinder \(\sum_{I>1}\operatorname{Tr}X_I^2<NL^2\) is contained in (2). The inclusion is strict: take a diagonal \(D\) with a gap larger than \(3r\), and put an arbitrarily large transverse entry only on that root. The filtered transverse radius is zero. A block region with all cross gaps larger than \(3r\), bounded block-diagonal transverse radius, and unrestricted cross amplitudes is likewise contained in (2), without any internal longitudinal amplitude bound.

Dense bridges are allowed as well. For \(N\ge8\), take \(\lambda_j=(j-(N+1)/2)r/2\). Every adjacent gap is \(r/2\), so the gap graph at threshold \(r\) is connected, while the root \((1,N)\) has gap greater than \(3r\). An arbitrary transverse entry on that root belongs to (2) and eventually leaves every fixed bounded transverse cylinder. This example explains why a selected set of roots is useful even when no separated color-block partition exists.

The bounded quantity still includes every transverse component commuting with \(X_1\), since the filter equals one at zero frequency. In particular, configurations with unbounded transverse commuting block centers are not covered at fixed \(L\). For a general configuration outside (2), the unresolved quantity is its low-frequency transverse radius. No bound for that complementary sector, no controlled cover by rotated copies of (2), and no reduction of the entire valley-tube supremum to this theorem is claimed. The result is an actual enlarged local heat estimate; it does not establish mass removal or the required low-temperature law for the full BFSS thermal state.
