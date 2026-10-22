# Clifford bandwidth and actual current

Status: an operator bound on the transverse Yukawa remainder in the actual Gibbs identities for the two- and three-creation currents. The bound uses the degree of the Clifford polynomial and the newly proved full operator norms of their primitives. It retains the transverse matrix operator norm as an explicit scalar moment; no Hilbert–Schmidt-to-operator-norm replacement, fast-state factorization, occupation estimate, or vacuum-probability assumption is used.

On a region with bounded transverse matrix operator norm and growing longitudinal gaps, this interaction remainder has a rank-uniform mass-integrable envelope. The kinetic/frame remainder and global control of the amplitude moment remain separate requirements.

The [entry](../ENTRY.md) was reread in full. The primitive norm is proved by the CAR square in [cubic primitive norm](cubic-primitive-norm.md). The actual three-creation stationarity identity is recorded in [three-fast current dressing](three-fast-current-dressing.md).

## Operator bandwidth

Let \(F\) be a Hermitian quadratic fermion operator. Its adjoint action on the one-Majorana space has a Hermitian one-particle generator \(M\), with frequencies bounded by \(\|M\|_{\rm op}\). If \(D\) is a Clifford polynomial of degree at most \(k\), then
\[
t\longmapsto e^{itF}De^{-itF}
\]
is an operator-valued finite exponential polynomial with frequencies in
\([-k\|M\|_{\rm op},k\|M\|_{\rm op}]\).
Its norm is \(\|D\|\) for every real \(t\). The elementary Fourier-series derivative estimate proved in the cubic-norm note therefore gives

\[
\boxed{\|[F,D]\|\le k\|M\|_{\rm op}\|D\|.}
\tag{1}
\]

This is an operator-norm estimate. It does not use the many-body norm \(\|F\|\), which would be too large, or the normalized fermion trace of \(D^\dagger D\).

For the original transverse Yukawa operator \(F_\perp(X)\), the one-particle generator is
\[
M_\perp(X)=\sum_{i=2}^9\Gamma^i\otimes\operatorname{ad}_{X_i}.
\]
Put
\[
\mathcal A(X)^2=\left\|\sum_{i=2}^9X_i^2\right\|_{\rm op}.
\tag{2}
\]
The left-multiplication part of \(M_\perp\) factors as the row
\((\Gamma^2,\ldots,\Gamma^9)\) times the column
\((X_2,\ldots,X_9)^{\mathsf T}\), with norms \(\sqrt8\) and \(\mathcal A(X)\). Right multiplication has the same bound. Thus

\[
\|M_\perp(X)\|_{\rm op}\le2\sqrt8\,\mathcal A(X).
\]

Both \(D_2\) and \(D_3\) have Clifford degree four: their two-creation or three-creation fast factor is multiplied by a slow bivector or a slow Majorana, respectively. Equation (1) proves the pointwise bound

\[
\boxed{
\|[F_\perp(X),D_j(X_1)]\|
\le16\sqrt2\,\mathcal A(X)\|D_j(X_1)\|,
\qquad j=2,3.
}
\tag{3}
\]

The matrices in (2) need not commute.

## Three-creation application

For exactly three ordered blocks, let every adjacent cross gap be at least \(g(X_1)>0\), and define
\[
\Lambda_3(X_1)=\frac{\|v(X_1)\|_{\rm HS}}{\sqrt N\,g(X_1)}.
\]
The full-state CAR estimate is
\[
\|D_3(X_1)\|
\le\frac{\sqrt2}{3\sqrt3}\Lambda_3(X_1)\frac{N^2}{g(X_1)}.
\]
It allows unequal ranks and noncentral spectra inside the three blocks. Substitution into (3) gives

\[
\boxed{
\frac{\|[F_\perp,D_3]\|}{N^2}
\le\frac{32}{3\sqrt3}\,
\frac{\Lambda_3\mathcal A}{g}.
}
\tag{4}
\]

