# Native screen inverse moment

The unprojected determinant-gradient moment is uniformly bounded on every central complex linear section of a matrix operator-norm ball. In the actual cross-normal dimensions, this gives the inverse moment \(\mathbb E\operatorname{Tr}(R^2-R)\le 13n^2/(81q)\). The proof uses the even log-concavity of the ambient determinant density to recover the gradient components missing from the section integration by parts.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [Native screen energy](native-screen-energy.md) were read. This result concerns the scalar determinant weight. It does not assume that the section preserves left color or right flavor indices.

All eighteen numbered equations, the boundary regularity, the precise constants, and the stated scope pass the complete [independent review](native-screen-inverse-moment-review.md).

## Statement

Let \(1\le s\le n\), let \(W\subset M_{n,s}(\mathbb C)\) be a complex linear subspace of complex dimension \(d\), and let
\[
p>\max\{s,2\},\qquad
\mathcal D_W=\{Z\in W:\|Z\|_{\rm op}<1\}.
\tag{1}
\]
Use the Euclidean measure on \(W\) induced by the real Hilbert–Schmidt inner product. Define
\[
\begin{aligned}
g(Z)&=\det(1_s-Z^*Z),&
u(Z)&=-\log g(Z),\\
R(Z)&=(1_s-Z^*Z)^{-1},&
T(Z)&=\operatorname{Tr}(R-1_s),\\
U(Z)&=\operatorname{Tr}(R^2-R),&
\mathbb E_W F&=
\frac{\int_{\mathcal D_W}g(Z)^pF(Z)\,dZ}
{\int_{\mathcal D_W}g(Z)^p\,dZ}.
\end{aligned}
\tag{2}
\]
All derivatives of \(u\) without a subscript below are taken in the full ambient real space \(M_{n,s}(\mathbb C)\), before restricting their values to \(W\). Then
\[
\boxed{\quad
\mathbb E_W U\le
\frac{ns+nd/p}{p-s}.
\quad}
\tag{3}
\]
The estimate is independent of the orientation of \(W\). For the actual normal dimensions
\[
s=9q,\qquad d=8nq,\qquad p=18q,\qquad 9q\le n,
\tag{4}
\]
it gives
\[
\boxed{\quad
\mathbb E_W\operatorname{Tr}(R^2-R)
\le n+\frac{4n^2}{81q}
\le\frac{13n^2}{81q}.
\quad}
\tag{5}
\]
At radius \(a>0\), the same dimensionless bound holds with \(R=(1_s-Z^*Z/a^2)^{-1}\) and density \(\det(1_s-Z^*Z/a^2)^p\). The corresponding unprojected score satisfies
\[
\mathbb E_W\left|
\nabla_Z\!\left[-\log\det(1_s-Z^*Z/a^2)\right]
\right|^2
\le
\frac{4}{a^2}\frac{ns+nd/p}{p-s}.
\tag{6}
\]

## Ambient score inequality

Extend the ambient density by zero:
\[
f(Z)=
\begin{cases}
g(Z)^p,&\|Z\|_{\rm op}<1,\\
0,&\|Z\|_{\rm op}\ge1.
\end{cases}
\tag{7}
\]
The support is a compact convex set, and \(f\) is even. On its open support,
\[
u(Z)=
-\log\det
\begin{pmatrix}
1_n&Z\\
Z^*&1_s
\end{pmatrix}.
\tag{8}
\]
The block matrix is positive definite exactly when \(\|Z\|_{\rm op}<1\). The negative log determinant is convex under affine Hermitian variation, so \(u\) is convex and \(f\) is log-concave, including its zero extension.

For \(y\in W^\perp\), form the section integral
\[
h(y)=\int_W f(Z+y)\,dZ.
\tag{9}
\]
Prékopa's marginal theorem implies that \(h\) is log-concave. The precise external input is Theorem 6 of [Prékopa, *On logarithmic concave measures and functions*, Acta Scientiarum Mathematicarum 34 (1973), 335–343](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf), printed page 342. The theorem applies to the real orthogonal decomposition of the ambient matrix space into \(W\) and \(W^\perp\).

Changing \(Z\) to \(-Z\) in (9) shows that \(h(-y)=h(y)\). Log-concavity therefore gives \(h(0)\ge h(y)\), and \(h(0)>0\).

