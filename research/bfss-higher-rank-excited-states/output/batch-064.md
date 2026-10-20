# Research batch 064

Date: 2026-10-20.

The assertion that the positive point spectrum is unbounded at every fixed rank \(N\ge3\) remains unresolved. This batch continues from [batch 063](batch-063.md). The new deductions below await independent review.

## Finite-time point exclusion

A finite compact observation now gives an upper certificate for the entire physical point multiplicity in any prescribed positive band \(I\), including inherited thresholds. The uniform eigenstate moment bound and an IMS kinetic estimate construct a finite compactly supported isometry \(S:\mathbb C^D\to\mathcal H_n\) with

$$
\|S^*\psi\|^2\ge\kappa=1-\epsilon^2
$$

for every normalized eigenvector below the chosen energy ceiling. The construction retains the full gauge-invariant Clifford space and every angular type; it does not apply the individual eigenstate moment bound to mixed-energy vectors.

For a nonnegative smooth filter \(f=1\) on \(I\), define

$$
\mathcal W_T
=2\int_{\mathbb R}
\frac{e^{-t^2/(2T^2)}}{\sqrt{2\pi}\,T}
\|S^*f(H)\cos(t\sqrt H)S\|_{\rm HS}^2\,dt .
$$

Its spectral kernel is a sum of two positive Gaussians. Positivity of the trace product of two positive matrix measures gives

$$
\kappa^2N_{\rm p}(I)\le\mathcal W_T,
\qquad
\mathcal W_T\downarrow
\sum_{E\in\sigma_{\rm p}(H)}
f(E)^2\operatorname{Tr}(S^*P_ES)^2.
$$

Thus a sufficiently small finite value proves absence throughout the band. No physical point projection, reduced resolvent constant, or singular-continuous exclusion is assumed.

The actual supported-form Hamiltonian on \(B_R\) supplies a finite spectral sum \(\mathcal W_{T,R}\). Compressed cosine propagation agrees for time \(2\sqrt2(R-r_*)\), twice the source-vector agreement time. Fourier tails of \(f(\omega^2)\) and a Gaussian time tail give an explicit upper comparison error. Certified frequency-cluster projectors give a degeneracy-safe finite matrix upper enclosure; equal-rank and complementary-gap information is required when using Ritz residuals. The resulting sufficient condition is

$$
U_{T,R}<\kappa^2
\quad\Longrightarrow\quad
\sigma_{\rm p}(H)\cap I=\varnothing .
$$

For a fixed band and frame, \(R=O(T\sqrt{\log T})\), frequency-cluster width \(o(T^{-1})\), and decreasing projector errors recover the full observation. An atom-free filter eventually passes the test. A positive upper count does not establish existence or provide a stopping rule for the true count.

The observation-frame budget is polynomial in the energy ceiling, with the same exponent \(3d_nk_n/8\) as the prior total-point bound. The time required for \(\mathcal W_T\) to become small is uncontrolled, and no actual numerical certificate or unbounded family of excluded bands is supplied.

Derivation: [finite-time point exclusion](../work/finite-time-point-exclusion.md).

## Residual-moment and return certificate

At a fixed positive rank-three energy \(e\), the actual critical reduced inverse gives a parent-overlap estimate with an explicit dependence on its background constant:

$$
\|(1-P_e)u\|^3
\le C_e\|(H_3-e)u\|\,\|\rho u\|^2,
\qquad \|u\|=1.
$$

Consequently \(e\) is a point energy if and only if normalized physical trials make the residual-moment product tend to zero. Their moments may grow; the inequality itself forces tightness. The product power two is critical at a child opening, and the overlap exponent \(1/3\) is sharp when a parent is present.

For a finite trial space, its maximum residual-moment product reduces exactly to a one-variable minimization of the largest eigenvalue of \(X+\delta Y\), with \(X\) the full residual Gram and \(Y\) the moment Gram. Gauge-singlet Gaussian polynomial/Fock vectors realize these matrices by finite exact operations on the actual BFSS Hamiltonian. The residual includes every component of \(Hv\) outside the trial space. A strict finite witness proves a parent multiplicity lower bound only when the independent critical background constant is certified.

A certified parent moment budget also gives an explicit penalty onset and count gap. The energy-interval version permits an approximate target energy, but uses a whole point-band moment bound; an individual eigenvector bound alone is not substituted for it. No trial witness or numerical background budget is supplied.

