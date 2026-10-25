# Graph metric density reduction

The exact graph metric in the selected far-color chart admits a scalar half-density bound once the logarithmic Jacobian has collective first- and second-derivative bounds. The metric divergence costs the same inverse-gap order. No replacement of the graph metric by a scalar multiple of the flat metric is needed.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review. The geometric input is [moving core Coulomb chart](moving-core-coulomb-chart.md), and its determinant derivative bounds are supplied by [moving graph density Hessian](moving-graph-density-hessian.md). The argument retains every near and buffer coordinate and requires no Lie algebra structure in the retained color complement.

## Graph data

Let a graph over a fixed Euclidean slice have the form

\[
\chi(x)=x+U_0\sigma(x),
\qquad U_0^*U_0=I_d,
\qquad U_0^*x=0,
\tag{1}
\]

where \(d\) is the number of eliminated color directions. Write

\[
J=D\sigma,
\qquad q=I+J^*J,
\qquad S=(I+JJ^*)^{-1},
\qquad Q=q^{-1}=I-J^*SJ.
\tag{2}
\]

The letter \(Q\) in this note denotes the inverse metric, not the buffer projection. Let \(n\) be the local core rank, \(N\ge n\) the ambient kinetic coefficient, and \(\rho>0\) the far gap scale.

Assume the pointwise graph estimates

\[
\begin{aligned}
\|J\|&\le\alpha,\\
\|(J_a)_a\|_{\rm rc}&\le c_1\frac{\sqrt n}{\rho},
\qquad J_a=\partial_aJ,\\
\left|\sum_aJ_ae_a\right|
&\le c_2\frac{\sqrt{nd}}{\rho}.
\end{aligned}
\tag{3}
\]

Here \(e_a\) is an orthonormal coordinate basis and

\[
\|(T_a)_a\|_{\rm rc}
=\max\left\{
\left\|\sum_aT_a^*T_a\right\|^{1/2},
\left\|\sum_aT_aT_a^*\right\|^{1/2}
\right\}.
\]

The last line of (3) is the vector Laplacian of \(\sigma\). The number of retained coordinates does not occur in (3).

## Metric divergence

Differentiate the inverse in (2):

\[
S_a=-S(J_aJ^*+JJ_a^*)S,
\qquad
\|(S_a)_a\|_{\rm rc}
\le2\alpha c_1\frac{\sqrt n}{\rho}.
\tag{4}
\]

Since \(J\) takes values in a \(d\)-dimensional space,

\[
\|J\|_{\rm HS}\le\alpha\sqrt d.
\tag{5}
\]

The divergence of the symmetric matrix field \(Q\) is the vector
\(\operatorname{div}Q=\sum_a(\partial_aQ)e_a\). Its exact expansion is

\[
\boxed{
\operatorname{div}Q
=-\sum_aJ_a^*SJ e_a
-J^*\sum_aS_aJ e_a
-J^*S\sum_aJ_ae_a.
}
\tag{6}
\]

Apply the row bounds in (3)–(4) to the corresponding column families, and use (5). The three terms in (6) are bounded respectively by

\[
c_1\alpha\frac{\sqrt{nd}}\rho,
\qquad
2c_1\alpha^3\frac{\sqrt{nd}}\rho,
\qquad
c_2\alpha\frac{\sqrt{nd}}\rho.
\]

Therefore

\[
\boxed{
|\operatorname{div}Q|
\le c_q\frac{\sqrt{nd}}\rho,
\qquad
c_q=\alpha\left[c_1(1+2\alpha^2)+c_2\right].
}
\tag{7}
\]

In particular, differentiating the exact metric does not introduce a factor counting all retained coordinates.

## Integrated density

Let \(j_w(x)>0\) be the exact slice density for a fixed group coordinate, and let

\[
j(x)=\int a(w)^2j_w(x)\,dw,
\qquad W(x)=\sqrt{j(x)},
\tag{8}
\]

where the nonnegative weight \(a(w)^2\) is fixed independently of \(x\). Assume uniform bounds

\[
\begin{aligned}
|\nabla\log j_w|&\le c_g\frac{\sqrt{nd}}\rho,\\
\operatorname{tr}\big(H\,D^2\log j_w\big)
&\ge-c_h\frac{nd}{\rho^2}
\quad\text{for every }0\preceq H\preceq I.
\end{aligned}
\tag{9}
\]

The matrix \(H\) in the second line is a pointwise contraction and is held fixed while the Hessian is evaluated. In particular it can subsequently be chosen as the inverse metric \(Q(x)\).

