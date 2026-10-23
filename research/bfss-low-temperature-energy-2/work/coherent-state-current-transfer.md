# Coherent-state current transfer

A Gaussian smoothing of a globally defined fermionic primitive admits a positive estimate for its complete distinguished-matrix kinetic current in the actual Gibbs state. The estimate uses the operator norm of each directional derivative, rather than the larger sum of derivative squares. It includes all distinguished-matrix orbit and frame directions. No transverse orbital-weight moment is required.

The result below assumes explicit global bounds for the primitive and its source. Those bounds are verified for a concrete three-creation operator in [soft spectral coherent current](soft-spectral-coherent-current.md). They are not asserted for the hard spectral-chart primitives. The transverse Yukawa amplitude remains as an actual weighted Gibbs moment.

The [entry](../ENTRY.md) was read in full. The motivation is the rank loss in [mixed orbit bandwidth](mixed-orbit-bandwidth.md), together with the new directionally weighted CAR contraction in [cubic primitive direction](cubic-primitive-direction.md). The finite-width replacement in [flattened two-fast dressing](flattened-two-fast-dressing.md) still retains its chart and orbit derivatives; none is deleted in this argument.

## Global hypothesis

Write \(x=X_1\in\mathfrak{su}(N)\), with its real Hilbert–Schmidt coordinates, and set

\[
n=N^2-1,\qquad P=-i\nabla_x,\qquad
T_1=\frac{P^2}{2N}.
\]

Let \(B(x)\) be a globally defined, gauge-equivariant, anti-Hermitian multiplication operator of Clifford degree at most four. It acts only on the original fermion module and depends only on \(X_1\). Put

\[
\mathcal A(x)=[F_1(x),B(x)].
\tag{1}
\]

Thus \(\mathcal A\) is Hermitian. Fix a gap scale \(R>0\), and suppose the following bounds hold with constants independent of \(N\):

\[
\boxed{
\begin{aligned}
\sup_x\|B(x)\|&\le d_0\frac{N^2}{R},\\
\|dB(x)[h]\|&\le\ell_D\frac{N^{3/2}}{R^2}\,\|h\|_{\rm HS},\\
\|d\mathcal A(x)[h]\|&\le\ell_A\frac{N^{3/2}}R\,\|h\|_{\rm HS}.
\end{aligned}
}
\tag{2}
\]

The derivative bounds are directional operator-norm bounds, uniform over real Hermitian traceless \(h\). They are not estimates of a block matrix whose entries are products of different directional derivatives. In particular, no invalid implication from scalar-direction positivity to a positive operator-valued coefficient matrix is used.

Bounded smooth coefficients may be assumed first. The same proof applies to globally Lipschitz coefficients by smoothing and to sources of at most linear growth, using the positive-mass Gibbs moments. Compactness of the support is not required.

Let \(\rho=\rho_{N,\beta,s}\) be the actual singlet Gibbs density of the full original Hamiltonian, and put

\[
t_N=\frac{\langle T\rangle}{N^2},\qquad
\mathcal A_\perp(X)^2=
\left\|\sum_{i=2}^9X_i^2\right\|_{\rm op}.
\tag{3}
\]

The scalar amplitude \(\mathcal A_\perp\) is distinct from the source \(\mathcal A\) in (1).

## Partial coherent-state identity

For \(\sigma>0\), use the normalized coherent state in the \(n\) real \(X_1\) coordinates,

\[
\phi_{x,p}(y)
=(\pi\sigma^2)^{-n/4}
\exp\left[-\frac{|y-x|^2}{2\sigma^2}+ip\cdot(y-x)\right].
\tag{4}
\]

Its resolution of the identity uses \(dx\,dp/(2\pi)^n\). Regard the physical Gibbs density as a positive operator on the full Cartesian boson–fermion Hilbert space, extended by zero on the orthogonal complement of the singlet subspace. The partial coherent-state matrix

\[
\rho_H(x,p)=\langle\phi_{x,p},\rho\phi_{x,p}\rangle_{X_1}
\tag{5}
\]

is a positive trace-class operator on the remaining bosonic coordinates and the fermion module. Define \(d\mu(x,p)=dx\,dp/(2\pi)^n\). Then

\[
\int\operatorname{Tr}\rho_H\,d\mu=1,
\qquad
\int |p|^2\operatorname{Tr}\rho_H\,d\mu
=\langle P^2\rangle+\frac{n}{2\sigma^2}.
\tag{6}
\]

The coherent states need not be singlets. Positivity in (5) follows from positivity of the actual density, and the resolution of the identity is an identity on the ambient Hilbert space. Neither a gauge average of a signed path weight nor a conditional fast Gibbs density appears.

Let

\[
B_\sigma=e^{\sigma^2\Delta_x/4}B
=\int B(x-z)\,d\gamma_\sigma(z),
\qquad
d\gamma_\sigma(z)=(\pi\sigma^2)^{-n/2}e^{-|z|^2/\sigma^2}\,dz.
\tag{7}
\]

