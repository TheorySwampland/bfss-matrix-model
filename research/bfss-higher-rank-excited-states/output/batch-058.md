# Batch 058

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The assertion remains unresolved:** no new rank has a proved positive physical eigenvalue, and no required rank has a proved upper bound on its entire positive point spectrum. The new deductions await independent review.

## Complete rank-five current

The complete bounded-energy SU(4) child current can now be used at rank five, including child eigenvalues at inherited thresholds. The construction averages the entire bounded, energy-filtered current. Abstract virial makes each same-energy point block zero without assuming that its eigenvectors belong to the geometric generator domain. Finite total child point rank makes the remaining point and mixed blocks tend to zero in operator norm; the continuous compact remainder also averages to zero. The resulting bounded correction retains the whole continuous child.

With all point sets restricted to the chosen finite ceiling, define

$$
\Theta_2=\{0\}\cup\mathcal P_2,\qquad
\Theta_5=\mathcal P_4\cup(\mathcal P_3+\Theta_2)
\cup(\Theta_2+\Theta_2).
$$

The six proper rank-five products have a uniform positive current on each compact positive interval avoiding this set. Actual arbitrary-vector compression, with low-potential and coercive regions treated in their respective estimates, transfers this to a compact-error physical Mourre inequality. Explicit model and parent energy factors transfer Hölder regularity of the bounded correction and its distinct Hamiltonian commutator through the physical embeddings.

Auxiliary smoothing of the parent correction puts nonthreshold parent eigenvectors in the actual generator domain. Thus the complete parent point projection on a slightly larger nonthreshold window is finite rank and can be removed. For every $s>1/2$, the resulting physical resolvent has bounded, norm-continuous boundary values with weights $\langle X\rangle^{-s}$, including through those removed parent atoms. Positive singular-continuous spectrum is absent.

No rank-five threshold LAP, all-band point-count theorem across thresholds, or high-energy rate follows. In particular another rank induction still needs control of the full bounded-energy rank-five point collection.

Derivation: [complete child current](../work/su5-complete-child-current.md).

## Actual rank-four reference

The compatible positive recursive penalty from batch 057 now has a complete physical reference realization. Write $h=H_4+V_4$. The self-adjoint current uses the actual factor $F(h)$, with compatible modified child factors. Its sixteen-charge expression retains the adjoint $[Q_\alpha F(h)]^*=F(h)Q_\alpha$; it does not commute the modified spectral factor through an original charge.

The physical column kernels have bounded scalar spatial commutators at every required fixed order. These give the filtered generator domain, physical weight comparison, weighted source calculus, and the additional map $A:D(\rho^2)\to D(\rho)$. The shifted energy insertion is compact into the complete model form graph with an $O(R^{-1})$ approximation: after an outer cutoff at $R$, an internal cutoff at $R^2$ controls the actual nonlocal spectral leakage. This graph strength permits insertion into the unbounded product currents.

The persistent potential current retains its unrestricted spectator terms. Its finite-radius approximants and actual cut-lift estimates give local Dini regularity, including the noncommuting $31$ child and both centers in its $211$ refinement. The inherited product positivity therefore yields a compact physical Mourre estimate near the prescribed positive threshold.

A finite positive smooth probe removes a possible reference atom at that threshold without requiring moments of that atom's eigenvectors. The resulting actual operator

$$
H_{4,\mathrm r}=H_4+V_4+t_4W_4
$$

has a physical and form-weighted, norm-continuous LAP near the threshold for every $s>1/2$. For sources in the form dual with spatial weight $a\ge2$, vanishing optical flux implies that its boundary response lies in the unweighted physical charge domain.

This closes the regular-reference input. Returning to the original $H_4$ still requires the full coupled inherited $211$ and $22$-edge coordinates, their Gram terms and finite columns, weighted Fredholm compactness, kernel identification, and true parent-pole subtraction. The simpler binary-opening return cannot silently replace that larger system.

Derivation: [reference realization](../work/su4-reference-current-realization.md), [filtered domain](../work/su4-reference-filtered-domain.md), [energy insertion](../work/su4-reference-energy-insertion.md), and [persistent regularity](../work/su4-reference-persistent-regularity.md).

## Penalty detuning and crossover

For the physical rank-three auxiliary form

$$
\|(H_3-e)u\|^2+\delta\|\rho u\|^2,
$$

fix an actual parent energy $e_0$, let $P$ be its complete eigenspace projection, and put $d=\operatorname{rank}P$. On a fixed neighborhood with no other parent atoms, its complement has a uniform lower floor $K\delta^\nu$, where $\nu=2/3$ at a positive child threshold and $\nu=1/2$ away from child thresholds. The fixed projection is retained as the energy center moves.

For $|\kappa|\le b\delta^{\nu/2}$ with sufficiently small fixed $b$,

$$
\lambda_j(\delta,e_0+\kappa)
=\kappa^2+\delta\mu_j+O(\delta^{2-\nu}),
\qquad j\le d,
$$

