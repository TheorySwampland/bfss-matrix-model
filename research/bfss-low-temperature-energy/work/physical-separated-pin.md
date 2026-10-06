# Physical separated pin

The separated Gaussian Gram pin on the original full physical space is exactly an invariant quartic multiplication form after restriction to gauge singlets. Its mixed Haar variance isolates the single-trace moment responsible for the current \(O(n)\) allowance. An additional actual-Gibbs bound on that moment would improve the separation cost to \(O(1)\); that bound remains conditional, and the original interaction and physical heat trace are not factorized.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) fix the objective, physical Hilbert space, and normalization. The completed [pin transport theorem](corner-gram-pin-transport.md) supplies the fourth projection moment and exact recorded-reference identities. The [original derivation](../msg/pin-twirl-derivation18.md) and [independent review](physical-separated-pin-review.md) record the calculation. All thirteen equations, the exceptional rank pair, the closed physical form identity, and the constants below passed independent review.

## Mixed fourth moment

Let N>n>=2, d=N²−1, alpha=(n²−1)/d, and let P be a Haar rank-n complex projection. For traceless Hermitian X,Y, put

\[
g_P(X,Y)=\operatorname{Tr}(PXPY)
-\frac1n\operatorname{Tr}(PX)\operatorname{Tr}(PY),
\qquad \mathbb E g_P(X,Y)=\alpha\operatorname{Tr}(XY).
\tag{1}
\]

The quantity is real. Define four coefficients a,b,c,e by

\[
\operatorname{Var}g_P(X,Y)
=a\operatorname{Tr}(X^2)\operatorname{Tr}(Y^2)
+b(\operatorname{Tr}XY)^2
+c\operatorname{Tr}(X^2Y^2)
+e\operatorname{Tr}(XYXY).
\tag{2}
\]

For N>=4, set Delta=(N²−9)(N²−4) and

\[
\begin{aligned}
P_a&=N^3n-N^2n^2+4N^2-4Nn-6n^2-6,\\
P_b&=N^5n-5N^4n^2+8N^4-3N^3n
+17N^2n^2-20N^2+26Nn+12n^2+12,\\
P_c&=N^3n^2-2N^3-4N^2n+Nn^2-2N+6n,\\
P_e&=N^3n^2-N^3-N^2n-4Nn^2-N-6n.
\end{aligned}
\tag{3}
\]

Then the exact coefficients are

\[
a=\frac{(N-n)(n^2-1)P_a}{N^2n\Delta d},\quad
b=\frac{(N-n)(n^2-1)P_b}{N^2n\Delta d^2},\quad
c=\frac{2(N-n)(n^2-1)P_c}{N^2n\Delta d},\quad
e=\frac{2(N-n)(n^2-1)P_e}{N^2n\Delta d}.
\tag{4}
\]

To reproduce the calculation, contract the completed fourth projection moment against X tensor Y tensor X tensor Y and the extra permutations (12)(34), (12), and 1 with weights 1, −2/n, 1/n². The trace classes are respectively Tr(X²)Tr(Y²), (Tr XY)², Tr(X²Y²), and Tr(XYXY). For the five partitions (4),(31),(22),(211),(1111), the character sums before multiplying by f^lambda h_lambda(n)/(24 h_lambda(N)) are

| Partition | a | b before centering | c | e |
| --- | --- | --- | --- | --- |
| (4) | (n−1)²/n² | 2(n−1)²/n² | 4(n−1)²/n² | 2(n−1)²/n² |
| (31) | −(n−1)²/n² | 2(n²−1)/n² | 4(n−1)/n² | 2(n²−1)/n² |
| (22) | 2(n²+1)/n² | 4(n²+1)/n² | −4/n | 4/n |
| (211) | −(n+1)²/n² | 2(n²−1)/n² | 4(n+1)/n² | −2(n²−1)/n² |
| (1111) | (n+1)²/n² | 2(n+1)²/n² | −4(n+1)²/n² | −2(n+1)²/n² |

Subtract alpha² only in the b column. The dimensions and hook polynomials are exactly those in the completed source. Enumerating all 24 permutations and simplifying rationally with SymPy gives (4); a+b and c+e reproduce the two independently audited scalar coefficients when Y=X. At the omitted pair (N,n)=(3,2), use only the four partitions present at N=3. The resulting valid coefficients are

\[
(a,b,c,e)=\left(\frac{23}{720},-\frac{77}{2880},
\frac1{90},\frac{13}{180}\right).
\tag{5}
\]

The trace identities in dimension three can make a coefficient representation nonunique; (5) is the direct valid contraction and involves no singular substitution in (4).

## Physical compression

For the nine-matrix tuple put S=sum_I X_I² and keep the original full-rank Q, Q_A and Q_B. The extra separated pin is the nonnegative scalar function

