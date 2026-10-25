# Binary static Born–Huang scalar

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read in full and the current batch-099 status inspected. This note completes the ordinary Born–Huang scalar from the first and second static Yukawa/gauge graphs. Its value is $348/m^5$, after all 36 child and canonical-center directions and positive normalization are included.

This is one specified part of the [scalar source inventory](binary-fifth-order-scalar-source.md). The ordinary pure-quartic cross, direct metric correction, gauge-momentum source, complementary quadratic kinetic return, higher geometric/density jet, Weyl lower terms and canonical force-frame scalar are excluded here. The new [exact script](binary-static-born-huang-scalar.py) and [output](binary-static-born-huang-scalar.json) load only the earlier color/gamma/one-fermion definitions and use small creation-state dictionaries. No previous coefficient calculation or full fast Fock representation is executed.

## Normalized static column

Use the globally plus-Yukawa convention and the complete neutral fiber. With $H_f=mh_0$, $R=Qh_0^{-1}Q$ and the quadratic section $P=I_0$, the unit-mass leading static graphs are

$$
Y=WP,\qquad X_1=-\frac12Y,\qquad
X_2=-RZ,\qquad Z=Q\left(G-\frac12W^2\right)P,
\qquad M_2=X_1^*X_1=48I.
\tag{1}
$$

The corresponding normalized column begins as $P+m^{-3/2}X_1+m^{-3}(X_2-PM_2/2)$. All derivatives below refer to the physical true-normal column before the mass-dependent rescaling. Let $d_a=m\nabla_aP$ and let $u_a$ be the coefficient of $m^{-5/2}$ in $\nabla_a(m^{-3/2}X_1)$. The ordinary kinetic scalar at order five is

$$
\mathcal B_a
=\left[\frac12u_a^*u_a
+\operatorname{Re}d_a^*\partial_aX_2
-24d_a^*d_a\right]_0.
\tag{2}
$$

Here $\partial_aX_2$ denotes the rescaled coefficient of the derivative of the physical second graph. The last term in (2) is the derivative of the positive-Gram factor. A derivative of $M_2$ multiplying $P$ has zero cross with $d_a$, since $P^*d_a=0$.

