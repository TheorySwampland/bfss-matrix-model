# Low inertia moment obstruction

The physical first-moment bounds alone do not suppress the all-low inertia region. For every fixed eigenvalue index, a positive gauge projection of an anisotropic Gaussian gives an original BFSS singlet trial state whose kinetic, quartic, mass, and absolute Yukawa means are all of order \(N^2\), while that eigenvalue lies below \(f_N/N\) with probability tending to one. These states are not asserted to be Gibbs states.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. The construction uses the original trace-orthonormal coordinates, kinetic coefficient, positive scalar mass, and complete fermion Hilbert space. It does not change the Hamiltonian or introduce an external carrier.

## Statement

Fix \(m>0\), an integer \(j\ge1\), and a sequence

\[
f_N\longrightarrow\infty,\qquad f_N=N^{o(1)}.
\tag{1}
\]

Choose a fixed integer \(r\ge2\) such that \(k:=r^2-1\ge j\), and put \(d=N^2-1\). For all sufficiently large \(N\), there is a unit vector

\[
\begin{gathered}
\Psi_N\in\left[L^2(\mathbb R^{9d})\otimes\mathscr F_N\right]^{SU(N)},
\qquad \mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\\
\sigma_N=|\Psi_N\rangle\langle\Psi_N|,\qquad
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad 0\le\lambda_1(X)\le\cdots\le\lambda_d(X),\\
T=-\frac{\Delta_X}{2N},\qquad
V=\frac N4\sum_{I,J=1}^9\|[X_I,X_J]\|_{\mathrm{HS}}^2,
\qquad M_m=\frac{Nm^2R_X^2}{2},\qquad
R_X^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\end{gathered}
\tag{2}
\]

in the original form domain, satisfying

\[
\boxed{\begin{gathered}
\langle T\rangle_{\sigma_N}\le\frac94(1+2r)N^2,
\qquad \langle NR_X^2\rangle_{\sigma_N}\le9d,
\qquad \langle V\rangle_{\sigma_N}\le36d,\\
\langle M_m\rangle_{\sigma_N}\le\frac{9m^2}{2}d,
\qquad \langle |F|\rangle_{\sigma_N}\le12\sqrt2\,d,
\qquad \langle F\rangle_{\sigma_N}=0,\\
\operatorname{Tr}\sigma_N\mathbf1_{\{\lambda_j>f_N/N\}}
\le\frac{36k}{k-j+1}\,f_N^{-1/2}\longrightarrow0.
\end{gathered}}
\tag{3}
\]

Here \(F\) is the complete original Yukawa multiplication operator and \(|F|\) is its pointwise positive absolute value. In particular, for \(j=5\) one may take \(r=3\), \(k=8\), obtaining the probability bound \(72f_N^{-1/2}\).

## Physical Gaussian construction

Take \(N>r\). Fix a rank-\(r\) orthogonal projection \(P\) on color space. Inside the real Hilbert space of traceless Hermitian matrices, let \(W\) be the orthogonal sum of all off-diagonal blocks between \(P\) and \(1-P\), and the traceless Hermitian matrices supported in \(P\). Its orthogonal complement and dimension are

\[
\begin{gathered}
W^\perp=
\{aI_r\oplus B:\ B=B^*,\ ra+\operatorname{Tr}B=0\},\\
w:=\dim_{\mathbb R}W=2r(N-r)+(r^2-1)=2rN-r^2-1.
\end{gathered}
\tag{4}
\]

Write \(Q_W\) for the orthogonal projection onto \(W\). Set

\[
\begin{gathered}
h=\sqrt{f_N},\qquad
A=N I_d+\left(\frac{N^2}{h}-N\right)Q_W,\\
\psi(X)=\exp\left[-\frac14\sum_{I=1}^9\langle X_I,AX_I\rangle_{\mathrm{HS}}\right].
\end{gathered}
\tag{5}
\]

Eventually \(1\le h\le N\), so \(A\ge NI_d\). Let \(dg\) be normalized Haar measure on \(SU(N)\), let \(A_g=\operatorname{Ad}_g A\operatorname{Ad}_{g^{-1}}\), and define

\[
\begin{gathered}
\psi_g(X)=\psi(g^{-1}Xg)
=\exp\left[-\frac14\sum_I\langle X_I,A_gX_I\rangle\right],\\
\phi(X)=\int\psi_g(X)\,dg>0,
\qquad
\Psi_N(X)=\frac{\phi(X)}{\|\phi\|_2}\,\Omega_F,
\qquad \Omega_F\in\Lambda^0(\mathbb C^8\otimes\mathfrak{sl}_N),\quad\|\Omega_F\|=1.
\end{gathered}
\tag{6}
\]

