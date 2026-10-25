# Exact moving density bound

The scalar density of the moving intrinsic normal slice can be removed without a relative slow kinetic loss. The exact correction is bounded below by \(-C_\kappa n\Delta/(Ng^2)\). The normal kinetic coefficient and the coefficient of the complete modified slow momentum both remain one.

The comparison retains the modified slow momentum as a first-order quadratic-form operator, including its normal derivative mixing and gauge charge. It does not replace that momentum by the independent internal block momentum or by a symmetrized connection without its divergence correction. The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new deduction without independent review.

The geometric identity and notation come from [moving normal slice density](moving-normal-slice-density.md). The additional algebraic divergence estimate is proved in [normal connection divergence](normal-connection-divergence.md). The argument below supplies the collective slow second-derivative bound needed to avoid the earlier Young-inequality loss.

## Local data

Work at local rank \(n\), ambient coefficient \(N\ge n\), and a fixed block partition. Let \(\mathfrak k\) and \(\mathfrak m\) be its diagonal and offblock color spaces, and put

\[
\Delta=\dim\mathfrak m,
\qquad q=n-\max_p n_p,
\qquad nq\le\Delta.
\tag{1}
\]

For a block-diagonal tuple \(b\), use the real orbit maps

\[
G=G_b,\quad H=G_Y,\quad M=G^*G\succeq g^2I,
\quad R=M^{1/2},\quad U=GR^{-1},
\quad P_H=I-UU^*\text{ on }\mathfrak m^9.
\tag{2}
\]

The moving bundle constraint is \(G_b^*Y=0\). All points lie in the tube

\[
\max_I\|Y_I\|_{\rm op}\le K,
\qquad
\kappa=6K/g,
\qquad
 a=1-\kappa-\kappa^2>0.
\tag{3}
\]

All constants below may depend on a fixed upper bound for \(\kappa\) satisfying (3), but not on rank or on the largest eigenvalue of \(M\).

Let \(P_k\) project onto \(\mathfrak k^9\), and define

\[
\begin{aligned}
A&=U^*HR^{-1},& B&=P_kHR^{-1},& C&=P_HHR^{-1},\\
L&=I+A,& \mathsf Q&=L^2+B^*B,& T_0&=\mathsf Q^{-1}(I+L).
\end{aligned}
\tag{4}
\]

The density is

\[
\boxed{
 j=\frac{\det J}{\det(M)^{1/2}},
\qquad J=M+G^*H-H^*P_kH,
\qquad W=j^{1/2}.
}
\tag{5}
\]

On the bundle, \(J=RFR\) with \(F=I+A-B^*B\succeq aI\). The formula in (5) also gives a smooth real scalar extension near each bundle point, because its determinant remains positive there; the extension need not be symmetric off the bundle.

Choose an orthonormal constant slow basis \(e_a\in\mathfrak k^9\). The differential part of the complete modified slow momentum is the tangent vector field

\[
V_a=(e_a,Z_a),
\qquad
Z_a=Z e_a,
\qquad
\boxed{Z=(U+CT_0)B^*.}
\tag{6}
\]

Thus \(Z\) is the sum of the vertical normal-bundle lift \(UB^*\) and the normal derivative correction \(CT_0B^*\). In the orthonormal normal-bundle coordinates of the earlier note,

\[
\widehat p_{s,a}=-iV_a+\mathcal A_a,
\qquad \mathcal A_a^*=\mathcal A_a,
\tag{7}
\]

where \(\mathcal A_a\) is the retained gauge-charge multiplier. This is the same coefficient ordering as the actual Gauss reduction. No symmetric ordering of \(V_a\) is imposed in (7).

The exact physical kinetic inequality before density conjugation is

\[
\boxed{
T[f]\ge\frac1{2N}\int j
\left[|\nabla_Yf|^2+\sum_a|\widehat p_{s,a}f|^2\right]db\,dY.
}
\tag{8}
\]

## Casimir row bound

Put \(E_a=G_{e_a}\). The trace-metric adjoint Casimir gives the operator row and column bounds

\[
\boxed{
\sum_aE_a^*E_a\preceq18nI,
\qquad
\sum_aE_aE_a^*\preceq2nI.
}
\tag{9}
\]

The first sum has nine spatial directions; the second acts separately on each spatial output component. Restricting the slow basis or the offblock input can only decrease the positive sums.

For a matrix family \((X_a)\), write

\[
\|(X_a)\|_{\rm rc}
=\max\left\{
\left\|\sum_aX_a^*X_a\right\|^{1/2},
\left\|\sum_aX_aX_a^*\right\|^{1/2}
\right\}.
\]

