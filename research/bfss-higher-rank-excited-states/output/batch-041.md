# Batch 041: child threshold mesh and two-child channel

Date: 2026-10-14. The [ENTRY](../ENTRY.md) was read in full on continuation. This is a **progress** batch. The original assertion remains unresolved: no unbounded exact positive point spectrum has been established at a new rank. The exploration goal remains active. The new deductions await independent mathematical review.

## Result

This batch proves a quantitative mesh of genuine positive SU(2) child energies, supplies the actual SU(4) two-child local reduction and its full distorted tensor spectrum, and resolves the remaining algebraic critical-zero set near the positive-kinetic plane of the quartic normal operator. It also gives an exact pole-subtracted physical resolvent at positive thresholds and identifies two distinct obstructions to obtaining resonances from the present squeezed-core residual. The stationary contact work separates its exact finite-Clifford symbol from the additional PDE and endpoint matching needed for a sharp-energy passage.

## Positive child mesh

The [operator quasimode](../work/su2-fixed-tail-operator-quasimode.md) strengthens the earlier fixed-tail upper trial to

\[
\Psi_a\in D(H_2)\cap\mathcal H_{(a,4,0,0)},\qquad
\|\Psi_a\|=1,\qquad
\|(H_2-3a^{2/3})\Psi_a\|\le Ca^{-1/3}
\]

along an admitted arithmetic parity $a=a_0+2n$. A neutral level-two fast oscillator combined with the slow $35_v$ supplies stabilizer type $(4,0,0,0)$. Interlacing and the exact color-normalizer rule admit the sequence. These physical sectors have compact resolvent, so the spectral theorem gives actual positive eigenvalues $e_a$ with $|e_a-3a^{2/3}|\le Ca^{-1/3}$.

The proof is an operator calculation. Its finite-level angular estimate retains the adjoints in the complete Gauss square and bounds the connection, metric and mixed angular/color terms as vectors. The radial packet is centered at $r_a\asymp a^{2/3}$ with width $a^{1/6}$. Its radial kinetic energy, scalar potential variation, Casimir/connection correction and full transverse Yukawa norm are all $O(a^{-1/3})$. Fixed-level Gaussian tails make the physical collision-avoiding cutoff errors exponentially small. The reconstructed vector is smooth, compactly supported and in the actual operator domain.

Choosing a nearby member of the parity progression for any large real energy proves

\[
\boxed{\operatorname{dist}(E,\mathcal P_2)\le CE^{-1/2},\qquad
\mathcal P_2=\sigma_{\rm p}(H_2)\cap(0,\infty).}
\]

No ordering of the selected levels, sharp sector-bottom lower remainder, or ground-state spacing theorem is used. The result concerns genuine child point energies. It does not produce a parent eigenvalue, and imposing a parent angular restriction requires a separate channel-admissibility argument.

## Two-child reduction

The [actual SU(4) local reduction](../work/su4-two-child-binary-reduction.md) treats the full relative cone $|B_1|+|B_2|<\epsilon R$, retaining both unbounded noncommuting SU(2) children. An intrinsic rank-two cluster projector defines the physical chart. The external commutator on $\operatorname{Hom}(\mathbb C^2,\mathbb C^2)$ is the difference of the two child curvatures; the complete Gauss metric retains their mixed terms. A product-minor estimate controls coefficients that vanish when both children commute by the two child commutator norms.

A fixed, exactly normalized real fast vacuum projection preserves the physical form domain. Its defect is controlled by the sum of the child curvatures divided by $R^{3/2}$. The orthogonal complement has a directly coercive complex inverse with $L^2$ norm $O(R^{-1})$. Real transported comparison and holomorphic interpolation give the actual Schur form

\[
H_{2,1}(i\theta)+H_{2,2}(i\theta)+e^{-2i\theta}K_c-z
+O_{\mathcal V\to\mathcal V^*}(R^{-\beta_\theta}),
\qquad \beta_\theta>0.
\]

The fast vacuum contracts to two physical child spaces. Equal-block exchange acts by the graded child swap and center reversal. No child angular cutoff is imposed.

The root [two-child spectrum derivation](../work/two-child-distorted-spectrum.md) identifies the complete product generator using the holomorphic-semigroup tensor theorem and the actual canceled product form. It proves

