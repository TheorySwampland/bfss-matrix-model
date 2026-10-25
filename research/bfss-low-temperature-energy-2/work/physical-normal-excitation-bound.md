# Physical normal excitation bound

The convex-tube quartic estimate and the full offblock Yukawa estimate apply directly to the physical bosonic frequency matrix at a noncommuting frozen background. They require only a positive frequency lower bound. In particular, they do not require scalar frequencies within a block pair, a common spectral axis, or a choice of fast supercharge.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This bridge uses the already established [convex tube quartic tilt](convex-tube-quartic-tilt.md), [offblock Yukawa square](offblock-yukawa-square.md), and [physical normal quadratic heat](physical-normal-quadratic-heat.md). It records their application to the same intrinsic normal plane and retains the physical vacuum energy. This deduction has not undergone independent review.

## Fixed plane and positive excitation

Fix a rank-\(n\) block at ambient coupling \(N\ge n\), split into child ranks \(n_p\), and set

\[
\Delta=n^2-\sum_p n_p^2.
\]

Let \(\mathcal H_{\mathbb R}\subset\mathbb R^9\otimes\mathfrak m\) be the fixed real intrinsic offblock normal plane at a block-diagonal background. Its dimension is \(8\Delta\). Let \(\Omega\) be any real positive symmetric operator on this plane with

\[
\boxed{\Omega\succeq sI,\qquad s>0.}
\tag{1}
\]

The physical application is \(\Omega=\sqrt{A_{\mathcal H}}\). Although that matrix preserves the block-pair decomposition, pair preservation is not needed for the two estimates below.

Define

\[
\begin{aligned}
H_B&=-\frac1{2N}\Delta_{\mathcal H_{\mathbb R}}
+\frac N2\langle Y,\Omega^2Y\rangle,\\
E_B&=\frac12\operatorname{Tr}\Omega,\\
K_B&=H_B-E_B\succeq0.
\end{aligned}
\tag{2}
\]

Its normalized positive vacuum and vacuum probability measure are

\[
\phi_\Omega(Y)=c_\Omega
\exp\left(-\frac N2\langle Y,\Omega Y\rangle\right),
\qquad
 d\gamma_\Omega=|\phi_\Omega(Y)|^2dY.
\tag{3}
\]

The Gaussian precision is \(2N\Omega\), and its covariance is at most \((2Ns)^{-1}I\).

Use the original matrix-norm tube

\[
\mathcal T_K
=\{Y\in\mathcal H_{\mathbb R}:\max_I\|Y_I\|_{\rm op}<K\},
\qquad K>0,
\tag{4}
\]

and the full normal quartic

\[
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2.
\tag{5}
\]

Every form restriction below is the Dirichlet closure in the original fixed normal plane. Diagonalizing \(\Omega\) does not transform the tube into a product domain.

## Quartic form bound

For a normalized smooth full-fermion-valued vector supported in \(\mathcal T_K\), write \(\psi=\phi_\Omega f\). The scalar ground-state transform and anisotropic Gaussian logarithmic Sobolev inequality give

\[
\langle K_B\rangle_\psi
=\frac1{2N}\int|\nabla f|^2d\gamma_\Omega,
\qquad
\operatorname{Ent}_{\gamma_\Omega}(|f|^2)
\le\frac2s\langle K_B\rangle_\psi.
\tag{6}
\]

The vector modulus inequality gives the same entropy estimate for arbitrary fermion components. Dirichlet zero extension puts \(f\) in the full Gaussian Sobolev space, so no conditional Gaussian logarithmic Sobolev constant is required.

The convex-tube tilt theorem was proved for every centered Gaussian on a linear offblock plane with precision at least \(2Ns\). It therefore applies to (3), without any further covariance structure:

\[
\log\int_{\mathcal T_K}e^{\lambda V_4}d\gamma_\Omega
\le4096\lambda\frac{n\Delta}{Ns^2},
\qquad
\lambda K^2\le\frac s{96}.
\tag{7}
\]

