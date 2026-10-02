# Native screen corner derivative review

This independently reviews all eighteen equations, the scalar normalization, the normal-connection convention, the product-section identity, and the full normal completion in [Native screen corner derivative](native-screen-corner-derivative.md). The complete [entry](../ENTRY.md), [native energy source and review](native-screen-energy.md), [inverse-moment source](native-screen-inverse-moment.md), [normal frame source](normal-screen-frame.md), [normal cutoff Gram](normal-cutoff-gram.md), and [fixed spectator tube](fixed-spectator-tube.md) were read.

**Verdict: pass.** The source proves the stated covariant corner derivative of the uncharged normalized scalar vacuum, with physical allowance \(234nq/c\). The proof includes the scalar Gram exactly and requires no bound on the corner amplitude. It does not control a charged operator Gram, a raw frame derivative without its connection, or the remaining full tube Hamiltonian.

## Ambient input

The positive gap in (1) makes \(L\) injective, so its complex normal space has dimension \(9nq-nq=8nq\). Concatenating its nine blocks is an exact complex Hilbert–Schmidt isometry into \(M_{n,9q}(\mathbb C)\). Thus the inverse-moment theorem applies at every base point, independently of the orientation of the actual normal subspace.

The inverse-moment source was checked in full. Its zero-extended ambient density is even, log-concave, compactly supported, and \(C^2\) at \(p>2\). The Prékopa marginal has a maximum at the zero translate. Differentiating it gives the full ambient tensor inequality
\[
p\,\mathbb E[\nabla u\otimes\nabla u]
\preceq\mathbb E\operatorname{Hess}u.
\]
This supplies the normal gradient components which are absent from an integration by parts performed only inside the section.

Taking its ambient trace, using \(p\mathbb ET=nr\), and applying \(T^2\le s(U-T)\) gives
\[
(p-s)\mathbb EU\le ns+\frac{n^2r}{p}.
\]
This is exactly (6). For \(r=8q\), \(s=9q\), and \(p=18q\), it becomes
\[
\mathbb EU\le n+\frac{4n^2}{81q}
\le\frac{13n^2}{81q}.
\]
The last step uses \(n\le n^2/(9q)\), which follows from \(9q\le n\). This verifies (7).

