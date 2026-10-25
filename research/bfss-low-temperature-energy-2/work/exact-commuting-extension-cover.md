# Exact commuting extension cover

Fix an arbitrary Hermitian reference tuple \(A\). A tuple \(X\) in a fixed operator-width neighborhood of the orbit of \(A\) can be extended by one Hermitian matrix \(B\) commuting with every coordinate of \(X\), at an additional orbit-covering cost

\[
\boxed{\log M\le C_{q,R,\varepsilon}n^2+(n-1)\log(1+4D/\varepsilon).}
\]

Here \(\|B\|_{\rm op}\le D\), \(\operatorname{Tr}B=0\), and the covering width is \(\varepsilon\). The constant is uniform in the reference tuple, including its amplitude. No commutation or curvature assumption is imposed on the coordinates of \(A\) or on the mutual commutators of the coordinates of \(X\).

The proof uses projection nets in a norm that also measures commutators with the reference tuple. A balanced tree of spectral subspaces prevents a factor \(\log n\) in the exponent. This is an exact-extension theorem; the approximate extension and coordinate induction are treated separately.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The argument below is elementary.

## Statement

For Hermitian tuples of the same length, write

\[
\|X\|_{\max}=\max_i\|X_i\|_{\rm op},
\qquad
d_G(X,Y)=\inf_{U\in SU(n)}\|UXU^*-Y\|_{\max}.
\tag{1}
\]

The same notation applies to extended tuples \((X,B)\). Fix \(q\ge1\), \(A\in\operatorname{Herm}(n)^q\), \(R\ge0\), and \(D\ge0\). Let \(\mathscr E\) be any collection of pairs \((X,B)\) satisfying

\[
d_G(X,A)\le R,
\qquad
[X_i,B]=0\quad(1\le i\le q),
\qquad
\|B\|_{\rm op}\le D,
\qquad
\operatorname{Tr}B=0.
\tag{2}
\]

The collection may impose additional exact restrictions and need not be gauge invariant. For every \(\varepsilon>0\), it has an orbit cover of width \(\varepsilon\), with centers chosen from \(\mathscr E\), such that

\[
\boxed{
\begin{aligned}
\log M
\le{}&\left[14+3\log\bigl(1+800(R+1)\bigr)\right]n^2\\
&+q n^2\log\left(1+\frac{8(R+1)}{\varepsilon}\right)
+(n-1)\log\left(1+\frac{4D}{\varepsilon}\right).
\end{aligned}}
\tag{3}
\]

If the trace condition on \(B\) is omitted, replace \(n-1\) by \(n\). The numerical constants are not optimized. The other coordinates and the reference tuple may be traceless or not; no trace condition on them is used.

Because scalar phases do not affect conjugation, \(U(n)\) and \(SU(n)\) have the same conjugation orbits. All intermediate alignments may therefore be constructed in \(U(n)\).

## Projection net in a graph norm

Let \(a=(a_1,\ldots,a_q)\) be Hermitian matrices on an \(m\)-dimensional space. On the real vector space \(\operatorname{Herm}(m)\), define

\[
\|Z\|_a
=\max\left\{\|Z\|_{\rm op},\ \max_i\|[a_i,Z]\|_{\rm op}\right\}.
\tag{4}
\]

This is a norm on a real vector space of dimension \(m^2\), regardless of the size of \(a\). If \(\mathscr P\) is any set of orthogonal projections with

\[
\max_i\|[a_i,P]\|_{\rm op}\le L,
\tag{5}
\]

then \(\mathscr P\) lies in the graph-norm ball of radius \(\max\{1,L\}\). The usual packing argument in this same norm gives a \(\delta\)-net, with centers in \(\mathscr P\), of cardinality at most

\[
\left(1+\frac{2\max\{1,L\}}\delta\right)^{m^2}.
\tag{6}
\]

Indeed, disjoint graph-norm balls of radius \(\delta/2\) around a maximal separated set fit inside the ball of radius \(\max\{1,L\}+\delta/2\). The volume of the norm ball cancels. In particular, no equivalence with a Euclidean norm and no factor depending on \(\|a\|_{\max}\) enters (6).

Projections of all ranks may be included in the same net. If \(\|P-Q\|_{\rm op}<1\), they have equal rank, so a sufficiently close net point automatically preserves the rank of the projection being approximated.

## Alignment of nearby projections

Suppose \(P,Q\) are orthogonal projections and

\[
\Delta=Q-P,
\qquad
\|\Delta\|_a\le\delta\le\frac14,
\qquad
\max_i\|[a_i,P]\|_{\rm op}\le L.
\tag{7}
\]

Set

\[
S=QP+(I-Q)(I-P)=I+\Delta(2P-I),
\qquad
U=S(I-\Delta^2)^{-1/2}.
\tag{8}
\]

