# Binary completed-source real boundary

Date: 2026-10-16. Batch: 051. Status: the same completed binary source has a fractional physical spatial moment after a genuine global energy filter. Its full half-Fourier transform therefore has continuous, pole-subtracted physical resolvent boundary values on each fixed nonthreshold window, and its actual channel comparison error has an almost-everywhere energy bound. The constant may depend on $h$. No resolvent energy derivative or full wave-operator time graph is asserted. The unit [entry](../ENTRY.md) was read in full; no unchanged certificate was rerun. These deductions were reviewed in this batch.

## Same physical source

Keep the exact physical Hamiltonian $H_h=\mathbb H_h$, comparison $K_h$, wave operator $W_h$, preparation and four retained histories of [binary terminal channel completion](binary-terminal-channel-completion.md). Throughout, $x$ denotes the scaled physical coordinate for $H_h$; the original coordinate $X=Lx$ is used only in the dilation below. Suppress operator $h$ subscripts when harmless and set

$$
\begin{aligned}
v^\sharp(t)&=\sum_{i=0}^3J_i(t)u_i(t)+Wu_4(t),
&b_4(t)&=r_3(t)u_3(t),\\
\mathcal F^\sharp(t)&=(H-ih\partial_t)v^\sharp(t)
=G(t)+(F_4(t)-W)b_4(t),
&G(t)&=\sum_{i=0}^3\mathcal E_i(t)u_i(t)+\mathcal F_{\rm loc}(t),\\
R_t&=1+t,
&\rho&=\langle x\rangle.
\end{aligned}
\tag{1}
$$

The term $\mathcal F_{\rm loc}$ includes all source-cutoff, physical collar, neighboring-box and time-gluing errors of [binary capture time moment](binary-capture-time-moment.md). The accepted estimates are

$$
\|G(t)\|+\|\mathcal F^\sharp(t)\|\le Ch^6R_t^{-3},
\qquad
\mathfrak n_t(b_4(t))\le Ch^5R_t^{-2}.
\tag{2}
$$

Here $\mathfrak n_t$ is the finite captured-birth seminorm, including its fixed filtered graphs. All estimates also hold in operator norm from the original finite seed space $\mathscr G_h$. They do not replace $\mathfrak n_t$ by the norm of a sum of possibly cancelling seeds.

The actual physical output cuts place $G(t)$ in $\rho\le CR_t$. The future forcing

$$
g_t(s)=\mathcal R(F_4)(t+s)e^{-isK/h}b_4(t),
\qquad
\mathcal R(F_4)=HF_4-F_4K-ih\dot F_4,
\tag{3}
$$

has the same physical output property at radius $C(R_t+s)$, with

$$
\|g_t(s)\|\le Ch^2(R_t+s)^{-2}\mathfrak n_t(b_4),
\qquad
\|\rho g_t(s)\|\le Ch^2(R_t+s)^{-1}\mathfrak n_t(b_4).
\tag{4}
$$

These statements concern the existing cut physical maps. Their separately retained collar terms have the same or stronger bounds. No support property is assigned to $Wb_4$.

Choose a fixed real smooth compact energy function $\chi$, equal to one on the entire exact $K_h$ energy rectangle of the reducing channel and on a neighborhood of the observation window below. Exact intertwining gives

$$
\chi(H)Wb=Wb
\tag{5}
$$

for every admitted channel vector. This is a global physical spectral filter. No moving-box filter is identified with it.

## Global energy-filtered position growth

For $0<h\le1$, the actual physical real supercharge satisfies

$$
Q_h^2=H_h,
\qquad
\|[Q_h,\rho]\|\le Ch.
\tag{6}
$$

The second identity uses the bounded gradient of the gauge-invariant multiplier $\rho$; the polynomial matrix potential commutes with that scalar multiplier. If $a$ is any fixed smooth compact energy function, write $a(H_h)=\widetilde a(Q_h)$, $\widetilde a(q)=a(q^2)$. Fourier functional calculus and (6) give

$$
\|[\rho,a(H_h)]\|\le C_a h.
\tag{7}
$$

For two such energy factors $a_1,a_2$, the charge-square identity also gives

$$
a_1(H)[H,\rho]a_2(H)
=a_1(H)Q_h[Q_h,\rho]a_2(H)
+a_1(H)[Q_h,\rho]Q_ha_2(H),
\tag{8}
$$

whose norm is at most $C_{a_1,a_2}h$. Both charge factors are bounded on their fixed spectral supports. Choose nested energy factors equal to one on $\operatorname{supp}\chi$. Duhamel applied to their compression of $\rho$, with (7) controlling its complementary output, proves