and the corresponding projection differs from $P$ by $O(\delta^{1-\nu})$. Here $\mu_j$ are the eigenvalues of $P\rho^2P$. The next auxiliary level is at least $K\delta^\nu$. Thus the isolated parent band survives detuning of order $\delta^{1/3}$ or $\delta^{1/4}$, respectively. To observe a bounded linear penalty quotient, however, an energy grid needs spacing $O(\sqrt\delta)$; recovering the actual moment eigenvalues requires $o(\sqrt\delta)$.

The full nine-dimensional free-center comparison has the exact scaling

$$
(-\Delta/2-\kappa)^2+\delta|x|^2
\simeq\delta^{2/3}\mathcal Q_a,\qquad
\mathcal Q_a=-\Delta_q+(|q|^2/2-a)^2,\qquad
a=\kappa\delta^{-1/3}.
$$

Every fixed free level is comparable uniformly to
$\delta^{2/3}+\sqrt{\kappa\delta}$. For a fixed spherical degree $\ell$ its lowest radial level satisfies

$$
\nu_{\ell,0}(a)=\sqrt{2a}
+\frac{(\ell+3)(\ell+4)-1/2}{2a}
+O_\ell(a^{-5/2}).
$$

The centrifugal term and all spherical multiplicities are retained. A finite oscillator construction proves this expansion; no formal asymptotic series is assumed convergent.

At an actual positive child threshold $\tau$, the full physical dressed column gives the normalized upper limit

$$
\limsup_{\delta\downarrow0}\delta^{-2/3}
\lambda_m(\delta,\tau+a\delta^{1/3})\le\nu_m(a)
$$

for every fixed $a\ge0$ and $m$. Any actual parent space at $\tau$ can be added as $d$ copies of the limiting parabola $a^2$ in the trial comparison. The free ground curve crosses that parabola once, at $2<a_*<19/8$; this is a comparison-model crossing, not a physical spectral identification.

The physical lower crossover uniform as $\kappa\downarrow0$, quantitative spectral certificates, and the existence of a nonzero parent space remain open.

Derivation: [detuning crossover](../work/point-penalty-detuning-crossover.md).

## Successive classical gap

The exact symmetric subsystem now admits a pulse through two consecutive frozen Lamé gaps. For every sufficiently small $\sigma>0$ it has an exact fixed-energy trajectory with

$$
s_L=2\sigma,\qquad s_R=\sigma,\qquad
0<J_M\le C\sigma^2,\qquad
0<J_L+J_R\le Ce^{-\kappa/\sigma}J_M.
$$

For every $\varepsilon>0$, its middle action also satisfies
$J_M\ge c_\varepsilon\sigma^2e^{-\varepsilon/\sigma}$.
The first gap amplifies the transverse excitation; the second attenuates it. The total speed loss is prescribed across the whole corridor.

The new shooting argument uses a rectangle times the full child-phase circle. The speed maps have fixed signs on the rectangle faces. The terminal stable vector has oriented winding $-(n+1)$, while the target first-gap unstable vector has winding $-n$. Their relative degree is nonzero, so the constrained speed-root set covers every relative angle. The proof defines this angular map on the entire shooting family, even away from small-feedback roots; a clamp in the target amplitude is inactive at every selected speed root.

A separate bound applies to every comparable-speed one-gap passage:

$$
c_\varepsilon\sigma\Delta s\,e^{-\varepsilon/\sigma}
\le J_L+J_R\le C\sigma\Delta s.
$$

It prevents direct concatenation of two previously selected decaying half-speed passages. The new pulse avoids this obstruction by its growing first leg. Gap-dependent growth integrals give an additional quantitative obstruction when one passage's attenuation exceeds the next gap's maximum amplification.

No continuous selected pulse branch, compatibility of successive output and input sets, or control uniform in the gap index is proved. Infinite logarithmic escape and its exclusion both remain open.

Derivation: [successive-gap connection](../work/anisotropic-successive-gap-connection.md).

## Cartan-circle instability

The commuting-shear circle, with its equal-energy radial spin-one factor, now has eighteen proved physical hyperbolic transverse pairs. They are the three off-diagonal perpendicular directions in each of six spatial copies. Their exact scalar equations are independent of the spin-one axis.

A new rational trigonometric quadratic form on the two-phase torus satisfies

$$
DQ+A^{\mathsf T}Q+QA\ge\tfrac34I,\qquad
\|Q\|<32,\qquad \det Q<0.
$$

The new validation uses 100-bit Arb arithmetic over the entire accepted parameter rectangle, a $128\times128$ phase grid, second-derivative interpolation bounds, and an explicit elliptic-function Fourier tail. Its continuous lower margin exceeds $0.8156$; the weaker rational margin above is used in the theorem. Area preservation and the strict cones supply invariant stable and unstable lines with rate at least $3/256$ per shear angle.

This excludes a uniformly bounded positive transported Gaussian covariance on the entire family. It does not yet give a quantum residual bound there. Larger eccentricity and other polarizations remain separate.

Derivation, certificate and computation: [Cartan instability](../work/spectator-cartan-instability.md).

