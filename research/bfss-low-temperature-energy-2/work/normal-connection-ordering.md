# Normal connection ordering

The complete modified slow momentum can be symmetrized with an additive scalar cost of order \(n\Delta/(Ng^2)\). Its normal vector-field divergence and the derivative of that divergence have the required rank dependence. No kinetic coefficient is reduced in this ordering step.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new deduction without independent review. It uses the exact divergence formula in [normal connection divergence](normal-connection-divergence.md) and the collective polar derivative estimates in [exact moving density bound](exact-moving-density-bound.md). The result addresses scalar ordering only; it does not assert Clifford compatibility of the retained gauge-charge connection.

## Data and derivative family

Use the real offblock color space \(\mathfrak m\) of dimension \(\Delta\), the slow space \(\mathcal K=\mathfrak k^9\), and the normal space \(\mathcal E_b=\ker G_b^*\). Write

\[
\begin{aligned}
G&=G_b,& M&=G^*G\succeq g^2I,& W_0&=M^{-1/2},& U&=GW_0,\\
H&=G_Y,&
A&=U^*HW_0,& B&=P_kHW_0,& C&=P_EHW_0,\\
L&=I+A,& Q&=L^2+B^*B,& S&=Q^{-1},& T&=S(I+L).
\end{aligned}
\tag{1}
\]

Here \(P_E=I-UU^*\) on the offblock spatial space. The bundle constraint is \(G_b^*Y=0\), and the tube satisfies

\[
\max_I\|Y_I\|_{\rm op}\le K,
\qquad \kappa=6K/g,
\qquad 1-\kappa-\kappa^2>0.
\tag{2}
\]

Constants below are uniform when \(\kappa\) stays in a fixed compact subset of this range. They do not depend on rank or on the largest eigenvalue of \(M\).

For a constant orthonormal slow basis \(e_a\), the full tangent fields are

\[
V_a=(e_a,Z_a),
\qquad
Z_a=Ze_a,
\qquad
Z=(U+CT)B^*.
\tag{3}
\]

Relative to the reference measure \(db\,dY\), their divergences are those of the normal correction \(R_{\rm mix}=CTB^*\):

\[
d_a=\operatorname{div}V_a
=\operatorname{div}_Y(R_{\rm mix}e_a).
\tag{4}
\]

The following input estimates were derived collectively, using the row and column Casimir bounds. They are not separate coordinatewise estimates summed over the slow dimension. With \(E_a=G_{e_a}\),

\[
\begin{aligned}
\sum_a E_a^*E_a&\preceq18nI,
&
\sum_a E_aE_a^*&\preceq2nI,\\
\|(\partial_aW_0)\|_{\rm rc}&\le C\sqrt n/g^2,
&
\|(V_aX)\|_{\rm rc}&\le C_\kappa\sqrt n/g,
\quad X\in\{U,A,B,C,L,S,T\}.
\end{aligned}
\tag{5}
\]

All the matrices in the last family have at least one color dimension \(\Delta\). Thus their Hilbert–Schmidt family bounds include

\[
\begin{aligned}
\left(\sum_a\|V_aX\|_{\rm HS}^2\right)^{1/2}
&\le C_\kappa\frac{\sqrt{n\Delta}}g,\\
\left(\sum_a\|\partial_aW_0\|_{\rm HS}^2\right)^{1/2}
&\le C\frac{\sqrt{n\Delta}}{g^2}.
\end{aligned}
\tag{6}
\]

Further input estimates are

\[
\begin{aligned}
\|B\|_{\rm HS}+\|C\|_{\rm HS}
&\le C\frac{\sqrt n}g|Y|,\\
\left|\sum_a(V_aB^*)e_a\right|
&\le C_\kappa\frac n{g^2}|Y|.
\end{aligned}
\tag{7}
\]

The second line follows by differentiating \(B^*=W_0H^*P_k\):

\[
\sum_a(V_aB^*)e_a
=\sum_a(\partial_aW_0)H^*e_a
-W_0\sum_aE_a^*Z_a.
\tag{8}
\]

Finally, if \(q_*=n-\max_p n_p\), the offblock rank estimate gives

\[
|Y|^2\le18q_*K^2,
\qquad nq_*\le\Delta,
\qquad
|Y|\le C_\kappa g\sqrt{\Delta/n}.
\tag{9}
\]

## Differentiated double bracket

For an orthonormal basis \(f_t\) of \(\mathfrak m\), put

\[
w_t=W_0f_t,
\qquad J_tz=G_z w_t.
\]

For a color matrix \(D\), let

\[
\mathcal F_D(Y)=\sum_{t,s}D_{ts}J_tP_EJ_sY.
\tag{10}
\]

The row and column bracket bounds give

