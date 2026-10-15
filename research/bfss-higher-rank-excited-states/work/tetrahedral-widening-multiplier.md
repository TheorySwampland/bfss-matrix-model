# Tetrahedral widening multiplier

Date: 2026-10-16. Batch: 046. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new covariant widening-tube estimate for the actual 45-coordinate operator. Inputs are the tetrahedral geometry and complete polynomial bounds in [narrow cone residual gap](narrow-cone-residual-gap.md), the now global [isotropic harmonic-cubic classification](isotropic-harmonic-cubic.md), and the exact inherited covariance. The construction adapts the geometric mechanism of [perpendicular widening multiplier](perpendicular-widening-multiplier.md); no old coefficient or certificate is rerun.

## Result

Write the complete operator in the order $y=(c,a,x)$, $x=(s,b)$, as

$$
K=\frac12D^{\mathsf T}GD+V_4(c,a,x)+F(x),\qquad
G=\operatorname{diag}\left(-\mu I_7,-\frac{3\mu}{2}I_3,I_5,\frac12I_{30}\right),
\qquad F(x)=F_1(s)+F_r(b).
\tag{1}
$$

The fiber is the entire finite space $\operatorname{Hom}(V_{\lambda_0},\mathscr F)$. Test vectors obey the inherited compact-group covariance, conjugation sign and half-return condition. No Clifford eigenspace is selected.

Let $\mathcal C_c^\times$ be the nonzero cone of rescaled and rotated tetrahedral spin-three tensors. For $c$ in its fixed relative tubular neighborhood define

$$
\beta=\pi(c),\qquad z=c-\beta,\qquad r=|c|,\qquad
w=(a,x),\qquad \omega(r)=\varepsilon r^{1/4},
$$

$$
\mathcal T_{R,\varepsilon}
=\{r\ge R,\ |z|\le\omega(r),\ |w|\le\omega(r)\}.
\tag{2}
$$

For every finite $L$, there are $\varepsilon_0>0$, $R_0(L)$ and $c,C>0$ such that, for $0<\varepsilon\le\varepsilon_0$, $R\ge R_0(L)$ and real $|\lambda|\le L$,

$$
\boxed{\quad
\|(K-\lambda)u\|
\ge\frac{c}{\varepsilon R^{-1/4}+R^{-1}}\,\|u\|,
\qquad \operatorname{supp}u\subset\mathcal T_{R,\varepsilon}.
\quad}
\tag{3}
$$

This holds for every compact smooth vector in the specified physical domain, with no additional momentum restriction and no upper radial support cutoff. In fact, with $P_N$ the normal projection to the cone at $\beta$,

$$
E_\omega(u)=
\|r^{-1/2}P_ND_cu\|^2
+\|r^{1/2}zu\|^2
+\|\omega r^{-3/2}Du\|^2,
\tag{4}
$$

one has

$$
\boxed{\quad
E_\omega(u)^{1/2}
\le C(\varepsilon R^{-1/4}+R^{-1})\|(K-\lambda)u\|,
\qquad E_\omega(u)\ge2\|u\|^2.
\quad}
\tag{5}
$$

The derivative in the last term of (4) contains all 45 coordinates. These inequalities extend to the graph closure of the compact test domain with this support condition. They do not assert a reducing subspace or a global residual gap.

## Normal and orbit geometry

The cone has dimension four and a compact three-dimensional angular orbit with finite tetrahedral isotropy. At $\beta$, split the seven-dimensional spin-three space as

$$
\mathbb R^7=\mathbb R n\oplus O_\beta\oplus N_\beta,
\qquad n=\beta/|\beta|,
\qquad \dim O_\beta=\dim N_\beta=3.
\tag{6}
$$

Let $P_R,P_O,P_N$ denote the corresponding orthogonal projections. The nearest-point relation gives

$$
z\in N_\beta,\qquad
\nabla_c\frac{|z|^2}{2}=z,\qquad D_cz=(D_cz)^{\mathsf T}.
\tag{7}
$$

The projection $\pi$ is constant along a normal fiber, while the normal spaces are unchanged along a radial ray. Consequently

