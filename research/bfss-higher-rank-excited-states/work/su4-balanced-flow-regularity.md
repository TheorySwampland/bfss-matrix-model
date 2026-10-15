# SU(4) balanced flow regularity

Date: 2026-10-16. Batch: 053. Status: a true-flow regularity result for the actual complete balanced coordinate field, followed by localized Dini regularity for its compact-energy-filtered current. The proof retains the full physical child operators. It does not assign a group law to the previously constructed analytic family. A positive-commutator estimate and regularity of any subsequently added spectral correction are separate inputs. These new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Use the explicit recursive maps of [SU(4) cluster-compatible deformation](su4-cluster-compatible-deformation.md), with the prescribed homogeneous slow-ratio, fixed-fast-width, and compact inner radial cutoffs. The rank-two and rank-three maps are the same maps used in that construction. Put

$$
V(X)=\left.\partial_s\Phi_s^{(4)}(X)\right|_{s=0},
\qquad
G=\frac12\bigl(V\cdot p+p\cdot V\bigr),
\qquad
\mathcal V=D(H_4^{1/2}).
\tag{1}
$$

The vector field is complete. The half-density pullback of its actual real flow defines a self-adjoint realization of $G$ with the physical compact smooth core. The flow preserves $\mathcal V$. For every physical supercharge,

$$
\boxed{
i[G,Q_\alpha],\quad i[G,i[G,Q_\alpha]]
\in\mathcal B(\mathcal V,\mathcal H).
}
\tag{2}
$$

The commutators in (2) are initially computed on the physical compact core and then extended in the indicated norm. In particular,

$$
\boxed{
H_4\in C^2(G)
\quad\text{in the resolvent sense}.
}
\tag{3}
$$

The form version of (3) uses $\mathcal V\to\mathcal V^*$; it does not claim that the unfiltered Hamiltonian commutator is bounded on $\mathcal H$.

Let $F$ be a real compact smooth energy function and let $A_F$ denote the self-adjoint closure of $F(H_4)GF(H_4)$ supplied by the [complete current domain](su4-complete-current-domain.md). If $\eta$ has compact support strictly inside $\{F=1\}$, then

$$
B_F=i[H_4,A_F]\in\mathcal B(\mathcal H),
\qquad H_4\in C^1(A_F),
\tag{4}
$$

and the actual doubly localized current has a Lipschitz orbit:

$$
\boxed{
\left\|e^{itA_F}\eta(H_4)B_F\eta(H_4)e^{-itA_F}
-\eta(H_4)B_F\eta(H_4)\right\|
\le C_{F,\eta}|t|,
\qquad |t|\le1.
}
\tag{5}
$$

Thus it satisfies the localized Dini hypothesis of [local Mourre criterion](local-mourre-dini-criterion.md). No restriction to a small positive energy window enters this regularity statement. Positivity of this current, including the treatment of proper-child point levels, is not asserted by (5).

## Euler derivative of the actual construction

Write $\mathsf E=X\cdot\partial_X$ and

$$
\delta_{m,s}(X)=\Phi_s^{(m)}(X)-e^sX,
\qquad m=2,3,4.
\tag{6}
$$

The finite derivative calculus of [recursive deformation jet](recursive-deformation-jet.md) can be strengthened for these explicit maps to

$$
\|\mathsf E^kD^j\delta_{m,s}\|_\infty
\le C_{m,j,k}|s|
\tag{7}
$$

for each fixed pair of finite orders needed below. It is enough to take ordinary derivatives through order four and two Euler derivatives; no uniform bound as the order increases is needed. Parameter derivatives at zero satisfy the same spatial estimates by Cauchy's formula on a smaller fixed parameter disk.

Here are the additional facts that establish (7), rather than infer it from bounded ordinary derivatives.

