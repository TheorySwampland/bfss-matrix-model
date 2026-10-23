# Nearest contact and angular thermal susceptibility

The nearest commuting projection has a finite, positive distributional contact in the actual Gibbs state. Its smooth ordinary-current decomposition can be passed to the nonsmooth projection term by term, including the contact, angular form, and cubic multiplication term. This statement concerns the ordinary current; it does not assert separate convergence of the momentum-weighted Hessian and bi-Laplacian terms in the hypervirial identity.

The degree-two homogeneity of the projection scalar makes its excess contact a measure on configuration-space directions. Thus homogeneity removes dependence on a pure radial rescaling of the position density. It does not remove temperature-dependent reweighting of those directions. The signed current consequently has an exact angular susceptibility decomposition, but no mass-integrable bound for that susceptibility is established.

## Positive contact measure

Use the actual positive-mass physical Gibbs density
\[
\rho_\beta=Z(\beta,s)^{-1}e^{-\beta H_s},\qquad
H_s=Q_\alpha^2+sW,\qquad s>0,
\]
and the notation of [nearest commuting projection](nearest-commuting-projection.md):
\[
D=9(N^2-1),\qquad m=N^2+8N-9,\qquad
C=\nabla\Phi,\qquad \Phi=\frac12|C|^2.
\]
The scalar \(\Phi\) is convex, gauge invariant, and homogeneous of degree two. Its Laplacian is a positive Radon measure, with
\[
\mu:=\Delta\Phi\ge m\,dX,\qquad
\kappa:=\mu-m\,dX\ge0.
\tag{1}
\]
All measure statements include any singular Hessian contribution at the projection cut locus.

Let \(p_\beta(X)=\sum_n p_{\beta,n}|\Psi_n(X)|^2\) be the actual position density, summing the finite fermion components in the squared norm. At fixed \(N,\beta,s>0\), elliptic heat smoothing makes this density smooth locally. The established second position moment and kinetic moment give
\[
\int |X|\,|\nabla p_\beta|\,dX
\le 2\sqrt{\langle |X|^2\rangle_\beta}
\sqrt{2N\langle T\rangle_\beta}<\infty.
\tag{2}
\]
Indeed, differentiate the spectral density and apply Cauchy–Schwarz to the position and derivative factors. The same estimate holds with \(|X|\) replaced by \(1+|X|\).

For \(C_\delta=\nabla(\eta_\delta*\Phi)\), integration by parts yields
\[
\langle\operatorname{div}C_\delta\rangle_\beta
=-\int C_\delta\cdot\nabla p_\beta\,dX.
\]
The bounds \(|C_\delta|\le |X|+\delta\) and almost-everywhere convergence allow dominated convergence on the right. For the measure pairing, apply the distributional identity first to \(\chi_Rp_\beta\), where \(\chi_R\) is an increasing family of nonnegative radial cutoffs. The cutoff derivative term is bounded by a constant times the probability of its escaping shell. Monotone convergence on the measure side and (2) on the derivative side then give
\[
\boxed{
\begin{aligned}
\lim_{\delta\downarrow0}
\langle\operatorname{div}C_\delta\rangle_\beta
&=\int p_\beta\,d\mu
=-\int C\cdot\nabla p_\beta\,dX,\\
m\le\int p_\beta\,d\mu
&\le2\sqrt{\langle |X|^2\rangle_\beta}
\sqrt{2N\langle T\rangle_\beta}.
\end{aligned}}
\tag{3}
\]
In particular, \(\int p_\beta\,d\kappa\) is finite. This identifies a unique contact, independent of the chosen positive smooth convolution.

## Nonsmooth ordinary current

Write \(L_\alpha\) for the quadratic-in-position part of the original supercharge and
\[
D_\alpha=\sqrt N\,C_I^a\Gamma^I_{\alpha\gamma}\psi_\gamma^a.
\]
Define the angular expectation by the first-order quadratic form
\[
\langle\mathcal A_C\rangle_\beta
=\frac i{16}
\sum_{I,J,a,b,\gamma,\eta}
\operatorname{Tr}\!\left(
\rho_\beta\,
C_J^b p_I^a
(\Gamma^I\Gamma^J)_{\gamma\eta}
[\psi_\gamma^a,\psi_\eta^b]\right),
\tag{4}
\]
where each term is the spectral sum of its coordinate–first-derivative pairing. No derivative of \(C\) is required in this definition. Define also the multiplication-form expectation
\[
\langle\mathcal P_C\rangle_\beta
=\frac1{16}\sum_\alpha
\left\langle i[L_\alpha,D_\alpha]\right\rangle_\beta.
\tag{5}
\]
At fixed rank these are absolutely convergent sums of pairings: (4) is bounded by a constant depending on rank times
\(\sqrt{\langle|X|^2\rangle_\beta\langle T\rangle_\beta}\), while the multiplication norm in (5) is at most \(C_N|X|^3\). The required positive-mass moments are finite.

For (4), \(C_\delta\Psi_n\to C\Psi_n\) in the Gibbs-weighted squared norm, and the derivative factor is square integrable. For (5), use polynomial domination. Hence both smoothed expectations converge separately. The angular limit is real because the smooth angular forms are Hermitian; the distributional symmetry of \(DC\) is the corresponding formal reason.

