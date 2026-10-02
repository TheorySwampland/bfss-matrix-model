# Degree weighted rank comparison

Overlapping principal corners give a global entropy comparison weighted by the color dimensions. For the actual singlet Gibbs state, its entropy remainder is \(O_{m,I,x_0}(k+1)\) when \(n=N-k\ge x_0N\). Combining this comparison with the exact dilated corner energy gives a pressure inequality at the same temperature and mass, retaining the charged multiplicity denominator. The charge entropy and the quartic/Yukawa energy defect remain explicit; neither is proved subplanar for a fixed positive deletion fraction.

The complete [entry](../ENTRY.md) and prescribed [problem](../input/problem.md) were read. The actual Gibbs occupation bound, corner charge decomposition, and Haar energy coefficients are those of [Interacting rank control](interacting-rank-control.md). The exact energy calculation and a genuine singlet family with an extensive positive energy defect are recorded separately in [Corner coupling flow](corner-coupling-flow.md). The complete entropy argument, the same-parameter pressure comparison, and the finite fermionic charge test pass the [independent review](degree-weighted-rank-comparison-review.md).

## Statement

Fix \(m>0\) and \(I\Subset(0,\infty)\). Let \(\rho_N\) be the actual full-singlet Gibbs state at inverse temperature \(\beta\in I\), viewed as a density matrix on the ambient boson and fermion Hilbert space. For \(N>n\ge2\), put

\[
k=N-n,\qquad x=\frac nN,\qquad
d=N^2-1,\qquad d_n=n^2-1,\qquad
\alpha=\frac{d_n}{d},\qquad
\gamma=\frac{n(n-1)}{N(N-1)}.
\tag{1}
\]

Let \(\rho_A\) be its marginal on the embedded \(\mathfrak{su}(n)\) color modes, with all nine bosonic and eight complex fermionic species retained. Write \(S_N=S(\rho_N)\) and \(S_A=S(\rho_A)\). The established occupation estimate supplies a rank-independent \(A_Q\) such that

\[
\langle Q_N\rangle_{\rho_N}\le A_QN^2,\qquad
Q_N=T_N+\frac N2r^2-\frac{9d}{2},\qquad
\Lambda=9g(4A_Q/27)+8\log2,
\quad
g(u)=(u+1)\log(u+1)-u\log u.
\tag{2}
\]

Then

\[
\boxed{
S_N\le\gamma^{-1}S_A+\Lambda\frac Nn,
\qquad
S_N\le\alpha^{-1}S_A+\Lambda\left(1+\frac{Nk}{n}\right).
}
\tag{3}
\]

The entropy proof only needs an even, \(SU(N)\)-invariant density matrix satisfying the occupation bound in (2); support on full singlets is needed for the subsequent singlet pressure interpretation.

Decompose the actual corner state as

\[
\rho_A=\bigoplus_\lambda p_\lambda
\frac{1_{V_\lambda}}{d_\lambda}\otimes\sigma_\lambda,
\qquad
d_\lambda=\dim V_\lambda,
\qquad
\chi_A=H(p)+2\sum_\lambda p_\lambda\log d_\lambda.
\tag{4}
\]

Use the rank-\(n\) ambient Hamiltonian with the prescribed coefficients, and its charged multiplicity partition functions \(Z^{\mathrm{mult}}_{n,m,\lambda}(\beta)\). Define the rank-\(N\) multiplication observable

\[
\begin{aligned}
G(X)&=\sum_{I,J}
\left[
\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2
\right],\\
\mathcal D_{N,x}
&=\frac{N^2}{2(N^2-4)}G
-\frac{N^2-2}{N^2-4}V_N
-\frac{F_N}{1+\sqrt x}.
\end{aligned}
\tag{5}
\]

Here \(V_N\) and \(F_N\) are the actual BFSS quartic and Yukawa terms, including their prescribed coefficients. No sign is assigned to \(\mathcal D_{N,x}\). The resulting pressure comparison is

