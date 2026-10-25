# Two-matrix vacuum profile

For a center with only two active spatial matrices, the complete affine vacuum gap has a lower bound that retains every pair of color-inertia frequencies. Its denominator uses the frequencies actually coupled by the adjoint curvature. No largest matrix amplitude or largest frequency enters this bound, and no positive minimum inertia is assumed.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The exact two-matrix spectral decomposition is the one in [low rank curvature frequency](low-rank-curvature-frequency.md#two-matrix-improvement). The new result is the resolvent lower bound below and its insertion into the [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). All nine bosonic coordinates and all sixteen adjoint Majorana flavors remain present. This deduction has not undergone independent review.

## Operator and normalization

Let \(B_1,B_2\) be traceless Hermitian \(n\times n\) matrices, and set \(B_3=\cdots=B_9=0\). On the complexification of the real trace-metric color space \(\mathfrak g=\operatorname{Herm}_0(n)\), put

\[
\begin{aligned}
A_i&=\operatorname{ad}_R(B_i),
&[X,Y]_R&=-i[X,Y],\\
\mathcal I&=-A_1^2-A_2^2,
&C&=[B_1,B_2]_R,\\
\mathcal K&=i\operatorname{ad}_R(C),
&\mathcal A_\pm&=\mathcal I\pm\mathcal K.
\end{aligned}
\tag{1}
\]

The \(A_i\) are skew-adjoint, while \(\mathcal I\) and \(\mathcal K\) are self-adjoint. To see positivity of \(\mathcal A_\pm\), define

\[
D_i=-iA_i,
\qquad
T=D_1+iD_2=-\operatorname{ad}(B_1+iB_2).
\tag{2}
\]

The Jacobi identity gives \([D_1,D_2]=-\operatorname{ad}_R(C)\), and therefore

\[
TT^*=\mathcal A_+,
\qquad
T^*T=\mathcal A_-.
\tag{3}
\]

In particular, \(\mathcal A_+\) and \(\mathcal A_-\) are positive and isospectral, including their zero eigenvalues.

The positive bosonic frequency spectrum has eight copies of the positive spectrum of \(\sqrt{\mathcal I}\). Seven copies come from \(Y_3,\ldots,Y_9\). The eighth comes from

\[
\Lambda(Y_1,Y_2)=A_1Y_2-A_2Y_1,
\qquad \Lambda\Lambda^*=\mathcal I.
\tag{4}
\]

If \(d=n^2-1\) and \(h=\dim\ker\mathcal I\), the remaining \(d+8h\) bosonic coordinates have zero frequency. They have not been removed as gauge volume. The bosonic vacuum energy is

\[
E_{\rm B}=4\operatorname{Tr}_{\mathfrak g}\sqrt{\mathcal I}.
\tag{5}
\]

The square of the complete sixteen-flavor Yukawa one-particle matrix has eight copies of \(\mathcal A_+\) and eight copies of \(\mathcal A_-\). With the original Majorana normalization, its Fock-space ground energy is minus one quarter of its one-particle trace norm. Hence

\[
E_{\rm F}
=-2\operatorname{Tr}\sqrt{\mathcal A_+}
-2\operatorname{Tr}\sqrt{\mathcal A_-}.
\tag{6}
\]

Define the trace square-root Jensen gap

\[
\mathcal J(\mathcal I,\mathcal K)
=\operatorname{Tr}\sqrt{\mathcal I}
-\frac12\operatorname{Tr}\sqrt{\mathcal I+\mathcal K}
-\frac12\operatorname{Tr}\sqrt{\mathcal I-\mathcal K}.
\tag{7}
\]

Equations (5)–(6) fix the factor exactly:

\[
\boxed{
E_{\rm vac}=E_{\rm B}+E_{\rm F}=4\mathcal J(\mathcal I,\mathcal K)
=4\left(\operatorname{Tr}\sqrt{\mathcal I}-\operatorname{Tr}|T|\right).
}
\tag{8}
\]

For example, \(B_1=a\sigma_1/\sqrt2\), \(B_2=a\sigma_2/\sqrt2\) have inertia eigenvalues \(2a^2,2a^2,4a^2\), and \(\operatorname{Tr}|T|=4a\). Thus (8) gives \(E_{\rm vac}=8(\sqrt2-1)a\). This also distinguishes the factor \(4\) in (8) from a doubled vacuum convention.

## Zero inertia

Let \(\mathfrak h=\ker\mathcal I\). Positivity of \(\mathcal I\pm\mathcal K\) implies

\[
\boxed{\mathcal K\mathfrak h=0.}
\tag{9}
\]

Indeed, for \(u\in\mathfrak h\), the two positive quadratic forms imply \(\langle u,\mathcal K u\rangle=0\). Each of \(\mathcal I\pm\mathcal K\) then has zero quadratic form on \(u\), so its positive square root annihilates \(u\), and hence the operator itself annihilates \(u\). Their difference gives (9). Equivalently, \(\mathfrak h\) is the common color centralizer of \(B_1,B_2\), and the Jacobi identity shows that it also centralizes \(C\).

Thus \(\mathfrak h\) reduces all operators in (7), contributes zero to that expression, and can be omitted from the following calculation. On \(\mathfrak h^\perp\), choose an orthonormal eigenbasis

\[
\mathcal I e_a=\omega_a^2 e_a,
\qquad \omega_a>0,
\qquad
\mathcal K_{ab}=\langle e_a,\mathcal K e_b\rangle.
\tag{10}
\]

There is no uniform lower bound on the positive \(\omega_a\). If zero-frequency indices are included in a displayed sum, all their numerator entries vanish by (9), and their summands are defined to be zero.

## Resolvent identity

For a positive matrix \(X\), spectral calculus gives

\[
\sqrt X=\frac1\pi\int_0^\infty
t^{-1/2}X(X+t)^{-1}\,dt.
\tag{11}
\]

Apply (11) to the three terms in (7). Their identity terms cancel, leaving

\[
\begin{aligned}
\mathcal J
=\frac1{2\pi}\int_0^\infty t^{1/2}
\operatorname{Tr}\bigl[
&(\mathcal I+\mathcal K+t)^{-1}
+(\mathcal I-\mathcal K+t)^{-1}\\
&-2(\mathcal I+t)^{-1}\bigr]\,dt.
\end{aligned}
\tag{12}
\]

Put

\[
R_t=\mathcal I+t,
\qquad
S_t=R_t^{-1/2}\mathcal K R_t^{-1/2}.
\tag{13}
\]

For every \(t>0\), positivity of \(\mathcal I\pm\mathcal K\) gives \(-1\prec S_t\prec1\). The inverse average in (12) therefore has the exact form

\[
\begin{aligned}
&\frac12\bigl[(R_t+\mathcal K)^{-1}
+(R_t-\mathcal K)^{-1}\bigr]-R_t^{-1}\\
&\qquad=R_t^{-1/2}
\left[(1-S_t^2)^{-1}-1\right]R_t^{-1/2}\\
&\qquad=R_t^{-1/2}S_t^2(1-S_t^2)^{-1}R_t^{-1/2}.
\end{aligned}
\tag{14}
\]

Since \(S_t\) is self-adjoint and its spectrum lies in \((-1,1)\),

\[
S_t^2(1-S_t^2)^{-1}\succeq S_t^2.
\tag{15}
\]

Combining (12)–(15), and using cyclicity only within the trace, proves

\[
\boxed{
\mathcal J
\ge\frac1\pi\int_0^\infty t^{1/2}
\operatorname{Tr}
\left(R_t^{-2}\mathcal K R_t^{-1}\mathcal K\right)\,dt.
}
\tag{16}
\]

The integrand is nonnegative: it is \(\operatorname{Tr}(R_t^{-1}S_t^2)\). No commutation of \(\mathcal I\) with \(\mathcal K\) was used.

## Frequency profile

In the eigenbasis (10), the last trace is

\[
\operatorname{Tr}
\left(R_t^{-2}\mathcal K R_t^{-1}\mathcal K\right)
=\sum_{a,b}
\frac{|\mathcal K_{ab}|^2}
{(t+\omega_a^2)^2(t+\omega_b^2)}.
\tag{17}
\]

For \(x,y>0\), the scalar integral and its differentiated form are

\[
\begin{aligned}
\int_0^\infty\frac{t^{1/2}}{(t+x^2)(t+y^2)}\,dt
&=\frac\pi{x+y},\\
\int_0^\infty\frac{t^{1/2}}{(t+x^2)^2(t+y^2)}\,dt
&=\frac\pi{2x(x+y)^2}.
\end{aligned}
\tag{18}
\]

The second follows by differentiating the first with respect to \(x^2\). Since \(|\mathcal K_{ab}|^2=|\mathcal K_{ba}|^2\), averaging the second expression under \(a\leftrightarrow b\) yields

\[
\frac12\left[
\frac1{2\omega_a(\omega_a+\omega_b)^2}
+\frac1{2\omega_b(\omega_a+\omega_b)^2}
\right]
=\frac1{4\omega_a\omega_b(\omega_a+\omega_b)}.
\tag{19}
\]

Equations (8), (16)–(19) prove the profile bound

\[
\boxed{
\begin{aligned}
\mathcal J(\mathcal I,\mathcal K)
&\ge\frac14\sum_{a,b}
\frac{|\mathcal K_{ab}|^2}
{\omega_a\omega_b(\omega_a+\omega_b)},\\
E_{\rm vac}(B)
&\ge\mathcal V_{\rm prof}(B)
:=\sum_{a,b}
\frac{|\mathcal K_{ab}|^2}
{\omega_a\omega_b(\omega_a+\omega_b)}.
\end{aligned}
}
\tag{20}
\]

The sum is independent of the eigenbasis chosen inside a degenerate inertia eigenspace. It is homogeneous of degree one under \(B\mapsto sB\), \(s>0\): its numerator has degree four and its denominator degree three. It is strictly positive for a noncommuting pair. Indeed, vanishing of all entries of \(\mathcal K\) means that \(C\) is central; its trace is zero, so \(C=0\).

The denominator in (20) retains a small frequency whenever the curvature couples that mode to a large-frequency mode. Replacing both frequencies by their maximum loses this information. The proof itself never makes that replacement.

## Displacement profile

For a two-matrix center, the displacement penalty also has an exact expression in the color inertia. Define

\[
g_\tau(u)=u^{-1/2}\tanh(\tau\sqrt u/2),
\qquad g_\tau(0)=\tau/2.
\tag{21}
\]

The inactive fluctuations contribute nonnegative independent quadratic forms and can be set to zero in the infimum. The singular-value identity following from (4) is

\[
(\Lambda^*\Lambda)^{1/2}
\tanh\!\left(\frac\tau2(\Lambda^*\Lambda)^{1/2}\right)
=\Lambda^*g_\tau(\mathcal I)\Lambda.
\tag{22}
\]

Since \(\Lambda(B_1/2,B_2/2)=C\), the full penalty is therefore

\[
\boxed{
\mathcal P_{\tau,L}(B)
=\inf_{\substack{\|Y_1\|_{\rm op}\le L\\
\|Y_2\|_{\rm op}\le L}}
\left\langle C+\Lambda Y,
g_\tau(\mathcal I)(C+\Lambda Y)\right\rangle.
}
\tag{23}
\]

The infimum is over traceless Hermitian fluctuations, as in the original local comparison. Both \(C\) and \(\Lambda Y\) are orthogonal to \(\ker\mathcal I\). Equation (23) uses the inertia at the original center \(B\); it does not replace it by the inertia of \(B+Y\).

Thus the two retained contributions measure different profiles: (20) measures adjoint-curvature matrix elements between inertia modes, while (23) measures the best allowed affine curvature in the one-mode weight \(g_\tau(\mathcal I)\).

## Local heat consequence

Let \(H_B^{\Omega,D}\) be the original nonlinear BFSS operator translated to the center \(B\), on a fluctuation domain with \(\max_I\|Y_I\|_{\rm op}<L\). Keep the original ambient kinetic coefficient \(1/(2N)\), with \(n\le N\). The full fermion trace satisfies the sharper version of the affine vacuum estimate,

\[
\operatorname{Tr}_{\rm F}e^{-\tau F(B)}
\le2^{8(n^2-1)}e^{\tau E_{\rm B}-\tau E_{\rm vac}}.
\tag{24}
\]

Using (24) in the retained-Mehler-Gaussian argument gives, for \(\tau=b/2\),

\[
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-bH_B^{\Omega,D}}
\le{}&C(n^2-1)+72bNnL^4
+\frac{9NnL^2}{\mathrm e\,b}\\
&-\tau E_{\rm vac}(B)
-\frac N2\mathcal P_{\tau,L}(B)\\
\le{}&C(n^2-1)+72bNnL^4
+\frac{9NnL^2}{\mathrm e\,b}\\
&-\tau\mathcal V_{\rm prof}(B)
-\frac N2\mathcal P_{\tau,L}(B).
\end{aligned}
}
\tag{25}
\]

The full \(2^{8(n^2-1)}\)-dimensional fermion module is used once in (24). Bosonic zero modes retain the bounded-domain heat factor already present in the Mehler proof. Neither a singlet factorization nor deletion of a fermionic charge sector enters (25). Any later physical chart or auxiliary-module comparison must still use its actual isometric domain inclusion and joint gauge constraint.

## Limit

Equation (20) supplies a nonnegative spectral-profile contribution to the local cover weight. It does not bound that weight solely by the unweighted curvature size, nor does it prove an entropy estimate for a global cover. Strong amplitude imbalance can place a tuple inside a fixed operator-width commuting tube while its unweighted commutator is large; retaining the Jensen gap does not turn that curvature alone into a uniform coercive coordinate.

The unresolved geometric question is whether the combination in (25), after accounting for a bounded commuting tube, controls a useful robust residual or its covering entropy. No comparison with an unweighted quantity such as \(\inf_{\|\Delta_I\|_{\rm op}\le aL}\|[B_1+\Delta_1,B_2+\Delta_2]\|_{\rm HS}^2/n\) is asserted here.
