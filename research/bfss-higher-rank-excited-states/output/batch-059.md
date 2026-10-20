# Batch 059

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The assertion remains unresolved:** this batch neither establishes a new positive parent eigenvalue nor bounds the entire positive point spectrum at any required rank. The new deductions await independent review.

## Rank-five point finiteness

For the full physical SU(5) Hamiltonian, every finite energy ceiling has a uniform first spatial moment:

$$
H_5\psi=E\psi,\qquad 0<E\le M
\quad\Longrightarrow\quad
\|\rho_5^{1/2}\psi\|^2\le C_M\|\psi\|^2.
$$

The constant includes eigenvalues at inherited child thresholds, energies tending to zero, and the complete angular and superspin sum. Spatial tightness and ordinary local compactness then imply

$$
\sum_{0<E\le M}\dim\ker(H_5-E)<\infty.
$$

The proof does not use the nonthreshold current margin. Its first new input is one convex degree-five center potential, flattened in the order $41/32$, $311/221$, then $2111$. Intersections of modification tubes lie in earlier protected plateaus, where the corrections vanish. The $221$ compatible tree weight is anisotropic in its two internal radii. An exact critical-weight identity cancels its quadratic anisotropy; the remaining terms fit the logarithmic radius-floor budget, including after bounded regularization.

The second input is an actual hybrid charge source. A complete SU(4) child stays unresolved when its scale is much smaller than the outer radius. Corrected refinement lifts are used only when the newly resolved scales are comparable to the outer one. They retain all spectator operators and use only the actual complementary charge gap. Common retained rows have a three-half-power graph comparison, while the physical complementary rows have only a one-power graph bound. An improved derivative estimate in the free macro coordinates controls the latter. The common-row connection cancels the signed partition terms before estimating the positive current.

The resulting five-half-power source bound closes the weak current and physical reconstruction. This supplies the complete bounded-energy point-finiteness input for another rank induction. It does not prove a rank-five threshold LAP, a high-energy count, or positive-eigenvalue existence.

Derivation: [global first moment](../work/su5-global-current-first-moment.md), [cluster plateau geometry](../work/su5-cluster-plateau-geometry.md), and [hybrid weighted source](../work/su5-hybrid-weighted-source.md).

## Physical penalty limit

Fix a positive SU(2) child eigenvalue $\tau$, let $P=\mathbf1_{\{\tau\}}(H_3)$ be the actual parent projection, and put $Q=1-P$, $d=\operatorname{rank}P$. For the physical penalty

$$
\|(H_3-e)u\|^2+\delta\|\rho u\|^2,
\qquad e=\tau+a\delta^{1/3},
$$

the complete leading spectrum on $Q\mathcal H$ is now identified:

$$
\delta^{-2/3}\lambda_j^Q(\delta,\tau+a\delta^{1/3})
\longrightarrow \nu_j^\tau(a).
$$

Here $\nu_j^\tau(a)$ are the levels of
$(T-a)^2+|y|^2$, $T=-\Delta_y/2$, on the actual nine-dimensional opening space. The complete child multiplicity, center Clifford factor and physical identifications are retained; overlapping frame charts are not counted as separate fibers. Convergence is uniform on compact real $a$ intervals.

For the full penalty, the limiting ordered list is the union of these opening levels and $d$ copies of $a^2$. Thus the earlier physical upper limit has a matching lower limit, including at leading parent/continuum intersections.

The new lower proof starts with the critical reduced estimate: bounded scaled penalty forces the physical radius to be of order $R=\delta^{-1/6}$, with negligible mass at either smaller or larger scales. The complete child current then concentrates the state in the actual $\tau$ opening. A localized adjoint estimate for the finite dressed column gives an exact annular center equation with residual $O(R^{-2})$. After dilation, local $H^2$ compactness and radial tightness preserve the full norm. Duality with the actual column fixes the limiting kinetic coefficient, while the trace radius fixes the penalty coefficient. Recovery spaces and min-max give the ordered spectral limit.

The parent multiplicity remains unknown. The result gives no positive parent state, no evaluated physical spectral enclosure, and no estimate uniform as $a\to\infty$. The free leading crossing at $2<a_*<19/8$ has a physical interpretation only conditionally on a nonzero parent space; it does not imply an exact crossing at finite $\delta$.

Derivation: [threshold penalty limit](../work/point-penalty-threshold-limit.md).

## Prescribed classical input

At a fixed stable section of the exact symmetric-child system, speed, transverse action, child phase and transverse direction are genuine local coordinates on a fixed-energy surface. Solving the shooting amplitude and speed by the implicit-function theorem gives smooth direction graphs

$$
\phi=\Phi_k(v,j,\psi),\qquad \deg_\psi\Phi_k=-k,
$$

for prescribed $v>0$, sufficiently small $j>0$, and every child phase $\psi$. They describe exact trajectories meeting a chosen instantaneous Floquet line in gap $k$. Different winding graphs at the same $(v,j)$ intersect, and equality of all four section coordinates gives exact full-state matching.

