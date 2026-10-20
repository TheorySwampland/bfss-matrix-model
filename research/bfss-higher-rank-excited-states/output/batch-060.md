# Batch 060

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The assertion remains unresolved:** no new positive parent eigenvalue is established, and the positive point spectrum has not been bounded above at any required rank. The new deductions await independent review.

## Fixed-rank spectral structure

The first-moment construction now holds at every fixed finite rank:

$$
H_n\psi=E\psi,\qquad 0\le E\le M
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|^2
\le C_{n,M}\|\psi\|^2.
$$

The estimate includes all angular and superspin labels, inherited thresholds, and the zero endpoint. Spatial tightness and local compactness give

$$
\sum_{0\le E\le M}\dim\ker(H_n-E)<\infty.
$$

No constant uniform in rank or in an increasing energy ceiling is asserted. In particular, this theorem permits empty, finite, or unbounded positive point spectrum.

The geometric proof is a finite induction over the number of blocks of a partition, performed simultaneously on the finite family of contracted mass lists at the chosen rank. Intersections of distinct same-stage tubes lie in earlier protected plateaus. Every active earlier partition coarsens the new one, which preserves radiality in the whole new normal space. Exact contraction supplies the completed macro input before each new stage; the final chart uses its actual inflated macro value.

For an arbitrary number of internal blocks, their critical tree weights satisfy

$$
L_AQ=4\sum_i v_iQ_{v_iv_i},\qquad v_i=|x_i|^2.
$$

This identity removes every quadratic anisotropic weight term. The remaining normal and mixed terms fit the same finite radius-floor budget, including in the bounded regularization. No separate rank-six tensor is required.

The physical source proof resolves every active child simultaneously, retains complete spectators and deeply nested children, and compares retained rows in the full common terminal graph. An improved free macro derivative controls the physical complement. The finite-row connection cancels the signed ordinary cutoff terms before the weak positive-current estimate. At zero energy, every physical charge annihilates the state, so the source proof uses a singleton family without dividing by the energy.

This point-finiteness theorem also closes the separate complete-child-current induction. The inherited threshold set

$$
\Theta_n=
\bigcup_{\substack{n_1+\cdots+n_k=n\\k\ge2}}
\left(\mathcal E_{n_1}+\cdots+\mathcal E_{n_k}\right),
\qquad
\mathcal E_m=\{0\}\cup\mathcal P_m,
$$

is locally finite. The complete child currents can be chosen with scalar speeds having quadratic zeros at their point and threshold energies. Deduplicating inherited roots preserves quadratic control at every stage. Averaging the complete bounded current uses the abstract virial identity and does not assume generator regularity of threshold child eigenvectors.

Actual energy-filtered embeddings transfer the bounded corrections and their Hamiltonian currents. Their Hölder regularity gives the localized Dini condition. A separate smoothing argument supplies the domain of the nonthreshold parent eigenvectors, allowing genuine pole subtraction. Consequently every fixed rank has norm-continuous physical reduced LAP on compact positive sets away from $\Theta_n$, with weights $s>1/2$. Positive singular-continuous spectrum is absent.

Threshold LAP, growing-energy estimates, and positive-eigenvalue existence remain separate.

Derivation: [global first moment](../work/fixed-rank-global-current-first-moment.md), [cluster plateau current](../work/fixed-rank-cluster-plateau-current.md), [hybrid source](../work/fixed-rank-hybrid-current-source.md), and [complete child current](../work/fixed-rank-complete-child-current.md).

## Uniform physical penalty crossover

At an isolated positive SU(2) child threshold $\tau$, keep the fixed true parent projection $P=\mathbf1_{\{\tau\}}(H_3)$ and $Q=1-P$. The physical reduced second-moment penalty now has the uniform scale

$$
\lambda_j^Q(\delta,\tau+\kappa)
\asymp \delta^{2/3}+\sqrt{\kappa\delta},
\qquad
0<\delta\le\delta_0,\quad 0\le\kappa\le\kappa_0.
$$

