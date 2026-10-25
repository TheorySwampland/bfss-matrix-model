# Complete binary child connection

Date: 2026-10-25. Batch: 098. The [entry](../ENTRY.md) was reread in full and the current status inspected. The twenty remaining order-$m^{-5}Bp_B$ neutral-bilinear coefficients are now evaluated exactly. Together with the eight established same-direction coefficients, this completes the actual twenty-eight-component connection in the single positive-Gram true Cartesian graph. Every child–center and center-only tensor cancels. The remaining scalar and multiplication partners are separate coefficients.

## Actual coefficient

Write $h=B_e$, $u=p_{B,e}$, $v_\alpha=B_\alpha$, and $w_\alpha=p_{B,\alpha}$ for transverse directions. For child color vectors define

$$
E(x)y=x\times y,
\qquad
M(x,y)=xy^T+yx^T-2(x\cdot y)I_3,
\qquad
\mathfrak f(A)=\frac i2\eta^TA\eta.
\tag{1}
$$

A child-block matrix below is embedded in the full neutral carrier by a zero center-color block. The actual connection is the Weyl realization of $m^{-5}\mathfrak f(\mathcal A(B,p_B))$, where

$$
\boxed{
\begin{aligned}
\mathcal A(B,p_B)={}&E(h\times u)\otimes I_{16}\\
&+\frac14\sum_\alpha
\bigl[M(h,w_\alpha)+M(v_\alpha,u)\bigr]
\otimes\Gamma_e\Gamma_\alpha\\
&+\frac18\sum_{\alpha<\beta}
\bigl[M(v_\alpha,w_\beta)-M(v_\beta,w_\alpha)\bigr]
\otimes\Gamma_\alpha\Gamma_\beta.
\end{aligned}}
\tag{2}
$$

There are no omitted cross or center blocks. Their coefficients were evaluated in the complete neutral matrices, rather than removed by a neutral-state projection.

The convention is globally plus Yukawa, with $\operatorname{ad}(q_a)=+i\sqrt2E(e_a)$ and the physical current $J=\mathfrak f(E)$. The [convention record](binary-yukawa-sign-convention.md) supplies the conversion from the input sign and the corrected literal frame labels. The root twenty-eight-element basis is used literally with $\mathfrak f(A)$ as in (1).

The divergence of the connection in (2) is zero: the same-spatial term is a color rotation, and the other terms pair different spatial directions. Its Weyl realization therefore has no additional constant neutral-bilinear divergence term. This does not remove the ordering constants of the separate scalar metric.

## New determining configuration

The [complete invariant class](binary-linear-connection-basis.md) has twenty-eight coefficients. The preceding [two actual slices](binary-first-child-connection-slice.md) determined the eight same-direction current coefficients; they are accepted inputs and are not run again. The new calculation uses six configurations, with all unlisted slots zero:

$$
\begin{array}{c|cc}
& B&p_B\\ \hline
1&B_e=q_3&p_1=q_1\\
2&B_e=q_3&p_1=q_3\\
3&B_1=q_3&p_e=q_1\\
4&B_1=q_3&p_e=q_3\\
5&B_1=q_3&p_2=q_1\\
6&B_1=q_3&p_2=q_3.
\end{array}
\tag{3}
$$

The Pauli colors here are trace-orthonormal. The first pair determines the six $hw$ coefficients, the next pair the six $vu$ coefficients, and the last pair the eight unequal-transverse coefficients. Every result is a full $64\times64$ matrix. Summing the exact Hilbert–Schmidt evaluation Grams of the twenty basis tensors over (3) gives

$$
\boxed{
\operatorname{rank}=20,
\qquad
\det=10813142705316560896.
}
\tag{4}
$$

Thus the six matrix evaluations determine every remaining coefficient, including all noncommuting color tensors. No previously computed same-direction configuration is used.

## Physical finite jet

The [new script](binary-mixed-child-connection.py) extends the established finite Gaussian/Sylvester jet to the six new pairs in (3). It reuses matrix definitions and source formulas without executing a previous coefficient calculation. Its finite coefficient algebra is

$$
\mathbb Q(\sqrt2,\sqrt3,i)[\varepsilon,\delta]/(\varepsilon^2,\delta^2),
\qquad B\mapsto\varepsilon B+\delta p.
\tag{5}
$$

The mixed coefficient retains the second child derivative of the first Yukawa graph. The calculation includes the actual Kato normal isometry and its connection, the noncommuting magnetic Hessian, the positive fast-fermion Kato frame, the neutral right Sylvester action, and both two-excitation sectors in the second graph. The gauge-metric source retains the first jets of the inverse orbit metric and the actual normal embedding.

