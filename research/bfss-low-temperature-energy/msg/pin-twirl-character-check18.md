# Pin twirl character check

Lacia independently audited equations (1)–(5), “Mixed fourth moment,” of [the pin twirl derivation](pin-twirl-derivation18.md), after reading the full derivation. The inherited [entry](../ENTRY.md) and [problem](../input/problem.md) fix the scope. The established fourth-projection-moment and hook-content formulas in [corner Gram pin transport](../work/corner-gram-pin-transport.md) are used as dependencies. The mixed contractions, character sums, rational coefficients, and exceptional rank pair were independently recomputed; the root's scratch program was not read.

**Verdict:** equations (1)–(5) and the complete mixed-contraction table pass. All four symbolic differences between the independently generated coefficients and equation (4) vanish identically. Direct rank-three contraction gives exactly equation (5), with no singular continuation of the rank-four formula. This review does not audit the subsequent physical compression or coefficient bounds.

## Mean and reality

For Hermitian \(X,Y\), define the traceless Hermitian compressions

\[
X_P=PXP-\frac{\operatorname{Tr}(PX)}nP,
\qquad
Y_P=PYP-\frac{\operatorname{Tr}(PY)}nP.
\]

Then \(g_P(X,Y)=\operatorname{Tr}(X_PY_P)\) is real. Writing \(d=N^2-1\), the second projection moment is

\[
\mathbb E P^{\otimes2}=A I+B V_{(12)},
\qquad
A=\frac{n(nN-1)}{Nd},
\qquad B=\frac{n(N-n)}{Nd}.
\]

These coefficients follow by taking the ordinary trace and the trace after multiplication by \(V_{(12)}\), giving \(N^2A+NB=n^2\) and \(NA+N^2B=n\). Tracelessness then gives

\[
\mathbb E\operatorname{Tr}(PXPY)=A\operatorname{Tr}(XY),
\qquad
\mathbb E[\operatorname{Tr}(PX)\operatorname{Tr}(PY)]
=B\operatorname{Tr}(XY).
\]

Thus \(\mathbb Eg_P=(A-B/n)\operatorname{Tr}(XY)=\alpha\operatorname{Tr}(XY)\), with \(\alpha=(n^2-1)/d\), as in (1).

## Independent character table

Use conjugacy-class order \(1^4,\ 21^2,\ 2^2,\ 31,\ 4\). The standard representation has character equal to the number of fixed letters minus one. Tensoring it with sign gives the \((211)\) character. The action on the three pair partitions of four letters, after deleting its constant line, gives the two-dimensional \((22)\) representation. These constructions, together with the trivial and sign representations, give

