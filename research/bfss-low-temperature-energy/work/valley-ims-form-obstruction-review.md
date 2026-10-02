# Valley IMS form obstruction review

The [fixed-partition obstruction](valley-ims-form-obstruction.md) passes independent review. All eighteen numbered equations were read and checked against the [complete problem](../input/problem.md), the [global valley partition](cluster-global-control.md), and the exact [smooth-frequency trial](smooth-frequency-trial.md). The [entry](../ENTRY.md) and the trial's [algebra review](smooth-frequency-algebra-review.md) were also read in full.

For every fixed rank, the exact physical trial has bounded unregulated energy and an IMS-error expectation growing at least linearly with its radius parameter. This rules out every finite relative form bound for this particular multiplier. At sufficiently large fixed rank, subtracting that multiplier from both local Hamiltonians also makes the shifted valley quadratic expression unbounded below at zero mass; its positive-mass spectral bottom tends to minus infinity. Neither conclusion rules out a different partition or a trace comparison obtained by another method.

## Equation audit

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(2) | The Hamiltonian, radius, threshold, scalar partition, and kinetic coefficient give the displayed exact IMS multiplier. | Pass |
| (3) | The quartic gradient estimate and the elementary commutator bound give the stated constant \(17/(32Nd)\), including the zero-potential set. | Pass |
| (4)–(5) | The conditional covariance and exact trial energy retain all eight transverse matrices and the complete fermion vector. The bounds on the adjoint trace and \(\mathcal B\) imply \(10d+d/(4L^2)+m^2(dL^2/4+2d)\). | Pass |
| (6)–(7) | Orthogonal Cartan and off-diagonal projections give independent Gaussian factors; the rescaled off-diagonal covariance has the stated positive uniform limit. | Pass |
| (8)–(9) | The quartic and radius expansions have the stated scaling. Differentiating in a physical transverse coordinate before rescaling gives the factor \(NL^{3/2}\) in the potential gradient. | Pass |
| (10) | A fixed open event with compact closure has positive limiting probability, positive cutoff derivative, and a nonzero transverse gradient limit. Its contribution is at least \(c_NL\). | Pass |
| (11)–(12) | The normalized bounded-energy sequence contradicts every finite relative form coefficient; \(m_L=L^{-2}\) also contradicts mass-independent coefficients at positive mass. | Pass |
| (13)–(14) | Positive mass gives a relative form perturbation of bound at most one half. For sufficiently large rank, bulk positivity and \(W_N\le\delta_NV\) give the stated bulk lower bound. | Pass |
| (15)–(16) | An event inside \(8<U<9\) gives a bulk energy of order \(L\). Subtracting the same multiplier in both local forms cancels the exact IMS error. | Pass |
| (17)–(18) | The valley numerator is bounded above by a quadratic function of \(L\). Its minimum and the norm bound yield the stated negative \(m^{-2}\) spectral estimate. | Pass |

## Potential comparison

Writing \(a=a_N\) and \(\rho=\rho_N\), direct differentiation gives

\[
\nabla u=\frac{\nabla V}{a\rho}
-\frac{V\nabla\rho}{a\rho^2},
\qquad |\nabla\rho|^2=\frac{R^2}{\rho^2}.
\]

For \(V>0\), the two-square inequality therefore gives

\[
\frac{|\nabla u|^2}{2NV}
\le\frac{|\nabla V|^2}{Na^2\rho^2V}
+\frac{VR^2}{Na^2\rho^6}
\le\frac{16R^2}{a^2\rho^2}
+\frac{R^6}{a^2\rho^6}
\le\frac{17}{a^2}.
\]

Here \(V\le NR^4\) follows from the elementary Hilbert–Schmidt commutator estimate and the exact coefficient \(V=(N/2)\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\). No sharper commutator theorem is needed. At a zero of the nonnegative smooth function \(V\), its gradient vanishes, and so does \(W_N\). This proves the global comparison, but it compares \(W_N\) to the positive quartic term alone. It gives no comparison to the Hamiltonian after its fermion cancellation.

## Exact state and event

The smoothing parameter in the trial is fixed at one; it is distinct from the rank-dependent threshold \(a_N\). Since \(R_X\le1\) and \(r_{ij}\le1\),

\[
\operatorname{Tr}_{\rm ad}R_X\le d,
\qquad
0\le\mathcal B(X)\le N^3-N=Nd.
\]

The source's energy identity consequently gives a bound independent of \(L\ge1\) at zero mass. The same is true along \(m=L^{-2}\). These are normalized exact singlets in the prescribed physical Hilbert space. Their conditional fermion vectors have norm one, so the scalar probability calculations use the complete state's probability measure.

The event argument introduces no gauge-coordinate trial ansatz. Under the exact state, \(A=X/L\) has its fixed full-dimensional Gaussian law. A sufficiently small compact regular neighborhood has positive measure, a uniform positive spectral gap on the off-diagonal color space, and smooth local orthonormal frames. At fixed \(A\), the original covariance is a function of \(D_A^2\), so its Cartan and off-diagonal components are independent. Multiplying the latter coordinate by \(\sqrt L\) gives exactly

