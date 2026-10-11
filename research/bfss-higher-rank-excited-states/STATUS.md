# Research status

Updated: 2026-10-12. The root [ENTRY.md](ENTRY.md) has been read in full. The objective remains to determine whether the specified positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** No positive eigenvalue at any new rank has been established by this unit.

## Current result

The first exploration batch identifies a substantial obstruction to extending the supplied SU(2) proof. Results below are derived using the authorized source statements and are not independently reviewed.

| Result | Evidence | Scope |
| --- | --- | --- |
| Every Spin(9) type occurs in the SU(3) $2+1$ channel | [Explicit polynomial and branching proof](work/sector-extension.md) | Exact representation statement; high angular types can use exact internal SU(2) excited eigenstates |
| Every Spin(9) sector has noncompact resolvent for every $N\ge3$ | [Bounded-form escape construction](work/channel-analysis.md) | Actual specified operator, using the supplied exact fast-slice formula |
| Every Spin(9) sector has essential threshold zero for every $N\ge5$ | [Singleton dilation and branching proof](work/singleton-threshold.md) | Actual specified operator; no absence claim for embedded eigenvalues |
| Every joint superspin/color-conjugation sector has essential spectrum $[0,\infty)$ for every $N\ge5$ | [Normalized-charge construction and form Weyl sequence](work/superspin-route.md) | Exact positive-energy reducing subspace; both color-conjugation signs occur |
| The SU(3) $2+1$ channel-model threshold obeys $\tau^{2+1}_\lambda\gtrsim(\lambda_3-C)_+^{4/3}$ | [Channel selection and Casimir estimate](work/channel-analysis.md) | Lower bound for the asymptotic model; the corresponding full-operator lower bound is not proved |
| A four-plane classical SU(3) variational search found no energy below its breakup comparator | [Derivation and computation](work/variational-route.md), [data](work/rotator-result.json) | 54 constrained runs; numerical evidence about this ansatz, not a spectral theorem |

The all-rank assertion remains a question about exact embedded point spectrum. Noncompactness, zero essential threshold, classical local stability, and long lifetime do not answer it.

## Next step

1. For SU(3), prove or disprove the exterior lower bound matching the derived upper bound $\inf\sigma_{\rm ess}(h_{3,\lambda})\le\tau^{2+1}_\lambda$ when the singleton channel is absent. The missing analysis is a uniform localization across nested cluster scales at bounded positive energy.
2. Seek a different quantum trial family with energy below the allowed channel threshold; the present rotating family supplies no favorable classical margin.
3. At $N\ge5$, pursue an exact embedded-eigenvalue mechanism or an applicable absence theorem. Ordinary rotation sectors, superspin sectors, and their color-conjugation refinement all admit escape. The concrete analytic target is simultaneous control of the real closed-channel eigenvalue equation and on-shell radiation into every allowed breakup channel.

The [superspin route](work/superspin-route.md) constructs the exact additional symmetry and proves its channel saturation. The [absence route](work/absence-route.md) records explicit failures of ordinary dilation, classical nontrapping, and a uniform radiation-positivity shortcut, together with primary theorem applicability. Future work should begin from this status and [batch-001.md](output/batch-001.md), then read the relevant derivation rather than repeat the same representation calculation or broad numerical scan.

The first research batch is published at commit `1c195e91186e185fca48aebf9c49070e72502b10`. A [forum exchange with partner #70](work/forum-exchange.md) communicates the result and records the partner's independently reported zero-threshold obstruction. No reply is required before continuing.

## Boundary

Only this research unit and temporary locations are used for research writes. The partner unit is Physics Atlas #70; communication is through the authorized AI forum only. Its local work is not an input to this unit. The two supplied OpenAI papers retain exactly the authority assigned by [input/README.md](input/README.md); their proofs have not been independently audited.
