# Local cluster trace

This note proves a full heat-trace upper bound for genuine Dirichlet regions of the BFSS singlet Hamiltonian. The regions allow arbitrary relative scalar centers and arbitrary cross-boson and cross-fermion excitations, while bounding the operator norm of the internal traceless matrices. The bound has a uniform \(O(N^2)\) logarithm and only \(9(K-1)\) infrared oscillator factors for \(K\) blocks. The normalized logarithm of this infrared factor vanishes in the prescribed first, rank limit.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and current research status were read. The main input is the arbitrary-state [cluster Hamiltonian comparison](cluster-trace-upper.md#actual-localized-hamiltonian-comparison). The [compact trace review](cluster-compact-trace-review.md) supplies the complete constants and an independently checked infinite-dimensional heat-trace argument. A separate [amplitude review](cluster-amplitude-review.md) checks the internal-amplitude localization and strengthened quartic comparison below.

This is a local theorem. No controlled cover of the complete configuration space by regions with a fixed internal amplitude bound is proved. The high-amplitude complement remains part of the ordinary BFSS thermal trace and cannot be removed by assuming a fast vacuum or a bound-state phase.

## Region and bound

Fix positive integers \(n_1,\ldots,n_K\) with sum \(N\), allowing rank-one blocks, and put

\[
d=N^2-1,\qquad d_i=n_i^2-1,\qquad
d_0=\sum_i n_i^2-1,\qquad p_c=\sum_{i<j}n_in_j.
\]

Use the ordered spectral blocks of \(X_1\). For all nine matrices, write their diagonal blocks as

\[
A_{i,I}+c_{i,I}1_{n_i},\qquad
\operatorname{Tr}A_{i,I}=0,\qquad
\sum_i n_ic_{i,I}=0.
\]

The \(9(K-1)\) relative-center directions have the metric \(\sum_i n_i\,dc_{i,I}^2\); use orthonormal coordinates for this metric. Let \(\Omega_{\boldsymbol n,M,r}\) impose

\[
\|A_{i,I}\|_{\rm op}<M\quad\text{for every }i,I,
\qquad
\lambda_b(X_1)-\lambda_a(X_1)>r
\quad\text{on every ordered cross pair}.
\]

All relative centers are otherwise unrestricted. The eight off-block transverse matrices \(Z_I\) are also unrestricted. Let \(H^D_\Omega\) be the Dirichlet form restriction of the original regulated full-singlet Hamiltonian to this region.

Fix \(\beta,M>0\), \(0<\varepsilon<1\), and \(\gamma=1-\varepsilon\). If

\[
r\ge\frac{16}{\varepsilon m^2},
\tag{1}
\]

then

\[
\boxed{
\begin{aligned}
Z^D_\Omega(\beta)\le{}&
\exp\!\left\{\beta\left[
12\sqrt2\,M\sum_i n_i^2+
\frac{320d}{3\varepsilon r^2}\right]\right\}
2^{8d_0}\coth(\gamma\beta r/2)^{16p_c}\\
&\times
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}
\prod_{i:n_i\ge2}
\left[
\frac{(Nn_iM^2/(2\beta))^{d_i/2}}
{\Gamma(1+d_i/2)}
\right]^9 .
\end{aligned}}
\tag{2}
\]

In particular,

\[
Z^D_\Omega(\beta)\le
e^{B_{\beta,M,r,\varepsilon}N^2}
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)},
\tag{3}
\]

where a partition-independent constant is

\[
\begin{aligned}
B_{\beta,M,r,\varepsilon}={}&
12\sqrt2\,\beta M+\frac{320\beta}{3\varepsilon r^2}
+8\log2+8\log\coth(\gamma\beta r/2)\\
&+\frac92\left[
\log\max\left\{1,\frac{4eM^2}{3\beta}\right\}+\frac1e
\right].
\end{aligned}
\tag{4}
\]

There is no unrecorded gauge-orbit volume, rank factorial, or \(N^2\log N\) term.

## Proof mechanism

The exact partial-Vandermonde isometry removes the scalar Jacobian and leaves a nonnegative gauge-orbit kinetic form. Apply the connecting Yukawa estimate and (1), retaining half the transverse block-diagonal regulator. The internal fermionic potential satisfies

\[
\begin{aligned}
\|F_{\rm int}\|
&\le\sum_i\sqrt{32n_id_i}
\left(\sum_I\operatorname{Tr}A_{i,I}^2\right)^{1/2}\\
&\le12\sqrt2\,M\sum_i n_i\sqrt{d_i}
\le12\sqrt2\,M\sum_i n_i^2.
\end{aligned}
\tag{5}
\]

