# Regular commuting normal geometry

At a regular commuting tuple, the derivative of the scaled Moreau probe is exactly the orthogonal tangent projection, independently of the Moreau parameter. The regularized gauge subtraction therefore leaves the Cartan dimension \(9(N-1)\) plus an explicit inertia defect. There is also a quantitative normal tube on which the Moreau probe equals the nearest commuting projection exactly. These are local geometric statements; they do not evaluate the remaining coupled Gibbs current.

Use the definitions of \(\Phi,\Phi_\lambda,B_\lambda\) from [regularized commuting probe](regularized-commuting-probe.md), and write \(d=N^2-1\), \(r=N-1\), and \(D=9d\). All tuple norms below are Euclidean Hilbert–Schmidt norms. The parameter \(\lambda>0\) is fixed.

## Exact derivative

Let

\[
C_I=\operatorname{diag}(c_{1,I},\ldots,c_{N,I}),\qquad
r_{ab}=c_a-c_b,\qquad
g=\min_{a<b}|r_{ab}|>0.
\tag{1}
\]

For a Hermitian tuple \(H\), write \(H_{ab}\in\mathbb C^9\) for its spatial vector on the root \(ab\). The tangent and normal projections of the regular commuting manifold satisfy

\[
\begin{aligned}
(P_TH)_{I,aa}&=H_{I,aa},&
(P_TH)_{ab}&=\frac{r_{ab}(r_{ab}\cdot H_{ab})}{|r_{ab}|^2},\\
(P_NH)_{I,aa}&=0,&
(P_NH)_{ab}&=H_{ab}-\frac{r_{ab}(r_{ab}\cdot H_{ab})}{|r_{ab}|^2}.
\end{aligned}
\tag{2}
\]

Here the dot with the real vector \(r_{ab}\) is extended complex linearly. In each unordered root there are two real tangent gauge directions and sixteen real normal directions. The diagonal tangent space has dimension \(9r\). Consequently

\[
\dim T_C\mathcal M=9r+(d-r)=d+8r.
\tag{3}
\]

The nearest projection is smooth near \(C\), with derivative \(P_T\), as is also established directly by the quantitative tube below. Since \(\nabla\Phi\) is that projection there,

\[
\begin{aligned}
D^2\Phi(C)[H,H]
&=\sum_I\|\operatorname{diag}H_I\|_{\mathrm{HS}}^2
+2\sum_{a<b}\frac{|r_{ab}\cdot H_{ab}|^2}{|r_{ab}|^2},\\
D^2\!\left(\frac12d_{\mathcal M}^2\right)(C)[H,H]
&=2\sum_{a<b}
\left(|H_{ab}|^2-\frac{|r_{ab}\cdot H_{ab}|^2}{|r_{ab}|^2}\right).
\end{aligned}
\tag{4}
\]

At the input \(C\), the proximal minimizer is \(Z_\lambda=C/(1+\lambda)\): its nearest commuting point is itself, and \(C=Z_\lambda+\lambda\nabla\Phi(Z_\lambda)\). If \(H_Z=D^2\Phi(Z_\lambda)\), implicit differentiation of the proximal equation gives

\[
DB_\lambda(C)
=(1+\lambda)H_Z(I+\lambda H_Z)^{-1}.
\tag{5}
\]

Scaling a regular commuting tuple does not change its tangent space, so \(H_Z=P_T\). Hence

\[
\boxed{DB_\lambda(C)=P_T.}
\tag{6}
\]

There is no factor \(1+\lambda\) or \(\lambda^{-1}\) in (6), and every root-normal eigenvalue is zero.

## Gauge subtraction

Let \(\mathcal A_Xa=(i[a,X_I])_{I=1}^9\), let \(\mathcal I_X=\mathcal A_X^*\mathcal A_X\), and define the soft gauge projection

\[
P_{g,R}(X)=\mathcal A_X(\mathcal I_X+R^2)^{-1}\mathcal A_X^*,
\qquad R>0.
\tag{7}
\]

At \(C\), the color Cartan space is the kernel of \(\mathcal I_C\). Each real root generator has inertia eigenvalue \(|r_{ab}|^2\). On the corresponding gauge tangent direction, \(P_{g,R}(C)\) has eigenvalue \(|r_{ab}|^2/(|r_{ab}|^2+R^2)\); it vanishes on the diagonal tuple space and the root-normal space. Equations (2) and (6) give the exact identity

