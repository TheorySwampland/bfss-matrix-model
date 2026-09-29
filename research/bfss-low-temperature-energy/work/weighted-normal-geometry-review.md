# Weighted normal geometry review

The complete [weighted geometry and physical heat theorem](weighted-normal-geometry.md) passes independent root review. The full source was checked against the [regular metric](normal-tube-metric-review.md), [horizontal Jacobian proof](horizontal-jacobian-bound.md), [complete regular heat argument](regular-tube-heat.md), and new [weighted fiber comparison](weighted-normal-quartic.md). The result concerns the stated injective open normal domain and its full singlet Dirichlet trace. It does not alone give an upper bound on the original Gibbs position probability.

## Color and curvature

For one Hermitian root pair, direct multiplication of the two orthonormal real color generators gives its weighted contribution to the adjoint quadratic form. Summing pairs yields

\[
\sum_{\alpha,s}w_\alpha\|[t_{\alpha,s},Z]\|^2
=2z^{\mathsf T}\mathsf L_Dz+
\sum_{i\ne j}(r_i+r_j)|Z_{ij}|^2.
\]

The graph Laplacian satisfies \(r_i\le\Lambda\), \(\Lambda\le2r_*\), and \(\Lambda\le N/\rho^2\). Thus the full contraction is at most \(2\Lambda\|Z\|^2\). The exact identity includes the diagonal part of \(Z\); omitting it would invalidate its use for general shape derivatives.

The shape block has squared Hilbert–Schmidt norm at most \(2\|C_Z\Omega^{-1}\|_{\rm HS}^2\), so its linear map from normal vectors has norm squared at most \(4\Lambda\). Minimality permits the replacement \(A^{-1}\mapsto A^{-1}-1\) in differentiating \(\log\det A\), giving

\[
\|\nabla_Y\ell\|\le\frac{4\Lambda}{1-\kappa}\|Y\|.
\]

This contraction bound is not itself a sum over all normal vectors. The complete curvature needs its separate count. A fixed real root-orbit direction receives Cartan evaluation covariance \(2\,1_p\), of which \(p-1\) spatial directions remain after normal projection. Counting two real root generators and two mixed orders gives exactly \(8(p-1)S_2\). For orbit-orbit inputs, sum the second root tangent before bounding the first root denominator. Its unit spatial vector has squared norm one, so the color sum is at most \(2N\) by the full adjoint Casimir. The result is \(4NS_2\), and hence

\[
\|\mathrm{II}\|^2\le4(N+16)S_2\qquad(p=9).
\]

At an exactly collinear base the orbit accelerations have the common spatial direction and are tangent. The source correctly treats the resulting equality \(\|\mathrm{II}\|^2=64S_2\) as a pointwise check, not as an open base for a physical trace theorem.

The vertical scalar formula therefore gives

\[
V_J\ge-\frac{256(N+16)}{121N}S_2
\]

on the stated \(1/32\) cone. The factor \(1/(4N)\), both real root generators, and the unordered sum defining \(S_2\) are consistent.

## Horizontal derivative

The orbital derivative is determined by gauge invariance and the compensating normal rotation. Full color Parseval and the operator-norm bound on \(Y\) give

\[
\|\nabla_{\rm orbit}^h\ell\|^2
\le\frac{4pa^2}{\rho^2}\|\nabla_Y\ell\|^2.
\]

There is no extra color-dimension factor in this step. The minimum gap remains in this coefficient; the improvement comes from the complete shape contraction.

For a Cartan variation, the normalized root frame is intrinsically parallel. The two real root copies give

\[
\|\Omega'\Omega^{-1}\|_{\rm HS}^2,\ \|U'\|_{\rm HS}^2
\le2\sum_{a<b}\frac{|H_a-H_b|^2}{\omega_{ab}^2}
\le2\Lambda\|H\|^2.
\]

