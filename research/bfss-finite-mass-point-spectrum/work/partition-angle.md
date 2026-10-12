# Rank dependence of the partition angle

## Result

The intersection estimate used in [Partition Graf geometry](partition-graf-geometry.md) admits a quadratic, rather than cubic, dependence on the total number of colors. The quadratic power is necessary. In fact, two partitions whose individual blocks have size at most two already realize a loss proportional to $N^2$.

This is a quantitative statement about the actual mass-weighted center projections. It improves the constants in the fixed-rank Graf construction and identifies a rank loss that cannot be removed by assuming that each individual block is small. It does not provide a physical current comparison, a rank-uniform propagation estimate, or an answer to #70. This twentieth-batch derivation is pending independent review.

## Intersection estimate

Use the relative center space and the orthogonal block-average projections $P_a$ of [the preceding construction](partition-graf-geometry.md#projection-lattice). Let $c$ be the common coarsening of two partitions $a,b$. Write

$$
m_* = \max_{C\in c}|C|,
\qquad
K(a,b)=m_*^2+\frac12.
\tag{1}
$$

Then

$$
\boxed{
\|(I-P_c)y\|^2
\le K(a,b)\bigl(\|(I-P_a)y\|^2+\|(I-P_b)y\|^2\bigr).
}
\tag{2}
$$

Only the largest block of the common coarsening enters this estimate. Its size can be much larger than every block of either original partition.

It suffices to work on one block $C$ of $c$, put $m=|C|$, and subtract its mean from $y$. Thus $\sum_{i\in C}y_i=0$. Construct a bipartite multigraph as follows. The left vertices are the blocks of $a$ inside $C$, the right vertices are the blocks of $b$ inside $C$, and each index $i\in C$ supplies an edge joining the two blocks containing it. Parallel edges are retained. The graph is connected by the definition of $c$, has $m$ edges, and its vertex degrees are the corresponding block sizes.

For a vertex $v$ let $d_v$ be its degree and let $z_v$ be the mean of the $y_i$ in its block. Set

$$
S=\sum_{i\in C}|y_i|^2,
\qquad
\mathcal E=\sum_{i\in C}
\bigl(|y_i-z_{a(i)}|^2+|y_i-z_{b(i)}|^2\bigr).
\tag{3}
$$

The two orthogonal projection identities give

$$
\sum_v d_vz_v=0,
\qquad
\mathcal V:=\sum_vd_v|z_v|^2=2S-\mathcal E.
\tag{4}
$$

The graph energy satisfies

$$
\mathcal J:=\sum_{i\in C}|z_{a(i)}-z_{b(i)}|^2
\le2\mathcal E.
\tag{5}
$$

Every two vertices can be joined by a simple path of length at most $m$. Cauchy--Schwarz along that path therefore gives $|z_u-z_v|^2\le m\mathcal J$. Since the total vertex weight is $2m$, the weighted variance identity yields

$$
\begin{split}
\mathcal V
&=\frac1{2m}\sum_{u<v}d_ud_v|z_u-z_v|^2\\
&\le\frac1{2m}\left(\sum_{u<v}d_ud_v\right)m\mathcal J
\le m^2\mathcal J.
\end{split}
\tag{6}
$$

Combining (4)--(6) proves $2S-\mathcal E\le2m^2\mathcal E$, hence $S\le(m^2+1/2)\mathcal E$. Sum over $C$ to obtain (2). The argument is componentwise in the spatial vector index and requires no simultaneous diagonalization of the two projections.

The same proof applies to positive integer cluster masses by repeating each coordinate according to its mass. In that case $m_*$ is the largest total mass in a common-coarsening block. This uses the physical mass-weighted metric; replacing it by an unweighted metric on the list of block centers would give a different estimate.

## A sharp rank power with binary blocks

Take even $N\ge4$ and the partitions

$$
\begin{split}
a&=12\mid34\mid\cdots\mid(N-1)N,\\
b&=1\mid23\mid45\mid\cdots\mid(N-2)(N-1)\mid N.
\end{split}
\tag{7}
$$

Their common coarsening is the one-block partition, so $P_c=0$ on the relative space. Each nontrivial block in either partition has size two. For every scalar relative vector $y$,

$$
\|(I-P_a)y\|^2+\|(I-P_b)y\|^2
=\frac12\sum_{i=1}^{N-1}|y_{i+1}-y_i|^2.
\tag{8}
$$

Choose

$$
y_i=\cos\!\left(\frac{\pi(i-1/2)}N\right)e,
\qquad |e|=1.
\tag{9}
$$

Reflection about the midpoint shows $\sum_i y_i=0$. Direct substitution at both endpoints and at each interior index gives

$$
\frac12 L_{\mathrm{path}}y
=\left(1-\cos\frac\pi N\right)y,
\tag{10}
$$

where $\langle y,L_{\mathrm{path}}y\rangle=\sum_{i=1}^{N-1}|y_{i+1}-y_i|^2$. Consequently every constant valid in (2) for these partitions must satisfy

$$
K_N\ge\frac1{1-\cos(\pi/N)}
=\frac{2}{\pi^2}N^2+O(1).
\tag{11}
$$

Thus the optimal universal rank power is exactly two. Equation (2) does not claim the optimal numerical constant.

The same example describes an almost common direction rather explicitly:

$$
\frac{\|(I-P_a)y\|^2+\|(I-P_b)y\|^2}{\|y\|^2}
=O(N^{-2}),
\qquad
\frac{\|(I-P_c)y\|}{\|y\|}=1.
\tag{12}
$$

Being close to each of two cluster-center subspaces therefore does not imply uniform closeness to their intersection. Small individual blocks do not fix this: it is the long connected overlap of the two partitions that produces the nearly common direction.

## Improved Graf coefficient

The proof of the chain property in [Partition Graf geometry](partition-graf-geometry.md#hierarchical-weight) uses its old $N^3$ intersection constant only in the comparison with the common coarsening. Replace that constant throughout this comparison by

$$
K_N=N^2+\frac12,
\qquad
q_N=\frac1{1024K_N}.
\tag{13}
$$

Keep the definitions $e_j=q_N^{j-1}$, $w_k=1+\sum_{j=k}^{N-1}e_j$, and $\eta=e_{N-1}/100$. For two incomparable potential winners, the comparison with their common refinement still gives

$$
\|(I-P_a)y\|^2+\|(I-P_b)y\|^2\le12e_k|y|^2.
\tag{14}
$$

Equation (2) now yields $|P_cy|^2\ge(1-12K_Ne_k)|y|^2$. If $c$ is the one-block partition, this is impossible because $12K_Ne_k\le12/1024<1$. Otherwise the same coarse advantage is at least $0.98e_{k-1}$ and the loss in the cubic branch is at most $36K_Ne_k$. The inequality

$$
36K_Ne_k=\frac{36}{1024}e_{k-1}<0.98e_{k-1}
\tag{15}
$$

again rules out the incomparable winners. All subsequent smoothness, convexity, local flatness, and Hessian arguments are unchanged. This is an alternative explicit choice of coefficients for that construction, not a change to its analytic scope.

The coefficient smoothing width improves from order $(C N^3)^{-(N-2)}$ to

$$
\eta=\frac1{100}(1024K_N)^{-(N-2)}.
\tag{16}
$$

It still decays faster than any fixed inverse power of $N$. The example (7)--(12) establishes a necessary quadratic loss in the projection-intersection step. It does **not** establish that the repeated hierarchy or the smoothing width (16) is optimal, or that every possible Graf construction has a superpolynomial rank loss.

## Remaining physical question

This improvement isolates two distinct quantitative tasks. The geometry of an arbitrary pair of partitions has an unavoidable quadratic condition loss. The particular repeated hierarchy used to obtain a globally nested active set has a much larger, and presently unproved-to-be-necessary, loss.

A rank-uniform BFSS argument could still exploit physical localization to limit the total mass of each overlap component, use a different construction which permits controlled incomparable overlap, or compensate for the geometric loss by stronger physical source bounds. None of these follows from (2). In particular, a dimension-free current estimate cannot be inferred solely from bounded individual block sizes, and a fixed-rank propagation theorem with unspecified constants still does not control the $N^{-1}$ energy window of the main problem.