Left and right multiplication by fixed bounded matrices, finite sums, and convergent integrals obey their usual norm inequalities in this family norm. Equation (9) therefore gives \(\|(E_a)\|_{\rm rc}\le\sqrt{18n}\).

If \(Z\) is any linear map from the slow coefficient space to the spatial-color space, then the same positive-sum argument, applied to its Gram matrix, gives

\[
\boxed{\|(G_{Ze_a})\|_{\rm rc}\le\sqrt{18n}\,\|Z\|.}
\tag{10}
\]

This estimate does not sum separate bounds for each slow coordinate.

## Collective polar derivative

Only the slow component of \(V_a\) differentiates \(G\). Let \(U_a=\partial_aU\), and let \(\Theta_a=U^*U_a\), which is skew adjoint. Differentiation of the polar factorization gives

\[
\begin{aligned}
U_a&=P_HE_aR^{-1}+U\Theta_a,\\
R\Theta_a+\Theta_aR&=U^*E_a-E_a^*U.
\end{aligned}
\tag{11}
\]

The second equation has the convergent solution

\[
\Theta_a=\int_0^\infty
 e^{-tR}(U^*E_a-E_a^*U)e^{-tR}\,dt.
\]

Using (9) inside this integral proves

\[
\|(U_a)\|_{\rm rc}\le C\frac{\sqrt n}{g}.
\]

Also \(R_a=U^*E_a-\Theta_aR\), so

\[
\partial_aR^{-1}
=-R^{-1}U^*E_aR^{-1}+R^{-1}\Theta_a.
\]

Consequently,

\[
\boxed{
\|(U_a)\|_{\rm rc}\le C\frac{\sqrt n}{g},
\qquad
\|(\partial_aR^{-1})\|_{\rm rc}
\le C\frac{\sqrt n}{g^2}.
}
\tag{12}
\]

No factor involving \(\|G\|\) or the largest gap occurs.

The pointwise bounds in (3)–(4) give

\[
\|A\|,\|B\|,\|C\|\le\kappa,
\qquad
\|T_0\|\le\frac{2+\kappa}{(1-\kappa)^2},
\qquad
\|Z\|\le C_\kappa.
\tag{13}
\]

Furthermore,

\[
\|H\|_{\rm HS}^2\le2n|Y|^2,
\qquad
\boxed{\|B\|_{\rm HS}+\|Z\|_{\rm HS}
\le C_\kappa\frac{\sqrt n}{g}|Y|.}
\tag{14}
\]

Since \(V_aH=G_{Z_a}\), equations (10)–(13), the product rule, and the inverse derivative of \(\mathsf Q\) prove

\[
\boxed{
\|(V_aA)\|_{\rm rc}
+\|(V_aB)\|_{\rm rc}
+\|(V_aC)\|_{\rm rc}
+\|(V_aT_0)\|_{\rm rc}
\le C_\kappa\frac{\sqrt n}{g}.
}
\tag{15}
\]

For clarity, the only differentiated factors here are \(U\), \(R^{-1}\), \(H\), and \(P_H=I-UU^*\). The first two use (12), the third uses (10), and each undifferentiated \(HR^{-1}\) has norm at most \(\kappa\). Thus the displayed family bound follows term by term with a fixed number of products. The inverse derivative \(V_a\mathsf Q^{-1}=-\mathsf Q^{-1}(V_a\mathsf Q)\mathsf Q^{-1}\) has the same bound because \(\mathsf Q\succeq(1-\kappa)^2I\).

## Mean acceleration

The ordinary ambient acceleration of the tangent fields in (6) has no slow component. Its total normal-coordinate component is

\[
\mathfrak a=\sum_a V_aZ_a.
\]

Write \(Z=(U+CT_0)B^*\). Its product derivative splits as

\[
\mathfrak a
=\sum_a[V_a(U+CT_0)]B^*e_a
+(U+CT_0)\sum_a(V_aB^*)e_a.
\tag{16}
\]

The first term is bounded by the row norm from (12), (15), times the Hilbert–Schmidt column norm \(\|B\|_{\rm HS}\). For the second term, differentiate \(B^*=R^{-1}H^*P_k\):

\[
\boxed{
\sum_a(V_aB^*)e_a
=\sum_a(\partial_aR^{-1})H^*e_a
-R^{-1}\sum_aE_a^*Z_a.
}
\tag{17}
\]

