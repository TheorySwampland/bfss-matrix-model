# Tetrahedral localization absorption

Date: 2026-10-16. Batch: 047. The unit [ENTRY](../ENTRY.md) was reread fully. This note removes the internal interface between the widening tetrahedral core and part of the intermediate region, then gives an exact outer-collar consequence for arbitrary candidates. Inputs are the accepted full-operator estimates and coefficient bounds in [tetrahedral widening multiplier](tetrahedral-widening-multiplier.md), [tetrahedral intermediate cone](tetrahedral-intermediate-cone.md), and [tetrahedral intermediate range](tetrahedral-intermediate-range.md). No old coefficient or certificate is rerun. The argument does not absorb every outer collar or prove a gap on the full union of previously covered regions.

## Result

Use the actual operator

$$
K=\frac12D_x^{\mathsf T}G_+D_x
-\frac12D_z^{\mathsf T}JD_z+V(x,z)+F(x),
\qquad x=(s,b)\in\mathbb R^{35},\quad z=(c,a)\in\mathbb R^{10},
$$

$$
G_+=I_5\oplus\tfrac12I_{30},\qquad
J=\mu I_7\oplus\tfrac{3\mu}{2}I_3,
\qquad F(x)=F_1(s)+F_r(b).
\tag{1}
$$

The complete finite Clifford fiber and all inherited covariance conditions are retained. Let

$$
\mathcal Z=\mathcal C_c\times\{a=0\},\qquad
r=|z|,\qquad d=\operatorname{dist}(z,\mathcal Z).
$$

For fixed bounded real $|\lambda|\le L$, there are small fixed $\delta_0,\varepsilon_0>0$ and $R_0(L)$ such that every compact smooth vector supported in

$$
R\le r\le4R,\qquad d\le D_*\le\delta_0R,
\qquad |x|\le X\le\varepsilon_0R^{1/4}
\tag{2}
$$

satisfies

$$
\boxed{\quad
\|Du\|+R\|du\|+\sqrt R\|u\|
\le CB_R\|(K-\lambda)u\|,
\qquad B_R=D_*+X+R^{-1/2}.
\quad}
\tag{3}
$$

Here $D_*$ is a distance parameter, $Du$ contains all 45 derivatives, and $du$ is multiplication by the scalar distance. There is no lower bound on $d$ and no internal cutoff at $d\asymp R^{1/4}$. The pointwise kinetic estimate below also holds before imposing covariance.

In particular, choose

$$
D_*=R^\beta,\qquad \frac14<\beta<\frac12,
\qquad X=\varepsilon R^{1/4},\quad 0<\varepsilon\le\varepsilon_0.
\tag{4}
$$

The combined core and intermediate segment has the growing supported residual floor $cR^{1/2-\beta}$. The exterior variant (14a) below permits arbitrarily large radial support and needs no upper radial partition. For arbitrary candidates, applying these estimates with only outer cutoffs gives the quantitative alternatives below: positive mass in the inner tetrahedral core forces derivative mass on the remaining outer collars. The internal quarter-power collar is absent.

## Smooth form across the internal interface

Reverse the sign as before:

$$
H=-K,\qquad e=-\lambda,\qquad
G=J\oplus(-G_+),\qquad
U=-V=q(z)+U_{22}(z,x)+U_{04}(x),\qquad \Phi=-F.
$$

Use the unnormalized intermediate vector field multiplied by $r$:

$$
v_z=-\frac{\nabla q}{r^3},\qquad
v_x=-\frac{2x}{r},\qquad m=\frac1r,
\qquad A=\frac12(v\cdot D+D\cdot v).
\tag{5}
$$

Unlike a distance-normalized field, (5) is smooth at $d=0$ away from the radial vertex. The full exact energy-localized identity is

