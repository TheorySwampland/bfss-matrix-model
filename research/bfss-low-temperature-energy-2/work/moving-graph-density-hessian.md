# Moving graph density Hessian

The exact nonlinear graph density in [moving core Coulomb chart](moving-core-coulomb-chart.md) has a gradient of size \(C\sqrt{n\dim E}/\rho\) and a Hessian whose contraction against any positive coordinate contraction is bounded below by \(-Cn\dim E/\rho^2\). Both estimates are uniform in every retained buffer coordinate, the largest center separation, and the choice of a fixed far-pair mask. The proof uses the implicit bilinear constraint; it does not replace the actual density by an affine determinant.

Together with [graph metric density reduction](graph-metric-density-reduction.md), these estimates control the scalar half-density correction while retaining the exact graph metric. No charged sector is projected out, and no assumption that the complementary color space is a Lie algebra is used.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new deductions have not undergone independent review.

## Statement

Use the fixed graph coordinates and notation of the chart note. In particular,

\[
G_C=U_0R_0,\qquad R_0=I_C^{1/2}\ge\rho,
\qquad A_b=G_b^*U_0,
\]

\[
Y=z+U_0\sigma(b,z),\qquad
\sigma=-A_b^{-1}G_b^*z,\qquad
\chi=x+U_0\sigma,
\qquad J=D\sigma.
\tag{1}
\]

Write \(d=\dim_{\mathbb R}E\), and let \(n\) be the core color rank. The bounds also hold with any larger active color rank in place of \(n\). All inner products and determinants are real. The case \(d=0\) has constant density and is immediate.

Assume the quantitative hypotheses of the chart note, or more generally fixed bounds

\[
\|A_b^{-1}\|\le c_0/\rho,
\qquad \|J\|\le\alpha_0,
\qquad \|G_h\|\le c_1\rho,
\qquad h=\chi_{\rm core}-C,
\tag{2}
\]

where the constants do not depend on ranks or center separations. Here \(G_h\) is defined on the whole core color space. The stated bounds on the diagonal width and the total offcell core field imply its bound in (2); buffer coordinates are not part of \(h\).

For the exponential differential \(A_w\), let

\[
\mathcal B_w=R_0^{-1}(U_0^*-JP_0)G_\chi A_w|_E,
\qquad
\|\mathcal B_w-1\|\le\zeta_0<1.
\tag{3}
\]

The chart density is

\[
\mathcal J_w=\det R_0\det\mathcal B_w>0,
\qquad
j(x)=\int a(w)^2\mathcal J_w(x)\,dw,
\tag{4}
\]

where \(a\) is fixed, smooth, compactly supported in the allowed gauge-coordinate domain, and not identically zero. Set \(f_w=\log\mathcal J_w\) and \(f=\log j\). There is a constant depending only on \(c_0,c_1,\alpha_0,\zeta_0\) and the fixed spatial dimension such that

\[
\boxed{
|\nabla f_w|^2\le C\frac{nd}{\rho^2},
\qquad
\big|\operatorname{Tr}(H\nabla^2f_w)\big|
\le C\frac{nd}{\rho^2}
\quad(0\le H\le1).}
\tag{5}
\]

For the integrated density,

\[
\boxed{
|\nabla f|^2\le C\frac{nd}{\rho^2},
\qquad
\operatorname{Tr}(H\nabla^2f)
\ge-C\frac{nd}{\rho^2}
\quad(0\le H\le1).}
\tag{6}
\]

These are derivatives in the original fixed flat graph coordinates. In particular, (6) applies to the actual inverse graph metric \(H=q^{-1}=(1+J^*J)^{-1}\); differentiating \(H\) is not part of a Hessian contraction.

## Casimir estimate

Let \(\mathscr D\) be the diagonal-cell background tuple space, and let \(\mathscr F\) be the far spatial tuple space. Then \(\dim\mathscr F=9d\). A coordinate vector \(v\) has diagonal component \(v_b\in\mathscr D\). Define

\[
E_v=G_{v_b}|_E:E\longrightarrow\mathscr F,
\qquad
\mathcal H_t v=E_v^*t,
\quad t\in\mathscr F.
\tag{7}
\]

