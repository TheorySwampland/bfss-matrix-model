# Short packet binary overlap

Date: 2026-10-14. Batch: 031. Status: finite-time continuation and background isolation for the normalized, unprojected packet of [short-sector crossing packet](short-sector-crossing-packet.md). The outgoing binary datum is defined by the transported profile; it is generally not the standard product Gaussian in [binary crossing exit](binary-crossing-exit.md). The argument below does not construct an infinite-time BFSS comparison map. Its endpoint symbol induction and finite-time composition await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

Batch 032 continuation: [effective binary propagation](binary-effective-propagation.md) uses the invariant background separation established here to preserve this overlap against a normalized outgoing detector. The coefficient is adjusted by $O(h)$ at infinity, while its interface correction is local and the residual comparison is $O(h^2)$. The stronger unchanged-coefficient expansion remains unproved.

## Result

Let $\rho=h^{3/10}$, let $T_0=1/2$, and fix a sufficiently large nonzero bend speed $\nu$. Retain the normalized incoming physical preparation of the short-sector packet theorem, including its order-$h$ endpoint matrix and second-order physical reconstruction. Write

$$
\Psi_h(T_0)=e^{-i(T_0+\rho)\mathbb H_h/h}\psi_{-,h}^{\rm phys},
\qquad
c_\nu=-\frac{3i\sqrt2}{4}\,3^{-1/6}\Gamma(1/3)|\nu|^{-2/3}.
\tag{1}
$$

There is a normalized exact-child coefficient $f_h$ at $T_0$, specified below, and a normalized leading nested binary embedding $\zeta_h$ of that coefficient, such that

$$
\boxed{\langle\zeta_h,\Psi_h(T_0)\rangle
=c_\nu h^{4/3}+O(h^{7/5}).}
\tag{2}
$$

Here $f_h$ has only internal long-pair excitation at leading fast order. The two cross-block roots are in their vacuum in the leading binary embedding. Its child energy is filtered by a fixed smooth cutoff equal to one near $4$, and its outer phase-space support is outgoing. Its exact evolution under $K_h=A_h+p_y^2/2$ stays in the binary cone when the fixed speed is chosen as in the exit note. The complete child spectrum is retained.

The conclusion uses the full unit-norm crossing state in (1). An $O(h)$ change of detector is controlled by a separate background decomposition, rather than bounded against that complete state by Cauchy–Schwarz alone. In particular, (2) is not obtained by assuming that the crossing has produced an isolated $P$ state.

The coefficient $f_h$ includes the actual finite-time scalar and internal transport. Replacing it by the particular standard Gaussian and unchanged fiber vector of the exit note would require calculating an additional overlap. That replacement does not preserve (2) automatically.

## Outgoing endpoint

Use the notation $M,N=1-M,W,T_h,D_h$ of the crossing-packet theorem. In its dressed frame at $t=\rho$, put

$$
u_h=V_h^d(\rho,-\rho)D_h(-\rho,0)(g_h\Psi),
\qquad q_h=D_{P,h}(\rho,0)(g_h\Phi).
\tag{3}
$$

The whole reducing-space argument, before taking the selected fiber component, gives

$$
\|Nu_h\|
\le C\left(\sqrt h\rho+\sqrt h\rho^3+h\rho\right)
=O(h^{4/5}).
\tag{4}
$$

Indeed, the occupation-diagonal nonreducing fluctuation has norm $O(\sqrt h)$ on the normalized packet and acts for time $O(\rho)$. The first interoccupation defect costs $\sqrt h\rho^3+h\rho^2+h^{3/2}\rho$, and the second coefficient costs $h\rho$. Exceptional occupations satisfy the latter bound without requiring the common main-cluster centered moment estimate. All these terms are smaller than the first term in (4).

The full $P$ component, not only its $\Phi$ compression, also satisfies

$$
\|P_Pu_h\|=O(h^{4/3}).
\tag{5}
$$

To obtain (5), retain the finite vector $P_PE(0,z_*)\Psi$ in the single-insertion calculation instead of pairing it with $\Phi$. The same scalar cubic integral and the same remainder apply to every component of this fixed finite vector. The selected matrix element is

$$
\langle q_h,u_h\rangle=c_\nu h^{4/3}+O(h^{7/5}).
\tag{6}
$$