The minus sign uses the exact bracket identity \(G_{Z_a}^*e_a=-G_{e_a}^*Z_a\). The first sum in (17) is bounded by the row norm in (12) and \(\|H^*P_k\|_{\rm HS}\le\sqrt{2n}|Y|\). The second uses (9) and (14). Equations (12)–(17) prove

\[
\boxed{\left|\sum_aV_aZ_a\right|
\le C_\kappa\frac n{g^2}|Y|.}
\tag{18}
\]

This calculation includes the derivatives caused by the normal component of \(V_a\); those are contained in \(V_aH=G_{Z_a}\). A separate unestimated moving-frame acceleration has not been omitted.

## Trace Hessian

Put \(f=\log W=\tfrac12\log\det J-\tfrac14\log\det M\), using the extension (5). At a bundle point take an ambient direction \((v,z)\), and write

\[
E=G_v,
\qquad F_z=G_z,
\qquad X=ER^{-1},
\qquad Z'=F_zR^{-1}.
\]

Along the corresponding straight ambient path,

\[
\begin{aligned}
\delta M&=E^*G+G^*E,& \delta^2M&=2E^*E,\\
\delta J&=E^*G+G^*E+E^*H+G^*F_z
-F_z^*P_kH-H^*P_kF_z,\\
\delta^2J&=2E^*E+2E^*F_z-2F_z^*P_kF_z.
\end{aligned}
\tag{19}
\]

All traces below are evaluated at the bundle point, where \(J^{-1}\) is positive. The positive \(E^*E\) term in the first trace combines with its cross term to give

\[
\frac12\operatorname{Re}\operatorname{tr}(J^{-1}\delta^2J)
\ge-\frac32\operatorname{tr}(J^{-1}F_z^*F_z).
\]

The positive term \(\tfrac14\operatorname{tr}[(M^{-1}\delta M)^2]\) can be retained and then dropped from a lower bound. Also,

\[
\|R^{-1}(\delta J)R^{-1}\|_{\rm HS}
\le(2+\kappa)\|X\|_{\rm HS}
+(1+2\kappa)\|Z'\|_{\rm HS}.
\]

It follows that the ambient Hessian has the explicit lower estimate

