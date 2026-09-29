# Multi-block entropy

This note replaces the single active block and smooth spectator of [dilute-block.md](dilute-block.md) by finitely many entropy-bearing Gaussian blocks. The exact spectral-block singlet embedding preserves the product of their fermion-singlet spaces. Every interface energy can be made negligible after taking rank first and then removing the scalar regulator. Equal block fractions give an explicit low-energy counting lower bound of order \(u^{3/4}\), and a pressure lower bound of order \(\beta^{-3}\). These are lower bounds, not equations of state or existence results for thermal limits.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [Gibbs trial](gibbs-trial.md), [dilute construction](dilute-block.md), and [count audit](dilute-count-review.md) fix the setting. The complete construction and its stated consequences passed the [independent audit](dilute-block-review.md). The flag-bundle geometry is also recorded in [dilute-geometry-review.md](dilute-geometry-review.md), and the general cross-quartic contraction was separately derived by an independent algebra agent.

The accompanying [finite-block check](check-block-entropy.py) contracts actual normalized Hermitian matrix commutators for block ranks \((2,2,2)\) and \((1,2,3)\), including the relative-center covariance and cross-interface triangle terms. It also checks the integer rounding used in (33)–(34). Run it from the repository root with `uv run research/bfss-low-temperature-energy/work/check-block-entropy.py`; these finite checks supplement the analytic proof.

## Statement

Write

\[
\begin{aligned}
s_-(u)&=\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,N^2u]}(H_{N,m}),\\
P_-(\beta)&=\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}}.
\end{aligned}
\tag{1}
\]

Fix a finite integer \(K\ge1\) and numbers \(f_i>0\), \(\sum_{i=1}^Kf_i=1\). The construction proves

\[
\boxed{\quad
s_-(u)\ge\frac74\sum_i f_i^2
\quad\hbox{whenever}\quad
u>\frac{27}{4}\sum_i f_i^{7/3}.
\quad}
\tag{2}
\]

It also proves

\[
\boxed{\quad
P_-(\beta)\ge
\sup_{K,\,f_i>0,\,\sum_i f_i=1}
\left[\frac74\sum_i f_i^2-
\frac{27\beta}{4}\sum_i f_i^{7/3}\right].
\quad}
\tag{3}
\]

The supremum is over finite partitions only. Auxiliary cutoff and separation scales may depend on the fixed partition, \(u\), or \(\beta\), but never on the rank in the inner limit. Frequencies and weighted centers below use the actual rank fractions, which converge to the prescribed partition.

## Block coordinate

For \(K\ge2\), choose integers \(n_i\ge2\) summing to \(N\), with \(f_{i,N}=n_i/N\to f_i\). Set

\[
d_i=n_i^2-1,\qquad
\omega_{i,N}=2f_{i,N}^{1/3},\qquad
c_{i,N}=2\left(i-\sum_j f_{j,N}j\right).
\tag{4}
\]

Thus \(\sum_i n_ic_{i,N}=0\), \(|c_{i,N}|\le2(K-1)\), and \(c_{j,N}-c_{i,N}=2(j-i)\). Distinguish \(X_1\) and use the ordered spectral-block region

\[
D=\operatorname{diag}\bigl(A_{i,1}+s_i1_{n_i}\bigr)_{i=1}^K,
\qquad s_i=Rc_{i,N}+\eta_i,
\qquad \operatorname{Tr}A_{i,1}=0,
\qquad\sum_i n_i\eta_i=0.
\tag{5}
\]

The block-traceless matrix variables and the \(K-1\) center variables together carry the flat Hilbert–Schmidt metric. In particular, the center metric in physical shifts is \(\sum_i n_i(d\eta_i)^2\). We always use orthonormal center coordinates for gradients and Lebesgue measure; the metric factor cannot be omitted in the Jacobian cancellation.

Let \(a_{i,\alpha}\) be the eigenvalues of \(A_{i,1}\). Define

\[
\delta_{i\alpha,j\gamma}=s_j-s_i+a_{j,\gamma}-a_{i,\alpha},
\quad
r_{ij}=R(c_{j,N}-c_{i,N})=2R(j-i),
\quad
j(D)=\prod_{i<j}\prod_{\alpha=1}^{n_i}
\prod_{\gamma=1}^{n_j}\delta_{i\alpha,j\gamma}.
\tag{6}
\]