The identities

\[
S^*S=I-\Delta^2,
\qquad SP=QS,
\qquad [P,\Delta^2]=0
\tag{9}
\]

show that \(U\) is unitary and \(UPU^*=Q\). Moreover,

\[
\boxed{
\|U-I\|_{\rm op}\le2\delta,
\qquad
\max_i\|[a_i,U]\|_{\rm op}\le4\delta(1+L).
}
\tag{10}
\]

For the second bound, (8) gives

\[
\|[a_i,S]\|_{\rm op}
\le\delta(1+2L).
\tag{11}
\]

The positive binomial series for \(f(T)=(I-T)^{-1/2}\), applied to \(T=\Delta^2\), gives

\[
\begin{aligned}
\|[a_i,f(\Delta^2)]\|_{\rm op}
&\le\frac12(1-\delta^2)^{-3/2}
\|[a_i,\Delta^2]\|_{\rm op}\\
&\le\delta^2(1-\delta^2)^{-3/2}.
\end{aligned}
\tag{12}
\]

Since \(\|S\|_{\rm op}\le1\) by (9), equations (11)–(12) imply (10). The first bound in (10) follows directly from \(\|S-I\|\le\delta\) and \(\|(I-\Delta^2)^{-1/2}-I\|\le(1-\delta^2)^{-1/2}-1\). These bounds depend on the graph-norm difference, not on the amplitude of \(a\).

## Balanced spectral tree

On an \(m\)-dimensional invariant subspace of \(B\), call its distinct eigenspaces spectral atoms. If there is one atom, declare the node terminal. Otherwise choose a union of atoms as follows.

* If some atom has dimension greater than \(2m/3\), split it off as a terminal child. The other child has dimension less than \(m/3\).
* If some atom has dimension in \([m/3,2m/3]\), split off that atom. Both children have dimension at most \(2m/3\).
* Otherwise every atom has dimension less than \(m/3\). Add atoms until their total dimension first reaches \(m/3\). This produces two children of dimension at most \(2m/3\).

Every continuing child therefore has dimension at most \(2m/3\). The dimensions of all children sum to \(m\), and so the squared dimensions of continuing children sum to at most \(2m^2/3\). At depth \(\ell\), the active node dimensions satisfy

\[
\boxed{
\sum_{\text{active node at depth }\ell}m^2
\le(2/3)^\ell n^2.
}
\tag{13}
\]

There are at most \(n\) terminal leaves. At every terminal leaf, \(B\) is scalar, while the tuple \(X\) may remain noncommuting inside that leaf. This treatment of large spectral multiplicities is essential: no eigenspace is divided unless its decomposition consists of entire spectral atoms.

For counting, ordered binary tree shapes with \(k\) leaves number at most \(4^{k-1}\), and ordered positive leaf dimensions summing to \(n\) number \(\binom{n-1}{k-1}\). Thus the number of tree and dimension templates is at most

\[
\sum_{k=1}^n4^{k-1}\binom{n-1}{k-1}=5^{n-1}.
\tag{14}
\]

This is an overcount, which is sufficient. Dimension information could also be retained in the projection-net labels.

## Simultaneous alignment at each depth

First conjugate the input pair so that \(\|X-A\|_{\max}\le R\); compactness of the unitary group ensures the minimum in (1) is attained. Keep the original pair as a tag for the final center selection.

At a later depth, let \(\Pi\) denote the block pinching associated with all current canonical nodes, including terminal nodes. The current \(X\) and \(B\) are block diagonal for this partition. Write

\[
\|X-A\|_{\max}\le r.
\tag{15}
\]

Because \(\Pi X=X\) and pinching is contractive in operator norm,

\[
\|A-\Pi A\|_{\max}\le2r.
\tag{16}
\]

Within a current node \(K\), use the reference tuple \(a_i=KA_iK\). The spectral splitting projection \(P\) commutes with the current \(X_i\), and hence

\[
\max_i\|[a_i,P]\|_{\rm op}\le2r.
\tag{17}
\]

Put

\[
\delta_\ell=\frac1{100(\ell+1)^2},
\qquad
R_*=2(R+1).
\tag{18}
\]

At every node, take a \(\delta_\ell\)-net for the projections satisfying (5) with \(L=2R_*=4(R+1)\). This net depends only on the fixed reference tuple compressed to the already selected canonical node. It does not depend on the current input pair beyond its previously chosen finite labels.

Choose a net projection \(Q\) close to \(P\), and use (8) to align \(P\) with \(Q\). Perform these alignments simultaneously over all active nodes at that depth; let \(U\) be their direct sum, with the identity on terminal nodes. Equation (10), using the actual bound \(L=2r\) for the current \(P\), gives

\[
\|U-I\|_{\rm op}\le2\delta_\ell,
\qquad
\|[\Pi A,U]\|_{\max}\le4\delta_\ell(1+2r).
\tag{19}
\]

