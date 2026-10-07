# One weak inertia heat review

## Scope

Lacia read and audited the complete [source](one-weak-inertia-heat25.md), including all thirty-seven numbered displays, every proof paragraph, the full form-domain construction, the actual IMS cover, and the final scope statement. The audit includes the final precision after (21): in diagonal base directions the two frame derivatives act on orthogonal fixed source summands, so their bounds combine by their maximum.

The author and this reviewer independently checked the spectral rounding and nearest-point mechanisms during development, then exchanged complete calculations. The root independently recomputed the geometry and unlabeled frame and read the complete written source. This review is a full-source audit of shared development, rather than a claim of blind discovery.

The previously checked [two-block heat proof](two-block-adjoint-heat24.md) and [its review](two-block-adjoint-heat-review24.md) supply the local branch geometry, mixed shape identity, and weighted Hardy input. Lacia also read the complete [polynomial word proof](polynomial-word-charge-heat25.md) and [its complete review](polynomial-word-charge-heat-review25.md). That independently reviewed construction supplies the high branch's full form map, including its varying-threshold extension. The established ambient confinement and original full-singlet energy bounds retain their cited constants and scope; their earlier proofs are not re-audited here.

## Verdict

The entire source passes. No further mathematical correction is requested. It proves the stated unbounded Dirichlet adjoint-multiplicity comparison on the actual region \(\lambda_2>g_0\), with logarithmic ratio \(O_{m,g_0,I}(N^{3/2}\log N)\), against the original full same-rank singlet trace at the same temperature. The construction covers the reducible branch and the entire one-small-inertia part of this region. The second-inertia boundary remains an actual Dirichlet restriction.

## Spectral rounding

Equations (1)–(3) specify the physical inertia, external adjoint multiplicity space, original kinetic normalization, and rank-dependent small-eigenvalue threshold correctly. There is no extra adjoint dimension factor in the trace.

For (4), the quadratic residual is orthogonal to both the scalar matrix and the lowest eigenvector. The eigenvector identity removes exactly \(a^2\varepsilon\) from the energy of \(t^2\). The product commutator estimate gives the stated \(4M^2\varepsilon\) upper bound. If \(M\ge2\Delta\), the polynomial lower bound is \(7M^2/16\); comparison with (4) forces \(\varepsilon/g_0\ge49/(64N)\), contradicting (3).

For (5), the distance to the nearer quadratic root is at most twice the residual divided by the root separation. The resulting two intervals are disjoint and both occupied. The lower bound on \(m_0^2\) uses the variance inside each interval of width \(2d_0\), rather than incorrectly bounding every deviation from its cluster mean by \(d_0\). Individual deviations are at most \(2d_0\). The resulting cross-cluster spectral gap is at least \(\kappa/2\), so summing the actual off-block commutator entries proves (6), with its necessary factor \(N\).

## Nearest base

The compact projector minimization produces a nearest tuple in the complete reducible locus. Equation (7) uses \(\|L_Y\|\le2\rho\) and the singular-value perturbation inequality in the correct direction. Since the nearest tuple is reducible while its second inertia eigenvalue is positive, its traceless commutant has dimension exactly one. The finite-dimensional commutant algebra therefore has precisely two inequivalent irreducible blocks. Orthogonal block projection and stationarity under projection rotation give both cross-block support and the true normal condition.

For (8), the commutator with a projection has Hilbert–Schmidt operator norm at most one, and the strong base gap applies to the component orthogonal to the complete commutant. The identity in (9) is exact. Its bound excludes rounding to zero or the identity and forces a projector of the same rank as one of the two base projectors. The direct rotation satisfies the stated \(k\le4e\) bound in the small neighborhood under consideration.

The conjugation remainder (10) is controlled by the actual first commutator with \(B\). Thus it requires no base-radius cap. Its factor \(\sqrt5k<1/2\) gives \(\|H+v\|\le2d_1\). Normality eliminates both linear terms, and the remaining pairing gives exactly (11). Its coefficient is positive at \(\rho<\sqrt G/100\). The strict triangle estimate handles all more distant competitors. This proves uniqueness over the entire reducible locus, including competitors of another block rank or with further reducibility.

## Canonical tube

Equations (12)–(14) correctly combine that global uniqueness with the local shape bound. The latter supplies the local inverse; it is not used as a substitute for global injectivity. Nearby reducible tuples have a projector near one of the two base projectors by (8)–(9), and the strict second-inertia gap excludes further reducibility. This justifies the embedded regular base and its locally constant unordered rank type.

