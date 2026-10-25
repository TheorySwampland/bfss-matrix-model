# Buffer frame entropy

The cellwise color buffers can be discretized in operator norm without a logarithm of the matrix rank. A total buffer rank \(q\) costs at most \(CNq\log(C/\delta)\) at projector accuracy \(\delta\). Thus a buffer of rank \(O(N/\log D)\) admits polynomial-in-radius accuracy at logarithmic covering cost \(O(N^2)\).

This statement concerns the choice of buffer subspace inside already specified cells. It does not bound the change of the entire matrix configuration when that subspace is changed, and does not construct smooth gauge charts. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The intended geometric input is [nearest buffer normal width](nearest-buffer-normal-width.md). The following elementary volume argument has not undergone independent review.

## Rectangular frame net

Let \(\operatorname{St}(n,q)\) be the complex isometric frames \(V:\mathbb C^q\to\mathbb C^n\), so \(V^*V=I_q\). It lies in the unit ball of the rectangular operator norm on the real vector space \(\mathbb C^{n\times q}\), of dimension \(2nq\).

Take a maximal \(h\)-separated subset in this norm, with \(0<h<1\). The open ambient norm balls of radius \(h/2\) about its elements are disjoint and lie in the ambient ball of radius \(1+h/2\). Translation invariance and homogeneity of Lebesgue measure therefore give

\[
\boxed{
\mathcal N\bigl(\operatorname{St}(n,q),\|\cdot\|_{\rm op},h\bigr)
\le(1+2/h)^{2nq}.
}
\tag{1}
\]

Maximality supplies the covering property. Compactness supplies a finite maximal set. No comparison with the Frobenius norm is used, so the estimate has no factor \(\sqrt q\) inside its logarithm.

For frames \(V,W\),

\[
\|VV^*-WW^*\|_{\rm op}
\le\|(V-W)V^*\|+\|W(V^*-W^*)\|
\le2\|V-W\|_{\rm op}.
\tag{2}
\]

Every rank-\(q\) orthogonal projector is the range projector of an isometric frame. Thus (1), with \(h=\delta/2\), proves a projector net whose centers are themselves projectors:

\[
\boxed{
\mathcal N\bigl(\operatorname{Gr}(n,q),\|\cdot\|_{\rm op},\delta\bigr)
\le(1+4/\delta)^{2nq},
\qquad 0<\delta<1.
}
\tag{3}
\]

The exponent need not be sharp. Its useful property is its proportionality to the small rank \(q\).

## Independent cell choice

Let \(P_1,\ldots,P_m\) be fixed orthogonal color cells, with \(\sum_p n_p\le N\), where \(n_p=\operatorname{rank}P_p\). Consider all buffers

\[
Q=\sum_p Q_p,
\qquad Q_p\le P_p,
\qquad\sum_p\operatorname{rank}Q_p\le q.
\tag{4}
\]

For one rank profile \((q_p)\), the operator-norm distance of two such sums is exactly the maximum of their cellwise distances. The product of the nets (3) has logarithmic size at most

\[
2\sum_p n_pq_p\log(1+4/\delta)
\le2Nq\log(1+4/\delta).
\tag{5}
\]

The number of possible profiles is at most

\[
\prod_p(n_p+1)\le\prod_p2^{n_p}\le2^N.
\tag{6}
\]

The inequality \(n+1\le2^n\) is valid for every positive integer cell rank. Taking the union over profiles gives

\[
\boxed{
\log\mathcal N_{\rm buffer}(\delta)
\le N\log2+2Nq\log(1+4/\delta).
}
\tag{7}
\]

It is unnecessary to replace the profile count by \((N+1)^m\). In particular, (7) remains uniform when the number or sizes of cells depend on rank.

A predetermined exterior spectral buffer may be added to every \(Q\) without an extra frame choice. If its color labels are also selected from a fixed diagonal reference, all subsets cost at most another \(N\log2\). These are label counts, not a net over the full gauge group.

## Radius scale and constrained representatives

Put \(L=\log(\mathrm e+D)\), and assume

\[
q\le A N/L,
\qquad
\delta\ge c(\mathrm e+D)^{-p},
\qquad A,p,c^{-1}<\infty.
\tag{8}
\]

Then (7) gives

\[
\boxed{\log\mathcal N_{\rm buffer}(\delta)\le C_{A,p,c}N^2.}
\tag{9}
\]

This applies to the buffer rank in the nearest-point construction once its polynomial residual term is sufficiently small. Accuracy that is only a power of \(\log D\) costs less.

Suppose a joint cover of the remaining variables has already been specified, and only a constrained set of tuples \((C,Y,(Q_p))\) is admissible. Form the product of its cover cells with the buffer cells above. In every nonempty product cell choose one actual admissible tuple. This does not enlarge the number of cells and preserves its exact nearest-point, rank, singular-projection or normality conditions at the representative. The representative accuracy is at worst twice the covering radius in each component. Empty cells are discarded.

This selection is a counting statement. It does not identify the normal fibers at two different representatives and does not assert that a nearby arbitrary tuple satisfies the representative's exact constraints.

## Boundary

Equation (7) is an operator-metric entropy bound for a family of low-rank color subspaces. It is useful when a chart construction separately proves that projector accuracy \(\delta\) is sufficient. The note does not infer such an accuracy from the rank bound alone: a large matrix supported on a buffer-incident rectangle can be sensitive to a small change of the buffer.

Likewise, the singular subspaces in the pointwise construction may jump when singular values cross a threshold. Finite nets do not make those choices smooth. An actual partition, kinetic interface estimate and comparison of retained weak-coordinate interactions remain separate. What (9) excludes is an unavoidable \(N^2\log N\) cost merely from discretizing the buffer frames themselves.