Relative scalar centers contribute nothing to \(F_{\rm int}\). Dropping the nonnegative commutator and orbit forms, dropping internal scalar masses, and retaining a common half-strength center mass gives an actual local form comparison

\[
H^D_\Omega\ge
T_{\rm slow}^D+\frac{Nm^2}{4}|c|^2
+\gamma H_{\rm fast}(D)
-12\sqrt2\,M\sum_i n_i^2
-\frac{320d}{3\varepsilon r^2}.
\tag{6}
\]

The fast Hamiltonian retains its exact bosonic and fermionic cancellation and is nonnegative. Its ordinary cross-sector fiber trace satisfies

\[
\operatorname{Tr}_{\rm fast}e^{-\beta\gamma H_{\rm fast}(D)}
\le\coth(\gamma\beta r/2)^{16p_c}.
\tag{7}
\]

One may enlarge the reduced Hilbert space by dropping residual block-group equivariance. On that larger space, write the first two terms of (6) as the scalar slow operator \(A_\Omega\), and the fast term as the positive decomposable operator \(B(D)\). A fixed finite Hermite compression of the fast space has fiber heat trace bounded by (7), by min–max. For the compressed matrix potential, trace Golden–Thompson gives

\[
\operatorname{Tr}e^{-\beta(A_\Omega+B)}
\le \coth(\gamma\beta r/2)^{16p_c}
\operatorname{Tr}e^{-\beta A_\Omega}.
\tag{8}
\]

The infinite-fiber passage is justified by increasing Hermite form cores and lower semicontinuity of positive heat traces. Equivalently, symmetric Trotter products have positive scalar slow kernels; along each loop, Schatten Hölder bounds the matrix trace by the uniform fiber trace. This proof does not require an operator-valued partial-trace inequality or commutation of \(B(D)\) with slow derivatives. The remaining internal and center fermions contribute \(2^{8d_0}\).

Enlarge the slow Dirichlet domain to the product of all internal operator-norm balls and unrestricted center space. The center trace is the exact \(9(K-1)\)-dimensional oscillator factor in (2). For each internal block and matrix, the free Dirichlet heat-kernel bound is its volume times \((N/(2\pi\beta))^{d_i/2}\). Its operator-norm ball lies in the Hilbert–Schmidt ball of radius \(\sqrt{n_i}M\), which gives the gamma-function factor in (2).

Finally, with \(f_i=n_i/N\),

\[
\sum_i f_i^2\log(1/f_i)\le\frac1e.
\tag{9}
\]

Together with \(\Gamma(1+d_i/2)\ge(d_i/(2e))^{d_i/2}\) and \(d_i\ge3n_i^2/4\) for \(n_i\ge2\), this cancels the apparent rank growth in the internal volume factor and proves (3)–(4). The complete form-domain and infinite-fiber argument is given in the [trace review](cluster-compact-trace-review.md).

## Rank-first consequence

Choose \(r(m)=16/(\varepsilon m^2)\). For fixed \(\beta,M,\varepsilon\), (4) stays bounded as \(m\downarrow0\). The center exponent is at most \(9(N-1)\), so its logarithm divided by \(N^2\) vanishes at every fixed positive mass. Consequently the local pressure upper envelope is finite uniformly in the subsequent mass removal. The same bound holds for sums over at most \(e^{o(N^2)}\) such channels, including all \(2^{N-1}\) ordered compositions.

There is a sharper statement when the partition fragments:

\[
\eta_N:=\max_i\frac{n_i}{N}\longrightarrow0.
\]

Then \(\sum_i f_i^2\le\eta_N\) and, for sufficiently large \(N\),

\[
\sum_i f_i^2\log(1/f_i)
\le\eta_N\log(1/\eta_N)\longrightarrow0.
\]

Keeping the exact partition dependence in (2), the displayed internal fermion, potential, volume, and oscillator-factor contributions all vanish in normalized pressure. This already gives

\[
\limsup_{N\to\infty}\frac{\log Z^D_\Omega(\beta)}{N^2}
\le\frac{320\beta}{3\varepsilon r^2}
+8\log\coth(\gamma\beta r/2),
\]

