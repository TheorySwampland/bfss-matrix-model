# Soft spectral coherent current

A globally smooth three-creation primitive can be built from separated scalar spectral filters. Its full fermion norm is \(O(N^2/R)\), while the operator norm of each Hilbert–Schmidt directional derivative is \(O(N^{3/2}/R^2)\). Its exact source has directional derivative \(O(N^{3/2}/R)\). These are the global hypotheses needed by the positive coherent-state transfer theorem.

Consequently the complete kinetic contribution to this filtered coherent source is controlled in the actual original Gibbs state, including orbit and moving-frame directions, without a transverse orbital-weight moment. This note retains a weighted transverse Yukawa amplitude. The subsequent [Yukawa transfer](soft-current-yukawa-transfer.md) controls that term by the normalized radius and completes the filtered-channel estimate, with the stronger mass exponent stated there. The source below is a specified smooth component of the three-creation current; it is not the whole current, and no spectral covering or control of the remaining components is inferred.

The [entry](../ENTRY.md) was read in full. The operator contraction is proved in [cubic primitive direction](cubic-primitive-direction.md), and the actual-state transfer is proved in [coherent-state current transfer](coherent-state-current-transfer.md). The original three-creation convention is that of [three-fast current dressing](three-fast-current-dressing.md).

## Fixed filter

Choose nonnegative functions \(\phi_j\in C_c^\infty(\mathbb R)\), bounded by one, with

\[
\operatorname{supp}\phi_1\subset[-3,-2],\qquad
\operatorname{supp}\phi_2\subset[-1/2,1/2],\qquad
\operatorname{supp}\phi_3\subset[2,3].
\tag{1}
\]

Fix a scale \(R>0\), a real shift \(\theta\), and a bounded smooth real function \(f\) with bounded first derivative. Put

\[
x=X_1,\qquad
\Phi_j(x)=\phi_j\!\left(\frac{x-\theta I}{R}\right),
\qquad
v(x)=\left[Rf\!\left(\frac{x-\theta I}{R}\right)\right]_0,
\tag{2}
\]

where the subscript removes the scalar color trace. The shift in (2) is allowed although \(x\) is traceless: a scalar shift does not affect the adjoint longitudinal Yukawa generator.

Spectral functional calculus and the Hilbert–Schmidt divided-difference formula give

\[
\boxed{
\|v(x)\|_{\rm HS}\le R\sqrt N\|f\|_\infty,\qquad
\|dv(x)[h]\|_{\rm HS}\le\|f'\|_\infty\|h\|_{\rm HS},
\qquad [v(x),x]=0.
}
\tag{3}
\]

All bounds are uniform in \(\theta\). The function \(f\) may be chosen constant on each support in (1), if a block-central plateau probe is desired. Constancy is not needed for the primitive identity: commutation in (3) is sufficient.

The filter ranks may vary with \(x\). No sharp spectral projector or scalar chart cutoff occurs in (2).

## Filtered creation source

At a point where \(x\) is diagonal, write its eigenvalues as \(\lambda_a\), and abbreviate

\[
\varphi_{j,a}=\phi_j((\lambda_a-\theta)/R),\qquad
r_{ac}=\lambda_c-\lambda_a.
\]

Whenever \(\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}\ne0\), the three eigenvalues are ordered and \(r_{ac}\ge4R\). Use the same fast root creators as in the three-fast dressing note. If \(\gamma\) and \(\beta\) have opposite \(\Gamma^1\) signs, let

\[
q_{abc;\beta\gamma}^\dagger
=d_{ab,\gamma}^\dagger d_{bc,\gamma}^\dagger d_{ac,\beta}^\dagger,
\qquad
\zeta_\beta(x)=v(x)\cdot\psi_\beta.
\tag{4}
\]

The two orientations are understood exactly as in that root convention. Equivalently, one orientation is the cubic color trace with short upper matrix entries of a negative-\(\Gamma^1\) flavor and the long lower entry of a positive flavor; the reversed orientation supplies the other sign choice. Keeping (4) avoids changing a fermionic color-trace ordering convention.

Define

\[
\begin{aligned}
Z_R(x)
&=\frac18\sum_{a,b,c}\sum_{\beta,\gamma:\,s_\beta=-s_\gamma}
\frac{\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}}{r_{ac}}
q_{abc;\beta\gamma}^\dagger\zeta_\beta,\\
W_R(x)
&=\frac1{16}\sum_{a,b,c}\sum_{\beta,\gamma:\,s_\beta=-s_\gamma}
\frac{\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}}{r_{ac}^2}
q_{abc;\beta\gamma}^\dagger\zeta_\beta,\\
D_R&=W_R-W_R^\dagger,\qquad
\mathcal A_R=Z_R+Z_R^\dagger.
\end{aligned}
\tag{5}
\]

Terms with zero filter product are defined as zero. The singular-looking quotients in (5) therefore have smooth separated supports. The matrix-functional-calculus construction below proves smoothness through all eigenvalue collisions and changes of filter rank.

