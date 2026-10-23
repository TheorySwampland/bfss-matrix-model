# Brownian current covariance

The actual Brownian current is centered by Spin(9) symmetry. Its correlation with other Brownian replicas can be written as an explicit extra cross-contraction. A sharper endpoint estimate, using the vanishing one-current vacuum component, bounds the integrated squared current derivative by \(K_L u(n^2-1)e^{\kappa_Lu(n^2-1)}\). In particular, two correlated currents have an actual weighted covariance bound with an \(O(un^2)\) prefactor.

The result retains the full Brownian fermion factors and the Itô drift. It does not discard a correlated leaf, and it does not close a connected forest expansion.

The [entry](../ENTRY.md) was reread in full. This continuation uses the [clustered Brownian minor estimate](clustered-brownian-minor.md), with
\[
d=n^2-1,\qquad s=\sec(L/2),\qquad
\kappa=15360s^2,\qquad L<\pi.
\]
The new deductions await independent review.

## Exact centering

Index the Hermitian quadratic generators by \(\ell=(I,a)\), and put
\[
A_\ell=\sqrt{\frac2n}\,B_\ell.
\]
The exact finite-Fock process is
\[
d\mathcal U_t=\sum_\ell A_\ell\mathcal U_t\,dW_\ell(t)
+\frac Cn\mathcal U_t\,dt,
\qquad C=\sum_\ell B_\ell^2.
\tag{1}
\]
For a clustered holonomy, define the normalized actual current
\[
J_\ell(W)=\omega_g(A_\ell\mathcal U_u),
\qquad
\omega_g(X)=\frac{\operatorname{Tr}(U(g)X)}{\chi_F(g)}.
\]
The Brownian expectation of (1) is \(e^{uC/n}\). Since \(C\) and \(U(g)\) commute with Spin(9), while \(B_{Ia}\) transforms as a spatial vector,
\[
\boxed{\quad
\mathbb E J_{Ia}
=\sqrt{\frac2n}\,\omega_g(B_{Ia}e^{uC/n})=0.
\quad}
\tag{2}
\]
This is a statement about the full Gaussian marginal. A current at a particular Brownian path, or conditioned on correlated replicas, need not vanish.

## Endpoint rank saving

Use the doubled-vacuum realization
\(\omega_g(X)=\langle\Omega,\jmath_T(X)\Omega\rangle\), where
\(T^{\mathsf T}T=1\) and \(\|T\|^2\le s\). Write
\[
L_\ell=\jmath_T(A_\ell),\qquad
\widetilde{\mathcal U}=\jmath_T(\mathcal U).
\]
The preceding note proves
\[
\begin{aligned}
\left\|\sum_\ell L_\ell^\dagger L_\ell\right\|,
\ \left\|\sum_\ell L_\ell L_\ell^\dagger\right\|
&\le \rho,\qquad \rho:=7680s^2d,\\
\mathbb E\|\widetilde{\mathcal U}_t v\|^2
&\le e^{\kappa dt}\|v\|^2.
\end{aligned}
\tag{3}
\]
The generic operator-row bound in (3) is not the optimal estimate when the current is next to \(\Omega\).

In real Majorana coordinates, write
\[
B_\ell=\frac12\sum_{p,q}(h_\ell)_{pq}\psi_p\psi_q,
\qquad
h_{Ia}=i\Gamma^I\otimes f_a.
\]
The normalization \(\operatorname{tr}(t_at_b)=\delta_{ab}\) gives
\[
\operatorname{Tr}(h_\ell^\dagger h_m)=32n\,\delta_{\ell m}.
\]
Thus the exterior coefficients
\[
b_\ell=\sum_{p<q}(h_\ell)_{pq}e_p\wedge e_q
\]
are orthogonal with \(\|b_\ell\|^2=16n\).