The part of \(A\) outside the current block algebra contributes

\[
\|[A-\Pi A,U]\|_{\max}
\le2\|A-\Pi A\|_{\max}\|U-I\|_{\rm op}
\le8r\delta_\ell.
\tag{20}
\]

Thus

\[
\|[A,U]\|_{\max}\le16\delta_\ell(1+r),
\qquad
r_{\rm new}+1\le(1+16\delta_\ell)(r+1).
\tag{21}
\]

The estimate is for the whole level, not a sum over its individual nodes. Since

\[
\sum_{\ell\ge0}\delta_\ell=\frac{\pi^2}{600},
\qquad
\exp\left(16\sum_{\ell\ge0}\delta_\ell\right)<1.302<2,
\tag{22}
\]

one has at every depth

\[
r+1<1.302(R+1),
\qquad r<R_*.
\tag{23}
\]

This proves inductively that the projection nets specified above always apply. Every alignment is an exact conjugation. Its accumulated error is used only to keep the transformed \(X\) in a fixed-radius neighborhood of the original reference \(A\).

## Count the flag and the final block data

By (6), an active node of dimension \(m\) at depth \(\ell\) has at most

\[
\bigl[1+800(R+1)(\ell+1)^2\bigr]^{m^2}
\tag{24}
\]

projection-net choices. Using (13), their total logarithmic cost is at most

\[
\begin{aligned}
&n^2\sum_{\ell\ge0}(2/3)^\ell
\log\bigl[1+800(R+1)(\ell+1)^2\bigr]\\
&\qquad\le
\left[3\log\bigl(1+800(R+1)\bigr)+12\right]n^2.
\end{aligned}
\tag{25}
\]

Here \(\log(\ell+1)\le\ell\), \(\sum(2/3)^\ell=3\), and \(\sum\ell(2/3)^\ell=6\). Adding (14) costs at most another \(2n^2\). There is no \(n^2\log n\) term.

Fix the resulting terminal flag, whose block dimensions are \(m_1,\ldots,m_k\). The final transformed tuple is block diagonal and satisfies

\[
\|X-\Pi A\|_{\max}\le R_*.
\tag{26}
\]

This is a ball in a real normed space of dimension \(q\sum_\alpha m_\alpha^2\le qn^2\). Its operator-norm \(\eta\)-net costs at most

\[
\left(1+\frac{2R_*}{\eta}\right)^{qn^2}.
\tag{27}
\]

On the same flag,

\[
B=\bigoplus_{\alpha=1}^k b_\alpha I_{m_\alpha},
\qquad |b_\alpha|\le D,
\qquad \sum_\alpha m_\alpha b_\alpha=0.
\tag{28}
\]

The allowed coefficient vectors lie in the radius-\(D\) ball of the \((k-1)\)-dimensional trace hyperplane equipped with the induced maximum norm. A direct normed-space net therefore has cardinality at most

\[
\left(1+\frac{2D}{\eta}\right)^{k-1}
\le
\left(1+\frac{2D}{\eta}\right)^{n-1}.
\tag{29}
\]

Its centers can remain in that hyperplane and in the radius-\(D\) ball. This avoids a separate trace correction or a multiplicity-dependent norm comparison. Without the trace condition, use dimension \(k\le n\).

## Actual center and arbitrary subset

The preceding construction gives finitely many labels: a tree template, its projection-net choices, a terminal \(X\)-net cell, and a terminal \(B\)-net cell. Both final approximations have error at most \(\eta\), after an input-dependent simultaneous conjugation.

For every occupied full cell, select one tagged original pair from \(\mathscr E\). If two pairs occupy the same cell, their separately conjugated representatives are within \(2\eta\) in every coordinate. Composing the two conjugations shows that their joint orbit distance is at most \(2\eta\). Thus the selected original pairs provide an orbit cover, even when \(\mathscr E\) is not gauge invariant. Every center retains all original restrictions, including (2), the amplitude and trace bounds, and any additional conditions defining the collection.

Taking \(\eta=\varepsilon/2\), equations (25), (27), and (29), together with the tree count, give (3). A scalar phase changes the composed unitary to an element of \(SU(n)\) without changing its conjugation action.

## Scope

The theorem does not require a smooth choice of spectral projection, a lower bound on spectral gaps, a curvature bound on the reference tuple, or a commuting approximation of \(X\). Repeated eigenvalues are handled by terminal spectral atoms. The reference tuple enters the graph norm, but its amplitude cancels from the net count and from the polar-alignment estimate.

The requirement \([X_i,B]=0\) is exact in this note. An approximate extension can use this theorem after a separate construction; it must retain the error in the original matrices and account for any change of gauge. No thermal or Hamiltonian conclusion is asserted here.
