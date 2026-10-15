# Binary terminal channel completion

Date: 2026-10-16. Batch: 048. Status: an actual terminal channel completion of the fifth-order binary approximation. It preserves its initial preparation and its complete outgoing coefficient, while giving a first-time-moment bound for the physical defect. Together with the companion capture estimate, it proves an operator-valued $O(h^4)$ time-modulation derivative. This is not yet an energy-diagonal detector-error estimate. The unit [ENTRY](../ENTRY.md) was read in full. No earlier coefficient certificate was rerun; the deduction awaits independent review.

## Result

Keep the exact child comparison $K_h=A_h+p_y^2/2$, the same captured input class, the actual binary wave operator $W_h$, and all five maps and four source histories of [binary fifth-order comparison](binary-fifth-order-comparison.md). Put $R_t=1+t$. Replace only its terminal physical reconstruction by

$$
\boxed{
v_h^\sharp(t)=\sum_{i=0}^{3}J_i(t)u_i(t)+W_hu_4(t).
}
\tag{1}
$$

This uses the already constructed exact wave operator, rather than another finite reconstruction stage. Then

$$
\boxed{
v_h^\sharp(0)=J_0(0)f_h,
\qquad
\|v_h^\sharp(t)-v_h(t)\|\le Ch^5R_t^{-1},
}
\tag{2}
$$

and its outgoing coefficient is exactly the original $a_{\mathrm{out},h}$. Including the improved source and physical collar estimates of [binary capture time moment](binary-capture-time-moment.md), its actual defect satisfies

$$
\boxed{
\mathcal F_h^\sharp(t)
=(\mathbb H_h-ih\partial_t)v_h^\sharp(t),
\qquad
\|\mathcal F_h^\sharp(t)\|\le Ch^6R_t^{-3},
\qquad
\int_0^\infty R_t\|\mathcal F_h^\sharp(t)\|\,dt\le Ch^6.
}
\tag{3}
$$

The bounds are uniform on the fixed captured source class described below. All source histories and coefficient integrals remain. There is no change of the local endpoint by an uncontrolled asymptotic coefficient propagated backward.

## Existing operator and history

Suppress $h$ in operator subscripts temporarily and write $U(t)=e^{-itK/h}$. The existing coefficients are

$$
u_0(t)=U(t)f,
\qquad
u_{i+1}(t)=-\frac ih\int_0^tU(t-s)r_i(s)u_i(s)\,ds,
\quad 0\le i\le3.
\tag{4}
$$

Their source cutoffs, successive energy windows and physical frames are retained. In particular $\|u_i(t)\|\le Ch^i$. The maps obey

$$
\begin{aligned}
\mathcal R(J_i)
&=J_{i+1}r_i+\mathcal E_i,
&\|\mathcal E_i(t)\|&\le Ch^{6-i}R_t^{-(6-i)},
&&0\le i\le3,\\
J_4&=F_4,
&\|\mathcal R(F_4)(t)\|&\le Ch^2R_t^{-2},
\end{aligned}
\tag{5}
$$

where $\mathcal R(J)=\mathbb H_hJ-JK-ih\dot J$ after the actual physical identification and gluing. The displayed equalities are the local triangular identities before the separately retained source-cutoff and collar defects. Those defects are reinstated in (14) below.

