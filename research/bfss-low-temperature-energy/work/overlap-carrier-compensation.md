# Overlap carrier compensation

The two off-diagonal overlap gaps in the actual Gibbs rank comparison necessarily compensate a positive fraction of the corner carrier entropy and its conditional multiplicity correlation. The fraction is explicit at every pair of ranks and stays positive when their ratio tends to any fixed value in \((0,1)\). The error comes only from the corner Cartan entropy and is uniformly \(O(1/n)\) after normalization.

The new step is a biased cover of the color pairs. Conditional entropy may have either sign; the ordered chain argument below preserves that sign and uses only strong subadditivity. Full singlet support then identifies the correlation being compensated. Keeping the exact joint relative entropy gives a stronger remaining Gibbs estimate, but the fraction obtained here is not enough by itself to prove pressure convergence.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The notation and actual-state inputs come from [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md), [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), and [charge carrier tail](charge-carrier-tail.md). The [independent review](overlap-carrier-compensation-review.md) checks the biased cover, signed conditional chain, physical CAR restrictions, and joint relative-entropy corollary.

## Setup

Fix \(m>0\), a compact positive inverse-temperature interval \(I\), and the actual full-singlet Gibbs state \(\rho=\rho_{N,m,\beta}\). For \(N>n\ge2\), put

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
k=N-n,\qquad x=\frac nN,\qquad
\alpha=\frac{d_n}{d},\qquad
\gamma=\frac{n(n-1)}{N(N-1)}.
\tag{1}
\]

Use the occupation constant and entropy allowance of the entropy-gap source:

\[
\langle Q_N\rangle_\rho\le A_QN^2,\qquad
\Lambda=9g(4A_Q/27)+8\log2,\qquad
g(u)=(1+u)\log(1+u)-u\log u.
\tag{2}
\]

Every real color subspace \(L\) of dimension \(b\) obeys \(S(\rho_L)\le\Lambda b\). The constant is independent of both ranks and of \(\beta\in I\), but depends on the fixed positive mass.

Fix a set \(A_0\) of \(n\) matrix indices, and write \(C_0=A_0^c\), of size \(k\). Let \(\mathscr E\) be the set of unordered pairs of distinct indices. For \(T\subset\mathscr E\), let \(E_T\) be the corresponding real off-diagonal color space, grouping the two real color directions of each complex matrix entry. Let \(D\) be the full traceless diagonal color space. Define

\[
\begin{aligned}
\mathscr A&=\binom{A_0}{2},&
\mathscr C&=\binom{C_0}{2},&
\mathscr X&=\{\{i,j\}:i\in A_0,\ j\in C_0\},\\
\mathscr B&=\mathscr C\sqcup\mathscr X
=\mathscr E\setminus\mathscr A,&
D&=D_A\oplus D_B,&
\dim D_A&=n-1,\quad \dim D_B=k.
\end{aligned}
\tag{3}
\]

Thus the actual corner and its complete color complement are \(A=D_A\oplus E_{\mathscr A}\) and \(B=D_B\oplus E_{\mathscr B}\). All their bosonic and fermionic species are retained.

For the fixed state, set

\[
\begin{aligned}
f(T)&=S(E_T\mid D),&
J_E&=f(\mathscr A)-\gamma f(\mathscr E),\\
J_C&=I(E_{\mathscr A}:D_B\mid D_A),&
J&=J_E+J_C,&
h&=S(D_A)\le\Lambda(n-1).
\end{aligned}
\tag{4}
\]

These are exactly the two gaps of the entropy-gap source. Any permutation of matrix indices is implemented by an \(SU(N)\) conjugation, after multiplying its permutation matrix by a scalar phase if needed. It preserves \(D\) and maps each pair space to the corresponding pair space, with possible internal orthogonal rotations. Gauge invariance therefore makes \(f(\binom{S}{2})\) the same for every \(n\)-element index set \(S\), and makes the conditional mutual information defining \(J_C\) independent of the chosen corner.

All entropies are finite by (2). The set function \(f\) is normalized and submodular, but need not be nonnegative or monotone. Each chain or strong-subadditivity inequality below applies to physical CAR restrictions: the even Gibbs state permits a contiguous tensor ordering for the particular disjoint regions in that inequality. There is no assumption that one fixed ordering identifies every noncontiguous CAR restriction simultaneously.

## Coefficient

Choose any integer

\[
\max\{1,n-k\}\le\ell\le n-1,\qquad M=k+\ell,
\tag{5}
\]

