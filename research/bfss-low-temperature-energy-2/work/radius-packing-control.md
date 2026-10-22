# Radius moment and separated singleton control

The actual positive-mass Gibbs state has a rank-uniform second moment of its normalized squared radius. This gives more than a small probability for complete singleton separation: the entire localized supercharge source supported there vanishes when rank is taken first. Fully abelian separated charts are therefore useful tests of a moving-vacuum construction, but they cannot alone supply the remaining planar infrared current estimate. Regions with nonabelian internal blocks must be retained.

The [entry](../ENTRY.md) was reread in full. The Hamiltonian, positive scalar regulator and order of limits are unchanged. The proof uses the established [energy-moment bound](weighted-crowding.md#positive-energy-weight), [one-particle Yukawa convention](yukawa-curvature-current.md#one-particle-matrix), and [ordinary Ward identity](soft-inertia-supercharge-probe.md). No assumption about a planar Gibbs limit is made.

## Actual radius second moment

Write

\[
H_s=T+V+sW+F,\qquad
W=\frac N2|X|^2,\qquad d=N^2-1,\qquad n=9d,
\qquad w=\frac W{N^2},\qquad h=\frac{H_s}{N^2}.
\tag{1}
\]

The exact one-particle trace is

\[
\operatorname{Tr}\mathsf D_X^2=64W.
\]

For the canonical Majoranas, the norm of their quadratic Yukawa form is at most \(\frac14\operatorname{Tr}|\mathsf D_X|\). Cauchy–Schwarz in its \(16d\)-dimensional one-particle space therefore gives the pointwise operator bound

\[
\|F(X)\|\le8\sqrt{dW(X)},\qquad F(X)^2\le64dW(X)\,1.
\tag{2}
\]

Set \(U=V+sW\) and \(A=T+U\). The physical quartic normalization and the adjoint Casimir give

\[
\Delta V=16N^2|X|^2=32NW,\qquad
\Delta(sW)=sNn.
\tag{3}
\]

For example, the Laplacian in \(X_I\) of one term \(N\|[X_I,X_J]\|^2/2\) is \(2N^2\|X_J\|^2\); each matrix occurs in eight pairs. For a smooth core vector, integration by parts gives

\[
\langle\{T,U\}\rangle
=\frac1N\int U|\nabla\Psi|^2
-\frac1{2N}\int(\Delta U)|\Psi|^2.
\]

Since \(U\ge sW\ge0\), it follows that

\[
\|A\Psi\|^2
\ge s^2\langle W^2\rangle_\Psi
-16\langle W\rangle_\Psi-\frac{sn}{2}\|\Psi\|^2.
\tag{4}
\]

Apply this to a normalized physical eigenvector \(H_s\Psi=E\Psi\). Since \(A\Psi=(E-F)\Psi\), (2) implies

\[
s^2\langle W^2\rangle_\Psi
\le2E^2+(128d+16)\langle W\rangle_\Psi+\frac{sn}{2}.
\tag{5}
\]

The fixed-rank positive-mass weighted eigenfunction estimates justify these operations, first with cutoffs and then by removing them. The constants in (2)–(5) themselves have the displayed rank dependence; no unknown domain constant enters the final inequality.

Summing (5) in the actual Gibbs density, dividing by \(N^4\), and using \(H_s\ge sW\) on singlets proves

\[
\boxed{
\langle w^2\rangle_{\beta,s}
\le\frac{2\langle h^2\rangle_{\beta,s}}{s^2}
+\frac{128\langle h\rangle_{\beta,s}}{s^3}
+\frac9{2sN^2}.
}
\tag{6}
\]

This is a statement about the actual position observable \(W^2\), not its Duhamel counterpart in the positive scalar Laplace law. In particular it does not follow merely by squaring the operator inequality \(H_s\ge sW\); the integration-by-parts step is necessary.

For \(0<s\le1\), write \(L(s)=\log(e/s)\). The established energy moments give, uniformly for \(\beta\) in a compact positive interval,

\[
\langle w\rangle\le C_I\frac{L(s)}s,
\qquad
\boxed{\langle w^2\rangle\le C_I\frac{L(s)}{s^3}.}
\tag{7}
\]

Here \(L(s)^2/s^2\) is absorbed because \(sL(s)\) is bounded on this interval. For each fixed positive mass these bounds imply uniform integrability of \(w\) across all ranks.

## Packing threshold

Suppose the eigenvalues of \(X_1\), ordered as \(\lambda_1<\cdots<\lambda_N\), have every adjacent gap at least \(R>0\). Tracelessness and the pair-variance identity imply

\[
\sum_a\lambda_a^2
=\frac1N\sum_{a<b}(\lambda_b-\lambda_a)^2
\ge\frac{R^2N(N^2-1)}{12}.
\]

Consequently the completely separated spectral chart satisfies

\[
\boxed{w\ge a_N^{(1)}:=\frac{R^2(N^2-1)}{24}.}
\tag{8}
\]

There is also a full-vector version. In any diagonal spectral frame for \(X_1\), let \(x_a\in\mathbb R^9\) collect the diagonal entries of all nine matrices. Their mean is zero, and off-diagonal coordinates only increase \(|X|^2\). If every \(|x_a-x_b|\ge R\), put \(M_2=N^{-1}\sum_a|x_a|^2\). At least \(N/2\) centers lie in the ball of radius \(\sqrt{2M_2}\). Their disjoint balls of radius \(R/2\) lie inside the ball of radius \(\sqrt{2M_2}+R/2\). Comparing nine-dimensional volumes gives

\[
\boxed{
w\ge a_N^{(9)}:=\frac{R^2}{16}
\left[(N/2)^{1/9}-1\right]^2.
}
\tag{9}
\]

For sufficiently large \(N\), \(a_N^{(9)}\ge cR^2N^{2/9}\), with an absolute \(c>0\). This argument applies to a chart with off-diagonal fluctuations as well as to an exactly commuting configuration. It is only the retained diagonal centers that enter the packing hypothesis.

For either region \(\mathcal A_N\), (7) gives

\[
\Pr_\rho(\mathcal A_N)\le\frac{\langle w\rangle}{a_N},
\qquad
\boxed{\langle w\mathbf1_{\mathcal A_N}\rangle
\le\frac{\langle w^2\rangle}{a_N}.}
\tag{10}
\]

Both quantities vanish at every fixed \(s,R>0\) as \(N\to\infty\). The second estimate is the extra input needed for the current source, beyond a probability bound alone.

## Complete localized source

Let \(0\le\chi_N(X)\le1\) be a smooth physical scalar cutoff supported where \(w\ge a_N\), and let \(C_\alpha^2=W\) be the original linear Majorana source. Define the complete localized current

\[
j_{\chi,N}(\beta,s)=\frac1{16N^2}\sum_{\alpha=1}^{16}
\left\langle i[Q_\alpha,\chi_N C_\alpha]\right\rangle_{\beta,s}.
\tag{11}
\]

The entire commutator is retained, including cutoff derivatives. The exact massive Ward identity and Duhamel Cauchy–Schwarz give

\[
\boxed{
\frac{|j_{\chi,N}(\beta,s)|}{s}
\le\beta\sqrt{\langle w\rangle\langle\chi_N^2w\rangle}
\le\beta\sqrt{\frac{\langle w\rangle\langle w^2\rangle}{a_N}}.
}
\tag{12}
\]

Thus \(j_{\chi,N}/s\to0\) at each fixed positive mass and separation. For the full-vector packing threshold the explicit bound is \(C_I N^{-1/9}L(s)/(s^2R)\); the one-dimensional spectral threshold improves \(N^{-1/9}\) to \(N^{-1}\). These bounds are locally uniform on positive mass and temperature intervals.

The displayed small-mass envelope is not uniformly integrable before taking rank first. The conclusion uses the required order: such a completely separated singleton source contributes zero after the rank limit at each positive mass. It does not establish regulator removal for the remaining source.

## Rank carried by populated bands

An elementary coarse-graining bound makes the alternative geometry precise. Partition the real line into intervals of length \(L>0\), with any shift, and let \(n_b\) be the number of \(X_1\) eigenvalues in band \(b\). For \(0<\eta<1\), define the rank fraction in lightly populated bands by

\[
q_{N,\eta,L}=\frac1N\sum_b n_b\mathbf1_{n_b\le\eta N}.
\tag{13}
\]

At most \(2A/L+2\) bands intersect \([-A,A]\). Their contribution to (13) is at most \(\eta(2A/L+2)\), while the remaining eigenvalues have total fraction at most \(2w/A^2\). Therefore

\[
\langle q_{N,\eta,L}\rangle
\le2\eta+\frac{2\eta A}{L}+\frac{2\langle w\rangle}{A^2}.
\]

Optimizing in \(A\), or taking a limit if \(\langle w\rangle=0\), gives

\[
\boxed{
\langle q_{N,\eta,L}\rangle
\le2\eta+4\langle w\rangle^{1/3}(\eta/L)^{2/3}
\le2\eta+C_I\left(\frac{L(s)}s\right)^{1/3}(\eta/L)^{2/3}.
}
\tag{14}
\]

This is uniform in rank and in the band shift. At fixed positive mass and fixed band width, the expected rank fraction in bands smaller than \(\eta N\) tends to zero as \(\eta\downarrow0\). The remaining bands number at most \(1/\eta\), and each carries a macroscopic number of eigenvalues. The bound concerns rank fraction; it does not bound an unbounded current on the exceptional set. These contiguous bands have no prescribed separating gaps, so (14) also cannot be inserted unchanged into a separated-block Hamiltonian comparison.

The result explains why a successful moving-vacuum comparison on fully abelian charts is only a prototype. A comparison for populated nonabelian blocks must retain their internal dynamics and the fast charge that compensates their slow gauge representation. Neither the packing result, (12), nor the rank-fraction bound supplies the missing current estimate in those regions.