$$
\begin{aligned}
\mathcal B_e
:={}&i[H,A]+m(H-e)+(H-e)m\\
={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla U+2m(U-e)\\
&-v\cdot\nabla\Phi+2m\Phi
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm.
\end{aligned}
\tag{6}
$$

Multiplication of the old field by $r$ requires new derivative terms in $S_v$; they are included here. At a unit tetrahedral point, the Hessian of $q$ is zero on the cone tangent, $-24/5$ on the three spin-three shape directions, and $8/35$ on the three spin-one directions. Thus the leading $r(S_v+mG)$ has positive eigenvalues $\mu$ on cone tangents, $29\mu/5$ on spin-three shapes, $81\mu/70$ on spin one, and the eigenvalues of $G_+$ on $x$.

The additional radial-weight derivative costs $O(d/r)$ in the $zz$ block after multiplication by $r$, because $|\nabla q|\le Cr^2d$. The mixed $z,x$ block has relative size $O(|x|/r)$. Uniformity on the compact critical link therefore gives

$$
\boxed{\quad S_v+mG\ge c r^{-1}I_{45}\quad}
\tag{7}
$$

on (2), after decreasing $\delta_0$ and increasing $R_0$. This estimate has no distance singularity and no covariance repair term.

## Scalar positivity and core uncertainty

Write $\zeta=z-\pi(z)=(\zeta_c,a)$ in the normal bundle of $\mathcal Z$. The accepted normal Hessian calculation gives

$$
\frac{|\nabla q|^2}{r^3}+\frac{2q}{r}
=r\left(\frac{456}{25}|\zeta_c|^2
+\frac{344}{1225}|a|^2\right)+O(d^3)
\ge c_1rd^2.
\tag{8}
$$

The constants are uniform for $d/r$ small, including $d=0$. Separate Euler homogeneity gives the remaining scalar terms exactly:

$$
\frac{\nabla q\cdot\nabla_zU_{22}}{r^3}
+\frac{6U_{22}+10U_{04}}r.
\tag{9}
$$

At the nearest cone point $\gamma=\pi(z)$, the full Hessian supplies

$$
U_{22}(\gamma,x)=6\mu|\gamma|^2
\|s_{\mathrm{off}}(\gamma)\|^2\ge0.
$$

The error from replacing $z$ by $\gamma$ in this mixed term is $O(rd|x|^2)$. Also $|\nabla_zU_{22}|\le Cr|x|^2$ and $|U_{04}|\le C|x|^4$. Hence (8)–(9) imply

$$
-v\cdot\nabla U+2mU
\ge c_1rd^2-Cd|x|^2-C\frac{|x|^4}{r}
\ge c_2rd^2-C\frac{|x|^4}{r}.
\tag{10}
$$

The last step is Young's inequality. It allows the entire external width $|x|\le\varepsilon_0R^{1/4}$ even when $d=0$; no condition $|x|\lesssim d$ is imposed in the core.

The full matrix contribution is exactly $4\Phi(x)/r$, with norm at most $CX/R$. The bounded-energy term costs $CL/R$. The ordering contribution is $O(R^{-3})$: the coefficients in (5) are smooth homogeneous functions of total degree zero on the fixed relative tube, while $m$ has degree minus one. These statements retain the complete Clifford matrix.

Define

$$
E_R(u)=R^{-1}\|Du\|^2+R\|du\|^2.
\tag{11}
$$

The spin-three nearest-cone displacement obeys
$\operatorname{div}_c\zeta_c=3+O(d/r)\ge2$. Since $|\zeta_c|\le d$, integration by parts gives

$$
\|u\|^2\le\|\zeta_cu\|\,\|D_cu\|
\le\|du\|\,\|Du\|,
\qquad E_R(u)\ge2\|u\|^2.
\tag{12}
$$

This uncertainty bound is valid for the full vector-valued profile, including profiles concentrated arbitrarily close to $d=0$. Equations (6)–(12) yield

$$
\langle u,\mathcal B_eu\rangle
\ge c_3E_R(u)
-C\left(\frac{X^4}{R}+\frac XR+\frac LR+R^{-3}\right)\|u\|^2.
$$

Choose $\varepsilon_0$ small and then $R_0(L)$ large. The error is absorbed by (12), giving $\langle\mathcal B_e\rangle\ge c_4E_R$ uniformly on (2).

## Strong derivative estimate

On (2),

$$
|v|\le C\frac{D_*+X}{R},\qquad
|\operatorname{div}v|+|m|\le CR^{-1}.
$$

Therefore

$$
\|Au\|+\|mu\|
\le C\left(\frac{D_*+X}{\sqrt R}+\frac1R\right)E_R(u)^{1/2}
=C\frac{B_R}{\sqrt R}E_R(u)^{1/2}.
\tag{13}
$$

Pairing (6) with the actual residual and using $\|(H-e)u\|=\|(K-\lambda)u\|$ proves

$$
E_R(u)^{1/2}
\le C\frac{B_R}{\sqrt R}\|(K-\lambda)u\|.
\tag{14}
$$

Equations (11)–(12) imply (3). In particular the full derivative bound is now $\|Du\|\le CB_R\|(K-\lambda)u\|$, including the spin-one and positive kinetic blocks. The older core estimate controlled those derivatives with a coefficient of order $R$. This strengthened bound comes from the smooth common form, not from dropping the derivative commutators of a partition.

All fields and support functions are invariant under the inherited configuration symmetries. The estimate is first proved on compact physical test vectors and extends to the graph closure of that supported domain. It makes no choice of a self-adjoint extension at infinity.

## Exterior variant

The fields (5) are independent of the shell parameters. Thus the same proof applies directly to compact vectors supported in

$$
r\ge R,\qquad d\le r^\beta,\qquad |x|\le\varepsilon r^{1/4},
\qquad \frac14<\beta<\frac12,
$$

with no upper radial cutoff. For sufficiently small fixed $\varepsilon>0$ and sufficiently large $R$, define

$$
E_\infty(u)=\|r^{-1/2}Du\|^2+\|r^{1/2}du\|^2.
$$

The uncertainty estimate gives $E_\infty(u)\ge2\|u\|^2$, and the pointwise scalar error is still bounded by $C\varepsilon^4+o_R(1)$. Moreover $|v|\le C(d+|x|)/r$, so

$$
\|Au\|+\|mu\|
\le C\left[\sup_{r\ge R}
\frac{r^\beta+\varepsilon r^{1/4}}{\sqrt r}+R^{-1}\right]
E_\infty(u)^{1/2}
\le CR^{\beta-1/2}E_\infty(u)^{1/2}.
$$

Consequently

$$
\boxed{\quad
E_\infty(u)^{1/2}
\le CR^{\beta-1/2}\|(K-\lambda)u\|,
\qquad
\|(K-\lambda)u\|\ge cR^{1/2-\beta}\|u\|.
\quad}
\tag{14a}
$$

There is also an endpoint statement. On $r\ge R$, $d\le\delta\sqrt r$ and $|x|\le\varepsilon r^{1/4}$, the right-side coefficient in the energy estimate is

$$
C(\delta+\varepsilon R^{-1/4}+R^{-1}).
\tag{14b}
$$

For fixed $\delta>0$ and sufficiently large $R$, this gives a uniform residual gap $c/\delta$. Both variants retain all 45 derivatives and the full fiber, and extend to the graph closure of their supported compact domains.

## Outer localization for an arbitrary candidate

Choose smooth real cutoffs with values in $[0,1]$ and put

$$
\chi_R(y)=\chi_{\rm r}(r/R)
\chi_{\rm d}(d^2/D_*^2)
\chi_{\rm x}(|x|^2/X^2).
\tag{15}
$$

Take $\chi_{\rm r}$ supported in $(1,4)$ and equal to one on $[2,3]$. Take the other two factors supported in $[0,1)$ and equal to one on $[0,1/4]$. The squared distance is smooth through the cone. For large $R$, the whole cutoff lies inside the relative tube where the projection is defined, and it extends by zero outside that neighborhood.

Let $\mathcal A_{\rm d}$, $\mathcal A_{\rm x}$ and $\mathcal A_{\rm r}$ contain the respective transition supports, intersected with the supports of the other factors. They are all outer collars: no factor varies at $d\asymp R^{1/4}$. Let $P_{N_z}$ project onto the six-dimensional normal space to $\mathcal Z$ at $\pi(z)$, and define

$$
\begin{aligned}
N_{\rm d}(u)&=\|1_{\mathcal A_{\rm d}}P_{N_z}D_zu\|,\\
N_{\rm x}(u)&=\|1_{\mathcal A_{\rm x}}D_xu\|,\\
N_{\rm r}(u)&=\|1_{\mathcal A_{\rm r}}D_zu\|,\qquad
M_{\mathcal A}(u)=\|1_{\mathcal A}u\|,
\end{aligned}
\tag{16}
$$

where $\mathcal A$ is the union of slightly enlarged collars. The identity $\nabla_zd^2=2\zeta$ and invariance of the normal splitting under $J$ show that the distance cutoff differentiates only normal negative-plane directions. The radial term in (16) retains all negative-plane derivatives to avoid suppressing its small normal component.

For the original kinetic matrix $G_K=G_+\oplus(-J)$, the exact commutator is

$$
J_Ru=[K,\chi_R]u
=-i(G_K\nabla\chi_R)\cdot Du
-\frac12\Delta_{G_K}\chi_R\,u.
$$

The potential and complete Clifford term commute with $\chi_R$. The cutoff bounds give

$$
\boxed{\quad
\|J_Ru\|\le C\left[
\frac{N_{\rm d}(u)}{D_*}
+\frac{N_{\rm x}(u)}X
+\frac{N_{\rm r}(u)}R
+(D_*^{-2}+X^{-2}+R^{-2})M_{\mathcal A}(u)
\right].
\quad}
\tag{17}
$$

This formula applies to any compact smooth physical candidate $u$, without assuming it is supported in (2). Put $f=(K-\lambda)u$ and apply (3) to $\chi_Ru$:

$$
\boxed{\quad
\frac{\|D(\chi_Ru)\|+R\|d\chi_Ru\|+\sqrt R\|\chi_Ru\|}{B_R}
\le C\left(\|f\|+\|J_Ru\|\right).
\quad}
\tag{18}
$$

If $a_R$ is the squared mass in the inner set
$2R\le r\le3R$, $d\le D_*/2$, $|x|\le X/2$, then

$$
\|J_Ru\|\ge c\frac{\sqrt R}{B_R}\sqrt{a_R}-\|f\|,
$$

$$
\|(K-\lambda)((1-\chi_R)u)\|
\ge c\frac{\sqrt R}{B_R}\sqrt{a_R}-2\|f\|.
\tag{19}
$$

The second inequality follows from the exact complementary identity. In particular a small complementary $L^2$ norm may still carry the necessary large residual; (19) does not bound it by that norm.

Now let $u_j$ be normalized approximate eigenvectors with bounded real energies, $R_j\to\infty$, and use (4). Suppose $\liminf a_{R_j}>0$. Since $B_{R_j}\asymp D_{*,j}$, equations (17)–(19) imply

$$
\begin{aligned}
&N_{\rm d}(u_j)+\frac{D_{*,j}}{X_j}N_{\rm x}(u_j)
+\frac{D_{*,j}}{R_j}N_{\rm r}(u_j)\\
&\hspace{1cm}\ge c\sqrt{R_j}
-C D_{*,j}\|f_j\|
-C\left(D_{*,j}^{-1}+
\frac{D_{*,j}}{X_j^2}+\frac{D_{*,j}}{R_j^2}\right).
\end{aligned}
\tag{20}
$$

After division by $\sqrt{R_j}$, the last two terms tend to zero. For the residual term this uses $\beta<1/2$; for the largest scalar collar term it uses
$D_*/(X^2\sqrt R)=\varepsilon^{-2}R^{\beta-1}\to0$. Thus

$$
\boxed{\quad
N_{\rm d}(u_j)+\frac{D_{*,j}}{X_j}N_{\rm x}(u_j)
+\frac{D_{*,j}}{R_j}N_{\rm r}(u_j)
\ge c\sqrt{R_j}
\quad}
\tag{21}
$$

for large $j$. At least one of the three derivative scales must consequently occur:

$$
N_{\rm d}\gtrsim R^{1/2},\qquad
N_{\rm x}\gtrsim \varepsilon R^{3/4-\beta},\qquad
N_{\rm r}\gtrsim R^{3/2-\beta}.
\tag{22}
$$

For fixed $\beta>1/4$, every inner core of distance $O(R^{1/4})$ is eventually well inside $d<D_*/2$. Thus (21) transports its required localization derivative cost to the explicit outer collars. Those collars may still lie in another previously supported region; the statement is not a proof that all covered-region flux has been absorbed.

For the exterior version, choose a lower radial cutoff that is zero for $r\le R$ and one for $r\ge2R$, and transverse factors in $d^2/r^{2\beta}$ and $|x|^2/(\varepsilon^2r^{1/2})$. There is no upper radial cutoff. If $\mathcal A_{\rm d}$ and $\mathcal A_{\rm x}$ are the transverse collars and $\mathcal A$ also includes the lower radial collar, the same exact commutator obeys

$$
\begin{aligned}
\|[K,\chi_R]u\|\le C\bigl(&
\|1_{\mathcal A_{\rm d}}r^{-\beta}P_{N_z}D_zu\|
+\|1_{\mathcal A_{\rm x}}(\varepsilon r^{1/4})^{-1}D_xu\|\\
&+\|1_{\mathcal A}r^{-1}D_zu\|
+\|1_{\mathcal A}(r^{-2\beta}+\varepsilon^{-2}r^{-1/2}+r^{-2})u\|\bigr).
\end{aligned}
\tag{22a}
$$

The $r^{-1}$ term includes radial derivatives of the two variable transverse scales. Equation (14a) and the exact complementary identity now replace the residual factor in (19) by $cR^{1/2-\beta}$. For normalized approximate eigenvectors with positive inner core mass, the sum of the three weighted derivative terms in (22a) must be at least $cR^{1/2-\beta}$ for large $R$; its scalar term is negligible at that scale. Thus neither an internal distance collar nor an upper radial collar is needed for this exterior flux statement.

## Sharp logarithmic cutoff limitation

The accepted distance-shell estimate has local full-derivative coefficient proportional to $D+X$. This identifies the relevant scalar transition length. For any scalar cutoff $\vartheta$ changing from zero to one on $d\in[D_-,D_+]$,

$$
1\le\int_{D_-}^{D_+}|\vartheta'(d)|\,dd
\le\left[\sup_{d\in[D_-,D_+]}(d+X)|\vartheta'(d)|\right]
\log\frac{D_++X}{D_-+X}.
$$

Therefore

$$
\boxed{\quad
\sup_{d\in[D_-,D_+]}(d+X)|\vartheta'(d)|
\ge\left(\log\frac{D_++X}{D_-+X}\right)^{-1}.
\quad}
\tag{23}
$$

The bound is optimal up to arbitrarily small endpoint-smoothing losses: the unsmoothed minimizer is affine in $\log(d+X)$. For a quadratic partition $(\cos\theta,\sin\theta)$, the same calculation replaces the numerator one by $\pi/2$.

If $X\asymp D_+\asymp R^{1/4}$, the logarithm in (23) stays bounded even when $D_-\asymp R^{-1/2}$. Thus spreading the cutoff over a long interval in $\log d$ does not make its derivative cost asymptotically small at the full external tube width. If $X=o(D_+)$, the metric length can grow; that observation alone still does not supply a uniform estimate for a profile spanning all those scales.

Equation (23) is a limitation of direct scalar-cutoff absorption using the accepted derivative coefficient. It is not a no-go theorem for momentum-dependent partitions, a new positive commutator, or the operator itself. The successful step here is the smooth common form (5), which removes the internal interface before localization. The remaining exact costs are (17) and (21), including their possible characteristic high-momentum part. Small collar mass alone does not control them, and no global approximate-spectrum conclusion follows.
