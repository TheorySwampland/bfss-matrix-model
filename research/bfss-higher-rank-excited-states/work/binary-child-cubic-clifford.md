# Binary child cubic Clifford coefficient

Date: 2026-10-25. Batch: 099. The [entry](../ENTRY.md) was reread fully. This note determines the complete actual order-five cubic-child neutral-bilinear multiplier in the positive-Gram true-normal Cartesian representative. The calculation retains all sixty-four neutral generators. Its result is
$$
\boxed{
V_3=\frac{s\sqrt2}{m^5}\,\mathfrak f(\mathcal A_3),
\qquad
\mathcal A_3=\mathcal P_3+\frac14D(\nabla U).
}
\tag{1}
$$
Here $\mathfrak f(A)=i\eta^{\mathsf T}A\eta/2$, $D(B)=\sum_iE(B_i)\otimes\Gamma_i$ in the child block, $E(x)y=x\times y$, and $U=\sum_{i<j}|B_i\times B_j|^2$. The matrix $\mathcal P_3$ is the previously derived [required multiplier](binary-cubic-partner-comparison.md#required-multiplier); it is used only after computing the actual coefficient. The convention $s=+1$ is the common fast-script convention, with its exact conversion to the input convention recorded [separately](binary-yukawa-sign-convention.md). Every actual cross and center entry vanishes.

## Actual source

There are two contributions with child degree three, neutral Clifford degree two and inverse-mass degree five. The first is the third child jet of the quadratic-fast Yukawa return and direct physical Gauss square. The second is the scalar-force term in the fixed positive-Gram normalization comparison.

For the first source, let $K_i=-i\operatorname{ad}(R_i+B_i)|_{\mathfrak f}$ be real fast-color matrices, $L=\operatorname{col}(K_i)$, $S=L^{\mathsf T}L$, and
$$
\begin{gathered}
P=I-LS^{-1}L^{\mathsf T},\qquad
T=PU_0(U_0^{\mathsf T}PU_0)^{-1/2},\\
M=T^{\mathsf T}\bigl(S\delta_{ij}-2[K_i,K_j]\bigr)T,
\qquad \Omega=M^{1/2},\\
D_f=\sum_i\Gamma_i\otimes\operatorname{ad}(R_i+B_i)|_{\mathfrak f},
\qquad C_f=\frac{I+\operatorname{sgn}D_f}{2}.
\end{gathered}
\tag{2}
$$
The columns of $U_0$ are the reference thirty-two real normal modes. Thus $T$ is the actual Kato-normal chart, including the magnetic part of the Hessian. Put $N=\sum_i\Gamma_i\otimes\operatorname{ad}(B_i)|_{\mathfrak n}$ on the full neutral module. If $A_a=\operatorname{ad}(t_a)|_{\mathfrak f\leftarrow\mathfrak n}$, define
$$
\begin{gathered}
K_\mu=\sum_{i,a}T_{ia,\mu}\Gamma_i\otimes A_a,\qquad
W_\mu=\frac1{\sqrt2}\sum_\nu(\Omega^{-1/2})_{\mu\nu}K_\nu,\qquad
G_a=I_{16}\otimes A_a,\\
\sum_\nu\Omega_{\mu\nu}Z_\nu+|D_f|Z_\mu-Z_\mu N=W_\mu.
\end{gathered}
\tag{3}
$$
The common child Yukawa multiplier is retained on the right of this Sylvester equation. No child inverse or child spectral gap is used.

The neutral matrix multiplying $\eta^{\mathsf T}(\cdot)\eta$ in the two static sources is
$$
\mathcal Y=-\operatorname{Herm}\sum_\mu W_\mu^*C_fZ_\mu,
\qquad
\mathcal G=\frac12\sum_{a,b}(S^{-1})_{ab}G_a^*C_fG_b.
\tag{4}
$$
Taking the antisymmetric transpose part extracts Clifford degree two. The requested static contribution is the homogeneous third child coefficient of (4). The normalized one-Yukawa graph suffices for this child degree: a fourth Yukawa vertex, scalar fast insertion, or second gauge vertex first reaches order five with child degree zero.

For the second source, the [actual normalization contraction](binary-neutral-force-frame.md) gives, with $F_A=\partial_A V_F$,
$$
I_{\mathrm{seq}}=I_{\mathrm{can}}(1+K),\qquad
K=\frac i{m^5}\sum_A\kappa_Ap_A+\cdots,\qquad
\kappa_{ea}=\frac14F_{ea},\quad
\kappa_{\alpha a}=\frac5{16}F_{\alpha a}.
\tag{5}
$$
Since $H_{\mathrm{can}}=H_{\mathrm{seq}}-[H_2,K]+\cdots$, its scalar-potential commutator is
$$
\Delta V_{3,\mathrm{force}}
=\frac1{m^5}\left[
\frac14\sum_aF_{ea}\,\partial_{ea}U+
\frac5{16}\sum_{\alpha\perp e,a}F_{\alpha a}\,\partial_{\alpha a}U
\right].
\tag{6}
$$
This term fixes the specified graph convention; it is not an optional frame adjustment.

These sources exhaust this monomial. Scalar fast quartic, density, normal-metric and ordinary dressed Born–Huang sources acquire neutral degree two at order five before any child jet. They therefore contribute child degree zero at this order. A further third child jet costs three additional inverse masses. The first common-potential insertion in the bare momentum return cancels by the real symmetric weighted derivative metric, as established in the [connection source calculation](binary-fifth-order-child-connection-source.md). The common-$U$ nested commutators vanish because $U$ is scalar: both $[U,[V_F,p_A]]$ and $[V_F,[U,p_A]]$ are zero. The isolated scalar-force graph square is canceled by its normalized higher graph. Its mixed static and odd routes are precisely the comparison (5)–(6). Differentiation or Weyl ordering of the known $Bp_B$ bilinear cannot create a cubic multiplier.

## Exact coefficient

The [new script](binary-child-cubic-clifford.py) computes (2)–(4) through third order using exact rational and radical arithmetic. All matrix products use Taylor convolution, so different jet coefficients need not commute. In particular, if $\mathcal E_j$ is the $j$th jet of the left side of (3), its constant part is two and the recursion is
$$
Z_n=\frac12\left(W_n-\sum_{j=1}^n\mathcal E_jZ_{n-j}\right),
\qquad 0\le n\le3.
\tag{7}
$$
This retains the third Kato jet, magnetic oscillator jet, Dirac covariance, inverse orbit metric and common neutral Sylvester insertion.

Eight explicitly recorded sparse child tuples distinguish the full thirty-six-dimensional cubic tensor class. Their exact Gram has rank thirty-six. The script fits each of the three sources separately and verifies every entry of every full $64\times64$ sample matrix with zero residual. It imports only the previously proved cubic basis definition, without running its comparison calculation. The [structured record](binary-child-cubic-clifford.json) contains all thirty-six coefficients, all fixtures and the Gram determinant; the [execution record](binary-child-cubic-clifford.txt) records the completed new calculation.

Write $h=B_e$, $v_\alpha=B_\alpha$, $Q=\sum_\alpha v_\alpha v_\alpha^{\mathsf T}$, $a=|h|^2$ and $t=\operatorname{Tr}Q$. Divide the multiplier by its common $s\sqrt2/m^5$. The nine nonzero coefficients are:

| Cubic matrix tensor | Yukawa return | Direct Gauss square | Canonical scalar force | Total |
| --- | ---: | ---: | ---: | ---: |
| $E(ah)\Gamma_e$ | $0$ | $1$ | $0$ | $1$ |
| $E(th)\Gamma_e$ | $-3/4$ | $-5/4$ | $1/2$ | $-3/2$ |
| $E(Qh)\Gamma_e$ | $-1/4$ | $1/4$ | $-1/2$ | $-1/2$ |
| $\sum_\alpha E(av_\alpha)\Gamma_\alpha$ | $-17/8$ | $3/4$ | $5/8$ | $-3/4$ |
| $\sum_\alpha E(h(h\cdot v_\alpha))\Gamma_\alpha$ | $5/8$ | $-1/4$ | $-5/8$ | $-1/4$ |
| $\sum_\alpha E(tv_\alpha)\Gamma_\alpha$ | $1$ | $-5/8$ | $5/8$ | $1$ |
| $\sum_\alpha E(Qv_\alpha)\Gamma_\alpha$ | $-1/4$ | $1/4$ | $-5/8$ | $-5/8$ |
| $\sum_{\alpha<\beta}\det(h,v_\alpha,v_\beta)I_3\Gamma_e\Gamma_\alpha\Gamma_\beta$ | $1/4$ | $-1/2$ | $0$ | $-1/4$ |
| $\sum_{\alpha<\beta}S(h,v_\alpha\times v_\beta)\Gamma_e\Gamma_\alpha\Gamma_\beta$ | $-1/8$ | $1/2$ | $0$ | $3/8$ |

Here $S(x,y)=xy^{\mathsf T}+yx^{\mathsf T}$, and tensor products between color and spin are understood. Every omitted coefficient is zero after summation. In particular, the center-block $\det(h,v_\alpha,v_\beta)\Gamma_e\Gamma_\alpha\Gamma_\beta$ contributions are $-3/2+3/2=0$, while the center-block transverse triple-product contributions are $9/4-9/4=0$. Their cancellation is evaluated rather than imposed by projecting away the center.

Equivalently the actual matrix is
$$
\boxed{\begin{aligned}
\mathcal A_3={}&E\left[\left(a-\frac32t\right)h-\frac12Qh\right]\otimes\Gamma_e\\
&+\sum_\alpha E\left[
\left(-\frac34a+t\right)v_\alpha-\frac14h(h\cdot v_\alpha)-\frac58Qv_\alpha
\right]\otimes\Gamma_\alpha\\
&+\sum_{\alpha<\beta}\left[
-\frac14\det(h,v_\alpha,v_\beta)I_3+
\frac38S(h,v_\alpha\times v_\beta)
\right]\otimes\Gamma_e\Gamma_\alpha\Gamma_\beta .
\end{aligned}}
\tag{8}
$$

## Matched residual

Only after obtaining (8), subtract the required multiplier from the already matched scalar metric, fermionic stress and quadratic fermion frame. Since
$$
\nabla_hU=2(th-Qh),\qquad
\nabla_{v_\alpha}U=2[(a+t)v_\alpha-h(h\cdot v_\alpha)-Qv_\alpha],
$$
the exact polynomial difference is
$$
\boxed{
\mathcal A_3-\mathcal P_3=\frac14D(\nabla U),
\qquad
V_3-\frac{s\sqrt2}{m^5}\mathfrak f(\mathcal P_3)
=\frac1{4m^5}\sum_A(\partial_AU)(\partial_AV_F).
}
\tag{9}
$$
It vanishes on commuting rank-one child tuples, but the full calculation does not assume commutativity.

Combining (9) with the [actual sextic coefficient](binary-scalar-sextic.md), the established child multiplier left by that ordered comparison is
$$
\boxed{
\frac1{m^5}\left[
c_0-\frac{105}{4}
+\frac14|\nabla U|^2
+\frac14\nabla U\cdot\nabla V_F
\right].
}
\tag{10}
$$
The actual constant scalar $c_0$ still requires its full physical source sum. Equation (10) alone neither fixes its value nor makes the remaining operator positive. This calculation completes the actual cubic-child bilinear within the stated bounded-momentum, full-child-output coefficient class. It does not determine every center monomial at order five, improve the full remainder beyond $O(R^{-5})$, or prove invariant prepared windows, long-time confinement, or a point-spectrum statement. The new source closure and exact calculation await independent review.
