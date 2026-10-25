# Buffered collision obstruction

A cloud with a growing concentrated core and a macroscopic dense halo cannot always be handled by a tree whose nodes are either bounded-logarithm leaves or complete well-separated splits with a positive thermal gap. At its root, such a cloud requires a buffer of rank proportional to \(N\), even though the proposed small-buffer allowance is only \(O(N/\log D)\).

A useful positive annulus lemma survives: large logarithmic collision cost produces a smaller isolated core after a quantitatively bounded buffer removal. The extracted core may be mesoscopic, and the outer remainder need not have small diameter. These distinctions prevent the lemma from supplying the desired complete hierarchy by itself.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. All results below are geometric; no interacting Hamiltonian factorization is asserted. The new deductions have not undergone independent review.

## Separation convention

For disjoint nonempty color sets \(A,B\), define

\[
\operatorname{sep}(A,B)
=\min_{a\in A,b\in B}|c_a-c_b|,
\qquad
\operatorname{diam}(A)
=\max_{a,a'\in A}|c_a-c_{a'}|.
\tag{1}
\]

A complete child partition is called \((\Lambda,g)\)-separated if

\[
\operatorname{sep}(A_i,A_j)
\ge\max\{g,\Lambda\operatorname{diam}(A_i),
\Lambda\operatorname{diam}(A_j)\}
\quad(i\ne j).
\tag{2}
\]

Here \(\Lambda>1\) is fixed, and \(g>0\) is an absolute lower gap. A nontrivial split has at least two children. Singletons satisfy the diameter condition automatically, so the lower gap is necessary when testing compatibility with a cold heat theorem.

## Thin-chain obstruction

Put \(m=N-k\) distinct equally spaced points in \([0,1]\), including both endpoints, and append
\(2,4,\ldots,2^k\) on the same line. Take \(k=\lfloor\sqrt N\rfloor\).

Every proper subset \(A\) with at least two points satisfies

\[
\operatorname{sep}(A,A^c)\le\operatorname{diam}(A).
\tag{3}
\]

If \(A\) omits a point between its extreme points, an included/excluded boundary already lies within its diameter. Otherwise \(A\) is a consecutive interval in the ordered cloud. If it does not start at zero, its left boundary gap is no greater than its first internal gap, since the successive gaps are nondecreasing. If it starts at zero, its right boundary gap is at most its own diameter. This proves (3).

After subtracting the mean, the normalized root-mean-square radius satisfies

\[
D_C\asymp2^k/\sqrt N,\qquad
\log D_C=k\log2-\tfrac12\log N+O(1).
\tag{4}
\]

Every pair in the dense initial interval has length at most one. Thus, for every fixed \(0<\theta<1\), its capped collision moment obeys

\[
\mathcal J_\theta(C;D_C)
\ge\binom m2\,\theta\log D_C.
\tag{5}
\]

Large logarithmic deficit therefore does not force any unbuffered isolated nonsingleton cluster. This example is repaired geometrically by deleting a fixed number of the first chain points: the initial interval then becomes separated by any prescribed \(\Lambda\). Deleting \(O(\log D_C)\) initial chain points also gives a gap of order \(\sqrt{D_C}\); for this choice \(N\asymp(\log D_C)^2\), the removed rank is \(O(N/\log D_C)\).

## Dense halo

The next example cannot be repaired by such a small buffer. Let \(N\) be even, \(H=N/2\), fix \(0<\alpha<1\), and use an outer extent \(D\gg1\). Put

\[
R=D^\alpha,
\tag{6}
\]

with \(H\) equally spaced labeled centers in \([0,R]\), and another \(H\) equally spaced labeled centers in \([R,D]\). A duplicated endpoint at \(R\) is harmless. All centers lie on one coordinate axis in \(\mathbb R^9\).

Subtract the full mean. The normalized root-mean-square radius \(D_C\) obeys

\[
\frac{D-R}{\sqrt{24}}\le D_C\le D/2.
\tag{7}
\]