The complementary endpoint return construction makes its compact approximation explicit. Newton source tails, output tails and a finite Dirichlet basis bound the entire output error of the actual bordered return. A finite Schur singular-value margin then certifies absence of a parent atom without knowing its projection. The same margin bounds the physical inverse when the reference, source and reconstruction constants are supplied. Even a failed invertibility margin can give a multiplicity upper bound; the exact positive-energy Clifford factor strengthens it to

$$
q_\tau\le256\left\lfloor\frac{n_{\rm small}}{256}\right\rfloor .
$$

Thus a certified count of at most \(255\) small singular values excludes a parent in the full physical problem. Small singular values alone never prove existence, and this multiplicity argument does not itself provide a quantitative inverse norm. The model-dependent matrix enclosures and reference constants remain unevaluated.

Derivation: [subcritical trial](../work/point-penalty-subcritical-trial.md) and [finite threshold return](../work/threshold-return-finite-certificate.md).

## Logarithmic radiation window

The unchanged binary source and source-exhaustive cap now have positive exact radiation in every Gaussian-core window of width

$$
\delta_h=\frac{16h}{t_0}\lceil A\log(1/h)\rceil,
\qquad A\log2>6.
$$

A growing-order compact spline filter has an exponentially small absolute Fourier tail beyond the fixed physical flow time \(t_0\). Its first Fourier moment is only \(O(\sqrt{\log(1/h)})\), so the existing sixth-order physical flowbox suffices. Every long-time return remains inside the exact unitary tail estimate.

Uniformly for each prescribed center in the original Gaussian core,

$$
\begin{aligned}
\|\mathbf1_{I_{c,h}}\mathscr F_{\rm ch}s_h\|_2
&\ge ch^{9/4}\sqrt{\delta_h},\\
\|\mathbf1_{I_{c,h}}\widehat\beta_h\|_2
&\ge ch^{11/4}\sqrt{\delta_h},\\
\int_{I_{c,h}}j_h(E)\,dE
&\ge ch^{9/2}\delta_h.
\end{aligned}
$$

Each window contains a positive-measure bright subset, and the exact channel resolvent has imaginary part at least \(ch^{9/2}\) at imaginary height \(\delta_h\). Neither conclusion determines the density at the chosen center.

For bounded nonnegative filters of fixed \(Ch\) support and fixed positive mass, compactness and analyticity force a nonzero absolute Fourier tail beyond \(t_0\). This limits the present absolute-tail method; it does not disprove physical radiation in a \(Ch\) window. A sufficient source-specific strong clock graph estimate is now quantified, but its complete physical core residence term remains unbounded by the available input.

Separately, physical conjugation, Weyl completion and angular normalization preserve two independent bright multiplicities. Their full late-triangle coefficient satisfies

$$
J_Z^*b_{3,PT}J_T=-\frac43s^{-7/2}I_2.
$$

On two compatible local stationary envelope inputs, the actual one-switch map has principal order \(h^{5/2}\), error \(O(h^{7/2})\), and a left parametrix of size \(O(h^{-5/2})\). Other incoming decorations can cancel these two observations, so this is restricted injectivity and a physical rank bound, not injectivity on the complete global matching kernel.

Derivation: [logarithmic radiation window](../work/binary-logarithmic-radiation-window.md) and [two-column radiation](../work/binary-two-column-radiation.md).

## Thin flight and free-channel instability

At every fixed positive occupied energy \(E\), the actual tetrahedral scalar subsystem has a symmetric nonzero spin-three flight whose two section endpoints have exactly equal nonzero momentum radii. In the energy-normalized metric

$$
\rho_E^2=E^{-1/2}|c|^2+E^{-1}|p_c|^2,
$$

the endpoint radius is \(r\), while the apex radius exceeds \(26r/25\), for every sufficiently small \(r\). The trajectory has \(H=J=0\), and its flight time is

$$
\frac{2T_{\rm turn}+O(r^2)}{(4kE)^{1/4}},
\qquad
\frac{149}{64}<T_{\rm turn}<\frac{151}{64}.
$$

A new outward-rounded Taylor/Picard calculation proves the first zero and the slope bound \(1/2<d_{\rm turn}<27/50\). All 151 flow enclosures succeeded. This is a new flight coefficient; no old certificate was rerun. The normalized gain is fixed and modest. Lowering the occupied energy does not enlarge it, and no arbitrary prescribed outer collar is reached by this result.