\[
\boxed{
\begin{aligned}
\log Z^s_{N,m}(\beta)
\le{}&
\alpha^{-1}\sum_\lambda p_\lambda
\log\frac{Z^{\mathrm{mult}}_{n,m,\lambda}(\beta)}{d_\lambda}
+\alpha^{-1}\chi_A\\
&+\beta(1-x)
\langle\mathcal D_{N,x}\rangle_{\rho_N}
+\Lambda\left(1+\frac{Nk}{n}\right).
\end{aligned}
}
\tag{6}
\]

In particular, dividing (6) by \(d\) gives the factor \(1/d_n\) on the charged rank-\(n\) variational term. The temperature and scalar mass are unchanged. At \(n=N\), the rank comparison is the identity; the formulas containing \(N^2-4\) are only used for the nontrivial case in (1).

## Entropy of a color subspace

For a real color subspace \(L\subset\mathfrak{su}(N)\) of dimension \(b\), let \(Q_L\) be the occupation of its nine bosonic species, using the frequency-one oscillators of mass \(N\). Gauge invariance and irreducibility of the adjoint representation give

\[
\langle Q_L\rangle_{\rho_N}
=\frac bd\langle Q_N\rangle_{\rho_N}
\le\frac{4A_Q}{3}b.
\tag{7}
\]

The maximum entropy at a given mean total bosonic occupation is the product thermal state with equal occupations. The \(8b\) complex fermionic modes have entropy at most \(8b\log2\). Subadditivity between bosons and fermions consequently gives

\[
S(\rho_L)
\le9b\,g(4A_Q/27)+8b\log2
=\Lambda b.
\tag{8}
\]

This estimate applies to Cartan subspaces, arbitrary unit traceless diagonal directions, and the complete corner. It ensures finiteness of all entropies below. The estimates use the actual Gibbs occupation bound, without an occupation cutoff or an auxiliary Hamiltonian.

## Overlapping corner

Split the real color space as \(D\oplus E\), where \(D\) is the traceless diagonal Cartan space and \(E\) is the off-diagonal space. Thus \(D\) has dimension \(N-1\), while \(E\) consists of two real color directions for every unordered pair of distinct matrix indices.

For every \(n\)-element subset \(S\subset\{1,\ldots,N\}\), let \(E_S\) consist of the off-diagonal directions whose two indices lie in \(S\), and let \(D_S\) be the traceless diagonal space supported on \(S\). The principal corner is \(A_S=E_S\oplus D_S\). Every off-diagonal color direction belongs to the same fraction \(\gamma\) of these corners.

The exact-cover form of quantum Shearer's inequality, conditioned on all Cartan modes, gives

\[
\gamma\,[S_N-S(\rho_D)]
\le\mathbb E_S\,S(E_S\mid D)
\le\mathbb E_S\,S(E_S\mid D_S)
=S_A-S(\rho_{D_S}).
\tag{9}
\]

For the second inequality, decompose \(D=D_S\oplus(D\ominus D_S)\) and apply strong subadditivity. Permutation matrices, adjusted by an irrelevant scalar phase to lie in \(SU(N)\), conjugate any principal subset to any other; hence the final two entropies do not depend on \(S\).

For completeness, exact-cover Shearer follows directly from the chain rule. Order the off-diagonal color factors. If \(E_{<i}\) denotes the preceding factors, strong subadditivity gives

\[
\begin{aligned}
S(E_S\mid D)
&=\sum_{i\in E_S}
S(i\mid D,E_S\cap E_{<i})\\
&\ge\sum_{i\in E_S}S(i\mid D,E_{<i}).
\end{aligned}
\tag{10}
\]

Averaging counts every summand exactly \(\gamma\) times. Exact coverage is the point that makes this argument valid even when some conditional entropies are negative.

The factors in (9)–(10) include physical CAR modes. A single ordinary tensor ordering need not identify every noncontiguous CAR marginal simultaneously. Instead, for each use of strong subadditivity, order its three disjoint regions as \(I\setminus J\), \(I\cap J\), and \(J\setminus I\). All four regions in that inequality are contiguous intervals in this ordering. The Gibbs density is even. Its odd local expectations vanish, and the prefix parity strings cancel on even operators within each contiguous interval. The physical CAR marginal therefore has the same density matrix as the ordinary tensor marginal in this particular ordering. Attaching the corresponding bosonic factors gives the required mixed boson/fermion inequality. The same argument applies to two-region subadditivity.

