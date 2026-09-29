# Spectator volume control

The base-volume determinant and the vertical normal Jacobian of the fixed-spectator chart have kinetic costs controlled by the trace of the inverse orbit inertia. This trace has the useful small-spectator scale supplied by the improved global reach. The result controls two scalar geometric terms; the horizontal derivative of the normal Jacobian, the normal connection on charged sections, and the complete physical recovery energy remain separate.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the physical normalization. The geometric base and exact measures are those of [Fixed spectator tube](fixed-spectator-tube.md), on the enlarged cone of [Fixed spectator reach](fixed-spectator-reach.md). The [complete independent review](spectator-volume-control-review.md) checks every equation and the form-domain extension.

## Inverse inertia

Put \(M=n+q\), \(D=A\oplus B\), and let \(B\) have scalar joint commutant. On the complex rectangular space \(W=M_{n,q}(\mathbb C)\), write

\[
L_I Z=A_IZ-ZB_I,\qquad
G=\sum_I L_I^2\ge c\,1_W,\qquad c>0.
\tag{1}
\]

Each \(L_I\) is self-adjoint in the complex Hilbert–Schmidt inner product. The spectator inertia on traceless anti-Hermitian matrices is

\[
\langle K,\Gamma_B K\rangle
=\sum_I\|[K,B_I]\|_{\rm HS}^2,\qquad
\Gamma_B\ge g\,1,\quad g>0.
\tag{2}
\]

For \(q=1\), this space is zero and its trace below is zero. Let \(\mathfrak m\) be the real space of anti-Hermitian \(M\times M\) matrices with zero \(AA\) block and traceless \(BB\) block. The orbit map and its inertia are

\[
\mathscr L_D K=([K,D_I])_I,\qquad
\Gamma_D=\mathscr L_D^*\mathscr L_D\quad\hbox{on }\mathfrak m.
\tag{3}
\]

The cross and spectator blocks are orthogonal. A cross generator with upper block \(Z\) has squared norm \(2\|Z\|_{\rm HS}^2\), and its image has squared norm \(2\sum_I\|L_IZ\|_{\rm HS}^2\). Therefore

\[
\boxed{\quad
\mathcal R(D):=\operatorname{Tr}_{\mathbb R}\Gamma_D^{-1}
=2\operatorname{Tr}_{W}G^{-1}
+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}
\le\frac{2nq}{c}+\frac{q^2-1}{g}.
\quad}
\tag{4}
\]

The factor two is the realification of the complex cross space. It is not an additional square root in the base determinant.

## Base density

The base Riemannian density relative to flat corner measure and fixed quotient Haar measure is a constant times

\[
f(A)=\det_{\mathbb C}G(A).
\tag{5}
\]

The corner derivative is taken in the affine space of nine Hermitian \(A_I\) with their prescribed fixed traces. Write \(R_{AB}=\operatorname{Tr}_{W}G^{-1}\). Then

\[
\boxed{\quad
|\nabla_A\log f|^2\le4qR_{AB},\qquad
\Delta_A\log f\le18\frac{n^2-1}{n}R_{AB}.
\quad}
\tag{6}
\]

For the gradient, a variation \(H=(H_I)\) gives

\[
d\log f[H]
=2\operatorname{Re}\sum_I
\operatorname{Tr}_W(G^{-1}L_I H_I^{\rm left}).
\tag{7}
\]

Partial trace over the \(q\)-dimensional right factor has Hilbert–Schmidt norm at most \(\sqrt q\). Taking its Hermitian part and then projecting onto traceless corner matrices can only decrease that norm. Also

\[
\sum_I\|G^{-1}L_I\|_{\rm HS}^2
=\sum_I\operatorname{Tr}_W(L_IG^{-2}L_I)
=\operatorname{Tr}_W G^{-1}.
\tag{8}
\]

Equations (7)–(8) prove the first inequality in (6).

For any one coordinate derivative, positive definiteness gives

\[
\partial^2\log\det G
=\operatorname{Tr}(G^{-1}\partial^2G)
-\operatorname{Tr}(G^{-1}(\partial G)G^{-1}(\partial G))
\le\operatorname{Tr}(G^{-1}\partial^2G).
\tag{9}
\]

