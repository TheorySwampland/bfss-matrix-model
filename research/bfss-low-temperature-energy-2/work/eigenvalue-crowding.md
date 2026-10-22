# Eigenvalue crowding in the actual Gibbs state

This note proves a rank-uniform inverse-gap estimate for the one-matrix marginal of the **actual ordinary singlet Gibbs state**. It then bounds the resolvent of the full color inertia operator. No auxiliary Gaussian measure, phase replacement, restriction to commuting configurations, or assumed planar limit enters the estimates.

The decisive combination is scalar marginal kinetic control, the exact Vandermonde transform for Hermitian matrices, one-dimensional fermion exclusion, and the finite-mass thermal virial identity. Averaging the locations of the exclusion intervals removes an unnecessary diagonal-size term from the pair-gap estimate. The remaining Cartan-size term in the full-inertia estimate is subplanar.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [problem](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The old unit's [thermal-scaling result](../../bfss-low-temperature-energy/work/thermal-scaling.md) supplies the previously established logarithmic energy bound and thermal virial identity; the new marginal and exclusion argument is developed below.

## Statement

Let \(\rho\) be a normalized density matrix on the prescribed \(SU(N)\)-singlet Hilbert space, with

\[
\langle T_1\rangle_\rho<\infty,
\qquad
T_1=\frac1{2N}\sum_a(P_1^a)^2.
\]

Write \(\lambda_1,\ldots,\lambda_N\) for the unordered eigenvalues of the traceless Hermitian matrix \(X_1\). Expectation of a function of these eigenvalues means its ordinary position-space expectation under \(\rho\), including the trace over all remaining bosonic coordinates and all fermions.

**Theorem.** For every \(a>0\),

\[
\boxed{
\frac1{N^2}
\left\langle\sum_{i<j}
\frac1{(\lambda_i-\lambda_j)^2+a}\right\rangle_\rho
\le
2\sqrt3\,a^{-1/2}
\sqrt{\frac{\langle T_1\rangle_\rho}{N^2}}.
}
\tag{1}
\]

The constant is independent of \(N\), \(a\), and \(\rho\). In particular, no \(1/(Na)\) remainder is needed for the unordered-pair sum.

For a tuple \(X=(X_1,\ldots,X_9)\), define the positive real color operator on traceless Hermitian matrices by

\[
\mathcal I_X Y=\sum_{I=1}^9[X_I,[X_I,Y]].
\tag{2}
\]

With the ordinary trace on this \(N^2-1\) dimensional real color space, (1) gives

\[
\boxed{
\frac1{N^2}
\left\langle\operatorname{Tr}_{\rm ad}
(\mathcal I_X+a)^{-1}\right\rangle_\rho
\le
\frac{N-1}{N^2a}
+4\sqrt3\,a^{-1/2}
\sqrt{\frac{\langle T_1\rangle_\rho}{N^2}}.
}
\tag{3}
\]

Unlike the pair estimate, this comparison retains a Cartan term, because the single-matrix comparison operator has \(N-1\) zero modes.

## Scalar marginal

Choose a spectral decomposition \(\rho=\sum_\nu p_\nu|\Psi_\nu\rangle\langle\Psi_\nu|\). Set \(x=X_1\), and let \(y\) stand for the eight remaining traceless Hermitian matrices. Define

\[
G(x)^2=\sum_\nu p_\nu
\int\|\Psi_\nu(x,y)\|_{\mathcal F}^2\,dy.
\tag{4}
\]

This definition uses \(L^2\) representatives and is valid almost everywhere; it does not presume a pointwise kernel for an arbitrary trace-class operator. The function \(G\) is nonnegative and has \(L^2\) norm one on the real vector space \(\mathfrak{su}(N)_{\rm Herm}\).

Regard

\[
\Phi(x)=\bigl(\sqrt{p_\nu}\Psi_\nu(x,\cdot)\bigr)_\nu
\]

as a function with values in the Hilbert space
\(\ell^2_\nu\otimes L^2_y\otimes\mathcal F\). The assumption on \(T_1\) says that \(\Phi\) belongs to its vector-valued \(H^1\) space. Since \(G(x)=\|\Phi(x)\|\), the Hilbert-space norm chain rule and Cauchy–Schwarz give

\[
G\in H^1,\qquad
Q:=\int|\nabla_xG|^2\,dx
\le\sum_\nu p_\nu
\int|\nabla_x\Psi_\nu|^2\,dx\,dy
=2N\langle T_1\rangle_\rho.
\tag{5}
\]

At points where \(G=0\), the weak derivative is interpreted by approximation with \((\|\Phi\|^2+\varepsilon^2)^{1/2}-\varepsilon\); the integrated inequality survives \(\varepsilon\downarrow0\).

Every \(\Psi_\nu\) is a gauge singlet. Simultaneous conjugation acts orthogonally on \(x,y\), and unitarily on the fermion factor. A change of variables in \(y\) in (4) therefore proves

\[
G(UxU^\dagger)=G(x)
\quad(U\in SU(N)).
\tag{6}
\]

Thus the actual marginal has a conjugation-invariant scalar square root. This is where the full physical gauge constraint enters the proof.

## Vandermonde transform

Let

\[
\mathfrak h_0=\{z\in\mathbb R^N:\ \sum_i z_i=0\},
\qquad
\Delta(z)=\prod_{i<j}(z_i-z_j).
\]

Use the radial representative furnished by invariant disintegration; \(G(\operatorname{diag}z)\) below does not mean an arbitrary Sobolev restriction to a measure-zero set. Weyl integration gives a constant \(C_N>0\) such that

\[
\int G(x)^2\,dx
=C_N\int_{\mathfrak h_0}
\Delta(z)^2G(\operatorname{diag}z)^2\,d\sigma(z).
\]

Consequently

\[
\psi_0(z)=C_N^{1/2}\Delta(z)G(\operatorname{diag}z)
\tag{7}
\]

is a normalized antisymmetric wavefunction on \(\mathfrak h_0\), and its gap distribution is exactly the eigenvalue-gap distribution of the actual matrix marginal.

The kinetic identity is

\[
\int_{\mathfrak h_0}|\nabla_{\mathfrak h_0}\psi_0|^2\,d\sigma
=\int|\nabla_xG|^2\,dx=Q.
\tag{8}
\]

Here is a domain-level justification. First take a smooth compactly supported invariant \(G\). At a regular diagonal matrix its angular derivatives vanish, so Weyl integration identifies its matrix kinetic energy with

\[
C_N\int_{\mathfrak h_0}
\Delta^2|\nabla_{\mathfrak h_0}G(\operatorname{diag}z)|^2\,d\sigma.
\]

The polynomial \(\Delta\) is harmonic: its Laplacian would be an antisymmetric polynomial of degree two below that of \(\Delta\), whereas every antisymmetric polynomial is divisible by \(\Delta\). It is also translation invariant in the identity direction, so its full Euclidean Laplacian equals its Laplacian on \(\mathfrak h_0\). Expanding the gradient of \(\Delta G\) and integrating the cross term by parts therefore gives (8). There is no collision-boundary term because this calculation is on the whole hyperplane, not on a Weyl chamber.

An arbitrary invariant \(H^1\) function is approximated in \(H^1\) by smooth compactly supported invariant functions: ordinary smoothing and radial cutoff commute with conjugation, or one can Haar-average the approximants. Weyl integration is an \(L^2\) isometry, and the preceding kinetic identity for differences makes the transformed sequence Cauchy in \(H^1(\mathfrak h_0)\). This proves (7)–(8) for the \(G\) in (4).

To apply one-dimensional exclusion on \(\mathbb R^N\), introduce the orthogonal center coordinate \(z_{\rm c}=N^{-1/2}\sum_i z_i\), and tensor \(\psi_0\) with a normalized one-dimensional Gaussian having kinetic energy \(\varepsilon>0\). The resulting wavefunction \(\psi_\varepsilon\) is antisymmetric on \(\mathbb R^N\), has

\[
K_\varepsilon:=\sum_i\int|\partial_i\psi_\varepsilon|^2
=Q+\varepsilon,
\tag{9}
\]

and has the same pair-gap distribution as \(\psi_0\). The width of this auxiliary Gaussian has no physical significance. Because the gap distribution is independent of \(\varepsilon\), the final bound can be taken to \(\varepsilon\downarrow0\). This removes an otherwise unnecessary center-of-mass kinetic remainder.

## Local exclusion

Let \(\psi\) be any normalized antisymmetric \(H^1\) wavefunction on \(\mathbb R^N\), with total kinetic energy \(K=\sum_i\int|\partial_i\psi|^2\). Partition the line into intervals \(I_j\) of common length \(L>0\), and write \(n_j\) for the number of particle coordinates in \(I_j\).

Condition on which coordinates lie in a fixed interval and on the exterior coordinates. If exactly \(n\) coordinates are in the interval, the remaining wavefunction is antisymmetric on \(I^n\). Neumann boundary conditions impose no extra restriction on that slice. The sum of the lowest \(n\) one-particle Neumann eigenvalues is

\[
\frac{\pi^2}{L^2}\sum_{r=0}^{n-1}r^2
=\frac{\pi^2}{6L^2}n(n-1)(2n-1)
\ge\frac{\pi^2}{6L^2}(n^3-n).
\tag{10}
\]

The last inequality is equivalent to \(n(n-1)(n-2)\ge0\), valid for every integer \(n\ge0\). Integrating the conditional inequality, then summing over intervals, gives

\[
\boxed{
\mathbb E_\psi\sum_j n_j^3
\le N+\frac{6L^2}{\pi^2}K.
}
\tag{11}
\]

No derivative of an interval indicator appears: the kinetic integrals are partitioned over the corresponding domains and the Neumann variational inequality is applied to their \(H^1\) restrictions.

For each configuration, Cauchy–Schwarz gives

\[
\sum_jn_j^2
\le\sqrt{\left(\sum_jn_j\right)
\left(\sum_jn_j^3\right)}
=\sqrt{N\sum_jn_j^3}.
\]

Taking expectations, using concavity of the square root and (11), yields

\[
\mathbb E_\psi\sum_j\binom{n_j}{2}
\le\frac12\left[
\sqrt{N\left(N+\frac{6L^2}{\pi^2}K\right)}-N
\right].
\tag{12}
\]

The subtraction of \(N\) in this formula is important.

## Shifted interval count

Let

\[
P_\ell=\mathbb E_\psi\#\{i<j:\ |z_i-z_j|\le\ell\}.
\]

Use bins of length \(L=2\ell\), and average their origin uniformly over one period. For a pair at distance \(r\), the probability of occupying the same bin is \((1-r/L)_+\). Every pair with \(r\le\ell\) therefore has same-bin probability at least \(1/2\). Applying (12) for each bin origin gives

\[
\begin{aligned}
P_\ell
&\le
\sqrt{N\left(N+\frac{24\ell^2}{\pi^2}K\right)}-N\\
&\le\frac{2\sqrt6}{\pi}\ell\sqrt{NK}.
\end{aligned}
\tag{13}
\]

The second inequality uses \(\sqrt{1+x}-1\le\sqrt{x}\). This shifted-bin argument avoids counting isolated particles as close pairs and removes the additive \(N\) present in a fixed-bin/adjacent-bin estimate.

For each \(r\ge0\),

\[
\frac1{r^2+a}
=\int_r^\infty\frac{2\ell}{(\ell^2+a)^2}\,d\ell.
\]

Tonelli's theorem and (13) consequently imply

\[
\begin{aligned}
\mathbb E_\psi\sum_{i<j}\frac1{(z_i-z_j)^2+a}
&\le\frac{2\sqrt6}{\pi}\sqrt{NK}
\int_0^\infty\frac{2\ell^2}{(\ell^2+a)^2}\,d\ell\\
&=\sqrt6\,a^{-1/2}\sqrt{NK}.
\end{aligned}
\tag{14}
\]

Apply this to \(\psi_\varepsilon\), send \(\varepsilon\downarrow0\), and use \(Q\le2N\langle T_1\rangle_\rho\). Division by \(N^2\) proves (1).

## Full color inertia

Deterministically, \(\mathcal I_X\ge\operatorname{ad}_{X_1}^2\ge0\). Inversion reverses the positive-operator order after addition of \(a>0\). The spectrum of \(\operatorname{ad}_{X_1}^2\) on the real traceless Hermitian color space consists of \(N-1\) zeros and two copies of every \((\lambda_i-\lambda_j)^2\), \(i<j\). This remains a valid list at collisions, where some of the displayed pair eigenvalues also vanish. Hence

\[
\operatorname{Tr}_{\rm ad}(\mathcal I_X+a)^{-1}
\le\frac{N-1}{a}
+2\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+a}.
\tag{15}
\]

