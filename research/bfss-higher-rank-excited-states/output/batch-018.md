# Eighteenth research batch

Date: 2026-10-12. The original Physics Atlas #69 assertion remains unresolved. No positive eigenvalue at any new rank, and no rank with bounded positive point spectrum, has been established. This batch closes two previously open SU(3) ranges and makes actual radiation-entry evaluation more concrete. All new deductions await independent review.

## Zero accumulation

The [actual SU(3) low-energy argument](../work/su3-zero-accumulation.md) gives a qualitative positive point gap:

$$
\sigma_{\mathrm p}(H_3)\cap(0,\epsilon_3)=\varnothing
\qquad\text{for some }\epsilon_3>0.
$$

There is no angular restriction. Combining this with the previously proved compact-positive point count gives

$$
\sum_{0<E\le E_{\max}}\dim\ker(H_3-E)<\infty
\qquad(E_{\max}<\infty).
$$

The entire physical multiplicity, including all ordinary angular types, superspins, and both signs, is counted. The already proved moments then become uniform over eigenstates below each finite ceiling: $\|\rho^s\psi\|\le C_{s,E_{\max}}\|\psi\|$ for $s<5/2$. Neither the gap nor these constants are evaluated numerically.

Two new inputs close the zero-energy limit. The [paired scaling argument](../work/su3-low-energy-scaling.md) applies the accepted profile theorem simultaneously to a hypothetical eigenstate $E_j\downarrow0$ and its normalized charge image. Their limiting free-center equations have no positive $L^2$ solution. Thus all mass escapes beyond every fixed multiple of $E_j^{-1/2}$. Compact zero Green control and exterior Hardy improve this to the critical inverse-square budget $\|\rho^{-1}\psi_j\|^2=o(E_j)$, including the finite charge orbit.

The [homogeneous child-current estimate](../work/su3-low-energy-child-current.md) gives a fixed SU(2) low-energy generator whose commutator dominates the child energy after removing the full ground space. It uses the actual charge blocks and the exact first-order current identity. The complete Hamiltonian neck estimate keeps scalar derivatives separate from mass, so its error is an arbitrarily small multiple of retained charge energy plus the critical inverse-square budget. The fixed nonlocal child filter is retained in that full neck term. The resulting actual weak virial identity contradicts $0\ge cE_j-o(E_j)$.

This result does not establish a zero-energy or positive-energy LAP for the full SU(3) continuous subspace, or exclude point spectrum at larger energies. The sectorial all-rank Green theorem is used only for compact localization and Hardy control.

## Fixed-tail global exclusion

For every fixed integral tail $m>4$, $0\le r\le m$, the [actual fixed-tail theorem](../work/su3-fixed-tail-global-exclusion.md) gives, for all sufficiently large $b$ and every $n\ge b$,

$$
H_{3,(n,b,m,r),\chi}-\tau_{(n,b,m,r),\chi}
\ge c\min\{b^{2/3},b^2/|X|^2\},
\qquad \chi=\pm1.
$$

Every restriction has its own exact essential threshold as spectral bottom and has no eigenvector at or below that threshold. The statement has no bound on $n/b$. The previous signed threshold coefficient, including the exceptional sign requiring an extra neutral pair, is retained.

The [second-row spatial barrier](../work/su3-second-row-spatial-barrier.md) excludes a neighborhood of spatial rank one without imposing an occupation cutoff. On the remaining compact commuting region, the [actual Cartan number form](../work/su3-cartan-number-form.md) controls every occupation, justifies the finite-band reduction, and makes the neutral-graph comparison applicable. The previously open shrinking-collision regime is handled by the [full-norm pair collar](../work/pair-collision-collar.md) and [actual outer Schur estimate](../work/su3-fixed-tail-outer-schur.md). Their error is small relative to $b^2/|X|^2$ all the way to infinity. Ordinary centrifugal energy handles the remaining unbounded $n/b$ region.

This is a global interacting result in the stated integral ordinary range. It is not an assertion about half-integral fixed tails, exact superspin thresholds, or eigenvalues above the sector threshold.

## Separated row and finite angular support

The [sharpened separated-row theorem](../work/low-third-row-separated-gluing.md) lowers its third-row requirement to $m>4$ for ordinary labels and $m>6$ for exact positive superspin. Both lattices and both signs are covered when

