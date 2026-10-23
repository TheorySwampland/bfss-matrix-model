# Point limit of the complete angular connection

**Batch 84 continuation.** The [regularized transport theorem](point-regularized-source-transport.md) identifies the actual shrinking-window source with a canonical formula containing the surviving angular correction and an explicit first variation in the full connection. The [radial charge graph bound](point-radial-charge-graph.md) controls the inverse-radius angular operator at fixed rank. The first connection response is retained, without a rank-uniform capture conclusion; the source note records the separately derived fixed-rank gap.

## Result and scope

At a fixed rank, the exact angular transport has a sharper limit on an actual primitive point sequence. Its Euler defect and its complete symmetric coordinate-connection defect tend to zero. The surviving angular correction is the commutator with the full retained connection, including every inherited mixed kernel. This is a bounded operator of radius order zero; its norm on the actual sequence is not proved to vanish.

Fix an admissible root floor and all parameters of the original forest. Let

$$
H\Psi_j=q_j^2\Psi_j,\qquad
Q_\alpha\Psi_j=q_j\Psi_j\Gamma_\alpha,
\qquad q_j\downarrow0,\qquad
\|\Psi_j\|_{\rm col}=1,
\qquad \eta_j=F\Psi_j.
\tag{1}
$$

All constants below may depend on this fixed rank and these fixed parameters. The column norm is normalized as in the [charge-scale Ward theorem](point-ward-capture-scale.md). Use the physical and canonical coordinate Cliffords and dilation operators to define

$$
\begin{aligned}
Z_\alpha&=C_\alpha F-FC_{{\rm ph},\alpha},
&X&=A_{\rm can}F-FA_{\rm ph},\\
\mathcal J&=X+\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}F,
&\mathsf K_B&=i\operatorname{av}_\alpha[C_\alpha,B_\alpha].
\end{aligned}
\tag{2}
$$

Here $B_\alpha$ is the complete original correction. In particular it retains $B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$ and the contraction-defect feedback in its source. Then

$$
\boxed{
\|X\Psi_j\|\longrightarrow0,
\qquad
\|\mathcal J\Psi_j\|\longrightarrow0,
\qquad
\left\|\operatorname{av}_\alpha
\{C_\alpha,B_\alpha\}\eta_j\right\|\longrightarrow0.
}
\tag{3}
$$

For the three angular operators of [the exact transport identity](point-angular-source-transport.md), this implies

$$
\boxed{
\begin{aligned}
\mathsf B_{\rm cov}\eta_j-F\mathsf B_{\rm ph}\Psi_j&\longrightarrow0,\\
\mathsf B_{\rm can}\eta_j-F\mathsf B_{\rm ph}\Psi_j
+\mathsf K_B\eta_j&\longrightarrow0,\\
\mathsf B_{\rm can}\eta_j-F\mathsf B_{\rm ph}\Psi_j
+2i\operatorname{av}_\alpha C_\alpha B_\alpha\eta_j&\longrightarrow0.
\end{aligned}
}
\tag{4}
$$

These are unfiltered norm identities on the actual columns. They do not move a physical energy or polarization filter through $F$. In particular they do not identify the analyzed physical Ward source with a canonical filter of $\mathsf K_B\eta_j$, prove that the charge-normalized source tends to zero, or exclude the point sequence. The corrected charges defining $\mathsf B_{\rm cov}$ are not assigned the canonical Clifford algebra.

## Actual escape and discard

Write $\rho=(1+r^2)^{1/2}$ on physical space and use the original total-radius weight $\Omega$ at every coefficient stage. At fixed forest parameters these weights are comparable on the kernels of the actual maps. An original fast gate has $|t|\le2$, and the complete forest has at most $N-1$ operations. The squared radius removed along any original prefix is therefore bounded by a constant depending only on $N$. Scalar copying, slice unitary maps and spin action preserve the total radius. The same bounded radial displacement holds for the corresponding synthesis kernels and their finite compositions.

Consequently the accepted point-state wavelength escape passes to every original prefix $P_k\Psi_j$, and bounded-radius pieces of those columns tend to zero in norm. In particular,

