# Rank-free weak-plane Hardy review

**Verdict: accepted.** Lacia freshly read every paragraph, all 39 numbered displays, and the unnumbered formulas of the complete [source](rank-free-weak-plane-hardy34.md). The accepted source SHA-256 is 7d5edc4fe8bcc10fba8a5f1a874eba37df5162a812cdf376253b7083cd0292c5. The three notation and prose corrections were read and reverse-hashed to the complete-read version. They supply the final vector argument in (16), state the convex derivative comparison precisely, and clarify the order of angular averaging. The final provenance-only replacement was then read and reverse-hashed to the accepted mathematical source; all 39 displays and every other paragraph were unchanged. No mathematical correction remains.

This is the sole full-file review. The reviewer independently derived the generalized adjoint identity and weighted Sylvester estimate during development, then checked the sphere consequences and the proposed soft-weight refinement. This records shared development followed by complete verification, without claiming blind discovery. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread for this continuation. The complete [earlier adjoint calculation](global-inertia-hardy27.md) was freshly read, and the complete [two-dimensional sphere-connection source](two-weak-charge-heat33.md) had already received this reviewer's full-file audit.

## Operator contraction

Displays (1)–(4) use the original real coordinates and physical coefficient \(1/(2N)\). The low cluster is separated from its complement throughout the stated open set, so its projection is smooth even at zero eigenvalues and internal crossings. The local frame is orthonormal for the real Hermitian color space. Its induced metric connection and all operator bounds are independent of the frame. The complementary space is nonempty because \(k<d\).

For an arbitrary Hermitian low vector, the bracket identity in (7) gives \(\operatorname{ad}_{\mathcal I_Xw}\), rather than a scalar multiple of \(\operatorname{ad}_w\). Applying the double-commutator product rule to \(A_w^2\) gives exactly the negative anticommutator in (8). The sign of its trace is not prescribed. The adjoint commutators are anti-self-adjoint, so their squared terms have the displayed positive form.

The derivative identity (9) has the correct minus sign on both terms. A trace-orthonormal Hermitian basis is a complex orthonormal basis after complexification. Thus summing the actual real coordinate directions gives precisely the complex Hilbert–Schmidt trace; there is no extra factor of two.

The mixed trace in (11) is the real part of \(\operatorname{Tr}_{\rm ad}(RA_wA_u)\). Writing the two Hilbert–Schmidt factors with \(R^{1/2}\), then using \(\|R\|\le h^{-1}\), proves the bound \(2N\eta\|w\|^2\). This requires neither a sign for the trace nor commutation of \(R\) with either adjoint operator.

Since \(R\mathcal I_X=\mathcal I_XR=Q\), the first trace in (12) is exactly \(\operatorname{Tr}_{\rm ad}(QA_w^2)\), bounded by the full Casimir trace. The other trace is controlled by the low energy of \(w\). These give the two bounds in (13). Taking the triangle inequality in the entire direct sum before squaring yields

\[
b(\eta)=2\bigl(\sqrt{1+2\eta}+\sqrt\eta\bigr)^2.
\]

The resulting inequality holds for every real low vector simultaneously, so it bounds one stacked linear operator. Its real quadratic-form bound also extends to the complexification. It does not estimate diagonal entries and then take a trace over the low cluster.

Differentiating the spectral invariance equation gives the separated Sylvester equation in (15). The Neumann series has the correct sign and order of its left and right factors. After multiplying the output by \(S^{1/2}\), its \(r\)-th stacked term has norm at most

\[
\|S^{-r}\|\,\|\mathcal W\|\,\|H^r\|
\le\eta^r\|\mathcal W\|.
\]

This proves convergence in operator norm and the simultaneous bound in (16), without counting either input or output dimensions. At \(\eta\le1/16\), the coefficient is at most \(32(19+6\sqrt2)/225<896/225<4\). Positivity gives \(D\ge hC\). Thus (3) is uniform in every permitted cluster dimension.

## Sphere identity and ordinary Hardy bound

The covariant derivative calculation in (18) retains all off-plane terms. Substitution of the differentiated invariance equation gives \(36NI_k+\{C,H\}-2D\). The anticommutator is bounded below by \(-2\|C\|\|H\|I_k\), whose cost is \(N/2\). The remaining cost is \(8N\), leaving \(55N/2\).

For a horizontal unit vector, its ambient derivative is orthogonal to the low cluster, so the first energy derivative differentiates only the inertia. This proves both gradient bounds in (19) without an eigenvector assumption. The estimate \(55N/2-8\ge20N\) holds for every \(N\ge2\), giving the stated regularized logarithmic Laplacian.