Each creator triple has longitudinal frequency \(2r_{ac}\). Equation (3) implies \([F_1,\zeta_\beta]=0\). The diagonal coefficient \(v\) is also Clifford-orthogonal to every off-diagonal creator in the triple. Thus

\[
\boxed{
D_R^\dagger=-D_R,\qquad
[F_1(x),D_R(x)]=\mathcal A_R(x).
}
\tag{6}
\]

The operators have Clifford degree four and are gauge equivariant on the original fermion module. No vacuum projector, fast thermal marginal, or frozen bosonic configuration is used. On a region where all three filters equal one on their assigned bands, (5) reproduces that triangle channel for the chosen commuting probe. Away from such a region it is its explicitly defined smooth spectral weighting.

## Global matrix formula

For \(t\ge0\), set

\[
L_t(x)=\Phi_1(x)e^{t(x-\theta I)},\qquad
M(x)=\Phi_2(x),\qquad
U_t(x)=\Phi_3(x)e^{-t(x-\theta I)}.
\tag{7}
\]

These are globally smooth Hermitian matrix functions. Their scalar supports give

\[
\|L_t\|_{\rm op},\ \|U_t\|_{\rm op}\le e^{-2Rt},
\qquad \|M\|_{\rm op}\le1.
\tag{8}
\]

For one fixed spin orientation, the cubic coefficient in (5), before multiplying \(\zeta_\beta\), is the corresponding exterior degree-three part of the color trace

\[
\operatorname{Tr}_{\rm color}
\bigl(L_t\Psi_\gamma M\Psi_\gamma U_t\Psi_\beta\bigr).
\tag{9}
\]

The other orientation is treated with its original root ordering. Here the exterior notation fixes the Clifford grade. On the disjoint supports (1), the expression already contains three distinct off-diagonal creation modes, so it agrees with the ordinary product in (4). After differentiation, the exterior notation retains the cancellation of lower-grade contraction terms among the differentiated summands.

For \(m=1,2\), the identities

\[
r_{ac}^{-m}
=\frac1{\Gamma(m)}\int_0^\infty t^{m-1}
e^{t(\lambda_a-\theta)}e^{-t(\lambda_c-\theta)}\,dt
\tag{10}
\]

recover the source and primitive from (9). Equations (8) and (10) converge in operator norm together with every fixed-order derivative at fixed rank. They are intrinsic matrix formulas and do not require differentiable choices of eigenvectors.

## Norm and directional derivative

There are constants \(d_0,\ell_D,\ell_A<\infty\), depending only on \(f\), the three chosen filters, and the fixed sixteen-spin multiplicity, such that for every rank, shift, scale and traceless Hermitian direction \(h\),

\[
\boxed{
\begin{aligned}
\sup_x\|D_R(x)\|&\le d_0\frac{N^2}{R},\\
\|dD_R(x)[h]\|&\le\ell_D\frac{N^{3/2}}{R^2}\|h\|_{\rm HS},\\
\|d\mathcal A_R(x)[h]\|&\le\ell_A\frac{N^{3/2}}R\|h\|_{\rm HS}.
\end{aligned}
}
\tag{11}
\]

The first estimate uses the full cubic CAR norm, not its vacuum column. For each fixed \(x\), the three disjoint supports select orthogonal color subspaces whose ranks sum to at most \(N\). The Hermitian creation quadrature has norm at most \(C N^{3/2}\). Positive contraction factors at the three color vertices are implemented by contraction maps on the corresponding independent CAR edge modes; their product attenuates the triangle by its three vertex weights. Equations (8)–(10) therefore bound its inverse-gap-power version with exponent \(m\) by \(C N^{3/2}/R^m\). Multiplying by \(\|\zeta_\beta\|=\|v\|_{\rm HS}/\sqrt2\) and summing the fixed spin multiplicity proves the first line of (11), and also \(\|\mathcal A_R\|\le C N^2\).

For the derivatives, the scalar divided-difference formula in Hilbert–Schmidt norm gives

\[
\begin{aligned}
\|dL_t(x)[h]\|_{\rm HS},\ \|dU_t(x)[h]\|_{\rm HS}
&\le (C/R+t)e^{-2Rt}\|h\|_{\rm HS},\\
\|dM(x)[h]\|_{\rm HS}
&\le C R^{-1}\|h\|_{\rm HS}.
\end{aligned}
\tag{12}
\]

For example, the derivative of the scalar function \(\phi_1((u-\theta)/R)e^{t(u-\theta)}\) is bounded by the first right-hand side of (12). Its divided differences are bounded by the same scalar derivative supremum. This proves (12) in arbitrary matrix directions, including directions that change the spectral frame.

The weighted vertex contraction in the directional note states that a degree-three color chain with a matrix \(H\) inserted at one vertex has norm at most \(C N\|H\|_{\rm HS}\). The other bounded vertex factors are contractions. If differentiated rectangles overlap, the three-copy exterior CAR contraction gives the same assertion with a fixed numerical factor. Expanding Hermitian legs into creation and annihilation pieces costs at most another fixed factor; it does not depend on rank.

Thus the derivative of the cubic expression (9), with \(\zeta_\beta\) held fixed, is bounded by

