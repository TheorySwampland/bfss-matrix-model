# SU(2) current window certificate

Date: 2026-10-16. Batch: 050. Status: an explicit localization of the actual adapted virial defect, a finite compact-source approximation, and a finite positive-window criterion for its continuous time average. The criterion depends on measured source spectral concentrations and certified actual point weights. No polynomial upper-energy bound for the averaging time is asserted. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The physical input is the actual embedding and resolvent comparison in [adapted Mourre](su2-adapted-mourre.md), the zero-end relative bound in [low-energy child current](su3-low-energy-child-current.md), and the compact-source wave certificate in [spectral window certificate](compact-source-spectral-window-certificate.md). The separate [zero current average](su2-zero-current-average.md) gives an unconditional rate on a fixed strip near zero. The construction here concerns an arbitrary fixed positive window and retains all its continuous angular types.

## Actual defect

Let $H=H_2=Q^2$ on the physical SU(2) Hilbert space, $K_0=-\Delta_y/2$ on its Weyl-equivariant scalar channel, and $I=J\chi$ the actual compact-fast-cutoff embedding. Write

$$
\begin{aligned}
\mathcal R&=(H+1)^{-1},&\quad \mathcal R_0&=(K_0+1)^{-1},\\
C&=1-II^*,& B&=\mathcal RI-I\mathcal R_0,\\
T&=BaI^*,& A&=IaI^*.
\end{aligned}
\tag{1}
$$

Here $a$ is the slow dilation. For a real smooth compact energy filter $\eta$, with nonnegative spectral support in $[0,\Lambda]$, set

$$
g(H)=(H+1)\eta(H),\qquad
K_\eta=\eta(H)i[H,A]\eta(H)-2H\eta(H)^2.
\tag{2}
$$

The filtered commutator is understood in the established resolvent sense. In particular, the ordinary dilation of all matrix coordinates is not used.

The exact bounded-operator identities are

$$
\begin{aligned}
[\mathcal R,A]
&=I[\mathcal R_0,a]I^*+T-T^*,\\
I(\mathcal R_0-\mathcal R_0^2)I^*-(\mathcal R-\mathcal R^2)
&=-(\mathcal R-\mathcal R^2)C
 +(\mathcal R-1)BI^*+B\mathcal R_0I^*.
\end{aligned}
\tag{3}
$$

For example, the second identity follows by expanding $I\mathcal R_0=\mathcal RI-B$ twice. Since $i[\mathcal R_0,a]=-2(\mathcal R_0-\mathcal R_0^2)$, equation (3) gives the actual factorization

$$
\boxed{
K_\eta
=2g\left[-(\mathcal R-\mathcal R^2)C
 +(\mathcal R-1)BI^*+B\mathcal R_0I^*\right]g
-ig(T-T^*)g.
}
\tag{4}
$$

Every term in (4) is bounded. This expresses the defect through the actual omitted-channel mass and the actual intertwining defect, rather than through an unspecified compact operator.

## Physical localization

Use the same cutoff as in the adapted Mourre proof:

$$
\Theta_R=\theta(r_{\mathrm{ext}}/R),\qquad
D=HI-IK_0,
\tag{5}
$$

where $r_{\mathrm{ext}}\asymp\langle X\rangle$, and on the fast-kernel support it equals the slow radius. The distributional operator $\Theta_RD$ is the actual differential embedding, of slow order at most two, with physical output support in $|X|\le cR$. Its coefficients and every fixed finite number of their derivatives have polynomial bounds in $R$. Define

$$
C_R=\Theta_RC,\qquad
B_R=-\mathcal R\Theta_RD\mathcal R_0,
\qquad T_R=B_RaI^*.
\tag{6}
$$

The compatibility $\Theta_RI=I\theta(r/R)$ implies that $C$ and $\Theta_R$ commute. The accepted complementary concentration and weighted form-defect estimates imply

