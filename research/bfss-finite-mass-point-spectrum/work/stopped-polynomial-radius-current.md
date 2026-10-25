# Hard current on a polynomial radius window

Batch-100 update: the [family current theorem](stopped-fiber-family-current.md) removes the fixed neighborhood of the entire rotated good irreducible four-unitary family from the actual large-child current. Its threshold is $\lceil(\log N)^{3/4}\rceil$, and the original source floor gives relative debit $O(N^{-10/3})$. Every prior scalar curvature weight is retained through multiplication by $1-\chi_n$; the localized Ward estimate does not assume an unpaid derivative bound for a steep product.

## Result

The actual hard-child tube current and its Ward flux can be paid beyond the logarithmic radius of the preceding theorem. One explicit choice reaches physical radius $s_n\sqrt n\asymp n^{4/3}$ for child ranks $n\ge\lceil(\log N)^{3/2}\rceil$, using the original complete source bound. In this larger window, the remaining outer current has an actual compressed block whose rank fraction has asymptotic lower bound $(1+2/\sqrt{31})/2\approx0.680$.

A second choice reaches physical radius $s_nn\asymp n^{11/6}$. Its strict majority has asymptotic lower fraction $(1+1/\sqrt{109})/2\approx0.548$. The displayed sufficient calibration uses child ranks $n\ge\lceil(\log N)^{33}\rceil$ and a larger external forest floor. The cutoff derivative and every original source term are included in both estimates. Neither choice proves an upper position moment or suppresses the remaining interacting block and exterior current. The finite-mass point-spectrum question remains unresolved. These batch-99 conclusions await independent review.

## Native input

Use the actual canonical child Hamiltonian, compact soft projection and native scaling of the [cap-free current theorem](stopped-cap-current-source.md):

$$
\begin{gathered}
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad
s_n=\sqrt{d_n}\,n^{-1/6},\qquad y=X/s_n,\\
\alpha_n=\frac{2}{d_nn^{1/3}},\qquad
\mathscr L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n^{\mathrm{bos}}+2\Phi_n,
\quad\|\Phi_n(y)\|\le4\sqrt2|y|,\\
P_n=P_{n,\tau_n},\qquad C_n=1-P_n,
\qquad0\le\tau_n\le\frac12.
\end{gathered}
\tag{1}
$$

The intrinsic compact-response onset is still $R_n\ge1$ and is unrelated to the native observation radius below. Use either of the following parameter pairs:

$$
\begin{gathered}
(a,p)\in\left\{\left(\frac12,2\right),
\left(1,\frac{111}{32}\right)\right\},\qquad
\mathcal R_n=2n^a,\qquad\eta_n=n^{a-p},\\
\mathfrak k_n=(8p-\tfrac12)\log n-\log(256C_{\mathrm{flag}}),\qquad
\kappa_n=\frac{27}{2}(1+a\log n),\\
\theta_n=\frac{\kappa_nd_n+(n-1)\log2}{n^2\mathfrak k_n}
\longrightarrow\frac{27a}{16p-1}<\frac12,\qquad
\xi=2-p+\frac{3a}{2}>0.
\end{gathered}
\tag{2}
$$

Here $C_{\mathrm{flag}}$ and the orbit-saturated block distance $f_\theta$ are exactly those of the [polynomial-radius block theorem](core-polynomial-radius-source.md). Its volume calculation supplies the actual physical Dirichlet gap

$$
\mathcal O_n=\{|y|<2n^a,\ f_{\theta_n}(y)<4\eta_n\},
\qquad\mathscr L_{n,\mathcal O_n}^{D}>30n^aI.
\tag{3}
$$

All assertions concern sufficiently large $n$. The source domain has no matrix cap. The gap is for the original physical operator with its full Clifford and gauge spaces. The input theorem allows a growing absolute transition cost because its ratio to the local gap tends to zero; this relative comparison also suffices for the current argument.

## Buffered transfer

Let $a_{0,n}$ be the preceding upper radial cutoff, equal to one for $|y|\le\log(en)$ and zero for $|y|\ge3\log(en)/2$. Let $a_{1,n}=1$ for $|y|\le n^a$ and $a_{1,n}=0$ for $|y|\ge3n^a/2$, with derivative at most $Cn^{-a}$. Use $b=1$ on $(-\infty,1]$ and $b=0$ on $[2,\infty)$, with bounded derivative and values in $[0,1]$. Set

