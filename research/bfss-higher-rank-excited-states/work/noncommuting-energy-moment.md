# Noncommuting energy moment

Date: 2026-10-16. Status: new quantitative transverse estimate, derived from the actual physical charge form; not independently reviewed. The estimate holds on the full bounded-energy spectral subspace. It gives polynomial energy dependence for every finite transverse moment and rapid semiclassical suppression on a fixed noncommuting exterior cone. It does not control slow valley moments or the full weighted point-spectral projection.

## Result

Fix a finite rank $N\ge2$ and use the actual physical BFSS operator and one self-adjoint physical charge,

$$
H_N=-\tfrac12\Delta+V_4(X)I+V_F(X)=Q^2,
\qquad
\rho=(1+|X|^2)^{1/2},
\qquad
U=\frac{V_4}{\rho}.
\tag{1}
$$

The operator and form are those specified in [transverse eigenfunction localization](transverse-eigenfunction-localization.md#result). Its polynomial calculation gives constants depending only on rank and normalization such that

$$
\|V_F(X)\|\le c_N|X|,
\qquad
|\nabla U|^2\le C_NV_4=C_N\rho U.
\tag{2}
$$

For every fixed real $p\ge0$, there is a constant $C_{N,p}$, independent of $\Lambda\ge0$, for which

$$
\boxed{
\left\|(1+U)^{p/2}\mathbf1_{[0,\Lambda]}(H_N)\right\|
\le C_{N,p}(1+\Lambda)^{p/2}.
}
\tag{3}
$$

In particular, a physical eigenvector $H_N\psi=E\psi$ satisfies

$$
\int(1+U)^p|\psi|^2
\le C_{N,p}^2(1+E)^p\|\psi\|^2.
\tag{4}
$$

The constants do not use an eigenvalue gap, angular label, multiplicity, or a lower positive energy bound. The polynomial estimate is proved directly; it does not retain the energy-dependent exponential constant in the earlier transverse theorem.

## Multiplier and domain

Let $m$ be a nonnegative integer. For $M>0$ put

$$
w_M(t)=\frac{M(1+t)^{m/2}}{M+(1+t)^{m/2}},
\qquad
g_M(X)=\rho^{-1/2}w_M(U(X)).
\tag{5}
$$

These are bounded smooth real multipliers, with $w_M\uparrow(1+t)^{m/2}$ and

$$
0\le w_M'(t)\le\frac{m\,w_M(t)}{2(1+t)}.
\tag{6}
$$

Since $|\nabla\rho|\le1$, (2) gives

$$
\begin{aligned}
|\nabla g_M|^2
&\le2|\nabla\rho^{-1/2}|^2w_M(U)^2
+2\rho^{-1}|w_M'(U)|^2|\nabla U|^2\\
&\le C_{N,m}\left(1+\frac{U}{(1+U)^2}\right)w_M(U)^2
\le C_{N,m}w_M(U)^2.
\end{aligned}
\tag{7}
$$

For fixed $M$, both $g_M$ and its gradient are bounded. They are gauge invariant, so multiplication preserves the physical charge domain and

$$
Q(g_Mf)=g_MQf+[Q,g_M]f,
\qquad
\|[Q,g_M]f\|^2\le C_N\int|\nabla g_M|^2|f|^2.
\tag{8}
$$

One can justify (8) first on the physical smooth core and then pass in the charge graph norm. The separate kinetic and quartic terms of $g_Mf$ also have their usual meaning. Indeed, for core approximants the exact differential form identity and

$$
\int\|V_F\|\,|g_Mf|^2
\le c_N\|w_M(U)f\|^2
\tag{9}
$$

bound the sum of the nonnegative kinetic and quartic forms by the charge form plus this finite quantity. For fixed $M$, core approximation and closedness of those nonnegative forms pass the identity to $g_Mf$. In particular,

$$
\int U\,w_M(U)^2|f|^2
\le\|Q(g_Mf)\|^2+c_N\|w_M(U)f\|^2.
\tag{10}
$$

This passage assumes neither an initial transverse moment of $f$ nor separate unweighted kinetic and quartic forms for $f$.

## Spectral induction

Write $P_\Lambda=\mathbf1_{[0,\Lambda]}(H_N)$. Suppose that (3) holds at the integer $p=m$, with constant $A_m$. For $f=P_\Lambda f$, the charge commutes with this spectral projection and

$$
Qf=P_\Lambda Qf,
\qquad
\|Qf\|\le\sqrt\Lambda\,\|f\|.
\tag{11}
$$

The induction hypothesis therefore applies to both $f$ and $Qf$. Equations (7)--(8), and $\rho^{-1/2}\le1$, imply uniformly in $M$ that

$$
\begin{aligned}
\|Q(g_Mf)\|^2
&\le2\|w_M(U)Qf\|^2+C_{N,m}\|w_M(U)f\|^2\\
&\le C_{N,m}A_m^2(1+\Lambda)^{m+1}\|f\|^2.
\end{aligned}
\tag{12}
$$

Combining (10), (12), and the same induction bound for $\|w_M(U)f\|$ yields

$$
\int(1+U)w_M(U)^2|f|^2
\le C_{N,m}A_m^2(1+\Lambda)^{m+1}\|f\|^2.
\tag{13}
$$

Monotone convergence proves (3) at $p=m+1$. The starting case is $A_0=1$. Thus the argument proves every integer exponent, and interpolation of the multiplication moments between $p=0$ and an integer ceiling proves every real $p\ge0$. All domain passages occur at bounded $M$ before this limit.

## Noncommuting cone

Let $\chi_{\mathrm{nc}}$ be a bounded multiplier, with norm at most one, supported where

$$
|X|\ge1,
\qquad
V_4(X)\ge\delta|X|^4,
\qquad \delta>0.
\tag{14}
$$

There $U\ge c_\delta\rho^3$. Taking $p=2q/3$ in (3) proves, for every fixed $q\ge0$,

$$
\boxed{
\|\rho^q\chi_{\mathrm{nc}}P_\Lambda\|
\le C_{N,q,\delta}(1+\Lambda)^{q/3}.
}
\tag{15}
$$

This is an operator estimate on the full spectral projection, not an estimate upgraded from individual eigenvectors by counting them.

## Scaled consequence

For SU(3), put $d=72$, $(U_Lf)(x)=L^{d/2}f(Lx)$, and

$$
L=h^{-2/3},
\qquad
\mathbb H_h=L^{-1}U_LH_3U_L^*
=-\tfrac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x).
\tag{16}
$$

