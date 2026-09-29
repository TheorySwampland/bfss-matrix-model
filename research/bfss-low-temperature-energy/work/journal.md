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