$$
\begin{gathered}
\chi_n=(1-a_{0,n})a_{1,n}b(f_{\theta_n}/\eta_n),\\
S_n=\{\log(en)\le|y|\le3n^a/2,\ f_{\theta_n}\le2\eta_n\},\\
\operatorname{dist}(S_n,\mathcal O_n^c)
\ge\delta_n:=\min\{n^a/2,2\eta_n\sqrt{\theta_n}\}
\asymp n^{a-p},\qquad
\|\nabla_y\chi_n\|_\infty\le C_{a,p}n^{p-a}.
\end{gathered}
\tag{4}
$$

Both the cutoff and its gradient are supported in $S_n$. The observable $\chi_n$ never replaces the actual coefficient, so no extra canonical residual $[T_\alpha,\chi_n]\eta$ is introduced. No cutoff is commuted through $C_n$ or the total energy projection.

The existing right-intertwining localization proof applies to (3). For the compact response family $\mathcal V_n=U_nE_{n,\tau_n}$, its exact right equation is $\mathscr L_n\mathcal V_n=(\alpha_nV_n)\mathcal V_n\mu_n$, where $\|\mu_n\|\le1$, $\|\alpha_nV_n\|\le1$ for large $n$, $\|\mathcal V_n\|\le CR_n$, and its inverse on its selected range has norm at most $C/R_n$. For the genuine total low projection $\Pi_\Lambda$, the child right action has norm at most $\alpha_n\Lambda$.

With $\alpha_n\Lambda\le1$, the gap minus either right-action bound is at least $28n^a$. The squared mass contracts by at least a factor four at distance steps $2h_n/\sqrt{28n^a}$. The number of steps in a fixed fraction of the buffer is comparable to

$$
\frac{\delta_n n^{a/2}}{h_n}\asymp n^\xi,
\qquad
\frac{h_n^2\delta_n^{-2}}{n^a}=O(n^{-2\xi}).
\tag{5}
$$

Local Caccioppoli uses $2\Phi_n\ge-Cn^a$ on that buffer. The second estimate in (5) pays the cutoff contribution, even when its absolute value grows. Cancelling the two compact-range norms and subtracting the controlled compact and true spectral families gives

$$
\boxed{
\|\mathbf1_{S_n}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2n^{-a}
\|\mathbf1_{S_n}\nabla_XC_n\Pi_\Lambda\|^2
\le C_{a,p}e^{-c_{a,p}n^\xi}.
}
\tag{6}
$$

This bound is uniform in $\tau_n\le1/2$, intrinsic onset, selected dimension and spectators. It includes the whole zero kernel before taking the hard difference, and makes no assertion that $C_n$ commutes with $\Pi_\Lambda$. The corresponding local estimate on an arbitrary physical child form vector is

$$
\|\mathbf1_{S_n}\nabla_Xu\|^2
\le C_{a,p}q_n[u]+C_{a,p}n^{7/3+a}\|u\|^2.
\tag{7}
$$

Indeed the local Yukawa bound is $Cb_ns_nn^a=O(n^{7/3+a})$, where $b_n=4\sqrt{2n(n^2-1)}$, and $(s_n\delta_n)^{-2}/n^{7/3+a}=O(n^{-2\xi})$. Scalar IMS and nonnegativity of the complementary physical form prove (7) without any spectral premise on $u$.

## Signed current and source debit

Write $B_\alpha=i[Q_\alpha,r^2/2]$, with $B_\alpha^2=r^2/2$. The actual Lipschitz Ward form is

$$
R_{\chi,\alpha}[u,v]
=\frac i2\int\left[
(\nabla u)^*\!\cdot\nabla\chi\,B_\alpha v
-u^*B_\alpha\nabla\chi\!\cdot\nabla v
\right].
\tag{8}
$$

Its coefficient on $S_n$ is bounded by $Cn^{p-a}n^a=Cn^p$. For the two pairs (2), define

$$
\begin{gathered}
\nu=p+\frac76+\frac a2\ge\frac53+2a,
\qquad\gamma=2p-\nu>0,\qquad
\gamma+\frac73+a=\nu,\\
|\langle u\Gamma_\alpha,\chi_nM_{n,\alpha}u\rangle|
\le Cn^\nu\|\mathbf1_{S_n}u\|^2,\\
|R_{\chi_n,\alpha}[u\Gamma_\alpha,u]|
\le C_{a,p}\left[
n^\nu\|\mathbf1_{S_n}u\|^2
+n^\gamma\|\mathbf1_{S_n}\nabla_Xu\|^2\right].
\end{gathered}
\tag{9}
$$

