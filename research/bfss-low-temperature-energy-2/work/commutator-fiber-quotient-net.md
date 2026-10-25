# Commutator fiber quotient net

A bounded fixed-curvature fiber with common support of rank \(r<n\) has a gap-free operator-norm net modulo \(SU(n-r)\) with

\[
\boxed{
\log M\le
C_d(nr+n)
\left[
\log(n+1)+
\log\!\left(\mathrm e+\frac R\epsilon\right)
\right].
}
\tag{1}
\]

The constant is uniform in the fixed curvature and in every spectral and rational-chart denominator. Every center is an actual tuple in the same fixed-curvature fiber. In particular, if \(r\log(n+1)\le A n\), the bound becomes

\[
\boxed{
\log M\le C_{d,A}n^2+
C_d(nr+n)\log\!\left(\mathrm e+\frac R\epsilon\right).
}
\tag{2}
\]

The proof combines the explicit rational representatives in [gap-free row-frame section](gap-free-row-frame-section.md) with the input-variable sign count in [rational image gap-free net](rational-image-gap-free-net.md). Both ingredients have complete derivations there. This note records their joint geometric conclusion and its limits. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is new exploration, not an independent review.

## Fiber and quotient metric

Fix \(d\ge1\), \(n\ge2\), a subspace \(W\subset\mathbb C^n\) of dimension \(0\le r<n\), and skew-Hermitian constants \(F_{ij}=-F_{ji}\). Assume that every \(F_{ij}\) is supported on \(W\). The same argument allows

\[
F_{ij}=E f_{ij}E^\dagger-c_{ij}I_n,
\qquad E^\dagger E=I_r,
\tag{3}
\]

where \(E\) identifies \(\mathbb C^r\) with \(W\) and the scalar term takes the tracefree part of the supported curvature. In either case

\[
H=SU(W^\perp)
\tag{4}
\]

acts identically on \(W\) and centralizes the fixed curvature.

For \(R\ge0\), let

\[
\mathcal F_F(R)=
\left\{
B\in\operatorname{Herm}_0(n)^d:
[B_i,B_j]=F_{ij},\
\max_i\|B_i\|_{\rm op}\le R
\right\}.
\tag{5}
\]

We assume this set is nonempty; the empty set has an empty net. Define

