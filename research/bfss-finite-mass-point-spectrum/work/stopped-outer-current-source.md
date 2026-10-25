# Outer block current and its complete source

Batch-98 update: the [current theorem without a matrix cap](stopped-cap-current-source.md) pays the actual tube current and Ward flux throughout $r_n\le s_n\log(en)$ for $n\ge\lceil(\log N)^{8/15}\rceil$. The complete source and optional cap-complement observation are retained. The remaining current is supported on smaller children, almost-full stiff geometry at all matrix norms, and larger radii; the cap complement is no longer a separate exception.

## Result

A genuine outer portion of the hard stopped-child current, together with its localized Ward flux, is negligible on the original massive point coefficient. The region is a thin union of actual block neighborhoods at the natural child radius, with explicit radius and matrix-cap margins. It lies beyond the inner radius treated in [the preceding batch](stopped-hard-current-energy.md).

The new [almost-full block gap](core-almost-full-block-source.md) permits a stronger geometric conclusion. Fix $0<p<1/2$. Within the displayed natural-radius and matrix-cap window, the surviving hard current can be restricted to configurations admitting an actual compression of rank $n-O(n/\log n)$ with a polynomial full traceless commutator gap. The scalar restriction changes neither the physical coefficient nor its complete source equation. Both the discarded signed curvature current and its annular Ward term are $o(q)$ for child ranks $n\ge m\gg(\log N)^{2/3}$.

The proof retains the noncommuting compact hard projection. Its soft complement inherits the new local physical gap through the exact compact-source equation, and a local Caccioppoli estimate controls the derivative in the Ward flux. The high-energy part of the actual coefficient is paid from the complete first-order source, including its charge norm; no source derivative or spatial moment is assumed.

This does not control the current on the almost-full block geometry, outside the matrix cap or radius window, or in the smaller ranks. It proves a specific outer-current and annular-flux bound, rather than a global mass-window exclusion. These batch-97 conclusions await independent review.

## Native local gap and a paid cutoff

For child rank $n$, let

$$
\begin{gathered}
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad
s_n=\sqrt{d_n}\,n^{-1/6},\qquad y=X/s_n,\\
\alpha_n=\frac{2}{d_nn^{1/3}},\qquad
L_n=\alpha_n H_n=-h_n^2\Delta_y+2U_n^{\mathrm{bos}}+2\Phi_n,\\
U_n^{\mathrm{bos}}\ge0,\qquad
\|\Phi_n(y)\|\le4\sqrt2|y|.
\end{gathered}
\tag{1}
$$

The equality in (1) includes the unitary coordinate dilation. Its kinetic coefficient follows from $\alpha_n/(2s_n^2)=h_n^2$. The notation $U_n^{\mathrm{bos}}$ in this section is the native scalar potential; the compact response operator below retains its earlier notation $U_n$.

For a block profile $\boldsymbol n=(n_j)$, write $\mathfrak q(\boldsymbol n)=n^2-\sum_jn_j^2$ and let $e_{\boldsymbol n}(y)$ be distance to its full orbit-saturated block-diagonal locus, including block centers. Define

$$
f_\theta(y)=\min_{\mathfrak q(\boldsymbol n)\ge\theta n^2}
\frac{n e_{\boldsymbol n}(y)}{\sqrt{\mathfrak q(\boldsymbol n)}},\qquad
\operatorname{Lip}(f_\theta)\le\theta^{-1/2},\qquad
t_n(y)=\sqrt n\left\|\sum_i y_i^2\right\|_{\mathrm{op}}^{1/2},
\quad\operatorname{Lip}(t_n)\le\sqrt n.
\tag{2}
$$

Use the finite-rank calibration of the new almost-full block theorem. With $C_{\mathrm{flag}}=64\pi(9/8)^9e^{9/2}$, fix $0<p<1/2$ and set

$$
\begin{gathered}
\eta_n=n^{-p},\qquad
\mathcal K_n=\log\frac1{C_{\mathrm{flag}}(2\eta_n)^8},\qquad
\theta_n=\frac{(27/2)d_n+(n-1)\log2}{n^2\mathcal K_n}
\sim\frac{27}{16p\log n},\\
\mathcal O_n=\{|y|<2,\ t_n(y)<2,\ f_{\theta_n}(y)<4\eta_n\},
\qquad L_{n,\mathcal O_n}^{D}>30I.
\end{gathered}
\tag{3}
$$