Let \(P\) be the creation-part map from the doubled real-Majorana coefficient space, complexified, to its vacuum one-particle space. With \(\{\psi_p,\psi_q\}=\delta_{pq}\), this map has complex operator norm one. The two-particle component of \(\jmath_T(B_\ell)\Omega\) is \(\Lambda^2(PT)b_\ell\).

There is no vacuum component: \(\omega_g(B_\ell)=0\) by the same spin symmetry as (2). A quadratic operator acting on the vacuum has only vacuum and two-particle components. Therefore, for every complex coefficient vector \(z\),
\[
\left\|\sum_\ell z_\ell\jmath_T(B_\ell)\Omega\right\|
\le 4s\sqrt n\,\|z\|_{\ell^2}.
\]
Taking adjoints gives the same estimate, using the conjugate coefficient map and the conjugate zero vacuum expectation. After the normalization in \(A_\ell\),
\[
\boxed{\quad
\left\|\sum_\ell z_\ell L_\ell\Omega\right\|,
\ \left\|\sum_\ell z_\ell L_\ell^\dagger\Omega\right\|
\le \sqrt{\alpha}\,\|z\|_{\ell^2},
\qquad \alpha:=32s^2.
\quad}
\tag{4}
\]
Equivalently, the endpoint analysis map
\[
v\longmapsto
\bigl(\langle\Omega,L_\ell v\rangle\bigr)_\ell
\]
has norm at most \(\sqrt\alpha\), independently of rank. In particular,
\[
\mathbb E\|J\|_{\ell^2}^2\le\alpha e^{\kappa du}.
\tag{5}
\]
This gain uses the actual spin-traceless current and its two-particle vacuum geometry. It is not a complete-boundedness assertion for an adjoint-color contraction.

## Opened Brownian insertion

For a coordinate Cameron–Martin derivative at time \(t\), the exact insertion identity is
\[
D_{t,b}\mathcal U_u
=\mathcal U(u,t)A_b\mathcal U(t,0),
\qquad 0<t<u.
\]
It follows by adding a deterministic Cameron–Martin drift to (1) and differentiating its linear equation. The Itô drift \(C/n\) remains in both evolution segments. Consequently
\[
\boxed{\quad
D_{t,b}J_\ell
=\omega_g\!\left(
A_\ell\mathcal U(u,t)A_b\mathcal U(t,0)
\right).
\quad}
\tag{6}
\]
The right side is the full, unnormalized insertion numerator. It is defined even if the pathwise spin trace is zero.

Apply (4) at the left endpoint of its doubled realization. Brownian increments before and after \(t\) are independent. Conditioning on the past and using (3),
\[
\begin{aligned}
\sum_{\ell,b}\mathbb E|D_{t,b}J_\ell|^2
&\le
\alpha\sum_b
\mathbb E\left\|
\widetilde{\mathcal U}(u,t)L_b
\widetilde{\mathcal U}(t,0)\Omega
\right\|^2\\
&\le
\alpha e^{\kappa d(u-t)}
\mathbb E\sum_b
\left\|L_b\widetilde{\mathcal U}(t,0)\Omega\right\|^2\\
&\le\alpha\rho e^{\kappa du}.
\end{aligned}
\]
Hence
\[
\boxed{\quad
\mathbb E\|DJ\|_{\mathrm{HS}}^2
:=\int_0^u\sum_{\ell,b}\mathbb E|D_{t,b}J_\ell|^2\,dt
\le M_L(u,n),
\quad
M_L(u,n):=
245760s^4ud\,e^{\kappa du}.
\quad}
\tag{7}
\]
The Gaussian Poincaré inequality and (2) also give
\(\mathbb E\|J\|_{\ell^2}^2\le M_L(u,n)\).
Unlike (5), this bound vanishes at \(u=0\).

The moment estimate in (7) uses the mesh-uniform Itô construction from the preceding note. No time-derivative square of a Brownian path appears. Equation (6) can first be checked on the finite-dimensional linear stochastic equation and then extended to its coordinate Cameron–Martin derivatives in \(L^2\).

## Correlated replica identity

