# Research batch 053

Date: 2026-10-16. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch obtains source-specific real-boundary estimates, extends the same compact-source response to logarithmic time, and establishes new classical escape restrictions and trapped geometry. It also closes further SU(4) current modules. No positive parent eigenvalue, unbounded sequence, or bound on the entire positive point spectrum is established. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full on resumption. The preceding turn made substantive progress and was published as [batch 052](batch-052.md). Owner subsequently requested that the current natural batch be completed and the exploration then paused because of the weekly allowance. All work below belongs to that batch; no further research batch has been started. The compact-core, binary and quartic parameters retain their distinct conventions.

## Radiation-free current estimate

The source division of batch 052 can now be quantified on a fixed regular reference window. Let $K$ be the actual atom-free penalty reference, $A$ its self-adjoint current, and $B=i[K,A]$ its bounded first commutator. On a strict plateau,

$$
\mathbf1_J(K)B\mathbf1_J(K)\ge c\mathbf1_J(K),\qquad c>0.
\tag{1}
$$

For $(K-e)u=f\in D(A)$ with $u\in D(K)$, the bounded regularization $A_t=\sin(tA)/t$ puts the current on the source and gives

$$
\langle u,Bu\rangle=2\operatorname{Im}\langle u,Af\rangle.
\tag{2}
$$

No $A$ domain for $u$ is assumed. For a localized radiation-free form source $F\in\mathcal Y_a$, $a\ge2$, the preceding division theorem first supplies $v=R_K^\pm(e)F\in D(Q)$. Applying (2) to its compact spectral part and using the elementary separated-energy inverse gives

$$
\boxed{
\|v\|_{D(Q)}
\le\frac{2L_\chi}{c}\|A\chi(K)F\|
+M_{\mathrm{off}}\|F\|_{\mathcal Y_0}
\le C_{\mathrm{div}}\|F\|_{\mathcal Y_1}.
}
\tag{3}
$$

The constant is uniform on the fixed energy window and radiation-free source class. The stronger source hypothesis remains necessary for the established existence argument. Equation (3) yields an all-height form bound, a uniform $O(\eta)$ vertical quadratic estimate, and spectral-window mass at most $\delta^2C_{\mathrm{div}}^2\|F\|_{\mathcal Y_1}^2$.

There is a finite optical test at a prescribed energy. For a complete finite source family $\mathcal F$, its optical matrix $\Gamma_e=\operatorname{Im}\mathcal F^*R_K^+(e)\mathcal F$, and a fixed exact matching subspace $Z$, the note constructs an explicit positive matrix $G$ from the two source graphs in (3). With $0\le w\le1$ smooth and supported in $(-1,1)$,

$$
\left.
\left[\mathcal F^*w((K-e)/\delta)\mathcal F-\delta^2G\right]
\right|_Z>0
\quad\Longrightarrow\quad Z\cap\ker\Gamma_e=\{0\}.
\tag{4}
$$

Conversely, optical injectivity on finite $Z$ makes (4) positive for sufficiently small $\delta$, by the continuous matrix spectral density. Certified matrix errors can be subtracted explicitly. No positive BFSS margin has been evaluated, and approximation for this nonlocal reference cannot be inferred from finite propagation of the unperturbed Hamiltonian alone. The strict current constants still have no high-energy rate.

Derivation: [radiation-free current bound](../work/radiation-free-current-bound.md).

## Global threshold obstruction and prepared response

The previously listed global LAP route cannot have the required rate across an actual positive child threshold. Under the binary scaling $L=h^{-2/3}$, $H_h=L^{-1}U_LH_3U_L^*$, an actual child energy $\tau$ opens at $\tau_h=\tau/L$. Dressed annular packets, with any fixed finite set of true parent poles removed, give

$$
\boxed{
\|\rho_h^{-\theta}Q_h(H_h-\tau_h-ih^2R^{-2})^{-1}Q_h\rho_h^{-\theta}\|
\ge c_\theta h^{-2}R^{2-2\theta},\qquad 0<\theta\le1.
}
\tag{5}
$$

The onset radius may depend on the actual child and parent projections, but the leading lower-bound constant does not. Thus the global norm is infinite at the threshold for $\theta<1$, and at least $ch^{-2}$ at weight one. Deleting the exact threshold point does not bound the essential supremum near it. If actual child eigenvalues tend to infinity, a choice of $h$ places them at a fixed scaled positive energy; no spacing estimate is needed. The result is conditional on those actual child levels and does not construct them.

The bad packets have vanishing center velocity. The full product channel with a fixed captured momentum annulus instead has a uniform $C/h$ inverse estimate, independently of the entire child spectral measure. More substantially, there is now an actual physical estimate for the complete prepared column