Each local horizontal vector field subtracts a skew-matrix rotation field on the sphere. Rotations have zero divergence for normalized sphere measure. The base derivative has zero divergence for the original Euclidean measure. All \(O(k)\) transitions preserve this density, including orientation reversal. For \(k=1\), the fiber has two equally weighted points and the rotation term vanishes. Therefore the horizontal formal adjoint is its negative in every case.

The ground-state identity (20) follows by integration by parts with this precise measure. It does not commute horizontal derivatives and introduces no curvature correction or vertical kinetic term. The exponent \(5N/4\) gives exactly \(25N^2/[2(E+\delta)]\) in (21). A fiber-constant lift preserves both norm and gradient energy because the fiber measure has total one. Division by \(2N\) gives the coefficient \(25N/4\) in (22). Pointwise \(E\le\lambda_k\) gives the second inequality.

The extended angular inverse-energy function is measurable through its monotone regularization. The argument proves the stronger angular-average bound in (5), as well as the displayed inverse-\(\lambda_k\) consequence. No sphere heat trace or physical multiplicity is used.

## Compact angular cutoff

For \(k\ge2\), the normalized measure of a cap with angular radius \(r\) is the displayed polar integral. On \(0\le r\le1\), the bound \(\sin\theta\ge\theta/2\) gives exactly \(a_kr^{k-1}\). A vector in the cap moves by Hilbert–Schmidt distance at most its angular displacement. The diffuse-direction hypothesis therefore makes the cutoff equal to one throughout the cap of radius \(K^{-1/2}\), proving (24). At \(k=2\), the constant is \(1/\pi\). At \(k=1\), both points have the same operator norm, the cutoff equals one, and the normalizer is exactly one.

The horizontal derivative of the operator norm is bounded by the norm of the ambient horizontal motion. Equation (3), the cutoff derivative bound, and its scale \(\sqrt K\) give the raw row \(16NK/h\). The exact normalization identities in (25) have the stated negative Fisher term. Only one inverse cap volume occurs. The physical remainder after division by \(2N\) is \(8a_k^{-1}K^{(k+1)/2}/h\). It vanishes in the actual \(k=1\) lift, although the displayed common upper bound remains valid.

The weak-gradient argument for \(\mu\) is selection-free. Parallel transport identifies entire unit spheres. For any base velocity \(b\), Cauchy–Schwarz bounds the transported vector's squared ambient velocity by \(|b|^2\langle v,Cv\rangle\). The operator norm is one-Lipschitz in Hilbert–Schmidt norm. Taking infima in both directions gives the same local Lipschitz bound for \(\mu\), and almost-everywhere differentiation proves (26). No unique or differentiable minimizer is required.

Exact normalization cancels the lift's kinetic cross term for arbitrary complex coefficient vectors. On its support, the refined logarithmic gradient bound and exponent \(5NK/128\) give \(25N^2K/[64(E+\delta)]\). Multiplication by \(1/(2N)\) gives \(25NK/128\) in (29). The weighted inverse-energy strengthening stated after that display is also valid. Restricting to \(\lambda_k<2\varepsilon\) gives the coefficient \(25NK/(256\varepsilon)\) in (30).

The source correctly retains the full cap-volume cost and does not assert positivity of this floor for arbitrary parameters. At fixed \(k,h\), the stated condition for its remainder to be negligible is the exact ratio of its two terms.

## Weak divergence and soft angular weight

Hilbert–Schmidt normalization gives \(1/N\le G\le1\). Squaring the operator norm and using the connection bound gives \(|\nabla^hG|^2\le16NG/h\). Thus \(G^{-1}\) is locally Lipschitz on the whole bundle. For every fixed positive regularizer, \(Y_\delta\) in (31) is locally Lipschitz, and its weak divergence differentiates \(G\) only once.

The product rule gives all three subtractions in (32). In detail, the logarithmic Laplacian contributes \(16GE/[N(E+\delta)]\), the mixed first derivative of \(G\) contributes at most \(16\sqrt{E/(Nh)}\), and the square of the vector field contributes \(8E/(E+\delta)\). The stated uniform bounds reduce their sum to at most \(16+2\sqrt2\). The remaining bracket is \(23/2-2\sqrt2>8\), yielding the lower bound \(4N^2/[G(E+\delta)]\).