Taking expectations and using (1) proves (3). This is a statement about the full nine-matrix inertia, even though one scalar matrix marginal supplies its bound.

## Integrable actual-Gibbs estimate

Now take

\[
\rho_{N,s,\beta}
=Z_{N,\sqrt s}(\beta)^{-1}e^{-\beta H_{N,\sqrt s}},
\qquad s=m^2>0,\quad \beta>0,
\]

and define the physical normalized energy and kinetic expectation by

\[
u_N(\beta,s)=\frac{\langle H_{N,\sqrt s}\rangle}{N^2},
\qquad
\tau_N(\beta,s)=\frac{\langle T\rangle}{N^2}.
\]

At positive mass, the old form bound
\(H_{N,\sqrt s}\ge T+V+M_s/2-32(N^2-1)/s\)
and finite heat moments ensure that all expectations used above and below are finite. The scalar marginal argument therefore applies to the actual Gibbs density matrix.

Write \(U=\langle H\rangle\), \(\mathsf T=\langle T\rangle\), \(F=\langle V_F\rangle\), and \(\mu=\langle M_s\rangle\), where \(M_s=Ns\sum_I\operatorname{Tr}X_I^2/2\). The thermal virial identity gives

\[
\mathsf T=\frac23U-\frac12F-\frac13\mu.
\tag{16}
\]

