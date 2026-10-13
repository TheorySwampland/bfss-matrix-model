# Regular occupation chart gluing

Date: 2026-10-13. Status: a new frame-independent finite-occupation comparison and Feshbach reduction for an actual regular tubular Dirichlet shell. It includes a separate IMS extension to a regular shell with a noncommuting complement. The unit [ENTRY](../ENTRY.md) was read in full. This develops the geometric bridge left open by [high-energy occupation comparison](high-energy-occupation-comparison.md); it does not independently review that local calculation. Collision-stratum matching, the scale $L\asymp E^{1/4}$, and positive point spectrum remain unresolved.

## Result

Fix a relatively compact gauge- and Spin(9)-invariant domain $B$ in the normalized regular commuting SU(3) manifold, with smooth boundary and

$$
c\le |b|\le C,\qquad c_\delta\le |b^a-b^b|\le C
\quad(a\ne b).
\tag{1}
$$

The eigenvalue vectors in (1) are a local description only. The manifold includes the gauge orbit and has dimension 24. Its normal bundle has dimension 48. For a sufficiently small fixed $\varepsilon>0$, consider the actual physical tubular domain

$$
\Omega_{L,B,\varepsilon}
=\{X=L b+L^{-1/2}t:\ b\in B,\ t\in N_b\mathcal C_{\rm reg},\ |ht|<\varepsilon\},
\qquad h=L^{-3/2}.
\tag{2}
$$

Use the Dirichlet form on this domain and the physical gauge-equivariant Hilbert space. All constants below may depend on $B,\delta,\varepsilon$, but not on $L$ or $M$.

There is an exactly gauge-, Weyl-, and Spin(9)-covariant finite-rank fiber projection $\widetilde P_{h,M}$ in this **actual** Dirichlet domain. It is a compactly supported, orthonormalized realization of the full neutral supersymmetric oscillator band $\mathcal N\le M$. It is not obtained by identifying the sharp projectors in different fixed-axis spectral slices. Let $J_{h,M}$ be its isometric embedding and put

$$
\eta=h\sqrt{M+1}.
\tag{3}
$$

The natural finite-band form is

$$
\mathfrak q_{\rm BO}[f]
=\frac12\|h\nabla^M f\|^2
+\langle f,H_f f\rangle,
\qquad
\nabla^M=P_M\nabla^{\mathcal F}P_M,
\qquad P_M=\mathbf1_{[0,M]}(\mathcal N).
\tag{4}
$$

Here $\nabla^{\mathcal F}$ is the natural connection of the complete normal oscillator/Clifford bundle, and the sections are gauge equivariant. Thus (4) retains the entire residual-torus-neutral fiber and its matrix Berry connection. The gauge-orbit derivatives are constrained derivatives of these equivariant sections; they are not additional free slow coordinates. They may be kept in (4). Their contribution on the band is bounded by $C\eta^2(\mathfrak q_{\rm BO}+\|\cdot\|^2)$ if one instead writes the leading model only in local Cartan coordinates.

For $\eta\le\eta_0$, the actual scaled form $\mathfrak q_h=q_3/L$ satisfies

$$
\boxed{
|\mathfrak q_h[J_{h,M}f]-\mathfrak q_{\rm BO}[f]|
\le C\eta\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr).
}
\tag{5}
$$

If $0\le z\le\Lambda$ and $M\ge A_0(1+\Lambda)$, the actual complementary Dirichlet form has a positive gap on its entire domain. Its exact Feshbach form obeys

$$
\boxed{
|\mathfrak f_{h,M,z}[f]
-(\mathfrak q_h[J_{h,M}f]-z\|f\|^2)|
\le C\eta^2\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr).
}
\tag{6}
$$

These estimates allow $h\nabla^M f=O(1)$ at bounded model energy. With $\Lambda=E/L$ and $M\asymp A(1+E/L)$,

$$
\eta\le C_A\left(L^{-3/2}+\frac{\sqrt E}{L^2}\right),
\tag{7}
$$

so the comparison is effective throughout $E^{1/4}\ll L\lesssim E$. This is a global statement on the regular base $B$, including its collinear but pairwise distinct configurations. It does not require a single global eigenbasis, spatial frame, or separating axis.

## Geometric construction

