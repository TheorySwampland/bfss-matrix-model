# Full-source review of the three-weak-direction charge comparison

## Verdict

Accepted. Lacia freshly read every paragraph, all 43 numbered displays, and the unnumbered formulas in [three-weak-charge-heat35.md](three-weak-charge-heat35.md), including the shrinking fourth-gap extension and both actual-charge-law conclusions. The accepted source has SHA256 **8f1624a37a3a39ae0e90b74a0e7c97932dabe13a288d40d3d620efddf82a7e5f**. No mathematical correction is required. The final provenance-only replacement was read and independently reversed to recover the fully read source hash **a4469dba1bacd6b2e82ff26b8bd4e9753eafe1bf5c3d5b2c4dae3b1152b32eae**, confirming that all mathematical content and other prose are unchanged.

The review also includes fresh complete reads of both new heat inputs: [shrinking-third-gap-charge-heat35.md](shrinking-third-gap-charge-heat35.md), all 25 displays, SHA256 **2a696f90ecd66f2bc7e6ef16b3a37f1e10329c421c9d8d33438024e050c1084c**; and [four-block-charge-heat35.md](four-block-charge-heat35.md), all 25 displays, SHA256 **ed3a42002c098e7a3ab7d24ebb4c31a629dbf02b6712e56fb75b2c1a6addddb8**. The complete [rank-free weak-plane Hardy source](rank-free-weak-plane-hardy34.md), the [three-block rounding and general tube source](three-block-inertia-rounding26.md), and [screening-control.md](../work/screening-control.md) were reread. The operative rank-adapted one-weak and concentrated two-weak constructions were checked again against their previously completed source audits. The complete entry and prescribed problem were reread.

The reviewer participated in developing the normality transfer, rectangular exclusion, and child bookkeeping before this source was assembled. This is a subsequent complete verification of shared development, not a claim of blind independent discovery.

## Weak sphere and Dirichlet domain

Displays (1)–(5) use the original real color coordinates, coefficient \(1/(2N)\), full fermion space, irreducible carrier, mass, and multiplicity trace. For the separated three-dimensional low cluster, the rank-free connection bound is \(C\le4N/g\). Parallel transport identifies the whole unit sphere, so taking its operator-norm minimum gives the locally Lipschitz function \(\mu\) and weak bound \(|\nabla\mu|^2\le4N/g\) without differentiating a minimizing vector. The bound \(|\nabla\lambda_3|^2\le8\lambda_3\) remains valid almost everywhere at internal crossings.

The normalized sphere cap constant is \(a_3=|S^1|/(4|S^2|)=1/8\), hence \(s_{3,K}=\log(8K)\) for \(K\ge1\). Substitution into the soft angular Hardy inequality gives exactly \(NK/(10\varepsilon)-20K\log^2(8K)/g\). With (3), its positive term is a constant times \(N^{25/12}\), while its remainder is \(O_g(N^{5/12}\log^2N)\).

The auxiliary sphere has normalized measure. Its horizontal connection generates rotations, including under changes of orientation, and integration by parts uses the original base measure. The soft lift has unit fiber norm and its exact Fisher remainder accounts for the normalization derivative. It introduces neither a physical sphere spectrum nor an extra trace factor. The proof uses a positive regularizer in the weak energy; the reciprocal operator norm is nonsingular because a unit Hilbert–Schmidt matrix has squared operator norm at least \(1/N\). Weak integration by parts, monotone convergence, and ordinary Dirichlet closure retain zero inertia eigenvalues and all internal crossings. The arbitrary fermion and carrier coefficients remain throughout.

## First cut and normality transfer

Displays (6)–(9) have sufficient numerical smallness. Cubic stationarity gives \(P_{S_X}(t^2)=at\). Since \(\mathcal I_X\) preserves \(S_X\), the mixed energy is \(a\mathcal E_X(t)\), yielding the exact residual identity (7) even when \(t\) is not an eigenvector. The strong fourth gap then bounds the residual norm. The two-root assignment controls the total squared error by \(64\lambda/g\); no factor \(N\) is introduced. Both roots are occupied. Their mean gap gives the claimed rank bounds and \(\|X-B_0\|^2\le64K\lambda\).

