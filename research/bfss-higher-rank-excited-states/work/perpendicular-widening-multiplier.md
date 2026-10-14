# Perpendicular widening multiplier

Date: 2026-10-14. Batch: 042. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new geometric multiplier derivation. The [critical cone](perpendicular-critical-stratum.md), its [negative normal Hessian bundle](perpendicular-gram-reduction.md#full-hessian), and the exact compact covariance in [weighted quartic core, equation (20)](weighted-quartic-core-operator.md#inherited-local-domain) are inputs. No old certificate is rerun.

## Result

Write $y=(s,b,q)$, with $q=(c,a)$, and retain the complete operator

$$
K=\frac12D^{\mathsf T}GD+V_4(s,b,q)+F_1(s)+F_r(b),\qquad
G=\operatorname{diag}\!\left(I_5,\frac12I_{30},-\mu I_7,-\frac{3\mu}{2}I_3\right).
\tag{1}
$$

The fiber is the full finite space $\operatorname{Hom}(V_{\lambda_0},\mathscr F)$. Its compact smooth domain obeys the inherited $K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6)$ covariance, conjugation sign, and half-return condition. Here $K_0$ denotes the compact group, distinguished from the differential operator $K$.

Let $\mathcal C$ be the 16-dimensional nonzero perpendicular critical cone, $\beta=\pi(b)$ its nearest-point projection, $\delta=b-\beta$, and $r=|b|$. Define

$$
\omega(r)=\varepsilon r^{1/4},\qquad
\mathcal T_{R,\varepsilon}
=\{r\ge R,\quad |\delta|\le\omega(r),\quad |(s,q)|\le\omega(r)\}.
\tag{2}
$$

For every finite $L$, there are $\varepsilon_0>0$, $R_0(L)$, and $c>0$ such that, for $0<\varepsilon\le\varepsilon_0$, $R\ge R_0(L)$, and $|\lambda|\le L$,

$$
\boxed{\quad
\|(K-\lambda)u\|
\ge\frac{c}{\varepsilon R^{-1/4}+R^{-1}}\,\|u\|,
\qquad
\operatorname{supp}u\subset\mathcal T_{R,\varepsilon}.
\quad}
\tag{3}
$$

Here $u$ is any compact smooth vector in the specified covariant domain. There is no restriction on its radial or horizontal momenta, no Clifford eigenspace compression, and no upper radial support cutoff. The tube width grows without bound, while the residual gap grows as $\varepsilon^{-1}R^{1/4}$. The inequality extends to the graph closure of this supported domain.

## Exact orbit derivative

At $\beta$, split the perpendicular tangent space orthogonally as

$$
\mathbb R^{30}=\mathbb R n\oplus O_\beta\oplus N_\beta,
\qquad n=\beta/|\beta|,
$$

where $O_\beta$ is tangent to the compact group orbit and $N_\beta$ is normal to the cone. Their dimensions are $1,15,14$. Write their projections as $P_R,P_O,P_N$.

For a fixed Lie-algebra generator $\xi$, differentiating the exact covariance gives a pointwise identity

$$
(\xi\cdot y)\cdot D_yu=T_\xi u,
\tag{4}
$$

where $T_\xi$ is a fixed finite fiber operator incorporating both Clifford and source-representation actions. The compact link has a uniform frame estimate for the fields $\xi\beta$ spanning $O_\beta$. Moreover

$$
\langle\xi\delta,\beta\rangle
=-\langle\delta,\xi\beta\rangle=0,
$$

because $\delta\in N_\beta$. Thus the correction from $\xi b=\xi\beta+\xi\delta$ contains no radial derivative. Solving the frame estimate in (4), and absorbing its $O(\omega/r)$ orbit-derivative term, gives

$$
\boxed{\quad
|P_OD_bu|
\le\frac C r\left[|u|+\omega(r)
\bigl(|P_ND_bu|+|D_su|+|D_qu|\bigr)\right].
\quad}
\tag{5}
$$

All norms in (5) are pointwise fiber norms. The constant depends on the fixed representation and the compact orbit geometry, and is uniform in radius and profile.

## Refined nearest-cone geometry

Let $P_-(\beta)$ be the rank-three negative spectral projection of the pure-perpendicular Hessian, and put

$$
z=P_-(\beta)\delta.
$$

The nearest-point projection is constant along each normal fiber. Hence

$$
D\pi|_{N_\beta}=0,\qquad D_bz|_{N_\beta}=P_-.
\tag{6}
$$

Conic homogeneity also gives $D\pi(n)=n$ and $D_bz(n)=0$. On the remaining orbit directions,

$$
|D_bz|_{O_\beta}|\le C\omega/r,
\qquad D_bz(O_\beta)\perp n.
\tag{7}
$$

The output orthogonality follows by differentiating $z\cdot\beta=0$; the derivative of $\beta$ is tangent, hence orthogonal to $z$. Therefore every geometric error in $D_bz$ has an orbit input and no radial output. The trace still satisfies

$$
\operatorname{div}_bz=3+O(\omega/r)\ge2.
\tag{8}
$$