$$
\begin{aligned}
\|(1-\Theta_R)C\mathcal R^{1/2}\|&\le cR^{-1/2},\\
\|B-B_R\|+\|T-T_R\|&\le cR^{-1/2}.
\end{aligned}
\tag{7}
$$

The second bound for $T$ is equation (27) of the adapted Mourre note. For $B$, repeat its form-defect calculation with $k=\mathcal R_0v$ instead of $k=\mathcal R_0aI^*v$. The needed bound $\|r^{-1}k\|_{H^1}\le c\|v\|$ is immediate. The complementary pairing still has the factor $R^{-1/2}$, and the same physical cutoff product terms occur. Thus this substitution does not require an additional resolvent estimate near the physical spectrum.

Let $U_R$ be the right side of (4) with $C,B,T$ replaced by $C_R,B_R,T_R$, and put

$$
K_{\eta,R}=\tfrac12(U_R+U_R^*).
\tag{8}
$$

It is self-adjoint, has energy support in $[0,\Lambda]$ on both sides, and satisfies

$$
\boxed{\ \|K_\eta-K_{\eta,R}\|\le e_\eta(R),
\qquad e_\eta(R)\le c_\eta R^{-1/2}.\ }
\tag{9}
$$

For the $C$ term, take the adjoint and factor $\mathcal R-\mathcal R^2=\mathcal R^{1/2}\mathcal R^{1/2}(1-\mathcal R)$ before applying (7). The remaining errors follow directly from (7) and the bounded factors in (4).

The truncated operator also has a quantitative first spatial moment. There are fixed finite $M$ and $c_\eta$ such that

$$
\boxed{\ \|\rho K_{\eta,R}\|\le W_\eta(R),
\qquad W_\eta(R)\le c_\eta(1+R)^M,
\qquad \rho=\langle X\rangle.\ }
\tag{10}
$$

Here the powers concern the physical cutoff radius, with the energy filter fixed. They are not polynomial bounds in a growing energy ceiling.

For completeness, all factors needed for (10) are already present in the localization proof. A compactly supported physical form source $G$ satisfies

$$
\|\rho\mathcal RG\|_{D(Q)}
\le c(1+R)\|G\|_{D(Q)^*},
\qquad \operatorname{supp}G\subset\{|X|\le cR\}.
\tag{11}
$$

This is the weighted negative-resolvent estimate in the adapted Mourre note, with its comparable weight replaced by $\rho$. The local $H^1$ norm of $\mathcal R_0aI^*$ is $O(R)$; integration by parts once turns $\Theta_RD\mathcal R_0aI^*$ into a compact form source with polynomial norm. Equation (11) therefore bounds $\rho T_R$. For the adjoint, $D_R^*\mathcal R$, where $D_R=\Theta_RD$, takes values in compactly supported slow $L^2$, with polynomial norm by physical local $H^2$ regularity. The free estimate $\|r^2\mathcal R_0b\|_{H^2}\le c(1+R)^2\|b\|$ then bounds $\rho T_R^*$. The estimates for $B_R$ and $B_R^*$ are the same with the dilation omitted. The factors containing $C_R$ have a compactly supported multiplier. Finally $[\rho,g(H)]$ is bounded by charge Fourier calculus. These statements prove (10) for all terms in (8).

The constants in (9)–(10) may be bounded from the actual fast-kernel coefficient norms, local elliptic estimates, and the fixed filter. No scattering inverse or limiting absorption constant occurs. Numerical values for these constants are not evaluated here; a numerical certificate must supply upper bounds for $e_\eta(R)$ and $W_\eta(R)$.

## Finite compact source

Choose a gauge-invariant smooth cutoff $\zeta_L$, equal to one on $|X|\le L$ and zero on $|X|\ge2L$, with $L\ge1$. On the invariant physical ball $|X|<3L$, let $\Pi_{L,m}$ be the spectral projection of the physical Dirichlet kinetic operator $-\Delta_X$ onto eigenvalues at most $m>0$. This is a finite-rank orthogonal projection in the Gauss-physical space. Use the inherited fermion fiber and all its physical angular components.

