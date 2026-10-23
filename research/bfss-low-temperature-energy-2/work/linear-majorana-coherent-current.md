# Linear Majorana coherent current

The filtered three-creation source attached to the linear probe \(v=X_1\) has an actual-Gibbs bound controlled by kinetic and commutator potential energy. Its slow Majorana factor converts the source into an ordinary commutator of two physical odd operators. The ordinary thermal KMS identity then controls that source without a full fermion frequency gap, a transverse radius moment, or a derivative of a moving spectral frame.

For the fixed filters below, the result is

\[
\boxed{
\frac{|\langle\mathcal A_R^{\rm lin}\rangle_{\beta,s}|}{N^2}
\le\frac{2\beta}{3\sqrt3\,R}
\left(\sqrt{t_N}+\sqrt{v_N}\right),
\qquad
t_N=\frac{\langle T\rangle}{N^2},\quad
v_N=\frac{\langle V\rangle}{N^2}.
}
\tag{1}
\]

The established energy estimates therefore give a mass-integrable envelope for \(R(s)=s^{-\alpha}\) whenever \(\alpha>1/4\). This permits \(1/4<\alpha<1/2\), unlike the radius estimate in [soft current Yukawa transfer](soft-current-yukawa-transfer.md).

The source uses the unbounded linear probe \(X_1\). It is a different choice from the bounded plateau probe in [soft spectral coherent current](soft-spectral-coherent-current.md), although it uses the same smooth triangle filters. The result controls this specified source; it does not supply a cover or a bound for the complete mass-response current. The [entry](../ENTRY.md) was read in full.

The [smoothed Majorana estimate](smoothed-majorana-coherent-current.md) extends the same KMS mechanism to bounded and globally Lipschitz spectral probes. Its smoothing error and kinetic localization cost preserve the exponent \(\alpha>1/4\); the linear probe here has no such auxiliary errors.

## Filtered odd factor

Use the three nonnegative filters \(0\le\phi_j\le1\) from the soft spectral note, with supports

\[
\operatorname{supp}\phi_1\subset[-3,-2],\qquad
\operatorname{supp}\phi_2\subset[-1/2,1/2],\qquad
\operatorname{supp}\phi_3\subset[2,3].
\tag{2}
\]

Fix \(R>0\) and \(\theta\in\mathbb R\). In an eigenframe of \(x=X_1\), put

\[
\varphi_{j,a}=\phi_j((\lambda_a-\theta)/R),\qquad
r_{ac}=\lambda_c-\lambda_a.
\]

A nonzero product \(\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}\) has \(r_{ac}\ge4R\). In the established fast-creator convention let

\[
q_{abc;\beta\gamma}^{\dagger}
=d_{ab,\gamma}^{\dagger}d_{bc,\gamma}^{\dagger}
d_{ac,\beta}^{\dagger},
\qquad s_\gamma=-s_\beta,
\]

where \(s_\beta\) is the \(\Gamma^1\) sign and the undaggered \(q\) denotes the adjoint. Define the anti-Hermitian odd factor

\[
\boxed{
K_{R,\beta}(x)
=\frac18\sum_{\gamma:\,s_\gamma=-s_\beta}\sum_{a,b,c}
\frac{\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}}{r_{ac}}
\left(q_{abc;\beta\gamma}^{\dagger}-q_{abc;\beta\gamma}\right).
}
\tag{3}
\]

Zero filter products are defined to contribute zero. The separated Laplace formula and intrinsic exterior color trace in the soft spectral note define (3) globally and smoothly, including across eigenvalue collisions and changes of filter rank. The two root orientations use the same convention as that note. Each color index is contracted, so (3) is a gauge-equivariant fermion multiplier and defines a physical odd operator on the original singlet Hilbert space.

