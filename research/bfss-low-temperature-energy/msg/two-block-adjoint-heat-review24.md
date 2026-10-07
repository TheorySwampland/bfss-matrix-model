# Scoped review of the two-block adjoint heat comparison

## Scope and provenance

This review checks the entire source [Two-block adjoint heat comparison](two-block-adjoint-heat24.md), including all 33 numbered displays, every proof paragraph, the complete Dirichlet form-domain argument, the normalized heat comparison, and the stated limitations. It includes the final precision after equation (19) concerning the choice of tangent basis for channel derivatives.

The root proposed combining the child channels with the cross normal seed. The author and this reviewer exchanged intermediate derivations before the final source was written. The reviewer independently checked the rectangular derivative, polar normalization, moving geometry, and domain mechanism during that exchange, then read and checked the complete final source. This is an independent full-source audit of shared development, not a claim of blind replication or independent discovery.

The review uses the previously checked [unitary-word construction](unitary-word-adjoint-heat23.md) and [two-block weighted Hardy argument](two-block-charge-hardy23.md). The established ambient kinetic lower bound and original full-singlet energy bound are retained as cited inputs; their earlier proofs are not re-audited here.

## Verdict

The complete source passes this review. No additional correction to its mathematical statement, constants, domain argument, or heat comparison is requested. The result is the stated local Dirichlet adjoint-multiplicity upper bound with the original same-rank full-singlet denominator. Its assumptions include a smooth equivariantly labeled injective tube, also for equal block ranks; the review does not infer that such labels or tubes cover the full reducible locus.

## Frame and normalization

Equations (1)–(6) use the correct trace-orthonormal color metric, unit relative scalar, physical normal radius, and kinetic coefficient \(1/(2N)\). Block diagonality and the cross normal condition make \(B\) and \(Y\) orthogonal, justifying the stated boundedness of the tube. The full base strong gap controls each child traceless inertia. The cross gap and the labeling and injectivity assumptions are separately stated; none is inferred from a shape bound alone.

Equations (7)–(10) correctly use a global-rank word length. The full matrices \(B_I^n\), rather than their trace-subtracted parts, occur in the words. Scalar child directions have zero conjugation-channel derivative, while their raw word phase derivatives remain controlled by full Hermitian completeness. Thus the cited child row bound remains valid with those directions included. A size-one child needs neither a traceless frame nor a nontrivial word.

In (11)–(12), \(Z_I=\sqrt2Y_I^{pq}/\rho\) has total squared Hilbert–Schmidt norm one. The seed Gram is a positive trace-one operator. The scalar/traceless tensor decomposition gives the stated contraction of the product channel, and hence the spectral interval for \(S\), without a Choi reshuffling loss.

The five summands in (13) form an orthogonal decomposition of the complex external adjoint. Both rectangular orientations are independent complex source summands and are retained. The relative scalar uses the actual moving projectors. Equation (14) is consequently an exact isometry, with the displayed count \(K\le21\,19^{L_p+L_q}\). Restricting the child isometries to traceless inputs does not require their polar factors to preserve the traceless subspace separately. Covariance makes each output an original full singlet, and no external adjoint dimension factor appears in the multiplicity trace.

## Derivative

For (15)–(16), Hilbert–Schmidt completeness at one left word insertion gives the opposite-child expression

\[
\operatorname{Tr}\!\left[\zeta^*\zeta\,
\Phi_q^{L_q}\!\left(\sum_I Z_I^*Z_I\right)\right].
\]

Its positive input has trace one, so its operator norm is at most \(1/q+\tau\). This verifies the required opposite-child rank gain; the right-hand estimate is symmetric. Cauchy–Schwarz over insertion positions, Duhamel integration, and the spatial-index count give exactly the stated factors. These are genuine operator row inequalities and therefore remain valid with the full fermion Fock space as an auxiliary tensor factor.

The seed twirl in (17), the trace-zero Gram variation and Hilbert–Schmidt estimate in (18), and the channel contraction in (19) are correct. The final basis qualification after (19) is necessary and valid: use child traceless Hermitian bases and the relative-center direction. Both child scalar channel derivatives vanish, so removal of the global trace changes no channel contribution. No monotonicity claim for a generic sum of squared operator norms under tangent-basis projection is needed. Orthogonal restriction is used only for actual Hilbert-space row bounds.

