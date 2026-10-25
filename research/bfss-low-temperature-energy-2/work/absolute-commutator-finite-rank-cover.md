# Absolute commutator finite-rank cover

A tuple whose commutators have bounded Hilbert–Schmidt norm lies within an operator-norm distance of the commuting locus that is independent of its operator radius. The elementary bound below depends polynomially on the matrix size. Consequently, an absolute normalized commutator budget gives an orbit cover with logarithmic cardinality

\[
C_{d,C_0}n^2\log(e+n)+C_dn\log(e+D).
\tag{1}
\]

The desired improvement would remove the factor \(\log(e+n)\) from the first term. This note does not prove that improvement and does not provide a counterexample to it. It does show that increasing \(D\) at a fixed matrix size cannot create an unbounded transverse distance from the commuting locus.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof is elementary and does not use an almost-commuting approximation theorem. The stronger target and the distinction from the weaker budget proportional to \(nD\) are discussed in [Weak commutator entropy obstruction](weak-commutator-entropy-obstruction.md). No heat estimate is asserted here.

## Setting

Let \(B=(B_1,\ldots,B_d)\) be a tuple of traceless Hermitian \(n\times n\) matrices, where \(d\ge2\), and define

\[
\|B\|_{\max}=\max_i\|B_i\|_{\mathrm{op}},
\qquad
\kappa(B)=\max_{i<j}\|[B_i,B_j]\|_{\mathrm{HS}},
\qquad
\mathcal E(B)=\sum_{i<j}\|[B_i,B_j]\|_{\mathrm{HS}}^2.
\tag{2}
\]

In particular, \(\kappa\) is a single commutator norm, rather than the sum of its squares. The two normalizations satisfy

\[
\kappa(B)^2\le\mathcal E(B)
\le\binom d2\kappa(B)^2.
\tag{3}
\]

For a set \(\mathscr S\) of such tuples, an internal orbit cover of width \(K>0\) consists of points \(B^{(1)},\ldots,B^{(M)}\in\mathscr S\) such that every \(B\in\mathscr S\) satisfies

\[
\inf_{U\in SU(n)}
\|B-U B^{(j)}U^*\|_{\max}\le K
\quad\text{for some }j.
\tag{4}
\]

The set \(\mathscr S\) need not itself be invariant under conjugation. Empty sets require no reference points, and a singleton suffices whenever the set consists of zero.

## One pinching step

Suppose that \(T_1,\ldots,T_q\) are Hermitian matrices in a common block-diagonal algebra and that

\[
\max_{i<j}\|[T_i,T_j]\|_{\mathrm{HS}}\le\eta,
\qquad \eta>0.
\tag{5}
\]

Diagonalize \(T_1\) separately in each existing block. Set \(a=\sqrt\eta\). In each block, order its eigenvalues and cut between consecutive eigenvalues whenever their gap is at least \(a\). Let \(P\) be the Hilbert–Schmidt orthogonal pinching onto the resulting finer block algebra. For \(i\ge2\), write

\[
T_i'=P(T_i),
\qquad Z_i=T_i-T_i'.
\tag{6}
\]

Every entry of \(Z_i\) connects two different new clusters inside one old block. The corresponding eigenvalue difference of \(T_1\) has magnitude at least \(a\). Entrywise comparison with \([T_1,T_i]\) therefore gives

\[
\|Z_i\|_{\mathrm{HS}}^2
\le a^{-2}\|[T_1,T_i]\|_{\mathrm{HS}}^2
\le\eta,
\qquad
\|Z_i\|_{\mathrm{op}}\le\sqrt\eta.
\tag{7}
\]

The pinched cross terms between a block-diagonal matrix and an off-block matrix vanish. Consequently,

\[
[T_i',T_j']
=P([T_i,T_j])-P([Z_i,Z_j]).
\tag{8}
\]

Using the Hilbert–Schmidt contraction of \(P\), followed by the product bound \(\|RS\|_{\mathrm{HS}}\le\|R\|_{\mathrm{HS}}\|S\|_{\mathrm{op}}\), gives

\[
\begin{aligned}
\|[T_i',T_j']\|_{\mathrm{HS}}
&\le\eta+2\|Z_i\|_{\mathrm{HS}}\|Z_j\|_{\mathrm{HS}}\\
&\le3\eta.
\end{aligned}
\tag{9}
\]

Replace \(T_1\) on every new cluster by the mean of its eigenvalues there, obtaining \(C_1\). A cluster of size \(m\) has spectral diameter at most \((m-1)a\), because all its consecutive gaps are smaller than \(a\). Its mean lies in the same spectral interval. Thus

\[
\|T_1-C_1\|_{\mathrm{op}}
\le(n-1)\sqrt\eta.
\tag{10}
\]

The replacement preserves the trace in each cluster, and \(C_1\) is scalar on each new block. Both this replacement and pinching preserve the bound \(\|T_i\|_{\mathrm{op}}\le D\). In particular, they preserve zero trace and do not enlarge the original operator radius.

## Iteration

Define the dimension-dependent constant

\[
A_d=\sum_{k=0}^{d-1}3^{k/2}
=\frac{3^{d/2}-1}{\sqrt3-1}.
\tag{11}
\]

There is a commuting traceless Hermitian tuple \(C\) such that

\[
\boxed{
\|C\|_{\max}\le\|B\|_{\max},
\qquad
\|B-C\|_{\max}\le A_d n\sqrt{\kappa(B)}.
}
\tag{12}
\]

If \(\kappa(B)=0\), take \(C=B\). Otherwise, start with the single full block and apply the preceding step successively to the current versions of \(B_1,\ldots,B_d\). At step \(k\), use the predetermined upper bound

