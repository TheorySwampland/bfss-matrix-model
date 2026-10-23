# Fermion cubic-score Ward identity

The actual angular singlet law satisfies an exact fourth-moment identity that separates triples contained in a semicircle from triples that surround the circle. The identity also holds on the properly defined clustered angular chamber, whose boundary lies in the zero set of the density. This Ward argument does not itself improve the earlier \(O(N^{5/2})\) variance estimate; the subsequent [global antipodal argument](fermion-global-antipodal-bound.md) proves the extensive bound by a different comparison.

The [entry](../ENTRY.md) was read in full. All normalization follows [fermion Casimir character](fermion-casimir-character.md); the geometric reduction to a uniform pair moment is in [fermion antipodal moment](fermion-antipodal-moment.md). These deductions have not undergone independent review.

## Definition

Put \(d=N^2-1\), \(x_{ij}=(\theta_i-\theta_j)/2\), and

\[
t_{ij}=\tan x_{ij},\qquad
u_i=\sum_{j\ne i}t_{ij},\qquad
v_i=\sum_{j\ne i}t_{ij}^3,
\]

\[
T_2=\sum_{i<j}t_{ij}^2,\qquad
T_4=\sum_{i<j}t_{ij}^4,\qquad
R=\frac14\sum_i u_i^2.
\tag{1}
\]

The probability density on the trace-zero angle space is

\[
d\nu_N\propto
\prod_{i<j}|2\sin x_{ij}|^2|2\cos x_{ij}|^{16}\,d\theta.
\tag{2}
\]

Writing \(b_i=\sum_{j\ne i}\cot x_{ij}\), its logarithmic gradient is \(b-8u\). Both \(u\) and \(v\) are tangent to the trace-zero space, because their component sums vanish. Thus their Euclidean divergences can be computed in the ambient coordinates.

For each unordered triple \(i<j<k\), use the cyclic values

\[
a=t_{ij},\qquad b=t_{jk},\qquad c=t_{ki},
\qquad s_1=a+b+c,\qquad s_2=ab+bc+ca.
\tag{3}
\]

Away from the cosine zeros, the tangent addition identity gives \(abc=s_1\). The quantities \(s_1^2\) and \(s_2\) do not depend on the chosen cyclic orientation. A sum over triples below contains each unordered triple once.

## Exact identity

The identity is

\[
\boxed{
13\,\mathbb E_{\nu_N}
\left[T_4+\sum_{i<j<k}s_2^2\right]
+7\,\mathbb E_{\nu_N}
\sum_{i<j<k}s_1^2(1-s_2)
=10\,\mathbb E_{\nu_N}R
=\frac{Nd}{6}.
}
\tag{4}
\]

Here the last equality uses the already established exact mean \(\mathbb E R=Nd/60\).

To prove (4), first differentiate the cubic score:

\[
\operatorname{div}v=3(T_2+T_4).
\tag{5}
\]

Its diagonal contractions with \(u\) and \(b\) give \(2T_4\) and \(2T_2\), respectively. For a triple, the mixed contractions are

\[
\begin{aligned}
P(a,b,c)&=-\sum_{\mathrm{sym}}a^3b
=2s_2^2+s_1^2(1-s_2),\\
Q(a,b,c)&=-\sum_{\mathrm{sym}}\frac{a^3}{b}
=3s_2^2-5s_2+s_1^2(1-s_2)\\
&=P+s_2^2-5s_2.
\end{aligned}
\tag{6}
\]

In the symmetric sums, all six ordered distinct pairs appear. The formula for \(Q\) is first obtained when \(abc\ne0\) and extends through an ordinary collision by continuity of the summed expression. For example, if \(p_j=a^j+b^j+c^j\), then

\[
\sum_{\mathrm{sym}}a^3b=s_1p_3-p_4,
\qquad
\sum_{\mathrm{sym}}\frac{a^3}{b}
=p_4-\frac{p_5}{s_1}.
\]

Newton's identities, with \(abc=s_1\), give (6). Consequently,

\[
v\cdot u=2T_4+\sum P,
\qquad
v\cdot b=2T_2+\sum Q.
\tag{7}
\]

