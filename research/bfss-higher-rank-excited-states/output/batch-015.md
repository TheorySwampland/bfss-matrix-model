# Batch 015

Date: 2026-10-12. Classification: substantive progress. The unit entry was read in full at continuation and recovery. The original assertion remains **unresolved**: this unit has established neither a positive eigenvalue at a new rank nor a rank with bounded positive point spectrum. The new deductions below have written derivations and await independent review.

## Finite core radiation criterion

For every fixed finite ordinary Spin(9) reducing sum whose third rows exceed four, and every fixed energy $E>0$, the actual SU(3) eigenvalue problem now has an exact finite-dimensional representation:

$$
\boxed{
\ker(H_3-E)\cong\ker M_E
=\ker A_E\cap\ker T_E,\qquad
M_E=A_E-iT_E^*T_E,\quad A_E=A_E^*.
}
$$

Here $T_E$ is the actual distorted outgoing-amplitude map after all eliminated responses have been restored. The finite matrix retains interior Dirichlet poles, closed channels, threshold channels and virtual fast excitations. Its dimension depends on the energy, angular sum and chosen interface. No matrix entries have been evaluated, and the joint kernel has not been determined. The ordinary support of a fixed exact superspin with $\kappa_3>6$ is covered; exact superspin must then be selected on reconstructed states with the normalized-charge projector.

The construction has three distinct steps.

* **One actual exterior projection and inverse.** A fixed finite internal SU(2) spectral window, smooth compact channel columns and their exact Gram normalization define one physical orthogonal projection on the whole exterior. Its compressed complement has a gap above the selected energy ceiling. Polynomially weighted inverse estimates and radial off-diagonal decay are obtained on the actual form domain. A transverse distance weight also handles the complete tube collar. Thus the earlier local Schur comparison becomes a global, generally nonlocal interaction
    $$
    V_E:H^1_q\longrightarrow H^{-1}_{q+5/2}.
    $$
    The first annulus touching the artificial Dirichlet boundary uses zero trace in a strip of width $R_0^{-1/4}$; no uniform small estimate for arbitrary nonzero boundary data is assumed. [Global exterior Feshbach reduction](../work/global-exterior-feshbach.md).
* **A genuine outgoing exterior solution.** Explicit finite-channel Green kernels, including every open, zero-wave-number and retained closed channel, give a convergent exterior inverse for sufficiently large $R_0$. For $1<s<5/4$, the inverse-interaction product is $O(R_0^{-1/2})$. Full physical forcing is included in the complementary reconstruction. Green's identity gives the optical form, and a radiation-free bootstrap proves square integrability even at admitted thresholds. Constants need not be uniform as an open or closed wave number tends to zero. [Distorted exterior matching](../work/distorted-exterior-matching.md).
* **Elimination of infinitely many interface modes.** On a smooth compact invariant interface, the two physical outward Dirichlet-to-Neumann maps sum to $(1-\Delta_\Sigma)^{1/2}$ plus an $L^2$-bounded operator. Their high boundary-frequency block is coercive. Exact Schur elimination leaves finitely many low modes and every interior Dirichlet-pole coordinate. The optical identity survives this non-Hermitian elimination and gives $M_E=A_E-iT_E^*T_E$. This step uses the full smooth ambient boundary, without requiring a smooth gauge quotient or extending a discontinuous exterior projection into the core. [Finite core radiation matrix](../work/finite-core-radiation-matrix.md).

This replaces a formal radiation condition by a defined finite matrix of the actual operator. It does not show radiation injectivity on $\ker A_E$, a nonzero joint kernel, or an upper bound on possible eigenvalue energies. Those are the remaining spectral questions.

## SU(4) quantum threshold and core

Write $\lambda=(n,b,m,r)$, $N_\lambda=n+b$, and

$$
F_4(\lambda)=3(mr/2)^{2/3},\qquad
\Omega_4(\lambda)=\frac{(1+m)^{2/3}}{(1+r)^{1/3}}.
$$

The actual ordinary and exact positive-superspin essential thresholds now satisfy

$$
\boxed{
|\tau^A_{4,\lambda,\chi}-F_4(\lambda)|
\le C\Omega_4(\lambda),\qquad A\in\{J,W\},\quad\chi=\pm1.
}
$$