* The real block coordinates and normal-foot maps are homogeneous. The external Gram inverse, normal projector, and canonical polar transport have their displayed homogeneous degrees. Applying $\mathsf E$ preserves the inverse-radius order of every such tensor.
* A slow shape cutoff depends on degree-zero ratios. Its Euler derivative is zero. A fast cutoff depends on a fixed-width normal variable, so its Euler derivatives remain bounded on its transition. An inner radial cutoff has a compact radial transition. The fixed coercive gates have the same property after their homogeneous ratios are differentiated.
* On a child correction evaluated at a homogeneous block coordinate, $\mathsf E_X\delta_{m,s}(B(X))=(\mathsf E_B\delta_{m,s})(B(X))$. Thus an outer radius never multiplies an ordinary derivative of a child correction at a much smaller radius.
* Products, the finite real coordinate changes, and the normalized implicit alignment equation preserve these estimates. Its inverse derivative in the gauge variable is uniformly bounded after division by the external radius squared. Applying $\mathsf E$ to that normalized equation gives the same differentiated implicit recursion as an ordinary derivative, with bounded homogeneous coefficients.

At rank two the correction is a scalar parameter factor times $\chi(X)Y(X)$ in the separated principal-axis chart. The projector defining $Y$ is homogeneous, with a fixed gap margin. The cutoff properties above therefore prove (7) directly at every required finite order. The rank-three and rank-four construction is a finite composition and blend of these operations and the same child corrections. This proves (7) inductively. In particular, the argument concerns the explicit smooth recursive construction, not the earlier $C^{1,1}$ Whitney extension.

The commutation identity $[\mathsf E,D]=-D$ permits the Euler and ordinary derivatives to be reordered without changing these bounds. If $b=V-X$, then

$$
\|D^jb\|_\infty+\|\mathsf E D^jb\|_\infty\le C_j,
\qquad
V\cdot\partial=\mathsf E+b\cdot\partial.
\tag{8}
$$

Consequently Lie differentiation along $V$ preserves the finite coefficient classes used in the actual charge comparison.

The qualification about the chosen cutoff construction is necessary. For example, $e(R,Y)=YR^{-1}\sin R$ has the usual fixed-width estimates for its first two ordinary derivatives, but $R\partial_R D_R^2e$ need not be $O(R^{-1})$. The weaker ordinary derivative estimates alone would not prove (8).

## Overlap derivative

Work on one of the actual low-potential overlaps, in its selected direct true-normal chart, with external radius $R$ and fixed fast width $|Y|<K$. After the physical gauge alignment, let $D_s$ be the direct product prescription and write the actual prescription as

$$
\widetilde\Phi_s=D_s+e_s.
\tag{9}
$$

The overlap construction, upgraded by the finite Euler derivative calculation above, gives

$$
\begin{aligned}
|e_s|&\le C|s|R^{-1}(|Y|+|Y|^2),\\
|D^je_s|+|\mathsf E D^je_s|&\le C_j|s|R^{-1},
\qquad 1\le j\le2,\\
|D^3e_s|&\le C|s|R^{-1}.
\end{aligned}
\tag{10}
$$

All these differences vanish identically on the complete fine base $Y=0$, including its noncommuting children. A third ordinary derivative in (10) uses one additional bounded child-map derivative in the exact shifted-child identity. The implicit alignment equation loses no spatial derivative. These are finite differentiations of the same maps and fixed support margins; no new child map or radius-dependent partition is introduced.

If $v=\partial_se_s|_0$, then $V_{\mathrm{ref}}=X+b_{\mathrm{ref}}$ and $b_{\mathrm{ref}}$ has bounded finite derivatives. Hence

$$
D^j\bigl((V_{\mathrm{ref}}\cdot\partial)v\bigr)
=V_{\mathrm{ref}}\cdot\partial D^jv
+\sum_{0<\ell\le j}c_{j,\ell}
(D^\ell V_{\mathrm{ref}})D^{j-\ell+1}v
=O(R^{-1}),
\quad j\le2.
\tag{11}
$$

