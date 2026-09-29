# Valley frozen oscillator review

This is an independent audit of the construction in [valley frozen oscillator obstruction](valley-frozen-oscillator-obstruction.md). The [entry](../ENTRY.md), the normalization used in the existing cluster audit, and the [global valley definition](cluster-global-control.md) were checked. The construction proves an obstruction to a fixed positive fraction of the specified frozen reference quadratic potential, with a scalar repair of order \(N^2R^2\). It does not rule out an adaptive comparison with the complete fast Hamiltonian or prove a statement about the thermal limit.

**Verdict.** The construction and its singlet form consequence pass. The argument uses actual Dirichlet states, rather than inferring a quantum conclusion from a pointwise potential comparison.

## Nearest reference

Let \(0<h\le1\), \(N=2\lceil8/h^2\rceil\), and \(R\ge\max\{100,18N\}\). Then

\[
\frac{16}{h^2}\le N\le\frac{18}{h^2}.
\]

The reference has \(C_1=R\operatorname{diag}(1_{N/2},-1_{N/2})\) and all other components zero. On one positive–negative color pair, the base point replaces \(C_1=R\sigma_3\) by \(X^0_1=\alpha R\sigma_3\), where \(\alpha=R^{-3/2}\), and sets \(X^0_2=R\sigma_1\); all remaining components agree with the reference. Its normalized distance to the reference is at most \(2R/\sqrt N\le hR/2\).

For any tuple whose first matrix has exactly \(N/2\) positive and \(N/2\) negative eigenvalues, the unique closest point in the reference orbit is

\[
C_R(X)_1=R\operatorname{sign}(X_1),\qquad C_R(X)_I=0\quad(I>1).
\]

Indeed, minimizing distance amounts to maximizing \(\operatorname{Tr}(X_1UC_1U^\dagger)\). The spectral gap across zero forces the positive and negative subspaces to align. Degeneracy within either sign sector does not change the resulting reference matrix. The other components of the tuple contribute a rotation-independent squared norm. The nearest-reference error satisfies the normal condition because its first component commutes with \(C_R(X)_1\).

## Orbit tube

Let \(\Omega_R\) be the union of ordinary joint Hilbert–Schmidt balls of radius \(\delta=\sqrt N/R\) centered on the gauge orbit of \(X^0\). It is a bounded, connected, gauge-invariant open set. On its closure, the first-matrix spectral gap remains at least \(R^{-1/2}/2\), because \(R\ge4N\). The normalized distance to the reference orbit is bounded by

\[
\frac{2R}{\sqrt N}+\frac1R<hR.
\]

Put

\[
Q_R(X)=\frac N2\sum_{I=2}^9
\|[R\operatorname{sign}(X_1),X_I]\|_{\rm HS}^2.
\]

The divided-difference formula for the matrix sign function gives
\(\|\operatorname{sign}(X_1)-\operatorname{sign}(X^0_1)\|_{\rm HS}\le2\sqrt R\,\delta\) after rotating back to the base point. Consequently the change in the \(I=2\) commutator has Hilbert–Schmidt norm at most

\[
4R^{5/2}\delta+2R\delta
\le6\sqrt N R^{3/2}.
\]

Its base norm is \(\sqrt8R^2\). The condition \(R\ge18N\) therefore leaves at least half this norm and proves, throughout the tube,

\[
Q_R\ge NR^4\ge\frac{h^2}{18}N^2R^4.
\]

The base unordered commutator sum is \(8R\). For a perturbation of ordinary Hilbert–Schmidt norm at most \(\delta\), the mixed commutator sum is at most \(16R^2\delta^2\), and the pure perturbation sum is at most \(\delta^4\). The triangle inequality squared, with factor three, gives

\[
V\le12NR+24N^2+\frac{3N^3}{2R^4}
\le32N^2R.
\]

Also \(\|X\|_{\rm HS}\ge\sqrt N R/2\). With the existing notation \(a_N=\sqrt{32N(N^2-1)}\) and \(\rho_N=(\|X\|_{\rm HS}^2+N)^{1/2}\), this implies

\[
16a_N\rho_N\ge16\sqrt6\,N^2R>39N^2R.
\]

Thus the closure of the tube lies strictly inside the actual global valley \(V<16a_N\rho_N\). Its mass potential satisfies \(M_m\le2m^2N^2R^2\).

## Singlet state

The scalar Dirichlet Laplacian on the connected bounded tube has a simple positive normalized ground state. Gauge invariance of the domain and uniqueness force this state to be gauge invariant. Multiplying it by the constant gauge-invariant fermion Fock vacuum therefore produces a genuine BFSS singlet form vector. The Yukawa expectation of that vacuum vanishes for every bosonic configuration: its two-point function is proportional to the identity in color, whose contraction with an adjoint generator has zero trace.

The tube contains a \(D\)-dimensional ball of radius \(\delta\), where \(D=9(N^2-1)\). The trial function \(1-|x|^2/\delta^2\) on that ball has Dirichlet Rayleigh quotient \(D(D+4)/(2\delta^2)\). Domain monotonicity consequently gives

\[
\langle T\rangle\le\frac{D(D+4)}{4N\delta^2}
\le\frac{81}{4}N^2R^2.
\]

Combining this estimate with the pointwise bounds, and using \(R\ge100\), proves

\[
\langle H_{N,m}\rangle\le(21+2m^2)N^2R^2,
\qquad
\langle Q_R\rangle\ge\frac{h^2}{18}N^2R^4.
\]

For any width function with \(h(R)^2R\to\infty\), the specified rank choice eventually obeys every condition above. Since \(h(R)^2R^2\to\infty\), these states contradict any fixed comparison \(H_{N,m}\ge cQ_R-C_mN^2R^2\), with \(c>0\) and finite \(C_m\), uniformly on these singlet valley tubes. The conclusion concerns this frozen reference quadratic potential only.

## Check

Exact rational arithmetic independently verified the ball trial Rayleigh quotient in five dimensions. The nearest-reference argument, sign-function bound, commutator normalization, valley margin, tube inclusion, and constants in the singlet energy estimate were checked directly from the formulas. These checks support the stated form obstruction; they supply no heat-trace comparison or thermodynamic-limit claim.
