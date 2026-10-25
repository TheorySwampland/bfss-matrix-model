# Hard current without a matrix cap

Batch-99 update: the [polynomial current theorem](stopped-polynomial-radius-current.md) extends the actual outer-current partition through native radius $\sqrt n$ with the original floor and child threshold $(\log N)^{3/2}$. A wider radius-$n$ alternative pays an explicitly enlarged floor. Both include the Ward gradient and complete source. The stronger almost-full rank and lower child threshold in the logarithmic window below are retained.

## Result

The actual signed hard-child current and its localized Ward flux obey the outer tube estimate throughout a growing native radius window, with no matrix cap. In particular the observation may select the complement of the previous cap. Its derivative is paid while the original physical coefficient, hard projection and complete canonical source remain unchanged.

For an explicit choice of parameters, child ranks $n\ge m=\lceil(\log N)^{8/15}\rceil$ suffice, and the included physical radius is $r_n\le s_n\log(en)$, where $s_n=\sqrt{n^2-1}\,n^{-1/6}$. The source debit is $O(N^{-10/3}\log^2N)$ relative to the parent charge. The surviving current inside that growing ball lies on actual compressions of rank $n-O(n\log\log n/\log n)$ with a quantified full traceless commutator gap.

Thus the matrix-cap complement is no longer a separate unclassified current region. High-cap configurations with the retained almost-full block geometry are still included in the remaining current. The smaller ranks, that stiff current and current beyond the growing radius remain unresolved. This is a batch-98 derivation, pending independent review; it does not decide the finite-mass point-spectrum question.

## Radius-only physical input

Retain the native scaling and actual hard projection from [the preceding current theorem](stopped-outer-current-source.md):

$$
\begin{gathered}
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad
s_n=\sqrt{d_n}\,n^{-1/6},\qquad y=X/s_n,\\
\alpha_n=\frac{2}{d_nn^{1/3}},\qquad
\mathscr L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n^{\mathrm{bos}}+2\Phi_n,
\quad \|\Phi_n(y)\|\le4\sqrt2|y|,\\
P_n=P_{n,\tau_n},\qquad C_n=1-P_n,
\qquad0\le\tau_n\le\frac12.
\end{gathered}
\tag{1}
$$

The intrinsic compact-response radius remains $R_n\ge1$. A different symbol will denote the expanding native observation radius:

$$
\mathcal R_n=2\log(en),\qquad
\frac1{16}<p<\frac12,\qquad
\eta_n=\frac{\mathcal R_n}{2}n^{-p}.
\tag{2}
$$

Use the exact new calibration from [the radius-only block theorem](core-radius-block-source.md). For the full orbit-saturated block distance $f_\theta$ of the preceding note, set

$$
\begin{gathered}
\mathfrak k_n=(8p-\tfrac12)\log n-\log(2^8C_{\mathrm{flag}}),\qquad
\kappa_n=\frac{27}{2}\left(1+\log\frac{\mathcal R_n}{2}\right),\\
\theta_n=\frac{\kappa_nd_n+(n-1)\log2}{n^2\mathfrak k_n},\qquad
\theta_n\sim
\frac{27(1+\log(\mathcal R_n/2))}{(16p-1)\log n},\\
\mathcal O_n=\{|y|<\mathcal R_n,\ f_{\theta_n}(y)<4\eta_n\},\qquad
\mathscr L_{n,\mathcal O_n}^{D}>15\mathcal R_n I.
\end{gathered}
\tag{3}
$$

Here $C_{\mathrm{flag}}=64\pi(9/8)^9e^{9/2}$. All assertions concern sufficiently large $n$ for which the explicit profile family is nonempty and $0<\theta_n<1/2$. The input theorem proves (3) on the whole radius ball, using only the automatic inequality $\sqrt n\|\sum_i y_i^2\|_{\mathrm{op}}^{1/2}\le\sqrt n|y|$. No separate cap restriction or exceptional high-matrix-norm set is used.

## Buffered observation including the cap complement

Choose a lower radial cutoff $a_-=0$ on $|y|\le1/4$ and $a_-=1$ on $|y|\ge1/3$, with fixed Lipschitz constant. Let $a_{+,n}=1$ on $|y|\le\mathcal R_n/2$ and $a_{+,n}=0$ on $|y|\ge3\mathcal R_n/4$, with derivative at most $C/\mathcal R_n$. Choose $b(t)=1$ for $t\le1$ and $b(t)=0$ for $t\ge2$, with bounded derivative. All these functions take values in $[0,1]$.

An optional real child-coordinate observation $\omega_n$ may satisfy

$$
\|\omega_n\|_\infty\le1,\qquad
\operatorname{Lip}_y(\omega_n)\le C_\omega\sqrt n.
\tag{4}
$$

