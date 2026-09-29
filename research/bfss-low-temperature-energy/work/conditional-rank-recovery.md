# Conditional rank recovery

This note gives two comparisons involving the **actual interacting Gibbs state and the full rank-\(N\) Gauss constraint**. Compressing the rank-\(n\) Hamiltonian plus an oscillator boundary Hamiltonian onto rank-\(N\) singlets changes \(\log Z\) by only \(O_{m,I}(kN)\), where \(n=N-k\ge N/2\). Separately, replacing the actual boundary marginal by a canonical state permits global filtering back to a restricted Gibbs state, with success probability \(e^{-O(kN)}\) and loss at most \(\log2\) in the dimensionless Gibbs variational value \(S-\beta E\).

Neither statement is a rank-\(n\) singlet recovery theorem. The first retains a rank-\(N\) projection inside the Hamiltonian; the second uses energy dephasing and a filter defined by the full interacting rank-\(N\) state. Exact identities below locate the unresolved compression, projection, and conditional thermalization terms. No full-sequence planar limit follows.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. All masses are fixed and positive, \(\beta\) ranges in a compact interval \(I\Subset(0,\infty)\), and every trace is ordinary and canonically normalized. This note uses the reviewed [interacting rank comparison](interacting-rank-control.md) and [screening estimate](screening-control.md); it changes neither source.

## Full singlet compression

Write
\[
H=H_{N,m}=T+V+F+M,\quad d=N^2-1,\quad d_n=n^2-1,\quad
b=N^2-n^2,\quad Q_N=T+\frac N2r^2-\frac{9d}{2}.
\]
Split the ambient Hilbert space into the corner \(A=\mathfrak{su}(n)\) modes and their orthogonal complement \(B\), retaining all fermions. Let \(P_N\) be the full rank-\(N\) singlet projector, and \(Q_B\) the frequency-one, mass-\(N\) boundary oscillator occupation. For fixed \(s>0\), define the closed form restriction
\[
L_s=H_{n,m}\otimes1+sQ_B,\qquad
K_s=P_NL_sP_N\big|_{\operatorname{Ran}P_N}.
\tag{1}
\]
For \(k=0\), all rank comparisons are identities and the recovery procedure may be taken to be the identity. The nontrivial filtering and asymptotic parameter choices below assume \(k\ge1\).

