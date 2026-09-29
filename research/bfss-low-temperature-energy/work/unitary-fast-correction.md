# Unitary fast correction

A pointwise fermion rotation realizes the first two-block fast correction without a rank-dependent normalization loss. Its kinetic and Yukawa remainders admit an operator bound of order \(N^2/r^5\), while its leading energy gain is of order \(N^2/r^2\). This supplies a correlated fast state with uniform control in rank. The operator in this note is the frozen flat normal-fiber Hamiltonian; its negative corrected energy is not a physical BFSS vacuum-energy bound.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [first-correction calculation](fast-first-correction.md) were read. The latter supplies the exact two-block coefficient identities and explains why an additive first correction fails in the rank-first limit. The full coefficient-square bound used below is the reviewed [fermion estimate](normal-fiber-completion.md#complete-fermion-comparison). The complete source passed an [independent review](unitary-fast-correction-review.md).

## Statement

Use the two-block notation \(N=n_1+n_2\), \(h=n_1n_2\), \(d=N^2-1\), and center distance \(r>0\). The real normal boson space has dimension \(16h\), all oscillator frequencies equal \(r\), and normalized Gaussian \(\phi_r\). Let \(\Omega_F\) be the cross fermion sea, retaining the complete slow fermion space \(\mathcal H_{\mathrm s}\). Put

\[
J\chi=\phi_r\,(\Omega_F\otimes\chi),
\qquad
H_{\mathrm{fr}}=H_0+F_1(Y)+V_4(Y),
\qquad
F_1(Y)=\sum_jY_jB_j.
\tag{1}
\]

Here \(H_0\) includes the canceled oscillator and center-fermion zero-point terms, as in the first-correction note. Write \(F_0\) for the unshifted center fermion Hamiltonian and define

\[
S(Y)=-\frac{[F_0,F_1(Y)]}{2r^2},
\qquad
(\mathcal J\chi)(Y)=\phi_r(Y)e^{S(Y)}(\Omega_F\otimes\chi).
\tag{2}
\]

**Theorem.** The map \(\mathcal J\) is an exact isometry, its vectors belong to the frozen Hamiltonian form domain, and its form compression satisfies

\[
\boxed{
\left\|
\mathcal J^*H_{\mathrm{fr}}\mathcal J
+\frac{9h}{r^2}1_{\mathcal H_{\mathrm s}}
\right\|
\le\frac{2\cdot10^9\,d}{r^5}.
}
\tag{3}
\]

The constant is numerical and independent of both block ranks and \(r\). The compression is understood as a quadratic-form compression. The estimate holds for every slow fermion label, not only a Gaussian slow state. The dressing is stabilizer equivariant, so it preserves the required residual symmetry of any chosen slow-label subspace.

In particular, for fixed fractions \(n_1/N\to f\in(0,1)\), the dressed frozen energy differs from \(-9f(1-f)/r^2\) by at most \(2\cdot10^9/r^5\) after division by \(N^2\). This is a finite nonperturbative remainder statement for the exponential at parameter one.

## One-particle realization

Set \(c=\sqrt2\psi\), so \(\{c_u,c_v\}=2\delta_{uv}\), and write

\[
q(k)=\frac14c^{\mathsf T}kc,
\qquad
F_0=q(k_0),\quad F_1(Y)=q(k_Y).
\tag{4}
\]

The physical one-particle matrices are Hermitian and skew under transpose. For quadratic Clifford operators,

\[
[q(k),q(l)]=q([k,l]),
\qquad
\|q(k)\|\le\frac14\operatorname{Tr}|k|
\le4d\,\|k\|
\tag{5}
\]

when \(k\) is Hermitian or anti-Hermitian; the second case follows by multiplication by \(i\). The one-particle dimension is \(16d\).

The two-block color grading makes \(k_Y\) exchange the slow and fast color spaces. The matrix \(k_0\) vanishes on the slow space and has eigenvalues \(+r,-r\) on the fast space. Hence

\[
\operatorname{ad}_{k_0}^2k_Y=r^2k_Y,
\qquad
\|k_0\|=r,
\qquad
\|k_Y\|\le18a(Y),
\quad
a(Y)=\max_I\|Y_I\|_{\mathrm{op}}.
\tag{6}
\]

The last bound follows from \(\|[Y_I,\cdot]\|\le2\|Y_I\|_{\mathrm{op}}\) and the nine gamma matrices. Thus \(S=q(s)\), where

\[
s=-\frac{[k_0,k_Y]}{2r^2},
\qquad
s^\dagger=-s,\quad s^{\mathsf T}=-s,
\qquad
\sigma:=\|s\|\le\frac{18a(Y)}r.
\tag{7}
\]

The matrix \(s\) is real antisymmetric, so \(e^S\) is a fermion unitary. It need not be close to the identity on the Fock space.

The exact input identities are

\[
\begin{aligned}
[F_0,S]&=-\frac12F_1,\\
SJ&=-H_0^{-1}F_1J=-\frac1{2r}F_1J,\\
J^*F_1^2J&=\frac{32h}{r}\,1,\\
P_F\sum_jB_j^2P_F&=64Nh\,P_F,
\qquad
J^*V_4J=\frac{7h}{r^2}\,1.
\end{aligned}
\tag{8}
\]

Here \(P_F\) is the fast sea projection tensored with the identity on slow fermions. The [complete first-correction proof](fast-first-correction.md#exact-yukawa-coefficient) derives (8), retaining arbitrary slow fermion states.

## Quadratic-family commutator

For a finite family of operators \(A_j\), define

\[
\|(A_j)_j\|_{\mathrm c}
=\left\|\sum_jA_j^\dagger A_j\right\|^{1/2}.
\]

If every \(A_j\) is quadratic in the Majoranas and \(S=q(s)\) with \(s\) real antisymmetric, then

\[
\boxed{
\|([S,A_j])_j\|_{\mathrm c}
\le4\|s\|\,\|(A_j)_j\|_{\mathrm c}.
}
\tag{9}
\]

This estimate depends on the one-particle norm, not the extensive norm of \(S\) on the Fock space.

To prove it, take the odd piecewise linear function

\[
f(x)=
\begin{cases}
x,&|x|\le1,\\
\operatorname{sgn}(x)(2-|x|),&1\le|x|\le2,\\
0,&|x|\ge2.
\end{cases}
\]

With \(\widehat f(t)=(2\pi)^{-1}\int f(x)e^{-itx}\,dx\),

\[
\|f\|_2^2=\frac43,\qquad
\|f'\|_2^2=4,\qquad
\|\widehat f\|_1
\le\sqrt{\frac{\|f\|_2^2+\|f'\|_2^2}{2}}
=\sqrt{\frac83}.
\tag{10}
\]

For \(\sigma>0\), put \(f_\sigma(x)=2\sigma f(x/(2\sigma))\). It equals \(x\) on \([-2\sigma,2\sigma]\), and

\[
\|\widehat f_\sigma\|_1
=2\sigma\|\widehat f\|_1<4\sigma.
\]

The quadratic Clifford space is invariant under \(\operatorname{ad}_S\). By (5), its spectrum is inherited from \(\operatorname{ad}_s\), whose imaginary eigenvalues lie in \(i[-2\sigma,2\sigma]\). Functional calculus on this finite-dimensional invariant space therefore gives

\[
[S,A_j]
=i\int_{\mathbb R}\widehat f_\sigma(t)
e^{tS}A_je^{-tS}\,dt.
\tag{11}
\]

Common unitary conjugation preserves the family norm. Minkowski's inequality proves (9); \(\sigma=0\) is immediate. No claim is made about the much larger spectrum of \(\operatorname{ad}_S\) on arbitrary Fock-space operators. Iteration applies to nested commutators because they remain quadratic.

## Gaussian moment

The complete real boson covariance is \((2Nr)^{-1}1\). For any complex unit vector \(v\), the scalar \(v^\dagger Y_Iv\) therefore has variance at most \(1/(2Nr)\). A \(1/4\)-net of the complex unit sphere, with at most \(9^{2N}\) points, gives

\[
\mathbb P\{a(Y)>u\}
\le18\exp\left[N\left(2\log9-\frac{ru^2}{4}\right)\right].
\tag{12}
\]

Set \(z=\sqrt r\,a(Y)\) and \(z_0^2=16\log9\). For \(z\ge z_0\), the right side is at most \(18e^{-z^2/4}\), since \(N\ge2\). Integrating this tail proves the convenient numerical bounds

\[
\boxed{\mathbb Ea^2\le\frac{36}{r},
\qquad
\mathbb Ea^4\le\frac{1300}{r^2}.}
\tag{13}
\]

For example, the second moment of \(z\) is at most \(16\log9+72/9^4<36\). Its fourth moment is at most \((16\log9)^2+576(4\log9+1)/9^4<1300\). These bounds require no smallness assumption on \(S\).

## Kinetic remainder

Put \(S_j=\partial_jS\). The first identity in (6) holds separately for every coefficient \(B_j\). If \(U_0=e^{i\pi F_0/(2r)}\), then

\[
S_j=\frac{i}{2r}U_0B_jU_0^*.
\]

The full coefficient-square estimate \(\sum_jB_j^2\le240Nd\,1\), obtained by orthogonal restriction of the complete Yukawa family, gives

\[
R_0^2:=\left\|\sum_jS_j^\dagger S_j\right\|
\le\frac{60Nd}{r^2}.
\tag{14}
\]

The Gaussian amplitude is real and the logarithmic derivative of a unitary is anti-Hermitian. Consequently the kinetic cross term with \(\partial_j\phi_r\) has zero real part, and the kinetic increment is exactly

\[
\Delta T=\frac1{2N}\mathbb E
\sum_j\|K_j(Y)(\Omega_F\otimes\chi)\|^2,
\qquad
K_j(Y)=e^{-S}\partial_je^S
=\int_0^1e^{-tS}S_je^{tS}\,dt.
\tag{15}
\]

To control it, replace \(S\) by \(\lambda S\) inside this last conjugation integral, while leaving the coefficient \(S_j\) fixed, and call the resulting family \(K_j(\lambda)\). Equation (9), the unitary invariance of the family norm, and the integrals of \(t,t^2\) give

\[
\|(K_j(\lambda))_j\|_{\mathrm c}\le R_0,\qquad
\|(K_j'(\lambda))_j\|_{\mathrm c}\le2\sigma R_0,\qquad
\|(K_j''(\lambda))_j\|_{\mathrm c}\le\frac{16}{3}\sigma^2R_0.
\tag{16}
\]

For any normalized constant fermion vector \(\xi=\Omega_F\otimes\chi\), let \(g(\lambda,Y)=\sum_j\|K_j(\lambda,Y)\xi\|^2\). Then

\[
|\partial_\lambda^2g|
\le\frac{56}{3}\sigma^2R_0^2.
\]

Its first derivative at zero is odd in \(Y\) and averages to zero. Taylor's integral remainder, (7), and (13) therefore imply

\[
\left|\Delta T-\frac1{2N}
\sum_j\|S_j\xi\|^2\right|
\le\frac{3\,265\,920\,d}{r^5}.
\tag{17}
\]

Finally, (8) and \(S_jP_F=-B_jP_F/(2r)\) give

\[
\frac1{2N}\sum_j\|S_j\xi\|^2=\frac{8h}{r^2}.
\tag{18}
\]

Equations (17)–(18) hold uniformly over every normalized slow fermion label.

## Fermion remainder

Expand \(e^{-S}F_0e^S\) through the third commutator and \(e^{-S}F_1e^S\) through the second. Unitary integral remainders, applied first to the one-particle matrices and then using (5), bound the discarded terms by

\[
\frac83d\,r\sigma^4+\frac{16}{3}d\,\|k_Y\|\sigma^3
\le\frac{8d\,\|k_Y\|^4}{r^3}.
\tag{19}
\]

All first and third total degrees in \(Y\) have zero Gaussian expectation. The surviving change of the fermion energy is

\[
\frac12\mathbb E\langle[[F_0,S],S]\rangle
+\mathbb E\langle[F_1,S]\rangle
=\frac34\mathbb E\langle[F_1,S]\rangle
=-\frac{24h}{r^2}.
\tag{20}
\]

For the last equality, \(SP_F=-F_1P_F/(2r)\) gives \(\langle[F_1,S]\rangle=-\langle F_1^2\rangle/r\), and (8) supplies its Gaussian average. Equivalently, the center-fermion energy rises by \(8h/r^2\), while the linear Yukawa expectation contributes \(-32h/r^2\).

Combining (6), (13), and (19), the absolute error in (20) is at most

\[
\frac{8\cdot18^4\cdot1300\,d}{r^5}
=\frac{1\,091\,750\,400\,d}{r^5}.
\tag{21}
\]

Every scalar multiplication expectation is exactly unchanged by \(e^S\). This includes the oscillator potential and the complete quartic \(V_4\); there is no additional quartic remainder.

## Completion and scope

The Gaussian bosonic zero point cancels the original center-fermion vacuum energy. The remaining leading terms are

\[
\frac{7h}{r^2}
+\frac{8h}{r^2}
-\frac{24h}{r^2}
=-\frac{9h}{r^2}.
\tag{22}
\]

The sum of (17) and (21) is \(1\,095\,016\,320\,d/r^5<2\cdot10^9d/r^5\), proving (3) as a two-sided quadratic-form estimate and hence in compression operator norm.

Pointwise unitarity makes \(\mathcal J^*\mathcal J=1\) exactly and leaves the complete scalar probability density unchanged. At fixed rank, all derivatives of \(e^{S(Y)}\) are bounded by finite products of the fixed matrices \(S_j\), through unitary Duhamel formulas. Multiplication by the Gaussian therefore gives Schwartz vectors in the frozen coordinates. Smooth compact cutoffs approximate them in the frozen form domain.

The reference sea is stabilizer fixed, and \(S(hYh^{-1})=\mathcal U_F(h)S(Y)\mathcal U_F(h)^{-1}\). Thus the map is an intertwiner for the residual block group and preserves every invariant slow-label subspace. A common scalar cutoff also preserves the exact isometry after one scalar normalization. For the large-\(r\) tube cutoff of the cloud construction, (12) gives exponentially small discarded mass at fixed \(r\) and large rank. Polynomial moment estimates and the bounded unitary derivatives control the corresponding frozen-form cutoff error.

The result overcomes the additive rank-normalization obstruction by a controlled exponential, but it does not identify the full physical Born–Oppenheimer operator. Internal bosonic motion, the gauge-orbit kinetic energy, and the derivatives of conditional fast vacua enter at the same static order. The negative frozen coefficient in (22) cannot be inserted into the positive physical Hamiltonian while omitting those terms. No improved regulated vacuum exponent, low-energy entropy exponent, or ordered thermal limit is established here.
