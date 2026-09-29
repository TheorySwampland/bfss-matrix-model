# Gibbs trial

This note constructs an exact singlet oscillator Gibbs family with all fermions retained. It gives a positive unitary matrix integral, an exponential singlet eigenvalue count at a fixed energy density, and a uniform obstruction to obtaining vanishing energy density within this oscillator family. An explicit correlated fermion Gaussian has a negative energy derivative of order \(N^2\), but the finite-parameter estimate needed to obtain small energy density remains open. All four results passed an [independent review](gibbs-review.md).

The [entry](../ENTRY.md), [complete problem](../input/problem.md), and [planar comparison](planar-existence.md) were read. No change of ensemble, vacuum-energy subtraction, or reversal of limits is made. Write \(d=N^2-1\), and use \(V_F\) for the Yukawa term with precisely the normalization in the problem.

The subsequent [reference entropy theorem](cutoff-rank-comparison.md#reference-entropy) proves a full-sequence variational limit for the positive character integral at every fixed \(0\le q<1\) with all fermion fugacities equal to one. In particular, \(s_F=\lim_NN^{-2}\log M_N\) exists and satisfies \(C_9\le s_F\le8\log2-1\), where \(C_9=13149642707/3273098400=4.017490799\ldots\) and \(M_N\) is the exact fermion-singlet multiplicity used below. The explicit lower coefficient comes from a positive degree-nine circle density. This sharpens the entropy information without proving an interacting thermal pressure limit.

The independent [unitary momentum family](unitary-momentum-trial.md) now preserves the entropy \(\log M_N\) exactly while lowering the frequency-two Gaussian mixed-state energy by at least \((N^2-1)/100\), uniformly in rank and \(0<m\le1\). It uses a different, unitary correlation than the exponential family below and retains the full physical Hamiltonian. Its energy threshold remains positive.

## Exact projection

Fix an isotropic bosonic oscillator frequency \(\omega>0\). Its number operator is \(n_B\), so

\[
T+\frac{N\omega^2}{2}r^2
=\omega\left(n_B+\frac{9d}{2}\right).
\]

Choose eight complex adjoint fermions and let \(F_a\), \(1\le a\le8\), be their number operators. For \(0<q<1\) and \(z_a>0\), set

\[
\rho_{q,z,\omega}
=\frac{P\,q^{n_B}\prod_{a=1}^8z_a^{F_a}}{D_N(q,z)},
\qquad
D_N(q,z)=\operatorname{Tr}\left(Pq^{n_B}\prod_a z_a^{F_a}\right),
\tag{1}
\]

where \(P\) is the orthogonal projection onto the complete gauge-singlet space. All factors commute; (1) is positive and supported on singlets. This is projection, not Haar twirling of a density matrix. Its oscillator parameter \(q\) is free and need not equal \(e^{-\beta\omega}\).

For \(R=\operatorname{Ad}U\) on the complexified traceless matrices, the exact character formula is

\[
D_N(q,z)
=\int_{SU(N)}
\frac{\prod_{a=1}^8\det(1+z_aR)}{\det(1-qR)^9}\,dU.
\tag{2}
\]

Every factor in this integrand is nonnegative: root eigenvalues occur as pairs \(e^{\pm i(\theta_i-\theta_j)}\), while the Cartan eigenvalues are \(1\). The determinant factors are ordinary fermionic traces. No fermion sign or supertrace has been inserted. Since the integrand depends only on eigenvalue differences, the same integral over \(U(N)\) has the same value.

Bosonic parity \(x\mapsto-x\) commutes with every factor in (1), while \(V_F\) is odd. Consequently

\[
\langle V_F\rangle_{q,z,\omega}=0.
\tag{3}
\]

Projection may correlate color representations between bosons and fermions, but it cannot change this parity identity. The entropy and oscillator occupation are controlled exactly by

\[
\begin{aligned}
S(\rho)&=\log D_N-(\log q)q\partial_q\log D_N
-\sum_a(\log z_a)z_a\partial_{z_a}\log D_N,\\
\langle n_B\rangle&=q\partial_q\log D_N,\\
\langle T\rangle&=\frac\omega2
\left(\langle n_B\rangle+\frac{9d}{2}\right),\\
\left\langle\frac{Nm^2}{2}r^2\right\rangle
&=\frac{m^2}{\omega^2}\langle T\rangle.
\end{aligned}
\tag{4}
\]

The last two identities follow from the oscillator quarter-period rotation, which interchanges momentum and position and commutes with the state.

## Wick reduction

Diagonalize \(U\) with eigenangles \(\theta_i\), and define

\[
k_{ij}=\frac{1-q^2}{1-2q\cos(\theta_i-\theta_j)+q^2},
\qquad k_0=k_{ii}=\frac{1+q}{1-q},
\qquad s_i=\sum_j k_{ij}.
\]

At fixed \(U\), the normalized bosonic twisted trace has a positive centered Gaussian position distribution. The Mehler kernel gives its adjoint covariance

\[
C_U=\frac{1}{2N\omega}(1-q^2)
(1-qR)^{-1}(1-qR^{\mathsf T})^{-1}.
\tag{5}
\]

Equivalently, for one of the nine independent matrices,

\[
\mathbb E_U(X_{ij}X_{kl})
=\frac1{2N\omega}
\left(k_{ij}\delta_{il}\delta_{jk}
-\frac{k_0}{N}\delta_{ij}\delta_{kl}\right).
\tag{6}
\]

The subtraction is essential: the scalar oscillator has been removed. For two independent matrices \(X,Y\) with covariance (6), put \(c=(2N\omega)^{-1}\). Wick contraction gives

\[
\begin{aligned}
\mathbb E_U\operatorname{Tr}(X^2Y^2)
&=c^2\sum_i(s_i-k_0/N)^2,\\
\mathbb E_U\operatorname{Tr}(XYXY)
&=c^2\left(Nk_0^2-\frac{2k_0}{N}\sum_i s_i+\frac{k_0^2}{N}\right),\\
\mathbb E_U\|[X,Y]\|_{\rm HS}^2
&=2c^2\left(\sum_i s_i^2-Nk_0^2\right).
\end{aligned}
\tag{7}
\]

Let \(\mathbb E_{q,z}\) denote averaging over the positive probability measure obtained by normalizing the integrand in (2). There are 72 ordered unequal spatial pairs, hence

\[
\langle V_B\rangle_{q,z,\omega}
=\frac{9}{N\omega^2}\,
\mathbb E_{q,z}\left[\sum_i s_i^2-Nk_0^2\right].
\tag{8}
\]

At \(q=0\), the bracket is \(N(N^2-1)\), recovering \(9d/\omega^2\). Equations (2), (4), and (8) reduce the trial entropy and full energy to finite-dimensional unitary integrals, without a gauge-volume approximation.

## Uniform energy obstruction

The bracket in (8) cannot be made small by taking \(q\uparrow1\), even if \(q\) depends on \(N\). The needed point-configuration fact is that regular polygons minimize every completely monotone function of squared chordal distance on the circle. It is the regular-polygon case of Cohn and Kumar, Theorem 1.2 and Table 1, in [Universally optimal distribution of points on spheres](https://arxiv.org/abs/math/0607446).

For \(0<q<1\), apply that theorem to

\[
f_q(r)=\frac{1-q^2}{(1-q)^2+qr},\qquad 0\le r\le4.
\]

All signed derivatives required for complete monotonicity are positive. Coincident points follow by continuity. Adding the fixed diagonal contribution and summing the Poisson kernel over a regular polygon gives

\[
\sum_{i,j}k_{ij}
\ge N^2\frac{1+q^N}{1-q^N}.
\tag{9}
\]

Cauchy–Schwarz and \(q=e^{-2x}\), \(x>0\), therefore imply

\[
\sum_i s_i^2-Nk_0^2
\ge N\left[N^2\coth^2(Nx)-\coth^2x\right]
\ge\frac23N(N^2-1).
\tag{10}
\]

For completeness, define \(g(x)=\coth^2x-x^{-2}-2/3\). It has \(g(0+)=0\) and

\[
g'(x)=2x^{-3}-2\coth x\,\operatorname{csch}^2x>0.
\]

The last sign is equivalent to \(\sinh^3x>x^3\cosh x\). The power series of \((\sinh3x-3\sinh x)/4-x^3\cosh x\) has zero coefficients at \(x^3,x^5\), and positive coefficients thereafter. Thus
\(N^2\coth^2(Nx)-\coth^2x=(2/3)(N^2-1)+N^2g(Nx)-g(x)\), proving the second inequality in (10). The case \(q=0\) follows directly.

Combining (3), (4), (8), and (10) gives, for every state in (1),

\[
\begin{aligned}
\langle H_{N,m}\rangle
&\ge d\left(\frac94\omega+\frac6{\omega^2}\right),\\
\frac{\langle H_{N,m}\rangle}{d}
&\ge c_*:=\frac{27}{8}\left(\frac{16}{3}\right)^{1/3}
=5.8966681369\ldots.
\end{aligned}
\tag{11}
\]

This includes arbitrary positive fermion fugacities and their limiting pure-state choices, arbitrary \(N\)-dependent oscillator parameters, and all \(m\ge0\). It is an obstruction to this variational family, not a lower bound on the BFSS ground energy.

There is also an entropy obstruction to obtaining positive pressure at every low temperature from this family. Set

\[
a=\frac{\langle n_B\rangle}{9d},\qquad
h(a)=(a+1)\log(a+1)-a\log a.
\]

Entropy subadditivity, the fermion dimension, and the maximum oscillator entropy at a fixed total occupation give

\[
S(\rho)\le d\,[8\log2+9h(a)].
\tag{12}
\]

Keeping the occupation term in (4) and optimizing \(\omega\) in the energy bound gives

\[
\langle H_{N,m}\rangle\ge c_*d(1+2a)^{2/3}.
\tag{13}
\]

The elementary bounds \(h(a)\le1+\log(1+a)\) and \(\log y\le(3/2)(y^{2/3}-1)\) imply

\[
S(\rho)\le(8\log2+9)d(1+2a)^{2/3}.
\]

Consequently, for every \(\beta>(8\log2+9)/c_*\), all Gibbs variational values from (1) obey

\[
S(\rho)-\beta\langle H_{N,m}\rangle
\le-d\,[\beta c_*-(8\log2+9)]<0.
\tag{14}
\]

In particular this family cannot prove positive pressure for every \(t>0\); (14) applies whenever \(t<0.4054036576\ldots\). This numerical threshold is a sufficient obstruction, not an optimized transition temperature.

## Exponential singlet count

The \(q=0,z_a=1\) endpoint still improves the existing single-vector bound. Let

\[
\mathcal F_s=\left(\bigwedge(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C)\right)^{SU(N)},
\qquad M_N=\dim\mathcal F_s.
\]

Then

\[
M_N=\int_{U(N)}\det(1+\operatorname{Ad}U)^8\,dU.
\tag{15}
\]

Weyl integration expresses this as a nonnegative integral over \(N\) eigenangles. Draw these angles independently from

\[
\rho(\theta)=\frac{1+\cos\theta}{2\pi}.
\]

Its only nonzero nonconstant Fourier coefficients are \(\widehat\rho(\pm1)=1/2\). The integrable logarithmic kernels therefore have pair averages

\[
\begin{aligned}
I_-&=\iint\rho(\theta)\rho(\phi)
\log|e^{i\theta}-e^{i\phi}|\,d\theta\,d\phi=-\frac14,\\
I_+&=\iint\rho(\theta)\rho(\phi)
\log|1+e^{i(\theta-\phi)}|\,d\theta\,d\phi=\frac14.
\end{aligned}
\]

One can obtain these integrals directly from the Fourier series, first using Abel regularization and then dominated convergence of the integrable logarithms. Also

\[
\int\rho(\theta)\log(2\pi\rho(\theta))\,d\theta=1-\log2.
\]

Jensen's inequality after changing the Weyl integral to this product probability measure yields the explicit bound

\[
\boxed{\quad
\log M_N\ge\frac74N(N-1)
+8(N-1)\log2-N(1-\log2)-\log N!.
\quad}
\tag{16}
\]

Indeed, the Vandermonde gives \(N(N-1)I_-\), the root part of the fermionic determinant gives \(8N(N-1)I_+\), and its Cartan part gives \(8(N-1)\log2\). The product-density change and Weyl normalization supply the last two terms. All logarithms in this Jensen step are integrable; zeros of the original integrand have measure zero. In particular

\[
\liminf_{N\to\infty}N^{-2}\log M_N\ge\frac74.
\tag{17}
\]

Let \(\phi_\omega\) be the normalized radial bosonic Gaussian from the [pressure estimate](pressure-limit.md#singlet-trial-state). The singlet subspace

\[
\mathcal V_\omega=\phi_\omega\otimes\mathcal F_s
\]

has dimension \(M_N\). Its compression of the full Hamiltonian is exactly scalar:

\[
H_{N,m}\big|_{\mathcal V_\omega}^{\rm compression}
=d\,c_m(\omega)\,1_{\mathcal V_\omega},
\qquad
c_m(\omega)=\frac94\left(\omega+\frac{m^2}{\omega}\right)+\frac9{\omega^2}.
\tag{18}
\]

The Yukawa compression is zero by the odd Gaussian integral, for all matrix elements between fermion singlets. The min-max principle now proves an actual spectral count, not only a mean-energy statement:

\[
\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,\,d c_m(\omega)]}(H_{N,m})\ge M_N.
\tag{19}
\]

For example, \(c_m(2)=27/4+9m^2/8\). Therefore, for every fixed \(u>27/4\), all sufficiently small masses satisfy

\[
\liminf_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,N^2u]}(H_{N,m})\ge\frac74.
\tag{20}
\]