The cubic CAR square in [cubic primitive norm](cubic-primitive-norm.md) gives \(\|q+q^\dagger\|\le N^{3/2}/(3\sqrt3)\) for a triangle whose three color ranks sum to at most \(N\). The other creation quadrature has the same norm by a fermion phase rotation. The middle filter and the outer-root coefficient are norm-contractive CAR attenuations; their supremum coefficient in (3), before the sum over \(\gamma\), is \(1/(32R)\). There are eight opposite-polarization values of \(\gamma\). Hence

\[
\boxed{
\|K_{R,\beta}(x)\|
\le\frac{N^{3/2}}{12\sqrt3\,R}
}
\tag{4}
\]

uniformly in \(x\), \(\theta\), and rank. This is the full fermion operator norm, not a vacuum compression or a normalized fermion trace.

## Linear slow factor

For each spin index define

\[
\zeta_\beta(X)=\sum_a X_1^a\psi_\beta^a
=\operatorname{Tr}(X_1\Psi_\beta).
\tag{5}
\]

It is a Hermitian physical odd multiplier. It commutes with the longitudinal Yukawa operator because \([X_1,X_1]=0\). In an eigenframe of \(X_1\), its color coefficient is diagonal, whereas every creator in (3) is off diagonal. The CAR therefore give, pointwise and hence intrinsically,

\[
\boxed{\{\zeta_\beta,K_{R,\beta}\}=0.}
\tag{6}
\]

Define the Hermitian linear-probe source by

\[
\begin{aligned}
Z_R^{\rm lin}
&=\frac18\sum_{\beta,\gamma:\,s_\gamma=-s_\beta}\sum_{a,b,c}
\frac{\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}}{r_{ac}}
q_{abc;\beta\gamma}^{\dagger}\zeta_\beta,\\
\mathcal A_R^{\rm lin}&=Z_R^{\rm lin}+(Z_R^{\rm lin})^\dagger.
\end{aligned}
\tag{7}
\]

Moving the slow odd factor past the cubic odd factor in the adjoint gives the exact ordinary-commutator formula

\[
\boxed{
\mathcal A_R^{\rm lin}
=\sum_{\beta=1}^{16}K_{R,\beta}\zeta_\beta
=-\frac12\sum_{\beta=1}^{16}
[\zeta_\beta,K_{R,\beta}].
}
\tag{8}
\]

The commutator in (8) is not a graded commutator. The anticommutation relation (6) is what turns it into the desired even source.

## Complete slow-factor commutator

Write the original Hamiltonian as \(H_s=T+V+sW+F\), with

\[
T_1=\frac1{2N}\sum_a(P_1^a)^2,
\qquad
V=\frac N2\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2.
\tag{9}
\]

The scalar multiplication potentials commute with \(\zeta_\beta\). Its kinetic commutator is particularly simple because (5) is linear in the original Cartesian coordinates:

\[
[T,\zeta_\beta]
=-\frac iN\sum_a P_1^a\psi_\beta^a.
\tag{10}
\]

The commuting momenta cancel the antisymmetric Clifford part in the square. Thus, on the physical form core,

\[
\boxed{
[T,\zeta_\beta]^\dagger[T,\zeta_\beta]
=\frac{T_1}{N}.
}
\tag{11}
\]

For the Yukawa term, put \(C_i=-i[X_i,X_1]\), a Hermitian color matrix. In the established one-particle normalization, \([F,\zeta_\beta]\) is, up to one common phase, the Majorana linear combination with spin-color coefficients \((\Gamma^i)_{\alpha\beta}C_i^a\). For a fixed \(\beta\), the nine real vectors \(\Gamma^i e_\beta\) are orthonormal: for \(i\ne j\), the real matrix \(\Gamma^i\Gamma^j\) is antisymmetric and has zero diagonal. Therefore

\[
\boxed{
[F,\zeta_\beta]^\dagger[F,\zeta_\beta]
=\frac12\sum_{i=2}^9\|[X_i,X_1]\|_{\rm HS}^2\,I
\le\frac VN.
}
\tag{12}
\]