For a compactly supported bundle form vector, weak integration by parts with the divergence-free horizontal fields gives the exact completion of squares in (33). The mixed term is the derivative of its squared Hilbert norm, so arbitrary complex coefficients are retained. Local Lipschitz regularity of the vector-field coefficients suffices. No second derivative of the operator norm, smoothing across its eigenvalue crossings, or angular support restriction is needed.

The cap estimate in (34) is used only for a lower bound on the positive normalizer. On that cap \(KG<9\), hence \(\mathcal Z_X(s)\ge b_{k,K}e^{-9s}\). The two-point case also satisfies this bound. The parameter \(s\) depends only on \(k,K\), so no base derivative of \(s\) enters.

For the convex function \(\log\mathcal Z_X(t)\), its derivative at \(s>0\) is at least the secant slope from zero. Since \(\mathcal Z_X(0)=1\), this gives

\[
\langle KG\rangle_s
\le-\frac{\log\mathcal Z_X(s)}s
\le9+\frac{\log(1/b_{k,K})}s
\le10.
\]

The convex reciprocal inequality then gives \(\langle G^{-1}\rangle_s\ge K/10\). This moment is not assumed to remain valid under an inverse-energy reweighting. Instead, the pointwise bound \(E\le\lambda_k\) is used first, exactly as the source specifies. The average of \(1/[G(E+\delta)]\) is consequently bounded below by \(K/[10(\lambda_k+\delta)]\). This avoids any independence or correlation assumption.

The derivative of the normalized exponential weight has the exact centered form

\[
D_\alpha w_s
=-\frac{sK}{2}w_s
\bigl(D_\alpha G-\langle D_\alpha G\rangle_s\bigr).
\]

Its integrated squared row is therefore the variance in (36). The bound on \(\nabla^hG\) and the just-proved mean of \(G\) give \(40s^2KN/h\). Its physical cost is \(20s^2K/h\), and normalization again cancels the kinetic cross term.

Combining this row with (33) gives \(NK/[5(\lambda_k+\delta)]\). The limit proves (37), and the further eigenvalue restriction gives \(NK/(10\varepsilon)\) in (38). These constants retain the original kinetic normalization.

For (39), the sphere-area ratio is at least \(1/\pi\), because its reciprocal is an integral bounded by \(\pi\). Thus \(a_k^{-1}\le\pi(k-1)2^{k-2}\le2^{2k}\) for \(k\ge2\). It follows that

\[
\log(1/b_{k,K})
\le2k\log2+\frac{k-1}{2}\log K
\le2k\log(2K).
\]

The right side exceeds one, and the same bound holds for \(k=1\), where \(s=1\). This proves the polynomial remainder in (39). Its negligibility condition is sufficient by direct division by the positive term in (38). The source separately requires comparison with \(N^2\) before inferring any superextensive floor.

## Dirichlet domain and scope

For compact base support inside the separated-cluster region, the entire sphere fiber is retained and admits a finite collection of compact local charts. The regularized positive scalar functions are smooth even at \(E=0\). The hard-cutoff normalizer is bounded below by its cap estimate, and the soft normalizer is strictly positive. Both normalized lifts are locally Lipschitz and have the stated uniform horizontal derivative rows.

The horizontal ground-state identity extends to these compact Lipschitz vectors by weak integration by parts or local \(H^1\) approximation. Its support-dependent potential bound is used only where the compact-cutoff lift is nonzero. For the soft lift, the vector-field lower bound holds everywhere, and the positive lower bound for \(G\) makes its weak completion of squares legitimate on the same compact support.

Both lifts are independent of the regularizer. Monotone convergence therefore applies to the nonnegative inverse-energy terms. Approximation in the ordinary base Dirichlet form, followed by lower semicontinuity or Fatou's lemma, proves every stated inequality on its complete domain. No set of zero eigenvalues, zero-energy fiber, or internal crossing is deleted. No boundary regularity is needed.

Gauge averaging is compatible with every domain and scalar quantity, and preserves compact support inside the invariant open sets. The estimates are componentwise before this restriction, so the entire fermion fiber and any finite carrier space remain valid coefficients. The auxiliary sphere introduces no physical state count.

The final scope is correct. The connection estimate is uniform in the separated-cluster dimension, while the soft concentration refinement has the explicit polynomial dependence displayed in (39). The source proves neither a geometric classification for arbitrary cluster dimension nor a heat comparison or actual Gibbs localization. A three-dimensional traceless kernel can arise from a nonabelian \(M_2\) commutant, so the earlier abelian three-block argument is not automatically extended. No unrestricted rank, mass-removal, or low-temperature limit is inferred.
