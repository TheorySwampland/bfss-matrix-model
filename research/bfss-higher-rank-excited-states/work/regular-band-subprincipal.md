# Regular band subprincipal form

Date: 2026-10-13. Status: a fixed-occupation expansion of the actual intrinsic band compression through order $h$, with a relative $O_M(h^2)$ remainder and an energy-localized comparison of its propagator with the Taylor generator. This develops [regular occupation chart gluing](regular-occupation-chart-gluing.md), rather than reviewing it. The unit [ENTRY](../ENTRY.md) supplies the scope and source boundary. This note proves the compressed comparison. The subsequent [filtered dressing](regular-band-dressed-dynamics.md) supplies the actual full tubular Dirichlet comparison from weighted spectral leakage and a bounded intertwining defect; it is not inferred from the stationary Feshbach estimate alone.

## Result

Use the compact regular base $B$, the actual tubular Dirichlet domain, and the isometric finite-band embedding $J_{h,M}$ of [the geometric construction](regular-occupation-chart-gluing.md#actual-finite-band). In this note $M$ is **fixed**, as are $B$, the minimum pair separation, and the tube radius. Put $h=L^{-3/2}$ and retain the full residual-torus-neutral band

$$
\mathcal E_M=\operatorname{Ran}\mathbf1_{[0,M]}(\mathcal N).
\tag{1}
$$

Let $A_h$ be the self-adjoint operator associated with the actual compressed form

$$
a_h[f,g]=\mathfrak q_h[J_{h,M}f,J_{h,M}g],
\qquad D(a_h)=H_0^1(B;\mathcal E_M)_{\rm phys}.
\tag{2}
$$

There is an intrinsic Hermitian form $k_h$ such that

$$
\boxed{
a_h=q_{{\rm BO},h}+h k_h+r_h,
\qquad
|r_h[f,g]|
\le C_Mh^2\|f\|_{\mathcal G_h}\|g\|_{\mathcal G_h},
}
\tag{3}
$$

where

$$
q_{{\rm BO},h}[f]
=\tfrac12\|h\nabla^Mf\|^2+\langle f,H_ff\rangle,
\qquad
\|f\|_{\mathcal G_h}^2=q_{{\rm BO},h}[f]+\|f\|^2.
\tag{4}
$$

The complete Berry connection is retained in (4). In a local band frame, expanding that connection moves its first-order matrix into the explicit subprincipal coefficient $H_1$. Thus (3) is the invariant version of $H_0+hH_1+O_M(h^2)$, with **all** retained matrix entries present.

Let $B_h$ denote the self-adjoint Taylor operator associated with $q_{{\rm BO},h}+h k_h$. For any fixed $\vartheta\in C_c^\infty(\mathbb R)$ and $T<\infty$,

$$
\boxed{
\sup_{|\tau|\le T}
\left\|
\left(e^{-i\tau A_h/h}-e^{-i\tau B_h/h}\right)\vartheta(B_h)
\right\|\le C_{M,\vartheta,T}h.
}
\tag{5}
$$

Equation (5) is an actual comparison of the two **compressed** propagators. Its proof below uses the coefficient-level differential remainder and a common uniform elliptic operator domain, in addition to (3). It is not a Duhamel inference from an unspecified quadratic-form error.

## Coefficient

Write $S_t$ for the shape operator of the normalized commuting manifold in normal direction $t$. With the normal-connection horizontal lift, the exact inverse tangential metric and density are

$$
\mathcal A_h=(I-hS_t)^{-2},
\qquad
\ell_h=\log\det(I-hS_t).
\tag{6}
$$

On the fixed tube $|ht|<\varepsilon$,

$$
\begin{aligned}
\mathcal A_h&=I+2hS_t+h^2\mathcal R_A(b,t;h),
&|\mathcal R_A|&\le C|t|^2,\\
\ell_h&=-h\mu(b,t)+h^2\mathcal R_\ell(b,t;h),
&\mu(b,t)&=\operatorname{tr}S_t.
\end{aligned}
\tag{7}
$$

The corresponding bounds hold after any prescribed fixed number of base derivatives and the fast derivatives used below. The function $\mu$ is linear in $t$.

Let $P=P_M$ denote the uncut finite-band projection. In a local orthonormal tangent frame $e_i$, define the full matrix-valued shape tensor and first-order potential by

$$
\begin{aligned}
\Sigma^M_{ij}(b)&=P\,(S_t)_{ij}\,P\big|_{\mathcal E_M},\\
W_1^M(b)&=P\,[V_3(b,t)+V_F(t)]\,P\big|_{\mathcal E_M}.
\end{aligned}
\tag{8}
$$

Here $V_3$ and $V_F(t)$ are the exact cubic and fast-linear Yukawa coefficients in

$$
(V_4+V_F)/L
=V_2(b,t)+V_F(b)+hV_3(b,t)+h^2V_4(t)+hV_F(t).
\tag{9}
$$

All matrix elements in (8) are retained, including couplings between different occupation levels, equal-energy root occupations, and Clifford states. No scalar eigenline or isolated graph potential is selected.

With the natural contraction over tangent indices, the invariant first-order form is

$$
\boxed{
k_h[f,g]
=\sum_{i,j}\langle h\nabla_i^Mf,\Sigma^M_{ij}\,h\nabla_j^Mg\rangle
+\langle f,W_1^Mg\rangle.
}
\tag{10}
$$

The sign and coefficient of the shape term follow from $\mathcal A_h=I+2hS_t+\cdots$ and the prefactor $1/2$ in the kinetic form. Formula (10) is independent of the normal and band frames. Its differential realization is a Hermitian second-order semiclassical matrix operator.

## Density and connection

The absence of an additional first-order density term in (10) is a calculation, not an omission. After the exact density unitary, the vertical kinetic form is

$$
\tfrac12\left\|\partial_tu-\tfrac12(\partial_t\ell_h)u\right\|^2.
\tag{11}
$$

Its putative order-$h$ contribution is

$$
\frac h2\operatorname{Re}\langle\partial_tu,(\partial_t\mu)u\rangle=0.
\tag{12}
$$

Indeed, $\partial_t\mu$ is independent of $t$, and the real pairing is a vertical total derivative. The actual cutoff band has compact fast support, so there is no boundary term. Polarization gives the corresponding vanishing mixed Hermitian form. Terms quadratic in $\partial_t\ell_h$ and terms involving the quadratic remainder in (7) start at $h^2$.

The density shift in the horizontal kinetic form is $-(h/2)\nabla^H\ell_h=O(h^2|t|)$. It therefore also starts at $h^2$ in the slow semiclassical graph for fixed $M$. The Born–Huang form

$$
\tfrac{h^2}{2}\|(1-P)\nabla^{\mathcal F}f\|^2
\tag{13}
$$

has the same order. None of these terms is dropped from the exact compression; each belongs to the controlled remainder in (3).

For an explicit local subprincipal matrix, choose a smooth orthonormal band frame and write

$$
\nabla^M=d+\mathcal A^M,
\qquad
\mathcal B^M=-i\mathcal A^M,
\qquad
hD=-ihd.
\tag{14}
$$

The one-form $\mathcal A^M$ is skew Hermitian and $\mathcal B^M$ is Hermitian. Adjoint and contraction below use the actual base metric and volume. In this frame the Taylor generator has the expansion

$$
\begin{aligned}
H_{0,h}&=\tfrac12(hD)^*(hD)+H_f(b),\\
H_{1,h}&=
\tfrac12\bigl[(hD)^*\mathcal B^M+(\mathcal B^M)^*(hD)\bigr]
+\sum_{i,j}(hD_i)^*\Sigma^M_{ij}(hD_j)
+W_1^M,\\
B_h&=H_{0,h}+hH_{1,h}+h^2R^{\rm frame}_h.
\end{aligned}
\tag{15}
$$

The remainder in the last line has uniformly bounded second-order semiclassical coefficients for fixed $M$. It consists of the connection-square term and the connection insertions into the shape form. Keeping $B_h$ in the invariant form (4), (10) retains these harmless terms exactly; using the strictly truncated local operator $H_{0,h}+hH_{1,h}$ changes the propagator by another $O(h)$ under the same energy/domain argument as (5).

At the level of local semiclassical symbols, the first-order matrix is consequently

$$
H_1(b,\xi)
=\mathcal B^M(b)\cdot\xi
+\sum_{i,j}\Sigma^M_{ij}(b)\xi_i\xi_j
+W_1^M(b),
\tag{16}
$$

with the indicated symmetric differential ordering. In a half-density formulation the scalar kinetic operator has its usual zero scalar subprincipal symbol; retaining the form formulation avoids dependence on that convention. Individual $H_0$ and $H_1$ expressions change under a base-dependent band frame. Their combined operator through this order is the invariant content of (3).

The full commuting base includes gauge directions. Gauge equivariance constrains derivatives along them to quadratic normal orbital generators and finite Clifford generators. At fixed $M$ they contribute $O_M(h^2)$ to the kinetic form. One may retain them in (4), (10), or reduce to a local Cartan description with the corresponding measure and connection. The Cartan–Cartan component of the second fundamental form also vanishes: varying a diagonal commuting tuple in a fixed eigenbasis stays in an affine diagonal plane. Thus a further physical Cartan reduction can simplify the shape contribution. No such simplification is needed for (3)–(5).

## Remainder

For fixed $M$, every prescribed oscillator moment and every prescribed base derivative of a band frame is uniformly bounded. The cutoff/Gram normalization in $J_{h,M}$ therefore differs from the uncut band inclusion by $O_M(h^K)$ for every fixed $K$, in the finite collection of norms needed here. This is the fixed-$M$ specialization of the growing-occupation tail bound in the [global regular note](regular-occupation-chart-gluing.md#actual-finite-band).

Taylor expansion of (6) under the fiber integral is consequently uniform. The remainders in (7) are bounded by fixed polynomial moments of $t$, and the exact potential has only the quartic remainder $h^2V_4(t)$. The horizontal derivative of a band section splits into its projected derivative and its off-band derivative. In the order-$h$ metric correction, the latter always carries one further explicit $h$, so replacing it by the projected derivative in (10) costs $O_M(h^2)$ in the graph (4).

These observations prove (3). They also give the stronger coefficient statement: in each smooth local band frame,

$$
\boxed{
A_h-B_h=h^2R_h,
\qquad
\|R_hf\|\le C_M\|f\|_{H_h^2},
}
\tag{17}
$$

where $R_h$ is a differential operator of semiclassical order at most two and all its matrix coefficients have uniform bounds with any fixed finite number of base derivatives. Here

$$
\|f\|_{H_h^2}
\asymp\|f\|+\|h\nabla^Mf\|+\|h^2(\nabla^M)^2f\|.
\tag{18}
$$

One may verify (17) directly by integrating the exact kinetic form before taking its differential realization: its second-order coefficient, first-order coefficient, and multiplier each have the displayed Taylor expansion in $C^r(B)$ for every fixed $r$. The nonlinear tubular inverse metric creates no unbounded coefficient after these fixed-band fiber integrals. This coefficient statement is stronger than a bare relative form estimate.

For the stationary problem, if $M\ge A_0(1+\Lambda)$ and $0\le z\le\Lambda$, the complementary result already proved in [regular chart gluing](regular-occupation-chart-gluing.md#actual-complement) gives

$$
\left|\mathfrak f_{h,M,z}[f]
-\left(q_{{\rm BO},h}[f]+h k_h[f]-z\|f\|^2\right)\right|
\le C_Mh^2\|f\|_{\mathcal G_h}^2.
\tag{19}
$$

The exact Feshbach correction is energy dependent and is not inserted into a time propagator by interpreting $z$ as a fixed dynamical energy.

## Propagator

The following argument concerns $A_h$ and $B_h$ on the common finite-band Hilbert space. Take $B$ with smooth boundary and use Dirichlet boundary conditions. For sufficiently small $h$, both operators have uniformly positive principal coefficient and share the operator domain

$$
\mathcal D=H^2(B;\mathcal E_M)\cap H_0^1(B;\mathcal E_M),
\tag{20}
$$

restricted to physical gauge-equivariant sections. The coefficients, their first required derivatives, and all fixed-$M$ matrix potentials are uniformly bounded.

The scalar Dirichlet elliptic estimate and interpolation give the uniform semiclassical estimate for the base Laplacian. The connection terms and all matrix potentials are bounded in the corresponding graph. The $h$-small second-order shape perturbation is absorbed for small $h$. Therefore

$$
\boxed{
\|f\|_{H_h^2}\le C_M\bigl(\|B_hf\|+\|f\|\bigr),
\qquad f\in\mathcal D.
}
\tag{21}
$$

The same estimate holds with $A_h$. Restriction to the equivariant subspace does not alter it, because the elliptic operators and the boundary conditions preserve that closed subspace.

By functional calculus, $\vartheta(B_h)$ maps into $\mathcal D$, and (17), (21) imply

$$
\|(A_h-B_h)\vartheta(B_h)\|\le C_{M,\vartheta}h^2.
\tag{22}
$$

Moreover the same estimate holds with $e^{-isB_h/h}\vartheta(B_h)$ on the right, uniformly in $s$, since the group preserves both the norm and the $B_h$ graph. Duhamel on the common domain gives

$$
\begin{aligned}
&\left(e^{-i\tau A_h/h}-e^{-i\tau B_h/h}\right)\vartheta(B_h)\\
&\quad=-\frac ih\int_0^\tau
e^{-i(\tau-s)A_h/h}(A_h-B_h)
e^{-isB_h/h}\vartheta(B_h)\,ds.
\end{aligned}
\tag{23}
$$

Unitarity and (22) yield (5), including negative times by the same argument. Thus the proof supplies the needed operator-domain control explicitly. It permits unrestricted slow oscillations within the fixed energy cutoff, including $hD=O(1)$; no fixed smooth slow-amplitude assumption is used.

## Transport scope

On a fixed semiclassical time interval, the error in (5) is $O(h)=o(h^{2/3})$. Therefore replacing the **exact compressed generator** by its complete first-order Taylor generator does not spoil an independently justified $h^{2/3}$ transition law. This comparison does not determine that law's coefficient. It retains every matrix entry in the relevant degenerate cluster; an unproved scalar-band reduction would discard information needed at the crossing.

The construction is equivariant at every $h$. An exact symmetry selection rule, once established for the physical matrix element in compatible transported frames, therefore passes to its Taylor coefficient. This statement does not prove a new collinear selection rule or identify one particular cubic or Yukawa matrix element with the complete $H_1$ entry.

The subsequent [dressed dynamics theorem](regular-band-dressed-dynamics.md) now supplies a filtered reconstruction into the actual tubular operator domain, with bounded defect $O(h^2)$ and fixed-time propagation error $O(h)$. It proves the defect using the strict complementary gap, the full low-energy spectral equation and the mixed form bound, rather than interpreting the stationary energy-dependent Schur term as a Hamiltonian.

A wavepacket or microlocal reduction of $B_h$ to the proposed matrix transport ODE remains open. It must give error $o(h^{2/3})$ on the crossing interval and include all Berry, shape, cubic, and Yukawa contributions. Removing the artificial tube boundary for the physical passage, and collision/core matching, are separate issues. Consequently the two actual operator comparisons do not yet constitute a transition theorem for full-space BFSS or a positive eigenvalue result.