Equation (12) retains the transverse color commutators. Replacing them by transverse amplitudes would lose the improvement relevant here.

Let \(\|A\|_+^2=\tfrac12\langle A^\dagger A+AA^\dagger\rangle\) in the actual Gibbs state. Both commutators in (10) and (12) are anti-Hermitian, so (11)–(12) and the triangle inequality give

\[
\boxed{
\|[H_s,\zeta_\beta]\|_+
\le\sqrt{\frac{\langle T_1\rangle}{N}}
+\sqrt{\frac{\langle V\rangle}{N}}
\le\sqrt N\left(\sqrt{t_N}+\sqrt{v_N}\right).
}
\tag{13}
\]

No kinetic derivative of \(K_{R,\beta}\), scalar chart cutoff, or inverse spectral gap appears in this commutator.

## Actual ordinary KMS estimate

Use the positive Duhamel inner product

\[
(A,B)_D
=\frac1\beta\int_0^\beta
\operatorname{Tr}\left(\rho\,e^{\tau H_s}A^\dagger
e^{-\tau H_s}B\right)d\tau.
\tag{14}
\]

The ordinary thermal KMS identity gives

\[
\langle[\zeta_\beta,K_{R,\beta}]\rangle
=\beta\,([H_s,\zeta_\beta],K_{R,\beta})_D.
\tag{15}
\]

This is an ordinary trace identity for physical operators. Odd parity changes neither trace cyclicity nor the sign in (15). The identity follows by integrating the derivative of \(e^{\tau H_s}\zeta_\beta e^{-\tau H_s}\), or by paired spectral matrix elements.

At positive mass, the established position and first-derivative Gibbs moments give finite \(\langle\zeta_\beta^2\rangle\), \(\langle T\rangle\), and \(\langle V\rangle\). Equations (11)–(13) place the commutator in the thermal quadratic domain. The bounded operator (3) has finite Duhamel norm. Smooth radial cutoffs and spectral truncation therefore justify (15); no massless heat trace or cyclicity of an uncontrolled unbounded product is assumed.

Duhamel Cauchy–Schwarz and \(\|A\|_D\le\|A\|_+\) imply

\[
|\langle[\zeta_\beta,K_{R,\beta}]\rangle|
\le\beta\,\|[H_s,\zeta_\beta]\|_+\,
\|K_{R,\beta}\|.
\tag{16}
\]

Insert (4) and (13) into (16), then sum the sixteen terms in (8). This proves (1). The kinetic and complete Yukawa contribution to the slow factor have both been controlled in the actual correlated Gibbs state.

## Mass envelope and scope

On the stated compact positive temperature interval, the existing virial estimates give

\[
t_N+v_N\le C s^{-1/2}L(s)^{1/2},
\qquad L(s)=1+\log(1/s).
\tag{17}
\]

For \(R(s)=s^{-\alpha}\), equation (1) gives

\[
\boxed{
\frac{|\langle\mathcal A_{R(s)}^{\rm lin}\rangle|}{N^2s}
\le C_I s^{\alpha-5/4}L(s)^{1/4}.
}
\tag{18}
\]

The right-hand side is integrable at zero for every \(\alpha>1/4\), uniformly in rank. In particular it is compatible with a window scale below the mass length, \(1/4<\alpha<1/2\).

The proof uses the linear slow factor in (5). For a nonlinear bounded plateau \(v(X_1)\), its kinetic commutator has additional derivatives and (11) is no longer the displayed exact square. Such a probe requires its own estimate or a controlled reconstruction from linear-probe channels. The present result neither assumes that reconstruction nor silently replaces one source by the other.

The source remains one globally filtered three-creation channel. Summing or averaging filters requires control of the norm or overlap of the resulting odd factors, and the other components of the complete current remain separate. The full fermion operator may have low or zero frequencies; no gap for its adjoint action is used. No claim about the original ordered low-temperature coefficient follows from this channel estimate alone.
