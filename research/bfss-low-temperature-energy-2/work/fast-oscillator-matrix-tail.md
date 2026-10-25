# Fast oscillator matrix tail

The completed frozen fast oscillator has an operator-norm tail at the natural matrix width, without a logarithm of the rank. At exact scalar centers, the same estimate holds relative to the neutral partition function itself: the neutral position law is a positive mixture of centered Gaussians whose covariances are no larger than the full thermal covariance. For nearby noncommuting internal blocks, the estimate below is relative to the full completed trace; a neutral-normalized extension is not asserted.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The only operator input is the exact quadratic construction and coefficient bounds in [neutral fast oscillator heat](neutral-fast-oscillator-heat.md). The Gaussian estimate and the net argument are derived below. This is a frozen-parameter result, not a localization theorem for the actual interacting angular trace. The deduction has not undergone independent review.

## Ambient normalization

Consider a split of a rank-\(n\) block into ranks \(n_1,\ldots,n_k\), with \(\sum_i n_i=n\), inside a model whose kinetic and potential coefficients retain the ambient rank \(N\ge n\). Put

\[
\Delta=n^2-\sum_i n_i^2,
\qquad D_f=8\Delta,
\qquad r_* =\min_{i<j}|c_i-c_j|>0.
\tag{1}
\]

There is nothing to estimate for a trivial split. Let \(Y_I\), \(1\le I\le9\), be the Hermitian off-block normal matrices in the fixed spectral slice of the preceding note, and define

\[
M(Y)=\max_{1\le I\le9}\|Y_I\|_{\mathrm{op}}.
\tag{2}
\]

The fixed spectral-slice to perpendicular-slice map has configuration inverse norm at most \(\sigma^{-1}\), where \(0<\sigma\le1\) is the separating-axis cone parameter. In perpendicular normal coordinates alone one can set \(\sigma=1\). An orthogonal spatial rotation does not increase the bound used for any individual coordinate.

Write \(\widetilde H_b=E_v(b)^2-G(z_c)\) for the completed quadratic Hamiltonian. At the nearby block parameter \(b\), suppose the preceding note's dimension-independent perturbation parameter obeys \(0\le\theta\le1/2\). On each pair, after scaling physical normal coordinates \(z\) to \(Q=\sqrt{Nr_{ij}}\,z_\perp\), the bosonic phase-space matrix lies between

\[
(1-\theta)r_{ij}I\preceq G_{ij}\preceq(1+\theta)r_{ij}I.
\tag{3}
\]

The fermionic part is constant in the normal coordinates and factors out of the full normalized position law. Set

\[
g=(1-\theta)r_*,\qquad
c_\beta=\coth(\beta g/2).
\tag{4}
\]

## Thermal covariance

A positive bosonic quadratic Hamiltonian \(\frac12\Xi^{\mathsf T}G\Xi\) has a centered Gaussian position marginal. To obtain a bound directly, choose a real symplectic matrix \(S\) for which

\[
S^{\mathsf T}GS=D,
\]

where \(D\) contains each symplectic frequency twice. In the variables \(\Xi=S\eta\), the thermal covariance is

\[
\Gamma
=\frac12 S\coth(\beta D/2)S^{\mathsf T}.
\tag{5}
\]

This follows by multiplying the one-dimensional oscillator characteristic functions in the canonical variables \(\eta\). For the pair in (3), every frequency is in \([(1-\theta)r_{ij},(1+\theta)r_{ij}]\), as already obtained in the oscillator note. Moreover,

\[
G^{-1}=SD^{-1}S^{\mathsf T},
\qquad
SS^{\mathsf T}\preceq(1+\theta)r_{ij}G^{-1}
\preceq\frac{1+\theta}{1-\theta}I.
\]

Therefore

\[
\Gamma_{ij}\preceq
\frac{1+\theta}{2(1-\theta)}c_\beta I.
\tag{6}
\]

Undoing the factor \(\sqrt{Nr_{ij}}\) and the fixed slice map proves that the covariance of all physical normal coordinates jointly obeys

\[
\boxed{
\operatorname{Cov}_\beta(Y)
\preceq v I,
\qquad
v=\frac{1+\theta}{2\sigma^2Ng}c_\beta
\le\frac{3}{4\sigma^2Ng}c_\beta.
}
\tag{7}
\]

The coordinates here use an orthonormal real Hilbert–Schmidt basis of the normal matrix space. Pair frequencies need not be comparable to each other. The bound uses only their common lower bound and the uniform coefficient condition (3).

## Matrix tail

Let \(Y\) be any centered Hermitian Gaussian matrix whose coordinate covariance is at most \(vI\) on a real subspace of Hermitian \(n\times n\) matrices. For every unit vector \(u\in\mathbb C^n\), the real variable \(u^*Yu\) has variance at most \(v\): the orthogonal projection of \(uu^*\) onto that real subspace has Hilbert–Schmidt norm at most one.

A maximal \(1/4\)-separated set \(\mathcal V\) on the complex unit sphere has cardinality at most \(9^{2n}\), by disjoint-ball volume comparison in \(\mathbb R^{2n}\). It is a \(1/4\)-net. If \(u\) is a unit eigenvector for an eigenvalue of maximum magnitude and \(w\in\mathcal V\) lies within \(1/4\) of \(u\), then

\[
|u^*Yu-w^*Yw|\le2\|u-w\|\|Y\|_{\mathrm{op}}
\le\frac12\|Y\|_{\mathrm{op}}.
\]

Thus \(\|Y\|_{\mathrm{op}}\le2\max_{w\in\mathcal V}|w^*Yw|\). A Gaussian scalar tail and a union bound over the nine matrices give

