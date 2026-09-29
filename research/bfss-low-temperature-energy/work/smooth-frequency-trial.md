# Smooth-frequency trial

This note constructs an exactly normalized gauge-singlet trial vector whose transverse boson frequencies and fermion covariance depend smoothly on one distinguished matrix. Its complete regulated energy reduces exactly to two expectations under an ordinary traceless Gaussian matrix measure. No separation of neighboring eigenvalues is assumed. Bounds on the two matrix expectations are a separate step; this note establishes the state and the algebraic reduction.

The conventions are those of the [complete problem](../input/problem.md). The fermion covariance and metric conventions are derived in [single-matrix algebra](single-matrix-algebra.md). Write \(d=N^2-1\), \(X=X_1\), \(Y_I=X_I\) for \(2\le I\le9\), and \(J=\Gamma^1\Gamma^2\).

## Operator definition

Let \(V\) be the real Hilbert space of traceless Hermitian matrices, with inner product \(\langle A,B\rangle=\operatorname{Tr}(AB)\). On its complexification define

\[
C_X(Z)=i[X,Z],\qquad
D_X=iC_X,\qquad
\Omega_X=(D_X^2+a^2 1_V)^{1/2},\qquad
R_X=\Omega_X^{-1},
\quad a>0.
\tag{1}
\]

The operator \(C_X\) is real antisymmetric, \(D_X\) is Hermitian, and \(\Omega_X\) is real symmetric with \(\Omega_X\ge a1_V\). All are smooth functions of \(X\), including at repeated eigenvalues.

If \(X\) has eigenvalues \(\lambda_i\), write

\[
\Delta_{ij}=\lambda_i-\lambda_j,\qquad
\omega_{ij}=(\Delta_{ij}^2+a^2)^{1/2},\qquad
r_{ij}=\omega_{ij}^{-1},\qquad
s_i=\sum_{j=1}^N r_{ij},
\tag{2}
\]

and define

\[
\mathcal B(X)=\sum_{i=1}^N s_i^2-\frac{N}{a^2}.
\tag{3}
\]

Here \(\omega_{ii}=a\) and \(r_{ii}=1/a\). The eigenvalues of \(\Omega_X\) on \(V\) are \(\omega_{ij}\), twice for each \(i<j\), and \(a\), with multiplicity \(N-1\). In particular,

\[
\operatorname{Tr}_V R_X
=\sum_i s_i-\frac1a
=2\sum_{i<j}r_{ij}+\frac{N-1}{a}.
\tag{4}
\]

## Exact state

Take the normalized envelope

\[
\phi_L(X)=
\left(\frac{N}{\pi L^2}\right)^{d/4}
\exp\left(-\frac{N}{2L^2}\operatorname{Tr}X^2\right),
\qquad L>0.
\tag{5}
\]

For each of the other eight matrices use the pointwise normalized real Gaussian

\[
b_X(Y)=
\det_V\left(\frac{N\Omega_X}{\pi}\right)^{1/4}
\exp\left(-\frac N2\langle Y,\Omega_XY\rangle\right).
\tag{6}
\]

Its conditional covariance on \(V\) is \(R_X/(2N)\).

To define the fermion vector globally, put

\[
\widetilde D_X=\operatorname{arsinh}(D_X/a),\qquad
\widetilde C_X=-i\widetilde D_X,\qquad
\widetilde F_X=\frac i2\psi^{\mathsf T}
(\Gamma^1\otimes\widetilde C_X)\psi.
\tag{7}
\]

The odd matrix function makes \(\widetilde C_X\) real antisymmetric. With the gauge-invariant \(J\)-vacuum, set

\[
u_a(X)=
\det_V(\Omega_X/a)^{-2}
e^{-\widetilde F_X/2}|0_J\rangle.
\tag{8}
\]

The root-block calculation of the preceding note applies to the eigenvalues \(\operatorname{arsinh}(\Delta_{ij}/a)\), and gives

\[
\left\|e^{-\widetilde F_X/2}|0_J\rangle\right\|^2
=\det_V(\Omega_X/a)^4.
\tag{9}
\]

