# SU(3) homogeneous extraction

Date: 2026-10-12. Status: actual form-domain extraction and bulk-defect estimates for the complete SU(3) channel cover, without eigenfunction complementary reconstruction. The retained angular transport remains explicit and is not bounded by the charge norm after multiplication by one radius. The bulk estimates below are sufficient for the corresponding part of a low-energy weak-current comparison; they do not establish the assembled positive commutator or its operator regularity. These deductions await independent review.

The input is the unrestricted raw charge block estimate in [continuous source map](su3-continuous-source-map.md), the actual channel geometry in [regular chart comparison](regular-chart-graph-comparison.md), the ground-shift Hardy estimate in [all-rank zero Green](all-rank-zero-green.md), and the fixed child generator from [low-energy child current](su3-low-energy-child-current.md). The completed eigenstate zero-accumulation argument is not used as a replacement for an operator estimate.

## Cover and statement

Write $H=H_3=Q_\alpha^2$, $\rho=\langle X\rangle$, and $P=1-\Pi_0(H)$. Ground-shift Hardy gives

$$
\|\rho^{-1}v\|\le C\|Q_\alpha v\|,
\qquad v\in D(Q_\alpha)\cap P\mathcal H.
\tag{1}
$$

Use a finite compatible exterior squared partition into proper $2+1$ charts, regular $1+1+1$ charts, and a massive remainder, with a fixed compact inner remainder. In chart $a$, let

$$
L_a=J_a^*\tau_a,\qquad
f_a=L_av,\qquad
g_a=(1-J_aJ_a^*)\tau_av,\qquad
S_a^2=K_a.
\tag{2}
$$

Here $K_a=H_2-\Delta_y/2$ in a proper chart and the free Cartan Hamiltonian in a regular chart. The exact density is included in $J_a$. The channel radius $r_a$ is comparable to $\rho$ on the physical support of the chart. Fast cutoffs are nested so that their derivatives are disjoint from the extracting bra. The angular support of a proper chart remains necessary.

Let $F_a=S_aL_a-L_aQ_\alpha$. Its exact split is

$$
F_av=F_a^{\mathrm{bulk}}v+
\sum_\nu[S_a,\theta_{a,\nu}]f_{a,\nu,+},
\tag{3}
$$

where the finite sum records the retained angular cutoffs and $f_{a,\nu,+}$ are the corresponding enlarged extractions using the same fast section. Fixed inner radial terms belong to the bulk. The complementary part of every angular-cutoff source also belongs to the bulk.

For the fixed cover, the actual homogeneous estimates are

$$
\boxed{
\sum_a\left(
\|S_af_a\|^2+\|r_a^{-1}f_a\|^2+
\|Q_\alpha g_a\|^2+\|r_a^{1/2}g_a\|^2+
\|r_a^{3/2}F_a^{\mathrm{bulk}}v\|^2
\right)
\le C\|Q_\alpha v\|^2.
}
\tag{4}
$$

They also hold for the finitely many enlarged extractions needed in (3). In particular,

$$
\sum_a\|\mathbf1_{r_a>R}r_aF_a^{\mathrm{bulk}}v\|^2
\le CR^{-1}\|Q_\alpha v\|^2.
\tag{5}
$$

If $\mathcal L v=(L_av)_a$, the squared partition makes $\mathcal L$ a contraction, and

$$
\boxed{
0\le\|v\|^2-\|\mathcal Lv\|^2
\le C\|Q_\alpha v\|^2.
}
\tag{6}
$$

Equation (6) is a statement about the complete assembled cover. The complement of one proper channel contains other open valleys and does not obey this estimate.

## Raw block absorption

Put $\mathfrak a(v)=\|Q_\alpha v\|+\|\rho^{-1}v\|$. Work first on the physical smooth core and sum compatible radial localizations. In a proper chart the retained model form is $q_{K_a}$, including the full physical SU(2) internal Hamiltonian. The raw annular estimates, valid without angular restrictions, are

