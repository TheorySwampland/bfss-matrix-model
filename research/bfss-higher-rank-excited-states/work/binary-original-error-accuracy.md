# Binary original error accuracy

Date: 2026-10-20. Batch: 069. Status: the unchanged fifth-order comparison error is a channel coefficient with a controlled clock graph plus a physical remainder of order \(h^8\). This improves the exceptional-energy measure for its original compact response from \(O(h)\) to \(O(h^7)\), at a sufficiently large fixed response level \(h^{9/2}\). It also relaxes a sufficient prescribed-energy clock budget by six powers of \(h\). No bound for that clock constant or full matching-kernel coverage is claimed. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The new inputs are the actual nested construction in [finite-order source recursion](binary-finite-order-source-recursion.md) and its [physical filter bridge](binary-physical-filter-bridge.md). The original compact product is the one in [compact response factor](binary-compact-response-factor.md). No previous coefficient certificate was rerun.

## Unchanged comparison

Keep the original captured seed \(f_5\), raw fifth-order preparation \(d_0\), complete four-history coefficient \(\alpha_5\), and original global filter \(\chi_0\):

$$
d_0=J_0^{(5)}(0)f_5,\qquad
e_{0,5}=\chi_0(H_h)(W_h\alpha_5-d_0),
\qquad
\|e_{0,5}\|+\|\rho e_{0,5}\|\le Ch^5.
\tag{1}
$$

All normalizations in (1) are the established ones. For the identities below, an original common normalization may be included in \(f_5\). The higher-order column is not independently normalized.

Let \(I_0\) be a fixed compact observation interval near the original physical scaled energy \(E_0\), contained in the plateau of \(\chi_0\). Choose the fixed physical filter \(\zeta=1\) on \(I_0\) supplied by the bridge. For small \(h\), \(I_0\) contains all original mesoscopic windows whose centers differ from \(E_0\) by \(O(\sqrt h)\).

Use the same seed and wave operator to form the auxiliary ninth-order column and its complete coefficient:

$$
d_9=J_0^{(9)}(0)f_5,\qquad
R_h=\zeta(H_h)(W_h\alpha_9-d_0),\qquad
b_h=\zeta(K_h)(\alpha_5-\alpha_9).
\tag{2}
$$

These definitions retain every original history; the higher-order calculation is used to estimate the original error. The finite recurrence and the physical filter bridge give

$$
\boxed{
\|R_h\|+\|\rho R_h\|\le Ch^8,\qquad
\|b_h\|+\|T_Kb_h\|\le Ch^5,\qquad
\sup_E\|b_h(E)\|\le Ch^{9/2}.
}
\tag{3}
$$

Indeed, \(R_h\) is the sum of the weighted \(h^9\) Cook error and the weighted \(h^8\) filtered difference \(d_9-d_0\). The latter estimate uses the actual order-\(h\) cancellation between the physical and moving spectral calculi, including their Kato connection and cutoff divided differences. It is not exact annihilation by a global filter.

Exact intertwining now gives, on the entire interval \(I_0\),

$$
\boxed{
\Gamma_W^\Pi(E)e_{0,5}
=\Pi(E)b_h(E)+\Gamma_W^\Pi(E)R_h.
}
\tag{4}
$$

Here \(\Pi\) is precisely the original selected output cutoff. The identity does not require that \(\Pi\) equal one on every coefficient in the four histories.

If a presentation separately normalizes \(\alpha_5\) and \(d_0\), retain their two normalization scalars in (4). Their difference is \(O(h^5)\), because the original Cook error is \(O(h^5)\). Its channel-clock contribution is therefore another \(O(h^5)\) term in \(b_h\), and (3) is unchanged. The physical estimate for \(d_9-d_0\) is always applied before independent normalization, or after dividing both columns by the same old scalar.

## Original compact product

Write the unchanged compact response as

$$
\begin{aligned}
q_5(E)&=C_h(E)^*R_H^+(E)e_{0,5},\\
D_5(E)&=\Gamma_{\rm ext}^\Pi(E)(\eta_\infty e_{0,5}),\\
q_5(E)&=D_5(E)-\Gamma_W^\Pi(E)e_{0,5},
\qquad
\sup_{E\in I_0}\|D_5(E)\|\le C_{\rm ext}h^{9/2}.
\end{aligned}
\tag{5}
$$

At a parent point-state pole, (5) retains the full radiating product. The source in \(q_5\) is still \(e_{0,5}\), with its original global filter, rather than the auxiliary remainder \(R_h\).

Equations (3)–(5) yield the exact useful decomposition

$$
\boxed{
q_5(E)=g_h(E)-\Gamma_W^\Pi(E)R_h,\qquad
g_h(E)=D_5(E)-\Pi(E)b_h(E),\qquad
\sup_{E\in I_0}\|g_h(E)\|\le A h^{9/2},
}
\tag{6}
$$