| Partition | \(1^4\) | \(21^2\) | \(2^2\) | \(31\) | \(4\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \((4)\) | 1 | 1 | 1 | 1 | 1 |
| \((31)\) | 3 | 1 | −1 | 0 | −1 |
| \((22)\) | 2 | 0 | 2 | −1 | 0 |
| \((211)\) | 3 | −1 | −1 | 0 | 1 |
| \((1111)\) | 1 | −1 | 1 | 1 | −1 |

The class sizes are \(1,6,3,8,6\); their weighted character inner products verify that these are five inequivalent irreducibles. Their dimensions are \(1,3,2,3,1\), respectively. Thus the table does not rely on the mixed-contraction values being audited.

## Decisive permutation contraction

Put \(\mathcal X=X\otimes Y\otimes X\otimes Y\), and let \(t_A=(12)(34)\), \(t_B=(12)\). Squaring the uncentered compression contracts the fourth projection moment with

\[
\mathcal X\left(V_{t_A}-\frac2nV_{t_B}+\frac1{n^2}I\right).
\]

For a resulting permutation \(\rho\), every cycle of length one gives a zero factor because \(X,Y\) are traceless. The nine surviving permutations divide into the following four trace classes:

| Label | Trace invariant | Resulting permutation \(\rho\) |
| --- | --- | --- |
| \(a\) | \(\operatorname{Tr}(X^2)\operatorname{Tr}(Y^2)\) | \((13)(24)\) |
| \(b\) | \((\operatorname{Tr}XY)^2\) | \((12)(34),\ (14)(23)\) |
| \(c\) | \(\operatorname{Tr}(X^2Y^2)\) | \((1243),\ (1342),\ (1324),\ (1423)\) |
| \(e\) | \(\operatorname{Tr}(XYXY)\) | \((1234),\ (1432)\) |

A convention reversing every cycle gives the same trace classes here. For any irreducible character \(\chi\), the coefficient of a class is the sum over its listed \(\rho\) of

\[
\chi(t_A\rho)-\frac2n\chi(t_B\rho)+\frac1{n^2}\chi(\rho).
\]

Independent enumeration of the products gives the following class-count table. Entries list conjugacy classes with multiplicity; the last column concerns \(\rho\) itself.

| Trace class | \(t_A\rho\) | \(t_B\rho\) | \(\rho\) |
| --- | --- | --- | --- |
| \(a\) | \(2^2\) | \(4\) | \(2^2\) |
| \(b\) | \(1^4+2^2\) | \(21^2+4\) | \(2(2^2)\) |
| \(c\) | \(2(21^2)+2(4)\) | \(2(31)+2(2^2)\) | \(4(4)\) |
| \(e\) | \(2(21^2)\) | \(2(31)\) | \(2(4)\) |

In particular, writing \(\chi_1,\chi_2,\chi_{22},\chi_3,\chi_4\) for the five character values,

\[
\begin{aligned}
K_a&=(1+n^{-2})\chi_{22}-2n^{-1}\chi_4,\\
K_b&=\chi_1+\chi_{22}-2n^{-1}(\chi_2+\chi_4)+2n^{-2}\chi_{22},\\
K_c&=2\chi_2+2\chi_4-4n^{-1}(\chi_3+\chi_{22})+4n^{-2}\chi_4,\\
K_e&=2\chi_2-4n^{-1}\chi_3+2n^{-2}\chi_4.
\end{aligned}
\]

Substituting the independently derived characters yields

| Partition | \(K_a\) | \(K_b\) | \(K_c\) | \(K_e\) |
| --- | --- | --- | --- | --- |
| \((4)\) | \((n-1)^2/n^2\) | \(2(n-1)^2/n^2\) | \(4(n-1)^2/n^2\) | \(2(n-1)^2/n^2\) |
| \((31)\) | \(-(n-1)^2/n^2\) | \(2(n^2-1)/n^2\) | \(4(n-1)/n^2\) | \(2(n^2-1)/n^2\) |
| \((22)\) | \(2(n^2+1)/n^2\) | \(4(n^2+1)/n^2\) | \(-4/n\) | \(4/n\) |
| \((211)\) | \(-(n+1)^2/n^2\) | \(2(n^2-1)/n^2\) | \(4(n+1)/n^2\) | \(-2(n^2-1)/n^2\) |
| \((1111)\) | \((n+1)^2/n^2\) | \(2(n+1)^2/n^2\) | \(-4(n+1)^2/n^2\) | \(-2(n+1)^2/n^2\) |

Every entry agrees with the draft. This enumeration also proves that the four trace terms in (2) exhaust the contraction; no omitted traceless degree-four term survives.

## Rational coefficient

For \(N\ge4\), put

\[
t_\lambda=\frac{f^\lambda h_\lambda(n)}{24h_\lambda(N)}.
\]

The hook-content products \(h_\lambda(z)=\prod_{(i,j)\in\lambda}(z+j-i)\) are

\[
\begin{array}{c|l}
(4)&z(z+1)(z+2)(z+3)\\
(31)&z(z-1)(z+1)(z+2)\\
(22)&z^2(z^2-1)\\
(211)&z(z-1)(z-2)(z+1)\\
(1111)&z(z-1)(z-2)(z-3).
\end{array}
\]

Thus the exact coefficient construction is

\[
a=\sum_\lambda t_\lambda K_{\lambda,a},
\quad b=\sum_\lambda t_\lambda K_{\lambda,b}-\alpha^2,
\quad c=\sum_\lambda t_\lambda K_{\lambda,c},
\quad e=\sum_\lambda t_\lambda K_{\lambda,e}.
\]

Only \(b\) is centered, because the squared mean is \(\alpha^2(\operatorname{Tr}XY)^2\). With \(\Delta=(N^2-9)(N^2-4)\) and \(d=N^2-1\), exact rational simplification gives

\[
\begin{aligned}
\frac{N^2n\Delta d}{(N-n)(n^2-1)}a
&=N^3n-N^2n^2+4N^2-4Nn-6n^2-6,\\
\frac{N^2n\Delta d^2}{(N-n)(n^2-1)}b
&=N^5n-5N^4n^2+8N^4-3N^3n
+17N^2n^2-20N^2+26Nn+12n^2+12,\\
\frac{N^2n\Delta d}{2(N-n)(n^2-1)}c
&=N^3n^2-2N^3-4N^2n+Nn^2-2N+6n,\\
\frac{N^2n\Delta d}{2(N-n)(n^2-1)}e
&=N^3n^2-N^3-N^2n-4Nn^2-N-6n.
\end{aligned}
\]

These are exactly the four polynomials and prefactors in (3)–(4). The calculation was implemented independently in `/tmp/bfss-pin-character-check18.py` and run with `uv run --with sympy python`; it generated all 24 permutations, formed characters from the letter and pairing actions, generated hook products directly from partition boxes, and checked all four rational differences as zero. No numerical approximation or sample-rank interpolation was used. The explicit tables and finite sums above make the calculation reproducible without that temporary file.

Setting \(Y=X\) merges the first two columns and the last two columns, yielding the two scalar fourth-moment trace classes. The character sums consequently reproduce the established scalar contraction before any rational simplification; this is a consistency check, not the derivation of the mixed terms.

## Exceptional rank pair

At \((N,n)=(3,2)\), omit \((1111)\), which is absent from the rank-three Schur–Weyl decomposition. The remaining weights are

\[
(t_{(4)},t_{(31)},t_{(22)},t_{(211)})
=\left(\frac1{72},\frac1{40},\frac1{72},0\right).
\]

The final weight vanishes because \(h_{(211)}(2)=0\), so only three nonzero terms remain. Substitution of \(n=2\) in the independently derived table gives the uncentered coefficient vector

\[
\begin{aligned}
(a,b_{\rm raw},c,e)
&=\frac1{72}\left(\frac14,\frac12,1,\frac12\right)
+\frac1{40}\left(-\frac14,\frac32,1,\frac32\right)
+\frac1{72}\left(\frac52,5,-2,2\right)\\
&=\left(\frac{23}{720},\frac{41}{360},\frac1{90},\frac{13}{180}\right).
\end{aligned}
\]

Here \(\alpha=3/8\), so \(b=41/360-9/64=-77/2880\). This proves exactly (5).

For completeness, the dimension-three nonuniqueness warning is justified by polarization of the traceless \(3\times3\) identity \(\operatorname{Tr}Z^4=(\operatorname{Tr}Z^2)^2/2\):

\[
\operatorname{Tr}(X^2)\operatorname{Tr}(Y^2)
+2(\operatorname{Tr}XY)^2
=4\operatorname{Tr}(X^2Y^2)+2\operatorname{Tr}(XYXY).
\]

It permits different four-coefficient presentations of the same polynomial. The displayed exceptional coefficients remain a direct valid contraction and do not rely on choosing a representative by a singular limit.