The five separately recorded contributions are the first static graph, the second static graph, the actual gauge-metric/Yukawa cross, the second common-Yukawa insertion, and the canonical force-frame conversion. The [complete source inventory](binary-fifth-order-child-connection-source.md) proves that these exhaust the requested Cartesian monomial. In particular the two dynamical terms are

$$
-\frac{i}{4m^5}\sum_a[V_F,F_a]p_a
-\frac i{m^5}\sum_a[V_F,\kappa_a]p_a,
\qquad
\kappa_e=\frac14F_e,\quad
\kappa_\perp=\frac5{16}F_\perp,
\tag{6}
$$

in Weyl form. The first common insertion vanishes by the real weighted derivative metric. It is not used to discard the second insertion in (6).

Only sparse matrices of size at most $64\times64$ are used. The six new configurations and their exact invariant solve took about nine seconds in the recorded run. The [structured output](binary-mixed-child-connection.json) gives every component coefficient and the [execution record](binary-mixed-child-connection.txt) records completion. Every full-matrix residual vanishes exactly; no tolerance or finite-difference derivative defines the result.

## Complete coefficient table

In the literal basis of the connection-class note, the new nonzero coefficients are

$$
\begin{aligned}
c_{\mathrm{child,trace},hw,e\alpha}
=c_{\mathrm{child,trace},vu,e\alpha}&=-\frac12,\\
c_{\mathrm{child,symmetric},hw,e\alpha}
=c_{\mathrm{child,symmetric},vu,e\alpha}&=\frac14,\\
c_{\mathrm{child,trace},vw,\alpha\beta}&=-\frac14,\\
c_{\mathrm{child,symmetric},vw,\alpha\beta}&=\frac18.
\end{aligned}
\tag{7}
$$

The other fourteen newly evaluated coefficients vanish. Combined with the inherited coefficient $c_{\mathrm{child},L_e,I}=1$ and the seven inherited zeros, this is exactly (2). For traceability, the five physical contributions to the six nonzero new rows are

| Basis tensor | First graph | Second graph | Gauge cross | Two $V_F$ insertions | Canonical frame | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| child trace $hw,e\alpha$ | $1/4$ | $7/2$ | $-2$ | $-1$ | $-5/4$ | $-1/2$ |
| child trace $vu,e\alpha$ | $1$ | $-5/2$ | $-1$ | $1$ | $1$ | $-1/2$ |
| child trace $vw,\alpha\beta$ | $-3/4$ | $11/4$ | $0$ | $-1$ | $-5/4$ | $-1/4$ |
| child symmetric $hw,e\alpha$ | $7/8$ | $-3/4$ | $-1$ | $1/2$ | $5/8$ | $1/4$ |
| child symmetric $vu,e\alpha$ | $-1/4$ | $3/2$ | $0$ | $-1/2$ | $-1/2$ | $1/4$ |
| child symmetric $vw,\alpha\beta$ | $1/8$ | $-13/8$ | $1/2$ | $1/2$ | $5/8$ | $1/8$ |

The center blocks illustrate why they must be retained through the calculation. Their $hw,e\alpha$ static contributions are $6+6-12=0$; their $vu,e\alpha$ contributions are $3/2+3/2-3=0$; and their $vw,\alpha\beta$ contributions are $-3/2-3/2+3=0$. These are cancellations in the full neutral carrier.

## Ordered comparison

Let $P_0,P_1$ be the literal quadratic matrices of [the frame basis](binary-fermion-frame-basis.md), and define

$$
G_2=\mathfrak f\left(\frac{2P_0-P_1}{8}\right).
\tag{8}
$$

The separate [exact partner comparison](binary-cubic-partner-comparison.md) compares (2) with the independently established force stress and ordered metric/Gauss currents. Its connection identity is

$$
\mathfrak f(\mathcal A)
=C_F+\frac18J\cdot(9L_e-L_\perp)
+\sum_a(\partial_{B_a}G_2)p_a.
\tag{9}
$$

The actual coefficients in (2) were computed before this matching test. The last term is a quadratic-frame gradient, so no unmatched connection curvature remains in this comparison. Equation (9) does not assign values to the scalar or cubic-child Clifford partners generated by that frame.

The subsequent [actual scalar-sextic calculation](binary-scalar-sextic.md) determines its complete coefficient and leaves the positive residual $|\nabla U|^2/4$ after the coordinate partner. The full order-five normal form still requires the actual constant scalar $c_0$, cubic-child neutral-bilinear multiplier, and their complete ordered assembly in the fixed physical representative. The [scalar-source inventory](binary-fifth-order-scalar-source.md) addresses the constant-scalar task. The coefficient has the established bounded-carrier annular child-Schwartz source interpretation, with complete child output. The complete source estimate remains $O(R^{-5})$; no unrestricted-momentum, long-time or point-spectrum conclusion follows. The new coefficient and its ordered comparison await independent review.