Normal parallel transport contributes \(Y'=UW^*H\). With \(b=2\sqrt p\,a/\rho\) and \(u=\sqrt{2\Lambda}\|H\|\), both terms in \(W'\) are bounded by \(bu\). In differentiating the shape matrix, the block-linear map applied to \(W'\) has Hilbert–Schmidt norm at most \(\sqrt2\|W'\|_{\rm HS}\), since the Cartan and orbit projections are orthogonal. The remaining \(U'^*W\) costs at most \(bu\). This verifies the improved coefficient \(2\sqrt2+1\).

The log-determinant derivative is then bounded as a functional of the complete Cartan vector \(H\). Taking its operator norm already gives the norm of the full Cartan gradient; summing a further tangent dimension would be erroneous. Together with the orbital estimate, this yields the source's coefficient \(16p^2(22+8\sqrt2)\). At \(p=9\), \(a\le\rho/32\), and \(\kappa=5/16\), the rounded constants are

\[
|\nabla^h\ell|^2\le N\Lambda^2\rho^2/10,
\qquad
|A^{-1}\nabla^h\ell|^2\le N\Lambda^2\rho^2/5.
\]

The same Young inequality as in the original horizontal proof retains coefficient \(64/(441N)\) and costs \(\Lambda^2\rho^2/40\). The remaining connection is unitary; the real Jacobian drift has actually been controlled.

## Actual form and trace

Using \(\Lambda^2\rho^2\le2Nr_*\) and \(S_2\le Nr_*/2\), the complete geometric scalar is bounded by

\[
\left[\frac{128}{121}(N+16)+\frac N{20}\right]r_*<10Nr_*
\qquad(N\ge2).
\]

The weighted fiber comparison requires its separate condition \(\eta\le2^{-18}\). Its reference quartic scalar satisfies

\[
\mathcal B\le\frac{57}{4N}\sum_a
\left(\sum_{b\ne a}\omega_{ab}^{-1}\right)^2
\le\frac{57(N-1)}{2N}S_2.
\]

Thus \(\mathcal E_{\rm w}\le(65593/2)S_2\le(65593/4)Nr_*\). Adding the geometric cost gives less than \(16409Nr_*\), with the full \(N_b/4+7F_{\rm exc}/8\) retained. All original mass terms split positively into base and normal parts.

On \(r_*\le R_2<\infty\), the shift is bounded at fixed rank and the minimum root gap is automatically positive. The compact-core form comparison therefore closes on the specified Dirichlet domain. It does not require an upper bound on the largest frequency. Such an upper bound is needed only locally on compact base sets for the form-core exhaustion, where it follows from continuity.

The gauge quotient and base Jacobian remain those of the regular commuting manifold. The positive scalar from \(J_0=\prod_{a<b}\omega_{ab}^2\) can be dropped. Extending to full normal fibers and forgetting residual torus and Weyl conditions is a favorable domain enlargement; it introduces no extra permutation factor.

The retained fiber trace has the precise root factor

\[
\left(\frac{1+e^{-7\beta\omega/8}}
{1-e^{-\beta\omega/4}}\right)^{16}
\le\coth(\beta\omega/8)^{16}.
\]

For \(z>0\), \(e^{2z}-1\ge2z^2\), so \(\log\coth z\le z^{-2}\). Hence its total logarithm is at most \(1024S_2/\beta^2\le512NR_2/\beta^2\). All Cartan fermions contribute \(256^{N-1}\).

The fixed isotropic Hermite projections are parallel under orthogonal normal transport. Fiber min–max, finite-bundle Feynman–Kac with unitary transport, and Schatten Hölder therefore give the stated uniform fiber factor. The previous compact-base form exhaustion applies without alteration. The remaining scalar Cartan oscillator has kinetic coefficient \(1/(8N)\), frequency \(m/2\), and \(9(N-1)\) real coordinates. This verifies the complete actual trace bound

\[
Z^D_{\Omega,N,m}(\beta)
\le
e^{16409\beta NR_2+512NR_2/\beta^2}
256^{N-1}[2\sinh(\beta m/4)]^{-9(N-1)}.
\]

## Scope

Strict separation of projections onto one spatial axis defines an open region in the full nine-dimensional Cartan base. Its other eight directions remain unrestricted, and joint distances dominate projected distances. The inverse-square row and weighted fermion bounds in the separated-pair example therefore hold on that full-dimensional region, with no exactly collinear support assumption.

The theorem also permits rank-dependent row bounds; its displayed finite-rank inequality, rather than a fixed-parameter asymptotic, is the authoritative statement in that case. For example, \(R_{2,N}=o(N)\) makes its normalized logarithmic upper bound at most zero at fixed \(m,\beta\). This remains a local Dirichlet conclusion. An actual Gibbs probability estimate requires a further justified localization and entropy or trace argument. The source makes no full thermal-limit or global coverage claim.
