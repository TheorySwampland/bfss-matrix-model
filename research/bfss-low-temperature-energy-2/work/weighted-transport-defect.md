# Weighted transport defect

Every multiplication defect in the balanced supercharge split, apart from its relative Clifford-curvature potential, has a rank-uniform actual Gibbs bound after division by the radius weight. The quartic cross term is controlled by the polar supersymmetric force estimate, rather than the separate unweighted quartic expectation. The residual Yukawa and filter tensors have a direct pointwise radius bound.

Combined with the positive-square comparison, this isolates one remaining weighted curvature expectation. It does not prove that expectation has the required rank limit.

## Field and weight

Use the homogeneous regularization and its final parameter-one normalized Moreau field from [homogeneous Moreau transport](homogeneous-moreau-transport.md):

\[
B=2\nabla(F_\varepsilon)_1,
\qquad H=DB,
\qquad r_B=X-B,
\qquad E_H=H^2-H.
\tag{1}
\]

The letter \(r_B\) denotes a tuple residual; the Euclidean scalar radius below is \(\varrho=|X|\). Since \(0\le D^2F_\varepsilon\le2I\), the envelope formula gives the stronger bound

\[
0\le H\le\frac43I,
\qquad \|E_H\|\le\frac49,
\qquad \operatorname{Lip}(B)\le\frac43,
\qquad \operatorname{Lip}(r_B)\le1.
\tag{2}
\]

Also \(|B|,|r_B|\le|X|\), and both fields are equivariant. Put

\[
W=\frac N2\varrho^2=N^2w,
\qquad D=9(N^2-1).
\tag{3}
\]

All identities and estimates below use the actual configuration and original fermion module. The notation \(\mathcal B,\mathcal L,V_{\rm s},V_{\rm f},V_\times,Z_H,Q_{\rm s}\) is defined in [balanced supercharge split](balanced-supercharge-split.md).

## Quartic cross term

An equivariant \(L\)-Lipschitz field obeys \(V(B(X))\le L^4V(X)\). Thus

\[
V(B)\le(4/3)^4V(X),\qquad V(r_B)\le V(X),
\qquad V_{\rm s}\le2[1+(4/3)^4]V(X).
\tag{4}
\]

There is also a direct estimate for the other square. Since
\((\mathcal L_BX)_{IJ}=([X_I,B_J]-[X_J,B_I])/i\),

\[
\begin{aligned}
\|\mathcal L_BX\|^2
&\le2\sum_{I,J}\|[X_I,B_J]\|_{\rm HS}^2\\
&\le2(4/3)^2\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2
=4(4/3)^2\|\mathcal B(X)\|^2.
\end{aligned}
\]

Therefore \(V_{\rm f}\le4(4/3)^2V(X)\). The signed cross term satisfies

\[
\boxed{
|V_\times|\le2\sqrt{V_{\rm s}V_{\rm f}}
\le\frac{16\sqrt{674}}{27}V(X)
\le16V(X).}
\tag{5}
\]

This is an estimate for the complete quartic cross term, including noncommutativity of \(B\).

## Yukawa tensor

The Hilbert–Schmidt norm of the linearized commutator map has an exact color count:

\[
\boxed{\|\mathcal L_Z\|_{\rm HS}^2=16N|Z|^2.}
\tag{6}
\]

For each spatial pair, the two possible input components contribute the adjoint Casimir \(\sum_a\|[t_a,Z_I]\|^2=2N\operatorname{Tr}Z_I^2\). Each spatial component occurs in eight pairs, proving (6).

The full-module Yukawa estimate in the split note now gives, for every real matrix \(M\),

\[
\|\mathcal Y_Z(M)\|
\le\frac{\sqrt D}{2}\|\mathcal L_ZM\|_{\rm HS}
\le2\sqrt{ND}\,\|M\|\,|Z|.
\tag{7}
\]

Since \(Z_H=\mathcal Y_B(H)+\mathcal Y_X(E_H)\) and \(\mathcal F(r_B)=\mathcal Y_{r_B}(I)\), (2)–(3) imply the pointwise bounds

\[
\boxed{
\frac{\|\mathcal F(r_B)\|}{W}\le\frac{6\sqrt2}{\sqrt w},
\qquad
\frac{\|Z_H\|}{W}\le\frac{32\sqrt2}{3\sqrt w}.}
\tag{8}
\]

No bound on the unweighted background term \(\mathcal F(B)\) has been introduced. In particular the tensor \(D(\mathcal B\circ B)\) need not be estimated separately in an unweighted norm for this application.

## Scalar geometric term

Write \(h=\operatorname{tr}H\). The scalar multiplication term in the stronger positive-square comparison is

\[
W_{\rm geom}
=\frac1N\Delta h
-\frac5{4N}\operatorname{Tr}(H\nabla^2h)
-\frac5{8N}|\nabla h|^2.
\tag{9}
\]

The homogeneous smoothing has the derivative bounds

\[
|\nabla h|^2
+|\Delta h|
+|\operatorname{Tr}(M\nabla^2h)|
\le C\frac{D^2}{\varepsilon^2\varrho^2},
\qquad \|M\|\le2.
\tag{10}
\]

Here \(H\) is the final envelope Hessian in (1), not the pre-envelope Hessian. The following derivative argument accounts for the dimension in (10). At fixed Gaussian width \(\sigma\), full derivative symmetry gives, for symmetric fixed matrices \(M_1,M_2\),

\[
\begin{aligned}
D^4(\eta_\sigma*\Psi):(M_1,M_2)
=\sigma^{-2}\mathbb E\big[
Z^{\mathsf T}M_1H_0M_2Z
-\operatorname{Tr}(M_1H_0M_2)\big].
\end{aligned}
\tag{11}
\]

