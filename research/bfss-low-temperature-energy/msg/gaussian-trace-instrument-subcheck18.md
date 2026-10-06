# Gaussian trace instrument subcheck

This independently checks the trace-class continuum instrument, the finite positive-form expectations of its countable binned branches, and the exact preservation of signed Yukawa expectation in [the working construction](rank-response18.md), under [the review assignment](gaussian-instrument-response18.md). The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The existing [positive-mass form bound](../work/thermal-review.md#form-domain) is used without reopening the completed continuation-17 proof pairs. This report makes no entropy, rank-transfer, or limiting-energy claim.

The checked assertions pass. A fourth radial moment is unnecessary for every instrument and energy statement checked here. The trace-class instrument itself needs no moment assumption; preservation of finite regulated form energy uses only the existing finite kinetic, quartic-potential, and second radial moments.

## Positive-mass input

Fix \(N\ge2\), \(m>0\), and \(\epsilon>0\). Work in the exact full-singlet Hilbert space from the problem, retaining the complete fermion space. Set \(d=N^2-1\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and write \(H=T+V+F+M\), where \(M=Nm^2R^2/2\). In this report \(Q\) denotes only the normalized Gram matrix, not the oscillator occupation or the positive Hamiltonian part. The reviewed pointwise estimate and form comparison are

\[
\|F(X)\|\le\sqrt{32Nd}\,R,
\qquad
|F|\le\tfrac12M+C_m,
\qquad
\tfrac12(T+V+M)-C_m\le H\le\tfrac32(T+V+M)+C_m,
\quad C_m=\frac{32d}{m^2}.
\tag{1}
\]

The physical regulated form domain is

\[
\mathcal D=D(T^{1/2})\cap D(V^{1/2})\cap D(M^{1/2}).
\tag{2}
\]

Thus a density matrix \(\rho\) of finite positive shifted \(H\)-form expectation has finite expectations of \(T,V,M,|F|\), and in particular finite \(\langle R^2\rangle_\rho\). No form inequality is squared. These properties hold for the actual positive-mass Gibbs input. For a nonnegative self-adjoint operator \(A\), all expressions \(\operatorname{Tr}(A\tau)\) below mean its extended nonnegative form expectation, defined by monotone bounded spectral truncation. This convention avoids assuming that an arbitrary unbounded product \(A\tau\) is trace class.

## Trace-norm instrument

Let \(Q_a(X)=\operatorname{tr}(E_aR(X))/N\), \(1\le a\le45\), in the prescribed real Hilbert–Schmidt orthonormal basis of symmetric matrices. Define

\[
g_\epsilon(y)=(2\pi\epsilon^2)^{-45/4}e^{-|y|^2/(4\epsilon^2)},
\qquad K_y=g_\epsilon(y-Q).
\tag{3}
\]

Each \(K_y\) is a bounded nonnegative scalar bosonic multiplier. It is gauge invariant and even, hence maps the original full-singlet space into itself with no fermion restriction. The equality

\[
\int_{\mathbb R^{45}}\|K_yu\|^2\,dy=\|u\|^2
\tag{4}
\]

follows directly by Tonelli from \(\int g_\epsilon(y-q)^2dy=1\) at every finite \(q\). Equivalently, \(u\mapsto[y\mapsto K_yu]\) is an isometry into \(L^2(\mathbb R^{45};\mathcal H_{\mathrm s})\).

The map \(y\mapsto K_y\) is operator-norm continuous: its difference norm is at most \(\|\nabla g_\epsilon\|_\infty|y-z|\). Consequently \(y\mapsto K_y\rho K_y\) is trace-norm continuous. Positivity, the spectral decomposition \(\rho=\sum_\ell\lambda_\ell|u_\ell\rangle\langle u_\ell|\), and (4) imply

\[
\int\|K_y\rho K_y\|_1\,dy
=\sum_\ell\lambda_\ell\int\|K_yu_\ell\|^2dy
=1.
\tag{5}
\]

The continuum integral therefore exists as an actual trace-class Bochner integral. It is not merely a formal weak integral of kernels. For every measurable pointer set \(B\), put \(\omega_B=\int_BK_y\rho K_y\,dy\). These positive trace-class operators define a countably additive instrument in trace norm; complete positivity follows either by the same calculation at each finite matrix amplification or from the isometry in (4) and pointer projection onto \(B\).

For the half-open cube partition in the working construction,

\[
\omega_j=\omega_{C_j},\qquad p_j=\operatorname{Tr}\omega_j,
\qquad\sum_j\omega_j=\bar\rho,\qquad\sum_jp_j=1,
\tag{6}
\]

where the operator series converges in trace norm. Every output remains supported on the same physical singlet space. A bin is the integral in (6), not a single multiplier obtained by taking a square root of the bin probability operator. None of (3)–(6) assumes finite energy or any radial moment.

## Positive-form Tonelli identity

For any nonnegative self-adjoint \(A\) on the physical Hilbert space and any measurable \(B\), bounded spectral truncations \(A_L=\min(A,L)\), the Bochner integral, and monotone convergence give

\[
\operatorname{Tr}(A\omega_B)
=\int_B\operatorname{Tr}(AK_y\rho K_y)\,dy.
\tag{7}
\]

This equality holds in \([0,\infty]\); it requires no unbounded cyclic-trace manipulation. The same reasoning permits summation over the countable bins.

If \(A\) is also a nonnegative gauge-invariant matrix-valued multiplication operator, then \(K_y\) strongly commutes with \(A\). For each vector in the form domain, \(A^{1/2}K_yu=K_yA^{1/2}u\), so (4), followed by spectral decomposition of \(\rho\), gives

\[
\int\operatorname{Tr}(AK_y\rho K_y)\,dy
=\operatorname{Tr}(A\rho).
\tag{8}
\]

In particular (8) applies to \(V,M,R^2,|F|,F_+,F_-\). The positive and negative parts of the Yukawa multiplier are gauge-equivariant matrix-valued multipliers and hence restrict to the physical space; the scalar \(K_y\) commutes with all their fiber spectral projections. Formula (8) establishes preservation of each nonnegative multiplication expectation before taking any difference of finite numbers.

## Finite kinetic expectation

Only the integrated kinetic estimate is needed to finish the finite-branch claim. Its coefficient can also be checked without a fourth moment. With \(x_I^a\) the real bosonic coordinates,

\[
\frac{\partial Q_b}{\partial x_I^a}
=\frac2N\sum_J(E_b)_{IJ}x_J^a,
\qquad
\sum_b|D_XQ_b|^2=\frac{20R^2}{N^2}.
\tag{9}
\]

For a fixed \(y\), boundedness of \(g_\epsilon\) and \(\nabla g_\epsilon\) gives

\[
|D_XK_y|\le\frac{\sqrt{20}}N\|\nabla g_\epsilon\|_\infty R.
\tag{10}
\]

The weak product rule and (10) show that \(K_y\mathcal D\subset\mathcal D\): the new derivative term is controlled by \(\|Ru\|\), and the nonnegative multiplication forms commute with the bounded multiplier. This also bounds the output form norm by a fixed multiple of the input form norm, uniformly in \(y\) for fixed \(N,m,\epsilon\).

The Gaussian translation identities are

\[
\int g_\epsilon\,\partial_ag_\epsilon\,dy=0,
\qquad
\int(\partial_ag_\epsilon)(\partial_bg_\epsilon)\,dy
=\frac{\delta_{ab}}{4\epsilon^2}.
\tag{11}
\]

Consequently, for \(u\in\mathcal D\),

\[
\int\|D_X(K_yu)\|^2dy
=\|D_Xu\|^2+
\frac{5}{N^2\epsilon^2}\|Ru\|^2.
\tag{12}
\]

This is an identity of finite nonnegative quantities. Before canceling the cross term, its absolute integral is bounded by twice the geometric mean of \(\|D_Xu\|^2\) and \(5\|Ru\|^2/(N^2\epsilon^2)\). Thus the exchange of the \(X\) and \(y\) integrals is legitimate. Alternatively, (12) can first be proved on the invariant compact smooth core and then extended in the form norm; (4), (9), and the same finite bounds make that extension continuous. No operator commutator domain is needed.

Multiplying (12) by \(1/(2N)\), summing the nonnegative spectral terms of \(\rho\), and using (7) yields

\[
\sum_j\operatorname{Tr}(T\omega_j)
=\operatorname{Tr}(T\rho)+e_\epsilon,
\qquad
e_\epsilon=\frac{5\langle R^2\rangle_\rho}{2N^3\epsilon^2}<\infty.
\tag{13}
\]

Thus the coefficient in the working construction is correct. This argument needs finite \(\langle R^2\rangle\), not finite \(\langle(R^2)^2\rangle\).

## Countable branch and signed Yukawa expectation

Equations (7), (8), and (13) imply

\[
\sum_j\operatorname{Tr}[(T+V+M+|F|)\omega_j]
=\operatorname{Tr}[(T+V+M+|F|)\rho]+e_\epsilon<\infty.
\tag{14}
\]

Every summand is nonnegative. Therefore each bin with \(p_j>0\) has a normalized density matrix \(\rho_j=\omega_j/p_j\) of finite separate expectations of \(T,V,M,|F|\), and hence finite regulated form energy on the original physical Hilbert space. There is no exceptional positive-probability bin, no discarded exterior outcome, and no need for a uniform upper bound on the energy of each normalized rare branch. The forgotten output has the same finite-form property.

Preservation of \(F_+\) and \(F_-\) gives both

\[
\sum_jp_j\langle F\rangle_j=\langle F\rangle_\rho,
\qquad
\sum_jp_j\langle|F|\rangle_j=\langle|F|\rangle_\rho.
\tag{15}
\]

These are well-defined finite identities, because

\[
\int\left|\operatorname{Tr}(FK_y\rho K_y)\right|dy
\le\int\operatorname{Tr}(|F|K_y\rho K_y)dy
=\langle|F|\rangle_\rho<\infty.
\tag{16}
\]

The average preservation of \(\langle|F|\rangle\) concerns the absolute-value operator, not the absolute value of the scalar expectation. No sign of an individual selected branch is asserted. The complete average energy identity is consequently

\[
\sum_jp_j\langle H\rangle_j
=\langle H\rangle_\rho+e_\epsilon.
\tag{17}
\]

The series in (17) is absolutely convergent when its terms are estimated by (14), so it does not rely on cancellation of divergent positive and negative sums.

## Moment requirement

For clarity, the moment requirements established here are separate.

* The trace-class instrument, normalization, physical support, and trace-norm countable additivity require only a positive trace-class input of trace one.
* Exact preservation of a nonnegative multiplication expectation holds as an extended identity; finite input expectation makes that identity finite.
* Finite regulated input form energy supplies finite \(T,V,M,|F|\). The kinetic correction uses only the already supplied second radial moment \(\langle R^2\rangle\).
* A finite fourth radial moment, equivalently an additional bound controlling \(\langle\|Q\|_{\mathrm F}^2\rangle\), is not a hypothesis of any instrument, branch-domain, or signed-energy conclusion in this report. Such a hypothesis may be used in other parts of the parent construction, which are outside this subcheck.

All conclusions are at the original fixed rank and positive mass. No entropy or rank-comparison conclusion is supplied by this report.