The curvature estimate uses $M_{n,\alpha}^2=V_{\mathrm{bos}}I$ and $V_{\mathrm{bos}}\le Cr^4$, so its direct coefficient is only $Cn^{5/3+2a}$. The Ward estimate is Young's inequality. Equations (6)--(7) and the last identity on the first line of (9) pay its larger derivative coefficient explicitly.

Keep the original forced multiplet and complete residual:

$$
\begin{gathered}
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad\|\eta\|\le1,\quad\|e_\alpha\|\le r_N,
\qquad q^2\in[A/(2N),B/(2N)],\\
\Lambda_N=2B/N,\qquad
\|\eta_{\mathrm{hi}}\|\le C_B\sqrt N\,r_N,
\qquad\|T_\alpha\eta_{\mathrm{hi}}\|\le2r_N,\\
\sum_{\pi,j}\|Q_jC_j\eta_{\mathrm{hi},\pi}\|^2
\le C_BN^2r_N^2.
\end{gathered}
\tag{10}
$$

Here $0<A<B<\infty$, the pattern sum includes its actual continuous-label measures, and the child index is $j$. The last line retains the noncommuting hard-projection energy debit. These accepted first-order estimates use every original connection and discarded-vector feedback term; neither a second-order residual nor a derivative of $e_\alpha$ is assumed.

Let $\mathcal M_\chi$ be the sum of $C_j\chi_{n_j}M_{j,\alpha}C_j$ over $n_j\ge m$, and let $\mathcal R_\chi$ be the corresponding sum of Ward forms on $C_j\eta$. For low energy, rank conservation bounds the sum of $n^\nu e^{-cn^\xi}$ by $CNm^{\nu-1}e^{-cm^\xi}$. For high energy, the mass term is at most $CN^\nu\|\eta_{\mathrm{hi}}\|^2$, and the gradient-energy term is at most $CN^\gamma N^2r_N^2$. Since $\nu+1>\gamma+2$, the latter is smaller. The quadratic inequality for the low/high sum retains both mixed orientations and gives

$$
\boxed{
\frac1q\left(
|\operatorname{Re}\langle\eta\Gamma_\alpha,\mathcal M_\chi\eta\rangle|
+|\operatorname{Re}\mathcal R_\chi[\eta\Gamma_\alpha,\eta]|
\right)
\le C_{A,B,a,p}\left[
N^{3/2}m^{\nu-1}e^{-cm^\xi}
+N^{\nu+3/2}r_N^2\right].
}
\tag{11}
$$

This is an estimate on the actual coefficient. All source and gradient weights appear before asymptotic simplification. The two parameter choices give:

| Native covered radius | $\xi$ | $\nu$ | $\gamma$ | Relative source factor |
| --- | --- | --- | --- | --- |
| $\sqrt n$ | $3/4$ | $41/12$ | $7/12$ | $N^{59/12}r_N^2$ |
| $n$ | $1/32$ | $493/96$ | $173/96$ | $N^{637/96}r_N^2$ |

For the first row, retain the established floor and its all-rank soft-primitive bound $\mathfrak D_N$:

$$
\begin{gathered}
\mathfrak R_N=C_*(N)N^{227/14},\qquad
C_*(N)\ge N(1+\mathfrak D_N),\\
r_N\le C_B\left[C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}\right]
=O_B(N^{-13/4}),\\
N^{59/12}r_N^2=O_B(N^{-19/12}),\qquad
m=\left\lceil(\log N)^{3/2}\right\rceil.
\end{gathered}
\tag{12}
$$

Then $m^{3/4}=(\log N)^{9/8}[1+o(1)]$ dominates $\log N$, so (11) is $o(1)$. The sufficient threshold is $m\gg(\log N)^{4/3}$.

For the second row, the original bare source rate leaves $N^{13/96}$ and is insufficient for this bound. Enlarge the already authorized external floor after making all intrinsic choices:

