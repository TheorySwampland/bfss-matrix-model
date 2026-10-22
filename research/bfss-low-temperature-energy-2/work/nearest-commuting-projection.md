# Nearest commuting projection and Gibbs contact

The nearest commuting tuple is the almost-everywhere gradient of a convex gauge-invariant scalar. It inherits the existing integrable approximation error for the complete Gibbs current. Its additional geometry supplies exact normal conditions, a nonnegative derivative of the quartic potential, and a quantitative current identity.

Its Jacobian does not have only \(9(N-1)\) slow directions. The regular commuting manifold also contains \(N^2-N\) gauge-orbit directions and is a minimal Euclidean submanifold. Consequently the projection divergence is at least \(N^2+8N-9\), including distributionally. Every positive smooth convolution therefore has an order-\(N^2\) scalar contact in the actual Gibbs current. Obtaining a rank-linear complete current still requires cancellation with its angular and Yukawa terms.

## Convex projection scalar

Let \(\mathcal V\) be the real Euclidean space of \(d\) traceless Hermitian \(N\times N\) matrices, with \(d=9\) for BFSS and inner product \(\langle X,Y\rangle=\sum_I\operatorname{Tr}X_IY_I\). Its dimension is \(D=d(N^2-1)\). Let

\[
\mathcal M=\{C\in\mathcal V:[C_I,C_J]=0\ \text{for every }I,J\}.
\]

The closed set \(\mathcal M\) is a cone and is invariant under simultaneous conjugation. Define

\[
\Phi(X)=\sup_{C\in\mathcal M}
\left(\langle X,C\rangle-\frac12|C|^2\right)
=\frac12\left[|X|^2-\operatorname{dist}(X,\mathcal M)^2\right].
\tag{1}
\]

This is finite, convex, gauge invariant, invariant under orthogonal rotations of the spatial tuple, and homogeneous of degree two. Its maximizers are precisely the nearest commuting tuples. They exist because the objective tends to \(-\infty\) as \(|C|\to\infty\).

At every differentiability point of \(\Phi\), the maximizer is unique and

\[
\boxed{C(X)=\nabla\Phi(X).}
\tag{2}
\]

Indeed every maximizer is a subgradient of the supremum in (1), so differentiability forces all maximizers to coincide. Convexity gives differentiability almost everywhere. Uniqueness makes the field equivariant under both gauge conjugation and \(SO(9)\). Choosing zero on the invariant exceptional set defines a Borel equivariant field without changing any actual positive-mass Gibbs expectation.

The cone variation \(C\mapsto tC\) gives

\[
\langle X,C\rangle=|C|^2,
\qquad \Phi(X)=\frac12|C|^2,
\qquad |C|\le|X|.
\tag{3}
\]

In a joint diagonalizing frame, minimization over all diagonal tuples gives

\[
C_I=\operatorname{diag}(X_I),
\qquad E_I:=X_I-C_I\ \text{has zero diagonal}.
\tag{4}
\]

Stationarity under simultaneous conjugation gives the exact normal condition

\[
\boxed{\sum_I[C_I,X_I]=\sum_I[C_I,E_I]=0.}
\tag{5}
\]

The nearest tuple has no larger approximation error than the constructed commuting tuple in [commuting probe reduction](commuting-probe-reduction.md). Hence its error obeys the same bound there almost everywhere, and the same actual Ward argument proves the rank-uniform mass-integrable replacement of the original current by the weak current of (2). Only the choice of commuting probe has changed.

## Regular commuting manifold

Let \(\mathcal M_{\mathrm{reg}}\) consist of commuting tuples with distinct joint eigenvalue vectors \(c_a\in\mathbb R^d\). Its tangent space at a diagonal tuple is the orthogonal sum of

\[
\{\text{traceless diagonal variations in all }d\text{ matrices}\}
\quad\text{and}\quad
\{i[A,C]:A=A^*,\ A\text{ off diagonal}\}.
\tag{6}
\]

Its dimension is therefore

\[
\boxed{m=d(N-1)+N^2-N.}
\tag{7}
\]