For example let $t_n(y)=\sqrt n\|\sum_i y_i^2\|_{\mathrm{op}}^{1/2}$, whose Lipschitz constant is at most $\sqrt n$, and take $\omega_n=1-c(t_n)$, where $c=1$ below $3/2$ and $c=0$ above $7/4$. This is exactly a smooth observation of the previous cap complement. The choice $\omega_n=1$ observes all matrix norms at once. Require $\omega_n$ to preserve the physical gauge constraint; the examples also preserve spatial rotations and parity.

Define

$$
\begin{gathered}
\chi_n^\omega
=\omega_n a_-a_{+,n}b(f_{\theta_n}/\eta_n),\\
S_n=\{1/4\le|y|\le3\mathcal R_n/4,\ f_{\theta_n}\le2\eta_n\},\qquad
\delta_n=\min\{\mathcal R_n/4,\ 2\eta_n\sqrt{\theta_n}\}.
\end{gathered}
\tag{5}
$$

The support of $\chi_n^\omega$ and its gradient lie in $S_n$, regardless of the location of the cap boundary of $\omega_n$. The actual distance and derivative estimates are

$$
\begin{gathered}
\operatorname{dist}(S_n,\mathcal O_n^c)\ge\delta_n,
\qquad \delta_n=2\eta_n\sqrt{\theta_n}\quad\text{eventually},\\
\|\nabla_y\chi_n^\omega\|_\infty
\le C_\omega\sqrt n+C\left(1+\eta_n^{-1}\theta_n^{-1/2}\right)
\le C_{p,\omega}\sqrt n.
\end{gathered}
\tag{6}
$$

The last inequality uses fixed $p<1/2$. The quantity $\omega_n$ remains part of the observable. The actual coefficient is not changed to $\omega_n\eta$, so no new canonical source $[T_\alpha,\omega_n]\eta$ is created or presumed small. Neither $\omega_n$ nor the other cutoffs is commuted through a hard or spectral projection.

## Physical mass and gradient capture

The exact right-intertwining localization argument of the preceding note applies to (3). For its compact soft family, $\mathcal V=U_nE_{n,\tau_n}$ satisfies $\mathscr L_n\mathcal V=(\alpha_nV_n)\mathcal V\mu$, with $0\le\mu=(K_n^{-1}-1)E_{n,\tau_n}\le1$ and $\|\alpha_nV_n\|\le1$ for large $n$. Its norm is at most $CR_n$, while its inverse on its selected range has norm at most $C/R_n$. For the actual total low projection $\Pi_\Lambda$, the corresponding right action has norm at most $\alpha_n\Lambda$.

The local gap minus either right-action bound is at least $14\mathcal R_n$ when $\alpha_n\Lambda\le1$. Distance cutoffs therefore have squared contraction at most $1/4$ at step $2h_n/\sqrt{14\mathcal R_n}$. Define the dimensionless exponent

$$
\Xi_n:=\frac{\eta_n\sqrt{\theta_n\mathcal R_n}}{h_n}
\asymp_p n^{2-p}\mathcal R_n^{3/2}
\sqrt{\frac{1+\log(\mathcal R_n/2)}{\log n}}
\asymp_p n^{2-p}\log n\sqrt{\log\log n}.
\tag{7}
$$

The last asymptotic uses (2) and concerns large $n$. Iterate inside a fixed fraction of the margin (6). Local Caccioppoli then costs $C\mathcal R_n$ in the squared native gradient, because $2\Phi_n\ge-8\sqrt2\mathcal R_n$ on the buffered set. The extra cutoff contribution $h_n^2\delta_n^{-2}$ is $o(\mathcal R_n)$. Dividing by the compact family's lower range norm and subtracting the two controlled families gives

$$
\boxed{
\|\mathbf1_{S_n}C_n\Pi_\Lambda\|^2
+\frac{(s_nh_n)^2}{\mathcal R_n}
\|\mathbf1_{S_n}\nabla_XC_n\Pi_\Lambda\|^2
\le C_p e^{-c_p\Xi_n},\qquad \alpha_n\Lambda\le1.
}
\tag{8}
$$

This estimate is uniform in $0\le\tau_n\le1/2$, the compact-space dimension and the intrinsic onset $R_n$. It retains the whole zero kernel and every spectator factor. The hard projection has not been commuted through the true total spectral window.

For a general physical child form vector the same local cutoff, without spectral capture, gives

$$
\|\mathbf1_{S_n}\nabla_Xu\|^2
\le C_pq_n[u]+C_p\mathcal R_n n^{7/3}\|u\|^2.
\tag{9}
$$