Thus (8) has norm one at every \(X\). Its Hermitian covariance, with the convention \(Q_{\alpha\beta}=-\langle[\psi_\alpha,\psi_\beta]\rangle\), is

\[
Q_a(X)=iJ\otimes aR_X-\Gamma^1\otimes D_XR_X.
\tag{10}
\]

The trial state is

\[
\boxed{
\Psi_{L,a}(X,Y_2,\ldots,Y_9)
=\phi_L(X)\left(\prod_{I=2}^9 b_X(Y_I)\right)u_a(X).}
\tag{11}
\]

Every conditional factor has unit norm, so the full state is normalized and its \(X\)-marginal is exactly \(|\phi_L|^2dX\). Denote expectation under this marginal by \(\mathbb E_L\).

All operator functions in (1) and (7) transform covariantly under the adjoint action. The positive exponential in (8) fixes the phase globally, so \(u_a(gXg^{-1})=U_F(g)u_a(X)\). Consequently (11) is a gauge singlet on the complete Hilbert space in the problem. This construction uses no gauge-coordinate chart or eigenvalue-ordering choice.

There is also a useful cancellation in the normalization prefactor:

\[
\left(\prod_{I=2}^9 b_X(Y_I)\right)u_a(X)
=\left(\frac{Na}{\pi}\right)^{2d}
\exp\left(-\frac N2\sum_{I=2}^9
\langle Y_I,\Omega_XY_I\rangle\right)
e^{-\widetilde F_X/2}|0_J\rangle.
\tag{12}
\]

For fixed \(N,L,a>0\), \(\Omega_X\ge a\), the \(X\)-envelope is Gaussian, and the matrix functions have at most polynomial prefactors after exponentiation in the finite fermion space. The state and its first derivatives are square-integrable, and every quartic and regulator expectation is finite. Hence (11) lies in the Hamiltonian form domain. Invariant smooth cutoffs give the required form-core approximation.

## Conditional quadratic cancellation

At fixed \(X\), the transverse kinetic energy and the quartic term involving \(X\) are

\[
\begin{aligned}
\langle T_\perp\rangle_X
&=2\operatorname{Tr}_V\Omega_X,\\
\langle V_{X\perp}\rangle_X
&=2\operatorname{Tr}_V(D_X^2R_X).
\end{aligned}
\tag{13}
\]

For example, each of the eight real \(d\)-dimensional Gaussians contributes \(\operatorname{Tr}_V\Omega_X/4\) to the kinetic energy. The ordered spatial-pair convention in the Hamiltonian gives

\[
V_{X\perp}=\frac N2\sum_{I=2}^9\|[X,Y_I]\|_{\rm HS}^2,
\]

which proves the second formula in (13).

Taking the spin trace of (10) gives

\[
\langle V_{F,1}(X)\rangle_X
=-4\operatorname{Tr}_V(D_X^2R_X),\qquad
\langle V_{F,I}(Y_I)\rangle_X=0\quad(I\ne1).
\tag{14}
\]

The second equality holds pointwise in \(Y_I\), before its Gaussian average. Therefore

\[
\boxed{
\langle T_\perp+V_{X\perp}+V_F\rangle_X
=2a^2\operatorname{Tr}_V R_X.}
\tag{15}
\]

Per positive root, the contribution is \(4a^2/\omega_{ij}\); the Cartan modes contribute \(2a(N-1)\). The transverse regulator adds \(2m^2\operatorname{Tr}_V R_X\).

## Transverse quartic term

Diagonalize \(X\) only to evaluate the gauge-invariant conditional expectations. Put \(c=1/(2N)\), \(r_0=1/a\). For each transverse matrix the exact covariance is

\[
\mathbb E_X(Y_{ij}Y_{kl})
=c\left(r_{ij}\delta_{il}\delta_{jk}
-\frac{r_0}{N}\delta_{ij}\delta_{kl}\right).
\tag{16}
\]

The second term removes the trace mode; the nonconstant values \(r_{ij}\) cannot be replaced by a single averaged covariance.

