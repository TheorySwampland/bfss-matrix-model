# Soft current Yukawa transfer

The full transverse Yukawa commutator of the globally filtered three-creation primitive has a stronger color contraction than the generic Clifford-bandwidth estimate. Its norm is bounded by \(C N^{3/2}\|Y\|_{\rm HS}/R\). Thus its actual Gibbs expectation is controlled by the already available normalized radius moment, without an additional matrix operator-norm or orbital-weight moment.

Combining this estimate with coherent-state transfer gives a complete positive actual-Gibbs bound for the specified global filtered three-creation channel. The resulting mass-integrable envelope requires \(R(s)=s^{-\alpha}\) with \(\alpha>1/2\). That restriction is stronger than the kinetic requirement and does not automatically overlap a spectral-cover argument using windows below the mass length.

The [entry](../ENTRY.md) was read in full. The primitive and source are those of [soft spectral coherent current](soft-spectral-coherent-current.md). The coefficient estimate is the [weighted cubic vertex contraction](cubic-primitive-direction.md); no fermion Hilbert–Schmidt norm is substituted for a fermion operator norm.

## Full transverse commutator

Let \(D_R(X_1)\) be the globally smooth anti-Hermitian primitive, with commuting probe

\[
v(X_1)=\left[Rf((X_1-\theta I)/R)\right]_0.
\]

Let \(Y=(Y_2,\ldots,Y_9)\) be any eight traceless Hermitian matrices, and define

\[
\|Y\|_{{\rm HS},8}^2=\sum_{i=2}^9\operatorname{Tr}Y_i^2,
\qquad F_\perp(Y)=\sum_{i=2}^9F_i(Y_i).
\tag{1}
\]

There is a constant depending only on the fixed filters, probe and sixteen-spin multiplicity such that

\[
\boxed{
\|[F_\perp(Y),D_R(X_1)]\|
\le C_{\phi,f}\frac{N^{3/2}}R\|Y\|_{{\rm HS},8}.
}
\tag{2}
\]

The norm on the left is on the full original fermion module. Equation (2) holds at every \(X_1\), including changes of filter rank, and for arbitrary noncommuting \(Y_i\). It does not assume a transverse tube, a fast occupation estimate, or a frozen Gibbs state.

The prefactor in (2) is essential. Replacing \(\|Y\|_{\rm op}\) by \(\|Y\|_{\rm HS}\) in the generic bandwidth bound would keep \(N^2\) and lose the desired rank normalization. Here the inserted color matrix is contracted before estimating the fermion operator.

## Cubic leg contraction

Use the endpoint functions from the soft spectral note,

\[
L_t=\Phi_1(X_1)e^{t(X_1-\theta I)},\qquad
M=\Phi_2(X_1),\qquad
U_t=\Phi_3(X_1)e^{-t(X_1-\theta I)}.
\]

They satisfy

\[
\|L_t\|_{\rm op},\ \|U_t\|_{\rm op}\le e^{-2Rt},
\qquad \|M\|_{\rm op}\le1.
\tag{3}
\]

For one fixed spin orientation write \(Q_t\) for the exterior cubic color chain

\[
\operatorname{Tr}_{\rm color}
\bigl(L_t\Psi_\gamma M\Psi_\gamma U_t\Psi_\beta\bigr),
\tag{4}
\]

with its original creation ordering. Its norm is at most \(C N^{3/2}e^{-4Rt}\). A single-color-matrix insertion has the sharper norm

\[
\boxed{
\|Q_t[H\text{ at one vertex}]\|
\le C N e^{-4Rt}\|H\|_{\rm HS}.
}
\tag{5}
\]

Equation (5) is the weighted vertex Gram theorem, with the other vertex functions treated as contractions. It also applies to changed spin labels and overlapping color rectangles: exterior CAR decoupling into three independent leg copies, followed by creation/annihilation expansion, costs a fixed numerical factor only.

The quadratic Yukawa action on one matrix fermion has the form

\[
[F_i(Y_i),\Psi_\alpha]
=\sum_\delta (\Gamma^i)_{\alpha\delta}
\operatorname{ad}_{Y_i}\Psi_\delta,
\tag{6}
\]

up to the harmless common phase set by the Hermitian color convention. The coefficient norm is unchanged by that phase. This is a color commutator and a finite spin rotation, rather than a pure gauge rotation of the entire primitive.

Applying (6) to the three fermion legs of (4) gives two endpoint insertions per leg. For example, the first leg produces the vertex factors \(L_tY_i\) and \(Y_iM\). Their Hilbert–Schmidt norms are bounded by the corresponding contraction norms times \(\|Y_i\|_{\rm HS}\). Every term retains the full decay \(e^{-4Rt}\) from (3). The finite spin sum and (5) therefore give

\[
\boxed{
\|[F_i(Y_i),Q_t]\|
\le C N e^{-4Rt}\|Y_i\|_{\rm HS}.
}
\tag{7}
\]

Quadratic fermion commutators preserve Clifford grade. Thus the exterior form in (4) and (7) retains the cancellations of lower-grade contractions; none is discarded separately.

## Slow leg contraction

For \(\zeta_\beta=v\cdot\psi_\beta\), the same one-particle action gives a Majorana linear combination with color coefficient \([Y_i,v]\). Trace removal in the definition of \(v\) yields

\[
\|v\|_{\rm HS}\le R\sqrt N\|f\|_\infty,
\qquad
\|v\|_{\rm op}\le2R\|f\|_\infty.
\tag{8}
\]

Consequently, with a numerical constant absorbing the fixed spin normalization,