The zero extension in (7) is \(C^2\) and compactly supported. Indeed \(g\) is a polynomial, \(g=0\) at every boundary point of the operator-norm ball, and the first and second interior derivatives of \(g^p\) are sums of bounded polynomial derivatives multiplied by \(g^{p-1}\) or \(g^{p-2}\). They tend to zero at the boundary because \(p>2\). Thus the interior derivatives glue continuously to the zero derivatives outside the ball. This also permits differentiation under the integral in (9).

For an arbitrary ambient real vector \(v\), write \(v=v_W+v_\perp\). Translation inside \(W\) gives
\[
\int_W f(Z+tv)\,dZ=h(tv_\perp).
\tag{10}
\]
Its second derivative at zero is nonpositive, since \(h\) has a maximum there. Inside the ball,
\[
D_v^2f
=
f\left[p^2(D_vu)^2-pD_v^2u\right].
\tag{11}
\]
These two terms are separately integrable on the section. In fact the entries of \(R\) are polynomial cofactors divided by \(g\); each inverse-square expression in (11), multiplied by \(g^p\), is bounded by a constant times a bounded polynomial times \(g^{p-2}\). The section is bounded, and \(p>2\).

Dividing the differentiated version of (10) by \(p h(0)\) proves the ambient quadratic-form inequality
\[
\boxed{\quad
p\,\mathbb E_W\bigl[\nabla u\otimes\nabla u\bigr]
\preceq
\mathbb E_W\operatorname{Hess}u.
\quad}
\tag{12}
\]
For \(v\in W\), (10) is constant and the scalar inequality in direction \(v\) is an equality. Equation (12) also controls every direction transverse to \(W\); this is the part not supplied by section integration by parts alone.

Taking the full ambient trace in (12) yields
\[
p\,\mathbb E_W|\nabla u|^2
\le\mathbb E_W\Delta u.
\tag{13}
\]

## Resolvent identity

With the real-gradient convention on complex entries, direct differentiation gives
\[
\partial_{\bar z_{ia}}u=(ZR)_{ia},\qquad
|\nabla u|^2=4\operatorname{Tr}(RZ^*ZR)=4U.
\tag{14}
\]
Differentiating once more and summing all complex matrix entries gives
\[
\begin{aligned}
\Delta u
&=4\left[(n-s)\operatorname{Tr}R+
(\operatorname{Tr}R)^2\right]\\
&=4\left[ns+(n+s)T+T^2\right].
\end{aligned}
\tag{15}
\]
These are ambient identities evaluated at a point of \(W\); the Laplacian in (15) is not the restricted section Laplacian.

The radial vector \(Z\) lies in \(W\), and radial differentiation gives \(\langle Z,\nabla_Wu\rangle=2T\). Integrating the divergence of \(Zf\) over \(W\), whose real dimension is \(2d\), therefore gives
\[
2d\int_Wf
=2p\int_WTf,\qquad
\mathbb E_WT=\frac d p.
\tag{16}
\]
There is no boundary term, since \(f\) is compactly supported and \(C^1\) after zero extension.

Write the eigenvalues of \(R-1_s\) as \(t_1,\ldots,t_s\ge0\). Then
\[
U=\sum_{a=1}^s(t_a^2+t_a),\qquad
T^2\le s\sum_{a=1}^st_a^2=s(U-T).
\tag{17}
\]
Substituting (14)–(17) into (13) gives
\[
\begin{aligned}
p\,\mathbb E_WU
&\le ns+(n+s)\mathbb E_WT+\mathbb E_WT^2\\
&\le ns+n\,\frac d p+s\,\mathbb E_WU.
\end{aligned}
\tag{18}
\]
Since \(p>s\), absorbing the final term proves (3). Substitution of (4) gives (5), and the coordinate change \(Z=a\widetilde Z\) gives (6).

## Scope

The arbitrary-section estimate applies pointwise to every actual positive-gap cross normal space, because that space is a complex linear subspace of \(M_{n,9q}(\mathbb C)\) with complex dimension \(8nq\). No uniform choice of normal frame, no lower bound on the scalar normalization integral, and no compatibility with color or flavor multiplication is needed for (5).

Equation (12) is a scalar expectation inequality for the uncharged determinant density. It does not prove the polynomial-weighted estimate \(\mathsf D\le Cn^2q\,a^{-2}\mathsf G\) isolated in [Native screen energy](native-screen-energy.md), and it does not control the derivative of a charged operator Gram. It also makes no claim about the actual corner derivative, orbit connection, normal tube Jacobian, entropy channel, complete interacting energy, or the prescribed BFSS thermal limits.
