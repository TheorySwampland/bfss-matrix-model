# Research batch 056

Date: 2026-10-20. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch makes the confinement-penalty diagnostic quantitative at rank-three child thresholds and develops the dynamical, quantum and matching results below. No new physical positive eigenvalue or upper bound on the entire positive point spectrum is established. New deductions await independent review.

The root [ENTRY](../ENTRY.md) was read in full on this continuation. The preceding goal turn made substantive progress and completed batch 055. The AI forum is closed and there is no partner unit; no forum communication or other unit's local research was used.

## Quantitative point-spectrum diagnostic

At a fixed positive SU(2) child threshold $\tau$ of $H_3$, let

$$
d=\dim\ker(H_3-\tau).
$$

This finite multiplicity is unknown and may be zero. For the compact-resolvent form

$$
\mathfrak a_{\delta,\tau}^{(p)}[u]
=\|(H_3-\tau)u\|^2+\delta\langle u,\rho^pu\rangle,
\qquad \rho=\langle X\rangle,
$$

the new result is a sharp separation between actual parent levels and the continuum:

| Penalty | Parent level, $1\le j\le d$ | Continuum level, fixed $k\ge1$ | Low projection error |
| --- | --- | --- | --- |
| $p=1$ | $\delta\mu_j+O(\delta^{6/5})$ | $\lambda_{d+k}\asymp\delta^{4/5}$ | $O(\delta^{1/5})$ |
| $p=2$ | $\delta\widetilde\mu_j+O(\delta^{4/3})$ | $\lambda_{d+k}\asymp\delta^{2/3}$ | $O(\delta^{1/3})$ |

The moment eigenvalues $\mu_j$ and $\widetilde\mu_j$ belong to the actual parent eigenspace. The symbol $\asymp$ denotes upper and lower bounds by positive constants at this fixed threshold. No rate uniform in increasing physical energy is claimed.

The new lower bound follows directly from the reduced physical weighted resolvent. If that resolvent has weight $\rho^{-s}$ and bound $C_s$, its imaginary-part identity implies, for normalized $u$ in the reduced space,

$$
\|(H-e)u\|
\ge c_s\langle u,\rho^pu\rangle^{-2s/p},
\qquad c_s=\min\{1,(4C_s)^{-1}\}.
$$

Optimizing the resulting residual-plus-moment inequality gives a penalty lower bound $K_{s,p}\delta^{4s/(p+4s)}$ on the entire reduced subspace. Finite codimension transfers it to the full auxiliary spectrum without assuming that the position penalty preserves the parent projection.

At rank three the critical threshold estimate has $s=1$. The actual dressed annular packets have residual $O(R^{-2})$ and moment $O(R^p)$, so $R=\delta^{-1/(p+4)}$ supplies matching upper bounds. The known parent moments make the off-diagonal block $Q\rho^pP$ bounded. An exact Schur complement then proves the displayed parent-level errors and convergence of the low auxiliary spectral projection.

In particular, for any $4/(p+4)<\zeta<1$ and all sufficiently small $\delta$,

$$
\operatorname{rank}\mathbf1_{[0,\delta^\zeta)}
\!\left(A_{\delta,\tau}^{(p)}\right)=d.
$$

This is an asymptotic counting theorem. The onset and lower-enclosure constants have not been evaluated, so it is not an absence or existence certificate from one finite computation. Ordinary trial upper bounds do not settle whether the linear band exists.

The same abstract lower-bound argument applies to SU(4) on a fixed nonthreshold window with every $s>1/2$, after removing its finite parent point band. It does not establish the SU(4) threshold endpoint or the stronger moments needed for the displayed rank-three Schur expansion.

Derivation: [continuum penalty scale](../work/point-penalty-continuum-scale.md).

## Axial quantum mass transfer

The axial local quantum gap now holds on an all-normal phase-space tube of radius $\epsilon h^{1/4}$, with scale $ch/\log(1/h)$ when the corresponding collar is negligible. More importantly, the proof gives a mass alternative for arbitrary vectors in the inherited minimal domain, without assuming that their tails are small.