The intrinsic normal-bundle construction in [regular singleton occupation](regular-singleton-occupation.md#intrinsic-normal-bundle) gives, on a compact regular region,

$$
N_b\mathcal C_{\rm reg}
=\bigoplus_{a<b}(b^a-b^b)^\perp\otimes\mathbb R^2_{ab}.
\tag{8}
$$

Nearest-point projection is unique in a sufficiently small tube. Consequently the base point, its normal fiber, and their positive tubular density are exactly gauge and Spin(9) covariant. Weyl relabeling gives the usual unitary change of this description.

Let $\mathcal F_b=L^2(N_b\mathcal C_{\rm reg},dt)\otimes F_3$. Its physical fiber at a diagonal representative is the fixed space of the residual $T^2$, acting simultaneously on the normal coordinates and the full Clifford module. The source [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation `fast:neutral-square`, identifies the transverse Hamiltonian as

$$
H_f(b)=\sum_{a<b}\omega_{ab}(b)\mathcal N_{ab}(b),
\qquad \omega_{ab}=|b^a-b^b|,
\qquad \mathcal N=\sum_{a<b}\mathcal N_{ab}.
\tag{9}
$$

Each $\mathcal N_{ab}$ includes bosonic occupation and fermionic particles/holes above the filled fast ground. The Cartan Clifford module is retained in full. The fermionic contribution to total number is uniformly bounded. In particular,

$$
c\mathcal N\le H_f\le C\mathcal N,
\qquad
\langle u,(\mathcal N+1)u\rangle
\asymp\|\partial_tu\|^2+\|tu\|^2+\|u\|^2.
\tag{10}
$$

This definition is intrinsic: the normal coordinate, the frequencies, and the fermionic ground splittings transform together. It extends the bosonic covariant number operator of the earlier note. Restricting to the physical neutral fiber preserves every statement. No separate neutrality in each root plane is imposed.

The normal connection supplies a unitary connection $\nabla^{\mathcal F}$ on the oscillator bundle. The Clifford factor is constant before using local gauge/Clifford frames; those frames introduce their ordinary finite-dimensional connection. In local orthonormal normal and oscillator frames, a connection derivative has a quadratic bosonic generator and a bounded-degree finite Clifford generator. Therefore it changes total occupation by a fixed number and obeys

$$
\|[\nabla^{\mathcal F},P_M]u\|
\le C\sqrt{M+1}\|(\mathcal N+1)^{1/2}u\|,
\qquad u=P_Mu.
\tag{11}
$$

The corresponding operator norm is $O(M+1)$. These are uniform local estimates on a finite geometric cover; their invariant norms make them global. They do not assert that the connection preserves the finite band.

## Actual finite band

The uncut oscillator functions do not vanish at the boundary $|ht|=\varepsilon$. This domain issue must be repaired before forming an actual complementary inverse.

Choose a smooth radial function $\chi_h(t)=\chi(h|t|)$ which equals one for $|ht|\le\varepsilon/3$ and vanishes for $|ht|\ge2\varepsilon/3$. It is invariant under every orthogonal normal-frame transition, gauge transformation, and spatial rotation. On $P_M\mathcal F_b$, put

$$
G_{h,M}=P_M\chi_h^2P_M,
\qquad
J_{h,M}=\chi_hP_MG_{h,M}^{-1/2},
\qquad
\widetilde P_{h,M}=J_{h,M}J_{h,M}^*.
\tag{12}
$$

For small enough $\eta$, $G_{h,M}$ is uniformly positive. Thus $J_{h,M}$ is an exact isometry, and $\widetilde P_{h,M}$ is an exact orthogonal projection. Its image has zero trace at the fast boundary. Pointwise action in the base also preserves the slow Dirichlet trace. The construction is intrinsic, so the projections agree exactly under normal-frame transitions.

The necessary tail bound follows directly from oscillator moments. For every fixed positive integer $k$, every fixed word $D_t^\alpha t^\beta$ of degree $r$, and $w=P_Mw$,

$$
\|\mathbf1_{|ht|\ge\varepsilon/3}D_t^\alpha t^\beta w\|
\le C_{k,r}\eta^k(M+1)^{(r-1)/2}
\|(\mathcal N+1)^{1/2}w\|.
\tag{13}
$$

To prove (13), insert $(3h|t|/\varepsilon)^k$ on the indicated support and use the creation/annihilation bound for a word of length $k+r$. Commuting a fixed number of derivatives through a smooth cutoff gives the same bound, with its explicit factors of $h$. The $r=0$ estimate gives $\|(1-\chi_h)P_M\|\le C_k\eta^k$.

The same argument applies with one base derivative: its quadratic oscillator generator costs at most one additional factor $M+1$, and its semiclassical coefficient $h$ changes this loss into the factor $\eta$ relative to the oscillator graph. Weighted versions of (13), followed by the convergent Neumann/functional-calculus series around $G=I$, give the corresponding bounds for $G^{-1/2}-I$. In particular, for every fixed $k$, inserting $J_{h,M}$ in place of the uncut inclusion changes its norm and its model form by at most

$$
C_k\eta^k\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr).
\tag{14}
$$

This statement includes one slow derivative and the fixed fast moments used below. An exponential tail estimate is unnecessary. All choices of $k$ are made once; no growing differentiability assumption is hidden in (14).

The uncut identity

$$
\frac12\|h\nabla^{\mathcal F}f\|^2+\langle f,H_ff\rangle
=\mathfrak q_{\rm BO}[f]
+\frac{h^2}{2}\|(1-P_M)\nabla^{\mathcal F}f\|^2
\tag{15}
$$

and (11) bound the last term by $C\eta^2(\mathfrak q_{\rm BO}+\|f\|^2)$. Equations (13)–(15) also give the analogous bound for the compactly supported band.

## Exact tubular form

This step replaces the fixed occupation-bandwidth argument, which need not survive nonlinear spectral-slice transitions.

Let $S_t$ be the shape operator of the normalized commuting manifold in the normal direction $t$. Horizontal differentiation means parallel transport of $t$ by the normal connection. The derivative of the tubular map in a horizontal tangent direction $v$ is

$$
dX(v)=L(I-hS_t)v,
\tag{16}
$$

whereas its vertical derivative is $L^{-1/2}dt$. These two ambient vectors are orthogonal. Thus the tubular metric is exactly block diagonal in horizontal/vertical variables. Its density relative to $d\operatorname{vol}_B(b)\,dt$ is

$$
j_h(b,t)=\det(I-hS_t)>0.
\tag{17}
$$

On the fixed small tube,

$$
\begin{aligned}
cI&\le(I-hS_t)^{-2}\le CI,\\
\|(I-hS_t)^{-2}-I\|&\le Ch|t|,\\
|\partial_t\log j_h|&\le Ch,\qquad
|\nabla^H\log j_h|\le C.
\end{aligned}
\tag{18}
$$

These follow from the bounded shape operator and its first derivative on the compact normalized base. After the exact density unitary $u=j_h^{1/2}\Psi$, the scaled kinetic form is therefore

$$
\frac12\int\left[
\left|\partial_tu-\frac12(\partial_t\log j_h)u\right|^2
+\left\langle h\nabla^{\mathcal F}u-\frac h2(\nabla^H\log j_h)u,
(I-hS_t)^{-2}
\left(h\nabla^{\mathcal F}u-\frac h2(\nabla^H\log j_h)u\right)\right\rangle
\right].
\tag{19}
$$

Equation (19) is the pullback of the actual ambient kinetic form. Gauge equivariance is imposed on its domain. No longitudinal momentum is discarded. In a gauge-fixed description, the derivatives along the gauge orbit become quadratic fast orbital generators plus finite Clifford generators; using the full commuting manifold keeps these terms inside (19).

The exact polynomial potential gives

$$
\frac{V_4+V_F}{L}
=V_2(b,t)+V_F(b)+hV_3(b,t)+h^2V_4(t)+hV_F(t),
\tag{20}
$$

where $V_2+V_F(b)$ together with the vertical kinetic energy is $H_f$. The degrees of $V_3,V_4,V_F(t)$ in $t$ are respectively three, four, and one. Their coefficients are uniformly bounded. The leading quartic potential is positive definite in normal directions; shrinking the fixed tube absorbs its cubic remainder and gives

$$
V_4/L\ge c|t|^2.
\tag{21}
$$

On this tube $\|V_F/L\|\le C(1+h|t|)\le C$. Equations (18)–(21) prove the arbitrary-vector coercive estimate

$$
\boxed{
\mathfrak q_h[u]\ge c\|u\|_{\mathcal X_h}^2-C\|u\|^2,
\qquad
\|u\|_{\mathcal X_h}^2
=\|h\nabla^{\mathcal F}u\|^2
+\langle u,(\mathcal N+1)u\rangle.
}
\tag{22}
$$

This is a form-domain statement. One first proves it on compactly supported smooth equivariant sections, then closes the physical form. For each fixed $h$, the tube has bounded fast radius; uniformity comes from (18)–(21), rather than from treating all higher moments as uniformly bounded.

## Mixed-form bound

Write

$$
\mathfrak q_0[u,v]
=\tfrac12\langle h\nabla^{\mathcal F}u,h\nabla^{\mathcal F}v\rangle
+\langle u,H_fv\rangle.
\tag{23}
$$

For a retained vector $u=J_{h,M}f$ and an arbitrary actual form-domain vector $v$, the exact geometric remainder satisfies

$$
\boxed{
|(\mathfrak q_h-\mathfrak q_0)[v,u]|
\le C\eta\|v\|_{\mathcal X_h}
\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr)^{1/2}.
}
\tag{24}
$$

