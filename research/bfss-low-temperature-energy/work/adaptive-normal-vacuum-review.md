# Adaptive normal vacuum review

The complete twenty-equation [source](adaptive-normal-vacuum.md) passes this independent audit, including the induced normal connection, the complex Gaussian normalization, and its rank dependence. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), and [normal screen moment](normal-screen.md) were read. The derivation below independently recovers the source theorem and improves its constant after replacing the intrinsic inverse trace by its uniform bound.

## Geometric derivative

Use \(W=M_{n,q}(\mathbb C)\), \(L:W\to W^{\oplus9}\), \(G=L^*L\ge c1\), and a complex isometry \(V\) onto \(\ker L^*\). Write

\[
\Pi=LG^{-1}L^*,\qquad V^*V=1,\qquad VV^*=1-\Pi,
\qquad \alpha=V^*dV.
\tag{1}
\]

The connection matrix \(\alpha\) is anti-Hermitian. A normal vector \(Vz\) is parallel exactly when \(dz=-\alpha z\). Thus the induced connection on a fiber endomorphism \(F\) is \(\nabla F=dF+[\alpha,F]\). For \(F=V^*PV\), differentiation of \(L^*V=0\) gives

\[
\Pi\,dV=-LG^{-1}(dL)^*V,
\qquad
\boxed{\quad
\nabla F
=V^*(dP)V
-V^*PLG^{-1}(dL)^*V
-V^*(dL)G^{-1}L^*PV.
\quad}
\tag{2}
\]

Indeed \(dV=V\alpha+\Pi dV\); the two tangential frame terms in \(dF\) cancel \([\alpha,F]\). Formula (2) is exact and does not replace the normal connection by ordinary differentiation in a chosen frame.

## Gaussian metric

Let \(d=\dim_{\mathbb C}\ker L^*=8nq\), \(\Omega=F^{1/2}\), and choose any fixed positive \(\gamma\). The normalized complex Gaussian is

\[
\phi_\Omega(z)
=\det(\gamma\Omega/\pi)^{1/2}
\exp(-\gamma z^*\Omega z/2).
\tag{3}
\]

The constant \(\gamma\) incorporates the chosen real-coordinate and physical-mass convention; its value cancels from the metric below. The physical rectangular coordinate of the screen source is \(z=(a+b^\dagger)/\sqrt{2M}\), whose unit-frequency vacuum has \(\mathbb E(zz^*)=(2M)^{-1}1\). Thus the source correctly uses \(\gamma=2M\), with exponent \(-Mz^*\Omega z\) and covariance \((2M\Omega)^{-1}\). In a parallel frame at the point under consideration, differentiation gives

\[
\nabla_a\phi_\Omega
=\frac12
\left[
\operatorname{Tr}(\Omega^{-1}\nabla_a\Omega)
-\gamma z^*(\nabla_a\Omega)z
\right]\phi_\Omega.
\tag{4}
\]

The probability covariance is \(\mathbb E(zz^*)=\gamma^{-1}\Omega^{-1}\). Complex Wick contraction therefore gives the exact identity

\[
\|\nabla_a\phi_\Omega\|^2
=\frac14
\operatorname{Tr}_{\mathbb C}
\left(\Omega^{-1}\nabla_a\Omega\,
\Omega^{-1}\nabla_a\Omega\right).
\tag{5}
\]

The factor is \(1/4\) for a complex trace, equivalently \(1/8\) for the trace of the realification. In particular, treating the complex trace as a real trace would lose a factor two.

Since the connection respects products,
\(\nabla_aF=\Omega\nabla_a\Omega+(\nabla_a\Omega)\Omega\).
In an eigenbasis of \(\Omega\), with eigenvalues \(\lambda_i>0\),

\[
\|\nabla_a\phi_\Omega\|^2
=\frac14\sum_{i,j}
\frac{|(\nabla_aF)_{ij}|^2}
{\lambda_i\lambda_j(\lambda_i+\lambda_j)^2}
\le
\frac1{16}
\|F^{-1/2}(\nabla_aF)F^{-1/2}\|_{\mathrm{HS}}^2.
\tag{6}
\]