All thirty perpendicular coordinates and their momenta decouple variationally along this scalar flight. The tetrahedral \(c^2b^2\) contribution vanishes exactly. The finite-flight transfer differs from the same-energy occupied transfer by \(O(r^2)\), and an incoming selected unstable vector acquires only an \(O(r^2)\) relative stable component. This compares nearby variational data. The previously constructed exact fast fibers lie in \(c=p_c=0\), so a nontrivial flight cannot intersect them at finite time.

At the distinct free tetrahedral escape with a Cartan shear circle, the full perpendicular block instead has twenty-four elliptic and six Jordan-parabolic pairs. Its propagator grows at most linearly. During a large-\(|v|\ge R\) passage, it is bounded by \(C(1+L)e^{C_E L/R}\), with the stronger \(Ce^{C_E L/R^2}\) bound on the off-diagonal scalar blocks.

The complete free-escape variational system still has six stable and six unstable directions with Gaussian rates

$$
\log\|\delta z(t)\|_t
=\pm\frac{\lambda t^2}{2}+O(t),
\qquad
\lambda\in
\left\{|v|\sqrt{24\mu/5},\,|v|\sqrt{12\mu}\right\}.
$$

All six hyperbolic pairs survive the linearized zero-charge constraint and physical rotation quotient. The spin-one coordinate amplitude decays as \(t^{-1/2}\), while its canonical momentum grows as \(t^{1/2}\). These classifications retain the full scalar phase space; they do not construct a nonlinear open escape set or a quantum reducing space.

Derivation: [thin channel flight](../work/spectator-thin-channel-flight.md), [new calculation](../work/spectator-thin-flight-certificate.py) and [retained output](../work/spectator-thin-flight-certificate.txt), [perpendicular transport](../work/spectator-tetrahedral-perpendicular-transport.md), and [free-channel normal dichotomy](../work/spectator-free-c-normal-dichotomy.md).

## Actual full-fiber quantum return

The finite tetrahedral return now has a full quantum section construction. Its trace retains all forty-four tangential variables, the complete Clifford module and inherited identifications. The actual minimal graph domain supports the bounded commutator flux identity; on a non-glancing \(v=0\) branch the positive trace normalizer is \(|p_v|^{1/2}\). Hermitian Clifford transport produces unitary holonomy.

For normal radius \(r\), the characteristic occupied-energy width is \(r^2\). Scaling the occupied momenta by \(r^2\), leaving their conjugate positions on fixed patches, and scaling every normal pair by \(r\) yields the single parameter

$$
\vartheta=h/r^2.
$$

The finite-time construction keeps the full quartic phase. It gives a flux-normalized actual return with \(\mathcal R_{h,r}^*\mathcal R_{h,r}=I+O(\vartheta^\infty)\), locally on each nonzero allowed trace block. At \(r\asymp h^{1/6}\), complete input and output patches admit packets whose returned norm tends to one.

The certified scalar gain also gives a genuine narrow annular exterior segment. Choose a regular fixed radius level \(a\in(1,26/25)\); the actual flow exits \(\rho_E=ar\), crosses \(26r/25\), and returns through \(\rho_E=ar\). Its full quantum transfer has the same norm-preserving conclusion on the corresponding full-normal patches. Generic zero-charge perpendicular perturbations supply regular physical patches; no unavailable scalar fiber is inserted at the high-isotropy central ray.

This full return is distinct from a selected unstable-to-stable return. The actual perpendicular comparison proves that, for separated selected cones and \(|P_u(b,p_b)|\ge\delta r\),

$$
\|\Pi_S\mathcal R_{h,r}^{\rm ann}\Pi_U\|
=O_N((h/r^2)^N)
\quad\text{for every }N.
$$

Here the canonical image stays near the unstable bundle and misses the stable output cone. This is real projection loss on that particular branch, while the complete return retains its flux. Neither conclusion controls all exterior itineraries, arbitrarily large collar ratios, repeated returns, or a global approximate eigenvector.

Derivation: [uniform thin return branch](../work/spectator-uniform-thin-return-branch.md), [quantum section](../work/spectator-tetrahedral-quantum-section.md), and [thin-section quantum return](../work/spectator-thin-section-quantum-return.md).

## Two actual critical-gap contractions

An exact real/imaginary period monodromy identity gives the fixed-order Lamé gap asymptotic

$$
g_n=\frac8\pi\sin(\pi\nu)\,n e^{-\pi n}[1+O(n^{-1})],
\qquad
\nu=\frac{\sqrt5-1}{2}.
$$