$$
D_cz|_{N_\beta}=I,\qquad D_cz(n)=0.
\tag{8}
$$

Symmetry in (7) now implies that $D_cz$ maps $O_\beta$ into itself. Uniformly on the relative tube,

$$
D_cz=P_N+P_OD_czP_O,
\qquad \|P_OD_czP_O\|\le C|z|/r,
\qquad \operatorname{div}_cz=3+O(|z|/r)\ge2.
\tag{9}
$$

Thus the curvature correction has only orbit inputs and outputs. This is a stronger geometric statement than an unrestricted $O(|z|/r)$ tensor bound.

For a fixed color generator $\xi$, differentiation of the exact physical covariance gives

$$
(\xi c)\cdot D_cu+(\xi w)\cdot D_wu=T_\xi u,
\tag{10}
$$

where $T_\xi$ is the finite fiber operator containing the Clifford and source-representation actions. The fields $\xi\beta$ have a uniform spanning estimate for $O_\beta$ on the compact link. Also

$$
\langle\xi z,\beta\rangle=-\langle z,\xi\beta\rangle=0.
$$

Hence the correction $\xi z$ contains no radial component. Solving (10) for the orbit derivative and absorbing its $O(\omega/r)$ orbit term yields the pointwise fiber-norm estimate

$$
\boxed{\quad
|P_OD_cu|
\le\frac C r\left[|u|+\omega(r)
\bigl(|P_ND_cu|+|D_wu|\bigr)\right].
\quad}
\tag{11}
$$

This uses only the color subgroup of the inherited compact covariance. It imposes no cutoff on radial or remaining derivatives.

## Signed multiplier

It is convenient to work with

$$
\widetilde K=-K,
\qquad \widetilde G=-G,
\qquad \widetilde V=-V_4,
\qquad \widetilde F=-F,
\qquad \widetilde\lambda=-\lambda.
$$

The $(c,a)$ kinetic block is now positive, and the $x=(s,b)$ block is negative. The residual norm is unchanged. Set

$$
h(r)=\frac{\omega(r)^2}{r^3},\qquad
v_c=\frac zr,\qquad v_a=0,\qquad v_x=-kh(r)x,
\qquad m=eh(r),
\qquad A=\frac12(v\cdot D+D\cdot v),
\tag{12}
$$

with constants $e>0$ and then $k>e$ chosen below. All fields can be extended smoothly using invariant cutoffs equal to one near the supported tube. Only their displayed values enter the estimate.

For

$$
(S_v)_{ij}=\frac12\sum_\ell
\left(\widetilde G_{i\ell}\partial_\ell v_j
+\widetilde G_{j\ell}\partial_\ell v_i\right),
\qquad \Delta_{\widetilde G}=\sum_{ij}\widetilde G_{ij}\partial_i\partial_j,
$$

the exact compact-domain identity is

$$
\begin{aligned}
\mathcal B_\lambda
:={}&i[\widetilde K,A]
+m(\widetilde K-\widetilde\lambda)
+(\widetilde K-\widetilde\lambda)m\\
={}&D^{\mathsf T}(S_v+m\widetilde G)D
-v\cdot\nabla\widetilde V+2m(\widetilde V-\widetilde\lambda)\\
&-v\cdot\nabla\widetilde F+2m\widetilde F
-\frac14\Delta_{\widetilde G}\operatorname{div}v
-\frac12\Delta_{\widetilde G}m.
\end{aligned}
\tag{13}
$$

## Covariant kinetic estimate

The $cc$ block in (13) is

$$
\frac\mu rD_cz
-\frac\mu{2r^3}(z\otimes c+c\otimes z)
+\mu eh(r)I_7.
\tag{14}
$$

The first term supplies $\mu P_N/r$. Its orbit error has absolute quadratic-form bound $C\omega r^{-2}|P_OD_cu|^2$. By (11), this is at most

$$
C\frac\omega{r^4}|u|^2
+C\frac{\omega^3}{r^4}
\bigl(|P_ND_cu|^2+|D_wu|^2\bigr)
\le Cr^{-3}|u|^2+Ch(r)|D_Hu|^2,
\tag{15}
$$