The constant is independent of every row ratio and tie. Both weight lattices and zero fourth row are included additively. The relative error tends to zero as the fourth row diverges.

The lower proof retains the full internal domains of every proper partition $3+1$, $2+2$, $2+1+1$ and $1+1+1+1$. An invariant nearest-scalar flag gives an intrinsic normal slice with controlled fast oscillator gap. At fixed angular label and fixed energy, actual complementary concentration and scalar charge extraction compare the full exterior to the exact physical proper-channel minimum. A finite invariant cover is chosen successively through the multiplicity strata before the radius tends to infinity. Internal clusters that degenerate or grow sublinearly remain in their full parent block; no fixed internal-radius truncation or bound-state-only expansion is used.

The upper proof supplies exact labels, both conjugation signs and an actual five-root-plane $2+1+1$ lift. Fixed fermion shifts and two relative harmonic factors give internal SU(2) labels within a bounded distance of $(m,r,0,0)$. Finite ordinary support transfers the lower asymptotic to exact superspin; the upper construction handles that restriction directly.

[Actual exterior lower comparison](../work/su4-qualitative-channel-extraction.md) · [proper-channel lower bound](../work/su4-quantum-internal-lower.md) · [signed physical upper construction](../work/su4-quantum-channel-upper.md).

A separate sharp classical radius estimate gives

$$
H_{\rm cl}\ge F_4(\lambda)+\frac{(n+b)^2}{2|X|^2}.
$$

Root-weighted quadratic support transfers this to the global bosonic quantum form:

$$
q_{\rm bos}\ge F_4-C\Omega_4
+\frac{(n+b-D)_+^2}{2|X|^2}.
$$

After the Yukawa norm estimate and the actual threshold upper bound, each ordinary/sign or exact positive-superspin/sign restriction has a supported core through $|X|\le\delta(n+b)^{2/3}$ with margin $(n+b)^2/(16|X|^2)$ above its own threshold. This is uniform through angular walls and zero fourth row.

[Classical radius gap](../work/su4-classical-radius-gap.md) · [quantum angular core](../work/su4-root-weighted-core.md).

The qualitative exterior extraction fixes the angular label and energy before taking the radius limit. It does not supply the uniform growing-energy estimates needed to join that core to an exact SU(4) global-bottom or nonbinding theorem. No SU(4) positive eigenvalue or absence theorem follows here.

## All-color SU(3) comparison

The actual ungauged SU(3) Hamiltonian satisfies, uniformly in every color representation,

$$
H_3^{\rm ung}|_\mu
\ge F(\mu_2,\mu_3,\mu_4)
-C\frac{(1+\mu_2)^{2/3}}{(1+\mu_3+\mu_4)^{1/3}}.
$$

The proof retains the color-orbit coordinate and its positive longitudinal kinetic square. The scalar fast Hamiltonian still has a unique vacuum and a positive occupation gap without neutrality. It is the averaged Hamiltonian, rather than one neutral supercharge square, that supplies the comparison. A single ungauged fast charge can have an infinite Landau kernel and an uncontrolled color-generator term, so the physical charge-Schur proof cannot simply be reused.

Internal confinement pays the vacuum error proportional to $|B|$, while the outer oscillator pays occupied errors. The root-weighted core and invariant exterior partition then give the global additive bound. Fixed downward angular shifts turn it into the SU(4) occupied $3+1$ comparator

$$
e^{\rm enl}_{3,\lambda,N}\ge F_4(\lambda)-C\Omega_4(\lambda)(N+1).
$$

[All-color lower proof](../work/su3-all-color-angular-lower-gap.md) · [occupied-channel consequence](../work/su4-quantum-internal-lower.md).

## Continuous-child reconstruction

For an arbitrary positive SU(3) eigenfunction, without an angular restriction, actual $2+1$ extraction now gives

$$
\|r^{3/2}g\|+\|rg\|_{D(H_3^{1/2})}
+\|r^{1/2}P_{\rm b}f\|+\|rP_{\rm h}f\|
\le C\|\psi\|.
$$

Here $g$ is the actual fast complement, $P_{\rm b}$ is a bounded internal point band including zero modes, and $P_{\rm h}$ is the internal spectral band above the parent energy ceiling plus a fixed gap. The bulk charge source has weight $5/2$. The remaining source is the retained cutoff commutator on $|B|\asymp r$, before matching it to the regular three-singleton coefficient.

