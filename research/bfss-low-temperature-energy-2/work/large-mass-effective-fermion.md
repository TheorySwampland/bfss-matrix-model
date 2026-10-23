# Large-mass effective fermion energy

At every fixed rank and fixed positive inverse temperature, the first two interaction terms in the actual ordinary singlet trace are explicit:

\[
\log Z_{N,m}(\beta)
=-\frac92\beta m(N^2-1)+\log M_N
+\frac{51}{5}\frac{\beta(N^2-1)}{m^2}
+\frac{\beta^2}{2m^4}\operatorname{Var}_s(A_N)
+O_{N,\beta}(m^{-5}).
\tag{1}
\]

Here \(M_N\) is the full fermion-singlet multiplicity and \(A_N\) is the effective operator defined below. The remainder is not asserted to be uniform in rank, so (1) does not establish the prescribed planar limit. The finite-dimensional effective operator has spectral diameter at least \(16(N^2-1)\) on the fermion singlets. Its variance in the actual normalized singlet trace has order \(\Theta(N^2)\), by the [explicit lower bound](fermion-casimir-character.md#actual-variance-lower-bound) and the subsequent [global antipodal upper bound](fermion-global-antipodal-bound.md).

The [entry](../ENTRY.md) was read in full. The Hamiltonian and normalization are those of the [problem](../input/21-bfss-low-temperature-energy.md). The exact zero-excitation susceptibility used below was already proved in the old [mixed Yukawa calculation](../../bfss-low-temperature-energy/work/mixed-yukawa-gain.md#exact-susceptibility); the new result here is its entry into the actual thermal asymptotic by a fixed-rank spectral argument. This derivation has not undergone independent review.

## Effective operator

Write \(d=N^2-1\), \(F(Y)=\sum_A y_A B_A\), and let

\[
K_\varepsilon=H^{\mathrm{osc}}+\varepsilon F+\varepsilon^2V,
\qquad
H^{\mathrm{osc}}=T+\frac N2|Y|^2,
\qquad
\varepsilon=m^{-3/2}.
\tag{2}
\]

The unitary coordinate dilation gives \(H_{N,m}\simeq mK_\varepsilon\). Its physical oscillator ground eigenspace is

\[
P\mathcal H=|0\rangle\otimes\mathcal F_s,
\qquad
\operatorname{rank}P=M_N,
\qquad
e_0=\frac92d.
\tag{3}
\]

The rest of the physical oscillator spectrum lies at least one unit above \(e_0\). Define the reduced resolvent

\[
R=(1-P)(H^{\mathrm{osc}}-e_0)^{-1}(1-P).
\tag{4}
\]

Bosonic parity gives \(PFP=0\). The exact Gaussian quartic expectation is \(PVP=9dP\), and \(F\) takes the oscillator vacuum into the one-boson sector. In particular, \(RF P=FP\). Thus the usual second-order effective matrix here has the explicit form

\[
\boxed{\quad
A_N=P(V-FRF)P
\simeq9d\,1_{\mathcal F_s}
-\frac1{2N}\left.\sum_A B_A^2\right|_{\mathcal F_s}.
\quad}
\tag{5}
\]

The sum of squares is gauge invariant, so its restriction in (5) is well-defined. The intermediate state \(FP\mathcal H\) remains a physical singlet: a charged fermion component is paired with the created adjoint boson. Projecting that intermediate fermion alone onto \(\mathcal F_s\) would incorrectly remove the second term in (5).

Let \(\langle\cdot\rangle_s=M_N^{-1}\operatorname{Tr}_{\mathcal F_s}(\cdot)\). The old exact susceptibility gives

\[
\left\langle\sum_A B_A^2\right\rangle_s
=\frac{192}{5}Nd,
\qquad
\boxed{\quad\langle A_N\rangle_s=-\frac{51}{5}d.\quad}
\tag{6}
\]

## Spectral justification

This argument uses finite-order polynomial Gaussian quasimodes, so it does not require analyticity of the quartic oscillator family at \(\varepsilon=0\).

Let \(u\in P\mathcal H\) be a normalized eigenvector of \(A_N\), with eigenvalue \(a\). Put

\[
\begin{aligned}
u_1&=-RFu,\\
u_2&=-R(Fu_1+Vu),\\
u_3&=-R(Fu_2+Vu_1-au_1),\\
u_\varepsilon&=u+\varepsilon u_1+\varepsilon^2u_2+\varepsilon^3u_3.
\end{aligned}
\tag{7}
\]

Every vector in (7) is a finite sum of oscillator eigenvectors tensored with fermion vectors. All powers of the polynomial interaction act on them in \(L^2\). The first and third corrections are odd under bosonic parity; the zeroth and second are even. In particular, \(Fu_2+Vu_1-au_1\) is odd and has zero projection onto \(P\), so the definition of \(u_3\) cancels the entire order-three source. The residual is

\[
\begin{aligned}
(K_\varepsilon-e_0-\varepsilon^2a)u_\varepsilon
={}&\varepsilon^4(Fu_3+Vu_2-au_2)\\
&+\varepsilon^5(Vu_3-au_3).
\end{aligned}
\tag{8}
\]

Because \(P\) has finite rank at fixed \(N\), the remainder is \(O_N(\varepsilon^4)\) in operator norm for this whole quasimode space, and its Gram matrix is \(1+O_N(\varepsilon^2)\).

There are exactly \(M_N\) eigenvalues in the corresponding low cluster for small enough \(|\varepsilon|\). To see the exclusion of additional eigenvalues, use \(V\ge0\), the linear growth of \(F\), and, for every fixed \(0<\delta<1\),

\[
K_\varepsilon\succeq(1-\delta)H^{\mathrm{osc}}
-C_{N,\delta}\varepsilon^2.
\tag{9}
\]

On the trial space \(P\mathcal H\), the quadratic form is \(e_0+9d\varepsilon^2\). For the next eigenvalue, choose \(\delta\) small enough that \(\delta(e_0+1)<1/4\), and then choose \(|\varepsilon|\) so that the constant term in (9) is below \(1/4\). Min–max then separates the first \(M_N\) eigenvalues from the rest by a fixed positive gap. Taking \(\delta\downarrow0\) together with \(\varepsilon\), when needed, also shows that the bottom cluster converges to \(e_0\). The quasimode residual and its almost orthonormality now identify that entire cluster, with multiplicity, as

\[
\lambda_j(K_\varepsilon)
=e_0+\varepsilon^2a_j+O_N(\varepsilon^4),
\qquad 1\le j\le M_N,
\tag{10}
\]

where \(a_j\) are the eigenvalues of \(A_N\).

The same lower bound controls the heat-trace tail. Denote the ordered physical oscillator eigenvalues by \(E_j^0\). By choosing \(\delta\) still smaller if necessary, (9) gives, for every \(j>M_N\),

\[
\lambda_j(K_\varepsilon)
\ge e_0+\frac12(E_j^0-e_0).
\tag{11}
\]

Since the free singlet oscillator generating function \(\mathcal D_N(q)\) is analytic at \(q=0\), with \(\mathcal D_N(0)=M_N\),

\[
e^{\tau e_0}\sum_{j>M_N}e^{-\tau\lambda_j(K_\varepsilon)}
\le\mathcal D_N(e^{-\tau/2})-M_N
=O_N(e^{-\tau/2})
\quad(\tau\to\infty).
\tag{12}
\]

The corresponding energy-weighted tail has the same exponential decay up to a polynomial factor. These are fixed-rank estimates; their constants and the allowed range of \(\varepsilon\) may depend on \(N\).

## Thermal coefficient

Set \(\tau=\beta m\) in (10)–(12). The physical low eigenvalues are

\[
E_j(H_{N,m})
=me_0+\frac{a_j}{m^2}+O_N(m^{-5}).
\tag{13}
\]

Therefore

\[
e^{\beta me_0}Z_{N,m}(\beta)
=M_N-\frac\beta{m^2}\operatorname{Tr}_{\mathcal F_s}A_N
+\frac{\beta^2}{2m^4}\operatorname{Tr}_{\mathcal F_s}(A_N^2)
+O_{N,\beta}(m^{-5}),
\tag{14}
\]

which proves (1). Applying the same spectral expansion to the energy trace, rather than differentiating an unspecified remainder, gives the corresponding actual canonical energy:

\[
\boxed{\quad
E_{N,m}(\beta^{-1})
=\frac d{N^2}
\left(\frac92m-\frac{51}{5m^2}\right)
-\frac{\beta}{N^2m^4}\operatorname{Var}_s(A_N)
+O_{N,\beta}(m^{-5}).
\quad}
\tag{15}
\]

The first algebraic interaction correction is independent of temperature at fixed rank. The next displayed term comes from the Gibbs weights of the different \(a_j\) and has a strictly negative energy coefficient. The [actual variance bound](fermion-casimir-character.md#actual-variance-lower-bound) proves that its magnitude after normalization by \(N^2\) is bounded away from zero as rank grows. This statement concerns the coefficient; the expansion remainder is still rank dependent.

## Nontrivial splitting

The effective matrix in (5) is not a scalar. Choose the gauge-invariant fermion Fock vacuum determined by the real spinor complex structure \(J=\Gamma^1\Gamma^2\). The old [pure Gaussian calculation](../../bfss-low-temperature-energy/work/gibbs-trial.md#correlated-fermion-gaussian) gives

\[
\left\langle0_J,\sum_A B_A^2\,0_J\right\rangle
=16Nd.
\tag{16}
\]

Consequently

\[
\langle0_J,A_N0_J\rangle=d,
\tag{17}
\]

whereas its normalized trace is \(-51d/5\). This proves nontrivial spectral splitting for every \(N\ge2\). Equation (17) is an expectation, not a claim that \(|0_J\rangle\) is an eigenvector of \(A_N\).

There is also a singlet Fock vacuum with a lower expectation. The real matrix \(J_3=\Gamma^1\Gamma^2\Gamma^3\) is skew and orthogonal, with \(J_3^2=-1\). It commutes with the first three gamma matrices and anticommutes with the other six. The same Gaussian identity gives

\[
\langle0_{J_3},\sum_A B_A^2\,0_{J_3}\rangle=48Nd,
\qquad
\langle0_{J_3},A_N0_{J_3}\rangle=-15d.
\tag{17a}
\]

The Rayleigh principle applied to (17) and (17a) therefore proves the rank-uniform spectral separation

\[
\boxed{\quad
\lambda_{\max}(A_N)-\lambda_{\min}(A_N)
\ge16d.
\quad}
\tag{17b}
\]

The full family of such Gaussian witnesses has a simple formula. Decompose an arbitrary real orthogonal complex structure into its Clifford two-form and three-form parts, \(J=J_{(2)}+J_{(3)}\). They span the mutually orthogonal \(36\)- and \(84\)-dimensional subspaces of real skew \(16\times16\) matrices, and

\[
\sum_I\Gamma^I J\Gamma^I=5J_{(2)}-3J_{(3)},
\qquad \|J\|_{\mathrm{HS}}^2=16.
\tag{17c}
\]

Expanding the commutator squares in the old Gaussian formula gives

\[
\begin{aligned}
\langle0_J,\sum_A B_A^2\,0_J\rangle
&=\frac{Nd}{8}\sum_I\|[\Gamma^I,J]\|_{\mathrm{HS}}^2\\
&=48Nd-2Nd\|J_{(2)}\|_{\mathrm{HS}}^2,\\
\frac1d\langle0_J,A_N0_J\rangle
&=\|J_{(2)}\|_{\mathrm{HS}}^2-15\in[-15,1].
\end{aligned}
\tag{17d}
\]

The endpoints are attained by \(J_3\) and \(\Gamma^1\Gamma^2\), respectively. This interval describes the Gaussian-vacuum expectations; it is not asserted to contain the whole spectrum of \(A_N/d\).

At rank two there is a stronger old result: the [exact effective-character calculation](../../bfss-low-temperature-energy/work/twisted-character-positivity.md#exact-effective-character-test) gives \(\sum B_A^2=720-6\mathbf J^2-8\mathbf K^2\), where \(\mathbf J^2\) and \(\mathbf K^2\) are the standard color \(SO(3)\) and spatial \(\operatorname{Spin}(9)\) Casimirs. Hence on the rank-two fermion singlets, \(A_2=-153+2\mathbf K^2\). Its complete finite spectrum is recorded there. A corresponding reduction to a spatial Casimir alone is not established here at general rank.

The finite-rank entropy makes this splitting visible without requiring the next effective Hamiltonian coefficient. Let \(S_{N,m}(\beta)\) be the ordinary Gibbs entropy. Equations (12)–(13) and the expansion of the entropy of a finite Gibbs distribution imply

\[
S_{N,m}(\beta)
=\log M_N
-\frac{\beta^2}{2m^4}\operatorname{Var}_s(A_N)
+O_{N,\beta}(m^{-5}),
\qquad
\operatorname{Var}_s(A_N)>0.
\tag{18}
\]

Here the variance is the ordinary normalized matrix trace of \((A_N-\langle A_N\rangle_s)^2\). The correction in (18) follows from the order \(m^{-2}\) relative eigenvalue splittings alone; the common oscillator energy cancels from the entropy.

## Flavor complement

There is an exact collective identity for the complete traceless symmetric flavor space, but it does not make the nine-vector contribution scalar. For a real symmetric \(16\times16\) matrix \(S\), define

\[
K(S)^a=\frac i2 f^{abc}S_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c,
\qquad Q_{\mathrm F}^a=K(1)^a.
\tag{19}
\]

For a unit vector \(v\in\mathbb R^{16}\), \(K(vv^{\mathsf T})\) is the gauge charge of the single normalized real flavor \(\psi_v=\sum_\alpha v_\alpha\psi_\alpha\). Its squared Casimir is exactly \(Nd/4\), as an operator. Averaging that identity over the unit sphere uses

\[
\mathbb E_v[v_\alpha v_\beta v_\gamma v_\delta]
=\frac{
\delta_{\alpha\beta}\delta_{\gamma\delta}
+\delta_{\alpha\gamma}\delta_{\beta\delta}
+\delta_{\alpha\delta}\delta_{\beta\gamma}}
{16\cdot18}.
\tag{20}
\]

Writing \(K_{\alpha\beta}=K_{\beta\alpha}\) for the coefficient tensor in (19), this gives \(Q_{\mathrm F}^2+2\sum_{a,\alpha,\beta}(K_{\alpha\beta}^a)^2=72Nd\). Subtracting the scalar flavor direction yields, for every orthonormal basis of real symmetric traceless matrices,

\[
\sum_{S\in\mathrm{Sym}_0(16)}\sum_aK(S)^a{}^2
=36Nd\,1-\frac9{16}Q_{\mathrm F}^2.
\tag{21}
\]

Here orthonormality means \(\operatorname{tr}(ST)=\delta_{ST}\). Such a basis is supplied by the nine \(\Gamma^I/4\) and the \(126\) matrices \(\Gamma^{IJKL}/4\), \(I<J<K<L\), with \(\Gamma^{IJKL}=\Gamma^I\Gamma^J\Gamma^K\Gamma^L\). These products are real symmetric, traceless and mutually orthogonal. Defining \(B_{IJKL,a}=K(\Gamma^{IJKL})^a\), (21) becomes the operator identity

\[
\boxed{\quad
\sum_{I,a}B_{Ia}^2
+\sum_{I<J<K<L,a}B_{IJKL,a}^2
=576Nd\,1-9Q_{\mathrm F}^2.
\quad}
\tag{22}
\]

On fermion singlets the combined vector and four-form sum is scalar. The vector contribution retained by the BFSS interaction is only one part of that sum, and (16)–(17) explicitly rule out replacing that part by its flavor average. Equation (22) identifies a complementary positive channel; it does not provide a bound on its connected fluctuations.

## Remaining issue

The order-\(m^{-2}\) coefficient in (1) has an immediate planar limit after dividing by \(N^2\), but the expansion itself has only been proved at fixed rank. The subsequent [flavor variance reduction](fermion-effective-variance.md) and [character formula](fermion-casimir-character.md) identify the actual order-\(m^{-4}\) coefficient, compute it exactly at ranks two through five, and prove a positive extensive lower bound. The [global antipodal bound](fermion-global-antipodal-bound.md) supplies the matching \(O(N^2)\) upper bound and normalized-trace \(L^2\) concentration with squared error \(O(N^{-2})\). This concentration does not control fixed-source exponential tails. The normalized full-sequence variance limit and higher connected cumulant bounds remain open. Thus neither (1) nor (15) permits exchanging \(m\to\infty\) and \(N\to\infty\), and neither establishes the required fixed-positive-mass planar energy limit. The generalized free-state Casimir identity and its rank-uniform small-occupation bound are recorded separately in [free fermion Casimir](free-fermion-casimir.md).