These statements concern sufficiently large $n$ so the explicitly defined profile family is nonempty and $0<\theta_n<1/2$. The strict physical Dirichlet gap in (3) is the new input from [the almost-full block theorem](core-almost-full-block-source.md#a-rank-dependent-gap-with-an-explicit-constant). It includes the original kinetic term, full fermion fiber, Gauss constraint and both parities. It is not a static potential or heat-phase estimate.

Choose Lipschitz scalar functions with values in $[0,1]$ as follows. The radial factor is one for $3/4\le|y|\le3/2$ and zero outside $1/2<|y|<7/4$. The cap factor is one for $t_n\le3/2$ and zero for $t_n\ge7/4$. Let their product be $a_n(y)$. Choose $b(t)=1$ for $t\le1$ and $b(t)=0$ for $t\ge2$, with bounded derivative. Put

$$
\chi_n(y)=a_n(y)b(f_{\theta_n}(y)/\eta_n),\qquad
S_n=\{1/2\le|y|\le7/4,\ t_n\le7/4,\ f_{\theta_n}\le2\eta_n\}.
\tag{4}
$$

Both the support of $\chi_n$ and its gradient lie in $S_n$. The actual margins and cutoff cost are

$$
\begin{gathered}
\operatorname{dist}(S_n,\mathcal O_n^c)
\ge\delta_n:=\min\left\{\frac1{4\sqrt n},\ 2\eta_n\sqrt{\theta_n}\right\}
\asymp_p n^{-1/2},\\
\|\nabla_y\chi_n\|_\infty
\le C\left(\sqrt n+\eta_n^{-1}\theta_n^{-1/2}\right)
\le C_p\sqrt n.
\end{gathered}
\tag{5}
$$

The last two conclusions use $p<1/2$: $n^p\sqrt{\log n}=o(\sqrt n)$. Thus the shrinking tube introduces no larger derivative cost than the fixed native matrix cap. This restriction on $p$ is retained throughout the current theorem; the larger range of $p$ available for the almost-full block form-source theorem is not imported here.

All multipliers below are pulled back by $y=X/s_n$, without adding a new projection or changing the physical coefficient. They are gauge and spatial-rotation invariant. The previous inner barrier radius obeys

$$
\left(\frac{\rho_n}{s_n}\right)^3
=\frac{(9-2/d_n)^2}{512\sqrt2}<\frac18.
\tag{6}
$$

Hence $S_n$ lies outside $r_n\le\rho_n$. The region in (4) is a genuinely new outer region of the current.

## Compact-space capture and its local derivative

The operator-norm localization argument of the preceding batch applies to the local domain (3), with its native kinetic coefficient. Suppose $\mathcal V$ maps a Hilbert parameter space boundedly into the graph of $L_n$ and satisfies

$$
L_n\mathcal V=W\mathcal V\mu,\qquad
W\text{ a bounded scalar multiplier},\qquad
\|W\|\,\|\mu\|\le1.
\tag{7}
$$

For a cutoff $\xi$ supported in $\mathcal O_n$, scalar IMS and the physical gap give

$$
29\|\xi\mathcal V\|^2
\le h_n^2\|\nabla\xi\|_\infty^2
\|\mathbf1_{\operatorname{supp}\nabla\xi}\mathcal V\|^2.
\tag{8}
$$

To obtain (8), take unit parameter vectors approaching the norm of $\xi\mathcal V$. The source term is bounded by $\|W\|\|\mu\|\|\xi\mathcal V\|^2$, since $W$ commutes with the scalar cutoff. No trace over the parameter space or commutation of its localized Gram matrix with $\mu$ is used.

Iterate distance cutoffs with step $2h_n/\sqrt{29}$ through a fixed fraction of the margin in (5). Each step has squared contraction at most $1/4$. This proves exponential capture on $S_n$ and on a small fixed-fraction neighborhood of it. A second cutoff $\xi=1$ on $S_n$, supported in that neighborhood, has derivative at most $C/\delta_n$. Since $2\Phi_n\ge-16\sqrt2$ there, the same IMS identity gives

$$
\begin{aligned}
h_n^2\|\nabla_y(\xi\mathcal V)\|^2
&\le C\left(1+h_n^2\delta_n^{-2}\right)
\|\mathbf1_{S_n^{+}}\mathcal V\|^2,\\
\boxed{\quad
\|\mathbf1_{S_n}\mathcal V\|^2
+h_n^2\|\mathbf1_{S_n}\nabla_y\mathcal V\|^2
\le C_p e^{-c_pn^{3/2}}\|\mathcal V\|^2.
\quad}
\end{aligned}
\tag{9}
$$

Here $S_n^{+}$ is the chosen smaller neighborhood, still separated from the gap-domain boundary. The first estimate is taken on each unit parameter vector and then in operator norm. The factor $h_n^2\delta_n^{-2}=O(n^{-3})$ is bounded. This is a derivative estimate on the actual physical operator, not an estimate of the charge alone.

For the compact soft space of the preceding two batches, retain $P_n=P_{n,\tau}$, $0\le\tau\le1/2$, and its original compact operators $U_n$, $K_n$, $E_{n,\tau}$. On the selected parameter space,

$$
\begin{gathered}
\mathcal V=U_nE_{n,\tau},\qquad
\mu=(K_n^{-1}-1)E_{n,\tau},\qquad 0\le\mu\le1,\\
L_n\mathcal V=(\alpha_nV_n)\mathcal V\mu,\qquad
\|\alpha_nV_n\|\le\alpha_n\beta,\qquad
\beta=81/32+\pi^2/8,\\
\|\mathcal V\|\le CR_n,\qquad
\|\mathcal Vf\|\ge\frac{R_n}{2\sqrt\beta}\|f\|.
\end{gathered}
\tag{10}
$$

The coordinate dilation in (1) is understood on the output of this map. The exact equation and the two norm bounds are the compact-response inputs already used in the preceding batch. Since $R_n\ge1$ and $\alpha_n\beta<1$ for large $n$, (7) applies uniformly in the intrinsic onset and selected cluster width. Dividing (9) by the lower range norm in (10) gives the same mass and derivative estimate for the ordinary projection $P_n$.

The other application is the actual canonical total projection $\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(H_{\mathrm{tot}})$. Its inclusion is a right-intertwining family for the selected child, with $W=I$ and $\mu=\alpha_nH_n\Pi_\Lambda$, of norm at most $\alpha_n\Lambda$. Spectator multiplicity causes no change. Put $C_n=1-P_n$. Subtracting the two controlled families, without commuting $C_n$ through $\Pi_\Lambda$, proves

$$
\boxed{
\|\mathbf1_{S_n}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2\|\mathbf1_{S_n}\nabla_XC_n\Pi_\Lambda\|^2
\le C_p e^{-c_pn^{3/2}},
\quad \alpha_n\Lambda\le1.
}
\tag{11}
$$

Both estimates are uniform for $0\le\tau\le1/2$, include the whole-zero endpoint, and have no cluster-dimension factor. This is the needed noncommuting hard-complement extension of the new physical tube gap.

## The actual annular form

For a physical charge write $B_\alpha=i[Q_\alpha,r^2/2]$, so $B_\alpha^2=r^2/2$. For any real Lipschitz compactly supported scalar $\chi$, define the localized Ward form

$$
R_{\chi,\alpha}=\frac i2\{[H,\chi],B_\alpha\}.
\tag{12}
$$

The form of $[H,\chi]$ is determined by the kinetic term; the scalar cutoff commutes with both physical potentials. Integration by parts gives the exact identity

$$
\boxed{
R_{\chi,\alpha}[u,v]
=\frac i2\int\left[
(\nabla u)^*\!\cdot\nabla\chi\,B_\alpha v
-u^*B_\alpha\nabla\chi\!\cdot\nabla v
\right].
}
\tag{13}
$$

The derivatives of $B_\alpha$ cancel between the two orientations. Consequently no second derivative of $\chi$ is needed. Local $H^1$ regularity of physical form vectors on its bounded support supplies the form domain. A smooth scalar approximation gives the same formula for the Lipschitz cutoffs in (4).

For $\chi_n$ of (4), the physical coefficient $|\nabla_X\chi_n|\,\|B_\alpha\|$ is at most $C_p\sqrt n$ by (5) and $r\le2s_n$. For a column $u$ and any right Hermitian involution $\Gamma$, (13) therefore yields

$$
\boxed{
|R_{\chi_n,\alpha}[u\Gamma,u]|
\le C_p\left(
n^{5/3}\|\mathbf1_{S_n}u\|^2
+n^{-2/3}\|\mathbf1_{S_n}\nabla_Xu\|^2
\right).
}
\tag{14}
$$

Right multiplication preserves pointwise column norms. The two exponents in (14) are the Young inequality for $\sqrt n\,\|u\|\|\nabla u\|$. Inserting (11) makes both terms exponentially small on the hard total low window, since $(s_nh_n)^{-2}\asymp n^{7/3}$.

The signed curvature has the matching local bound. The physical identities $M_{n,\alpha}^2=V_{\mathrm{bos}}I$ and $V_{\mathrm{bos}}\le Cr^4$ give

$$
\left|\langle u\Gamma,\chi_nM_{n,\alpha}u\rangle\right|
\le Cn^{5/3}\|\mathbf1_{S_n}u\|^2.
\tag{15}
$$

Neither (14) nor (15) discards a signed term by assuming it is positive.

## Complete point source and all mixed energy terms

Retain the actual original forest coefficient and source,

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\qquad \|e_\alpha\|\le r_N,\qquad
q^2\in[a/(2N),b/(2N)].
\tag{16}
$$

Use the true total projection with $\Lambda_N=2b/N$, and write $\eta=\eta_{\mathrm{lo}}+\eta_{\mathrm{hi}}$. The same first-order spectral separation controls both the norm and charge norm:

$$
\boxed{
\|\eta_{\mathrm{hi}}\|
\le\frac{r_N}{\sqrt{\Lambda_N}-q}\le C_b\sqrt N\,r_N,\qquad
\|T_\alpha\eta_{\mathrm{hi}}\|
\le\frac{\sqrt{\Lambda_N}}{\sqrt{\Lambda_N}-q}r_N
\le2r_N.
}
\tag{17}
$$

Thus no Hamiltonian residual or source derivative is inferred from (16). For large $n\le N$, $\alpha_n\Lambda_N\le1$, so (11) applies to the low part.

There is a uniform local gradient bound for an arbitrary physical child form vector. Use a sine/cosine cutoff pair equal to one on $S_n$, supported inside its margin neighborhood. Its physical derivative costs at most $C_p/(s_n\delta_n)$. Local scalar IMS, nonnegativity of the complementary form and the Yukawa bound give

$$
\|\mathbf1_{S_n}\nabla_Xu\|^2
\le C_pq_n[u]+C_pn^{7/3}\|u\|^2.
\tag{18}
$$

Indeed the inverse-square cutoff cost is $O(n^{-2/3})$, while $b_n(2s_n)=O(n^{7/3})$. This is an all-form statement; it is applied to the high spectral part only after its exact source bound (17).

For $C_a=1-P_{n_a,\tau_a}$ on an actual terminal pattern, the preceding hard energy budget and $\tau_a\le1/2$, $R_{n_a}\ge1$ imply

$$
\begin{aligned}
\mathcal E_{\mathrm{hi}}
&:=\sum_{\pi,a}\|Q_aC_a\eta_{\mathrm{hi},\pi}\|^2\\
&\le C\|T_\alpha\eta_{\mathrm{hi}}\|^2
+C\sum_\pi\|\eta_{\mathrm{hi},\pi}\|^2
\sum_{a\in\pi}\frac{\tau_a}{R_{n_a}^2}
\le C_bN^2r_N^2.
\end{aligned}
\tag{19}
$$

This deliberately coarse bound remains uniform in every selected width. It is sufficient: after multiplication by $n^{-2/3}$, its cost is smaller than the high-mass cost below.

For children $n_a\ge m$, let $\mathcal M_{\mathrm{tube},\alpha}=\sum_aC_a\chi_{n_a}M_{a,\alpha}C_a$ and let $\mathcal R_{\mathrm{tube},\alpha}$ be the corresponding sum of $C_aR_{\chi_{n_a},\alpha}C_a$ as charge-graph forms. Equations (11), (14)--(19), with $(x+y)^2\le2x^2+2y^2$, keep both mixed energy orientations. Rank conservation gives $\sum_an_a^{5/3}\le N^{5/3}$ and $\sum_{n_a\ge m}n_a^{5/3}e^{-c_pn_a^{3/2}}\le C_pNm^{2/3}e^{-c_pm^{3/2}}$. Consequently

$$
\boxed{
\begin{aligned}
\frac1q\Bigl(&\left|\operatorname{Re}
\langle\eta\Gamma_\alpha,\mathcal M_{\mathrm{tube},\alpha}\eta\rangle\right|
+\left|\operatorname{Re}
\mathcal R_{\mathrm{tube},\alpha}[\eta\Gamma_\alpha,\eta]\right|\Bigr)\\
&\le C_{a,b,p}\left(
N^{3/2}m^{2/3}e^{-c_pm^{3/2}}
+N^{19/6}r_N^2\right).
\end{aligned}
}
\tag{20}
$$

The actual pattern weights and continuous frame-label measures are retained in this estimate. The norm term for the high part is $CN^{5/3}\|\eta_{\mathrm{hi}}\|^2\le CN^{8/3}r_N^2$ before division by $q$. Its extra gradient term is at most $Cm^{-2/3}\mathcal E_{\mathrm{hi}}$ and is smaller. This explains the full source power in (20), without suppressing the noncommuting hard energy debit.

The existing external floor with $C_*(N)\ge N$ gives the complete original canonical residual

$$
r_N\le C_b\left(C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}\right)
=O_b(N^{-13/4}),\qquad
N^{19/6}r_N^2=O_b(N^{-10/3}).
\tag{21}
$$