Thus each real coordinate of \(Z\sim\gamma_\sigma\) has variance \(\sigma^2/2\). Isotropic Gaussian convolution preserves gauge equivariance, anti-Hermiticity, and the Clifford-degree bound. In particular, \(B_\sigma\) preserves the physical singlet space.

The anti-Wick quantization of the matrix-valued symbol \(p\cdot\nabla B(x)\) is

\[
\int |\phi_{x,p}\rangle
\bigl(p\cdot\nabla B(x)\bigr)
\langle\phi_{x,p}|\,d\mu
=\frac12\sum_j\{P_j,\partial_jB_\sigma\}.
\tag{8}
\]

This identity can be checked directly without a pseudodifferential estimate. In its position kernel, set \(m=(y+z)/2\), \(r=y-z\). The product of coherent-state Gaussians is proportional to

\[
e^{-|m-x|^2/\sigma^2}e^{-|r|^2/(4\sigma^2)},
\]

and integration of \(p_j e^{ip\cdot r}\) gives \(-i\partial_{r_j}\delta(r)\). The even second Gaussian has vanishing derivative at \(r=0\). The remaining coefficient is precisely the convolution in (7), evaluated at the Weyl midpoint. This proves (8), including its factor of one half.

Consequently the full distinguished-matrix kinetic commutator has the exact expectation formula

\[
\boxed{
\langle[T_1,B_\sigma]\rangle
=-\frac iN\int
\operatorname{Tr}\left[\rho_H(x,p)\,
p\cdot\nabla B(x)\right]d\mu.
}
\tag{9}
\]

Every derivative of \(B\), including its orbit and frame derivative, occurs in (9).

## Positive kinetic estimate

For a positive matrix \(M\) and a Hermitian matrix \(K\), \(|\operatorname{Tr}MK|\le\|K\|\operatorname{Tr}M\). Apply this to \(M=\rho_H\) and \(K=-ip\cdot\nabla B\), then use (2) and (6). This gives

\[
|\langle[T_1,B_\sigma]\rangle|
\le\frac{\ell_DN^{3/2}}{NR^2}
\sqrt{\langle P^2\rangle+\frac{n}{2\sigma^2}}.
\tag{10}
\]

Choose

\[
\sigma^2=\frac aN,\qquad a>0.
\tag{11}
\]

Since \(\langle P^2\rangle=2N\langle T_1\rangle\le2N^3t_N\), (10) becomes

\[
\boxed{
\frac{|\langle[T_1,B_\sigma]\rangle|}{N^2}
\le\frac{\ell_D}{R^2}
\sqrt{2t_N+\frac{1-N^{-2}}{2a}}
\le\frac{\ell_D}{R^2}\sqrt{2t_N+\frac1{2a}}.
}
\tag{12}
\]

This is a positive actual-Gibbs estimate with the desired rank normalization. It avoids both an orbital highest-weight moment and a sum of derivative-square norms. The smoothing changes the primitive, so its source change must be retained.

## Exact source change

Linearity of \(F_1\) gives

\[
\begin{aligned}
[F_1(x),B_\sigma(x)]
&=\mathcal A_\sigma(x)+E_\sigma(x),\\
\mathcal A_\sigma&=e^{\sigma^2\Delta_x/4}\mathcal A,\\
E_\sigma(x)
&=\int[F_1(z),B(x-z)]\,d\gamma_\sigma(z).
\end{aligned}
\tag{13}
\]

Therefore the exact residual relative to the original source is

\[
\boxed{
\mathcal R_\sigma
=[F_1,B_\sigma]-\mathcal A
=(\mathcal A_\sigma-\mathcal A)+E_\sigma.
}
\tag{14}
\]

The third bound in (2), together with \(\mathbb E|Z|\le\sigma\sqrt{n/2}\), gives

\[
\boxed{
\frac{\|\mathcal A_\sigma-\mathcal A\|}{N^2}
\le\frac{\ell_A}{R}\sqrt{\frac a2}\,
\sqrt{1-N^{-2}}
\le\frac{\ell_A}{R}\sqrt{\frac a2}.
}
\tag{15}
\]

For the second term, the one-particle generator of \(F_1(z)\) has norm at most \(2\|z\|_{\rm op}\). Degree-four Clifford bandwidth yields

\[
\|[F_1(z),B(x-z)]\|
\le8\|z\|_{\rm op}\,\|B(x-z)\|.
\tag{16}
\]

The elementary Gaussian matrix estimate proved in the cubic-norm note is \(\mathbb E\|G\|_{\rm op}^2\le42N\), when the real coordinates of the traceless Hermitian Gaussian matrix \(G\) in a Hilbert–Schmidt orthonormal basis have unit variance. For the Gaussian in (7), this gives

\[
\mathbb E\|Z\|_{\rm op}^2\le21\sigma^2N=21a.
\]

Combining this with (2) and (16) proves

\[
\boxed{
\frac{\|E_\sigma\|}{N^2}
\le8d_0\frac{\sqrt{21a}}R,
\qquad
\frac{\|\mathcal R_\sigma\|}{N^2}
\le\left(\frac{\ell_A}{\sqrt2}+8\sqrt{21}\,d_0\right)
\frac{\sqrt a}R.
}
\tag{17}
\]