$$
B_h=W_h\mathcal A_h,
\qquad \mathcal A_h=f\longmapsto f+\sum_{j=1}^4a_{j,h}(f).
\tag{6}
$$

Its retained time graph gives $h\partial_E$ regularity in the exact coarea representation. Hence its physical density is bounded by $C/h$, and

$$
\boxed{
\sup_{z\notin\mathbb R}\|B_h^*(H_h-z)^{-1}B_h\|\le C/h,
\qquad
\|B_h^*(H_h-E\mp i\eta)^{-1}\|\le C(h\eta)^{-1/2}.
}
\tag{7}
$$

All four histories remain. Parent atoms are annihilated by the actual channel bra; child atoms remain in the comparison measure. The constants are independent of the seed dimension. Scalar normalization of one seed is kept separate from a linear operator normalization.

For the unchanged complete time source $\mathcal F_h^\sharp(t)=O(h^6(1+t)^{-3})$, including its noncompact wave-operator term, the varying Fourier source satisfies

$$
\boxed{
\left\|\sup_{\eta>0}
\|B_h^*(H_h-E\mp i\eta)^{-1}\widehat{\mathcal F}_T(E)\|
\right\|_{L^2_E}
\le Ch^{11/2}(1+T)^{-2}.
}
\tag{8}
$$

Both real boundaries exist strongly in $L^2_E$. A corresponding observation of the actual $O(h^5)$ comparison error has order $h^{9/2}$. The time interpretation is a uniform prepared smoothing estimate followed by the complete Duhamel source integral. The fixed-column maximal estimate must not be promoted to the energy integral of a full matrix operator norm. The prepared bra in (7)--(8) is still distinct from the original incoming Cauchy row.

Derivation: [threshold scaling obstruction](../work/threshold-lap-scaling-obstruction.md) and [prepared physical spectral response](../work/binary-prepared-spectral-response.md).

## Original binary observation

The original full coefficient row now has a bounded energy synthesis. Its complete value/conormal trace has norm $Ch^{-1/2}$, and the original energy-dependent current-Gram inverse has bounded scaled derivatives through order two. Fourier synthesis over an $h$-width window defines an exact operator $\mathcal O_{\omega,h}$ of norm $Ch^{-1/2}$. Applied to the same physical preparation,

$$
\boxed{
\mathcal O_{\omega,h}W_ha_{{\rm out},h}
=\mathcal O_{\omega,h}J_0(0)f_h+O(h^{9/2}).
}
\tag{9}
$$

This is the actual energy-tested original incoming observation, including atoms and the full row normalization. A two-parameter version retains the energy-dependent cap source. Separate one-cap Cook and optical identities keep the terminal source, side flux and reference-pair remainder; their interference terms cannot be discarded to infer positivity.

A concrete preparation distinction is also resolved. The actual squeezed/Hermite packet underlying the known outgoing coefficient is not the fixed transverse lobe used in the stationary observation of batch 052. Their microlocal supports differ, so changing only an energy envelope does not identify them. A new construction Fourier-transforms the actual finite-time packet and regular detector, retains the temporal endcaps, and corrects them with the connected local inverse. It gives exact local stationary fields with complete-pair error $O(h^{9/2})$ and the nonzero integrated current

$$
\int\langle\mathcal C V(E),J\mathcal C U(E)\rangle\,dE
=c_hh^{25/6}+O(h^{67/16})+O(h^{9/2}),\qquad |c_h|\ge c>0.
\tag{10}
$$

The actual initial filtered jets through order five are retained. These local fields have not been identified with the global spectral diagonal; long-time endcap returns and the original mixed incoming lower bound remain. The old stationary good-energy set is not automatically a good-energy set for this new local family.

Derivation: [original Cauchy spectral observation](../work/binary-original-cauchy-spectral-observation.md), [prepared cap diagonal](../work/binary-prepared-cap-diagonal.md), [original cap optical identity](../work/stationary-original-cap-optical-identity.md), and [local energy synthesis](../work/binary-local-energy-synthesis.md).

## Logarithmic coherent return

The same height-independent compact source now survives a growing interval of exact full quantum evolution. With $A_h=T_h-x$, $\varepsilon=h^{1/3}$ and $V_h(t)=e^{-it\varepsilon A_h}$, the added wave

$$
W_T=-i\varepsilon\int_0^T V_h(t)J_h\,dt
\quad\text{satisfies}\quad
A_h(U_h+W_T)=G_h+V_h(T)J_h+e_h,
\qquad \|W_T\|\le C\sqrt\varepsilon T.
\tag{11}
$$