Indeed the Yukawa multiplier on its support is bounded by $Cb_ns_n\mathcal R_n=O(\mathcal R_n n^{7/3})$. The physical inverse-square cutoff cost $(s_n\delta_n)^{-2}$ is smaller. Nonnegativity of the complementary physical form pays scalar IMS. Equation (9) is the estimate used for the actual high-energy source remainder.

## Signed current and Ward flux

Retain $B_\alpha=i[Q_\alpha,r^2/2]$, $B_\alpha^2=r^2/2$, and the genuine localized Ward form $R_{\chi,\alpha}=(i/2)\{[H,\chi],B_\alpha\}$. Its previously derived Lipschitz formula is

$$
R_{\chi,\alpha}[u,v]
=\frac i2\int\left[
(\nabla u)^*\!\cdot\nabla\chi\,B_\alpha v
-u^*B_\alpha\nabla\chi\!\cdot\nabla v
\right].
\tag{10}
$$

It requires only the first derivative of the scalar observation. On $S_n$, (6) and $r\le s_n\mathcal R_n$ give $|\nabla_X\chi_n^\omega|\|B_\alpha\|\le C_{p,\omega}\sqrt n\mathcal R_n$. Therefore the full signed curvature and annular form obey

$$
\boxed{
\begin{aligned}
|\langle u\Gamma,\chi_n^\omega M_{n,\alpha}u\rangle|
&\le Cn^{5/3}\mathcal R_n^2\|\mathbf1_{S_n}u\|^2,\\
|R_{\chi_n^\omega,\alpha}[u\Gamma,u]|
&\le C_{p,\omega}\left(
n^{5/3}\mathcal R_n^2\|\mathbf1_{S_n}u\|^2
+n^{-2/3}\|\mathbf1_{S_n}\nabla_Xu\|^2\right).
\end{aligned}
}
\tag{11}
$$

The first line uses $M_{n,\alpha}^2=V_{\mathrm{bos}}I$ and $V_{\mathrm{bos}}\le Cr^4$. The second is Young's inequality with the displayed radius factors. Inserting (8) gives a low-window gradient contribution $Cn^{5/3}\mathcal R_ne^{-c_p\Xi_n}$, which is dominated by the squared-radius term in (11). Thus the growing radius has not hidden a larger derivative loss.

Retain the original forced multiplet equation and its complete source:

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\quad\|e_\alpha\|\le r_N,\quad
q^2\in[a/(2N),b/(2N)].
\tag{12}
$$

For $\Lambda_N=2b/N$, the actual high total-energy part satisfies

$$
\|\eta_{\mathrm{hi}}\|\le C_b\sqrt N\,r_N,
\qquad \|T_\alpha\eta_{\mathrm{hi}}\|\le2r_N,
\qquad
\sum_{\pi,a}\|Q_aC_a\eta_{\mathrm{hi},\pi}\|^2
\le C_bN^2r_N^2.
\tag{13}
$$

These are the exact first-order separation and hard-energy estimates of the preceding note. They retain the noncommuting soft-projection debit, all physical zero sectors, the inherited connection and discarded-vector feedback. No second-order residual or derivative of $e_\alpha$ is used.

Sum the two observations in (11) over children $n_a\ge m$. Denote the resulting hard curvature and Ward forms by $\mathcal M_\omega$ and $\mathcal R_\omega$, with their original pattern weights. Apply (8) to the low part and (9), (13) to the high part. The quadratic inequality for their sum retains both mixed energy orientations. Since $\mathcal R_n$ is increasing, rank conservation gives the source bound $CN^{5/3}\mathcal R_N^2\|\eta_{\mathrm{hi}}\|^2$ before division by $q$. The extra gradient-energy term is smaller. On the low part, the eventual decrease of $n^{2/3}\mathcal R_n^2e^{-c_p\Xi_n}$ gives

$$
\boxed{
\begin{aligned}
\frac1q\Bigl(&|\operatorname{Re}\langle\eta\Gamma_\alpha,\mathcal M_\omega\eta\rangle|
+|\operatorname{Re}\mathcal R_\omega[\eta\Gamma_\alpha,\eta]|\Bigr)\\
&\le C_{a,b,p,\omega}\left[
N^{3/2}m^{2/3}\mathcal R_m^2e^{-c_p\Xi_m}
+N^{19/6}\mathcal R_N^2r_N^2\right].
\end{aligned}
}
\tag{14}
$$

The estimate applies both to $\omega_n=1$ and to the explicit cap-complement observation following (4). The cap derivative appears in (11), but no cap-boundary distance enters (8). This is a bound on the actual unmodified coefficient, not on a newly localized source.

The authorized original floor with $C_*(N)\ge N$ supplies $r_N=O_b(N^{-13/4})$. Consequently

$$
N^{19/6}\mathcal R_N^2r_N^2
=O_b(N^{-10/3}\log^2N)=o(1).
\tag{15}
$$

