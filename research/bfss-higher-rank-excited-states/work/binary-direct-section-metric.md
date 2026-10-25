# Binary direct section metric

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read in full. This note evaluates the two direct metric terms acting on the pointwise static fast section at order $m^{-5}$ and neutral Clifford grade zero. The bare $bb$-metric correction gives $288/m^5$; the mixed gauge-momentum metric with the first Yukawa graph gives $-672/m^5$. Their sum is $-384/m^5$.

The [separate density and next-gauge calculation](binary-direct-density-gauge.md) gives $648/m^5$. Thus these four specified direct geometric entries together give $264/m^5$. Ordinary flat-metric derivatives of the static graph, the complementary derivative return, and the final single-positive-Gram comparison are separate sources.

## Bare section metric

At the scalar base, the actual metric correction is
$$
\delta G_{bb}=\frac3{m^2}AA^*+O(Y^4/m^4),
\qquad A=\mathcal A_0,\qquad A_e=0.
\tag{1}
$$
Let $I_0$ be the quadratic fast section and $d_a=m\nabla_aI_0$. Because $A_e=0$, only transverse derivatives contribute to its metric compression:
$$
\delta V_{bb}
=\frac3{2m^5}\left\langle\left|A(z)^*d\right|^2\right\rangle,
\qquad Y=m^{-1/2}z.
\tag{2}
$$
The accepted full derivative metric has weight two in each transverse child direction and weight six in each transverse canonical-center direction. These derivatives contain two fast fermions and the unchanged bosonic vacuum. Their full Gram is diagonal in spatial and color indices. The scalar-base Gaussian gives, for one spatial row, $\mathbb E\|A_{\alpha c}\|^2=1$ for each child color and $3$ for the center color. Hence
$$
\left\langle\left|A(z)^*d\right|^2\right\rangle
=8(3\cdot2\cdot1+6\cdot3)=192,
\qquad
\boxed{\delta V_{bb}=\frac{288}{m^5}I.}
\tag{3}
$$
This is the metric correction to the bare section's kinetic energy. The ordinary Born–Huang term uses the identity metric and is not included again.

## Weyl extraction of the mixed metric

The leading off-block gauge cross is
$$
H_{pg}=-\sum_a\{p_a,m^{-2}R_a\},
\qquad R_a=(A g)_a,
\tag{4}
$$
with the complete physical off-block fermion generator $g$. If $F(b)$ is a pointwise normalized section, direct compression and Weyl ordering give
$$
F^*H_{pg}F
=-\sum_a\{p_a,m^{-2}F^*R_aF\}
+\frac i{m^2}\sum_a
\left(F^*R_a\nabla_aF-(\nabla_aF)^*R_aF\right),
\tag{5}
$$
with the slow derivative of $m^{-2}$ included in the anticommutator. At the scalar base its radial contraction with $R_e$ vanishes. Equation (5) follows before setting any slow momentum to zero. Therefore an apparent derivative of the first-order coefficient is not an additional Weyl scalar.

Write the first static graph and its derivative as
$$
F=I_0+m^{-3/2}X_1+\cdots,\qquad
X_1=-Y_1/2,\qquad
Y_1=WP,\qquad
\nabla_a(m^{-3/2}X_1)=m^{-5/2}u_a.
\tag{6}
$$
Here $Y_1$ denotes the Yukawa source column, not the normal coordinate $Y$. Rescale $R_a=m^{-1/2}\mathcal R_a$. The required scalar from (5) is exactly
$$
\boxed{
m^5\delta V_{pg}
=\sum_a\left[
-2\operatorname{Im}\langle I_0,\mathcal R_au_a\rangle_0
+\operatorname{Im}\langle Y_1,\mathcal R_ad_a\rangle_0
\right]_{\mathrm{Cl}\,0}.
}
\tag{7}
$$
No unknown higher static graph enters this order. Longitudinal terms vanish because $R_e=0$.

The actual first-graph derivative is the one in the [differential source calculation](binary-fifth-order-differential-source.md):
$$
u_a=\frac12R_fH'_aY_1-R_fW'_aP-R_fWd_a
+\frac14[F_a,Y_1],
\qquad F_a=\partial_aV_F.
\tag{8}
$$
Here $R_f=Qh_0^{-1}Q$ is the positive fast inverse at unit mass. The last term retains the common neutral Yukawa action. For a canonical-center derivative $F_a=0$. On the bra $\mathcal R_aP$, there is one boson and one fast fermion, so $R_f$ has eigenvalue $1/2$.

## Exact scalar contraction

