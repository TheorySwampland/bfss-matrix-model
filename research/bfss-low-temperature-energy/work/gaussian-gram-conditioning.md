# Gaussian Gram conditioning

Gaussian conditioning of the actual full-singlet Gibbs state localizes its normalized flavor Gram matrix while preserving every outcome, every fermion, and the selected boundary correlations. At resolution \(1/n\), the complete retained rank expression changes by \(O_{m,I}((1+\log n)/n^2)\), uniformly over all larger ranks \(N>n\). Conditional full-rank inversion and dilation have one shared \(O_{m,I}(1+\log n)\) work budget. A separate oscillator argument gives a sharp positive planar lower bound on the actual bracket quartic. Combining the construction with the existing overlap inequality gives the retained upper comparison (44) below.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Completed inputs are the moment and charge estimates in [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md), the finite-sector conventions in [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), the exact energy channel in [corner coupling flow](corner-coupling-flow.md), and the overlap inequality and joint reference in [overlap carrier compensation](overlap-carrier-compensation.md). Those proofs are not repeated. The new instrument, countable transfer, work accounting, quartic floor, and assembled comparison are proved here. An [independent review](gaussian-gram-conditioning-review.md) checks the complete argument.

## Setup

Fix \(m>0\), a compact interval \(I\subset(0,\infty)\), \(\beta\in I\), and \(N>n\ge2\). Write \(\rho=\rho_{N,m,\beta}\) for the actual full-singlet Gibbs state and set

\[
\begin{gathered}
d=N^2-1,\qquad d_n=n^2-1,\qquad x=n/N,\qquad
\alpha=d_n/d,\qquad \gamma=\frac{n(n-1)}{N(N-1)},\\
H=H_{N,m}=T_N+V_N+\mathcal M_N+F_N,\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,\qquad
Q_{IJ}=\frac{\operatorname{Tr}(X_IX_J)}N,\\
w(Z)=\frac12\bigl[(\operatorname{tr}Z)^2-\operatorname{tr}(Z^2)\bigr],\qquad
W_N=\frac{N^2G-4V_N}{2(N^2-4)}
=\frac{N^4}{N^2-4}w(Q)-\frac2{N^2-4}V_N\ge0,\\
G=\sum_{I,J}\left(\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2-
(\operatorname{Tr}X_IX_J)^2\right)=2N^2w(Q).
\end{gathered}
\tag{1}
\]

Here \(G\) is an ordered flavor sum. All bosonic and fermionic modes retain the normalization of the problem. Plain \(T,V,M,F,W,E\) denote expectations of \(T_N,V_N,\mathcal M_N,F_N,W_N,H\) in \(\rho\). Subscript \(j\) denotes a conditional expectation. In particular \(M\) is an energy expectation, not a matrix rank. The completed fixed-mass estimates supply constants, uniform in both ranks and \(\beta\in I\), such that

\[
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle\|Q\|_{\mathrm F}^2\rangle_\rho\le C_Q,\qquad
T+V+M+W+\langle|F_N|\rangle_\rho\le C_HN^2,\qquad
S(\rho_L)\le\Lambda\dim L.
\tag{2}
\]

The last bound is for every real color subspace \(L\), including its complete bosonic and fermionic species. Constants here need not be uniform as \(m\downarrow0\) or \(\beta\uparrow\infty\). The common form estimate

\[
|F_N|\le\frac{\mathcal M_N}{2}+\frac{32d}{m^2},\qquad
H\ge T_N+V_N+\frac{\mathcal M_N}{2}-\frac{32d}{m^2}
\tag{3}
\]

identifies the positive-mass form domain with the intersection of the separate kinetic, quartic, and quadratic form domains. The full physical Hamiltonian is nonnegative. The ambient charged corner will only require its common lower bound.

## Instrument

Identify \(\operatorname{Sym}_9(\mathbb R)\) with \(\mathbb R^{b}\), \(b=45\), using a Frobenius orthonormal basis \(E_a\). For \(0<\epsilon\le1\), put

\[
\begin{gathered}
g_\epsilon(y)=(2\pi\epsilon^2)^{-b/4}
\exp\!\left(-\frac{|y|^2}{4\epsilon^2}\right),\qquad
K_y=g_\epsilon(y-Q),\\
C_j=\epsilon\bigl(j+[-1/2,1/2)^b\bigr),\qquad
\omega_j=\int_{C_j}K_y\rho K_y\,dy,\qquad
p_j=\operatorname{Tr}\omega_j,\qquad
\rho_j=\omega_j/p_j,\qquad
\bar\rho=\sum_jp_j\rho_j .
\end{gathered}
\tag{4}
\]

