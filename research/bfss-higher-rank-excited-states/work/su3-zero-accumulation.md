# SU(3) exclusion of zero accumulation

Date: 2026-10-12. Status: a new actual positive-point gap above zero for SU(3), with no angular restriction. The proof combines the actual low-energy profile escape, the all-rank ground-shift Hardy estimate, a homogeneous child current, and a refined full Hamiltonian neck estimate. It gives no higher-rank limiting absorption theorem. These deductions have not been independently reviewed.

## Result

There is $\epsilon_3>0$ such that the actual physical SU(3) Hamiltonian satisfies

$$
\boxed{\sigma_{\mathrm p}(H_3)\cap(0,\epsilon_3)=\varnothing.}
\tag{1}
$$

Together with the completed [compact-positive point count](su3-coupled-escape.md), this gives, for every finite $E_{\max}$,

$$
\boxed{
\sum_{0<E\le E_{\max}}\dim\ker(H_3-E)<\infty.
}
\tag{2}
$$

All ordinary types, superspins, and both conjugation signs are counted together. Combining (2) with [all-label polynomial decay](su3-all-label-polynomial-decay.md) gives the zero-uniform eigenstate estimate

$$
\|\rho_3^s\psi\|\le C_{s,E_{\max}}\|\psi\|,
\qquad H_3\psi=E\psi,\quad 0<E\le E_{\max},\quad 0\le s<5/2.
\tag{3}
$$

In particular the physical first moment is bounded uniformly down to zero. The constants and the positive gap are qualitative. No absence assertion is made at higher positive energies, and no eigenvalue is constructed. A zero-energy or positive-energy LAP for the full SU(3) continuous subspace is not part of this result.

## Contradiction sequence and actual escape

Suppose (1) fails. Choose normalized eigenvectors $\psi_j$ at distinct energies $E_j\downarrow0$, and their full finite normalized-charge orbits $\{\zeta_{j,I}\}$. Members with different $j$ are orthogonal. Every estimate below is summed over this fixed finite orbit, with constants independent of $j$.

The [actual low-energy scaling calculation](su3-low-energy-scaling.md) proves

$$
\begin{aligned}
\|\mathbf1_{\{\sqrt{E_j}\rho_3\le L\}}\zeta_{j,I}\|&\longrightarrow0
&&\text{for every finite }L,\\
\|\rho_3^{-1}\zeta_{j,I}\|^2&=o(E_j),\\
\|\chi\zeta_{j,I}\|^2+q_3[\chi\zeta_{j,I}]&=o(E_j)
&&\text{for every fixed compact cutoff }\chi.
\end{aligned}
\tag{4}
$$

The first assertion uses simultaneous accepted profiles of the rescaled eigenvector and its normalized charge image. Their limiting equations give a positive free-center eigenfunction, which must vanish. The second assertion is stronger than the immediate Hardy $O(E_j)$ bound: compact zero-Green localization treats a fixed core, exterior Hardy absorbs the energy on $r\le\varepsilon E_j^{-1/2}$, and the first assertion treats the remaining wavelength annuli. No positive-axis resolvent limit is used.

For the actual finite physical partition, (4) and the charge localization identity imply the inverse-square graph budget

$$
\sum_R R^{-2}\left(\|u_{j,I,R}\|^2+q_3[u_{j,I,R}]\right)=o(E_j),
\tag{5}
$$

with fixed enlarged annuli and compact terms included separately. The same budget transfers to the original retained graph norms by the actual extraction bound. Increasing the fixed inner radius preserves (4)--(5).

## Small source and retained energy

Use the actual proper and regular extractions from the completed current proof. Write

$$
f_I=L\zeta_{j,I},\qquad h_I=LQ_\alpha\zeta_{j,I},\qquad
S_\alpha f_I=h_I+F_I,
\tag{6}
$$

where $S_\alpha^2=K=H_2-\Delta_y/2$ in a proper chart and $S_\alpha^2=-\Delta_z/2$ in a regular chart. The index $j$ is suppressed on retained vectors. Actual bulk sources have size $R^{-5/2}$ in annular graph norm and conic charge sources have size $R^{-1}$ in mass norm. Equations (4)--(5), the actual complementary reconstruction, and the compact source estimate therefore give