$$
\begin{aligned}
\|(A_a-S_a)f\|
&\le C\bigl(R^{-3}\|S_af\|+R^{-5/2}\|f\|\bigr),\\
\|B_af\|
&\le C\bigl(R^{-3/2}\|S_af\|+R^{-1}\|f\|\bigr),\\
\|U_ag\|
&\le C\bigl(R^{-3/2}\|Q_\alpha g\|+R^{-1}\|g\|\bigr),\\
q_H[g]&\ge cR\|g\|^2.
\end{aligned}
\tag{7}
$$

The regular scalar chart has the same estimates with the free model charge. All constants refer to the fixed conic cover. The inequality for a proper retained input already includes the radius-dependent bound on its ordinary internal kinetic energy; it does not assume global coercivity of $T_B+V_{4,B}$ by $H_2+1$.

The weight comparison gives $\|r_a^{-1}f_a\|\le C\|\rho^{-1}v\|$. The retained charge blocks and the identity $Q_\alpha g_a=Q_\alpha(\tau_av)-Q_\alpha J_af_a$ imply

$$
\|Q_\alpha J_af_a\|
\le C\bigl(\|S_af_a\|+\|r_a^{-1}f_a\|\bigr),
\qquad
\|Q_\alpha g_a\|
\le C\bigl(\mathfrak a(v)+\|S_af_a\|\bigr).
\tag{8}
$$

Every physical cutoff derivative has size at most $C/\rho$ on its support. In the unweighted equation $S_af_a=L_aQ_\alpha v+F_av$, this includes the retained angular source: it costs only $C\|\rho^{-1}v\|$. The first and third lines of (7), followed by a sufficiently large fixed inner radius, give

$$
\|S_af_a\|\le C\mathfrak a(v)+\varepsilon\|Q_\alpha g_a\|.
\tag{9}
$$

Absorb (8) with $\varepsilon$ small. Thus $\|S_af_a\|+\|Q_\alpha g_a\|\le C\mathfrak a(v)$. Radial localization commutes with the fast projection and adds only an $O(r_a^{-1})$ charge term. Summing the actual complementary gap then gives

$$
\|r_a^{1/2}g_a\|\le C\mathfrak a(v).
\tag{10}
$$

The same proof applies on every enlarged chart before inserting its narrower angular cutoff. There is no equation $(H-E)v=0$, spectral resolvent source, or annular Schur minimizer in (8)--(10). Equation (1) makes all their bounds homogeneous in the physical charge norm.

## Bulk and angular cutoff

The uncut diagonal and complementary terms are $(S_a-A_a)f_a-U_ag_a$. Multiplying (7) by $R^{3/2}$ gives the respective bounds

$$
C\bigl(R^{-3/2}\|S_af_a\|+R^{-1}\|f_a\|\bigr),
\qquad
C\bigl(\|Q_\alpha g_a\|+R^{1/2}\|g_a\|\bigr).
\tag{11}
$$

These are square-summable by (8)--(10). The exact angular-cutoff calculation on an enlarged chart is

$$
\begin{aligned}
J_a^*[Q_\alpha,\theta]\,\tau_{a,+}v
={}&[S_a,\theta]f_{a,+}\\
&+[A_a-S_a,\theta]f_{a,+}
+J_a^*[Q_\alpha,\theta]g_{a,+}.
\end{aligned}
\tag{12}
$$

The intertwining identity follows from scalar multiplication commuting with the embedding; it includes its density and gauge covariance. The last two coefficients have sizes $O(r_a^{-4})$ and $O(r_a^{-1})$. After multiplication by $r_a^{3/2}$, they are bounded by $Cr_a^{-5/2}f_{a,+}$ and $Cr_a^{1/2}g_{a,+}$, respectively. They therefore belong to $F_a^{\mathrm{bulk}}$ with the bound (4). The fixed compact radial source is bounded by local charge regularity and $\|\rho^{-1}v\|$. This proves the bulk part of (4), and (5) follows immediately.