Only positive-probability bins are retained in formulas involving \(\rho_j\). The integral is a positive trace-norm Bochner integral; \(\int K_y^2dy=I\), so \(\sum_jp_j=1\). Every \(K_y\) commutes with the full gauge action and fermion parity. Thus every branch is an even full-singlet density. A bin is the integral of continuum Kraus outputs. It is not replaced by one multiplier depending on the bin center.

The symmetric basis satisfies \(\sum_aE_a^2=5I_9\), hence

\[
\sum_a|\nabla Q_a|^2=\frac{20R^2}{N^2},\qquad
\int_{\mathbb R^b}|\nabla K_y|^2dy
=\frac{5R^2}{N^2\epsilon^2},\qquad
e_\epsilon:=\frac{5\langle R^2\rangle_\rho}{2N^3\epsilon^2}.
\tag{5}
\]

For fixed \(y\), \(K_y\) and its first spatial derivatives are bounded: \(\|Q\|_{\mathrm F}\ge R^2/(3N)\), so the Gaussian controls the polynomial derivative at large \(X\). Multiplication by \(K_y\) therefore preserves the kinetic form domain; boundedness and commutation preserve the positive multiplication form domains. This also proves preservation of the physical form domain in (3).

On the smooth physical form core, expand \(\nabla(K_y\psi)\), integrate in \(y\), and use \(\int K_y\nabla K_y\,dy=0\). The cross term, including its expansion factor two, has integrated absolute value at most \(2\sqrt5\,\|R\psi\|\|\nabla\psi\|/(N\epsilon)\) by Cauchy–Schwarz. The resulting positive quadratic identity extends in the separate form norm; the signed Yukawa term is integrable by (3). Spectral decomposition and Tonelli then give

\[
\begin{aligned}
\sum_jp_jT_j&=T+e_\epsilon,&
\sum_jp_j(V_j,M_j,F_j,W_j)&=(V,M,F,W),\\
\sum_jp_j\langle|F_N|\rangle_j&=\langle|F_N|\rangle_\rho,&
\sum_jp_jE_j&=E+e_\epsilon .
\end{aligned}
\tag{6}
\]

The same preservation holds for every integrable multiplication observable, including \(R^4\). Each positive-probability branch consequently has finite separate form moments and fourth radial moment. No uniform bound on individual rare branches is asserted.

Let \(Z_j\) be the positive-semidefinite projection of the matrix with coordinate vector \(\epsilon j\). The classical joint law of \(X,y\) in (4) has \(y=Q(X)+\epsilon G_b\), with \(G_b\) standard Gaussian. Projection onto the positive cone is nonexpansive, and \(|y-\epsilon j|^2\le b\epsilon^2/4\) inside a bin. Thus

\[
\sum_jp_j\langle\|Q-Z_j\|_{\mathrm F}^2\rangle_j
\le\frac{5b}{2}\epsilon^2=\frac{225}{2}\epsilon^2,\qquad
\mathbb E|J|^2\le\frac{2C_Q}{\epsilon^2}+\frac{5b}{2}.
\tag{7}
\]

Here \(J\) denotes the countable bin label. There is no exterior outcome or hard radial cutoff. Comparison with the discrete Gaussian proportional to \(\exp(-\epsilon^2|j|^2)\), using \(\sum_{\ell\in\mathbb Z}e^{-\epsilon^2\ell^2}\le1+\sqrt\pi/\epsilon\), proves

\[
H_J:=H(p_j)
\le b\log(1/\epsilon)+2C_Q+\frac{5b}{2}
+b\log(1+\sqrt\pi)<\infty.
\tag{8}
\]

For a countable law, this follows first after grouping the tail into one atom and then by monotone refinement. It does not assume finite entropy before establishing the bound.

## Cut entropy

The forgotten channel has the exact phase representation

\[
\bar\rho=\int e^{i\xi\cdot Q}\rho e^{-i\xi\cdot Q}\,d\nu_\epsilon(\xi),
\qquad
\operatorname{Cov}(\nu_\epsilon)=\frac{I_b}{4\epsilon^2}.
\tag{9}
\]