As a primary reference, Moriya's [*Validity and failure of some entropy inequalities for CAR systems*](https://arxiv.org/pdf/math-ph/0405042), §1, proves strong subadditivity for CAR subsystems through the commuting-square conditional expectations; Theorem 6 gives the triangle inequality for even states. The contiguous-region argument above also explains why the presence of the bosonic factors causes no change. Finite oscillator moments permit the finite-entropy form of these inequalities, or passage from finite occupation approximations.

## Cartan comparison

For this entropy proof only, append one pure color factor in the identity-matrix direction, with nine bosonic oscillator vacua and eight complex fermionic vacua. The bosonic vacua have mass \(N\) and frequency one, matching (2). This pure factor changes no entropy. Rotate \(D\) together with this identity direction into the \(N\) orthonormal diagonal matrix directions \(E_{ii}\). The extended state is permutation invariant.

The \(n\)-element diagonal subsets form an exact cover with coverage \(n/N=x\). Applying Shearer to these \(N\) diagonal color factors and then subadditivity within a subset gives

\[
S(\rho_D)
\le\frac Nn S(\rho_{\mathrm{diag}(S)})
\le\frac Nn
\left[S(\rho_{D_S})+S(\rho_{t_S})\right].
\tag{11}
\]

Here \(t_S=n^{-1/2}\sum_{i\in S}E_{ii}\) is the single trace direction of that subset. In the enlarged color space,

\[
t_S=\sqrt x\,t_{\mathrm{COM}}+\sqrt{1-x}\,h_S,
\qquad
\|h_S\|_{\mathrm{HS}}=1,\quad
\operatorname{Tr}h_S=0,
\qquad
\langle Q_{t_S}\rangle
=(1-x)\frac{\langle Q_N\rangle}{d}.
\tag{12}
\]

The auxiliary mode is a decoupled vacuum, so it contributes neither occupation nor cross expectations. Equation (8), or the same maximum-entropy argument for this one mode, gives \(S(\rho_{t_S})\le\Lambda\).

Combining (9) and (11) yields

\[
S_N
\le\gamma^{-1}S_A
+\frac Nn S(\rho_{t_S})
-\left(\gamma^{-1}-\frac Nn\right)S(\rho_{D_S})
\le\gamma^{-1}S_A+\Lambda\frac Nn.
\tag{13}
\]

The discarded coefficient and the Cartan entropy are both nonnegative. The auxiliary identity direction appears only in the proof of (11)–(13); no degree of freedom is added to the BFSS state or Hamiltonian in the conclusion.

Finally, (8) gives \(S_A\le\Lambda d_n\), while

\[
(\gamma^{-1}-\alpha^{-1})d_n
=\frac{(N-1)k}{n},
\qquad
\frac{(N-1)k+N}{n}
=1+\frac{Nk}{n}.
\tag{14}
\]

Equations (13)–(14) prove the second inequality in (3). If \(n\ge x_0N\), its remainder is at most \(\Lambda(1+k/x_0)\).

## Same parameter pressure

Apply to the corner state the unitary bosonic dilation whose output position is \(A_{\mathrm{out}}=x^{-1/2}A\), leaving the fermions unchanged. Denote the resulting density matrix by \(\widehat\rho_A\). This dilation commutes with \(SU(n)\), so it preserves the charge probabilities, carrier dimensions, and multiplicity entropies. Its expectation of the prescribed rank-\(n\) Hamiltonian satisfies the exact identity

\[
\alpha^{-1}
\operatorname{Tr}(\widehat\rho_AH_{n,m})
-\operatorname{Tr}(\rho_NH_{N,m})
=(1-x)\langle\mathcal D_{N,x}\rangle_{\rho_N}.
\tag{15}
\]

The Haar calculation in [Corner coupling flow](corner-coupling-flow.md) proves (15), including the quartic double-trace contribution and the Yukawa coefficient. In particular, after division by \(\alpha\), the dilated corner kinetic and mass expectations equal the original rank-\(N\) expectations, while the Yukawa expectation is \(\sqrt x\,\langle F_N\rangle\). The bound \(G\le r^4\) and the established Gibbs fourth radial moment ensure that all terms in (15) are finite.