\[
d_H([B],[B'])
=
\inf_{h\in H}
\max_i\|B_i-hB_i'h^\dagger\|_{\rm op}.
\tag{6}
\]

Compactness of \(H\) makes (6) a metric on its orbit space, including singular orbits. If \(R=0\), the nonempty fiber has one point, so only \(R>0\) requires discussion.

## Explicit finite bound

Put

\[
\begin{aligned}
k&=2nr+d(n-1),\\
D&=\frac{n(n-1)}2+4r+3,\\
J&=(r+1)\,2^{n-1}\,n^{2d},\\
m&=dn^2.
\end{aligned}
\tag{7}
\]

For every \(\epsilon>0\), there are actual tuples \(B^{(1)},\ldots,B^{(M)}\in\mathcal F_F(R)\) whose classes form an \(\epsilon\)-net and satisfy

\[
\boxed{
\log M
\le
\log J+
(k+1)\log\!\left[
16D
\left\{
1+dn^2
\left(1+\frac{\sqrt{2d}\,nR}{\epsilon}\right)
\right\}
\right].
}
\tag{8}
\]

The convention for a net is that every point is at distance at most its mesh from a center.

For \(r>0\), the representative construction gives at most \(J\) rational maps. Each uses at most \(k\) real variables and has coordinate numerators and a common real denominator of degree at most \(D\). Its admissible domain is restricted to row frames, ordered distinct spectral values, the exact fixed-curvature equations, and the radius bound. These restrictions need no separate complexity estimate.

Here is why the count and degree are uniform. There are at most \(n^{2d}\) maximal-spectrum directions and \(2^{n-1}\) ordered multiplicity patterns. A pattern with \(s\) blocks uses \(2nr+d(s-1)\) real variables. The rational unitary completion has \(r+1\) charts and numerator degree at most \(2r+1\), with a common denominator of degree at most \(2r\). Clearing all distinct-eigenvalue gaps uses

\[
\Delta=\prod_{\alpha<\beta}(\lambda_\alpha-\lambda_\beta),
\qquad
\deg\Delta=\frac{s(s-1)}2.
\tag{9}
\]

Conjugating the reconstructed matrices by that unitary completion therefore has numerator degree at most

\[
\frac{s(s-1)}2+4r+3\le D.
\tag{10}
\]

Neither clearing denominators nor the degree bound takes a minimum over their values.

For each representative map, use the \(m=dn^2\) real coordinates consisting of the real diagonal entries and the real and imaginary parts of the upper-triangular entries. Every coordinate lies in \([-R,R]\), and

\[
\max_i\|B_i-B_i'\|_{\rm op}
\le
\left(\sum_i\|B_i-B_i'\|_{\rm HS}^2\right)^{1/2}
\le\sqrt2\,|v(B)-v(B')|_2.
\tag{11}
\]

The rational-image theorem at Euclidean mesh \(\epsilon/\sqrt2\) gives a net for that representative image with logarithmic size at most the second term on the right of (8). It chooses the center of each nonempty grid cell from the actual admissible image. Taking the union over the maps costs \(\log J\).

Every orbit in (5) has at least one of these representatives, and each representative is obtained by an element of \(H\). Passing to the quotient can only decrease the distance between representatives. This proves (8), with actual fixed-curvature centers.

When \(r=0\), a nonempty fiber of the form (3) has zero curvature by the trace condition. Simultaneous diagonalization gives a single linear diagonal representative map in \(d(n-1)\) real variables. Applying the same rational-image theorem proves a bound stronger than (8), so (8) remains valid in this case.

## Why the sign theorem has the required dependence

The primary quantitative input is John Milnor's [On the Betti Numbers of Real Varieties](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor,%20betti%20numbers%20of%20real%20varieties.pdf), *Proceedings of the American Mathematical Society* **15** (1964), Theorem 2. A degree-\(L\) real algebraic set in \(\mathbb R^a\) has total Betti number at most \(L(2L-1)^{a-1}\).

For clarity, the specific consequence used here counts polynomial signs in the \(k\) input variables. Given \(s\) degree-\(D\) polynomials, choose one witness for every realized ternary sign vector and a small positive \(\eta\) that preserves every nonzero witness sign after shifts by \(\pm\eta\). The shifted strict signs encode the original zero signs as well. Set

\[
P(x)=\prod_{\nu=1}^s
(p_\nu(x)-\eta)(p_\nu(x)+\eta).
\tag{12}
\]

Different witness sign vectors require different connected components of \(\{P\ne0\}\). This complement is homeomorphic to the real hypersurface \(zP(x)-1=0\) in \(\mathbb R^{k+1}\), of degree at most \(2sD+1\). Milnor's theorem therefore gives

\[
\#\{\text{realized sign vectors}\}
\le(2sD+1)(4sD+1)^k.
\tag{13}
\]

For a rational coordinate \(p/q\), its relation to an output-grid threshold \(t\) is determined by the signs of \(p-tq\) and \(q\). A Euclidean mesh \(\rho\) inside \([-R,R]^m\) requires at most

\[
s\le m\left(3+\frac{2R\sqrt m}{\rho}\right)
\tag{14}
\]

such polynomials. All have the original rational degree bound \(D\). Equations (13)–(14) yield

\[
\log M_{\rm chart}
\le(k+1)\log\!\left[
16D\left\{1+m\left(1+\frac{R\sqrt m}{\rho}\right)\right\}
\right],
\tag{15}
\]

which is the estimate used in (8). The exact proof, including boundary cells and arbitrary admissible domains, is in the rational-image note.

Thus the large output dimension appears inside a logarithm multiplied by the number of input variables. There is no elimination step that replaces \(k\) by the full matrix-coordinate dimension.

## Simplification and ambient alternative

For fixed \(d\), the quantities in (7) obey

\[
\log J\le C_d n,
\qquad
k+1\le C_d(nr+n),
\qquad
D\le C n^2.
\tag{16}
\]

Inserting these estimates into (8) proves (1). If \(r\log(n+1)\le A n\), then

\[
(nr+n)\log(n+1)
\le A n^2+n\log(n+1)
\le(A+1)n^2,
\tag{17}
\]

where \(\log(n+1)\le n\). This proves (2).

For comparison, direct packing in the \(d(n^2-1)\)-dimensional real normed space \(\operatorname{Herm}_0(n)^d\), with norm \(\max_i\|B_i\|_{\rm op}\), gives

\[
\boxed{
\log M
\le
d(n^2-1)\log\!\left(1+\frac{2R}{\epsilon}\right).
}
\tag{18}
\]

Indeed, a maximal \(\epsilon\)-separated set chosen in the actual fiber has disjoint open norm balls of radius \(\epsilon/2\), all contained in the radius-\(R+\epsilon/2\) ball. Comparing ambient volumes proves (18), and maximality supplies a net with actual centers. This argument is also valid for the quotient because its distance is no larger than the ambient distance.

One may take the smaller of (8) and (18). In particular, no \(n^2\log n\) cost is forced merely by using the ambient matrix norm when \(r\) is large.

## Geometric conclusion and boundary

The conclusion is uniform exact-fiber entropy. It includes singular spectral patterns, arbitrarily small nonzero gaps, arbitrary fixed curvature coefficients, and singular quotient orbits. The admissible image may be much smaller than the whole rational image; this cannot increase the sign count.

The result does not estimate a neighborhood of the fiber, prove coercivity of the commutator potential away from it, or construct a partition with controlled derivatives. It also does not prove a heat-trace comparison. Those steps need their own analytic arguments; the previously missing quantitative covering statement for the bounded exact quotient fiber is now supplied by (8).