The omitted term is the squared Hilbert–Schmidt norm of \(G^{-1/2}(\partial G)G^{-1/2}\). For a normalized traceless Hermitian corner basis \(t^a\), one has \(\sum_a(t^a)^2=(n^2-1)1_n/n\). Summing all nine species gives

\[
\sum_{I,a}\partial_{I,a}^2G
=18\frac{n^2-1}{n}\,1_W,
\tag{10}
\]

which proves the Laplacian bound.

For a smooth compactly supported Hilbert-valued section \(u(A)\), integration by parts gives

\[
\begin{aligned}
\int f\,|\nabla_A(f^{-1/2}u)|^2\,dA
&=\int\left(|\nabla_Au|^2+V_f|u|^2\right)dA,\\
V_f&=\frac14|\nabla_A\log f|^2+\frac12\Delta_A\log f\\
&\le\left(q+9\frac{n^2-1}{n}\right)R_{AB}.
\end{aligned}
\tag{11}
\]

The same identity holds for a metric-compatible Hilbert-bundle connection in place of the derivative, because the derivative of the fiber norm is its covariant real pairing. With physical coefficient \(1/(2M)\), the positive allowance in (11) is at most \(5R_{AB}\). This statement concerns the flat corner covariant derivative and its base density. The full tube metric and the separate normal Jacobian cannot be omitted when assembling the complete kinetic energy.

## Weighted mean curvature

Let \(\mathcal T_D=T_D\mathcal M_B\), and let \(P_A\) be the orthogonal projection onto traceless \(AA\) corner variations. Every tangent vector has a unique orthogonal decomposition

\[
\xi=H+\mathscr L_D K,\qquad
H=P_A\xi,\quad K\in\mathfrak m.
\tag{12}
\]

Define \(\mathscr K\xi=K\). Its squared Hilbert–Schmidt norm as a map between real Hilbert spaces is \(\|\mathscr K\|_{\rm HS}^2=\mathcal R(D)\). The curve \(e^{tK}(D+tH)e^{-tK}\) lies in the base and has initial velocity \(\xi\). Its acceleration gives the second fundamental form:

\[
\mathrm{II}(\xi,\xi)
=P_N\bigl([K,[K,D]]+2[K,H]\bigr)
=P_N[K,\xi+P_A\xi].
\tag{13}
\]

Here brackets with tuples act componentwise, and \(P_N\) is orthogonal projection onto the normal space.

For any real self-adjoint tangent operator \(0\le\Theta\le2\,1\), define its weighted mean-curvature vector by

\[
H_\Theta
=\sum_{a,b}\Theta_{ab}\,\mathrm{II}(e_a,e_b),
\tag{14}
\]

using any real orthonormal tangent basis. Then

\[
\boxed{\quad \|H_\Theta\|_{\rm HS}^2
\le576M\,\mathcal R(D).\quad}
\tag{15}
\]

To prove this, put \(\xi_l=\Theta^{1/2}e_l\), \(K_l=\mathscr K\xi_l\), and \(V_l=(1+P_A)\xi_l\). Equation (13), polarization, and (14) give

\[
H_\Theta=P_N\sum_l[K_l,V_l],\qquad
\sum_l\|K_l\|_{\rm HS}^2\le2\mathcal R(D).
\tag{16}
\]

As a frame in the ambient real tuple space, \((V_l)\) has covariance at most \(8\,1\), because \(\|1+P_A\|\le2\) and \(\|\Theta\|\le2\). For every species \(I\), the Hermitian matrix frame therefore satisfies

\[
\sum_l V_{l,I}^2
\le8\sum_a(t_M^a)^2
=8\frac{M^2-1}{M}1_M\le8M\,1_M.
\tag{17}
\]

Indeed, the difference of the real coefficient covariance from \(8\,1\) is positive semidefinite; its factorization writes the corresponding difference of matrix squares as a sum of positive Hermitian squares. Thus (17) does not use entrywise positivity of a matrix product.

