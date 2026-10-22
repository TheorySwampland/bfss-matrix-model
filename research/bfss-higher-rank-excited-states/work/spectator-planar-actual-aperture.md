# Spectator actual planar aperture

Date: 2026-10-22. Batch: 074. Status: an all-state geometric-aperture estimate for the exact quadratic fluctuation flow along the actual coupled planar tail. The new analytic deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. No earlier flight, spectrum, coefficient certificate, or numerical calculation is rerun.

The [principal aperture bound](spectator-planar-quantum-aperture.md) extends to the actual full forty-five-coordinate quadratic propagator. The extension uses exact Jacobi commutators and the actual trajectory's discrete symmetries; a generic near-identity coefficient error alone would not justify it. The resulting bound is uniform over all input states, including arbitrary excitation and entanglement in the other variables. It does not extend the nonlinear propagation interval or determine a minimal-domain endpoint trace.

## Actual geometric row

Fix an actual batch-069 [attached negative planar tail](spectator-planar-finite-flight.md), its endpoint \(T\), and a sufficiently late fixed entry \(u_0=T-t_0>0\). Set

$$
u=T-t,\qquad r=\frac{u}{u_0},\qquad
\tau=-\log r,\qquad \epsilon_0=\hbar u_0^3.
\tag{1}
$$

For full physical variations, use the canonical projective coordinates

$$
Z=(Q,\Pi)=(u\,\delta q,u^2\delta p),\qquad
[Z_j,Z_k]=i\hbar u^3J_{jk},
\quad
J=\begin{pmatrix}0&I_{45}\\-I_{45}&0\end{pmatrix}.
\tag{2}
$$

All forty-five canonical momenta are included. The actual linear transfer \(T(r)\) in these coordinates is conformally symplectic:

$$
Z(r)=T(r)Z_0,\qquad T(r)JT(r)^{\mathsf T}=r^3J.
\tag{3}
$$

Let \(j=1,2,3\) denote axial shear and the two off-axis shears, with \(k=(2,1,1)\). Their kinetic mass is one. The raw final geometric observables are precisely the principal growing combinations, evaluated in the actual final coordinates:

$$
U_j^{\rm geom}(r)
=\frac{\Pi_j+(k_j+2)Q_j}{2k_j+3}.
\tag{4}
$$

Thus these are explicit position-momentum apertures in the fixed planar frame, rather than apertures defined only after an unspecified asymptotic coordinate change. Write \(\ell_j\) for the constant row in (4), and let

$$
R_j(r)=\ell_jT(r)
\tag{5}
$$

be its exact Heisenberg pullback to the initial projective variables.

The [geometric-row calculation](spectator-planar-geometric-row.md) proves

$$
r^{k_j}R_j(r)=L_j+O(r^{1/2}),
\qquad L_j\ne0.
\tag{6}
$$

The three fixed rows \(L_j\) are independent and pairwise Poisson commuting. The error is a row-norm estimate on the full ninety-dimensional phase space, with constants independent of \(\hbar\) and \(r\).

The companion geometric-row note writes its input rows on the physical variables \((y_0,\pi_0)\). The rows here are those rows composed with \(\operatorname{diag}(u_0^{-1}I,u_0^{-2}I)\), so that they act on \(Z_0\) as in (2). This fixed normalization is why their quantum commutator below contains \(\epsilon_0=\hbar u_0^3\).

The reason (6) holds for these raw rows is specific to the actual trajectory. Its scalar Hessian commutes with two canonical involutions,
\(g_x=R_x(\pi)P_aP_b\) and \(g_y=R_y(\pi)P_aP_bP_c\).
Axial shear belongs to the \((+,+)\) character, while the two off-axis shears belong to \((-,+)\) and \((+,-)\). Each character has a unique highest projective exponent, respectively \(2,1,1\), and a gap at least one to the remaining exponents in that character. The actual coefficient error is \(O(e^{-\tau/2})\). Integrating the derivative of \(e^{-k_j\tau}R_j\) gives (6). The symmetry prevents a faster axial mode from contaminating either off-axis row.

Without this protection, a coefficient correction \(O(r^\gamma)\) multiplying the faster axial mode could dominate an off-axis \(r^{-1}\) term. The generic left indicial frame from batch 073 is therefore insufficient by itself for a claim about these raw off-axis observables.

## Fixed input conjugate

Choose once, at the fixed entry, three real rows \(w_j\) in the same respective characters as \(L_j\), such that

$$
L_iJw_j^{\mathsf T}=\delta_{ij},\qquad
w_iJw_j^{\mathsf T}=0.
\tag{7}
$$

