# Rational image gap-free net

A bounded rational image of \(k\) real parameters has a Euclidean net whose logarithmic size is proportional to \(k+1\), with logarithmic dependence on the output dimension and rational degrees. The estimate does not require any lower bound on a denominator, any derivative bound, or any complexity bound for the admissible parameter set.

For positive integers \(k,m,D\), let \(S\subset\mathbb R^k\) be arbitrary and suppose

\[
f:S\longrightarrow[-B,B]^m,\qquad
f_j(x)=\frac{p_j(x)}{q_j(x)},\qquad
\deg p_j,\deg q_j\le D,\qquad q_j(x)\ne0\quad(x\in S).
\tag{1}
\]

Here \(B\ge0\), and different coordinates may have different denominators. For every \(\epsilon>0\), there is an \(\epsilon\)-net with centers in \(f(S)\) satisfying

\[
\boxed{
\log\mathcal N(f(S),|\cdot|_2,\epsilon)
\le
(k+1)\log\!\left[
16D\left\{1+m\left(1+\frac{B\sqrt m}{\epsilon}\right)\right\}
\right].
}
\tag{2}
\]

For an empty set take the empty net; throughout, a logarithmic covering bound is understood for a nonempty set. If \(k=0\) or \(B=0\), every nonempty image consists of one point and the conclusion is immediate. The same bound holds when the rational functions have a common denominator. In fact, the proof gives the more explicit bound (14) below.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction from Milnor's quantitative theorem; it is not an assertion that dimension alone controls entropy.

## Primary input

John Milnor's [On the Betti Numbers of Real Varieties](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor,%20betti%20numbers%20of%20real%20varieties.pdf), *Proceedings of the American Mathematical Society* **15** (1964), 275–280, Theorem 2 on page 275, states the following. If a real algebraic set \(Z\subset\mathbb R^a\) is defined by polynomials of degree at most \(L\ge1\), then

\[
\sum_{\nu\ge0}b_\nu(Z)\le L(2L-1)^{a-1}.
\tag{3}
\]

In particular, its number of connected components obeys the same bound. The theorem applies to noncompact and singular algebraic sets. Only (3), followed by the elementary reductions below, is used.

## Sign count including zero

Let \(P_1,\ldots,P_s\) be real polynomials in \(k\) variables, each of degree at most \(D\ge1\), where \(s\ge1\). Let

\[
\Sigma=
\left\{
\bigl(\operatorname{sgn}P_1(x),\ldots,\operatorname{sgn}P_s(x)\bigr):
x\in\mathbb R^k
\right\}
\subset\{-1,0,1\}^s.
\tag{4}
\]

We claim

\[
\boxed{
|\Sigma|\le(2sD+1)(4sD+1)^k.
}
\tag{5}
\]

There are finitely many possible sign vectors, independently of any algebraic estimate. Select one witness \(x_\sigma\) for every \(\sigma\in\Sigma\). The collection of all nonzero numbers \(P_j(x_\sigma)\) is finite. Choose \(\eta>0\) smaller than the absolute value of every number in that collection; if the collection is empty, choose any positive \(\eta\).

At a witness, the strict signs of the pair \(P_j-\eta,P_j+\eta\) encode the original ternary sign:

\[
\begin{array}{c|ccc}
\operatorname{sgn}P_j&-1&0&1\\ \hline
(\operatorname{sgn}(P_j-\eta),\operatorname{sgn}(P_j+\eta))
&(-1,-1)&(-1,1)&(1,1).
\end{array}
\tag{6}
\]

Consequently, distinct \(\sigma\) yield distinct strict sign vectors of these \(2s\) polynomials. Put

\[
Q(x)=\prod_{j=1}^s(P_j(x)-\eta)(P_j(x)+\eta).
\tag{7}
\]

Each factor is nonzero at every selected witness, so \(Q\) is a nonzero polynomial of degree at most \(2sD\). On a connected component of \(\{Q\ne0\}\), all factors are nonvanishing continuous real functions and hence have constant signs. Thus the number of strict sign vectors realized by the witnesses is at most the number of connected components of \(\{Q\ne0\}\).

The graph construction

\[
\begin{aligned}
\{Q\ne0\}
&\longrightarrow Z_Q\subset\mathbb R^{k+1},\\
x&\longmapsto (x,Q(x)^{-1}),\\
Z_Q&=\{(x,z):zQ(x)-1=0\}
\end{aligned}
\tag{8}
\]

is a homeomorphism, with inverse the first-coordinate projection. Its defining polynomial has degree at most \(2sD+1\). Applying (3) with \(a=k+1\) proves (5). This reduction handles identically zero \(P_j\), constant \(P_j\), and lower-dimensional realizations of sign conditions; no genericity assumption is needed.

The same bound applies to the signs realized on any subset \(S\subset\mathbb R^k\), since restricting a domain cannot create new sign vectors.

## Output grid

Assume \(B>0\). Set