The [previous derivative source formula](binary-fifth-order-differential-source.md#calculable-mixed-normalization-term) gives

$$
u_a=\frac12RH'_aY-RW'_aP-RWd_a+\frac14[F_a,Y],
\tag{3}
$$

where $H'_a$ is the derivative of the actual quadratic excitation Hamiltonian, $W'_a$ the true-normal Yukawa derivative, and $F_a=\partial_aV_F$. The common force is zero for a center direction; it is retained for every child direction. The normal connection can be taken to vanish at the scalar point in a local Kato frame, but the first derivative of the normal subspace in $W'_a$ remains.

Differentiating the complementary second-graph equation gives, in scalar grade,

$$
\begin{aligned}
\operatorname{Re}d_a^*\partial_aX_2={}&
\frac12\operatorname{Re}d_a^*H'_aRZ
-\frac12\operatorname{Re}d_a^*G'_aP
-\frac12\operatorname{Re}d_a^*Gd_a\\
&+\frac14\operatorname{Re}d_a^*W'_aY
-\frac12\operatorname{Re}d_a^*Wu_a
+\frac12d_a^*d_aE_2,
\qquad E_2=-72I.
\end{aligned}
\tag{4}
$$

The neutral trace of the additional $[F_a,X_2]$ term is zero. Equations (2)–(4) retain the entire ordinary static-column derivative source; the common force cannot be omitted from (3).

## Scalar simplification

The [new frozen scalar contraction](binary-frozen-scalar-contraction.md#complete-contraction) determines the neutral-scalar connected source, and the gauge-square scalar is a constant fast operator:

$$
[Z]_0=-6(|z|^2-16)P,\qquad [G]_0=24I.
\tag{5}
$$

For the second identity, the neutral diagonal contraction of each $g_a^2$ is the square of a single linear fast-Majorana expression; its antisymmetric part vanishes. Thus the scalar contraction is independent of the fast state, not only its vacuum expectation. The $G'$ pairing in (4) vanishes: its longitudinal part has zero boson number and is orthogonal to the longitudinal two-boson derivative, while its transverse coefficient is zero.

There are four scalar covariance classes, with multiplicities $3,24,1,8$: longitudinal child, transverse child, longitudinal canonical center and transverse canonical center. Their accepted quadratic derivative norms are $2,2,6,6$. For a longitudinal direction write

$$
d_a=-\frac{\rho}{2}q_RP,
\qquad q_R=\sum_{I=1}^8z_I^{\mathsf T}Rz_I-4\operatorname{tr}R,
\qquad H'_a=\rho q_R
\quad\text{on the fast fermion vacuum}.
\tag{6}
$$

The child has $\rho^2=1/2$ and $R=J\operatorname{ad}(q)|_{\mathfrak f}/\rho$ with $\operatorname{tr}R^2=4$; the center has $\rho^2=3/2$ and $R=I_4$. Equation (5) and Gaussian integration then give

$$
\frac12\operatorname{Re}[d_a^*H'_aRZ]_0
=6\rho^2\operatorname{tr}R^2
=\begin{cases}12&\text{longitudinal child},\\36&\text{longitudinal center}.
\end{cases}
\tag{7}
$$

It vanishes in a transverse direction by boson number. The remaining new contractions are the norm of (3) and its $W'$ and $W$ pairings in (4).

## Exact small-source contraction

The code factors the direction scale $\rho$ and the external center-color factor $\sqrt3$ from each neutral column. The fast fermion creation/annihilation coefficients are Gaussian integers. Bosons are stored as unnormalized creation monomials, with their factorial norms retained. Multiplying the rescaled first derivative $u_a$ by 32 clears its denominators because the only inverse energies are two and four.

The implementation uses the actual matrices

$$
H'_a=\frac12\chi^{\mathsf T}
(\Gamma_a\otimes D_q)\chi
+\mathbf1_{a\parallel e}\sum_Iz_I^{\mathsf T}(JD_q)z_I,
\qquad
W'_{ia}=-\sum_{b,c}z_{ib}\,\chi^{\mathsf T}
(\Gamma_e\otimes(JD_q)_{cb}A_c)\eta
\tag{8}
$$

for transverse $i$; $W'$ is zero for a longitudinal variation. The neutral commutator in (3) acts by $[F,\eta]=-N\eta$, with $N=\Gamma_a\otimes\operatorname{ad}(q)|_{\mathfrak n_0}$. This fixes the sign of its contribution. No neutral state is selected.

The complete rows of (2)–(4) are:

| Term | Child longitudinal | Child transverse | Center longitudinal | Center transverse |
| --- | ---: | ---: | ---: | ---: |
| $[u^*u]_0/2$ | $70$ | $51$ | $234$ | $144$ |
| $\operatorname{Re}[d^*H'RZ]_0/2$ | $12$ | $0$ | $36$ | $0$ |
| $-\operatorname{Re}[d^*G'P]_0/2$ | $0$ | $0$ | $0$ | $0$ |
| $-\operatorname{Re}[d^*Gd]_0/2$ | $-24$ | $-24$ | $-72$ | $-72$ |
| $\operatorname{Re}[d^*W'Y]_0/4$ | $0$ | $1/2$ | $0$ | $9/2$ |
| $-\operatorname{Re}[d^*Wu]_0/2$ | $112$ | $185/2$ | $360$ | $567/2$ |
| $d^*dE_2/2$ | $-72$ | $-72$ | $-216$ | $-216$ |
| Positive-Gram derivative | $-48$ | $-48$ | $-144$ | $-144$ |
| Total per direction | $50$ | $0$ | $198$ | $0$ |

Therefore

$$
\boxed{V_{\mathrm{BH},WG}^{(5)}
=m^{-5}(3\cdot50+24\cdot0+198+8\cdot0)I
=\frac{348}{m^5}I.}
\tag{9}
$$

The canonical-center longitudinal second-graph cross also follows directly from (5): $[X_2]_0=3m^{-3}(|z|^2-16)P$. Differentiating this physical expression before freezing the rescaled coordinate gives $\operatorname{Re}d^*\partial X_2=108$, agreeing with the sum $36-72+360-216$ in that column. This is an algebraic check of the derivative placement, not a rerun of an earlier coefficient.

## Count-once boundary

Equation (9) is ordinary slow differentiation of the pointwise normalized $W/G$ static column. Adding the accepted ordinary pure-quartic cross $-315/(2m^5)$ gives $381/(2m^5)$ for those two specified ordinary Born–Huang sectors. This does not add the direct inverse-metric correction to the Born–Huang form, the mixed gauge-momentum source, the pure quadratic kinetic complementary return, or Weyl lower terms.

The fixed canonical force-frame scalar $66/m^5$ is also separate: it compares the sequential static/momentum reduction with the single positive-Gram graph. It must be counted once when the full scalar assembly is converted to that representative. A scalar leading geometric operator $S=sI$ leaves the ordinary second graph unchanged: its $-d^*Sd/2$ and $d^*d\,s/2$ terms in (4) cancel. Its higher physical jet still requires its own calculation.

The four exact contractions retain the actual child forces, true normal derivative and all center directions. They complete the defined ordinary static-graph sector without supplying the other geometric or differential terms in $c_0$. No compatibility value, improved remainder or spectral conclusion is inferred. The new source contraction awaits independent review.