Matrix row and column Cauchy–Schwarz gives

\[
\begin{aligned}
\left\|\sum_lK_lV_{l,I}\right\|_{\rm HS}^2
&\le\left(\sum_l\|K_l\|_{\rm HS}^2\right)
\left\|\sum_lV_{l,I}^2\right\|_{\rm op},\\
\left\|\sum_lV_{l,I}K_l\right\|_{\rm HS}^2
&\le\left\|\sum_lV_{l,I}^2\right\|_{\rm op}
\left(\sum_l\|K_l\|_{\rm HS}^2\right).
\end{aligned}
\tag{18}
\]

The commutator square costs a factor two on each of these terms. Summing nine species and using that \(P_N\) is a contraction yields \(4\cdot9\cdot8M\cdot2\mathcal R(D)=576M\mathcal R(D)\), as asserted.

## Vertical Jacobian

On the cone \(a(Y)<\sqrt{\min(c(D),g)}/48\), write

\[
J(D,Y)=\det(1-S_Y),\qquad
\Theta_Y=(1-S_Y)^{-1}.
\tag{19}
\]

The reviewed reach theorem gives \(\|S_Y\|<1/2\), so \(0<\Theta_Y\le2\,1\). At fixed \(D\), \(S_Y\) is linear in the normal coordinate. Consequently

\[
\nabla_Y\log J=-H_{\Theta_Y},\qquad
\Delta_Y\log J
=-\sum_\nu\operatorname{Tr}(\Theta_Y S_\nu\Theta_Y S_\nu)\le0,
\tag{20}
\]

where \(\nu\) ranges over an orthonormal real normal basis. Each trace in the sum is nonnegative by symmetric conjugation with \(\Theta_Y^{1/2}\). Applying (15) gives

\[
\boxed{\quad
|\nabla_Y\log J|^2\le576M\mathcal R(D),\qquad
V_J^{\rm vert}:=\frac14|\nabla_Y\log J|^2
+\frac12\Delta_Y\log J\le144M\mathcal R(D).
\quad}
\tag{21}
\]

For every smooth section compactly supported inside the normal cone at fixed \(D\), the exact half-density identity therefore implies

\[
\boxed{\quad
\frac1{2M}\int J\,|\nabla_Y(J^{-1/2}u)|^2\,dY
\le\frac1{2M}\int|\nabla_Yu|^2\,dY
+72\mathcal R(D)\int|u|^2\,dY.
\quad}
\tag{22}
\]

The statement is valid with the complete fermion space as the coefficient space. Integrating over the base gives the same form inequality with the multiplication weight \(\mathcal R(D)\). Approximation extends it to the closure of the compact Dirichlet core for the flat vertical form plus the weighted norm \(L^2(\mathcal R(D)\,d\operatorname{vol}\,dY)\). A section specified directly must have this Dirichlet approximation and weighted integrability. Neither positivity of \(J\) alone nor the ordinary dimension times a crude curvature norm would give this inverse-inertia trace bound.

## Scale and scope

For a translated spectator of amplitude \(\Lambda\) and relative rank \(\zeta=q/n\), the available bounds \(c\gtrsim\Lambda^2\zeta\), \(g\gtrsim\Lambda^2\) imply

\[
\mathcal R(D)\le C\frac{n^2}{\Lambda^2}
\qquad(0<\zeta\le1).
\tag{23}
\]

Both allowances just proved are therefore \(O(n^2/\Lambda^2)\), compatible with the spectator quartic \(O(n^2\zeta\Lambda^4)\). The choice \(\Lambda=\zeta^{-1/6}\) makes these costs \(O(n^2\zeta^{1/3})\). This is an established estimate for these particular scalar geometric terms, not merely a dimension count.

The full singlet kinetic form also contains the inverse tangent metric, covariant derivatives of a charged normal section, and the horizontal derivative of \(\log J\). Those terms are not bounded by (11) or (22). A compatible eight-direction charged state and its complete quartic and Yukawa estimates are still required. The result supplies neither a complete physical recovery map nor a rank-pressure or thermal limit.