Therefore (20) is $o(1)$ for $m\gg(\log N)^{2/3}$, or for a sufficiently large fixed multiple of that logarithmic scale. The annular derivative costs have already been included. No further source weight, forest replacement or intrinsic onset estimate is needed.

## What the surviving outer current sees

The scalar curvature decomposition in the natural outer window is exact:

$$
C_na_nM_nC_n
=C_n\chi_nM_nC_n
+C_na_n\bigl(1-b(f_{\theta_n}/\eta_n)\bigr)M_nC_n.
\tag{22}
$$

The first term is paid by (20). The second is supported where $f_{\theta_n}>\eta_n$, within the original radius and cap two. No state projection or independent child replacement is involved in (22).

The adaptive block conclusion of the almost-full block theorem applies pointwise on that support. With $Y_i=\sqrt n\,y_i$, there exists an actual matrix compression $P$ of rank $k$ such that

$$
\begin{gathered}
\frac{k}{n}>a_{\theta_n}:=\frac{1+\sqrt{1-2\theta_n}}2,\qquad
n-k<\left(\frac{27}{32p}+o(1)\right)\frac n{\log n},\\
\inf_{\substack{A=PAP\ne0\\A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\mathrm{HS}}^2}{\|A\|_{\mathrm{HS}}^2}
>\frac{a_{\theta_n}^2}{16}\,n^{-4p}.
\end{gathered}
\tag{23}
$$