\[
\boxed{
\operatorname{Tr}_{\mathcal V}\!\left[
(I-P_{g,R}(C))DB_\lambda(C)\right]
=9(N-1)+2\sum_{a<b}
\frac{R^2}{|c_a-c_b|^2+R^2}.}
\tag{8}
\]

Thus the inertia defect, rather than the full orbit dimension \(N^2-N\), survives at the regular commuting base point.

## Quantitative tube

There is a direct global chord estimate at the regular point \(C\). For an arbitrary tuple \(H\), define

\[
(\mathcal L_CH)_{IJ}=[C_I,H_J]-[C_J,H_I],\qquad I<J.
\]

The root identity is

\[
\|\mathcal L_CH\|^2
=2\sum_{a<b}|r_{ab}|^2|(P_NH)_{ab}|^2
\ge g^2|P_NH|^2.
\tag{9}
\]

If \(C+H\) is commuting, then \((\mathcal L_CH)_{IJ}=-[H_I,H_J]\). For Hermitian \(A,B\), diagonalizing \(A\) shows
\(\|[A,B]\|_{\mathrm{HS}}^2\le2\|A\|_{\mathrm{HS}}^2\|B\|_{\mathrm{HS}}^2\): use \((a_i-a_j)^2\le2\sum_k a_k^2\) in the matrix-entry formula. Therefore

\[
\sum_{I<J}\|[H_I,H_J]\|_{\mathrm{HS}}^2
\le |H|^4,\qquad
\boxed{|P_NH|\le\frac{|H|^2}{g}\quad(C+H\in\mathcal M).}
\tag{10}
\]

Take \(n\in N_C\mathcal M\), with \(e=|n|\). For every competing commuting tuple \(C+H\),

\[
|C+n-(C+H)|^2-|n|^2
=|H|^2-2\langle n,H\rangle
\ge\left(1-\frac{2e}{g}\right)|H|^2.
\tag{11}
\]

Thus \(C\) is the globally unique nearest commuting point to \(C+n\) whenever \(2e<g\). This excludes competing branches as well as focal failure at the stated normal displacement.

For the Moreau probe, apply (11) at \(C_0=C/(1+\lambda)\), whose joint gap is \(g/(1+\lambda)\). If

\[
\boxed{2(1+\lambda)e<g,}
\tag{12}
\]

then \(Z=C_0+n\) has unique nearest point \(C_0\). Its proximal equation is \(X=Z+\lambda C_0=C+n\), and therefore

\[
\boxed{B_\lambda(C+n)=C.}
\tag{13}
\]

This is an exact statement about the unsmoothed field, on an explicit tube. It requires the error norm \(e=d_{\mathcal M}(C+n)\) to be small against the minimum joint gap.

## Curvature derivative in the tube

For tangent vectors \(H=D+i[A,C]\) and \(K=E+i[B,C]\), with \(D,E\) diagonal and \(A,B\) off diagonal, the second fundamental form is

\[
\mathrm{II}(H,K)
=P_N\!\left(
i[A,E]+i[B,D]
-\frac12[A,[B,C]]
-\frac12[B,[A,C]]
\right).
\tag{14}
\]

The normal part is independent of the particular local parametrization used to obtain this mixed derivative. Define the shape operator by
\(\langle S_nH,K\rangle=\langle n,\mathrm{II}(H,K)\rangle\).
Applying (10) to a commuting curve with initial velocity \(H\) gives

\[
\|\mathrm{II}(H,H)\|\le\frac{2|H|^2}{g},
\qquad
\|S_n\|\le\eta:=\frac{2e}{g}.
\tag{15}
\]

The normal bundle map consequently has nonsingular tangent derivative \(I-S_n\) when \(\eta<1\). Together with the uniqueness in (11), this proves smoothness of the nearest projection in a neighborhood of each such \(C+n\). Under the stricter Moreau condition (12), equality (13) persists in a neighborhood, and

\[
\boxed{
DB_\lambda(C+n)=(I-S_n)^{-1}P_T,\qquad
0\le DB_\lambda(C+n)\le\frac{P_T}{1-\eta}.}
\tag{16}
\]