Let \(\widehat\sigma_\lambda\) be the dilated multiplicity states. The exact carrier entropy formula is

\[
S_A
=\sum_\lambda p_\lambda
\left[S(\widehat\sigma_\lambda)-\log d_\lambda\right]
+\chi_A.
\tag{16}
\]

In particular \(0\le\chi_A\le2S_A<\infty\). The Gibbs variational principle within each multiplicity space gives

\[
\begin{aligned}
S_A-\chi_A
-\beta\operatorname{Tr}(\widehat\rho_AH_{n,m})
&=\sum_\lambda p_\lambda
\left[
S(\widehat\sigma_\lambda)
-\beta\operatorname{Tr}(\widehat\sigma_\lambda H_{n,m,\lambda})
-\log d_\lambda
\right]\\
&\le
\sum_\lambda p_\lambda
\log\frac{Z^{\mathrm{mult}}_{n,m,\lambda}(\beta)}{d_\lambda}.
\end{aligned}
\tag{17}
\]

Finite entropy and energy justify the countable charge decomposition by truncation. Explicitly, put \(L_\lambda=\log[Z^{\mathrm{mult}}_{n,m,\lambda}/d_\lambda]\) and \(E_\lambda=\operatorname{Tr}(\widehat\sigma_\lambda H_{n,m,\lambda})\). The sector variational inequality gives \(L_\lambda\ge-\beta E_\lambda-\log d_\lambda\), while the ambient heat trace gives \(L_\lambda\le\log Z^{\mathrm{ambient}}_{n,m}\). The common lower bound of the ambient Hamiltonian and finite dilated corner energy make \(E_\lambda\) absolutely integrable under \(p_\lambda\); the carrier entropy makes \(\log d_\lambda\) integrable. Both parts of \(L_\lambda\) are therefore integrable before summing (17).

Insert (3), (15), and (17) into the exact identity \( \log Z^s_{N,m}=S_N-\beta\operatorname{Tr}(\rho_NH_{N,m}) \). This proves (6). If \(a_\lambda=\log[Z^{\mathrm{mult}}_{n,m,\lambda}/(d_\lambda Z^s_{n,m})]\), its normalized form is

\[
\begin{aligned}
\frac{\log Z^s_{N,m}}{d}
\le{}&
\frac{\log Z^s_{n,m}}{d_n}
+\frac{\sum_\lambda p_\lambda a_\lambda+\chi_A}{d_n}\\
&+\frac{\beta(1-x)}{d}
\langle\mathcal D_{N,x}\rangle_{\rho_N}
+\frac{\Lambda}{d}\left(1+\frac{Nk}{n}\right).
\end{aligned}
\tag{18}
\]

The representation-dimension denominator is retained in \(a_\lambda\). Its appearance does not remove the separate \(\chi_A\) term produced by the entropy comparison. The prescribed pressure uses \(N^2\), whereas (18) uses \(d=N^2-1\) to display the exact color-dimension coefficients. The established fixed-mass pressure bounds imply that replacing \(\log Z^s_{N,m}/d\) by \(\log Z^s_{N,m}/N^2\) changes it by \(O_{m,I}(N^{-2})\), and similarly at rank \(n\); the trace and Hamiltonian normalization are unchanged.

The entropy remainder in (18) is uniform across all larger ranks: \(\Lambda(1+Nk/n)/(N^2-1)\le\Lambda/n\) for every \(N\ge n\ge2\), because \(n+Nk=N^2-n(N-1)\le N^2-1\). At fixed \((\beta,m)\), write \(\Pi_N=\log Z^s_{N,m}/(N^2-1)\) and define \(B_{N,n}=(\sum_\lambda p_\lambda a_\lambda+\chi_A)/d_n+\beta(1-n/N)\langle\mathcal D_{N,n/N}\rangle_{\rho_N}/d\) for \(N>n\), with \(B_{n,n}=0\). If \(b_n:=\sup_{N\ge n}(B_{N,n})_+\to0\), then (18) gives \(\sup_{N\ge n}\Pi_N\le\Pi_n+b_n+\Lambda/n\). Choosing \(n\) along a subsequence attaining the finite lower limit proves that the full pressure sequence converges. The same conclusion holds for the prescribed \(p_N=\log Z^s_{N,m}/N^2\), since the normalization error is uniformly \(O_{m,I}(n^{-2})\) for \(N\ge n\). This is a sufficient conditional criterion; the uniform bound \(b_n\to0\) has not been proved.