Invariant compact smooth functions give a dense form domain on the singlet space. The ambient \(L_s\) is confining and has finite heat trace, so its closed form restriction has compact resolvent. Positivity of the ambient \(H_{n,m}\) follows from the spin-traced supersymmetry identity in [operator-audit.md](operator-audit.md#positivity); no charged-sector dominance is assumed.

Put \(Z_K=\operatorname{Tr}_{\rm singlet}e^{-\beta K_s}\), and let \(Z_N,\rho_N\) denote the actual singlet partition function and Gibbs state. For \(n\ge N/2\), \(n\ge2\),
\[
\boxed{
|\log Z_K-\log Z_N|\le C_{m,I,s}kN,\qquad
D\!\left(\rho_N\middle\|\frac{e^{-\beta K_s}}{Z_K}\right)
\le C_{m,I,s}kN.}
\tag{2}
\]

### Exact coefficient

Use the already proved Haar coefficients
\[
b_H=\frac{2nd_nk}{Nd(d-3)},\qquad
a_H=\frac{n^2d_n}{N^2d}-\frac{b_H}{N},\qquad
c_T=\frac Nn\frac{d_n}{d},\quad
c=\frac nN\frac{d_n}{d},\quad
c_V=\frac nNa_H.
\]
For \(k=0\), interpret \(a_H=1,b_H=0\). With
\[
G(X)=\sum_{I,J}\left[
\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2\right]\ge0,
\]
Haar averaging matrix elements between singlets gives
\[
\boxed{
K_s=c_TT+c_VV+c(F+M)+\frac{nb_H}{4}G(X)
+s\frac bdQ_N
\quad\text{on }\operatorname{Ran}P_N.}
\tag{3}
\]
The last term uses \(P_NQ_BP_N=(b/d)Q_NP_N\). Thus the rank-\(N\) projection cannot simply be moved outside the exponential.

The coefficients obey
\[
c_T\ge c\ge c_V,\qquad
\frac1{64}\le c_V\le1,\qquad
1-c_V\le\frac{7k}{N}.
\tag{4}
\]
For the lower bound, \(d_n/d\ge1/5\), \(n/N\ge1/2\), and \(2k/[n(N^2-4)]\le1/5\) even give \(c_V\ge1/50\) when \(k>0\). For the last bound, use \(1-(n/N)^3\le3k/N\), \(1-d_n/d\le3k/N\), and bound the remaining correction by \(k/N\).

The pointwise fermion estimate implies \(M+F\ge-16d/m^2\). Discarding the nonnegative terms in (3) yields
\[
K_s\ge c_VH-\frac{112}{m^2}kN.
\tag{5}
\]
No equivalence between the form domains of \(K_s\) and \(H\) is asserted: the extra quartic \(G\) can strengthen the domain.

### Pressure comparison

The established actual Gibbs bounds give
\[
\langle T\rangle+\langle V\rangle+\langle M\rangle
+|\langle F\rangle|=O_{m,I}(N^2),\quad
\langle G\rangle\le\langle r^4\rangle=O_{m,I}(N^2),\quad
\langle Q_N\rangle=O_{m,I}(N^2).
\]
For \(V\), use \(H\ge T+V+M/2-32d/m^2\). Hence (3) gives
\[
\left|\operatorname{Tr}\rho_N(K_s-H)\right|
\le C_{m,I,s}kN.
\tag{6}
\]
The fourth radial moment ensures finite \(K_s\) energy. The Gibbs variational principle gives \(\log Z_K\ge\log Z_N-CkN\). Conversely, (5) and min–max imply
\[
Z_K(\beta)\le e^{112\beta kN/m^2}Z_N(\beta c_V).
\]
Integrate the known energy bound on the compact interval from \(\beta/64\) to \(\beta\). Equation (4) gives \(\log Z_N(\beta c_V)-\log Z_N(\beta)\le CkN\), proving the pressure claim. Finally,
\[
D(\rho_N\|e^{-\beta K_s}/Z_K)
=\beta\operatorname{Tr}\rho_N(K_s-H)+\log Z_K-\log Z_N
\]
proves the second part of (2).

## Canonical boundary replacement

Let \(\rho_A,\rho_B\) be the actual marginals. On the existing boundary degrees of freedom set
\[
\sigma_B=\frac{e^{-Q_B}}{Z_B},\qquad
Z_B=(1-e^{-1})^{-9b}2^{8b},\qquad
\tau=\rho_A\otimes\sigma_B.
\tag{7}
\]
All boundary fermions are retained. Araki–Lieb and the actual boundary moment and entropy estimates give
\[
\begin{aligned}
D(\rho_N\|\tau)
&=S(\rho_A)-S(\rho_N)+\langle Q_B\rangle+\log Z_B\\
&\le S(\rho_B)+\langle Q_B\rangle+\log Z_B\\
&\le C_{m,I}kN=:D_0.
\end{aligned}
\tag{8}
\]
The actual Gibbs entropy is finite by the nearby-temperature heat estimates and finite energy; boundary entropy is controlled by oscillator occupation, and corner entropy by Araki–Lieb. Heat-trace finiteness at one isolated temperature would not suffice.

Projecting onto full singlets, with a failure flag for the complement, is a channel fixing \(\rho_N\). Thus
\[
D(\rho_N\|P_N\tau P_N)\le D_0,\qquad
\boxed{\operatorname{Tr}(P_N\tau)\ge e^{-D_0}.}
\tag{9}
\]
For subnormalized \(\sigma\), write \(D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)\). Normalizing \(P_N\tau P_N\) proves the second bound.

### Global filtering theorem

Let \(\{\Pi_E\}\) be the finite-dimensional eigenspace projectors of the actual \(H\) on singlets, and put
\[
\sigma=\mathcal D_H(P_N\tau P_N),\qquad
\mathcal D_H(X)=\sum_E\Pi_EX\Pi_E.
\tag{10}
\]
Countable energy dephasing is a trace-norm channel. Keep \(\sigma\) subnormalized: its missing trace already represents projection failure. Data processing gives
\[
D(\rho_N\|\sigma)\le D_0,\qquad
[\sigma,H]=[\sigma,\rho_N]=0.
\tag{11}
\]
For \(0<\delta<1\), set
\[
t=e^{(D_0+1)/\delta},\qquad
P=\mathbf1_{\{\rho_N>t\sigma\}},\qquad
R=P_N-P,\qquad p=\operatorname{Tr}(P\rho_N).
\tag{12}
\]
Binary data processing, with the failure mass included in the complement, gives
\[
D(\rho_N\|\sigma)
\ge p\log t+(1-p)\log(1-p)
\ge p\log t-\frac1e.
\]
Here \(\operatorname{Tr}(P\sigma)\le p/t\), and the complementary reference probability is at most one. Therefore \(p\le\delta\).