where $D_Hu=(P_ND_cu,D_wu)$ and $\omega/r$ is uniformly small. Keeping the factor $\omega/r$ in the last derivative coefficient also permits its absorption by a fixed choice of constants.

Because $z=P_Nz$ and $c=\beta+z$, Young's inequality absorbs the denominator term in (14) into a fixed fraction of $\mu|P_ND_cu|^2/r$, leaving at most

$$
C\frac{\omega^2}{r^3}
\bigl(|P_RD_cu|^2+|P_ND_cu|^2\bigr).
\tag{16}
$$

Choose $e$ sufficiently large to dominate (15)–(16). The $aa$ block is $eh(r)|\widetilde G_a|$, while the $xx$ block is $(k-e)h(r)|\widetilde G_x|$. Choose $k$ sufficiently larger than $e$ to absorb the remaining $x$-derivative error. The only new mixed block, between $c$ and $x$, has norm at most $Ck h(r)\omega/r$ because $|h'(r)|\le Ch(r)/r$. For small enough relative width it is absorbed by the positive $h(r)$ diagonal terms. Therefore, on the covariant domain,

$$
\boxed{\quad
\langle Du,(S_v+m\widetilde G)Du\rangle
\ge c_1\left(
\|r^{-1/2}P_ND_cu\|^2
+\|\omega r^{-3/2}Du\|^2\right)
-C\|r^{-3/2}u\|^2.
\quad}
\tag{17}
$$

This is a form estimate after using covariance. It is not a pointwise positivity claim for unrestricted orbit momenta.

## Scalar, Clifford and ordering term

The accepted pure-spin-three quartic satisfies

$$
V_c(c)=\frac92\|Q_0(c)\|^2,\qquad
z\cdot\nabla_cV_c(c)\ge ar^2|z|^2,\qquad
0\le V_c(c)\le Cr^2|z|^2
\tag{18}
$$

on the fixed relative tube. Its normal Hessian at a mass-one cone point is $24/5$ times the identity. Write $V_4=V_c+W$. Absence of a $c^3w$ term gives the complete bounds

$$
\begin{aligned}
|W|&\le C(r^2|w|^2+r|w|^3+|w|^4),\\
|\nabla_cW|&\le C(r|w|^2+|w|^3),\\
|\nabla_wW|&\le C(r^2|w|+r|w|^2+|w|^3).
\end{aligned}
\tag{19}
$$

These bounds include every mixed coefficient and allow arbitrary signs. In the scalar part of (13), the $c$ contribution is $z\cdot\nabla_cV_4/r$. Equations (18)–(19) and Young's inequality give

$$
\frac zr\cdot\nabla_cV_4
\ge \frac a2r|z|^2-C\frac{\omega^4}{r}.
$$

The $x$ multiplier and $2m\widetilde V$ have absolute adverse contribution at most $C\omega^4/r$, using $|w|,|z|\le\omega$ and $\omega/r\ll1$. Thus

$$
-v\cdot\nabla\widetilde V+2m\widetilde V
\ge c_2r|z|^2-C\frac{\omega^4}{r}.
\tag{20}
$$

Here the positive spin-one kinetic directions are controlled by $m$ even though $v_a=0$; no spin-one potential sign is needed in this estimate.

The full Clifford term has an especially simple exact expression. Since $F$ is linear in $x$ and independent of $c,a$,

$$
-v\cdot\nabla\widetilde F+2m\widetilde F
=-(k+2e)h(r)F(x),
\qquad
\bigl\|-v\cdot\nabla\widetilde F+2m\widetilde F\bigr\|
\le C\frac{\omega^3}{r^3}.
\tag{21}
$$

This bound holds on the whole fiber, including arbitrary entanglement with the configuration variables.

Homogeneity and the smooth compact-link geometry give

