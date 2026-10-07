# Gaussian bridge Gibbs localization review

Lacia read every paragraph, all 16 numbered displays, and the additional inline formulas of the final [Gaussian bridge Gibbs localization source](gaussian-bridge-gibbs-localization33.md). The verdict is **PASS**. The scalar bridge estimate, kinetic spectral split, actual charged probability bound, ordinary Dirichlet form construction, entropy cancellation, and stated scope are correct. No mathematical correction was required.

This is the sole consolidated full-source review. Lacia separately checked the proposed mechanism during development and then read the complete assembled proof. Root proposed the bridge and spectral split and checked its constants. The provenance is shared development followed by complete verification, not independent rediscovery of the accepted Gaussian theorem. The [entry](../ENTRY.md), [problem](../input/problem.md), complete [Gaussian gap source](uniform-gaussian-inertia-gap32.md), complete [adjoint Gibbs localization source](adjoint-gibbs-spectral-localization27.md), and the physical setup and actual Gibbs estimate in [growing-charge Gibbs energy](growing-charge-gibbs-energy30.md) were read for this audit. The threshold in [shrinking-gap growing-charge comparison](shrinking-gap-charge-heat31.md) was checked for the final scope statement.

The review requested two prose clarifications: the initial denominator statement now refers precisely to the probability normalization, and the sentence after (16) identifies the same unrestricted charged trace in the entropy cancellation. Both changes and the final provenance paragraph were read. The frozen source SHA256 is

    a825e11f01ae068dafbeff46e8871ec27a51cc72be8a967a80c5866f944fa385

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The original kinetic coefficient, mass, full fermion fiber, complete interactions, and actual charged multiplicity trace are retained. No external dimension factor is inserted. | Pass |
| (2) | The ambient coercivity holds componentwise in the external carrier. The cited actual Gibbs theorem gives a uniform kinetic constant for every stated linear adjoint-degree budget. | Pass |
| (3) | The Gaussian constant, choice of \(a\), and gap \(g_N=a/N\) agree with the later bridge time. The retained region is open and invariant. | Pass |
| (4) | The full-to-Dirichlet ratio and its uniform constant follow from (16), including every \(N\ge2\). | Pass |
| (5) | The heat kernel is the one for \(-\Delta/(2N)\) in exactly \(9(N^2-1)\) real traceless coordinates. | Pass |
| (6) | Completing the square gives midpoint \((x+y)/2\), normalization \((N/(\pi\tau))^{M/2}\), and covariance \(\tau I_M/(2N)\). | Pass |
| (7) | The Gaussian theorem applies uniformly to this arbitrary deterministic midpoint with parameter \(\gamma=\tau/2\). The strict bad event is bounded by \(2e^{-6N}\). | Pass |
| (8) | Integrating the positive scalar kernel bound in both variables gives the Schur norm bound. The projection identity gives \(\|J_\tau K_\tau\|^2=\|K_\tau J_\tau K_\tau\|\). | Pass |
| (9) | The inverse semigroup is bounded by \(e^{\tau\Lambda}\) on the indicated spectral subspace, giving the claimed squared norm. | Pass |
| (10) | The Hilbert–Schmidt split keeps arbitrary off-diagonal spectral correlations. The spectral Markov estimate and \((u+v)^2\le2u^2+2v^2\) give exactly the displayed two factors of two. | Pass |
| (11) | The choices give \(\tau_N\Lambda_N=N\) and \(2g_N=c_*\tau_N/2\) without an extra factor of rank. | Pass |
| (12) | The two terms in (10) become \(4e^{-4N}\) and \(1/4\). Their sum is at most \(1/4+4e^{-8}<1/2\) for every allowed rank. | Pass |
| (13) | The scalar invariant cutoffs form an exact binary partition and map the original form domain into the two ordinary Dirichlet form domains. | Pass |
| (14) | The singular-value Lipschitz bound gives \(|\nabla\lambda_1|\le4\sqrt{\lambda_1}\). The original kinetic coefficient then yields \(4\pi^2/(Ng_N)\), whose bad-event mean is bounded as stated. | Pass |
| (15) | The cutoff isometry, entropy increase under binary pinching, exact IMS identity, and branch Gibbs variational principles give the stated sign and weights. | Pass |
| (16) | Dirichlet min–max bounds the complementary trace by this same \(Z_E\). Collecting its weighted logarithm gives the denominator \(1-p\); the stated upper constant follows from monotonicity on \([0,t_*]\). | Pass |