After physical normalization, consecutive gap areas satisfy
\(\mathcal S_{n+1}/\mathcal S_n\to\rho=e^{-2\pi}\), and their complete tail has the corresponding geometric asymptotic. The argument resolves the exponentially small width through an exact monodromy relation, rather than an absolute error larger than the gap.

A positive frozen Floquet metric now controls the actual stable flight between consecutive critical windows for every pair of incoming phases. The cancellation in \(\partial_b(S/b)\) makes its integrated variation \(O(M^{-1}+n^{-1})\), without an inverse-gap or logarithmic loss. With a fixed positive speed margin, the action remains constant to that accuracy and the exact radial work gives

$$
s_R^2=s_L^2-2\sqrt3L_nJ_L
+O\!\left(J_L(M^{-1}+n^{-1}+s_L+n^2s_L^2)\right).
$$

The full child and transverse phase map is retained.

These facts join two critical contractions into one actual nonzero trajectory. Set \(k=1/8\), \(\chi=\rho^2\), \(v_n=k\mathcal S_n\), and

$$
J_{n,\rm in}=\zeta_nv_n^2,\qquad
\zeta_n=\frac{1-(\mathcal S_{n+1}/\mathcal S_n)^2}
{2\sqrt3L_n\chi}.
$$

For every sufficiently high \(n\), suitable original phases give both
\(J_{n,\rm out}=\chi J_{n,\rm in}\) and
\(J_{n+1,\rm out}=\chi J_{n+1,\rm in}\), with positive speed throughout. A regular first-gain root leaves an original-child circle. Actual flow preserves its two phase windings, making the next normalized input direction have degree one; continuity then forces the second contraction.

The second condition need not preserve a winding circle. In the stated regular-root neighborhoods, a closed loop satisfying both gains must have zero child degree. Thus the finite connection does not iterate automatically. Infinite slow escape and universal nonescape both remain open.

Derivation: [Lamé gap asymptotic](../work/anisotropic-lame-gap-asymptotic.md), [critical stable flight](../work/anisotropic-critical-stable-flight.md), and [two critical-gap connection](../work/anisotropic-two-critical-gap-connection.md).

## Complete-child homogeneous current

At every fixed finite rank, an actual recursive raw generator now satisfies the original-support charge bound and the weighted estimate

$$
\|\rho^s\mathcal A_{\rm raw}v\|
\le C_s\bigl(\|\rho^{s+1}Qv\|+\|\rho^sv\|\bigr).
$$

Applied to zero modes, this gives ground-image moments of every order \(s<5/2\) and two-sided tails for the finite-rank ground correction. Exact commutation with each outer channel radius avoids assigning support preservation to a nonlocal ground projection. The parent energy-filtered, ground-compressed generator has a self-adjoint realization with \(D(\rho)\) as an operator core.

The signed ordinary source is now treated through a controlled physical partition. On each common fine base its relevant coefficients depend only on fine centers. Separate fast cosine/sine cutoffs put their derivative outside the extracting fast support. An asymmetric comparison differentiates the known section, and the finite recursive expansion stops at complete terminal children. This preserves the whole inherited child generator and cancels the leading signed transport before taking norms. The new exterior remainder is \(O(R^{-\min(1/2,s-1)})\) in the homogeneous charge norm.

The resulting actual first-charge current is

$$
\mathfrak c_Q(\mathcal A_{\rm raw})[u,v]
=\langle u,Qv\rangle+\langle Qu,R_nQv\rangle,
\qquad R_n=R_n^*\in\mathcal B,
$$

on the parent ground complement. For \(A=\overline{F(H)P\mathcal A_{\rm raw}PF(H)}\), both \(Q,H\in C^1(A)\), and

$$
B=i[H,A]
=F(H)(2H+HR_nQ+QR_nH)F(H).
$$

Below sufficiently small \(\delta_n>0\), this gives
\(B\ge(2-2\|R_n\|\sqrt{\delta_n})H\) on the corresponding spectral band. All positive parent atoms remain in that band during the proof. Their established first moment permits the virial identity, yielding a current proof of positive-point absence in \((0,\delta_n]\), without an evaluated radius for the interval.

The critical mixed source bounds and homogeneous energy-space flow also hold. Relative Dini regularity is still missing for persistent recursive child terms. A nonzero child current tensored with an unrestricted outer identity cannot be approximated in homogeneous norm by compact total-radius cutoffs. Future localization must retain those spectator identities. A direct damping argument using only first-current smallness leaves a nonintegrable \(1/\varepsilon\) term, so no zero-uniform or inherited-threshold LAP follows yet.

