# Residual determinant slow derivative route

This is a proposed estimate for the ordinary residual determinant in [the Schur candidate](live-graph-density-schur18.md), awaiting the geometry team's complete verification. The independent discovery of that Schur formula makes the slow derivative worth treating with its root structure rather than a global trace-norm bound.

Write \(V=I+R^*A_{A+Y}\Omega^{-1}-B^*B\), \(B=P_0A_Y\Omega^{-1}\), and suppose \(\|V-I\|<c<1\). Factor the leading base density \(\det\Omega\) out first. Its logarithmic derivatives are not part of \(\phi=\log\det V\).

## Three derivative contributions

For an off-diagonal slow variation of \(A\), the frames and \(\Omega\) are fixed. The adjoint Bessel bound already gives a contracted gradient of order \(N\dim(F)/r^2\).

For a horizontal diagonal variation, separate the induced change of \(Y\) from the changes of \(R\) and \(\Omega\). The normal horizontal variation has only the second-fundamental-form part. Its map from the diagonal tangent has operator norm at most \(2\tau/r\). Composing the ambient \(Y\) logarithmic gradient estimate with this map preserves the required scale, with an additional factor \(4\tau^2/r^2\).

The remaining frame and frequency terms are root local. Each \(\partial R\) is a root-block map proportional to \(\delta d_{ij}/\omega_{ij}\); each \(\partial\Omega^{-1}\) contributes the logarithmic frequency differential \(\delta\omega_{ij}/\omega_{ij}\). After cyclically placing the root-local derivative last in \(\operatorname{Tr}(V^{-1}\partial V)\), only the corresponding finite root block of the other matrix is needed. Its trace is bounded by the operator norms, rather than the full \(\dim(F)\) trace norm. For instance the inverse-frequency term contains

\[
-\operatorname{Tr}\!\left[V^{-1}(T-I)
                  \Omega^{-1}\partial\Omega\right].
\]

Each root coefficient here is \(O(\|V^{-1}\|\,\|T-I\|/\omega_{ij})\). The analogous \(R\) and quadratic \(B\) coefficients should be checked in the same order, retaining the inverse frequency next to the commutator map.

Finally, a collection of root vector coefficients \(a_{ij}\) gives a diagonal covector by the incidence map of the fast graph. Its squared norm satisfies the elementary bound

\[
\sum_i\left|\sum_j a_{ij}\right|^2
\le N\sum_{i,j}|a_{ij}|^2.
\]

With one bounded finite block per root and \(\omega_{ij}\ge r\), this gives \(O(N\dim(F)/r^2)\), rather than the \(O(\dim(F)^2/r^2)\) produced by a global trace estimate. Keeping the small factors from \(T-I\) may improve this further, but is unnecessary for the intended normalized scalar budget.

## Remaining distinction

These three contributions concern the ordinary coordinate determinant at orbit coordinate zero. They do not control a Haar normalization factor or the derivatives of a partition used to restrict the full physical norm. The fast Schur determinant and these root-local slow estimates should be completed as one independent lemma before any physical density is identified with it.
