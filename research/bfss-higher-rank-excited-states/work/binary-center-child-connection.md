# Binary center child connection

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was read in full, together with the current batch-100 result and next-step item 2. The actual first child jet of the canonical-center momentum coefficient at order $m^{-5}$ has zero neutral Clifford-degree-two part:

$$
\boxed{[H_{\mathrm{eff}}]_{m^{-5}Bp_C,\,\mathrm{Cl}\,2}=0.}
\tag{1}
$$

This is a new full $64\times64$ neutral-matrix calculation. Its first static graph, second static graph and gauge-metric cross cancel; the two dynamical sources are separately zero. The accepted constant scalar and child-momentum coefficient are not recalculated. The new [script](binary-center-child-connection.py) and [exact output](binary-center-child-connection.json) retain every child, child–center and center neutral block.

## Actual source

Let $I_q$ be the quadratic fast section, $Q=1-I_qI_q^*$ and $H_f$ its positive excitation Hamiltonian. The static graphs retain the common neutral Yukawa on both sides:

$$
\mathscr S_BX=(H_f+V_F)X-XV_F,
\qquad
X_1=-\mathscr S_B^{-1}QV_YI_q,
\quad
X_2=-\mathscr S_B^{-1}Q(V_YX_1+V_gI_q).
\tag{2}
$$