Define

$$
F=\Pi_{L,m}\zeta_L K_{\eta,R}\zeta_L\Pi_{L,m}.
\tag{12}
$$

The first moment in (10) bounds the spatial cutoff error by $2W_\eta(R)/L$. For $v=K_{\eta,R}u$, the actual BFSS inequalities $V_4\ge0$ and $\|V_F(X)\|\le c|X|$, the charge product rule, and the energy support of $v$ imply

$$
\|\nabla(\zeta_Lv)\|
\le c(\Lambda+L)^{1/2}\|K_{\eta,R}\|\|u\|.
\tag{13}
$$

The Dirichlet spectral inequality on the ball then proves

$$
\boxed{
\begin{aligned}
\|K_\eta-F\|&\le\epsilon_{\mathrm{core}},\\
\epsilon_{\mathrm{core}}
&=e_\eta(R)+\frac{2W_\eta(R)}L
 +c\bigl(\|K_\eta\|+e_\eta(R)\bigr)
 \sqrt{\frac{\Lambda+L}{m}}.
\end{aligned}
}
\tag{14}
$$

Thus $R,L,m$ can be chosen successively to make the error arbitrarily small. An ambient Dirichlet lattice count gives

$$
\operatorname{rank}\Pi_{L,m}
\le c\dim\mathscr F_2(1+L\sqrt m)^{27}.
\tag{15}
$$

The invariant ball and physical projection are used in the construction. An enclosing ambient cube is used only to upper bound the count. Arbitrary cube modes without physical projection would not supply Gauss-physical source vectors.

Diagonalize the finite matrix (12):

$$
F=\sum_{\ell=1}^n\kappa_\ell|f_\ell\rangle\langle f_\ell|,
\qquad \|f_\ell\|=1,\qquad
S_F=\sum_{\ell=1}^n|\kappa_\ell|.
\tag{16}
$$

All $f_\ell$ are physical compact sources supported in $|X|\le3L$. Zero extension of a Dirichlet eigenfunction is sufficient; the wave identity below extends from smooth compact sources to compact $L^2$ sources by density. This finite-rank approximation is an approximation to the compact current error. It is not a finite angular truncation of the continuous Hilbert space.

## Positive window datum

Fix $0<a<b\le\Lambda$ and let $P_W=\mathbf1_{[a,b]}(H)$. For each source in (16), write

$$
\mu_\ell(A)=\langle f_\ell,\mathbf1_A(H)f_\ell\rangle,
\qquad
q_\ell(\delta)
=\sup_{x\in[a,b]}
\mu_{\ell,\mathrm c}([x-\delta,x+\delta]\cap[a,b]).
\tag{17}
$$

These are measures of the actual interacting child. The following gives finite data that upper bound them.

Take $0<\delta\le a/4$, a finite $\delta$-net $\{x_j\}$ in $[a,b]$, and set $\Delta=4\delta$. Use the positive Gaussian multiplier

$$
\begin{aligned}
k_j&=\sqrt{x_j},& d_j&=\frac{\Delta}{2\sqrt{x_j}},\\
g_j(\lambda)
&=e^{-(\sqrt\lambda-k_j)^2/(2d_j^2)}
 +e^{-(\sqrt\lambda+k_j)^2/(2d_j^2)}.
\end{aligned}
\tag{18}
$$

The net can be chosen with nearest-center distance at most $\delta/2$. Every interval in (17) is then contained in some $[x_j-2\delta,x_j+2\delta]$. On that larger interval, $g_j\ge e^{-1/2}$.