For independent transverse matrices \(Y,Z\), Wick contraction gives

\[
\begin{aligned}
\mathbb E_X\operatorname{Tr}(Y^2Z^2)
&=c^2\sum_i(s_i-r_0/N)^2,\\
\mathbb E_X\operatorname{Tr}(YZYZ)
&=c^2\left(
Nr_0^2-\frac{2r_0}{N}\sum_i s_i+\frac{r_0^2}{N}
\right),\\
\mathbb E_X\|[Y,Z]\|_{\rm HS}^2
&=2c^2\left(\sum_i s_i^2-Nr_0^2\right)
=2c^2\mathcal B(X).
\end{aligned}
\tag{17}
\]

There are \(8\cdot7=56\) ordered unequal transverse pairs. Multiplication by the Hamiltonian coefficient \(N/4\) yields

\[
\boxed{\langle V_{\perp\perp}\rangle_X=\frac7N\mathcal B(X).}
\tag{18}
\]

As a normalization check, a constant covariance \(r_{ij}=1/\omega\) gives \(\mathcal B=N(N^2-1)/\omega^2\), and (18) becomes \(7d/\omega^2\).

## Derivative metric

For a direction \(Z\in V\), write \(B=D_Z\), and let \(\mathrm d\) denote the Fréchet derivative at \(D=D_X\). Define scalar functions

\[
w(s)=\sqrt{s^2+a^2},\qquad
f(s)=\frac a{w(s)},\qquad
h(s)=\frac s{w(s)}.
\tag{19}
\]

The fermion vector (8) has zero Berry connection by the fixed antiunitary used in the preceding note. Its metric is

\[
g_F(X;Z)=\|\partial_Zu_a(X)\|^2
=\operatorname{Tr}_V\left(
(\mathrm df_D[B])^2+(\mathrm dh_D[B])^2
\right).
\tag{20}
\]

For one normalized real Gaussian (6), differentiating its logarithm and taking the Gaussian quadratic-form variance gives

\[
\|\partial_Z b_X\|^2
=\frac18\operatorname{Tr}_V
\left(R_X\,\mathrm dw_D[B]\,
R_X\,\mathrm dw_D[B]\right).
\tag{21}
\]

Since every factor is normalized, its logarithmic derivative has mean zero. The derivative cross terms among the eight Gaussian factors therefore vanish. Their combined metric is

\[
g_B(X;Z)=\operatorname{Tr}_V
\left(R_X\,\mathrm dw_D[B]\,
R_X\,\mathrm dw_D[B]\right).
\tag{22}
\]

The cross term between the boson product and the fermion vector also vanishes. In an eigenbasis of \(D\), write its eigenvalues as \(\kappa_r\). The coefficient of \(|B_{rs}|^2\) in \(g_B+g_F\) is

\[
\frac{w^{[1]}(\kappa_r,\kappa_s)^2}
{w(\kappa_r)w(\kappa_s)}
+f^{[1]}(\kappa_r,\kappa_s)^2
+h^{[1]}(\kappa_r,\kappa_s)^2,
\tag{23}
\]

where divided differences take their derivative values at coincident arguments.

For any real \(s,t\), an exact scalar identity is

\[
\boxed{
\frac{w^{[1]}(s,t)^2}{w(s)w(t)}
+f^{[1]}(s,t)^2+h^{[1]}(s,t)^2
=\frac1{w(s)w(t)}.}
\tag{24}
\]

For \(s\ne t\), multiplying the left side by \(w(s)w(t)(s-t)^2\) gives

\[
(w(s)-w(t))^2+
2\bigl(w(s)w(t)-a^2-st\bigr)=(s-t)^2.
\]

The case \(s=t\) follows by continuity. Each summand in (24) is nonnegative; thus each separate metric obeys the same upper bound, while their sum satisfies

\[
\boxed{
g_B(X;Z)+g_F(X;Z)
=\operatorname{Tr}_V(R_XD_ZR_XD_Z).}
\tag{25}
\]