$$
\boxed{
\|\rho e^{isH/h}\chi(H)f\|
\le C_\chi\bigl(\|\rho f\|+(1+|s|)\|f\|\bigr),
\qquad f\in D(\rho).
}
\tag{9}
$$

For precision, use $B=a_1(H)\rho a_2(H)$ with $a_2=1$ on the support of $\chi$ and $a_1=1$ on the support of $a_2$. Its commutator with $H$ is bounded by (8). The difference between $\rho e^{isH/h}\chi f$ and $Be^{isH/h}\chi f$ is controlled by $[\rho,a_2(H)]$. The initial term is bounded by $C(\|\rho f\|+h\|f\|)$. Bounded Lipschitz truncations of $\rho$ justify the identities on the common core and passage to $D(\rho)$.

In particular, $\chi(H)$ acts boundedly on $D(\rho^\theta)$, $0\le\theta\le1$, by interpolation between (7) and its unweighted bound. Equation (9) is linear physical position growth at fixed global energy. It does not use an unfiltered kinetic estimate with a radius-dependent negative-potential loss.

## Dyadic terminal estimate

The exact future Cook identity for the same birth, followed by (5), is

$$
(W-\chi(H)F_4(t))b_4(t)
=\frac ih\int_0^\infty e^{isH/h}\chi(H)g_t(s)\,ds.
\tag{10}
$$

Partition this integral into $s\in[0,R_t]$ and $s\in[2^{j-1}R_t,2^jR_t]$, $j\ge1$. Let $D_j$ denote the corresponding integral and put $S_j=2^jR_t$. On each interval, (4) and (9) give

$$
\|D_j\|\le ChS_j^{-1}\mathfrak n_t(b_4),
\qquad
\|\rho D_j\|\le Ch\mathfrak n_t(b_4).
\tag{11}
$$

The factor $h^{-1}$ in Cook's formula is included. The second estimate follows because both the original source radius and the propagation time are $O(S_j)$. Spatial interpolation and summation of the geometric series now prove, for $0\le\theta<1$,

$$
\boxed{
\|\rho^\theta(W-\chi(H)F_4(t))b_4(t)\|
\le C_\theta hR_t^{\theta-1}\mathfrak n_t(b_4).
}
\tag{12}
$$

The dyadic sum costs $[1-2^{\theta-1}]^{-1}$. It does not converge at $\theta=1$. Equation (12) treats the actual noncompact terminal channel term, with all fast and child components retained in the physical evolution.

Apply $\chi(H)$ to (1). The compact physical part is bounded using (2), its actual output radius and (7); the terminal part is (12). Thus

$$
\boxed{
\|\rho^\theta\chi(H)\mathcal F^\sharp(t)\|
\le C_\theta h^6R_t^{\theta-3},
\qquad 0\le\theta<1.
}
\tag{13}
$$

No weighted estimate for an unfiltered high-energy complement is inferred from (13). The full source will be retained through a separate, spectrally regular resolvent term.

## Source Fourier boundary

For $T\ge0$, define the full unchanged source transform, without a normalization factor, by

$$
\widehat{\mathcal F}_T(E)
=\int_T^\infty e^{iEt/h}\mathcal F^\sharp(t)\,dt,
\qquad E\in\mathbb R.
\tag{14}
$$

Equations (2) and (13) imply

$$
\begin{aligned}
\|\widehat{\mathcal F}_T(E)\|&\le Ch^6R_T^{-2},
&\|h\partial_E\widehat{\mathcal F}_T(E)\|&\le Ch^6R_T^{-1},\\
\|\rho^\theta\chi(H)\widehat{\mathcal F}_T(E)\|
&\le C_\theta h^6R_T^{\theta-2},
&\|\rho^\theta\chi(H)h\partial_E\widehat{\mathcal F}_T(E)\|
&\le C_\theta h^6R_T^{\theta-1}.
\end{aligned}
\tag{15}
$$

Indeed $h\partial_E$ inserts $it$, and $\int_T^\infty tR_t^{\theta-3}dt\le R_T^{\theta-1}/(1-\theta)$. Dominated convergence proves $C^1$ dependence in $L^2$ for the full transform and in $D(\rho^\theta)$ for its global energy-filtered part. The same bounds hold for its decaying upper-half-plane transform. They differentiate the source alone.

## Actual scaled nonthreshold window

The Hamiltonian in the [nonthreshold continuous-resolvent theorem](su3-nonthreshold-continuous-resolvent.md) is the unscaled $H_3$. Its exact relation to the present operator is the dilation recorded in [noncommuting energy moment](noncommuting-energy-moment.md#scaled-consequence):

$$
\begin{aligned}
L&=h^{-2/3},
&(U_Lf)(x)&=L^{36}f(Lx),\\
H_h&=L^{-1}U_LH_3U_L^*
=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x),
&A_h&=L^{-1}U_{L,2}H_2U_{L,2}^*.
\end{aligned}
\tag{16}
$$

