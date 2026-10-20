# SU(3) positive reference derivative resolvent

Date: 2026-10-20. Batch: 069. Status: a first spectral-derivative estimate for the actual positive reference on a fixed chart where its strict current has already been constructed. The proof adds a third geometric commutator calculation; it does not infer higher regularity from the earlier Dini estimate. It gives no uniform coverage of all positive child energies and does not yet prove the complete propagated SU(4) return estimate. These deductions await independent review.

The unit [entry](../ENTRY.md) was reread in full. The Hamiltonian, every opening penalty and every finite probe remain the original ones. Only the conjugate operator used to establish this additional estimate is changed.

## Statement

Write

$$
h=H_3+V,\qquad
V=\gamma\sum_b I_b\pi_2^+I_b^*+W_3,\qquad
\rho=\langle X\rangle .
\tag{1}
$$

Here the finite positive SU(2) band, the actual cut embeddings and the prescribed finite smooth probe are those of [inherited penalty comparison](su4-inherited-penalty-comparison.md). No ground projection is included in the opening penalty. The reference form domain is the original physical charge domain

$$
\mathcal V=D((H_3+1)^{1/2})=D((h+1)^{1/2}).
\tag{2}
$$

Use the spaces \(\mathcal D_a=\{u:\rho^a u\in\mathcal V\}\) and \(\mathcal Y_a=(\mathcal D_{-a})^*\). Fix a relatively compact positive interval \(J\) inside one already established atom-free strict-current chart for this exact \(h\). Then, after shrinking to any compact subinterval \(J_0\Subset J\), for every \(0<\epsilon<1/4\),

$$
\boxed{
\sup_{\substack{\lambda\in J_0\\0<|\mu|\le1}}
\left\|(h-\lambda-i\mu)^{-2}\right\|_
{\mathcal Y_{5/2}\to\mathcal D_{-(5/2-\epsilon)}}<\infty .
}
\tag{3}
$$

The two selected boundary values in (3) exist in the displayed norm and are locally Hölder continuous, with a possibly smaller positive Hölder exponent. Equivalently, the weighted resolvent is differentiable once in the real energy on this chart, with derivative \((h-z)^{-2}\).

The fixed-chart hypothesis is essential. Equation (3) does not remove another atom of \(h\), identify all positive strict charts, or supply a constant uniform as \(\lambda\downarrow0\).

## Third geometric charge derivative

Let \(\Phi_s=\Phi_s^{(3)}\) be the actual recursive map and \(U_s\) its half-density pullback. The family is not assigned a group law. Its logarithmic derivative

$$
K_s=U_s'U_s^{-1}=\mathcal L_{v_s},
\qquad
\mathcal L_v=v\cdot\partial+\tfrac12\operatorname{div}v
\tag{4}
$$

is the Lie derivative of the real vector field

$$
v_s=(D\Phi_s)^{-1}\partial_s\Phi_s .
\tag{5}
$$

Put \(v=v_0\), \(w=\partial_sv_s|_0\), \(z_2=\partial_s^2v_s|_0\), and \(G=-i\mathcal L_v\). Thus \(w=\Phi_0''-Dv\,v\), the acceleration defect already treated in [balanced flow regularity](su4-balanced-flow-regularity.md). If \(a_j=\partial_s^j\Phi_s|_0\), the next defect is explicitly

$$
z_2=a_3-Da_2\,v-2Dv\,a_2+2(Dv)^2v .
\tag{6}
$$

For \(Q_s=U_sQU_s^{-1}\), ordinary differentiation gives

$$
Q_0'''=
\operatorname{ad}_{\mathcal L_v}^{\,3}Q
+2[\mathcal L_w,[\mathcal L_v,Q]]
+[\mathcal L_v,[\mathcal L_w,Q]]
+[\mathcal L_{z_2},Q].
\tag{7}
$$

In particular the correct Jacobi rearrangement is

$$
\operatorname{ad}_{\mathcal L_v}^{\,3}Q
=
Q_0'''-3[\mathcal L_v,[\mathcal L_w,Q]]
+[\,2[\mathcal L_v,\mathcal L_w]-\mathcal L_{z_2},Q\,].
\tag{8}
$$