The lower bound uses half the within-halo variance; the upper bound is the usual range variance bound. Hence \(D_C\asymp D\) for large \(D\).

Fix \(0<\theta<1-\alpha\). Every pair in the initial interval has length at most \(R\le D_C^{1-\theta}\) for sufficiently large \(D\). Therefore

\[
\boxed{
\mathcal J_\theta(C;D_C)
\ge\binom H2\,\theta\log D_C
\ge c_\theta N^2\log D.
}
\tag{8}
\]

The root cannot be a bounded-capped-moment leaf.

## Necessary buffer rank

Remove any \(q\) colors, and suppose the remaining colors admit a nontrivial \((\Lambda,g)\)-separated partition, with \(\Lambda\ge6\). Let
\(I_i=[a_i,b_i]\) be the convex hull of child \(i\), and let
\(\ell_i=b_i-a_i\).

The hulls are disjoint and can be ordered from left to right. Indeed, an endpoint of one hull inside another hull is within the latter's diameter of a point of that child, contradicting (2); zero-length coincidences contradict \(g>0\). Consecutive hull gaps satisfy

\[
\delta_i=a_{i+1}-b_i
\ge g,\qquad
\delta_i\ge\Lambda\max\{\ell_i,\ell_{i+1}\}.
\tag{9}
\]

With at least two children,

\[
\sum_i\delta_i
\ge\frac{\Lambda}{2}\sum_i\ell_i.
\]

Since the total span is at most \(D\),

\[
\boxed{
\sum_i\ell_i\le\frac{D}{1+\Lambda/2},
\qquad
\#\{i\}\le1+D/g.
}
\tag{10}
\]

The halo spacing is \(h=(D-R)/(H-1)\). An interval of length \(\ell_i\) contains at most \(\ell_i/h+1\) halo labels, so the number of retained halo colors is at most

\[
\begin{aligned}
\frac1h\sum_i\ell_i+\#\{i\}
&\le
\frac{(H-1)D}{(D-R)(1+\Lambda/2)}
+1+D/g\\
&\le H/2+1+D/g,
\end{aligned}
\tag{11}
\]

where the last line uses \(R\le D/2\) and \(\Lambda\ge6\). Hence

\[
\boxed{
q\ge N/4-1-D/g.
}
\tag{12}
\]

In particular, if \(N\ge8(1+D/g)\), then \(q\ge N/8\). For any fixed positive thermal lower gap, arbitrarily large ranks therefore rule out an \(O(N/\log D)\)-buffer split once \(D\) is large.

The gap condition is substantive: with \(g\) of order \(D/N\) or smaller, a singleton partition is possible. Such a partition does not supply the lower gap required by the complete cold separated-block theorem.

## A small buffer cannot repair the leaf

Deleting \(q\le N/8\) leaves at least \(3N/8\) core colors and at least \(3N/8\) halo colors. The latter have the original minimum spacing \(h\ge D/N\) for \(R\le D/2\).

For \(k\) ordered points with separation at least \(h\), their variance is at least
\(h^2(k^2-1)/12\); the equally spaced consecutive configuration minimizes it. The surviving halo therefore keeps the total surviving cloud's normalized radius at least \(cD\), independently of which colors were removed.

The surviving core still supplies \(cN^2\) pairs of length at most \(R=D^\alpha\). Recomputing the mean and normalized radius after removal does not change pair lengths, so its capped moment is still at least
\(c_\theta N^2\log D\).

Thus this root cannot become either a bounded-logarithm leaf or a nontrivial separated cold split through an \(O(N/\log D)\) buffer. This excludes that particular two-type root architecture. It does not exclude a mixed dense/core comparison, a method retaining a macroscopic buffer dynamically, or a different operator treatment of small cross gaps.

## Positive annulus lemma

Let a cloud have total rank \(n\), and suppose \(B(x,r_0)\) contains \(n_0\) colors. Fix a desired separation factor \(\Lambda_0>1\), and put