The commuting spectral calculus defines a bounded contraction
\[
F=\sqrt{\rho_N/(t\sigma)}\,R,\qquad
F\sigma F^*=\frac{R\rho_N}{t},
\tag{13}
\]
with zero on null spaces. Full singlet projection, energy dephasing, and this filter consequently have **total** success probability
\[
\boxed{
p_{\rm succ}\ge(1-\delta)
e^{-(C_{m,I}kN+1)/\delta}.}
\tag{14}
\]
No additional projection-probability factor multiplies this expression. The output is exactly
\[
\rho_R=\frac{Re^{-\beta H}}{Z_R},\qquad
Z_R=(1-p)Z_N,
\]
and hence
\[
\boxed{
S(\rho_R)-\beta\operatorname{Tr}\rho_RH
=\log Z_R\ge\log Z_N+\log(1-\delta).}
\tag{15}
\]
At \(\delta=1/2\), the dimensionless variational loss is at most \(\log2\), the logarithmic success cost is \(O(kN)\), and output energy is at most twice the original energy.

For \(0<\delta\le1/2\), the established \(\langle H^2\rangle=O(N^4)\) additionally implies
\[
|\operatorname{Tr}\rho_RH-\operatorname{Tr}\rho_NH|
+|S(\rho_R)-S(\rho_N)|
\le C_{m,I}\sqrt\delta\,N^2.
\tag{16}
\]
Use \(\operatorname{Tr}(P\rho_NH)\le\sqrt p\,\sqrt{\langle H^2\rangle}\) and \(S(\rho_R)=\beta E_R+\log Z_R\). If \(k/N\to0\), the choice \(\delta=(k/N)^{2/3}\) makes both the normalized logarithmic success cost and the separate energy and entropy density errors \(O((k/N)^{1/3})\).

This procedure uses the actual rank-\(N\) Hilbert space and its existing boundary modes. It is not a boundary-local operation or a lower-rank map: energy dephasing and (13) depend on the full interacting Hamiltonian and state. Their existence cannot replace a comparison with \(Z_{n,m}^{s}\).

## Conditional thermalization

Under the embedded \(SU(n)\), write
\[
\rho_A=\bigoplus_\lambda p_\lambda
\frac{1_{V_\lambda}}{d_\lambda}\otimes\sigma_\lambda,\qquad
\gamma_\lambda=\frac{e^{-\beta H_{n,m,\lambda}}}
{Z_{n,m,\lambda}^{\rm mult}},\qquad
R_A=\sum_\lambda p_\lambda D(\sigma_\lambda\|\gamma_\lambda).
\]
Let \(\mathcal P\) pinch the global state in its paired corner/boundary charge label; let \(\omega_\lambda\) be the conditional state on the two multiplicity spaces. Set
\[
C=S(\mathcal P\rho_N)-S(\rho_N),\qquad
I_{\rm mult}=\sum_\lambda p_\lambda
I(\mathcal M_{A,\lambda}:\mathcal M_{B,\bar\lambda})_{\omega_\lambda},
\]
\[
\Delta E=\operatorname{Tr}\rho_AH_{n,m}
-\operatorname{Tr}\rho_NH_{N,m}.
\]
Exact carrier entropy bookkeeping gives
\[
\begin{aligned}
\sum_\lambda p_\lambda
\log\frac{Z_{n,m,\lambda}^{\rm mult}}{d_\lambda Z_{n,m}^{s}}
={}&\log Z_N-\log Z_{n,m}^{s}
-S(\rho_B)-\beta\Delta E\\
&+C+I_{\rm mult}+R_A.
\end{aligned}
\tag{17}
\]
Here \(0\le C+I_{\rm mult}\le2S(\rho_B)\); the same Haar calculation as (6) gives \(|\Delta E|\le CkN\). Thus
\[
\sum_\lambda p_\lambda
\log\frac{Z_{n,m,\lambda}^{\rm mult}}{d_\lambda Z_{n,m}^{s}}
=\log Z_N-\log Z_{n,m}^{s}+R_A+O_{m,I}(kN).
\tag{18}
\]
The conditional thermalization defect has a positive sign. Entropy bookkeeping alone does not bound it above.