\[
\mathcal V_{\rm sep}
=\frac{\kappa N^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|_{\rm F}^2.
\tag{6}
\]

It is independent of the Gaussian center. Its gauge average is the following explicit invariant polynomial:

\[
\boxed{
\mathcal W_{N,n}(X)
=\frac\kappa{\alpha(1-\alpha)}
\left[aN^2(\operatorname{tr}Q)^2+bN^2\|Q\|_{\rm F}^2
+(c+e)\operatorname{Tr}S^2-\frac{2e}{N}V_N(X)\right]\ge0.
}
\tag{7}
\]

Indeed sum_{I,J} Tr(X_I² X_J²)=Tr S², while the ordered-pair BFSS normalization gives

\[
\sum_{I,J}\operatorname{Tr}(X_IX_JX_IX_J)
=\operatorname{Tr}S^2-\frac2N V_N.
\tag{8}
\]

Summing (2) therefore gives (7), including its factor N² from Q and its negative commutator-potential term. Nonnegativity is inherited from the original squared norm, not from the individual invariant coefficients.

For physical vectors, multiplication by a scalar function followed by singlet projection is multiplication by its gauge average: the fermionic gauge action cancels against equivariance of the vector. This proves the identity of restricted quadratic forms

\[
(H_{N,m}+U_j+\mathcal V_{\rm sep})|_{\rm phys}
=H_{N,m}+U_j+\mathcal W_{N,n}.
\tag{9}
\]

The nonnegative sums are first equal on invariant smooth compact vectors and then as closed multiplication-form additions. No projection is interchanged with exponentiation. Thus the genuine separated reference of the completed theorem is exactly the Gibbs state of the invariant right side of (9); it is still a full-rank physical reference.

## Sharper moment allowance

For every allowed rank, the coefficients satisfy the sufficient bounds

\[
0\le\frac a{\alpha(1-\alpha)}\le\frac5{N^2},\qquad
\frac b{\alpha(1-\alpha)}\le\frac{10}{N^2},\qquad
0\le\frac{c+e}{\alpha(1-\alpha)}\le\frac{13n}{N^2},
\qquad e\ge0.
\tag{10}
\]

Here no lower bound on b is needed. For N>=4, Delta>=21N⁴/64. The concave polynomial P_a is positive at n=2 and n=N−1, where it is respectively 2(N−3)(N²+3N+5) and (N−3)(N−2)². Also P_a<=N³n+4N²<=(3/2)N³n, giving the constant 5. For b, drop only its negative terms and divide P_b by N⁵n. The resulting upper bound is at most

\[
1+1+\frac{17}{16}+\frac{26}{256}
+\frac{12}{256}+\frac{12}{2048}
=\frac{6588}{2048}<\frac{210}{64},
\tag{11}
\]

which gives the constant 10. The completed scalar calculation supplies c+e with numerator P_B=2N²n²−3N²−5Nn−3n²−3>=0. Using P_B<=2N²n² gives (c+e)/[alpha(1−alpha)]<=256n/(21N²)<13n/N². Finally P_e is increasing in n>=2, and P_e at n=2 is 3N³−2N²−17N−12, which is positive and increasing for N>=4. The exceptional pair is checked directly from (5).

Equations (7) and (10), with V_N>=0 and ||Q||_F²<=(tr Q)², prove the pointwise invariant bound

\[
\boxed{
0\le\mathcal W_{N,n}
\le\kappa\left[15(\operatorname{tr}Q)^2
+\frac{13n}{N^2}\operatorname{Tr}S^2\right].
}
\tag{12}
\]

Every original Gaussian branch is invariant, and forgotten multiplication moments agree with those of the actual Gibbs state. Consequently its average separation cost obeys the right side of (12) in the actual original Gibbs expectation. The completed fourth-radius bound alone still gives O(n), because Tr S²<=(Tr S)²=N²(tr Q)². The potential improvement is isolated: an additional actual-state estimate

\[
\langle\operatorname{Tr}(\sum_I X_I^2)^2\rangle_\rho
\le C_S N
\tag{13}
\]

would make this entire average O(1), uniformly over all N>n. At resolution 1/N, the recorded separated-reference divergence would then be O(1), its corner-normalized error O(n⁻²), and its same-rank pressure difference O(N⁻²). A weaker power gain N^(2−delta), delta>0, would already improve the nearly full-corner separation allowance to O(N^(1−delta)), plus a constant.

Equation (13) has not been proved here for actual Gibbs states. Gauge invariance, bounded normalized total radius moments, and an O(N²) energy bound alone do not imply it. Nor does (9) factor the remaining original interaction or its constrained heat trace. This calculation makes the missing trace moment explicit without replacing it by an independence assumption.