## Charge test

The charge entropy cannot simply be deleted from (16). This can be tested on a genuine finite-energy singlet, without changing the physical fermion content. Let \(c_a^\dagger\) be one of the eight complex adjoint fermion species, and let \([t^a,t^b]=if^{abc}t^c\). In that species take the invariant three-form

\[
|\Omega_N\rangle
=\sqrt{\frac{3}{Nd}}
\sum_{a<b<c}f^{abc}
c_a^\dagger c_b^\dagger c_c^\dagger|0\rangle.
\tag{19}
\]

Tensor it with an isotropic singlet bosonic Gaussian and the other seven fermion vacua. The resulting state is a pure full \(SU(N)\) singlet. Its density matrix is even, although its occupied fermion vector has odd parity. It lies in the Hamiltonian form domain: the bosonic wavefunction is Gaussian, the fermion space is finite, and all polynomial multiplication moments are finite.

The normalization in (19) follows from \(\sum_{a,b,c}(f^{abc})^2=2Nd\). The only nonzero color patterns under \(\mathfrak{su}(N)=A\oplus B\) are \(AAA\), \(ABB\), and \(BBB\), because \(A\) is a Lie subalgebra. Their probabilities are

\[
p_3=\frac{nd_n}{Nd},
\qquad
p_1=\frac{3kd_n}{Nd},
\qquad
p_0=1-p_3-p_1.
\tag{20}
\]

Indeed \(\sum_{a\in A,b,c\in B}(f^{abc})^2=2kd_n\). The \(ABB\) component pairs the corner adjoint carrier with a conjugate boundary carrier. Its corner multiplicity state is pure, since it has one corner fermion in a single species. The \(AAA\) and \(BBB\) components give respectively the internal invariant three-form and the corner vacuum; their boundary fermion numbers differ, so their cross term vanishes under partial trace. Thus the only corner charges are the trivial and adjoint representations, and the charged entropy is

\[
\mathcal S_{\mathrm{ch}}
:=
\sum_\lambda p_\lambda
\left[S(\sigma_\lambda)-\log d_\lambda\right]
=(1-p_1)\,
h\!\left(\frac{p_3}{1-p_1}\right)
-p_1\log d_n,
\quad
h(u)=-u\log u-(1-u)\log(1-u).
\tag{21}
\]

For \(N=4\) and \(n=3\),

\[
(p_0,p_1,p_3)=\left(\frac15,\frac25,\frac25\right),
\qquad
\mathcal S_{\mathrm{ch}}
=\frac15\log\frac{27}{256}<0,
\qquad
S_N=0.
\tag{22}
\]

All coordinate corners of this size are equivalent. Therefore replacing \(S_A\) by \(\mathcal S_{\mathrm{ch}}\) in a bare dimension-weighted Shearer inequality is false, even on an actual physical singlet. This is a finite-state test of that proposed replacement. It does not assert a violation in the interacting Gibbs state, establish an extensive charge defect, or rule out a state-dependent compensation.

## Scope

Equation (18) is a global comparison adapted to the color degrees of freedom. Its normalized entropy remainder is at most \(\Lambda/n\), uniformly over all \(N\ge n\). The inequality includes the actual quartic and Yukawa interactions and the carrier dimension required by the Gauss constraint.

The present proof does not show that the weighted charged excess, \(\chi_A\), or the positive part of the energy defect is \(o(N^2)\) for the actual Gibbs states. The separate nonlinear Gaussian singlet test in [Corner coupling flow](corner-coupling-flow.md) shows that the energy defect can already be extensive on physical states of energy \(O(N^2)\). Consequently its smallness cannot follow solely from gauge invariance and the existing energy and occupation bounds. A further Gibbs-specific estimate or a quantitative compensation between the entropy and energy defects is required for near-monotonic normalized singlet pressure. No planar limit, mass-removal limit, or low-temperature coefficient is proved here.
