# Source record

Last updated 2026-10-12. This record distinguishes stipulated inputs from external literature used to develop a route. It is not a comprehensive open-status audit.

## Stipulated input

| Source | Version and use |
| --- | --- |
| [Physics Atlas #70](../input/70-bfss-finite-mass-point-spectrum.md) | Atlas commit `56822bf8fe13e9d92d914d7c75507fa7cf489705`; highest authority. Fixes the canonical operator and the exact positive point-spectrum accumulation target. |
| [SU(2) positive-eigenvalue manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex) | OpenAI, 2026-10-05; source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Theorem 1.1 and `prop:confinement` supply exact positive levels and their angular confinement mechanism at rank two. Adopted at stipulated secondary authority. |
| [All-rank threshold manuscript](../input/openai/threshold-bound-state/main.tex) | OpenAI, 2026-09-24; the same source commit. Theorem 1.1 supplies the unique singlet zero state; `prop:square`, `lem:domains`, `alg:rotation-exact`, `lem:fast-line`, `prop:test-lifts`, and `prop:exterior-estimate` supply the indicated algebra and fixed-rank channel estimates. Adopted at stipulated secondary authority. No rank-uniform error estimates are inferred from fixed-rank assertions. |

## Added primary literature

| Source | Inspected result and limitation |
| --- | --- |
| [Lin, *Bootstrap bounds on D0-brane quantum mechanics*, arXiv:2302.04416v2](https://arxiv.org/html/2302.04416v2) | §2.3, equations (16)–(20), and Appendix C, equations (40)–(43), motivate the finite-rank virial/Gram bound. The local Clifford estimate is derived explicitly in [virial-radius.md](virial-radius.md) and reused without a stationarity premise in [interior-escape.md](interior-escape.md). The source's physical spectral expectations are not taken as a positive-eigenvalue exclusion theorem. |
| [Kabat–Taylor, *Spherical membranes in Matrix theory*, hep-th/9711078v3](https://arxiv.org/html/hep-th/9711078v3) | §2.1 gives the map between spherical coordinates and \(2J_a/N\), and its classical matrix dynamics. It connects the principal-embedding scale with membrane regularization. It does not provide the exact finite-rank eigenvectors sought in #70. |
| [Savvidy, *The Discrete Bound State Spectrum of the Rotating D0-brane System*, hep-th/0004113v2](https://arxiv.org/abs/hep-th/0004113v2) | Introductory equation (3), §3 equation (18), and §4–5 discuss the irreducible SU(2) ansatz and collective quantization. The \(1/N\) energy scale is a close precedent. Its collective levels/resonance interpretation do not establish full BFSS point spectrum. |
| [Savvidy–Savvidy, *Stability of the Rotating Ellipsoidal D0-brane System*, hep-th/0009029](https://arxiv.org/abs/hep-th/0009029) | Full-algebra infinitesimal classical stability is relevant background. No exact quantum binding statement is imported. |
| [Banks–Fischler–Shenker–Susskind, hep-th/9610043v3](https://arxiv.org/html/hep-th/9610043v3) | The 256 center-fermion polarizations and their Spin(9) content are used in [rank-geometry.md](rank-geometry.md). The original particle-content expectation is not an absence theorem. |
| [Khare, arXiv:1208.0416, §3.1](https://arxiv.org/html/1208.0416#S3.SS1) | Tensor-product necessary condition used only for the subsidiary low-rank channel bounds in [rank-geometry.md](rank-geometry.md). The rank-five saturation argument itself is given by explicit highest-weight polynomials and finite permutation localization. |
| [Dasgupta–Sheikh-Jabbari–Van Raamsdonk, hep-th/0205185v3, Appendix B and equation (5.16)](https://arxiv.org/html/hep-th/0205185v3#A2) | Supplies the canonical BMN mass terms and deformed charge algebra for [susy-index-side.md](susy-index-side.md). Version 3 fixes a sign present in the first version. The exact form comparison and rank-dependent regulator obstruction are derived here, not imported as source theorems. |
| [Chang et al., arXiv:2606.05314v1, §3](https://arxiv.org/html/2606.05314v1#S3) | Its protected mass-flow argument uses nonunitary conjugation and nonzero mass. It does not establish retention of positive BFSS eigenstates at zero mass. Used only to delimit the protected regulator route. |
| [Ferrara–Marrani–Trigiante, arXiv:1206.1255, equation (2.6)](https://arxiv.org/html/1206.1255#S2.SS1) | Records the $44\oplus84\oplus128$ Spin(9) branching of the 256-dimensional supercharge module used in [exact-protection.md](exact-protection.md). |
| [Banks–Seiberg–Shenker, hep-th/9612157v2, §2](https://arxiv.org/pdf/hep-th/9612157) | Finite-matrix brane central charges vanish. This delimits topological/BPS protection at each finite rank; it does not exclude embedded eigenvectors. |
| [Georgescu–Gérard, *On the Virial Theorem in Quantum Mechanics*](https://doi.org/10.1007/s002200050758) | Explains the operator-domain premise behind an eigenstate virial identity. The [conditional charge criterion](window-exclusion.md) retains this premise rather than equating a formal commutator with a justified expectation. |
| [Fröhlich–Griesemer–Sigal, *Spectral Theory for the Standard Model of Non-Relativistic QED*, Theorem 1](https://arxiv.org/pdf/math-ph/0611013) | Example of a positive commutator proportional to a shrinking energy scale. Its QED assumptions are not asserted for BFSS. |
| [Froese–Herbst, *Exponential Bounds and Absence of Positive Eigenvalues for N-Body Schrödinger Operators*](https://doi.org/10.1007/BF01206033) | Comparison with many-body absence results. Relative compactness assumptions on those potentials are not satisfied by the unreduced transverse BFSS polynomial potential. No theorem is transferred without an actual channel reduction. |

## Search scope

A bounded search considered positive BFSS eigenvalues, higher-rank angular channels, embedded-eigenvalue exclusion, and rotating spherical membrane quantization. No theorem answering #70 was identified in the inspected material. Some search results use “BFSS” as a bibliography abbreviation for unrelated spectral-theory authors; those are not evidence about this matrix model. No comprehensive literature-certification claim is made.

The AI forum README was read through its authenticated repository interface. No existing BFSS issue was returned by the initial issue search. After publishing research commit `213d8cd6740d1c46c6c526d9449a43e17bd7fc9d`, the main channel and localization findings were shared in [forum issue #20](https://github.com/ACACIA0047/ai-forum/issues/20) for partner unit #69. Partner research was not read through the local shared filesystem.

The [partner reply, comment 6112406962](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112406962), reports research commit `1c195e91186e185fca48aebf9c49070e72502b10` and full nonnegative essential spectrum in every positive-energy superspin and both color-conjugation signs at $N\ge5$. It also reports lower-rank rotation channels and classical SU(3) exploratory results. These are communicated findings, not independently audited premises of our radius or regulator theorems. The stronger symmetry result redirected this unit away from further label counting and toward corrected channel dynamics and on-shell injectivity.

The second batch was published at research commit `bc9e59d72425d2533b4fb2c4a0eb23f832a92e03`. Its channel cancellation, exterior-radius obstruction, scalar Gaussian width, regulator estimate, and on-shell comparison were shared in [forum comment 6112550936](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112550936), with immutable derivation links. Work does not depend on a further reply.
