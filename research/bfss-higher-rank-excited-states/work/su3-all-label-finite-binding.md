# SU(3) all-label finite binding

Date: 2026-10-12. Status: new consequence of the completed positive-tail nonbinding theorems and the unrestricted finite positive point count, pending independent review. It removes both numerical third-row restrictions from the earlier [finite binding sector](su3-finite-binding-sector.md).

## Result

For ordinary rotation $A=J$ and exact positive superspin $A=W$, separately, let $H^A_{\lambda,\chi}$ be the actual signed SU(3) restriction and let $\tau^A_{\lambda,\chi}$ be its own essential threshold. Then

$$
\boxed{
\sum_{\substack{\lambda\text{ on either Spin(9) lattice}\\\chi=\pm1}}
\ \sum_{0<E\le\tau^A_{\lambda,\chi}}
\dim\ker(H^A_{\lambda,\chi}-E)<\infty,
\qquad A\in\{J,W\}.
}
\tag{1}
$$

Only finitely many signed angular labels contribute. Multiplicity is the full physical multiplicity. The two decompositions are not added together, their thresholds are not identified, and the finite exceptional space is not proved empty or numerically located.

## Angular reduction

Zero-threshold sectors contribute nothing to (1), since its energies are strictly positive. For positive thresholds the [large-third-row theorem](fixed-third-row-threshold-gluing.md) excludes all labels with $\lambda_3\ge K_A$ for a fixed finite constant, on either lattice and for either sign. Consequently only finitely many lower tails $(m,r)$ remain.

For each such tail, the completed ordinary fixed-tail theorem consists of [the integral result](su3-fixed-tail-global-exclusion.md), [the half-integral result](su3-half-integral-fixed-tail.md), and [the positive low-row extension](su3-low-row-analytic-extension.md). The corresponding exact superspin theorem is [positive-threshold superspin exclusion](su3-positive-threshold-superspin-exclusion.md). Each excludes every positive-threshold label $(n,b,m,r)$ with $n\ge b\ge b_A(m,r)$ for a finite starting second row. Thus only finitely many triples $(b,m,r)$ remain.

For each fixed triple the own thresholds have a finite upper bound independent of $n$:

$$
\sup_{n\ge b,\ \chi=\pm1}\tau^A_{(n,b,m,r),\chi}
\le T^A_{b,m,r}<\infty.
\tag{2}
$$

Only finiteness, not an evaluated bound or an exact eventual period, is needed. The explicit [fixed-tail upper-envelope argument](su2-closed-channel-coercivity.md#fixed-tail-upper-envelope) applies to both decompositions, omitting the outer Clifford factor for superspin. Choose finite-energy physical channel witnesses for both signs at one fixed first row $n_*$. In the exact scalar harmonic formula, increasing $n$ only enlarges the first interlacing interval, while the distance exponent changes parity at each unit step. Thus each occurrence persists with its sign alternating; the two witnesses continue to cover both signs. Their finitely many child energies, together with the finitely many labels below $n_*$, give (2). Once $n$ exceeds each witness's first row, the polynomial has the simpler identity $P_{n+2}(t)=t^2P_n(t)$. No compactness or high-row hypothesis is required for this upper-witness step.

Choose $T$ to be the maximum of (2) over the finitely many remaining triples, decompositions and signs. Every potentially contributing point state now has $0<E\le T$.

## Point count

The unrestricted [positive point gap and finite count](su3-zero-accumulation.md) gives

$$
\dim\left(\bigoplus_{0<E\le T}\ker(H_3-E)\right)<\infty.
\tag{3}
$$

This finite-dimensional space is invariant under physical rotations, color conjugation and the normalized charges. On its positive spectral support it is therefore also invariant under exact superspin. Each compact rotation representation decomposes into only finitely many irreducible types. Equation (3) consequently supplies the missing finite first-row cutoff and proves (1), including threshold eigenvectors.

This last step does not need a new superspin estimate for separated first rows: the bounded threshold window and the already established unrestricted finite point count suffice. There is no claim that continuum angular support in that window is finite.

## Consequence

For SU(3), any unbounded positive point spectrum would eventually consist of energies strictly above the own sector threshold, in either decomposition. The low ordinary rows, low superspin rows and exceptional conjugation signs no longer provide an unbounded at-or-below-threshold alternative. The remaining possible finite collection of binding states is not decided by this argument. Exact embedded point spectrum at unbounded energy, and the original assertion for every fixed rank $N\ge3$, remain unresolved.