This comparison uses only
\((\lambda_i+\lambda_j)^2\ge4\lambda_i\lambda_j\);
it requires no commutation between \(F\) and its derivative.

## Intrinsic term

Put

\[
p=\omega^2 1_n+c_1\sum_I A_I^2,\qquad
P=1_9\otimes p\otimes1_q,\qquad
F=V^*PV,
\qquad \omega,c_1>0.
\tag{7}
\]

Let \(t_\beta\) be a trace-orthonormal Hermitian basis of the allowed corner variations. For the full traceless corner space,
\(\sum_\beta t_\beta^2=h1_n\), \(h=n-n^{-1}\).
Full Hermitian variations have \(h=n\).
Index the nine copies by \(a=(I,\beta)\).

The map \(J=P^{1/2}VF^{-1/2}\) is an isometry. Consequently

\[
\begin{aligned}
&\|F^{-1/2}V^*(D_aP)VF^{-1/2}\|_{\mathrm{HS}}\\
&\hspace{20pt}=
\|J^*P^{-1/2}(D_aP)P^{-1/2}J\|_{\mathrm{HS}}
\le\|P^{-1/2}(D_aP)P^{-1/2}\|_{\mathrm{HS}}.
\end{aligned}
\tag{8}
\]

Write \(B_{I\beta}=p^{-1/2}A_I t_\beta p^{-1/2}\). The derivative in (8) is the tensor repetition of \(c_1(B_{I\beta}+B_{I\beta}^*)\). Moreover

\[
\begin{aligned}
\sum_{I,\beta}\|B_{I\beta}\|_{\mathrm{HS}}^2
&\le\omega^{-2}
\sum_{I,\beta}
\operatorname{Tr}(p^{-1}A_I t_\beta^2 A_I)\\
&=\frac h{\omega^2}
\operatorname{Tr}\left(p^{-1}\sum_I A_I^2\right)
\le\frac{hn}{c_1\omega^2}.
\end{aligned}
\tag{9}
\]

The first inequality removes one factor \(p^{-1}\le\omega^{-2}1\) inside a positive trace. The equality uses the basis Casimir before estimating the remaining \(A\)-dependence. In the last inequality, \(p\) commutes with \(\sum_I A_I^2\) and \(c_1\sum_I A_I^2\le p\).

Using \(\|B+B^*\|_{\mathrm{HS}}^2\le4\|B\|_{\mathrm{HS}}^2\), and the ambient multiplicity \(9q\), gives

\[
\boxed{\quad
\sum_a
\|F^{-1/2}V^*(D_aP)VF^{-1/2}\|_{\mathrm{HS}}^2
\le\frac{36c_1hnq}{\omega^2}.
\quad}
\tag{10}
\]

No radial bound or Schatten-four moment is used in (10). The source gives the distinct bound \(324c_1hq\operatorname{Tr}p^{-1}\), which is also valid. After replacing its inverse trace by \(n/\omega^2\), equation (10) improves the resulting uniform constant by a factor nine; it does not assert the same improvement with the inverse trace retained.

## Extrinsic term

Set \(D_a=D_aL\) and

\[
X=F^{-1/2}V^*PLG^{-1},\qquad
Y_a=D_a^*VF^{-1/2}.
\tag{11}
\]

Then the weighted second term of (2) is \(XY_a\). The operator \(JJ^*\), for the isometry \(J\) in (8), is a projection and hence at most one. Therefore

\[
\begin{aligned}
\|X\|_{\mathrm{HS}}^2
&=\operatorname{Tr}
G^{-1}L^*PVF^{-1}V^*PLG^{-1}\\
&\le\operatorname{Tr}G^{-1}L^*PLG^{-1}
\le\frac1c\operatorname{Tr}(P\Pi).
\end{aligned}
\tag{12}
\]

The last step follows from
\(LG^{-2}L^*\le c^{-1}LG^{-1}L^*=c^{-1}\Pi\).
All traces in (12) are positive traces, so no inequality between noncommuting products is presumed.

The elementary corner-derivative identity is
\(\sum_aD_a^*D_a=9h1_W\).
Since \(VF^{-1}V^*\le\omega^{-2}1\), it implies