## Covariant kinetic repair

Choose constants $e>0$ and $k>e$, and use

$$
v_b=\frac zr,\qquad v_s=0,\qquad
v_q=-k\frac{\omega^2}{r^3}q,\qquad
m=e\frac{\omega^2}{r^3},\qquad
A=\frac12(v\cdot D+D\cdot v).
\tag{9}
$$

The exact identity is the same differential identity used in the [fixed-width tube](perpendicular-flat-tube.md#multiplier-and-kinetic-estimate):

$$
\begin{aligned}
\mathcal B_\lambda
:={}&i[K,A]+m(K-\lambda)+(K-\lambda)m\\
={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla V_4+2m(V_4-\lambda)\\
&-v\cdot\nabla F+2mF
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm,
\end{aligned}
\tag{10}
$$

where $F=F_1(s)+F_r(b)$. The principal $b$ contribution from $D_bz/r$ has the positive part $P_-/(2r)$. Its remaining quadratic form is bounded in absolute value by

$$
C\frac{\omega}{r^2}|P_OD_bu|
\bigl(|P_ND_bu|+|P_OD_bu|\bigr).
$$

Substituting (5) and applying Young's inequality bounds this by

$$
C\frac{\omega^2}{r^3}
\bigl(|P_ND_bu|^2+|D_su|^2+|D_qu|^2\bigr)
+Cr^{-3}|u|^2.
\tag{11}
$$

Differentiating the denominator of $z/r$ adds the quadratic form from $-z\otimes b/r^3$. Since $z=P_-z$ and $b=\beta+\delta$, half of the positive $P_-/r$ term absorbs it, with remainder

$$
C\frac{\omega^2}{r^3}
\bigl(|P_RD_bu|^2+|P_ND_bu|^2\bigr).
\tag{12}
$$

Choose $e$ larger than the constants in (11)–(12), and then choose $k$ sufficiently larger than $e$ to dominate their $q$-derivative error. The $s$ and $b$ portions of $mG$ give the remaining positive kinetic terms, while the $q$ block becomes $(k-e)\omega^2|G_q|/r^3$. Its mixed $b,q$ block is $O(\omega^3/r^4)$ and is absorbed because $\omega/r$ is uniformly small. Consequently, **on covariant vectors**, the integrated kinetic form obeys

$$
\langle Du,(S_v+mG)Du\rangle
\ge c_1\left(
\|r^{-1/2}P_-D_bu\|^2
+\|\omega r^{-3/2}Du\|^2\right)
-C\|r^{-3/2}u\|^2.
\tag{13}
$$

Equation (13) is a form estimate using exact covariance. It is not an unrestricted pointwise positivity assertion for the principal tensor.

## Scalar and full Clifford term

The homogeneous quartic expansion at the critical cone gives

$$
\nabla_bV_4=H_b(\beta)\delta+O(r\omega^2+\omega^3),
\qquad
|V_4|\le C(r^2\omega^2+r\omega^3+\omega^4),
$$

$$
|\nabla_qV_4|\le C(r^2\omega+r\omega^2+\omega^3).
\tag{14}
$$

The mixed Hessian blocks between $b$ and the other coordinates vanish at the cone by the established parities. The negative Hessian in the $P_-$ directions therefore supplies $cr|z|^2$. Young's inequality applied to $|z|\omega^2$ leaves $C\omega^4/r$. The $q$ multiplier and $2mV_4$ now have this same size, so

$$
-v\cdot\nabla V_4+2mV_4
\ge c_2r|z|^2-C\frac{\omega^4}{r}.
\tag{15}
$$

The complete linear Clifford term satisfies

$$
\|-v\cdot\nabla F+2mF\|
\le C\left(\frac\omega r+\frac{\omega^2}{r^2}\right).
\tag{16}
$$

No order-$r$ Clifford eigenvalue is discarded. The ordering and energy terms obey

$$
\left|\frac14\Delta_G\operatorname{div}v+\frac12\Delta_Gm\right|
\le C(r^{-3}+\omega^2r^{-5}),\qquad
|2m\lambda|\le C_L\omega^2r^{-3}.
\tag{17}
$$

These derivative bounds use $\omega=\varepsilon r^{1/4}$; each derivative of $\omega^2/r^3$ costs another factor of $r^{-1}$.

Define

$$
E_\omega(u)=\|r^{-1/2}P_-D_bu\|^2
+\|r^{1/2}zu\|^2
+\|\omega r^{-3/2}Du\|^2.
\tag{18}
$$

Equations (13)–(17) give

$$
\begin{aligned}
\langle u,\mathcal B_\lambda u\rangle
\ge{}&c_3E_\omega(u)\\
&-C\left(\varepsilon^4+\varepsilon R^{-3/4}
+\varepsilon^2R^{-3/2}+L\varepsilon^2R^{-5/2}+R^{-3}\right)\|u\|^2.
\end{aligned}
\tag{19}
$$

## Uncertainty and residual

Compact support, (8), and $z=P_-z$ imply

$$
2\|u\|^2
\le\int(\operatorname{div}_bz)|u|^2
\le2\|r^{1/2}zu\|\,\|r^{-1/2}P_-D_bu\|,
\qquad E_\omega(u)\ge2\|u\|^2.
\tag{20}
$$

Taking $\varepsilon_0$ small and $R_0(L)$ large absorbs the error in (19), yielding $\langle\mathcal B_\lambda\rangle\ge c_4E_\omega(u)$. The multiplier norm satisfies

$$
\|v_b\cdot D_bu\|
\le\sup_{r\ge R}\frac{\omega(r)}{\sqrt r}\,E_\omega(u)^{1/2}
=\varepsilon R^{-1/4}E_\omega(u)^{1/2}.
$$

The $q$ contribution is bounded by $C\sup_{r\ge R}(\omega^2/r^{3/2})E_\omega(u)^{1/2}$, and the divergence and $m$ terms by $CR^{-1}E_\omega(u)^{1/2}$. Hence

$$
\|Au\|+\|mu\|
\le C(\varepsilon R^{-1/4}+R^{-1})E_\omega(u)^{1/2}.
\tag{21}
$$

Pairing (10) with the actual residual gives the stronger graph estimate

$$
\boxed{\quad
E_\omega(u)^{1/2}
\le C(\varepsilon R^{-1/4}+R^{-1})\|(K-\lambda)u\|.
\quad}
\tag{22}
$$

Together with (20), this proves (3). The same argument works for $\omega(r)=\varepsilon r^\alpha$, $0<\alpha\le1/4$, with denominator $\varepsilon R^{\alpha-1/2}+R^{-1}$. The exponent $1/4$ is the largest one established by this multiplier: its remaining scalar error is $\omega^4/r$.

## Shell and localization

For a constant-width shell $R\le r\le2R$ with $d\le\varepsilon_0R^{1/4}$, replace $\omega$ by $d$. The same proof gives

$$
E_d(u)^{1/2}\le C\left(\frac d{\sqrt R}+\frac1R\right)\|(K-\lambda)u\|,
\qquad
E_d=\|r^{-1/2}P_-D_bu\|^2+\|r^{1/2}zu\|^2+d^2\|r^{-3/2}Du\|^2.
\tag{23}
$$

When $d\sqrt R\ge1$, this implies

$$
\frac{\sqrt R}{d}\|u\|
+\frac1R\|Du\|
+\frac1d\|P_-D_bu\|
+\frac R d\|zu\|
\le C\|(K-\lambda)u\|.
\tag{24}
$$

Choose invariant scalar cutoffs using $|\delta|^2/\omega(r)^2$, $|(s,q)|^2/\omega(r)^2$, and $r/R$. The identity $\nabla_b|\delta|^2=2\delta$ shows that their gradients have no orbit component. If $T_R$ is their transition collar and $D_Hu=(P_ND_bu,D_su,D_qu)$, then

$$
\begin{aligned}
J_Ru=[K,\chi_R]u
&=-i(G\nabla\chi_R)\cdot Du-\frac12\Delta_G\chi_R\,u,\\
\|J_Ru\|
&\le C\left(
\|\mathbf1_{T_R}\omega^{-1}D_Hu\|
+\|\mathbf1_{T_R}r^{-1}P_RD_bu\|
+\|\mathbf1_{T_R}(\omega^{-2}+r^{-2})u\|
\right).
\end{aligned}
\tag{25}
$$

The potential and the complete Clifford matrix commute with this cutoff. If $f=(K-\lambda)u$ and $a_R$ is the mass squared where $\chi_R=1$ inside the smaller tube, (3) gives

$$
\|J_Ru\|\ge
\frac{c\sqrt{a_R}}{\varepsilon R^{-1/4}+R^{-1}}-\|f\|.
\tag{26}
$$

The exact complementary identity $(K-\lambda)((1-\chi_R)u)=(1-\chi_R)f-J_Ru$ gives the same lower bound with $2\|f\|$ subtracted for the complementary residual. The [widening localization note](perpendicular-widening-localization.md) develops the annular collar consequence. Small exterior $L^2$ mass alone does not bound (25), so (3) remains a supported-tube theorem rather than a global approximate-spectrum exclusion.

## Role of covariance

The cone's second fundamental form has a nonzero projection into the unstable bundle. At the unit critical representative, rotate one unused spatial direction into the occupied vector $v=(1,1,0)/\sqrt2$. The resulting Stiefel curve has occupied block $I+ (\cos t-1)vv^{\mathsf T}$ and unused column $(\sin t)v$. Its acceleration has occupied block $-vv^{\mathsf T}$, with nonzero symmetric off-diagonal component. The negative eigenvector of the coupled Hessian block has a nonzero component in this direction. Thus the geometric $O(\omega/r^2)$ orbit-tangent tensor term does not vanish.

For unrestricted orbit momenta, a correction of size $\omega^2/r^3$ cannot dominate that tensor. The new estimate uses the actual finite compact covariance through (5) to convert this term into (11). It does not assume the cone is flat, fix its polarization globally, or add a momentum cutoff. All remaining horizontal and radial derivatives are retained in (18).
