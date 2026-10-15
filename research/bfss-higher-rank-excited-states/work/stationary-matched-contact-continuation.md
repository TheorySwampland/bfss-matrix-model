# Stationary matched contact continuation

Date: 2026-10-16. Batch: 045. Status: a complete-$D$ outgoing-tail estimate for the original stationary source, from $\rho=h^{5/16}$ to a fixed small regular section. The source column, exceptional output, original endpoint rotation, and both physical Cauchy rows remain intact. The unit [ENTRY](../ENTRY.md) was reread in full.

## Statement

Let $a_{\rho,h}$ be the complete outgoing coefficient of the original contact family in the matched convention of [the retained passage](stationary-contact-retained-passage.md). The endpoint is the original exact $G_\rho=\exp(hS_\rho)$, lifted to the complete value/conormal pair. Fix a sufficiently small $t_0>0$, independent of $h$, before leaving the regular contact chart. On the fixed nonzero $C$ support it can also be chosen before any additional occupation-energy crossing.

Let $U_{\rm m}(t_0,\rho)$ be the actual retained positive-flux continuation, with the same matched endpoint at its two ends, and let $D_{\rm m}$ be its complete occupation-diagonal evolution. All diagonal scalar, internal, angular, and retained higher-order terms are included in $D_{\rm m}$. Then for the original source,

$$
\boxed{
\Pi_D U_{\rm m}(t_0,\rho)a_{\rho,h}
=D_{{\rm m},D}(t_0,\rho)\Pi_Da_{\rho,h}
+O(h^2\rho^{-2})
=D_{{\rm m},D}\Pi_Da_{\rho,h}+O(h^{11/8}).
}
\tag{1}
$$

Here $\Pi_D$ includes the entire $D220$ fiber, with every decoration and Cartan coefficient. The error is a norm bound before any final Cartan projection. In particular an established complete contact expansion $\Pi_Da_{\rho,h}=h^{4/3}b_h+O(h^{11/8})$ is transported by (1) with the same error exponent. If only a selected contact expansion is available, (1) does not determine its unselected complement.

Equation (1) is a statement about one column of the complete propagator. The $T$, exceptional, and physical virtual rows are not deleted or used to define new independent sources.

## Actual endpoint and gap

After the same physical positive-root and flux reduction used at contact, the $D/T$ root gap on this annulus obeys

$$
\delta_E(t)=t^2\bigl(\kappa+O(t)\bigr),
\qquad \kappa\ge c>0.
\tag{2}
$$

All estimates below act on the fixed finite source graph class. The inverse is the actual tangential gap operator on the transported annular phase support, with the actual scalar flow and root velocities restored. Its bounds are $O(t^{-2})$ and $O(t^{-3})$ after one covariant flow derivative. Replacing it by a frozen scalar $\kappa t^2$ before canceling the boundary is not allowed.

Conjugate by the original $G(t)=\exp(hS(t))$ on $\rho\le t\le t_0$. Its first off-diagonal coefficient is $S_{jk}=-C_{jk}/(V_j-V_k)$. The full two-row lift carries the derivative $-ih\partial_tG$ and the positive-flux factor $(v_j+v_k)/(2\sqrt{v_jv_k})$. These are the same factors as in the contact endpoint. Thus the first inverse-gap boundary at $\rho$ cancels exactly against the old outgoing endpoint. The upper first boundary is part of the matched coefficient at $t_0$.

In particular the bare $D$ component of $G_\rho$ acting on the unit $T$ background is not a free incident $D$ amplitude. It belongs to this canceled boundary. Feeding it separately into the later order-$h^3$ transfer would change the source.

## Generic matched bound

After removing the occupation-diagonal evolution, write the remaining matched equation as $i\partial_t v=L_h^I(t)v$. The first off-occupation Hamiltonian term has been canceled by $G$, and the original estimates $S=O(t^{-1})$, $\partial_tS=O(t^{-2})$ give

$$
\|L_h^I(t)\|\le Ch t^{-2},
\qquad
\eta_h:=\int_\rho^{t_0}\|L_h^I(t)\|\,dt\le Ch/\rho=o(1).
\tag{3}
$$

The statement includes the complete second coefficient and the differentiated physical endpoint. Higher terms of the exact exponential have the same bound because $h/t\to0$. Fixed exceptional gaps only improve it. Smooth compact phase localization bounds the finitely inserted Cartesian and oscillator graphs; the singular angular term is kept in the regular finite-angular evolution.

For one generic off-diagonal action the amplitude is $hO(t^{-2})$. Integrating once using the actual relative scalar propagator and the gap (2) gives boundary size $h^2O(t^{-4})$ and an integrable derivative $h^2O(t^{-5})$. Consequently

$$
\|\text{first off-diagonal action}\|\le Ch^2\rho^{-4}.
\tag{4}
$$