and define

\[
\begin{aligned}
u&=\frac{\ell(\ell-1)}{M(M-1)},&
w&=\frac{\ell(n-1)}{M(M-1)},&
v&=\frac{n(n-1)}{M(M-1)},\\
c&=w-u=\frac{\ell(n-\ell)}{M(M-1)},&
\phi&=\frac{c}{1+c},&
\vartheta&=\frac{\alpha}{\gamma}\phi.
\end{aligned}
\tag{6}
\]

The interval in (5) is nonempty, \(M\ge n\ge2\), and \(0\le u\le w\le v\le1\), with \(c>0\). The proof below also gives

\[
0<\phi\le\gamma,\qquad 0<\vartheta\le\alpha<1.
\tag{7}
\]

Let \(p_\lambda\) be the actual corner charge distribution, \(d_\lambda=\dim V_\lambda\), \(L_A=\sum_\lambda p_\lambda\log d_\lambda\), and let \(C_{\mathrm{ch}}\) and \(I_{\mathrm{mult}}\) have the conventions of the entropy-gap source. The theorem is

\[
\boxed{
\begin{aligned}
\frac{J}{\gamma d}
\ge{}&
\frac{\vartheta}{d_n}
\left(2L_A+I_{\mathrm{mult}}+H(p)+C_{\mathrm{ch}}-2h\right)
+\frac{1-\phi}{\gamma d}J_C\\
\ge{}&
\vartheta\,\frac{2L_A+I_{\mathrm{mult}}}{d_n}
-\frac{2\vartheta\Lambda}{n+1}.
\end{aligned}
}
\tag{8}
\]

In particular the additive error is at most \(2\Lambda/(n+1)\), uniformly over all \(N>n\). The positive coefficient is allowed to depend on the two ranks. No lower bound on \(n/N\) is required for (8).

## Biased cover

First choose an \(\ell\)-element set \(T_0\subset A_0\) uniformly. Conditional on \(T_0\), choose an \(n\)-element set \(S\subset T_0\cup C_0\) uniformly. The pool has size \(M\ge n\). The inclusion probability for a fixed pair \(e\) is

\[
\Pr\!\left\{e\in\binom S2\right\}
=
\begin{cases}
\displaystyle
\frac{\ell(\ell-1)}{n(n-1)}
\frac{n(n-1)}{M(M-1)}=u,
&e\in\mathscr A,\\[6pt]
\displaystyle
\frac{\ell}{n}\frac{n(n-1)}{M(M-1)}=w,
&e\in\mathscr X,\\[6pt]
\displaystyle
\frac{n(n-1)}{M(M-1)}=v,
&e\in\mathscr C.
\end{cases}
\tag{9}
\]

This law is deliberately not uniform over all \(n\)-element subsets. Nevertheless permutation invariance gives \(f(\binom S2)=f(\mathscr A)\) for every subset in its support. This is the reason a biased cover can estimate the original \(J_E\).

Order all pair factors by putting \(\mathscr C\) first, then \(\mathscr X\), then \(\mathscr A\). For any selected pair set \(F\), the conditional chain rule and strong subadditivity give

\[
\begin{aligned}
f(F)
&=\sum_{e\in F}
S(E_e\mid D,E_{F\cap\mathscr E_{<e}})\\
&\ge\sum_{e\in F}
S(E_e\mid D,E_{\mathscr E_{<e}}).
\end{aligned}
\tag{10}
\]

Here \(E_e\) denotes the complete factor for one unordered pair. Averaging (10) using (9), the three contiguous chain segments telescope exactly:

\[
\begin{aligned}
f(\mathscr A)
&\ge
v f(\mathscr C)
+w\bigl[f(\mathscr B)-f(\mathscr C)\bigr]
+u\bigl[f(\mathscr E)-f(\mathscr B)\bigr]\\
&=
u f(\mathscr E)+c f(\mathscr B)
+(v-w)f(\mathscr C).
\end{aligned}
\tag{11}
\]

No conditional entropy has been discarded or assumed positive. In particular the order of these three segments matters.

Put

\[
\delta=\frac{k(k-1)}{N(N-1)}.
\tag{12}
\]

The ordinary conditional Shearer inequality for all \(k\)-element principal index subsets, together with permutation invariance, gives

\[
f(\mathscr C)\ge\delta f(\mathscr E).
\tag{13}
\]

