# Stationary outgoing Green gluing

Date: 2026-10-16. Batch: 049. Status: an exact physical Green comparison converts a controlled stationary connecting tube into a nonzero fixed-section resolvent probe. The construction and error formula specify the complete entry trace that must match, including its $\sqrt L$ normalization, the finite physical selection, and the effect of the graph FIO. The Green theorem is proved below; its use requires the full stationary operator realization and differentiated entry estimates stated explicitly here. The existing eikonal and transverse moment bounds alone are not substituted for those requirements. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [growing physical detector](quartic-growing-physical-detector.md), its [uniform transfer](growing-tube-profile-transfer.md), the [exact periodic eikonal](exact-periodic-outgoing-eikonal.md), and the [nonlinear transverse transport](nonlinear-transverse-flux-transport.md). The complete 45-dimensional normal expression, full Clifford transport, fixed ordinary representation, canonical-conjugation sign, and inherited half-return are retained.

## Physical entry pair

Put

$$
\epsilon=h^{1/3},\qquad E=\epsilon^{-4},\qquad
T_h=E(P_h-1),\qquad z=x+i\eta,\quad\eta>0,
\qquad R_h(z)=(T_h-z)^{-1}.
\tag{1}
$$

The operator $T_h$ is self-adjoint and unitarily equivalent to the original BFSS Hamiltonian minus $E$. The offset $z$ remains fixed. Choose the accepted $L=h^{-1/30}$ and write $r_0=\epsilon L$ for the entry radius in the unit-energy physical canonical chart.

Let $f_*$ be the fixed compact forcing profile from the growing-detector theorem. For one of the actual finite selection maps $A_h$, define

$$
F_h=A_hI_hf_*,\qquad
p_h^{\mathrm{old}}=A_hI_ha_L,\qquad q_h^{\mathrm{old}}=A_hI_hb_L,
\qquad W_h=R_h(z)F_h.
$$

The identity selection is allowed. Use either this original bounded probe pair or an actual resummed pair $p_h,q_h\in D(T_h)$ satisfying $\|p_h-p_h^{\mathrm{old}}\|+\|q_h-q_h^{\mathrm{old}}\|=o(1)$. The source $F_h$ remains unchanged. The resolvent norm bounds the corresponding change of the detector by

$$
|\beta_h-\beta_h^{\mathrm{old}}|
\le M_F\left(\|p_h-p_h^{\mathrm{old}}\|
+\eta^{-1}\|q_h-q_h^{\mathrm{old}}\|\right)=o(1).
$$

Thus the accepted theorem supplies, after reducing its positive constant if necessary, constants independent of the finite selected index such that

$$
0<m_F\le\|F_h\|\le M_F,
\qquad
\left|\beta_h\right|\ge b>0,
\qquad
\beta_h=\langle p_h,F_h\rangle-\langle q_h,W_h\rangle
\tag{2}
$$

for all sufficiently small allowed $h$. Keep the actual source and the same $A_h$ throughout the comparison. No source is normalized separately inside the Green identity.

The exact entry source associated with this pair is

$$
\boxed{
J_{\mathrm{in},h}=(T_h-\overline z)p_h-q_h,
\qquad
\beta_h=\langle J_{\mathrm{in},h},W_h\rangle.
}
\tag{3}
$$

The second equality follows from self-adjointness and $(T_h-z)W_h=F_h$. For the original probe pair the growing transfer gives

$$
J_{\mathrm{in},h}^{\mathrm{old}}=A_hI_hj_L+o_{L^2}(1),
\qquad
\|J_{\mathrm{in},h}^{\mathrm{old}}\|\le C\sqrt L.
\tag{4}
$$

Thus matching $A_hI_hj_L$ up to $o(1)$ suffices when the original pair is used. For a resummed pair, its own exact operator identity supplies the complete source row (3) and its $O(\sqrt L)$ bound. The norm comparison of bounded probes does not by itself compare these two source rows in graph norm, and no such comparison is needed when the connecting tube matches the resummed row directly. Matching a normalized shell vector without its norm does not establish the target.

## Green comparison

Suppose the physical construction produces $V_h\in D(T_h)$ and an outer source $J_{\delta,h}\in L^2$ such that

$$
\boxed{
(T_h-\overline z)V_h
=-J_{\mathrm{in},h}+J_{\delta,h}+e_h,
\qquad
\|V_h\|\le C L^{-1/2},\qquad \|e_h\|\longrightarrow0.
}
\tag{5}
$$

Here $\delta>0$ is fixed before $h\to0$, and the outer section is $r\asymp\delta$ in the unit-energy canonical chart. Assume also the complete commutator bound

