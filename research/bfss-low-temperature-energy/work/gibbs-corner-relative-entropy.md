# Gibbs corner relative entropy

The actual Gibbs corner admits an exact consolidation of its charged excess, charge entropy, and sector relative entropy. Retaining the latter and the entropy-comparison slack converts the degree-weighted inequality into an identity. The resulting uniform criterion is equivalent to pressure convergence; the criterion that discards these positive terms imposes additional uniform vanishing conditions. Two lower bounds, obtained from the actual global singlet support and from a soft Casimir penalty, give concrete routes to estimate the retained relative entropy. Neither presently closes the rank comparison.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [degree-weighted comparison](degree-weighted-rank-comparison.md) were read. The latter supplies the entropy estimate and the exact dilated corner energy. All twenty-six equations and the unnumbered support, finiteness, and uniform-criterion arguments pass the [independent review](gibbs-corner-relative-entropy-review.md). All masses are fixed and positive, inverse temperatures lie in a compact subset of \((0,\infty)\), and every Hamiltonian and trace retains the prescribed normalization. No canonical result is changed.

## Exact consolidation

Use the notation of the degree-weighted comparison:

\[
d=N^2-1,\quad d_n=n^2-1,\quad
\alpha=d_n/d,\quad x=n/N,\quad
\widehat\rho_A=\Phi_{N,n}(\rho_N),\quad
\Delta E_{N,n}=(1-x)\langle\mathcal D_{N,x}\rangle_{\rho_N}.
\tag{1}
\]

Here \(\rho_N\) is the actual rank-\(N\) singlet Gibbs state, and \(\Phi_{N,n}\) is partial trace over the deleted color modes followed by the bosonic dilation \(A\mapsto x^{-1/2}A\). It is a trace-preserving channel on a fixed tensor realization of the complete bosonic and fermionic factors. The even states used here have the physical CAR marginals in that realization. Write \(S_A=S(\widehat\rho_A)\), \(S_N=S(\rho_N)\), and \(E_A=\operatorname{Tr}\widehat\rho_AH_{n,m}\). The established energy identity is \(\alpha^{-1}E_A-E_N=\Delta E_{N,n}\).

Suppress \((m,\beta)\) in the partition functions. On the rank-\(n\) ambient space, set

\[
\begin{aligned}
\gamma_n^a&=e^{-\beta H_{n,m}}/Z_n^a,
&L_n&=\log(Z_n^a/Z_n^s),\\
\gamma_\lambda&=e^{-\beta H_{n,m,\lambda}}/Z_\lambda^{\rm mult},
&q_\lambda&=\frac{d_\lambda Z_\lambda^{\rm mult}}{Z_n^a},\\
R_{\rm sec}&=\sum_\lambda p_\lambda
D(\widehat\sigma_\lambda\|\gamma_\lambda),
&D_A&=D(\widehat\rho_A\|\gamma_n^a).
\end{aligned}
\tag{2}
\]

The ambient and corner decompositions use all nonempty charge sectors:

\[
\gamma_n^a=\bigoplus_\lambda q_\lambda
\frac{I_{V_\lambda}}{d_\lambda}\otimes\gamma_\lambda,
\qquad
\widehat\rho_A=\bigoplus_\lambda p_\lambda
\frac{I_{V_\lambda}}{d_\lambda}\otimes\widehat\sigma_\lambda.
\tag{3}
\]

Define \(a_\lambda=\log[Z_\lambda^{\rm mult}/(d_\lambda Z_n^s)]\) and \(\chi_A=H(p)+2\sum p_\lambda\log d_\lambda\), exactly as in the existing comparison. Direct-sum relative entropy gives

\[
\boxed{
D_A=D(p\|q)+R_{\rm sec},\qquad
\sum_\lambda p_\lambda a_\lambda+\chi_A-R_{\rm sec}
=L_n-D_A.
}
\tag{4}
\]

In particular the conditional sector relative entropy has a negative sign in the retained pressure comparison. Replacing the corner multiplicity states by their Gibbs optimizers discards that term.

### Finiteness

All quantities in (4) are finite for the actual corner. Its finite entropy gives, by the direct-sum entropy formula with nonnegative summands,

\[
H(p)+\sum_\lambda p_\lambda\log d_\lambda
+\sum_\lambda p_\lambda S(\widehat\sigma_\lambda)=S_A<\infty.
\tag{5}
\]

