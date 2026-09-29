# Gibbs review

This is an independent adversarial review of [Gibbs trial](gibbs-trial.md), against the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The four central results survive review: the projected oscillator covariance and quartic expectation, the uniform energy floor for that family, the exponential fermion-singlet dimension and resulting eigenvalue count, and the correlated trial state's initial derivative. No repair of their formulas is required.

The energy floor is a restriction on a trial family. The eigenvalue count concerns a strictly positive energy density. The correlated derivative is a fixed-finite-\(N\) statement. None establishes the full-sequence limit, the zero-mass limit after that limit, or the target low-temperature coefficient.

## Gauge check

There is no unaccounted spin-lift sign in the character formula. A choice of eight complex spin species realizes the fermion Hilbert space as

\[
\mathcal F=\bigwedge(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C).
\]

Gauge transformations act by the usual exterior-algebra representation. Its generators agree with the canonical Clifford generators: the possible normal-ordering constant is proportional to the trace of the adjoint infinitesimal action, which vanishes. The exterior vacuum is invariant. Since \(SU(N)\) is connected and has no nontrivial continuous one-dimensional character, a further scalar character cannot change that implementation. In particular, the center acts trivially on this Fock space, not by an extra minus sign.

For a diagonal gauge element, each adjoint determinant is

\[
\det(1+zR)=(1+z)^{N-1}
\prod_{i<j}\left(1+2z\cos(\theta_i-\theta_j)+z^2\right)\ge0.
\]

The bosonic denominator has the same expression with \(z\) replaced by \(-q\), and is strictly positive for \(0<q<1\). Thus the scalar group weight in the original equation (2) is nonnegative even for unequal positive fugacities. Its zeros at special angles and \(z=1\) cause no ambiguity in the normalized integral. This conclusion does not claim positivity of the twisted operator \(Uq^{n_B}\) itself.

The adjoint images of normalized Haar measure on \(SU(N)\) and \(U(N)\) are the same Haar measure on the common compact image. Therefore their integrals of this adjoint class function agree exactly. No large-\(N\) replacement of one gauge group by another is involved.

Bosonic parity preserves both the gauge projector and the number weights. It reverses the Yukawa multiplication operator. The vanishing Yukawa expectation follows on the projected space, including after projection creates boson–fermion color correlations. The quarter-period oscillator rotation likewise commutes with projection and all weights; it justifies the kinetic and regulator identities in the original equation (4).

## Covariance check

For one spatial matrix, write \(x\in\mathbb R^d\) in a real orthonormal adjoint basis. On the twisted diagonal \(y=Rx\), the Mehler kernel has position dependence

\[
\exp\left[-\frac{N\omega}{1-q^2}
x^{\mathsf T}\bigl((1+q^2)1-q(R+R^{\mathsf T})\bigr)x\right].
\]

The precision matrix is positive because

\[
(1+q^2)1-q(R+R^{\mathsf T})
=(1-qR)(1-qR^{\mathsf T}),
\]

and \(R\) is orthogonal. Consequently the covariance is exactly the original equation (5), including its factor \(1/(2N\omega)\). The order convention \(R\) versus \(R^{-1}\) in the twisted kernel cannot affect this symmetric expression.

In a diagonal gauge basis the covariance eigenvalue on an off-diagonal root plane is \(c k_{ij}\), and the covariance on the traceless Cartan subspace is \(c k_0\), where \(c=(2N\omega)^{-1}\). Projecting the diagonal coordinates orthogonally to the scalar matrix gives

\[
\mathbb E_U X_{ij}X_{kl}
=c\left(k_{ij}\delta_{il}\delta_{jk}
-\frac{k_0}{N}\delta_{ij}\delta_{kl}\right).
\]

The subtraction removes precisely one scalar oscillator. Omitting it would change the finite-\(N\) result.

Here are independent index contractions for the quartic formula. Independence of \(X,Y\) and the covariance above give

\[
\mathbb E_U(X^2)_{il}
=c\,\delta_{il}(s_i-k_0/N),
\]

and hence \(\mathbb E_U\operatorname{Tr}(X^2Y^2)=c^2\sum_i(s_i-k_0/N)^2\). In the contraction for \(\operatorname{Tr}(XYXY)\), the two leading covariance terms give \(Nc^2k_0^2\), the two cross terms give \(-2c^2k_0\sum_i s_i/N\), and the two trace-subtraction terms give \(c^2k_0^2/N\). Their difference therefore yields

\[
\mathbb E_U\|[X,Y]\|_{\rm HS}^2
=2c^2\left(\sum_i s_i^2-Nk_0^2\right).
\]

Multiplying by \((N/4)\times72\) gives \(9/(N\omega^2)\) times the bracket, as asserted. At \(q=0\), this gives \(9(N^2-1)/\omega^2\). Conditional independence of the nine spatial matrices is sufficient; independence after integrating over the common gauge element is unnecessary.

