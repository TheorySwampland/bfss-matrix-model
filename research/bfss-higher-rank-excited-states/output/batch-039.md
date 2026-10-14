# Batch 039: global deformation and conservative center

Date: 2026-10-14. The [ENTRY](../ENTRY.md) was reread in full on continuation. The original assertion remains unresolved: this unit has not established unbounded exact positive point spectrum at any new rank, or excluded it at every relevant energy. The exploration goal remains active. The new derivations below await independent mathematical review.

## Result

This batch closes the unbounded-child form obstruction at SU(3), proves the Fredholm essential-spectrum formula for the actual SU(2) balanced deformation, and locates an actual scalar conservative core center without an unknown real complementary gap. It also excludes arbitrary varying profiles inside one unbounded quartic channel and extends the contact radiation observation to every fixed finite radial Hermite family. None of these results evaluates the exact stationary radiation width required by the original problem.

## Global deformation

The [ungauged SU(2) form](../work/su2-ungauged-balanced-form.md) restores the principal color-axis angular momentum as a full unbounded base derivative. The exact angular squares compare to the two base momenta with relative error $O(K/r)$, without an independent fast derivative error. The averaged sixteen-charge identity makes the ungauged child form nonnegative. Grouping the fast kinetic, quadratic potential and leading fermion term before closure yields the same balanced common-form estimate uniformly after tensoring with any spectator Hilbert space. It can then be restricted to the diagonal physical gauge subspace. No child-singlet assumption or external occupation cutoff enters.

In the [nested binary form](../work/nested-binary-balanced-form.md), the complete frozen longitudinal Gauss substitution gives an external kinetic metric $G(B)$ and a nonnegative averaged fast charge square $H_{\rm ext}(C+B)$. For a commuting external root with separation $\lambda$, its actual matrices satisfy $G_\lambda A_\lambda=|\lambda|^2I$. This retains the exact oscillator cancellation and removes the artificial $|B|^2/R$ loss of a scalar-center comparison. For noncommuting children, the fast fermion discrepancy is $O(\kappa(B)/R)$, where $\kappa$ is the child commutator norm. The exact weighted child identity

\[
\int R^{-1}(T_B+V_B)
\le R_0^{-1}q_2+C\epsilon\|u\|^2
\]

controls this discrepancy and the finite-fast-coordinate kinetic errors on the entire cone $|B|<\epsilon R$. The actual form is uniformly equivalent, up to a bounded shift, to $q_2+t_C+q_{\rm ext}$. The recursive child deformation differs from ordinary dilation by a bounded vector, so its effect on the external fast form has cost $O(|s|)(R_0^{-1}q_{\rm ext}+1)$. This gives the full local common holomorphic form without exhausting compact-child estimates.

The root derivation in [global SU(3) assembly](../work/su3-cluster-compatible-deformation.md) combines the binary region, a fixed-width regular commuting tube, and a quartically coercive complement. The unaligned binary and regular maps have different ambient first jets: their difference on a true normal vector is a gauge-orbit tangent of relative size $|B|/R$. An explicit finite-dimensional analytic gauge equation removes this vertical shear. The aligned maps differ by $O(|s||Y|^2/R)$, with first derivative $O(|s||Y|/R)$, on their regular overlap. The resulting blending cost is controlled by the complete fast form with weight $R^{-1}$. Fixed invariant IMS localization gives

\[
|q_{3,s}-q_{3,0}|\le C|s|(q_{3,0}+C)
\]

on the original global physical form domain. The real family is the exact unitary pullback by one global diffeomorphism. Its bounded correction to dilation supplies Gaussian-polynomial analytic vectors and the initial resolvent identity. Deformed SU(3) essential spectrum and real-axis clearance still require a separate threshold and Fredholm argument.

## Distorted child spectrum

For the actual global SU(2) realization, [distorted essential spectrum](../work/su2-distorted-essential-spectrum.md) proves

\[
\sigma_{\rm ess,F}(H_2(i\theta))=e^{-2i\theta}[0,\infty),
\]