$$
\|\Omega_k^{-1}P_k\Psi_j\|=o(q_j),
\qquad
\|\Omega_k^{-s}P_k\Psi_j\|\longrightarrow0
\quad(s>0).
\tag{5}
$$

The first assertion uses the accepted physical inverse-radius refinement of wavelength escape; bounded radial displacement transfers it without inserting a new cutoff into the analysis.

For an actual operation $G=\Gamma V$ on $u_j=P_k\Psi_j$, distinguish its copied and physical discards:

$$
d_j=(I-\Gamma^*\Gamma)Vu_j,
\qquad
\Delta_j=(I-G^*G)u_j=V^*d_j.
\tag{6}
$$

The [actual copied-discard estimate](forced-child-fast-source.md#transition-and-complete-discard), applied to the original intermediate column with the entire inherited forcing controlled by the [forced-input recurrence](stopped-resonant-transport.md#forced-input-suffix-theorem), gives a uniform $\Omega^{3/2}$ norm for $d_j$. On any bounded-radius region, bounded radial displacement and the boundedness of $I-\Gamma^*\Gamma$ give $d_j\to0$ locally from the local convergence of $u_j$. On the complementary region its norm is at most $L^{-3/2}\|\Omega^{3/2}d_j\|$. Taking $j\to\infty$ and then $L\to\infty$ proves

$$
\boxed{\|d_j\|+\|\Delta_j\|\longrightarrow0.}
\tag{7}
$$

This uses the original copied discard, rather than replacing it by a terminal reconstruction error. The finite number of actual operations makes these assertions simultaneous over the forest.

## Vanishing Euler row

The accepted [physical squeeze calculation](physical-squeeze-current.md#actual-extraction-and-dilation) gives at one operation

$$
X_{\rm loc}
=-\frac32\mathscr R V-i\mathscr G V-i\Gamma e^{\rm Eul}.
\tag{8}
$$

The squeeze row is bounded at fixed rank. On the actual input it splits exactly as

$$
\mathscr R Vu_j
=\mathscr R\Gamma^*Gu_j+\mathscr R d_j.
\tag{9}
$$

The second term tends to zero by (7). The first has arbitrarily high fixed inverse-radius decay by the [original-gate overlap identity](squeeze-discard-current.md#exact-original-gate-overlap). The original-gate row $\mathscr G$ has the same type of decay: its fast Euler derivative is supported on $1\le|t|\le2$, where the common Gaussian moments give any fixed inverse power of the active child radius. On the support of an active child the moving floor makes that radius comparable, with fixed-rank constants, to the total radius. Equation (5) therefore makes both gate terms tend to zero.

The remaining scalar Euler row has the actual coefficients

$$
e^{\rm Eul}_0=\kappa u\rho_0'(u),\qquad
e^{\rm Eul}_a=\kappa u\rho_1'(u)\chi_a,
\qquad
u=r_{\rm child}/R_c,\quad
\kappa=R_0^2/R_c^2,
\quad R_c^2=R_0^2+\delta^2|z|^2.
\tag{10}
$$

Their support has $1\le u\le2$. There $\Omega^2\le C_\delta R_c^2$, so the squared scalar partition identity gives $\|e^{\rm Eul}\|\le C_{R_0,\delta}\Omega^{-2}$ as a column multiplier. Its contribution tends to zero by (5). The auxiliary collar Euler row vanishes after the original scalar column, as in (8). Hence $X_{\rm loc}u_j\to0$ at every operation. The exact finite telescoping sum for $X$ proves the first assertion in (3).

## Local angular estimate

The diagonal term requires angular concentration as well as radial escape. Let $W_\alpha$ be the full common fast diagonal at one active child, and write $B=\|b\|$ and

$$
\delta_b^2=\sum_{i<k}\|[b_i,b_k]\|^2.
\tag{11}
$$

The [common-band bound](common-fast-band.md#common-diagonal) is

$$
\|W_\alpha\|\le C_N\frac{\sqrt{\delta_b}}{B^2}.
\tag{12}
$$

This is the complete local fast diagonal, including its shared-phase connection, before addition of the scalar geometric or inherited connection. Its actual adaptive collar is a scalar multiplier, including where that collar depends on spectators. The diagonal is odd in the active child's fermions and acts trivially on the spectator fermions. The spectator coordinate Cliffords therefore anticommute with it under the actual graded product convention. Only the active child's slow coordinate multiplier remains in the anticommutator. Its norm is $B/\sqrt2$, so

$$
\boxed{
\|\{C_{{\rm tot},\alpha},W_\alpha\}\|
\le C_N\frac{\sqrt{\delta_b}}{B}
=C_N\left(\frac{\delta_b^2}{B^4}\right)^{1/4}.
}
\tag{13}
$$

The original moving floor gives $r_{\rm child}\ge R_c$ on this exterior scalar column. Since the current fast gate has bounded $|t|$ and the admissible root floor is fixed and large, $B\ge c_N\Omega_{\rm tot}$ there. This comparison concerns an active operation; no such lower bound is asserted for a stopped child.

Here is the comparison with the original physical tuple on the kernel of an actual prefix. Undoing the successive slice unitaries embeds all retained block coordinates into the original tuple. Their difference from that tuple consists of at most $N-1$ gated fast rows, each with norm at most $2$. Thus, after a norm-preserving gauge conjugation, the retained block-diagonal tuple $Y$ satisfies

$$
\|Y-X\|\le C_N,
\qquad
\delta_Y\le\delta_X+C_N(r_X+1),
\qquad
\delta_b\le\delta_Y.
\tag{14}
$$

The middle inequality is the direct expansion of $[Y_i,Y_k]-[X_i,X_k]$; the last follows by taking the selected diagonal block of the commutators of $Y$. Together with the active-radius comparison, this gives on that same kernel

$$
\frac{\delta_b}{B^2}
\le C_N\left(\frac{\delta_X}{\rho_X^2}+\rho_X^{-1}\right).
\tag{15}
$$

Apply Cauchy--Schwarz in each original fast contraction and sum the squared scalar factors using the actual partition identity. This is the same contractive row estimate used for the original analysis; it counts neither individual dyadic labels nor independent terminal products. Equations (13)--(15) imply, for the actual intermediate input,

$$
\left\|
\operatorname{av}_\alpha\{C_{{\rm tot},\alpha},W_\alpha\}Gu_j
\right\|
\le C_N\left[
\left\|\left(\frac{\delta_X^2}{\rho_X^4}\right)^{1/4}\Psi_j\right\|
+\|\rho_X^{-1/2}\Psi_j\|
\right].
\tag{16}
$$

The quartic ratio is bounded at fixed rank. The [fixed-rank commuting-cone concentration](stopped-primitive-low-energy.md#fixed-rank-compactness-away-from-the-commuting-cone) makes its displayed weighted norm tend to zero: split into a fixed small angular neighborhood and its complement, then let that neighborhood shrink after the point-sequence limit. The bounded-radius part tends to zero by local escape. The other term tends to zero by (5). Thus (16) vanishes. No angular cutoff is added to $F$ or to the actual source.

## Local symmetric defect

Retain the notation of the [exact local transport formula](point-angular-source-transport.md#remaining-fast-and-discard-term):

$$
G=\Gamma V,\qquad
U_\alpha=W_\alpha-\Gamma\mathcal C_\alpha\Gamma^*,
\qquad
Z_{\Gamma,\alpha}=C'_{\alpha}\Gamma-\Gamma C_{0,\alpha},
\qquad
\mathcal J_{\rm loc}=X_{\rm loc}
+\operatorname{av}_\alpha\{C'_{\alpha},U_\alpha\}G.
\tag{17}
$$

The real scalar-copy identity cancels its complete geometric anticommutator against the scalar Euler row. With $L_\alpha=[Q_\alpha,V]$, the exact remaining expression on $u_j$ is

$$
\begin{aligned}
\mathcal J_{\rm loc}u_j={}&X_\Gamma Vu_j
+\operatorname{av}_\alpha\{C'_{\alpha},W_\alpha\}Gu_j\\
&-\operatorname{av}_\alpha Z_{\Gamma,\alpha}L_\alpha u_j
-\operatorname{av}_\alpha\Gamma\mathcal C_\alpha
Z_{\Gamma,\alpha}^*Gu_j\\
&+\operatorname{av}_\alpha
\bigl(C'_{\alpha}\Gamma\mathcal C_\alpha
+\Gamma\mathcal C_\alpha C_{0,\alpha}\bigr)d_j.
\end{aligned}
\tag{18}
$$

The first term tends to zero by (8)--(10), with the scalar Euler row separated by the product rule. The second tends to zero by (16). Each term in the second line has one inverse-radius factor: $Z_\Gamma$ is bounded with its fixed radius conjugations, while $L$ and $\mathcal C$ have their accepted critical first-power bounds. Equation (5) therefore controls them. The operator multiplying $d_j$ in the last line is bounded because its coordinate multiplier is paired with that critical connection; (7) applies. This proves

$$
\boxed{\mathcal J_{\rm loc}u_j\longrightarrow0.}
\tag{19}
$$

Neither a derivative of $d_j$ nor the unbounded vector $C_0d_j$ is estimated separately. The grouping in (18) is essential.

## Complete inherited recurrence

The local conclusion propagates through the original connection recurrence. At one operation write $G=F_k$, $u=P_k\Psi_j$, and

$$
B'_\alpha=U_\alpha+GB_\alpha G^*,\qquad
Z_\alpha=C'_\alpha G-GC_\alpha,
\qquad D=I-G^*G,\qquad \Delta=Du.
\tag{20}
$$

Let $\mathcal J_k$ denote the cumulative defect from the physical input to the current stage. Direct multiplication gives the exact identity

$$
\boxed{
\begin{aligned}
\mathcal J_{k+1}\Psi_j={}&G\mathcal J_k\Psi_j
+\mathcal J_{\rm loc}u\\
&+\operatorname{av}_\alpha\Bigl[
-G\{C_\alpha,B_\alpha\}\Delta
+Z_\alpha B_\alpha(u-\Delta)
+GB_\alpha Z_\alpha^*Gu
\Bigr].
\end{aligned}
}
\tag{21}
$$

For verification, its inherited part is simply

$$
\{C'_\alpha,GB_\alpha G^*\}G
=G\{C_\alpha,B_\alpha\}(I-D)
+Z_\alpha B_\alpha(I-D)
+GB_\alpha Z_\alpha^*G.
\tag{22}
$$

The first remainder in (21) is bounded times $\Delta$. The other two have one inverse-radius factor, using the complete critical bounds on $B_\alpha$ and the fixed weighted conjugations of $Z_\alpha$. In particular,

$$
\|\mathcal J_{k+1}\Psi_j\|
\le\|\mathcal J_k\Psi_j\|
+\|\mathcal J_{\rm loc}u\|
+C\bigl(\|\Delta\|+\|\Omega_k^{-1}u\|
+\|\Omega_{k+1}^{-1}Gu\|\bigr).
\tag{23}
$$

Equations (5), (7), and (19), iterated over the finite original forest, prove $\mathcal J\Psi_j\to0$. Together with the Euler limit this proves every assertion of (3). No inherited connection, mixed kernel, or Gram-defect term has been omitted.

## Angular limit and source scale

The actual complete equation is

$$
(T_\alpha+B_\alpha)\eta_j
=q_j\eta_j\Gamma_\alpha+e_{j,\alpha}.
\tag{24}
$$

The accepted all-form estimate on $\Psi_j$ gives $\|(TF-FQ)\Psi_j\|_{\rm rms}=O(q_j)$ at fixed floor. Equation (5) and the self-adjoint critical bound give $\|B\eta_j\|_{\rm rms}=o(q_j)$, hence $\|e_j\|_{\rm rms}=O(q_j)$. The actual recursive source theorem supplies $\|\Omega^{5/2}e_j\|_{\rm rms}\le C$. Weighted interpolation now yields

$$
\|\Omega e_j\|_{\rm rms}
\le\|e_j\|_{\rm rms}^{3/5}
\|\Omega^{5/2}e_j\|_{\rm rms}^{2/5}
=O(q_j^{3/5})\longrightarrow0.
\tag{25}
$$

Therefore $\operatorname{av}_\alpha C_\alpha e_{j,\alpha}\to0$. The bounded coordinate defect also gives $q_jZ_\alpha\Psi_j\to0$. Insert these and (3) into the exact identities

$$
\begin{aligned}
\mathsf B_{\rm can}\eta_j-F\mathsf B_{\rm ph}\Psi_j
={}&2iq_j\operatorname{av}_\alpha Z_\alpha\Psi_j\Gamma_\alpha
+2i\operatorname{av}_\alpha C_\alpha e_{j,\alpha}\\
&-2i\operatorname{av}_\alpha C_\alpha B_\alpha\eta_j-iX\Psi_j,\\
\mathsf B_{\rm cov}\eta_j-F\mathsf B_{\rm ph}\Psi_j
={}&2iq_j\operatorname{av}_\alpha Z_\alpha\Psi_j\Gamma_\alpha
+2i\operatorname{av}_\alpha C_\alpha e_{j,\alpha}-i\mathcal J\Psi_j.
\end{aligned}
\tag{26}
$$

This proves (4). The primitive polynomial domain and the existing angular transport domain argument justify these identities on the actual columns. The proof uses no charge derivative of the omitted fast-position row.

The complete $\mathsf K_B$ is a bounded self-adjoint angular correction at fixed parameters. Equations (3)--(4) identify it as the only remaining connection term in this unfiltered comparison. Although $B\eta_j=o(q_j)$, multiplying by a coordinate removes its inverse-radius order. Wavelength escape supplies no upper radius bound that would make $C B\eta_j$ small. Neither the signed form envelope nor (3) bounds the norm of this commutator column by a quantity tending to zero.

## Ordered filter obstruction

The physical Ward source has the exact formula

$$
q_j^{-1}\chi_{\delta_j}(H/q_j^2)W_j
=\mathcal L_j^{\rm ph}\mathsf B_{\rm ph}\Psi_j,
\qquad
\mathcal L_j^{\rm ph}
=\frac{\sqrt H+q_j}{3q_j}
\chi_{\delta_j}(H/q_j^2)\mathscr P^{\rm ph}.
\tag{27}
$$

The actual smooth shell factor is bounded uniformly in $j$, and the whole physical $q_j^2$ atom of this source is zero. All multiplicities in that atom and in $\mathscr P^{\rm ph}$ remain present. The [charge-scale theorem](point-ward-capture-scale.md) transfers the norm of the already filtered vector in (27) through the original forest.

To use (4) to identify its source with a canonical angular connection, however, one would additionally need an ordered estimate on

$$
\boxed{
\bigl(F\mathcal L_j^{\rm ph}
-\mathcal L_j^{\rm can}F\bigr)
\mathsf B_{\rm ph}\Psi_j,
}
\tag{28}
$$

where $\mathcal L_j^{\rm can}$ uses the original canonical Hamiltonian, its own full simultaneous polarization, and the intended canonical shell. No such estimate follows from the existing transfer of the filtered vector. The unfiltered $\mathsf B_{\rm ph}\Psi_j$ has primitive finite moments for each $j$, but no uniform norm or suitable charge-graph bound has been established for it. The shrinking shell also has growing scalar derivative constants. Applying the all-form estimate to the bounded vector in (27) does not estimate (28).

Thus (4) isolates an actual order-zero angular connection column. The Ward prefactor in (27) would make its corresponding unnormalized contribution of order $q_j$ if the missing ordered comparison were proved. It is not yet an identification of the actual filtered source, and it supplies no lower bound or vanishing result for its norm. The original fixed-rank exclusion and finite-mass existence question remain open.

## Provenance

The own-unit entry was reread in full for this forward calculation. The actual angular transport, complete source recurrence, bounded coordinate defect, original squeeze/gate row, fixed-rank commuting-cone concentration, wavelength escape and all-form estimate are accepted inputs at their established scope. The new steps are the local angular/kernel estimate, the complete inherited recurrence (21), and their application to the point-limit identities. A focused helper independently derived that finite-forest recurrence. The Markdown style skill is applied. Only this new note is written; no external source, other unit, forum action, old-proof review, metadata edit or commit is involved. The new conclusions await independent review.