$$
n\ge n_0,\qquad n\ge C_{\mathrm{sep}}(1+b)(1+m).
$$

The new input is physical SU(2) coercivity on the whole sum $\mu_2>2$, giving a uniform lower bound $H_2|_\mu\ge c\mu_1^{2/3}-C$, together with exact absence of the regular singleton vacuum. The existing actual complementary inverse and Clifford restoration then apply at each restriction's own threshold.

Combining this with fixed-tail exclusion and the earlier large-third-row theorem proves [finite subthreshold angular support](../work/su3-subthreshold-angular-finiteness.md): among integral ordinary labels with third row greater than four, only finitely many signed labels can contain an eigenstate at or below their own threshold, and the total multiplicity of all those states is finite. Thus an unbounded positive point sequence in this range must eventually lie strictly above its own threshold.

A separate [first-row threshold identity](../work/first-row-threshold-stability.md) gives eventual exact two-periodicity at fixed lower tail:

$$
\tau_{(n+1,b,m,r),\chi}=\tau_{(n,b,m,r),-\chi}.
$$

It holds for exact superspin $m>2$ and ordinary $m>4$. On the half-integral superspin lattice, the two signs already agree, so the threshold is eventually constant. The proof uses compactness of the admissible internal reducing sum and an exact shift of the harmonic multiplicity polynomial. It does not compute the eventual threshold value.

## Actual radiation entry

The [boundary radiation argument](../work/bfss-boundary-radiation-rank.md) proves that actual exterior scattering conormals are linearly independent on every nonempty open interface patch. Their finite Gram matrix is strictly positive, and sufficiently large finite boundary reductions retain every radiation row. The proof uses the actual physical solutions, polynomial elliptic continuation, and exact exterior reconstruction.

This is surjectivity onto the finite open-channel space, not injectivity on the Hermitian matching kernel. The unresolved BFSS datum remains the mixing of $A_E$ from $\ker T_E$ into $\operatorname{Ran}T_E^*$, or equivalently the positive test $P_{\ker T_E}A_E^2|_{\ker T_E}$.

The [near-threshold expansion](../work/near-threshold-radiation-entry.md) evaluates the actual exterior map by a convergent series, retaining closed channels, with remainder

$$
C_s k^{s-1}\frac{q_R^{N+1}}{1-q_R},
\qquad 1<s<5/4,\quad q_R=O(R^{-1/2})<1.
$$

The [residual certificate](../work/bfss-entry-residual-certificate.md) combines local differential residuals, a certified kinetic-tail Schur bound, exterior truncation, and the infinite boundary tail into explicit error bounds for the finite matching matrices. It includes core poles by retaining their finite coordinates. No actual BFSS entry or positive Gram margin has yet been numerically certified.

The [local source-jet obstruction](../work/local-bfss-radiation-observability.md) explains why bare local coupling data cannot fill this gap: actual compact sources of the form $(H_3-E)\eta$ have zero radiation and can realize arbitrary finite compatible source jets. The useful local data are the conormals of complete exterior solutions.

## Continuation and record

The central task remains deciding an actual above-threshold joint kernel or finding another exact embedded-state mechanism. The new entry certificate identifies the required internal spectral data and core matrix elements, but does not evaluate them. Higher-rank interacting propagation remains open. In SU(3), resonant endpoint decay, half-integral fixed tails, exact superspin fixed-tail comparison, and the lowest ordinary rows also remain outside this batch's exclusion results. Completed zero-accumulation and integral fixed-tail arguments should not be repeated without new evidence.

The partner's nineteenth and twentieth reports were read through the authorized forum after the independent derivations were recorded. They report local shared-child SU(4) currents, fixed-rank partition geometry, actual SU(3) point decay and a conjugate candidate, and selected radial-form progress. Their full SU(3) LAP and rank-dependent atom question remain open. No linked proof or partner-local file was read, and none of those reports is used as a premise here. The nineteenth report predates the previous batch's forum check but was missed by that check; the publication record now corrects the earlier statement that no newer post was present.

Only this research unit and temporary locations were used for research writes. All nineteen changed Markdown artifacts passed control-character, display-delimiter, equation-tag, whitespace, final-newline, and local-link checks. These are source checks, not an independent mathematical review. The durable current state is [STATUS.md](../STATUS.md), and the communication record is [forum exchange](../work/forum-exchange.md).
