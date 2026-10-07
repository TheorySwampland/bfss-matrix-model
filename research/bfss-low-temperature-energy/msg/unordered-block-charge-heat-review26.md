# Unordered block charge heat review

Lacia read and audited the complete [source](unordered-block-charge-heat26.md), including all 22 numbered displays, every untagged formula, and every construction, form-domain, heat, and scope paragraph. The two final clarifications after (9) and before (11) were read after they were applied. The final provenance-only update was also checked; the accepted source has SHA256 9a03a86df31b6b3af053ccc388e1085a05b3e45dc6abd6946fb577eef57b7c94. The same existing focused collaborator independently read the complete corrected source and checked every step; no additional reviewer tree was created.

The root developed the invariant label coder and the global assembly. This reviewer independently reconstructed its transition law, operator derivative bound, capped form estimate, and heat comparison. The anchored mechanism had been shared during development. This is a full-source audit with shared provenance, not a claim of discovery without knowledge of the proposed construction.

The required capped geometry, moving-frame, and partial Hardy inputs were also directly recomputed from the [anchored source](anchored-block-charge-heat26.md). The separate [complete anchored review](anchored-block-charge-heat-review26.md) was read in full; its recorded source SHA256, 46af57005c53495ad0ec04fa1b70e83cc318b1e51a2aa291ad3b60cdfae2bcd9, matches that completed source. The [three-block rounding and general tube proof](three-block-inertia-rounding26.md) and its [full review](three-block-inertia-rounding-review26.md) supply the actual canonical geometry.

## Verdict

The complete corrected source passes. There is no remaining label-transition, normalization, kinetic-form, or domain gap in the stated theorem. For fixed \(k,G,m\) and a compact positive inverse-temperature interval, it proves the stated \(O(N^{3/2}\log N)\) adjoint-multiplicity heat comparison on the entire canonical unordered \(k\)-block tube. The actual low three-block band follows by Dirichlet inclusion.

The uncovered complementary band of \(\lambda_3>g\), unrestricted charged comparison, mass-uniform estimate, and physical limiting claims remain explicitly outside the conclusion.

## Canonical geometry

The genuine projector definition of \(\mathcal R_k\) in (1) matches the general tube theorem. Its \(k\) reducing projectors span a \(k\)-dimensional commutative algebra, while \(\lambda_k(B)>G\) bounds the full commutant dimension by \(k\). Thus the commutant is exactly \(\mathbb C^k\); no inference from a large commutant dimension alone is made.

The preceding theorem supplies global nearest-point uniqueness, smooth equivariant base and normal maps, and the componentwise normal-bundle interpretation. Its shape bound is \(84\rho/\sqrt G\), so the radius in (1) gives the uniform choices \(\theta=0.84\) and \(\rho^2<G/10^4\) in (2). The unordered ranks are locally constant. Different rank components therefore cause no missing derivative term inside the tube.

The source is the prescribed physical adjoint multiplicity space with the original full fermion fiber. Its trace is not multiplied by an external adjoint dimension. The full-singlet denominator is at the same rank, physical mass, and final inverse temperature.

## Label Gram

The full matrices \(B_I\), including all child centers, are used in (4)–(6). On the commutant complement, the elementary cosine lower bound and the base inertia gap give the channel gap \(\delta\). The lazy channel is self-adjoint and nonnegative. The chosen length consequently makes both the \(L\)-th and the \((L-1)\)-st iterate errors at most \(\tau\), as required by the subsequent derivative estimate.

The channel conditional expectation is exactly (5). Its Choi matrix is \(\sum_i n_i^{-1}P_{\operatorname{End}P_i}\). Every raw word is block diagonal, so its Gram is supported on \(\mathcal D_B\). Choi reshuffling preserves Hilbert–Schmidt norm, and the superoperator space has dimension \(N^2\); hence the operator norm of its reshuffled error is at most \(N\tau\). The lower Gram bound in (6) follows from \(\min_i n_i^{-1}\ge N^{-1}\). It also proves that the raw span is all of \(\mathcal D_B\).

Taking the inverse square root only on this positive support gives \(W_{\rm d}^*W_{\rm d}=P_{\mathcal D_B}\). The matrices \(P_i/\sqrt{n_i}\) are orthonormal, so (7)–(8) give an exact isometric coder. The positive spectrum is separated from zero uniformly on each cap, making the supported inverse square root smooth on every rank component.

## Coder derivative

For block-diagonal base variations, the projectors, their ranks, and the conditional expectation are fixed. The raw word derivative row is bounded by \(L^2/R^2\) using the Hilbert–Schmidt completeness relation and the word product rule. Restricting this genuine operator row to the scalar embedding \(J_{\mathcal C}e_i=P_i/\sqrt{n_i}\) costs no factor \(k\).