This operator integration by parts retains the covariant internal derivative and tangential ordering. It is the same identity $W'=(i/h)W\Delta_E$ as in the full scalar-flow calculation, with the actual $\Delta_E^{-1}$ placed in its ordered position. Terms with at least two actions have norm at most $C\eta_h^2\le Ch^2\rho^{-2}$. Hence

$$
\boxed{\|U_{\rm m}-D_{\rm m}\|\le Ch^2\rho^{-4}}
\tag{5}
$$

on the finite graph family needed for this source. A coarse estimate $O(h/\rho)$ alone would be too weak when multiplied by the unrestricted contact-column error below.

## Dark first action

Let $a_T^0$ be the original source after the complete occupation-diagonal contact transport. Before any Cartan projection, its transported classical first vertex has

$$
q_{DT}(t)J=a_2t^2+a_3t^3+O_{\mathcal G}(t^4).
\tag{6}
$$

This uses pointwise darkness, the actual shape flow, and the full internal transport. No claim that $a_2$ vanishes off the symmetric shape is needed. The first angular term and the smooth second coefficient contribute $h a_0$ to the interaction amplitude, with the same controlled remainders as in [the matched first-action calculation](stationary-contact-retained-passage.md#matched-first-action).

The exact first integration by parts cancels the boundary just described. The remaining classical amplitude is

$$
h\,\mathcal D\left(\delta_E^{-1}q_{DT}J\right),
\qquad
\delta_E^{-1}q_{DT}J
=\frac{a_2}{\kappa}+O_{\mathcal G}(t).
\tag{7}
$$

Its covariant derivative is bounded. The constant quotient does not produce a bulk term. Including $h a_0$, the remaining first action has amplitude $h b(t)$ with $b$ and its needed covariant derivative bounded. One further actual-gap integration gives

$$
\|\text{matched first }T\to D\text{ action on }a_T^0\|
\le Ch^2\rho^{-2}.
\tag{8}
$$

The smooth $O(t)$ remainder improves this bound. The next angular remainder integrates as $O(h^2|\log\rho|)$; higher endpoint-conjugation terms are bounded by $Ch^2\rho^{-2}$. Tangential derivatives of the fixed-width shape profile introduce no negative power of $h$. As at the contact, semiclassical derivatives act on the oscillatory field and ordinary derivatives on its transported smooth amplitude. The pure two-first-edge $T\to D$ term vanishes by the exact occupation star, but even the conservative post-conjugation bound $C\eta_h^2$ is already adequate here.

Thus (8) holds for the complete first-source column, and all its higher matched histories add at most the same order. It is not inferred from a selected scalar coefficient alone.

## Complete contact column

The unselected contact interaction estimate and the original endpoint bounds give

$$
a_{\rho,h}=a_T^0+e_{\rho,h},
\qquad \|e_{\rho,h}\|\le C\rho^2.
\tag{9}
$$

The regular focus comparison is included: its occupation-diagonal error $O(h^{4/5})$ and $G_\rho-I=O(h/\rho)$ are both smaller than $\rho^2$ at the specified scales. Equation (9) is only a convenient coarse full-column estimate; its $D$ and exceptional rows have the sharper bounds already proved for this same source.

Apply (5) to this actual error, rather than resetting it to zero:

$$
\|(U_{\rm m}-D_{\rm m})e_{\rho,h}\|
\le Ch^2\rho^{-4}\rho^2
=Ch^2\rho^{-2}.
\tag{10}
$$

Combining (8) and (10) proves (1). The argument retains all original contact columns, including the exceptional output and the change in the $T$ background.

The complete $D$ norm $O(h\rho)$ therefore persists to this fixed handoff, since $h^2\rho^{-2}=o(h\rho)$. On the fixed nonzero $C$ support the exceptional gaps are bounded in this sufficiently short first interval, their Hamiltonian cross block starts at order two, and matched integration by parts retains their $O(h^2)$ source bound. Their coupling from the $D$ output is smaller. Their later crossings and all other emitted columns remain in the common regular-corridor propagation used by [the full backward detector](stationary-full-backward-detector.md); they are not excluded by (1).

The complete physical fifth-order construction of [the connected source realization](stationary-connected-source-realization.md) changes this retained comparison by an $O(h^3)$ source-phase column and an $O(h^{9/2})$ exact correction. Within the contact interval its new Hamiltonian coefficients start at order three, so their direct contact action is $O(h^2\rho)$. On this fixed tail their direct action is $O(h^2)$ before any oscillatory gain. These terms are smaller than $h^{11/8}$. Thus the same matched handoff applies to that selected exact realization, without preparing an isolated physical $D$ family at $\rho$ or $t_0$.

## Scope

The leading $D$ coefficient in (1) must use the same complete within-$D$ transport and the same physical endpoint frame as the later detector. Its unselected Cartan components share the same scalar phase and cannot be removed by a phase cutoff. Their actual full contraction is a separate finite coefficient calculation.

This continuation is local and stationary. It neither changes the complete-cutoff cancellation of the global matching operator nor supplies an outgoing exterior condition.