For an orthonormal basis \(e_a\) of the full flat coordinate space, the standard matrix-unit identity gives

\[
\sum_aE_{e_a}^*E_{e_a}\le Cn\,1_E,
\qquad
\sum_aE_{e_a}E_{e_a}^*\le Cn\,1_{\mathscr F},
\tag{8}
\]

and therefore

\[
\|\mathcal H_t\|_{\rm HS}^2\le Cn|t|^2,
\qquad
\|E_v\|_{\rm HS}^2\le Cn|v_b|^2.
\tag{9}
\]

For completeness, an orthonormal Hermitian \(n\times n\) basis \(T_a\) obeys
\(\sum_a\|[T_a,Z]\|_{\rm HS}^2\le2n\|Z\|_{\rm HS}^2\).
Apply this separately to the nine spatial components, and compress the input and output to the indicated masks. Restriction to the diagonal-cell space or to the trace hyperplane only decreases the positive sums. This proves (8)–(9) with fixed numerical constants.

The same identities imply, for any core tuple \(t\),

\[
\|G_tA_w|_E\|_{\rm HS}^2\le Cn|t|^2.
\tag{10}
\]

Here \(\|A_w\|\le1\), because it is an average of orthogonal conjugation maps. More generally, if a family of core tuples \(t_r\) has covariance \(\sum_r t_r\otimes t_r\le c^2 1\), then

\[
\sum_r (G_{t_r}A_w|_E)^*(G_{t_r}A_w|_E)
\le Cnc^2 1_E.
\tag{11}
\]

All positive family sums below remain valid for a contracted frame \(v_r\) satisfying \(\sum_r v_r\otimes v_r\le1\). This follows by writing each sum as the image of the frame covariance under a positive linear map.

## Implicit graph derivative

Put \(V=A_b^{-1}\), and let

\[
T=D\chi,
\qquad F=D Y=P_z+U_0J.
\tag{12}
\]

Whenever \(T\) occurs inside a core gauge map below, its core compression is understood; this only decreases the relevant operator norm and covariance. In particular, buffer coordinate directions make no contribution to those gauge maps.

The ranges of \(P_z\) and \(U_0\) are orthogonal. Hence, with \(\beta=\sqrt{1+\alpha_0^2}\),

\[
\|T\|,\|F\|\le\beta,
\qquad
\|F\|_{\rm HS}^2\le9d\beta^2.
\tag{13}
\]

The second bound uses the far range dimension, not the dimension of the retained coordinate space. Buffer directions vanish under \(F\).

Twice and three times differentiating the exact bilinear constraint \(G_b^*Y=0\) gives

\[
D^2\sigma[v,c]
=-V\big(E_v^*Fc+E_c^*Fv\big),
\tag{14}
\]

\[
D^3\sigma[v,c,u]
=-V\big(
E_v^*U_0D^2\sigma[c,u]
+E_c^*U_0D^2\sigma[v,u]
+E_u^*U_0D^2\sigma[v,c]
\big).
\tag{15}
\]

These formulas include derivatives of \(V\); no inverse is incorrectly held fixed.

Write \(J_v=D_vJ\). Then (14) is the operator identity

\[
J_v=-V\big(E_v^*F+\mathcal H_{Fv}\big).
\tag{16}
\]

Equations (8), (9), and (13) imply both row and column estimates

\[
\boxed{
\sum_aJ_{e_a}J_{e_a}^*\le C\frac n{\rho^2}1_E,
\qquad
\sum_aJ_{e_a}^*J_{e_a}\le C\frac n{\rho^2}1_{S_C}.}
\tag{17}
\]

For the row estimate, bound the square of (16) by twice the two separate squares. The first sum is at most \(\beta^2\sum_aE_{e_a}^*E_{e_a}\). For the second,

\[
\sum_a\mathcal H_{Fe_a}\mathcal H_{Fe_a}^*
=\sum_cE_{e_c}^*FF^*E_{e_c}
\le\beta^2\sum_cE_{e_c}^*E_{e_c}.
\]

For the column estimate, fix \(c\) and use

\[
\sum_a|E_{e_a}^*Fc|^2\le Cn\beta^2|c|^2,
\qquad
\sum_a|E_c^*Fe_a|^2\le\beta^2\|E_c\|_{\rm HS}^2
\le Cn\beta^2|c|^2.
\]