Here \(j(D)\) is the positive partial Vandermonde on the ordered region; its letter is unrelated to the block index in a product. Put \(G=SU(N)\) and \(K_N=S(\prod_iU(n_i))\). The partial spectral measure is

\[
dX_1=C_{N,\boldsymbol n}\,j(D)^2\,dD\,d\mu(G/K_N).
\tag{7}
\]

The underlying global space is the associated bundle \(G\times_{K_N}\mathfrak h_{\rm gap}\), where \(\mathfrak h\) is the block-diagonal traceless Hermitian space. The order of the separated spectral intervals fixes the block labels, even if some block ranks coincide. Internal eigenvalue coincidences cause no singularity of this description.

For a \(K_N\)-equivariant reduced vector \(F(D,Y_2,\ldots,Y_9)\), the formula

\[
\Psi(gDg^{-1},gY_2g^{-1},\ldots,gY_9g^{-1})
=C_{N,\boldsymbol n}^{-1/2}j(D)^{-1}U_F(g)F(D,Y_2,\ldots,Y_9)
\tag{8}
\]

is independent of the representative in the associated bundle. It gives an exact gauge singlet and satisfies \(\langle\Psi,\widetilde\Psi\rangle=\langle F,\widetilde F\rangle\). No Haar projection or volume estimate is involved.

### Jacobian cancellation

For the flat block-diagonal Laplacian, including the orthonormal relative-center coordinates,

\[
\Delta_Dj=0.
\tag{9}
\]

To verify this, diagonalize within each block for the calculation and put \(h=\prod_i\Delta_{n_i}\). The Hermitian radial-Laplacian identity is

\[
\Delta_Dj=h^{-1}\Delta_{\rm eig}(hj)
=h^{-1}\Delta_{\rm eig}\Delta_N=0.
\]

The omitted term \(-j h^{-1}\Delta_{\rm eig}h\) vanishes because each internal Vandermonde is harmonic. The full Vandermonde is harmonic because its Laplacian is alternating and has degree below that of a nonzero alternating polynomial. The global trace coordinate acts trivially. Since \(j\) is polynomial in the block entries, the identity extends through all internal eigenvalue coincidences.

Consequently, integration by parts gives

\[
\int j^2\left|\nabla_D(j^{-1}F)\right|^2dD
=\int|\nabla_DF|^2dD
\tag{10}
\]

for vectors supported away from the interblock collision boundary. The remaining longitudinal kinetic contribution is exactly

\[
T_{\rm orbit}=\frac1{2N}\int
\sum_{i<j,\,\alpha,\gamma,\,\sigma=1,2}
\delta_{i\alpha,j\gamma}^{-2}
\left\|(Q_B(t_{i\alpha,j\gamma}^{\sigma})+
Q_F(t_{i\alpha,j\gamma}^{\sigma}))F\right\|^2.
\tag{11}
\]

The two normalized Hermitian generators associated to a cross entry are \((E_{ab}+E_{ba})/\sqrt2\) and \(-i(E_{ab}-E_{ba})/\sqrt2\). Equation (11) is the inverse Sylvester metric on the cross tangent space. It requires no gap bound within a block.

## Trial subspace

In every block take the nine-matrix Gaussian

\[
\phi_i(A_i)=C_i\exp\left[-\frac{N\omega_{i,N}}2
\sum_{I=1}^9\operatorname{Tr}A_{i,I}^2\right]
\tag{12}
\]

and the full fermion-singlet space

\[
\mathcal F_{s,n_i}=
\left[\bigwedge(\mathbb C^8\otimes\mathfrak{sl}_{n_i}\mathbb C)\right]^{SU(n_i)},
\qquad M_{n_i}=\dim\mathcal F_{s,n_i}.
\]

Multiply the \(A_{i,1}\) factor by a common even conjugation-invariant cutoff, equal to one on \(\|A_{i,1}\|_{\rm op}\le M/2\) and supported on \(\|A_{i,1}\|_{\rm op}\le M\), then normalize this boson factor once. The fixed constant \(M\) is chosen sufficiently large for the partition. The other eight block matrices remain exact Gaussians.

