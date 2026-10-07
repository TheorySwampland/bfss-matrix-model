# Gaussian inertia count

The number of weak inertia directions admits a global probability bound with a logarithmic loss. It applies to arbitrary density matrices with bounded original kinetic mean, and therefore to the actual unrestricted charged Gibbs states at fixed positive mass. The proof combines the [uniform Gaussian gap](uniform-gaussian-inertia-gap32.md) with a fourth-root resolvent trace and the [scalar kinetic bridge](gaussian-bridge-gibbs-localization33.md). No geometric coverage assumption is imposed on the configuration.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Gaussian gap source](uniform-gaussian-inertia-gap32.md), [bridge source](gaussian-bridge-gibbs-localization33.md), and [moment obstruction](low-inertia-moment-obstruction38.md) were read. Lacia developed the resolvent argument after the direct spectral-count probe did not establish the proposed sharper estimate. The same existing collaborator and root independently checked the complete bounded argument before this source was written. Lacia and root then reread the entire written source, and that collaborator completed a fresh audit of every paragraph and all twenty-two displays, with no correction required; its record is the [sole full-source review](gaussian-inertia-count-review39.md). This is shared development followed by complete written verification, not independent rediscovery of the Gaussian gap theorem.

## Statement

Let \(\mathfrak h_N\) be the real space of traceless Hermitian \(N\times N\) matrices with Hilbert--Schmidt inner product, let \(d=N^2-1\), and let \(N\ge2\). For a Hermitian nine-tuple \(A\), define

\[
\mathcal I_A B=\sum_{I=1}^9[A_I,[A_I,B]],\qquad
0\le\lambda_1(A)\le\cdots\le\lambda_d(A)
\quad\text{on }\mathfrak h_N.
\tag{1}
\]

The same formula defines a positive self-adjoint complex-linear operator on \(M_N(\mathbb C)\). Its additional scalar eigenvector is \(I_N/\sqrt N\), with eigenvalue zero. Put

\[
c_*=\frac{\exp(-80)}{256},\qquad
p_N=\left\lceil4\log_2(2N)\right\rceil,\qquad
J_*=\left\lceil256\exp(1)\right\rceil,\qquad
a_*=\frac{c_*}{8\sqrt{\exp(1)}}.
\tag{2}
\]

Here \(\exp(1)\) is Euler's number; \(e_N\) below is an arbitrary positive inertia-threshold parameter.

Fix any deterministic \(X\in\mathfrak h_N^9\), and let the nine independent Gaussian matrices \(Y_I\) have covariance \((\gamma/N)I\) on \(\mathfrak h_N\), where \(\gamma>0\). Then, uniformly in \(X\),

\[
\boxed{\displaystyle
\mathbb P_Y\!\left\{
\lambda_j(X+Y)\le\frac{c_*\gamma}{p_N}
\right\}
\le
\exp\!\left[
-\frac{c_*N}{2p_N^2}
\left(\left(\frac{j}{\exp(1)}\right)^{1/4}-2\right)_+^2
\right],\quad 1\le j\le d.}
\tag{3}
\]

In particular,

\[
\boxed{\displaystyle
\mathbb P_Y\!\left\{
\lambda_j(X+Y)\le\frac{c_*\gamma}{p_N}
\right\}
\le\exp\!\left(-\frac{a_*N\sqrt j}{p_N^2}\right),
\quad J_*\le j\le d.}
\tag{4}
\]

When \(d<J_*\), the range in (4) is empty and (3) remains valid. The noise is the original nine-tuple of physical adjoint Gaussians, with no replacement by an unconstrained random matrix on color space.

For the probability consequence, use the original kinetic operator \(T=-\Delta/(2N)\) on the nine real traceless coordinate spaces. Let \(\rho\) be any density matrix in the ambient coefficient space, or in its physical \(SU(N)\)-invariant subspace, with finite kinetic mean. For every \(e_N>0\) and \(J_*\le j\le d\),

\[
\boxed{\displaystyle
\operatorname{Tr}\rho\,
\mathbf1_{\{\lambda_j(X)\le e_N/N\}}
\le
2\exp\!\left(-\frac{a_*N\sqrt j}{2p_N^2}\right)
\;+
\frac{16e_Np_N^3}{a_*c_*\sqrt j}\,
\frac{\operatorname{Tr}\rho T}{N^2}.}
\tag{5}
\]

The coefficient factor may include all original fermions and any original external representation. It introduces no dimension factor in (5).

## Heat mixture

Fix \(A\) and choose a full Hermitian Hilbert--Schmidt orthonormal eigenbasis \(b_0,\ldots,b_d\) of \(\mathcal I_A\), with \(b_0=I_N/\sqrt N\). Write \(\lambda_0=0\). For \(t,v>0\), set