\[
\boxed{
\Pr\{M(Y)>K\}
\le
\min\left\{1,
18\exp\left(2n\log9-\frac{K^2}{8v}\right)
\right\}.
}
\tag{8}
\]

No independence among the nine matrices is needed. Combining (7) and (8), with \(Z_{\mathrm{full}}=\operatorname{Tr}e^{-\beta\widetilde H_b}\), proves

\[
\boxed{
\frac{\operatorname{Tr}\left(
\mathbf1_{\{M>K\}}e^{-\beta\widetilde H_b}
\right)}{Z_{\mathrm{full}}}
\le\delta_{n,N}(K),
\qquad
\delta_{n,N}(K)=
\min\left\{1,
18\exp\left(2n\log9-
\frac{\sigma^2NgK^2}{6c_\beta}
\right)\right\}.
}
\tag{9}
\]

The inserted trace is positive even though the position cutoff need not commute with the Hamiltonian. On the central-torus-neutral space the completed operator equals \(E_v(b)^2\). Its orthogonal projection commutes with the Hamiltonian and with \(M\), so positivity also gives

\[
\operatorname{Tr}_{\mathrm{neutral}}\left(
\mathbf1_{\{M>K\}}e^{-\beta E_v(b)^2}
\right)
\le\delta_{n,N}(K) Z_{\mathrm{full}}.
\tag{10}
\]

Equation (10) is not the same as a neutral-normalized probability bound. The existing estimate \(Z_{\mathrm{full}}\le e^{C\Delta}\) would leave an extensive factor if used to change its denominator.

## Scalar-center neutral law

At exact scalar centers, that denominator loss can be avoided. Put \(\theta=0\), so \(g=r_*\). For a pair of blocks and a single complex transverse coordinate, let \(x\in\mathbb R^2\) be its two real perpendicular coordinates after the scaling by \(\sqrt N\). The central torus acts by the rotation \(R_\varphi\). The scalar oscillator Mehler kernel has twisted diagonal

\[
K_{\beta,r}(x,R_\varphi x)
=C_{\beta,r}
\exp\left[-
\frac{r(\cosh(\beta r)-\cos\varphi)}{\sinh(\beta r)}
|x|^2\right],
\qquad C_{\beta,r}>0.
\tag{11}
\]

This is a positive Gaussian. Its covariance is

\[
\frac{\sinh(\beta r)}{2r[\cosh(\beta r)-\cos\varphi]}I
\preceq\frac1{2r}\coth(\beta r/2)I.
\tag{12}
\]

The balanced fermion twisted trace on this pair is a positive prefactor times

\[
\left|
1+e^{-\beta r+i\varphi}
\right|^{16n_in_j}\ge0.
\tag{13}
\]

There are \(8n_in_j\) complex bosonic coordinates on the pair. Multiply (11) over those coordinates and over all pairs, multiply by the positive fermion character (13), and integrate over the effective central torus. This is exactly the neutral projection. After normalization, the resulting position law is a positive mixture of centered Gaussian laws, each satisfying (12).

After undoing the physical coordinate and slice maps, every component covariance is bounded by

\[
v_0I,
\qquad v_0=\frac{1}{2\sigma^2Ng}\coth(\beta g/2).
\tag{14}
\]

The proof of (8) applies to each component and hence to the mixture. Therefore the exact scalar-center neutral trace satisfies the stronger result

\[
\boxed{
\frac{\operatorname{Tr}_{\mathrm{neutral}}\left(
\mathbf1_{\{M>K\}}e^{-\beta E_v(c)^2}
\right)}{Z_{\mathrm{neutral}}(\beta,c)}
\le
\min\left\{1,
18\exp\left(2n\log9-
\frac{\sigma^2NgK^2}
{4\coth(\beta g/2)}\right)
\right\}.
}
\tag{15}
\]

Projection by the whole central torus is used; neutrality is not imposed separately on every pair. The positive mixture is special to the scalar-center completed oscillator in this derivation. For the nearby internal-block quadratic operator, possible mixed momentum-position coefficients and twisted phases have not been shown to preserve it.

## Natural width and limitation

On any range \(\beta g\ge b_0>0\), equations (9) and (15) give an exponentially small tail in \(n\) at

\[
\boxed{
K=B\sigma^{-1}\sqrt{\frac nN}\,g^{-1/2},
}
\tag{16}
\]

provided the numerical constant \(B\) is sufficiently large depending on \(b_0\). At the root \(n=N\), this is the width \(K\asymp g^{-1/2}\) used in the conditional rank budget. At an inherited subblock it displays the smaller ambient-coupling width explicitly. If \(\beta g\) can approach zero, the factor \(\sqrt{\coth(\beta g/2)}\) must be retained; it is not bounded in that regime.

These estimates also imply every fixed polynomial moment of \(M\), and a positive exponential moment of a sufficiently small multiple of \(\sigma^2NgM^2/c_\beta\), with an \(e^{Cn}\) bound. They do not provide an exponential moment of \(M^4\). For every nontrivial Gaussian component and every \(a>0\),

\[
\mathbb E e^{aM^4}=\infty,
\tag{17}
\]

because one nonzero matrix linear functional is a nondegenerate real Gaussian, is bounded in magnitude by a fixed multiple of \(M\), and already has an infinite positive quartic exponential moment.

Consequently the bounded-tube comparison cost \(\exp(C\beta\Delta K^4/\varepsilon)\) cannot be summed over unbounded Gaussian shells using (9) or (15). A proof for the actual interacting trace still has to retain or absorb the nonlinear positive square, control the moving slow coefficients and chart metric, and preserve the joint gauge constraint. The frozen natural-width tail establishes none of those transfers by itself.
