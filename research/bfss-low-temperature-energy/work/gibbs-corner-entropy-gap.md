# Gibbs corner entropy gap

The actual Gibbs charge distribution obeys a uniform entropy theorem. If \(n\) colors are retained from rank \(N\), its label entropy and its charge-pinching entropy gain are \(O_{m,I}(n\sqrt{1-n/N})\). After division by \(n^2-1\), both are \(O_{m,I}(1/n)\), uniformly over every \(N\ge n\).

The entropy slack in the degree weighted corner comparison has an exact decomposition into seven nonnegative terms. Five terms have uniformly vanishing normalized size; only the two off-diagonal conditional overlap gaps can contribute at leading order. Retaining the sector relative entropy consequently reduces the actual global pressure criterion to those overlap gaps, the carrier entropy, and the interaction defect. No estimate of their remaining combined sign is proved here.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and [degree weighted rank comparison](degree-weighted-rank-comparison.md) were read. The exact charge Casimir average and the actual Gibbs oscillator moment come from [Interacting rank control](interacting-rank-control.md). The charge-coherence convention agrees with [Conditional rank recovery](conditional-rank-recovery.md). The exact ambient relative-entropy consolidation is recorded in [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md). All identities, the seven nonnegative terms, and the uniform Gibbs label bound pass the [independent review](gibbs-corner-entropy-gap-review.md).

## Setup

Fix \(m>0\) and a compact positive inverse-temperature interval \(I\). Let \(\rho=\rho_N\) be the actual full-singlet Gibbs density, embedded in the ambient rank-\(N\) Hilbert space. For \(N>n\ge2\), use

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
k=N-n,\qquad x=\frac nN,\qquad
\alpha=\frac{d_n}{d},\qquad
\gamma=\frac{n(n-1)}{N(N-1)}.
\tag{1}
\]

The source occupation estimate supplies \(A_Q>0\) with \(\langle Q_N\rangle\le A_QN^2\). Enlarge \(A_Q\) if necessary to make it positive, and set

\[
u_*=\frac{4A_Q}{27},\qquad
\Lambda=9g(u_*)+8\log2,\qquad
g(u)=(u+1)\log(u+1)-u\log u,\qquad
\varepsilon_{N,n}=\Lambda\left(1+\frac{Nk}{n}\right).
\tag{2}
\]

Every real color subspace \(L\) of dimension \(b\) has finite entropy and obeys \(S(\rho_L)\le\Lambda b\). This follows from the exact occupation identity \(\langle Q_L\rangle=b\langle Q_N\rangle/d\), the bosonic maximum-entropy bound, and the \(8b\) complex fermion modes.

Write \(S_N=S(\rho)\), and let \(S_A\) be the entropy of a principal \(\mathfrak{su}(n)\) corner. The full entropy slack is

\[
R_{N,n}
=\alpha^{-1}S_A+\varepsilon_{N,n}-S_N.
\tag{3}
\]

The seven-term identity below only needs evenness, gauge invariance, and the finite occupation bound. Its later charge and Casimir statements use support on the full singlet space and the actual Gibbs moments.

## Gap definition

Split the real color space into its traceless diagonal Cartan space \(D\) and off-diagonal space \(E\). For a uniformly chosen \(n\)-element matrix-index subset \(S\), let \(D_S\) and \(E_S\) be the Cartan and off-diagonal spaces of its principal corner. Put \(D_S^\perp=D\ominus D_S\). Permutation invariance makes the entropies
\[
h=S(\rho_{D_S}),\qquad S_A=S(\rho_{D_S\oplus E_S})
\]
independent of \(S\).

