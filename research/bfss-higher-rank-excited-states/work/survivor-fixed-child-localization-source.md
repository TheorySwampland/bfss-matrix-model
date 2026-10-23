# Survivor fixed child localization source

Date: 2026-10-23. Batch: 088. The [entry](../ENTRY.md) was read in full. The new [analytic child dependence](nonlinear-affine-analytic-child.md) gives factorial bounds for exact nonlinear band derivatives in each fixed normal Schwartz seminorm. This note identifies a separate obstruction that survives an arbitrarily accurate fast construction: a fixed compact child cutoff has a strictly nonzero source on every nonzero exact child eigenvector.

For the actual physical reconstruction, that source approaches its original SU(2) norm as the binary separation tends to infinity. Thus a fixed bounded-child localization of such a coefficient cannot have an exponentially small absolute source merely by improving the fast graph. The conclusion concerns this preparation and this absolute-norm comparison. It is not a proof of physical escape, a lower bound on a full transition amplitude, or an absence theorem for BFSS eigenvalues.

## Exact child cutoff

Let $H_2$ be the specified physical SU(2) Hamiltonian, represented in the ambient Cartesian child variable $B\in\mathbb R^{27}$ with its full finite Clifford module. Let

$$
H_2\psi=E\psi,\qquad \|\psi\|=1,
\tag{1}
$$

be any nonzero exact eigenvector. The supplied SU(2) point-spectrum result provides states to which this argument applies, but no eigenvalue, eigenfunction or decay rate is computed here. The argument also applies at zero energy whenever such a vector is used.

Choose a fixed real gauge-invariant cutoff $\chi\in C_c^\infty(\mathbb R^{27})$ with $0\le\chi\le1$, equal to one on a nonempty open set. A radial cutoff in $|B|$ also preserves the ordinary rotation type. Since every potential and Clifford multiplier commutes with scalar multiplication,

$$
[H_2,\chi]\psi
=-(\nabla_B\chi)\cdot\nabla_B\psi
-\frac12(\Delta_B\chi)\psi.
\tag{2}
$$

Local elliptic regularity makes (2) square integrable. Its norm is strictly positive:

$$
\boxed{\delta_{\psi,\chi}:=\|[H_2,\chi]\psi\|>0.}
\tag{3}
$$

