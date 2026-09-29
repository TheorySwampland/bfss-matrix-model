# Compact cluster trace review

This note derives an actual local BFSS singlet heat-trace upper bound when all internal block matrices have bounded operator norm. Relative scalar centers are unrestricted. The required separation is allowed to depend on the positive scalar mass, in accordance with the prescribed rank-first order of limits. The result is local: no localization covering the complete matrix configuration space with a fixed internal amplitude bound is proved here.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. The proof uses the reviewed arbitrary-state comparison in [cluster trace upper](cluster-trace-upper.md#actual-localized-hamiltonian-comparison) and the exact [partial spectral isometry](multi-block-entropy.md#block-coordinate). A separate collaborator independently verified the infinite-dimensional heat-trace argument and the retained-mass fragmentation consequence below.

## Local region

Fix positive integers \(n_1,\ldots,n_K\) with sum \(N\), including possible rank-one blocks. Write

\[
d_i=n_i^2-1,\qquad D_{\rm int}=\sum_i d_i,\qquad
 d_0=\sum_i n_i^2-1=D_{\rm int}+K-1,\qquad
 p_c=\sum_{i<j}n_in_j.
\tag{1}
\]

In the ordered spectral-block coordinates for \(X_1\), write all block-diagonal components as

\[
A_{i,I}+c_{i,I}1_{n_i},\qquad
\operatorname{Tr}A_{i,I}=0,\qquad
\sum_i n_ic_{i,I}=0\quad(1\le I\le9).
\tag{2}
\]

The relative scalar coordinates use the Hilbert–Schmidt metric \(\sum_i n_i\,dc_{i,I}^2\), or any orthonormal coordinates for that metric. There are \(9(K-1)\) such real coordinates. The variables \(Z_I\), \(I=2,\ldots,9\), are unrestricted cross-block matrices.

Let \(\Omega_{M,r}\) be the open slow-coordinate region with

\[
\|A_{i,I}\|_{\rm op}<M\quad\text{for every }i,I,
\qquad
\lambda_b(X_1)-\lambda_a(X_1)>r
\quad\text{for every ordered cross-block pair }a<b.
\tag{3}
\]

The second condition includes the prescribed order of the block spectra. This is a condition on the exact physical block eigenvalue gaps. Relative scalar centers in every direction are otherwise unrestricted. Let \(H^D_{\Omega}\) be the original regulated singlet Hamiltonian restricted in the Friedrichs sense to this region. The domain remains unrestricted in the cross bosons.

## Trace bound

Fix \(0<\varepsilon<1\), put \(\gamma=1-\varepsilon\), and suppose

\[
r\ge\frac{16}{\varepsilon m^2}.
\tag{4}
\]

Then

\[
\begin{aligned}
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega}}
\le{}&
\exp\!\left\{\beta\left[12\sqrt2\,M\sum_i n_i^2+
\frac{320(N^2-1)}{3\varepsilon r^2}\right]\right\}
2^{8d_0}\,
\coth(\gamma\beta r/2)^{16p_c}
\\
&\times
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}
\prod_{i:n_i\ge2}
\left[
\frac{(Nn_iM^2/(2\beta))^{d_i/2}}{\Gamma(1+d_i/2)}
\right]^9.
\end{aligned}
\tag{5}
\]

The factor for a rank-one block is one. In particular, with

\[
b_{\beta,M}=\max\left\{1,\frac{4eM^2}{3\beta}\right\},
\tag{6}
\]

one obtains the simpler rank-uniform estimate

\[
\boxed{
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega}}
\le
\exp(C_{\beta,M,r,\varepsilon}N^2)
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}
}
\tag{7}
\]

where one possible constant is

\[
C_{\beta,M,r,\varepsilon}
=
12\sqrt2\,\beta M+
\frac{320\beta}{3\varepsilon r^2}
+8\log2
+8\log\coth(\gamma\beta r/2)
+\frac92\left(\log b_{\beta,M}+\frac1e\right).
\tag{8}
\]