Indeed its position kernel is multiplied by \(\exp(-\|Q(X)-Q(X')\|^2/(8\epsilon^2))\). Across any fixed orthogonal color cut \(L\oplus L^\perp\), \(Q=Q_L+Q_{L^\perp}\), and each phase unitary factors across that cut. The phase acts trivially on fermions. Since all states are even, the ordinary tensor realization needed for each particular CAR restriction may be chosen separately; no simultaneous tensor ordering for all cuts is assumed.

A local pointer realization on \(L\) translates a pure Gaussian pointer by \(Q_L\). Its total squared position and momentum expectations are bounded by \(b\epsilon^2+C_Q\) and \(b/(4\epsilon^2)\), respectively. Here \(0\le Q_L\le Q\) implies \(\operatorname{tr}Q_L^2\le\operatorname{tr}Q^2\). The oscillator entropy bound, optimized over a common frequency, gives the finite pointer entropy bound

\[
E_\epsilon
=b\,g\!\left(\frac{\sqrt{1+C_Q/(b\epsilon^2)}-1}{2}\right),
\qquad
g(u)=(1+u)\log(1+u)-u\log u.
\tag{10}
\]

Purify the input marginal before the pointer coupling. Finite input and pointer entropies bound the output marginal entropy by subadditivity on its purifying complement, so all entropies used next are finite. The product-unitary mixture and the same pointer bound imply \(0\le\Delta_L:=S(\bar\rho_L)-S(\rho_L)\le E_\epsilon\).

There is a stronger actual-Gibbs bound. The continuous phase ensemble has global Holevo information \(\Delta_N\) and marginal Holevo information \(\Delta_L\), because every ensemble member is unitarily equivalent to its corresponding input. Relative-entropy data processing inside this probability integral gives \(\Delta_L\le\Delta_N\). Equation (6) and the exact physical Gibbs logarithm give

\[
D(\bar\rho\Vert\rho)=\beta e_\epsilon-\Delta_N\ge0,\qquad
0\le\Delta_L\le\Delta_N\le\beta e_\epsilon,\qquad
b_\epsilon:=\min\{E_\epsilon,\beta e_\epsilon\}.
\tag{11}
\]

These are probability-ensemble relative entropies, not differential entropies of a continuous label.

Countable mixture concavity gives finite \(\sum_jp_jS((\rho_j)_L)\). Since \(\bar\rho_L\ge p_j(\rho_j)_L\), the countable Holevo identity is finite and gives

\[
\begin{gathered}
\chi_L:=\sum_jp_jD((\rho_j)_L\Vert\bar\rho_L)
=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L)\in[0,H_J],\\
\delta S_L:=\sum_jp_jS((\rho_j)_L)-S(\rho_L)
=\Delta_L-\chi_L\in[-H_J,b_\epsilon],\\
\mathfrak D:=\sum_jp_jD(\rho_j\Vert\rho)
=\beta e_\epsilon-\delta S_N
\le\beta e_\epsilon+H_J,\qquad \mathfrak D\ge0.
\end{gathered}
\tag{12}
\]

Tonelli applied to \(-\log\bar\rho_L\ge0\) verifies the cross-entropy sum before subtraction. All positive-probability branches have finite cut entropies. At the resolution used below,

\[
\epsilon=1/n:\qquad
e_\epsilon\le\frac{5C_R}{2}\frac{n^2}{N^2},\qquad
b_\epsilon\le C_{m,I},\qquad
H_J\le C_{m,I}(1+\log n).
\tag{13}
\]

## Countable charge

Take the complete \(su(n)\) corner \(A\), its full color complement \(B\), and the natural corner dilation \(A\mapsto x^{-1/2}A\). Let \(\mu,\mu_j\) be the corresponding joint states after this fixed local unitary, and let \(E_A,E_{A,j}\) be their rank-\(n\) corner energies. The exact Haar compression identity applies to every branch in (6):

\[
\begin{gathered}
E_{A,j}=\alpha(E_j+k_j),\qquad
k_j=(1-x)(W_j-V_j)-(1-\sqrt x)F_j,\\
E_A=\alpha(E+k),\qquad
\sum_jp_jk_j=k,\qquad
\sum_jp_jE_{A,j}=E_A+\alpha e_\epsilon .
\end{gathered}
\tag{14}
\]

This uses no conditional Gibbs virial identity. The kinetic coefficient \(\alpha\) retains the favorable natural-dilation factor.

Write \(r_\lambda\) and \(r_{\lambda|j}\) for the original and branch corner charge laws. Each entry of \(Q_A\) is separately invariant under the corner adjoint action, while the corner-only action fixes the boundary coordinates. Thus \(K_y\) commutes with the corner isotypic projections, a property stronger than full gauge invariance alone. Consequently

\[
\sum_jp_jr_{\lambda|j}=r_\lambda,\qquad
\sum_jp_jL_j=L_A,\qquad
\delta H_{\rm ch}=-I(J:\lambda),\qquad
0\le I(J:\lambda)\le H_J,
\tag{15}
\]

where \(L_j=\sum_\lambda r_{\lambda|j}\log d_\lambda\), \(L_A=\sum_\lambda r_\lambda\log d_\lambda\), and \(H_{\rm ch}=H(r_\lambda)\).

Use the original fixed-parameter multiplicity Hamiltonians \(H_{n,m,\lambda}\), partition functions \(Z_\lambda\), and faithful Gibbs densities \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\). Put \(\ell_\lambda=\log Z_\lambda\) and \(a_\lambda=\ell_\lambda-\log d_\lambda-\log Z_n^s\). The finite corner entropy gives \(H_{\rm ch},L_A,\sum r_\lambda S(\sigma_\lambda)<\infty\). A common ambient lower bound and finite corner energy give \(\sum r_\lambda|E_\lambda|<\infty\). Sector variation and the ambient trace then imply

\[
-\beta E_\lambda\le\ell_\lambda\le\log Z_n^a,\qquad
\sum_\lambda r_\lambda|\ell_\lambda|
\le(\log Z_n^a)_++\beta\sum_\lambda r_\lambda(E_\lambda)_+<\infty.
\tag{16}
\]

Equation (15) inherits these absolute logarithm sums on average over branches. The same common lower bound, (14), and Tonelli give \(\sum_{j,\lambda}p_jr_{\lambda|j}|E_{j\lambda}|<\infty\). Average multiplicity entropies are finite by (12). These facts establish finiteness of every sector expression before rearranging it. In particular

\[
\begin{aligned}
R_{{\rm sec},j}
&:=\sum_\lambda r_{\lambda|j}D(\sigma_{j\lambda}\Vert\Gamma_\lambda)\\
&=\beta E_{A,j}-S_{A,j}
+H(r_{\cdot|j})+L_j+\sum_\lambda r_{\lambda|j}\ell_\lambda,\\
\delta R_{\rm sec}
&:=\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
=\beta\alpha e_\epsilon-\delta S_A-I(J:\lambda).
\end{aligned}
\tag{17}
\]

All relative entropies here are finite and have finite branch averages. Charge measurement is a channel on the invariant corner, so \(C_A:=\chi_A-I(J:\lambda)\ge0\). Combining (11), (12), and (17) yields

\[
\delta R_{\rm sec}+\beta(1-\alpha)e_\epsilon
=D(\bar\rho\Vert\rho)+(\Delta_N-\Delta_A)+C_A\ge0.
\tag{18}
\]

## Joint reference

The joint state \(\mu_j\) has embedded \(SU(n)\)-singlet support. Its corner marginal can carry nontrivial charge. Charge pinching gives

\[
\mathcal P_{\rm ch}(\mu_j)
=\bigoplus_\lambda r_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|\otimes\eta_{j\lambda},
\qquad
\operatorname{Tr}_B\eta_{j\lambda}=\sigma_{j\lambda},\qquad
\operatorname{Tr}_A\eta_{j\lambda}=\tau_{j\lambda}.
\tag{19}
\]

Define the branch's own reference and joint remainder by

\[
\mathcal T_j
=\bigoplus_\lambda r_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{j\lambda},
\qquad
R_{{\rm joint},j}=D(\mu_j\Vert\mathcal T_j).
\tag{20}
\]

The probabilities and conditional boundary states in this reference vary with \(j\). They are not replaced by the unconditioned ones. Positivity implies \(\operatorname{supp}\eta_{j\lambda}\subset\mathcal M_{A,\lambda}\otimes\operatorname{supp}\tau_{j\lambda}\). The same assertion for the entire \(\mu_j\), including its off-diagonal charge blocks, follows because zero expectation against the complementary projection forces zero support there. Faithfulness of \(\Gamma_\lambda\) therefore gives \(\operatorname{supp}\mu_j\subset\operatorname{supp}\mathcal T_j\).

Each contribution to \(-\log\mathcal T_j\) on its support is nonnegative. The boundary entropy formula and cross-entropy formula are

\[
\begin{aligned}
S_{B,j}
&=H(r_{\cdot|j})+L_j+\sum_\lambda r_{\lambda|j}S(\tau_{j\lambda}),\\
\operatorname{Tr}\mu_j[-\log\mathcal T_j]
&=H(r_{\cdot|j})
+\sum_\lambda r_{\lambda|j}
\bigl[\beta E_{j\lambda}+\ell_\lambda+S(\tau_{j\lambda})\bigr].
\end{aligned}
\tag{21}
\]

Equations (12), (15), and (16), together with the absolute sector-energy sum, make these cross-entropies summable over \(j\). Thus subtraction of the finite global entropy gives

\[
\begin{aligned}
R_{{\rm joint},j}
&=\beta E_{A,j}+S_{B,j}-S_{N,j}
-L_j+\sum_\lambda r_{\lambda|j}\ell_\lambda\\
&=R_{{\rm sec},j}+I(A:B)_{\mu_j}-H(r_{\cdot|j})-2L_j,\\
\delta R_{\rm joint}
&=\beta\alpha e_\epsilon+\delta S_B-\delta S_N.
\end{aligned}
\tag{22}
\]

Charge coherence remains in the full entropy \(S_{N,j}\). No full-rank Gibbs variational principle has been applied to \(\mathcal T_j\).

For the countable classical–quantum state \(\Omega_{JAB}=\bigoplus_jp_j\mu_j\), all entropies are finite, and \(\chi_N-\chi_B=I(J:A\mid B)_\Omega\ge0\). Therefore

\[
\delta R_{\rm joint}+\beta(1-\alpha)e_\epsilon
=D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)_\Omega\ge0.
\tag{23}
\]