\[
\frac{L}{2N}(L^2D_A^2+1)^{-1/2}
=\frac1{2N}(D_A^2+L^{-2})^{-1/2}
\]

on that space. Thus the joint coordinate densities converge uniformly on compact events to strictly positive densities. An open event with nonempty interior and compact closure has probability bounded below uniformly for large \(L\). The resulting constant may be arbitrarily small in rank; this proof only needs it positive at each fixed rank.

The Cartan matrices \(T_I\) commute with each other because \(A\) has simple spectrum. Hence the distinguished/transverse potential is exactly \(Lv(A,Z)\), and the purely transverse contribution is \(O(L^{-1})\). Also \(\rho=Lr(A)+O(L^{-1})\). Differentiating the first contribution in the original \(Y_I\) coordinate yields

\[
\nabla_{Y_I,\perp}V
=NL^{3/2}D_A^2Z_I+O(L^{-1/2}).
\]

The denominator derivative is lower order. Division by \(a_N\rho\sqrt L\) proves the source's gradient limit uniformly on compact events. Invertibility of \(D_A^2\) on the off-diagonal space ensures a nonzero limit whenever the chosen off-diagonal tuple is nonzero.

The nondecreasing cutoff must have a strictly positive derivative on some interval strictly inside \((4,8)\). Scaling a nonzero \(Z\)-tuple reaches that interval, and continuity permits an event whose closure stays inside it. Shrinking the event if necessary gives both a positive lower gradient bound and a positive lower probability. The transverse part of \(|\nabla u|^2\) alone then proves \(\langle W_N\rangle\ge c_NL\). There is no differentiation of an asymptotic expectation in this argument.

## Relative form failure

The contradiction is at each fixed \(N\ge2\): the trial norm is one, its full energy stays bounded, and its IMS expectation diverges. Consequently no finite pair \((\varepsilon_N,C_N)\) can satisfy the proposed unregulated relative form estimate. The argument does not require \(\varepsilon_N\to0\).

The positive-mass version uses the same states and \(m_L=L^{-2}\downarrow0\), for which the additional energy is at most \(d/(4L^2)+2d/L^4\). Thus constants independent of all sufficiently small positive masses fail as well. This says nothing against the reviewed estimates at a fixed positive mass or against the prescribed order of thermal limits.

## Shifted local form

For \(m>0\), the established bound \(W_N\le M_m/2+\delta_{N,m}\) implies

\[
\langle W_N\rangle_\psi
\le\tfrac12q_{N,m}[\psi]
+\delta_{N,m}\|\psi\|^2,
\]

because the unregulated singlet form is nonnegative. The same argument applies to its Dirichlet restrictions. Thus both shifted local forms are closed and lower bounded at positive mass. At zero mass, the source correctly works with the quadratic expression on its smooth singlet core rather than presupposing a lower-bounded operator.

For ranks with \(\delta_N\le1/4\), the pointwise bulk bound \(F\ge-V/2\) gives \(A_{{\rm b},m}\ge T^D+V/4+M_m\). Choose a compact event whose closure lies strictly inside \(8<U<9\). Eventually \(\chi_{\rm b}=1\) throughout that event, and \(V\ge c_NL\) there. Its positive probability proves the bulk lower estimate independently of mass.

The two cutoff squares sum to one, so subtracting \(W_N\) from both localized forms cancels precisely the original kinetic IMS term. All quantities are finite for every finite \(L\). In particular, \(W_N\le\delta_NV\) also controls the cutoff-gradient norm. The trial has finite kinetic and polynomial-potential expectations, including the absolute Yukawa expectation. Smooth invariant radial cutoff approximation therefore preserves every term in the exact identity. On compact supports the values \(u\le8\) and \(u\ge4\) have positive margins within the respective regions \(u<16\) and \(u>2\), so the approximants lie in the local Dirichlet cores.

The resulting valley estimate is

\[
q_{A_{{\rm v},m}}[\chi_{\rm v}\Psi_L]
\le K_N+D_Nm^2L^2-b_NL.
\]

The local vector has norm at most one and is nonzero for all sufficiently large \(L\), as follows from another compact event strictly inside \(U<4\). Once its quadratic-form value is negative, dividing by its squared norm can only decrease that value. At zero mass, the same radial approximation gives compactly supported singlets with normalized values arbitrarily negative. Hence no lower-bounded extension can agree with this valley expression on its core.

At positive mass, choosing \(L=b_N/(2D_Nm^2)\) is admissible for all sufficiently small \(m\) and gives the displayed upper bound \(K_N-b_N^2/(4D_Nm^2)\) on the spectral bottom. The minimum and its sign have been checked explicitly. This is a fixed-rank instability for the common-shift construction; the proof makes no uniform-in-rank estimate for \(b_N\) and no claim about other partitions.

## Review boundary

The reviewed result rigorously rejects the two proposed repairs of this fixed valley partition: a mass-independent relative form estimate for its multiplier, and mass-uniform lower stability after subtracting that multiplier from both local operators. The exact same-mass IMS identity itself remains valid. No step proves or disproves the target full-sequence thermal limits or the low-temperature coefficient.
