# Independent slow determinant derivative check

**Disposition: pass for the horizontal gradient.** The proposed route in [the slow derivative note](live-graph-density-slow18.md) gives an explicit bound for the residual ordinary coordinate determinant, with the actual projected normal connection. This review uses the full physical metric and retains the quadratic Schur correction. It does not identify a Haar restriction density, compute a contracted slow Hessian, or establish a physical heat inequality.

## Setup and bound

Use the real traceless Hermitian color metric from [the problem](../input/problem.md). Let \(F\) have real dimension \(m=d_F\), so there are \(m/2\) unordered fast roots. All fast frequencies satisfy \(\omega_e\ge r\). Write

\[
 Z=A+Y,\qquad
 R=A_D\Omega^{-1},\qquad
 E=R^*A_Z\Omega^{-1},\qquad
 B=P_0A_Y\Omega^{-1},
\]

\[
 V=I+E-B^*B,\qquad W=V^{-1},\qquad
 \phi=\log\det V,\qquad C=\|W\|.
\]

Here \(A_Xk=i[k,X]\), \(P_0\) projects onto diagonal tuples, \(A\) is slow and off diagonal, and \(Y\) is fast and satisfies \(d_{ij}\cdot Y_{ij}=0\). Suppose \(V\) remains in the positive-determinant neighborhood of the identity. If \(\|V-I\|\le\theta<1\), one may take \(C\le(1-\theta)^{-1}\).

Under the slow row cap and fast Gram cap, set

\[
 \alpha=\frac{2(\sqrt\Delta\,\sigma+\tau)}r,
 \qquad \eta=\frac{2\tau}r.
\]

Then \(\|E\|\le\alpha\), \(\|B\|\le\eta\), and \(\alpha+\eta^2<1\) is a sufficient invertibility condition. The horizontal diagonal derivative uses the normal-bundle connection \(P_d^\perp\delta Y=0\). With the flat physical metric on the slow base,

\[
 \boxed{
 \|\nabla_D^{\mathrm{hor}}\phi\|
 \le\frac{\sqrt{2Nm}\,C}{r}
 \left[\eta\sqrt{1+4\eta^2}+2(\alpha+\eta^2)\right].}
 \tag{1}
\]

Including the independent slow off-diagonal \(A\) directions gives

\[
 \boxed{
 \|\nabla_{\mathrm{slow}}^{\mathrm{hor}}\phi\|^2
 \le\frac{2NmC^2}{r^2}
 \left\{1+
 \left[\eta\sqrt{1+4\eta^2}+2(\alpha+\eta^2)\right]^2
 \right\}.}
 \tag{2}
\]

There is no upper fast-gap assumption. In particular, the diagonal part has an additional small factor when \(\sigma,\tau,\Delta\) are bounded and \(r\) grows. The leading factor \(\det\Omega\) has already been removed from \(\phi\); its derivatives are not included here.

## Ambient amplitude derivative

For a fixed diagonal frame and an ambient fast variation \(y\), put \(M_y=A_y\Omega^{-1}\). Since

\[
 \delta E=R^*M_y,\qquad \delta B=P_0M_y,
\]

the derivative of \(\phi\) is the real HS pairing of \(M_y\) with

\[
 Q=RW^*-B(W+W^*).
\]

This formula allows nonselfadjoint \(V\). The range of \(R\) is fast longitudinal, whereas the range of \(B\) is diagonal, so the two terms are HS-orthogonal. Consequently,

\[
 \|Q\|_{\mathrm{HS}}^2
 =\|W\|_{\mathrm{HS}}^2+
   \|B(W+W^*)\|_{\mathrm{HS}}^2
 \le mC^2(1+4\eta^2).
\]

The real adjoint Bessel estimate from [the Casimir check](live-graph-density-casimir-check18.md), with the right factor \(\Omega^{-1}\), therefore gives

\[
 \|\nabla_Y\phi\|^2
 \le\frac{2NmC^2}{r^2}(1+4\eta^2).
 \tag{3}
\]

This ambient estimate includes fast longitudinal variations, which are needed when differentiating the moving normal constraint. For slow off-diagonal variations of \(A\), \(B\) does not change; the same argument with only \(RW^*\) gives

\[
 \|\nabla_A\phi\|^2\le\frac{2NmC^2}{r^2}.
 \tag{4}
\]

## Normal connection

For a traceless diagonal tangent \(h=(h_i)\), the actual horizontal variation is

\[
 (n_Yh)_{ij}
 =-\frac{d_{ij}}{\omega_{ij}^2}
       ((h_i-h_j)\cdot Y_{ij}).
\]

