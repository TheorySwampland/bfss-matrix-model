# Binary cap-specific transfer

Date: 2026-10-20. Batch: 057. Status: the actual outgoing cap has a nonzero incoming observation after an exact projection onto a growing family of completed captured packets. A uniform backward estimate for that family controls the actual complementary source in the projected cap direction. The projection acts on energy packets and need not preserve individual energies. The signed contribution of the uncaptured cap remains unresolved, as does coverage of the exact core matching kernel. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; the forum is closed and no partner unit is used.

The source, cap, compatible incoming frame and completed detector remain those of [global diagonal transfer](binary-global-diagonal-transfer.md), [incoming complement transfer](binary-incoming-complement-transfer.md), and [stationary matching product](binary-stationary-matching-product.md). The new object is an exact projection onto a uniformly controlled family of actual completed outgoing packets. It is chosen from a fixed local phase box, independently of the actual cap vector and of the single previously observed detector.

## Actual source identity

Write $U_H(t)=e^{-itH/h}$ and retain the original normalized physical source $s_h$, final time $t_f$, localized symmetric current $\mathcal J_{\rm cap}$, time cutoff $\eta$, and scalar energy cutoff $\vartheta$. Let $U_{+,h}(E)$ be the unchanged locally homogeneous outgoing field. The actual cap source and its ordered diagonal are

$$
q_{+,h}(E)=ih\vartheta(E)\mathcal J_{\rm cap}U_{+,h}(E),
\qquad \beta_h=\mathfrak d_{\rm ch}[q_{+,h}].
\tag{1}
$$

The full incoming frame and coefficient remain

$$
S=S_{{\rm sq},2},\qquad
G=S^*J_-S,\qquad
\Gamma=G^{-1}S^*J_-,\qquad
g_h=Gb_h.
\tag{2}
$$

In particular $b_h$ still contains the actual radial Hermite energy envelope, squeezed transverse labels and source action. On the finite source identification, let

$$
\|g\|_{\mathcal X_h}
=\|g\|_{L^2_E}+\|h\partial_Eg\|_{L^2_E},
\qquad \|g_h\|_{\mathcal X_h}\le C.
\tag{3}
$$

Use the bounded ordered incoming map and adjoint source of the matching-product note:

$$
\begin{aligned}
[g,\mathfrak A_hf]&=\langle\mathcal K_hg,f\rangle,
&\|\mathcal K_hg\|_2&\le Ch^{-1}\|g\|_{\mathcal X_h},\\
\gamma_h&=ih\mathcal K_hg_h,
&r_h&=\gamma_h-\beta_h.
\end{aligned}
\tag{4}
$$

The pairing is conjugate linear in its first argument. Thus, for every channel energy packet $f$,

$$
[g_h,\mathfrak A_hf]
=\frac ih\langle\gamma_h,f\rangle.
\tag{5}
$$

All physical complementary sources, local corrections and endpoint terms are retained in the difference $r_h$. Formula (4) does not identify the separately selected incoming and outgoing local inverses as one global homogeneous field.

A useful upper bound on the actual cap follows directly from its finite-time construction. Set

$$
\begin{aligned}
c_{0,h}
&=\int\eta(t)U_H(-t)\mathcal J_{\rm cap}U_H(t)s_h\,dt,\\
y_h&=\vartheta(H)U_H(t_f)c_{0,h},
\qquad d_h=i\sqrt{\frac h{2\pi}}.
\end{aligned}
\tag{6}
$$

The compact-time source graphs and the actual order-one current bound give $\|c_{0,h}\|+\|y_h\|\le C$. The outgoing local correction is $O(h^5)$ in the scaled one-derivative bulk energy graph. Ordered synthesis loses $h^{-1/2}$ and the source in (1) supplies $h$. Consequently

$$
\boxed{
\beta_h=d_h\mathscr F_{\rm ch}U_H(-t_f)y_h+\epsilon_h,
\qquad \|\epsilon_h\|_2\le Ch^{11/2},
\qquad \|\beta_h\|_2\le Ch^{1/2}.
}
\tag{7}
$$

This formula includes the original outgoing temporal endcaps through the local correction. The physical ordered synthesis includes atoms before the reducing channel transform is applied.

## Fixed outgoing phase box