\[
L_0=2\Lambda_0+1.
\tag{13}
\]

For any \(K\ge1\) with \(L_0^Kr_0<R_{\max}:=\max_a|c_a-x|\), consider the \(K\) disjoint annuli between radii \(L_0^jr_0\) and \(L_0^{j+1}r_0\). One contains at most

\[
q\le(n-n_0)/K
\tag{14}
\]

colors. Delete that annulus. The inside set \(A\) has rank at least \(n_0\), the outside set is nonempty, and

\[
\operatorname{sep}(A,\mathrm{outside})
\ge(L_0-1)r
=2\Lambda_0r
\ge\Lambda_0\operatorname{diam}(A).
\tag{15}
\]

Here \(r\) is the inner radius of the chosen annulus. Boundary points can be assigned consistently to either adjacent region; the same weak separation inequality follows.

This gives one-sided isolation of the extracted core. It does not control the diameter of the outside set and therefore is not yet a complete separated child partition.

## Extraction from the logarithm

Suppose the cloud's own normalized radius is \(D\), its cap is
\(T=\theta\log D\), and

\[
j=\mathcal J_\theta(C;D)/n^2.
\tag{16}
\]

Since the unordered pair count is at most \(n^2/2\), at most half of the logarithmic integral lies in depths \(s\in[0,j]\). Thus some \(s\in[j,T]\) satisfies

\[
\mathcal M(De^{-s})\ge\frac{jn^2}{2T}.
\tag{17}
\]

Averaging the ordered neighbor counts supplies a ball of radius
\(r_0=De^{-s}\le De^{-j}\) containing at least

\[
n_0\ge(j/T)n
\tag{18}
\]

colors. For its center \(x\), \(R_{\max}\ge D\), since the mean minimizes the mean square distance.

Apply (13)–(15) using only
\(K=\lfloor j/(2\log L_0)\rfloor\)
annuli. If \(j\ge4\log L_0\), then \(K\ge j/(4\log L_0)\), and all these annuli lie below radius \(De^{-j/2}<D\). The resulting isolated core satisfies

\[
\boxed{
\operatorname{rank}A\ge(j/T)n,\qquad
\operatorname{diam}A\le2De^{-j/2},\qquad
q\le4(\log L_0)n/j.
}
\tag{19}
\]

Large logarithmic deficit therefore gives a genuinely smaller-scale core, but it need not have a fixed positive fraction of the rank. Both macroscopic rank and an \(O(n/\log D)\) buffer follow from (19) only when \(j\) is comparable to \(T\).

For example, many equally spaced mesoscopic collision blocks can have \(j\to\infty\) while \(j/T\to0\). Their natural decomposition has many mesoscopic children, not one forced macroscopic child. A successful hierarchy must account for them collectively.

## Numerical tree charge

There is no difficulty in the bare rank accounting once actual disjoint children and removed buffers have been constructed. If node \(v\) has rank \(n_v\), removed buffer rank \(q_v\), and children of total rank \(n_v-q_v\), then

\[
n_vq_v
\le n_v^2-\sum_{i\prec v}n_i^2.
\tag{20}
\]

Indeed, \(\sum_i n_i^2\le(n_v-q_v)^2\). Summing over a finite tree gives

\[
\boxed{\sum_v n_vq_v\le N^2.}
\tag{21}
\]

This budget could pay a proved local heat cost proportional to \(n_vq_v\). It does not pay \(n_vq_v\log D_v\) automatically, and it does not prove any heat estimate for the removed buffer. Allowing a macroscopic buffer in (12) is therefore numerically compatible with (21), but the analytic content of such a buffer cannot be discarded.

The substantive unresolved geometric step is not this telescoping count. It is constructing a complete hierarchy with useful local operator types: the annulus lemma gives only one-sided isolation, while the dense-halo example prevents the presently available bounded-log-leaf/complete-cold-split dichotomy with small buffers.