\[
\boxed{
\|\zeta_\beta\|\le C R\sqrt N,
\qquad
\|[F_i(Y_i),\zeta_\beta]\|
\le C\|[Y_i,v]\|_{\rm HS}
\le C R\|Y_i\|_{\rm HS}.
}
\tag{9}
\]

The second inequality uses \(\|[Y_i,v]\|_{\rm HS}\le2\|v\|_{\rm op}\|Y_i\|_{\rm HS}\). It does not estimate the transverse matrix by its operator norm.

Each primitive term is a constant multiple of

\[
\int_0^\infty t\,Q_t\zeta_\beta\,dt,
\]

or its adjoint. The ordinary derivation rule, (7) and (9) bound both terms in

\[
[F_i,Q_t\zeta_\beta]
=[F_i,Q_t]\zeta_\beta+Q_t[F_i,\zeta_\beta]
\]

by \(C R N^{3/2}e^{-4Rt}\|Y_i\|_{\rm HS}\). Since

\[
\int_0^\infty t e^{-4Rt}\,dt=\frac1{16R^2},
\]

integration proves the one-direction version of (2). Summing the eight directions and using Cauchy–Schwarz costs at most \(\sqrt8\), which is included in \(C_{\phi,f}\).

## Gaussian smoothing

For the Gaussian-smoothed primitive

\[
D_{R,\sigma}(X_1)
=\int D_R(X_1-Z)\,d\gamma_\sigma(Z),
\qquad \sigma^2=\frac aN,
\]

the transverse Yukawa operator is independent of the integration variable. The pointwise bound (2) is uniform in \(X_1-Z\). Hence

\[
\boxed{
\|[F_\perp(Y),D_{R,\sigma}(X_1)]\|
\le C_{\phi,f}\frac{N^{3/2}}R\|Y\|_{{\rm HS},8}
}
\tag{10}
\]

for every smoothing scale. This step does not introduce a new cutoff derivative or a change of Gibbs state.

## Actual Gibbs radius estimate

Define the transverse mass observable and its normalized expectation by

\[
W_\perp=\frac N2\sum_{i=2}^9\operatorname{Tr}X_i^2,
\qquad
w_{\perp,N}=\frac{\langle W_\perp\rangle_{\beta,s}}{N^2}.
\tag{11}
\]

Applying (10) pointwise on the full fermion module, and then thermal Cauchy–Schwarz, gives the positive actual-state estimate

\[
\boxed{
\frac{|\langle[F_\perp,D_{R,\sigma}]\rangle_{\beta,s}|}{N^2}
\le\frac{C_{\phi,f}}{R\sqrt N}
\left\langle\Bigl(\sum_{i=2}^9\operatorname{Tr}X_i^2\Bigr)^{1/2}\right\rangle_{\beta,s}
\le\frac{C_{\phi,f}\sqrt{2w_{\perp,N}}}R.
}
\tag{12}
\]

This replaces the previously unknown weighted operator-amplitude moment by an already defined normalized radius moment. It is valid in the actual original singlet Gibbs density with all slow–fast correlations present.

Let \(\mathcal A_R=[F_1,D_R]\), \(t_N=\langle T\rangle/N^2\), and choose \(a=R^{-1}\) in the coherent-state transfer theorem. Combining its exact kinetic and source-smoothing estimates with (12) proves

\[
\boxed{
\frac{|\langle\mathcal A_R\rangle_{\beta,s}|}{N^2}
\le C_{\phi,f}
\left[
\frac{\sqrt{t_N}}{R^2}
+R^{-3/2}
+\frac{\sqrt{w_{\perp,N}}}{R}
\right].
}
\tag{13}
\]

All remainders in the stationarity identity for this filtered channel are included in (13). The kinetic term includes the mixed orbital charge and moving frame. The smoothing source error is retained. The final term is the complete transverse Yukawa commutator, not a selected frozen return.

## Mass envelope and coverage boundary

Write \(L(s)=1+\log(1/s)\) for \(0<s\le1\). The established [thermal kinetic estimate](dressed-majorana-kinetic.md) and [positive mass-energy bound](exterior-supercharge-current.md#uniform-interior-estimate) have the form

\[
t_N\le C s^{-1/2}L(s)^{1/2},
\qquad
w_{\perp,N}\le\frac{\langle W\rangle}{N^2}
\le C\frac{L(s)}s,
\tag{14}
\]

on the stated compact positive temperature interval. For \(R(s)=s^{-\alpha}\), equation (13), divided by \(s\), therefore has the rank-uniform envelope

\[
\boxed{
\frac{|\langle\mathcal A_{R(s)}\rangle|}{N^2s}
\le C_{\phi,f}
\left[
s^{2\alpha-5/4}L(s)^{1/4}
+s^{3\alpha/2-1}
+s^{\alpha-3/2}L(s)^{1/2}
\right].
}
\tag{15}
\]

The full right-hand side is integrable at zero for \(\alpha>1/2\). The kinetic term alone needs only \(\alpha>1/8\), and the smoothing term only \(\alpha>0\). It is the radius-controlled transverse Yukawa term that imposes the stronger restriction.

This is the first complete positive bound here for the specified global filtered three-creation channel. It does not prove an integrable cover of the complete current. In particular, an argument that requires spectral windows \(R(s)<s^{-1/2}\), or a bounded core contribution proportional to \(sR(s)^2\), cannot use the same exponent \(\alpha>1/2\) without an additional estimate. A finite or averaged filter cover also has to retain its overlap, source reconstruction and remaining current components.

The next possible improvement would retain the transverse commutator or potential weights, or polarize the fast fermions with the full relative center vector, so that the final term in (13) is smaller than the global radius bound. Neither improvement is assumed in (15). The original low-temperature proposition remains undecided.