Let \(W^0,W^1,\ldots,W^r\) be standard marginal Brownian motions with replica covariance
\[
\mathsf W=
\begin{pmatrix}
1&w^{\mathsf T}\\
w&K
\end{pmatrix}\ge0,
\qquad
d[W_b^v,W_c^{v'}]_t
=\mathsf W_{vv'}\delta_{bc}\,dt.
\]
The matrix \(K\) may be singular. Let \(H\) be a complex functional of replicas \(1,\ldots,r\), with finite Gaussian Sobolev energy. Keep their covariance \(K\) fixed and replace \(w\) by \(\theta w\), \(0\le\theta\le1\). This remains positive semidefinite by convexity. Denote the corresponding expectation by \(\mathbb E_\theta\).

At \(\theta=0\), the distinguished current is independent of \(H\) and has mean zero. Gaussian covariance differentiation therefore gives
\[
\boxed{\quad
\mathbb E[J_\ell(W^0)H]
=\int_0^1d\theta\,
\sum_{v=1}^r w_v
\int_0^u dt\,\sum_b
\mathbb E_\theta\!\left[
(D^0_{t,b}J_\ell)(D^v_{t,b}H)
\right].
\quad}
\tag{8}
\]
The derivatives are coordinate Cameron–Martin derivatives of the displayed replica functionals, before choosing any independent-noise realization. The usual Gaussian factor \(1/2\) is canceled by the two symmetric off-diagonal covariance blocks.

For smooth cylinder functionals, (8) follows directly by differentiation of their finite Gaussian expectation. The bounds in (7) and the assumed Sobolev energy permit its \(L^2\) extension. In particular, the identity keeps the new contraction between the distinguished replica and the remaining replicas explicit.

Define
\[
\mathcal E_K(H)=
\mathbb E_K\int_0^u dt\,
\sum_b\sum_{v,v'=1}^r
K_{vv'}\,
\overline{D^v_{t,b}H}\,
D^{v'}_{t,b}H.
\]
The Schur complement of the scalar upper-left block of \(\mathsf W\) gives
\(ww^{\mathsf T}\le K\). Thus, pointwise,
\[
\left|\sum_vw_vD^v_{t,b}H\right|^2
\le
\sum_{v,v'}K_{vv'}
\overline{D^v_{t,b}H}\,
D^{v'}_{t,b}H.
\]
Use Cauchy–Schwarz in (8), including its current index. The distinguished marginal remains standard for every \(\theta\), and the remaining marginal remains \(K\). Equation (7) proves
\[
\boxed{\quad
\left\|\mathbb E[J(W^0)H]\right\|_{\ell^2}
\le
\sqrt{M_L(u,n)}\,\sqrt{\mathcal E_K(H)}.
\quad}
\tag{9}
\]
There is no explicit replica-count factor. The full Sobolev energy of the actual \(H\) remains on the right; it has not been replaced by the energy of an unweighted or independent model.

## Two-current consequence

For two replicas with correlation \(\rho_0\in[-1,1]\), let both currents use the same clustered holonomy and source. Apply (8) to the two current vectors and contract their indices with any matrix of operator norm at most one. Cauchy–Schwarz and (7) yield
\[
\boxed{\quad
\left|\sum_\ell
\mathbb E\bigl[J_\ell(W^0)J_\ell(W^1)\bigr]\right|
\le |\rho_0|\,M_L(u,n).
\quad}
\tag{10}
\]
The same bound holds with conjugation of the second current. More generally, the covariance matrix, with or without that conjugation, has trace norm at most \(|\rho_0|M_L(u,n)\).

This is a weighted finite-source statement for the exact Brownian currents. Its \(ud\) prefactor has the required planar rank scale, but the exponential still contains \(du\). Iterating (8) also differentiates the remaining interacting factors and introduces further insertions. Neither (7) nor (10) controls the complete higher-order connected tree or establishes a uniform analytic disk for the logarithm. They supply an exact centered-current mechanism and an explicit bounded additional edge for that further analysis.
