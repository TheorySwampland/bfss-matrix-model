# Lacunary tree geometry review

The complete [source](lacunary-tree-geometry.md) and all twenty-five numbered equations pass independent review. The [entry](../ENTRY.md), [problem](../input/problem.md), [block normal geometry](block-normal-geometry.md), [charged tree budget](charged-cluster-tree-budget.md), and relevant domain and ambient-scaling sections of the [near-unit theorem](near-unit-two-block-heat.md) were read. The normal-radius clarification after (11) and the empty-tree convention after (24) were also checked.

## Equation ledger

| Equation | Check | Result |
| --- | --- | --- |
| (1)–(4) | Finite certificate, centroid bounds, and descendant scale decay | Pass |
| (5) | Rank-dependent gap and coefficient compatibility | Pass |
| (6)–(11) | Operator-norm inverse, contraction, normal constraint, and quadratic pinching error | Pass |
| (12)–(16) | Tagged branch, spectral projection comparison, and genuine injectivity | Pass |
| (17)–(21) | Scalar quotient, deterministic radii, and exact child-domain inclusion | Pass |
| (22)–(25) | Uniform caps, center displacement, fast cone, leaf cap, and ambient scaling | Pass |

## Projection and injectivity

The centroid of each finite component lies in its convex hull. Comparing the deleted edge endpoints with these centroids gives \(R_v\ge e_v-2D_v\), hence \(D_v\le R_v/254\). A descendant center separation is at most its parent's component diameter. These facts prove every bound in (4); the spanning-tree algorithm supplies a sufficient certificate, without a completeness claim.

On cross matrices, the scalar-center commutator has norm \(|\Delta_I|\) and the internal commutator has norm at most \(2M\). Expanding their squared sum gives \(12RM+36M^2\). The derivative of the chosen conjugation is \([Z,T_KH]\), with the sign in (10). The three derivative contributions listed after that equation sum to \(216Re+1008R^2k\). The resulting Newton contraction constant is exactly \(126270e/R\).

The stronger bound \(\|[D_I,K]\|\le(R+2M)k\) gives the asserted normal radius. For the diagonal error, the first commutator is off block and vanishes under pinching. Unitary integral remainders bound the remaining \(D\)-term by \(3Rk^2\) and the conjugated \(E\)-correction by \(2ek\). With \(k\le8e/R\), their sum is at most \(208e^2/R<256e^2/R\). No internal commutativity or simple spectrum is needed.

The tagged projected spectral gap is \(R/2-R/512-3R/128=243R/512\). The sign-resolvent difference has projection norm at most the perturbation norm divided by twice the common gap, proving (15). Principal-angle rotation gives (16). At the first actual background, \(M/R_B\le2/255\) still makes the Neumann relative error less than \(1/10\). The common radius allowance \(a\), rather than the possibly zero actual first displacement, gives the stated contraction constant below \(0.00756\).

Both normal decompositions solve the same normal equation after the relative cross rotation, so that rotation vanishes. Their common projector then determines both diagonal and cross pinching of \(X\). This proves actual injectivity modulo internal frames. The positive intertwiner gap and small shape operator give local nonsingularity. Internal collisions do not affect this argument.

## Quotient and nesting

The infimum in (18) defines an open invariant neighborhood. For a witness with residual error below \(s\), taking the normalized trace gives \(|b_I|<s\); thus ordinary orbit distance is below \(2s\). This factor two is only a comparison of neighborhoods.

At a node, subtract the witness's scalar tuple before applying the normal projection. The uncentered child error is below the deterministic radius in (19). Centering that child changes its error only by another common scalar tuple. Consequently its quotient distance, without a factor-two loss, is below its prescribed child radius. This proves (21) for the actual canonical centered child coordinates.

Taking reciprocals in (19) and summing the geometric series of inverse active scales proves (20). Each child-center error before parent centering has Euclidean norm below \(6\epsilon\). Parent centering can enlarge an individual displacement to \(12\epsilon\), but cancels from the difference of the two centers. The relative separation therefore loses at most \(12\epsilon\), as used in (22). Centered internal errors are below \(4\epsilon\). Equations (17) and (4) then give all cap, tagged-band, and normal-radius margins. The terminal cap is \(2M_*\), as explicitly stated.

Every point of a retained child neighborhood has ordinary orbit distance below twice its radius. Therefore the entire fixed product of those neighborhoods lies inside the parent's internal amplitude cap. The product is independent of center and fast coordinates and contains the actual internal projection. Zero extension of Dirichlet sections into this product preserves the child constraints needed for recursion. The corresponding fixed invariant child-domain variant must be retained in the local heat comparison; enlargement to the whole amplitude ball would lose the argument.

Finally \(r_v>R_v/2\ge\underline r_v\). The cube-root bound in the budget gives \(\delta_v\underline r_v^3\ge2^{24}(n_v/N)\), and (23) gives the correctly scaled cone. Thus (25) uses the original ambient coefficient without changing Hamiltonian coordinates or the regulator.

## Scope

This establishes nested injective charts for the explicitly certified neighborhoods, including the bounded-leaf case with no active split. It provides no complete valley coverage, invariant partition, localization derivative bound, or thermal limit. Those limitations are stated accurately in the source.
