# Adaptive normal derivative obstruction

The normalized vacuum of the compressed adaptive normal oscillator can have an unbounded covariant derivative at fixed rank, fixed rectangular gap and fixed spectator. Thus the amplitude-independent derivative estimate for the linear normal frame does not extend to this adaptive vacuum without additional amplitude information. This is a precise obstruction to one stronger estimate, not to the radial-core recovery program.

The [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), and [static compressed oscillator](normal-screen.md) fix the setting. Only the intrinsic normal-fiber Gaussian derivative is considered here. No conclusion about a complete physical trial energy or thermal limit follows.

All fifteen equations pass the [independent review](adaptive-normal-derivative-obstruction-review.md). That review also computes the complete derivative and sharpens the asymptotic lower bound below to an equality. The separate [radial-core vacuum estimate](adaptive-normal-vacuum.md) retains the amplitude trace and is compatible with this example.

## Actual rectangular example

Take corner rank \(n=4\), spectator rank \(q=1\), and \(B_I=0\). The spectator has no nontrivial adjoint direction. On \(W=\mathbb C^4\), set, for \(R\ge2\),

\[
A_1=\operatorname{diag}(R,0,-2R,R),\qquad
A_2=E_{12}+E_{21},\qquad
A_3=E_{23}+E_{32},\qquad
A_I=0\quad(I\ge4).
\tag{1}
\]

All corner matrices are traceless Hermitian. Define

\[
Lx=(A_Ix)_{I=1}^9,\qquad
G=L^*L
=\operatorname{diag}(R^2+1,2,4R^2+1,R^2).
\tag{2}
\]

In particular \(G\ge2I\), with minimum eigenvalue exactly two for every \(R\ge2\). The complex normal space is \(\mathcal N=\ker L^*\), of dimension 32.

Use the static oscillator from the source with \(\omega_0=c_1=1\). Its ambient quadratic matrix is

\[
C=I_4+\sum_I A_I^2
=\operatorname{diag}(R^2+2,3,4R^2+2,R^2+1),
\qquad
\mathcal C=I_9\otimes C.
\tag{3}
\]

If \(V:\mathbb C^{32}\to\mathcal N\) is any orthonormal frame, the intrinsic compressed quadratic operator is \(F=V^*\mathcal C V\), and its Gaussian precision is \(\Omega=F^{1/2}\). The argument below is independent of the frame: use normal parallel transport to differentiate \(F\).

Vary only the fourth corner matrix:

\[
A_4(t)=tH,\qquad
H=\frac1{\sqrt2}\operatorname{diag}(1,-1,0,0).
\tag{4}
\]

The variation has Hilbert–Schmidt norm one. Since \(A_4(0)=0\),

\[
G(t)=G+t^2H^2,\qquad
C'(0)=0.
\tag{5}
\]

Thus the same gap lower bound holds along the variation, and no first derivative of the ambient quadratic matrix contributes.

## Normal connection

Write \(e_{I,a}\) for the unit vector of \(\mathbb C^9\otimes\mathbb C^4\) in spatial direction \(I\) and color direction \(a\). The four columns of \(L\) are mutually orthogonal:

\[
\begin{aligned}
l_1&=R e_{1,1}+e_{2,2},&
l_2&=e_{2,1}+e_{3,3},\\
l_3&=-2R e_{1,3}+e_{3,2},&
l_4&=R e_{1,4}.
\end{aligned}
\tag{6}
\]

Let a normal frame be parallel at \(t=0\), meaning \(V^*V'=0\). Differentiating \(L^*V=0\) then gives its exact extrinsic derivative

\[
V'=-LG^{-1}(L')^*V.
\tag{7}
\]

Indeed its normal component is zero by the parallel condition, and multiplication by \(L^*\) determines its orbit component uniquely.

The two orthonormal normal vectors

\[
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2},
\qquad w=e_{4,2}
\tag{8}
\]

are eigenvectors of the compressed quadratic operator, with eigenvalues

\[
f_R=\frac{5R^2+4}{2},\qquad 3,
\tag{9}
\]