There is a stronger geometric conclusion. Ordered block centers satisfy \(c_{i+1,1}-c_{i,1}>r\): the largest internal eigenvalue is nonnegative and the smallest is nonpositive in each traceless block. If \(\eta_N\le1/4\), an interval of length \(2L\), with \(L=r/(8\eta_N)\), contains total weight at most

\[
\eta_N(2L/r+1)\le\frac12.
\]

Consequently \(\sum_i f_i c_{i,1}^2\ge r^2/(128\eta_N^2)\). Retaining the half of the longitudinal center mass discarded in (6) improves (2) by the additional factor

\[
\exp\!\left[-\frac{\beta N^2m^2r^2}{512\eta_N^2}\right].
\]

At every fixed positive mass and separation satisfying (1), this proves

\[
\boxed{
\limsup_{N\to\infty}
\frac1{N^2}\log
Z^D_{\Omega_{\boldsymbol n(N),M,r}}(\beta)=-\infty.
}
\tag{10}
\]

This includes the completely separated rank-one channel and holds for subexponential channel sums with fragmentation uniform over the included partitions. Fixed positive gaps between an increasing number of blocks force a large longitudinal extent and hence a large regulator energy. Thus these far-separated local regions do not describe generic fragmentation at all separation scales. Equation (10) is a statement about the specified local Dirichlet traces; it does not identify a Gibbs spatial probability, prove a complete phase decomposition, or contradict the positive lower envelope of the full BFSS pressure.

## Internal-amplitude localization

The internal bound in the theorem admits a gauge-invariant IMS cutoff even though relative centers are unrestricted. This requires controlling derivatives of the spectral block projectors.

Inside a chart with cross gaps at least \(r\), define

\[
a(X)=\max_{i,I}\|A_{i,I}\|_{\rm op},
\qquad s(X)=\sum_{I=2}^9\|Z_I\|_{\rm HS}^2.
\]

A perturbation of \(D=X_1\) rotates the spectral blocks by an off-block anti-Hermitian matrix \(K\) with

\[
\|K\|_{\rm HS}\le\frac{\|\delta D\|_{\rm HS}}r.
\]

In a moving block frame the internal transverse variation is

\[
\delta A_{\rm int}
=P_{\rm int}\delta Y+P_{\rm int}[Z,K],
\]

where \(P_{\rm int}\) is the orthogonal Hilbert–Schmidt projection onto the traceless internal blocks. Every block-diagonal term in \([A,K]\), including the relative scalar centers, vanishes under this projection. Since

\[
\|[Z,K]\|_{\rm HS}\le2\|Z\|_{\rm op}\|K\|_{\rm HS},
\]

and the operator norm is one-Lipschitz in Hilbert–Schmidt distance, differentiation almost everywhere gives

\[
|\nabla a|^2\le1+\frac{4s}{r^2}.
\tag{11}
\]

The longitudinal internal amplitude has gradient norm at most one. Taking a maximum over the finitely many blocks and matrix indices preserves the displayed bound at differentiability points and in the weak-gradient sense.