\[
K_v=(1+t\mathcal I_A)^{-v},\qquad
Z_v=\operatorname{Tr}_{M_N(\mathbb C)}K_v
=\sum_{a=0}^d(1+t\lambda_a)^{-v},\qquad
S_v=\sum_{a=0}^d(1+t\lambda_a)^{-v}b_a^2.
\tag{6}
\]

The trace in (6) is the unnormalized trace of an operator on the \(N^2\)-dimensional complex matrix space. In particular, \(1\le Z_v\le N^2\). The scalar direction is included here, although it is excluded from the index \(j\) in (1).

Each heat operator \(\exp(-s\mathcal I_A)\), \(s\ge0\), is a probability mixture of unitary conjugations. To see its normalization directly, for a single Hermitian \(A_I\) and a standard real Gaussian \(g\), diagonalization gives

\[
\exp(-s\,\mathrm{ad}_{A_I}^2)(B)
=\mathbb E_g\!\left[
e^{i\sqrt{2s}\,gA_I}B e^{-i\sqrt{2s}\,gA_I}
\right],\qquad
e^{-s\mathcal I_A}
=\lim_{n\to\infty}
\left(\prod_{I=1}^9e^{-(s/n)\mathrm{ad}_{A_I}^2}\right)^n.
\tag{7}
\]

Each product on the right is a probability mixture of unitary conjugations. The finite-dimensional convex hull of the compact set of such conjugation operators is compact, so the Trotter limit remains a probability mixture. The Gamma identity then gives

\[
K_v
=\frac1{\Gamma(v)}\int_0^\infty r^{v-1}e^{-r}
e^{-tr\mathcal I_A}\,dr
=\mathbb E\,[B\mapsto UBU^*],
\qquad
\frac1{\Gamma(v)}\int_0^\infty r^{v-1}e^{-r}\,dr=1,
\tag{8}
\]

for a unitary-valued random variable \(U\). Its distribution depends on \(A,t,v\); no independence from them is needed.

For a full Hermitian Hilbert--Schmidt orthonormal basis, completeness says \(\sum_a b_a Cb_a=\operatorname{Tr}(C)I_N\) for every complex matrix \(C\). Applying this to (8), and separately taking the superoperator trace, yields

\[
\begin{aligned}
S_v
&=\sum_aK_v(b_a)b_a
=\mathbb E\!\left[U\sum_a b_aU^*b_a\right]
=\mathbb E\,[U\,\overline{\operatorname{Tr}U}],\\
Z_v&=\mathbb E\,|\operatorname{Tr}U|^2,\\
\boxed{\displaystyle
0\le S_v\le\sqrt{Z_v}\,I_N.}
\end{aligned}
\tag{9}
\]

Indeed, \(S_v\) is positive by (6), while its operator norm is at most \(\mathbb E|\operatorname{Tr}U|\le\sqrt{\mathbb E|\operatorname{Tr}U|^2}\). All traces in (9) are unnormalized. This is why neither a factor \(N\) nor a factor \(N^{-1}\) occurs in the last line.

## Resolvent gradient

Keep \(t>0\) fixed and let \(p>0\). Abbreviate

\[
w_a=(1+t\lambda_a)^{-p-1},\qquad
Q_w=\sum_aw_a\,\mathrm{ad}_{b_a}^2,\qquad
E_w=\sum_I\langle A_I,Q_wA_I\rangle
=\sum_a\lambda_aw_a
=\frac{Z_p-Z_{p+1}}t.
\tag{10}
\]

The scalar basis vector contributes zero to \(Q_w\) and \(E_w\). For every complex matrix \(B\), the commutator form obeys

\[
\begin{aligned}
\langle B,Q_wB\rangle
&=\sum_aw_a\|[b_a,B]\|_{\mathrm{HS}}^2\\
&\le2\operatorname{Tr}(B^*S_{p+1}B)
+2\operatorname{Tr}(B^*B S_{p+1})
\le4\sqrt{Z_{p+1}}\,\|B\|_{\mathrm{HS}}^2,\\
0&\le Q_w\le4\sqrt{Z_{p+1}}\,I.
\end{aligned}
\tag{11}
\]

Differentiating the trace functional with respect to the real Hermitian coordinates of the nine-tuple gives

\[
\nabla_{A_I}Z_p=-2pt\,Q_wA_I,\qquad
\sum_I\|Q_wA_I\|_{\mathrm{HS}}^2
\le4\sqrt{Z_{p+1}}\,E_w.
\tag{12}
\]

The trace derivative is valid across eigenvalue collisions: it follows directly from the derivative of the smooth matrix function under the trace. Since \(Q_wA_I\) is traceless Hermitian, the same gradient formula applies on \(\mathfrak h_N^9\).

For \(F_{p,t}(A)=Z_p(A)^{1/4}\), equations (10)--(12) imply

