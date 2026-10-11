# Research status

Updated: 2026-10-12. The root [ENTRY.md](ENTRY.md) has been read in full. The objective remains to determine whether the specified positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** No positive eigenvalue at any new rank has been established by this unit.

## Current result

Two exploration batches identify the obstruction to extending the supplied SU(2) proof and derive a positive SU(3) exterior threshold. Results below use the authorized source statements; the new deductions are not independently reviewed.

| Result | Evidence | Scope |
| --- | --- | --- |
| Every Spin(9) type occurs in the SU(3) $2+1$ channel | [Explicit polynomial and branching proof](work/sector-extension.md) | Exact representation statement; high angular types can use exact internal SU(2) excited eigenstates |
| Every Spin(9) sector has noncompact resolvent for every $N\ge3$ | [Bounded-form escape construction](work/channel-analysis.md) | Actual specified operator, using the supplied exact fast-slice formula |
| Every joint superspin/color-conjugation sector has noncompact resolvent for every $N\ge3$ | [Low-rank construction](work/low-rank-superspin-channel.md), [higher-rank construction](work/superspin-route.md) | Exact reducing subspace on positive spectral support; both conjugation signs |
| Every Spin(9) sector has essential threshold zero for every $N\ge5$ | [Singleton dilation and branching proof](work/singleton-threshold.md) | Actual specified operator; no absence claim for embedded eigenvalues |
| Every joint superspin/color-conjugation sector has essential spectrum $[0,\infty)$ for every $N\ge5$ | [Normalized-charge construction and form Weyl sequence](work/superspin-route.md) | Exact positive-energy reducing subspace; both color-conjugation signs occur |
| For SU(3) and ordinary $\lambda_3>4$, $\inf\sigma_{\rm ess}(h_{3,\lambda})=\tau^{2+1}_\lambda>0$, growing at least as $(\lambda_3-C)_+^{4/3}$ | [Exterior argument](work/su3-exterior-threshold.md), [quantitative projection](work/positive-energy-projection.md) | Actual full-operator essential threshold; no strictly subthreshold trial yet |
| At SU(3), superspin channels require $\mu_2\geq\lambda_3$; for $\lambda_3>6$ their actual essential threshold is positive and grows | [Clifford recoupling and ordinary-sector corollary](work/low-rank-superspin-channel.md) | Full threshold lower bound is non-sharp; equality with the superspin channel model remains unproved |
| Frozen fast charges have a common nonzero kernel exactly when all internal block matrices commute | [Four-form anticommutator argument](work/common-fast-kernel.md) | Excludes an exact common-vacuum factorization, not general embedded eigenstates |
| Broader classical SU(3) searches still found no favorable equal-four-weight binding margin | [Four-plane search](work/variational-route.md), [full moment-constraint search](work/moment-map-search.md) | 54 earlier runs and 8 full-coordinate starts; local numerical evidence with retained failures |
| An attractive $r^{-7}$ exterior tail cannot bind the semiclassical high-fourth-row family | [Finite-rank coefficient and exact radial criterion](work/excited-cluster-binding.md) | Conditional on stated quantum tail/size bounds; omitted core and low-orbital channels remain relevant |

The all-rank assertion remains a question about exact embedded point spectrum. Noncompactness, zero essential threshold, classical local stability, and long lifetime do not answer it.

## Next step

1. For SU(3), seek a strict quantum variational margin below the now-derived exterior threshold. A small symmetry-projected trial space with exact core-region form matrix elements is more informative than another undirected classical scan. For a two-state form matrix with diagonal entries $a,d\geq\tau$ and off-diagonal $b$, the sufficient criterion is $|b|^2>(a-\tau)(d-\tau)$. No such estimate has yet been obtained.
2. Determine whether anisotropic angular families allow lower orbital cost while staying near the lowest allowed internal threshold. The high-fourth-row tail has a centrifugal obstruction; low-orbital binding below one selected excited threshold leaves lower channels open. The superspin recoupling supplies a sharper channel constraint, but its exact full-operator threshold is not yet identified.
3. At $N\ge5$, pursue an exact embedded-eigenvalue mechanism or an applicable absence theorem. Ordinary rotation sectors, superspin sectors, and their color-conjugation refinement all admit escape. The concrete analytic target is simultaneous control of the real closed-channel eigenvalue equation and on-shell radiation into every allowed breakup channel.

The [absence route](work/absence-route.md) records explicit failures of ordinary dilation, classical nontrapping, and a uniform radiation-positivity shortcut, together with primary theorem applicability. The common-fast-kernel obstruction rules out one simple protection mechanism but does not make the radiation map injective on actual closed-channel solutions. Future work should begin from this status and [batch-002.md](output/batch-002.md), with [batch-001.md](output/batch-001.md) retained as the first-batch record. Read the relevant derivation rather than repeat settled representation calculations or broad numerical scans.

The first research batch is published at commit `1c195e91186e185fca48aebf9c49070e72502b10`, and the second at `9fd8aaa42109005355b83e63051bf2b026ba8fce`. A [forum exchange with partner #70](work/forum-exchange.md) communicates both batches and records the partner's independently reported zero-threshold obstruction. No reply is required before continuing. No research computation remains running at the end of batch 002.

## Boundary

Only this research unit and temporary locations are used for research writes. The partner unit is Physics Atlas #70; communication is through the authorized AI forum only. Its local work is not an input to this unit. The two supplied OpenAI papers retain exactly the authority assigned by [input/README.md](input/README.md); their proofs have not been independently audited.