Let \(\underline e_n\) be a common lower bound for the ambient Hamiltonian and its sectors. Finite corner form energy and Tonelli applied to \(H_{n,m}-\underline e_n\) give \(\sum p_\lambda|E_\lambda|<\infty\), where \(E_\lambda=\operatorname{Tr}\widehat\sigma_\lambda H_{n,m,\lambda}\). On every occupied sector, the Gibbs variational inequality and the ambient heat trace imply

\[
-\beta E_\lambda
\le\log Z_\lambda^{\rm mult}
\le\log Z_n^a-\log d_\lambda
\le\log Z_n^a.
\tag{6}
\]

Consequently \(\sum p_\lambda|\log Z_\lambda^{\rm mult}|<\infty\), \(\sum p_\lambda|a_\lambda|<\infty\), and \(-\sum p_\lambda\log q_\lambda<\infty\). Each occupied sector has finite entropy and finite form energy, so its Gibbs identity is valid. Summing it gives the finite nonnegative value

\[
R_{\rm sec}
=\beta E_A-\sum_\lambda p_\lambda S(\widehat\sigma_\lambda)
+\sum_\lambda p_\lambda\log Z_\lambda^{\rm mult}.
\tag{7}
\]

The same argument gives \(D_A=\beta E_A-S_A+\log Z_n^a<\infty\). Thus (4) contains no subtraction of infinite quantities. Sectors with \(p_\lambda=0\) contribute zero throughout.

## Retained entropy slack

Put

\[
\varepsilon_{N,n}=\Lambda\left(1+\frac{N(N-n)}n\right),
\qquad
R_{\rm ent}=\alpha^{-1}S_A+\varepsilon_{N,n}-S_N\ge0,
\qquad
\Pi_r=\frac{\log Z_r^s}{r^2-1}.
\tag{8}
\]

The inequality is exactly the proved degree-weighted entropy bound. Substitution of the Gibbs identity and the exact energy identity, without either variational relaxation, yields

\[
\boxed{
\Pi_N-\Pi_n
=\frac{L_n-D_A}{d_n}
+\frac{\beta\Delta E_{N,n}}d
+\frac{\varepsilon_{N,n}}d
-\frac{R_{\rm ent}}d.
}
\tag{9}
\]

Equivalently, the exact unscaled entropy difference \(g=\alpha^{-1}S_A-S_N\) contributes \(-g\) to \(\log Z_N^s-\alpha^{-1}\log Z_n^s\). It is only bounded below by \(-\varepsilon_{N,n}\), rather than being assumed nonnegative.

Let \(B_{N,n}\) be the uncorrected residual defined after equation (18) of the degree-weighted comparison. Equation (4) now gives the exact audit formula

\[
\boxed{
B_{N,n}
=\Pi_N-\Pi_n-\frac{\varepsilon_{N,n}}d
+\frac{R_{\rm sec}}{d_n}+\frac{R_{\rm ent}}d.
}
\tag{10}
\]

For \(N=n\), set \(\varepsilon_{n,n}=R_{\rm ent}=R_{\rm sec}=B_{n,n}=0\). The corner is the original singlet Gibbs state, \(D_A=L_n\), and all identities reduce to zero. For \(N>n\), the established bound is \(0\le\varepsilon_{N,n}/d\le\Lambda/n\).

Define the corrected residual

\[
\begin{aligned}
C_{N,n}
&=B_{N,n}-\frac{R_{\rm sec}}{d_n}-\frac{R_{\rm ent}}d
=\Pi_N-\Pi_n-\frac{\varepsilon_{N,n}}d,\\
c_n&=\sup_{N\ge n}(C_{N,n})_+.
\end{aligned}
\tag{11}
\]

For the bounded fixed-mass pressure sequence, full-sequence convergence is equivalent to \(c_n\to0\). Convergence directly makes all tail differences \(\Pi_N-\Pi_n\) uniformly small. Conversely, (11) gives \(\sup_{N\ge n}\Pi_N\le\Pi_n+c_n+\Lambda/n\); choosing \(n\) along a subsequence approaching the lower limit forces equality of the limiting envelopes.

The original criterion \(b_n=\sup_{N\ge n}(B_{N,n})_+\to0\) is stronger. More precisely,