Define the probability weight
\(d\nu_x(w)=a(w)^2j_w(x)\,dw/j(x)\).
Exact differentiation of (8) gives

\[
\begin{aligned}
\nabla\log j&=\mathbb E_{\nu_x}\nabla\log j_w,\\
D^2\log j&=\mathbb E_{\nu_x}D^2\log j_w
+\operatorname{Cov}_{\nu_x}(\nabla\log j_w).
\end{aligned}
\tag{10}
\]

The covariance is positive semidefinite. Thus both bounds in (9) hold for \(j\) with the same constants. Averaging the group-coordinate density introduces no negative variance term.

## Exact half-density correction

The inverse metric satisfies \(0\prec Q\preceq I\). With \(\ell=\log j\), direct differentiation gives

\[
\boxed{
\frac{\operatorname{div}(Q\nabla W)}W
=\frac12\operatorname{tr}(QD^2\ell)
+\frac12(\operatorname{div}Q)\cdot\nabla\ell
+\frac14\langle\nabla\ell,Q\nabla\ell\rangle.
}
\tag{11}
\]

Retain the nonnegative last term before taking a lower bound. Equations (7), (9), and (10) prove

\[
\boxed{
\frac1{2NW}\operatorname{div}(Q\nabla W)
\ge-\frac{c_h+c_qc_g}{4}
\frac{nd}{N\rho^2}.
}
\tag{12}
\]

For compactly supported vector-valued chart functions, the transformation \(\psi=Wf\) is an exact quadratic-form identity:

\[
\begin{aligned}
\frac1{2N}\int j\langle\nabla f,Q\nabla f\rangle\,dx
={}&\frac1{2N}\int\langle\nabla\psi,Q\nabla\psi\rangle\,dx\\
&+\frac1{2N}\int
\frac{\operatorname{div}(Q\nabla W)}W|\psi|^2\,dx.
\end{aligned}
\tag{13}
\]

Consequently the density-conjugated physical lower form retains the exact graph kinetic operator and pays only the scalar debt in (12). The same conclusion holds after Dirichlet form closure. All fermion components and any retained auxiliary representation remain in the vector-valued function.

## Selected far-color application

In the moving core chart, \(d=\dim E\), and

\[
\sigma(b,z)
=-(\mathcal G_b^*U_C)^{-1}\mathcal G_b^*z.
\tag{14}
\]

The maps \(\sigma\), \(J\), and the exact Jacobian depend only on the core variables. Near fields enter the Jacobian but not \(\sigma\); buffer fields enter neither. The range of \(J\) is still only \(E\), regardless of the number or amplitude of retained buffer coordinates.

The collective second-derivative estimate for (14) gives the row and column bound in (3). Its vector Laplacian can also be seen directly. Let \(A_b=\mathcal G_b^*U_C\). Differentiating the bilinear constraint twice yields

\[
D^2\sigma[u,v]
=-A_b^{-1}
\left(\mathcal G_{u_b}^*D_vY_E
+\mathcal G_{v_b}^*D_uY_E\right).
\tag{15}
\]

Only diagonal-background basis directions contribute to its ordinary trace. For those directions, \(D_bY_E=U_CJ_b\). Therefore

\[
\Delta\sigma
=-2A_b^{-1}\sum_{a\text{ diagonal}}
\mathcal G_{e_a}^*U_CJ_be_a.
\tag{16}
\]

The Casimir row bound, \(\|A_b^{-1}\|\le C/\rho\), and
\(\|J_b\|_{\rm HS}\le\alpha\sqrt d\) prove the last line of (3), with constants controlled by the stated chart width. Buffer and near basis directions contribute zero to (16).

The determinant calculation in [moving graph density Hessian](moving-graph-density-hessian.md) provides (9) for the normalized exact Jacobian, including its nonaffine graph dependence and every fixed group coordinate in the allowed patch. Thus (12) applies to the actual integrated slice density of that chart.

The complete eliminated Gauss momentum was a positive square before obtaining (13); it contains all near, buffer, fermion, and auxiliary charge terms. This density estimate does not require assigning any of those sectors a separate neutrality condition. It also does not require the uneliminated color directions to form a Lie algebra.

The conclusion is a local scalar-density bound with the actual metric retained. It does not identify that metric with a flat product over moving backgrounds, remove the retained interactions, or establish an interacting heat factorization. Quantitative chart normalization and the remaining physical operator comparison are separate requirements.
