# Narrow cone residual gap

Date: 2026-10-14. Batch: 039. Status: a residual lower bound for the complete normal operator on an unbounded narrow tube, with arbitrary compact profiles and momenta; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The [weighted normal operator](weighted-quartic-core-operator.md) and the new [pure spin-three invariant](active-spin-three-quartic.md) are inputs. This is a new energy-localized multiplier argument, not an inference from the earlier fixed-support bound.

## Result

Let $\mathcal K_4$ be the complete 45-mode expression, including its full Clifford-valued linear term, on the inherited compact smooth equivariant domain. Write

$$
y=(c,w),\qquad w=(s,a,b),\qquad
G=\operatorname{diag}(-\mu I_7,G_w),
\qquad
G_w=\operatorname{diag}(I_5,-3\mu I_3/2,I_{30}/2).
\tag{1}
$$

Let $\mathcal C\subset\mathbb R_c^7$ be the four-dimensional cone of positive multiples and SO(3) rotations of the mass-one tetrahedral profile

$$
e=\frac1{\sqrt6}(E_{23}+E_{32},E_{31}+E_{13},E_{12}+E_{21}).
$$

For $c$ close to this cone, denote its nearest-point projection by $\pi(c)$, and set

$$
\rho=|c|,\qquad z=c-\pi(c),
\qquad
\mathcal U_{d,R}=
\{(c,w):\rho\ge R,\ |z|\le d,\ |w|\le d\}.
\tag{2}
$$

For each finite energy bound $L$, there exist $d_0>0$, $R_0(L)<\infty$, and $c_*>0$ such that, for $0<d\le d_0$, $R\ge R_0(L)$, and every real $|\lambda|\le L$,

$$
\boxed{\displaystyle
\|(\mathcal K_4-\lambda)u\|
\ge\frac{c_*}{\sqrt d+R^{-1}}\,\|u\|,
\qquad
u\in\mathcal D_{0,\chi},\quad
\operatorname{supp}u\subset\mathcal U_{d,R}.
}
\tag{3}
$$

All support conditions are conditions on actual compact test vectors in the full normal space. The radial support can cover arbitrarily many scales. No bound on derivatives or momentum is assumed. The argument applies before imposing covariance, so it also applies to the stated physical subspace.

Thus the continuous spectrum of the frozen transverse operator cannot be turned into a fixed-real-energy Weyl sequence while the actual profiles remain in a sufficiently narrow fixed-width tube around this cone. This improves the preceding fixed-profile tube obstruction: profiles may now vary, their radial support may grow without restriction, and their momenta may be arbitrarily large.

Equation (3) is a gap for this unbounded **channel**, not a global gap on all of $E$. Sequences leaving every such tube, or vectors whose mass is distributed among other channels, remain open.

## Scalar geometry

The accepted explicit invariant is

$$
V_c(c):=\mathcal V_4(c,0)
=\frac92\operatorname{Tr}Q_0(c)^2\ge0,
\qquad Q_{ij}=\operatorname{Tr}(C_iC_j).
\tag{4}
$$

At $c=re_g\in\mathcal C$, its Hessian vanishes on the four cone tangents and equals $24r^2/5$ on the three Euclidean normal directions. The cone has compact angular section SO(3)/$H$, with finite tetrahedral isotropy. It consequently has a smooth nearest-point projection on a fixed conic tubular neighborhood away from the vertex.

Let $P(c)$ denote the Euclidean normal projection at $\pi(c)$ and put $f_0(c)=|z|^2/2$. Uniformly in that conic neighborhood,

$$
\nabla_cf_0=z,\qquad
D_cz=P+O(|z|/\rho),\qquad
\operatorname{div}_c z=3+O(|z|/\rho),
\tag{5}
$$

and $Pz=z$. These identities are the derivative of the nearest-point map; their constants are uniform by homogeneity and compactness of the angular section. The function $f_0$ is homogeneous of degree two. Its derivatives of degree $j$ therefore have the corresponding uniform size $O(\rho^{2-j})$ on the conic neighborhood.

The nonzero normal Hessian gives constants $a,C>0$ such that, for $|z|/\rho$ sufficiently small,

$$
z\cdot\nabla_cV_c(c)\ge a\rho^2|z|^2,
\qquad
0\le V_c(c)\le C\rho^2|z|^2.
\tag{6}
$$

The relation between the nearest-point radius and $\rho$ changes these bounds only by fixed constants.

Write the rest of the actual scalar quartic as

$$
W(c,w)=\mathcal V_4(c,w)-V_c(c).
$$

There is no term of degree three in $c$ and degree one in $w$. For $s$, canonical conjugation excludes $c^3s$; for $a$, time reflection excludes $c^3a$; a single $b$ factor is excluded by Spin(6). Hence the complete homogeneous polynomial has the bounds

$$
|W|\le C(\rho^2|w|^2+\rho|w|^3+|w|^4),
$$