$$
\begin{gathered}
C_*(N)\ge N^{3/2}(1+\mathfrak D_N),\qquad
r_N=O_B(N^{-33/8}),\\
N^{637/96}r_N^2=O_B(N^{-155/96}),\qquad
\frac{\mathfrak D_Nr_N}{q}
\le C_{A,B}\left[N^{-29/8}+N^{-39/7}\right]=o(1),\\
m=\left\lceil(\log N)^{33}\right\rceil.
\end{gathered}
\tag{13}
$$

This also keeps the previous soft-leg and original physical-current errors at $o(q)$. The sufficient threshold for this wider row is $m\gg(\log N)^{32}$. A larger forest floor gives no spatial tightness; it only pays the explicitly retained source.

## Surviving outer current

The new statement applies directly to the outer summands left by the preceding logarithmic-radius theorem. Their scalar split is exact:

$$
\begin{aligned}
C_n(1-a_{0,n})M_nC_n
={}&C_n(1-a_{0,n})(1-a_{1,n})M_nC_n\\
&+C_n\chi_nM_nC_n\\
&+C_n(1-a_{0,n})a_{1,n}
\bigl(1-b(f_{\theta_n}/\eta_n)\bigr)M_nC_n.
\end{aligned}
\tag{14}
$$

There is no missing spatial cross term because these scalar factors commute with the curvature multiplier. The middle sum over $n\ge m$ is $o(q)$ by (11)--(13), and its Ward flux is paid simultaneously. The first term is now supported at physical radius $r_n\ge s_nn^a$. The last term is supported where $f_{\theta_n}>\eta_n$ inside $|y|<2n^a$.

The input block theorem gives, at every such retained configuration, an actual compression $P$ of rank $k$ such that

$$
\begin{gathered}
k>b_{\theta_n}n,\qquad
b_\theta=\frac{1+\sqrt{1-2\theta}}2,\qquad Y_i=\sqrt n\,y_i,\\
\inf_{\substack{A=PAP\ne0\\A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\mathrm{HS}}^2}{\|A\|_{\mathrm{HS}}^2}
>\frac{b_{\theta_n}^2}{16}n^{2a-4p-1},\\
\#\left\{j:\lambda_j(n\Lambda_y)\ge
\frac{b_{\theta_n}^2}{16}n^{2a-4p-1}\right\}
>b_{\theta_n}^2n^2-1.
\end{gathered}
\tag{15}
$$

For the two choices this specializes to

$$
\begin{array}{c|c|c}
(a,p)&\displaystyle\lim b_{\theta_n}&\text{Full compressed gap lower bound}\\ \hline
(1/2,2)&(1+2/\sqrt{31})/2&b_{\theta_n}^2n^{-8}/16\\
(1,111/32)&(1+1/\sqrt{109})/2&b_{\theta_n}^2n^{-103/8}/16.
\end{array}
\tag{16}
$$

Every traceless direction, including any commutant direction, occurs in the infimum. No source projection onto the moving compression is taken; all smaller spectators and correlations remain.

With $\tau_j=N^{-3}$, retain the previously paid soft-leg estimate and use the floor of the selected row. Replacing only the large-child outer summands by the first and last terms of (14) gives an actual remaining-current form satisfying

$$
\operatorname{Re}\langle\eta\Gamma_\alpha,
\mathcal M_{\mathrm{rem},\alpha}^{(a,p)}\eta\rangle
=\frac q3+o(q).
\tag{17}
$$

Every other term of the preceding decomposition keeps its exact weight. In particular its stronger almost-full block conclusion inside $s_n\log(en)$ remains available for ranks starting at $\lceil(\log N)^{8/15}\rceil$. The outer terms at ranks below the new threshold $m$ are also retained. The polynomial extension trades a larger radius for a weaker retained rank fraction, weaker commutator gap and larger sufficient child-rank threshold. The second row additionally enlarges the external floor.

The unresolved current therefore still includes the previous small-rank term, the previous almost-full interacting block term, the newly classified majority-block outer term, and current beyond $s_nn^a$. Equation (17) does not bound any of those surviving signed terms or assert how probability is divided between them.

## Provenance

The unit entry was reread in full, and the current route status was consulted. The Markdown style skill remains applied. The polynomial-radius physical gap is a new batch-99 input; its geometric volume proof is not repeated. The accepted compact-response localization, Lipschitz Ward form and complete original source are used at their stated scope. The new work is their derivative-weighted current transfer, the two paid parameter choices and the exact extension of the previous outer-current partition. One focused helper checked the rank and source exponents. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted.
