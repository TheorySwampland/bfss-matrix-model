# Half-integral binary interface

Date: 2026-10-14. Batch: 031. Status: finite-interface continuation of the directly normalized fixed-type packet, including its momentum-dependent endpoint transformation. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The endpoint induction is adapted below; the regular pair-crossing and exact-child identification use [the finite binary overlap](short-packet-binary-overlap.md). No infinite-time BFSS comparison is asserted.

Batch 032 continuation: [effective binary propagation](binary-effective-propagation.md) now places the same complete-state observation in a normalized physical absolutely continuous detector, in both signs. It uses an adjusted asymptotic coefficient, a local endpoint correction and an actual Cook error $O(h^2)$. The finite-interface argument below supplies its input; stationary radiation injectivity remains open.

## Result

Use the exactly normalized physical incoming multiplet $\psi_{-,h}^{\epsilon}(v)$ of [the half-integral crossing packet](half-integral-crossing-packet.md), with

$$
\lambda_*=(9/2,9/2,9/2,1/2),\qquad
\epsilon=\pm1,\qquad \|v\|=1,\qquad
\rho=h^{3/10}.
$$

Let $\nu>0$ be the **mass-normalized** normal momentum radius, sufficiently large but fixed. Put

$$
T_0=\frac12,\qquad
c_\nu=-\frac{3i}{4}\sqrt{\frac72}\,
3^{-1/6}\Gamma(1/3)
\left(\frac32\nu^2\right)^{-1/3},
\qquad
\Psi_h^\epsilon(T_0;v)
=e^{-i(T_0+\rho)H_h^{\rm BFSS}/h}\psi_{-,h}^{\epsilon}(v).
\tag{1}
$$

There is a normalized joint child–outer coefficient $f_h^\epsilon(v)$, retaining the complete SU(2) child spectrum and the transported slow/internal profile, whose normalized leading nested binary embedding $\zeta_h^\epsilon(v)$ satisfies

$$
\boxed{
\left\langle\zeta_h^\epsilon(v),\Psi_h^\epsilon(T_0;v)\right\rangle
=c_\nu h^{4/3}+O(h^{7/5}).
}
\tag{2}
$$

The coefficient and its embedding have exactly the same ordinary type and physical conjugation sign as the incoming multiplet. Their outer support is outgoing at $T_0$; their only leading fast excitation is internal to the child, and the two cross-block roots are in their vacuum. A fixed smooth filter on the **exact** child Hamiltonian is included. All estimates are direct normalized estimates in the fixed multiplicity space and its isometric physical lift.

The detector in (2) is defined by transport of the selected long-pair profile. The full crossing state is retained on the right side. The background estimate below is what permits replacing a reconstructed regular detector by the leading binary embedding with an $O(h)$ norm error.

## Endpoint state

Use $M,N,W,S,A,R,E,D_h$ from the local theorem. In the Fourier-dressed frame at $t=\rho$, set

$$
u_h^\epsilon=V_h^d(\rho,-\rho)D_h(-\rho,0)
\Psi_{\rm in,h}^\epsilon,
\qquad
q_h^\epsilon=D_{P,h}(\rho,0)\Psi_{\rm out,h}^\epsilon.
\tag{3}
$$

The local theorem gives

$$
\langle q_h^\epsilon,u_h^\epsilon\rangle
=c_\nu h^{4/3}+O(h^{7/5}).
\tag{4}
$$

Before taking the selected compression, its reducing-space argument also gives

$$
\boxed{
\|Nu_h^\epsilon\|
\le C\bigl(\sqrt h\rho+\rho^3+h\rho
+\sqrt h\rho^3+h\rho^2+h^{3/2}\rho\bigr)
=O(h^{4/5}).
}
\tag{5}
$$