The lower constant is common to all levels; the upper constant concerns each fixed finite level. This includes $\kappa\delta^{-1/3}\to\infty$, which was outside the preceding normalized threshold limit.

The lower proof uses the actual complete opening. A sequence violating the new scale would have residual $\eta=o(\kappa)$ and residual-position product $\eta\|\rho u\|=o(\sqrt\kappa)$. The fixed complete-band current and critical reduced estimate force weak escape and qualitative concentration in the $\tau$ opening.

For the fixed extraction $f=\chi(T)W^*F(H)u$, the finite physical column gives the exact adjoint equation and global weighted source bounds

$$
(T-\kappa)f=g-b,\qquad
\|g\|\le C\eta,\qquad
\|r_y^2b\|\le C\sqrt\eta,\qquad
\|r_y^{-1}f\|\le C\sqrt\eta.
$$

The output cutoffs and fixed smoothing kernel justify these slots against arbitrary physical input, including the fixed inner interface. Pairing the equation with $f$ controls its kinetic energy. A spatial cutoff at $b_0\kappa^{-1/2}$ then proves that a definite fraction of its norm lies in the free shell $T\asymp\kappa$.

The free bounded-velocity current $a_\kappa=\operatorname{sym}(y\cdot p/\sqrt{\kappa+T})$ has positive speed on this shell. Hardy–Rellich gives the uniform bound
$\|r_y^{-2}a_\kappa f\|\le C\|T^{1/2}f\|$.
The true source pairing is therefore only $O(\sqrt{\eta\kappa})$, while the residual pairing is controlled by $\eta(\|\rho u\|+\kappa^{-1/2})$. Both contradict the shell current. No shrinking physical energy filter or comparison of the raw interaction with an arbitrarily small residual is required.

Actual annular opening packets give the matching upper bound. Projection by $Q$ preserves their residual bound and asymptotic Gram matrix. If $d=\operatorname{rank}P$, the full levels $\lambda_{d+j}$ have the same uniform scale, but the detuned parent branch need not occupy the first $d$ positions.

The result supplies comparable scales, not the normalized large-detuning leading constant. The actual parent multiplicity remains unknown; higher-rank inherited openings and increasing-energy constants remain open.

Derivation: [uniform crossover](../work/point-penalty-uniform-crossover.md).

## Inherited return and weak current

The actual SU(4) return now admits an exact reduction of its exterior redundant coordinates. A partial spectator contraction $U$ is enlarged by the coisometry
$[U,(1-UU^*)^{1/2}]$.
The full coarse defect remains. Rotating the shared fine copies isolates mismatch columns with a three-half-power weighted gain, while preserving the physical penalty, both genuine $22$ leaves, the persistent child probe and the finite parent border.

On a sufficiently far exterior the mismatch block $1-E^*G_{\rm r}E$ is uniformly invertible for a fixed reference weight $1/2<t<3/2$. Its exact Schur elimination replaces the reference by $K_{\rm r}-EE^*$ and leaves the original physical Hamiltonian unchanged. The new reference retains its LAP. Since $EE^*$ gains three weights, it preserves the five-half-power dressed source and, for $t\le1$, the original radiation-free division theorem.

A separate energy reduction proves an $O(\Lambda^{-1})$ high-coordinate return bound for the direct $211$ rows, both complete $22$ rows, and high outer energy in the entire $31$ row, including its finite child probe. High inner energy in a nested $31$ row at bounded outer energy remains. An exact product inheritance formula identifies the needed lower-rank return bound; a translation argument explains why positive full-radius weights cannot replace that persistent child calculation.

Complete-product radiation-free division now works at every product energy, with the entire nonnegative child operator retained. Uniform free sphere division and a trace-preserving interpolation give the fractional improvement

