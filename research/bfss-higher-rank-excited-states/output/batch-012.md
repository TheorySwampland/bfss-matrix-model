# Twelfth exploration batch

Date: 2026-10-12. The root entry was read in full. The assertion that every fixed rank $N\ge3$ has unbounded positive point spectrum remains unresolved. This batch proves exact SU(3) nonbinding at and below threshold throughout every compact strict four-row angular cone, classifies the possible threshold tails in the covered high-superspin sectors, and tests further symmetry and SU(4) binding mechanisms. The new derivations have not been independently reviewed.

## Threshold tail classification

The preceding batch established all spatial moments $p<5$ for every actual SU(3) positive eigenfunction with exact superspin $\kappa_3>6$, including admitted internal thresholds. The new [threshold multipole filtration](../work/threshold-multipole-filtration.md) gives a finite classification at each fixed energy and exact superspin/color sector.

Let $\mathscr L_{E,\kappa,\chi}$ be the finite set of relative angular degrees admitted by the complete internal energy-$E$ multiplets, and let $L$ be its largest member. Every actual eigenvector is either Schwartz or has the exact spatial-moment range

$$
\int\langle X\rangle^p|\psi|^2<\infty
\quad\Longleftrightarrow\quad 0\le p<2\ell+5
$$

for one admitted degree $\ell$. In particular,

$$
\psi\in\mathcal S
\quad\Longleftrightarrow\quad
\langle X\rangle^{L+5/2}\psi\in L^2.
$$

The proof crosses each weighted endpoint using its one canceled radial Green moment. It uses the actual residual gain of $5/2$ weights and never assumes a Schwartz source. Only a finite range of weights needs a common extraction; after the final endpoint, the already-established full moment forces cancellation for every subsequent extraction.

The successive moment kernels are complete supermultiplets. On their multiplicity spaces the coefficient maps are finite matrices that remain dynamically undetermined. A compatible abstract channel coefficient with nonzero multipole has Schwartz charge defects, so neither unlimited source regularity nor the charge algebra itself forces cancellation. The classification constructs no eigenvector and excludes none individually.

## Angular and internal comparison

The [positive-potential angular core](../work/positive-potential-angular-core.md) removes the previous fixed-shape gap. On each fixed normalized noncommuting cone $V_4(X)\ge b|X|^4$, and for sufficiently large orbital first row $n$, the actual bosonic form obeys

$$
T+V_4\ge F(\nu_2,\nu_3,\nu_4)+\frac{n^2}{44|X|^2}.
$$

Regularizing the Gram eigenvalues controls all collapsed angular denominators. A radius split absorbs the regularization error using either the classical radius margin or the actual quartic potential. The color-independent scalar potential bound is positive on every normalized Gram shape of rank at least three, so unequal radii and rank-three/four collapse are included. Only a shrinking neighborhood of the commuting variety remains outside this fixed-cone statement.

A separate quadratic Taylor estimate in angular momentum removes the shape restriction altogether when the scaled fourth row and the gap between the largest two rows are bounded below. For ordinary type $\lambda$ and a vector supported in $|X|\le\mathcal R$, with $k^{1/3}\le\mathcal R\le\epsilon k^{7/12}$,

$$
q_3[u]\ge\left[F(\lambda_2,\lambda_3,\lambda_4)
+\frac{\lambda_1^2}{176\mathcal R^2}\right]\|u\|^2.
$$

The positive Husimi distribution has mean angular error $O(k^{-1})$ and controlled variance. Smoothness of $F$ on the three lower positive eigenvalues turns the earlier square-root variance loss into a variance loss. A tied largest row creates an explicit downward cusp, so this argument does not extend through that wall. This is an actual supported-form bound, stronger than an eigenfunction escape statement alone.

The [anisotropic SU(2) Husimi remainder](../work/anisotropic-su2-husimi-remainder.md) proves the actual internal lower estimate

$$
e_2(\mu,\tau)\ge F(\mu_1,\mu_2,\mu_3)-Ck^{1/3}
$$

uniformly for $ak\le\mu_2\le\mu_1\le Mk$ and every internal color type $\tau$, including vanishing or degenerating third row. The proof first establishes the SU(2) classical comparison without Gauss law. An eigenfunction localization identity supplies the second position moment needed to control quartic Husimi smoothing. Highest-weight angular variance and a quadratic supporting estimate then give the sharp error. At a vanishing third row, the positive one-sided derivative of $F$ turns the remaining singular-value norm cusp into a favorable lower support. No color-Casimir cutoff is needed.

## Exact strict-cone nonbinding

The [new exact-type internal trial](../work/su2-anisotropic-trial-remainder.md) proves the matching upper remainder on every compact strict positive three-row cone. Its polynomial-times-invariant-amplitude construction has a compact six-dimensional maximum manifold and an explicitly negative normal Hessian. Uniform Laplace estimates improve the old leading-only concentration argument to $O(k^{1/3})$ in physical energy. Fixed physical fermion seeds supply both signed superspin thresholds and both weight lattices. A separate endpoint calculation covers a bounded third internal label; it is not a uniform theorem for every sublinear label sequence.