Such choices exist by finite-dimensional symplectic linear algebra. In an orthogonal canonical character frame, one possible ambient choice is
\(w_j=L_jJ/\lVert L_j\rVert^2\).
Define the fixed initial observables
\(U_{0,j}=L_jZ_0\) and \(W_{0,j}=w_jZ_0\).
They satisfy \([U_{0,i},W_{0,j}]=i\epsilon_0\delta_{ij}\). In particular the input conjugate cap below does not depend on the final \(r\).

Different characters are symplectically orthogonal. It follows that the exact pullback observables in (5) obey

$$
[R_i(r)Z_0,W_{0,j}]
=i\epsilon_0\,\delta_{ij}c_j(r),
\qquad
c_j(r)=r^{-k_j}\bigl(1+O(r^{1/2})\bigr).
\tag{8}
$$

There are also exact identities
\([R_iZ_0,R_jZ_0]=0\) and \([W_{0,i},W_{0,j}]=0\).
The first follows from (3) and the commuting final rows in (4), not merely from an asymptotic estimate.

After decreasing a fixed terminal range \(0<r\le r_*\), choose \(C_0\) so that

$$
\left|r^{k_j}c_j(r)-1\right|
\le \delta(r):=C_0r^{1/2}\le\frac12
\quad (j=1,2,3).
\tag{9}
$$

All these constants depend on the chosen fixed tail and entry, but not on the quantum state, \(\hbar\), or the final \(r\). The same statements hold uniformly on a compact family of tails with uniform coefficient bounds and nondegenerate row limits. No numerical value of \(C_0\) or \(r_*\) is asserted.

## Uniform cap transfer

Let \(\mathcal M_r\) be the exact metaplectic propagator of the full actual quadratic bosonic Hamiltonian between the two finite sections. It includes the coupled Hessian along the actual trajectory, not just its limiting block-diagonal value. For fixed positive cap widths define

$$
P_{\mathbf b}
=\prod_{j=1}^3\mathbf1_{[-b_j,b_j]}(W_{0,j}),
\qquad
Q_{\mathbf a}(r)
=\prod_{j=1}^3\mathbf1_{[-a_j,a_j]}
\bigl(U_j^{\rm geom}\text{ at the final section}\bigr).
\tag{10}
$$

The products are joint spectral projections because each respective list commutes. Then

$$
\boxed{
\left\|Q_{\mathbf a}(r)\mathcal M_rP_{\mathbf b}\right\|
\le
\prod_{j=1}^3
\min\left\{1,
\left(\frac{2a_jb_j}
{\pi\epsilon_0|c_j(r)|}\right)^{1/2}\right\}.
}
\tag{11}
$$

In particular, the actual-tail bound has the principal geometric scale:

$$
\left\|Q_{\mathbf a}(r)\mathcal M_rP_{\mathbf b}\right\|
\le
\prod_{j=1}^3
\min\left\{1,
\left(\frac{2a_jb_jr^{k_j}}
{\pi\epsilon_0[1-\delta(r)]}\right)^{1/2}\right\},
\qquad (k_1,k_2,k_3)=(2,1,1).
\tag{12}
$$

Here is the proof without an input moment or Gaussian assumption. Pull back the final projection by \(\mathcal M_r\). Equation (8) gives three independent Heisenberg pairs, with scalar commutators \(i\epsilon_0c_j(r)\), and zero cross-commutators between different pairs. Complete their six-dimensional symplectic span to a full canonical basis. In this representation the product of cap operators acts on three independent Schrödinger factors, with identity on the entire remaining factor. For one such pair, the Fourier-kernel identity is

$$
\left\|
\mathbf1_{[-a,a]}(X)
\mathbf1_{[-b,b]}(-i\epsilon_0c\,\partial_X)
\right\|_{\rm HS}^2
=\frac{2ab}{\pi\epsilon_0|c|}.
\tag{13}
$$

The one-pair operator norm is bounded by this Hilbert–Schmidt norm and by one. Tensoring the three pair estimates proves (11). The ancillary factor can be infinite-dimensional, so the full operator need not be Hilbert–Schmidt; its operator norm is still the same tensor-factor norm. Arbitrary entanglement with that factor does not change the estimate. Equation (9) gives (12).

This is a factorization of the two cap algebras at each fixed finite \(r\). It does not assert a reducing three-coordinate Hamiltonian subsystem of the actual full quadratic dynamics.

