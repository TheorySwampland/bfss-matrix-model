# Quartic phase-space escape

Date: 2026-10-16. Batch: 048. Status: an exact source-activated normal escape generator, its complete quantum commutator, and a bounded holomorphic conjugation of the actual physical operator at each fixed normal cutoff. Compact outer truncation has an unavoidable negative escape contribution, and finite-cutoff conjugation preserves the inherited domain and boundary class. No outgoing physical boundary condition is selected. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

Inputs are the [complete weighted operator](weighted-quartic-core-operator.md), the [actual graph transfer](squeezed-quantum-core.md), the [configuration-deformation obstruction](quartic-compact-deformation-obstruction.md), and the [full outgoing packet](quartic-escape-maximal-domain.md). The companion [compact-weight domain note](quartic-compact-weight-domain.md) proves the exact domain and boundary-quotient statement used below. All 45 variables, the full Clifford module, and the inherited covariance remain present.

## Local generator

Write

$$
K=\frac12D^TGD+V_4(y)+F(y),\qquad
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right),
\tag{1}
$$

$$
J=\operatorname{sign}G,
\qquad y_+=(s,b),\quad y_-=(c,a),
\qquad d(y,\xi)=y^TJ\xi.
\tag{2}
$$

The real Hamilton flow of $d$ dilates $y_+$ and contracts $y_-$, with inverse actions on their momenta. Its complex-time linear flow gives the contour of batch 047. By the exact scalar symmetry already established there,

$$
V_4=V_+(y_+)+V_-(y_-)+V_{2,2}(y_+,y_-),
\qquad Jy\cdot\nabla V_4=4(V_+-V_-),
\tag{3}
$$

and $Jy\cdot\nabla F=F$ because $F=\mathcal F_1(s)+\mathcal F_r(b)$ is linear in $y_+$.

There is a useful activation which is exactly zero near a normal source without losing the kinetic sign. Set

$$
\rho^2=y^T|G|^{-1}y,
\qquad
a(\rho)=0\quad(\rho\le R_0),\qquad
a(\rho)=1\quad(\rho\ge2R_0),
\tag{4}
$$

where $a$ is smooth, nondecreasing, and takes values in $[0,1]$. Define

$$
g(y,\xi)=a(\rho)d(y,\xi),
\qquad v(y)=a(\rho)Jy.
\tag{5}
$$

Use $H_k=\partial_\xi k\cdot\partial_y-\partial_yk\cdot\partial_\xi$ for the scalar Hamilton field. Since $H_k\rho=d/\rho$,