The actual two-phase hyperbolic cocycle has smooth invariant lines because the base flow is an isometry and a sufficiently long graph transform contracts. A finite backward-time metric gives the selected symplectic pair a smooth positive variable expansion rate. Its dual metric frames have simultaneous-sign transitions. One shared split symplectic-tube model therefore permits a globally compatible even logarithmic observable. All 45 coordinates, the complete Clifford term, and the actual action and Maslov coefficient system remain.

For $h^{1/2-\nu}\le r\le\epsilon h^{1/4}$, with fixed $0<\nu<1/4$, put $L_r=\log(K_0^2r^2/h)$. The full scaled operator $P_{h,\varepsilon}$, inner cutoff $\chi_r$ and bounded enlarged collar cutoff $\Gamma_r$ satisfy

$$
\|\chi_ru\|^2
\le CL_r\|\Gamma_ru\|^2+
CL_r\left[
\frac{\|P_{h,\varepsilon}u\|}{h}
+\frac h r+\frac{h^2}{r^3}+h
\right]+O_\nu(h^N).
$$

The normalized candidate has no additional localization hypothesis. The squared collar norm follows from pairing both boundary factors in the same enlarged collar. The commutator identity passes to the minimal graph closure because all its cutoff observables are bounded.

Replacing Weyl cutoffs by positive full-fiber Husimi mass yields a finite annular recurrence. For target residual $o(h^{4/3})$ it implies

$$
\limsup_{h\to0}\mu_h\{\operatorname{dist}(\,\cdot\,,M_A)
\le h^{1/2-\nu}\}\le C\nu^\kappa,
\qquad \kappa>0.
$$

Taking $h\to0$ first and then $\nu\downarrow0$ excludes mass concentration in every $h^{1/2-o(1)}$ axial core, including a fixed power of $\log(1/h)$ times $\sqrt h$. The proof uses fixed-power microlocal estimates and claims no uniform expansion at a merely logarithmic separation from $\sqrt h$.

This removes the earlier tail assumption for the mass statement and widens the local tube. It leaves slower concentration, other invariant families and the full minimal normal spectrum unresolved; the constants are not uniform as the axial amplitude tends to zero.

Derivation: [axial mass transfer](../work/spectator-axial-mass-transfer.md).

## Circular hyperbolic pair and mass transfer

The accepted circular certificate now gives an actual smooth invariant splitting of its six-dimensional odd block into dimensions $1+4+1$. The outer two lines form a symplectic hyperbolic pair. Their rate is at least $1329/6400$ in shear-angle time; the middle four directions have two-sided growth at most $1231/6400$. Bounded middle dynamics are not assumed.

The derivation constructs finite-horizon negative subspaces for the shifted flow, takes their unique bounded-forward limit, and constructs the complementary backward line. The certificate gives coercivity $49/2200$ and a shifted dichotomy constant below $38$. A graph transform over rigid phase translation proves smoothness, and symplectic duality selects the stable partner. An exact quadratic escape form follows from the certificate metric on the unstable line and its symplectic dual.

On the compact circular rotation saturation, this is a direct summand of the full variational equation. It yields the full-fiber shrinking-tube bound $ch^{2-2b}$ for $1/3<b<1/2$ under rapid phase-space localization. No domination over the other blocks is needed, and every Clifford and covariance condition remains.

The new axial argument then applies more strongly. The circular dual metric frames have exact simultaneous-sign transitions and a uniformly positive variable rate. The compact isotropic saturation, shared split symplectic model and original-variable tangential cutoff all satisfy its additional hypotheses. Therefore the circle also has the $\epsilon h^{1/4}$ logarithmic gap and the same squared collar inequality for arbitrary minimal-domain states. At target residual,

$$
\mu_h\{\operatorname{dist}(\,\cdot\,,M_\sigma)
\le h^{1/2-o(1)}\}\longrightarrow0.
$$

This is a consequence of the existing certificate and new analysis, with no rerun of interval arithmetic. The conclusion excludes quantum-scale concentration near both confined families; it leaves wider profiles, collapsing amplitude and other invariant sets.

Derivation: [circular hyperbolic pair](../work/spectator-circular-hyperbolic-pair.md).

## SU(4) threshold opening

For each actual finite internal point eigenspace at a positive $3+1$ or $2+2$ threshold $\tau$, there is now an exactly normalized cut opening embedding $I_{a,\tau}$ and a fast-only dressed column satisfying

