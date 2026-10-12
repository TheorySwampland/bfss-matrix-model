# SU(3) subthreshold angular finiteness

Date: 2026-10-12. Status: a new consequence of the completed fixed-tail, separated-row, and large-third-row nonbinding arguments. It concerns the actual integral ordinary rotation sectors and both conjugation signs. The deductions await independent review.

The subsequent [finite binding-sector theorem](su3-finite-binding-sector.md) extends this result to both ordinary weight lattices and to exact positive superspin with third row greater than six. The proof below retains its original integral ordinary scope.

## Result

Let $H_{3,\lambda,\chi}$ be the actual ordinary signed SU(3) restriction, with its own exact essential threshold $\tau_{\lambda,\chi}$. Among all integral labels

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,\qquad m>4,
$$

only finitely many signed labels can contain an eigenvalue at or below their own threshold. Moreover,

$$
\boxed{
\sum_{\substack{\lambda\ \mathrm{integral},\ \lambda_3>4\\ \chi=\pm1}}
\ \sum_{0<E\le\tau_{\lambda,\chi}}
\dim\ker(H_{3,\lambda,\chi}-E)<\infty.
}
\tag{1}
$$

Multiplicity here is the full physical multiplicity, including the finite-dimensional Spin(9) representation factor. The statement does not exclude this finite residual set or compute any of its eigenvalues. It imposes no bound on eigenvalues above their own angular thresholds.

## Finite angular support

The [fixed-third-row gluing theorem](fixed-third-row-threshold-gluing.md) supplies a finite $K_0$ such that every $m\ge K_0$ has its own threshold as spectral bottom and no threshold eigenvector, uniformly in all other rows and both signs. A possible label contributing to (1) must therefore have

$$
5\le m<K_0,\qquad 0\le r\le m.
\tag{2}
$$

There are finitely many such integral tails $(m,r)$. For each, the [actual fixed-tail global exclusion](su3-fixed-tail-global-exclusion.md) supplies $b_0(m,r)$ and excludes every $n\ge b\ge b_0(m,r)$, with no restriction on $n/b$. Enlarge $b_0$ to cover both signs. Thus the remaining labels satisfy

$$
m\le b<b_0(m,r).
\tag{3}
$$

Only finitely many triples $(b,m,r)$ remain. The [low-third-row separated theorem](low-third-row-separated-gluing.md) excludes each such triple once

$$
n\ge \max\{n_0,C_{\mathrm{sep}}(1+b)(1+m)\}.
\tag{4}
$$

Equations (2)--(4) leave a finite set of ordinary signed labels. This argument uses the explicit ordinary cutoff $m>4$ in the separated theorem; a separated theorem requiring another unspecified large third row would not close the bounded-tail case.

No uniform numerical value of $K_0$, $b_0$, or $n_0$ is claimed. Their qualitative finiteness suffices for finite angular support.

## Finite spectral count

For every remaining label, the established [actual exterior threshold](su3-exterior-threshold.md) is strictly positive. The accepted zero-mode rotation theorem places every physical zero mode in the ordinary singlet; see Proposition `prop:singlet-parity` in the supplied [algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex). None lies in $m>4$.

A nonnegative self-adjoint restriction with essential bottom $\tau>0$ and zero kernel has positive spectral bottom. Indeed, if its infimum were zero, closedness of its spectrum would put zero in the spectrum below its essential bottom, hence make it a discrete eigenvalue. Thus for each of the finitely many labels there is $e_{\lambda,\chi}>0$ such that

$$
\sigma(H_{3,\lambda,\chi})\subset[e_{\lambda,\chi},\infty).
\tag{5}
$$

Take the minimum $e_*>0$ and maximum $T_*<\infty$ of these finitely many lower bounds and thresholds. Every eigenvalue counted in (1) belongs to the fixed compact positive interval $[e_*,T_*]$. The already completed [all-label compact-positive point count](su3-coupled-escape.md) gives finite total physical point multiplicity on that interval, including at the channel thresholds. This proves (1). The zero-accumulation theorem is not needed for this corollary.

## Scope

The fixed-tail ingredient presently covers integral ordinary labels only. Consequently (1) is not asserted for half-integral ordinary labels or for comparison with an exact superspin threshold. The [ordinary/superspin threshold relation](ordinary-superspin-threshold-relation.md) does not allow replacing either threshold by the other when transferring a bound state.

Within the stated integral ordinary range, an unbounded sequence of exact positive point energies would eventually have to lie strictly above its own sector threshold, apart from a finite-dimensional residual space. Thus the angular subthreshold construction cannot generate the unbounded point spectrum asked for in Atlas #69 in this range. The low ordinary rows, the other threshold conventions, and above-threshold embedded matching remain outside the conclusion.
