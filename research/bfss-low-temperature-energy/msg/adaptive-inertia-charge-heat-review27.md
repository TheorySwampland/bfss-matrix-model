# Adaptive inertia charge heat review

Lacia read the entire [adaptive source](adaptive-inertia-charge-heat27.md), including every proof paragraph, all 21 numbered displays, and its final scope. Lacia also read the complete [Hardy input](global-inertia-hardy27.md), [word-frame input](gap-independent-word-frame27.md), their respective [Hardy review](global-inertia-hardy-review27.md) and [word review](gap-independent-word-frame-review27.md), and the cited [normal-word](unitary-word-normal-derivative25.md) and [polynomial sampling and radial assembly](polynomial-word-charge-heat25.md) proofs. The original [entry](../ENTRY.md) and [problem](../input/problem.md) govern this audit.

**Verdict: accepted.** The actual componentwise Dirichlet adjoint heat trace on the entire region \(\lambda_3>g\) has logarithmic ratio at most \(O_{g,m,I}(N^{3/2}\sqrt{\log N})\) against the original full singlet at the same mass, rank, and inverse temperature. No mathematical correction is required.

The root developed and wrote the adaptive assembly. Lacia checked that assembly and its inputs independently, and the same existing focused collaborator performed a separate complete read of the adaptive source and both inputs. The collaborator also accepts every substantive step and requested no mathematical edit. This is the sole consolidated full-source review for the adaptive proof; the separate input reviews belong to those separate theorems. The review records verification of the written arguments, not blind independent discovery of every ingredient.

The final accepted adaptive source has SHA256 `b79545c3934704890e61070b065ce56e0afecf7c4472debd41887026235a6529`. The final provenance paragraph and review link were reread after the complete mathematical audit; that final change alters no proof statement. The accepted Hardy input has SHA256 `92a3265a74e65448b92fab26bd46cc55c3c8f82011ee293a8f82444dfaeb04fd`, and the accepted word input has SHA256 `afbdcd3a75e83eb6f05f762a4e6a8e3bd35fe5e23dfd590e1921aa18c067c045`. Both input hashes match their completed full-source reviews.

## Physical statement and input

Displays (1)–(3) retain the original kinetic coefficient \(1/(2N)\), unnormalized trace metric, full fermion space, external traceless matrix representation, and invariant multiplicity convention. The trace is an actual Dirichlet heat trace on the open physical configuration region. It has no extra factor \(\dim\mathcal M_N^0\). Its denominator is the unrestricted original full-singlet trace at the same physical parameters. The asserted rate in (2) concerns sufficiently large rank with fixed \(g,m,I\).

The Hardy source proves precisely (4), including its factors of \(N\). In particular it first proves inverse-inertia integrability for compact smooth tests whose supports meet the zero-inertia set. Its auxiliary function is the regularized logarithm of a separated low spectral cluster. This ordering matters: the later density through the reducible locus does not assume the density it is meant to prove.

The input's main algebra was independently recomputed. The commutator identity for \(\sum_I A_I A_t^2 A_I\) has the positive \(\sum_I C_I^*C_I\) term, and the adjoint trace normalization is \(2N\). The strong spectral contraction is bounded by \(24N/5\) when the low eigenvalue is at most one sixteenth of the strong threshold. Thus the regularized cluster logarithm has Laplacian at least \(18N\) times its reciprocal weight and squared gradient at most sixteen times that weight. The ground-state exponent \(9N/16\) gives the local coefficient \(16/(81N^2)\) on the ordinary gradient. The three-member spectral partition then yields \(32/(81N)\) on the physical kinetic form and \(5000/g\) as the scalar remainder in (4). Crossings and zero eigenvalues inside a low cluster remain smooth before removal of the positive regularization.

The word input gives (5)–(6) at every positive threshold, with its list fixed over the whole capped domain. Its actual derivative bound is slightly stronger than (6), since it needs no additive one. The decisive innovation calculation was also checked: the two centered letter means eliminate the cross-position terms in the word moments, giving a trace bound linear in word length. Positive Choi order bounds the half-word covariance. Both mixed-Gram Haar terms vanish, including the right-multiplication term with its correct reversed operator order. The remaining mixed row has size \(N\tau\sqrt{dL}/R\).

The exact covariant polar identity retains the full derivative of the inverse square root. Its commutator part cancels the mean Lie rotation, leaving the centered mixed Gram. The empirical frame satisfies the same identity word by word, so sampling introduces no approximation of an actual derivative. The uniform net construction controls the Gram, mixed Gram, and innovation covariance simultaneously. Consequently the derivative logarithm is only \(\log(100N)\), even as the threshold tends to zero; the cap and inverse threshold occur in the logarithmic coefficient count. All these estimates are operator-row inequalities on the full matrix space and therefore remain valid with arbitrary entanglement with the complete fermion fiber.

## Partition and countable isometry

For (7)–(8), the least singular value \(s=\sqrt{\lambda_1}\) is globally two-Lipschitz because the tuple-to-orbit map is linear and its difference has norm at most twice the physical tuple distance. On a low member's support, \(s\in[2^{-\ell-1},2^{1-\ell}]\). Thus \(\lambda_1\ge4h_\ell\), and \(h_\ell^{-1}/\lambda_1^{-1}\le64\). The high member satisfies the same stated bounds with \(v=1+\lambda_1^{-1}\). A uniformly overlapping dyadic square partition has the asserted gradient row and index estimate. Local Lipschitz regularity suffices for every derivative and IMS identity used here; no smoothness of a labeled inertia eigenvector is required.

The established radial partition gives exactly (9) with \(A_N=N\). Its cap is strictly larger than every matrix operator norm on the corresponding support. The active-shell radius controls \(\log R_j\) and \(\log(j+1)\), while the spectral shell controls \(\log h_\ell^{-1}\) and \(\log(\ell+1)\). Combining these estimates gives (10). Empty domains can be omitted without changing the partition at any point where a component would be active.