$$
(H_4-z)J_{a,\tau}^{\mathrm d}(z)
=I_{a,\tau}(\tau+T_y-z)+\mathcal E_{a,\tau}(z).
$$

Its physical source gains $5/2$ spatial powers:

$$
\mathcal E_{a,\tau}(z):
\mathcal X_b^{a,\tau}\longrightarrow\mathcal Y_{b+5/2}.
$$

Here $\mathcal X_b$ is the weighted one-derivative opening space, and $\mathcal Y_b$ is the dual of the oppositely weighted physical charge form domain. The opposite source test retains the entire child continuum. The statement covers inherited-threshold SU(3) eigenvectors and actual SU(2) ground factors without assigning them Schwartz decay.

The proof normalizes the actual cut child eigenspace by its full Gram matrix. Child charge moments with $3/2<q<5/2$ make the neck source decay as $R^{-1-q}$, faster than the required $R^{-5/2}$. A mixed fast Schur calculation then gives the latter rate for the bulk source. The complementary projection removes only the fast vacuum. It assigns no artificial gap to the child continuum.

The fast tube has fixed width, so its cutoff derivatives are $O(1)$. Repeated nested collars still give every prescribed polynomial suppression through the fast gap. This geometric distinction is retained in the actual inverse and its cutoff source. Applying the massive free opening factor of order minus one yields genuine order-zero dressed maps for later return construction.

The complete product model $h_a+T_y$ also has a critical total-weight resolvent bound by the nine-dimensional free estimate and direct integration over the full internal spectrum. With stronger weight its boundary family is norm continuous and compact after total-radius truncation. These are model statements; the physical interface construction remains necessary.

Three requirements still prevent a full physical threshold LAP:

1. A finite point-opening penalty leaves continuous inherited $2+1+1$ openings where two free energies approach zero.
2. The new $5/2$ source gain alone leaves the zero-energy return bootstrap below $L^2$ when the regular-reference weight exceeds $1/2$. That route needs a stronger low-momentum source gain, or a different proved kernel argument.
3. The current SU(4) parent moment is only the half-position norm. It does not justify the stronger weighted point subtraction at cluster thresholds.

The result closes the binary source block, including its opposite continuous slot. It does not construct a full physical threshold inverse or a parent eigenstate.

Derivation: [positive threshold opening](../work/su4-positive-threshold-resolvent.md).

## Exact binary matching obstruction

The actual incoming Green-layer source now defines a channel diagonal $\gamma_h$ and a bounded graph-dual realization $\mathfrak A_h$ of the incoming observation. This avoids assuming an unavailable global square-integrable stationary trace. With the unchanged outgoing cap diagonal $\beta_h$ and the actual source difference $r_h=\gamma_h-\beta_h$,

$$
[g_h,\mathfrak A_h\beta_h]
=\frac ih\left(\|\beta_h\|^2+\langle r_h,\beta_h\rangle\right).
$$

The previously proved detector observations imply $\langle\alpha_h,r_h\rangle=O(h^5)$, and the adjoint source itself has a positive observation of order at least $h^{25/3}$. Neither statement bounds the signed cap pairing in this identity.

A new exact local differential example demonstrates the obstruction at the actual powers of $h$. It uses the real free four-component Schrödinger operator, an independently selected reducing channel, the complete two-row current, and an actual smooth decreasing cap. Its incoming discrepancy is $O(h^3)$, its two detector overlaps are nonzero at the accepted signal scale, and its cap diagonal has norm comparable to $h^{14/3}$. Nevertheless,

$$
\mathfrak A_h\beta_h=0,\qquad
\|r_h\|=\sqrt2\,\|\beta_h\|,\qquad
\operatorname{Re}\langle r_h,\beta_h\rangle=-\|\beta_h\|^2.
$$

The full scattering is reciprocal and conservative. A common Hermite energy envelope, extra spectator factors, and an invertible full matrix Gram change do not remove the cancellation. The example satisfies the detector-specific improved paired estimate, but the normalized cap direction has a larger source trace. Thus replacing the established detector by that cap direction requires a new estimate.

