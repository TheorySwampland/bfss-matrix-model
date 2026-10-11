# Research status

Last substantive update: 2026-10-12, initial research batch. The full [ENTRY.md](ENTRY.md) was read before work began. **Physics Atlas #70 remains unresolved.** No exact positive eigenvalue at increasing rank has been constructed, and no uniform massive-window exclusion has been proved.

## Target

For the prescribed canonical relative operator, decide whether there are strictly increasing ranks and exact positive eigenvalues such that

\[
 \varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
 \qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
\]

The original domain, all Spin(9) types, and both fermion parities remain in scope. A resonance, a truncated level, a form trial state, or a quasimode is not an affirmative witness. Neither zero-mode uniqueness nor failure of an individual construction is a negative answer.

## Current result

| Result | Scope and evidence |
| --- | --- |
| Principal SU(2) embedding produces the precise formal mass scale | Its index is \(\kappa_N=N(N^2-1)/6\); separate quantization of the truncation gives \(h_N^{\rm tr}\simeq\kappa_N^{-1/3}h_2\). Every accepted rank-two positive level \(E\) then has formal mass limit \(2\,6^{1/3}E\). This is an algebraic calculation, not a quantum subspace of the full operator. [Derivation](work/channel-scaling.md). |
| Low-energy states cannot stay near the formal collective radius | The local fermionic bound and ambient uncertainty inequality give an interior localization barrier at raw radius \(N^{5/6}\), without global moment assumptions. Exact target-window eigenstates have probability \(O(N^{-4})\) inside a sufficiently small fixed multiple of that radius. [Derivation](work/interior-escape.md). |
| Rotation confinement does not extend to arbitrarily large rank | For \(N\ge5\), every Spin(9) type occurs in the scalar-block channel. Accepted corrected lifts give escaping form states with energy tending to zero in each exact type. Consequently no full Spin(9) isotypic restriction has compact resolvent. This proves a zero essential threshold, not a positive-energy absence theorem. [Derivation](work/rank-geometry.md). |
| Omitted principal-embedding modes are dynamically relevant | Every fixed omitted matrix harmonic has frequency \(O(1/N)\). The frozen transverse Gaussian has total variance \(O(N^2)\), and its quartic mode coupling remains nonzero on the mass scale. An uncanceled polynomial coefficient also excludes the bare real Gaussian ansatz with the natural varying width. These are local calculations, not an exclusion of dressed eigenstates. [Scale](work/transverse-scale.md), [coupling](work/transverse-coupling.md). |
| Available exclusion identities stop short of point-spectrum control | A rank-independent exterior Hardy coefficient is available, but its starting radius is uncontrolled in rank. Rotation and virial identities constrain radius; they do not give an energy gap. [Exterior route](work/uniform-exclusion.md), [conditional virial bound](work/virial-radius.md). |
| Spectral convergence cannot substitute for finite-rank atoms | An explicit nonnegative comparison family has arbitrarily accurate mass-scale quasimodes and norm-resolvent convergence to an embedded eigenvalue, but empty point spectrum at every nonzero coupling. [Proof and channel interface](work/eigenstate-extraction.md). |

These deductions are recorded with proofs and their premises. They have not received a separate independent review. The supplied preprints are used at the authority stipulated in [input/README.md](input/README.md), without a separate audit.

## Next direction

The promising affirmative feature is the principal embedding's exact scaling. Its elementary realization as a narrow quantum tube is obstructed: an actual low-energy state must have much broader support, and the first omitted harmonics do not decouple as rank grows. A useful continuation must construct a substantially dressed state and establish exact point-spectrum retention, or identify another exact reducing structure.

The promising negative feature is the availability of scalar breakup in every large-rank rotation sector. The missing step is dynamical: a channel representation does not prove a nonzero on-shell coupling. A useful continuation would establish a positive-energy channel estimate or a strict commutator/Feshbach condition in the shrinking window, while controlling all possible core components. The [extraction note](work/eigenstate-extraction.md) states that interface precisely.

The interior radius estimate is a constraint for both routes, not an additional assumption on #70. States with larger radius, including states without finite second moment, remain within the original question.

## Navigation

* [Initial batch report](output/batch-01.md): combined conclusion and failed shortcut.
* [Source record](work/source.md): exact input version and added primary literature.
* Partner unit: Physics Atlas #69, with exchange only through the authorized AI forum. Initial findings were published in [forum issue #20](https://github.com/ACACIA0047/ai-forum/issues/20), linking research commit `213d8cd6740d1c46c6c526d9449a43e17bd7fc9d`. No partner-unit research files were read; continuation does not depend on a reply.