$$
\|J_{\delta,h}\|\le C_\delta\sqrt{\delta/\epsilon}.
\tag{6}
$$

Pair (5) with $W_h$. The exact physical domain identity gives

$$
\boxed{
\langle J_{\delta,h},W_h\rangle
=\beta_h+\langle V_h,F_h\rangle-\langle e_h,W_h\rangle.
}
\tag{7}
$$

Consequently

$$
\left|\langle J_{\delta,h},W_h\rangle-\beta_h\right|
\le M_F\left(\|V_h\|+\eta^{-1}\|e_h\|\right)=o(1).
\tag{8}
$$

This uses the unnormalized entry pairing, bounded below by the fixed number $b$. The stationary residual need only be $o(1)$; it is not required to be smaller than the normalized entry response $L^{-1/2}$.

For small $h$, (2) and (8) imply $|\langle J_{\delta,h},W_h\rangle|\ge b/2$, so $J_{\delta,h}\ne0$. Let $\Pi_{\delta,h}$ be the orthogonal projection onto its one-dimensional span, and normalize only the original source, $\widehat F_h=F_h/\|F_h\|$. Equations (6)–(8) prove

$$
\boxed{
\|\Pi_{\delta,h}R_h(z)\widehat F_h\|
\ge\frac{b}{2M_FC_\delta}\sqrt{\epsilon/\delta}
=c_\delta\sqrt\epsilon
=c_\delta h^{1/6}=c_\delta E^{-1/8}.
}
\tag{9}
$$

More generally, before taking $h$ small, the numerator is bounded below by
$|\beta_h|-M_F(\|V_h\|+\eta^{-1}\|e_h\|)$ whenever this expression is positive. This is the exact error budget for the physical response conclusion.

## Cutoff construction

Here is the stationary input that realizes (5), including its signs. In one common canonical chart let $\Phi_h$ be the proposed full stationary outgoing germ on $r_0/2<r<3\delta$, with the exact eikonal, periodic full-fiber transport, corrected transverse evolution, and invariant transverse cutoffs. Its flux normalization must agree with the packet used to form (2). One may normalize that common packet to unit flux once, before forming the source and the entry pair; no additional normalization is made after cutting the connecting tube.

Let $\mathbb T_h$ denote the complete original-energy operator in this chart and $\Gamma_h$ its physical realization, including the graph FIO and fixed physical cutoff. Choose a real smooth $\zeta$ equal to one below $1$ and zero above $2$, and use the radial cutoffs

$$
\chi_{\mathrm{in}}(r)=\zeta(r/r_0),\qquad
\chi_\delta(r)=\zeta(r/\delta),\qquad
\kappa_h=\chi_\delta-\chi_{\mathrm{in}}.
\tag{10}
$$

Then $\kappa_h$ vanishes below $r_0$ and above $2\delta$, and is one between $2r_0$ and $\delta$. It also equals $(1-\chi_{\mathrm{in}})\chi_\delta$. Using the difference in (10) makes the commutator splitting exact even for a pseudodifferential chart operator:

$$
(\mathbb T_h-\overline z)(\kappa_h\Phi_h)
=\kappa_h(\mathbb T_h-\overline z)\Phi_h
-[\mathbb T_h,\chi_{\mathrm{in}}]\Phi_h
+[\mathbb T_h,\chi_\delta]\Phi_h.
\tag{11}
$$

Define the unselected physical tube and outer source by

$$
V_h^0=\Gamma_h(\kappa_h\Phi_h),\qquad
J_{\delta,h}^0=\Gamma_h[\mathbb T_h,\chi_\delta]\Phi_h.
\tag{12}
$$

Proper local extensions of the germ and the fixed phase cutoffs are part of the realization; their errors must be included in its operator estimate. Write $J_{\mathrm{in},h}^0$ for (3) with $A_h=I$. The required residual is the sum of three concrete terms:

$$
\begin{aligned}
e_h^0={}&\Gamma_h\kappa_h(\mathbb T_h-\overline z)\Phi_h\\
&+\left[T_h\Gamma_h(\kappa_h\Phi_h)
-\Gamma_h\mathbb T_h(\kappa_h\Phi_h)\right]\\
&+J_{\mathrm{in},h}^0
-\Gamma_h[\mathbb T_h,\chi_{\mathrm{in}}]\Phi_h.
\end{aligned}
\tag{13}
$$

Each term in (13) must tend to zero in physical $L^2$ before invoking (9). The first is the stationary bulk residual, including longitudinal derivatives. The second is the actual operator/FIO and cutoff error. The third is the complete differentiated entry source comparison. This last requirement is stronger than agreement of the transverse amplitude at one entry section.