For any fixed rank-dependent \(0\le\theta\le1\), independent of \(j\), set \(R_\theta=(1-\theta)R_{\rm sec}+\theta R_{\rm joint}\), with the same branch weights. Equations (18) and (23) combine to

\[
\begin{aligned}
\delta R_\theta+\beta(1-\alpha)e_\epsilon
={}&D(\bar\rho\Vert\rho)
+(1-\theta)(\Delta_N-\Delta_A+C_A)\\
&+\theta\bigl[\Delta_B+I(J:A\mid B)_\Omega\bigr]\ge0.
\end{aligned}
\tag{24}
\]

Both individual relative entropies also have an upper transfer bound \(\delta R_\bullet\le\beta\alpha e_\epsilon+b_\epsilon+H_J\). Their possible averaged decrease is only \(O(1)\) at \(\epsilon=1/n\); their possible increase can contain \(O(\log n)\) bin information. If the additional charge penalty \(\theta H_{\rm ch}\) is included, its change is \(-\theta I(J:\lambda)\). It must not be omitted when applying (24) to a larger expression.

## Retained pressure expression

For an even full physical state \(\sigma\) with the finite separate and fourth radial moments above, let \(D\) be the full Cartan color space and \(D_A\) its corner part. Set \(h[\sigma]=S(\sigma_{D_A})\), and use the completed two-overlap identity