The symmetry of the Hessian also yields

\[
\|J_v\|_{\rm HS}^2
=\sum_a|J_{e_a}v|^2
\le C\frac n{\rho^2}|v|^2.
\tag{18}
\]

Now let \(0\le H\le1\), and choose a contracted frame with \(H=\sum_rv_r\otimes v_r\). Define

\[
\tau_H=\sum_rD^2\sigma[v_r,v_r].
\tag{19}
\]

By (14),

\[
\tau_H=-2V\sum_rE_{v_r}^*Fv_r,
\qquad
\boxed{|\tau_H|\le C\frac{\sqrt{nd}}\rho.}
\tag{20}
\]

Indeed, pair the sum with a unit vector \(\xi\in E\), apply Cauchy–Schwarz to the frame index, and use

\[
\sum_r|E_{v_r}\xi|^2\le Cn,
\qquad
\sum_r|Fv_r|^2\le\|F\|_{\rm HS}^2\le9d\beta^2.
\]

Thus the contraction has only one factor of \(\sqrt d\), even for a frame mixing diagonal, far, and near coordinates.

Finally, contracting (15) gives

\[
K_H:=\sum_rD_{v_r}^2J
=-2V\sum_rE_{v_r}^*U_0J_{v_r}
-V\mathcal H_{U_0\tau_H}.
\tag{21}
\]

The first term has operator norm at most \(Cn/\rho^2\), since

\[
\left\|\sum_rE_{v_r}^*U_0J_{v_r}\right\|
\le
\left\|\sum_rE_{v_r}^*U_0U_0^*E_{v_r}\right\|^{1/2}
\left\|\sum_rJ_{v_r}^*J_{v_r}\right\|^{1/2}
\le Cn/\rho.
\tag{22}
\]

The second term is kept as the explicit linear map in \(\tau_H\); replacing it by a crude dimension-dependent operator bound is unnecessary.

## Normalized determinant derivative

Write \(W=U_0^*-JP_0\), and suppress the restriction of \(A_w\) to \(E\) in products. The large scalar-center orbit cancels from every nonlinear derivative. Precisely,

\[
JP_0G_C=0,
\qquad
U_0^*G_C=R_0P_E.
\tag{23}
\]

The first identity holds on the entire core color space: a retained center orbit lies in a near mask, on which \(J\) vanishes. The diagonal center orbit is zero. Therefore

\[
\boxed{\mathcal B_w=P_EA_w|_E+R_0^{-1}WG_hA_w|_E.}
\tag{24}
\]

This identity requires no upper bound on the center gaps and no closure property for \(E^\perp\). Every expression is core-supported, so it is also independent of buffer amplitudes.

Let \(Z=P_0G_hA_w|_E\). Then

\[
D_v\mathcal B_w
=R_0^{-1}\big(-J_vZ+WG_{Tv}A_w|_E\big).
\tag{25}
\]

Since \(\|Z\|\le c_1\rho\), (10), (18), and \(\|W\|\le\beta\) show

\[
\boxed{
\|D_v\mathcal B_w\|_{\rm HS}
\le C\frac{\sqrt n}\rho|v|,
\qquad
\sum_r\|D_{v_r}\mathcal B_w\|_{\rm HS}^2
\le C\frac{nd}{\rho^2}.}
\tag{26}
\]

For the summed first term, use
\(\sum_r\|J_{v_r}Z\|_{\rm HS}^2\le(Cn/\rho^2)\|Z\|_{\rm HS}^2\)
and \(\|Z\|_{\rm HS}^2\le c_1^2\rho^2d\).
For the summed second term, the covariance of \(Tv_r\) is at most \(\beta^2\), so (11) bounds the sum by \(Cnd\) before the left factor \(R_0^{-1}\).

Twice differentiating (24) and contracting yields

\[
\sum_rD_{v_r}^2\mathcal B_w
=R_0^{-1}\left[
-K_HZ
-2\sum_rJ_{v_r}P_0G_{Tv_r}A_w|_E
+WG_{U_0\tau_H}A_w|_E
\right].
\tag{27}
\]