Freeze the existing bend speed $v$ and all capture margins. Around the original regular outgoing $P=(0,0,4)$ detector, choose one sufficiently small **fixed** phase box $\Omega_P$ in the common regular binary interface. Keep the complete physical decoration, type and sign fiber, the exact child filters, and the actual binary physical maps.

The box can satisfy four conditions simultaneously.

* It lies strictly inside the existing child, outer-momentum, physical-energy and capture plateaus.
* Its backward finite histories remain inside the existing regular cover and inside the existing outgoing cap and time buffers.
* The unbroken backward dressed $P$ tube stays separated from the original incoming source phase and stays noncollinear.
* Its two order-two departure crossings lie in one regular equilateral interval, with noncharacteristic interval endpoints.

These are open conditions at fixed $v$. The original detector, including its shrinking transverse momentum support, lies inside the box for sufficiently small $h$. The constants in the estimates below depend on this fixed box and on $v$.

For the source separation, the actual central backward ray satisfies

$$
z_{P,\mathrm{back}}(0)
=\frac{3a_0^2}{v^2}
\left(2\sqrt3-\operatorname{arsinh}\sqrt3\right)
+O(v^{-4})>0.
\tag{8}
$$

The recorded momentum separation is also nonzero. Shrink $\Omega_P$ until half of these fixed margins remains for its full backward tube. Since the original incoming time window has width $\rho=h^{5/16}$, it lies inside the corresponding fixed time collar for small $h$. In particular, along the unbroken branch,

$$
\min(r_{12}/s,r_{23}/s)>\frac12+\varepsilon_v,
\qquad \varepsilon_v>0.
\tag{9}
$$

The fixed phase box is larger than a single squeezed packet. It need not enforce an $h^{1/3}$ separation between two switching times. That separation was used to compute the particular leading two-switch coefficient; the first-departure upper bound below does not require it.

## Captured frame and exact Gram