Neither this constant nor the exponent of the center factor contains an omitted gauge-orbit volume or a rank factorial. Since \(2\sinh x\ge2x\), the center factor is at most \((\sqrt2/(\beta m))^{9(K-1)}\).

## Hamiltonian comparison

The partial-Vandermonde transformation is an exact isometry from the singlet space to the equivariant reduced space. The scalar Jacobian term vanishes because the partial Vandermonde is harmonic in the complete flat block-diagonal coordinates. The remaining orbit kinetic form is nonnegative. These facts apply on the Dirichlet domain (3), by approximation from compactly supported reduced functions.

Use the arbitrary-state Yukawa estimate from the preceding note and condition (4). Half of the transverse block-diagonal regulator absorbs its negative quadratic term. Drop the nonnegative orbit form, both remaining commutator potentials, and the internal scalar masses. Decreasing the longitudinal center mass to the same retained half as the transverse centers gives

\[
H^D_{\Omega}\ge
T_{\rm slow}^D+\frac{Nm^2}{4}|c|^2
+\gamma H_{\rm fast}(D)
-F_*-
\frac{320(N^2-1)}{3\varepsilon r^2},
\tag{9}
\]

where \(|c|\) means the Euclidean norm in orthonormal center coordinates. The scalar \(F_*\) bounds the negative internal fermionic potential.

For a traceless Hermitian block of rank \(n_i\), the exact Yukawa normalization is the same as in the full rank model; it has no ambient factor \(N\). The full-space fermionic estimate gives

\[
\|F_i(A_i)\|
\le\sqrt{32n_i(n_i^2-1)}
\left(\sum_{I=1}^9\operatorname{Tr}A_{i,I}^2\right)^{1/2}.
\tag{10}
\]

Since the amplitude cutoff implies \(\sum_I\operatorname{Tr}A_{i,I}^2\le9n_iM^2\),

\[
F_*\le12\sqrt2\,M\sum_i n_i\sqrt{n_i^2-1}
\le12\sqrt2\,M\sum_i n_i^2.
\tag{11}
\]

The internal Yukawa term acts trivially on relative-center fermions, and the rank-one block contribution vanishes. The first inequality in (11) could be retained to sharpen (5).

The comparison remains valid on every equivariant reduced state, including arbitrary cross-boson and cross-fermion excitations. To estimate its trace, enlarge the reduced Hilbert space by dropping the residual block-group equivariance. Min–max then bounds the physical trace by the ordinary comparison trace. The exact spectral isometry has already removed the fixed Haar normalization. No integration over a free gauge orbit is performed at this step.

## Infinite-dimensional heat trace

On the enlarged reduced space, put

\[
A_{\Omega}=T_{\rm slow}^D+\frac{Nm^2}{4}|c|^2,
\qquad B(D)=\gamma H_{\rm fast}(D).
\tag{12}
\]

The first operator is scalar on the fast fiber. The second is a positive decomposable operator on the cross bosons and cross fermions. It need not commute with slow differentiation. The uniform fiber trace bound is

\[
\operatorname{Tr}_{\rm fast}e^{-\beta B(D)}
\le\coth(\gamma\beta r/2)^{16p_c}
=:C_{\rm fast}.
\tag{13}
\]

There is no assertion here that tracing a noncommuting operator inequality gives an operator-valued exponential inequality. The needed ordinary trace inequality follows as follows.

Take increasing, fixed finite-dimensional Hermite projections \(P_L\) in the cross-boson space, and retain all cross fermions. Each compressed matrix potential \(B_L(D)=P_LB(D)P_L\) is positive. At every slow point, Rayleigh–Ritz gives

\[
\operatorname{Tr}_{P_L\mathcal H_{\rm fast}}e^{-\beta B_L(D)}
\le\operatorname{Tr}_{\rm fast}e^{-\beta B(D)}
\le C_{\rm fast}.
\tag{14}
\]

For finite \(L\), either trace Golden–Thompson or the scalar heat-kernel Trotter product yields