Let \(\rho_{N,\beta,s}\) be the actual original singlet Gibbs density, and let \(\chi(X)\) be a smooth real gauge-invariant cutoff supported inside this chart. Because (4) is pointwise on the full fermion module, its actual Gibbs consequence is

\[
\boxed{
\frac{|\langle\chi^2[F_\perp,D_3]\rangle_{\beta,s}|}{N^2}
\le\frac{32}{3\sqrt3}
\left\langle\chi^2\frac{\Lambda_3\mathcal A}{g}\right\rangle_{\beta,s}.
}
\tag{5}
\]

In particular, the positive moment from the three-fast dressing note satisfies

\[
\boxed{
h_{3,N}
=\frac1{N^4}\left\langle
\bigl(\chi^2[F_\perp,D_3]\bigr)^2\right\rangle
\le\frac{1024}{27}
\left\langle\chi^4\frac{\Lambda_3^2\mathcal A^2}{g^2}\right\rangle.
}
\tag{6}
\]

This replaces an unknown high-degree fermionic moment by an explicit bosonic amplitude moment. The square in (6) is positive because \(D_3\) is anti-Hermitian.

## Two-creation application

For two separated blocks with a block-central probe of jump \(q\), put
\[
\Lambda_2=\frac{|q|}{g}.
\]
The exact varying-gap pair primitive and its full operator estimate are given in [two-fast current dressing](two-fast-current-dressing.md). The estimate is
\[
\|D_2\|\le\frac{\sqrt5}{2}\Lambda_2\frac{N^2}{g}.
\]
Consequently the corresponding actual interaction remainder obeys

\[
\boxed{
\frac{\|[F_\perp,D_2]\|}{N^2}
\le8\sqrt{10}\,\frac{\Lambda_2\mathcal A}{g},
\qquad
h_{2,N}\le640
\left\langle\chi^4\frac{\Lambda_2^2\mathcal A^2}{g^2}\right\rangle.
}
\tag{7}
\]

The source identity here uses the varying-gap primitive, including the internal longitudinal Yukawa frequencies. It does not restrict the actual Gibbs measure to an exactly central, measure-zero configuration.

## Local envelope

Suppose the cutoff is supported where
\[
g(X_1)\ge R(s),\qquad
\Lambda_j(X_1)\le\Lambda_*,\qquad
\mathcal A(X)\le A_*,
\]
with \(A_*,\Lambda_*\) independent of rank. Writing \(p=\langle\chi^2\rangle\le1\), (5) and (7) give
\[
\frac{|\langle\chi^2[F_\perp,D_j]\rangle|}{N^2s}
\le\frac{C_j\Lambda_*A_*p}{sR(s)},
\qquad
C_3=\frac{32}{3\sqrt3},\quad C_2=8\sqrt{10}.
\tag{8}
\]

For \(R(s)=s^{-\alpha}\), every \(\alpha>0\) makes this interaction envelope integrable at zero mass, uniformly in rank. More generally the same conclusion holds whenever
\(\Lambda_*(s)A_*(s)/(sR(s))\) is integrable.

This conclusion concerns the interaction part of the actual stationarity identity. If \(\chi\) depends on transverse coordinates to enforce the amplitude condition, the exact kinetic term is
\[
[T,\chi^2D_j]=-\frac i{2N}\sum_{i,a}
\{P_i^a,\partial_{ia}(\chi^2D_j)\}.
\tag{9}
\]
All cutoff, orbit, and frame derivatives remain in (9). They have not been made small by (8).

The original radius-energy estimate gives only
\(\mathcal A^2\le\sum_{i>1}\operatorname{Tr}X_i^2\),
whose known expectation can grow like \(N\) at fixed mass. It therefore does not supply the rank-uniform operator-norm moment needed to use (5) globally. Neither broad spectral-band coverage nor the scalar exterior cutoff alone establishes the amplitude hypothesis above.

