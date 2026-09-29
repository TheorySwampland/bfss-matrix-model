# Unitary fast-correction review

The complete [unitary fast correction](unitary-fast-correction.md), equations (1)–(22), passes independent review. The pointwise exponential gives an exact isometry on every slow fermion label and a two-sided frozen compression estimate with the stated numerical constant:

\[
\left\|\mathcal J^*H_{\mathrm{fr}}\mathcal J
+\frac{9n_1n_2}{r^2}1\right\|
\le\frac{2\cdot10^9(N^2-1)}{r^5}.
\]

The review checks the Fourier multiplier on quadratic Clifford operators, the family norm, both Gaussian moments, the kinetic and fermionic Taylor remainders, and their signs. It uses the separately [reviewed exact first-correction calculation](fast-first-correction-review.md) and checks the full coefficient-square input against the [normal-fiber comparison](normal-fiber-completion.md). The result concerns the frozen flat normal Hamiltonian and does not give a physical negative vacuum energy.

## Clifford normalization

For \(\{c_u,c_v\}=2\delta_{uv}\), the map \(q(k)=c^{\mathsf T}kc/4\) is a Lie algebra homomorphism on skew-transpose matrices. A Hermitian skew-transpose matrix has eigenvalue pairs \(\pm\kappa_j\); its Clifford quadratic has eigenvalues obtained by summing \(\pm\kappa_j/2\). Consequently

\[
\|q(k)\|\le\frac14\operatorname{Tr}|k|
\le4d\|k\|,\qquad d=N^2-1.
\]

Multiplication by \(i\) gives the same bound for anti-Hermitian matrices. The one-particle dimension is \(16d\), rather than the exponentially large dimension of the fermion Fock space.

The two-block perturbation exchanges the zero eigenspace of \(k_0\) and its \(\pm r\) eigenspaces. Thus \(\operatorname{ad}_{k_0}^2k_Y=r^2k_Y\), with no missing factor of two. It follows that

\[
[F_0,S]=-F_1/2,\qquad
SP_F=-F_1P_F/(2r),\qquad
\|s\|\le\|k_Y\|/r\le18a/r.
\]

Here the second identity uses the fact that \(F_1P_F\) creates precisely one fast fermion. The corresponding boson is needed only when identifying the full resolvent denominator \(2r\).

## Family commutator bound

With the source's Fourier convention, Parseval and weighted Cauchy–Schwarz give