The Gram cap implies \(\sum_j|Y_{ij}|^2\le\tau^2\). Ordered HS summation gives

\[
 \|n_Yh\|^2
 \le\frac1{r^2}\sum_{ij\,\mathrm{fast}}
       |h_i-h_j|^2|Y_{ij}|^2
 \le\frac{4\tau^2}{r^2}\|h\|^2.
\]

Thus the induced \(Y\) part of the horizontal covector has norm at most

\[
 \eta\,\|\nabla_Y\phi\|
 \le\frac{\sqrt{2Nm}\,C}{r}
       \eta\sqrt{1+4\eta^2}.
 \tag{5}
\]

No moving-normal derivative is omitted in this term.

## Root-local frame and frequency derivative

In the remaining partial derivatives hold \(A,Y\) fixed and vary \(D\). Write \(u_e=d_e/\omega_e\). On a real two-dimensional color root block, \(R_e\) is multiplication by \(-iu_e\), so

\[
 \|\delta R_e\|_{\mathrm{HS}}
 =\frac{\sqrt2\,|P_{u_e}^{\perp}\delta d_e|}{\omega_e}.
\]

For the frame term,

\[
 \delta_R\phi
 =\operatorname{Tr}(W\delta R^*A_Z\Omega^{-1})
 =\operatorname{Tr}(\delta R^*A_Z\Omega^{-1}W).
\]

Only the matching root block of \(A_Z\Omega^{-1}W\) enters this trace. That block has two input dimensions and operator norm at most \(\alpha C\), since \(\|A_Z\|\le2(\sqrt\Delta\,\sigma+\tau)\). It follows that the frame term has a root vector coefficient \(a_e^R\) satisfying

\[
 |a_e^R|\le\frac{2\alpha C}{\omega_e}.
 \tag{6}
\]

This step retains the inverse frequency next to the commutator map; it does not use a largest frequency.

For the frequency term, put \(\ell=\Omega^{-1}\delta\Omega\), a scalar on each real root block, and \(G=B^*B\). Direct differentiation gives

\[
 \delta_\Omega E=-E\ell,\qquad
 \delta_\Omega B=-B\ell,\qquad
 \delta_\Omega V=-E\ell+\ell G+G\ell.
\]

Therefore

\[
 \delta_\Omega\phi
 =\operatorname{Tr}\bigl[(-WE+GW+WG)\ell\bigr].
\]

The coefficient matrix has operator norm at most \(C(\alpha+2\eta^2)\). The trace of each two-dimensional real root block is bounded by twice this norm. Since \(\ell_e=u_e\cdot\delta d_e/\omega_e\), the corresponding vector coefficient obeys

\[
 |a_e^\Omega|
 \le\frac{2C(\alpha+2\eta^2)}{\omega_e}.
 \tag{7}
\]

In particular, both frequency derivatives of the quadratic Schur term are present. Combining (6)–(7), the frame and frequency covector has root coefficients

\[
 |a_e^R+a_e^\Omega|
 \le\frac{4C(\alpha+\eta^2)}{\omega_e}.
 \tag{8}
\]

## Incidence contraction

Choose one orientation for each unordered fast root. If a diagonal covector is written as \(\sum_e a_e\cdot(h_i-h_j)\), its squared physical norm is at most \(N\sum_e|a_e|^2\). Indeed, the fast-graph incidence operator has squared norm at most \(N\), because

\[
 \sum_{e\,\mathrm{fast}}|h_i-h_j|^2
 \le\sum_{i<j}|h_i-h_j|^2
 =N\sum_i|h_i|^2
\]

on the traceless diagonal space. Applying this to (8) gives

\[
 \begin{aligned}
 \|\nabla_D^{R,\Omega}\phi\|^2
 &\le16NC^2(\alpha+\eta^2)^2
       \sum_{e\,\mathrm{fast}}\omega_e^{-2}\\
 &\le\frac{8NmC^2}{r^2}(\alpha+\eta^2)^2.
 \end{aligned}
 \tag{9}
\]

Minkowski's inequality combines (5) and (9) into (1). The diagonal and slow off-diagonal base directions are orthogonal, so (4) then gives (2).

## Scope

The word horizontal here refers to the projected connection on the moving fast-normal bundle. The contraction uses the flat physical HS metric on the slow base; applying a different identified principal metric requires its own comparison. This calculation proves the proposed first-derivative scale for the ordinary residual determinant at orbit coordinate zero. It neither estimates the slow Laplacian nor includes the leading \(\det\Omega\), a normalized Haar localization, or a partition derivative. Those distinctions are necessary before forming a complete physical density allowance.
