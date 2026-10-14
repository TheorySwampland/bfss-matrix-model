# Quartic channel localization

Date: 2026-10-14. Batch: 040. The unit [ENTRY](../ENTRY.md) was reread fully. The full multiplier estimates in [perpendicular cone gap](perpendicular-cone-gap.md) are inputs. This note gives an all-radius supported-domain extension and quantitative localization consequences for either nonzero sign of the quartic potential near the positive kinetic plane. Every argument retains the full 45-coordinate, finite-Clifford differential expression on the compact smooth domain.

## Result

Write $y=(x,z)$ with $x=(s,b)\in\mathbb R^{35}$, $z=(c,a)\in\mathbb R^{10}$, and $r=|x|$. Use

$$
G_+=\operatorname{diag}(I_5,I_{30}/2),\qquad
G_-=-\operatorname{diag}(\mu I_7,3\mu I_3/2),
$$

$$
K=\frac12D^{\mathsf T}GD+V_{40}(x)+V_{22}(x,z)+V_{04}(z)+F(x).
\tag{1}
$$

Here the quartic decomposition, its coefficient bounds, and the linear full Clifford matrix $F$ are those of the input. Fix $\sigma\in\{-1,+1\}$ and a nonempty angular region, and define the closed cone

$$
\Gamma^\sigma_{\nu,d}=\{\sigma V_{40}(x)\ge\nu r^4,\quad |z|\le dr\}.
\tag{2}
$$

For sufficiently small $d>0$, and each $L<\infty$, there is $c_{\nu,d,L}>0$ such that

$$
\boxed{\quad
\|(K-\lambda)u\|\ge c_{\nu,d,L}\|u\|,
\quad |\lambda|\le L,\quad
u\in C_c^\infty,\quad \operatorname{supp}u\subset\Gamma^\sigma_{\nu,d}.
\quad}
\tag{3}
$$

This assertion holds separately for either sign, with constants chosen uniformly over the two signs when both regions are nonempty. There is no lower radial support restriction. The estimate extends to the graph closure of these supported test vectors in the minimal operator domain. It does not assert that the cone defines a reducing subspace. The constant is nonconstructive; the input's stronger exterior bound remains linear in the lower radius.

For arbitrary approximate eigenvectors extending outside the cone, localization instead gives an explicit alternative. Fixed mass deep inside the cone at radius $R$ forces both a cutoff commutator of size at least $cR$ and a complementary tail with residual norm at least $cR$. A tail small only in $L^2$ cannot be dropped.

## Regularized multiplier

Set $h=1+r^2$. For the negative-potential cone $\sigma=-1$, regularize the input multiplier by

$$
v_x=x/h,\qquad v_z=-5z/(2h),\qquad m=3/(2h),
\qquad A=\tfrac12(v\cdot D+D\cdot v).
\tag{4}
$$

The identity for $i[K,A]+m(K-\lambda)+(K-\lambda)m$ is the exact differential identity stated in the input. At $z=0$, its positive kinetic block is

$$
\frac1h\left[\frac52G_+
-\theta(G_+n\otimes n+n\otimes G_+n)\right],
\quad n=x/r,\quad \theta=r^2/h\in[0,1].
\tag{5}
$$

This is a convex combination of the strictly positive matrix at $\theta=1$ proved in the input and $(5/2)G_+$. The formula extends smoothly through $r=0$. The negative kinetic block is $|G_-|/h$. The mixed block is bounded by $Cd/h$ on (2). Shrinking $d$ therefore gives

$$
S_v+mG\ge c h^{-1}I_{45}.
\tag{6}
$$

The scalar expression is still exact:

$$
-v\cdot\nabla V+2mV
=\frac{-V_{40}+6V_{22}+13V_{04}}h
\ge c_\nu\frac{r^4}h.
\tag{7}
$$

The full matrix expression is $2F(x)/h$, bounded in operator norm. The energy term is bounded by $3L$. Also

$$
\operatorname{div}v=8/h+2/h^2,
\tag{8}
$$

so the scalar ordering correction is bounded everywhere.

For the positive-potential cone $\sigma=+1$, use the simpler regularized multiplier

$$
v_x=0,\qquad v_z=-2z/h,\qquad m=1/h.
$$

Its diagonal kinetic blocks are exactly $G_+/h$ and $|G_-|/h$. Its off-diagonal block is $2z\otimes(G_+x)/h^2$, bounded by $2d/h$ on (2). Thus (6) holds for this choice as well, after shrinking $d$. The exact scalar expression is