This identity accounts for changes in the eigenvectors as well as the eigenvalues of \(X\).

## Color derivative sum

For an orthonormal traceless Hermitian basis \(t^a\), define

\[
\mathcal S(X)=
\sum_{a=1}^d\operatorname{Tr}_V(R_XD_{t^a}R_XD_{t^a}).
\tag{26}
\]

To compute this exactly, extend \(R_X\) to all complex \(N\times N\) matrices by setting its identity-mode eigenvalue to \(r_0=1/a\). In the basis \(E_{ij}\), its eigenvalue is \(r_{ij}\). Every commutator annihilates the identity and preserves the traceless subspace, so the extension does not change (26).

The completeness identity

\[
\sum_a t^a_{ik}t^a_{lj}
=\delta_{ij}\delta_{kl}
-\frac1N\delta_{ik}\delta_{lj}
\tag{27}
\]

implies

\[
\sum_a\left|[t^a,E_{kl}]_{ij}\right|^2
=\delta_{lj}+\delta_{ik}
-2\delta_{lj}\delta_{ik}\delta_{ij}.
\tag{28}
\]

The \(1/N\) terms cancel. Multiplying by \(r_{ij}r_{kl}\) and summing yields

\[
\boxed{
\mathcal S(X)=2\sum_i s_i^2-\frac{2N}{a^2}
=2\mathcal B(X).}
\tag{29}
\]

This also proves \(\mathcal B(X)\ge0\).

## Exact energy reduction

Because the conditional vector in (11) has unit norm and zero Berry connection, its derivative is orthogonal to that vector. The \(X\)-kinetic expectation separates into the envelope contribution and the conditional metric:

\[
\begin{aligned}
\langle T_X\rangle
&=\frac{d}{4L^2}
+\frac1{2N}\mathbb E_L\mathcal S(X)\\
&=\frac{d}{4L^2}+\frac1N\mathbb E_L\mathcal B(X).
\end{aligned}
\tag{30}
\]

The \(X\)-regulator expectation is \(dm^2L^2/4\), since
\(\mathbb E_L\operatorname{Tr}X^2=dL^2/(2N)\). Combining (15), (18), (29), and (30) gives the complete identity

\[
\boxed{
\langle\Psi_{L,a},H_{N,m}\Psi_{L,a}\rangle
=\frac d4\left(L^{-2}+m^2L^2\right)
+2(a^2+m^2)\mathbb E_L\operatorname{Tr}_V R_X
+\frac8N\mathbb E_L\mathcal B(X).}
\tag{31}
\]

In particular, the variational energy per \(N^2\) is exactly

\[
\frac d{4N^2}\left(L^{-2}+m^2L^2\right)
+\frac{2(a^2+m^2)}{N^2}
\mathbb E_L\left(\sum_i s_i-\frac1a\right)
+\frac8{N^3}
\mathbb E_L\left(\sum_i s_i^2-\frac N{a^2}\right).
\tag{32}
\]

No large-\(N\) approximation or adiabatic neglect entered (31). The remaining task for a mass-vanishing ground-energy upper bound is to control its two Gaussian matrix averages as \(N\to\infty\), then choose \(L\to\infty\) while \(mL\to0\). Such a ground-energy result would still not establish the thermal limits or equation of state in the original problem.

## Finite algebra check

The reproducible [check-smooth-frequency.py](check-smooth-frequency.py) declares its NumPy and SciPy dependencies and documents its uv command. It checks the direct finite Clifford covariance, Yukawa expectation, normalized derivative, an independent BCS construction, the complete color derivative sum, and both quartic Wick contractions. All assertions pass.

A direct matrix-basis check at \(N=2,3,4\), with \(a=0.7\) and distinct diagonal \(X\), compared the complete boson-plus-fermion metric from its divided differences, the adjoint trace in (26), and \(2\mathcal B(X)\). The three common values were \(4.57579715344294\), \(26.43546846062138\), and \(81.6830765952395\), respectively, with relative discrepancies below \(2\times10^{-15}\). This checks the color contraction and metric multiplicities independently of their displayed derivations.
