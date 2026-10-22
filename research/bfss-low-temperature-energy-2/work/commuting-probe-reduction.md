# Commuting probe reduction

The complete mass-response current can be replaced by a weak current of an exactly commuting matrix-valued probe, with an error integrable in the squared mass and uniform in rank. The proof combines the existing unbounded Hilbert–Schmidt commuting approximation with the actual Gibbs Ward identity. It discards no matrix tail and requires no separated-cluster cover. The selected probe need not be differentiable: its current is defined by the Ward pairing, or equivalently as a limit of complete smooth currents. Bounding that remaining weak current is still open.

The [entry](../ENTRY.md) was read in full. The finite-matrix approximation is the theorem in the earlier unit's [valley commuting approximation](../../bfss-low-temperature-energy/work/valley-commuting-approximation.md). Its recorded proof is used here without a new independent audit. The actual Ward and moment inputs are [spectral center probe](spectral-center-probe.md#source-estimate) and [relative commutator source](relative-commutator-source.md). This note adds their global composition and treats the regularity distinction explicitly.

## Geometric field

Use the original traceless Hermitian matrices and set

\[
\tau_N=N^{-1}\operatorname{Tr},\qquad
w(X)=\frac{W(X)}{N^2}=\frac12\sum_I\tau_N(X_I^2),\qquad
v(X)=\frac{V(X)}{N^2}=\frac12\sum_{I<J}\|[X_I,X_J]\|_{2,N}^2.
\tag{1}
\]

Let

\[
a=\frac1{13122}.
\]

For \(w>0\), apply the cited approximation theorem to \(A_I=X_I/\sqrt{2w}\). Its ordered commutator parameter is exactly

\[
\varepsilon=\left(\sum_{I,J}\|[A_I,A_J]\|_{2,N}^2\right)^{1/2}
=\frac{\sqrt v}{w}.
\tag{2}
\]

After rescaling, it gives traceless Hermitian matrices \(C_I(X)\) with

\[
[C_I,C_J]=0,\qquad
\|C_I\|_{2,N}\le\|X_I\|_{2,N},\qquad
\boxed{\frac{W_{X-C}}{N^2}\le4096\,w^{1-2a}v^a.}
\tag{3}
\]

Here \(W_e=(N/2)\sum_I\operatorname{Tr}e_I^2\). At \(X=0\) take \(C=0\); at \(v=0\) take \(C=X\). Formula (3) is valid also when \(\varepsilon\ge1\), using the scalar-trace branch of the cited construction. Since the original matrices are traceless, that branch is zero.

The construction can be chosen Borel and gauge equivariant. In each finite spectral pinching step, enumerate the distinct eigenvalue breakpoints in increasing order, test the midpoints of the complementary shift intervals, and choose the first acceptable midpoint. The acceptance cost is an invariant finite Hilbert–Schmidt expression. Spectral projections, the radial square root, and scalar block means are defined without an eigenvector basis. The recursive choices have fixed finite depth and the same invariant tie rule. Thus they commute with simultaneous conjugation. Internal degeneracies need no choice of vectors. This establishes a measurable equivariant field, not a continuous or smooth one.

## Weak complete current

Let \(\rho_{N,\beta,s}\) be the actual positive-mass physical Gibbs density, and write its Duhamel inner product as \((\cdot,\cdot)_{\beta,s}\). For an equivariant field \(b\), put

\[
C_{b,\alpha}=\sqrt N\,b_I^a\Gamma^I_{\alpha\gamma}\psi_\gamma^a,
\qquad C_\alpha=C_{X,\alpha}.
\]

The CAR give \(C_{b,\alpha}^2=W_b\). Hence for any measurable equivariant field satisfying \(\langle W_b\rangle<\infty\), the continuous functional

\[
\boxed{\mathcal K_{N,\beta,s}(b)
=\frac{\beta s}{16N^2}\sum_{\alpha=1}^{16}
(C_\alpha,C_{b,\alpha})_{\beta,s}}
\tag{4}
\]

is well defined. Duhamel Cauchy–Schwarz, followed by the equal-time quadratic bound, yields

\[
\frac{|\mathcal K(b)-\mathcal K(c)|}{s}
\le\beta\sqrt{\langle w\rangle\,
\frac{\langle W_{b-c}\rangle}{N^2}}.
\tag{5}
\]

For smooth fields in the established Ward domain, \(\mathcal K(b)=k_N(b)\), where

\[
k_N(b)=\frac1{16N^2}\sum_\alpha
\left\langle i[Q_\alpha,C_{b,\alpha}]\right\rangle,
\qquad \mathcal K(X)=j_N.
\tag{6}
\]

The supercharge in (6) is the full original one. Thus (4) extends the complete current; it does not retain only a potential or horizontal piece.