The reason (24) does not need occupation bandwidth is that all large coefficient factors can be placed on the retained input:

* The metric error in (18) pairs $h\nabla^{\mathcal F}v$ with a coefficient bounded by $Ch|t|$ times $h\nabla^{\mathcal F}u$. The latter has norm at most $C\eta(\mathfrak q_{\rm BO}+\|f\|^2)^{1/2}$. Differentiating a band section changes its occupation by only a fixed amount; (13) controls the cutoff/normalization tail.
* Density corrections in (19) have size $O(h)$ and are bounded by the same right side.
* For the cubic potential, put one factor $t$ on $v$ and two on $u$: $h\|tv\|\|t^2u\|\le C\eta\|v\|_{\mathcal X_h}(\mathfrak q_{\rm BO}+\|f\|^2)^{1/2}$.
* The quartic term similarly gives $h^2\|tv\|\|t^3u\|\le C\eta^2\|v\|_{\mathcal X_h}(\mathfrak q_{\rm BO}+\|f\|^2)^{1/2}$.
* The linear Yukawa remainder is smaller by the same oscillator moment estimate.

All shape coefficients remain bounded on the actual tube. In the first item one uses the pointwise coefficient bound $C h|t|$ and takes its full norm on $u$; one does not expand it into an infinite occupation series. This is the geometric replacement for fixed bandwidth.