For complete adjacent two-gap pulses, a separate degree argument now prescribes both exterior input speed and input action. Given an error margin $\eta>0$, choose sufficiently thin fixed edge strips. For every sufficiently small $v>0$, all actions

$$
0<j<c_\eta v^2e^{-(2\mathcal S_n+\eta)/v}
$$

are realized by growing-first, decaying-second pulses with input $(v,j)$ and output speed $v-\Delta$, where $0<\Delta<v/2$. Their loss satisfies

$$
c_\eta\frac jv e^{(2\mathcal S_n-\eta)/v}
\le\Delta\le
C_\eta\frac jv e^{(2\mathcal S_n+\eta)/v}.
$$

The exponent uses actual speed localization: future unstable growth makes the entire earlier amplitude and speed loss exponentially small, so the first-gap exponent is integrated at speed $v$. The constants are uniform as $\Delta\downarrow0$, for the selected pair and strips.

The smooth graph's local radius $j_0(v)$ has not been quantified and must not be identified with this explicit degree-covering interval. A completed pulse also has an earlier line constraint; its output is not yet a full direction graph at every common speed/action level. Covering those constrained output sets, with usable control as the gap index increases, remains the obstacle to infinite escape.

Derivation: [input action covering](../work/anisotropic-input-action-covering.md).

## Cartan quantum tube

The eighteen physical hyperbolic pairs certified in batch 058 now give a quantum estimate on the full all-axis Cartan-circle family. Its compact base is a seven-dimensional isotropic manifold with finite signed-permutation identifications. The selected symplectic bundle has rank $36$; all remaining $40$ normal phase directions and the seven longitudinal actions remain in the shared model.

A radial logarithmic observable is invariant under the finite root permutations, line signs and spatial rotations. It therefore requires no global scalar eigenframe. The exact quadratic commutator is positive, and an exact heat-calculus bound controls the generic cubic remainder. For the full 45-coordinate operator, complete Clifford module and actual minimal domain, a tube of radius $r=\epsilon h^{1/4}$ satisfies

$$
\frac{ch}{\log(1/h)}\|\chi_ru\|^2
\le C\|P_{h,\varepsilon}u\|\|u\|
+Ch\|\Gamma_ru\|^2
+o(h/\log(1/h))\|u\|^2.
$$

The collar $\Gamma_r$ is exterior to the whole saturated family. Small residual and positive inner mass therefore force collar mass of order at least $1/\log(1/h)$. An annular positive-Husimi argument also excludes concentration in a tube of radius $h^{1/2-o(1)}$ for every normalized sequence with target residual $o(h^{4/3})$.

An explicit selected/complementary cubic coefficient is nonzero, so total perpendicular parity alone does not justify a wider tube. The result is local to this family and does not classify the unrestricted minimal normal spectrum.

Derivation: [Cartan quantum tube](../work/spectator-cartan-quantum-tube.md).

## Charged confined family

The classical Cartan instability also persists on an explicit reflection-preserving family with noncommuting shear, eccentricity and nonzero occupied angular momenta. For shear radial asymmetry and polarization angle

$$
0\le e_s\le1/2048,\qquad 0<\varepsilon\le1/2048,
$$

the exact moment-map constraint is solved by
$\lambda_a=2\rho\sin\varepsilon\,\lambda_s$. The two nonzero occupied charges cancel. A regular squared-radius equation and exact period adjustment control the nearly radial spin-one factor without secular phase error.

An invariant four-dimensional perpendicular block in each of six spatial copies retains a strict indefinite quadratic form. The perturbation loss is less than $3/8$, leaving a $2+2$ exponential dichotomy per copy, with rate $3/512$ in normalized shear time and multiplicative constant $20$. Thus twelve physical hyperbolic pairs survive uniformly in all occupied phases.

This is a codimension-two polarization stratum. It excludes bounded positive Gaussian transport on the stated exact motions, but gives neither a full-polarization neighborhood nor a quantum residual theorem for the charged family. The existing certificate is used analytically and was not rerun.

Derivation: [charged Cartan neighborhood](../work/spectator-charged-cartan-neighborhood.md).

## Complete inherited return

The actual SU(4) reference difference is now written exactly as $\mathcal J\mathcal J^*$, retaining every nested $31$ leaf, the two genuine $22$ leaves, direct $211$ columns, the persistent child probe and the finite parent probe. Its nonreal return is

$$
\mathcal M(z)=1-\mathcal J^*(H_{4,\rm r}-z)^{-1}\mathcal J.
$$

All cross-Gram entries remain. Exact redundant coordinates have return identity. In the ideal same-leaf incidence model, repeated chart copies carry one penalty $\gamma$; the double-selected physical $22$ sector instead receives $2\gamma$. A cut spectator transition is a genuine operator between different complete source spaces, not a scalar identification.

For each complete product pair $K_1=K_0+CC^*$ and fixed positive elliptic coordinate normalizer $D$, the normalized return inverse is exactly

$$
D^{-1}
+D^{-1/2}C^*(K_0-z)^{-1}CD^{-1/2}.
$$