\[
\operatorname{Tr}e^{-\beta(A_{\Omega}+B_L)}
\le C_{\rm fast}\operatorname{Tr}e^{-\beta A_{\Omega}}.
\tag{15}
\]

For completeness, the Trotter route bounds the finite matrix trace along a loop of \(n\) slow points by Schatten Hölder:

\[
\left|\operatorname{Tr}\prod_{j=1}^n
 e^{-(\beta/n)B_L(x_j)}\right|
\le\prod_{j=1}^n
\left(\operatorname{Tr}e^{-\beta B_L(x_j)}\right)^{1/n}
\le C_{\rm fast}.
\tag{16}
\]

Use the symmetric Trotter products \((e^{-\beta A_{\Omega}/(2n)}e^{-\beta B_L/n}e^{-\beta A_{\Omega}/(2n)})^n\). Each product is a positive operator, and cyclicity gives the same loop-kernel trace expression bounded in (16). The positive scalar Dirichlet heat kernels compose to \(\operatorname{Tr}e^{-\beta A_{\Omega}}\). Form Trotter convergence and lower semicontinuity of the trace for positive operators give (15). Finite Hermite tensors with smooth compact slow support form a core for \(A_{\Omega}+B\): on compact slow sets the oscillator coefficients are bounded, and finite Hermite approximation controls both derivatives and quadratic moments. Increasing Galerkin spaces therefore converge in the form sense. A second trace lower-semicontinuity argument passes (15) to the complete fast fiber.

The internal and relative-center fermions contribute exactly the harmless comparison multiplicity \(2^{8d_0}\). They were not included in \(C_{\rm fast}\). There is no Born–Oppenheimer projection and no restriction of the state to a fast vacuum.

## Slow volume and center factor

The slow domain \(\Omega_{M,r}\) is a subset of

\[
\mathcal B_M\times\mathbb R^{9(K-1)},
\qquad
\mathcal B_M=
\prod_{I=1}^9\prod_i
\{A\in\operatorname{Herm}_0(n_i):\|A\|_{\rm op}<M\}.
\tag{17}
\]

Dirichlet heat-kernel domination by this product domain gives

\[
\operatorname{Tr}e^{-\beta A_{\Omega}}
\le
\left(\frac{N}{2\pi\beta}\right)^{9D_{\rm int}/2}
\operatorname{Vol}(\mathcal B_M)
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}.
\tag{18}
\]

The center frequency is \(m/\sqrt2\), because its kinetic mass is \(N\) and the retained potential is \(Nm^2|c|^2/4\). Orthogonal center coordinates are essential for this statement. No determinant depending on the block ranks occurs in the oscillator trace.

The internal operator-norm ball lies inside the \(d_i\)-dimensional Hilbert–Schmidt ball of radius \(\sqrt{n_i}M\). Therefore

\[
\operatorname{Vol}(\mathcal B_M)
\le\prod_{i:n_i\ge2}
\left[
\frac{\pi^{d_i/2}n_i^{d_i/2}M^{d_i}}
{\Gamma(1+d_i/2)}
\right]^9.
\tag{19}
\]

Combining (9), (11), (13), (18), and (19) proves (5).

The cancellation of apparently dangerous powers of \(N\) is explicit. Using \(\Gamma(1+x)\ge(x/e)^x\) for \(x\ge1\), together with \(n_i^2-1\ge3n_i^2/4\) for \(n_i\ge2\), bounds the internal factor in (5) by

\[
\exp\!\left\{
\frac92D_{\rm int}\log b_{\beta,M}
+\frac92\sum_i n_i^2\log(N/n_i)
\right\}.
\tag{20}
\]

If \(f_i=n_i/N\), then

\[
\sum_i f_i^2\log(1/f_i)
=\sum_i f_i\,[f_i\log(1/f_i)]
\le\frac1e\sum_i f_i=\frac1e.
\tag{21}
\]