The function \(\phi\) is gauge invariant and even under \(X\mapsto-X\). The fermion vacuum is invariant, so (6) is a physical singlet in the original Hilbert space. It uses a vector in the full fermion fiber, without replacing the original operator on that fiber.

For fixed \(N\), every derivative of \(\psi_g\) is a polynomial times its Gaussian, with coefficients bounded uniformly in \(g\). The bound \(A_g\ge NI_d\) therefore makes \(\phi\) a positive Schwartz function. Invariant smooth radial cutoffs approximate (6) in the original kinetic, quartic, mass, and Yukawa forms. This proves the stated ordinary domain assertion; no gauge quotient or singular coordinate domain is used.

## Kinetic bound after projection

The unnormalized Gaussian obeys the pointwise supersolution inequality

\[
-\Delta_X\psi
=\left[\frac92\operatorname{Tr}_{\mathrm{ad}}A
-\frac14\sum_I\langle X_I,A^2X_I\rangle\right]\psi
\le\frac92\operatorname{Tr}_{\mathrm{ad}}A\,\psi.
\tag{7}
\]

The Euclidean Laplacian commutes with conjugation. Gauge averaging (7), multiplying by the positive \(\phi\), and integrating gives

\[
\begin{aligned}
\langle T\rangle_{\sigma_N}
&\le\frac9{4N}\operatorname{Tr}_{\mathrm{ad}}A
=\frac94\left[d+\left(\frac Nh-1\right)w\right]\\
&\le\frac94(1+2r)N^2.
\end{aligned}
\tag{8}
\]

The same factor \(\|\phi\|_2^2\) occurs on both sides before normalization. Thus a small norm of the gauge projection causes no loss in this estimate.

## Positive covariance mixture

