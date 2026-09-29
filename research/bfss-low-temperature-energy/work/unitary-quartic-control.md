# Unitary quartic control

This note proves a rank-uniform quadratic bound on the quartic-energy increment under a unitary momentum dressing. The estimate holds for any initial fermion density, and therefore for the complete fermion-singlet mixture. It uses the already reviewed fundamental and bilinear color insertion estimates, with unitary interleaving operators.

The complete derivative calculation and constants passed an [independent audit](unitary-momentum-review.md). The [full trial theorem](unitary-momentum-trial.md) combines this estimate with the kinetic, regulator, Yukawa, and entropy terms.

The conventions are those of the [complete problem](../input/problem.md). Write \(d=N^2-1\), \([t^a,t^b]=if^{abc}t^c\), and

\[
F(P)=\sum_{I,a}p_I^aB_{Ia},\qquad
\alpha=\frac{\tau}{N\omega},\qquad
U_\tau(P)=e^{i\alpha F(P)},\qquad \omega>0.
\tag{1}
\]

In momentum representation, \(X_I^a=i\partial_{p_I^a}\). The normalized scalar Gaussian is

\[
\widehat\phi_\omega(P)=
(\pi N\omega)^{-9d/4}
\exp\left(-\frac{|P|^2}{2N\omega}\right),
\qquad
\mathbb E_\omega p_I^ap_J^b
=\frac{N\omega}{2}\delta_{IJ}\delta_{ab}.
\tag{2}
\]

For a unit fermion vector \(\chi\), let
\(\Psi_{\tau,\chi}(P)=\widehat\phi_\omega(P)U_\tau(P)\chi\).
For a positive unit-trace fermion density \(\rho_*\), average the corresponding rank-one states against its spectral resolution, and denote the resulting density by \(\rho_\tau\). Pointwise unitarity makes this map from the initial fermion space an isometry. If \(\rho_*\) is supported on fermion singlets, the full density is supported on gauge singlets.

**Theorem.** For every \(N\ge2\), \(\omega>0\), real \(\tau\), and initial positive unit-trace fermion density,

\[
\boxed{
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9d}{\omega^2}\right|
\le
(28800+3600\sqrt2)\frac{d\tau^2}{\omega^3}
+1440000\frac{d\tau^4}{\omega^4}.}
\tag{3}
\]

In particular, on \(|\tau|\le\sqrt\omega/10\),

\[
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9d}{\omega^2}\right|
\le 48300\,\frac{d\tau^2}{\omega^3}.
\tag{4}
\]

The constants are loose, but the interval and the coefficient are independent of rank.

## Color input