\[
\begin{aligned}
|\nabla F_{p,t}|^2
&\le p^2t\,
\sqrt{\frac{Z_{p+1}}{Z_p}}
\left(1-\frac{Z_{p+1}}{Z_p}\right)
\le p^2t,\\
\boxed{\displaystyle
|F_{p,t}(A)-F_{p,t}(A')|
\le p\sqrt t\,|A-A'|.}
\end{aligned}
\tag{13}
\]

Here \(|A-A'|^2=\sum_I\|A_I-A'_I\|_{\mathrm{HS}}^2\). The estimate is global and uniform in the ambient rank, in the deterministic tuple, and in its norm.

## Gaussian estimate

Set \(p=p_N\) and \(t=(c_*\gamma)^{-1}\). On the event \(\lambda_1(X+Y)\ge c_*\gamma\), every traceless term in \(Z_p\) is at most \(2^{-p}\). The [Gaussian gap theorem, (3)](uniform-gaussian-inertia-gap32.md), therefore gives

\[
\begin{aligned}
\mathbb E_Y F_{p,t}(X+Y)
&\le(1+N^2 2^{-p})^{1/4}
+2\sqrt N\,e^{-6N}<2,\\
N^2 2^{-p}&\le\frac1{16N^2},\qquad N\ge2.
\end{aligned}
\tag{14}
\]

The factor \(\sqrt N\) in the exceptional contribution is the global maximum of \(Z_p^{1/4}\). Thus (14) is uniform in every deterministic midpoint and requires no separate bound on that midpoint.

For a real Gaussian with covariance \(\sigma^2 I\), an \(L\)-Lipschitz function satisfies \(\mathbb P\{F\ge\mathbb EF+r\}\le\exp[-r^2/(2\sigma^2L^2)]\) for \(r\ge0\). The normalization follows, for example, from the Gaussian logarithmic Sobolev inequality \(\operatorname{Ent}(e^{sF})\le(\sigma^2s^2/2)\mathbb E(e^{sF}|\nabla F|^2)\) and the Herbst integration; bounded smooth approximation gives the Lipschitz statement. In the present original real coordinates, \(\sigma^2=\gamma/N\) and (13) gives \(\sigma^2L^2=p^2/(c_*N)\).

On the event in (3), at least \(j\) traceless eigenvalues satisfy \(t\lambda_a\le1/p\), so

\[
Z_p\ge1+j(1+1/p)^{-p}
\ge1+\frac j{\exp(1)},\qquad
F_{p,t}\ge\left(\frac j{\exp(1)}\right)^{1/4}.
\tag{15}
\]

Applying concentration with (14) proves (3). If \(j\ge J_*\), the last quantity in (15) is at least four, so subtracting the mean bound two leaves at least half of it. This proves (4) with the value of \(a_*\) in (2). The original exceptional probability \(2e^{-6N}\) has already been used inside the mean estimate; it is not added back to (4).

## Kinetic bridge

Fix \(e_N>0\), \(J_*\le j\le d\), and set

\[
\tau=\frac{2p_Ne_N}{c_*N},\qquad
\varepsilon_{N,j}=\exp\!\left(-\frac{a_*N\sqrt j}{p_N^2}\right),\qquad
J=\mathbf1_{\{\lambda_j(X)\le e_N/N\}},\qquad
K_\tau=e^{-\tau T}.
\tag{16}
\]

In the original \(9d\) real coordinates, completing the square in the two free kernels gives a Gaussian midpoint with covariance \(\tau/(2N)\). Thus (4) applies conditionally on every midpoint, with \(\gamma=\tau/2\) and \(c_*\gamma/p_N=e_N/N\). The closed bad set in (16) is permitted by (4). The scalar kernel and Schur estimates are

\[
\begin{aligned}
0\le(K_\tau J K_\tau)(x,y)
&\le\varepsilon_{N,j}\,k_{2\tau}(x,y),\\
\|K_\tau J K_\tau\|_{2\to2}
&\le\varepsilon_{N,j},\qquad
\|JK_\tau\|_{2\to2}^2\le\varepsilon_{N,j},\\
\|J\mathbf1_{[0,\Lambda]}(T)\|^2
&\le\varepsilon_{N,j}e^{2\tau\Lambda},
\qquad \Lambda>0.
\end{aligned}
\tag{17}
\]

These statements follow exactly as in [the bridge source, (5)--(9)](gaussian-bridge-gibbs-localization33.md). Kernel domination is used for the Schur estimate; it is not interpreted as an operator-order inequality with \(\varepsilon_{N,j}K_{2\tau}\). Tensoring with the original coefficient identity preserves the norms. Since \(\lambda_j\) is gauge invariant, all the scalar operators in (17) commute with the combined gauge action, so the same estimates hold on the original physical multiplicity space.

For any density matrix \(\rho\) in either space, the Hilbert--Schmidt triangle inequality applied to \(J\rho^{1/2}\), split by \(P_\Lambda=\mathbf1_{[0,\Lambda]}(T)\), yields

\[
\begin{aligned}
(\operatorname{Tr}\rho J)^{1/2}
&\le\|JP_\Lambda\rho^{1/2}\|_{\mathrm{HS}}
+\|J(1-P_\Lambda)\rho^{1/2}\|_{\mathrm{HS}}\\
&\le\sqrt{\varepsilon_{N,j}e^{2\tau\Lambda}}
+\sqrt{\frac{\operatorname{Tr}\rho T}{\Lambda}},\\
\operatorname{Tr}\rho J
&\le2\varepsilon_{N,j}e^{2\tau\Lambda}
+\frac{2\operatorname{Tr}\rho T}{\Lambda}.
\end{aligned}
\tag{18}
\]

Only a finite kinetic mean is required. No commutation of \(\rho\) with \(T\), \(J\), or \(P_\Lambda\) is assumed, and no interacting form estimate is applied to the two spectral pieces. Choose

\[
\Lambda=\frac{a_*N\sqrt j}{4\tau p_N^2}
=\frac{a_*c_*N^2\sqrt j}{8e_Np_N^3},\qquad
2\tau\Lambda=\frac{a_*N\sqrt j}{2p_N^2}.
\tag{19}
\]

Substitution into (18) proves (5). All operations take place in the original free kinetic form domain or use bounded spectral projections. The result is a position-probability estimate and requires no ordinary Dirichlet boundary construction.

## Actual Gibbs state

Fix \(m,B>0\) and a compact interval \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Let \(E\) be any irreducible constituent of \(\mathrm{ad}^{\otimes q}\) with \(0\le q\le BN\). Use the original Hamiltonian and normalized unrestricted trace

\[
\begin{gathered}
\mathcal H_E=
\bigl[L^2(\mathbb R^{9d})\otimes\mathcal F_N\otimes E\bigr]^{SU(N)},
\qquad \mathcal F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\\
H_E=(T+V+F+M_m)|_{\mathcal H_E},\qquad
M_m=\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2,\\
\rho_E(\beta)=\frac{e^{-\beta H_E}}{\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E}},
\qquad
\operatorname{Tr}\rho_E(\beta)T\le C_T(m,I,B)N^2.
\end{gathered}
\tag{20}
\]

The last line is the established [growing-charge Gibbs moment bound, (22)](growing-charge-gibbs-energy30.md). The symbols \(V,F\) denote the original quartic interaction and complete signed Yukawa operator. Applying (5) to this actual state gives

\[
\boxed{\displaystyle
\operatorname{Tr}\rho_E(\beta)
\mathbf1_{\{\lambda_j(X)\le e_N/N\}}
\le
2\exp\!\left(-\frac{a_*N\sqrt j}{2p_N^2}\right)
+\frac{16C_T(m,I,B)}{a_*c_*}\,
\frac{e_Np_N^3}{\sqrt j},
\quad J_*\le j\le d.}
\tag{21}
\]

All constants are uniform over the displayed representation budget and temperature interval. The original full Fock space and external carrier are retained throughout the bridge restriction and normalization.

Consequently, for sequences \(e_N\ge1\) and \(J_*\le j_N\le N^2-1\),

\[
\frac{j_N}{e_N^2p_N^6}\longrightarrow\infty
\quad\Longrightarrow\quad
\sup_{\substack{\beta\in I\\E\subset\mathrm{ad}^{\otimes q},\ q\le BN}}
\operatorname{Tr}\rho_E(\beta)
\mathbf1_{\{\lambda_{j_N}(X)\le e_N/N\}}
\longrightarrow0.
\tag{22}
\]

Equivalently, the count of traceless inertia eigenvalues at most \(e_N/N\) is smaller than \(j_N\) with probability tending to one under this condition. The same conclusion holds for every family of original density matrices satisfying a uniform \(O(N^2)\) kinetic mean.

## Scope

The suppression scale proved here is \(j_N\gg e_N^2(\log N)^6\). The Gaussian estimate uses threshold \(c_*\gamma/p_N\) and exponent \(N\sqrt j/p_N^2\). The stronger fixed-threshold Gaussian estimate with exponent \(N\sqrt j\), and the corresponding scale \(j_N\gg e_N^2\), remain unproved by this argument.

This growing-count statement is consistent with the [fixed-index moment obstruction](low-inertia-moment-obstruction38.md): it gives no vanishing bound for a fixed \(j\) when \(e_N\to\infty\). It does not turn a first-moment bound into fixed-index suppression, establish a charged-to-singlet comparison on the resulting region, or complete any full-sequence pressure, energy, mass-removal, or low-temperature conclusion. No conditional Gibbs state, geometric tube cover, or interacting heat-kernel positivity is used.