$$
\boxed{
H_kg=a\left(\xi^T|G|\xi-4(V_+-V_-)\right)
+\frac{a'}{\rho}d^2,
\qquad k=\frac12\xi^TG\xi+V_4.
}
\tag{6}
$$

The source transition contributes a nonnegative term. On the full cone about the perpendicular minimum orbit used in batch 047, $V_+-V_-\le-c r^4$, where $r=|b|$. Thus (6) has a positive kinetic and quartic sign wherever $a>0$. There is no local sign obstruction from the negative-kinetic $c,a$ variables or from making the generator vanish near the source.

## Exact quantum commutator

The normal scale has Planck constant one. A Poisson-bracket calculation alone would therefore omit terms of the same physical order as $K$. Here those terms can be retained exactly.

On compact smooth sections define the symmetric first-order operator

$$
B=\frac12(v\cdot D+D\cdot v)
=-i\left(v\cdot\nabla+\frac12\operatorname{div}v\right).
\tag{7}
$$

The coefficient vector field is smooth and grows at most linearly, so its complete real flow supplies the unitary half-density group and the self-adjoint generator. Direct differentiation, with no semiclassical remainder, gives

$$
\boxed{
i[K,B]
=D^T M(y)D-4a(V_+-V_-)-aF
-\frac14\left(G:D^2\operatorname{div}v\right),
}
\tag{8}
$$

$$
M=\operatorname{sym}(Dv\,G)
=a|G|+\frac{a'}{\rho}(Jy)(Jy)^T\ge0.
\tag{9}
$$

For example, in one coordinate the kinetic identity is
$i[D^2/2,(vD+Dv)/2]=D v'D-v'''/4$; summing the constant-metric cross terms gives (8). The potential and full matrix term are multiplication operators, so their commutators are exactly $-v\cdot\nabla V_4$ and $-v\cdot\nabla F$. No simultaneous diagonalization of Clifford matrices is involved.

The last scalar term in (8) is supported in $R_0<\rho<2R_0$ and is bounded by $C R_0^{-2}$ when $a$ is a fixed function of $\rho/R_0$. Taking $R_0$ large enough absorbs the linear matrix norm into the negative quartic. Consequently every compact smooth test in the full escape cone satisfies

$$
\langle u,i[K,B]u\rangle
\ge c\int a(\rho)\left(|D_yu|^2+r^4|u|^2\right)dy
-C R_0^{-2}\|u\|^2.
\tag{10}
$$

The nonnegative rank-one derivative term in (9) can be retained as well. Beyond $2R_0$, (8) becomes the exact infinitesimal version of the constant-contour estimate. Both $B$ and its commutator preserve the compact symmetry covariance, canonical-conjugation sign, and half-return character because $G$, $J$, and $\rho$ do.

Equation (10) concerns the first-order operator (7), without an outer position or momentum cutoff. It must not be transferred unchanged to a compact phase-space cutoff: that modification has additional commutator terms.

## Physical lift and fast correction

Let $\epsilon=h^{1/3}$, and use the accepted real canonical chart after cubic cancellation. The normal scaling is

$$
Q=\epsilon y,\qquad P_{\rm n}=\epsilon^2\xi,
\qquad dQ\wedge dP_{\rm n}=h\,dy\wedge d\xi.
\tag{11}
$$

In that chart the scalar physical symbol has the form

$$
p=1+\tau+\epsilon^4 k_4(t,y,\xi)+O_R(\epsilon^5)
\tag{12}
$$

on each fixed bounded weighted normal phase set, with the usual bounded scaled base momenta. Its time average is $\overline k_4=\frac12\xi^TG\xi+V_4$. For the scalar symbol, a precise local escape generator is

$$
\mathscr G_h\circ\kappa
=h g(y,\xi)+h\epsilon g_1(t,y,\xi),
\tag{13}
$$

where the zero-average periodic function $g_1$ solves

$$
\partial_tg_1=H_{\overline k_4}g-H_{k_4(t)}g.
\tag{14}
$$

The right side has zero time average. Direct weighted differentiation gives

$$
H_p\mathscr G_h
=\epsilon^4H_{\overline k_4}g+O_R(\epsilon^5).
\tag{15}
$$

In particular the physical bracket has the desired sign to leading order in a fixed cone set. This uses the complete canonical lift of the fast pair. At a breathing turning point the linear $b$ frame is

$$
z_b=P_{{\rm n},b}/(2A),\qquad
\pi_b=-2A Q_b.
\tag{16}
$$

Thus the normal generator $Q_bP_{{\rm n},b}$ has the linear physical expression $-z_b\pi_b$ on that time slice. Its activation depends on physical momentum there. This is allowed for a phase-space deformation and explains how it evades the configuration-map obstruction. Freezing the physical fast variables in (16) would lose the quadratic fast-pair correction and would give the wrong physical energy bracket; (13) is pulled back by the complete chart instead.

The full operator version retains the matrix term and all normal quantum corrections. After the existing scalar and fermion orbit transports,

$$
\widetilde P_h
=1+\epsilon^3D_t+\epsilon^4K_4(t)+O_R(\epsilon^5).
\tag{17}
$$

For a fixed compact phase-space version $B_R$ of $B$, define a self-adjoint, zero-average periodic operator $B_{1,R}(t)$ by

$$
\partial_tB_{1,R}
=i[K-K_4(t),B_R],
\tag{18}
$$

Its average vanishes because $K=\langle K_4(t)\rangle$. Then

$$
i\epsilon^{-4}
[\widetilde P_h,B_R+\epsilon B_{1,R}(t)]
=i[K,B_R]+O_R(\epsilon)
\tag{19}
$$

on fixed smooth profiles. The derivative from $D_t$ cancels the entire oscillatory commutator. The primitive can be chosen with the inherited half-return covariance by uniqueness of its zero-average full-period solution. For a compact smooth Weyl symbol of $B_R$, its commutator with the polynomial differential operator $K_4(t)$ has a Schwartz kernel; hence $B_{1,R}$ is bounded and smoothing at fixed $R$.

## Actual bounded conjugation

The preceding generator can be quantized on the actual physical Hilbert space without assuming that the smooth canonical chart has a holomorphic extension. Let $T_h$ be the accepted compact graph FIO, include its scalar and matrix unitary transports, and conjugate the normal operators in (19) by the dilation (11). Sandwich by the fixed base and microlocal cutoffs of the existing transfer, and then by $T_h$ and $T_h^*$. The resulting operator $A_{h,R}$ is self-adjoint. For every fixed $R$,

$$
\|A_{h,R}\|\le C_R,
\qquad A_{h,R}:L^2_{\rm phys}\longrightarrow
\mathscr S_{\rm phys}
\quad(h>0).
\tag{20}
$$

The constants in the Schwartz map may depend on $h$. The uniform $L^2$ bound follows from unitary normal rescaling, boundedness of $B_R+\epsilon B_{1,R}$, and the fixed-cutoff FIO bound. All ingredients can be chosen equivariant. The fixed-profile FIO errors are $O(h^2)$, which become $O(\epsilon^2)$ after division by the normal energy scale $\epsilon^4$; the weighted operator remainder in (19) is $O_R(\epsilon)$. Thus this quantization realizes the local infinitesimal calculation on actual physical transferred profiles. It does not supply a growing-$R$ estimate.

Set

$$
C_{h,R}(\theta)=e^{-\theta A_{h,R}},\qquad
\mathcal T_h=\epsilon^{-4}(P_h-1),
\qquad
\mathcal T_{h,R}(\theta)=
C_{h,R}(\theta)\mathcal T_h C_{h,R}(\theta)^{-1}.
\tag{21}
$$

This is an entire bounded similarity, and is unitary when $\theta$ is purely imaginary. Its first real-$\theta$ derivative is

$$
\left.\partial_\theta\mathcal T_{h,R}(\theta)\right|_{0}
=[\mathcal T_h,A_{h,R}],
\tag{22}
$$

whose fixed-profile normal limit in (19) is $-i\,i[K,B_R]$. Thus a positive commutator gives the intended negative imaginary first variation. No conclusion for a fixed nonzero angle follows solely from that derivative in the cutoff transition.

The companion domain lemma gives

$$
D(\mathcal T_{h,R}(\theta))=D(\mathcal T_h),
\qquad
(\mathcal T_{h,R}(\theta)-z)^{-1}
=C_{h,R}(\theta)(\mathcal T_h-z)^{-1}C_{h,R}(\theta)^{-1}.
\tag{23}
$$

Hence this is a genuine global physical inverse at each fixed cutoff, with the explicit bound

$$
\boxed{
\|(\mathcal T_{h,R}(\theta)-z)^{-1}\|
\le \frac{e^{2|\operatorname{Re}\theta|C_R}}{|\operatorname{Im}z|}.
}
\tag{24}
$$

This estimate comes from the actual self-adjoint physical resolvent and the similarity norm, not from the location of the distorted spectrum. It is uniform in $h$ for fixed $R$, but does not give a bound uniform in an expanding normal cutoff.

For a prescribed finite family of compact actual physical sources one can even make the conjugation fix them exactly: replace $A_{h,R}$ by $(I-\Pi_h)A_{h,R}(I-\Pi_h)$, where $\Pi_h$ projects onto their finite-dimensional span. The sources are smooth compact vectors, so this remains self-adjoint and smoothing. The exactly fixed source matrix of the resolvent then equals the original physical one by (23). This algebraic refinement does not evaluate its limiting reflection term.

## Outer cutoff cost

A compact phase-space generator cannot retain the positive sign along the entire outgoing ray. This is visible before any physical approximation. On the exact full scalar minimum ray,

$$
y=r\omega,\qquad
\xi=\frac{2r^2}{\sqrt{21}}\omega,
\qquad
k=0,\qquad
\dot r=\frac{r^2}{\sqrt{21}},\qquad
d=\frac{2r^3}{\sqrt{21}}.
\tag{25}
$$

Take a smooth outer cutoff $\chi(r/L)$ equal to one at $r=L$ and zero at $r=2L$, and choose any momentum cutoff to be one along this ray segment. Its generator there is $g_L=\chi(r/L)d$. Direct differentiation gives

$$
H_kg_L=\frac{2r^4}{21}
\left(3\chi(r/L)+\frac rL\chi'(r/L)\right),
\tag{26}
$$

and therefore

$$
\boxed{
\int_{r=L}^{r=2L}H_kg_L\,dt
=g_L(2L)-g_L(L)
=-\frac{2L^3}{\sqrt{21}}.
}
\tag{27}
$$

The imaginary gain accumulated before the outer transition is undone there. No choice of the transition shape can make its bracket nonnegative everywhere. The full Clifford term is order $r$, so it cannot repair this principal order-$r^4$ sign. This uses a characteristic ray to test a full symbol, not a proposed quantum restriction to the ray.

The same integral principle holds for an actual physical generator: along an exact trajectory, $\int H_p\mathscr G_h\,dt$ is the endpoint difference of $\mathscr G_h$. The established [local physical escape](nonlinear-mixed-polarization.md#exact-local-escape-from-the-averaged-saddle) reaches a fixed small outer tube from the shrinking inner tube. If a generator positive on that leg is cut back to zero before that exit, a negative bracket contribution must occur. This fact does not require a theorem about eventual global scattering. The [exact valley turnaround](nonlinear-valley-turnaround.md) additionally prevents identifying local escape with one-way physical flight to infinity; it supplies no uniform return time for the present quantum scaling.

## Boundary and expanding scale

At every finite cutoff, the stronger conclusion is the companion identity

$$
C_{R}(\theta)u-u\in D(K_{\min}),
\qquad u\in D(K_{\max}).
\tag{28}
$$

Thus compact phase-space conjugation acts as the identity on $D(K_{\max})/D(K_{\min})$. An imaginary commutator in the interior has not removed or selected a normal boundary class.

On an escape shell of radius $R$, the natural normal momentum is $R^2$, so the generator has size $R^3$. The companion note proves the corresponding exponential condition-number growth for compact symbols agreeing with signed dilation on outgoing and incoming shell neighborhoods. This growth is a property of the similarity; it is not a lower bound on the distorted resolvent itself. It does show why (24), combined only with the current polynomial physical transfer errors, cannot deliver an expanding-cutoff uniform inverse at a fixed angle. A possible shrinking angle with $|\theta|R^3=O(\log(1/h))$ would avoid an immediate exponential amplification of power remainders, but loses the fixed local dissipative constant and still needs a boundary-selection argument.

An FBI formulation does not bypass this finite-cutoff issue. In the usual weighted holomorphic representation, a compact bounded change of the weight gives the same function space with equivalent norms for each fixed $h$; the equivalence need not be uniform as $h\to0$. Sjöstrand states this explicitly in [*Lectures on resonances*, §12.3, printed pp. 142–143](https://sjostrand.perso.math.cnrs.fr/Coursgbg.pdf). His escape-contour estimate in §12.5 uses a global nontrapping sign and a noncompact dilation at infinity. Those hypotheses have not been proved for this BFSS core. Applying that theorem to the local sign (10) would omit the transition (27).

The result is therefore an actual fixed-cutoff physical conjugation with a controlled inverse, and a precise obstruction to using its local damping as outgoing boundary selection. A successful singular limit must control the outer negative contribution or the physical return, prove the required distorted inverse bound on the actual domain, and justify convergence of that domain. No arbitrary normal extension has been introduced to fill those gaps.
