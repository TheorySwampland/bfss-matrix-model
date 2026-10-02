# Native screen corner derivative

The normalized compact determinant vacuum has a rank-useful covariant corner derivative on the actual cross normal space. The bound includes the derivative of its scalar Gram and requires neither a corner operator-norm bound nor an adaptive oscillator squeeze. Together with [native-screen-energy.md](native-screen-energy.md), it gives a compact normal vacuum with both vertical and corner kinetic bounds. The arbitrary charged carrier remains a separate problem.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [native energy source](native-screen-energy.md) and its [review](native-screen-energy-review.md), [normal cutoff Gram](normal-cutoff-gram.md), and relevant fixed-spectator geometry were read. The inverse-moment input is [native-screen-inverse-moment.md](native-screen-inverse-moment.md). All eighteen displayed equations and the vertical refinement passed [independent review](native-screen-corner-derivative-review.md).

## Statement

Fix a spectator tuple \(B\) and write

\[
L_I Z=A_IZ-ZB_I,\qquad
L: M_{n,q}(\mathbb C)\longrightarrow M_{n,q}(\mathbb C)^{\oplus9},
\qquad G=L^*L\ge c1,\quad c>0.
\tag{1}
\]

The corner varies over its nine traceless Hermitian directions; a fixed trace shift in the corner does not change the argument. Let \(V(A)\) be any smooth complex isometry onto \(\ker L^*\), in particular the exact global frame of [normal-screen-frame.md](normal-screen-frame.md). Identify its input with \(M_{n,r}(\mathbb C)\), \(r=8q\), and concatenate its nine output cross blocks into \(Z=V(A)Y\in M_{n,s}(\mathbb C)\), \(s=9q\). Assume \(s\le n\).

For a fixed radius \(a>0\), put \(p=18q=2s\) and

\[
\begin{aligned}
w_A(Y)&=
\det\left(1_s-Z^*Z/a^2\right)^{p/2}
\mathbf1_{\{\|Z\|_{\rm op}<a\}},\\
\mathcal I(A)&=\int w_A(Y)^2\,dY,\qquad
\varphi_A=\mathcal I(A)^{-1/2}w_A.
\end{aligned}
\tag{2}
\]

The scalar Gram \(\mathcal I(A)\) is positive and need not be independent of \(A\). Let \(\nabla_j^{\rm N}\) be the induced metric connection on scalar normal-fiber wavefunctions, for a trace-orthonormal real basis of corner directions. Then

\[
\boxed{
\sum_j\|\nabla_j^{\rm N}\varphi_A\|_2^2
\le
\frac{144n^2q+2916nq^2}{c}
\le\frac{468n^2q}{c}.
}
\tag{3}
\]

With the physical corner kinetic coefficient \(1/(2M)\), \(M=n+q\), this gives

\[
\boxed{
\frac1{2M}\sum_j\|\nabla_j^{\rm N}\varphi_A\|_2^2
\le\frac{72n^2q+1458nq^2}{Mc}
\le\frac{234nq}{c}.
}
\tag{4}
\]

This corner coefficient is different from the cross-coordinate coefficient \(1/(4M)\). The bound is independent of the fixed radius \(a\); changing the radius as a function of \(A\) would add another derivative and is not included.

The same normalized vacuum also satisfies the slightly sharper vertical estimate
\[
T_{\rm cross}(\varphi_A)
\le\frac{4n^2q+81nq^2}{Ma^2}
\le\frac{13nq}{a^2}.
\]
Indeed its projected gradient is no larger than the ambient gradient in (8), so its raw vertical squared gradient is at most \(p^2\mathbb EU/a^2\). Substitution of (7) and division by \(4M\) prove this bound. The earlier constant \(17\) in the native energy source remains valid.

## Ambient moment

Inside the actual normal domain, define

\[
u=-\log\det(1_s-Z^*Z/a^2),\qquad
R=(1_s-Z^*Z/a^2)^{-1},\qquad
T=\operatorname{Tr}(R-1_s),\qquad
U=\operatorname{Tr}(R^2-R).
\tag{5}
\]

Expectation below is with respect to the normalized density \(w_A^2=e^{-pu}\), restricted to the normal subspace. The ambient inverse-moment theorem gives, for an arbitrary complex isometric subspace of dimension \(nr\),

\[
\mathbb E U
\le\frac{ns+n^2r/p}{p-s},
\qquad p>\max\{s,2\}.
\tag{6}
\]

