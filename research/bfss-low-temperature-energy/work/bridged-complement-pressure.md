# Bridged complement pressure

The union of the current [adapted block normal tubes](block-normal-heat.md) misses an open gauge-invariant region carrying positive planar Dirichlet pressure after mass removal. This remains true outside every fixed normalized Hilbert–Schmidt ball. The proof inserts finitely many rank-one spectral bridges into the [macroscopic Gaussian block trial](multi-block-entropy.md). Their energy is subplanar, while the macroscopic fermion entropy is retained exactly.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), block heat theorem, and macroscopic trial source were read. The parent collaborator independently checked the bridge fermion covariance bound, individual-generator bosonic angular bound, arbitrary-precision quadratic and Wick formulas, and invariant cutoff mechanism before this proof was recorded. The complete theorem then passed the [independent review](bridged-complement-review.md), including its physical domain and ordered limits. This is a lower bound for the actual Dirichlet singlet heat trace. It does not identify the full pressure or show that the corresponding normalized Gibbs probability stays bounded away from zero.

## Open uncovered region

Write the eigenvalues of \(X_1\) in increasing order and define

\[
\mathcal U_N=
\left\{X:
\max_{1\le a<N}(\lambda_{a+1}(X_1)-\lambda_a(X_1))<1,
\quad \max_{2\le I\le9}\|X_I\|_{\rm op}<\frac18
\right\}.
\tag{1}
\]

For any fixed \(L_0\ge0\), put

\[
\mathcal U_{N,L_0}
=\mathcal U_N\cap
\left\{\sum_I\operatorname{Tr}X_I^2>NL_0^2\right\}.
\tag{2}
\]

These sets are open and gauge invariant. Every adapted tube in the current block heat theorem, at every allowed scale \(r\ge2\), is disjoint from \(\mathcal U_N\).

To prove this, suppose that \(X=B+Y\) has any orthogonal color decomposition into at least two blocks, with \(B\) block diagonal, \(Y\) cross block, and

\[
\sum_I(B_I^p\,\cdot-\,\cdot\,B_I^s)^2\ge r^2,
\qquad
\|Y_1\|_{\rm op}\le\frac r8.
\tag{3}
\]

Block pinching is operator-norm contractive, so \(\|B_I\|_{\rm op}<1/8\) for \(I>1\). On every rectangular cross space,

\[
\sum_{I>1}(B_I^p\,\cdot-\,\cdot\,B_I^s)^2\le\frac12.
\]

Consequently every eigenvalue of \(B_1^p\) is at distance at least

\[
g_r=\sqrt{r^2-\tfrac12}\ge\sqrt{\tfrac78}\,r
\tag{4}
\]

from every eigenvalue of \(B_1^s\). Since there are at least two blocks, the complete ordered spectrum of \(B_1\) has an adjacent pair with different block labels and gap at least \(g_r\). On the other hand, Weyl's eigenvalue inequality and (1), (3) bound every adjacent gap of \(B_1\) by

\[
1+2\|Y_1\|_{\rm op}
\le1+\frac r4
\le\frac{3r}{4}
<\sqrt{\frac78}\,r.
\tag{5}
\]

This is a contradiction. The argument permits arbitrary block subspaces and arbitrary internal amplitudes. It does not use normality, an initial spectral split, a selected matrix direction, or a predetermined scale. The original cone satisfies (3), as does any spatially rotated copy: an orthogonal rotation of nine matrices gives \(\|Y_1\|_{\rm op}\le3r/(64\sqrt2)<r/8\), while the intertwiner sum of squares is unchanged. Thus the exclusion covers the actual adapted domains and all their spatial rotations, rather than only a particular recursive algorithm.

## Pressure statement

Let \(H^D_{\mathcal U_{N,L_0},N,m}\) be the Dirichlet restriction of the original full singlet Hamiltonian, and write

\[
P^-_{\mathcal U,L_0}(\beta)
=\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log
\operatorname{Tr}_{\rm singlet}
e^{-\beta H^D_{\mathcal U_{N,L_0},N,m}}.
\]

