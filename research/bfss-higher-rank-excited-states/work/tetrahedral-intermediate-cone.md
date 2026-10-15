# Tetrahedral intermediate cone

Date: 2026-10-16. Batch: 046. Status: a supported full-operator estimate on distance shells approaching the tetrahedral cone; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [negative kinetic plane argument](negative-kinetic-plane-gap.md), [global tetrahedral classification](isotropic-harmonic-cubic.md), and accepted [full tetrahedral Hessian](active-spin-three-quartic.md) are inputs. No old coefficient certificate is rerun. The actual normal Hessian allows a single regular-zero multiplier to cover both potential signs uniformly as the angular distance shrinks.

## Result

Use the complete operator and mass-one coordinates

$$
\mathcal K_4=\frac12D_x^{\mathsf T}G_+D_x
-\frac12D_z^{\mathsf T}JD_z+\mathcal V_4(x,z)+\mathcal F(x),
\quad x=(s,b)\in\mathbb R^{35},\quad z=(c,a)\in\mathbb R^{10},
$$

$$
G_+=\operatorname{diag}(I_5,I_{30}/2),\qquad
J=\operatorname{diag}(\mu I_7,3\mu I_3/2),\qquad
\mathcal F=\mathcal F_1+\mathcal F_r.
\tag{1}
$$

Let $\mathcal Z=\mathcal C_c\times\{0\}$ be the closed tetrahedral cone in the $z$ plane, including its vertex, and put

$$
r=|z|,\qquad d=\operatorname{dist}(z,\mathcal Z).
\tag{2}
$$

For every $L<\infty$ there are $\epsilon,\eta,c,C>0$ and $R_0(L)$ with the following property. Suppose

$$
R\ge R_0,\qquad R^{-1/2}\le D\le\epsilon R,
\qquad 0<X\le\eta\sqrt{RD}.
\tag{3}
$$

Every compact smooth full-fiber vector supported in

$$
R\le r\le2R,\qquad D\le d\le2D,\qquad |x|\le X
\tag{4}
$$

satisfies, for real $|\lambda|\le L$,

$$
\boxed{
R^{-1}\|Du\|+D\|u\|
\le C\frac{D+X}{R}\|(\mathcal K_4-\lambda)u\|.
}
\tag{5}
$$

Here $D$ in the coefficient is the scalar distance-shell parameter, whereas $Du$ denotes all 45 derivatives. There is no momentum cutoff. In particular,

$$
\boxed{
\|(\mathcal K_4-\lambda)u\|
\ge c\frac{RD}{D+X}\|u\|
\ge c\sqrt{RD}\|u\|.
}
\tag{6}
$$

The constants absorb the fixed choices of $\epsilon$ and $\eta$. When $X\le C_0D$, the first bound in (6) improves to $c_{C_0}R\|u\|$. At $D\ge R^{1/4}$ the broad range $X\le\eta\sqrt{RD}$ gives a residual gap at least $cR^{5/8}$. Thus distance shells between the existing $r^{1/4}$ tube and a fixed angular neighborhood have a full-operator obstruction, even with a larger allowed displacement in the positive kinetic variables.

This is a statement for supported vectors. The exact collar cost below prevents an automatic conclusion for an arbitrary partitioned tail.

## Multiplier and kinetic tensor

Reverse the sign as in the negative-plane argument:

$$
H=-\mathcal K_4,\qquad e=-\lambda,\qquad
G=J\oplus(-G_+),\qquad
U=-\mathcal V_4=q(z)+U_{22}(z,x)+U_{04}(x),\quad q=-p,
\tag{7}
$$

and write $\Phi=-\mathcal F$. The subscripts in (7) give the separate degrees in $z,x$. Set

$$
v_z=-\frac{\nabla q}{r^4},\qquad
v_x=-\frac{2x}{r^2},\qquad m=\frac1{r^2},\qquad
A=\frac12(v\cdot D+D\cdot v).
\tag{8}
$$

For $\mathcal B_e=i[H,A]+m(H-e)+(H-e)m$, the exact identity is