It follows either by combining \(2\langle T\rangle=4\langle V\rangle+F+2\mu\) with the energy identity, or directly by differentiating the finite scalar dilation variational inequality at its minimum. This latter derivation requires no unbounded-commutator trace manipulation.

The pointwise fermion norm estimate and Cauchy–Schwarz give

\[
|F|\le
\sqrt{32N(N^2-1)}
\sqrt{\left\langle\sum_I\operatorname{Tr}X_I^2\right\rangle}
=8\sqrt{\frac{(N^2-1)\mu}{s}}.
\]

Supersymmetric positivity of the unregulated Hamiltonian implies \(0\le\mu\le U\). Thus (16) yields

\[
\boxed{
\tau_N(\beta,s)
\le\frac23u_N(\beta,s)
+4\sqrt{\frac{u_N(\beta,s)}s}.
}
\tag{17}
\]

This is stronger for small \(s\) than the immediate \(O(s^{-1})\) kinetic bound from square completion. That improvement is essential to the integrability below.

The actual scalar-regulated Gibbs state is rotation invariant, so \(\langle T_1\rangle=\langle T\rangle/9\). Set the spectral regularization parameter \(a=s\) in (1) and (3). They become

\[
\frac1{N^2}\left\langle
\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+s}
\right\rangle
\le\frac2{\sqrt3}s^{-1/2}\sqrt{\tau_N(\beta,s)},
\tag{18}
\]

