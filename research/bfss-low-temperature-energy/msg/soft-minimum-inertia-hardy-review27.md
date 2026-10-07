# Soft minimum inertia Hardy review

The complete [source](soft-minimum-inertia-hardy27.md), including every paragraph and all twenty-two numbered displays, passes review. For the stated integers \(p=\lceil4\log(2N)\rceil\) and \(k(p+1)\le N/2\), it proves

\[
\int_{\{\lambda_{k+1}>g\}}\frac{\|f\|^2}{\lambda_1}
\le\frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2,
\qquad f\in H_0^1(\{\lambda_{k+1}>g\}).
\]

Lacia read the complete source after separately checking its proposed mechanism. The [entry](../ENTRY.md), [problem](../input/problem.md), and the full [low-spectrum source](global-inertia-hardy27.md) had also been read and checked. This is the sole complete source audit by the same focused collaborator; the earlier mechanism check is shared development, not blind discovery. The final provenance paragraph was reread before freezing the source hash. The separate actual-adjoint normalization calculation is not a premise of this theorem.

## Differential calculation

Displays (1)–(3) retain the original coordinates, measure, kinetic coefficient, and full finite coefficient space. The integer restriction is explicit and need only admit positive \(k\) at sufficiently large rank. The strong contraction imported from the low-spectrum proof applies to each eigenvector with \(\lambda_a\le g/16\) and the projection onto \(b>k\); it does not require all first \(k\) eigenvalues to satisfy that smallness condition. Its \(24N/5\) constant is unchanged.

For (4)–(6), the inverse-power trace is a smooth positive function for every \(\delta>0\), including at singular inertia and repeated eigenvalues. The weights sum to one. Convexity gives \(|\nabla F_\delta|^2\le8U_\delta\), and power means give \(U_\delta\ge d^{-1/p}/(\lambda_1+\delta)\). Since \(\log d<p/2\), the stated factor \(1/2\) is valid. Neither bound introduces a factor \(k\).

Direct differentiation verifies the Hessian (7). Combining it with the eigenvalue second-derivative formula gives every term and sign in (8), including the positive \(p|\nabla F_\delta|^2\) and the factor two in the pair subtraction. The divided differences extend continuously at coincident eigenvalues, consistent with the smooth invariant spectral function. The diagonal subtraction in (9) costs at most \(8(p+1)U_\delta\). With \(q=(\lambda_a+\delta)/(\lambda_b+\delta)\), the geometric-sum inequality \((1-q^{p+1})/(1-q)\le p+1\) proves both lines of (10), including their limits at \(q=1\).

## Pair decomposition and constant

The three classes following (11) are disjoint and exhaustive. All pairs within the first \(k\) indices cost at most \(16(p+1)(k-1)U_\delta\), as in (12). The mixed pairs whose smaller eigenvalue is at most \(g/16\) use the strong contraction and cost at most \(48NU_\delta/5\), as in (13). Every remaining pair has its smaller eigenvalue above \(g/16\).

On the weak support, \(\lambda_1+\delta\le g/256\). Consequently \(r_a/r_1\le1/16\) for the remaining pairs, and (14) bounds their lower-index weight by \((16/g)16^{-p}\). Combining (10) with at most \(d^2\) pairs gives (15). The estimates \(p+1\le4N\), \(d^2\le N^4\), and \(16^{-p}\le(2N)^{-8}\) give the stronger intermediate remainder \(4/(N^3g)\), hence the claimed \(1/g\).

The diagonal and first pair class together cost \((16k-8)(p+1)U_\delta\le8NU_\delta\). After the mixed cost, the remaining Laplacian coefficient is \(92N/5>18N\). This verifies (16) without additional smallness assumptions on \(\lambda_2,\ldots,\lambda_k\).

For (17), the exponent \(9N/8\) gives \(81N^2U_\delta/8-9N/(8g)\). Combining with (6) and the componentwise ground-state identity yields the exact local coefficients in (18), including \(2/(9Ng)\). The auxiliary function is globally smooth, so weak-support endpoints and eigenvalue crossings introduce no boundary. Monotone convergence uses only positive regularizers tending to zero within their allowed interval.

The single angular partition (19) has weak support \(\lambda_1\le g/512\), regular support \(\lambda_1\ge g/1024\), and IMS cost at most \(65536/g\). Its local Lipschitz regularity suffices. The remainder in (20) is precisely bounded by
\[
\frac1g\left(1024+\frac{16\cdot65536}{81N^2}+\frac2{9N}\right)<\frac{5000}{g}
\]
for every \(N\ge2\). Converting the Euclidean gradient form to \(T\) gives the coefficient \(32/(81N)\). This calculation verifies the absence of a hidden \(k\)-dependent scalar allowance.

## Domain and scope

Compactly supported smooth approximation and lower semicontinuity extend (20) to the complete Dirichlet kinetic domain. Products with the spectral cutoffs are compactly supported \(H^1\) tests in that same open set. Gauge averaging preserves the invariant region, so the argument applies with full fermion coefficients and finite external representation factors.

The cutoff estimate (21) follows from \(|\nabla\lambda_1|^2\le8\lambda_1\) and \(\lambda_1<4\epsilon^2\) on its transition band. The proved inverse-inertia integrability makes its derivative contribution vanish by absolute continuity; domination controls the remaining kinetic term. For compact core vectors, every original multiplication coefficient is bounded on their support, so the quartic, mass, and signed Yukawa forms converge too. Smoothing inside the positive-inertia support, gauge averaging where required, and a diagonal approximation therefore establish the stated full source-form density. The singular set is null because its determinant is a nonzero polynomial, but the regularized proof never imposed a boundary there.

The growing choice \(k=\lfloor N/[2(p+1)]\rfloor\) has the asserted asymptotic size, and the constants allow arbitrary positive \(g_N\). Display (22) has the correct original kinetic normalization and is conditional on the separate frame estimate. The theorem retains the Dirichlet boundary at \(\lambda_{k+1}=g\); it proves no actual Gibbs event probability, frame construction, unrestricted heat ratio, leading rank comparison, or prescribed BFSS limit.

No correction is requested. The final reviewed source SHA-256 is `0b1ea76ef046e80fd548b9447ac6d42fbc19f9f54e9d88e1cce3a84bfb483bd5`.