This theorem does not assume invariance of that subspace under matrix right multiplication. Its key point is to integrate the full even log-concave ambient density over affine translates of the subspace. The resulting marginal is maximized at the zero translate; its normal Hessian, combined with tangential integration by parts, gives
\(p\,\mathbb E|\nabla_Zu|^2\le\mathbb E\Delta_Zu\).
The exact radial identity \(p\mathbb ET=nr\) and the pointwise inequality \(T^2\le s(U-T)\) then give (6).

For the dimensions and exponent in (2),

\[
\mathbb E U
\le n+\frac{4n^2}{81q}
\le\frac{13n^2}{81q}.
\tag{7}
\]

The real ambient Hilbert–Schmidt gradient is

\[
\mathcal U:=\nabla_Zu=\frac2{a^2}ZR,\qquad
\|\mathcal U\|_{\rm HS}^2=\frac4{a^2}U.
\tag{8}
\]

Here \(ZR\) is a concatenated \(n\times9q\) matrix, subsequently regarded as its nine \(n\times q\) blocks. No projection of this gradient onto the normal space is made in (8).

## Shape derivative

Let \(H=(H_I)\) be a corner variation and \(D_H=\partial_H L\), so
\(D_H W=(H_IW)_I\).
Write \(\alpha_H=V^*\partial_HV\). Differentiating \(L^*V=0\) gives

\[
\partial_HV=V\alpha_H-LG^{-1}D_H^*V.
\tag{9}
\]

The induced connection transports the input coordinate by \(\partial_HY=-\alpha_HY\). Thus its actual ambient normal-vector derivative is the extrinsic term

\[
\nabla_H Z=-LG^{-1}D_H^*Z,\qquad
D_H^*Z=\sum_I H_IZ_I.
\tag{10}
\]

This keeps the motion of the normal subspace and removes only the intrinsic coordinate rotation of its orthonormal frame.

Let \(f_H=\nabla_H u\). With
\(X=G^{-1}L^*\mathcal U\in M_{n,q}(\mathbb C)\),
equations (8)–(10) imply

\[
f_H
=-\operatorname{Re}\sum_I
\operatorname{Tr}(X^*H_IZ_I),\qquad
\|X\|_{\rm HS}^2\le c^{-1}\|\mathcal U\|_{\rm HS}^2.
\tag{11}
\]

The second inequality uses
\(\|G^{-1}L^*\|=\|LG^{-1}\|\le c^{-1/2}\).

For each spatial index, sum over a trace-orthonormal Hermitian traceless basis \(t_b\) of the corner. Projection onto that real Hermitian subspace is contractive, hence

\[
\begin{aligned}
\sum_b f_{(I,b)}^2
&=\sum_b
\left(\operatorname{Re}\operatorname{Tr}(Z_IX^*t_b)\right)^2\\
&\le\|Z_IX^*\|_{\rm HS}^2.
\end{aligned}
\tag{12}
\]

The deterministic support in (2) gives \(\|Z_I\|_{\rm op}\le a\) for every one of the nine blocks. Therefore

\[
\boxed{
\sum_j f_j^2
\le9a^2\|X\|_{\rm HS}^2
\le\frac{9a^2}{c}\|\mathcal U\|_{\rm HS}^2
=\frac{36}{c}U.
}
\tag{13}
\]

The matrix-product estimate in (12) is essential. Summing a generic operator bound on \(\partial_HV\) instead would introduce an unnecessary factor of corner rank.

## Scalar normalization

In a chosen frame the normal connection on scalar wavefunctions is
\(\nabla_H^{\rm N}=\partial_H-\mathsf D(\alpha_H)\), where
\(\mathsf D(\alpha_H)\) is the real vector-field derivative along \(\alpha_HY\).
The anti-Hermitian matrix \(\alpha_H\) has zero real divergence. Equivalently, one may use a frame parallel at the single base point where the following derivatives are evaluated.

The determinant amplitude vanishes at its boundary. Differentiating its scalar Gram and using the divergence-free coordinate rotation therefore gives exactly

\[
\partial_H\log\mathcal I=-p\,\mathbb E f_H,\qquad
\nabla_H^{\rm N}\varphi_A
=-\frac p2\left(f_H-\mathbb E f_H\right)\varphi_A.
\tag{14}
\]

In particular the normalization subtracts the mean shape derivative; it is not an additional uncontrolled kinetic term. Summing its variance yields

\[
\begin{aligned}
\sum_j\|\nabla_j^{\rm N}\varphi_A\|_2^2
&=\frac{p^2}{4}\sum_j
\left[\mathbb E f_j^2-(\mathbb E f_j)^2\right]\\
&\le\frac{9p^2}{c}\mathbb E U.
\end{aligned}
\tag{15}
\]

