# Unitary momentum review

The complete proofs in [unitary quartic control](unitary-quartic-control.md) and [unitary momentum trial](unitary-momentum-trial.md) pass independent review. The main construction preserves the entire fermion-singlet entropy and gives the stated strict energy improvement at a fixed parameter independent of rank. For every fixed initial positive unit-trace fermion density, its normalized quartic estimate is

\[
\boxed{
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9d}{\omega^2}\right|
\le(28800+3600\sqrt2)\frac{d\tau^2}{\omega^3}
+1440000\frac{d\tau^4}{\omega^4},
\qquad d=N^2-1.
}
\tag{1}
\]

The estimate holds for all \(N\ge2\), \(\omega>0\), and real \(\tau\). The short-interval constant 48300 and the stronger lower bound also check. The initially missing plus sign in the source's theorem display was a typographical defect and was corrected by its author during review.

The current [entry](../ENTRY.md), [complete problem](../input/problem.md), and both complete source notes were read. This audit uses the independently reviewed fundamental and bilinear estimates from [quartic tilt review](quartic-tilt-review.md). The exact susceptibility derivation supplied by the author of [mixed Yukawa gain](mixed-yukawa-gain.md) was checked separately below. No further agents were spawned, and no canonical source was edited.

## State and domain

Put \(D=9d\), \(\alpha=\tau/(N\omega)\), and

\[
\widehat\phi_\omega(P)=(\pi N\omega)^{-D/4}
e^{-|P|^2/(2N\omega)},\qquad
U(P)=e^{i\alpha F(P)}.
\]

The probability density \(|\widehat\phi_\omega|^2\) has independent real coordinate variance \(N\omega/2\), exactly as used in the source. Since \(F(P)\) is self-adjoint, \(U(P)\) is unitary for every \(P\) and real \(\tau\). Therefore

\[
\langle\widehat\phi_\omega U\chi,\widehat\phi_\omega U\eta\rangle
=\langle\chi,\eta\rangle
\]

for all fixed fermion vectors \(\chi,\eta\). The construction preserves the initial density's eigenvalues and has no Gram-normalization loss. Gauge covariance of \(F(P)\), combined with the invariant scalar Gaussian, sends initial fermion singlets to full singlet vectors.

At fixed rank, derivatives of \(U(P)\) of every finite order are bounded uniformly in \(P\): the Duhamel formulas contain only fixed \(B_{Ia}\) and unitary factors. Hence \(\widehat\phi_\omega U\chi\) is a finite-dimensional vector-valued Schwartz function in momentum space. Its Fourier transform is Schwartz, so the quartic form and other polynomial Hamiltonian forms are well-defined. The vector \(\chi\) is fixed in momentum, as stipulated by the construction; all momentum dependence of \(U\) is differentiated explicitly.

## Color estimate

Let \(b=10(N-1)\) and \(D_J=\sum_at^a\otimes B_{Ja}\). The reviewed bounds are

\[
\|D_J\|,\ \|D_J^{\mathsf T}\|\le b,
\]

where the second bound comes from the antifundamental representation. For an operator-valued color matrix \(A=(A_{ij})\), write

\[
\mathcal R(A)^2
=\left\|\sum_{i,j}A_{ij}^{\dagger}A_{ij}\right\|
=\left\|\operatorname{Tr}_{\mathbb C^N}A^{\dagger}A\right\|.
\]

For an ordinary matrix \(P\), applying \(D_J\) to each column of \(P\) tensored with a unit fermion vector gives

\[
\mathcal R(D_JP)\le b\|P\|_{\rm HS}.
\]

Partial color transpose preserves this partial-trace quadratic sum, even for noncommuting operator entries. Thus

\[
\mathcal R(PD_J)=\mathcal R(D_J^{\mathsf T}P^{\mathsf T})
\le b\|P\|_{\rm HS}.
\]

For \(P=p_at^a\) and \(K_c(p,J)=f^{abc}p_aB_{Jb}\), direct commutation gives

