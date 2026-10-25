# Binary first child connection slice

Date: 2026-10-25. Batch: 097. The [entry](../ENTRY.md) was reread in full and the current status inspected. This calculation determines eight coefficients of the actual order-$m^{-5}Bp_B$ neutral-bilinear connection in the single positive-Gram true Cartesian graph. The complete longitudinal slice is $J\cdot L_e/m^5$; the complete same-direction transverse slice is zero. Mixed longitudinal/transverse directions and unequal transverse indices remain uncomputed.

The matrices use the globally plus-Yukawa convention of the preceding fast calculations. The [sign-convention clarification](binary-yukawa-sign-convention.md) distinguishes it from the input convention and corrects the literal labels of the earlier seven-coordinate map. The connection results below are expressed with the physical color generator $J_c=-iy_c=\mathfrak f(E(e_c))$; they do not use the opposite sign for that generator.

## Complete connection source

The [new source inventory](binary-fifth-order-child-connection-source.md) identifies the required coefficient before physical Gauss reorganization. Write $I_q$ for the exact quadratic vacuum, $X$ for its first Yukawa Sylvester graph and $Z$ for its complementary second Yukawa/gauge graph. Let $D_a=\nabla_aI_q$ and $C_{g,a}=-2(\mathcal A_0S^{-1}g)_a$ be the actual mixed gauge-metric source. The static part is the first child jet of

$$
\mathcal A^{\mathrm{stat}}_a
=-\frac i2\bigl(X^*\nabla_aX-(\nabla_aX)^*X\bigr)
-i\bigl(Z^*D_a-D_a^*Z\bigr)
+I_q^*C_{g,a}X+X^*C_{g,a}I_q.
\tag{1}
$$

The covariant derivative acts on the complete graph: $\nabla_a=\partial_a-(\omega_a y)\cdot\partial_y$. The normal rotation annihilates the isotropic bare Gaussian at the scalar point, but its first child jet acts nontrivially on $X$ and contributes at the order under consideration.

Two dynamical terms must be added. The second common-Yukawa insertion in the leading momentum graph gives

$$
-\frac{i}{8m^5}\sum_a\{p_a,[V_F,F_a]\},
\qquad F_a=\partial_{B_a}V_F.
\tag{2}
$$

Its Weyl momentum coefficient is $-i[V_F,F_a]/(4m^5)$. The single-insertion antisymmetric weighted metric vanishes by the exact two-direction real structure in the source inventory. Finally the [established canonical graph conversion](binary-neutral-force-frame.md) adds $-i[V_F,\kappa_a]p_a/m^5$, with $\kappa_e=F_e/4$ and $\kappa_\perp=5F_\perp/16$. These terms are actual normalization contributions, not coefficients chosen from a stress comparison.

## Finite static jet

The [longitudinal script](binary-longitudinal-connection.py) uses the fixed normal plane and fixed fast fermion projection on $B_i=h\delta_{ie}$. The [transverse script](binary-transverse-connection.py) uses finite bivariate jets on $B_1=h$, with the second variable giving the momentum direction $p_1=u$. It retains the exact Kato normal frame $T$, magnetic Hessian and frequency $\Omega$, and the real orthogonal fast-fermion Kato frame $O$. No preceding coefficient calculation is executed.

In the moving fermion frame, put $C=(I+D_0)/2$ and let $K_\mu$ be the true-normal Yukawa matrix. The first graph is represented by its Gaussian-linear coefficients $Z_\mu$:

$$
X=-\sum_\mu y_\mu\chi^TZ_\mu\eta\,I_q,
\qquad
\sum_\nu\Omega_{\mu\nu}Z_\nu
+E_fZ_\mu-Z_\mu N=K_\mu,
\qquad E_f=O^T|D|O.
\tag{3}
$$

Here $N$ is the complete neutral one-particle Yukawa matrix. At the scalar point the operator on the left is $2I$. Its ordinary bivariate inverse therefore gives $Z$ through the mixed child derivative using finite matrix products. The coefficient $\nabla_pZ$ includes both the derivative of $Z$ and the action of the normal connection. The first graph also has the fermion-frame contribution $Z^*C(O^T\partial_pO)CZ$.

For the second graph, only the two-boson and two-fast-fermion sectors pair with $D_p$. The bosonic Gaussian derivative uses $A_p=\partial_p\Omega+[\omega_p,\Omega]$. If $c=\Omega^{-1}/2$ and $t_p=O^T\partial_pO$, their source pairings reduce to

$$
\begin{aligned}
M_{\mathrm b}
&=-\sum_{\mu,\nu}(cA_pc)_{\mu\nu}
(K_\mu^TCZ_\nu)^*,\\
M_{\mathrm f}
&=\sum_{\mu,\nu}c_{\mu\nu}Z_\mu^*Ct_pC^TK_\nu
-\frac12\sum_{a,b}(S^{-1})_{ab}G_a^*Ct_pC^TG_b.
\end{aligned}
\tag{4}
$$