Choose a comparison radius $\mathsf R>3L$ and let $H_{\mathsf R}$ be the physical Dirichlet form restriction of $H$ to the invariant ball. It is nonnegative and has compact resolvent. Let $(\lambda_\nu,P_\nu^{\mathsf R})$ be its complete eigenspaces. For $z>0$, retain the finite sum

$$
G_{\ell j}^{\mathsf R,z}
=\sum_{\lambda_\nu\in[(k_j-zd_j)_+^2,(k_j+zd_j)^2]}
g_j(\lambda_\nu)\|P_\nu^{\mathsf R}f_\ell\|^2.
\tag{19}
$$

The physical wave speed is $1/\sqrt2$. Before it reaches the boundary, the compact-source wave agrees with the Dirichlet wave. The even Gaussian Fourier formula, with no energy normalization, therefore gives

$$
\boxed{
\int g_j\,d\mu_\ell
\le G_{\ell j}^{\mathsf R,z}+\varepsilon_j,
\qquad
\varepsilon_j
=4\operatorname{erfc}\!\left(
\frac{\Delta(\mathsf R-3L)}{2\sqrt{x_j}}\right)
 +2e^{-z^2/2}.
}
\tag{20}
$$

This is the compact-source spectral certificate applied to the physical child itself. It requires no channel expansion. The source norm is one; for an unnormalized source multiply both error terms by its squared norm.

Let $\mathcal P_{2b}$ be the actual point eigenvalues in $[0,2b]$, including zero, and let $P_\nu^{\mathrm p}$ denote their full physical eigenprojections. This is a finite set with finite total multiplicity, by the accepted SU(2) point theorem and the fixed ground-space input. Suppose the following actual point weights are supplied:

$$
w_{\ell\nu}=\|P_\nu^{\mathrm p}f_\ell\|^2,
\qquad \nu\in\mathcal P_{2b}.
\tag{21}
$$

Define

$$
\boxed{
U_\ell(\delta)
=e^{1/2}\max_j
\left[
G_{\ell j}^{\mathsf R,z}+\varepsilon_j
-\sum_{\nu\in\mathcal P_{2b}}g_j(\nu)w_{\ell\nu}
\right]_+.
}
\tag{22}
$$

Then

$$
q_\ell(\delta)\le U_\ell(\delta).
\tag{23}
$$

Indeed, subtracting (21) from the full positive Gaussian measure leaves the full continuous Gaussian measure and any point mass above $2b$, both nonnegative. It consequently upper bounds the continuous measure on the smaller interval of interest. The Gaussian lower bound supplies the factor $e^{1/2}$. Upper point mass is retained rather than discarded. For exact input data the bracket is already nonnegative; the positive part is harmless.

The true point weights in (21) are essential data when the sources overlap atoms. They cannot be replaced by eigenvalues or residues of the compact-domain operator in (19). With certified numerical intervals, use an upper bound for (19), a lower bound for the subtracted weighted atom contribution, and add all remaining numerical errors. Partial certified atom information still gives a valid upper bound, but may prevent it from becoming small. No actual point weights or compact-domain sums are numerically evaluated in this note.

For a desired error $\varepsilon_{\mathrm{wave}}$, the exterior and discrete tails in (20) can be made at most that error with

$$
\mathsf R-3L
\ge c\frac{\sqrt b}{\delta}
\sqrt{\log(1/\varepsilon_{\mathrm{wave}})},
\qquad
z\ge c\sqrt{\log(1/\varepsilon_{\mathrm{wave}})}.
\tag{24}
$$

The undetermined quantity is the actual finite source-weighted sum after actual atom subtraction, not the contribution from outside the comparison ball.

## Averaging criterion

Let

$$
\mathcal T_T(X)=\frac1T\int_0^Te^{itH}Xe^{-itH}\,dt,
\qquad U(\delta)=\max_\ell U_\ell(\delta).
\tag{25}
$$

For $u=P_WP_{\mathrm c}f_\ell$, the squared Hilbert–Schmidt norm of its averaged rank-one operator is