\[
C N\,(R^{-1}+t)e^{-4Rt}\|h\|_{\rm HS}.
\tag{13}
\]

Integrating (13) against \(t^{m-1}/\Gamma(m)\), for \(m=1,2\), gives \(C N R^{-m-1}\|h\|_{\rm HS}\). Multiplication by the slow Majorana norm \(O(R\sqrt N)\) gives \(C N^{3/2}R^{-m}\|h\|_{\rm HS}\). The derivative hitting \(\zeta_\beta\) has the same bound: use (3) and the undifferentiated cubic norm \(C N^{3/2}R^{-m}\). These two contributions prove the last two lines of (11).

This proof controls the entire Hilbert–Schmidt direction at once. It does not sum separate rank-one bounds, differentiate a sharp band indicator, or assume an operator-valued derivative Gram matrix is positive merely because its scalar directional symbols are positive.

## Actual Gibbs consequence

Let \(\rho_{N,\beta,s}\) be the original physical singlet Gibbs density at positive mass. Let

\[
t_N=\frac{\langle T\rangle_{\beta,s}}{N^2},\qquad
\mathcal A_\perp(X)^2=
\left\|\sum_{i=2}^9X_i^2\right\|_{\rm op}.
\]

For a parameter \(a>0\), smooth only in the original \(X_1\) coordinates:

\[
\sigma^2=\frac aN,\qquad
D_{R,\sigma}=e^{\sigma^2\Delta_{X_1}/4}D_R,\qquad
d_{R,\sigma}(X_1)=\frac R{N^2}\|D_{R,\sigma}(X_1)\|\le d_0.
\tag{14}
\]

The smoothing preserves gauge equivariance and the physical singlet space. Equations (6) and (11) verify every global primitive and source hypothesis of the coherent-state transfer theorem. Its actual-state estimate is therefore

\[
\boxed{
\begin{aligned}
\frac{|\langle\mathcal A_R\rangle_{\beta,s}|}{N^2}
\le{}&\frac{\ell_D}{R^2}\sqrt{2t_N+\frac1{2a}}\\
&+\left(\frac{\ell_A}{\sqrt2}+8\sqrt{21}\,d_0\right)
\frac{\sqrt a}R
+\frac{16\sqrt2}{R}
\left\langle\mathcal A_\perp d_{R,\sigma}\right\rangle_{\beta,s}.
\end{aligned}
}
\tag{15}
\]

This is a bound for the unsmoothed source in (5). The change of primitive and source caused by (14) is included in the second line of (15). The first line controls the complete kinetic expectation \(\langle[T,D_{R,\sigma}]\rangle\); it does not omit the mixed bosonic orbital charge or replace it by a frozen Casimir.

Choosing \(a=R^{-1}\) gives, after increasing a constant depending only on the filters and probe,

\[
\boxed{
\frac{|\langle\mathcal A_R\rangle_{\beta,s}|}{N^2}
\le C_{\phi,f}\left(\frac{\sqrt{t_N}}{R^2}+R^{-3/2}\right)
\;+\;\frac{16\sqrt2}{R}
\left\langle\mathcal A_\perp d_{R,\sigma}\right\rangle_{\beta,s}.
}
\tag{16}
\]

No first transverse orbital-weight moment or derivative-square moment appears in (15)–(16). Positivity enters through the partial Husimi matrix of the actual Gibbs density, not through a pathwise fermion determinant or a reset state.

## Mass rate and scope

Use \(L(s)=1+\log(1/s)\), the established bound \(t_N\le C s^{-1/2}L(s)^{1/2}\), and set \(R(s)=s^{-\alpha}\). The first two terms of (16), divided by \(s\), have envelopes

\[
C_{\phi,f}\left[
s^{2\alpha-5/4}L(s)^{1/4}
+s^{3\alpha/2-1}
\right].
\tag{17}
\]

Both are integrable at zero when \(\alpha>1/8\), uniformly in rank and on the temperature interval of the kinetic bound. The weighted Yukawa term is also integrable if

\[
\sup_{N,\beta}
\left\langle\mathcal A_\perp d_{R(s),\sigma(s)}\right\rangle_{\beta,s}
\le C s^{-\delta}
\quad\text{for some }\delta<\alpha.
\tag{18}
\]

Equation (18) is an actual-state requirement for this particular operator-amplitude bound, not a consequence of the present construction. Replacing the operator amplitude by the known Hilbert–Schmidt radius estimate can still lose rank. The stronger color contraction in [soft current Yukawa transfer](soft-current-yukawa-transfer.md) instead supplies a direct radius bound with the correct rank power; its complete envelope requires \(\alpha>1/2\). A transverse amplitude cutoff cannot simply be appended to (14), because it creates extra transverse kinetic derivatives.

The result controls a globally smooth filtered three-creation channel and all of its kinetic transfer error. Recovering the full coherent current requires a filter cover with controlled overlap and remainder, and the other number-conserving, pair, angular and potential components still have their own estimates. Neither that coverage nor (18) is proved here. No infrared limit or low-temperature coefficient is claimed.
