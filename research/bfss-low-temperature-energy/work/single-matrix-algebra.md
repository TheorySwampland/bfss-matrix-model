# Single-matrix fermion correlation

This note gives an exact norm, Yukawa expectation, and derivative metric for the singlet trial vector obtained by correlating the fermions with \(X_1\) alone. Its kinetic energy is at most the original Gaussian kinetic energy, uniformly in the correlation parameter and matrix rank. This is an algebraic result about a restricted trial family; no planar or low-temperature limit is inferred.

The normalization is that of the [complete problem](../input/problem.md) and the correlated construction in [Gibbs trial](gibbs-trial.md#correlated-fermion-gaussian). Write \(d=N^2-1\), \(J=\Gamma^1\Gamma^2\), \(X=X_1\), and \(F(X)=V_{F,1}(X)\). The other eight bosonic matrices retain their independent oscillator Gaussians of frequency \(\omega>0\). Set

\[
v_\tau(X)=e^{-\tau F(X)/2}|0_J\rangle,
\qquad
W_\tau(X)=\|v_\tau(X)\|^2,
\qquad
u_\tau(X)=W_\tau(X)^{-1/2}v_\tau(X).
\tag{1}
\]

The normalized full trial vector is proportional to \(\phi_\omega v_\tau\). It is a gauge singlet because the initial vacuum is invariant and \(F(X)\) is gauge covariant in its fermion action. Gaussian decay controls every form-domain term at fixed \(N,\omega,\tau\).

## Color convention

On the real Hilbert space of traceless Hermitian matrices, let

\[
C_X(Y)=i[X,Y],\qquad D_X=iC_X.
\tag{2}
\]

The matrix \(C_X\) is real antisymmetric in the orthonormal Hermitian basis, and \(D_X\) is Hermitian on its complexification. Direct expansion of the problem's Yukawa term gives

\[
F(X)=\frac i2\psi^{\mathsf T}
(\Gamma^1\otimes C_X)\psi.
\tag{3}
\]

If the eigenvalues of \(X\) are \(\lambda_i\), the eigenvalues of \(D_X\) are \(0\), with multiplicity \(N-1\), and the paired values \(\pm(\lambda_i-\lambda_j)\), \(i<j\). For every traceless Hermitian \(Y\),

\[
\operatorname{Tr}_{\rm ad}D_Y^2
=\|C_Y\|_{\rm HS}^2
=2N\operatorname{Tr}Y^2.
\tag{4}
\]

Here \(\operatorname{Tr}_{\rm ad}\) acts on the \(d\)-dimensional color space, while \(\operatorname{Tr}\) without a subscript acts on fundamental matrices.

## Exact norm

Use a real orthogonal spin basis in which

\[
\Gamma^1=\begin{pmatrix}1_8&0\\0&-1_8\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1_8\\1_8&0\end{pmatrix}.
\]

Pair the Majorana operators as \(c_a=(u_a+iv_a)/\sqrt2\), where \(u,v\) label these two spin blocks. For each of the eight identical spin copies, (3) becomes

\[
F(X)=\frac i2(c^{\mathsf T}C_Xc+c^{\dagger\mathsf T}C_Xc^\dagger).
\]

A color root block \(C_X=\left(\begin{smallmatrix}0&\Delta\\-\Delta&0\end{smallmatrix}\right)\) contributes

\[
F_\Delta=i\Delta(c_1c_2+c_1^\dagger c_2^\dagger),
\qquad
e^{-\tau F_\Delta/2}|0\rangle
=\cosh(\tau\Delta/2)|0\rangle
-i\sinh(\tau\Delta/2)|12\rangle.
\tag{5}
\]

Its squared norm is \(\cosh(\tau\Delta)\). There are eight spin copies for each positive root, so

\[
\boxed{
W_\tau(X)=\prod_{i<j}\cosh\!\bigl(\tau(\lambda_i-\lambda_j)\bigr)^8
=\det_{\rm ad}\cosh(\tau D_X)^4.}
\tag{6}
\]

In particular, the argument in (6) is \(\tau(\lambda_i-\lambda_j)\); the half-argument in the vector (5) disappears when its squared norm is taken. Define

\[
L_\tau(X)=\log W_\tau(X)
=4\operatorname{Tr}_{\rm ad}\log\cosh(\tau D_X).
\tag{7}
\]

The normalization checks are

\[
\left.\partial_\tau^2L_\tau(X)\right|_{\tau=0}
=8\sum_{i<j}(\lambda_i-\lambda_j)^2
=8N\operatorname{Tr}X^2,
\qquad
\langle F^2\rangle_{\phi_\omega\otimes0_J}=\frac{4d}{\omega}.
\tag{8}
\]

## Exact matrix integral

Let \(\mathbb E_0\) be the normalized traceless Gaussian matrix measure with density proportional to \(e^{-N\omega\operatorname{Tr}X^2}\). The squared norm of the full unnormalized trial vector is

\[
\mathcal Z_\tau=\mathbb E_0W_\tau(X),
\qquad
d\mu_\tau(X)=\mathcal Z_\tau^{-1}W_\tau(X)d\mu_0(X).
\tag{9}
\]

Thus the exact eigenvalue representation is the ratio

\[
\mathcal Z_\tau=
\frac{
\displaystyle\int_{\sum_i\lambda_i=0}
e^{-N\omega\sum_i\lambda_i^2}
\prod_{i<j}(\lambda_i-\lambda_j)^2
\cosh\!\bigl(\tau(\lambda_i-\lambda_j)\bigr)^8\,d\sigma(\lambda)
}{
\displaystyle\int_{\sum_i\lambda_i=0}
e^{-N\omega\sum_i\lambda_i^2}
\prod_{i<j}(\lambda_i-\lambda_j)^2\,d\sigma(\lambda)
}.
\tag{10}
\]

The same ratio over all of \(\mathbb R^N\) gives exactly (10): the scalar trace mode separates and cancels, because \(W_\tau\) only depends on eigenvalue differences. This observation permits ordinary GUE identities without reinstating a physical center-of-mass degree of freedom.

## Pointwise covariance

For a normalized fermion vector define its Hermitian covariance by

\[
Q_{ab}=-\langle[\psi_a,\psi_b]\rangle.
\]

The chosen vacuum has \(Q_0=iJ\otimes1_d\). Factoring the root blocks in (5), then transforming back by color covariance, gives

\[
\boxed{
Q_\tau(X)=iJ\otimes\operatorname{sech}(\tau D_X)
-\Gamma^1\otimes\tanh(\tau D_X).}
\tag{11}
\]

It satisfies \(Q_\tau^2=1\) because \(iJ\) and \(\Gamma^1\) anticommute. If \(K_I(Y)=\Gamma^I\otimes D_Y\), the quadratic expectation is

\[
\langle V_{F,I}(Y)\rangle_{u_\tau(X)}
=\frac14\operatorname{Tr}_{16d}(K_I(Y)Q_\tau(X)).
\tag{12}
\]

The spin traces \(\operatorname{tr}_{16}(\Gamma^I J)=0\) and \(\operatorname{tr}_{16}(\Gamma^I\Gamma^1)=16\delta_{I1}\) therefore imply, pointwise,

\[
\boxed{
\begin{aligned}
\langle F(X)\rangle_{u_\tau(X)}
&=-\partial_\tau L_\tau(X)
=-8\sum_{i<j}(\lambda_i-\lambda_j)
\tanh\!\bigl(\tau(\lambda_i-\lambda_j)\bigr),\\
\langle V_{F,I}(Y)\rangle_{u_\tau(X)}&=0,\qquad I\ne1.
\end{aligned}}
\tag{13}
\]

Thus the full Yukawa expectation is \(-\partial_\tau\log\mathcal Z_\tau\).

## Derivative metric

The phase convention in (1) has zero Berry connection:

\[
\langle u_\tau,\partial_Yu_\tau\rangle=0.
\tag{14}
\]

One direct proof uses the occupation basis for the \(c_a\). Every coefficient with \(2k\) occupied modes is \((-i)^k\) times a real function of the real matrix \(C_X\). The fixed antiunitary consisting of coefficient conjugation followed by \(e^{i\pi n_F/2}\) fixes \(v_\tau\) and all its derivatives. Their inner products are real; differentiating the unit norm proves (14).

For a pure fermion Gaussian, its Fubini–Study metric is

\[
g_X(Y,Y)=\|\partial_Yu_\tau\|^2
=\frac1{16}\operatorname{Tr}_{16d}(\partial_YQ_\tau)^2.
\tag{15}
\]

The coefficient can be checked at a vacuum: after removing a phase, a tangent vector is a sum \(\sum_{a<b}z_{ab}c_a^\dagger c_b^\dagger|0\rangle\), and the covariance differential has squared Hilbert–Schmidt norm \(16\sum_{a<b}|z_{ab}|^2\). An orthogonal Majorana change of basis proves the identity at any pure Gaussian vector.

Set \(f(s)=\operatorname{sech}(\tau s)\), \(h(s)=\tanh(\tau s)\), \(D=D_X\), and \(B=D_Y\). Taking the spin trace in (11) gives the particularly simple exact expression

\[
\boxed{
g_X(Y,Y)=\operatorname{Tr}_{\rm ad}
\left((\mathrm df_D[B])^2+(\mathrm dh_D[B])^2\right).}
\tag{16}
\]

Here \(\mathrm df_D[B]\) is the Fréchet derivative of the matrix function. In an eigenbasis of \(D\), with eigenvalues \(\kappa_r\), this is

\[
g_X(Y,Y)=\sum_{r,s}
\left(f^{[1]}(\kappa_r,\kappa_s)^2
+h^{[1]}(\kappa_r,\kappa_s)^2\right)|B_{rs}|^2,
\tag{17}
\]

where \(f^{[1]}(a,b)=(f(a)-f(b))/(a-b)\), with the derivative used at \(a=b\). Degenerate eigenvalues therefore cause no singularity.

The curve \(s\mapsto(f(s),h(s))\) has squared speed

\[
f'(s)^2+h'(s)^2=\tau^2\operatorname{sech}^2(\tau s)=\tau h'(s).
\]

The integral Cauchy–Schwarz inequality on the interval between \(a\) and \(b\) consequently gives

\[
f^{[1]}(a,b)^2+h^{[1]}(a,b)^2
\le\tau h^{[1]}(a,b)\le\tau^2.
\tag{18}
\]

Differentiating the spectral trace in (7) gives

\[
\operatorname{Hess}L_\tau(X)[Y,Y]
=4\tau\sum_{r,s}h^{[1]}(\kappa_r,\kappa_s)|B_{rs}|^2.
\tag{19}
\]

Combining (4), (17), and (18) proves the two uniform bounds

\[
\boxed{
0\le g_X(Y,Y)
\le\frac14\operatorname{Hess}L_\tau(X)[Y,Y]
\le2\tau^2N\operatorname{Tr}Y^2.}
\tag{20}
\]

In particular, \(L_\tau\) is convex. For an orthonormal color basis,

\[
\sum_{a=1}^d g_X(t^a,t^a)\le2\tau^2Nd,
\qquad
0\le\Delta_XL_\tau\le8\tau^2Nd.
\tag{21}
\]

For a direct expression of the improvement in (18), the ratio of its left side to \(\tau h^{[1]}(a,b)\) is

\[
\frac{2\tanh(\tau(a-b)/2)}{\tau(a-b)},
\tag{22}
\]

with continuous value \(1\) at \(\tau(a-b)=0\). Thus equality holds for diagonal matrix derivatives, and the reduction comes from directions that do not commute with \(D_X\).

## Kinetic cancellation

For the first bosonic matrix the scalar amplitude is \(\sqrt{d\mu_\tau/dX}\). Equations (14) and (16) give

\[
\langle T_1\rangle
=\frac1{8N}\mathbb E_{\mu_\tau}
\left|\nabla_X\log\frac{d\mu_\tau}{dX}\right|^2
+\frac1{2N}\mathbb E_{\mu_\tau}\sum_a g_X(t^a,t^a).
\tag{23}
\]

The density has Gaussian decay times an exponential of at most linear growth. Its derivatives satisfy the bounds above, so integration by parts is valid and yields

\[
\mathbb E_{\mu_\tau}\left|\nabla_X\log\frac{d\mu_\tau}{dX}\right|^2
=2N\omega d-\mathbb E_{\mu_\tau}\Delta_XL_\tau.
\tag{24}
\]

The other eight matrices contribute \(2d\omega\). Hence the exact kinetic identity is

\[
\boxed{
\langle T\rangle
=\frac{9d\omega}{4}
-\frac1{8N}\mathbb E_{\mu_\tau}
\left(\Delta_XL_\tau-4\sum_a g_X(t^a,t^a)\right)
\le\frac{9d\omega}{4}.}
\tag{25}
\]

The weaker derivative estimate alone would bound the added fermion kinetic term by \(\tau^2d\). Keeping the scalar amplitude term proves the stronger cancellation (25), for every real \(\tau\) and every \(N\ge2\).

## Finite Clifford check

The reproducible calculation is [check-correlated.py](check-correlated.py). Run it with uv from the repository root; the script declares its NumPy and SciPy dependencies, documents the exact command, and checks the formulas with assertions.

An independent direct \(2^3\)-dimensional Fock calculation used one spin copy, three color modes, \(\tau=0.9\), and

\[
C=\begin{pmatrix}0&0.7&-0.4\\-0.7&0&1.2\\0.4&-1.2&0\end{pmatrix},
\qquad
B_C=\begin{pmatrix}0&-0.3&0.8\\0.3&0&0.5\\-0.8&-0.5&0\end{pmatrix}.
\]

Direct exponentiation gave norm squared \(1.9728089933318853\), versus \(1.9728089933318833\) from the one-copy determinant formula. The covariance maximum entry error was \(1.04\times10^{-15}\). A centered derivative with step \(10^{-5}\) gave metric \(0.11545459044175246\), versus \(0.1154545904438246\) from (15); one quarter of the one-copy norm-logarithm Hessian was \(0.1312838172405766\). The direct Yukawa expectation was \(-1.2461932527013746\), versus \(-1.2461932527013735\) from its spectral formula. These finite checks support the factors and signs; (5), (15), and (18) are the proofs.