The corrected explanation after (9) is necessary. Relative child centers of the full channel can change its action on cross-block matrices. They cannot be discarded as zero derivatives. Choose the physical block-diagonal basis separately in each spatial tuple coordinate, including normalized globally trace-zero center combinations. Each unit direction satisfies \(\|D_H\Phi_B\|_{2\to2}\le1/(9R)\), and there are at most \(9N^2\) such directions.

Because \(\Pi_B\) is fixed and the channel is self-adjoint, \(D_H\Phi_B\,\Pi_B=\Pi_BD_H\Phi_B=0\). Every term in the derivative of its \(L\)-th power therefore has the factor \((1-\delta)^{L-1}\le\tau\). The iterate product rule and Choi factor \(N\) give precisely

\[
\sum_H\|D_HS\|_{\rm op}^2
\le\frac{N^4L^2\tau^2}{9R^2}.
\]

This argument retains the full center contribution and requires no monotonicity of sums of squared operator norms under arbitrary changes of basis.

For an independent check of the polar constant, write \(n_{\min}=\min_i n_i\). On the positive support, the Gram lies between \(a=1/(2N)\) and \(b=3/(2n_{\min})\). The inverse-square-root derivative bound and the two-term product inequality give the row constant

\[
\frac{2}{a}\frac{L^2}{R^2}
+\frac{b}{2a^3}\frac{N^4L^2\tau^2}{9R^2}
=\left(4N+\frac1{24Nn_{\min}}\right)\frac{L^2}{R^2}
\le\frac{8NL^2}{R^2}.
\]

This proves the first assertion of (9) without a block-count loss. Under a gauge orbit, covariance of \(W_{\rm d}\) cancels the derivative of \(P_i\), so the coder derivative is zero. It also vanishes along the normal fiber because it depends only on the base.

The three tensor slots give at most a factor nine by the three-term squared-norm inequality and isometry of the untouched tensor factors. Converting base derivatives by the exact inverse tube metric adds \((1-\theta)^{-2}\). This proves (10), including its coefficient seventy-two, with arbitrary auxiliary coefficients or fermion entanglement.

## Global transition