Choose a real smooth normalized packet in the longitudinal relative centers, symmetric about \(\eta=0\), supported on \(|\eta_i|\le1\). A precise rank-uniform construction is as follows: in any orthonormal center basis write the displacement as \(q=\sqrt N z\), take a fixed smooth radial amplitude of \(z\), and support it in \(|z|^2\le f_{\min}/4\), where \(f_{\min}=\min_i f_i\). For all sufficiently large \(N\), \(|\eta_i|\le |q|/\sqrt{n_i}<1\). Normalizing in the flat \(q\) measure gives longitudinal center kinetic energy \(O_{K,f}(N^{-2})\).

For each of the eight transverse matrices, use frequency one in all \(K-1\) orthonormal relative-center directions, and frequency \(r_{ij}\) in every real cross-block coordinate between blocks \(i,j\). The kinetic mass is \(N\), so each cross real coordinate has variance \((2Nr_{ij})^{-1}\). These boson factors are independent of every longitudinal variable. Use a fixed vacuum for the \(8(K-1)\) complex relative-center fermion modes.

Choose a spin complex structure commuting with \(\Gamma^1\). In each positive and negative \(\Gamma^1\) eigenspace it has four complex modes. For every block pair, four complex species fill \(\operatorname{Hom}(\mathbb C^{n_i},\mathbb C^{n_j})\), and four fill its reverse orientation. This is the exact cross ground state of the longitudinal Yukawa term throughout the support: every cross gap is positive. The determinant characters of the two orientations cancel pair by pair, so this fixed vector has trivial \(K_N\)-character, including every relative \(U(1)\). The global exterior realization of the adjoint fermions gives this character directly, without a local choice of a spin lift. Internal singlets and the relative vacuum are also \(K_N\)-invariant.

This defines an orthonormal reduced subspace of dimension

\[
\mathscr M_N=\prod_{i=1}^KM_{n_i}.
\tag{13}
\]

An arbitrary vector in it can have arbitrary superpositions or entanglement of the internal singlet labels. Its boson wavefunction and cross/relative fermion factors remain fixed. Thus every estimate below is an operator bound on the whole subspace, not an average over labels.

Choose \(R\ge2(M+1)\). Equations (5)–(6) give

\[
\delta_{i\alpha,j\gamma}\ge2R-2M-2\ge R.
\tag{14}
\]

The reduced vector therefore vanishes in a neighborhood of the boundary of the separated chart. Formula (8), extended by zero, lies in the full Hamiltonian form domain. To see this directly, the gap bound controls the inverse Sylvester metric and every derivative of \(j^{-1}\) at fixed rank; the remaining factors have Gaussian tails and finite polynomial moments. Invariant Lipschitz operator-norm cutoffs can be approximated by invariant smooth cutoffs within a slightly wider fixed support. Smooth transverse radial cutoffs then approximate the vector in form norm. Hence the compactly supported invariant core is sufficient, and the extension adds no boundary distribution.

### Cutoff estimate

For the Gaussian (12), a fixed fine net on the complex unit sphere bounds the operator norm by twice the maximum of \(|v^*A_{i,1}v|\) over \(\exp(O(n_i))\) vectors. Each such scalar is centered Gaussian with variance at most \((2N\omega_{i,N})^{-1}\); the trace subtraction only reduces this variance. For sufficiently large fixed \(M\),

\[
\mathbb P(\|A_{i,1}\|_{\rm op}>M/2)\le C e^{-cN},
\tag{15}
\]

with \(C,c>0\) depending on the fixed partition. The cutoff has a fixed Hilbert–Schmidt Lipschitz bound because the operator norm is one-Lipschitz in that norm. Gaussian moment estimates and Cauchy–Schwarz bound the discarded quadratic, quartic, and derivative integrals by a polynomial in \(N\) times \(e^{-cN/2}\). Thus normalization tends to one exponentially and every internal energy changes by \(o(N^2)\). This also bounds the cutoff-gradient terms. The evenness preserves exact vanishing of the internal Yukawa compression. All estimates are uniform on the complete singlet-label subspace.

## Angular estimate