with index zero off the ray. The proof uses an exactly normalized compact-fast vacuum embedding on a full temporary exterior. Its projection and complement preserve the actual physical form domain. Direct complex coefficient estimates give a coercive complementary inverse; no real fast gap is analytically continued as an inequality.

The vacuum Schur remainder is bounded by the product of norms

\[
\eta(f)^2=\|r^{-3/2}\nabla f\|^2+\|r^{-1}f\|^2.
\]

Its exterior $H^1\to H^{-1}$ norm is small, and the full Dirichlet Laplacian has an inverse off the rotated ray uniformly in exterior radius. This yields an exterior inverse with every angular mode retained. Compact interface regularizers prove global Fredholmness. Exact physical cutoff-vacuum singular sequences establish the converse inclusion, including zero. The argument uses smallness of a decaying principal coefficient, without falsely declaring that coefficient compact in the form norm.

The [real-pole corollary](../work/su2-real-distorted-pole.md) also proves totality of both forward complex Gaussian-polynomial test families. The direct map is uniformly close to the identity, so the real part of $(\Phi(x)-\Phi(y))^2$ controls $|x-y|^2$. Vanishing polynomial moments extend analytically in Gaussian width and give zero against a complex Gaussian approximate identity, whose strong limit is the identity. This supplies totality without an analytic spatial inverse. The self-adjoint resolvent's $O(|\operatorname{Im}z|^{-1})$ bound eliminates higher real-pole orders, and its vertical spectral limit gives the actual eigenprojection residue pairing. Positive physical eigenvalues are therefore exactly positive real distorted poles, with equal finite multiplicity and no Jordan part. In particular the complete SU(2) positive point spectrum has finite total multiplicity on every compact subinterval of $(0,\infty)$. The zero threshold and absence of positive eigenvalues remain open.

## Conservative core center

The [one-core recomputation](../work/core-scalar-conservative-crossing.md) retains the exact physical form background obtained by removing only the normalized filtered core vector $Ja$. All other retained interior levels move into that background. With $\lambda=\langle a,Da\rangle$, $d=\|(D-\lambda)a\|$ and $\tau=\|Ga\|$, negative-energy Schur elimination gives its actual total coupling mass

\[
m=\tau^2+r^*C_-^{-1}r,
\qquad
\tfrac15(d^2+\tau^2)\le m\le4(d^2+\tau^2).
\]

The known positive operator $C_-$ is between $I$ and $5I/2$; it is not an assumed real-energy gap. For the actual squeezed family, $m=O(h^{8/3})$. The superalgebraic original conormal alone would miss this algebraic mixing contribution.

The [constrained LAP transfer](../work/core-background-lap-transfer.md) identifies the background matching matrix as a principal compression in the same actual reference chart. At a real kernel its Schur block is $-(e-p)\mathcal G+O((e-p)^2)$ with positive physical Gram. This isolates finitely many background poles on a compact positive interval and gives a continuous pole-subtracted scalar self-energy, with positive atomic residues. A semicircle-weighted positive-measure estimate then produces a scalar conservative root within $6\sqrt m=O(h^{4/3})$ of $\lambda$, or an invisible background atom whose field already solves the full physical equation. At least one actual retained Dirichlet pole lies within $d$ of $\lambda$. Thus the location error is bounded in original energy units.

The width at the root is not evaluated. Taking the real part does not commute with complex outgoing elimination, so this result is not a full-window Hermitian matching zero. The earlier core-lead counterexample remains consistent with a scalar conservative crossing and strictly positive radiation.

## Quartic channel

The [narrow cone gap](../work/narrow-cone-residual-gap.md) applies to the full 45-mode operator, including its entire Clifford term. Let $d$ bound both distance from the tetrahedral spin-three cone and all remaining normal modes, and let $R$ bound the cone radius from below. For bounded real $\lambda$,

\[
\|(\mathcal K_4-\lambda)u\|
\ge\frac{c}{\sqrt d+R^{-1}}\|u\|
\]

