# SU(3) weighted child current

Date: 2026-10-12. Status: a polynomial-weight extension of the corrected child current and full neck estimate used in the actual SU(3) first-moment proof. Every fixed finite weight is compatible with the bounded internal time-average correction. The physical sandwich preserves finite position weights even though the internal operator is nonlocal. Restrictions at resonant child energies come from point-channel division. These deductions have not been independently reviewed.

The input is the [coupled escape estimate](su3-coupled-escape.md), the actual all-weight complement and source bound in [continuous source map](su3-continuous-source-map.md), the corrected internal generator in [aggregate weak virial](su3-aggregate-weak-virial.md), and the full Hamiltonian [filtered neck estimate](su3-filtered-neck-current.md). This note records their weight extension.

## Weight and physical sandwich

Let $H_3\psi=E\psi$, $E\in\mathcal I\Subset(0,\infty)$, and suppose that the finite normalized-charge orbit obeys

$$
\mathcal M_a^2=\sum_I\|\rho_3^a\zeta_I\|^2<\infty,
\qquad a\ge0,\qquad \rho_3=\langle X\rangle.
\tag{1}
$$

Use the same physical extraction $L$ on every orbit vector. In a proper tube, write

$$
f_I=L\zeta_I,\quad h_I=LQ_\alpha\zeta_I,\quad
S_\alpha f_I=h_I+F_I,\quad
S_\alpha^2=K=H_2-\tfrac12\Delta_y,\quad r=\langle y\rangle.
\tag{2}
$$

The actual source and localization estimates, including the charge product rule for the weight, give

$$
\sum_I\|r^af_I\|_{D(K^{1/2})}^2+
\sum_I\|r^{a+1}F_I\|^2
\le C_{a,\mathcal I}\mathcal M_a^2.
\tag{3}
$$

The full source includes the conic cutoff term $r^{-1}$ times an enlarged retained coefficient; its bulk term has the stronger weight $a+5/2$.

Set

$$
b=2a+1,\qquad
w=w_{N,b}(r)=\left(\frac{Nr}{N+r}\right)^b,\qquad m=w^{1/2}.
\tag{4}
$$

Uniformly for $N\ge1$, one has $w\le r^{2a+1}$, $w/r\le r^{2a}$, $|\nabla^kw|\le C_{b,k}w/r^k$, and $|\nabla m|^2\le C_bw/r^2$. The weight is increasing in $r$ and $N$ and converges to $r^b$. Constants may depend on the fixed finite exponent $a$.

Fix the first-moment construction

$$
A_{\mathrm{eff}}=\eta(H_2)A_2\eta(H_2)+C_T,\qquad
B_{\mathrm{eff}}=i[H_2,A_{\mathrm{eff}}],
\tag{5}
$$

where $\eta=1$ below the closed-channel cutoff and $T<\infty$ is chosen for fixed accuracy on $\mathcal I$. Both $C_T$ and $B_{\mathrm{eff}}$ are bounded, as are $[Q_{2,\alpha},C_T]$. Every internal operator, internal spectral projection, and internal filter commutes exactly with $r^s$, $w$, and $m$. In particular, conjugating $C_T$ or its bounded charge commutators by any finite outer weight $r^s$ leaves their norm unchanged.

The corresponding physical-radius statement follows from the actual sandwich. Write $L=J^*\tau$, so $L^*=\tau J$ restores the tube cutoff after a nonlocal internal operator acts. On both physical supports, $\rho_3\asymp r$, and, with the exact density included,

$$
\|\rho_3^sL^*r^{-s}\|+\|r^sL\rho_3^{-s}\|\le C_{s,\delta}.
\tag{6}
$$

For every bounded internal operator $C$ and every finite real $s$,

$$
\boxed{
\begin{aligned}
\rho_3^sL^*CL\rho_3^{-s}
&=(\rho_3^sL^*r^{-s})\,C\,(r^sL\rho_3^{-s}),\\
\|\rho_3^sL^*CL\rho_3^{-s}\|&\le C_{s,\delta}\|C\|.
\end{aligned}}
\tag{7}
$$

This applies to the correction, its bounded charge commutators, and bounded filters. The output localization is supplied by $L^*$; a nonlocal internal output is not assumed to retain the input cone. No bound on $\langle B\rangle^sC_T\langle B\rangle^{-s}$ or on unfiltered Schrödinger evolution in weighted $L^2$ is needed.

## Orbit energy and proper bulk

