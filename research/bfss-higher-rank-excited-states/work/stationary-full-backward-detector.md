# Stationary full backward detector

Date: 2026-10-16. Batch: 045. Status: a complete-Cauchy backward-detector estimate, a full-fiber contact expansion, and their combination with the new full Clifford contraction and connected exact realization. They give a nonzero local $h^{13/3}$ observation for one exact realization of the original stationary source coefficient family. The complete same-phase $D$ fiber is retained. The literal earlier complete incoming pair, arbitrary earlier duality corrections, and global radiation are not identified with this result. The unit [ENTRY](../ENTRY.md) was reread in full.

The source is the existing fixed-energy family in $\Lambda=(6,6,6,0)$ with physical conjugation sign $-1$, including its odd fixed-width shape profile and original dressed endpoints. The detector is the physical $P004$ multiplet of [the higher-pair detector](stationary-higher-pair-detector.md), supported on the image of the actual ordered $D\to M\to P004$ graph. The exit section is chosen just after both long-pair crossings. All constants may depend on the fixed large speed and the fixed nonzero lobe width.

## Complete Cauchy adjoint

On a nonglancing section use the normal quadratic form of [the stationary Poisson construction](stationary-contact-poisson-map.md):

$$
P=\tfrac12P_s aP_s+\tfrac12(P_sb+bP_s)+c-E,
\qquad P_s=-ih\partial_s,
\qquad W=aP_su+bu.
\tag{1}
$$

The coefficients include the actual metric, tangential operators and all retained internal matrices. For the pair $\mathbf u=(u,W)^t$, the conserved current is

$$
\langle\mathbf u,J\mathbf u\rangle,
\qquad
J=\tfrac12\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\tag{2}
$$

Let $C_+$ be the complete positive-root Cauchy inclusion, normalized so that $C_+^*JC_+=I$. In a graph convention $W=Zu$, it has the principal form $(V^{-1/2},ZV^{-1/2})^t$, with $V=(Z+Z^*)/2>0$; symbol products and higher normalization terms remain in $C_+$. If $F(s_+,s_-)$ is the complete Cauchy propagation and $v$ the unit outgoing coefficient, then

$$
\begin{aligned}
\langle v,C_{+,\mathrm{out}}^*JF\mathbf u_{\mathrm{in}}\rangle
&=\langle\mathbf d_{\mathrm{in}},J\mathbf u_{\mathrm{in}}\rangle,\\
\mathbf d_{\mathrm{in}}
&=F^{-1}C_{+,\mathrm{out}}v,
\qquad F^*JF=J.
\end{aligned}
\tag{3}
$$

The adjoint uses both rows. For a physical change $u=Gv$ from reference coefficients $(a_d,b_d)$, its exact Cauchy lift is

$$
\mathcal M_G=
\begin{pmatrix}
G&0\\
a[P_s,G]+bG-aGa_d^{-1}b_d&aGa_d^{-1}
\end{pmatrix}.
\tag{4}
$$

In particular the lower-left derivative is $-ih\partial_sG$ when $a=a_d=I$ and $b=b_d=0$. The original $\exp(hS_\rho)$ and the cubic retained endpoint identification must be lifted by (4), not only applied to the value row. Finite-order physical reconstructions have the corresponding differentiated lift. Their current Gram is normalized to the chosen order, and the inverse normalization is applied to the coefficient of the same physical source. This operation changes coordinates, not the input state.

The following estimates are first for these normalized retained variables. Their use for an exact physical stationary field uses the complete-Cauchy comparison of [the connected source realization](stationary-connected-source-realization.md). A bulk norm estimate alone is not silently promoted to that precision.

## Fixed-support exceptional estimate

Write the complete contact cluster as $\mathcal Q\oplus\mathcal E$, where $\mathcal Q=P002\oplus T111\oplus D220$ and $\mathcal E=A400\oplus B040$. The $P002$ fiber vanishes after the actual type/sign projection. Every decoration of the other occupations remains. On the source support,

$$
\epsilon/4<|C|<3\epsilon/4,
\qquad
a=R/\sqrt2+\sqrt{3/2}C,
\qquad b=R/\sqrt2-\sqrt{3/2}C.
\tag{5}
$$

At the principal contact section, $V_T=V_D=2(a+b)$, whereas