A positive trace formulation separates the missing steps. Let \(P_H\) project onto singlets of the embedded \(SU(n)\) **acting on both \(A\) and \(B\)**, and set
\[
Z_J=\operatorname{Tr}(P_Ne^{-\beta L_s}),\qquad
Z_H=\operatorname{Tr}(P_He^{-\beta L_s})
=\sum_\lambda Z_{A,\lambda}^{\rm mult}Z_{B,\bar\lambda}^{\rm mult}.
\tag{19}
\]
The boundary trace is for \(sQ_B\). Scalar Jensen on eigenvectors of \(K_s\), followed by \(P_N\le P_H\), proves
\[
Z_K\le Z_J\le Z_H.
\tag{20}
\]
Define
\[
\mathcal J=\log(Z_J/Z_K)\ge0,\qquad
\mathcal G=\log(Z_H/Z_J)\ge0.
\tag{21}
\]
The Gibbs state of \(L_s\) on \(P_H\) has charge weights
\(q_\lambda=Z_{A,\lambda}^{\rm mult}Z_{B,\bar\lambda}^{\rm mult}/Z_H\).
Relative entropy to it decomposes exactly as
\[
C+I_{\rm mult}+R_A+R_B+D(p\|q)
=\beta\operatorname{Tr}\rho_N(L_s-H)+\log Z_H-\log Z_N,
\tag{22}
\]
where \(R_B\) is the analogous nonnegative conditional boundary thermalization defect. Equations (2) and (6) imply
\[
\boxed{R_A\le C_{m,I,s}kN+\mathcal J+\mathcal G.}
\tag{23}
\]
The comparison state in (22) is generally only an embedded-\(SU(n)\) singlet. This is why (2) used \(K_s\) on full rank-\(N\) singlets. Bounding the two gaps in (21) remains an additional problem.

## Reduced sector target

The actual charge moments allow a narrower target than all-sector dominance. For \(R>0\), put
\[
a_\lambda=\log\frac{Z_{n,m,\lambda}^{\rm mult}}
{d_\lambda Z_{n,m}^{s}},\qquad
A_n(R)=\sup_{C_2(\lambda)\le R}(a_\lambda)_+.
\]
The established fixed-mass ambient and singlet pressure bounds imply \(a_\lambda\le B_{m,I}n^2\). The actual corner Casimir moment therefore gives
\[
\sum_\lambda p_\lambda a_\lambda
\le A_n(R)+C_{m,I}n^2\frac{kN^2}{R}.
\tag{24}
\]
Together with the weighted rank inequality,
\[
p_N-\frac{n^2}{N^2}p_n
\le\frac{A_n(R)}{N^2}
+C_{m,I}\left(\frac{k}{N}+\frac{kN^2}{R}\right).
\tag{25}
\]
For \(k=o(N)\), \(R=N^3\sqrt{k/N}\) confines the missing estimate to \(C_2=o(N^3)\), with error \(O(\sqrt{k/N})\).

An alternative, for \(\tau>0\), is the ambient soft Gauss trace
\[
Z_{n,\tau}=\operatorname{Tr}e^{-\beta H_{n,m}-\tau C_2}.
\]
Its character decomposition gives
\[
a_\lambda\le
\log\frac{Z_{n,\tau}}{Z_{n,m}^{s}}
+\tau C_2(\lambda)-2\log d_\lambda,
\]
and hence
\[
\boxed{
\log Z_N\le\log Z_{n,\tau}
+C_{m,I}kN+C_{m,I}\tau kN^2.}
\tag{26}
\]
Recovery \(\log(Z_{n,\tau_n}/Z_{n,m}^{s})=o(n^2)\) with \(\tau_nk_n\to0\) would close this sector step. A prospective scale is \(\tau_n=\eta_n/n\), \(\eta_n\to\infty\), \(\eta_nk_n/n\to0\). Current bounds do not prove recovery there: the crude full/singlet trace ratio is \(e^{O(n^2)}\), and the smallest nontrivial center-neutral Casimir is \(2n\), so this comparison only certifies recovery at \(\tau_n\) of order \(n\). The corner penalty in (26) is then too large.

## Audit and remaining step

The [independent audit](conditional-rank-review.md) passes equations (1)–(26). It checks the full-singlet compressed coefficients, the lower form comparison (5), the form-domain passage, and identities (17)–(23). The filtering proof received two independent reviews of the subnormalized projection, countable energy dephasing, likelihood threshold, support, and total success probability. The soft-penalty calculation was derived separately; it is stated only as a reduction, not a recovery theorem.

These results control actual Gibbs correlations and a genuine full-singlet compressed Hamiltonian. They do not supply a local physical neutralizer, a low-Casimir charged-excess bound, or a multiplicative-rank subadditivity relation. Even closing the sector comparison in (25) or (26) would still require a rank argument forcing equality of the limiting envelopes; adjacent \(O(1/N)\) pressure increments are insufficient.