$$
\sum_I\|F_I\|^2=o(E_j),\qquad
\sum_I\|F_{Q,I}\|^2=o(E_j^2).
\tag{7}
$$

The second source applies the same extraction defect to $Q_\alpha\zeta_{j,I}$, which is $\sqrt{E_j}$ times another orbit member. Constants in the raw source and complement bounds use only a fixed upper energy ceiling. Their squared errors are dominated by the inverse-square budget in (5).

For the bulk source alone, one may insert one further radius factor: $\sum_I\|rF_I^{\mathrm{bulk}}\|^2=o(E_j)$. Its annular squared coefficient is then $R^{-3}$, still dominated by (5). Compact bulk terms satisfy the same assertion by (4).

The orbit permutation gives $\sum_I\|h_I\|^2=E_j\sum_I\|f_I\|^2$. Consequently

$$
\boxed{
\sum_Iq_K[f_I]=E_j\sum_I\|f_I\|^2+o(E_j).
}
\tag{8}
$$

This holds for each chart and each enlarged original extraction. In particular the total retained charge graph, without its mass term, is $O(E_j)$.

The fast complements satisfy

$$
\sum_I\|g_I\|^2=o(E_j).
\tag{9}
$$

Indeed, their annular squared mass has the factor $R^{-3}$, which is dominated by (5), while compact pieces use (4). The finite physical partition and the exact isometric fast embeddings thus give an assembled retained mass bounded below by a fixed positive constant. One may equivalently normalize the summed orbit mass to a fixed constant throughout.

## Fixed positive child current

The [low-energy child-current calculation](su3-low-energy-child-current.md) proves, for the actual SU(2) adapted generator $A_2$, on the ground-orthogonal homogeneous charge domain,

$$
\left|\mathfrak c_{H_2}(A_2)[u]-2\|Q_2u\|^2\right|
\le C\|Q_2u\|\|H_2u\|+C\|H_2u\|^2.
\tag{10}
$$

Its hypotheses are the actual SU(2) block estimates, the exact charge-current identity, and the ground-shift Hardy estimate. In particular the homogeneous extraction estimate is established on $P\mathcal H_2$, $P=1-\Pi_{0,2}$; it is not a coercive estimate for the separate physical kinetic and potential energies.

Choose a fixed small $\delta_0>0$ and $\eta\in C_c^\infty(\mathbb R)$, equal to one on $[0,\delta_0/2]$ and with spectral support in $[0,\delta_0]$. The fixed ground-removed generator

$$
A_{\mathrm{low}}=P\eta(H_2)A_2\eta(H_2)P
\tag{11}
$$

has a bounded commutator satisfying

$$
\boxed{
B_{\mathrm{low}}=i[H_2,A_{\mathrm{low}}]
\ge H_2\eta(H_2)^2P\ge0.
}
\tag{12}
$$

The ground block and its cross terms vanish exactly. The difference from $\eta A_2\eta$ is bounded and finite rank. All constants in (11)--(12) are fixed before $j\to\infty$; no averaging time depends on $E_j$.

The same homogeneous extraction and exact charge-current identity also give the norm estimate

$$
\|[Q_{2,\alpha},A_{\mathrm{low}}]v\|
\le C_\eta\|Q_{2,\alpha}v\|.
\tag{12a}
$$

To see this, test the charge-current identity between $\eta P x$ and $\eta P v$. The principal term is bounded by $\|x\|\,\|Q_2v\|$. Each defect term is a product of the homogeneous bounds $\|rF\eta Px\|$, $\|r^{-1}aL\eta Pv\|$, or their reversed versions; $\|Q_2\eta Px\|\le C_\eta\|x\|$ bounds the test side. Ground removal permits every homogeneous estimate. This proves (12a) by duality. Evenness of the internal generator makes its commutator with the outer Clifford charge zero.

For large $j$, the child band $H_2\ge\delta_0/2$ is closed at parent energy $E_j$. The bounded residual

$$
G_I=(1+K)^{-1}(K-E_j)f_I
=S_\alpha(1+K)^{-1}F_I+(1+K)^{-1}F_{Q,I}
\tag{13}
$$

