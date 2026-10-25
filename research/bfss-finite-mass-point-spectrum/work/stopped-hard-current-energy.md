# Hard child energy and radial current

Batch-97 update: the [outer-current theorem](stopped-outer-current-source.md) transfers the actual block-tube gap to the compact soft space and the noncommuting hard complement, including local physical gradients. It pays an outer signed current and its annular Ward flux for child ranks above a multiple of $(\log N)^{2/3}$ with the complete source. In the displayed radius/cap window, the remaining current has almost-full-block geometry; the stiff, cap-complement, larger-radius and smaller-rank terms remain.

## Result

The remaining hard child complement has an onset-independent weighted-core bound on the actual forced canonical coefficient. It follows from a global physical form inequality, rather than division by the intrinsic exterior radius or a child spectral lower endpoint. For children of rank at least $m$, the bound is $CNm^{-8/3}$ plus their actual energy term.

There is also a stronger current conclusion in an explicit inner region. The entire compact soft space from [the preceding batch](stopped-soft-current-cancellation.md), including its whole-zero endpoint, obeys the physical exponential inner radial barrier uniformly in its cluster width. Consequently its noncommuting hard complement preserves that barrier on a genuine total low-energy window. On the actual original point coefficient, the hard current inside a fixed sufficiently small multiple of $n^{5/6}$ is $o(N^{-1/2})$ for ranks $n\ge m\gg\sqrt{\log N}$. The complete original source contributes an explicit polynomial debit which the already authorized floor pays.

Exact energy-allocation identities identify the hard charge current with its actual child energy up to the source and the selected soft width. A bounded spectral and spatial dilation test then exposes the remaining annular flux. None of these statements bounds the hard curvature current outside the displayed inner radius, or the probability in the full intrinsic core of radius $R_n$. That outer hard current remains unresolved.

This is a batch-96 derivation, pending independent review. It retains every physical child sector, every free center, all soft/hard cross terms in the previously established decomposition, and the complete original canonical source. The finite-mass point-spectrum question remains open.

## Physical radial form without an inverse energy

For a physical child of rank $n\ge2$, use the canonical Hamiltonian $H_n=-\Delta/2+V_{\mathrm{bos}}+F$, with $V_{\mathrm{bos}}\ge0$. Define

$$
\begin{gathered}
D_n=9(n^2-1),\qquad
\mathfrak a_n=\frac{(D_n-2)^2}{8},\qquad
b_n=4\sqrt{2n(n^2-1)},\\
\rho_n=\left(\frac{\mathfrak a_n}{16b_n}\right)^{1/3},\qquad
g_n=\frac{\mathfrak a_n}{8\rho_n^2}.
\end{gathered}
\tag{1}
$$