The local rank is \(d+8r\). Equation (16) is justified by the tube; it is not a rank assertion outside that tube. It can also be obtained from (5): scaling \(C\) by \(1/(1+\lambda)\) multiplies its shape operator at the same \(n\) by \(1+\lambda\), which cancels the Moreau factor.

For a concrete local trace estimate, the ridge variational identity is

\[
\langle v,(I-P_{g,R}(X))v\rangle
=\min_a\bigl(|v-\mathcal A_Xa|^2+R^2|a|^2\bigr).
\tag{17}
\]

On a unit gauge tangent vector at \(C\), take \(a=\mathcal A_C^+v\). Then \(|a|\le g^{-1}\), and \(\|\mathcal A_n\|\le2e\). Since \(0\le I-P_{g,R}\le I\), equations (16)–(17) imply

\[
0\le\operatorname{Tr}\!\left[
(I-P_{g,R}(C+n))DB_\lambda(C+n)\right]
\le\frac{1}{1-\eta}
\left[
9r+(d-r)\min\left\{1,\frac{R^2+4e^2}{g^2}\right\}
\right].
\tag{18}
\]

This estimate is local and deliberately retains the dependence on the error-to-gap ratio. It is not a bound on the complete normal current.

## Smoothed origin

The opposite extreme rules out extending the regular-stratum conclusion to a global contact bound. For any \(X\), a tuple retaining only the largest one of its nine matrix components is commuting. Thus

\[
\Phi(X)\ge\frac{|X|^2}{18},\qquad
\Psi_\lambda(X)\ge\Phi(X),\qquad
X\cdot B_\lambda(X)=2\Psi_\lambda(X)\ge\frac{|X|^2}{9}.
\tag{19}
\]

Let \(G\) be a standard Gaussian in \(\mathcal V\), and smooth at any positive coordinate width \(\sigma\):
\(\overline B(X)=\mathbb E B_\lambda(X+\sigma G)\).
Gaussian integration by parts and degree-one homogeneity give

\[
\boxed{
\operatorname{Tr}D\overline B(0)
=\sigma^{-1}\mathbb E\,G\cdot B_\lambda(\sigma G)
=\mathbb E\,G\cdot B_\lambda(G)
\ge\frac D9=N^2-1.}
\tag{20}
\]

The width cancels. Also \(P_{g,R}(0)=0\). Hence the smoothed normal contact is extensive at the origin for every positive smoothing width. Gauge and spatial invariance in fact force \(D\overline B(0)\) to be a scalar multiple of the identity; (20) makes that scalar at least \(1/9\). This is a pointwise observation, with no conclusion about the probability of the origin or any actual Gibbs expectation.

## Missing current stability

The known actual-state approximation controls \(\langle d_{\mathcal M}(X)^2/N\rangle\). It does not control the ratio \(d_{\mathcal M}(X)/g(C_X)\), the probability of joint collisions, or the error after excluding the complement of (12). The minimum gap can vanish while the normalized commuting error is small. In particular, the all-regular tube is not by itself a rank-uniform localization argument.

Gaussian smoothing also averages shifted configurations. The existing bound
\(\mathbb E_G d_{\mathcal M}(X+\sigma G)^2\le d_{\mathcal M}(X)^2+D\sigma^2\)
controls their distance but supplies no joint-gap estimate. Equations (13) and (16) therefore cannot be applied to the smoothed field without additional information.

On the tube the source is exactly the nearest commuting tuple. This removes its component in \(N_C\mathcal M\), but the moving tangent space still produces (16), and the complete current retains the coupled derivative, momentum, and fermionic terms. A bound for the scalar trace alone neither controls nor replaces that current. The useful unresolved estimate is a source decomposition whose remainder is small in the actual Ward norm \(\langle |b_{\mathrm{rem}}|^2/N\rangle^{1/2}\), with the corresponding complete source current kept intact.

For a coarse center \(C=\bigoplus_p c_p I_{n_p}\), distinct cluster centers give the analogue of (9) only on the root-normal interblock space. The kernel now contains every within-block tuple variation, not merely a Cartan variation. The chord estimate therefore controls only the transverse interblock component; it does not identify the nearest commuting point in any internally noncommuting block. An extension allowing arbitrary within-block dynamics needs a quantitative block decomposition theorem for the probe, or a bound on the resulting internal source amplitude in the Ward norm. It must accommodate internal collisions directly. An intercluster gap alone does not supply that missing identification.