The detector which leaves the contact is an outgoing adiabatic $P$ detector. Its comparison with $q_h$ is a **weighted** endpoint estimate; their full norm difference is considerably larger than the signal.

### Endpoint estimate

On a phase-space tube of radius $ct$ around the outgoing ray, the $P$–$T$ and $P$–$D$ gaps are bounded below by $c't^2$. The normalized packet has width $\sqrt h=o(\rho)$. No such assertion is made for the two exceptional four-on-one-short-root occupations: their axial spatial gap fluctuation is linear and can exceed the central $t^2$ gap. Those occupations are handled by support below, without division. In the dressed frame, the first interoccupation coefficient satisfies

$$
A_{NM}(t,z_T(t))=0,
\qquad
A_{NM}(t,x)=O\left(t^2|x-x_T(t)|+t|x-x_T(t)|^2+|x-x_T(t)|^3\right).
\tag{7}
$$

The remaining occupation-diagonal fluctuation $R$ vanishes at $z_T(t)$ and is $O(\sqrt h)$ on the normalized families. These statements include the moving axis frame. For this unprojected preparation, the ray matrices have no packet-variable dependence, so their extra time-dependent conjugation has no spatial Moyal term.

Successively solve the off-diagonal homological equations inside the main cluster, dividing only on this outgoing tube. Denote the resulting microlocal unitary by $\mathcal V_h(t)$; its generators are off diagonal between $P$ and the other main occupations. Ten steps suffice. Near $t=\rho$ the resulting estimates on $q_h$ are

$$
\begin{aligned}
\|(\mathcal V_h(\rho)-1)q_h\|&\le C\frac h\rho,\\
\|M(\mathcal V_h(\rho)-1)q_h\|
&\le C\left(h\sqrt h+\frac{h^2}{\rho^2}
+\frac{h^2\sqrt h}{\rho^3}\right)
=O(h^{7/5}).
\end{aligned}
\tag{8}
$$

For clarity, the power count behind the second estimate is essential. The first generator is the first coefficient divided by the principal gap. Its $M$ compression vanishes at the central phase point and has bounded first spatial derivative by (7); its action on the packet therefore costs $\sqrt h$. The $P$ and $T$ reference centers differ by $O(t^3)$ in position, which contributes only $O(ht^3)$ here. At second order, the bounded direct coefficient gives $t^{-2}$ after division. A fluctuation of $R$ followed by the unrestricted first generator gives at most $\sqrt h\,t^{-3}$. The transport derivative of the first protected generator has the same bound: its central value remains zero, and the two scalar Hamilton fields have the same velocity $\xi$ at a common phase point.

Every subsequent homological step introduces at worst a derivative costing $t^{-1}$ followed by a gap inverse costing $t^{-2}$. Thus the unrestricted $n$th generator is bounded by $Ct^{-(3n-2)}$, while its protected compression for $n\ge2$ is bounded on the normalized families by

$$
C\left(t^{-(3n-4)}+\sqrt h\,t^{-(3n-3)}\right).
\tag{9}
$$

Products used to unitarize the transformations satisfy the same or better bounds. Each additional term in (8) is smaller by $h/\rho^3=h^{1/10}$. Weyl terms obey this count as well: a spatial derivative costs $t^{-1}$, momentum derivatives remain on the fixed energy graph, and the extra gap inverse costs $t^{-2}$. Fixed nested cutoffs in the rescaled outgoing tube have errors of arbitrary prescribed order because $\sqrt h/\rho\to0$. After ten steps the integrated residual is bounded by

$$
C h^{10}\rho^{-28}=O(h^{8/5}).
\tag{10}
$$

The localized $O(h^3)$ error of the actual finite-band model contributes $O(h^2)$ on the fixed interval and is separate from this induction. The construction takes place inside the common canonical contact identification, so it does not replace the already retained off-contact or physical endpoint dressing.

There is an additional occupation-support fact for the exceptional states. The canonical second coefficient from $P=(0,0,2)$ to $(4,0,0)$ or $(0,4,0)$ is zero. Such a matrix element needs four short-root creations and two long-root annihilations, hence six external fast fields. Direct second-order terms have at most four fast fields: this includes the quartic potential, Gauss orbital square, and metric/connection terms. A product of one three-root first-order vertex and one rootwise first-order vertex has at most five. Two three-root vertices have at most two fields on each root, so they cannot supply four creations on the same short root. Two rootwise vertices have at most four fields. This exhausts the direct and virtual second coefficient and is independent of the exceptional principal gap.

