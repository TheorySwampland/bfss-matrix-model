# Quartic transport bound

This note proves a rank-uniform quartic-energy bound for the full nine-matrix Yukawa tilt in [the problem](../input/problem.md). The argument controls the normalized position measure directly. It does not estimate projected Duhamel terms by an unnormalized exponential numerator.

Let \(\rho_*\) be any nonzero positive operator on the physical finite fermion space, normalized by \(\operatorname{Tr}\rho_*=1\), and let

\[
w_\tau(X)=\operatorname{Tr}_{\mathcal F}(\rho_*e^{-\tau F(X)}),
\qquad
d\nu_\tau=Z_\tau^{-1}w_\tau\,d\mu_\omega,
\qquad
d\mu_\omega\propto e^{-N\omega\sum_I\operatorname{Tr}X_I^2}\,dX.
\tag{1}
\]

Here \(\omega>0\), \(F\) is the exact Yukawa term, and initially the matrices are traceless. The density \(\rho_*\) may depend on rank. In particular it can be the normalized projection onto all fermion singlets, or the invariant pure Gaussian vacuum used in [correlated control](correlated-control.md). The position marginal of the corresponding normalized vector or mixture is precisely (1).

**Theorem.** There is a numerical constant \(C\), independent of rank, the initial fermion density, and the parameters, such that

\[
\boxed{
\mathbb E_{\nu_\tau}V_B
\le \frac{C N^2}{\omega^2},
\qquad N\ge2,\quad
|\tau|\le\frac{\sqrt\omega}{144}.
}
\tag{2}
\]

More strongly, all moments of the matrix operator norms are bounded uniformly in rank, and so is \(\mathbb E_{\nu_\tau}e^{q\sqrt\omega\max_I\|X_I\|}\) for every fixed \(q\ge0\). This concerns a linear exponential, not arbitrary quadratic exponential moments. The theorem keeps the original normalization in (1). Its small fixed interval of tilt is independent of rank; it is not a shrinking \(N^{-1}\) perturbation interval.

The entry and complete problem were read. The proof has three steps: a relative spin-representation estimate, a scalar Lipschitz extension, and a bounded-drift Gaussian comparison. All three passed the [independent review](quartic-transport-review.md).

## Relative spin estimate

Put \(c=\sqrt2\psi\), so \(\{c_i,c_j\}=2\delta_{ij}\). Write

\[
F=q(h),\qquad q(k)=\frac14c^{\mathsf T}kc,
\qquad h^{\mathsf T}=-h,\quad h^*=h.
\]

For a complex skew matrix \(k\), singular-value decomposition and \(\|c(u)\|\le\sqrt2\|u\|\) give the safe bound

\[
\|q(k)\|\le\frac12\|k\|_1.
\tag{3}
\]

The subscript \(1\) denotes the matrix trace norm. This estimate also applies when \(q(k)\) is not self-adjoint. The canonical anticommutation relations give

\[
e^{s q(h_0)}q(k)e^{-s q(h_0)}
=q(e^{s h_0}ke^{-s h_0}).
\tag{4}
\]

There is no scalar term in (4). Suppose \(\|h_0\|\le B\), write \(\delta h=h-h_0\), and let \(a=|\tau|/2\). For either sign \(\eta\), the relative operator

\[
U(s)=e^{s\eta q(h)}e^{-s\eta q(h_0)}
\]

satisfies the right differential equation

\[
U'(s)=U(s)K(s),\qquad
K(s)=e^{s\eta q(h_0)}\eta q(\delta h)e^{-s\eta q(h_0)}.
\]

Equations (3)–(4) imply

\[
\|K(s)\|\le\tfrac12 e^{2sB}\|\delta h\|_1,
\qquad
\|U(a)\|,\ \|U(a)^{-1}\|
\le \exp\left[\frac{e^{2aB}-1}{4B}\|\delta h\|_1\right].
\]

The value at \(B=0\) is understood by continuity. Apply this to every vector in a spectral decomposition of \(\rho_*\), using
\(w_\tau(h)=\|e^{-\tau q(h)/2}\rho_*^{1/2}\|_{\rm HS}^2\). The result is the relative, normalized comparison

\[
\boxed{
|\log w_\tau(h)-\log w_\tau(h_0)|
\le \frac{e^{|\tau|B}-1}{2B}\|h-h_0\|_1.
}
\tag{5}
\]

Only the one-particle norm of the reference \(h_0\) enters the exponential. The many-body norm of \(F(h_0)\) can grow as \(N^2\) and is not used. The other point \(h\) is unrestricted. Rank deficiency of \(\rho_*\), including a pure state or a singlet projection, causes no problem because the norm comparison holds for every vector.