Any $m$ with $\Xi_m/\log N\to\infty$ pays the first term of (14). An explicit simple choice is

$$
\boxed{
p=\frac18,\qquad
m=\left\lceil(\log N)^{8/15}\right\rceil,
\qquad
\Xi_m\asymp
\log N\,\log\log N\sqrt{\log\log\log N}.
}
\tag{16}
$$

All statements in (16) are asymptotic. A sharper logarithmic threshold is possible, but is unnecessary for the current restriction. No endpoint assertion at $p=1/16$ is made.

## Current geometry throughout the growing ball

For $\omega_n=1$, the scalar split is exact:

$$
\begin{aligned}
C_na_{+,n}M_nC_n
={}&C_n(1-a_-)a_{+,n}M_nC_n\\
&+C_na_-a_{+,n}b(f_{\theta_n}/\eta_n)M_nC_n\\
&+C_na_-a_{+,n}\bigl(1-b(f_{\theta_n}/\eta_n)\bigr)M_nC_n.
\end{aligned}
\tag{17}
$$

The first term is supported in $|y|\le1/3$. This lies inside the preceding physical inner barrier: for $n\ge2$, $(\rho_n/s_n)^3=(9-2/(n^2-1))^2/(512\sqrt2)>1/27$. The inner-current proof applies directly to this bounded scalar observation, and the rank choice (16) exceeds its sufficient scale $\sqrt{\log N}$. The second term is paid by (14). Scalar multipliers commute with the curvature multiplier, so (17) has no omitted spatial cross terms.

The last term is supported where $f_{\theta_n}>\eta_n$, throughout the radius-only domain. The exact retained-block conclusion of the input theorem gives an actual compression $P$ of rank $k$ with

$$
\begin{gathered}
\frac{k}{n}>a_{\theta_n}:=\frac{1+\sqrt{1-2\theta_n}}2,\\
n-k<\left(\frac{27}{2(16p-1)}+o(1)\right)
\frac{n(1+\log(\mathcal R_n/2))}{\log n},\\
\inf_{\substack{A=PAP\ne0\\A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\mathrm{HS}}^2}{\|A\|_{\mathrm{HS}}^2}
>\frac{a_{\theta_n}^2\mathcal R_n^2}{64}n^{-4p-1},
\qquad Y_i=\sqrt n\,y_i.
\end{gathered}
\tag{18}
$$

For (16), the lost rank is $O(n\log\log n/\log n)$ and the displayed gap is at least a constant times $n^{-3/2}\log^2n$ for large $n$. The scaled original inertia $n\Lambda_y$ has more than $a_{\theta_n}^2n^2-1$ directions above the threshold in (18). Every zero commutant direction is retained in the infimum. This is a geometric description of where the remaining signed current is evaluated, not a factorization of its vector or deletion of its smaller spectators.

For clarity, combine (17) with the already paid whole-zero and soft legs by taking $\tau_a=N^{-3}$, retaining the previously specified all-rank soft-primitive floor. That further floor enlargement only improves (15). The leading stopped current of the original massive point multiplet can then be written

$$
\operatorname{Re}\langle\eta\Gamma_\alpha,
\mathcal M_{\mathrm{rem},\alpha}\eta\rangle
=\frac q3+o(q),
\tag{19}
$$

where $\mathcal M_{\mathrm{rem},\alpha}$ retains the complete hard current for $n_a<m$, and for $n_a\ge m$ retains exactly

$$
C_a\left[
(1-a_{+,n_a})
+a_-a_{+,n_a}\bigl(1-b(f_{\theta_{n_a}}/\eta_{n_a})\bigr)
\right]M_{a,\alpha}C_a.
\tag{20}
$$

The first weight in (20) is supported at $r_{n_a}\ge s_{n_a}\log(en_a)$. The second has the almost-full block geometry (18), with no matrix cap. All quantities in (19)--(20) are pairings on the original coefficient; neither its norm nor its support has been replaced by a model state.

## Remaining interface and provenance

Equation (19) reduces the remaining current region to smaller child ranks, almost-full interacting blocks inside the growing radius, and radius escape beyond that window. It removes the separate cap exception from this classification and bounds its actual tube-supported signed current and Ward flux. High-cap stiff configurations are still present. No current bound on them, no global spatial tightness and no strict physical capacity estimate are asserted.

The unit entry was reread in full, with the current status and route direction consulted. The Markdown style skill remains applied. The new radius-only block theorem is an explicit batch-98 input. The preceding right-intertwining, compact-response, annular-form and complete-source interfaces are used at their proved scope. The route lead derived the growing-radius gradient and source bookkeeping, the cap-complement observation and the full remaining-current partition. One focused helper established that the extra cap observation needs no new gap margin or source and checked the growing-radius powers. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The new mathematical conclusions await independent review.
