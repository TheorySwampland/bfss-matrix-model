# Yukawa instrument kinetic work

The complete [instrument task](pinned-yukawa-instrument-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. This response derives the exact spectral Gaussian channel on the kinetic form, retaining its anti-Hermitian connection, and proves an actual Gibbs measurement-work bound of order \(\sqrt N\). The improvement over the direct order-\(N\) estimate uses the bounded frequencies of quadratic Clifford operators under Yukawa conjugation. It requires no cancellation of the connection.

The complete [independent kinetic check](pinned-yukawa-kinetic-check18.md) passed all eighteen equations and their supporting arguments, including the initial record, source band, countable domains, and corner-transfer limitation. Its separately checked finite-width bridge supplies an additional conditional criterion for order-one work, without claiming that criterion is established.

The completed sources are unchanged. Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(N\ge2\), and the original full-singlet Gibbs state \(\rho=e^{-\beta H}/Z\), where \(H=T+V+M+F\), \(T=(2N)^{-1}\sum_aP_a^2\), and \(d=N^2-1\). Here the single index \(a\) runs through all \(9d\) scalar coordinates. Write \(J_a=\partial_aF\), and use the independently checked [current Casimir bound](pinned-yukawa-current-casimir-check18.md)
\[
\sum_aJ_a^2\le\Lambda_N I,
\qquad \Lambda_N=240Nd.
\tag{1}
\]
This is an ambient operator inequality, so it also holds in physical form expectations. The original state is supported on the full-singlet space, rather than merely commuting with the gauge action.

## Spectral instrument and random unitary

At raw Yukawa width \(N\), define the bounded self-adjoint multiplication Kraus operators
\[
g_z=(2\pi N^2)^{-1/4}
\exp\!\left[-\frac{(F-z)^2}{4N^2}\right],
\qquad
\int_{\mathbb R}g_z^2\,dz=I,
\qquad
\mathcal E(\sigma)=\int_{\mathbb R}g_z\sigma g_z\,dz.
\tag{2}
\]
They are gauge invariant and even, and preserve the full physical subspace. The same is true of \(U_t=e^{itF}\). Gaussian Fourier integration gives the exact channel identity
\[
\mathcal E(\sigma)
=\mathbb E_t[U_t\sigma U_t^*],
\qquad t\sim\mathcal N\!\left(0,\frac1{4N^2}\right),
\qquad
\mathcal E^*(B)=e^{-\tau\operatorname{ad}_F^2}B,
\qquad \tau=\frac1{8N^2}.
\tag{3}
\]
For operator kernels at two configurations, the Fourier identity acts with the left \(F(X)\) and right \(F(Y)\). Thus (3) is a full channel identity, not just an identity for multiplication operators. The symmetric law of \(t\) makes the same formula valid with either unitary orientation. Every scalar multiplication operator, and \(F\) itself, is fixed by the dual channel.

For each coordinate introduce the Hermitian multiplication field
\[
A_a(t)=-iU_t^*\partial_aU_t
=\int_0^t e^{-isF}J_ae^{isF}\,ds,
\qquad
U_t^*P_aU_t=P_a+A_a(t).
\tag{4}
\]
The integral has its signed orientation for negative \(t\). All formulas below are first identities on the invariant smooth compact core and then closed-form identities. In fact (1) and the row Cauchy–Schwarz inequality give
\(\sum_aA_a(t)^2\le t^2\Lambda_N I\),
so each unitary preserves the kinetic form domain, with an explicit finite bound. It also preserves every scalar multiplication form and the \(F\) form. This justifies its use as a physical finite-energy Gibbs trial.

## Exact connection and kinetic form

Let
\[
C_a=\int g_z(\partial_ag_z)\,dz,
\qquad a_a=-iC_a=\mathbb E_t A_a(t),
\qquad D_a=\int(\partial_ag_z)^2\,dz
=\mathbb E_t A_a(t)^2.
\tag{5}
\]
Completeness gives \(C_a^*=-C_a\), not \(C_a=0\). The equalities with the random-unitary expressions follow by differentiating the two-sided channel kernel in (3), or directly by the spectral divided-difference formula. In particular, with continuous functional calculus at zero,
\[
\boxed{
C_a=\frac{1-e^{-\tau\operatorname{ad}_F^2}}{\operatorname{ad}_F}J_a,
\qquad
 a_a=\tau\int_0^1e^{-u\tau\operatorname{ad}_F^2}B_a\,du,
\qquad B_a=-i[F,J_a].
}
\tag{6}
\]
The scalar function in the first expression is real and odd, so it maps the Hermitian \(J_a\) to an anti-Hermitian operator. Its zero value at zero is fixed by continuity. A noncommuting pair \(F,J_a\) can therefore give a nonzero connection.

Expanding either side of (3) on the kinetic form gives the exact result
\[
\boxed{
\mathcal E^*(T)-T
=\frac1{2N}\sum_a\bigl(\{P_a,a_a\}+D_a\bigr).
}
\tag{7}
\]
The anticommutator is interpreted as a symmetric quadratic form, so no unproved pointwise derivative of \(a_a\) is needed. The same formula follows from
\(\int\|\partial_a(g_z\psi)\|^2dz\):
its cross term is \(2\operatorname{Re}\langle\partial_a\psi,C_a\psi\rangle\). Omitting that term would be the invalid scalar IMS shortcut.

The nonnegative derivative-square contribution is uniformly bounded by (1), (4), and the variance in (3):
\[
0\le\sum_aD_a\le\frac{\Lambda_N}{4N^2}I,
\qquad
0\le W_+:=\frac1{2N}\sum_a\langle D_a\rangle_\rho
\le\frac{30d}{N^2}\le30.
\tag{8}
\]
Using only Jensen's inequality \(\sum a_a^2\le\sum D_a\) would bound the kinetic cross term by \(2\sqrt{\langle T\rangle_\rho W_+}=O(N)\). The next step is a stronger estimate on this connection itself.

## Quadratic Clifford frequency

In the specified CAR normalization, write
\[
F=\frac i2\psi^{\mathsf T}\mathsf M(X)\psi,
\qquad \mathsf M(X)^{\mathsf T}=-\mathsf M(X),
\qquad [F,\psi]=-i\mathsf M(X)\psi.
\tag{9}
\]
The matrix \(\mathsf M\) is the sum of the nine spin gamma matrices tensored with the color adjoint matrices of \(X_I\), up to an immaterial common sign and the factors of \(i\) converting a real skew matrix to a Hermitian one. Its norm obeys
\[
\begin{aligned}
\|\mathsf M(X)\|_{\rm op}
&\le\sum_I\|\operatorname{ad}_{X_I}\|_{\rm op}
\le\sqrt2\sum_I\|X_I\|_{\rm F}
\le3\sqrt2 R,\\
\omega_X&:=2\|\mathsf M(X)\|_{\rm op}
\le6\sqrt2 R.
\end{aligned}
\tag{10}
\]
For a Hermitian matrix, the norm of its adjoint action on the Hilbert–Schmidt space is its spectral diameter, which is at most \(\sqrt2\) times its Frobenius norm. This proves the second inequality without a rank factor.

At each fixed configuration, \(J_a(t)=e^{-itF}J_ae^{itF}\) remains quadratic in the Clifford generators. Diagonalizing the finite one-particle matrix in (9) expresses each \(J_a(t)\) as a finite operator-valued exponential sum, whose frequencies are sums of two one-particle frequencies and hence belong to \([-\omega_X,\omega_X]\). At the same time its row norm is bounded independently of \(t\):
\[
\left\|\bigl(J_a(t)\bigr)_a\right\|_{
\mathcal B(\mathcal H_{\rm Fock},\,\oplus_a\mathcal H_{\rm Fock})}^2
=\left\|\sum_aJ_a(t)^2\right\|
=\left\|e^{-itF}\Bigl(\sum_aJ_a^2\Bigr)e^{itF}\right\|
\le\Lambda_N.
\tag{11}
\]
The number of current components and the Fock dimension do not appear in this bound.

Here is an elementary bounded-frequency derivative estimate with an explicit harmless constant. Define
\[
k(s)=\frac{\cos s-\cos2s}{\pi s^2},
\qquad
\widehat k(\xi)=
\begin{cases}
1,&|\xi|\le1,\\
2-|\xi|,&1\le|\xi|\le2,\\
0,&|\xi|\ge2.
\end{cases}
\qquad \|k'\|_{L^1}\le\frac{37}{3\pi}<4.
\tag{12}
\]
The value of \(k\) at zero is its continuous extension. The Fourier convention is \(\widehat k(\xi)=\int e^{-is\xi}k(s)ds\). The displayed transform follows by integrating the even trapezoid twice. On \(|s|\le1\), Fourier inversion gives \(|k'(s)|\le7/(6\pi)\). On \(|s|\ge1\), direct differentiation gives \(|k'(s)|\le3/(\pi s^2)+4/(\pi|s|^3)\). Integrating these two bounds proves the stated constant.

For any finite Banach-valued exponential sum \(f(t)\) supported in frequencies \([-\omega,\omega]\), convolution with \(k_\omega(s)=\omega k(\omega s)\) fixes \(f\). Differentiating the convolution therefore gives
\(\|f'(0)\|\le4\omega\sup_t\|f(t)\|\).
Apply this to the complete row in (11). Since \(J_a'(0)=-i[F,J_a]=B_a\), (10) yields
\[
\boxed{
\sum_aB_a^2
\le16\omega_X^2\Lambda_N I
\le1152\Lambda_NR^2I
=276480NdR^2I.
}
\tag{13}
\]
At \(R=0\) this follows directly, so no zero-bandwidth convolution is required. This proof uses one-particle frequencies of a quadratic operator; replacing them by the full many-body norm of \(F\) would lose the gain.

## Improved actual work

The maps \(e^{-u\tau\operatorname{ad}_F^2}\) are unital completely positive maps on the finite matrix algebra at each configuration. Kadison's inequality, Jensen's inequality in \(u\), (6), and (13) give
\[
\begin{aligned}
\sum_a a_a^2
&\le\tau^2\int_0^1e^{-u\tau\operatorname{ad}_F^2}
\left(\sum_aB_a^2\right)du\\
&\le\frac{4320d}{N^3}R^2I.
\end{aligned}
\tag{14}
\]
The last step uses that \(R^2\) is a scalar multiplication operator and is fixed by every one of these maps. This avoids replacing a dephased Gibbs expectation by its undephased value for a general matrix observable.

Let \(W=\operatorname{Tr}H\mathcal E(\rho)-\operatorname{Tr}H\rho\). All terms outside the kinetic energy are preserved by the channel. The actual Gibbs Cauchy–Schwarz inequality and (14) therefore prove
\[
\boxed{
0\le W
\le\frac{30d}{N^2}
+\sqrt{\frac{8640d}{N^4}
\langle T\rangle_\rho\langle R^2\rangle_\rho}
=O_{m,I}(\sqrt N).
}
\tag{15}
\]
Indeed \(\sum_a\langle P_a^2\rangle_\rho=2N\langle T\rangle_\rho\), and the absolute cross term in (7) is at most
\(N^{-1}\sqrt{2N\langle T\rangle_\rho\sum_a\langle a_a^2\rangle_\rho}\).
The completed original thermal moment bounds are \(\langle T\rangle_\rho=O_{m,I}(N^2)\) and \(\langle R^2\rangle_\rho=O_{m,I}(N)\), which give the last scale in (15).

The lower bound is thermal passivity on the actual physical space: for every \(t\), the admissible state \(U_t\rho U_t^*\) has the same finite entropy as \(\rho\), so its relative entropy to \(\rho\) equals \(\beta\) times its energy increase and is nonnegative. The finite upper bound just proved allows averaging. Passivity is used only for this lower bound; it is not claimed to cancel or upper-bound the connection. No time-reversal cancellation or Gauss-law cancellation is needed.

## Instrument finiteness and consequence

Bin the raw pointer into intervals \(N(j+[-1/2,1/2))\), defining \(p_j\rho_j=\int_{\text{bin }j}g_z\rho g_z\,dz\). The actual joint spectral-pointer law has \(z=f+NG\), where \(f\) is sampled from the spectral law of \(F\) in \(\rho\), and \(G\) is a centered unit Gaussian. Thus
\[
\begin{aligned}
\sum_jp_j\left\langle\frac{(F-Nj)^2}{N^2}\right\rangle_{\rho_j}
&\le\frac52,\\
\left|\sum_jp_j\left(\frac{\langle F\rangle_{\rho_j}}{N^2}-\frac jN\right)\right|
&\le\frac1{2N}.
\end{aligned}
\tag{16}
\]
Every positive-probability branch has finite positive kinetic, quartic, and mass moments: their countable means are finite by (7), (15), and preservation of scalar multiplication moments. The original pointwise Yukawa bound gives finite absolute \(F\) moments as well. Hence each branch has finite physical energy and entropy, with a finite mean entropy by the Gibbs entropy-energy bound. The forgotten state has finite entropy and nonnegative entropy gain, by its random-unitary representation and finite energy.

For explicit label finiteness, \(|j|\le|f|/N+|G|+1/2\), so
\(\mathbb E j^2\le3\langle F^2\rangle_\rho/N^2+15/4=O(N^2)\).
Here the established CAR bound \(F^2\le32NdR^2I\) and the original radius moment were used. Adding an independent uniform variable on \([-1/2,1/2]\) gives the entropy estimate
\(H(p)\le\tfrac12\log[2\pi e(\mathbb E j^2+1/12)]=O(\log N)\).
Thus the exact countable branch/label identities are available without discarding any bins.

At fixed rank, physical massless positivity gives \(H\ge M\), and hence \(F^2\le32NdR^2I\le(64d/m^2)H\). Every positive translated \(F^2\) pin consequently has the same form domain as \(H\); adding \(hF\) is infinitesimally form bounded there. Positive-pin ordering supplies the required smaller-temperature heat trace and finite Gibbs pin moment before any pin-strength trial is used.

The translated two-strength argument now applies to the normalized observable \(F/N^2\), with the actual law in (16) held fixed. For the pin \(\kappa(F-Nj)^2/N^2\) and source coefficient \(|h|\le b/N\), its positive translated-pin centers are \(j/N-h/(2\kappa)\). The original mean translated dimensionless pin is at most
\[
V_b^F=\frac52+\frac b{2\kappa}+\frac{b^2}{4\kappa^2},
\qquad
B_b^F=\frac2\beta\log\left(1+\sqrt{\frac{2\pi}{\beta\kappa}}\right)
+2W+2\kappa V_b^F
=O_{m,I,\kappa,b}(\sqrt N).
\tag{17}
\]
The recorded pin identity has the same finite proof as for the completed [Gram band](pinned-gram-source-band18.md), with one pointer coordinate and actual measurement energy \(W\) in place of the scalar IMS cost. Only the positive translated-pin heat sum is normalized. The source-square scalar and the fixed actual labels must still be retained.

More explicitly, let \(\Gamma_j(h)\) be the genuine full physical Gibbs state of \(H+\kappa(F-Nj)^2/N^2+hF\). At \(h=0\), let \(r_j\) be the normalized positive-pin heat law. The initial recorded divergence satisfies
\[
D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j(0))
\le\log\left(1+\sqrt{\frac\pi{\beta\kappa}}\right)
+\beta W+\frac52\beta\kappa
=O_{m,I,\kappa}(\sqrt N).
\]
This follows from the exact identity with remainder \(-\delta S_N-H(p)\le0\), whose signed sums are finite by the branch and label bounds above. Thus the initial input-to-reference record cost is included, not only the nearby reference change.

The reference \(\Gamma_j(h)\) has actual-label averaged covariance bounded by \(N^2B_b^F/\kappa\), and its fixed-label reference records \(\Pi_h=\bigoplus_jp_j\Gamma_j(h)\) satisfy
\[
\boxed{
D(\Pi_{h_0}\Vert\Pi_{h_1}),\,
D(\Pi_{h_1}\Vert\Pi_{h_0})
\le\frac{\beta^2B_b^F}{2\kappa}N^2(h_1-h_0)^2,
\qquad h_0,h_1\in[-b/N,b/N].
}
\tag{18}
\]
The finite pin moment controls the squared \(F\) insertion, and the same smaller-temperature positive-pin trial bound supplies a summable per-bin dominator. Thus the common-domain Duhamel and countable differentiation proof used in the Gram band also applies here. For \(|h_1-h_0|=O(1/N)\), (18) is \(O(\sqrt N)\); after division by \(N^2-1\), its allowance is \(O(N^{-3/2})\) and is summable. This is a finite-reference remainder for this new actual Yukawa instrument. It is not by itself the original full-rank comparison or a proof of the thermal limit.

The same normalized summability holds for the initial recorded divergence just displayed. Neither bound asserts that the spectral \(F\) instrument commutes with individual corner charge projectors or is a product channel across a corner cut. The old Gram-instrument corner entropy and charge transfer therefore does not follow from these global physical-reference statements and must be checked separately.

## Remaining improvement

The work in (15) is not shown to be order one. An explicit sufficient improvement would be an order-\(N^3\) bound, uniform for \(0\le u\le1\), on the actual expectation of
\(e^{-u\tau\operatorname{ad}_F^2}\sum_aB_a^2\).
Equation (14) would then make \(\sum_a\langle a_a^2\rangle_\rho=O(N^{-1})\), and the kinetic cross bound in (15) would become \(O(1)\). The bound proved here is of order \(N^4\) in that expectation. The unresolved strengthening is concrete; the invalid scalar IMS cancellation is not used to claim it.