The coder removes the ordering ambiguity exactly. On an overlap, write \(P'_i=P_{\sigma(i)}\), and let \(P_\sigma e_i=e_{\sigma(i)}\). Then the local coder and coefficient array transform as

\[
F'_B=F_BP_\sigma,\qquad
\mathcal W'_{\rm lab}
=\bigl((P_\sigma^*)^{\otimes3}\otimes I\bigr)\mathcal W_{\rm lab}.
\]

Their product in (13) is unchanged. This includes permutations of unequal rank blocks, which carry their rank-dependent child formulas with them; equal ranks use exactly the same child construction. No global ordering, extra scalar phase, or unaccounted block-unitary transition remains.

All child word lists are fixed once per rank and cap. They can be padded into the maximum label dimension over every child rank at fixed \(N,R,G\), giving one target space across all unordered rank types. No pointwise sampling or data-dependent word length is differentiated. The trace-center removal used for these child frames is distinct from the full-center channel used for the coder.

The clarification before (11) makes the diagonal sector literal: the child analysis acts on its traceless part, and one separate normalized scalar contraction handles its identity component. Thus the full-matrix isometry asserted after (12) does not count the scalar twice. A generous common type-space count is \(K_0+1+18K_0^2+81K_0^4\le101K_0^4\), so the stated \(128K_0^4\) bound is sufficient.

For each anchor, the source block sectors have orthogonal coefficient slots. The normalized sum over all maximal-rank anchors is an orthogonal direct sum in the third label slot, not a coherent average of maps into the same slot. It therefore preserves the exact isometry. The maximal-rank set and its cardinality are locally constant, so their weights have zero derivative. Tensor coding preserves the orthogonality.

The child analyses and seed multiplication maps are intrinsic under internal block bases. Their covariance includes the relative central characters carried by the rectangular seeds. The local transition law is consequently only the displayed block-index permutation, which the coder cancels. Restricting the resulting whole-matrix isometry to the external traceless representation gives original full-singlet coefficients.

## Capped kinetic form

The derivative product in (13), with the coder estimate (10), gives exactly (14): twice the labeled-frame row plus \(144NL^2/[R^2(1-\theta)^2]\). The labeled row is the normalized average of the anchored rows because the anchor slots are orthogonal.

The anchored fixed-cap input was checked directly. Its minimality and shape Hilbert–Schmidt bound give the partial Jacobian drift \(-6N\rho/[G(1-\theta)\rho_a]\). Completing the weighted Hardy square and absorbing half its positive inverse-radius term gives the coefficients \(16N/(c_a-2)^2\) and \(144N^2/[(c_a-2)^2G^2(1-\theta)^2]\). These hold in the original measure and for arbitrary compactly supported tests in the tube, without a product-domain assumption.

The anchored moving-frame row retains the normal-connection term \(-D_YW[Q_Bi[K,Y]]\). Its complete incidence estimate is therefore applicable to the actual Euclidean derivative, not merely a frozen-base or vertical derivative. Applying the partial Hardy inequality to each incidence projection introduces no normal derivative of that projection. The edge-coordinate families are orthogonal, so their projected kinetic terms sum to at most the original kinetic energy despite overlap among color incidence projections.

For a maximal-rank anchor \(n_a\ge N/k\), the resulting coefficient satisfies \(h_N\le2\Gamma k/(49N)\). The scalar remainder is uniform over rank splits because \(\rho^2<G/10^4\). Normalized averaging over anchors leaves these bounds unchanged; the factor two in (14) only doubles their constants. The regular anchored row is bounded by \(C_{k,G}N\log P\). These facts, with the original kinetic factor \(1/(2N)\), prove all of (15).

The used star-zero sets have codimension at least sixteen. Their local normal-radius cutoffs have vanishing \(H^1\) error on compact supports. Taking the finite product symmetrically over all maximal anchors is compatible with every label transition and gauge conjugation. Hence the excluded sets have zero form capacity for the construction and create no additional Dirichlet boundary. The source and target form closure argument uses the resulting dense equivariant core.

The frame acts only on the external matrix coefficient. Its isometry preserves each original bosonic multiplication potential and the complete signed Yukawa form on the unmodified fermion fiber.

## Radius and domain

The physical radial partition in (16) is invariant, smooth, and locally finite. Orthogonality \(B\perp Y\) makes its base-cap margin valid. Every shell has a fixed word length and fixed child lists while derivatives are taken.

The cutoff/frame derivative cross term has zero real part. Summing the pointwise shell rows before applying Hardy retains the same singular coefficient and avoids any repeated Hardy cost from shell derivatives. On an active shell, \(L_j\le C_GR_j^2\log N\), and the shell support bounds \(R_j^2\) by \(8(A_N+r_X^2)\). Thus the regular allowance is bounded by \(C_{k,G}(1+e^{-1})(A_N+r_X^2)\log^2N\).

The entire output multiplicity is \(K_j=19^{3L_j}M_{0,j}\). It is included in the ancillary trace in (17), whose summand at \(u\ge\beta_-/2\) is at most \((j+1)^{-2}\). The logarithmic shell penalty also fits the radial allowance. The ancillary operator is nonnegative and heat summable.

All initial maps act on compact equivariant tests with finitely many active shells. Artificial cap extension uses the strict cap margin, while extension from the actual tube uses its Dirichlet core. Neither argument needs a smooth physical boundary. The shifted source form controls the kinetic and radial terms; the original Yukawa estimate also controls the positive quartic form. Applying (18) to differences of core approximants gives convergence in the closed countable target form. Thus the claimed map extends to the full original Friedrichs domain.

## Heat comparison

The original inequality \(H+B_N\ge T+Nm^2r_X^2/4\), with \(B_N=32(N^2-1)/m^2\), absorbs the radial allowance without changing the physical mass. The coefficient and constant in (18) are exactly \(\eta_N=\alpha_N+4b_N/(Nm^2)\) and \(d_N=b_NA_N\). Choosing \(e=(\log N)/\sqrt N\) gives \(\eta_N=O(N^{-1/2}\log N)\) and \(c_N=\eta_NB_N+d_N=O(N^{3/2}\log N)\), as in (19).

Ambient confinement and Dirichlet restriction give source compactness and heat finiteness. The physical singlet operator and the ancillary sum give the same properties for the target. Indexed min–max through the exact form isometry has the direction stated in (20):

\[
Z_{\rm adj}^{\mathcal U_{k,G}}(\beta)
\le2e^{uc_N}Z_s(u),\qquad u=\beta/(1+\eta_N).
\]

For large \(N\), \(u\ge\beta_-/2\), so the ancillary bound and the established full-singlet energy estimate apply. Integrating that energy estimate gives the additional exponent \(u\eta_N\mathcal E_{m,I}N^2\), proving the same-temperature normalized rate in (3). No charged Gibbs moment or conditional energy estimate enters.

The low region in (21) is an actual invariant open subset of the original configuration space. The rounding theorem places it strictly in \(\mathcal U_{3,g/2}\). Dirichlet zero extension and min–max therefore give (22) with the same denominator. This comparison concerns Dirichlet heat, not a Gibbs trace restricted by a position indicator.

## Final scope

All 22 numbered displays are consecutive; inline and display math delimiters and LaTeX environments are balanced, and the local prose links resolve. The corrected center derivative and scalar normalization paragraphs were explicitly rechecked. No further source correction is requested.

The result removes both the labeling assumption and the anchor choice on the canonical tube and covers the stated actual low three-block band. The complementary part required for a full \(\lambda_3>g\) cover is still absent. No unrestricted adjoint estimate, Gibbs localization assertion, regulator-uniform estimate, or required thermodynamic limit follows here.

Only this review file was written for the present audit. The root owns the source; no canonical result, status, journal, or commit was changed by this reviewer.