with a fixed constant \(A\). Wave-operator contractivity supplies

$$
\|\Gamma_W^\Pi R_h\|_{L^2(I_0)}\le Ch^8.
\tag{7}
$$

Thus the uncontrolled radiating part of the original compact product has three additional powers of \(h\) in its \(L^2_E\) norm. All physical returns remain inside the exact transform in (7).

Let \(\Omega_h\) be the interior of \(I_0\) with the full physical child threshold set removed. The canonical representatives from [strong channel clock](binary-strong-channel-clock.md) and the exterior continuity argument in [compact return exceptional set](binary-compact-return-exceptional-set.md) make every term in (6) continuous there. The actual parent point-state energies are included in the radiating sense already specified.

Choose any fixed \(K>A+1\). Chebyshev applied to (7) then proves

$$
\boxed{
\mathcal B_{5,h}^{K}
=\{E\in\Omega_h:\|q_5(E)\|>Kh^{9/2}\},
\qquad
|\mathcal B_{5,h}^{K}|\le Ch^7.
}
\tag{8}
$$

This is a relatively open exceptional set for the **original** product. Its threshold is a sufficiently large fixed multiple of \(h^{9/2}\); (8) does not assert the same improved measure for the earlier unit threshold.

At every point outside it, the original selected comparison error satisfies

$$
\|\Gamma_W^\Pi(E)e_{0,5}\|
\le (C_{\rm ext}+K)h^{9/2}
=o(h^{13/3}).
\tag{9}
$$

The original detector density obeys \(G_5(E)\le Ch^{-1}\), and the unchanged source channel coefficient has \(L^2\) norm at most one. Consequently deleting (8), or a continuous transition set between two sufficiently large fixed levels, costs at most

$$
\left|\int_{\mathcal B_{5,h}^{K}}
\psi_{c,h}(E)F_5(E)\,dE\right|
\le C\sqrt{h^{-1}|\mathcal B_{5,h}^{K}|}
\le Ch^3
=o(h^2\delta_h),
\qquad \delta_h=h^a,\quad \tfrac12<a<1.
\tag{10}
$$

This is why the unchanged positive observation now survives. It uses the improved original response decomposition, not merely the relative measure of the old \(O(h)\) bad set. The complete continuous taper, Gram lower bound, threshold exclusion and unchanged cap current are recorded in [refined observer overlap](binary-refined-observer-overlap.md).

## Prescribed-energy clock budget

Fix a compact nonthreshold patch \(I\Subset I_0\), using the full physical threshold set. Let \(Q_I\) remove its actual parent pole space, and use the nested cutoffs, physical clock \(T_I\), weighted current defect \(B_{h,I}\) and physical LAP constant \(\mathcal L_{h,I,\theta}\) of the strong-clock theorem. A source-independent version of its finite clock constant is

$$
\mathfrak D_{h,I}
=1+\|T_IQ_I\chi_I(H_h)\rho^{-1}\|
+h\mathcal L_{h,I,\theta}\|B_{h,I}\|.
\tag{11}
$$

The cutoff and pole-moment costs are retained in this operator norm. Smooth channel-cutoff commutators and, if \(I\) varies with \(h\), the corresponding energy-cutoff derivatives are included. No uniform estimate for \(\mathfrak D_{h,I}\) is assumed.

Apply the actual strong residence identity to \(R_h\), whose weighted norm is \(O(h^8)\). On an inner plateau it gives an \(O(h^8\mathfrak D_{h,I})\) retained-clock norm and an \(O(h^8)\) channel norm. The same Hilbert-valued Sobolev inequality therefore yields

$$
\boxed{
\begin{aligned}
\|\Gamma_W^\Pi e_{0,5}\|_{L^\infty(I_{\rm inner})}
&\le Ch^{9/2}
+Ch^{15/2}\mathfrak D_{h,I}^{1/2},\\
\mathfrak D_{h,I}=o(h^{-19/3})
&\ \Longrightarrow\
\|\Gamma_W^\Pi e_{0,5}\|_{L^\infty(I_{\rm inner})}
=o(h^{13/3}).
\end{aligned}
}
\tag{12}
$$

The earlier direct application to a physical \(h^5\) remainder required the corresponding clock constant to be \(o(h^{-1/3})\). Equation (12) permits six more inverse powers because the uncontrolled physical remainder is now \(h^8\). This compares the same operator form of the clock estimate; it does not identify a source-specific optimized constant with a uniform operator norm.

The result at a prescribed center remains conditional on (11). In contrast, (8)–(10) and the common positive open set require no small clock constant. Neither conclusion proves that the original source family detects every vector in the growing-energy matching kernel.
