# Regularized commuting probe

A scaled Moreau envelope of the nearest commuting projection gives a globally Lipschitz convex gradient whose distance from the original configuration is no larger than the nearest commuting error. Gaussian smoothing at matrix-coordinate scale \(N^{-1/2}\) then gives an ordinary smooth supercharge current with the same rank-uniform, mass-integrable replacement error. No limit of singular currents is needed for this version.

The regularized field is generally not commuting valued. Its useful properties are its actual source approximation, bounded Hessian, exact gauge normality, and nonnegative quartic force. They do not evaluate the surviving signed thermal current.

## Convex envelope

Let \(\mathcal V\) be the \(D=9(N^2-1)\)-dimensional Euclidean space of traceless Hermitian tuples, and let \(\mathcal M\) be its commuting cone. Use the scalar from [nearest commuting projection](nearest-commuting-projection.md),

\[
\Phi(X)=\sup_{C\in\mathcal M}
\left\{X\cdot C-\frac12|C|^2\right\}
=\frac12\left(|X|^2-d_{\mathcal M}(X)^2\right).
\tag{1}
\]

For \(\lambda>0\), define its Moreau envelope and the scaled gradient

\[
\begin{aligned}
\Phi_\lambda(X)
&=\inf_Z\left\{\Phi(Z)+\frac{|X-Z|^2}{2\lambda}\right\},\\
Z_\lambda(X)&=\operatorname*{argmin}_Z
\left\{\Phi(Z)+\frac{|X-Z|^2}{2\lambda}\right\},\\
q_\lambda(X)&=\nabla\Phi_\lambda(X)
=\frac{X-Z_\lambda(X)}{\lambda},\\
B_\lambda(X)&=(1+\lambda)q_\lambda(X),\qquad
\Psi_\lambda=(1+\lambda)\Phi_\lambda .
\end{aligned}
\tag{2}
\]

The minimizer is unique by strict convexity of the quadratic term. The optimality condition is

\[
q_\lambda\in\partial\Phi(Z_\lambda),\qquad
X=Z_\lambda+\lambda q_\lambda.
\tag{3}
\]

Monotonicity of \(\partial\Phi\), applied at two minimizers, gives
\(\lambda|q_\lambda(X)-q_\lambda(Y)|^2
\le(q_\lambda(X)-q_\lambda(Y))\cdot(X-Y)\).
Consequently \(B_\lambda=\nabla\Psi_\lambda\) is globally Lipschitz with

\[
L_\lambda=\frac{1+\lambda}{\lambda},\qquad
0\le DB_\lambda\le L_\lambda I
\quad\text{almost everywhere}.
\tag{4}
\]

The envelope preserves degree-two homogeneity, evenness, gauge invariance and spatial rotation invariance. Its gradient is degree-one homogeneous, odd, gauge equivariant and spatially equivariant. In particular \(B_\lambda(0)=0\).

## Exact approximation inequality

Every nearest point \(C\) to \(Z\) satisfies
\(Z\cdot C=|C|^2=2\Phi(Z)\).
The subdifferential \(\partial\Phi(Z)\) is the convex hull of these maximizers: the maximizing set is compact, and the defining supremum in (1) has affine dependence on \(Z\). Therefore every \(q\in\partial\Phi(Z)\) satisfies

\[
q\cdot Z=2\Phi(Z),\qquad |q|^2\le2\Phi(Z).
\tag{5}
\]

Equations (3) and (5) give

\[
|B_\lambda|^2\le X\cdot B_\lambda.
\tag{6}
\]

There is also a lower bound on this inner product. Choose any nearest commuting point \(C\) to \(X\). Since \(C/(1+\lambda)\) belongs to the cone, for every \(Z\)

\[
\Phi(Z)\ge
\frac{Z\cdot C}{1+\lambda}
-\frac{|C|^2}{2(1+\lambda)^2}.
\]

Taking the infimum after adding the quadratic in (2) gives

\[
\Phi_\lambda(X)\ge\frac{\Phi(X)}{1+\lambda}.
\tag{7}
\]

Euler's identity for the differentiable, degree-two envelope gives
\(X\cdot q_\lambda=2\Phi_\lambda(X)\).
Thus

\[
\boxed{
|C|^2\le X\cdot B_\lambda,\qquad
|B_\lambda|^2\le X\cdot B_\lambda,\qquad
|X-B_\lambda|^2\le d_{\mathcal M}(X)^2.}
\tag{8}
\]