The charge permutes the normalized orbit up to signs, hence $\sum_I\|mh_I\|^2=E\sum_I\|mf_I\|^2$. The exact charge expansion gives

$$
\begin{aligned}
\sum_Iq_K[mf_I]-E\sum_I\|mf_I\|^2
={}&2\operatorname{Re}\sum_I
\left\langle h_I,wF_I+\tfrac12[S_\alpha,w]f_I\right\rangle\\
&+\sum_I\|mF_I+[S_\alpha,m]f_I\|^2.
\end{aligned}
\tag{8}
$$

The source pairing splits into $r^ah_I$ and $r^{a+1}F_I$. The weight-commutator pairing costs $w/r\le r^{2a}$; the squared terms use $w\le r^{2a+2}$ and $|\nabla m|^2\le C_br^{2a-1}$. Therefore

$$
\boxed{\sum_Iq_K[mf_I]
=E\sum_I\|mf_I\|^2+O_{a,\mathcal I}(\mathcal M_a^2)}
\tag{9}
$$

uniformly in $N$, without assuming a uniform bound for the new weighted mass.

For any internal spectral projection $P$, strong commutation gives

$$
S_\alpha(mPf_I)=mPh_I+mPF_I+[S_\alpha,m]Pf_I.
\tag{10}
$$

An established $r^{a+1/2}Pf_I$ norm bound thus controls $q_K[mPf_I]$. For the closed high band, the established $r^{a+1}P_{\mathrm h}f_I$ norm bound, (3), and the weight product rule give

$$
\sum_I\|r^{a+1}P_{\mathrm h}f_I\|_{D(K^{1/2})}^2
\le C_{a,\mathcal I}\mathcal M_a^2.
\tag{11}
$$

Neither statement assumes conic support for a spectrally projected coefficient.

The proper weighted generator is

$$
a_{N,b}^{(21)}=wA_{\mathrm{eff}}+\tfrac12\{w,a_y\}.
\tag{12}
$$

On the original physically supported input, the established generator estimate is

$$
\|A_{\mathrm{eff}}f(\cdot,y)\|
\le C_\eta\delta r\,\|Q_2f(\cdot,y)\|
+C_{\eta,T}\|f(\cdot,y)\|.
\tag{13}
$$

Apply it before any internal spectral projection. Its leading coefficient is independent of $T$. In the mixed current $\operatorname{Re}\sum_j\langle p_{y_j}f,(\partial_jw)A_{\mathrm{eff}}f\rangle$, the leading term costs $C_{b,\eta}\delta$ times the weighted kinetic form. The additive term costs at most $C_{b,\eta,T}\int(w/r)(|\nabla_yf|^2+|f|^2)$ and is paid by (3). Weighting the kinetic form creates only an $O_b(w/r^2)$ scalar error. Consequently,

$$
|\mathfrak m_{N,b}[f]|
\le C_{b,\eta}\delta q_K[mf]+
C_{a,\eta,T}\|r^af\|_{D(K^{1/2})}^2.
\tag{14}
$$

For the outer current, the vector field $wy$ has symmetric derivative at least $wI$ and zeroth-order coefficient $O_b(w/r^2)$, so

$$
\mathfrak v_{N,b}^{(y)}[f]
\ge2q_{T_y}[mf]-C_b\|r^af\|^2.
\tag{15}
$$

Insert the bounded corrected child commutator as in the first-moment proof. The weight commutes with the internal band projections; the point-band $r^{a+1/2}$ norm pays the point--continuous cross terms, while (11) pays the omitted high internal form. Under these band estimates, (9), (14), and (15) give

$$
\sum_I\mathfrak v_{N,b}^{(21)}[f_I]
\ge\big((2-C_{b,\eta}\delta)E-\varepsilon-\nu\big)
\sum_I\|mf_I\|^2-C_{a,\mathcal I,\delta,\nu}\mathcal M_a^2.
\tag{16}
$$

Choose the cone width after fixing the finite exponent $a$. It need not work uniformly for all polynomial orders.

## Full neck estimate

The actual annular control numbers can be chosen with

$$
\sum_RR^{2a}n_R^2\le C_{a,\mathcal I}\mathcal M_a^2.
\tag{17}
$$

The bulk charge defect $R^{-5/2}n_R$ paired with generator growth $R^{b+1}n_R$ gives $R^{b-3/2}n_R^2=R^{2a-1/2}n_R^2$. The complete unfiltered Hamiltonian neck estimate, including the inhomogeneous inner complement and scalar $H^1$ matching, is