Thus its magnitude is at most \(CD\|M_1\|\|M_2\|/\sigma^2\). Matrix Hermite orthogonality also gives
\(\|D(\eta_\sigma*H_0)\|_{\rm HS}^2\le CD/\sigma^2\).
In the explicit homogeneous Hessian formula from the linked transport note, differentiating the angular projectors and radial factors costs at most \(CD/\varrho^2+CD/(\varepsilon\varrho^2)\) in a double contraction. The main fourth derivative and third-derivative square cost \(CD/\sigma^2=CD^2/(\varepsilon^2\varrho^2)\), with \(\sigma=\varepsilon\varrho/\sqrt D\). The trace correction has prefactor \(\varepsilon^2/D\), which cancels its additional trace. Consequently the base homogeneous scalar satisfies the contracted fourth-derivative bound and
\(\|D^3F_\varepsilon\|_{\rm HS}^2\le CD^2/(\varepsilon^2\varrho^2)\).

To pass to the envelope, let \(G=D^2F_\varepsilon(z)\), \(K=(I+G)^{-1}\), and \(z=\operatorname{prox}_{F_\varepsilon}(X)\). Then \(H=2GK\), \(Dz=K\), and \(|X|\le3|z|\). Differentiating \(h=2\operatorname{Tr}(GK)\), its first matrix derivative is \(2K^2\), and its second matrix derivative is bounded in Hilbert–Schmidt bilinear norm by a numerical constant. The chain rule therefore contains only the contracted fourth derivative above, quadratic terms in \(D^3F_\varepsilon\), and products of its contracted third derivatives. All have the bound in (10); every resolvent factor has norm at most one. This proves (10), including the dependence on \(D\).

Equations (3), (9), and (10) yield

\[
\boxed{
\frac{(W_{\rm geom})_+}{W}
\le C\frac{D^2}{N^4}\frac1{\varepsilon^2w^2}
\le\frac C{\varepsilon^2w^2}.}
\tag{12}
\]

## Actual Gibbs estimate

Use the original physical Gibbs density \(\rho_{\beta,s}\), the normalized energy \(u_E=N^{-2}\langle H_s\rangle\), and the radial cutoff \(f_R\) from [polar thermal source](polar-thermal-source.md). It is supported in \(w\ge R^2\) and equals one on \(w\ge4R^2\). That note proves

\[
\left\langle f_R^2\frac VW\right\rangle
\le C_\chi\left[
\frac{u_E}{R^2}+\frac1R+\frac1{N^4R^4}\right].
\tag{13}
\]

Consequently (5), (8), and (12) prove the actual-state estimate

\[
\boxed{
\left\langle\frac{f_R^2}{W}
\left[|V_\times|+\|\mathcal F(r_B)\|+\|Z_H\|
+(W_{\rm geom})_+\right]\right\rangle
\le C_\chi\left[
\frac{u_E}{R^2}+\frac1R+
\frac1{N^4R^4}+\frac1{\varepsilon^2R^4}\right].}
\tag{14}
\]

All constants are rank independent. In particular the energy input is \(u_E=O_I(\log(e/s))\), rather than the separate kinetic or potential expectation.

For the positive-square application set \(g_R=f_R/\sqrt W\). The actual Gibbs localization identity gives

\[
\langle g_R H_0g_R\rangle
\le\|g_R\|_\infty^2\langle H_s\rangle
+\frac1{2N}\|\nabla g_R\|_\infty^2
\le\frac{u_E}{R^2}+\frac{C_\chi}{N^4R^4}.
\tag{15}
\]

The curvature potential \(\mathscr R_H\) in the split note is positive and is a multiplication operator. Applying that note's stronger square inequality to \(g_R\) times every Gibbs eigenvector, and using (14)–(15), yields

\[
\boxed{
\frac1{16}\sum_\alpha
\|Q_{{\rm s},\alpha}g_R\|_\rho^2
\le C_\chi\left[
\frac{u_E}{R^2}+\frac1R+
\frac1{N^4R^4}+\frac1{\varepsilon^2R^4}\right]
+\frac{75}{8N}
\left\langle\frac{f_R^2\mathscr R_H}{W}\right\rangle.}
\tag{16}
\]

The support condition for that square inequality is automatic here: the homogeneous Gaussian averaging gives a strictly positive Hessian at every nonzero point, and the Moreau resolvent preserves it. To see strict positivity, condition in (2) of the homogeneous smoothing construction on the Gaussian column determining \((I+qG)X\). A direction transverse to \(X\) retains positive conditional variance proportional to \(q^2\operatorname{Tr}H_0\); a radial direction has positive quadratic form \(2\Psi((I+qG)X)/|X|^2\). The elementary bound \(\Psi(Y)\ge\Phi(Y)\ge|Y|^2/18\) makes both positive almost surely where required: the second inequality follows by diagonalizing a component with maximal Frobenius norm and retaining its diagonal tuple. No uniform lower eigenvalue is asserted or used.

For \(\varepsilon=s^\gamma\), \(R^2=s^{-\delta}\), \(0<2\gamma<\delta<1\), every displayed term outside the final curvature expectation tends to zero and remains integrable after division by \(s\). The existing generic Clifford estimate for \(\mathscr R_H\) loses an additional factor of \(D\); (16) does not remove that loss. The remaining task is an actual-state or structural bound on this relative curvature potential, together with the finite-transport comparison needed to use the infinitesimal split. All other radius-weighted multiplication defects are controlled by (14).