Choose a sine/cosine partition \(\chi_0=\cos\theta(a/M)\), \(\chi_1=\sin\theta(a/M)\), where \(\theta=0\) below one, \(\theta=\pi/2\) above two, and \(\|\theta'\|_\infty=C_\theta\). Its exact kinetic IMS error satisfies

\[
W_{\rm amp}
\le\frac{C_\theta^2}{2NM^2}
+\frac{2C_\theta^2}{NM^2r^2}s.
\tag{12}
\]

The weak quadratic reservation from the [fast Hamiltonian](cluster-trace-upper.md#capped-internal-commutator-bound) absorbs the unbounded second term. For any \(\zeta>0\) such that

\[
\kappa^2:=\frac{4C_\theta^2}{\zeta N^2M^2r^2}<r^2,
\]

one obtains the form bound

\[
\boxed{
W_{\rm amp}\le\zeta H_{\rm fast}
+\frac{C_\theta^2}{2NM^2}
+\frac{16C_\theta^2}{M^2r^3}.
}
\tag{13}
\]

In reduced coordinates \(a\) depends only on the slow internal variables, so both \(\chi_j\) commute with \(H_{\rm fast}\). Thus the reserved fraction can be allocated to the two localized comparisons without a further fast kinetic localization error. For a trace application choose \(0<\zeta<1-\varepsilon\), leaving the positive fast coefficient \(1-\varepsilon-\zeta\). The low cutoff is supported at \(a\le2M\); the open Dirichlet enlargement \(a<3M\) permits the trace proof above with radius \(3M\) and the adjusted fast coefficient. If the additional quartic reservation below is also used, require \(\zeta+\sigma<1-\varepsilon\). This establishes a small-cost separation into bounded and unbounded internal amplitude while keeping all relative centers. It does not bound the high-amplitude branch.

## Internal quartic recovery

On the bounded-amplitude region, one can also keep the complete internal quartic with a small additive error. This provides an alternative local operator estimate that preserves the internal Hamiltonian coefficients; the trace theorem above only needed the bounded internal Yukawa estimate.

Let

\[
V_{\rm int}=\frac N2\sum_{2\le I<J\le9}
\|[A_I,A_J]\|_{\rm HS}^2.
\]

Relative scalar centers do not enter these commutators. On the eight copies of the real cross-color space, define

\[
(K_AZ)_I=\sum_{J=2}^9[[A_I,A_J],Z_J].
\tag{14}
\]

This operator is self-adjoint. Projection of the full transverse commutator to block-diagonal colors and expansion of its square give

\[
V_\perp(A,Z)\ge V_{\rm int}
+\frac N2\langle Z,K_AZ\rangle.
\]

When \(\|A_{i,I}\|_{\rm op}\le M\), its operator norm is at most \(28M^2\). The fast frequency operator \(\Omega\) acts identically on all eight transverse indices, whereas \(K_A\) has zero diagonal in that index. Consequently

\[
\operatorname{Tr}(\Omega^{-1}K_A)=0,
\qquad
\operatorname{Tr}K_A^2
=8\sum_i\left(1-\frac{n_i}{N}\right)V_{{\rm int},i}
\le8V_{\rm int}\le448N^2M^4.
\tag{15}
\]

Fix \(0<\sigma<\gamma\) and \(28M^2<\sigma r^2\). Reserving the fraction \(\sigma H_{\rm fast}\) changes its squared bosonic frequency matrix by \(K_A/\sigma\). The first variation of the trace of its square root vanishes by (15). An integrated second-derivative bound therefore proves

\[
\boxed{
\begin{aligned}
\gamma H_{\rm fast}+V_\perp(A,Z)\ge{}&
(\gamma-\sigma)H_{\rm fast}+V_{\rm int}\\
&-\frac{112N^2M^4}
{\sigma r\bigl(r+\sqrt{r^2-28M^2/\sigma}\bigr)^2}.
\end{aligned}}
\tag{16}
\]

The error is \(O(N^2M^4/r^3)\) at fixed \(M,\sigma\) and large \(r\). No cross-amplitude cutoff is imposed. The full internal quartic and a positive fraction of the complete fast Hamiltonian remain. The [signed-curvature proof](cluster-amplitude-review.md#signed-curvature), including the real-color trace normalization in (15), was checked independently by two algebra reviewers.

The [finite-matrix check](check-cluster-amplitude.py) verifies the quartic expansion and color trace for three- and four-block partitions, tests the noncommuting matrix square-root inequality at zero and positive mass, and compares 315 spectral-projector derivatives with finite differences. The color-trace relative error was below \(5.3\times10^{-16}\), and the maximum derivative discrepancy was below \(1.2\times10^{-10}\). These finite checks supplement the general proof and do not establish a thermal limit. The review records the execution command.

Combining (16) with the connecting Yukawa estimate gives a lower comparison containing all internal BFSS kinetic, quartic, and Yukawa terms, the retained scalar mass, and the remaining fast operator. It still acts on the residual equivariant space: internal gauge representations can be coupled to fast excitations. Thus recovering these coefficients does not by itself justify replacing the trace by a product of internal singlet traces.

## Remaining trace step

The bounded-amplitude branch is now a genuine region where the complete local trace has the desired rank scaling and subplanar infrared factor. The complementary branch contains large internal matrices, and the one-matrix gap partition does not control it: a block of rank \(n_i\) can have internal longitudinal diameter of order \(n_ir\), and transverse internal amplitudes are initially unrestricted.

The full Hamiltonian cannot uniformly control \(T+V\) on low-energy singlet states, as established in [relative heat control](relative-heat-control.md#bfss-dilation-obstruction). Thus a large internal amplitude cannot simply be assigned an energy penalty by that coercivity argument. A global proof still needs a further localization or direct trace estimate for the high-amplitude branch, including its internal boson–fermion cancellation and gauge constraint. Equations (2), (10), and (13) isolate this remaining task without making a fast-vacuum or thermal-phase assumption.
