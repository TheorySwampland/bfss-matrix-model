# SU(5) refinement flow compatibility

Date: 2026-10-20. Batch: 057. Status: the actual fixed-map balanced field has a complete graph-preserving flow and resolvent \(C^2\) regularity at every fixed finite rank. Its cut Gaussian embedding has a bounded generator defect on the complete channel form graph, including the rank-five \(4+1\) collar with the already blended SU(4) child. The new steps are an Euler-derivative extension, an exact acceleration gauge identity on the ungauged graph, and the resulting embedding comparison. No positive-current estimate at rank five is asserted. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full; the forum is closed and there is no partner unit.

## Existing construction

The simultaneous fixed-map support obligation is already closed by [simultaneous cluster support](simultaneous-cluster-support.md), [same-map SU(4) restriction](su4-block-restriction.md), [recursive deformation jet](recursive-deformation-jet.md), and [fixed-rank balanced deformation induction](fixed-rank-balanced-deformation-induction.md), recorded in [batch 045](../output/batch-045.md). In particular that induction explicitly includes the \(4+1\) slow blend with a noncommuting SU(2) terminal block. The earlier unresolved formulation in [partition refinement overlap](partition-refinement-overlap.md) is historical. The present argument takes those construction results as inputs.

Write the fixed maps as

$$
\Phi_s^{(m)}(X)=e^sX+\delta_{m,s}(X),
\qquad
\|D^j\delta_{m,s}\|_\infty\le C_{m,j}|s|.
\tag{1}
$$

They have the actual common ungauged joint charge domain \(\mathcal Q_m^{\rm ung}\), uniformly bounded holomorphic individual charges on that domain, and the exact noncommuting-base restriction and aligned normal-error estimates of the induction note. The ranks two, three and four are the original fixed maps. No map or cutoff at those ranks is changed here.

For \(m\ge5\), the existing actual ambient formula is

$$
\Phi_s^{(m)}
=w_0e^sX+\sum_{\mathcal P}w_{\mathcal P}D_{\mathcal P,s}(X),
\qquad
w_0+\sum_{\mathcal P}w_{\mathcal P}=1.
\tag{2}
$$

For a partition \(\mathcal P\), in its scalar-normal trivialization,

$$
D_{\mathcal P,s}:(C,(B_a)_a,y)
\longmapsto(e^sC,(\Phi_s^{(n_a)}B_a)_a,e^{-s/2}y).
\tag{3}
$$

Reconstruction uses the true-normal isometry \(T_b:N_C\to N_b\), so the ambient fast component is \(e^{-s/2}T_{b_s}T_b^*Y\). The normal connection and the exact density remain part of the differential operator.

Write \(\mathcal U_m(X)\) for the nonnegative scalar quartic potential and \(\mathcal Y_m(X)\) for the matrix-valued fermionic Yukawa potential, so \(H_m=T+\mathcal U_m+\mathcal Y_m\) and \(\|\mathcal Y_m(X)\|\le C_m|X|\). The symbols \(V_m\) and \(V_F\) below denote vector fields only.

Outside the compact radial transition, the fixed weights can be written in the already constructed form

$$
w_{\mathcal P}
=\frac{\eta_{\mathcal P}^2\beta_{\mathcal P}^2}
{\sum_{\mathcal R}\eta_{\mathcal R}^2\beta_{\mathcal R}^2+
h(\mathcal U_m/|X|^2)^2},
\qquad
w_\infty
=\frac{h(\mathcal U_m/|X|^2)^2}
{\sum_{\mathcal R}\eta_{\mathcal R}^2\beta_{\mathcal R}^2+
h(\mathcal U_m/|X|^2)^2}.
\tag{4}
$$

Here \(\eta_{\mathcal P}\) is homogeneous of degree zero, \(\beta_{\mathcal P}\) has a fixed fast width, and \(h=0\) below the chosen low-potential threshold and \(h=1\) above its larger threshold. All supports have the frozen padded margins of the construction. Only slow shape weights vary on a sufficiently small low-potential overlap.

## Result

Define

$$
V_m=\partial_s\Phi_s^{(m)}|_{s=0}=X+b_m,
\qquad
G_m=-i\left(V_m\cdot\nabla+\frac12\operatorname{div}V_m\right).
\tag{5}
$$