Minimization over all proper flags supplies a two-block projection \(B\), cross-block residual \(Y\), and true orbit normality. The singular-value perturbation bound uses \(\|L_Y\|\le2\rho\). Under \(K\lambda/g\le2^{-80}\), it gives \(G=\lambda_4(B)>g/2\) and \(1-32\rho^2/G\ge3/4\). No matching of this flag with the preliminary cut is assumed.

In (10), normality and Jacobi make the two real mixed sums equal. When the cross spectrum is at least \(G\), spending half its full energy gives (11), with coefficient \(32\rho^2/G\). When a cross eigenvalue lies below \(G\), its complex-linearity forces a real pair. That pair and the central zero exhaust the three lower slots, so the entire child-traceless diagonal space has gap \(G\). The mixed sum vanishes on the relative scalar. Using its other expression and spending half the child-traceless energy gives (12). This also covers a zero cross pair.

Both cases therefore yield the genuine operator inequality \(\mathcal I_B\le2\mathcal I_X\), before a cross gap has been proved. Min--max gives \(\lambda_3(B)\le2\lambda<G\), and the outside-\(S_B\) component of a unit low vector has squared norm at most \(2\lambda/G\). Equal-dimensional principal-angle symmetry and normalization then give (14), with its stated conservative constant \(4\). Concentration transfers at scale \(\sqrt{\lambda/g}\), not at the larger displacement scale \(\sqrt{K\lambda/g}\). The relative scalar in \(S_B\) consequently forces \(p\le4K\). This ordering of the argument is noncircular.

## Rectangular exclusion and child refinement

For the exceptional cross pair, (16) is exact: \(D_J=A_JT-TC_J\) implies \([C_J,T^*T]=T^*D_J-D_J^*T\), and the child gap applies to \(T^*T-I_q/q\). Normalizing the complex matrix by its own Hilbert–Schmidt norm gives energy \(\lambda_{\rm c}\); the Hermitian realification does not alter that eigenvalue. The resulting bound on \(z=\|T\|_{\rm op}\), followed by \(\operatorname{rank}T\le p\), gives (17). Its last upper bound is strictly below one under (6). Thus even a zero cross pair, including the possible \(M_2\) commutant, is excluded using concentration and rank.

After exclusion, the low space is block diagonal and the child counts sum to two. Display (18) is exhaustive, including child zero eigenvalues. Removing and restoring each child center preserves commutators, the displacement, and ambient trace constraints. The three cases have the following bounds before the final nearest-point minimization:

| Location of the two child low directions | Added squared displacement | Final sum of the three smaller ranks |
| --- | --- | --- |
| Both in the large child | \(4608K\lambda\) | At most \(532K\) |
| Both in the small child | \(24K\lambda\) | At most \(4K\) |
| One in each child | \(1024K\lambda\) | At most \(132K\) |

For the first case, \(q\ge N-4K\ge2048K=512K_{\rm child}\), and \(K_{\rm child}=4K\) with energy \(2\lambda\) gives the constants \(576\cdot4\cdot2=4608\) and \(132\cdot4=528\) inside that child. Its smallness ratio is at most \(16K\lambda/g\). For the second case, the ordinary three-block theorem applies because \(p(2\lambda)/G\le16K\lambda/g\); no large-child size hypothesis is imposed on this small child. Its displacement is \(3p(2\lambda)\le24K\lambda\). For the final case, the one-weak two-root calculation requires no lower bound on child size relative to \(4K\), and gives at most \(512K\lambda\) per child.

All these displacements are orthogonal to the first cross residual, and the two final child displacements in the last case are orthogonal to each other. Adding its \(64K\lambda\) allowance gives the uniform constant \(4672\) in (22). Since \(N\ge4096K\), the retained large block is uniquely largest.

