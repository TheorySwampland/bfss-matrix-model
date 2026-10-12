# SU(3) positive-threshold superspin exclusion

Date: 2026-10-12. Status: new actual eigencharge-orbit deduction, pending independent review. This extends the fixed-tail superspin nonbinding theorem to every positive-threshold tail. The key new input is an averaged regular-channel estimate that needs absence of the target superspin vacuum, rather than absence of every ordinary constituent's vacuum.

## Result

Fix a dominant tail $(m,r)$ on either Spin(9) lattice. Let $\kappa=(n,b,m,r)$, $n\ge b$, and retain the canonical signs $\chi$ for which the own exact positive-superspin threshold $\tau=\tau^W_{\kappa,\chi}$ is positive. Then for all sufficiently large $b$, uniformly in $n\ge b$ and those signs,

$$
\boxed{
\inf\sigma(H^{W,+}_{3,\kappa,\chi})=\tau,
\qquad
\sigma(H^{W,+}_{3,\kappa,\chi})\cap(-\infty,\tau)=\varnothing,
\qquad
\ker(H^{W,+}_{3,\kappa,\chi}-\tau)=0.
}
\tag{1}
$$

For $m>2$ this removes the earlier sufficient cutoff $m>6$. The additional positive boundary tails are $(2,1)$, $(2,2)$, $(3/2,3/2)$, and $(2,0)$ with $\chi=-(-1)^{n+b}$. Their coefficient is one neutral pair. The isolated label $\kappa=0,\chi=-1$ is a finite corner and is not a family with $b\to\infty$.

The sharp channel classification and its boundary coefficient are supplied by [the low-row superspin calculation](su3-low-superspin-zero-threshold.md); the $m>2$ coefficient is in [the fixed-tail superspin threshold](su3-fixed-tail-superspin-threshold.md). The ordinary core input is [the integral fixed-tail theorem](su3-fixed-tail-global-exclusion.md), [its half-integral extension](su3-half-integral-fixed-tail.md), and [the positive low-row extension](su3-low-row-analytic-extension.md). All statements concern the actual physical operators. No arbitrary-vector superspin radial form inequality is claimed.

## Selected core

Put $R=b^{2/3}$ and choose

$$
\lambda_*=(n,b,m+2,r),\qquad b\ge m+4.
\tag{2}
$$

The exact harmonic rule puts $V_{\lambda_*}$ in $44\otimes V_\kappa$ with multiplicity one. The dimension calculation in [selected core transfer](superspin-selected-core-transfer.md) depends only on $b\ge m+4$, and therefore gives

$$
2^{-16}\sum_Ic_I^*P^J_{\lambda_*}c_I
=a_\kappa I,
\qquad a_\kappa\ge1/1024
\tag{3}
$$

on the target superspin sector. Here $c_\alpha=Q_\alpha H^{-1/2}$ on positive spectral support.

For $m>2$, the selected ordinary and target superspin thresholds have the same signed leading coefficient, including the exceptional even integral $m,r=0$ sign. For the four boundary families, the selected ordinary tails are respectively $(4,1)$, $(4,2)$, $(7/2,3/2)$, and $(4,0)$ with the opposite saturated sign. Each is a positive ordinary one-pair tail. Thus in every family under consideration,

$$
\tau^J_{\lambda_*,\chi}=c_{m,r,\chi}R+o(R),
\qquad
\tau^W_{\kappa,\chi}-\tau^J_{\lambda_*,\chi}=o(R),
\qquad c_{m,r,\chi}>0.
\tag{4}
$$

Suppose $H\psi=E\psi$ is a nonzero target eigenvector with $0<E\le\tau$. Define $\zeta_I=c_I\psi$ and $\mathbb E_I=2^{-16}\sum_I$. Equation (3) makes some $P^J_{\lambda_*}\zeta_I$ nonzero. The selected ordinary global lower bound therefore implies

$$
E\ge\tau^J_{\lambda_*,\chi},\qquad E\asymp R.
\tag{5}
$$

In fact the first lower bound holds on the entire positive superspin restriction: average the ordinary form inequality $\Gamma H\Gamma\ge\tau^J_{\lambda_*,\chi}\Gamma$ over the Clifford words. Since they commute with $H$ and their average of $\Gamma$ is $a_\kappa I$, this gives $a_\kappa H\ge a_\kappa\tau^J_{\lambda_*,\chi}I$. Thus the zero edge is excluded without a separate boundary-sector zero-energy argument.

At every fixed $A<\infty$, the selected ordinary compact comparison is $H\ge\tau^J_{\lambda_*,\chi}+d_AR$ on $|X|\le2AR$. Invariant cutoffs preserve the full ordinary support of the charge orbit. For large $b$, that support has first row at least $n-2>0$, so no localized vector acquires a zero-mode singlet. This replaces the unnecessary condition that every constituent have third row greater than four in the earlier selected-core note.