In contrast, the leading retained term satisfies only the critical estimate

$$
\left\|\sum_\nu[S_a,\theta_{a,\nu}]f_{a,\nu,+}\right\|
\le C\|\rho^{-1}v\|\le C\|Q_\alpha v\|.
\tag{13}
$$

There is no analogous bound with an additional factor $r_a$ on the left. Indeed, choose normalized regular scalar-valley packets at radius $R$, varying on scale $R$, supported inside a nontrivial proper/scalar transition. Their exact compact fast embeddings satisfy $q_H[v_R]=O(R^{-2})$ by (7), while the Clifford symbol identity gives

$$
\|[S_a,\theta]f\|^2
=\tfrac12\||d\theta|f\|^2,\qquad
\|r_a[S_a,\theta]f_{a,+,R}\|\ge c>0.
\tag{14}
$$

The transition may be chosen where $r_a|d\theta|\ge c$. Actual extraction comparison changes the second estimate by a term tending to zero. Subtracting the finite-dimensional ground projection preserves the charge energy and changes the moving-shell estimate by a term tending to zero. Thus this failure persists on $P\mathcal H$.

The leading angular source is consequently not a bulk error with a missing factor supplied by Hardy. Nor does (13) become $o(\|Q_\alpha v\|)$ on general low-energy spectral vectors. Its signed partition contribution must remain in the assembled current.

## Assembled omitted mass

Complete the physical squared partition by a compact piece and a piece supported away from every commuting valley. The latter has $V_4\ge c\rho^4$, with Yukawa term bounded below by $-C\rho$. The physical charge IMS identity controls its norm by $C\mathfrak a(v)$. The compact piece has the same bound because $\rho$ is bounded there.

For each retained piece, exact isometry gives $\|\tau_av\|^2=\|L_av\|^2+\|g_a\|^2$. The squared partition, (10), and the preceding remainder bounds therefore prove (6).

For $u\in D(H)\cap P\mathcal H$, the same result applied to $Q_\alpha u$ gives the useful operator energy identity

$$
\sum_a\|L_aQ_\alpha u\|^2
=\|Q_\alpha u\|^2-\|\mathcal M Q_\alpha u\|^2,
\qquad
\|\mathcal M Q_\alpha u\|\le C\|Hu\|,
\tag{15}
$$

where $\mathcal M=(1-\mathcal L^*\mathcal L)^{1/2}$. On $\mathbf1_{(0,\delta]}(H)\mathcal H$, the omitted charge mass is therefore $O(\delta q_H[u])$. This statement is independent of any eigenvector localization argument.

## Weak-current interface

The unfiltered, ground-removed SU(2) child generator is sufficient for the charge-level interface. Write

$$
A_2^0=P_2A_2P_2,\qquad P_2=1-\Pi_0(H_2),
\qquad a_a=A_2^0+a_y
$$

in a proper channel, and use the total Cartan dilation in a regular scalar chart. The difference $A_2^0-A_2$ is bounded finite rank, since $A_2\Pi_0(H_2)$ is bounded. On the original extraction support, the child tube estimate and (4) give

$$
\|r_a^{-1}a_aL_av\|\le C\|Q_\alpha v\|.
\tag{16}
$$

There is an exact form comparison, with no internal spectral filter:

$$
\mathfrak c_{S_a}(a_a)[x,y]
=\langle x,S_ay\rangle+\mathfrak r_a[x,y],
\qquad
|\mathfrak r_a[x,y]|\le C\|S_ax\|\,\|S_ay\|.
\tag{17}
$$

For the child, apply the exact SU(2) charge-current identity to $P_2x,P_2y$. Its principal difference from $\langle x,Q_{2,\alpha}y\rangle$ is

$$
-\langle M_2P_2x,M_2Q_{2,\alpha}y\rangle
+\langle L_2P_2x,F_2P_2y\rangle.
$$