The exact unit-flux density is comparable to $\epsilon\,dr/r^2$, uniformly for $r_0\le r\le2\delta$. It gives

$$
\|\kappa_h\Phi_h\|^2
\le C\epsilon\int_{r_0}^{2\delta}\frac{dr}{r^2}
\le\frac C L,
\tag{14}
$$

so a bounded physical realization supplies the norm in (5). An $O(h^2)$ compact FIO operator error, scaled by $E=\epsilon^{-4}$, contributes only $O(\epsilon^2L^{-1/2})$ here. Other cutoff errors must satisfy their own graph estimates.

A stationary construction at the real central energy suffices for this comparison: the omitted $-\overline z\kappa_h\Phi_h$ has norm $O(|z|L^{-1/2})$. No complex eikonal or attenuation approximation is needed merely to obtain (5) at a fixed nonreal offset.

The candidate tube vanishes near the source in canonical normal radius. After the graph FIO, literal disjoint physical configuration supports are unnecessary for (7): equation (14) already gives $|\langle V_h,F_h\rangle|=O(L^{-1/2})$. Thus neither sharp support of an FIO nor a new localization assertion for a selected quotient is used.

## Complete outer trace

For an outer cutoff changing on width comparable to $\delta$, the leading original-energy velocity is

$$
v_{\mathrm{phys}}(r)=\frac{r^2}{\sqrt{21}\epsilon}(1+O(r)).
$$

Together with (14), this gives the scale

$$
\left(\frac{\delta}{\epsilon}\right)^2
\left(\frac{\epsilon}{\delta}\right)
=\frac{\delta}{\epsilon}
\tag{15}
$$

for the squared outer commutator norm. To turn this scale into (6), the stationary realization must control the complete radial conormal trace, not only the central velocity.

For example, a sufficient semiclassical bound on the outer collar is

$$
\|\Phi_h\|_{r\asymp\delta}\le C\sqrt{\epsilon/\delta},\qquad
\|\operatorname{Op}_h(\partial_{p_r}p_{\mathrm{cl}})\Phi_h\|_{r\asymp\delta}
\le C\delta^2\sqrt{\epsilon/\delta},
\tag{16}
$$

with the corresponding finite coefficient and remainder bounds. The first commutator symbol carries $hE=\epsilon^{-1}$ and $\chi_\delta'=O(\delta^{-1})$, so (16) gives $C\sqrt{\delta/\epsilon}$. Terms containing a second cutoff derivative carry $h^2E=\epsilon^2$ and are smaller at fixed $\delta$. The transverse moment bounds control every retained transverse contribution to (16); the radial derivative of the stationary amplitude must also be included. The finite matrix and connection terms are retained in the same operator estimate.

The probe in (9) is the actual physical vector (12), after selection if present. Its canonical localization at $r\asymp\delta$ does not make it a sharply supported configuration-space annulus after the FIO and Haar operations.

## Differentiated entry target

The entry current has norm $\Theta(\sqrt L)$ before selection. This follows from the unit-flux mass $\epsilon\,dr/r^2$, entry velocity $r^2/(\sqrt{21}\epsilon)$, and cutoff width $r_0=\epsilon L$. The relative error needed in an entry amplitude is therefore stricter than an arbitrary $o(1)$.

In a common chart put $y=r/\epsilon\asymp L$ and factor a candidate entry difference as

$$
\delta\Phi_h=\mathcal T_\epsilon
\left[e^{i\varphi_0(y)}y^{-1}d_h(y,w,c,\omega)\right].
$$

The transformation includes the exact half-density and common transverse scaling. Let $\nabla_y^{\mathrm{con}}d_h$ include the phase-stripped radial conormal derivative and its full normal-frame connection. Define normalized entry averages

$$
\begin{aligned}
A_L^2&=L\int_{I_L}y^{-2}\|d_h(y)\|^2\,dy,\\
B_L^2&=L\int_{I_L}y^{-2}
\|\nabla_y^{\mathrm{con}}d_h(y)\|^2\,dy,
\end{aligned}
\tag{17}
$$

where $I_L$ contains the fixed-ratio entry collar and the norms integrate the full transverse and orbit fiber. No pointwise slice bound is inferred from these averages.

The radial commutator formula, with $\chi_L'=O(L^{-1})$ and $\chi_L''=O(L^{-2})$, gives

$$
\boxed{
\|\Delta J_{\mathrm{in},h}\|
\le C\left[
\sqrt L\,A_L+L^{-3/2}B_L+L^{-5/2}A_L
\right]+\rho_{\mathrm{chart},h}.
}
\tag{18}
$$