## Canonical endpoint

The second minimization is over the actual locus admitting four nonzero orthogonal commuting projectors. It therefore exists by compactness of the flag spaces. Both the competitor and minimizer have fourth inertia gap greater than \(g/2\). Membership in this locus gives a four-dimensional commutative algebra, and the positive fourth gap bounds the full commutant dimension by four. This proves the asserted \(\mathbb C^4\) commutant; dimension counting alone would not suffice.

The projector alignment in (24) has no block-count loss. The aggregate commutator identity gives \(\sum_i e_i^2\le16\cdot4672K\lambda/g<1/4\). Conditional-expectation coefficients lie in \([0,1]\) and sum to one in each column. Rounding at \(1/2\) gives four pairwise orthogonal nonzero projections, with each squared distance from its original projector below one. They are the four minimal projections up to permutation and preserve each rank. This argument does not require the competitor displacement to be normal.

The true minimizer supplies both normality conditions in (25). The smallness in (6) is also stronger than the required radius condition \(\|Y_4\|^2<(g/2)/1024^2\). The general-block tube theorem gives a unique smooth equivariant nearest base on a larger open tube, including all allowed unordered rank types. Thus the preliminary choices need no derivatives. For (3), \(532K<N^{5/12}\) and \(4672K(2\varepsilon)=(73/8)N^{-1/4}\), proving the entire branch inclusion (26).

## Heat assembly

The two complete heat inputs match the domains in (27)–(28) exactly. The shrinking third-gap theorem at exponent \(2/3\) supplies the whole actual third-gap region with exponent \(215/108\). The four-block input supplies the canonical unordered union with the same rank cap and base gap \(g/2\). Its six-edge transport retains the moving connection, full cycle Jacobian, interaction, coefficient fiber, and common shell frame. Its temperature change is restored using the original singlet energy bound. It introduces no rank-type heat label.

For (29)–(30), the trigonometric partition has exact squared sum one and exact gradient cancellation. The two transition bands give \(64/\varepsilon\) and \(16NK/g\), respectively, before multiplication by \(1/(2N)\). Extending the low products by zero uses their vanishing at \(\lambda_3=2\varepsilon\); the separated low space is needed only below that threshold. Positive truncation gives compact support inside each indicated open branch, with kinetic convergence and dominated convergence for multiplication forms. Thus the products belong to ordinary branch Dirichlet domains without assuming regularity of their boundaries.

Coercivity and half the bad kinetic floor leave exactly \((T+M_m)/2\), whose ambient oscillator trace is the factor \([2\sinh(\beta m/4)]^{-9d}\) in (31). The full fermion dimension and \(\dim E\) occur only in this ambient upper bound. The original singlet trial supplies the denominator lower bound, and \(s\log d=O(N\log N)\) is absorbed by the quadratic allowance. The bad exponent \(25/12>2\) gives the stated suppression.

Ordinary zero extension proves the good-branch trace bounds. The three-cutoff map is isometric and its direct-sum form is at most the source form plus \(w_N\). Variational min--max therefore has precisely the direction in (33). The conclusion is at the same original temperature. There is no use of operator monotonicity of the exponential, a charged Gibbs moment, or a sum over preliminary flags or weak directions.

## Shrinking fourth gap

Displays (35)–(43) use the gap dependence explicitly. Put \(\tau=1-b>0\), \(c=1-\tau/3\), and \(\kappa=\tau/2\). Then \(K_N\varepsilon_N/g_N=2^{-10}N^{-\tau/6}\to0\), while \(N/K_N\to\infty\) and \(\varepsilon_N/g_N\to0\). These verify every geometric and weak-cluster hypothesis eventually. The kinetic floor is of order \(N^{2+\tau/6}\); its angular subtraction is \(O_b(N^{1-\tau/2}L_N^2)\), and the global IMS cost is \(O_b(N^{1-\tau/2})\).