The last inequality follows by expanding the square and using the first two. It holds at every \(X\), including points with nonunique nearest projection. In particular,

\[
|B_\lambda(X)|\le|X|,\qquad
B_\lambda(X)=X\quad(X\in\mathcal M).
\tag{9}
\]

The first inequality in (8) concerns \(X\cdot B_\lambda\), not \(|B_\lambda|^2\). The regularized decomposition is not generally orthogonal:
\(B_\lambda\cdot(X-B_\lambda)\ge0\).
Nor does (8) assert that \(B_\lambda\) is a nearest point or commutes. Convex mixtures in (5) can contain noncommuting tuples.

For comparison, evaluating (2) at \(Z=X/(1+\lambda)\), using \(\Phi\le|\cdot|^2/2\), also gives the useful scalar sandwich

\[
\Phi(X)\le\Psi_\lambda(X)\le\frac12|X|^2.
\tag{10}
\]

## Smooth field at a rank-dependent coordinate scale

Let \(G\) be a standard real Gaussian vector in \(\mathcal V\). For a fixed \(\delta>0\), set

\[
\sigma_N=\frac{\delta}{\sqrt N},\qquad
\overline\Psi_{\lambda,\delta}(X)
=\mathbb E_G\Psi_\lambda(X+\sigma_NG),\qquad
\overline B_{\lambda,\delta}=\nabla\overline\Psi_{\lambda,\delta}.
\tag{11}
\]

This is a smooth convex invariant scalar and a smooth equivariant odd field. Its Hessian satisfies

\[
0\le D\overline B_{\lambda,\delta}\le L_\lambda I.
\tag{12}
\]

All higher derivatives have finite, fixed-rank bounds obtained by Gaussian differentiation of the bounded Hessian. The Gaussian smoothing does not retain degree-one homogeneity or exact equality with \(X\) on \(\mathcal M\).

The Lipschitz estimate gives

\[
|\overline B_{\lambda,\delta}(X)-B_\lambda(X)|
\le L_\lambda\sigma_N\sqrt D.
\tag{13}
\]

The approximation error has a stronger estimate which does not contain \(L_\lambda\). Put \(r_\lambda(Y)=Y-B_\lambda(Y)\), and choose any nearest commuting \(C\) to the original \(X\). The Gaussian has mean zero, so

\[
\begin{aligned}
|X-\overline B_{\lambda,\delta}(X)|^2
&=|\mathbb E_G r_\lambda(X+\sigma_NG)|^2\\
&\le\mathbb E_G|r_\lambda(X+\sigma_NG)|^2\\
&\le\mathbb E_Gd_{\mathcal M}(X+\sigma_NG)^2\\
&\le\mathbb E_G|X+\sigma_NG-C|^2\\
&=d_{\mathcal M}(X)^2+D\sigma_N^2.
\end{aligned}
\tag{13a}
\]

The second inequality uses (8) at the shifted configuration. Write \(W_b=N|b|^2/2\) and use the actual physical Gibbs expectation. Thus

\[
\boxed{
\frac{\langle W_{X-\overline B_{\lambda,\delta}}\rangle}{N^2}
\le
\frac{\langle d_{\mathcal M}(X)^2\rangle}{2N}
+\frac{D\delta^2}{2N^2}.}
\tag{14}
\]

The additive error is at most \(9\delta^2/2\), uniformly in rank and \(\lambda\). No change of the actual Gibbs distribution or comparison with a shifted Gibbs marginal was used: (13a) is a pointwise estimate at the original \(X\).

## Actual ordinary current

Use \(s=m^2\), \(w=W_X/N^2\), and the full original supercharges. Define

\[
C_{b,\alpha}=\sqrt N\,b_I^a\Gamma^I_{\alpha\gamma}\psi_\gamma^a,
\qquad
k_N(b)=\frac1{16N^2}
\sum_\alpha\langle i[Q_\alpha,C_{b,\alpha}]\rangle.
\tag{15}
\]

For the smooth field in (11), this is the ordinary complete current. Linear growth and bounded first derivatives put its commutator in the established positive-mass Gibbs form domain. Smooth radial cutoffs justify the Ward identity and are removed using the fixed-rank polynomial position and weighted first-derivative moments. The bounded higher derivatives also permit the associated hypervirial identity. No derivative of the singular nearest projection is used.

The full Ward pairing from [commuting probe reduction](commuting-probe-reduction.md) gives