For an invariant real core cutoff $\eta$, define $M_\eta=\mathbb E_I\|\eta\zeta_I\|^2$ and $D_\eta=\mathbb E_I(q_H[\eta\zeta_I]-E\|\eta\zeta_I\|^2)$. The exact selected-core identity gives, with $g=d_AR/2$,

$$
D_\eta\ge\frac{a_0g}{2+64g/E}M_\eta
\ge c_AR M_\eta.
\tag{6}
$$

This uses the nonnegative scalar localization defect of the unselected ordinary components, not a threshold bound for those components.

## Proper-channel exterior

On a pair tube at outer radius $L\ge AR$, let $f$ be a raw covariant scalar coefficient of the charge orbit. Its ordinary support is the finite set of constituents of $F\otimes V_\kappa$. Removing the outer $F$ changes angular coordinates by at most another two. Hence relative harmonics of degree $\ell\le b/2$ have actual internal second row at least $b/2-4$. The established uniform internal bound then gives an energy $G_b=cb^{4/3}$ on that low-harmonic part. For $\ell>b/2$, the center kinetic energy is at least $cb^2/L^2$.

The physical internal Hamiltonian is nonnegative on the entire raw support. Choosing fixed small $\beta>0$, put

$$
B_L=\beta b^2/L^2,\qquad \theta_L=B_L/G_b.
$$

The two harmonic ranges, which reduce $H_2$ and $T_y$, give

$$
q_s[f]\ge(1-\theta_L)q_2[f]+B_L\|f\|^2.
\tag{7}
$$

Let $\Pi$ be the exact target superspin/sign projector of the channel. Exact charge recoupling preserves $H_2$, and every admitted target internal energy is at least $\tau$. Since $H_2\ge0$ also on the complementary ordinary support,

$$
q_2[f]\ge\tau\|f\|^2-\tau\|(1-\Pi)f\|^2.
\tag{8}
$$

The angular bound (7) is applied before projection. No localization of $\Pi f$ is asserted. Since $\theta_L\tau/B_L=\tau/G_b=O(b^{-2/3})$, equations (7)--(8) yield

$$
q_s[f]\ge(\tau+B_L/2)\|f\|^2-\tau\|(1-\Pi)f\|^2.
\tag{9}
$$

Use the actual compact-fast embedding $J_L$, with $u_I=\eta_L\zeta_I=J_Lf_I+g_I$, $J_L^*g_I=0$. Uniform Clifford transfer bounds the averaged leakage in (9) by

$$
\mathbb E_I\|(1-\Pi)f_I\|^2
\le E^{-1}\sum_\alpha\mathbb E_I\|F_{\alpha,L}\zeta_I\|^2,
\qquad
F_{\alpha,L}=S_\alpha J_L^*\eta_L-J_L^*\eta_LQ_\alpha.
\tag{10}
$$

Here $\delta_E=\tau/E=O(1)$ by (5). A small relative difference between thresholds is unnecessary.

The [actual outer Schur estimate](su3-fixed-tail-outer-schur.md) with zero internal baseline gives $L_0\ge c_0L$ on the full complementary form. Its proof uses $q_2^{\rm ung}\ge0$ and retains every internal color and occupation; it does not require a high third row. Choose $A$ large so that $L_0-E\ge cL$ and $h_L=1+E/(cL)=O(1)$.

Write $t=\mathbb E_Iq_s[f_I]$, $n_0=\mathbb E_I\|f_I\|^2$, $D=\mathbb E_I(q_H[u_I]-E\|u_I\|^2)$, and $M=\mathbb E_I\|(L_0-E)^{1/2}(g_I-g_*(f_I))\|^2$. The exact restricted-input Schur square and actual charge defects from [superspin threshold gluing](superspin-threshold-gluing.md) give

$$
D\ge(1-a)t-En_0-c_0'n_0+M,
\quad a=O(L^{-3}),\quad c_0'=O(L^{-2}),
\tag{11}
$$

$$
\delta_E\sum_\alpha\mathbb E_I\|F_{\alpha,L}\zeta_I\|^2
\le\beta't+c_1'n_0+dM+C\delta_EJ^{\rm loc},
\quad
(\beta',c_1',d)=O(L^{-6},L^{-5},L^{-3}).
\tag{12}
$$