\[
\begin{gathered}
\mathcal J[\sigma]=S_A-h-\gamma S_N+\gamma S_D
=J_E[\sigma]+J_C[\sigma],\qquad
J_C[\sigma]=I(E_A:D_B\mid D_A)_\sigma,\\
\mathcal K[\sigma]
=\frac{\langle a_\lambda\rangle_\sigma+2L_A[\sigma]-R_{\rm sec}[\sigma]}{d_n}
+\frac{\beta k[\sigma]}d-\frac{\mathcal J[\sigma]}{\gamma d}.
\end{gathered}
\tag{25}
\]

Here \(E_A\) inside the conditional mutual information denotes the off-diagonal corner color space; energy always appears as a scalar expectation elsewhere. The symbol \(\mathcal J\) for the overlap sum is distinct from the classical bin label \(J\).

All terms in (25) are finite by the preceding countable argument. The finite sector entropy identity gives
\(\langle a_\lambda\rangle+2L_A-R_{\rm sec}=S_A-H_{\rm ch}-\beta E_A-\log Z_n^s\).
Using (14) gives the exact arbitrary-state pressure accounting

\[
\begin{aligned}
\mathcal K[\sigma]+e_{N,n}[\sigma]
&=\frac{S(\sigma)-\beta E[\sigma]}d-\Pi_n
=\Pi_N-\Pi_n-\frac{D(\sigma\Vert\rho)}d,\\
e_{N,n}[\sigma]
&=\frac{H_{\rm ch}[\sigma]}{d_n}
+\left(\frac1{\gamma d}-\frac1{d_n}\right)S_A
-\frac{h}{\gamma d}+\frac{S_D}{d},\qquad
\Pi_r=\frac{\log Z_{r,m}^s(\beta)}{r^2-1}.
\end{aligned}
\tag{26}
\]

The relative-entropy correction has a positive sign when moved to the pressure difference. Conditional branches are admissible physical states, not Gibbs states at the prescribed parameters.

Charge-linear terms and \(k\) are preserved in mean. Consequently the exact transfer and a uniform absolute bound are

\[
\begin{aligned}
\delta\mathcal K
&=-\frac{\beta e_\epsilon}{d}
+\frac{\delta S_A-\delta H_{\rm ch}}{d_n}
-\frac{\delta\mathcal J}{\gamma d},\\
|\delta\mathcal K|
&\le\varepsilon_{\rm cond}
:=\frac{\beta e_\epsilon}{d}
+(H_J+b_\epsilon)
\left(\frac1{d_n}+\frac{1+\gamma}{\gamma d}\right).
\end{aligned}
\tag{27}
\]

For the overlap change, use \(\delta\mathcal J=\delta S_A-\delta h-\gamma\delta S_N+\gamma\delta S_D\). Each difference of two terms in \([-H_J,b_\epsilon]\) has magnitude at most \(H_J+b_\epsilon\). Also \(\delta S_A-\delta H_{\rm ch}\in[-H_J,b_\epsilon+H_J]\). This proves (27) without an additional factor of two. Since

\[
\frac1{\gamma d}=\frac{N}{n(n-1)(N+1)}\le\frac2{n^2},
\qquad
\frac1{d_n}\le\frac4{3n^2},
\qquad
\varepsilon_{\rm cond}=O_{m,I}\!\left(\frac{1+\log n}{n^2}\right)
\quad(\epsilon=1/n),
\tag{28}
\]