For the child, $(U_{L,2}g)(b)=L^{27/2}g(Lb)$. These are dilations of the actual gauge-invariant spaces. Consequently the positive child threshold set in the present energy variable is

$$
\Sigma_{2,h}^+=h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr).
\tag{17}
$$

Fix $h$ and choose compact $I\Subset(0,\infty)\setminus\Sigma_{2,h}^+$, with a slightly larger compact positive neighborhood $I_+$ still disjoint from that set. Let $P_{I,h}$ be the sum of all actual $H_h$ eigenprojections with energies in $I_+$ and put $Q_{I,h}=1-P_{I,h}$. This removes finitely many actual parent poles. It does not remove the continuous child or restrict the physical angular space.

For $1/2<\theta<1$, the cited theorem, applied at the unscaled window $LI$, gives

$$
\boxed{
\sup_{E\in I,\ 0<|\eta|\le1}
\|\rho^{-\theta}Q_{I,h}(H_h-E-i\eta)^{-1}Q_{I,h}\rho^{-\theta}\|
\le C_{h,I,\theta}<\infty,
}
\tag{18}
$$

with norm-continuous boundary values for both signs. To check the scaling, $R_h(z)=L U_LR_3(Lz)U_L^*$ and $U_L\langle X\rangle U_L^*=\langle Lx\rangle$. Since $\langle x\rangle\le\langle Lx\rangle\le L\langle x\rangle$, one possible bound is

$$
C_{h,I,\theta}\le C L^{1+2\theta}\max\{C_{LI,\theta},1\}.
\tag{19}
$$

The direct scaled theorem covers $|\eta|\le L^{-1}$; larger heights in (18) follow from the self-adjoint resolvent estimate. Formula (19) supplies no polynomial semiclassical bound: the unscaled window grows, and its threshold separation and qualitative current constants are uncontrolled along that growth. An unscaled nonthreshold interval must therefore not be used unchanged for $H_h$.

## Full completed-source boundary

Write $\mathscr R_h(z)=(H_h-z)^{-1}$. For the full source (14), define

$$
\Psi_{T,\pm}(E)
=Q_{I,h}\mathscr R_h(E\pm i0)Q_{I,h}\widehat{\mathcal F}_T(E).
\tag{20}
$$

This boundary exists in $\mathcal H_{-\theta}$, the completion of the physical Hilbert space in the norm $\|\rho^{-\theta}\cdot\|$, is continuous in $E\in I$, and obeys

$$
\boxed{
\sup_{E\in I}\|\rho^{-\theta}\Psi_{T,\pm}(E)\|
\le C_{h,I,\theta}h^6R_T^{\theta-2},
\qquad \frac12<\theta<1.
}
\tag{21}
$$

Here and below the finite constant absorbs the fixed source data. To prove (20)--(21), split the source into its $\chi(H)$ and $1-\chi(H)$ parts. Equation (18) applied to $\rho^\theta\chi(H)\widehat{\mathcal F}_T$ handles the first part. In the second part, $\chi=1$ on a neighborhood of $I$, so

$$
Q_{I,h}\mathscr R_h(z)Q_{I,h}(1-\chi(H_h))
\tag{22}
$$

is analytic and bounded on $L^2$ near $I$. Its contribution is at most $Ch^6R_T^{-2}$ by (15), which is smaller than the right side of (21). Thus every physical source term remains, including the terminal $-Wb_4$. Neither a global energy localization of the original defect nor a positive spatial weight for its high-energy complement is assumed.

The weighted source derivative in (15) does not imply a derivative of (20). The continuous LAP gives no estimate here for $\partial_E\mathscr R_h(E\pm i0)$, and no full $T_KW_h^*$ graph is supplied.

## Almost-everywhere channel coefficient

Let $\mathscr U_K$ be a unitary spectral representation of the exact comparison on its reducing channel, with base measure $dE$, and let $\Pi$ denote any of the original bounded reducing channel projections, of norm at most one. Write

$$
\Gamma_W(E)=(\mathscr U_KW^*)_E,
\qquad
C_{\rm LAP}(h,I,\theta)
=\sup_{E\in I,\ 0<|\eta|\le1}
\|\rho^{-\theta}Q_{I,h}\mathscr R_h(E+i\eta)Q_{I,h}\rho^{-\theta}\|.
\tag{23}
$$

