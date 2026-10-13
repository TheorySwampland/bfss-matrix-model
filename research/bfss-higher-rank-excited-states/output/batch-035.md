# Thirty-fifth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. Batch 034 made concrete progress. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** The new deductions below await independent review.

## Return after local instability

The [valley-turnaround theorem](../work/nonlinear-valley-turnaround.md) determines the fate of each outward excursion in the new exact two-coordinate subsystem. For

\[
\ddot q=-2q^3-4qd^2,\qquad \ddot d=-6q^2d,
\qquad E=3\dot q^2+2\dot d^2+3q^4+12q^2d^2,
\]

every nonaxial outward leg turns in finite time and returns through $d=0$. Every mixed trajectory crosses $d=0$ infinitely often in both time directions. Only the exact axis $q\equiv0$ permits one-way escape to $d\to\pm\infty$.

The proof covers a putative escape whose terminal speed tends to zero. Its corrected oscillator action is

\[
\mathcal K=\frac{\dot q^2+4d^2q^2+q^4}{d}
+\frac{\dot d}{d^2}q\dot q.
\]

On a positive outward leg, the logarithmic derivative of $\mathcal K$ has an explicit integrable bound. A nonzero entry action therefore stays bounded away from zero, while energy conservation would force it to vanish if $d\to\infty$. A separate virial identity rules out an infinite-duration outward leg approaching a finite height. The resulting height bound depends on the action at that excursion's entry.

A new numerical continuation of the earlier small perturbation reaches $d\approx4.79$ and returns. The corrected action changes by less than one percent on the recorded large positive outward segment. These floating-point results illustrate the exact argument; the long continuation is sensitive to tolerance.

The theorem does not bound the heights of all successive excursions uniformly. The central return can change their entry actions. Classical local instability, repeated excursions, and irreversible scattering remain distinct, and none is an exact quantum point-spectrum conclusion.

## Quantitative exact-pole leakage

The [actual boundary estimate](../work/quantitative-pole-conormal.md) now quantifies the complete conormal of an exact interior Dirichlet eigenvector. On a fixed smooth homogeneous interface shape scaled to radius $R$, for $0<h\le1$, $R\ge1$, and pole energy $e\in[1/2,3/2]$,

\[
\|C_Z^*a\|_{\beta^*}
\ge c h^2R^{-4}e^{-C(1+R^3/h)}\|a\|.
\]

A full-boundary Carleman identity retains the Hermitian matrix potential in its symmetric part. Only the derivative of that potential enters the commutator, giving parameter $O(1+R^3/h)$. Boundary Sobolev duality and an actual physical collar extension then give the stated constrained trace norm. No additional unique-continuation theorem is imported. The boundary proof extends to each fixed rank with rank-dependent constants; it does not extend the finite exterior radiation matrix to all ranks.

The same estimate holds for normalized window vectors whose spectral residual is below a specified exponentially small scale. On such a window the complete conormal is injective, including combinations of different eigenvalues. It also gives an explicit lower bound for the pole compression of $D+1-[J^*(P_h+1)^{-1}J]^{-1}$.

At the minimal current scaled matching radius $R\asymp h^{-1}$, the bound is only $c h^6e^{-C h^{-4}}$. At the existing sufficient physical radius comparable to $E^6$, it is $c h^{98/3}e^{-C h^{-24}}$. The current polynomial residual and superalgebraic conormal bounds cannot resolve either exponential scale. Complete pure-core leakage can also be canceled by the boundary part of a constrained reconstruction; the total transverse equation remains open.

## Complete cubic core

The [averaged-cubic calculation](../work/averaged-cubic-core.md) identifies all 45 transverse configuration directions in the principal physical linear slice. They consist of five shears, seven active color-spin-two modes with scalar coefficient $\lambda=2$, three active modes with $\lambda=12$, and thirty perpendicular modes with $\lambda=6$. The seven active $\lambda=2$ modes are physical and must not be discarded with the gauge and rotation modes. The residual stabilizer still acts on this slice; its singular quotient is not a Euclidean space of 45 independent physical pairs.

Explicit nonsingular periodic symplectic frames have drift coefficients $1,-\mu,-3\mu/2,1/2$, respectively, where $\mu=\langle q^2\rangle$. Thus the slow quadratic kinetic form is indefinite. Nevertheless, the full Cartesian cubic restricted to this frame has zero fast average, including momentum terms. Parity removes all but one possible tensor; its three pair contributions cancel exactly as $-32/3+16/3+16/3=0$. A finite nilpotent homological inverse removes the cubic class.