$$
-v\cdot\nabla V+2mV
=\frac{2V_{40}+6V_{22}+10V_{04}}h
\ge c_\nu\frac{r^4}h.
$$

Here again the full matrix term is $2F(x)/h$, and the energy term is bounded by $2L$. In this case $\operatorname{div}v=-20/h$ and the ordering correction is

$$
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm
=\frac92\Delta_G(h^{-1})
=-\frac{180}{h^2}+\frac{36x^{\mathsf T}G_+x}{h^3},
$$

which is bounded everywhere. Thus on either supported sign domain the corresponding multiplier satisfies

$$
\langle u,\mathcal B_\lambda u\rangle
\ge c\bigl(\|h^{-1/2}Du\|^2+\|ru\|^2\bigr)
-C_L\|u\|^2.
\tag{9}
$$

We used $r^4/h\ge r^2-1$. Since $|v|\le C h^{-1/2}$ on the cone and its divergence and $m$ are bounded, the residual pairing with $A$ and $m$ gives the graph estimate

$$
\boxed{\quad
\|h^{-1/2}Du\|+\|ru\|
\le C_L\bigl(\|(K-\lambda)u\|+\|u\|\bigr).
\quad}
\tag{10}
$$

No separate momentum assumption enters this estimate.

## Compactness and support geometry

For unit vectors supported in (2) with bounded residual and bounded real center, (10) gives tightness in configuration space: $|y|\le\sqrt{1+d^2}\,r$ on the cone and $\|ru\|$ is bounded. It also gives a uniform ordinary $H^1$ bound on each fixed ball. Local Rellich compactness plus tightness therefore gives a strongly convergent $L^2$ subsequence. This is compactness of the supported graph embedding, not compactness of the unrestricted operator's graph embedding.

The possible limit cannot solve $(K-\lambda)u=0$ unless it vanishes. Here is a support argument that does not require a compact limit support. Choose $d$ additionally so small that

$$
\frac12-\frac{3\mu}{2}d^2>0,
\qquad
4d^2<\mu(1-2d^2)^2,
\qquad d^2<\frac12.
\tag{11}
$$

Suppose a nonzero distributional solution has closed support $S\subset\{|z|\le d|x|\}$.

If $0\notin S$, take a nearest point $q=(x,z)\in S$ to zero. Its exterior-ball conormal is $q$, and

$$
q^{\mathsf T}Gq\ge
\left(\frac12-\frac{3\mu}{2}d^2\right)|x|^2>0.
\tag{12}
$$

If $0\in S$, take $p=(0,tb)$, where $t>0$ and $b$ is a unit negative-block vector, and a nearest point $q=(x,z)\in S$ to $p$. The point $p$ is outside the cone. Since zero is an admissible comparison point,

$$
|x|^2+|z-tb|^2\le t^2,
\qquad |z|\le d|x|.
$$

Indeed,

$$
|x|^2\le2t\,z\cdot b-|z|^2\le2td|x|,
\qquad
|z-tb|\ge t-|z|\ge t-d|x|.
$$

Thus $|x|\le2dt$ and $|z-tb|\ge(1-2d^2)t$. Hence the exterior-ball conormal $q-p$ obeys

$$
(q-p)^{\mathsf T}G(q-p)
\le[4d^2-\mu(1-2d^2)^2]t^2<0.
\tag{13}
$$

In either case there is a finite supporting exterior ball whose normal $\zeta$ is noncharacteristic. The principal normal matrix on the full finite Clifford fiber $\mathscr W$ is

$$
\frac12\zeta^{\mathsf T}G\zeta\,I_{\mathscr W},
$$