\[
[P,D_J]=i\sum_ct^c\otimes K_c(p,J).
\]

Color orthonormality and the triangle inequality prove exactly

\[
\left\|\sum_cK_c(p,J)^\dagger K_c(p,J)\right\|^{1/2}
\le2b|p|.
\tag{2}
\]

The second required input is the reviewed arbitrary-interleaving bound

\[
\left\|\sum_c C_c^{IJ}(M)^\dagger C_c^{IJ}(M)\right\|^{1/2}
\le2\sqrt N\,b^2\|M\|,
\qquad
C_c^{IJ}(M)=f^{abc}B_{Ia}MB_{Jb}.
\tag{3}
\]

It applies to any bounded \(M\), including \(M=U_s(P)\) at each momentum point. The operator can depend on every momentum coordinate; the bound is pointwise and requires no independence from the Gaussian variables.

## Differential cancellation

For \(I\ne J\), let \(q_c=f^{abc}X_I^aX_J^b\), with \(X_I^a=i\partial_{p_I^a}\). Differentiating the Gaussian and \(U\) gives

\[
q_c(\widehat\phi_\omega U\chi)
=\widehat\phi_\omega(A_{0,c}+A_{1,c}+A_{2,c})\chi,
\]

where

\[
\begin{aligned}
A_{0,c}
&=-\frac{f^{abc}p_I^ap_J^b}{N^2\omega^2}U,\\
A_{1,c}
&=\frac{f^{abc}}{N\omega}
\left(p_I^a\partial_{p_J^b}U+p_J^b\partial_{p_I^a}U\right),\\
A_{2,c}
&=-f^{abc}\partial_{p_I^a}\partial_{p_J^b}U.
\end{aligned}
\tag{4}
\]

There is no extra Gaussian second-derivative term because the two spatial indices differ. The signs follow from \(i^2=-1\) and \(\partial_j\widehat\phi_\omega=-p_j\widehat\phi_\omega/(N\omega)\).

The coefficient multiplying \(U\) in \(A_{0,c}\) is real. Every derivative in \(A_{1,c}\) also has a real coefficient, and differentiating \(U^\dagger U=1\) gives

\[
(U^\dagger\partial_jU)^\dagger=-U^\dagger\partial_jU.
\]

For every unit \(\chi\), its expectation is purely imaginary. Consequently,

\[
\operatorname{Re}\langle A_{0,c}\chi,A_{1,c}\chi\rangle=0
\]

for each \(c\), pointwise in momentum. Summation, Gaussian averaging, and averaging over any initial density preserve this exact cancellation. It uses no singlet assumption, fermion trace, parity argument, or commutation of the initial density with \(F(P)\).

## Derivative norm

For \(U_s=e^{is\alpha F(P)}\), first differentiation gives

\[
\partial_jU=i\alpha\int_0^1U_{1-s}B_jU_s\,ds.
\tag{5}
\]

At fixed \(P\), the outer factors are common to all color components of each contracted array. Common unitary multiplication on either side preserves its column norm. Therefore Minkowski's inequality and (2), including the harmless sign from exchanging the indices in the second term of \(A_1\), give

\[
\|A_1\|_{\rm col}
\le\frac{2|\alpha|b}{N\omega}(|p_I|+|p_J|).
\]

Using \((x+y)^2\le2(x^2+y^2)\) and
\(\mathbb E(|p_I|^2+|p_J|^2)=N\omega d\) yields

\[
\mathbb E\sum_c\|A_{1,c}\chi\|^2
\le\frac{8\tau^2b^2d}{N^3\omega^3}.
\tag{6}
\]

No Gaussian factorization involving \(U_s(P)\) has been used; the pointwise operator bound removes those factors before the scalar momentum moment is taken.

Second differentiation gives two ordered words,

\[
\partial_j\partial_kU
=-\alpha^2\int_{\substack{r,s\ge0\\r+s\le1}}
\left(U_{1-r-s}B_jU_sB_kU_r
+U_{1-r-s}B_kU_sB_jU_r\right)\,dr\,ds.
\tag{7}
\]