The actual binary wave operator was constructed independently at lower accuracy in [binary effective propagation](binary-effective-propagation.md#channel-wave-operator). On its fixed reducing child-energy and outgoing-momentum channel it is an isometry and intertwines the exact unitary groups:

$$
e^{-it\mathbb H_h/h}W_h=W_he^{-itK_h/h},
\qquad
\mathbb H_hW_hb=W_hK_hb
\quad(b\in D(K_h)).
\tag{6}
$$

Every coefficient and source in (4) belongs to that reducing channel. The fixed exact child-energy and outer-momentum windows put $u_4(t)$ in $D(K_h)$, with its required bounded energy graph. Consequently $W_hu_4(t)\in D(\mathbb H_h)$. Strong differentiation, or the corresponding absolutely continuous evolution identity, is legitimate. No derivative of $W_h$ with respect to a physical energy is used.

The use of $W_h$ in (1) is restricted to the fourth-order channel component $u_4$. It does not replace the whole approximation by the unknown exact evolution of its initial datum.

## Uniform estimate from a source birth

Set

$$
b_4(s)=r_3(s)u_3(s).
\tag{7}
$$

The existing captured-source decomposition writes $b_4(s)$ as a fixed finite sum of exact child filters, compact child-position prefilters, smooth outer momentum filters and compact outer-position prefilters applied to seed vectors $g_{3,\alpha}(s)$. Its source seminorm obeys

$$
\mathfrak n_4(s)
:=\sum_\alpha\|g_{3,\alpha}(s)\|
\le Ch^5R_s^{-2}.
\tag{8}
$$

Fixed filtered graphs can be included in this seminorm. It is not replaced by $\|b_4(s)\|$: cancellation between seed terms need not give normalized graph control in terms of that smaller norm.

For every $t\ge s$, the existing positive-margin forward capture applies to $U(t-s)b_4(s)$. Its child and outer separation margins are at least a fixed positive multiple of $R_t$, uniformly in the birth time $s$. The same $F_4(t)$ therefore gives the coarse actual future defect estimate

$$
\|\mathcal R(F_4)(t)U(t-s)b_4(s)\|
\le Ch^2R_t^{-2}\mathfrak n_4(s).
\tag{9}
$$

The full physical cutoff and neighboring-box errors in this estimate have arbitrarily prescribed smaller powers of $h$ and $R_t^{-1}$. The companion capture note justifies the strengthened outer phase-space part using the uniform common-form graph. The input remains the explicit captured source; an unweighted small remainder is not treated as though it had those moments.

Differentiate $e^{i(t-s)\mathbb H_h/h}F_4(t)U(t-s)b_4(s)$ and integrate from $s$ to infinity. The limiting map is $W_h$: the wave-operator definition and (6) make the birth-time conjugation $e^{-is\mathbb H_h/h}W_he^{isK_h/h}$ equal to $W_h$. Thus

$$
\begin{aligned}
(W_h-F_4(s))b_4(s)
&=\frac ih\int_s^\infty e^{i(t-s)\mathbb H_h/h}
\mathcal R(F_4)(t)U(t-s)b_4(s)\,dt,\\
\|(W_h-F_4(s))b_4(s)\|
&\le Ch R_s^{-1}\mathfrak n_4(s)
\le Ch^6R_s^{-3}.
\end{aligned}
\tag{10}
$$

This is a coarse future Cook estimate on a source born at $s$, not a backward-capture assertion about its asymptotic coefficient at time zero.

Starting the same integral at any later $t\ge s$ gives

$$
\|(W_h-F_4(t))U(t-s)b_4(s)\|
\le Ch R_t^{-1}\mathfrak n_4(s).
\tag{11}
$$

Insert (4) with $i=3$ and integrate (11) over its births. Since $\int_0^t\mathfrak n_4(s)\,ds\le Ch^5$, this proves

$$
\|(W_h-F_4(t))u_4(t)\|
\le\frac1h\int_0^t ChR_t^{-1}\mathfrak n_4(s)\,ds
\le Ch^5R_t^{-1}.
\tag{12}
$$

Equation (12) proves the second part of (2). Its value at zero is exactly zero because $u_4(0)=0$.

## Exact cancellation and first moment

The first four columns in (1) leave the terminal source $F_4b_4$ after their triangular cancellation. By (6) and $ih\dot u_4=K_hu_4+b_4$, the last column contributes $-W_hb_4$. Therefore the exact displayed residual is

$$
(\mathbb H_h-ih\partial_t)v_h^\sharp
=\sum_{i=0}^3\mathcal E_i u_i+(F_4-W_h)b_4,
\tag{13}
$$

before restoring the separately recorded physical localization defects. Its terms have the following bounds.

| Term | Bound |
| --- | --- |
| $\mathcal E_0u_0$ | $Ch^6R_t^{-6}$ |
| $\mathcal E_1u_1$ | $Ch^6R_t^{-5}$ |
| $\mathcal E_2u_2$ | $Ch^6R_t^{-4}$ |
| $\mathcal E_3u_3$ | $Ch^6R_t^{-3}$ |
| $(F_4-W_h)b_4$ | $Ch^6R_t^{-3}$ |

The companion [capture time-moment result](binary-capture-time-moment.md) keeps the same finite source cutoffs and proves that their discarded parts, the propagated physical collars, and the common-interior time gluing can be chosen at the same or a smaller bound. Writing their actual sum as $\mathcal F_{\mathrm{loc},h}$ gives

$$
\mathcal F_h^\sharp
=\sum_{i=0}^3\mathcal E_i u_i+(F_4-W_h)b_4
+\mathcal F_{\mathrm{loc},h},
\qquad
\|\mathcal F_{\mathrm{loc},h}(t)\|\le Ch^6R_t^{-3}.
\tag{14}
$$

No spatial cutoff is applied to $W_hu_4$: it is already an actual full-space vector in the operator domain. Thus the last column creates no new physical boundary or gluing term. Equations (10), (13) and (14) prove (3).

The original outgoing coefficient remains

$$
a_{\mathrm{out},h}=f_h+\sum_{j=1}^4a_{j,h},
\qquad
a_{i+1,h}=-\frac ih\int_0^\infty U(-s)r_i(s)u_i(s)\,ds.
\tag{15}
$$

None of these integrals has changed. The original $v_h$ has asymptotic coefficient (15), and (12) tends to zero, so $v_h^\sharp$ has exactly the same coefficient. Integrating its actual defect gives

$$
\boxed{
W_ha_{\mathrm{out},h}-J_0(0)f_h
=\frac ih\int_0^\infty e^{it\mathbb H_h/h}\mathcal F_h^\sharp(t)\,dt,
\qquad
\|W_ha_{\mathrm{out},h}-J_0(0)f_h\|\le Ch^5.
}
\tag{16}
$$

The gain is the first time moment of this representation, with the same preparation and coefficient, rather than an improved power in the old unweighted error norm.

## Uniform operator and modulation derivative

The estimates can be stated as operator estimates. Parameterize the original captured class by a fixed finite direct sum of seed Hilbert spaces $\mathscr G_h$, with its compact position prefilters and smooth exact child and outer momentum filters. All required initial graphs are bounded by $C\|g\|_{\mathscr G_h}$. The linear source construction provides the seed decomposition in (8) with

$$
\mathfrak n_4(s;g)\le Ch^5R_s^{-2}\|g\|_{\mathscr G_h}.
\tag{17}
$$

Consequently (3) and (16) hold in operator norm from $\mathscr G_h$ to the physical Hilbert space. This formulation includes correlated child, outer and Clifford data. It uses the established fixed source class, not all vectors of the reducing channel with only an unweighted norm bound.

Freeze these operators and define the actual physical modulation family

$$
\mathcal E_h(\zeta)
=\frac ih\int_0^\infty
e^{it(\mathbb H_h-\zeta)/h}\mathcal F_h^\sharp(t)\,dt,
\qquad \zeta\in\mathbb R.
\tag{18}
$$

At $\zeta=0$ it is the comparison-error operator in (16). Its integral and its derivative converge in operator norm by (3), and

$$
\boxed{
\|\mathcal E_h(\zeta)\|\le Ch^5,
\qquad
\partial_\zeta\mathcal E_h(\zeta)
=\frac1{h^2}\int_0^\infty
t\,e^{it(\mathbb H_h-\zeta)/h}\mathcal F_h^\sharp(t)\,dt,
\qquad
\|\partial_\zeta\mathcal E_h(\zeta)\|\le Ch^4.
}
\tag{19}
$$

Dominated convergence proves continuity of the derivative. The same formula extends to the closed lower half-plane in $\zeta$, where the extra scalar exponential decays. Its height difference on that half-plane is bounded by $Ch^4|\operatorname{Im}\zeta|$.

The parameter in (18) modulates a fixed physical defect. It is not automatically the common energy variable in the double spectral representation of the physical and comparison operators. Taking an energy diagonal differentiates the spectral source and its input identification as well. The adjusted coefficient (15) can mix comparison energies. Therefore (19) supplies the previously missing first-moment and modulation input, but does not assert the desired sharp-energy $O(h^4)$ detector-error derivative without that additional identification.

## Scope

The terminal replacement uses a genuine exact binary channel map already available independently, cancels the entire persistent terminal tail, and preserves both endpoints of the original comparison. It neither propagates an asymptotic coefficient backward into an unproved capture class nor substitutes an extra finite stage with the same final $R_t^{-2}$ tail. All four source histories remain.

The actual uniform first-time-moment estimate and the physical operator-valued derivative (19) are new. The same-field stationary continuation, exact energy-diagonal comparison and global return problem remain separate.