As in the degree weighted source, append one pure identity-color oscillator and fermion factor for the entropy calculation only, and rotate \(D\) together with it into the \(N\) diagonal color factors \(Z_1,\ldots,Z_N\). Let \(Z_S\) denote the diagonal factors with indices in \(S\). Orthogonal color rotation decomposes \(Z_S=D_S\oplus t_S\), where \(t_S\) is its unit trace direction. The extended density is denoted by \(\widetilde\rho\), and
\[
S(\widetilde\rho_{Z_1\cdots Z_N})=S(\rho_D),\qquad
\tau=S(\widetilde\rho_{t_S})\le\Lambda.
\]
The notation for each entropy or mutual information below determines whether it is evaluated in \(\rho\) or \(\widetilde\rho\).

Use \(I(A:B\mid C)=S(AC)+S(BC)-S(C)-S(ABC)\). Define four nonnegative gaps:

\[
\begin{aligned}
J_E&=\mathbb E_S S(E_S\mid D)-\gamma S(E\mid D),\\
J_C&=\mathbb E_S I(E_S:D_S^\perp\mid D_S),\\
J_D&=\mathbb E_S S(Z_S)-xS(D),\\
J_M&=\mathbb E_S I(D_S:t_S).
\end{aligned}
\tag{4}
\]

The \(E\) cover has exact coverage \(\gamma\), and the diagonal cover has exact coverage \(x\). Thus \(J_E\) and \(J_D\) are nonnegative by conditional and unconditional Shearer, respectively. The other two are conditional mutual information and mutual information.

These are finite quantities. Every subsystem in (4) is a finite-dimensional color subspace, although its bosonic Hilbert space is infinite-dimensional. Its oscillator occupation is finite, so all its entropies are finite. The same holds after adding the decoupled vacuum. Strong subadditivity applies to the physical CAR restrictions: for each individual inequality one can choose a contiguous ordering of its three disjoint regions, use evenness to identify the required CAR marginals with tensor marginals in that ordering, and attach the bosonic factors. No one fixed ordering is assumed to work for every noncontiguous subsystem.

## Chain expression

Choose an order of the off-diagonal real color factors. Let \(E_{<i}\) be the preceding factors. Chain rule gives the exact formula

\[
J_E
=\mathbb E_S
\sum_{i\in E_S}
I\!\left(
i:E_{<i}\setminus E_S
\;\middle|\;
D,E_{<i}\cap E_S
\right).
\tag{5}
\]

Indeed each summand is \(S(i\mid D,E_{<i}\cap E_S)-S(i\mid D,E_{<i})\). Every \(i\) occurs with probability \(\gamma\), so the second terms sum to \(\gamma S(E\mid D)\).

Order the \(N\) diagonal factors by matrix index. The second cover has the analogous exact expression

\[
J_D
=\mathbb E_S
\sum_{i\in S}
I\!\left(
Z_i:Z_{<i}\setminus Z_S
\;\middle|\;
Z_{<i}\cap Z_S
\right).
\tag{6}
\]

Empty subsystems contribute zero. The sums in (5)–(6) depend on the chosen chain order term by term, but their totals equal the order-independent gaps in (4).

## Seven term identity

With the preceding definitions,

\[
\boxed{
\begin{aligned}
R_{N,n}
={}&\gamma^{-1}J_E
+\gamma^{-1}J_C
+x^{-1}J_D
+x^{-1}J_M\\
&+(\gamma^{-1}-x^{-1})h\\
&+x^{-1}(\Lambda-\tau)\\
&+(\gamma^{-1}-\alpha^{-1})(\Lambda d_n-S_A).
\end{aligned}
}
\tag{7}
\]

All seven displayed summands are nonnegative. Besides (4), this uses \(h\ge0\), \(\tau\le\Lambda\), \(S_A\le\Lambda d_n\), and the positive coefficients

\[
\gamma^{-1}-x^{-1}=\frac{Nk}{n(n-1)},\qquad
(\gamma^{-1}-\alpha^{-1})d_n=\frac{(N-1)k}{n}.
\tag{8}
\]

To verify (7), first retain equality at each step of the original entropy proof:

\[
\begin{aligned}
S_A-h
&=\gamma(S_N-S(D))+J_E+J_C,\\
J_D&=h+\tau-J_M-xS(D).
\end{aligned}
\tag{9}
\]