The compact source and its $O(h^{3/8})$ bulk error are unchanged. An explicit full-flow estimate and finite scalar Egorov calculation give an actual geometric moving detector up to $T\le\log(1/h)/(192\kappa)$, with operator error $O(h^{31/32})$. The source response remains at least $ch^{1/6}$ and the complete-frame background response at target height $h^{2/3}$ remains at least $ch^{5/6}$.

The propagated tube is narrower than a quantitative fifth-singular-value gap to every binary or Cartan vacuum center. Its detector is a fixed elapsed-time flow image, not a global Poincaré section. The exact central local clock gives a later access scale:

$$
T_{\mathrm{core}}\ge ch^{-1/3},\qquad
T_{\mathrm{entry}}\ge ch^{-7/24}.
\tag{12}
$$

These bounds retain both radial position and momentum localization. Thus logarithmic propagation alone cannot complete central reinjection into the shrinking incoming port. It also does not establish quantum radiation through an anisotropic route.

Derivation: [logarithmic response](../work/logarithmic-coherent-return-response.md), [exact current transport](../work/exact-current-transport.md), [full transverse propagation](../work/full-transverse-logarithmic-propagation.md), and [core access time](../work/parabolic-core-access-time.md).

## Anisotropic action and slow end

The exact four-coordinate family has a corrected oscillator action $K=A/R+(\dot R/R^2)u\dot u$, where $R^2=3e^2+v^2+d^2$ includes the complete child coordinates. At sufficiently large $R$,

$$
\frac12\frac A R\le K\le\frac32\frac A R,
\qquad
|\partial_t\log K|\le\frac{27\mathcal E}{2R^3}.
\tag{13}
$$

Every nonzero-$u$ trajectory approaching $R=\infty$ must therefore have $\int R^{-3}dt=\infty$. Ballistic ends and power growth faster than $t^{1/3}$ are excluded without a bounded-child assumption. With a bounded child and $e\to\infty$, a stronger necessary estimate is $0<e'\le Ce^{-3}$, so $e=O(t^{1/4})$ and the transverse action vanishes at the specified rate.

The complete diagonal Floquet calculation is analytic. Its previously untreated positive-stiffness mode has half-period discriminant $\sqrt2\cos(\pi\sqrt{17}/4)<-1$. All three transverse pairs are hyperbolic, giving genuine three-dimensional stable and unstable manifolds in a fixed-energy section. Nevertheless their nonzero-$u$ trajectories cannot approach a ballistic end of the stated family.

Finite-height outward asymptotes do exist: an analytic mixed-boundary gap and terminal contraction construct trajectories approaching an internal periodic binary configuration with $e\uparrow e_0<\infty$. These are not spatial escape. Arbitrarily slow escape, repeated excursions, access of the original source to these manifolds and quantum conversion remain open.

Derivation: [valley action](../work/anisotropic-valley-action.md), [diagonal unstable manifold](../work/full-diagonal-unstable-manifold.md), and [bounded-child slow escape](../work/bounded-child-slow-escape.md).

## Quartic outgoing collar and spectator

For the full inherited 45-variable operator, an open outgoing phase wedge now transfers mass to a fixed outer collar. It allows all spectator positions and momenta, with their initial size restricted by a specified power of the outgoing radius. A stopped transport symbol yields, for sufficiently small fixed $\alpha>0$,

$$
\|\chi_{h^\alpha}v\|^2
\le C\|\Gamma_{\mathrm{fixed}}v\|^2
+Ch^{-1}\|P_hv\|\|v\|+O(h^\epsilon)\|v\|^2.
\tag{14}
$$

The mass factor is constant. Full Clifford coefficients and the actual minimal domain remain. Center-dominated and spectator-dominated collars, and later returns, are outside this result.

The exact spectator calculation gives $V_{s^2a^2}=0$. It exposes another invariant scalar subsystem with $H=H_s-H_a$, where both $H_s$ and $H_a$ are confining quartic factors. Equal positive energies give compact zero-energy scalar trajectories, including zero physical moment on fixed-line motions. This is distinct from the original $ab$ recurrent torus; it is not a quantum reducing space or a constructed quasimode.

The complete spin-three spectator Hessian changes inertia from $(2+,5-)$ to $(3+,4-)$ over the torus phases. Its moving mixed-sign directions do not give a uniform invariant expanding bundle. The new shear Floquet calculation yields five elliptic pairs numerically; this stability statement is recorded as numerical evidence. The smooth persistence obstruction and the unclassified full spin-three cocycle remain explicit.

Derivation: [outgoing collar](../work/recurrent-torus-outgoing-collar.md), [spectator dynamics](../work/recurrent-torus-spectator-dynamics.md), and [persistence obstruction](../work/recurrent-torus-persistent-escape.md).

## SU(4) current module