The same proof applies to bounded square-integrable smooth cap profiles, replacing each interval factor in (11) by the corresponding one-pair Hilbert–Schmidt factor and the elementary supremum-norm bound. It also applies to density matrices supported in the initial joint cap.

The intervals can be translated without changing the bound. In particular, shifting an absolute output observable by the actual classical center leaves its aperture estimate unchanged, since (13) depends only on interval lengths.

For a general normalized input \(f\), set
\(e_{\mathbf b}(f)=\|(1-P_{\mathbf b})f\|\).
The explicit leakage form is

$$
\|Q_{\mathbf a}(r)\mathcal M_rf\|
\le
\prod_{j=1}^3
\min\left\{1,
\left(\frac{2a_jb_j}
{\pi\epsilon_0|c_j(r)|}\right)^{1/2}\right\}
+e_{\mathbf b}(f).
\tag{14}
$$

In particular, if the initial conjugate cap is exact and a fixed squared norm fraction \(p>0\) must remain in the final aperture, each one-pair factor gives the necessary condition

$$
r^{k_j}\ge
\frac{\pi\epsilon_0p[1-\delta(r)]}{2a_jb_j}.
\tag{15}
$$

For the axial pair this retains the optimized fixed-conjugate-width scale \(r\gtrsim\sqrt{\epsilon_0}\). It is not the balanced-Gaussian width condition \(r\gtrsim\epsilon_0^{1/4}\), and it is not a sufficient nonlinear propagation interval. The one-pair Fourier examples in the principal aperture note apply after the exact canonical pair reduction above, so the small-cap operator-norm order is attained up to constants when no further input constraint is imposed.

## Fixed-\(\hbar\) endpoint statement

At fixed \(\hbar,u_0>0\) and fixed positive final cap widths, every input in the ambient full-coordinate Hilbert space satisfies

$$
\lim_{r\downarrow0}
\|Q_{\mathbf a}(r)\mathcal M_rf\|=0.
\tag{16}
$$

Indeed, fix finite \(\mathbf b\), use (14) and \(c_j(r)\to\infty\), then let all \(b_j\to\infty\). The fixed commuting input projections exhaust the Hilbert space strongly. This proof specifically uses input conjugates chosen once at the entry.

At every finite \(r>0\), however,

$$
\|Q_{\mathbf a}(r)\mathcal M_r\|=1
\tag{17}
$$

on that ambient space: \(Q_{\mathbf a}(r)\) is a nonzero projection and \(\mathcal M_r\) is unitary. Inputs chosen separately for each terminal section can therefore avoid a uniform loss statement by allowing their conjugate widths to grow. The strong statement (16) and the unrestricted norm statement (17) are compatible.

The exact center Clifford transport from the [actual quantum-tail calculation](spectator-planar-quantum-tail.md#clifford-endpoint) is a unitary finite-dimensional factor with an operator-norm endpoint limit. Tensoring it with \(\mathcal M_r\) leaves (11)–(17) unchanged. The position-dependent matrix fluctuation and the scalar cubic and quartic fluctuations are not included in this quadratic statement; they still require their own propagation and source estimates.

## Adapted frame and physical scope

There is also an exact all-coordinate adapted formulation. The [symplectic-frame construction](spectator-planar-symplectic-frame.md) repairs the batch-073 left indicial conjugacy to a symplectic one. In its moving Darboux frame, the three growing and conjugate observables have exact transfer factors \(r^{-k_j}\) and \(r^{k_j+3}\), respectively, with the correct commutator \(i\hbar u^3\). Thus the principal aperture formula holds exactly for those adapted caps. Their coefficient difference from raw geometric rows tends to zero, but that coefficient statement alone is not an unrestricted \(L^2\) comparison of spectral caps. Equations (6)–(9) are the separate reason the raw caps in (4) also satisfy the uniform bound.

The row geometry identifies
\(\bigcap_j\ker L_j\)
with the tangent of the eighty-seven-dimensional planar escape manifold at the actual connected orbit. This kernel is coisotropic. The rows annihilate clock and rotation Jacobi fields and remain three independent directions on the actual characteristic quotient. They do not remove the residual \(SO(5)\) quadratic moment constraint described in [the constraint-slice note](spectator-planar-constraint-slice.md).

All estimates were proved on the full forty-five-coordinate Schrödinger space and full Clifford fiber. Their upper bounds also apply when input vectors satisfy additional inherited physical conditions. The cap observations need not preserve the physical equivariant domain, and no unrestricted-norm lower bound on that smaller domain is asserted. No residual angular variables are discarded, no nonlinear endpoint limit is obtained, and no selfadjoint completion or minimal-domain boundary trace is selected.
