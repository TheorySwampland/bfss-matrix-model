# Slice density Casimir route

The physical slice target remains the full transported singlet heat comparison in [the task](live-graph-slice-task18.md). This note supplies a dimension estimate for a linear orbit determinant, as a possible ingredient in the reported true-density obstruction. It does not identify that determinant with the actual Haar-normalized restriction density.

## Linear determinant calculation

At fixed diagonal \(D\), let \(F\) denote the fast real color space of dimension \(d_F\), let \(\Omega\) be the root-frequency operator with \(\Omega\ge rI\), and let \(R:F\longrightarrow\mathfrak{su}(N)^9\) be the isometry given by the normalized diagonal orbit derivative. Write \(A(X)K=i[K,X]\), with all nine species retained. Extend color maps by zero when taking ambient traces. Consider the real matrix

\[
T(X)=R^*A(X)\Omega^{-1},\qquad
\|T-I\|\le\varepsilon<1.
\tag{1}
\]

Its determinant has constant positive sign in this neighborhood. With \(\partial_{Ia}A\) equal, up to an irrelevant sign, to \(\operatorname{ad}(t^a)\) in species \(I\), put \(U=\Omega^{-1}T^{-1}R^*\). Then

\[
\partial_{Ia}\log\det T
=\operatorname{Tr}(U_I\operatorname{ad}(t^a)).
\tag{2}
\]

In the real adjoint representation the basis matrices \(\operatorname{ad}(t^a)\) are Hilbert–Schmidt orthogonal with squared norm \(2N\). Bessel's inequality, with the transpose placed as required by the trace pairing, gives

\[
\sum_{I,a}|\partial_{Ia}\log\det T|^2
\le2N\|U\|_{\mathrm{HS}}^2
\le\frac{2Nd_F}{r^2(1-\varepsilon)^2}.
\tag{3}
\]

A restriction to any fixed orthonormal subspace of the fast configuration variables only decreases the left side. This avoids replacing a contracted gradient by \(d_F\) copies of a trace-norm estimate.

Since \(T\) is affine in \(X\) at fixed \(D,R,\Omega\),

\[
\partial_{Ia}^2\log\det T
=-\operatorname{Tr}\bigl[(T^{-1}R^*\partial_{Ia}A\,\Omega^{-1})^2\bigr].
\tag{4}
\]

For any real matrix \(B\), \(|\operatorname{Tr}B^2|\le\|B\|_{\mathrm{HS}}^2\). The adjoint Casimir identity \(\sum_a\operatorname{ad}(t^a)\operatorname{ad}(t^a)^*=2NI\) consequently gives

\[
\sum_{I,a}|\partial_{Ia}^2\log\det T|
\le\frac{2Nd_F}{r^2(1-\varepsilon)^2}.
\tag{5}
\]

The same bound on the absolute contracted second derivative holds along a fixed orthonormal fast normal subspace, by applying the squared-norm estimate to those derivative matrices before summation. Both allowances, divided by the kinetic mass \(N\), are \(O(N^2/r^2)\).

## Scope for the actual slice

This estimate is only for (1) with a fixed diagonal frame. A moving normal constraint \(d_{ij}(B)\cdot Y_{ij}=0\) can give a Schur correction involving the slow orbit component and the derivative of the constraint. The true coordinate Jacobian can therefore differ from \(\det T\). Haar localization may add another density factor. Neither is to be discarded.

Determine whether those additional derivatives admit the same contracted-Casimir estimates, using the full fast Gram cap and sparse slow row bound, and include derivatives of the actual normalized localization factor. A pointwise determinant ratio alone supplies neither (3) nor (5) for that true density. The useful scale is a contracted squared-gradient and Laplacian bound \(O(N^3/r^2)\), since the Hamiltonian divides it by \(N\). This note is a suggested algebraic ingredient, not a completed physical-density theorem.