Thus (20) is at most \(\exp\{(9N^2/2)(\log b_{\beta,M}+1/e)\}\). The remaining bounds \(d_0\le N^2\), \(p_c\le N^2/2\), and \(\sum_i n_i^2\le N^2\) prove (7)–(8), uniformly in the number and ranks of the blocks.

## Fragmenting partition

The uncompressed estimate (5) retains more information than the uniform constant (8). Let the partition depend on rank and suppose

\[
\eta_N:=\max_i\frac{n_i}{N}\longrightarrow0.
\tag{22}
\]

Then, at fixed \(\beta,M,m,r,\varepsilon\) obeying (4),

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega}}
\le
\frac{320\beta}{3\varepsilon r^2}
+8\log\coth(\gamma\beta r/2).
\tag{23}
\]

Indeed, \(\sum_i n_i^2/N^2\le\eta_N\), so both (11) and the internal fermion dimension have vanishing normalized logarithms. For sufficiently large rank, \(\eta_N\le e^{-1}\), and

\[
\sum_i f_i^2\log(1/f_i)
\le\eta_N\log(1/\eta_N).
\tag{24}
\]

This proves that the internal volume and kinetic contribution also vanish. The \(9(K-1)\) center factors are subplanar at fixed positive mass, since \(K\le N\). Only the two displayed fast errors remain.

A stronger conclusion follows by retaining the longitudinal regulator discarded in (9). The scalar longitudinal centers satisfy \(c_{i+1,1}-c_{i,1}>r\): their difference is the average of the cross eigenvalue gaps, each of which exceeds \(r\). If \(\eta_N\le1/4\), put \(L=r/(8\eta_N)\). An interval of length \(2L\) contains at most \(2L/r+1\) centers, so its total weight is at most \(\eta_N(2L/r+1)\le1/2\). Hence

\[
\sum_i f_i c_{i,1}^2
\ge\frac{L^2}{2}
=\frac{r^2}{128\eta_N^2}.
\tag{25}
\]

The original longitudinal center mass is \(Nm^2\sum_i n_ic_{i,1}^2/2\), whereas (9) retains only half. The discarded half therefore supplies the additional scalar energy floor

\[
\frac{Nm^2}{4}\sum_i n_ic_{i,1}^2
\ge\frac{N^2m^2r^2}{512\eta_N^2}.
\tag{26}
\]

Thus the right-hand side of (5) can be multiplied by \(\exp[-\beta N^2m^2r^2/(512\eta_N^2)]\) whenever \(\eta_N\le1/4\). All estimates leading to (23) still apply to the remaining factors, and now yield

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega_{M,r}}}
=-\infty
}
\tag{27}
\]

for every fixed positive \(\beta,M,m,r\) satisfying (4), provided (22) holds. Taking \(r(m)=16/(\varepsilon m^2)\) and then the outer mass limit preserves this extended-real conclusion. It includes the completely separated rank-one channel. The same conclusion holds for sums over at most \(e^{o(N^2)}\) such channels when fragmentation is uniform over the included partitions.

This is a statement about the specified local Dirichlet traces. It does not identify a Gibbs spatial probability, determine the full BFSS pressure, or prove that a proposed global phase decomposition is complete.

## Scope

For \(r=16/(\varepsilon m^2)\), the constant (8) stays bounded as \(m\downarrow0\) at fixed \(\beta,M,\varepsilon\). The center exponent obeys \(9(K-1)\le9(N-1)\), so the center factor contributes zero to normalized planar pressure when the rank limit is taken first, even if the number of blocks depends on rank. Consequently this bounded-amplitude region has a mass-uniform upper bound on its rank-limit pressure envelope.

This does not supply the same bound for the complete BFSS trace. The one-matrix gap localization only bounds an internal longitudinal spectral diameter by a constant times \(n_ir\); it does not impose the rank-independent amplitude condition (3), and imposes no transverse amplitude bound. The mass-absorption requirement (4) also remains explicit. Extending (7) to a complete cover, with controlled localization cost and entropy, is the unresolved step.