It is compact and norm continuous from either half-plane between the specified total weighted coordinate spaces for weights $s>1$. This includes the full $31$ child return and all child probe self-energy. A finite non-eigenvector child column generally couples to its complementary continuum; its internal localization gives no exterior decay after tensoring with the free center.

The finite parent border and its reflected optical identity are also explicit. Its lower-right block can be singular precisely when returning that probe restores an auxiliary atom, so its inverse cannot be assumed. A free example with a gapped reference and zero dressed source shows why a raw weighted return kernel can still contain non-square-integrable scattering waves. The selected product boundary condition remains essential to physical kernel identification.

There is a local seam mechanism: when padded dressed columns share the same fine Hamiltonian, blending them with squared weights cancels the common cutoff derivative. The remaining three-half-power extraction difference times the one-power cutoff commutator gives a five-half-power form source. The exact center shear must stay in the column; its small graph norm does not imply an unfiltered Gram close to one. A separate conditional optical bootstrap works at the bottom of a complete $H_2+T$ edge, retaining its full child continuum. Above that bottom, positivity alone does not supply the required open-channel kernel argument.

These exact product results do not yet assemble a global selected Fredholm return. Differentiated incidence weights, partial spectator transitions and the persistent child terms must form one matched principal operator with a sufficiently decaying remainder. The original SU(4) reduced threshold inverse remains open.

Derivation: [inherited threshold return](../work/su4-inherited-threshold-return.md), [return Gram](../work/su4-inherited-return-gram.md), [finite return](../work/su4-inherited-finite-return.md), and [inherited source](../work/su4-inherited-return-source.md).

## Late triangle selection

The original intact triangle reaches a simple late $T111\to P004$ resonance at short/long frequency ratio $3/2$. A nonzero complete third-order tensor there would produce an actual channel amplitude of order $h^{5/2}$, enough for the source-exhaustive cap's leakage criterion. The present calculation tests that possibility on the previously selected trace-free all-bosonic target.

The complete selected central-ray row instead vanishes after the original internal transport:

$$
\langle p,b_{3,PT}u_{T,v}\rangle=0.
$$

The new exact field-arithmetic calculation first gives a bosonic coefficient $-1/2$ for each short-root order. The original two-fermion source supplies the cancelling contribution. After the complete internal transport, projection onto the original Cartan coefficient has $RR$, $RL$ and $LL$ parts. The $RR$ cancellation survives. The $RL$ part requires seven external fast factors and cannot reach this quintic row. The complex-null $LL$ contraction has contributions $8/3$ and $-8/3$, which cancel. Replacing the null polarization by a real vector would give a spurious nonzero trace contribution.

Sourcewise degree and polarization arguments retain the remaining Cartan-root, Gauss-frame and slow-Weyl terms. In the tested row their long-root trace pair or occupation support gives zero. The conclusion is therefore about the complete central-ray coefficient, not just its static bosonic part.

The propagation statement is preserved conditionally. If the complete decorated tensor on the actual transported source is nonzero, a fixed-box crossing operator and the original squeezed packet give a late $h^{5/2}$ signal. The other histories and matched reconstruction cost $O(h^3)$, and the old final time still reaches the binary interface. With the stronger late-passage plateau, this would give $\|P_{\rm ch}s_h\|\ge ch^{5/2}$ and a positive full ordered cap product of order $h^5$. That nonvanishing condition is unproved.

The selected packet is not proved identically dark. Its first transverse jet could have order $h^{17/6}$ on the original squeezed profile, still above the required $h^3$ leakage scale, but that jet has not been evaluated. The full decorated $P004$ tensor is also open. No stronger leakage lower bound, original-cap positivity or prescribed-energy radiation claim is made.

Derivation and new computation: [late triangle transfer](../work/binary-late-triangle-transfer.md) and [static quintic coefficient](../work/late-triangle-static-quintic.md).

## Continuation and record

The full exact radiation map on the complete physical matching kernel remains the central spectral issue. The new rank-five point-finiteness theorem permits continuation of the complete-band induction to rank six. The SU(4) threshold route now has all complete product inverses, but needs the actual global selected return and its weighted interfaces. The penalty route has an identified physical threshold limit, while its parent multiplicity remains unknown. Classical action covering and local normal-tube exclusions still require global continuation beyond the families proved here.

The preceding batch made substantive progress, and this batch adds new derivations and exact coefficient evidence. No unchanged certificate or trajectory was rerun. The source checks recorded below concern publication integrity and computation records, not independent mathematical review. The original assertion remains unresolved and the exploration goal remains active.

All nineteen changed artifacts passed the scoped publication checks: fifteen Markdown documents, two Python sources and two saved outputs. The Markdown set contains thirteen new research notes, this report and the updated status. Checks cover local links and anchors, equation tags and environments, display delimiters, text integrity, whitespace and Python syntax. Both new exact coefficient calculations completed successfully; their existing stdout and invocation records were preserved without a further run. Final summary edits are checked separately with all other artifact hashes held fixed. The delegated research is complete for this batch, and its new deductions remain subject to independent review.