$$
g\in\mathcal Y_A^{\rm out},\quad
\operatorname{Im}\langle g,R^+(E)g\rangle=0
\quad\Longrightarrow\quad
R^+(E)g\in\mathcal V_{A-2}^{\rm out},
\qquad 1<A\le2.
$$

For an actually matched reflected return, the signs of its physical and product optical forms force both to vanish immediately. Starting at coordinate weight $-9/8$, the fractional division improves the weight to $-5/8$ and then $-1/4$. The physical source then has more than two weights; physical division and one final product division put both responses in the unweighted charge domain. This closes the conditional kernel bootstrap above the product bottom. The global matched principal, its source identities, support-sensitive compactness and Fredholm realization remain required.

The alternative weak-current route also advances. Positive Mellin integration of the established bounded currents gives $q^m/m$, $1<m<5$, with mass remainder at least $c\rho^{m-4}$. This model construction now applies at every fixed rank. At SU(4), a geometrically decreasing spectral charge orbit and parameter-dependent corrected lifts extend the physical degree-two current to arbitrary bounded spectral vectors. Its weak form satisfies

$$
\mathfrak b_{M,F}
\ge c_MF(H_4)\rho^{-2}F(H_4)-K_{M,F},
$$

with compact $K_{M,F}$ and an exterior error of order $R^{-3}$, below the $R^{-2}$ positive mass. A self-adjoint matched generator and the needed relative current regularity are not supplied.

There is a concrete limitation: the natural gradient flow crosses a smooth exact plateau boundary where a normal Hessian coefficient turns on flatly. High-frequency tests make the second-current/first-current ratio unbounded. Thus positive first-current control alone cannot justify the usual weak-conjugate-operator criterion. A spherical exterior Dirichlet product does have a separate critical inverse, but its radial argument does not remove this plateau obstruction or complete the physical core.

Derivation: [coisometric reduction](../work/su4-coisometric-return-reduction.md), [energy reduction](../work/su4-return-energy-reduction.md), [complete-product division](../work/complete-product-radiation-free-division.md), [Mellin current](../work/su4-mellin-weak-current.md), [physical spectral current](../work/su4-mellin-spectral-current.md), and [exterior Dirichlet current](../work/exterior-dirichlet-current.md).

## Completed classical pulse

The output of a completed pulse has a topological restriction absent from a single Floquet-line family. For a closed loop of exact trajectories, child-phase winding $d$ and transverse-direction winding $N$ are preserved by the complete nonlinear flight. A line or sufficiently narrow projective cone at gap index $k_i$ requires

$$
N=-k_i d.
$$

Two distinct indices force both windings to vanish. Thus completed pulses cannot provide a continuous output graph over the full child-phase circle, even if speed and action vary, a finite cover is used, or the exact lines are relaxed to narrow cones. This rules out the corresponding proposed circle-degree iteration.

The actual child and transverse flight integrals give a global real lift of the phase on the completed locus. Three or more selected sections must obey an explicit lattice compatibility condition. In the common small-action analytic graph regime, each fixed speed/action fibre is finite, with at least $|m-n|$ states for each oriented sign convention.

A separate necessary action inequality applies to actual finite pulse chains, allowing arbitrary positive output/input speed ratios and retaining corridor-dependent constants. It can force action amplification when the gap-area comparison and moderate-loss conditions hold. It does not construct a chain.

Folded or disconnected surjective phase projections, local box covering, and isolated matches are not excluded. Infinite logarithmic escape remains open, but it needs information beyond the previous winding and scalar action coverage.

Derivation: [completed pulse phase obstruction](../work/anisotropic-completed-pulse-phase-obstruction.md).

## Charged quantum tube

The charged eccentric reflection family now has a full quantum tube theorem on its actual rotation saturation. Exact angular-momentum cancellation holds at every occupied phase. For fixed positive polarization and nonzero shear eccentricity, the compact isotropic base is