For every fixed \(m\), the actual real flow of \(V_m\) is complete. Its half-density pullback has self-adjoint generator \(G_m\), with compact smooth core. It preserves the full ungauged joint charge graph and each invariant physical subspace. Moreover,

$$
\boxed{
i[G_m,Q_{m,\alpha}],\quad
i[G_m,i[G_m,Q_{m,\alpha}]]
\in\mathcal B(\mathcal Q_m^{\rm ung},\mathscr H_m^{\rm ung}),
\qquad H_m\in C^2(G_m).
}
\tag{6}
$$

The last assertion is resolvent \(C^2\) regularity; the unfiltered Hamiltonian commutator is a form map, not a bounded Hilbert-space operator. Constants depend on the fixed rank and fixed construction margins.

For a proper physical channel \(\mathcal P=(n_1,\ldots,n_k)\), put

$$
K_{\mathcal P}=\sum_aH_{n_a}+T_C,\qquad
g_{\mathcal P}=\sum_aG_{n_a}+a_C,\qquad
\mathcal V_{\mathcal P}=D((K_{\mathcal P}+1)^{1/2}).
\tag{7}
$$

Here \(a_C\) is ordinary dilation in all \(9(k-1)\) mass-normalized center coordinates. Let \(I_{\mathcal P}\) be the actual normalized cut Gaussian embedding with its original physical output cutoff, exact density and equivariant reconstruction. Then

$$
\boxed{
\mathcal B_{\mathcal P}:=
G_mI_{\mathcal P}-I_{\mathcal P}g_{\mathcal P}
\in\mathcal B(\mathcal V_{\mathcal P},\mathscr H_m).
}
\tag{8}
$$

No child position, angular momentum, occupation, energy, or spectator coordinate is truncated in (8). For \(f\in C_c^\infty(\mathbb R)\), it follows that

$$
\boxed{
G_mI_{\mathcal P}f(K_{\mathcal P})
-I_{\mathcal P}f(K_{\mathcal P})g_{\mathcal P}
\in\mathcal B(\mathscr H_{\mathcal P},\mathscr H_m),
\quad
I_{\mathcal P}f(K_{\mathcal P})D(g_{\mathcal P})
\subset D(G_m).
}
\tag{9}
$$

The energy factor in (9) stays in its written slot.

## Euler derivative

Let \(\mathsf E=X\cdot\nabla\). The same fixed construction satisfies

$$
\|\mathsf E^kD^j\delta_{m,s}\|_\infty
\le C_{m,j,k}|s|
\tag{10}
$$

for every fixed finite pair of orders used in the proof. It is enough to carry two Euler derivatives and finitely many ordinary derivatives through order four, allowing the finite higher ordinary orders required by the shifted-child identity. No uniform bound as derivative order or rank increases is needed.

This is an extension of the coefficient calculation in [SU(4) balanced flow regularity](su4-balanced-flow-regularity.md), not an inference from (1). Every source block coordinate is homogeneous. Thus
\(\mathsf E_X(\delta_{r,s}(B(X)))=(\mathsf E_B\delta_{r,s})(B(X))\), and a large parent radius never multiplies an arbitrary derivative of a much smaller child. The scalar-normal projectors, inverse external Gram and polar isometries have fixed homogeneous degrees. Euler differentiation preserves their inverse-radius orders.

The shape cutoffs in (4) have zero Euler derivative. The Euler derivative of a fixed-fast-width cutoff is bounded on its fixed transition. For \(t=\mathcal U_m/|X|^2\), one has \(\mathsf Et=2t\); derivatives of \(h(t)\) therefore stay bounded on its transition. The finite ordinary mixed derivatives follow from the quartic polynomial and the same transition bounds used in the old construction. The radial transition is compact.

For the whole-map alignment equation, divide by the external radius squared before differentiating. Its gauge-variable derivative has a uniformly bounded inverse. Euler differentiation then gives the same finite implicit recursion as ordinary differentiation, with homogeneous coefficients and lower-rank expressions already covered by (10). The ambient blend identity in the recursive-jet note also preserves this class: the linear gauge terms cancel and its quadratic gauge remainder retains two inverse-radius factors before multiplication by the \(O(R)\) reference map.

Consequently, on every padded fine low-potential collar, write the aligned family as

$$
\widehat\Phi_s=D_s+e_s.
$$

