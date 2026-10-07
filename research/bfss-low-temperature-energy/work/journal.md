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

## Continuation 2

Date: 2026-09-29. The starting worktree was clean at `a2b1764`. The entry and canonical status were reread. The preceding continuation produced new inequalities, state counts, independent reviews, and commits, so it was substantive progress rather than a blocked turn.

### Correlated state

The finite-parameter uniformity gap has been closed for a single-matrix specialization. Its exact fermion norm is a product of eighth powers of root-gap coshes. The normalized fermion derivative metric is bounded by one quarter of the norm-logarithm Hessian; this cancels its kinetic cost against the scalar amplitude term. Combining the exact radius identity with a Gaussian fourth-moment estimate yields

\[
\frac{\inf\sigma(H_{N,m}|_{\mathrm{singlet}})}{N^2}
\leq\left(1-\frac1{N^2}\right)
\left(\frac{6169}{972}+\frac{2285}{1944}m^2\right),
\qquad 0\leq m\leq\sqrt8.
\]

For \(m\leq1\), this improves the previous frequency-two Gaussian bound by at least \((343/972)(1-N^{-2})\). The statements and proof are in [single-matrix-algebra.md](single-matrix-algebra.md) and [single-matrix-bound.md](single-matrix-bound.md). This is a ground-energy bound with a still-positive threshold, not a thermal-energy bound.

[gram-entropy.md](gram-entropy.md) proves the operator comparison \(I\preceq G_\tau\preceq e^{60\tau^2d/\omega}I\) for the full Yukawa-tilted singlet mixture, retaining entropy density at least \(7/4-60\tau^2/\omega\). A Gaussian Fock-space path argument proves the operator-valued moment estimate directly. A color Casimir bound controls its coefficient. The same argument with weighted Hermite degree bounds normalized kinetic derivatives by \(30(1+e)\tau^2d\). Single-matrix mixed states consequently have complete finite-parameter energy and entropy estimates; an extensive lower bound on their Yukawa gain remains open.

[correlated-control.md](correlated-control.md) treats the full nine-matrix pure tilt. It establishes normalization, every radial moment, and an explicit finite-parameter Yukawa gain. The newly available chaos estimate also supplies its kinetic bound. An exact \(SU(2)\) example disproves a global spatial-Hessian bound and global log concavity of its position density. Only the quartic increment remains uncontrolled for this family's uniform total-energy improvement. The fixed-rank energy Taylor coefficient through second order is recorded separately from the unresolved uniform remainder.

### Review and verification

[correlated-review.md](correlated-review.md) independently checks the single-matrix Berry connection, derivative metric, kinetic cancellation, Gaussian moments, combined variational constants, Gaussian operator lemma, color Casimir, chaos kinetic bound, and mixed-state energy decomposition. A separate subreview checks the full-tilt determinant normalization, third-cumulant bound, explicit constants, and Hessian counterexample.

The original finite-algebra script now additionally checks the traceless fourth moment by direct Wick contraction in \(SU(2),SU(3),SU(4)\) bases, the scalar divided-difference metric inequality, and exact rational constants. A new direct fermion Fock computation independently checks the norm, covariance, metric, Berry connection, and Yukawa factors:

```sh
uv run --no-project python research/bfss-low-temperature-energy/work/check-algebra.py
uv run research/bfss-low-temperature-energy/work/check-correlated.py
```

Both pass. The new color fourth-moment error is below \(1.5\times10^{-14}\), covariance error below \(1.1\times10^{-15}\), and metric finite-difference discrepancy about \(2.1\times10^{-12}\). These checks concern finite algebra, not any BFSS thermodynamic limit.

### Vanishing vacuum bound

The correlated-state batch was committed as `618bb6c`. A subsequent construction in this same continuation resolves the previously missing vanishing vacuum upper bound. The new normalized singlet state uses transverse frequency \(\Omega_X=(D_X^2+a^2)^{1/2}\), where \(D_X\) is the Hermitian adjoint generator, and matching pure fermion covariance \(iJ\otimes a\Omega_X^{-1}-\Gamma^1\otimes D_X\Omega_X^{-1}\). Its distinguished matrix has an unchanged broad Gaussian marginal. The complete energy, including eigenvector derivatives and every quartic term, is exactly

\[
\frac{N^2-1}{4}(L^{-2}+m^2L^2)
+2(a^2+m^2)\mathbb E_L\operatorname{Tr}_{\rm ad}\Omega_X^{-1}
+\frac8N\mathbb E_L\left[\sum_i\left(\sum_j
\frac1{\sqrt{(\lambda_i-\lambda_j)^2+a^2}}\right)^2-\frac N{a^2}\right].
\]

[smooth-frequency-trial.md](smooth-frequency-trial.md) gives the exact state and algebra. [inverse-gap-bound.md](inverse-gap-bound.md) controls its Gaussian averages both at finite rank and by full-sequence semicircle limits. The finite-rank proof uses the Hermite Mehler formula, the positive GUE correlation determinant, and separate repeated-index contributions; it assumes no minimum eigenvalue spacing. The dangerous all-equal triple term cancels the exact subtraction in the energy.

The resulting theorem in [smooth-frequency-bound.md](smooth-frequency-bound.md) is

\[
0\le\sup_{N\ge2}\frac{\inf\sigma(H_{N,m}|_{\rm singlet})}{N^2}
\le96m^{2/5}\log(1/m)\longrightarrow0,
\qquad 0<m\le e^{-1}.
\]

There is also the sharper ordered estimate

\[
\limsup_{m\downarrow0}
\frac{\limsup_{N\to\infty}N^{-2}\inf\sigma(H_{N,m}|_{\rm singlet})}
{m\log(1/m)}\le\frac6\pi.
\]

The coefficient is a variational upper bound, not an actual asymptotic equality. The theorem proves no fixed-positive-mass ground-energy sequence limit. For the pressure it supplies only the lower estimate \(\liminf_{m\downarrow0}\inf_{N\ge2}p_{N,m}(\beta)\ge0\) at each fixed \(\beta>0\).

Two independent review records separate the exact algebra from the limits: [smooth-frequency-algebra-review.md](smooth-frequency-algebra-review.md) constructs a second global BCS representative and verifies its gauge covariance, form domain, metric, and Wick contractions; [smooth-frequency-review.md](smooth-frequency-review.md) checks the Gaussian normalization, finite-rank cancellation, parameter order, mass rates, and thermal scope. A parallel subreview checks the random-matrix estimate again.

The additional reproducible check is

```sh
uv run research/bfss-low-temperature-energy/work/check-smooth-frequency.py
```

It passed direct Clifford comparisons of the two vector constructions, covariance and Yukawa checks, a combined boson–fermion metric check, and complete color/Wick contractions for \(N=2,3,4\). The covariance discrepancy was below \(3.2\times10^{-15}\); the combined metric finite-difference discrepancy was below \(2.3\times10^{-11}\). The limiting theorem rests on the reviewed inequalities, not this finite computation.

### Remaining objective

The new pure state lowers the energy threshold to zero but supplies only one vector. The prior mixed states retain positive entropy density but still have a positive energy threshold. Constructing exponentially many controlled low-energy singlets, or bounding the full thermal ensemble by another route, remains necessary. Fixed-mass planar thermal uniqueness and every-temperature derivative control are also separate unresolved tasks.

The objective remains active. This continuation established a new rank-uniform vacuum mass-removal theorem and is substantive progress. Full-sequence planar thermal uniqueness, finite thermal regulator removal, and the exact low-temperature coefficient are still neither proved nor refuted.

## Continuation 3

Date: 2026-09-29. The starting worktree was clean at `8cf53db`. The entry was read in full again and the canonical status checked against the current files. The preceding turn established and committed the rank-uniform vanishing vacuum bound and is classified as progress.

### Fermion multiplicity

The first completed route extends the smooth-frequency state by a globally smooth gauge-equivariant Bogoliubov unitary on a low-occupation fermion-singlet subspace. A rank-restriction argument for invariant alternating tensors shows that this subspace has exponential dimension at every positive occupation density: \(\liminf_N N^{-2}\log\dim\mathcal F_{s,F\le\delta N^2}\ge7\delta/16\) for \(0<\delta\le4\).

The derivative estimate is substantive. Reality of the cutoff projector, the real decomposition \(\Lambda^2\operatorname{ad}=\operatorname{ad}\oplus W\), the single-species CAR/Jacobi identity, and the retained Pauli-depletion term yield

\[
\operatorname{Tr}\rho(\partial U_a)^*(\partial U_a)
\le\left(1+\frac{2\langle F\rangle}{N^2-4}\right)g_F.
\]

No Gaussian four-point factorization of the projected density is assumed. The isometry preserves all orthogonal labels; positivity then converts its mean-energy bound into an actual spectral count. The resulting explicit theorem is

\[
\liminf_{N\to\infty}N^{-2}\log
\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,uN^2]}(H_{N,m})
\ge\frac7{16384}\frac{u^{3/2}}{\log(1/u)},
\quad0<u\le e^{-2},\quad0<m<\frac{u}{512\log(1/u)}.
\]

[smooth-multiplicity.md](smooth-multiplicity.md) contains the proof, and [fermion-dressing-review.md](fermion-dressing-review.md) independently verifies its representation, CAR, unitary derivative, and counting steps. The same note proves that varying only the invariant scalar envelope has at most \(\exp[O_{m,u}(N)]\) states below \(uN^2\), explaining why the fermion extension was necessary.

The validation command

```sh
uv run research/bfss-low-temperature-energy/work/check-fermion-dressing.py
```

passes a direct spin-lift derivative calculation, exact CAR/Jacobi tests in \(SU(2)\) and \(SU(3)\), and actual small Fock-space singlet projectors. The largest displayed CAR residual is below \(1.1\times10^{-14}\), and the lift derivative discrepancy below \(3.3\times10^{-10}\). These finite checks corroborate the independently proved identities.

The original objective remains active. This result proves positive exponential multiplicity at arbitrarily small energy density, but not the required sharp entropy law, full-sequence thermal convergence, or finite thermal regulator removal. This first batch was committed as `2095937`.

### Separated block entropy

The second route constructs exact global singlets from separated spectral blocks of one distinguished matrix. The map divides the reduced wavefunction by the positive cross Vandermonde and induces it over the associated gauge bundle. It preserves inner products exactly. The cross Vandermonde is harmonic for the complete block-diagonal matrix Laplacian, including its relative-center metric, so there is no residual scalar Jacobian potential. The remaining gauge-orbit kinetic form includes both fermion charges and the eight transverse bosonic orbital derivatives.

[dilute-block.md](dilute-block.md) first places one Gaussian fermion-singlet block beside the smooth-frequency spectator. With active fraction \(f\), the limiting energy bound is \(27f^{7/3}/4\), and the entropy lower rate is \(7f^2/4\). This gives ordered lower envelopes of order \(u^{6/7}\) and \(\beta^{-6}\). The cutoff, geometry, uniform fermion estimate, and spectral transfer passed [dilute-block-review.md](dilute-block-review.md), [dilute-geometry-review.md](dilute-geometry-review.md), and [dilute-count-review.md](dilute-count-review.md).

The stronger [multi-block-entropy.md](multi-block-entropy.md) uses finitely many Gaussian blocks, each carrying its complete internal fermion-singlet space. All cross frequencies are constant within the block chart; the exact oscillator–Yukawa cancellation leaves an error suppressed by the separation. A conservative full fermion Casimir bound controls every superposition of internal labels. The transverse quartic contraction includes three-block paths, and the relative-center covariance retains its traceless projection. The entire trial-subspace compression has energy density at most \(\frac{27}{4}\sum_i f_i^{7/3}+\varepsilon\), while its entropy rate is at least \(\frac74\sum_i f_i^2\). The auxiliary scales are fixed before the inner rank limit; positive scalar masses are then taken sufficiently small at those fixed scales.

Equal fractions and integer-safe optimization prove

\[
s_-(u)\ge\frac7{4[1+(27/(4u))^{3/4}]},
\qquad
P_-(\beta)\ge\frac7{16[1+(36\beta/7)^3]}.
\]

Here both envelopes use \(\liminf_{m\downarrow0}\liminf_{N\to\infty}\) of the actual unshifted singlet spectral count or heat trace. In particular,

\[
\liminf_{u\downarrow0}\frac{s_-(u)}{u^{3/4}}
\ge\frac74\left(\frac4{27}\right)^{3/4},
\qquad
\liminf_{\beta\to\infty}\beta^3P_-(\beta)
\ge\frac{2401}{746496}.
\]

The same independent geometry and main review records verify the complete multi-block extension. The root also read the proof and ran

```sh
uv run research/bfss-low-temperature-energy/work/check-block-entropy.py
```

The check passed actual normalized Hermitian commutator contractions for block ranks \((2,2,2)\) and \((1,2,3)\), with unequal internal frequencies and cross gaps. It separates same-interface and three-block contributions, checks the relative-center covariance, and verifies the integer rounding algebra. The largest displayed eight-direction quartic discrepancy was below \(6\times10^{-14}\); the center-covariance discrepancy was below \(4.2\times10^{-17}\). The finite calculation verifies coefficients and supplements the independent analytic proof.

These are lower bounds only. Hölder's inequality shows that changing the Gaussian block fractions alone cannot improve the exponent relating this certified entropy rate to this energy bound; it is not a BFSS entropy upper bound. The required full-sequence limits, finite thermal mass removal, target \(u^{9/14}\) entropy, and exact energy coefficient remain open.

This block batch was committed as `a79a54c`.

### Thermal upper-bound audit

[thermal-infrared-bound.md](thermal-infrared-bound.md) records a separate investigation of the mass-removal upper-bound gap. Its complete proof passed [thermal-infrared-review.md](thermal-infrared-review.md). The root also read both records and repaired two malformed LaTeX control characters identified by the reviewer.

The full-space static Golden–Thompson functional \(\mathcal G_{N,m}\), which bounds the actual singlet heat trace from above, itself obeys

\[
\mathcal G_{N,m}(\beta)\ge
\frac12(2\beta)^{-9(N^2-1)/2}m^{18(N^2-1)}
\exp\!\left[\frac{32\beta(N^2-1)}{3m^2}-492008\beta N^2\right].
\]

Thus its normalized logarithm diverges after taking rank first and then removing mass. The proof thickens an explicit commuting center by a set with rank-uniform Gaussian probability; its volume exactly cancels the free-kernel \(N^{9(N^2-1)/2}\) factor. Retaining the entire quartic potential in this particular static bound does not repair it. This is a lower bound on an auxiliary upper-bound functional, not a lower bound on the actual partition function.

The exact frozen transverse quantum trace cancels the static negative linear fermion energy at large root gaps. At zero mass its root factor is \(\coth(\beta|\Delta|/2)^{16}\), and the one-matrix Weyl factor leaves a nonintegrable \(|\Delta|^{-14}\) collision singularity. This auxiliary trace omits indefinite Yukawa terms and is not itself a BFSS trace bound. It identifies the missing quantum and block-collision control.

In contrast, the scalar-envelope isometry gives the genuine BFSS inequality

\[
Z_{N,m}(\beta)\ge
e^{-\beta(N^2-1)(6+m^2+m/2)}
\prod_{j=2}^N(1-e^{-\beta mj})^{-1}.
\]

It proves a fixed-rank infrared divergence exponent at least \(N-1\), whose normalized coefficient vanishes in the prescribed rank-first order. This distinguishes an actual infrared trace divergence from the extensive artifact in the static upper-bound functional.

The audit also proves a conditional route to mass-uniform thermal energy: a relative spectral-count doubling bound \(\mathcal N(2u)\le e^{DN^2}\mathcal N(u)\), uniform in rank and mass, would imply \(E_{N,m}(t)\le g_N(m)+2Dt\). The physical ground energy is restored in this conclusion. The doubling premise is unproved. A further comparison retaining the bosonic quartic potential would halve the current logarithmic mass coefficient if a zero-dimensional bosonic integral had a bounded normalized logarithm uniformly in rank. The primary fixed-rank convergence theorem supplies no such uniform prefactor. This conditional improvement therefore does not replace the established thermal bound.

The infrared audit batch was committed as `f2385a1`.

### Bosonic quantum trace

At the final team-status check, a late child result supplied an alternative to the unresolved pure quartic prefactor. The root reopened this branch, requested a full durable proof, and commissioned a separate complete review. [bosonic-heat-bound.md](bosonic-heat-bound.md) establishes

\[
\operatorname{Tr}e^{-sH_b}\le e^{CN^2}s^{-\kappa_N},
\qquad
\kappa_N=\frac{27}{4}(N^2+N-2),
\qquad N\ge2,\ s>0,
\]

with a numerical constant independent of both parameters. The root independently derived the form comparison, pair normalization, cycle estimate, scaling, and thermal consequence. The complete independent audit is [bosonic-heat-review.md](bosonic-heat-review.md).

For each distinguished matrix, its eight transverse oscillator Hamiltonians bound the sum of its eigenvalue gaps. Summing these inequalities and using tracelessness gives \(H_b\ge T/2+V/2+(N/4)\sum_I\operatorname{Tr}|X_I|\). In a two-matrix integral with this linear confinement, diagonalizing the first matrix and integrating the off-diagonal part of the second produces an inverse Vandermonde that cancels the Weyl measure exactly. The orthonormal trace-zero measures and factorial Weyl constant yield the needed \(N^{-(N^2-1)}\) prefactor. A nine-cycle and the Hilbert–Schmidt kernel inequality extend the pair bound to nine matrices. Golden–Thompson then cancels all remaining powers of rank.

This proves an unconditional bosonic trace estimate without establishing \(\sup_NN^{-2}\log A_N<\infty\) for the pure quartic integral. Its finite-rank heat exponent is larger than the pure quartic scaling exponent by \(27(N-1)/4\), so the two assertions must not be identified.

The usual singlet positivity interpolation transfers the result to BFSS. Writing \(\alpha_N=\kappa_N/N^2\), the pressure bound is

\[
p_{N,m}(\beta)\le C_0-\frac{\alpha_N}{2}\log\beta
+\alpha_N\log(1/m),
\qquad 0<m\le\frac83\sqrt\beta.
\]

A moving backward secant with \(\theta=1/\ell\), \(\ell=\log(1/m)\), yields the stronger explicit thermal estimate

\[
E_{N,m}(t)\le\alpha_Nt
\left[\ell+\frac12\log\ell\right]+O_t(1),
\qquad
\sup_{N\ge2}\alpha_N=\frac{243}{32},
\qquad
\lim_{N\to\infty}\alpha_N=\frac{27}{4}.
\]

The remainder and the sufficiently small mass interval are uniform in rank. The \(\log\ell\) term is not absorbed into a bounded remainder. This improves the previous \(27t\log(1/m)\) estimate but still does not establish finite thermal regulator removal. The proof uses eigenvalue comparison and convexity of pressure, with no operator-monotonicity or derivative-of-an-upper-bound inference.

### Continuation outcome

This continuation made substantive progress: actual exponential low-energy singlet multiplicity, stronger multi-block entropy and pressure lower envelopes, a rigorous separation of failed static upper bounds from actual infrared trace growth, and an improved unconditional thermal upper bound. All significant new constructions were independently reviewed; finite Fock and matrix-contraction checks passed. Local Markdown links, math delimiters, control characters, and whitespace were checked before committing each batch.

The research objective remains active. The next decisive estimates concern a full quantum upper comparison through eigenvalue collisions, relative counting or thermal response sufficient for finite regulator removal, and a global rank comparison establishing a unique planar limit. No required full-sequence thermal limit or exact \(14/5\) coefficient has yet been proved or refuted.

## Continuation 4

The continuation started from clean commit `7d40c37`. The root reread the complete entry and retained the original full-sequence thermal objective. The preceding continuation is classified as **progress**: its new spectral multiplicity and bosonic trace estimates are proved results, while the requested limit and coefficient remain unresolved. Parallel work addressed a finite quantum approximation of planar pressure, a cluster upper comparison, relative heat control, and the remaining quartic expectation of the full Yukawa tilt.

### Finite pressure approximation

[planar-variational-route.md](planar-variational-route.md) proves

\[
0\le p_{N,m}(\beta)-p_{N,m}^{(K)}(\beta)
\le C_{m,I}\frac{1+\log K}{K}
\]

at fixed positive mass, uniformly in rank and compact positive inverse-temperature intervals. The compression is onto the actual singlet space with total bosonic oscillator occupation at most \(KN^2\), keeping all compatible fermions. The Gibbs state's first occupation moment is \(O(N^2)\). The Hamiltonian has occupation bandwidth four, and its compressed quartic norm is \(O((L+N^2)^2/N)\). Smooth localization at \(L=KN^2\) therefore has a bounded error supported on the cutoff shell. A two-branch entropy estimate controls the discarded tail by \(O(N^2\log K/K)\).

The proof retains the factor multiplying the compressed pressure because pressure can be negative, and uses a Gaussian singlet to bound that possible loss. The root checked all rank factors, the shell expectation, branch normalization, entropy comparison, and min–max orientation. Independent audits, including a separate entropy audit, passed; [galerkin-review.md](galerkin-review.md) records the full review.

The rank limsup and liminf of the full pressure are exactly the limits of the corresponding cutoff envelopes. A unique rank limit at each cutoff, or a vanishing envelope gap as the cutoff increases, is sufficient for full pressure convergence. Neither rank condition is proved. Constants are not uniform in mass, and every-temperature energy convergence still requires differentiability or a separate argument. Direct checks of primary matrix-model and free-probability theorems found missing convexity, coupling, sign, or uniqueness hypotheses rather than an applicable BFSS planar-limit theorem.

### Euclidean character certificate

[euclidean-sign.md](euclidean-sign.md) gives the exact holonomy/Brownian representation and an explicit \(N=5\) nonreal fermion factor. The rotating-frame sign is derived from the prescribed Yukawa Hamiltonian and exterior gauge action; the Clifford character branch is fixed at the identity. Independent adjoint and fundamental integer calculations both give \(\mathcal O_{10}=-2000\), hence imaginary logarithmic coefficient \(-775/2268\) at order ten. An explicit Cauchy remainder proves a nonreal weight at \(\varepsilon=10^{-12}\). This is a finite-rank failure of pointwise positivity, with no inference about a planar phase penalty or impossibility of another positive representation.

The root reproduced both exact integer certificates and the rational remainder comparison with:

```sh
uv run research/bfss-low-temperature-energy/work/check-euclidean-sign.py
```

The first run exposed a missing NumPy script dependency declaration; after adding the PEP 723 metadata, the command passed and reported remainder/leading term below \(3.36\times10^{-7}\). No floating-point phase evaluation is used. The durable script and source note preserve both independent certificates.

The finite-pressure and Euclidean-certificate batch was committed as `f0ee743`.

### Cluster upper comparison

[cluster-trace-upper.md](cluster-trace-upper.md) and its independent [IMS](cluster-ims-review.md) and [Yukawa](cluster-yukawa-review.md) reviews establish arbitrary-state ingredients for a full thermal upper estimate. The gap partition has \(2^{N-1}\) labels, exact squared-gradient sum \(2R^{-2}\sum_j\theta'(g_j/R)^2\), and total kinetic error at most \(C_\theta^2/R^2\). A direct isometry into the sum of local Dirichlet domains proves the trace upper reduction. Repeated eigenvalues, form domains, and min–max orientation were checked; no operator monotonicity of the exponential is used. Both localization and label entropy cost vanish in normalized rank-first pressure.

For cross gaps at least \(r\), completing annihilation squares controls the cross-coordinate Yukawa term. The transverse block-diagonal Yukawa on cross fermions is pure pairing relative to the balanced vacuum; its Takagi singular values are controlled by the adjoint Casimir. These two estimates spend separate bosonic and fermionic excitation energies and give

\[
H_{\rm fast}+F_Z+F_{A,c}
\ge(1-\varepsilon)H_{\rm fast}
-\frac{320(N^2-1)}{3\varepsilon r^2}
-\frac{4N}{\varepsilon r}\|A_\perp\|^2.
\]

For \(r\ge16/(\varepsilon m^2)\), half the transverse block-diagonal mass absorbs the quadratic error. The actual localized Hamiltonian comparison retains the full transverse quartic and a nonnegative fast operator. A frozen ordinary trace bound follows, but an operator-valued partial-trace comparison is not asserted.

A commuting \(3\times3\) projector pair has noncommuting \(2\times2\) block compressions, with squared commutator \(1/18\). Scaling this example rules out recovering the internal quartic by spending a fixed fraction of the fast quadratic confinement. Reserving a tunable amount does prove the weaker internal potential \(Nh_q(C)/2\), where \(h_q(C)=C^2\) for \(C\le q/2\) and \(qC-q^2/4\) otherwise, at energy-density cost at most \(4q/r\). The global commutator norm and weakened rank scaling still prevent a BFSS block trace comparison. The root checked the constants, pure-pairing algebra, quartic witness, and scalar minimization; the complete independent audit passed.

### Relative heat obstruction

[relative-heat-control.md](relative-heat-control.md) separates two rigorous limitations. A homogeneous scalar quartic plus a linear two-component potential can be nonnegative with a discrete zero-energy sector and a distinct positive-threshold flat channel. Its exact Gaussian channel compression is \(-\partial_x^2+7/(8x^2)\). After positive quadratic regularization, the ground-shifted counting ratio diverges as mass vanishes; no heat-ratio constant can be uniform in both mass and inverse temperature. The example satisfies the complete weighted positivity family and can be made pointwise traceless with paired signs. It lacks BFSS's gauge and Clifford structure, and proves neither failure of BFSS doubling nor fixed-temperature energy divergence.

For actual BFSS, the smooth-frequency singlets with \(a=L^{-1/2}\), \(m=L^{-2}\) instead prove at every fixed rank

\[
\langle H_{N,m}\rangle=O_N(L^{-1/2})\to0,
\qquad
L^{-1}(\langle T\rangle,\langle V\rangle,\langle F\rangle)
\to(2c_N,2c_N,-4c_N),\quad c_N>0.
\]

The fixed-rank inverse-gap estimates follow by canceling a squared Vandermonde factor; their constants are not used as rank-uniform thermal bounds. A scalar dilation has energy divided by \(L\) tending to \(2c_N(e^s-e^{-2s})^2>0\) for every \(s\ne0\). Hence a mass-uniform dilation comparison fails even after a ground shift, and \(T+V\) is unbounded on normalized unregulated singlets of arbitrarily small positive energy. These are actual form-domain states, with no conclusion about their thermal weights. The root and independent reviewers checked all component constants, domains, inverse-gap integrability, and comparison implications. The cited commutator framework was also checked: its heat-ratio conclusion has the opposite direction from the desired upper bound.

The cluster and relative-heat batch was committed as `5460ef3`.

### Quartic insertion

[quartic-tilt-bound.md](quartic-tilt-bound.md), with [independent review](quartic-tilt-review.md), proves a bounded-interleaving insertion estimate for the full fermion space. Fundamental and antifundamental tensor-product Casimirs give

\[
\left\|\sum_at^a\otimes B_{Ia}\right\|,
\quad\left\|\sum_a(t^a)^{\mathsf T}\otimes B_{Ia}\right\|
\le10(N-1).
\]

The second estimate uses the actual antifundamental representation, not a general partial-transpose norm assertion. Keeping the color contraction before applying norms, and using an exact partial-trace identity for operator-valued matrix entries, yields

\[
\left\|\sum_c C_c(M)^*C_c(M)\right\|
\le4N[10(N-1)]^4\|M\|^2,
\qquad C_c(M)=\sum_{a,b}f^{abc}B_{Ia}MB_{Jb}.
\]

The root's Wick calculation gives \(\Delta V_B=16N^2r^2\), \(\Delta^2V_B=288N^2d\), and

\[
\langle V_B\rangle_{\rho_\tau}
=\frac{9d}{\omega^2}+\frac{2\tau}{\omega^2}L_N'(\tau)
+\langle:V_B:\rangle_{\rho_\tau}.
\]

The displayed correction outside the Wick remainder is already \(O(d\tau^2)\). Four Gaussian integrations by parts leave an \(O(\tau^4/N^3)\) prefactor; the new \(O(N^5)\) insertion has the compatible planar scale. It does not control the interleaved Duhamel exponentials relative to the singlet-projected denominator. Replacing those exponentials by operator norms still loses an extensive exponential factor. Thus no full normalized quartic-energy estimate is claimed.

Two independent analytic obstructions were checked. A positive quartic source diverges for every positive source value because the projected tilt weight is pointwise at least its unperturbed singlet dimension. Also, Gaussian operator bounds with vanishing initial compression permit the scalar normalization \((1+e^{dz^2/2})/2\), whose nearest complex zero is at distance \(\sqrt{2\pi/d}\); a four-complex-mode pure Gaussian fermion vacuum realizes the same example. This scalar normalization statement is not a failure of invertibility of the compressed Gram matrix. Neither example is a BFSS quartic counterexample; additional color/Clifford structure is needed for the proposed relative estimate.

### Continuation outcome

This continuation is **progress**. It proves rank-uniform pressure approximation by exact finite singlet compressions, arbitrary-state cluster Yukawa estimates, actual BFSS noncoercivity and dilation obstructions, an exact finite-rank Euclidean sign certificate, and a color insertion bound with the required pre-normalization rank scaling. Independent reviews passed, the exact integer certificate ran successfully, and local links, paired math delimiters, control characters, and whitespace were checked.

The objective remains active. The principal missing comparisons are now stated more concretely: rank uniqueness inside finite occupation windows; full interacting local trace control or a BFSS relative-counting estimate; and normalized projected Duhamel control for the quartic tilt. No requested full-sequence energy limit, finite ordered thermal mass removal, target \(14/5\) asymptotic, or rigorous disproof of the complete proposition has been obtained.

## Continuation 5

The continuation started from clean commit `aea6edf`. The root read the complete entry and supplied problem again, inspected the current status, and classified the preceding turn as **progress**. The original ordered thermal-limit objective remains unchanged. Parallel investigations pursued normalized quartic control, actual local cluster traces, finite-window rank comparison, and relative heat estimates.

### Normalized quartic completion

The central new result resolves the full Yukawa-tilt quartic gap recorded in the earlier continuation. [quartic-transport-bound.md](quartic-transport-bound.md) proves normalized spectral tails for any positive initial fermion density, including the entire fermion-singlet projection. Its key relative estimate compares two quadratic Clifford exponentials using the bounded one-particle norm of one endpoint. It therefore avoids an exponential in the many-body norm, which scales with \(N^2\).

On the set \(\max_I\|X_I\|\le8/\sqrt\omega\), the logarithmic weight has a trace-norm Lipschitz comparison that remains an upper bound even for an unrestricted second endpoint. Its infimum extension globally majorizes the actual weight and equals it on that set. The extension's matrix gradients have operator norm at most \(NL\). A stationary Langevin coupling with the Gaussian ensemble gives the exact displacement bound \(L/(2\omega)\). On \(|\tau|\le\sqrt\omega/144\), Gaussian net tails show that the extension measure assigns more than half its mass to the equality set. Thus the actual normalized measure is bounded by twice the extension measure. Adjoining free scalar centers before forming the extension preserves the original observables and avoids a tracefree-gradient normalization issue.

This establishes \(\langle V_B\rangle=O(N^2)\) for the normalized full tilt. The stronger [normalized-quartic-control.md](normalized-quartic-control.md) proves

\[
\left|\langle V_B\rangle-\frac{9d}{\omega^2}\right|
\le\frac{2\cdot10^{11}}{\omega^3}d\tau^2,
\qquad d=N^2-1,\quad |\tau|\le\frac{\sqrt\omega}{144},
\]

for every initial fermion-singlet density. The singlet Ward identity replaces a first derivative insertion by two commutator insertions with prefactor \(\tau^2/(2N)\). Fundamental and antifundamental color estimates bound their rows by \(60(N-1)|v|\). Conjugation on homogeneous quadratic Clifford operators has amplified norm at most \(4\|S\|^2\): an orthogonal dilation proves the real-contraction case, and Fourier polarization supplies the complex case. Moving the two insertions to the normalized midpoint density therefore keeps the correct denominator and gives a logarithmic-score bound of order \(N\tau^2r\) times a fixed exponential of the matrix norm.

The exact Gaussian Poisson solution \(Q=V_B/4+(N/\omega)r^2\), with \(-\mathcal LQ=V_B-9d/\omega^2\), reduces the quartic increment to the expectation of \(\nabla Q\cdot\nabla\log w\). The normalized spectral tails control that expectation with the required rank scaling. A separate determinant Hessian calculation gives the sharper constant \(2\cdot10^8\) for the specified pure Gaussian vacuum. Combined with its previously proved linear Yukawa gain, this establishes a strict total-energy improvement at a fixed positive tilt, uniformly in rank. The mixed family now has complete energy and entropy estimates, but a mixed-state finite-tilt gain is not inferred from the quartic bound alone.

The root independently derived and checked the relative Clifford comparison, extension orientation, stationary coupling, tail constants, Ward signs, color row, completely bounded quadratic conjugation, Gaussian Poisson identity, and explicit moment bound. [quartic-transport-review.md](quartic-transport-review.md) records separate independent audits of the transport, pure increment, and general singlet increment. No complex zero-free disk, global Hessian bound, phase replacement, or unnormalized numerator division is used. The earlier analytic counterexamples remain valid, and the affected route notes were updated to distinguish those failed shortcuts from the completed real-parameter estimate.

The normalized quartic batch was committed as `20b7462`.

### Actual local cluster trace

[cluster-local-trace.md](cluster-local-trace.md) proves a heat-trace upper bound for the actual Dirichlet restriction of the full singlet Hamiltonian. Every internal traceless block matrix in all nine directions has operator norm below a fixed \(M\), and every ordered cross gap of the first matrix exceeds \(r\ge16/(\varepsilon m^2)\). The \(9(K-1)\) relative-center coordinates and every cross-boson and cross-fermion excitation remain unrestricted. The bound is

\[
Z^D_{\Omega}(\beta)
\le e^{B_{\beta,M,r,\varepsilon}N^2}
\left[2\sinh\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)},
\]

with an explicit partition-independent constant. At fixed \(M,\beta,\varepsilon\), this constant stays bounded when \(r=16/(\varepsilon m^2)\) and \(m\downarrow0\). Since \(K\le N\), the relative-center factor contributes no pressure density in the first, rank limit. The theorem does not control a complete cover of configuration space.

The partial-Vandermonde isometry and the arbitrary-state Yukawa estimate preserve positive fast oscillators. Bounded internal amplitudes control the internal Yukawa potential. An infinite-fiber trace inequality, proved through finite fast Galerkin approximations and heat-kernel products, bounds the variable fast trace by its pointwise supremum. Dirichlet ball volumes cancel the apparent \(N^2\log N\) factor from the slow kinetic mass. The root read and checked the complete argument and [compact trace review](cluster-compact-trace-review.md), including the infinite-dimensional passage and all mass-dependent separation requirements. In the far-separated local regions, partitions with \(\max_i n_i/N\to0\) have pressure density tending to minus infinity at fixed mass, because the relative-center regulator dominates their entropy. This does not classify fragmentation in the full Gibbs ensemble.

The [amplitude review](cluster-amplitude-review.md) proves two further operator estimates. Differentiating the spectral projectors gives \(|\nabla a|^2\le1+4\sum_{I>1}\|Z_I\|_{\rm HS}^2/r^2\) for the maximum internal amplitude \(a\). Its IMS cost is absorbable into a reserved fast fraction, with scalar remainder \(O((NM^2)^{-1}+M^{-2}r^{-3})\). On bounded internal amplitude, the signed cross curvature has zero first oscillator trace and square trace at most \(448N^2M^4\). Concavity of the matrix square root then restores the original internal quartic coefficient with error \(O(N^2M^4/r^3)\), provided \(28M^2<\sigma r^2\).

The root executed `uv run research/bfss-low-temperature-energy/work/check-cluster-amplitude.py`. All three tested partitions passed the exact curvature-trace comparison, with maximum relative residual below \(5.3\cdot10^{-16}\). The noncommuting frequency/curvature square-root bounds passed at masses zero and \(0.7\). All 315 projector derivatives agreed with centered differences within \(1.2\cdot10^{-10}\), including large relative centers; the amplitude-gradient bound also passed. These checks supplement the analytic proofs and independent reviews.

The unresolved local branch has large internal amplitude. The spectral-gap partition alone does not remove it, and restoring internal coefficients does not turn the residual gauge representations into independent block singlets. The new estimates therefore provide an actual local trace theorem, not a global thermal mass-removal theorem.

The local cluster batch was committed as `a794772`.

### Reference entropy and rank comparison

[cutoff-rank-comparison.md](cutoff-rank-comparison.md) proves full-sequence limits for the exact positive oscillator reference trace at every fixed fugacity \(0\le q<1\). Its circle-energy variational formula retains both negative logarithmic singularities, at equal and antipodal eigenangles. Continuous truncations give the upper bound; Jensen's inequality and Poisson smoothing give the lower bound and justify passage to arbitrary finite-energy measures. At \(q=0\), the exact fermion-singlet entropy has the limit

\[
s_F=\lim_NN^{-2}\log M_N,
\qquad \frac74\le s_F\le8\log2-1.
\]

The upper bound improves the unrestricted entropy by one unit: the normalized fermion character is at most \(e^{-2(N^2-|\operatorname{Tr}U|^2)}\), and Haar trace moments imply a singlet projection factor at most \(eN^2e^{-N^2}\). Every reference occupation window \(L_N=o(N^2)\) has the same limiting entropy \(s_F\).

For the actual Hamiltonian, exact normal ordering and a dimension-independent Fock tensor estimate prove

\[
\|P_LH_{N,m}P_L-dc_mP_L\|
\le C_mN(L+4)^2,
\qquad c_m=(45+9m^2)/4.
\]

Consequently windows \(L_N=o(\sqrt N)\) have the actual pressure limit \(s_F-\beta c_m\), locally uniformly in positive inverse temperature. A frequency-two Gaussian subspace with all \(M_N\) fermion singlets gives a strict gap below the full pressure of at least \(\beta(9/2+9m^2/8)\). This gap is not claimed for every subquadratic window. In particular, the reference entropy limit does not solve the extensive interacting cutoff problem.

Two exact invariant-state calculations test rank comparisons at occupation of order \(N^2\). Radial trace states have exponentially large corrections to their fixed-degree planar Gram norm. A translation-invariant matching polynomial gives an exponentially costly minimum over every lift from rank \(n\) to rank \(N\), even in the physical Gaussian normalization; a radial direction at the same degree proves exponential conditioning of the surjective restriction map. A degree-dependent scalar normalization cannot remove that condition number. These are obstructions to uniform Hilbert-space comparisons, without a claim that the exceptional directions carry appreciable Gibbs weight.

The root read the full source and [independent review](cutoff-rank-review.md), checked normalization and the reference endpoints, and restricted the concluding occupation requirement explicitly to the existing uniform Galerkin route. Separate independent audits covered the reference variational limit and Schur/restriction norms. No fixed-\(K\) interacting rank limit, pressure differentiability theorem, or thermal mass-removal estimate follows from these reference and small-window results.

The reference and cutoff-rank batch was committed as `1c47933`.

### Infrared threshold and dressed comparison

[zero-threshold-count.md](zero-threshold-count.md) proves that, for each fixed rank and every physical threshold \(u>0\),

\[
\liminf_{m\downarrow0}m^{N-1}
\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m})
\ge\frac{u^{N-1}}{(N-1)!N!},
\qquad
\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)
\ge\frac1{N!\beta^{N-1}}.
\]

The exact scalar-envelope compression reduces the construction to an invariant one-matrix problem. Multiplication by the harmonic Vandermonde gives the flat chamber kinetic form on interior support. After \(z=m\lambda\), the additional potential tends uniformly on compact regular chamber subsets to \(2a(N-1)\), with fixed positive trial frequency \(a\). Finite interior Dirichlet boxes give true BFSS trial subspaces before any limit. Their lattice counts, followed by compact exhaustion, produce the oscillator phase volume divided by \(N!\). Taking \(a\downarrow0\) only after the mass liminf yields the unshifted threshold theorem; Fatou's lemma gives the heat bound.

The infrared multiplicity thus occurs below every positive physical energy, removing the fixed suppression from the earlier heat coefficient. It excludes the bounded low-energy denominator mechanism of the separate homogeneous counterexample. It does not exclude other channels with greater infrared multiplicity, identify the leading pole, prove a relative upper count, or provide rank-uniform constants. The root checked the full proof; independent analytic and geometric/domain audits passed.

[dressed-heat-comparison.md](dressed-heat-comparison.md) tests a concrete repair of the failed scalar-dilation route. The global gauge-equivariant unitary \(W_a\), consisting of the conditional transverse squeeze and fermion rotation, generates the smooth-frequency trial family. Conjugating a dilation of \(X_1\) by \(W_a\) preserves that family's conditional structure. Nevertheless, for every fixed nontrivial dilation and arbitrary positive \(a=a(m)\), a mass-uniform upper form comparison still fails already at rank two.

The witness is a compactly supported singlet tube along large \(X_2\), with \(X_1\) remaining in a fixed longitudinal annulus. Its incoming energy is bounded at \(m_R=R^{-2}\). The transformed fast Gaussian has one scale \(kq\) and seven scales \(q\), where \(k=e^s\), while the leading negative \(X_2\) Yukawa expectation is unchanged. The oscillator mismatch is uniformly at least \(k+k^{-1}-2>0\), so the transformed energy grows at least linearly in \(R\), uniformly over all smoothing frequencies. This excludes the forward, reverse, and ground-shifted comparisons for that specified conditional unitary.

The exact coordinate calculation tracks the induced rotation of the long \(X_2\) direction, the tube Jacobian, and the physical fast derivative. Uniform weighted Sobolev convergence, including the fermion factor, controls the leading energy rather than relying on pointwise convergence. The root read the complete proof and reviewed its scope. Independent coordinate and analytic audits passed after correcting an initial auxiliary-oscillator energy identification; the final proof uses the correct auxiliary upper comparison. Other valley-dependent unitaries and direct relative heat or spectral estimates remain open.

The infrared and dressed-comparison batch was committed as `14f4d74`. The integration audit also corrected two stale descriptions of the local cluster gap: mass-dependent global bounds already exist, and the remaining cluster task is the large-amplitude complement and full coverage, not the now-proved bounded-amplitude local trace.

### Explicit entropy improvement

Combining the newly proved reference entropy limit with the exact-label multi-block isometry gives a further improvement. The product of internal multiplicities has exact entropy rate \(s_F\sum_i f_i^2\), so the former coefficient \(7/4\) can be replaced by \(s_F\) without any change to the uniform energy estimate or limit order. The [new corollary](multi-block-entropy.md#exact-fermion-entropy-corollary) proves

\[
s_-(u)\ge\frac{s_F}{1+(27/(4u))^{3/4}},
\qquad
P_-(\beta)\ge\frac{s_F}{4[1+(9\beta/s_F)^3]}.
\]

The root then tested the explicit positive circle densities \(\rho_p=|1+e^{i\theta}|^{2p}/\binom{2p}{p}\). Their Fourier coefficients are finite binomial ratios. The zero-fugacity kernel has cosine coefficients \(7/k\) for odd modes and \(-9/k\) for even modes, so each density has an exact rational variational energy. The degree-two witness already gives \(215/72\). A short `uv run python` exact-`Fraction` calculation over integer degrees one through forty selected degree nine as a useful witness; no optimization theorem is inferred from that finite search. Its independently recomputed value is

\[
s_F\ge C_9=\frac{13149642707}{3273098400}
=4.017490799237811\ldots,
\]

which strictly improves \(7/4\). The binomial identity and finite Fourier pairing give the analytic proof in [cutoff-rank-comparison.md](cutoff-rank-comparison.md#explicit-entropy-witness). An independent check verified normalization, finite energy despite the density's zero, the exact rational sum, and both integer optimizations in the multi-block consequence. Replacing \(s_F\) by \(C_9\) makes the improved lower bounds completely explicit. The entropy and pressure exponents remain \(3/4\) and \(-3\); no target asymptotic is established.

### Continuation outcome

This continuation is **progress**. It closes the normalized full-tilt quartic-energy gap, proves an actual local Dirichlet trace bound and complementary amplitude estimates, establishes the reference entropy limit and an actual small-window pressure gap, and proves fixed-rank infrared counts at every positive threshold together with a specific dressed-comparison obstruction. Analytic claims underwent independent review; the finite-matrix cluster verification passed. The canonical status distinguishes each theorem from the still-uncontrolled thermal problem.

Final validation covered all 64 Markdown files, 484 local file links, 82 heading links, paired math delimiters, control characters, and whitespace. It found one outdated anchor in the quartic cross-reference, which was corrected to the final section title. The explicit \(C_9\) coefficient was also checked again exactly, and its consequences were propagated to the multi-block and mixed-state entropy summaries.

The goal remains active. Neither full-sequence thermal energy convergence, finite ordered thermal mass removal, the required \(14/5\) coefficient, nor a rigorous disproof of the complete proposition has been obtained. The main remaining estimates concern the interacting extensive cutoff's rank comparison, the large-internal-amplitude complement or a direct relative-count bound, and sufficiently precise low-energy entropy.

## Continuation 6

The continuation started from clean commit `fd111d1`. The root read the entry, complete supplied problem, repository guide, and current completion audit in full. The preceding turn is classified as **progress**: five committed batches established the normalized quartic estimate, local trace theorem, reference entropy and cutoff results, fixed-rank threshold counts, and the improved explicit entropy coefficient. The ordered full thermal-limit objective remains unchanged.

Parallel work targets a complete trace localization, an interacting rank comparison for actual Gibbs states, a complete fixed-rank infrared calculation, and finite mixed-state Yukawa gain. The root developed a complementary momentum-unitary family while retaining the existing exponential family as a separate route.

### Entropy-preserving energy improvement

[unitary-momentum-trial.md](unitary-momentum-trial.md) applies \(U_\tau(P)=e^{i\tau F(P)/(N\omega)}\) to the oscillator Gaussian and the complete fermion-singlet mixture. The gauge-equivariant map is an exact isometry, so the mixed-state spectrum remains \(1/M_N\) and its entropy remains \(\log M_N\). Momentum multiplication also leaves the kinetic energy unchanged. All vectors are Schwartz and belong to the prescribed singlet form domain.

The exact single-real-flavor color Casimir is \(Nd/4\). Flavor \(SO(16)\) invariance of the full singlet projector and the vanishing total gauge charge then give the cross-flavor contraction \(-Nd/60\), and hence \(\sum_{I,a}\operatorname{Tr}(\rho_*B_{Ia}^2)=192Nd/5\). For the unitary family the physical Yukawa expectation has an exact negative anticommutator formula. On quadratic Clifford operators, commutation by \(F(P)\) has amplified norm at most \(2\|h(P)\|\), proved by polarizing the real skew Majorana generator. Gaussian symmetry removes the quadratic-in-parameter Yukawa correction, yielding

\[
\left|\langle F\rangle+\frac{192d\tau}{5\omega}\right|
\le\frac{14878080d|\tau|^3}{\omega^2}.
\]

The regulator increment is nonnegative and at most \(120m^2d\tau^2/\omega^2\). The separate [unitary quartic proof](unitary-quartic-control.md) expands each color commutator into Gaussian, first-derivative, and second-derivative terms. The first cross term has exactly zero real part because \(U^*\partial U\) is anti-Hermitian. Fundamental and bilinear color estimates control the unitary Duhamel words and prove

\[
|\Delta V_B|
\le(28800+3600\sqrt2)\frac{d\tau^2}{\omega^3}
+1440000\frac{d\tau^4}{\omega^4}
\]

for every real parameter and every initial fermion density. No normalization denominator or extensive exponential factor occurs.

At the fixed values \(\omega=2\), \(\tau=10^{-3}\), and \(0\le m\le1\), the total energy is at most \(d(27/4+9m^2/8-1/100)\). The conservative rational correction, using \(\sqrt2<3/2\), is \(-1117539d/10^8<-d/100\). Gibbs variation gives a strict improvement of the Gaussian pressure lower bound with unchanged entropy; positivity and the exact density operator norm give the actual count \(\operatorname{rank}\mathbf1_{[0,du]}(H)\ge(1-b_m/u)M_N\) for \(u>b_m=27/4+9m^2/8-1/100\).

The root checked the complete quartic derivation, signs, domains, and constants. [unitary-momentum-review.md](unitary-momentum-review.md) independently rederives both complete sources, including the Clifford coefficient, commutator norm, anticommutator integration, all rank factors, and rational energy improvement. Two display typos were corrected. This is an average-energy result with a positive threshold; it does not establish a vanishing-energy entropy scale or any full thermal limit.

The momentum-unitary batch was committed as `a18a4e9`.

### Single-matrix mixed gain

[mixed-yukawa-gain.md](mixed-yukawa-gain.md) independently establishes the exact full-mixture susceptibility \(L_N''(0)=96d/(5\omega)\), and proves a finite-parameter lower bound for the single-matrix specialization:

\[
L_{1,N}(\tau)\ge d\tau^2/\omega,
\qquad L_{1,N}'(\tau)\ge d\tau/\omega,
\qquad 0<\tau\le\sqrt\omega/2.
\]

The two gamma-eigenspace fermion sectors decompose into paired color representations. Their invariant-pair overlap is the normalized character \(\chi_\lambda(e^{-2\tau X})/\dim V_\lambda\), and the exact mean Casimir is \(16Nd/15\). The orbital character formula and \(\sinh z/z\le e^{z^2/6}\) reduce the Gaussian character average to an explicit positive lower bound. Jensen over the actual representation probabilities and a convex secant, rather than differentiation of an inequality, give the displayed gain.

At \(\omega=2,\tau=1/64,0\le m\le1\), the full physical energy of this single-matrix-tilted state is at most \(d(27/4+9m^2/8-1/256)\), with entropy at least \(\log M_N-5d/6144\). Its Gram norm yields an actual spectral-count lower bound above that positive threshold. The original full nine-matrix exponential tilt still lacks a fixed-parameter lower gain; no compression-Jensen monotonicity is assumed.

The root read the full source and [review](mixed-yukawa-review.md), independently checked the Gaussian and finite-parameter arithmetic, and opened the primary orbital-character source to verify equation (4.1) and its orbit mass. The direct Weyl/HCIZ determinant check and the rank-two character formula confirm the convention without a residual \(2\pi\) factor. The separate audit also compared 85 rank-two character values with the bound. A compact nonphysical Clifford example records why initial susceptibility and quadratic fermion structure alone are insufficient; its growing one-particle norm and lack of BFSS color/singlet structure are explicit.

The single-matrix mixed-gain batch was committed as `ad74725`.

### Complete rank-two infrared limit

The matching [global heat upper bound](su2-global-heat-upper.md) and [full-valley count lower bound](su2-infrared-count.md) determine the leading infrared behavior of the original complete \(SU(2)\) singlet trace. Their [spectral synthesis](relative-spectral-bound.md) proves, for every fixed positive \(\beta,u\),

\[
m^9Z_{2,m}(\beta)\longrightarrow128\beta^{-9},
\qquad
m^9\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{2,m})
\longrightarrow\frac{128u^9}{9!},
\qquad
E_{2,m}(t)\longrightarrow\frac94t.
\]

All limits take mass to zero at fixed rank two. The relative heat and count limits are respectively \(a^{-9}\) and \(a^9\). The physical energy has no subtraction. None of these statements exchanges the prescribed limits or contradicts the rank-first target.

The upper bound selects the principal color direction of the entire configuration. The exact quotient metric keeps the fast kinetic coefficient unchanged; its Jacobian correction is \(O(r^{-2})\). An annihilation-square estimate absorbs the complete residual Yukawa operator while retaining all fast states and the exact cancellation of the leading transverse zero-point energy. The mechanical gauge connection remains in the slow kinetic form. Finite Hermite projections yield finite-rank Hermitian bundles; a Feynman–Kac and Schatten comparison controls their traces uniformly before passage to the full fast fiber. The Weyl-even projection halves the divergent identity trace, while its antipodal trace stays bounded. A three-part singlet Dirichlet IMS cover controls the entire complement by a mass-independent quartic heat bound.

The lower bound gives an exact singlet isometry for all 256 Cartan fermion labels over a nine-dimensional slow halfspace. A compact fast cutoff, the exact Jacobian, the full gauge kinetic term, and bounded angular fermion derivatives yield a uniform quadratic-form comparison on every trial subspace. Rescaling \(z\) to \(mz\), counting finite Dirichlet cubes before any limit, and exhausting the halfspace give the matching phase volume. This avoids treating the Cartan oscillator as a physical invariant subspace.

Heat convergence then implies convergence of a positive exponentially weighted spectral measure: after \(x=e^{-E}\), all moments including the zeroth converge on \([0,1]\). Polynomial approximation fixes the measure and the count at every positive threshold. Convex secants for \(\log(m^9 Z_m(\beta))\) give the energy limit without differentiating an uncontrolled remainder.

The root read all four complete notes and independently checked the metric Schur complement, Jacobian at zero fast coordinate, oscillator and Clifford factors, Weyl projection, domain passage, global cover, trial-isometry normalization, phase volume, measure argument, and convexity step. The primary finite-bundle Feynman–Kac theorem was opened and checked for noncomplete manifolds and locally integrable nonnegative potentials. The separate [full review](su2-global-heat-review.md) passed both the heat comparison and lower construction, including the fermion multiplicity and boundary conditions. The earlier general-rank lower bound and the failed form-comparison routes remain valid with their original scopes.

The complete rank-two infrared batch was committed as `86652b2`.

### Global valley reduction

[cluster-global-control.md](cluster-global-control.md) supplies a complete gauge-invariant two-region localization. With \(a_N=\sqrt{32N(N^2-1)}\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and \(u_N=V/(a_N\sqrt{R^2+N})\), the valley is \(\{u_N<16\}\), and the other open region is \(\{u_N>2\}\). The latter satisfies \(V+F\ge V/2\), so the bosonic heat theorem bounds its entire fermionic trace by

\[
B_N(\beta)=2^{8(N^2-1)}e^{C_bN^2}
(\beta2^{-1/3})^{-27(N^2+N-2)/4}.
\]

Its normalized logarithm tends to \(b(\beta)=C_b+(41/4)\log2-(27/4)\log\beta\), which is negative for sufficiently low temperature. The quartic gradient bound \(|\nabla V|^2\le16NR^2V\) makes the smooth IMS error affordable using a small part of the mass potential. A half-mass version first transfers pressure envelopes. Assigning the rank-dependent fraction \(N^{-3}\) of the mass potential instead gives a scalar error \(O_m(N^{-1})\); a convex secant bounds the resulting temperature shift. For \(b(\beta)<0\) and \(2\beta\overline g(\sqrt2m)<-b(\beta)/4\), this proves the same-mass estimate

\[
0\le\log(Z_{N,m}/Z^{{\rm v},D}_{N,m})=O_{\beta,m}(N^{-1}).
\]

Nonnegative Dirichlet counting differences and a high-energy heat tail then prove normalized energy difference \(O_{\beta,m}(N^{-1})\) directly, including temperatures where an eventual limiting pressure might not be differentiable. Scalar spectral Jensen on zero-extended Dirichlet eigenvectors gives actual Gibbs probability outside the valley \(O_{\beta,m}(N^{-1})\). The [independent review](cluster-global-review.md) additionally proves relative entropy exactly equal to the log trace ratio and trace-norm distance \(O_{\beta,m}(N^{-1/2})\) between the full Gibbs state and the zero-extended valley Gibbs state. The reduced valley sequence still has no established rank limit. Constants in these comparisons are not uniform in mass.

The complementary [directional-cover analysis](cluster-direction-cover.md) rigorously limits an attempted further decomposition. A sparse commuting ramp has diverging internal operator norm and vanishing regulator density, yet no adjacent gap large enough in any matrix-index direction. Its optimal deterministic norm cost is \(\operatorname{Tr}D^2\ge\|D\|_{\rm op}^3/(3r)\). Dense commuting grids show that, at the present mass-dependent gap scale, a spectral-buffer repair can require asymptotically all colors even while the regulator density vanishes in the prescribed order. These are geometric statements, not thermal-weight lower bounds.

[cluster-charge-control.md](cluster-charge-control.md) gives a separate local refinement. A scalar-frequency reference oscillator on each block pair has an invariant vacuum and satisfies

\[
H_{\rm fast}\ge\frac r2Q_{\rm ref}
-\frac6r\sum_i(N-n_i)\operatorname{Tr}A_i^2,
\qquad
C_{\rm int}\le2Q_{\rm ref}^2+(N-2)Q_{\rm ref}
\]

on total residual singlets. A highest-weight degree bound strengthens the charge penalty and admits exact factorization into charged internal block traces. The longitudinal regulator absorbs the oscillator replacement error under the already required gap scale, while part of the reference number is retained to make the complete fast trace finite. The internal blocks still carry charged representations; their multiplicity traces have no proved rank-uniform singlet comparison.

The root read all five sources and reviews, checked the global constants and same-mass argument, the signed energy integral, the geometric counterexamples, the per-eigenpair oscillator residual, the Casimir normalization, and the charged trace's tensor factors. Independent audits passed the closed-form domains, scalar Jensen, heat comparison, and nonlocal charge form under zero extension. The canonical remaining task is now control of the valley itself, rather than absence of any complete configuration-space cover.

The global valley batch was committed as `1c432ef`.

### Interacting rank comparison

[interacting-rank-control.md](interacting-rank-control.md) proves a rank comparison directly for the complete interacting singlet Gibbs state. At fixed positive mass and inverse temperature in a compact interval, its bounds are

\[
\langle r^4\rangle=O(N^2),\qquad
\langle Q_N^2\rangle=O(N^4),\qquad
\operatorname{Tr}\rho_A H_{N-k,m}
\le\langle H_{N,m}\rangle+O(kN),\qquad
S(\rho_B)=O(kN).
\]

The radial estimate uses bounded weighted Schrödinger identities, followed by monotone convergence; it does not square a form inequality. A graph-norm argument with radial cutoffs controls the second kinetic and oscillator moments. Haar averaging the exterior square of the adjoint representation gives an exact corner-quartic identity, with its additional term bounded by \(kr^4/(2N)\). Gauge covariance fixes the other energy terms, including the alternating Yukawa coefficient. Boundary occupation and its entropy are controlled without an occupation cutoff.

The global singlet decomposes into invariant carrier pairs coupled to two multiplicity spaces. This entanglement yields the sharper entropy inequality with a negative \(\log\dim V_\lambda\) term, and hence

\[
\log Z^s_{N,m}\le
\sum_\lambda p_\lambda\log\frac{Z^{\rm mult}_{N-k,m,\lambda}}{\dim V_\lambda}
+C_{m,I}kN.
\]

An explicit cubic invariant state shows that the corner has genuinely nonzero charged support. Its relative entropy to any state supported on corner singlets is therefore infinite. The exact integrated heat character supplies a sufficient defect \(\Delta_{n,m}=\log(\int|\Theta_{n,m,\beta}|/Z^s_{n,m})\), which gives the unconditional rank inequality with additive \(\Delta_{n,m}\). No subextensive bound on this defect is proved; nonreal individual Euclidean weights do not decide positivity of the integrated character.

The same exterior-square Haar tensor gives average corner Casimir \(O(kN^2)\). Consequently an auxiliary \(L^2(SU(n))\) rotor with energy \(C_2/n\) neutralizes the corner charge at cost \(O(kN)\) for \(n\ge N/2\), exactly preserving the corner entropy by retaining the rotor's right carrier index. This is an explicit enlarged-space construction. Its realization within the prescribed BFSS Hilbert space remains open, as does a rank relation strong enough to force uniqueness even after charge control.

The note also settles the thermal significance of the previously exhibited one-matrix Gram witnesses. A general finite-rank deletion lemma follows from positivity and eigenvalue interlacing. At fixed occupation cutoff the entire one-matrix, fixed-fermion-vacuum invariant sector has dimension \(e^{O_K(N)}\), whereas the actual small-mass pressure has a positive \(N^2\) lower rate. Its thermal weight and deletion cost are exponentially small there. The uniform Galerkin theorem and mean occupation bound extend the conclusion to the whole infinite-rank sector: its actual Gibbs weight and pressure-density deletion cost tend to zero. No rate is asserted for that infinite sector, and no bound on all poorly conditioned directions is inferred.

The root read the complete proof and checked the weighted radial constant, Haar coefficients, Yukawa contraction, charge entropy signs, graph-domain passage, Casimir factors, rotor entropy, finite-codimension domain density, and infinite-sector cutoff argument. Independent audits passed the moment, corner, entropy, Casimir, and deletion calculations. Existing worst-case Gram obstructions are retained with the new thermal-negligibility qualification.

The interacting rank batch was committed as `a949423`. A subsequent exact-rational calculation checked the displayed corner-coefficient inequalities for all 4,851 pairs \(2\le n<N\le100\); the representation argument remains their general proof.

### Complete commuting approximation

[valley-commuting-approximation.md](valley-commuting-approximation.md) closes the geometric near-commuting step without an operator-norm hypothesis. For a nine-tuple of total normalized Hilbert–Schmidt norm one, with ordered aggregate commutator norm \(\varepsilon\), it constructs a commuting tuple with the same individual traces and no larger individual norms, at distance at most \(64\varepsilon^{1/13122}\).

The proof is finite-dimensional and self-contained. Random shifted spectral bins give an off-block error controlled by a commutator times a Hilbert–Schmidt norm. Applied recursively to contractions, they give an explicit nine-tuple modulus \(24t^{1/6561}\). To avoid discarding high-amplitude tails, first set \(T=(\sum_iY_i^2)^{1/2}\). A Hermitian row dilation and the scalar Lipschitz property of absolute value imply \(\sum_i\|[T,Y_i]\|_2^2\le2\varepsilon^2\). Unit-width bins of \(T\) have total weighted squared amplitude at most four and control the complete columns \(Y_iP_b\). The compressed commutators then obey a weighted first-moment bound. Jensen combines the bounded-tuple constructions on all bins and yields the stated power, preserving every part of the original Hilbert–Schmidt mass.

For the normalized global valley at \(L=R/\sqrt N\ge1\), this gives distance to the commuting traceless unit ball at most \(h_L=\min\{1,65L^{-1/8748}\}\). The companion [cover theorem](valley-commuting-cover.md) uses diagonal-entry nets and an operator-norm net of Hermitian unitary logarithms to produce a complete cover by at most \((27/h_L)^{N^2+9N}\) balls of radius \(2h_L\). There is no hidden \(\log N\) from a change of norm. A spherical-cap estimate gives angular-volume power \(8N^2-9N-10\), positive for all \(N\ge2\).

The root read both complete sources and checked the radial dilation, normalization by \(N\), full-column bound, weighted compression identity, recursive norm contractions, constants, net radii, and sphere dimension. Independent audits passed both notes. Exact rational/integer computations verified the six root-factor bounds, the constant change from 64 to 65, and the cap exponents. The cited bounded-operator literature was opened; the new proof does not invoke it as an unproved input.

This is a relative geometric cover, not a thermal estimate. Its original-coordinate error can grow with radius, and the selected spectral projections need not vary smoothly. Gauge-compatible quantum localization, control of collision strata, and preservation of transverse boson–fermion cancellation remain the required next steps. The fixed-gap directional obstructions therefore remain valid for their specified class of covers.

The commuting approximation and cover batch was committed as `0160509`.

### General fixed-rank Cartan contribution

[fixed-rank-cartesian-infrared.md](fixed-rank-cartesian-infrared.md) extends the complete nine-direction lower construction to every fixed rank. With \(k=9(N-1)\), it proves

\[
\liminf_{m\downarrow0}m^k\mathscr N_{N,m}(u)
\ge\frac{256^{N-1}u^k}{N!k!},
\qquad
\liminf_{m\downarrow0}m^kZ_{N,m}(\beta)
\ge\frac{256^{N-1}}{N!\beta^k}.
\]

The construction uses the normal bundle of the regular commuting manifold, with ordered first Cartan component only as a label convention. Each positive root has two gauge-orbit directions and sixteen real normal directions; the orbit Jacobian is \(c_N\prod\omega_{ab}^2\). Dividing by the exact tube density defines a gauge-equivariant isometry for all \(256^{N-1}\) Cartan fermion labels. The root fast vacuum is torus-neutral and cancels its complete bosonic zero-point energy.

At slow scale \(R\), the fast support radius is \(R^{-1/4}\), larger than the Gaussian width \(R^{-1/2}\) but small enough to make the coarse inverse-metric error times the fast kinetic energy tend to zero. The full normal connection, Jacobian derivatives, angular fermion derivatives, cubic and quartic potentials, and residual Yukawa operator are bounded on arbitrary vector-valued envelopes. The resulting compressed form has slow kinetic coefficient \(1+O(R^{-1/2})\) and scalar error \(O(R^{-1/4})\). Taking \(R=m^{-1}\), counting finitely many Dirichlet boxes in a common injective tube, and then exhausting the chamber gives the exact Cartan phase volume and its \(1/N!\) factor.

The same note records a short upper corollary already supported by the rank-two analysis. For any finite external gauge representation \(\mathcal R\), the combined-invariant SU(2) Dirichlet-ball trace obeys \(Z^{\mathcal R,D}_{2,m}(\beta;L)\le C_\beta\dim(\mathcal R_+)(1+L)^9\), uniformly in \(m\ge0\), radius, and representation. The external generators only change a retained unitary connection; the final heat bound does not depend on their Casimir. This controls an isolated charged two-particle cluster, not its cross interaction with other clusters.

The root read the entire construction, charged corollary, and [written review](fixed-rank-cartesian-review.md). The tube geometry, componentwise derivative bounds, residual torus action, physical form domain, spectral coefficient, and external-representation heat argument all passed. A root request made the factor of two between raw complex entries and orthonormal real root coordinates explicit. Independent audits corrected three display omissions and then passed. These are fixed-rank lower bounds; only at \(N=2\) is a matching global upper bound available, and none of the new estimates is uniform in the prescribed rank-first limit.

The general fixed-rank Cartan batch was committed as `6502a06`.

### Boundary charge and physical screening

[screening-control.md](screening-control.md) strengthens the actual Gibbs boundary estimate. For \(n=N-k\ge N/2\), its exact operator inequality is

\[
\int U(g)^*Q_B^2U(g)\,dg
\le\frac{4k(k+1)}{N^2}Q_N^2+\frac{4k}{N}Q_N.
\]

The proof majorizes the boundary color projection by the compressed sum of a fundamental and an antifundamental rank-\(k\) projection. Squaring this compression retains a positive quantum remainder. The mixed Haar contractions require the explicit operator estimate \(\sum_jP_s^{L_i,R_j}\le1+(q-1)/N\) for maximally entangled pair projectors, proved through the norm of their block Gram operator. The resulting Gibbs second moment is \(O(k^2N^2)\). Boundary one-particle weights and the finite fermion occupation then imply \(\mathbb E\ell=O(kN)\) and \(\mathbb E\ell^2=O(k^2N^2)\) for the corner highest-weight tensor length. Abstract conjugate representations can be placed in that many distinguishable adjoint tensor factors; the fixed BFSS species and their interacting energy remain separate requirements.

The note also analyzes one precise physical screening channel. On the corner orbit \(A(u)=\sqrt n(uu^*-1/n)\), couple a projective harmonic of highest weight \(h(\omega_1+\omega_{n-1})\) to its singlet partner in an off-diagonal complex vector \(z=rv\). The actual BFSS mixed quartic and angular kinetic terms are computed exactly. The Jacobi recurrence gives

\[
\langle|u^*v|^2\rangle
=\frac12\left[1-\frac{(n-2)^2}{(2h+n-2)(2h+n)}\right].
\]

For \(h/n\to c>0\), this has a positive limit even though each separate angular marginal is uniform. Optimizing the sum of angular kinetic and mixed quartic energies over radius still leaves a lower cost of order \(n^{3/2}\); the auxiliary rotor cost for the same Casimir is only order \(n\). The calculation concerns the specified orbit angular channel and its pulled-back physical terms. It does not treat the orbit as a normalizable full BFSS state, establish Gibbs weight, or exclude other screening maps and correlated fermions.

The root read the complete note and independently checked the compressed one-particle eigenvalues, all Haar pair counts, entangled-projector bound, charge-length tensor realization, cross-coordinate metric, Casimir and Jacobi factors, and radius optimization. The primary DLMF recurrence was opened and verified. Independent audits passed, including exact Beta-integral verification of five displayed angular means. This preserves a stronger quantitative input for recovery while identifying the correlation estimate that the natural vector screen lacks.

The boundary-charge and screening batch was committed as `d55b331`.

### Continuation outcome

This continuation is **progress**. Eight natural research commits establish two strict mixed-state variational improvements, the complete fixed-rank-two infrared thermal limit, same-mass full/valley trace and energy equivalence, actual Gibbs rank and charge estimates, a complete relative commuting cover, and the full Cartan lower contribution at every fixed rank. Each proof received independent review and root examination. The geometric and screening limitations are stated separately from any claim about actual Gibbs weights or the prescribed limit order.

Final validation passed all 84 Markdown files, 662 local file links, 106 heading links, paired math delimiters, control-character checks, and whitespace checks. Exact arithmetic also checked 4,851 corner coefficient pairs and the constructive approximation constants. The canonical completion table now records the proved low-temperature interval for valley equivalence while retaining the unproved thermal-limit requirements. A notation audit replaced an imprecise lower-bound use of big-O in the screening summary with an explicit positive lower coefficient.

The goal remains active. The complete prescribed sequence of limits and the exact \(14/5\) coefficient are not proved, and no rigorous negation of the complete proposition has been obtained. The next substantive tasks are physical charged-sector recovery and a rank comparison that forces uniqueness, gauge-compatible quantum localization of the complete valley cover including collision regions, and low-energy entropy estimates precise enough to identify the requested power and coefficient. The fixed-rank-two energy law does not answer or contradict the rank-first problem.

## Continuation 7

Date: 2026-09-29. The starting worktree was clean at `dba54f9`. The complete entry, problem, repository instruction, and preceding continuation outcome were read. The preceding turn is **progress**, supported by its eight research commits and completion-audit commit. This continuation keeps the prescribed complete singlet ensemble and limit order, and writes only in this research unit and temporary storage.

### Complete valley localization

[valley-quantum-localization.md](valley-quantum-localization.md) promotes the complete geometric cover to a smooth gauge-invariant quantum IMS partition. Taking orbit distances removes the unitary-net exponent: each dyadic radial band needs at most \((5/h)^{9N}\) diagonal labels. Invariant convolution preserves the dimension-free distance Lipschitz bound. A power-normalized partition, with power of order the logarithm of the label count, bounds its squared-gradient sum by that logarithm squared. A smooth sine/cosine radial partition then gives a scalar kinetic error independent of both rank and mass.

The localization preserves the complete original Yukawa and quartic terms. Strict support margins and the positive shell denominator justify every local Dirichlet form; the product with its radial factor extends smoothly across points where the shell denominator vanishes. Positivity extends the isometry from core vectors to the countable direct-sum form, and min–max gives the actual heat comparison. Retaining half the regulator potential controls the infinite radial sum by \(\exp[O_\beta(N(1+\log_+(1/m)))]\). The bounded core has a mass-independent planar heat bound. Consequently the valley's ordered upper-pressure envelope is exactly the maximum of the core envelope and that of the largest explicitly defined orbit-tube trace.

The root read the complete theorem and [IMS review](valley-ims-review.md), checking invariant smoothing, zero-denominator extension, the two factors of rank in the kinetic normalization, support margins, direct-sum domains, the mass floor \(N^2m^2R_s^2/36\), label summation, and the extended-real envelope equality. The label result is absence of a positive planar cost; its normalized logarithm is not asserted to tend to zero.

[valley-frozen-oscillator-obstruction.md](valley-frozen-oscillator-obstruction.md) and its [review](valley-frozen-oscillator-review.md) give a complementary form-level limitation. For an allowed tube width \(h\), choose \(N=2\lceil8/h^2\rceil\) and collapse one previously separated color pair while adding a transverse entry. An invariant open neighborhood remains strictly inside the actual valley and the metric orbit tube. Its unique nearest reference is \(R\operatorname{sign}(X_1)\). The normalized scalar Dirichlet ground state, tensored with an invariant fermion vacuum, is a genuine full-singlet trial vector with energy at most \((21+2m^2)N^2R^2\) but frozen quadratic expectation at least \(h^2N^2R^4/18\). The cover's width satisfies the required growth condition, excluding the specified fixed-center quadratic fraction with only an \(O_m(N^2R^2)\) repair.

The root checked the nearest-orbit uniqueness, sign-projector estimate, actual valley margin, ball Rayleigh quotient, and singlet normalization. This is a genuine form obstruction for the stated family of tubes; it does not prove a thermal obstruction, assert that every selected net contains such a tube, or exclude adaptive physical fast modes. The unresolved thermal input remains the actual orbit-tube trace bound.

The complete valley localization batch was committed as `4004bee`.

### Nonlinear normal fiber

[gaussian-fast-quartic.md](gaussian-fast-quartic.md) proves a rank-uniform arbitrary-state estimate for the actual commutator quartic in the normal fiber of a regular commuting background. If every root-vector frequency is at least \(r>0\), the normal cone satisfies \(\max_I\|Y_I\|_{\rm op}<\varepsilon r\), and \(\mathcal K_\Omega\) is the reference oscillator excitation energy, then

\[
\frac N2\langle\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2\rangle
\le128\varepsilon^2\langle\mathcal K_\Omega\rangle
+\frac{18(N^2-1)}{r^2}\|\Psi\|^2.
\]

The intrinsic Gaussian covariance is bounded by \((2Nr)^{-1}\). Its spatial correlations are root dependent, but its real color blocks are independent, so each commutator still has mean zero. Wick contraction with the exact adjoint Casimir gives the baseline \(18(N^2-1)/(Nr^2)\). Spectral clipping provides an \(8\varepsilon r\)-Lipschitz scalar extension of the commutator norm and decreases each pairwise commutator. Gaussian logarithmic Sobolev and transport inequalities, combined with the oscillator ground-state transform, control the tilted measure for every vector-valued state. No frequency condition number or low-occupation hypothesis enters. Dirichlet closure and positive mixed-state extension are explicit.

The root authored this proof and opened the primary Ledoux–Nourdin–Peccati source to verify its normalization. The [full Gaussian review](gaussian-fast-quartic-review.md) independently checked every constant, the ambient covariance kernel, the intrinsic transport domain, the clipping contraction, and the vector-valued closure. A second reader and a separate Wick calculation agreed.

[normal-fiber-completion.md](normal-fiber-completion.md) supplies the complementary exact nonlinear identity. Write \(L_D^*L_D=\Omega^2\), \(U=L_D\Omega^{-1}\), and \(b=U^*Q(Y)\). Every off-diagonal output root of \(Q\) omits its own input root, giving \(\operatorname{div}b=0\). The full cubic and quartic potential then satisfies

\[
H_{\rm B}-\tfrac12\operatorname{Tr}\Omega
=\frac1{2N}\sum_j\bigl(\partial_j+N(\Omega Y+b)_j\bigr)^*
\bigl(\partial_j+N(\Omega Y+b)_j\bigr)
+\frac N2\|(1-UU^*)Q(Y)\|^2\ge0.
\]

This exact identity holds on every Dirichlet subdomain without a size bound. The nonlinear first-order operators are not canonical annihilators. Recovering ordinary oscillator excitation instead uses the preceding Gaussian inequality. The reviewed fermion row bound \(\sum B_j^2\le240N(N^2-1)\) then absorbs the complete normal Yukawa coupling using the ordinary annihilators. On the cone of width \(\rho/32\), this proves

\[
H_{\rm normal}(D)\ge\tfrac14H_{\rm fast}^{(0)}(D)
-978(N^2-1)/\rho^2.
\]

Two min–max comparisons yield the complete cone heat bound \(e^{978\beta(N^2-1)/\rho^2}256^{N-1}\prod_{a<b}\coth(\beta\omega_{ab}/8)^{16}\). All root excitations and Cartan fermion labels remain present. Neither the mass nor the largest background amplitude enters the error.

The root read the entire normal-fiber source and [independent review](normal-fiber-completion-review.md), checking the divergence, exact form closure, retained ordinary excitation, orthogonal fermion coefficient restriction, 978 constant, and root and Cartan trace multiplicities. An additional fermion specialist passed the same constants. These results control the complete interacting frozen fiber. Lifting them to the actual kinetic geometry, controlling the slow heat trace, and treating collision strata remain distinct obligations; no global trace or prescribed limit is inferred.

The nonlinear normal-fiber batch was committed as `10e77b3`.

### Frozen noncommuting block

[full-fast-cancellation.md](full-fast-cancellation.md) proves a different frozen-model estimate, allowing noncommuting internal blocks. It keeps the axial gauge's orbit-induced fast kinetic matrix \(G_{ij}=\delta_{ij}+D_iD_1^{-2}D_j\) and the full quadratic Hessian \(L_{ij}=\delta_{ij}\sum_ID_I^2-D_iD_j+2[D_i,D_j]\). If \(D_1=R1+A_1\), \(D_i=A_i\), and \(\max_I\|A_I\|\le R/20\) on the cross Hom space, the bosonic zero-point trace differs from \(8\operatorname{Tr}\sqrt{\sum_ID_I^2}\) by at most \(11\,000\,000 J^2/R^3\), where \(J^2=\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2\). Fermionic trace-square-root concavity bounds the negative vacuum term by the same reference with the opposite sign.

The bosonic proof is dimension free. Analytic word coefficients vanish after commutative specialization. Sorting each word produces a commutator; taking its real trace forces a second commutator when the remaining word is reversed. Absolute coefficient majorants and a fourth derivative estimate sum the resulting bounds. The complete oscillator therefore has ground energy at least \(-11\,000\,000J^2/R^3\) and heat trace at most \(e^{11\,000\,000\beta J^2/R^3}\coth(\beta R/4)^{16kl}\). For actual left-minus-right block operators, \(J^2\le2V_{\rm int}\).

The root read the complete source, including the independent audit record, and checked the Hessian convention, complex mode factor, trace-concavity sign, word sorting, analytic majorant, scalar gaps, and internal-potential normalization. An independent finite NumPy check through `uv` verified the boson and Dirac matrices and the Clifford identity to relative error below \(7\cdot10^{-16}\).

The exact limitation is retained: the full gauge-orbit square contains \([Z,P_A]\), which can interfere with the principal fast momentum. Dropping slow derivatives does not automatically retain \(G\). Omitting \(G\) instead fails even for commuting backgrounds. Thus this theorem neither compares the complete physical chart nor removes the regulator-dependent separation from the existing local trace theorem. It supplies a controlled principal model for a future comparison.

The frozen noncommuting-block batch was committed as `6ecfdd3`.

### Full-Gauss rank compression

[conditional-rank-recovery.md](conditional-rank-recovery.md) compares the actual rank-\(N\) Gibbs state to a closed-form compression on the same complete singlet space. For \(n=N-k\ge N/2\) and fixed \(s,m>0\), set \(L_s=H_{n,m}\otimes1+sQ_B\) and restrict its form to \(\operatorname{Ran}P_N\), obtaining \(K_s\). Exact Haar averaging gives its full polynomial coefficients, including an additional positive radial quartic. Its lower form bound by \(c_VH_N-CkN\), with \(c_V\ge1/64\) and \(1-c_V\le7k/N\), controls its heat trace from above. The actual Gibbs fourth radial moment bounds its variational energy from below. Together these prove \(|\log Z(K_s)-\log Z_N|=O(kN)\) and \(D(\rho_N\|\rho_{K_s})=O(kN)\), with no assertion that the two form domains coincide.

The same note proves a global recovery statement after canonical replacement of the existing boundary modes. Relative entropy \(O(kN)\), full-singlet projection with a failure flag, exact full-energy dephasing, and a bounded likelihood filter give total success probability at least \((1-\delta)e^{-(CkN+1)/\delta}\). The output is a restricted actual Gibbs state and loses at most \(-\log(1-\delta)\) in \(S-\beta E\). The existing energy second moment also controls the separate energy and entropy errors by \(O(\sqrt\delta N^2)\). This is a state-dependent operation on the original full rank; it does not provide a lower-rank or boundary-local physical neutralizer.

Exact carrier entropy bookkeeping isolates the positive conditional thermalization defect \(R_A\). The positive trace chain \(Z(K_s)\le\operatorname{Tr}(P_Ne^{-\beta L_s})\le\operatorname{Tr}(P_{SU(n)}e^{-\beta L_s})\) exposes separate compression and projection gaps, and bounds \(R_A\) only after those gaps are included. The actual Casimir moment reduces a sufficient charged-sector estimate to weights with \(C_2=o(N^3)\) when \(k=o(N)\); an equivalent soft Gauss penalty still lacks recovery at the required scale. None of these reductions closes the sector comparison or rank uniqueness.

The root read the complete proof and [independent review](conditional-rank-review.md), checking the domain restriction, exact coefficients and constants, trace Jensen direction, subnormalized data processing, total filter success probability, countable charge entropy, and signs of every thermalization term. Separate audits covered the filter and low-Casimir target. Root review requested repair of inline mathematical delimiters and one escaped control character in the review; the mathematics required no correction.

The full-Gauss compression batch was committed as `6c677b8`.

### Actual normal-tube form

[normal-tube-lift.md](normal-tube-lift.md) lifts the nonlinear fast theorem to the actual physical singlet Dirichlet form on an injective gauge-invariant normal-bundle domain with \(\rho\ge\rho_0>0\) and \(\max_I\|Y_I\|_{\rm op}<\rho/32\). Local normal frames may be patched; the domain, coordinate addition map, and hypotheses are intrinsic. Global injectivity is expressly assumed, rather than inferred from a bound on the differential.

The complete [metric derivation](normal-tube-metric-review.md) shows that horizontal lifts and normal derivatives diagonalize the Euclidean metric into \((1-S_Y)^2\) and the identity. Thus the inverse kinetic form retains its exact normal coefficient. Conjugation by \(J^{1/2}\), with \(J=\det(1-S_Y)\), leaves an explicit nonnegative horizontal square and the vertical scalar potential

\[
V_J=\frac1{8N}\sum_b\left[
(\operatorname{Tr}(1-S_Y)^{-1}S_b)^2
-2\operatorname{Tr}((1-S_Y)^{-1}S_b(1-S_Y)^{-1}S_b)
\right].
\]

The commuting manifold is minimal: each diagonal tangent line has zero second fundamental form, and the same-root orbit acceleration is again diagonal. Direct commutator estimates give \(\|S_Y\|\le3(1+\sqrt5)\max_I\|Y_I\|_{\rm op}/\rho\). The adjoint Casimir bounds the mixed and orbit–orbit squared curvature sums, yielding \(\|\mathrm{II}\|^2\le2N(N-1)(N+18)/\rho^2\). Consequently \(V_J\ge-8d/\rho^2\) on the cone. The original mass separates because the base position is tangent to the commuting cone and orthogonal to its normal vector.

The resulting actual closed-form bound retains the complete horizontal square, one quarter of the fast reference excitation, and both positive mass terms, with total scalar error \(986d/\rho_0^2\). All original cubic, quartic, and Yukawa terms enter through the exact nonlinear fiber theorem. The root independently rederived both rank counts, the shape constant, and the Jacobian sign, and read both the full metric source and theorem. The primary Haag–Lampart–Teufel source was opened to check the general metric and bending convention; the BFSS constants are proved directly in the notes.

The horizontal square still contains the real drift \(-\tfrac12\mathcal H\log J\). Dropping it removes slow kinetic control, while treating it as a skew-Hermitian connection is unjustified. This theorem therefore establishes a physical local form comparison, not a full heat bound. The remaining work includes an injective normal cover with controlled localization, a horizontal trace estimate, and collision or noncommuting cluster regions.

The actual normal-tube form batch was committed as 0b58bc3.

### Horizontal Jacobian control

[horizontal-jacobian-bound.md](horizontal-jacobian-bound.md) closes the real horizontal drift estimate on the same regular operator-norm cone. The stronger contraction \(\|S_Z\|_{\rm HS}^2\le4N\|Z\|^2/\rho^2\) controls the norm of the complete shape map. Minimality then bounds the vertical gradient of \(\log J\) without an additional normal-dimension factor. Gauge equivariance expresses every orbital horizontal derivative as its pairing with the compensating normal rotation; a single color Parseval estimate controls their full squared sum.

For a Cartan variation, the normalized root orbit frame has purely normal derivative and is intrinsically parallel. The normal-parallel vector has ambient derivative \(Y'=-S_YH\). Explicit shape blocks on Cartan plus orbit tangents retain the derivative of this vector, the inverse root frequency, and the normalized root direction. The root sums are \(N\|H\|^2\), so the derivative is bounded by a constant times \(\sqrt N\,a\|H\|/\rho^2\), where \(a=\max_I\|Y_I\|_{\rm op}\). This is a bound on the whole Cartan derivative functional; summing an extra tangent dimension would be incorrect.

The result is

\[
|\nabla^h\log J|^2\le\frac{N^3}{10\rho^2},
\qquad
\langle\nabla^h\log J,(1-S_Y)^{-2}\nabla^h\log J\rangle
\le\frac{N^3}{5\rho^2}.
\]

Young's inequality now retains horizontal kinetic coefficient \(64/(441N)\), at least one quarter of the original \(1/(2N)\), with scalar cost at most \(d/(30\rho^2)\). The complete local physical form consequently retains one quarter of the ordinary unitary-connection horizontal form, one quarter of the complete fast reference Hamiltonian, and the original mass potential, with total scalar cost \(987d/\rho_0^2\).

The root independently derived the shape contraction, orbital equivariance estimate, and a parallel Cartan-block proof, then read the complete final source and [durable audit](horizontal-jacobian-review.md). Two independent collaborators checked the improved \((2\sqrt2+1)\) block derivative constant, moving-frame terms, weighted drift, and closed-form consequence. No upper root-frequency bound enters. The result removes the local real-drift obstruction; injectivity, collision coverage, and the complete heat trace still require their own arguments.

The horizontal Jacobian batch was committed as 70ffca5.

### Actual regular-tube heat trace

[regular-tube-heat.md](regular-tube-heat.md) completes the local trace argument on the injective regular normal-bundle domain. For all positive \(m,\beta,\rho_0\), its original complete singlet Dirichlet trace satisfies

\[
Z^D_{\Omega,N,m}(\beta)\le
e^{987\beta d/\rho_0^2}256^{N-1}
\coth(\beta\rho_0/8)^{8N(N-1)}
[2\sinh(\beta m/4)]^{-9(N-1)}.
\]

The root proposed the quotient and finite-bundle route after the horizontal drift closed. The proof works on the full labeled Cartan cover, absorbing the finite Weyl multiplicity into the constant norm isometry. Dropping nonnegative orbit kinetic terms and then residual torus/Weyl constraints gives a favorable Hilbert-space enlargement without a factorial prefactor. The base measure is \(J_0(D)=\prod_{a<b}\omega_{ab}^2\). Since \(\Delta_D\log J_0=28\sum_{a<b}\omega_{ab}^{-2}>0\), flattening that measure adds a nonnegative scalar potential. No root-cross term is omitted from its nonnegative gradient square.

Fixed isotropic Hermite projections are parallel under the normal connection and retain the complete fermion factor. Their compressed fast traces are bounded by the full fiber trace using min–max. In the finite-rank bundle, Feynman–Kac parallel transports are unitary; Schatten Hölder bounds the time-ordered matrix trace by the uniform full-fiber heat factor, even when the instantaneous Hamiltonians do not commute. The remaining scalar slow oscillator has frequency \(m/2\) and \(9(N-1)\) coordinates. The infinite-fiber passage uses the defining Dirichlet core, compact-base two-sided oscillator form bounds, and parallel Hermite truncation. Strong semigroup convergence and lower semicontinuity of positive traces prove trace class and the displayed estimate without assuming an infinite-rank bundle Feynman–Kac theorem.

The root read the full source and [independent heat audit](regular-tube-heat-review.md), reopened Güneysu's primary Theorem 2.11 to check incomplete bases and nonnegative matrix potentials, and checked every quotient normalization and oscillator factor. Root and independent review strengthened the explicit Dirichlet-core passage to avoid an unsupported Schwartz-core assertion. Separate reviewers passed the quotient, matrix trace, and Galerkin steps.

There is a sharper mass-dependent consequence. Disjoint nine-dimensional balls of radius \(\rho_0/2\) about the joint eigenvalues have a union whose second moment is at least that of a centered ball with the same volume. This gives

\[
\sum_a|D_a|^2\ge
\frac{9\rho_0^2}{44}N(N^{2/9}-1).
\]

Retaining half of the slow mass potential adds the scalar trace factor \(\exp[-9\beta m^2\rho_0^2N^2(N^{2/9}-1)/176]\), with the remaining slow oscillator frequency \(m/(2\sqrt2)\). Thus the normalized local log trace tends to \(-\infty\) at each fixed positive mass and gap. The root independently derived the packing constant and mass floor, and requested their inclusion because they clarify the rank-first scope.

This theorem controls genuine local Dirichlet heat traces, including all fast excitations. It does not upper-bound the original Gibbs position probability of a region. Combining it with the complete valley localization still requires a controlled normal cover and collision or shrinking-gap cluster estimates. The fixed-gap packing suppression makes that missing scale control explicit; it is not a disproof of the full BFSS proposition.

The regular-tube heat and packing batch was committed as d733535.

### Continuation outcome

This continuation is **progress**. Seven natural research commits establish complete smooth valley localization, an actual singlet obstruction to a specified center-frozen comparison, rank-uniform nonlinear fast-fiber control, the frozen noncommuting-block vacuum bound, full-Gauss corner compression, an actual normal-tube form comparison, horizontal drift control, and the complete regular-tube singlet heat theorem. The final packing consequence clarifies why a rank-independent all-pair gap does not by itself address the remaining thermal region.

Independent reviews and root examination passed each source. Primary references were opened to verify Gaussian transport constants, normal-coordinate geometry, and finite-bundle Feynman–Kac hypotheses. The final document validation passed all 101 Markdown files, 781 local links, 113 heading links, paired mathematical delimiters, unique equation tags within each file, control-character checks, and whitespace checks. The root repaired one review's inline-math escaping and one cross-reference sentence's delimiter before the successful final validation.

The completion table remains negative for every required full thermal-limit step. The goal is active: neither the prescribed rank-first energy limit, its finite mass removal, nor the exact low-temperature coefficient is proved, and no rigorous negation of the complete proposition is obtained.

The next substantive task for the thermal upper route is a controlled decomposition into regular normal regions and collision or noncommuting clusters, with a comparison valid when relevant root scales shrink with rank. The actual local trace theorem is available for the regular part; it must enter a justified localization rather than be identified with a Gibbs position weight. On the rank route, positive compression/projection and conditional thermalization defects remain unbounded, and even their control would require a rank relation forcing uniqueness. The exact low-energy entropy exponent and coefficient remain independent open requirements.

## Continuation 8 — global geometry and collision comparison

The root reread the complete entry and problem at the beginning of this continuation, checked the repository instructions, and resumed from clean commit d6a21fa. The preceding continuation was progress, with seven research commits and a completion audit; no full thermal limit or rigorous negation was obtained. This continuation continued global normal geometry, actual noncommuting-block comparison, correlated spectral lower bounds, and the remaining physical rank-recovery gap in parallel. All changes remain within this research unit.

### Global injective normal cone

[normal-tube-injectivity.md](normal-tube-injectivity.md) proves global injectivity of the regular normal addition map on \(a(Y)<2^{-17}\rho(C)\). Its stronger conclusion is that the recovered base is the unique nearest tuple in the entire closed commuting set, including singular tuples. The recovered base map is globally \(2\)-Lipschitz. A Gaussian integral and separated-point shell estimate bound the Schur multiplier \((d_{a,I}-d_{b,I})/|d_a-d_b|^2\) by \(C_9/\rho\), with \(C_9<2048\) independent of rank. The exact identity \(L_D(C'-D)=-Q(C'-D)\) then gives the normal-chord inequality against every commuting competitor, with no closeness or eigenvalue-matching assumption. The already proved shape estimate supplies local nonsingularity, completing the global diffeomorphism argument.

The source also proves the exact distance \(\rho(C)/\sqrt2\) to the commuting collision stratum, and hence a globally Lipschitz recovered gap. This yields a genuine gauge-invariant two-function IMS cutoff into the smaller regular cone, with an explicit \(O((N\rho_0^2)^{-1})\) error. The zero-extension and Dirichlet-domain claims are justified using the strict cone margin, normal orthogonality, and positive-value cutoff approximation.

The root independently rederived the multiplier factorization, elementary constant bound, chord identity, nearest-point estimate, and cutoff domain argument, and wrote [normal-tube-injectivity-review.md](normal-tube-injectivity-review.md). The full regular heat and packing theorem now applies to the entire smaller cone with \(\rho>\rho_0\), without an extra injective-patch assumption. The complementary IMS region remains uncontrolled; this is not a cover of the complete valley or a proof of its heat bound.

The global injectivity batch was committed as a7f23be.

### Correlated block spectral lower bound

[momentum-localization.md](momentum-localization.md) proves finite propagation of the matrix operator norm under the exact momentum Yukawa unitary, at speed at most \(8/\omega\) independent of rank. The symbol bound uses traceless rank-one projectors and remains valid at eigenvalue ties. Gaussian tails therefore survive beyond a fixed translated threshold, uniformly over the entire initial label sphere. A gauge-invariant cosine/sine IMS partition, physical Hamiltonian positivity, and exact Gram polar normalization preserve all singlet labels and their improved mean energy. The note also gives uniform radius moments, exponentially small derivative tails, and the inherited block dilation.

[correlated-block-entropy.md](correlated-block-entropy.md) inserts these localized boson–fermion correlated states into the existing exact separated-block isometry. A three-term split of each cross gauge derivative replaces the old Gaussian internal angular calculation. Full color Casimir bounds, the retained internal radius and kinetic estimates, and the scalar cross covariance give \(O(N^2/R)\) orbital cost. The complete internal quartic and correlated Yukawa gain are retained; the cross Gaussian controls every interface term, including three-block paths. The image has exactly \(\prod_iM_{n_i}\) orthogonal labels.

The certified internal coefficient is now \(c_{\rm corr}=337/50\). For fixed block fractions, the uniform trial mixture has mean energy density approaching \(c_{\rm corr}\sum_i f_i^{7/3}\) and entropy density approaching \(s_F\sum_i f_i^2\). Positivity and the density bound \(\rho\le1/M\) give spectral rank at least \(M(1-E/u)\) when the mean energy is \(EN^2<uN^2\). This avoids claiming a uniform energy bound on every correlated label. The canonical lower envelopes improve to

\[
s_-(u)\ge\frac{s_F}{1+(c_{\rm corr}/u)^{3/4}},
\qquad
P_-(\beta)\ge\frac{s_F}{4[1+(4c_{\rm corr}\beta/(3s_F))^3]}.
\]

The root read both complete sources and [correlated-block-review.md](correlated-block-review.md), checking the finite-propagation normalization, exact Gram argument, inherited mass, complete angular split, quartic coefficients, interface Yukawa cancellation, and mean-energy counting step. Two independent auditors checked the construction. The coefficient improvement is strict, but the entropy and pressure exponents remain \(3/4\) and \(-3\). No full thermal limit or matching bound is inferred.

The correlated block batch was committed as b92ae49.

### True block-normal quadratic and geometric comparison

[block-normal-quadratic.md](block-normal-quadratic.md) improves the frozen noncommuting comparison by using the actual Euclidean normal complement \(\ker D^*\). Write \(S=D^*D\ge r^2\), \(U=DS^{-1/2}\), and \(\mathscr H=1_9S+2([D_I,D_J])\). The full normal Hessian is \(P\mathscr HP\), including the internal-curvature pairing. Trace-square-root compression, a vanishing first variation, and the identity \(D^*\mathscr HD=S^2+F_{\rm curv}-K\) give the vacuum defect \(-(1+2\sqrt2)J^2/r^3\) when the curvature matrix has norm at most \(r^2/2\). The favorable sign \(\operatorname{Tr}S^{-3/2}K\ge0\) removes any largest-frequency dependence. The Clifford trace bounds the full fermionic ground energy in the same comparison.

For exactly two blocks, the linear normal commutator is cross block and the quadratic normal commutator is block diagonal. Their cubic pairing vanishes identically. Dropping only the positive quartic and absorbing the full linear Yukawa term retains \(N_b/2+F_{\rm exc}\), with additional scalar cost \(480d/r^2\), on every normal state and without a normal-amplitude cutoff. The defect satisfies \(J^2\le2V_{\rm int}\).

[block-normal-geometry.md](block-normal-geometry.md) distinguishes the block-scalar stratum, whose internal kinetic is vertical, from a selected partially noncommuting branch, whose internal matrices are horizontal. Both are minimal. On the latter, the shape bound is \(10a_Y/r\) and the curvature bound is \(20Nq/r^2\), where \(q=N^2-\sum_sn_s^2\). Vertical Jacobian flattening costs at most \(11q/r^2\) on \(a_Y<r/32\), independently of internal amplitudes. Combining this with the two-block theorem gives a genuine physical compact-core inequality with the complete horizontal square and total scalar cost \(491d/r^2\), besides the internal-commutator defect. Closed-form extension is stated only over relatively compact base patches until signed internal terms are controlled coherently.

The root rederived the quadratic proof, two-block nonlinear estimate, Casimir curvature count, and Jacobian constant, then read both complete sources. The independent [block-normal review](block-normal-review.md) records the algebra and geometric audit. A selected local decomposition branch and injective normal coordinates remain explicit hypotheses; the reducible locus can have intersecting branches. This result does not substitute flat internal kinetic energy for the actual horizontal form, and it does not give a collision heat trace.

### Complete multi-block fiber and canonical internal model

[block-normal-completion.md](block-normal-completion.md) retains every cubic, quartic, and Yukawa term for any block count. The adapted normal oscillator uses the full curvature Hessian. Its nonlinear vector field \(b=\Omega^{-1}L^*Q_{\rm cross}\) has zero divergence because each output block pair depends only on paths through a third block. The estimate \(\|\Omega^{-1}L^*\|^2\le3/2\) controls the signed residual in the exact completion; unlike the commuting case, that residual is not asserted to be positive. A new Gaussian bound allows arbitrary color and spatial covariance, including a nonzero mean commutator, and gives \(\mathbb E\|Q\|^2\le36d/(N\rho_f^2)\).

On \(a_Y<\rho_f/64\), with \(\rho_f=g/\sqrt2\), ordinary excitation recovery and full fermionic absorption leave \(5N_b/16+F_{\rm exc}\), with scalar loss \(1032d/\rho_f^2\) and quartic loss \(2(1+2\sqrt2)V_{\rm int}/g^3\). The root read the entire source and [independent audit](block-normal-completion-review.md), rechecking the general covariance mean, block-pair divergence, signed remainder, and all coefficients.

[coherent-block-stability.md](coherent-block-stability.md) controls that internal quartic loss in a precisely defined joint model with canonical internal derivatives. On \(a_A<g/32\), the full internal Yukawa norm is at most \(72d_{\rm int}a_A\). The exact identity \(H_{\rm int}-\varepsilon V_{\rm int}=(1-\varepsilon)H_{\rm int}+\varepsilon(T_A+M_A+F_{\rm int})\) therefore retains \(\theta H_{\rm int}\), where \(\theta=1-2(1+2\sqrt2)/g^3\), with total scalar cost \(2082d/g^2\). The stronger two-block fiber estimate reduces this to \(498d/g^2\) and removes the fast-amplitude cutoff.

The model's full ordinary heat trace is bounded by its retained internal traces times a complete fast excitation factor and \(256^{K-1}\) relative-fermion multiplicity. The proof first enlarges the moving Dirichlet fiber to the full fixed normal space, then uses fixed isotropic Hermite compressions. Finite-fiber Golden–Thompson and a partial trace over fast modes retain the complete internal matrix heat operator. Uniform oscillator form equivalence and strong semigroup convergence justify the infinite-fiber limit. The root opened Golden's primary publication record and read the full [coherent-block audit](coherent-block-stability-review.md), checking the bounded-perturbation argument and form exhaustion directly.

This is an all-state nonlinear and internal-stability theorem, including charged internal sectors. Its chosen normal trivialization has canonical derivatives by definition. The actual tube has a horizontal connection, a variable shape metric, and a Jacobian; a comparison preserving the required internal coefficients remains unproved. A coarse fixed kinetic loss would introduce an uncompensated internal fermion cost. The sources and canonical status preserve this distinction rather than infer a physical collision heat theorem from the canonical model.

The quadratic and geometric batch was committed as b03985a, and the nonlinear completion and canonical internal-stability batch as 8e13cdc.

### Fermion excitation and weighted root gaps

[fermion-weighted-gap.md](fermion-weighted-gap.md) proves an all-state residual Yukawa bound for every fixed regular commuting background. For \(S_2=\sum_{a<b}\omega_{ab}^{-2}\) and \(\kappa=\max_{p<q}\omega_{pq}^{-1}\sum_{c\ne p,q}(\omega_{pc}^{-2}+\omega_{qc}^{-2})\),

\[
-F_1\le\delta N_b+\frac{4096\kappa}{\delta}F_{\rm exc}
+\frac{4096}{\delta}S_2.
\]

Each root coefficient splits into a bounded local color factor, including Cartan modes, and a triangle factor supported on roots through a third color. Rootwise positive-energy polarization preserves that support. The triangle coefficient has no normal-order scalar because it is off diagonal between distinct root planes, even when root-vector directions differ. Finite-CAR estimates control its square by \(O(N)(1+n_{\rm triangle})\). Ordinary oscillator completion then reindexes those occupations into the displayed weighted row. The edge's own inverse gap is absent from its occupation coefficient, which is essential for isolated close pairs.

If \(\kappa\le\delta^2/4096\), the cost is absorbed by \(\delta(N_b+F_{\rm exc})\) plus the weighted scalar. Ordered collinear clusters of size one or two have summable inverse-square external rows; fixed sufficiently large intercluster spacing therefore gives a rank-independent condition and \(S_2=O(N)\). The root read the extended complete source and [independent audit](fermion-weighted-gap-review.md), checking the Majorana normalization, covariance scalar, triangle support, all-state CAR estimate, weighted reindexing, domain extension, and example constants. The author and separate fermion/combinatorial auditors also checked the general-background extension.

The scalar improvement is for Yukawa alone. The present bosonic nonlinear comparison still pays its global minimum-gap cost, so no improved complete fast-fiber heat theorem follows yet. The result keeps every fermion state and does not infer physical Gibbs weight, collision coverage, or a thermal limit from its separated-pair example.

The weighted Yukawa batch was committed as 0632566.

### Adaptive Gaussian trial-class entropy

[adaptive-gaussian-entropy.md](adaptive-gaussian-entropy.md) proves a restriction of a broad but explicit variational class. For arbitrary regular commuting root directions, independent pure root Gaussians of precisions \(\sigma_{ab}\), and any normal-coordinate-independent fermion density, the exact quartic expectation has path coefficients between 56 and 57. With \(A=N^{-2}\sum_{a<b}\sigma_{ab}^{-1}\), this gives \(\langle V_4\rangle/N^2\ge28A^2\). The complete root quadratic and background fermion expectation is \(4(\sigma-\omega)^2/\sigma+\omega q\), which dominates \(\sigma q/4\). Thus frequency adaptation cannot remove the reciprocal-precision quartic cost without paying oscillator mismatch.

Finite-dimensional Gibbs variation then gives

\[
\frac{S}{N^2}\le\frac{8(N-1)\log2}{N^2}
+\frac{16}{\sqrt e\,28^{1/4}}u^{3/4},
\]

with a further explicit constant improvement from joint optimization. The frozen theorem permits arbitrary rootwise thermal Gaussian boson occupations as well, with a different constant and the same exponent. It does not allow coordinate-dependent fermion factors or general boson correlations.

The actual-singlet corollary uses the exact single-matrix Vandermonde isometry, a common longitudinal envelope, pure conditional transverse Gaussians, centered independent Cartan Gaussians, and pointwise isometric torus-fixed fermion labels. The full longitudinal kinetic is nonnegative; the remaining Cartan quartic terms have zero interference after centering and positive square. The original regulated Hamiltonian therefore dominates the same averaged frozen energy, while the label entropy is preserved exactly. This proves the same entropy inequality for that specified actual singlet family. The older Gaussian block family lies in its form-domain closure after internal-wall cutoffs, because its flattened envelope contains the internal Vandermondes. The momentum-correlated block family does not satisfy the boson–fermion independence hypothesis.

The root read the complete source and [independent audit](adaptive-gaussian-review.md), checking the path and backtracking Wick factors, oscillator mismatch, entropy optimization, exact singlet isometry, and collision-wall approximation. A separate reviewer independently checked the frozen coefficients. Raw-byte validation caught escaped-LaTeX control characters in the source, review, and root journal additions; these were repaired before final validation. This result rules out the target entropy exponent only within the stated trial class. It is not a matching BFSS spectral upper bound and does not resolve any prescribed thermal limit.

The adaptive Gaussian batch was committed as 6e627ef.

### Rank route and remaining comparison

The rank branch examined actual compression fluctuations, soft Gauss recovery, and small physical bosonic displacements followed by singlet projection. None supplied an actual bound on the missing BFSS rank defect. A representation heat-kernel factor can control group entropy, but does not control the low-Casimir charged multiplicity excess. The displacement proposal still lacks both a quantitative singlet observability estimate and energy control conditioned on projection. No additional generic reduction was promoted to a research result or canonical theorem.

For the collision route, the current physical normal form is stronger than a frozen quadratic model: it keeps the exact horizontal dynamics and the complete fast interaction. Its outstanding issue is the horizontal internal kinetic comparison, including the real Jacobian drift. Coarse ellipticity may be useful for a bounded-internal local trace with a larger scalar cost; preserving sharp internal cancellation requires a more structured argument. The small mixed-shape kinetic loss cannot be paired with a scalarized internal fermion norm without checking rank dependence. No such unproved absorption is used in the committed theorem.

### Continuation outcome

This continuation is **progress**. Six natural research commits establish the global regular normal cone and its IMS cutoff; an improved actual correlated-block spectral lower bound; true noncommuting-block normal geometry and a physical two-block form lift; full nonlinear multi-block fiber and canonical internal-stability bounds; a fermion-excitation-assisted weighted Yukawa estimate; and an entropy upper bound within a specified adaptive Gaussian singlet trial class. Every source has a durable independent audit and a complete root reading.

Final validation checks all 117 Markdown files, 909 local links, 127 heading links, paired mathematical delimiters, unique equation tags within each file, raw control bytes, and trailing whitespace. The delimiter check distinguishes a TeX line break with optional spacing from a Markdown display opener. The resulting checks and git whitespace validation pass. These document checks supplement the analytic audits; they are not numerical validation of the BFSS thermal limits.

The completion table remains negative for every required full thermal-limit step. The prescribed complete rank sequence, finite mass removal of its energy, and exact low-temperature exponent and coefficient are unproved. No rigorous negation of the complete proposition has been obtained. The goal remains active.

The next upper-bound task is to compare the actual block-horizontal dynamics with a useful internal form, then combine controlled collision branches and the globally injective regular cone in a complete localization. A weighted bosonic nonlinear estimate would also be needed before the new weighted Yukawa cost improves a full fast-fiber bound. On the rank route, the physical charged-sector and compression/projection defects remain open. On the spectral route, the improved correlated gluing is available, while the Gaussian entropy restriction identifies why a different internal entropy–energy mechanism is needed to reach the target scale.

## Continuation 9 — actual block heat and weighted geometry

The root read the complete entry and problem again, checked the repository instructions and current worktree, and resumed from clean commit 295b6d0. The preceding continuation was progress: six research batches and one outcome audit changed the authoritative state. The full thermal-limit objective remains active. This continuation separated a coarse actual bounded-internal heat theorem from the stronger unresolved internal-cancellation comparison, while independently pursuing weighted normal geometry, more general entropy-bearing trial classes, and physical rank-recovery mechanisms.

### Actual bounded-internal block heat

[block-normal-heat.md](block-normal-heat.md) proves an actual full singlet Dirichlet heat bound on a selected embedded block branch with an injective adapted normal map. Its conditions are \(r\ge2\), \(S_{ps}\ge r^2\), internal operator amplitude \(M\le r/100\), and normal amplitude below \(r/(64\sqrt2)\). These conditions have no inverse power of the scalar mass. The complete nonlinear fiber comparison retains its positive fast excitation; the residual internal quartic remains nonnegative, and the full internal Yukawa term is bounded below by \(-72Md\). Thus no unchanged internal BFSS kinetic coefficient is assumed.

The horizontal Jacobian calculation extends to noncommuting intertwiners by a parallel orbit frame. If \(\mathcal L_BK=U\) and \(U^*U'=0\), then \(K'=-\mathcal L_B^+\mathcal L'_HK\) and \(U'=(1-UU^*)\mathcal L'_HK\). These formulas control the entire internal derivative functional without a tangent-dimension factor. Together with orbital equivariance, they retain the unitary-connection kinetic coefficient \(1/(8N)\). The total scalar shift is \(d(72M+2076/r^2)\), and it is bounded even on an unbounded center domain.

The quotient density has a favorable sign beyond commuting backgrounds. For a block pair, \(J_0\) contributes \(\det_{\mathbb C}S\). The map \(\Phi(X)=1\otimes\operatorname{Tr}_pX+(\operatorname{Tr}_sX)\otimes1\) is positive as an operator on Hilbert–Schmidt space and commutes with each intertwiner commutator. With \(R=S^{-1}\), its commutator identity bounds the negative log-determinant Hessian by \(4(n_p+n_s)\operatorname{Tr}R\), while the full nine-component positive Laplacian term is \(18(n_p+n_s)\operatorname{Tr}R\). Hence \(\Delta\log J_0\ge14\sum_{p<s}(n_p+n_s)\operatorname{Tr}S_{ps}^{-1}>0\). Complete positivity alone would not justify this argument; the stronger Hilbert–Schmidt positivity is explicit.

Parallel finite-Hermite bundles, the full oscillator/Clifford trace, Feynman–Kac and Schatten Hölder give the actual bundle trace comparison. Only afterward is the scalar base domain enlarged. Its internal ball volumes cost at most \(e^{9N^2/(2e)}(4\sqrt{e/3}M/\sqrt\beta)^{9\sum_p(n_p^2-1)}\), with no \(N^2\log N\) loss even for unequal ranks. All remaining internal and center fermions are retained. The sole mass factor is \([2\sinh(\beta m/4)]^{-9(k-1)}\), so it vanishes in the normalized logarithm when rank is taken first at fixed mass.

The root read the complete source and [independent audit](block-normal-heat-review.md), rederived the parallel-frame estimate, quotient determinant positivity, all mode counts, scalar volume, and coefficient 2076. The proof controls the physical horizontal metric and real drift; it is not an identification with the earlier canonical internal model. Its local domain still assumes a chosen embedded branch and normal-map injectivity. Large internal amplitudes, a complete collision cover, and global localization remain unresolved.

### Weighted complete normal heat

[weighted-normal-quartic.md](weighted-normal-quartic.md) replaces the old minimum-gap scalar in the all-state Gaussian transport estimate by the exact weighted moment \(\mathcal B=2\mathbb E_\mu V_4\). Its path formula gives \(\mathcal B\le57(4N)^{-1}\sum_a(\sum_{b\ne a}\omega_{ab}^{-1})^2\le(57/2)S_2\). On the same small cone, nonlinear completion and the weighted Yukawa bound retain \(N_b/4+7F_{\rm exc}/8\) with scalar cost \(\mathcal B+32768S_2\). The proof controls every state on the Dirichlet fiber; no Gaussian expectation is used as an operator inequality by itself.

[weighted-normal-geometry.md](weighted-normal-geometry.md) lifts the improvement to the actual physical tube. If \(\Lambda\) is the norm of the inverse-square weighted graph Laplacian, the exact color Casimir contraction gives \(\|S_Z\|_{\rm HS}^2\le4\Lambda\|Z\|^2\). The full mixed and orbit curvature costs are bounded by \(4(N+16)S_2\). Parallel Cartan frames and orbital equivariance bound the weighted horizontal drift by \(N\Lambda^2\rho^2/5\). Since \(\Lambda\le2r_*\), \(\Lambda\rho^2\le N\), and \(S_2\le Nr_*/2\), the geometric scalar is below \(10Nr_*\), while the complete fiber-plus-geometry cost is at most \(16409Nr_*\).

The actual singlet Dirichlet heat theorem follows through parallel finite-Hermite bundles and the full connection trace comparison. On an injective cone with \(r_*\le R_2\) and weighted fermion row \(\kappa\le2^{-18}\),

\[
Z^D_{\Omega,N,m}(\beta)
\le e^{16409\beta NR_2+512NR_2/\beta^2}
256^{N-1}[2\sinh(\beta m/4)]^{-9(N-1)}.
\]

The oscillator logarithm is bounded by \(1024S_2/\beta^2\), and the remaining mass factor has only \(9(N-1)\) scalar dimensions. Full-dimensional separated-pair regions satisfy these conditions uniformly in rank; exact collinearity is not imposed. The smaller global cone supplies injectivity automatically. For \(R_2=o(N)\), the normalized local heat upper bound is zero at each fixed positive mass and temperature, without asserting a matching limit or a Gibbs-probability conclusion from the local trace alone.

The root read both complete proofs and the [quartic audit](weighted-normal-quartic-review.md), independently rederived the weighted Casimir, mixed curvature, moving-frame derivative, and all constants, and wrote the [geometric audit](weighted-normal-geometry-review.md). The weighted improvement closes the previously separate bosonic and geometric costs on this stated regular region. The cone width, fermion-row condition, collision cover, and complete global upper bound remain explicit limitations.

### Actual Gibbs probability on the weighted tube

[weighted-tube-gibbs-localization.md](weighted-tube-gibbs-localization.md) constructs a globally Lipschitz, gauge-invariant IMS partition inside the established globally injective normal cone. Its cutoff controls the normal amplitude ratio, inverse-square row maximum \(r_*\), and weighted fermion parameter \(\kappa\). The positive-sum derivative estimate \(|\nabla_X\kappa|\le6\sqrt2\sqrt{r_*}\kappa\) makes the cutoff gradient \(O(\sqrt L)\), so the actual kinetic localization error is \(O(L/N)\). The source proves the Dirichlet mapping property by positive-part truncation and core approximation, including moving cutoff boundaries.

For the actual Gibbs state and localized probability \(p=\operatorname{Tr}(\varrho\chi_1^2)\), the direct-sum isometry and binary pinching give finite localized entropy. Gibbs variational and IMS prove \(pG\le h(p)+\beta\delta\), where \(G=\log Z-\log Z_\Omega\). The root's binary-entropy refinement gives \(p\le2[\beta\delta+\log(1+e^{-G/2})]/G\). The actual weighted heat bound is subextensive when \(L_N=o(N)\), while the correlated-block pressure lower envelope is positive at sufficiently small fixed mass. Thus the specified inner region has actual Gibbs probability \(O_\beta(L_N/N^3)\), including \(O_\beta(N^{-3})\) at fixed \(L\). The rank threshold can depend on mass; no joint limit is asserted.

A simpler comparison is stated first in assessing the qualitative result. On the larger region \(X\in\Omega_*\), \(r_*(\pi(X))\le L\), rowwise Cauchy–Schwarz gives \(|X|^2\ge(N-1)^2/(2L)\). Since \(H_{N,m}\ge Nm^2|X|^2/2\), Markov gives probability at most \(4NE_{N,m}(1/\beta)L/[m^2(N-1)^2]\). The rank-uniform fixed-mass energy bound therefore excludes this larger region for every fixed positive mass and \(L_N=o(N)\), without the fermion-row condition. The entropy argument improves the rate under stronger hypotheses; it is not presented as a new qualitative exclusion unavailable from the regulator.

The root read the complete source and [independent review](weighted-tube-gibbs-localization-review.md), rederived the cutoff derivatives, pinching/variational inequality, and mass moment bound, and supplied the final binary-entropy sharpening. The independent reviewer checked that refinement separately. Both estimates concern original singlet Gibbs position observables; neither a local trace alone nor an inference about the complementary phase is used.

### Complete slow entropy and non-Gaussian root clusters

[slow-gaussian-entropy.md](slow-gaussian-entropy.md) extends the adaptive Gaussian trial-class obstruction to arbitrary quantum slow-coordinate density matrices and arbitrary slow–fermion entanglement. The shared pure conditional transverse Gaussian field remains, but a common slow envelope and fixed conditional fermion spectrum are no longer required. Reality and normalization remove the Berry cross term, leaving the original slow kinetic coefficient and a nonnegative derivative metric. The actual pulled-back form retains the \((N-1)\)-dimensional oscillator. Its complete comparison heat trace has leading logarithm \(256N^2/(7e^2\beta^3)\), yielding ordered entropy density at most \(16u^{3/4}/(3^{3/4}7^{1/4}\sqrt e)\). The slow marginal itself has entropy \(O_{m,u}(N\log N)\), so it contributes no planar entropy at fixed mass.

[root-cluster-entropy.md](root-cluster-entropy.md) replaces Gaussian profiles by arbitrary real torus-invariant pure wavefunctions on independent clusters of root edges. Roots inside a cluster may be entangled. For the kinetic expectation \(t_e\) of sixteen real coordinates of one root, uncertainty gives complex covariance \(C_e\ge I_8/(8Nt_e)\) and quadratic-plus-fermion energy at least \(t_e\widehat n_e^F/16\). Distinct-cluster root paths have exterior-product expectation at least \(56/(64N^2t_et_f)\). A simple four-cycle has no proper nonempty zero-weight edge subset, so torus invariance makes every clean path orthogonal to every different path with the same output. The whole remaining dirty-path squared norm stays nonnegative; no unjustified Gaussian factorization or discarded indefinite cross term is used.

Writing \(W_N=\sum_{\mathcal C,a}d_{\mathcal C}(a)(d_{\mathcal C}(a)-1)\) and \(r_e=\min(t_e^{-1},L)\), the physical quartic expectation divided by \(N^2\) is bounded below by \(7A_L^2/4-7LA_L/(8N)-7L^2W_N/(16N^3)\). The exact positive quartic is retained in the comparison operator. The truncation is used only for its heat trace, with \(L=e\beta\log2/16\), yielding leading pressure constant \(65536/(7e^2)\) and an explicit finite-rank dirty-path correction.

For a prescribed budget \(W_N\le w_N=o(N^3)\), the actual trial entropy is therefore at most \(64u^{3/4}/(3^{3/4}7^{1/4}\sqrt e)\) after rank then mass limits. A maximum within-cluster color degree \(o(N)\) suffices. The per-rank supremum explicitly fixes the budget; merely requiring an unspecified asymptotic property of each chosen maximizer would be vacuous. If \(\limsup w_N/N^3\le w\), a further optimization gives the quantitative addition \(8\log2\sqrt w\). These results still concern a shared pure bosonic field independent of the transverse fermion values, not the full BFSS spectrum.

The root read both complete sources and their [Gaussian audit](slow-gaussian-review.md) and [cluster audit](root-cluster-review.md). Independent checks included the uncertainty normalization, complex covariance wedge formula, four-cycle character cancellation, physical form closure, complete heat trace, arbitrary-density entropy, and the final path-budget corollary. The general commuting-fiber quartic observation is explicitly distinguished from a full energy comparison, since a non-Gaussian cluster can have a nonzero cubic background expectation there.

### Internal covariant kinetic coefficient

[two-block-covariant-kinetic.md](two-block-covariant-kinetic.md) uses singlet information before estimating the physical horizontal metric. In a two-block branch, the shape matrix is exactly off diagonal and \((1-S_Y)^{-2}\ge\operatorname{diag}(1,-1/2)\). The orbit normal connection vanishes because a commutator of two cross-block matrices is block diagonal. Its remaining singlet derivative is the full fermionic Gauss generator, whose Casimir costs at most \(6d/r^2\). This retains the internal covariant kinetic coefficient one rather than minimizing over arbitrary orbit covectors.

The source computes the full connection-horizontal Jacobian Laplacian, including the normal vector's parallel motion, and obtains \(\Delta_{\rm block}^h\log J\ge-N^3/r^2\). Flattening the base and fiber densities together and integrating by parts keeps the whole positive gradient square. The resulting actual local comparison has scalar cost \(500d/r^2\), internal-potential deficit \(2(1+2\sqrt2)V_{\rm int}/r^3\), and retains \(H_{\rm int}^{\nabla}+N_b/2+F_{\rm exc}\), center kinetic energy, and the full regulator. A valid weaker orbit-volume bound is used in its displayed constant; the new positive full-base log-Laplacian can improve that constant but is not needed.

The internal supercharge square has a normal-connection curvature term. Its color contraction is controlled by the adjoint Clifford representation coupled to the fundamental representation, giving a rank factor rather than a color-dimension factor. Under explicit within-pair frequency assumptions, its two-sided form bound is \(36\sqrt2\,N_b/r^3+288d/r^2\). Thus the covariant internal Hamiltonian has a controlled lower bound; its positivity is not assumed. The actual form statement and its closure are local to relatively compact base subpatches. They do not identify a covariant internal heat trace with a canonical product, where matrix-valued internal fermion potentials prevent an unproved scalar diamagnetic step.

[block-horizontal-fermion.md](block-horizontal-fermion.md) separately proves generic all-block identities. The exact internal Schur symbol is \((1+BB^*)^{-1}\), while a stronger indefinite metric inequality retains the internal covector with coefficient one at the price of the orbit covector. The traced mixed supercharge has no derivatives of its coframe \(R\), and \(\|F_R-F\|\le72a_A\|R-I\|_1\). For the positive Schur coframe this is at most \(72Na_A|Y|^2/r^2\), with a rank-uniform oscillator absorption bound. Its separate kinetic square explicitly includes the coframe derivative and normal-curvature remainders. For three or more blocks, the orbital covector includes a bosonic fast angular operator; the note does not discard it.

The root read both complete sources and the complete [combined independent audit](two-block-covariant-review.md), rederived the singular-value metric inequality, Casimir and curvature factors, Jacobian constants, mixed-supercharge normalization, nuclear estimate, and variable-frame scalar terms. Specialist reviewers independently checked both the geometric and Clifford calculations. These results improve the actual internal form comparison while preserving the remaining canonical heat-factorization and global localization gaps.

### Integrated spin-map positivity mechanism

[integrated-spin-map-obstruction.md](integrated-spin-map-obstruction.md) tests the actual bosonic partial thermal trace in the natural \(\Gamma^9\) identification \(\mathcal F=\operatorname{End}(S)\). The CAR representation and the original Yukawa sign give \(B_{9,a}=-(L_{Q_a}+R_{Q_a})\), while the fermion gauge action is conjugation. The right-multiplication reversal is included explicitly. A quadratic Clifford Choi block has an exact eigenvector \(\operatorname{upper}(I_d\otimes E_j)\) with eigenvalue \(-4N\).

At fixed \(N,\beta\), the normalized oscillator-loop expansion of the complete boson-integrated operator is

\[
K_m(e)=I+m^{-2}\left[\frac{\beta}{2N}\sum_{I,a}B_{I,a}^2-9\beta d I\right]+O_{N,\beta}(m^{-3}).
\]

Wick pairing controls the averaged pure Dyson remainder by \(O(m^{-4})\); parity of the scalar quartic improves the mixed remainder to \(O(m^{-3})\). Normalized Choi reshuffling preserves the needed operator-norm control. The unit witness is orthogonal to the identity-map Choi vector, so its expectation is \(-2\beta/m^2+O_{N,\beta}(m^{-3})\). Its reality follows from the trace of two selfadjoint superoperators, without assuming that the map preserves Hermitian matrices. Complete positivity therefore fails at sufficiently large mass for every fixed \(N,\beta\).

The root read the entire source and [independent audit](integrated-spin-map-review.md), checked the Clifford factors, quartic moment, loop covariance, mixed remainder, exterior-square sign, eigenvalue, and Choi normalization. This is an integrated physical-operator obstruction to one specified positivity mechanism. It is not scalar heat-character negativity, a sign-cost lower bound, a rank-uniform large-mass threshold, or a small-mass result. The exhibited flavor-current witness is invisible to the gauge-character vectors. The physical rank-recovery gaps remain open.

An external primary-source check also found a concrete mismatch in a recent matrix-control limit theorem. Theorem 2.1 of [Gangbo–Jekel–Nam–Palmer, arXiv:2511.22804v1](https://arxiv.org/html/2511.22804v1) assumes conditions A, B and C; its [Assumption B](https://arxiv.org/html/2511.22804v1) requires conditional-expectation monotonicity of the costs. The root opened and checked those exact assumptions. For the normalized-trace BFSS bosonic cost \(v_m(X)=\frac14\sum_{I,J}\tau|[X_I,X_J]|^2+\frac{m^2}{2}\sum_I\tau X_I^2\), take \(X_1=a\sigma_x\otimes P_0\), \(X_2=a\sigma_z\otimes P_1\), all other components zero, and \(E=\mathrm{id}\otimes\mathrm{tr}_2\). The original pair commutes, but direct calculation gives \(v_m(EX)-v_m(X)=a^4/8-m^2a^2/4>0\) for \(a>\sqrt2m\). Thus this cost violates the needed monotonicity for every mass. This checks failure of a proposed theorem application; it does not disprove a BFSS rank limit.

### Mixed bosonic cluster entropy

[mixed-cluster-entropy.md](mixed-cluster-entropy.md) removes the shared-pure-field restriction in a complementary class with slow-independent cluster densities. Each root cluster may carry an arbitrary non-Gaussian mixed state and arbitrary internal quantum correlations, supported on the torus-fixed Hilbert subspace. The cluster factors are independent of one another and of an arbitrary slow–fermion density. This exact support condition, stronger than invariance of a mixed density, makes the spectral-coordinate lift a full singlet isometry. The theorem includes the resulting bosonic entropy and explicitly retains physical form-domain and moment hypotheses.

For root kinetic and position moments \(t_e,s_e\), put \(k_e=\sqrt{t_es_e}/4\ge1\) and \(r_e=k_e/t_e\). The unshifted root energy satisfies \(\varepsilon_er_e\ge\max(k_e-k_e^{-1},k_eq_e^F/16)\). Oscillator entropy and fermion subadditivity give \(S(\rho_e)+S(\rho_{F,e})\le16(2+\sqrt2)\sqrt{\varepsilon_er_e}\). The covariance argument uses two asymmetric lower bounds before averaging; it does not assert an isotropic lower covariance in terms of \(r_e\). Each clean path then contributes at least \(14r_er_f/N^2\) before the potential coefficient.

At each color, remove the incident cluster with largest total \(r_e\) weight. The remaining total root weight is at most \(N\sqrt Q/(2\sqrt7)\), while the union of removed roots has size at most \(A_N=\min\{\binom N2,N+\sqrt{NW_N}\}\). Cauchy–Schwarz and \(X+Q\le E\) bound the nonexceptional entropy by \(16(2+\sqrt2)\sqrt N\,E^{3/4}/189^{1/4}\). The retained regulator bounds total position and kinetic moments, hence \(\sum_ek_e=O_{u,m}(N^2)\) at \(E\le N^2u\). Concavity bounds the exceptional boson entropy by \(O(A_N[1+\log(1+O_{u,m}(N^2)/A_N)])=o(N^2)\) when \(W_N=o(N^3)\). This uses the aggregate moment bound, not an invalid bounded-entropy assumption for individual bosonic roots, and needs no stronger logarithmic budget.

Slow and Cartan-fermion entropy contribute only \(O_{u,m}(N\log N)\). Thus the complete trial entropy has ordered upper bound \([16(2+\sqrt2)/189^{1/4}]u^{3/4}\), uniformly under a prescribed \(W_N\le w_N=o(N^3)\) budget. Arbitrary slow-dependent mixed cluster fields and transverse boson–fermion correlations remain outside this theorem. The root read the complete source and [independent audit](mixed-cluster-review.md), checked the oscillator entropy normalization, anisotropic covariance step, weighted deletion, exceptional count, aggregate moment, constant and limit order. A separate reviewer independently checked the full mixed-state mechanism. The earlier temporary mixed-root filename was moved to this cluster source, with no discarded unique result.

### Continuation outcome and audit

This continuation is **progress**. Seven natural research commits, from d01a821 through 6beda98, establish the actual bounded-internal block heat theorem with mass-independent separation; weighted complete normal heat; actual Gibbs probability localization; complete slow and non-Gaussian pure-cluster entropy bounds; the original-coefficient two-block covariant kinetic comparison; a scoped integrated spin-map obstruction; and a mixed bosonic cluster entropy theorem. Every new mathematical source has a durable independent audit and a complete root reading. The authoritative status now distinguishes the stronger mass-based qualitative probability exclusion from the sharper entropy-based rate.

The completion audit remains negative. The fixed-mass full-rank sequence is not proved to converge; charged-sector recovery and compression/projection losses still need control. The local upper bounds do not provide a complete collision cover or a canonical internal heat-trace comparison, and the global thermal energy estimate still grows logarithmically as mass vanishes. The expanded trial-class obstructions do not give an unrestricted spectral upper bound or a stronger entropy lower bound. The prescribed \(14/5\) law and exact coefficient are neither proved nor rigorously disproved.

The next physical upper-bound task is now more precise: use the retained two-block covariant form and its controlled curvature without silently replacing its heat trace by a canonical product, then obtain a compatible multiblock comparison and complete localization. The coarse bounded-internal heat theorem already handles a genuine local region; its internal-amplitude cost explains why it alone cannot close the global estimate. On the spectral route, a new entropy-producing construction must overcome the explicit independence and path-budget restrictions, rather than merely add slow mixtures or independent non-Gaussian root profiles. The integrated-map and conditional-expectation calculations exclude specific proposed mechanisms only; neither is used as a target counterexample.

Final document verification covered all 136 Markdown files, 1074 local links, and 154 linked heading anchors. Raw control bytes, trailing whitespace, unescaped display and inline delimiters, per-file equation-tag uniqueness, local targets and anchors all passed, as did the Git whitespace check. The validation distinguishes TeX row spacing such as \(\verb|\\[5pt]|\) from a display opener. All research changes remain inside this unit, and the seven research batches left no uncommitted work before this final audit update. The goal remains active.

## Continuation 10 — canonical connection and global Gibbs structure

The root reread the complete entry, problem, repository instructions, and current authoritative journal, and resumed from clean commit 67b7dab. The previous turn was progress: seven research batches and a final audit had been committed, with every new source independently reviewed. The full research goal remains unchanged. This continuation prioritizes a genuine canonical internal comparison from the two-block covariant form, actual global Gibbs reductions, fixed-mass rank convergence mechanisms, and low-energy correlation or entropy constructions that exceed the established trial restrictions.

### Fragmented block Gibbs reduction

[fragmented-block-gibbs.md](fragmented-block-gibbs.md) refines the actual bounded-internal heat theorem before its uniform rank enlargements. For \(x_p=n_p/N\le\eta\le e^{-1}\), the identities \(\sum_px_p^2\le\eta\) and \(\sum_px_p^2\log(1/x_p)\le\eta\log(1/\eta)\) retain the internal Yukawa, fermion and scalar-volume costs at order \(\eta N^2[1+\log(1/\eta)]\). The remaining cross cost tends to zero as the fixed interblock gap tends to infinity. Given the positive full pressure floor at a fixed temperature, first choose a sufficiently large mass-independent gap, then a sufficiently small fixed positive maximal block fraction \(\eta\). Every such admissible tube has a strict planar pressure deficit.

A physical-distance construction localizes any finite family with \(\log K_N=O(N\log N)\). For a fixed ordinary Hilbert–Schmidt collar \(a\), normalize the powers \(f_j^\ell\), with \(\ell=\max(1,\lceil\log K_N/2\rceil)\), inside a sine/cosine partition. Its exact IMS bound is \([\pi^2+4e^2\ell^2]/(2Na^2)=O(N\log^2N)=o(N^2)\), without an overlap multiplicity. Positive-part truncations prove each required Dirichlet mapping. The binary entropy localization keeps all coherences among local labels, whose comparison heat trace is the sum of the separate tube traces.

The resulting actual Gibbs probability of the inner-collar union is \(O(\log^2N/N)\), with a mass-independent rate constant and a rank threshold that can depend on fixed mass. The same IMS isometry, now using the actual complement Dirichlet operator, gives \(0\le\log Z-\log Z_{\rm comp}\le\beta\delta+O(e^{-cN^2})=o(N^2)\). Thus full and complement rank pressure upper and lower envelopes agree before taking outer mass envelopes. No trace bound for the overlapping union or prior concentration in that union is assumed.

The root read the full proof and [independent audit](fragmented-block-gibbs-review.md), rederived the partition-sensitive constants, normalized-distance derivative, grouped entropy, form-domain passage, and heat subtraction. The geometric family still requires its stated branches, injective normal maps, bounded internal amplitudes, collar and label count. Its complement includes every uncovered configuration; it is not identified with a large-block phase, and the one-temperature pressure comparison is not used as an energy comparison.

### Fixed-mass radial core

[radial-core-reduction.md](radial-core-reduction.md) proves an actual full-singlet reduction at every fixed positive mass, without replacing its interactions or fermions. Matrix Feynman–Kac norm domination follows from \(V+M+F\ge Nm^2R^2/4-32d/m^2\). Comparing the resulting Gaussian diagonal tail with a genuine singlet trial lower bound gives \(\Pr(R^2\ge KN)\le\exp[dC_0-qKN^2/2]\). A single \(K\) on an enlarged compact inverse-temperature interval makes this at most \(e^{-\gamma N^2}\), with any prescribed \(\gamma>0\). The same bound holds for the relative exterior Dirichlet trace, by a separate killed-kernel argument.

The radial cosine/sine partition has operator IMS error \(O(N^{-2})\), but its expectation is \(O(N^{-2}e^{-\gamma N^2})\), since its derivatives are supported in the tail. Binary entropy localization therefore improves the coarse min–max estimate to \(\log(Z/Z_{\rm core})=O(N^2e^{-\gamma N^2})\) on the actual ball \(R^2<2KN\). Zero extension preserves the Dirichlet form energy, giving \(D(\rho_{\rm core}\|\rho)=\log(Z/Z_{\rm core})\) and a trace-norm error \(O(Ne^{-\gamma N^2/2})\). A separate full spectral Chernoff bound gives \(\operatorname{Var}(H)=O(N^4)\). Convex secants with step \(N^{-1}e^{-\gamma N^2/2}\) then give the same exponentially small error for normalized thermal energy, with the core domain fixed throughout the interval.

The root read the complete final source and [independent review](radial-core-review.md), independently checked matrix domination, the fermion dimension, Gaussian normalization, physical projection, both Dirichlet mappings, entropy localization, relative entropy, and the unbounded-energy comparison. The new bound also excludes the globally injective regular region \(r_*=o(N)\) faster than every \(e^{-aN^2}\) at fixed mass. The radius constant remains mass dependent, and Hilbert–Schmidt radius control is not a rank-independent operator-norm bound or proof of the remaining rank limit.

### Canonical internal two-block heat

[two-block-canonical-connection.md](two-block-canonical-connection.md) closes the actual local two-block covariant-to-canonical form gap. Radial Kato transport in the internal coordinates has operator-tuple norm below two. Its curvature formula uses the slot \(A\), not \(tA\), and the radial weight \(t\). Color completeness gives \(\sum_i\omega_i^*\omega_i\le144Na^2/\rho^4\); the full internal-tangent row on the physical cone is bounded by \(90aa_Y/r_0^2\). These estimates keep their rank factors through radial transport.

The exact angular identity \(B_i^*B_i=M_i^*M_i-[M_i,q_i]+q_i^2\), with \(B_i=(\omega_i y)\cdot(\partial_y+N\Omega y)\), avoids paying a full fast vacuum energy. Clifford contraction controls the noncommuting angular cross term, giving the connection-only supercharge energy at most \((1/512+\rho^{-3})N_b+4d/\rho^2\). Comparing the complete internal supercharges coherently, then repairing the small internal quartic deficit, retains a quarter of the nonnegative canonical internal Hamiltonian and a quarter of the actual boson excitation. The scalar allowance is \(500+292+10=802\), in units \(d/\rho^2\). The amplitude cap is fixed over each internal domain; it is not differentiated as a configuration-dependent coefficient.

[two-block-canonical-heat.md](two-block-canonical-heat.md) lifts this form to the actual singlet Dirichlet trace. For center separation \(R\), internal cap \(M\le R/64\), \(r=R-6M\ge8\), and physical normal cap \(r/32\), the comparison retains full ordinary internal BFSS traces at \(\beta/4\), with ambient coupling \(1/N\). The remaining factors are \(e^{802\beta d/r^2}\), the relative-center trace \(256[2\sinh(\beta m/2)]^{-9}\), and the complete fast factor \([(1+e^{-\beta r/\sqrt2})/(1-e^{-\beta r/(4\sqrt2)})]^{16n_1n_2}\). No \(O(N^2M)\) scalar loss remains.

The heat proof first enlarges only the comparison form by zero extension, then applies Golden–Thompson in a positive sandwich. The center and internal operators differentiate complementary variables; their diagonal kernels are positive matrices. Unitary center transport bounds the center diagonal by a scalar oscillator kernel. A second trace inequality separates the fast multiplication operator from the intact canonical internal heat kernel. Thus the argument does not require a positive matrix-valued fermion path integrand. Orthogonally invariant Hermite cutoffs preserve the center connection and commute with internal derivatives; form-core approximation and successive base exhaustions justify the joint Friedrichs closure and unbounded center range.

The root read both complete sources and both durable [connection](two-block-canonical-connection-review.md) and [heat](two-block-canonical-heat-review.md) audits, independently rederived the radial row, annihilator completion, Clifford constant, coherent repair, positive diagonal-kernel product, partial fast trace and joint-form passage. Further kernel subreviews agreed. Ordinary internal traces still include charged sectors and have no established mass-uniform singlet comparison. The theorem remains local to the specified injective two-block branch; a multiblock recurrence, global cover, and full thermal energy bound do not follow.

### Actual Gibbs boson–fermion correlation

[gibbs-correlation-bound.md](gibbs-correlation-bound.md) proves an unrestricted finite-energy singlet correlation constraint. The all-time bosonic heat bound implies \(H_b\ge bN^2\) for one absolute \(b>0\). The exact fermionic color Ward identity, together with the full color-row bound \(60(N-1)\), gives \(|\langle F\rangle|\le60\sqrt{\langle C_F\rangle\langle r^2\rangle}\). This is a statement about fermionic color generators, not total Gauss generators annihilating physical states.

For the eight-species exterior-adjoint representation, every highest weight satisfies \(\lambda\le16\rho\) and \(|\lambda_i|\le8(N-1)\). Weyl's dimension formula, first enlarging its denominators to \(N\), gives \(\log\dim V_\lambda\ge(\log17)C_2(\lambda)/(144N)\). The exact physical singlet decomposition then forces \(I(B:F)\ge(\log17)\langle C_F\rangle/(72N)\), including densities coherent between sectors: either partial trace removes these coherences, while pinching the complete density only increases its entropy.

Consequently \(I/N^2\ge(\log17)y^2/(259200R)\), with \(y=|\langle F\rangle|/N^2\) and \(R=\langle r^2\rangle/N\). If \(u=\langle H\rangle/N^2<b\), the scalar bosonic floor and the actual positive regulator sharpen this to \((\log17)m^2(b-u)^2/(518400u)\). The rank-uniform vacuum estimate and a backward pressure secant show that the full Gibbs state has \(u\le b/2\) at every sufficiently small fixed positive mass followed by sufficiently large inverse temperature. It therefore has \(I(B:F)\ge(\log17)m^2bN^2/1036800\), uniformly in rank.

The root read the complete source and [independent audit](gibbs-correlation-review.md), rechecked the all-time input, fundamental and antifundamental insertion norms, Ward coefficient, representation dominance, coherent-sector entropy and thermal constants. A separate representation audit agreed. Entropies are finite by the regulated form-energy and bosonic heat bounds. This is actual Gibbs mutual information in the ambient tensor product; it is not a statement about gauge-restricted distillable entanglement. Its coefficient vanishes as mass vanishes and its sufficient temperature threshold depends on mass, so it does not supply the target ordered regime or a new low-energy entropy exponent.

### Positive pressure in the uncovered exterior

[bridged-complement-pressure.md](bridged-complement-pressure.md) gives a physical trace obstruction to discarding the complement of the present separated-block tubes. The open invariant region \(\mathcal U_N\) has all adjacent \(X_1\) eigenvalue gaps below one and every other matrix's operator norm below \(1/8\). For any proposed block split, pinching bounds the eight transverse intertwiner squares by \(1/2\). A full gap \(r\ge2\) would then force some adjacent eigenvalue gap of the block-diagonal \(B_1\) to be at least \(\sqrt{r^2-1/2}\). Weyl's inequality and \(\|Y_1\|\le r/8\) instead bound every such gap by \(1+r/4\), a contradiction. This covers arbitrary internal amplitudes, color subspaces and spatial rotations of the existing cone; it is not a failure of just one clustering algorithm.

The actual singlet construction places \(K\) fixed macroscopic Gaussian blocks at distance \(2R\), with sufficiently large fixed \(K\) for small internal operator norms, and fills each intervening half-integer grid with rank-one bridge blocks. The bridge count \((4R-1)(K-1)\) is fixed before the rank limit. Complete internal fermion-singlet labels retain entropy \(s_FN^2/K+o(N^2)\). Bridge-touching transverse Gaussian coordinates have one sufficiently large fixed precision, rather than the small bridge gaps; their whole rectangular operator norm has an exponentially small tail. A common conjugation-invariant transverse cutoff adds no bosonic angular derivative and preserves orthogonality, residual Gauss invariance and Yukawa parity.

The key new energy estimate is per bridge generator. Partial contraction against the fixed cross Slater factor and CAR give \(\langle Q_F(t)^2\rangle\le16N\), uniformly over arbitrary internal fermion labels and moving spectral bases. Gaussian differentiation similarly gives \(\|Q_B(t)b\|^2\le2\kappa N\). There are \(O(N)\) such generators and their orbit kinetic coefficient is \(O(N^{-1})\), so their total contribution is \(O(N)\). The complete arbitrary-precision quadratic and quartic Wick formulas include every triangle path; all bridge additions are also \(O(N)\). Macroscopic interfaces retain the \(O(N^2/R)\) bound.

At every fixed exterior normalized radius \(L_0\), choose the fixed \(R\) large enough for support outside \(R_{\rm HS}^2>NL_0^2\) and small interfaces, then choose the positive mass small enough for the center mass term, before taking \(N\to\infty\). The complete trial subspace lies in the actual Dirichlet form domain. Its uniform Rayleigh bound and min–max give ordered lower pressure at least \(\sup_{K\ge K_0}\{s_F/K-27\beta/(4K^{4/3})\}>0\). The absolute lower restriction \(K_0\) is kept in the statement. The construction establishes neither full-pressure equality nor a positive limiting normalized Gibbs probability.

The root read the complete source and [independent review](bridged-complement-review.md), checked geometric exclusion, bridge counting, transverse cutoff, individual charge contraction, exact quadratic and quartic coefficients, physical support, entropy and parameter order. Independent Hermitian-basis calculations checked the arbitrary-precision quartic formula for four mixed macro/singleton partitions, with relative residual below \(2.2\times10^{-14}\). This exterior result is compatible with fixed-mass radial tightness because its small-mass threshold depends on the fixed exterior radius. A complete upper bound must still treat this dense spectral bridge regime.

### Internal fermion path sign

[internal-fermion-path-obstruction.md](internal-fermion-path-obstruction.md) supplies an actual \(SU(2)\) internal Yukawa obstruction to one proposed pathwise proof. The physical one-particle controls are \(i\Gamma_I\otimes\mathfrak{so}(3)\). Clifford degrees zero through four span the full real spin matrix algebra. Their color brackets, together with degree-five/four duality from the nine-dimensional Clifford volume element, generate both real and imaginary copies of \(\mathfrak{so}(48,\mathbb R)\). Thus the generated real Lie algebra is the whole \(\mathfrak{so}(48,\mathbb C)\).

A finite conjugate-control product map has invertible derivative at the identity. The subgroup generated by the physical signed controls is therefore open in connected \(\operatorname{Spin}(48,\mathbb C)\), hence is the full group, not merely a dense subgroup. Its central element \(-1\) acts as \(-I\) on all \(2^{24}\) fermion states. A piecewise constant actual bosonic path therefore gives ordered fermion trace exactly \(-2^{24}\). Periodic convolution and a finite-dimensional Duhamel estimate produce bounded smooth periodic paths with strictly negative real trace at any prescribed positive period.

The root read the complete source and [independent audit](internal-fermion-path-review.md), recalculated every Clifford-grade bracket, real/imaginary sector, color span, finite-product argument and smoothing passage. A \(2+1\) \(SU(3)\) embedding has actual cross Gram matrix at least \((L-M)^2\), so a sufficiently large block-scalar separation places the bounded path in the permitted small internal-amplitude base. No actual normal holonomy is specified, and the complete \(SU(3)\) fermion trace is not identified with its internal factor. This rules out internal pathwise positivity but is compatible with the new two-stage positive diagonal-kernel heat proof.

### Continuation outcome and audit

This continuation is **progress**. Six natural research commits, 922d698 through 463b36b, establish a fragmented-tube Gibbs exclusion with pressure-preserving complement; an exponentially accurate actual fixed-mass radial core; canonical internal BFSS traces in a genuine two-block tube; an extensive actual Gibbs boson–fermion correlation bound; positive planar Dirichlet pressure in the dense spectral bridge complement; and a scoped internal fermion path-sign obstruction. Every new source was fully read by the root and has a durable independent audit. A separate final review checked all five new main status summaries; its only requested precision fix was to specify the integer restriction in the bridged-pressure supremum, which is now explicit.

The completion audit remains negative. Fixed-mass pressure and energy can now be localized to an actual bounded normalized-radius core with exponential error, but the core's full rank sequence has not been proved to converge. The local two-block canonical comparison gap is closed within its stated geometry. Its right-hand side still contains ordinary charged internal traces, and no complete multiblock or dense spectral bridge upper bound follows. The full energy upper estimate remains logarithmically divergent as mass vanishes. The Gibbs correlation theorem is at fixed mass followed by low temperature, with a mass-dependent coefficient and threshold; it does not control the prescribed opposite outer order. Neither the \(14/5\) law and its exact coefficient nor a rigorous disproof of the complete target has been obtained.

Additional vacuum-dressing and finite-cloud trial constructions were explored without a completed rank-uniform remainder and global coordinate argument. No stronger entropy exponent is claimed from those attempts. The successful correlation theorem instead constrains the actual Gibbs state. The path-sign obstruction is not used as a heat-comparison counterexample, since the positive diagonal-kernel proof explicitly avoids that assumption.

The next upper-bound task is to retain residual Gauss information while using the canonical internal comparison, quantify charged-sector recovery, and treat the dense spectral regime which the bridge theorem places outside the current tube family. Rank uniqueness can be investigated directly in the new physical radial core, but neither its finite radius nor the alternative finite oscillator truncation supplies that uniqueness. Any improved low-energy construction must still retain enough entropy under the complete interacting singlet form to distinguish the target exponent.

Final document verification covered all 150 Markdown files, 1199 local links, and 174 linked heading anchors. Control bytes, trailing whitespace, properly escaped display and inline math delimiters, per-file equation-tag uniqueness, local targets and anchors all passed, together with the Git whitespace check. The canonical status now distinguishes earlier scoped form records from the new actual two-block heat theorem and keeps the bridge, radial, correlation and limit-order restrictions explicit. Research changes remain inside this unit. The goal remains active.

## Continuation 11 — residual Gauss and bulk geometry

The root read the complete entry, problem, repository instructions, Markdown skill and current outcome audit, and resumed from clean dd20d1a. The previous continuation is classified as progress: six substantive research batches and a final audit changed the authoritative state, without claiming any of the target limits. The present tasks retain the original goal and prioritize actual residual Gauss information in the two-block comparison, dense spectral upper bounds, physical rank recovery, and a complete improvement of the regulated vacuum construction.

### Global Gibbs block irreducibility

[gibbs-block-irreducibility.md](gibbs-block-irreducibility.md) proves a new actual global probability estimate at fixed mass. The matrix heat comparison bounds every position event by \(e^{dA_{\beta,m}}\) times an isotropic Gaussian of variance \(1/(2Nq_{\beta,m})\). After radial restriction to \(R^2\le KN\), a Stiefel operator-norm net of size at most \((1+2/\delta)^{2Nn}\) covers every rank-\(n\) color projection. Its leakage \(\ell_P^2=\sum_I\|[P,X_I]\|_{\rm HS}^2\) is \(4R\)-Lipschitz in the underlying isometry. For a fixed projection, the Gaussian cross space has exactly \(18n(N-n)\) real coordinates.

Writing \(f=n/N\le1/2\), the small-ball suppression beats the net entropy with coefficient \(18f(1-f)-2f\ge7f\). Consequently, for every fixed \(0<\eta<1/2\) and every desired \(\gamma>0\), one can choose a fixed \(\varepsilon>0\) so that the existence of any projection of rank between \(\eta N\) and \((1-\eta)N\) with leakage at most \(\varepsilon\sqrt N\), or failure of the fixed radial core, has actual Gibbs probability at most \(2e^{-\gamma N^2}\). All constants are uniform on a compact positive inverse-temperature interval but retain their mass dependence. No tube geometry or prior concentration assumption is used.

For every Hermitian generator \(B\), coarea gives \(\int\ell_{\mathbf1_{(t,\infty)}(B)}^2dt\le R\sqrt{\mathcal E_X(B)}\). Thus on the good event, \(\mathcal E_X(B)\ge\varepsilon^4N(b_{N-k+1}-b_k)^2/K\), with \(k=\lceil\eta N\rceil\). A low-inertia generator is a scalar plus a matrix of rank at most \(2(k-1)\) plus an explicitly small operator-norm remainder. A Gaussian argument on the entire low-eigenvalue linear subspace of \(\mathcal L_X=\sum_I\operatorname{ad}_{X_I}^2\) then bounds its dimension below \(\varepsilon^4/K\) by \(512\eta N^2\). The resulting actual Gibbs expectation of the proportion of adjoint inertia eigenvalues below \(a\) tends to zero as \(a\downarrow0\) after the rank upper limit.

The root authored the probability and coarea proof, read the entire [independent audit](gibbs-block-irreducibility-review.md), and independently rederived the reviewer's Gaussian-subspace extension. Exact dimensions, projection-net entropy, chi-square scaling, finite-rank constants, event measurability, physical singlet domination and the ordered spectral-proportion statement pass. This is bulk geometric information only: the exceptional color subspace may depend on the generator, small-rank soft modes remain, and no common frame, smallest-eigenvalue bound or physical charge neutralization has been constructed.

### Complete bounded-transverse heat

[bridge-trace-control.md](bridge-trace-control.md) proves an actual upper trace bound on the whole cylinder \(\sum_{I>1}\operatorname{Tr}X_I^2<NL^2\), including arbitrary distinguished-matrix amplitude and all eigenvalue collisions. At each fixed rank, a smallest-gap cutoff has support volume \(O(\epsilon^3)\) and gradient-square cost \(O(\epsilon)\) on a compact smooth physical vector, so collision-free singlets form a core. The exact ordered spectral chart of \(X_1\), with its harmonic Vandermonde, retains flat base and transverse kinetic energy plus the complete positive boson–fermion angular square. Dropping that complete square is legitimate; no bosonic Gauss derivative is omitted from it.

The longitudinal fermion lower endpoint \(-8\sum_{a<b}\omega_{ab}\) cancels all sixteen real oscillator zero points per root. The resulting scalar transverse excitation operator is nonnegative even at arbitrarily small gaps. For any oscillator frequency vector, including zero frequencies, and any domain in a radius-\(R\) Euclidean ball, its Dirichlet heat trace is at most \(e^{NR^2/\beta}\). The proof inserts \(e^{N(R^2-|Y|^2)/\beta}\) in the shifted Mehler diagonal; each full one-coordinate weighted integral is \([(1-e^{-x})^2+(1-e^{-2x})/x]^{-1/2}\le1\). There is no dimension-dependent volume loss.

The remaining transverse Yukawa norm is at most \(4\sqrt2N^2L\). Finite spectral projections of the fixed bounded fiber's Dirichlet Laplacian commute with base derivatives and preserve its boundary condition. Fiber min–max, finite-bundle heat comparison, compact base exhaustion and the exact Galerkin form limit give the complete physical upper bound \(2^{8d}\exp[(4\sqrt2\beta L+L^2/\beta)N^2]Z_{\rm chamber}(\beta,m)\). The exact scalar chamber factor is \(Z_{\rm chamber}=e^{-\beta md/2}/\prod_{j=2}^N(1-e^{-j\beta m})\), obtained by antisymmetric oscillator extension and removing the center of mass.

The operator cylinder of width \(M\) is included at \(L=\sqrt8M\), so its planar heat exponent is at most \(8\log2+16\beta M+8M^2/\beta\), uniformly after rank then mass upper limits. At \(M=1/8\), the earlier positive bridge pressure and a backward convex secant also bound its actual Dirichlet energy upper envelope by \(2+16\log2/\beta+1/(2\beta^2)\). This controls the previously uncovered dense bridge regime without a normal cone, spectral gap or selected vacuum.

The root read all nineteen source equations and the complete [independent review](bridge-trace-control-review.md), independently checked the collision capacity, physical chamber domain, zero-point normalization, complete fermion norm, Mehler integral, Galerkin passage, exact chamber factor and energy constant. The full space is not covered by a fixed cylinder, and no actual full-space energy comparison follows merely from domain inclusion. Large transverse normalized radius and a compatible global localization remain open.

### Linear planar vacuum bound

[macrocloud-vacuum.md](macrocloud-vacuum.md) proves the actual singlet upper envelope \(g_+(m)\le Cm\), improving the previous \(O(m\log(1/m))\) rank-first estimate. The proof fixes an integer \(M\ge7\), places \(M^9\) balanced macroscopic blocks on a nine-dimensional grid with spacing \(M^5\), and uses internal precision \(2M^{-3}\). All sufficiently large ranks are included by floor/ceiling block sizes and subtraction of the weighted center mean. The block count remains fixed throughout each rank limit.

The [fixed-orbit tube theorem](fixed-orbit-tube.md) supplies a global injection, rather than only a local coordinate calculation. Blockwise polar reduction and normality give \(\|q+Y-p\|^2-\|Y\|^2\ge(1-6\sqrt2a(Y)/\rho)\|p-q\|^2\) for every point on the center orbit. The resulting exact Jacobian and orbit-volume factor give an actual singlet isometry. The Gaussian cutoff lies strictly inside that tube and preserves the original physical form domain.

The [complete normal-cloud energy](normal-cloud-energy.md) retains every internal and cross Wick contribution, all noncollinear rank-eight projectors, the fixed balanced fermion sea, and the positive regulator. The pure cross quartic is bounded by \(57N^2\mathsf A^2/8\). The [weighted geometric estimate](normal-cloud-geometry.md) bounds the complete additional kinetic energy by \(N^2(3\mathsf A^2+6f_*\mathsf A/w+13\mathsf B)+o(N^2)\), where \(\mathsf A=\max_i\sum_{j\ne i}f_j/r_{ij}\) and \(\mathsf B=\max_i\sum_{j\ne i}f_j/r_{ij}^2\). It includes the nonzero mean curvature of the fixed orbit, the horizontal Jacobian derivative, actual normal projection, and full bosonic and fermionic orbit charges. The operator-norm cutoff loses only an exponentially small Gaussian tail at fixed cloud parameters.

Nine-dimensional shell counting gives \(\mathsf A\le a_9M^{-6}\), \(\mathsf B\le b_9M^{-12}\), and center moment \(3M^{10}(M^2-1)/4\). Thus \(g_+(m)\le C_0M^{-12}+C_1m^2M^{12}\), with the explicit constants in the source. Choosing \(M=\lceil m^{-1/12}\rceil\) after the rank upper limit proves the new \(O(m)\) bound. The previous \(c_*m^2\) lower bound remains valid. No finite-rank uniform \(O(m)\) claim, thermal limit, or stronger entropy exponent follows.

The root read every source and both the [energy audit](normal-cloud-energy-review.md) and [complete audit](macrocloud-review.md), independently rederived the global tube inequality, weighted curvature and angular constants, all energy coefficients, grid powers, rank rounding and limit order. The root also read and ran [the finite geometry check](check-normal-cloud-geometry.py); all eight noncollinear and unequal-rank cases passed, with numerical residual below \(2.2\times10^{-14}\). The numerical checks confirm the finite normalization identities; the all-rank result is analytic.

### Residual Gauss heat comparison

[two-block-gauss-heat.md](two-block-gauss-heat.md) closes the local residual-projection gap in the canonical two-block theorem. On a selected injective branch with center distance at least \(R\), internal amplitude \(M\le R/64\), \(r=R-6M\ge16\), and physical normal amplitude \(a_Y<r/4096\), an exact equivariant dressing gives

\[
\widehat H_{\rm tube}\ge T_C^{\rm dressed}+M_m(C)
+\frac18H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}-\frac{56000d}{r^2}.
\]

The complete reference vacuum is trivial under \(H=S(U(n_1)\times U(n_2))\), including its relative central action. All fast excitation sectors and canonical internal charged states remain in the comparison.

The [fermion dressing](block-fermion-dressing.md) uses the principal rotation of the two sign matrices. Two common-conjugation Fourier filters transfer the bare color–Clifford contraction to the derivative of the many-body rotation, giving a scalar allowance \(110000d/r_0^2\) on every fast state. The normal-ordering determinant character cancels the filled eight-band determinant, and the excitation Casimir satisfies \(C_{H,\rm f}\le17N\mathsf n_{\rm ex}\). The proof does not assume that the many-body unitary is close to the identity.

The [actual Hessian derivative](two-block-squeeze-derivative.md) retains the noncommuting curvature term, both orientations of the logarithmic derivative, and the physical row-column operator norm. It proves bounds \(9N/r_0^2\), \(7\sqrt N/r_0\), and \(720a_Y/r_0\). The [bosonic squeeze](two-block-bosonic-squeeze.md) then identifies the anisotropic vacuum with the scalar reference Gaussian while retaining actual excitation frequencies. Its nonskew dilation half-density and Clifford commutator are controlled on the complete fast space. The combined complete-supercharge comparison pays half the sum of the two dressing allowances. The remaining boson coefficient exceeds \(1/16\), and the scalar sum is \(55945<56000\).

The heat argument keeps the residual projector even though it acts nonlocally on internal coordinates. A positive Golden–Thompson sandwich yields the product of the dressed center diagonal kernel and the diagonal of the positive projected internal/fast operator. The former is dominated by the scalar center kernel; no gauge-twisted kernel positivity or internal fermion path-sign assumption is used. At fixed center the internal Hamiltonian and reference number act on separate factors, so Schur orthogonality gives exactly \(\mathcal Z_M^H(u,s)=\sum_\lambda Z_\lambda(u)w_{\lambda^*}(s)\), with internal multiplicity traces and no representation-dimension factor. Hence

\[
Z_{\Omega,N,m}^{D,\rm singlet}(\beta)
\le e^{56000\beta d/r^2}\,
\frac{256}{[2\sinh(\beta m/2)]^9}
\mathcal Z_M^H(\beta/8,\beta r/16).
\]

The zero-degree term is exactly the product of canonical internal singlet traces. The first positive neutral degree is two and carries \(256(1\oplus{\rm adj}_{n_1})\otimes(1\oplus{\rm adj}_{n_2})\), so actual adjoint internal multiplicity traces already occur in the first correction. Casimir and highest-weight degree estimates give explicit excitation penalties, with a further inverse representation dimension in the multiplicity sum. These estimates do not yet bound every charged trace by its singlet counterpart uniformly in rank.

The dressed center connection may change reference occupation. The proof uses exact Hermite Galerkin forms, including the positive complementary derivative square. Only the finite-bundle upper estimate drops that square; the full form is used for convergence. Smooth compact base sections with Schwartz fast dependence converge under the quadratic creation/annihilation graph norms, supplying the invariant Friedrichs closure.

The root read every equation of the three new ingredient sources, all three [fermion](block-fermion-dressing-review.md), [derivative](two-block-squeeze-derivative-review.md), and [squeeze](two-block-bosonic-squeeze-review.md) audits, and the complete combined heat source. Independent rederivation passed the Fourier constants, CAR normalization, residual determinant character, nonnormal squeeze bounds, combined energy margin, nonlocal projected kernel, charge multiplicities and moving-cutoff passage. The combined source also has a separate [full audit](two-block-gauss-heat-review.md). This is an actual local heat theorem, not a global collision cover, rank-uniform singlet recurrence or completion of the prescribed limits.

### Adaptive partial charge screen

[radial-screen-control.md](radial-screen-control.md) constructs a partial screen in actual rank-\(n+q\) cross modes. It imposes corner \(SU(n)\) and relative \(U(1)\) invariance, while explicitly leaving the added-color \(SU(q)\) and full-rank Gauss conditions open. The complete cross Yukawa and spectator-block energy comparison is not claimed.

The highest-weight estimate \(C_\lambda\ge nh\lambda_h\) permits clipping at width \(8q\) when \(q\ge\lceil\sqrt{R/(32n)}\rceil\) and \(C_\lambda\le R\). Four bosonic spatial species carry the positive excess partition, four disjoint species carry the negative excess, and the actual eight fundamental/antifundamental fermion flavors carry the clipped partitions. The resulting Cartan component has the desired conjugate color type, total occupation \(2\ell_\lambda\le2C_\lambda/n\), and zero relative central charge.

The bosonic carrier lies in the kernels of both color and flavor pair annihilation. This removes the dangerous mixed contractions in the exact coordinate fourth moment. A controlled adaptive dilation with \(K(A)=\omega_0^2+c\sum_I A_I^2\) has a rank-independent Hilbert–Schmidt derivative bound, proved by the noncommuting fractional-power resolvent. Its frame estimate controls the entire bosonic dilation derivative by \(O(rn^2+nL_\lambda+C_\lambda)\), \(r=9q\), before division by the ambient kinetic coefficient. On the radial core, the selected Schur carrier has oscillator energy \(O(qn+\sqrt{nC_\lambda})\) and actual pure-cross quartic energy \(O(qn+C_\lambda/n)\). No operator-norm cutoff on the corner is needed.

Singlet pairing with one conjugate carrier preserves the corner marginal before dilation and loses exactly \(\mathbb E\log\dim V_\lambda\) entropy. The controlled unitary preserves total entropy and the diagonal corner position/fermion density; its kinetic effect is estimated separately. A residual charge calculation gives \(C_{SU(q)}\le144C_\lambda\), without pretending this charge vanishes.

The actual input is the radial-IMS-localized full Gibbs state followed by corner reduction, not an unproved charge estimate for the Dirichlet Gibbs state. Its charge mean remains \(O(kn^2)\), and its occupation and carrier entropy means retain the established bounds. Conditioning on \(C_\lambda\le R\) uses ambient positivity, gauge-invariant spectral projection, and the oscillator entropy bound; it costs at most \(O(n^2\delta\log(e/\delta))\) when the discarded weight is \(\delta\). Choosing \(R=n^3\sqrt{k/n}\) gives \(\delta=O(\sqrt{k/n})\) and \(q/n=O((k/n)^{1/4}+n^{-1})\). All terms actually estimated here are subplanar as \(k/n\to0\), with the derivative splitting parameter also optimized.

The root read all thirty numbered equations and the entire [independent audit](radial-screen-review.md), independently checked the representation thresholds, both annihilation kernels, unitary Jacobian, derivative ordering and frame bound, normal-ordered fourth moment, entropy identity, residual Casimir, charge conditioning and actual radial input. The missing Gauss constraints and full Hamiltonian terms remain material: this construction is not yet a physical singlet recovery map or a rank-pressure comparison.

### Gibbs separation from bounded expander blocks

[gibbs-expander-separation.md](gibbs-expander-separation.md) gives an actual geometric consequence of the macroscopic projection theorem. For a rectangular \(Z\), both \(\sum_I\|[A_I,|Z^*|]\|^2\) and \(\sum_I\|[B_I,|Z|]\|^2\) are bounded by twice \(e_{A,B}(Z)=\sum_I\|A_IZ-ZB_I\|^2\). The proof minimizes each exact singular-coordinate pair of terms; it remains valid at zero or coincident singular values.

If \(B\) has an adjoint gap \(g>0\), a normalized intertwiner with \(e<g/32\) has more than half its singular values above \(1/(2\sqrt q)\). On the radial core \(\sum_I\operatorname{Tr}A_I^2\le Kn\), coarea then supplies a projection of rank between \(q/2\) and \(q\) with leakage squared at most \(4\sqrt{2Knqe}\). Thus a uniform leakage lower bound \(\kappa n\) at those ranks implies \(e_{A,B}(Z)\ge\min\{g/32,\kappa^2n/(32Kq)\}\|Z\|^2\).

The only external input is [Hastings's random-unitary expander theorem](https://arxiv.org/pdf/0706.0556). Four Haar unitaries and their adjoints have, for every sufficiently large rank, a realization with nontrivial channel spectral radius at most \(3/4\). Their eight Hermitian real and imaginary parts, centered to remove traces and supplemented by a zero ninth matrix, give actual BFSS tuples with operator norm at most two, squared Hilbert–Schmidt radius at most \(4q\), and commutator gap \(g=2\). These bounds are classical-coordinate statements, not a quantum rotor construction.

For \(q/n\) in any fixed compact positive subinterval of \((0,1/2]\), the actual Gibbs block-irreducibility theorem gives the required leakage bound outside probability \(2e^{-\gamma n^2}\). The resulting intertwiner gap is positive uniformly in rank, simultaneously for every spectator tuple with the stated adjoint gap. Exact Gaussian domination survives corner marginalization when the corner and original ranks are comparable. The same proof therefore applies to the actual charged corner; it does not incorrectly try to subtract a boundary leakage from the full tuple's irreducibility. The failure event is corner-conjugation invariant, so radial localization and Casimir conditioning preserve the probability bound up to normalization.

The root read the entire source and independently rederived the singular-value estimate, coarea constants, probability transfer and gauge-orbit normalization. The root also opened the primary Hastings paper and verified the Hermitian \(D=8\) result on pages 1–2. A separate [durable audit](gibbs-expander-separation-review.md) checks the complete chain. The bound concerns the off-block orbit Gram form, not the BFSS potential Hessian. Its constant can deteriorate rapidly when the added fraction vanishes, so it supplies neither a subplanar recovery cost nor a full-rank singlet construction.

### Continuation outcome and audit

This continuation is **progress**. Six natural research commits, 2d7fd33 through 161d226, establish actual Gibbs macroscopic irreducibility and a bulk orbit-inertia bound; complete bounded-transverse heat control including collisions; the actual singlet planar vacuum upper envelope \(g_+(m)\le Cm\); a local two-block heat theorem retaining residual Gauss projection; an adaptive partial charge screen; and actual Gibbs separation from bounded expander blocks. The root read every new proof and every durable independent review in full, independently rederived the key estimates, and kept each conclusion within its audited scope. A separate final review read the complete canonical status and passed all six summaries without correction.

The completion audit remains negative. None of the three required full-sequence limits has been established, and neither the \(14/5\) law with its prescribed coefficient nor a rigorous disproof of the entire target is available. The new vacuum bound is a rank-first upper envelope, not a ground-state rank limit or thermal estimate. The residual Gauss heat sum is exact, but its first excited correction already contains internal adjoint multiplicity traces that lack a sufficient rank-uniform singlet comparison. The partial screen does not yet obey the added-color or full enlarged Gauss law and does not control the complete enlarged Hamiltonian. The expander gap concerns orbit inertia, with constants that may deteriorate rapidly as the spectator fraction vanishes. The cylinder theorem controls its full stated region, while configurations with large transverse normalized radius in every longitudinal direction and a compatible global localization remain open.

The next physical recovery task is to realize the remaining added-color charge inside the BFSS spectator block, then control the complete enlarged gauge orbit, all Yukawa terms, and the energy/entropy cost. One team branch proposed a possible normal-tube realization of a \(PU(q)\) rotor around a bounded expander orbit, with a candidate kinetic cost \(C(C_2/M+q^2)\) and classical potential cost \(O_m(Mq)\). This proposal remains unaudited and is not a result used here. The detailed lead is retained in the completed team task named cutoff_free_pressure beneath planar_variational_route. Its global injection, exact Jacobian, cutoff and full form estimates must be independently checked before use; the separately proved fixed-fraction intertwiner gap does not by itself control the subsequent vanishing-fraction limit.

For upper bounds, the next tasks are to estimate the charged multiplicity sum with its actual excitation penalty, extend the compatible canonical comparison beyond two blocks, and combine dense-spectrum cylinder control with a localization that covers the remaining transverse directions. The fixed-orbit cloud proof also offers a fully audited geometry for new trial constructions, but its one-state vacuum estimate supplies no new entropy exponent. These directions preserve the original Hamiltonian, singlet trace and prescribed order of limits.

Final verification covered all 172 Markdown files, 1377 local links and 188 linked heading anchors. Raw control bytes, trailing whitespace, properly escaped math delimiters, per-file equation-tag uniqueness, local targets and anchors all passed, as did the Git whitespace check. The temporary validator was tightened to reject carriage returns and to exclude math spans from Markdown link parsing; source escape defects found during review were repaired. The eight finite normal-cloud geometry cases passed independently at the root, and no later mathematical edit required repeating them. All durable research changes remain inside this unit. The goal remains active.

## Continuation 12 — physical charge recovery

The root read the complete entry, problem, repository instructions, Markdown skill and previous outcome audit, and resumed from clean 3d500e5. The previous continuation is classified as progress: six substantive research commits plus the final audit changed the authoritative state. The original target remains the three prescribed full limits and the exact \(14/5\) coefficient or a rigorous disproof. The present team pursues actual spectator charge recovery, full-group induction geometry, charged internal heat comparison, the large-transverse complement, and a supersymmetric correction beyond independent fast Gaussians. The current local date is 2026-09-30.

### Deterministic translated-expander separation

[translated-expander-gap.md](translated-expander-gap.md) replaces the prior probabilistic separation mechanism by a deterministic one. For every Hermitian \(A\) of rank \(n\), a fixed family of \(J\le256n/q\) scalar translations of one rank-\(q\) expander contains a tuple whose rectangular orbit Gram operator against \(A\) is at least \(2^{-20}gq/n\). No radial, operator-amplitude or Gibbs assumption enters. The centers lie in three spatial directions within radius \(\sqrt g/16\).

The key new operation caps an approximate intertwiner's singular values at \(2/\sqrt q\). Applying the odd one-Lipschitz saturation function to its selfadjoint block dilation cannot increase any Hilbert–Schmidt commutator defect. The expander inequality controls the lost norm by \(16e/g\). The capped operators therefore have both a positive Hilbert–Schmidt norm and operator norm at most \(2/\sqrt q\). Their pairwise overlap obeys \(16e/(q|b_j-b_k|^2)\). The cubic grid gives an inverse-square row sum at most \(4992J/g\), and a positive frame operator on an \(n\)-dimensional space then forces \(e\ge gq/(638976n)\). This contradicts the chosen smaller threshold.

Each least singular value is one-Lipschitz in the corner Hilbert–Schmidt coordinates and invariant under corner conjugation. Capped positive parts normalized in Euclidean label norm give a global partition with \(\sum_j|\nabla\chi_j|^2\le4J/r^2\). The actual IMS cost is at most \(2J/(Mr^2)\), and the conditional entropy sum loses at most \(\log J\). Rough threshold boundaries are handled by cutting away a thin strip before smooth form approximation. The cutoffs commute with the corner Casimir and radial support, so every nonnegative charge function retains its exact weighted mean. A branch must be selected after combining energy, entropy and charge costs; no uniform conditional charge bound is assumed.

The compensating block centers \(-qb_j/M\) and \(nb_j/M\) preserve full tracelessness and give exactly the desired rectangular operator. Scaling both the expander and its center grid by \(\Lambda\) changes the proved gap to \(2^{-20}g\Lambda^2q/n\). Spectator classical quartic and regulator costs are \(O(Mq\Lambda^4)\) and \(O(m^2Mq\Lambda^2)\). A suggested balance with a future inverse-gap kinetic estimate remains conditional: neither an actual normal chart nor that kinetic estimate follows from this algebraic theorem.

The root authored the complete twenty-one-equation proof, and read the entire [independent audit](translated-expander-gap-review.md), which independently rederived the cap, all grid and frame constants, physical center compensation, domain localization and entropy/Casimir statements. A separate reviewer confirmed the rough-boundary Dirichlet passage. The new result removes the previous very small probabilistic gap constant from this selection problem while leaving full singlet recovery open.

### Physical spectator and complete subgroup recovery

[spectator-rotor.md](spectator-rotor.md) realizes the regular representation of \(PU(q)\) in the actual nine spectator bosonic matrices. A bounded expander orbit has a globally injective operator-norm normal tube. Its exact Jacobian has squared logarithmic gradient \(O(q^3)\); a normal Gaussian at physical precision \(M\) and an interior cutoff give an equivariant isometry with kinetic cost \(C[C_2/(ML^2)+q^2+q^3/(ML^2)]\) at spectator amplitude \(L\ge1\), provided \(ML^2\ge K_*q\). The base parameter is \(ML^2\) before dilation, so the \(q^2\) normal cost has no extra inverse amplitude factor. Keeping the right Peter–Weyl multiplicity makes charge neutralization preserve the entire old marginal and entropy.

[block-charge-recovery.md](block-charge-recovery.md) combines this rotor with the adaptive cross screen and controls the complete ambient Hamiltonian. The resulting state is supported in the exact \(S(U(n)\times U(q))\)-singlet subspace. The cross quartic expansion retains coefficient one on the old corner quartic; all mixed terms are absorbed into the adaptive oscillator. The complete Fock-space bound \(\|F_M(X)\|\le8M\sum_I\|X_I\|_1\) controls the cross and spectator Yukawa terms even after rotor correlations. The relative coordinate is retained with its physical normalization, mass and fermion factor.

For a bounded-radius corner of finite energy and charge cutoff, the full energy overhead is at most \(C[\eta n^2+(1+\eta^{-1})L^{-2}(qn+\bar C/n)+L\sqrt{n\bar C}+MqL^4]\), and the entropy loss is at most the original carrier entropy. Fixed translated centers of size \(O(L)\) obey the same estimate with adjusted constants. At each fixed positive mass and uniformly on compact positive inverse-temperature intervals, applying the construction to the actual localized and conditioned Gibbs corner with \(L=1\) and an optimized \(\eta\) gives a one-sided variational loss \(o(n^2)\) for a vanishing deleted fraction. At \(\bar C/n^3=O((q/n)^4)\), amplitude \(L=(q/n)^{-1/6}\) gives overhead \(O((q/n)^{1/3}n^2)\).

The root read all thirty-nine rotor equations, all twenty-eight recovery equations and both complete [rotor](spectator-rotor-review.md) and [recovery](block-charge-recovery-review.md) audits. Independent rederivation checked the orbit injection, exact Jacobian, cutoff scaling, right-multiplicity entropy, physical cross normalization, every mixed quartic and Yukawa contribution, kinetic coefficient mismatch, actual Gibbs input, and translated-center variant. The result closes the added \(SU(q)\) charge and complete energy gaps of the previous partial screen. It does not close full \(SU(n+q)\) Gauss recovery. In particular, the screen's nine cross coordinate species cannot yet be substituted into the eight-dimensional physical normal cross bundle without an additional equivariant construction and energy estimate.

### Bounded internal charge and exact fast invariant factor

[bounded-charge-singlet.md](bounded-charge-singlet.md) proves \(Z_\lambda(u)/d_\lambda\le e^{72uM(n^2-1)}Z_0(u)\) on bounded gauge- and parity-invariant internal domains. The no-Yukawa reference has pointwise nonnegative twisted heat trace: its scalar Dirichlet kernel is positive and its complete adjoint-fermion character is nonnegative. Character projection bounds each multiplicity by dimension times the reference singlet trace. Parity makes the reference singlet expectation of the odd Yukawa term vanish, so the Gibbs principle bounds the interacting singlet trace below by its reference value. Bounded Yukawa norm bounds every charged interacting trace above. A parity-paired Golden–Thompson argument also gives the sharper reference comparison \(Z_\lambda^{(0)}\le Z_\lambda\le\cosh(uL)Z_\lambda^{(0)}\).

Applied to the actual residual-Gauss two-block heat theorem, the result bounds the local heat trace by the product of the two canonical internal singlet traces, times the existing center factor and \(\exp[\beta(56000d/r^2+9Md_{\rm int})]\coth(\beta r/32)^{16n_1n_2}\). This closes that bounded local comparison at a returned \(O(MN^2)\) cost. It gives no amplitude-uniform recurrence.

[adjoint-car-comparison.md](adjoint-car-comparison.md) proves an exact actual-Hamiltonian compression from the singlet space into sixteen copies of the adjoint multiplicity space. The sixteen normalized Majorana maps are an isometry and compress the Hamiltonian to \(H_0-F/[4(n^2-1)]\), yielding \(Z_{\rm adj}(u)\ge e^{-18uM}Z_0(u)/16\). The reverse contractions have a common representation-theoretic kernel, including smooth physical charged sections on the regular configuration locus. This excludes this particular constant-fermion reverse construction, not coordinate-dependent or differential comparisons.

[balanced-fast-character.md](balanced-fast-character.md) proves the exact finite-rank singlet formula for \(\operatorname{Sym}(8(W+W^*))\otimes\Lambda(8(W+W^*))\). The balanced character is a modulus square. The degree-\(j\) orientation multiplicity is the nonnegative integer symmetric-group inner product with the super-permutation representation on \((\mathbb C^{8|8})^{\otimes j}\). Double character orthogonality makes the stable degree-\(2j\) singlet coefficient \(\sum_{\nu\vdash j,\ {\rm odd\ parts}}256^{\ell(\nu)}\). Thus the sharp rank supremum is \(\prod_{k\ {\rm odd}}(1-256q^{2k})^{-1}\) for \(q<1/16\), and infinite for \(q\ge1/16\). Positive-character domination gives \(w_\lambda/d_\lambda\le w_0\); combining the excitation-degree penalty with partition counting gives a rank-uniform sum of \(w_\lambda/d_\lambda\) on neutral block-root-lattice types when \(s>\log16\), with the same sharp threshold. Neither normalized estimate removes the internal traces in the actual Gauss sum.

The root read all three sources and their full [bounded-charge](bounded-charge-singlet-review.md), [CAR](adjoint-car-comparison-review.md), and [character](balanced-fast-character-review.md) reviews, and independently rederived the parity argument, CAR coefficient, multiplicity normalization, stable generating function, sharp threshold and neutral representation count. All conclusions retain their bounded-domain or exact-reference scope. No interacting fermion path positivity or formal replacement of a multiplicity trace by a full trace is used.

### Positive exterior pressure and global comparison obstruction

[global-transverse-control.md](global-transverse-control.md) constructs actual singlet Dirichlet trial spaces supported where every eigenvalue of the spatial covariance \(N^{-1}\operatorname{Tr}(X_IX_J)\) exceeds any prescribed fixed \(L^2\). A fixed \(M^9\) grid of macroscopic blocks has isotropic covariance; its normal operator cutoff leaves a strict support margin, including every internal and cross fluctuation. The fixed-orbit isometry retains all internal singlet fermion labels. A new partial Clifford compression proves \(\langle Q_F(t)^2\rangle_{\rm cross}\le40N\,1\) for a unit cross color generator, uniformly over the entire internal Fock space. This extends the earlier geometric energy bound beyond its pure Gaussian internal vacuum and changes the coefficient of \(N^2\mathsf B\) from thirteen to sixty-one.

The complete trial form is uniformly bounded on the exponentially large label subspace. Its flat internal energy approaches \(27/(4M^{12})\), its entropy density approaches \(s_F/M^9\), and all other non-mass costs can be made arbitrarily small by choosing a fixed sufficiently large center separation for each chosen error tolerance. That separation and the block count stay fixed in each full rank limit. Taking the mass limit afterwards proves positive exterior pressure at least \(\sup_{M\ge2}[s_F/M^9-27\beta/(4M^{12})]\). This remains true outside every optimized cylinder with up to eight longitudinal spatial directions. It is a Dirichlet pressure lower bound, not a positive full-Gibbs-probability statement or an upper bound on the complement.

[global-scalar-comparison-obstruction.md](global-scalar-comparison-obstruction.md) defines the unrestricted scalar operator obtained from the cylinder proof by omitting transverse quartic and angular energy and using the transverse Yukawa norm. A chamber Vandermonde oscillator and a displaced commuting transverse Gaussian give artificial energy \(-16(N^2-1)/m^2+O(N^2)\). Square completion plus the exact massive fiber trace gives the matching rank-uniform pressure asymptotic \(m^2N^{-2}\log Z_L=16\beta(1-N^{-2})+O_\beta(m^2\log(1/m))\). Keeping the whole fermion operator while still omitting the same two bosonic terms retains an artificial negative well with coefficient \(32(N^2-1)/(3m^2)\). Thus neither more accurate evaluation of this scalar comparison nor restoring only its fermion operator can give the desired global bound.

The root read both full sources and both [exterior](global-transverse-control-review.md) and [comparison](global-scalar-comparison-review.md) audits. Independent checks passed the Clifford compression, full-label angular energy, grid covariance and support, rank rounding and ordered limits, chamber oscillator normalization, all scalar trial coefficients, finite-fiber trace bound, and exact-fermion variant. The original BFSS operator remains nonnegative. Divergence of an upper comparison gives no BFSS divergence or disproof of the target.

### Global geometry with a fixed spectator

[fixed-spectator-tube.md](fixed-spectator-tube.md) proves a global chord estimate for the closed set of conjugates of \(A\oplus B\), with arbitrary corner \(A\) and fixed irreducible spectator \(B\). At a background with rectangular gap \(c>0\) and spectator adjoint gap \(g>0\), every normal \(Y\) satisfies \(|\langle Y,D'-D\rangle|\le K a(Y)\|D'-D\|^2\) for every competitor, including ungapped corners. The explicit \(K\) depends only on \(c,g,\sum_I\|B_I\|_{\rm op}^2\), not the corner amplitude.

The proof aligns the competitor's two diagonal unitary blocks by polar decomposition and scalar phase. The \(AB\) and \(BB\) equations control both the off-block mixing and the nonscalar spectator rotation. The \(AA\) equation controls the arbitrary corner displacement through those same off-block equations, avoiding an uncontrolled \(\|A\|_{\rm op}\) factor. Normality then removes the linear corner and orbit terms. This gives a unique global nearest base point, a smooth injective normal image of width \(1/(4K)\), and a two-Lipschitz projection. Properness and the multiplicity-one spectator criterion establish embeddedness even where the corner stabilizer changes.

The exact Hilbert-space map uses the induced base volume, whose density relative to flat corner and quotient Haar measure is \(c_B\det_{\mathbb C}(\mathcal L_{A,B}^*\mathcal L_{A,B})\), and the normal Jacobian \(\det(1-S_Y)\). Restricting its source to fully equivariant sections on the specified cone gives an exact full-singlet isometry and preserves density spectra and entropy. It does not supply a form-domain or energy estimate for arbitrary inputs.

The root read all twenty-six equations and the complete [independent audit](fixed-spectator-tube-review.md), and independently rederived the polar inequalities, unrestricted corner estimate, chord identity, regular-base argument, measure, normal dimension and scaling. The actual cross normal space has eight complex directions per rectangular entry, and the available translated-expander width scales as \(\Lambda(q/n)\), not \(\Lambda\sqrt{q/n}\). A naive oscillator fitting that cone costs \(1/[\Lambda^2(q/n)]\) per \(n^2\), while the spectator quartic costs \((q/n)\Lambda^4\); both cannot vanish together. Hence the geometry resolves global uniqueness but does not combine with the current subgroup screen into a controlled full Gauss recovery.

### Unitary frozen correction and physical supersymmetry criterion

[fast-first-correction.md](fast-first-correction.md) computes the first two-block normal-fiber Yukawa correction exactly, keeping all slow fermions. Its squared norm is \(8n_1n_2/r^3\), its resolvent gain is \(16n_1n_2/r^2\), and the Gaussian quartic is \(7n_1n_2/r^2\). The source also computes the entire two-copy compression of the vacuum and normalized first correction. Its optimized gain is at most \(\sqrt{32n_1n_2/r}=O(N)\) at fixed separation, so additive dressing leaves the planar Gaussian quartic coefficient unchanged.

[unitary-fast-correction.md](unitary-fast-correction.md) overcomes this particular normalization loss with \(S=-[F_0,F_1]/(2r^2)\) and the exact pointwise isometry \(\mathcal J\chi=\phi_r e^S(\Omega_F\otimes\chi)\). A Fourier extension on the invariant quadratic Clifford space gives the family commutator bound \(\|([S,A_j])_j\|_{\rm c}\le4\|s\|\|(A_j)_j\|_{\rm c}\), where \(s\) is the one-particle matrix of \(S\). It depends on no extensive Fock norm. Gaussian operator moments and unitary integral Taylor remainders then control the full frozen compression by \(\|\mathcal J^*H_{\rm fr}\mathcal J+9n_1n_2/r^2\|\le2\cdot10^9(N^2-1)/r^5\). The separate leading contributions are quartic \(+7\), derivative kinetic \(+8\), and fermion \(-24\), in units \(n_1n_2/r^2\). Scalar potentials are exactly unchanged by the unitary.

[supercharge-corrector.md](supercharge-corrector.md) proves an independent common-correction theorem. With \(q_\alpha^2=H_0\), \(R=H_0^{-1}(1-P)\), and \(h_\alpha=q_\alpha r_\alpha\psi\), the least-squares minimizer is \(-R\bar h\). Its residual energy is the sum of the projected first-charge energy and the nonnegative compatibility defect \(16^{-1}\sum_\alpha\|R^{1/2}(h_\alpha-\bar h)\|^2\). The full graded physical supersymmetry identities remove that defect and identify the second-order Schur form with \((Pr_\alpha P)^2\). Freezing only the derivative directions changes the Yukawa term by an explicit Clifford multiplication operator. The actual gauge, Jacobian and slow-coordinate derivatives must therefore be retained before using the physical cancellation.

The root read all three proofs and all three complete [additive](fast-first-correction-review.md), [unitary](unitary-fast-correction-review.md), and [supercharge](supercharge-corrector-review.md) reviews. Independent checks passed the color-CAR coefficient \(64Nh\), one-boson quartic compression, Lie normalization, Fourier functional calculus and column norm, Gaussian moments, both remainder constants, reduced-inverse domains, compatibility defect, effective-charge algebra, and frozen-projection sign. The root also opened [Lin–Yin Section 4.1](https://arxiv.org/html/1402.0055v2#S4.SS1) and [Konechny's cancellation calculation](https://arxiv.org/pdf/hep-th/9805046), confirming the limited fixed-rank attribution. These references do not supply the missing rank-uniform physical remainder. The negative frozen energy is not an energy bound for the nonnegative BFSS operator, and neither the actual vacuum envelope nor the low-energy entropy exponent is improved by this batch.

### Continuation outcome and audit

This continuation is **progress**. Six natural research commits, 52d88d4 through 5ccb574, establish deterministic translated-expander separation with gauge-invariant localization; a physical spectator rotor and complete block-subgroup recovery; bounded internal charge-to-singlet comparison and the exact stable fast invariant factor; positive pressure outside every spatial cylinder and two explicit global-comparison obstructions; global fixed-spectator normal geometry with the exact singlet measure; and a rank-uniform unitary frozen correction with its physical supersymmetry criterion. Twelve proof notes and twelve durable independent reviews were added. The root read every proof and review in full and independently rederived the key estimates before committing each batch.

A final independent canonical audit read the complete current status and this continuation record, with complementary full-source reviews covering all six batches. It passed the mathematical claims and identified five summary qualifications: the separation is fixed only after an error tolerance is chosen; the rotor requires \(ML^2\ge K_*q\); the actual Gibbs recovery is at fixed positive mass and compact positive inverse temperature; the remaining charged comparison gap concerns removal of the internal amplitude cutoff; and the old abstract corner rotor differs from the realized smaller spectator rotor. All five qualifications are now explicit in the canonical record.

The completion audit remains negative. No required full-sequence rank, regulator, or low-temperature limit has been proved; neither the prescribed \(14/5\) coefficient nor a rigorous disproof of the entire target is available. The subgroup trial controls the complete Hamiltonian but is not a full-rank singlet. The global normal chart gives a full-singlet Hilbert-space map but does not yet accept that trial with controlled energy. The bounded internal comparison restores an \(O(MN^2)\) cost and does not supply an amplitude-uniform recurrence. Positive exterior pressure requires the large-transverse region to remain in a global upper argument. The corrected frozen Hamiltonian omits physical terms of the same order as its negative leading coefficient.

The next recovery task is a charged carrier in the actual eight-direction normal kernel bundle, with its base-volume determinant, Jacobian and induced connection controlled. The present width requires either a sharper geometric estimate or a more structured normal state before a subplanar cost is plausible. The next fast-state task is to identify the graded charges from the exact physical pullback, retain internal slow motion, verify their common correction and effective slow charge, and then control the complete rank-uniform remainder. For global upper bounds, the needed mechanism must keep enough transverse quartic or angular kinetic energy to avoid the proved artificial inverse-square well, and must cover the positive-pressure spatial exterior. These are concrete open steps, not consequences already obtained by combining the current notes.

Final document validation checked all 196 Markdown files, 1546 local links and 202 heading anchors. Raw control bytes, trailing whitespace, escaped math delimiters, per-file equation-tag uniqueness, local targets and anchors passed, as did the Git whitespace check. This batch changes analytic proofs and documentation only; its estimates were checked directly, and no unchanged numerical test was rerun. All durable modifications remain within this research unit. The goal remains active.

## Continuation 13 — normal recovery and physical correction

The root read the repository guide, complete entry and problem, Markdown skill and previous outcome audit, and resumed from clean 40073a8. The previous continuation is classified as progress: six substantive research commits and the final audit changed the authoritative state. The full target remains the prescribed three limits and exact \(14/5\) coefficient or a rigorous disproof. The team now tests a true eight-direction normal carrier, sharper global reach and geometric energy, the complete physical fast correction, charged supersymmetry beyond amplitude cutoffs, and global quantum bounds retaining the missing bosonic terms. All writes remain in this unit or system temporary storage.

### Global square-root-gap reach

[fixed-spectator-reach.md](fixed-spectator-reach.md) removes the spectator-norm loss from the previous global chord estimate. For every competitor \(D'\) in the closed fixed-\(B\) base, a normal \(Y\) obeys \(|\langle Y,D'-D\rangle|\le12a(Y)\|D'-D\|^2/\sqrt{\min(c,g)}\). Only a scalar phase on the spectator columns of the competitor unitary is needed. The normal \(AA\) block is scalar in each spatial direction; subtracting that scalar from the full normal leaves the traceless chord pairing unchanged. Its remaining pairing is the spectator-column pairing with \([2Y_{AB};Y_{BB}-y1_q]\). Both linear terms vanish exactly by the cross and spectator normal equations. The remainder costs only the spectator column displacement, whose squared norm is at most twice the squared chord divided by \(\min(c,g)\).

The resulting open cone \(a(Y)<\sqrt{\min(c(D),g)}/48\) has global uniqueness of the nearest base point, a smooth injective normal map, a two-Lipschitz projection and the same exact full-singlet Hilbert-space isometry with both volume factors. The independent reviewer also derives the sharper local shape bound \(4\sqrt3\,a(Y)/\sqrt{\min(c,g)}\).

For scaled translated expanders, the guaranteed width is a constant times \(\Lambda\sqrt{q/n}\). The earlier \(\Lambda q/n\) loss was an avoidable estimate, not an intrinsic obstruction. The naive cross oscillator scale now costs \(\Lambda^{-2}\) per \(n^2\), while the spectator quartic costs \((q/n)\Lambda^4\); both are of order \((q/n)^{1/3}\) at \(\Lambda=(q/n)^{-1/6}\). This is a compatible scale calculation, not a full energy bound for a charged normal state.

The root independently found a weaker square-root-gap proof by symmetrizing \(W-W^*\), then fully rederived the sharper spectator-column proof, read all seventeen source equations and the complete [independent review](fixed-spectator-reach-review.md), and checked the local shape and limit-scaling statements. The review also records 48 finite-matrix normalization checks. The older geometric note is retained with an explicit link to the stronger result, and its old scale limitation is no longer treated as a current obstruction.

### Inverse inertia and scalar volume cost

[spectator-volume-control.md](spectator-volume-control.md) controls the base determinant and vertical normal Jacobian by the actual inverse-inertia trace \(\mathcal R(D)=2\operatorname{Tr}_{\mathbb C}G^{-1}+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}\). The root derived the complete argument and read the [independent review](spectator-volume-control-review.md) in full. Its twenty-three equations, complex realification, partial-trace gradient estimate, negative log-determinant Hessian term, row–column mean-curvature bound, and Dirichlet form closure all pass.

The base half-density costs at most \(5\operatorname{Tr}G^{-1}\) with the physical kinetic coefficient. The weighted mean-curvature identity gives \(\|H_\Theta\|^2\le576M\mathcal R(D)\) whenever \(0\le\Theta\le2\), and hence the vertical normal half-density costs at most \(72\mathcal R(D)\). Both costs are \(O(n^2/\Lambda^2)\) on the translated-expander patches and therefore \(O(n^2\zeta^{1/3})\) at \(\Lambda=\zeta^{-1/6}\). These are proven scalar form estimates without a corner operator-norm cutoff. The horizontal normal Jacobian, charged-section connection, normal support, and physical interaction estimates are not implied by them.

### Actual charged infrared trace and amplitude control

[su2-charged-infrared.md](su2-charged-infrared.md) proves \(m^9Z_\ell(\beta,m)\to128\beta^{-9}\) for every fixed integer spin, using the actual full-coordinate operator and multiplicity trace. The global upper construction retains the residual circle, unitary mechanical transport, complete fast heat, and Weyl factor. The lower construction retains all 256 Cartan fermions paired with the external zero-weight space. A separate dimension-uniform coarse bound justifies dominated convergence for penalized charge sums. For the exact rank-two internal block and \(2+1\) fast reference, the surviving factor is the maximal-torus invariant count \(A(q)^2=1+512q^2+O(q^4)\), rather than the fast singlet factor \(1+256q^2+O(q^4)\). Ambient coefficient dilation preserves this leading coefficient only at fixed ambient rank.

[charge-amplitude-control.md](charge-amplitude-control.md) uses the Gauss term in individual physical supercharge squares and localizes in the external Hermitian operator \(D_I=A_I^aT_a\). The complete sixteen-supercharge form supplies the upper localization estimate, avoiding a false matrix IMS identity. The Fourier divided-difference bound and adjoint Clifford Casimir give \(H_m\ge|D_I|/2-c_\lambda\), with \(c_\lambda=[351\pi(C_\lambda+\sqrt{n(n^2-1)C_\lambda})/(1024N)]^{1/3}\). The excitation-degree Casimir inequality absorbs this constant and a charge-aligned linear potential while retaining half the excitation penalty, at fixed coefficients with scalar cost \(O(N^{2/5})\), uniformly in mass and amplitude.

The root read both complete sources and their [infrared](su2-charged-infrared-review.md) and [amplitude](charge-amplitude-control-review.md) reviews. Independent checks passed the trace normalization, external Weyl action, invariant mechanical connection, charge summation, oscillator dilation, reference torus weights, supercharge localization, Clifford Casimir, Fourier constant, three scalar penalty maxima, and closed-form extension. The fixed-rank heat result does not give a rank-uniform comparison. The form result neither supplies a missing geometric force nor controls the zero-weight valley channels. Neither result closes the general-rank full-amplitude charged heat sum or the prescribed thermal limit.

### Actual physical interface correction

[physical-block-dressing.md](physical-block-dressing.md) upgrades the frozen correction to an actual two-block singlet isometry for the full nine-matrix slow Gaussian family. Conditional fast covariance uses the exact positive distinguished-matrix gap \(\Omega\), while two pointwise fermion rotations separately dress transverse internal and cross Yukawa terms. The exact spectral-coordinate Jacobian is harmonic when the relative scalar is retained. The orbital derivative splits into a real-scalar square and a Hermitian dressed-operator square with zero cross term. Noncommuting covariance factors keep their order throughout.

The radius terms cancel between mixed quartic, scalar orbital, and transverse fast-fermion contributions. The remaining coefficient is \(7+1+8+8-24-4+4=0\), in units \(n_1n_2/R^2\). Quadratic Clifford family bounds, Gaussian operator moments, and even distinguished-coordinate localization bound the complete compression by the retained internal Gaussian energy plus or minus \(C(1+w^2+w^{-4})N^2/R^3+o_{R,w}(N^2)\), uniformly over all partitions and invariant slow fermion labels. The scalar regulator is kept separately with its positive radius cost.

[physical-two-block-correction.md](physical-two-block-correction.md) gives a distinct actual \(SU(2)\) theorem for arbitrary compact dilated slow envelopes in a fixed regular angular patch \(K\subset\mathbb R^9\setminus\{0\}\), \(K\cap(-K)=\varnothing\). The rank-one tube has exact normal determinant \(\det(1-Y^{\mathsf T}Y/|R|^2)\). Orbit-volume flattening, conditional Gaussian differentiation, sea metric, fermion orbit, and curvature contribute \((8+2+16+8-16)/(Nr^2)\), which cancels the frozen \(-9/r^2\) at \(N=2\). Parity under the joint small-parameter and fast-coordinate sign change removes the next odd term; dominated differentiation gives the full \(O_K(L^{-5})\|f\|_{H^1}^2\) remainder, retaining free slow kinetic energy.

The root read both complete sources and their [general-block](physical-block-dressing-review.md) and [rank-two](physical-two-block-correction-review.md) reviews, independently checking the noncommuting angular trace, all leading cancellations, Clifford-family remainder scale, real-scalar cross term, compact-core domain, and fixed-order limit qualifications. The root also opened the original [Lin–Yin Hamiltonian and oscillator formulas](https://arxiv.org/html/1402.0055v2#S2.SS3), confirming the stated printed Gaussian normalization discrepancy; the physical proof uses the unit's Hamiltonian directly. These results do not yet give a growing-block-number estimate or an arbitrary correlated-state gluing theorem, and leave the vacuum and entropy exponents unchanged.

### Directional positivity and global frozen-fiber obstruction

[directional-supercharge-comparison.md](directional-supercharge-comparison.md) derives the exact spinor-averaged square of independently weighted kinetic and unordered-pair supercharge terms. Its Yukawa coefficient is \(b_j=\frac18\sum_{i\ne j}w_iv_{ij}\). Setting one kinetic weight to zero proves \(T_\perp+V+F_1+\frac78F_\perp\ge0\) for the actual ambient operator. For positive mixtures with fixed or rotated spatial frames, the coefficient tensors satisfy \(|\operatorname{Tr}B|\le\frac12\sqrt{\operatorname{Tr}A\,\operatorname{Tr}C}\). Preserving the complete Yukawa tensor \(B=I_9\) within the original kinetic and quartic budgets saturates both inequalities and forces every nonzero summand to be a positive scalar multiple of the original supercharge square, with the total equal to the original Hamiltonian. The exact fixed-frame defect identifies the lost budgets and coefficient mismatch. This excludes an additional kinetic reserve only within that specified constant-coefficient method.

[normal-fiber-cone-obstruction.md](normal-fiber-cone-obstruction.md) gives an explicit three-color affine normal fiber containing a second commuting point. The original equal gaps are \(2R\), while the second point has equal gaps \(6R\), so its complete fermion ground energy is \(-144R\). The restricted bosonic Hessian frequencies are \(6\) with multiplicity 29, \(4\) with multiplicity two, \(2\) with multiplicity 15, and zero with multiplicity two. A Gaussian about that point has bosonic quadratic energy \(106R+1/2\); parity removes cubic and linear Yukawa terms, and its remaining positive quartic is at most 200. Compact approximation gives energy at most \(-38R+201\). Thus the cone lower bound with \(O(d/\rho^2)\) scalar error is false globally on this fixed fiber, even with its full quartic and fermions.

The root read both complete sources and their [directional](directional-supercharge-review.md) and [fiber](normal-fiber-cone-review.md) reviews, independently checking coefficient budgets, rotation traces, equality conditions, the commuting matrices, restricted Hessian and Gaussian constants. The root also wrote and ran [check-normal-fiber-cone.py](check-normal-fiber-cone.py) with SymPy via uv. Exact normality, commuting polynomial identity, Cartan overlap, all forty-eight frequencies and the coefficient 106 passed. The frozen vectors omit physical slow and angular geometry and are not claimed as physical singlets. Neither result disproves the target thermal prescription or supplies a global mass-uniform upper bound.

### Horizontal Jacobian and global normal frame

[spectator-horizontal-jacobian.md](spectator-horizontal-jacobian.md) proves the exact Schur identity \(J=\det_{\mathbb R}P/\det_{\mathbb R}\Gamma\), with \(P=\Gamma+\operatorname{sym}(O_D^*O_Y)-O_Y^*P_AO_Y\ge\Gamma/2\). A row–column trace-gradient bound controls the full derivative functionals without an ambient-dimension factor. Along a normally parallel lift, moving back to the fixed block representative gives the required derivative \(\widehat Y'=-S_Y\xi-[K,Y]\). These identities yield \(|\nabla^h\log J|^2\le2304M\mathcal R(D)\).

The physical horizontal comparison is \(q_h^J\le8q_h^0+2304\int\mathcal R(D)|u|^2\). Its parameter version has coefficients \((1+\delta)/(1-\kappa)^2\) and \(288(1+\delta^{-1})/(1-\kappa)^2\) when \(\|S_Y\|\le\kappa\le1/2\). This controls the scalar Jacobian derivative, with the bare connection form and its increased coefficient explicit. It does not bound the charged section's derivative or supply the support needed to let those coefficients approach one.

[normal-screen-frame.md](normal-screen-frame.md) globally trivializes the actual eight-direction complex normal kernel. The column deformation \(L+itJ_9\) has exactly positive Gram \(L^*L+t^2\), tends to the fixed ninth direction, and has an integrable Kato generator. Differentiating its pseudoinverse yields a majorant \(24\|DL\|/(c+t^2)\), hence the directional bound \(12\pi\|DL\|/\sqrt c\). Traceless Hermitian corner completeness and integration in row and column operator spaces give the summed constant \(1296\pi^2(n-n^{-1})/c\), with no factor \(q\). The full Fock lift is exactly isometric and equivariant, but its direct derivative bound grows with the square of occupation.

The root read both complete proofs and their [horizontal](spectator-horizontal-jacobian-review.md) and [frame](normal-screen-frame-review.md) reviews and independently checked the Schur sign, noncommuting trace derivatives, moving-frame term, physical coefficients, Kato transport sign, endpoint differentiability, row/column completeness and Fock domain. The parameter refinement was separately reviewed. The root inspected the complete [finite geometric check](check-spectator-horizontal.py); its author-run five cases include one-dimensional corner and spectator sectors and passed determinant, horizontal derivative, and normal-transport comparisons. No unchanged numerical check was rerun.

### Flavor-averaged normal carrier

[normal-screen.md](normal-screen.md) proves a color-Casimir estimate after averaging only the input flavor factor. On a fixed Schur sector, the two-particle Haar identity produces the flavor swap minus \(1/r\); bosonic symmetry turns that swap into the color swap. The coefficient matrix of the resulting swapped pair is the self-adjoint completely positive map \(\Psi(X)=\sum CXC\), whose Schatten operator bound avoids a second occupation moment. A directional Hilbert–Schmidt estimate for the global normal frame supplies the stronger mean-color coefficient bound needed for the connection term.

For the actual finite-degree carrier, with a common coordinate \(U(8q)\) rotation acting conjugately on its two oscillator orientations and \(8q\le n/4\), the fixed-scale frame derivative costs \(CC_\lambda/(qc)\) with the physical kinetic coefficient. This includes the extrinsic normal-to-orbit derivative. The same flavor inequality controls the output color Casimir of any one-body isometry. A direct oscillator normal-order identity then gives the actual normal-coordinate quartic bound \(C(qn+\ell+C_\lambda/q)\), without reusing the old annihilation identities after transport.

The quartic bound extends to arbitrary contractions through a passive auxiliary-vacuum comparison and conditional Jensen. The auxiliary vacuum is only a proof device and is absent from the actual normal state; the bound retains its \(O(qn)\) vacuum term. An independent Gaussian-polar inequality is also proved, but its larger vacuum loss is not used for the sharp estimate. On the radial core, the compressed quadratic matrix \(F_A=V_A^*W_A^2V_A\) defines an exact static coordinate squeeze with oscillator cost \(C(qn+\sqrt{nC_\lambda})\) and the same quartic scale.

The root read all thirty-three equations and the complete [independent review](normal-screen-review.md), rederived the swapped-pair coefficient identity, mean-color estimate, extrinsic derivative, universal oscillator inequality, contraction dilation, and static trace bound, and checked the input carrier's partition-Casimir relation against [radial-screen-control.md](radial-screen-control.md). The fixed-degree derivative and static squeezed-state estimates are distinct theorems: squeezing changes occupation and Schur content, so the former cannot simply be applied to the latter. Adaptive derivatives, tube support, near-unit kinetic coefficient, and the full physical Hamiltonian remain open on a single compatible state.

### Continuation outcome and audit

This continuation is **progress**. Seven substantive research commits, 689a994 through 353e014, add eleven proof notes, eleven independent reviews, and two finite verification scripts. They improve the global spectator reach, control all three scalar measure contributions, construct a global normal frame and separate charged-carrier moment estimates, prove an actual Gaussian two-block interface correction and an arbitrary-envelope rank-two correction, control actual charged infrared sectors and charge-aligned amplitudes, and identify two precise limitations of global quantum comparisons. The root read every new source and review in full and independently checked the main estimates before committing each batch.

The final independent canonical audit read the complete status, every entry of this continuation and its outcome, and all final qualifications. Complementary full-source audits covered all eleven proof/review pairs. The audit passed after specifying dimension-weighted charge summability, the allowed linear-force coefficient and its endpoint form qualification, scalar multiples in the directional equality case, the regular angular patch in the rank-two trial, and traceless Hermitian corner variations in the sharper frame constant. It also checked that contraction robustness refers to the quartic estimate and that the fixed-scale derivative theorem is not applied to the adaptive state. No substantive mathematical mismatch remains in the recorded claims.

The completion audit remains negative. No prescribed full-sequence rank limit, regulator limit, or low-temperature limit has been established. The \(14/5\) exponent and its precise coefficient are not derived, and no rigorous disproof of the complete prescription is available. The actual vacuum upper envelope remains \(O(m)\), the established low-energy entropy lower bound remains of order \(u^{3/4}\), and the full thermal upper bound still has logarithmic mass growth.

The next recovery step is to estimate the covariant derivative of the adaptive compressed oscillator on the same state used for the static energy bounds, then impose normal support while preserving its charge, Gram matrix and entropy. The horizontal metric coefficient must approach one with controlled scalar loss; a fixed factor eight on the retained corner kinetic energy would not suffice. The remaining spectator and orbit derivatives and full interacting terms must be included in that single physical construction. Neither the fixed-degree derivative theorem nor the static squeezed-state estimate can replace this task.

The physical interface theorem now makes a controlled multiblock extension worth testing, with explicit dependence on block number and slow correlations. It does not justify a recursive application to its own dressed output. For global upper bounds, the charged zero-weight channels and the complete positive-pressure spatial exterior remain essential. The fixed-fiber counterexample requires adaptive re-centering or complete physical geometry beyond the local cone; merely retaining its quartic term is insufficient.

Document validation checked all 218 Markdown files, 1717 local links and 210 heading anchors. Control bytes, trailing whitespace, escaped math delimiters, equation-tag uniqueness, local targets and anchors passed, as did the Git whitespace check. The exact SymPy certificate was independently implemented and run by the root; the five-case normal-geometry script was run by its author and inspected in full by the root. No unchanged check was repeated without a new concern. All durable writes remain within this research unit. The goal remains active.

## Continuation 14 — adaptive normal state and multiblock correction

The root read the full entry and problem and revalidated the clean worktree at 2c29d1f after an interrupted setup attempt. The previous completed continuation was progress, with seven substantive commits and its final audit; the interrupted setup produced no durable change and is classified as no progress. The prior adaptive and support agent handles were absent when checked, so new bounded research assignments were started rather than treating old intent as live execution. The full three-limit and coefficient target is unchanged.

The current work investigates the covariant derivative of the compressed normal oscillator, a rigorously supported charged carrier with its operator Gram matrix controlled, and a direct physical multiblock extension. A separate task reconstructs and independently checks a proposed Schatten Riesz bound for the actual rectangular derivations before recording it as a theorem. That proposed bound has not yet entered the authoritative result. The root also tests finite-dimensional weighted-normal derivative examples and a covariance-freezing alternative. All writes remain in this unit or system temporary storage.

### Rectangular Riesz estimate

[ab-riesz-control.md](ab-riesz-control.md) reconstructs the rectangular estimate from a fresh finite-dimensional proof. For \(\delta_I X=A_IX-XB_I\), \(G=\sum_I\delta_I^2\ge c\), and \(b^2=\sum_I\|B_I\|_{\rm op}^2\), the shifted Riesz norm at \(\mu=64b^2\) is at most \(11/8+(12+1/\pi)/39<2\) on every Schatten space. The resolvent proof retains factor order and uses the safe column bound \(3b\), including below Schatten exponent two. A Gaussian unitary-conjugation semigroup on the block matrix algebra restricts to \(e^{-tG}\); interpolation gives gap decay \(e^{-ct/2}\) at exponents four and four-thirds. A positive Stieltjes integral removes the shift with factor \(\sqrt{1+128b^2/c}\).

Exact rectangular Schatten duality then bounds the actual normal projection by \(1+4(1+128b^2/c)\) in the column Schatten four norm. The root read all twenty-two source equations and the complete [independent review](ab-riesz-review.md), independently rechecking the ordered Neumann factorization, both scalar integrals, shift removal, degenerate spectator case and projection duality. This is an amplitude-independent pointwise operator bound, not a bound on Kato transport or an adaptive state. Its constants retain their \(n/q\) loss on the translated-expander scale; no complete recovery or thermal limit follows.

### Adaptive vacuum and quadratic generator

[adaptive-normal-vacuum.md](adaptive-normal-vacuum.md) bounds the covariant derivative of the actual compressed normal Gaussian, including the extrinsic variation of the normal kernel. The weighted intrinsic derivative is controlled by an inverse trace; the extrinsic derivative is controlled by \(\operatorname{Tr}p\), rather than the largest eigenvalue times the dimension. With the physical complex covariance \((2M\Omega)^{-1}\), its metric has coefficient \(1/4\) in complex trace. On the radial core and the translated-expander gap scale, the physical vacuum derivative costs \(O(nq+n^2/\Lambda^2)\).

The root independently constructed [adaptive-normal-derivative-obstruction.md](adaptive-normal-derivative-obstruction.md). At fixed corner rank four, spectator rank one and exact gap two, an explicit normal-compression derivative has entry \(-3R^2/4\) between eigenvalues \((5R^2+4)/2\) and three. Its vacuum metric grows at least as \((3\sqrt{30}/400)R\). The complete independent audit identifies only one other two-dimensional derivative block, whose metric is \(O(R^{-3})\), and therefore proves equality in the asymptotic coefficient. This excludes an amplitude-independent estimate at fixed gap. The example's radius grows as \(6R^2+4\); it is compatible with the radial-core trace estimate and does not test a full BFSS thermal limit.

[adaptive-quadratic-generator.md](adaptive-quadratic-generator.md) supplies the separate algebraic excitation estimate on the original fixed Schur carrier. Exact coordinate normal ordering retains the pair creator and annihilator. Their distinct output degrees make their squared norms add; a flavor covariance identity and a completely positive color map control the remaining pair term without a second occupation moment. The resulting bound is \(D+4a\ell+4(b+a/r)(C+n\ell)\), or \(D+14(b+a/r)C\) with at most \(r\le n/4\) rows. The mean-color Gram assumptions suffice directly, without a full directional Hilbert–Schmidt bound. The vacuum term \(D\) is retained exactly.

The root read all three complete proofs and their [vacuum](adaptive-normal-vacuum-review.md), [finite obstruction](adaptive-normal-derivative-obstruction-review.md), and [generator](adaptive-quadratic-generator-review.md) reviews. Independent rederivation checked the covariant compression sign, complex normalization, trace estimates, finite matrix elements, dilation factor order, flavor transposition, pair commutator, Casimir contraction and rank specialization. These results do not establish the actual charged squeeze's row/column and mean-color bounds. Normal support, the full tube metric, and physical interaction estimates remain separate requirements.

The root also inspected the complete [exact finite certificate](check-adaptive-normal-derivative.py). Its author-run pinned SymPy check verifies the entire normal derivative, including its vanishing orthogonal complement, the main asymptotic coefficient and the secondary \(R^{-3}/8\) term. This supplements the analytic proof; it does not test thermal or infinite-rank claims.

### Normal cutoff and operator Gram

[normal-screen-cutoff-obstruction.md](normal-screen-cutoff-obstruction.md) gives an actual positive-gap expander base at \(A=0\), where every step of the Kato frame acts trivially on the left color factor and the compressed adaptive precision is scalar. The permitted highest weight \((L,0,\ldots,-L)\), with \(L\sim q\sqrt n\) and \(C_\lambda\le32nq^2\), has two independent extreme-row Gamma radii. A tube cutoff of fixed width consequently has Gram norm at most \(\exp[-L\log n+O(L)]\), uniformly over every flavor rotation. The fixed-rank continuity extension gives a neighborhood of failure without asserting a rank-uniform neighborhood or actual Gibbs mass.

A scalar frequency large enough to retain a positive Gram bound makes that particular uncut Gaussian's kinetic energy grow faster than \(n^2\). The source separately proves the weaker universal cross-only angular lower bound \((L-8q)^2/(18Ma^2)\) for compact supported replacements. On the intended scale this is \(O(\zeta n^2/\Lambda^2)\), compatible with a small interface cost. Thus the evidence calls for a different carrier or a charge restriction justified from the actual input state; it is not a no-go theorem for physical recovery.

[normal-cutoff-gram.md](normal-cutoff-gram.md) proves a conditional pointwise operator lower Gram bound for an entire compactly supported source. A Gaussian polar comparison and sphere nets control each pulled-back Haar tail. Normalized Kraus maps define a trace-preserving physical mixture with entropy at least the input entropy plus \(\log(1-\varepsilon)\). The required intertwining holds for every Kraus map; covariance of an averaged density alone would not prove singlet support. Both occurrences of the small bad-set factor in the Gram derivative are retained, giving \(B_A\varepsilon^2/(1-\varepsilon)^3\) for its inverse-square-root derivative.

The full normal-support statement includes spectator normal coordinates and the relative center, with kinetic cost \(C[(q^3+1)/a^2+1/(qa^2)]/M\). Its radius uses a uniform gap lower bound and controls the geometric shape parameter. The generic Haar estimate still loses a factor \(\zeta\) in squared source radius: \(b^2t^2\lesssim\kappa^2\Lambda^2\zeta^2\). At the usual source kinetic scale, its cost cannot vanish together with the spectator classical cost. The actual source derivative, interaction energy and action of the inverse Gram on the input section remain distinct requirements.

The root read both complete sources and their [cutoff](normal-screen-cutoff-obstruction-review.md) and [Gram](normal-cutoff-gram-review.md) reviews. Independent checks covered the expander cross gap, genuine frame factorization, clipped fermion charge, exact Gamma shape and rate, Casimir sequence, angular kinetic coefficient, Haar exponential moment, channel entropy, noncommutative inverse-square-root derivative, all normal dimensions and the scale conflict. No full-sequence thermal limit is changed by these results.

### Direct physical multiblock correction

[physical-multiblock-dressing.md](physical-multiblock-dressing.md) constructs one exact singlet isometry for every fixed ordered collinear partition, using the complete nine-matrix slow Gaussian and all invariant slow fermion labels. The cross rotation uses the full boson-plus-fermion first resolvent; both pointwise rotations preserve the scalar density. The partial Vandermonde remains harmonic with every relative center retained. The complete physical compression differs from the original internal Gaussian energy by at most \(CK^2N^2(1+w^2+w^{-4})/R^3+o_{K,R,w}(N^2)\), uniformly in all positive block ranks at fixed parameters. The scalar regulator costs separately \(CN^2m^2(K^2R^2+w^{-1}+R^{-1})+o(N^2)\).

[multiblock-triangle-audit.md](multiblock-triangle-audit.md) independently derives the terms absent in two-block geometry. On an ordered color triple with gaps \(\alpha,\beta,\gamma=\alpha+\beta\), its quartic, first-resolvent, scalar orbital and fermion orbital coefficients are \(28/(\alpha\beta)\), \(-32/(\alpha\beta)\), \(4/(\alpha\beta)-8/\gamma^2\), and \(8/\gamma^2\), respectively, times \(n_an_bn_c/N\). The transverse spin selection makes only the two short-edge Yukawa coefficients sea-active, each with total excitation energy \(2\gamma\). The orbital selection instead leaves the long-edge charge. All four terms cancel. Pair coefficients use the restricted Casimir \(n_a+n_b\), and their nonscalar slow-label residue vanishes edge by edge.

[multiblock-rotation-bound.md](multiblock-rotation-bound.md) proves the complete derivative column estimates without a block-count loss. For a real symmetric contraction \(A\), an explicit mixed-unitary Clifford channel sends \(q(b)\) to \(q(AbA)\). The active grade maps are differences and averages of common unitary conjugations. Their one- and two-fast-leg decay, together with coordinate damping, gives \(5/(6R)\) in the cross rotation column and \(1/(2R)\) in the transverse internal rotation column. The one-particle bounds are \(27y/R\) and \(9a/R\). The physical proof separately retains the center diameter and compares the full conditional orbital covariance, producing its explicit \(K^2\) allowance.

The root read the complete physical proof, triangle calculation, rotation lemma, [physical review](physical-multiblock-dressing-review.md), and [rotation review](multiblock-rotation-bound-review.md), as well as the complete [exact triangle checker](check-multiblock-triangle.py). Independent rederivation checked the restricted pair trace, Majorana normalization and channel, excitation denominator, scalar Gaussian quadratic-form variance, all four triangle coefficients, full covariance perturbation, flat and orbital derivative families, odd-degree cancellation, cutoff tail and domain, and positive regulator. The durable symbolic checker was executed successfully by its author and physical reviewer; it is a coefficient certificate, not a remainder proof.

The theorem fixes the slow Gaussian bosonic amplitude. Its equal-fraction optimum remains \(w=2K^{-1/3}\) and \(E_{\rm G}/N^2\to27K^{-4/3}/4\); the retained entropy remains proportional to \(K^{-1}\). Thus no improved \(u^{3/4}\) exponent, \(O(m)\) ground envelope, arbitrary correlated-state comparison or thermal limit is established. The explicit \(K^2\) bound does not make the unquantified small remainder uniform in a jointly growing \(K(N)\).

### Compact reference carrier

[compact-screen-source.md](compact-screen-source.md) replaces the Gaussian bosonic factors by two independent matrix-ball weights, holomorphic on the positive coordinate set and antiholomorphic on the negative set. The invariant weighted Gram is a scalar on each complete color-flavor Schur factor, so normalization is an exact equivariant isometry before restricting to the original Cartan component and coupling unchanged cross fermions. The concatenated matrix has deterministic operator norm at most \(a\), while every relative charge and inner product is preserved.

For \(K=Z(1-Z^*Z)^{-1}Z^*\), the two integration-by-parts identities are \(p\,\mathbb E\operatorname{Tr}K=nr+\ell\) and \(p^2\mathbb E\operatorname{Tr}K^2=p(n+r)\mathbb E\operatorname{Tr}K+p\mathbb E(\operatorname{Tr}K)^2+r\ell+c_n(\alpha)\). Holomorphic harmonicity cancels the polynomial-gradient terms of the weighted kinetic form. Choosing \(p=2r\) gives a bound linear in the color Casimir; adding the two independent factors yields \(T_{\rm ref}\le C(nq+C_\lambda/n)/a^2\). This does not divide by the small retained mass of a truncated Gaussian.

The root read all sixteen equations and the complete [independent review](compact-screen-source-review.md), checking the matrix derivative indices, Casimir contraction, real gradient normalization, boundary form domain, positive-negative factorization, exact scalar Gram, total charge and degree relation. The review also derives the same moment formula independently from the weighted Laplacian. At \(n=r=1\), the root checked that the single-factor kinetic numerator reduces to the exact \(2(\ell+1)(\ell+3)\).

This closes the compact charged source problem in the reference space only. Its scale is compatible with the physical tube radius before normal transport. The generic Haar transport estimate still forces a smaller radius and an incompatible vacuum cost; the new determinant weight also requires its own complete derivative estimate. A native construction in the actual normal fiber or stronger use of the rectangular structure remains necessary.

### Charged derivative on a radial core

[adaptive-charged-derivative-obstruction.md](adaptive-charged-derivative-obstruction.md) strengthens the fixed-rank vacuum example for the prescribed Kato frame followed by a positive-quarter-power squeeze. At \(A_9=0\) its exact frame is \((1-UU^*,-iU^*)^{\mathsf T}\), with \(U=L_8G^{-1/2}\). The covariant logarithmic squeeze derivative has a skew part whose normalized flavor trace contains opposite diagonal color entries of size \(k_R/8\), where \(k_R/\sqrt R\to(3/20)(5/6)^{1/4}\). The only other diagonal trace contribution is \(O(R^{-5/2})\).

The pulled-back actual normal derivative is exactly \(\mathsf D(J-\alpha)\), where \(J=(\nabla F^{1/4})F^{-1/4}\) and \(\alpha=V^*\partial V\). The latter is uniformly bounded at fixed cross gap; it is not conjugated by the large squeeze in this expression. A fixed input vector with equal positive and negative boson occupations in the two affected colors has a passive expectation proportional to \(\ell k_R\), surviving the common flavor average. Jensen gives an \(\ell^2R\) derivative lower bound. The example uses the exact clipped boson–fermion Cartan component with weight \((\ell+8q,0,\ldots,-\ell-8q)\), rather than merely a formal boson state of comparable Casimir.

With \(R=\sqrt n\), \(q=\zeta n\), \(\ell=\lfloor\zeta^2n^{3/2}\rfloor\), fixed rational \(0<\zeta\le1/64\), and \(M=n+q\), the radial trace is \(7n\), the cross gap is at least one and \(C_\lambda/n^3\to2\zeta^4\). The physical derivative divided by \(n^2\) nevertheless grows at least as a positive constant times \(\sqrt n\). This disproves the proposed uniform derivative error for this particular isometry under just those hypotheses.

The root read all twenty-one equations and the complete [independent review](adaptive-charged-derivative-review.md). Independent checks verified the Kato sign, both invariant compression planes, noncommutative fourth-root derivative, exact color mean, unamplified connection term, original carrier normalization and clipping, Haar expectation, Jensen step and rank coefficient. The example takes \(B=0\), so it does not yet test the additional irreducible spectator adjoint-gap hypothesis. It also does not prohibit covariance-equivalent choices of input unitary, compensating input derivatives, actual-state correlation estimates, or a different compact normal carrier. No integrated physical energy divergence or thermal counterexample follows.

### Native weight under a general frame

[native-normal-frame-obstruction.md](native-normal-frame-obstruction.md) tests a proposed direct replacement of the reference weight by a determinant weight in the output matrix ball. A coordinate Hilbert–Schmidt isometry sends the \(d^2\) variables of each positive and negative determinant into two separate output rows. The native weight is invariant under both row phases, leaving phase charges \(dk\) and \(-dk\). Their two orthogonal vector fields have lengths at most \(a\), so the kinetic Rayleigh quotient is at least \(d^2k^2/(2Ma^2)\).

For \(n=u^{10}\), \(q=u^8\), \(d=u^4\), \(k=u^{11}\), the original clipped label \(\lambda=((k+8q)^d,0,\ldots,-(k+8q)^d)\) has \(C_\lambda\le12nq^2<32nq^2\). The kinetic lower bound is \(u^{20}/(4a^2)\), whereas even the relaxed comparison \(a^{-2}(nq+C_\lambda/q)\) is at most \(13u^{18}/a^2\). Thus neither proposed rank-uniform comparison follows from Hilbert–Schmidt isometry and native support alone.

The root read all fifteen equations and the complete [independent review](native-normal-frame-obstruction-review.md), checking the mixed complexified color generator, actual clipped fermion filling, harmonicity, coordinate capacity, Sobolev boundary, phase Cauchy inequalities and all powers of the admissible sequence. Exact normalization does not avoid the test: \(G^{-1/2}KG^{-1/2}\le BI\) is equivalent to \(K\le BG\), so the unnormalized polynomial Rayleigh quotient suffices without an eigenvector claim for \(G\).

This is a deliberately general coordinate frame, not a realized Sylvester normal kernel. The row-phase eigenvector argument also need not survive a common flavor rotation, so it does not exclude a flavor-averaged native Gram channel. The next constructive target retains that averaging or the actual rectangular structure; the result does not assign Gibbs mass to the displayed charge labels.

### Charged derivative with both geometric gaps

[adaptive-expander-derivative-obstruction.md](adaptive-expander-derivative-obstruction.md) removes the missing spectator-gap hypothesis from the charged derivative test. Two expander unitaries supply four Hermitian spectator matrices in spatial coordinates disjoint from the three corner matrices, with exact square sum \(dI\). Compensating scalar centers make the complete physical tuple traceless without changing the cross map or the retained internal adaptive precision. Thus the actual cross gap is at least \(1+d\), the spectator adjoint gap is at least \(2d(1-\rho)\), and both the retained and complete radial bounds are uniform in rank.

The orbit-column reduction is exact even for noncommuting spectators. A scalar high block \(F_h(R)\) obeys \(R^{-2}F_h(R)\to C_d>0\), while its paired low block has eigenvalue three. The fourth-root divided difference cancels the factor \(F_h-3I\) in the covariant derivative. The surviving passive color difference has normalized flavor mean \(i\mu_d(R)\), with \(\mu_d(R)/\sqrt R\to\gamma_d>0\) independent of spectator rank. The original clipped carrier therefore has physical derivative divided by \(n^2\) growing at least as \(\gamma_d^2\zeta^4\sqrt n/[2(1+\zeta)]\) on the same fixed radial core.

The root read all nineteen source equations, the complete [independent review](adaptive-expander-derivative-review.md), and the complete [finite matrix check](check-adaptive-expander-derivative.py). Independent rederivation verified the total-trace compensation, both gaps, scalar block invariance, noncommutative functional-calculus order, off-diagonal sign, small first-column contribution, complete flavor trace and asymptotic coefficient. The root also opened [Hastings's original paper](https://arxiv.org/pdf/0706.0556) and checked page two's Hermitian \(D=4\) theorem, which provides the required pair at every sufficiently large rank. The author-run finite script passes twelve noncommuting cases with maximum formula discrepancy \(7.272\cdot10^{-15}\); that numerical check does not replace the expander existence theorem.

This result excludes the uniform derivative-error estimate for the specified uncut positive-quarter-power isometry even with both geometric gaps. It remains pointwise in the base and leaves covariance-preserving input unitaries, compensating corner derivatives, support-modified carriers and actual-state estimates open. The independent canonical audit also corrected the multiblock journal wording to assign the full first resolvent only to the cross rotation; both rotations preserve the scalar density. It clarified the existential quantifier in the general-frame obstruction and repeated the fixed \(w,R\) hypotheses in the multiblock status.

### Actual frame endpoint and finite realization

[tree-normal-frame-obstruction.md](tree-normal-frame-obstruction.md) proves a deterministic matrix-operator-norm obstruction for the actual imaginary-coordinate Kato frame. When \(L_9=0\), its endpoint is exactly \(VY=((1-LG^{-1}L^*)Y,-iG^{-1/2}L^*Y)\). For the real and imaginary parts of three free-group generators, the complete Hilbert–Schmidt Laplacian is a direct sum of the six-regular-tree Laplacian, with gap \(6-2\sqrt5\). An explicit bounded finite-rank edge field has divergence six at the root, four inside its radius-\(R\) ball and minus one on its boundary. The exact Green function controls the negative shell, while the rate-six walk gives a positive inverse-square-root contribution growing as \(\sqrt R\).

Its input row and column norms are at most \(\sqrt3\), while the ninth frame component is at least \(2\sqrt{R/(3\pi)}-9/(4\sqrt\pi)\). The left square sum is exactly \(3I\), making the adaptive map a fixed scalar multiple of this frame in the infinite model. No infinite-dimensional Gaussian or thermal trace is used.

[expander-free-approximation.md](expander-free-approximation.md) supplies the necessary finite realization. An elementary adaptive Haar-query argument makes a fixed word orbit nearly orthonormal with probability tending to one. Intersecting that event, vanishing normalized traces, and the paired \(D=6\) expander event gives traceless bounded spectators with adjoint gap \(6/5\). The small Krylov corner is padded with trace-balancing scalar blocks and a seventh-coordinate mass. The absolute-value commutator inequality yields a full rectangular gap \(\min(3/10,K_0/4)\), while the total corner radius is at most any prescribed \(K_0n\) and the ratio \(q/n\) approaches any fixed positive \(\zeta\le1\), exactly for rational \(\zeta\).

Local action convergence and common spectral intervals transfer inverse square roots, the specified frame and the entire compressed adaptive fourth root in Hilbert–Schmidt norm. Finite-boundary covariance is not replaced by a scalar. Fixing each tree witness before selecting the finite rank transfers its large ninth component, proving that no rank-uniform row or column endpoint bound exists under these deterministic hypotheses.

The root read both complete proofs and their [tree](tree-normal-frame-review.md) and [finite](expander-free-review.md) reviews. Independent checks covered the Kato phase, all Hilbert–Schmidt orbit summands, edge-flow signs, exact Green function, negative-shell occupation, Haar deferred decisions and stopped recurrence, trace-balanced padding, absolute-value gap, full compressed functional calculus and both matrix endpoint norms. The primary [Hastings result](https://arxiv.org/pdf/0706.0556) checked by the root includes \(D=6\), with \(\sqrt5/3<4/5\), as required here.

The counterexample is for the specified frame and adaptive coordinate map on deterministic base points. The basic finite corner is reducible and no Gibbs probability is assigned to its bad input. Another frame, a flavor-averaged support estimate, a native carrier, or an actual-state estimate remains possible. The proof leaves all established finite-\(p\) Schatten bounds and the complete thermal target unchanged.

### Native compact vacuum and charged reduction

[native-screen-energy.md](native-screen-energy.md) imposes the determinant weight directly on the actual matrix-ball image of any complex Hilbert–Schmidt isometry. Positivity of the ambient Hessian of minus log determinant permits comparison of its subspace Laplacian with the full matrix Laplacian. Radial integration and a Cauchy estimate absorb the remaining squared resolvent moment. For the actual cross dimensions \(r=8q\), \(s=9q\), with \(9q\le n\), the physical vertical kinetic energy is at most \(17nq/a^2\). Tensoring the already controlled spectator and relative scalar factors, with a fixed allocation of the support radius, gives a normalized full normal vacuum with cost \(Cnq/a^2\).

For a harmonic homogeneous carrier, the polynomial-gradient cross term cancels exactly, but a weighted polynomial derivative form remains in the moment identity. The full flavor-averaged operator inequality retains that form and its exact Gram. On \(C_\lambda\le32nq^2\), the sufficient missing estimate is \(\mathsf D\le Cn^2q\,a^{-2}\mathsf G\). Right flavor invariance does not make the native weighted color action unitary, so the untransported Schur Casimir identity cannot be inserted into this step.

[flavor-native-charge-cost.md](flavor-native-charge-cost.md) packs complete selected input color rows, including every flavor, into two physical output columns. The two column phases remain eigenfields after every common flavor rotation. Their kinetic lower bound survives normalization by the averaged Gram. For unrestricted labels the example forces an \(n/q\) loss relative to the reference charge coefficient. For its explicit admissible sequence \(q=u^4,n=8u^5,d=u,k=u^6\), however, the lower bound has only the allowed vacuum size \(u^9/a^2\); it does not refute the proposed hard-charge estimate.

The root read both complete sources, their sixteen and thirteen numbered equations, and both [vacuum](native-screen-energy-review.md) and [charged](flavor-native-charge-cost-review.md) reviews. Independent checks covered the ambient Hessian trace, real-gradient factors, Sobolev boundary and integration by parts, full normal radius allocation, harmonic cancellation, operator scaling, column capacity and phase invariance, averaged Gram test vector, exact clipped fermion matching, and both distinct charge regimes. No corner derivative, Gram derivative, entropy-channel or complete interacting-energy estimate is inferred from these vertical results. The native averaged charged gradient is the constructive next target.

### Endpoint obstruction with macroscopic irreducibility

[macroscopic-frame-obstruction.md](macroscopic-frame-obstruction.md) replaces only the large scalar padding block in the finite tree approximation by a scaled six-coordinate expander. With \(a^2=K_0/12\), the bulk expander and the existing seventh-coordinate mass use at most \(3K_0n/4+o(n)\) of the radial budget. The low-row rectangular gap is unchanged; the padding gap still follows from the seventh coordinate alone, without commutation of the new bulk matrices.

For a rank-\(s\) corner projection with bulk compression \(Q\), the exact block identities imply \(\operatorname{Tr}Q^2-(\operatorname{Tr}Q)^2/(n-k)\ge s-2k-s^2/(n-k)\). Since the witness block has \(k=o(n)\), this is uniformly at least \(s/3\) for \(\eta n\le s\le n/2\). Complement symmetry and the bulk gap prove \(\sum_I\|[A_I,P]\|_2^2\ge K_0\eta n/30\) on the entire macroscopic interval. The separate interval \(q/2\le s\le q\), for \(n\ge2q\), has the explicit bound \(K_0q/60\).

The low-row subspace reduces every rectangular coefficient, the entire imaginary-coordinate Kato path and the adaptive precision. All restricted operators are exactly unchanged by the bulk modification. Functional calculus therefore preserves the full compressed fourth root, and every finite endpoint witness transfers with the same row and column divergence. The root read all fifteen equations and the complete [independent review](macroscopic-frame-review.md), rechecking the odd-dimensional mass padding, radial margin, projection variance, complement range, exact reducing-subspace identities and simultaneous norm transfer.

Enlarging the radial constant and decreasing the leakage threshold in the existing Gibbs theorem only shrinks its bad event. The constructed sequence lies in a compatible resulting good event. This demonstrates failure of a uniform pointwise estimate even with macroscopic irreducibility; it gives no probability lower bound for the bad frame configurations. A Gibbs-weighted estimate, native carrier or different frame remains open, and no thermal conclusion is changed.

### Harmonic carrier and passive connection

[harmonic-adaptive-generator.md](harmonic-adaptive-generator.md) uses the original carrier's common kernel of all color-pair annihilators. The mean Hermitian coefficient therefore contributes no pair-annihilation term; its creator is retained through the exact commutator. A completely positive color map controls the traceless flavor contraction without a mean-Hermitian directional hypothesis. The mean anti-Hermitian family alone needs a Gram bound \(b_K\). The joint mixed Casimir improves its coefficient, giving \(D+(b_K+12a/r)C_\lambda\) on the clipped Cartan component in the stated row range.

A smooth color unitary can set the mean skew coefficient to zero at one point. Its two square sums are then at most \(4a\), giving the pointwise bound \(D+48aC/r\). This is a changed carrier map, not a reduction in the energy of a fixed section when its input is transformed inversely. An open-set gauge would require a quantitative connection argument and the appropriate equivariance.

[dilation-connection-obstruction.md](dilation-connection-obstruction.md) derives the actual logarithmic coefficient \(J=dB\,B^{-1}-B\alpha B^{-1}\), retaining the input derivative. Under \(B\mapsto OB\), its skew part transforms as \(K\mapsto dO\,O^*+OKO^*\). Its right-convention curvature is \(dK-K\wedge K=S\wedge S-\tfrac12(BF_\alpha B^{-1}+B^{-1}F_\alpha B)\). A scalar-precision actual normal family has nonzero normal curvature, so exact elimination of the full passive connection is impossible there.

On the separate constant-normal submanifold \(A_9=A\), equivariance at a simple-spectrum point makes \(O\) color diagonal. Exact flavor-mean removal on every color orbit direction would identify the positive kernel \(\operatorname{sech}(\log b_i-\log b_j)\) with a Gram of \(n\) unitary \(r\times r\) matrices. The kernel has rank \(n\), whereas that Gram has rank at most \(r^2\). This proves an exact obstruction for \(n>r^2\), together with a possibly very small directional residual bound. It neither gives a detrimental rank dependence nor applies that rank condition to \(r=8q\) proportional to \(n\).

The root read both complete sources, all twenty-two and twenty-nine numbered equations, and both [harmonic](harmonic-adaptive-generator-review.md) and [connection](dilation-connection-obstruction-review.md) reviews. Independent checks verified the transposed color completely positive map, orthogonal output bidegrees, exact vacuum term, mixed Casimir, all constants, pullback order and curvature sign, actual normal curvature, spectral stabilizer, exponential Gram representation and unit root normalization. The independent canonical auditor also required the explicit \(9q\le n\) hypothesis beside the native vacuum's numerical constant \(17\); both canonical occurrences now state it. No full derivative or supported physical recovery is inferred from this algebra.

### Cayley repair and its fixed-parameter limit

[cayley-adaptive-gauge.md](cayley-adaptive-gauge.md) gives the global smooth equivariant unitary \(O_y(B)=i(B-iy)(B+iy)^{-1}\), \(B=F^{1/4}\), and the modified dilation \(O_y(B)B\). It preserves the normalized vacuum exactly. Since the unitary commutes with the one-particle frequency, every oscillator expectation is also unchanged; the arbitrary-contraction quartic upper bound continues to apply. Its derivative includes the differentiated unitary and the unamplified actual normal connection.

At the original two charged-obstruction families, choose the fixed parameter \(y=3^{1/4}\). The high-low passive block becomes real antisymmetric. Its complete flavor mean vanishes, including in the actual noncommuting expander construction; the remaining orbit column contributes only \(O_d(R^{-5/2})\) to that mean. The full coefficient has square norm \(C_dR\), the passive mean has squared Hilbert–Schmidt norm \(C_d\), and the exact vacuum trace is \(C_dqR\). The harmonic carrier lemma gives \(C_d[qR+(1+R/q)C_\lambda]\) for the specified unit corner direction. Dividing by \(2Mn^2\) on the original sequence bounds its limit superior by \(C_d\zeta^4\).

The same proof tests the entire class of fixed scalar Cayley parameters. Multiplying both small corner edges by a fixed \(\sigma>0\) changes the low fourth root to \(z_\sigma=(1+2\sigma^2)^{1/4}\). The growing passive color coefficient is multiplied asymptotically by \(\eta_y(z_\sigma)=(z_\sigma^2-y^2)/(z_\sigma^2+y^2)\). Every fixed \(y\) misses at least one of \(\sigma=1,2\). The corresponding full physical derivative, divided by \(n^2\), again grows at least as a positive constant times \(\sqrt n\), while both tested families have common cross and spectator gaps and retained corner radius squared at most \(9n\). The complete physical radius also includes the spectator and trace-compensating centers, and is bounded by \(9n+qd\).

The root read all thirty-two equations, the entire [independent review](cayley-adaptive-gauge-review.md), and the complete [maintained matrix checker](check-cayley-adaptive-gauge.py). Independent rederivation checked the spectral divided differences, coordinate order, both invariant blocks, complete flavor trace with complex spectator entries, connection normalization, harmonic application, rescaled low frequency, residual sign and asymptotic coefficient. The author and reviewer ran thirty full-matrix cases with \(\sigma=1,2\), zero and noncommuting spectators, and three amplitudes; the maximum mean-matrix discrepancy was \(3.959\cdot10^{-15}\). The check covers the covariant coefficient \(J\), not the Kato connection, Fock estimate or full tube derivative.

This is a successful fixed-direction repair and a rigorous limit on the fixed-parameter class, not a summed derivative estimate on the entire radial core. The next constructive work keeps the harmonic improvement while testing sharper color completely positive map bounds, adaptive or flavor-mixing factors, native charged gradients and simultaneous corner-fiber Ward identities. The full thermal target remains open.

### Native Gram Ward identity

[native-screen-ward.md](native-screen-ward.md) proves the exact simultaneous color Ward identity for the common flavor-averaged native operator and its full Gram normalization. In fixed reference coordinates, its real-weight map obeys \(\mathsf B^*d\mathsf B=\tfrac12d\mathsf G\). With \(\mathsf H=\mathsf G^{1/2}\), the normalized isometry has connection \(\alpha=\tfrac12[\mathsf H^{-1},d\mathsf H]\) and positive orthogonal derivative form \(\mathsf H^{-1}[(d\mathsf B)^*d\mathsf B-\tfrac14(d\mathsf G)\mathsf G^{-1}(d\mathsf G)]\mathsf H^{-1}\). The exact product derivative separates those two terms from the original input derivative.

Along color orbits, covariance gives \(D_{X_t}\mathsf H=[\tau_E(t),\mathsf H]\), so the induced connection has the eigenvalue-contrast coefficient \((h_i-h_j)^2/(2h_ih_j)\). The color-angular derivative also retains the actual orbit inertia and omits directions changing the reference Gram \(Y^*Y\). These facts prevent a direct replacement of the full native polynomial gradient by an unweighted input Casimir. Physical normal-frame and tube-density derivatives remain additional terms outside this fixed-reference identity.

[covariant-native-obstruction.md](covariant-native-obstruction.md) checks the limitation with an integrated construction. A principal corner orbit has a genuine open product tube; extending the generic bad coordinate frame by color conjugation yields a smooth covariant family there. Its pointwise operator-Gram normalization maps a compactly supported exact singlet-paired input to the same rotated bad fiber at every base point. The original \(u^{20}/(4a^2)\) vertical lower bound consequently survives integration. The input kinetic is finite and independent of \(a\), but need not be uniformly \(O(n^2)\). Choosing a sufficiently small radius only after fixing that input disproves a comparison constant uniform in rank and all positive radii for this unaveraged generic class.

The root read all twenty-two Ward equations, all eighteen obstruction equations, and their complete [Ward](native-screen-ward-review.md) and [covariant](covariant-native-review.md) reviews. Independent checks covered the covariance signs, positive Gram regularity, induced connection, ordered positive remainder, orbit metric, omitted polynomial directions, principal-tube injectivity and volume, center descent, exact Schur singlet normalization, homogeneous Gram scaling, fixed-radius-independent input and the order of the final quantifiers. The generic obstruction has neither an actual Sylvester realization nor a right flavor average and makes no actual Gibbs assertion.

The independent Cayley canonical audit also clarified that the common \(9n\) bound is the retained corner radius; the full physical bound is \(9n+qd\). Both source conclusions were already correctly qualified. These exact Ward identities now specify the operator and correlated-input estimates needed by a constructive coupled argument; they do not settle them.

### Compact native vacuum with its moving derivative

[native-screen-inverse-moment.md](native-screen-inverse-moment.md) proves an ambient score inequality on every central complex linear section of the matrix ball. Extend the determinant density by zero and integrate over affine translates of the section. The density is even, log-concave and \(C^2\) at the chosen exponent. Its marginal is even and log-concave, hence maximal at the zero translate; differentiating that maximum recovers the transverse score components missing from section integration by parts. Together they give \(p\,\mathbb E[\nabla u\otimes\nabla u]\preceq\mathbb E\operatorname{Hess}u\).

The ambient identities \(|\nabla u|^2=4U\), \(\Delta u=4[ns+(n+s)T+T^2]\), \(p\,\mathbb ET=d\), and \(T^2\le s(U-T)\) yield \(\mathbb EU\le(ns+nd/p)/(p-s)\). At \(s=9q,d=8nq,p=18q\), with \(9q\le n\), this is \(n+4n^2/(81q)\le13n^2/(81q)\). The proof uses no color or flavor invariance of the section. The root read the complete eighteen-equation source and [review](native-screen-inverse-moment-review.md), and checked Theorem 6 on printed page 342 of [Prékopa's original paper](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf) directly.

[native-screen-corner-derivative.md](native-screen-corner-derivative.md) applies that inverse moment to the actual normal shape derivative \(\nabla_H Z=-LG^{-1}D_H^*Z\). Real traceless Hermitian completeness and the deterministic operator-norm support give the sum of squared shape scores at most \(36U/c\). Differentiating the scalar normalization centers each score exactly. The resulting raw corner derivative is at most \(468n^2q/c\), hence its physical cost is at most \(234nq/c\). The same ambient moment improves the vertical cross bound from \(17nq/a^2\) to \(13nq/a^2\), on the identical normalized vacuum.

Reality and normalization make the entire vacuum Berry inner product zero. Consequently tensoring an arbitrary corner or fermion section with this vacuum has an exact sum of input and vacuum derivative energies, with input coefficient one before the tube metric is applied. Fixed spectator normal and relative scalar factors complete the full normal support, add no corner derivative, and keep vertical cost \(Cnq/a^2\). The cross radius reduction by three does not change its radius-independent corner bound.

The root read all eighteen corner equations, the vertical refinement and the complete [independent review](native-screen-corner-derivative-review.md), rechecking the geometric connection sign, color completeness, physical kinetic factors, scalar Gram centering, zero cross term, boundary differentiability and fixed-factor completion. The review also supplies a distinct Brascamp–Lieb proof of the ambient score inequality using a Hessian projection. The root checked its convex-boundary input in [Kolesnikov–Milman, Theorem 1.2(1) and Remark 1.3](https://arxiv.org/pdf/1310.2526).

This is one compatible compact vacuum with both vertical and moving corner kinetic bounds. It does not bound a charged operator Gram, supply the missing charged polynomial-gradient inequality, or include the whole tube Hamiltonian. The canonical completion audit remains negative.

The independent Ward audit corrected one regularity overstatement: all-orders color-orbit smoothness now applies only to the finite-dimensional Gram functions and their inverses. The real-weight maps into the function space use only the proved continuous first derivatives. The source and its review were corrected and read back; all Ward formulas and canonical conclusions remain unchanged.

### Exact harmonic CP form

[harmonic-cp-generator.md](harmonic-cp-generator.md) keeps the Hilbert–Schmidt operator norms of the actual color completely positive maps and the exact combined one-body color matrix. Jointly contracting the two passive orientations on the harmonic carrier leaves a negative mixed-color square, rather than the loss from a squared triangle inequality. The resulting bound is \(D+\mathcal M_K+[\lambda_K C+2\lambda_S\sqrt{c_\alpha c_\beta}]/(r^2-1)+\mathfrak h_{\alpha,\beta}(R)\). The positive part of \(R\) admits both a degree bound and a Hilbert–Schmidt bound multiplied by the square root of the sector Casimir.

For a common off-diagonal color support, the CP norm is at most \(\sqrt{b_Pb_Q}\), while the direct square norm is \(\max(b_P,b_Q)\). The exact linear contraction vanishes for this support. Both matrix-space block decompositions are controlled, including the rectangular off-diagonal map; addition is asserted only for disjoint Kraus subfamilies.

The root read all thirty-one source equations, the entire [independent review](harmonic-cp-generator-review.md), and the complete [symbolic checker](check-harmonic-cp-generator.py). Independent rederivation checked the color transpose, both Haar contractions, harmonic compression, the one-body correction \(rB_K-E_K\), orthogonal output bidegrees, Casimir bounds, positive-part bound and rectangular CP estimate. The author and reviewer ran the exact script successfully: both compressed identities hold on the full twelve-dimensional tested harmonic kernel and fail unrestrictedly, and a three-color example saturates the strict CP improvement. No particular actual-frame norm follows from this algebra alone.

The independent native-vacuum audit also identified an omitted hypothesis only in the full-normal completion: the stated spectator normal dimension requires a fixed irreducible spectator, equivalently a positive adjoint gap. The corner source, its review and canonical statement now specify that regular-chart hypothesis. The cross-normal constants \(13\) and \(234\) continue to require only their stated cross gap and rank range.

### Summed derivative on the explicit family

[summed-cayley-family.md](summed-cayley-family.md) proves the full sum over all nine traceless Hermitian corner directions for the zero-spectator radial family, bounded through the larger full Hermitian sum. Its covariant coefficient splits into finitely many exceptional-color directions, exceptional-to-bulk roots and scalar-flavor bulk directions. The CP maps have norms at most \(CrR\sqrt n\); the Hermitian one-body matrix has Hilbert–Schmidt norm at most \(C(nR+n^{3/2})\), and the vacuum trace is at most \(Cr(nR+n^2)\).

[summed-cayley-local-gauge.md](summed-cayley-local-gauge.md) supplies a single smooth equivariant color unitary, equal to the identity along the entire radial-orbit family. An actual variable-width tubular extension prescribes its normal first derivative. The remaining tangent mean is bounded in the actual orbit metric: the high compressed subspace has only physical high-color image, the low subspace has high-color leakage \(O(R^{-1})\), and the high/low color orbit gap compensates the dilation ratio. In the radial direction the moving spectral-basis terms cancel the actual frame connection exactly. Thus the construction is not a collection of independently chosen pointwise jets.

On the original harmonic carrier the total derivative is at most
\[
C\left[r(n^2+nR)+\left(1+\frac{n+R\sqrt n}{r}\right)C_\lambda
+(nR+n^{3/2})\sqrt{C_\lambda}\right].
\]
At \(R=\sqrt n\), \(r=8q\le n/4\) and \(C_\lambda\le32nq^2\), division by \(2(n+q)n^2\) gives \(Cq/n\). The same map preserves the Gaussian covariance, and its static value on the family remains the matched Cayley map.

The root read both twenty-three-equation sources, both complete [family](summed-cayley-family-review.md) and [local-gauge](summed-cayley-local-gauge-review.md) reviews, and both complete [summed](check-summed-cayley-gauge.py) and [local](check-summed-cayley-local-gauge.py) scripts. Independent checks covered the spectral pairs, extrinsic compression, finite spectral divided differences, color support, CP square sums, exact one-body trace, orbit stabilizer and metric, physical high-color leakage, radial connection sign, compatible normal jets and the final hard-charge scaling. The full-Hermitian nine-direction matrix checks and eight radial/spectral plus forty orbit tests were run successfully by the authors and reviewers. The scripts supplement the proofs and do not test the abstract tubular extension or full physical energy.

The neighborhood width is not controlled uniformly and the derivative estimate is only at the displayed family points. The spectator is zero; the high physical-color leakage property fails for the earlier expander family. No supported carrier, whole-core comparison, Gibbs weight or thermal limit is inferred. This completes this bounded gauge branch for the present continuation.

### Native charged partial closure

[native-radial-absorption.md](native-radial-absorption.md) uses the exact harmonic identity \(\mathcal E_P=(p^2/4)\mathbb E_P|\nabla u|^2\) and a weighted Hardy calculation. At \(L\le64q^2\), \(D_0=8nq\ge72q^2\), the radial polynomial-gradient part is at most \(\mathcal E_P/8\), leaving \(\mathsf E\le(8/3)(\mathsf D_{\rm ang}+Q_a\mathsf G)\). The remaining angular gradient is on the entire Euclidean sphere and includes directions changing the matrix column space.

A second radial identity gives \(p\mathbb ET=N\), \(\mathbb EU=p\,\operatorname{Var}(T)\), with \(N=D_0+L\). Since \(U\le T^2+T\), it follows that \(\mathbb EU\le N(N+p)/[p(p-1)]\). Projection of the ambient determinant score and harmonicity give the complete relative bound \(\mathsf K\le pN(N+p)\mathsf G/[4M(p-1)a^2]\). At the physical hard cutoff this is \(\mathsf K\le81nq^2a^{-2}\mathsf G\), valid for every complex Hilbert–Schmidt frame and every vector in the same-degree carrier, before or after flavor averaging. This is a proved weaker kinetic bound; it still loses a factor \(q\) and does not automatically handle different-degree Gram cross terms.

[native-mixed-screen.md](native-mixed-screen.md) establishes the desired native gradient scale on the full rectangular matrix ball for the original mixed trace-free coefficient carrier. A highest coefficient has disjoint positive and negative flavor supports; replacing its antiholomorphic factor by the holomorphic one preserves its pointwise squared modulus and gradient. Matrix-ball integration by parts bounds the holomorphic derivative by its total color Casimir plus \((p+r)L\). The tensor Casimir is at most twice the sum of the two original Casimirs, and joint \(U(n)\times U(r)\) irreducibility extends the estimate to the entire mixed carrier.

The independent sharper calculation realizes the determinant density as a Haar-unitary block law with \(t=n+r+p\). Its norm relative to the formal Fischer norm is exactly \([h_\alpha h_\beta\dim_t(\alpha,\beta)]^{-1}\). Removing one tensor box preserves both mixed trace kernels; Weyl dimension ratios and a normal-ordered holomorphic Casimir identity give \(D_{p,a}\le[c_n(\mu)+(p+r)L]/a^2\). Both arguments feed the same determinant kinetic identity and boundary approximation.

At the actual scalar corner \(A=0\), the normal frame is \(Y\mapsto Yv_B^*\) for an isometry onto the spectator row kernel. It preserves the matrix operator norm and determinant weight exactly. With \(r=8q,p=18q,9q\le n\), the conservative primary bounds are \(\mathsf D\le8C_\lambda a^{-2}\mathsf G\) and \(T_{\rm cross}\le(11nq+5C_\lambda/n)/a^2\); the sharper norm proof improves the two charge constants to \(7\) and \(4\). The unchanged physical fermion coupling and external correlations are included. This remains a fixed-fiber result without a corner-neighborhood or moving-Gram estimate.

The root read all fifteen radial equations and all twenty-four mixed-carrier equations, both complete [radial](native-radial-absorption-review.md) and [mixed](native-mixed-screen-review.md) reviews, and the unnumbered short proof and refinement. Independent rederivation checked Hardy absorption, both barrier moments, boundary flux, operator normalization, highest-coefficient support, holomorphic divergence, joint irreducibility, Haar-block density, hook factors, matching derivative branches, content weights, kinetic absorption and the physical constants. Both proofs and their limitations pass. The general native charged angular estimate and its moving operator Gram remain open.

### Mesoscopic physical recovery

[mesoscopic-normal-recovery.md](mesoscopic-normal-recovery.md) now assembles one actual full \(SU(n+q)\)-singlet state from an \(SU(n)\)-invariant, possibly charged corner input. For fixed \(A_0,K,E_0,m>0\), its hypotheses are \(9q\le n\), \(q^2\le A_0n\), radial support \(R_A^2\le Kn\), hard charge \(C_2\le32nq^2\), finite entropy and ambient corner energy at most \(E_0n^2\). The input Hamiltonian notation explicitly means the ambient quadratic form with the original terms and regulator; the output uses the prescribed full-singlet restriction.

[mesoscopic-screen-cutoff.md](mesoscopic-screen-cutoff.md) uses one isotropic Gaussian on all \(16nq+8(q^2-1)+9\) real normal coordinates and one actual full-block operator-norm cutoff. Gaussian hypercontractivity bounds every vector in the entire polynomial band \(L\le64q^2\), including mixed degrees and external correlations. At frequency \(\omega\) proportional to \(a^{-2}(1+q^2/n)\), with physical Gaussian precision \(M\omega\), the lost squared norm is at most \(e^{-2n}\) for every actual Hilbert–Schmidt frame. Each flavor branch receives its own whole-screen Gram inverse; the original corner fermions remain an external identity factor. The vertical kinetic cost is \(Cnq(1+q^2/n)/a^2\). The root checked Corollaries 4.1–4.2 on printed pages 1073–1074 of Gross's original hypercontractivity paper against the used Gaussian convention.

[mesoscopic-corner-derivative.md](mesoscopic-corner-derivative.md) controls the entire charge direct sum. The leading flavor-averaged derivative is \(CC_\lambda/(qc)\) in physical units. The cutoff Gram derivative has the squared-tail factor \(e^{-4n}\), and a finite-band unaveraged bound controls the small noncommuting Gram distortion before flavor averaging. The horizontal cutoff derivative retains the actual shape drift. Thus the derivative estimate is for the same separately normalized physical branches used for support, rather than an independently averaged normalization.

[mesoscopic-orbit-kinetic.md](mesoscopic-orbit-kinetic.md) retains both the full fermion generator and the normal-coordinate drift in the actual gauge orbit derivative. A branching estimate on \(\Lambda(\mathbb C^M\otimes\mathbb C^{8M})\) bounds the full fermion cross and spectator sums by \(576qM^2\) and \(288qM^2\). No occupation restriction or factorization is used. The bosonic angular sum is bounded by \(2L(L+M-1)/h\). Together with the correct base determinant and normal Jacobian, these estimates give an orbit allowance \(C_{A_0}n^2/\Lambda^2\) and input kinetic coefficient \((n/M)(1+\delta)(1+\eta)/(1-\kappa)^2\).

[mesoscopic-screen-potential.md](mesoscopic-screen-potential.md) controls all quartic, mass and Yukawa terms on exactly that state. The full fermion difference obeys \(\|F_M(X)-F_n(A)\|\le8q\sqrt n\,R_A+144Mq(a+b)\). Since the screen isometry acts identically on original corner fermions, the corner Yukawa expectation is preserved exactly, even with arbitrary correlations. Applying the deterministic block bounds and then averaging the IMS branches gives the complete multiplication error \(C_{m,K,E_0}\Lambda^4nq\); no energy bound on each separately normalized branch is assumed.

The assembly uses the conservative fixed gaps \(c=c_0\Lambda^2q/n\), \(g=g_0\Lambda^2\), \(c_0\le g_0\), and the fixed radius \(a=\kappa\sqrt c/24\). This controls both the upper radius needed for multiplication estimates and the lower radius needed for kinetic estimates. The output entropy loses only the exact charge-pairing term \(\sum p_\lambda\log d_\lambda\) and the localization label \(\log(256n/q)\). Taking \(\Lambda=n^{1/16}\), \(\kappa=\delta=\eta=\tfrac14n^{-1/32}\) yields, on the same full physical density matrix,

\[
\operatorname{Tr}\sigma H_{n+q,m}
\le\operatorname{Tr}\rho H_{n,m}+O_{A_0,m,K,E_0}(n^{2-1/32}),
\qquad
S(\sigma)\ge S(\rho)-O_{A_0}(n\log n).
\]

The root read all five sources and all five complete reviews: twenty-five cutoff equations, seventeen potential equations, eighteen corner equations, twenty-six orbit equations and seventeen assembly equations. Independent rederivation checked the common precision, charged tail and Gram bounds, all original fermion factors, full orbit drift and Casimir, geometric density, compatible radius, averaged energy hypotheses, entropy, form-domain extension and explicit rates. Separate assembly and entropy audits passed; a further independent reviewer and its challenge reviewer read the full five-pair package and its geometric and representation dependencies and found no unresolved issue. The [assembly review](mesoscopic-normal-recovery-review.md) records the exact scope.

The full-normal dimension requires a positive spectator adjoint gap in addition to the cross gap. This is now explicit in the cutoff pair and in the earlier [native vacuum source](native-screen-energy.md) and [review](native-screen-energy-review.md). The hypothesis is vacuous at \(q=1\); the earlier cross-only constants are unchanged.

This is a complete mesoscopic charged recovery result under its stated input conditions. It does not cover fixed positive \(q/n\), eliminate the conditioning needed for actual Gibbs corners, or imply rank-sequence uniqueness. The canonical status now distinguishes this completed range from the still-open general recovery and the unchanged three-limit, \(14/5\)-power and coefficient target.

### Continuation outcome and audit

This continuation is **progress**. Nineteen substantive commits, 09783d1 through dd60565, add thirty-four proof notes, thirty-five review or mathematical-audit notes, and seven verification scripts. These counts come from the actual added files relative to 2c29d1f; the separate final [canonical audit](continuation14-audit.md) is not included in them. The root read every new source, review and maintained script in full, independently rederived the main estimates, and committed each natural batch only after its mathematical review.

The strongest new construction is the complete mesoscopic physical recovery theorem: for \(q^2\le A_0n\) and its explicit radial, charge and energy assumptions, one full singlet state has energy error \(O(n^{2-1/32})\) and entropy loss \(O(n\log n)\). This closes support, noncommuting branch Gram normalization, corner and full orbit derivatives, geometric density, all fermions and all interaction terms on the same state. The proof uses a common Gaussian whose frequency can be controlled at this scale. It does not apply the fixed-degree theorem to an adaptive squeezed state.

The other durable results delimit and improve the broader-rank routes. The actual rectangular Riesz bound, native compact vacuum and its covariant derivative, original-carrier harmonic and CP identities, exact native Gram Ward connection, and factorized-fiber mixed-carrier estimate give separate usable bounds. A smooth equivariant gauge controls the summed derivative on one explicit radial-orbit family. The finite expander and macroscopic-irreducibility constructions, charged squeeze examples, native-frame examples and fixed-Cayley limitation rule out specified intermediate estimates while preserving their exact hypotheses. None proves failure of the full thermal prescription. The physical multiblock correction retains slow coordinates, triangle cancellation and orbit terms, but remains a fixed-block-count Gaussian comparison.

The completion requirements were reread from the full entry and prescribed problem and checked against the current canonical evidence. The required low-temperature interval with all stated conclusions has not been established. At fixed positive mass, existing bounds and subsequence compactness plus the new mesoscopic map do not prove the full-sequence energy limit. The mass-removal limit remains unproved, with no global mass-uniform thermal upper bound. Neither the \(14/5\) exponent nor the prescribed exact coefficient follows from the available entropy lower bound or the gravity-side coefficient calculation. No counterexample covers the original coupling, full singlet trace, positive scalar regulator, absence of energy subtraction and stipulated order of limits. The [completion table](../output/status.md#完成审计) therefore continues to mark the goal incomplete; the active goal is unchanged.

The next recovery question is how the proved mesoscopic map combines with actual Gibbs radial localization and charge conditioning without losing the variational value, and what additional rank relation would force a unique normalized pressure and energy. Small rank increments alone do not establish this uniqueness. Recovery beyond \(q^2=O(n)\) requires a new uniform support/derivative estimate or a better state-dependent charge argument; the general native charged angular gradient and moving Gram remain concrete alternatives. The scalar-corner theorem supplies a test case, not a neighborhood estimate. The adaptive route must respect the recorded flavor-mean and curvature obstructions. Global mass-uniform upper bounds and a matching low-energy spectral asymptotic remain independent tasks needed for the original final limit.

The final independent canonical audit covers all nineteen batches, including a second complete review of the mesoscopic package and its geometric, representation and entropy inputs. Both reviewers read the final outcome and current completion and future-direction passages. Corrections to resolvent attribution, Ward regularity, radius accounting and regular-spectator hypotheses were incorporated and read back; no unresolved mismatch remains in the recorded claims. The root read the entire audit and every later addendum.

Document validation checked all 288 Markdown files, 2406 local links and 240 heading anchors. Control bytes, trailing whitespace, escaped math delimiters, equation-tag uniqueness, local targets and anchors passed, as did the Git whitespace check. The seven finite scripts check the indicated matrix identities, conventions and examples; their scope does not include full rank limits or substitute for the analytic proofs. The documented executions passed, and unchanged scripts were not rerun without a new concern. All durable writes remain within this research unit. The goal remains active.

## Continuation 15 — actual Gibbs recovery and global comparison

The root reread the entire entry and prescribed problem and verified the clean worktree at 90d5813. The preceding continuation is classified as **progress**: it committed a complete mesoscopic physical recovery theorem and eighteen other reviewed research batches, followed by the full canonical audit. The original full-sequence rank, mass-removal and low-temperature target remains unchanged.

The current work tests that recovery on actual Gibbs corners, including charge conditioning and the complete variational value. A separate calculation retains the explicit degree and frequency factors to test whether the same state extends beyond fixed \(q^2/n\). Independent tasks pursue a global rank comparison that could force uniqueness and a mass-uniform upper bound on the remaining valley trace. The root also tests exact representation-shape restrictions inherited from the deleted boundary modes. Existing agent handles were verified terminal before they were given these new bounded tasks. New estimates will enter the canonical result only after complete independent review.

### Growing recovery and actual charge shape

[growing-rank-recovery.md](growing-rank-recovery.md) retains every rank factor in the common-state recovery. The full-normal Gaussian frequency is proportional to \(a^{-2}R\), with \(R=1+q^2/n\). Its physical vertical cost is \(CRn^2/(\kappa^2\Lambda^2)\). The larger orbit occupation adds \(Cq^3/\Lambda^2\), which fits \(CRn^2/\Lambda^2\); the Gram remainder remains a polynomial times \(e^{-2n}\) or \(e^{-4n}\). The deterministic multiplication bound has no frequency loss. Thus the former constant \(C_{A_0}\) is replaced by the explicit factor \(R\), with the same input assumptions and physical state.

Set \(z=(q/n)R^2\), \(\kappa=\delta=\eta=z^{1/7}/4\), and \(\Lambda^2=Rz^{-3/7}\) for \(z\le1\). The original kinetic coefficient loss, full kinetic allowance and complete multiplication allowance are each at most \(Cz^{1/7}n^2\). Entropy loss is at most \(64q^2\log n+\log(256n/q)\). Since \(z=q/n+2q^3/n^2+q^5/n^3\), both losses are subquadratic throughout \(q=o(n^{3/5})\). This is a sufficient range of the estimates, with no endpoint obstruction claim.

[deleted-corner-charge-shape.md](deleted-corner-charge-shape.md) uses the actual deleted boundary representation instead of only its Casimir. It has \(9k\) bosonic and \(8k\) fermionic flavors in each fundamental orientation. Bosonic constituents have at most \(9k\) positive and negative rows. Every fermionic highest-weight coordinate lies in \([-8k,8k]\); a rational tensor containment lemma shows that coupling any constituent shifts each ordered coordinate by at most \(8k\). Therefore every actual corner charge satisfies \(\lambda_{9k+1}\le8k\) and \(-\lambda_{n-9k}\le8k\) whenever those indices apply.

The continuous relative-center constraint is essential. A merely discrete-center-neutral \(\operatorname{Sym}^{nh}F\) would violate the normalized tail bound after subtracting its mean. A full physical singlet instead has exact zero boundary \(U(n)\) central weight, so its corner highest weight requires no determinant shift. Clipping at \(8q\), with \(q\ge\lceil9k/4\rceil\), gives a realizable conjugate carrier and the sectorwise inequality \(L_q(\lambda)\le Q_{AB}\le Q_B\). Simultaneous occupation sectors also justify the squared inequality. Actual first and second degree moments are consequently \(O(kN)\) and \(O(k^2N^2)\); radial IMS localization transfers these moments through the commuting charge functions, without commuting the cutoff with \(Q_B\).

The root read both complete sources, all twenty-three and nineteen numbered equations, and both complete [growing-range](growing-rank-recovery-review.md) and [charge-shape](deleted-corner-charge-shape-review.md) reviews. Independent rederivation checked the normal dimension, frequency, inverse-Gram error, full orbit and geometric assembly, explicit parameter balance, rational diagram containment, all tensor constituents, relative center, carrier neutrality, commuting square bounds and localized moment transfer. The root also checked the rational Pieri statement in [Howe–Lee–Wang, Proposition 3.3.2, printed page 8](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-howe-lee-wang.pdf). The charge review supplies a separate exterior/Pieri proof of its coordinate box.

The new range still assumes the stated radial, energy and hard charge cutoffs. The shape theorem closes only the representation and degree step; its smaller possible carrier rank does not by itself control moving-state energy. Both results preserve the original thermal target and leave rank uniqueness and mass removal open. The next assembly tests charge-dependent constant frequencies against the actual Gibbs moments rather than discarding a charge tail.

### Moment recovery and actual Gibbs state

[moment-screen-recovery.md](moment-screen-recovery.md) removes the hard Casimir cutoff while keeping an explicit carrier-shape assumption. In each charge, its common full-normal Gaussian has fixed corner-independent frequency proportional to \(a^{-2}(1+L_\lambda/n)\). The occupation-band tail and exact branch Gram inverse consequently have the same uniform lower bound at every finite degree. The state is constructed separately in each charge and then mixed, so no coherent isometry between different Gaussian frequencies is required.

The all-degree vertical energy is \(Ca^{-2}(1+L_\lambda/n)(nq+L_\lambda)\). Retaining its excitation term, the actual corner Casimir allowance and the complete orbit derivative gives the moment parameter

\[
\mathfrak B=1+\frac{\overline L}{n}
+\frac{\overline C}{nq^2}
+\frac{\overline{L^2}}{n^2q}.
\]

The degree-dependent Gram remainder has an additional uniformly bounded factor \(ne^{-4n}\) relative to its second-moment term. The same conservative radius, complete normal cutoff, full fermion action and exact geometric maps are used for all energy terms. Original positive corner energy is bounded after charge and spatial averages, without a uniform bound on the energy of a normalized conditional branch. Positive-form summation proves that the countable mixture has finite physical energy and entropy. Entropy concavity loses at most \(H(p_\lambda)+\mathbb E\log d_\lambda+\log(256n/q)\); orthogonality of different charge outputs is not assumed. For \(z=(q/n)b^2\le1\) and \(\mathfrak B\le C_0b\), the compatible parameters give energy allowance \(Cn^2z^{1/7}\).

[gibbs-mesoscopic-recovery.md](gibbs-mesoscopic-recovery.md) verifies all these hypotheses for the actual full-singlet Gibbs state. Radial IMS localization changes its energy and entropy by exponentially small terms on the \(N^2\) scale. The exact Haar deletion estimate and boundary oscillator entropy then cost \(O(kN)\). The actual shape theorem realizes every corner charge in the added modes. Since the radial multiplier commutes with the charge observables, the first Casimir and first and second degree moments transfer from the full Gibbs state without a commutation claim for the boundary oscillator number. Their scales are \(O(kn^2)\), \(O(kn)\), and \(O(k^2n^2)\). The charge Shannon entropy and representation entropy together are bounded by the actual boundary entropy \(O(kn)\).

Consequently \(\mathfrak B\le C_{m,I}(1+k+kn/q^2+k^2/q)\). For \(q=\lceil\sqrt n\rceil\), \(k=o(n^{1/4})\), \(M=N-k+q\), and \(\theta_N=((1+k)^4/n)^{1/14}\), one full output singlet state obeys

\[
\operatorname{Tr}\sigma H_{M,m}
\le\operatorname{Tr}\rho_NH_{N,m}+C_{m,I}n^2\theta_N,
\qquad
S(\sigma)\ge S(\rho_N)-C_{m,I}kn,
\qquad
p_{M,m}(\beta)\ge p_{N,m}(\beta)-C_{m,I}\theta_N.
\]

Every actual charge is retained. The source also records a sharper independent free-energy conditioning inequality, but the main theorem does not use it. The pressure normalization uses the two-sided fixed-mass pressure bound and is valid for negative pressures. The energy estimate concerns the constructed variational state, not the output Gibbs energy.

The root read all twenty-three equations of each complete source and both entire independent [moment](moment-screen-recovery-review.md) and [Gibbs](gibbs-mesoscopic-recovery-review.md) reviews. Independent rederivation checked the unbounded-degree vertical term, all moment factors, the Gram remainder, same-state multiplication, countable form domain, nonorthogonal entropy mixture, actual radial entropy, commuting moment transfer, degree support, integer rank range and pressure normalization. A further independent challenge reviewer read both sources, the shape pair, the five original recovery pairs and their geometry, derivative and entropy dependencies; no unresolved issue remained. Both author branches froze their reviewed pairs before canonical integration.

The canonical lead now states this actual-Gibbs result and removes the superseded claim that charge conditioning is still required for this range. The output rank is larger than the input by about \(\sqrt n\), and the error bound has not been shown to accumulate usefully over many steps. Full rank uniqueness, mass removal and the prescribed low-temperature law remain unresolved. The independent global rank and mass-uniform trace investigations continue separately.

### Global color comparison

[degree-weighted-rank-comparison.md](degree-weighted-rank-comparison.md) proves a new entropy comparison using all overlapping principal corners. The off-diagonal coordinates have exact coverage \(\gamma=n(n-1)/[N(N-1)]\). Conditional Shearer given the full Cartan space is valid despite negative conditional entropies because that coverage is exact. For each CAR strong-subadditivity step, a separate ordering makes all participating regions contiguous; evenness gives the correct physical marginals. Appending one pure center color only within the proof and rotating to the diagonal entries gives a sharper Cartan comparison. With \(\alpha=(n^2-1)/(N^2-1)\), the actual entropy satisfies \(S_N\le\alpha^{-1}S_A+\Lambda(1+N(N-n)/n)\).

After the oscillator-preserving corner dilation, the exact Haar energy identity and multiplicity variational principle give \(\Pi_N\le\Pi_n+B_{N,n}+\Lambda/n\) uniformly for every \(N\ge n\ge2\), with \(\Pi_N=(N^2-1)^{-1}\log Z^s_{N,m}\). The explicit combined defect contains the weighted charged partition-function excess with its representation-dimension denominator, \(H(p)+2\mathbb E\log d_\lambda\), and the signed quartic/Yukawa energy difference. Its positive part has not been proved uniformly small. If \(\sup_{N\ge n}(B_{N,n})_+\to0\), taking \(n\) along a lower-envelope subsequence forces the full pressure sequence to converge. This is a conditional global criterion, not another local continuity statement. A genuine invariant fermion three-form at \(N=4,n=3\) has charged multiplicity entropy \(\frac15\log(27/256)<0\), disproving a bare Shearer replacement that omits the charge term; it is not an interacting Gibbs counterexample.

[corner-coupling-flow.md](corner-coupling-flow.md) closes the interaction calculation by introducing \(W_r=(r^2G_r-4V_r)/[2(r^2-4)]\) for \(r\ge3\). Its wedge-bracket-kernel expression proves \(W_r\ge0\). The exact normalized compression sends \(V\) to \(xV+(1-x)W\), \(F\) to \(\sqrt xF\), and \(W\) to itself. Therefore the observable coefficients flow through \(\Phi_x(v,\xi,u)=(xv,\sqrt x\,\xi,u+(1-x)v)\), with exact semigroup composition. The actual Gibbs virial identity is obtained by a finite-energy unitary variational family; its defect reformulation retains \(W\).

The smooth singlet wavefunction built from independent traceless Gaussians via \(X_1=A\), \(X_2=A^2-\operatorname{Tr}(A^2)I/N+\varepsilon C_2\), and \(X_I=\varepsilon C_I\) has exactly \(\langle W_N-V_N\rangle=N^2-1\) and zero Yukawa expectation. Every input energy term is computed, and the full energy is \(O_{m,\varepsilon}(N^2)\). It produces exact compression excess \((1-x)(n^2-1)\). The inverse flow to physical coefficients requires negative \(u\); fixing a smooth narrow member of this family and then dilating it proves singlet unboundedness below. These are limitations of universal energy comparison and of this inverse family, not of the thermal prescription.

[tensor-color-amplification.md](tensor-color-amplification.md) tests a different global construction. All target colors split into \(\mathfrak{su}(n)\otimes\mathfrak u(k)\) and the auxiliary \(I_n\otimes\mathfrak{su}(k)\). Dilating \(k^2\) even copies by \(1/\sqrt k\), retaining their canonical fermions, and adding the missing Gaussian modes multiplies entropy exactly by \(k^2\). The inherited kinetic and mass terms match that factor, while the connected quartic and Yukawa coefficients are respectively \(\mathcal Q_k/k\) and \(\mathcal C_k/\sqrt k\). Complete color contractions verify every auxiliary interaction. The auxiliary-vacuum variant exactly intertwines oscillator occupation and preserves the extensive hard cutoff.

Spatially averaged anisotropic Gaussian singlets and a mixture of two isotropic Gaussian singlets give respectively positive and negative extensive doubling errors. Squeezed-vacuum exponential tails preserve both signs after projection into one fixed normalized occupation window. These source states retain the full fermion singlet projector and have zero Yukawa expectation. The output of the tensor construction is an ambient state, not a target singlet; Haar averaging does not supply the missing constraint or restore the attenuated interaction.

The root read all six complete source and review files, covering nineteen flow equations, twenty-two degree-comparison equations and twenty-eight tensor equations. Independent rederivation checked the conditional entropy and Cartan argument, physical CAR marginals, exact Haar dilation, integrability of the countable charge variational sum, uniform rank-envelope criterion, bracket-kernel normalization, virial identity, all nonlinear Gaussian moments and domain claims, complete tensor interactions, exact occupation intertwining and both signed physical examples. The root directly checked the strong-subadditivity statement and commuting-square explanation in §1 of [Moriya's primary paper](https://arxiv.org/pdf/math-ph/0405042). The complete [flow](corner-coupling-flow-review.md), [degree comparison](degree-weighted-rank-comparison-review.md), and [tensor](tensor-color-amplification-review.md) reviews pass with their stated boundaries. No new finite numerical test substitutes for these proofs.

The canonical global comparison now identifies the combined actual-Gibbs defect that would suffice for full pressure uniqueness. Its control and the separate Gibbs-energy convergence step remain open; no mass-removal or low-temperature conclusion has been added.

### Stable scalar trace and enlarged local bound

[scalar-fermion-heat-reduction.md](scalar-fermion-heat-reduction.md) proves a global upper comparison for the original full-singlet heat trace. Schatten Hölder is applied to the complete time-ordered fermion product with its gauge-twist insertion. The resulting positive scalar path integral still has the bosonic singlet projection. Its exact potential is \(V+M_m-u_\beta^F\), with \(u_\beta^F=\beta^{-1}\log\operatorname{Tr}_{\mathcal F_N}e^{-\beta F}\); the original kinetic and quartic coefficients are unchanged. The exact fermion minimum gives a second scalar comparison, with only the original finite-fermion factor \(2^{8d}\).

A Gibbs purification supplies global mass-independent stability. With \(W_s=(e^{-sF}/\operatorname{Tr}e^{-sF})^{1/2}\), the column vectors \(fW_se_j\) lie in the complete ambient compact core. The spin-traced supersymmetry identity is nonnegative before the Gauss constraint. Their kinetic cross terms cancel exactly, and the divided-difference variance bound together with \(\sum_\mu B_\mu^2\le240Nd\) gives \((2N)^{-1}\sum_\mu\|\partial_\mu W_s\|_{\rm HS}^2\le30s^2d\). The finite-fermion entropy error is at most \(8d\log2/s\). Thus

\[
T+V+M_m+\lambda_{\min}F\ge-C_*d,
\qquad
C_*=90\left(\frac{2\log2}{15}\right)^{2/3},
\qquad m\ge0.
\]

The exact soft potential increases with inverse temperature, so the same lower bound holds for its scalar operator when \(\beta\ge(2\log2/15)^{1/3}\). The proof also constructs both massless Friedrichs forms. These are stability statements, not massless trace-class statements. A separate Clifford-square trace-tangent inequality gives the lower inertia relaxation involving \(4\operatorname{Tr}_{\rm ad}\sqrt S\); the exact-potential stability is not transferred to this lower operator.

An external representation contributes only \(\dim R\) to the same scalar singlet majorant. On any invariant domain with the full joint adjoint gap \(S\ge r^2I\), the identity \(V=(N/4)\sum_I\langle X_I,SX_I\rangle\) gives \(V\ge Nr^2|X|^2/4\). Retaining half the bosonic quartic and using the proved bosonic heat estimate yields \(Z_R^D\le(\dim R)e^{C_{\beta,r}N^2}\), uniformly for all \(m\ge0\). Bounded invariant exhaustion proves the zero-mass trace passage rather than presuming it. The low-inertia complement remains open.

[spectral-filter-heat.md](spectral-filter-heat.md) gives a different actual local upper bound, with no high-frequency transverse amplitude cap. The defining radius is \(\sum_{I>1}\|\phi(\operatorname{ad}_{X_1}/r)X_I\|_{\rm HS}^2<NL^2\), with \(\phi=1\) below frequency \(2r\) and zero above \(3r\). In the exact one-matrix chart, any selected root subset can be treated as an unrestricted oscillator space; no Lie-algebra closure is needed. Ordinary-annihilator squares absorb the complete selected-root Yukawa term into a fraction of the number operator with cost \(320d/(3\varepsilon s^2)\), after the full longitudinal zero point has already been canceled.

The complementary transverse ball has a frequency- and dimension-uniform shifted Mehler trace bound. Fixed Dirichlet–Hermite projections and finite-bundle Hölder then justify the infinite fiber. A rootwise sine/cosine IMS partition gives exact gradient sum \(2r^{-2}\sum_{a<b}\theta'((\lambda_b-\lambda_a)/r)^2\). Collision capacity is handled at each fixed rank before closure, and each local domain uses the strict enlarged gap \(s=r/2\). The complete label sum is \((1+h^{16})^{N(N-1)/2}\), not a subplanar factor. All its cost is retained in the final mass-independent pressure upper envelope; only the IMS error vanishes after normalization. The remaining infrared factor has \(N-1\) longitudinal coordinates. This region includes the earlier cylinder and dense spectral bridges, but leaves large low-frequency transverse radius uncontrolled.

[two-block-external-charge-heat.md](two-block-external-charge-heat.md) extends the actual two-block theorem to arbitrary external representations. In the cone \(a_Y<r^{-1/2}\), \(r\ge256\), the exact off-diagonal shape matrix gives the orbital Schur complement \((1+BB^*)^{-1}\ge1-36/r^3\). It optimizes over the entire orbital covector, so neither an external nor a fermionic orbital Casimir needs to be estimated. The resulting small internal kinetic loss can be repaired coherently; \(M\le r/58\) makes its Yukawa cost less than \(45d/r^2\). The inherited canonical and dressing comparisons preserve the same \(56000d/r^2\) scalar allowance and reference excitation coefficient.

Frobenius reciprocity and the residual projector give the exact external branching sum on the enlarged comparison domain. The degree-zero term may contain charged internal representations; external relative central charge can allow odd fast degree. If internal multiplicity traces obey \(Z_{i,\lambda_i}\le d_{\lambda_i}B_i\), the dimension identity \(\sum_\lambda d_\lambda\dim\operatorname{Inv}(V_\lambda\otimes W)\le\dim W\) closes the sum with one factor \(\dim R\) and the full \(\coth(\beta r/32)^{16n_1n_2}\) fast trace. The center oscillator has frequency \(m\sqrt{1-36/r^3}\). The ambient-coefficient dilation is exact and includes the narrower radius \(a_Y<(n/K)^{1/2}/\sqrt r\); retaining the unscaled cone would not justify that extension.

The root read all six complete sources and independent reviews: thirty-two scalar equations, twenty-five spectral-filter equations and twenty-eight external-charge equations. Independent rederivation covered the gauge-twisted trace, full-fermion normalization, purification metric and ambient positivity, exact versus relaxed scalar potential, form closure and full-gap heat bound, arbitrary-root geometry and annihilator constants, bounded Mehler integral, infinite-fiber approximation, collision removal, exact extensive label sum, orbital Schur complement, coherent coefficient repair, projected branching and ambient scaling. The [scalar](scalar-fermion-heat-reduction-review.md), [spectral-filter](spectral-filter-heat-review.md), and [external-charge](two-block-external-charge-heat-review.md) reviews all pass. A further full-package reviewer read the six files and complete inherited bosonic-heat, spectral-chart, covariant, canonical and Gauss-heat dependencies; a separate domain challenge also passed.

These results sharpen the global mass-removal route but do not finish it. Stability of the exact scalar comparison does not control the number of low-energy states. The local gap and filter regions do not give a controlled global cover. The representation-uniform two-block recurrence still needs global internal bounds, injective branching and localization control, including the repeated inverse-temperature loss. The completion table and future direction now distinguish these proved local and scalar results from the unchanged full thermal target.

### Continuation outcome and completion audit

This continuation is **progress**. Four substantive commits, 125d396, 04afb06, f327b7c and 3e4cf11, add ten complete proof notes and ten corresponding independent reviews. The proof notes contain 242 numbered equations in total. These counts were checked against the actual change from 90d5813; the separate final [canonical audit](continuation15-audit.md) is additional. The root read every new proof and review in full, independently rederived the main assertions, and inspected each exact canonical diff before committing. No new maintained numerical script was needed for these analytic batches.

The strongest new recovery statement applies to the actual complete Gibbs state without charge postselection. At fixed positive mass and compact positive inverse temperature, deleting \(k=o(n^{1/4})\) colors and adding \(\lceil\sqrt n\rceil\) produces one full singlet with energy allowance \(Cn^2((1+k)^4/n)^{1/14}\) and entropy loss \(Ckn\). It gives the same-temperature local forward pressure comparison. The proof retains all original and added fermions, the complete operator Gram normalization, full physical geometry and every interaction on the same charge-branch state. The independent hard-cutoff theorem also extends to \(q=o(n^{3/5})\).

The global rank route now has a uniform \(O(1/n)\) entropy remainder and a precise combined-defect criterion that would force full pressure convergence. The exact added-quartic flow and physical singlet tests identify why universal energy bounds or simple tensor amplification do not supply that criterion. These tests do not determine the actual Gibbs defect or disprove the thermal claim.

For mass removal, the full heat trace now has an exact scalar singlet majorant with a mass-independent stability bound. Two specified larger local regions have mass-uniform pressure bounds, and the narrow two-block recurrence handles arbitrary external representations through their normalized multiplicity traces. The outstanding problem is global low-energy counting and coverage, not the sign of the exact scalar form or an unbounded external Casimir in that local comparison.

The completion audit retains every requirement of the original entry and prescribed problem. The required common low-temperature interval with all stated conclusions has not been established. The actual-Gibbs recovery gives only a local one-sided pressure relation, while the global combined-defect estimate remains conditional; neither proves the full-sequence fixed-mass Gibbs-energy limit. Scalar stability and local heat bounds do not prove a global mass-uniform heat upper bound, and do not establish the mass-removal energy limit. No matching spectral asymptotic gives the \(14/5\) power or the specified exact coefficient. The deformation instabilities and construction-specific counterexamples do not apply to all of the original Hamiltonian, full singlet trace, regulator, no-subtraction convention and ordered limits together. The [completion table](../output/status.md#完成审计) therefore continues to mark the full goal incomplete; no completion, pause or blocked status is claimed.

The most direct next questions are the actual-Gibbs compensation in the global color-dimension comparison and the low-inertia state count for the exact scalar majorant. The external-charge recurrence and spectral-filter bound offer separate local tools for the latter, but their global use still requires compatible branch coverage, localization and inverse-temperature accounting. Stronger normal recovery may also help, provided its errors give a useful global rank relation. The prescribed low-temperature coefficient requires additional information beyond all of these existence and upper-bound steps.

The separate final audit passes after full independent coverage of all ten proof–review pairs, their dependencies and exact canonical changes. The root read its complete 426-line record and checked the final completion qualifications. Whole-unit document validation, including the staged audit, passes for 309 Markdown files, 2,682 local links and 265 heading anchors; it also checks control bytes, trailing whitespace, mathematical delimiters and duplicate equation tags. The staged diff passes the whitespace check. These document checks supplement the mathematical review and do not verify the unresolved thermal claim. The final audit and outcome record form a fifth commit, separate from the four mathematical batches; all five batches are confined to this research unit.


## Continuation 16 — retained Gibbs defect and global localization

Date: 2026-10-02. The starting worktree was clean at `4beaa70`. The preceding continuation is progress: five committed batches establish actual Gibbs recovery, a global conditional rank comparison, stable scalar reduction, and local heat bounds with a full audit. The root reread the complete entry and retains the complete prescribed objective. Only this research unit and temporary storage are used for writes.

### Retained Gibbs defect

[Gibbs corner entropy gap](gibbs-corner-entropy-gap.md) proves a uniform actual-Gibbs charge-label theorem across every pair N ≥ n ≥ 2. The exact Haar Casimir average, the Dynkin-label lower bound for the quadratic Casimir, and an elementary highest-weight partition sum give H(p) ≤ 2π√((27/10)C₀(n²−1)(1−n/N)). The charge-pinching coherence loss is at most H(p). Thus both divided by n²−1 vanish uniformly as O(1/n), without a close-rank assumption or charge postselection. Carrier entropy and multiplicity correlation are retained.

The entropy slack in the degree-weighted comparison has an exact decomposition into seven nonnegative terms. Five have normalized sum at most 2Λ/n; the remaining two are explicit conditional overlap gaps for the off-diagonal color cover. Keeping the actual sector relative entropy gives an exact normalized pressure difference, with a uniform O(1/n) remainder. The positive part of the remaining combined defect vanishes uniformly across all larger ranks if and only if the full pressure sequence converges. No small bound on this remaining defect has been obtained.

[Gibbs corner relative entropy](gibbs-corner-relative-entropy.md) consolidates the complete sector expression as the ambient-to-singlet log partition ratio minus the relative entropy of the actual dilated corner to the ambient Gibbs state. It retains all finite countable-charge terms, verifies the strict data-processing loss, and checks actual boundary-reference and full-projector formulas. Relaxing the complete projection to the embedded subgroup reproduces its variational inequality. Neither that relaxation nor recovery monotonicity provides the compensation required for the rank limit. A soft Casimir tilt has a uniform small energetic penalty in the stated range, but its heat-trace gap is still unknown.

[Gibbs corner interpolation](gibbs-corner-interpolation.md) constructs the stable forward coupling path including the nonnegative added quartic interaction. Its exact relative-entropy identity bounds the desired interaction defect from below. Negative interpolation time creates the previously verified unbounded negative-quartic direction. The finite Gibbs test has an exactly positive compensated residual, log(18/17), showing that the general entropy and Gibbs assumptions alone do not force compensation. This is an abstract finite system, not a counterexample to BFSS or its prescribed limits.

The root read all six complete sources and independent reviews and independently rederived their main claims: twenty-eight entropy-gap equations, twenty-six relative-entropy equations and eighteen interpolation equations. The Casimir constants, uniform all-rank errors, seven nonnegative terms, charge-coherence argument, exact pressure signs, projection domains, stable interpolation coefficients, and finite example pass. The primary infinite-dimensional recovery statement used in the relative-entropy discussion was checked directly; the argument does not assume an inverse to a lossy channel. The [entropy-gap](gibbs-corner-entropy-gap-review.md), [relative-entropy](gibbs-corner-relative-entropy-review.md), and [interpolation](gibbs-corner-interpolation-review.md) reviews are frozen. These results sharpen the missing actual-Gibbs estimate; full pressure and energy convergence remain unproved.


### Mass-independent logarithmic localization

[Logarithmic valley localization](logarithmic-valley-localization.md) constructs a new smooth global physical partition with two final labels. Its threshold is linear in log(√(R²+N)/√N)/log(8N(N²−1)). Homogeneity sharpens the quartic gradient bound; a nested bulk-cutoff ladder and an auxiliary radial partition suppress the unbounded radial term geometrically. The complete final IMS multiplier satisfies W ≤ ε_N H_{N,m}+C_N on the original closed singlet form, for every m ≥ 0, with ε_N=2/(8N(N²−1)−1) and C_N=O(N⁻²). These constants are independent of mass and temperature. Strict margins inside the two open domains give the required physical Dirichlet core membership.

The IMS map and min–max give the complete heat comparison at exactly the same mass, using local inverse temperature β/(1+ε_N) and prefactor exp(βC_N/(1+ε_N)). The bulk has the existing mass-independent bosonic heat bound. The remaining logarithmically enlarged valley has normalized commutator square O((1+log L)L⁻³), uniformly in rank at L=R/√N ≥ 1. The zero-mass statement is an extended positive-trace inequality; massless valley trace class is not asserted. The small temperature shift does not itself justify a mass-uniform replacement by the trace at β.

[Valley IMS form obstruction](valley-ims-form-obstruction.md) proves failure of the proposed mass-independent relative bound for the earlier fixed-threshold partition. Actual low-energy smooth-frequency singlet states have bounded massless energy and an IMS expectation growing linearly in their escape scale. The positive-mass sequence m_L=L⁻² gives the same contradiction to a uniform form bound. For sufficiently large fixed N, subtracting that same multiplier from both local operators makes the old valley form unbounded below at zero mass; its positive-mass spectral infimum is at most K_N−c_N/m². The shifted bulk retains a positive quartic lower comparison, so exact IMS forces the valley instability. These are statements about the specified old partition and subtraction, not about instability of the original Hamiltonian or failure of its fixed-positive-mass reduction.

The root read both complete proof–review pairs and independently rederived all main estimates: twenty-eight constructive equations and eighteen obstruction equations. The gradient constants, cutoff nesting, logarithmic shell index, radius cancellation, exact regulator preservation, closed massless form, local support margins and min–max direction pass. The obstruction review verifies the positive Gaussian event, normalized physical states, compact-core passage and shifted-valley signs. The [constructive review](logarithmic-valley-localization-review.md) and [obstruction review](valley-ims-form-obstruction-review.md) are frozen. The global localization cost is now controlled without spending regulator mass; the valley state count and prescribed thermal limits remain unresolved.


### Near-unit charged recursion and certified geometry

[Near-unit two-block heat](near-unit-two-block-heat.md) returns to the complete geometric and supercharge comparisons before their previous fixed coefficient losses. On the actual selected injective narrow tube, δr³ ≥ 2²⁴ and 0 < δ ≤ 1/6 allow internal coefficient 1−3δ, reference excitation coefficient r/16, and scalar allowance 222000(N²−1)/(δr²). The orbital Schur optimization treats the entire external covector without a Casimir bound. The physical normal-connection and squeeze rows supply the small excitation costs for two tunable complete-supercharge comparisons; both internal bosons and fermions remain in the resulting Hamiltonian.

The multiplicity heat bound has child inverse temperature β(1−3δ), the exact full fast factor, and one external dimension factor, which cancels on normalization. Its fixed invariant child-product domain variant preserves internal Dirichlet support through every frame change, dressing, extension, Hermite approximation, and ambient dilation. This is necessary for recursion: replacing a retained child domain by the whole amplitude ball would discard its descendant constraints. At rank n with ambient coefficient N, the same unitary dilation gives scalar multiplier n/N, the condition δr³ ≥ 2²⁴ n/N, and the physical normal cap √(n/N)/√r.

[Charged cluster tree budget](charged-cluster-tree-budget.md) selects δ_v by the drop in (n_v/N)^(1/3) from a parent to its larger child, and \(r_v\ge L\max\{1,(n_v/N)^{1/3}n_v/\min(n_{v,1},n_{v,2})\}\). The δ_v sum telescopes along either branch. Every inherited inverse temperature is at least (1−3δ₀)β, even on maximally unbalanced trees. The identity 2Σ n_v,1 n_v,2=N²−Σ n_leaf² bounds the complete fast entropy and scalar loss; the latter has explicit total coefficient 666000β/(δ₀L²). Both are O(N²), with no assumption on logarithmic tree depth.

For leaves in one fixed operator amplitude cap M, the actual ambient-N normalized multiplicity trace is at most 2^(8(n²−1)) exp(18uMn²+9NnM²/u). The ambient coefficient in the Gaussian heat kernel is retained, and Σn_leaf=N bounds the complete leaf cost by exp(CN²). At most N−1 center factors carry the remaining mass dependence. Ordered tree topology and rank labels have at most 5^(N−1) choices; actual chart labels and complete physical gradient bounds are separate requirements. Under the explicitly stated coverage and localization hypotheses, these estimates would give a mass-independent planar pressure upper bound. The note proves the recursive algebraic budget, not those global hypotheses.

[Lacunary tree geometry](lacunary-tree-geometry.md) proves an actual positive geometric construction for certified commuting point clouds. A longest-edge split is accepted when the edge is at least 256 times both component diameters and the centers meet the required local gap. A fixed spatial spectral projection identifies the macroscopic blocks. A direct operator-norm Newton argument yields a unique normal projector, normal radius at most 24 times the input perturbation, and diagonal error ε+256ε²/R. Internal collisions are allowed. A spectral-projection comparison then proves genuine normal-addition injectivity modulo the internal frames.

The source gives one explicit root-neighborhood radius satisfying every descendant cone. To avoid repeated factors of two from recentering, its invariant neighborhood distance allows a common scalar tuple solely for geometric bookkeeping. The actual block Hamiltonians still use their original centered coordinates and masses. The quadratic errors sum over geometrically decreasing split scales; every child lies in its prescribed fixed neighborhood and every leaf lies in the fixed cap 2M_*. The local heat comparison retains precisely these product child neighborhoods. No invariant partition or coverage of a dense general commuting cloud is inferred from this construction.

The root read all six complete sources and reviews: thirty-three near-unit equations, twenty-eight tree equations, and twenty-five geometry equations. Independent rederivation checked both coherent-square losses and their inherited derivative formulas, all rational constants, arbitrary external representations, exact ambient scaling, retained-domain closure, every tree sum, bounded-leaf heat normalization, Newton derivative and contraction, spectral-band injectivity, scalar-quotient recentering, and the complete nested-domain induction. The [near-unit](near-unit-two-block-heat-review.md), [tree](charged-cluster-tree-budget-review.md), and [geometry](lacunary-tree-geometry-review.md) reviews pass. The arbitrary-depth algebraic temperature loss and certified local domain compatibility are now resolved within their stated scope; the full valley cover and all prescribed thermal limits remain open.


### Spectral split and ordered inertia

[Spectral coarea split](spectral-coarea-split.md) simultaneously selects a positive spectral gap and an aggregate cross-width bound from any maximal coordinate matrix of a low-quartic tuple. The exact covariance of consecutive eigenvalue gaps, weighted by k(n−k), gives Δ²=6‖A‖²/[n(n²−1)] and a qualifying cut whose full cross Hilbert–Schmidt square is at most (Q/‖A‖²)k(n−k). At ambient rank N and canonical valley threshold τ, this is at most 48√6 τ k(n−k)/(NΔ). The proof retains the exact inherited radial scale √(R²+(n/N)^(2/3)n), not a rank-independent replacement.

The cross squared radius is bounded above by an explicit multiple of the oscillator ground-state mean-square radius, with sixteen real modes per pair. Pinching gives √Q(D) ≤ √Q(X)+‖X−D‖², and the removed entries at different tree nodes are orthogonal. Their tree sum therefore has no depth factor, but children are split only after their own valley and gap conditions are checked; inheritance is not assumed. The remaining logarithmic valley uses its exact multiplier τ_N(R)=2+6Δ_cut+[Δ_cut/(2log(8N(N²−1)))]log(1+R²/N), yielding O(1+log(R/√N)/log N) for R≥√N. A radius-dependent threshold does not supply a uniform bound over the whole unbounded region.

The same note tests the operator-norm limitation on actual valley tuples. A cosine diagonal coordinate of amplitude LN and a path coordinate with edge √(N/L), at fixed L, lie in the original stricter valley. Every qualifying spectral threshold of that coordinate has squared cross operator norm N/L. Thus a prescribed positive gap and a fixed operator-width constant cannot both hold at large rank in those charts, although the coarea aggregate bound holds. This is a limitation of that spectral chart family; it does not rule out other block constructions or an analytic estimate accommodating aggregate radii.

[Ordered-gap inertia inverse](ordered-gap-inertia-inverse.md) proves an independent positive tool for broad blocks. One ordered projected spectral separation r yields sharp completely bounded resolvent, negative-power and semigroup bounds for the actual joint rectangular inertia, without any bound on the remaining block amplitudes. The proof evaluates all directions at the same top singular-vector pair, with the ordered direction contributing at least r². Tensor amplification preserves this maximum principle. The added Dirac result follows from the anticommutator with the Clifford matrix in the ordered direction, giving a fast fermion gap at least r without a curvature or internal-commutator bound.

The root read the complete two proof–review pairs and independently rederived the spectral covariance, all scaling and oscillator constants, compression, finite-tree accounting, exact cosine example, logarithmic multiplier, amplified resolvent, functional calculus, and Dirac gap. The [spectral review](spectral-coarea-split-review.md) and [inertia review](ordered-gap-inertia-inverse-review.md) record their independent checks. These pointwise geometric and operator estimates neither construct a smooth spectral localization nor control the mixed normal projection and full moving kinetic form required for a broader local heat theorem. The complete prescribed thermal objective remains unchanged.


### Scalar localization and rank-two asymptotic

[Scalar logarithmic localization](scalar-logarithmic-localization.md) transfers the exact global cutoff to both scalar majorants. For the minimum potential, the nonnegative proof form is H_min+C_*d. Its nested-cutoff terminal bound and bulk lower bound are sufficient to reproduce the physical ladder, with the same ε_N and C_N. The resulting unshifted estimate is W ≤ ε_N H_min+B_N^min, where B_N^min=C_N+ε_N C_*d=O(N⁻¹). The true full and local Hamiltonians retain their original kinetic, quartic, exact scalar potential and regulator mass. Strict support margins and the closed shifted form justify the Dirichlet isometry and min–max at positive mass and in the extended-trace sense at zero mass.

For the exact soft potential v_b, its parameter b is kept fixed while the heat time t changes to t/(1+ε_N). The additional bounded potential offset is c_b d, with c_b=8log2/b. The scalar bulk therefore carries exp(t_N c_b d), even though its Hilbert space is scalar. The localization allowance is C_N+ε_N(C_*+c_b)d. The positive entropy derivative dv_b/db=S(ρ_b)/b² proves a bounded comparison of distinct soft parameters. At t=b=β, this permits rematching the valley potential parameter to β_N while keeping its heat time fixed at β_N. The combined bulk factor is exactly 2^(8d) exp(β_N B_N^min); the entropy cost is counted once. This comparison does not identify traces at different heat times or estimate the remaining valley trace.

[SU(2) scalar heat asymptotic](su2-scalar-heat.md) proves the complete fixed-rank limit m⁹Z_min(β)→β⁻⁹/2. The new block trace-norm inequality applies to any invertible indefinite fast matrix A and arbitrary C: ‖[[A,C],[C*,0]]‖₁≤‖A‖₁+2Tr(C*|A|⁻¹C). At rank two the one-particle Yukawa matrix has precisely this block form, so its scalar ground potential is bounded between −8√2r−8√2s/r and −8√2r. Keeping the full sixteen-dimensional fast scalar oscillator changes its frequency to Ω²=2r²−8√2/r and leaves at most 64/r² of zero-point error.

The exact principal-coordinate Jacobian and horizontal metric give the actual scalar cone comparison. Finite Hermite compression, unitary bundle transport, and the Weyl-twisted free-kernel bound retain the factor 1/2. The global central and noncone regions have finite mass-independent scalar traces, which disappear after multiplication by m⁹. An actual compactly supported scalar singlet isometry supplies the matching lower count u⁹/(2·9!). That count uses the full interval (−∞,u], and its heat passage is valid even with negative scalar eigenvalues. No nonnegativity of the scalar operator is assumed.

At zero mass, the same physical scalar packets have bounded H_min energy and bosonic H_b energy growing linearly with escape radius. Consequently H_min−δH_b is unbounded below on the scalar singlet compact core for every δ>0. This excludes the specified fixed-fraction interpolation from stability to confinement; it does not contradict stability of H_min itself or the original Hamiltonian.

The root read both complete source–review pairs: twenty scalar-localization equations and thirty-four rank-two equations. Independent rederivation checked the shifted recurrence, exact bulk entropy factor, potential-parameter versus heat-time distinction, massless form and trace passage, trace-norm lemma, all oscillator coefficients, Weyl term, principal geometry, packet normalization, negative-eigenvalue count and obstruction. The inherited rank-two metric, connection heat estimate, global cover, Gaussian packet and cube-count calculations were reread at their points of use. Both the [localization review](scalar-logarithmic-localization-review.md) and [rank-two review](su2-scalar-heat-review.md) pass. These results make the exact scalar route more concrete but prove neither its rank-uniform valley heat bound nor any of the prescribed ordered thermal limits.


### Actual charge tail and correlated Gibbs amplification

[Charge carrier tail](charge-carrier-tail.md) gives a uniform actual-probability truncation of the retained rank defect. For every center-neutral highest weight, its positive partition size is at most C₂/n, and the Cauchy decomposition bounds its dimension by a symmetric-power binomial coefficient. Thus log dim V_λ ≤ n²g(C₂/n³). The actual uniform moment E C₂ ≤ cn³ implies a normalized carrier tail at most (c/r)g(r) above rn³. Retaining the carrier inside log(dim V_λ Z_λ^mult/Z_s) improves its one-sided discarded contribution to Bc/r. Neither bound conditions or replaces the actual probabilities, and both are uniform over every original N ≥ n.

For the same complete Gaussian oscillator and fermion reference, the exact charge moment is n(n²−1)[18u(1+u)+4], label entropy is O(n), and twice the mean carrier entropy is at least n²−1−2log n−O(n). Its previously proved singlet projection ratio and positive character justify this lower bound. The optimized soft-Casimir gap plus its exact moment penalty equals the unpenalized reference gap. These reference statements show the limitation of moment-only and label-only deductions; the actual BFSS tail bound remains a positive result, and no reference lower bound is transferred through heat domination to BFSS.

[Correlated color amplification](correlated-color-amplification.md) proves an extensive negative Yukawa expectation for actual complete singlet Gibbs states. The rank-uniform scalar bosonic trace first implies a spectral floor c_b n² and, for β ≥ 1/c_b, a heat trace at most exp(−βc_b n²). Combining the complete fermion dimension, the actual smooth-frequency vacuum trial and the exact relative-entropy identity gives −⟨F_n⟩/n² ≥ c_b−96m^(2/5)log(1/m)−8log2/β. Hence −⟨F_n⟩ ≥ c_b n²/2 uniformly in a fixed low-temperature and small-positive-mass region. General physical states pay the explicit relative-entropy defect divided by β; finite-occupation Gibbs states inherit the extensive bound at each fixed (m,β) in that region with a rank-independent cutoff.

Positivity forces any joint coupling with these physical source marginals into the product of their singlet supports. Independent local color averaging then kills every mixed Yukawa term except the explicitly retained auxiliary term. With the fixed independent centered auxiliary state, the specified tensor dilation therefore loses an extensive Yukawa contribution even for correlated inputs. A finite-second-radius estimate controls deviations from this support by O_A(M²√δ) when ⟨R_M²⟩ ≤ A M, without a hard occupation cutoff.

There is also a constructive correlated gain. The exact two-copy quartic compression depends on the spatial covariance matrices R through tr R tr S−tr(RS), with explicitly nonnegative color coefficients. A radial binary decomposition of the faithful actual Gibbs state produces two physical conditional states with opposite covariance shifts η_n>0. A balanced classical coupling keeps every marginal unchanged and costs bounded entropy. For Pauli doubling, after the same pure auxiliary state and dilation, the full energy decreases by 36(n²−1)²η_n² compared with the independent output, and the entropy is at least 4S(ρ)−log(8/3). No n-uniform scale for η_n is proved; the exact fluctuation upper bound records what a compensation argument must still control. Neither output has yet been recovered to the target full singlet space.

[Recovery chain cost](recovery-chain-cost.md) independently audits the existing positive error budget across all adaptive admissible intermediate ranks. Its sharp unit-coefficient doubling infimum is 6.8942663536…, approached by a seven-step integer construction. More importantly, retaining the raw geometric parameters does not remove the issue. A uniform free-entropy lower bound yields a cutoff-independent energy and radius bound; the mixed-state uncertainty inequality then gives a positive normalized kinetic floor. The currently retained kinetic, normal and multiplication allowances are at least aκ+b𝔅/(κ²Λ²)+cΛ⁴(q/n), with 𝔅 ≥ 1. Weighted arithmetic–geometric mean gives a lower bound proportional to (q/n)^(1/7). Every fixed-ratio chain has a nonvanishing total budget; making all local budgets at most ε forces a total at least cε⁻⁶. These are bounds on the numerical allowances in the stated theorem, not on actual pressure losses or on every possible recovery. The favorable kinetic rank factor discarded before that theorem and possible interaction cancellations remain available for new estimates.

The root read all six complete sources and reviews and independently rederived all fifty-eight numbered equations and the relative-entropy extension. The dimension and weighted-tail bounds, exact reference moment and character argument, thermal sign, support compression, graded fermion bookkeeping, quartic coefficients, balanced-label entropy, finite-cutoff scope, adaptive-chain concavity, integer endpoint, mixed-state uncertainty and raw-parameter optimization pass. The [charge-tail](charge-carrier-tail-review.md), [correlated-amplification](correlated-color-amplification-review.md), and [chain-budget](recovery-chain-cost-review.md) reviews are frozen. The surviving global Gibbs defect, target singlet recovery, all full-sequence limits and the requested low-temperature law remain unresolved.


### Exact broad ordered kinetic form

[Ordered oblique block kinetic form](ordered-oblique-block-kinetic.md) constructs the actual associated-bundle coordinates selected by a fixed ordered spectral gap of X₁, with Y₁=0. The spectral projector supplies a smooth inverse including all internal collisions. The remaining eight cross matrices and every internal block matrix may have arbitrary amplitude. The tangent metric is the triangular sum ‖H+C_YK‖²+‖Z+DK‖²+‖L₁K‖². Its exact inverse gives flat block and cross kinetic squares plus the positive angular square involving the full external and fermion covector.

The slice density is p², with p the complex determinant of the ordered Sylvester map. The internal radial Laplacian and harmonicity of the full and internal Vandermonde polynomials prove Δp=0 in the actual total-trace-removed block space, including internal eigenvalue collisions. Since p depends only on B₁ and C_Y has zero first component, multiplying the reduced section by p removes the density without changing the angular expression or adding a scalar potential. The compact-core equality passes by the unitary map to every invariant open Dirichlet form closure. The exact original quartic, Yukawa and positive regulator terms remain multiplication by their original expressions.

Completing the cross momentum gives metric G_f=1+DA⁻¹D*, shift DS⁻¹(ℓ−C_Y*P_B), and the additional positive S⁻¹ square, with S=A+D*D. At a commuting frozen background, each root has kinetic matrix 1+vvᵀ/μ₁² and potential matrix |μ|²1−vvᵀ. Their product is |μ|²1, so all sixteen real frequencies per root are the full |μ|. The annihilation-square identity retains this cancellation even for arbitrary noncommuting finite external-generator components: only their commutators with position enter. The frozen fast operator is an annihilation square plus its positive orbital square and the complete fermion excitation operator.

For the actual live derivative, the exact adjoint turns the internal first-order annihilation cross term into a scalar divergence quadratic in Y. The source records its full matrix ordering and coefficient. The simplified commuting expression is only a pointwise value, with the chosen quadratic extension explicitly required to agree with the actual frozen potential at that point. Differentiating that value off the commuting locus is not justified. The live divergence, noncommuting curvature and nonlinear potentials remain to be bounded before a broad-block heat theorem can follow.

[Commuting normal projection in Schatten four](commuting-normal-schatten-four.md) supplies a separate amplitude-independent estimate. A finite-matrix sign-multiplier identity, including tied labels, proves its S₄ norm at most 1+√2. The spherical sign average then represents each commuting Riesz component, retaining rectangular sizes and finite Schatten amplifications. The actual normal projection has ℓ²(S₄) norm at most 28+18√2 and both row and column S₄ norms below 79. The associated Hermitian cross fourth moment is therefore preserved up to a fixed fourth-power factor, independently of rank, amplitude, spectral width and minimum positive gap. No operator-norm endpoint, noncommuting extension or projection-derivative estimate is inferred.

The root read both complete source–review pairs, forty-seven numbered source equations in total, and independently checked the spectral coordinate inverse, full real metric normalization, harmonic determinant, exact density removal, arbitrary external matrices, Woodbury completion, all oscillator frequencies, annihilation adjoints and live divergence. The sign identity, tie correction, fourth-norm contraction, angular constant, row/column bounds and quartic consequence also pass. The [kinetic review](ordered-oblique-block-kinetic-review.md) and [Schatten review](commuting-normal-schatten-four-review.md) are frozen. These results give actual broad geometry and commuting fourth-moment control, while the broad live heat bound and the full thermal objective remain unresolved.


### Complete correlated amplification deficit

The amended [correlated color amplification](correlated-color-amplification.md) now determines the full energy error for the specified exact-Gibbs-marginal construction in a fixed-mass low-temperature region. Write l=k², a=𝒬_k/k, b=𝒞_k/√k and τ=(l+a)/2−b. The complete quartic compression has nonnegative cross interactions, and every term contributed by the independent pure real centered isotropic Gaussian auxiliary state is nonnegative. The color estimates 1≤a≤k and b²≤la imply τ>l/24. Entropy-preserving coordinate dilation of the actual untruncated Gibbs state proves its exact virial identity by a finite scalar variational derivative.

Writing E=⟨H_{n,m}⟩ and 𝓜=⟨𝕄_{n,m}⟩ for the source total and regulator energies, that identity and the bosonic spectral floor yield ΔE≥τc_b n²−[τ+(l−a)/3]E+[τ+2(l−a)/3]𝓜. Thus E≤c_b n²/16 implies ΔE≥7lc_b n²/384≥c_b(kn)²/64. For 0<m≤e⁻¹, the original oscillator pressure bound and a convex backward secant give E/n²≤2ε(m)+2P_m/β, so ε(m)≤c_b/64 and β≥max{2,64P_m/c_b} supply an explicit rank-independent region. Subadditivity and the pure auxiliary state give the corresponding free-entropy deficit βc_b(kn)²/64. The bound is uniform over both ranks, tensor bases, all exact source couplings and every positive auxiliary variance. For Pauli doubling the larger sufficient region 0<m≤e⁻¹, ε(m)≤c_b/8, β≥max{2,8P_m/c_b} gives ΔE≥c_b n²/2. These temperature thresholds depend on mass.

The same amended source provides a constructive coupling using all radial and tracefree spatial covariance channels. Centering the sign of the sandwiched cross interaction against every product-state one-site conditional expectation gives a bounded perturbation with exactly vanishing marginal variations. The resulting energy gain is t‖√σU√σ‖₁/(2l), while the exact marginal entropy defect is at most log(1+t²)≤t². It strictly improves product free entropy at a suitable positive t. For actual finite-occupation Gibbs inputs, the susceptibility is (ΣL²)(5184a₁/₂²+44b₁/₂²), and the explicitly bounded compressed interaction gives a quantitative gain certificate. The required rank scale of these susceptibilities is still unproved; finite-cutoff strictness requires a nonzero compressed interaction.

The root reread the full thirty-five-equation source and independently verified the conditional expectations, all infinite-dimensional sandwich and entropy operations, compressed-observable norm bound, susceptibility coefficients, complete auxiliary energy, virial argument and all amplification constants. The revised [independent review](correlated-color-amplification-review.md) checks the same conclusions. This updates the earlier undetermined-error statement for the specified class and parameter region. It does not constrain target singlet recovery, which can change the marginals, nor other amplification maps or the full thermal limits. The complete deficit uses untruncated Gibbs inputs; it is not extended by an unjustified cutoff virial identity.


### Broad scalar energy and capped divergence

[Ordered scalar block energy](ordered-scalar-block-energy.md) uses the actual ordered gap to split the exact one-particle fermion matrix into its invertible fast block and unrestricted slow block. The full trace-norm perturbation costs at most 8Ny²/r in the scalar minimum. The exact quartic is V_lin+N‖F_B+Q_Y‖²/2, retaining its signed internal-curvature term. An elementary rectangular pair inequality proves the sharp cross bound V_Y≤Ny⁴/4, including an equality example for every pair of block sizes. On the aggregate cap y²≤ρ²=Cpq/(Nr), the scalar fermion cost is 8Cpq/r², while the internal potential survives as (√V_int−√Nρ²/2)_+². Integrating this pointwise inequality retains the entire actual oblique kinetic form and original regulator on the invariant compact core.

The weaker curvature allowance is proportional to (pq)²/(Nr²), which is O(N³/r²) for macroscopic blocks. It therefore does not supply the required extensive global heat estimate. A rank-three Pauli example attains the sharp cross quartic and has a negative full quadratic Hessian despite a positive linear-commutator square. The displayed direction is also orthogonal to the cross orbit. Its large-amplitude version violates the maximal-coordinate selection and need not satisfy the coarea valley hypothesis; it is not asserted as a heat obstruction.

[Ordered oblique divergence diagnostic](ordered-oblique-divergence-diagnostic.md) computes the complete live coefficient at a commuting three-color point, including all off-locus derivatives of the actual quadratic Hessian. Sylvester differentiation and contraction over all thirty-two internal Hermitian directions yield a low-frequency negative coefficient growing as −R/(2r²). The uncapped oscillator ground state disproves an amplitude-independent relative bound for this moving scalar alone, but its physical longitudinal variance grows as √(r²+R²)/(Nr²). It is not supported in a fixed coarea-scale ball.

On the physical ball, anisotropic uncertainty instead gives T_G≥(Tr√G)²/(8Nρ²). Keeping all but a fraction ρ²/(16r²) of the nonnegative frozen excitation operator compensates the amplitude growth, with scalar cost 8Nρ⁴+3ρ²/(2r). At N=3 and ρ²=2C/(3r), this is (32C²/3+C)/r² and the retained fraction is 1−C/(24r³), provided r³≥C/12. Min–max and Dirichlet enlargement then give the explicit frozen scalar heat bound. Constant finite Hermitian momentum shifts preserve the form estimate, but the explicit oscillator trace is claimed only without those shifts. The live shift containing block derivatives is outside this argument.

The root fully read both source–review pairs, all fifty-three source equations, and the complete [numerical artifact](ordered-oblique-divergence-check.py). Independent rederivation verified the trace factors, sharp pair estimate, cap and curvature constants, exact off-locus derivative, anisotropic uncertainty and heat multiplicities. Running the documented uv command reproduced the full-matrix quadratic error 1.14×10⁻¹² and the smallest-step raw divergence error below 7.1×10⁻⁸. The [scalar review](ordered-scalar-block-energy-review.md) and [divergence review](ordered-oblique-divergence-diagnostic-review.md) pass. These estimates retain useful broad-block terms and resolve the apparent capped divergence in the stated family; general rank control, the full live heat theorem and every prescribed thermal limit remain unresolved.


### Central-gap noncommuting fast heat

[Central-gap curl heat](central-gap-curl-heat.md) proves the frozen cancellation needed for arbitrary eight transverse Hermitian difference operators when D₁=rI. The positive linear-commutator matrix is (K₀)ᵢⱼ=δᵢⱼS−DⱼDᵢ, and its actual oblique kinetic metric is G=I+r⁻²DD*. A real chiral Clifford channel averages r²+FF* to K₀+DD*, without any transverse commutator or amplitude bound. The trace square-root variational inequality then bounds half the full fast Dirac trace norm by Tr√(K₀+DD*).

A separate trace-stretch lemma uses K₀≥r²I. After writing K₀=r²A² with A≥I and B=DD*/r², interpolate A_t=I+t(A−I) in M_t=A²+A_tBA_t. The derivative of Tr√M_t is Tr C_t[√M_t−A M_t⁻¹/²A]≥0, with C_t=(A−I)A_t⁻¹. This proves the comparison with the actual oscillator zero point and hence nonnegative total frozen fast energy. The stronger bound by 8Tr√S is proved separately when at most two transverse operators are independent, by a Hermitian characteristic-polynomial linearization; that stronger comparator is not claimed for eight arbitrary operators.

Both complete bosonic and fermionic excitation gaps are at least r. The scalar frozen trace is therefore bounded by (1−e⁻ᵝʳ)⁻¹⁶ᵖᑫ. Completing the orbital square retains arbitrary finite Hermitian charge components, including ones that mix the coefficient and fast Fock factors. Unitary-connection heat domination followed by Golden–Thompson bounds the full charged fast trace by dim(𝒜)coth(βr/2)¹⁶ᵖᑫ, independently of the charge norm. The actual live internal derivative and signed internal–cross curvature pairing remain outside this frozen operator, and the central-gap hypothesis is explicit. No canonical child heat comparison or global thermal limit is inferred.

The root read the entire final source and [independent review](central-gap-curl-heat-review.md), all thirty-three source equations, and independently rederived the Clifford average, trace derivative, Hermitian linearization, real and complex multiplicities, arbitrary-charge square completion and heat domination. These arguments pass without a numerical assumption. Two independent readers also checked the exact canonical summary. The resulting frozen estimate is uniform in transverse amplitude and finite charge but retains its central-gap and positive-curl-potential hypotheses; it does not close the remaining live comparison.


### Continuation outcome and completion audit

This continuation is **progress**. Ten substantive commits, b9e4a2d through 60775b8, add twenty proof notes, twenty corresponding independent reviews, and one reproducible numerical script. The proof notes contain 500 numbered equations. These counts were verified against the actual additions relative to 4beaa70; the separate final [canonical audit](continuation16-audit.md) is additional. The root read every new source and review in full, independently rederived the main estimates, inspected each exact canonical diff, and committed each natural batch after review. The documented uv command reproduced the maintained numerical diagnostic; the whole-unit link, anchor, equation-tag, math-delimiter and whitespace checks passed.

The actual Gibbs route now retains an exact all-rank combined defect, uniformly controls charge labels and high-Casimir tails, and identifies why the current positive recovery budgets cannot accumulate to a vanishing fixed-ratio error. Correlated color amplification has both an explicit strict improvement and a proved extensive complete deficit for its specified exact-marginal output class in a mass-dependent low-temperature region. The global heat route now has a same-mass, mass-independent logarithmic IMS estimate, its exact scalar analogue, and an arbitrary-depth charged tree budget with certified nested local geometry. Broader ordered charts have an exact kinetic form, scalar fermion and curvature bounds, a fixed-rank cap compensation, and a general noncommuting frozen fast heat theorem under a central gap.

The independent final audit read the complete current status, this continuation's journal record and the prescribed problem, with complementary source checks for the principal scope transitions. It also read the final central-gap source and review in full. The audit found one missing explicit hypothesis in a journal summary of correlated amplification: both displayed sufficient regions require 0<m≤e⁻¹. The source and status already had that restriction; the journal was corrected and independently read back before the final research commit. No other canonical overclaim was found.

The completion audit remains negative on every unresolved requirement. The common low-temperature interval with all prescribed conclusions has not been established. Fixed-mass pressure uniqueness still requires the uncontrolled combined Gibbs defect or a new global rank comparison; even pressure convergence would require an additional energy argument at every temperature claimed in the question. Mass-independent localization and the stated local heat estimates do not prove global thermal mass removal. The fixed-rank scalar asymptotic cannot be interchanged with the prescribed rank-first limit. No matching BFSS spectral asymptotic gives the 14/5 power and exact coefficient, and none of the construction-specific obstructions supplies a strict negation of the whole regulated full-singlet statement. The [completion table](../output/status.md#完成审计) therefore remains incomplete; the full goal remains active.

The next research targets are the actual all-rank Gibbs defect and a coherent broad-block heat comparison retaining the original internal Hamiltonian, signed curvature, live block derivatives and global coverage. In the latter route, the central-gap trace theorem supplies a concrete positive ingredient, while noncentral first differences and the live terms require further estimates. These are continuing routes toward the original objective, not replacement success criteria.


## Continuation 17 — coherent local form and retained entropy

The previous continuation is verified progress, as documented by its [complete audit](continuation16-audit.md). The full entry and prescribed problem were read again, and the worktree was clean at `e4f4ed3` before this continuation began. The objective remains the existence of every prescribed full-sequence energy limit and the exact low-temperature coefficient, or a strict negation under all the fixed hypotheses. No pressure subsequence, reference-state theorem, frozen oscillator calculation, or construction-specific obstruction is substituted for that objective.

Parallel research continues on the actual combined Gibbs rank defect, coherent broad-block comparison with the complete internal Hamiltonian, noncentral frozen curl cancellation, and an independent quantum variational route. The following entries record completed proof–review pairs as they are integrated. The original thermal objective remains active.

### Moment, entropy, and quantum kinetic information

[Singlet moment and entropy](singlet-moment-entropy.md) proves that the exact bosonic-vacuum singlet sector contains parity-even pure state sequences matching every fixed ordered polynomial color-trace observable of its full maximally mixed reference exponentially accurately. The observables may contain momenta and fermions, and arbitrary fixed powers of the rank may normalize them. Compressed polynomial norms grow at most polynomially, whereas the even fermion-singlet dimension is exactly half the exponentially large total fermion-singlet dimension. Vanishing low-degree gauge supertraces identify the even and full reference expectations; Haar second moments and a countable Borel–Cantelli argument produce one sequence for every fixed observable.

The two entropy densities are zero and the established positive fermion-singlet entropy s_F. Their exact physical energies nevertheless both equal (N²−1)(45+9m²)/4. This concerns reference states and shows that ordinary density-matrix entropy is not determined by their asymptotic polynomial-moment equivalence class. It neither gives an interacting Gibbs entropy lower bound nor obstructs an entropy envelope maximizing over compatible approximations.

A separate exact identity applies to the actual regulated Gibbs states through their finite quadratic form moments. With Π=P/N and normalized color/state expectation τ, the ordered commutator has τ([X_I,Π_J])=iδ_IJ(1−N⁻²). A finite joint moment limit at this physical scaling is therefore nontracial. Coordinate-only color moments remain tracial, but the singlet phase exp(icNR²/2) preserves all of them while increasing the reference energy by 9c²(N²−1)/4. A quantum variational construction must retain the missing kinetic information as well as entropy-compatible approximations.

The root read both complete files, all seventeen numbered source equations, and independently rederived the norm, parity, concentration, quartic, CCR, domain, and phase calculations. The [independent review](singlet-moment-entropy-review.md) passes. The primary text of Hiai's free-pressure paper was also checked directly: Definition 2.2 uses a rank limsup, and Proposition 7.2(2) assumes the full pressure limit before its entropy identification. Its classical matrix-integral duality does not prove the rank equality missing here. The alternative route remains open; the new theorem identifies concrete information it must preserve.


### Noncentral gap with commuting transverse difference

[Noncentral commuting curl heat](noncentral-commuting-curl-heat.md) proves the full frozen cancellation when e=D₁ is any positive matrix and the eight transverse differences commute with one another. The first difference need not commute with them. This is complementary to the previous central-gap theorem, which allows all transverse commutators. In the new class K₀=I₈⊗S−DD*, K₀D=(I₈⊗e²)D, and the kinetic metric retains the exact coefficient G=I+De⁻²D*.

For z>0, write A=z+ΣDⱼ², R=z+S, U=ΣDⱼR⁻¹Dⱼ. Rectangular determinant reduction, with its noncommuting products kept in order, gives det(z+GK₀)=det(R)⁸det(S−RU)/det(e²). The Hermitian Kraus operators √z A⁻¹/² and DⱼA⁻¹/² define a positive, unital, trace-preserving map Φ. With X=A¹/²R⁻¹A¹/², the identity S−RU=RΦ(1−X) and scalar logarithmic Jensen in the input/output eigenbases give det(z+GK₀)≥det(z+S)⁸. The logarithmic square-root integral then proves E_B≥8Tr√S. Pinching the complete noncentral Dirac square bounds half its trace norm by the same scalar inertia, retaining every [e,Dⱼ] term before pinching.

Both excitation gaps are at least r. Exact Woodbury completion keeps arbitrary finite Hermitian orbital matrices, even when they mix the auxiliary and full fast Fock factors. Unitary-connection heat domination and Golden–Thompson consequently give Tr exp(−βH_fr)≤dim(𝒜)coth(βr/2)¹⁶ᵖᑫ, with no charge or amplitude cost. There are sixteen real bosonic and sixteen complex fermionic modes per complex cross-color mode. The single auxiliary dimension factor does not recount the fast fermions.

For physical block differences, transverse mutual commutation forces both internal transverse tuples to commute. The signed internal–cross curvature pairing therefore vanishes on Y₁=0, so this K₀ is the actual frozen quadratic Hessian; the positive cross quartic remains separate. Internal commutators involving B₁ can still be nonzero. The exact commuting locus need not be an open chart, and the live block derivative, cross Yukawa coupling and coefficient derivatives remain outside this frozen operator. No live heat theorem or global thermal limit is inferred.

The root read all twenty-eight source equations and the complete nineteen-equation [independent review](noncentral-commuting-curl-heat-review.md), rederiving the determinant order, averaging argument, trace integral, noncentral Dirac comparison, realification, arbitrary-charge completion, heat domination and physical curvature cancellation. All pass. Additional independent whole-source checks agree. This extends the proved frozen class without claiming the still-open general case with noncentral first difference and noncommuting transverse operators.


### General ordered curl defect

[Ordered curl curvature defect](ordered-curl-curvature-defect.md) proves a frozen replacement for arbitrary noncentral positive first difference and noncommuting transverse blocks. Retaining all nine flat cross coordinates gives an exact restricted supercharge square and the raw inequality E₉≥Tr|𝒟|/2. Comparing the full curl matrix with the eight-coordinate oblique curl by the trace norm triangle inequality then gives E_B+ε_f≥−Δ_curl, where Δ_curl is the trace norm of the background-curvature column ([D_I,D_J]e⁻¹). An explicit Pauli background disproves the stronger intermediate ordering E_B≥E₉, while remaining compatible with the central-gap zero-defect theorem.

The physical rectangular trace identity bounds Δ_curl by r⁻¹√[2pq max(p,q)/N]√V_int. Spending δV_int gives the scalar allowance pq max(p,q)/(2Nδr²). The full finite-charge frozen heat trace is at most dim(𝒜) exp(βΔ_curl)coth(βr/2)¹⁶ᵖᑫ, with no charge-norm bound. This curvature column is distinct from the signed cross-coordinate curvature pairing in the actual Hessian. The internal-quartic loss is not identified with a complete child-energy loss, and the live block derivative and Yukawa mixing remain outside the result.

The root read all thirty-two source equations and the complete twelve-equation [independent review](ordered-curl-curvature-defect-review.md), checking the restricted supercharge signs, real/complex factors, ordered inverse, physical rank coefficient, finite-charge completion, and heat argument. The exact Pauli characteristic polynomials were independently checked in the review. All pass within the frozen scope; the general live comparison and prescribed thermal limits remain open.


### Actual corner work and overlap compensation

[Corner dilation slack](corner-dilation-slack.md) optimizes a single further bosonic dilation of the actual Gibbs corner. The exact signed energy is strictly convex as a function of the positive scale. Its improvement is bounded above and below by the squared virial residual with explicit coefficients; at fixed mass it is O((1−n/N)²N²). The unchanged charge probabilities and entropy turn that work into a sector-relative-entropy lower bound. The exact combined rank defect itself is invariant under the retained rewrite, so the work cannot be counted twice or treated as a first-order near-equal-rank cancellation.

[Gram cell coupling reduction](gram-cell-coupling-reduction.md) partitions the full 45-dimensional spatial Gram matrix at mesh 1/n, with a retained exterior identity branch. Its pointwise IMS cost is O_K(1), and its label entropy is at most 45log n+C_K. Separate optimal dilations extract actual conditional work while retaining the output sector relative entropy. On the exact bounded radial core, the bracket quartic becomes an anisotropic quadratic potential plus its corrected quartic and an O(1) freezing error in each Dirichlet cell. The cells remain in the heat traces, including when an effective mass is negative. The core backward secant is well defined but still leaves an uncontrolled pressure increment. Applied instead to the original full-rank singlet Gibbs state, passivity bounds the extracted work by O(log N) and the weighted active-branch absolute virial residual by C N√(1+log N), without Gram concentration. This argument is not transferred to charged lower-rank corners.

[Overlap carrier compensation](overlap-carrier-compensation.md) proves that the two original overlap gaps absorb a positive fraction of carrier entropy and multiplicity correlation. A biased pair cover, with every signed conditional chain increment retained, gives the explicit all-rank coefficient. Retaining the complementary nested-cover gap improves it for n≥N−n to θ=α min{1,(N−n)/(n−1)}, tending to 1/4 at equal halves. The Cartan allowance is uniformly O(1/n) after normalization. Full singlet support identifies R_joint=R_sec+I_mult+C_ch with the relative entropy to the corner Gibbs factor and the actual conditional boundary state. The Gram channel preserves this reference. Its complete extracted work therefore has coefficient one in the weighted remainder (1−θ)R_sec+θR_joint, while the output relative entropies remain nonnegative and retained.

The root read all three complete sources and reviews, including the seventy-seven numbered source equations, unnumbered nested-cover strengthening, and cover optimization. The final bosonic-inversion wording in the single-dilation source was read back. The [dilation](corner-dilation-slack-review.md), [Gram](gram-cell-coupling-reduction-review.md), and [overlap](overlap-carrier-compensation-review.md) reviews pass. The remaining reduced carrier cost, charged heat excess, and interaction expression have no proved vanishing normalized upper bound. These positive actual-state estimates do not close full-sequence pressure convergence, all-temperature energy convergence, mass removal, or the requested low-temperature law.


### Coherent curvature, operator cap, and Gaussian derivative

[Coherent curvature form](coherent-curvature-form.md) proves H_ch+λR_curv+λ²V_Y≥0 by a genuine one-parameter supercharge square on fixed raw axial variables. Its discriminant bounds the signed curvature using the complete child energy, including all slow fermions and the free relative center. A separate full-Fock completion gives F(Y)+ηF_ex≥−8N|Y|²/(ηr), keeping the slow Yukawa operator unchanged. The combined actual compact-core inequality retains (1−ε)H_ch and the entire live angular kinetic square, while the negative remainders are (ε⁻¹−1)V_Y and 8N|Y|²/(ηr). The proof does not remove the block derivative from that square or claim a completed heat comparison.

[Cross operator cap](cross-operator-cap.md) imposes simultaneous row and column Gram operator bounds L²/r. A sharp anticommutator identity yields V_Y≤4pq(1−1/s)L⁴/r² for s≤8. Together with the quadratic bound this makes the coherent-form scalar allowance extensive. The same cap bounds the live angular coefficient by 4L²/r³, but does not justify spending bare block kinetic energy. An exact rank-one example separates this cap from the old Hilbert–Schmidt cap. A second, commuting background with a strictly maximal distinguished coordinate has raw axial vacuum cap probability at most (4eL²r/ω)^(N/2)→0, with ω of order r√N. This concerns the raw frozen vacuum, not the actual interacting Gibbs measure or all possible coverings.

[Ordered Gaussian Fisher estimate](ordered-gaussian-fisher.md) differentiates the actual positive curl Gaussian through AGA=K, with G=I+De⁻²D*. The relative Sylvester equation contracts Hilbert–Schmidt norm by 1/2. The exact physical block derivative sum, including the relative center, then bounds the flat block kinetic cost by [(73+4√2+16√7)/8]pq/r²<16pq/r². Pointwise normalization cancels the cross derivative against any child wavefunction. The isometry therefore preserves the complete child form with coefficient one and adds at most that scalar, including on its Dirichlet form closure. It uses the full cross space; the cap counterexample prevents silently identifying it with a cap-supported vacuum. Live angular terms, fermion dressing, and the complete interaction remain separate.

The root read the complete sources and reviews, all sixty-eight numbered source equations, and rechecked the supercharge discriminant, fermion square completion, cap normalization, gamma tail, Riccati ordering, physical derivative sum, and closure argument. The [coherent-form](coherent-curvature-form-review.md), [cap](cross-operator-cap-review.md), and [Gaussian](ordered-gaussian-fisher-review.md) audits pass. All conclusions retain their respective raw-coordinate, cap, frozen, or flat-derivative scopes. None closes the live coupled heat estimate or any prescribed thermal limit.


### Requested pause and handoff

Owner explicitly requested completion and commitment of the current batch, followed by a goal pause and a stop for the root and all active descendants. The five research commits above contain nine complete proof–review pairs and 222 numbered source equations. No next batch was started. The 27-equation axial-supercharge draft landed at the branch stop and is preserved with an explicit unreviewed label, outside every completed theorem count and canonical claim. Unassembled Gaussian-conditioning and quantitative commuting-background calculations are not promoted to completed results.

The [brief handoff](continuation17-handoff.md) records the completed commits and remaining questions. The prescribed full-sequence energy limits, mass removal, low-temperature power and coefficient, and alternative strict negation remain unresolved. The pause is at Owner's request, not a claim that the objective is achieved or that further research is impossible.

Two independent final readers checked the exact canonical additions against the completed sources and found no correction. The whole-unit structural check passed on 370 Markdown files, 3,262 local links, and 341 heading anchors; all 222 completed source tags are consecutive, and every changed path is confined to the authorized research unit. All active descendants finished or were stopped, including dormant pending assignments. No research remains running.


## Continuation 18 — actual conditioning and live comparison

Owner resumed the original goal on 2026-10-06. The previous continuation is verified progress, not a failed completion attempt. The current worktree was clean at `4a45055`, and the complete entry was read again. Owner additionally requested file-backed detailed communication in the unit's `msg/` directory, avoidance of redundant verification without new evidence or a specific concern, and natural-batch commits mindful of concurrent work. The [coordination record](../msg/continuation18.md) assigns separate actual-Gibbs, axial-review, and live-comparison work. Completed earlier proofs are used as established dependencies; the original prescribed thermal limits remain the goal.

### Actual axial supersquare

The preserved [axial supercharge draft](ordered-axial-supercharge.md) received its first independent whole-source review, with a separate narrow domain and external-representation check. All twenty-seven equations pass without substantive correction. The exact missing ambient momentum is L₁⁻* (ℓ−C_Y*P_B−D*P_Y). Its fermionic orbital commutator cancels the determinant-density drift, leaving a Hermitian cubic fermion multiplication term. The full pulled-back column squares to the actual physical Hamiltonian and extends by its graph closure to the chosen equivariant Dirichlet domain.

The coordinate derivative part alone has an exact Yukawa deficit F_f(B_perp)/8+F_Y/16. It cannot replace the actual supersquare by a canonical child-plus-fast operator. The source retains the complete live derivative, finite external charge, all multiplication terms, and the unchanged positive regulator; no uniform estimate or new heat factorization is claimed. The root read the complete source, [review](ordered-axial-supercharge-review.md), and [domain check](../msg/axial-domain-check18.md), and checked the normalization, orbital sign, density cancellation, Yukawa fractions, and closure. The provisional label was replaced only after this audit passed. No old completed numerical or full-unit validation was rerun for this change.

### Live comparison and compatible Gaussian cap

[Ordered live curl comparison](ordered-live-curl-comparison.md) proves an actual complete-child form inequality on the explicit spectral box rI≤e≤arI, ||D||≤br and simultaneous row/column cross caps. The complete trace-removed block derivative basis obeys ΣT_a²=NI, including the relative center. Its operator-column curl and Riccati estimates bound the physical moving divergence by Nc_W(a,b)|Y|²/(2r), with the factor one half fixed by an independent real-normalization calculation. The comparison retains a common coefficient on the complete child energy, the exact live annihilation square, positive live orbital remainder, all remaining fast fermion excitations, and both original scalar mass terms. Its scalar allowance is O(pq/r²). The separate curvature-column trace defect remains; an additional commutator-column restriction bounds it by ρpq/r². No global coverage or product heat estimate is asserted.

[Bounded-shear Gaussian cap](bounded-shear-gaussian-cap.md) proves compatibility of the actual curl vacuum with fixed row/column caps under e≥rI and ||De⁻¹||≤S. The positive Riccati solution gives covariance at most √(1+S²)/(2Nr). A rectangular net bound selects fixed inner and outer radii with lost mass at most 2e⁻ᵃᴺ. The same normalized cutoff field preserves the complete flat child form with coefficient one and has derivative allowance at most 16pq/[(1−2e⁻ᵃᴺ)r²]. The full physical scalar-cutoff gradient retains the oblique factor 1+S², and its frozen oscillator IMS excess is exponentially small. Proper correlated Gaussian Wick contraction gives the extensive quartic bound (s²−1)(1+S²)pq/(4r²) before division by the retained cap probability. The source keeps its distinction between the flat child closure and the full physical closure.

The root read both complete proofs and reviews, all fifty-one numbered source equations, and independently checked the new derivative-column, normalization, covariance, cutoff, quartic, and closure arguments. The [live review](ordered-live-curl-comparison-review.md) and [cap review](bounded-shear-gaussian-cap-review.md) pass. Their file-backed [response](../msg/live-response18.md) also records an exact commuting-background obstruction to a separate amplitude-independent Euclidean estimate of the moving divergence; its precision-metric coefficient remains bounded. The exploratory numerical files are preserved as discovery diagnostics, and their already superseded numerical checks were not rerun. The next [live task](../msg/live-next-task18.md) targets the actual bosonic excitation or heat comparison, since the retained fast square still differentiates child coordinates.

### Ordered complete fermion dressing

[Ordered fermion dressing](ordered-fermion-dressing.md) removes the small transverse-amplitude assumption from the complete fast-Fock rotation. The anticommutator {Γ¹,h}=2e forces the Dirac gap and, after compression to its negative subspace, a strictly negative Sylvester solution. Every principal angle with the fixed reference sea is below π/4. The principal square root U=(sgn(h)Γ¹)¹ᐟ² is therefore globally smooth on e>0, with a uniform acute-angle bound even as transverse amplitudes grow. An enlarged periodic Fourier filter has coefficient variation less than twelve, so the complete derivative is a common conjugation filter of the physical bare currents.

The initial all-state estimate included the relative center and cost 629856(N²−1)/r². A new independently checked color argument improves the final theorem to 622080pq/r², including arbitrarily unbalanced splits. Every weight of an adjoint Majorana spin factor is a half-sum of signed positive roots. An elementary highest-component tensor argument and the physical quadratic Casimir determine its coupling to one fundamental or dual species. Particle–hole exterior duality then bounds the coupling to all 16k species by 12nk(n−1), with arbitrary correlations. The exact contracted square gives nk(16n+32k−12); the two block squares and relative center sum to at most 80Npq. The common filter and physical supercharge normalization produce the stated final constant. No external tensor-product theorem or numerical assumption is needed.

Conjugation preserves the complete child supercharges and retains any common coefficient θ∈(0,1) at scalar cost θ622080pq/[(1−θ)r²]. The inverse has the same form bound, proving preservation of every fixed-gap ordered Dirichlet child form domain, including invariant nonproduct restrictions and finite spectator factors. Near e=0 the stated extension requires the inverse-gap weighted closure. The reference filled determinant cancels the physical normal-ordering character, so the full residual excitation Casimir is at most 17N times the particle–hole number, itself bounded by the dressed fast excitation divided by r. This is a complete-fermion ingredient; no bosonic excitation estimate or global heat comparison is inferred.

The root read the complete twenty-four-equation source, original [independent review](ordered-fermion-dressing-review.md), and subsequent [interface refinement audit](../msg/interface-fermion-review18.md), independently rederiving the acute polarization, common filter, center normalization, spin-weight contraction and coherent domain argument. The new refinement received a separate representation check. Only its final transcription and propagated constants required a further readback; the settled filter and domain audits were not repeated. Detailed derivations and review exchanges are preserved in `msg/` as requested.

### Universal matrix Gram Hardy floor

[Matrix Gram Hardy bound](matrix-gram-hardy.md) proves an unconditional improvement of the newly derived oscillator–Hardy product floor. For a real d-by-s matrix, differentiating the regularized logarithmic Gram determinant gives Δlogdet(G+εI)=2(d−s−1)TrR+2ε[(TrR)²+TrR²], where R=(G+εI)⁻¹. The ground-state transform with exponent −(d−s−1)/4 has only nonnegative regularization remainders. Monotone convergence and the full ambient H¹ approximation therefore give −Δ≥(d−s−1)²Tr(G⁻¹)/4 without deleting a singular set or imposing an unproved boundary condition.

At d=N²−1, s=9 and N≥4, the physical bound is T_N≥(N²−11)²Tr(Q⁻¹)/(8N²). The pointwise eigenvalue inequality w(Q)[Tr(Q⁻¹)]²≥2916, Jensen's inequality, and W_N≥[N/(N+2)]N²w(Q) yield (⟨T_N⟩/N²)²⟨W_N⟩/N²≥(729/16) · N/(N+2) · (1−11/N²)⁴. A physical Gaussian singlet sequence attains the leading constant 729/16. This is an asymptotically sharp universal product bound for every state of finite kinetic and bracket-quartic expectation, including each rare conditional branch after any finite scalar dilation. It requires neither a Gibbs property, conditioning, nor a finite radial moment. The separate weaker oscillator–Hardy proof remains useful at N=3 and where its finite-rank constant is larger.

The root derived and assembled all fifteen source equations and read the complete [independent review](matrix-gram-hardy-review.md) and [detailed audit](../msg/matrix-hardy-review18.md). A separate regularization check verified the real-coordinate derivative contractions, positive signs and full-domain passage. No numerical test or repeated conditioning audit was needed. This removes the need for Gaussian conditioning to establish the leading positive bracket floor, but does not bound the kinetic mean through mass removal, control Yukawa cancellation, or assign the combined rank-comparison sign. The original thermal objective remains unresolved.

### Actual Gaussian conditioning and conditional corner floor

[Gaussian Gram conditioning](gaussian-gram-conditioning.md) constructs a full physical instrument with continuum Gaussian multipliers and countably many bins. It keeps every outcome and all fermions, with exact energy increase 5⟨R²⟩/(2N³ε²) and mean Gram squared error at most 225ε²/2. Its forgotten channel is a Gaussian mixture of product phase unitaries across every color cut. Pointer entropy first proves finiteness; actual Gibbs optimality and Holevo data processing then bound every forgotten cut-entropy gain by βe_ε. The averaged branch entropy is kept distinct from this forgotten-state gain. At ε=1/n, the complete retained rank expression transfers with error O((1+log n)/n²), uniformly over all N>n without a fixed-ratio assumption.

The countable charge argument proves absolute sector-energy and partition-log summability before rearrangement. The joint reference uses each branch's own actual conditional boundary state, preserving full charge coherence in the global entropy. Both sector and joint relative-entropy transfers have explicit nonnegative decompositions after adding β(1−α)e_ε. Full physical inversion and dilation share one O(1+log n) work budget, giving an average absolute virial residual O(N√(1+log n)); no branch is assumed Gibbs. The assembled corner inequality retains all output relative entropy, carrier, charged heat, overlap and residual energy terms. Its normalized conditioning error vanishes, but the complete remaining upper expression still has no proved vanishing bound.

[Conditional corner energy floor](conditional-corner-energy-floor.md) separately optimizes every branch of any physical finite or countable ensemble with finite indicated moments. Its direct oscillator–Hardy estimate supplies a scale-invariant finite-rank product down to N=3; the independently completed matrix Gram Hardy theorem supplies the sharper constant tending to 729/16 for N≥4. Optimizing each full physical branch first gives exact virial and mean kinetic bound C_*=t̄+2√(t̄ē)+5ē/3. A positive decreasing convex minorant Φ_c then proves R̄≥(1−x)(Φ_c(C_*)−ē)−xb̄, including optional inversion with its correct corner factor. The actual Gaussian ensemble has b̄/(1−x)=O((1+log n)/n) uniformly over N>n. This is a conditional positivity criterion: its required low-energy margin has not been established through the prescribed thermal limits, and a positive energy remainder need not give a positive total pressure defect.

The root read both complete sources and [Gaussian](gaussian-gram-conditioning-review.md) and [conditional-floor](conditional-corner-energy-floor-review.md) reviews, all seventy-one numbered source equations and the added matrix-Hardy corollary. The instrument/domain, entropy/countable reference, pressure accounting, inversion and optimization branches supplied independent checks; the root independently checked the constants, exact energy and entropy identities, rank-uniform errors, and application boundaries. Only the new transcription and imported hypotheses were checked again during assembly. Both proof–review pairs are complete. Detailed exchanges remain in `msg/`; the continuing softly pinned Gibbs proposal is separate from these completed statements.


### Genuine pinned Gibbs reference

[Gaussian pinned Gibbs comparison](gaussian-pinned-gibbs.md) replaces a proposed thermal interpretation of conditioned branches by an exact quantitative comparison. The quadratic Gram pins are nonnegative physical multiplication operators, and a shifted Gaussian lattice sum plus Golden–Thompson bounds the sum of their genuine full-singlet partition functions. The complete recorded relative entropy retains D(p||r) and every branch divergence. Forgotten entropy positivity and the classical record bound cancel the logarithmic bin entropy from its upper estimate, giving O(n⁻²) after division by N² uniformly over all N>n at resolution 1/n. The same identities sandwich the normalized pinned partition sum around the original pressure with that precision.

The positive Gram quartic also stabilizes the previously unstable backward corner-coupling path. A fixed choice κ=16 permits step h=1 at every allowed rank. The proof retains the actual Gaussian center law, verifies the confining form and countable absolute summability, and derives an upper secant for the original interaction together with the favorable negative backward-reference divergence. The weighted backward free energies remain unestimated and cannot be replaced by an unrestricted sum of backward pins. Data processing supplies only the true marginal of the full pinned state, not an independent lower-rank Gibbs state.

The root read all twelve source equations and the complete [independent review](gaussian-pinned-gibbs-review.md), including the unbounded pin form passage, entropy cancellation, pressure sandwich, quartic stability, and signed secant. The result and review are frozen. No earlier conditioning verification was repeated. The next [rank task](../msg/pinned-rank-next-task18.md) targets the surviving charged and conditional expression rather than assuming its sign. The original prescribed thermal limits remain unresolved.


### Complete bosonic frame and actual local reference heat

[Ordered bosonic squeeze](ordered-bosonic-squeeze.md) constructs the exact equivariant positive half-density map Y=√r A⁻¹ᐟ²z on the complete fast space. Its oscillator has the fixed reference number grading. The retained charged orbital remainder completes an exact Woodbury identity, yielding the charge-independent coefficient (1+b²)⁻¹ᐟ² on that number. Every spatial and relative-center derivative is included in the complete child supercharge connection. The all-state connection estimate has scalar allowance 8C_sq pq/r² and an excitation allowance β_q/r³. Its actual transformed support remains ρ(S(B)z)≤L/√r.

A new rectangular row/column Banach-algebra argument controls the Riccati solution and its positive and negative half-powers under b≤1/[32(a+1)], with arbitrary fixed axial width a. Mixed physical-Hilbert/row-column derivatives then replace β_q by β_*=C_sq+1152ka²(a+1/2)²L², independent of both ranks. The joint form-norm equivalence is proved on the exact transformed Dirichlet closure. The theorem neither substitutes a reference cap nor extrapolates the stronger constant to arbitrary transverse amplitude.

[Ordered live reference heat](ordered-live-reference-heat.md) assembles an actual local form comparison. The cap controls the live angular graph by δ=2L/r³ᐟ². Young's inequality removes its block derivative; an exact complete-child repair bounds the resulting bare kinetic deficit using the slow fermion multiplication on the spectral box. This incurs an explicit O(N²/√r) scalar remainder. The charge-uniform frozen bosonic coercivity and the two complete dressings then retain cH_ch+γ_BN_0+γ_Fr n_ex, plus both original mass terms, with no block derivative left in the reference fast operators.

The actual transported Dirichlet domain embeds by zero extension into any containing product of canonical child domains and the full reference fiber. The residual invariant multiplicity trace retains every charged child and external representation. Child mass surplus and fast mass are explicitly discarded only in the heat comparator; its child inverse temperature is βc at original mass m, while the center frequency is m√c. Dimension-normalized complete child envelopes give the stated bivariate fast product, with one external dim R factor. Under the rank-independent transverse hypothesis, θ_F=θ_B=1−r⁻¹ᐟ² and η=1/2 yield c≥1−2r⁻¹ᐟ²−4Lr⁻³ᐟ², γ_B≥1/(4√g), and a normalized scalar cost O(r⁻¹ᐟ²).

The root read the full squeeze source with its thirty-one main and eighteen row/column equation tags, the [squeeze review](ordered-bosonic-squeeze-review.md), all thirty-five integrated heat equations, and the [heat review](ordered-live-reference-heat-review.md). The new Riccati contraction, mixed-norm derivative, charged Woodbury identity, derivative-decoupling repair, sequential constants, projected multiplicities, mass factors, and near-unit choice were independently checked. The final audits pass. Earlier completed fermion and cap audits were used as dependencies and not repeated. Detailed intermediate derivations and the scoped failures of raw partial-trace shortcuts are preserved in `msg/`. The new [broad-curvature task](../msg/live-broad-curvature-task18.md) targets the explicit small-transverse restriction; global covering, localization, child-envelope recursion, and every prescribed thermal limit remain open.


### Broad transverse squeeze from curvature

[Ordered curvature squeeze](ordered-curvature-squeeze.md) removes the extra small-transverse or minority-rank condition from the complete local heat comparison. The exact curl identity gives KG=Lambda_8+F+Te⁻²D*, with the commutator column T in its correct order. Each commutator is an actual skew-Hermitian difference, so its Hilbert bound also controls both rectangular Gram norms. Bounded perturbation of the scalar inertia and subordination yield row/column resolvents and semigroups for the actual products, rather than their commuting approximation.

A new self-adjoint Hodge candidate A_0 and the parametrix (I+D(e²+u sqrt(Lambda))⁻¹D*)(sqrt(Lambda)+u)⁻¹ give the actual positive precision resolvent by a controlled Neumann inverse. The noncommuting middle inverse is bounded by a Trotter product. Differentiating the original Riccati integral with Hilbert norms on the left and rectangular norms on the right then controls every physical variation without differentiating a curvature-restricted error estimate. The exact transported-cap identity J_H z=−r⁻¹ᐟ²(partial_H A¹ᐟ²)Y eliminates an unnecessary inverse-cap conversion. It yields beta_broad=C_sq+D_broad²L² independent of both ranks for every fixed a,b.

The complete all-state squeeze and projected heat theorem inherit this constant, with the same finite external charge, exact support and closed physical forms. The direct absolute-curvature version requires r²>=2C_1 c_curv and gives normalized scalar error C(a,b,L)/sqrt(r)+c_curv/(4r). Thus bounded absolute curvature or c_curv=o(r) suffices for vanishing error. Curvature cannot subsequently be removed by merely using a worse scalar defect, because it is also a hypothesis of the new derivative theorem.

The root read the complete thirty-eight-equation source and [whole-result review](ordered-curvature-squeeze-review.md), independently checked the new parametrix ordering and constants, full derivative integral, exact cap identity and absolute-curvature substitution, and preserved these new checks in `msg/`. Separate value, derivative, semigroup, and final scope audits all pass. The previous completed sources remain frozen. This is an actual extension of the available local theorem, not a global covering or thermal-limit result.

### Imbalance repair and complete tree budget

[Ordered imbalance tree heat](ordered-imbalance-tree-heat.md) separates the angular Young parameter from the coherent-curvature Young parameter. The exact complete-child repair then retains a coefficient greater than one half with leading scalar allowance C_imb (p+q) sqrt(pq)/sqrt(r), improving the earlier total-rank-square allowance for unequal blocks. Sequential complete fermion and boson dressings preserve the original two mass terms, every fast occupation, the actual transported cap, and arbitrary finite external charge.

The inherited ambient dilation supplies factors gamma^(3/2) in the leading allowance and gamma^3 in both dressing costs. On any binary rank tree, gaps r_v >= R max(1,gamma_v z_v^2), together with dressing losses proportional to the cube-root drop to the larger child, make every path loss telescope. All child inverse temperatures remain between b_* beta and beta, with b_* >= 1/2; both fast gaps remain positive. The complete scalar sum is at most A_R N^2 with A_R tending to zero. The existing bounded-terminal envelope then supplies an explicit mass-independent planar coefficient, apart from at most N-1 center factors whose normalized logarithm vanishes at fixed positive mass.

The root derived and read all twenty-three canonical equations, the [complete review](ordered-imbalance-tree-heat-review.md), and the independent [ambient and tree check](../msg/live-imbalance-scaling-check18.md). Both checks pass, including the physical mass, strict fast positivity, complete multiplicity normalization, and enlarged-gap qualification. A transcription error in the external-representation subscript was corrected before freezing. Validation is restricted to this new batch and its touched links. The minimum-gap rule gives a conditional O(RN) localization sum only if the actual gradient hypothesis is separately supplied. Global coverage, complementary regions, compatible child products, fixed terminal caps, and controlled labels remain necessary; the full thermal objective is still open.

### Actual corner pin transport

[Corner Gram pin transport](corner-gram-pin-transport.md) derives the complete fourth Haar moment of a traceless compressed matrix and a variance bound with constant 32, retaining the factor 1-n/N. Orthogonal flavor rotation and balanced polarization transfer this estimate to the complete Gram matrix without an extra flavor factor. The naturally dilated corner pin has O(n) average cost. Splitting the original pin into its two exact positive terms also has O(n) cost uniformly across every N>n, including nearly full corners and arbitrarily small corner fractions.

The separated reference is defined by restricting the added form to the original physical Hilbert space. It is neither a projected ambient exponential nor a product of independent corner and boundary Gibbs factors. At resolution 1/N, its recorded divergence is O(n), so every fixed channel has O(1/n) corner-normalized divergence. Both the changed partition label law and the variant retaining the original law are controlled. The same-rank separated partition sum has normalized pressure error O(n/N^2). The canonical lower-rank charged comparison admits a separate exact pin replacement: changing sector and actual-boundary joint remainders together cancels the charged partition logarithms, leaving the actual pin energy and a nonpositive singlet logarithm. The full replacement costs O(1/n).

The root read all twenty-seven source equations and the complete [transport review](corner-gram-pin-transport-review.md), independently checking the fourth-moment coefficient bounds, polarization, fine-resolution normalization, physical form construction, and charged replacement signs. The independent character-table calculation and shorter entry-moment argument agree. Countable charge and label logarithms are proved absolutely integrable before subtraction; a Gaussian singlet trial supplies the canonical pinned singlet bound. The review passes, and the source is frozen. The separate actual Yukawa removal result remains in [its message](../msg/pinned-cross-operator-response18.md); it is not added to this theorem's scope.

### Fine resolution and true modular remainder

[Fine pinned rank comparison](fine-pinned-rank-comparison.md) makes the 1/N resolution compatible with a uniform one-sided transfer of the original complete rank expression. The negative charge-entropy change is retained, and only the original Gibbs Cartan entropy is spent. The label conditional mutual information carries the full-rank divisor, so its logarithmic N dependence still yields a uniform O(1/n) upper allowance for all N>n. This is weaker than the earlier absolute estimate at resolution 1/n, but is sufficient for the new upper comparison.

At this finer resolution the full recorded divergence to the genuine pinned Gibbs family is O(1). Finite actual-to-reference cross entropies then give exact sector and joint decompositions into true-pinned modular expectations plus nonnegative information losses. Their convex combination uses one shared budget and keeps the label, charge, and boundary penalties. Its corner-normalized error is O(1/n^2), without a lower bound on the rank ratio. The assembled inequality preserves the charged heat, carrier, actual conditional boundary, overlap, and interaction terms. Applying the same parity-preserving equivariant corner output to the actual state and its reference leaves these pinned information losses invariant; the extracted work cancels its modular-energy change exactly.

The root read all twenty-seven source equations and all eighteen equations of the complete [fine comparison review](fine-pinned-rank-comparison-review.md). Independent entropy-chain and modular audits pass. Final wording restricts invariance to the transported pinned-reference divergences and requires an even equivariant output, so the fixed canonical Gibbs remainders are not incorrectly called invariant. Only the new files and touched links are structurally checked. Both new proof–review pairs are frozen. Their leading true-pinned mean-force mismatch is still uncontrolled together with the original interaction; no rank, mass-removal, or low-temperature limit is inferred.

### Exact physical separated pin

[Physical separated pin](physical-separated-pin.md) computes all four mixed fourth-moment coefficients for the traceless Haar compression of two distinct Hermitian matrices. Summing over the spatial indices expresses the separated pin as an explicit invariant quartic in the two Gram invariants, Tr(sum X_I^2)^2, and the original commutator potential, with the last coefficient negative. This is exactly the restricted physical multiplication form, since the norm of an equivariant fermion-valued singlet vector is invariant. Positivity follows from the original squared pin difference and holds on the full multiplication-form domain, not only on a compact core.

The resulting pointwise upper bound is kappa[15(tr Q)^2+13n Tr(sum X_I^2)^2/N^2]. It isolates a missing actual Gibbs single-trace moment rather than bounding it by the square of the total radius. An O(N) bound on that moment would improve full-resolution separation and recorded divergence to O(1), with corner-normalized error O(1/n^2). Such a Gibbs bound remains unproved. The review constructs physical Gaussian-orbit singlets with the established O(N^2) energy and normalized radius bounds but a single-trace moment of order N^2; it rules out deducing the extra input from those generic hypotheses.

The root derived all thirteen equations and independently checked the complete [review](physical-separated-pin-review.md), including its physical-state example. A separate character calculation reproduces all mixed coefficients and the exceptional pair (N,n)=(3,2). The coefficient allowances 5,10,13 and their sum 15 pass analytic bounds. Promotion preserves every reviewed display exactly. Only this source, its supporting message/review files, and touched links are checked in the natural commit; the earlier pin theorem remains frozen.

### Sparse root graph form

[Sparse root graph form](sparse-root-graph-form.md) explores a slow-root graph whose connected components need not supply useful separated blocks. The original totally antisymmetric structure tensor splits by the parity of its number of fast colors. The spin-averaged square uses antisymmetry but not Jacobi, giving an exact positive reference with all kinetic directions and Clifford generators retained. Weighted common-neighbor and mixed-path counts control its nonlinear error on vertex amplitude and full fast Gram caps. A projected slow square gives the precise half-Yukawa contribution, and a bounded-degree Clifford coefficient estimate is kept distinct from the full-Fock multiplicity.

Retaining the entire slow leakage inside a new positive reference removes the nondecaying slow-leakage penalty. The complete all-state inequality has scalar allowance N^2 theta(2 Delta sigma^2 tau^2+tau^4)/(1-theta), independent of total diagonal spread. With tau^2=L^2/R and theta=1-R^(-1/2), this vanishes after normalization at fixed degree and slow amplitude. The reference still includes its signed slow/fast quartic source and paired half-Yukawa term; no independent oscillator heat trace is inferred.

An actual degree-two SU(3) cancellation family has full energy O(t^2) but retained slow quartic of order t^4. The compact singlet tube construction retains orbital kinetic energy and every fermion, excluding the proposed uncapped additive comparison. A fixed-fast pointwise example separately quantifies a necessary coefficient loss. The root read all twenty-six source equations, the complete [review](sparse-root-graph-form-review.md), and the full [physical obstruction](../msg/live-graph-obstruction18.md), independently checking the square, leakage, path constants, closure, and physical scope. Promotion preserves all displays. The fixed graph does not supply a singlet-preserving moving chart or invariant cap. The new [leakage shift task](../msg/live-graph-shift-task18.md) targets the retained source and derivative connection; coverage and the original thermal limits remain open.

### Actual single-trace moment reduction

The focused [single-trace attempt](../msg/single-trace-moment-response18.md) does not prove a moment power gain. It supplies a genuine actual Gibbs cubic Ward identity with A_4=sum Tr X_I^4, nonnegative quartic force B_3, kinetic stress K_3, and quantum correction c_N=9(2N^2-3)(N^2-1)/(2N^2). The identity is Nm^2<A_4>+<B_3+F_3>=<K_3>-c_N. A complete equivariant Lipschitz spectral regularization gives entropy-preserving physical coordinate flows; monotone convergence and the established radial tail justify removal of the cutoff. No componentwise charged KMS identity or classical equipartition is assumed.

The full root-CAR calculation gives the sharp one-direction current norm 8 sum_(a<b)|y_a-y_b|. For the cubic current, Holder and Young yield |F_3|<=epsilon Nm^2 A_4+3888N^2/(5 epsilon^3 m^6). Thus a new O(N^2) kinetic-stress bound would suffice for the desired O(N) single-trace moment. More exactly, an O(N^2) upper bound on K_3-B_3 is equivalent up to the stated fixed-mass allowances. Current bounds give K_3=O(N^3), so this reduction supplies no gain. A separate spectral-tail criterion also retains the missing actual cover, cross-cap complement, charged-child sum, and same-rank denominator comparison.

The root read the complete response, [independent review](../msg/single-trace-moment-review18.md), [regularized Ward derivation](../msg/single-trace-stress-response18.md), [current derivation](../msg/single-trace-current-response18.md), and [conditional Gaussian diagnostic](../msg/single-trace-excess-response18.md). The latter verifies the favorable bosonic conditional covariance but keeps the actual time-ordered fermion factor and holonomy, which invalidate the proposed positive Gaussian-mixture shortcut. Ordinary thermal trace cyclicity also supplies no graded supersymmetric cancellation. These checked partial results and failed shortcuts are preserved in messages; no new actual moment or thermal-limit theorem is claimed.

### Genuine pinned susceptibility

[Pinned susceptibility control](pinned-susceptibility-control.md) compares two positive pin strengths using the original coefficient-one branch law. It gives an order-one mean pin energy in the genuine references, also for center translations of order 1/N. Completing the square then controls a finite Gram-source band, including the label-dependent scalar in its pressure. The Kubo–Mori covariance is O(N^2), and both orientations of the finite reference divergence are O(N^2 times the squared source step). Their adjacent-rank normalized allowances are summable. Common form domains, finite cross energies, and explicit summable branch envelopes justify every differentiation and countable subtraction.

For the Yukawa coefficient, the proved bound is integrated: the nonnegative Bregman kernel and extensive pressure slope give a quadratic integrated allowance. The actual cross deletion is multiplicative in that coefficient. Tonelli supplies one common full-measure set on which a countable chain with summable squared rank-loss weights has finite normalized forward and reverse remainders. Coefficient one can still be exceptional, and the exact three-point connector retains its derivative correction. Averaging above one and returning to one optimizes only to the previous first-order scale. Changing the Yukawa coefficient also changes the reference pin bound by a positive unpinned Gibbs divergence; its physical O(N^-2) Gram error does not persist uniformly on a fixed coefficient interval by this proof.

The complete CAR square has scalar contraction 4N R^2 and an explicit four-fermion term. The required extensive covariance would follow from an extensive upper bound on its conditionally centered contribution, which remains open. A separate [angular calculation](../msg/pinned-yukawa-angular-susceptibility18.md) proves extensive transverse spin-orbit susceptibility and quadratic unitary-rotation cost; it does not bound radial variation of the Yukawa strength.

The root read all twenty-five canonical equations, the complete [review](pinned-susceptibility-control-review.md), and the supporting pin-moment, finite-band, integrated, pointwise, and angular derivations. The raw-center constant also follows directly from the classical Gaussian outcome and its cell rounding error. Independent whole-source and component reviews pass. Only the new proof–review pair, supporting messages, and touched status and journal are validated in this natural batch. All complete pressure, energy, mass-removal, and low-temperature requirements remain open.

### Exact graph leakage transport

[Sparse root graph shift](sparse-root-graph-shift.md) completes the range component of slow leakage by the Hermitian transverse shift s_ij=i iota_(d_ij)L_ij/|d_ij|^2, with Z=Y+s. Sparse path counting controls its full Gram norm and both the off-diagonal and diagonal physical derivatives. The ordinary diagonal derivative can be longitudinal. Weighting its output by the square root of the actual frequency gives a bound independent of the upper diagonal spread, so the exact derivative connection can be charged to inverse-frequency fast kinetic energy rather than to an uncontrolled largest frequency.

The triangular coordinate change has determinant one and transports the actual cap and mass without alteration. Its complete supercharge comparison retains the extra chain-rule fermion Xi, the slow-dependent fast curl, perpendicular leakage, slow-output quadratic curvature, and paired half-Yukawa. The resulting massive form comparison extends at each fixed positive mass on an actual admissible physical Dirichlet domain. It does not construct such an invariant domain or a physical moving chart. A separate oscillator occupation inequality explains a possible O(N^2/sqrt(r)) zero-point allowance, but occupation domination for the surviving interacting reference remains unproved.

The root read the entire twenty-five-equation result and [independent review](sparse-root-graph-shift-review.md), checked the shift, sparse constants, chain-rule sign, complete-square penalty and physical closure scope, and confirmed that promotion preserves all thirty source displays and all seventeen review displays exactly. The reviewed capped examples disprove only specified term-dropping or unchanged-oscillator identifications; they do not assert a heat-comparison impossibility. New derivative and matrix checks are preserved in messages. Only this new batch and touched links are validated. No thermal-limit claim changes.

The separate [Yukawa instrument task](../msg/pinned-yukawa-instrument-task18.md) now tests spectral Gaussian conditioning of the actual Yukawa operator. Its key unresolved cost is the noncommuting kinetic connection, which the scalar Gram IMS identity does not cover.

### Physical Yukawa conditioning

[Physical Yukawa instrument](pinned-yukawa-instrument.md) directly conditions the complete gauge-invariant Yukawa operator at raw width N. The exact channel is Gaussian conjugation by exp(itF), and its matrix Kraus derivative has a nonzero anti-Hermitian connection. The current is a difference of two eight-Majorana color charges. Their four-adjoint exterior representations give sum J^2+9C_F<=240N(N^2-1). Quadratic Clifford conjugation preserves a one-particle frequency bound; an exact half-integer Fourier derivative formula controls the entire current column without a Fock-dimension loss.

The resulting actual Gibbs work is nonnegative and at most 30d/N^2+sqrt(540d<T><R^2>/N^4)=O(sqrt(N)). The positive derivative-square part is O(1); the connection is retained and supplies the remaining allowance. A finite-width remainder estimate also proves that this work differs from the initial Gibbs double-commutator curvature divided by 8N^2 by O(1), using only the established fourth radius moment. Its proposed O(N^2) curvature upper bound is still missing and is not needed for the present summability result.

All branches retain physical singlet support, parity, every fermion, and every pointer bin. Their finite form and entropy bounds justify the complete recorded divergence to the genuine positive Yukawa-pin Gibbs family. The recorded input cost is O(sqrt(N)). Translated pins and two strengths give a finite source interval of width O(1/N), with an O(sqrt(N)) forward or reverse reference divergence. At the exact adjacent-rank deletion coefficient 3(N-2)/(N^2-1), both separately normalized allowances are O(N^-3/2) and summable. No relative-entropy triangle inequality or label reweighting is used.

The root read all eighteen canonical equations, the complete [independent review](pinned-yukawa-instrument-review.md), all nineteen current equations, the kinetic calculation and finite-width check, and the full Casimir and physical nonzero-connection checks. The current normalization, sharp column-frequency argument, constants 270 and 540, finite thermal domains, positive lattice sum, label accounting, and both source orientations pass. Only the new batch and its touched links are structurally checked. The root's preliminary suggestions remain in messages with their exploratory qualifications. The [joint instrument and direct rank interface](../msg/pinned-yukawa-rank-interface18.md) is now being developed separately: global physical support alone does not preserve individual corner-charge laws or make the new channel a product across the cut. The first-order heat change, original quartic defect, and full thermal target remain open.

### Complete frozen graph heat bound

[Sparse root graph frozen heat](sparse-root-graph-frozen-heat.md) proves one complete occupation and Dirichlet trace comparison on the fixed slow-background diagonal-normal fast fiber. It keeps the actual sparse curl, full affine leakage, slow-output quadratic curvature, original half-Yukawa and chain-rule fermion. The actual centered coupled bosonic stiffness has a trace-norm zero-point lower bound; the actual compressed fast Dirac block has a weighted trace-norm vacuum estimate. Both compare to exactly eight times the sum of fast root frequencies, so their diagonal vacuum contributions cancel without assuming unchanged frequencies or an upper fast gap.

The restricted slow color Casimir and its O(N Delta) dimension control the full mixed Majorana coupling. Completing the actual fast annihilation square absorbs that coupling on all entangled Clifford states. The chain-rule correction has only slow–slow and slow–fast blocks; the gap denominator cancels the large diagonal derivative before their full-Fock estimates are taken. Operator monotonicity gives G<=gamma Omega for the actual coupled stiffness square root, so the same bosonic number operator absorbs the inverse-frequency kinetic penalty from the completed translation.

At fixed bounded graph and amplitude parameters, with tau=L/sqrt(r), the complete normalized scalar allowance is O(r^-1/2)+O(1/(N sqrt(r))). An optional upper slow-edge gap supplies a remaining slow fermion allowance O(r/N) and logarithmic multiplicity O(1/N). These statements use the specified ordered scales. The heat bound includes every Clifford generator and all fast occupations, but is still a frozen normal-fiber theorem; the actual full Gauss reduction, physical measure and moving normal connections are not supplied.

The root read all twenty-three assembled equations, the full [review](sparse-root-graph-frozen-heat-review.md), and all thirty-two fermionic ingredient equations. Independent checks confirm the paired mode counts, trace-norm inequalities, mixed square factor, chain-rule normalization and rank, noncommuting inverse-frequency ordering, Dirichlet closure and min–max step. Promotion preserves the mathematical displays. One inherited review control character was corrected identically in the derivation record and canonical review. A separate older bosonic message receives only a clarified noncentral-axial wording, with no formula or hypothesis change. This natural batch is validated only on its touched files and links. The new [physical slice task](../msg/live-graph-slice-task18.md) targets the remaining local geometry and a covariant base heat estimate that could use fiber traces without moving their diagonalizers.

### Joint conditioning and summable entropy correction

[Joint pinned rank comparison](joint-pinned-rank-comparison.md) combines the physical Yukawa instrument with scalar Gram conditioning at resolution 1/N. Their exact commuting-channel identity gives W=w_F+5<R^2>/(2N)=O(sqrt(N)); all actual labels, fermions, and physical support remain. The true positive joint pin has one finite recorded divergence budget. Both Gram and Yukawa finite source directions have controlled second-order divergence on bands of width O(1/N), with the complete binwise scalar and first-order pressure derivative retained.

The new branches need not preserve the old corner charge law. The actual deleted-boundary support instead restricts each highest weight to at most 9k exceptional entries of either sign outside [-8k,8k]. A weighted count of the middle multiplicities and padded exceptional lengths, with clipped degree controlled by actual boundary occupation, gives mean charge entropy at most (34k+1)log(N+1)+2q_*k. Color isotropy controls every new cut entropy; compatible even CAR subadditivity combines the large Cartan entropy with its existing negative term. The resulting signed entropy upper allowance is O_k(log(N)/N^2), summable at fixed deletion. This is not an absolute estimate on that signed correction.

Fresh branch energy and entropy estimates prove absolute summability of all new charged heat logarithms and actual conditional-boundary cross entropies. The arbitrary-state rank identity then links the branch average directly to the original full-rank pressure with the sole added original-state divergence. One true joint-pin modular budget retains actual label, charge, and boundary losses. The complete upper comparison keeps the charged heat, carrier, true boundary modular, interaction, and overlap combination explicit. Matched local corner output changes its modular term and energy defect by exactly cancelling amounts. The leading combination, first-order heat change, and canonical lower-rank joint-pin transport remain unproved.

The root read the entire thirty-equation proof, all thirty audit rows and sixteen equations of the [canonical review](joint-pinned-rank-comparison-review.md), the full joint and direct-interface proofs, both charge and color-entropy checks, and the complete deleted-corner shape source. All mathematical and domain checks pass. The independent whole-source and component reviews agree. Only this new batch, the touched status and journal, and their referenced link targets are structurally validated. No pressure, energy, mass-removal, or low-temperature conclusion changes.


### Quantitative graph slice and direct bundle heat criterion

[Sparse root graph physical slice](sparse-root-graph-slice.md) proves an injective finite-angle chart on the full slow row and fast Gram caps. Weighting the fast angle by the reference root frequency and differentiating the orbit displacement itself removes dependence on the largest fast gap. The convex parameter domain gives a quantitative inverse neighborhood, full metric bounds, and the exact product-fiber volume factor. Orthogonal projection onto the intrinsic slice tangent preserves fast kinetic coefficient one while reducing only the slow coefficient.

The complete Gauss action, orbital Clifford connection, chart cocycle, stabilizer conditions, and orbit returns are retained. A full-group Haar identity produces an exact isometry from a nonempty invariant Dirichlet singlet domain into a weighted slice space. Its maximal weighted comparison form gives an actual extended heat inequality. The weight is a finite-angle numerator divided by the full Haar average; it is not the zero-angle coordinate determinant.

For that ordinary determinant, the exact Schur matrix is I+R*O_(A+Y)Omega^-1−C_Y*C_Y. Independent adjoint Casimir contractions control its squared fast log-gradient and absolute contracted Hessian. Root-local frame and frequency traces followed by the graph incidence bound control its complete normal-horizontal log-gradient. These estimates have the required O(N^3/r^2) derivative scale, hence O(N^2/r^2) kinetic scalar scale. A six-case N=3,4,5 coordinate calculation checks the determinant sign and normalization to relative error below 1.3e-14; it is an auxiliary numerical check, not the proof.

The direct infinite-fiber heat theorem uses finite Trotter products, Schatten Holder, scalar kernel composition, and the strong closed-form product formula, including nondense zero-extended moving caps. The primary Arendt–Ulm theorem was checked directly. Its conditional physical envelope retains every fermion, the actual frozen interacting fiber, and the original regulator coefficient. The scalar Gaussian base integral cancels its N powers, and the leading gap density has a nonnegative half-density potential. No moving oscillator or fast Clifford diagonalizer is required for that trace argument.

The root read all twenty-five assembled equations, the complete [review](sparse-root-graph-slice-review.md), and the full coordinate, Gauss, bundle, metric, injectivity, and density-derivative proofs. The promoted source's 29 displays and the review's two displays match the reviewed records exactly; changed titles, provenance, and links were read. Independent whole-assembly and promotion checks pass. Only this batch and the touched status/journal are validated. The genuine Haar/localization density derivatives, transported coherent graph form, and Dirichlet image inclusion remain open, so no unconditional finite physical graph heat bound, global cover, or thermal-limit claim is made.

### Joint Yukawa canonical corner replacement

[Joint Yukawa corner transport](joint-yukawa-corner-transport.md) proves that the complete charged heat and relative-entropy combination admits a canonical lower-rank joint-pin replacement with a summable upper allowance. Both canonical strengths are divided by c_G=alpha/x^2, the Gram center is c_G C_j, and the normalized Yukawa center is c_G sqrt(x)c_r. Physical Haar averaging of the centered anticommutator gives an exact actual corner-pin mean alpha U_G+(1-alpha)B_G+a U_F+(1-a)B_F=O_k(1). Changing the heat and relative-entropy factors together cancels every charged multiplicity heat ratio, leaving this mean cost and a nonpositive singlet heat ratio. Their upper allowance after division by n^2-1 is O_k(N^-2).

The full physical separated reference remains distinct. Its noncommuting square identity is valid before singlet restriction, and the positive square of the corner deviation measures an actual intermediate nonsinglet norm. All positive Gram and Yukawa forms have the common physical domain Q(H) intersect Q(R^4), and actual branch trials establish the logarithmic and modular integrability needed for the recorded reference changes. The current full separation allowance is O_k(N), not summable after adjacent normalization.

The new variance calculation retains the deletion-sensitive one-particle rank and gives an exact scalar plus Clifford-grade-four decomposition. A finite sixth fundamental-projector contraction specifies the latter completely. Quadratic-Clifford dephasing changes the normalized added pin cost by O_k(1), justified using the original fourth-radius moment. The scalar contribution is already O_k(1); the missing Yukawa gain is an upper estimate on this explicit original-Gibbs four-fermion moment. The separate original-Gibbs scalar single-trace fourth moment remains necessary for the presently available full Gram separation bound. Neither premise is proved in this result.

The root read all four supporting mathematical messages, all sixteen equations of the promoted source, and the complete canonical review. Independent full reviews and the author's readback agree. Only the frozen new batch and touched status/journal are structurally validated; the source scalar, first-order heat derivative, mixed remainder, actual boundary modular expression, and leading rank combination remain. No pressure, energy, mass-removal, or low-temperature claim changes. A separate rank-one covariance assignment investigates whether averaging before the Clifford norm improves the adjacent Yukawa allowance; it is not a premise of this batch.

### Actual axial heat and physical graph closure

[Physical axial heat and graph closure](sparse-root-graph-physical-closure.md) proves a finite heat inequality for an actual invariant Dirichlet singlet family with an empty slow graph. Exact axial diagonalization gives a genuine torus associated bundle and retains all stabilizers. A concrete localizer evaluates both the full Haar denominator and finite-angle numerator; their ratio is the ordinary squared Vandermonde. Its harmonic half-density has exactly zero scalar cost. The physical gradient projection preserves every fast kinetic coefficient, and a coercive estimate passes the actual compact core into the zero-extended base-plus-fiber Dirichlet form before min–max is applied.

The complete fast Yukawa perturbation costs at most 16 sqrt(2)(N^2-1)L/sqrt(r), while the diagonal transverse vacuum mismatch costs at most 4N^2b^2/r. The full fast occupation factor, all Cartan fermions, and the exact base oscillator heat trace remain. No moving eigenvector is differentiated. The bound is uniform in the axial cutoff and extends to the increasing invariant exhaustion. Reserving half the original mass gives an additional exp[-beta m^2 r^2 N^2(N^2-1)/48] factor and oscillator frequency m/sqrt(2). The two valid bounds are combined by their minimum. This order-N^4 regulator cost identifies the family as a far-out local closure example, not a planar thermal cover.

The companion moving-normal construction proves all orbit returns lie in the actual torus, and therefore turns the ordinary Schur determinant into the genuine Haar-normalized density on a smaller Hilbert–Schmidt tube. Its physical density allowance is 20N^2/R^2, with fast coefficient one and a positive reduced base coefficient. A separate normalized-Haar IMS argument gives the actual zero-extended domain inclusion on general threshold-localized charts with finite, but not yet rank-controlled, constants. The ordered Gauss solve retains both slow and normal orbital momenta and the inverse V^{-*}; its complete-Fock Casimir is exactly 24N(N^2-1). The resulting physical coherent graph form is closed, while its identification with the accepted frozen interacting reference remains open.

The root read the complete axial, domain, Gauss, normal-density, and independent Haar derivations, the canonical source's added scope and regulator formulas, and the complete canonical review. The independently checked promotion preserves the 31 axial display blocks, with 27 numbered equations. The explicit distinction between the actual axial theorem, the moving-normal density theorem, and the generic graph interface is retained. Only this frozen batch and touched status/journal are structurally validated; no global cover or full thermal-limit claim is made.

### Uniform Yukawa corner variance

[Uniform Yukawa corner variance](uniform-yukawa-corner-variance.md) removes the missing four-fermion upper-bound premise from the actual Yukawa separation cost. The adjacent pure-projector covariance splits into orthogonal positive adjoint and degree-two components. Summing each complete fermion response before taking its bound retains the useful covariance coefficient. Weighted full-matrix CAR current estimates and compression from an empty trace mode control the adjoint response on the entire adjoint Fock space. The harmonic response uses the complete current Casimir and a positive coefficient-matrix bound. Together they give the ambient adjacent estimate V<=213888 R^2 I.

A Haar nested-flag matrix martingale extends the result to every N>n>=2. Both ordered cross-increment expectations vanish without assuming commuting corner operators. Its coefficient sum telescopes to at most (16/9)Na(1-a), where a=n(n^2-1)/[N(N^2-1)]. The actual joint ensemble preserves the radius mean, so its added Yukawa pin cost is at most 16(213888)kappa_F<R^2>/(9N), uniformly in both ranks. At fixed positive mass it is O(1); division by n^2-1 gives O(n^-2). No equality between the original and conditioned variances is used.

The root independently read all thirty-four proof equations, the complete covariance and weighted-current derivations, the flag extension, and the full fourteen-equation [canonical review](uniform-yukawa-corner-variance-review.md). The independent reviews and canonical readbacks agree. Only this new frozen batch, the root flag contribution, and touched status/journal are validated. The separate fixed-strength Gram separation still has an O_k(N) upper cost; the actual separated-reference marginal, retained first-order heat change, and leading rank comparison remain open. No full-sequence pressure, energy, mass-removal, or low-temperature conclusion changes.

### Weak Gram joint transport

[Weak Gram joint transport](weak-gram-joint-transport.md) chooses the auxiliary reference strength kappa_G(N)=kappa_0/sqrt(N), leaving the entire actual instrument and ensemble unchanged. The old fourth-radius moment then bounds the full Gram separation cost by O(sqrt(N)); the complete positive-pin lattice contributes only O(log(N)) to its recorded divergence. Together with the uniform Yukawa variance theorem, the entire actual separated-reference record is O(sqrt(N)), without an additional single-trace moment premise.

The direct centered-source estimate integrates a first derivative within the reference family actually selected. If P bounds its translated original-pin mean and A is the strength-weighted squared source step, then D<=2 beta N sqrt(P A)+beta N^2 A/4. The exact positive center-drift term retains the source scalar. This improves the finite separated Gram step from the coarse Hessian allowance O(N) to O(sqrt(N)); it asserts no improved local susceptibility. Both orientations pass. The separate actual-input identity retains the original Q and F linear heat contribution and bounds its remaining difference of two conditional divergences by the larger endpoint record budget.

At fixed deletion, the complete separation record, finite source divergence in either family, and canonical corner source-band replacement all normalize to O(N^-3/2). Zero-source canonical replacement is O(N^-2). Optional matching to the rank-indexed Gram strength keeps the inherited centers, the exact strength ratio, and the full heat-logarithm change; its favorable eventual sign gives a smaller one-sided allowance. No labels are replaced by a lower-rank instrument law, and no record is spent twice.

The root read all twenty-two assembly equations, every equation of the thirty-two-equation source derivation, twenty-seven-equation separation check and sixteen-equation canonical accounting, and the full nine-equation [canonical review](weak-gram-joint-transport-review.md) with its twenty-two audit rows. Independent full-file reviews and author readbacks agree. Canonical promotion preserves all twenty-two mathematical display blocks; only title, provenance, links, and the review pointer change. Validation is limited to the new frozen batch, the root task and source contribution, and touched status/journal. The true boundary modular, charged heat and carrier, interaction, overlap, and first-order pressure terms remain in the leading comparison. No full thermal-limit or low-temperature conclusion changes.

### Complete block axial heat

[Complete block axial heat](complete-block-axial-heat.md) proves an actual physical singlet Dirichlet heat bound on ordered spectral block domains, including internal collisions and the unbounded axial exhaustion. The associated bundle and full Haar normalization yield the exact partial Vandermonde square. Its harmonic half-density costs zero, and projection onto the linear axial slice preserves every slow and fast kinetic coefficient. The actual compact core enters the zero-extended comparison form before the trace enlargement. The retained slow Hamiltonian is the complete interacting BFSS Hamiltonian with coefficient one.

The exact quartic expansion loses at most N^2 L^2 tau^2. The complete cross-fermion operator has gap r without an L/r restriction; its trace-absolute square bound gives a vacuum allowance at most 4N^2 L^2/r. The remaining full Yukawa operator costs at most 16 sqrt(2)(N^2-1)tau. A closed-form Golden–Thompson argument and the positive diagonal of the full matrix slow heat kernel retain all fast occupations and avoid a pathwise fermion positivity assumption. With tau=ell/sqrt(r), the normalized scalar allowance tends to zero uniformly in rank.

The child factors are ordinary heat traces over all internal representations, at native parameters beta(n_a/N)^(1/3) and m(N/n_a)^(1/3). Relative-center bosons and fermions are counted once. The external-representation statement distinguishes multiplicity and isotypic traces. Explicit nonempty families with fixed block number have squared radius O(Nr^2), so no singleton N^4 regulator cost is forced. Global coverage, the transverse complement, and charged-child control remain open.

The root read every equation of the twenty-six-equation assembly, twenty-seven-equation geometry, twenty-four-equation interaction, twenty-equation cross-fermion proof, nineteen-equation domain check and seventeen-equation heat proof, together with the full canonical review. The primary form-sum Golden–Thompson statement was checked directly. Independent complete-source reviews agree, and promotion preserves all twenty-six displays exactly. Provenance explicitly credits earlier geometry, gap and heat mechanisms. Only this frozen sixteen-file dependency set and the touched status/journal are validated. No full-sequence, mass-removal or low-temperature conclusion changes.

### Quartic potential instrument

[Quartic potential instrument](quartic-potential-instrument.md) adds a complete physical measurement of the positive commutator potential at raw width N^(5/4). The bounded radial multiplier and its differences prove exact form convergence for R times each physical eigenvector. The retained-quartic lower bound and the spectral heat tail then give the mixed moment of order N^3 and the squared-force moment of order N^4. The new scalar measurement costs O(sqrt(N)). Applying the established Yukawa channel first and the two scalar channels subsequently proves exact additive work and preserves the required multiplication moments.

The actual triple law retains every label. Its potential label has a first absolute moment of order N^(3/4), so a geometric reference gives only (3/4)log(N)+O(1) extra entropy. The positive potential-square pin has its natural degree-eight form domain. Actual centered-square errors give each occupied branch its own finite raw V^2 moment, but no averaged raw V^2 or second raw-label moment is assumed. Positive physical lattice heat bounds and same-family strength variation control the complete reference record and own pin moment by O(sqrt(N)).

The finite potential-source step of size O(1/N) has a direct first-derivative divergence bound of the same order in either orientation. The source scalar, positive center drift, and exact actual first-order pressure contribution remain. Fixed-label second insertion moments justify heat continuity and are never averaged; a separate first-moment envelope handles the countable derivative. The normalized auxiliary costs are summable at fixed deletion. A checked example shows why global gauge invariance of the new scalar potential channel does not preserve corner-only charge projectors, so the fresh rank interface remains outside this theorem.

The root read all twenty-six derivation equations, the independent twenty-equation force proof, the full mathematical review, and every changed canonical paragraph. The complete canonical [review](quartic-potential-instrument-review.md) and separate promotion audit pass. Exact comparison preserves all twenty-seven source displays, fourteen review displays, and all inline mathematics. Only the frozen eight-file set and touched status/journal are validated. No full thermal-limit or low-temperature claim changes.

### Label-dependent Gram source

[Label-dependent Gram source](label-dependent-gram-source.md) uses the observed unbounded Gram center as a source coefficient while preserving the original actual instrument and every label. Completing the square deforms the entire Gram lattice by one common invertible linear map and retains both source scalars. Its heat sum has only a logarithmic allowance on the explicit bounded-source rank tail. Separate center second moments and chosen-family pin means suffice for the countable first derivative and a direct finite source divergence of order sqrt(N), in both the original and fully separated physical families.

The exact quartic source differs by the quadratic pointer error. A relative-pin form sandwich, positive-strength comparison, and the actual law give an absolute weighted heat-log correction of order one. The exact family's own moment is proved separately by a positive forward-strength subtraction. Keeping the tangent positive-pin label law then transfers the complete record to the exact Gibbs blocks. No unrestricted exact-source heat sum is normalized. Same-source divergences have order one; exact finite source divergences have order sqrt(N), each derived directly without a relative-entropy triangle.

Only a first derivative is averaged. The affine insertion has a fixed-label operator estimate, while the exact quartic insertion uses an analytic form family and heat-tail bounds for finite spectral clusters. Their label-dependent constants are never averaged; separate first-moment dominators use only established center second moments. The actual-input identity retains the exact bracket quartic first-order contribution, with an endpoint remainder bounded by the larger complete record budget. Fixed-deletion normalization makes the auxiliary allowances summable, but does not sign or remove that first-order term or the remaining rank expression.

The root read all thirty-three assembly equations, the independent affine calculation and its extra operator estimate, the thirty-equation exact-tilt calculation, every complete review, the expanded analytic-form paragraph, and all canonical changes. Author and independent canonical readbacks pass. All thirty-three source displays and all inline mathematics are preserved exactly, as are the review's mathematical arguments. Only the frozen ten-file set and touched status/journal are validated. The physical commutator, signed Yukawa, boundary modular, charged heat/carrier and overlap terms remain; no thermal-limit or low-temperature conclusion changes.

### Complete defect rank comparison

[Complete defect rank comparison](complete-defect-rank-comparison.md) combines the new triple instrument with the exact label-dependent Gram quartic source. The entire original defect now has a selected physical reference record and direct finite-source divergence of order sqrt(N), in both directions. Mixed weighted Cauchy–Schwarz uses only separate first moments and center second moments. Every source scalar is kept. The exact source differs from its tangent by an order-one weighted heat correction, and its own pin moment is proved directly. The positive tangent label law remains selected even for negative exact sources.

The exact actual-input identity retains the original full defect expectation, with a remainder given by the difference of two nonnegative conditional divergences. The larger endpoint budget controls that remainder. The potential pin remains global in either selected full reference; only the established Gram and Yukawa excess is separated. Countable source differentiation uses no averaged raw potential-label square or second derivative. Positive shifted exact Hamiltonians and endpoint square comparisons establish averaged reference energy, entropy and cross-energy finiteness before any countable Gibbs subtraction.

The new branches receive their own oscillator, color-cut and representation argument. Statewise deleted-boundary support gives logarithmic charge entropy under the new law. Signed Cartan subadditivity retains a summable upper allowance. New charged-sector trials and actual-boundary support prove finite heat logarithms and cross entropies, including charge coherence. Data processing spends one selected record for the combined modular remainder. The canonical corner still carries only Gram and Yukawa pins; its charged heat and relative-entropy changes cancel together, leaving its actual mean pin and a nonpositive singlet heat correction.

The complete retained upper inequality has summable auxiliary allowances of order N^(-3/2)+log(N)/N^2 at fixed deletion. It explicitly retains the canonical charged heat and carrier contribution, true corner and complete boundary modular expectations, full interaction defect or exact source-pressure increment, overlap conditional mutual information, and signed entropy terms. No combined leading upper bound is inferred from the small reference budgets.

The root read every equation and all prose of the twenty-four-equation assembly, twenty-seven-equation source calculation, twenty-eight-equation fresh ensemble interface, twenty-two-equation canonical interface, twenty-five-equation affine check, and twenty-two-equation exact check. The complete [canonical review](complete-defect-rank-comparison-review.md), with twenty-four audit rows and twelve independent formulas, also passes the root's full read. Author and independent whole-file reads agree. Canonical promotion preserves all twenty-four displays and all inline mathematics; title, provenance, links and final review-status changes were read. Only this frozen nine-file set and touched status/journal are validated. Full-sequence, mass-removal and low-temperature conclusions remain open.

### Quartic corner variance

[Quartic corner variance](quartic-corner-variance.md) expands the complete raw corner potential into its full value, the linear deleted-projector response, and a controlled remainder. The response is the Hermitian matrix K=one half of the sum of the force anticommutators, with trace 4V. Haar matrix-entry moments control the remainder in L2 by C k^2 R^4/N without an operator-norm or spike exclusion premise. The exact rank-projector covariance then gives a two-sided comparison between the corner variance and the traceless response square. The complete mean retains the Gram contribution from the exact corner flow.

Safe radial multipliers prove all fixed original-Gibbs mixed moments, with R^(2p)V^q of order N^(p+2q). The argument first establishes each multiplier's physical form domain, then uses the retained quartic or mass floor, and only afterwards averages the eigenstate inequalities. In particular V^2 and R^8 have order N^4. The actual potential label and selected source references acquire additional second moments, without changing the weaker premises used by the earlier instrument. These results give an original-Gibbs corner variance of order at most N^3. The desired order N^2 is equivalent to a traceless response-square bound of order N^4; the proved mixed hierarchy supplies only order N^5 for that response.

The explicit three-coordinate spike has response-square leading term 2N^5 and adjacent Haar variance asymptotic to 2N^3. Taking the square root of its Gaussian-smoothed orbit density gives a genuine complete physical singlet with H^2, V^2 and R^8 of order N^4. Conditional Gaussian averaging and Haar centering show that its variance remains of order N^3. This excludes a universal inference from those scalar moment scales. It is a nongibbs family and does not refute the required actual thermal correlation.

The root read all twenty-eight derivation equations, the independent twenty-four-equation projector calculation and complete review, the twenty-five-equation moment proof and full review, and the twenty-equation spike proof with its twelve-formula independent review. Every changed canonical paragraph was read. The canonical source and review preserve all mathematical blocks and inline expressions. Author and independent canonical reads provide the additional promotion check. Validation is limited to this frozen batch and touched status/journal. Potential-pin transport, the complete leading rank comparison, and all prescribed thermal limits remain open.

### Complete block charge heat

[Complete block charge heat](complete-block-charge-heat.md) preserves exact residual projection in the complete-block axial theorem. Splitting off a fixed fraction of axial fermion occupation gives a full-Fock lower bound with the optimal background-dependent scalar remainder and its explicit transverse quadratic envelope. The balanced sea is invariant under the complete residual group, including block centers. The resulting physical form inclusion precedes min–max and projected Golden–Thompson, retaining coefficient one on the complete interacting slow operator.

The exact fast partial trace is a bounded positive operator on the slow space. Its finite polynomial in the fermion occupation weight has positive operator coefficients. Isotypic decomposition retains the correct representation dimension and the multiplicity-space sandwich, without claiming that its weight commutes with the slow Hamiltonian. Center fermions extract once even on the coupled base; center bosons factor only after the ordinary weight bound and justified whole-space enlargement. This reuses the established projected matrix-heat mechanism and makes the additional covariant-fiber charge criterion precise.

An actual rank-three, two-block Gaussian family has a positive projected adjoint weight independent of the growing gap. Invariant positive-volume shell tests and trace-norm convergence of the true Dirichlet fast heat operator transfer the obstruction to fixed caps and to caps shrinking slower than the oscillator width. The scalar allowance can simultaneously vanish. No persistence claim is made for a fixed multiple of the oscillator-width cap. A separate capped joint physical-core construction keeps the actual fast energy bounded at fixed gap while its slow representation escapes to arbitrarily large charge as axial anisotropy grows. These are distinct limiting arguments, and neither estimates the complete slow Gibbs weight.

The full equivariant boson squeeze has an amplitude-independent row/column derivative bound. The physical adjoint coefficient-map estimate improves its full-state connection cost to quadratic boson occupation and a scalar term of order N^2/r^2 in the kinetic form. It still changes the Dirichlet cap into a moving cap. An invariant compact phase test makes the mixed derivative arbitrarily negative relative to the flat coefficient-one slow form, even with the exact positive orbital complement retained. Essential skew-adjointness refers only to the full Euclidean generator; only skew-symmetry is needed on the bounded-cap compact core. The exact heat interface and Mehler determinant bound retain the remaining slow matrix-kernel difficulty.

The root read every equation and all prose of the sixteen-equation assembly, thirty-equation fermion proof and complete review, twenty-six-equation projected heat proof, twenty-four-equation capped-vacuum proof, twenty-eight-equation joint boson proof and complete review, and both twenty-two- and twenty-one-equation squeeze derivations. The final domain and cutoff wording was read separately. The full canonical review and all changed canonical paragraphs pass; author and independent canonical reads agree and every main mathematical display is preserved. Only the frozen dependency batch and touched status/journal are validated. Useful actual slow Gibbs charge estimates, charged-child replacement, global coverage, and all prescribed thermal limits remain open.

### Quartic response force

[Quartic response force](quartic-response-force.md) derives the actual physical Gibbs Ward identities for the potential gradient and its radius-squared multiple. Compact equivariant flows, eigenstate weighted kinetic bounds, and explicit cutoff derivatives justify the identities on the full singlet space. Both keep the complete matrix Yukawa derivative and quantum divergence correction. Their signed kinetic stresses are thermally positive after the exact identity, without a pointwise Hessian positivity claim.

The exact Gauss contraction splits the mixed position–momentum array into its spatial trace, antisymmetric part, and symmetric traceless part. Only the trace is bounded by the complete fermion Casimir. The remaining signed combination is the precise unproved stress target of order N^3. Full CAR absorption has the required rank remainder. The weighted cross term is controlled by the same antisymmetric array and the actual potential-weighted kinetic energy, whose estimate follows from a physical square-root multiplier identity.

The established original-state radial tail gives a separate endpoint gain: an unweighted force-square bound of order N^3 implies the weighted bound of order N^4, with an explicit exponentially small exterior remainder. The radius-weighted response then yields the desired corner variance of order N^2. This is a sufficient route, not an equivalence between response and force. The invariant scalar double commutators and thermal information inequalities retain the missing upper-bound problem.

The root read all twenty main equations, all twenty Ward equations, all twenty-four color/current equations, all fourteen thermal equations, and the complete twelve-display review with its twenty-row audit. Final scope and review-status changes were read. The independent source and review checks pass. Canonical promotion retains the checked mathematics, and validation is restricted to this frozen package and touched status/journal. The improved actual Gibbs stress estimate, pin transport, and prescribed thermal limits remain open.

### Quartic spectral response

[Quartic spectral response](quartic-spectral-response.md) proves the sharp deterministic chain Tr(K0^2)<=Tr(K^2)<=288N B5<=9216N^2 A8. The positive fifth-power response is estimated pair by pair without squaring a Loewner inequality. The thirty-six-pair sum and Schatten estimate retain their exact constants; a fixed sixteen-dimensional Clifford block establishes their uniform sharpness, including after centering in large rank.

The fifth and seventh traceless power fields have actual full-singlet Gibbs Ward identities. Globally regularized complete flows preserve the physical form domain; monotone kinetic convergence is bounded before cutoff removal. Exact traceless divergence corrections and full-CAR eigenvalue sums provide explicit positive quantum terms and a Yukawa absorption allowance of order N^2. A fifth-power response or raw kinetic stress bound of order N^3 would imply the desired response scale. The eighth single-trace moment of order N^2 gives another sufficient route; its seventh-excess criterion is an equivalence, while the fifth excess alone is insufficient.

Existing mixed moments still give a fifth response of order N^4 and a matrix response square of order N^5. An invariant radial phase preserves the physical spike family's H^2 and V^2 bounds of order N^4 and all fixed radial moment scales while increasing the nonlinear kinetic stress. This rules out a state-universal closure based on those exponents, without asserting a Gibbs counterexample or a bound on all Hamiltonian powers. The separate sufficient spectral-tail input remains unproved.

The root read all thirty-two main equations, the twenty-six-equation matrix proof, twenty-six-equation Ward proof, twenty-eight-equation obstruction, and the complete independent review. The final precise moment wording and every canonical provenance/link change were read. All main and review mathematical blocks are exactly preserved in promotion; independent full-source and domain reviews pass. Validation is limited to this frozen package and touched status/journal. The additional thermal stress or moment gain and every prescribed thermal limit remain open.

### Complete block fixed cap heat

[Complete block fixed cap heat](complete-block-fixed-cap-heat.md) rules out every nonnegative uniform representation envelope with summable angular trace for the projected fast heat weight on the unbounded axial base. The obstruction already occurs in its actual zero-fermion coefficient at rank three with partition two plus one, at every fixed positive gap, inverse temperature and fast cap. All other fast occupation sectors remain positive contributions to the complete weight.

The normalized capped Gaussian has uniformly bounded shifted fast energy as the axial frequency ratio grows. A fixed spectral filter retains a definite escaping high-spin probability and supplies a genuine heat-operator lower bound. Norm-resolvent continuity and Borel functional calculus establish the measurable covariant family without assuming slow differentiability. Positive-volume slow shell tests compress its projected rank-one weight to a sphere Gram operator of trace one. The exact spin multiplicity is one factor of 2j+1; the resulting high-spin trace contradicts any summable angular envelope.

This fixed-gap argument includes every fixed oscillator-width cap tau=ell/sqrt(r). It is distinct from the earlier growing-gap vacuum-persistence argument. The slow shell's regulator, kinetic and interaction costs are not bounded uniformly, so no actual slow Gibbs estimate or physical heat theorem is contradicted. Mere decay of a proposed angular sequence is not enough for the proof; its weighted sum must be finite.

The root read all twenty-four main equations, the separate twenty-four-equation bosonic derivation, the full twenty-four-row review, and all final canonical changes. The independent analytic and operator checks agree. Canonical promotion preserves every mathematical block and all proof prose modulo provenance and links. Validation is limited to the frozen seven-file package and touched status/journal. The original full-sequence limits and low-temperature coefficient remain unresolved.

### Requested pause and handoff

Owner requested finishing the current batch, saving and committing the completed result, confirming that every subagent had stopped, and then pausing the goal. The final two research commits are `1e803d2` for the physical gradient and spectral response reductions and `444cc65` for the fixed-cap projected charge obstruction. Their staged validation passed, and the worktree was clean after the second commit. No next research batch was opened.

The root's final whole-thread inventory confirmed all 31 listed subagents completed, including the three branch coordinators and every listed descendant. The [continuation handoff](continuation18-handoff.md) records the current principal result, exact final manifests, verification scope, remaining actual-Gibbs estimates, and unchanged completion audit. The requested administrative action is a pause; the original research goal is not achieved.

## 2026-10-07 continuation

Owner resumed the unchanged entry objective. The root read the complete entry and previous handoff, verified the clean worktree at `9ee226b`, and resumed independent work on actual slow Gibbs charge, physical rank comparison, balanced potential-pin transport, and physical thermal force information. The preceding pause remains a historical administrative record; the full research goal is active and unresolved.

### Complete block slow charge

[Complete block slow charge](complete-block-slow-charge.md) proves an exponential residual-degree envelope for the actual projected fast heat operator with an explicit quadratic axial-radius weight. The positive matched-type compression retains the slow orbital and fermion multiplicities. The quadratic fast potential has degree bandwidth two; a finite kinetic Galerkin argument, exact weighted Trotter product, and positive trace limit give the estimate on the original cap without a frozen-fiber commutation assumption.

The same actual interacting slow operator, with coefficient one and its original positive mass, has a finite inserted exponential charge moment at a stated rank-independent positive degree exponent. Its auxiliary scalar heat majorant retains all slow Fock states. The exact axial zero-point coefficient has squared norm `(64/3)(N^3-sum_a n_a^3)`, improving its absorption cost to the interface dimension. The normalized estimates keep the actual slow partition function; a second estimate uses that same Gibbs state's radius-tail probability directly. Neither the absolute planar prefactor nor the moment theorem establishes normalized typical-charge control or uniform mass removal.

The root read every main display, all 33 support equations including their angular-domain induction, the complete independent review, and all final normalization and precision additions. The canonical theorem preserves all 45 numbered displays and its full scope; the canonical review records source fingerprints and promotion coverage. Verification is restricted to this frozen five-file theorem package and the touched status and journal. Global coverage, accumulated localization cost, the prescribed full-sequence limits, and the exact low-temperature coefficient remain open.

### Physical rank continuity and spectral compression

[Singlet rank continuity](singlet-rank-continuity.md) specializes the complete growing-rank recovery to a physical singlet source with trivial screening carrier. The normal exterior vacuum is exactly residual invariant, while the original corner fermions, their orbit derivatives, cutoff derivatives, and both geometric half-densities remain. The source estimates require only `1 <= 9q <= n`; their former carrier-degree factor is absent. Radial Gibbs localization and actual separate moment bounds make the resulting numerical energy cost independent of the radial cutoff. Removing that cutoff in scalar variational inequalities proves the actual forward pressure-drop bound `C(q/n)^(1/7) + log(256n/q)/(n+q)^2`.

The [spectral compression](spectral-rank-compression.md) provides an isometry of each entire interacting low-energy singlet subspace into a fixed normalized occupation window, with a uniform energy shift and exact entropy preservation. Its generalized Gram matrix identity gives an average-energy certificate for a physical synthesis map. The proved forward modulus reduces a sufficient cofinal amplification to integer-multiple targets. A separate two-multiplier scalar criterion requires geometrically summable errors; neither physical amplification is constructed here.

The [extensive cutoff norm](extensive-cutoff-norm.md) has a physical singlet witness of order N^3, for every fixed positive extensive occupation coefficient. A gauge-projected real coherent orbit has only subplanar projection loss; positive Gaussian quartic averaging and exponentially small weighted occupation tails retain its large quartic energy after the exact cutoff. The invariant complete fermion vacuum has zero Yukawa expectation. This excludes a direct bounded Hamiltonian-density mean-field application on the whole cutoff, without assigning significant Gibbs weight to the witness. The primary Raggio–Werner and Hiai–Mosonyi–Ohno–Petz hypotheses were checked against their actual tensor and spin-chain setups; neither supplies the missing BFSS rank map.

The root read all three full derivations, their complete reviews, the localization support, and the final cutoff-independent Gibbs refinement, then checked every canonical delta. The review manifests freeze the 20-equation spectral source, the 20-equation continuity source with ten expanded equations, and the 17-equation norm source. No established geometric theorem was re-proved. Structural verification is restricted to the frozen thirteen-file package and touched status/journal.

The next priority is a nonlocal physical recovery comparison. Local rank continuity now supplies its nearby-rank step, while further local exponent refinements alone do not close the full sequence. The next test allows a gauge-projected, correlated image and examines retained dimension jointly with polar-normalized energy; it does not impose the already excluded exact source marginals. A separate investigation reopens the scalar-regulator and low-temperature bridge, because even a pressure limit would not establish the requested energy limits or coefficient.

### Balanced potential pin

[Balanced potential pin](balanced-potential-pin.md) completes the canonical potential-pin transport using the already proved Haar variance of order N^3. A fixed split weight and an actual-label offset remove the inverse small-complement-weight penalty. Conditional Gaussian pointer bounds permit dependent rounding and give the required Gram-polynomial error and center moments under the full triple law. The positive excess has actual mean of order square root N, without changing that law or its physical branches.

The square is formed before physical restriction; its Haar average retains the variance. The enlarged corner-square form domain is closed and includes every actual trial by the original eighth-radius moment. The source-independent excess preserves the full affine completion, exact Gram remainder, and countable first derivative, while every selected balanced Gibbs family proves its own pin budget. Charged and singlet canonical heat logarithms are integrable under the actual law. The complete heat/modular cancellation holds with Gram, Yukawa, and potential pins, retaining all mixed interactions and the true boundary expression.

The root read all 32 main equations, the complete 32-row independent audit and its 12 verification equations, final precision changes, and both canonical deltas. The source hashes and coverage are frozen in the canonical records. Scoped validation covers the two canonical files, three source/task files, continuation coordination, and touched status/journal. The complete canonical correction is order N^(-3/2), including at zero source; the older Gram–Yukawa-only zero-source gain is not reused.

This result changes the allocation of effort: improved force or corner-variance exponents are no longer prerequisites for this pin step. The thermal supercharge result is being saved as an independently useful endpoint, and further transfer-moment variants are deferred. The leading coupled rank expression still requires a new estimate, so current effort is directed to nonlocal physical recovery and the independent regulator/coefficient bridge rather than further auxiliary pin refinements.

### Physical supercharge transfer

[Physical supercharge transfer](physical-supercharge-transfer.md) proves an actual Gibbs lower bound for the cubic force-current cross term. All 81 crossed Yukawa multipliers are gauge invariant. Their ordinary thermal double-commutator sign retains the kinetic first-order coefficient term, and the complete Gauss constraint turns its bosonic–fermionic charge contraction into a favorable negative fermion Casimir. The exact one-species Casimir, complete current-square bound, and three-gamma Schatten estimate give the order-N^3 remainder after force-current absorption. A radial cutoff proves the thermal passage without cyclic manipulation of an unbounded trace.

The original mass-breaking supercharge relation gives a positive even physical transfer measure with controlled moments through order four. Its sixth moment equals a positive square containing the force, an antisymmetric momentum current, and the newly bounded cross term. Thus one order-N^2 sixth-transfer bound would imply the stronger force target; that estimate remains unproved. Matsubara frequencies and the special gradient anticommutator do not supply it.

The separate [transfer diagnostic](../msg/gibbs-transfer-diagnostic19.md) retains an actual ordinary Gibbs trace, odd KMS, the exact mass-source commutators, and the supercharge-square identities in a one-dimensional supersymmetric quartic oscillator. Coupling scaling bounds its first three even transfer moments by order n^2 while its positive sixth quantity grows at least as n^6. The proof uses convergence to a finite ground cluster and a bounded finite-rank form below the unbounded current square. This excludes that abstract inference; it does not satisfy the fixed BFSS coupling, color structure, or sixteen-supercharge hypothesis and is not a counterexample to the research problem.

The root read all 104 display blocks and complete prose in the three-source theorem package, its complete independent freeze review, every canonical delta, and all 12 diagnostic equations. The diagnostic received the root's separate full mathematical check; it is explicitly outside the frozen three-source review. Validation is restricted to these seven new files and touched status/journal. The proved thermal cross bound is retained as a completed result. Further sixth-moment work is deferred because balanced potential transport no longer depends on it; nonlocal rank recovery and the independent regulator bridge have higher immediate relevance to the remaining full objective.

### Scalar–BMN pressure bridge

[Scalar–BMN pressure bridge](scalar-bmn-pressure-bridge.md) compares the complete ordinary singlet traces at the same inverse temperature. Spatial rotation averaging cancels the Myers and fermion mass terms and gives exactly the scalar mass with parameter mu/sqrt(18). The actual scalar Gibbs state therefore proves the pressure upper bound by variation, with no change of temperature, vacuum subtraction, or selected phase. The reverse supercharge triangle inequality bounds the pressure gap by the BMN energy and its scalar mass-energy first moment. Common-form approximation justifies both comparisons without requiring an absolute cubic moment.

The conditional ordered-limit theorem isolates the actual BMN radius hypothesis. Finite full-rank BMN pressure limits and their finite mass-removal limit automatically bound its thermal energy through convex secants. With vanishing scalar mass energy, both scalar nested pressure envelopes coincide, and energy envelopes coincide at differentiability points. This leaves the inner fixed-positive-mass scalar rank limit unproved. The weaker upper comparison alone transfers finite pressure removal if the corresponding full-BMN upper bound is separately established.

The primary-source test checked the finite-rank spectral theorem, large-mass perturbation theory, and the trivial-vacuum strong-coupling calculation. Each lacks a required part of the proposed full-trace, small-mass uniform bound. The irreducible fuzzy sphere independently disproves a global quadratic potential lower bound with an extensive additive allowance at fixed positive BMN mass. This obstructs that comparison, without disproving a quantum heat estimate or the BMN radius hypothesis.

The root read all nineteen proof equations and the complete focused independent review, checked the three primary-source scope statements, and read every canonical change. Both canonical files preserve all display and inline mathematics. Validation covers the frozen four-file proof/review package and touched status/journal. This batch supplies a usable regulator bridge but no new limit or exact coefficient. Its evidence does not justify reallocating the main effort to BMN: the same global thermal obstacle remains there. The concrete gauge-projected rank map continues as the principal next test, since it addresses the earliest missing limit directly.

### Nonlocal singlet projection

[Nonlocal singlet projection](nonlocal-singlet-projection.md) constructs the target-singlet projection of the complete tensor-color isometry and takes its global polar partial isometry. Its source initial projection commutes with oscillator number and exterior fermion number. At the actual regulator frequency, the kinetic-plus-mass sum is transported exactly with an auxiliary vacuum constant whose normalized cost is O(m/n^2), uniformly in the rank multiplier. Separate kinetic and mass preservation is not asserted.

A finite oscillator cutoff gives a definite physical trial for the actual product of source Gibbs states. Its free entropy is exactly the product source pressure minus a source relative entropy, the auxiliary energy, and the transported quartic-plus-Yukawa difference. Compression Jensen supplies only a lower bound on that relative entropy from kernel survival. Neither small Gram singular values nor a source survival probability can silently be discarded from the remaining cost.

The actual BFSS cubic Yukawa excitation has an explicit one-dimensional target projection. The adjoint identity proves that the resulting polar recovery is the restriction of the global map. For Pauli doubling three channels vanish while the surviving normalized channel becomes the complete target Yukawa direction. Its exact two-state Hamiltonian gains only O(M) energy and at most log(2) entropy. This distinguishes an admissible correlation mechanism from a thermally extensive result, and shows why the previous exact-marginal attenuation does not itself exclude the projected map.

The root read every one of the thirty equations, the complete focused independent review, final common-frequency and domain clarifications, and every canonical change. Source proof and review arguments are preserved. Scoped validation covers four frozen proof/review files and touched status/journal. The full original objective remains open. The next allocation is a bounded extensive-image test of this specific map, because fixed-degree repair cannot transport positive entropy density. Any image obstruction will be assessed against actual Gibbs weight and inexpensive auxiliary extensions before changing the main strategy; exponential kernel dimension alone is not a pressure obstruction.

### Extensive polar image test

[Polar image](polar-image.md) resolves a definite extensive-occupation test of the physical map. Filling one entire target fermion flavour, leaving another vacant, and using six-flavour middle-degree singlets gives an excluded target space at exact half filling. Complementary exterior degrees are dual, and Cauchy–Schwarz with a uniform Weyl dimension bound proves the positive exponential rate `6 log(2)-log(7)-3/2`. A fixed nonzero invariant quadratic boson polynomial supplies any prescribed extensive bosonic occupation without changing that count.

The complementary image theorem works at every degree. In normalized Bargmann/exterior coordinates, restriction to the identity auxiliary color is the adjoint of the single-copy tensor embedding. Fundamental-index contractions span mixed trace invariants, and each trace word lifts exactly to the larger rank after multiplying its known scalar factor. Thus the projected single-copy map is injective, including when degree grows quadratically with rank. It supplies an exponential image for fixed multiplier, with one copy's entropy exponent rather than all copies' combined exponent.

The excluded target sector is not a source-Gibbs loss theorem. It owes its occupation mismatch to the auxiliary exterior vacuum, and admitting all auxiliary fermions has only O(n^(-2)) logarithmic capacity per squared target rank. That observation removes the particular degree obstruction, without proving an energetic repair or global injectivity. Both the surviving and excluded spaces can be exponentially large. Their dimension bounds give no estimate of actual Gibbs weight, singular values, selection relative entropy, or transported interaction.

The root read all twenty-eight equations and the complete focused review, verified the Weyl and Schur–Weyl primary references, and read every canonical change. All mathematical displays and proof arguments are preserved. Scoped validation covers four frozen proof/review files and touched status/journal. The current allocation stops further dimension-only refinements: an interaction or actual thermal-weight estimate is necessary for this map to advance pressure convergence. In parallel, a focused test now revisits the integrated scalar gauge-twisted character, whose sign could control charged multiplicity heat directly. It reuses the established pathwise-sign and integrated-spin-map obstructions, which do not settle that scalar sign; no repeated positivity assumption is being made.

### Rank-two twisted heat positivity

[Twisted character positivity](twisted-character-positivity.md) proves strict positivity of the actual ordinary ambient scalar-regulated heat character for every gauge element at rank two and every sufficiently large mass, with inverse temperature fixed. The positive twisted oscillator bridge has a uniform integrated covariance bound. Wick pairing on the two ordered simplices gives a summable scalar L2 Dyson estimate with its required sum of operator norms. At the free-character zero, Clifford trace orthogonality eliminates every term below degree sixteen; its surviving neutral-color polynomial has strictly positive coefficients. The same filtration controls the quartic correction and all nearby angles. At the involution the leading coefficient is exactly `771008958720 beta^8/m^16`, with remainder of order `m^(-18)`.

An independent exact effective calculation gives `C = 720 - 6 J^2 - 8 K^2`. Integer Spin(9) weight decomposition verifies the full 48-Majorana space, its Casimir spectrum, total dimension, first trace moment, and unique simultaneous-singlet top eigenvalue. The complete effective character has a finite polynomial certificate: after factoring powers of `1-q`, every coefficient prefix sum is nonnegative, and the angle-independent term is strictly positive. The actual-Hamiltonian theorem does not depend on transferring this effective model back to the heat operator.

The root read all twenty-four equations and the complete focused review, independently derived the Casimir identity, audited both standard-library scripts and reran their exact assertions, and read every canonical change. The sole independent review covers equations (1)–(20); the separately checked computation covers (21)–(24). The nine-file proof, review, and computational package is frozen, with validation restricted to that package and the touched status/journal.

This batch excludes the proposed rank-two large-mass negative-character mechanism and supplies an actual charged-to-singlet heat comparison in that regime. It does not establish small-mass or rank-uniform positivity. Further fixed-rank examples are deferred: they would not by themselves address the first missing full-sequence limit. The next bounded main-line test seeks an interaction or actual Gibbs-weight estimate for the existing global polar rank map, permitting the inexpensive auxiliary fermion completion. New abstract sufficient criteria, low-degree examples, and dimension counts alone are not the target.

### Single eigenvalue contraction probe

The [single eigenvalue probe](../msg/single-eigenvalue-probe20.md) tests a distinct same-rank approach to actual operator-norm tails. A constant inward shift of an isolated top eigenvalue, with exact Jacobian half density, is a local unitary on the original singlet space. The translated Vandermonde is harmonic, so its scalar kinetic correction cancels exactly. The surviving adaptive angular metric increases. Its exact positive form cannot be absorbed uniformly by the favorable quartic change: original compactly supported physical vectors with an invariant oscillatory phase retain every multiplication expectation while their angular cost grows quadratically with the phase parameter.

The existing singlet rank modulus gives the suggested unnormalized child-pressure scale `N^(13/7)`. The actual one-spike reference heat nevertheless contains 64 neutral fundamental–antifundamental adjoint copies already at boson degree two, with a charged child multiplicity trace. Restriction to the fast vacuum would lower the upper comparator, so it cannot substitute the singlet modulus into that estimate. The source also retains its local spectral box, transverse cap, parameter changes, and missing global coverage.

The root read all twelve equations, the complete independent review, and the two final gap and rank-endpoint qualifications. No improved Gibbs tail follows. This compact two-source diagnostic is saved without a separate canonical theorem package. Validation covers these two sources and the touched status/journal. Further work on this approach is deferred until an actual adaptive kinetic-stress or charged-child estimate becomes available; the physical polar-map interaction test has a more direct new input at present.

### General noncentral curl probe

The [curl probe](../msg/zero-defect-curl-probe20.md) extends the intermediate fermion inequality to an arbitrary positive noncentral first difference and noncommuting transverse differences. Pinching the Dirac square first removes its mixed chiral blocks; the two separate Clifford averages give the same positive curl-plus-column matrix. No equality of the unaveraged chiral spectra is needed.

Two exact physical matrix examples limit the attempted bosonic continuation. The stronger scalar-inertia determinant comparison fails at a stated positive spectral parameter, even though that example satisfies the original trace comparison. A second example defeats the trace comparison obtained by discarding the transverse curl. The proposed Loewner monotonicity lemma is valid, but its lower endpoint can be negative. These failures do not refute the actual zero-defect boson–fermion inequality.

The root read all eleven equations, independently checked the two exact block reductions, read the full eleven-row and eight-equation review, audited the numerical script, and reproduced the 720-case hierarchy record exactly. The numerical searches are bounded evidence and are not used as proofs. The preserved four-file source/review/script/result package has no required exploratory binary data. Scoped validation includes that package and touched status/journal. This probe is now closed: further numerical searches have little information value without a new bosonic matrix inequality, and even that frozen inequality would leave the live and charged-child thermal issues. The main effort remains on the actual polar-map interaction cost and inexpensive auxiliary changes that may remove its newly identified discrete disturbance.

### Pauli polar selection

[Pauli polar selection](pauli-polar-selection.md) identifies actual discrete target gauge constraints on the vacuum-auxiliary global rank map. Their source implementation kills each of the three nonidentity-copy Yukawa compressions. Replacing those three interacting Gibbs factors by their complete no-Yukawa physical Gibbs factors gives an exact relative-entropy identity. Their zero supercharacter makes the conditional comparator normalization exactly one quarter. The resulting selection cost is strictly extensive throughout the previously established small-mass low-temperature region, also for the canonical at-most-occupation cutoff and after full auxiliary fermion completion.

The actual coarse projection has survival probability at least one quarter, yet a large thermal disturbance. A cutoff-justified stationarity identity for the Yukawa operator times parity bounds its parity-twisted square by order n squared, using only the existing current Casimir and actual kinetic mean. The untwisted square is order at least n to the fourth. Exact source factorization then proves an order-n-to-the-fourth commutator-square lower bound in the actual coarse conditional state; with maximally mixed auxiliary fermions the identity is exactly three times the untwisted square. This bound does not transfer to the finer polar support without new evidence.

The complete recovery cost retains target interaction transport. Its exact raw/polar decomposition contains inverse Gram factors and an uncontrolled off-source Yukawa residual. Collective source coherence survives the discrete constraints, so this residual could compensate the selection cost. Only exact extensive bosonic shells have a proved positive combined deficit; adjacent-occupation coherence remains in the canonical cutoff. The root read all twenty-two main equations, the complete initial review and its actual thermal addendum, and every canonical change. Root independently derived the coarse thermal refinement and checked the complete-current constant and cutoff argument. Scoped validation covers the frozen four-file source/canonical proof/review package and touched status/journal.

The theorem's auxiliary bosonic vacuum is consequential. A fixed two-quantum auxiliary superposition carries all four discrete characters and makes projection onto this subgroup an exact full-source isometry after constant normalization. Its additional quadratic cost is only twice the mass. This inexpensive change is the next bounded test of the full gauge map. It prevents the new selection obstruction from becoming an unsupported general no-go claim, while keeping attention on the actual full Gram and interaction cost needed for pressure convergence. No requested full-sequence limit or coefficient is established.

### Auxiliary bosonic frame

The [bosonic frame derivation](../msg/pauli-bosonic-frame20.md) makes that alternative map explicit. Four orthogonal number-two auxiliary states carry the four discrete characters. Their equal superposition has orthogonal gauge rotations, so the normalized subgroup projection encodes every source character coherently and is an isometry on the entire source. The full singlet map factors through it, but its additional kernel remains unknown. Its global polar map transports the kinetic-plus-mass sum with the exact constant `31m/2`. The full projected source vacuum has squared norm `1/[4(M^2-1)]`; its global polar image is the normalized target quadratic singlet.

The root independently derived the construction and read every one of the author's ten equations and all proof prose, recording the [focused review](../msg/pauli-bosonic-frame-review20.md). The subgroup state is not misidentified as a full physical singlet, and the vacuum calculation is only a nonzero-image check. Scoped validation covers this two-file derivation/review and touched status/journal. The bounded construction is complete; the next substantive issue is the full-group Gram or interaction estimate for this altered auxiliary state, rather than further finite-character or vacuum calculations.

### Residual frame stabilizer

The [fixed-frame test](../msg/pauli-frame-stabilizer21.md) identifies another exact target gauge rotation that fixes the stated real two-boson reference. Unlike a general continuous rotation of the copies, this signed permutation preserves the independent source singlet tensor space. Its graded source involution forces the sum of the three Pauli Yukawa operators to have zero compression on the full polar support. The complete physical comparator has projection weight one half, so the actual source relative-entropy identity and extensive lower bound return with `log(2)` instead of `log(4)`. The statement holds in extensive at-most-occupation windows and after full auxiliary fermion completion.

The root read all ten equations, the complete proof, and the [single independent review](../msg/pauli-frame-stabilizer-review21.md). No correction was required. The quadratic insertion identity does not equate the old and new Gram kernels. Unequal reference phases remove this particular symmetry while preserving the original Klein-group isometry; the result is therefore a restriction of the specified real frame, not an impossibility theorem for inexpensive references. The transported target interaction remains in the combined recovery cost.

This compact two-source batch corrects the immediate strategic expectation from the previous construction without expanding another canonical theorem package. Scoped validation covers the two sources and touched status/journal. Repeated repairs of finite subgroup constraints have not yet advanced full pressure recovery, so further such repairs are deferred. The next allocation tests a growing continuous-subgroup reference only to the extent that it yields an actual thermal interaction estimate, while an independent bounded energy–entropy-balance probe tests whether ordinary Gibbs constraints can tighten energy directly. Neither route is assumed to resolve the complete gauge projection or any requested limit.

### Continuous subgroup thermal test

The [regular SU(2) reference](../msg/regular-su2-reference21.md) gives the bounded continuous-subgroup test an actual Gibbs outcome. Three auxiliary spatial species realize every required spin and its regular multiplicity at one common occupation `6J+6`. The independent source product has ambient auxiliary-color Casimir mean of order n squared. Character integration therefore makes the scaled subgroup Gram an exact compressed spin cutoff, with actual thermal defect of order `n^2/J^2`. The true unscaled projection probability retains the regular-representation dimension factor.

The same construction admits an actual target Yukawa estimate. The source-only Yukawa operator is subgroup invariant and has an original-state second moment of order n to the fourth. Fixed auxiliary occupation and the exterior vacuum kill the other terms. Trace Cauchy then proves that the normalized subgroup-filtered state's Yukawa mean differs from half of one source mean by at most order `n^3/J`. Taking J between n and n squared makes the reference quadratic addition subextensive and the thermal Gram defect vanish, while the previously established extensive Yukawa attenuation remains. This is not a complete energy or entropy estimate and does not survive an unexamined full-group projection.

The root read every equation and the full proof, separately checked the polynomial multiplicities, Casimir moment, exact Haar integral, domains, and Yukawa estimate, and wrote the [focused review](../msg/regular-su2-reference-review21.md). The review discloses the root's contribution to the reference design. No additional review tree or canonical theorem package is needed. Scoped validation covers this compact two-file proof/review and touched status/journal.

This batch closes the proposed subgroup repair test: good thermal transmission through a continuous subgroup does not itself restore the interaction needed for pressure recovery. Further reference engineering is deferred. A useful return to the nonlocal map would need a full-group interaction estimate, not another subgroup survival theorem. Current independent effort instead tests the direct ordinary-Gibbs energy constraint; the complete requested limits and coefficient remain open.

### Ordinary equilibrium energy probe

The [bounded theorem check](../msg/quantum-equilibrium-probe20.md) found a distinct ordinary-Gibbs convex hierarchy, but its fixed finite local dimensions, bounded interactions, and quasi-local structure do not apply uniformly to the gauged matrix sequence. Even within its hypotheses, convergence of lower and upper bounds to an interval of equilibrium values does not imply that the interval is a singleton. The root checked the primary theorem and independently derived the finite-system scalar energy–entropy inequality.

The ensuing [physical pair test](../msg/quantum-pair-probe20.md) keeps the complete quartic conditional curvature, Yukawa momentum term, and mixed correlations. Its centered pair and adjoint inequalities admit exact elimination of the unresolved individual work. The result is a lower pair-fluctuation bound. The original virial identity and positive moments already provide the double-commutator lower bound used by an explicit feasible scalar witness. Consequently these scalar constraints do not narrow the existing energy interval, including at the stated mass-one, inverse-temperature-one test point. The witness concerns only this projected relaxation and asymptotic moment orders, not a complete moment matrix or an alternative BFSS state.

The root read all sixteen equations and all proof prose, independently detected and corrected a scratch sign error that had exchanged the two conditional-quartic coefficients, and checked the final scalar-oscillator normalization. The completed [focused review](../msg/quantum-pair-review20.md) also verifies the actual energy spectral cutoffs, moment sources, and exact feasibility scope. Scoped validation covers the proposal, final calculation, review, and touched status/journal. No separate canonical theorem package or further hierarchy is opened.

This independent probe ends without a new energy bound. Together with the subgroup result, it argues against further local reference or scalar-moment refinements at present. The next bounded allocation seeks a comparison that addresses the full interaction directly: one fresh actual-Gibbs rank-interpolation test and one independent check of whether thermal interpolation can tolerate the known internal-quartic loss while preserving charged child traces. Each must produce an actual estimate or a decisive limitation before further investment. The earliest full-sequence limit, regulator removal, and exact low-temperature law remain unproved.

### Actual quartic-loss Gibbs test

The [bounded interpolation test](../msg/quartic-loss-gibbs19.md) answers the proposed thermal repair at fixed mass. Common regulated forms, the existing oscillator heat estimate, and actual inverse-temperature convex secants bound the genuine Gibbs quartic mean uniformly in rank. Integrating the exact pressure derivative gives a same-temperature Lipschitz allowance for a vanishing fractional quartic loss. A separate form comparison retains the complete charged child spaces and exact residual Gauss projection, with a time change and an explicit scalar allowance.

The same allowance cannot remain uniform through mass removal for any fixed positive loss. Reusing the full physical multiblock isometry, the exact conditional axial quartic mean is \(4n\ell R\); its real/complex frequency normalization and the complete regulator expectation were checked separately. At balanced ranks the minimizing center separation is \(4u/m^2\), giving a negative ground well of order \(-2u^2N^2/m^2\). Spectral Jensen and the original logarithmic pressure upper bound prove an actual rank-first pressure increase between positive multiples of \(u^2/m^2\). Balanced multiblock trials further identify the artificial ground-energy scale: loss smaller than mass preserves uniform vanishing, loss asymptotic to \(cm\) gives an upper planar ground envelope at most \(-8c^2/3\), and larger loss drives that envelope to minus infinity. No thermal gap is inferred at the critical scale.

The root read all thirty equations and the complete proof, the full physical multiblock dependency, and the [complete independent review](../msg/quartic-loss-gibbs-review19.md). Root independently derived the multiblock critical-scale refinement and checked the final charged-scope qualification. Scoped validation covers this compact two-source package and the touched status/journal; no additional canonical theorem package is created.

This batch reuses the existing physical construction to settle a comparison question, rather than opening a new construction tree. Thermal averaging cannot repair a fixed scalar-quartic loss in the prescribed mass limit. The remaining bounded coupling probe therefore changes the Yukawa and quartic coefficients together as a supercharge square, testing an actual pressure sign. Further expansion depends on an estimate that addresses the complete interaction or a clearly identified limitation. The earliest full-sequence limit, mass removal, and low-temperature coefficient remain unresolved.

### Complete-square curvature test

The [coupling probe](../msg/supercharge-curvature-probe21.md) tests a stable interpolation that changes the Yukawa and quartic terms together. The original supercharge identity preserves positivity, the gauge-singlet Hilbert space is unchanged, and the coupling curve has an exact coordinate scaling. The actual rank-two ordinary Gibbs curvature at zero coupling has opposite signs at small and large oscillator parameter \(\beta m\). An exact Haar-twisted oscillator trace gives the negative coefficient \(-171\); a complete paired-fermion-singlet calculation gives the positive coefficient \(306/5\). These refer to the unnormalized logarithmic partition function. No occupation or fermion truncation is used.

The root read all sixteen displays and the complete proof, independently recomputed the two coefficients and exact representation arithmetic, and wrote the [sole focused review](../msg/supercharge-curvature-review21.md). Real twice differentiability is justified by dominated derivatives in the oscillator bridge representation; complex analyticity at zero is expressly not assumed. The Gaussian trial excludes concavity along an entire sufficiently small-\(\beta m\) positive coupling ray, but does not locate its failure inside the physical coupling interval. Scoped validation covers this two-source batch and the touched status/journal.

This closes the bounded sign test. Stable square structure by itself supplies no universal thermal curvature, and further finite-rank sign examples would not advance the first required full-sequence limit. With the previous subgroup, scalar-equilibrium, and quartic-loss tests also complete, the next allocation reassesses the rank-existence bottleneck independently: one bounded primary-source check for a quantum matrix variational or large-deviation theorem that genuinely accommodates the full fermion and gauge structure. Existing physical rank recovery and pressure compression remain available; they will be reused if that check identifies a concrete missing estimate, rather than extended by another speculative construction. The full original objective remains unresolved.

### Quantum matrix source reassessment

The [bounded primary-source check](../msg/quantum-planar-source21.md) examined a recent Gibbs-type uniqueness theorem, a direct matrix-quantum-mechanics collective Hamiltonian, and a constructive loop-vertex theorem. None supplies the fixed-mass ordinary full-singlet BFSS pressure limit. The first requires strong convexity and a classical scalar measure while fixing an ultrafilter; the second supplies a bosonic ground-state variational formulation; the third concerns a small-coupling one-matrix scalar integral. The existing positive free oscillator rank limit and finite singlet compression were reused as known results, without repeating their derivations.

The root read the compact source note and independently checked the specified primary theorem statements, definitions and model equations. This is a targeted applicability check, not a claim that the wider literature has no relevant result. Scoped validation covers the note and touched status/journal; a separate review file is unnecessary.

The search gives no reason to replace the physical thermal problem with an assumed classical matrix variational value. The next bounded test returns to a previously identified exact structure of the original Hamiltonian: it is quadratic with nonnegative bosonic curvature in each entire spatial matrix separately, with a linear fermion current. The earlier [conditional Gaussian diagnostic](../msg/single-trace-excess-response18.md) already establishes its scalar covariance bound and the failure of a positive-mixture shortcut; the new question is whether an operator-valued quantum comparison can supply what that diagnostic leaves open. A useful estimate must preserve the operator-valued environment and singlet projection. An ordinary conditional Gaussian argument is insufficient because its required positive path weight is absent. This allocation seeks an actual normalized thermal tail estimate or a decisive countertest of the proposed generic principle, with no new recovery construction opened.

### Operator curvature Gibbs test

The [operator-curvature probe](../msg/operator-curvature-gibbs-probe21.md) supplies one normalized quantum estimate beyond the earlier static Gaussian diagnostic. For a scalar harmonic curvature and arbitrary bounded noncommuting internal linear sources, Cameron--Martin translation converts an equal-time source into a bounded deterministic time-dependent perturbation of the same Hamiltonian. Dyson expansion and Schatten Hölder retain the actual partition function as denominator, yielding a Gaussian directional tail with an explicit source displacement independent of internal dimension or the internal Hamiltonian norm.

A shared analytic counterexample prevents a direct extension based only on directional operator curvature. Three position coordinates and a three-dimensional internal space suffice: a positive quadratic matrix penalty forces the vector into a rotating one-dimensional kernel. Its kinetic cost is an inverse-square barrier, and the limiting full thermal radius is strictly larger than the scalar oscillator radius when \(\beta m>\log4\). Non-dense monotone forms, oscillator compactness, and an independently checked fourth-moment bound turn that limiting calculation into a statement at sufficiently large finite penalty. The integer-spin extension shows that the effect need not have an internal-dimension-independent radius bound. No unproved numerical observation is used.

The root read all twenty-one displays, every proof paragraph and the relevant primary monotone-form theorem, independently checked the scalar trace identity, the kernel and spectrum, the unbounded-moment passage, and the full-Hessian distinction, and wrote the [sole focused review](../msg/operator-curvature-gibbs-review21.md). The review explicitly identifies the construction as shared. Scoped validation covers this compact proof/review and touched status/journal. The previous source-reassessment paragraph is also corrected to credit the already established conditional structure. Temporary numerical exploration of commuting coefficients produced no theorem or counterexample and was discarded.

This bounded test does not yet improve the actual BFSS thermal moments: its bosonic quadratic coefficients commute in the remaining position variables, and full singlet normalization introduces a separate charged propagation issue. Further generic curvature examples would not close either gap, so that branch is deferred. The next independent allocation tests operator/Majorana reflection positivity as a possible direct trace-comparison mechanism, requiring one concrete reflection, the actual interaction signs, and the exact gauge projection to satisfy a primary theorem's hypotheses. This is a different test of the rank-existence bottleneck, with no return to auxiliary-reference construction.

### Balanced color reflection test

The [reflection test](../msg/color-reflection-positivity22.md) supplies an exact orthogonal color split, with all off-diagonal modes assigned and the relative-center factor retained. An antilinear block exchange combined with total bosonic inversion preserves the actual Yukawa term and full Hamiltonian. Nevertheless, a four-coordinate quartic restriction gives an indefinite even-sector coupling matrix. A direct two-level-per-coordinate product compression of the complete Hamiltonian has reflection form \(-\beta/4+O(\beta^2)\). Full singlet projection is separately shown not to factor across these halves. Each half also contains off-diagonal modes and is not a rank-half BFSS system.

The root read all nine displays and the complete proof, independently checked the color commutator, ordinary finite-cutoff trace, and singlet projection, and verified the cited primary theorem hypotheses. The [sole focused review](../msg/color-reflection-positivity-review22.md) passes after one explicit temperature-quantifier clarification. Scoped validation covers the proof/review and touched status/journal. The nongauge-invariant cutoff witness is not promoted into a claim about continuum singlet reflection positivity or an extensive actual Gibbs defect.

This closes the concrete reflection allocation. The current collection of curvature, subgroup, and reflection obstructions does not move any of the three required full-sequence limits. Further nearby examples have low expected value. Before another technical branch is opened, an independent bounded reassessment will compare the still-missing rank, mass-removal, and low-temperature layers using the existing actual Gibbs and entropy theorems. New work should be tied to a concrete full-trace estimate and its contribution to a required layer; no additional abstract criterion, dimension count, or finite-rank sign example is the target. The original complete objective remains active and unresolved.

### Conditional color source transport

The independent strategic reassessment found no new estimate justifying a wholesale shift from rank existence to mass removal. Its candidate mass/virial relation was identified as an existing equation in the thermal-scaling source and was not duplicated. The previous goal turn changed authoritative evidence through the committed reflection test. At the start of this continuation the entry was read in full and the worktree was clean at `46ebfff`.

A narrower quantum-curvature check first corrected the source formulation: even scalar anisotropic curvature can transport a transverse source into the tested direction, so a bound using only the original directional current is too strong. The centered comparison with arbitrary internal mixing remains unresolved; the positive-jump case merely recovers the previously known positive-mixture argument. That auxiliary check was stopped without another example note or numerical search.

The resulting [actual color Green calculation](../msg/conditional-color-green22.md) gives a positive, model-specific refinement. The frozen BFSS quadratic coefficient is a sum of double commutators. Its local heat maps are completely positive, unital, and trace preserving, and the twisted time heat kernel is a positive winding sum of unitary color conjugations. Their Trotter product and massive resolvent therefore preserve positivity on the full matrix algebra with exactly known scalar trace kernels. Extending by the decoupled scalar color direction permits a Jordan-decomposition trace-norm bound; restricting again leaves the original traceless covariance unchanged. For a centered rank-one direction, the scalar response has zero Yukawa coupling, giving the sharp integrated current norm \(8(N-1)/(Nm^2)\) with all fermions and arbitrary holonomy retained. The existing conditional Gaussian variance remains \(O(N^{-1})\).

The root read the whole nine-display proof, independently checked kernel signs, boundary conventions, CP passage, scalar normalization, current constants, equality case, and Gaussian translation, and wrote the [sole full review](../msg/conditional-color-green-review22.md). The review identifies the shared origin of the construction. Scoped validation covers this proof/review and touched status/journal. No normalized Gibbs statement or limit is inferred from the conditional calculation.

This result removes an otherwise avoidable rank loss in transporting the source through the actual conditional curvature. It narrows the next analytical issue to normalization: the response depends on complete paths, so the earlier bounded time-local Dyson–Schatten argument does not apply. Further progress on this branch must control the actual full trace under that nonlocal shift, retaining its singlet denominator; additional covariance or pointwise source bounds alone would not advance the target. The fixed-mass full-sequence problem remains the main priority, and none of the three required limits is yet established.

### Full objective reassessment

Owner requested another complete reading of the entry and an autonomous reassessment of direction and team organization. The root reread the entire entry after that request and retained the full original objective. The preceding goal turn produced the committed conditional Green theorem at `937fc8d`; the worktree was clean when the present continuation began. A fresh independent investigator compared rank existence, regulator removal, and the low-temperature law without inheriting the root's proposed mechanism. The two ongoing technical allocations were required to conclude their specific checks before further expansion.

Neither technical check obtained a normalized thermal bound. The random-unitary Green transport is ordered by auxiliary diffusion time rather than by physical Euclidean time. The attempted chronological lift did not control the number of simultaneous color factors. Its invariant auxiliary color space also admits adjoint BFSS propagation, so a Schatten estimate introduces charged heat traces whose comparison with the original singlet denominator is unproved. The alternative Hamiltonian calculation returns the existing cubic excess `K_3-B_3`; preconditioning its force with the instantaneous color inverse introduces mixed kinetic derivatives rather than controlling that excess. These are limitations of the attempted arguments, not impossibility theorems for a different representation. Both allocations ended without a new technical artifact.

The independent reassessment reached the same allocation decision after checking the existing sources. [Regulator removal](infrared-limit.md) still requires interacting radius–energy covariance or relative heat control; the auxiliary Cartan cancellation does not supply it. The [spectral route](spectral-route.md) still lacks the sharp entropy law and an upper counting mechanism; the established block-family lower exponent does not identify the prescribed coefficient. Fixed-mass rank existence remains the main priority because finite compression, physical recovery, and the [complete defect comparison](complete-defect-rank-comparison.md) already provide concrete actual-state inputs. Its equation (23) nevertheless retains a leading combined interaction, charged, modular, and overlap contribution: even a new single-trace moment bound would not by itself sign that contribution. Pressure convergence would also leave the all-temperature energy requirement unless differentiability or a separate energy argument were proved.

The independent normalized-source proposal was stopped after it reproduced the same charged-intermediate-state issue. Gauge averaging makes the completed observable invariant, but does not make every intermediate insertion singlet preserving. No distinct executable full-trace mechanism emerged from this bounded reassessment. Team effort is therefore withdrawn from further local Gaussian, curvature, and moment-reduction examples; these completed branches remain available as inputs. A new technical allocation must specify how its operator or channel construction could control the combined actual thermal contribution before creating another proof package. This records a direction decision and the completed unsuccessful checks, not a new estimate, a required limit, or a strict negation of the original claim.

### Mean-force and charged-frame test

The next bounded allocation tested two concrete comparisons. Retaining the actual corner modular Hamiltonian in the [complete defect expression](complete-defect-rank-comparison.md) does not add a sign: for the normalized marginal \(\eta_A\), setting \(J_A=-\beta^{-1}\log\eta_A\) gives \(\beta\langle J_A\rangle=S(\eta_A)\), and substitution restores the original pressure-difference identity. A projected operator-Jensen variant instead evaluates the energy in a reconstructed physical lift. It does not identify that lift with the original Gibbs state; choosing the actual conditional recovery restores the unknown joint modular term. This check stopped on protected finite supports, without an infinite-dimensional inverse-density assertion.

The separate charged comparison moved beyond the constant-fermion kernel in [adjoint CAR comparison](adjoint-car-comparison.md). On the full-measure invariant open set where \(X_1=\sum_a\lambda_aP_a\) has simple spectrum and \(r_{ab}^2=\sum_{I=2}^9\operatorname{Tr}(P_aX_IP_bX_I)>0\), use \(B_{aa}=P_a\) and \(B_{ab,I}=P_aX_IP_b/r_{ab}\). For an external-adjoint equivariant wavefunction \(\Psi\), the components \(\operatorname{Tr}(B_\nu^\dagger\Psi)\) are full same-rank singlets. In an eigenbasis of \(X_1\), their squared norms sum to \(\sum_{a,b}\|\Psi_{ab}\|^2\), so this is an actual Hilbert-space isometry into \(N+8N(N-1)\) singlet copies. Every multiplication term, including the complete Yukawa operator on the retained fermions, is preserved. These statements alone do not prove preservation of the kinetic form domain.

The kinetic check retains the connection. With \(X_1\) fixed, an off-diagonal pair has \(z=((X_I)_{ab})_{I=2}^9\in\mathbb C^8\), physical metric \(2|dz|^2\), and frame vector \(u=\bar z/|z|\). The differential of the unit sphere \(S^{15}\) gives \(\sum_\mu\|\partial_\mu u\|^2=15/(2r^2)\). Its connection \(A=u^\dagger du=-i\operatorname{Im}(z^\dagger dz)/r^2\) has squared norm \(1/(2r^2)\), leaving the positive normal remainder \(7/r^2\). Thus the form contains the covariant derivative \(\partial+A\), as well as that remainder. The sixteen-real-dimensional Hardy inequality bounds the corresponding raw frame-gradient contribution by \(15/49\) times the relevant transverse kinetic energy. The independent reviewer checked this constant and the spectral-gap Hardy estimate \(\langle\sum_{a<b}(\lambda_a-\lambda_b)^{-2}\rangle\le2\langle\|\nabla_{X_1}\Psi\|^2\rangle\). At fixed positive mass and on compact positive inverse-temperature intervals, the actual adjoint multiplicity Gibbs kinetic energy is \(O(N^2)\): the ambient oscillator upper bound and a normalized covariant trial \(\Psi_a\propto X_1^a\phi_{\rm Gaussian}\otimes\Omega_F\) bound its heat logarithm in both directions, convex secants bound its energy, and the usual scalar form lower bound then bounds its kinetic energy. No charged-to-singlet ratio is assumed in this step. The Hardy estimates therefore control those pieces only at order \(N^2\); they do not jointly control the mixed inverse-gap and inverse-\(r\) weights from differentiating the whole frame.

The complete Gauss constraint does cancel the external generator in the vertical derivative. Writing \(\mathcal I\) for the mechanical inertia without the kinetic coefficient, the vertical difference on the regular compact core is \((\|G_F\Psi\|_{\mathcal I^{-1}}^2-\|(G_F+G_{\rm ext})\Psi\|_{\mathcal I^{-1}}^2)/(2N)\). This identity retains the cross term. The fermion Casimir bound of order \(N^3\) and external adjoint Casimir \(2N\) reduce its pointwise upper allowance to order \(N\|\mathcal I^{-1}\|\|\Psi\|^2\). No actual charged Gibbs inverse-inertia estimate was established, and even good full inertia does not remove the horizontal singularity at a repeated eigenvalue of \(X_1\). Root and the same focused collaborator checked the cancellation and the scope of the domain claim.

Both tests are now closed without a new normalized heat-trace inequality. In particular, the Hardy bounds are not lower bounds on an unavoidable extensive cost and do not rule out a different frame or a sharper actual-state estimate. No separate criterion or theorem package is added. The useful decision is to stop these mean-force and spectral-frame variants; the combined thermal defect, every-temperature energy requirement, regulator removal, and exact low-temperature coefficient remain unresolved.

### Local charge comparison

The preceding goal turn preserved two completed checks at `b70b9e1`. This continuation reread the entire entry and inspected a clean worktree. It pursued the actual kinetic gap left by the spectral frame, using the complete matrix tuple. A separate bounded exterior-algebra attempt on the unresolved zero-defect curl comparison found no valid contraction or averaging map; the retained commutators prevent an ordinary gradient–curl complex cancellation. That attempt ended without further numerical search or an artifact.

The [two-block charge Hardy estimate](../msg/two-block-charge-hardy23.md) gives a model-specific local improvement. The unit relative generator has cross-root difference \(\sqrt{N/(pq)}\). Its full fermion generator norm times its external-adjoint generator norm is exactly \(8N\), which improves the generic total-Casimir estimate in this weak direction. Normality removes the linear strong–weak inertia mixing. Keeping the full Schur complement leaves a radial pole of order \(pq/(N\rho^2)\) and a regular allowance of order \(N/g\); it does not create another inverse-radius pole. The two-block shape operator has only mixed tangent blocks. Its single-direction squared trace is at most \(4N\rho^2/r^2\), giving a weighted Hardy estimate with the original tube Jacobian. The resulting coefficient on physical normal kinetic energy is \(128pq/(16pq-2)^2\). Thus the vertical charge difference is conditionally \(O(N)\) for a local input at the original \(O(N^2)\) kinetic scale and fixed strong and cross gaps. The full strong gap, injective tube, and shape assumptions remain explicit.

The [unitary-word construction](../msg/unitary-word-adjoint-heat23.md) separately supplies a complete local Hamiltonian and heat comparison. On \(\max_I\|X_I\|_{\rm op}<R\) and collective inertia greater than \(g\), the symmetric lazy channel generated by \(e^{\pm iX_I/R}\) has a traceless Hilbert–Schmidt spectral gap at least \(\sin^2(1)g/(36R^2)\). Its length-\(L\) word Gram is the Choi matrix of the iterated channel. Mixing makes that Gram uniformly comparable to \(I/N\), so its inverse square root produces an exact same-rank isometry from adjoint multiplicity sections to \(19^L\) full singlet copies. This uses covariant matrix products rather than eigenvectors of one chosen matrix, and retains every multiplication interaction, including the signed Yukawa operator.

The normalization derivative is controlled as well: the differentiated channel kills the scalar direction and has traceless output, so every term in the derivative of its iterate still decays. Hilbert–Schmidt completeness bounds all unnormalized word derivatives without another rank factor. Taking \(L=1+\lceil36R^2\log(4N^4)/(\sin^2(1)g)\rceil\) yields the pointwise bound \(\sum_\alpha\|(\partial_\alpha W)\zeta\|^2\le8NL^2\|\zeta\|^2/R^2\). The map consequently preserves the actual Dirichlet form domain and gives a full-form comparison. Min–max then bounds the Dirichlet adjoint heat trace by a slightly warmer singlet trace. The already proved original full-singlet energy estimate absorbs that temperature change, leaving the original mass, inverse temperature, and full-singlet denominator intact. At fixed \(R,g\) the log ratio costs \(O(N\log N)\); with \(R^2=K_0N\) it costs \(O(N^{3/2}\log N)\). Both are subextensive, and neither requires an adjoint Dirichlet Gibbs kinetic estimate.

The root read all nineteen equations of the local Hardy source and all seventeen equations of the word source, reconstructed their constants and domain arguments, and read the two complete focused reviews. The [Hardy review](../msg/two-block-charge-hardy-review23.md) and [word review](../msg/unitary-word-adjoint-heat-review23.md) each use one existing collaborator. The sources disclose the shared derivation, and verification is distinguished from independent discovery. All full-source checks pass. Scoped validation covers these four proof/review files and the touched status and journal. No numerical surrogate is used for either theorem.

These are local positive estimates, with different coverage. The word theorem controls the complete kinetic form on its fixed-inertia Dirichlet region. The two-block theorem controls only the vertical charge difference near a reducible branch whose remaining inertia is uniformly positive. No global frame, controlled cover, Gibbs localization, or estimate on the small-inertia complement joins the two results yet. Extending the actual normalized comparison across that complement is the next analytical issue; a vertical estimate alone cannot replace horizontal transport and localization work. The complete leading rank defect and the every-temperature energy condition also remain, and none of the three prescribed limits or the low-temperature coefficient is established.

### Extended local heat comparison

The preceding goal turn committed the first local word and vertical Hardy estimates at `3ca725d`. This continuation reread the entire entry and problem and began with a clean worktree. It pursued three concrete extensions of the same physical isometry, rather than replacing the original thermal denominator with an ambient or conditional trace. All three preserve the original mass, coupling, complete fermion fiber, signed Yukawa term, and same-rank full-singlet denominator. The developments were shared with existing collaborators and then subjected to complete-source verification; no new reviewer tree was opened.

The [unbounded-radius theorem](../msg/unbounded-radius-adjoint-heat24.md) removes the hard matrix norm cap from the adjoint comparison. On the full open region \(\Omega_g=\{\mathcal I_X>gI\}\), use a gauge-invariant dyadic radial square partition with radii \(R_j^2=4\,2^j(N+g)\). Each cutoff has a strict margin inside its word-frame cap. The direct sum of cutoff frames is an exact isometry, and the cutoff/frame derivative cross term has zero real part because each frame connection is skew Hermitian. Its derivative cost is at most \(C_g(N+r_X^2)\log^2N\) after the physical kinetic coefficient, before the product-rule parameter. Assigning block \(j\) the ancillary energy \(2[\log K_j+2\log(j+1)]/\beta_-\) makes its full weighted multiplicity heat summable, with trace less than two at the required shifted inverse temperatures. The original lower bound \(H+32d/m^2\ge T+Nm^2r_X^2/4\) absorbs both radial allowances. A dilation of order \(N^{-1/2}\log N\), followed by the established full-singlet energy bound, gives \(\log[Z_{\rm adj}^{\Omega_g}/Z_s]\le C_{m,g,I}N^{3/2}\log N\). No adjoint Gibbs moment or assumed typical operator norm enters. The countable target form, core approximation, compactness, and eigenvalue comparison are proved explicitly. The fixed inertia boundary remains Dirichlet.

The [two-block theorem](../msg/two-block-adjoint-heat24.md) supplies the complete kinetic comparison missing from the previous vertical estimate. In one labeled equivariant injective tube, each irreducible child has a fixed positive inertia gap and the cross orbit has a fixed positive gap. The normalized cross seed is \(Z_I=\sqrt2Y_I^{pq}/\rho\). Applying the two child word channels to \(\sum_I|Z_I\rangle\langle Z_I|\) produces a rectangular Gram close to \(I/(pq)\); its polar analysis map, the two child adjoint maps, and the actual relative scalar together give an exact adjoint isometry. Both cross orientations are retained. Opposite-child averaging cancels the otherwise excessive rectangular rank factor in word derivatives. Normal-parallel diagonal motion changes the seed by the actual shape operator, and the orbit lift changes the whole assembled frame by its full adjoint action. Thus all moving projectors and the normal connection are included.

The resulting tube frame derivative is at most \(160pq/\rho^2+(1-\theta)^{-2}[32(pL_p^2+qL_q^2)/R^2+80N/r^2]\). The existing weighted Hardy bound, in the original Jacobian measure, makes the pole contribute \(640pq/(16pq-2)^2\) to the kinetic coefficient before the product-rule parameter. The reducible branch has normal codimension \(16pq\), hence zero \(H^1\) capacity; an explicit radial cutoff proves density of the core away from \(\rho=0\) in the full tube form domain. This permits the radius to tend to zero and includes the branch in that domain. Choosing \(\varepsilon=(pq)^{-1/2}+(L+1)/N\) gives \(\log[Z_{\rm adj}^{\Omega}/Z_s]\le C[N^2/\sqrt{pq}+N\log N]\). This is \(O(N^{3/2})\) in the worst split and \(O(N\log N)\) for two macroscopic blocks. The theorem requires smooth equivariant labeling on the selected tube, including when the block ranks coincide; it does not infer a global labeling or injective cover.

The [higher-representation theorem](../msg/unitary-word-charge-heat24.md) controls tensor powers without paying the square of tensor degree for their entire derivative. Split an even word length into two halves. A long suffix makes the derivative in the first half a left multiplication, and a long prefix makes the other half a right multiplication. Inverse-paired letters give opposite mean Maurer–Cartan matrices, so their sum is \(-\operatorname{ad}_{C_\alpha}\), with an explicit residual that remains small after polar normalization. The coefficient map obeys \(\|C\|\le1/(6R\delta)\), giving the actual representation Casimir rather than the ambient tensor norm. In \(W^{\otimes s}\), all normal derivative insertions are mutually orthogonal, while the Lie and residual terms are bounded with their cross term retained. For a fixed intertwining copy of \(V_\lambda\), the complete row cost is at most \(8sNL^2/R^2+C_\lambda/(18R^2\delta^2)+8L^2/[R^2\delta^2(N+s)^8]\). Thus fixed norm and inertia caps, \(s=O(N)\), and \(C_\lambda=O(N^2)\) give an \(O(N^{3/2}\log N)\) log heat ratio. The invariant external-\(V_\lambda\) trace is the multiplicity of the physical dual representation, without a dimension factor. The irreducible copy is fixed in position, and the residual is bounded in the whole tensor space even when it leaves that copy.

The root read the full seventeen-display unbounded-radius proof, twenty-display higher-charge proof, thirty-three-display tube proof, and their complete focused reviews, independently checking the decisive derivative, geometry, form-domain, and min–max steps. The [unbounded-radius review](../msg/unbounded-radius-adjoint-heat-review24.md), [charge review](../msg/unitary-word-charge-heat-review24.md), and [tube review](../msg/two-block-adjoint-heat-review24.md) record the respective complete checks. The only manuscript clarifications concerned an unnumbered citation, zero extension across a frame cap as distinct from the inertia boundary, and using child traceless bases when estimating squared operator norms of channel derivatives. No formula correction or numerical substitute was needed. Scoped validation covers all six proof/review files and the touched status and journal.

These results remove different restrictions and are not a global comparison when combined. The adjoint theorem with fixed inertia now has no upper radius bound; the tube theorem crosses one relative inertia degeneration but assumes uniformly nondegenerate children and a bounded base; the higher-charge theorem retains both the norm cap and full inertia gap. A controlled cover of further degenerations and its localization and overlap costs are still missing. The combined leading term of the complete rank comparison remains unresolved even if the unrestricted charged comparison were supplied. None of the required full-sequence energy limits, mass-removal limit, or exact low-temperature law is claimed.

### Polynomial charge frame

The preceding continuation committed three local extensions at `c59c571`. The root reread the full entry and verified the clean worktree before testing two further concrete mechanisms: cancellation in the normal derivative and uniform compression of the auxiliary word list. Both now give actual operator and heat estimates. The separate geometric allocation continues to examine an actual cover; no result from that unfinished calculation is assumed in the theorems recorded here.

The [normal derivative theorem](../msg/unitary-word-normal-derivative25.md) removes the quadratic word-length loss. In the weighted letter Hilbert space, let \(k_u=(du)u^*\), \(\mathcal B(C)_u=C-\operatorname{Ad}_uC\), and \(\mu=\mathbb E k_u\). Inverse pairing gives \(\mathcal B^*\mathcal B=2(I-\Phi)\) and \(\mathcal B^*k=2\mu\). Thus \(C_\infty=(I-\Phi)^{-1}\mu\) gives the exact orthogonal projection of the letter derivative onto gauge rotations. The residual \(D_u=du-[C_\infty,u]\) has both \(\mathbb E D_uu^*=0\) and \(\mathbb E u^*D_u=0\). Partial traces of its complexified operator covariance control the two matrix moments by \(19N/(18R^2)\). In a word, all distinct-position cross terms of the adjusted derivative cancel after averaging. A single Choi mixing estimate on each untouched half then yields the full normal row bound \((38/9)NL/R^2+N^2dL^2r^M/R^2\). This is an operator bound on entangled inputs, with the entire fermion fiber retained.

The same source proves \(\mu\mu^*\le(I-\Phi)/(36R^2)\) by the exact functional-calculus identity \(\mu_I=-(1-\cos(\operatorname{ad}_{X_I}/R))/(18\operatorname{ad}_{X_I})\). The finite geometric sum consequently has coefficient covariance at most \(I/(36R^2\delta)\). This controls the actual representation Casimir with one fewer inverse gap. The previous finite-word Berry residual remains valid, while distinct normal tensor insertions remain orthogonal. With \(P=100(2+N+s+R+R^{-1}+g+g^{-1})\) and \(M=\lceil20\delta^{-1}\log P\rceil\), the exact tensor estimate simplifies to \(Q_{\lambda,s}\le10^4[sN\log P/g+C_\lambda/g+1]\). Its fixed-cap normalized heat cost is \(O(N^{3/2}\sqrt{\log N})\) for the stated degree and Casimir family. The full word-copy entropy \(sL\log19\) is still present in this theorem.

The [polynomial word construction](../msg/polynomial-word-charge-heat25.md) independently controls that entropy. A single word supplies three fields on the \(N^2\)-dimensional matrix Hilbert space: its Gram contribution, its raw connection contribution in every coordinate, and the covariance of its adjusted derivatives. All have deterministic polynomial size and local Lipschitz bounds, including the derivative of \(C_\infty\). A net of the bounded physical configuration region has logarithmic size \(O(N^2\log P)\). An elementary scalar exponential bound, applied to every real and imaginary matrix entry at every net point, therefore permits one fixed sample of \(\lceil P^{270}\rceil\) words to approximate all three fields uniformly. The sample is independent of position, and each selected word is covariant; no fermion or external-representation dimension enters the net or sampling space. Entry errors of order \(P^{-100}\) imply the required Gram and connection row errors. Resolvent estimates keep the sampled polar Berry error below \(P^{-80}\), and the exact normal projection identity preserves the new linear-length bound. The resulting isometry has only \(O(s\log P)\) logarithmic label multiplicity.

A countable radial assembly now works for higher charge. On shell \(j\), \(\log P_j\le C\log N+r_X^2/[2(N+g)]\). Both the physical derivative allowance and the ancillary label energy are therefore controlled by \(C(N\log N+r_X^2)\) when \(s=O(N)\) and \(C_\lambda=O(N^2)\). The original mass term absorbs the radial part, and \(\varepsilon=\sqrt{\log N/N}\) gives a form dilation of that same order. Min–max and the established full-singlet energy bound then prove an actual same-temperature log heat ratio \(O(N^{3/2}\sqrt{\log N})\) on the entire unbounded \(\Omega_g\). All multiplication interactions are preserved exactly; no charged Gibbs moment or typical operator norm is postulated.

The proof is also uniform under \(0<g_N\le G\), \(s/g_N\le BN\), and \(C_\lambda/g_N\le BN^2\). These conditions imply \(g_N^{-1}\le BN\) and \(s\le BGN\), which preserve the sampling and radial logarithmic bounds; the derivative allowance uses precisely the two displayed ratios. In particular the adjoint choice \(s=1,C_\lambda=2N,g_N=a/N\) retains the same subextensive normalized heat rate. This shrinking threshold is available for an actual localization argument, but the present source does not perform that argument or identify Dirichlet heat with a position-restricted Gibbs trace.

The root read both entire sources and both complete reviews, independently checking the centering identities, complexification, partial traces, half-word constants, sampling probability, parameter powers, polar stability, tensor derivative, countable form closure, and temperature normalization. The [normal review](../msg/unitary-word-normal-derivative-review25.md) and [polynomial review](../msg/polynomial-word-charge-heat-review25.md) disclose the shared development. A prose sign, tangent squared-norm wording, and explicit irreducibility wording were clarified; no mathematical formula required correction. The very large sample polynomial is an existence bound, without a computational efficiency claim. Scoped validation covers the four proof/review files and the touched status and journal. The remaining small-inertia cover, complete leading rank defect, every-temperature energy condition, mass removal, and exact low-temperature law are still open.

### One weak inertia region

The preceding operator and compression batch was committed at `f98ed78`. The still-active geometric allocation has now completed the [one-weak-inertia theorem](../msg/one-weak-inertia-heat25.md). It covers the actual invariant open set \(\mathcal D_{g_0}=\{\lambda_2(\mathcal I_X)>g_0\}\), without a norm cap, by combining a canonical two-block tube with the shrinking-threshold word region. The adjoint Dirichlet heat ratio against the original same-rank full singlet is at most \(\exp\{C_{m,g_0,I}N^{3/2}\log N\}\). This changes the covered physical region: the smallest inertia eigenvalue may now vanish. The second eigenvalue retains a fixed positive lower boundary.

The new geometry begins with an actual lowest normalized Hermitian inertia eigenvector \(t\). Its quadratic residual \(t^2-(\operatorname{Tr}t^3)t-I/N\) is orthogonal to both the scalar and \(t\), and the second-inertia gap bounds its squared norm by \(4\|t\|_{\mathrm{op}}^2\lambda_1/g_0\). A scalar polynomial estimate then places the spectrum of \(t\) in two separated clusters. For \(\lambda_1\le g_0/(65536N)\), rounding those clusters gives a proper block projector and distance squared at most \(N\lambda_1\) to the complete reducible locus. A nearest reducible tuple exists by compactness of the finite union of Grassmannians. Singular-value perturbation makes its traceless commutant exactly one-dimensional and its remaining inertia at least \((127/128)^2g_0\), so it is a regular base with two inequivalent irreducible blocks.

The nearest point is globally unique on a fixed-width tube. For any competing reducible tuple \(B'\) near a regular base \(B\), conditional expectation of a commuting projector of \(B'\) onto \(\mathbb CP\oplus\mathbb CQ\) is within \(\|B'-B\|/\sqrt G\) in Hilbert–Schmidt norm. Rounding the two scalar coefficients forces that projector to be close to \(P\) or \(Q\). Its direct-rotation generator has operator norm at most \(4\|B'-B\|/\sqrt G\). The conjugation remainder depends only on the actual first commutator with \(B\), so the proof needs no base-radius bound. Pairing the remainder with a true normal vector yields a strictly positive squared-distance difference when \(\rho<\sqrt G/100\). Distant competitors are handled by the triangle inequality. Together with the local shape bound this proves a global smooth gauge-equivariant inverse \(X\mapsto(B(X),Y(X))\) on the unordered tube with \(G=g_0/2\).

The frame also removes the previous labeling assumption. Full \(N\)-dimensional base words have diagonal Gram tending to \(p^{-1}P_{\operatorname{End}P}+q^{-1}P_{\operatorname{End}Q}\). Independent left and right full words acting on the Hermitian seed \(Y_I/\rho\) have cross Gram tending to \(P_{\mathrm c}/(2pq)\); each orientation has weight exactly one half. Polar inverses on these two positive subspaces give an exact isometry on all matrix coefficients, then on the traceless external source, with no ordering of the two blocks. Both Grams have exact fixed supports and uniform positive gaps on those supports. The moving normal connection and orbit derivative are included. Along diagonal base and normal variations the source summands are fixed and orthogonal, so their derivative bounds combine by their maximum. The full ambient derivative remains bounded by \(160pq/\rho^2+(1-\theta)^{-2}[32NL^2/R^2+80N/G]\).

Applying the original-measure normal Hardy inequality on every component absorbs the inverse-radius pole with kinetic coefficient at most \(160/[49(N-1)]\) before the product-rule parameter. Its divergence proof is intrinsic to the normal bundle, and the reducible branch has zero \(H^1\) capacity. A single radial partition of the full physical radius, together with \(B\perp Y\), supplies capped frames with strict support margins. The countable ancillary trace is less than two, and its energy and regular derivative cost are absorbed by the original mass term. The tube form dilation is \(O(N^{-1/2}\log N)\), with scalar allowance \(O(N^{3/2}\log N)\); core approximation proves extension to the full unbounded tube Friedrichs domain.

For the actual cover take \(a_N=g_0/(131072N)\) and a cosine–sine partition in \(\lambda_1/a_N\). Its low support lies strictly inside the canonical tube, while its high support lies strictly inside the word region \(\lambda_1>a_N/2\). The bound \(|\nabla\lambda_1|\le4\sqrt{\lambda_1}\) makes the original IMS kinetic cost \(O_{g_0}(1)\). The high branch uses the full form version of the polynomial theorem with adjoint Casimir \(2N\), not merely its heat conclusion. Positivity of \(H+32d/m^2\) permits both branch dilations to be increased to their maximum before summing. The resulting single isometry has ancillary heat trace less than four and preserves all multiplication expectations, including signed Yukawa. Min–max and the established full-singlet energy bound return the original inverse temperature and prove the announced ratio.

The root read the entire thirty-seven-display source, independently reconstructing spectral rounding, the global nearest-point comparison, the unlabeled Gram and derivative estimates, Hardy absorption, countable form closure, IMS, and the indexed heat comparison. The same existing focused collaborator completed the [full-source review](../msg/one-weak-inertia-heat-review25.md); shared development is disclosed separately from verification. The explicit orthogonal-source maximum sentence was added during this audit. Scoped validation covers the source, review, status, and this journal. There is no claimed control of \(\lambda_2\le g_0\), no conversion of Dirichlet heat into a position-restricted Gibbs trace, and no unrestricted charged comparison. Further simultaneous inertia degenerations, the complete leading rank defect, every-temperature energy convergence, mass removal, and the exact low-temperature coefficient remain unresolved.

### Three-block geometry

The previous continuation committed the one-weak-inertia comparison at `56e5daf`. This turn reread the full entry and verified the clean worktree, then tested three specific mechanisms for further simultaneous degeneracy: spectral rounding of two slow directions, a frame transmitting small-block charges through a largest block, and a proposed improved pointwise word-normal estimate. The geometry and the pointwise obstruction are complete and independently reviewed in this batch. The anchored and unordered frame constructions continue separately; their pending conclusions are not used here.

The [three-block rounding theorem](../msg/three-block-inertia-rounding26.md) uses the actual two-dimensional low spectral plane. Maximize \(\operatorname{Tr}t^3\) on its Hilbert–Schmidt unit circle. Stationarity makes \(q=t^2-(\operatorname{Tr}t^3)t-I/N\) orthogonal to the whole plane, and \(\lambda_3\ge g\) gives \(\|q\|\le3\|t\|_{\mathrm{op}}\sqrt{\varepsilon/g}\). The scalar quadratic estimate then places the spectrum of \(t\) in two occupied separated clusters when \(\varepsilon\le g/(2^{20}N)\). Their projection gives distance squared at most \(N\varepsilon\) to the complete reducible locus. This step needs neither a black-box approximate-algebra theorem nor an extra power of rank in the threshold.

Choose an actual nearest two-block base \(B\). Its displacement is cross-block and obeys \(\sum_I[B_I,Y_I]=0\). If its commutant is already \(\mathbb C^3\), it is a three-block competitor. Otherwise it is a regular two-block base. Cross inertia eigenvalues have even real multiplicity, so the relative-scalar kernel and the positive third inertia force every cross eigenvalue to be at least \(G_B=\lambda_3(B)>g/2\). For a color vector \(u=d+c\) split into diagonal and cross components, normality and Jacobi make the two mixed energy pairings equal. Completing their common square gives \(E_X(u)\ge(1-32\rho^2/G_B)E_B(d)+(G_B/2)\|c\|^2\). Diagonal projection of the slow plane is injective and has Rayleigh quotient at most \(2\varepsilon\). This avoids the spurious \(N\varepsilon\) eigenvalue loss from a bare perturbation estimate.

The second small eigenvalue of \(B\) consequently lies in one child, with its next eigenvalue at least \(G_B\). Applying the established one-weak rounding inside that child costs at most \(2n\varepsilon\). The two displacements are orthogonal, so the final three-block competitor is within squared distance \(3N\varepsilon\). Minimizing again over all three-projector flags supplies a true nearest three-block base and true normal displacement. Singular-value perturbation gives \(\lambda_3(B_3)\ge(1-\sqrt3/512)^2g>g/2\), and the commutant is exactly \(\mathbb C^3\). The hypotheses are impossible for \(N=2\), as the required two-dimensional diagonal slow image cannot fit.

The new global normal-tube proof works for every block count. For a nearby competitor in the actual \(k\)-projector locus, conditional expectation of its minimal projectors into the base commutant has total squared residual at most \(2\|B'-B\|^2/G\). Rounding gives a permutation of the original minimal projectors, with no factor \(k\). The polar intertwiner \(M=\sum_iP'_iP_i\) yields a unitary \(U=e^{iK}\) satisfying \(\|K\|_{\mathrm{op}}\le3\|B'-B\|/\sqrt G\) and \(\|[B,K]\|<4\|B'-B\|\). The latter follows from commutator divided differences and the logarithm power series, so no base-radius cap enters. Its conjugation remainder is at most \(42\|B'-B\|^2/\sqrt G\). Pairing with a true normal vector gives a strictly positive distance excess for \(\rho<\sqrt G/100\), and distant competitors are handled directly by the triangle inequality. The same pairing estimate yields \(\|S_Y\|\le84\rho/\sqrt G\). Local flag charts and uniqueness therefore supply a global smooth equivariant inverse on the unordered tube, uniformly in rank and block count.

The separate [normal sphere obstruction](../msg/normal-frame-sphere-obstruction26.md) tests whether one could instead improve the word-normal row using only the count of weak inertia directions. At odd rank \(N=2n+1\), take adjacent irreducible spin blocks of sizes \(n,n+1\) in three of the actual nine matrices. The strong inertia gap is exactly \(3/4\). Its complete normal fiber has real dimension \(16pq\); on the entire radius-\(\rho\) sphere, \(N\rho^2/(2pq)\le\lambda_1\le N\rho^2/(pq)\) and \(\lambda_2\ge27/64\). A fixed cross adjoint vector maps under any covariant scalar-label isometry to a unit-norm circle-weight-one function. Sphere Poincaré forces average total derivative at least \((16pq-1)/\rho^2\).

The word Lie coefficient does admit the proposed spectral refinement: its covariance is bounded by \(\mathcal I_X^{-1}/\sin^2(1)\), so one weak direction contributes at most \(2/\lambda_1\), while the strong directions contribute at most \(2N/\lambda_2\). For the established population and sampled frames, their explicit residuals then bound the Berry row by \(4N/\rho^2\). Subtracting it from the total derivative forces average normal row at least \(2N^2/\rho^2\). With \(R=N\), the sampling parameter is only linear in \(N\) at fixed \(\rho\). Thus no fixed polynomial in \(\log N\) can replace the missing rank factor in the proposed weak-gap term. This is specific to a pointwise estimate; the explicit base has radius of order \(N^{3/2}\), no thermal prevalence is asserted, and the high normal codimension still permits the established Hardy form absorption.

The root read the complete thirty-one-display geometry source and nineteen-display obstruction source, all final additions, and both entire focused reviews. It independently recomputed the normality transfer, spectral indexing, projector aggregate estimate, polar/logarithm constants, shape deduction, spin spectrum, entire-sphere inertia bounds, Poincaré argument, and Berry subtraction. The [geometry review](../msg/three-block-inertia-rounding-review26.md) and [sphere review](../msg/normal-frame-sphere-obstruction-review26.md) record the completed checks with shared development distinguished from independent verification. A trivial-competitor precision, componentwise normal-bundle wording, and explicit half-word notation were added; no formula needed correction. Scoped validation covers those four source/review files and the touched status and journal. The geometric theorem does not by itself cover the full \(\lambda_3>g\) heat problem, and the obstruction does not rule out that comparison. All prescribed limiting conclusions remain open.

### Unordered block heat

The geometric and obstruction batch was committed at `e1e1f17`. The parallel frame development now supplies two further complete physical heat comparisons. The [anchored theorem](../msg/anchored-block-charge-heat26.md) gives a fixed-block-count labeled-tube log ratio \(O(N^{3/2})\). The [unordered theorem](../msg/unordered-block-charge-heat26.md) removes the global labeling and anchor-choice assumptions on the canonical tube, with log ratio \(O(N^{3/2}\log N)\). Both have no upper radius cap, retain the original same-rank full-singlet denominator at the same inverse temperature, and include every original fermion mode and multiplication interaction.

The exact new rectangular factorization starts from \(\sum_I\|Z_I\|_{\rm HS}^2=1\) and the complex-bilinear map \(\mu_Z(A\otimes B\otimes e_I)=AZ_IB\), with no adjoint on the second input. Matrix-unit completeness gives \(\mu_Z\mu_Z^*=I\) and \((D\mu_Z^*)^*D\mu_Z^*=\sum_I\|DZ_I\|^2 I\). Thus \((W_a\otimes W_0\otimes I_9)\mu_Z^*\) is an exact star isometry using the already compressed full-matrix child frames. The child auxiliary words use center-subtracted tuples with scale \(2R\); the seed carries the relative central charge. This avoids introducing another rectangular Gram and retains the linear-length child derivative gain. The multiplication map between two star spaces has \(\mu\mu^*=n_0I\), so its normalized adjoint transmits any non-anchor cross source through the largest block with no factor \(n_an_b\).

The complete moving derivative is included. For a multiblock branch, the directional geometry gives \(\operatorname{Tr}S_Z=0\), \(\operatorname{Tr}S_Z^2\le6N\|Z\|^2/G\), and the diagonal mixed sum at most \(2N\|Z\|^2/G\). The partial radial Jacobian drift for a star radius is at least \(-6N\rho/[G(1-\theta)\rho_a]\). Completing its weighted normal square and applying Young gives the actual-measure Hardy coefficients \(16N/(16s_a-2)^2\) on physical edge kinetic energy and \(144N^2/[(16s_a-2)^2G^2(1-\theta)^2]\) on the \(\rho^2\) moment. This remains valid when other normal edges are nonzero; the shape spectrum need not occur in opposite pairs.

Orbit conjugation is no longer normal-parallel when more than two blocks are present. Its normal component is explicitly subtracted. Projected matrix completeness bounds its star part by \(2(n_av_0+n_0v_a)/G\), with \(\sum_i v_i=\rho^2\), retaining the useful factor \(n_an_0\). The resulting row is a regular \(C_GN\log P\) term plus \(\Gamma\sum_a s_a\Pi_a/\rho_a^2\), where \(\Gamma=16+8\eta^2/(1-\theta)^2\). The edge coordinate families are orthogonal, even though their source incidence projections overlap, so Hardy gives \(h_N\le2\Gamma k/(49N)\). The scalar incidence sum is at most two. No pole involving the direct normal radius of two small blocks occurs.

For the labeled theorem, compressed child labels have logarithmic multiplicity \(O(\log P+\log k)\). After the original kinetic factor \(1/(2N)\), its regular row costs \(O(\log P)\). A countable invariant radial partition therefore has allowance \(b_\varepsilon[\log N+k+r_X^2/(N+G)]\), with \(b_\varepsilon=O(1+\varepsilon^{-1})\); its ancillary trace is less than two. The original mass term absorbs the radial part. Choosing \(\varepsilon=N^{-1/2}\) gives form dilation \(O(N^{-1/2})\) and scalar heat allowance \(O(N^{3/2})\). All star-zero subbundles have codimension at least sixteen and zero \(H^1\) capacity, so the proof extends to the entire tube Friedrichs domain without extra boundaries there. The labeled theorem still assumes its smooth equivariant labels and injective normal parametrization.

The unordered construction supplies an explicit invariant encoding of those labels. Full base words have Choi Gram supported exactly on \(\mathcal D_B=\bigoplus_i\operatorname{End}P_i\), approaching \(\sum_i n_i^{-1}P_{\operatorname{End}P_i}\). Its polar map \(W_{\rm d}\) sends \(P_i/\sqrt{n_i}\) to orthonormal scalar vectors \(f_i\). These vectors are gauge invariant and permute when local block labels are permuted. Their operator-row derivative is at most \(8NL^2/R^2\) along diagonal base directions and zero along orbit and normal directions. Relative child centers do change the full cross-block channel; the proof includes all of their unit directions in the \(9N^2\) derivative count. Only annihilation of the fixed commutant, not vanishing of those channel derivatives, is used.

Use the same child sample for equal ranks and pad all remaining coefficient arrays to one common space. An anchored output needs at most three block slots: its two source blocks and its anchor. Average over all largest anchors and encode these slots by \(F_B^{\otimes3}\), where \(F_Be_i=f_i\). Under a local relabeling \(F'=FP_\sigma\), while the coefficient array transforms by \((P_\sigma^*)^{\otimes3}\); the changes cancel exactly. This gives a single global physical isometry, including at equal-rank ties, without chart counting or an extra rank-partition entropy. Its new derivative row is bounded by \(72NL^2/[R^2(1-\theta)^2]\), before the final two-term composition bound. The label coder's full word count is retained. Radial assembly consequently restores a regular allowance \(C(1+\varepsilon^{-1})(N+G+r_X^2)\log^2N\). Taking \(\varepsilon=(\log N)/\sqrt N\), then applying the original mass bound, min–max, and full-singlet energy estimate gives the stated \(O(N^{3/2}\log N)\) result on the whole canonical unordered tube.

For \(k=3,G=g/2\), the proven geometric inclusion places the actual invariant open band \(\lambda_3>g,\lambda_2<g/(2^{20}N)\) inside that tube with strict margin. Dirichlet zero extension gives its normalized adjoint heat comparison without assumed Gibbs localization. Both low eigenvalues may vanish. This band is a concrete additional covered region, but its upper \(\lambda_2\) boundary remains. The preceding \(\lambda_2>g_0\) theorem and this band leave an intermediate region uncontrolled; no full \(\lambda_3>g\) cover or unrestricted trace comparison is inferred.

The root read the entire thirty-four-display anchored source and independently reconstructed the multiplication identities, moving normal connection, partial Hardy constants, countable form closure, and no-log heat rate. It wrote and checked the twenty-two-display unordered source, then read its complete focused audit and the complete [anchored review](../msg/anchored-block-charge-heat-review26.md). The [unordered review](../msg/unordered-block-charge-heat-review26.md) verifies the exact permutation cancellation, frame derivative, capacity and boundary passages, auxiliary multiplicity, and actual-band scope, using the finalized anchored input. During review, a false explanatory statement about relative-center channel derivatives was replaced by the full coordinate count, and the diagonal scalar channel was made explicitly nonduplicating. No displayed bound changed. Scoped validation covers these four source/review files and the touched status and journal. The every-temperature rank-energy condition, regulator removal, and exact \(14/5\) law remain unresolved.

### Adaptive inertia heat

The preceding continuation committed the unordered tube comparison at `9bd9238`. This continuation reread the full entry and problem and verified a clean worktree. The concrete outstanding band was the intermediate second inertia on \(\lambda_3>g\). Parallel calculations tested a wide nearest-block extension, direct spectral Hardy inequalities, and a frame estimate uniform down to arbitrarily small positive inertia. The resulting [adaptive comparison](../msg/adaptive-inertia-charge-heat27.md) now covers the entire actual region \(\lambda_3>g\), with logarithmic same-temperature heat ratio \(O_{g,m,I}(N^{3/2}\sqrt{\log N})\) against the original full singlet.

The [low-spectrum Hardy proof](../msg/global-inertia-hardy27.md) begins with a unit inertia eigenvector \(t\), \(A_I=\operatorname{ad}_{X_I}\), and \(C_I=[A_I,\operatorname{ad}_t]\). The exact derivation identity \(\sum_I[A_I,[A_I,\operatorname{ad}_t]]=\lambda\operatorname{ad}_t\) gives \(\sum_I A_I\operatorname{ad}_t^2A_I=\{\mathcal I,\operatorname{ad}_t^2\}/2-\lambda\operatorname{ad}_t^2+\sum_I C_I^*C_I\). Its adjoint trace is governed by \(2N\), not nine separate crude coordinate bounds. For a separated one- or two-dimensional low cluster, the regularized logarithm has Laplacian at least \(18N\) times the inverse spectral sum and squared gradient at most sixteen times that sum. The ground-state identity and a three-member spectral IMS partition prove \(\int|f|^2/\lambda_1\le32T[f]/(81N)+(5000/g)\|f\|^2\) throughout \(\lambda_3>g\). Regularization includes zero eigenvalues before closure; inverse-inertia integrability then proves density away from the reducible locus without imposing a new boundary.

The [full determinant calculation](../msg/full-inertia-logdet-hardy27.md) uses the same identity differently. Ordering every eigenvalue pair before contraction bounds the negative logarithmic Hessian by \((12+8\sqrt2)N\operatorname{Tr}(\mathcal I+\epsilon)^{-1}\). The coordinate Laplacian contributes \(36N\) times that trace. Bessel's inequality for \(\operatorname{ad}_{t^a}/\sqrt{2N}\) gives squared logarithmic gradient at most \(8N\operatorname{Tr}(\mathcal I+\epsilon)^{-1}\). The global ground-state transform therefore proves \(T_N\ge(11-6\sqrt2)\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}\), with no spectral boundary. It supplies an explicit linear bound in the threshold for the actual Gibbs fraction of weak inertia eigenvalues. Applied to the true pinned physical branches of the complete defect instrument, color isotropy gives the exact corner kinetic factor \((N/n)(d_n/d_N)\). The natural dilation \(Y=A/\sqrt{n/N}\) cancels \(N/n\), yielding the stated inverse-trace and spectral-count estimates under the actual joint branch/charge law, with no extra carrier dimension or uniform conditional-sector assumption.

The [gap-independent word frame](../msg/gap-independent-word-frame27.md) removes the last singular logarithm from the derivative. Centered letter innovations have two vanishing means. Their complete word trace moment is linear in length, and their mixed Gram has an exactly zero Haar contribution in each half-word. Its remainder is \(N\tau\sqrt{dL}/R\), so rank-only accuracy \(\tau\le(100N)^{-8}\) suffices. Differentiating the polar frame after subtracting the exact mean Lie rotation gives a normalization derivative driven only by that centered mixed Gram. The empirical word family obeys this identity word by word. Uniform finite sampling retains an exact full-matrix isometry with row \(CN\log(100N)/h\) for every positive threshold \(h\), while its logarithmic label count is polynomial in rank, radius, and \(h^{-1}\).

The root's adaptive assembly chooses a locally finite square partition in \(\sqrt{\lambda_1}\), as well as the established radial partition. Every component uses a fixed sampled frame with strict cap and gap margins. Pointwise row summation leaves \(C(1+e^{-1})\log N/\lambda_1\) in the physical kinetic form. The spectral cutoff costs only \(C/(N\lambda_1)\). A countable ancillary operator includes every frame multiplicity and both shell indices; its heat trace is below four. The logarithmic small-inertia label energy is controlled using \(\log(1+x)\le\log N+x/N\), so it introduces no inverse-inertia times logarithm pole. The Hardy estimate gives form dilation \(e+C(1+e^{-1})\log N/N+O(N^{-2})\). With \(e=\sqrt{\log(100N)/N}\), the original mass bound and same-temperature energy estimate yield the claimed rate. The full singular-set density and countable closed-form extension precede min–max.

The [operator-norm geometry test](../msg/operator-norm-block-geometry27.md) independently explains why a tempting geometric shortcut was unavailable. The valid local shape norm is at most \((1+\sqrt5)y/\sqrt G\). Yet at \(N=3n\), a bounded quantum-expander child repeated in three separated center blocks, with a normal displacement \(y(E_{12}+E_{21})\otimes I_n\), has actual inertia \(\lambda_1=0,\lambda_2=4y^2,\lambda_3=1\). Choosing \(y=n^{-1/4}\) makes the operator norm vanish but the squared Hilbert–Schmidt normal distance grow as \(2\sqrt n\). A rank-\((1,2n-1,n)\) competitor has squared distance at most \(8+2y^2\). Thus the original base is not globally nearest in the whole three-block locus. The primary quantum-expander theorem was checked directly. This does not construct two small-operator-norm normal representations and therefore makes no injectivity-alone claim.

The root read all five complete source arguments and independently checked their identities, constants, physical normalizations, and scope. It read the complete [low-spectrum review](../msg/global-inertia-hardy-review27.md), [full determinant review](../msg/full-inertia-logdet-hardy-review27.md), [word-frame review](../msg/gap-independent-word-frame-review27.md), and [adaptive heat review](../msg/adaptive-inertia-charge-heat-review27.md). The geometry source records its complete eleven-display review in place. Shared development is distinguished from independent derivation checks. The full determinant review corrected only an overbroad description of preserved multiplication observables; the actual scalar, quartic, mass, and Yukawa expectations needed for its work identity were always retained. Scoped mechanical validation covers the source/review batch, status, and journal. The boundary \(\lambda_3=g\) is still present in the heat theorem. No unrestricted adjoint heat comparison, combined leading rank-defect control, every-temperature energy limit, regulator removal, or exact low-temperature law is claimed in this batch.

### Full adjoint heat

After committing the fixed-third-inertia batch at `d12776e`, the same continuation removed the spectral boundary completely. The [full adjoint theorem](../msg/full-adjoint-charge-heat27.md) proves, at the original fixed positive mass and uniformly on compact positive inverse-temperature intervals, \(-C_{m,I}\le\log(Z_a^{\rm full}/Z_s^{\rm full})\le C_{m,I}N^{3/2}\log(100N)\). Both are actual unrestricted physical multiplicity traces with every original fermion mode and the original Hamiltonian. Their \(N^{-2}\) normalized free-entropy difference consequently tends to zero. This does not assert convergence of either sequence.

The [soft-minimum Hardy theorem](../msg/soft-minimum-inertia-hardy27.md) avoids the unacceptable factor \(k\) in a growing-cluster scalar remainder. Set \(p=\lceil4\log(2N)\rceil\), \(r_a=(\lambda_a+\delta)^{-1}\), \(S=\sum_a r_a^p\), and \(F_\delta=-\log S/p\). Its logarithmic gradient is a convex combination, so \(|\nabla F_\delta|^2\le8U_\delta\), where \(U_\delta=\sum_a r_a^{p+1}/S\ge[2(\lambda_1+\delta)]^{-1}\) by power means. Split the negative Hessian pair sum into pairs within the first \(k\) indices, mixed pairs whose smaller eigenvalue is at most \(g/16\), and the rest. The first class and diagonal subtraction cost at most \((16k-8)(p+1)U_\delta\). The exact strong contraction bounds the second by \(48NU_\delta/5\). On \(\lambda_1,\delta\le g/512\), every remaining lower-index weight is at most \((16/g)16^{-p}\), so the full tail is at most \(256(p+1)d^2 16^{-p}/g\le1/g\). When \(k(p+1)\le N/2\), this gives \(\Delta F_\delta\ge18NU_\delta-1/g\).

The globally smooth positive function \(\exp[-9NF_\delta/8]\) therefore gives local inverse-inertia coefficient \(16/(81N^2)\) on the Euclidean gradient and scalar remainder \(2/(9Ng)\). A single cutoff in \(1024\lambda_1/g\) extends it to the whole region \(\lambda_{k+1}>g\), with exactly \(\int|f|^2/\lambda_1\le32T[f]/(81N)+(5000/g)\|f\|^2\). Neither coefficient has a hidden \(k\) or logarithmic loss. Internal crossings require no chosen cluster frame, because the inverse-power trace is smooth everywhere before removing \(\delta\). Compact-core closure and inverse-inertia integrability give the complete original Dirichlet domain and density through zero inertia.

The [actual adjoint Gibbs localization](../msg/adjoint-gibbs-spectral-localization27.md) supplies the missing normalization step. Its explicit invariant trial is \(\sqrt{2N\omega/d}\,\phi_\omega\Omega_F\otimes X_1\). The exact energy is \((9d+2)(\omega+m^2/\omega)/4+(9d+4)/\omega^2\): the extra quartic contribution follows because precisely sixteen of the seventy-two ordered nonzero commutator pairs involve the weighted first matrix. At \(\omega=2\), spectral Jensen gives the needed \(e^{-O(N^2)}\) lower trace, while the ambient oscillator gives the matching free-entropy upper scale. Convex temperature secants and the original coercivity estimate prove \(\langle T\rangle_{\rho_a}\le C_TN^2\) for the actual unrestricted adjoint Gibbs state, without importing a singlet-state bound.

The full inverse-trace Hardy theorem now gives \(\Pr_{\rho_a}(\lambda_{k+1}<2g)\le2C_TN^2g/[(11-6\sqrt2)(k+1)]\). A sine/cosine partition in \(\lambda_{k+1}/g\) has actual IMS work at most \(4\pi^2/(Ng)\) on its transition band. The two cutoffs enter the exact good and bad Dirichlet form domains by approximation with \((\chi-\eta)_+\), so no regularity of their spectral boundaries is assumed. Entropy localization yields \(\log Z_a-\beta W\le h(q)+(1-q)\log Z_{\rm good}+q\log Z_{\rm bad}\). Dirichlet monotonicity gives \(Z_{\rm bad}\le Z_a\), cancelling the complementary free entropy against the same original denominator. A retained Gibbs mass of one half suffices. Taking \(g=a_{m,I}(k+1)/N^2\) gives \(\log(Z_a/Z_{\rm good})\le C_{m,I}(1+N/(k+1))\).

Choose \(k=\lfloor N/[2(p+1)]\rfloor\), so \(g^{-1}=O_{m,I}(N\log N)\) and the actual localization cost is \(O_{m,I}(\log N)\). The previously audited adaptive isometry uses no third-eigenvalue information beyond its Hardy input. Repeating its explicit allowances with the new uniform inequality gives \(\eta\le e+C(1+e^{-1})\log N/N+O_{m,I}(N^{-2})\) and \(c\le\eta B_N+C_I(1+e^{-1})\log N(1+g^{-1})\), uniformly in \(k,g,N\). With \(e=\log(100N)/\sqrt N\), the full form and heat cost is \(O_{m,I}(N^{3/2}\log N)\). Adding the actual same-temperature localization proves the unrestricted upper comparison; this is a uniform preasymptotic calculation, not extrapolation of a fixed-gap theorem.

The reverse map is particularly direct. Send a full singlet vector to nine adjoint copies by \((Jf)_I=(X_I/r_X)\otimes f\). The coefficient is the real unit vector \(x/|x|\) in \(D=9d\) dimensions, so \(J^*J=I\), \(J^*\partial J=0\), and its complete squared derivative is \((D-1)/r_X^2\). Ordinary vector-valued Hardy gives \(T[Jf]\le(1+\alpha_N)T[f]\), \(\alpha_N=4(D-1)/(D-2)^2=O(N^{-2})\), without a product-rule parameter. All multiplication forms are preserved; capacity and shifted-form closure include the origin. Min–max gives \(Z_s(\beta)\le9e^{u\alpha_NB_N}Z_a(u)\), \(u=\beta/(1+\alpha_N)\). The now-proved actual adjoint energy bound returns the original \(\beta\) at uniformly bounded cost. This establishes the lower bound \(-C_{m,I}\), including every \(N\ge2\).

The root read the complete twenty-two-display soft-minimum source and sixteen-display actual localization source, independently recomputed their constants and domain steps, and read their sole complete [Hardy review](../msg/soft-minimum-inertia-hardy-review27.md) and [localization review](../msg/adjoint-gibbs-spectral-localization-review27.md). It wrote and checked the eighteen-display unrestricted proof. The existing geometric collaborator and its same focused reviewer then audited that entire source and all new inputs; the [sole consolidated full review](../msg/full-adjoint-charge-heat-review27.md) passes. An additional existing collaborator independently checked the short reverse-map mechanism. No mathematical correction was required, and shared development is explicitly distinguished from independent verification. Scoped validation covers these six source/review files and the canonical status and journal.

The theorem controls the single external adjoint representation. It does not replace the actual representation mixture in the complete rank-defect comparison, sign its combined leading interaction and entropy contribution, or establish a rank-pressure limit. The every-temperature energy condition remains stronger than pressure convergence at differentiability points. The constants are not uniform in mass, and no regulator-removal limit or exact \(14/5\) law is inferred. These original objectives remain active and unresolved.

### Physical charge test

The preceding continuation committed the unrestricted adjoint comparison at `f014de3`. This continuation reread the complete entry and problem and checked the clean worktree. Its target was the actual degree-\(O(N)\) representation family left in the complete rank defect. Three bounded investigations tested an exact Gauss subtraction in the charge frame, nonnegative full-fermion path weights, and the use of the new adjoint heat ratio to control weighted kinetic stress.

The [charged-form calculation](../msg/charged-inertia-form28.md) first retains the full orbital identity. Removing an external representation changes the vertical kinetic square from the total fermion-plus-external charge to the fermion charge alone. The signed difference contains both the negative external square and the mixed fermion–external contraction against the actual inverse inertia. Covariance annihilates the frame's normal derivative on every gauge-orbit direction, so the remaining positive normal derivative is horizontal. Neither global carrier isotropy nor Gauss alone removes its cost or the mixed contraction.

The stronger polarized test is an actual BFSS form obstruction. For sufficiently large odd ranks put \(n=N\), \(q=n-1\), and take \(E=\operatorname{Sym}^n\mathbb C^n\), with highest weight \((n-1,-1,\ldots,-1)\), adjoint degree \(q\), and Casimir \(2nq\). The conjugate coherent line occurs in \(\bigwedge^q\mathfrak{sl}_n\), using one of the original eight complex fermion species. If \(P=pp^*\) is a rank-one projector, its normalized product with the external coherent line is phase independent and defines a globally smooth equivariant vector \(v(P)\). Its Berry scalar vanishes and \(\|dv\|^2=n\|dP\|_{\rm HS}^2\). The opposite weights are essential: two identical highest-weight lines would not cancel the residual circle charge.

Choose \(P\) as the isolated eigenprojection of the actual ninth matrix, with fixed spectral gap. In its spectral slice, the other eight matrices have exactly \(16q\) real cross-block coordinates, with total radius \(\rho\). For a real invariant amplitude \(\phi\), the scalar-gradient terms cancel identically in the difference between the kinetic forms of \(\phi v\) and \(\phi Wv\), for every external-only covariant pointwise isometry \(W\) into scalar labels. The normalized residual-circle generator has external weight squared \(nq\), orbit tangent norm squared \((n/q)\rho^2\), and zero derivative on \(v(P)\). The target gradient therefore has squared norm at least \(q^2/\rho^2\). The exact original-coordinate projection identity \(\sum_\alpha\|\partial_\alpha P\|^2=2\sum_{j=1}^q(a-\lambda_j)^{-2}\) bounds the entire source orientation kinetic energy by \(O(n)\). Thus the full signed energy increase is at least \(q^2\langle\rho^{-2}\rangle/(2n)-O(n)\), including all horizontal cross terms.

The scalar construction uses centered Gaussian amplitudes of coordinate width \(O(n^{-1/2})\) for the nine internal traceless blocks, with smooth invariant operator-norm cutoffs, fixed scalar bumps for their centers, and a radial Gaussian of width \(1/n\) in the \(16q\) cross directions, cut to \(\rho\asymp n^{-1/2}\). A log-trace-exponential spectral norm approximation has rank-uniform first derivative and supplies smooth caps. Elementary Gaussian net bounds retain a fixed positive norm under these caps. The spectral-coordinate Jacobian is exactly \(c_n\det((n/q)aI-C_9)^2\); multiplication by its inverse square root gives exact normalization against the original Euclidean measure. The inverse coordinate differential has bounded operator norm, not a dimension-dependent Hilbert–Schmidt bound, while the squared logarithmic Jacobian gradient is \(O(n^2)\). These facts give \(T[\phi]=O(n^2)\). Uniform matrix operator norms also give the original quartic, scalar-mass, and absolute Yukawa means of order \(n^2\). The resulting physical external-multiplicity input has energy \(O(n^2)\), whereas every such pointwise isometry pays at least \(cn^2\). An output outside the target form domain has infinite cost. Positive-inertia core approximation is handled without asserting that extension across a null set automatically preserves the form domain.

This representation is compatible with the actual one-color boundary, including its continuous relative center: \(n\) bosons in one fundamental species give \(\operatorname{Sym}^n V\), and a filled antifundamental fermion species supplies \(\det V^{-1}\). Its occupation and logarithmic carrier dimension are both \(O(n)\). This support statement gives no lower Gibbs probability for the localized test. The theorem rules out a vanishing relative form allowance plus an \(o(n^2)\) scalar allowance for all energy-density-bounded inputs through this class of multiplication-preserving maps. It does not rule out a comparison using actual Gibbs weights, nonlocal maps, changes of multiplication expectations, or cancellations in the complete rank defect.

The separate [physical path calculation](../msg/physical-character-positivity28.md) tests the positivity route directly in the prescribed BFSS Clifford family. A real antiunitary fixing all Majoranas reverses Yukawa; combined with coordinate parity it commutes with the full regulated Hamiltonian and gauge action. Hence the integrated twisted character is real and opposite paths have conjugate full-spin weights. This symmetry supplies no positivity. At rank two, nine spatial Yukawa pulses with color axes \(1,2,3,1,2,3,1,2,3\) give normalized spin trace \(\operatorname{Im}z(t,\ldots,t)=(5/2)t^9+O(t^{11})\) in the explicitly recorded gamma convention. A squarefree polynomial calculation reduces that exact coefficient to nine traces of \(3\times3\) integer matrices.

The same path test excludes elementary parity-pair positivity. Give each pulse area \(\log2\), let \(O\) be the resulting \(48\times48\) complex orthogonal one-particle matrix, and repeat the nine-pulse spin operator twenty times. The full ordinary spin trace is exactly \(\det(iI-O^{10})\); its even power removes all lift and square-root ambiguities. The one-particle factors are Gaussian rational, so clearing denominators turns its real-part sign into an exact Gaussian-integer determinant. Two independently implemented exact calculations agree on the complete real and imaginary integers, each of 2796 digits, and their recorded hashes. The real part is strictly negative and the imaginary part is positive. Replacing the pulses by disjoint smooth bumps of the same areas gives an exact smooth closed continuum path at every fixed positive inverse temperature. Only one spatial matrix is nonzero at a time, so the quartic potential vanishes identically. Finite positive scalar action and continuity extend the strict negative real part to a set of positive bridge measure. Pairing with the opposite path leaves twice that negative real part. This is a pathwise obstruction, compatible with the previously proved integrated rank-two large-mass positivity; it does not decide integrated character positivity or the charged heat inequality.

The [adjoint transfer calculation](../msg/adjoint-transfer-stress28.md) identifies an exact new original-Gibbs quantity. For \(A_I=P_0X_I^2\), matrix completeness gives \(\Delta A_I=0\) and \(\|DA_I\|_{\rm HS}^2=2(N^2-4)\operatorname{Tr}X_I^2/N\). The singlet-weighted transfer through the actual adjoint spectrum consequently has first moment \(Q_{1,I}=(N^2-4)\langle\operatorname{Tr}X_I^2\rangle/N^2=O(N)\) and second moment \(Q_{2,I}=N^{-2}\langle p_I(DA_I)^*(DA_I)p_I\rangle\). The exact coefficient identity for the projected cubic derivative decomposes the positive stress into \((3N/4)\sum_IQ_{2,I}\), a nonnegative angular term, and a radial term already bounded by \(O(N^2)\). The established weighted derivative moment justifies every unbounded insertion by cutoff and closedness; no charged Gibbs weight or formal unbounded trace cyclicity is used.

For bounded insertions, the new heat ratio controls only the transfer Laplace transform on \([0,\beta]\). Jensen gives a lower first-work bound, and large positive transfer is suppressed inside that interval. A self-adjoint norm-one insertion between two identical two-level Hamiltonians has equal heat traces, bounded masses and first moments in both orientations, but an unbounded second transfer moment. Thus those data alone cannot deliver the missing stress order. This finite spectral example is not a BFSS counterexample. Additional BFSS transfer structure or a signed cancellation with the quartic-force term remains possible.

The root read every paragraph and all numbered displays of the three completed sources, independently reconstructed the polarized-line and packet proof, and read the complete [charged-form review](../msg/charged-inertia-form-review28.md), [physical-character review](../msg/physical-character-positivity-review28.md), and [transfer-stress review](../msg/adjoint-transfer-stress-review28.md). The existing rank-pressure collaborator separately read the complete packet and domain argument. Each sole consolidated review discloses its shared development before full-file verification. No mathematical correction remained. An inline-math escaping error in the first charged-form draft was repaired before its final review and hash. The root independently executed the durable [Gaussian-integer certificate](../msg/physical-character-positivity-certificate28.py) with `uv run --with sympy python`; its coefficient, Clifford identities, integer signs, digit counts, and full hashes all passed. Scoped mechanical validation covers the six proof/review documents and the two canonical records; the executed script matches its displayed source code exactly.

The complete original rank-energy sequence, regulator-removal limit, and exact low-temperature law remain unproved. The results change the next task: an unrestricted growing-charge thermal comparison cannot follow from a uniform extension of these pointwise frames, and neither raw nor parity-paired path positivity can supply it. The actual Gibbs charge–inertia correlation or the retained combined leading rank defect needs a new estimate.

### Coordinate and oscillator transfer

The preceding continuation committed the physical charge, path-sign, and stress tests at commit 007767d. This continuation reread the complete entry and problem and checked the clean worktree. It tested maps that change the bosonic coordinates or act nonlocally at the same rank, so the previous multiplication-preserving pointwise obstruction does not apply. The two resulting constructions have different remaining gaps.

The [radial transfer theorem](../msg/radial-charge-transfer29.md) concerns a prescribed injective rank-one plus rank-\(n-1\) true orthogonal normal tube. Its block base has only one traceless stabilizer direction, and all other original orbit inertias are at least a fixed \(g>0\). The source radius is \(r_0\le\sqrt g/256\); injectivity on the larger radius \(2r_0\) domain is an explicit assumption. The source is its ordinary Dirichlet restriction. No matrix-norm cap or actual source-moment hypothesis is imposed.

The true normal fiber has dimension \(D=16(n-1)\). Flatten its exact Jacobian \(J=\det(I-S_Y)\), and then use the radial half-density \(v=r^{(D-1)/2}J^{1/2}\psi\). Translation \(r\mapsto r+a\), \(a=n^{-1/4}\), preserves its radial derivative and decreases both the angular and positive centrifugal terms. The metric-compatible normal connection preserves radius and commutes with this translation. The two inverse tangent metrics differ by \(O_g(a)\) directly, without replacing them by two separate fixed ellipticity constants. The literal single-matrix spectral slice lacks this contraction because its cross-block phase metric is anisotropic; the proof therefore uses the complete orthogonal normal geometry.

The vertical Jacobian potential is bounded in absolute value by \(C_gn\), using minimality and \(\operatorname{Tr}S_Z^2\le4n|Z|^2/g\). Its complete horizontal logarithmic gradient has squared norm at most \(C_gn^2\). The latter follows from the exact Schur determinant \(\det(\Gamma-O_Y^*O_Y)/\det\Gamma\), the earlier row–column trace-gradient contraction, and the retained normal-parallel drift. In the moving block frame, the two cross-orbit drift terms cancel and the remaining block derivative is bounded as one functional. No base matrix norm or tangent-dimension factor is introduced. The resulting complete kinetic comparison is \(T[U_a\psi]\le[1+C_g(a+\eta)]T[\psi]+C_g(1+\eta^{-1})n\|\psi\|^2\).

Normality also cancels the linear mixed inertia term exactly: for the normalized relative-center generator \(t\), \(L_B^*L_Yt=0\). The weak diagonal is \((n/(n-1))|Y|^2\), its mixed block is \(O(|Y|^2)\), and the remaining block retains its fixed gap. The target consequently has \(\mathcal I\ge a^2I/2\). The coordinate displacement has Hilbert–Schmidt length exactly \(a\). Pointwise Young inequalities control its original quartic change by \(3aV+10anR^2+3na^3\), its mass change by \(O_m(anR^2+an)\), and its complete signed Yukawa change by \(O(an^{3/2})\). Original ambient coercivity then gives the all-input form comparison with relative allowance \(O_{m,g}(n^{-1/4})\) and scalar allowance \(O_{m,g}(n^{7/4})\). Capacity at \(Y=0\), the translated zero trace at \(r=a\), and closed-form extension retain the full source domain.

The sampled gap-independent word frame extends to every \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le B_*n\). Normal insertions in different tensor slots are orthogonal even on entangled inputs. The exact Lie rotation costs the actual Casimir \(C_E\le2s(n+s-1)\), while its tiny sampled polar residual costs only \(s^2\) times that residual. This gives the complete operator row \(Q_E\le C_{B_*}n^2\log(100n)/h\), without an extra logarithm of the gap or cap. It includes the entire carrier \(\operatorname{Sym}^n\mathbb C^n\) from the previous obstruction, not just one coherent line.

On the translated image take \(h=a^2/4\). A quadratic partition in \(\log_2(1+R^2/n)\) gives a cap-free direct-sum frame. Its shell label count has logarithm \(O(n(\log n+j))\); a nonnegative diagonal label energy has heat trace at most one on the required inverse-temperature interval and pointwise mean at most \(C(n\log n+R^2)\). Original mass coercivity pays this allowance. The complete isometric map into singlet copies therefore has relative form error \(O(n^{-1/4}\sqrt{\log n})\) and scalar error \(O(n^{7/4}\sqrt{\log n})\). The global variational eigenvalue principle gives the trace comparison at the explicitly retained inverse temperature \(\beta/(1+\alpha_n)\). The established original full-singlet energy bound restores the same \(\beta\), proving \(\log[Z_E^-(\beta)/Z_s^{\rm full}(\beta)]\le Cn^{7/4}\sqrt{\log(100n)}=o(n^2)\). No carrier division occurs in the numerator. This is a local full-Hamiltonian heat theorem, not a statement that the original Gibbs state is supported in such a tube.

The separate [creation polar screen](../msg/creation-polar-screen29.md) is global in the same-rank physical Hilbert space and has no source kernel. Four binary-tree shift matrices and one traceless root projector provide a complex algebraic witness at which homogeneous matrix words of degree at most \(2\lfloor\log_2n\rfloor+1\) span \(\mathfrak{sl}_n\). Tensoring \(q\) times and selecting independent values gives exactly \(J=\dim E\) homogeneous \(E^*\)-valued rows. Their determinant is a nonzero Bargmann polynomial. The corresponding creation row is therefore injective on each finite bosonic number block.

On number block \(\ell\), let \(G_\ell=\mathsf T_\ell^*\mathsf T_\ell>0\), and define \(U_\ell=\mathsf T_\ell G_\ell^{-1/2}\). Their orthogonal direct sum is a bounded full isometry; no uniform inverse-Gram estimate or unproved global polar domain is used. If the row degrees are \(d_j\) and \(D=\max_jd_j\le q(2\lfloor\log_2n\rfloor+1)\), assign ancillary energy \(m(D-d_j)\). The exact identity is \((H_s^0+A_{\rm anc})U=U(H_E^0+mD)\), retaining the original complete fermion fiber. For \(q=O(n)\) the quadratic-energy allowance is \(O(n\log n)\).

For any finite-oscillator actual sector state \(\rho\), retain the signed original interaction \(\Delta\mathcal V=U^*(V+F)U-(V+F)\), including both Gram inverse factors and every cross-block matrix element. Isometry and partial trace give the exact thermal accounting. Since \(J=d_E\), the conditional label entropy cancels the carrier logarithm already present in the complete rank comparison:
\[
\log\frac{Z_E}{d_EZ_s}-D(\rho\Vert\Gamma_E)
\le\beta mD+\beta\operatorname{Tr}\rho\,\Delta\mathcal V.
\]
No assumption that the actual corner state is its sector Gibbs state enters this inequality. Averaging or removing the finite oscillator restriction still requires the separately stated interaction-form integrability and an upper bound on its signed mean.

The scalar CCR derivative shortcut fails within this actual construction class. At rank two use three linear adjoint rows \(P_j=Z_j\), of degree one. The exact Gram is \(G_{ab}=3\delta_{ab}+\sum_j a_{jb}^\dagger a_{ja}\), while the polynomial derivative row is \(3I\). Couple one bosonic adjoint and the external adjoint antisymmetrically through the invariant epsilon tensor to the even adjoint \(\Lambda^2\mathrm{ad}\) of one original fermion species. This is a normalized physical even input. The normal-ordered carrier term is the color/external swap with eigenvalue \(-1\), so its Gram expectation is two while the derivative expectation is three. This excludes the direct scalar coefficient, not a larger useful matrix estimate and not the particular map's interacting comparison.

The root read every paragraph and all 28 displays of the radial source and all 14 displays of the creation source. It independently checked the cap-free trace-gradient adaptation, direct metric comparison, weak/strong inertia cancellation, complete tensor-frame row, shell energies, and the changed-temperature min–max step. It also checked the tree witness, number-block polar domain, exact carrier cancellation against the complete rank comparison, and physical CCR normalization. The sole consolidated [radial review](../msg/radial-charge-transfer-review29.md) and [creation review](../msg/creation-polar-screen-review29.md) were both read in full and passed without mathematical correction. Each discloses its shared development before complete verification. Final source provenance and reviewed hashes were checked. Scoped mechanical validation covers the four source/review files and the two canonical records; it checks document integrity, not the original thermal conjecture.

The original objectives remain unresolved. The radial theorem still needs actual-state localization, an adequate global cover or another treatment of further weak child directions, and control of the relevant representation mixture. The global creation map instead needs the original signed interaction transport. Neither construction presently closes the leading rank defect, proves every-temperature planar energy convergence, removes the prescribed scalar regulator, or establishes the exact \(14/5\) law.

### Growing charge energy and one weak heat

The preceding continuation committed the radial and creation constructions at deb7917. This continuation reread the full entry and problem and checked the clean tracked worktree. It developed two complementary results for growing external charge: actual interacting Gibbs energy control and a full-Hamiltonian heat comparison on the entire fixed-threshold one-weak-inertia region. The original rank, mass-removal, and low-temperature objectives remain open.

The [Gibbs energy source](../msg/growing-charge-gibbs-energy30.md) improves the original quartic oscillator estimate on the full bosonic Fock space, with arbitrary original fermion and external coefficients. In trace-orthonormal convention, the current of one canonical flavor mode has Casimir at most \(2Q(n-1+Q)\). Complex flavor polarization bounds the mixed number-preserving row \(B_c=a_I^\dagger T_ca_J\). The pair annihilator \(A_c=f_{abc}a_{Ia}a_{Jb}\) satisfies the exact identity
\[
\sum_cA_c^\dagger A_c
=\sum_cB_c^\dagger B_c-2nQ_J-\sum_cJ_{I,c}J_{J,c}.
\]
Normal ordering and Jacobi fix every sign. Positivity of the sum of the two commuting currents controls the last term. The pair commutator contributes \(2n(Q_I+Q_J+n^2-1)\). Summing all 72 ordered spatial pairs yields the form bound
\[
V\le1000\omega^{-2}(n^2+Q^2/n)
\quad\text{on }D(Q).
\]
Finite-number approximation extends it by closedness; the quartic multiplier is not assumed to preserve number cutoffs.

The previously proved binary-tree word construction supplies a nonzero physical covariant of degree \(\ell\le q s_n\), where \(s_n=2\lfloor\log_2n\rfloor+1\), for every \(E^*\subset\mathrm{ad}^{\otimes q}\). Pair its oscillator copy of \(E^*\) with the external \(E\), and retain the original invariant fermion vacuum. Its Yukawa mean vanishes by parity. The new quartic bound gives one normalized physical trial of mean \(C_m(n^2+qs_n+q^2s_n^2/n)\); no Gram conditioning or carrier dimension enters that energy. The type-A occurrence theorem of Berenstein and Zelevinsky, independently checked in their original Theorem 6, also puts every charge with \(q\le8(n-1)\) into the eight original exterior fermion species. This gives the separate Gaussian trial mean \(9(n^2-1)(\omega+m^2/\omega)/4+9(n^2-1)/\omega^2\), without bosonic excitation.

The actual original Yukawa bound gives \(|F|\le M/2+32(n^2-1)/m^2\) and \(H+32(n^2-1)/m^2\ge T+V+M/2\). An ambient oscillator upper heat bound pays \(\log\dim E\le q\log(n^2-1)\); spectral Jensen in the single physical trial gives the lower bound. Convex secants on nearby positive temperatures then prove
\[
\operatorname{Tr}\rho_E(T+V+M+|F|)
\le C_{m,I}(n^2+qs_n+q^2s_n^2/n).
\]
In particular, the bound is \(O_{B,m,I}(n^2)\) for all \(q\le Bn\), and even for \(qs_n\le Cn^{3/2}\). It concerns the actual full interacting charged multiplicity Gibbs trace, with no carrier factor in its definition.

The quantitative formula also treats a representation law with \(\sum_Ep_Eq_E^2\le Kn^2\). Cauchy–Schwarz and \(ns_n^2=O(n^2)\) give an averaged positive energy \(O_{K,m,I}(n^2)\). The established actual fixed-\(k\) color-deletion law has precisely the required second moment: its integral length \(\ell(\lambda)\) bounds an adjoint occurrence degree, and \(\sum p_\lambda\ell(\lambda)^2=O(k^2(n+k)^2)\). Thus the unpinned canonical rank-\(n\) sector Gibbs references, weighted by that actual law at the original mass and temperature, obey the averaged bound without a charge cutoff. These references are not the actual conditional corner states. The complete-inertia Hardy inequality further yields actual charged localization at \(g_{n,j}=a_{B,m,I}(j+1)/n^2\), with logarithmic full-to-Dirichlet trace cost \(O_{B,m,I}(1+n/(j+1))\).

The [one-weak heat source](../msg/high-charge-one-weak-heat30.md) removes the prescribed rank-one-tube restriction from the previous growing-charge radial theorem. Work on the whole region \(\mathcal D_g=\{\lambda_2>g\}\), with \(g>0\) fixed. Take \(K=N^{2/3}\), \(h=2^{-40}g/K\), and radial displacement \(a=N^{-1/12}\). Where \(\lambda_1<2h\), the lowest inertia eigenspace is a smooth real line. For a unit Hermitian representative \(t\), its sign-independent operator norm \(M=\|t\|_{\rm op}\) has squared gradient \(O(N/g)\). Three invariant cutoffs separate \(\lambda_1>h\), the low branch with \(M<2/\sqrt K\), and the low branch with \(M>1/\sqrt K\). Their complete physical IMS cost is \(O_g(K)\).

In the delocalized branch, retaining \(M\) in \(|\nabla\lambda_1|^2\le16M^2\lambda_1\) strengthens the low-logarithm Hardy argument. It gives \(T\ge81NK/(128\lambda_1)\), hence a Dirichlet floor \(cNK^2/g\). The ambient oscillator comparison makes this branch exponentially small relative to the original singlet heat trace: its logarithmic ratio is at most \(-c_{g,I}N^{7/3}+C_{m,I,B}N^2\). This uses no charged-Gibbs mean assumption.

In the localized branch, the residual \(t^2-(\operatorname{Tr}t^3)t-I/N\) has squared norm at most \(4M^2\lambda_1/g\). The total squared error when rounding all eigenvalues to its two roots is at most \(64\lambda_1/g\), without an extra factor \(N\). The resulting two blocks satisfy \(pq/N\le16K\). Their cross gap produces a nearby reducible tuple, and projector rounding proves that the globally nearest two-block tuple has the same unordered ranks. The existing global tube theorem therefore supplies a canonical true normal representation \(X=B+Y\), with a fixed larger injective tube, no ordered block choice, and all noncentral base inertias at least \(g/2\).

Keeping \(D=16pq\) and the cross-resolvent trace explicit extends the complete radial calculation to those ranks. The vertical Jacobian potential is \(O_g(NK)\), and the squared horizontal logarithmic derivative is \(O_g(N^2K)\), with all moving-normal terms retained. Translation \(r\mapsto r+a\) contracts the vertical kinetic form and changes the complete kinetic form by relative \(O_g(a+\eta)\) plus scalar \(O_g((1+\eta^{-1})NK)\). Normality cancels the linear mixed inertia term exactly, so the target has actual inertia above \(a^2/(32K)\). The original quartic, mass, and signed Yukawa changes remain controlled by the same Hilbert–Schmidt displacement bounds as before.

The complete degree-\(BN\) carrier frame has derivative row \(O_B(N^2\log N/\gamma)\) on an actual inertia gap \(\gamma\). On the translated tube choose \(\gamma=a^2/(64K)\), \(\eta=a\), and the frame Young parameter \(a\sqrt{\log N}\). All kinetic, original-interaction, and countable-label allowances fit relative \(O(N^{-1/12}\sqrt{\log N})\) and scalar \(O(N^{23/12}\sqrt{\log N})\). Ordinary Dirichlet closure, zero capacity of the normal origin, and the larger injective tube justify the maps on the complete source form domain. The label Hamiltonian retains every label multiplicity and has heat trace at most one. Variational eigenvalue comparison followed by the original singlet energy bound restores the exact inverse temperature. Applying IMS first into the three original Dirichlet spaces proves
\[
\log\frac{Z_E^{\{\lambda_2>g\}}(\beta)}{Z_s^{\rm full}(\beta)}
\le C_{m,g,I,B}N^{23/12}\sqrt{\log(100N)}
=o(N^2).
\]
The external carrier is not divided out; all original fermions, physical coefficients, and multiplication terms remain.

The fixed-\(g\) comparison also controls the actual representation mixture without a hard charge cutoff. For any law with \(\sum p_Eq_E^2\le CN^2\), apply the theorem on \(q_E\le BN\). On the complementary charge tail, the ambient oscillator upper bound and physical singlet trial give \([\log(Z_E^{\mathcal D_g}/Z_s)]_+\le C_{m,I}N^2+q_E\log(N^2-1)\). The weighted normalized cost is consequently at most
\[
C_{B,m,g,I}N^{-1/12}\sqrt{\log N}
+\frac{C_{m,I}}{B^2}
+\frac{C\log N}{BN}.
\]
Taking \(N\to\infty\) and then \(B\to\infty\) makes it vanish. This applies to the exact fixed-color-deletion law through the same occurrence-degree moment. The Dirichlet boundary remains; no conditional corner state is replaced by a Gibbs reference.

The available localization and transport scales still do not match. Setting the localization index to one only gives \(g\asymp N^{-2}\), whereas the current tube must have \(a^2\ll g\), and its retained physical frame allowance contains \(NK\log N/a^2\). At that threshold even \(K\ge1\) prevents this allowance from being subquadratic. Keeping the existing bounds explicit more generally requires both \(K^2/g\gtrsim N\) for bad-branch suppression and \(K\log N\ll Na^2\ll Ng\) for tube screening. This budget therefore needs \(Ng\gg(\log N)^2\). This is a limitation of these retained upper bounds, not a lower bound on actual heat cost. Increasing the localization index introduces multiple weak directions and does not make the present theorem applicable.

The separate bounded creation-polar probe obtained no actual interaction estimate. Its exact coordinate compressions retain inverse-Gram factors, and compressed coordinate squares include leakage through the complement of the image. A scalar fixed-color number shift has a useful subquadratic interaction diagnostic on invariant inputs, but does not remove the carrier or produce singlet support. No full-map conclusion or new obstruction was inferred from that diagnostic.

The independent strategic synthesis verified the charge-tail argument and the retained-budget mismatch. It proposed one bounded next test: whether the actual relative Dirichlet localization \(\log[Z_E^{\rm full}/Z_E^{\{\lambda_2>N^{-1/2}\}}]=o_B(N^2)\) can hold uniformly for \(q\le BN\). This intermediate threshold lies inside the prospective necessary window, but a positive result would still require an explicit audit of all shrinking-gap geometry constants. The current kinetic-moment Markov estimate does not prove this localization. A genuinely multiweak transfer or another actual-state localization mechanism remains the alternative.

The root read every paragraph and all 24 displays of the energy source, all 33 displays of the one-weak source, and their final corollaries. It checked the current and Jacobi normalization, physical trial, actual charge-moment application, rank-adapted rounding, growing-block geometry, complete carrier row, and Dirichlet min–max assembly. It also read the sole complete [energy review](../msg/growing-charge-gibbs-energy-review30.md) and [one-weak review](../msg/high-charge-one-weak-heat-review30.md) in full. Both passed without mathematical correction; shared development and final-delta checks are disclosed. An early energy-draft inline escaping error was repaired before full review. The final source hashes match those recorded in the reviews. Scoped validation covers both source/review pairs and the two canonical records, checking document integrity rather than the original thermal conjecture. No original completion-audit verdict changes.

### Shrinking gap and localization probe

The preceding continuation committed its two growing-charge results at e31b6ff. This continuation reread the complete entry and problem, verified the clean worktree, and separated the proposed intermediate-threshold test into geometric transport and actual-state localization. The first now has a complete proof. The second returned no estimate. A separate bounded Gaussian-displacement probe identified a possible global construction and its remaining kinetic and probability requirements.

The [shrinking-gap theorem](../msg/shrinking-gap-charge-heat31.md) proves
\[
\log\frac{Z_E^{\{\lambda_2>N^{-1/2}\}}(\beta)}
{Z_s^{\rm full}(\beta)}
\le C_{m,I,B}N^{47/24}\sqrt{\log(100N)}
=o(N^2)
\]
uniformly for \(E\subset\mathrm{ad}^{\otimes q}\), \(q\le BN\), at fixed positive mass and on compact positive inverse-temperature intervals. Its numerator is the ordinary Dirichlet charged multiplicity trace, and its denominator is the original same-rank, same-mass, same-temperature full-singlet trace. The actual charge-law second-moment corollary also holds at this threshold, without a hard charge cutoff.

The proof explicitly audits every inverse-gap factor, instead of substituting a shrinking value into the preceding fixed-gap constants. On the canonical unordered two-block normal tube, with strong base gap \(G=g/2\), normal dimension \(D=16pq\), and \(pq/N\le16K\), the shape contraction gives \(|\Delta_Y\log J|\le4ND/[G(1-s_0)^2]\). Minimality gives \(|\nabla_Y\log J|^2\le16N^2|Y|^2/[G^2(1-s_0)^2]\). Since \(|Y|^2<G/128^2\), the physical Jacobian potential is \(O(NK/g)\). The free trace-gradient contraction and exact moving-normal drift give
\[
|\nabla^h\log J|
\le\left(36+\frac{96|Y|^2}{G}\right)
\sqrt{N\operatorname{Tr}\Gamma^{-1}}
\le37\sqrt{N\operatorname{Tr}\Gamma^{-1}},
\]
so its squared row is \(O(N^2K/g)\). The potentially additional inverse gap is paired with the small normal radius. Comparing the two inverse tangent metrics directly gives relative cost \(O(a/\sqrt g)\). The complete radial kinetic inequality is therefore
\[
T[U_a\psi]\le[1+C(a/\sqrt g+\eta)]T[\psi]
+C(1+\eta^{-1})\frac{NK}{g}\|\psi\|^2.
\]
All original multiplication estimates have constants independent of \(g\).

Take \(g=N^{-1/2}\), \(K=N^{1/3}\), \(a=N^{-7/24}\), and \(\eta=N^{-1/24}\). The radial shift fits the shrinking tube because \(a/\sqrt g=N^{-1/24}\to0\). The delocalized branch has kinetic floor \(cNK^2/g=cN^{13/6}\), which dominates the ambient \(O(N^2)\) heat exponent. The localized branch has actual target inertia above \(a^2/(32K)\). With frame threshold \(h_{\rm t}=a^2/(64K)=N^{-11/12}/64\), its physical frame row is \(O(N^{23/12}\log N)\). The frame Young parameter \(N^{-1/24}\sqrt{\log N}\) gives the claimed \(N^{47/24}\sqrt{\log N}\) allowance. The geometric Young term is \(N^{15/8}\), and the three-branch IMS cost is \(N^{5/6}\). Explicit polynomial thresholds keep the complete ancillary label cost at \(O(N\log N+R^2)\). Form closure at each fixed rank, the original singlet energy bound, and isometric min–max complete the same-temperature comparison. No uniform boundary-regularity assertion is needed.

The actual-localization probe checked why the new positive energy bound does not supply the required Gibbs weight. An elementary physical packet makes this limitation precise. At \(N\ge4\), split a fixed color space into blocks \((N-2,1,1)\), and decompose the nine original matrices orthogonally as \(X=D+Y\), with \(D\) block diagonal and \(Y\) entirely cross block. The real cross dimension is \(d_Y=36N-54\). Every traceless block-scalar generator commutes with \(D\); the two-dimensional plane of these generators and \(\|\operatorname{ad}_t\|\le2\) give \(\lambda_2(\mathcal I_X)\le4|Y|^2\). Use a normalized amplitude \(e^{-N|D|^2/2}\) in the diagonal coordinates and \(c_r(1-|Y|^2/r^2)_+\) in the cross coordinates. Direct radial integration gives
\[
T_D=\frac94[(N-2)^2+1],\qquad
T_Y=\frac{d_Y(d_Y+4)}{4Nr^2}.
\]
Set \(r^2=g/8\). The packet is supported in \(\lambda_2\le g/2\), while its kinetic mean is \(O(N^2+N/g)\). The diagonal Gaussian quartic mean is \(9(N-2)[(N-2)^2-1]/N=O(N^2)\). The bound \(V(D+Y)\le C V(D)+CN|D|^2|Y|^2+CN|Y|^4\), the mass form, and the original Yukawa norm estimate give positive multiplication means \(O_m(N^2)\) for \(g\le1\).

This packet can be made an actual physical singlet without adding energy. If \(f\) is its normalized scalar amplitude, put \(\bar f(X)=[\int_{SU(N)}|f(UXU^*)|^2\,dU]^{1/2}\), and tensor with the original invariant fermion vacuum. Differentiation followed by Cauchy–Schwarz gives \(T[\bar f]\le T[f]\). Gauge-invariant scalar multiplication means and the invariant support are preserved; the absolute Yukawa mean is bounded by the same radius estimate. The strict spectral support margin permits invariant compact form approximation. At \(g=N^{-1/2}\), this is a physical singlet with all positive means \(O_m(N^2)\) and bad-event probability one. At \(g\le1/N\), the same family also shows that any universal inequality \(T\ge c_N/\lambda_2\) can have at most \(c_N=O(N)\). This limits energy-only reasoning; it does not bound the probability of the packet in the actual Gibbs state.

The denominator-preserving binary entropy argument still yields
\[
(1-p)\log\frac{Z_E^{\rm full}}{Z_E^{\{\lambda_2>g\}}}
\le h(p)+\beta\langle W_{\rm IMS}\rangle,
\qquad
\langle W_{\rm IMS}\rangle\le\frac C{Ng}.
\]
At \(g=N^{-1/2}\), the IMS allowance is small, but neither the existing moments nor this packet calculation supplies a lower bound on the actual good weight \(1-p\). The direct ambient upper trace and single physical trial only give an \(O(N^2)\) logarithmic quotient. The bounded probe therefore stopped without a Gibbs-localization claim.

The independent Gaussian probe instead starts with nine centered traceless Gaussian matrices \(Y_I\), each original coordinate of variance \(\sigma^2=\gamma/N\). For a physical coefficient-valued wavefunction \(\psi\), the map \(\Phi(Z,Y)=p_\gamma(Y)^{1/2}\psi(Z-Y)\) is an exact Hilbert-space isometry into a space invariant under simultaneous gauge rotation of \(Z,Y\). Before making the noise label gauge trivial, its \(Z\)-kinetic form equals the input kinetic form. Direct expansion using \(\sum_{a,b}f_{abc}f_{abe}=2N\delta_{ce}\) gives
\[
\begin{aligned}
\mathbb E_Y V(X+Y)&=V(X)+8N\gamma R_X^2+36(N^2-1)\gamma^2,\\
\mathbb E_Y M_m(X+Y)&=M_m(X)+\frac92(N^2-1)m^2\gamma,\\
\mathbb E_Y F(X+Y)&=F(X).
\end{aligned}
\]
These identities keep the signed full-Fock Yukawa multiplier. For the Gaussian label annihilator \(b_i=Y_i/(2\sigma)+\sigma\partial_{Y_i}\), one has \(b_i\Phi=-\sigma p_\gamma^{1/2}\partial_i\psi(Z-Y)\), and hence \(\langle Q_{\rm label}\rangle=2\gamma\langle T\rangle\). They show that the raw multiplication and label-number costs are compatible with a subquadratic construction. Simultaneous gauge invariance is not yet original singlet support for each fixed label.

A local gauge-section construction makes that distinction explicit. If \(h(Z)\) is a local target section, rotate a scalar noise label \(\xi\) to \(Y=h(Z)\xi h(Z)^*\), and multiply the external carrier by \(\rho_E(h(Z))^{-1}\). Its derivative contains the section connection \(\alpha_h\). Write \(L_Zt=([t,Z_I])_I\), \(\alpha_{\rm mech}=\mathcal I_Z^{-1}L_Z^*\), and \(\alpha_h=\alpha_{\rm mech}+b\), where \(b\) is horizontal. With a consistent anti-Hermitian generator convention, source Gauss law and \(L_Y=L_Z-L_X\) cancel the apparent separate noise-angular and external-charge terms. After factoring out the common Gaussian and unitary factors, the derivative becomes \(P_H^Z\nabla\psi+\alpha_{\rm mech}^*R_F\psi-b^*(L_Y^*\nabla\psi+R_E\psi)\). Its horizontal remainder cannot be dropped: a genuine section has a flat Maurer–Cartan connection, whereas the mechanical connection generally has curvature. This identity is local; a global construction must also account for chart transitions.

The existing covariant word isometry provides a different global realization on positive-inertia regions: apply its external-carrier version and its bosonic second quantization to the noise Fock label. It preserves label number, but its orthogonal normal derivative retains an allowance proportional to \((\log N/\gamma)\langle Q_{\rm label}\rangle=2\log N\langle T\rangle\) if the target gap is only of order \(\gamma\). This upper bound does not close the comparison, even if that gap were available. Separately, no uniform conditional lower-gap probability for \(\mathcal I_{X+Y}\), over the required original configurations \(X\), was proved. The probe therefore leaves two specific questions: control the physical kinetic remainder on these Gaussian-entangled inputs, and establish an adequate conditional gap estimate. It supplies neither a comparison theorem nor a general impossibility result.

The root read the complete shrinking-gap source, all 21 displays, its final provenance, and the sole [full-file review](../msg/shrinking-gap-charge-heat-review31.md). Both full mathematical checks passed without correction; the final hashes agree. The actual-localization packet received a focused independent calculation, and root also checked its dimensions, radial integral, potential normalization, and invariant averaging. Root independently checked the Gaussian multiplier and label-number identities and the signed mechanical-connection cancellation; the unresolved global steps remain explicit. Scoped validation covers the new theorem/review pair and the two canonical records. The prescribed rank-energy limit, mass-removal limit, and exact low-temperature law remain unproved.

### Gaussian gap and multiweak transport

The preceding continuation committed the shrinking-gap theorem at 4e20743. This continuation reread the complete entry and prescribed problem and verified the clean worktree. Three bounded probes addressed the two requirements of Gaussian displacement and a three-block extension of normal transport. The Gaussian probability requirement now has a uniform theorem. The specified word-frame physicalization has an actual bounded-energy counterexample, rather than merely an unusable retained upper bound.

The [uniform Gaussian inertia theorem](../msg/uniform-gaussian-inertia-gap32.md) proves, for every deterministic original nine-tuple \(X\), every \(N\ge2\), and every \(\gamma>0\),
\[
\mathbb P_Y\{\lambda_{\min}(\mathcal I_{X+Y})\ge c_*\gamma\mid X\}
\ge1-2e^{-6N},\qquad c_*=e^{-80}/256,
\]
where the nine independent traceless Gaussian matrices have coordinate covariance \((\gamma/N)I\). There is no upper bound on the original background norm. The small explicit constant is sufficient for the conditional probability question; it is not presented as an optimized estimate.

The proof first reduces an arbitrary unit traceless almost-commuting generator to a useful spectral shape with constant energy loss. Subtract a median and choose a positive part \(h\) of rank at most \(N/2\) and squared norm at least \(1/2\). At geometric thresholds \(s_j=\beta^j\), \(\beta^2=3/2\), use the disjoint ramps \(f_j(x)=\min\{(x-s_j)_+,(\beta-1)s_j\}\). Their scalar increments satisfy \(\sum_j|f_j(x)-f_j(y)|^2\le|x-y|^2\), hence their commutator energies sum to at most the original one. If \(n_j\) counts the eigenvalues at least \(s_j\), call a scale good when \(n_j\le2n_{j+1}\). The bad scales satisfy \(s_{j+1}^2n_{j+1}<(3/4)s_j^2n_j\), so the good plateau weights retain at least a quarter of the total. After subtracting the scalar trace, the sum of squared norms on good scales exceeds \(1/256\). One normalized filter therefore has energy at most 256 times the original energy, support rank \(r\le N/2\) before centering, and at least \(r/2\) equal maximal eigenvalues. This weighted choice removes the logarithmic loss of selecting only a single largest scale.

The covering argument keeps the arbitrary background in the metric \(\|u\|_{*,X}^2=\|u\|_{\rm HS}^2+\|L_Xu\|_{\rm HS}^2\). The rank-\(r\) complex determinantal cone has dimension \(2Nr-r^2\) and degree at most \(2^{2Nr}\). Projection to traceless matrices is finite on its projectivization because the scalar projection center misses the rank-constrained variety. The subsequent complex graph embedding preserves dimension and degree. The cone-volume identity and complex-volume monotonicity give an internal covering number at most
\[
2^{2Nr}(1+2R/\delta)^{4Nr-2r^2},
\]
with no background-norm factor. Centers can retain the exact Hermitian, positive-preimage, normalization, and plateau constraints. Nine Gaussian matrices then give at least \(9r(N-r)\) independent real coordinates between plateau and zero eigenspaces. Their small-ball exponent exceeds the covering exponent by at least \((3/2)Nr\). The noise operator-norm event, a graph radius of 62, mesh \(e^{-40}/61\), and the noncentral Gaussian density bound complete the theorem, including \(N=2\). Root checked the cited determinantal formulas and Lelong's original monotonicity statement in addition to the full new derivation. The resulting inverse-inertia trace bound is confined to the good event; no untruncated inverse moment is inferred.

The separate [Gaussian word-frame obstruction](../msg/gaussian-word-frame-obstruction32.md) concerns precisely the raw displacement \((\mathsf C_\gamma\psi)(Z,Y)=\phi_\gamma(Y)\psi(Z-Y)\), followed by the existing external-carrier word frame and its bosonic second quantization on the noise label. This is a Hilbert-space isometry with actual original singlet support for every output label. It preserves the exact original multiplication identities from the preceding entry, but need not preserve a finite kinetic form.

For a fixed cap, the real raw letter derivative has \(9(N^2-1)\) squared singular values bounded below by \(\sin^2(1)/(18R^2)\). Orthogonal removal of the at most \(N^2-1\) gauge directions leaves a letter-innovation trace of at least \(4\sin^2(1)(N^2-1)/(9R^2)\). Centering makes distinct insertion positions in a word orthogonal in expectation, so the total trace grows exactly linearly with word length. In the deterministic finite sample, the positive Schur residual retains this lower bound; the covariance and mixed-Gram approximation errors are uniformly negligible, and removing the single scalar input column costs only \(O(NL/R^2)\). A dyadic assembly in radius and inertia therefore has actual adjoint normal row \(A(Z)\) satisfying
\[
\operatorname{Tr}_{\rm ad}A(Z)
\ge c\frac{N^3\log(100N)}{\lambda_{\min}(\mathcal I_Z)}
\ge c\frac{N^4\log(100N)}{r_Z^2}
\]
on the full regular set. Componentwise normal projections remove the partition derivatives and cannot cancel each other. This is a lower bound for the realized finite frame with the full color matrix retained.

Let \(\psi_a=\phi_a\zeta_E\), where the squared Gaussian density has coordinate variance \(a/N\) and \(\zeta_E\in(\mathcal F_N\otimes E)^{SU(N)}\) is a fixed unit vector; the adjoint carrier already suffices. In the compressed component \(a=\gamma\), conditioning the two independent equal-variance Gaussians on \(Z=X+Y\) gives \(\mathbb E[X\mid Z]=Z/2\) and covariance \(\gamma I/(2N)\). The exact noise one-body density has the isotropic term \(I/8\) per flavor. The derivative of the second-quantized frame that puts one noise particle outside its range is orthogonal to every input, carrier, and connection derivative. Its physical kinetic contribution is at least \((9/(16N))\mathbb E_Z\operatorname{Tr}A(Z)\). Since \(\mathbb E_Z r_Z^{-2}=N/[2\gamma(9(N^2-1)-2)]\), the target kinetic mean of this component is at least \(cN^2\log(100N)/\gamma\).

The compressed component alone has large source kinetic energy. The actual density matrix
\[
\rho_\gamma=(1-\gamma)|\psi_1\rangle\langle\psi_1|
+\gamma|\psi_\gamma\rangle\langle\psi_\gamma|,
\qquad 0<\gamma\le1/2,
\]
repairs that issue without changing the map: all its original positive means \(T,V,M,|F|\) are \(O_m(N^2)\), while its target kinetic mean is at least \(cN^2\log(100N)\). The source Gaussians need not be orthogonal. Original coercivity gives the same full-Hamiltonian growth up to \(O_m(N^2)\); finite multiplication means make the extended-form statement valid even if the target kinetic form is infinite. For \(\gamma_N=N^{-1/2}\), the raw displacement multiplication cost is subquadratic and its mean noise occupation is \(O(\gamma_NN^2)\), so those two favorable facts do not repair this frame. The mixture has not been assigned any actual Gibbs or conditional-corner weight. Other frames, recovery channels, and actual-state comparisons remain open.

The [three-block charge theorem](../msg/three-block-charge-heat32.md) gives a positive extension in a different direction. Let the regular base have exactly three irreducible blocks of ranks \((N-2,1,1)\), strong base inertia \(\lambda_3(\mathcal I_B)>g\), and canonical normal radius \(r_0=\sqrt g/1024\), with \(g>0\) fixed. The two one-dimensional blocks are unordered. The established global nearest-point theorem makes the normal map injective on the larger radius \(2r_0\), so the source \(\Omega_-\) is an actual open subset of the original configuration space. For every \(E\subset\mathrm{ad}^{\otimes q}\), \(q\le BN\), the new result is
\[
\log\frac{Z_E^{\Omega_-}(\beta)}{Z_s^{\rm full}(\beta)}
\le C_{m,g,I,B}N^{47/24}\sqrt{\log(100N)}=o(N^2).
\]
Both traces have the original rank, mass, final temperature, and complete fermion fiber. The numerator is the ordinary charged multiplicity trace with Dirichlet boundary, without a carrier division.

Write \(\rho=|Y|\) and let \(Q\) be the weak inertia on the two-dimensional block-scalar space. True normality gives \(\mathcal I_{B+Y}t=\mathcal I_Yt\) on this space. The weak--strong Schur estimate yields \(\mathcal I_{B+Y}\ge\operatorname{diag}(Q/2,g/4)\). Its weak trace is \(\sum_{i<j}r_{ij}^2(1/n_i+1/n_j)\ge\rho^2\), hence \(\lambda_2(\mathcal I_{B+Y})\ge\rho^2/4\) throughout the specified tube. With \(a=N^{-1/4}\), a smooth inner/outer partition at radii \(2a,4a\) costs only \(O(N^{-1/2})\) in physical IMS energy. The outer branch lies inside \(\lambda_2>N^{-1/2}\), so the preceding shrinking-gap theorem already controls it.

The inner branch uses the product radial map \(F_a(Y)_{ij}=(r_{ij}+a)Y_{ij}/r_{ij}\) in all three true normal edge fibers, of dimensions \(16n_in_j\ge16\). Its product half-density makes an exact isometry and contracts flat vertical kinetic energy. Permuting the two rank-one blocks commutes with this map, so there is no extra block label. Unlike a common radial shift, it gives every edge a positive radius; the weak block-center form is then at least \(a^2\) times the center norm, and the actual target inertia is above \(a^2/2\).

The new analytic step retains the moving connection \(A_K=\Pi\operatorname{ad}_K\Pi\), which mixes different edges along cross-orbit directions. For an orthonormal orbit basis, the exact pulled-back derivative difference is
\[
-\left(v_l\cdot\nabla_Y+\tfrac12\operatorname{div}v_l\right),
\qquad
v_l=(DF_a)^{-1}A_lF_a-A_lY.
\]
Whole-row duality bounds its first-order part by \(C_g(\rho+a)^2|\nabla_Yu|^2\), without multiplying by the number of orbit directions. The amplitude derivative obeys the same row bound with \(\sum_e(D_e-1)^2/r_e^2\) in place of the gradient. Fiber Hardy gives \(4(D_e-1)^2/(D_e-2)^2\le225/49\), so this entire error has physical squared norm at most \(C_ga^2T_{\rm vert}\) on the inner branch. Young's inequality with parameter \(a\) turns it into a vanishing relative kinetic cost. The potentially singular small edge radii are retained in this calculation and absorbed through Hardy.

The Jacobian also includes a term absent from the two-block case. On cross generators write \(\Gamma=O_B^*O_B\), \(C_Y=O_B^*O_Y\), and \(D_Y=P_{\rm diag}O_Y\). Normality makes \(C_Y\) self-adjoint, and the full shape determinant is
\[
J=\frac{\det(\Gamma+C_Y-D_Y^*D_Y)}{\det\Gamma}.
\]
The cycle term has the displayed plus sign. Minimality and color completeness control the vertical Jacobian potential by \(C_gN\). Free trace-gradient contraction and the exact normal-parallel derivative control the full horizontal logarithmic-gradient row by \(C_gN^2\), with no cap on the base matrices. Combining this with the metric comparison and the connection estimate proves
\[
T[U_a\psi]\le(1+C_ga)T[\psi]+C_g(1+a^{-1})N\|\psi\|^2.
\]
At every fixed rank, each omitted edge origin has codimension greater than two and zero local \(H^1\) capacity. Compact Dirichlet approximation, the radial identity, and the form estimate extend the map over the full source domain and its translated boundaries.

The displacement has norm \(\sqrt3a\), so the original quartic, mass, and full signed Yukawa changes are bounded by the same general displacement inequalities used in the two-block proof. Coercivity reduces their total allowance to \(O_{m,g}(N^{7/4})\). The target gap permits the complete carrier word frame at threshold \(h=a^2/4\). Its physical row is \(O(N^{3/2}\log N)\); with Young parameter \(a\sqrt{\log(100N)}\), its scalar cost is \(O(N^{7/4}\sqrt{\log N})\) and its relative coefficient tends to zero. Countable shell labels still have energy bounded by \(O(N\log N+R_X^2)\). Isometric min--max and the original singlet energy bound restore the final temperature. This gives the stated inner heat cost; the outer \(N^{47/24}\sqrt{\log N}\) cost dominates after the two-branch IMS comparison. No exponential operator-monotonicity step is used.

The theorem covers the whole specified three-block tube, including its normal edge origins. It does not yet cover other block ranks, all configurations with \(\lambda_3>g\), or an actual Gibbs localization into this tube. The new small-radius connection mechanism is worth testing on more general weak-block configurations; the existing energy-only packet from the preceding continuation still does not establish their Gibbs weights. The Gaussian route now has its uniform probability input, while any useful physical recovery must address the genuine kinetic problem exhibited by the specified word map. These are distinct remaining requirements, and none of the three prescribed limit claims is proved by the present batch.


Root read every paragraph and all 76 numbered displays across the three final sources, then read the complete sole [Gaussian-gap review](../msg/uniform-gaussian-inertia-gap-review32.md), [word-frame review](../msg/gaussian-word-frame-obstruction-review32.md), and [three-block review](../msg/three-block-charge-heat-review32.md). All complete checks passed without a mathematical correction. The three-block source added two precision statements requested by root: the shell range is \(j\ge0\), and the temperature-restoration energy bound uses \([\beta_-/2,\beta_+]\). The reviews disclose their authors' contributions during development and distinguish full verification from blind discovery. Final source hashes match the accepted hashes in the reviews. Scoped validation covers the three proof/review pairs and both canonical records; its link, delimiter, and file-integrity checks do not verify the original thermal conjecture. The full rank-energy limit, mass-removal limit, and specified low-temperature law remain unproved.


### Gibbs bridge and growing block comparison

The preceding continuation committed the uniform Gaussian gap, specified word-frame obstruction, and rank-\((N-2,1,1)\) three-block comparison at 2d9a2c0. This continuation reread the complete entry and prescribed problem. It uses the Gaussian theorem in an actual Gibbs estimate, extends the three-block comparison uniformly over growing unordered rank types, and combines an auxiliary circle Hardy inequality with rank-adapted rounding to cover the entire fixed third-gap region. The original full-sequence and low-temperature objectives remain unchanged.

The [Gaussian bridge localization](../msg/gaussian-bridge-gibbs-localization33.md) fixes \(m,B>0\), \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), and the actual charged multiplicity Gibbs state for \(E\subset\mathrm{ad}^{\otimes q}\), \(q\le BN\). Its already proved kinetic mean obeys \(\langle T\rangle\le C_TN^2\), with \(T=-\Delta/(2N)\). The scalar kernel of \(K_\tau=e^{-\tau T}\) has a midpoint bridge of covariance \(\tau I/(2N)\). For \(J_\tau=\mathbf1_{\{\lambda_1<c_*\tau/2\}}\), the uniform Gaussian theorem gives pointwise kernel domination
\[
0\le(K_\tau J_\tau K_\tau)(x,y)
\le2e^{-6N}k_{2\tau}(x,y).
\]
Schur integration gives \(\|J_\tau K_\tau\|^2\le2e^{-6N}\). This is an operator-norm conclusion; no operator-order comparison with the free heat operator is inferred. Tensoring with the complete coefficient identity and restricting to the physical invariant subspace introduces no dimension factor.

For \(P_\Lambda=\mathbf1_{[0,\Lambda]}(T)\), the bounded inverse semigroup on its range gives \(\|J_\tau P_\Lambda\|^2\le2e^{-6N+2\tau\Lambda}\). A Hilbert--Schmidt split of \(J_\tau\rho^{1/2}\) retains all off-diagonal spectral correlations and proves, for any density matrix with finite kinetic mean,
\[
\operatorname{Tr}\rho J_\tau
\le4e^{-6N+2\tau\Lambda}
+\frac{2\operatorname{Tr}\rho T}{\Lambda}.
\]
Choosing \(\Lambda=8C_TN^2\), \(\tau=N/\Lambda\), and \(a=c_*/(32C_T)\) therefore yields the actual normalized position bound
\[
\operatorname{Tr}\rho_E\mathbf1_{\{\lambda_1<2a/N\}}
\le\frac14+4e^{-4N}
\le t_*:=\frac14+4e^{-8}<\frac12.
\]
The argument uses only the positive scalar free kernel. No free Gibbs state, conditional corner state, or positive interacting path weight is substituted for the actual charged Gibbs state.

An invariant binary cutoff between \(a/N\) and \(2a/N\) has physical IMS mean at most \((4\pi^2/a)t_*\). Positive cutoff truncation and compact physical form approximation put each branch in its ordinary Dirichlet domain without assuming a regular spectral boundary. The cutoff isometry and binary pinching yield
\[
(1-p)\log\frac{Z_E^{\rm full}}{Z_E^{\{\lambda_1>a/N\}}}
\le h(p)+\beta\langle W_{\rm IMS}\rangle,
\qquad p\le t_*.
\]
Here the bad Dirichlet trace is bounded by the very same original charged trace on the left, so its contribution cancels. A fixed positive good probability suffices. Consequently
\[
0\le\log\frac{Z_E^{\rm full}(\beta)}{Z_E^{\{\lambda_1>a/N\}}(\beta)}
\le\frac{h(t_*)+(4\pi^2\beta_+/a)t_*}{1-t_*}
=:C_{B,m,I}.
\]
All original fermions, interactions, rank, mass, and temperature remain in both traces. The constant is rank independent but not mass uniform. This improves the smallest-inertia threshold from the earlier fixed-index \(N^{-2}\) scale to \(a/N\), but does not by itself provide a charged-to-singlet comparison there.

The [growing three-block comparison](../msg/growing-three-block-charge-heat33.md) treats the canonical union of all regular unordered ranks \((N-k,p,q)\), \(k=p+q\le N^{5/12}\), with strong base gap \(\lambda_3(\mathcal I_B)>g\) and normal radius \(r_0=\sqrt g/1024\). The global nearest-base theorem makes this an actual open subset and separates the rank-type components. The intrinsic function \(k(B)\) is locally constant, and the largest block is unique at the allowed ranks.

For the two-dimensional block-center space, the exact normal Schur estimate gives \(\mathcal I_{B+Y}\ge\operatorname{diag}(Q/2,g/4)\). With \(\rho=|Y|\), the weighted trace satisfies
\[
\operatorname{Tr}Q
=\sum_{i<j}r_{ij}^2(1/n_i+1/n_j)
\ge\rho^2/k,
\qquad
\lambda_2(\mathcal I_{B+Y})\ge\rho^2/(4k).
\]
Choose \(a_k=\sqrt{k}\,N^{-1/4}\). The outer region \(\rho>2a_k\) is already covered by the preceding \(\lambda_2>N^{-1/2}\) theorem; the inner region \(\rho<4a_k\) translates all three edge radii by \(a_k\). For a traceless block scalar with differences \(u=x_1-x_0\), \(v=x_2-x_0\), its squared norm is \(pu^2+qv^2-(pu+qv)^2/N\le k(u^2+v^2)\). The two edges incident to the largest block thus give target weak energy above \(a_k^2/k\), and the actual target inertia exceeds \(N^{-1/2}/2\).

Every growing-rank geometric factor is retained. The cross-generator count is \(2S\), the normal dimension is \(16S\), and \(S=(N-k)k+pq\le Nk\). Thus \(\operatorname{Tr}\Gamma^{-1}\le2Nk/g\). The full cycle Jacobian has vertical potential bounded by \(C_gNk\) and squared horizontal drift row bounded by \(C_gN^2k\). The complete moving connection still has a dimension-independent whole-row bound; each of the three edge Hardy constants is at most \(225/49\). Product radial half-density transport therefore gives
\[
T[U_k\psi]\le(1+C_ga_k)T[\psi]
+C_g(1+a_k^{-1})Nk\|\psi\|^2.
\]
Edge origins have zero local \(H^1\) capacity at each fixed rank, and ordinary Dirichlet approximation extends this map over the full inner source. It is invariant under interchange of the smaller blocks. Its base stays fixed, so distinct canonical components have disjoint images and their maps form a single isometry.

The original multiplication displacement has norm \(\sqrt3a_k\). With the original coercivity shift \(H+B_N\ge0\), all Hamiltonian errors are bounded by a vanishing relative coefficient and \(O(N^{7/4}\sqrt{k})\). Increasing a coefficient on the entire union is done on this nonnegative shifted form, not on the signed Hamiltonian. Since \(a_k\le N^{-1/24}\), the uniform radial scalar cost is \(O(N^{47/24})\); the separate Jacobian Young term is only \(Nk/a_k\le N^{35/24}\).

One common carrier frame at gap \(N^{-1/2}/4\), with Young parameter \(N^{-1/4}\sqrt{\log(100N)}\), has physical derivative cost \(O(N^{7/4}\sqrt{\log N})\). The shell labels retain their complete heat sum and mass-controlled energy. There is no extra rank label or sum of separate rank-type heat bounds. Isometric min--max, the original singlet energy bound on \([\beta_-/2,\beta_+]\), and the uniform inner/outer IMS allowance \(O(N^{-1/2})\) yield
\[
\log\frac{Z_E^{\Omega_-^{(N)}}(\beta)}{Z_s^{\rm full}(\beta)}
\le C_{m,g,I,B}N^{47/24}\sqrt{\log(100N)}=o(N^2).
\]
This theorem alone concerns its prescribed canonical tube union. It does not assign the actual Gibbs state a weight there or establish coverage of an entire spectral region.

The [two-weak-inertia theorem](../msg/two-weak-charge-heat33.md) then closes the growing-charge comparison on the entire fixed third-gap region \(\mathcal U_g=\{\lambda_3>g\}\), without a prescribed block type or matrix cap. Its final logarithmic heat allowance is \(C_{m,g,I,B}N^{71/36}\sqrt{\log(100N)}=o(N^2)\). The source remains an ordinary Dirichlet multiplicity trace of the complete original Hamiltonian, and the denominator is the original full-singlet trace at the same rank, mass, and final temperature.

The new low-band split uses \(\varepsilon=N^{-2/3}\), \(K=N^{5/12}/256\), and the intrinsic concentration statistic \(\mu(X)=\min_{v\in S_X,\,\|v\|_{\rm HS}=1}\|v\|_{\rm op}\), where \(S_X\) is the actual two-dimensional lowest spectral plane. Its separation from the third eigenvalue gives a smooth plane even when its two internal eigenvalues coincide. A diffuse plane has \(\mu<2/\sqrt K\); in the other branch every unit direction has operator norm above \(1/\sqrt K\). This distinction includes the mixed case with one concentrated and one diffuse direction.

On the unit-circle bundle of \(S_X\), retain the metric connection and normalized circle measure. In a local orthonormal frame \(V\), set \(H=V^*\mathcal I_XV\), \(Z_\alpha=(1-P)\partial_\alpha V\), \(C=\sum Z_\alpha^*Z_\alpha\), and \(D=\sum Z_\alpha^*\mathcal I_XZ_\alpha\). The exact horizontal identity and strong spectral contraction give
\[
\Delta^hH=36NI_2+\{C,H\}-2D,
\qquad
D\le\frac{256}{25}NI_2,
\qquad C\le\frac{256N}{25g}I_2.
\]
The anticommutator need not be positive; its lower bound is \(-2\|C\|\|H\|I_2\). For the horizontal Rayleigh energy \(E(X,v)=\langle v,\mathcal I_Xv\rangle\), this gives \(\Delta^h E\ge356N/25\). The derivative bounds are \(|\nabla^h E|^2\le8E\) universally and \(|\nabla^h E|^2\le256E/K\) where \(\|v\|_{\rm op}\le4/\sqrt K\). Hence the regularized function \(\phi_\delta=(E+\delta)^{-5NK/256}\) has horizontal ground-state potential at least \(25N^2K/[256(E+\delta)]\) on that subset. In a local angular coordinate each horizontal field is \(\partial_\alpha-a_\alpha(X)\partial_\theta\), divergence free for the physical base measure times circle measure. Integration by parts requires no commutation of these fields, and orthogonal frame transitions preserve the fiber measure, including orientation reversal.

Choose a circle cutoff equal to one below operator norm \(3/\sqrt K\) and zero above \(4/\sqrt K\). On the diffuse branch its squared fiber mass is at least \(1/(\pi\sqrt K)\). Normalize it to a function \(w\) of fiber norm one. The exact identity \(\int w\nabla^h w\,d\nu=0\) removes the cross term when lifting an arbitrary physical coefficient vector \(f(X)\) to \(w(X,v)f(X)\). The remaining Fisher row has physical cost at most \(512\pi K^{3/2}/(25g)\). The ground-state identity and \(E\le2\varepsilon\) therefore return the original, unlifted inequality
\[
T[f]\ge\left[
\frac{25NK}{1024\varepsilon}
-\frac{512\pi K^{3/2}}{25g}\right]\|f\|^2
\ge c_gN^{25/12}\|f\|^2.
\]
The regularizer and ordinary Dirichlet closure retain all zero-energy and crossing points; the auxiliary circle introduces no heat multiplicity. The same parallel-transport argument gives the weak gradient bound \(|\nabla\mu|^2\le256N/(25g)\), so no minimizing direction is differentiated in the eventual physical cutoff.

On the concentrated branch choose a unit \(t\in S_X\) maximizing \(\operatorname{Tr}t^3\). Its quadratic residual \(q=t^2-(\operatorname{Tr}t^3)t-I/N\) is orthogonal to the entire weak plane. Invariance of that plane gives the exact identity
\[
\mathcal E_X(q)
=\mathcal E_X(t^2)-(\operatorname{Tr}t^3)^2\mathcal E_X(t)
\le4\|t\|_{\rm op}^2\lambda_2.
\]
Thus the earlier rank-adapted two-root construction applies even though this cubic maximizer need not be an inertia eigenvector. Its total squared root-assignment error is \(O(\lambda_2/g)\), and the first two-block competitor is within squared distance \(64K\lambda_2\).

Minimizing over the entire two-block reducible set supplies an actual normal displacement. The cross color spectrum at that nearest base is at least its third inertia eigenvalue: cross eigenvalues have even real multiplicity, while the block flag already supplies a zero mode. The exact normality estimate then transfers the original weak plane to the base's two-dimensional low plane with error \(O(\sqrt{\lambda_2/g})\), avoiding the larger \(O(\sqrt{K\lambda_2/g})\) displacement error. Every unit direction in the new plane consequently retains operator norm at least \(1/(2\sqrt K)\). If the base already has three blocks, this controls both smaller ranks. Otherwise its own central unit vector forces the smaller first block to have rank at most \(4K\), and the remaining weak direction lies in one child. A second rank-adapted cut gives a smaller child block of rank at most \(128K\).

The two displacements are orthogonal. The resulting three-block competitor has squared distance at most \(576K\lambda_2\) and smaller total rank at most \(132K\). Minimizing again over the entire three-block locus gives true three-block normality. Both bases retain a third gap above \(g/2\); conditional expectation of their minimal projectors and rounding at \(1/2\) preserve the unordered ranks. At the chosen parameters, \(132K<N^{5/12}\) and \(576K(2\varepsilon)<(g/2)/1024^2\) for large rank. The complete concentrated branch therefore lies strictly inside the canonical tube already controlled by the growing-block theorem. Only the final unique smooth nearest base enters that theorem; no derivative or label for a cubic maximizer, intermediate flag, or block ordering is introduced.

The upper branch requires a further concrete second-gap estimate. Retain the explicitly gap-uniform inequalities of the preceding shrinking-gap proof and choose
\[
g_1=N^{-2/3},\quad K_1=N^{2/9},\quad
h_1=2^{-40}N^{-8/9},\quad a_1=N^{-13/36},\quad
\eta_1=N^{-1/36},\quad
\gamma_{\rm t}=N^{-17/18}/64.
\]
The high and transported frame Young parameters are respectively \(N^{-1/18}\sqrt{L_N}\) and \(N^{-1/36}\sqrt{L_N}\). The suppressed branch has kinetic floor \(N^{19/9}\), while its IMS allowance is \(O(N^{8/9})\). The geometric Young term is \(N^{23/12}\), the relative metric cost times \(N^2\) is \(N^{71/36}\), and the two carrier frame allowances are \(O(N^{35/18}\sqrt{L_N})\) and \(O(N^{71/36}\sqrt{L_N})\). Every inverse gap is a fixed power of rank, preserving the shell label estimate and heat sum. The same ordinary form construction and final temperature restoration thus prove
\[
\log\frac{Z_E^{\{\lambda_2>N^{-2/3}\}}(\beta)}{Z_s^{\rm full}(\beta)}
\le C_{m,I,B}N^{71/36}\sqrt{L_N}.
\]
This uses the original pre-specialization inequalities, rather than substituting a shrinking value into an opaque constant.

Three invariant angle cutoffs in \(\lambda_2/\varepsilon\) and \(\sqrt K\mu\) now cover \(\mathcal U_g\), with physical IMS allowance at most \(32/(N\varepsilon)+512K/(25g)=O_g(N^{5/12})\). The diffuse branch has logarithmic heat ratio at most \(-c_{g,I}N^{25/12}+C_{m,I,B}N^2\), obtained by splitting its kinetic floor and retaining the ambient scalar oscillator. The concentrated branch has the growing-tube allowance \(O(N^{47/24}\sqrt{L_N})\), and the upper branch has the just-proved allowance \(O(N^{71/36}\sqrt{L_N})\). Ordinary zero extension and isometric min--max assemble these three actual Dirichlet traces and prove the full \(\lambda_3>g\) theorem. There is no sum over circle directions, flags, or ranks.

For any actual charge law with \(\sum_Ep_Eq_E^2\le C_qN^2\), the same theorem and the arbitrary-degree ambient estimate give
\[
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_g}}{Z_s}\right]_+
\le C_{m,g,I,B}N^{-1/36}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log(N^2-1)}{BN}.
\]
First taking rank to infinity at fixed \(B\), then \(B\to\infty\), proves the vanishing weighted local defect, including the existing fixed-color deletion law. It introduces no hard charge cutoff into the actual state. The boundary \(\lambda_3=g\) remains: neither this comparison nor the Gaussian bridge theorem supplies the actual Gibbs or conditional-corner weight of this fixed-gap region. The original leading rank defect and every prescribed limit remain unresolved.

A bounded follow-up tested whether the Gaussian bridge could gain a linear spectral-index factor in its exceptional exponent. The uniform proposal \(\mathbb P\{\lambda_{k+1}(\mathcal I_{X+Y})<c\gamma\}\le e^{-aNk}\), with fixed \(a,c>0\), is false already at \(X=0\). For \(0<c\le1\), fix an \(r\)-dimensional color subspace and select, in each of the nine matrices, its traceless internal and cross-block coordinates. Their total real dimension is \(D=9[(r^2-1)+2r(N-r)]\le18Nr\); the complementary coordinates commute with every traceless matrix supported on this subspace. On \(|Y_{\rm sel}|^2<c\gamma/8\), every unit such matrix has inertia energy below \(c\gamma/2\), so \(\lambda_{r^2-1}<c\gamma\). Give only the selected coordinates the smaller variance \(\delta\gamma/N\), where \(\delta=c/(288r)\). Their mean squared norm is at most \(c\gamma/16\), and Markov's inequality gives probability at least \(1/2\) for the strict displayed event. The original Gaussian density divided by this narrower density is at least \(\delta^{D/2}\). Consequently
\[
\mathbb P\{\lambda_{r^2-1}(\mathcal I_Y)<c\gamma\}
\ge\frac12\left(\frac{c}{288r}\right)^{9Nr}.
\]
For \(r=\lfloor\sqrt N\rfloor\) and \(k=r^2-2\), this lower bound is \(\exp[-O_c(N^{3/2}\log N)]\), contradicting the proposed \(e^{-aNk}\) upper bound at large rank. Root proposed this supported-block test and checked its coordinate count, commutator bound, and Gaussian density change; the same Gibbs-bridge collaborator separately verified the complete argument. No additional artifact was needed for this bounded calculation. This rules out the proposed exponent, not a different indexed Gaussian estimate, an actual Gibbs localization, or the prescribed BFSS limits.

Root read every paragraph and all 74 numbered displays across the three final sources, and the complete sole [Gibbs-bridge review](../msg/gaussian-bridge-gibbs-localization-review33.md), [growing-block review](../msg/growing-three-block-charge-heat-review33.md), and [two-weak-region review](../msg/two-weak-charge-heat-review33.md). The mathematical checks passed without correction. Final changes clarified irreducibility, probability normalization, base and mass notation, provenance, and display formatting. The reviews disclose contributions during development and distinguish full verification from blind discovery. The indexed Gaussian obstruction was also checked independently, and its exact journal statement was read back by that collaborator. Final source hashes are checked against their accepted review hashes. Scoped document validation covers the six proof/review files and both canonical records; equation numbering, link, delimiter, and file-integrity checks do not prove the original conjecture. The completion audit still has no full-sequence rank-energy limit, mass-removal limit, or proof or strict disproof of the specified \(14/5\) law and exact coefficient. This continuation is progress, and the original goal remains active.


### Weak spectral sphere and nonabelian suppression

The preceding continuation committed the actual Gaussian-bridge localization and growing-charge comparison on the whole fixed third-gap region at 9ed0926. This continuation reread the complete entry and prescribed problem. It removes the weak-dimension loss in the spectral connection estimate, replaces the small-cap normalization loss by a polynomial remainder, and treats the first nonabelian multiplicity-two neighborhood directly through its actual weak directions. A separate exact oscillator test determines the scope of a proposed homogeneous polar commutator bound. None of these results changes the prescribed Hamiltonian, trace, regulator, or limit order.

The [weak-sphere Hardy theorem](../msg/rank-free-weak-plane-hardy34.md) works on
\[
\mathcal U_{k,h}=\{\lambda_k<h/16,\ \lambda_{k+1}>h\},
\qquad 1\le k<N^2-1 .
\]
Let \(P=VV^*\) be the entire smooth low-cluster projection, \(H=V^*\mathcal I_XV\), \(S=\mathcal I_X|_{1-P}\), and \(Z_\alpha=(1-P)\partial_\alpha V\). The improvement concerns the operator \(D=\sum_\alpha Z_\alpha^*SZ_\alpha\), not merely its diagonal entries. For every Hermitian \(w\) in the low cluster, retain the exact identity
\[
\sum_J A_JA_w^2A_J
=\frac12\{\mathcal I_X,A_w^2\}
-\frac12\{A_w,A_{\mathcal I_Xw}\}
+\sum_J[A_J,A_w]^*[A_J,A_w],
\qquad A_J=\operatorname{ad}_{X_J}.
\]
Here \(A_w=\operatorname{ad}_w\). The mixed term cannot be replaced by an eigenvalue multiple when \(w\) is arbitrary. With \(\eta=1/16\), its trace against the strong inverse is bounded in absolute value using \(\|\mathcal I_Xw\|\le\eta h\|w\|\). Together with the two other terms, this gives the simultaneous coordinate-column norm
\[
\sum_\alpha\|S^{-1/2}(1-P)(\partial_\alpha\mathcal I_X)w\|^2
\le2N(\sqrt{1+2\eta}+\sqrt\eta)^2\|w\|^2.
\]
The exact Sylvester equation \(SZ_\alpha-Z_\alpha H=-B_\alpha\) has its convergent Neumann series. Taking the triangle inequality on the entire stacked operator, rather than summing separate input columns, yields
\[
D\le
\frac{2(\sqrt{1+2\eta}+\sqrt\eta)^2}{(1-\eta)^2}NI_k
\le\frac{32(19+6\sqrt2)}{225}NI_k<4NI_k,
\qquad C:=\sum_\alpha Z_\alpha^*Z_\alpha\le4N I_k/h .
\]
There is no weak-dimension factor.

On the unit-sphere bundle with normalized fiber measure and its metric connection, the exact horizontal identity is
\[
\Delta^hH=36NI_k+\{C,H\}-2D\ge\frac{55}{2}NI_k.
\]
The anticommutator is bounded below by \(-2\|C\|\|H\|\), without assuming positivity. For \(E(X,v)=\langle v,\mathcal I_Xv\rangle\), the original coordinate derivatives satisfy \(|\nabla^hE|^2\le8E\) and \(|\nabla^hE|^2\le16\|v\|_{\rm op}^2E\). Horizontal vector fields have zero divergence for the original base measure times normalized sphere measure. They need not commute. The positive regularizer \((E+\delta)^{-5N/4}\), constant sphere lift, and ordinary Dirichlet closure therefore give
\[
T[f]\ge\frac{25N}{4}\int\|f(X)\|^2
\int_{S_X}\frac{d\nu_X(v)}{E(X,v)}\,dX
\ge\frac{25N}{4}\int\frac{\|f(X)\|^2}{\lambda_k(X)}\,dX .
\]
All internal crossings and zero eigenvalues are retained. The auxiliary sphere creates no physical heat multiplicity.

For the diffuse branch \(\mu(X):=\min_{v\in S_X,\ \|v\|=1}\|v\|_{\rm op}<2/\sqrt K\), a compact angular cutoff would cost an inverse cap volume of order \(a_k^{-1}K^{(k+1)/2}\). That estimate remains correct but is not needed for the stronger refinement. Put \(G(X,v)=\|v\|_{\rm op}^2\). Since \(1/N\le G\le1\) and \(|\nabla^hG|^2\le16NG/h\), the reciprocal-norm vector field
\[
Y_\delta=\frac{N}{2G}\nabla^h\log(E+\delta)
\]
has weak divergence satisfying
\[
\operatorname{div}^hY_\delta-|Y_\delta|^2
\ge\frac{N^2}{2G(E+\delta)}
\left(\frac{23}{2}-2\sqrt2\right)
\ge\frac{4N^2}{G(E+\delta)} .
\]
Only first derivatives of the Lipschitz operator norm enter. Thus square completion gives an everywhere-positive potential, even outside a diffuse angular cap.

Use the positive angular density \(w_s^2\propto e^{-sKG}\). A cap on which \(G<9/K\) has normalized mass at least \(b=a_kK^{-(k-1)/2}\), where \(a_1=1\) and \(a_k=|S^{k-2}|/[|S^{k-1}|(k-1)2^{k-2}]\) for \(k\ge2\). Take \(s=\max\{1,\log(1/b)\}\). Convexity of the logarithmic normalization, whose value at zero is zero, gives
\[
\langle KG\rangle_s\le10,\qquad
\langle G^{-1}\rangle_s\ge K/10,\qquad
\int|\nabla^hw_s|^2d\nu_X
=\frac{s^2K^2}{4}\operatorname{Var}_s(\nabla^hG)
\le\frac{40s^2KN}{h}.
\]
The energy reciprocal is first bounded below by \((\lambda_k+\delta)^{-1}\); no correlation between \(G\) and \(E\) is discarded. Normalization cancels the lift's cross term exactly. After restoring the physical coefficient \(1/(2N)\),
\[
\frac{NK}{5}\int\frac{\|f(X)\|^2}{\lambda_k(X)}\,dX
\le T[f]+\frac{20s^2K}{h}\|f\|^2,
\qquad s\le2k\log(2K).
\]
On the further region \(\lambda_k<2\varepsilon\), the floor is \(NK/(10\varepsilon)-20s^2K/h\). The remainder is negligible if \(\varepsilon k^2\log^2(2K)/(Nh)\to0\); suppression above the \(N^2\) energy scale also requires \(NK/\varepsilon\gg N^2\). These conditions are explicit, not a claim of useful suppression for every growing cluster. The theorem still needs geometric classification and assembly to produce a larger global charged heat comparison.

The [nonabelian double-block theorem](../msg/nonabelian-double-block-suppression34.md) examines all \(N=2n\ge4\) and centers \(B=U(A\otimes I_2)U^*\) with \(\operatorname{Comm}(A)=\mathbb CI_n\) and \(\lambda_1(\mathcal I_A)>g\). Their traceless commutant is three-dimensional and every unit vector in it has operator norm \(N^{-1/2}\). The physical stratum has tangent dimension \(12(n^2-1)\). Its normal space is \(\mathcal V_A\otimes\mathbb R^3_{\rm ad}\), where \(\mathcal V_A\) is the kernel of the child commutator divergence on all nine Hermitian matrices, including scalar parts. Thus its actual normal dimension is \(24n^2+3=6N^2+3\). The moving normal connection retains both the full projected orbit action and the stabilizer \(SU(2)\) rotation.

For a normal perturbation \(Y=\sum_aY^a\otimes\sigma_a/\sqrt2\), with \(G_{ab}=\sum_I\operatorname{Tr}(Y_I^aY_I^b)\), the weak form is
\[
Q=\frac4N(\operatorname{Tr}G\,I_3-G).
\]
All weak values remain \(O(|Y|^2/N)\); a common radial shift leaves a collinear Pauli perturbation's zero weak direction intact. This prevents simply importing the preceding scalar-center radial mechanism. The successful estimate uses the actual low spectral space throughout the neighborhood, without normal coordinates.

Let \(\Omega_{N,g}^{(2)}\) be the union of all Euclidean balls of radius \(\sqrt g/16\) around these centers. For any witnessing center and \(\rho=|X-B|\), min--max and the strong singular-value gap give
\[
\lambda_3(\mathcal I_X)\le4\rho^2/N<g/(64N),
\qquad
\lambda_4(\mathcal I_X)\ge(\sqrt g-2\rho)^2>g/2.
\]
Writing an arbitrary unit vector in the actual lowest-three space as \(t=t_0+r\), relative to the center's commutant, gives
\[
(\sqrt g-2\rho)\|r\|\le4\rho/\sqrt N,\qquad
\|t\|_{\rm op}<9/(7\sqrt N)<2/\sqrt N .
\]
These estimates require only existence of a center, and are uniform in its norm.

The smooth cluster logarithm \(F_\delta=\sum_{a=1}^3\log(\lambda_a+\delta)\) satisfies
\[
\Delta F_\delta\ge18N\sum_{a=1}^3(\lambda_a+\delta)^{-1},
\qquad
|\nabla F_\delta|^2\le\frac{192}{N}
\sum_{a=1}^3(\lambda_a+\delta)^{-1}.
\]
Strong-coordinate contraction controls the external spectral terms; internal divided differences combine into finite product denominators. The regularized ground-state function \(e^{-3N^2F_\delta/64}\) therefore proves
\[
T[f]\ge\frac{27N^2}{128}
\int\left(\sum_{a=1}^3\lambda_a^{-1}\right)\|f\|^2
\ge\Lambda_{N,g}\|f\|^2,\qquad
\Lambda_{N,g}=\frac{81N^3}{2g}.
\]
Ordinary Dirichlet closure retains reducible points and internal crossings. The estimate holds on the whole open ball union and any invariant open subset; neither an injective tube nor a unique center is used.

Split half of this kinetic floor from the original coercivity bound. Zero extension and variational min--max compare the remaining form with the ambient oscillator \((T+M_m)/2\), retaining all \(2^{8(N^2-1)}\) fermion states and the external carrier. An original invariant Gaussian times the invariant fermion vacuum supplies the same-temperature full-singlet denominator. For \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le B_*N\), this proves
\[
\log\frac{Z_E^\Omega(\beta)}{Z_s(\beta)}
\le-\frac{81\beta N^3}{4g}
+C_{m,I}N^2+s\log(N^2-1)
\le-c_{g,I}N^3+C_{m,I,B_*}N^2 .
\]
This is a full original Dirichlet heat comparison, with no temperature or mass change.

There is also an actual-state consequence on the narrower radius \(\sqrt g/32\), using the same center set. Let \(r=\sqrt g/16\) and choose the invariant Lipschitz cutoff \(\chi=\operatorname{clamp}(2-2\,\operatorname{dist}(X,\Sigma_{N,g}^{(2)})/r,0,1)\). Positive cutoff truncation puts \(\chi\psi\) in the outer ordinary Dirichlet form even for this unbounded, possibly nonclosed center set. Since \(|\nabla\chi|\le32/\sqrt g\), every density matrix with finite original kinetic mean obeys
\[
\mathbb P_\rho\{\operatorname{dist}(X,\Sigma_{N,g}^{(2)})<\sqrt g/32\}
\le\frac{4g\,\operatorname{Tr}(\rho T)}{81N^3}
+\frac{2048}{81N^4}.
\]
The actual charged Gibbs bound \(\operatorname{Tr}(\rho_ET)\le C_{B_*,m,I}N^2\) makes this probability \(O_{g,B_*,m,I}(1/N)\). This conclusion is derived from the density matrix itself, separately from the Dirichlet heat estimate. It does not assert coverage of all configurations with \(\lambda_4>g\), and no actual conditional corner state is replaced by a reference Gibbs state.

The [homogeneous polar counterfamily](../msg/homogeneous-polar-carrier-obstruction34.md) addresses the separate same-rank creation route. On two bosonic modes and an \(L\)-dimensional carrier, set
\[
M_\kappa=a_1^\dagger I_L+\kappa a_2^\dagger J_L,\qquad
J_Le_1=0,\quad J_Le_j=e_{j-1}.
\]
Its symbol has determinant \(z_1^L\), so every finite number block is injective. The direct sum of its exact normalized polar maps is an isometry \(U_\kappa\) of homogeneous degree one. The paired source and target spans \(f_j^{(r)}=|j-1,r-j\rangle e_j\), \(g_j^{(r)}=|j,r-j\rangle e_j\), \(1\le j\le r\le L\), reduce the multiplier and its adjoint. Their matrix has diagonal \(\sqrt j\), superdiagonal \(\kappa\sqrt{r-j}\), and positive determinant. As \(\kappa\to\infty\) at fixed \(r\), its polar becomes the signed cyclic permutation sending \(f_1^{(r)}\) to \((-1)^{r-1}g_r^{(r)}\).

Using the exact adjacent blocks \(r=L,L-1\) gives
\[
\sum_i\|[a_i,U_\kappa]f_1^{(L)}\|^2\longrightarrow2L-1,\qquad
\|[a_2^\dagger,U_\kappa]f_1^{(L-1)}\|^2\longrightarrow L .
\]
The normalized latter output is also a witness for the literal creator-row form. Choosing large finite \(L\) and then large finite \(\kappa\) disproves a coefficient- and carrier-dimension-independent \(CD\) bound for the annihilator column, creator column, and creator row. Every test lies in finitely many exact number sectors; no singular limiting multiplier or artificial oscillator cutoff is the counterexample.

The distinction between operator and averaged bounds matters. For the fixed bosonic input \(|0,L-1\rangle\), the annihilator form averaged over the normalized carrier trace tends to
\[
\frac{2L-1}{L}
+\frac{L-1}{L}(\sqrt L-\sqrt{L-1})^2\le2 .
\]
This only checks that witness and coefficient limit. It does not prove a general averaged inequality. The example is neither a scalar multiplier nor a covariant BFSS word frame, and leaves the original signed interaction transport open.

A bounded positive scalar check complements this obstruction. In any integer number \(d\ge1\) of modes, set \(P=\frac12\sum_{i=1}^{d}(a_i^\dagger)^2\), and let \(R=(P^*P)^{1/2}\), \(U=PR^{-1}\), \(Q=\sum_i a_i^\dagger a_i\), and \(C=R\sum_i a_i^\dagger R^{-1}a_i\). On the Fischer sector \(\mathcal H_{k,\ell}\), with radial degree \(k\) and harmonic degree \(\ell\),
\[
Q=2k+\ell,\qquad
R=r_{k\ell}:=\sqrt{(k+1)(k+\ell+d/2)},\qquad
a_i\mathcal H_{k,\ell}\subset
\mathcal H_{k,\ell-1}\oplus\mathcal H_{k-1,\ell+1}.
\]
Absent sectors are omitted, and both destination \(r\)-values are smaller. Orthogonal invariance and the fixed-number multiplicity-free harmonic decomposition make \(C\) scalar on each sector; the \(d=1\) sectors have only \(\ell=0,1\), and reflection pairs the two angular weights when \(d=2\). For a unit vector in the indicated sector,
\[
\langle C\rangle
=r_{k\ell}\sum_{i,\mathrm{dest}}
\frac{\|\Pi_{\mathrm{dest}}a_iv\|^2}{r_{\mathrm{dest}}}
\ge2k+\ell,\qquad
\sum_i[a_i,U]^*[a_i,U]=2Q+2-C-C^*\le2I.
\]
This gives the degree-two annihilator bound in this scalar subclass, with equality on the vacuum, and the literal creator-row bound through range invariance. It does not bound the creator column or settle the general scalar or BFSS case. The existing focused checker proposed the subclass; the creation-route author and same reviewer separately checked the full argument, including the low-dimensional endpoints. Root also checked the scalar argument, and its author read back the exact saved paragraph and both formulas without a correction. No additional artifact or expanded numerical search was needed.

Root read every paragraph and all 70 numbered displays across the three complete sources, and the complete sole [weak-sphere review](../msg/rank-free-weak-plane-hardy-review34.md), [nonabelian-neighborhood review](../msg/nonabelian-double-block-suppression-review34.md), and [polar-carrier review](../msg/homogeneous-polar-carrier-obstruction-review34.md). The mathematical checks passed. The weak-sphere source received notation and convexity-wording corrections; the nonabelian source clarified its generator, carrier, and simple-spectrum notation before closure across crossings. Final provenance changes were read back and the source hashes matched to their sole reviews. The reviews disclose contributions during development, including root's soft angular weight and actual-state cutoff, and do not claim blind discovery. Scoped validation checks the six proof/review files and both canonical records for links, equation numbering, delimiters, whitespace, controls, and source integrity; it does not verify the original conjecture. All completion-audit judgments remain unchanged: the required full-sequence rank-energy limit, mass-removal limit, and exact low-temperature law are unproved, and no strict negation under all prescribed hypotheses has been obtained. The original goal remains active.


### Fourth inertia gap comparison

The preceding continuation committed the dimension-uniform weak-sphere Hardy theorem, nonabelian multiplicity-two suppression, and homogeneous carrier obstruction at dd535c6. This continuation reread the entire entry and prescribed problem, and used the new soft directional weight to advance the actual growing-charge comparison. The strongest result is now a same-temperature ordinary Dirichlet comparison on the whole region \(\lambda_4(\mathcal I_X)>N^{-b}\), for every fixed \(0<b<1\). The prescribed mass, coupling, full fermion fiber, and physical singlet denominator are unchanged.

The [shrinking third-gap theorem](../msg/shrinking-third-gap-charge-heat35.md) first retunes the original one-weak estimate without an opaque strong-gap constant. At threshold \(g_1=N^{-c}\), with \(0<c<1\) and \(v=1-c\), take
\[
K_1=N^{2v/3},\quad h_1=2^{-40}N^{-(1-v/3)},\quad
 a_1=N^{-c/2-v/12},\quad \eta_1=N^{-v/12},\quad
\gamma_1=\frac1{64}N^{-(1-v/6)}.
\]
The diffuse kinetic floor is of order \(N^{2+v/3}\), the physical IMS allowance is \(O(N^{1-v/3})\), and the geometric Young cost is \(O(N^{2-v/4})\). Frame Young parameters \(N^{-v/6}\sqrt{L_N}\) and \(N^{-v/12}\sqrt{L_N}\), for \(L_N=\log(100N)\), balance the two actual gap inputs. Thus, uniformly for irreducible \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le B_*N\),
\[
\log\frac{Z_E^{\{\lambda_2>N^{-c}\}}(\beta)}{Z_s(\beta)}
\le C_{c,m,I,B_*}N^{2-(1-c)/12}\sqrt{L_N}.
\]
Every label energy and temporary temperature change is retained before the original full-singlet energy bound restores the final \(\beta\).

For a shrinking third gap \(g=N^{-b}\), put \(t=1-b>0\), \(c=(2+b)/3=1-t/3\), and \(K=2^{-8}N^{t/2}\). The actual two-plane concentration partition uses low threshold \(\varepsilon=N^{-c}\). Its soft angular Hardy floor and complete IMS allowance obey
\[
\Lambda_N\ge\frac{NK}{10\varepsilon}
-C\frac{K\log^2(2K)}g\ge c_bN^{2+t/6},
\qquad
W_{\rm IMS}\le C\left(\frac1{N\varepsilon}+\frac K g\right)
=O_b(N^{(1+b)/2}).
\]
Concentrated two-plane rounding has \(K\varepsilon/g=2^{-8}N^{-t/6}\to0\), so the entire concentrated branch lies in a canonical three-block tube with strong base gap \(G=g/2\) and smaller total rank \(k\le N^{t/2}\). On its inner region \(\rho<4a_k\), use \(a_k=\sqrt{k}N^{-c/2}\), \(\eta_k=a_k/\sqrt G\). The exact full cycle Jacobian and moving normal connection yield
\[
|V_J|\le C\frac{Nk}{G},\qquad
|\nabla^h\log J|^2\le C\frac{N^2k}{G},\qquad
T[U_kf]\le(1+C\eta_k)T[f]+C\frac{Nk}{a_k\sqrt G}\|f\|^2.
\]
The complete connection row is \(C a_k^2/G\) times the vertical kinetic form, including the radial half-density amplitude. Its singular edge factors are paid by high-dimensional Hardy inequalities. No base norm, horizontal dimension, or extra inverse-gap factor enters. The target has actual minimum inertia greater than \(a_k^2/(2k)=N^{-c}/2\). The geometric relative allowance is \(O(N^{-t/12})\), the scalar Young cost is \(O(N^{2-5t/12})\), and the common frame costs \(O(N^{2-t/6}\sqrt{L_N})\). The outer tube region has \(\lambda_2>N^{-c}\), so the preceding one-weak input closes it. Full ordinary Dirichlet assembly gives
\[
\boxed{\displaystyle
\log\frac{Z_E^{\{\lambda_3>N^{-b}\}}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{2-(1-b)/36}\sqrt{L_N}.}
\]
In particular \(b=2/3\) gives exponent \(215/108\). All three physical edges, zero-edge form closure, local constancy of unordered ranks, complete coefficient fiber, and common shell labels remain in the proof.

The [four-block transfer](../msg/four-block-charge-heat35.md) extends the physical normal mechanism to six edges. Its canonical regular base has commutant \(\mathbb C^4\), ranks \((N-k,p,q,r)\), \(k=p+q+r<N/2\), and strong base gap \(g\). For a normal displacement \(Y\) in the cone \(\rho=|Y|<2\sqrt g/1024\), let \(Q_Y\) be the inertia form on the three-dimensional traceless block-scalar space. True normality and a Schur estimate give
\[
\mathcal I_{B+Y}\ge Q_Y/2\oplus(g/4)I,\qquad
\operatorname{Tr}Q_Y=\sum_{i<j}r_{ij}^2(1/n_i+1/n_j)
\ge\rho^2/k,\qquad
\lambda_3(\mathcal I_{B+Y})\ge\rho^2/(6k).
\]
Every edge radius is translated by \(a\), with its exact half-density. The displacement has norm \(\sqrt6a\); when the translated image stays in the same cone and \(a^2/(2k)<g/4\), the three edges meeting the largest block already imply the actual target gap \(\lambda_1>a^2/(2k)\). The full shape retains the orbit-cycle block, and its exact volume is
\[
J=\frac{\det_{\mathbb R}(\Gamma+C_Y-D_Y^*D_Y)}{\det_{\mathbb R}\Gamma},\qquad
\operatorname{Tr}\Gamma^{-1}\le\frac{2Nk}{g},\qquad
\dim N_B\mathcal B=16[(N-k)k+pq+pr+qr]\le16Nk.
\]
In the conjugated cross-orbit connection, with \(A_l=\Pi\operatorname{ad}_{K_l}\Pi\), the complete correction is \(-v_l\cdot\nabla-\tfrac12\operatorname{div}v_l\), where \(v_l=(DF_a)^{-1}A_lF_a-A_lY\). Generator duality controls each complete row without summing generator norms separately. The derivative row costs \(16(R+\sqrt6a)^2/g\); the amplitude row uses \(\int(D_e-1)^2r_e^{-2}|u|^2\le(225/49)\int|\nabla_eu|^2\). Their sum is bounded by \(42(R+\sqrt6a)^2/g\) times the full vertical kinetic form. Consequently, on \(R\le C_0a\),
\[
T[U_af]\le\left(1+C_{C_0}\frac a{\sqrt g}\right)T[f]
+C_{C_0}\left(1+\frac{\sqrt g}{a}\right)\frac{Nk}{g}\|f\|^2.
\]
The unbounded base retains its original induced measure. Only the normal Jacobian is flattened. Ordinary form closure retains every edge origin, the base boundary, and the radial boundary, together with every original fermion component.

The general inner-union lemma allows any \(N\)-dependent strong gap \(g>0\), smaller-rank cap \(K_N<N/2\), and common actual frame gap \(\gamma\), provided \(a_k=2\sqrt{k\gamma}\), \(a_*=2\sqrt{K_N\gamma}\), \(\sqrt6a_*\le1\), and \((C_0+\sqrt6)a_*<2\sqrt g/1024\), with component radii \(0<R_k\le C_0a_k\). Put \(\delta_*=a_*(1+g^{-1/2})\), and choose \(0<\epsilon\le1\). The resulting full Hamiltonian isometry has relative allowance at most \(C(\delta_*+\epsilon+N^{-1})\). Both its scalar allowance and, when that relative allowance tends to zero, its same-temperature logarithmic heat cost are bounded by a constant times
\[
\mathfrak B_N=
(\delta_*+\epsilon)N^2
+\frac{NK_N}{g}
+\frac{N\sqrt{K_N}}{2\sqrt{\gamma g}}
+(1+\epsilon^{-1})\frac{NL_N}{\gamma}
+N[L_N+\log(1+\gamma^{-1})]
+a_*N^{3/2}.
\]
All strong-gap and rank-cap dependence is displayed. The original quartic and mass differences are paid through \(H+B_N\ge0\); the full Yukawa difference gives the last term. Uniformizing component coefficients only on that positive shifted form avoids assuming positivity of the charged Hamiltonian. A single coordinate-defined frame and its mass-controlled shell labels work on the full canonical unordered union. No rank-type heat multiplicity is introduced.

For fixed \(g\), \(K_N=N^{5/12}\), \(a_k=\sqrt kN^{-1/3}\), and \(\gamma=N^{-2/3}/4\), the inner cost is \(O_g(N^{15/8}+N^{11/6}\sqrt{L_N})\). Partition at \(\rho=\sqrt6a_k\); the outer region has \(\lambda_3>N^{-2/3}\), and the physical IMS cost is \(O(N^{-1/3})\). The new third-gap theorem thus proves \(O_{m,g,I,B_*}(N^{215/108}\sqrt{L_N})\) heat comparison on the entire fixed-width four-block tube union with smaller total rank at most \(N^{5/12}\).

The [three-weak-direction theorem](../msg/three-weak-charge-heat35.md) supplies the missing global geometric inclusion. Suppose \(\lambda=\lambda_3(X)\), \(\lambda_4(X)\ge g\), \(N\ge4096K\), \(K\lambda/g\le2^{-80}\), and every unit vector of the actual low space has operator norm at least \(K^{-1/2}\). A maximizer of \(\operatorname{Tr}t^3\) on that three-dimensional sphere has residual \(q=t^2-(\operatorname{Tr}t^3)t-I/N\) orthogonal to the entire low space. Spectral invariance gives the exact estimate
\[
\mathcal E_X(q)=\mathcal E_X(t^2)-(
\operatorname{Tr}t^3)^2\mathcal E_X(t)
\le4\|t\|_{\rm op}^2\lambda.
\]
The rank-adapted two-root cut produces a two-block competitor at squared distance at most \(64K\lambda\). Take a nearest point \(B=\operatorname{diag}(A,C)\) in the entire two-block locus. Then \(Y=X-B\) is truly cross-normal, \(\rho^2\le64K\lambda\), and \(G=\lambda_4(B)>g/2\).

The main new step transfers the low space before claiming any cross gap. For block-diagonal \(d\) and cross-block \(c\), normality identifies the two mixed sums in
\[
\mathcal E_X(d+c)
=\mathcal E_B(d)+\mathcal E_B(c)
+\mathcal E_Y(d)+\mathcal E_Y(c)+4\mathfrak m(d,c),\qquad
\mathfrak m(d,c)=\operatorname{Re}\sum_J\langle[B_J,d],[Y_J,c]\rangle
=\operatorname{Re}\sum_J\langle[B_J,c],[Y_J,d]\rangle.
\]
If the cross gap is at least \(G\), the first expression spends half the cross energy. If there is a lower complex cross eigenpair, its two real directions plus the relative-scalar zero exhaust all three low slots, so every traceless child direction instead has gap at least \(G\). Writing \(d=d_0+d_+\), the mixed sum vanishes on the central \(d_0\), and the second expression spends half the child energy. Both cases yield \(\mathcal I_B\le2\mathcal I_X\). The two three-planes consequently have squared principal angle at most \(2\lambda/G\); every unit vector of the low space of \(B\) has operator norm greater than \(1/(2\sqrt K)\). Its relative-scalar vector forces the smaller child rank \(p\le4K\), with \(q=N-p\).

Now suppose the exceptional cross pair existed, with eigenvalue \(\lambda_{\rm c}\le2\lambda\). For its unit Hilbert–Schmidt rectangular eigenmatrix \(T:\mathbb C^q\to\mathbb C^p\), both child gaps imply
\[
G\|T^*T-I_q/q\|_{\rm HS}^2
\le4\|T\|_{\rm op}^2\lambda_{\rm c},\qquad
\|T\|_{\rm op}\le q^{-1/2}+2\sqrt{\lambda_{\rm c}/G},
\]
and hence the contradiction
\[
1=\|T\|_{\rm HS}^2
\le p\|T\|_{\rm op}^2
\le\frac{8K}{N-4K}+\frac{128K\lambda}{g}<1.
\]
This argument includes a zero cross eigenvalue and does not misclassify a possible \(M_2\) commutant as abelian by dimension alone.

The remaining two low directions are child-diagonal. If both lie in the large child, rank-adapted two-plane rounding with parameter \(4K\) gives squared child displacement \(4608K\lambda\) and two smaller ranks totaling at most \(528K\). If both lie in the small child, use ordinary three-block rounding, valid even when the rank-adapted size hypothesis fails; its squared displacement is at most \(24K\lambda\). If one lies in each child, the two-root construction gives \(512K\lambda\) per child and three smaller ranks totaling at most \(132K\). Orthogonality to the first cross displacement produces a four-block competitor at squared distance at most \(4672K\lambda\), with three smaller ranks totaling at most \(532K\).

A nearest point in the entire four-projector locus has the same unordered ranks. Conditional expectation of its four minimal projectors onto the competitor's commutant has aggregate squared error at most \(16(4672K\lambda)/g<1/4\); rounding at \(1/2\) preserves all four ranks. Membership in the four-projector locus, together with the fourth-eigenvalue gap, forces the full commutant to be exactly \(\mathbb C^4\). Orbit stationarity supplies final true normality. The result is a canonical four-block endpoint, at squared distance at most \(4672K\lambda\), with strong gap greater than \(g/2\). Its small normal radius makes the endpoint unique and smooth by the established general-block tube theorem. No derivative of the cubic maximizer, preliminary flag, or ordering enters the actual partition.

For fixed \(g\), use \(\varepsilon=N^{-2/3}\), \(K=2^{-10}N^{5/12}\), and three invariant angle cutoffs in \(\lambda_3/\varepsilon\) and \(\sqrt K\mu\). The diffuse branch has floor \(NK/(10\varepsilon)-20K\log^2(8K)/g\ge c_gN^{25/12}\). The concentrated branch lies in the proved four-block tube, while the high branch has \(\lambda_3>N^{-2/3}\). Their physical IMS allowance is at most \(32/(N\varepsilon)+8K/g\). Splitting half the diffuse floor leaves an ambient scalar oscillator with every original fermion and carrier direction. The other two branches have the same \(N^{215/108}\sqrt{L_N}\) allowance. Isometric min--max proves the full \(\lambda_4>g\) comparison, without operator monotonicity of the exponential or a sum over flags.

The explicit inner-union budget also permits a shrinking fourth gap. For \(t=1-b>0\), take \(c=1-t/3\), \(g=N^{-b}\), \(G=g/2\), \(\varepsilon=N^{-c}\), \(K=2^{-10}N^{t/2}\), and the full four-block rank cap \(K_N=N^{t/2}\). In the inner-union lemma use \(\gamma=N^{-c}/4\), \(a_k=\sqrt kN^{-c/2}\), and \(\epsilon=N^{-t/6}\sqrt{L_N}\). Its geometric relative error is \(O(N^{-t/12})\), and its geometric scalar terms are \(O(N^{2-t/2}+N^{2-5t/12})\); the frame costs \(O(N^{2-t/6}\sqrt{L_N})\). The outer four-block tube branch and the global high branch use the third-gap theorem at exponent \(c\), whose cost is \(O(N^{2-t/108}\sqrt{L_N})\). The diffuse floor is \(c_bN^{2+t/6}\), and the IMS cost is \(O_b(N^{(1+b)/2})\). Thus
\[
\boxed{\displaystyle
\log\frac{Z_E^{\{\lambda_4>N^{-b}\}}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{2-(1-b)/108}\sqrt{L_N},
\qquad0<b<1.}
\]
This uses the varying-rank-cap inner lemma, not the specialized fixed-gap four-block theorem outside its stated rank cap. Its geometry and constants remain explicit throughout.

For either new whole-region theorem, let \(p_E\) be any actual carrier law with \(\sum_Ep_Eq_E^2\le C_qN^2\). Split at \(q_E=BN\) at fixed \(B\); the head has the proved subquadratic heat cost, while the ambient arbitrary-degree bound gives normalized tail at most \(C_{m,I}C_q/B^2+C_q\log(N^2-1)/(BN)\). Taking \(N\to\infty\) and then \(B\to\infty\) makes the weighted positive heat defect vanish. The actual fixed-color deletion law has precisely this moment bound. No hard charge cutoff, extra carrier division, or substitution of a charged Gibbs state for the actual corner state is made.

The new estimates do not cover the \(b=1\) endpoint and are not uniform as \(b\uparrow1\). Thus the actual Gaussian localization at \(\lambda_1>a/N\) still does not combine directly with them. More than three low directions permit simultaneous low child and cross modes that the present parity argument does not classify. These are remaining mechanisms to investigate, not evidence that the required full-sequence rank-energy, mass-removal, or exact low-temperature limits exist or fail. Every completion-audit judgment remains unchanged.

Root read every paragraph and all 93 numbered displays across the three complete sources, followed by the complete sole [third-gap review](../msg/shrinking-third-gap-charge-heat-review35.md), [four-block review](../msg/four-block-charge-heat-review35.md), and [three-weak review](../msg/three-weak-charge-heat-review35.md). All mathematical and domain checks passed. The final source changes clarified branch and shell notation, general-inner scope, and completed provenance; they were read back. The four-block author also read this entire synthesis and the three new status paragraphs, confirmed the budgets and shrinking-gap application, and identified two radius conditions that are now explicit. Each review records participation during development and distinguishes the subsequent full audit from blind discovery. The final source hashes match their sole reviews. Scoped validation covers the six new proof/review files and both canonical records for equation numbering, links and anchors, delimiters, controls, whitespace, and file integrity. These document checks supplement the derivation and full audits; they do not prove the original conjecture. This continuation is progress, with the original goal active and no claim of a full-sequence rank-energy limit, mass-removal limit, or proof or strict disproof of the specified \(14/5\) law and exact coefficient.


### Near-critical inertia comparison and nonabelian tube

Continuation 36 reread the complete entry and prescribed problem and kept the original fixed-mass, full-singlet rank limit as the main task. The preceding continuation is verified progress: its three complete proofs and reviews were committed as `a7f4fb9`. The new work removes the restriction to a fixed exponent below the critical inertia scale and handles the first concentrated noncommutative commutant. None of the three prescribed limits or the exact low-temperature law is inferred from this local and Dirichlet progress.

The [near-critical comparison](../msg/near-critical-inertia-charge-heat36.md) first proves the following uniform statement. Fix the original mass, a positive compact inverse-temperature interval, and an adjoint-degree budget \(s\le B_*N\). Put
\[
L=\log(100N),\qquad f=N^{o(1)},\qquad
r=\frac f{L^8}\longrightarrow\infty,\qquad \nu=r^{-1/30}.
\]
For every allowed irreducible carrier, with the original complete fermion fiber and ordinary Dirichlet domain,
\[
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_4>f/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2\nu.
\]
The constant is independent of the sequence \(f\), while the eventual starting rank may depend on it. The numerator is the multiplicity trace, without multiplication or division by the carrier dimension. The denominator is the unrestricted original singlet trace at the same rank, mass, coupling, and inverse temperature.

The explicit scales are
\[
F_0=Lr^{1/15},\quad F_1=L^2r^{1/5},\quad
F_2=L^4r^{7/15},\quad F_3=L^8r=f.
\]
At level \(j=1,2,3\), use \(g=F_j/N\), \(\varepsilon=F_{j-1}/N\), \(K=AF_{j-1}\), base gap \(G=g/2\), and common frame gap \(\gamma=\varepsilon/4\). Here \(A\) is fixed sufficiently large in terms of \(m,I,B_*\). Every adjacent ratio satisfies
\[
\frac{F_j}{F_{j-1}^2}=r^{1/15},\qquad
\frac{F_{j-1}}{\sqrt{F_j}}=\nu,\qquad
\sqrt{\frac L{F_0}}=\nu,\qquad
\frac{K\varepsilon}{g}=A\nu^2\longrightarrow0.
\]
These identities meet every fixed geometric margin and keep all ranks \(N^{o(1)}\). No uniformity is imported by substituting a varying exponent into an earlier fixed-exponent theorem.

The spectral and direction cutoffs have physical IMS allowance \(C/(N\varepsilon)+CK/g\). In a diffuse branch, the exact one-direction or weak-sphere Hardy bound gives a positive floor \(cNK/\varepsilon=cAN^2\), with subtraction \(CKg^{-1}\log^2(8K)=o(N^2)\). Half that floor leaves the complete ambient oscillator heat comparison. One fixed sufficiently large \(A\) therefore suppresses the bad branch by \(e^{-N^2}\); a superquadratic floor and an additional diverging concentration parameter are unnecessary.

In the concentrated one-weak branch, releasing the old specialized relation between cutoff and concentration permits \(a^2=64K\varepsilon\). Source radius and transferred radius remain fixed multiples of \(a\), while the actual target inertia is greater than \(a^2/(32K)=2\varepsilon\). At higher levels the already proved three-block and four-block maps use the actual rank of each component. The complete normal Jacobian, moving connection, full signed Yukawa difference, shell energy, and ordinary form-domain passage give the common normalized allowance
\[
\mathfrak e(E,F)=
\frac E{\sqrt F}+\frac EF+\frac1{\sqrt F}
+\frac E{\sqrt N}+\frac EN
+\sqrt{\frac LE}+\frac LN,
\qquad E=F_{j-1},\quad F=F_j.
\]
Every term is \(O_A(\nu)\). In particular the physical common-frame cost is \(CNL/\gamma\), so its optimized relative cost is \(C\sqrt{L/E}\). The word logarithm occurs once; neither the carrier dimension nor the shell labels introduce another one. Ordinary IMS and min–max combine at most four branches per level and restore the original temperature after paying its energy shift.

The power \(L^8\) is a sufficient margin from these three successive squarings. Balancing a relative error \(\nu\) gives \(F_0=L\nu^{-2}\), then \(F_j=F_{j-1}^2\nu^{-2}\), hence \(F_3=L^8\nu^{-30}\). This is a derivation of the current budget, not an optimality theorem. The existing actual Gaussian-bridge bound still contains \(\exp(-6N+2\tau\Lambda)\). With a quadratic energy cutoff \(\Lambda\) and \(\tau\) of order \(f/N\), that particular estimate does not give localization for a growing \(f\). It is an obstruction to that estimate's use, not a counterexample to actual Gibbs localization.

The next geometric input is [four-weak small-sector rounding](../msg/four-weak-small-sector-rounding36.md). Its two new structural estimates hold at any separated weak dimension \(\ell\). At a truly normal nearest two-block tuple, decompose the low spectrum into \(a\) diagonal directions and \(b\) cross directions, with \(a+b=\ell\). Normality identifies the two mixed commutator sums. Restricting first away from the low cross space leaves an \(a\)-dimensional intersection with the original weak space; restricting away from the noncentral diagonal low space leaves a \((b+1)\)-dimensional intersection. The respective strong parity summands pay the mixed term, and restricted min–max gives
\[
\lambda_\ell(\mathcal I_B)
\le\frac{\varepsilon}{1-32\|X-B\|^2/G}
\le2\varepsilon,
\qquad G=\lambda_{\ell+1}(\mathcal I_B)>g/2.
\]
This does not assert \(\mathcal I_B\le2\mathcal I_X\) when both parity summands have weak noncentral directions.

For a unit weak vector \(w\) of \(B\), write \(t=\|w\|_{\rm op}\). Keeping \(t\) in the perturbation bound \(\|L_{X-B}w\|\le2\|X-B\|t\) yields
\[
1\le[\sqrt K(1+a)+a]t+(\sqrt K+1)e,
\qquad a=\frac{2\|X-B\|}{\sqrt g},\quad e=\sqrt{2\varepsilon/g}.
\]
Thus concentration transfers as \(t>1/(2\sqrt K)\) when \(K\varepsilon/g\) is small, without an extra factor of \(K\). Applied to the relative scalar it gives smaller rank \(p\le4K\). A direct kernel variant even gives \(p<2K\) under its stated numerical margin.

The other general estimate uses the Hermitian dilation of a rectangular matrix \(T\). The scalar Lipschitz property of absolute value in Hilbert–Schmidt commutator norm gives
\[
\mathcal E_A(\sqrt{TT^*})+\mathcal E_C(\sqrt{T^*T})
\le2\sum_J\|A_JT-TC_J\|^2.
\]
For \(\|T\|_{\rm HS}=1\), if the rank-\(q\) child has traceless gap \(h\) and \(p\le q\), then
\[
\sum_J\|A_JT-TC_J\|^2\ge\frac h2(1-p/q).
\]
There is no small-rank factor on the cross energy. This rules out a weak cross pair joining a small block to a much larger irreducible one.

For four weak directions, the first two-block split has either zero or two real weak cross directions. In the former case refine only the large child's remaining one, two, or three weak directions. In the latter case the sole child weak direction must belong to the large child; cutting it and using the rectangular estimate removes every low pair connecting the surviving large block. The remaining weak pair between small blocks is retained. Orthogonal displacement bookkeeping gives a coarse competitor at squared distance at most \(37440K\varepsilon\), with total smaller rank at most \(2132K\).

A separate constrained-nearest minimization fixes that coarse rank and requires the large and cross gaps to be at least \(g/16\). Perturbation from \(X\) puts the fourth eigenvalue below \(g/16\) and the fifth above \(g/2\), so both constraints are strictly inactive. Its first variations restore true cross normality. The now fully gapped cross summand gives the stronger global normality inequality and leaves exactly three small-child weak directions of energy at most \(2\varepsilon\).

The small child is completed without concentration. For a rank-\(n\) tuple with \(\lambda_3\le u\), \(\lambda_4\ge h\), and \(nu/h\le2^{-40}\), the full weak-sphere cubic cut and nearest two-block normality give squared displacement at most \(nu\). If its cross summand is strong, ordinary child rounding produces four abelian blocks at total cost at most \(7nu\). If a weak cross pair remains, both children are strongly gapped. The squared-density estimate forces their ranks equal, and gives \(\sigma_{\min}(T)^2\ge1/(2d)\). The sign-function commutator bound for the Hermitian dilation controls the polar unitary:
\[
\sum_J\|A_JU-UC_J\|^2
\le\sigma_{\min}(T)^{-2}\lambda_{\rm c}\le2d\lambda_{\rm c}.
\]
Averaging the matched children produces an exact multiplicity-two tuple at total cost at most \(2nu\). The positive fourth gap forces its entire commutant to be \(M_2\). Rank two is handled directly by the color trace identity, without invoking an undefined fourth child eigenvalue.

Applying this completion inside the coarse small sector adds at most \(14k\varepsilon\). A final compact minimization over unitary conjugates of the actual coefficient algebra restores full first-variation normality. Under
\[
N\ge32768K,\quad K\varepsilon/g\le2^{-100},\quad
\lambda_4(\mathcal I_X)\le\varepsilon,\quad
\lambda_5(\mathcal I_X)\ge g,
\]
and concentration of every unit direction in the four-dimensional weak space, the endpoint satisfies
\[
\|X-\widehat B\|^2\le67288K\varepsilon,\qquad
\lambda_5(\mathcal I_{\widehat B})>g/2,\qquad
\operatorname{Comm}(\widehat B)=\mathbb C^5
\ \text{or}\ \mathbb C\oplus M_2,
\qquad k\le2132K.
\]
One irreducible block has rank \(N-k>N/2\). In the noncommutative case normality is zero partial trace over the multiplicity factor together with orbit normality. The geometric existence theorem alone does not claim a unique or smooth endpoint.

The separate [nonabelian normal-tube proof](../msg/nonabelian-normal-tube36.md) supplies that canonical geometry. At a base with commutant \(\mathcal A=\mathbb C\oplus M_2\) and gap at least \(g\), conditional expectation of a nearby competitor's matrix units has error \(O(\|B'-B\|/\sqrt g)\). Sequential projection rounding gives errors \(2\delta,10\delta,12\delta\). The off-diagonal matrix-unit corner is nonzero; this identifies the two projections belonging to the matrix summand, rather than merely counting three minimal projections. Polar rounding supplies exact off-diagonal units with error \(28\delta\), preserving both represented ranks.

The unscaled intertwiner
\[
M=P'P+\frac12\sum_{i,j=1}^2E'_{ij}E_{ji}
\]
has \(\|M-I\|\le50\delta\) and \(\|[B,M]\|\le5\|B'-B\|\). Its polar unitary and small logarithm give a tangent-plus-remainder decomposition of the chord, with remainder at most \(6000\|B'-B\|^2/\sqrt g\). Therefore every true normal \(Y\) obeys
\[
\|B+Y-B'\|^2\ge\|Y\|^2+
\left(1-2^{14}\frac{\|Y\|}{\sqrt g}\right)\|B'-B\|^2
\]
for near competitors; the triangle inequality covers farther ones. At radius \(2^{-16}\sqrt g\), the base is uniquely nearest in the entire closed locus admitting the represented algebra, including other rank types and all degenerations.

The regular associated-bundle chart uses the full normalizer Lie algebra \(\mathcal A_{\rm sa}+(\mathcal A^c)_{\rm sa}\). Its tangent splits orthogonally into fixed-algebra tuple variations and horizontal orbit directions. The true normal is exactly
\[
\mathbb E_{\mathcal A^c}(Y_I)=0\quad\text{for all }I,
\qquad \sum_I[B_I,Y_I]=0.
\]
The chord estimate gives \(\|S_Y\|\le2^{14}\|Y\|/\sqrt g<1/4\), hence a smooth injective normal map and gauge-equivariant inverse. The whole-\(M_2\) case has the same constants, with its appropriate fourth gap; rank two is the singleton locus and uses no nonexistent inertia index.

Finally, rounding four orthogonal commuting projections into \(\mathbb C\oplus M_2\) would give four nonzero orthogonal projections there. The sequential errors \((2,10,50,250)\delta\) prove this is impossible at distance below \(\sqrt g/250\). Consequently the new nonabelian tube and the five-block abelian tube are disjoint when both are restricted to radius \(2^{-16}\sqrt g\). This quantitative separation permits a common physical transfer on the two canonical type families without introducing a type label.


The [matrix radial transfer](../msg/nonabelian-matrix-radial-transfer36.md) then supplies the nonabelian physical map. For a real \(v\times3\) matrix \(Y\) of full column rank, write \(G=Y^TY\) and set
\[
F_a(Y)=Y+aYG^{-1/2},\qquad
\sigma_i(F_a(Y))=\sigma_i(Y)+a.
\]
Its inverse derivative contracts every Euclidean direction, but that fact alone does not control the half-density drift. The exact determinant is
\[
J_a=\prod_i\left(\frac{\sigma_i+a}{\sigma_i}\right)^{v-3}
\prod_{i<j}\frac{\sigma_i+\sigma_j+2a}{\sigma_i+\sigma_j}.
\]
The radial density \(w=\prod_i\sigma_i^{v-3}\prod_{i<j}|\sigma_i^2-\sigma_j^2|\) has half-density potential
\[
V_w=\frac{(v-3)(v-5)}4\sum_i\sigma_i^{-2}
-\frac12\sum_{i<j}\left[(\sigma_i-\sigma_j)^{-2}+(\sigma_i+\sigma_j)^{-2}\right].
\]
The negative real-root terms must be retained. On translating all three singular values, difference roots cancel and the complete potential change is
\[
C_a=-\frac{(v-3)(v-5)}4\sum_i f_a(\sigma_i)
+\frac12\sum_{i<j}f_{2a}(\sigma_i+\sigma_j),
\quad f_a(x)=x^{-2}-(x+a)^{-2}.
\]
Convexity gives \(f_{2a}(x+y)\le[f_a(x)+f_a(y)]/8\), hence \(C_a\le0\) for \(v\ge6\). The exact half-density isometry therefore contracts the complete flat kinetic form, including every angular and coefficient direction. Positive singular-value collisions are regular in the Gram-matrix formula. The rank-deficient set has codimension \(v-2>2\) and zero local \(H^1\) capacity, so ordinary source form closure supplies zero trace at the translated boundary without deleting any physical source states.

The matrix vector field \(YG^{-1}\) has divergence \((v-4)\operatorname{Tr}G^{-1}\) and squared norm \(\operatorname{Tr}G^{-1}\). Thus
\[
\int\operatorname{Tr}G^{-1}|u|^2
\le\frac4{(v-4)^2}\int|\nabla u|^2,
\qquad
\int|\nabla\log J_a|^2|u|^2
\le\frac{256}{25}\int|\nabla u|^2\quad(v\ge9).
\]
The actual embedded multiplicity-two normal fiber is the orthogonal product of a cross fiber of real dimension \(16(N-q)q\) and \(V_A\otimes\mathbb R^3\), with \(q=2d\) and \(\dim V_A=8d^2+1\ge9\). Apply scalar radial translation to the cross factor and the matrix shift to the internal factor. The total displacement is \(2a\). Their inverse derivatives fix their respective logarithmic-density gradients, so the full orbit connection, even when it mixes these factors, has an exact first-order and half-divergence conjugation formula. The complete generator-row bound \(g^{-1/2}\), followed by the matrix Hardy inequality, gives a physical correction at most
\[
53\frac{(R+2a)^2}{g}\,T_{\rm vert}.
\]
There is no separate sum over orbit generators or carrier dimensions.

For a normalized internal \(\mathfrak{su}(2)\) generator the weak form is \(4(\operatorname{Tr}G\,I-G)/q\). Its shifted internal floor is strictly greater than \(8a^2/q\). The relative scalar can mix with these three generators; a reverse triangle estimate for the shifted cross factor controls that mixing and gives the full four-dimensional weak floor \(a^2/(2q)\). Actual true-normal Schur estimates then give
\[
\lambda_4(\mathcal I_{B+Y})\ge\frac{\rho^2}{8q},\qquad
\lambda_1(\mathcal I_{B+F_a(Y)})>\frac{a^2}{4q}
\]
on the stated small cone. Only this weak normalization uses the child rank \(q\); the original physical kinetic coefficient remains \(1/(2N)\).

The five-block companion shifts its ten true normal edges. Its flat form also contracts, and edge Hardy inequalities give the complete connection constant \(42\). The weak trace has the same lower bound \(\rho^2/q\); the four edges meeting the intrinsic largest block give the stronger actual target gap \(a^2/(2q)\). Both types are therefore treated together with maximum displacement \(\sqrt{10}a\).

The canonical union uses base fifth gap greater than \(g\), total smaller rank \(q\le Q<N/2\), and source radius \(r_0=2^{-20}\sqrt g\), with an injective enlarged tube of radius \(2r_0\). The complete tangent splits into fixed-algebra variations and actual horizontal orbit directions. Its Gram inverse trace and normal dimension satisfy
\[
\mathcal R\le\frac{2Nq}{g},\qquad D\le16Nq.
\]
The full shape matrix retains the orbit-cycle block and has \(\operatorname{Tr}S_Z^2\le6N|Z|^2/g\). Both strata are minimal: their stabilizers have no fixed normal vector. With \(P_Y=\Gamma+C_Y-D_Y^*D_Y\), the exact normal Jacobian is \(J_{\rm geo}=\det P_Y/\det\Gamma\). Its unconstrained derivative bounds and actual moving-normal derivative give, without a base cap, horizontal row \(CN^2q/g\) and vertical potential \(CNq/g\). No base volume is flattened. For source radius \(R\le C_0a\), the full original kinetic comparison is
\[
T[U_a\psi]\le
\left(1+C_{C_0}\frac a{\sqrt g}\right)T[\psi]
+C_{C_0}\left(1+\frac{\sqrt g}{a}\right)\frac{Nq}{g}\|\psi\|^2.
\]
This retains all horizontal drift, connection amplitude, ordinary boundary, and full-Fock contributions.

Choose \(a_q=\sqrt{8q\gamma}\), \(a_*=\sqrt{8Q\gamma}\), \(R_q\le C_0a_q\), with \(\sqrt{10}a_*\le1\) and \((C_0+\sqrt{10})a_*<2r_0\). All actual target first gaps exceed \(2\gamma\). A single full-carrier frame and its paid shell labels work on both disjoint type families. For \(0<\xi\le1\), set \(\delta_*=a_*(1+g^{-1/2})\). The complete relative allowance is \(C(\delta_*+\xi+N^{-1})\), and the scalar and same-temperature heat allowances are bounded by a constant times
\[
\mathfrak B_N=(\delta_*+\xi)N^2
+\frac{NQ}{g}+\frac{N\sqrt Q}{\sqrt{8\gamma g}}
+(1+\xi^{-1})\frac{NL}{\gamma}
+N[L+\log(1+\gamma^{-1})]+a_*N^{3/2}.
\]
The size hypotheses and the stated small relative allowance are required. All dependence on the strong gap, rank cap, frame gap, and Young parameter is displayed. The original quartic and mass terms are controlled through the common nonnegative coercive shift; the final term pays the full signed Yukawa difference. Rank, flag, Pauli frame, and commutant type add no heat multiplicity.

For the entire tube, set \(\gamma=\varepsilon/4\) and \(a_q=\sqrt{2q\varepsilon}\), and split at \(\rho=2a_q\). The inner support has \(\rho<4a_q\), the outer branch has actual \(\lambda_4>\varepsilon\), and physical IMS costs at most \(1/(8N\varepsilon)\). At fixed \(g\), take \(Q=N^{5/12}\), \(\varepsilon=N^{-2/3}\), and \(\xi=N^{-1/6}\sqrt L\). The inner cost is \(O_g(N^{15/8}+N^{11/6}\sqrt L)\); the preceding whole fourth-gap theorem bounds the outer branch by \(O(N^{2-1/324}\sqrt L)\). Thus the entire mixed canonical tube union has that latter same-temperature subquadratic growing-charge heat cost.


The mixed geometry and transport close the [whole fifth-gap endpoint](../msg/near-critical-inertia-charge-heat36.md#fifth-gap-extension). Put \(r_5=f/L^{16}\to\infty\), \(\nu_5=r_5^{-1/62}\), and
\[
F_j=L^{2^j}\nu_5^{-(2^{j+2}-2)},\qquad 0\le j\le4.
\]
Then \(F_4=f\), \(F_j/F_{j-1}^2=\nu_5^{-2}\), and \(\sqrt{L/F_0}=\nu_5\). At the new fourth level choose \(g=F_4/N\), \(\varepsilon=F_3/N\), \(K=AF_3\), \(G=g/2\), \(Q=2132K\), and \(\gamma=\varepsilon/4\). The four-dimensional soft-sphere parameter is exactly \(s_{4,K}=\log(6\pi K^{3/2})\); its diffuse floor is
\[
\frac{NK}{10\varepsilon}-\frac{20K}{g}s_{4,K}^2
=\left(\frac A{10}-o(1)\right)N^2.
\]
A fixed large \(A\) suppresses that branch. The concentrated branch uses four-weak rounding at weak energy \(2\varepsilon\), so its squared normal distance is at most \(134576K\varepsilon\) and it lies in the common canonical tube eventually. With \(a_q=\sqrt{2q\varepsilon}\), the maximum ratio is \(a_*/\sqrt G=\sqrt{8528A}\,\nu_5\). The mixed inner budget with \(\xi=\sqrt{L/F_3}\) is \(O_{m,I,B_*}(N^2\nu_5)\).

The remaining high and tube-outer branches are both contained in \(\{\lambda_4>F_3/N\}\). Its normalized old parameter is exactly \(F_3/L^8=r_5^{15/31}\), so the preserved fourth-gap theorem gives the same allowance, because \((r_5^{15/31})^{-1/30}=\nu_5\). Ordinary IMS therefore proves
\[
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_5>f/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2(f/L^{16})^{-1/62}=o(N^2).}
\]
Its constant is independent of the subpolynomial sequence \(f\); the eventual rank can depend on it. The sharper \(L^8\) fourth-gap theorem remains separately available. For either theorem, the actual fixed-color deletion charge law has \(\sum p_Eq_E^2\le C_qN^2\). A fixed head at \(q_E\le BN\), followed by the ambient arbitrary-degree tail, gives normalized residual at most \(C_{m,I}C_q/B^2+C_q\log(N^2-1)/(BN)\). Taking rank first, then \(B\to\infty\), makes the actual-law weighted positive heat defect vanish. This does not assign an actual position probability to either retained region.

A separate bounded probe did obtain a new actual-state estimate. The [centrifugal Gibbs localization proof](../msg/centrifugal-gibbs-localization36.md) retains the negative term discarded when earlier radial maps were used only as kinetic contractions. For the actual unrestricted charged Gibbs state \(\rho_E\), uniformly at degree \(q\le BN\), assume
\[
e=e_N\to\infty,\qquad e,F=N^{o(1)},\qquad F/e^3\to\infty.
\]
Then
\[
\boxed{\displaystyle
\sup_{\beta\in I,\ q\le BN}
\Pr_{\rho_E}\{\lambda_1\le e/N,\ \lambda_2\ge F/N\}
\longrightarrow0.}
\]
The probability uses the original full interacting trace, the full original fermion fiber, the same charge representation and mass, and no added carrier factor. It is not a probability asserted for a conditional corner state.

Set \(\varepsilon=e/N\), \(g=F/(2N)\), and \(K=Ae\), with fixed \(A\ge1\). Four invariant cutoffs include both the lower first-eigenvalue and upper second-eigenvalue transitions, then divide the low/strong overlap by the lowest eigenvector's operator norm. Their physical IMS allowance is
\[
w_N\le C\left(e^{-1}+F^{-1}+N K/F\right).
\]
The diffuse branch's Hardy floor is \((81A/256)N^2\), so the actual \(O(N^2)\) kinetic mean bounds its cutoff probability by \(C_{m,I,B}/A+o(1)\). This is an actual-state use of the floor, not an ambient heat normalization argument.

In a concentrated branch the final canonical nearest two-block base has smaller rank \(k\le32K\), true normal radius
\[
r^2\le\frac{4pq}{N}\lambda_1<8k e/N,
\qquad D=16pq\ge8Nk.
\]
Use \(a_k^2=8ke/N\), so the entire selected source has \(r<a_k\). After flattening the normal Jacobian and radial density, the scalar centrifugal coefficient is \(c_D=(D-1)(D-3)/4\). Exact radial translation gives
\[
\begin{aligned}
T_v[\mathcal U_k u]-T_v[u]
&=-\frac1{2N}\int\left[r^{-2}-(r+a_k)^{-2}\right]
\left(|\nabla_\omega v|^2+c_D|v|^2\right)\\
&\le-\frac3{16}\frac{N^2k}{e}\|\psi\|^2.
\end{aligned}
\]
The complete physical metric and Jacobian leave this decrease intact, adding relative kinetic cost \(C\sqrt{ke/F}\) and scalar cost \(CN^2[k/F+\sqrt{k}/\sqrt{eF}]\). The scalar terms consume at most half the gain, uniformly in \(k\), because their ratios to \(N^2k/e\) tend to zero. Original quartic, scalar-mass, and full signed Yukawa differences cost a constant times \(a_k\) against the actual positive moments and a smaller scalar remainder.

The remaining rank dependence is removed by a trial density that performs the isometric radial intervention in rank component \(k\) only with probability \(k^{-1/2}\). Then
\[
k^{-1/2}\sqrt{ke/F}=\sqrt{e/F},\qquad
k^{-1/2}a_k=\sqrt{8e/N},\qquad
k^{-1/2}k=\sqrt k\ge1.
\]
Thus the positive errors are paid by the actual total \(O(N^2)\) kinetic and multiplication moments, while the negative term retains at least \(cN^2/e\) times the concentrated cutoff probability. No estimate of a position-dependent transverse kinetic projection is assumed.

Cutoff pinching into at most \(2N\) branches loses at most \(\log(2N)\) entropy. Each randomized intervention is a mixture of the identity with an isometry, and mixture concavity needs no orthogonality of its image to the other branches. The trial remains in the same original charged Hilbert space. Gibbs minimality therefore gives the quantitative total event bound
\[
\frac{C_{m,I,B}}A+C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac{Ae^2}{NF}+\frac{e\log(2N)}{N^2}+\frac1{N^2}
\right].
\]
The constant is independent of \(A\); only the eventual geometric threshold can depend on fixed \(A\). First taking rank to infinity, then \(A\to\infty\), proves the actual probability theorem. Source origins, cutoff transition shells, ordinary domains, finite-energy entropy, and the unchanged external carrier are all retained.

The complement \(\lambda_2<F/N\) is still open. The new actual probability theorem therefore does not localize the full charged Gibbs state into either near-critical fourth- or fifth-gap region. It supplies a distinct variational mechanism that could be tested on more weak directions, while the need to control their remaining complement stays explicit. The logarithmic endpoint powers are sufficient bounds of the present scheme, not universal obstructions. No unrestricted growing-charge comparison, full leading rank-defect estimate, complete-sequence planar energy, mass-removal limit, or prescribed \(14/5\) law and exact coefficient is proved or strictly disproved by this batch.


Root read every paragraph and all 165 numbered displays across the five complete proofs, followed by the complete sole [four-weak rounding review](../msg/four-weak-small-sector-rounding-review36.md), [nonabelian geometry review](../msg/nonabelian-normal-tube-review36.md), [physical radial review](../msg/nonabelian-matrix-radial-transfer-review36.md), [combined near-critical review](../msg/near-critical-inertia-charge-heat-review36.md), and [actual Gibbs review](../msg/centrifugal-gibbs-localization-review36.md). Every full-source audit passed. Final changes clarified zero-energy inequalities, child-rank notation, ordinary branch domains, the second-eigenvalue cutoff, and completed provenance; they were read back, and each frozen proof hash matches its sole review. Shared development and subsequent complete verification are disclosed, without claiming blind independent discovery.

The near-critical and actual-Gibbs authors separately read this entire synthesis and the changed status overview, five result paragraphs, completion row, and next direction. Their checks passed; one wording correction in the geometric derivative description was incorporated. Scoped document validation covers all twelve changed proof, review, and canonical files: all 165 sequential source tags, unescaped mathematical delimiters, local links and heading anchors, the five proof/review hash matches, control characters, and whitespace. These checks supplement the full mathematical and domain audits. This continuation is verified progress, the original goal remains active, and every incomplete judgment in the completion audit remains unchanged.


### Centrifugal Gibbs localization at fixed weak dimension

Continuation 37 extends the actual-state centrifugal mechanism to every fixed weak inertia dimension. The [assembled Gibbs theorem](../msg/multiweak-centrifugal-gibbs37.md) keeps the original mass, full fermion fiber, signed interaction, external representation, and unrestricted interacting Gibbs denominator. For fixed \(\ell,m,B\) and a compact positive inverse-temperature interval \(I\), it proves
\[
e\to\infty,\qquad e,F=N^{o(1)},\qquad F/e^3\to\infty
\quad\Longrightarrow\quad
\sup_{\beta\in I,\ E\subset\mathrm{ad}^{\otimes s},\ s\le BN}
\Pr_{\rho_E}\{\lambda_\ell\le e/N,\ \lambda_{\ell+1}\ge F/N\}
\longrightarrow0.
\]
This is a probability under the actual charged Gibbs state. It is not an identification of a Dirichlet partition-function ratio with an ambient position probability, nor an estimate for an arbitrary conditioned corner state.

The [general coarse-rounding proof](../msg/fixed-weak-coarse-rounding37.md) first removes the need to classify every small commutant. Its explicit constants are
\[
A_\ell=\frac{64(8^\ell-1)}7,\qquad
B_\ell=\frac{4(4^\ell-1)}3,\qquad
\delta_\ell=2^{-100-4(\ell-1)}.
\]
Assume \(N\ge4B_\ell K\), \(K\varepsilon/g\le\delta_\ell\), \(\lambda_\ell\le\varepsilon\), \(\lambda_{\ell+1}\ge g\), and operator norm at least \(K^{-1/2}\) for every Hilbert--Schmidt unit vector in the weak space. The nearest initial two-block cut has smaller rank at most \(4K\). Only its large child's weak count is recursively refined. That count is at most \(\ell-1\), with inherited parameters \((4K,2\varepsilon,G)\) and \(G>g/2\). Orthogonal squared displacements and complementary ranks yield the recurrences underlying the displayed constants.

The rectangular square-root commutator estimate excludes weak cross directions connecting the final large block to the small sector, without a bound on the original weak cross multiplicity. All remaining weak directions can therefore be grouped into one small sector. Constrained nearest-point minimization at the resulting coarse rank has strictly inactive large and cross gap constraints, so its residual is truly cross-block and orbit normal. At the endpoint \(B=A_{N-k}\oplus D_k\), both those gaps exceed \(g/2\), \(\lambda_\ell(\mathcal I_B)\le2\varepsilon\), and the preliminary bound is \(\rho^2=\|X-B\|^2\le A_\ell K\varepsilon\). The small tuple retains arbitrary weak spectrum and noncommutative multiplicities.

An exact identity improves this preliminary radius. Let \(t_0\) be the unit relative scalar of the coarse flag and \(Y=X-B\). Since \([B_J,t_0]=0\) and \(\sum_J[B_J,Y_J]=0\), Jacobi gives
\[
\mathcal I_Xt_0=\mathcal I_Yt_0,\qquad
E_0=\langle t_0,\mathcal I_Xt_0\rangle
=\frac{N\rho^2}{k(N-k)},\qquad
\|\mathcal I_Yt_0\|^2\le4\rho^2E_0.
\]
Splitting by the actual low spectral projector of \(X\), rather than a putative exact small commutant, gives \(E_0\le\varepsilon+4\rho^2E_0/g\). The preliminary radius is far below \(g/8\), so
\[
\rho^2\le\frac{2k(N-k)}N\varepsilon\le2k\varepsilon.
\]
Furthermore \(\|(1-P_{S_X})t_0\|^2\le2\varepsilon/g\). Applying the original concentration to \(P_{S_X}t_0\) shows
\[
\|t_0\|_{\rm op}
\ge\frac{\sqrt{1-2\varepsilon/g}-\sqrt{2K\varepsilon/g}}{\sqrt K}
>\frac1{\sqrt{2K}}.
\]
Since its squared operator norm is \((N-k)/(Nk)\le1/k\), the same endpoint has \(k<2K\) and \(\ell\le k^2<4K^2\). These improved final bounds retain the original dimension-dependent existence assumptions; they do not justify dropping the earlier size or spectral-ratio thresholds.

The [coarse normal-tube and transfer proof](../msg/coarse-block-normal-transfer37.md) makes this endpoint canonical. For a base with irreducible large block and both large traceless and rectangular cross gaps greater than \(G\), use the coarse algebra \(\mathbb CP_{\rm big}\oplus M_k\). Its orthogonal complement has gap \(G\), even when the small block is internally reducible. Conditional expectation and spectral rounding align any nearby commuting rank-\(k\) projection with the entire small projector. The two-projector polar unitary and its principal logarithm then give the chord estimate
\[
\|B+Y-B'\|^2\ge\rho^2+
\left(1-84\rho/\sqrt G\right)\|B'-B\|^2
\]
for near competitors; the triangle inequality covers farther ones. Thus the base is uniquely nearest in the entire closed rank-\(k\) reducible locus at radius \(\sqrt G/100\), including singular competing tuples.

For strong bases of different small ranks, round the other base's large projector in both directions. Each direction forces its large rank to be at least the other, so nearby strong bases must have equal ranks. Their distinct-rank distance is consequently at least \(\sqrt{G/2}\). The strong-base normal tubes form a smooth, gauge-equivariant, disjoint union with locally constant small rank. This does not assert nearest-point uniqueness in the unrestricted union of all reducible ranks: an internally split small block supplies other reducible loci that need not have a strongly irreducible large complement.

The complete coarse normal fiber has dimension \(d_\perp=16(N-k)k\). All block-diagonal variations are tangent; the cross Gram is \(\Gamma\ge G\), and block parity eliminates the orbit-cycle shape term. The full shape and normal Jacobian are
\[
S_Y=\begin{pmatrix}0&-O_Y\Gamma^{-1/2}\\-\Gamma^{-1/2}O_Y^*&0\end{pmatrix},
\qquad \|S_Y\|\le2\rho/\sqrt G,
\qquad J=\frac{\det_{\mathbb R}(\Gamma-O_Y^*O_Y)}{\det_{\mathbb R}\Gamma}.
\]
Within the smaller physical cone \(\rho<\sqrt G/128\), the exact derivative rows give \(|V_J|\le C(N-k)k/G\) and \(|\nabla^h\log J|^2\le CN(N-k)k/G\), without an internal small-block gap or a norm cap. The induced base measure is retained.

Radial half-density translation \(r\mapsto r+a\) on this single full fiber commutes with every orthogonal normal connection. Flattening only the normal Jacobian gives \(T=T_v+T_h+V_J\). The flat vertical identity loses the nonnegative amount
\[
\mathcal G_a=
\frac{(d_\perp-1)(d_\perp-3)}{8N}
\int\bigl[r^{-2}-(r+a)^{-2}\bigr]|u|^2,
\]
as well as a nonnegative angular term. Comparing the horizontal metrics and density drifts leaves \(-\mathcal G_a\) with coefficient one. The full original kinetic estimate is
\[
T[U_a\psi]-T[\psi]
\le-\mathcal G_a
+C(a/\sqrt G+\eta)T[\psi]
+C(1+\eta^{-1})\frac{(N-k)k}{G}\|\psi\|^2.
\]
The ordinary source domain includes the normal origin: its codimension exceeds two, and Hardy control permits form closure and zero extension at the translated boundary. Every original coefficient and signed multiplication term is retained.

For the Gibbs application, take \(\varepsilon=e/N\), \(g=F/(2N)\), \(G=g/2\), and \(K=Ae\). Four invariant cutoffs include the weak and strong eigenvalue transitions and the minimum operator norm on the whole weak sphere. Their physical IMS allowance is at most \(C[e^{-1}+F^{-1}+NK/F]\). The diffuse cutoff has kinetic floor \((A/20)N^2\) eventually, so its actual probability is \(O(A^{-1})\). The concentrated cutoff uses coarse rounding at weak energy \(2\varepsilon\), hence \(\rho^2\le4k\varepsilon\).

Set \(a_k^2=8ke/N\); source and image eventually lie inside the physical cone, with \(\rho<a_k\). Retaining the centrifugal term gives \(-3N^2k/(16e)\); the geometric scalar errors consume at most half, leaving
\[
H_E[U_k\psi]-H_E[\psi]
\le-\frac3{32}\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{ke/F}\,T[\psi]
+C_m a_k\bigl[(V+NR_X^2)[\psi]+N^{3/2}\|\psi\|^2\bigr].
\]
The rank components require no extra IMS cost. Applying their isometries with probabilities \(k^{-1/2}\) cancels the positive square-root rank factors, while the negative factor becomes \(\sqrt k\ge1\). Cutoff pinching and mixture concavity lose at most \(\log(2N)\) entropy; no small-sector commutant or carrier label is introduced. The actual positive Gibbs moments and Gibbs minimality therefore give the total event bound
\[
\frac{C_{\ell,m,I,B}}A+
C_{\ell,m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac{Ae^2}{NF}+\frac{e\log(2N)}{N^2}+\frac1{N^2}\right].
\]
Its constant is independent of fixed \(A\). Rank tends to infinity before \(A\) does. Neither an assumed position-dependent transverse kinetic moment nor an unphysical Gaussian denominator enters.

For a fixed finite chain \(e_j=e_0^{4^j}\), \(e_0\to\infty\) subpolynomial, a first-crossing union bound also gives
\[
\Pr_{\rho_E}\{\lambda_1\le e_0/N,\lambda_{r+1}\ge e_r/N\}\longrightarrow0
\qquad(r\text{ fixed}).
\]
This does not assign a weight to either event involving \(\lambda_1\) alone. The all-low complement and growing weak dimension remain unproved, and the new geometry is not a substitute for the target first-gap creation required by the earlier heat-transfer theorems.

A separate bounded probe checked a possible convex gradient transport for that complement. For \(1\le\ell\le N-1\) and \(\epsilon>0\), the proposed weak detector
\[
\Phi_{\ell,\epsilon}(X)
=\sum_{j=1}^{\ell}\left(\sqrt{\lambda_j(\mathcal I_X)+\epsilon}-\sqrt\epsilon\right)
\]
is rigorously nonconvex. A one-flavor tuple has a traceless Hermitian commutant of dimension at least \(N-1\), so this nonnegative detector vanishes there. Choose a traceless diagonal \(D\) with distinct entries and the Hermitian path adjacency matrix \(S=\sum_{a=1}^{N-1}(E_{a,a+1}+E_{a+1,a})\). Their common commutant is scalar. The tuples \((2D,0,\ldots)\) and \((0,2S,0,\ldots)\) have detector zero, whereas their midpoint \((D,S,0,\ldots)\) has strictly positive inertia and detector. This violates convexity. More generally, Jensen's inequality shows that a nonnegative convex functional vanishing on all nine one-flavor linear subspaces must vanish identically. The probe author, its existing peer, and root checked the complete argument and its scope. It rules out this direct weak-only convex substitution; it supplies no counterexample to actual Gibbs suppression or to the original BFSS claim.

Root read every paragraph and all 83 numbered displays across the three complete proofs, followed by the complete sole [coarse-rounding review](../msg/fixed-weak-coarse-rounding-review37.md), [coarse geometry and physical-transfer review](../msg/coarse-block-normal-transfer-review37.md), and [actual Gibbs review](../msg/multiweak-centrifugal-gibbs-review37.md). All full-source audits passed. The final principal-logarithm, physical-cone, constant-dependence, and provenance clarifications were read back. Shared development and subsequent separate full-source verification are disclosed, without claiming blind independent discovery.

The actual-Gibbs and coarse-geometry authors separately read this entire synthesis and the changed status overview, three result paragraphs, completion evidence, and next direction. Their checks passed; the wording describing the constant recurrences was corrected. The bounded-probe author separately checked the complete convexity obstruction and its canonical scope. Scoped document validation covers the eight changed proof, review, and canonical files: all 83 sequential source tags, mathematical delimiters, local links and heading anchors, the three frozen proof/review hash matches, control characters, and whitespace. These checks supplement the mathematical and domain audits. This is verified progress; no prescribed planar energy, mass-removal, or low-temperature limit, matching coefficient, or strict negation of the original claim is obtained by this batch. The research goal remains open, and every incomplete judgment in the completion audit is unchanged.


### Uniform coarse rounding and actual tube suppression

Continuation 38 separates a dimension-uniform geometric result, an actual Gibbs theorem on an all-rank tube union, and a physical obstruction to inferring fixed-index low-inertia suppression from the known first moments. The original Hamiltonian, positive scalar mass, full fermion space, gauge-singlet prescription, and order of limits remain fixed. None of the three required limits or the exact low-temperature coefficient is obtained by this batch.

The [uniform coarse-rounding theorem](../msg/uniform-weak-coarse-rounding38.md) replaces the previous exponentially growing sufficient conditions by
\[
N\ge128K,\qquad K\varepsilon/g\le2^{-120},\qquad
1\le\ell<N^2-1.
\]
Assume \(\lambda_\ell(\mathcal I_X)\le\varepsilon\), \(\lambda_{\ell+1}(\mathcal I_X)\ge g\), and \(\|u\|_{\rm op}\ge K^{-1/2}\) for every Hilbert--Schmidt unit vector in the entire low space. The endpoint is a genuine coarse split \(B=D_k\oplus A_{N-k}\), with
\[
\begin{gathered}
\lceil\sqrt\ell\rceil\le k<2K,\qquad \ell<4K^2,\qquad
\|X-B\|^2\le\frac{2k(N-k)}N\varepsilon,\\
\lambda_\ell(\mathcal I_B)\le2\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_B)>g/2.
\end{gathered}
\]
Both the large child's traceless inertia and the whole rectangular cross inertia are at least this next eigenvalue. All low directions lie in the small sector and its relative scalar. The small tuple may have any internal crossings or noncommutative commutant consistent with that low dimension.

The new induction minimizes every refined fixed-rank flag against the original tuple \(X\). At each minimizer, \(Y=X-B\) is off-diagonal in the entire flag and \(\sum_J[B_J,Y_J]=0\). Any unit traceless central direction \(z\) then satisfies
\[
\mathcal I_Xz=\mathcal I_Yz,\qquad
\langle z,\mathcal I_Xz\rangle
\le\varepsilon+\frac{4\rho^2}{g}\langle z,\mathcal I_Xz\rangle,
\qquad \rho=\|Y\|.
\]
For a small block of rank \(p_i\), its relative scalar has energy \(Nw_i/[p_i(N-p_i)]\), where \(w_i\) is the squared norm of all incident residual entries. When \(\rho^2\le g/8\), this gives \(w_i\le2p_i\varepsilon\). Summing over the small blocks counts every residual entry at least once, so \(\rho^2\le2k\varepsilon\), where \(k=\sum_i p_i\).

A rank estimate is applied before this radius reset. The unit relative scalar for the union of the small blocks is an exact kernel vector of \(\mathcal I_B\). Projection onto the original low space and its concentration give
\[
k\le K(1+a)^2+a^2\le\frac{13}{8}K<2K,
\qquad a=2\rho/\sqrt g,
\]
whenever the crude competitor distance satisfies \(\rho^2\le516K\varepsilon\) and \(k\le N/2\). This order prevents either estimate from assuming the other.

For a multiblock flag, the diagonal-to-cross expansion includes an additional cross self-term. With \(d\) diagonal and \(c\) cross, the exact expansion is
\[
\mathcal E_X(d+c)=\mathcal E_B(d)+\mathcal E_B(c)
+\mathcal E_Y(d+c)+4\mathfrak m(d,c)+2\mathfrak n(c).
\]
Normality identifies the two mixed diagonal/cross sums. The term \(\mathfrak n(c)\) need not vanish, and the two parts of \(L_Y(d+c)\) are not treated as orthogonal. For the strong cross subspace, complete control gives
\[
\mathcal E_X(d+c)\ge\tfrac34\mathcal E_B(d)+\tfrac12\mathcal E_B(c).
\]
Restricted min--max transfers every diagonal low eigenvalue to at most \(2\varepsilon\), while direct comparison with the original low space transfers concentration with parameter \(4K\). Thus the current large child can be cut at cost at most \(512K\varepsilon\), with new small rank at most \(16K\). Its correction is orthogonal to the previous residual. The new flag has a competitor of distance squared at most \(516K\varepsilon\) and union rank below \(18K<N/4\); global minimization, the rank estimate, and the radius reset restore the original constants.

The large child cannot have its entire traceless space low: a diagonal unit vector with operator norm at most \(1/\sqrt{q-1}\), for \(q\ge126K\), contradicts inherited concentration. Each refinement adds an exact block-scalar zero mode, and the number of these modes plus the remaining large-child low dimension is at most \(\ell\). Termination therefore occurs within \(\ell\) refinements. The rectangular square-root estimate then excludes all low cross directions involving the large block. A final constrained nearest coarse tuple has inactive large and cross gap constraints, giving a truly cross-block, orbit-normal residual. Applying the relative-scalar identity once more gives the sharp endpoint radius above. The number of refinements may grow with \(\ell\), but none of the hypotheses or final constants do. Endpoint uniqueness, smooth selection, and actual-state coverage are not conclusions of this existence theorem.

The [actual coarse-tube Gibbs theorem](../msg/coarse-tube-gibbs-suppression38.md) uses the established canonical coarse normal geometry directly, without a low spectral projector or concentration cutoff. Fix \(m,B>0\) and \(I\Subset(0,\infty)\), and let \(\rho_E\) be the original unrestricted charged Gibbs state for \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le BN\). Put
\[
G=F/(4N),\qquad \delta=2^{-10},\qquad
R_k^2=\min\{ke/N,\delta^2G\},\qquad 1\le k<N/2.
\]
The core \(\mathcal T_{N,e,F}\) consists of canonical points \(X=B+Y\) with both base gaps at least \(4G\) and \(|Y|\le R_k\). Its small rank is locally constant, and its small block has no internal gap assumption. For absolute \(C_0\), the quantitative theorem is
\[
\begin{gathered}
e\ge1,\qquad C_0e\le F\le4N,\\
\sup_{\beta\in I,E}
\operatorname{Tr}\rho_E\sqrt{k}\,\mathbf1_{\mathcal T_{N,e,F}}
\le C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac1{N^2}+\frac{e}{FN^2}+\frac e{N^2}\right].
\end{gathered}
\]
Consequently the weighted expectation, and hence the whole core probability, tends to zero if \(e\to\infty\), \(F\le4N\), and \(e^3/\min(F,N)\to0\). This includes fixed \(0<G\le1\) as well as the earlier subpolynomial separated scales. The quantitative statement does not require a subpolynomial upper bound on \(F\).

Let \(q(B)\) be the minimum of the square roots of the large and cross base gaps. Cross orbit variations leave both spectra unchanged, while block-diagonal coefficient variations change their commutator rows by at most twice their norm. Hence \(|\nabla_\Gamma q|\le2\). The nearest-base differential is controlled by \((I-S_Y)^{-1}\); in the deeper source, \(|\nabla(q\circ\pi)|\le4\). Also \(r=|Y|\) is distance to the fixed-rank reducible locus, with \(|\nabla r|\le1\). Gap and radial angle cutoffs produce \(\chi=1\) on the core, supported where \(r<2R_k\), at physical IMS cost
\[
w_N\le C_\delta(e^{-1}+F^{-1}).
\]
There is no weak-space angular derivative, weak-dimension factor, or base-norm factor in this cutoff. Internal eigenvalue crossings are handled by singular-value Lipschitz bounds.

Translate the complete true cross normal radius by \(a_k=2R_k\). Source and image satisfy \(r<a_k\) and \(r+a_k<4\delta\sqrt G=\sqrt G/256\), inside the established physical cone. The full normal dimension is \(D_k^\perp=16(N-k)k\). The exact flat vertical identity retains the inverse-square decrease with coefficient one, and gives
\[
\mathcal G_k\ge\frac32\frac{Nk^2}{a_k^2}\|\psi\|^2
\ge\frac38\frac{N^2k}{e}\|\psi\|^2.
\]
The cap ensures the physical-cone condition at every rank. The ratio of the geometric scalar errors to the first gain is at most \(C[e/F+\sqrt{e/F}]\), so \(F\ge C_0e\) absorbs half and leaves \(3N^2k/(16e)\). The original horizontal metric, normal connection, Jacobian, scalar mass, quartic interaction, and signed Yukawa multiplier are all retained. The bound \(F\le4N\) ensures \(a_k<1\), as required by the original interaction allowance.

The canonical rank components and their translated images are disjoint. Their physical isometries assemble into one partial isometry \(U\), isometric on the source. Set
\[
w_k=k^{-1/2},\qquad f=\sqrt{w_k}\chi,\qquad b=\sqrt{1-f^2},\qquad
\sigma=b\rho_Eb+Uf\rho_EfU^*.
\]
The angle representation controls the complete cutoff gradient even where \(k=1\) and \(\chi=1\). A two-slot isometry followed by slot pinching and entropy concavity gives \(S(\sigma)\ge S(\rho_E)-\log2\). There is no measurement of the rank label; coherence between distinct ranks survives within the transported output. Rankwise sums are used only to evaluate local quadratic forms on disjoint supports.

The weighted positive coefficients obey
\[
w_ka_k/\sqrt G\le4\sqrt{e/F},\qquad
w_ka_k\le2\sqrt{e/N},\qquad w_kk=\sqrt k.
\]
The weight must be retained inside the kinetic coefficient before taking its maximum. The auxiliary \(\chi\) partition gives \(\sum_kT[\chi_k\rho_E\chi_k]\le\operatorname{Tr}\rho_ET+w_N\), and the actual unconditioned positive moment is \(O_{m,I,B}(N^2)\). Exact IMS and Gibbs minimality then prove the quantitative bound. The entropy cost is constant instead of the earlier \(\log(2N)\), and the former concentration-cutoff error is absent.

The ordinary source form domain includes the normal origin. Its codimension exceeds two; compact approximation, Hardy control, and closure justify the full radial isometry and zero extension at the translated boundary. The gap cutoff vanishes at its base boundary, internal small-block degenerations create no boundary, and locally constant rank creates no derivative. All maps act on the complete original fermion and external-carrier fiber and preserve gauge equivariance. Finite-energy entropy and form-trace limits are controlled by the original positive-mass oscillator bound.

Coverage remains a separate problem. The core radius is smaller than the full canonical tube radius. Moreover, \(R_X<\tfrac12\sqrt{e/N}\) forces every inertia eigenvalue below \(e/N\), whereas a core point has \(R_X^2\ge G=F/(4N)\). This low-inertia ball is outside the core when \(F>e\). A fully commuting tuple lies in every fixed-rank reducible locus; the nearest-point property would force its tube residual to vanish, after which its large block has a nonzero traceless commuting direction and fails the positive minimum-gap condition. These are deterministic coverage failures, not estimates of their actual Gibbs weights. The all-low complement, unrestricted growing-charge comparison, and complete rank defect remain open.

The [physical first-moment obstruction](../msg/low-inertia-moment-obstruction38.md) further identifies what that complement needs. For every fixed index \(j\), choose fixed \(r\ge2\) with \(k=r^2-1\ge j\). For \(f_N\to\infty\), \(f_N=N^{o(1)}\), put \(h=\sqrt{f_N}\). Relative to a fixed rank-\(r\) color projector, let \(W\) be the cross space plus the traceless small block, of real dimension \(w=2rN-r^2-1\). The Gaussian precision is
\[
A=NI+\left(\frac{N^2}{h}-N\right)Q_W.
\]
A positive Haar average of \(\exp[-\sum_I\langle X_I,AX_I\rangle/4]\), normalized and tensored with the invariant original fermion vacuum, defines one pure physical singlet \(\Psi_N\). Its bosonic factor is a positive Schwartz function at every fixed rank, and the state lies in the prescribed original form domain.

The pointwise inequality \(-\Delta\psi\le(9/2)\operatorname{Tr}A\,\psi\) survives gauge averaging. Multiplication by the same positive averaged wavefunction proves
\[
\langle T\rangle\le\tfrac94(1+2r)N^2,
\]
without a lower bound on the norm of the gauge projection. Squaring the positive Haar integral gives an exact probability mixture of centered nine-flavor Gaussian products, with overlap weights and covariances
\[
C_{g,g'}=2(A_g+A_{g'})^{-1}\le N^{-1}I,\qquad
C_{g,g'}\le2A_g^{-1}.
\]
No simultaneous diagonalization of the precisions is assumed. The original color completeness and quartic coefficient yield \(\langle NR_X^2\rangle\le9(N^2-1)\) and \(\langle V\rangle\le36(N^2-1)\). The full-fiber Yukawa estimate gives \(\langle|F|\rangle\le12\sqrt2(N^2-1)\); evenness makes the signed mean zero.

In each mixture component, the transported small \(\mathfrak{su}(r)\) is a \(k\)-dimensional trial space whose unit commutator energy has mean at most \(36h/N\). Compression-trace min--max gives
\[
\langle\lambda_j\rangle\le\frac{36k}{k-j+1}\frac hN,
\qquad
\Pr_{\Psi_N}\{\lambda_j>f_N/N\}
\le\frac{36k}{k-j+1}\,f_N^{-1/2}\longrightarrow0.
\]
For \(j=5,r=3\), the bound is \(72/\sqrt{f_N}\). Thus physical singlet support and all the known positive first-moment orders alone do not imply suppression of a fixed all-low event. These are trial states, not the actual interacting Gibbs states. The construction does not contradict the new variational tube estimate, exclude a further entropy or thermal identity, or disprove the original BFSS claim. Its constants are allowed to depend on the fixed index; no growing-index statement is asserted.


A separate bounded probe considered a global spectral-power vector field as a possible input for the missing region. It did not produce a general theorem. On the strictly positive inertia locus, use a trace-orthonormal Hermitian eigenbasis \(t_a\), and write
\[
D_I=\operatorname{ad}_{X_I},\qquad
\mathcal I=\sum_ID_I^2,\qquad
\mathcal I t_a=\lambda_at_a,\qquad
b_{ab}=\sum_{I,c}\left|\langle t_b,\{\operatorname{ad}_{t_c},D_I\}t_a\rangle\right|^2,
\qquad C_a=\sum_b\frac{b_{ab}}{\lambda_a+\lambda_b}.
\]
The candidate row bound is \(C_a\le4N\). The existing collaborator and a separate bounded audit checked the physical adjoint normalization and the following exact reduction. Set \(A=\operatorname{ad}_{t_a}\), \(R=(\mathcal I+\lambda_a)^{-1}\), and
\[
J=\operatorname{Tr}(RA^2),\qquad
Z=\operatorname{Tr}(RA\mathcal I A),\qquad
E=\sum_I\operatorname{Tr}\bigl(R[D_I,A]^*[D_I,A]\bigr).
\]
Parseval and Jacobi give \(b_{ab}=\sum_I\|(D_IA-2AD_I)t_b\|^2\) and
\(\sum_I[D_I,[D_I,A]]=\lambda_aA\). If \(S=\sum_I\operatorname{Tr}(RD_IA^2D_I)\), expansion of these squares, \(\operatorname{Tr}A^2=2N\), and \(R\mathcal I=1-\lambda_aR\) yield
\[
C_a=-Z-4N+4\lambda_aJ+4S,\qquad
E=S-2N+2\lambda_aJ,
\qquad
C_a=4N-4\lambda_aJ-Z+4E.
\]
Thus the missing general inequality is precisely \(4E\le4\lambda_aJ+Z\); the identity itself supplies no sign for this remainder.

There are two exact checks. At \(N=2\), take \(t_j=\sigma_j/\sqrt2\) and \(Q=\sum_Ix_Ix_I^{\mathsf T}\). Then \(\mathcal I=2(\operatorname{Tr}Q\,I_3-Q)\), so the inertia eigenvalues obey the triangle inequalities. Direct structure constants give \(b_{aa}=8\lambda_a\) and \(b_{ab}=2\lambda_c\) for distinct \(a,b,c\). Hence
\[
C_a=4+\frac{2\lambda_c}{\lambda_a+\lambda_b}
+\frac{2\lambda_b}{\lambda_a+\lambda_c}\le8.
\]
For the positive-inertia family \(X_1=t_1\), \(X_2=\epsilon t_2\), the eigenvalues are \((2\epsilon^2,2,2(1+\epsilon^2))\) and \(C_1=6+2/(1+2\epsilon^2)\to8\). At any physically realized isotropic point \(\mathcal I=\lambda I\), the adjoint Casimir and Jacobi give \(J=N/\lambda\), \(Z=E=N\), hence \(C_a=3N\). These special cases are not a proof for general rank or anisotropic inertia. At the end of continuation 38, the bounded probe had found no general sign argument and the candidate remained unresolved, with no new Hardy, actual Gibbs, or limiting conclusion. The [continuation 39 counterexample](../msg/resolvent-row-star39.md) below subsequently disproves that candidate.


Root freshly read every paragraph and all 66 numbered displays across the three complete proofs, then read the entire sole [uniform-rounding review](../msg/uniform-weak-coarse-rounding-review38.md), [actual-tube Gibbs review](../msg/coarse-tube-gibbs-suppression-review38.md), and [physical moment-obstruction review](../msg/low-inertia-moment-obstruction-review38.md). All full-source mathematical and domain audits passed. The completed provenance and the clarification that a commuting large tuple has zero minimum inertia were read back. The three frozen proof hashes agree with their sole reviews. Shared development followed by separate full-source verification is recorded explicitly.

The three proof authors separately read this entire synthesis and the changed status overview, all three new result paragraphs, completion evidence, and next direction. Their checks passed. One precision edit identifies the positive Schwartz function as the trial state's bosonic factor; the overview and synthesis also make the fixed-index event in the first-moment obstruction explicit. Root read those final wording changes. The separate bounded-probe author checked its complete canonical derivation and scope, while the moment-obstruction author checked the same formulas independently. No general resolvent-row inequality is asserted.

Scoped document validation passed for all eight changed proof, review, and canonical files: all 66 sequential source tags, mathematical delimiters, local links and heading anchors, the three proof/review hash matches, control characters, final newlines, and whitespace. These checks supplement the mathematical and domain audits. This continuation is verified progress; the original research goal remains active, every incomplete completion-audit judgment is unchanged, and no strict negation of the prescribed BFSS claim is obtained.


### General commutant tube and global inertia count

Continuation 39 supplies canonical normal geometry for every represented commutant type, actual Gibbs suppression on the resulting deep gapped tube union, and a global growing-count estimate that needs no tube hypothesis. It also disproves the candidate resolvent-row constant from the preceding bounded probe. The original Hamiltonian, complete physical coefficient space, positive mass, unrestricted Gibbs denominator, and order of limits remain fixed. The required full-sequence limits and exact low-temperature coefficient remain open.

The [general commutant tube theorem](../msg/commutant-normal-tube39.md) treats
\[
\mathcal A=\bigoplus_{\alpha=1}^{r}(M_{n_\alpha}\otimes I_{m_\alpha}),
\qquad
\mathcal C=\mathcal A'=\bigoplus_{\alpha=1}^{r}(I_{n_\alpha}\otimes M_{m_\alpha}),
\qquad N=\sum_\alpha n_\alpha m_\alpha.
\]
Write \(a=\sum n_\alpha^2\), \(c=\sum m_\alpha^2\). For a tuple \(B\) generating \(\mathcal A\), assume that every nonzero inertia eigenvalue is at least \(G>0\). The tangent and full normal dimension are
\[
H_B=\mathcal A_0^9\oplus L_B\mathfrak m,
\qquad \mathfrak m=(\mathcal A_{\rm sa}+\mathcal C_{\rm sa})^\perp,
\qquad D=8(N^2-a)+c-r.
\]
Removing the full normalizer avoids counting internal conjugations twice. The exact stratum is a smooth embedded associated bundle. For every normal \(Y\) with \(\rho=\|Y\|<2^{-24}\sqrt G\), \(B\) is the unique global nearest point to \(B+Y\) in the entire closed witness-type locus, including tuples with larger actual commutants. The shape satisfies
\[
\|S_Y\|\le4\rho/\sqrt G,\qquad
\operatorname{Tr}S_Y=0,\qquad
\operatorname{Tr}S_Y^2\le6N\rho^2/G.
\]
Minimality follows because the mean-curvature vector is stabilizer-fixed, whereas every ambient stabilizer-fixed tuple lies in the coefficient tangent. This includes arbitrary nonabelian multiplicity and retains the orbit–orbit cycle term.

The global reach proof first aligns a competing witness commutant. If \(T\) is a distance \(d\le2^{-20}\sqrt G\) from \(B\), each unitary \(u\) in its witness commutant satisfies \(\|u-\mathbb E_{\mathcal C}u\|_{\rm HS}\le2d/\sqrt G\). This implies operator-norm near inclusion of the entire unitary ball. A complete finite-dimensional dilation, averaging, projection-rounding, and polar-intertwiner proof constructs an implementing unitary within \(36d/\sqrt G\) of the identity. The source acknowledges the corresponding Christensen method but imports no perturbation theorem. An explicit principal-logarithm iteration factors this unitary's adjoint modulo the normalizer with constants independent of every block dimension. Projecting the actual chord then gives
\[
T=e^{it}(B+h)e^{-it},\qquad
\|L_Bt\|\le4d/3,\quad
\|t\|_{\rm HS}\le4d/(3\sqrt G),\quad
\|h\|\le7d/3,
\]
and therefore
\[
|\langle Y,T-B\rangle|\le8\rho d^2/\sqrt G,\qquad
\|B+Y-T\|^2\ge\rho^2+(1-16\rho/\sqrt G)d^2.
\]
No upper bound on the base norm or positive gap for a degenerate competitor is used. Distinct strong types have disjoint tubes at a **common fixed** \(G\): singular-value continuity first identifies their commutant dimensions, and near inclusion then identifies their represented types. Radii proportional to each base's own gap cannot instead be united and declared disjoint across types. The scalar-origin type uses the same fixed radius, has \(D=9(N^2-1)\), and has Jacobian one. The principal type has zero normal dimension and is excluded from the subsequent radial theorem.

The [actual commutant-tube Gibbs theorem](../msg/commutant-tube-gibbs-suppression39.md) uses this common atlas and sets
\[
G=F/(4N),\qquad \delta=2^{-30},\qquad
\kappa=D/(8N)\ge1,\qquad
R_\kappa^2=\min\{\kappa e/N,\delta^2G\}.
\]
Its core \(\mathcal T_{N,e,F}\) requires first positive base inertia at least \(4G\) and normal radius at most \(R_\kappa\). For the original actual Gibbs states with \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le B_*N\), fixed positive mass, and a compact positive inverse-temperature interval,
\[
\begin{gathered}
e\ge1,\qquad C_0e\le F\le4N,\\
\sup_{\beta,E}\operatorname{Tr}\rho_E\sqrt\kappa\,
\mathbf1_{\mathcal T_{N,e,F}}
\le C_{m,I,B_*}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac1{N^2}+\frac e{FN^2}+\frac e{N^2}\right].
\end{gathered}
\]
Thus the whole selected union has vanishing actual probability if \(e\to\infty\) and \(e^3/\min(F,N)\to0\). Fixed \(0<G\le1\) is allowed. The constants do not depend on the number of blocks, irreducible dimensions, or multiplicities.

The complete Schur Jacobian is \(J=\det(\Gamma+C_Y-M_Y^*M_Y)/\det\Gamma\); its cycle block is retained. With \(\mathcal R=\operatorname{Tr}\Gamma^{-1}\le D/(8G)\), the full covariance-row estimate and its one-color partial trace give
\[
|\nabla^h\log J|^2\le CND/G,\qquad |V_J|\le4D/G.
\]
There is no extra tangent-dimension or type-count factor. The derivative includes motion of the orbit-orthogonality constraint and the full normal connection. Only the normal density is flattened; the induced base measure and original Cartesian fermion/carrier frame remain. On non-scalar bases the intrinsic gap square root has tangential weak gradient at most two; the origin uses a constant gap cutoff. The normal radius is distance to the closed type locus. Direct invariant gap and radial cutoffs therefore cost \(O(e^{-1}+F^{-1})\) in physical IMS, including eigenvalue crossings.

Translate the complete normal radius by \(a_\kappa=2R_\kappa\). The scalar radial map commutes with every orthogonal normal connection and preserves a centrifugal decrease at least \(3N^2\kappa/(8e)\). After the geometric scalar allowance, at least \(3N^2\kappa/(16e)\) remains. The original quartic, scalar mass, and signed Yukawa changes are paid by the actual positive \(O(N^2)\) moment. All disjoint type isometries assemble into one partial isometry \(U\). With \(w_\kappa=\kappa^{-1/2}\), \(f=\sqrt{w_\kappa}\chi\), and \(b=\sqrt{1-f^2}\), the channel \(\sigma=b\rho_Eb+Uf\rho_EfU^*\) loses at most \(\log2\) entropy. It retains coherence between types in the transported branch. Keeping the weight inside the kinetic coefficient gives the uniform positive costs \(w_\kappa a_\kappa/\sqrt G\le4\sqrt{e/F}\) and \(w_\kappa a_\kappa\le2\sqrt{e/N}\). Gibbs minimality then proves the displayed probability bound. Ordinary source closure, the normal origin, zero extension at the translated boundary, and all original gauge and coefficient conditions are included.

The same geometry gives a corollary without thermality. Hardy on the \(D\)-dimensional normal fiber, the nonnegative horizontal form, and the explicit \(V_J\) allowance imply
\[
T[\psi]\ge\frac{N^2}{4}
\left(\frac\kappa e+\frac{\kappa^2}{F}\right)\|\psi\|^2
\]
on each cutoff source. Hence any normalized density with \(\operatorname{Tr}\omega T\le C_TN^2\) satisfies
\[
\Pr_\omega\{\mathcal T_{N,e,F},\ \kappa\ge L\}
\le4\left(C_T+\frac{w_N}{N^2}\right)
\min\{e/L,F/L^2\},\qquad L\ge1,\qquad w_N=O(e^{-1}+F^{-1}).
\]
This is a geometric-core estimate. The new atlas includes balanced decompositions, nonabelian multiplicities, the origin, and separated commuting tuples. Its gap concerns every nonzero internal inertia eigenvalue. It therefore does **not** automatically subsume the earlier coarse union, which allows arbitrarily weak internal small-block modes and only requires strong large-block and cross inertia. Neither tube theorem covers every low-inertia configuration; the remaining annulus, unresolved collisions, and actual all-low coverage still need control.

The [global Gaussian inertia-count theorem](../msg/gaussian-inertia-count39.md) supplies a different input for that complement. On the full \(N^2\)-dimensional complex matrix space, including the scalar mode, set
\[
Z_p=\operatorname{Tr}(1+t\mathcal I_X)^{-p},\qquad
S_p=\sum_a(1+t\lambda_a)^{-p}b_a^2.
\]
Gaussian averaging of one-generator conjugations, finite-dimensional Trotter convergence, and the normalized Gamma integral express the resolvent channel as a probability mixture of unitary conjugations. Full matrix completeness then gives
\[
S_p=\mathbb E[U\overline{\operatorname{Tr}U}],\qquad
Z_p=\mathbb E|\operatorname{Tr}U|^2,\qquad
0\le S_p\le\sqrt{Z_p}\,I_N.
\]
For \(Q_w=\sum_a(1+t\lambda_a)^{-p-1}\operatorname{ad}_{b_a}^2\), this implies \(0\le Q_w\le4\sqrt{Z_{p+1}}I\) and
\[
\nabla_{X_I}Z_p=-2ptQ_wX_I,\qquad
|\nabla Z_p^{1/4}|\le p\sqrt t.
\]
This global rank-independent Lipschitz estimate includes every eigenvalue crossing and every deterministic background norm.

Use \(c_*=\exp(-80)/256\), \(p_N=\lceil4\log_2(2N)\rceil\), and \(t=(c_*\gamma)^{-1}\). The established uniform Gaussian gap controls the mean of \(Z_{p_N}^{1/4}\) by two. Gaussian concentration at original coordinate variance \(\gamma/N\) then gives, for \(J_*=\lceil256\exp(1)\rceil\le j\le N^2-1\),
\[
\sup_X\mathbb P_Y\{\lambda_j(X+Y)\le c_*\gamma/p_N\}
\le\exp[-a_*N\sqrt j/p_N^2],\qquad
a_*=c_*/(8\sqrt{\exp(1)}).
\]
The exceptional Gaussian gap probability pays for the mean estimate; it is not added back after concentration. A separate positive-part bound in the source applies to every index. The displayed range is simply empty at small ranks.

For \(e_N>0\), the scalar free bridge at \(\tau=2p_Ne_N/(c_*N)\) has conditional midpoint covariance \(\tau/(2N)\). Its Schur bound and a low-kinetic spectral split prove, for any original density matrix of finite kinetic mean,
\[
\operatorname{Tr}\rho\,\mathbf1_{\{\lambda_j\le e_N/N\}}
\le2\exp[-a_*N\sqrt j/(2p_N^2)]
+\frac{16e_Np_N^3}{a_*c_*\sqrt j}
\frac{\operatorname{Tr}\rho T}{N^2}.
\]
Tensoring the scalar operators with the full original coefficient identity and restricting to the physical subspace introduces no dimension factor. No commutation of the density with the spectral cutoffs is assumed, and no interacting energy is assigned to a sharply projected piece. This is a probability statement, not a new Dirichlet heat-trace assertion. The actual growing-charge Gibbs moment consequently gives suppression whenever \(j_N\gg e_N^2(\log N)^6\). It has no geometric coverage hypothesis. It does not control a fixed index when \(e_N\to\infty\), and is consistent with the preceding physical first-moment obstruction. Removing the logarithmic loss, converting the resulting growing-index region into a charged-to-singlet comparison, and completing the rank defect remain open.

Finally, the [exact physical star example](../msg/resolvent-row-star39.md) disproves the preceding candidate \(C_a\le4N\). At \(N=n+1\), \(2\le n\le9\), take \(X_l=E_{0l}+E_{l0}\) for \(1\le l\le n\), with other physical coordinates zero, and \(a=\operatorname{diag}(n,-1,\ldots,-1)/\sqrt{n(n+1)}\). The inertia sectors are the radial line, the leaf \(\mathfrak{su}(n)\), and real/imaginary cross spaces, with eigenvalues \(2(n+1),2,n-1,n+3\). The direct Parseval row yields
\[
\frac{C_a}{N}=\frac{14}{3}-\frac6{n+2}
+\frac{32}{3(3n+1)(3n+5)},\qquad
N=8:\quad C_a=\frac{13792}{429}=4N+\frac{64}{429}>4N.
\]
The simple radial eigenvalue and positive inertia make the violation persist on an open physical neighborhood, including tuples with all nine coordinates nonzero. The exact \(J,Z,E\) values and direct rational superoperator calculation agree. The nine-flavor restriction prevents extending this star family beyond \(n=9\). A weaker uniform constant \(c<6\) remains unproved, and the candidate \(4N\)-based Hardy consequence cannot be used. This is a counterexample to an auxiliary inequality, not to the prescribed BFSS claim.

A bounded strategic assessment identifies one concrete sufficient next estimate. Put \(L=\log(100N)\), and let \(\mathcal Q_{N,e}\) be the union of the two already controlled coarse and general-commutant cores at \(F=e^3L^4\). The missing estimate is an actual Gibbs bound
\[
\Pr_{\rho_E}\{\lambda_j\le e/N,\ \lambda_{8j}>2e/N,\quad
X\notin\mathcal Q_{N,e}\}\le\eta_{N,e,j}.
\]
It is **unproved**. If its errors are summable on the following ladder, it would imply fixed-index suppression. For any \(f=N^{o(1)}\) with \(f\to\infty\), take \(e_r=f2^r\), \(j_r=5\cdot8^r\), and \(n=\lceil\log_2(f^2L^8)\rceil\). The event inclusion gives
\[
\Pr\{\lambda_5\le f/N\}
\le\Pr\{\lambda_{j_n}\le e_n/N\}
+\sum_{r<n}\left[\eta_{N,e_r,j_r}+\Pr\{\mathcal Q_{N,e_r}\}\right].
\]
Here \(n=o(\log N)\), \(e_n\le2f^3L^8=N^{o(1)}\), \(j_n\le40f^6L^{24}=N^{o(1)}\), and
\[
\frac{j_n}{e_n^2L^6}
=\frac{5\cdot2^n}{f^2L^6}\ge5L^2.
\]
The global count theorem makes the endpoint probability \(O(1/L)\). The already proved core bounds sum to \(O(n/L^2)+N^{-1/2+o(1)}\); every \(F=e_r^3L^4\) satisfies the tube parameter range eventually. Thus a uniform residual bound \(C/L\) along this ladder would suffice. Existing rounding does not provide it: a failure to find a sufficiently strong adjacent gap adds only one low index while the Gibbs scale requires a new threshold of order \(e^3\) or larger. That iteration cannot meet the count theorem's quadratic threshold cost. More generally, a ladder increasing thresholds by \(A\) and indices by \(M\) improves the ratio \(j/e^2\) only when \(M>A^2\). The strategy author, its existing peer, and root checked these scalar deductions. They establish a conditional target, not the missing residual probability or an unrestricted charged heat comparison.

Root freshly read every paragraph and all 88 numbered displays across the four complete proofs, then read the entire sole [commutant geometry review](../msg/commutant-normal-tube-review39.md), [physical Gibbs review](../msg/commutant-tube-gibbs-suppression-review39.md), [Gaussian count review](../msg/gaussian-inertia-count-review39.md), and [star counterexample review](../msg/resolvent-row-star-review39.md). All full-source mathematical and domain audits passed. The Gaussian review's inline mathematical escaping was repaired and its complete corrected text reread; no mathematical formula changed. The completed provenance, non-scalar intrinsic-gap qualifier, and overlapping-region clarification were read back. Shared development followed by separate full-source verification is recorded explicitly.

All four proof authors separately read the complete synthesis of the four results and the corresponding status overview, all four new result paragraphs, completion evidence, and next direction. Their scope checks passed. The later conditional-target paragraph and its added status sentence were checked separately by the strategy author and root. Final precision edits make the local chord range, aligning adjoint, scalar cutoff exception, positive bridge parameter, and eigenvalue index range explicit. The preceding continuation's unresolved candidate is now described in its historical tense and linked to the subsequent counterexample. Root read the complete canonical diff and these final changes. None alters a formula or enlarges a theorem's scope.

Scoped document validation passed for all ten changed proof, review, and canonical files: all 88 sequential source tags, mathematical delimiter pairs, 1264 local links and 15 linked heading anchors, all four frozen proof/review hash matches, the three additional physical-dependency hashes, control characters, final newlines, and whitespace. Escaped delimiter examples in historical prose were excluded from delimiter counting. These checks supplement the mathematical and domain audits. This continuation is verified progress; every incomplete completion-audit judgment remains unchanged, the original research goal remains active, and no strict negation of the prescribed BFSS claim is obtained.

## Signed dilation and thermal test boundary

Owner requested on 2026-10-08 that the current batch be finished, saved, and committed, that every subagent be confirmed stopped, and that the goal then be paused. This section records continuation 40 and the remaining mathematical boundary. The original full-sequence rank limit, mass-removal limit, and exact low-temperature law remain unresolved. The work before this requested pause is progress, not completion or a strict negation of the prescribed problem.

The [signed-dilation theorem](../msg/signed-dilation-gibbs-suppression40.md) improves the actual Gibbs estimate on the same general commutant core from continuation 39. Keep the original charged physical space with irreducible \(E\subset\mathrm{ad}^{\otimes s}\), \(s\le B_*N\), fixed \(m>0\), and \(\beta\) in a compact positive interval \(I\). The common-gap atlas, full normal dimension, and capped core radius are
\[
G=\frac F{4N},\qquad D=8(N^2-a)+c-r_0,\qquad
\kappa=\frac D{8N}\ge1,\qquad
R_\kappa^2=\min\{\kappa e/N,2^{-60}G\}.
\]
The core requires every nonzero base inertia eigenvalue to be at least \(4G\) and the normal radius to be at most \(R_\kappa\). The principal type is excluded; the origin uses the same fixed radius. The new conclusion is unweighted:
\[
\begin{gathered}
e\ge1,\qquad 2^{20}e\le F\le4N,\\
\sup_{\beta,E}\Pr_{\rho_E}(\mathcal T_{N,e,F})
\le C_{m,I,B_*}\left[
\frac{e^2}{F}+\frac{e^2}{N}+\frac1{N^2}
+\frac e{FN^2}+\frac e{N^2}\right].
\end{gathered}
\]
Thus \(e\to\infty\) and \(e^2/\min(F,N)\to0\) suffice. The earlier \(\sqrt\kappa\)-weighted theorem has a distinct conclusion. Neither general-core theorem automatically includes the coarse core allowing arbitrarily weak internal small-block inertia.

The mechanism uses probabilities \(3/4,1/4\) on the complete scalar normal maps \(Y\mapsto2Y,-2Y\). They preserve the entire physical coefficient fiber, commute with every orthogonal normal connection, are smooth at the origin, and decrease the flat vertical kinetic form by a factor four. The complete horizontal logarithmic-density row now satisfies
\[
|\nabla^h\log J|\le80\frac{|Y|}{\sqrt G}\sqrt{N\mathcal R},
\qquad \mathcal R=\operatorname{Tr}\Gamma^{-1}\le D/(8G).
\]
This refinement subtracts the inverse-Gram terms before applying the one-color covariance row bound and includes the moving orbit-orthogonality constraint. The averaged inverse-shape metric cancels to first order; for a scalar shape eigenvalue \(x\),
\[
(1-x)^2\left[\frac{3}{4(1-2x)^2}
+\frac{1}{4(1+2x)^2}\right]
=1+\frac{x^2(9-6x-12x^2)}{(1-4x^2)^2}.
\]
Its quadratic remainder, the refined density row, and the full normal Hardy inequality retain a decrease \(3N^2\kappa/(8e)\), with positive kinetic allowance \(3104(\kappa e/F)T\), after absorbing the explicit scalar cost \(64320N^2\kappa/F\).

The simultaneous multiplication cancellation is essential. Relative to the source \(X=B+Y\), the two displacements are \(hY\), with \(h=1,-3\). Their moments are \(\mathbb Eh=0\), \(\mathbb Eh^2=3\), \(\mathbb Eh^3=-6\), and \(\mathbb Eh^4=21\). The original ordered quartic expansion gives
\[
\mathbb E[V(X+hY)-V(X)]\le30N|Y|^2R_X^2+33N|Y|^4.
\]
The mass difference is exactly \(3Nm^2|Y|^2/2\), and the complete signed Yukawa difference is zero as an operator. With \(f=\kappa^{-1/2}\chi\) and \(b=\sqrt{1-f^2}\), the coherent three-branch channel is
\[
\sigma=b\rho_Eb+\tfrac34U_+f\rho_EfU_+^*
+\tfrac14U_-f\rho_EfU_-^*.
\]
Each sign joins all disjoint type charts coherently; overlapping images of the two signs are allowed. The entropy loss is at most \(\log3\). Weighting before maximizing coefficients makes the kinetic cost \(O(N^2e/F)\) and multiplication cost \(O_m(eN)\), using actual \(\langle T\rangle=O(N^2)\) and \(\langle R_X^2\rangle=O(N)\). The negative weight becomes one. Original form-domain closure, weak cutoffs, normal-origin Hardy capacity, and ordinary outer-image zero extension justify Gibbs minimality. No first-order absolute Yukawa cost is paid in this signed average.

A finite positive probability mixture of nonzero real dilation scales cannot remove the next metric coefficient while retaining strict flat kinetic contraction: \(\mathbb Ez=1\) and \(\alpha=\mathbb Ez^{-2}<1\) imply \(\mathbb Ez^2\ge1/\alpha>1\). The quadratic metric coefficient is \(3(\mathbb Ez^2-1)>0\). This limits that scalar-dilation family only. The new theorem still supplies neither coverage nor actual probability control of the factor-two residual event outside the known cores.

The [thermal-test obstruction](../msg/thermal-test-low-inertia-obstruction40.md) strengthens the earlier first-moment inference obstruction. For each fixed positive integer \(j\), mass \(m>0\), and \(f_N\to\infty\), \(f_N=N^{o(1)}\), there are original singlet pure states \(\Psi_N=\varphi_N\Omega_F\), with real positive even Schwartz \(\varphi_N\), satisfying
\[
\langle T+V+M_m+|F|\rangle\le C_{j,m}N^2,
\qquad \Pr\{\lambda_j>f_N/N\}\le C_{j,m}/\sqrt{f_N}.
\]
Here \(F\) denotes the Yukawa multiplier, not the preceding tube scale. Start with the positive Haar-projected Gaussian seed and put \(r=\max\{2,\lceil\sqrt{j+1}\rceil\}\). Its kinetic, quartic, and mass means have positive upper and lower multiples of \(N^2\): the pairwise covariance is \(N^{-1}I\) on an intersection of codimension at most \(2(2rN-r^2-1)\), the bracket partial traces are \(2NI\), and ordinary uncertainty controls the kinetic lower bound. A unique dilation solves \(T_0=2a^6V_0+a^4M_0\), with
\[
(64+4m^2)^{-1/4}\le a\le
\max\{1,[(1+2r)/12]^{1/6}\}.
\]
It preserves the moment orders and low-inertia concentration. For \(j=5\), the explicit probability constant remains 72.

These states satisfy all 81 linear flavor virials, scalar position-multiplier stationarity, and the nonnegative double-commutator form for every physical Hermitian multiplier of either definite inversion parity in the stated weak first-derivative polynomial-growth class. In fact,
\[
\mathfrak C_H(Y;\Psi_N)
=\frac1N\int\varphi_N^2\sum_\mu
\|\partial_\mu Y\,\Omega_F\|^2\,dX\ge0.
\]
The full matrix kinetic cross terms cancel by \(\partial(Y^2)=\{Y,\partial Y\}\); the Yukawa double commutator is odd in \(X\). Bosonic \(O(9)\) invariance suffices for the flavor identities; no Spin(9) invariance of the chosen fermion vacuum is asserted. The class includes crossed Yukawa currents times admissible even inertia cutoffs. It does not include arbitrary mixed-parity multipliers, full stationarity, unrestricted passivity, KMS, or Gibbs minimality. The result therefore does not contradict actual Gibbs suppression or the original BFSS claim.

A bounded complementary check makes this parity boundary concrete. Let \(n\) be the fermion number in the fixed polarization, so \(n\Omega_F=0\), and decompose \(F=F_0+F_++F_-\), with \([n,F_\pm]=\pm2F_\pm\), \(F_-=F_+^*\). The original color antisymmetry eliminates a vacuum scalar term, so \(F\Omega_F\) is purely two-particle. For the preceding \(\Phi=\varphi\Omega_F\), put
\[
S=\int\varphi^2\|F(X)\Omega_F\|^2\,dX,
\qquad K=\frac1N\sum_\mu\|\partial_\mu F\,\Omega_F\|^2.
\]
Since \(n\Phi=0\) and \(nF\Phi=2F\Phi\), expanding the original form gives
\[
\mathfrak C_H(n+\varepsilon F;\Phi)=-4\varepsilon S+\varepsilon^2K.
\]
For \(N\ge2\), \(S,K>0\). Otherwise every \(\Gamma^I\otimes\operatorname{ad}_{t_a}\) would preserve the chosen fermion number, forcing the real spin complex structure to commute with all \(\Gamma^I\). The 256 products of the first eight Clifford generators span \(M_{16}(\mathbb R)\), whose scalar commutant contains no complex structure. Positivity of \(\varphi\) then proves \(S>0\). Thus sufficiently small positive \(\varepsilon\) detects these particular trial states. All products are polynomial multipliers on a Schwartz vector in the original physical form domain.

For actual Gibbs states, write \(F_{\rm pair}=F_++F_-\) and \(R=[F,[F,n]]\). Stationarity and positivity of the polarized double-commutator form instead give
\[
|\langle R\rangle_\rho|^2
\le-4\langle F_{\rm pair}\rangle_\rho\,
\langle[F,[H,F]]\rangle_\rho.
\]
This particular cross expectation is zero by the complete system's Spin(9) symmetry: the average of \(n-4(N^2-1)I\) is zero, while \(F\) is invariant, hence the average of \(R\) is zero. It gives no low-inertia coercivity. An attempted numerical upper bound on the last factor also omitted the generally nonzero cubic terms \(\sum_I\langle[Y_{II},[F,Y_{II}]]\rangle\), where \(Y_{II}=\sum_a x_I^a\partial_{I,a}F\). The kinetic contribution alone cannot close it. The current author, existing peer, and root checked the mixed-parity calculation; the final symmetry conclusion was checked by the author and root.

The [heavy-star row theorem](../msg/heavy-star-resolvent-row40.md) strengthens the previous auxiliary counterexample using exactly nine coordinates at \(N=9\). Let \(a=\operatorname{diag}(8,-1,\ldots,-1)/\sqrt{72}\), take \(X_l=E_{0l}+E_{l0}\) for \(1\le l\le8\), and \(X_9=Ma\). With \(t=9M^2/8\), the inertia sectors have eigenvalues \(18,2,7+t,11+t\), dimensions \(1,63,8,8\), and original Parseval rows \(81,9,(9/8)(11+t),(9/8)(7+t)\). Therefore
\[
\frac{C_a}{N}=\frac{27}{5}-\frac{14}{25+t}-\frac{22}{29+t}
\nearrow\frac{27}{5}.
\]
Every uniform bound \(C_a\le cN\) must have \(c\ge27/5\). At \(M=8\), \(C_a/N=5+1854/48985>5\); positive inertia and the simple radial eigenvalue give an open violation with all nine coordinates nonzero. No extra flavor or growing-rank star is used. A hypothetical upper constant \(c<6\) would give a positive spectral-power coefficient only for \(q<18/c-1\) in \(S_q=\operatorname{Tr}(\mathcal I+\varepsilon)^{-q}\). The earlier gradient power is \(p_{\rm old}=q+1\), so the remaining intended interval could only be \(3<p_{\rm old}<10/3\). Such an upper theorem and every dependent Hardy conclusion remain unproved.

Two other bounded checks explain current method limitations. First, the completely monotone filter certificate for the Gaussian-count bridge retains a logarithmic cost. Let \(f(0)=1\), \(h=-f'/f\), \(s=h(0)<\infty\), and \(M=\sup_{x>0}xh(x)<\infty\). The filter may depend on rank and chosen scales, but not on the configuration. With \(Z=\operatorname{Tr}f(\mathcal I)\) on the full matrix space, the unitary-mixture row proof gives
\[
|\nabla Z^{1/4}|^2\le sM.
\]
Indeed \(w=-f'\) is completely monotone with mixture mass \(s\), \(W=\sum_a w(\lambda_a)\le sZ\), \(\sum_a\lambda_aw(\lambda_a)\le MZ\), and \(\|Q_w\|\le4\sqrt{sW}\). These inequalities give the displayed derivative certificate, including the scalar mode.

Fix \(\kappa\in(0,1)\) and \(C>0\), independently of \(N\). If positive \(u,v\) satisfy \(f(u)\ge\kappa\), \(f(v)\le C/N^2\), and \(N^2>C/\kappa\), then \(v>u\). The decreasing logarithmic slope implies, with \(L_f=-\log f(v)\),
\[
\frac vu\ge\frac{L_f}{-\log\kappa},\qquad
L_f\le\int_0^v\min(s,M/x)\,dx\le2\sqrt{sMv},\qquad
\frac{v^2sM}{u}\ge\frac{L_f^3}{4(-\log\kappa)}.
\]
Use \(v=c_*\gamma\), original Gaussian variance \(\gamma/N\), physical threshold \(u=e/N\), and the established uniform Gaussian gap. The mean of \(Z^{1/4}\) is at most \(B=(1+C)^{1/4}+1\) eventually. For \(16B^4/\kappa\le j\le N^2-1\), concentration and the free bridge at \(\tau=2v/c_*\), split at \(\Lambda=c_*^2\sqrt\kappa N\sqrt j/(64v^2sM)\), give
\[
\Pr_\rho\{\lambda_j\le e/N\}
\le2\exp\!\left[-\frac{c_*\sqrt\kappa N\sqrt j}{16vsM}\right]
+\frac{128C_TNv^2sM}{c_*^2\sqrt\kappa\sqrt j},
\qquad \operatorname{Tr}\rho T\le C_TN^2.
\]
Since \(Nv^2sM=e(v^2sM/u)\) and \(L_f\ge2\log N-\log C\), this particular certified kinetic allowance cannot improve past order \(e(\log N)^3/\sqrt j\). This is a lower bound on a sufficient error allowance, not on the true probability or the actual gradient. Heat filters with \(M=\infty\), a sharper gradient theorem, an improved mean mechanism, and extra Gibbs information remain outside it. The stronger heat-gradient estimate was not proved. The filter author, existing peer, and root checked the argument and constants.

Second, one concentrated low direction does give a gap-free reducing approximation, but not the needed strong remainder. If \(u\) is traceless Hermitian, \(\|u\|_{\rm HS}=1\), \(\beta=\|u\|_{\rm op}\ge K^{-1/2}\), and \(\mathcal E_X(u)=\sum_I\|[X_I,u]\|^2\le\varepsilon\), then some proper spectral projection \(P\) has
\[
1\le\operatorname{rank}P\le4/\beta^2\le4K,
\qquad
\|X-[PXP+(1-P)X(1-P)]\|^2
=\mathcal E_X(P)\le16\varepsilon/\beta^4\le16K^2\varepsilon.
\]
Choose the sign so the largest eigenvalue is \(\beta\). The at most \(4/\beta^2\) distinct levels in \((\beta/2,\beta]\) partition an interval of length \(\beta/2\) into gaps \(\Delta_l\), with \(\sum_l\Delta_l^2\ge\beta^4/16\). For each eigenpair its squared difference dominates the sum of squared crossed gaps, so \(\mathcal E_X(u)\ge\sum_l\Delta_l^2\mathcal E_X(P_l)\). This proves the cut estimate. If \(N\ge2K^2\), the centered square \(u^2-I_N/N\) has norm squared at least \(\beta^4/2\) and energy at most \(4\beta^2\varepsilon\); after normalization its inertia is at most \(8K\varepsilon\). The geometry author, same peer, and root checked these statements. The selected spectral cut is not asserted to be an orbit-normal nearest point; no strong complementary gap, fixed factor-two/eight spectral propagation, or actual Gibbs probability is established. Deterministic examples outside the strong cores were also tested, but their separated diffuse cluster is already covered by existing Hardy estimates; they provide no new physical obstruction.

The remaining sufficient target from continuation 39 is unchanged: control the actual event \(\{\lambda_j\le e/N,\lambda_{8j}>2e/N\}\) outside the two known cores with errors summable on its specified threshold/index ladder. The signed theorem improves the general-core cost but supplies no missing residual bound. The coarse core retains its earlier cubic scale until an independent improvement there is proved. The thermal-test obstruction rules out deducing global fixed-index suppression from the listed tests alone. It does not itself rule out using those tests to control the smaller residual event after removing known cores, because its trial states have not been shown to concentrate in that residual. The mixed-parity detector illustrates a distinction but supplies no quantitative replacement. Unrestricted charged-to-singlet comparison, the complete rank defect, pressure uniqueness, and the requested energy limits all remain open.

Root freshly read every paragraph and all 56 numbered displays across the three complete proofs, every surrounding domain and scope argument, and the entire sole [signed-dilation review](../msg/signed-dilation-gibbs-suppression-review40.md), [thermal-test review](../msg/thermal-test-low-inertia-obstruction-review40.md), and [heavy-star review](../msg/heavy-star-resolvent-row-review40.md). The final source-provenance changes and accepted hashes were checked separately. Every mathematical and domain audit passed. The records distinguish shared development followed by separate complete verification from blind independent discovery.

All three proof authors read the entire new journal section and the status overview, all three new result paragraphs, completion table, and first next-direction paragraph. The bounded-probe authors also read the complete section and the relevant status scope. Root and the signed and thermal authors identified an overstatement in the synthesis: the trial-state obstruction does not itself refute the residual estimate outside known cores. All three affected passages were narrowed to global fixed-index inference, with that distinction explicit; root and the signed author read back the corrections. The filter author requested fixed rank-independent filter thresholds and the full eigenvalue-index range; these were added and read back by root and that author. The cut statement was clarified to concern the selected spectral projection, and its centered square was made explicit. No proof formula changed.

Scoped document validation passed for the eight changed files: all 56 sequential source tags, mathematical delimiter pairs, local links and linked heading anchors, three frozen proof/review pairs and three physical-dependency hashes, control characters, final newlines, and whitespace. Historical backticked delimiter examples were excluded from mathematical counting. These checks supplement the full mathematical audits. The completion table retains every unresolved judgment. This batch is the stopping point explicitly requested by Owner; the subsequent operational step is to commit it, confirm that all subagents are stopped, and pause the original goal without marking it complete.