The averaged linear fermion matrices vanish for the two active color-spin-two blocks. The shear and perpendicular matrices are explicitly retained. These results remove a concrete obstruction to squeezing slow position at $h^{1/3}$ and momentum at $h^{2/3}$, where kinetic, quartic and linear fermion terms all have size $h^{4/3}$.

No improved actual quantum quasimode is claimed. The equivariant canonical and quantum lift, orbit and metaplectic identifications, nonzero fixed-type section, and actual operator-domain error still need construction. Even a successful $O(h^{4/3})$ scaled residual would give only an $O(1)$ absolute original-energy residual.

## Softened deformation

The [softened balanced field](../work/softened-balanced-dilation.md) gives a concrete global real geometry that avoids the preceding fixed-weight collision and frozen-child prescriptions. For the actual quartic Hessian $L_X=D^2V_4(X)$ and fixed absolute scale $\mu>0$,

\[
Z(X)=\frac12\left[I+\mu^4(\mu^4I+L_X^2)^{-1}\right]X.
\]

It is real analytic, equivariant and complete, with $|Z(X)|\le|X|$. Every commuting tuple follows $c\mapsto e^sc$. The exact normal differential on a root separation $d$ is

\[
g_s(d)=e^s\left(\frac{\mu^4+d^4}{\mu^4+e^{4s}d^4}\right)^{3/8}.
\]

It becomes the balanced contraction $e^{-s/2}$ to relative order $d^{-4}$ at large gap, and ordinary expansion at a collision. Internal commuting separations are expanded even when their scale is small relative to an outer cluster separation.

The corresponding leading oscillator retains exact complex Gaussian cancellation and has a common closed sectorial form after a bounded shift for $|\theta|<\pi/6$. These are leading-model and real-geometric results. An explicit actual two-coordinate BFSS subspace has $\partial_yZ_x\asymp x$ at fixed nonzero $y$, so the global Jacobian is unbounded. Uniform complex flow, the full transformed kinetic metric, gauge derivative and collision remainder remain unproved; an actual distorted Hamiltonian is not claimed.

## Higher-pair exit

The [higher-pair continuation](../work/higher-pair-asymptotic-observation.md) proves a rotation-invariant separation of the selected four-long-pair principal ray from the five other equilateral occupation-four rays. For the common initial phase point and before the selected child's first collapse, the invariant child radius differs by at least $\sqrt2 T^2$ for the three short backgrounds and $T^2/\sqrt2$ for the two middle backgrounds. The weaker bound survives switching among these five backgrounds. It does not control histories which enter the selected occupation or begin at different macroscopic phase points.

Two later resonance radii remain on the outgoing symmetric route: the triangle at $r/s=3/2$ and the two short-pair occupations at $r/s=2$. Their direct first- and second-order couplings from the selected four-pair occupation vanish by fast degree. The first candidate is a third-order simple-crossing coupling, of unit-input amplitude $O(h^{5/2})$; its tensor has not been evaluated. Each resonance must enter the retained bundle during continuation.

The note specifies a sufficient actual binary reconstruction with residual $O(h^5(1+t)^{-p})$, $p>1$, plus three retained source insertions. With the stated exact-child capture and matched interface, these would give an $O(h^4)$ Cook error and resolve the prepared $h^3$ amplitude in an absolutely continuous detector. The current high-output kinetic graph instead produces cutoff and time-gluing sources of order $h^3$, hence Cook error $O(h^2)$. Extra source insertions alone do not improve that error.

An exact complementary-compression double commutator supplies a useful base-locality estimate. It cannot be substituted directly into the existing Sylvester equation, which uses a spectrally clamped actual Hamiltonian with a fixed energy margin. A logarithmic-parameter functional-calculus route is identified for that actual equation; its uniform locality, derivative and neighboring-box estimates remain to be proved. No new $h^3$ absolutely continuous observation is claimed.

## Calculation and continuation

New exact symbolic checks cover the full periodic frames, the surviving cubic tensor cancellation, and the softened field's normal flow and unbounded-Jacobian example. A new numerical continuation of the mixed-polarization trajectory was run at two tolerances; it illustrates the rigorous turnaround estimate but does not certify long-time digits. Unchanged earlier coefficient certificates were not rerun. All fourteen changed Markdown artifacts passed source checks for links, equation delimiters, tags, environments and whitespace. These are publication checks, not independent mathematical validation.

The next concrete quantum task is the equivariant construction for the $h^{1/3}$ squeeze. Stationary work must still control the total transverse equation, not only a pure-core pole. The higher-pair route needs the actual fourth-order binary comparison, and the softened deformation needs a full analytic operator realization. No positive eigenvalue at a new rank or all-energy absence theorem has been established. The original assertion is unresolved, and the exploration goal remains active.