Inserting \(p=18q\) and the first bound in (7) gives the first inequality in (3). The hypothesis \(9q\le n\) gives its second inequality. Division by \(2M\) proves (4).

The positivity and differentiability of \(\mathcal I\) follow directly at this exponent. The ambient density extended by zero outside the operator-norm ball is \(C^2\) and compactly supported, as in the inverse-moment source. The amplitude exponent \(p/2=9q\ge9\) likewise gives a continuously differentiable zero extension with a square-integrable derivative. Locally in the gapped base, \(V\) is smooth and the input support lies in the fixed Hilbert–Schmidt ball \(\|Y\|\le a\sqrt s\). Differentiation under the integral is therefore justified on a common compact set. All displayed inverse-matrix expressions multiplied by the required density are controlled by adjugate polynomials and nonnegative powers of the determinant. No moving-boundary distribution is omitted.

## Product section

The scalar vacuum and its covariant derivative are real-valued in any orthonormal complex frame interpreted as real Euclidean coordinates. Normalization thus gives the full inner-product identity

\[
\langle\varphi_A,\nabla_j^{\rm N}\varphi_A\rangle=0.
\tag{16}
\]

Consequently, for any smooth section \(\psi(A)\) of a separate metric Hilbert bundle, the tensor-product connection satisfies the exact kinetic decomposition

\[
\sum_j\|\nabla_j(\varphi_A\otimes\psi)\|^2
=
\sum_j\|\nabla_j\psi\|^2
+\|\psi\|^2
\sum_j\|\nabla_j^{\rm N}\varphi_A\|^2.
\tag{17}
\]

There is no \(1+\eta\) loss on the original corner kinetic form. The map \(\psi\mapsto\varphi_A\otimes\psi\) is pointwise isometric and may be tensored with the complete physical fermion space. This is a statement about the metric bundle derivative before the tube Jacobian and inverse metric are included.

## Full normal support

For this full normal completion, additionally assume that the fixed spectator is regular: its joint commutant consists only of scalars, equivalently it satisfies the adjoint-gap hypothesis in equation (1) of [fixed-spectator-tube.md](fixed-spectator-tube.md),
\[
\sum_I\|[B_I,T]\|_{\rm HS}^2
\ge g\left\|T-\frac{\operatorname{Tr}T}{q}1_q\right\|_{\rm HS}^2,
\qquad g>0.
\]
This extra hypothesis ensures that the traceless spectator normal space has real dimension \(8(q^2-1)\). It is not needed for the cross-normal estimates (3)–(4) or the vertical constant \(13\), which require only the cross gap (1).

At a fixed spectator representative, the traceless spectator normal space and the nine relative scalar directions are independent of \(A\). Their defining orthogonality conditions involve only \(B\). Constant ambient vectors in those subspaces remain normal for every corner \(A\), so their corner normal connection is trivial and has no mixing with the cross normal bundle.

Use the present cross vacuum at radius \(a/3\), and tensor the fixed normalized spectator and relative scalar functions from [normal-cutoff-gram.md](normal-cutoff-gram.md#full-normal-support-and-scale), each with block operator norm strictly below \(a/3\). The full normal vacuum \(\Phi_A\) then has unit norm, occupies every one of the
\(16nq+8(q^2-1)+9\)
real normal coordinates, and is supported in
\(\max_I\|Y_I^{\rm full}\|_{\rm op}<a\).
The fixed factors add no corner derivative, while the cross radius change does not affect (4). Combining the vertical bounds in the native source gives

\[
\boxed{
T_{\rm normal}(\Phi_A)\le\frac{C\,nq}{a^2},
\qquad
\frac1{2M}\sum_j\|\nabla_j^{\rm N}\Phi_A\|^2
\le\frac{234nq}{c}.
}
\tag{18}
\]

The support assertion uses the cross radius margin: even the closed cross support at \(a/3\), together with the strictly smaller fixed-factor supports, lies strictly inside the full radius \(a\).

These are pointwise estimates in the fixed-spectator chart. They integrate over smooth compactly supported corner sections in a region with a uniform positive cross gap, and extend whenever the displayed scalar error is integrable in the corresponding form norm. Extension along the gauge orbit, the tube measure and inverse metric, and the Hamiltonian multiplication terms require their own established estimates; they are not supplied by (18).

The result completes the compact vacuum's corner derivative and scalar normalization. It does not give the operator Gram derivative or the weighted polynomial-gradient estimate for an arbitrary charged native carrier. Thus it does not yet provide the entropy-preserving charged recovery or the prescribed full thermal limits.