The [new script](binary-direct-section-metric.py) uses the actual gamma and color definitions without executing their older coefficient calculation. Put
$$
\mathcal J=\operatorname{ad}(q_E)|_{\mathfrak f}/\sqrt{3/2},\quad
D_c=\operatorname{ad}(q_c)|_{\mathfrak f},\quad
C=\frac{I+\Gamma_e\otimes\mathcal J}{2},\quad
T_{\alpha c}=\frac12\Gamma_\alpha\Gamma_e\otimes(\mathcal JD_c).
\tag{9}
$$
Thus $\mathcal J^2=I$; it is the imaginary Hermitian color matrix, whereas the real complex structure in the density calculation is $-i\mathcal J$. The derivative column is the corresponding quadratic fast-fermion rotation. Its Wick insertion is $\langle\chi\chi^{\mathsf T}d_a\rangle=-CT_a$.

If $G_b=I\otimes A_b$ and $K_{\alpha b}=\Gamma_\alpha\otimes A_b$, the linear bosonic coefficients needed for (7)–(8) are
$$
\begin{aligned}
(\mathcal R_{\alpha c})_b&=-i\sum_d(D_c)_{db}G_d,\\
(W'_{\alpha c})_b&=-\Gamma_e\otimes\sum_d(\mathcal JD_c)_{db}A_d,\\
[F_{\alpha c},Y_1]_b&=-K_{\alpha b}N_{\alpha c},
\qquad N_{\alpha c}=\Gamma_\alpha\otimes\operatorname{ad}(q_c)|_{\mathfrak n}.
\end{aligned}
\tag{10}
$$
These retain the true-normal vertex derivative and the full neutral module. The fast derivative $H'_a$ has one-particle matrix $\Gamma_\alpha\otimes D_c$. Since $C(\Gamma_\alpha\otimes D_c)C=0$, its pairing between $\mathcal R_aP$ and $Y_1$ is zero. There is no transverse first variation of the bosonic frequency.

Every scalar trace in the remaining contraction has the Gaussian factor $1/2$ and the neutral scalar trace factor $1/2$. The exact full $64\times64$ contraction gives:

| One transverse direction | $\langle\mathcal R W'\rangle_0$ | $\langle\mathcal R Wd\rangle_0$ | $\langle\mathcal R[F,Y_1]\rangle_0$ | $\langle Y_1,\mathcal R d\rangle_0$ | $\langle I_0,\mathcal R u\rangle_0$ | Coefficient in (7) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Child | $-12i$ | $2i$ | $8i$ | $-2i$ | $7i$ | $-16$ |
| Canonical center | $-36i$ | $18i$ | $0$ | $-18i$ | $9i$ | $-36$ |

For example, the fifth column follows from $-\langle\mathcal R W'\rangle/2-\langle\mathcal R Wd\rangle/2+\langle\mathcal R[F,Y_1]\rangle/4$. The color and transverse rotation symmetries then supply all twenty-four child and eight center directions:
$$
\boxed{\delta V_{pg}
=\frac{24(-16)+8(-36)}{m^5}I
=-\frac{672}{m^5}I.}
\tag{11}
$$
The [structured record](binary-direct-section-metric.json) gives each trace and its multiplicity.

## Count-once placement

Equations (3) and (11) are two specified contributions to the direct metric compression of the bare and first-Yukawa static section. If the term $H_{pg}I_0$ is instead placed in the odd source $B_3$ of a full block-graph calculation, its cross with $W$ reproduces the same contribution after differential products and Weyl extraction. It must not then be added to (11) again. In particular the derivative $u_a$ and the neutral common insertion in (8) are part of this direct compressed operator.

The allocated metric subtotal and its combination with the separate direct density/gauge term are
$$
\boxed{
\delta V_{bb}+\delta V_{pg}=-\frac{384}{m^5}I,\qquad
\delta V_{\mathrm{specified\ direct}}=\frac{648-384}{m^5}I
=\frac{264}{m^5}I.
}
\tag{12}
$$
The quadratic-form term (3) is not the full multiplication term of the compressed $bb$ operator. Its additional real compression divergence is evaluated in [the metric-divergence calculation](binary-metric-compression-divergence.md): $-\operatorname{div}\langle I,\delta G\nabla I\rangle/2=270/m^5$. Thus the specified direct entries become $534/m^5$ before the separate slow Weyl lower term. Equation (12) retains only the four explicitly displayed sources.

This is still not $c_0$. Ordinary derivatives with the identity metric, complementary derivative returns, normalization-frame terms and slow Weyl lower terms remain assigned to their own entries. No higher-momentum or full physical normal-form conclusion follows from this direct subtotal. The new contractions and their source placement await independent review.