With \(R\) its external radius and \(Y\) its true normal coordinate,

$$
\begin{aligned}
e_s(b,0)&=0,&
|e_s|&\le C|s|(|Y|+|Y|^2)/R,\\
|D^je_s|+|\mathsf ED^je_s|
&\le C_j|s|/R\quad(1\le j\le2),&
|D^3e_s|&\le C|s|/R.
\end{aligned}
\tag{11}
$$

The alignment parameter has the corresponding Euler and ordinary estimates. These assertions hold for the already blended SU(4) child and for the new whole ambient blend, using their frozen support margins.

## Acceleration identity

For an arbitrary map family \(F_s\), with \(F_0=I\), define its acceleration defect by

$$
V_F=\dot F_0,\qquad
W_F=\ddot F_0-DV_F\,V_F.
\tag{12}
$$

It measures the failure of the map family to be the true flow to second order. It is intrinsic under a fixed coordinate change. On an exact direct product (3),

$$
W_D=(0,(W_{n_a})_a,0)
\tag{13}
$$

in its actual scalar-normal coordinates. The nonlinear reconstruction contributes equally to the two terms of (12), so it cancels.

For the aligned error in (11), put \(v=\dot e_0\), \(h_2=\ddot e_0\). The exact difference is

$$
W_{\widehat\Phi}-W_D
=h_2-DV_D\,v-Dv\,V_D-Dv\,v.
\tag{14}
$$

Write \(V_D=X+b_D\), with bounded finite jets of \(b_D\). The apparently large term in (14) is controlled by

$$
D^j(Dv\,V_D)
=\mathsf ED^jv+b_D\cdot\nabla D^jv
+\text{products of bounded jets of }V_D
\text{ and inverse-radius jets of }v.
\tag{15}
$$

Thus (11) bounds the first two derivatives of (14) by \(C/R\). The vector field \(V_D\) is tangent to the fine base, and the common map restriction holds there for all \(s\). Hence (14) vanishes on that base. Integration along a fixed normal segment gives

$$
|W_{\widehat\Phi}-W_D|\le C|Y|/R,
\qquad
|D^j(W_{\widehat\Phi}-W_D)|\le C/R,\quad j=1,2.
\tag{16}
$$

The nonzero \(O(1/R)\) normal first-jet defect does not generate a nonzero base acceleration.

For clarity, the exact extra term caused by a source-weighted ambient blend \(F_s=\sum_\nu w_\nu F_{\nu,s}\) is also explicit:

$$
\begin{aligned}
W_F-\sum_\nu w_\nu W_\nu
={}&\frac12\sum_{\nu,\mu}w_\nu w_\mu
(DV_\nu-DV_\mu)(V_\nu-V_\mu)\\
&-\sum_\nu(V_\nu-V_F)\,dw_\nu(V_F).
\end{aligned}
\tag{17}
$$

It follows by differentiating \(V_F=\sum_\nu w_\nu V_\nu\) once in space. Both terms vanish when the active fields have a common value. In particular derivatives of a slow weight cannot by themselves create a residual base term in the \(4+1\) slow blend.

## Ungauged acceleration shear

The new rank-\(m\) map is an unaligned ambient blend, so physical finite-fermion comparison alone would not close the child induction. The following exact identity supplies the missing ungauged statement.

Absorb the conventional factor of \(i\) into a Lie-algebra parameter and write locally

$$
F_s(X)=\operatorname{Ad}_{\exp K_s(X)}\widehat F_s(X),
\qquad K_0=0.
$$

Both families are equivariant and equal the identity at \(s=0\). Put \(k=\dot K_0\), \(\ell=\ddot K_0\), and write \(L_\xi X=[\xi,X]\). Direct differentiation gives

$$
\boxed{
W_F-W_{\widehat F}=L_\xi X,
\qquad
\xi=\ell-Dk\,V_{\widehat F}.
}
\tag{18}
$$

Indeed \(V_F=V_{\widehat F}+L_kX\). Equivariance gives
\(DV_{\widehat F}(L_kX)=L_kV_{\widehat F}\) and
\(Dk(L_kX)=[k,k]=0\). These identities cancel both quadratic gauge terms in the two terms of (12).

Let \(P(X)\) be the real-source projection to the fine off-block color algebra. The canonical whole-map alignment uses \(K_s=P K_s\). This projection is homogeneous of degree zero, with \(DP=O(R^{-1})\). Euler bounds give