Use $\mathsf E D^jv$ for the first term in (11). Estimating it by $|V_{\mathrm{ref}}|\,|D^{j+1}v|$ would discard exactly the structure required here. The vector field is tangent to the fine base, so (11) also preserves the value bound vanishing linearly in $Y$.

Partial gauge activation is treated by the exact physical identity from [cluster-compatible deformation](su4-cluster-compatible-deformation.md#gauge-alignment). The coordinate pullbacks differ by the finite full-fermion matrix associated with the small gauge parameter. Its parameter derivatives, Euler derivatives, and the finite spatial derivatives required here have the same $R^{-1}$ bounds. Multiplication by these matrices preserves the charge graph: its charge commutator has weighted derivative or curvature coefficient $O(R^{-1})$. The physical Gauss identity is used on the whole state; no singlet condition is imposed on a separate child.

Thus (10)–(11) apply either in the aligned physical representation or after its finite multiplier is restored. An unaligned ambient orbit component is never estimated as a small normal vector.

## Acceleration correction

For any real smooth map family with $\Phi_0=I$, let

$$
V=\dot\Phi_0,
\qquad
W=\ddot\Phi_0-DV\,V,
\qquad
G_W=\frac12(W\cdot p+p\cdot W).
\tag{12}
$$

The field $W$ measures the failure of the family to be the flow of $V$ to second order. It is an intrinsic vector field under a fixed coordinate change. For the half-density pullback $U_s$ and $\mathcal L_Z=Z\cdot\partial+\frac12\operatorname{div}Z$,

$$
\dot U_0=\mathcal L_V=iG,
\qquad
\ddot U_0=\mathcal L_V^2+\mathcal L_W.
\tag{13}
$$

In the convention $Q_\alpha(s)=U_sQ_\alpha U_s^{-1}$, differentiation on the compact core gives the exact identities

$$
\begin{aligned}
\dot Q_\alpha(0)&=i[G,Q_\alpha],\\
\ddot Q_\alpha(0)&=i[G,i[G,Q_\alpha]]+i[G_W,Q_\alpha].
\end{aligned}
\tag{14}
$$

The old holomorphic charge theorem already bounds both parameter derivatives in (14) from $\mathcal V$ to $\mathcal H$. Therefore the new second commutator reduces to proving

$$
\boxed{\ i[G_W,Q_\alpha]\in\mathcal B(\mathcal V,\mathcal H).\ }
\tag{15}
$$

This reduction avoids any claim that the analytic family itself is a unitary group.

## Rank-two correction

In the explicit rank-two chart put $F_0=\chi Y$. The map is

$$
\Phi_s(X)=e^sX+(e^{-s/2}-e^s)F_0(X),
\qquad V=X-\tfrac32F_0,
\tag{16}
$$

and (12) becomes

$$
W=\tfrac34F_0+\tfrac32\mathsf E F_0
-\tfrac94(DF_0)F_0.
\tag{17}
$$

On an exact balanced plateau, $F_0=Y$, $\mathsf E Y=Y$, and $DY\,Y=Y$, so $W=0$. On an ordinary-dilation plateau it also vanishes. Its remaining support lies in the fixed compact inner transition or the fixed-fast-width transition. The latter is coercive: its quartic potential controls the linear fermion term and the separate bosonic form after a fixed shift.

Equations (7) and (17) give bounded $W$, $DW$, and $D^2W$. The derivative coefficient of $i[G_W,Q_\alpha]$ is bounded; its half-density coefficient is bounded as well. Its quadratic curvature multiplier is controlled by the original curvature. Indeed differentiating gauge equivariance, as in [uniform balanced geometry](uniform-balanced-geometry.md#full-quartic-control-from-equivariance), bounds the directional variation of the curvature by $C\|DW\|\,|\mathcal F(X)|$. Thus (15) follows from the separate local bosonic graph on the coercive transition and ordinary local ellipticity on the compact transition.

## Recursive correction

On an exact product plateau use the fixed scalar-normal coordinates of the actual map. Its center coordinates have the family $C\mapsto e^sC$, its external normal coordinates have $y\mapsto e^{-s/2}y$, and each child has the previously fixed $\Phi_s^{(m)}$. The acceleration correction is therefore exactly

$$
W_{\mathrm{prod}}=(0,\,\bigoplus_aW_{m_a},\,0)
\tag{18}
$$

in those coordinates. This assertion includes the true-normal transport: the defect in (12) is intrinsic, so the second derivative of the coordinate reconstruction cancels between its two terms. It is not an assertion that the true-normal frame is constant.

Assume (15) for the proper children on their complete ungauged joint charge graph, uniformly over spectators. Their terms in (18) are then bounded on the full product graph. Since every $W_m$ and its required finite derivatives are bounded, changing the child in the external charge adds only multipliers $O(|Y|)$ and derivative or density coefficients $O(R^{-1})$. The exact reference graph gives

$$
\|R^{-1}\nabla u\|+\|Yu\|+\|Y^2u\|
\le CR^{-1/2}\|u\|_{\mathcal V_{
\mathrm{ref}}}
\tag{19}
$$

on the fixed-width annulus. Thus these additional terms are bounded on the cancelling graph. This is the same first-order charge estimate used for the original bounded nonhomogeneous child correction; no separate unweighted kinetic estimate is inserted.

On an overlap let $v=\dot e_0$ and $h=\ddot e_0$. Relative to the direct prescription, the exact acceleration difference is

$$
W-W_{\mathrm{ref}}
=h-DV_{\mathrm{ref}}v-Dv\,V_{\mathrm{ref}}-Dv\,v.
\tag{20}
$$

Equations (10)–(11) show that this vector field is $O((|Y|+|Y|^2)/R)$ and that its first two ordinary derivatives are $O(R^{-1})$. It has the same vanishing base value as the original overlap error. Its charge commutator consequently has the concrete form

$$
a_\alpha(X)\nabla+c_\alpha(X),
\qquad
|a_\alpha|\le C/R,
\qquad
|c_\alpha|\le C(|Y|+|Y|^2+R^{-1}).
\tag{21}
$$

For the potential part, use that the charge curvature is quadratic: multiplying the value bound for $W-W_{\mathrm{ref}}$ by $|X|=O(R)$ gives the displayed fast factors. The second derivative bound supplies the half-density term. Equation (19) bounds (21), with exterior norm $O(R^{-1/2})$. The finite gauge multiplier has the same graph estimate, as explained after (11).

On the compact and coercive part of the global cover, (8), (12), and the Euler derivative bounds give bounded $W,DW,D^2W$. Equivariance and the separate bosonic form prove (15) there just as at rank two. A fixed squared IMS partition combines the estimates; its charge cutoff terms are bounded multipliers. This proves (15) at ranks three and four, including the full $3+1$, $2+2$, $2+1+1$, and regular overlap hierarchy.

There is no factor equal to the outer radius divided by an unresolved child radius in this induction. The external comparison always uses its own inverse radius, while the internal part of (18) is estimated in the actual complete child graph.

## True flow and charge graph

The actual field satisfies $V=X+b$ with bounded $b$ and bounded $DV$. Its real flow therefore exists in both time directions, is a smooth equivariant diffeomorphism, and preserves the physical symmetry subspace. Its half-density pullback is a strongly continuous unitary group. Its generator is the closure of (1); compact smooth vectors form a core by flow regularization and compact cutoff approximation.

The first identity in (14), the old holomorphic charge graph, and (15) prove the two bounded core commutators in (2). They also justify passing from formal coefficients to the true-flow statement. For a compact smooth vector, differentiate its charge norm along the flow and apply the first bound in (2). Gronwall gives

$$
\|e^{itG}u\|_{\mathcal V}
\le C_T\|u\|_{\mathcal V},\qquad |t|\le T.
\tag{22}
$$

Closure and approximation extend (22) to the complete physical graph. The core Duhamel formula now extends to $\mathcal V\to\mathcal H$. Applying it also to the first commutator, using the second bound in (2), gives a norm-Lipschitz first derivative on bounded time intervals.

Using the physical averaged charge identity, the first and second derivatives of the Hamiltonian form are bounded from $\mathcal V$ to $\mathcal V^*$. The second derivative consists of the two second-charge terms and twice the product of the first-charge terms. The resolvent identity therefore gives bounded first and second resolvent commutators. This proves (3), in the usual strong $C^2$ sense; the first resolvent derivative is norm-Lipschitz. Norm continuity of the second derivative is not asserted. The argument retains the charge graph where the leading bosonic and fermionic fast energies cancel.

## Local filter transfer

Write $H=H_4$ and let $B=i[H,G]$ denote its bounded map $\mathcal V\to\mathcal V^*$. By (3), every smooth compact energy function belongs to $C^2(G)$. Such a function and its first commutator map $\mathcal H$ into $\mathcal V$: factor it through $(H+1)^{-1}$ and use the form resolvent commutator identity. Consequently

$$
M=\eta(H)B\eta(H)
\tag{23}
$$

is a bounded $C^1(G)$ operator and has a norm-Lipschitz orbit.

The filtered-domain result supplies self-adjoint $A_F$ and its $D(\rho)$ core. Its weak Hamiltonian current is $F(H)BF(H)$, a bounded operator. The physical resolvent preserves that core because its factorization into charge resolvents gives the bounded spatial commutator. The core resolvent identity then proves (4), with

$$
B_F=F(H)BF(H),
\qquad
\eta(H)B_F\eta(H)=M.
\tag{24}
$$

Choose a compact smooth $\chi$ supported strictly inside $\{F=1\}$ and equal to one near $\operatorname{supp}\eta$. On the natural core,

$$
A_F\chi(H)-\chi(H)G
=F(H)[G,\chi(H)].
\tag{25}
$$

The right side is bounded. This identity also supplies the required domain inclusion by approximation: begin with compact smooth vectors, whose smooth spectral images have finite spatial moments, and then approximate in the $G$ graph. Closedness of $A_F$ gives $\chi(H)D(G)\subset D(A_F)$. Duhamel's formula yields

$$
\|e^{itA_F}\chi(H)-\chi(H)e^{itG}\|
\le C|t|.
\tag{26}
$$

Since $M=\chi(H)M\chi(H)$, inserting (26) at both endpoints transfers its Lipschitz modulus under $G$ to the same modulus under $A_F$. This proves (5), and in particular

$$
\int_0^1
\|e^{itA_F}Me^{-itA_F}-M\|\,\frac{dt}{t}<\infty.
\tag{27}
$$

Both endpoint localizations in this argument matter. It does not prove global $C^2(A_F)$ inheritance for $H$, nor Dini regularity of an arbitrary one-sided energy-localized first commutator.

## Scope

The regularity result uses the actual full geometric field. It does not estimate two raw commutators of a projected channel current by the ordinary charge form. Such a projected current can have a nonzero cubic first-commutator symbol and quartic second-commutator symbol because the true-normal slow metric depends on the fast variable; the obstruction in [low-current Dini](su3-low-current-dini.md#ordinary-kinetic-comparison-obstruction) remains applicable to that different proposal.

For the present base field the complete child commutator is retained in the induction. It is not declared small at large outer separation. In particular the SU(3) child remainder, which persists along an internal $2+1$ continuum, is never approximated by cutting off its total child radius. The true-flow calculation bypasses that invalid truncation.

If a bounded self-adjoint correction $K$ is later added to $A_F$, its group differs from the old group by $O(|t|\|K\|)$. This transfers the modulus of an already bounded Dini operator. It does not by itself show regularity of the additional current $i[H,K]$, or even its boundedness. Those two assertions must be supplied for the actual spectral or time-averaged correction before (27) is applied to the corrected current. Likewise, an actual strict or reduced Mourre estimate is still required before a limiting absorption theorem follows.
