# Moving normal determinant candidate

This is a proposed extension of the [linear determinant calculation](live-graph-density-casimir18.md), to be checked against the exact conventions of the ongoing physical slice proof. It is not a claim about the Haar-normalized restriction density.

## Coordinate Schur complement

Use the real ambient Hilbert–Schmidt inner product and \(A_XK=i[K,X]\). Let \(P_0\) project onto all nine diagonal color components, let \(R=A_D\Omega^{-1}\), and define

\[
B(Y)=P_0A_Y\Omega^{-1},\qquad
T=R^*A_{D+A+Y}\Omega^{-1}.
\tag{1}
\]

The normal constraint is \(A_D^*Y=0\). Differentiating in the diagonal base direction \(\delta D\) gives

\[
R^*\delta Y=-\Omega^{-1}A_{\delta D}^*Y
=\Omega^{-1}A_Y^*\delta D
=B(Y)^*\delta D.
\tag{2}
\]

The middle equality follows from cyclicity:
\(\langle A_{\delta D}K,Y\rangle=-\langle\delta D,A_YK\rangle\).
The normal-frame derivative has additional fast-normal components, but these can be eliminated by the independent normal fiber columns in a coordinate determinant. Derivatives in the off-diagonal slow \(A\) coordinates do not move the constraint.

At orbit coordinate \(K=0\), the diagonal component of the weighted fast-orbit column is exactly \(B(Y)\): diagonal commutators with \(D\) vanish, and \([K_F,A_S]\) has zero diagonal because the root supports are disjoint. Subtracting the base columns to eliminate this component therefore suggests the residual longitudinal matrix

\[
\boxed{\qquad V=T-B(Y)^*B(Y).\qquad}
\tag{3}
\]

In local orthonormal fast-normal fiber coordinates the full ordinary coordinate Jacobian at \(K=0\) should consequently have the absolute determinant of (3), times \(\det\Omega\), when the orbit coordinate is unweighted; with \(q=\Omega K\), only \(|\det V|\) remains. Check this against the actual chart and orientation. It is a coordinate-volume calculation, not a quotient by the slow graph subspace.

The Gram row cap suggests \(\|B(Y)\|\le2\tau/r\), by applying the weighted graph-gradient estimate to \(B^*\delta D\). Thus \(\|V-I\|\le\|T-I\|+4\tau^2/r^2\). Smallness supplies invertibility. Its fast derivatives at fixed base are explicit:

\[
\partial_aV=\partial_aT-B_a^*B-B^*B_a,
\qquad
\partial_a^2V=-2B_a^*B_a,
\quad B_a=P_0A_{e_a}\Omega^{-1}.
\tag{4}
\]

## Contracted derivative scale

The Bessel estimate from the earlier note also applies to the linear map \(Y\mapsto B(Y)\): for any compatible matrix \(Q\),

\[
\sum_a|\operatorname{Tr}(Q^*B_a)|^2
\le\frac{2N}{r^2}\|Q\|_{\mathrm{HS}}^2.
\tag{5}
\]

Here summing over all nine ambient coordinate species is an upper bound on a fixed normal-fiber contraction. Equations (4)–(5), \(\|V^{-1}\|\le C\), and \(\|B\|\le2\tau/r\) therefore give the candidate scale

\[
|\nabla_Y\log\det V|^2
\le C'\frac{Nd_F}{r^2}\left(1+\frac{\tau^2}{r^2}\right).
\tag{6}
\]

For the contracted Hessian use
\(\partial_a^2\log\det V=\operatorname{Tr}(V^{-1}\partial_a^2V)-\operatorname{Tr}[(V^{-1}\partial_aV)^2]\).
The adjoint Casimir bounds the sum of squared derivative matrices by \(O(Nd_F/r^2)\), with the same harmless \(\tau/r\) factor. Even the coarse Casimir estimate for \(\sum_a\|B_a\|_{\mathrm{HS}}^2\) suffices. Hence the prospective allowance is again \(O(Nd_F/r^2)\). No exact constant is asserted here pending review.

This could resolve fast derivatives of the ordinary coordinate Jacobian while retaining the moving-normal correction exactly. It leaves the normalized Haar localization factor, slow derivatives, and transport of the actual supercharge/localized physical form as separate questions. The coarea or restriction density must first be identified; the ordinary Jacobian calculation alone does not do that.

## Finite-rank numerical check

An independent direct ambient-coordinate determinant calculation was run at N=3,4,5, with a path as slow graph and two deterministic random seeds per rank. It constructs an orthonormal traceless Hermitian basis, all nine diagonal vectors, the full fast-normal fiber, all slow slice tangent columns including the longitudinal second fundamental form, and the weighted fast orbit columns. The absolute determinant of the complete square coordinate differential agrees with det(V) to relative error below 1.3e-14 in all six cases. Finite differences of the logarithmic determinant along random normal directions agree with the explicit first derivative from equation (4) to absolute error below 2.6e-12. This checks the proposed Schur sign and coordinate normalization numerically; it is not a proof of the dimension estimate or an identification of the physical density. The reproducible [diagnostic script](../work/check-graph-slice-schur.py) was executed with `uv run --with numpy`.
