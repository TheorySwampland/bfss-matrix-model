# Two-block squeeze derivative

The actual two-block normal oscillator admits an equivariant Gaussian squeeze with rank-uniform derivative bounds. This note proves both operator row sums and the Clifford contraction needed to estimate its induced dilation generators. It also bounds the derivative on the physical operator-norm cone. The compressed Hessian includes its background-curvature term throughout.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [canonical connection comparison](two-block-canonical-connection.md), [normal quadratic comparison](block-normal-quadratic.md), and the Clifford estimate in [covariant kinetic control](two-block-covariant-kinetic.md#internal-supercharge-curvature) fix the notation and normalization. The derivative estimates below were independently rederived and checked before this source was written. The complete source passed the [independent written audit](two-block-squeeze-derivative-review.md), including all twenty-five equations and the physical operator-cone bound.

## Statement

Fix two blocks of total rank \(N\), a block-scalar center \(C\), and its separation \(r_0=|c_1-c_2|>0\). The center is held fixed in every derivative below. Write \(X=C+A\), with \(A\) block traceless, on the cone

\[
a_A=\max_I\|A_I\|_{\rm op}\le a\le r_0/64,
\qquad \rho=r_0-6a.
\tag{1}
\]

Let \(Q(A)\) be the radial Kato isometry from the center-normal reference space to the true normal space at \(X\). Let \(\mathcal K(A)\) be the actual normal quadratic Hessian in this reference frame and \(\Omega(A)=\mathcal K(A)^{1/2}\). Define

\[
T(A)=\sqrt{r_0}\,\mathcal K(A)^{-1/4}
=\sqrt{r_0}\,\Omega(A)^{-1/2},
\qquad J_i=T^{-1}\partial_iT.
\tag{2}
\]

The indices \(i\) run over a fixed real Hilbert–Schmidt orthonormal basis of block-traceless internal coordinates. Then

\[
\boxed{
\sum_iJ_i^*J_i\le\frac{9N}{r_0^2}I,
\qquad
\sum_iJ_iJ_i^*\le\frac{9N}{r_0^2}I.
}
\tag{3}
\]

For the prescribed internal Clifford coefficients \(c_{\alpha i}\), for every fixed \(\alpha\),

\[
\boxed{
\left\|\sum_i c_{\alpha i}J_i\right\|
\le\frac{7\sqrt N}{r_0}.
}
\tag{4}
\]

The matrices \(J_i\) need not be skew or self-adjoint. Both inequalities in (3) are required. If \(Y=Q(A)T(A)z\) is the physical normal vector, and \(a_Y=\max_I\|Y_I\|_{\rm op}\), then

\[
\boxed{
\|(T^{-1}\partial_HT)z\|_{\rm HS}
\le\frac{720a_Y}{r_0}\|H\|_{\rm HS}.
}
\tag{5}
\]

Equivalently, the full derivative row obeys
\(\sum_i|\langle J_i z,\xi\rangle|^2\le(720a_Y/r_0)^2\|\xi\|^2\).
All constants are independent of the block ranks. The construction is equivariant under the residual block conjugation group.

## Hessian and radial frame

On the rectangular color space put

\[
D_I=d_I I+A_I^{\rm ad},\qquad d_I=c_{1,I}-c_{2,I},
\qquad A_I^{\rm ad}Z=A_I^1Z-ZA_I^2,
\]

\[
S=\sum_ID_I^2,\qquad
\mathscr C_{IJ}=[D_I,D_J],\qquad
\mathcal H=I_9\otimes S+2\mathscr C.
\]

The physical normal Hessian is the compression of \(\mathcal H\) to \(\ker D^*\), and hence

\[
\mathcal K=Q^*\mathcal H Q,
\qquad \mathcal R=\mathcal H-r_0^2I.
\tag{6}
\]

The real cross-color and normal norms both acquire the same factor \(\sqrt2\) in rectangular complex notation. Thus these formulas and all operator norms agree with the full real Hilbert–Schmidt convention.

The perturbation and curvature estimates used in the canonical connection source give

\[
\|\mathcal R\|\le r_0^2/4,
\qquad
\frac34r_0^2I\le\mathcal K\le\frac54r_0^2I.
\tag{7}
\]

For example, \(\|S-r_0^2I\|\le(2\delta+\delta^2)r_0^2\), with \(\delta=2A_2/r_0\le3/32\) and \(A_2^2=\sum_I\|A_I\|_{\rm op}^2\). Even the conservative bound \(\|2\mathscr C\|\le128a^2\) gives total \(233r_0^2/1024<r_0^2/4\).

Write \(U=L_XS^{-1/2}\), \(P=I-UU^*\), and \(E_i=P L_iS^{-1/2}\), where \(L_i\) is the internal derivative of \(L_X\). For the normal frame connection \(\alpha_i=Q^*\partial_iQ\),

\[
Q_i:=\partial_iQ=-UE_i^*Q+Q\alpha_i.
\tag{8}
\]

The two terms have orthogonal tangent and normal ranges. The established estimates are

\[
\sum_iE_iE_i^*\le\frac N{\rho^2}I,
\qquad
\sum_iE_i^*E_i\le\frac{9N}{\rho^2}I,
\qquad
\sum_i\alpha_i^*\alpha_i
=\sum_i\alpha_i\alpha_i^*
\le\frac{144Na^2}{\rho^4}I.
\]

Consequently,

\[
\sum_iQ_i^*Q_i<\frac{2N}{r_0^2}I,
\qquad
\left\|\sum_iQ_iQ_i^*\right\|^{1/2}
\le\frac{3\sqrt N}{\rho}+\frac{12a\sqrt N}{\rho^2}
<\frac{4\sqrt N}{r_0}.
\tag{9}
\]

The previously audited Clifford bounds for \(E_i\) and \(\alpha_i\) similarly give

\[
\left\|\sum_i c_{\alpha i}Q_i\right\|
\le\frac{6\sqrt N}{\rho}
+\frac{36a\sqrt N}{\rho^2}
<\frac{8\sqrt N}{r_0}.
\tag{10}
\]

The adjoint contraction has the same norm because the Clifford coefficients commute with the geometric matrices.

## Hessian derivative sum

Let \(J_b\) denote the rectangular color action of an orthonormal internal color generator. The block Casimir gives \(\sum_bJ_b^2\le NI\). For \(i=(L,b)\),

\[
\partial_i S=\{D_L,J_b\}.
\]

The operator norm of the column of center derivatives is at most \(2r_0\sqrt N\). For the internal part, each of the columns \(A_L^{\rm ad}J_b\) and \(J_bA_L^{\rm ad}\) has norm at most \(6a\sqrt N\). Thus the column of \(S\)-derivatives has norm at most \((2r_0+12a)\sqrt N\).

For a spatial-color vector \(z\), curvature differentiation gives exactly

\[
((\partial_{Lb}\mathscr C)z)_I
=\delta_{IL}\sum_J[J_b,A_J^{\rm ad}]z_J
+[A_I^{\rm ad},J_b]z_L.
\tag{11}
\]

The norm of the column of the first term is at most \(4p a\sqrt N\), and that of the second term at most \(4\sqrt p a\sqrt N\), with \(p=9\). To obtain the first estimate, split its commutator, apply \(\sum_bJ_b^2\le NI\), and use \(\sum_J\|A_J^{\rm ad}\|^2\le4pa^2\); the output index \(L\) contributes a factor \(p\) before taking the square root. For the second estimate, each fixed \(I\) has commutator-column norm at most \(4a\sqrt N\), and then sum over \(I\).

The actual Hessian contains \(2\mathscr C\). Combining the two estimates therefore proves

\[
\left\|\sum_i(\partial_i\mathcal R)^2\right\|^{1/2}
\le(2r_0+108a)\sqrt N<4r_0\sqrt N.
\tag{12}
\]

Every \(\partial_i\mathcal R\) is self-adjoint, so this controls both its operator row and column.

Differentiating \(r_0^2Q^*Q\) cancels, leaving

\[
\partial_i\mathcal K
=Q_i^*\mathcal RQ+Q^*(\partial_i\mathcal R)Q+Q^*\mathcal RQ_i.
\tag{13}
\]

Each frame-derivative term has row and column norm at most \(r_0\sqrt N\), by (7), (9). The middle term costs at most \(4r_0\sqrt N\). Minkowski gives

\[
\boxed{
\sum_i(\partial_i\mathcal K)^2\le36Nr_0^2I.
}
\tag{14}
\]

## Clifford derivative

For fixed \(\alpha\), put \(M_I=\sum_b c_{\alpha,(I,b)}J_b\). The adjoint-Clifford fundamental-color estimate, applied to the left and right blocks, gives \(\|M_I\|\le2\sqrt N\). The normalized linear combination with coefficients \(d_I/r_0\) obeys the same bound: it is one normalized Majorana species. Thus the center contribution to \(\sum_i c_{\alpha i}\partial_iS\) is bounded by \(4r_0\sqrt N\). The internal anticommutator contribution is bounded by \(72a\sqrt N\).

The contracted curvature derivative has spatial blocks

\[
[M_I,A_J^{\rm ad}]+[A_I^{\rm ad},M_J].
\]

Its diagonal is zero, and every off-diagonal block has norm at most \(16a\sqrt N\). The scalar row-and-column Schur bound therefore gives \(128a\sqrt N\), or \(256a\sqrt N\) for the actual term \(2\mathscr C\). Hence

\[
\left\|\sum_i c_{\alpha i}\partial_i\mathcal R\right\|
\le(4r_0+328a)\sqrt N<10r_0\sqrt N.
\]

Each frame-derivative term in (13) costs at most \(2r_0\sqrt N\), by (7), (10). Therefore

\[
\boxed{
\left\|\sum_i c_{\alpha i}\partial_i\mathcal K\right\|
\le14r_0\sqrt N.
}
\tag{15}
\]

## Fractional-power derivative

For a positive matrix, differentiating the resolvent integral for the negative quarter power gives

\[
J_i=-\frac{\sin(\pi/4)}{\pi}\,
\mathcal K^{1/4}\int_0^\infty
t^{-1/4}(\mathcal K+t)^{-1}
(\partial_i\mathcal K)(\mathcal K+t)^{-1}\,dt.
\tag{16}
\]

The scalar majorant from (7) is

\[
\frac14\left(\frac54r_0^2\right)^{1/4}
\left(\frac34r_0^2\right)^{-5/4}
<\frac1{2r_0^2}.
\tag{17}
\]

Operator-row and operator-column Minkowski inequalities applied to (16), followed by (14), give both bounds (3). The Clifford coefficients commute with the resolvents and \(\mathcal K^{1/4}\); using (15) in the same integral gives (4). No commutation of \(\partial_i\mathcal K\) with \(\mathcal K\) is assumed.

## Operator cone

For a rectangular tuple use the row-and-column norm

\[
\|Y\|_{\rm rc}
=\max\left\{
\left\|\sum_IY_I^*Y_I\right\|^{1/2},
\left\|\sum_IY_IY_I^*\right\|^{1/2}
\right\}.
\tag{18}
\]

It lies between \(\max_I\|Y_I\|\) and three times that quantity. Spatial orthogonal transformations preserve this norm. In particular, the center-normal spatial projection \(P_0\) is contractive. The bounds \(\|L_A\|,\|L_A^*\|\le2A_2\) remain valid between the color operator norm and this tuple norm.

The Neumann and Kato proof in the canonical connection source therefore applies unchanged in this norm. It gives \(\|Q\|_{\rm rc},\|Q^*\|_{\rm rc}<e^{1/2}\). Here \(Q^*=P_0U^{-1}\), and contractivity of \(P_0\) is essential.

For this norm one can use the conservative curvature bound \(\|2\mathscr C\|_{\rm rc}\le192a^2\). Indeed, each of eight off-diagonal spatial entries has color-operator norm at most \(4a^2\); converting the maximum output component to the tuple norm costs at most three. Consequently

\[
\|\mathcal R\|_{\rm rc}
\le\frac{249}{1024}r_0^2<\frac14r_0^2,
\qquad
\|\mathcal K/r_0^2-I\|_{\rm rc}<e/4<3/4.
\tag{19}
\]

Neumann inversion and absolutely convergent binomial series give

\[
\|(\mathcal K+t)^{-1}\|_{\rm rc}
\le(t+r_0^2/4)^{-1},
\qquad \|T\|_{\rm rc},\|T^{-1}\|_{\rm rc}\le2.
\tag{20}
\]

For the positive quarter power, the sum of the absolute binomial coefficients at an argument of norm \(q<1\) is \(2-(1-q)^{1/4}\le2\); for the negative quarter power it is \((1-q)^{-1/4}\).

The radial connection row estimate in this norm is

\[
\|\alpha_H z\|\le\frac{30a}{r_0^2}\|Qz\|_{\rm rc}\|H\|.
\]

Combining it with the tangent part of (8) gives

\[
\|Q_Hz\|\le\frac3{r_0}\|Qz\|_{\rm rc}\|H\|
\le\frac6{r_0}\|z\|_{\rm rc}\|H\|.
\tag{21}
\]

For an arbitrary ambient tuple \(Z\), the adjoint identity instead gives

\[
\|Q_H^*Z\|\le\frac4{r_0}\|Z\|_{\rm rc}\|H\|.
\tag{22}
\]

For (22), its tangent part is bounded by \(2(1+\delta)/(g_1r_0)\), using \(S^{-1}L_X^*\) in operator norm. Its normal part costs at most \(75a/r_0^2\), since \(\|PZ\|_{\rm rc}\le(2/g_1)\|Z\|_{\rm rc}\). Their sum is less than \(4/r_0\).

Direct differentiation of \(\mathcal R\) also gives

\[
\|(\partial_H\mathcal R)Y\|
\le(4r_0+168a)\|Y\|_{\rm rc}\|H\|
<7r_0\|Y\|_{\rm rc}\|H\|.
\tag{23}
\]

The center part of \(\partial_HS\) costs \(4r_0\); its internal part costs \(24a\). For the curvature derivative, use \(\|[H_I,A_J]\|_{\rm HS}\le2a\|H_I\|_{\rm HS}\) in its two spatial terms. Summing over nine directions costs \(72a\), or \(144a\) for \(2\mathscr C\). These estimates use \(\|([H,Y_I])_I\|_{\rm HS}\le2\|Y\|_{\rm rc}\|H\|_{\rm HS}\), so no color dimension enters.

The three terms of (13), now estimated using (19), (21)–(23), cost at most \(2r_0\), \(14r_0\), and \(3r_0/2\), respectively, times \(\|z\|_{\rm rc}\|H\|\). Thus

\[
\|(\partial_H\mathcal K)z\|
\le20r_0\|z\|_{\rm rc}\|H\|.
\tag{24}
\]

In (16), apply the right resolvent in the row-and-column norm and the left factors in Hilbert–Schmidt operator norm. Replacing both lower spectral scales in its scalar integral by \(r_0^2/4\) gives a majorant below \(3/r_0^2\). Equation (24) therefore yields

\[
\|(T^{-1}\partial_HT)z\|
\le\frac{60}{r_0}\|z\|_{\rm rc}\|H\|.
\tag{25}
\]

Finally, \(z=T^{-1}Q^*Y\), so (20) and \(\|Q^*\|_{\rm rc}<2\) give \(\|z\|_{\rm rc}\le4\|Y\|_{\rm rc}\le12a_Y\). This proves (5).

## Equivariance and scope

The center is block scalar, the Kato equation is covariant under residual block conjugation, and the physical Hessian is equivariant. Its positive fractional powers preserve that equivariance. Hence both the coordinate map \(Y=QTz\) and its usual determinant-normalized unitary action on fast wavefunctions preserve the residual equivariance condition.

The identities concern derivatives in internal directions at fixed center. They do not estimate center derivatives. They include every fast coordinate and every fermion state; no oscillator vacuum projection is used.

The squeeze satisfies \(T^*\Omega T=r_0I\), which identifies its Gaussian purpose. It does not turn the complete anisotropic excitation operator into a scalar-frequency Hamiltonian with unchanged eigenvalues. Any subsequent comparison must retain or bound the actual frequencies and include the induced dilation generators. This note supplies the derivative estimates for that step, not a full physical heat-trace comparison.