\[
\int|\widehat f(t)|\,dt
\le\left(\pi\int(1+t^2)|\widehat f(t)|^2dt\right)^{1/2}
=\left(\frac{\|f\|_2^2+\|f'\|_2^2}{2}\right)^{1/2}
=\sqrt{8/3}.
\]

The scaling \(f_\sigma(x)=2\sigma f(x/(2\sigma))\) has Fourier \(L^1\) norm \(2\sigma\sqrt{8/3}<4\sigma\). The quadratic Clifford space is an invariant finite-dimensional subspace of Fock-space operators. On that subspace \(-i\operatorname{ad}_S\) is self-adjoint for the Hilbert–Schmidt inner product, with spectrum contained in \([-2\sigma,2\sigma]\). Functional calculus therefore gives exactly the source's integral, including its factor \(i\):

\[
[S,A]=i\int\widehat f_\sigma(t)e^{tS}Ae^{-tS}\,dt.
\]

Simultaneous unitary conjugation preserves the column norm \(\|(A_j)\|_{\mathrm c}=\|\sum_jA_j^\dagger A_j\|^{1/2}\). Minkowski proves the factor \(4\sigma\). Nested commutators stay quadratic, so the iteration used for two derivatives is valid. The proof never applies the small one-particle spectral interval to arbitrary Fock-space operators.

## Gaussian moment

The orthogonal normal restriction cannot increase the variance of \(v^\dagger Y_Iv\), so it is at most \((2Nr)^{-1}\). The Hermitian matrix net bound at radius \(1/4\) gives the threshold \(u/2\), net cardinality at most \(9^{2N}\), and nine matrices with two Gaussian tails. This reproduces source equation (12).

For \(z=\sqrt r\,a\) and \(z_0^2=16\log9\), the exponent satisfies

\[
N(2\log9-z^2/4)\le-z^2/4
\]

for every \(N\ge2\) and \(z\ge z_0\). Integration yields

\[
\mathbb Ez^2\le16\log9+72/9^4<36,
\qquad
\mathbb Ez^4\le(16\log9)^2
+576(4\log9+1)/9^4<1300.
\]

Both bounds are uniform in the block sizes and hold on the complete Gaussian space; no cutoff or smallness assumption on \(S\) is used.

## Kinetic estimate

The quarter-period rotation is correctly normalized:

\[
S_j=\frac{i}{2r}e^{i\pi F_0/(2r)}B_je^{-i\pi F_0/(2r)}.
\]

The full estimate \(\sum_jB_j^2\le240Nd\) therefore gives \(R_0^2\le60Nd/r^2\). The scalar Gaussian derivative has zero real cross term with the anti-Hermitian logarithmic derivative of the unitary, for every fixed slow fermion vector.

Differentiating the Duhamel integral and using the family bound gives \(\|K\|_{\mathrm c}\le R_0\), \(\|K'\|_{\mathrm c}\le2\sigma R_0\), and \(\|K''\|_{\mathrm c}\le16\sigma^2R_0/3\). Hence

\[
|g''|\le2\|K'\|_{\mathrm c}^2
+2\|K\|_{\mathrm c}\|K''\|_{\mathrm c}
\le\frac{56}{3}\sigma^2R_0^2.
\]

The first derivative at zero is odd in \(Y\), so its Gaussian average vanishes. The integral Taylor factor \(1/2\), the kinetic prefactor \(1/(2N)\), and the bound on \(R_0^2\) give \(280d\mathbb E\sigma^2/r^2\). Since \(\mathbb E\sigma^2\le18^2\cdot36/r^3\), this is exactly \(3\,265\,920d/r^5\). The retained term is \(8h/r^2\), using the compressed coefficient square \(64Nh\).

## Fermion estimate and completion

Unitary integral Taylor remainders on the one-particle space give the two bounds

\[
4d\frac{(2\sigma)^4r}{4!}
=\frac83dr\sigma^4,
\qquad
4d\frac{(2\sigma)^3\|k_Y\|}{3!}
=\frac{16}{3}d\|k_Y\|\sigma^3.
\]

Their sum is bounded by \(8d\|k_Y\|^4/r^3\). No exponential of a Fock-space norm occurs. All retained total odd degrees in \(Y\) average to zero. For the even term,

\[
\frac12[[F_0,S],S]+[F_1,S]
=\frac34[F_1,S],\qquad
P_F[F_1,S]P_F=-P_FF_1^2P_F/r.
\]

Thus the retained fermion shift is \(-24h/r^2\). The remainder is at most \(8\cdot18^4\cdot1300d/r^5=1\,091\,750\,400d/r^5\). Pointwise unitarity preserves every scalar multiplication expectation, including the entire quartic and harmonic potentials. Combining the quartic \(+7h/r^2\), kinetic \(+8h/r^2\), and fermion \(-24h/r^2\) gives \(-9h/r^2\), with total absolute error

\[
(3\,265\,920+1\,091\,750\,400)d/r^5
=1\,095\,016\,320d/r^5<2\cdot10^9d/r^5.
\]

The estimate is uniform over normalized slow fermion vectors. Polarization, or the norm formula for self-adjoint matrices, gives the claimed two-sided compression operator norm.

## Domain and scope

At fixed rank, successive derivatives of \(e^{S(Y)}\) are finite sums of unitary Duhamel integrals with fixed insertions \(S_j\). They are bounded in \(Y\), so their product with the Gaussian is Schwartz and belongs to the frozen form domain. Pointwise unitarity proves the exact isometry; equivariance follows from the covariance of \(F_0\) and \(F_1\) under the block stabilizer. Common scalar cutoffs preserve the isometry after scalar normalization. For a sufficiently large fixed separation, the Gaussian tail estimate and polynomial derivative bounds give the stated vanishing frozen cutoff error as rank grows.

This supplies a rank-uniform bound for the finite exponential, rather than only its formal second derivative. It does not include the physical slow derivatives, orbit kinetic term, or normal-coordinate connection. Those missing terms matter at order \(r^{-2}\); the source explicitly excludes a physical negative-energy or improved thermal-exponent conclusion. No mathematical correction is required.