$$
M_{\varepsilon,e_s}
=\left(\mathrm{SO}(3)\times\mathbb T_s^2\times\mathbb T_a^2\right)/\mathbb Z_2,
\qquad \dim M_{\varepsilon,e_s}=7.
$$

The shear circle is treated as a separate six-dimensional stratum. Angular precession is included through the actual central-potential tori; no extra unbounded phase is introduced.

The nonzero shear charge determines the reflection axis intrinsically. Its odd perpendicular bundle supplies twelve hyperbolic pairs. A metric connection on the unstable bundle gives covariant position and momentum oscillators; the connection and curvature terms commute with their radial logarithm. This avoids assuming a flat global frame.

For all 45 configuration coordinates, the full Clifford fiber and the inherited minimal domain, a tube of radius $\epsilon_0h^{1/4}$ obeys the $h/\log(1/h)$ residual/collar alternative. The collar lies outside the whole saturated family. Positive inner mass at target residual $o(h^{4/3})$ forces collar squared norm at least $c/\log(1/h)$. A positive-Husimi recurrence also excludes concentration at radius $h^{1/2-o(1)}$.

An explicit mixed cubic coupling is nonzero, so the estimate retains the generic full cubic derivative bound. Constants concern each fixed regular parameter choice; they are not passed uniformly through the collapsing circle or zero-polarization limits. This does not settle the global minimal normal spectrum.

Derivation: [charged quantum tube](../work/spectator-charged-quantum-tube.md).

## Full polarization neighborhood

A new periodic metric controls the previously unclassified diagonal perpendicular block at the Cartan circle. In a rotating canonical frame, its four-dimensional equation depends on only the spin-one radial phase. A rational trigonometric metric and 100-bit interval computation give continuous bounds $P>19.3501I$ and shifted Lyapunov derivative $H>0.549543I$ throughout the accepted parameter rectangle. Fourier interpolation and an explicit elliptic tail bound cover the whole phase circle.

Combining this metric with the three accepted off-diagonal forms gives one indefinite form on the entire ten-dimensional perpendicular block. Its inertia is $(3+,7-)$ and its norm is below $10000$. For arbitrary nearby trace-orthonormal shear frames, including those breaking every reflection, the exact perturbation estimate retains

$$
\dot{\mathcal Q}
+(A-I/200)^{\mathsf T}\mathcal Q
+\mathcal Q(A-I/200)\ge I/12.
$$

An explicit sufficient neighborhood is shear-frame distance $d\le10^{-7}$ and radial asymmetry $e_s\le10^{-7}$, with the exact physical charge relation $\lambda_a=\rho\chi\lambda_s$. All occupied phases remain free.

The shifted dichotomy and symplectic duality yield a genuine $3+4+3$ splitting in each of six copies. The fast stable and unstable rates are at least $1201/240000$ in normalized shear time, while the four middle directions have growth bounded by $1199/240000$. Thus eighteen physical hyperbolic pairs persist in an open full-polarization neighborhood. The middle block is not asserted elliptic.

This removes the previous classical reflection restriction. The spin-three block remains an independent linear summand, and nonlinear coupling still requires separate quantum treatment. The preceding charged quantum theorem applies to its stated reflection family; it is not automatically a theorem on this larger neighborhood.

Derivation and new computation: [full polarization neighborhood](../work/spectator-full-polarization-neighborhood.md), [metric](../work/spectator-cartan-diagonal-metric.json), [validator](../work/spectator-cartan-diagonal-metric-validate.py), and [successful interval output](../work/spectator-cartan-diagonal-metric-validation.txt). The discovery script and diagnostic output are preserved separately. The five supporting artifacts are unchanged copies of the executed temporary files; neither the new validator nor an accepted earlier certificate was rerun after archiving.

## Late triangle cancellation