The associated full inertia has more than $a_{\theta_n}^2n^2-1$ directions above that threshold. This is a restriction on the geometry supporting the remaining actual signed current. It is not a factorization of the hard vector into the compressed block and its smaller spectators, nor a claim that the spectators can be removed. No continuous choice of $P(y)$ is required by the current estimate.

For example, the previously allowed choice $\tau_a=N^{-3}$ for every child makes all soft-leg current negligible, with its primitive and complete source already paid. Combining that cancellation, the inner-current theorem and (20)--(23) leaves the smaller-rank hard current, the almost-full block current in the displayed outer window, and the current outside that window. The latter includes the native matrix-cap complement and larger radii. None is declared negligible here.

## A radial flux return and its limit

There is a complementary exact identity for a radial scalar cutoff. It identifies what remains in an annulus without the physical gap used above. Let $\mathsf C_\alpha=B_\alpha/r$, choose

$$
g(r)=-\int_r^\infty s\chi'(s)\,ds,\qquad
g'(r)=r\chi'(r),\qquad
\|g\|_\infty\le CL
\tag{24}
$$

when $\chi$ is supported at radius $CL$ with its usual scaled derivative. The angular multiplier $\mathsf C_\alpha$ has norm $1/\sqrt2$ and commutes with radial differentiation. Direct radial integration gives

