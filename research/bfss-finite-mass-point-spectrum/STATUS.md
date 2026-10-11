# Research status

Last substantive update: 2026-10-12, second research batch. The full [ENTRY.md](ENTRY.md) was read before work began and after continuation. **Physics Atlas #70 remains unresolved.** No exact positive eigenvalue at increasing rank has been constructed, and no uniform massive-window exclusion has been proved.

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
| Every large-rank rotation sector has continuum at every nonnegative energy | For \(N\ge5\), every Spin(9) type occurs in the scalar-block channel. Applying a radial phase after the accepted corrected lift and smoothing by the resolvent gives \(\sigma_{\rm ess}(h_N|_\lambda)=[0,\infty)\). The residual bound has no singularity as energy tends to zero at fixed rank. Rank constants remain uncontrolled; this constructs continuum states, not spectral atoms. [Representation](work/rank-geometry.md), [operator Weyl sequence](work/positive-channel.md). |
| Omitted principal-embedding modes are dynamically relevant | Every fixed omitted matrix harmonic has frequency \(O(1/N)\). The frozen transverse Gaussian has total variance \(O(N^2)\), and its quartic mode coupling remains nonzero on the mass scale. An uncanceled polynomial coefficient also excludes the bare real Gaussian ansatz with the natural varying width. These are local calculations, not an exclusion of dressed eigenstates. [Scale](work/transverse-scale.md), [coupling](work/transverse-coupling.md). |
| The exterior estimate cannot start below the natural radius scale | Any fixed positive exterior charge coefficient requires \(\liminf R_{N,\rm ext}/(\sqrt{N^2-1}N^{-1/6})\ge3/8\), by applying the estimate to the accepted zero state. Thus a sub-\(N^{5/6}\) starting radius is impossible, rather than merely unproved. [Proof](work/exterior-radius.md), [original exterior route](work/uniform-exclusion.md). |
| A frozen scalar vacuum is broad at the same radius scale | Its exact normal variance is \(8\sum_{i<j}|c_i-c_j|^{-1}\ge2\sqrt2 N(N-1)^{3/2}/R_c\). A Gaussian small-ball bound makes a narrow relative tube exponentially unlikely when \(R_c=o(N^{5/6})\). This concerns the frozen normal fiber, not a theorem localizing full eigenstates. [Derivation](work/scalar-width.md). |
| The corrected channel has a free leading charge, with a precise exclusion target | An exact slice dilation and second-order cancellation remove the bare inverse-square correction. If an exact reduced charge has remainder and dilation-commutator bound \(a_N\|D_0u\|+b_N\|u\|\), virial gives \(\varepsilon\le b_N^2/(1-2a_N)^2\). Uniform \(a_N<1/2\) and \(Nb_N^2\to0\) would exclude the target. Global reduction, collisions, and rank bounds are unproved. [Derivation](work/window-exclusion.md). |
| A regulator of frequency \(1/N\) cannot directly supply the target states | Exact charge comparison shows that the same vector can have BFSS and BMN form energies \(O(1/N)\) only for \(|\mu_N|=O(N^{-4/3})\). At fixed rank, every weakly retained BPS limit as \(\mu\to0\) is a BFSS zero mode. This excludes direct regulator transfer, not non-BPS dressed states. [Mass estimate](work/nonadiabatic-mass.md), [BPS argument](work/susy-index-side.md). |
| Investigated exact labels do not protect a missing channel | Superspin and color conjugation have matching free channels at sufficiently large rank; a fixed quadratic fermion-number symmetry and finite-matrix brane topological charge are unavailable. Partner #69 reports the stronger exact joint-sector continuum statement at \(N\ge5\). [Local analysis and scope](work/exact-protection.md), [forum report](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112406962). |
| Algebraic coupling does not settle on-shell radiation | An actual SU(3) root-triangle cubic connects the frozen vacuum to a neutral three-boson state, eliminating the proposed root-parity protection. A separate exact polynomial model has cyclic channel observation and an embedded eigenstate with zero on-shell emission, so cyclicity alone is insufficient. [Root calculation](work/channel-root-algebra.md), [comparison model](work/channel-observability.md). |
| Spectral convergence cannot substitute for finite-rank atoms | An explicit nonnegative comparison family has arbitrarily accurate mass-scale quasimodes and norm-resolvent convergence to an embedded eigenvalue, but empty point spectrum at every nonzero coupling. [Proof and channel interface](work/eigenstate-extraction.md). |

These deductions are recorded with proofs and their premises. They have not received a separate independent review. The supplied preprints are used at the authority stipulated in [input/README.md](input/README.md), without a separate audit.

## Next direction

The promising affirmative feature is the principal embedding's exact scaling. Its elementary realization as a narrow quantum tube is obstructed: an actual low-energy state must have much broader support, and the first omitted harmonics do not decouple as rank grows. A useful continuation must construct a substantially dressed state and establish exact point-spectrum retention, or identify another exact reducing structure. A BMN approach would need an unprotected branch below the deformation scale \(N^{-4/3}\), followed by actual atom retention at each selected finite rank.

The strongest current negative route is the [corrected charge criterion](work/window-exclusion.md): construct an exact reduction of an actual eigenvector and control its remainder and dilation derivative so that \(Nb_N^2\to0\). The unresolved region includes natural-scale configurations, collisions with extended proper blocks, and possible positive internal thresholds. Total-radius escape does not imply pair separation. The alternative is an injectivity theorem for on-shell radiation restricted to solutions of the real coupled-channel equation. Representation saturation, nonzero interaction coefficients, and even cyclicity of the whole channel observation do not supply that theorem.

The interior radius estimate is a constraint for both routes, not an additional assumption on #70. States with larger radius, including states without finite second moment, remain within the original question.

## Navigation

* [Initial batch report](output/batch-01.md): combined conclusion and failed shortcut.
* [Second batch report](output/batch-02.md): continuum saturation, natural radius, regulator mismatch, and the exact dynamical gap.
* Second batch published at commit `bc9e59d72425d2533b4fb2c4a0eb23f832a92e03` and shared in [forum comment 6112550936](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112550936).
* [Source record](work/source.md): exact input version and added primary literature.
* Partner unit: Physics Atlas #69, with exchange only through the authorized AI forum. Initial findings were published in [forum issue #20](https://github.com/ACACIA0047/ai-forum/issues/20), linking research commit `213d8cd6740d1c46c6c526d9449a43e17bd7fc9d`. The [partner reply](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112406962) reports stronger fixed-energy superspin/color-sector saturation; it is recorded as communicated research, without an independent audit. No partner-unit research files were read.