\[
\delta=\frac{\epsilon}{\sqrt m},
\qquad
L=\left\lceil\frac{2B}{\delta}\right\rceil,
\qquad
t_\ell=-B+\frac{2B\ell}{L},
\quad 0\le\ell\le L.
\tag{9}
\]

Thus \(L\ge1\) and consecutive thresholds have separation at most \(\delta\). For every \(j\) use the denominator polynomial \(q_j\) and the \(L+1\) threshold polynomials

\[
p_j-t_\ell q_j,\qquad 0\le\ell\le L.
\tag{10}
\]

There are

\[
s=m(L+2)\le m\left(3+\frac{2B\sqrt m}{\epsilon}\right)
\tag{11}
\]

polynomials, all of degree at most \(D\). At every \(x\in S\), the denominator sign is nonzero, and

\[
\operatorname{sgn}(f_j(x)-t_\ell)
=\operatorname{sgn}(p_j(x)-t_\ell q_j(x))
\operatorname{sgn}q_j(x).
\tag{12}
\]

Therefore a sign vector for the polynomial family (10), together with the denominator signs, determines whether every output coordinate lies at a particular threshold or strictly between two consecutive thresholds. Every resulting output cell has Euclidean diameter at most \(\sqrt m\,\delta=\epsilon\). This statement includes cells on grid boundaries: an equality sign fixes that coordinate exactly.

For each polynomial sign vector actually realized on \(S\), select one parameter \(x_\sigma\in S\), and use \(f(x_\sigma)\) as a net center. Two domain points with the same polynomial sign vector have outputs in the same cell, so the chosen points form an \(\epsilon\)-net. Several sign vectors may select the same output cell or point, which can only reduce the number needed.

The number of sign vectors is bounded by (5). Hence

\[
\mathcal N(f(S),|\cdot|_2,\epsilon)
\le(2sD+1)(4sD+1)^k
\le(4sD+1)^{k+1}.
\tag{13}
\]

Combining with (11) yields

\[
\boxed{
\log\mathcal N(f(S),|\cdot|_2,\epsilon)
\le
(k+1)\log\!\left[
4Dm\left(3+\frac{2B\sqrt m}{\epsilon}\right)+1
\right].
}
\tag{14}
\]

Since \(D,m\ge1\), the expression in brackets is at most the one in (2). This proves the stated bound.

## Matrix application

Represent a Hermitian \(n\times n\) matrix by its \(n\) real diagonal entries and the real and imaginary parts of its strictly upper triangular entries. For \(d\) such matrices there are \(m=dn^2\) real coordinates. If \(v(A)\) is this coordinate vector, then

\[
\max_{1\le i\le d}\|A_i\|_{\mathrm{op}}
\le
\left(\sum_i\|A_i\|_{\mathrm{HS}}^2\right)^{1/2}
\le\sqrt2\,|v(A)|_2.
\tag{15}
\]

If each output matrix has operator norm at most \(R\), each coordinate lies in \([-R,R]\). Apply (2) with \(B=R\) and Euclidean mesh \(\epsilon/\sqrt2\) to obtain an operator-norm \(\epsilon\)-net. A traceless constraint or any additional exact equation is simply a restriction of \(S\), so the selected centers satisfy all original conditions.

Suppose a family of matrix tuples is the union of \(J\) rational images, each with at most \(k\) real input coordinates, output coordinate degrees at most \(D\), and operator radius \(R\). For fixed \(d\), (2) then gives

\[
\boxed{
\log M
\le
\log J+
C_d(k+1)
\left[
\log(D+1)+\log(n+1)
+\log\!\left(\mathrm e+\frac R\epsilon\right)
\right].
}
\tag{16}
\]

No assertion of rational parametrizability is implicit in (16): the number of charts, their real input count, and their rational degree must be established separately. Once supplied, arbitrary restrictions on each chart domain are allowed, including exact commutator equations, singular strata, denominator nonvanishing, and an operator-radius condition.

For example, if those independent chart facts give

\[
\begin{aligned}
k&\le C_0(nr+n),\\
D&\le(n+1)^{C_1},\\
\log J&\le C_2n^2,
\end{aligned}
\tag{17}
\]

then

\[
\boxed{
\log M
\le
C n^2+
C(nr+n)
\left[
\log(n+1)+\log\!\left(\mathrm e+\frac R\epsilon\right)
\right],
}
\tag{18}
\]

with \(C\) depending only on \(d,C_0,C_1,C_2\). Passing from tuples to their quotient by an isometric group action cannot increase distances, so an actual tuple net also covers their quotient image.

## Scope

The denominator coefficients and their smallest values on \(S\) do not appear anywhere in (2). A rational map may vary arbitrarily rapidly near a pole, but the polynomial sign estimate still limits how many bounded output cells its image reaches.

The proof requires an explicit bounded-degree rational image in few real variables. A bare real dimension estimate, a semialgebraic description in the full matrix-coordinate dimension, or an uncontrolled quantifier-elimination construction does not provide that input. The result is a covering estimate only; it supplies no tube-volume, derivative, partition-of-unity, or heat-kernel estimate.