Put \(b=10(N-1)\). The [fundamental insertion estimate](quartic-tilt-bound.md#fundamental-insertion) gives

\[
D_I=\sum_a t^a\otimes B_{Ia},\qquad
\|D_I\|,\ \|D_I^{\mathsf T}\|\le b.
\tag{5}
\]

The transpose in (5) acts on the fundamental color factor only. Its norm bound is proved by the antifundamental representation; a general partial-transpose norm claim is not needed.

For a real color vector \(p\), define
\[
K_c(p,J)=\sum_{a,b}f^{abc}p_a B_{Jb}.
\]
Writing \(P=\sum_ap_at^a\), the identity
\(i\sum_ct^c\otimes K_c=[P,D_J]\) gives

\[
\boxed{
\left\|\sum_cK_c(p,J)^*K_c(p,J)\right\|^{1/2}
\le2b|p|.}
\tag{6}
\]

For completeness, the squared norm of the operator-valued color entries of \(D_JP\), applied to any unit fermion vector, is bounded by \(b^2\|P\|_{\rm HS}^2\). Apply (5) to each column of \(P\) tensored with that vector. For \(PD_J\), transpose its color entries and use \(D_J^{\mathsf T}P^{\mathsf T}\) and the second bound in (5). The triangle inequality gives (6).

For an arbitrary bounded fermion operator \(M\), define

\[
C_c^{IJ}(M)=\sum_{a,b}f^{abc}B_{Ia}M B_{Jb}.
\]

The [bilinear insertion estimate](quartic-tilt-bound.md#bilinear-insertion) is

\[
\boxed{
\left\|\sum_cC_c^{IJ}(M)^*C_c^{IJ}(M)\right\|^{1/2}
\le2\sqrt N\,b^2\|M\|.}
\tag{7}
\]

All operators inserted below have norm one.

## Differential expansion

Fix an ordered pair \(I\ne J\) and put

\[
q_c(X)=\sum_{a,b}f^{abc}X_I^aX_J^b.
\]

The quartic form is

\[
\langle V_B\rangle
=\frac N4\sum_{I\ne J}\sum_c\|q_c(X)\Psi\|^2.
\tag{8}
\]

Since the two spatial indices differ, differentiating the Gaussian twice gives

\[
q_c(X)(\widehat\phi_\omega U_\tau\chi)
=\widehat\phi_\omega
(A_{0,c}+A_{1,c}+A_{2,c})\chi,
\tag{9}
\]

where

\[
\begin{aligned}
A_{0,c}
&=-\frac1{N^2\omega^2}
\sum_{a,b}f^{abc}p_I^ap_J^b U_\tau,\\
A_{1,c}
&=\frac1{N\omega}\sum_{a,b}f^{abc}
\left(p_I^a\partial_{p_J^b}U_\tau
+p_J^b\partial_{p_I^a}U_\tau\right),\\
A_{2,c}
&=-\sum_{a,b}f^{abc}
\partial_{p_I^a}\partial_{p_J^b}U_\tau.
\end{aligned}
\tag{10}
\]

The zeroth piece has the same norm as at \(\tau=0\), by unitarity. More importantly,

\[
\boxed{
\operatorname{Re}\sum_c
\langle A_{0,c}\chi,A_{1,c}\chi\rangle=0}
\quad\text{pointwise in }P.
\tag{11}
\]

Indeed, each \(A_{0,c}\) is a real scalar times \(U_\tau\), while every \(U_\tau^*\partial_jU_\tau\) is anti-Hermitian. The coefficients of all derivatives in \(A_{1,c}\) are real. Equation (11) does not require a singlet or a tracial initial density.

## Derivative bound

For a tuple of fermion operators \(\mathcal A_c\), use its column norm

\[
\|\mathcal A\|_{\rm col}
=\left\|\sum_c\mathcal A_c^*\mathcal A_c\right\|^{1/2}.
\]

Multiplication of every component by the same unitary on either side preserves this norm. Minkowski's inequality therefore applies to unitary Duhamel integrals without a rank-dependent exponential factor.

For \(U_s=e^{is\alpha F(P)}\),

\[
\partial_jU_\tau
=i\alpha\int_0^1 U_{1-s}B_jU_s\,ds.
\tag{12}
\]

Using (6) for each term of \(A_1\), followed by
\((x+y)^2\le2x^2+2y^2\), gives

\[
\begin{aligned}
\|A_1\|_{\rm col}
&\le\frac{2|\alpha|b}{N\omega}
\bigl(|p_I|+|p_J|\bigr),\\
\mathbb E_\omega\sum_c\|A_{1,c}\chi\|^2
&\le\frac{8\tau^2b^2d}{N^3\omega^3}.
\end{aligned}
\tag{13}
\]

The last step uses
\(\mathbb E_\omega(|p_I|^2+|p_J|^2)=N\omega d\).

The second derivative has two time-ordered words:

\[
\begin{aligned}
\partial_j\partial_kU_\tau
=-\alpha^2\int_{\substack{r,s\ge0\\r+s\le1}}
\bigl(&U_{1-r-s}B_jU_sB_kU_r\\
&+U_{1-r-s}B_kU_sB_jU_r\bigr)\,dr\,ds.
\end{aligned}
\tag{14}
\]

Each triangle has area \(1/2\), so the two words have total integration weight one. After contracting with \(f^{abc}\), each word is an outer unitary multiple of (7), with \(M=U_s\). For the reversed word, exchange \(a,b\) and \(I,J\); its sign has no effect on the norm. Hence

\[
\begin{aligned}
\|A_2\|_{\rm col}
&\le2\alpha^2\sqrt N\,b^2,\\
\sum_c\|A_{2,c}\chi\|^2
&\le\frac{4\tau^4b^4}{N^3\omega^4}.
\end{aligned}
\tag{15}
\]

The second bound is pointwise in \(P\).

Finally the independent Gaussian covariances and
\(\sum_{a,b,c}(f^{abc})^2=2Nd\) give the exact zeroth-piece expectation

\[
\mathbb E_\omega\sum_c\|A_{0,c}\chi\|^2
=\frac{d}{2N\omega^2}.
\tag{16}
\]

## Quartic estimate

Expanding (9), using (11), and applying
\(\|A_1+A_2\|^2\le2\|A_1\|^2+2\|A_2\|^2\), one finds for each ordered pair

\[
\begin{aligned}
\left|
\mathbb E_\omega\sum_c
\|(A_{0,c}+A_{1,c}+A_{2,c})\chi\|^2
-\frac{d}{2N\omega^2}
\right|
\le{}&
\frac{16\tau^2b^2d}{N^3\omega^3}
+\frac{8\tau^4b^4}{N^3\omega^4}\\
&+\frac{2\sqrt2\,\tau^2b^2\sqrt d}{N^2\omega^3}.
\end{aligned}
\tag{17}
\]

The last term is twice the product of the square roots of (15) and (16). There are \(72\) ordered unequal pairs. Multiplying (17) by \(72N/4=18N\) gives

\[
\left|\langle V_B\rangle-\frac{9d}{\omega^2}\right|
\le
\frac{288\tau^2b^2d}{N^2\omega^3}
+\frac{144\tau^4b^4}{N^2\omega^4}
+\frac{36\sqrt2\,\tau^2b^2\sqrt d}{N\omega^3}.
\tag{18}
\]

Insert \(b=10(N-1)\) and use

\[
\frac{(N-1)^2}{N^2}\le1,\qquad
\frac{(N-1)^4}{N^2}\le d,\qquad
\frac{(N-1)^2\sqrt d}{N}\le d
\]

to obtain (3). The proof was uniform in the unit vector \(\chi\), so averaging proves it for every initial density \(\rho_*\). On the interval in (4), the coefficient is at most
\(28800+3600\sqrt2+14400<48300\).

The same expansion also gives the slightly stronger lower estimate
\[
\langle V_B\rangle-\frac{9d}{\omega^2}
\ge-3600\sqrt2\,\frac{d\tau^2}{\omega^3},
\]
because the squared norm of \(A_1+A_2\) is nonnegative.

## Scope

At fixed rank all derivatives of the unitary in (1) are bounded by finite products of the fixed \(B_{Ia}\), so the Gaussian-dressed vectors lie in the required form domain. The proof does not replace the singlet trace by a full fermion trace, assume that the density commutes with \(F(P)\), or normalize by a potentially small Gram determinant.

Equation (3) supplies the quartic estimate for the entropy-preserving momentum-dressed family. Its kinetic, regulator, Yukawa, and entropy statements can be combined separately with this estimate; no thermal limit or low-temperature exponent is inferred here.