The second term in (17) uses the operator norm of a Gaussian matrix displacement, whose scale is \(\sqrt a\), rather than its Hilbert–Schmidt norm of scale \(\sqrt{Na}\). No actual-state operator-amplitude estimate is needed for this smoothing error.

Even without the source derivative hypothesis in (2), (12) and the first estimate in (17) control the smoothed source \(\mathcal A_\sigma\). They do not then estimate \(\mathcal A\) itself.

## Actual source estimate

All scalar bosonic potentials commute with \(B_\sigma\), and \([T_i,B_\sigma]=0\) for \(i>1\). Actual Gibbs stationarity and (14) give

\[
\boxed{
\langle\mathcal A\rangle
=-\langle[T_1,B_\sigma]\rangle
-\langle[F_\perp,B_\sigma]\rangle
-\langle\mathcal R_\sigma\rangle.
}
\tag{18}
\]

The fixed-positive-mass core and Gibbs moment arguments justify this identity. Gaussian smoothing has bounded derivatives of every positive order when \(B\) is bounded; a final scalar compact cutoff may first be inserted and then removed using those moments. Its removal is at fixed \(N\), \(s>0\), and \(\beta>0\), and is not itself a planar estimate.

Define the pointwise scalar weight

\[
d_\sigma(x)=\frac R{N^2}\|B_\sigma(x)\|,
\qquad 0\le d_\sigma\le d_0.
\tag{19}
\]

The full transverse one-particle bound \(\|M_\perp\|\le2\sqrt8\,\mathcal A_\perp\) and degree-four bandwidth imply

\[
\frac{|\langle[F_\perp,B_\sigma]\rangle|}{N^2}
\le\frac{16\sqrt2}{R}
\langle\mathcal A_\perp d_\sigma\rangle.
\tag{20}
\]

Thus the complete positive estimate is

\[
\boxed{
\begin{aligned}
\frac{|\langle\mathcal A\rangle|}{N^2}
\le{}&\frac{\ell_D}{R^2}\sqrt{2t_N+\frac1{2a}}\\
&+\left(\frac{\ell_A}{\sqrt2}+8\sqrt{21}\,d_0\right)
\frac{\sqrt a}R
+\frac{16\sqrt2}{R}
\langle\mathcal A_\perp d_\sigma\rangle.
\end{aligned}
}
\tag{21}
\]

The first term controls the complete kinetic expectation of the smoothed primitive, not only an intrinsic horizontal part. The scalar moment in the last line is taken in the actual original correlated Gibbs state. It may be replaced by \(d_0\langle\mathcal A_\perp\rangle\), but that coarser moment need not have a known uniform rank bound.

The smoothing parameter may be chosen separately at each mass. For example, \(a=R^{-1}\) gives the useful form

\[
\boxed{
\begin{aligned}
\frac{|\langle\mathcal A\rangle|}{N^2}
\le{}&\frac{\sqrt2\,\ell_D\sqrt{t_N}}{R^2}\\
&+\left(\frac{\ell_D+\ell_A}{\sqrt2}
+8\sqrt{21}\,d_0\right)R^{-3/2}
+\frac{16\sqrt2}{R}
\langle\mathcal A_\perp d_\sigma\rangle.
\end{aligned}
}
\tag{22}
\]

No derivative of \(a\) or \(R\) occurs in the fixed-mass stationarity identity.

## Rate and remaining requirement

Suppose the constants in (2) are uniform on the required temperature interval, and use the established virial estimate

\[
t_N\le C s^{-1/2}L(s)^{1/2}.
\]

For \(R(s)=s^{-\alpha}\), the first term of (22), divided by \(s\), is bounded by a constant times

\[
s^{2\alpha-5/4}L(s)^{1/4},
\]

which is integrable at zero when \(\alpha>1/8\). The smoothing term divided by \(s\) is integrable for every \(\alpha>0\). The last term is also integrable if the actual weighted amplitude \(\langle\mathcal A_\perp d_\sigma\rangle\) is uniformly bounded, or more generally has growth slower than \(s^{-\alpha}\) by a strictly positive power.

Application requires a globally smooth physical primitive and source satisfying (2), and actual control of the weighted transverse amplitude in (20). The [soft spectral construction](soft-spectral-coherent-current.md) supplies the first input for a filtered three-creation channel. A hard chart cutoff can violate the required directional bounds and cannot be ignored. Multiplying the primitive by a transverse amplitude cutoff introduces additional \([T_\perp,\chi]\) terms, so a bounded-amplitude tube cannot be inserted into (21) without retaining them.

The coherent-state argument is independent of a frozen fast marginal, planar factorization, a global fast-vacuum probability, or a bound on the transverse orbital highest weight. The separate [soft construction](soft-spectral-coherent-current.md) and [Yukawa contraction](soft-current-yukawa-transfer.md) complete the estimate for one globally filtered three-creation channel. These results do not supply a cover of the full current or decide the low-temperature proposition.