\[
b_n\longrightarrow0
\quad\Longleftrightarrow\quad
\left\{
\begin{array}{l}
\Pi_n\text{ converges},\\
\displaystyle\sup_{N\ge n}
\left(\frac{R_{\rm sec}}{d_n}+\frac{R_{\rm ent}}d\right)
\longrightarrow0.
\end{array}
\right.
\tag{12}
\]

Indeed the extra sum is nonnegative, and (10), uniform vanishing of the tail pressure differences, and \(\varepsilon_{N,n}/d\le\Lambda/n\) prove both directions. Thus pressure convergence alone does not, by this identity, establish the criterion obtained by discarding both positive terms. Conversely, merely rewriting the complete corrected residual cannot prove convergence: its missing uniform upper bound is exactly the pressure comparison itself.

The companion [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md) makes a further constructive reduction. It proves that the actual charge-label entropy and five of the seven entropy-slack terms have uniformly \(O(1/n)\) normalized size for every \(N\ge n\). Its reduced criterion retains only the two off-diagonal conditional overlap gaps, carrier entropy, sector relative entropy, and the complete interaction defect. No vanishing assumption on all of \(R_{\rm ent}/d\) is needed for that reduction.

## Ambient reference and mean force

Let \(\tau_N^a=e^{-\beta H_{N,m}}/Z_N^a\) on the full ambient space, and set \(\eta_{N,n}=\Phi_{N,n}(\tau_N^a)\). The ambient Gibbs state is faithful. A partial trace of a faithful positive trace-class operator is faithful, and the final dilation is unitary; hence \(\eta_{N,n}\) is faithful too. The global singlet projection commutes with \(H_{N,m}\), so

\[
D(\rho_N\|\tau_N^a)=L_N,
\qquad
D_\eta:=D(\widehat\rho_A\|\eta_{N,n})\le L_N.
\tag{13}
\]

This is an upper bound relative to the actual ambient marginal. Its reference is generally different from \(\gamma_n^a\).

The normalized mean-force operator is well defined by spectral calculus:

\[
K_{N,n}=-\beta^{-1}\log\eta_{N,n}\ge0,
\qquad
\operatorname{Tr}e^{-\beta K_{N,n}}=1,
\qquad
\beta\operatorname{Tr}\widehat\rho_AK_{N,n}=D_\eta+S_A<\infty.
\tag{14}
\]

Faithfulness makes its domain dense; it is not asserted to be a local differential operator or to have the rank-\(n\) BFSS form. Finite \(S_A\) and (13) justify the last equality and its form expectation. The exact reference change is

\[
\boxed{
D_A=D_\eta
+\beta\left[E_A-\operatorname{Tr}\widehat\rho_AK_{N,n}\right]
+\log Z_n^a.
}
\tag{15}
\]

Every term is finite. If instead \(\widetilde K_{N,n}=-\beta^{-1}\log\Phi_{N,n}(e^{-\beta H_{N,m}})\), then \(K_{N,n}=\widetilde K_{N,n}+\beta^{-1}\log Z_N^a\), and the last constant in (15) becomes \(\log Z_n^a-\log Z_N^a\). Its partition function is \(Z_N^a\), not a new rank-\(n\) partition function.

Data processing does not lower-bound \(D_A\) by \(L_n\): (13) controls the other direction for \(D_\eta\), and (15) retains an unknown mean-force expectation. Bounding that expectation through (14) simply substitutes \(D_\eta+S_A\) and recovers the original corner Gibbs identity.

### Recovery and projection

Set \(\ell_{N,n}=L_N-D_\eta\ge0\). For finite relative entropy, equality \(\ell_{N,n}=0\) is equivalent to recovery of the pair \((\rho_N,\tau_N^a)\) by the Petz channel associated with \(\Phi_{N,n}\) and \(\tau_N^a\). On these infinite-dimensional spaces this channel is defined by the normal duality construction, not by treating inverse density matrices as bounded operators. A universal recovery channel also satisfies \(\ell_{N,n}\ge-2\log F(\rho_N,\mathcal R\widehat\rho_A)\). These statements, including the infinite-dimensional support treatment, are given by [Jenčová, Theorems 2–3 and §2.3](https://link.springer.com/article/10.1007/s11005-024-01775-2).

Such recovery returns a rank-\(N\) state and depends on the full rank-\(N\) reference. It does not recover a rank-\(n\) physical Gibbs state or estimate (15). Even a bound \(\ell_{N,n}=o(N^2)\) only gives an exponential-scale fidelity bound; it need not make the trace distance tend to zero. Estimates for an unbounded Hamiltonian would require further energy control.

In fact \(\ell_{N,n}>0\) at every fixed \(N>n\), although no quantitative lower bound follows. To see this, write \(\tau_N^a=p_s\rho_N+(1-p_s)\zeta_N\), where \(p_s=Z_N^s/Z_N^a\in(0,1)\). Faithfulness makes the respective supports of \(\rho_N\) and \(\zeta_N\) exactly \(P_N\) and \(1-P_N\). The frequency-one bosonic vacuum times the complete exterior fermion vacuum is a global singlet and factors into corner and boundary vacua. Applying one creation operator in a deleted bosonic color direction gives a global adjoint vector, hence a vector in \(1-P_N\), with the same corner vacuum factor. The support of a partial trace is the closed span of partial contractions of the original support. Therefore the supports of \(\widehat\rho_A\) and \(\Phi_{N,n}(\zeta_N)\) both contain that same dilated corner vacuum. They are not orthogonal. Exact recovery of \(\rho_N\) and \(\tau_N^a\) would, by linearity, also recover \(\zeta_N\). Trace-norm contraction would then require the two reduced states to have distance two, contradicting their overlapping supports. This finite-rank observation does not bound the normalized loss or rule out approximate recovery.

Using the projected singlet reference instead makes the missing partition function explicit. On the support of its positive trace-class argument, define

\[
\begin{aligned}
K^s_{N,n}
&=-\beta^{-1}\log\Phi_{N,n}(P_Ne^{-\beta H_{N,m}}),\\
e^{-\beta K^s_{N,n}}
&=Z_N^s\widehat\rho_A,
\qquad
\operatorname{Tr}_{\operatorname{supp}\widehat\rho_A}
e^{-\beta K^s_{N,n}}=Z_N^s,\\
\beta\operatorname{Tr}\widehat\rho_AK^s_{N,n}
&=S_A-\log Z_N^s.
\end{aligned}
\tag{16}
\]

No faithfulness of \(\widehat\rho_A\) is needed: the operator is defined on its support, and a zero complement is kept outside its heat operator. Its Gibbs identity already contains the unknown rank-\(N\) partition function. Likewise, the support-restricted Petz map defined with reference \(\rho_N\) always returns \(\rho_N\) from its own marginal; this does not supply an independent rank estimate.

## Lower bound from actual singlet support

A different use of data processing does give a noncircular lower bound on \(D_A\). Let \(U\) be the corner dilation extended by the identity on the boundary, and put \(\widetilde\rho_N=U\rho_NU^*\), \(\widetilde P_N=UP_NU^*\). For fixed \(s>0\), use the full boundary reference

\[
\sigma_B=\frac{e^{-sQ_B}}{Z_B},\qquad
Z_B=(1-e^{-s})^{-9b}2^{8b},\qquad
b=N^2-n^2,
\qquad \omega=\gamma_n^a\otimes\sigma_B.
\tag{17}
\]

All boundary fermions are retained. The product-reference identity and the two-outcome measurement \((\widetilde P_N,1-\widetilde P_N)\) give

\[
\begin{aligned}
D(\widetilde\rho_N\|\omega)&=D_A+\kappa_{N,n},\\
\kappa_{N,n}
&=D(\rho_B\|\sigma_B)+I(A:B)_{\widetilde\rho_N}\\
&=s\langle Q_B\rangle+\log Z_B+S_A-S_N,
\qquad 0\le\kappa_{N,n}\le C_{m,I,s}(N-n)N,\\
D_A&\ge-\log\operatorname{Tr}(\widetilde P_N\omega)
-\kappa_{N,n}.
\end{aligned}
\tag{18}
\]

These relative entropies and mutual information are finite. The actual boundary occupation and entropy are \(O(b)\); Araki–Lieb gives \(S_A-S_N\le S_B\), proving the stated bound on \(\kappa_{N,n}\). The projector probability is positive because \(\omega\) is faithful and \(\widetilde P_N\ne0\).

Let \(P_H\) project onto singlets of the embedded \(SU(n)\) acting on both factors. Since \(U\) commutes with this action, \(\widetilde P_N\le P_H\). Decompose the boundary oscillator reference under this group, with multiplicity heat traces \(Z_{B,\bar\lambda}^{\rm mult}\), and define

\[
Z_H=\sum_\lambda Z_\lambda^{\rm mult}Z_{B,\bar\lambda}^{\rm mult}.
\qquad
\operatorname{Tr}(\widetilde P_N\omega)
\le\frac{Z_H}{Z_n^aZ_B}.
\tag{19}
\]

The invariant carrier in \(V_\lambda\otimes V_{\bar\lambda}\) has dimension one, so no additional factor \(d_\lambda\) appears in \(Z_H\). Combining (18)–(19) proves

\[
\boxed{
D_A\ge\log\frac{Z_n^aZ_B}{Z_H}-\kappa_{N,n},
\qquad
L_n-D_A\le\log\frac{Z_H}{Z_n^sZ_B}+\kappa_{N,n}.
}
\tag{20}
\]

This is an actual-Gibbs lower bound with known boundary error, not a restatement of (9). Its residual heat ratio measures how the boundary reference screens corner charges. Neither that ratio nor the macroscopic boundary cost has been proved small enough to cancel the interaction term in (9). The same screened trace appears in [conditional rank recovery](conditional-rank-recovery.md), where its distinction from a full rank-\(N\) singlet compression is retained.

Retaining the exact \(\kappa_{N,n}\), instead of immediately replacing it by its upper bound, cancels the corner entropy against \(g=\alpha^{-1}S_A-S_N\):

\[
\begin{aligned}
\log Z_N^s-\alpha^{-1}\log Z_n^s
\le{}&\alpha^{-1}\log\frac{Z_H}{Z_n^sZ_B}
+\alpha^{-1}\bigl(s\langle Q_B\rangle+\log Z_B\bigr)\\
&-(\alpha^{-1}-1)S_N+\beta\Delta E_{N,n},\\
D_H&:=D\!\left(\widetilde\rho_N\middle\|
\frac{P_He^{-\beta H_{n,m}\otimes1-sQ_B}}{Z_H}\right)
=\beta E_A+s\langle Q_B\rangle-S_N+\log Z_H,\\
D_A&=\log\frac{Z_n^aZ_B}{Z_H}-\kappa_{N,n}+D_H.
\end{aligned}
\tag{21}
\]

The first line is equivalent, using \(E_A=\alpha(E_N+\Delta E_{N,n})\), to \(S_N-\beta E_A-s\langle Q_B\rangle\le\log Z_H\). Thus the relaxation to \(P_H\) is precisely the embedded-singlet Gibbs variational comparison, whose nonnegative residual is \(D_H\). It should not be counted as an independent rank theorem. The exact full projection probability in (18) retains additional gauge information that this relaxation loses.

One can instead take the actual boundary reference \(\sigma_B=\rho_B\). The product reference may then be nonfaithful, but \(\widetilde\rho_N\) is supported on \(\mathcal H_A\otimes\operatorname{supp}\rho_B\), so all relative entropies below are defined on that support. The correction is just \(I(A:B)\le2\min(S_A,S_B)\). The global singlet constraint pairs each corner charge with the conjugate boundary charge with the same probability \(p_\lambda\), giving

\[
\begin{aligned}
M_p&=\sum_\lambda p_\lambda e^{a_\lambda},
\qquad
\operatorname{Tr}\bigl(P_H(\gamma_n^a\otimes\rho_B)\bigr)
=e^{-L_n}M_p,\\
D_A&\ge-\log\operatorname{Tr}
\bigl(\widetilde P_N(\gamma_n^a\otimes\rho_B)\bigr)-I(A:B),\\
L_n-D_A&\le\log M_p+I(A:B).
\end{aligned}
\tag{22}
\]

Here \(0<M_p\le e^{L_n}\). The actual global singlet carrier decomposition gives \(I(A:B)=\chi_A+C_{\rm ch}+I_{\rm mult}\), where the charge-pinching entropy increase \(C_{\rm ch}\) and the mean conditional multiplicity mutual information \(I_{\rm mult}\) are nonnegative. Their derivation and finiteness are recorded in conditional rank recovery. Consequently the slack between the last line of (22) and the exact right side of (4) is
\(\log M_p-\sum p_\lambda a_\lambda+C_{\rm ch}+I_{\rm mult}+R_{\rm sec}\ge0\).
After the \(P_H\) relaxation this is only a Jensen weakening of the existing sector estimate. With \(\omega_{\rm act}=\gamma_n^a\otimes\rho_B\), the full \(\widetilde P_N\) overlap could improve it by \(\log[\operatorname{Tr}(P_H\omega_{\rm act})/\operatorname{Tr}(\widetilde P_N\omega_{\rm act})]\); no sufficient quantitative bound on that gain is presently proved.

## Casimir witness and interpolation

There is also a direct rank-\(n\) lower bound that retains the sector defect. Let \(C_\lambda\) be the quadratic Casimir with the prescribed trace normalization, let \(\mu=\sum p_\lambda C_\lambda<\infty\), and define

\[
Z_{n,\tau}=\sum_\lambda d_\lambda Z_\lambda^{\rm mult}e^{-\tau C_\lambda},
\qquad
q_\lambda^\tau=\frac{d_\lambda Z_\lambda^{\rm mult}e^{-\tau C_\lambda}}{Z_{n,\tau}},
\qquad \tau\ge0.
\tag{23}
\]

The global Casimir bound in [Gibbs corner entropy gap, equation (18)](gibbs-corner-entropy-gap.md#uniform-gibbs-label-bound) sharpens the earlier \(C_{m,I}(N-n)N^2\) estimate to \(\mu\le(81/20)C_0 n d_n(N-n)/N\) for every \(N>n\ge2\). Here \(C_0\) is the fixed-mass constant in the actual Gibbs bound \(\langle C_{\rm so}\rangle\le C_0N^4\). Direct substitution in (4) gives

\[
\boxed{
\begin{aligned}
D_A&=R_{\rm sec}+D(p\|q^\tau)
+\log\frac{Z_n^a}{Z_{n,\tau}}-\tau\mu,\\
L_n-D_A
&=\log\frac{Z_{n,\tau}}{Z_n^s}+\tau\mu
-R_{\rm sec}-D(p\|q^\tau)\\
&\le\inf_{u\ge0}
\left[\log\frac{Z_{n,u}}{Z_n^s}+u\mu\right]-R_{\rm sec}.
\end{aligned}
}
\tag{24}
\]

The final line follows by first using nonnegativity of \(D(p\|q^u)\) separately for each \(u\). Its finiteness follows from (4) and the finite Casimir moment. This bound does not contain \(Z_N^s\), so an independent soft-Gauss heat estimate would yield a genuine estimate for (9).

For \(f_n(\tau)=\log Z_{n,\tau}\), dominated differentiation is valid for every \(\tau>0\), because \(C^j e^{-\tau C}\) is bounded for every fixed \(j\). Dominated convergence as \(\tau\to\infty\) retains exactly the trivial representation. Thus

\[
f_n'(\tau)=-\langle C_2\rangle_{n,\tau},
\qquad
\log\frac{Z_{n,\tau}}{Z_n^s}
=\int_\tau^\infty\langle C_2\rangle_{n,u}\,du.
\tag{25}
\]

The unresolved estimate is quantitative control of this integral at a penalty small enough that \(\tau\mu\) is also acceptable, together with the interaction correction. The sharpened estimate gives \(\tau\mu/d_n\le(81/20)C_0\tau n(N-n)/N\), uniformly across all larger ranks. For comparable nearby ranks this includes the earlier \(O(\tau(N-n))\) bound. The existing crude heat comparison only certifies recovery at much larger penalties; it does not establish the needed cancellation.

Finally, any lower-bounded ambient witness Hamiltonian \(J\) with finite heat trace and finite expectation in \(\widehat\rho_A\) gives the exact variational reference change

\[
D_A=D\!\left(\widehat\rho_A\middle\|
\frac{e^{-\beta J}}{Z_J}\right)
+\beta\bigl(E_A-\langle J\rangle_{\widehat\rho_A}\bigr)
+\log Z_n^a-\log Z_J.
\tag{26}
\]

The energy difference here denotes the difference of finite form expectations. It is not assumed to be a separately defined self-adjoint operator. In the exact interaction family of [corner coupling flow](corner-coupling-flow.md), cancelling the full compression defect by an inverse witness would require coefficients \((v,\xi,u)=(x^{-1},x^{-1/2},-(1-x)/x)\). For \(n\ge3\), that negative added-quartic coupling is unbounded below even on singlets, as proved there. Its heat trace therefore cannot serve as \(Z_J\) in (26). A stable interpolation can still be tested against the actual Gibbs moments, but no such interpolation has yet produced the required uniform bound.

## Remaining estimate

The retained quantities in (4), (9), and (10) are finite and exact. Global ambient data processing alone controls the wrong reference and the wrong direction; projected mean-force normalization retains the unknown rank-\(N\) pressure. In contrast, (20) and (24) are genuine lower bounds, with precisely identified screened or soft-Gauss traces still to estimate. The further cancellations in (21)–(22) identify which relaxations merely recover existing variational inequalities. The companion entropy-gap theorem removes the label entropy and five entropy-slack contributions at uniform \(O(1/n)\) cost; the remaining carrier, overlap, sector, and interaction compensation is still unproved. Full-sequence pressure, energy, mass removal, and the requested low-temperature coefficient remain unresolved.