$$
|\xi|\le C|Y|/R,\qquad |D\xi|\le C/R.
\tag{19}
$$

There is an additional residual-block gain. Since \(V_{\widehat F}=X+b_{\widehat F}\) and \(DP[X]=0\),

$$
(1-P)\xi
=-DP[V_{\widehat F}]\,k
=-DP[b_{\widehat F}]\,k
=O(|Y|/R^2).
\tag{20}
$$

Differentiating this identity and subtracting the derivative of \(P\) shows

$$
|(D\xi)_{\mathfrak m}|\le C/R,\qquad
|(D\xi)_{\mathfrak h}|\le C/R^2.
\tag{21}
$$

Here \(\mathfrak m\) and \(\mathfrak h\) are the fine off-block and residual block algebras at the source point. Their actual orbital generators are retained.

For a real equivariant gauge field, the associated vertical coordinate vector field has zero divergence. Add the finite fermion generator to write its infinitesimal action as \(\xi^AG_A^{\rm tot}\). Gauge covariance of the charge gives

$$
[Q_\alpha,\xi^AG_A^{\rm tot}]
=\Theta_\alpha(d\xi)^AG_A^{\rm tot}.
\tag{22}
$$

The already established local ungauged graph controls

$$
\|R^{-1}G_{\mathfrak m}u\|
+\|R^{-2}G_{\mathfrak h}u\|
\le C\|u\|_{\mathcal V_{\rm ref}}.
\tag{23}
$$

Equations (21)–(23) bound the full gauge part. Removing the added finite fermion multiplier contributes terms bounded by

$$
C\left(
\|R^{-1}\nabla u\|
+\|R^{-1}\mathcal F(X)u\|
+\|u\|
\right),
\tag{24}
$$

where \(\mathcal F(X)\) is the quadratic curvature tuple. The joint charge IMS identity and the Yukawa multiplier bound \(\|\mathcal Y_m(X)\|\le C_m|X|\) give these weighted Cartesian bounds on the same graph. This multiplier is distinct from the velocity field \(V_F=\dot F_0\). Thus

$$
i[G_{L_\xi X},Q_\alpha]
\in\mathcal B(\mathcal V_{\rm ref},\mathscr H_{\rm ref})
\tag{25}
$$

before any Gauss-law restriction. This is the required spectator-uniform estimate. It does not replace a child or coset orbital generator by finite spin.

## Charge induction and true flow

The half-density pullback \(U_s\) of any family \(F_s\) satisfies on the compact core

$$
\dot U_0=iG_{V_F},\qquad
\ddot U_0=(iG_{V_F})^2+iG_{W_F}.
$$

For \(Q_\alpha(s)=U_sQ_\alpha U_s^{-1}\),

$$
\dot Q_\alpha(0)=i[G_m,Q_\alpha],\qquad
\ddot Q_\alpha(0)
=i[G_m,i[G_m,Q_\alpha]]+i[G_{W_m},Q_\alpha].
\tag{26}
$$

The existing holomorphic charge theorem bounds both parameter derivatives. It remains to bound the last term.

At rank two, \(W_2\) vanishes on the exact balanced and ordinary-dilation plateaux; its remaining support is compact or coercive. This is the explicit rank-two acceleration calculation in the flow note. Bounded finite coefficients and equivariance control its charge commutator on the separate local bosonic graph, with the joint ungauged charge identity supplying that graph after localization.

Assume the acceleration commutator bound for every proper child. Equation (13) keeps those complete child commutators on the direct product graph. The associated external coefficients have bounded child corrections and inverse external radii, so the fixed-rank local normal-form estimate controls them. In particular,

$$
\|R^{-1}\nabla u\|+\|Yu\|+\|Y^2u\|
\le CR^{-1/2}\|u\|_{\mathcal V_{\rm ref}}
\tag{27}
$$

on a fixed-width annulus. The normal acceleration error (16) has derivative and density coefficients \(O(R^{-1})\); its quadratic charge-potential coefficient is \(O(|Y|)\). Equation (27) bounds that error, with exterior norm \(O(R^{-1/2})\). Equation (25) handles the unaligned gauge part on the complete ungauged graph.