The $G_a$ are the moving fast gauge matrices. These formulas retain the second gauge-square graph. If $M_0$ and $M_1$ are the scalar and first-child terms of $M_{\mathrm b}+M_{\mathrm f}$, and $M_E$ is the scalar source pairing with the first perturbation of the two-excitation energy applied to $D_p$, then

$$
[Z^*D_p]_{B^1}
=-\frac12M_1+\frac14M_E+\frac14[M_0,N_B].
\tag{5}
$$

The factors $1/2$ and $1/4$ are the actual two-excitation inverse and its first perturbation. Equation (5) also retains the neutral Sylvester commutator. The script evaluates the metric cross in (1) from the first jets of $S^{-1}$, $\mathcal A_0$, $T$, $O$ and $Z_\mu$.

The resulting matrices are compared with the four complete same-spatial-direction bilinears: $J\cdot(h\times u)$, its $\Gamma_e$-weighted child analogue, and the two child–center cross tensors with spin matrices $I$ and $\Gamma_e$. Full $64\times64$ matrix residuals vanish exactly in rational and algebraic arithmetic.

## Actual longitudinal value

Take $h=q_3$ and $u=q_1$, with trace-orthonormal Pauli colors. Color covariance and bilinearity extend the result to arbitrary $h,u$. The normal plane is fixed and $Y_e=0$, so the actual gauge-metric momentum source vanishes on this slice.

The [exact longitudinal record](binary-longitudinal-connection.json) is

| Contribution | Coefficient of $m^{-5}J\cdot(h\times u)$ |
| --- | ---: |
| First static graph | $1$ |
| Second static graph | $-1$ |
| Gauge-metric cross | $0$ |
| Second common-Yukawa insertion | $1/2$ |
| Canonical force-frame conversion | $1/2$ |
| Total | $1$ |

The other three same-direction bilinears are zero in every row. Thus

$$
\boxed{
\mathcal A^{(5)}(B,p_B)
=\frac1{m^5}J\cdot(h\times u)
\quad\text{when }B_i=h\delta_{ie},\ p_i=u\delta_{ie}.
}
\tag{6}
$$

This result includes the two dynamical terms in (2) and the canonical graph conversion. The cancellation of the static Berry graphs alone would give an incomplete answer.

## Actual transverse value

Now let only one transverse spatial direction be present, $B_1=h$, $p_1=u$. The normal plane moves, so its connection and the gauge-metric cross are both retained. The [exact transverse record](binary-transverse-connection.json) gives

| Contribution | Coefficient of $m^{-5}J\cdot(h\times u)$ |
| --- | ---: |
| First static graph | $1$ |
| Second static graph | $-5/8$ |
| Gauge-metric cross | $-3/2$ |
| Static geometric sum | $-9/8$ |
| Second common-Yukawa insertion | $1/2$ |
| Canonical force-frame conversion | $5/8$ |
| Total | $0$ |

The other three allowed same-direction bilinears again vanish exactly. Hence

$$
\boxed{
\mathcal A^{(5)}(B,p_B)=0
\quad\text{when }B_1=h,\ p_1=u,\ B_i=p_i=0\ (i\ne1).
}
\tag{7}
$$

This is a cancellation among independently retained physical sources. No supersymmetry or nonrenormalization assertion is used to assign its value.

## Determined coefficient and remaining gap

In the [complete twenty-eight-element connection class](binary-linear-connection-basis.md), equations (6)–(7) determine eight coefficients:

$$
\boxed{
c_{\mathrm{child},L_e,I}=1,
\qquad
c_{\mathrm{child},L_e,\Gamma_e}
=c_{\mathrm{child},L_\perp,I}
=c_{\mathrm{child},L_\perp,\Gamma_e}
=c_{\mathrm{cross},L_e,I}
=c_{\mathrm{cross},L_e,\Gamma_e}
=c_{\mathrm{cross},L_\perp,I}
=c_{\mathrm{cross},L_\perp,\Gamma_e}=0.
}
\tag{8}
$$

The twenty tensors involving mixed longitudinal/transverse directions or unequal transverse indices remain uncomputed. The two complete slices agree with the corresponding ordered force-stress plus metric/Gauss comparison, now supported by the [exact scalar metric certificate](binary-fifth-order-child-metric-exact.md). This agreement does not determine the remaining connection coefficients.

The full Weyl/Gauss reorganization must retain its scalar ordering constants. The actual constant scalar multiplier, the remaining connection, and the cubic-child Clifford partners are still needed for a full order-five normal form. No improvement of the current $O(R^{-5})$ source remainder or long-time conclusion follows. The new finite jets and deductions await independent review.
