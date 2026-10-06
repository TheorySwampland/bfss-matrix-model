# Broad curvature resolvent review

Lacia independently audited all 35 numbered equations in the consolidated [broad curvature resolvent derivation](live-broad-resolvent18.md), including its transcription of the sections “Direct squared-product identity” and “Actual precision resolvent parametrix” in [the broad curvature response](live-broad-curvature-response18.md). The [metric-product semigroup derivation](live-broad-semigroup18.md) supplies explicit constants, and the completed [ordered scalar-inertia theorem](../work/ordered-gap-inertia-inverse.md) supplies the completely bounded scalar semigroup input. The completed bosonic and heat sources were left unchanged.

**Verdict: passed.** On the stated ordered spectral box and commutator-column restriction, arbitrary fixed transverse size is allowed. Under \(r^3\ge2C_1\rho\), the actual precision satisfies

\[
\|(A+u)^{-1}\|_{\rm rc}\le\frac{2M}{r+u},\qquad u\ge0,
\]

with exactly the constants stated in the response. An independent delegated check, with its own algebra checker, also verified the precision parametrix after taking the scalar-inertia and metric-product semigroup bounds as inputs. The present review checks those inputs' use as well. The same delegated check subsequently passed the consolidated actual-curl resolvent and Volterra formulas (18)–(27).

## Squared-product identity

With \(F_{ij}=[D_i,D_j]\), the actual curl has entries \(K_{ij}=\delta_{ij}\Lambda-D_jD_i\), hence

\[
K=\Lambda_8-DD^*+F.
\]

Expanding its product with \(G\) gives exactly

\[
KG=\Lambda_8+[\Lambda,D]e^{-2}D^*+FG
=\Lambda_8+F+Te^{-2}D^*,
\]

where

\[
T_i=[e^2,D_i]+\sum_jD_j[D_j,D_i]
=[\Lambda,D_i]+\sum_jF_{ij}D_j.
\]

The cancellation uses \(\Lambda-D^*D=e^2\); it does not move \(e\) through any transverse difference. Hilbert adjunction gives the corresponding formula for \(GK\).

Each \(i[D_I,D_J]\) is again a Hermitian left-minus-right difference. The established scalar-recentering argument therefore bounds its row/column operator norm by its Hilbert operator norm, at every matrix amplification. The physical curvature hypothesis consequently gives \(\|[D_I,D_J]\|_{\rm rc}\le\rho/r\). This inference uses the actual difference structure and is not an assertion for arbitrary Hilbert operators.

The 28 antisymmetric spatial coefficient matrices each have Euclidean norm one. Thus \(\|F\|_{\rm rc}\le28\rho/r\). Each component of \(T\) has norm at most \((2a+7b)\rho\); summing eight components and using \(\|D^*\|_{\rm rc}\le8br\) yields

\[
\|KG-\Lambda_8\|_{\rm rc},\quad
\|GK-\Lambda_8\|_{\rm rc}
\le C_0\frac\rho r,
\qquad C_0=28+128ab+448b^2.
\]

The adjoint orientation has the same bound by its direct product expansion. No unproved adjoint isometry in the row/column operator norm is needed.

## Semigroup and complete bound

The scalar-inertia completely bounded semigroup bound applies to \(\Lambda\) and to \(e^2\) separately. It implies the diagonal tuple row and column bounds by embedding each rectangular row or column into a matrix amplification and compressing. All component difference and scalar spatial estimates likewise persist at every amplification.

Bounded perturbation around \(\Lambda_8\) therefore gives the asserted semigroup bound for both \(KG\) and \(GK\). Since \((AG)^2=KG\), \((GA)^2=GK\), and both \(AG\) and \(GA\) are similar to the positive frequency matrix, they are the respective principal square roots. Positive subordination is legitimate even though the products are not Hilbert self-adjoint. If \(\vartheta=C_0\rho/r^3<1\), it gives

\[
\|e^{-tAG}\|_{\rm rc},\quad
\|e^{-tGA}\|_{\rm rc}
\le e^{-r\sqrt{1-\vartheta}\,t}.
\]

The integral majorants are uniform in rank and amplification. In particular, the argument does not require a small transverse amplitude or simultaneous diagonalization.

## Metric power and actual curl

The metric Woodbury formula is exact for every \(t\ge0\). Its middle inverse is a scalar inertia with ordered gap \(\sqrt{1+t}\,r\), giving the stated two-term resolvent bound. In the negative-power integral, the first term contributes one and the second contributes \(64sb^2\), because

\[
\frac{\sin(\pi s)}\pi\int_0^\infty
\frac{t^{-s}}{(1+t)^2}\,dt=s,
\qquad 0<s<1.
\]

