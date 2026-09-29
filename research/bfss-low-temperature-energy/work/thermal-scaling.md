# Thermal scaling

This note derives finite-mass thermal identities and improves the unconditional small-mass energy bound for the precise Hamiltonian and full singlet trace in [the problem](../input/problem.md). It does not establish a mass-uniform energy bound. The useful new estimate is logarithmic in \(1/m\), replacing the inverse-square deterioration of the original [pressure estimate](pressure-limit.md). The dilation calculation also identifies exactly why weighted supersymmetric positivity does not close the remaining gap.

The subsequent [bosonic heat bound](bosonic-heat-bound.md) improves the logarithmic coefficient by retaining quantum confinement and using a cyclic matrix integral. In particular, with \(\ell=\log(1/m)\), it proves \(E_{N,m}(t)\le\frac{27}{4}(1+N^{-1}-2N^{-2})t[\ell+\frac12\log\ell]+O_t(1)\), uniformly in rank at sufficiently small mass. The estimates in this note remain valid; neither route proves finite thermal mass removal.

## Notation

Use the operators \(T,V,F\) of the [operator audit](operator-audit.md), and write

\[
d=N^2-1,\qquad n=9d,\qquad
M=\frac{Nm^2}{2}r^2,\qquad
H=H_{N,m}=T+V+F+M.
\]

For this note only, lower-case letters denote the unnormalized thermal expectations

\[
\tau=\langle T\rangle,\quad v=\langle V\rangle,\quad
f=\langle F\rangle,\quad \mu=\langle M\rangle,\quad
u=\langle H\rangle.
\]

Thus the energy in the question is \(u/N^2\), and no vacuum contribution is subtracted. All statements initially concern finite \(N\ge2\), \(m>0\), and inverse temperature \(\beta>0\).

## Virial identity

The unitary coordinate dilation

\[
(D_a\Psi)(x)=e^{na/2}\Psi(e^ax)
\]

commutes with the gauge action. Its conjugation gives

\[
H(a):=D_a^*HD_a
=e^{2a}T+e^{-4a}V+e^{-a}F+e^{-2a}M.
\tag{1}
\]

The corresponding unitary variational argument gives the exact full-singlet thermal identity

\[
\boxed{\ 2\tau=4v+f+2\mu.\ }
\tag{2}
\]

Equivalently,

\[
u=3(\tau-v)-\mu
=3v+\frac32f+2\mu.
\tag{3}
\]

There is no need to differentiate an unbounded dilation commutator or the heat trace. For justification, the pointwise bound

\[
\|F(x)\|\le\sqrt{32Nd}\,r
\]

implies

\[
H\ge T+V+\frac12M-\frac{32d}{m^2}.
\]