There is also a direct smooth approximation interpretation of (4) for the field \(C\). At fixed \(N,\beta,s>0\), convolve \(C\) in the finite-dimensional Cartesian matrix space with a smooth compactly supported radial approximate identity. The kernel is invariant under conjugation, so the smoothed fields \(C^{(\delta)}\) remain equivariant and traceless. The norm contraction in (3) gives at most linear growth, uniformly for \(0<\delta\le1\), with an additional fixed additive constant. Lebesgue differentiation and the absolutely continuous positive-mass Gibbs position marginal give convergence almost everywhere. The finite second moment then gives

\[
\lim_{\delta\downarrow0}\langle W_{C^{(\delta)}-C}\rangle=0.
\tag{7}
\]

Smooth radial cutoffs may be inserted before applying the Ward identity and removed using the same positive-mass moment argument. Equations (5)–(7) prove

\[
\mathcal K(C)=\lim_{\delta\downarrow0}k_N(C^{(\delta)}).
\tag{8}
\]

The convergence here is at fixed rank and positive mass. No uniform derivative bound or uniform rate for this mollification is asserted or required for the estimate below. The smoothed fields generally fail to commute exactly. Conversely, the Borel field \(C\) commutes exactly, but an ordinary commutator \([Q_\alpha,C_{C,\alpha}]\) has not been defined on its own operator domain. Formula (8) must not be used to erase derivative contributions.

## Integrable actual-state error

For \(0<s\le1\), put \(\ell(s)=\log(e/s)\). The actual Gibbs estimates, uniformly on a compact positive \(\beta\)-interval, are

\[
\langle w\rangle\le C\frac{\ell(s)}s,
\qquad
\langle v\rangle\le C s^{-1/2}\ell(s)^{1/2}.
\tag{9}
\]

Since \((1-2a)+a<1\), Hölder's inequality with a third constant factor gives

\[
\begin{aligned}
\frac{\langle W_{X-C}\rangle}{N^2}
&\le4096\,\langle w\rangle^{1-2a}\langle v\rangle^a\\
&\le C s^{-1+3a/2}\ell(s)^{1-3a/2}.
\end{aligned}
\tag{10}
\]

Combining (5) and (10) proves

\[
\boxed{
\frac{|j_N-\mathcal K_{N,\beta,s}(C)|}{s}
\le C s^{-1+1/17496}\ell(s)^{1-1/17496}.
}
\tag{11}
\]

The constant is independent of rank. In particular, for \(0<\sigma\le1\),

\[
\sup_N\int_0^\sigma
\frac{|j_N-\mathcal K_{N,\beta,s}(C)|}{s}\,ds
\le C\sigma^{1/17496}\ell(\sigma)^{1-1/17496}
\longrightarrow0.
\tag{12}
\]

The same field may be used at two temperatures. Applying (11) at both temperatures gives the corresponding integrable error in their signed current difference. The numerical exponent is very small; its significance is strict mass integrability, not a useful numerical convergence rate.

## Remaining correlation

This result reduces the complete actual mass-response source to a commuting-valued weak probe on the original configuration space. It does not replace the Gibbs measure by a measure on commuting matrices, change the Hamiltonian, or eliminate off-diagonal fluctuations. In particular, \([C_I,C_J]=0\) gives no identity \([X_I,C_J]=0\), and the full current continues to involve the original interacting supercharge.

The [dense commuting-cloud obstruction](commuting-cloud-cover.md) still prevents inferring a thin separated block cover merely from commuting approximation. The [macroblock reset](macroblock-vacuum-compression.md) remains a local comparison with a transverse-width and neutral-slow support hypothesis. Neither follows from (3).

The [nearest commuting projection](nearest-commuting-projection.md) supplies a canonical alternative with no larger approximation error. It is almost everywhere the gradient of a convex invariant scalar, with exact gauge normality and a nonnegative quartic force. Its scalar current contact is nevertheless at least \((N^2+8N-9)/2\), so angular and Yukawa cancellation remains necessary.

The next missing statement is the necessary signed temperature cancellation for \(\mathcal K_{N,\beta,s}(C)/s\), or a suitable bound after the prescribed first rank limit and removal of rank-suppressed Cartan terms. The [actual fixed-rank infrared calculation](weak-commuting-infrared-current.md) now excludes an absolute mass-integrable estimate at every finite rank and proves \(\mathcal K_{2,\beta,s}(C)\to9/8\). Its signed two-temperature integral does converge at rank two. Smooth source geometry, collective current stationarity, or another actual Gibbs argument would have to establish the appropriate ordered estimate. Equations (11)–(12) settle the approximation error only; the original ordered thermal limits and their low-temperature coefficient remain unproved.