and

\[
\frac1{N^2}
\left\langle\operatorname{Tr}_{\rm ad}(\mathcal I_X+s)^{-1}\right\rangle
\le\frac{N-1}{N^2s}
+\frac4{\sqrt3}s^{-1/2}\sqrt{\tau_N(\beta,s)}.
\tag{19}
\]

The old [logarithmic thermal-energy bound](../../bfss-low-temperature-energy/work/thermal-scaling.md#logarithmic-bound) says that for every compact inverse-temperature interval \(I\subset(0,\infty)\), there are \(C_I,s_I>0\) such that

\[
0\le u_N(\beta,s)
\le C_I[1+\log(1/s)],
\quad N\ge2,\ \beta\in I,\ 0<s<s_I.
\tag{20}
\]

Decrease \(s_I\) to at most one. Combining (17)–(20), and enlarging \(C_I\), proves the new actual-Gibbs bounds

\[
\boxed{
\frac1{N^2}\left\langle
\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+s}
\right\rangle
\le C_I s^{-3/4}[1+\log(1/s)]^{1/4},
}
\tag{21}
\]

\[
\boxed{
\frac1{N^2}
\left\langle\operatorname{Tr}_{\rm ad}(\mathcal I_X+s)^{-1}\right\rangle
\le\frac{N-1}{N^2s}
+C_I s^{-3/4}[1+\log(1/s)]^{1/4}.
}
\tag{22}
\]