Globally \(W_m\) and its first two derivatives are bounded: use
\(W_m=\ddot\delta_{m,0}-b_m-\mathsf Eb_m-Db_m\,b_m\) and (10). On compact and coercive pieces, the separate bosonic graph and equivariance give the remaining acceleration estimate. The same fixed charge partition used for the global common form combines these bounds. This proves the needed acceleration commutator by induction, uniformly over spectators, and (26) proves the two charge bounds in (6).

Since \(V_m=X+b_m\), with \(b_m,D b_m\) bounded, its real flow exists for every finite positive or negative time. The half-density pullback is a strongly continuous unitary group, and compact smooth functions form a core by ordinary flow regularization and compact cutoff approximation. Charge differentiation along this true flow and the first bound in (6) give, by Gronwall,

$$
\|e^{itG_m}u\|_{\mathcal Q_m^{\rm ung}}
\le C_T\|u\|_{\mathcal Q_m^{\rm ung}},
\qquad |t|\le T.
\tag{28}
$$

The second charge bound gives the second form derivative through the averaged charge identity. The form resolvent identity then yields \(H_m\in C^2(G_m)\). This is the actual flow of (5); no group law is assigned to the original analytic map family.

The exact old block restriction has a direct flow consequence. On any time interval during which a trajectory remains in its padded block test collar, uniqueness for the ODE gives
\[
\varphi_t^{(m)}\!\left(C+\bigoplus_aB_a\right)
=e^tC+\bigoplus_a\varphi_t^{(n_a)}(B_a).
\]
No assertion that every such collar is invariant for all time is needed.

## Gaussian generator defect

The [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md) supplies an uncut normalized section \(\omega_b(Y)\) with

$$
\omega_{\lambda b}(Y)
=\lambda^{d_f/4}\omega_b(\sqrt\lambda\,Y),
\qquad
\left(\mathsf E_b-\frac12\mathsf E_Y-\frac{d_f}{4}\right)
\omega_b=0,
\qquad
\|\partial_b\omega_b\|_{\rm fiber}\le C/R.
\tag{29}
$$

Here \(d_f=8(m^2-\sum_an_a^2)\). The scalar-normal identification and positive-overlap fermion phase are homogeneous. In density-flattened product coordinates the direct generator is

$$
G_{\rm prod}
=g_{\mathcal P}
+\frac i2\left(Y\cdot\nabla_Y+\frac{d_f}{2}\right).
\tag{30}
$$

The density contribution has been removed by its exact square-root conjugation; it has not been discarded. Let \(J_{\mathcal P}f=\omega_bf\). Equations (29)–(30) give the exact identity

$$
(G_{\rm prod}J_{\mathcal P}-J_{\mathcal P}g_{\mathcal P})f
=-i\left(\sum_ab_{n_a}(B_a)\cdot\partial_{B_a}\omega_b\right)f.
\tag{31}
$$

The right side is \(O(R^{-1})\) as a multiplication map. Common Euler differentiation cancels before any estimate is taken. A large external center never multiplies a derivative at an unresolved small child scale.

The normalized fixed interior fast cutoff changes (31) by \(O_M(R^{-M})\) for any prescribed \(M\), using the Gaussian tail on its fixed nonzero fast-distance transition. The physical output cutoff contributes the exact multiplier \(-i(V_{\rm prod}\chi)J_{\mathcal P}\). On a homogeneous shape cutoff its Euler derivative vanishes, while the bounded correction \(V_{\rm prod}-X\) gives a bounded derivative. Fast and potential transitions are coercive; the inner radial transition is compact.

The real embedding bounds follow from [fixed-rank vacuum geometry](fixed-rank-vacuum-geometry.md) and the local form construction:

$$
I_{\mathcal P}:\mathcal V_{\mathcal P}\longrightarrow\mathcal Q_m.
\tag{32}
$$

On a low-potential overlap use its selected finest reference. Both the global map and the direct coarse product have the same final-child restriction and the old all-rank aligned invariant. Their infinitesimal difference, after physical gauge alignment, therefore satisfies

$$
|V_m-V_{\rm prod}|\le C(|Y_{\rm fine}|+|Y_{\rm fine}|^2)/R,
\qquad
|D(V_m-V_{\rm prod})|\le C/R.
\tag{33}
$$