The inverse-square-root derivative and spectral bounds give precisely \(4sA+6s^2D\) in (20). In particular, polar normalization does not reintroduce an unsuppressed factor of the opposite child rank.

## Moving geometry

Equations (21)–(23) retain the normal-parallel seed derivative. For exactly two blocks the shape operator has only mixed diagonal–orbit blocks, so the diagonal half contributes at most \(2N\rho^2/r^2\). The Weingarten derivative therefore gives \(h_H\le2N/r^2\). Combining the raw and Gram derivative bounds yields \(26A_0+26h_H\), hence the advertised \(32A_0+64N/r^2\) bound. The orthogonal external summands combine by their maximum in these directions.

The sphere derivative identity in (24) uses the physical real normal dimension \(c=16pq\). Equations (17)–(20) give the stated \(10h_\perp\le160s/\rho^2\) estimate. Both cross orientations obey that bound, while the child and scalar channels have zero normal derivative.

For a cross orbit direction, \(Y'=i[K,Y]\) is block diagonal and therefore has zero normal projection. Covariance of the entire frame, including its projectors and relative scalar, gives \(D_{v_K}W=-W\mathsf a_K\). The isometry and the color Casimir verify (25). Applying the inverse tube metric to the complete base differential then gives (26), with the displayed conservative constants. No orbital, horizontal, or normal connection term is omitted.

## Form domain

Equation (27) is the weighted Hardy inequality in the original tube measure, with the conversion \(\int J\|\nabla_z\Psi\|^2=2NT_\perp\). The product rule and (26) give exactly the coefficients \(h_s\), \(\alpha\), and \(D_{N,p,q}\) in (28)–(29).

The branch has physical codimension \(c\ge16\). On each compact support, invariant radial cutoffs have squared derivative error \(O(\eta^{c-2})\), so removal of the branch does not impose an additional Dirichlet boundary condition. Equivariant smooth approximation and these cutoffs give density in the full equivariant \(H_0^1(\Omega)\). Applying (29) to differences of core approximants makes the frame map Cauchy in the target form norm and proves the asserted extension. No pointwise value of the cross frame at \(\rho=0\) is needed, and no rank-uniform localization-cost conclusion is drawn from this density argument.

At fixed rank the original potentials are bounded on the tube. The frame acts only on the external matrix factor and therefore preserves the full Yukawa, quartic, and mass expectations exactly. Applying the cited ambient bound \(T\le H_{N,m}+32d/m^2\) yields (30), including its sign and factor of \(\alpha\).

## Heat and rate

Compact Dirichlet resolvent follows from boundedness and zero extension. The isometry and min–max give the eigenvalue direction used in (31); summing at \(u=\beta/(1+\alpha)\) produces \(K e^{ua}\), with no extra adjoint factor. Dirichlet monotonicity then uses the original full-singlet trace.

For \(0<\alpha\le1\), the interval for the cited full-singlet energy bound contains the entire integration range from \(u\) to \(\beta\). This verifies the same-temperature normalization in (32). At fixed stated parameters, \(A_0/N=O(L^2)\), \(D_{N,p,q}=O(1+L^2)\), and \(\log K=O(L)\), uniformly in the split. The chosen \(\varepsilon=s^{-1/2}+(L+1)/N\) gives the stated bounds on \(\alpha\) and the scalar cost. Since \(s\ge N-1\), \(\alpha\le1\) holds uniformly for sufficiently large rank, and (33) follows with its worst-split and balanced-split rates.

The source does not turn this local comparison into a global cover, an unrestricted charged ratio, a mass-uniform estimate, or any target thermodynamic limit. Those limitations are preserved throughout the proof.

## Format check

The source has exactly 33 numbered displays in consecutive order. Inline and display math delimiters and LaTeX environments are balanced, with no doubled inline-delimiter artifact detected. The local prose links resolve. The aligned displays and the cases expression were also read in the source.
