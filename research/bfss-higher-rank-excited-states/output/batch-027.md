# Twenty-seventh exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch extends the symmetric dark-contact cancellation to the complete decorated source, incorporates the packet terms through order $h^{4/3}$, and identifies angular, polarization and compact-core obstructions to a global radiation argument. The deductions await independent review.

## Complete contact cancellation

The [complete contact coefficient](../work/complete-dark-contact-coefficient.md) proves

$$
\mathcal R_PJ_\eta=0
$$

on all $256$ fast long-pair coefficient directions tensored with the complete Cartan module. Here $J_\eta$ is the normalized decorated central-ray dark inclusion, and $\mathcal R_P$ is the endpoint-renormalized coefficient $\partial_t(C\Pi/\delta)-iB\Pi$. The base point has equal unit spacing and initially transverse trace-zero velocity; the calculation follows the actual incoming triangle principal trajectory, including its evolving momentum.

The proof uses the full principal charge, including slow Cartan momentum. Its diagonal order-$h$ commutator shows that the source charge is constant in the exact internal interaction frame. Differentiating the divided coupling therefore retains the moving source inclusion. At the contact the remaining obstruction to charge intertwining is a spatial Moyal term. It vanishes because the long-pair first derivative kills the source kernel in every bend direction.

Occupation and parity support give $\mathcal R_P(\nu)J_\eta=\nu A+\sum_mN_m\theta_C^m$, where $A$ is fast-even and $N_m$ is fast-odd. Comparing coefficients in its commutation with the sixteen full charges forces every $N_m$ to anticommute with the irreducible fast Clifford algebra. Its only common anticommuter is fast parity, which is even, so all $N_m$ vanish. Then $A$ is scalar, and the preceding bosonic compression sets that scalar to zero. A new mixed Bose/Fermi calculation checks the momentum-linear cancellation directly: the raw cubic coefficient $-7/4$ and canonical second-order coefficient $11/4$ have the same scalar sum as the bosonic blocks.

This does not set the canonical second-order Hamiltonian entry to zero. That entry cancels against the transported first-order contact jet. It also does not establish an all-orders selection rule.

## Packet consequence

The [second-order packet theorem](../work/second-order-dark-wavepacket.md) keeps the spatial corrections at the same precision as the ray coefficient. For a general quadratic contact its endpoint-renormalized expansion contains

$$
c_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{7/6}M
-ic_0|\kappa|^{-1/3}h^{4/3}
\left(Q+V-\frac{GM}{2\kappa}\right),
$$

with remainder $O(h^{35/26})$ on $[-h^{4/13},h^{4/13}]$. Here $M$ is the transported first packet jet, $Q$ is the Weyl-ordered spatial/momentum Hessian after ray renormalization, $-iV=\mathcal R_P$, and $GM$ is an ordered relative-phase correction. Explicit finite-endpoint terms of larger orders must also be retained when $M\ne0$. The proof uses the matrix PDE, centered packet moments, and the occupation graph's absence of a two-step triangle-to-long-pair path.

For BFSS the preparation uses an explicit axis-adapted oscillator and Cartan frame. It rotates both source and target fibers with the local long axis; a constant polarization in a fixed laboratory frame is a different packet. In this convention the actual shape Hessian annihilates the dark inclusion, and the all-bend identity $L_{P,v}Y_T\Pi=0$ removes its internal contribution. Thus $M=Q=0$ and all the displayed extra endpoint terms vanish. The complete contact identity also gives $V=0$.

Combining this with the exact energy-filtered second-order reconstruction gives actual full-space long-pair amplitude

$$
\|\text{dressed long-pair output}\|=O(h^{35/26})=o(h^{4/3})
$$

for every fixed Schwartz envelope valued in this complete central-ray kernel. The endpoint unitaries, leading frame maps and energy filters remain part of preparation and extraction. This is a statement about this local prepared family; it does not constrain arbitrary angularly projected states, different contacts or later passage orders.

## Angular constraint

The [zero-angular geometry](../work/zero-angular-crossing-geometry.md) proves an elementary but restrictive fact. For the two Jacobi vectors and momenta,

$$
q\wedge p+y\wedge v=0
\quad\Longrightarrow\quad
\dim\operatorname{span}\{q,y,p,v\}\le2.
$$

A smooth rotation-invariant principal flow preserves that fixed phase plane. At a regular collinear contact a non-line trajectory crosses transversely; a tangent trajectory stays on the line throughout the regular interval. Parallel transport of the transverse bend line in the plane is fixed up to sign. Thus the independently chosen bend directions in the frozen observation algebra cannot all be prescribed along one such physical ray.

For a fixed ordinary Spin(9) type and fixed occupation cutoff, bounded total angular generators and the finite fast-spin action give $\sum\|hL_{ij}^{\mathrm{slow}}f_h\|^2=O(h^2)$. Compact regular principal measures therefore lie on this zero-angular set. This does not eliminate quantum transverse fluctuations, superpositions of planes or growing angular/internal actions.