$$
|\mathfrak T_{\mathrm{neck},R}^{H}|
\le CR^{b-1}n_R^2=CR^{2a}n_R^2.
\tag{18}
$$

Both are summable by (17). The common scalar IMS term is smaller, $O(R^{b-2}n_R^2)$. Equation (18) is the full Hamiltonian estimate; the sharper charge-only cancellation is insufficient here.

Put $q=1-\eta(H_2)^2$ and $D=\eta(H_2)A_2\eta(H_2)-A_2$. The original-support high-filter estimate is

$$
\|D\theta u_R\|\le CR\|Q_2q\theta u_R\|+C\|u_R\|.
\tag{19}
$$

With $w_R=w_{N,b}(R)$ and $H_R=\|Q_2q\theta u_R\|$, let $d_R$ denote only the original annular retained graph norm. Unlike the control sequence $n_R$ in (17), it is not enlarged by weighted source norms. The exact full Hamiltonian product current and $[K,\theta]u_R=O(R^{-1/2}d_R)$ give, by Young's inequality,

$$
\boxed{
|\mathfrak N(wD,\theta;u_R)|
\le\mu w_Rd_R^2+C_\mu w_RR H_R^2
+C_\mu\frac{w_R}{R}\|u_R\|^2
}
\tag{20}
$$

for every $\mu>0$. Since $w_RR\le R^{2a+2}$ and $w_R/R\le R^{2a}$, (11) and (17) pay the last two terms. The filter-cutoff commutators satisfy $\|[q,\theta]\|+\|Q_2[q,\theta]\|\le C_\delta R^{-1}$; their squared high-graph contribution is again bounded by $C_\delta R^{2a}\|u_R\|^2$. Internal filters commute exactly with outer annular localization.

A bounded internal correction $C_T$ obeys (20) with $H_R=0$. Move the outer weight to the localized $[K,\theta]u_R$ factor, using internal commutation with that weight. No internally weighted norm of $C_T\theta u_R$ is needed. The first term is an arbitrarily small multiple of the weighted retained graph: physical bounded-weight localization, actual extraction, and complementary reconstruction bound $\sum_Rw_Rd_R^2$ by $C_{a,\mathcal I,\delta}$ times the assembled weighted mass plus $C_{a,\mathcal I,\delta}\mathcal M_a^2$. It is therefore absorbable after the cone is fixed.

On a narrow proper/scalar neck, the proper and Cartan radii obey $\rho_C/r=1+O(\delta^2)$. The logarithmic derivative of $w$ therefore gives

$$
|w_{N,b}(\rho_C)-w_{N,b}(r)|
\le C_b\delta^2w_{N,b}(r).
\tag{21}
$$

A conic cutoff derivative costs $O((\delta R)^{-1})$, producing a $C_b\delta$ multiple of the common weighted scalar graph plus the established summable matching errors. Choose $\delta$ small after fixing $a$. The bounded correction needs no scalar-channel match because its entire partition term is already covered by (20).

## Domain and finite-order boundary

For fixed $N$, $w\le N^b$ and the generator has at most linear outer-radius growth. Start on the physical smooth core with a compact outer cutoff. Remove that cutoff at fixed $N$; the error is at most $C_{N,a,\eta,T}$ times unweighted graph tails, which tend to zero. Only then use the estimates uniform in $N$ and monotone convergence. This requires neither the final unbounded generator domain for the eigenstate nor preservation of conic support by internal spectral projections. Equation (7) accounts for physical output localization.

The point-child boundary source requires no stronger internal moment at higher orders. Its established estimate is

$$
\|P_{\mathrm b}[S_\alpha,\theta](\cdot,y)\|
\le Cr^{-5/2}\|\beta^{3/2}P_{\mathrm b}\|,
\qquad \beta=\langle B\rangle.
\tag{22}
$$

Multiplication by $r^{a+5/2}$ leaves $r^a$ on the unprojected input. Thus the same internal $3/2$ moment suffices at every finite $a$; resonant free-center division may separately restrict the resulting point-band output moment.

Given the band estimates required at the next order, the current gains norm weight $a+1/2$ from input norm weight $a$. No finite-order obstruction arises from the corrected continuous-child current, its nonlocal filters, or the full neck estimate. The resulting unrestricted moment and nonthreshold Schwartz conclusions are assembled in [all-label polynomial decay](su3-all-label-polynomial-decay.md).