Integration of \(\operatorname{div}(v\nu_N)\) now gives

\[
0=5T_2-13T_4+\sum(s_2^2-5s_2-7P)
\quad\text{after expectation}.
\tag{8}
\]

The elementary root contraction

\[
\sum_{i<j<k}s_2=T_2-2R
\tag{9}
\]

reduces (8) to (4).

The integrations are legitimate for (2). At a cosine zero, \(v\) has at most a third-order pole and the density has a sixteenth-order zero, so the flux vanishes. At a collision, the normal component \(v_i-v_j\) vanishes linearly, while the squared sine factor suppresses the flux. Removing small neighborhoods of the walls and then passing to the limit also controls their intersections. These are the same actual-density cutoff integrations used for the lower-score identities; no pointwise inverse-covariance estimate is used.

## Triple sign

A triple contained in an open semicircle has \(s_2<0\). Indeed, after ordering lifts in that semicircle, take positive \(x,y\) with \(xy<1\); its cyclic tangent values are \(-x,-y,(x+y)/(1-xy)\). Then

\[
s_2
=xy-\frac{(x+y)^2}{1-xy}<0.
\tag{10}
\]

A nondegenerate triple not contained in an open semicircle has three circular gaps smaller than \(\pi\). Its cyclic tangent values all have the same sign. Their absolute values \(A,B,C>0\) obey \(ABC=A+B+C\). The arithmetic-geometric mean inequality gives

\[
A+B+C\ge3\sqrt3,
\qquad
s_2=AB+BC+CA\ge9.
\tag{11}
\]

Thus the coefficient \(1-s_2\) in (4) is positive on the first class and negative on the second. Let \(\mathcal G\) and \(\mathcal B\) denote these two classes of triples in each configuration. The global identity can equivalently be written

\[
\begin{aligned}
13\,\mathbb E\left[T_4+\sum s_2^2\right]
+7\,\mathbb E\sum_{\mathcal G}s_1^2(1-s_2)
={}&\frac{Nd}{6}
+7\,\mathbb E\sum_{\mathcal B}s_1^2(s_2-1).
\end{aligned}
\tag{12}
\]

Every displayed term on either side of (12) is nonnegative. The identity isolates a definite weighted contribution from triples that surround the circle; their unweighted probability alone would not control it.

## Clustered chamber

A fixed, externally chosen semicircle has artificial endpoint boundaries where the density need not vanish. Integration by parts after imposing that restriction would require boundary terms.

There is a different, valid restriction. On ordered trace-zero lifts, define

\[
\mathcal D_N=
\left\{\theta_1<\cdots<\theta_N,
\quad\sum_i\theta_i=0,
\quad\theta_N-\theta_1<\pi\right\}.
\tag{13}
\]

This is a bounded convex chamber. Its boundary consists of collisions and the antipodal wall \(\theta_N-\theta_1=\pi\); both are zeros of (2). Therefore the cutoff integrations above, and the earlier identity \(\mathbb E R=Nd/60\), hold for the normalized density restricted to \(\mathcal D_N\). Permutation and center-rotation images give the corresponding rotationally invariant clustered region. No artificial fixed-angle endpoint is introduced.

All its triples obey (10), so (4) implies the conditional estimate

\[
\mathbb E_{\mathcal D_N}T_4\le\frac{Nd}{78}.
\tag{14}
\]

Also, (9) gives \(T_2\le2R\) there. Thus

\[
\mathbb E_{\mathcal D_N}\sum_{i<j}\sec^4x_{ij}
\le\binom N2+\frac{31Nd}{390}.
\tag{15}
\]

These chamber estimates have an \(O(N^3)\) summed scale, so they do not prove the required \(O(N^2)\) sum or improve the earlier global conditional-density estimate. Neither (12) nor (15) controls the actual marginal weight of the other chambers or supplies the stronger cancellations needed for a uniform pair fourth moment. The subsequent [global antipodal bound](fermion-global-antipodal-bound.md) avoids that chamber-weight problem and proves the actual variance bound \(O(N^2)\).