The varying union (37) uses rank cap \(\mathcal K_N=N^\kappa\). The geometric radius divided by \(\sqrt{G_N}\) tends to zero, and \(532K_N<\mathcal K_N\). Thus the fixed rank cap from (28) is not being reused. The parametric inner theorem instead applies with its strong-gap variable equal to \(G_N=g_N/2\), its rank cap equal to \(\mathcal K_N\), its frame gap equal to \(\gamma_N=N^{-c}/4\), and radius-ratio constant \(2\sqrt6\).

The inner radius is \(2R_k=2\sqrt6a_k\), and the image radius is below \(3\sqrt6a_*\). Since \(a_*/\sqrt{G_N}=\sqrt2N^{-\tau/12}\), both lie in the required cone for large rank. The actual image first gap exceeds \(2\gamma_N\). Each component shift is locally constant on its canonical rank type; the maps preserve their base and have disjoint images. The common coordinate-defined frame and its shell heat sum therefore give one isometry on the entire inner union.

All powers in (39) were checked independently. In order, the allowances are \(N^{2-\tau/12}\), \(N^{2-\tau/6}\sqrt{L_N}\), \(N^{2-\tau/2}\), \(N^{2-5\tau/12}\), \(N^{2-\tau/6}\sqrt{L_N}\), \(NL_N\), and \(N^{1+5\tau/12}\). The factors \(2\) and \(\sqrt2\) in its geometric terms agree with \(G_N=g_N/2\) and \(\gamma_N=N^{-c}/4\). The parametric constants are independent of all three varying gap and rank parameters. Uniformizing coefficients on \(H+B_N\ge0\) pays the signed-Hamiltonian shift, and the ancillary heat estimate and singlet energy bound restore temperature. This proves (40), with a harmless extra square-root logarithm.

The weak-graph inequality gives \(\lambda_3\ge\rho^2/(6k)>N^{-c}\) on the outer cutoff support, with strictness from \(\rho>R_k\). The radial IMS term is \(O(N^{c-1})\). The whole outer branch is one ordinary Dirichlet subdomain of the shrinking third-gap region. Applying that theorem at exponent \(c\) gives \(2-(1-c)/36=2-\tau/108\), which dominates the inner allowance. The original high branch has the same input. The final three-branch min--max proof therefore gives (42), for each fixed \(0<b<1\), with no hidden specialization of a fixed-gap constant.

## Charge law and scope

For arbitrary realizing degree \(q_E\), the ambient oscillator estimate and original singlet trial give the domain-independent bound \(CN^2+q_E\log d\) for the positive logarithmic ratio. On the tail \(q_E>BN\), the second moment gives probability at most \(C_q/B^2\) and mean degree at most \(C_qN/B\). On the head, the corresponding uniform growing-degree theorem applies. This proves exactly (34) and (43), with \(N\to\infty\) first at fixed \(B\), and then \(B\to\infty\). Uniform second moments give the stated uniformity in \(\beta\).

For the actual fixed-color-deletion law, the corner highest weights lie in the root lattice. The charge-length construction realizes each required carrier, or its conjugate, in some adjoint tensor degree at most its integer charge length. The actual length second moment is \(O(k^2N_{\rm original}^2)\). For fixed deleted rank and corner rank at least half the original rank, this is \(O(N_{\rm corner}^2)\), as required after relabeling. This application keeps the actual charge distribution; it neither replaces the conditional corner state by a charged Gibbs state nor imposes a hard degree cutoff.

The scope is correct. The source proves complete ordinary Dirichlet comparisons on the fixed fourth-gap region and on each shrinking region with fixed exponent \(b<1\). It does not estimate the actual Gibbs or corner probability of those regions, treat the endpoint \(b=1\), or establish the leading rank defect or any of the prescribed planar, mass-removal, and low-temperature limits.

## Verification record

A separate exact rational check verified the parameter exponents and rounding constants. The accepted source has all 43 sequential equation tags, balanced math delimiters, and existing local reference targets. These mechanical checks supplement the complete mathematical and domain audit above.