\[
\frac{|j_N-k_N(\overline B_{\lambda,\delta})|}{s}
\le\beta\sqrt{\langle w\rangle}
\left(\frac{\langle W_{X-\overline B_{\lambda,\delta}}\rangle}{N^2}\right)^{1/2}.
\tag{16}
\]

The existing unbounded commuting approximation bounds the nearest distance by

\[
\frac{d_{\mathcal M}(X)^2}{2N}
\le4096\,w^{1-2a}v^a,\qquad
a=\frac1{13122},\qquad v=V/N^2 .
\tag{17}
\]

For \(\ell(s)=\log(e/s)\), the actual thermal moments obey
\(\langle w\rangle\le C_I\ell(s)/s\) and
\(\langle v\rangle\le C_I s^{-1/2}\ell(s)^{1/2}\)
on each compact positive inverse-temperature interval \(I\). Applying Hölder as in the cited source reduction, (14)–(17) prove

\[
\boxed{
\frac{|j_N-k_N(\overline B_{\lambda,\delta})|}{s}
\le
C_I s^{-1+1/17496}\ell(s)^{1-1/17496}
+C_I\delta\,s^{-1/2}\ell(s)^{1/2}.}
\tag{18}
\]

Both terms are integrable at \(s=0\), uniformly in rank. The fixed choice \(\lambda=\delta=1\) already works. Neither parameter needs to be sent to zero, and the field is independent of \(s\) and \(\beta\). Applying (18) at two temperatures gives the same integrable replacement for their signed current difference.

Alternatively, the smoothing width may increase as \(\delta(s)=s^{-\gamma}\), \(0<\gamma<1/2\), while keeping \(\lambda\) fixed. Its added source error is then \(C_Is^{-1/2-\gamma}\ell(s)^{1/2}\), still integrable. This option makes the Jacobian-connection cost decrease in the [smooth quantum transport](smooth-moreau-quantum-transport.md). The Ward identity is applied at each fixed mass and does not differentiate this mass-dependent field.

This removes the need to handle the weak-current limit if only an integrably accurate source is required. It does not give an integrable bound on \(k_N(\overline B_{\lambda,\delta})/s\) itself. The existing fixed-rank infrared obstruction remains applicable.

## Force and commutator control

Gauge invariance of the scalar gives exact normality

\[
\sum_I[X_I,\overline B_I]=0.
\tag{19}
\]

For \(K_A X=i[A,X]\), differentiating that invariance twice gives

\[
\nabla^2\overline\Psi(K_A X,K_A X)
=\langle\overline B,[A,[A,X]]\rangle .
\]

Consequently the actual bosonic quartic force remains nonnegative:

\[
\boxed{
D_{\overline B}V
=N\sum_J\nabla^2\overline\Psi(K_{X_J}X,K_{X_J}X)\ge0.}
\tag{20}
\]

There is a useful general estimate that requires no smoothness. If \(b:\mathcal V\to\mathcal V\) is equivariant and \(L\)-Lipschitz, then applying its Lipschitz bound to \(X\) and \(e^{itA}Xe^{-itA}\), dividing by \(|t|\), and taking \(t\to0\) gives

\[
\sum_I\|[A,b_I(X)]\|_{\rm HS}^2
\le L^2\sum_I\|[A,X_I]\|_{\rm HS}^2.
\tag{21}
\]

Apply this first with \(A=b_J(X)\), sum over \(J\), exchange the two indices, and apply it again with \(A=X_I\). This proves

\[
\boxed{V(b(X))\le L^4V(X).}
\tag{22}
\]

In particular (22) applies to \(B_\lambda\), \(\overline B_{\lambda,\delta}\), and
\(S(X)=uX+\alpha\overline B_{\lambda,\delta}(X)\), with respective Lipschitz constants \(L_\lambda,L_\lambda,u+\alpha L_\lambda\) for \(u,\alpha\ge0\). There is no operator-norm cutoff or discarded color tail. This is a coarse upper bound; it does not reproduce the favorable quadratic-versus-cubic scaling of an exactly commuting decomposition.

Finally, the scalar part of the smooth ordinary current is bounded directly:

\[
0\le\frac{\langle\operatorname{div}\overline B_{\lambda,\delta}\rangle}{2N^2}
\le\frac{9L_\lambda}{2}.
\tag{23}
\]

Its angular and Yukawa terms remain. Bounded scalar contact, positive quartic force, and (18) do not prove their signed temperature cancellation. The original full-sequence rank limit, ordered mass removal, and exact low-temperature coefficient are still unproved.