Fix $e_+<\infty$, $r_0>0$, and a bounded scaled-coordinate multiplier $\chi$ supported where $|x|\ge r_0$ and $V_4(x)\ge\delta|x|^4$. For sufficiently large $L$, homogeneity gives

$$
U(Lx)\ge c_{\delta,r_0}L^3|x|^3.
\tag{17}
$$

For any fixed $q\ge0$ and $p\ge2q/3$, equations (3), (16), and (17) give

$$
\boxed{
\left\|\langle x\rangle^q\chi\,
\mathbf1_{[0,e_+]}(\mathbb H_h)\right\|
\le C_{q,p,\delta,r_0,e_+}L^{-p}
=C_{q,p,\delta,r_0,e_+}h^{2p/3}.
}
\tag{18}
$$

Indeed, on the support of $\chi$ one has $\langle x\rangle^{2q}\le C L^{-3p}(1+U(Lx))^p$, while the physical spectral ceiling is $Le_+$. Since $p$ can be chosen arbitrarily large, the left side of (18) is $O(h^A)$ for every fixed $A>0$. The same estimate holds with any smaller spectral projection, including its point part.

## Scope

The weight $U=V_4/\rho$ remains bounded on the fast Gaussian scale inside a commuting valley. Consequently (3) supplies no increasing slow radial weight there. Neither (15) nor (18) bounds $\|\langle x\rangle^qP_{\mathrm{pp}}(\mathbb H_h;I)\|$ without the noncommuting multiplier. The energy dependence of the continuous-child current and the low-type point-child valley moment remains a separate issue in the [all-label decay theorem](su3-all-label-polynomial-decay.md).
