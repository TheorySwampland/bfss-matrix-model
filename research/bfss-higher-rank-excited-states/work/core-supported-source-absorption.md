# Core-supported source absorption

Date: 2026-10-16. Batch: 051. Status: an exact source definition absorbs the inner transfer error and complete entry mismatch inside the shrinking core, preserving normalization and the outgoing current sign when their norm tends to zero. A normal collar calculation identifies the additional derivative cost needed for its centered graph bound. The full higher-order physical graph estimate and the improved tube bulk residual are separate inputs; no target-height theorem is asserted without them. The unit [ENTRY](../ENTRY.md) was read in full for this batch.

This continues the real, height-independent source in [shrinking-height correlated source](shrinking-height-correlated-source.md), using the exact [Green gluing](stationary-outgoing-green-gluing.md). It permits the higher-prepared compact core seed requested in this batch. It does not replace the bulk tube residual by forcing near the fixed outer detector.

## Exact source definition

Put $\varepsilon=h^{1/3}$, $T_h=\varepsilon^{-4}(P_h-1)$, and fix a real offset $x$. Let $u_x$ be the terminally corrected outgoing normal packet from the preceding source note, and set

$$
f_x=(K-x)u_x,\qquad
a_L=\chi_Lu_x,\qquad
j_L=[K,\chi_L]u_x.
$$

Its tails and flux are

$$
\|(1-\chi_R)f_x\|=O(R^{-3/2}),\qquad
\operatorname{Im}\langle u_x,f_x\rangle=-\mathfrak f/2,
\qquad \mathfrak f>0.
\tag{1}
$$

Use the actual resummed physical transfer and write

$$
p_h=\widehat I_ha_L,\qquad
G_{0,h}=\widehat I_h\chi_Rf_x,
\qquad R\le L,\quad R,L\longrightarrow\infty.
$$

Let $J_{{\rm in},h}$ be the **complete** entry current of the new physical stationary germ. The real-energy connecting tube must satisfy the operator identity

$$
(T_h-x)V_h=-J_{{\rm in},h}+J_{\delta,h}+e_{{\rm bulk},h}.
\tag{2}
$$

All physical realization and cutoff terms in (2) must be included either in the stated currents or in its residual. In particular, a term supported near the outer collar is not silently assigned to the entry current. Define the new core source by the exact difference

$$
\boxed{
G_h=(T_h-x)p_h-J_{{\rm in},h},\qquad U_h=p_h+V_h.
}
\tag{3}
$$

Then

$$
\boxed{
(T_h-x)U_h=J_{\delta,h}+G_h+e_{{\rm bulk},h}.
}
\tag{4}
$$

Neither (3) nor (4) uses the imaginary spectral height. They retain the source correlation exactly before any estimate is made.

The relation to the previous compact source is also exact. With

$$
d_{{\rm tr},h}=T_h\widehat I_ha_L-\widehat I_hKa_L,
\qquad
d_{{\rm in},h}=\widehat I_hj_L-J_{{\rm in},h},
$$

one has

$$
\boxed{
G_h-G_{0,h}
=d_{{\rm tr},h}+d_{{\rm in},h}
+\widehat I_h(\chi_L-\chi_R)f_x.
}
\tag{5}
$$

The three terms are respectively the inner transfer error, the complete entry-current mismatch, and the omitted normal source tail between $R$ and $L$. They are all microlocal at normal physical radius $r\lesssim\varepsilon L$. Equation (5) requires no small-height resolvent comparison between the two sources.

One may make (3) before any actual finite selection, then apply the same $A_h$ to every term. Exact commutation $[T_h,A_h]=0$ preserves (3)–(5). The source is normalized only after applying that common selection.

## Norm and current sign

Assume the accepted bounded-profile transfer and complete entry estimates give

$$
\|d_{{\rm tr},h}\|+\|d_{{\rm in},h}\|=o(1),
\qquad
\|\widehat I_h(\chi_L-\chi_R)f_x\|=O(R^{-3/2})+o(1).
\tag{6}
$$

The preceding source has a uniform norm floor $\|G_{0,h}\|\ge c_0>0$ and a uniform upper bound. Equations (5)–(6) consequently give

$$
0<c_0/2\le\|G_h\|\le C,
\qquad \|G_h-G_{0,h}\|=o(1).
\tag{7}
$$

This is enough to preserve the normalization; it does not preserve a near-axis resolvent matrix element by norm continuity alone.

The current sign follows directly from (4). Suppose $\|V_h\|=O(L^{-1/2})$ and $\|e_{{\rm bulk},h}\|=o(1)$. Self-adjointness gives

$$
\operatorname{Im}\langle J_{\delta,h},U_h\rangle
=\operatorname{Im}\langle U_h,G_h+e_{{\rm bulk},h}\rangle.
\tag{8}
$$

The common transfer and the tails in (1) imply
$\langle p_h,G_{0,h}\rangle\to\langle u_x,f_x\rangle$ by comparison with one fixed large normal cutoff. The terms containing $V_h$, $G_h-G_{0,h}$, or $e_{{\rm bulk},h}$ tend to zero in (8). Thus

$$
\boxed{
\operatorname{Im}\langle J_{\delta,h},U_h\rangle
\longrightarrow-\mathfrak f/2.
}
\tag{9}
$$

For the actual finite selection, the same calculation uses the selected flux $\mathfrak f_A$ and its already established common positive lower bound. Therefore a single $b>0$ gives $\operatorname{Im}\langle A_hJ_{\delta,h},A_hU_h\rangle\le-b$ for every permitted selected index and sufficiently small $h$. No sign or orthogonality is assigned separately to the three terms in (5).

## Core localization