\[
\boxed{\sigma(A_{22})=\sigma_{\rm ess,F}(A_{22})
=\Sigma_{22,\theta}
=\sigma(H_2(i\theta))+\sigma(H_2(i\theta))
+e^{-2i\theta}[0,\infty).}
\]

The sum is already closed by the child spectral wedge. Large center-Fourier fibers are coercive; compact fiber intervals use the actual nonnormal resolvent and its explicit form-dual extension. This yields a locally uniform full-form inverse off $\Sigma_{22,\theta}$, without an inverse-distance estimate for a nonnormal operator. Symmetrized packets at opposite center positions retain singular sequences in each exchange sector.

The exact positive-real intersection is

\[
\Sigma_{22,\theta}\cap(0,\infty)
=\bigl[(\{0\}\cup\mathcal P_2)+(\{0\}\cup\mathcal P_2)\bigr]\cap(0,\infty).
\]

Here zero is a spectral threshold, without a zero-mode assumption. Possible child point accumulation at zero can produce positive pair-threshold accumulation at an existing child point energy. Local finiteness is only asserted away from $\mathcal P_2$. The actual local reduction and full tensor theorem do not complete the global SU(4) deformation, its $3+1$ channel, or the cluster overlaps.

## Physical positive threshold

In a fixed finite ordinary sector with third row greater than four and either sign, the [weighted resolvent calculation](../work/positive-threshold-weighted-resolvent.md) proves

\[
(H_3-z)^{-1}=-\frac{P_\tau}{z-\tau}
+Q_\tau(H_3-z)^{-1}Q_\tau,
\qquad Q_\tau=I-P_\tau,
\]

where $P_\tau$ is the complete physical orthogonal eigenprojection. For $1<s<5/4$, the regular part is bounded and norm-continuous from $\mathcal H_s$ to $\mathcal H_{-s}$ on each closed physical half-neighborhood of the positive threshold. Incoming and outgoing limits may differ when lower channels are open.

A compact source lift gives exact Poisson continuity. Exact energy identities on the matching kernel produce the Schur factor $-(z-\tau)[G+(z-\tau)U^*\mathcal E(z)U]$, with $G=U^*U>0$. They also produce the first-order Poisson terms that cancel the apparent mixed pole. This proves a continuous regular remainder without differentiating an opening radiation row. The established radiation-free reconstruction makes every outgoing weighted nullvector a genuine eigenvector in this sector, so there is no additional threshold-resonance singularity in the stated class.

The [actual indicial limit](../work/positive-threshold-indicial-form.md) scales the retained threshold channels on $r\sim R$. Their actual $r^{-5/2}$ interaction becomes $O(R^{-1/2})$ after the $R^2$ rescaling. Thus no additional inverse-square matrix survives, and all threshold indices are exactly $\nu=\ell+7/2$.

This does not prove a square-root meromorphic continuation. An exact first variation for allowed smaller scalar tails gives fractional powers or logarithms in the finite conormal response, with explicitly factored Mellin coefficients. It rules out an automatic uniform jointly meromorphic theorem from the decay bound and dilation analyticity alone. No such fractional coefficient is asserted for BFSS. The unresolved object is the compact-source response of the actual nonlocal Schur interaction, retaining every lower channel.

## Core resonance obstruction

The [actual compact core calculation](../work/core-deformed-resonance-obstruction.md) uses the unfiltered physical quasimode. Its residual is $O(h^{4/3})$, its coupling is a genuine compactly supported $L^2$ vector, and the positive background measure has mass $O(h^{8/3})$. Its weighted charge source is bounded because its scaled support is fixed. A compactly adjusted balanced deformation is the identity around both core and coupling vectors, giving an exact deformed rank-one operator block.

On an admissible contour, the argument principle gives the parent-minus-background pole count as the winding of the scalar Schur function. A sufficient estimate for a circle of radius $r$ around the Rayleigh energy is

\[
\|v_h\|^2\sup_{z\in\Gamma}\|(B_h(i\theta)-z)^{-1}\|<r.
\]

The required background norm is unevaluated. The core residual by itself gives a lower bound for a full resolvent when it exists, hence a pseudospectral statement; it does not supply this background upper bound.

