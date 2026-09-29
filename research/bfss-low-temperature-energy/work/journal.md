# Research journal

## 2026-09-29

### Scope

The initial worktree was clean at `40cc08f`. The research lead read [ENTRY.md](../ENTRY.md), [the complete problem](../input/problem.md), the authoritative upstream copy, and the supplied source/status indexes in full. The exploration uses only this unit and temporary storage for writes. The root repository instruction file remains unchanged; `AGENTS2.md` does not apply and was not read.

The goal is the complete proposition: finite full-sequence planar energies for the stated small masses and temperatures, finite subsequent mass removal, and the exact final low-temperature coefficient. This session does not redefine that goal as a literature survey, a proof of trace finiteness, or a gravity-side calculation.

### Route

| Route | Record | Result status |
| --- | --- | --- |
| Operator normalization, gauge action, supersymmetry, domain | [operator-audit.md](operator-audit.md), [operator-review.md](operator-review.md) | Direct algebra and finite-N facts, with independent review |
| Fixed-mass trace bound, pressure compactness, derivative passage | [pressure-limit.md](pressure-limit.md), [pressure-review.md](pressure-review.md) | Proved partial result and explicitly conditional reduction |
| Flat direction, Weyl projection, fragmentation | [infrared-limit.md](infrared-limit.md) | Exact auxiliary calculation and geometric bound; no BFSS trace comparison |
| Primary source and coefficient | [source-audit.md](source-audit.md), [source/](source/) | Checked dictionary and gravity algebra; no matrix-model derivation |
| Block construction for a planar limit | [planar-existence.md](planar-existence.md) | Exact product-state identity and audited obstruction to naive subadditivity |
| Spectral counting | [spectral-route.md](spectral-route.md) | Proved high-energy tail bound and reviewed conditional Laplace/entropy reduction |

### Decision

* No normalization or domain contradiction was found. The scalar mass is a positive perturbation of a nonnegative Hamiltonian; its finite-N ground energy is strictly positive and tends to zero when the mass is removed at that fixed N. This does not decide the prescribed order of limits.
* Keep the complete singlet ensemble and its unshifted energy. Neither a BMN phase nor a selected metastable branch may replace it.
* Finite-N infrared divergence, a free Cartan model, and a phase at a shrinking temperature scale do not by themselves refute the proposition.
* Fixed-positive-mass estimates yield subsequential compactness. Full-sequence uniqueness remains a separate task. Pressure differentiability must be established where the problem requires an energy limit at every temperature.
* A radius estimate with an integrable planar contribution plus a vanishing coefficient multiplying the finite-N logarithmic divergence would suffice for regulator removal. It has not been proved for BFSS.
* Recomputing the number \(7.407166\ldots\) checks conventions only. The equation of state for the specified matrix trace remains to be established.
* A macroscopic Gaussian block insertion has planar energy cost. Haar twirling does not project a state onto singlets, and compactness of the gauge group does not guarantee subplanar projection entropy. Ordinary rank superadditivity would also be insufficient for an \(N^2\)-normalized limit. These obstructions concern attempted proofs, not the existence of the limit.
* The entropy-pressure power-law equivalence needs monotonicity of the cumulative entropy, not concavity. General recovery of the entire entropy from pressure still fails. Fixed-mass high-energy tails are controlled; the missing spectral information concerns low-energy interacting singlet multiplicities and uniqueness.

### Review

The operator and pressure routes were reviewed by agents who did not author the corresponding proofs. A separate review of the auxiliary Cartan calculation checked its Weyl character, pole, energy bound, and packing constant. The direct Clifford/color calculation is reproducible with

```sh
uv run --no-project python research/bfss-low-temperature-energy/work/check-algebra.py
```

The run passed 6,561 exact fourth-order Clifford trace checks, the contracted gamma identity, numerical orthonormal-basis/Casimir checks for \(SU(2),SU(3),SU(4)\), the Gaussian quartic factor, and an exact rational comparison of the fifth powers of the three coefficient expressions. Numerical Casimir errors were below \(4\times10^{-15}\). These checks concern finite algebra; they do not verify a large-N or low-temperature limit.

Review corrected one compressed analytic argument: polynomial energy moments do not alone justify arbitrary coordinate moments. Mass convexity is now proved by the Gibbs variational principle, and the first mass derivative is justified by the positive form bound \(W\leq H_{N,\sqrt{s}}/s\). The abandoned shortcut is retained in the review record for traceability.

Independent review of the spectral route also corrected two endpoint qualifications: continuity-point convergence does not determine a raw count at an entropy jump, and a maximizer criterion after mass removal must include right-limit regularization. Both are now explicit. The block calculation was independently checked down to its Gaussian contraction constants and the domain of its unrestricted-trace inequality.

