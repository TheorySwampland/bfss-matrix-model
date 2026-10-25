# Separated pair cover

Every finite commuting center cloud admits a hierarchy of well-separated color rectangles whose root spaces are disjoint and cover every nonzero root exactly once. Each rectangle has small internal center diameter compared with its own separation, and the sum of its pair weights is exactly the original rank defect. Unlike a separated block partition, this construction also applies to a dense cloud.

The endpoints of different rectangles can overlap. Consequently this is a pair decomposition, not a tensor decomposition of slow block Hilbert spaces. It supplies an exact geometric alternative to a minimum-gap tree, while leaving the shared-coordinate and interacting operator comparison open. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The finite construction and its accounting are derived below; no separately commissioned review has been performed.

## Finite hierarchy

Let \(c_1,\ldots,c_k\in\mathbb R^9\) be distinct centers, with positive integer multiplicities \(n_1,\ldots,n_k\) and total rank \(N\). Exact collisions are merged before the construction; their internal block variables remain unresolved.

Choose any finite binary tree whose leaves are the \(k\) labels and whose children partition each parent label set. It may be balanced by leaf count. For a node \(A\), define

\[
n_A=\sum_{i\in A}n_i,\qquad
\bar c_A=\frac1{n_A}\sum_{i\in A}n_ic_i,\qquad
d_A=\max_{i,j\in A}|c_i-c_j|.
\tag{1}
\]

For two disjoint nodes put

\[
s(A,B)=\min_{i\in A,j\in B}|c_i-c_j|>0.
\tag{2}
\]

Fix \(0<\varepsilon<1/4\). A pair of disjoint nodes is accepted if

\[
\boxed{\max\{d_A,d_B\}\le\varepsilon s(A,B).}
\tag{3}
\]

The following recursion produces a finite accepted family \(\mathcal W\).

* For the pair \((A,A)\), recurse on the two self-pairs of its children and their cross pair. A self-pair at a leaf contributes nothing.
* For disjoint \(A,B\), accept the pair when (3) holds.
* Otherwise split a nonleaf endpoint with largest diameter, and recurse on its two pairs with the other endpoint.

If both endpoint diameters vanish, the distinct-center premise makes (3) automatic. Therefore an endpoint requiring a split always exists. Each recursion descends in the finite tree, so it terminates.

## Exact pair partition

At a split of an endpoint, its Cartesian rectangle is partitioned into the two child rectangles. At a self-pair split, the unordered leaf pairs decompose into pairs inside each child and the one cross rectangle. Induction through the recursion proves

\[
\boxed{
\bigsqcup_{(A,B)\in\mathcal W}
\bigl\{\{i,j\}:i\in A,\ j\in B\bigr\}
=\bigl\{\{i,j\}:1\le i<j\le k\bigr\}.
}
\tag{4}
\]

The family is understood as unordered endpoint pairs. Its members therefore have disjoint matrix-entry and root-color supports, even when an endpoint occurs in several different rectangles. No root is charged twice. In particular,

\[
\boxed{
\sum_{(A,B)\in\mathcal W}n_An_B
=\sum_{i<j}n_in_j
=\frac12\left(N^2-\sum_i n_i^2\right).
}
\tag{5}
\]

There are at most \(k(k-1)/2\) rectangles, since each contains at least one different leaf pair. The simple construction does not claim the stronger linear-size estimate available for specialized geometric trees. The quadratic count suffices for the exact weight statement (5).

If one frozen normal factor of size \(n_A\times n_B\) has logarithmic heat cost at most \(C n_An_B\), summing that cost over \(\mathcal W\) is at most \(CN^2/2\). This is numerical trace-factor accounting only; a product formula for interacting variable-coefficient factors is not supplied.

## Relative center geometry

For an accepted pair, let \(s=s(A,B)\) and \(g=|\bar c_A-\bar c_B|\). The mean of a finite set lies in its convex hull, so every point of \(A\) is within \(d_A\) of \(\bar c_A\), and similarly for \(B\). A closest pair in (2) gives

\[
g\ge s-d_A-d_B\ge(1-2\varepsilon)s.
\tag{6}
\]

Hence

\[
\boxed{
\max_{i\in A}|c_i-\bar c_A|,
\quad\max_{j\in B}|c_j-\bar c_B|
\le\frac{\varepsilon}{1-2\varepsilon}g.
}
\tag{7}
\]

Every original root in the rectangle also satisfies

\[
\left|(c_i-c_j)-(\bar c_A-\bar c_B)\right|
\le\frac{2\varepsilon}{1-2\varepsilon}g.
\tag{8}
\]

Thus the diagonal matrices of the original centers on \(A\) and \(B\) are small relative operator-norm perturbations of their two scalar means, in each of the nine spatial coordinates. This gives the center part of the regular relative-coefficient premise for a frozen \(A\)-to-\(B\) normal oscillator. It is independent of the ratio between the largest and smallest root length in the full cloud.

The statement applies at arbitrarily small positive \(s\). It gives no lower thermal bound for \(\beta s\). Exact collided leaves have been retained as internal blocks, while nearby but distinct leaves can generate soft rectangles.

## Center dimension and the actual boundary

The construction depends on the original \(k\) vector centers and a finite labeled tree. It introduces no new independent center coordinates. Their dimension remains \(9(k-1)\) after removing the global center. In particular, one must not allocate a new independent nine-dimensional center to every rectangle: doing so would replace a rank-linear parameter count by a generally quadratic one.

For a fixed representative in the existing commuting-orbit net, the recursion selects a pair family deterministically and does not multiply the number of representatives. This observation is not a smooth-cover theorem. The chosen rectangles can change as the centers move; a uniformly favorable operator comparison on the full old chart requires a stability or further localization argument. The smallest root gap can be arbitrarily small, so a uniform stability radius does not follow from (3).

There are two further differences from an ordinary block induction.

* The same cluster \(A\) can be paired with several disjoint exterior clusters at different levels. Its internal variables are shared among those factors. Partial traces cannot be multiplied by pretending that each occurrence is an independent copy of the block.
* In an actual tuple \(X=C+E\), equation (7) controls the diagonal center deviations inside \(A\) and \(B\). It does not control the noncommuting internal compressions \(P_AEP_A\), nor the off-rectangle normal couplings. The weak Hilbert–Schmidt bound on \(E\) does not supply that operator-norm control.

At the strictly frozen commuting point, the individual root oscillators are independent and their grouping into the disjoint rectangles (4) changes nothing in the full charged trace. The usefulness of (7) would be in a subsequent uniform coefficient argument retaining the shared internal coordinates, not in a new factorization of that already diagonal frozen model.

The [radius-sensitive cluster budget](radius-sensitive-cluster-budget.md) instead applies to genuine nested partitions and uses exact center variance to control accumulated temperature loss. The pair family here does not inherit that variance identity: endpoint clusters overlap. Conversely, it avoids the requirement that one global block split have thin children and all cross gaps large.

The [local-density criterion](dense-cloud-variance-profile.md#local-density-criterion) supplies one way to control many soft roots at the frozen level without forcing them into well-separated blocks. A successful full heat argument may combine such root-weighted control with the exact pair budget (5), but must still justify the actual variable-coefficient trace comparison, gauge constraint and noncommuting normal interaction.