The homogeneous omitted-mass estimate bounds the first factor by $C\|Q_{2,\alpha}x\|$, while $\|M_2Q_{2,\alpha}y\|\le\|Q_{2,\alpha}y\|$ uses only contraction. The second term is bounded by the weighted factors $r_2^{-1}L_2P_2x$ and $r_2F_2P_2y$. The remaining two defect pairings have the same bound, by the homogeneous $r_2F_2$ and $r_2^{-1}aL_2$ estimates. Thus the child remainder is bounded by $C\|Q_{2,\alpha}x\|\|Q_{2,\alpha}y\|$. The outer free commutator is exact, and the anticommuting product charges satisfy $\|Q_{2,\alpha}f\|^2+\|q_{y,\alpha}f\|^2=\|S_af\|^2$, proving (17). This is a charge-form estimate, not an unfiltered operator-norm bound on the commutator.

For the candidate $\mathcal A=\sum_aL_a^*a_aL_a$, the exact charge-current identity is

$$
\begin{aligned}
\mathfrak c_{Q_\alpha}(\mathcal A)[u,v]
={}&\sum_a\mathfrak c_{S_a}(a_a)[L_au,L_av]\\
&+i\sum_a\bigl(-\langle F_au,a_aL_av\rangle
+\langle a_aL_au,F_av\rangle\bigr).
\end{aligned}
\tag{18}
$$

The part of the second line containing $F_a^{\mathrm{bulk}}$ is bounded by $C\|Q_\alpha u\|\|Q_\alpha v\|$, and its tail beyond radius $R$ is bounded by $CR^{-1/2}\|Q_\alpha u\|\|Q_\alpha v\|$, using (5) and (16). The model remainder (17), summed over the cover, obeys the same homogeneous bound by (4). In the Hamiltonian current, insert $(u,v)=(Q_\alpha u,u)$ and $(u,Q_\alpha u)$ as in the SU(2) identity. These errors are at most $C\|Hu\|\|Q_\alpha u\|$, hence $O(\sqrt\delta\,q_H[u])$ below energy $\delta$. No separate child high-energy band or energy-dependent internal filter is needed for this step.

Equation (18) has a separate angular-transport part. Even for identical free charts, taking absolute values chart by chart loses its principal cancellation. For degree-zero cutoffs and one common dilation, $\sum_a\theta_a a\theta_a=a$ exactly. Its Hamiltonian current is the common free current; the apparent scalar IMS excess in the sum of localized kinetic forms must cancel against the signed partition terms. The homogeneous bulk estimates above neither remove nor replace this identity.

The final section below transports that signed cancellation through the genuine overlaps, using the spatial tail of the finite-rank correction in $A_2^0$. These estimates supply the operator bounds for extraction, omitted mass, bulk conversion, and charge transport. They do not import the eigenstate complementary gain $r^{3/2}g\in L^2$, an eigenstate $o(E)$ inverse-square estimate, or any self-adjointness or commutator-regularity conclusion for $\mathcal A$.

## Weighted ground correction

For the SU(2) child choose the smooth adapted physical weight $w\asymp\beta=\langle B\rangle$ from its generator construction. It has bounded gradient and equals the scalar radius $r_2$ on the entire compact fast-kernel support. Consequently $wI_2=I_2r_2$ and $L_2w=r_2L_2$ exactly. For every fixed $s\ge0$,

$$
[w^s,A_2]=I_2[r_2^s,a]I_2^*,
\qquad
\|[w^s,A_2]\phi\|\le C_s\|w^s\phi\|.
\tag{19}
$$

The commutator is a zeroth-order fast-kernel operator: $[r_2^s,a]=i\,y\cdot\nabla r_2^s$, whose coefficient is bounded by $C_sr_2^s$.

For a ground vector $\phi$, $Q_{2,\alpha}\phi=0$. Apply the established generator estimate to $w^s\phi$:

$$
\begin{aligned}
\|A_2(w^s\phi)\|
&\le C\bigl(\|wQ_{2,\alpha}(w^s\phi)\|+\|w^s\phi\|\bigr)\\
&\le C_s\|w^s\phi\|.
\end{aligned}
\tag{20}
$$