For \(k=1\), both sides of (13) are zero: \(\mathscr C\) is empty and \(\delta=0\). Thus no denominator involving \(k-1\) is needed. Since \(v-w\ge0\), substitution of (13) into (11) is valid even when \(f(\mathscr E)<0\).

Counting the expected number of selected pairs gives the exact relation

\[
\begin{aligned}
\gamma
&=u\gamma+w\,\frac{2nk}{N(N-1)}+v\delta\\
&=u+c(1-\gamma)+(v-w)\delta.
\end{aligned}
\tag{14}
\]

Define \(I_0=I(E_{\mathscr A}:E_{\mathscr B}\mid D)\). Subtracting \(\gamma f(\mathscr E)\) from (11), and using (13)–(14), now proves

\[
\begin{aligned}
J_E
&\ge c\bigl[f(\mathscr B)-(1-\gamma)f(\mathscr E)\bigr]
=c(I_0-J_E),\\
\boxed{\quad J_E\ge\phi I_0.\quad}
\end{aligned}
\tag{15}
\]

Also (14) implies \(\gamma-c(1-\gamma)=u+(v-w)\delta\ge0\), hence \(\phi\le\gamma\). This proves (7) and the first new comparison.

For \(k\le n\), retaining the complementary cover gap improves this coefficient. Write \(J_k=f(\mathscr C)-\delta f(\mathscr E)\). Before discarding it, the same argument gives
\[
(1+c)J_E\ge cI_0+(v-w)J_k.
\]
Conditional Shearer for all \(k\)-element subsets inside the fixed \(n\)-element corner, still conditioning on the same full \(D\), gives
\[
f(\mathscr C)\ge\frac{\delta}{\gamma}f(\mathscr A),
\qquad J_k\ge\frac{\delta}{\gamma}J_E
\quad(1\le k\le n).
\]
Permutation invariance identifies every smaller clique entropy in this cover with \(f(\mathscr C)\). The endpoints \(k=1\) and \(k=n\) are included. Using (14), the remaining positive coefficient is
\[
1+c-\frac{(v-w)\delta}{\gamma}=\frac w\gamma>0.
\]
Consequently the stronger conclusion is
\[
J_E\ge\psi I_0,\qquad
\psi=\frac{\gamma c}{w}
=\gamma\frac{n-\ell}{n-1},\qquad
\phi\le\psi\le\gamma.
\]
When \(k\le n\), every subsequent comparison using \(\phi,\vartheta\), including (8), (17), (25), and (29), therefore also holds with \(\phi\) replaced by \(\psi\) and \(\vartheta\) by \(\alpha\psi/\gamma\). For \(k>n\) this nested cover has the wrong direction, and only the original coefficient is used.

## Singlet compensation

The exact mutual-information chain for the physical corner and its complete complement is

\[
I(A:B)=I(D_A:B)+J_C+I_0.
\tag{16}
\]

Consequently (15) and the retained second gap give

\[
\begin{aligned}
J_E+J_C
&\ge\phi I(A:B)+(1-\phi)J_C-\phi I(D_A:B)\\
&\ge\phi\bigl[I(A:B)-2h\bigr]+(1-\phi)J_C.
\end{aligned}
\tag{17}
\]

The second line uses \(I(D_A:B)\le2S(D_A)\), justified by finite entropy and the Araki–Lieb inequality. Only the corner Cartan entropy is spent. In particular no estimate \(I(A:B)-I_0\le2S(D)\) is assumed.

Full singlet support gives the exact cut identity

\[
I(A:B)=H(p)+2L_A+C_{\mathrm{ch}}+I_{\mathrm{mult}},
\qquad C_{\mathrm{ch}}\ge0,\quad I_{\mathrm{mult}}\ge0.
\tag{18}
\]

The charge-coherence term is retained; full singlet support does not imply that the density is corner-charge diagonal. Substituting (18) into (17), dividing by \(\gamma d\), and using
\(\phi/(\gamma d)=\vartheta/d_n\) and \(h\le\Lambda(n-1)\), proves both lines of (8).

## Fixed rank ratio

A simple choice for the base coefficient \(\phi=c/(1+c)\), valid at every pair of ranks, is

\[
\ell=\max\{\lfloor n/2\rfloor,n-k\}.
\tag{19}
\]

If \(n,N\to\infty\) with \(n/N\to x\in(0,1)\), then \(\alpha/\gamma\to1\), and (6), (19) give