The ray dressing or the subsequent main-cluster transformations can generate a $P$–exceptional coefficient only by combining a second-order main–exceptional edge with a first-order main mixing. The latter is $O(h/t)$ in the unrestricted target estimate, so the generated Hamiltonian edge is $O(h^3/t)$. Its integrated norm contribution is $O(h^2|\log\rho|)$; subsequent terms gain $h/\rho^3$. Thus it is below the error in (11). The exceptional block is retained in the underlying operator, but its gap is never inverted.

Combining (4) and (8) proves the needed endpoint pairing:

$$
\begin{aligned}
|\langle\mathcal V_h(\rho)q_h,u_h\rangle
-\langle q_h,u_h\rangle|
&\le \|M(\mathcal V_h-1)q_h\|
+\|(\mathcal V_h-1)q_h\|\,\|Nu_h\|\\
&=O(h^{7/5})+O(h^{3/2}).
\end{aligned}
\tag{11}
$$

This retains the larger $h\rho=h^{13/10}$ boundary term already contained in $T_h(\rho)$. Dropping that matrix would change the answer before the scale of (6). Conversely, bounding the unrestricted first line of (8) against a unit background would lose the result.

The finite-order homological construction is the local mechanism of space-adiabatic decoupling; see [Panati, Spohn and Teufel, *Space-Adiabatic Perturbation Theory*](https://arxiv.org/abs/math-ph/0201055). A fixed-gap theorem by itself does not supply (8)–(10). Their shrinking-gap powers and the protected compression are the additional estimates used here.

## Regular continuation

Write $s=2a$ for the long-root length and $r=\sqrt{a^2+z^2}$ for each short-root length on the symmetric ray. The outgoing $P$ center satisfies

$$
a_P(t)=1-t^2,\qquad z_P(t)=\nu t,
\qquad 0\le t\le T_0.
\tag{12}
$$

All root lengths remain bounded away from zero. A fixed regular tube and a sufficiently large but fixed retained occupation cutoff cover this interval and the main background rays. The complementary energy margin needed for the second-order physical reconstruction can therefore be chosen once for this finite interval. Constants may depend on the fixed speed and cutoff.

There is a further band crossing before the binary interface. The long-pair energy $2s$ meets the energy $2r$ of either short-pair occupation when $r=s$. The $P$ band is consequently not uniformly isolated on the whole interval. The first interoccupation coefficient between these pair occupations is zero: transferring a neutral pair from one root to another requires four external fast fields, whereas the first three-root coefficient has three. Rootwise first-order terms do not transfer the pair. Second-order coupling is allowed and must be retained or estimated.

These are the only new principal crossings met by the $P$ center. A neutral occupation with no long quanta has an even number of quanta on each short root, so its first positive energy is $2r$, and the next possible energy is at least $4r>2s$ after leaving the contact. A neutral occupation with one long quantum needs the two short roots as well, so its energy is at least $s+2r>2s$. Two long quanta give $P$ itself, and higher long occupation has larger energy. All fiber decorations at a given occupation are retained.

The ratio $r/s$ is strictly increasing along (12), so the crossing $r=s$ is transverse in time. Choose a window

$$
|t-t_c|\le2\sigma,\qquad \sigma=h^{2/5}.
\tag{13}
$$

Inside it, omitting the $h^2$ pair-transfer coefficient costs at most $Ch\sigma=Ch^{7/5}$ in norm by Duhamel on the fixed energy graph. Outside it, division by the simple gap gives a second-order mixing of size $O(h^2/\sigma)$, and its differentiated residual has integrated size $O(h^2/\sigma)=O(h^{8/5})$. The packet tube is narrower than $\sigma$, and cutoffs can be nested before making this division. The two simultaneous short-pair occupations are kept together; no inverse of their mutual gap is required.

Consequently the normalized outgoing endpoint detector can be continued to a reconstructed detector $d_h(T_0)$ having a single transported $P$ coefficient at the interface, with

$$
\boxed{\langle d_h(T_0),\Psi_h(T_0)\rangle
=c_\nu h^{4/3}+O(h^{7/5}).}
\tag{14}
$$

The physical reconstruction and the localized exact finite-band evolution contribute $O(h^2)$, by [second-order band dressing](second-order-band-dressing.md). The finite-time interior comparison is used along the regular packet tube, with its collar estimates. No first-order reconstruction is substituted at either endpoint.

The coefficient of $d_h(T_0)$ has uniformly bounded normalized coherent moments about the center (12), including all the finitely many graphs used above. Scalar transport changes its covariance; internal subprincipal transport changes its fiber coefficient and can correlate its slow variables. The small diagonal higher-order terms do not spoil the moment estimate. For example, their most singular near-contact derivative contributes $h^2\int_\rho^{t_*}t^{-3}\,dt=O(h^2\rho^{-2})=o(\sqrt h)$ to the centered momentum.

## Background separation

The triangle and double-short principal rays from the same contact obey

$$
\begin{array}{lll}
T:&\ddot a_T=-1-a_T/r_T,&\ddot z_T=-3z_T/r_T,\\
D:&\ddot a_D=-2a_D/r_D,&\ddot z_D=-6z_D/r_D,
\end{array}
\qquad r_j=\sqrt{a_j^2+z_j^2}.
\tag{15}
$$

Both start with $a=1$, $\dot a=0$, $z=0$, $\dot z=\nu$. It suffices to take $\nu>4$, after reversing $u$ if necessary. On $[0,1/2]$, the force bounds give

$$
a_j(t)\ge1-t^2\ge\frac34,
\qquad z_T(t)\ge\nu t-\frac32t^2,
\qquad z_D(t)\ge\nu t-3t^2.
\tag{16}
$$

In particular $z_j(t)>0$ for $t>0$. Since $a_j/r_j<1$ there, both accelerations in (15) are strictly larger than $-2$. Hence

$$
\boxed{a_T(T_0)>a_P(T_0)=\frac34,
\qquad a_D(T_0)>a_P(T_0).}
\tag{17}
$$

For each fixed $\nu$ these are fixed positive separations. In $q=(c_1-c_3)/\sqrt2$, a smooth cutoff depending only on $|q|$ can therefore equal one near the $P$ orbit and vanish near the $T,D$ orbits. It also separates their full ordinary rotation orbits.

Their outer momenta are separated as well. With $v=\sqrt{2/3}\,\nu$, the force integrals give

$$
\begin{aligned}
|p_{y,T}(T_0)|&=v-\delta_T,
&\delta_T&=\sqrt6\int_0^{T_0}\frac{z_T(t)}{r_T(t)}\,dt>0,\\
|p_{y,D}(T_0)|&=v-\delta_D,
&\delta_D&=2\sqrt6\int_0^{T_0}\frac{z_D(t)}{r_D(t)}\,dt>0.
\end{aligned}
\tag{17a}
$$

The derivatives $\dot z_j$ remain positive for $\nu>4$, so these are the actual momentum magnitudes. A fixed momentum cutoff near $|p_y|=v$ therefore removes both leading background coefficients to arbitrary prescribed order. This radial momentum separation also survives ordinary rotation. In an asymptotic comparison it is enough to preserve this outer momentum localization of the leading correction; localization in the exact child variable would be a stronger requirement.

Only a coarse norm approximation of the complete background is needed. Remove the first-order interoccupation coefficients on the outgoing noncollinear region. Every potentially resonant three-root denominator is a signed sum of the three root lengths and is nonzero by strict triangle inequality. Rootwise nonconserving terms have nonzero multiples of a single root length as denominator. Thus there are no additional first-order resonance windows on these outgoing rays. All new pair-transfer resonances belong to the second coefficient.

A conservative bound, allowing a bounded numerator at a quadratic collinear gap, is

$$
S_1=O(t^{-2}),\qquad dS_1=O(t^{-3}).
\tag{18}
$$

The endpoint change and the integrated second-order remainder then cost $O(h\rho^{-2})=O(h^{2/5})$. On the populated contact cluster the numerator in fact vanishes to first order and gives the better $O(h/\rho)$ estimate, but the conservative bound suffices. Higher terms from exponentiation, Weyl composition and nested cutoffs are smaller because $h/\rho^3\to0$. Smooth diagonal matrix transport preserves the scalar occupation centers. At $t=\rho$, the exceptional occupation component costs $O(h\rho)$ and (5) controls the $P$ component. It follows that

$$
\boxed{\Psi_h(T_0)=b_{T,h}+b_{D,h}+r_{b,h},
\qquad \|r_{b,h}\|=O(h^{2/5}).}
\tag{19}
$$

Here $b_{T,h},b_{D,h}$ include all their internal decorations and the physical dressing; they have bounded norm. Their leading coefficients are localized at the corresponding centers in (17). Starting the separate propagation at $\rho$ instead of at zero changes those centers by $O(\rho^2)=o(\sqrt h)$ and does not affect their fixed separation. The reconstructed tails outside their fixed neighborhoods are $O(h^2)$, using the locality estimate of the second-order reconstruction. Equation (19) is only a coarse full-state estimate; it is not used to compute the small coefficient in (14).

## Binary datum

Let $p_h^{\rm reg}$ be the normalized leading regular $P$ coefficient of the detector $d_h(T_0)$, including its transported slow profile and its entire finite internal fiber. Apply the exact leading regular-to-nested coordinate and half-density identification with the two cross-block roots in vacuum. Include the internal SU(2) Weyl copy and gauge reconstruction. Let $f_h^{\rm pre}$ denote the resulting child–outer coefficient before child energy filtering.

The coefficient need not factor as $\eta(q)g(y)$. Its centers are nevertheless exactly those of the exit construction, up to the stated coherent errors:

$$
q_*=-\frac{3\sqrt2}{4}e,\quad p_{q,*}=\sqrt2e,
\qquad y_*=-\sqrt{\frac23}\frac\nu2u,
\quad p_{y,*}=-\sqrt{\frac23}\nu u.
\tag{20}
$$

The entire coefficient has normalized centered moments of all fixed orders needed here. A fixed compact child cutoff and a fixed smooth outer momentum cutoff equal to one near $p_{y,*}$ change it by arbitrarily high powers of $h$. On that preparation,

$$
\|(A_h-4)f_h^{\rm pre}\|=O(\sqrt h),
\qquad \|(A_h-4)^2f_h^{\rm pre}\|=O(h).
\tag{21}
$$

The finite Hermite argument in the exit note proves these estimates unchanged for the transported profile: it uses centered moments and a finite internal occupation, rather than the exact Gaussian formula. Choose a fixed $\chi$ equal to one near $4$ and supported below $\Lambda>4$, and set

$$
f_h=\frac{\chi(A_h)f_h^{\rm pre}}{\|\chi(A_h)f_h^{\rm pre}\|}.
\tag{22}
$$

Then $\|f_h-f_h^{\rm pre}\|=O(h)$. The child spectral filter has arbitrarily small tails between fixed separated child-position supports: apply smooth functional calculus to the exact finite-speed supercharge as in the exit note. Thus this $O(h)$ alteration does not create an $O(h)$ distant tail at the $T,D$ centers.

Let $\zeta_h$ be the exactly normalized leading nested embedding of (22). The fixed-Hermite regular-to-binary overlap estimate and the retained physical dressing give

$$
\|\zeta_h-d_h(T_0)\|=O(h).
\tag{23}
$$

Both sides are localized near the $P$ center to accuracy $O(h^2)$. For $d_h(T_0)$ this follows from locality of the exact filtered dressing; for $\zeta_h$ it follows from the coordinate identification, compact prefilter seed, and supercharge functional calculus. Consequently, with $\Delta_h=\zeta_h-d_h(T_0)$,

$$
|\langle\Delta_h,b_{T,h}+b_{D,h}\rangle|=O(h^2),
\qquad
|\langle\Delta_h,r_{b,h}\rangle|=O(h^{7/5}).
\tag{24}
$$

Equations (14), (19), and (24) prove (2). This is the required complete-state background estimate at the finite interface. The $O(h)$ comparison in (23) is sufficient because its leading background overlap has been removed geometrically before estimating the remaining norm.

## Exact comparison continuation

The exact-child cone argument extends to (22) without a product assumption. The child estimate is an operator bound and can be tensored with the identity on the outer variable. For the outer variable use $y(t)=y+tp_y$ and its normalized joint centered moments. For any fixed small $\delta>0$ and every $N$,

$$
\left\|\mathbf1_{|y-(y_*+tp_{y,*})|>\delta(|y_*|+t|p_{y,*}|)}
e^{-itK_h/h}f_h\right\|=O(h^N),
\qquad t\ge0.
\tag{25}
$$

Indeed the numerator is a linear combination of the centered initial $y$ and $p_y$ operators with coefficients bounded after division by $1+t$. Their commutator is $O(h)$, consistent with the centered moment count. The exact child filter commutes with these outer operators. Combining (25) with the child supercharge bound gives the same permanent binary-cone capture as in the exit note for large fixed $|\nu|$. The direct-integral child spectral transform and outer Fourier transform remain unitary on a joint coefficient, so its exact product-Hamiltonian outgoing amplitude has norm one.

These facts describe the comparison dynamics. To replace $\zeta_h$ in (2) by an actual infinite-time BFSS channel detector still requires an actual binary reconstruction and its integrated Hamiltonian defect. An $o(1)$ norm estimate for that replacement alone is insufficient against the complete state. A sufficient additional statement is that the channel detector differs from $\zeta_h$ by $O(h)$ and has $O(h^2)$ overlap with the separated $b_T,b_D$ terms, or any alternative mixed estimate smaller than $h^{4/3}$. The finite-time argument does not infer those asymptotic estimates from cone capture.

There is a useful alternative to spatial locality of the whole first correction. Let $J_{{\rm bin},h}$ denote the leading normalized cross-vacuum embedding on the binary coefficient space, with its usual fixed cone cutoff. The two backgrounds obey

$$
\boxed{\|J_{{\rm bin},h}^*b_{T,h}\|
+\|J_{{\rm bin},h}^*b_{D,h}\|=O(h).}
\tag{26}
$$

To prove (26), apply the same fixed-Hermite regular-to-nested coordinate comparison on the backgrounds' regular supports. The leading nested $T$ coefficient has two occupied cross-block quanta, and the leading $D$ coefficient has four. Both are exactly orthogonal to the cross-block vacuum pointwise in the child–outer coefficient. Nonlinear coordinate, density, and frame changes cost $O(h)$ on their normalized graphs; the physical endpoint dressing also costs $O(h)$. Taking the adjoint of the normalized vacuum embedding gives (26). The bound holds against an arbitrary bounded coefficient in its domain, without requiring that coefficient to remain near the initial child center.

Thus it would suffice to construct the actual channel detector in the more flexible form

$$
W_hf_h=\zeta_h+hJ_{{\rm bin},h}g_h+h k_h+e_h,
\qquad \|g_h\|+\|k_h\|\le C,
\quad \|e_h\|=O(h^2),
\tag{27}
$$

where $k_h$ has $O(h)$ or smaller norm tails outside a fixed neighborhood of the initial $P$ center. Equations (17), (19), and (26) then give

$$
\langle W_hf_h,\Psi_h(T_0)\rangle
=c_\nu h^{4/3}+O(h^{7/5}).
\tag{28}
$$

The vacuum correction $g_h$ in (27) may contain the integrated second-order effective child–outer interaction and may be nonlocal in the initial child coordinate. A possible construction would remove the second-order *mixed* defect with another Sylvester step while retaining this vacuum interaction in the effective coefficient dynamics. Neither a first-order Cook norm bound nor (26) alone proves the structural expansion (27). Equation (28) remains conditional until that expansion or another sufficient paired estimate is established.

For a normalized fixed ordinary Spin(9) type, the radial separation (17), neutral-occupation count, and exact-child argument are unchanged. Applying the endpoint part requires the corresponding directly normalized packet theorem, including its momentum-dependent conjugation and Moyal terms. The stabilizer coefficient in [short angular support](short-angular-support.md) alone does not provide that input, and no division by an unprojected angular norm is used here.

The [half-integral binary-interface calculation](half-integral-binary-interface.md) supplies that directly normalized extension in $(9/2,9/2,9/2,1/2)$ and both signs. Its protected central transport term is retained even though it no longer vanishes for the momentum-dependent ray preparation. The finite conclusion and the remaining asymptotic paired estimate have the same distinction as above.