$$
|\nabla_cW|\le C(\rho|w|^2+|w|^3),
\qquad
|\nabla_wW|\le C(\rho^2|w|+\rho|w|^2+|w|^3).
\tag{7}
$$

These estimates include all mixed quartic coefficients and their signs. No positive sign is assumed for $W$.

The matrix term is exactly

$$
\mathcal F(c,w)=\mathcal F_1(s)+\mathcal F_r(b),
\qquad
\|\mathcal F(c,w)\|\le C_F|w|,
\tag{8}
$$

and is independent of $c$. Its finite fiber is retained throughout the proof.

## Energy-localized multiplier

Let $J_w=\operatorname{sign}(G_w)$. Choose constants $e_0>0$ and $d_1>e_0$ as specified below. On a neighborhood of the tube, define

$$
v_c=-\frac z\rho,
\qquad
v_w=\frac{d_1d}{\rho^2}J_ww,
\qquad
m(c)=-\frac{e_0d}{\rho^2},
$$

$$
A=\frac12(v\cdot D+D\cdot v).
\tag{9}
$$

The coefficients can be extended smoothly and boundedly to the whole space, using invariant cutoffs equal to one on a neighborhood of $\mathcal U_{d,R}$. All estimates below concern their displayed values on the support. Derivatives of the extension do not enter.

The new ingredient is the symmetric on-shell expression

$$
\mathcal B_\lambda
=i[\mathcal K_4,A]
+m(\mathcal K_4-\lambda)+(\mathcal K_4-\lambda)m.
\tag{10}
$$

The anticommutator corrects the unfavorable radial kinetic part of a bounded geometric multiplier. On an approximate eigenvector it is controlled by the same residual as the commutator. This is why a pointwise obstruction to globally positive first-order commutators, such as [the positive perpendicular-ray obstruction](quartic-escape-multiplier.md), does not rule out (10) on this channel.

For

$$
(S_v)_{ij}=\frac12\sum_k
\left(G_{ik}\partial_kv_j+G_{jk}\partial_kv_i\right),
\qquad \Delta_G=\sum_{ij}G_{ij}\partial_i\partial_j,
$$

the exact differential expression is