$$
\boxed{
R_{\chi,\alpha}
=i[H,g\mathsf C_\alpha]-ig[H,\mathsf C_\alpha].
}
\tag{25}
$$

The first term has a bounded source test after an actual energy sandwich $F=f(H)$ and the hard projection: $J=C Fg\mathsf C_\alpha FC$ satisfies $\|\{Q_\alpha,J\}\|\le CL(\sqrt\Lambda+\|Q_\alpha P\|)$ when $\operatorname{supp}f\subset[0,\Lambda]$. Its complete point-source cost is at most that coefficient times $Cr_N\|\eta\|$; the noncommuting hard correction costs at most $CL\|HP\|$. These are the same charge-domain estimates as the preceding bounded cutoff test, with no derivative of the source.

The remaining term is an actual angular Clifford torque. It cannot be omitted on the basis of the forced equation. In fact the physical Ward identity and $[{-}\Delta/2,B_\alpha]=-i(Q_\alpha-M_\alpha)$ imply $[F_{\mathrm{Yukawa}},B_\alpha]=2iM_\alpha$. Thus, on the physical core away from the origin,

$$
-ig[H,\mathsf C_\alpha]
=\frac{ig}{2r^2}[\Delta_{\mathbb S},\mathsf C_\alpha]
+2\frac grM_\alpha.
\tag{26}
$$