$$
\begin{aligned}
\mathcal B_e={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla U+2m(U-e)\\
&-v\cdot\nabla\Phi+2m\Phi
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm.
\end{aligned}
\tag{9}
$$

At a unit tetrahedral point, the Hessian of $q$ is zero on the four cone tangents, $-24/5$ on the three spin-three shape directions, and $8/35$ on the three spin-one directions. These subspaces are invariant under $J$. Hence the $z$ block of $r^2(S_v+mG)$ at the cone has the following eigenvalues:

| Subspace | Eigenvalue |
| --- | ---: |
| Cone tangent | $\mu$ |
| Spin-three shape | $29\mu/5$ |
| Spin one | $81\mu/70$ |

The $x$ block is exactly $G_+$. The mixed kinetic block has norm at most $C|x|/r$ after multiplication by $r^2$. Uniform continuity on the compact critical link, followed by small choices of $\epsilon$ and $\eta$, therefore gives

$$
S_v+mG\ge c r^{-2}I_{45}
\tag{10}
$$

throughout (4). In this unnormalized multiplier, the mixed kinetic cost is $|x|/r$; this fact permits the larger bound $X\le\eta\sqrt{RD}$.

## Scalar positivity across both signs

Let $\beta$ be the nearest point of $\mathcal Z$ and write $w=z-\beta$. For the fixed small angular tube under consideration, the nearest-point projection is smooth and unique. Orthogonality to the radial cone tangent gives

$$
|w|=d,\qquad |\beta|^2=r^2-d^2.
\tag{11}
$$

Decompose $w=w_c+w_a$ into the three spin-three shape directions at $\beta$ and the active spin-one block. Taylor expansion, uniformly along the compact critical link, gives

$$
\begin{aligned}
\frac{|\nabla q|^2}{r^4}+\frac{2q}{r^2}
={}&\frac{456}{25}|w_c|^2
+\frac{344}{1225}|w_a|^2
+O\!\left(\frac dr\,d^2\right).
\end{aligned}
\tag{12}
$$

Indeed the two leading coefficients are $(24/5)^2-24/5$ and $(8/35)^2+8/35$. Both are positive. The required positivity uses the actual Hessian eigenvalues; Morse–Bott nondegeneracy alone would not establish it. After decreasing $\epsilon$, (12) is bounded below by $c d^2$ uniformly across the regular-zero set and both potential signs.

Separate Euler homogeneity gives the complete scalar contribution

$$
-v\cdot\nabla U+2mU
=\frac{|\nabla q|^2}{r^4}+\frac{2q}{r^2}
+\frac{\nabla q\cdot\nabla_zU_{22}}{r^4}
+\frac{6U_{22}+10U_{04}}{r^2}.
\tag{13}
$$

The full tetrahedral Hessian supplies a useful sign that a coarse quartic bound would lose:

$$
U_{22}(\beta,x)
=6\mu|\beta|^2\|s_{\mathrm{off}}(\beta)\|^2\ge0.
\tag{14}
$$

Here $s_{\mathrm{off}}(\beta)$ is the off-diagonal shear in a tetrahedral frame of $\beta$. Its squared norm is independent of the tetrahedral frame choice. The diagonal shear and all thirty $b$ coordinates have zero quadratic curvature in (14). No variable is removed from the operator.

Since $U_{22}$ is quadratic in each group and $|\nabla q|\le Cr^2d$, the remaining terms obey

$$
\left|U_{22}(z,x)-U_{22}(\beta,x)\right|
\le Crd|x|^2,
\qquad
\left|\frac{\nabla q\cdot\nabla_zU_{22}}{r^4}\right|
\le C\frac dr|x|^2.
\tag{15}
$$

Consequently (13) is at least

$$
c d^2-C\left(\frac dr|x|^2+\frac{|x|^4}{r^2}\right).
\tag{16}
$$

The condition $X\le\eta\sqrt{RD}$ makes the error at most $C(\eta^2+\eta^4)D^2$, which is absorbed by a fixed small choice of $\eta$. If one only uses $|U_{22}|\le Cr^2|x|^2$, the same calculation still works on the narrower region $|x|\le\eta d$.

The full matrix contribution in (9) is exactly $4\Phi(x)/r^2$, whose operator norm is at most $C X/R^2$. The energy term is bounded by $2L/R^2$, and the ordering term is $O(R^{-4})$. Under (3), their ratios to $D^2$ are bounded respectively by $C(RD)^{-3/2}$, $CL(RD)^{-2}$, and $C R^{-4}D^{-2}$, all tending to zero uniformly as $R$ increases. Thus

$$
\langle u,\mathcal B_eu\rangle
\ge c\left(R^{-2}\|Du\|^2+D^2\|u\|^2\right).
\tag{17}
$$

## Residual scale

Let $E(u)=R^{-2}\|Du\|^2+D^2\|u\|^2$. On the shell,

$$
|v|\le C\frac{D+X}{R^2},\qquad
|\operatorname{div}v|+|m|\le CR^{-2}.
\tag{18}
$$

It follows that

$$
\begin{aligned}
\|Au\|+\|mu\|
&\le C\left(\frac{D+X}{R}+\frac1{R^2D}\right)E(u)^{1/2}\\
&\le C\frac{D+X}{R}E(u)^{1/2}.
\end{aligned}
\tag{19}
$$

The last inequality uses $D\ge R^{-1/2}$. Symmetry on compact support gives

$$
|\langle u,\mathcal B_eu\rangle|
\le2\|(H-e)u\|\left(\|Au\|+\|mu\|\right).
\tag{20}
$$

Combining (17)–(20) proves (5) and (6). The lower distance restriction in (3) is only a convenient uniform regime for these estimates; the intermediate range $D\gtrsim R^{1/4}$ lies well inside it.

## Exact collar cost

For a scalar cutoff $\chi$ with transition region $\mathcal A$, the original operator has the exact commutator

$$
[\mathcal K_4,\chi]
=-i(G_{\mathcal K}\nabla\chi)\cdot D
-\frac12\Delta_{G_{\mathcal K}}\chi,
\qquad G_{\mathcal K}=G_+\oplus(-J).
\tag{21}
$$

Suppose the cutoff varies on the radial scale $R$, distance scale $D$, and positive-coordinate scale $X$. Set

$$
\Lambda_1=R^{-1}+D^{-1}+X^{-1},\qquad
\Lambda_2=R^{-2}+D^{-2}+X^{-2}.
\tag{22}
$$

For cutoffs between nested versions of (4), $|\nabla\chi|\le C\Lambda_1$ and $|D^2\chi|\le C\Lambda_2$. The curvature of the distance function costs at most $C/D$ on its collar, consistent with these bounds. Applying (5) to $\chi u$ yields

$$
\begin{aligned}
E(\chi u)^{1/2}
\le{}&C\frac{D+X}{R}\|\chi(\mathcal K_4-\lambda)u\|\\
&+C\frac{D+X}{R}
\left(\Lambda_1\|\mathbf1_{\mathcal A}Du\|
+\Lambda_2\|\mathbf1_{\mathcal A}u\|\right).
\end{aligned}
\tag{23}
$$

Relative to the derivative part of $E$ on the collar, the three first-order costs are

$$
\frac{D+X}{R},\qquad
\frac{D+X}{D},\qquad
\frac{D+X}{X}.
\tag{24}
$$

The radial cost tends to zero in a shrinking angular tube. The distance cost is of order one when $X\lesssim D$ and grows like $X/D$ in the enlarged tube. The positive-coordinate cost is also generally of order one. Thus the growing supported residual gap does not make a natural distance or coordinate partition harmless: the all-momentum derivative bound in (5) is $\|Du\|\le C(D+X)\|(\mathcal K_4-\lambda)u\|$, which exactly cancels the useful small scale of the corresponding cutoff. Small collar mass alone supplies no estimate for that derivative term.

Every support condition, vector field, and scalar weight above is invariant under the inherited configuration symmetries. The matrix term is retained on the complete Clifford fiber, so the proof applies in every actual inherited covariance sector. It extends to the graph closure of the supported compact test vectors. It does not choose a self-adjoint extension or assert a global partition estimate.