no lower bound on \(n/N\) is required. Averaging (26) also gives the exact statement

\[
\Pi_N-\Pi_n
=\sum_jp_j\{\mathcal K[\rho_j]+e_{N,n}[\rho_j]\}
+\frac{\mathfrak D}{d},\qquad
\delta(\mathcal K+e_{N,n})=-\frac{\mathfrak D}{d}.
\tag{29}
\]

Thus the conditioning cost cannot be counted again as a favorable leading pressure term. The existing \(O(1/n)\) remainder for the actual Gibbs state transfers to its branch average: the formula in (26) and (12), (15) give \(|\delta e_{N,n}|=O((1+\log n)/n^2)\). No rank-uniform occupation constant is assigned to each rare branch.

## Physical conditional work

Bosonic inversion \(X\mapsto-X\), with fermions unchanged, is a full physical unitary. It fixes \(T_N,V_N,\mathcal M_N\) and changes \(F_N\) to \(-F_N\). Invert branch \(j\) precisely when \(F_j>0\), then perform a full scalar dilation. Its energy polynomial is

\[
q_j^-(s)=T_js^{-2}+V_js^4+M_js^2-|F_j|s,\qquad
(q_j^-)''(s)=6T_js^{-4}+12V_js^2+2M_j>0.
\tag{30}
\]

Normalizability implies \(T_j,M_j>0\); the polynomial tends to \(+\infty\) at both endpoints. It has a unique finite minimizer \(s_j\). Set \(I_j^-=q_j^-(1)-q_j^-(s_j)\), and let \(\tau_j\) be the full physical output. All finite scales preserve the form domain and entropy. Subtracting its finite Gibbs identity from that of \(\rho_j\) gives the single shared budget

\[
\begin{gathered}
D(\rho_j\Vert\rho)
=\beta\bigl[2(F_j)_++I_j^-\bigr]+D(\tau_j\Vert\rho),\\
\sum_jp_j\bigl[2(F_j)_++I_j^-\bigr]\le B_\epsilon,
\qquad
B_\epsilon:=e_\epsilon+\beta^{-1}H_J.
\end{gathered}
\tag{31}
\]

Here \((F_j)_+=\max\{F_j,0\}\) is the positive part of the scalar expectation. It is not \(\langle(F_N)_+\rangle_j\). The finite left side of (12) justifies the countable sum in (31) by nonnegativity. The remixed optimized output has finite physical energy; (3) controls its separately averaged form terms, and Gibbs variation controls its entropy. An integrable post-dilation fourth radial moment is not inferred. The rank transfers above and below continue to use the original Gaussian bins.

For a quantitative conditional virial estimate, physical massless positivity after inversion gives \(|F_j|\le T_j+V_j\). Put \(P_j=T_j+V_j+M_j\) and \(g_j^-=-2T_j+4V_j+2M_j-|F_j|\). Then \(-3P_j\le g_j^-\le4P_j\). On \(3/4\le s\le5/4\), \((q_j^-)''(s)\le19P_j\); the trial \(s=1-g_j^-/(19P_j)\) gives

\[
I_j^-\ge\frac{(g_j^-)^2}{38P_j},\qquad
\sum_jp_j|g_j|
\le\sqrt{40B_\epsilon\,[T+V+M+e_\epsilon]},
\qquad
g_j=-2T_j+4V_j+2M_j+F_j.
\tag{32}
\]

For the second inequality, write \(g_j=g_j^-+2(F_j)_+\), apply Cauchy–Schwarz to the first bound, and use \(2\sum p_j(F_j)_+\le2\sum p_jP_j\) together with the shared budget (31). At resolution \(1/n\), the right side is \(O_{m,I}(N\sqrt{1+\log n})\), and \(\sum p_j(F_j)_+=O_{m,I}(1+\log n)\). In particular no individual branch is assigned an exact Gibbs virial identity.

## Sharp actual quartic floor

For any positive definite flavor matrix \(A_0\), the exact anisotropic oscillator floor on the ambient Hilbert space is

\[
T_N+\frac{N^2}{2}\operatorname{tr}(A_0Q)
\ge\frac d2\operatorname{tr}\sqrt{A_0}.
\tag{33}
\]

Diagonalizing the nine flavor coordinates gives nine oscillator frequencies per real color, with finite fermion multiplicity. No gauge hypothesis is needed for this inequality. For each branch, \(\bar Q_j:=\langle Q\rangle_j\) is positive definite: a null flavor direction would force a nonzero \(L^2\) density to be supported on a proper linear subspace of configuration space. Taking \(\sqrt{A_0}=d\bar Q_j^{-1}/(2N^2)\) in (33) yields