is $o(\sqrt{E_j})$ in norm. The closed-band multiplier is uniformly bounded, so $P_h=\mathbf1_{[\delta_0/2,\infty)}(H_2)$ obeys

$$
\sum_I\|P_hf_I\|^2=o(E_j),\qquad
\sum_Iq_K[P_hf_I]=o(E_j).
\tag{14}
$$

For the graph statement, commute $P_h$ through (6), use the same norm estimate on every charge partner, and apply (7). This includes child point and continuous spectrum.

Use the unweighted proper generator $A_{\mathrm{low}}+a_y$. It has no mixed radial-weight term. Equations (12)--(14) give

$$
\sum_I\langle f_I,i[K,A_{\mathrm{low}}+a_y]f_I\rangle
\ge\sum_Iq_K[f_I]-o(E_j).
\tag{15}
$$

Here $H_2\Pi_{0,2}=0$, and (14) pays $H_2(1-\eta^2)$. The regular scalar current gives $2q_{K_0}$. Thus the combined model bulk is bounded below by a positive constant times $E_j$ after (8)--(9), provided the actual current errors are $o(E_j)$ or an arbitrarily small multiple of the retained charge energy.

## Critical unfiltered neck

The earlier bound $R^{-1}n_R^2$ for the unweighted full Hamiltonian neck combined a scalar derivative with a mass norm. Keep these two quantities separate. On a regular neck write the original proper coefficient as

$$
u=T f_s+g_2,
\tag{16}
$$

with the actual inner scalar embedding and complement. Put $m_R$ for a nearby mass control and $k_R$ for the corresponding scalar derivative/charge control. The already proved complementary and physical derivative estimates give

$$
\|g_2\|\le CR^{-3/2}(m_R+k_R),\qquad
\|\nabla g_2\|\le CR^{-1}(m_R+k_R).
\tag{17}
$$

These are exactly the existing inhomogeneous complementary bounds, with the annular graph norm separated into mass and derivative parts. The proper retained charge forms are $O(E_j)$ by (8). The scalar derivatives on the neck have the same bound: the actual scalar $H^1$ comparison identifies them with regular-chart derivatives up to an $R^{-3/2}$ graph error, whose squared sum is $o(E_j)$ by (5). Thus $\sum_Rk_R^2=O(E_j)$ and $\sum_RR^{-2}m_R^2=o(E_j)$.

Let $a=A_2+a_y$ denote the unfiltered proper generator and $a_0$ its common total Cartan scalar model. Let $\theta$ be the compatible intrinsic slow cutoff. The known embedding calculation gives

$$
\begin{aligned}
\|a\theta T f_s\|&\le C(Rk_R+m_R),\\
\|[K,\theta]T f_s\|&\le C(R^{-1}k_R+R^{-2}m_R),\\
\|a\theta g_2\|&\le C(m_R+k_R),\\
\|[K,\theta]g_2\|&\le CR^{-2}(m_R+k_R).
\end{aligned}
\tag{18}
$$

The second line retains the normal fast derivative of the known section, whose size is $R^{-2}$ after multiplication by the cutoff gradient. It does not bound this term by the unrestricted physical kinetic norm, which would lose $R^{1/2}$.

The exact full Hamiltonian partition remainder is

$$
\mathfrak N(a,\theta;u)=2\operatorname{Re}i
\langle a\theta u,[K,\theta]u\rangle.
\tag{19}
$$

Expanding (19) using (16)--(18), its complementary and embedding errors are bounded by
$C(R^{-1}m_Rk_R+R^{-2}m_R^2+R^{-1}k_R^2)$.
For every $\epsilon>0$, Young's inequality and a sufficiently large fixed inner radius therefore give

$$
|\mathfrak N_{\mathrm{error},R}|
\le\epsilon k_R^2+C_{\epsilon,\delta}R^{-2}m_R^2.
\tag{20}
$$

The actual scalar $H^1$ matching error is $R^{-3/2}(m_R+k_R)$; its bilinear current terms obey the same bound. The common scalar sum leaves only the usual $R^{-2}$ quadratic IMS term. Hence the complete unfiltered neck contributes at most

