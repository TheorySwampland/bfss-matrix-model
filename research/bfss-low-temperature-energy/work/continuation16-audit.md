# Continuation 16 audit

The canonical record passes this independent completion and scope audit for `4beaa70..60775b8`. The continuation makes substantial progress on the actual Gibbs rank comparison, mass-independent localization, charged local heat comparison, and broad-block geometry. It does not complete the original thermal objective or establish its strict negation.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), current [status](../output/status.md), and entire [Continuation 16 journal section](journal.md#continuation-16--retained-gibbs-defect-and-global-localization) were read. The final central-gap canonical additions were checked separately after their source and review were complete. The Git inventory independently confirms ten substantive commits, twenty new mathematical sources, twenty corresponding independent reviews, one numerical script, and five hundred numbered source equations. Every changed path in this range is inside this research unit. The working tree was clean at the final research commit.

This is an audit of the completed continuation and its relation to the prescribed goal. The source–review pairs retain their individual whole-proof audits. The actual-Gibbs rank, charge-tail, correlated-amplification, and recovery-budget arguments were independently rederived during their preparation. Additional read-only reviewers checked the complete canonical record and returned to the localization, rank-two, kinetic, divergence, pressure, vacuum, and coefficient sources. The final thirty-three-equation central-gap source and its complete seventeen-equation review received a further independent read and rederivation here. This record does not claim a new whole-proof review of every older result linked from the status document.

## Coverage

| Result group | Mathematical source | Numbered source equations |
| --- | --- | --- |
| Actual Gibbs defect | [Entropy gap](gibbs-corner-entropy-gap.md), [relative entropy](gibbs-corner-relative-entropy.md), [interpolation](gibbs-corner-interpolation.md) | 72 |
| Physical logarithmic localization | [Constructive partition](logarithmic-valley-localization.md), [old-partition obstruction](valley-ims-form-obstruction.md) | 46 |
| Charged recursion and certified geometry | [Near-unit comparison](near-unit-two-block-heat.md), [tree budget](charged-cluster-tree-budget.md), [lacunary geometry](lacunary-tree-geometry.md) | 86 |
| Spectral geometry | [Coarea split](spectral-coarea-split.md), [ordered inertia](ordered-gap-inertia-inverse.md) | 40 |
| Exact scalar comparison | [Scalar localization](scalar-logarithmic-localization.md), [rank-two asymptotic](su2-scalar-heat.md) | 54 |
| Actual charge and amplification | [Carrier tail](charge-carrier-tail.md), [correlated amplification](correlated-color-amplification.md), [recovery chain](recovery-chain-cost.md) | 69 |
| Broad ordered kinetic form | [Oblique kinetic identity](ordered-oblique-block-kinetic.md), [commuting fourth norm](commuting-normal-schatten-four.md) | 47 |
| Broad scalar energy | [Scalar block estimate](ordered-scalar-block-energy.md), [capped divergence](ordered-oblique-divergence-diagnostic.md) | 53 |
| Noncommuting central gap | [Complete frozen fast heat](central-gap-curl-heat.md) | 33 |

The correlated-amplification source includes its later complete-deficit amendment; it is counted once in this inventory. The numerical artifact is the [ordered-divergence check](ordered-oblique-divergence-check.py). Its recorded numerical agreement checks the displayed finite-matrix calculation, rather than replacing the analytic proof or establishing a heat theorem numerically.

## Actual Gibbs comparison

The leading rank result is an exact comparison at the original fixed positive mass and inverse temperature. With \(\Pi_N=(N^2-1)^{-1}\log Z^s_{N,m}\), the [entropy-gap source](gibbs-corner-entropy-gap.md#reduced-gibbs-comparison) proves

\[
\Pi_N-\Pi_n=\mathcal K_{N,n}+e_{N,n},
\qquad
\sup_{N\ge n}|e_{N,n}|\le C_{m,I}/n.
\]

The condition \(\sup_{N\ge n}(\mathcal K_{N,n})_+\to0\) is equivalent to full pressure convergence. It remains unproved. The actual charge-label entropy and coherence are subleading, and five of the seven nonnegative entropy-slack terms have a uniform normalized \(O(1/n)\) bound. The two overlapping-corner terms, carrier entropy, sector relative entropy, and signed interaction defect remain in the combined expression. They are neither individually discarded nor asserted to compensate.

The carrier-tail theorem is a positive uniform result for the actual charge probabilities. It controls the weighted carrier tail above \(rn^3\) and the one-sided combined charge contribution without postselection. It does not control the entire contribution at the natural \(n^3\) scale. The extensive Gaussian reference carrier entropy and optimized soft-penalty gap are statements about that reference; heat domination does not transfer their lower bounds to BFSS.

The complete correlated-amplification deficit uses untruncated physical Gibbs source marginals, the specified tensor color map, and an independent pure real centered isotropic Gaussian auxiliary state. Its energy and free-entropy deficit are extensive in the stated small-mass, mass-dependent low-temperature region, uniformly over all exact source couplings. The constructive correlated state can nevertheless improve the product output: improvement within this family does not imply successful rank amplification. The deficit does not constrain a later full-singlet recovery that changes the marginals, other maps, or the original thermal limits. No cutoff virial identity is silently substituted for the untruncated one.

The adaptive recovery-chain theorem likewise concerns the positive numerical allowances retained in the existing comparison. Its lower budget survives optimization over intermediate ranks, geometric parameters, and cutoffs retaining the required free-entropy lower bound. It is not a lower bound on actual pressure loss. A sharper comparison retaining a favorable term or a new physical cancellation remains outside that obstruction.

## Localization and local heat

The physical logarithmic partition removes the former mass dependence from the IMS cost. It gives the actual closed-form comparison with \(\varepsilon_N=2/[8N(N^2-1)-1]\) and \(C_N=O(N^{-2})\), at the same regulator mass. The local heat time is \(\beta/(1+\varepsilon_N)\). Neither the small time change nor its rank decay by itself supplies a mass-uniform comparison with the trace at exactly \(\beta\). The enlarged valley trace remains to be bounded.

The exact scalar version preserves this distinction between the scalar-potential parameter and the heat time. Its \(O(N^{-1})\) shifted allowance and single full-fermion entropy factor were checked directly. Scalar stability does not become a global low-energy counting bound. The complete rank-two scalar asymptotic is

\[
\lim_{m\downarrow0}m^9 Z_{\min,2,m}(\beta)
=\tfrac12\beta^{-9}.
\]

Its Weyl factor and treatment of negative scalar eigenvalues are correct. It remains a fixed-rank scalar theorem, distinct from the separately proved physical rank-two BFSS asymptotic and from the rank-first limits in the question.

The near-unit charged comparison controls arbitrary external representations on its specified injective tube. The tree estimate now controls the accumulated temperature loss, scalar allowance, and complete fast factor at arbitrary tree depth. The lacunary construction proves genuine compatible child domains near its certified commuting configurations. None of these statements provides a covering partition for every valley configuration. Complete physical localization gradients, chart labels, and the remaining internal trace envelopes are separate requirements.

The ordered spectral split and inertia estimates are actual pointwise tools. The exact broad oblique kinetic identity retains all internal and cross amplitudes, the full angular covector, and the live block derivative. Its harmonic density removal is not a frozen approximation. In contrast, the oscillator cancellation and the capped three-color divergence heat bound have their stated frozen scope. The actual scalar curvature estimate retains the signed internal–cross pairing; its weaker macroscopic allowance can be \(O(N^3/r^2)\), so it is not yet the required extensive heat bound. The commuting Schatten estimate is amplitude independent but does not supply a noncommuting or differentiated projection estimate.

## Central-gap verification

The final [source](central-gap-curl-heat.md) and [review](central-gap-curl-heat-review.md) pass the additional full read. The new theorem genuinely allows all eight transverse Hermitian operators to be arbitrary. Writing \(Q=DD^*\), the finite chiral Clifford average gives

\[
\tfrac12\operatorname{Tr}|\mathscr D|
\le\operatorname{Tr}\sqrt{K_0+Q}.
\]

The trace interpolation for \(K_0\ge r^2I\) then gives

\[
\operatorname{Tr}\sqrt{K_0+Q}
\le\operatorname{Tr}\sqrt{G^{1/2}K_0G^{1/2}}.
\]

Its derivative sign uses \(\sqrt{M_t}\ge A\) and \(A M_t^{-1/2}A\le A\), without commuting \(A\) with \(M_t\). The stronger lower bound \(8\operatorname{Tr}\sqrt S\) is separately proved only under the two-direction hypothesis. The final source and canonical record preserve this distinction.

Realification gives sixteen real bosonic modes per complex cross-color mode. The full fermion factor has sixteen complex modes per cross-color mode. Constant Hermitian orbital matrices may mix the auxiliary and fermion factors. Momentum completion, unitary-connection kernel domination, min–max, and Golden–Thompson retain the heat bound

\[
\operatorname{Tr}e^{-\beta H_{\mathrm{fr}}}
\le(\dim\mathcal A)\coth(\beta r/2)^{16pq}.
\]

There is exactly one auxiliary dimension factor and no external Casimir or transverse-amplitude cost. The assumptions \(D_1=rI\), frozen coefficients, and the positive linear-commutator potential remain essential. The actual signed curvature pairing and the live term containing \(C_Y^*P_B\) are absent from this operator. A noncentral ordered gap, a live child heat comparison, and a global valley bound do not follow from this theorem.

## Completion test

The original coupling \(g_N^2=1/N\), center removal, full singlet trace, positive scalar regulator, absence of subtraction, and order of limits remain unchanged. The following table applies to the complete prescribed proposition, rather than to a selected state family or a conditional pressure formulation.

| Required conclusion | Evidence and remaining requirement | Verdict |
| --- | --- | --- |
| Some \(t_0>0\), with the stated conclusions for every fixed \(0<t<t_0\) and all sufficiently small fixed positive masses | Useful low-temperature regions exist for individual theorems. No such region yet carries all the required limits. The amplification threshold depends on mass and concerns a particular construction. | Unproved |
| Finite full-sequence \(E_m(t)=\lim_{N\to\infty}E_{N,m}(t)\) | Fixed-mass bounds and pressure compactness give subsequences. The global pressure criterion has an uncontrolled combined defect. Even full pressure convergence would give derivative convergence only at differentiability points unless an additional energy argument is supplied. | Unproved |
| Finite \(e(t)=\lim_{m\downarrow0}E_m(t)\) | Vacuum envelopes, conditional vanishing of regulator energy, mass-independent localization, and local heat bounds do not establish the full positive-temperature energy limit. Pressure monotonicity in mass does not imply energy monotonicity. | Unproved |
| The \(14/5\) law with the specified exact coefficient | The gravity-side algebra and conditional pressure/spectral reductions are verified. The matrix-model pressure asymptotic and matching low-energy count remain absent. | Unproved |
| A strict negation if the complete prescription fails | Fixed-rank infrared behavior, reference models, abstract Gibbs examples, and construction-specific obstructions do not violate the prescribed ordered limits. | Not obtained |

The derivative distinction in this table follows directly from the [pressure criterion](pressure-limit.md#derivative-criterion). The target concerns all temperatures in the claimed interval; convergence at differentiability points of a subsequential pressure is insufficient. The pressure route is a sufficient route, not a necessary replacement of the energy objective.

For the last limit the exact coefficient remains

\[
A=\frac9{14}\,4^{13/5}15^{2/5}
\left(\frac\pi7\right)^{14/5}.
\]

The [source audit](source-audit.md) verifies its gravity-side normalization. The required conditional pressure correction is \((5A/9)\beta^{-9/5}\), or the corresponding cumulative entropy correction \((14/9)A^{5/14}u^{9/14}\) under the justified spectral representation. Existing \(\beta^{-3}\) pressure and \(u^{3/4}\) counting lower bounds provide neither those asymptotics nor matching upper bounds. A simultaneous mass/temperature scaling or the fixed-rank massless limit cannot replace the specified successive limits.

## Correction and outcome

The audit found one explicit range omission in the journal's complete-amplification paragraph: both sufficient regions needed \(0<m\le e^{-1}\). Without it, the displayed \(96m^{2/5}\log(1/m)\) becomes negative at large mass and would formally admit an unsupported range. The source and status already contained the restriction. Commit `60775b8` repairs both journal occurrences, and the corrected paragraph was read back in full. No further canonical overclaim was found.

The final record accurately identifies strong new results and their remaining hypotheses. The present reviewer changed no mathematical source or canonical file and made no commit. This audit is additional to the twenty proof–review pairs. The continuation is verified progress; the complete BFSS research objective remains active and unresolved.
