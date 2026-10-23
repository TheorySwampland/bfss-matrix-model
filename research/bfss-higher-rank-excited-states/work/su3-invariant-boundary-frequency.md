# SU(3) invariant boundary frequency

Date: 2026-10-23. Batch: 091. The physical boundary space in the single ordinary Spin(9) representation \((16,0,0,0)\) contains nonzero scalar-shape spherical harmonics of every degree \(4k\). Their full-sphere frequencies are unbounded. An explicit gauge-invariant fermion carrier and the actual quartic potential give this construction; no constant spinor invariant under both Spin(9) and SU(3) is assumed. Thus the completed ordinary-label cutoff does not replace a boundary-frequency cutoff. A separate elliptic high-frequency elimination remains possible. These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The ordinary generator convention and full fermion bound are those of [complete angular exclusion](su3-complete-angular-exclusion.md). The trace-normalized adjoint Casimir is recorded in [binary potential comparison](su3-explicit-binary-potential-comparison.md), and the constant-carrier highest-weight convention is consistent with [fermion seed Casimir](fermion-seed-casimir.md). The physical quartic convention is the one in [numerical physical cover](su3-numerical-physical-cover.md). No prior angular exclusion or coefficient calculation is repeated.

## Explicit physical fermion carrier

The actual SU(3) fermions are \(\theta_\alpha^a\), with \(1\le\alpha\le16\), \(1\le a\le8\), and

\[
\{\theta_\alpha^a,\theta_\beta^b\}=\delta_{\alpha\beta}\delta^{ab}.
\tag{1}
\]

Use the eight orthogonal two-dimensional blocks of the real spinor complex structure \(\Gamma^{12}\) to form eight complex adjoint families \(c_s^a\), \(1\le s\le8\). Choose their orientation so that the physical ordinary generator is

\[
S_{12}=16-\tfrac12\mathsf N,
\qquad
\mathsf N=\sum_{s=1}^8\sum_{a=1}^8(c_s^a)^*c_s^a.
\tag{2}
\]

Each of the 64 real-fermion pairs contributes \(1/4-(c_s^a)^*c_s^a/2\), with the convention of complete angular exclusion. Consequently the common vacuum \(v_+\), annihilated by every \(c_s^a\), is the unique \(S_{12}=16\) vector up to scale.

The gauge action is adjoint on the color index and does not mix the complex families with their adjoints. Its infinitesimal generators are number-conserving bilinears with a traceless adjoint matrix. The possible scalar normal-ordering term is zero. Hence every gauge generator annihilates \(v_+\); connected SU(3) fixes it. This proves gauge invariance directly in the physical Clifford representation.

The commuting Spin(7) rotating directions \(3,\ldots,9\) preserves the unique maximal \(S_{12}\) line. A connected semisimple compact group has no nontrivial one-dimensional continuous character, so it acts trivially there. The other three Cartan weights are therefore zero. Positive roots involving the first Cartan coordinate would raise \(S_{12}\) above its maximum, while the positive roots inside Spin(7) annihilate the line. Thus

\[
\boxed{v_+\text{ is a physical highest-weight vector of type }
\lambda_0=(16,0,0,0).}
\tag{3}
\]

Let \(V_{\lambda_0}\) be its finite Spin(9) orbit span. Since the spin and gauge actions commute, this entire irreducible carrier consists of coordinate-independent gauge-invariant fermion vectors. It has one fixed fermion parity. If a color-conjugation sign is retained, its action commutes with Spin(9) and preserves the unique highest line, so the carrier has one fixed such sign as well. No claim that this carrier is a Spin(9) singlet is made.

## Actual invariant quartic harmonic

Write the nine traceless Hermitian matrices in a trace-orthonormal color basis as \(X_i=x_i^aT_a\). The bosonic dimension is 72, and

\[
\rho^2=\sum_{i,a}(x_i^a)^2,
\qquad
V(X)=\tfrac12\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|^2.
\tag{4}
\]

Both functions are invariant under spatial Spin(9) and gauge SU(3). The accepted trace-normalized adjoint Casimir says

\[
\sum_{a=1}^8\|[T_a,Y]_{\mathbb R}\|^2=6\|Y\|^2.
\tag{5}
\]

For one pair in (4), differentiating twice in \(X_i\) gives \(6\|X_j\|^2\), and conversely for \(X_j\). Every spatial matrix occurs in eight pairs. Therefore

\[
\Delta_XV=48\rho^2,
\qquad \Delta_X\rho^4=4(72+2)\rho^2=296\rho^2.
\tag{6}
\]

It follows that the literal polynomial

\[
\boxed{H_4(X)=V(X)-\tfrac6{37}\rho^4}
\tag{7}
\]