The [physical Yukawa estimate](core-separation.md#improved-fermion-bound-and-radial-barrier) and the Hilbert-valued Hardy inequality give $q_n[u]\ge\int(\mathfrak a_nr^{-2}-b_nr)|u|^2$ on compact tests. In particular, for $u$ supported in $r\le2\rho_n$,

$$
q_n[u]\ge\frac{\mathfrak a_n}{2}\|r^{-1}u\|^2
\ge g_n\|u\|^2,
\qquad
\rho_n\asymp n^{5/6},\quad g_n\asymp n^{7/3}.
\tag{2}
$$

Indeed $b_n(2\rho_n)^3=\mathfrak a_n/2$. This is an actual physical Dirichlet lower bound, with the full fermion fiber and Gauss constraint retained.

Choose a sine/cosine scalar partition $\chi_n^2+\vartheta_n^2=1$, with $\chi_n=1$ on $r\le\rho_n$, $\chi_n=0$ on $r\ge2\rho_n$, and $|\nabla\chi_n|^2+|\nabla\vartheta_n|^2\le\pi^2/(4\rho_n^2)$. Nonnegativity of the complementary physical form and scalar IMS give

$$
q_n[\chi_nu]\le q_n[u]
+\frac{\pi^2}{8\rho_n^2}\|u\|^2.
\tag{3}
$$

Apply (2) to $\chi_nu$, and use $r^{-1}\le\rho_n^{-1}$ on the support of $\vartheta_n$. This proves the global form inequality

$$
\boxed{
\|r^{-1}u\|^2
\le\frac{2}{\mathfrak a_n}q_n[u]
+\left(1+\frac{\pi^2}{4\mathfrak a_n}\right)
\rho_n^{-2}\|u\|^2
\le Cn^{-4}q_n[u]+Cn^{-5/3}\|u\|^2.
}
\tag{4}
$$

It holds for every vector in the physical form domain, including the whole zero kernel. Compact-core approximation, the bounded scalar multiplication rule and form closure justify the passage from compact tests. The norm term is essential; (4) is not a ground-complement Hardy inequality or an inverse of $H_n$.

## Actual hard energy

Retain the intrinsic compact spaces of the preceding batch. Thus $P_a=P_{n_a,\tau_a}$, $0\le\tau_a\le1/2$, and let $C_a=1-P_a$. To avoid a collision of notation, the compact Birman--Schwinger operator is still denoted $K_n$, while $C_a$ is always the ordinary hard projection. The already proved bounds are

$$
d_a:=\|Q_aP_a\|\le C\sqrt{\tau_a}/R_{n_a},\qquad
h_a:=\|H_aP_a\|\le C\tau_a/R_{n_a}^2,
\qquad
\|[Q_a,C_a]\|\le2d_a.
\tag{5}
$$

All projections are even, and distinct child charges have their ordinary graded embeddings. For one selected physical charge, retain the actual equation

$$
T\eta=q\eta\Gamma+e,\qquad
T^2=H_c+\sum_aH_a,\qquad
\|\eta\|\le1,\quad \|e\|\le r_N,
\quad q^2\in[a/(2N),b/(2N)].
\tag{6}
$$

The column norm is normalized Hilbert--Schmidt norm. All pattern sums below include the actual continuous frame-label measures. Define

$$
\mathcal B[\eta]=\sum_\pi\|\eta_\pi\|^2
\sum_{a\in\pi}\frac{\tau_a}{R_{n_a}^2},\qquad
\mathcal E_I[\eta]=\sum_\pi\sum_{a\in I(\pi)}
\|Q_aC_a\eta_\pi\|^2.
\tag{7}
$$

Here $I$ can be any predetermined set of children, for example those with $n_a\ge m$. The direct-sum triangle inequality and (5) show

$$
\boxed{
\sqrt{\mathcal E_I[\eta]}
\le\|T\eta\|+C\sqrt{\mathcal B[\eta]}
\le q\|\eta\|+r_N+C\sqrt{\mathcal B[\eta]}.
}
\tag{8}
$$

This sharper version of the previous energy budget keeps the square root before estimating it. No scalar energy projection of a child is inferred from the parent mass shell.

There is an exact current allocation despite noncommutation of $P_a$ with $H_a$. Set $A_I=\sum_{a\in I}C_aQ_aC_a$ and $c_a=[Q_a,C_a]$. Boundedness of $Q_aP_a$ makes each compressed charge a self-adjoint bounded perturbation of $Q_a$ on its charge domain. Graded locality gives $A_I^2=\sum_{a\in I}(C_aQ_aC_a)^2$ as a form, hence $\|A_I\eta\|\le\sqrt{\mathcal E_I}$. On the physical product core and then by charge-graph closure,

$$
\begin{aligned}
q\operatorname{Re}\langle\eta\Gamma,A_I\eta\rangle
&=\mathcal E_I
+\sum_{\pi,a\in I(\pi)}
\operatorname{Re}\langle\eta_\pi,c_aQ_aC_a\eta_\pi\rangle
-\operatorname{Re}\langle e,A_I\eta\rangle,\\
\left|q\operatorname{Re}\langle\eta\Gamma,A_I\eta\rangle
-\mathcal E_I\right|
&\le\left(r_N+C\sqrt{\mathcal B[\eta]}\right)
\sqrt{\mathcal E_I}.
\end{aligned}
\tag{9}
$$

The mixed term follows from $C_aQ_a=Q_aC_a-c_a$ and $c_a^*=-c_a$. Its sum uses Cauchy--Schwarz over the actual child energies and $\sum\|c_a\eta\|^2\le C\mathcal B$. There is no number-of-children factor in the source term.

For comparison, arbitrary real bounded joint spectral multipliers $f_a$ of the commuting component energies, with $|f_a|\le1$, give an even simpler identity. Let $A_f=\sum_af_aQ_a$. Then

$$
\begin{gathered}
A_f^2=\sum_af_a^2H_a\le H_{\mathrm{tot}},\qquad
\{T,A_f\}=2\sum_af_aH_a,\\
q\operatorname{Re}\langle\eta\Gamma,A_f\eta\rangle
=\sum_a\langle\eta,f_aH_a\eta\rangle
-\operatorname{Re}\langle e,A_f\eta\rangle,\\
|\langle e,A_f\eta\rangle|
\le r_N(q\|\eta\|+r_N).
\end{gathered}
\tag{10}
$$

Thus rank and energy selections can retain the actual energy sharing without an extra counting loss. Equations (9) and (10) allocate the charge current. Identifying it with three times the curvature current still requires its dilation term.

## Weighted core without the intrinsic onset loss

Let $B_{R_n}=\zeta_n\langle r_n\rangle^{-1}$ be the actual compact-core observation from the compact-resolvent construction. It satisfies $|B_{R_n}|\le r_n^{-1}$, independently of the support radius. Apply (4) to $C_a\eta_\pi$. For $I=\{a:n_a\ge m\}$, rank conservation gives

$$
\boxed{
\begin{aligned}
\sum_{\pi,a\in I(\pi)}\|B_{R_{n_a}}C_a\eta_\pi\|^2
&\le C\sum_{\pi,a\in I(\pi)}
\left(n_a^{-5/3}\|C_a\eta_\pi\|^2
+n_a^{-4}\|Q_aC_a\eta_\pi\|^2\right)\\
&\le CNm^{-8/3}\|\eta\|^2+Cm^{-4}\mathcal E_I[\eta].
\end{aligned}
}
\tag{11}
$$

This is an actual forced-coefficient estimate. It needs neither a child positive spectral lower endpoint nor an upper rank estimate for $R_n$. If $r_N=o(q)$, $\mathcal B=o(q^2)$ and $m\gg N^{3/4}$, its right side is $o(N^{-1})$.

Equation (11) removes the previous $R_n^2/N$ debit for this weighted observation. It does not remove it for an unweighted observation of the entire ball of radius $CR_n$: multiplication back by a radius costs $R_n$. Nor does a small inverse-radius observation bound the curvature multiplier, which grows quadratically in position.

## Exponential barrier for the whole compact soft space

A local right-intertwining argument extends the physical radial barrier to the nonreducing compact space. Suppose $\mathcal U$ maps a Hilbert parameter space boundedly into the physical Hamiltonian graph and satisfies

$$
H_n\mathcal U=V\mathcal U\mu,\qquad
\|V\|\,\|\mu\|\le g_n/2,
\tag{12}
$$

where $V$ is a bounded scalar multiplier. Let a Lipschitz cutoff $\chi$ be one on $B_L$, zero outside $B_{L+\delta}\subset B_{2\rho_n}$, and have derivative at most $\delta^{-1}$. For a parameter vector $f$, exact scalar IMS gives $q_n[\chi\mathcal Uf]=\operatorname{Re}\langle\chi\mathcal Uf,V\chi\mathcal U\mu f\rangle+\|\nabla\chi\mathcal Uf\|^2/2$. Take a sequence of unit parameter vectors approaching the norm of $\chi\mathcal U$, and use (2). This proves

$$
\|\mathbf1_{B_L}\mathcal U\|^2
\le\|\chi\mathcal U\|^2
\le\frac1{g_n\delta^2}
\|\mathbf1_{B_{L+\delta}}\mathcal U\|^2.
\tag{13}
$$

The maximizing parameter vector is the reason that no dimension or trace factor appears. Commutation of the localized Gram matrix with $\mu$ is not assumed.

Choose $\delta=2/\sqrt{g_n}$ and iterate from $\rho_n$ toward $2\rho_n$. The number of full shells is

$$
J_n=\left\lfloor\frac{\rho_n\sqrt{g_n}}2\right\rfloor
=\left\lfloor\frac{9(n^2-1)-2}{16}\right\rfloor,
\qquad
\|\mathbf1_{B_{\rho_n}}\mathcal U\|^2
\le4^{-J_n}\|\mathcal U\|^2.
\tag{14}
$$

Now use the actual compact source operators of the preceding batch, with $\beta=81/32+\pi^2/8$, and set $\mathcal U=U_nE_{n,\tau}$ on its parameter subspace. The compact spectrum in this subspace lies in $[1-\tau,1]\subset[1/2,1]$. Therefore

$$
\begin{gathered}
\mu=(K_n^{-1}-1)E_{n,\tau},\qquad
0\le\mu\le\frac{\tau}{1-\tau}\le1,\\
H_n\mathcal U=V_n\mathcal U\mu,\qquad
\|V_n\|\le\beta,\qquad
\|\mathcal U\|\le CR_n,\qquad
\|\mathcal Uf\|\ge\frac{R_n}{2\sqrt\beta}\|f\|.
\end{gathered}
\tag{15}
$$

The Hamiltonian identity follows exactly from $H_nU_n=V_n^{1/2}(1-K_n)$ and $V_nU_n=V_n^{1/2}K_n$. The two norm bounds are the published compact-response moment and its lower core norm. Since $g_n\asymp n^{7/3}$, (12) applies for all sufficiently large $n$, uniformly for $0\le\tau\le1/2$ and every certified $R_n\ge1$. Inverting $\mathcal U$ only on its finite-dimensional range in (14) proves

$$
\boxed{
\|\mathbf1_{\{r_n\le\rho_n\}}P_{n,\tau}\|^2
\le C\exp(-\kappa n^2),\qquad 0\le\tau\le1/2.
}
\tag{16}
$$

The constants are independent of the cluster dimension, intrinsic onset and cluster width. The endpoint $\tau=0$ includes the entire zero kernel. This is a new local statement about the selected compact space, not a repetition of its soft-current cancellation.

The same argument with $\mathcal U$ the inclusion of $\operatorname{Ran}\mathbf1_{[0,E]}(H_n)$, $V=I$ and $\mu$ the restricted Hamiltonian gives its ordinary low-window barrier when $E\le g_n/2$. On a canonical product low window $\Pi_{\Lambda}=\mathbf1_{[0,\Lambda]}(H_{\mathrm{tot}})$, nonnegative commuting component energies imply $\Pi_{\Lambda}\le\mathbf1_{[0,\Lambda]}(H_n)$. Thus (16) and the triangle inequality prove

$$
\boxed{
\|\mathbf1_{\{r_n\le\rho_n\}}C_n\Pi_{\Lambda}\|^2
\le C\exp(-\kappa n^2)
\quad\text{if }\Lambda\le g_n/2.
}
\tag{17}
$$

This explicitly handles the noncommuting hard projection. No selected vector is replaced by a free product state.

## Inner hard current on the original mass window

Choose a real smooth $0\le\theta_n\le1$ equal to one on $r_n\le\rho_n/2$ and zero on $r_n\ge\rho_n$. The [physical polynomial identity](physical-virial-domain.md) gives $M_{n,\alpha}^2=V_{\mathrm{bos}}I$ and $V_{\mathrm{bos}}\le Cr_n^4$, with a rank-independent constant. Hence $\|\theta_nM_{n,\alpha}\theta_n\|\le C\rho_n^2\le Cn^{5/3}$.

Take $\Lambda_N=2b/N$ and write $\eta=\eta_{\mathrm{lo}}+\eta_{\mathrm{hi}}$ using the actual total projection $\Pi_{\Lambda_N}$. The charge equation, not a new source estimate, yields

$$
\|\eta_{\mathrm{hi}}\|
\le\frac{r_N}{\sqrt{\Lambda_N}-q}
\le C_b\sqrt N\,r_N.
\tag{18}
$$

Indeed $T$ and right multiplication by $\Gamma$ commute, and on this high spectral sector the absolute difference of their eigenvalues is at least $\sqrt{\Lambda_N}-q$. For $m$ larger than a fixed $b$-dependent constant, (17) applies to every child $n\ge m$.

Define the actual inner hard curvature form

$$
\mathcal M_{\mathrm{in},I}
=\sum_{a:n_a\ge m}
C_a\theta_{n_a}M_{a,\alpha}\theta_{n_a}C_a.
\tag{19}
$$

Right multiplication by $\Gamma$ preserves each pointwise column norm. Apply the pointwise curvature bound, retain both spectral cross terms through $(x+y)^2\le2x^2+2y^2$, and use (17)--(18). Rank conservation gives $\sum_an_a^{5/3}\le N^{5/3}$ and $\sum_{n_a\ge m}n_a^{5/3}e^{-\kappa n_a^2}\le CNm^{2/3}e^{-\kappa m^2}$. Consequently

$$
\boxed{
\frac1q\left|\operatorname{Re}
\langle\eta\Gamma,\mathcal M_{\mathrm{in},I}\eta\rangle\right|
\le C_{a,b}\left(
N^{3/2}m^{2/3}e^{-\kappa m^2}
+N^{19/6}r_N^2\right).
}
\tag{20}
$$

The established original floor can be chosen with $C_*(N)\ge N$, as it already is in the preceding all-rank soft cancellation. Its complete canonical source is

$$
\begin{gathered}
\mathfrak R_N=C_*(N)N^{227/14},\qquad
r_N\le C_b\left(C_*^{-7/4}N^{-3/2}
+C_*^{-1}N^{-32/7}\right),\\
C_*\ge N\quad\Longrightarrow\quad
r_N=O_b(N^{-13/4}),\qquad
N^{19/6}r_N^2=O_b(N^{-10/3}).
\end{gathered}
\tag{21}
$$

Thus (20) is $o(1)$ whenever $m\gg\sqrt{\log N}$. A sufficiently large fixed multiple of $\sqrt{\log N}$ also works. No new intrinsic onset constant enters this source debit.

The spatial split is exact because scalar cutoffs commute with the curvature multiplier. With $\widehat\theta_n=(1-\theta_n^2)^{1/2}$,

$$
C_nM_nC_n
=C_n\theta_nM_n\theta_nC_n
+C_n\widehat\theta_nM_n\widehat\theta_nC_n.
\tag{22}
$$

There are no omitted spatial cross terms in (22). Combined with the preceding soft-leg decomposition, (20) moves the actual leading stopped current into the smaller-rank hard terms and the outer hard terms. For example, one may take $\tau_a=N^{-3}$ for every child: since $R_n\ge1$, $\mathcal B\le N^{-2}$, and the preceding soft-current estimate is $o(q)$ after its already specified source payment. Equation (20) is uniform for that choice. It does not prove that the remaining smaller-rank or outer current is small.

## Bounded dilation test and the annular term

There is a useful current identity which keeps the physical energy window in its primitive. Fix one child and let $F=f(H_n)$, with real $0\le f\le1$ supported in $[0,\Lambda]$. Let $\chi=\chi(r/L)$ be a real radial cutoff supported in $r\le CL$, and retain $B=i[Q,r^2/2]$, $B^2=r^2/2$. Put

$$
Y=F\chi BF,\qquad J=CYC,\qquad
R_\chi=\frac i2\{[H,\chi],B\},\qquad
D_J=\{Q,J\}.
\tag{23}
$$

Since $QF$ is bounded by $\sqrt\Lambda$, $Y$ has norm at most $CL$, and $[Q,C]$ is bounded by $2d$, both $QJ$ and its adjoint are bounded. Thus $J$ preserves the charge domain and

$$
\boxed{
\|D_J\|\le CL(\sqrt\Lambda+d),\qquad
\|i([H,C]YC+CY[H,C])\|\le ChL.
}
\tag{24}
$$

The localized version of $3M=Q-i[H,B]$ is obtained by symmetrizing with $\chi$. On the physical core it reads

$$
\boxed{
\begin{aligned}
3CF\chi MFC
={}&\tfrac12CF\{\chi,Q\}FC-i[H,J]
+CFR_\chi FC\\
&+i\bigl([H,C]YC+CY[H,C]\bigr).
\end{aligned}
}
\tag{25}
$$

The last line is the explicit noncommuting hard-projection correction. The sign follows by expanding $[H,CYC]$. The identity extends as a charge-graph form after the spectral sandwiches. On a compact radial annulus, the ordinary kinetic form is controlled by the local physical form and the bounded Yukawa multiplier, so the displayed first-order $R_\chi$ also has the indicated graph-form interpretation. No assertion that $HY$ is bounded is used.

For a product sum of such odd $J_a$, all cross-child and center anticommutators vanish. Therefore $\{T,\sum_aJ_a\}=\sum_aD_{J_a}$ and $[H_{\mathrm{tot}},\sum_aJ_a]=[T,\sum_aD_{J_a}]$ as charge-graph forms. The actual source test of the preceding batch gives

$$
\left|\operatorname{Re}
\left\langle\eta\Gamma,i[H_{\mathrm{tot}},\sum_aJ_a]\eta\right\rangle\right|
\le Cr_N\|\eta\|
\max_\pi\sum_{a\in\pi}L_a(\sqrt{\Lambda_a}+d_a).
\tag{26}
$$

The bounded rank-dependent radii and child energy filters may be chosen before the external floor, so the finite coefficient in (26) can be paid by further enlargement of the same original floor. This statement does not apply to an unbounded center-dependent radius without a further weighted source estimate. Equation (26) uses the complete $e$, with no derivative of that source.

The annular term $CFR_\chi FC$ and the original signed outer term $CF(1-\chi)MFC$ remain. The spectral energy selection alone does not make their norms small, and the mixed energy pieces between $F$ and $1-F$ must also be retained when returning to the full current. Thus (25) is an explicit remaining current interface, not a replacement of the physical hard current by the positive charge allocation in (9).

## Remaining step

The previously uncontrolled near-unit compact gap is no longer needed for the weighted observation (11), and the natural inner hard current is quantitatively negligible by (20). An actual mass-window exclusion would still need to control the smaller-rank hard current with its growing-rank calibration, or the outer hard current and annular flux in (22) and (25). The present estimates supply neither a norm-capture theorem for the original forest nor a uniform estimate for those outer signed terms. The physical coefficient and its complete source have remained unchanged throughout.

## Provenance

The unit entry was reread in full. The Markdown style skill remains applied. The own-unit physical Hardy/Yukawa coefficient, compact response, all-rank soft cancellation and complete original source are the inputs. The route lead derived the global form bound, the dimension-free right-intertwining barrier, its compact-space application, and the actual hard inner-current estimate. One focused helper derived the energy-allocation and bounded-cutoff identities and checked the new hard-projection correction. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The new mathematical conclusions await independent review.