The second line uses $Q_{2,\alpha}(w^s\phi)=[Q_{2,\alpha},w^s]\phi$ and $|dw|\le C$. Ground-state moments supply $\|w^s\phi\|<\infty$ for every $s<5/2$. Smooth bounded weight truncations, followed by compact radial cutoffs, justify (19)--(20) and their generator-domain statements by closedness. Thus

$$
\boxed{
\|\beta^sA_2\phi\|\le C_s\|\beta^s\phi\|,
\qquad 0\le s<5/2.
}
\tag{21}
$$

Let $D_2=A_2^0-A_2=-\Pi_0A_2-A_2\Pi_0+\Pi_0A_2\Pi_0$, with $\Pi_0=\Pi_0(H_2)$. Its finite-rank factors are ground vectors and their $A_2$ images. Equations (19)--(21) and finite dimensionality give

$$
\boxed{
\|\beta^sD_2\|+\|D_2\beta^s\|<\infty,\qquad
\|\mathbf1_{\beta>R}D_2\|+\|D_2\mathbf1_{\beta>R}\|
\le C_sR^{-s},
\quad 0\le s<5/2.
}
\tag{22}
$$

This supplies both output and input tails for the actual bounded ground correction on a proper/scalar neck. Any fixed choice $1<s<5/2$ is available. No weighted Schrödinger propagation or spatial support preservation by the ground projection is used.

## Homogeneous neck transport

The signed charge transport has a stronger estimate than its individual retained cutoff factors. On a fixed regular overlap, choose enlarged annular control numbers $\mathfrak a_R(v)$ containing the localized physical charge norm and $R^{-1}$ times the localized mass. Bounded overlap, charge IMS, and (1) give

$$
\sum_R\mathfrak a_R(v)^2\le Cq_H[v].
\tag{23}
$$

All cutoffs used below have support and derivative support inside these enlarged annuli. Put $f_0=L_{111}x$, $h_0=L_{111}y$, and let $f_j,h_j$ be singly extracted proper coefficients. With $T_j$ the internal scalar embedding, the raw gap and actual section comparison give

$$
\begin{aligned}
f_j&=T_jf_0+d_j,& \|d_j\|&\le CR^{-1/2}\mathfrak a_R(x),\\
h_j&=T_jh_0+e_j,& \|e_j\|&\le CR^{-1/2}\mathfrak a_R(y).
\end{aligned}
\tag{24}
$$

Indeed $d_j=L_{21,j}g_0+L_{21,j}(J_{111}-J_{21,j}T_j)f_0$. The first term is bounded by $CR^{-1/2}\mathfrak a_R(x)$ using the raw scalar complementary gap. The second is bounded by $C(R^{-3/2}\|f_0\|+R^{-2}\|\nabla f_0\|)$, which has the same bound. This retains the entire internal child complement. Moreover

$$
k_R(f_0):=\|\nabla f_0\|+R^{-1}\|f_0\|
\le C\mathfrak a_R(x),\qquad
\|S_jf_j\|+R^{-1}\|f_j\|\le C\mathfrak a_R(x),
\tag{25}
$$

and similarly for $h_0,h_j$. These use only (4).

Let $\theta_j$ be the common degree-zero squared partition, and set $M_j=[S_j,\theta_j]$. First use the uncorrected generator $a_j=A_2+a_y$. The local partition transport is

$$
\mathfrak T_j[f,h]
=-i\langle M_jf,a_j\theta_jh\rangle
+i\langle a_j\theta_jf,M_jh\rangle.
\tag{26}
$$

The original-support generator estimate gives $\|a_j\theta_jh_j\|\le CR\mathfrak a_R(y)$. It uses the projected internal generator and the positive outer kinetic form, and does not estimate the ordinary internal gradient by the child energy.

For the known scalar section there is the sharper bound