Each triangle has area \(1/2\), so the total integration weight is one. After contraction with \(f^{abc}\), the first word uses (3) with \(M=U_s(P)\). Exchanging \(a,b\) turns the reversed word into \(-C_c^{JI}(U_s(P))\), so it obeys the same estimate. The common outer unitaries do not affect the column norm. Thus

\[
\|A_2\|_{\rm col}\le2\alpha^2\sqrt N\,b^2,
\qquad
\sum_c\|A_{2,c}\chi\|^2
\le\frac{4\tau^4b^4}{N^3\omega^4}.
\tag{8}
\]

The latter estimate is pointwise and uniform in \(\chi\).

Finally, unitarity makes the zeroth term independent of the initial vector's fermion content. The Gaussian moment and color normalization

\[
\sum_{a,b,c}(f^{abc})^2=2Nd
\]

give

\[
\mathbb E\sum_c\|A_{0,c}\chi\|^2
=\frac{1}{N^4\omega^4}
\left(\frac{N\omega}{2}\right)^2(2Nd)
=\frac{d}{2N\omega^2}.
\tag{9}
\]

This also checks the Gaussian and structure-constant factors independently.

## Energy assembly

With the pointwise \(A_0,A_1\) cancellation, the increment for one ordered spatial pair is

\[
\mathbb E\|A_1\chi+A_2\chi\|_{\ell^2(c)}^2
+2\operatorname{Re}\mathbb E
\langle A_0\chi,A_2\chi\rangle_{\ell^2(c)}.
\]

Taking absolute values, bounding the first term by twice each separate squared norm, and applying Cauchy–Schwarz to the second term proves

\[
\begin{aligned}
|\text{increment}|
\le{}&
\frac{16\tau^2b^2d}{N^3\omega^3}
+\frac{8\tau^4b^4}{N^3\omega^4}\\
&+\frac{2\sqrt2\,\tau^2b^2\sqrt d}{N^2\omega^3}.
\end{aligned}
\tag{10}
\]

The coefficient \(2\sqrt2\) is exactly twice the product of the square roots of (8) and (9); it has no extra spatial or color multiplicity.

The physical quartic potential is

\[
V_B=\frac N4\sum_{I\ne J}\sum_c q_c(X)^2.
\]

There are \(9\cdot8=72\) ordered unequal pairs. Multiplication of (10) by \(72N/4=18N\) gives

\[
\left|\langle V_B\rangle-\frac{9d}{\omega^2}\right|
\le
\frac{288\tau^2b^2d}{N^2\omega^3}
+\frac{144\tau^4b^4}{N^2\omega^4}
+\frac{36\sqrt2\,\tau^2b^2\sqrt d}{N\omega^3}.
\tag{11}
\]

In particular, the unperturbed term from (9) is \(18N\cdot d/(2N\omega^2)=9d/\omega^2\), confirming the ordered-pair convention.

For \(N\ge2\),

\[
\frac{(N-1)^2}{N^2}\le1,\qquad
\frac{(N-1)^4}{N^2}\le N^2-1=d.
\]

The second inequality follows from \((N-1)^3\le N^2(N+1)\); it also implies
\((N-1)^2\sqrt d/N\le d\). Substitution of \(b=10(N-1)\) in (11) proves (1), including the three numerical coefficients. The proof is uniform in the initial unit vector, so spectral averaging proves the stated result for any fixed positive initial fermion density.

If \(|\tau|\le\sqrt\omega/10\), the quartic-in-\(\tau\) term is at most \(14400d\tau^2/\omega^3\). The remaining scalar inequality is exact:

\[
28800+3600\sqrt2+14400<48300,
\]

because \(\sqrt2<17/12\). Thus the short-interval estimate has the stated constant without numerical rounding.

For the lower estimate, retain the nonnegative squared norm of \(A_1+A_2\) and bound only the remaining cross term. The same calculation gives

