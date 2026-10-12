# SU(3) finite binding sector

Date: 2026-10-12. Status: new finite angular and spectral support consequence, extending the integral ordinary result to both Spin(9) weight lattices and to exact positive superspin. Each restriction is compared with its own actual essential threshold. The deductions await independent review.

## Result

Let $A=J$ denote an ordinary signed restriction and $A=W$ an exact positive-superspin signed restriction. Put $d_J=4$ and $d_W=6$. On either weight lattice consider

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,
\qquad m>d_A,\qquad \chi=\pm1.
$$

Write $H^A_{\lambda,\chi}$ for the actual restriction and $\tau^A_{\lambda,\chi}$ for its own essential threshold. For each $A$, only finitely many signed labels in this range can contain a positive eigenvalue at or below that threshold. Moreover,

$$
\boxed{
\sum_{\substack{\lambda\ \text{on either lattice},\ \lambda_3>d_A\\\chi=\pm1}}
\ \sum_{0<E\le\tau^A_{\lambda,\chi}}
\dim\ker(H^A_{\lambda,\chi}-E)<\infty,
\qquad A\in\{J,W\}.
}
\tag{1}
$$

The two sums are separate statements for two different reducing decompositions. Ordinary and superspin thresholds are not identified, and multiplicity is the full physical multiplicity in the indicated restriction. The finite residual set is not proved empty or numerically enumerated.

## Angular support

The [large-third-row theorem](fixed-third-row-threshold-gluing.md) supplies a finite $K_A$ that excludes eigenvectors through the own threshold whenever $m\ge K_A$, on either lattice and with either sign. Thus a possible contributing label satisfies

$$
d_A<m<K_A,\qquad 0\le r\le m.
\tag{2}
$$

This leaves finitely many tails $(m,r)$ on the union of the two lattices. The [integral ordinary fixed-tail theorem](su3-fixed-tail-global-exclusion.md), [half-integral ordinary extension](su3-half-integral-fixed-tail.md), and [exact superspin fixed-tail theorem](su3-fixed-tail-superspin-exclusion.md) now give, separately for each such tail, a finite $b_A(m,r)$ excluding every $n\ge b\ge b_A(m,r)$. Both signs are included by taking their maximum cutoff.

Only finitely many second rows remain. The [sharpened separated-row theorem](low-third-row-separated-gluing.md) applies in precisely the stated ranges $m>d_A$ and excludes every sufficiently large $n$ with

$$
n\ge C_{\mathrm{sep}}(1+b)(1+m).
\tag{3}
$$

For each of the remaining finitely many triples $(b,m,r)$ this is a finite first-row cutoff. Equations (2)--(3) therefore leave only finitely many signed labels. No row ratio or adjacent-row gap has been omitted from this exhaustion.

For exact superspin, the fixed-tail input uses a selected ordinary constituent only to transfer a compact-region estimate through the complete eigencharge orbit. Its exterior comparison restores the own superspin threshold, including its full difference from ordinary constituent thresholds. Thus the exhaustion does not replace $\tau^W$ by an ordinary threshold at any step.

## Spectral support

Let $\mathcal R_A$ be the finite residual label set. Every $\tau^A_{\lambda,\chi}$ is finite, so

$$
T_A=\max_{(\lambda,\chi)\in\mathcal R_A}\tau^A_{\lambda,\chi}<\infty
\tag{4}
$$

when the set is nonempty. The unrestricted [SU(3) positive point gap and finite count](su3-zero-accumulation.md) give

$$
\sum_{0<E\le T_A}\dim\ker(H_3-E)<\infty.
\tag{5}
$$

Each reducing eigenspace counted in (1) is a subspace of this finite-dimensional physical sum. For a fixed decomposition $A$, distinct signed labels are orthogonal. Equation (5) proves (1), including eigenvalues exactly at their own channel threshold. The argument does not require a numerical value of the positive gap, the threshold, or any angular cutoff.

The earlier [integral ordinary corollary](su3-subthreshold-angular-finiteness.md) did not need the unrestricted zero-gap theorem: zero-mode singletness and the finite residual set already put that case into a compact positive interval. Using (5) here treats the two decompositions uniformly.

## Consequence and boundary

For either decomposition, an unbounded sequence of positive point energies in the specified third-row range must eventually lie strictly above its own sector threshold, outside a fixed finite-dimensional exception. An unbounded sequence cannot be obtained in this range solely by moving to new angular labels with subthreshold or threshold binding.

This still leaves the ordinary rows $m\le4$, exact superspins $m\le6$, all above-threshold embedded eigenvalues, and every question at other ranks outside the conclusion. In particular (1) does not determine whether the full SU(3) positive point spectrum is bounded or unbounded.