The constants are uniform over the full internal tube through $T_B+V_B\le q_2+C\varepsilon L$. Combining (9)--(12) retains a positive coefficient at least $cL^{-3}$ of $t$. Indeed the coefficient calculation with $\vartheta=1-2(a+\beta')$ gives $1-a-\vartheta-\vartheta\beta'\ge a+\beta'$. The scalar errors are absorbed because

$$
\frac{(a+\beta')E+c_0'+c_1'}{B_L}=O(b^{-2}),
\qquad L\ge AR.
\tag{13}
$$

Thus $D+C\delta_EJ^{\rm loc}\ge cL^{-3}t+cB_Ln_0+cM$. The minimizing-complement estimate is $\mathbb E_I\|g_I\|^2\le C(L^{-1}M+L^{-4}t+L^{-3}n_0)$. Since $B_L\le cL$ throughout this exterior, it recovers the full physical norm:

$$
D\ge c\frac{b^2}{L^2}\mathbb E_I\|u_I\|^2-CJ^{\rm loc},
\qquad
J^{\rm loc}\le C\mathbb E_I\int|\nabla\eta_L|^2|\zeta_I|^2.
\tag{14}
$$

## Regular-channel orbit estimate

The regular three-singleton scalar channel has no target superspin/sign whenever the own threshold is positive. The raw ordinary constituents can nevertheless have scalar vacua; they cannot simply be discarded individually. Use their common regular fast section and the full charge orbit instead.

On a fixed-shape regular annulus of radius $L$, write $v_I=\eta\zeta_I$, $f_I=J^*v_I$. Put $M_0=\mathbb E_I\|v_I\|^2$, $n_0=\mathbb E_I\|f_I\|^2$, and $D=\mathbb E_I(q_H[v_I]-E\|v_I\|^2)\ge0$. The actual regular extraction estimates in [the zero-edge proof](zero-superspin-edge.md#charge-dependent-extraction) give

$$
M_0-n_0\le C L^{-1}\bigl((E+1)M_0+D\bigr).
\tag{15}
$$

There is no internal perturbation in this chart. Its common regular extraction obeys, for every charge,

$$
\|S_\alpha J^*v-J^*Q_\alpha v\|
\le C\bigl(L^{-1}\|v\|+L^{-3/2}\|Q_\alpha v\|\bigr).
\tag{16}
$$

Apply finite Clifford transfer to $J^*\eta$. Since the exact target projector in the regular scalar channel is zero, the entire retained norm is label leakage. With $J^{\rm loc}=\sum_\alpha\mathbb E_I\|J^*[Q_\alpha,\eta]\zeta_I\|^2$, (16) gives

$$
n_0\le\frac CE\left[L^{-2}M_0+L^{-3}(EM_0+D)+J^{\rm loc}\right].
\tag{17}
$$

Equations (15)--(17) imply

$$
M_0\le C\left(\frac{E+1}{L}+\frac1{EL^2}+L^{-3}\right)M_0
+C\left(L^{-1}+\frac1{EL^3}\right)D+\frac CEJ^{\rm loc}.
\tag{18}
$$

Since $E\asymp R\to\infty$ and $L\ge AR$, choose $A$ once large enough to absorb the first coefficient. The coefficient of $D$ is at most $C/E$. Therefore

$$
\boxed{D\ge cE M_0-CJ^{\rm loc}.}
\tag{19}
$$

This is the missing regular-channel estimate. Its margin need only be of order $E$, not of order $L$. Both (17) and (19) are orbit statements; they avoid any commutation assertion for a physical position cutoff and exact superspin. All constants depend only on the fixed regular shape partition, not on the angular dimension.

## Gluing and scope

Join the core (6), pair collars (14), regular charts (19), and the noncommuting quartic gap at radius $AR$. For every orbit vector, the exact scalar IMS identity is

$$
\sum_a\bigl(q_H[\eta_a\zeta_I]-E\|\eta_a\zeta_I\|^2\bigr)
=\frac12\int\sum_a|\nabla\eta_a|^2|\zeta_I|^2.
\tag{20}
$$

The core margin is $c_AR$ with transition cost $O_A(R^{-2})$. The pair margin is $cb^2/L^2$, compared with $CL^{-2}$ for both ordinary IMS and the extra source terms. The regular margin is $cE\asymp R$, compared with $CL^{-2}$. The noncommuting margin grows quartically. For sufficiently large $b$, these margins absorb every cost uniformly to infinity. Averaging (20) leaves a strictly positive physical weight against the orbit mass bounded above by zero, a contradiction.

Finite bounded-overlap truncations and form closure justify the argument for actual eigenvectors. No spatial moment beyond square integrability is assumed. This excludes every positive eigenvalue through $\tau$. The established exact essential spectrum starts at $\tau$, and the averaged selected ordinary lower bound following (5) excludes the zero edge. Hence every subthreshold spectral point would have been a discrete positive eigenvalue; its exclusion proves (1).

The main extension is from ordinary-vacuum absence in every raw constituent to exact signed target-vacuum absence on the whole charge orbit. It includes all positive fixed-tail superspin families and keeps their own threshold, including the low boundary signs. It supplies no conclusion about embedded eigenvalues above that threshold and no numerical value for the finite starting row.