The constant in (23) uses the **scaled** operator $H_h$ and the **scaled** spatial weight $\rho=\langle x\rangle$ of (16). The positive jump of (18), with the $dE$ spectral normalization, bounds the weighted continuous spectral density. On a countable dense set of physical source vectors it therefore gives a simultaneous almost-everywhere bounded spectral trace. The exact isometry $W$ has range in the absolutely continuous subspace and intertwines the spectral projections. Hence $\mathscr U_KW^*$ is a decomposable fiber partial isometry of a full continuous spectral representation, and

$$
\boxed{
\|\Gamma_W(E)\rho^{-\theta}\|
\le C\,C_{\rm LAP}(h,I,\theta)^{1/2}
\quad\text{for almost every }E\in I.
}
\tag{24}
$$

The actual parent point states do not contribute, since $W^*P_{I,h}=0$. No asymptotic completeness is required for this fiber restriction.

Define the same late contribution to the actual coefficient error by its convergent $L^2$ integral:

$$
e_T=\frac ih\int_T^\infty e^{itK/h}\Pi W^*\mathcal F^\sharp(t)\,dt.
\tag{25}
$$

On $I$, $\chi=1$ makes the channel trace of $(1-\chi(H))\mathcal F^\sharp$ vanish. The integrable weighted bound (13), (24), and Bochner integration identify

$$
\begin{aligned}
(\mathscr U_Ke_T)(E)
&=\frac ih\Pi(E)\Gamma_W(E)\chi(H)\widehat{\mathcal F}_T(E)
\quad\text{for almost every }E\in I,\\
\operatorname*{ess\,sup}_{E\in I}\|(\mathscr U_Ke_T)(E)\|
&\le C_\theta C_{\rm LAP}(h,I,\theta)^{1/2}
h^5R_T^{\theta-2}.
\end{aligned}
\tag{26}
$$

This is an actual sharp-energy bound in essential supremum, on the original seed class. It does not select a canonical continuous channel frame or define the coefficient at every prescribed energy. At $T=0$ its vector is exactly $e_0=\Pi(a_{{\rm out},h}-W_h^*J_0(0)f_h)$, by the unchanged endpoint identity below.

The [stationary observation scale](sharp-energy-capture-obstruction.md) is $h^{13/3}$. A sufficient remaining quantitative budget, along the admissible scaled nonthreshold windows, is

$$
\boxed{
C_{\rm LAP}(h,I,\theta)=O(h^{-\beta}),\quad \beta<\frac43
\quad\Longrightarrow\quad
\operatorname*{ess\,sup}_{E\in I}\|(\mathscr U_Ke_0)(E)\|
=O(h^{5-\beta/2})=o(h^{13/3}).
}
\tag{27}
$$

For comparison, inserting the natural free semiclassical LAP scale $C_{\rm LAP}=O(h^{-1})$ into (26) would give

$$
\operatorname*{ess\,sup}_{E\in I}\|(\mathscr U_Ke_0)(E)\|=O(h^{9/2}).
\tag{28}
$$

Neither that rate nor any $\beta<4/3$ bound is proved for the actual global operator here. The dilation cost (19), including the growing unscaled window, must be accounted for before using such a hypothesis. Any further realization from channel norm to local Cauchy data has its own operator norm. Equations (26)--(28) give no prescribed-point value or energy derivative.

## Onset and endpoint

The source and global boundary estimates hold for every $T\ge0$ in the existing construction. The global LAP does not require deleting an early interval. For a desired tail tolerance $\varepsilon_h>0$, (21) gives the explicit sufficient choice

$$
T\ge\max\left\{0,
\left(\frac{C_{h,I,\theta}h^6}{\varepsilon_h}\right)^{1/(2-\theta)}-1
\right\}.
\tag{29}
$$

This onset can depend on $h$ without a known polynomial bound. If an additional stationary exterior cutoff is used, its actual capture onset must also be included in this maximum. No such exterior restriction is needed for (21) itself.

The original identities remain exactly

$$
v^\sharp(0)=J_0(0)f_h,
\qquad
a_{{\rm out},h}=f_h+\sum_{j=1}^4a_{j,h},
\qquad
W_ha_{{\rm out},h}-J_0(0)f_h
=\frac ih\int_0^\infty e^{itH_h/h}\mathcal F_h^\sharp(t)\,dt.
\tag{30}
$$

Using $T>0$ only splits the same integral into its retained early part and its tail. It changes neither the preparation nor the outgoing coefficient. The conclusion is a genuine real-axis boundary for the completed physical source on the stated pole-subtracted nonthreshold window. It gives no threshold boundary estimate, no constant uniform in $h$, and no prescribed-energy nonzero incoming coefficient.