Taking $v=u$, then using (14)–(15), proves (5).

## Actual complement

Let $\widetilde Q=1-\widetilde P_{h,M}$. Extend a Dirichlet tube vector by zero to the full normal fiber. If $v=\widetilde Qv$, then

$$
P_M\chi_hv=0,
\qquad
P_Mv=P_M(1-\chi_h)v.
\tag{25}
$$

By (13), $\|P_Mv\|\le C_k\eta^k\|v\|$. Hence

$$
\langle v,\mathcal Nv\rangle
\ge(M+1)(1-C_k^2\eta^{2k})\|v\|^2.
\tag{26}
$$

The compactly supported projection preserves the actual form domain and both Dirichlet traces. The complementary form is therefore closed. Combining (22) and (26), and taking $A_0$ sufficiently large, gives

$$
\boxed{
\mathfrak c_z[v]:=\mathfrak q_h[v]-z\|v\|^2
\ge c_1\|v\|_{\mathcal X_h}^2
\ge c_2(M+1)\|v\|^2,
\quad v=\widetilde Qv,\quad0\le z\le\Lambda.
}
\tag{27}
$$

This estimate includes all discarded oscillator levels; it is not inferred from an occupied-input bound.

For $v=\widetilde Qv$ and $u=Jf$, the leading fast mixed form is a cutoff tail. Indeed, if $w=P_MG^{-1/2}f$, then $H_fw$ remains in $P_M\mathcal F$, so

$$
\langle v,H_f\chi_hw\rangle
=\langle v,[H_f,\chi_h]w\rangle.
\tag{28}
$$

The commutator contains only $O(h)$ first vertical derivatives and $O(h^2)$ multipliers on the cutoff tail, and (13) bounds it by any prescribed fixed power of $\eta$ in the required graph.

For the slow part of (23), every nonzero mixed term contains $[\nabla^{\mathcal F},\widetilde P]$. On retained inputs, its weighted bound is the analogue of (11). On the complement, its operator norm $C(M+1)$ together with (26) gives

$$
\|h[\nabla^{\mathcal F},\widetilde P]v\|
\le C\eta\|v\|_{\mathcal X_h}.
\tag{29}
$$

Consequently (24), (28), and (29) prove

$$
\boxed{
|\mathfrak q_h[v,Jf]|
\le C\eta\,\mathfrak c_z[v]^{1/2}
\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr)^{1/2}.
}
\tag{30}
$$

Let $\mathcal R_z$ be the inverse of the actual form (27) from its form dual to its form domain, and let $b_f(v)=\mathfrak q_h[v,Jf]$. Exact completion of the square defines

$$
\mathfrak f_{h,M,z}[f]
=\mathfrak q_h[Jf]-z\|f\|^2
-\langle b_f,\mathcal R_zb_f\rangle.
\tag{31}
$$