Its proof uses the matrix operator-norm concentration and \(8\Delta\)-dimensional second moment; it does not replace that rank-defect dependence by a generic fourth moment of the ambient coordinates.

Combine (6)–(7) with the entropy variational inequality, and choose \(\lambda=s/(96K^2)\). The result, after homogeneous extension and form closure, is

\[
\boxed{
V_4\preceq
4096\frac{n\Delta}{Ns^2}
+192\frac{K^2}{s^2}K_B
\quad\text{on }\mathcal T_K.
}
\tag{8}
\]

The constants contain no largest-frequency factor and no ratio between eigenvalues of \(\Omega\).

## Full linear Yukawa term

Let \(B(e)\) denote the coefficient of the original BFSS Yukawa operator in a real normal direction \(e\). It acts on the full sixteen-real-flavor adjoint fermion module of the rank-\(n\) block, including its internal fermions. For any orthonormal basis \(e_\mu\) of \(\mathcal H_{\mathbb R}\), the offblock coefficient theorem gives

\[
\boxed{
\sum_\mu B(e_\mu)^2\preceq8064\,n\Delta\,I.
}
\tag{9}
\]

Choose the basis to diagonalize \(\Omega\), with frequencies \(\omega_\mu\ge s\). Write

\[
F(Y)=\sum_\mu y_\mu B(e_\mu),
\qquad
K_B=\sum_\mu\omega_\mu a_\mu^\dagger a_\mu.
\tag{10}
\]

No part of the linear normal Yukawa term has been removed. For every \(\eta>0\), completion of each annihilation square gives

\[
\begin{aligned}
\eta K_B\pm F(Y)
={}&\sum_\mu\eta\omega_\mu
\left(a_\mu^\dagger\pm
\frac{B(e_\mu)}{\eta\sqrt{2N}\,\omega_\mu^{3/2}}\right)
\left(a_\mu\pm
\frac{B(e_\mu)}{\eta\sqrt{2N}\,\omega_\mu^{3/2}}\right)\\
&-\sum_\mu\frac{B(e_\mu)^2}{2N\eta\omega_\mu^2}.
\end{aligned}
\tag{11}
\]

The fermion coefficients commute with the bosonic modes. Different fermion coefficients need not commute: (11) completes separate positive squares and introduces no cross-mode products. Thus (9) implies

\[
\boxed{
\pm F(Y)\succeq-\eta K_B
-\frac{4032\,n\Delta}{N\eta s^2}I.
}
\tag{12}
\]

This holds on the full normal oscillator domain and hence on its Dirichlet restriction. It includes every normal charge sector. The physical normal projection is already accounted for in the coefficient sum (9).

## Vacuum bookkeeping

For the physical choice \(\Omega=\sqrt{A_{\mathcal H}}\), let \(F_{\rm fast}(b)\) be the frozen fast Yukawa mass, and define its nonnegative excitation operator

\[
K_F=F_{\rm fast}(b)+\frac14\operatorname{Tr}|h_b|\succeq0.
\]

The physical quadratic Hamiltonian satisfies the exact decomposition

\[
\boxed{
H_f(b)=K_B+K_F+E_{\rm vac}(b),
\qquad
K_B\preceq H_f(b)-E_{\rm vac}(b).
}
\tag{13}
\]

All retained internal fermion factors may be tensored throughout. The scalar \(E_{\rm vac}(b)\) is the actual physical mismatch from the normal Hodge theorem. Formula (13) is only a decomposition of the unchanged operator; it is not an allowed subtraction from the observable in the original thermal problem.

Equations (8) and (12) charge the positive bosonic excitation operator, so they can be combined with the physical vacuum debt through (13). Replacing \(K_B\) directly by \(H_f\) would be incorrect whenever that vacuum energy is negative. The complete cubic normal term and the resulting nonlinear comparison are treated separately in [intrinsic normal nonlinear completion](intrinsic-normal-nonlinear-completion.md).

The estimates here are confined to the frozen intrinsic normal plane. Its position-dependent metric, Gauss-induced momentum, density, and slow-coordinate derivatives still require the physical chart transfer.