This is the fixed finest fast coordinate, not only the outer coarse fast variable. The full physical gauge identity turns the removed vertical generator into a bounded finite-fermion multiplier. Using (27) and (32), the remaining differential and half-density terms obey

$$
\|(G_m-G_{\rm prod})I_{\mathcal P}f\|
\le CR^{-1/2}\|f\|_{\mathcal V_{\mathcal P}}
\tag{34}
$$

on that annulus, apart from the already bounded physical cutoff terms.

On a coercive activation collar the vector-field difference and its derivative are bounded, and the separate bosonic graph controls its derivative term after (32). Compact activation is ordinary local ellipticity. These cases cover the entire actual cut embedding support and prove (8).

This argument uses the real embedding form bound, which is valid on the complete relative child cone. It does not claim that the globally blended distorted retained Hamiltonian is close to the direct product throughout a coercive child region. The [whole-cone product obstruction](global-product-schur-obstruction.md) remains applicable to that different assertion.

## Domain and rank-five composition

The product Hamiltonian satisfies \(K_{\mathcal P}\in C^2(g_{\mathcal P})\) by (6) and the ordinary center dilation identity. Thus \(f(K_{\mathcal P})\) preserves \(D(g_{\mathcal P})\), and \([g_{\mathcal P},f(K_{\mathcal P})]\) is bounded. Combining (8) with

$$
\begin{aligned}
G_mI_{\mathcal P}f(K_{\mathcal P})
-I_{\mathcal P}f(K_{\mathcal P})g_{\mathcal P}
={}&\mathcal B_{\mathcal P}f(K_{\mathcal P})\\
&+I_{\mathcal P}[g_{\mathcal P},f(K_{\mathcal P})]
\end{aligned}
\tag{35}
$$

proves the bounded estimate in (9). The identity starts on compact smooth model vectors, using the actual section and output cutoff. Form and generator-core approximation, followed by closedness of \(G_m\), proves the stated domain inclusion. No formal generator is substituted for the self-adjoint true-flow realization.

For the first new rank-five situation take

$$
\mathcal R=(2,1,1,1),\qquad
\mathcal P=(4,1),
\qquad
\mathcal R|_{\{1,2,3,4\}}=(2,1,1).
$$

The internal SU(4) field is its full \(31/22/211\) slow blend. Its terminal SU(2) field is the unchanged \(V_2\). Formula (17) excludes any additional base acceleration from the varying child weights; (18)–(25) retain the ungauged normal correction.

Let \(I_{41}\) be the actual outer cut embedding and \(I_{4,211}\) the actual SU(4) cut embedding, with independent outer center \(z\). For fixed \(F_4,f\in C_c^\infty\), set

$$
\mathcal T
=I_{41}\bigl(F_4(H_4)\otimes1_z\bigr)
\bigl(I_{4,211}\otimes1_z\bigr)
f(H_2+T_{\mathbb R^{27}}),
\qquad
g_{2111}=G_2+a_{\mathbb R^{27}}.
\tag{36}
$$

Both physical output cutoffs remain in their original slots. Applying (8) twice gives

$$
\boxed{
G_5\mathcal T-\mathcal T g_{2111}\in\mathcal B,
\qquad
\mathcal T D(g_{2111})\subset D(G_5).
}
\tag{37}
$$

Explicitly, before the final \(f\), the three terms are the outer defect applied to \(F_4I_{4,211}\), the lift of \([G_4,F_4(H_4)]I_{4,211}\), and the lift of \(F_4\mathcal B_{4,211}\). The two embedding form bounds and the compact final energy factor bound all three. A fourth bounded term is \(\mathcal T\)'s corresponding unfactored embedding times \([g_{2111},f(K_{2111})]\). All three nine-dimensional center spectators remain unbounded.

## Scope

The old fixed-map refinement obstruction is closed by the existing batch-045 construction. The new result upgrades those same maps to actual complete flows with second charge regularity and proves the full-form cut Gaussian generator comparison. In particular (37) supplies the geometric three-center intertwiner for the first rank-five slow blend.

This does not construct a rank-five positive product current on every compact energy band. One still needs the complete-band SU(4) child current input and the regularity of its bounded corrections after their further lifts. The estimates above do not remove zero-speed cluster thresholds, prove a parent first moment at rank five, control constants as energy grows, or establish existence or absence of positive BFSS point spectrum.