The map (11) is an exact Hilbert-space isometry on the initial compact core away from zero inertia. Each such support activates only finitely many indices, since it has both a finite radius and a positive minimum inertia. Every selected frame has exact covariance and isometry, so each component is a full physical singlet. All scalar potentials and the full signed Yukawa multiplication expectation are preserved after summation.

For (12), differentiating a product of real cutoffs and a pointwise isometry has no real cutoff/frame cross term because \(W^*\partial W\) is skew adjoint. The remaining cutoff/input cross terms cancel under the square partition. Applying the product inequality to the frame/input derivative, summing the operator rows, and then inserting the physical factor \(1/(2N)\) gives the displayed coefficient \(C(1+e^{-1})\mathcal L_Nv\). The spectral cutoff contribution is \(Cv/N\), and the radial cutoff contributes \(C/N^2\). The singular form estimate is applied once to the original \(f\), after these pointwise sums.

The ancillary energy (13) includes \(\log K_{R_j,h_\ell}\) with its full multiplicity. If \(u\ge\beta_-/2\), each block contributes at most \((j+1)^{-2}(\ell+1)^{-2}\) to its heat trace. Hence the double sum in (14) is below four, with no omitted coefficient entropy.

For (15), the elementary inequality follows from \(\log y\le y-1\) with \(y=(1+x)/N\): \(\log(1+x)\le\log N+x/N\) for \(N\ge1\). It controls the unbounded small-inertia index through the same inverse-inertia form, without introducing a singular logarithm multiplied by \(\lambda_1^{-1}\). The radial coefficient is \(1/N\), as written.

## Complete form and closure

The confinement estimate (16) is the original full-Fock lower bound. Inserting (4) into (12) produces kinetic allowance of order \((1+e^{-1})\mathcal L_N/N\). The cutoff and ancillary inverse-inertia terms contribute only order \(N^{-2}\) to the kinetic coefficient. The radial ancillary term is controlled by (16) with another coefficient of order \(N^{-2}\). The remaining scalar contributions are bounded by \(C_{g,I}(1+e^{-1})\mathcal L_N\). Replacing each kinetic or radial allowance by the shifted source form adds the corresponding multiple of \(B_N\). This verifies every coefficient order in (17), including

\[
\eta_N\le e+\frac{C_H'(1+e^{-1})\mathcal L_N}{N}
+\frac{C_{m,I}}{N^2},
\qquad
c_N\le\eta_NB_N+C_{g,I}(1+e^{-1})\mathcal L_N.
\]

The coefficient \(C_H'\) can be rank independent because the singular kinetic coefficient in (4) is explicit and independent of \(g\).

The density argument in (18) is valid on the original Dirichlet region. The determinant of the inertia is a polynomial nonzero at an irreducible spin tuple, so its zero set is null. More substantially, the already established Hardy estimate makes \(\|f\|^2/\lambda_1\) integrable for each form vector. A cutoff in \(s\) between \(\delta\) and \(2\delta\) has squared gradient at most \(C/\lambda_1\) on its transition band. Absolute continuity of the inverse-inertia integral makes this derivative error tend to zero. The other gradient term converges by domination. On compact core supports all original multiplication coefficients are bounded, so the scalar and signed fermionic form terms converge as well.

First approximating an arbitrary source vector by compact equivariant cores and then applying these cutoffs gives density without imposing a new boundary at \(\lambda_1=0\). Smoothing and Haar averaging preserve admissibility inside the positive-inertia support. The strict margins in both partitions justify zero extension of each target component into the original full-singlet form.

After the common shift by \(B_N\), the target and source forms are nonnegative. Applying (17) to differences of core approximants makes their countable target images Cauchy in the closed target form norm, including the entire ancillary energy. The exact \(L^2\) isometry identifies the limit. This proves the full-domain assertion rather than only a formal identity on a deleted core. No frame value on the measure-zero reducible locus is needed.

## Heat and scope

The choice in (19) gives \(\eta_N=O(\sqrt{\log N/N})\) and \(c_N=O_{g,m,I}(N^{3/2}\sqrt{\log N})\); the term \(\eta_NB_N\) is included in the latter estimate. Eventually \(\eta_N\le1\), so \(u=\beta/(1+\eta_N)\) remains in the interval required for (14) and the original singlet energy bound.

Confinement gives compact resolvent and finite heat trace for both physical Dirichlet operators at fixed rank. The ancillary sum in (14) supplies the corresponding property for the target tensor operator. Min–max through the closed form isometry therefore gives the indexed eigenvalue comparison and (20). This argument requires neither operator monotonicity of the exponential nor equality of the source and target Hilbert-space dimensions.

Integrating the established upper bound on the original full-singlet energy from \(u\) to \(\beta\) costs at most \((\beta-u)\mathcal E_{m,I}N^2=u\eta_N\mathcal E_{m,I}N^2\). This proves (21) and the same-temperature statement (2), without changing the physical mass or singlet denominator.

The conclusion covers the entire actual region \(\lambda_3>g\), including its intermediate second-eigenvalue band and the zero-inertia set in the form-domain sense proved above. The boundary \(\lambda_3=g\) remains Dirichlet. No estimate on its complement, a position-restricted Gibbs trace, an unrestricted adjoint heat comparison, uniform mass removal, full-sequence thermodynamic limit, or low-temperature coefficient is inferred. The written final scope matches those limits.

The completed adaptive source has consecutive tags (1)–(21), balanced math and environment delimiters, and resolving local links. The sole existing collaborator independently checked these points after the complete substantive audit and wrote no additional review artifact.