for every compact smooth profile supported in that tube, once $d$ is sufficiently small and $R$ sufficiently large. The radial support, derivatives, momenta and finite-fiber entanglement are unrestricted. Adding an on-shell anticommutator to a bounded first-order geometric multiplier makes all signed kinetic directions positive. The three cone-normal directions then give a uniform uncertainty bound. This is a full-operator argument and does not transfer a frozen continuum approximation with uncontrolled remainder.

The [hyperbolic log bound](../work/hyperbolic-profile-log-bound.md) separately shows that a frozen transverse residual $\delta$ forces a positive oscillator moment at least $\exp(c/\delta)/(16\pi)-1/2$, including entangled profiles. Its transfer to a varying full-operator tube needs a quantified remainder. The [multiplier obstruction](../work/quartic-escape-multiplier.md) proves that a positive one-polarization perpendicular ray prevents an equivariant first-order multiplier from having both globally nonnegative kinetic tensor and strictly positive scalar escape term. The full minimal operator's real approximate spectrum remains open outside the controlled channel. Applying the channel estimate to a general state also requires control of cutoff commutators.

## Radiation and stationary compatibility

The [radial family theorem](../work/radial-family-coercivity.md) replaces only the original radial Gaussian by a vector in $\operatorname{span}\{\phi_0,\ldots,\phi_N\}$, with fixed $N$. Exact finite Gram normalization preserves that source range. The original endpoint maps, physical symmetry, odd tangential profile and all comparison terms are retained. Its AC observation matrix is

\[
Z_h^*\mathcal U_hS_h
=K\mu_\Theta C_vh^{25/6}(D_N\otimes I)
+O_{\rm op,N}(h^{67/16}),
\qquad
D_N^*D_N\ge\frac{I}{4(2N+1)}.
\]

The derivative maps into the larger Hermite space, preserving its final output level. Thus arbitrary superpositions inside the entire $(N+1)d_\Lambda$ source space have AC norm at least $c_Nh^{25/6}$. The constants need not remain uniform as $N$ grows, and exterior source components can still cancel this amplitude.

The [polarization calculation](../work/contact-polarization-observation-kernel.md) gives exact leading Gram $|t_v|^2P_{(6,0,0)}/714$ for the stabilizer polarization orbit. Varying speed with a fixed highest row only changes a scalar and has rank one. A separate admissible source in type $(3,3,3,0)$ with negative sign is missed by the specified enlarged vector-pair detector family. This is a leading finite-fiber kernel, not a kernel of the full physical evolution.

The [stationary Cauchy note](../work/stationary-contact-cauchy-freedom.md) proves full-Clifford analytic local solvability with free compatible Cauchy data, and exact smooth incoming-data realization by an auxiliary complex Robin problem. Its boundary scattering map is unitary. Local stationarity and scalar flux therefore cannot prohibit a corrected incoming polarization. The finite-ray dark graph is not transferred to a stationary PDE inverse. An actual eigenfield on the radiation kernel still requires both the compressed conormal row and its orthogonal outgoing row to vanish.

## Check and provenance

Work was confined to this research unit and temporary locations. Parallel agents developed separate derivations; the root integrated the actual nested form with the global geometric construction and retained each result's domain and scope. No partner-unit file or other-task instruction was used. No forum communication was sent in this batch. No unchanged coefficient certificate, representation computation or classical trajectory was rerun.

All sixteen changed Markdown artifacts passed publication checks for local links and anchors, equation tags and delimiters, matrix environments, row endings, control characters, final newlines and whitespace; the unit-scoped diff whitespace check also passed. These are source-integrity checks, not independent mathematical verification. The one preexisting-file formula edit removes a stray comma from the power $P_{h,D}^k$ in [core interface flight](../work/core-interface-flight.md).

## Next direction

The global SU(3) deformation now makes a cluster-sensitive Fredholm analysis concrete. It must retain the full child spectrum, nested threshold geometry and joint child/external propagation. On the core route, the new actual scalar conservative center directs the question to its exact radiation width. On the normal-operator route, the uncontrolled channel complement and localization errors remain the principal gaps. The finite prepared-source AC theorem sharpens the required stationary source constraint but does not replace it. The current integration and continuing priority are recorded in [STATUS](../STATUS.md).
