# Negative kinetic plane gap

Date: 2026-10-16. Batch: 045. Status: a full 45-variable graph estimate near the negative kinetic plane, with explicit nonempty cones of both potential signs; pending independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The complete [weighted quartic operator](weighted-quartic-core-operator.md), the [perpendicular cone argument](perpendicular-cone-gap.md), and the new [active spin-one coefficient](active-spin-one-quartic.md) are inputs. No old coefficient certificate is rerun.

## Result

Write the actual normal operator as

$$
\mathcal K_4=\frac12D_x^{\mathsf T}G_+D_x
-\frac12D_z^{\mathsf T}JD_z+\mathcal V_4(x,z)+\mathcal F(x),
\qquad x=(s,b)\in\mathbb R^{35},\quad z=(c,a)\in\mathbb R^{10},
\tag{1}
$$

where

$$
G_+=\operatorname{diag}(I_5,I_{30}/2),\qquad
J=\operatorname{diag}(\mu I_7,3\mu I_3/2),\qquad
\mathcal F(x)=\mathcal F_1(s)+\mathcal F_r(b).
\tag{2}
$$

Let $p(z)=\mathcal V_4(0,z)$ and $r=|z|$. Fix $L<\infty$ and $\nu>0$. On either cone

$$
\Omega^{\pm}_{\nu,\delta,R}
=\{r\ge R,\quad \pm p(z)\ge\nu r^4,\quad |x|\le\delta r\},
\tag{3}
$$

there are $\delta_0(\nu)>0$, $R_0(\nu,L)<\infty$ and $C_\nu<\infty$ such that every compact smooth full-fiber vector supported in (3), with $0<\delta\le\delta_0$, $R\ge R_0$ and real $|\lambda|\le L$, satisfies

$$
\boxed{
\|r^{-1}Du\|+\|ru\|
\le C_\nu\|(\mathcal K_4-\lambda)u\|.
}
\tag{4}
$$

All 45 derivatives and the complete Clifford module occur in (4). There is no momentum cutoff or fixed-profile assumption. On the negative-potential cone $\Omega^-_{\nu,\delta,R}$ the stronger estimate holds:

$$
\boxed{
\|r^{-1}Du\|+\|ru\|
\le C_\nu(\delta+R^{-3})\|(\mathcal K_4-\lambda)u\|.
}
\tag{5}
$$

The same form of estimate as (4) holds in an angular neighborhood of every regular zero of $p$ on the unit sphere. Hence near this kinetic plane the only directions not covered by these configuration estimates are the critical zeros

$$
\mathcal Z_-=
\{z\ne0:p(z)=0,\ \nabla p(z)=0\}.
\tag{6}
$$

The new mixed coefficient further identifies (6) exactly as

$$
\mathcal Z_-=\{(c,a):c\ne0,\ a=0,\ Q_c=\|c\|^2I_3/3\}.
\tag{6a}
$$

Thus no direction with nonzero active spin-one component remains in the critical-zero obstruction. The companion [isotropic harmonic-cubic classification](isotropic-harmonic-cubic.md) proves globally that (6a) is exactly the tetrahedral cone with $a=0$, and supplies uniform shape and gradient bounds. The estimates leave the derivative cost of arbitrary angular localization explicit.

## Sign reversal and parity

Apply the energy-localized multiplier method to $H=-\mathcal K_4$, with energy $e=-\lambda$, positive kinetic variables $z$ and negative kinetic variables $x$. Then

$$
H=\frac12D_z^{\mathsf T}JD_z
-\frac12D_x^{\mathsf T}G_+D_x+U(z,x)+\Phi(x),
\qquad U=-\mathcal V_4,\quad \Phi=-\mathcal F.
\tag{7}
$$

The exact quartic parity already established in the perpendicular-cone calculation gives

$$
U(z,x)=U_{40}(z)+U_{22}(z,x)+U_{04}(x),
\qquad U_{40}=-p,
\tag{8}
$$

with $|U_{22}|\le C r^2|x|^2$ and $|U_{04}|\le C|x|^4$. The matrix term is now linear in the negative kinetic variables, a change that must be retained in the commutator.

For a real vector field $v$ and scalar $m$, set

$$
A=\frac12(v\cdot D+D\cdot v),\qquad
\mathcal B_e=i[H,A]+m(H-e)+(H-e)m.
\tag{9}
$$

With $G=J\oplus(-G_+)$, the exact identity is

