# Tree normal frame review

This is an independent full-source review of [Tree normal frame obstruction](tree-normal-frame-obstruction.md), including its 21 numbered equations. The complete [entry](../ENTRY.md) was read. The verdict is **pass**, with one corrected transcription error: the positive interior-shell term in source equation (13) needed an explicit plus sign. The review concerns the infinite bounded-operator model; the finite expander realization requires its separate argument.

## Equation coverage

| Source equation | Check | Verdict |
| --- | --- | --- |
| (1)–(4) | Orthogonal range decomposition, imaginary-coordinate projection, Kato generator and endpoint sign | Pass |
| (5)–(9) | Hermitian coefficient pair, scalar quadratic sum, Hilbert–Schmidt orbit decomposition and tree spectral gap | Pass |
| (10)–(13) | Finite-rank input, both matrix endpoint norms, commutator divergence and shell signs | Pass after transcription correction |
| (14)–(19) | Rate-six heat kernel, Poisson estimate, exact Green function, shell occupation and inverse-square-root lower bound | Pass |
| (20)–(21) | Actual-frame endpoint growth and scalar adaptive squeeze | Pass |

## Frame identity

In the decomposition \(\operatorname{Ran}L_\perp\oplus W\), with the first factor identified with \(W\) by \(R=L_\perp G^{-1/2}\), the path column is \((G^{1/2},it)\). Its range projection is exactly source (2). The unitary
\[
M_t=\exp\!\left(i\,\arctan(tG^{-1/2})\,\sigma_x\right)
\]
maps the projection at zero to that at \(t\), starts at the identity, and has no diagonal connection term: direct differentiation gives \(\dot M_tM_t^*=[\dot P_t,P_t]\). Its infinite endpoint is \(i\sigma_x\). Taking the adjoint, as required by the original frame convention, yields
\[
VY=\left((1-L_\perp G^{-1}L_\perp^*)Y,\,-iG^{-1/2}L_\perp^*Y\right).
\]
The zero-range complement remains fixed. This is the actual Kato transport, including its phase, rather than a separately chosen normal-space isometry. Boundedness of \(G\) and its positive lower bound justify the operator-norm endpoint.

## Hilbert-space gap

For \(A=B=(\operatorname{Re}U_j,\operatorname{Im}U_j)_{j=1}^3\), the paired derivative square is \(2-\operatorname{Ad}U_j-\operatorname{Ad}U_j^*\). The matrix units \(|x\rangle\langle xz|\), with fixed \(z\), form invariant orthonormal copies of \(\ell^2(\mathbb F_3)\). Thus the full Hilbert–Schmidt operator is a direct sum of \(6-\mathsf A\), not merely an operator with the same diagonal restriction.

For the adjacency bound, orient the tree toward an end. The parent pullback has norm \(\sqrt5\) and its adjoint sums children, so \(\|\mathsf A\|\le2\sqrt5\). The displayed radial test vector has squared norm \(1+6K/5\) and adjacency pairing \(12K/\sqrt5\), confirming the sharp endpoint. Therefore \(G\ge(6-2\sqrt5)1\). The bounded identity intertwiner is not Hilbert–Schmidt and introduces no zero vector into this operator domain.

## Input and divergence

Writing \(E_j=U_jD_j\), the two source components are \((E_j^*-E_j)/2\) and \(i(E_j^*+E_j)/2\). Both are anti-Hermitian. Their squared column sum equals
\[
\frac12(E_jE_j^*+E_j^*E_j)
=\frac12(U_jD_j^2U_j^*+D_j^2)\le1.
\]
Summing three pairs gives the stated \(\sqrt3\) bound. Anti-Hermiticity makes the corresponding row square identical. The support condition confines both endpoints of each included edge to the radius-\(R\) ball, so every component has finite rank and is an admissible Hilbert–Schmidt input.

The pair of commutators reduces to \(U_jD_jU_j^*-D_j\). For the sign convention \(D_j(x)=|x|-|g_jx|\), this counts outward minus inward included edges. The root has six outward edges, an interior non-root point has five outward and one inward edge, and a boundary point only its inward edge. This verifies
\[
L_\perp^*Y
=\operatorname{diag}\!\left(6\,1_{\{r=0\}}+4\,1_{\{1\le r<R\}}-1_{\{r=R\}}\right).
\]
The negative shell sign is essential and was retained throughout the heat estimate.

## Lower bound

The heat semigroup of \(6-\mathsf A\) is the rate-six continuous-time random walk. Distance is bounded by the jump count, so for \(t\le R/12\) the probability of remaining at distance less than \(R\) is at least \(1/2\). The positive interior part of the divergence therefore contributes at least \(4\sqrt{R/12}\) to its inverse-square-root heat integral before the factor \(1/\sqrt\pi\).

The proposed Green function \(g_r=(5/24)5^{-r}\) is square summable, obeys the homogeneous difference equation away from the root, and has \((6-\mathsf A)g(e)=1\). The gap identifies it uniquely with the inverse-Laplacian kernel. Multiplying by the shell size \(6\cdot5^{R-1}\) gives exactly \(1/4\), so the negative shell has weighted occupation at most \(2+1/4\). Subtraction yields
\[
(\Delta^{-1/2}h_R)(e)
\ge\frac{2}{\sqrt{3\pi}}\sqrt R-\frac9{4\sqrt\pi}.
\]
Each heat integral here acts on a finitely supported vector and converges in \(\ell^2\); root evaluation is continuous in that norm. Discarding the remaining positive contribution does not presume positivity of the entire integrand.

The ninth component of \(VY\) is this diagonal operator times \(-i\). Both the row and column matrix norms dominate its root entry, proving endpoint divergence for the fixed model. Finally \(\sum A_I^2=3I\) makes \(V^*PV=(\omega^2+3\kappa)I\) exactly, since \(V^*V=I\). The adaptive coordinate map is therefore a fixed scalar multiple of \(V\), with the same divergence.

## Scope

No infinite-dimensional Gaussian measure or thermal trace enters the argument. The result concerns this particular Kato frame and its specified adaptive coordinate map on bounded coefficient operators. It does not contradict the Hilbert–Schmidt isometry or finite-\(p\) Schatten estimates. A finite-dimensional realization must separately preserve the full rectangular gap, spectator adjoint gap, trace constraints, radial core and local functional-calculus limit; a simple finite square compression with \(A=B\) would not suffice.