\[
\boxed{
\langle V_B\rangle-\frac{9d}{\omega^2}
\ge-3600\sqrt2\,\frac{d\tau^2}{\omega^3}.
}
\tag{12}
\]

No mathematical gap or missing normalization was found. The momentum dressing is an isometry, and the use of unitary interleaving operators avoids the relative exponential-normalization issue of the earlier nonunitary construction. These quartic estimates alone make no claim about the full thermal limits.

## Exact susceptibility

The main trial uses the complete normalized fermion-singlet projection \(\rho_*=P_s/M_N\). For one real adjoint flavor, let \(Q_r^a=(i/2)f^{abc}\psi_r^b\psi_r^c\); a simultaneous sign change of all gauge generators leaves this calculation unchanged. Expanding its square into Clifford degrees zero, two, and four gives

\[
\sum_a(Q_r^a)^2=\frac{Nd}{4}\,1.
\tag{13}
\]

The scalar term is \(\sum_{a,b,c}(f^{abc})^2/8=Nd/4\). The degree-two coefficient is symmetric in the remaining color indices, so its antisymmetric Clifford part vanishes. The degree-four coefficient is the fully antisymmetrized contraction of two structure constants and vanishes by Jacobi. This is an algebra identity, including when the number \(d\) of real color Majoranas for one flavor is odd.

Real flavor rotations commute with the total gauge generators. Their Clifford implementation therefore preserves the singlet projection. Signed permutations inside \(SO(16)\) suffice to permute any ordered pair of distinct flavors; the extra signs leave each \(Q_r\), which is quadratic in that flavor, unchanged. Hence

\[
\sum_a\operatorname{Tr}(\rho_*Q_r^aQ_s^a)=c
\quad(r\ne s)
\]

has one common value. Since \(\sum_rQ_r^a\) annihilates the singlet support,

\[
0=16\frac{Nd}{4}+16\cdot15\,c,
\qquad c=-\frac{Nd}{60}.
\tag{14}
\]

A real flavor rotation diagonalizes each \(\Gamma^I\), with eight eigenvalues of each sign. The corresponding Yukawa coefficient is a common-sign version of \(\sum_r\epsilon_rQ_r^a\). Since \(\sum_r\epsilon_r=0\),

\[
\sum_{r\ne s}\epsilon_r\epsilon_s=-16.
\]

Equations (13)–(14) give, with no large-rank approximation,

\[
\sum_a\operatorname{Tr}(\rho_*B_{Ia}^2)
=4Nd-16c=\frac{64}{15}Nd,
\qquad
\boxed{S_0=\sum_j\operatorname{Tr}(\rho_*B_j^2)=\frac{192}{5}Nd.}
\tag{15}
\]

The source correctly states this as an expectation for the complete singlet mixture. It does not assert that \(\sum_jB_j^2\) is the corresponding scalar operator on the full fermion space.

## Quadratic commutator

The main proof uses a sharper estimate for a unitary quadratic generator than the complex-conjugation estimate needed in the earlier nonunitary construction. If \(F=q(h)\), then conjugation by \(e^{itF}\) acts on Majoranas through a real orthogonal transformation. Its real skew generator \(K\) has norm \(H=\|h\|\).