## Shared quantum tube

The rotation-saturated axial family now has a genuine exterior anisotropic collar. In its shared symplectic model, write $w$ for good transverse phase variables, $C$ for the remaining spin-three phase variables, and $B$ for perpendicular phase variables. The controlled tube is

$$
|w|<\rho,\qquad |C|<\rho^2,\qquad
|B|<\rho^{3/2},\qquad \rho=\epsilon h^{1/6}.
$$

Its widths are respectively $h^{1/6}$, $h^{1/3}$ and $h^{1/4}$. A cubic normalization uses only the classified good transport. The actual quadratic forcing of bad spin-three variables fits their narrower width, and the perpendicular parity removes linear forcing. The unclassified bad dynamics remains in the operator.

For the full 45-coordinate operator, complete Clifford fiber and inherited minimal domain,

$$
\frac{ch}{\log(1/h)}\|\chi_\rho u\|^2
\le C\|P_{h,\varepsilon}u\|\|u\|
+Ch\|\Gamma_\rho u\|^2
+o(h/\log(1/h))\|u\|^2.
$$

The collar is exterior to the physical saturated family; no artificial angular cap enters. A second version retains positive second phase moments, including bad momenta, using exact symmetric Weyl factorization and weighted heat calculus. Hence a small residual with positive inner mass forces collar mass or the explicit moment alternative.

The good width is larger than before, while the bad spin-three width is smaller. This is not a wider isotropic tube or a global normal-spectrum theorem.

Derivation: [shared quantum extension](../work/spectator-shared-quantum-extension.md).

## Uncaptured binary interference

The complete cap identity now isolates exactly which physical plateau and omitted-current bounds would make its source vector equal to the unchanged initial source. A separately specified source-exhaustive cap satisfies those bounds:

$$
\widehat\beta_h=d_h\mathscr F_{\rm ch}s_h+O(h^{11/2}),
\qquad d_h=i\sqrt{h/(2\pi)}.
$$

This early finite-time passage is not equated with ultimate channel escape. The original cap has the same conclusion only if it has the stated stronger plateau property.

The incoming complementary row also has an explicit independent open $P004$ normal root at the same energy and tangential phase as the principal source. Complete Cauchy factorization retains an order-one coefficient for that row. Local stationarity therefore cannot make the whole complementary trace a small relative multiple of the measured row.

For the finite source jets, a sufficiently large fixed speed makes every generated normal root non-glancing. Retaining both signs and the complete flux form removes the generic trace loss on those jets. Under this explicit condition, the actual source remainder improves to

$$
\|\gamma_h-d_h\mathscr F_{\rm ch}s_h\|\le Ch^{7/2},
\qquad
\|\gamma_h-\widehat\beta_h\|\le Ch^{7/2}.
$$

This gives an uncaptured signed lower bound $-Ch^7$, still too large to preserve the known captured square of order $h^{28/3}$. For the source-exhaustive cap, an actual leakage bound $\|P_{\rm ch}s_h\|\gg h^3$ would suffice for positivity of the full ordered product. The established $h^{25/6}$ lower bound does not meet that threshold.

The unchanged source has a nonzero connected-root intermediate wave of size $h^{8/3}$. Such a wave has no local outer-vacuum binary partition, even after all partitions are included. Its later channel capture has not been established. A possible later direct $T\to P$ transition could also exceed the new threshold, but its coefficient is uncomputed. These are specific remaining conversion problems, not inferred leakage bounds.

The original cap's full signed product, prescribed-energy radiation and injectivity on the complete exact matching kernel remain open.

Derivation: [uncaptured cap interference](../work/binary-uncaptured-cap-interference.md).

## Continuation and record

The exact physical radiation map on the complete matching kernel remains central to the original assertion. The new SU(4) reference makes its enlarged threshold return a concrete next step; rank five needs control at its exceptional thresholds before another complete-band induction. The penalty route needs a physical uniform lower crossover or an evaluated point-spectrum certificate. The normal and classical routes still need global propagation beyond their specified tubes and finite pulses.

This checkpoint contains ten new research notes, two new Python sources, their two saved outputs, one rational JSON certificate, this report, and the updated status. The Cartan certificate was validated once and its successful source and output archived. No unchanged coefficient certificate or previous trajectory was rerun.

During context recovery, an overly broad entry-document command also displayed two other units' task descriptions. No derivation, result or local research file from those units was consulted or used. Subsequent reads were restricted to the intended unit and temporary files; the forum remained unused.

All seventeen changed artifacts passed the scoped publication checks: twelve Markdown documents, two Python sources, two saved outputs and one JSON certificate. The checks cover local links and anchors, equation structure and delimiters, whitespace and text integrity, Python syntax, and JSON parsing. The JSON archive retains its original export bytes without a terminal newline; the checker accepts that valid format. Final summary edits are checked separately with all other artifact hashes held fixed. These checks concern source integrity and reproducibility records, not independent mathematical review. The original assertion remains unresolved and the exploration goal remains active.