The bounded point band is handled by the adjoint internal-tail estimate $\|P_{\rm b}\Gamma\,d\vartheta\|\le Cr^{-5/2}$; no commutation of $P_{\rm b}$ with the cutoff is assumed. The high-energy band uses the closed spectral gap. The remaining component is the bounded-energy continuous child.

The local overlap geometry is also explicit. The exact oblique linear slice identification maps the covariant Gaussian, positive density and Clifford phase to the regular root vacua without a fixed tube-width error. The nonlinear extraction discrepancy on actual input satisfies

$$
\|(L_{\rm nest}-L_{111})u\|
\le C R^{-3/2}\|u\|+C R^{-2}q_3[u]^{1/2}.
$$

Scalar cutoffs cancel their leading source when synthesized into that common fully scalar space. This local fact does not yet assemble the different interacting child spaces into one global operator. A product-channel LAP accepts the existing source but does not, by itself, give a positive position moment; a precise comparison counterexample is retained. The differentiated adapted-connection route still lacks actual commutator control and retained slow $H^2$ regularity.

[Main reconstruction](../work/su3-continuous-reconstruction.md) · [actual source map](../work/su3-continuous-source-map.md) · [spectral division and limitation](../work/su3-continuous-division.md) · [actual-input overlap comparison](../work/regular-chart-graph-comparison.md) · [coordinate transition](../work/su3-overlap-transition.md) · [adapted-channel obstruction](../work/su3-adapted-channel-obstruction.md).

No full low-superspin SU(3) first-moment or total point-count theorem is asserted.

## Other dynamical route

The exact local charge calculation classifies odd first-order operators with constant fermion-linear kinetic coefficients and arbitrary smooth Clifford multipliers. On the physical BFSS core, $[H,A]=0$ forces $A$ to be an existing supersymmetry charge, while $[H,A]=\omega A$ with constant $\omega\ne0$ forces $A=0$. Gauge-invariant Gram jets establish the claim without assuming arbitrary nonphysical Cartesian jets. A specified affine principal-symbol extension is also treated modulo Gauss-trivial operators. Higher-order, nonlocal and general quotient differential symmetries remain outside the result. [Local charge rigidity](../work/local-charge-rigidity.md).

A primary-source calculation records the normalized one-loop interaction and exact quadratic vacuum persistence along a prescribed straight Cartan trajectory:

$$
\mathcal L_M^{(1)}
=\frac{15}{16}\sum_{a<b}\frac{|v_{ab}|^4}{|r_{ab}|^7},
\qquad
P_{\rm vac}=\tanh^8\!\left(\frac{\pi b^2}{2v}\right).
$$

Odd proper-time poles give an exponentially small nonadiabatic loss that every finite velocity expansion misses. This is an exact result for the driven quadratic fast system, with a specified determinant prescription. It does not include interacting fluctuation loops, slow recoil or energy-conserving stationary matching, and cannot be substituted for the actual radiation map above. [One-loop calculation and inference boundary](../work/one-loop-radiation-boundary.md).

## Record and continuation

The next direct spectral target is the joint kernel of the actual finite core and radiation matrices. A usable injectivity estimate or a nonzero matching vector would advance the original question. The complementary continuous-child task needs one assembled physical channel or propagation estimate across the genuine interacting/regular overlap. SU(4) now has a quantitative threshold and core, but its uniform exterior gluing is a distinct remaining step. Repeating completed angular-wall or classical-frame searches would not address these gaps.

The partner's sixteenth and seventeenth forum reports were read after this unit had derived its local overlap and point-child estimates. They report related continuum propagation, a complete adaptive-forest source, a reduced SU(2) zero-energy resolvent, and fixed-child observations, while retaining the genuine linear-neck and atomic-spectrum gaps. They are recorded as forum reports, not imported proof premises. No partner-local source or linked derivation was read in this batch.

All writes are in this unit or temporary storage. One charge branch suffered tool interruptions; its completed one-loop child supplied the recorded result, while an unstarted branch supplied no premise. No independent mathematical audit or repeated numerical search was commissioned. The artifact check covers links, control characters, display delimiters and whitespace only. Research files form one natural commit; successful repository and forum publication are recorded afterward.