The term $\rho^3$ is the additional first action of the occupation-diagonal Fourier correction $K_W=O(t^2)$. Its exponent $9/10$ is larger than the leading $4/5$. The $D$ part of $M$ remains in the evolution. For the coarse background estimate below, (5) already bounds every $P$ or exceptional component sufficiently; no sharper uncomputed coefficient in another $P$ decoration is needed.

## Shrinking endpoint

The outgoing tube is a tube about the entire covariant ray graph $x=X_T(t,p)$, with normal $p$ in a fixed annulus. Tangential and graph-normal packet width is $\sqrt h$, whereas the tube radius is a fixed small multiple of $t$. For $t\ge\rho$, the main $P$–$T,D$ gaps have magnitude at least $ct^2$. The normal angular kinetic term and the ordered scalar axis kinetic term remain in their exact Cartesian differential realization; neither is divided separately by a principal gap.

Only the main-cluster gaps are inverted. In particular, no estimate $|V_P-V_{(4,0,0)}|\gtrsim t^2$ is assumed on this packet: axial fluctuations can invalidate it.

Write $G_1$ for the first anti-Hermitian main $P$ diagonalizing generator,

$$
(G_1)_{jP}=-\frac{A_{jP}}{V_j-V_P},
\qquad j=T,D.
\tag{6}
$$

The protected numerator is zero on the source ray graph, and has the local form

$$
A_{MP}=O(t^2d+td^2+d^3),
\tag{7}
$$

where $d$ denotes displacement from that graph. Consequently, on the outgoing $t$-tube,

$$
G_1=O(t^{-1}),\qquad
MG_1P=O(d),\qquad
\partial_x(MG_1P)=O(1),\qquad
\partial_x^2(MG_1P)=O(t^{-1}).
\tag{8}
$$

The coefficient notation includes its smooth momentum dependence. The $P$ and $T$ scalar reference positions differ by $O(t^3)$, so the endpoint shell satisfies $d=O_{\rm wt}(\sqrt h+t^3)$. Weyl ordering contributes at most $O(h/t)$, giving

$$
\|M G_1^wq_h^\epsilon\|
\le C(\sqrt h+t^3+h/t)=O(\sqrt h)
\quad\text{at }t=\rho.
\tag{9}
$$

This is a direct weighted estimate on the shell. Its finite angular derivatives are included in the Weyl estimate; the protected angular derivative cannot be replaced by an unrestricted $t^{-1}$ generator bound.

### Transport correction

The generator in (6) depends on normal momentum, so its protected transport need not vanish at the central phase point. This is the new distinction from the position-independent ray preparation.

Write

$$
MG_1P=g(t,y,p),\qquad y=x-X_T(t,p).
$$

At fixed $y$, the protected Taylor bounds give $g=O(|y|)$, $g_y=O(1)$, $g_t=O(|y|/t)$ and $g_p=O(|y|)$, on a fixed annulus. Since $D_pX_T=O(t)$ in the normal position coordinates,

$$
\partial_p(MG_1P)
=g_p-(D_pX_T)^Tg_y=O(|y|+t).
\tag{10}
$$

The time derivative and first Weyl commutator enter through the average principal Hamilton field of the two occupations,

$$
-i(\partial_t+X_{\overline H})G_1,
\qquad
\overline H=(H_P^{\rm sc}+H_j^{\rm sc})/2.
\tag{11}
$$

Both scalar occupations have the same position velocity at a common phase point. Their normal forces differ by $O(t)$; multiplying this difference by the central momentum derivative $O(t)$ in (10) gives an $O(t^2)$ central transport term. The common longitudinal motion is included in $X_T$, and the exact scalar axis kinetic term is included in $X_{\overline H}$. Using the initial rather than instantaneous momentum label changes the central protected generator by $O(t^3)$ and its transport by $O(t^2)$, within the same estimate. The normalized fluctuation contributes $O(\sqrt h/t)$. Thus the protected transport after the second gap division is bounded by

$$
O(1+\sqrt h\,t^{-3}).
\tag{12}
$$