$$
\boxed{\ \|a_jM_jT_jf_0\|\le Ck_R(f_0).\ }
\tag{27}
$$

For its internal part, extract first: with $N_j=T_j^*M_jT_j$, the actual section moments and their parameter derivatives give $\|N_j\|\le CR^{-1}$ and $\|\nabla_xN_j\|\le CR^{-2}$. Hence $A_2M_jT_jf_0=T_ja_x(N_jf_0)$ has the bound (27). The outer dilation differentiates $M_j$ and the known section only; $\nabla_yM_j=O(R^{-2})$, and $T_j$ is independent of $y$ in product coordinates, or has $O(R^{-1})$ derivative in a compatible frame. This proves (27) with no derivative of an unknown fast-complement vector.

To compare one half of (26), write $F=T_jf_0$, $G=T_jh_0$ and expand asymmetrically:

$$
\langle M_jf_j,a_j\theta_jh_j\rangle
-\langle M_jF,a_j\theta_jG\rangle
=\langle M_jd_j,a_j\theta_jh_j\rangle
+\langle M_jF,a_j\theta_je_j\rangle.
\tag{28}
$$

The first term is bounded by $CR^{-1}\|d_j\|\cdot R\mathfrak a_R(y)$. In the second, move $a_j$ onto $M_jF$, and use (27) and $\|e_j\|$. Treat the adjoint half with $x,y$ exchanged. Thus

$$
|\mathfrak T_j[f_j,h_j]-\mathfrak T_j[T_jf_0,T_jh_0]|
\le CR^{-1/2}\mathfrak a_R(x)\mathfrak a_R(y).
\tag{29}
$$

In particular neither $a_jM_jd_j$ nor $a_jM_jf_j$ is estimated. The expansion (28) includes the quadratic mismatch term in its first summand and needs no small graph norm for $d_j$ or $e_j$.

For the remaining known-section comparison, the actual cutoff-symbol bra remainder is $O(R^{-5/2})$, including the exact density and coordinate identification. It is paired with a generator of size $CRk_R$, while $\|f_0\|\le CR\mathfrak a_R(x)$; its contribution is therefore $CR^{-1/2}\mathfrak a_R(x)\mathfrak a_R(y)$. The compatible cutoff and section comparisons have the same or smaller bound. The leading known-section terms are exactly the common scalar transport. They sum to zero because the total Cartan dilation $a_0$ commutes with each degree-zero $\theta_j$ and $\sum_j\theta_j[S_0,\theta_j]=0$.

Finally restore $D_2=A_2^0-A_2$. On the neck, $M_j$ is supported where the internal radius $\beta\asymp R$, and $\|M_j\|\le CR^{-1}$. Equation (22) therefore bounds each additional pairing by

$$
C_sR^{-1-s}\|f_j\|\|h_j\|
\le C_sR^{1-s}\mathfrak a_R(x)\mathfrak a_R(y).
\tag{30}
$$

The output tail of $D_2$ is used in one half and its input tail in the adjoint half. No support assertion for $D_2\theta_jh_j$ is needed. Combining (29)--(30) with the exact leading scalar cancellation proves

$$
\boxed{
|\mathfrak T_{\mathrm{neck},R}[x,y]|
\le C_s\bigl(R^{-1/2}+R^{1-s}\bigr)
\mathfrak a_R(x)\mathfrak a_R(y),
\qquad 1<s<5/2.
}
\tag{31}
$$

Summation beyond $R_0$ gives the coefficient $C_s(R_0^{-1/2}+R_0^{1-s})\|Q_\alpha x\|\|Q_\alpha y\|$. This is an actual charge-transport estimate for arbitrary ground-orthogonal form vectors. It uses the raw $R^{-1/2}$ complement norm, not the stronger eigenstate reconstruction. The common scalar cancellation is performed before taking norms; no Hamiltonian IMS remainder is introduced at this charge level. Compact core approximation, the symmetry of the known generators, and the displayed bounds extend the annular identities from smooth tests to their form domains.