$$
\begin{aligned}
\mathcal B_e={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla U+2m(U-e)\\
&-v\cdot\nabla\Phi+2m\Phi
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm,
\end{aligned}
\tag{10}
$$

where $(S_v)_{ij}=\tfrac12\sum_k(G_{ik}\partial_kv_j+G_{jk}\partial_kv_i)$ and $\Delta_G=\sum_{ij}G_{ij}\partial_i\partial_j$. Everything is first computed on compact smooth vectors supported away from $r=0$.

## Negative potential

When $p\le-\nu r^4$, choose

$$
v_z=0,\qquad v_x=-\frac{2x}{r^2},\qquad m=\frac1{r^2}.
\tag{11}
$$

The two diagonal blocks of $S_v+mG$ are exactly $J/r^2$ and $G_+/r^2$. The off-diagonal block is $2x\otimes(Jz)/r^4$, with norm at most $3\mu\delta/r^2$. Thus

$$
S_v+mG\ge\gamma r^{-2}I_{45}
\tag{12}
$$

for small fixed $\delta$, uniformly in every momentum direction. Separate Euler homogeneity gives

$$
-v\cdot\nabla U+2mU
=\frac{2U_{40}+6U_{22}+10U_{04}}{r^2}
\ge[2\nu-C(\delta^2+\delta^4)]r^2.
\tag{13}
$$

Since $\Phi$ depends on $x$, its exact coefficient is

$$
-v\cdot\nabla\Phi+2m\Phi
=\frac{4\Phi(x)}{r^2},\qquad
\left\|\frac{4\Phi(x)}{r^2}\right\|\le\frac{C\delta}{r}.
\tag{14}
$$

The energy contribution is bounded by $2L/r^2$. Here $\operatorname{div}v=-70/r^2$, and the ordering correction in (10) is exactly $17\Delta_Jr^{-2}=O(r^{-4})$. These lower-order terms are absorbed by (13) after increasing $R_0$. Consequently

$$
\langle u,\mathcal B_eu\rangle
\ge E(u):=\gamma\|r^{-1}Du\|^2+\nu\|ru\|^2.
\tag{15}
$$

The first-order coefficient of $A$ has norm at most $2\delta/r$, while its order-zero coefficient and $m$ are $O(r^{-2})$. Therefore

$$
\|Au\|+\|mu\|
\le C_\nu(\delta+R^{-3})\sqrt{E(u)}.
\tag{16}
$$

Symmetry on compact support gives

$$
|\langle u,\mathcal B_eu\rangle|
\le2\|(H-e)u\|(\|Au\|+\|mu\|).
\tag{17}
$$

Since $\|(H-e)u\|=\|(\mathcal K_4-\lambda)u\|$, equations (15)–(17) prove (5).

## Positive potential

When $p\ge\nu r^4$, so that $U_{40}\le-\nu r^4$, use

$$
v_z=\frac z{r^2},\qquad
v_x=-\frac{5x}{2r^2},\qquad
m=\frac3{2r^2}.
\tag{18}
$$

The positive kinetic block is

$$
\frac1{r^2}
\left[\frac52J-(Jn\otimes n+n\otimes Jn)\right],
\qquad n=z/r.
\tag{19}
$$

For this actual matrix $J$, whose eigenvalue ratio is $3/2$,

$$
\sqrt{(n^{\mathsf T}Jn)(n^{\mathsf T}J^{-1}n)}
\le\frac5{2\sqrt6}.
\tag{20}
$$

Cauchy–Schwarz in the $J$ metric therefore bounds (19) below by

$$
\mu\left(\frac52-\frac5{\sqrt6}\right)r^{-2}I_{10}>0.
\tag{21}
$$

The other diagonal block is $G_+/r^2$ and the mixed block is $(5/2)x\otimes(Jz)/r^4=O(\delta r^{-2})$. Thus the full kinetic lower bound (12) again holds for sufficiently small $\delta$. The exact scalar expression is

$$
-v\cdot\nabla U+2mU
=\frac{-U_{40}+6U_{22}+13U_{04}}{r^2}
\ge[\nu-C(\delta^2+\delta^4)]r^2.
\tag{22}
$$

The complete matrix term is now $11\Phi(x)/(2r^2)=O(\delta/r)$, the energy term is $O(L/r^2)$, and the ordering correction is $O(r^{-4})$. After absorption, the analogue of (15) holds with a positive constant in place of $\nu$. Here $|v|\le C/r$, so $\|Au\|+\|mu\|\le C_\nu\sqrt{E(u)}$. Equation (17) proves (4).

## Explicit direction

The new active spin-one calculation gives

$$
p(0,a)=-\frac4{75}|a|^4.
\tag{23}
$$

Every $0<\nu<4/75$ therefore admits one angular neighborhood of the entire unit active spin-one sphere on which (5) holds. Compactness of that sphere makes the neighborhood and constants uniform. In particular the spin-three component $c$ may be a fixed small fraction of $|a|$, and all 35 positive kinetic coordinates may be a fixed small fraction of $r$. This is an open cone in the full normal configuration space, not a lower-dimensional oscillator restriction.

The accepted pure-spin-three coefficient is

$$
p(c,0)=\frac92\|Q_{c,0}\|^2,\qquad
(Q_c)_{ij}=\sum_{k,l}c_{ikl}c_{jkl},\quad
Q_{c,0}=Q_c-\frac{\|c\|^2}{3}I_3.
\tag{24}
$$

For example, take the fully symmetric tracefree tensor with $c_{111}=1$, $c_{122}=c_{133}=-1/2$ and their symmetric permutations, and all other entries zero. Direct contraction gives

$$
\|c\|^2=\frac52,\qquad
Q_c=\operatorname{diag}(3/2,1/2,1/2),\qquad
p(c,0)=3=\frac{12}{25}\|c\|^4.
\tag{25}
$$

Thus the positive cone in (3) is nonempty as well. More generally every compact unit-sphere family with $\|Q_{c,0}\|$ bounded below has a uniform full-dimensional neighborhood covered by (4).

## Critical zero reduction

Time reflection excludes the odd mixed powers $c^3a$ and $ca^3$. The new [complete mixed coefficient](active-spin-one-quartic.md#spin-three-coupling) therefore gives the exact polynomial on the whole negative kinetic plane:

$$
p(c,a)=\frac92\|Q_{c,0}\|^2
+\frac4{35}\left(3a^{\mathsf T}Q_ca-2\|c\|^2|a|^2\right)
-\frac4{75}|a|^4.
\tag{25a}
$$

Its mass-one convention for $a$ is the one used in (1). The exact eigenvalue bound $Q_c\le(3/5)\|c\|^2I_3$ yields

$$
a\cdot\nabla_ap
\le-\frac8{175}\|c\|^2|a|^2-\frac{16}{75}|a|^4<0
\qquad(a\ne0).
\tag{25b}
$$

Every critical point of $p$ has $a=0$. At a critical zero the remaining nonnegative term in (25a) must vanish, giving $Q_{c,0}=0$. Conversely, the derivative of the squared norm $\|Q_{c,0}\|^2$ vanishes at every such zero, and the other terms have zero first derivative at $a=0$. This proves (6a) in both directions. The central spatial inversion and canonical conjugation also make the omitted $b$ and $s$ gradients zero there, so this is a critical subset of the complete scalar quartic.

The companion [global classification](isotropic-harmonic-cubic.md) identifies (6a) with the tetrahedral cone, extending the local uniqueness previously established in the [spin-three calculation](active-spin-three-quartic.md). The [narrow-cone estimate](narrow-cone-residual-gap.md) treats its supported quantum neighborhood while retaining all normal variables. The classification does not supply the localization control required to combine different supported estimates.

## Regular zero

Put $q(z)=-p(z)$. At a unit direction $n_0$ with $q(n_0)=0$ and $\nabla q(n_0)\ne0$, take

$$
v_z=-\frac{\nabla q(z)}{r^4},\qquad
v_x=-\frac{kx}{r^2},\qquad
m=\frac M{r^2},\qquad k=M+1.
\tag{26}
$$

Choose $M$ so large that the positive kinetic block $S_{v_z}+MJ/r^2$ is bounded below by $r^{-2}I_{10}$; this is possible because $r^2S_{v_z}$ is bounded on the unit sphere. The negative block is $(k-M)G_+/r^2=G_+/r^2$, and the mixed block is $O(k\delta r^{-2})$. Choose $\delta$ after $M$ and $k$. At $x=0$ the exact scalar expression is

$$
-v_z\cdot\nabla q+2mq
=r^2\left[|\nabla q(n)|^2+2Mq(n)\right].
\tag{27}
$$

For the fixed $M$, the bracket is strictly positive in an angular neighborhood of $n_0$. The same holds on the compact symmetry orbit of $n_0$ and an invariant neighborhood of that orbit. The mixed quartic contribution costs $C(\delta^2+\delta^4)r^2$. The complete matrix term is $(k+2M)\Phi(x)/r^2=O(\delta/r)$ and the ordering correction is $O(r^{-4})$. The preceding energy and graph argument therefore proves (4) on that neighborhood, including both signs of $p$.

## Localization and boundary

All cones, scalar vector fields and weights can be chosen invariant under the stabilizer, half-return, and conjugation operations. The estimates restrict to the actual inherited covariance sectors and extend to the graph closure of compact test vectors supported in the corresponding closed cone. They do not select a self-adjoint realization at infinity.

For a smooth cutoff $\chi_R$ between nested cones with $|\nabla\chi_R|\le C/r$ and $|D^2\chi_R|\le C/r^2$, let $\mathcal A_R$ be its transition region. The exact commutator for the original operator is

$$
[\mathcal K_4,\chi_R]
=-i(G_{\mathcal K}\nabla\chi_R)\cdot D
-\frac12\Delta_{G_{\mathcal K}}\chi_R,
\qquad G_{\mathcal K}=G_+\oplus(-J).
\tag{28}
$$

Applying (4) to $\chi_Ru$ gives

$$
\begin{aligned}
\|r\chi_Ru\|+\|r^{-1}D(\chi_Ru)\|
\le C\bigl(&\|(\mathcal K_4-\lambda)u\|\\
&+\|\mathbf1_{\mathcal A_R}r^{-1}Du\|
+R^{-2}\|\mathbf1_{\mathcal A_R}u\|\bigr).
\end{aligned}
\tag{29}
$$

Thus a small residual cannot carry a fixed positive mass at arbitrarily large radius in these cones unless a large weighted derivative crosses the collar. Small collar mass by itself does not control that term. Configurations with comparable $x$ and $z$, the critical zero set (6a), and unrestricted collar momentum remain outside this argument. The exact BFSS point-spectrum problem remains unresolved.