\[
\begin{aligned}
c&\longrightarrow c_x=
\begin{cases}
\displaystyle\frac{x^2}{(2-x)^2},&0<x\le2/3,\\[5pt]
\displaystyle\frac{(2x-1)(1-x)}{x^2},&2/3\le x<1,
\end{cases}\\
\vartheta&\longrightarrow\frac{c_x}{1+c_x}>0.
\end{aligned}
\tag{20}
\]

For example, \(x=2/3\) gives \(\vartheta\to1/5\). This is a leading-order compensation, rather than a coefficient vanishing with rank at a fixed ratio. The chosen coefficient tends to zero as the ratio tends to zero or one. At the exact endpoint \(k=1\), (5) forces \(\ell=n-1\), giving \(c=1/n\), \(\phi=1/N\), and \(\vartheta=N/(N^2-1)\). These statements do not assert optimality of the coefficient.

The best base coefficient, before retaining the complementary gap, is also elementary to compute within this two-stage cover family. The derivative of \(c(t)=t(n-t)/[(k+t)(k+t-1)]\) has numerator
\[
-(n+2k-1)t^2-2k(k-1)t+nk(k-1).
\]
Its nonnegative zero is
\[
t_0=\frac{\sqrt{k(k-1)N(N-1)}-k(k-1)}{n+2k-1}.
\]
Clip \(t_0\) to the interval in (5), and test its two adjacent admissible integers. This maximizes \(c\), hence also \(\vartheta\). For \(k=1\), take \(t_0=0\) before clipping. At fixed ratio the optimized limit is
\[
\vartheta_*(x)=
\begin{cases}
\displaystyle\frac{x^2}{(2-x)^2},&0<x\le2-\sqrt2,\\[5pt]
\displaystyle\frac{(2x-1)(1-x)}{3x-1-x^2},
&2-\sqrt2\le x<1.
\end{cases}
\]
Its maximum is \(1/5\), attained at \(x=2/3\). This optimization concerns only the specified cover family; the theorem and its proof require no optimization.

For the strengthened coefficient when \(k\le n\), choose instead \(\ell=\max\{1,n-k\}\). This maximizes \(\psi\) and gives
\[
\psi=
\begin{cases}
\displaystyle\frac{nk}{N(N-1)},&k<n,\\[5pt]
\gamma,&k=n,
\end{cases}
\qquad
\vartheta=\alpha\min\!\left\{1,\frac{k}{n-1}\right\}.
\]
If \(n\ge k\) and \(n/N\to x\in[1/2,1)\), this coefficient tends to \(x(1-x)\). In particular equal halves \(N=2n\) give \(\vartheta=\alpha\to1/4\), which is the maximum limiting coefficient in this strengthened family. This asymptotic maximum is not a bound on every finite-rank coefficient.

## Joint Gibbs remainder

Retain the corner dilation and sector Gibbs states from the earlier comparison. Under the embedded \(SU(n)\), pinch the actual dilated global state only in its corner charge:

\[
\mathcal P_{\mathrm{ch}}(\widetilde\rho_N)
=\bigoplus_\lambda
p_\lambda|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\widehat\eta_\lambda,\qquad
\operatorname{Tr}_B\widehat\eta_\lambda=\widehat\sigma_\lambda,\qquad
\operatorname{Tr}_A\widehat\eta_\lambda=\eta_{B,\lambda}.
\tag{21}
\]

The dilation is unitary and equivariant on the corner. It preserves the charge distribution, the global and \(A:B\) marginal entropies, \(C_{\mathrm{ch}}\), and \(I_{\mathrm{mult}}\). Let

\[
\begin{aligned}
\Gamma_\lambda
&=\frac{e^{-\beta H_{n,m,\lambda}}}{Z_\lambda^{\mathrm{mult}}},
&
R_{\mathrm{sec}}
&=\sum_\lambda p_\lambda
D(\widehat\sigma_\lambda\Vert\Gamma_\lambda),\\
\mathcal T_{N,n}
&=\bigoplus_\lambda
p_\lambda|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\eta_{B,\lambda},
&
R_{\mathrm{joint}}
&=D(\widetilde\rho_N\Vert\mathcal T_{N,n}).
\end{aligned}
\tag{22}
\]

The reference \(\mathcal T_{N,n}\) is used only in relative entropy. It need not be a full rank-\(N\) singlet state, and no full-singlet Gibbs variational principle is applied to it. Its boundary factors may be nonfaithful; the actual state is supported on their supports. The finite countable-charge identities in the relative-entropy source and the finite cut entropies give