The term $\rho_{\mathrm{chart},h}$ includes the explicitly estimated difference between the complete chart operators and conormal traces, together with their FIO errors. For a relative coefficient change $O(r_0)$ in the leading trace it is $O(r_0\sqrt L)=O(\epsilon L^{3/2})$. Formula (18) does not assume that a new resummed chart equals the old quartic chart as an operator.

Thus sufficient amplitude conditions are $A_L=o(L^{-1/2})$ and $B_L=o(L^{3/2})$, together with $\rho_{\mathrm{chart},h}=o(1)$. A generic $O(L^{-1/2})$ amplitude mismatch is borderline: its contribution in (18) is $O(1)$. In particular the common leading mixed-cubic forcing must be matched across the entire entry collar. Matching only the value at $r=r_0$ does not control the commutator supported on $I_L$.

The exact eikonal supplies both required phase estimates:

$$
\frac{s}{h}=O(\epsilon L^4),\qquad
\partial_y\frac{s}{h}=\frac{s_r}{\epsilon^2}
=O(\epsilon L^3).
$$

Their contribution to (18) is

$$
O(\epsilon L^{9/2}+\epsilon L^{3/2})=o(1),
\tag{19}
$$

whose leading term is $h^{11/60}$ at the accepted $L$. A second-interaction amplitude difference $O(L^{-1})$, with its differentiated bound, contributes $O(L^{-1/2})$ and is likewise sufficient. In contrast, an unmatched first interaction of size $L^{-1/2}$ is not.

For the periodic resummation, let
$\mathcal R_\epsilon=e^{\epsilon B_4}-I-\epsilon B_4$ on an entry-localized profile $\psi_L$. The available unitary Taylor estimate bounds
$\|\mathcal R_\epsilon\psi_L\|\le C\epsilon^2\mathsf S_8(\psi_L)$.
A sufficient additional differentiated estimate is

$$
\|D_y\mathcal R_\epsilon\psi_L\|
\le C\epsilon^2\mathsf S_{10}(\psi_L),
\tag{20}
$$

or its complete physical conormal analogue. The entry seminorms $\mathsf S_m(\psi_L)=O(L^{m-1/2})$ would then give the trace error

$$
O(\epsilon^2L^{17/2})=O(h^{23/60})=o(1).
\tag{21}
$$

Equation (20) requires weighted short-time control of the periodic unitary or an exact differentiated operator identity. It does not follow from its undifferentiated norm Taylor formula. Equations (18)–(21) state the matching requirement without presuming that missing estimate.

## Finite physical selection

One may first construct the unselected $V_h^0,J_{\delta,h}^0$ and its residual, then set $V_h=A_hV_h^0$ and $J_{\delta,h}=A_hJ_{\delta,h}^0$. Exact commutation $[T_h,A_h]=0$ carries the identity (5) to the selected space. The same actual $A_h$ must act on the source, entry pair, connecting tube, outer source, and every error; replacing it by a leading quotient map on part of the collar is unnecessary.

Choose one fixed compact phase neighborhood containing the whole small excursion and its compact group translates. The finite charge, Hamiltonian, and Haar factors obey $\|A_h\Psi_h\|\le C_A$ there. The stationary construction must put its errors outside $\Psi_h$ in arbitrary powers of $h$ in the finite graph orders required by these factors. Then, for a sufficiently large fixed $N$,

$$
\|A_hV_h^0\|\le C_A\|V_h^0\|+O(h^N),\qquad
\|A_he_h^0\|\le C_A\|e_h^0\|+O(h^N),
\tag{22}
$$

and the outer norm bound is preserved. Taking maxima over the actual finite set of maps, and using the accepted source and entry-pair floors, gives uniform constants in (8)–(9), even if the chosen index varies with $h$. No lower bound on $\|A_hJ_{\delta,h}^0\|$ is assumed: its nonzero pairing in (7) proves that the selected probe is nonzero.

## Scope

The sufficient stationary target is now explicit: a physical compact connecting tube with norm $O(L^{-1/2})$, bulk and realization error $o(1)$ in the necessary finite graph orders, an $o(1)$ complete entry-source mismatch, and outer commutator norm $O(\sqrt{\delta/\epsilon})$. Those inputs imply the actual fixed-section lower bound (9) by a single exact Green identity. No convergence rate to a normal generalized resolvent is required.

The conclusion is a forced physical resolvent projection at fixed nonreal $z$. It does not compute the subsequent reflected amplitude, a transmission probability, net channel escape, or a real on-shell width. It concerns the prescribed new compact forcing source and does not identify the corresponding boundary pairing of the old completed-core column.