The integrability of the second term at \(s=0\) is elementary. For example, for sufficiently small \(S>0\),

\[
\int_0^S s^{-3/4}[1+\log(1/s)]^{1/4}\,ds
\le C S^{1/4}[1+\log(1/S)]^{1/4}.
\tag{23}
\]

For (21), the bound is uniform even before taking \(N\to\infty\). For (22), integrate first on \([\varepsilon,S]\), take the rank limsup at fixed positive endpoints, and then send \(\varepsilon\downarrow0\). The Cartan contribution is
\((N-1)N^{-2}\log(S/\varepsilon)\), which disappears in the required rank-first order. These arguments establish an integrable planar envelope without assuming existence of any planar observable.

### Fraction of weak color direction

Let \(J_a(X)=\operatorname{Tr}_{\rm ad}\mathbf1_{[0,a]}(\mathcal I_X)\). Spectral calculus gives

\[
J_a(X)\le2a\operatorname{Tr}_{\rm ad}(\mathcal I_X+a)^{-1}.
\]

In the actual Gibbs state with mass squared \(s\), set \(a=s\) and use (22):

\[
\boxed{
\frac{\langle J_s\rangle}{N^2}
\le\frac{2(N-1)}{N^2}
+C_I s^{1/4}[1+\log(1/s)]^{1/4}.
}
\tag{24}
\]

Therefore

\[
\lim_{s\downarrow0}\limsup_{N\to\infty}
\sup_{\beta\in I}\frac{\langle J_s\rangle}{N^2}=0.
\tag{25}
\]

Markov's inequality gives the same disappearance in probability for every fixed positive threshold on the fraction \(J_s/N^2\). This controls a fraction of color directions. It does not bound the first inertia eigenvalue, any fixed-index eigenvalue, or the full Gibbs probability of having at least one weak direction.

## Remaining bridge

The estimates concern explicit positive functions of the matrix configuration in the actual Gibbs state. They do **not** identify these functions with the derivative of the actual partition function. The physical mass derivative is

\[
-\partial_s\left(N^{-2}\log Z_{N,\sqrt s}(\beta)\right)
=\frac{\beta}{2N}
\left\langle\sum_I\operatorname{Tr}X_I^2\right\rangle,
\tag{26}
\]

and the direct energy response additionally contains the temperature covariance of that radius. Neither quantity is bounded above by (21) or (22) merely by spectral order. Large commuting radii, for example, can coexist with small inverse nonzero gaps. The identity
\(\operatorname{Tr}_{\rm ad}\mathcal I_X=2N\sum_I\operatorname{Tr}X_I^2\)
involves the **first** inertia moment, whereas (22) controls an inverse moment; it supplies no missing upper radius bound.

The [frozen mass-response calculation](frozen-mass-response.md) contains an explicitly defined surrogate whose derivative is bounded by a pair inverse-gap sum. Averaging that surrogate bound under the actual marginal is now legitimate and yields an integrable planar envelope. Passing from it to (26) would still require control of the full interacting slow-variable measure, its normalization, and any covariance or interaction correction. Thus the new theorem removes a collision-estimate obstruction within that route but does not prove regulator removal, a unique planar pressure, or the \(14/5\) energy law.