The child mesh adds a geometric obstruction for the full SU(3) deformation. With original energy $E=h^{-4/3}$, the normalized mesh near a fixed positive scaled center is $O(E^{-3/2})=O(h^2)$. A circle of radius $Ah^{4/3}$ therefore contains an actual scaled child threshold for all sufficiently small $h$. Its unbounded essential-spectrum ray must cross the circle. Such a contour is not a Fredholm contour, independently of any background norm estimate. This conclusion concerns these circles on the full deformation; it does not exclude sufficiently thin or different contours, a threshold-aware argument, or a separately restricted angular sector.

The [continuation countermodel](../work/core-continuation-mass-obstruction.md) isolates a second logical gap. A positive multiplication operator with a narrow truncated Gaussian spectral density has coupling mass $O(\epsilon^2)$ and a conservative center of width $O(\epsilon)$, but its continued scalar Schur function has no zero in a fixed disk. The continued scalar resolvent is holomorphic there, and its reciprocal cannot vanish. The explicit bottom-of-circle formula also violates the desired Rouché bound on every such circle. This is not a BFSS model; it proves that the positive mass estimate and conservative crossing alone are insufficient.

## Quartic critical cone

The [complete classification](../work/perpendicular-critical-stratum.md) reduces the perpendicular potential to a quadratic expression in its positive semidefinite color Gram operator. Stationarity requires its occupied subspace to satisfy a finite self-consistency equation. Both distinct and repeated color-moment eigenvalues are treated, including every rank-degenerate possibility. For the accepted $\kappa>4/7$, the color moment must vanish, and the Gram operator is a multiple of the rank-three projector onto the offdiagonal symmetric color matrices.

Thus every nonzero critical zero is generated by three equal orthogonal offdiagonal profiles, under scale, color rotation and spatial rotation. It forms one 16-dimensional cone with compact 15-dimensional link. Nonzero critical zeros exist; the previous regular-zero multiplier did not cover them.

The [full Hessian](../work/perpendicular-gram-reduction.md) has signature $(16+,6-,23\,0)$. Three identical mixed perpendicular blocks have negative determinant $-64\tau/21$, so each has one negative eigenvalue despite its positive diagonal entries. These three negative potential directions have positive kinetic coefficient and are genuine inverted oscillators. The signed stationary correction to the spin-three quartic is also indefinite and does not define a quantum reduction.

The [tube theorem](../work/perpendicular-flat-tube.md) retains the full 45-variable operator and Clifford matrix. The negative normal projection is a smooth rank-three bundle on the cone. Its geometric vector field, combined with an on-shell anticommutator, controls every derivative; normal uncertainty supplies a positive zeroth-order term. For support in a tube of sufficiently small absolute width $d$, arbitrary radial extent and arbitrary momenta,

\[
\boxed{\| (\mathcal K_4-\lambda)u\|
\ge c\frac{R}{1+d\sqrt R}\|u\|,\qquad |b|\ge R.}
\]

The order-$R$ full Clifford coefficient contributes only $O(d/R)$ to this multiplier identity. No eigenspinor selection is needed. The supported estimate extends by graph closure. Broader profiles and the exact localization commutators remain outside it.

The [split family](../work/perpendicular-split-family.md) explains the cone by an exact constrained BFSS ansatz. Two coordinates become independent quartic oscillators after $u=x+y$, $v=x-y$; their relative phase generates the flat direction. All Gauss and angular momenta vanish identically. The complete fermion transport is an explicit gamma-function multiplier of the adjoint breathing generator. Only its frequency blocks $\pm2,\pm3$ survive. Its preserved 128-dimensional numerical spectrum is a diagnostic, not an interval-certified spectral claim or a selected physical fermionic state.

## Stationary contact symbol

The [actual flowbox](../work/stationary-contact-flowbox.md) retains the scalar shape force and the aspect-dependent metric. On its positive normal section, energy determines the normal momentum. The source uses the exact aspect-dependent dark embedding, including its fixed ordinary type, Clifford factors and Weyl rule. Freezing that embedding on a fixed-width aspect profile would introduce a larger bright mismatch and would not isolate the proposed next coefficient.