The previously proved holomorphic charge family bounds \(Q_0'''\) from \(\mathcal V\) to the physical Hilbert space. The other terms in (8) require additional real coefficient estimates.

Those estimates follow from the explicit finite derivative calculus, with the inverse-radius order retained. On a low-potential overlap use the fixed true-normal reference prescription \(D_s\), and write \(\Phi_s=D_s+e_s\) after its physical gauge alignment. The needed upgrade of the overlap estimate is

$$
\begin{split}
|\mathsf E^\ell e_s|&\le C_\ell |s|R^{-1}(|Y|+|Y|^2),\\
|\mathsf E^\ell D^je_s|&\le C_{j,\ell}|s|R^{-1},
\qquad 1\le j\le4,\quad 0\le\ell\le2,
\end{split}
\tag{9}
$$

on the fixed fast support. Here \(\mathsf E=X\cdot\partial_X\); all differences vanish on the complete fine base \(Y=0\). Only this finite rectangle of derivative orders is needed. It is stronger than the truncated displayed estimate in the earlier second-commutator note.

For completeness, the inverse-radius order in (9) is preserved by the actual construction as follows. Each external geometric coefficient and normalized gauge equation has a fixed homogeneous degree. Euler differentiation preserves that degree, while a homogeneous slow cutoff has zero Euler derivative. Euler derivatives of a fixed-width fast cutoff remain on its fixed-width transition. A shifted-child difference is kept in its exact form

$$
f(B+\delta B)-f(B)
=\int_0^1 Df(B+t\delta B)\,\delta B\,dt .
\tag{10}
$$

Its external small factor \(\delta B\) is retained when ordinary or Euler derivatives are taken. Euler differentiation of the child factor is expressed using its own Euler derivative, plus terms containing the same shifted-coordinate difference. The finite child-map Euler derivatives are bounded by the explicit recursive calculus. The normalized implicit alignment equation has a uniformly bounded inverse derivative; differentiating it preserves the same external inverse-radius factors. Products, inverses and the finite partial gauge multipliers therefore preserve (9). This is a finite differentiation of the maps used in [recursive deformation jet](recursive-deformation-jet.md), not an inference from bounded ordinary jets of an arbitrary overlap map.

The elementary closure estimate is useful. If \(v=X+b\), the required mixed derivatives of \(b\) are bounded, and an error field \(e\) satisfies (9), then

$$
\mathsf E^\ell D^j[v,e]=O(R^{-1})
\tag{11}
$$

through the smaller derivative orders. Indeed \(v\cdot\partial=\mathsf E+b\cdot\partial\) and \([\mathsf E,D]=-D\). Two Lie differentiations through final order \(D^2\) use \(\mathsf E^2D^2e,\mathsf ED^3e,D^4e\), all present in (9). Tangency of the reference field to \(Y=0\) preserves the zero base value and hence the first value estimate in (9).

There is also a direct way to apply this calculation to \(w\) and \(z_2\). If \(v_s^{\mathrm{ref}}=(DD_s)^{-1}\partial_sD_s\), then

$$
v_s-v_s^{\mathrm{ref}}
=(D\Phi_s)^{-1}
\bigl(\partial_se_s-De_s\,v_s^{\mathrm{ref}}\bigr).
\tag{12}
$$

The right side is in the same error class: its apparently growing derivative is \(\mathsf E e_s\), not an estimate by \(R|De_s|\). Parameter differentiation of (12) twice proves the required overlap bounds for \(w\), \(z_2\), and their Lie derivatives.

On an exact product plateau, \(w\) and \(z_2\) are exactly the sums of the corresponding child defects; the center dilation and external balanced scaling have zero defect. This is intrinsic under the fixed coordinate reconstruction. At rank two the defects vanish on both exact plateaux and have only compact or fixed-fast coercive transition support. On those transitions the separate bosonic graph and equivariance control their charge commutators. The induction therefore uses the complete child graph, with no bound imposed on an outer spectator.

More explicitly, an overlap charge error has the form

$$
a(X)\partial+c(X),\qquad
|a|\le C/R,\qquad
|c|\le C(|Y|+|Y|^2+R^{-1}).
\tag{13}
$$

Commuting this expression with \(\mathcal L_v\) replaces its derivative coefficient by \(v\cdot\partial a-a\cdot\partial v\) and its zero-order coefficient by \(v\cdot\partial c-\tfrac12a\cdot\partial\operatorname{div}v\). Equations (9)–(12) preserve the bounds in (13). The original weighted kinetic and oscillator estimate bounds these expressions by the complete reference form norm. The finite physical gauge multiplier has the same coefficient bounds; the full Gauss identity is used before making this estimate.

Thus every correction in (8) is bounded \(\mathcal V\to\mathcal H\), including the recursive complete-child term in the double commutator. Together with the two earlier commutators this gives

$$
\boxed{
\operatorname{ad}_{iG}^{\,j}Q_\alpha
\in\mathcal B(\mathcal V,\mathcal H),
\qquad j=1,2,3 .
}
\tag{14}
$$

The actual \(G\) flow preserves \(\mathcal V\), as already established. Core Duhamel identities extend (14) to that flow. The averaged physical charge identity consequently gives

$$
\operatorname{ad}_{iG}^{\,j}H_3
\in\mathcal B(\mathcal V,\mathcal V^*),
\qquad j=1,2,3 .
\tag{15}
$$

## Third commutator of the actual penalty

This step uses the positive opening columns; it would not follow for an arbitrary bounded nonlocal perturbation. In one proper chart write a summand of the opening penalty as

$$
(P u)(y,\xi)=\int K_y(\xi,\xi')u(y,\xi')\,d\xi'.
\tag{16}
$$

The exact density and finite Clifford factors are included in \(K\). The variable \(y\) is the unchanged center, while \(\xi\) includes the child and the fast variable. The kernel is a finite sum of positive-child Schwartz columns and their normalized fast sections, with the original two physical cutoffs.

Let \(v_y(y,\xi)\) be the center component of the geometric field. The coefficient of a center derivative in the first commutator is the kernel

$$
\bigl(v_y(y,\xi)-v_y(y,\xi')\bigr)K_y(\xi,\xi').
\tag{17}
$$

The coefficient of highest center order \(j\) in the \(j\)-th commutator is the corresponding \(j\)-fold product of these velocity differences, times \(K\). Lower coefficients are obtained by finitely many geometric derivatives of the same kernels.

On the common exact proper plateau, \(v_y=y\) on both slots. All positive center differential orders therefore vanish there. The remaining kernel derivatives are bounded on the fiber Hilbert space: the child geometric derivatives act on Schwartz columns, the center dilation and balanced fast scaling preserve the normalized Gaussian scaling, and the exact frame and density derivatives have their fixed homogeneous bounds.

A nonmatching center velocity on the support of (16) occurs in a proper-to-regular or slow activation transition, where the positive child's radius is comparable with \(\langle y\rangle\), in a fixed-fast transition, or in a fixed compact region. The first has arbitrary Schwartz decay from the positive child column; the second has arbitrary Gaussian decay in the scaled fast variable. Both kernel slots are retained when derivatives are transferred. Thus, through commutator order three, every coefficient of positive center differential order has arbitrarily many powers of exterior decay after the finite fiber derivatives and polynomial coordinate factors have been included.

This yields a concrete finite decomposition: a bounded order-zero fiber kernel on the matching plateau, plus kernels of center differential order at most \(j\), whose coefficients and required adjoint derivatives decrease faster than any prescribed inverse power of \(\rho\). The finite \(W_3\) term has the same conclusion without a spectator differential term. Its columns have all fixed spatial and local graph moments by the actual scalar-weight functional calculus in [reference filtered domain](su4-reference-filtered-domain.md); local polynomial ellipticity gives the finitely many geometric derivatives used here. Equivalently, those prescribed smooth spectral images of compact probes are Schwartz.

Two elementary physical estimates specify the graph norm needed for this decomposition:

$$
\|\rho^{-1/2}\nabla u\|\le C\|u\|_{\mathcal V},
\qquad
\|\rho^{-1}\nabla^2u\|\le C(\|hu\|+\|u\|).
\tag{18}
$$

For the first, apply the original charge-form bound to \(\rho^{-1/2}u\), then use \(V_F\ge-C\rho\). For the second write \(H_3=-a\Delta+V_B+V_F\), where \(V_B\ge0\), \(\Delta V_B=O(\rho^2)\) and \(V_F=O(\rho)\). The identity

$$
\|(-a\Delta+V_B)v\|^2
\ge a^2\|\Delta v\|^2+\|V_Bv\|^2-C\|\rho v\|^2
\tag{19}
$$

with \(v=\rho^{-1}u\), followed by the first estimate in (18), proves the second. The bounded penalty makes the \(H_3\) and \(h\) operator graph norms equivalent.

For a second-order decaying kernel integrate one center derivative into each slot and use the first bound of (18). For a third-order term place two derivatives in one slot and one in the other, and use both bounds. The arbitrarily fast coefficient tails pay the coordinate changes and both weights. Hence

$$
\begin{split}
\operatorname{ad}_{iG}^{\,j}V
&\in\mathcal B(\mathcal V,\mathcal V^*),
&&j=1,2,\\
\big|\langle u,\operatorname{ad}_{iG}^{\,3}V\,v\rangle\big|
&\le C\|u\|_{D(h)}\|v\|_{D(h)} .
\end{split}
\tag{20}
$$

The last assertion is a weak operator-graph estimate. It is not asserted to be bounded on \(\mathcal H\), and no global \(h\)-operator-domain invariance under the geometric flow is inferred from it.

## Bounded spectral regularity

Equations (15) and (20) imply the specific bounded regularity needed below:

$$
(h-i)^{-1}\in C^3(G).
\tag{21}
$$

Here is the placement argument for the weaker third estimate in (20). The first and second differentiated resolvents are computed in the form scale. In the third identity all terms containing only first or second Hamiltonian commutators are bounded products of

$$
R:\mathcal V^*\to\mathcal V,
\qquad
h^{(j)}:\mathcal V\to\mathcal V^*,
\quad j=1,2.
\tag{22}
$$

The only new term is \(R h^{(3)}R\). Its original-Hamiltonian part is bounded in the same form scale. In its penalty part both endpoint resolvents map \(\mathcal H\) into \(D(h)\), so the last bound in (20) applies. Thus the complete third weak commutator of the bounded resolvent is bounded on \(\mathcal H\).

These identities can be justified on the physical smooth rapidly decreasing core before using the bounded weak-commutator criterion. For the actual kernels, a nonreal resolvent preserves that core: the iterated scalar-radius resolvent identities give every fixed spatial moment, and local elliptic bootstrapping applies because the penalty kernels and their finite coordinate derivatives have polynomial bounds and preserve the corresponding local Sobolev scales. The core identities extend by the bounds in (18), (20) and (22). This proves (21) without differentiating a purported invariant \(D(h)\) under the \(G\) flow.

Almost-analytic calculus now gives \(k(h)\in C^3(G)\) for every bounded smooth \(k\) which is constant off a compact interval of the nonnegative spectrum. The same conclusion holds for compact smooth spectral endpoint factors.

## Smooth strict conjugate

The established chart has a strict estimate for the actual old conjugate

$$
A_{\mathrm{old}}=\overline{F(h)GF(h)}+d,
\qquad
E_J(h)\,i[h,A_{\mathrm{old}}]\,E_J(h)\ge cE_J(h),
\tag{23}
$$

where \(F=1\) on a neighborhood of \(J\). The actual bounded correction \(d\) is norm-continuous under the \(G\) orbit. Indeed its fixed-band approximants from [reference persistent regularity](su4-reference-persistent-regularity.md) satisfy

$$
\|d-d_L\|\le CL^{-\alpha},
\qquad
\|[G,d_L]\|\le C(1+L)^p,
\tag{24}
$$

which gives a positive Hölder modulus by optimizing \(L\).

Choose a real smooth approximate identity \(\varphi_\delta\) and put

$$
d_\delta=\int\varphi_\delta(t)e^{itG}d\,e^{-itG}\,dt,
\qquad A=G+d_\delta .
\tag{25}
$$

Then \(d_\delta=d_\delta^*\), \(d_\delta\in C^\infty(G)\), and \(\|d_\delta-d\|\to0\). The new \(A\) is self-adjoint on \(D(G)\). On \(E_J(h)\), the filtered and unfiltered geometric currents in (23) agree exactly. Furthermore

$$
\|E_J(h)i[h,d_\delta-d]E_J(h)\|
\le2\sup_{\lambda\in J}|\lambda|\,\|d_\delta-d\|.
\tag{26}
$$

Choosing \(\delta\) once therefore preserves a strict lower bound \(c/2\).

Mollification need not preserve the compact \(h\)-spectral support of \(d\). We do not use an unfiltered mixed commutator \([h,d_\delta]\). Instead choose a bounded real smooth \(k\) which equals the identity near \(\overline J\), is constant for large nonnegative energy, and satisfies

$$
k^{-1}(J)\cap[0,\infty)=J.
\tag{27}
$$

Such a function is a smooth monotone clipping on the nonnegative spectrum. By (21), \(k(h)\in C^3(G)\). Since \(d_\delta\in C^\infty(G)\), the ordinary bounded commutator expansion proves

$$
k(h)\in C^3(A).
\tag{28}
$$

All mixed terms here involve the bounded operator \(k(h)\). On the spectral subspace in (27), the strict current of \(k(h)\) with \(A\) equals that in (26). Thus no operator-graph preservation by \(d_\delta\), and no unfiltered third current of the old correction, is required.

For a bounded self-adjoint Hamiltonian, three bounded commutators imply the \(n=2\) hypothesis in Jensen, Mourre and Perry, *Multiple commutator estimates and resolvent smoothness*, Definition 2.1 and Theorem 2.2, pp. 210–211. Their theorem gives

$$
\sup_{\lambda\in J_0,\ \mu\ne0}
\|\langle A\rangle^{-s}(k(h)-\lambda-i\mu)^{-2}
\langle A\rangle^{-s}\|<\infty,
\qquad s>3/2,
\tag{29}
$$

with norm boundary values and local Hölder regularity. The cited theorem and its actual third weak-commutator hypothesis were checked in the [primary paper](https://www.numdam.org/item/AIHPA_1984__41_2_207_0.pdf). A \(C^2\) or Dini hypothesis alone would not justify (29).

## Physical weight

The following deliberately uses three spatial powers for two geometric derivatives. The earlier current-domain proof establishes a two-sided energy-sandwich estimate; it does not give \(G\eta(h)\rho^{-1}\) bounded. That stronger assertion is unnecessary here.

For \(\eta\in C_c^\infty(J)\), the actual scalar functional calculus proves

$$
\eta(h),\ h\eta(h):L_3^2\longrightarrow\mathcal D_3.
\tag{30}
$$

Let \(u=\eta(h)\rho^{-3}f\). Then \(\rho^3u\in\mathcal V\), and the first bound of (18) controls \(\rho^{5/2}\nabla u\). Also

$$
h(\rho^3u)=\rho^3hu+[H_3,\rho^3]u+[V,\rho^3]u
\tag{31}
$$

belongs to \(L^2\), with norm bounded by \(C_\eta\|f\|\). The differential commutator has coefficients \(O(\rho^2)\nabla+O(\rho)\), already controlled by the preceding gradient bound. The penalty term uses its actual scalar commutators, not locality: the finite-column kernel calculus bounds \([V,\rho^3]\rho^{-3}\).

Apply the second estimate of (18) to \(\rho^3u\) and expand the weight derivatives. This yields \(\|\rho^2\nabla^2u\|+\|\rho\nabla u\|\le C_\eta\|f\|\). The coefficients of \(G^2\) have sizes \(O(\rho^2)\), \(O(\rho)\), and \(O(1)\), respectively. Hence

$$
G^2\eta(h)\rho^{-3}\in\mathcal B.
\tag{32}
$$

Because \(d_\delta\) is bounded and belongs to \(C^1(G)\), \(D(A^2)=D(G^2)\) with equivalent graph norms: expand \(A^2=G^2+Gd_\delta+d_\delta G+d_\delta^2\) and use \(Gd_\delta=d_\delta G+[G,d_\delta]\). Consequently

$$
\langle A\rangle^2\eta(h)\rho^{-3}\in\mathcal B.
\tag{33}
$$

Interpolation of the source weighted Hilbert scale and the target \(A\)-graph scale gives

$$
\boxed{
\langle A\rangle^s\eta(h)\rho^{-3s/2}\in\mathcal B,
\qquad 0\le s\le2 .
}
\tag{34}
$$

In particular every physical exponent \(a>9/4\), sufficiently below three, can be used with \(s=2a/3>3/2\) in (29). Adjoining (34), applying (29), and retaining the spectral endpoints gives

$$
\eta(h)(h-z)^{-2}\eta(h):
L_a^2\longrightarrow L_{-a}^2
\quad\text{uniformly},\qquad a>9/4 .
\tag{35}
$$

There is no other preimage of the chart by (27), and \(k(h)=h\) on the support of \(\eta\), so the localized resolvents in this formula are exactly equal. Choose \(\eta=1\) near \(J_0\). The complementary term \((1-\eta(h)^2)(h-z)^{-2}\) is an off-energy smooth spectral multiplier, uniformly bounded \(\mathcal V^*\to\mathcal V\); it needs no positive spatial weight.

Finally insert slightly wider actual \(h\)-spectral factors in (35). The scalar-weight calculus gives \(\eta_1(h):\mathcal Y_a\to L_a^2\) and \(\eta_1(h):L_{-a}^2\to\mathcal D_{-a}\). Taking \(a=5/2-\epsilon>9/4\), and using \(\mathcal Y_{5/2}\subset\mathcal Y_a\), proves (3) and its norm boundary statement.

## Product scope

For the complete product \(h+T_y\), the Fourier identity

$$
[y_j,(h+T_y-z)^{-1}]
=-i(h+T_y-z)^{-1}p_{y,j}(h+T_y-z)^{-1}
\tag{36}
$$

holds with \(p_y=-i\partial_y\) and \(T_y=p_y^2/2\). On a fixed compact \(p_y\) support for which \(\lambda=\operatorname{Re}z-|p_y|^2/2\) stays in \(J_0\), equation (3) controls its first outer-moment commutator between the corresponding inner weights. All finite \(B_3\otimes L^2_y\) source coordinates remain present.

This is a local spectral piece of the proposed complete propagated-return argument. It does not permit a sharp conic cutoff to be commuted through the child resolvent, does not cover shifted child energies outside \(J\), and does not by itself prove compactness of \(\Gamma Q_{\mathrm d}(h+T_y-z)^{-1}E_{\mathrm{reg}}\) in a total negative-weight source space. The actual extraction, the common-frame cancellation and the remaining spectral pieces must still be assembled in that operator.