For each unordered root \(ab\), the two real gauge directions have tuple norm \(|c_a-c_b|\) times the generator norm. Together with an orthonormal diagonal basis, their normalized vectors form an orthonormal tangent basis.

This manifold is minimal in the Euclidean tuple space. A diagonal basis vector is realized by a straight commuting curve and has zero normal acceleration. For a single real root generator \(A\), the gauge curve \(e^{itA}Ce^{-itA}\) has acceleration \(-[A,[A,C]]\), which is diagonal and therefore tangent. Thus the normal second fundamental form vanishes on each diagonal entry of this orthonormal tangent basis. Its trace, the mean curvature vector, is zero:

\[
\boxed{\operatorname{Tr}\mathrm{II}=0.}
\tag{8}
\]

This trace statement does not assert that the second fundamental form itself vanishes. Mixed root and diagonal directions retain curvature.

## Projection derivative

Suppose \(X=C+E\) has a unique regular nearest point, and the normal bundle map is nonsingular there. Let \(S_E\) be the shape operator,

\[
\langle S_Eu,v\rangle=\langle E,\mathrm{II}(u,v)\rangle,
\qquad u,v\in T_C\mathcal M_{\mathrm{reg}}.
\]

The second variation of squared distance at its minimum gives \(I-S_E\ge0\); nonsingularity makes it positive definite. Differentiating the normal projection equations then gives

\[
\boxed{D C_X=(I-S_E)^{-1}P_{T_C\mathcal M}.}
\tag{9}
\]

If \(\kappa_1,\ldots,\kappa_m\) are the eigenvalues of \(S_E\), (8) gives \(\sum_j\kappa_j=0\). Consequently

\[
\boxed{
\begin{aligned}
\operatorname{rank}D C_X&=m,\\
\operatorname{div}C(X)
&=\sum_{j=1}^m\frac1{1-\kappa_j}
=m+\sum_{j=1}^m\frac{\kappa_j^2}{1-\kappa_j}
\ge m.
\end{aligned}}
\tag{10}
\]

At a regular commuting tuple itself, \(E=0\), the derivative is the orthogonal tangent projection and equality holds. Away from it the divergence can grow without bound near a focal set. For example, at \(N=2\) the tuple is a real \(d\times3\) coefficient matrix and commuting tuples have rank at most one. On \(X_1=a\sigma_1/\sqrt2\), \(X_2=b\sigma_2/\sqrt2\), with \(a>b>0\), its nearest projection has

\[
\operatorname{div}C=d+2+\frac{2b^2}{a^2-b^2}.
\tag{11}
\]

The curvature excess, rather than a smaller image dimension, governs this singular behavior.

## Almost everywhere and distributional statement

The exceptional nearest points with joint degeneracy do not invalidate (10) almost everywhere. To see this, let a degenerate nearest tuple have distinct joint centers with multiplicities \(n_1,\ldots,n_k\). Varying one matrix arbitrarily inside a degenerate block preserves commutativity with the other components of that tuple. Nearest-point stationarity therefore forces every diagonal block of \(E_I=X_I-C_I\) to vanish. The remaining normal condition imposes \(r_{pq}\cdot E_{pq}=0\) on every rectangular block pair.

The stratum of such commuting tuples has dimension

\[
d(k-1)+N^2-\sum_pn_p^2.
\]

The permitted error fiber has dimension \((d-1)(N^2-\sum_pn_p^2)\). Their combined parameter space consequently has dimension

\[
d\left[N^2-\sum_pn_p^2+k-1\right]
=D-d\left(\sum_pn_p^2-k\right)<D
\tag{12}
\]

whenever a multiplicity exceeds one. Its smooth image \(X=C+E\) has Lebesgue measure zero. There are finitely many multiplicity types. On the regular normal bundle, the critical values of \((C,E)\mapsto C+E\) also form a null set; this is the ordinary critical-value theorem for a smooth map between manifolds of equal dimension. Finally, the convex scalar is differentiable almost everywhere, giving uniqueness. Thus the smooth nonfocal situation used in (9)–(10) occurs almost everywhere in \(\mathcal V\).