The same subspace gives the uniform pressure bound

\[
\liminf_{N\to\infty}p_{N,m}(\beta)
\ge\frac74-\beta\left(\frac{27}{4}+\frac{9m^2}{8}\right).
\tag{21}
\]

It is positive at zero mass for \(\beta<7/27\), but provides no positive bound at arbitrarily low temperature. Neither (20) nor (21) assumes a full-sequence pressure or entropy limit. The strictly positive limiting energy threshold is precisely the limitation for the low-energy spectral route.

## Correlated fermion Gaussian

There is an explicit way to defeat the parity cancellation (3) while preserving singlets. Choose the real spin complex structure

\[
J=\Gamma^1\Gamma^2,\qquad J^{\mathsf T}=-J,\qquad J^2=-1,
\]

and use it, identically in each adjoint color direction, to define a fermionic Fock vacuum \(|0_J\rangle\). Its annihilation operators transform in the adjoint, so the vacuum is a gauge singlet. Put

\[
\Psi_\tau(x)
=\mathcal N_\tau^{-1/2}\,
e^{-\tau V_F(x)/2}\phi_\omega(x)|0_J\rangle,
\qquad \tau\in\mathbb R.
\tag{22}
\]

The multiplication operator in (22) is gauge invariant. Thus the state is exactly singlet. At every \(x\) it is a fermionic Gaussian vector, but its fermion covariance depends on \(x\); it is outside family (1). For every fixed \(N,\omega,\tau\), the Gaussian spatial decay dominates the exponential of a matrix whose norm is at most linear in \(|x|\). The state and its derivatives belong to the form domain, including at positive mass.