The [physical Poisson construction](../work/stationary-contact-poisson-map.md) gives a finite-order local map for the complete retained contact cluster. Positive matrix roots use sums of the two normal velocities, so occupation crossings cause no small denominator. The tangential PDE retains the shape metric, force, angular action and full matrix coefficients. A positive Green-flux square root fixes its normalization. The physical reconstruction has actual interior defect $O(h^3)$ and restores both value and conormal traces in the original endpoint convention. The endpoint graph mismatch on the stipulated weighted family is $O(h^{11/8})=o(h^{4/3})$.

This is an actual finite-order Poisson jet. The retained first-order equation has an explicit local $h^{-1}$ source estimate. A sufficiently enlarged high fast complement can be eliminated on a local Dirichlet tube, but its exact Schur interaction is nonlocal in the normal coordinate. The finite-order pseudodifferential comparison does not establish an exact one-way inverse and conormal remainder for that interaction. Correcting the physical defect to an exact stationary solution or identifying its pair with an outgoing exterior Poisson map remains open.

The [Clifford and angular symbol](../work/stationary-contact-clifford-angular-symbol.md) calculates the next candidate local contact coefficient without discarding its Cartan factors. At equal short lengths $a$, write $\lambda=4/a^3$ and $\alpha=3/(2a)$. The quadratic internal Yukawa vector $Q$ and the covariant angular vector $A_C$ overlap. Their exact combination on the selected stabilizer type is

\[
\mathcal R_C=A_C+Q/\alpha,\qquad
\boxed{\mathcal R_C^*\mathcal R_C=4\lambda I_\sigma,\quad\dim\sigma=714.}
\]

The angular term partially cancels the quadratic vector and contributes an orthogonal component. A parity or informal fermion-count argument would miss their overlap. An exact Herglotz sphere identity fixes the angular coefficient through both sides of the focus. With $\nu>0$, $\kappa=\alpha\nu^2$ and $\chi=3/2$, the calculated coefficient at order $h^{4/3}$ has Gram

\[
\frac{4\lambda\chi c_0^2}{\nu^2\kappa^{2/3}}I_\sigma,
\qquad c_0=3^{-1/6}\Gamma(1/3).
\]

This is the exact Gram of the calculated symbol. Matching it to the complete actual stationary passage still requires a remainder smaller than $h^{4/3}$ on the adapted transverse family, including all competing matrix and shape terms. A local symbol, a finite-order Poisson defect and a globally outgoing stationary solution are different assertions. No sharp-energy radiation injectivity or new BFSS point-spectrum conclusion is claimed.

## Check and provenance

Work was confined to this research unit, temporary locations and the necessary tool/skill resources. Parallel agents developed the two-child geometry, threshold resolvent, core obstruction, quartic classification, child mesh and stationary contact calculation. The root developed the full two-child spectrum and integrated the resulting scopes. No partner-unit content, other-task instruction or forum message was used.

The new quartic Gram and full Hessian assertions were executed in [the exact script](../work/perpendicular-gram-certificate.py), with [saved output](../work/perpendicular-gram-certificate.txt). The [split-family script](../work/perpendicular-split-orbit.py) preserves exact force assertions and a full 128-dimensional floating-point fermion diagnostic in [its output](../work/perpendicular-split-orbit.json). A new finite tensor-factor computation establishes admission of the child mesh to the unsigned ordinary parent $(6,6,6,0)$; its prescribed conjugation sign remains separate. Unchanged certificates and trajectories were not rerun.

All seventeen changed Markdown artifacts passed publication checks for local links and anchors, equation tags and delimiters, matrix environments, row endings, control characters, final newlines and whitespace. The two new Python sources passed AST parsing and the preserved JSON output parsed successfully. These checks establish source integrity, not independent mathematical verification.

## Next direction

The original target remains exact positive point spectrum at unbounded energy. The most direct open inputs are an evaluated core outgoing response or exact radiation/conormal constraint, a complete stationary passage estimate for the calculated transverse symbol, and control of the full quartic normal operator beyond its supported cone estimates. The child mesh must be retained in every proposed high-energy deformation contour. The two-child local theorem is available for a future global SU(4) assembly, with the $3+1$ channel and overlaps still required. [STATUS](../STATUS.md) records the continuing priority and the completed routes that should not be repeated without new evidence.
