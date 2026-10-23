# Quantized plateau contact obstruction

The quantized Moreau field can have a planar horizontal contact strictly inside an exact plateau, with no label boundary and no internal block fluctuation. The effect comes from a change in the spatial direction of the centers: the orbit tangent of the quantized output differs from the orbit tangent at the original input. The contact persists under Gaussian smoothing uniformly in rank when the Gaussian matrix scale is small compared with the lattice spacing.

This is a pointwise obstruction to bounding the whole quantized contact by internal bad rank and label-boundary terms alone. It does not assert that the actual Gibbs state assigns appreciable weight to the displayed family. The [entry](../ENTRY.md) was read in full. The exact plateau is from [quantized commuting probe](quantized-commuting-probe.md); it is consistent with the separate [commuting-input internal-block bound](commuting-quantized-block-contact.md).

## Interior family

Fix \(\lambda>0\), write \(\mathsf L=(1+\lambda)/\lambda\), and take

\[
N=4n,\qquad M\in\mathbb N,\qquad
0<t<\frac1{4(1+\lambda)}.
\tag{1}
\]

Use three color blocks of sizes \(n,n,2n\). For lattice spacing \(L>0\), define the commuting lattice tuple

\[
\begin{aligned}
C_1&=L\operatorname{diag}
\left(\frac34I_n,-\frac14I_n,-\frac14I_{2n}\right),\\
C_3&=ML\operatorname{diag}
\left(\frac12I_n,\frac12I_n,-\frac12I_{2n}\right),\\
C_I&=0\quad(I\ne1,3).
\end{aligned}
\tag{2}
\]

These are centered integer spectra: the uncentered labels are \((1,0,0)\) in the first coordinate and \((M,M,0)\) in the third. Put

\[
X_1=C_1,\qquad X_3=C_3,\qquad
X_2=tL\operatorname{diag}(I_n,-I_n,0_{2n}),
\qquad X_I=0\quad(I\ge4).
\tag{3}
\]

Thus \(X=C+E\) is commuting, \(E\) is scalar on each joint block of \(C\), and \(\max_I\|E_I\|_{\rm op}=tL\). The strict operator plateau gives

\[
\boxed{B_{\lambda,L}(X)=C.}
\tag{4}
\]

The nearest source orbit is unique with a strict margin, and the field agrees locally with its smooth orbit projection. No decision-surface contribution occurs at this input. There is also no internal block-traceless component in \(E\).

The normalized radius is

\[
w(X)=L^2\left(\frac3{32}+\frac{M^2}{8}+\frac{t^2}{4}\right).
\tag{5}
\]

Increasing the integer \(M\) makes the radius arbitrarily large while leaving the first two blocks' relative geometry unchanged.

## Orbit mismatch

Let \(P_{12}\) be the color projection onto the two real generators for every root between the first and second blocks. Its rank is \(2n^2=N^2/8\). On that color subspace, the input and output center differences are

\[
x_{12}=L(1,2t,0,\ldots,0),\qquad
c_{12}=L(1,0,0,\ldots,0),
\qquad \mu=|x_{12}|^2=L^2(1+4t^2).
\tag{6}
\]

Let \(P_{\rm hor}(X)\) be the orthogonal projection onto \(\ker A_X^*\). The component of \(A_C\) transverse to the actual input gauge orbit therefore has the exact norm

\[
\boxed{
\|P_{\rm hor}(X)A_CP_{12}\|_{\rm HS}^2
=\frac{N^2L^2t^2}{2(1+4t^2)}.
}
\tag{7}
\]

At the unsmoothed point, the branch Hessian on each of these real-root tuple spaces is \(e_1e_1^{\mathsf T}\). This follows either by differentiating the orbit projection or from its rank-one formula \(c_{12}c_{12}^{\mathsf T}/(x_{12}\cdot c_{12})\). Its hard horizontal trace is \(4t^2/(1+4t^2)\) per root, which is positive despite the exact plateau (4).

## Uniform Gaussian lower bound

Smooth the same field with covariance \(a_0I/(2N)\), and denote the result by \(\overline B\), with \(\overline H=D\overline B\). Then

\[
0\le\overline H\le\mathsf L I,
\qquad
\overline H A_X=A_{\overline B}.
\tag{8}
\]

The second identity is exact gauge equivariance, including every derivative introduced by smoothing. The global Lipschitz bound and (4) imply

\[
\begin{aligned}
|\overline B(X)-C|
&\le\mathsf L\sqrt{\frac{a_0D_N}{2N}},
\qquad D_N=9(N^2-1),\\
\|A_{\overline B-C}\|_{\rm HS}
&\le\mathsf L\sqrt{a_0D_N}
\le3\mathsf L N\sqrt{a_0}.
\end{aligned}
\tag{9}
\]

This uses no tube condition on individual Gaussian samples.

For any soft scale \(a>0\), \(Q_a(X)\ge P_{\rm hor}(X)\). Also \(A_XP_{12}/\sqrt\mu\) is an isometry on the indicated color subspace. Positivity in (8) consequently gives

\[
\begin{aligned}
\|P_{\rm hor}A_{\overline B}P_{12}\|_{\rm HS}^2
&=\mu\left\|P_{\rm hor}\overline H
\frac{A_XP_{12}}{\sqrt\mu}\right\|_{\rm HS}^2\\
&\le\mu\operatorname{Tr}(P_{\rm hor}\overline H^2)
\le\mu\mathsf L\operatorname{Tr}(Q_a\overline H).
\end{aligned}
\tag{10}
\]

Combining (7), (9), and (10) yields the explicit lower bound

\[
\boxed{
\frac{\operatorname{Tr}[Q_a(X)\overline H(X)]}{N^2}
\ge\frac1{\mathsf L(1+4t^2)}
\left(
\frac{t}{\sqrt{2(1+4t^2)}}
-3\mathsf L\frac{\sqrt{a_0}}L
\right)_+^2.
}
\tag{11}
\]

The estimate holds for every \(N=4n\), every \(M\), and every soft gauge scale \(a\). In particular, uniformly in rank and radius,

\[
\liminf_{a_0/L^2\to0}
\frac{\operatorname{Tr}(Q_a\overline H)}{N^2}
\ge\frac{t^2}{2\mathsf L(1+4t^2)^2}>0.
\tag{12}
\]

One may simultaneously impose \(a/L^2\to0\), as in a gauge cutoff much smaller than the lattice spacing. It does not remove this lower bound because the obstruction already lies in the hard horizontal subspace.

## Consequence for the reduction

Internal block freezing remains valid in this example. The positive contact comes from pairs of distinct nearby lattice blocks, whose output center direction has changed. Large exterior radius, exact commutativity of the input, absence of decision boundaries, and a Gaussian scale smaller than the lattice spacing therefore do not suffice to make the entire scalar horizontal contact small.

The full source error \(X-B(X)\) here is bounded at the lattice scale, so the established complete Ward comparison can still make its contribution mass integrable when \(L=s^{-\gamma}\), \(\gamma<1/2\). There is no contradiction: a large scalar contact may cancel against other terms of the complete current. A compact-block source that removes these bounded relative-center components, or an estimate retaining the corresponding signed current cancellation, is needed before the positive-contact route can be applied globally. No lower bound on an actual Gibbs expectation is inferred from this configuration family.
