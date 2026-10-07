# Gaussian bridge Gibbs localization

At fixed positive scalar mass, every actual charged Gibbs state of adjoint degree \(O(N)\) can be localized to the ordinary Dirichlet region \(\lambda_{\min}(\mathcal I_X)>a/N\) at a rank-independent logarithmic heat cost. The position probability is normalized by the original unrestricted charged multiplicity trace. All original fermions and interactions are retained.

The [uniform Gaussian inertia gap](uniform-gaussian-inertia-gap32.md) first controls a scalar free-kinetic Brownian bridge. A Schur estimate then bounds the overlap of its bad configuration region with a low-kinetic-energy spectral subspace. Splitting an arbitrary density matrix across that subspace converts an actual kinetic mean \(O(N^2)\) into a fixed positive good-region probability. The existing binary entropy localization closes the relative Dirichlet estimate with no interacting-kernel positivity assumption.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Gaussian gap source](uniform-gaussian-inertia-gap32.md), [adjoint Gibbs localization](adjoint-gibbs-spectral-localization27.md), and [growing-charge Gibbs energy](growing-charge-gibbs-energy30.md) were read. Root proposed the bridge and kinetic spectral split and independently checked its constants. Lacia completed the density-matrix and ordinary Dirichlet argument; the same existing collaborator checked these steps during development and subsequently accepted every display and the complete proof in the [sole full-source review](gaussian-bridge-gibbs-localization-review33.md). This is shared development followed by full verification, not independent rediscovery of the Gaussian theorem.

## Actual charged trace

Fix \(m,B>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Put \(d=N^2-1\), \(M=9d\), and let \(E\) be any irreducible constituent of \(\mathrm{ad}^{\otimes q}\), \(0\le q\le BN\). Use the original physical multiplicity space and Hamiltonian

\[
\begin{gathered}
\mathcal H_E=
[L^2(\mathbb R^{M})\otimes\mathcal F_N\otimes E]^{SU(N)},
\qquad \mathcal F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\\
H_E=(T+V+F+M_m)|_{\mathcal H_E},\qquad
T=-\frac{\Delta}{2N},\qquad
M_m=\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2,\\
Z_E(\beta)=\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E},
\qquad \rho_E(\beta)=Z_E(\beta)^{-1}e^{-\beta H_E}.
\end{gathered}
\tag{1}
\]

Here \(V,F\) are the prescribed quartic and complete signed Yukawa operators. The trace contains no extra external dimension factor. The established coercivity and actual charged-Gibbs result supply a constant \(C_T=C_T(B,m,I)\ge1\) such that

\[
H_E+\frac{32d}{m^2}\ge T+V+\frac12M_m,\qquad
\sup_{\substack{N\ge2,\;\beta\in I\\E\subset\mathrm{ad}^{\otimes q},\;q\le BN}}
\frac{\operatorname{Tr}\rho_E(\beta)T}{N^2}\le C_T.
\tag{2}
\]

The first inequality is an ambient componentwise form bound. The second is [growing-charge Gibbs energy, (22)](growing-charge-gibbs-energy30.md), proved for these actual unrestricted states. In particular, all traces in (1) are finite and positive. No conditional corner state is replaced by \(\rho_E\).

Let \(\lambda_1(X)=\lambda_{\min}(\mathcal I_X)\) on traceless Hermitian color matrices, where \(\mathcal I_X=\sum_I\mathrm{ad}_{X_I}^2\). Define

\[
c_*=\frac{e^{-80}}{256},\qquad
a=\frac{c_*}{32C_T},\qquad
g_N=\frac aN,\qquad
\mathcal D_N=\{X:\lambda_1(X)>g_N\}.
\tag{3}
\]

Write \(Z_E^{\mathcal D_N}(\beta)\) for the ordinary Dirichlet trace of the same original Hamiltonian on \([L^2(\mathcal D_N)\otimes\mathcal F_N\otimes E]^{SU(N)}\). The result is

\[
\boxed{\displaystyle
0\le
\log\frac{Z_E(\beta)}{Z_E^{\mathcal D_N}(\beta)}
\le C_{B,m,I},
\qquad N\ge2,\quad \beta\in I,\quad q\le BN.}
\tag{4}
\]

An explicit finite choice of the upper constant is given below. The gap coefficient may be very small; it is positive and independent of rank and of the allowed representation.

## Scalar kinetic bridge

For \(\tau>0\), the ambient free semigroup \(K_\tau=e^{-\tau T}\) has scalar kernel

\[
k_\tau(x,z)=
\left(\frac{N}{2\pi\tau}\right)^{M/2}
\exp\!\left(-\frac{N|x-z|^2}{2\tau}\right).
\tag{5}
\]

The variables are the original real traceless coordinates. Let
\(\mathcal B_\tau=\{z:\lambda_1(z)<c_*\tau/2\}\) and \(J_\tau=\mathbf1_{\mathcal B_\tau}\). Completing the square gives the exact bridge identity