\[
T_j\ge\frac{d^2}{8N^2}\operatorname{tr}(\bar Q_j^{-1}).
\tag{34}
\]

Every matrix chosen here is finite and fixed within its branch; no state-dependent differentiation is used.

For nine positive eigenvalues \(z_i\), Cauchy–Schwarz on their 36 unordered pairs and \(\sum_{i<k}(z_iz_k)^{-1}\le(4/9)(\sum_i z_i^{-1})^2\) imply

\[
w(Z)\,[\operatorname{tr}Z^{-1}]^2\ge2916,\qquad
w(\bar Q_j)\ge\frac{729d^4}{16N^4T_j^2}.
\tag{35}
\]

The first constant is sharp at a scalar matrix. The quadratic expansion at the conditional mean is exact, and \(w(H)\ge-\|H\|_{\mathrm F}^2/2\) for every real symmetric \(H\). The conditional mean minimizes mean squared error, so (7) gives

\[
\begin{aligned}
\langle w(Q)\rangle_j
&\ge w(\bar Q_j)-\frac12\langle\|Q-\bar Q_j\|_{\mathrm F}^2\rangle_j,\\
\sum_jp_j\langle\|Q-\bar Q_j\|_{\mathrm F}^2\rangle_j
&\le\frac{225}{2}\epsilon^2 .
\end{aligned}
\tag{36}
\]

All second Gram moments are integrable by (2) and multiplication preservation. Jensen's inequality for the positive \(T_j\), with their exact average in (6), proves

\[
\boxed{\quad
\langle w(Q)\rangle_\rho
\ge\frac{729d^4}{16N^4(T+e_\epsilon)^2}
-\frac{225}{4}\epsilon^2 .
\quad}
\tag{37}
\]

Equations (1) and (37) retain the finite-rank quartic correction:

\[
\frac W{N^2}
\ge\frac{N^2}{N^2-4}
\left[\frac{729d^4}{16N^4(T+e_\epsilon)^2}
-\frac{225}{4}\epsilon^2\right]
-\frac2{N^2-4}\frac V{N^2}.
\tag{38}
\]

If \(T/N^2\le C_T\) and \(V/N^2\le C_V\), the actual moment bounds and \(\epsilon=1/n\) imply

\[
\boxed{\qquad
\liminf_{n\to\infty}\ \inf_{\substack{N>n\\\beta\in I}}
\frac{\langle W_N\rangle_{\rho_{N,m,\beta}}}{N^2}
\ge\frac{729}{16C_T^2}>0 .
\qquad}
\tag{39}
\]

The constant is fixed-mass. The coefficient \(729/16\) is asymptotically sharp for this kinetic/Gram bound: the invariant Gaussian wavefunction proportional to \(\exp(-N\omega R^2/2)\), with an invariant fermion vacuum, has \(T/N^2\to9\omega/4\) and \(W/N^2\to9/\omega^2\). This is a physical-state sharpness check, not an identification of the interacting Gibbs state. For \(N\ge4\), the separate [matrix Gram Hardy bound](matrix-gram-hardy.md) proves an unconditional finite-rank kinetic/quartic product inequality with the same leading sharp constant, and recovers (39) from the kinetic bound alone without conditioning. Equations (37)–(38), valid also at \(N=3\), retain the finite-resolution conclusion of the present instrument. None of these quartic lower bounds signs the full interaction \(W-V-F/(1+\sqrt x)\) or the complete pressure expression.

## Conditional corner comparison

For the original physical branch, a further scalar dilation of its naturally dilated corner has energy \(\alpha q_{x,j}(s)\), where

\[
\begin{gathered}
q_{x,j}(s)=T_js^{-2}+[xV_j+(1-x)W_j]s^4+M_js^2+\sqrt x F_js,\\
k_j=q_{x,j}(1)-E_j,\qquad
G_j=q_{x,j}(1)-\min_{s>0}q_{x,j}(s)\ge0.
\end{gathered}
\tag{40}
\]

One may instead allow corner bosonic inversion and minimize \(q_{x,j}^-(s)\), obtained by replacing \(F_j\) with \(-|F_j|\); then use \(G_j=q_{x,j}(1)-\min q_{x,j}^-\). In that convention its inversion contribution is \(2\sqrt x(F_j)_+\), not the full-rank \(2(F_j)_+\). Both corner optimizations have unique finite minimizing scales and preserve the branch charge law, carrier pair, global and \(A:B\) marginal entropies, and its own conditional boundary state.

The original full-rank polynomial \(q_j(t)=T_jt^{-2}+V_jt^4+M_jt^2+F_jt\) gives the exact coherent factorization, with \(a=x^{1/3}\),

\[
q_{x,j}(x^{-1/6}t)
=a q_j(t)+(a^{-1}-a)M_jt^2+(1-x)a^{-2}W_jt^4.
\tag{41}
\]