$$
\boxed{
V_A-V_T=2(a-b)=2\sqrt6 C,
\qquad V_B-V_T=-2\sqrt6 C.}
\tag{6}
$$

Thus, for fixed $\epsilon$ and sufficiently small $h$, all $\mathcal E$--$\mathcal Q$ gaps are bounded below by $c_\epsilon>0$ on $|t|\le\rho=h^{5/16}$ and on a small fixed microlocal enlargement of the source support. The actual force changes shape by $O(\rho^2)$ there. Positive-root differences have the same lower bound up to bounded positive velocity factors.

The [exact contact support rule](stationary-contact-selected-history.md#exact-occupation-support) says that the cross block begins at Hamiltonian order $h^2B$. Solve its bounded-gap homological equation on this support and use the smooth retained transformation $I+h^2S_2+\cdots$. In the transformed positive-flux equation the remaining cross generator is $O_\epsilon(h^2)$; commutators with the retained $hC$ coefficient are included. Over the contact interval its first action is $O_\epsilon(h^2\rho)$. Both endpoint changes have size $O_\epsilon(h^2)$ and are retained. Therefore the actual source, initially in $\mathcal Q$ in its specified contact convention, obeys

$$
\boxed{
\|a_{A,h}\|+\|a_{B,h}\|\le C_\epsilon h^2.}
\tag{7}
$$

Equation (7) also follows from operator integration by parts with the exact root gap. It does not require the endpoint coefficient to vanish. It improves the unrestricted estimate $O(h\rho)$ precisely because the actual source avoids $C=0$ by a fixed distance. It asserts no uniform estimate as $\epsilon\downarrow0$, and removes no exceptional occupation from the retained equation.

## Whole double-pair norm

For later remainder bounds a full leading $D$ tensor is unnecessary. The aspect-adapted source is exactly dark for the linear value vertex. Before applying any Cartan selection, its transported first action has the form

$$
q_{DT}(t)J=t^2a_2+t^3a_3+O(t^4),
\qquad
\text{first angular term}=h a_0+\text{controlled remainder}.
\tag{8}
$$

The coefficients now act on the complete $D$ fiber. Divide the value term by the actual quadratic contact gap. Its constant quotient is canceled by the original matched endpoint, exactly as in [the source-family calculation](stationary-contact-source-family.md#remainder-conversion). The derivative of the remaining smooth quotient is bounded. Bounding the remaining integral absolutely gives $O(h\rho)$; the angular and first $hB$ actions have the same bound. The through-focus comparison, endpoint remainder, and higher histories have the bounds established in [the retained passage](stationary-contact-retained-passage.md) and [the selected-history estimate](stationary-contact-selected-history.md), before any norm-decreasing final fiber projection. In particular their relevant powers are $h^{11/8}$, $h^{57/40}$ and higher.

Consequently the complete matched contact output satisfies the useful coarse estimate

$$
\boxed{\|a_{D,h}\|\le C_\epsilon h\rho=C_\epsilon h^{21/16}.}
\tag{9}
$$

This coarse estimate does not identify the unselected Cartan coefficients or show that their subsequent detector pairing is zero. The continuation from the shrinking contact endpoint to a fixed entrance section uses the same matched outgoing contact convention; a bare endpoint component is not an additional freely launched occupation.

## Full contact expansion

The retained contact argument extends to the complete $D$ fiber before its final Cartan projection. Write its exact relative scalar frequency as

$$
\delta_E=t^2(\kappa+\kappa_1t+O(t^2)),\qquad
\frac{q_{DT}(t)J}{\delta_E}
=\frac{a_2}{\kappa}
+t\left(\frac{a_3}{\kappa}-\frac{\kappa_1a_2}{\kappa^2}\right)
+O_{\mathcal G}(t^2).
\tag{9a}
$$

The coefficients $a_2,a_3$ are now the complete transported matrix jets. No Cartan-degree restriction is used to delete a component. In particular $a_2$ need not vanish even at the central point. The exact first-action identity is still

$$
-i\int e^{i\Phi/h}q_{DT}J\,dt
=-h\left[e^{i\Phi/h}\frac{q_{DT}J}{\delta_E}\right]
+h\int e^{i\Phi/h}\partial_t\left(\frac{q_{DT}J}{\delta_E}\right)dt.
\tag{9b}
$$

The full original two-row endpoint cancels the boundary in (9b). Thus the constant $a_2/\kappa$ produces no bulk term of order $h$, regardless of its Cartan type. Let $a_0$ denote the complete constant order-$h$ amplitude after the Born sign has been included. It contains the angular term, the full canonical second-order contact value $-i b_0J$, and all root, flux and connection contact corrections. Then define

$$
\boxed{
\mathcal K_D(z)=c_0\kappa(z)^{-1/3}
\left[a_0(z)+\frac{a_3(z)}{\kappa(z)}
-\frac{\kappa_1(z)a_2(z)}{\kappa(z)^2}\right],
\qquad c_0=3^{-1/6}\Gamma(1/3).}
\tag{9c}
$$

This definition keeps every off-center contact symbol. The signed symmetric flow convention has $\kappa_1=0$, but (9c) does not require that coordinate choice.

The proof of the remainder does not use Cartan projection. The exact Herglotz dark identity applies to the full source and gives the inner first-action bound $O(h+r^2)$ after the frozen internal generator is retained. Hence its integrated inner error is $O(hr_*+r_*^3+r_*^5/h)$. The full occupation-diagonal matching error is $O(h^{4/5})$ and multiplies the full off-occupation passage norm $O(\rho^2)$, giving $h^{57/40}$. The first-star support makes the two-first-edge $T\to D$ word exactly zero on every fiber. The bounds for three edges, mixed second coefficients, and exceptional return are likewise full matrix norm bounds.

The only use of the former Cartan selection in the retained proof was to simplify the central value of $a_2,a_3,b_0$ and identify its selected tensor. It is not needed for division, endpoint matching or the norm remainder. Here the full smooth $b_0$ is retained; its variation has size $O(h|t|+h^2)$ on the fixed source graphs. The full angular correction is retained as well, with its outer remainder $O(h^2/|t|)$.

There is no omitted leading shape derivative of the fixed profile. The source-family calculation of the implicit root derivatives gives $\partial_{P,Q}r_j=O(t)$ and $\partial_{P,Q}(r_T-r_D)=O(t^3)$ on the central Lagrangian. The relative scalar shape transport differs by $O(t^4)$. The momentum derivative of the first off-occupation root vertex is $O(t^2)$, so its Weyl action on $g_\epsilon$ is $O_\epsilon(ht^2)$. A derivative from the second-order coefficient has an additional factor of $h$. These are the same pre-projection estimates as in [the source-family derivative calculation](stationary-contact-source-family.md#incoming-realization). The angular derivative acts on the finite coefficient, since $g_\epsilon$ is angle independent. Shape dependence of the full contact matrices stays in (9c).

The resulting full-fiber error is bounded by exactly the same ledger:

$$
\begin{aligned}
C_{E,\epsilon}\bigl(&h^2\rho^{-2}
+h\rho^2(1+|\log h|)+\rho^5+h^2|\log h|\\
&+h^{4/5}\rho^2+hr_*+r_*^3+r_*^5/h\\
&+\rho^6+h\rho^3+h^2\rho^2+h^2\rho\bigr)
\le C'_{E,\epsilon}h^{11/8}.
\end{aligned}
\tag{9d}
$$

The paired inner constant boundary in (9b) costs only $hr_*+r_*^3$; it is not omitted. The complete endpoint root/current remainder is $h^2\rho^{-2}$. Therefore

$$
\boxed{
a_{D,h}^{\rm full}
=h^{4/3}\mathcal V_{D,h}[g_\epsilon\mathcal K_D]
+O_{E,\epsilon}(h^{11/8})
}
\tag{9e}
$$

in the same physical current norm, before any Cartan selection. The [complete matched continuation](stationary-matched-contact-continuation.md) preserves this expansion from $+\rho$ to a fixed small section. Its dark first-action tail is $O(h^2\rho^{-2})$: after boundary cancellation the residual amplitude is $h$ times a smooth function and $\delta_E\asymp t^2$, so one nonstationary integration gives that bound. The matched interaction has integrated norm $\eta\le Ch/\rho$, so every term with at least two actions is also at most $Ch^2\rho^{-2}$. The complete contact column differs from its diagonal $T$ reference by $O(\rho^2)$ on the inherited graph family. The generic first-action bound $h^2\rho^{-4}$ applied to that actual difference again gives $h^2\rho^{-2}$. Thus all columns, the already emitted $D$, and both endpoints are included; the error remains $O(h^{11/8})$. Equation (9e), with its full within-$D$ diagonal transport, is the secondary input in this matched convention.

## Backward occupation row

The [simple-switch construction](stationary-simple-switch-operator.md) provides a complete one-switch operator of order $h^{3/2}$ and a partial-interval bound of that order, uniformly over constant endpoints in its adapted crossing coordinate. All occupation-diagonal internal evolution is retained exactly. At the secondary entrance, the genuine backward rows of the $P004$ detector have the following orders in the common occupation frame:

| Row | First mechanism | Sufficient bound |
| --- | --- | --- |
| $P004$ | Unbroken dressed branch | $O(1)$ |
| $M202,M022$ | One order-$h^2$ pair transfer | $O(h^{3/2})$ |
| $D220$ | Two separated ordered pair transfers | $h^3\mathcal C_{D,h}^*v+O(h^{7/2})$ on its graph neighborhood |
| $A400,B040$ | Two transfers of the same short-root pair | $O(h^{5/2})$ |
| Other total occupations | First supported cross-total Hamiltonian term is order three | $O(h^2)$ generally; $O(h^{5/2})$ at a transverse first departure from $P$ |

The first row is the entire dressed unbroken branch, including its virtual oscillator components. Its difference from a bare $P004$ vector can be $O(h)$, so it must not be included in a purported $O(h^{3/2})$ emitted remainder.

For the exceptional rows the conservative $h^{5/2}$ bound is enough. A minimal $A400\to M202\to P004$ word has two generator factors $h$. Apply the uniform partial-interval one-switch estimate to an outermost integration, and bound the other fixed-length integral in norm. This gives $h^2\sqrt h$. The same argument applies to $B040$. The two equal pair gaps have the same adapted crossing coordinate. No assertion of two independent oscillatory gains at their coincident corner is needed.

A direct Hamiltonian term through order three cannot change $A400$ to $P004$, or $B040$ to $P004$: the distance is eight, and the only maximal third-order words use two triangle changes and one rootwise pair change. Two triangle changes alter a given root occupation by at most two; the remaining pair change cannot simultaneously supply the two required changes of four. Three triangles have the wrong rootwise parity. This is the support argument of [the full prepared-state continuation](complete-contact-higher-pair-observation.md). A direct order-four term has generator size $h^3$, already smaller than the conservative bound. Higher words are smaller by the same bounded partial-interval argument.

Combining this bound with (7) gives

$$
\boxed{
|\text{exceptional contact contribution}|\le C_\epsilon h^{9/2}
=o(h^{13/3}).}
\tag{10}
$$

The crude $h\rho$ contact estimate would instead have given $h^{61/16}$ with this conservative row bound, which is insufficient. Even a sharper $h^3$ secondary estimate combined with $h\rho$ would give only $h^{69/16}$, still below the required exponent $13/3$. The fixed-support improvement is substantive.

## Source-phase exclusion

The detector cutoffs are imposed at its outgoing section and pulled back by the actual backward canonical relations. They are not additional projections imposed on the original incoming state. The [competing-history geometry](stationary-competing-history-geometry.md) computes, at the symmetric limiting contact and large fixed speed $w$, the reverse source velocities

$$
\begin{aligned}
\dot a_{P,\mathrm{back}}(0)
&=\frac Aw\left(4\sqrt3-2\operatorname{arsinh}\sqrt3\right)+O(w^{-3}),\\
\dot a_{M,\mathrm{back}}(0)
&=\frac Aw\left(2\sqrt3-\operatorname{arsinh}\sqrt3\right)+O(w^{-3}).
\end{aligned}
\tag{11}
$$

Both are positive; the actual source has $\dot a(0)=0$. The calculation compares phase points at equal section position, not only trajectories at equal elapsed time. Fix the speed, then sufficiently small shape support and microlocal neighborhoods. The separation remains positive on the support and after backward transport to the original incoming section. A fixed smooth semiclassical phase cutoff separating these compact sets therefore gives arbitrary-order pairing decay for the fixed smooth source family and for its properly supported physical reconstruction.

There is an essential stationary qualification. The backward $P004$ ray does cross the spatial contact $q=0$ before it reaches the original incoming section $q=-\rho$. Its entire collinear contact cluster must be propagated. On the fixed off-symmetric lobes its exactly resonant ladder is

$$
(4-k,4-k,k),\qquad k=0,1,2,3,4,
\qquad V(0)=4(a+b).
\tag{11a}
$$

All these branches have the same characteristic covector at that contact. Their common collinear fast energy $4(a+b)$ also differs from the original $T$ energy $2(a+b)$, giving a fixed positive-normal-root separation of order $1/w$ at fixed energy. The mismatch in (11) persists after the small crossing-time adjustment needed to compare the same spatial section. On the shrinking interval to $q=-\rho$, their bounded forces change $p_a$ by $O(\rho)$, so the fixed nonzero source momentum gap persists. Include every decoration, the complete internal contact evolution, and the correlated virtual dressing in this excluded group. Its internal contact transitions need not be $O(h^{3/2})$; no such smallness is assumed. Additional accidental equal-spacing levels have gaps proportional to the fixed nonzero $C$ or a fixed positive spacing, and are included in the local gapped reconstruction. The reverse $M202$ ladder is $(4-k,2-k,k)$ for $0\le k\le2$, and $M022$ has its reflected ladder. These have the common $M$ covector in (11); even without excluding them, bounded full contact evolution preserves their inherited $O(h^{3/2})$ norm.

Thus this whole order-one reverse contact group and the one-switch $M$ group have negligible pairing with the entire original source graph, including its virtual components. Treating an $O(h)$ virtual $M$ coefficient in the reconstruction as an independent launched $M$ wave would discard this phase and Cauchy correlation and create a spurious $h^{5/2}$ contribution. The analogous higher-occupation artifact is excluded in the same common reconstruction convention.

The directly propagated $T$ background is also separated from the chosen early outgoing detector. At an exit $z/A=S$ just above $\sqrt3$, the same geometry gives

$$
\dot a_T-\dot a_{DP}
=\frac Aw\left[2L-4\sqrt3+3S-\operatorname{arsinh}S\right]+O(w^{-3}),
\qquad L=\operatorname{arsinh}\sqrt3.
\tag{12}
$$

At $S=\sqrt3$ the bracket is $L-\sqrt3<0$. Choose the exit close enough to that value to preserve the gap. The direct $T/P004$ resonance $r_{12}+r_{23}=3s$ lies later and is not crossed before this exit. This controls the intact background; it is not a claim that every emitted $T$ history has the same phase.

## Emitted background estimate

On the fixed noncollinear corridor, the supported changes of total occupation through Hamiltonian order two have nonzero gaps. This follows from the actual degree/neutrality calculation in [the common occupation frame](prepared-higher-pair-interface.md#common-occupation-frame). Removing precisely these nonresonant entries leaves cross-total generator size $O(h^2)$. All within-total resonant matrices remain.

For an intact $T$ input, a cross-total insertion into $A$ or $B$ has norm at most $Ch^2$, without requiring a simple-crossing gain. Its subsequent $P$ row has norm $O(h^{5/2})$, giving $O(h^{9/2})$. An insertion into $D$ followed by the separated two-switch row is smaller, $O(h^5)$, away from the contact contribution already included in $a_{D,h}$.

The potential differences for an insertion into the two one-switch intermediates are

$$
V_{202}-V_T=s+r_{12}-r_{23}>0,
\qquad
V_{022}-V_T=s+r_{23}-r_{12}>0.
\tag{13}
$$

They are bounded below on the compact regular corridor by the strict triangle inequalities. Matched operator integration by parts therefore improves a Hamiltonian order-three $T\to M$ insertion from $h^2$ to $h^3$; after one pair switch the bound is again $h^{9/2}$. For an ordered two-insertion word, its moving upper boundary collapses the two vertices and carries the $T/P$ phase, whose gap is nonzero before the exit; one more nonstationary integration controls that term. The fixed lower boundary is retained in the common endpoint frame, while the remaining two-insertion integral admits the uniform partial pair-switch bound with the other insertion outside its amplitude. Thus no time-dependent upper boundary is treated as a freely propagated $M$ wave. The direct $T\to P$ row has the same nonzero gap, and its endpoint pieces are covered by the source-phase exclusion above.

A path from $T$ through a different total occupation and back to $P$ in the fixed noncollinear corridor requires at least two cross-total insertions. Their raw size is $h^4$. The first departure from the backward $P$ branch there has a simple positive-root crossing in the high-speed regular phase tube and supplies one uniform $\sqrt h$ gain, or a full $h$ gain if it is nonresonant. For a fixed finite occupation enlargement, this transversality follows by differentiating
$V_n-V_P=n_{12}r_{12}+n_{23}r_{23}+(n_{13}-4)s$: on this fixed corridor the short-root derivatives are positive to leading high-speed order, whereas the long-root derivative is lower order. If both short occupations vanish, the gap has no zero except the retained $P$ block. The same partial-interval argument, with the other insertion outside the integrated amplitude, consequently bounds these histories by $O(h^{9/2})$. The reverse contact portion is handled separately by (11a), not by extending this transverse-crossing estimate through $q=0$. Histories beyond the finite enlargement are controlled by the finite-source remainder at the chosen physical reconstruction order, not by an inverse across an artificial oscillator boundary.

These bounds require the compact phase tubes containing the actual finite histories and the matched retained endpoint convention. They do not justify projecting an arbitrary external $L^2$ state onto the source tube and declaring its complement zero.

## Complementary phase input

Let $Q_{D,h}$ equal one on an open neighborhood of the inverse two-switch graph of the detector. This is chosen from the detector. The leading order-$h^3$ backward $D$ row satisfies

$$
(1-Q_{D,h})\mathcal C_{D,h}^*v=O(h^N)
\quad\text{for every fixed }N.
\tag{14}
$$

This is the ordinary separated canonical-support statement for a properly supported graph operator. The remaining $D$ row is bounded by $Ch^{7/2}$ on the relevant compact finite-source region, including additional histories. Pairing it with (9) costs only

$$
Ch^{7/2}h^{21/16}=Ch^{77/16}=o(h^{13/3}).
\tag{15}
$$

Thus the cutoff used in the isolated operator estimate can be inserted in this dual pairing without replacing the input. A bare estimate for $\mathscr T_{PD}Q_D$ alone would not prove (14) or control a complementary incoming phase; the backward canonical relation and its higher-history bound are the additional ingredients.

For an original reconstruction mismatch $e_h$ with complete-Cauchy norm $O(h^3)$ and the same source microlocal support, the entire dressed reverse contact group (11a) is excluded by (11). After removing that whole group, the genuinely emitted backward remainder has norm $O(h^{3/2})$. Subsequent full contact evolution of each of those smaller rows is bounded in the complete positive-current norm and introduces no loss. Hence

$$
|\langle\mathbf d_{\mathrm{in}},Je_h\rangle|
\le Ch^{9/2}+O(h^N).
\tag{16}
$$

Equation (16) is a paired comparison. It requires both the $h^3$ Cauchy estimate and the support property of that exact mismatch. It does not follow from a bulk $O(h^3)$ estimate alone and does not identify a new high-order preparation with the original one in norm at precision $o(h^{13/3})$.

The [connected source realization](stationary-connected-source-realization.md#exact-original-coefficient) supplies these hypotheses for its selected exact family $\widehat{\mathcal P}_{5,h}$. It preserves the original reference extractor exactly, $\Gamma_{2,h}\mathcal C_-\widehat{\mathcal P}_{5,h}=I$, and its complete incoming-pair discrepancy splits as $e_h^{\rm src}+e_h^{\rm rem}$, with source-microlocal norm $O(h^3)$ and unrestricted norm $O(h^{9/2})$, respectively. Equation (16) controls the first part; bounded complete current controls the second. The exact backward detector has the same $O(h^{9/2})$ correction bound. Hence the physical comparison for this one connected realization is $O(h^{9/2})$. It is an exact realization of the original coefficient family, not a claim that every earlier nonunique exact correction, or the literal old complete incoming pair, is unchanged.

## Full same-phase observation

For that selected exact original-coefficient family, using the matched contact continuation, the preceding estimates reduce the actual observation to

$$
\boxed{
\langle V_{P,h},u_{\mathrm{orig},\mathrm{out}}\rangle_{\mathrm{fl}}
=h^3\langle\mathcal C_{D,h}^*V_{P,h},a_{D,h}^{\mathrm{full}}\rangle
+O(h^{9/2})+O(h^{77/16}).}
\tag{17}
$$

Here $\mathcal C_{D,h}$ denotes the order-zero leading two-switch graph operator. The physical comparison is included in the displayed $O(h^{9/2})$ term. The original source coefficient remains intact. Formula (17) retains every decoration and the complete Cartan coefficient in $a_D^{\mathrm{full}}$.

Equivalently, let $\mathscr S_{c,DT}$ be the original complete contact map into the matched $D$ coefficient, including its outgoing contact continuation and both endpoint Cauchy rows. The surviving detector row pulled all the way back to the original incoming $T$ coefficient is

$$
h^3\mathscr S_{c,DT}^*\mathcal C_{D,h}^*V_{P,h}.
\tag{17a}
$$

This is an adjoint of the existing source map, not a new $D$ preparation. The complete fiber contraction appears inside this actual incoming row.

Write $\Pi_3$ for the selected Cartan type used in the earlier contact law. The leading pairing is exactly

$$
\langle\mathcal C_D^*V_P,\Pi_3a_D\rangle
+\langle\mathcal C_D^*V_P,(1-\Pi_3)a_D\rangle.
\tag{18}
$$

The second term has the same scalar canonical relation as the first and cannot be removed by (11)--(14). The leading pair-transfer matrices are Cartan-free at an instantaneous event, but the actual internal transport between the contact and that event contains Yukawa factors. The [new full contact contraction](stationary-full-contact-higher-pair-coefficient.md) evaluates both terms. On its unit witness $p_{\rm col}=p_d\otimes c_{\rm col}$, the two-order sum obeys

$$
\left\langle p_{\rm col},M(s_*)U_w\mathcal K_DC_0\right\rangle
=\frac{c_0\kappa^{-1/3}}{a^{3/2}w s_*^4}
\left(40\sqrt6-48+O(w^{-2})\right)\ne0
\tag{19}
$$

at sufficiently large fixed speed. The Cartan-zero and Cartan-one contributions in (18) have the same inverse-speed order as the previously selected term; they are included in (19), not suppressed by a norm bound.

On the actual positive-lobe fundamental chart, the chronological product has one half of the $M$-sum as its central limit. Its two simple-switch factors are nonzero, and all scalar actions, intermediate internal transport and half-densities use the actual graph. Smooth dependence therefore preserves the nonzero full principal image on sufficiently small fixed profile support. Its Weyl extension uses the original physical discrete action. Denote this complete leading outgoing image by $W_h$ and normalize the detector by its exact Gram, $V_h=W_h(W_h^*W_h)^{-1/2}$. The full profile and the complete finite magnetic multiplet are retained. The fixed-profile argument in [the detector normalization](stationary-higher-pair-detector.md#matched-half-density) applies to this full image with no additional power of $h$.

Combining (9e), (17) and (19) gives, for a normalized nonzero source column and its matched normalized detector,

$$
\boxed{
\langle V_h,\mathcal C_+u_h\rangle_{\rm fl}
=h^{13/3}d_h+O(h^{35/8}),
\qquad d_h\ge d>0.}
\tag{20}
$$

The detector phase makes $d_h$ positive. The full contact error contributes $h^3h^{11/8}=h^{35/8}$; all errors in (17) and the exact physical comparison have larger exponents. Equation (20) has precisely the source-realization and local scope of [the original-coefficient observation theorem](stationary-original-higher-pair-observation.md). It asserts a selected nonzero source/detector observation, not a lower bound for every source direction or equality to an arbitrary earlier exact correction.

No compact whole cutoff source is identified with outgoing radiation. This is a local Cauchy observation, and it supplies no global core-reachability or outgoing-radiation theorem.

## Inventory

Only this new Markdown note was written in this branch during batch 045. No script, generated data, old certificate, STATUS, report, ENTRY or commit was changed. Existing descendant reactivation was unavailable because the agent thread limit had been reached; the calculation was done directly and coordinated with the geometry, full-fiber and physical-comparison work.