For the actual Yukawa coefficient, the spin factor has dimension sixteen and the color factor is the adjoint action. If \(Y_I\) are Hermitian matrices with \(\max_I\|Y_I\|\le R\), then

\[
\|h(Y)\|\le18R.
\]

On the full matrix space, \(\operatorname{ad}(A)=A\otimes1-1\otimes A^{\mathsf T}\). Restriction to traceless matrices can only reduce its trace norm, and the triangle inequality gives

\[
\|h(X)-h(Y)\|_1
\le32N\sum_{I=1}^9\|X_I-Y_I\|_1.
\tag{6}
\]

These bounds depend only on the specified coupling and CAR conventions.

## Scalar extension

Adjoin one independent scalar Gaussian center to each matrix, so that the nine matrices in this proof range over all Hermitian \(N\times N\) matrices with the density in (1). Their traceless parts have the original Gaussian law. Both \(F\) and \(V_B\) are independent of these centers, so their normalized expectations remain exactly the same. This enlargement is an integration device, not a change of the BFSS ensemble.

Put

\[
A_R=\{X:\max_I\|X_I\|\le R\},
\qquad f(X)=\log w_\tau(X),
\qquad d_1(X,Y)=\sum_I\|X_I-Y_I\|_1,
\]

and set

\[
L_R=16\frac{e^{18R|\tau|}-1}{18R}.
\]

The function \(f\) is continuous, real, and finite everywhere. Equations (5)–(6) show that

\[
|f(X)-f(Y)|\le NL_R d_1(X,Y)
\quad\text{whenever }Y\in A_R,
\tag{7}
\]

even if \(X\) is outside the set. Define the infimum extension

\[
\Phi(X)=\inf_{Y\in A_R}
\{f(Y)+NL_Rd_1(X,Y)\}.
\tag{8}
\]

Compactness of \(A_R\) makes the infimum finite. The triangle inequality and (7) give all three needed properties:

\[
\Phi\ge f\ \text{everywhere},\qquad
\Phi=f\ \text{on }A_R,\qquad
|\Phi(X)-\Phi(Y)|\le NL_Rd_1(X,Y).
\tag{9}
\]

In particular \(\Phi(0)=0\). It has at most linear growth, and

\[
d\widetilde\nu=\widetilde Z^{-1}e^\Phi d\mu_\omega
\]

is a well-defined probability measure with all polynomial moments. Its weak matrix gradients obey

\[
\|\nabla_{X_I}\Phi\|\le NL_R
\quad\text{almost everywhere},
\tag{10}
\]

by duality between trace norm and operator norm. No convexity of \(f\) or \(\Phi\) is assumed.

## Bounded-drift coupling

Here is a useful elementary comparison. Suppose a scalar potential \(\Phi\) on nine Hermitian matrices is globally Lipschitz and satisfies \(\|\nabla_{X_I}\Phi\|\le NL\). Then there is a coupling of

\[
X\sim \widetilde Z^{-1}e^{\Phi(X)-N\omega\sum_I\operatorname{Tr}X_I^2}\,dX
\quad\text{and}\quad G\sim\mu_\omega
\]

such that

\[
\boxed{\quad
\max_I\|X_I-G_I\|\le\frac{L}{2\omega}
\quad\text{almost surely}.\quad}
\tag{11}
\]

To prove it first take a smooth mollification of \(\Phi\). Convolution preserves (10), and its gradient is globally Lipschitz. In orthonormal real Hermitian coordinates, consider the Langevin equation

\[
dX_I(t)=\left[-2\omega X_I(t)+N^{-1}\nabla_{X_I}\Phi(X(t))\right]dt
+\sqrt{2/N}\,dB_I(t).
\tag{12}
\]

The density above is invariant: insertion into the adjoint generator, or integration by parts against a compactly supported smooth function, gives zero. The smooth drift is globally Lipschitz, with a bounded perturbation of \(-2\omega X\), so its solution is nonexplosive and the invariant initial law gives a stationary process.

Variation of constants yields

\[
X_I(t)=e^{-2\omega t}X_I(0)
+\sqrt{2/N}\int_0^t e^{-2\omega(t-s)}\,dB_I(s)
+\frac1N\int_0^t e^{-2\omega(t-s)}\nabla_{X_I}\Phi(X(s))\,ds.
\]