One component of the kinetic problem now has a separate operator estimate. The [fermion Casimir bandwidth](fermion-casimir-bandwidth.md) argument proves
\(\|[C_{U(S)},D]\|\le136(N-1)\|D\|\)
for degree at most four and every embedded unitary subgroup. A rectangular sum of root-charge squares is a difference of three such Casimirs. The actual varying-gap weight \((\lambda_a-\lambda_b)^{-2}\) is a positive Laplace and layer-cake mixture of these rectangular sums. Consequently the pure fermionic part \(K_{\rm F}\) of the cross-block orbital kinetic operator satisfies, throughout a separated chart,
\[
\|[K_{\rm F},D]\|
\le204\|D\|\sum_{p<q}g_{pq}^{-2},
\]
where \(g_{pq}\) is the minimum gap between blocks \(p,q\). No residual-invariance or equal-gap assumption enters this bound. For the actual two-block primitive it gives
\[
\frac{\|[K_{\rm F},D_2]\|}{N^2}
\le102\sqrt5\,\frac{\Lambda_2}{g^3}.
\]
For three ordered blocks whose adjacent gaps are at least \(g\), the outer gap is at least \(2g\), so the corresponding result is
\[
\frac{\|[K_{\rm F},D_3]\|}{N^2}
\le153\sqrt{\frac23}\,\frac{\Lambda_3}{g^3}.
\]
These pointwise bounds also control their actual Gibbs expectations, with the same scalar cutoff factors. The sharper constant \(34\sqrt5\) remains available for the residual-invariant pair primitive at a central common-gap background. The mixed bosonic gauge charge and horizontal derivatives in the actual chart remain in (9); estimating the pure fermionic term does not estimate that entire kinetic commutator.

## Derivative-square boundary

The cubic-norm note also proves the operator inequality
\[
\sum_{i=2}^9\sum_a
[B_{ia},D]^\dagger[B_{ia},D]
\le21504N\|D\|^2I,\qquad
B_{ia}=\partial_{x_i^a}F.
\tag{10}
\]
This is useful as a derivative estimate but does not by itself give a rank-uniform arbitrary-state oscillator completion. For the three-block primitive, its right side has scale \(N^5/g^2\).

Indeed, write a fast boson as
\(Y_\ell=(a_\ell+a_\ell^\dagger)/\sqrt{2N\Omega_\ell}\),
with \(\Omega_\ell\ge g\), and let \(L_\ell\) commute with these bosons. Completion of annihilation squares gives, for every \(\varepsilon>0\),
\[
\pm\sum_\ell Y_\ell L_\ell
\le\varepsilon K_b
+\sum_\ell\frac{L_\ell^2}{2\varepsilon N\Omega_\ell^2}.
\tag{11}
\]
Using only (10), a budget \(\langle K_b\rangle=N^2k_b\), and optimization of \(\varepsilon\) can still leave a normalized bound of order
\(N\sqrt{k_b}/g^2\).
Thus a coefficient-space Casimir estimate followed by this coarse energy completion does not replace (5), or establish the needed global Gibbs correlation estimate. The pointwise bandwidth bound retains the matrix geometry and avoids that particular extra rank factor on controlled amplitude regions.

The remaining target is the exact kinetic remainder (9) and actual control of the weighted amplitude moment outside those regions. No result here exchanges the prescribed limits or proves the low-temperature coefficient.

The subsequent [mixed orbit calculation](mixed-orbit-bandwidth.md) combines bosonic and fermionic Casimir bandwidth at fixed transverse representation, retaining its first highest-weight moment. It also gives an explicit physical \(SU(2)\) sequence for the actual pair primitive whose full kinetic commutator grows with relative angular frequency. The total nine-matrix Gauss constraint does not bound that transverse representation. Thus an actual Gibbs orbital estimate or a signed thermal cancellation is needed; a state-independent extension of the pure fermion bound is unavailable.
