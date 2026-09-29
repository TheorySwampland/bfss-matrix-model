# Mixed Yukawa review

This review checks [mixed Yukawa gain](mixed-yukawa-gain.md), including its exact susceptibility, orbital character normalization, finite-tilt estimate, energy and entropy arithmetic, and final Gaussian Clifford example. Equations (1)–(12) pass. The result proves an extensive Yukawa gain and a strict mixed-state energy improvement for the single-matrix tilt. It does not prove the corresponding gain for the full nine-matrix tilt or a vanishing energy threshold.

The repository instruction, [entry](../ENTRY.md), [complete problem](../input/problem.md), [Gram entropy](gram-entropy.md), and relevant [normalized quartic control](normalized-quartic-control.md#full-mixed-state-estimate) estimates were read. No source note or canonical output was edited. The susceptibility was checked independently before the source note was written. The reviewer also proposed the orbital route during that check; this document is a fresh audit of that route's written proof, with direct normalization and arithmetic checks, rather than a second independent discovery of the route.

## Susceptibility check

For the exact CAR convention \(\{\psi_r^a,\psi_s^b\}=\delta_{rs}\delta_{ab}\), expand

\[
\sum_a(Q_r^a)^2
=-\frac14\sum_{a,b,c,e,f}f^{abc}f^{aef}
\psi_r^b\psi_r^c\psi_r^e\psi_r^f.
\]

The exterior degree-four coefficient is the Jacobi combination. Single contractions produce a symmetric coefficient against an antisymmetric degree-two Clifford product. Both contributions vanish. Double contractions leave

\[
\frac18\sum_{a,b,c}(f^{abc})^2=\frac{Nd}{4}.
\]

This computation concerns operators in the physical \(16d\)-Majorana algebra. It never tensors together hypothetical irreducible one-flavor Hilbert spaces, so it remains valid when \(d\) is odd.

The normalized full singlet projection is invariant under flavor \(SO(16)\). A signed permutation realizes any permutation of the quadratic \(Q_r\), because changing the sign of an entire flavor leaves \(Q_r\) unchanged. Thus every distinct-flavor contraction is the same. Annihilation by the total gauge generator gives

\[
16\frac{Nd}{4}+240c_N=0,
\qquad c_N=-\frac{Nd}{60}.
\]

For a gamma matrix of signature \((8,8)\), the squared signed sum has expectation

\[
16\frac{Nd}{4}-16c_N=\frac{64Nd}{15}.
\]

The adjoint color representation and the vector representation of \(\operatorname{Spin}(9)\) each have a unique invariant bilinear tensor. Consequently the full two-point coefficient is \(64N/15\), and the Gaussian variance \(1/(2N\omega)\) gives

\[
L_N''(0)=\frac{96d}{5\omega},
\qquad L_{1,N}''(0)=\frac{32d}{15\omega}.
\]

The pointwise first moment vanishes by color covariance between singlets. All factors in source equations (1)–(4) agree with the exact Hamiltonian convention.

## Representation check

Each eight-real-flavor sector contains \(8d\) Majoranas, an even number for every rank, and gives \(\mathcal R_4=\bigwedge(\mathbb C^4\otimes\mathrm{adj})\). The two sectors commute at the level of their even gauge generators. In the decomposition \(\mathcal R_4=\bigoplus_\lambda\mathbb C^{m_\lambda}\otimes V_\lambda\), each multiplicity pair for \(V_\lambda\otimes V_{\lambda^*}\) contributes exactly one gauge singlet. There is no factor \(\dim V_\lambda\) in its singlet multiplicity.

For the normalized invariant vector \(\Omega_\lambda\), put \(A=Q_+(X)\). The second generator is \(-A^{\mathsf T}\), so the exponential of the difference acts as \(e^{-\tau A}\otimes e^{-\tau A^{\mathsf T}}\). Its overlap is exactly

\[
\frac{\operatorname{Tr}_{V_\lambda}e^{-2\tau A}}{\dim V_\lambda}.
\]

This checks both the factor two in the character argument and the dimension denominator. An overall generator sign is harmless after centered Gaussian integration.

On a singlet, \((Q_+^a-Q_-^a)\Omega=2Q_+^a\Omega\). Taking squared norms and summing \(a\) gives \(4C_2(\lambda)\), even though applying a single generator need not preserve the singlet subspace. Thus the mean Casimir is

\[
\sum_\lambda p_\lambda C_2(\lambda)=\frac{16Nd}{15}.
\]

## Orbital normalization check

The compact orbital character identity is stated with its measure normalization in [Cowling–Martini–Müller–Parcet, Section 4, equation (4.1)](https://link.springer.com/article/10.1007/s00208-018-01799-9). The Hermitian formula used in the source also admits a direct determinant check, which removes any ambiguity from the \(2\pi\) convention of that reference.

Let \(Y\) have eigenvalues \(y_i\) with zero sum, write \(\ell_i=\lambda_i+\rho_i\), and use \(\Delta(y)=\prod_{i<j}(y_i-y_j)\). With roots of squared length two,

\[
\rho_i=\frac{N+1-2i}{2},
\quad \Delta(\rho)=\prod_{k=1}^{N-1}k!,
\quad \dim V_\lambda=\frac{\Delta(\ell)}{\Delta(\rho)}.
\]

The Weyl character formula has denominator

\[
\det(e^{\rho_i y_j})=\prod_{i<j}2\sinh\frac{y_i-y_j}{2}.
\]

The normalized unitary orbital integral is the HCIZ formula, in the normalization of [McSwiggen, equation (2)](https://arxiv.org/html/1712.03995v3#S1.E2):

\[
I_\ell(Y)=\left(\prod_{k=1}^{N-1}k!\right)
\frac{\det(e^{\ell_i y_j})}{\Delta(\ell)\Delta(y)}.
\]

Dividing the Weyl character by its dimension therefore gives precisely

\[
\frac{\chi_\lambda(e^Y)}{\dim V_\lambda}
=I_\ell(Y)\prod_{i<j}
\frac{(y_i-y_j)/2}{\sinh((y_i-y_j)/2)}.
\]

The expression extends continuously through repeated eigenvalues. Unitary and special-unitary conjugation give the same orbit for these traceless matrices. This verifies source equation (7) without a residual \(2\pi\), root-length, or orbit-mass factor.

For an explicit rank-two check, take \(Y=y\sigma_3/\sqrt2\) and spin \(j\). The normalized character is

\[
\frac{\sinh((2j+1)y/\sqrt2)}{(2j+1)\sinh(y/\sqrt2)}.
\]

The orbit radius is \(\sqrt2(j+1/2)\). Its normalized spherical exponential integral, multiplied by \((y/\sqrt2)/\sinh(y/\sqrt2)\), gives exactly that character. The quadratic Casimir is \(2j(j+1)\), as required by \(\operatorname{Tr}(t^at^b)=\delta_{ab}\).

## Gaussian lower bound check

An elementary coefficient proof of the needed scalar inequality is

\[
\frac{\sinh z}{z}
=\sum_{k\ge0}\frac{z^{2k}}{(2k+1)!}
\le\sum_{k\ge0}\frac{z^{2k}}{6^k k!}
=e^{z^2/6}.
\]

Here \((2k+1)!\ge6^k k!\) follows by induction. Also

\[
\sum_{i<j}(y_i-y_j)^2=N\sum_i y_i^2
\]

for a traceless \(Y\). The reciprocal Weyl factor is therefore bounded below by \(e^{-N\operatorname{Tr}Y^2/24}\), with the inequality in the required direction.

After setting \(Y=-2\tau X\), the exponent of the original color Gaussian changes from \(-N\omega|X|^2\) to \(-N(\omega+\tau^2/6)|X|^2\). Completing the square in exactly \(d\) directions gives

\[
(1+s)^{-d/2}
\exp\frac{\tau^2|\lambda+\rho|^2}{N(\omega+\tau^2/6)},
\qquad s=\frac{\tau^2}{6\omega}.
\]

The orbit has fixed squared norm \(|\lambda+\rho|^2=C_2(\lambda)+Nd/12\). Its Weyl-vector contribution is \(ds/[2(1+s)]\), which combines with the Gaussian determinant to produce exactly the correction in source equations (9)–(10). All integrands are positive, so changing the order of the Gaussian and orbit integrations is justified directly. Jensen uses the actual normalized singlet probabilities \(p_\lambda\), with no dimension-dependent loss.

As an additional normalization check, at \(N=2\) the exact Gaussian character average is

\[
g_j(\tau)=\frac1{2j+1}\sum_{m=-j}^j e^{u m^2}(1+2u m^2),
\qquad u=\frac{\tau^2}{\omega}.
\]

This follows by integrating the radial three-dimensional Gaussian. Its leading coefficient is \(u j(j+1)=\tau^2C_2(j)/(N\omega)\), matching (9). A standard-library calculation, run with \(uv\), also compared this exact expression with the claimed lower bound for \(j=0,1/2,\ldots,8\) and \(u\in\{10^{-4},10^{-2},1/4,1,4\}\); all 85 comparisons passed. This finite check supplements the proof and does not establish rank uniformity by itself.

## Finite-tilt and arithmetic check

Since \(\log(1+s)-s/(1+s)=\int_0^s t(1+t)^{-2}\,dt\le s^2/2\), for \(0\le u\le1/4\) the lower bound divided by \(d\) is at least

\[
\frac{16u}{15(1+u/6)}-\frac{u^2}{144}
\ge\left(\frac{128}{125}-\frac1{576}\right)u.
\]

The coefficient exceeds one by \(1603/72000\). The secant inequality for a convex logarithmic moment-generating function then gives \(L'_{1,N}(\tau)\ge L_{1,N}(\tau)/\tau\), proving source equation (11). No differentiation of a lower bound is used.

At \(\omega=2\), the untilted coefficient in Gram entropy is \(27/4+9m^2/8\), and the kinetic and quartic derivative coefficients cancel, leaving \(-1+\tau m^2/8\). For \(\tau=1/64\) and \(0\le m\le1\), this coefficient has the sign needed to insert the lower bound on \(L'_{1,N}\). The negative contribution has magnitude at least \(511d/65536\). Using \(e<3\), the positive quadratic contribution is at most \(5d/1536\). Exact rational subtraction gives

\[
\frac{511}{65536}-\frac5{1536}
=\frac{893}{196608}
=\frac1{256}+\frac{125}{196608}.
\]

The entropy penalty from the single-matrix Gram bound is exactly

\[
\frac{20\tau^2}{3\omega}=\frac5{6144}.
\]

Thus both inequalities in source equation (12) hold with the stated rank and mass ranges. The earlier Gaussian form-domain argument in Gram entropy applies to this same family; this audit introduces no new state-domain assumption.

For completeness, put \(b_m=27/4+9m^2/8-1/256\). The stated spectral-count consequence is the explicit inequality

\[
\operatorname{rank}\mathbf1_{[0,du]}(H_{N,m})
\ge\left(1-\frac{b_m}{u}\right)M_Ne^{-5d/6144},
\qquad u>b_m.
\]

It follows from the established positivity of \(H_{N,m}\), the mean-energy bound, and \(\|\rho_{1,1/64}\|\le e^{5d/6144}/M_N\). For positive mass the spectral rank is finite. This consequence retains a positive energy threshold.

For positive mass and \(\beta>0\), the Gibbs variational inequality also gives the explicit pressure witness

\[
\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}}
\ge\log M_N-d\left(\frac5{6144}+\beta b_m\right).
\]

## Limitation check

The final example is a valid obstruction to inferring full-tilt gain from the listed abstract properties alone. The operators \(A_i=ic_0c_i\) are self-adjoint, satisfy \(A_i^2=I\), and anticommute for distinct indices. Hence \(\widetilde F^2=\kappa^2|g|^2I\); normalized full fermion trace removes its odd part and gives \(\mathbb E\cosh(\kappa\tau|g|)\). There are enough Majoranas because \(9d+1\le16d\).

Its susceptibility is \(9d\kappa^2=96d/(5\omega)\). With \(D=9d\), the inequality

\[
|g|\le\frac{\sqrt D}{2}+\frac{|g|^2}{2\sqrt D}
\]

and the Gaussian square moment-generating function yield the displayed upper bound. The final scalar step uses \(-\log(1-a)\le a+a^2\) for \(0\le a\le1/2\). Applying the secant bound at \(\tau\) and \(2\tau\) gives exactly \(\widetilde L_N'(\tau)\le2\kappa\sqrt D+2\kappa^2\tau\) in the stated range. In the convention \(q(h)=c^{\mathsf T}hc/4\), the nonzero entries are \(h_{0i}=2i\kappa g_i\) and \(h_{i0}=-2i\kappa g_i\), so \(\|h\|=2\kappa|g|\).

The example uses full fermion trace and lacks the BFSS color and singlet structure. Its one-particle norm also grows with rank. The source explicitly preserves these distinctions. Neither this example nor the positive orbital result establishes a full nine-matrix gain or refutes one. The proposed warning against an unproved compression-Jensen comparison is appropriate.