$$
\|\mathcal T_T(|u\rangle\langle u|)\|_{\mathrm{HS}}^2
=\iint\left|\frac1T\int_0^Te^{it(\lambda-\mu)}dt\right|^2
d\mu_u(\lambda)d\mu_u(\mu).
\tag{26}
$$

Split at $|\lambda-\mu|=\delta$. The near-diagonal contribution is at most $\|u\|^2q_\ell(\delta)$; the remaining integrand is at most $4/(T^2\delta^2)$. Since $\|u\|\le1$, equations (14), (16), and (23) give

$$
\boxed{
\|\mathcal T_T(P_WP_{\mathrm c}K_\eta P_{\mathrm c}P_W)\|
\le\epsilon_{\mathrm{core}}
+\sum_\ell|\kappa_\ell|
\sqrt{U_\ell(\delta)+\frac4{T^2\delta^2}}
\le\epsilon_{\mathrm{core}}
+S_F\sqrt{U(\delta)+\frac4{T^2\delta^2}}.
}
\tag{27}
$$

Thus for a target $\varepsilon>\epsilon_{\mathrm{core}}$, a sufficient finite-data condition is

$$
U(\delta)<\left(\frac{\varepsilon-\epsilon_{\mathrm{core}}}{S_F}\right)^2,
\qquad
T\ge\frac2\delta
\left[
\left(\frac{\varepsilon-\epsilon_{\mathrm{core}}}{S_F}\right)^2
-U(\delta)
\right]^{-1/2}.
\tag{28}
$$

If $S_F=0$, the core error alone suffices. A sharper version keeps the individual source masses $\|P_WP_{\mathrm c}f_\ell\|^2$ in (26).

Equation (28) is a source-dependent averaging-time certificate for the actual unrestricted child current. Its input consists of the geometric error bounds (9)–(10), the finite physical current matrix (12), the compact-domain spectral data (19), and the actual atom data (21). It does not infer smallness of $U$ from the existence of a scalar channel or from atom removal alone.

## Zero endpoint and limitation

For a direct certificate on the entire filtered continuous band, the accepted relative-current bound also gives

$$
\mathcal D_\eta
=H^{-1/2}P_{\mathrm c}K_\eta P_{\mathrm c}H^{-1/2}
\in\mathcal K,\qquad \|\mathcal D_\eta\|<\infty.
\tag{29}
$$

Its homogeneous interpretation is the one in the low-energy child-current note. With $P_a=\mathbf1_{[a,\Lambda]}(H)$,

$$
\|P_{\mathrm c}K_\eta P_{\mathrm c}
-P_aP_{\mathrm c}K_\eta P_{\mathrm c}P_a\|
\le2\sqrt{a\Lambda}\,\|\mathcal D_\eta\|.
\tag{30}
$$

This follows by putting the factor $H^{1/2}$ on the low-energy side of each omitted block. Add the right side of (30) to (27), with $b=\Lambda$, when a full-band certificate is wanted. This treatment of low cross blocks is distinct from the unconditional fixed-zero-strip time rate in the companion note.

For fixed $\eta$ and a fixed finite source family, nonatomic continuous spectral measures make their concentrations tend to zero as $\delta\downarrow0$. After all point weights below $2b$ have been subtracted, the remaining upper point contribution to (22) also tends to zero uniformly for centers in $[a,b]$. Taking the finite-domain errors to zero accordingly makes the criterion eventually applicable. These facts establish eventual applicability, not a rate uniform in the energy ceiling.

The remaining obstruction to a polynomial growing-energy time budget is precise: one needs quantitative control of the source concentrations in (22), together with the finite approximation's constants and trace norm $S_F$ as the filter grows. Narrow continuous concentrations are not excluded by the fast gap, the point-band polynomial budget, or the compact-domain certificate. No such exclusion is claimed here.