\[
\begin{aligned}
D^2f[(v,z),(v,z)]\ge{}&
-\frac{3}{2a}\|Z'\|_{\rm HS}^2
-\frac12\|X\|_{\rm HS}^2\\
&-\frac1{2a^2}
\left[(2+\kappa)\|X\|_{\rm HS}
+(1+2\kappa)\|Z'\|_{\rm HS}\right]^2.
\end{aligned}
\tag{20}
\]

For nonsymmetric off-bundle variations, the elementary inequality \(\operatorname{tr}(T^2)\le\|T\|_{\rm HS}^2\) suffices in this lower bound. No positivity of an off-bundle extension is assumed beyond its determinant being locally positive.

Apply (20) with \((v,z)=(e_a,Z_a)\), sum over \(a\), and use (9)–(10). This gives

\[
\boxed{
\sum_aD^2f[V_a,V_a]
\ge-C_\kappa n\operatorname{tr}M^{-1}.
}
\tag{21}
\]

The acceleration contribution to the actual second derivative is explicit:

\[
\sum_a V_a^2 f
=\sum_aD^2f[V_a,V_a]+D_Yf[\mathfrak a].
\tag{22}
\]

The trace-gradient identity from the earlier density note gives

\[
|D_Yf|+\left(\sum_a|V_af|^2\right)^{1/2}
\le C_\kappa\sqrt{n\operatorname{tr}M^{-1}}.
\tag{23}
\]

## Rank bound for the remaining product

Every offblock \(Y_I\) has rank at most \(2q\). To see this, decompose relative to the largest block and its rank-\(q\) complement. The largest diagonal block of \(Y_I\) is zero, so the kernel inside that block has dimension at least \(n-2q\). Thus

\[
\boxed{|Y|^2\le18qK^2.}
\tag{24}
\]

Combining (1), (3), (18), (23), and \(\operatorname{tr}M^{-1}\le\Delta/g^2\) yields

\[
|D_Yf[\mathfrak a]|
\le C_\kappa\frac{n\Delta}{g^2}.
\tag{25}
\]

Consequently,

\[
\boxed{\sum_aV_a^2\log W
\ge-C_\kappa\frac{n\Delta}{g^2}.}
\tag{26}
\]

The final estimate is a uniform-gap bound. A sharper weighted inverse-inertia trace is not asserted for the acceleration term.

## Divergence and exact scalar correction

Relative to the reference measure \(db\,dY\), the ordinary horizontal normal connection has zero divergence. The divergence of \(V_a\) is therefore exactly the fiber divergence of its additional normal component \(CT_0B^*e_a\). The separate algebraic calculation proves

\[
\boxed{
\left(\sum_a|\operatorname{div}V_a|^2\right)^{1/2}
\le C_\kappa\frac n{g^2}|Y|.
}
\tag{27}
\]

Equations (23)–(24) then give

\[
\left|\sum_a(\operatorname{div}V_a)V_a\log W\right|
\le C_\kappa\frac{n\Delta}{g^2}.
\tag{28}
\]

The coefficient-one correction now follows by exact integration by parts. Since the charge multiplier \(\mathcal A_a\) in (7) is Hermitian and \(V_a\log W\) is a real scalar,

\[
W\widehat p_{s,a}W^{-1}\psi
=\widehat p_{s,a}\psi+i(V_a\log W)\psi.
\]

Its scalar cross term with \(\mathcal A_a\) has zero real part. Integrating the derivative cross term gives

\[
\boxed{
\begin{aligned}
\int j\sum_a|\widehat p_{s,a}(W^{-1}\psi)|^2
={}&\int\sum_a|\widehat p_{s,a}\psi|^2
+\int U_s|\psi|^2,\\
U_s={}&\sum_a\left[
V_a^2\log W+(\operatorname{div}V_a)V_a\log W
+(V_a\log W)^2\right].
\end{aligned}
}
\tag{29}
\]

Retaining the nonnegative last square and using (26), (28) proves

\[
\boxed{U_s\ge-C_\kappa\frac{n\Delta}{g^2}.}
\tag{30}
\]

No Young parameter and no kinetic-only coefficient loss is used.

## Actual local form

The previously derived exact fiber correction satisfies
\(\Delta_YW/W\ge-C_\kappa n\operatorname{tr}M^{-1}\).
Combining it with (8), (29), and (30), and then taking Dirichlet form closure, gives

\[
\boxed{
WTW^{-1}[\psi]
\ge\frac1{2N}\int
\left[|\nabla_Y\psi|^2+
\sum_a|\widehat p_{s,a}\psi|^2\right]db\,dY
-C_\kappa\frac{n\Delta}{Ng^2}\|\psi\|^2.
}
\tag{31}
\]

The original multiplication potential and Yukawa term are unchanged by the scalar density transformation.

For example, combine (31) with [intrinsic normal nonlinear completion](intrinsic-normal-nonlinear-completion.md). In that note's notation, let \(H_f\) be the physical frozen quadratic normal Hamiltonian, \(D_b\) its nonnegative vacuum-debt bound, \(0<\lambda<1\) its complete normal coefficient loss, and \(E_{\rm int}\) its additive interaction debt. Then the actual local form satisfies

\[
\boxed{
WH_{\rm phys}W^{-1}
\succeq H_{{\rm slow},\widehat p}
+(1-\lambda)H_f
-\lambda D_b-E_{\rm int}-E_{\rm dens},
\qquad
E_{\rm dens}=C_\kappa\frac{n\Delta}{Ng^2},
}
\tag{32}
\]

where

\[
H_{{\rm slow},\widehat p}[\psi]
=\frac1{2N}\sum_a\|\widehat p_{s,a}\psi\|^2
+\langle\psi,(V_{\rm slow}+F_{\rm slow})\psi\rangle.
\]

The complete slow kinetic, quartic, and Yukawa coefficients remain their original ones. The statement is local on the common physical chart core, with the normal tube and nonlinear-completion hypotheses imposed together.

## Ordering and transfer boundary

The reference momentum in (29)–(32) is the original first-order expression \(-iV_a+\mathcal A_a\), used through its positive squared norm. If it is replaced by the symmetric expression \(-i(V_a+\tfrac12\operatorname{div}V_a)+\mathcal A_a\), an additional scalar contribution involving \(V_a\operatorname{div}V_a\) must be retained. No estimate for that extra derivative is supplied here. Such a replacement is not needed for (31).

Equation (32) transfers the normal polynomial comparison to the actual moving physical chart and removes the earlier kinetic-only density loss. It still contains the full modified slow operator. Its normal derivative mixing, gauge-charge multiplier, and normal-bundle connection have not been discarded or identified with a product slow trace. The covariant slow heat comparison, quantitative chart coverage, residual representation bookkeeping, and any angular radial subtraction remain distinct requirements for the global thermal proposition.