Together these estimates give each ordinary or exact superspin signed threshold its own sharp value

$$
\tau_{\lambda,\chi}=F(\lambda_2,\lambda_3,\lambda_4)+O(k^{1/3})
$$

on a strict cone. The [anisotropic threshold gluing](../work/anisotropic-threshold-gluing.md) proves, for fixed $a,M>0$ and all sufficiently large labels satisfying

$$
\lambda_1-\lambda_2,\quad\lambda_2-\lambda_3,\quad
\lambda_3-\lambda_4,\quad\lambda_4\ge ak,
\qquad\lambda_1\le Mk,
$$

that

$$
\boxed{
\inf\sigma(H_{3,\lambda,\chi})=\tau_{\lambda,\chi},\qquad
\sigma(H_{3,\lambda,\chi})\cap(-\infty,\tau_{\lambda,\chi})=\varnothing,
\qquad\ker(H_{3,\lambda,\chi}-\tau_{\lambda,\chi})=0.
}
$$

This holds for both ordinary and exact positive-superspin restrictions, either prescribed conjugation sign, and either weight lattice. The ordinary and superspin thresholds are not identified with one another.

The new internal lower bound controls every occupied fast level by its relevant threshold minus $Ck^{1/3}n$. A rough Casimir-confinement estimate bounds the internal first row whenever its energy can compete, so the sharp estimate is never applied outside its compact scaled cone. Ordinary vacuum occupation retains its threshold without loss. The existing intrinsic complementary gap and charge-square cancellation then apply with the new inputs.

The joining radius is $R_k=k^{9/16}$, strictly between the complementary-gap exponent $8/15$ and the new core exponent $7/12$. The core margin has order $k^{7/8}$; the decisive exterior error ratios tend to zero. Exact superspin uses the complete eigencharge orbit and loses only the $O(k^{1/3})$ difference between its threshold and the lowest ordinary constituent threshold.

This extends the earlier fixed-offset near-rectangle result into the interior of the angular chamber. It leaves angular walls, general small-fourth-row families, and every embedded energy strictly above the relevant threshold open. The separate [rank-three subgroup calculation](../work/rank-three-subgroup-spectrum.md) preserves an exact boundary-stratum tool for future work.

## Current and symmetry obstruction

The [BFSS current calculation](../work/bfss-current-obstruction.md) identifies why the earlier toy coercivity mechanism does not transfer directly. The exact slow longitudinal current satisfies $A_s(n)^2=|n|^2/2$ and anticommutes with slow fermion parity. Gauge and Weyl actions preserve that parity. Every nonempty parity-stable symmetry sector in the fast-vacuum band therefore contains zero-current vectors with zero fast energy.

The two current signs also carry equivalent Spin(7) representations for one fixed charge. An exact free slow-charge half-space solution has positive charge eigenvalue, finite norm, zero normal flux, and no fast excitation. This is a comparison in the actual slow Clifford symbol, not a full interacting BFSS exterior solution. Tangential dynamics, moving-vacuum coupling, and global boundary matching remain possible sources of a stronger identity.

The [linear symmetry normalizer](../work/linear-symmetry-normalizer.md) separately shows that gauge-normalizing linear orthogonal transformations of coordinates and Majoranas provide no additional unitary label beyond Spin(9) and the existing outer conjugation. In particular, exchanging two SU(4) blocks is a gauge transformation. The statement does not classify nonlinear or charge-dependent symmetries.

## SU(4) route

The [classical channel envelope](../work/su4-classical-channel-envelope.md) is now exact over all proper SU(4) breakup partitions:

$$
\tau_{4,\mathrm{cl}}(\lambda)
=F(\lambda_3,\lambda_4,0)
=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3}.
$$

The calculation treats all block orientations and momenta. Nuclear majorization and exchange concavity reduce the two internal SU(2) blocks to a finite charge-partition problem. For rectangular total angular spectrum $(k,k,k,k)$, approaching the lowest breakup energy requires relative orbital magnitude at least $0.37959676k+o(k)$. The low-orbital two-excited-cluster branch has a leading energy gap instead of a favorable molecular binding margin.

A new [paired SU(4) numerical screen](../work/su4-paired-search.md) tested three charge vectors with five starts each. Every run reached its iteration limit, with increasing separation radii and energy ratios between approximately $1.000012$ and $1.000076$ times the classical channel value. All raw failures are retained. No bounded classical candidate below the channel value was found, and no numerical difference is treated as a certified margin.

This is not a global SU(4) classical inequality or an actual quantum threshold theorem. Quantum core binding and point eigenvalues remain open.

## Remaining task

The threshold coefficient maps remain unknown. The covered high-superspin point spectrum is finite below each energy ceiling, but this permits precisely the high-energy sequence relevant to the original question. No positive eigenvalue at a new rank has been constructed, and no rank has been shown to have bounded positive point spectrum.

The next useful directions are a global dynamical constraint on the finite multipole maps or radiation data, angular-wall and small-fourth-row analysis beyond the controlled cones, and a genuinely new higher-rank binding mechanism. Repeating the completed finite-tail classification, conventional linear symmetry search, or these unfavorable variational scans would not resolve those gaps.
