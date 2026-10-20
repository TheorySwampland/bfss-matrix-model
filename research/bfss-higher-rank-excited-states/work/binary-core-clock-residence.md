# Binary core clock residence

Date: 2026-10-20. Batch: 067. Status: the complete compact-core part of the mixed physical clock integral converges strongly on each fixed scaled nonthreshold window after removal of the actual parent poles. Its bound retains the physical LAP constant. Applied to the original completed comparison error, it is \(O(h^6C_{\rm LAP})\). This controls every physical return to the fixed core; it does not assume continued capture of that error. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The inputs are the actual [scaled nonthreshold LAP](binary-completed-source-real-boundary.md#actual-scaled-nonthreshold-window), the global bounded [physical clock current](binary-quadratic-clock-comparison.md#global-cutoff-bound), and the new [first physical position estimate](binary-static-terminal-position.md). No earlier calculation was rerun. The source, its four retained histories, wave operator and source-exhaustive cap remain unchanged.

## Fixed window

Write

$$
U(t)=e^{-itH_h/h},\qquad
e_0=\chi_0(H_h)\bigl(W_ha_{{\rm out},h}-J_0(0)f_h\bigr),
\qquad
\|e_0\|+\|\rho e_0\|\le Ch^5.
\tag{1}
$$

Fix \(h>0\), a compact interval \(I\) separated from the actual scaled child threshold set, and a slightly larger nonthreshold interval \(I_+\). Let \(P_I\) be the finite sum of actual parent eigenprojections in \(I_+\), and set \(Q_I=1-P_I\). Choose real smooth energy functions \(\chi,\eta\) supported in \(I_+\), with \(\eta=1\) on a neighborhood of \(\operatorname{supp}\chi\). All weighted resolvent bounds below are taken on a fixed neighborhood of \(\operatorname{supp}\eta\).

For \(1/2<\theta<1\), put

$$
\mathcal L_{h,I,\theta}
=\sup_{\substack{E\ {\rm near}\ \operatorname{supp}\eta\\0<|\epsilon|\le1}}
\left\|\rho^{-\theta}Q_I
(H_h-E-i\epsilon)^{-1}Q_I\rho^{-\theta}\right\|<\infty.
\tag{2}
$$

A harmless enlargement of this constant handles the bounded spectral cutoffs and the spectral portion separated from that neighborhood. This is the LAP for the scaled physical Hamiltonian. No uniform or polynomial bound in \(h\) is assumed.

Define the windowed error and the smoothing operator

$$
e_I=Q_I\chi(H_h)e_0,\qquad
C_I=\rho^{-\theta}Q_I\eta(H_h).
\tag{3}
$$

The projection in (3) is used to analyze the same physical error. It does not alter its preparation or delete any term in the completed source. Since \(W_h^*P_I=0\), its channel pullback is exactly
\(W_h^*e_I=\chi(K_h)W_h^*e_0\).

## Complete physical residence

The positive Stone jump of (2) and Plancherel give

$$
\boxed{
\int_{\mathbb R}\|C_IU(t)f\|^2\,dt
\le C h\,\mathcal L_{h,I,\theta}\|f\|^2 .
}
\tag{4}
$$

Here the factor \(h\) comes from the physical time \(t/h\). More explicitly, in a continuous spectral representation the positive spectral density of
\(\rho^{-\theta}Q_I\eta(H_h)^2Q_I\rho^{-\theta}\)
is bounded by \(C\mathcal L_{h,I,\theta}\). The Fourier normalization for \(e^{-itE/h}\) is \(2\pi h\). First applying Plancherel to smooth spectral sections, and then completing in \(L^2\), proves (4). The actual point projections have been removed before this argument.

For any fixed smooth physical multiplier \(\zeta\) supported in the compact core and its chosen collar, multiplication by \(\zeta\rho^\theta\) is bounded. Since \(\eta(H_h)e_I=e_I\), (4) gives

$$
\boxed{
\int_0^\infty\|\zeta U(t)e_I\|^2\,dt
\le C_\zeta h^{11}\mathcal L_{h,I,\theta}.
}
\tag{5}
$$

Every component and every visit of the actual evolved error to this core are included in (5). In particular, \(U(t)e_I\) is not replaced by a retained free trajectory. The estimate is a square-norm residence bound; it does not assert absolute integrability of \(\|\zeta U(t)e_I\|\).

## Mixed clock integral

Let \(T\) be the properly supported physical clock and choose the global energy compression used in its construction. Write its bounded current defect as

$$
V=\chi_1(H_h)\left(\frac{i}{h}[H_h,T]-1\right)\chi_1(H_h),
\qquad
\|V\|\le C_{\chi_1},
\tag{6}
$$

where \(\chi_1=1\) near \(\operatorname{supp}\eta\). Its exact compact-core piece and the corresponding weighted bounded operator are

$$
V_{\rm c}=\zeta V\zeta,\qquad
B_{\rm c}=\rho^\theta\zeta V\zeta\rho^\theta,
\qquad
\|B_{\rm c}\|\le C_{\zeta,\chi_1}.
\tag{7}
$$

No commutation of \(\zeta\) with the energy filters or with \(Q_I\) is used. On the two windowed continuous slots,

$$
\eta(H_h)Q_I V_{\rm c}Q_I\eta(H_h)=C_I^*B_{\rm c}C_I.
\tag{8}
$$

For every \(f\), the finite-time operators

$$
\mathcal D_S f
=\int_0^S U(-t)C_I^*B_{\rm c}C_IU(t)f\,dt
\tag{9}
$$

converge strongly as \(S\to\infty\), and

$$
\boxed{
\|\mathcal D_\infty\|
\le C h\,\mathcal L_{h,I,\theta}\|B_{\rm c}\|.
}
\tag{10}
$$

To see the strong convergence, let
\(\mathscr C f(t)=C_IU(t)f\) on \(t\ge0\). Equation (4) bounds \(\mathscr C\). The tail of (9) is
\(\mathscr C^*\mathbf1_{(S,S')}(B_{\rm c}\mathscr C f)\);
its norm tends to zero because \(\mathscr C f\in L^2_t\). This proves strong convergence for each physical vector, rather than an unproved operator-norm convergence of time tails.

Let \(W_I=W_h\eta(K_h)\). Exact intertwining and \(Q_IW_h=W_h\) turn (8)--(10) into the complete core contribution to the mixed clock identity:

$$
\boxed{
\left\|
\int_0^\infty
W_I^*U(-t)V_{\rm c}U(t)e_I\,dt
\right\|
\le C_{\zeta,\chi_1}h^6\mathcal L_{h,I,\theta}.
}
\tag{11}
$$

The integral in (11) is a strong Hilbert-space limit. Its bound is uniform over the original finite seed space with the prescribed seed norm. The isometry of \(W_h\) is used only after the two physical smoothing factors have been established; it is not used as a positive-weight mapping theorem.

## Initial clock and remaining exterior

The static terminal result proves \(T\rho^{-1}\in\mathcal B\), so \(\|Te_0\|\le Ch^5\). At fixed \(h,I\), the same statement holds for \(e_I\):

$$
e_I\in D(T),\qquad \|Te_I\|\le C_{h,I}h^5.
\tag{12}
$$

Indeed smooth global energy filters preserve \(D(\rho)\). The range of the finite projection \(P_I\) lies in \(D(\rho)\) by the actual parent eigenfunction moment theorem, hence \(\rho P_I\) is bounded finite rank. Its norm is retained in \(C_{h,I}\). This supplies no uniform bound for those eigenfunction moments as \(h\to0\).

Equations (11)--(12) control the initial physical-clock term and the entire compact-core contribution. They do not yet control the full defect \(V\): the exact remainder is \(V-V_{\rm c}\), including the mixed core/exterior pieces of its nonlocal compressed kernel. Those pieces have not been discarded. The original clock is adapted to the chosen captured momentum plateau, and its current defect is only known to be globally bounded. Its value on all other open-channel shells is a separate issue.

A precise sufficient continuation is now available. If a physical clock agreeing with the original channel clock has both
\(\rho^\theta V\rho^\theta\in\mathcal B\)
on the complete admitted energy sector and the centered channel endpoint required by the finite-time mixed identity, then the same argument as (8)--(11) controls the whole residence integral. The resulting graph bound would have size
\(C_{h,I}h^5+C h^6\mathcal L_{h,I,\theta}\|\rho^\theta V\rho^\theta\|\).
Neither that global factorization nor that strong centered endpoint is inferred from the compact-core proof.

Even after those geometric statements are proved, a uniform \(O(h^5)\) channel graph estimate needs the quantitative LAP budget \(h\mathcal L_{h,I,\theta}=O(1)\), together with the remaining fixed-window graph constants. The existing all-rank zero-energy theorem applies instead to scaled energies \(O(h^{2/3})\); it does not supply this budget on the unchanged fixed positive binary window.

Thus core residence at each fixed nonthreshold \(h\) is an actual bounded contribution, without an assumption that the physical error never returns to the core. The companion [strong channel clock](binary-strong-channel-clock.md) supplies the complete clock factor and centered endpoint in the original restored ordinary sector and combines them with this residence estimate. Its remaining quantitative question is the semiclassical size of the displayed constants.