The scalar quartic potential commutes with $\mathsf C_\alpha$. Formula (26) also shows why the angular return is not by itself an independent small-current estimate: it still contains the physical signed curvature. Near the origin its localized form is defined by the physical inverse-radius form bound and cutoff closure. Mixed energy pieces remain when a spectral sandwich is inserted. The useful new bound in (20) comes from genuine geometric capture and its local derivative, not from deleting this torque.

## A free center and all sixteen annular terms

The additional geometric hypothesis is necessary for this source-based route. In the actual free center factor, let $T_\alpha(p)$ be the charge symbol, choose a unit column $U(p)$ satisfying its full Clifford intertwining equations, and take a real normalized scalar amplitude $f_w$ of width $w$ centered at $Le$, where $|e|=1$. Set

$$
\eta(x)=f_w(x)e^{ip\cdot x}U(p),\qquad
p=\sqrt2q\,e,\qquad
T_\alpha(p)U(p)=qU(p)\Gamma_\alpha,
\qquad \|e_\alpha\|\le C/w.
\tag{27}
$$

For a radial cutoff $\chi(r/L)$, the amplitude derivatives cancel between the two terms of the exact form (13). The remaining real spin trace is fixed by $\{T_\alpha(p),B_\alpha(x)\}=p\cdot x$. Thus, for each of the sixteen indices separately,

$$
\boxed{
\operatorname{Re}R_{\chi,\alpha}[\eta\Gamma_\alpha,\eta]
=\int f_w(x)^2
\frac{\chi'(r/L)(x\cdot p)^2}{2qLr}\,dx,
\qquad
\frac{\operatorname{Re}R_{\chi,\alpha}[\eta\Gamma_\alpha,\eta]}q
\longrightarrow\chi'(1)
}
\tag{28}
$$

when $qw\to\infty$ and $w/L\to0$. For example $q\asymp N^{-1/2}$, $w=N$ and $L=N^2$ make every charge source $o(q)$ while retaining a nonzero annular current whenever $\chi'(1)\ne0$. Averaging all sixteen charges preserves the same value. This free-center packet is a test of a proposed source-only cancellation, not an exact BFSS point eigenstate. It shows why the geometric capture and gradient information in (11), rather than the sixteen forced equations alone, supply the new estimate (20).

## Provenance

The unit entry was reread in full, and the current status and next-direction section were consulted. The Markdown style skill remains applied. The preceding hard-current theorem and the new route-lead almost-full block gap are explicit own-unit inputs. The route lead here derived the compact-space derivative transfer, the complete high-source gradient payment, the actual outer signed-current and annular-flux theorem, and its remaining-current geometry. Focused helper work derived the Lipschitz annular form, the radial angular return and the free-center all-charge obstruction; the root included the latter during synthesis. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The new mathematical conclusions await independent review.