The distributional Hessian of a finite convex function is a positive matrix-valued measure. Its absolutely continuous part is the almost-everywhere Hessian, and its singular part is nonnegative. Equation (10) therefore proves the global distributional inequality

\[
\boxed{\Delta\Phi\ge m.}
\tag{13}
\]

Let \(\eta_\delta\) be a nonnegative smooth radial convolution kernel of unit mass and support radius \(\delta\), and put

\[
\Phi_\delta=\eta_\delta*\Phi,
\qquad C_\delta=\nabla\Phi_\delta.
\]

Then \(\Phi_\delta\) is smooth, convex and gauge invariant, and

\[
\boxed{\Delta\Phi_\delta\ge m,\qquad |C_\delta(X)|\le|X|+\delta.}
\tag{14}
\]

As in the commuting-probe note, the smoothed fields need not commute. Their complete currents converge to the weak current of the nearest commuting field at fixed rank and positive mass.

## Actual Gibbs contact

Use the original physical Gibbs density at \(\beta,s>0\). Let \(p(X)\) be its position marginal and \(T=-\Delta/(2N)\) its kinetic operator. A spectral decomposition into physical wavefunctions and pointwise Cauchy–Schwarz give the Fisher estimate

\[
\int|\nabla\sqrt p|^2\,dX
\le\sum_n\rho_n\int|\nabla\Psi_n|^2\,dX
=2N\langle T\rangle.
\tag{15}
\]

For each fixed \(\delta>0\), integration by parts and (14) yield

\[
\begin{aligned}
m\le\langle\Delta\Phi_\delta\rangle
&=-2\int C_\delta\cdot\sqrt p\,\nabla\sqrt p\,dX\\
&\le2\sqrt{\langle|C_\delta|^2\rangle}
\sqrt{2N\langle T\rangle}\\
&\le2\left(\sqrt{\langle|X|^2\rangle}+\delta\right)
\sqrt{2N\langle T\rangle}.
\end{aligned}
\tag{16}
\]

The positive-mass moments and a radial cutoff justify the boundary removal. In particular this is a finite estimate for the actual Gibbs contact, without a derivative bound on the nonsmooth projection. With \(w=|X|^2/(2N)\) and \(\tau=\langle T\rangle/N^2\), the upper bound in (16), divided by \(N^2\), is

\[
4\sqrt{\langle w\rangle\tau}
+2\sqrt2\,\delta N^{-1/2}\sqrt\tau.
\tag{17}
\]

Define the smooth source

\[
C_{\delta,\alpha}^{\mathrm{src}}
=\sqrt N\,(C_\delta)_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a.
\]

Symmetry of \(D C_\delta\) reduces the derivative part of the ordinary supercharge current to exactly \(\Delta\Phi_\delta/2\). Its complete spinor average is

\[
\begin{aligned}
\overline J_\delta
&=\frac1{16}\sum_\alpha i[Q_\alpha,C_{\delta,\alpha}^{\mathrm{src}}]\\
&=\frac12\Delta\Phi_\delta+\mathcal A_\delta+\mathcal P_\delta,\\
\mathcal A_\delta
&=\frac i{16}\sum_{I,J,a,b,\beta,\gamma}
(C_\delta)_J^b p_I^a
(\Gamma^I\Gamma^J)_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^b],
\end{aligned}
\tag{18}
\]

where \(\mathcal P_\delta\) is the full ordinary commutator of the quadratic-in-position part of the original supercharge with this source. Neither remainder has been discarded. The same Jacobian symmetry makes the displayed angular operator Hermitian despite the ordering of its coordinate and momentum factors.

Thus the actual Gibbs current satisfies

\[
\mathcal K_{N,\beta,s}(C_\delta)
=\frac{\langle\Delta\Phi_\delta\rangle}{2N^2}
+\frac{\langle\mathcal A_\delta+\mathcal P_\delta\rangle}{N^2},
\qquad
\boxed{
\frac{\langle\Delta\Phi_\delta\rangle}{2N^2}
\ge\frac{N^2+8N-9}{2N^2}.}
\tag{19}
\]