The nearest-point inverses agree on overlaps and are gauge equivariant. Exchanging the two block descriptions changes neither the physical base nor its normal vector. No global block ordering, including at equal rank, is inferred. With \(G=g_0/2\), (7) leaves strict margins in both the base gap and tube radius, so (14) holds on the stated small-eigenvalue set.

## Unlabeled frame

Equation (15) uses the full matrices, with identity probability \(1/2\) and each of the eighteen other letters of probability \(1/36\). The lazy channel has the complete two-dimensional commutant as its fixed space. The chosen length controls both \(\gamma^L\) and \(\gamma^{L-1}\) by \(\tau\).

The Choi limit and the reshuffling loss in (16) give exactly the displayed diagonal spectral interval. The positive-subspace inverse is legitimate because the raw columns lie in the diagonal algebra and the Gram is strictly positive there. The two-word channel in (17) is an ordinary tensor channel on the seed Gram. Hermiticity gives weight \(1/2\) in each cross orientation, so its conditional limit is \(P_{\mathrm c}/(2pq)\). Tensor-channel contraction gives (18) without an additional Choi loss.

The two source projections are orthogonal and sum to the full matrix identity, proving (19). Restriction to traceless external inputs preserves the isometry. All columns and polar factors are covariant, so every target component is a physical full singlet. The formulas depend only on the actual \(B,Y\), and the inverse factors are smooth on constant-rank components. Both cross orientations, all diagonal components, and the relative scalar are present.

## Derivative

The diagonal raw row and Gram derivative bounds retain the full child-center phases. The conditional projection is fixed under diagonal base variations. The larger diagonal Gram eigenvalue contributes the stated normalization allowance, so the \(8NL^2/R^2\) bound holds. The argument uses genuine row bounds or an explicit coordinate count; it does not assume that a sum of squared operator norms decreases under a generic change or projection of the tangent basis.

For a differentiated cross word, opposite-word mixing gives the essential \(1/(2\min(p,q))\) gain. For normalized Hermitian cross-seed variations, both orientation weights stay fixed, so the conditional part of the seed Gram derivative vanishes. The raw seed row and the \(2\tau\sqrt h\) Gram bound follow. The inverse-root derivative on the interval (18) gives precisely \(8sA+24s^2D\) in (20).