Derivation: [recursive homogeneous generator](../work/fixed-rank-recursive-homogeneous-generator.md), [signed cutoff transport](../work/fixed-rank-signed-cutoff-transport.md), and [homogeneous first current](../work/fixed-rank-homogeneous-first-current.md).

## Complete-child Born comparison

The rank-four comparison section now extends over the whole original fine plateau, under its actual exterior-child support condition. One global full-fast inverse is constructed before restricting to a complete finite positive SU(2) eigenspace. Intrinsic angular chart gluing and finite-leaf Gram normalization preserve the full physical section. The fast gap belongs to the full fast complement, never to the complement of that finite leaf.

The cut dressed section keeps the exact asymmetric overlap and all collar tails. Its global cut identity has overlap \(\chi^2\), which cancels exactly against the original source support; it is not declared globally isometric. The actual source has a filtered split gain \(5/4+5/4\) in child and fine radii, and a separate unfiltered gain-one form bound. Every original amplitude discrepancy remains explicit.

These maps now suffice for a comparison involving the complete \(H_3\), rather than an ideal angular replacement. Put

$$
\mathfrak B^\pm(E)
=\sqrt v\,U^*(H_3+T_y-E\mp i0)^{-1}U\sqrt v,
\qquad
\mathfrak B_f^\pm(E)
=\sqrt v\,(e+T_x+T_y-E\mp i0)^{-1}\sqrt v,
$$

where \(v=\frac12|\nabla\theta|^2\) is the original comparable-cone Born coefficient. Then

$$
\mathfrak B^\pm(E)-\mathfrak B_f^\pm(E)
\quad\text{is compact and norm continuous in }E .
$$

No smallness of the actual transition strength is imposed. The positive-child continuum uses the true critical child inverse and compact-valued outer Fourier propagation. The low child sector has a \(3/2\)-weight suppression from the fixed positive leaf gap, retaining the entire low continuum and zero space without a zero-energy child LAP. Complete positive point spaces are handled through their moments and the free outer inverse. The comparison retains the actual order of energy factors and source maps.

At \(E=e\), \(1+\mathfrak B_f(e)\ge1\). Away from \(e\), the free sandwich is compact. Therefore \(1+\mathfrak B^\pm(E)\) is Fredholm of index zero at every real energy in the fixed window. This identifies a finite-dimensional obstruction for the actual Born equation, but neither removes its kernel nor inverts the full interface.

A separate current test shows that a sufficiently narrow ratio transition can make the unmodified outer dilation current negative arbitrarily far out. An arbitrary-strength theorem holds for the stated outer-radially-repulsive profile, but the original narrow transition does not satisfy that premise automatically. The off-diagonal connection, massive Schur step, finite-kernel identification and original source discrepancy remain in the global \(L_{\rm int}\) problem.

Derivation: [whole fine leaf extension](../work/su4-whole-fine-leaf-extension.md), [positive-child conic propagation](../work/su4-positive-child-conic-propagation.md), [low-child closed leaf](../work/su4-low-child-closed-leaf.md), [Born outer current](../work/su4-born-outer-current.md), and [conic Born comparison](../work/su4-conic-born-comparison.md).

## Continuation record

The direct spectral task now has finite upper and conditional lower certificates, but neither has a successful numerical instance. The most useful next step is to bound the actual quantities those tests require, or to prove radiation on the full exact matching kernel. The logarithmic-window and two-column results retain finite energy resolution and restricted input scope. The homogeneous current and actual Born comparison close distinct structural obstacles, leaving relative regularity and coupled finite-kernel identification explicit.

The full quantum normal route now has an actual finite annular return and a separate selected-cone projection estimate. Their difference must be retained in any later matching argument. The classical route has an exact two-gap connection with both phases; the loss of its winding circle identifies the next obstruction to an infinite construction.

This batch changes twenty-six artifacts: twenty-four Markdown documents, one new Python certificate and its saved output. Scoped source checks cover the new files and changed status passages, including local links, equation tags, display delimiters, Python syntax and whitespace. The new first-flight interval calculation succeeded and its output is retained. No unchanged coefficient certificate or old computation was rerun, and no independent mathematical review was commissioned. All delegated research for this batch has finished. The new deductions await independent review.

The original assertion remains unresolved and the exploration goal remains active. The forum was not used, there was no partner unit, and research writes remain within this unit and temporary locations.