It also holds with both polynomials parity-selected. The extra terms are nonnegative. Physical positivity makes the full polynomial nonnegative. Its optimized decrease is at most the full shared work in (31). Testing \(t=1\) for the upper bound and taking infima for the lower bound therefore gives, for either corner convention,

\[
\boxed{
\begin{aligned}
-(1-a)(E+e_\epsilon)-aB_\epsilon
&\le\sum_jp_j(k_j-G_j)\\
&\le-(1-a)(E+e_\epsilon)
+(a^{-1}-a)M+(1-x)a^{-2}W .
\end{aligned}}
\tag{42}
\]

The output corner gain has finite average by the ambient common lower bound and the finite input average in (14); (3) at rank \(n\) controls its averaged separate form terms. This establishes finiteness before the next relative-entropy substitution. The coefficients in (42) need not stay bounded as \(x\downarrow0\). The separate [conditional corner energy floor](conditional-corner-energy-floor.md) gives an additional positive-residual criterion under an explicit relation between energy and kinetic mean, for the same two optimization classes; it does not assign a sign to the complete retained pressure expression.

Choose a valid coefficient \(\phi\) from the completed overlap theorem and put \(\theta=\alpha\phi/\gamma\in[0,1]\). An explicit choice valid at every pair of ranks is
\(\max\{1,n-(N-n)\}\le\ell\le n-1\),
\(c=\ell(n-\ell)/[(N-n+\ell)(N-n+\ell-1)]\),
\(\phi=c/(1+c)\).
The established strengthened coefficient may also be used when its rank hypothesis holds. These choices depend only on the ranks. Apply the overlap theorem to each original physical branch with its actual Cartan entropy \(h_j=S((\rho_j)_{D_A})\), charge entropy \(H_j=H(r_{\cdot|j})\), and second overlap \(J_{C,j}\).

The corner local unitary keeps the reference (20) fixed within that branch. Both its sector and joint relative entropies decrease by the same extracted energy times \(\beta\). Thus, for the chosen optimization,

\[
R_{\theta,j}
=R_{\theta,j}^{\rm out}+\beta\alpha G_j,\qquad
R_{\theta,j}^{\rm out}
=(1-\theta)R_{{\rm sec},j}^{\rm out}
+\theta R_{{\rm joint},j}^{\rm out}\ge0.
\tag{43}
\]

The joint output remains supported on embedded \(SU(n)\) singlets; its charged corner marginal is not claimed to be a rank-\(n\) singlet. No full-rank Gibbs variation is applied to this local output. The full physical budget (31) and the local exact substitution (43) have separate roles.

The branch overlap bound, (43), and the absolute complete-expression transfer (27) now prove the assembled comparison

\[
\boxed{
\begin{aligned}
\mathcal K[\rho]\le{}&
\frac{
\langle a_\lambda\rangle_\rho+2(1-\theta)L_A
-\sum_jp_jR_{\theta,j}^{\rm out}
-\theta\sum_jp_jH_j
+2\theta\sum_jp_jh_j}{d_n}\\
&+\frac\beta d\sum_jp_j(k_j-G_j)
-\frac{1-\phi}{\gamma d}\sum_jp_jJ_{C,j}
+\varepsilon_{\rm cond}.
\end{aligned}}
\tag{44}
\]

Here \(\varepsilon_{\rm cond}\) is the explicit nonnegative bound in (27), not a signed exact difference. Carrier and heat terms are preserved in mean by (15)–(16). All quantities under the sum are evaluated on the original Gaussian branch except the marked output relative entropy. The full corner work enters once, since \(\beta\alpha G_j/d_n=\beta G_j/d\). The Cartan allowance uses only its average:

\[
\sum_jp_jh_j\le\Lambda(n-1)+b_\epsilon .
\tag{45}
\]

The energy sum has the explicit interval (42); the original Gibbs pressure difference equals \(\mathcal K[\rho]\) plus the completed \(O(1/n)\) entropy remainder in (26). Consequently (44) is an actual all-rank, same-parameter comparison with controlled conditioning error and retained selected boundary correlations.

## Scope

The instrument and its finite countable accounting require only the established actual fixed-mass moments. The sharper entropy directions (18), (23), and (24) lose at most \(O(1)\) before normalization, even with branch-owned boundary references. Physical inversion and dilation have the shared budget (31), and the actual quartic floor (39) shows that conditioning does not make \(W_N\) subplanar.

The unproved estimate is a vanishing upper bound on the complete right side of (44), after combining the charged heat, residual carrier, output relative entropy, overlap, and surviving mass/Gram energy terms. The transfer identities and the quartic lower bound do not assign that sign. They establish neither full-sequence pressure or energy convergence, nor mass removal, nor the prescribed low-temperature power or coefficient.