Let $\mathscr G_h$ be the local slow seed Hilbert space with the complete finite $P$ fiber. Construct the preparation map $L_h$ by the actual local interface inverse and matched child column through the precision of [fifth-order comparison](binary-fifth-order-comparison.md#local-interface). Restore compact child-position prefilters before the exact child filter, and compact outer-position prefilters with the smooth outer-momentum filter. The local finite-source jets, physical density, endpoint unitary and virtual components are part of $L_h$.

Place on the right a compact smooth phase operator $B_h$ supported in $\Omega_P$ and equal to one on a smaller box containing the original detector. For example, in each finite local chart use $\chi_x\chi_\xi(hD)\chi_x$ and a finite partition, with all buffers nested. These choices give the actual captured-source seminorm bound

$$
\mathfrak n(L_hB_hu)\le C\|u\|_{\mathscr G_h}.
\tag{10}
$$

The finitely many filtered physical graphs needed for the terminal theorem and finite backward propagation can be included in $\mathfrak n$. Their constants are independent of the number of admitted seed states. The bound is on the explicitly prepared source, rather than an assertion about every vector in the full channel.

Let $J_0(0)$ be the unchanged physical binary map at the final interface and define

$$
Q_h=J_0(0)L_hB_h,
\qquad
\Pi_h=\mathbf1_{[c,\infty)}(Q_h^*Q_h),
\qquad
\mathcal J_h=Q_h\Pi_h,
\tag{11}
$$

where $c>0$ is a fixed small number below the normalized principal Gram on the inner plateau. Then

$$
\mathcal J_h^*\mathcal J_h\ge c\Pi_h
\quad\hbox{on }\mathscr G_h^c:=\operatorname{Ran}\Pi_h.
\tag{12}
$$

This is an exact lower bound. No derivative of the sharp spectral projection $\Pi_h$ is used. The fixed compact phase preparation makes $Q_h$ compact for each $h$, so $\mathscr G_h^c$ is finite dimensional. The nonempty phase plateau admits an increasing number of semiclassical slow states as $h\downarrow0$; thus the construction is not a fixed collection of detector directions.

Apply the actual linear outgoing-coefficient construction to $L_hB_h\Pi_h$, retaining the initial coefficient and all four source histories. Denote its coefficient map by $C_h$. The uniform operator version of [terminal completion](binary-terminal-channel-completion.md#uniform-operator-and-modulation-derivative) gives

$$
E_h=WC_h-\mathcal J_h,
\qquad \|E_h\|_{\mathscr G_h^c\to\mathscr H}\le Ch^5.
\tag{13}
$$

Since $W$ is an isometry, the completed Gram $G_{C,h}=C_h^*C_h$ obeys

$$
G_{C,h}\ge(\sqrt c-Ch^5)^2I_{\mathscr G_h^c},
\qquad V_h=C_hG_{C,h}^{-1/2},
\qquad V_h^*V_h=I_{\mathscr G_h^c}.
\tag{14}
$$

Inverses in this note are taken only on $\mathscr G_h^c$. The exact final physical projection onto the completed family and the projection onto its prepared family are

$$
\begin{aligned}
P_{C,h}&=WV_hV_h^*W^*,\\
P_{J,h}&=\mathcal J_h(\mathcal J_h^*\mathcal J_h)^{-1}\mathcal J_h^*.
\end{aligned}
\tag{15}
$$

They satisfy

$$
\boxed{
\|P_{C,h}-P_{J,h}\|\le Ch^5,
\qquad
\|P_{C,h}z\|\le Ch^5\|z\|
\quad(z\perp\operatorname{Ran}\mathcal J_h).
}
\tag{16}
$$

For the first estimate, write $G_{J,h}=\mathcal J_h^*\mathcal J_h$. Equation (13) gives $G_{C,h}-G_{J,h}=O(h^5)$. Both Grams have a uniform positive lower bound, so their inverse square roots differ by $O(h^5)$. Therefore the isometric columns $WV_h$ and $\mathcal J_hG_{J,h}^{-1/2}$ differ by $O(h^5)$, proving the projection estimate. For the second, directly use

$$
V_h^*W^*z=G_{C,h}^{-1/2}E_h^*z
\quad\hbox{when }\mathcal J_h^*z=0.
\tag{17}
$$

This argument neither differentiates an inverse Gram nor incurs a factor from the growing rank.

The relevant energy-packet isometry and its exact projection are

$$
\mathcal D_h=\mathscr F_{\rm ch}U_H(-t_f)WV_h,
\qquad
\mathsf P_h=\mathcal D_h\mathcal D_h^*.
\tag{18}
$$

In general $[\mathsf P_h,E]\ne0$. Equations (15) and (18) describe packet subspaces, not an additional reducing channel and not a pointwise finite-energy matrix.

The original normalized detector $\alpha_h$ is approximated by this subspace:

$$
\|(I-\mathsf P_h)\alpha_h\|_2\le Ch^5.
\tag{19}
$$

Here is why the Gram threshold does not lose the original packet. The local interface preparation supplies a bounded seed $u_h$ with $Q_hu_h=d_h^{\rm reg}+O(h^5)$, microlocalized in the inner plateau. Normalize the principal preparation on that plateau. Its local finite-source expansion gives $Q_h^*Q_h=I+O(h)$ there. Using nested buffers, five applications of $I-Q_h^*Q_h$ give $O(h^5)$ on $u_h$; all five required finite jets are available. Spectral calculus then gives

$$
\|(I-\Pi_h)u_h\|
\le(1-c)^{-5}\|(I-Q_h^*Q_h)^5u_h\|
\le Ch^5.
\tag{20}
$$

Combine this with (13) and with the original $O(h^5)$ comparison between $d_h^{\rm reg}$ and its unchanged completed detector. No inverse of the original Hermite profile, or selection at its zeros, occurs.

## Uniform backward departure

For $a\in\mathscr G_h^c$, use the actual regular preparation

$$
d_{a,h}=\mathcal J_hG_{C,h}^{-1/2}a,
\qquad
\alpha_{a,h}=\mathcal D_ha.
\tag{21}
$$

Its physical norm and required finite graphs are bounded by $C\|a\|$. By (13), its exact backward evolution differs from the channel detector with coefficient $\alpha_{a,h}$ by at most $Ch^5\|a\|$ at every time. The following estimate is uniform for these entire seed spaces; it is the new input needed to test the cap direction itself.

In the common physical regular frame, retain the entire internal evolution and endpoint reconstruction of the unbroken $P$ group. Through Hamiltonian order two, an interoccupation departure must transfer two quanta between two roots, as proved in [prepared higher-pair interface](prepared-higher-pair-interface.md#common-occupation-frame). Starting from $(0,0,4)$, the only such departures are

$$
P\longrightarrow M_{202}=(2,0,2),
\qquad
P\longrightarrow M_{022}=(0,2,2).
\tag{22}
$$

They occur at $r_{12}=s$ and $r_{23}=s$. A short-to-short transfer would give a negative occupation. At the symmetric limit both events occur at the same time, but each gap still has a nonzero derivative. Uniformly on the chosen fixed box,

$$
\left|\frac d{dt}(E_M-E_P)\right|\ge c_v>0,
\qquad
\frac d{dt}(E_M-E_P)=\pm\sqrt3v+O(v^{-1})
\quad\hbox{at the central events}.
\tag{23}
$$

All decorations of these bundles are retained. Other resonances encountered by the unbroken branch do not create a second-order departure. Cross-total couplings start at Hamiltonian order three. Fixed nonzero gaps away from the two windows are treated by the matched regular graph, including its virtual components; they are not counted as emitted mass.

For each first departure in (22), the interaction factor is $h^2/h=h$ and the simple-crossing oscillatory time integral has operator size $O(h^{1/2})$ on the compact phase support. One may form its local semiclassical Fourier integral operator with the actual switching canonical relation; the transversal derivative (23) gives uniform phase coordinates and the bounded $L^2$ norm after extracting $h^{1/2}$. Treat the two first-departure integrals separately even when their stationary times coincide. Their sum is $O(h^{3/2})$.

All terms with at least two order-two interaction insertions have the conservative fixed-time Dyson bound $O(h^2)$. A first order-three Hamiltonian insertion has the same $O(h^2)$ bound. Thus the genuinely emitted field leaving the regular crossing interval has

$$
\|v_{{\rm em},a,h}\|_{\rm finite\ graph}
\le Ch^{3/2}\|a\|.
\tag{24}
$$

The graphs here are fixed physical semiclassical energy and conormal graphs on the finite source class, not derivatives of a switching-time symbol in an unscaled norm. Increase the finite reconstruction order for the actual remainder as in incoming complement transfer. Propagate the emitted field through the full coupled finite contact-cluster construction. Internal contact gaps are not inverted. Its unitary block propagation and finite graph bounds preserve (24).

For the trace, localize to the existing incoming source phase plateau, on which the forward normal current is strictly positive. Denote a smooth such complete-row localization by $Z_{{\rm src},h}$. Its larger cutoff is one on the source complement used below. A finite positive-root flux estimate on this plateau yields

$$
\boxed{
\|Z_{{\rm src},h}\mathcal C_-v_{{\rm em},a,h}\|_{L^2(|t|\le b\rho)}
\le Ch^{3/2}\|a\|.
}
\tag{25}
$$

The proof uses the actual value/conormal inclusion, density and positive flux Gram in each chart of the shrinking source section. Integrating the positive current bounds the squared complete trace by the incoming squared amplitude and the retained finite residual; chart boundaries cancel in the full partition. The normal velocity is bounded away from zero on this source plateau. The finite source approximation can make the generic trace of its remainder smaller than the displayed bound. No restriction on glancing elsewhere in the full detector is needed, and an unweighted unitarity estimate alone would not prove (25).

The dressed primary term is separated from this source phase by (8) and the momentum margin, uniformly over $a$. Its pairing with the original source-phase complement is smaller than any prescribed finite power allowed by the fixed finite-source localization. All primary virtual components remain in this separated term. Thus (25) measures the genuinely emitted component which can meet the original source.

## Uniform complementary observation

Use the unchanged incoming decomposition from [incoming complement transfer](binary-incoming-complement-transfer.md#actual-source-complement). Before the local correction, it has

$$
e_{0,h}=e_{{\rm src},h}+e_{{\rm rem},h},
\qquad
\|e_{{\rm src},h}\|_{\mathcal X_h}\le Ch^3,
\qquad
\|e_{{\rm rem},h}\|_{\mathcal X_h}\le Ch^{11/2}.
\tag{26}
$$

The first term has the original source phase and time window. It includes the actual order-three discrepancy between the original filtered preparation and its higher canonical reconstruction. The compatible order-two frame does not erase this discrepancy.

The local incoming correction obeys $\|w_{-,h}\|_{\mathcal X_h(H_h^2)}\le Ch^{187/32}$, so its complete trace has graph size $O(h^{171/32})$. The physical projector's local energy symbol has temporal tail $O(h^{117/16})$ after taking the fixed derivative order $128$. These are source estimates independent of $a$.

Pair the inverse transform of $e_{{\rm src},h}$ with the regular backward family (21). The primary contribution is phase separated; (25) and Plancherel give

$$
\left|\int_{|t|\le b\rho}
\langle\mathcal C_-v_{a,h}^{\rm reg}(t),
J_-\check e_{{\rm src},h}(t)\rangle\,dt\right|
\le Ch^{9/2}\|a\|.
\tag{27}
$$

The source cutoff $Z_{{\rm src},h}$ may be inserted in this pairing with a prescribed smaller remainder. Thus the trace estimate applies exactly where it is needed.

For completeness, the remaining unit-current observation errors are uniform as follows.

| Contribution | Bound times $\|a\|$ |
| --- | --- |
| Source-projector temporal tail | $Ch^{223/32}$ |
| $e_{{\rm rem},h}$ through the ordered trace functional | $Ch^5$ |
| Incoming local correction | $Ch^{155/32}$ |
| Replacement of (21) by its true channel detector | $Ch^{9/2}$ |

The last line uses the $Ch^{-1/2}$ norm of the complete ordered physical source functional and the uniform $Ch^5\|a\|$ detector replacement. It retains any actual atom of the regular preparation. The exact channel detector is atom free because it belongs to the reducing channel.

Let

$$
M_h(a)=\langle d_{a,h},U_H(t_f)s_h\rangle.
\tag{28}
$$

The incoming mixed-current calculation, including its original coefficient $g_h$, now gives

$$
\mathcal L_h(a)
:=\sqrt{2\pi h}\int
\langle A(E)\alpha_{a,h}(E),g_h(E)\rangle\,dE
=M_h(a)+O(h^{9/2})\|a\|.
\tag{29}
$$

This is the same bounded ordered integral as in (4), rather than an asserted global $L^2$ stationary trace. The complete current first equals $M_h(a)$ and then (27) removes its actual complementary incoming pair with the stated error.

The outgoing finite-time current argument is also uniform on this fixed family. The existing escape cutoff is one on its final support; its finite backward branches fit strictly inside the original outgoing time and spatial buffers. The original source endcap estimates are unchanged. Omitted localization terms therefore obey the same operator bound in the seed norm. With the unchanged outgoing locally corrected field,

$$
\mathcal I_h(a)
:=\sqrt{2\pi h}\,
\langle U_H(-t_f)WV_ha,
\mathcal S_h[\vartheta\mathcal J_{\rm cap}U_{+,h}]\rangle
=M_h(a)+O(h^5)\|a\|.
\tag{30}
$$

The scalar cutoff $\vartheta(H)$ acts as one on this smaller prepared energy plateau up to $O(h^5)$, uniformly by the local finite-source expansion and (13). No enlargement or redefinition of $\mathcal J_{\rm cap}$, $\eta$, $U_{+,h}$, $s_h$, $b_h$ or $\beta_h$ is made in (29)--(30).

The exact normalizations (1), (4), (29), and (30) give

$$
\begin{aligned}
\langle\alpha_{a,h},\gamma_h\rangle&=d_h\mathcal L_h(a),\\
\langle\alpha_{a,h},\beta_h\rangle&=d_h\mathcal I_h(a),\\
|\langle\alpha_{a,h},r_h\rangle|&\le Ch^5\|a\|.
\end{aligned}
\tag{31}
$$

The common exact overlap $M_h(a)$ cancels before any passage asymptotic is used. Taking the supremum over unit seeds proves the actual cap-specific family estimate

$$
\boxed{\quad \|\mathsf P_hr_h\|_2\le Ch^5.\quad}
\tag{32}
$$

Unlike the earlier scalar estimate against $\alpha_h$, (32) can be applied to the normalized actual projected cap. The exact Gram bound is what makes that normalized direction a bounded seed, regardless of the growing rank.

## Projected cap observation

Set

$$
\beta_{P,h}=\mathsf P_h\beta_h.
\tag{33}
$$

The original unchanged detector obeys $|\langle\alpha_h,\beta_h\rangle|\ge c_0h^{14/3}$. Equations (7) and (19) imply

$$
|\langle\alpha_h,\beta_h\rangle|
\le\|\beta_{P,h}\|_2+Ch^{11/2},
\qquad
\boxed{\ \|\beta_{P,h}\|_2\ge c_1h^{14/3}.\ }
\tag{34}
$$

Use (5), orthogonality of $\mathsf P_h$ and (32). Then

$$
\begin{aligned}
\operatorname{Im}[g_h,\mathfrak A_h\beta_{P,h}]
&=h^{-1}\operatorname{Re}\langle\gamma_h,\beta_{P,h}\rangle\\
&=h^{-1}\left(\|\beta_{P,h}\|_2^2
+\operatorname{Re}\langle\mathsf P_hr_h,\beta_{P,h}\rangle\right)\\
&\ge h^{-1}\|\beta_{P,h}\|_2^2
\left(1-\frac{Ch^5}{\|\beta_{P,h}\|_2}\right).
\end{aligned}
\tag{35}
$$

Since $5-14/3=1/3$, the bracket tends to one. This proves

$$
\boxed{
\operatorname{Im}[g_h,\mathfrak A_h\beta_{P,h}]
\ge(1-Ch^{1/3})h^{-1}\|\beta_{P,h}\|_2^2
\ge c_2h^{25/3},
\qquad
\|\mathfrak A_h\beta_{P,h}\|_{\mathcal X_h'}\ge c_3h^{25/3}.
}
\tag{36}
$$

This observes an actual component of the original cap. It does not substitute the adjoint source $\gamma_h$ or project onto the span of the original single detector.

There is also a local physical identification of that component. From (7), (16) and (18),

$$
\boxed{
\beta_{P,h}
=d_h\mathscr F_{\rm ch}U_H(-t_f)P_{C,h}y_h+O_{L^2}(h^{11/2})
=d_h\mathscr F_{\rm ch}U_H(-t_f)P_{J,h}y_h+O_{L^2}(h^{11/2}).
}
\tag{37}
$$

Thus the component is the channel image of the actual finite-time cap vector projected onto the locally prepared physical family, up to the displayed controlled error. In particular $\|P_{J,h}y_h\|\ge c h^{25/6}$. Its seed norm is bounded by a constant times its own physical norm, by (12). The relative defect into the complement of the full reducing channel is

$$
\|(I-P_{\rm ch})P_{J,h}y_h\|
\le Ch^5\|P_{J,h}y_h\|.
\tag{38}
$$

This follows by comparing $\mathcal J_hb$ with $WC_hb$ and then using its lower Gram bound. The cap part orthogonal to the prepared family feeds its **prepared completed projection** by only $O(h^5)$ in physical norm, by (16). No bound on its full channel projection is asserted.

The relative estimate (38) and the uniform source pairing distinguish this result from an absolute fifth-order approximation to an arbitrary positive cap. At physical captured amplitude $a_h\ge ch^{25/6}$, their possible paired errors have sizes $O(h^5a_h)$ and $O(h^{9/2}a_h)$; both are $o(a_h^2)$. The earlier squared-amplitude obstruction is therefore resolved inside this particular captured subspace.

## Remaining signed component

Keep the rest of the actual cap and adjoint source:

$$
\beta_{U,h}=(I-\mathsf P_h)\beta_h,
\qquad
\gamma_{U,h}=(I-\mathsf P_h)\gamma_h.
\tag{39}
$$

All other outgoing occupations, noncaptured and delayed histories, outer excitations and their possible interference remain in these vectors. Orthogonality gives the exact decomposition

$$
\boxed{
\operatorname{Re}\langle\gamma_h,\beta_h\rangle
=\operatorname{Re}\langle\mathsf P_h\gamma_h,\beta_{P,h}\rangle
+\operatorname{Re}\langle\gamma_{U,h},\beta_{U,h}\rangle.
}
\tag{40}
$$

The first term is positive by (35). The argument does not bound the second term or claim that the full cap is mostly in the selected packet family. A sufficient next actual BFSS estimate is, for some fixed $\theta<1$,

$$
\operatorname{Re}\langle\gamma_{U,h},\beta_{U,h}\rangle
\ge-\theta\|\beta_{P,h}\|_2^2.
\tag{41}
$$

Together with (35), this would prove a nonzero ordered observation of the full original $\beta_h$. Proving (41) requires additional information about the actual uncaptured return and interference; terminal completion of the prepared family does not provide it.

Finally, (36) is an energy-averaged graph-dual statement with a generally non-energy-preserving projection. It neither evaluates the original full stationary product at a prescribed energy nor proves injectivity on the exact Hermitian core matching kernel. No positive point-spectrum conclusion follows. The substantive progress is the actual uniformly controlled captured cap component, its exact Gram construction, and the projected remainder bound (32).

No unchanged coefficient certificate or numerical test was rerun. Only document integrity checks were applied to this new note.
