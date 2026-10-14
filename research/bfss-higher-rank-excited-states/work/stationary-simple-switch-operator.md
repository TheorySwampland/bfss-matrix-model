# Stationary simple-switch operator

Date: 2026-10-14. Batch: 044. Status: a canonical-graph and uniform partial-interval estimate for an actual positive-root simple switch, and its application to the two separated pair transfers on the fixed off-symmetric source lobes. With the existing full-resonance division and matched cubic endpoints, the localized retained $D220\to P004$ operator is $h^3$ times an order-zero switching Fourier integral operator, with an $O(h^{7/2})$ remainder. The physical lifting and fixed-profile detector are recorded separately. No unfiltered secondary observation of the entire original stationary field or global outgoing radiation theorem is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The algebraic inputs are the selected row and full decorated tensor of [the stationary higher-pair transfer](stationary-higher-pair-transfer.md), together with the full-resonance third-order division in [the preceding transfer-bound reduction](stationary-equilateral-transfer-bound.md#resonance-cancellation). No Clifford coefficient is recomputed here. The actual event geometry is [the force-separated higher-pair geometry](stationary-separated-higher-pair-geometry.md). All constants below may depend on the fixed large speed, fixed nonzero shape width, and chosen compact phase neighborhoods.

## Localized retained statement

Retain the entire neutral occupation-four cluster

$$
A=(4,0,0),\quad B=(0,4,0),\quad D=(2,2,0),
\quad M_1=(0,2,2),\quad M_2=(2,0,2),\quad P=(0,0,4),
\tag{1}
$$

with every decoration and the full Cartan module. Its order-$h$ coefficient preserves occupations and is included in the exact diagonal reference. Its interoccupation Hamiltonian starts at $h^2B_2$. The actual finite-band expansion and compact phase localization are those of [the higher-pair comparison](higher-pair-local-comparison.md#resonant-path), now reduced at fixed energy to the positive physical flux equation.

Choose fixed incoming and outgoing nonglancing sections. On the incoming section, let $Q_{D,h}$ be a bounded compact phase cutoff supported in a sufficiently small neighborhood of the propagated source Lagrangian over

$$
\epsilon/4<|C|<3\epsilon/4,
\qquad \epsilon>0\text{ fixed}.
\tag{2}
$$

It equals the identity microlocally on the leading isolated $D$ family. Its output has every required fixed semiclassical graph norm bounded by its input $L^2$ norm. The finite phase neighborhood is chosen after the speed and $\epsilon$, so that the strict crossing order proved below persists on it. The outgoing cutoff contains the two actual switched images and the selected fast type $(3,0,0)$, with its complete Cartan coefficient. Both original cubic endpoint maps are included.

For this isolated, localized secondary operator,

$$
\boxed{
\mathscr T_{PD,h}Q_{D,h}
=h^3\mathcal C_h+\mathcal R_h,
\qquad
\|\mathcal C_h\|_{2\to2}\le C,
\qquad \|\mathcal R_h\|_{2\to2}\le Ch^{7/2}.}
\tag{3}
$$

Here $\mathcal C_h$ is the sum of the actual ordered two-switch canonical-graph operators on the two source lobes, with their transported tensors. It is not the symmetric tensor times a universal scalar phase over the whole neighborhood. The norm consequence is

$$
\boxed{\|\mathscr T_{PD,h}Q_{D,h}\|_{2\to2}\le Ch^3.}
\tag{4}
$$

The cutoff is part of this statement. No weighted packet assumption is imposed on an $L^2$ error before application of $Q_{D,h}$.

## Scalar root

Write the common scalar principal Hamiltonians as $H_j=K+V_j$. In local coordinates $(s,y)$, the scalar normal pencil is

$$
H_j=\frac12a p_s^2+b p_s+c+V_j,
\qquad H_j=E,
\qquad v_j=a p_j+b>v_0>0.
\tag{5}
$$

The functions $a,b,c$ retain the full metric and tangential momentum. Put $\Delta=V_j-V_k$. The exact root identity is

$$
p_k-p_j=\frac{2\Delta}{v_j+v_k}.
\tag{6}
$$

At a configuration crossing $\Delta=0$, the roots and velocities agree. In particular, $\partial_\eta(p_k-p_j)=0$ there. The normal root construction only uses the positive velocities; it does not invert the difference of two resonant occupation energies.

Suppose the physical crossing slope is uniformly nonzero:

$$
\beta=H_k\Delta\ne0.
\tag{7}
$$

Choose a spatial crossing coordinate $\theta=\varepsilon\Delta$, where $\varepsilon=\operatorname{sgn}\beta$. Then the normal physical velocity is $H_k\theta=|\beta|>0$ at the crossing. Equation (6), expressed in these coordinates, becomes

$$
p_k-p_j=\theta g(\theta,y,\eta),
\qquad g(0,y,\eta)=\beta(y,\eta)^{-1}.
\tag{8}
$$

All tangential phase derivatives of the root difference vanish at $\theta=0$. This stronger adapted-coordinate fact will control both the canonical relation and operator norms.

## Switching graph

The reduced scalar Hamiltonian is $k_j=-p_j$. Let $\kappa_j(\theta_2,\theta_1)$ be its tangential canonical flow. The first-action family has canonical map

$$
\kappa(\theta)=
\kappa_j(\theta_+,\theta)\circ
\kappa_k(\theta,\theta_-).
\tag{9}
$$

Equation (8) implies equality of the two tangential Hamilton fields on the crossing section. Thus $\partial_\theta\kappa(0)=0$. In a local phase chart the first-action phase satisfies

$$
\Phi(\theta;y,\eta)
=\Phi(0;y,\eta)+\frac{\theta^2}{2\beta(y,\eta)}+O(\theta^3).
\tag{10}
$$

Its integration-variable Hessian is uniformly nonzero. Eliminating $\theta$ by stationary phase leaves the canonical graph

$$
\boxed{\kappa_{jk}
=\kappa_j(\theta_+,0)\circ\kappa_k(0,\theta_-).}
\tag{11}
$$

This is a graph in phase space; a spatial caustic merely changes its phase chart. The incoming flow reaches the configuration crossing once, and the reverse outgoing flow reaches the same crossing once. Their normal velocities agree at the crossing, so the inverse map is the reverse switched flow. The stationary reduced action supplies its symplecticity.

One can also see the graph without changing the original section coordinate: the event time is a smooth function of the initial phase point by transversality. Variation through the event has a rank-one saltation term proportional to $Jd\Delta\otimes d\Delta$, whose determinant is one because $d\Delta(Jd\Delta)=0$. The spatial coordinate (8) avoids carrying that term explicitly.

## One-switch norm

Let $U_j$ denote the exact diagonal positive-flux propagator, including its full matrix internal evolution and diagonal lower-order corrections. For an order-$h^2$ Hamiltonian pair vertex $B_{jk}$, the positive-flux equation gives the first action

$$
-ih\int U_j(\theta_+,\theta)
B_{jk}^{\rm fl}(\theta)
U_k(\theta,\theta_-)\,d\theta,
\qquad
B_{jk}^{\rm fl}(0)=B_{jk}(0)/|\beta|.
\tag{12}
$$

The vertex in (12) includes a smooth crossing cutoff supported strictly away from both normal endpoints, equal to one near $\theta=0$, with fixed compact phase support and fixed smooth symbol bounds. Parameter-dependent stationary phase in (10) yields

$$
\boxed{
\mathscr T_{jk,h}^{(1)}
=h^{3/2}\mathcal F_{jk,h}+O_{2\to2}(h^{5/2}),
\qquad \|\mathcal F_{jk,h}\|_{2\to2}\le C.}
\tag{13}
$$

For a direct operator description, factor $U_j(\theta_+,0)$ and $U_k(0,\theta_-)$ outside the integral. The middle stationary canonical map is the identity by (8); its leading result is a bounded order-zero tangential pseudodifferential operator. Reattaching the two diagonal propagators gives (11) and its $L^2$ bound. A finite phase-chart partition handles spatial caustics.

The smooth normal cutoff matters for the remainder in (13). A first action with bare finite normal endpoints generally also has an $O(h^2)$ nonstationary boundary term. That term belongs to the matched nonresonant endpoint piece and is removed by its prescribed endpoint identification; it is not part of the $O(h^{5/2})$ crossing remainder.

In physical Hamilton time, the leading transported fiber tensor is

$$
\boxed{
-i\sqrt{\frac{2\pi}{|\beta|}}
e^{i\pi\operatorname{sgn}\beta/4}B_{jk}.}
\tag{14}
$$

Indeed in any original normal coordinate the phase curvature is $\beta/v^2$, while the flux vertex is $B/v$. Their velocity factors cancel. The full Cauchy normalization is essential to (14).

## Uniform partial interval

The same crossing has a bound independent of the integration endpoints:

$$
\boxed{
\left\|\int_a^b U_j(\theta_+,\theta)
B^{\rm fl}_{jk}(\theta)
U_k(\theta,\theta_-)\,d\theta\right\|_{2\to2}
\le C\sqrt h.}
\tag{15}
$$

The endpoints $a,b$ in (15) are constant values of the adapted spatial coordinate $\theta$. In each local crossing window the full finite matrix Dyson expansion is performed in this $\theta$ evolution, before patching its complete Cauchy propagators to the neighboring windows. Thus (15) is not being applied to phase-dependent limits obtained by rewriting an original-$s$ interval. Patching uses the bounded complete positive-flux section identifications, including both physical Cauchy rows.

On $|\theta|\le\sqrt h$, this follows from interval length, bounded vertices and unitary diagonal evolution. For a dyadic outer band $|\theta|\asymp d\ge\sqrt h$, divide the principal root gap and let $S_d$ be the tangential quantization of the cutoff vertex divided by $\theta g$. Its tangential symbol seminorms are $O(d^{-1})$, while its normal derivative is $O(d^{-2})$. Tangential differentiation introduces no further inverse $\theta$, since $\theta$ is itself the configuration coordinate. With the complete diagonal generators $K_j$, symbolic composition gives

$$
K_jS_d-S_dK_k=B_d+hR_d,
\qquad \|R_d\|\le Cd^{-1}.
\tag{16}
$$

The exact derivative of $U_j(\theta_+,\theta)S_dU_k(\theta,\theta_-)$ turns (16) into an operator integration by parts. Boundary terms cost $Ch/d$, and the derivative and remainder integrals over a band of length $O(d)$ cost the same amount. The estimate also holds when either endpoint cuts the band. Summing $h/d$ over its dyadic values gives $C\sqrt h$, proving (15).

For a nonresonant edge with a fixed lower gap, the same argument gives $O(h)$ instead. Equation (15) is a statement about complete operators and arbitrary $L^2$ inputs; it is not a stationary-phase estimate for only one prepared vector.

It does not by itself give an $O(h)$ bound for an ordered two-time integral with coincident crossings. Taking a norm after the inner integration loses the second oscillatory gain. The separated geometry below is what permits the two minimal switches to be composed as complete one-switch operators.

## Actual separated event

Use center coordinates $(-ae,xe+zu,ae)$, with

$$
s=2a,\qquad r_{12}=\sqrt{(a+x)^2+z^2},
\qquad r_{23}=\sqrt{(a-x)^2+z^2}.
\tag{17}
$$

The actual reduced kinetic energy is

$$
K=\frac{p_a^2}{4}+\frac34(p_x^2+p_z^2)
+\frac{(xp_z-zp_x)^2}{4a^2}.
\tag{18}
$$

The final term must be kept when $x\ne0$. The four relevant potentials are

$$
V_D=2r_{12}+2r_{23},\quad
V_{M_1}=2r_{23}+2s,\quad
V_{M_2}=2r_{12}+2s,\quad V_P=4s.
\tag{19}
$$

The elementary gaps are $\Delta_{12}=2(s-r_{12})$ and $\Delta_{23}=2(s-r_{23})$. Their physical slopes are $\beta_i=2(\dot s-\dot r_i)$. At a switch, common kinetic energy makes the normal velocity and this instantaneous slope the same on both branches.

The force-separation calculation is necessary here. Fixed $C\ne0$ alone does not split the free encounter. In free Jacobi variables,

$$
Q(t)=Re-\frac CR\varrho t\,u,
\qquad Y(t)=Ce+\varrho t\,u.
\tag{20}
$$

At $\varrho t=R$, one has $Q\cdot Y=0$ and $|Q|=|Y|$, so all three lengths are equal for every $C$. A frozen-axis argument would give the wrong event order and separation scale.

The [actual $D$-force calculation](stationary-separated-higher-pair-geometry.md) instead gives, for contact coordinates $A=a_0$, $X=x_0$ and large fixed speed $w$,

$$
\begin{aligned}
x_{\rm body,*}
&=\frac{XA}{w^2}c_*+O(Xw^{-4})+O(X^3w^{-2}),\\
t_{23}-t_{12}
&=\frac{2XA}{\sqrt3w^3}c_*
+\text{smaller terms},\\
c_*&=22-\frac{29}{\sqrt3}\operatorname{arsinh}\sqrt3<0.
\end{aligned}
\tag{21}
$$

Thus $X>0$ uses $D\to M_2\to P$, while $X<0$ uses $D\to M_1\to P$. Their time separation is bounded below by a positive constant of order $\epsilon/w^3$ on the fixed source lobes. The force change after the first switch affects the second hitting time only at $O(X^2w^{-7})$. The elementary slopes remain nonzero, $-\sqrt3w+O(w^{-1})+O(Xw)$.

The short-root equality is also kept. Its free leading crossing slope is proportional to $Xw$, nonzero on (2), and the force correction preserves transversality for the fixed sufficiently large speed. It can support additional retained transitions; it is not discarded. By the strict long-crossing separation and continuity, choose fixed crossing neighborhoods and a sufficiently thin fixed phase neighborhood of the actual source Lagrangian. All elementary pair-transfer resonances in that neighborhood are simple, and the two long transfers have the stated strict order. The constants can grow as $\epsilon\downarrow0$ or as the source neighborhood approaches a coincident event. Neither limit is taken in (3).

## Composition and other history

On each source lobe, partition the retained evolution at fixed sections between the two ordered long-transfer neighborhoods. Within a simple root-pair window use its adapted spatial coordinate $\theta$ for the entire local matrix equation. All resonant pair-transfer edges in that window have principal gap a nonzero constant multiple of $\theta$; the other pair-transfer edges have a fixed nonzero gap there. Thus the partial-interval lemma applies to every resonant outermost edge of that window in one common evolution variable. Outside its allowed resonance windows, remove only uniformly nonresonant off-diagonal entries through the required order, with their induced endpoint transformations retained. Every resonant occupation and decoration remains present. The two minimal histories are exactly the two paths through $M_1,M_2$, and only the chronologically allowed one contributes a stationary two-switch graph on each lobe.

Equation (13) applies separately at each event, with bounded diagonal propagation between them. Their product has norm $O(h^3)$ and leading canonical graph equal to the actual broken flow. Its tensor is the product of (14), with the complete intermediate internal transport. Since both elementary slopes have the same sign, there is no opposite-sign Fresnel corner in this separated construction.

The full remainder requires more than a raw third-order Dyson bound. In the diagonal interaction picture each order-$h^2$ Hamiltonian edge has generator size $h$. An ordered word with three such edges has raw size $h^3$, which would be insufficient to identify the leading coefficient. On a fixed crossing window use (15) for its outermost transition integral, whose endpoint may be the next insertion time. The remaining bounded time integrals and diagonal unitaries are outside that integral. This supplies one extra $\sqrt h$, giving $O(h^{7/2})$. Finite partitions through the separated crossing windows preserve the bound; nonresonant pieces gain $h$ instead. If a word has no resonance in a window, the latter estimate applies directly. This use of (15) keeps its vertex symbol bounds uniform: other insertions remain outside the integrated outermost edge rather than being differentiated inside its amplitude. Higher words have an additional raw factor of $h$, so the norm-convergent Duhamel remainder is also $O(h^{7/2})$.

The dangerous direct order-$h^3$ $D\to P$ block is handled before this count. The established actual full-resonance cancellation is

$$
b_{3,PD}=\Delta_{PD}L_{PD},
\qquad \Delta_{PD}=V_P-V_D.
\tag{22}
$$

A smooth order-$h^3$ retained change of frame removes (22). In the fixed-energy root equation the corresponding root difference has the same zero and a nonvanishing smooth quotient, so the same division is valid. Transport, internal, tangential Weyl and conormal derivatives move its residual to order $h^4$. The induced cubic endpoint transformation is included in the original source/detector identification. Dropping it would leave an order-$h^3$ boundary term.

The resulting direct order-$h^4$ edge contributes $O(h^{7/2})$ by (15). A word with one order-$h^3$ and one order-$h^2$ edge has raw size $h^3$ and at least one simple or nonresonant outer edge, giving the same improved bound. Diagonal terms are retained exactly. The selected neighborhood zero onto the two fast $(3,0,0)$ target copies is retained, but no false full-block neighborhood zero is substituted for (22).

These estimates prove (3) on the fixed phase-localized source space. They rely on the actual fixed event separation in (21), not on a uniform theorem through the simultaneous-crossing limit.

## Reverse detector and physical use

Let $V_{P,h}$ be an isometric fixed-profile outgoing detector embedding with compact phase support in the actual switched image. It may include the complete finite magnetic multiplet. From (4),

$$
\boxed{
\|Q_{D,h}^*\mathscr T_{PD,h}^*V_{P,h}\|\le Ch^3.}
\tag{23}
$$

Therefore every incoming $L^2$ error satisfies

$$
\|V_{P,h}^*\mathscr T_{PD,h}Q_{D,h}e_{D,h}\|
\le Ch^3\|e_{D,h}\|.
\tag{24}
$$

In particular, the old isolated $D$ remainder $O(h^{11/8})$ contributes $O(h^{35/8})=o(h^{13/3})$. No weighted packet seminorm of that error is required. A fixed smooth shape profile is propagated as a Lagrangian half-density by the order-zero graph operator. There is no extra $h^{1/2}$ overlap loss from projecting a two-dimensional fixed profile onto one shrinking coherent packet.

For the leading isolated contact column $h^{4/3}g_\epsilon\mathsf K_E$, equation (3) gives the secondary column

$$
h^{13/3}\mathcal C_h[g_\epsilon\mathsf K_E]
+O(h^{35/8})+O(h^{29/6}).
\tag{25}
$$

The nonzero tensor and its large-speed internal continuation are established in the higher-pair note. The actual fixed-profile normalization uses the Gram of the complete image $\mathcal C_h[g_\epsilon\mathsf K_E]$. The [higher-pair detector](stationary-higher-pair-detector.md) works on the positive-$C$ fundamental quotient chart and then applies the physical Weyl extension, so the two displayed lobes represent one compatible profile. It proves positivity for the resulting one-branch image and supplies its exact Gram normalization. A single central tensor is not substituted for that image over the whole support.

Finally the physical order-four reconstruction must be used with both Cauchy rows and the same cubic retained endpoint gauge. Its residual is $O(h^5)$ on the uniformly graph-bounded localized source class. The exact local correction has complete Cauchy size $O(h^{7/2})$, so it preserves (3)--(4) at the displayed precision. This lifting is treated by the physical companion; an exactly unchanged complete incoming pair is not a consequence of the local correction. The present estimate concerns the isolated, phase-localized $D$ input. It neither suppresses other incoming occupations in the original field nor proves that the resulting higher-pair Cauchy datum has nonzero global radiation.