The energy derivative at the uncorrelated endpoint is explicit:

\[
\left.\frac{d}{d\tau}\langle H_{N,m}\rangle_{\Psi_\tau}\right|_{\tau=0}
=-\langle V_F^2\rangle_{\phi_\omega\otimes0_J}
=-\frac{8d}{\omega}.
\tag{23}
\]

For the first equality, \(\mathcal N_0'= -\langle V_F\rangle=0\); the mixed expectation with the even bosonic Hamiltonian vanishes by parity. To check the second equality, write \(V_F=(i/2)\psi^{\mathsf T}A(x)\psi\), with the real skew matrix \(A\) from the [fermion estimate](pressure-limit.md#fermion-estimate). For a pure fermion Gaussian with covariance complex structure \(J\otimes1_d\), Wick contraction gives

\[
\operatorname{Var}(V_F)
=\frac18\operatorname{Tr}(A^{\mathsf T}A)
-\frac18\operatorname{Tr}(AJAJ).
\]

After the spatial Gaussian average this becomes

\[
\langle V_F^2\rangle
=\frac{d}{16\omega}\sum_{I=1}^9
\|[\Gamma^I,J]\|_{\rm HS}^2.
\tag{24}
\]

The chosen \(J\) commutes with \(\Gamma^I\) for \(I\ge3\), and its commutator has Hilbert–Schmidt norm squared \(64\) for each of \(I=1,2\). This proves (23), uniformly in the scalar mass.

Equation (23) supplies a concrete Yukawa mechanism with a planar-size initial slope. It does not imply a finite \(\tau\) improvement uniform in \(N\): the Taylor remainder must be bounded on a common \(\tau\)-interval before that inference is valid. In particular, it does not yield a ground-energy upper bound tending to zero as \(m\downarrow0\).

There is also a mixed-state version retaining all initial fermion singlets. For an orthonormal basis \(\{\chi_a\}\) of \(\mathcal F_s\), define \(v_a(x)=\phi_\omega(x)e^{-\tau V_F(x)/2}\chi_a\) and

\[
\rho_\tau=\frac{\sum_a|v_a\rangle\langle v_a|}
{\sum_a\|v_a\|^2}.
\tag{25}
\]

Every vector is a singlet, and the finite-dimensional Gram matrix

\[
G_{ab}=\int|\phi_\omega(x)|^2
\langle\chi_a,e^{-\tau V_F(x)}\chi_b\rangle\,dx
\]

determines the nonzero eigenvalues of \(\rho_\tau\), hence its entropy. Its normalization can be written as

\[
\int dx\,|\phi_\omega(x)|^2
\int dU\,\operatorname{Tr}_{\mathcal F}
\left(U_{\mathcal F}(U)e^{-\tau V_F(x)}\right).
\tag{26}
\]

The inner trace is a product-of-fermion-Gaussians character, so a spin-character determinant with its continuous lift computes it. Unlike (2), this does not by itself give a positive scalar integrand for each \(x,U\); the physical normalization is positive after projection. Bounding this correlated normalization, the derivative terms in the kinetic energy, and the Gram spectrum at order \(N^2\) is the unresolved task. Treating the determinant magnitude alone as the character would lose its lift and can give an incorrect sign.

## Assessment

Exact projection and Wick identities do produce controlled integrals and an explicit exponential singlet count. They also prove that the entire isotropic projected oscillator family described in (1) has a positive energy-density floor, even after optimizing its parameters and removing the scalar mass. The correlated state (22) supplies an explicit first step beyond this obstruction, but the needed nonperturbative estimate remains absent. No low-energy entropy law, full-sequence planar limit, or vanishing ground-energy upper bound has been established by this route.