\[
\begin{gathered}
\frac{k_\tau(x,z)k_\tau(z,y)}{k_{2\tau}(x,y)}
=\left(\frac{N}{\pi\tau}\right)^{M/2}
\exp\!\left(-\frac{N}{\tau}
\left|z-\frac{x+y}{2}\right|^2\right),\\
\frac{(K_\tau J_\tau K_\tau)(x,y)}{k_{2\tau}(x,y)}
=\mathbb P\left\{\frac{x+y}{2}+G_\tau\in\mathcal B_\tau\right\},
\qquad
\operatorname{Cov}(G_\tau)=\frac{\tau}{2N}I_M.
\end{gathered}
\tag{6}
\]

The midpoint is an arbitrary deterministic traceless nine-tuple. The [Gaussian gap theorem, (3)](uniform-gaussian-inertia-gap32.md), with noise parameter \(\gamma=\tau/2\), therefore gives

\[
0\le(K_\tau J_\tau K_\tau)(x,y)
\le\varepsilon_N k_{2\tau}(x,y),
\qquad \varepsilon_N=2e^{-6N}.
\tag{7}
\]

This is a statement about the positive scalar free kernel. Integrating its upper bound in either kernel variable and applying the Schur test proves

\[
\|K_\tau J_\tau K_\tau\|_{2\to2}\le\varepsilon_N,
\qquad
\|J_\tau K_\tau\|_{2\to2}^2\le\varepsilon_N.
\tag{8}
\]

The second equality of norms uses \(J_\tau^2=J_\tau\). No operator-order comparison with \(\varepsilon_N K_{2\tau}\) is inferred from (7).

Tensoring with the identity on \(\mathcal F_N\otimes E\) leaves these operator norms unchanged. The scalar \(T\), \(K_\tau\), and \(J_\tau\) commute with the combined gauge action, so restriction to \(\mathcal H_E\) preserves (8). This step introduces no fermion or carrier dimension factor and uses no kernel of the interacting Hamiltonian.

## Arbitrary density matrix

Let \(P_\Lambda=\mathbf1_{[0,\Lambda]}(T)\) for \(\Lambda>0\). The inverse free semigroup is bounded on this spectral subspace, so (8) implies

\[
\|J_\tau P_\Lambda\|^2
=\|J_\tau K_\tau e^{\tau T}P_\Lambda\|^2
\le\varepsilon_N e^{2\tau\Lambda}
=:\delta_{N,\tau,\Lambda}.
\tag{9}
\]

For any density matrix \(\rho\) in the ambient coefficient space or in \(\mathcal H_E\), with finite kinetic mean, apply the Hilbert–Schmidt triangle inequality to \(J_\tau\rho^{1/2}\). It gives

\[
\begin{aligned}
\bigl(\operatorname{Tr}\rho J_\tau\bigr)^{1/2}
&\le
\|J_\tau P_\Lambda\rho^{1/2}\|_{\rm HS}
+\|J_\tau(1-P_\Lambda)\rho^{1/2}\|_{\rm HS}\\
&\le \sqrt{\delta_{N,\tau,\Lambda}}
+\sqrt{\operatorname{Tr}\rho(1-P_\Lambda)}
\le\sqrt{\delta_{N,\tau,\Lambda}}
+\sqrt{\frac{\operatorname{Tr}\rho T}{\Lambda}},\\
\boxed{\displaystyle
\operatorname{Tr}\rho J_\tau
\le2\varepsilon_Ne^{2\tau\Lambda}
+\frac{2\operatorname{Tr}\rho T}{\Lambda}.}
\end{aligned}
\tag{10}
\]

No commutation of \(\rho\) with \(T\), \(P_\Lambda\), or \(J_\tau\) is assumed. In particular, the split does not identify the charged Gibbs state with a free Gibbs state. No interacting form energy of either spectral piece is needed.

For the actual states in (1), choose

\[
\Lambda_N=8C_TN^2,\qquad
\tau_N=\frac N{\Lambda_N}=\frac1{8C_TN},
\qquad 2g_N=\frac{c_*\tau_N}{2}.
\tag{11}
\]

Then \(\tau_N\Lambda_N=N\), and (2), (10) give the uniform actual position probability

\[
\boxed{\displaystyle
\operatorname{Tr}\rho_E(\beta)
\mathbf1_{\{\lambda_1<2g_N\}}
\le t_N:=\frac14+4e^{-4N}
\le t_*:=\frac14+4e^{-8}<\frac12.}
\tag{12}
\]

The estimate includes every \(N\ge2\). Its gain over the earlier full-inertia inverse-trace argument comes from the exponentially small bridge probability before taking the kinetic spectral split.

## Ordinary Dirichlet localization

Let \(\vartheta(s)\) be zero for \(s\le1\), linear with slope \(\pi/2\) on \(1<s<2\), and equal to \(\pi/2\) for \(s\ge2\). Define