\[
|\mathcal F_D(Y)|\le\frac{2n}{g^2}\|D\|\,|Y|.
\tag{11}
\]

Suppose a matrix field \(D\) has \(\|D\|\le C_\kappa\) and
\(\|(V_aD)\|_{\rm rc}\le C_\kappa\sqrt n/g\). Then

\[
\boxed{
\left(\sum_a|V_a\mathcal F_D(Y)|^2\right)^{1/2}
\le C_\kappa\frac{n\sqrt\Delta}{g^2}.
}
\tag{12}
\]

Here is a direct collective proof. Let \(\mathscr J(W_0)\) be the row operator
\((v_t)_t\mapsto\sum_tJ_tv_t\), so
\(\|\mathscr J(W_0)\|\le\sqrt{2n}/g\). Identifying a matrix with its collection of columns,

\[
\mathcal F_D(Y)=\mathscr J(W_0)(CD^{\mathsf T}).
\tag{13}
\]

The unweighted row operator has norm at most \(\sqrt{2n}\). Therefore the derivative of the first factor in (13), summed in \(a\), is bounded by

\[
C\frac n{g^2}\|CD^{\mathsf T}\|_{\rm HS}
\le C_\kappa\frac{n^{3/2}}{g^3}|Y|.
\tag{14}
\]

This uses the row or column bound for \((\partial_aW_0)\) in (5), applied to the fixed column collection \(CD^{\mathsf T}\). Differentiating the second factor uses (6), \(\|C\|\le\kappa\), and the same estimate for \(D\). Its Hilbert–Schmidt family norm is at most \(C_\kappa\sqrt{n\Delta}/g\). Multiplication by \(\mathscr J(W_0)\) therefore costs at most \(C_\kappa n\sqrt\Delta/g^2\). Equation (9) bounds (14) by the same quantity and proves (12).

This argument includes the derivatives of the moving projector \(P_E\): they are part of the established \(V_aC\) family. It does not differentiate a fictitious fixed normal plane.

## Differentiating the exceptional contraction

The divergence proof contains the color vector

\[
q_B=\sum_\mu(dB[z_\mu])^*BSC^*z_\mu,
\tag{15}
\]

where \(z_\mu\) is an orthonormal normal basis at the point. It is useful to write this independently of that moving basis.

Let \(\mathscr A_0\) be the constant map from unweighted offblock color to Hilbert–Schmidt operators on the full ambient spatial space:

\[
\mathscr A_0(u)z=P_kG_z u.
\tag{16}
\]

The full adjoint Hilbert–Schmidt identity gives
\(\|\mathscr A_0\|\le\sqrt{18n}\). Extend \(BSC^*\) to the full ambient input space using the already present \(P_E\) in \(C^*\). Then

\[
\boxed{q_B=W_0\mathscr A_0^*(BSC^*).}
\tag{17}
\]

Thus \(\mathscr A_0\) is constant; no moving-domain derivative has been suppressed. The product rule yields

\[
V_aq_B=(\partial_aW_0)\mathscr A_0^*(BSC^*)
+W_0\mathscr A_0^*V_a(BSC^*).
\tag{18}
\]

For the first term, (5), (7), and \(\|B\|\le\kappa\) give a family bound
\(C_\kappa n^{3/2}|Y|/g^3\). For the second term,

\[
\left(\sum_a\|V_a(BSC^*)\|_{\rm HS}^2\right)^{1/2}
\le C_\kappa\frac{\sqrt{n\Delta}}g,
\]

by (6) and the operator bounds on its undifferentiated factors. Since
\(\|W_0\mathscr A_0^*\|\le\sqrt{18n}/g\), equation (9) proves

\[
\boxed{
\left(\sum_a|V_aq_B|^2\right)^{1/2}
\le C_\kappa\frac{n\sqrt\Delta}{g^2}.
}
\tag{19}
\]

## Exact divergence formula

The already established formula for \(d=(d_a)_a\in\mathcal K\) is

\[
\boxed{
d=h+Bq,
\qquad h=P_k\mathcal F_{T^*}(Y),
}
\tag{20}
\]

where

\[
\begin{aligned}
q={}&U^*\mathcal F_S(Y)\\
&-T^*\left[
U^*\mathcal F_{LS}(Y)
+LU^*\mathcal F_S(Y)
+q_B+B^*P_k\mathcal F_S(Y)
\right].
\end{aligned}
\tag{21}
\]

In particular,

\[
|q|\le C_\kappa\frac n{g^2}|Y|.
\tag{22}
\]

Equations (5), (11), (12), and (19), applied to every product in (21), prove