The full first transverse jet of the original selected late triangle row is zero. The physical disconnected symmetry changes both asymmetry variables $(C_0,p_C)$ to their negatives. The original source and selected target have the same intrinsic odd character, so their complete scalar contraction is even. This includes both triangle orientations, graded fermionic reversal, root-frame motion, internal transport, canonical reconstruction, and the actual hitting section.

The actual geometric derivatives are nonzero; a frozen-frame calculation would omit them. Symmetric variations also remain inside the exact central zero family. Thus neither original width-$h^{1/3}$ momentum variable produces the proposed $h^{17/6}$ observation. The first allowed pure asymmetry term would have size $h^{19/6}$, with no nonzero coefficient asserted. Retaining the other packet variations and reconstruction remainder gives only the upper bound $O(h^3)$ for the selected original-source component.

A new exact calculation treats a complete target column with one fast fermion and the original transported $RC/RE$ Cartan factors. It includes all diagonal Cartan generators, Cartan-root Yukawa contractions, mixed Gauss terms, and the retained-diagonal normal-form correction. The two short-fermion placements have identical matrices:

$$
M_{12}=M_{23}=-\frac34 I_8+\frac i4K,
\qquad K=\gamma_{f_1}\gamma_{f_2}|_{S_-}.
$$

The equality holds entrywise before contracting the source spinor. It cancels the actual antisymmetric short-root source. The remaining exact internal-transport components are excluded by their fast degree or orthogonal Cartan factor, while the geometric terms are excluded by the target's trace and fermion inventory. Hence this complete selected column vanishes for every admitted fixed speed.

The exact prototype computation used 7,968 first-order and 43,828 second-order monomials and completed successfully. Its record distinguishes that run from the portable archival copy, whose helper path, explicit result assertions and compact printing were not rerun after freezing. No earlier coefficient certificate was rerun.

These cancellations close two candidate leakage mechanisms. They do not show that the entire decorated $P004$ block is dark, nor supply capture of the connected-root packet or positivity on the complete matching kernel.

Derivation: [late transverse jet](../work/binary-late-transverse-jet.md), [complete odd column](../work/late-triangle-odd-column.md), [exact source](../work/late-triangle-odd-column.py), and [run record](../work/late-triangle-odd-column.txt).

## Continuation

The all-rank induction now settles bounded-energy point finiteness and nonthreshold reduced LAP. Further progress on the original assertion requires information at increasing energy or an exact nonzero parent state. Local compactness and the penalty opening law supply neither.

The most concrete remaining analytic tasks are the global active SU(4) threshold return, its nested high-inner-energy component, and a current whose second commutator remains controlled across the exact plateaus. The complete-product optical bootstrap is available once the actual matched return and source estimates are established.

The penalty route can next seek physical constants and certified enclosures, inherited higher-rank opening laws, or a uniformly tight linear-penalty trial sequence at one fixed energy. Uniform crossover comparability is now available, while its large-detuning leading coefficient remains open.

The classical pulse route must use local phase-flight compatibility or folded output sets: a full-phase completed-pulse graph is excluded. The normal-operator route can extend quantum transport to the larger full-polarization neighborhood or study exterior-collar escape. The binary route should address the remaining complete tensor or later capture of the connected-root wave; the selected first-jet mechanism has been eliminated.

## Record

All 25 changed artifacts passed scoped source checks: 18 Markdown documents, three Python sources, one JSON certificate and three saved outputs. The checks cover local links and anchors, equation tags and environments, display delimiters, whitespace, text integrity, Python syntax and JSON parsing. The scoped Git whitespace check also passed. Final summary edits are checked separately with every other artifact hash held fixed.

The new interval metric validation and exact fermionic-column prototype calculation completed successfully, with their run records archived. The archival distinctions are recorded in the corresponding notes. No unchanged certificate or accepted computation was rerun, and these source checks are not an independent mathematical review.

All delegated branches have finished this batch. Only this research unit and temporary paths were used for writes. The forum was not used and there was no partner unit. The exploration goal remains active because the original assertion is unresolved.