## Polygon check

The primary [Cohn–Kumar paper, Theorem 1.2 and Table 1](https://arxiv.org/html/math/0607446v2#S1), was checked directly. The theorem minimizes the ordered off-diagonal energy for completely monotone functions of squared Euclidean distance on the unit sphere. Table 1 includes every regular \(N\)-gon on \(S^1\). This is exactly the needed geometry and counting convention. The paper's distinct-point statement extends to coincident points here by continuity because \(f_q(0)\) is finite.

For the particular kernel,

\[
(-1)^k f_q^{(k)}(r)
=\frac{k!q^k(1-q^2)}{((1-q)^2+qr)^{k+1}}>0.
\]

Adding the same \(Nk_0\) diagonal contribution to both configurations is legitimate. The regular-polygon sum follows from the absolutely convergent Poisson expansion

\[
k(\theta)=1+2\sum_{\ell\ge1}q^\ell\cos(\ell\theta),
\qquad
\sum_{j=0}^{N-1}k(2\pi j/N)
=N\frac{1+q^N}{1-q^N}.
\]

Thus the original equation (9), followed by Cauchy–Schwarz in the row sums, is correct for every \(N\ge2\) and \(0<q<1\).

The second hyperbolic inequality also holds uniformly. For
\(g(x)=\coth^2x-x^{-2}-2/3\), the condition \(g'(x)>0\) is equivalent to \(\sinh^3x>x^3\cosh x\). For odd \(n\ge3\), the coefficient of \(x^n\) in their difference is

\[
\frac{3^n-3-4n(n-1)(n-2)}{4n!}.
\]

It is zero at \(n=3,5\) and positive for every odd \(n\ge7\). Positivity for all those degrees follows by induction in steps of two; after multiplying the polynomial comparison by nine, the excess is
\(24+4n(8n^2-30n+16)>0\) for \(n\ge7\). This supplies the all-orders justification behind the power-series argument. Since \(g(0+)=0\), one has \(N^2g(Nx)-g(x)\ge0\), proving the bound \(\frac23N(N^2-1)\).

Optimization of \((9/4)\omega+6/\omega^2\) gives \(\omega^3=16/3\) and

\[
c_*=\frac{27}{8}(16/3)^{1/3}=5.896668136970017\ldots.
\]

This lower bound survives arbitrary \(N\)-dependence of the allowed parameters. The endpoint \(q=1\) itself is not a density matrix and is not needed.

The auxiliary entropy argument also passes. Subadditivity applies after embedding the singlet-supported state in the original boson–fermion tensor product. Maximum entropy at total occupation \(9da\) gives \(S\le d(8\log2+9h(a))\). Optimizing with the occupation retained gives the factor \((1+2a)^{2/3}\) in the energy. In the last entropy estimate one uses \(8\log2+9>27/2\) together with the stated logarithmic inequality. The sufficient temperature \(0.40540365763691816\ldots\) is therefore correct.

## Singlet count check

The Weyl expression, with normalized Haar measure, is

\[
M_N=\frac{2^{8(N-1)}}{N!}
\int\prod_i\frac{d\theta_i}{2\pi}
\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2
|1+e^{i(\theta_i-\theta_j)}|^{16}.
\]

The factor \(2^{8(N-1)}\) comes from the traceless Cartan directions. There is no extra scalar-fermion multiplicity.

For \(\rho=(1+\cos\theta)/(2\pi)\), the pair-difference density is \((1+\frac12\cos\delta)/(2\pi)\). Integrating the logarithmic Fourier series against that density gives \(I_-=-1/4\), \(I_+=1/4\). The density-change cost is \(D(\rho\Vert d\theta/(2\pi))=1-\log2\). The pair logarithms are absolutely integrable against bounded densities; the single-density logarithm is integrable even at \(\rho=0\). Jensen's inequality consequently proves the finite-\(N\) bound, not just a formal leading exponent:

\[
\log M_N\ge\frac74N(N-1)+8(N-1)\log2
-N(1-\log2)-\log N!.
\]

The \(\log N!\) term is \(o(N^2)\), establishing the stated \(7/4\) lower exponent. As an independent small-rank check, \(SU(2)\) has
\(\mathcal F_{\text{one species}}\cong2(\mathbf1\oplus\mathbf3)\); eight-fold tensor-product character multiplication gives \(M_2=366080\). Its logarithm \(12.8106071677\ldots\) exceeds the bound \(7.7383246250\ldots\).

The spectral count does not follow from a trace mean alone; the original note correctly supplies the stronger premise. Every vector in \(\phi_\omega\otimes\mathcal F_s\) has the same Rayleigh quotient, because all matrix elements of the Yukawa term vanish by the spatial odd integral and the bosonic expectation is scalar. This is an \(M_N\)-dimensional subspace with form energy bounded above by \(dc_m(\omega)\).

Positive mass gives compact resolvent, and \(H_{N,m}\ge0\) follows from the positivity argument in the [operator review](operator-review.md). If fewer than \(M_N\) eigenvalues lay in \([0,dc_m(\omega)]\), the trial subspace would contain a nonzero vector orthogonal to their spectral subspace, whose Rayleigh quotient would be strictly greater than \(dc_m(\omega)\), a contradiction. This proves the actual eigenvalue count including multiplicity. The Gaussian is in the form domain and can be approximated by invariant compact smooth cutoffs, so the supplied operator prescription causes no min-max domain problem.

For \(u>27/4\), choose any fixed positive mass sufficiently small that \(27/4+9m^2/8<u\). Then \(dc_m(2)<N^2u\) for every \(N\). Both the asserted count exponent and pressure bound follow without an exchange of limits. For this spectral statement \(m>0\) is the relevant regime; no discrete-eigenvalue interpretation at \(m=0\) is being supplied.

## Correlated derivative check

Write \(\mathcal J=J\otimes1_d\) when it acts on all fermions, to distinguish it from the \(16\times16\) spin matrix. Choosing annihilation operators using \(J\) again gives a gauge-invariant vacuum by the exterior representation argument above. Gauge covariance of \(V_F(x)\) then makes the full correlated vector an exact singlet.

At fixed finite \(N\), the norm and every required spatial or parameter derivative of \(e^{-\tau V_F(x)/2}\phi_\omega(x)\) are bounded on compact \(\tau\)-intervals by a polynomial times \(\exp(-N\omega r^2/2+C_Nr)\). This justifies normalization, form-domain membership, and differentiation at zero. The constant may depend on \(N\); the argument supplies no uniform parameter interval estimate.

The endpoint has \(\langle V_F\rangle=0\), so its normalization derivative vanishes. Differentiation gives

\[
\left.\frac{d}{d\tau}\langle H_{N,m}\rangle\right|_0
=-\operatorname{Re}\langle V_F\Psi_0,H_{N,m}\Psi_0\rangle
=-\langle V_F^2\rangle_0.
\]

The mixed term with the even bosonic Hamiltonian vanishes by spatial parity, including the kinetic term. The covariance sign in the variance formula is correct:

\[
\operatorname{Var}(V_F)
=\frac18\operatorname{Tr}(A^{\mathsf T}A)
-\frac18\operatorname{Tr}(A\mathcal JA\mathcal J).
\]

For example, a number-conserving skew block \(A=a\mathcal J\) has zero vacuum variance; the opposite sign would incorrectly give a positive answer. Here the fixed-position mean vanishes because the color skew matrices have zero trace.

Write \(A=\sum_I\Gamma^I\otimes B_I(x)\), with \(B_I\) the real skew adjoint color matrix. The Gaussian color contraction is

\[
\mathbb E\operatorname{Tr}_d(B_I^{\mathsf T}B_J)
=\delta_{IJ}\frac d\omega.
\]

It follows that

\[
\mathbb E\operatorname{Var}(V_F)
=\frac d{8\omega}\sum_I
\left(16+\operatorname{tr}_{16}(\Gamma^I J\Gamma^I J)\right)
=\frac d{16\omega}\sum_I\|[\Gamma^I,J]\|_{\rm HS}^2.
\]

For \(J=\Gamma^1\Gamma^2\), each of \(I=1,2\) contributes \(64\) to the squared commutator norm and every other term is zero. Thus the derivative is exactly \(-8d/\omega\), independent of the scalar regulator.

The mixed-state Gram construction in the original note is also well-defined: multiplication by the pointwise invertible exponential sends independent initial fermion vectors to independent Hilbert-space vectors. Its nonzero density eigenvalues equal the Gram eigenvalues divided by their trace. The warning concerning the continuous spin-character lift is appropriate; the positive scalar group weight from the uncorrelated case does not extend automatically to this correlated character.

## Verification record

An additional standard-library Python calculation, executed with `uv run --no-project python`, independently contracted all four matrix indices for 48 angle configurations with \(2\le N\le7\). The largest absolute discrepancy from the two Wick formulas was \(4.35\times10^{-10}\); all tested polygon inequalities passed. An explicit four-Majorana Jordan–Wigner representation with a generic real skew matrix gave vacuum variance \(52\), matching the signed trace formula exactly. The same calculation checked the small-rank singlet count and numerical constants reported above. These finite checks supplement the derivations; they are not evidence for any large-\(N\) thermal limit.

The remaining obstacle is quantitative rather than a sign or projection defect: the correlated deformation needs bounds on its finite-parameter energy and entropy at order \(N^2\), uniformly on a useful parameter range. An extensive initial negative derivative alone does not provide those bounds.