The source in (3) has the desired localization for a reason different from norm closeness. The vector $p_h$ is microlocal in the shrinking core, the differential operator $T_h$ preserves that microsupport, and the entry current is microlocal in its collar $r\asymp\varepsilon L$. The graph FIO and all physical cutoffs are those of the actual construction. Their errors are required to have arbitrary powers of $h$ in the fixed graph orders used by the finite selection maps.

Consequently, when $\varepsilon L\to0$, a fixed outer detector at $r\asymp\delta>0$ is microlocally separated from every term of (3). Its actual rank-one projection obeys

$$
D_{\delta,h}G_h=O(h^N)
\quad\text{for every prescribed }N.
\tag{10}
$$

The current norm lower bound needed when normalizing the detector follows already from (9) and the bounded norm of $U_h$. Compact Haar and finite charge factors retain the same separation on the common compact group-saturated phase neighborhood. Equation (10) is phase-space separation; it is not a statement that a graph FIO preserves a sharp configuration-space annulus.

In contrast, the source $(T_h-x)U_h-J_{\delta,h}$ also includes $e_{{\rm bulk},h}$. That source can force the outer detector directly. Formula (3) excludes precisely this addition.

## Centered graph requirement

A proof of (7) is not a proof that $T_hG_h$ is bounded. The required correlated expression is

$$
T_hG_h=(T_h-x)T_hp_h-T_hJ_{{\rm in},h}.
\tag{11}
$$

Bounding its two terms separately can discard the current cancellation. Equivalently, after (5), one must estimate the actual combined centered graph defect
$T_h(d_{{\rm tr},h}+d_{{\rm in},h}+\widehat I_h(\chi_L-\chi_R)f_x)$.
The uniform bound for $T_hG_{0,h}$ from the previous source note supplies the remaining term.

The following actual normal collar calculation makes one cost explicit. Let $d$ be an entry amplitude difference after removing the common outgoing phase, radial density, and transverse scaling. On $\rho\asymp L$, write its packet as

$$
\delta u=\mathcal T[e^{i\varphi}\rho^{-1}d(\log\rho)].
$$

Use the phase-conjugated expression from the preceding source construction,

$$
(K-x)\delta u
=\mathcal T\left[e^{i\varphi}\rho^{-1}
\left(-\frac\rho{\sqrt{21}}\mathcal Dd+\mathcal C_x(\rho)d\right)\right].
\tag{12}
$$

Here $\mathcal D$ is the full forced first-order transport; $\mathcal C_x$ has bounded coefficients between suitable fixed transverse Schwartz seminorms and contains at most two logarithmic radial derivatives. For a sufficiently large fixed transverse seminorm, define

$$
\mathcal A_{k,L}^2
=L\sum_{j=0}^k\int_{\rho\asymp L}\rho^{-2}
\|\partial_{\log\rho}^{\,j}d\|_{\mathcal S_N}^2\,d\rho.
$$

The exact commutator of (12) with $\chi_L$ gives

$$
\boxed{
\|[K,\chi_L]\delta u\|\le C L^{1/2}\mathcal A_{1,L},
\qquad
\|(K-x)[K,\chi_L]\delta u\|
\le C L^{3/2}\mathcal A_{3,L}.
}
\tag{13}
$$

Indeed $[-\rho i\partial_{\log\rho}/\sqrt{21},\chi_L]$ has size $O(L)$ on the collar. The commutator with $\mathcal C_x$ has bounded coefficients and at most one logarithmic derivative. Applying (12) again costs at most another $L$ and two additional logarithmic derivatives. The common radial norm contributes $L^{-1/2}$. All coefficient and connection derivatives are included in the fixed seminorm in (13).

Thus an amplitude discrepancy $O(L^{-1})$ with its differentiated bounds has a current error $O(L^{-1/2})$, but the corresponding graph estimate in (13) is only $O(L^{1/2})$. A discrepancy $O(L^{-3/2})$ gives a bounded graph estimate; $O(L^{-2})$ makes it tend to zero. These are sufficient upper-bound thresholds, not lower bounds or an assertion that the former error necessarily diverges.

On a fixed-ratio entry collar, the common leading mixed-cubic interaction has integrated size $O(L^{-1/2})$. Retaining its second iterated interaction would leave an $O(L^{-3/2})$ matching remainder if the same estimate holds after three logarithmic derivatives and in the required transverse seminorms. This identifies a concrete preparation target for (13). It does not prove the full physical estimate (11): the actual operator/FIO transfer, the terminal normal correction, and all other entry terms must satisfy their own centered graph estimates.

## Target-height implication

Once the additional inputs

$$
\|T_hG_h\|=O(1),\qquad
\|e_{{\rm bulk},h}\|=o(\varepsilon),\qquad
\|J_{\delta,h}\|\le C_\delta\varepsilon^{-1/2}
\tag{14}
$$

have been proved for the same construction, (4), (7), and (9) apply to the exact correlated resolvent inequality of the preceding note. At $\eta=\varepsilon^2=h^{2/3}$ its error is

$$
\frac{[\eta\|U_h\|+\|e_{{\rm bulk},h}\|]^2}{4\eta}=o(1).
\tag{15}
$$

It then gives the physical projection bound
$\|D_{\delta,h}R_h(x+i\varepsilon^2)G_h/\|G_h\|\|\ge c\sqrt\varepsilon$.
The centered graph bound and (10) would also permit the complete-frame background argument, with its additional factor $\eta$, yielding $c\varepsilon^{5/2}=c h^{5/6}$. These consequences are conditional on the actual higher-preparation estimates (14). The exact absorption established here removes the inner and entry errors from the small-height residual budget while keeping them in the core source, where their centered graph cost remains explicit.