The [angular projection calculation](../work/angular-projected-crossing-packet.md) separately constructs an exact coherent cancellation. Choose a stabilizer-invariant long-pair/Cartan coefficient and its covariant vector copy $u\mapsto J_u$. For the normal Gaussian carrier $f_{h,u}=\varphi_h(q)e^{i\nu u\cdot q/h}J_u$, its Spin(8) stabilizer projection is

$$
f_h(q)=\varphi_h(q)\int_{S^7}e^{i\nu v\cdot q/h}J_v\,d\omega(v).
$$

It is radial times $J_q$, so $L_qf_h=0$ exactly. It is nonzero, with

$$
\|f_h\|^2=\frac{384}{\sqrt\pi\,\nu^7}h^{7/2}(1+O(h)).
$$

Consequently the established leading $h^{5/6}$ double-pair amplitude cancels upon coherent stabilizer projection. Normalization costs $h^{-7/4}$, which destroys control from the earlier absolute remainder. Averaging separate probabilities would give the wrong conclusion. This is a local Spin(8) projection, not yet a full Spin(9) sector theorem.

## Permanent short sector

The [moving short-sector calculation](../work/moving-short-sector.md), supported by the [joint Clifford kernel](../work/joint-short-clifford-kernel.md), treats actual aspect variation and internal Yukawa transport in the resonant coefficient model. The maximal common permanent short space in one orientation is

$$
\mathscr D=\operatorname{Sym}^4_0(S),
\qquad \dim\mathscr D=294.
$$

This dimension already includes the Cartan factors. All six pairwise Clifford contractions annihilate it, so it is killed by the actual internal Yukawa generator for every positive aspect ratio and by the associated frame generators. It is also annihilated by every merging vertex. The common scalar slow differential operator preserves its constant physical realization within the stated model.

The previous frozen short space has dimension $8960$ with its spectator restored. Its first aspect observation has rank $7168$, leaving $1792$ dimensions; the next actual internal observation leaves exactly the $294$-dimensional joint kernel. These are observation jets, not integrated passage probabilities.

In the two-orientation cluster, making either orientation permanently short gives a protected sum of dimension $40857180$, with triangle intersection dimension $2408448$. All Cartan multiplicities are included. The result does not claim invariance under noncollinear higher-order terms or the complete BFSS Hamiltonian.

## Stationary obstruction

The [stationary high-energy analysis](../work/stationary-high-energy-observation.md) constructs actual physical core quasimodes in the single ordinary type $(6,6,6,0)$ and a fixed conjugation sign. In the exact core scaling,

$$
P_h=-\frac{h^2\Delta}{2}+V_4+hV_F,
\qquad
\|u_n\|=1,
\qquad
\|(P_{h_n}-1)u_n\|=o(h_n).
$$

Their principal mass concentrates near the compact group saturation of the noncommuting breathing orbit. The construction begins with exact equivariant seeds at nearby generic configurations, checks their complete stabilizer compatibility, and then time-averages exact evolution. The averaging interval grows only through a diagonal choice of smaller $h$; no unproved long-time stability estimate is used.

These states disprove a uniform bound of the form

$$
\|u\|\le C\left(\|B_hu\|+h^{-1}\|(P_h-1)u\|\right)
$$

for bounded remote-channel detectors, or detectors missing the trapped principal support. They remain quasimodes: in original units their residual is only $o(E^{1/4})$, and they have not been placed in the exact Hermitian matching kernel.

For a genuine matching reconstruction the exact identity is instead

$$
(H-E)\Psi_Ex=J_E^*(A_E-iT_E^*T_E)x.
$$

On $\ker A_E$, the defect is controlled by $\|T_Ex\|$. The note specifies separate mass-coverage and stationary-transmission estimates whose combination would imply a lower bound for $T_E|_{\ker A_E}$. Neither follows merely from a local prepared-packet conversion coefficient. The quasimodes rule out one unrestricted uniform route to mass coverage; they do not disprove an estimate on the smaller exact matching domain.

The scale separation is also explicit. The vacuum exterior starts at physical radius at least of order $E$, or core radius $h^{-1}$, while the regular-channel parameter is $h_{\mathrm{ch}}=h^2$. Compact-core classical travel to that interface takes at least order $h^{-1}$ in core time. At that distance $hV_F$ is no longer uniformly subprincipal. A global argument must control the intervening scales and growing occupations.

## Record and continuation

The targeted symbolic check of the new projection calculation verified the sphere density, its leading norm constant and the vector-radial Laplacian coefficient. The new contact derivation and packet endpoint/remainder formulae received targeted integration checks, including the distinction between an axis-adapted prepared polarization and a fixed laboratory polarization. Earlier unchanged vertex and aspect certificates were not rerun. All twelve changed Markdown artifacts passed source publication checks for local links and anchors, equation tags, display delimiters, whitespace and control characters. These checks do not constitute an independent mathematical review.

The next step must address a later surviving local passage or a different mechanism, while also treating normalized angular projection, the remaining short-sector protection and actual stationary mass coverage. A local nonzero coefficient would still require interacting binary matching and coherent global transmission. No new positive eigenvalue or absence theorem has been established here. The original assertion remains unresolved, and the exploration goal remains active.