which is invertible by (12) or (13). Flattening the analytic sphere near its contact point therefore gives a finite analytic system solved for its second normal derivatives. The analytic Cauchy construction for the adjoint and the distributional duality uniqueness argument use the componentwise pairing and apply to this system; the analytic lower-order matrix $F$ does not change its normal invertibility. Distributional Holmgren uniqueness says that vanishing inside the exterior ball implies vanishing near the contact point, contradicting that this point belongs to the support. This is the same finite scalar-principal system justification used in [characteristic normal profile](characteristic-normal-profile.md#compactness-and-uniqueness); see the primary support theorem in [Hörmander, equations (1.2)–(1.4)](https://www.numdam.org/item/10.5802/aif.1371.pdf).

Now a hypothetical failure of (3) supplies a unit strongly convergent subsequence by (10), with a convergent real center. Its limit solves the equation distributionally, has support in (2), and has norm one. Equations (12)–(13) exclude it. This proves (3), also on the inherited equivariant domain.

More precisely, let $\mathcal D_{\Gamma}$ be the closure of the compact smooth vectors supported in (2), with any inherited equivariance imposed, in the norm $\|u\|+\|Ku\|$. Passing to a graph-convergent approximating sequence extends both (3) and (10) to $\mathcal D_{\Gamma}$. Its embedding into $L^2$ is compact by the same local compactness and tightness argument. This is a statement about a specified subdomain of the minimal operator; it makes no claim of invariance or reduction by the cone, and introduces no extension at infinity.

## Exact localization cost

Fix either sign $\sigma$ and choose nested invariant angular cones of that sign, with the outer cone satisfying its exterior graph estimate from the input. Let $0\le\chi_R\le1$ equal one on the inner cone for $r\ge2R$, vanish outside the outer cone or where $r\le R$, and satisfy

$$
|\nabla\chi_R|\le C/r,\qquad |D^2\chi_R|\le C/r^2.
\tag{14}
$$

Such cutoffs are smooth functions of $\sigma V_{40}(x)/r^4$, $|z|^2/r^2$, and $r/R$, extended by zero near $r=0$. Their radial/angular transition set is denoted $T_R$. For arbitrary compact full-fiber $u$ and $f=(K-\lambda)u$,

$$
J_Ru:=[K,\chi_R]u
=-i(G\nabla\chi_R)\cdot Du-\tfrac12\Delta_G\chi_R\,u.
\tag{15}
$$

The complete quartic and Clifford matrices commute with this scalar cutoff. Applying the exterior graph bound to $\chi_Ru$ gives

$$
\|r\chi_Ru\|+\|r^{-1}D(\chi_Ru)\|
\le C\bigl(\|f\|+\|J_Ru\|\bigr).
\tag{16}
$$

The differential expression for the actual localization cost is

$$
\|J_Ru\|
\le C\left(\|\mathbf1_{T_R}r^{-1}Du\|
+R^{-2}\|\mathbf1_{T_R}u\|\right).
\tag{17}
$$

In particular, writing $a_R$ for the squared mass in the inner cone beyond $2R$, one gets

$$
\|J_Ru\|\ge cR\sqrt{a_R}-\|f\|.
\tag{18}
$$

This lower bound does not assume that the remaining mass is small.

## Complementary graph tail

Let $w_R=(1-\chi_R)u$. The exact identity

$$
(K-\lambda)w_R=(1-\chi_R)f-J_Ru
\tag{19}
$$

and (18) imply

$$
\boxed{\quad
\|(K-\lambda)w_R\|
\ge cR\sqrt{a_R}-2\|f\|.
\quad}
\tag{20}
$$

Thus, if normalized actual approximate eigenvectors have $a_{R_j}\ge a>0$ and $R_j\to\infty$, their complementary tails necessarily have diverging residual norm, even when $\|w_{R_j}\|\to0$. If that tail norm is $\tau_j>0$, its normalized residual is at least

$$
\frac{c\sqrt a\,R_j-2\|f_j\|}{\tau_j}.
\tag{21}
$$

Equations (17)–(18) also require $\|\mathbf1_{T_{R_j}}r^{-1}Du_j\|\ge c'\sqrt a\,R_j-o(1)$. If the collar mass $b_j=\|\mathbf1_{T_{R_j}}u_j\|^2$ tends to zero, its derivative cost per unit collar mass satisfies

$$
\frac{\|\mathbf1_{T_{R_j}}r^{-1}Du_j\|^2}{b_j}
\ge\frac{c''aR_j^2}{b_j}
\tag{22}
$$

for sufficiently large $j$ whenever $b_j>0$. A zero collar mass makes the commutator zero and is incompatible with (18).

Consequently concentration in either fixed-sign channel is excluded under either of two concrete localization controls: a complementary graph residual $o(R_j)$, or collar derivative norm $o(R_j)$. A small $L^2$ tail alone supplies neither control. The large tail residual in (20) can cancel the large channel residual in the total vector; the estimate identifies that necessary cancellation rather than assuming it away.

All cutoffs preserve the compact stabilizer, conjugation, and half-return identifications. The inequalities were proved on arbitrary full-fiber vectors, so entanglement or a further covariance restriction cannot alter them. They do not combine into a global approximate-spectrum exclusion without control of the remaining angular region and the collar derivative.