\[
\eta_k=3^{k-1}\kappa(B)
\tag{13}
\]

for the commutators among the matrices not yet processed. Equation (9) establishes this bound inductively. Every previously produced \(C_i\) is scalar on the current blocks, so it commutes with all later matrices and remains unchanged under subsequent refinements. At the end, all \(C_i\) commute.

Before processing index \(i\), pinching at steps \(k<i\) has changed its matrix by operator norm at most \(\sum_{k<i}\sqrt{\eta_k}\). The replacement at its own step adds at most \((n-1)\sqrt{\eta_i}\). Therefore

\[
\|B_i-C_i\|_{\mathrm{op}}
\le\sum_{k<i}\sqrt{\eta_k}+(n-1)\sqrt{\eta_i}
\le A_d n\sqrt{\kappa(B)},
\tag{14}
\]

which proves (12). The estimates are deliberately not optimized in \(n\) or \(d\).

Under the absolute normalized budget

\[
\mathcal E(B)\le C_0n,
\tag{15}
\]

equations (3) and (12) give the explicit radius-independent tube

\[
\boxed{
\|B-C\|_{\max}\le A_d C_0^{1/4}n^{5/4}.
}
\tag{16}
\]

The factor \(n^{1/4}\) here comes from \(\sqrt\kappa\le(C_0n)^{1/4}\); it is not obtained by treating \(\kappa\) as a squared norm. For \(d=9\), a fixed bound on the BFSS quantity \(v(B)=\mathcal E(B)/(2n)\) is exactly a bound of the form (15).

## Orbit cover

Suppose \(\mathscr S\) is any collection satisfying

\[
\|B\|_{\max}\le D,
\qquad \kappa(B)\le\kappa_*.
\tag{17}
\]

For every width \(K>0\), the collection has an internal orbit cover with

\[
\boxed{
\begin{aligned}
\log M\le{}&d(n^2-1)
\log\left(1+\frac{8A_dn\sqrt{\kappa_*}}K\right)\\
&+d(n-1)\log\left(1+\frac{8D}K\right).
\end{aligned}
}
\tag{18}
\]

To prove this, choose for each \(B\) one commuting approximation from (12), and simultaneously diagonalize that approximation. In the resulting gauge write

\[
\widetilde B=\widetilde C+\widetilde Y,
\qquad
\|\widetilde C\|_{\max}\le D,
\qquad
\|\widetilde Y\|_{\max}\le T,
\qquad
T=A_dn\sqrt{\kappa_*}.
\tag{19}
\]

Both tuples are traceless, and \(\widetilde C\) is diagonal. No continuity of this choice is required. Multiplication of the diagonalizing unitary by a scalar phase makes it special unitary without changing its conjugation action.

In a real normed space of dimension \(m\), the radius-\(R\) ball has a net of radius \(K/4\) with at most \((1+8R/K)^m\) points. This follows by taking a maximal separated subset and comparing the volumes of its disjoint balls of radius \(K/8\) with the ball of radius \(R+K/8\). Apply this fact to the diagonal trace-zero tuple space of dimension \(d(n-1)\), with radius \(D\), and the Hermitian trace-zero tuple space of dimension \(d(n^2-1)\), with radius \(T\). Both spaces carry the maximum operator norm.

These two nets give product cells for the pairs in (19). From every occupied product cell select the original tuple \(B^{(j)}\in\mathscr S\) whose chosen decomposition occupies it. Two decompositions in the same cell differ in their commuting parts by at most \(K/2\), and in their residual parts by at most \(K/2\). Their sums therefore differ by at most \(K\) in the selected gauges. Undoing the two gauges proves (4), and the product of the net counts gives (18).

The reference tuples belong to the original set \(\mathscr S\). Any imposed shell, algebraic condition, or additional exact restriction therefore remains true at the reference points. The auxiliary approximations \(C\) themselves need not satisfy those additional restrictions.

Combining (15) with (18), at unit width,

\[
\begin{aligned}
\log M
\le{}&d(n^2-1)
\log\left(1+8A_dC_0^{1/4}n^{5/4}\right)\\
&+d(n-1)\log(1+8D)\\
\le{}&C_{d,C_0}n^2\log(e+n)+C_dn\log(e+D).
\end{aligned}
\tag{20}
\]

For \(C_0=0\), the residual term vanishes exactly. For \(n=1\), every traceless matrix is zero and a singleton covers the class.

## Scope of the remaining loss

The proof makes the dependence on \(D\) entirely commuting: only the second term in (18) depends on the operator radius. Thus, for fixed \(n\) and fixed absolute commutator budget, the cover grows polynomially in \(D\) with exponent at most \(d(n-1)\). This is stronger than a generic statement about dimensions of exact polynomial fibers; it uses the Hermitian spectral decomposition and the commutator identity (8).

The unresolved bound is

\[
\log M\stackrel{?}{\le}C_{d,C_0}n^2+C_dn\log(e+D).
\tag{21}
\]

The current argument pays the polynomial tube radius \(n^{5/4}\) in all \(d(n^2-1)\) residual coordinates, creating the extra \(n^2\log n\). A smaller commuting tube would suffice, but it is not necessary: the [spectral residual operator cover](spectral-residual-operator-cover.md) would also remove this loss if one could construct a commuting decomposition with a uniform dyadic spectral residual budget \(J_{1/8}(Y)\le Cn\). Equation (12) alone supplies only \(J_{1/8}(Y)\le Cn\log(e+n)\).

The earlier entropy obstruction under \(\mathcal E(B)\lesssim nD\) does not contradict (20). That weaker budget increases the tube radius with \(D\), whereas (15) is absolute. Neither (20) nor the unresolved improvement (21) by itself settles the BFSS heat estimate or its potential-weighted assembly.