There is no use of a vanishing central transport identity that would fail for the Fourier preparation.

### Fourier correction

The first genuine Weyl correction of the ray unitary is

$$
K_W=\sum_i(\partial_{q_i}H_0^{\rm sc})
iW^*\partial_{p_i}W=O(t^2),
\tag{13}
$$

and preserves occupation. The new second-order corrections containing $\partial_pW$ or $\partial_pS$ are $O(t)$ on the localized graphs and vanish at contact. In the second outgoing homological equation these terms contribute at most

$$
\frac{K_WG_1}{\delta}=O(t^{-1}),\qquad
\frac{E_{\rm new}}{\delta}=O(t^{-1}),
\tag{14}
$$

where $\delta\asymp t^2$. The original bounded second coefficient gives $O(t^{-2})$, and the original $O(\sqrt h)$ diagonal fluctuation followed by the unrestricted first generator gives $O(\sqrt h\,t^{-3})$. Equations (12)–(14) therefore preserve the second-step estimate

$$
\|MG_2^wq_h^\epsilon\|
\le C(t^{-2}+\sqrt h\,t^{-3}).
\tag{15}
$$

The same symbol induction now closes. A transport derivative followed by one main gap inverse costs at most $t^{-3}$. A differentiated fluctuation losing its $\sqrt h$ factor carries an additional Weyl power of $h$, which fits the next order. The smooth annular momentum derivatives of $W,S$ add no inverse power of $t$ beyond this count. Products involving (13) improve the deterministic power. Hence

$$
G_n=O(t^{-(3n-2)}),\qquad
\|MG_n^wq_h^\epsilon\|
\le C\left(t^{-(3n-4)}
+\sqrt h\,t^{-(3n-3)}\right),\quad n\ge2.
\tag{16}
$$

Unitarizing products obey the same or better bounds. Nested cutoffs in the rescaled ray tube have arbitrary prescribed precision because $\sqrt h/\rho\to0$. Momentum-direction derivatives of the fixed angular coefficient are bounded, and the ordinary-type lift is isometric; these cutoff bounds do not involve a projection norm.

Let $\mathcal V_h(t)$ be the resulting microlocal unitary. Ten steps give

$$
\begin{aligned}
\|(\mathcal V_h(\rho)-1)q_h^\epsilon\|
&\le C h/\rho,\\
\|M(\mathcal V_h(\rho)-1)q_h^\epsilon\|
&\le C\left(h\sqrt h+\frac{h^2}{\rho^2}
+\frac{h^2\sqrt h}{\rho^3}\right)
=O(h^{7/5}),\\
\text{integrated main residual}
&\le C h^{10}\rho^{-28}=O(h^{8/5}).
\end{aligned}
\tag{17}
$$

Successive displayed corrections gain $h/\rho^3=h^{1/10}$. The localized $O(h^3)$ defect of the actual finite-band operator contributes separately $O(h^2)$ on the fixed continuation interval.

