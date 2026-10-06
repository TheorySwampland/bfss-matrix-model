# Actual single-trace fourth moment task

For the prescribed full-singlet Gibbs state at fixed m>0 and beta in a compact positive interval, investigate whether

\[
\left\langle\operatorname{Tr}\left(\sum_{I=1}^9X_I^2\right)^2\right\rangle
\le C_{m,I}N
\]

can be proved. Even a power improvement C N^(2−delta), delta>0, over the established O(N²) total-radius estimate would be useful. The exact reason is recorded in msg/pin-twirl-derivation18.md: pin separation can be bounded by kappa[15(tr Q)²+13n Tr(sum X_I²)²/N²]. A power improvement would make its nearly full-corner normalized cost summable along one-color deletion; the O(N) target would make its full recorded divergence O(1) at resolution 1/N.

This task concerns the actual Gibbs state, not arbitrary invariant finite-energy states. Gauge invariance, the existing O(N²) energy bound, and bounded normalized fourth radius alone cannot imply the target. All nine matrices, fermions, singlet projection, original positive mass and temperature must remain. Read ENTRY.md and input/problem.md in full; do not read AGENTS2.md. Writes are restricted to this unit and system temporary directories; Python uses uv. Existing source results are inputs and should not be re-audited wholesale.

A possible route is a genuine Gibbs Ward argument for a polynomial equivariant deformation X_I -> X_I + s X_I³. The quartic force paired with this monotone matrix function has a favorable sign, and the matrix-valued fermion current may admit an operator bound of order N. Its unresolved kinetic stress cannot simply be replaced by classical equipartition or assumed independent of X. Another route could use the completed actual high-gap local heat comparison and near-full-rank recovery to rule out low-rank spectral spikes. Pursue whichever gives a substantive argument or a precise obstruction; avoid a generic norm estimate that merely reproduces N².

Write findings in msg/single-trace-moment-response18.md and arrange independent checking of any proposed decisive bound. Do not edit frozen proofs, status, journal, or commit. A proved conditional implication should clearly label every missing input and should not be presented as the actual moment theorem.