\[
\chi_{\rm g}=\sin\vartheta(\lambda_1/g_N),\qquad
\chi_{\rm b}=\cos\vartheta(\lambda_1/g_N),\qquad
\chi_{\rm g}^2+\chi_{\rm b}^2=1,\qquad
\mathcal B_N=\{\lambda_1<2g_N\}.
\tag{13}
\]

These are invariant scalar locally Lipschitz functions. The map
\(f\mapsto(\chi_{\rm g}f,\chi_{\rm b}f)\) is an isometry into the direct sum of the original charged Dirichlet spaces on \(\mathcal D_N,\mathcal B_N\), including their form domains.

For the domain assertion, first take a compact smooth physical vector and replace a cutoff \(\chi\) by \((\chi-\eta)_+\). Its support is a compact subset of the corresponding open set. Lipschitz form approximation gives compact Dirichlet vectors there; gauge averaging preserves the open set and equivariance. As \(\eta\downarrow0\), the weak gradients converge in \(L^2\), using \(\nabla\chi=0\) almost everywhere on its zero set. All multiplication forms converge by domination. Approximation in the original regulated form domain then gives the asserted ordinary Dirichlet extension. No regularity of the spectral boundary is required.

The map \(L_Xt=(i[t,X_I])_I\) has singular values two-Lipschitz in \(X\), because \(\|L_{\Delta X}\|\le2|\Delta X|\). Hence
\(|\nabla\lambda_1|\le4\sqrt{\lambda_1}\) almost everywhere, including across spectral crossings. The exact original IMS allowance is consequently

\[
\begin{aligned}
W_{\rm IMS}
&=\frac1{2N}\left(|\nabla\chi_{\rm g}|^2
+|\nabla\chi_{\rm b}|^2\right)\\
&\le\frac{4\pi^2}{Ng_N}
\mathbf1_{\{g_N<\lambda_1<2g_N\}},\qquad
\operatorname{Tr}\rho_E W_{\rm IMS}
\le\frac{4\pi^2}{a}\,t_N .
\end{aligned}
\tag{14}
\]

In particular, this localization has rank-independent kinetic cost. The scalar cutoffs commute with every original matrix-valued multiplication term, so their two branch energies sum to the original energy plus (14), with the complete signed Yukawa term retained.

Set \(p=\operatorname{Tr}(\chi_{\rm b}\rho_E\chi_{\rm b})\le t_N\), and normalize the two nonzero branch states. The cutoff isometry preserves the nonzero spectrum of \(\rho_E\); pinching into its two output blocks increases entropy and adds at most the binary entropy. Combining this with IMS and the Gibbs variational principle on each original Dirichlet space gives

\[
\log Z_E-\beta\operatorname{Tr}\rho_E W_{\rm IMS}
\le h(p)+(1-p)\log Z_E^{\mathcal D_N}
+p\log Z_E^{\mathcal B_N},
\qquad h(p)=-p\log p-(1-p)\log(1-p).
\tag{15}
\]

All quantities are finite on nonzero branches. The original Gibbs entropy is finite by nearby-temperature trace bounds; binary pinching adds at most \(\log2\). Coercivity, the finite original form mean, and (14) bound each positive shifted branch energy. Zero-weight branches are omitted, with the usual continuous convention for \(h\).

Ordinary Dirichlet min–max gives
\(Z_E^{\mathcal B_N}\le Z_E\) and \(Z_E^{\mathcal D_N}\le Z_E\).
The first inequality uses the very same unrestricted charged partition function as in the left side of (15). Its contribution cancels exactly after collecting terms:

\[
\begin{aligned}
0\le\log\frac{Z_E}{Z_E^{\mathcal D_N}}
&\le\frac{h(p)+\beta\operatorname{Tr}\rho_EW_{\rm IMS}}{1-p}\\
&\le
\frac{h(t_*)+(4\pi^2\beta_+/a)t_*}{1-t_*}
=:C_{B,m,I}<\infty.
\end{aligned}
\tag{16}
\]

The last step uses \(p\le t_N\le t_*<1/2\), monotonicity of \(h\) on that interval, and (14). This proves (4), uniformly over the complete linear degree budget and the given temperature interval. It uses the same unrestricted charged trace throughout the entropy cancellation and requires no separate tail-entropy estimate.

## Scope

The conclusion concerns the actual unrestricted charged Gibbs state and its own ordinary Dirichlet trace. It improves the previous fixed-index \(N^{-2}\) inertia threshold to a full smallest-inertia threshold \(a/N\), with logarithmic cost \(O_{B,m,I}(1)\). It does not arise by conditioning the nonphysical Gaussian displacement channel or by assuming a cheap physicalization of its noise label.

The constant depends on the fixed positive mass and temperature interval; no mass-uniform conclusion is asserted. The region \(\lambda_1>a/N\) does not imply the stronger threshold \(\lambda_2>N^{-1/2}\) required by the existing [shrinking-gap growing-charge comparison](shrinking-gap-charge-heat31.md). A charged-to-singlet comparison whose constants work at the new threshold remains separate. No complete leading rank defect, full-sequence pressure or energy limit, mass-removal limit, low-temperature exponent, or coefficient is established.