The eight transverse boson factors are identical centered real Gaussians with precision \(NW\), where \(W\) has eigenvalue \(\omega_{i,N}\) on block \(i\), one on the relative-center space, and \(r_{ij}\) on a cross-block space. Put

\[
w_* =\inf_{N\ {\rm sufficiently\ large}}
\min(1,\omega_{1,N},\ldots,\omega_{K,N})>0.
\]

After increasing the fixed \(R\) if necessary, \(w_{\max}\le2(K-1)R\) and the condition number satisfies \(\kappa\le2(K-1)R/w_*\). For \(C_t=i[t,\cdot]\), direct Gaussian differentiation gives

\[
\|Q_B(t)b_W\|^2
=\frac18\operatorname{Tr}\bigl(W^{-1}[C_t,W]W^{-1}[C_t,W]\bigr)
\le\frac\kappa8\|C_t\|_{\rm HS}^2.
\tag{16}
\]

The eight individual charge means vanish, so the eight derivative metrics add. The full adjoint identity \(\sum_t\|C_t\|_{\rm HS}^2=2N(N^2-1)\) then gives

\[
\sum_{t\ {\rm cross}}\|Q_B(t)b_W^{\otimes8}\|^2
\le2\kappa N(N^2-1).
\tag{17}
\]

The full eight-species fermion Fock representation satisfies

\[
\sum_{t\ {\rm cross}}Q_F(t)^2
\le C_{SU(N)}\le72N^3\,1.
\tag{18}
\]

Indeed, any torus weight has \(\sum_a\lambda_a=0\) and \(|\lambda_a|\le8(N-1)\). Every highest weight is an actual weight, and with the stated generator normalization its Casimir is \(\sum_a\lambda_a(\lambda_a+N+1-2a)\le72N(N-1)^2\). This conservative full-space estimate avoids imposing the special two-block symmetric-space identity on a flag decomposition with \(K\ge3\).

The boson–fermion term in (11) vanishes because the fermion vector is independent of all transverse bosons and their individual charge means are zero. From (14), (17), and (18),

\[
\boxed{\quad
\frac{T_{\rm orbit}}{N^2}
\le\frac{\kappa(1-N^{-2})+36}{R^2}
\le\frac{2(K-1)}{w_*R}+\frac{36}{R^2}.
\quad}
\tag{19}
\]

## Energy estimate

Before the harmless longitudinal cutoffs, block \(i\) has exact internal compression

\[
E_i=d_i\left[
\frac94\left(\omega_{i,N}+\frac{m^2}{\omega_{i,N}}\right)
+\frac{9n_i}{N\omega_{i,N}^2}\right].
\tag{20}
\]

The internal Yukawa compression is zero by parity for every pair of fermion labels. The cutoff estimate yields

\[
\frac1{N^2}\sum_iE_i\longrightarrow
\frac{27}{4}\sum_i f_i^{7/3}
+\frac98m^2\sum_i f_i^{5/3}.
\tag{21}
\]

### Cross quadratic term

For a fixed pair \(i<j\), the eight cross matrices have kinetic energy \(4n_in_jr_{ij}\), longitudinal commutator energy \(4r_{ij}^{-1}\sum_{\alpha,\gamma}\delta_{i\alpha,j\gamma}^2\), and cross-fermion energy

\[
-8\sum_{\alpha,\gamma}\delta_{i\alpha,j\gamma}
=-8n_in_j(s_j-s_i).
\]

The block traces vanish, so after combining these terms and the scalar regulator their exact remainder is

\[
E_{ij,2}=\frac4{r_{ij}}\left[
n_in_j\mathbb E(\eta_j-\eta_i)^2
+n_j\mathbb E\operatorname{Tr}A_{i,1}^2
+n_i\mathbb E\operatorname{Tr}A_{j,1}^2
+n_in_jm^2\right].
\tag{22}
\]

There is no radial derivative of a cross factor because its frequency and fermion vector are constant in the block frame. Moreover,

\[
\mathbb E\operatorname{Tr}A_{i,1}^2
=\frac{d_i}{2N\omega_{i,N}}+o(N),
\qquad \mathbb E(\eta_j-\eta_i)^2\le4.
\]