is a homogeneous invariant harmonic of degree four. It is nonzero: at a unit tuple with only one spatial matrix nonzero, all commutators vanish and \(H_4=-6/37\).

## Every degree \(4k\)

For a homogeneous polynomial \(p_m\) of degree \(m\), let \(\mathsf H_mp_m\) denote its top homogeneous harmonic component in the Euclidean Fischer decomposition. In 72 dimensions it can, for example, be defined by the finite formula

\[
\mathsf H_mp_m
=\sum_{j=0}^{\lfloor m/2\rfloor}
\frac{(-1)^j\Gamma(m+35-j)}{4^j j!\,\Gamma(m+35)}
\rho^{2j}\Delta_X^jp_m.
\tag{8}
\]

The Laplacian product rule verifies that this polynomial is harmonic, and \(p_m-\mathsf H_mp_m\) is divisible by \(\rho^2\). The construction commutes with every orthogonal action on \(\mathbb R^{72}\), hence with both physical groups here.

Define

\[
H_{4k}=\mathsf H_{4k}(H_4^k),\qquad k\ge1.
\tag{9}
\]

Every \(H_{4k}\) is invariant and nonzero. To prove the latter, the quadratic polynomial \(\rho^2\) is irreducible in the real polynomial ring in 72 variables, hence prime. A nonzero homogeneous harmonic polynomial is not divisible by \(\rho^2\): applying the Laplacian product rule and descending in degree proves this, or it follows from uniqueness of the Fischer decomposition. Since \(H_4\) is nonzero harmonic, \(\rho^2\) cannot divide \(H_4^k\). If the top harmonic in (9) vanished, its Fischer decomposition would make \(H_4^k\) divisible by \(\rho^2\), a contradiction.

Normalize their restrictions to the unit physical sphere:

\[
Y_k(\omega)=\frac{H_{4k}(\omega)}{\|H_{4k}\|_{L^2(\mathbb S^{71})}}.
\tag{10}
\]

The Euclidean polar-coordinate Laplacian gives

\[
\boxed{-\Delta_{\mathbb S^{71}}Y_k
=4k(4k+70)Y_k,\qquad
\langle Y_k,Y_j\rangle=\delta_{kj}.}
\tag{11}
\]

Each \(Y_k\) is a scalar invariant under the physical spatial and gauge actions. Its increasing spherical degree is an internal shape frequency, not an increasing ordinary Spin(9) label.

## Fixed ordinary sector, unbounded boundary frequency

For \(w\in V_{\lambda_0}\), define the actual physical boundary section

\[
h_{k,w}(\omega)=Y_k(\omega)w.
\tag{12}
\]

The scalar factor and constant carrier are both gauge invariant. The physical gauge constraint therefore holds exactly, including its fermion action. Spatial Spin(9) acts on (12) solely through \(w\), because \(Y_k\) is invariant. Consequently every space

\[
\mathcal C_k=\{h_{k,w}:w\in V_{\lambda_0}\}
\tag{13}
\]

is one copy of the same ordinary representation \((16,0,0,0)\), and the copies are mutually orthogonal. Their full boundary Laplacian eigenvalues are the unbounded values in (11).

For any fixed unit \(w\), the exact comparison is

\[
\|h_{k,w}\|=1,\qquad
\langle h_{k,w},-\Delta_{\mathbb S^{71}}h_{k,w}\rangle
=4k(4k+70),
\qquad
C_2^{\rm ordinary}h_{k,w}=368\,h_{k,w}.
\tag{14}
\]

Here \(368=16(16+7)\). In particular no fixed multiple of \(1+C_2^{\rm ordinary}\) bounds the full spherical boundary frequency on the physical space. Every member of (13) lies far below the new first-row cutoff, while the boundary frequency remains arbitrarily large.

These data have ordinary physical form realizations. If \(f\) is any smooth radial function with compact support in an annulus away from zero, then

\[
u_{k,w}(r\omega)=r^{-71/2}f(r)Y_k(\omega)w
\tag{15}
\]

is a compact smooth physical vector in the same fixed ordinary sector. Its angular kinetic term is

\[
\frac{4k(4k+70)}2\int r^{-2}|f(r)|^2\,dr.
\tag{16}
\]

All terms use the original Cartesian density and Clifford fiber. Thus the boundary construction is compatible with the actual physical domains; it is not a formal tensor space added to the problem.

The vectors (12) or (15) are not asserted to solve a fixed-energy BFSS equation. They show exactly why finitely many ordinary labels do not give a finite full-boundary-frequency range. Bounds on actual solutions can still suppress or eliminate sufficiently high boundary frequencies using their elliptic equation. Such an estimate is additional analysis, compatible with this construction, and must retain the remaining shape-frequency degrees of freedom rather than infer their absence from the ordinary cutoff.