The actual complete balanced coordinate field now has a self-adjoint flow generator and $C^2$ resolvent regularity. A sixteen-charge contraction identity controls its energy-filtered current by one physical position weight without an ordinary kinetic-energy assumption. The filtered base current has a locally Lipschitz orbit and therefore the required Dini modulus.

A separate arbitrary-resolvent-vector estimate controls every actual fast complement with both its weighted form norm and weighted Hilbert norm. It supplies the missing compact current comparison without promoting an eigenstate estimate to arbitrary vectors. The physical partition, nested projection and full child continua remain in this comparison.

The complete product positivity also closes. Bounded child point and finite-time averaging corrections preserve the common geometric principal part. They give a self-adjoint corrected current $A_{4,U}$ with $H_4\in C^1(A_{4,U})$ and the actual compact-error inequality

$$
f(H_4)i[H_4,A_{4,U}]f(H_4)
\ge c_Uf(H_4)^2+K_U,\qquad c_U>0,\quad K_U=K_U^*\text{ compact},
\tag{15}
$$

when the fixed energy neighborhood avoids the actual finite cluster threshold list. The $31$, $22$, $211$ and regular products retain their complete continua. Child compact errors are averaged before tensoring with the unbounded spectator.

Dini regularity of the base field does not automatically pass to this recursively corrected current. The remaining double-spectator cut-embedding intertwiner in the $211$ corner is a separate obligation. The nonthreshold LAP is therefore still conditional; threshold returns and a reduced estimate across a parent atom require further work as well. No complete SU(4) LAP is claimed in this batch.

Derivation: [complete current domain](../work/su4-complete-current-domain.md), [balanced flow regularity](../work/su4-balanced-flow-regularity.md), [resolvent current compression](../work/su4-resolvent-current-compression.md), [bounded current flux](../work/bounded-current-resolvent-flux.md), and [nonthreshold product current](../work/su4-nonthreshold-product-current.md).

## Point-rank source certificate

For the original physical Hamiltonian, a finite positive certificate now separates continuous source mass from all point contributions in a compact band without knowing their locations or spacings. Use the established all-angular point-rank bound $N_h\le CE^{180}$ and $n=N_h+1$ phase samples of the same complete source frame. The resulting positive Gram matrix has point contribution of rank at most $N_h$. Its eigenvalue tail beyond that rank, divided by $n$, is a lower bound for the continuous weighted source mass.

The actual compact-volume Gram has an explicit cosine-wave error. Subtracting the corresponding eigenvalue-tail allowance gives no false positive on a pure-point band. If the continuous source weight is nonzero, finite phase-polynomial independence makes eventual positive certification possible. A radius of order $E^{181}$ controls the stated absolute approximation error; it does not give a polynomial detection radius, since the actual positive rank tail can be much smaller. No rank-tail data have been evaluated, and the existing total-mass lower bound does not force that tail to be positive.

Both parities and all frame carriers remain. This original-Hamiltonian certificate is distinct from the prescribed-energy regular-reference optical test (4).

Derivation: [finite point-rank source certificate](../work/finite-point-rank-source-certificate.md).

## Continuation boundary

The global weighted LAP shortcut through child thresholds is now excluded at its proposed rate; the prepared spectral observation supplies a valid quantitative replacement on its actual range. The original incoming row has an exact energy synthesis, and the unchanged packet has a nonzero exact local stationary current. Their identification with the global spectral diagonal and the required mixed incoming lower bound remain the binary target.

The compact-core source has reached logarithmic coherent times with its original error. Central reinjection occurs on a parametrically later scale, while the anisotropic action excludes a fast classical escape route. Neither result decides the much longer quantum histories or a radiation coefficient. The quartic route now includes a fixed-collar transfer and another exact trapped scalar subsystem; its full quantum spectral type remains open.

The exact all-rank point-spectrum assertion remains the research objective. These results are progress toward its analytic and dynamical prerequisites, not a substitute for an unbounded sequence of true eigenvalues or a boundedness theorem at one rank. Owner's requested pause follows completion and synchronization of this batch.

## Record and validation

The new exact spectator coefficient and shear Floquet calculations have two scripts and their saved outputs. The analytic and numerical conclusions are distinguished above. All delegated artifacts are complete and frozen. All 30 changed artifacts passed publication source checks: 26 Markdown documents, two Python sources and two saved outputs. The checks cover local links and anchors, equation tags and environments, display delimiters, control characters, whitespace, final newlines and Python syntax. The scoped Git whitespace check also passed. Final summary edits were checked separately with every other artifact hash held fixed.

No unchanged numerical certificate was rerun. These checks do not constitute independent mathematical review. The original assertion remains unresolved. This batch completes the research work preceding Owner's requested pause; synchronization and the final agent-state check close that request.