$$
\epsilon\sum_Rk_R^2+o(E_j)
\tag{21}
$$

by (5) and (8). The coefficient $\epsilon$ can be chosen before $j\to\infty$.

## Critical filter neck

Filtering changes the matched child generator, so this correction must be retained in the complete Hamiltonian product term (19). Set

$$
q=1-\eta(H_2)^2,\qquad
D=\eta(H_2)A_2\eta(H_2)-A_2.
\tag{22}
$$

The actual original-support filter bound is

$$
\|r^{-1}D\theta u\|
\le C\left(\|Q_2q\theta u\|+\|r^{-1}u\|\right).
\tag{23}
$$

All norms may be summed over outer annuli because the internal operator commutes with that localization. The commutator $Q_2[q,\theta]$ is bounded by $C/r$, and the high-band graph estimate (14) applies to the enlarged original coefficient. Thus

$$
\sum\|r^{-1}D\theta u\|^2=o(E_j).
\tag{24}
$$

On the other side of (19), the actual inner decomposition gives the stronger bound

$$
\|r[K,\theta]u\|
\le C(k_R+R^{-1}m_R)
\tag{25}
$$

on each annulus, by the second and fourth lines of (18). Its squared sum is $O(E_j)$ by (5) and (8). Cauchy--Schwarz in (19) now proves that the entire fixed-filter neck correction is $o(E_j)$.

The finite-rank ground-block correction in (11), and the bounded commutator part of $D=-A_2q+[\eta,A_2]\eta$, require no new child-position moment. For any fixed bounded internal operator $C$, outer-weight commutation gives

$$
\|r^{-1}C\theta u\|\le\|C\|\,\|r^{-1}\theta u\|=o(\sqrt{E_j}).
\tag{26}
$$

Pairing this with (25) again gives $o(E_j)$. The actual adjoint extraction restores the tube cutoff before physical position is measured. No conic support is assigned to the nonlocal internal output.

The unweighted current has the same proper and total scalar dilation on the leading common chart. There is no difference of radial weights to estimate in this argument.

## Bulk error and contradiction

The physical charge block identity used in the completed current proof pairs the actual bulk residual only with the retained generator, after the angular cutoff is placed inside $\theta a\theta$. For the fixed filtered proper generator $a=A_{\mathrm{low}}+a_y$, its original-support bound and (8) give

$$
\sum_I\|r^{-1}af_I\|^2=O(E_j),\qquad
\sum_I\|r^{-1}ah_I\|^2=O(E_j^2).
\tag{27}
$$

The second estimate uses $h_I=\sqrt{E_j}$ times another extracted orbit member. The source bound following (7) therefore controls every bulk pairing $\langle F_{Q,I}^{\mathrm{bulk}},af_I\rangle$ and $\langle ah_I,F_I^{\mathrm{bulk}}\rangle$ by $o(E_j)$. For the charge-to-Hamiltonian conversion, (12a) and the free outer charge identity give $\sum_I\|[S_\alpha,a]f_I\|^2=O(E_j)$. Its pairing with $F_I^{\mathrm{bulk}}$ is again $o(E_j)$ by (7). This uses the charge-relative commutator bound; the earlier coarse $O(r)$ mass bound would not suffice at zero. The regular scalar current has the same estimates directly from $i[S_0,a_0]=S_0$. Compact inner currents are $o(E_j)$ by (4).

For each $j$, the eigenstate has all moments below order five, so the fixed unweighted current can also be justified by compact outer cutoffs and the established graph bounds. More generally the weak-current argument already permits removing outer cutoffs with unweighted graph tails. The exact physical eigenstate current is zero. Summing the proper and regular currents, using (15), (20)--(27), and choosing $\epsilon$ smaller than the fixed bulk coefficient gives

$$
0\ge cE_j-o(E_j),\qquad c>0,
\tag{28}
$$

a contradiction.

This proves (1). Equations (2)--(3) then follow from the already established compact-positive point count and polynomial moments on each finite-dimensional eigenspace. The proof uses the actual zero Green operator only for compact localization and the inverse-square error budget. It does not infer any positive-axis LAP from its sectorial convergence.