$$
\begin{aligned}
\mathcal B_\lambda={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla\mathcal V_4+2m(\mathcal V_4-\lambda)\\
&-v\cdot\nabla\mathcal F+2m\mathcal F
-\frac14\Delta_G\operatorname{div}v
-\frac12\Delta_Gm.
\end{aligned}
\tag{11}
$$

All matrix terms in (11) are bounded in norm below; none is discarded by projecting the fiber.

## Kinetic estimate

Put $n=c/\rho$. The $cc$ block of the kinetic tensor in (11) is exactly

$$
\frac\mu\rho D_cz
-\frac\mu{2\rho^2}(z\otimes n+n\otimes z)
+\frac{\mu e_0d}{\rho^2}I_7.
\tag{12}
$$

Using (5), choose $e_0$ larger than the fixed geometric error constant plus two. Then (12) is bounded below by fixed positive multiples of

$$
\rho^{-1}P+\frac d{\rho^2}I_7.
$$

The $ww$ block is

$$
\frac d{\rho^2}(d_1|G_w|-e_0G_w).
\tag{13}
$$

Choosing, for example, $d_1=e_0+1$ makes it positive definite with lower bound $c d\rho^{-2}I_{38}$. The mixed block has norm at most $C d|w|\rho^{-3}$. Its ratio to the geometric mean of the two small positive diagonal bounds is $O(d/\rho)$. Increasing $R_0$ makes this mixed block absorbable.

Thus there is a fixed $a_1>0$ such that

$$
S_v+mG\ge a_1\left[
\rho^{-1}\begin{pmatrix}P&0\\0&0\end{pmatrix}
+\frac d{\rho^2}I_{45}\right]
\quad\text{on }\mathcal U_{d,R}.
\tag{14}
$$

The second term controls all momenta, including the cone radial momentum and every positive and negative kinetic block. It is obtained from the actual signed matrix $G$, not by assuming that the kinetic form was positive.

## Potential and ordering estimate

The first term in $-v\cdot\nabla\mathcal V_4$ is

$$
\frac z\rho\cdot\nabla_cV_c
\ge a\rho|z|^2.
$$

By (7) and Young's inequality,

$$
\left|\frac z\rho\cdot\nabla_cW\right|
\le\frac a4\rho|z|^2+C\frac{d^4}{R}.
\tag{15}
$$

The $w$ part of the multiplier costs at most $C d^3$. The negative contribution $2mV_c$ is bounded by $C d|z|^2$ and is absorbed into $a\rho|z|^2$ for large $R$. The contribution $2mW$ also costs at most $C d^3$. For $|\lambda|\le L$, the energy term costs at most $C dL/R^2$.

The full matrix terms satisfy

$$
\|-v\cdot\nabla\mathcal F+2m\mathcal F\|
\le C\frac{d^2}{R^2}.
\tag{16}
$$

Here $v_c\cdot\nabla_c\mathcal F=0$ exactly by (8). The other terms follow from linearity; the fiber vector may be arbitrary or entangled with the normal variables.

Finally, $z/\rho$ is homogeneous of degree zero. On the fixed conic neighborhood,

$$
|\Delta_G\operatorname{div}v|+|\Delta_Gm|
\le C(R^{-3}+dR^{-4}).
\tag{17}
$$

The part of $\operatorname{div}v$ coming from $v_w$ is $d_1d\rho^{-2}\operatorname{tr}J_w$ and is independent of $w$, so no uncontrolled transverse derivative appears in (17).

Combining (11)–(17), for a unit test vector supported in the tube,

$$
\langle u,\mathcal B_\lambda u\rangle
\ge E(u)-C\left(
d^3+\frac{d^4}{R}
+\frac{d^2+dL}{R^2}+R^{-3}\right),
\tag{18}
$$

where, after reducing constants if needed,

$$
E(u)=a_1\|\rho^{-1/2}P D_cu\|^2
+a_1d\|\rho^{-1}Du\|^2
+a_2\|\rho^{1/2}z u\|^2,
\qquad a_2>0.
\tag{19}
$$

## Normal uncertainty and residual

Since $Pz=z$ and $\operatorname{div}z\ge2$ on the tube for large $R$, integration by parts gives

$$
1\le
\|\rho^{-1/2}P D_cu\|
\,\|\rho^{1/2}zu\|.
\tag{20}
$$

The weights cancel in this Cauchy–Schwarz estimate. It is valid for the full matrix-valued vector and requires no factorization into normal and tangential profiles. Consequently

$$
E(u)\ge 2\sqrt{a_1a_2}=:e_*>0.
\tag{21}
$$

Choose $d_0$ small enough and then $R_0(L)$ large enough that the error in (18) is at most $e_*/2$. It follows that

$$
\langle u,\mathcal B_\lambda u\rangle\ge\frac12E(u).
\tag{22}
$$

The multiplier itself is controlled by the same form. On the support,
$|v_c|\le d/\rho$, $|v_w|\le C d^2/\rho^2$, and
$|\operatorname{div}v|\le C/R$. Equations (19)–(21) therefore imply

$$
\|Au\|+\|mu\|
\le C(\sqrt d+R^{-1})\sqrt{E(u)}.
\tag{23}
$$

For example, the potentially large full $c$ derivative obeys
$\|(z/\rho)\cdot D_cu\|
\le d\|\rho^{-1}D_cu\|
\le C\sqrt d\sqrt{E(u)}$.
Thus large opposite-sign momenta cannot evade this estimate.

Let $\varepsilon=\|(\mathcal K_4-\lambda)u\|$. Symmetry on compact supports and (10) give

$$
|\langle u,\mathcal B_\lambda u\rangle|
\le2\varepsilon(\|Au\|+\|mu\|).
$$

Combining this with (21)–(23) proves

$$
\varepsilon\ge
\frac{\sqrt{e_*}}{4C(\sqrt d+R^{-1})},
$$

which is (3). No self-adjoint extension is used; every integration and commutator is on the inherited compact smooth domain.

The scalar fields can be chosen equivariant. The cone is SO(3)-invariant and is preserved by $c\mapsto-c$ because $-e$ is a proper rotation of $e$. Its distance and $\rho$ are invariant under the remaining stabilizer and half-return actions. The block sign matrix $J_w$ commutes with those actions. Thus $A$ and $m$ preserve the required covariance; in any event the estimate was proved on the larger unprojected finite-fiber test space.

## Consequence and boundary

For a fixed real $\lambda$, no normalized compact-profile sequence supported in $\mathcal U_{d,R_0}$ with sufficiently small fixed $d$ can have $(\mathcal K_4-\lambda)u_j\to0$. This permits profiles with radial support tending to infinity, arbitrarily many radial scales, unbounded normal momenta, and arbitrary allowed full-fiber entanglement. It directly blocks the attempt to use the frozen transverse continuum while staying inside this physical tube.

The [logarithmic hyperbolic-profile estimate](hyperbolic-profile-log-bound.md) supplies complementary information outside a strictly fixed-profile calculation: a frozen-$\mathcal Q$ residual $\eta$ requires an oscillator moment at least exponential in $1/\eta$. Its transfer to the full operator needs a remainder estimate. The present bound instead uses the full quartic expression and gives a channel obstruction without that transfer hypothesis.

This does not prove a global residual gap for $K_{\min,\chi}$. The contraction $(Gy)\cdot\nabla\mathcal V_4$ is sign-indefinite on the perpendicular block, and the channel complement has not been controlled. The theorem also does not turn a small exterior tail into a contradiction automatically: cutting an arbitrary candidate into this tube creates derivative commutators which would require their own estimate. The real approximate spectrum of the full minimal operator and the exact BFSS point-spectrum question remain unresolved.
