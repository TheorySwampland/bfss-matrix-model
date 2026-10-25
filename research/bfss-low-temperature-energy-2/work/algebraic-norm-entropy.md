# Algebraic entropy in an arbitrary norm

A real algebraic or basic semialgebraic set of fixed defining degree has covering entropy bounded by an ambient-dimension term plus its real dimension times the logarithm of the scale ratio. This holds in every norm. Strict inequalities retain their dimension advantage, including when their removal would introduce higher-dimensional collision components.

The proof combines the unsimplified Basu–Lerario tube estimate with an \(M\)-ellipsoid and a bounded slack-variable exhaustion. It uses neither a John ellipsoid nor a lower bound on a strict inequality's margin.

## Statement

Let \(K\) be the closed unit ball of any norm on \(\mathbb R^m\). Let

\[
S=\{x\in\mathbb R^m:
f_1(x)=\cdots=f_a(x)=0,
\quad g_1(x)>0,\ldots,g_b(x)>0\},
\tag{1}
\]

where all defining polynomials have degree at most \(D\). The number \(a\) of equalities is arbitrary and finite. Suppose \(\dim_{\mathbb R}S\le k\le m\), and put \(D_*=\max(D,2)\). For a set \(A\), write \(P_K(\varepsilon;A)\) for the supremum of the cardinalities of finite subsets whose distinct points have \(K\)-distance greater than \(\varepsilon\). Let \(N_K^{\mathrm{in}}(\varepsilon;A)\) denote the covering number by radius-\(\varepsilon\) balls with centers in \(A\).

There is an absolute constant \(A_0\ge1\) such that, for every \(R>0\), \(\varepsilon>0\), and center \(x_0\),

\[
\boxed{
\begin{aligned}
P_K(\varepsilon;S\cap(x_0+RK))
&\le4A_0^m(8D_*)^{m+b}
\left(2+\frac{8\sqrt2R}{\varepsilon}\right)^k,\\
N_K^{\mathrm{in}}(\varepsilon;S\cap(x_0+RK))
&\le4A_0^m(8D_*)^{m+b}
\left(2+\frac{8\sqrt2R}{\varepsilon}\right)^k.
\end{aligned}}
\tag{2}
\]

In particular,

\[
\boxed{
\log N_K^{\mathrm{in}}(\varepsilon;S\cap(x_0+RK))
\le C_D(m+b)+k\log\left(1+\frac R\varepsilon\right),}
\tag{3}
\]

with a constant independent of the norm, coefficients, number of equalities, and dimension. The same bound holds for packing. For \(b=0\), the factor \(\sqrt2\) can be removed and \(D_*\) replaced by \(\max(D,1)\).

Weak polynomial inequalities can be included as well, with one slack coordinate each and no positive exhaustion parameter for those coordinates. Finite Boolean combinations can be split into at most \(3^b\) sign conditions, adding only \(b\log3\) to the entropy bound when \(b\) counts the polynomials whose signs occur.

## Euclidean algebraic packing