Passing the smooth identity in the projection note to the limit, using (3) and weak-current continuity, proves the exact actual-state decomposition
\[
\boxed{
K_N(\beta,s)
=\frac{m}{2N^2}
+\frac1{N^2}
\left[
\frac12\int p_\beta\,d\kappa
+\langle\mathcal A_C+\mathcal P_C\rangle_\beta
\right].}
\tag{6}
\]
The full constant \(m/2\), including its order-\(N^2\) gauge-orbit part, cancels in the two-temperature difference. The nonnegative curvature contact and the angular/cubic expectations remain.

This does not define an unrestricted ordinary operator commutator \([Q_\alpha,D_\alpha]\). Equation (6) is a Gibbs quadratic-form decomposition of the already-defined weak current.

## Homogeneity and angular marginal

Since \(\Phi(tX)=t^2\Phi(X)\), its Laplacian measure satisfies
\[
\mu(tB)=t^D\mu(B),
\qquad
\kappa(tB)=t^D\kappa(B)
\quad(t>0)
\tag{7}
\]
for Borel sets \(B\). There is consequently a finite positive measure \(\kappa_{\mathbb S}\) on the unit sphere such that
\[
d\kappa(r\theta)=r^{D-1}\,dr\,d\kappa_{\mathbb S}(\theta).
\tag{8}
\]
For example, normalize it by
\(\kappa_{\mathbb S}(A)=D\,\kappa(\{r\theta:0<r<1,\ \theta\in A\})\).
There is no atom at the origin, by (7).

Define the angular position marginal
\[
g_\beta(\theta)=
\int_0^\infty p_\beta(r\theta)r^{D-1}\,dr.
\tag{9}
\]
Tonelli's theorem and (3) give
\[
\boxed{\int p_\beta\,d\kappa
=\int_{\mathbb S^{D-1}}g_\beta(\theta)\,
d\kappa_{\mathbb S}(\theta).}
\tag{10}
\]
A pure radial change \(p(X)\mapsto a^{-D}p(X/a)\) leaves \(g\), hence (10), unchanged. Actual temperature evolution need not be such a radial change.

The curvature measure is not a constant multiple of spherical measure. For the actual \(SU(2)\) nearest projection, write the tuple as a real \(9\times3\) coefficient matrix with singular values \(\sigma_1>\sigma_2\ge\sigma_3\ge0\). On the regular set,
\[
\operatorname{div}C-m
=
\frac{2\sigma_2^2}{\sigma_1^2-\sigma_2^2}
+\frac{2\sigma_3^2}{\sigma_1^2-\sigma_3^2},
\qquad m=11.
\tag{11}
\]
This follows by differentiating the best rank-one projection: the seven direct top-mode directions contribute \(7\), and each top/lower singular pair contributes
\(2\sigma_1^2/(\sigma_1^2-\sigma_j^2)\).
The excess is degree zero but varies with singular-value ratios. Gauge and spatial rotations preserve those ratios, so the exact symmetries do not make \(g_\beta\) uniform or make (10) temperature independent.

## Temperature susceptibility

Introduce the energy-weighted position density
\[
p_\beta^E(X)
=Z^{-1}\sum_n E_n e^{-\beta E_n}|\Psi_n(X)|^2,
\qquad U_\beta=\langle H_s\rangle_\beta.
\tag{12}
\]
Its \(\kappa\)-pairing is finite. To see this without differentiating the projection, use \(H_s\ge0\), the elementary bound
\(E e^{-\beta E}\le C_\beta e^{-\beta E/2}\), and (3) at \(\beta/2\). The same domination justifies temperature differentiation and gives
\[
\boxed{
\partial_\beta\int p_\beta\,d\kappa
=-\int(p_\beta^E-U_\beta p_\beta)\,d\kappa.}
\tag{13}
\]
Equivalently, the right side uses the angular marginal
\[
g_\beta^E(\theta)=\int_0^\infty
p_\beta^E(r\theta)r^{D-1}\,dr.
\]

The angular and cubic expectations in (6) admit the same energy-weighted differentiation, by Cauchy–Schwarz for (4) and the polynomial moment for (5), with thermal domination at a smaller positive inverse temperature. Let \(\operatorname{Cov}^{\rm diag}_\beta(H_s,\mathcal A_C+\mathcal P_C)\) denote the covariance of energy with these diagonal quadratic-form matrix elements. Then
\[
\boxed{
\begin{aligned}
\partial_\beta K_N(\beta,s)
=-\frac1{N^2}\Bigg[
&\frac12\int_{\mathbb S^{D-1}}
(g_\beta^E-U_\beta g_\beta)\,d\kappa_{\mathbb S}\\
&+\operatorname{Cov}^{\rm diag}_\beta
(H_s,\mathcal A_C+\mathcal P_C)
\Bigg].
\end{aligned}}
\tag{14}
\]
The scalar contact is absent exactly. The three remaining terms in (6), and their derivatives in (14), are finite at each fixed positive mass. This is stronger than a statement only about the combined smoothed current, but supplies no bound uniform as \(s\downarrow0\).

The [spectral susceptibility formulation](signed-commuting-susceptibility.md) expresses the same derivative without separating contact, angular, and cubic forms. A mass-integrable estimate for the complete signed combination in (14), after the prescribed rank limit, would close this part of the response problem. Neither degree-two homogeneity nor nonnegativity of \(\kappa\) bounds its centered energy correlation: the measure is fixed, while the actual angular Gibbs marginal changes with temperature.