### Completion audit

The current canonical [status](../output/status.md) records the requirement-by-requirement audit. The research objective remains active: none of the three requested full limits has been proved or rigorously refuted. This turn constitutes progress through new derivations, independent checks, and committed research state; it is not a wait or a blocked turn.

## Continuation 1

Date: 2026-09-29. The starting worktree was clean at `975c994`. The preceding turn is classified as progress: it established and committed the fixed-mass estimates, independent reviews, and precise open proof obligations. The entry and current canonical status were reread before selecting new routes.

### Result

| Route | Record and independent review | New evidence |
| --- | --- | --- |
| Thermal scaling and regulator comparison | [thermal-scaling.md](thermal-scaling.md), [thermal-review.md](thermal-review.md) | Unconditional rank-uniform energy upper bound \(27t\log(1/m)+O_t(1)\); exact virial/Yukawa identities and proof that all finite-dilation constraints add no control beyond virial |
| Regulated vacuum floor | [vacuum-floor.md](vacuum-floor.md), [vacuum-review.md](vacuum-review.md) | \(H_{N,m}\geq(16\sqrt{30}-173/2)(N^2-1)m^2\) for \(0<m\leq1\); optimized small-mass lower coefficient and rigorous restriction on simultaneous mass-temperature paths |
| Supersymmetric deformation | [deformation-bound.md](deformation-bound.md), [vacuum-review.md](vacuum-review.md) | Exact BMN BPS trial-state identity; a concrete total-radius condition sufficient for a vanishing planar vacuum upper bound; identification of Myers and localization obstructions |
| Exact singlet trial state | [gibbs-trial.md](gibbs-trial.md), [gibbs-review.md](gibbs-review.md) | Exponentially many actual singlet eigenvalues below an explicit positive energy density; uniform obstruction for the projected oscillator family; negative initial energy slope in an explicit correlated fermion state |

These results concern the original full-singlet scalar-regulated model or explicitly labeled auxiliary trial states. No auxiliary ensemble has replaced the original one. In particular, the vacuum floor tends to zero with mass and does not disprove the iterated limit, while the improved upper bound still diverges and does not prove finite mass removal.

### Review and calculation

Independent review checked each new theorem. The thermal proof now uses Gibbs variational comparisons under unitary dilation and parity, avoiding unnecessary differentiation of an unbounded trace family. Mixed covariances are defined through diagonal form expectations. The algebraic witness showing failure of moment closure was strengthened to respect the Yukawa-radius bound as well. The vacuum note explicitly includes both signs of the weighted supercharge square; the BMN radius bound is labeled an implication rather than an equivalent rewriting.

The existing command

```sh
uv run --no-project python research/bfss-low-temperature-energy/work/check-algebra.py
```

now also checks the regulator-floor constants, the optimized logarithmic comparison, and the projected Wick formula through direct four-index contractions for \(N=2,3,5\) at four oscillator parameters. It passed; the largest relative Wick discrepancy was below \(9\times10^{-13}\). An exact constant-term check gives 366,080 fermion singlets for \(SU(2)\) with eight adjoint complex fermions. These finite checks corroborate the derivations, not the unproved thermodynamic limits.

The Gibbs review separately checked the precise applicability of the Cohn–Kumar regular-polygon theorem used in the oscillator-family obstruction, along with the projected covariance, Jensen normalization, min–max argument, and correlated fermion variance. The new exponential state-count bound has a positive limiting energy threshold; it has not supplied the required entropy asymptotic near zero.

### Open step

The most concrete new continuation is the correlated state in [Gibbs trial, equation (22)](gibbs-trial.md#correlated-fermion-gaussian). Its initial energy derivative is \(-8(N^2-1)/\omega\), but a Taylor expansion at each fixed rank does not give a common finite-parameter improvement. Bound its remainder, normalization, kinetic derivatives, and the corresponding mixed-state Gram entropy at the planar scale. An alternative is a selected BMN BPS state's rank-uniform total-radius estimate with mass divergence slower than \(\mu^{-2}\).

Retaining the positive quartic term in the new oscillator comparison also suggests a bosonic zero-dimensional matrix-integral bound. [Austing–Wheater](https://arxiv.org/abs/hep-th/0101071v2) establish convergence of the nine-matrix bosonic integral at every fixed rank. A suitable quantitative bound on its rank dependence has not been derived here, so fixed-rank convergence was not used to claim a better planar estimate.

The completion audit remains negative: full-sequence planar uniqueness, finite regulator removal, and the exact low-temperature law are not proved or refuted. This continuation produced stronger unconditional inequalities and spectral information and is progress, not a repeated blocker.