Thus both half-power constants in (16) check. The value bound for \(AG\) uses \(\|\Lambda\|_{\rm cb}\le(a^2+8b^2)r^2\) and the negative half-power integral for \(KG\); multiplying by \(G^{-1}\) gives the stated actual precision value bound.

The actual-curl right and left parametrices are exact with the displayed order. The left formula remains valid at the same complex \(z\), since \(D^*(K+z)=(e^2+z)D^*+T^*\); there is no need to replace \(z\) by its conjugate in that identity. With \(v=r^2+\operatorname{Re}z\), the defect is bounded by \(C_0\rho/(rv)\). Neumann inversion therefore changes the denominator to

\[
v-C_0\rho/r=\alpha+\operatorname{Re}z,
\]

proving both inequalities in (22) and the negative-power consequence for \(0<s<1\).

The Volterra residual in (24) has exactly the three displayed plus terms. The coefficient of its \(t e^{-r^2t}\) majorant splits as

\[
(128ab+896b^2)+(128ab+448b^2)
=256ab+1344b^2.
\]

The weighted residual integral is exactly bounded by \(\delta_\sigma\), while the weighted supremum of the candidate semigroup is at most \(1+64b^2/(1-\sigma)\). Applying the convolution inequality on finite time intervals permits absorption when \(\delta_\sigma<1\), and then passage to all times gives (27). No prior uniform bound on the actual curl semigroup is assumed. This optional actual-curl estimate has its stated stronger threshold; it is not inferred from the constant-prefactor resolvent bound alone.

## Precision approximation

Put \(L=\Lambda^{1/2}\). The commutator estimate

\[
\|[\Lambda,D_i]\|_{\rm rc}\le2(a+7b)\rho
\]

and the exact Sylvester equation for \([L,D_i]\) give

\[
\|[L,D]\|_{\rm rc}\le J\frac\rho r,
\qquad J=8(a+7b).
\]

The adjoint row has the same direct bound. For \(X=AG-L_8\), the exact equation

\[
(AG)X+XL_8=KG-\Lambda_8
\]

gives \(\|X\|_{\rm rc}\le C_0\rho/r^2\) whenever \(\vartheta\le1/2\). Woodbury yields \(G^{-1}=I-D\Lambda^{-1}D^*\) and \(\|G^{-1}\|_{\rm rc}\le M=1+64b^2\). The self-adjoint candidate \(A_0=L_8-DL^{-1}D^*\) then satisfies the exact ordered identity

\[
L_8G^{-1}-A_0=-[L,D]\Lambda^{-1}D^*.
\]

It follows that \(\|A-A_0\|_{\rm rc}\le C_A\rho/r^2\), with \(C_A=C_0M+8bJ\). Positivity of the candidate is not required.

## Actual precision parametrix

For \(T_u=e^2+uL\), the finite-dimensional Trotter product combines the completely bounded semigroups of \(e^2\) and \(L\), giving \(\|T_u^{-1}\|_{\rm cb}\le(r^2+ur)^{-1}\). No commutation of these two operators is assumed. Applying the limit separately at every amplification and then taking the supremum suffices; uniform convergence of the Trotter approximation is unnecessary.

With \(R_u=(L+u)^{-1}\), the exact right parametrix is

\[
P_u=(I+DT_u^{-1}D^*)R_{u,8},
\qquad \|P_u\|_{\rm rc}\le\frac M{r+u}.
\]

Its defect is exactly

\[
(A_0+u)P_u-I=[L,D]T_u^{-1}D^*R_{u,8}.
\]

The cancellation follows from \((L+u)-L^{-1}(\Lambda-e^2)=L^{-1}T_u\), with this precise order. The two error contributions obey the more informative bound

\[
\|(A+u)P_u-I\|_{\rm rc}
\le\frac{8bJ\rho}{r(r+u)^2}
+\frac{C_AM\rho}{r^2(r+u)}
\le C_1\frac\rho{r^3},
\]

where \(C_1=C_0M^2+8bJ(1+M)\ge C_0\). Thus \(r^3\ge2C_1\rho\) simultaneously validates the preliminary condition \(\vartheta\le1/2\) and the Neumann inverse with norm at most two. The correct inverse order is

\[
(A+u)^{-1}=P_u\bigl((A+u)P_u\bigr)^{-1},
\]

which proves the claimed \(2M/(r+u)\) bound. All powers of \(r\), the dependence on \(u\), and the constants in this conclusion check.

## Scope

The audit establishes value, resolvent, fractional-power, and stated semigroup control at curvature-restricted base points, for every fixed \(a,b\). It does not differentiate the curvature hypothesis, infer directional derivative bounds solely from values on that restricted set, or audit the separate derivative assembly. The consolidated note correctly distinguishes the actual-curl heat threshold from the metric-product and precision-resolvent thresholds. No canonical source was edited.