The subtracted form is nonnegative and at most $C\eta^2(\mathfrak q_{\rm BO}+\|f\|^2)$ by (30), proving (6). The reconstructed complementary component also satisfies

$$
\|\mathcal R_zb_f\|
\le C\frac{\eta}{\sqrt{M+1}}
\bigl(\mathfrak q_{\rm BO}[f]+\|f\|^2\bigr)^{1/2}.
\tag{32}
$$

All parts of (31) belong to a single global regular tubular Dirichlet operator. There is no direct-sum enlargement of its amplitude space and no unproved overlap constraint.

## Shell extension

The tube theorem is distinct from a theorem on the entire BFSS exterior. There is nevertheless an actual regular-shell localization consequence.

Let $\mathcal O$ be a bounded normalized ambient shell whose closure avoids the commuting collision stratum, with all its commuting points in a compact regular base as above. Choose invariant smooth cutoffs $\chi_{\rm tub},\chi_{\rm nc}$ with $\chi_{\rm tub}^2+\chi_{\rm nc}^2=1$ on the region under consideration. The first is supported strictly inside an applicable regular tube; the second is supported a fixed normalized distance from the entire commuting locus. Enlarge the product tube/base used in its Dirichlet theorem so that the first support has a collar at the artificial boundary.

The scaled IMS identity has error at most $Ch^2\|\Psi\|^2$. On the second support, compactness and the exact quartic zero set give

$$
\mathfrak q_h[\chi_{\rm nc}\Psi]
\ge(c h^{-2}-C)\|\chi_{\rm nc}\Psi\|^2.
\tag{33}
$$

Thus a normalized physical shell vector with scaled energy at most $\Lambda$ has

$$
\|\chi_{\rm nc}\Psi\|^2
\le Ch^2(1+\Lambda)
=C\left(L^{-3}+\frac E{L^4}\right).
\tag{34}
$$

Here the nonnegativity of the actual localized physical BFSS forms allows the noncommuting form to be bounded by the total form plus the IMS cost. The tube component can then be treated by the global bundle reduction (5)–(6). A finite invariant partition handles any chosen compact regular shape region, with bounded total IMS error and uniform constants.

Equation (34) and the tube Feshbach identity are an actual patchwise regular-shell theorem. They do not identify a hard-boundary tube eigenfunction with a full-shell or full-space eigenfunction. A full-shell solution produces cutoff commutator sources; radiation or matching claims must retain those sources.

## Transition and scope

Normal-frame changes act linearly on $t$, with the associated exact Clifford and density unitaries. They intertwine $\mathcal N$, $\chi_h$, $G$, $J$, and $\widetilde P$ exactly. The transition error of the constructed global band is therefore zero; its difference from the ideal uncut normal band has the quantified $O_k(\eta^k)$ tail (13)–(14).

This does not assert that two original fixed-$e$ spectral-slice bands are close in operator norm. After their exact leading linear identification, the [overlap calculation](su3-overlap-transition.md#nonlinear-physical-transition) has scaled changes

$$
t'=T_bt+O(h|t|^2),\qquad b'=b+O(h^2|t|^2).
\tag{35}
$$

Applying the first displacement to an occupation-$M$ oscillator can cost $h(M+1)^{3/2}$, and the second acts on an unrestricted slow derivative. These quantities need not be small merely because $\eta=h\sqrt{M+1}$ is small. Sharp cutoff-edge leakage therefore remains a valid objection to gluing those projectors directly. The present argument changes the globally defined retained subspace and proves its estimates from the actual geometric form.

For any fixed $N\ge3$, the same construction works on a compact regular commuting SU($N$) shell. The normal dimension is $8N(N-1)$, the commuting-manifold dimension is $N^2+8N-9$, and there is one sixteen-real-dimensional transverse oscillator per positive root. Constants may depend on $N$ and the minimum pair separation. This extension still excludes every collision stratum.

The result supplies a compatible occupied channel operator on each regular shell, with its neutral fiber, Berry connection, arbitrary complementary inverse, and high-energy scale intact. It supplies neither a uniform $\delta\downarrow0$ comparison with cluster channels nor a core comparison at $L\asymp E^{1/4}$. It therefore does not prove or disprove the proposed unbounded positive point spectrum.

At fixed occupation, the subsequent [subprincipal refinement](regular-band-subprincipal.md) resolves the complete order-$h$ band operator, and the [energy-filtered dressing](regular-band-dressed-dynamics.md) compares it with actual tubular Dirichlet evolution to order $h$ on bounded semiclassical time intervals. These results retain the same regular-tube boundary and color-gap restrictions.