This lower bound holds for every positive mass, inverse temperature and smoothing scale. It is not a lower bound on the complete current. It quantifies the cancellation required before the diagonal dimension \(9(N-1)\) could determine that current.

## Potential positivity and surviving identity

For any smooth convex gauge-invariant scalar, let \(K_A X=i[A,X]\). Twice differentiating gauge invariance gives

\[
\nabla^2\Phi_\delta(K_A X,K_A X)
=\langle C_\delta,[A,[A,X]]\rangle\ge0.
\]

The physical quartic gradient is \(\nabla_{X_I}V=N\sum_J[X_J,[X_J,X_I]]\). Hence

\[
\boxed{
D_{C_\delta}V
=N\sum_J\nabla^2\Phi_\delta
(K_{X_J}X,K_{X_J}X)\ge0.
}
\tag{20}
\]

For the unsmoothed nearest field at a regular point, this can also be written \(D_CV=2V_2(C;E)+V_3(C;E)\ge0\), using (4)–(5). It is a derivative of the bosonic potential, not the ordinary fermionic current \(\mathcal P_\delta\).

The gradient and gauge normal conditions give the exact anticommutator identity

\[
\{Q_\alpha,C_{\delta,\alpha}^{\mathrm{src}}\}
=\frac12(C_\delta\cdot p+p\cdot C_\delta),
\tag{21}
\]

as established in [gradient supercharge probe](gradient-supercharge-probe.md#odd-probe-identity). They remove the curl in that anticommutator. The actual ordinary current is instead (18)–(19), with its angular and Yukawa terms still present. Gauss' law can reduce its gauge projection, but the projection geometry proved here does not evaluate that Gibbs correlation or replace it by its fermionic trace.

## Actual hypervirial identity

Write the original Hamiltonian as \(H_s=T+V+sW+\mathcal F(X)\), where \(\mathcal F\) is the Yukawa multiplication operator, linear in its matrix argument. Put \(J_\delta=\nabla^2\Phi_\delta\). The stationary Gibbs expectation of the commutator with the physical generator in (21) is

\[
\boxed{
0=\frac1N\langle p^{\mathsf T}J_\delta p\rangle
-\frac1{4N}\langle\Delta^2\Phi_\delta\rangle
-\langle D_{C_\delta}V\rangle
-\langle\mathcal F(C_\delta)\rangle
-sN\langle X\cdot C_\delta\rangle.
}
\tag{22}
\]

The first two terms follow by commuting the kinetic operator with the symmetrized first-order generator. The remaining terms are their directional derivatives along \(C_\delta\). At fixed \(N,s,\delta>0\), the convolved field and all its required derivatives have polynomial growth. The established positive-mass position and weighted first-derivative estimates justify (22) by smooth radial cutoff and removal in the Gibbs trace. All operators preserve the physical singlet space.

Convexity makes the momentum-weighted Hessian nonnegative, and (20) makes the bosonic force nonnegative. The bi-Laplacian correction and Yukawa expectation remain with their signs. In particular neither positive term by itself supplies the proposed current bound.

At fixed \(N,\beta,s>0\), \(C_\delta\to C\) almost everywhere, with \(|C_\delta|\le|X|+\delta\). Polynomial Gibbs moments give convergence of the three force terms on the right of the rearranged identity. Using (3), the exact consequence is

\[
\boxed{
\lim_{\delta\downarrow0}
\left[
\frac1N\langle p^{\mathsf T}J_\delta p\rangle
-\frac1{4N}\langle\Delta^2\Phi_\delta\rangle
\right]
=\left\langle D_CV+\mathcal F(C)+sN|C|^2\right\rangle.
}
\tag{23}
\]

Here \(D_CV=C\cdot\nabla V\ge0\) almost everywhere. The combined kinetic stress has a finite limit. Equation (23) does not assert convergence of its two separate terms and does not discard a singular Hessian contribution.

The nearest construction therefore gives a canonical convex probe and additional exact positive geometry in the actual Gibbs state. It does not yet prove mass integrability of its surviving weak current. Any successful reduction to a rank-linear slow contribution must control the cancellation displayed in (19), including the singular projection limit, in the original physical Gibbs state.
