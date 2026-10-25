# Normal spectral connection growth

An exact spectral trivialization of the frozen normal oscillator cannot have its connection square bounded by a constant times the fast excitation energy on every level. The obstruction already occurs for commuting scalar centers of \(SU(2)\), inside the exact residual Cartan-neutral sector, with a uniform positive gap and a neutral vacuum. It comes from the bosonic change of width; no internal curvature, charged fast zero mode, or moving normal-plane defect is needed.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The frozen physical oscillator is the one in [physical normal quadratic heat](physical-normal-quadratic-heat.md), specialized to scalar centers. This is a new deduction without independent review. It excludes one proposed all-level derivative estimate, rather than a local heat comparison that retains the connection or controls it thermally.

## Neutral scalar-center family

Take two singleton blocks with separation \(r e_9\), where \(r\) ranges in a compact interval \([r_0,r_1]\subset(0,\infty)\). The perpendicular normal plane is independent of \(r\). There are eight complex transverse bosonic coordinates, or sixteen real coordinates, and sixteen complex fast fermion modes. The fermion polarization depends only on \(e_9\), so it is also independent of \(r\). Its filled ground is residual-torus-neutral.

After subtracting the cancelling bosonic and fermionic vacuum energies, the exact fast Hamiltonian has the form

\[
H_f(r)=r\bigl(N_b(r)+N_f\bigr).
\tag{1}
\]

The physical boson mass is the inherited ambient rank \(N\). It changes the Gaussian width from \(r^{1/2}\) to \((Nr)^{1/2}\), but cancels from its logarithmic derivative with respect to \(r\).

For one complex coordinate, let \(b_1(r),b_2(r)\) be the two real oscillator annihilators and use charge eigenmodes

\[
a_+(r)=\frac{b_1(r)-ib_2(r)}{\sqrt2},
\qquad
 a_-(r)=\frac{b_1(r)+ib_2(r)}{\sqrt2}.
\tag{2}
\]

Their creation operators have opposite charges under the residual \(U(1)\). Let \(U(r)\) be the canonical unitary dilation taking a fixed reference oscillator Fock basis to the basis at frequency \(r\). It commutes with that charge. In the reference basis its skew-adjoint connection is, up to an immaterial common sign,

\[
\mathcal A_r=U(r)^*\partial_rU(r)
=\frac1{4r}\sum_{j=1}^{16}
\bigl(b_j^2-b_j^{\dagger2}\bigr)
=\frac1{2r}\sum_{I=1}^{8}
\bigl(a_{I,+}a_{I,-}-a_{I,+}^\dagger a_{I,-}^\dagger\bigr).
\tag{3}
\]

The first equality follows by differentiating the normalized Gaussian dilation. The second uses \(b_1^2+b_2^2=2a_+a_-\) in each complex coordinate. Equation (3) preserves total residual charge.

## Exact level growth

Put the fermions in their fixed neutral ground and seven complex bosonic coordinates in their vacuum. In the remaining complex coordinate choose the normalized neutral number vector

\[
\Psi_\ell=|\ell,\ell\rangle\otimes|0\rangle^{\otimes7}
\otimes\Omega_F,
\qquad \ell=0,1,2,\ldots.
\tag{4}
\]

Its fast excitation energy and connection norm are exactly

\[
\boxed{
\langle\Psi_\ell,U^*H_f(r)U\Psi_\ell\rangle=2r\ell,
\qquad
\lVert\mathcal A_r\Psi_\ell\rVert^2
=\frac{\ell^2+(\ell+1)^2+7}{4r^2}.
}
\tag{5}
\]

Indeed, pair annihilation has coefficient \(\ell\), pair creation has coefficient \(\ell+1\), and the seven vacuum coordinates each contribute one pair-creation vector. All resulting vectors are orthogonal. Thus for every fixed \(r>0\),

\[
\frac{\lVert\mathcal A_r\Psi_\ell\rVert^2}
{1+\langle\Psi_\ell,U^*H_f(r)U\Psi_\ell\rangle}
\longrightarrow\infty
\quad\text{as }\ell\to\infty.
\tag{6}
\]

In particular there is no finite constant, even at this fixed rank and fixed gap, for an all-level form inequality
\(\mathcal A_r^*\mathcal A_r\preceq C[1+U^*H_f(r)U]\).
Multiplying the connection square by the physical slow kinetic coefficient does not change this failure.

This is not merely an avoidable phase choice in a nondegenerate eigenbasis. Let \(\Pi_L\) be the reference projection onto total excitation number \(L\). Any differentiable unitary \(V(r)\) satisfying the exact spectral identity

\[
V(r)^*H_f(r)V(r)=r(N_b+N_f)
\tag{7}
\]

differs from \(U(r)\) by a unitary \(W(r)\) preserving each \(\Pi_L\). Its connection is
\(W^*\mathcal A_rW+W^*W'\). The second term is block diagonal in \(L\), so it cannot cancel

\[
\Pi_{L+2}W^*\mathcal A_rW\Pi_L
=W_{L+2}^*(\Pi_{L+2}\mathcal A_r\Pi_L)W_L.
\tag{8}
\]

The operator norm of this block is invariant under the allowed rotations. Taking \(L=2\ell\) and using the pair-creation component of (5) proves a lower bound \((\ell+1)/(2r)\) for that norm. Therefore every exact spectral trivialization has the same quadratic obstruction to a connection-square bound linear in the energy. If the trivializations are residual-equivariant, the argument applies inside the neutral subspace used above.

## Thermal distinction

The obstruction is to a statewise form bound. It does not force a large connection expectation in a frozen thermal state. For one complex coordinate, the two charge occupations are independent geometric variables in the full ordinary oscillator Gibbs state. Put
\(\bar n=(e^{\beta r}-1)^{-1}\).
The diagonal expectation of the squared connection contribution is

\[
\left\langle
\left|\frac{a_+a_--a_+^\dagger a_-^\dagger}{2r}\right|^2
\right\rangle
=\frac{\bar n^2+(\bar n+1)^2}{4r^2}.
\tag{9}
\]

Distinct coordinate contributions have zero cross expectation. Thus the sixteen-real-coordinate family has

\[
\boxed{
\langle\mathcal A_r^*\mathcal A_r\rangle_{\beta,\mathrm{full}}
=\frac2{r^2}\bigl[\bar n^2+(\bar n+1)^2\bigr].
}
\tag{10}
\]

This is \(O(r^{-2})\) when \(\beta r\) is bounded below. It is a frozen full-charge thermal identity; it is not a bound in the actual slow–fast correlated Gibbs state, nor a neutral-projected thermal formula.

Consequently a Kato or Bogoliubov transport of the neutral ground line is compatible with a useful vacuum derivative estimate, while exact transport of every excitation introduces a quadratic number cost. A proof using the latter must retain its complete covariant kinetic form, obtain a suitable weighted trace estimate, or establish a different common-reference comparison. The uniqueness and neutrality of the vacuum, together with a gap and a scalar fiber heat bound, do not themselves supply the missing all-level kinetic transfer.
