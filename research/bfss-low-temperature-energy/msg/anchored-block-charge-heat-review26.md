# Anchored block charge heat review

Lacia read the entire completed [source](anchored-block-charge-heat26.md), from its opening statement through its final scope, including all 34 numbered displays. The accepted source has SHA256 `46af57005c53495ad0ec04fa1b70e83cc318b1e51a2aa291ad3b60cdfae2bcd9`. The display-only revision to (31) and the final provenance-only review link were checked after the complete read. This is the sole full-file review; the reviewer also checked mechanisms during development, so it is not a claim of blind independent discovery.

**Verdict: accepted under the stated labeled-tube assumptions.** No mathematical correction is required. The bound for fixed \(k\) is \(O(N^{3/2})\), with no missing leading logarithm, external-adjoint dimension factor, or cross-sector multiplicity.

## Geometry and Hardy check

The generator covariance and the full adjoint Casimir give mixed and orbit-orbit Frobenius contributions \(4N\|Z\|^2/G\) and \(2N\|Z\|^2/G\), respectively. A pair-supported orbit basis makes every diagonal orbit contribution to the mean curvature vanish; diagonal affine directions contribute zero as well. This verifies all three claims in (6), without discarding the multiblock orbit-orbit shape entries.

Minimality and Hilbert–Schmidt Cauchy–Schwarz give exactly the drift in (7). Completing the weighted square with \(\alpha=(c_a-2)/2\) and absorbing half its positive inverse-radius term gives the coefficients \(16N\) and \(144N^2\) in (8). The proof applies fiberwise to an arbitrary open normal region by compact support, and needs no product boundary.

For (22), the projections \(\Pi_a\) are fixed under vertical differentiation, and distinct star-edge coordinate families are orthogonal. Their kinetic terms therefore sum to at most the original kinetic energy even though the incidence projections overlap. The inequality \((16s_a-2)^2\ge196s_a^2\), followed by \(\sum_a\Pi_a\le2I\), gives precisely the displayed \(h_N\) and \(D_H\). The largest-anchor choice yields \(h_N=O(k/N)\); no additional sum over sectors is necessary.

## Frame check

The matrix-unit calculation in (11)–(12) proves the exact seed isometry and derivative identity. Multiplication by \(B\), without an adjoint on that factor, gives the required relative central character. Complex linearity in the analyzed matrix is preserved despite conjugate-linear dependence on the seed. The normalization \(\mu_{ab}^*/\sqrt{n_0}\) in (14) is correct.

Frozen normal derivatives of different star seeds add without a product-rule factor because their coordinate families are disjoint. Distinct external sectors have distinct output summands, giving the incidence row in (16). The coefficient count is bounded by the stated polynomial expression. The compressed child input applies to the entire matrix space: its normal and residual estimates already hold there, and the full-matrix Lie Casimir is at most \(2n_iI\). The constant frame for a rank-one child and the orthogonal removal of child centers are valid.

For moving diagonal directions, the edgewise mixed geometry gives \(h_{H,a}\le2N/G\), and the successive three-term and two-term inequalities give (17). The conjugation derivative in (18) includes both moving projectors and the normal-connection correction. Hermitian completeness, the rectangular-to-Hermitian norm factor two, and the two orbit product inequalities then give (19)–(20). The inverse metric affects horizontal derivatives only. This verifies the complete row (21), including its constants \(28N/G\) and \(\Gamma=16+8\eta^2/(1-\theta)^2\), with arbitrary fermion entanglement.

## Form and heat check

The radial partition is smooth and locally finite, has the strict cap margins in (25), and controls the base cap because \(\|B\|^2\le r_X^2\). Each shell uses fixed child word lists. The cutoff/frame cross term has zero real part, and applying Hardy after summing the shell rows preserves the same \(h_N\). Equations (26)–(28) include the entire finite coefficient multiplicity in the ancillary energy, whose heat trace is less than two at every temperature used in the comparison.

The original mass, quartic term, and complete signed Yukawa form are preserved. The cited componentwise confinement inequality absorbs the radial allowance and gives (31) without a charged Gibbs-moment assumption or a change in physical mass. The capacity argument for star zero sets of codimension at least 16 removes their auxiliary avoidance. Strict cap margins and Dirichlet closure justify zero extension across the artificial caps and the actual source boundary. The shifted form estimate applied to core differences yields the complete form-domain map into the countable target. Oscillator comparison gives the required source and physical-target heat finiteness; the ancillary estimate supplies the remaining target summability.

The indexed min–max inequality has the correct direction and gives (33). Returning to the original temperature uses only the established full-singlet energy bound. With \(\varepsilon=N^{-1/2}\) and fixed \(k\), one has \(\lambda_N=O(N^{-1/2})\), \(d_N=O(\sqrt N\log N)\), and \(c_N=O(N^{3/2})\). Thus both \(c_N\) and \(\lambda_N\mathcal E_{m,I}N^2\) satisfy the exponent claimed in (34), uniformly over the allowed block ranks. The source trace remains a multiplicity trace throughout.

## Scope check

The theorem removes the cap on the full configuration radius while retaining the stated bound on normal displacement and the uniform shape bound. Smooth global labels and an injective normal parametrization remain explicit assumptions. The construction proves no unlabeled frame, actual-third-inertia-eigenvalue cover, boundary gluing, unrestricted charged estimate, or regulator limit. Its provenance and final scope agree with the derivation.
