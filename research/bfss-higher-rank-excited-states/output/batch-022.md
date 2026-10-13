# Twenty-second exploration batch

Date: 2026-10-13. The root [ENTRY.md](../ENTRY.md) was read in full on continuing the active exploration. The objective remains unbounded positive point spectrum at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch constructs no new-rank positive eigenvalue and gives no counterexample. The deductions below await independent review.

## Growing occupation comparison

The [actual local comparison](../work/high-energy-occupation-comparison.md) fills part of the intermediate high-energy region identified in batch 021. On a regular Cartan spectral slice with physical center scale $L$, set $h=L^{-3/2}$ and retain total neutral fast occupation at most $M$. The relative error of the finite-band form is

$$
\eta=h\sqrt{M+1}.
$$

The graph norm permits slow derivatives of order $h^{-1}$. The comparison retains the full torus-neutral Fock fiber, its Clifford factors, the Berry connection and crossings among retained oscillator levels. It does not require separate neutrality in each root plane.

An arbitrary-vector coercive estimate on the exact fixed-axis slice gives an actual complementary Dirichlet gap when $M\ge A_0(1+E/L)$. The exact complementary inverse then gives a Schur correction of relative size $O(\eta^2)$. The off-diagonal proof uses the fixed occupation bandwidth of the exact polynomial slice Hamiltonian; it does not extend an occupied-input bound to all complementary vectors.

Taking $M\asymp1+E/L$ gives $\eta\lesssim L^{-3/2}+\sqrt E/L^2$. The resulting comparison is controlled throughout $E^{1/4}\ll L\lesssim E$. This is a local Dirichlet theorem on compact regular color-gap shapes, including spatial collinearity. It supplies neither a global invariant occupation projection nor gluing across collision strata. At the quartic core scale $L\asymp E^{1/4}$, the error need not be small.

## Trapped model and crossing

The physical fast fiber contains the oriented neutral triangle with three quanta and scalar energy $W=\sum_{a<b}|c_a-c_b|$. The [zero-angular-momentum graph calculation](../work/linear-graph-choreography.md) gives an exact shape Hamiltonian and excludes a stationary shape in its positive definite Gram chart. It then makes a targeted numerical continuation of the Newtonian figure eight to this linear-potential model.

The candidate has zero total angular momentum, period approximately $4.53756349$, and sampled minimum pair distance approximately $0.05814552$. The four nontrivial planar Floquet multipliers lie on the unit circle in two variational integrations. The finer full-period return residual is below $1.22\times10^{-13}$. These are floating-point results, without an interval existence or stability certificate.

The candidate also exposes an exact obstacle to scalar-band quantization. At every collinearity, triangle equality gives $W=2r_{\max}$, which is the energy of a neutral pair band. The gap has quadratic contact in the transverse displacement. Regular color separation therefore does not isolate the triangle energy. The bosonic cubic multiplier vanishes exactly at collinearity, so the crossing alone also does not prove a nonzero transition coefficient. Matrix transport, Clifford selection rules and eventual radiation remain to be evaluated. No BFSS quasimode or eigenvector follows from the pilot.

## Rotating orbit

The [constrained rotating-orbit calculation](../work/rotating-orbit-stability.md) complements the preceding breathing analysis. Equal rotation makes the reducible SU(3) half-spin modes oscillatory, but its centralizer retains exact free relative motion at fixed full spatial angular momentum. The principal SU(3) sphere retains seven physical quadrupole Jordan blocks after the linear momentum constraint and removal of symmetry tangents.

Exact Gauss- and momentum-constrained paths realize the principal zero directions. Their energy increases at fourth order, so the Jordan result does not by itself prove nonlinear instability of the equal sphere. Every nontrivial axial deformation is nevertheless hyperbolic: for radii $(1,1,\rho)$, explicit color-spin-two modes have a negative squared frequency whenever $\rho\ne1$. A full-matrix pilot confirms the constrained spectra and gives a hyperbolic triaxial example.

Residual compact stabilizers make the moment quotient singular. The note distinguishes the linear symplectic slice from a smooth reduced phase space and checks that the stated hyperbolic directions survive the residual momentum condition. The older integer-spin fluctuation literature is cited; no novelty claim for its spectra is intended.

## Supporting homogeneous estimate

The [relative child-current calculation](../work/relative-child-current-tail.md) obtains an actual $R^{-1/2}$ homogeneous tail by truncating the exact scalar-subtracted current before its energy filters. It combines this with polynomial local graph bounds to prove a power-rate approximation by the compact ground-annihilating cutoff. The filtered product current has a relative Hölder orbit, and the actual homogeneous generator comparison transports that regularity to the persistent parent lift. Positive child point spectrum is retained throughout.

The [model-energy insertion calculation](../work/homogeneous-model-energy-insertion.md) uses the exact Hamiltonian defect $KL-LH=S(SL-LQ)+(SL-LQ)Q$ in the dual model charge graph. The angular term is handled by its exact anticommutator and the known scalar-neck section; no derivative of the small complementary mismatch is assumed. A separated geometric functional-calculus series then removes the inverse-charge source without introducing its unbounded ordinary mass. The actual high-model-energy insertion has an exterior graph tail of order $R^{-1}$.

The insertion note completes the remaining charge-pair conversion. A compact ground-annihilating cutoff separates the child remainder from the exterior neck source; auxiliary outer frame subdivisions are grouped before spectral insertion. Polynomial local control of every needed finite derivative order justifies the compact-kernel regularity argument, including assembled terms with more than two derivatives.

The resulting [actual zero-uniform SU(3) theorem](../work/su3-zero-uniform-lap.md) gives

$$
\sup_{|\operatorname{Re}z|\le\delta,\ 0<|\operatorname{Im}z|\le1}
\|\rho^{-1}P(H_3-z)^{-1}P\rho^{-1}\|<\infty,
\qquad P=1-\Pi_0(H_3).
$$

For every $s>1$, the same reduced resolvent with weight $\rho^{-s}$ converges in operator norm to the reduced zero Green operator from every nonreal approach direction. The existing positive boundary values have the same limit as their energy decreases to zero. No angular restriction or removal of the positive child point spectrum is used. The critical-weight norm limit, arbitrary-positive-energy extension and higher-rank interacting analogue are not established here.

## Record and continuation

The new numerical artifacts are the [rotating-orbit probe](../work/rotating-orbit-probe.py) and [result](../work/rotating-orbit-result.json), and the [graph-choreography probe](../work/linear-graph-choreography.py) and [result](../work/linear-graph-choreography-result.json). These computations test explicit classical equations and their constrained variational flows. They do not test the existence of BFSS point spectrum.

The preceding cutoff note also receives a missing plus sign in its product-energy identity. The breathing note clarifies that its five displayed nonsymmetry shear blocks are a surviving family, not an exhaustive count. Neither correction changes the recorded conclusions.

Publication checks passed for eleven changed Markdown files, including local links, equation-tag uniqueness, display delimiters, whitespace and control characters. Both Python probes passed syntax parsing. The recorded results contain twenty-one successful graph continuation steps, two successful graph variational runs and eight rotating-orbit cases with small constraint and quotient defects. These are source and computational consistency checks, not an independent mathematical audit or interval certificate. The delegated work has been incorporated into the completed batch.

Research writes remain inside this unit and temporary locations. Concurrent partner worktree changes are excluded. The high-energy continuation now has a controlled local occupation model and a concrete crossing trajectory; it still needs global propagation to escape channels and an actual conclusion about $\ker A_E\cap\ker T_E$. The original goal remains active.