\[
\begin{aligned}
R_{\mathrm{joint}}
&=C_{\mathrm{ch}}+
\sum_\lambda p_\lambda
D(\widehat\eta_\lambda\Vert
\Gamma_\lambda\otimes\eta_{B,\lambda})\\
&=C_{\mathrm{ch}}+R_{\mathrm{sec}}+I_{\mathrm{mult}}<\infty.
\end{aligned}
\tag{23}
\]

The first line is the relative-entropy identity for charge pinching; the second is the product-reference chain rule on each pair of multiplicity spaces. Thus (23) concerns the actual global state, including its charge coherence and conditional correlations.

Write \(a_\lambda=\log[Z_\lambda^{\mathrm{mult}}/(d_\lambda Z_n^s)]\), and let \(\mathcal D_{N,x}\) be the exact quartic/Yukawa compression defect of the [degree weighted comparison](degree-weighted-rank-comparison.md#same-parameter-pressure). The retained Gibbs expression is

\[
\mathcal K_{N,n}
=\frac{\sum_\lambda p_\lambda a_\lambda+2L_A-R_{\mathrm{sec}}}{d_n}
+\frac{\beta(1-x)}d
\langle\mathcal D_{N,x}\rangle_{\rho_N}
-\frac{J}{\gamma d}.
\tag{24}
\]

Substitution of the first line of (8), followed by (23), proves the new bound

\[
\boxed{
\begin{aligned}
\mathcal K_{N,n}\le{}&
\frac{
\sum_\lambda p_\lambda a_\lambda
+2(1-\vartheta)L_A
-(1-\vartheta)R_{\mathrm{sec}}
-\vartheta R_{\mathrm{joint}}
-\vartheta H(p)
}{d_n}\\
&+\frac{\beta(1-x)}d
\langle\mathcal D_{N,x}\rangle_{\rho_N}
+\frac{2\vartheta\Lambda}{n+1}
-\frac{1-\phi}{\gamma d}J_C.
\end{aligned}
}
\tag{25}
\]

Every relative entropy in (25) has a nonpositive coefficient, since \(0<\vartheta<1\). This explicitly combines part of the carrier cost with a relative entropy retaining the actual boundary multiplicity state, rather than optimizing the corner sectors separately and discarding their correlations.

The exact pressure identity remains \(\Pi_N-\Pi_n=\mathcal K_{N,n}+e_{N,n}\), with the previously proved uniform \(|e_{N,n}|\le C_{m,I}/n\). Equation (25) therefore gives a genuine improved upper bound for that identity; it is not obtained by simply renaming its complete remaining defect. The one-sided actual-probability charge-tail estimate also continues to apply to its reduced numerator:

\[
a_\lambda+2(1-\vartheta)\log d_\lambda
\le a_\lambda+2\log d_\lambda
=\log\frac{d_\lambda Z_\lambda^{\mathrm{mult}}}{Z_n^s}
\le B_{m,I}n^2.
\tag{26}
\]

Together with the actual \(\mathbb E C_\lambda\le c_{m,I}n^3\), this bounds the discarded contribution above \(C_\lambda>rn^3\) by \(B_{m,I}c_{m,I}n^2/r\). It does not bound the absolute value of that tail.

## Boundary-preserving corner map

The joint relative entropy in (25) is compatible with the actual adaptive channel of [Gram cell coupling reduction](gram-cell-coupling-reduction.md#actual-corner-map). Use its finite real invariant partition \(\{\chi_j\}\), conditional corner dilations \(U_{s_j}\), and exterior branch acted on by the identity. All choices are fixed at the original actual corner input before the channel is applied. With \(n\ge3\), write

\[
\begin{aligned}
K_j&=U_{s_j}\chi_j,&
\Phi_A(\sigma)&=\sum_jK_j\sigma K_j^*,&
\sum_jK_j^*K_j&=I,\\
\widetilde\rho_N'&=(\Phi_A\otimes\mathrm{id}_B)(\widetilde\rho_N),&
\sigma'&=\operatorname{Tr}_B\widetilde\rho_N',&
\pi_j&=\operatorname{Tr}(K_j\sigma K_j^*),\qquad
\sigma=\operatorname{Tr}_B\widetilde\rho_N.
\end{aligned}
\tag{27}
\]

Each \(K_j\) commutes with the corner gauge action, so on every isotypic sector it acts as \(I_{V_\lambda}\otimes K_{j,\lambda}\). Completeness holds separately on every sector. Consequently (27) preserves the entire charge law \(p_\lambda\), every invariant carrier \(\Omega_\lambda\), and each conditional boundary state \(\eta_{B,\lambda}\). It can change coherence between charges. The same fixed reference \(\mathcal T_{N,n}\) in (22) is therefore valid before and after the channel.

The output remains in the embedded-\(SU(n)\) singlet support of that reference. Full rank-\(N\) singlet support is not required or asserted for this output. It is used for a relative-entropy comparison, not as a physical rank-\(N\) Gibbs trial state.

Let \(E_A=\operatorname{Tr}\sigma H_{n,m}\), \(E_A'=\operatorname{Tr}\sigma'H_{n,m}\), and let \(R_{\mathrm{sec}}'\), \(R_{\mathrm{joint}}'\) denote the two relative entropies of the outputs, with the same Gibbs factors and joint reference as before. Expanding their logarithms gives the exact identities

\[
\begin{aligned}
R_{\mathrm{sec}}-R_{\mathrm{sec}}'
&=\beta(E_A-E_A')+S(\sigma')-S(\sigma),\\
R_{\mathrm{joint}}-R_{\mathrm{joint}}'
&=\beta(E_A-E_A')
+S(\widetilde\rho_N')-S(\widetilde\rho_N).
\end{aligned}
\tag{28}
\]

In the second line the expectation of every boundary modular term is unchanged, as are all charge probabilities and sector partition-function terms. This is not a replacement of the original boundary Hamiltonian.

All quantities in (28) are finite. The Gram source proves finite corner energy and entropy in every occupied branch and in the output. The boundary marginal is unchanged and has finite entropy; each occupied conditional boundary entropy is finite, and subadditivity then bounds every joint branch entropy. The finite mixture has finite joint entropy. Equation (23), applied on the unchanged conditional boundary supports, gives finite output joint relative entropy as well.

The efficient finite instrument and subsequent mixing give both entropy changes in (28) a lower bound \(-H(\pi)\). Its Stinespring isometry preserves entropy, dephasing the finite outcome increases entropy, and discarding that outcome after the conditional unitaries loses at most \(H(\pi)\). Let \(\mathcal W_{K,\epsilon}\) and \(e_{\mathrm{IMS}}\) be the actual work and localization energy of the Gram source, so that \(E_A-E_A'=\mathcal W_{K,\epsilon}-e_{\mathrm{IMS}}\). Since the two weights sum to one, (28) implies

\[
\boxed{
\begin{aligned}
(1-\vartheta)R_{\mathrm{sec}}+\vartheta R_{\mathrm{joint}}
\ge{}&
(1-\vartheta)R_{\mathrm{sec}}'
+\vartheta R_{\mathrm{joint}}'
+\beta\mathcal W_{K,\epsilon}
-\beta e_{\mathrm{IMS}}-H(\pi),\\
\epsilon=n^{-1}:\qquad
\beta e_{\mathrm{IMS}}+H(\pi)
&\le\beta C_K+45\log n+C_K.
\end{aligned}
}
\tag{29}
\]

Thus the full extracted work enters (25) with coefficient one, even after part of the old sector relative entropy has been combined with the joint term. The new nonnegative output relative entropies can be retained. All original carrier, overlap, and interaction quantities elsewhere in (25) remain evaluated at the original input; they are not simultaneously replaced by output quantities. The normalized allowance in (29) is \(O_{m,I,K}((1+\log n)/n^2)\), uniformly over larger original ranks. No estimate here asserts that this work already controls the remaining leading interaction defect.

## Scope

The biased-cover inequality is valid for any even, permutation-invariant state with the indicated finite entropies. Its application to the actual BFSS Gibbs state uses full singlet support for (18), and the actual fixed-mass occupation theorem for the rank-uniform Cartan error. No independence of color factors, positivity of conditional entropy, charge postselection, or replacement of the Gibbs state is used.

At a fixed nontrivial rank ratio, the two overlap gaps necessarily absorb a positive leading fraction of the carrier entropy and conditional multiplicity correlation. Equation (25) retains the remaining joint Gibbs structure, and (29) extracts the complete adaptive work from its weighted relative entropies with a subplanar allowance. The residual carrier coefficient, charged heat excess, and interaction defect are not bounded here by a vanishing normalized quantity. The result does not prove full-sequence pressure or energy convergence, mass removal, or the prescribed low-temperature power and coefficient.