## Bridge and density audit

The only positive kernel used is the scalar free kinetic kernel. Pointwise domination in (7) does not by itself establish an operator-order inequality with \(\varepsilon_NK_{2\tau}\), and the proof explicitly avoids that inference. The Schur argument gives exactly the operator norm needed for the spectral restriction. Tensoring by the complete coefficient identity preserves the norm; restricting to the invariant physical space can only decrease it. Every operator used in the restriction commutes with the combined gauge action.

The density estimate applies to an arbitrary positive trace-one operator with finite kinetic mean. Neither its commutation with the free kinetic operator nor its interacting form energy after spectral projection is required. In detail, the low-energy Hilbert–Schmidt term is bounded by the operator norm from (9), while the high-energy term is bounded by \(\operatorname{Tr}\rho(1-P_\Lambda)\le\operatorname{Tr}\rho T/\Lambda\). The triangle inequality controls the cross contribution instead of discarding it. Thus applying (10) to the actual interacting Gibbs state introduces no free-state or conditional-state substitution.

The accepted Gaussian theorem is used with its original traceless normalization and with no bound on the midpoint. This uniformity is what permits integration over both free-kernel endpoints. The result is a position probability for the actual unrestricted charged Gibbs state, normalized by its own \(Z_E\).

## Dirichlet and entropy audit

The two-Lipschitz singular-value bound is valid globally because \(\|L_{\Delta X}\|\le2|\Delta X|\). Composing its smallest singular value with the cutoff produces a bounded weak-gradient row: the only transition is where \(g_N<\lambda_1<2g_N\). Spectral multiplicities therefore cause no differentiation problem. Both cutoff functions vanish at the appropriate spectral boundary, and \(\chi_{\rm b}^2\le\mathbf1_{\{\lambda_1<2g_N\}}\) also holds on the boundary itself.

The ordinary Dirichlet assertion does not assume a smooth boundary. For a compact original core vector, replacing \(\chi\) by \((\chi-\eta)_+\) gives compact support strictly inside the relevant open set. Sobolev approximation and compact-group averaging then produce physical Dirichlet approximants. Almost-everywhere vanishing of the gradient on the zero set justifies the limit as \(\eta\downarrow0\). The bounded cutoff gradient and the original coercivity extend this construction to the complete regulated form domain. All original multiplication forms pass through the same scalar partition, including the signed Yukawa form.

The original Gibbs entropy is finite, and binary pinching increases it by at most \(\log2\). The two shifted branch energies are finite because they are nonnegative, their weighted sum is the original finite shifted energy plus the bounded IMS term, and each retained branch has positive weight. This validates the branch Gibbs variational argument and the finite conditional entropies. Zero-weight branches are omitted.

The important normalization step is exact: \(Z_E^{\mathcal B_N}\le Z_E\) uses ordinary Dirichlet min–max in the same charged physical space. Consequently the complementary term cancels against part of the full logarithm, leaving \((1-p)\log(Z_E/Z_E^{\mathcal D_N})\). A fixed good probability suffices; a vanishing bad probability is not needed. The bound \(p\le t_*<1/2\) also ensures a nonzero good branch and hence a positive good Dirichlet trace.

## Constant and scope

The final constant is finite and independent of rank because \(Ng_N=a=c_*/(32C_T)\). Its potentially large dependence on \(c_*^{-1}\), the fixed mass, degree budget, and temperature interval is retained. The source makes no mass-uniform claim.

The result localizes each actual charged trace to its own smallest-inertia region at threshold \(a/N\). This region does not imply the \(\lambda_2>N^{-1/2}\) hypothesis of the existing shrinking-gap charged-to-singlet comparison. The source therefore correctly leaves that comparison at the new threshold, the leading rank defect, and every prescribed limiting or low-temperature conclusion unresolved. It makes no claim that a physical Gaussian-noise screening map has small kinetic cost.

The final source needs no further correction. Only this review file was added by the reviewer; no canonical result, status record, or commit was changed.