Eliminating \(S(D)\) yields

\[
\gamma^{-1}S_A-S_N
=\gamma^{-1}(J_E+J_C)
+x^{-1}(J_D+J_M)
+(\gamma^{-1}-x^{-1})h
-x^{-1}\tau.
\tag{10}
\]

Finally, \(\varepsilon_{N,n}=\Lambda[x^{-1}+(\gamma^{-1}-\alpha^{-1})d_n]\). Substituting this equality in (3) proves (7).

## Occupation deficit

The last two gaps also have exact relative-entropy expressions. For \(b\) real color modes, let \(\Omega_b\) be the product of \(9b\) mass-\(N\), frequency-one bosonic thermal states with mean occupation \(u_*\) and the maximally mixed state on \(8b\) complex fermionic modes. With \(\kappa=\log(1+1/u_*)\),

\[
\Omega_b=\mathcal Z_b^{-1}e^{-\kappa Q_b}\otimes1_{\mathrm F},
\qquad
\log\mathcal Z_b
=9b\log(1+u_*)+8b\log2.
\tag{11}
\]

For a state \(\omega\) on these modes with finite entropy and occupation, direct expansion of relative entropy gives

\[
\Lambda b-S(\omega)
=D(\omega\Vert\Omega_b)
+\kappa\,[9bu_*-\langle Q_b\rangle_\omega].
\tag{12}
\]

For \(\omega=\rho_A\), \(b=d_n\), the occupation allowance in brackets is nonnegative. It is also nonnegative for \(\omega=\widetilde\rho_{t_S}\), \(b=1\), because the vacuum extension gives \(\langle Q_{t_S}\rangle=(1-x)\langle Q_N\rangle/d\le4A_Q/3=9u_*\). Thus each occupation deficit in (7) is the sum of a genuine relative entropy and a nonnegative unused occupation allowance. The reference in (11) is used only to express an entropy identity; no state or Hamiltonian in the physical comparison is changed.

## Singlet cut identity

Let \(B=A^\perp\) be the full boundary color space. Under the embedded \(SU(n)\), full singlet support lies in \(\bigoplus_\lambda \mathbb C|\Omega_\lambda\rangle\otimes\mathcal M_{A,\lambda}\otimes\mathcal M_{B,\bar\lambda}\), where \(|\Omega_\lambda\rangle\) is the normalized invariant carrier pair. The density may have off-diagonal blocks between distinct corner charges. Pinch only in that charge label:

\[
\rho'=\mathcal P_{\mathrm{ch}}(\rho)
=\bigoplus_\lambda
p_\lambda|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\eta_\lambda,
\qquad
C_{\mathrm{ch}}=S(\rho')-S(\rho).
\tag{13}
\]

The two cut marginals are unchanged by this pinching. Put

\[
\chi_A=H(p)+2\sum_\lambda p_\lambda\log d_\lambda,
\qquad
I_{\mathrm{mult}}
=\sum_\lambda p_\lambda
I(\mathcal M_{A,\lambda}:\mathcal M_{B,\bar\lambda})_{\eta_\lambda}.
\tag{14}
\]

The exact identity, including the charge-coherence term, is

\[
\boxed{
I(A:B)_\rho
=\chi_A+C_{\mathrm{ch}}+I_{\mathrm{mult}},
\qquad
0\le C_{\mathrm{ch}}\le H(p).
}
\tag{15}
\]

For the equality, use \(S_A=H(p)+\sum p_\lambda[\log d_\lambda+S(\eta_{A,\lambda})]\), the corresponding boundary formula, and \(S(\rho')=H(p)+\sum p_\lambda S(\eta_\lambda)\). Nonnegativity of \(C_{\mathrm{ch}}\) is the pinching relative entropy. To prove its upper bound, coherently copy the charge label to a classical record before discarding that record. The record has entropy \(H(p)\), and the triangle inequality bounds the entropy increase by \(H(p)\). Finite charge pinching followed by a limit proves the same statement for countably many labels. The finite corner entropy already implies \(H(p)<\infty\).

Full \(SU(N)\)-singlet support does not imply that \(\rho\) is diagonal in the corner charge. The pinching in (13) preserves the embedded-\(SU(n)\) singlet space but need not preserve the full-\(SU(N)\) singlet space. Therefore its entropy gain cannot be bounded by applying the full-singlet Gibbs variational principle to \(\rho'\) without an additional admissibility argument.

Equation (15) gives another exact expression for the same slack:

\[
\begin{aligned}
R_{N,n}
&=(\alpha^{-1}-1)S_A-S_B
+\chi_A+C_{\mathrm{ch}}+I_{\mathrm{mult}}
+\varepsilon_{N,n},\\
R_{N,n}-\alpha^{-1}\chi_A
&=(\alpha^{-1}-1)(S_A-\chi_A)-S_B
+C_{\mathrm{ch}}+I_{\mathrm{mult}}
+\varepsilon_{N,n}.
\end{aligned}
\tag{16}
\]

The charged entropy \(S_A-\chi_A\) need not be nonnegative. Formula (16) therefore does not by itself compare the seven overlap gaps with the scaled carrier entropy.

## Uniform Gibbs label bound

The exact Haar coefficient gives more information than the rough \(O(kN^2)\) corner Casimir estimate. Let \(C_{\mathrm{so}}=\sum_{a<b}J_{ab}^2\), where \(J_{ab}\) rotates the color index simultaneously in every physical bosonic and fermionic species. The actual Gibbs oscillator moment in the interacting rank source supplies a finite \(C_0=C_{m,I}\) such that

\[
\langle C_{\mathrm{so}}\rangle_{\rho_N}\le C_0N^4,\qquad
\overline C_2:=\sum_\lambda p_\lambda C_2^{(n)}(\lambda)
=\frac{2nd_nk}{Nd(d-3)}
\langle C_{\mathrm{so}}\rangle_{\rho_N}.
\tag{17}
\]

This exact identity uses the full Gauss constraint. It holds for every \(N>n\ge2\), without a lower bound on \(n/N\). Since
\[
\frac{N^4}{(N^2-1)(N^2-4)}\le\frac{81}{40}
\quad(N\ge3),
\]
equation (17) implies

\[
\boxed{
\overline C_2
\le\frac{81}{20}C_0\,n d_n\,\frac{k}{N}.
}
\tag{18}
\]

The rational factor is decreasing with \(N\ge3\), and its maximum is attained at \(N=3\).

To turn this into an entropy bound, write an \(SU(n)\) highest weight as \(\lambda=\sum_{i=1}^{n-1}a_i\omega_i\), with Dynkin labels \(a_i\in\mathbb N_0\). In the prescribed normalization the roots have squared length two and \(C_{\mathrm{ad}}=2n\). If \(\varrho\) is half the sum of the positive roots, then

\[
\begin{aligned}
C_2^{(n)}(\lambda)
&=\|\lambda\|^2+2\langle\lambda,\varrho\rangle\\
&\ge\sum_{i=1}^{n-1}i(n-i)a_i
\ge\frac n2\sum_{i=1}^{n-1}\min(i,n-i)a_i.
\end{aligned}
\tag{19}
\]

Here \(2\langle\omega_i,\varrho\rangle=i(n-i)\), directly from \(\omega_i=e_1+\cdots+e_i-\frac in\sum_{j=1}^n e_j\). At most two Dynkin coordinates have the same value of \(\min(i,n-i)\). Summing over all highest weights, which only enlarges the actual charge support, gives for every \(s>0\)

\[
\begin{aligned}
\log\sum_\lambda e^{-sC_2^{(n)}(\lambda)}
&\le2\sum_{j\ge1}
-\log(1-e^{-snj/2})\\
&\le\frac{2\pi^2}{3sn}.
\end{aligned}
\tag{20}
\]

For the second inequality, expand the logarithm and use \(\sum_{j\ge1}-\log(1-e^{-aj}) =\sum_{\ell\ge1}[\ell(e^{a\ell}-1)]^{-1} \le\pi^2/(6a)\). This argument is uniform in \(n\).

Relative entropy to the probability proportional to \(e^{-sC_2(\lambda)}\), followed by optimization over \(s\), now yields

\[
H(p)
\le s\overline C_2+\frac{2\pi^2}{3sn}
\quad\Longrightarrow\quad
H(p)\le2\pi\sqrt{\frac{2\overline C_2}{3n}}.
\tag{21}
\]

If \(\overline C_2=0\), only the trivial charge has weight and the conclusion follows directly. Combining (15), (18), and (21) proves the uniform actual-Gibbs estimate

\[
\boxed{
0\le C_{\mathrm{ch}}\le H(p)
\le2\pi
\sqrt{\frac{27}{10}C_0\,d_n\,\frac{k}{N}}.
}
\tag{22}
\]

In particular, using \(d_n\ge3n^2/4\),

\[
\sup_{N>n}
\frac{\max\{H(p),C_{\mathrm{ch}}\}}{d_n}
\le
\frac{2\pi}{n}\sqrt{\frac{18}{5}C_0}.
\tag{23}
\]

The case \(N=n\) has only the trivial charge and zero charge-coherence entropy, so it can be included in the supremum. No mass limit or change of inverse temperature is taken in these estimates.

The same theorem makes the cut mutual information quantitative. Write \(L_A=\sum_\lambda p_\lambda\log d_\lambda\). The exact cut identity (15) and (22) give

\[
\boxed{
0\le I(A:B)_\rho-2L_A-I_{\mathrm{mult}}
=H(p)+C_{\mathrm{ch}}
\le4\pi\sqrt{\frac{27}{10}C_0\,d_n\,\frac{k}{N}}.
}
\tag{24}
\]

Thus \(I(A:B)_\rho-2L_A=I_{\mathrm{mult}}+O_{m,I}(n\sqrt{k/N})\), uniformly over all larger ranks. This controls the label and coherence terms without treating the carrier or multiplicity correlation as small.

## Leading entropy gap

Only the first two terms of (7) can contribute at leading normalized order. Set \(J=J_E+J_C\). Then

\[
\boxed{
0\le
\frac{R_{N,n}}{d}-\frac{J}{\gamma d}
\le\frac{2\Lambda}{n}
\qquad(N>n\ge2).
}
\tag{25}
\]

To prove the upper bound, combine three of the remaining nonnegative terms before estimating them. Equation (9) gives
\[
x^{-1}(J_D+J_M+\Lambda-\tau)
=x^{-1}(h+\Lambda-xS(D))
\le\Lambda N,
\]
because \(h\le\Lambda(n-1)\) and \(S(D)\ge0\). The Cartan entropy term is at most \(\Lambda Nk/n\), and the final occupation deficit term is at most \(\Lambda(N-1)k/n\). Therefore their sum divided by \(d\) is at most
\[
\frac{\Lambda}{d}\left[N+\frac{(2N-1)k}{n}\right]
\le\frac{2\Lambda}{n}.
\]
The last inequality follows from \(nN+(2N-1)k=2N^2-N-n(N-1)\le2(N^2-1)\). Nonnegativity follows term by term from (7). In particular, (25) does not assert that \(R_{N,n}/d\) itself tends to zero.

## Reduced Gibbs comparison

Retain the exact sector variational gap of the dilated corner used in the degree weighted source. With \(\widehat\sigma_\lambda\) its multiplicity states, put

\[
\Gamma_\lambda
=\frac{e^{-\beta H_{n,m,\lambda}}}
{Z^{\mathrm{mult}}_{n,m,\lambda}},
\qquad
R_{\mathrm{sec}}
=\sum_\lambda p_\lambda
D(\widehat\sigma_\lambda\Vert\Gamma_\lambda)\ge0,
\qquad
a_\lambda
=\log\frac{Z^{\mathrm{mult}}_{n,m,\lambda}}
{d_\lambda Z^s_{n,m}}.
\tag{26}
\]

All these averaged quantities are finite by the countable-charge argument in the degree weighted source. Expanding the relative entropy gives the exact equality
\[
S_A-\chi_A-\beta\widehat E_A
=\sum_\lambda p_\lambda
\log\frac{Z^{\mathrm{mult}}_{n,m,\lambda}}{d_\lambda}
-R_{\mathrm{sec}}.
\]
Combining it with the definition of \(R_{N,n}\) and the exact dilated corner energy, define

\[
\begin{aligned}
\mathcal K_{N,n}
&=\frac{\sum_\lambda p_\lambda a_\lambda+2L_A-R_{\mathrm{sec}}}{d_n}
+\frac{\beta(1-x)}{d}
\langle\mathcal D_{N,x}\rangle_{\rho_N}
-\frac{J}{\gamma d},\\
\Pi_N-\Pi_n
&=\mathcal K_{N,n}+e_{N,n},\\
e_{N,n}
&=\frac{H(p)}{d_n}
+\frac{\varepsilon_{N,n}}{d}
-\left(\frac{R_{N,n}}d-\frac{J}{\gamma d}\right),
\qquad
\Pi_N=\frac{\log Z^s_{N,m}}{N^2-1}.
\end{aligned}
\tag{27}
\]

Here \(\mathcal D_{N,x}\) is precisely the complete quartic/Yukawa defect of the degree weighted source. The physical inverse temperature, mass, and multiplicity denominator are unchanged. The explicit entropy allowance obeys \(\varepsilon_{N,n}/d\le\Lambda/n\). Equations (23) and (25) therefore imply the uniform error bound

\[
\boxed{
-\frac{2\Lambda}{n}
\le e_{N,n}
\le\frac{K_{\mathrm{label}}+\Lambda}{n},
\qquad
K_{\mathrm{label}}=2\pi\sqrt{\frac{18}{5}C_0}.
}
\tag{28}
\]

For \(N=n\), set \(\mathcal K_{n,n}=e_{n,n}=0\). If \(\sup_{N\ge n}(\mathcal K_{N,n})_+\to0\), then (27)–(28) give a uniform tail bound \(\sup_{N\ge n}\Pi_N\le\Pi_n+o(1)\). Taking \(n\) along a subsequence attaining the finite lower limit proves full-sequence pressure convergence. The prescribed \(N^{-2}\) pressure differs by a uniformly \(O_{m,I}(n^{-2})\) term for \(N\ge n\). Conversely, pressure convergence and the uniform bound \(|e_{N,n}|\le C_{m,I}/n\) imply \(\sup_{N\ge n}(\mathcal K_{N,n})_+\to0\). This is an equivalent reduced criterion; its remaining defect has not been bounded by a vanishing quantity.

## Scope

The normalized explicit allowance \(\varepsilon_{N,n}/d\), the five terms separated in (25), and the actual charge-label entropy divided by \(d_n\) are uniformly \(O(1/n)\) across all larger ranks. Equation (22) also controls the charge-coherence term that is missing from a charge-diagonal cut formula. Thus \(\chi_A=2\sum p_\lambda\log d_\lambda+O_{m,I}(n\sqrt{k/N})\), and the normalized remainder in this statement is uniformly \(O_{m,I}(1/n)\).

Equations (7) and (15) describe different correlations: the first uses overlapping principal corners and the auxiliary diagonal cover, while the second uses one corner and its complete complement. No bound comparing their nonnegative terms strongly enough to force \(R_{N,n}\ge\alpha^{-1}\chi_A-O(N)\), or a corresponding uniform normalized estimate, has been established. The carrier entropy and multiplicity mutual information can therefore remain in the actual pressure comparison. The present identities and label bound do not prove the required combined Gibbs defect is small, pressure convergence, the mass-removal limit, or the low-temperature coefficient.