For any real linear map \(A\), the homogeneous degree-two Clifford map has completely bounded norm at most \(\|A\|^2\). The real-contraction dilation and auxiliary trace in [quartic transport review](quartic-transport-review.md#general-singlet-increment) prove this statement at every matrix amplification. In particular it applies to arbitrary rectangular arrays of quadratic fermion operators.

For \(H>0\), exterior-square polarization gives the exact derivative identity

\[
\mathcal L_K
=\frac H2\left[
\Lambda^2(1+K/H)-\Lambda^2(1-K/H)
\right].
\]

The quadratic terms cancel in the difference. Because \(K^{\mathsf T}=-K\),

\[
(1\pm K/H)^*(1\pm K/H)=1-K^2/H^2\preceq2\,1.
\]

Each exterior-square map in the difference has completely bounded norm at most two. Therefore

\[
\boxed{\|i[F,\cdot]\|_{{\rm cb},\,\mathrm{degree}\,2}\le2H.}
\tag{16}
\]

The zero-generator case is immediate. No bound on commutation over the entire Clifford algebra is inferred.

Let \(D_j(s)=e^{-is\alpha F}B_je^{is\alpha F}\) and \(R_B^2=\|\sum_jB_j^2\|\le240Nd\). Unitary conjugation preserves both the row and column norms of this array. Iterating (16) on the quadratic subspace gives

\[
\|\partial_\alpha^kD(s)\|_{\rm row},
\ \|\partial_\alpha^kD(s)\|_{\rm col}
\le(2sH)^kR_B,\qquad k=0,1,2,
\tag{17}
\]

at every real \(\alpha\). Thus the use of this estimate in a uniform Taylor remainder is justified.

## Kinetic and regulator identity

The momentum dressing commutes with \(|P|^2/(2N)\), so the exact kinetic expectation stays \(9d\omega/4\). Set

\[
C_j=-iU^\dagger\partial_jU
=\alpha\int_0^1D_j(s)\,ds.
\]

It is Hermitian and obeys \(U^\dagger X_jU=X_j-C_j\). The latter minus sign follows directly from \(X_j=i\partial_j\) and \(U^\dagger\partial_jU=iC_j\). The Gaussian derivative is real, so the cross term between \(i\partial_j\widehat\phi_\omega\) and \(-\widehat\phi_\omega C_j\) has zero real part for every initial vector. Consequently,

\[
\langle M\rangle_{\rho_\tau}-\frac{9dm^2}{4\omega}
=\frac{Nm^2}{2}\mathbb E\sum_j\operatorname{Tr}(\rho_*C_j^2)
\ge0.
\]

Minkowski's inequality for the common-unitary array gives
\(\|\sum_jC_j^2\|\le\alpha^2R_B^2\). Substituting \(R_B^2\le240Nd\) and \(\alpha=\tau/(N\omega)\) yields exactly

\[
\langle M\rangle_{\rho_\tau}-\frac{9dm^2}{4\omega}
\le\frac{120m^2d\tau^2}{\omega^2}.
\tag{18}
\]

## Yukawa sign and remainder

The ordering of the physical Yukawa term remains \(\sum_jX_jB_j\), with \(B_j\) constant in momentum. Its conjugation is \(D_j(1)(X_j-C_j)\). Acting on the scalar Gaussian, the integrand is

\[
-D_j(1)C_j+iD_j(1)\partial_j\log\widehat\phi_\omega.
\]

The derivative of \(D_j(1)=U^\dagger B_jU\) is

\[
\partial_jD_j(1)=i[D_j(1),C_j].
\]

Integrating the second term against the Gaussian square gives

\[
\frac i2\int D_j(1)\,\partial_j|\widehat\phi_\omega|^2
=-\frac i2\mathbb E\,\partial_jD_j(1)
=\frac12\mathbb E[D_j(1),C_j].
\]

Combining with \(-D_j(1)C_j\) leaves the negative anticommutator:

\[
\boxed{
\langle F(X)\rangle_{\rho_\tau}
=-\frac12\mathbb E\sum_j\operatorname{Tr}\rho_*\{D_j(1),C_j\}
=-\alpha\int_0^1\mathbb E\,g_s(\alpha,P)\,ds,
}
\tag{19}
\]

where \(g_s=\sum_j\operatorname{Re}\operatorname{Tr}(\rho_*D_j(1)D_j(s))\). Neither this integration nor the identity requires \(\rho_*\) to commute with \(F(P)\).

Differentiate \(g_s\) twice. The three product-rule terms involve \(D(1)''D(s)\), \(2D(1)'D(s)'\), and \(D(1)D(s)''\). Equation (17), operator row-column Cauchy–Schwarz, and positivity and unit trace of \(\rho_*\) bound their sum by

\[
|g_s''(\alpha,P)|
\le(4+8s+4s^2)H(P)^2R_B^2
=4(1+s)^2H(P)^2R_B^2.
\tag{20}
\]

At zero, \(g_s=S_0\), and \(g_s'\) is linear in the centered Gaussian momentum, so its expectation vanishes. Taylor's theorem has coefficient \(1/2\) in its second-derivative bound, while \(\int_0^1(1+s)^2\,ds=7/3\). Thus

\[
\left|\langle F\rangle_{\rho_\tau}+\alpha S_0\right|
\le\frac{14}{3}|\alpha|^3R_B^2\,\mathbb EH(P)^2.
\tag{21}
\]

The bound holds for either sign of \(\alpha\), and (20) is uniform along the entire real Taylor segment.

The matrix \(P_I/N\) has coordinate variance \(\omega/(2N)\). The reviewed Gaussian operator-norm estimate therefore gives

\[
\mathbb EH(P)^2
\le4\cdot9\sum_{I=1}^9\mathbb E\|P_I\|^2
\le4\cdot9\cdot9\cdot41N^2\omega
=13284N^2\omega.
\]

Combining this with (15), (21), and \(R_B^2\le240Nd\) gives

\[
\boxed{
\left|\langle F\rangle_{\rho_\tau}
+\frac{192d\tau}{5\omega}\right|
\le14878080\,\frac{d|\tau|^3}{\omega^2}.
}
\tag{22}
\]

The numerical coefficient is exactly \((14/3)\cdot240\cdot13284\). The factors of rank cancel as required after inserting \(\alpha=\tau/(N\omega)\).

## Fixed improvement and consequence

Adding the unchanged kinetic energy, (18), the upper side of (22), and the quartic estimate (1) reproduces every term in equation (18) of [unitary momentum trial](unitary-momentum-trial.md). For \(\omega=2\), \(\tau=10^{-3}\), and \(m^2\le1\), replace \(\sqrt2\) by \(3/2\). The correction relative to the undressed reference is then bounded by the exact rational sum

\[
-\frac{192}{10000}
+\frac{30}{10^6}
+\frac{34200}{8\cdot10^6}
+\frac{14878080}{4\cdot10^9}
+\frac{1440000}{16\cdot10^{12}}
=-\frac{1117539}{10^8}<-\frac1{100}.
\]

This proves, for all ranks and the entire stated mass interval,

\[
\boxed{
S(\rho_\tau)=\log M_N,\qquad
\langle H_{N,m}\rangle_{\rho_\tau}
\le d\left(\frac{27}{4}+\frac{9m^2}{8}-\frac1{100}\right).
}
\tag{23}
\]

The entropy is exact because the initial complete singlet mixture is mapped by an isometry; its nonzero eigenvalues remain \(1/M_N\).

For positive mass, Gibbs variation gives the source pressure lower bound. If \(b_m=27/4+9m^2/8-1/100\), positivity of the physical Hamiltonian and the average-energy bound give weight at least \(1-b_m/u\) in \([0,du]\), for \(u>b_m\). Since \(\|\rho_\tau\|=1/M_N\), that spectral weight is at most the spectral rank divided by \(M_N\). Hence

\[
\operatorname{rank}\mathbf1_{[0,du]}(H_{N,m})
\ge(1-b_m/u)M_N.
\tag{24}
\]

This does not require a bound on every vector in the image of the isometry. With the already reviewed reference entropy limit from [cutoff rank comparison](cutoff-rank-comparison.md#exact-result), the claimed rank-first pressure envelope follows by taking a lower limit. No existence assertion for the full interacting pressure is introduced.

The main proof therefore has no mathematical defect. The literal placeholder \(\mathrm{cdot}\) in its initial equation (11) was reported for replacement by \(\cdot\); this is a notation repair only. The new result is a strict entropy-preserving variational improvement at a positive energy threshold, with the original ensemble and energy zero retained.