Let \(L=\mathcal B_w^{-1}\), so \(\|L\|\le(1-\zeta_0)^{-1}\). Each term in (27), after multiplication by \(L\) and taking the trace, has absolute value at most \(Cnd/\rho^2\):

* For the first part of \(K_H\) in (21), (22) gives an operator bound \(Cn/\rho^2\); the other factors have \(\|R_0^{-1}\|\le\rho^{-1}\) and \(\|Z\|\le c_1\rho\). The trace costs exactly \(d\).
* For its second part, Hilbert–Schmidt duality and (9) give
    \[
    \left|\operatorname{Tr}
    (LR_0^{-1}V\mathcal H_{U_0\tau_H}Z)\right|
    \le C\frac{\sqrt{nd}}\rho|\tau_H|
    \le C\frac{nd}{\rho^2}.
    \]
    Here \(\|\mathcal H_{U_0\tau_H}\|_{\rm HS}\le C\sqrt n|\tau_H|\), while \(\|Z\|_{\rm HS}\le c_1\rho\sqrt d\).
* For the middle term of (27), operator Cauchy–Schwarz, (17), and (11) give
    \[
    \left\|\sum_rJ_{v_r}P_0G_{Tv_r}A_w|_E\right\|
    \le Cn/\rho.
    \]
    Multiplication by \(R_0^{-1}\) and the \(d\)-dimensional trace give the claimed bound.
* For the last term, (10) and Hilbert–Schmidt duality give
    \[
    \left|\operatorname{Tr}
    (LR_0^{-1}WG_{U_0\tau_H}A_w|_E)\right|
    \le C\frac{\sqrt{nd}}\rho|\tau_H|
    \le C\frac{nd}{\rho^2}.
    \]

Consequently,

\[
\boxed{
\left|\operatorname{Tr}
\left(\mathcal B_w^{-1}\sum_rD_{v_r}^2\mathcal B_w\right)\right|
\le C\frac{nd}{\rho^2}.}
\tag{28}
\]

The normalized matrix need not be self-adjoint. Every estimate above uses singular-value control and the ordinary real trace; no positivity of a nonsymmetric quadratic matrix was asserted.

## Logarithm and integration

Since \(\det R_0\) is constant in \(x\),

\[
D_vf_w=\operatorname{Tr}(\mathcal B_w^{-1}D_v\mathcal B_w).
\tag{29}
\]

Its gradient bound in (5) follows from the first bound of (26) and \(\|\mathcal B_w^{-1}\|_{\rm HS}\le C\sqrt d\). The Hessian identity is

\[
\operatorname{Tr}(H\nabla^2 f_w)
=\operatorname{Tr}\left(\mathcal B_w^{-1}
\sum_rD_{v_r}^2\mathcal B_w\right)
-\sum_r\operatorname{Tr}\left[
(\mathcal B_w^{-1}D_{v_r}\mathcal B_w)^2\right].
\tag{30}
\]

The first term is controlled by (28). For the second use
\( |\operatorname{Tr}(A^2)|\le\|A\|_{\rm HS}^2\)
and the second bound of (26). This proves (5).

At each \(x\), normalize the nonnegative measure

\[
d\nu_x(w)=j(x)^{-1}a(w)^2\mathcal J_w(x)\,dw.
\tag{31}
\]

Differentiation under the fixed compactly supported integral gives

\[
\nabla f=\mathbb E_{\nu_x}\nabla f_w,
\qquad
\nabla^2 f
=\mathbb E_{\nu_x}\nabla^2 f_w
+\operatorname{Cov}_{\nu_x}(\nabla f_w).
\tag{32}
\]

The covariance is positive. Jensen's inequality proves the gradient bound in (6), and contraction with \(H\ge0\) proves its Hessian lower bound.

In particular, this result supplies exactly the weighted Hessian input needed for the genuine scalar term

\[
\frac1{2N\sqrt j}\operatorname{div}
\big((1+J^*J)^{-1}\nabla\sqrt j\big).
\tag{33}
\]

The linked metric reduction controls the remaining derivative of the inverse metric. The density argument does not compare \(q^{-1}\) to a constant multiple of the flat metric, does not warm a slow Hamiltonian, and does not alter the complete retained Gauss square.