Let \(s_F=\lim_{n\to\infty}n^{-2}\log M_n>0\) be the exact fermion-singlet entropy from the [reference entropy theorem](cutoff-rank-comparison.md#reference-entropy). There is an absolute finite integer \(K_0\ge2\), independent of \(L_0,m,\beta,N\), such that

\[
\boxed{
P^-_{\mathcal U,L_0}(\beta)
\ge\sup_{K\ge K_0}
\left\{\frac{s_F}{K}-\frac{27\beta}{4K^{4/3}}\right\},
\qquad \beta>0,\quad L_0\ge0.
}
\tag{6}
\]

The supremum is over fixed finite integers. In particular, with

\[
K_\beta=\max\left\{K_0,\left\lceil(9\beta/s_F)^3\right\rceil\right\},
\]

\[
\boxed{P^-_{\mathcal U,L_0}(\beta)\ge\frac{s_F}{4K_\beta}>0.}
\tag{7}
\]

The fixed lower restriction \(K\ge K_0\) is necessary for the small-amplitude cutoffs used here. Formula (6) does not assert the unrestricted macroscopic trial optimum when that restriction binds. One may replace \(s_F\) by any established positive lower bound for it.

## Bridged trial

Fix \(K\ge K_0\), an integer \(R\ge1\), and set \(a_0=1/64\). Place \(K\) macroscopic block centers at

\[
t_i=2Ri,\qquad 1\le i\le K.
\]

Insert a rank-one bridge block at every remaining point of the half-integer grid between the first and last centers. There are

\[
s=(4R-1)(K-1)
\tag{8}
\]

bridge colors. For all sufficiently large \(N\), assign balanced macroscopic ranks \(n_i\ge2\), with \(\sum_i n_i=N-s\) and \(n_i/N\to1/K\). Subtract the rank-weighted mean from all target centers to impose the global trace constraint. This common translation changes no gap.

Use the exact ordered spectral-block singlet isometry from [the macroscopic trial](multi-block-entropy.md#block-coordinate), now including the rank-one blocks. Its partial Vandermonde is harmonic for the complete flat block-diagonal Laplacian, including all orthonormal relative-center coordinates. Hence the longitudinal kinetic and gauge-orbit forms are exactly those of that source; no normal-tube approximation is used.

In each macroscopic block use the nine-matrix Gaussian with precision \(N\omega_{i,N}\), where

\[
\omega_{i,N}=2(n_i/N)^{1/3},
\]

and retain its entire fermion-singlet space. Cut off its distinguished matrix smoothly and invariantly at \(\|A_{i,1}\|_{\rm op}<a_0\). Choose a real, symmetric, normalized center packet supported in a ball of radius \(a_0\) in orthonormal relative-center coordinates. Every physical center displacement then has absolute value below \(a_0\), including for bridge ranks one. The packet's kinetic energy is \(O_{K,R}(N^{-1})\).

All transverse relative-center coordinates have frequency one. The cross precision between two macroscopic blocks is

\[
\alpha_{ij}=2R|i-j|.
\]

Every cross coordinate involving at least one bridge instead has a common precision \(\theta\), chosen as a sufficiently large absolute constant below. These precisions are independent of the longitudinal variables. There is no internal traceless matrix in a rank-one bridge block.

Use the same fixed longitudinal cross-fermion sea as the source: choose a spin complex structure commuting with \(\Gamma^1\); four complex species fill one root orientation and four fill its reverse. Each pair sea has trivial residual-block character. All cross gaps remain positive, so this sea is independent of the longitudinal eigenvalues. The relative-center fermion vacuum is fixed. The exact isometry therefore preserves an orthogonal trial label space of dimension

\[
\mathscr M_N=\prod_{i=1}^K M_{n_i},
\qquad
\lim_{N\to\infty}\frac{\log\mathscr M_N}{N^2}=\frac{s_F}{K}.
\tag{9}
\]

Every estimate below is uniform on this complete label space, including superpositions of its internal fermion vectors.

Different consecutive spectral clusters are separated by at least \(1/2-3a_0>3/8\). Every adjacent eigenvalue gap of \(X_1\) is at most \(1/2+3a_0<1\): within a macroscopic block its spectral diameter is at most \(2a_0\), and the bridges fill each otherwise large gap. Thus the first condition of (1) holds with a fixed strict margin on the full longitudinal support.

## Invariant transverse cutoff

The integer \(K_0\) may be chosen so large that each internal block Gaussian has operator norm smaller than a fixed fraction of \(1/8\), with discarded probability \(O(e^{-cN})\), for every fixed \(K\ge K_0\). Indeed its operator-norm scale is \((n_i/N)^{1/3}\to K^{-1/3}\). A fixed sphere net and the scalar Gaussian variance \((2N\omega_{i,N})^{-1}\) prove the exponential tail directly. Increasing \(K_0\) also validates the longitudinal cutoff at \(a_0\), with energy error \(o(N^2)\).

For fixed \(K\), choose \(R\) large enough that the macroscopic cross matrices have sufficiently small operator norm, with the same exponential tail. Their block-rectangular precisions are at least \(2R\), and a finite union of rectangular sphere nets suffices.

The entire core-to-bridge sector is one \((N-s)\)-by-\(s\) complex Gaussian matrix of common precision \(\theta\). Its entries have variance \((2N\theta)^{-1}\). A bilinear net has logarithmic cardinality \(O(N+s)\); for each fixed \(s\), it proves an operator-norm bound \(O(\theta^{-1/2})\) with probability \(1-O(e^{-cN})\). Therefore one sufficiently large absolute \(\theta\) works for every fixed bridge number. The bridge-to-bridge matrix and its diagonal center fluctuations tend to zero in operator norm, again with exponentially small fixed-threshold tails. No Frobenius estimate growing with \(s\) is needed.

It follows that, after the fixed choices of \(K,R,\theta\), each complete transverse matrix satisfies

\[
\mathbb P\left(\|X_I\|_{\rm op}>\frac1{16}\right)
\le C e^{-cN},\qquad 2\le I\le9.
\tag{10}
\]

Multiply the common boson factor by a real smooth cutoff

\[
\chi(X_2,\ldots,X_9)=\prod_{I=2}^9 f(X_I),
\]

where \(f\) is conjugation invariant, even, equals one on the operator-norm ball of radius \(1/16\), and has support strictly inside the ball of radius \(1/8\). Such cutoffs follow by invariant smoothing of a Lipschitz norm cutoff, with a fixed Hilbert–Schmidt gradient bound. Normalize this common boson factor once. Equation (10), Gaussian moment bounds, and Cauchy–Schwarz show that normalization, polynomial potential expectations, and flat kinetic expectations change by \(o(N^2)\), uniformly on the fermion label space.

Crucially, every transverse bosonic gauge generator annihilates \(\chi\):

\[
Q_B(t)\chi=0.
\tag{11}
\]

Thus this cutoff introduces no angular derivative. The boson factor remains real, so every bosonic angular charge has zero mean and its interference with the independent fermion factor still vanishes. Evenness in each transverse matrix also preserves the vanishing of its Yukawa compression. The trial support now lies strictly inside \(\mathcal U_N\).

## Bridge angular estimate

The exact longitudinal orbit form has weight \((2N\delta_{ab}^2)^{-1}\) on each normalized real off-diagonal color generator. Separate generators joining two macroscopic blocks from those touching a bridge.

For macroscopic generators the spectral gap is at least \(R\), for large enough \(R\). Use the full-space Gaussian and fermion Casimir estimates from the source. Since \(\theta\) is fixed, the largest transverse frequency is \(O_K(R)\), while the smallest has a fixed positive lower bound depending on \(K\). Consequently the total macroscopic angular energy obeys

\[
\limsup_N\frac{T_{\rm macro}}{N^2}
\le\frac{C_K}{R}+\frac{36}{R^2}.
\tag{12}
\]

For a single normalized generator \(t\), the source's Gaussian differentiation formula gives, after summing the eight transverse matrices,

\[
\|Q_B(t)b\|^2\le2\kappa N,
\tag{13}
\]

where \(\kappa\) is the fixed frequency condition number. Equation (11) preserves this bound up to normalization after cutoff.

For a generator joining the core of rank \(n=N-s\) to the bridge sector of rank \(s\), use the symmetric color splitting \(\mathfrak h\oplus\mathfrak m\) with \(\mathfrak h=\mathfrak{s}(\mathfrak u(n)\oplus\mathfrak u(s))\). The gauge generator has the form

\[
Q_F(t)=i\sum_{\alpha,h,m}f^{thm}\psi_\alpha^h\psi_\alpha^m.
\tag{14}
\]

The \(\mathfrak m\) fermions are a fixed Slater factor; its occupations may depend on the macroscopic block and the bridge position. The remaining state is arbitrary. The Majorana covariance \(C\) of the fixed \(\mathfrak m\) factor satisfies \(0\le C\le1\). Writing \(B_{\alpha m}=\sum_h f^{thm}\psi_\alpha^h\), partial contraction bounds the compressed square by \(\sum_{\alpha,m}B_{\alpha m}^2\). The CAR and \(\sum_{h,m}(f^{thm})^2=N\) give \(8N\); the convenient weaker uniform bound is

\[
\langle Q_F(t)^2\rangle\le16N.
\tag{15}
\]

For a generator joining two bridge colors, every fermion mode on which it acts is in a fixed Slater state. Its mean is zero: the occupation is diagonal in the root and Cartan basis, whereas an off-diagonal color generator has zero diagonal there. The quasifree variance is at most the one-particle squared Hilbert–Schmidt norm, \(8\operatorname{Tr}(\operatorname{ad}_t^2)=16N\). Thus (15) holds for these generators as well.

There are at most \(2sN\) real generators touching a bridge, all with gap at least \(3/8\). Equations (13)–(15) and vanishing boson–fermion interference give

\[
T_{\rm bridge}\le C s(\kappa+1)N=o(N^2)
\tag{16}
\]

at the fixed auxiliary parameters. A global Casimir estimate with the smallest bridge gap would lose this conclusion; the individual-generator estimate is the required refinement.

## Remaining energy

The internal Gaussian energy and entropy are unchanged at planar order. The macroscopic internal contribution is

\[
\lim_{N\to\infty}\frac{E_{\rm int}}{N^2}
=\frac{27}{4K^{4/3}}+\frac98m^2K^{-2/3}.
\tag{17}
\]

For completeness, the exact quadratic formula does not require oscillator precision to equal the center separation. Let \(d_{ij}>0\) be the target center difference and \(\alpha_{ij}>0\) the chosen cross precision. Before the harmless transverse cutoff, its remainder is

\[
\begin{aligned}
E_{ij,2}={}&4n_in_j\left(\alpha_{ij}+\frac{d_{ij}^2}{\alpha_{ij}}-2d_{ij}\right)\\
&+\frac4{\alpha_{ij}}\left[
n_in_j\mathbb E(\eta_j-\eta_i)^2
+n_j\mathbb E\operatorname{Tr}A_{i,1}^2
+n_i\mathbb E\operatorname{Tr}A_{j,1}^2
+n_in_jm^2\right].
\end{aligned}
\tag{18}
\]

This combines the complete cross kinetic, longitudinal quartic, longitudinal fermion sea, and transverse scalar mass. Center packets are symmetric, and internal traces vanish. For macroscopic pairs \(\alpha_{ij}=d_{ij}\), this is exactly the source's remainder, of planar order \(O_K(R^{-1})\). For every bridge pair, \(n_in_j=O(N)\), all auxiliary coefficients are fixed, and \(\mathbb E\operatorname{Tr}A_{i,1}^2=O(N)\) only for a macroscopic block. Thus the sum of all bridge quadratic remainders is \(O_{K,R,\theta,m}(N)\).

Before the transverse cutoff, the source's Wick contraction also holds for arbitrary positive pair precisions. With \(d_i=n_i^2-1\), and with terms involving \(d_i/\omega_i\) interpreted as zero for a rank-one block, the transverse quartic excess is

\[
\begin{aligned}
\Delta E_\perp={}&\frac{14}{N}\sum_{i<j}
\frac{n_jd_i/\omega_i+n_id_j/\omega_j+n_i+n_j}{\alpha_{ij}}\\
&+\frac7N\sum_i n_i
\left(\sum_{j\ne i}\frac{n_j}{\alpha_{ij}}\right)^2.
\end{aligned}
\tag{19}
\]

For a macroscopic row, the bridge addition to the inner sum is \(s/\theta=O(1)\), whereas its original row sum is \(O(N)\). Its change in (19) is therefore \(O(N)\). A bridge row has rank one and inner sum \(O(N)\), so also contributes \(O(N)\). The mixed sum has the same bound for every bridge pair. There are only finitely many bridge rows and pairs. Hence all bridge quartic corrections are \(O_{K,R,\theta}(N)\). The original macroscopic contribution remains \(O_K(R^{-1}+R^{-2})N^2\). The established \(o(N^2)\) transverse-cutoff error is then added; no exact Wick identity is asserted for the cut-off Gaussian.

Transverse Yukawa compression vanishes by parity. The internal longitudinal Yukawa compression vanishes by the even internal cutoff. The longitudinal cross sea is already included in (18). Transverse relative-center energies are \(O(K+s)\), and longitudinal center kinetic energy is \(O(N^{-1})\). Bridge center masses are \(O_{K,R}(m^2N)\). The macroscopic center mass is bounded by a finite \(C_{K,R}m^2N^2\). These statements account for every term of the original Hamiltonian, with no additive energy subtraction.

Combining (12), (16)–(19), and the exponentially small cutoff errors gives a uniform form bound on the entire trial label space:

\[
\limsup_{N\to\infty}\frac1{N^2}
\|H_{N,m}^{\rm compression}\|
\le\frac{27}{4K^{4/3}}
+\frac{C_K}{R}+\frac{C_K}{R^2}
+C_{K,R}m^2.
\tag{20}
\]

Here \(\theta\) is the fixed absolute choice. Constants multiplying subplanar bridge terms may depend on \(s,R,\theta\); those parameters are fixed before taking rank to infinity.

## Exterior support and limit order

The weighted variance of the target macroscopic centers tends to

\[
\lim_{N\to\infty}\frac1N\sum_{\rm all\ blocks}n_i(t_i-\overline t_N)^2
=\frac{R^2(K^2-1)}3.
\tag{21}
\]

The bridge fraction vanishes. The center packet has bounded norm in the unnormalized Hilbert–Schmidt metric, so it changes the normalized center radius by \(O(N^{-1/2})\). Internal traceless and cross directions add nonnegative squared norm. Choosing \(R\) sufficiently large makes the entire trial support lie in \(\sum_I\operatorname{Tr}X_I^2>NL_0^2\), with a strict margin for all sufficiently large \(N\).

Fix \(K\ge K_0\), \(L_0\), and \(\varepsilon>0\). First choose the fixed \(R\) large enough for (21), the transverse tail estimate, and the two interface terms in (20) to be below \(\varepsilon/2\). This fixes the finite bridge count (8). Then choose \(m_0>0\) so that the mass term is below \(\varepsilon/2\) for \(0<m<m_0\). Every auxiliary parameter remains fixed in the subsequent rank limit.

The exact spectral-block isometry gives a trial subspace in the Dirichlet form domain of \(\mathcal U_{N,L_0}\). Its support has a strict margin from every boundary in (1)–(2); smooth invariant approximation places it in the prescribed form closure. Its dimension is (9), and (20) bounds every Rayleigh quotient. Min–max, followed by retaining these eigenvalues in the ordinary positive heat trace, yields

\[
\liminf_{N\to\infty}\frac{\log Z^D_{\mathcal U_{N,L_0},N,m}(\beta)}{N^2}
\ge\frac{s_F}{K}
-\beta\left(\frac{27}{4K^{4/3}}+\varepsilon\right),
\qquad 0<m<m_0.
\]

Taking \(m\downarrow0\), then \(\varepsilon\downarrow0\), proves (6). Choosing \(K_\beta\) gives (7). There is no interchange of the prescribed rank and mass limits.

## Heat interpretation

The result rules out assigning the entire uncovered exterior of the present tube family a zero-pressure remainder bound. It is stronger than a pointwise low-potential example: the complement contains an explicit exponentially large physical singlet trial space with the stated energy bound. The small-mass threshold depends on the fixed construction parameters, including \(L_0\); no lower bound uniform in arbitrarily large \(L_0\) at fixed positive mass is claimed.

It does not show equality with the full pressure. At finite rank, zero-extending Dirichlet eigenvectors and applying scalar spectral Jensen gives

\[
\operatorname{Tr}_{\rm singlet}
\left(1_{\mathcal U_{N,L_0}}e^{-\beta H_{N,m}}\right)
\ge Z^D_{\mathcal U_{N,L_0},N,m}(\beta).
\tag{22}
\]

Dividing by the full partition function gives a Gibbs-probability lower bound, but no rank-uniform positive probability is asserted. A successful global upper-trace argument must handle this dense spectral bridge regime, lower its separation requirement, or supply another comparison. The prescribed full thermal limits and the \(14/5\) law remain unresolved.