$$
\left|\frac14\Delta_{\widetilde G}\operatorname{div}v
+\frac12\Delta_{\widetilde G}m\right|
\le C(r^{-3}+\omega^2r^{-5}),
\qquad |2m\widetilde\lambda|\le C_L\omega^2r^{-3}.
\tag{22}
$$

For example, the $x$ part of $\operatorname{div}v$ is exactly $-35kh(r)$ and is independent of $x$. Every derivative of $h=\varepsilon^2r^{-5/2}$ costs one additional factor of $r^{-1}$.

Combining (17) and (20)–(22) gives

$$
\begin{aligned}
\langle u,\mathcal B_\lambda u\rangle
\ge{}&c_3E_\omega(u)\\
&-C\left(
\varepsilon^4+\varepsilon^3R^{-9/4}
+L\varepsilon^2R^{-5/2}+R^{-3}
\right)\|u\|^2.
\end{aligned}
\tag{23}
$$

The smaller term $\varepsilon^2R^{-9/2}$ from ordering has been absorbed into $CR^{-3}$ for $R\ge1$ and bounded $\varepsilon$.

## Uncertainty and residual

Integration by parts, (9) and $P_Nz=z$ imply

$$
2\|u\|^2
\le\int(\operatorname{div}_cz)|u|^2
\le2\|r^{1/2}zu\|\,\|r^{-1/2}P_ND_cu\|,
\qquad E_\omega(u)\ge2\|u\|^2.
\tag{24}
$$

The weights cancel in this uncertainty estimate. It requires no factorization of the profile. First choose $\varepsilon_0$ small and then $R_0(L)$ large. Equation (23) becomes

$$
\langle u,\mathcal B_\lambda u\rangle\ge c_4E_\omega(u).
\tag{25}
$$

The multiplier is controlled by the same form. Its $c$ part satisfies

$$
\|v_c\cdot D_cu\|
\le\sup_{r\ge R}\frac{\omega(r)}{\sqrt r}\,E_\omega(u)^{1/2}
=\varepsilon R^{-1/4}E_\omega(u)^{1/2}.
$$

The $x$ part costs at most $C\sup_{r\ge R}(\omega^2/r^{3/2})E_\omega(u)^{1/2}$, and the divergence and $m$ terms cost at most $CR^{-1}E_\omega(u)^{1/2}$. Hence

$$
\|Au\|+\|mu\|
\le C(\varepsilon R^{-1/4}+R^{-1})E_\omega(u)^{1/2}.
\tag{26}
$$

Since $\|(\widetilde K-\widetilde\lambda)u\|=\|(K-\lambda)u\|$, symmetry on compact test vectors gives

$$
|\langle u,\mathcal B_\lambda u\rangle|
\le2\|(K-\lambda)u\|(\|Au\|+\|mu\|).
$$

Equations (24)–(26) prove (3)–(5). The fields are equivariant under the compact action and inherited finite symmetries: the tetrahedral cone is invariant under $c\mapsto-c$, its nearest projection is equivariant, and every remaining block enters through its invariant norm or identity endomorphism. Thus the proof retains the actual physical domain throughout.

The same argument works for $\omega(r)=\varepsilon r^\alpha$, $0<\alpha\le1/4$, with denominator $\varepsilon R^{\alpha-1/2}+R^{-1}$. The remaining scalar error $\omega^4/r$ fixes the largest width established by this argument. No assertion for larger powers is made.

## Shell and localization

On a shell $R\le r\le4R$, replace $\omega(r)$ by a constant width $d\le\varepsilon_0R^{1/4}$. The proof gives

$$
E_d(u)^{1/2}
\le C\left(\frac d{\sqrt R}+\frac1R\right)\|(K-\lambda)u\|,
\qquad
E_d=\|r^{-1/2}P_ND_cu\|^2+\|r^{1/2}zu\|^2
+d^2\|r^{-3/2}Du\|^2.
\tag{27}
$$

When $d\sqrt R\ge1$, this implies the full graph estimate

$$
\boxed{\quad
\frac{\sqrt R}{d}\|u\|
+\frac1R\|Du\|
+\frac1d\|P_ND_cu\|
+\frac R d\|zu\|
\le C\|(K-\lambda)u\|.
\quad}
\tag{28}
$$