The first input is [Basu–Lerario, Theorem 3.2, equation (3.2), printed page 10](https://arxiv.org/pdf/2104.05053). For a real algebraic set \(Z\subset\mathbb R^m\) of real dimension at most \(k\), defined by finitely many polynomials of degree at most \(D\ge1\), it gives

\[
\frac{\operatorname{vol}\{x\in B(p,\sigma):
\operatorname{dist}_2(x,Z)\le t\}}
{\operatorname{vol}B(p,\sigma)}
\le
4\sum_{i=0}^{k}\binom m{m-k+i}
\left(\frac{4Dt}{\sigma}\right)^{m-k+i}
\left(1+\frac t\sigma\right)^{k-i}.
\tag{4}
\]

There is no smoothness assumption. Keeping the binomial sum is essential here; the paper's later simplified bound is suited to a different dependence on dimension.

Take any finite \(\varepsilon\)-separated subset of \(Z\cap B(p,R)\), of cardinality \(L\). Its open balls of radius \(t=\varepsilon/2\) are disjoint, lie in \(B(p,R+t)\), and belong to the \(t\)-neighborhood of \(Z\). Apply (4) with \(\sigma=R+t\), and divide by the volume of one small ball. On substituting \(j=k-i\), this gives exactly

\[
\begin{aligned}
L
&\le4\sum_{j=0}^{k}\binom mj(4D)^{m-j}
\left(2+\frac{2R}{\varepsilon}\right)^j\\
&\le4(8D)^m
\left(2+\frac{2R}{\varepsilon}\right)^k.
\end{aligned}
\tag{5}
\]

The last step uses \(\sum_{j=0}^k\binom mj\le2^m\). Thus the entire dimension-dependent combinatorial factor costs only an exponential in \(m\). In particular, no factor \(m\) remains inside the scale ratio raised to \(k\).

A maximal separated subset is an internal net. The finite upper bound in (5) guarantees that the greedy construction of such a net terminates even when the bounded set is not closed. Therefore (5) bounds both Euclidean packing and internal covering numbers.

## Strict inequality

First prove the Euclidean version of (2) for the set (1), in a ball \(B(p,R)\). If \(b=0\), use (5). Suppose \(b>0\), and define

\[
L_j=\max_{x\in B(p,R)}|g_j(x)|.
\tag{6}
\]

If \(L_j=0\), that polynomial vanishes on a ball and hence identically, making \(S\) empty. Otherwise all \(L_j>0\). For any \(\delta>0\), introduce the real algebraic set \(Z_\delta\subset\mathbb R^{m+b}\) defined by

\[
f_\ell(x)=0,
\qquad
\frac b{R^2}z_j^2=\frac{g_j(x)}{L_j}-\delta,
\qquad 1\le j\le b.
\tag{7}
\]

These equations have degree at most \(D_*\). The global projection of \(Z_\delta\) to its \(x\)-coordinates is

\[
\{x:f_\ell(x)=0,\quad g_j(x)/L_j\ge\delta\text{ for every }j\}
\subset S.
\tag{8}
\]

Every projection fiber contains at most \(2^b\) points. The elementary finite-fiber dimension theorem for semialgebraic maps consequently gives

\[
\dim_{\mathbb R}Z_\delta\le\dim_{\mathbb R}S\le k.
\tag{9}
\]

This is a global dimension statement, so it can be used in (4). It would not follow merely by allowing \(g_j\ge0\): zero-margin fibers can have larger dimension.

Now take any finite \(\varepsilon\)-separated subset \(F\subset S\cap B(p,R)\). All its normalized strict margins are positive. Choose \(\delta>0\) smaller than their minimum. Every point of \(F\) has a lift to \(Z_\delta\); choose one lift for each point. Since \(g_j(x)/L_j\le1\) on the ball, the lifts satisfy

\[
\sum_{j=1}^b z_j^2\le R^2,
\qquad
(x,z)\in B((p,0),\sqrt2R).
\tag{10}
\]

Projection to \(x\) is nonexpanding for Euclidean distance, so the lifted points remain \(\varepsilon\)-separated. Applying (5) in ambient dimension \(m+b\), to the algebraic set \(Z_\delta\), proves

\[
P_2(\varepsilon;S\cap B(p,R))
\le4(8D_*)^{m+b}
\left(2+\frac{2\sqrt2R}{\varepsilon}\right)^k.
\tag{11}
\]

The bound is independent of \(\delta\), so it applies to every finite packing of the original strict set. This avoids taking an algebraic closure or imposing a uniform positive gap. No reciprocal-gap coordinate is introduced. The factor \(R/\sqrt b\) implicit in (7) ensures that adding \(b\) slack coordinates costs no \(\sqrt b\) in the radius.

For a weak inequality, first discard it if its polynomial vanishes identically. Otherwise replace its corresponding right side in (7) by \(g_j(x)/L_j\), with no subtraction of \(\delta\). Projection then preserves that weak inequality exactly. The same finite-fiber and bounded-lift argument applies.

## Norm transfer

The second input is the \(M\)-ellipsoid covering theorem. [Dadush–Vempala, Theorem 1.1, PDF page 2](https://homepages.cwi.nl/~dadush/papers/m-ellipsoid.pdf), gives an ellipsoid \(E\) for which

\[
N(K,E)N(E,K)\le A_0^m.
\tag{12}
\]

Here \(N(A,B)\) counts arbitrary translates of \(B\) covering \(A\), as defined on the preceding page. The theorem is also available in its [published primary version](https://pmc.ncbi.nlm.nih.gov/articles/PMC3845196/). Only the covering assertion is used, with an absolute \(A_0\). Recenter \(E\) at the origin without changing either covering number, and write \(E=T B_2^m\) with \(T\) invertible.

Cover \(x_0+RK\) by \(N(K,E)\) translates \(p+RE\). In each such ellipsoid apply the affine transformation \(x=p+Ty\). It preserves the degree bound, the number of inequalities, and the real dimension of the global set \(S\). The transformed portion is contained in \(R B_2^m\). By (11), it has an internal net at Euclidean radius \(\rho=\varepsilon/4\) containing at most

\[
4(8D_*)^{m+b}
\left(2+\frac{8\sqrt2R}{\varepsilon}\right)^k
\tag{13}
\]

points. Returning to the original coordinates gives a cover by translates of \(\rho E\). Cover each of those by \(N(E,K)\) translates of \(\rho K\).

The final sets have \(K\)-diameter at most \(2\rho=\varepsilon/2\). Consequently each contains at most one point of an \(\varepsilon\)-separated subset of the target, proving the packing bound in (2). For internal covering, discard final balls that do not meet the target and choose one target point from each remaining ball. Recentering increases their radius to at most \(2\rho\le\varepsilon\), proving the second part of (2).

The two covering costs multiply to (12); no norm-comparison factor enters the scale in (13). Taking logarithms, using \(k\le m\), and absorbing the fixed factor \(2+8\sqrt2\) proves (3).

## Matrix slice application

For a real vector space of Hermitian matrix tuples, \(K=\{B:\max_i\|B_i\|_{\mathrm{op}}\le1\}\) is a symmetric convex norm ball. Rectangular matrix variables with their operator norm and scalar variables with their maximum norm can be included by taking a product norm. Restricting to traceless matrices simply changes the ambient real vector space.

Suppose a canonical slice has ambient dimension \(m\le c_1n^2\), real dimension \(k\le c_2(nr+n)\), defining equations of degree at most two, and at most \(b\le c_3n\) strict linear inequalities. Equation (3) yields directly

\[
\boxed{
\log N_K^{\mathrm{in}}(\varepsilon;S\cap RK)
\le Cn^2+C(nr+n)\log\left(1+\frac R\varepsilon\right).}
\tag{14}
\]

The constants depend only on the fixed spatial dimension and the displayed structural constants. There is no \((nr+n)\log n\) term. A finite union of slices contributes the logarithm of its label count. Any subsequent quotient-map or atlas statement must still establish its own metric comparison, but no Euclidean-to-operator-norm loss is needed in the entropy theorem itself.
