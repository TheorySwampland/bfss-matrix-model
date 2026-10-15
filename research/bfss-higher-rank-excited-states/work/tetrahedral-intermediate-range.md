# Tetrahedral intermediate range

Date: 2026-10-16. Batch: 046. The unit [ENTRY](../ENTRY.md) was reread fully. This note gives one supported estimate across a continuous range of distances from the tetrahedral cone. Inputs are the [complete negative-plane polynomial](active-spin-one-quartic.md#spin-three-coupling), its [global critical-set classification](isotropic-harmonic-cubic.md), and the [full scalar Hessian at the tetrahedral cone](active-spin-three-quartic.md). No old coefficient or certificate is rerun. The new multiplier argument awaits independent review.

## Result

Use the original full operator and variables

$$
K=\frac12D_x^{\mathsf T}G_+D_x-\frac12D_z^{\mathsf T}JD_z+V(x,z)+F(x),
\qquad x=(s,b)\in\mathbb R^{35},\quad z=(c,a)\in\mathbb R^{10},
$$

$$
G_+=I_5\oplus\tfrac12I_{30},\qquad
J=\mu I_7\oplus\tfrac{3\mu}{2}I_3,
\qquad F=F_1(s)+F_r(b).
\tag{1}
$$

Let $\mathcal Z=\mathcal C_c\times\{a=0\}$ be the closed tetrahedral critical cone in the negative-kinetic plane. Put

$$
r=|z|,\qquad d=\operatorname{dist}(z,\mathcal Z).
$$

Fix a bounded real energy interval $|\lambda|\le L$. There are $M\ge1$, $\delta_0>0$, $\eta_0>0$, and $R_0(L)$ such that, for $0<\delta\le\delta_0$, $0<\eta\le\eta_0$, every compact smooth full-fiber vector supported in

$$
\boxed{\quad
r\ge R\ge R_0(L),\qquad
Mr^{-1/2}\le d\le\delta r,\qquad
|x|\le\eta d
\quad}
\tag{2}
$$

satisfies

$$
\boxed{\quad
E(u)^{1/2}
\le C\left(\sqrt\delta+R^{-3/4}\right)\|(K-\lambda)u\|,
\qquad
E(u)=\|(rd)^{-1/2}Du\|^2+\|(rd)^{1/2}u\|^2.
\quad}
\tag{3}
$$

The constants are independent of the number of radial or distance scales met by the support. All 45 derivatives and the complete Clifford fiber are retained. No momentum condition, profile factorization, or decomposition into distance shells is imposed. The estimate holds before imposing the inherited covariance, and therefore on its physical sectors as well.

Since $rd\ge M\sqrt R$, (3) gives

$$
\|(K-\lambda)u\|
\ge\frac{cR^{1/4}}{\sqrt\delta+R^{-3/4}}\|u\|.
\tag{4}
$$

On the further restricted support $d\ge\varepsilon r^{1/4}$, with fixed $\varepsilon>0$, it gives the stronger gap

$$
\|(K-\lambda)u\|
\ge\frac{c\sqrt\varepsilon R^{5/8}}{\sqrt\delta+R^{-3/4}}\|u\|.
\tag{5}
$$

Thus (3) treats the whole interval from the lower distance in (2) to a fixed small angular distance. The condition $|x|\le\eta d$ is essential to this proof. The companion [distance-shell estimate](tetrahedral-intermediate-cone.md) allows the broader transverse width $|x|\lesssim\sqrt{rd}$ on a prescribed distance shell.

## Geometry and sign reversal

Work with $H=-K$, energy $e=-\lambda$, and

$$
H=\frac12D_z^{\mathsf T}JD_z-\frac12D_x^{\mathsf T}G_+D_x
+U(z,x)+\Phi(x),\qquad U=-V,\quad\Phi=-F.
\tag{6}
$$

Write $q(z)=U(z,0)$. The exact parity decomposition is

$$
U(z,x)=q(z)+U_{22}(z,x)+U_{04}(x),
\tag{7}
$$

where the indices denote the separate degrees in $z,x$. In particular $|U_{22}|\le Cr^2|x|^2$, $|\nabla_zU_{22}|\le Cr|x|^2$, and $|U_{04}|\le C|x|^4$.

For a sufficiently small fixed $\delta_0$, the nearest-point projection $\beta=\pi(z)\in\mathcal Z$ is smooth throughout $0<d\le\delta_0r$. Put

$$
\zeta=z-\beta=(\zeta_c,a),\qquad d=|\zeta|.
$$

The normal space has three spin-three shape directions and the three spin-one directions. The cone tangent has its radial direction and three compact-orbit directions. The positive kinetic tensor $J$ preserves this splitting and is scalar on each of the two normal blocks.

At a mass-one point of the cone the normal Hessian of $q=-p$ is

$$
H_0=-A I_{N_c}\oplus B I_a,
\qquad A=\frac{24}{5},\quad B=\frac8{35}.
\tag{8}
$$

It vanishes on the cone tangent. Uniform Taylor expansion on the compact critical link gives

$$
\begin{aligned}
q(z)&=\frac{|\beta|^2}{2}\langle\zeta,H_0\zeta\rangle+O(rd^3),\\
\nabla q(z)&=|\beta|^2H_0\zeta+O(rd^2),\\
D^2q(z)&=|\beta|^2H_0+O(rd).
\end{aligned}
\tag{9}
$$

Here $H_0$ is transported in the normal splitting at $\beta$. These estimates include the variation of that splitting. Orthogonality gives $|\beta|^2=r^2-d^2$ and $\nabla d=\zeta/d$.

## Distance-normalized multiplier

On a neighborhood of (2), define

$$
v_z=-\frac{\nabla q(z)}{r^3d},\qquad
v_x=-\frac{2x}{rd},\qquad
m=\frac1{rd},\qquad
\mathcal A=\frac12(v\cdot D+D\cdot v).
\tag{10}
$$

This multiplies the regular-zero field by $r/d$. Its derivatives must be included in the kinetic tensor; multiplying an already established scalar estimate by $r/d$ would not justify the argument.

Let $G=J\oplus(-G_+)$, and use the exact identity

$$
\begin{aligned}
\mathcal B_e
:={}&i[H,\mathcal A]+m(H-e)+(H-e)m\\
={}&D^{\mathsf T}(S_v+mG)D-v\cdot\nabla U+2m(U-e)\\
&-v\cdot\nabla\Phi+2m\Phi
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm.
\end{aligned}
\tag{11}
$$

All operations are on compact test vectors. Smooth invariant extensions outside a neighborhood of the support are permitted; their derivatives do not enter these support estimates.

## Full kinetic positivity

At leading order in $d/r$, the $z$ block of $(rd)(S_v+mG)$ is computed from

$$
v_z\simeq\frac{(A\zeta_c,-Ba)}{rd}.
$$

The cone-tangent block, after conjugation by $J^{-1/2}$, is the identity. Normal directions perpendicular to $\zeta_c$ or $a$ have eigenvalues $1+A$ and $1-B$, respectively. The only coupled block is spanned by those two normal vectors. Put

$$
\xi=\frac{|\zeta_c|}{d},\qquad \upsilon=\frac{|a|}{d},
\qquad\xi^2+\upsilon^2=1.
$$

Conjugation by $J^{-1/2}$ gives the exact leading two-dimensional matrix

$$
\boxed{\quad
\begin{pmatrix}
1+A\upsilon^2&-\dfrac{122\sqrt6}{105}\xi\upsilon\\
-\dfrac{122\sqrt6}{105}\xi\upsilon&1-B\xi^2
\end{pmatrix}.
\quad}
\tag{12}
$$

The coefficient in the off-diagonal entries uses the actual kinetic ratio $J_a/J_c=3/2$. With $t=\xi^2$, its determinant is

$$
\frac{29}{5}-\frac{10456}{735}t+\frac{1352}{147}t^2
\ge\frac{185737}{621075}>\frac14.
\tag{13}
$$

Its trace is at most $34/5$, so its smaller eigenvalue is at least $5/136$. These bounds include the endpoints where one of the two normal vectors vanishes.

Equation (9) and the nearest-cone geometry change this leading $z$ block by $O(d/r)$ after multiplication by $rd$ and conjugation by $J^{-1/2}$. Thus choosing $\delta_0$ small preserves strict positivity in every $z$ direction. No covariance estimate is needed for the orbit directions here.

The $xx$ block is exactly $G_+/(rd)$. Differentiating $v_x$ in $z$ creates a mixed block whose norm, relative to $(rd)^{-1}$, is $O(|x|/d)$. It is absorbed by taking $\eta_0$ small. Consequently

$$
\boxed{\quad S_v+mG\ge\frac{c_0}{rd}I_{45}\quad}
\tag{14}
$$

throughout (2). This is an unrestricted pointwise bound on the full kinetic tensor. In particular the mixed block explains why this multiplier does not automatically permit $|x|\sim\sqrt{rd}$ when $d/r\to0$.

## Scalar and lower-order term

At $x=0$, the exact scalar expression is

$$
-v_z\cdot\nabla q+2mq
=\frac{|\nabla q|^2}{r^3d}+\frac{2q}{rd}.
\tag{15}
$$

Using (8)–(9), its leading normal part is

$$
\frac r d\left[
\frac{456}{25}|\zeta_c|^2+
\frac{344}{1225}|a|^2\right],
\tag{16}
$$

with error $O(d^2)$. Both coefficients are positive, so (15) is bounded below by $c_1rd$ for $d/r$ sufficiently small, across both signs of $q$.

Separate homogeneity in (7) gives the remaining exact scalar contribution

$$
\frac6{rd}U_{22}+\frac{10}{rd}U_{04}
+\frac{\nabla q\cdot\nabla_zU_{22}}{r^3d}.
\tag{17}
$$

Its absolute value is bounded by

$$
C\left(\frac r d|x|^2+\frac{|x|^4}{rd}+|x|^2\right).
$$

For $|x|\le\eta d$ this is at most $C(\eta^2+\eta^4\delta^2)rd$ and is absorbed by the main scalar term. This argument does not require a favorable sign for a mixed quartic coefficient.

The complete linear Clifford term is retained exactly:

$$
-v\cdot\nabla\Phi+2m\Phi=\frac{4\Phi(x)}{rd},
\qquad
\left\|\frac{4\Phi(x)}{rd}\right\|\le\frac{C\eta}{r}.
\tag{18}
$$

The ordering and energy terms satisfy

$$
\left|\Delta_G\operatorname{div}v\right|+|\Delta_Gm|
\le\frac C{rd^3},\qquad
|2me|\le\frac{2L}{rd}.
\tag{19}
$$

Indeed $|D_z^jv_z|\le C/(rd^j)$ for $0\le j\le3$ in the stated angular tube. The $x$ contribution to the divergence is exactly $-70/(rd)$, and differentiating $m$ twice has the same bound in (19). Terms with extra factors of $r^{-1}$ are smaller because $d\le\delta r$.

Relative to the positive scalar weight $rd$, the three error bounds are

$$
\frac1{r^2d^4}\le M^{-4},\qquad
\frac L{r^2d^2}\le\frac L{M^2r},\qquad
\frac\eta{r^2d}\le\frac\eta{Mr^{3/2}}.
\tag{20}
$$

Choose $M$ large enough to absorb the first one, then $R_0(L)$ large enough for the others. Equations (11), (14), and (15)–(20) give

$$
\langle u,\mathcal B_eu\rangle\ge c_2E(u).
\tag{21}
$$

## Residual estimate

The multiplier coefficients obey $|v|\le C/r$ and $|\operatorname{div}v|+|m|\le C/(rd)$. Therefore

$$
\|v\cdot Du\|^2
\le C\int\frac1{r^2}|Du|^2
\le C\delta E(u).
$$

Since $rd\ge M\sqrt R$, the remaining terms obey

$$
\|(\operatorname{div}v)u\|+\|mu\|
\le C(M\sqrt R)^{-3/2}E(u)^{1/2}.
$$

Thus

$$
\|\mathcal Au\|+\|mu\|
\le C(\sqrt\delta+R^{-3/4})E(u)^{1/2}.
\tag{22}
$$

Symmetry on the compact domain gives

$$
|\langle u,\mathcal B_eu\rangle|
\le2\|(H-e)u\|(\|\mathcal Au\|+\|mu\|).
$$

Together with (21)–(22) and $\|(H-e)u\|=\|(K-\lambda)u\|$, this proves (3). The weighted derivative form passes to the graph closure of the supported test domain. No self-adjoint extension at infinity is selected.

## Localization and coverage

Let $\chi$ be an invariant smooth cutoff between nested versions of (2), and let $\mathcal A_\chi$ be its transition collar. It can be built from $r/R$, $d/(Mr^{-1/2})$, $d/r$, and $|x|/d$, using squared variables where appropriate. On its transition support one has $|\nabla\chi|\le C/d$ and $|D^2\chi|\le C/d^2$. The exact original-operator commutator is

$$
[K,\chi]
=-i(G_K\nabla\chi)\cdot D-\frac12\Delta_{G_K}\chi,
\qquad G_K=G_+\oplus(-J),
\tag{23}
$$

and hence

$$
\|[K,\chi]u\|
\le C\left(
\|\mathbf1_{\mathcal A_\chi}d^{-1}Du\|
+\|\mathbf1_{\mathcal A_\chi}d^{-2}u\|\right).
\tag{24}
$$

The potential and the complete Clifford multiplication term commute with $\chi$. Applying (3) to $\chi u$ retains (24) on its right-hand side. The exact complementary identity is $(K-\lambda)((1-\chi)u)=(1-\chi)(K-\lambda)u-[K,\chi]u$.

This estimate uses one multiplier throughout the intermediate range, so no artificial internal distance-shell commutators occur. Boundary localization remains a separate issue. On a shell $r\asymp R$, $d\asymp D$, the derivative term in (24) has size $(R/D)^{1/2}$ times the graph derivative weight, while the corresponding multiplier factor in (22) is $(D/R)^{1/2}$. Their product is of order one. Thus the estimate does not make a cutoff at distance scale $D$ automatically small.

The [widening tetrahedral tube](tetrahedral-widening-multiplier.md) covers the core with all transverse coordinates of size $\varepsilon r^{1/4}$; (3) covers the remaining distance interval under the stated $|x|\le\eta d$ condition. The [distance-shell theorem](tetrahedral-intermediate-cone.md) additionally covers wider transverse neighborhoods on a prescribed shell. These are actual full-operator supported bounds. A global conclusion for their union still requires control of the exact collar flux, and the full real approximate-point spectrum remains unresolved.