Choose invariant scalar cutoffs

$$
\chi_R(y)=\chi_{\rm r}(r/R)\chi_{\rm n}\left(
\frac{|z|^2+|w|^2}{d^2}\right),
\tag{29}
$$

where $\chi_{\rm r}$ is supported in $(1,4)$ and equals one on $[2,3]$, and $\chi_{\rm n}$ is supported in $[0,1)$ and equals one on $[0,1/4]$. Let $\mathcal A_R$ contain the derivative support of these cutoffs. Define

$$
D_Hu=(P_ND_cu,D_wu),\qquad D_Ru=n\cdot D_cu,
$$

$$
N_R=\|1_{\mathcal A_R}D_Hu\|,\qquad
T_R=\|1_{\mathcal A_R}D_Ru\|,\qquad
M_R=\|1_{\mathcal A_R}u\|.
\tag{30}
$$

The exact identities

$$
\nabla_c|z|^2=2z\in N_\beta,
\qquad
\nabla_cr=\frac{|\beta|}{r}n+\frac zr
$$

show that the cutoff gradient has no orbit component. Since $G_c$ is a scalar matrix, the same holds for its kinetic contraction. Scalar multiplication commutes with the complete potential and Clifford term, so

$$
J_Ru=[K,\chi_R]u
=-i(G\nabla\chi_R)\cdot Du-\frac12\Delta_G\chi_R\,u,
$$

$$
\boxed{\quad
\|J_Ru\|\le C\left[
\frac{N_R}{d}+\frac{T_R}{R}
+(d^{-2}+R^{-2})M_R\right].
\quad}
\tag{31}
$$

For $f=(K-\lambda)u$, apply (28) to $\chi_Ru$. The resulting localized graph bound has right side

$$
C\left[\|f\|+\frac{N_R}{d}+\frac{T_R}{R}
+(d^{-2}+R^{-2})M_R\right].
\tag{32}
$$

In particular, if $a_R$ is the squared mass in the inner set where $\chi_R=1$, then

$$
\|J_Ru\|\ge c\frac{\sqrt R}{d}\sqrt{a_R}-\|f\|,
$$

$$
\|(K-\lambda)((1-\chi_R)u)\|
\ge c\frac{\sqrt R}{d}\sqrt{a_R}-2\|f\|.
\tag{33}
$$

The second inequality uses the exact complementary identity
$(K-\lambda)((1-\chi_R)u)=(1-\chi_R)f-J_Ru$.

For a normalized approximate-eigenvector sequence with bounded real energies, take $R_j\to\infty$ and $d_j=\varepsilon R_j^\alpha$, $0<\alpha\le1/4$. Positive limiting mass in the inner tube forces

$$
N_{R_j}+\frac{d_j}{R_j}T_{R_j}\ge c\sqrt{R_j}
\tag{34}
$$

for sufficiently large $j$. Thus if the normal collar derivative is $o(\sqrt{R_j})$, the radial collar derivative must be at least of order $R_j^{3/2}/d_j$. At the endpoint these thresholds are $R_j^{1/2}$ and $\varepsilon^{-1}R_j^{5/4}$.

There is also an exterior version of (31): choose cutoffs in $r/R$ and $(|z|^2+|w|^2)/\omega(r)^2$. Their derivative cost is bounded by

$$
C\left(
\|1_{\mathcal A_R}\omega^{-1}D_Hu\|
+\|1_{\mathcal A_R}r^{-1}D_Ru\|
+\|1_{\mathcal A_R}(\omega^{-2}+r^{-2})u\|
\right).
\tag{35}
$$

Combining this with (3) replaces $\sqrt R/d$ in (33) by $(\varepsilon R^{-1/4}+R^{-1})^{-1}$. These are exact localization consequences of the supported theorem. Small exterior or collar $L^2$ mass alone does not control the derivatives in (31) or (35), so it does not give a global exclusion. All localization statements are first made on compact physical test vectors; passage to graph limits additionally requires convergence of the displayed collar terms.