The normal-parallel diagonal lift has \(Y'=-S_YH\). The mixed shape identity gives \(h_H\le2N/G\). Differentiating both full-channel factors, with the same base variables, gives the factor four included in (21); differentiating the seed gives the remaining term. Substitution yields the advertised conservative cross bound. For these directions, the two source projections are fixed and the derivative of each frame vanishes on the other source summand. Their distinct target summands therefore combine by the maximum, exactly as the final source explains.

The normal sphere has real dimension \(16pq-1\), giving \(h_\perp=(16s-1)/\rho^2\) and the displayed \(160s/\rho^2\) bound. The diagonal frame is independent of the normal variable. For a cross orbit direction, exact conjugation is the normal-parallel lift because \(i[K,Y]\) is block diagonal. Covariance of the complete isometry includes the derivatives of its implicit projections and gives the stated \(2N/G\) row bound. Applying the inverse tube metric to the entire base differential then proves (22). These are operator row estimates and retain their constants with the full fermion fiber attached.

## Unbounded form

The radial partition (23) has the required strict cap margins. Since \(B\perp Y\), its physical radius bounds the base radius. On each shell, \(L_j=O_G(R_j^2\ell_N)\), so the regular row in (22) is bounded by \(C_GN(A_N+r_X^2)\ell_N^2\). The real cutoff/frame mixed term vanishes by the isometry identity. No compatibility between different shell frames is required.

Equation (24) is the weighted Hardy inequality in the actual normal-tube measure. The global normal radial field is intrinsically defined, so local bundle descriptions introduce no patch term. The mixed shape trace gives the displayed curvature allowance. After multiplication by \(160s/(2N)\), its kinetic coefficient is

\[
\frac{640s}{(16s-2)^2}
\le\frac{160}{49s}
\le\frac{160}{49(N-1)}.
\]

This verifies (25), including the physical kinetic factor. The remaining Hardy term is absorbed by the stated radial allowance uniformly over the rank split.

The branch codimension is \(16pq\ge16\). On compact supports, invariant normal radial cutoffs have squared derivative error \(O(\eta^{16pq-2})\). Hence deleting the branch from the initial smooth core does not impose another boundary condition. The form inequality extends across it by approximation; no pointwise choice of the singular cross frame there is needed.

Equation (26) includes the entire ancillary multiplicity: for \(u\ge\beta_-/2\),

\[
K_j e^{-u\beta_j^{\mathrm l}}\le(j+1)^{-2}.
\]

Thus the total ancillary heat trace is less than two. Both \(\log K_j\) and \(\log(j+1)\) are controlled by the displayed shell allowance, so their expectation is absorbed into \(b_N\). The frame preserves all original multiplication forms, including the signed full-Fock Yukawa term.

For (27), the nonnegative shifted source controls both \(T\) and the radial second moment. Explicitly, \(\alpha_N T+b_Nr_X^2\le\eta_{\mathrm l}(H+B_N)\). The constant remainder is exactly \(d_{\mathrm l}=b_NA_N\). With \(e=\ell_N/\sqrt N\), the two orders in (28) follow. Applying this shifted inequality to differences of core approximants gives convergence in the closed countable target form. The source form also controls the positive quartic term by the cited Yukawa estimate. Zero extension and domain closure therefore require neither a regular tube boundary nor a Gibbs moment assumption.

## Actual cover

Equations (29)–(30) give a single invariant square partition on the original input region. On the nonconstant part, the lowest inertia eigenvalue is simple; near eigenvalue crossings and near zero the cutoff functions are constant. They are consequently smooth. The low closed support lies strictly inside the canonical tube, and the high closed support has \(\lambda_1\ge a_N>b_N^{\mathrm h}\). These margins justify the two zero extensions on compact source cores.

The singular-value Lipschitz estimate gives \(|\nabla\lambda_1|\le4\sqrt{\lambda_1}\). On the transition interval, \(\lambda_1\le2a_N\), proving the first estimate in (31). Since \(Na_N=g_0/131072\), the original factor \(1/(2N)\) makes its IMS cost rank independent.

The independently reviewed varying-threshold hypothesis of the polynomial proof applies with \(s=1\), \(C_{\mathrm{adj}}=2N\), and threshold \(g_0/(262144N)\). Its full form comparison, after shifting by \(B_N\), gives (32) with \(d_{\mathrm h}=b_\varepsilon N\log N\). Thus (32) uses an actual form map; a Dirichlet heat conclusion alone is not being localized.

Equation (33) is an exact isometry into the direct sum of two original-singlet ancillary targets. Each branch's shifted source is nonnegative, so replacing its coefficient by the maximum is legitimate before applying IMS. The square partition preserves all original multiplication terms. The kinetic IMS identity and (31) then give precisely

\[
c_N=\eta_NB_N+d_N+(1+\eta_N)C_{\mathrm{IMS},g_0}.
\]

This verifies (34)–(35), including the sum of ancillary heat traces being less than four. Applying the inequality to differences gives the full Friedrichs-domain extension. There is no unspecified patch count, covering entropy, discarded Fock mode, or omitted external component.

## Heat and scope

At each fixed rank, ambient confinement and finite fibers give compact resolvent and heat finiteness for the source and original singlet. The ancillary blocks have finite multiplicity, energies tending to infinity, and the stated summability. Indexed min–max applied to the form isometry gives (36) in the displayed direction, with \(u=\beta/(1+\eta_N)\). It does not require operator monotonicity of the exponential.

For sufficiently large rank, \(\eta_N\le1\), so the complete temperature integration interval lies in \([\beta_-/2,\beta_+]\). The established singlet energy estimate gives

\[
\log Z_s(u)-\log Z_s(\beta)
\le u\eta_N\mathcal E_{m,I}N^2.
\]

Together with (35) this proves (37), hence (2), at the original temperature and mass. The trace remains the actual Dirichlet adjoint multiplicity trace on \(\lambda_2>g_0\), and the denominator remains the original full singlet trace.

The final limitations are accurate. Configurations with two or more small inertia eigenvalues have not been covered. The proof makes no unrestricted charged-heat claim, position-restricted Gibbs replacement, mass-uniform estimate, regulator-removal statement, or requested thermodynamic-limit conclusion.

## Format

The final source has 508 lines and exactly thirty-seven consecutive numbered displays. Inline and display math delimiters and LaTeX environments are balanced. No doubled inline-delimiter artifact was found, and every local prose link resolves. The aligned displays were also read directly. Only this review file was written by this collaborator; no source, canonical result, status, journal, or commit was changed.