\[
\boxed{
\left(\sum_a|V_aq|^2\right)^{1/2}
\le C_\kappa\frac{n\sqrt\Delta}{g^2}.
}
\tag{23}
\]

For example, differentiating a bounded coefficient in front of a vector \(\mathcal F_D(Y)\) contributes at most
\(C_\kappa n^{3/2}|Y|/g^3\), by the column-family estimate in (5); (9) puts this at the scale in (23). The differentiated double-bracket vectors use (12), and the sole exceptional vector uses (19). This accounts for every factor in (21).

## Contracted divergence derivative

The first term \(h\) in (20) has a trace formula that avoids summing independent estimates over the full slow dimension:

\[
\boxed{
h_a=-\operatorname{Tr}\left[TW_0E_a^*C\right].
}
\tag{24}
\]

Indeed, \(J_t\) is skew adjoint, so pairing (10) with \(e_a\) moves its outer \(J_t\) onto \(e_a\), where \(J_te_a=E_aw_t\). This gives (24) with the displayed matrix order.

Differentiate (24), keeping the slow basis \(e_a\) fixed, and sum:

\[
\begin{aligned}
\sum_aV_ah_a=-\sum_a\operatorname{Tr}\big[
&(V_aT)W_0E_a^*C\\
&+T(\partial_aW_0)E_a^*C
+TW_0E_a^*(V_aC)\big].
\end{aligned}
\tag{25}
\]

The first and third terms are bounded by \(C_\kappa n\Delta/g^2\), using (6) and

\[
\sum_a\|E_aW_0\|_{\rm HS}^2
\le18n\operatorname{tr}M^{-1}
\le18n\Delta/g^2.
\tag{26}
\]

For the middle term, the other Casimir contraction gives

\[
\sum_a\|E_a^*C\|_{\rm HS}^2
\le2n\|C\|_{\rm HS}^2
\le C\frac{n^2}{g^2}|Y|^2.
\tag{27}
\]

Cauchy–Schwarz with the \(W_0\)-derivative family in (6) bounds that term by
\(C_\kappa n^{3/2}\sqrt\Delta\,|Y|/g^3\). Equation (9) gives the same required scale. Therefore

\[
\left|\sum_aV_ah_a\right|
\le C_\kappa\frac{n\Delta}{g^2}.
\tag{28}
\]

For the second term in (20), use

\[
\sum_aV_a(Bq)_a
=\left\langle\sum_a(V_aB^*)e_a,q\right\rangle
+\sum_a\langle B^*e_a,V_aq\rangle.
\tag{29}
\]

The first term is at most \(C_\kappa n^2|Y|^2/g^4\), by (7), (22). This is bounded by \(C_\kappa n\Delta/g^2\) using (9). The second term is controlled by \(\|B\|_{\rm HS}\) times (23); equations (7), (9) again give the same bound. Combining (20), (28), and (29) proves

\[
\boxed{
\left|\sum_aV_ad_a\right|
\le C_\kappa\frac{n\Delta}{g^2}.
}
\tag{30}
\]

The earlier divergence estimate and the same rank bound also give
\(\sum_ad_a^2\le C_\kappa n\Delta/g^2\).

## Symmetric ordering

Let the original modified momentum be

\[
\widehat p_a=-iV_a+\mathcal A_a,
\qquad \mathcal A_a^*=\mathcal A_a,
\]

with the complete gauge-charge multiplier retained. The symmetric reference-measure momentum is

\[
\boxed{
\overline p_a=-i\left(V_a+\frac12d_a\right)+\mathcal A_a.
}
\tag{31}
\]

On a compact smooth chart core, exact integration by parts gives

\[
\boxed{
\sum_a\|\widehat p_a\psi\|^2
=\sum_a\|\overline p_a\psi\|^2
+\int\sum_a\left(\frac12V_ad_a+\frac14d_a^2\right)|\psi|^2.
}
\tag{32}
\]

The scalar cross term with each Hermitian \(\mathcal A_a\) has zero real part. Thus no charge norm or representation dimension is needed for this identity.

Equations (30)–(32) prove

\[
\boxed{
\left|
\frac1{2N}\sum_a\left(\frac12V_ad_a+\frac14d_a^2\right)
\right|
\le C_\kappa\frac{n\Delta}{Ng^2}.
}
\tag{33}
\]

Consequently the actual local form comparison of the exact moving density note remains valid after replacing the original squared slow momentum by the squared symmetric momentum (31), at an additional scalar debt of the same inverse-gap rank-defect order. Both slow and normal kinetic coefficients remain one.

The symmetric momentum still contains the nonlinear normal derivative mixing and the original gauge-charge operator. Its commutator with slow Clifford generators, the principal symbol of a corresponding covariant supercharge square, and its heat comparison remain separate algebraic and analytic questions.