As \(r_{ij}\ge R\), this proves the explicit bound

\[
\limsup_N\frac1{N^2}\sum_{i<j}E_{ij,2}
\le\frac4R\sum_{i<j}\left[
(4+m^2)f_if_j+
\frac{f_jf_i^2}{2\omega_i}+
\frac{f_if_j^2}{2\omega_j}\right],
\qquad\omega_i=2f_i^{1/3}.
\tag{23}
\]

### Cross transverse quartic term

This term must retain three-block paths when \(K\ge3\). For one transverse matrix write \(Y=A+D_0+Z\), where \(A=\bigoplus_iA_i\), \(D_0=\operatorname{diag}(q_i1_{n_i})\), and \(Z\) is off-block. Set

\[
v_i=(2N\omega_{i,N})^{-1},\quad v_0=(2N)^{-1},
\quad w_{ij}=(2Nr_{ij})^{-1}.
\]

The frequency-one center covariance is

\[
\mathbb E(q_iq_j)=v_0\left(\frac{\delta_{ij}}{n_i}-\frac1N\right),
\qquad
\mathbb E(q_i-q_j)^2=v_0\left(\frac1{n_i}+\frac1{n_j}\right).
\tag{24}
\]

For two independent transverse copies \(Y,Y'\), all interference terms in the squared commutator have zero expectation by centering and independence. The mixed contribution is

\[
4\sum_{i<j}w_{ij}
\left[v_in_jd_i+v_jn_id_j+v_0(n_i+n_j)\right].
\tag{25}
\]

For the purely cross contribution put \(s_i^Z=\sum_{j\ne i}n_jw_{ij}\). Wick contraction gives

\[
\mathbb EZ^2=\operatorname{diag}(s_i^Z1_{n_i}),\qquad
\mathbb E\operatorname{Tr}(ZZ'ZZ')=0,
\qquad
\mathbb E\|[Z,Z']\|_{\rm HS}^2
=2\sum_i n_i(s_i^Z)^2.
\tag{26}
\]

In the crossed trace, contracting the two \(Z\) entries forces the remaining two entries to be diagonal entries of \(Z'\), which vanish. The square in (26) retains every triangle contribution. There are 56 ordered unequal transverse pairs and the potential coefficient is \(N/4\). Thus the exact excess over the sum of the internal transverse quartics is

\[
\begin{aligned}
\Delta E_\perp={}&\frac{14}{N}\sum_{i<j}
\frac{n_jd_i/\omega_{i,N}+n_id_j/\omega_{j,N}+n_i+n_j}{r_{ij}}\\
&+\frac7N\sum_i n_i\left(\sum_{j\ne i}\frac{n_j}{r_{ij}}\right)^2.
\end{aligned}
\tag{27}
\]

In particular,

\[
0\le\Delta E_\perp
\le\frac{14N^2}{R}\sum_i\frac{f_{i,N}^2(1-f_{i,N})}{\omega_{i,N}}
+\frac{14(K-1)}R
+\frac{7N^2}{R^2}\sum_i f_{i,N}(1-f_{i,N})^2.
\tag{28}
\]

All transverse Yukawa matrix elements vanish because their boson factors are centered and independent of the fermions. The only longitudinal cross Yukawa contribution was already included in (22).

### Relative mode

The eight transverse relative-center Gaussian factors have total kinetic plus scalar-regulator energy \(2(K-1)(1+m^2)=o(N^2)\). Their quartic interaction with the cross modes is already included in (24)–(28). The longitudinal center kinetic energy is \(O_{K,f}(N^{-2})\). By the symmetric packet and (4), the longitudinal scalar-regulator energy satisfies

\[
E_{{\rm center},m}
=\frac{N^2m^2}2\left[
R^2\sum_i f_{i,N}c_{i,N}^2+
\mathbb E\sum_i f_{i,N}\eta_i^2\right]
\le\frac{N^2m^2}2\left[4(K-1)^2R^2+1\right].
\tag{29}
\]

Equations (19)–(29), including the cutoff error, cover every term of the original unshifted Hamiltonian.

## Limit and spectral count

Fix \(K\), \(f_i\), and \(\varepsilon>0\). Choose the fixed cutoff radius \(M\), then take a finite \(R\) sufficiently large that the zero-mass right sides of (19), (23), and (28) are below \(\varepsilon/2\) in total. At this fixed \(R\), choose \(m_0>0\) so that all mass terms in (21), (23), and (29) are below \(\varepsilon/2\) for \(0<m<m_0\). Every choice is independent of \(N\).

The exact isometry (8) gives an \(\mathscr M_N\)-dimensional singlet subspace with the uniform form bound

\[
\limsup_{N\to\infty}\frac1{N^2}
\left\|H_{N,m}^{\rm compression}\right\|
\le\frac{27}{4}\sum_i f_i^{7/3}+\varepsilon,
\qquad 0<m<m_0.
\tag{30}
\]

The compression is positive because the full singlet Hamiltonian is positive; its upper bound holds for every linear combination of labels. The case \(K=1\) is the direct Gaussian singlet construction (20), with no center or interface terms.

The finite-rank count from [gibbs-trial.md](gibbs-trial.md#exponential-singlet-count) gives

\[
\log M_n\ge\frac74n(n-1)+8(n-1)\log2
-n(1-\log2)-\log n!,
\]

and hence

\[
\liminf_N\frac1{N^2}\log\mathscr M_N
\ge\frac74\sum_i f_i^2.
\tag{31}
\]

At positive mass the compact resolvent and min-max principle transfer (30) to at least \(\mathscr M_N\) eigenvalues below any strictly larger threshold. Choose \(\varepsilon\) inside the strict slack in (2), then take the ordered lower limits. This proves (2). Keeping those eigenvalues in the ordinary positive heat trace, or using the maximally mixed state on the isometric trial subspace, gives (3) after \(\varepsilon\downarrow0\). No full-sequence pressure, entropy, or energy limit is assumed.

## Equal partition consequence

For \(f_i=1/K\), equations (2)–(3) become

\[
s_-(u)\ge\frac7{4K}
\quad\hbox{if}\quad u>\frac{27}{4K^{4/3}},
\qquad
P_-(\beta)\ge\sup_{K\ge1}
\left[\frac7{4K}-\frac{27\beta}{4K^{4/3}}\right].
\tag{32}
\]

For any \(u>0\), choose \(K=\lfloor(27/(4u))^{3/4}\rfloor+1\), ensuring the strict energy inequality. It follows that

\[
\boxed{\quad
s_-(u)\ge\frac7{4[1+(27/(4u))^{3/4}]},
\qquad
\liminf_{u\downarrow0}\frac{s_-(u)}{u^{3/4}}
\ge\frac74\left(\frac4{27}\right)^{3/4}.
\quad}
\tag{33}
\]

For pressure choose \(K=\max\{1,\lceil(36\beta/7)^3\rceil\}\). Then \(\beta(27/4)K^{-1/3}\le21/16\), so

\[
\boxed{\quad
P_-(\beta)\ge\frac7{16[1+(36\beta/7)^3]}>0,
\qquad
\liminf_{\beta\to\infty}\beta^3P_-(\beta)
\ge\frac{2401}{746496}.
\quad}
\tag{34}
\]

The integer can depend on the fixed temperature because \(N\to\infty\) and \(m\downarrow0\) have already been taken in (1). The argument never takes \(K\) to grow with \(N\). The exponents in (33)–(34) improve the single-block dilution lower bounds but remain compatible with a larger pressure of order \(\beta^{-9/5}\). They neither prove nor refute the proposed energy exponent \(14/5\) or its coefficient.

There is a useful limit on optimizing this particular certified tradeoff. Hölder's inequality gives

\[
\sum_i f_i^2
=\sum_i(f_i^{7/3})^{3/4}f_i^{1/4}
\le\left(\sum_i f_i^{7/3}\right)^{3/4},
\tag{35}
\]

with equality for equal nonzero fractions. Thus merely choosing unequal Gaussian blocks cannot improve the exponent relating the proved entropy rate \((7/4)\sum_i f_i^2\) to the controlling energy bound \((27/4)\sum_i f_i^{7/3}\). Equation (35) is an upper bound only on this pair of variational estimates; it is not an upper bound on the actual spectral entropy or on the actual block-singlet multiplicity.

## Exact fermion entropy corollary

The [reference entropy limit](cutoff-rank-comparison.md#reference-entropy) now proves that \(s_F=\lim_{n\to\infty}n^{-2}\log M_n\) exists finitely. For every fixed finite partition used above, each \(n_i\to\infty\), so the exact preserved multiplicity (13) satisfies

\[
\lim_{N\to\infty}\frac{\log\mathscr M_N}{N^2}
=\lim_{N\to\infty}\sum_i\left(\frac{n_i}{N}\right)^2
\frac{\log M_{n_i}}{n_i^2}
=s_F\sum_i f_i^2.
\tag{36}
\]

The uniform energy estimate (30) holds for every retained fermion label. The same min-max and heat-trace argument therefore strengthens (2)–(3) to

\[
\boxed{\begin{aligned}
s_-(u)&\ge s_F\sum_i f_i^2
&&\text{if }u>\frac{27}{4}\sum_i f_i^{7/3},\\
P_-(\beta)&\ge
\sup_{K,\,f_i>0,\,\sum_i f_i=1}
\left[s_F\sum_i f_i^2-\frac{27\beta}{4}\sum_i f_i^{7/3}\right].
\end{aligned}}
\tag{37}
\]

For equal fractions, the entropy and energy bounds are \(s_F/K\) and \(27/(4K^{4/3})\). Taking \(K=\lfloor(27/(4u))^{3/4}\rfloor+1\) retains the strict energy inequality. For pressure, take \(K=\max\{1,\lceil(9\beta/s_F)^3\rceil\}\); then \((27\beta/4)K^{-1/3}\le3s_F/4\), so the pressure trial is at least \(s_F/(4K)\). Since each chosen integer is at most one plus the corresponding real quantity,

\[
\boxed{\quad
s_-(u)\ge\frac{s_F}{1+(27/(4u))^{3/4}},
\qquad
P_-(\beta)\ge\frac{s_F}{4[1+(9\beta/s_F)^3]},
\quad u,\beta>0.
\quad}
\tag{38}
\]

In particular,

\[
\liminf_{u\downarrow0}\frac{s_-(u)}{u^{3/4}}
\ge s_F\left(\frac4{27}\right)^{3/4},
\qquad
\liminf_{\beta\to\infty}\beta^3P_-(\beta)
\ge\frac{s_F^4}{2916}.
\tag{39}
\]

A stronger explicit coefficient than \(7/4\) is available without identifying the reference maximizer. With probability circle measure, the normalized density

\[
\rho_9(\theta)=\frac{|1+e^{i\theta}|^{18}}{\binom{18}{9}}
\]

has Fourier coefficients \(a_k=\binom{18}{9-k}/\binom{18}{9}\) for \(1\le k\le9\), and zero coefficients at higher positive degrees. The zero-fugacity reference kernel has cosine coefficients \(7/k\) for odd \(k\) and \(-9/k\) for even \(k\). Its finite energy therefore gives

\[
\boxed{\quad
s_F\ge C_9:=\sum_{k=1}^9
\frac{7\mathbf1_{k\,\mathrm{odd}}-9\mathbf1_{k\,\mathrm{even}}}{k}
\left(\frac{\binom{18}{9-k}}{\binom{18}{9}}\right)^2
=\frac{13149642707}{3273098400}
=4.017490799237811\ldots.
\quad}
\tag{40}
\]

The Fourier coefficients follow from the binomial convolution identity, and the displayed rational sum was independently checked with exact arithmetic. This is one chosen density, not a claim that it maximizes the reference functional. The same partition argument proves (37)–(39) with \(s_F\) replaced by \(C_9\), giving fully explicit strengthened lower bounds; all earlier bounds remain valid.

In this corollary \(K\) and all fractions remain fixed during \(N\to\infty\), followed by \(m\downarrow0\). Choosing \(K\) for each fixed \(u\) or \(\beta\) does not interchange these limits or require a count uniform in a growing number of blocks. The improvement changes the certified entropy coefficient, while the energy construction and exponents remain the same. It supplies no full-sequence thermal limit, sharp equation of state, or upper bound on the actual spectral entropy.