\[
\sum_aY_aY_a^*
\le\frac{9h}{\omega^2}1_W,
\qquad
\boxed{\quad
\sum_a\|XY_a\|_{\mathrm{HS}}^2
\le\frac{9h}{\omega^2c}\operatorname{Tr}(P\Pi).
\quad}
\tag{13}
\]

The adjoint term in (2) has the same summed Hilbert–Schmidt square. Thus (6), the three-term squared triangle inequality, (10), and (13) prove

\[
\boxed{\quad
\sum_a\|\nabla_a\phi_\Omega\|^2
\le
\frac{27}{4}\frac{c_1hnq}{\omega^2}
+\frac{27}{8}\frac h{\omega^2c}
\operatorname{Tr}(P\Pi).
\quad}
\tag{14}
\]

On the radial core \(\sum_I\operatorname{Tr}A_I^2\le Kn\),
\(\operatorname{Tr}(P\Pi)\le\operatorname{Tr}P
\le9nq(\omega^2+c_1K)\).
Since \(h\le n\), (14) yields

\[
\sum_a\|\nabla_a\phi_\Omega\|^2
\le
n^2q
\left[
\frac{27c_1}{4\omega^2}
+\frac{243(\omega^2+c_1K)}{8\omega^2c}
\right].
\tag{15}
\]

With physical kinetic coefficient \(1/(2M)\), \(M\ge n\), this is an \(O_{\omega,c_1,K}(nq(1+c^{-1}))\) vacuum contribution.

## Source audit

The notation \(c_1\) above is the source's \(\kappa\). Its Gaussian uses the choice \(\gamma=2M\), matching the physical rectangular-coordinate covariance of the screen source. Every source equation was checked against the independent derivation:

* Source (1)–(3) specify the actual normal space, a positive compressed precision, and a correctly normalized complex Gaussian. The determinant \(\det(2M\Omega)\) and exponent \(-Mz^*\Omega z\) give position covariance \((2M\Omega)^{-1}\); this also matches the actual coordinate convention, beyond merely matching the determinant to the exponent.
* Source (6)–(10) give exactly the projection derivative, covariant compression, corner derivative Casimir, and weighted compression proved in (1)–(2), (8), and (13) above.
* Source (11) follows from \(\|p^{-1/2}A_I\|^2\le c_1^{-1}\), which is valid for noncommuting \(p,A_I\) because \(c_1A_I^2\le p\). Summing the nine derivatives and the separate \(9q\) ambient trace multiplicity proves source (12) with coefficient \(324\). These two factors nine have different origins.
* Source (13)–(16) agree with (11)–(13) above; in particular the trace of \(P\), rather than \(\|P\|_{\rm op}\) times the fiber dimension, controls the changing normal space.
* Source (17) is the three-term squared triangle inequality. Its coefficients are \(3\cdot324=972\) and \(3\cdot2\cdot9\cdot9=486\).
* Source (18)–(20) agree with (5)–(6), including the complex trace factor and the noncommutative Sylvester equation. Division by \(16\) gives \(972/16<64\) and \(486/16<32\), proving source (4).
* Source (5) follows from the radial trace bound, \(\operatorname{Tr}p^{-1}\le n/\omega^2\), and \(h/M\le1\). Substituting \(c\gtrsim\Lambda^2q/n\) gives the claimed \(O(nq+n^2/\Lambda^2)\) physical contribution.

Restriction of the variation space decreases the sum of squared derivatives. Smooth compactly supported sections in the gapped region provide the stated initial domain. The extension requires the displayed scalar error to be integrable in the corresponding form norm, as the source explicitly specifies.

## Scope

The estimates concern the normalized Gaussian vacuum in the actual complex normal fiber and its induced metric connection. They are pointwise base estimates, and hence integrate against any base probability density supported where the hypotheses hold. They do not control the derivative of a squeezed charged carrier, whose derivative also acts on its excited polynomial or Fock factor.

No derivative of a tube measure, horizontal inverse metric, spectator rotation, or support cutoff is included here. In particular, the favorable rank dependence in (15) is not by itself a complete physical trial-state energy bound, a singlet pressure comparison, or a proof of rank convergence.