The exceptional support argument also survives. The canonical second coefficient from $P$ to either four-on-one-short-root occupation is zero by the external-field count in [the finite overlap](short-packet-binary-overlap.md#endpoint-estimate). Fourier conjugation is occupation diagonal at leading order, its scalar Weyl correction is occupation diagonal, and every main–exceptional first coefficient is zero. Thus it creates no new second-order $P$–exceptional edge. Subsequent main transformations can generate an edge only at $O(h^3/t)$, with integrated effect $O(h^2|\log\rho|)$. No exceptional denominator is used.

Finally, (5) and (17) imply

$$
\begin{aligned}
\big|\langle\mathcal V_h(\rho)q_h^\epsilon,u_h^\epsilon\rangle
-\langle q_h^\epsilon,u_h^\epsilon\rangle\big|
&\le \|M(\mathcal V_h-1)q_h^\epsilon\|
+\|(\mathcal V_h-1)q_h^\epsilon\|\,\|Nu_h^\epsilon\|\\
&=O(h^{7/5})+O(h^{3/2}).
\end{aligned}
\tag{18}
$$

All these formulas are in the Fourier-dressed frame. The exact endpoint factor $W(\rho,hD_q)e^{hS(\rho,hD_q)}$ is restored on both sides before physical reconstruction. Its $h\rho$ boundary term is retained, as in the local theorem.

## Regular continuation

For comparison with the bend convention, put $b=\sqrt{3/2}\,\nu$. The family of outgoing $P$ centers is the rotation orbit of

$$
a_P(t)=1-t^2,\qquad z_P(t)=bt,
\qquad 0\le t\le T_0.
\tag{19}
$$

The full fixed-type state is concentrated near this phase-space orbit, not near a single Cartesian point. Every root length, principal gap and crossing time used below depends only on the shape and hence is constant on the orbit. The normalized shape and normal-shell moment bounds give width $\sqrt h$ in the directions transverse to it. The exact scalar angular operator and finite connection are retained throughout.

The only additional principal crossings of the $P$ ray before the binary interface are with the two short-pair occupations at

$$
r=s,\qquad s=2a_P,\qquad r=\sqrt{a_P^2+z_P^2}.
$$

The first pair-transfer coefficient is zero by root support. The remaining transfer starts at order $h^2$. Since $r/s$ is strictly increasing, use the same transverse window $|t-t_c|\le2h^{2/5}$ as in [the regular continuation](short-packet-binary-overlap.md#regular-continuation). The radial momentum-shell variation and the tangential fluctuations change the gap by $O(\sqrt h)$, smaller than this window. Uniformly on the full rotation orbit, the inside-window Duhamel error is $O(h^{7/5})$ and the outside-window diagonalization error is $O(h^{8/5})$. Both short-pair occupations are retained together, and their mutual gap is never inverted.

The initial three designated-long-root Weyl charts need not stay disjoint after rotation: their configuration sheets meet at the equilateral shape. Before entering the window, use the full retained three-pair bundle, including the pair occupations $(2,0,0)$, $(0,2,0)$ and $(0,0,2)$ and the complete finite Weyl action. The earlier contact normal form is used only where its eliminated occupations remain separated. At equal principal energy the three root-occupation fibers are still orthogonal Fock summands. Their covariant phase-space sheets are additionally distinguished by the momentum data of the transverse crossing. Thus the originally normalized multiplet continues through the window in this Weyl-saturated bundle, with no repeated projection or sheetwise renormalization. Fiber norms add across the orthogonal occupation summands even when their configuration supports meet. The state and detector carry the same finite Weyl action, so its phases cancel in their overlap. The $h^2$ transfer is already included in the window estimate, and cannot cause an uncontrolled normalization loss. After crossing, the designated internal root is strictly shortest and the corresponding binary charts separate again.

The remaining regular continuation and the second-order physical reconstruction are equivariant. They consequently give a normalized reconstructed detector $d_h^\epsilon(T_0;v)$ with one transported regular $P$ coefficient at the interface and

$$
\langle d_h^\epsilon(T_0;v),\Psi_h^\epsilon(T_0;v)\rangle
=c_\nu h^{4/3}+O(h^{7/5}).
\tag{20}
$$

All filters and collar cutoffs may depend on invariant shape variables. The fixed-time reconstruction error is $O(h^2)$ on these directly normalized graphs. Internal matrix transport changes the coefficient and may correlate its slow variables; it preserves the ordinary type and physical sign. No return to a prescribed product Gaussian is assumed.

## Radial background

The $T,D$ background centers obey the same scalar equations as their unprojected counterparts:

$$
\begin{array}{lll}
T:&\ddot a_T=-1-a_T/r_T,&\ddot z_T=-3z_T/r_T,\\
D:&\ddot a_D=-2a_D/r_D,&\ddot z_D=-6z_D/r_D,
\end{array}
\qquad r_j=\sqrt{a_j^2+z_j^2},
\tag{21}
$$

with initial bend speed $b$. Take $b>4$. On $[0,1/2]$, $a_j\ge1-t^2$ and $z_T\ge bt-3t^2/2$, $z_D\ge bt-3t^2$. Thus $z_j>0$ for $t>0$, $a_j/r_j<1$, and

$$
a_T(T_0)>a_P(T_0)=3/4,\qquad
a_D(T_0)>a_P(T_0).
\tag{22}
$$

These are fixed positive separations for fixed speed. A cutoff in the internal pair radius separates the complete $P$ rotation orbit from both background orbits. The angular shell does not weaken this separation: the radius is invariant under the ordinary action and physical conjugation, and transporting the same cutoff to every designated-cluster copy gives its Weyl-saturated version.

A coarse occupation-diagonal approximation of the complete state is sufficient here. Outside the collinear contact, first-order three-root denominators are nonzero signed sums of root lengths by strict triangle inequality. Rootwise nonconserving denominators are nonzero root-length multiples. The conservative generator bounds $S_1=O(t^{-2})$, $dS_1=O(t^{-3})$ give endpoint and integrated error $O(h\rho^{-2})=O(h^{2/5})$. The Fourier endpoint transformations are either kept exactly or undone exactly before this canonical construction. Their new $K_W=O(t^2)$ term preserves occupation, and its second-order Weyl terms fit the same coarse bound.

Equation (5) absorbs the non-$T,D$ component at the starting endpoint. The separate principal centers may be initialized at $\rho$; the resulting $O(\rho^2)$ displacement is $o(\sqrt h)$ and does not affect (22). Hence

$$
\boxed{
\Psi_h^\epsilon(T_0;v)
=b_{T,h}^\epsilon(v)+b_{D,h}^\epsilon(v)+r_{b,h}^\epsilon(v),
\qquad \|r_{b,h}^\epsilon(v)\|=O(h^{2/5}).
}
\tag{23}
$$

The first two terms have bounded norm and are localized near their respective invariant radial neighborhoods. Their reconstructed tails outside those neighborhoods are $O(h^2)$ by the locality of the exact second-order filtered reconstruction. Their leading normalized shape coefficients have arbitrarily small tails there. Equation (23) is used only to control a subsequent detector change, not to calculate (20).

## Exact child datum

Take the normalized leading regular $P$ coefficient of $d_h^\epsilon(T_0;v)$, with its transported angular/internal profile. Apply the exact leading regular-to-nested coordinate and half-density identification, retaining the long-root excitation as an internal SU(2) excitation and putting the cross-block roots in vacuum. Include the internal Weyl copy and physical gauge reconstruction. Call the resulting joint coefficient $f_h^{\rm pre,\epsilon}(v)$.

This coefficient generally entangles the child, outer and finite Clifford variables. Its preparation is nevertheless directly normalized in $(\lambda_*,\epsilon)$. The fixed-Hermite overlap estimate uses bounded physical kinetic graphs and invariant regular support; the shape/Fourier-shell bounds supply these directly. No angular projection is applied after the estimate.

In binary Jacobi coordinates $Q=(c_1-c_3)/\sqrt2$, $y=\sqrt6(c_1+c_3)/2$, its phase-space support is the rotation orbit of

$$
Q_*=-\frac{3\sqrt2}{4}e,\qquad p_{Q,*}=\sqrt2e,
\qquad y_*=-\frac\nu2u,\qquad p_{y,*}=-\nu u.
\tag{24}
$$

Useful global statements are the invariant radial child moments and the vector outer moment

$$
y-T_0p_y=O_{\rm wt}(\sqrt h),\qquad
|p_y|^2-\nu^2=O_{\rm wt}(\sqrt h).
\tag{25}
$$

The first is an operator moment on the full orbit family. It follows from the normal shell and the $P$ Hamiltonian's free outer variable; the finite internal transport changes it by $O(h)$ on this fixed interval. It does not require a fixed laboratory direction. The sums of squared vector and tensor moments are rotation invariant, so the exact Schur normalization transfers their body estimates to every unit column $v$. In particular a fixed invariant outgoing cutoff with $|y|$ near $\nu/2$, $|p_y|$ near $\nu$, and positive $y\cdot p_y$ removes an arbitrarily small tail in every graph needed here. Choosing $\nu$ large puts this support in the desired binary cone at the interface.

The full exact child Hamiltonian $A_h=H_{2,h}$ satisfies the same finite-Hermite energy estimates on this transported normalized preparation:

$$
\|(A_h-4)f_h^{\rm pre,\epsilon}(v)\|=O(\sqrt h),\qquad
\|(A_h-4)^2f_h^{\rm pre,\epsilon}(v)\|=O(h).
\tag{26}
$$

Their proof uses the centered radial/internal momentum moments at (24), the exact finite internal occupation and its finite polynomial-Hermite closure. Angular derivative terms are included in the inherited Cartesian kinetic graph. The fixed ordinary label is not used to discard individual child angular channels.

For a fixed smooth $0\le\chi\le1$, equal to one near $4$ and supported below some $\Lambda>4$, define

$$
f_h^\epsilon(v)=
\frac{\chi(A_h)f_h^{\rm pre,\epsilon}(v)}
{\|\chi(A_h)f_h^{\rm pre,\epsilon}(v)\|}.
\tag{27}
$$

The change has norm $O(h)$. This filter retains both the point and continuous child spectrum. It commutes with the total ordinary action, physical conjugation, gauge action and outer variables, so the normalized result has exactly the required type and sign. Smooth functional calculus of the exact child supercharge gives arbitrarily small tails between fixed separated child-position supports, as in [the exact child construction](binary-crossing-exit.md#exact-child-capture). Thus the filter does not turn its $O(h)$ norm change into an $O(h)$ tail on the separated $T,D$ radius neighborhoods.

Let $\zeta_h^\epsilon(v)$ be the exactly normalized leading binary embedding of (27). The finite-Hermite overlap and the retained physical reconstruction give

$$
\|\zeta_h^\epsilon(v)-d_h^\epsilon(T_0;v)\|=O(h).
\tag{28}
$$

Both detectors have $O(h^2)$ tails outside the fixed $P$ radial neighborhood. Set $\Delta_h^\epsilon=\zeta_h^\epsilon-d_h^\epsilon(T_0)$. Equations (22)–(23) then give the mixed estimates

$$
\begin{aligned}
|\langle\Delta_h^\epsilon,
b_{T,h}^\epsilon+b_{D,h}^\epsilon\rangle|&=O(h^2),\\
|\langle\Delta_h^\epsilon,r_{b,h}^\epsilon\rangle|
&\le O(h)O(h^{2/5})=O(h^{7/5}).
\end{aligned}
\tag{29}
$$

Combining (20) and (29) proves (2), against the complete physical crossing state. In particular the $O(h)$ detector comparison is made only after its leading background overlap has been removed by the invariant radius cutoff.

## Scope

The directly normalized half-integral passage reaches a finite binary interface in both physical signs with the same nonzero coefficient and $O(h^{7/5})$ remainder. The new endpoint ingredient is (10)–(17): momentum-dependent ray dressing changes the central transport identity, but its additional terms are less singular than the protected shrinking-gap induction already needs. Radial orbit separation supplies the background control for the exact-child filter and leading nested embedding.

Equation (2) is a finite-interface statement. An actual infinite-time channel detector would require an integrated BFSS reconstruction defect together with a mixed background estimate strong enough to preserve the $h^{4/3}$ coefficient. The present result does not infer those estimates from outgoing geometry or from exact product-child propagation, and it does not decide the positive point spectrum.