Indeed, if (2) vanished, then $\chi\psi$ would be a compactly supported eigenvector with eigenvalue $E$. The ambient BFSS operator has scalar uniformly elliptic principal part $-\Delta_B/2$ and analytic polynomial matrix coefficients. Analytic elliptic regularity followed by vanishing outside the compact support excludes such a nonzero vector, as in the accepted [compact-core domain argument](compact-clifford-core-frame.md#domain-and-spectral-scope). On the other hand $\chi\psi\ne0$: otherwise the original eigenvector would vanish on the open plateau of $\chi$ and the same continuation argument would give $\psi=0$.

This reasoning takes place before passage to a singular gauge quotient. Gauge equivariance lets the physical eigenvalue equation be tested against arbitrary ambient test vectors by group averaging. Flat directions or degeneracies of the quartic potential do not change the local elliptic principal part. No assumption about simple eigenvalues, nonzero individual spinor components, or positivity of the matrix potential is made.

If $\mathcal E$ is any fixed finite-dimensional subspace of the same eigenspace, the map $[H_2,\chi]|_{\mathcal E}$ is injective. Compactness of its unit sphere therefore gives

$$
\|[H_2,\chi]\psi\|\ge\delta_{\mathcal E,\chi}\|\psi\|,
\qquad \psi\in\mathcal E,
\qquad \delta_{\mathcal E,\chi}>0.
\tag{4}
$$

Only a fixed finite-dimensional space is asserted here. The constant need not be uniform over different eigenvalues or an unbounded family of multiplets. Equation (4) survives tensoring with a spectator Hilbert space, so entanglement within that fixed child eigenspace cannot cancel this source norm.

## Physical binary realization

Choose $K$ large enough to contain the support of $\chi$, its derivative collar, and a slightly larger auxiliary cutoff $\rho$ with $\rho=1$ on a neighborhood of $\operatorname{supp}\chi$. The value of $K$ is fixed as the center separation grows. Let $g_R(C)$ be normalized and supported in $R<|C|<2R$, on the angular patch used for the physical chart, with bounded reference center and scaled orbital graphs. A rescaled smooth compact center packet gives such a family. Tensor the child state with a fixed unit center-neutral Clifford vector.

Let $\mathcal J_{0,R}=\mathcal U I_c$ denote the exact nonlinear band with normal cutoff, true Kato normal identification, exact half-density and gauge reconstruction from the [second physical graph](survivor-physical-second-graph.md). Its companion differential correction is $\mathcal J_{2,R}$. All expressions below use $\rho\psi$ before reconstruction, so they are defined on the open bounded-child base. The auxiliary cutoff has no derivative on the support of (2).

The scalar function $\chi(B)$ defines a physical gauge-invariant multiplier on that binary chart. The exact inverse metric and the weighted band derivative bounds imply

$$
\left\|
[H_3,\chi]\mathcal J_{0,R}(\rho\psi\otimes g_R)
-\mathcal J_{0,R}([H_2,\chi]\psi\otimes g_R)
\right\|
\le\frac{C_{\psi,\chi}}{R}.
\tag{5}
$$

To see the terms in (5), commute the full flattened kinetic expression through $\chi(B)$. Its reference child block gives (2), plus the first child derivative of the band column, which is $O(R^{-1})$. The $bz$ inverse-metric coefficient contributes $R^{-1}z\partial_z$ on the column; its divergence has the same order. The $bb-I$ and $bo$ coefficients are smaller on the fixed normal moments and center/orbit graphs. The density multiplier and all potentials commute with $\chi$. The full Clifford/frame action is included in the column estimate; this argument does not replace a general orbital covector by bounded spin.

Only local derivatives of the fixed eigenvector on the compact collar enter $C_{\psi,\chi}$. No global child moment or exponential decay estimate is needed. Since $\mathcal J_{0,R}$ is a fiber isometry,

$$
\left\|
\mathcal J_{0,R}([H_2,\chi]\psi\otimes g_R)
\right\|=\delta_{\psi,\chi}.
\tag{6}
$$

The second graph differs by $O(R^{-2})$ on the required finite local coefficient graph. Commuting its localized correction through $\chi$ retains that order, using its proved base and normal weighted derivatives. Equations (5)–(6) therefore give

$$
\boxed{
\|[H_3,\chi]\mathcal J_{2,R}(\rho\psi\otimes g_R)\|
\ge\delta_{\psi,\chi}-\frac{C_{\psi,\chi}}R
\ge\frac12\delta_{\psi,\chi}
}
\tag{7}
$$

for sufficiently large $R$. In particular this is an actual physical cutoff source, including the original metric and gauge reconstruction, and not just a source in the affine normal model.

## Absolute comparison budget

For a coefficient family with child factor $e^{-iEt}\psi$ and normalized center factors satisfying the preceding graph assumptions at each time, the fixed cutoff has $\dot\chi=0$. Its contribution to the absolute source integral over a sufficiently late interval is at least

$$
\int_0^T
\|[H_3,\chi]\mathcal J_{2,R(t)}
(\rho e^{-iEt}\psi\otimes g_{R(t)})\|\,dt
\ge\frac12\delta_{\psi,\chi}T.
\tag{8}
$$

This statement does not assume that the chosen coefficient family is a full BFSS solution or prove that it remains inside the center annulus. It isolates the localization term that its proposed Duhamel comparison would have to control. Fast complementary corrections of order $R^{-2}$, or a future exponentially small internal fast residual, cannot make the term in (8) small for this fixed child cutoff and fixed child eigenstate.

A time-dependent child cutoff introduces the additional term $-i\dot\chi\Psi$. Its interference with the kinetic commutator is a different problem, not covered by the fixed-cutoff lower bound. Likewise an oscillatory estimate may control a propagated integral even when its integral of norms is large. Neither possibility is ruled out here.

The elementary obstruction suggests a precise alternative. For a growing radial child cutoff $\chi_K(B)=\chi_*(B/K)$,

$$
\|[H_2,\chi_K]\psi\|
\le C\left(
K^{-1}\|\mathbf1_{\mathcal A_K}\nabla_B\psi\|
+K^{-2}\|\mathbf1_{\mathcal A_K}\psi\|
\right),
\tag{9}
$$

where $\mathcal A_K$ is its derivative collar. A long-time reconstruction with $K=K(R)$ therefore needs quantitative child collar bounds together with a physical graph theorem whose constants remain controlled as $K$ grows. The existing bounded-child estimates allow dependence on $K$ and do not supply that joint limit. No rate for (9) is inferred from square integrability alone.

## What the analytic jet does not control

The companion analytic-band result proves, for each fixed normal seminorm $q$,

$$
\|\partial_B^jP_m\|_q
\le C_{K,q}\,j!(c_Km)^{-j}.
\tag{10}
$$

It does not bound $C_{K,q}$ when $q$ increases with a physical graph recursion. Such a recursion also differentiates the coefficient functions and the localization multipliers. A compactly supported nonzero cutoff cannot be real analytic on the whole connected child space; the factorial estimate (10) cannot simply be assigned to it.

Moreover unrestricted coefficient momenta are not controlled by the band gap. For a fixed smooth physical coefficient $\phi$ supported in a child annulus, multiplication by $e^{ip|B|^2}$ preserves gauge equivariance and its norm, but its $j$th child derivative has size proportional to $p^j$. Even a uniform form-energy bound does not control the higher graphs: adding such a component with amplitude $p^{-1}$ to a fixed compact coefficient keeps the first derivative bounded while its $j$th derivative grows like $p^{j-1}$ for $j\ge2$. The bounded potentials on this compact support do not change that conclusion. A physical all-orders estimate must therefore specify a momentum or analytic-vector class and propagate it; it cannot be an unrestricted coefficient-$L^2$ assertion.

Finally, suppose a future complete source estimate did yield $Ce^{-cm_n}$ on an odd-crossing window. The accepted window has length comparable to $\gamma_n^{-1}$ with $\gamma_n\asymp e^{-\pi n}$ and $m_n\asymp n$. Its absolute Duhamel bound would contain

$$
Ce^{\pi n-cm_n}.
\tag{11}
$$

Thus even an exponential estimate requires its rate to be compared with the actual crossing width; a statement with an unspecified positive exponent is insufficient. Neither the joint normal-order constant, the propagated coefficient class, nor a vanishing child collar source at that rate has been established. Equations (3) and (7) identify a specific nonvanishing localization source for the fixed-eigenstate preparation, while (10) supplies a genuine analytic ingredient for a future broader construction. The main higher-rank assertion remains unresolved, and the new deductions await independent review.