Writing \(Q=T+V+M\) and \(C_m=32d/m^2\), the same estimate gives \(Q/2-C_m\leq H\leq3Q/2+C_m\). Thus \(T,V,M\) have finite Gibbs expectations, and the regulated form domain is exactly their common form domain. It is invariant under every fixed dilation and under parity. The Gibbs density matrix \(\rho=e^{-\beta H}/Z\) has finite energy and entropy. Since \(D_a\rho D_a^*\) has the same entropy, the Gibbs variational principle implies \(\operatorname{Tr}(D_a\rho D_a^*H)\geq\operatorname{Tr}(\rho H)\). This is the scalar inequality (9) below. Differentiating that finite scalar function at its minimum proves (2). The common-form-core argument needed to identify these domains is in the [operator review](operator-review.md#domain-check).

## Yukawa sign

Let \(\Pi\) denote coordinate parity \(x\mapsto-x\). It preserves singlets and the regulated form domain, fixes \(T,V,M\), and changes \(F\) to \(-F\). The density matrix \(\Pi\rho\Pi^*\) has the same entropy as \(\rho\). Gibbs minimality therefore gives

\[
u-2f=\operatorname{Tr}(\Pi\rho\Pi^*H)\geq u,
\qquad\boxed{\ f\le0.\ }
\tag{4}
\]

This is a statement about the canonical expectation; \(F\) is not a negative operator.

## Weighted positivity

The supercharge decomposition from the operator audit gives the core identity

\[
\frac1{16}\sum_\alpha
(\sqrt A K_\alpha\pm\sqrt B W_\alpha)^2
=AT+BV\pm\sqrt{AB}\,F,
\qquad A,B>0.
\]

Taking expectations and optimizing \(A/B\) proves

\[
\boxed{\ |f|\le2\sqrt{\tau v}.\ }
\tag{5}
\]

Together with (2) and (4), this gives

\[
(\sqrt\tau-\sqrt v)(\sqrt\tau+2\sqrt v)\ge\mu,
\qquad
v\le\tau\le2v+\mu.
\tag{6}
\]

In terms of \(u,v,\mu\), (5) becomes

\[
(u-2\mu)^2\le9v(u-\mu).
\tag{7}
\]

The independent form inequality \(H\ge M\) gives \(u\ge\mu\). Equation (7) strengthens this to \(u>\mu\) when \(\mu>0\), but still gives no upper bound on \(u\) without further information about \(v\).

### Failure of closure

The inequalities above do not control the overall size of the thermal moments. For example, fix \(\mu>0\), choose \(0<c\leq8\sqrt{d\mu}/m\), and take \(L\) sufficiently large. The numbers

\[
v=L,\qquad \tau=2L+\mu-\frac c2,\qquad f=-c,
\qquad u=3L+2\mu-\frac{3c}{2}
\tag{8}
\]

satisfy (2), (4), (5), \(u\ge\mu\), and even the separate Yukawa-radius estimate \(|f|\leq8\sqrt{d\mu}/m\). They allow \(u\to\infty\). These are algebraic witnesses to the insufficiency of the first-moment identities; they are not asserted to be BFSS Gibbs expectations or a counterexample to the desired BFSS limit.

Using all finite dilations in the Gibbs variational principle does not improve this conclusion. Unitary conjugation preserves the entropy of the thermal density matrix, so every dilation gives

\[
g(y):=\frac{\tau}{y^2}+vy^4+fy+\mu y^2\ge g(1)=u,
\qquad y>0.
\tag{9}
\]

But

\[
g''(y)=\frac{6\tau}{y^4}+12vy^2+2\mu>0.
\]

The stationary condition \(g'(1)=0\) is exactly (2), and strict convexity then proves every inequality in (9). Hence the whole dilation variational family adds no independent restriction beyond the virial identity. This is an explicit obstruction to closing the proposed argument by taking a more extreme dilation.

There is also an operator-level obstruction using [actual BFSS singlet states](relative-heat-control.md#bfss-dilation-obstruction). At each fixed rank, the smooth valley family with \(m_L=L^{-2}\) has \(\langle H_{N,m_L}\rangle\to0\) and \(\langle T+V\rangle\sim4c_NL\), where \(c_N>0\). Every fixed nontrivial scalar dilation gives these states energy asymptotic to a positive multiple of \(L\). Consequently neither \(T+V\le C H_N+C'\) nor a scalar-dilation form comparison with coefficients uniform in small mass is available, even after a ground shift. These are trial-state form statements, not assertions about BFSS Gibbs weights, Gibbs energy, or the planar limit.

The [dressed comparison](dressed-heat-comparison.md) extends this obstruction to one specified conditional unitary: the \(X_1\)-dependent boson squeeze and fermion rotation generating the smooth-frequency trial family. For each fixed nontrivial \(X_1\) dilation, its conjugate fails forward, reverse, and ground-shifted form comparisons uniform in small mass, already at \(N=2\), for arbitrary smoothing choices \(a=a(m)>0\). This theorem concerns that one-matrix dressing; it does not rule out other transformations or a BFSS relative heat estimate.

The [homogeneous counterexample](relative-heat-control.md#homogeneous-counterexample) in the same audit further shows that positivity and the full weighted family alone do not imply a regulator-uniform spectral doubling estimate or a ground-shifted heat-ratio bound uniform in temperature. That finite-component example lacks the BFSS gauge and Clifford structure. It does not disprove a BFSS relative heat estimate obtained from that structure.

The actual [zero-threshold count](zero-threshold-count.md) supplies a complementary distinction: for fixed \(N\) before mass removal, \(\liminf_{m\downarrow0}m^{N-1}\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,E]}(H_{N,m})\ge E^{N-1}/((N-1)!N!)\) for every unshifted physical threshold \(E>0\). Its heat-trace consequence is \(\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)\ge1/(N!\beta^{N-1})\). These lower bounds neither identify the leading infrared pole nor supply a relative upper bound, a Gibbs-energy bound, or an estimate uniform in the prescribed rank-first limit.

The later [complete rank-two calculation](relative-spectral-bound.md) does supply those fixed-rank thermal conclusions at \(N=2\): \(m^9Z_{2,m}(\beta)\to128\beta^{-9}\), the physical count has limit \(128u^9/9!\) after multiplication by \(m^9\), and convexity gives \(E_{2,m}(t)\to9t/4\). This is a direct trace argument on the complete singlet space, compatible with both form-comparison obstructions. Its estimates are not uniform in rank and do not improve the ordered thermal upper bound in this note.

## Logarithmic bound

Positivity of \(H_N\) gives a useful interpolation. For \(0<\delta\le1\),

\[
H_{N,m}=(1-\delta)H_N+\delta(T+V+F)+M
\ge\delta T+\delta V+\frac12M
-\frac{32\delta^2d}{m^2}.
\tag{10}
\]

The last step is the scalar square completion

\[
\frac12M-\delta\sqrt{32Nd}\,r
\ge-\frac{32\delta^2d}{m^2}.
\]

Drop the remaining positive quartic term in (10). The comparison oscillator

\[
\delta T+\frac12M
=\frac{\delta p^2}{2N}+\frac{Nm^2r^2}{4}
\]

has frequency \(\omega=m\sqrt{\delta/2}\). Min–max comparison on singlets and then enlarging its trace to the full space give

\[
\boxed{
\ p_{N,m}(\beta)
\le\frac d{N^2}
\left\{
\frac{32\beta\delta^2}{m^2}+8\log2
-9\log\left[2\sinh\left(\frac{\beta m\sqrt{\delta/2}}2\right)\right]
\right\}.
\ }
\tag{11}
\]

As usual, this argument uses eigenvalue order, not operator monotonicity of the exponential. The comparison retains the full fermion dimension \(2^{8d}\) and is valid for the required full singlet trace.

Using \(2\sinh(x/2)\ge x\), the right side can be optimized explicitly in \(\delta\). Whenever

\[
0<m\le\sqrt{128\beta/9},
\qquad
\delta=m\sqrt{\frac9{128\beta}},
\]

equation (11) gives

\[
\boxed{
\ p_{N,m}(\beta)
\le\frac d{N^2}\left[
C-\frac{27}{4}\log\beta+\frac{27}{2}\log\frac1m
\right],
\qquad
C=\frac94+\frac{113}{4}\log2-\frac92\log3.
\ }
\tag{12}
\]

This is a genuine improvement over an upper bound proportional to \(\beta/m^2\). In particular the upper pressure divergence is at most logarithmic, uniformly in matrix size.

To bound energy, one must use convex secants rather than differentiate the upper bound (12). The singlet Gaussian with frequency \(2\) gives

\[
p_{N,m}(\beta)\ge-\beta\frac d{N^2}c_m,
\qquad c_m=\frac{27}{4}+\frac{9m^2}{8}.
\]

Convexity in \(\beta\) implies

\[
E_{N,m}(1/\beta)
\le\frac2\beta\bigl[p_{N,m}(\beta/2)-p_{N,m}(\beta)\bigr].
\]

For \(0<m\le\min\{1,(8/3)\sqrt\beta\}\), combining these estimates yields the explicit bound

\[
\boxed{
0\le E_{N,m}(1/\beta)
\le\frac d{N^2}\left\{
2c_m+\frac2\beta\left[
C-\frac{27}{4}\log(\beta/2)+\frac{27}{2}\log\frac1m
\right]\right\}.
\ }
\tag{13}
\]

Thus at each fixed \(t>0\),

\[
\sup_{N\ge2}E_{N,m}(t)
\le27t\log(1/m)+O_t(1),\qquad m\downarrow0.
\tag{14}
\]

No pressure or energy limit is assumed in (10)–(14).

### Weighted variant

Weighted positivity also provides, for \(0<a<1\),

\[
H_{N,m}\ge aT+\bigl(1-\sqrt{1-a}\bigr)F+M.
\]

Consequently, for \(0<\theta<1\),

\[
H_{N,m}\ge aT+\theta M
-\frac{16d\bigl(1-\sqrt{1-a}\bigr)^2}{(1-\theta)m^2}.
\tag{15}
\]

Since \(1-\sqrt{1-a}=a/2+O(a^2)\), this improves some constants in the small-mass oscillator comparison but does not remove its logarithmic deterioration. Optimizing the ground-state consequence is pursued separately in [Vacuum floor](vacuum-floor.md).

## Mixed response

For an operator \(A\) independent of \(\beta\), set

\[
K_A=\partial_\beta\bigl[\beta\langle A\rangle\bigr]
=\langle A\rangle-\beta\operatorname{Cov}(A,H).
\]

For \(A=T,V,F,M\), these covariance expressions are understood through diagonal form expectations in an eigenbasis of \(H\). The preceding form bounds control their absolute diagonal values by a constant times \(H+C_m\), and the finite second energy moment justifies differentiation in \(\beta\). No assertion that the operator product \(AH\) is trace-class is needed.

Differentiating the finite-mass virial identity gives

\[
2K_T=4K_V+K_F+2K_M.
\tag{16}
\]

With \(\kappa=m^2\), the response in [Infrared limit](infrared-limit.md#a-sufficient-energy-estimate) is

\[
C_N(\beta,\kappa)
=\frac{2K_M}{N^2\kappa}
=\frac{2K_T-4K_V-K_F}{N^2\kappa}.
\tag{17}
\]

Neither weighted positivity nor (4) can simply be differentiated to give a sign or magnitude bound on the \(K_A\). An inequality between functions does not order their derivatives. Equation (17) therefore isolates the relevant covariance cancellation but does not establish the integrable response estimate required for mass removal.

## Remaining gap

The thermal virial identity, the nonpositive Yukawa expectation, and all dilation variational inequalities leave an unconstrained scale in the individual moments. The improved trace comparison limits the possible normalized energy growth to \(O_t(\log(1/m))\), but it does not prove that the divergent term cancels in the true partition-function ratio. Such cancellation needs additional information about the interacting thermal measure or the mixed covariance in (17). No uniform small-mass bound, complete-sequence planar limit, or low-temperature coefficient follows from the estimates proved here.

The [cluster comparison](cluster-trace-upper.md#actual-localized-hamiltonian-comparison) controls every interblock Yukawa term on arbitrary states while preserving fast zero-point cancellation. The [local trace theorem](cluster-local-trace.md) controls the full Dirichlet trace at bounded internal amplitude and sufficiently large mass-dependent cross gap, and signed oscillator curvature recovers the internal quartic. The later [global valley reduction](cluster-global-control.md) supplies a complete configuration-space cover: the complementary bulk has a mass-independent heat bound, and at sufficiently low temperature and small fixed positive mass the full and valley traces have logarithmic ratio \(O(N^{-1})\), their normalized thermal energies differ by \(O(N^{-1})\), and the actual Gibbs probability outside the valley is \(O(N^{-1})\). The energy comparison uses positive Dirichlet counting differences and a controlled tail, so it applies without assuming a differentiable limiting pressure. The valley trace remains unresolved. Its dense spectra and large internal amplitudes are not covered by the local theorem, and the [charged-block comparison](cluster-charge-control.md) retains representation penalties rather than replacing charged blocks by singlet traces. Neither the global reduction nor the fixed-rank form obstructions decide the ordered thermal limit.

All displayed results in this note are direct deductions from the stated Hamiltonian and the operator identities already verified in the unit. No external thermodynamic-limit theorem is used. The [independent review](thermal-review.md) checks the constants and supplies the direct variational and form-domain justifications incorporated above.