For a pair \((g,g')\), set

\[
C_{g,g'}=2(A_g+A_{g'})^{-1},\qquad
Z_{g,g'}=\int\psi_g(X)\psi_{g'}(X)\,dX
=(2\pi)^{9d/2}\det(C_{g,g'})^{9/2}.
\tag{9}
\]

The normalized density \(\psi_g\psi_{g'}/Z_{g,g'}\) is a product over the nine flavors of centered real Gaussian densities with the same covariance \(C_{g,g'}\). Positivity and Tonelli's theorem give the exact probability mixture

\[
\frac{\phi(X)^2}{\|\phi\|_2^2}\,dX
=\int\frac{\psi_g(X)\psi_{g'}(X)}{Z_{g,g'}}\,dX\,d\mu(g,g'),
\qquad
d\mu(g,g')=\frac{Z_{g,g'}}{\|\phi\|_2^2}\,dg\,dg',
\qquad \int d\mu=1.
\tag{10}
\]

Every covariance in this mixture satisfies the two operator inequalities

\[
0<C_{g,g'}\le\frac1N I_d,
\qquad
C_{g,g'}\le2A_g^{-1}.
\tag{11}
\]

The first follows from \(A_g+A_{g'}\ge2NI_d\), and the second from \(A_g+A_{g'}\ge A_g\). No commutation of the two precision operators is required.

## Original multiplication moment

For each component Gaussian, (11) gives

\[
\mathbb E_{g,g'}R_X^2=9\operatorname{Tr}_{\mathrm{ad}}C_{g,g'}\le\frac{9d}{N}.
\tag{12}
\]

To retain the original quartic coefficient, let \(\mathcal B(u\otimes v)=i[u,v]\) on the real traceless Hermitian color space. In the prescribed trace-orthonormal basis, color completeness gives \(\operatorname{Tr}(\mathcal B^*\mathcal B)=2Nd\). For two distinct flavors, independence within each Gaussian and (11) imply

\[
\begin{aligned}
\mathbb E_{g,g'}\|[X_I,X_J]\|_{\mathrm{HS}}^2
&=\operatorname{Tr}\left[\mathcal B^*\mathcal B
(C_{g,g'}\otimes C_{g,g'})\right]
\le\frac{2d}{N},\\
\mathbb E_{g,g'}V
&\le\frac N4\cdot9\cdot8\cdot\frac{2d}{N}=36d.
\end{aligned}
\tag{13}
\]

The tensor covariance is positive and bounded by \(N^{-2}I\); this justifies the trace inequality without entrywise sign assumptions. Equal flavors contribute zero. Integrating (12)--(13) against the probability measure (10) proves the radius, mass, and quartic assertions in (3).

The [full-fiber Yukawa estimate](../work/bridge-trace-control.md) is \(\|F(X)\|\le\sqrt{32Nd}\,R_X\). Cauchy--Schwarz and (12) consequently give

\[
\langle |F|\rangle_{\sigma_N}
\le\sqrt{32Nd}\,\langle R_X^2\rangle_{\sigma_N}^{1/2}
\le12\sqrt2\,d.
\tag{14}
\]

The original Yukawa multiplier is linear in \(X\). Since \(\phi^2\) is even and \(\Omega_F\) is fixed, its signed expectation is zero. This argument does not replace \(F\) by its absolute value in the Hamiltonian.

## Low eigenvalue probability

For a pair \((g,g')\), let \(S_g=\operatorname{Ad}_g\mathfrak{su}(P)\) denote the real \(k\)-dimensional space of traceless Hermitian matrices supported in \(gP\). Every \(t\in S_g\) commutes with \(W_g^\perp\), where \(W_g=\operatorname{Ad}_g W\). Thus the positive color quadratic form \(\operatorname{ad}_t^2\) is supported on \(W_g\). On that subspace, \(A_g^{-1}=hN^{-2}I\). For \(\|t\|_{\mathrm{HS}}=1\), (11) and the exact adjoint Casimir give

\[
\begin{aligned}
\mathbb E_{g,g'}\langle t,\mathcal I_Xt\rangle
&=9\operatorname{Tr}_{\mathrm{ad}}(\operatorname{ad}_t^2 C_{g,g'})\\
&\le\frac{18h}{N^2}\operatorname{Tr}_{\mathrm{ad}}\operatorname{ad}_t^2
=\frac{36h}{N},
\qquad \operatorname{Tr}_{\mathrm{ad}}\operatorname{ad}_t^2=2N.
\end{aligned}
\tag{15}
\]

These expressions may be computed on the complexified color space; the positive quadratic form on Hermitian matrices is the same original real form. In particular there is no extra real-dimension factor.

Let \(\operatorname{Tr}_{S_g}\mathcal I_X\) mean the trace of the compression to \(S_g\). The variational principle for the sum of the lowest eigenvalues gives, pointwise for every \(g\),

\[
\operatorname{Tr}_{S_g}\mathcal I_X
\ge\sum_{a=1}^{k}\lambda_a(X)
\ge(k-j+1)\lambda_j(X).
\tag{16}
\]

Sum (15) over a trace-orthonormal basis of \(S_g\), use (16), and integrate the uniform result over (10). This proves

\[
\langle\lambda_j\rangle_{\sigma_N}
\le\frac{36k}{k-j+1}\frac hN,
\qquad
\operatorname{Tr}\sigma_N\mathbf1_{\{\lambda_j>f_N/N\}}
\le\frac{36k}{k-j+1}\frac h{f_N}.
\tag{17}
\]

Substituting \(h=\sqrt{f_N}\) completes (3). The block and its conjugate are auxiliary labels in a positive integral representation of one gauge-invariant position density. Neither a fixed label nor a conditional component is identified with a separate physical Gibbs state.

## Scope

The [actual growing-charge Gibbs estimate](growing-charge-gibbs-energy30.md) supplies first-moment bounds of the same order. The states above show that physical singlet support, the original mass and full fermion operator, and those moment orders alone do not imply that a fixed low eigenvalue exceeds \(f_N/N\) with appreciable probability. The trivial external representation already belongs to every charged family containing degree zero.

The construction does not compute the actual interacting Gibbs weight of the all-low event. In particular, it does not contradict the separated-event suppression obtained by Gibbs minimality, and does not obstruct an additional Gibbs variational, entropy, or thermal identity. No prescribed rank limit, regulator-removal limit, low-temperature coefficient, or strict negation of the original BFSS claim follows.

## Verification

The existing collaborator derived the positive gauge projection and its covariance mixture. Lacia independently checked the normalization, kinetic supersolution, original quartic and Yukawa constants, fixed-index extension, compression trace, and ordinary domain, then assembled and freshly read the entire source. The same collaborator subsequently read every paragraph and all seventeen displays, checked the relevant original-model and full-fiber Yukawa dependencies, and accepted the proof. One terminology correction distinguished the precision operators from their inverse covariances. The [sole complete-source review](low-inertia-moment-obstruction-review38.md) records that audit. This is shared development followed by separate full-source verification, not blind independent discovery.