For a canonical-center derivative $a$, put $D_a=\nabla_aI_q$. The normal derivative includes the actual Kato connection. The pointwise static connection is the center component of the [full connection source formula](binary-fifth-order-child-connection-source.md#pointwise-static-column):

$$
\begin{aligned}
\mathcal A_a^{\mathrm{stat}}={}&
-\frac i2\left(X_1^*\nabla_aX_1-(\nabla_aX_1)^*X_1\right)\\
&-i\left(X_2^*D_a-D_a^*X_2\right)
+I_q^*C_{g,a}X_1+X_1^*C_{g,a}I_q,
\qquad C_{g,a}=-2(\mathcal A_0S^{-1}g)_a.
\end{aligned}
\tag{3}
$$

The physical off-block Gauss generator $g$ acts on the entire fast and neutral Clifford module. The factor two in the mixed metric is retained. The desired coefficient is the first child jet of (3), including the mixed child/center derivative of $X_1$ and the first jets of the quadratic section, second graph, inverse orbit metric and normal embedding.

The new calculation reuses the finite Gaussian/Sylvester functions from [the complete child connection](binary-mixed-child-connection.md#physical-finite-jet). It supplies a center color for the momentum variation instead of a child color. Only function definitions are loaded; no previous fixture or coefficient solve runs. The bivariate coefficient algebra is

$$
\mathbb Q(\sqrt2,\sqrt3,i)[\varepsilon,\delta]/(\varepsilon^2,\delta^2),
\qquad b=\frac{m}{\sqrt{3/2}}eE_0+\varepsilon B+\delta p_CE_0.
\tag{4}
$$

The numerical jet is evaluated at $m=1$ and restored by homogeneity. Both $E_0$ and the child colors are trace-orthonormal, so the center derivative contains its actual factor $\sqrt{3/2}$. The moving true normal, magnetic Hessian, positive fast-fermion frame, neutral right Sylvester action and first normal connection are all present.

## Determining class

Fix one unit child color $q_3$. Color covariance determines the result for every child color from this choice because the coefficient is linear in $B$. At fixed $e$, spatial covariance and bilinearity reduce the ordered background/momentum pairs to five classes:

$$
\begin{array}{c|cc}
&B&p_C\\ \hline
ee&B_e=q_3&e\\
e\alpha&B_e=q_3&e_\alpha\\
\alpha e&B_\alpha=q_3&e\\
\alpha\alpha&B_\alpha=q_3&e_\alpha\\
\alpha\beta&B_\alpha=q_3&e_\beta,\quad\alpha\ne\beta.
\end{array}
\tag{5}
$$

Here $e_\alpha,e_\beta\perp e$. Same and unequal transverse indices determine all ordered transverse pairs by linearity and Spin(8) covariance; the other three rows cover every remaining coordinate pair. Thus zero full matrices in (5) imply zero for an arbitrary child tuple and arbitrary center momentum. This uses no neutral-state projection or postulated cancellation.

The actual nonzero intermediate matrices are symmetric child–center color blocks. Define

$$
S(q_3)=|q_3\rangle\langle E_0|+|E_0\rangle\langle q_3|,
\qquad \mathcal T_{ij}=i\Gamma_i\Gamma_j\otimes S(q_3).
\tag{6}
$$

The following table gives the matrix multiplying $\eta^T(\cdot)\eta$; no extra factor $1/2$ is implicit. Use $\mathcal T_{e\alpha}$ for the $e\alpha$ and $\alpha e$ rows, and $\mathcal T_{\alpha\beta}$ for the unequal-transverse row.

| Spatial class | First static graph | Second static graph | Gauge-metric cross | Total |
| --- | ---: | ---: | ---: | ---: |
| $ee$ | $0$ | $0$ | $0$ | $0$ |
| $e\alpha$ | $3$ | $3$ | $-6$ | $0$ |
| $\alpha e$ | $3/4$ | $3/4$ | $-3/2$ | $0$ |
| $\alpha\alpha$ | $0$ | $0$ | $0$ | $0$ |
| $\alpha\beta$ | $-3/4$ | $-3/4$ | $3/2$ | $0$ |

Every displayed zero is a zero complete $64\times64$ matrix. No additional child-adjoint, cross or center-only tensor remains. The structured output records every nonzero intermediate matrix entry, rather than only a projection onto (6).

## Common potential and canonical frame

The first common-$V_F$ momentum insertion vanishes through the real symmetric energy-weighted derivative metric, as established in [the source inventory](binary-fifth-order-child-connection-source.md#first-common-yukawa-insertion). That argument applies also to a mixed child/center pair of derivatives. This is needed because a child force can occur in a cross term with a center momentum before symmetrization.

At the leading scalar base, the second common insertion has no center-momentum part. The force $F_C=\partial_CV_F$ is zero, and the mixed weighted derivative metric obeys

$$
d_C^*R^3d_{B_a}=0,
\qquad d_a=m\nabla_aI_0.
\tag{7}
$$

Equation (7) follows from the orthogonality of the center and child color contractions; all $d_a$ have fast excitation energy two. It excludes a center momentum paired with a child force in the second insertion. Its first child metric jet is one additional inverse-mass order and is not an order-five $Bp_C$ source.

The canonical comparison also requires its actual center coefficient. It cannot be set to zero merely from $F_C=0$. The new script evaluates the center version of the [six-term force-frame formula](binary-neutral-force-frame.md#fixed-graph-comparison):

$$
\begin{aligned}
\kappa_a={}&\operatorname{Herm}(Z^*R^2d_a)
+\frac1{16}Y^*H'_aY
-\frac18\operatorname{Herm}(Y^*W'_aP)\\
&-\frac14\operatorname{Herm}(Y^*Wd_a)
+\frac1{16}\operatorname{Herm}(Y^*[F_a,Y])
+\frac i8(Y^*c_a-c_a^*Y).
\end{aligned}
\tag{8}
$$

For both a longitudinal and a transverse canonical-center direction, every one of the six neutral-degree-two matrices in (8) is exactly zero. Spin(8) covariance supplies all other transverse directions. Thus

$$
\boxed{[\kappa_C]_2=0,\qquad
-i[V_F,\kappa_C]p_C=0}
\tag{9}
$$

at the required order. Scalar components of the frame coefficient are outside (9) and cannot produce a neutral-bilinear commutator. Equations (7)–(9) supply the two zero dynamical columns independently of the static cancellation in the table.

## Exhaustion and scope

For this monomial, the first child jet of (3), the common-potential terms and the canonical comparison exhaust the source at order five. Purely scalar fast insertions have no neutral-bilinear pairing with the quadratic derivative at this order. Higher nonlinear static graphs, higher normal powers in the gauge metric and neutral-bilinear corrections to quadratic momentum coefficients begin later. The background common $V_F(B)$ is retained in the Sylvester jets in (2); it is not set to zero before differentiating. The first common insertion and the mixed-force possibility in the second were treated explicitly above.

The same count rules out neutral-degree-two quadratic-momentum coefficients through order five. The quadratic fast section and its derivative metric are neutral scalars. A first nonlinear correction needs either two Yukawa insertions or one gauge-square insertion; with the two derivative sources and massive inverses it starts at order $m^{-6}p^2$. In the direct metric compression, the scalar order-$m^{-3}p^2$ coefficient crossed with the first nonlinear graph norm also starts at order six. A common $V_F$ insertion in a normalized momentum return acts by a commutator and removes a momentum; it is not an additional degree-two $p^2$ coefficient.

There is likewise no neutral-degree-four term linear in momentum through order five. A static connection of that degree requires four Yukawa factors, two gauge factors, or their mixed equivalent. Its earliest graph products are $X_1^*\nabla X_3$ or $X_2^*\nabla X_2$, both of order $m^{-7}$; the gauge-metric cross with the third graph has the same order. Normalized common-potential returns use nested commutators of neutral bilinears, which stay bilinear. The order-five canonical comparison can produce a degree-four constant anticommutator, but its momentum partner is the bilinear commutator in (9), not a degree-four momentum term. These counts include center and child momentum slots and prevent an omitted higher-Clifford momentum coefficient from feeding (1) through ordering.

The exact run took 7.03 seconds and used matrices of size at most $64\times64$. All five new full-matrix totals vanish, including the child–center entries. The ordinary child connection, constant scalar, force residual and previous zero order-four center coefficient are accepted inputs and are not recalculated.

Equation (1) closes the specified first-child center-momentum Clifford coefficient in the fixed positive-Gram Cartesian representative. Its Weyl realization has no remaining ordering term because its complete coefficient is zero. This does not identify unrelated center or higher-momentum monomials, improve the full order-five remainder, or give a spectral conclusion. The new coefficient calculation and source completion await independent review.