Let \(G_I(t)\) be the first two terms, equivalently the unforced Ornstein–Uhlenbeck process driven by the same Brownian motion with \(G_I(0)=X_I(0)\). Then \(\|X_I(t)-G_I(t)\|\le L/(2\omega)\) for every \(t\). The law of \(G(t)\) converges to the Gaussian law \(\mu_\omega\), whose coordinate variance is \(1/(2N\omega)\). A weakly convergent subsequence of the joint stationary/Gaussian laws gives (11). For a nonsmooth globally Lipschitz \(\Phi\), use smooth mollifications. Their uniform linear growth supplies dominated convergence of the invariant densities and tightness of these couplings, proving the same statement in the limit.

For completeness, Gaussian operator-norm tails here require no large-rank limit. A \(1/4\)-net of the complex unit sphere can be chosen with at most \(9^{2N}\) points. For every Hermitian matrix,
\(\|G\|\le2\max_{v\text{ in net}}|v^*Gv|\), and each quadratic form in the Gaussian ensemble has variance \(1/(2N\omega)\). A union bound over both signs and all nine matrices gives

\[
\mathbb P\left(\max_I\|G_I\|>s\right)
\le18\exp\left[-N\left(\frac{\omega s^2}{4}-2\log9\right)\right].
\tag{13}
\]

The right side may be replaced by its minimum with one. In particular the probability in (13) at \(s=6/\sqrt\omega\) is below \(0.002\) for every \(N\ge2\). It also proves uniform polynomial and fixed exponential moments of \(\sqrt\omega\max_I\|G_I\|\).

## Normalization and quartic energy

Choose

\[
R=8/\sqrt\omega,\qquad |\tau|\le\sqrt\omega/144.
\]

Then \(18R|\tau|\le1\), and

\[
L_R\le16|\tau|e^{18R|\tau|}
\le\frac e9\sqrt\omega<\sqrt\omega.
\]

Applying (11) and (13) therefore shows

\[
\widetilde\nu(A_R)
\ge\mathbb P\left(\max_I\|G_I\|\le R-\frac{L_R}{2\omega}\right)
>\frac12.
\tag{14}
\]

Since \(\Phi=f\) on \(A_R\),

\[
Z_\tau\ge\int_{A_R}e^f d\mu_\omega
=\widetilde Z\,\widetilde\nu(A_R).
\]

Together with \(f\le\Phi\), this proves the normalized measure comparison

\[
\boxed{\qquad d\nu_\tau\le2\,d\widetilde\nu.\qquad}
\tag{15}
\]

This is the step that avoids the extensive exponential normalization loss. It uses a lower bound for the auxiliary probability of the entire bounded region, not just a lower bound by the unperturbed singlet dimension.

Write \(M(X)=\max_I\|X_I\|\). Equations (11), (13), and (15) imply, for every nonnegative increasing function \(a\),

\[
\mathbb E_{\nu_\tau}a(M(X))
\le2\mathbb E_{\mu_\omega}
a\left(M(G)+\frac1{2\sqrt\omega}\right).
\tag{16}
\]

Thus all normalized spectral moments and every fixed exponential moment are controlled uniformly in rank. For the original traceless matrices, one may use \(\|X_I-\operatorname{Tr}(X_I)1/N\|\le2\|X_I\|\) when such a moment is desired.

Finally,

\[
\|[X_I,X_J]\|_{\rm HS}^2
\le4N\|X_I\|^2\|X_J\|^2,
\qquad
V_B=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2
\le72N^2M(X)^4.
\]

Taking \(a(s)=s^4\) in (16) proves (2). The numerical coefficient could be made explicit by integrating (13); its precise value is not needed here. No classical positive quartic-source moment-generating function or complex zero-free disk is assumed.

## Consequence and scope

For \(\rho_*=P_s/\operatorname{Tr}P_s\), (2) closes the previously missing planar boundedness of the quartic term of the full mixed tilt. Combined with [Gram entropy](gram-entropy.md), its kinetic, regulator, Yukawa, and entropy estimates now give a complete rank-uniform energy/entropy bound for every fixed \(\omega,m\) and every tilt in the interval above. This statement is weaker than a quadratic increment from the Gaussian quartic expectation. In particular the bound (2) alone does not prove that adding the full tilt decreases total energy.

The separate [normalized quartic theorem](normalized-quartic-control.md) uses (16), a singlet Ward identity, and a Gaussian Poisson identity to prove a quadratic increment for every initial fermion-singlet density. The pure Gaussian vacuum has a sharper score estimate and a strict total-energy improvement. Neither this variational family nor its improved quartic control proves a unique full thermal rank limit, finite ordered mass removal, or the required low-temperature coefficient.