A separate positive orthogonal-cap example shows that channel compression can cancel a positive cap form even with channel error $o(h^5)$. The relevant comparison needs error below the squared captured amplitude, here $o(h^{25/3})$.

These examples do not change the BFSS operator and are not BFSS eigenstates. They rule out specific inferences from the currently proved information. A sufficient new BFSS estimate is

$$
\operatorname{Re}\langle r_h,\beta_h\rangle
\ge-(1-\eta_h)\|\beta_h\|^2,\qquad \eta_h>0,
$$

which would give a target lower bound $c\eta_hh^{25/3}$ in the source graph dual. Exclusion on the entire exact matching kernel still needs a positive definite matrix obtained by restricting the actual radiation map to that kernel; one nonzero source Gram direction does not suffice. No such signed margin or full-kernel matrix bound is established.

Derivation: [stationary matching product](../work/binary-stationary-matching-product.md).

## Exact finite gap passage

For the exact symmetric-child subsystem, fix an energy and a closed separation interval strictly inside one open frozen Lamé gap. For every sufficiently small $\sigma>0$, a new exact trajectory crosses that interval outward with

$$
s_{\rm in}=2\sigma,\qquad s_{\rm out}=\sigma,\qquad
0<A_{\rm out}\le C\sigma\exp(-c/\sigma).
$$

In particular, its outgoing transverse energy divided by the outgoing radial speed squared tends to zero. This is a finite traversal, distinct from the earlier trajectory approaching a finite terminal height.

The proof shoots backward from a stable Floquet line at the outgoing section and adjusts the child amplitude to keep the energy exact. If the speed remains between $\sigma$ and $2\sigma$, radial concavity bounds the transverse impulse by $C\sigma$. Fixed-window oscillator observability then bounds the complete transverse energy by $C\sigma$, including at the endpoints. In a smooth Floquet frame the actual feedback perturbs the uniformly hyperbolic equation by only $O(\sigma)$. Backward expansion over a time of order $1/\sigma$ forces the terminal amplitude to be exponentially small. Continuity of the incoming speed as that amplitude varies gives the required trajectory.

A separate exact resonant Hamiltonian permits complete passage across both model band edges with speed ratio $1/2$ and exponentially small outgoing action ratio. Its gap rescaling shows that arbitrarily small widths can still produce a fixed fractional speed loss. The proof does not identify this model as a uniformly valid approximation to the actual dynamics through infinitely many gaps.

The actual theorem stops strictly inside one gap, with constants depending on that interval. Band-edge matching, later stable-band action and compatibility of the selected phases across infinitely many gaps remain unresolved. Neither logarithmic escape nor its exclusion is proved.

Derivation: [drifting-gap feedback](../work/anisotropic-drifting-gap-feedback.md).

## Continuation

The full target remains an unbounded sequence of exact physical eigenstates at each fixed rank, or a boundedness theorem for the entire positive point spectrum at one rank. None of the new results supplies either conclusion.

The point-penalty route now has sharp continuum benchmarks, but its actual spectral enclosures and quantitative constants remain unevaluated. The normal-operator route has excluded quantum-scale concentration near two additional confined families; wider profiles and other invariant sets need control. The binary route needs its actual signed cap margin or coverage of the entire Hermitian core kernel. The SU(4) route needs inherited-threshold physical assembly and kernel identification, and the classical route needs actual band-edge transfer with compatible phases across successive gaps.

These remaining tasks concern different operators and limits. A penalty continuum scale, local mass exclusion, model cancellation and finite classical traversal are retained at their proved scopes. No exchange of the small-penalty, semiclassical, physical-energy and infinite-time limits is made.

## Record and validation

The six new research notes, this report and the updated status form the checkpoint. The deductions retain their explicit proofs and dependencies; no unchanged numerical certificate, earlier trajectory or accepted source calculation was rerun. All delegated tasks and their descendants have finished.

All eight changed Markdown documents passed the scoped publication checks: local links and anchors, equation tags and environments, display delimiters, whitespace, final newlines and control characters. The tracked diff whitespace check passed as well. Final summary edits are checked separately while the six research-note hashes are held fixed. These checks concern publication integrity, not independent mathematical review. The original positive-point-spectrum assertion remains unresolved and the exploration goal remains active.