An independent Brascamp–Lieb derivation gives the same ambient inequality. For a fixed real ambient vector \(\nu\), the score \(F_\nu(Y)=D_\nu u(VY)\) is odd. If \(H=\operatorname{Hess}u\), then
\[
\bigl|\nabla_YF_\nu\bigr|^2_{(V^*HV)^{-1}}
=\nu^*HV(V^*HV)^{-1}V^*H\nu
\le \nu^*H\nu.
\]
The inequality holds because \(H^{1/2}V(V^*HV)^{-1}V^*H^{1/2}\) is an orthogonal projection. Brascamp–Lieb therefore gives \(\mathbb E F_\nu^2\le p^{-1}\mathbb E\nu^*H\nu\). It can be applied first on the smooth convex symmetric sublevels of \(u|_{\operatorname{Ran}V}\), then passed to the full domain. The boundary version used here is [Kolesnikov–Milman, Theorem 1.2(1), \(N=\infty\), and Remark 1.3](https://arxiv.org/pdf/1310.2526), checked on printed pages 4–6. Here \(u-\|Z\|_{\rm HS}^2\) is convex by the series of convex Schatten powers, so the restricted Hessian is positive and nonzero sublevels have smooth boundary. The weighted score-square and Hessian entries are integrable adjugate expressions times a nonnegative power \(g^{p-2}\). This alternate audit assumes no ambient inverse moment.

The real gradient in (8) is \(2ZR/a^2\). Its square is
\[
\frac4{a^4}\operatorname{Tr}(RZ^*ZR)
=\frac4{a^2}\operatorname{Tr}(R^2-R),
\]
so the factor four and the radius scaling are correct.

## Shape and connection

Differentiating \(V^*V=I\) makes \(\alpha_H=V^*\partial_HV\) anti-Hermitian. The longitudinal projection is \(LG^{-1}L^*\). Applying it to the derivative of \(L^*V=0\) gives
\[
LG^{-1}L^*\partial_HV=-LG^{-1}D_H^*V.
\]
The complementary part is \(V\alpha_H\), proving (9). When the input coordinate is parallel, \(\partial_HY=-\alpha_HY\); its contribution cancels this intrinsic frame rotation and leaves exactly (10).

This is a covariant normal derivative. It is not the raw derivative in a global frame. The source explicitly states the corresponding scalar wavefunction connection \(\partial_H-\mathsf D(\alpha_H)\), so no frame-connection term is silently omitted.

Taking the real inner product of (10) with the ambient gradient gives (11), including its sign and the absence of an extra factor two. The operator identity
\[
(G^{-1}L^*)(G^{-1}L^*)^*=G^{-1}
\]
proves its norm bound \(c^{-1/2}\).

For fixed spatial index \(I\), the real linear functional on a Hermitian variation is represented by the traceless Hermitian projection of \(Z_IX^*\). Parseval in the real trace-orthonormal basis therefore gives the first line of (12), and contractivity of that projection gives its second line. Consequently
\[
\sum_jf_j^2
\le\sum_I\|Z_IX^*\|_{\rm HS}^2
\le\sum_I\|Z_I\|_{\rm op}^2\|X\|_{\rm HS}^2
\le9a^2\|X\|_{\rm HS}^2.
\]
Combining this with (8) and (11) proves (13). There is no sum of \(n^2\) separate operator-norm estimates and therefore no additional factor of \(n\).

## Scalar Gram

The complex anti-Hermitian matrix \(\alpha_H\) defines a real skew-symmetric vector field, hence a divergence-free coordinate rotation. Its integral against the derivative of a compactly supported scalar density is zero. Thus differentiating \(\mathcal I=\int e^{-pu}\) using the normal connection gives
\[
\partial_H\mathcal I=-p\,\mathcal I\,\mathbb Ef_H.
\]
Differentiating the positive square-root normalization gives exactly the second identity in (14):
\[
\nabla_H^{\rm N}\varphi_A
=-\frac p2(f_H-\mathbb Ef_H)\varphi_A.
\]
This retains the scalar Gram derivative and centers the actual shape score.

The variance identity in (15) is exact; discarding its mean-square subtraction is an upper bound. Combining (13) and (7) gives
\[
\sum_j\|\nabla_j^{\rm N}\varphi_A\|_2^2
\le \frac{9(18q)^2}{c}
\left(n+\frac{4n^2}{81q}\right)
=\frac{2916nq^2+144n^2q}{c}.
\]
Since \(q\le n/9\), this is at most \(468n^2q/c\), proving (3). Multiplication by the corner coefficient \(1/(2M)\), followed by \(n/M\le1\), gives (4) with the stated constant \(234\). The source correctly distinguishes this coefficient from the cross-coordinate coefficient \(1/(4M)\).

The unnumbered vertical refinement after (4) also passes. At fixed \(A\), the scalar normalization is constant in the fiber coordinate and the restricted gradient is the orthogonal projection of the ambient gradient. Therefore
\[
\|\nabla_Y\varphi_A\|_2^2
=\frac{p^2}{4}\mathbb E|\nabla_Yu|^2
\le\frac{p^2}{4}\mathbb E|\nabla_Zu|^2
=\frac{p^2}{a^2}\mathbb EU.
\]
Substitution of (7) and multiplication by \(1/(4M)\) give
\[
T_{\rm cross}(\varphi_A)
\le\frac{4n^2q+81nq^2}{Ma^2}
\le\frac{13nq}{a^2}.
\]
The last step uses \(81nq^2\le9n^2q\) and \(n/M\le1\). This improves the previous vacuum constant \(17\) without changing the weight, support, or normalization.

The boundary justification passes. The density exponent is \(18q\), and the amplitude exponent is \(9q\ge9\). Both zero extensions have the regularity needed for first base differentiation. Their support, pulled back by any local smooth isometry, lies in the common compact ball \(\|Y\|_{\rm HS}\le a\sqrt s\). Derivatives are bounded by determinant and adjugate polynomials multiplied by nonnegative determinant powers. Positivity of \(\mathcal I\) follows from positivity of the weight near the origin. Thus the normalized derivative exists locally in \(L^2\), differentiation under the integral is valid, and no boundary distribution or lower Gram estimate is needed.

The radius is fixed in the corner variable. Its factor \(a^2\) in the color contraction cancels the \(a^{-2}\) in the ambient score moment. This verifies the asserted radius independence and also the warning that a varying radius would introduce another term.

## Product section

The weight, scalar normalization, and real vector-field derivative are all real. Metric compatibility and unit normalization give zero real part of \(\langle\varphi_A,\nabla_j^{\rm N}\varphi_A\rangle\); reality makes the entire inner product zero, proving (16). This last step is necessary because a purely imaginary Berry term would otherwise remain in a product derivative.

Expansion of the tensor-product derivative now has vanishing mixed term:
\[
\|\nabla_j(\varphi_A\otimes\psi)\|^2
=\|\nabla_j\psi\|^2
+\|\psi\|^2\|\nabla_j^{\rm N}\varphi_A\|^2.
\]
Summing proves (17), with no loss in the coefficient of the input kinetic term. A separate metric Hilbert bundle or complete fermion factor causes no change in this argument. The source restricts this conclusion to the bundle kinetic form before the tube inverse metric and half-density factors are inserted.

## Full normal completion

This completion requires the additional regular-spectator hypothesis now stated explicitly in the source: the joint commutant of \(B\) is scalar, equivalently the positive adjoint gap in equation (1) of [fixed-spectator-tube.md](fixed-spectator-tube.md). The map
\(\Gamma_B:(Y_I)_I\mapsto\sum_I[B_I,Y_I]\)
from nine traceless Hermitian spectator blocks has rank \(q^2-1\), because its adjoint has kernel equal to the traceless joint commutant. Hence its kernel has real dimension \(9(q^2-1)-(q^2-1)=8(q^2-1)\). Without this hypothesis that dimension claim fails; for example, \(B=0\) and \(q>1\) give dimension \(9(q^2-1)\). The cross-normal estimates, including constants \(13\) and \(234\), use only the cross gap and remain valid without spectator regularity.

The normal conditions in the fixed-spectator tube source require scalar \(AA\) blocks, the cross constraint \(L^*Z=0\), the spectator constraint \(\sum_I[B_I,Y_{BB,I}]=0\), and total tracelessness. The spectator traceless constraint and the relative scalar generators depend only on the fixed spectator and the ranks. They therefore define fixed ambient diagonal subspaces as \(A\) varies.

A constant vector in either such subspace has zero ambient derivative and remains normal. Derivatives of cross vectors remain off-diagonal, orthogonal to both fixed diagonal subspaces. Thus the corner normal connection has no mixing with these factors, and their fixed scalar wavefunctions add zero corner derivative.

The full support and vertical estimates were checked against equations (16)–(17) of the normal cutoff Gram source. The cross vacuum at radius \(a/3\) has block operator norms at most \(a/3\); the two fixed factors have block norms strictly less than \(a/3\). Their sum lies strictly inside full block radius \(a\). The dimensions add to \(16nq+8(q^2-1)+9\), including the absent spectator traceless block when \(q=1\).

The vertical cross bound is \(Cnq/a^2\), with only a fixed factor from the radius reduction. The remaining vertical cost is
\[
\frac{C}{Ma^2}\left(q^3+1+\frac1q\right)
\le \frac{C'nq}{a^2},
\]
using \(1\le q\le n\le M\). The scalar tensor factors are normalized, and the cross corner bound is radius independent. This proves both inequalities in (18), including the unchanged corner constant.

## Scope

All estimates are pointwise in the fixed-spectator chart and extend to corner-integrated forms under the stated uniform gap and integrability assumptions. The source does not infer an orbit derivative estimate, a tube half-density estimate, or a complete interacting energy comparison from them.

The scalar Gram proof does not apply to the native charged operator Gram, and the ambient log-concavity argument is not asserted for a polynomial-weighted charged density. Those remaining limitations are stated accurately. The result is a proved compact scalar-vacuum derivative estimate, not a charged recovery theorem or a resolution of the prescribed BFSS limits.
