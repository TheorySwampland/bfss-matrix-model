# Angular spinor switch

The actual angular Dirichlet square may be compared with the square of any other fixed unit supercharge spinor on the same physical chart. The comparison loses a constant fraction of inverse temperature and an additive term that decays at large normalized radius. It does not differentiate the selected spinor and therefore permits a different constant spinor on each already chosen localization chart.

This gives a physical way to use a favorable frozen fast spinor, such as one selected by the charged oscillator determinant estimate. A spinor selected separately at every configuration is not covered: making the spinor vary inside a chart would produce additional derivative terms. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This deduction uses the existing single-supercharge polar identities and has not undergone independent review.

## Arbitrary real unit spinor

For a real unit vector \(v\in\mathbb R^{16}\), put

\[
Q_v=\sum_{\alpha=1}^{16}v_\alpha Q_\alpha,
\qquad
U_v=\sqrt2\,\omega_i^a\Gamma^i_{\alpha\beta}v_\alpha\psi_\beta^a,
\qquad
A_v=Q_v-cU_vp_r,
\quad c=(2N)^{-1/2}.
\tag{1}
\]

Write \(L_v\) for the quadratic multiplication part of \(Q_v\), and set \(P_v(y)=A_v(y)^2\), with \(r=\sqrt{2N}\,y\). These are operators on the original physical singlet space.

Every algebraic identity needed in [polar supercharge form](polar-supercharge-form.md) holds for this arbitrary fixed \(v\). In particular,

\[
Q_v^2=H_0,
\qquad U_v^2=1,
\qquad \{U_v,A_v\}=\{U_v,L_v\}=0,
\qquad L_v^2=V.
\tag{2}
\]

For the kinetic Clifford identity, the symmetric part of \(v^{\mathsf T}\Gamma^i\Gamma^jv\) is \(\delta_{ij}\), while its antisymmetric part is zero. In the potential square the possible spinor four-form again contracts with the Jacobi-zero full antisymmetrization of the color commutators. The first identity in (2) is the original mixed-supercharge algebra after imposing the full Gauss constraint. Thus the numerical bounds do not require \(v\) to be one of the original sixteen coordinate spinors.

The complete angular Hamiltonian

\[
B_N(y)=K_{\rm ang}(y)+V(y)+F(y)
\tag{3}
\]

is independent of \(v\). The exact polar formula gives

\[
\boxed{
B_N=P_v+R_v,
\qquad
R_v=\frac{ic}{r}U_v(A_v-3L_v).
}
\tag{4}
\]

All operators in (4) act at the same fixed radius. No radial derivative occurs in this identity.

## Uniform form comparison

The proof of the single-index curvature bound in [global angular-square pressure](global-angular-square-pressure.md#global-curvature-bound) uses only (2), the second-square identity, and the spinor-independent estimate \(\|F(X)\|\le\sqrt{32N(N^2-1)}\,r\). It therefore gives, for any normalized physical angular core vector,

\[
|\langle R_v\rangle|
\le \frac{C_1}{Ny}\sqrt{\langle P_v\rangle}
+C_2y^{-1/2}+\frac{C_3}{N^2y^2}.
\tag{5}
\]

The constants are uniform in \(v,N,y\). For \(0<\delta<1\), Young's inequality implies

\[
|\langle R_v\rangle|
\le\delta\langle P_v\rangle+\mathcal R_{N,y}(\delta),
\qquad
\mathcal R_{N,y}(\delta)
=C\left[\frac1{\delta N^2y^2}+y^{-1/2}\right].
\tag{6}
\]

The \((N^2y^2)^{-1}\) term in (5) has been absorbed into the first term in (6), using \(\delta<1\). Consequently,

\[
(1-\delta)P_v-\mathcal R_{N,y}(\delta)
\preceq B_N
\preceq(1+\delta)P_v+\mathcal R_{N,y}(\delta).
\tag{7}
\]

For any two real unit spinors \(v,w\), combine the lower bound using \(v\) with the upper bound using \(w\):

\[
\boxed{
P_w(y)\succeq
\frac{1-\delta}{1+\delta}P_v(y)
-\frac{2\mathcal R_{N,y}(\delta)}{1+\delta}.
}
\tag{8}
\]

At \(y\ge1\), a fixed \(\delta\), for example \(\delta=1/3\), gives an additive loss bounded uniformly in rank and decaying to zero as \(y\to\infty\). The coefficient of \(P_v\) is then \(1/2\). There is no loss proportional to \(N^2y\), the fast zero-point energy, or the number of block pairs.

## Physical local realization

Let \(\mathcal U\subset S^{9(N^2-1)-1}\) be a fixed gauge-invariant open chart. Define the Dirichlet forms

\[
p_v^{\mathcal U}[\Psi]=\|A_v\Psi\|^2,
\qquad
\Psi\in C_c^\infty(\mathcal U;\mathscr F_N)^{SU(N)},
\tag{9}
\]

and take their Friedrichs closures. At fixed \(N,y\), the quartic and fermionic multipliers are bounded on the sphere. The second-square estimate controls the scalar angular kinetic form by \(p_v^{\mathcal U}\) plus a finite multiple of the norm. Conversely the first-order expression for \(A_v\) is bounded by that scalar kinetic form plus the norm. Hence all fixed-spinor forms in (9) have the same Dirichlet Sobolev domain. Equivalently, (8) and its reversed-spinor counterpart establish equivalence of the graph norms directly on the common core and therefore on the closures.

The local realizations have compact resolvent. Min-max applied to (8) gives the ordinary physical trace inequality

\[
\boxed{
\operatorname{Tr}_{\mathcal U,\mathrm{phys}}
e^{-\beta P_w^{\mathcal U}(y)}
\le
\exp\!\left[
\frac{2\beta\mathcal R_{N,y}(\delta)}{1+\delta}
\right]
\operatorname{Tr}_{\mathcal U,\mathrm{phys}}
e^{-\beta\frac{1-\delta}{1+\delta}P_v^{\mathcal U}(y)}.
}
\tag{10}
\]

No factorization or enlargement of the physical Hilbert space is used in (10). The full angular kinetic expression, normal and internal interactions, and shared gauge constraint remain in each local operator.

## Use in the tube reduction

The physical tube localization in [single-supercharge tube localization](single-supercharge-tube-localization.md) first bounds a fixed-spinor heat trace by a sum of actual local Dirichlet traces. After that step, (10) permits one fixed favorable spinor \(v_j\) in each term of the sum, with the same uniform additive cost and one common temperature factor. The number of localization charts is unchanged. The spinors need not agree between overlapping charts because no state is differentiated after replacing one trace bound by another.

The inequality does not transfer a frozen coefficient heat estimate to the actual variable coefficient local operator. In particular, a pointwise choice \(v=v(b)\) with a small frozen heat trace cannot be inserted into (10). A single spinor valid for the whole required chart, or a further controlled localization of that chart, is still needed for such an application. Nor does (10) control accumulated temperature losses if a new switch is performed recursively at every cluster node.

The result removes one algebraic restriction from the local heat problem: the globally chosen original supercharge does not force every local fast comparison to use the same spinor direction. The remaining comparison must still retain its actual moving coefficients and common Gauss law.