respectively. To verify the first eigenvector assertion, the span of \(e_{2,1},e_{3,3}\) is invariant under \(\mathcal C\); its orbit line is spanned by \(l_2\), leaving precisely the normal line spanned by \(v\). The second vector lies in the unused fourth spatial direction.

Equation (4) gives \((L')^*v=0\) and \((L')^*w=-e_2/\sqrt2\). Therefore their normally parallel derivatives at zero are

\[
v'=0,\qquad w'=\frac{l_2}{2\sqrt2}.
\tag{10}
\]

Using \(C'(0)=0\), the covariant derivative of the compression has the exact matrix element

\[
\begin{aligned}
\langle v,(\nabla F)w\rangle
&=\langle v,\mathcal C w'\rangle\\
&=\frac{(R^2+2)-(4R^2+2)}4
=-\frac{3R^2}{4}.
\end{aligned}
\tag{11}
\]

No derivative of a chosen Kato gauge enters this identity.

## Gaussian metric

For any positive Hermitian precision matrix \(\Omega\) on a complex \(d\)-dimensional Euclidean space, use the normalized real-positive Gaussian

\[
\phi_\Omega(z)
=\left(\frac{\det(2M\Omega)}{\pi^d}\right)^{1/2}
\exp(-M z^*\Omega z),
\qquad d=32,\quad M=n+q=5.
\tag{12}
\]

Its probability covariance is \((2M\Omega)^{-1}\). In a normally parallel coordinate frame, differentiation and the proper-complex Gaussian covariance identity give

\[
\langle\phi_\Omega,\nabla\phi_\Omega\rangle=0,
\qquad
\|\nabla\phi_\Omega\|^2
=\frac14\operatorname{Tr}
\left(\Omega^{-1}(\nabla\Omega)
\Omega^{-1}(\nabla\Omega)\right).
\tag{13}
\]

For clarity, the differentiated logarithm is \(\frac12\operatorname{Tr}(\Omega^{-1}\nabla\Omega)-M z^*(\nabla\Omega)z\). Its mean is zero, and its variance is the right side of (13). Thus the mass \(M\) in the normalized Gaussian cancels from this derivative metric.

Differentiating \(\Omega^2=F\) gives the Sylvester equation. In an eigenbasis of \(F\), with eigenvalues \(f_i>0\),

\[
(\nabla\Omega)_{ij}
=\frac{(\nabla F)_{ij}}{\sqrt{f_i}+\sqrt{f_j}},
\qquad
\|\nabla\phi_\Omega\|^2
=\frac14\sum_{i,j}
\frac{|(\nabla F)_{ij}|^2}
{\sqrt{f_if_j}(\sqrt{f_i}+\sqrt{f_j})^2}.
\tag{14}
\]

Every summand is nonnegative. Keep the two conjugate matrix elements between (8). Equations (9) and (11) imply

\[
\boxed{\quad
\|\nabla_H\phi_{\sqrt F}\|^2
\ge
\frac{9R^4}
{32\sqrt{3f_R}(\sqrt{f_R}+\sqrt3)^2},
\qquad
\liminf_{R\to\infty}
\frac{\|\nabla_H\phi_{\sqrt F}\|^2}{R}
\ge\frac{3\sqrt{30}}{400}>0.
\quad}
\tag{15}
\]

The derivative is in the single unit corner direction (4), with all parameters \(n,q,B,\omega_0,c_1\) and the lower gap \(c=2\) fixed.

## Consequence and scope

There is no bound for this vacuum derivative depending only on those fixed parameters and the rectangular gap, uniformly over the corner amplitude. Summing corner derivative squares cannot restore such a bound, since that sum includes the nonnegative term (15). In particular, the amplitude-independent directional normal-frame bound cannot be substituted for an adaptive-Gaussian derivative estimate.

This example does not contradict the established static oscillator or quartic bounds. Nor does it disprove a derivative estimate using the radial core: here \(\sum_I\operatorname{Tr}A_I^2=6R^2+4\) grows without bound. A result with controlled dependence on that trace could still be sufficient in the prescribed rank limit. The calculation also leaves open constructions using another covariance, another charged carrier, or a complete physical form in which the remaining geometry is retained. It is not a negative-energy or thermal counterexample.
