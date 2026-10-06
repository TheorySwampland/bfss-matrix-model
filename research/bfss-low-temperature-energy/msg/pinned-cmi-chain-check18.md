# Pinned conditional entropy comparison

The recorded pin budget controls a specific part of the actual weighted joint remainder, uniformly over all \(N>n\): its conditional relative entropy with respect to the true pinned full-rank reference contributes at most \(O_{m,I,\kappa}(n^{-2})\). The actual overlap coefficient \(\theta\le\alpha=(n^2-1)/(N^2-1)\) is essential. A constrained information projection also gives a reference with exactly the original branch boundary, charge law, and conditional boundary state, with the same conditional relative-entropy budget. The remaining conditional mean-force mismatch is explicit and unestimated; the result does not bound the complete rank comparison.

This is a task-18 message, not a source promotion. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [task](pinned-rank-next-task18.md), [pinned Gibbs source](../work/gaussian-pinned-gibbs.md), and relevant [Gaussian joint convention](../work/gaussian-gram-conditioning.md) were read. An independent child audit checked the conditional chain, the normalization, and the existence and inequality for the boundary-constrained projection. No frozen or canonical file was changed.

## Setup

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), \(N>n\ge2\), and \(\epsilon=1/n\). Put \(d=N^2-1\), \(d_n=n^2-1\), and \(\alpha=d_n/d\). Keep \(p_j,\rho_j,r_j,\Gamma_j^{\rm pin}\) exactly as in the pinned source. In particular, \(r_j=Z_j^{\rm pin}/\mathcal Z_{\rm pin}\) is the pinned partition law; it is not an actual charge probability.

Let \(U_x\) be the natural corner dilation, and let \(A:B\) be the complete corner and its complete color complement, retaining every fermion. Define

\[
\mu_j=U_x\rho_jU_x^*,\qquad M_j=U_x\Gamma_j^{\rm pin}U_x^*,\qquad b_j=(\mu_j)_B,\qquad v_j=(M_j)_B,
\qquad \Omega=\bigoplus_jp_j\mu_j,\quad\Xi=\bigoplus_jr_jM_j.
\tag{1}
\]

Here \(M_j\) is the genuine pinned rank-\(N\) state transported by a fixed unitary. Every partial trace of it below is its actual marginal. It is never replaced by a rank-\(n\) Gibbs state. Let \(P=U_xP_NU_x^*\); \(M_j\) is faithful on \(P\mathcal H\), and logarithms of it are restricted to this support.

Write the source budget as

\[
\begin{aligned}
\mathfrak D_{\rm pin}&=D(\Omega\Vert\Xi)
\le B_{N,n}:=45\log\!\left(1+\frac{\sqrt\pi n}{N\sqrt{\beta\kappa}}\right)
+\frac{5\beta C_Rn^2}{2N^2}
+\frac{225\beta\kappa N^2}{2n^2},\\
\frac{B_{N,n}}d&\le\frac{C_{m,I,\kappa}}{n^2}.
\end{aligned}
\tag{2}
\]

All constants are at fixed positive mass; no uniformity as \(m\downarrow0\) or \(\beta\uparrow\infty\) is asserted. The last estimate uses \(N\ge3\), hence \(N^2/d\le9/8\).

To avoid confusing the two laws, denote the actual branch charge probabilities by \(q_{j\lambda}:=r_{\lambda|j}\) in the Gaussian source, and the pinned marginal's charge probabilities by \(s_{j\lambda}\). Embedded \(SU(n)\)-singlet support gives

\[
b_j=\bigoplus_\lambda q_{j\lambda}\frac{I_{V_\lambda^*}}{d_\lambda}\otimes\tau_{j\lambda},\qquad
v_j=\bigoplus_\lambda s_{j\lambda}\frac{I_{V_\lambda^*}}{d_\lambda}\otimes\nu_{j\lambda}.
\tag{3}
\]

The actual \(\tau_{j\lambda}\), not a pinned or unconditioned substitute, is used in the joint reference \(\mathcal T_j\). All sums over \(j\) run over positive actual probabilities; sums over \(\lambda\) run over occupied actual sectors. Countable relative-entropy sums below are sums of nonnegative terms, and their finiteness follows from (2) and data processing.

## Conditional budget

Define

\[
c_j:=D(\mu_j\Vert M_j)-D(b_j\Vert v_j)\ge0,
\qquad \mathfrak C_B:=\sum_jp_jc_j.
\tag{4}
\]

The precise finite chain, retaining the original label divergence, is

\[
\boxed{
\begin{aligned}
\mathfrak D_{\rm pin}
={}&D(p\Vert r)
+\sum_jp_jD(q_j\Vert s_j)
+\sum_{j,\lambda}p_jq_{j\lambda}D(\tau_{j\lambda}\Vert\nu_{j\lambda})
+\mathfrak C_B,\\
0\le\mathfrak C_B
\le{}&B_{N,n}-D(p\Vert r)
-\sum_jp_jD(q_j\Vert s_j)
-\sum_{j,\lambda}p_jq_{j\lambda}D(\tau_{j\lambda}\Vert\nu_{j\lambda}).
\end{aligned}}
\tag{5}
\]

Indeed, the cq chain rule first separates \(D(p\Vert r)\). Boundary data processing gives (4), while (3) gives the two remaining terms in (5). The carrier factors \(I/d_\lambda\) cancel in this boundary relative entropy; their entropy contribution is still present in the actual joint remainder below.

There is a useful refinement that does not discard charge coherence. Write

\[
\mathcal P_{\rm ch}(\mu_j)=\bigoplus_\lambda q_{j\lambda}|\Omega_\lambda\rangle\langle\Omega_\lambda|\otimes\eta_{j\lambda},\qquad
\mathcal P_{\rm ch}(M_j)=\bigoplus_\lambda s_{j\lambda}|\Omega_\lambda\rangle\langle\Omega_\lambda|\otimes\zeta_{j\lambda},
\tag{6}
\]

with \(\operatorname{Tr}_A\eta_{j\lambda}=\tau_{j\lambda}\) and \(\operatorname{Tr}_A\zeta_{j\lambda}=\nu_{j\lambda}\). Then

\[
\begin{aligned}
\ell_j^{\rm ch}&:=D(\mu_j\Vert M_j)-D(\mathcal P_{\rm ch}\mu_j\Vert\mathcal P_{\rm ch}M_j)\ge0,\\
c_j&=\ell_j^{\rm ch}+\sum_\lambda q_{j\lambda}
\left[D(\eta_{j\lambda}\Vert\zeta_{j\lambda})-D(\tau_{j\lambda}\Vert\nu_{j\lambda})\right].
\end{aligned}
\tag{7}
\]

Every bracket is nonnegative by the multiplicity-space partial trace. The charge-pinching loss \(\ell_j^{\rm ch}\) is not the actual charge-coherence entropy \(C_{{\rm ch},j}\), because \(M_j\) can have charge coherence. Equation (7) does not split a correlated-reference relative entropy into a sum of its two marginal relative entropies.

## Actual joint remainder

Keep \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\), \(\ell_\lambda=\log Z_\lambda\), and \(L_j=\sum_\lambda q_{j\lambda}\log d_\lambda\) from the frozen convention. Its actual branch reference remains

\[
\mathcal T_j=\bigoplus_\lambda q_{j\lambda}|\Omega_\lambda\rangle\langle\Omega_\lambda|\otimes\Gamma_\lambda\otimes\tau_{j\lambda}.
\tag{8}
\]

Define the following scalar expectation, rather than asserting a self-adjoint sum of unrelated unbounded modular operators:

\[
\mathfrak m_j:=\beta E_{A,j}
+\operatorname{Tr}\mu_j\log M_j-\operatorname{Tr}b_j\log v_j
-L_j+\sum_\lambda q_{j\lambda}\ell_\lambda.
\tag{9}
\]

The formal conditional mean-force difference in this expression is \(\beta H_{n,m}+\log M_j-I_A\otimes\log v_j\). The boundary logarithm is compressed as a quadratic form when restricted to \(P\mathcal H\); it need not preserve \(P\mathcal H\). Each expectation in (9) is finite: the actual finite entropies and (2), (5) imply finite cross entropies against \(M_j,v_j\), while the energy and charge-log sums are the established ones. Their averages are finite by the same argument before subtraction.

Expanding (4) and the frozen identity for \(R_{{\rm joint},j}\) gives

\[
\begin{aligned}
c_j&=S(b_j)-S(\mu_j)-\operatorname{Tr}\mu_j\log M_j+\operatorname{Tr}b_j\log v_j,\\
R_{{\rm joint},j}&=\mathfrak m_j+c_j.
\end{aligned}
\tag{10}
\]

The identity alone is not a rank estimate. The quantitative step is to retain the coefficient supplied by the actual overlap theorem. For its \(0\le\theta\le\alpha\),

\[
\boxed{
\begin{aligned}
0&\le\frac\theta{d_n}\left[\sum_jp_jR_{{\rm joint},j}-\sum_jp_j\mathfrak m_j\right]
=\frac\theta{d_n}\mathfrak C_B\\
&\le\frac1d\left[B_{N,n}-D(p\Vert r)
-\sum_jp_jD(q_j\Vert s_j)
-\sum_{j,\lambda}p_jq_{j\lambda}D(\tau_{j\lambda}\Vert\nu_{j\lambda})\right]
\le\frac{C_{m,I,\kappa}}{n^2}.
\end{aligned}}
\tag{11}
\]

The upper bound by \(1/d\) is valid because the bracket is nonnegative. Thus the favorable term \(-\theta\sum p_jR_{{\rm joint},j}/d_n\) can be replaced by \(-\theta\sum p_j\mathfrak m_j/d_n\) at an explicitly nonnegative loss of at most \(C/n^2\), for every rank ratio. This controls the conditional-relative-entropy part of the actual weighted joint remainder, not the complete remainder and not the sign of \(\sum p_j\mathfrak m_j\).

For comparison, direct corner data processing only gives

\[
\sum_jp_jD((\mu_j)_A\Vert(M_j)_A)\le\mathfrak D_{\rm pin}-D(p\Vert r).
\tag{12}
\]

The coefficient \((1-\theta)/d_n\) of the sector remainder has no bound by \(1/d\). Its estimate from (12) can grow like \(N^2/n^4\), so (11) does not transfer unchanged to the complete sector contribution. In particular, no strengthened data-processing factor \(\alpha\) has been assumed.

## Actual corner output

The same inequality applies directly to the output in Gaussian source (44). Fix, from the original branch data, its actual local equivariant unitary \(V_j\) (the optimizing corner dilation, with the allowed bosonic inversion when that convention is used), and set

\[
\mu_j^{\rm out}=V_j\mu_jV_j^*,\qquad M_j^{\rm out}=V_jM_jV_j^*.
\tag{13}
\]

Its boundary is still \(b_j\), the reference boundary is still \(v_j\), and \(c_j\) is unchanged. All branch charge laws, carrier factors, and actual \(\tau_{j\lambda}\) are unchanged. The reference is the same image of the genuine pinned state, with the unitary fixed before applying it to either state. It is not asserted to be Gibbs for the lower-rank Hamiltonian. Since the frozen energy identity is \(E_{A,j}^{\rm out}=E_{A,j}-\alpha G_j\),

\[
\mathfrak m_j^{\rm out}=\mathfrak m_j-\beta\alpha G_j,\qquad
R_{{\rm joint},j}^{\rm out}=\mathfrak m_j^{\rm out}+c_j.
\tag{14}
\]

Consequently (11) holds with both joint quantities marked “out”. In the complete retained bound, this replacement alters only the weighted joint term, by an amount in \([0,C/n^2]\). The unweighted sector, charged heat, carrier, overlap, and interaction terms remain as recorded.

## Label conditional information

The bin label cannot be removed by declaring the pinned reference conditionally independent. Define the actual and reference mixtures

\[
\bar\mu=\sum_jp_j\mu_j,\qquad\bar M=\sum_jr_jM_j,\qquad
\bar b=\operatorname{Tr}_A\bar\mu,\qquad\bar v=\operatorname{Tr}_A\bar M,
\quad\bar c:=D(\bar\mu\Vert\bar M)-D(\bar b\Vert\bar v)\ge0.
\tag{15}
\]

Actual countable cq entropies are finite, and the inherited label bound gives

\[
I_J:=I(J:A\mid B)_\Omega=S(\bar\mu)-S(\bar b)-\sum_jp_j[S(\mu_j)-S(b_j)]\in[0,H(p)].
\tag{16}
\]

Define the finite conditional modular label tilt only in expectation:

\[
\mathfrak t:=\sum_jp_j\left\langle
\log M_j-I_A\otimes\log v_j-\log\bar M+I_A\otimes\log\bar v
\right\rangle_{\mu_j}.
\tag{17}
\]

Here (2) and mixture data processing make the cross entropies against \(\bar M,\bar v\) finite. Direct subtraction, preserving the true two different label laws, yields

\[
\mathfrak C_B=\bar c+I_J-\mathfrak t,
\qquad 0\le\bar c\le\mathfrak D_{\rm pin}.
\tag{18}
\]

Thus \(I_J\) is retained explicitly; it is not individually bounded by the conditional pin budget. In particular \(\mathfrak t\) cannot be set to zero. If one chooses to use the common true reference \(\bar M\), its analogue \(\bar{\mathfrak m}\) of (9), evaluated in \(\bar\mu\), satisfies the fully quantitative alternative

\[
\begin{aligned}
\sum_jp_jR_{{\rm joint},j}&=\bar{\mathfrak m}+\bar c+I_J,\\
0\le\frac\theta{d_n}\left[\sum_jp_jR_{{\rm joint},j}-\bar{\mathfrak m}-I_J\right]
&\le\frac{B_{N,n}}d=O_{m,I,\kappa}(n^{-2}),\\
0\le\frac\theta{d_n}I_J&\le\frac{H(p)}d
=O_{m,I}\!\left(\frac{1+\log n}{N^2}\right).
\end{aligned}
\tag{19}
\]

The sharper branchwise formulation (11) needs no additional \(H(p)\) allowance. Equations (15)–(19) also hold for the actual branch outputs (13), with their respective mixtures. Countable mixture entropy finiteness follows from the same finite average branch entropy plus \(H(p)\).

## Boundary-constrained projection

There is a genuine state-space inequality behind the conditional budget, beyond rewriting (10). For each bin let

\[
\mathcal F_j=\{\sigma\ge0:\operatorname{Tr}\sigma=1,\ \operatorname{supp}\sigma\subset P,\ \operatorname{Tr}_A\sigma=b_j\},\qquad
\sigma_j^*:=\arg\min_{\sigma\in\mathcal F_j}D(\sigma\Vert M_j).
\tag{20}
\]

This definition uses the actual branch boundary and the genuine full-rank reference. The feasible set is nonempty because it contains \(\mu_j\). It is trace-norm closed and convex. The minimizer exists, is unique, and has finite relative entropy, as follows.

Let \(P_K\) be the spectral projection onto the first \(K\) eigenvectors of the trace-class \(M_j\), and let \(q_K=\operatorname{Tr}M_j(1-P_K)\downarrow0\). For any state with \(D(\sigma\Vert M_j)\le C\), binary data processing gives, with \(a_K=\operatorname{Tr}\sigma(1-P_K)\),

\[
C\ge D((a_K,1-a_K)\Vert(q_K,1-q_K))
\ge a_K\log(1/q_K)-\log2.
\tag{21}
\]

Thus the tails tend to zero uniformly on every relative-entropy sublevel. The finite-rank compressions and the usual trace-norm estimate \(\|\sigma-P_K\sigma P_K\|_1\le2\sqrt{a_K}\) make that sublevel relatively compact in trace norm. Lower semicontinuity makes it compact. A minimizing sequence in the closed feasible set therefore has a minimizer. Strict convexity of relative entropy in its first argument gives uniqueness; equivalently its strictness follows from the positive mixture relative-entropy terms in the next display.

For \(\sigma_{j,t}=(1-t)\sigma_j^*+t\mu_j\in\mathcal F_j\), the finite mixture identity is

\[
\begin{aligned}
tD(\mu_j\Vert M_j)+(1-t)D(\sigma_j^*\Vert M_j)-D(\sigma_{j,t}\Vert M_j)
={}&tD(\mu_j\Vert\sigma_{j,t})
+(1-t)D(\sigma_j^*\Vert\sigma_{j,t}).
\end{aligned}
\tag{22}
\]

Minimality bounds its left side above by \(t[D(\mu_j\Vert M_j)-D(\sigma_j^*\Vert M_j)]\). Divide by \(t\), discard the other nonnegative term, and take \(t\downarrow0\) using lower semicontinuity. Boundary data processing for \(\sigma_j^*\) then proves

\[
\boxed{
D(\mu_j\Vert\sigma_j^*)+D(\sigma_j^*\Vert M_j)\le D(\mu_j\Vert M_j),
\qquad D(\mu_j\Vert\sigma_j^*)\le c_j.
}
\tag{23}
\]

No finite-dimensional cutoff or bounded boundary Lagrange multiplier is assumed in (20)–(23). In particular an exponential formula with a boundary potential is not asserted. If finite energy of the minimizer is needed, the actual pin's heat trace at \(\beta/2\) and the relative-entropy variational inequality give

\[
\frac\beta2\operatorname{Tr}\sigma_j^*U_xH_j^{\rm pin}U_x^*
\le D(\sigma_j^*\Vert M_j)+\log Z_j^{\rm pin}(\beta/2)-\log Z_j^{\rm pin}(\beta)<\infty.
\tag{24}
\]

This follows first for bounded positive truncations of the pinned Hamiltonian and then by monotone convergence. The pin is nonnegative on the physical support. The average of the heat-log difference is finite, using \(\log Z_j^{\rm pin}(\beta/2)\le\log Z_N^s(\beta/2)\) and the established lower bound on \(\log Z_j^{\rm pin}(\beta)\). Thus the pre-output projection has finite mean pinned energy as well.

Let \(\Omega^*=\bigoplus_jp_j\sigma_j^*\). Summing (23) and keeping the original classical divergence gives

\[
\boxed{
\Omega^*_{JB}=\Omega_{JB},\qquad
D(\Omega\Vert\Omega^*)+D(\Omega^*\Vert\Xi)\le\mathfrak D_{\rm pin},\qquad
\frac\theta{d_n}D(\Omega\Vert\Omega^*)\le\frac\theta{d_n}\mathfrak C_B\le\frac{B_{N,n}}d.
}
\tag{25}
\]

Because every state in \(\mathcal F_j\) has embedded singlet support, equality of its complete boundary to (3) forces exactly the actual \(q_{j\lambda}\), every carrier pair, and every conditional \(\tau_{j\lambda}\). Its charge coherence and corner multiplicity density may differ. Applying the corner channel to (23) also bounds the weighted multiplicity-state relative entropies to those of \(\sigma_j^*\), without replacing either by \(\Gamma_\lambda\).

The construction and inequality are covariant under each fixed local output unitary in (13): replace \(P\) by \(V_jPV_j^*\), \(M_j\) by \(M_j^{\rm out}\), and \(\sigma_j^*\) by \(V_j\sigma_j^*V_j^*\). The actual boundary remains exactly the same. No energy continuity for an unbounded corner Hamiltonian is inferred from (25).

## Recovery comparison

The universal rotated-Petz theorem on separable Hilbert spaces, applied to \(M_j\) and the actual boundary trace, also supplies a channel \(\mathcal R_j\) on \(\operatorname{supp}v_j\) with

\[
c_j\ge-2\log F(\mu_j,\mathcal R_j(b_j)),\qquad \mathcal R_j(v_j)=M_j.
\tag{26}
\]

Here \(F(\omega,\zeta)=\|\sqrt\omega\sqrt\zeta\|_1\). The reference-dependent map is defined by normal duality on the relevant supports, as in [Junge–Renner–Sutter–Wilde–Winter, Theorem 2.1 and Remark 2.2](https://arxiv.org/html/1509.07127). No inverse density is treated as a bounded operator. The theorem fixes the reference pair, but does not assert \(\operatorname{Tr}_A\mathcal R_j(b_j)=b_j\) for arbitrary actual input \(b_j\). Hence (26) alone does not give an exact-boundary replacement for \(\mathcal T_j\); (20)–(25) do. A charge-pinched recovery controls the dephased states and must still retain the first term of (7).

Actual \(b_j\) is supported on \(\operatorname{supp}v_j\), by its finite relative entropy. An arbitrary trace-preserving extension on the orthogonal complement therefore changes none of (26).

## Remaining estimate

Equations (11), (14), and (25) provide a quantitative, all-rank reduction of the conditional nonequilibrium part of the actual weighted joint term. They do not make that joint remainder small; the remainder can have a leading contribution through \(\mathfrak m_j^{\rm out}\). They also do not identify the constrained projection with any independently known thermal state.

The unresolved quantity is the actual expectation of

\[
\beta H_{n,m}+\log M_j^{\rm out}-I_A\otimes\log v_j,
\tag{27}
\]

together with the retained charged logarithms and carrier term in (9). In pre-output coordinates the first pinned logarithm equals \(-\beta U_x(H_{N,m}+U_j)U_x^*-\log Z_j^{\rm pin}\). The direct pin energy has a controlled mean \(O(N^2/n^2)\); this does not supply a comparable estimate for the boundary modular term \(-\log v_j\), nor for its cancellation with the full interaction and the lower-rank energy. Dropping that term would erase the actual conditional boundary. Substituting its definition back into (10) would only recover the original remainder.

No vanishing estimate for the complete charged heat/carrier/output-relative-entropy/overlap expression, the backward heat secant, or the original full-sequence thermal limit is obtained here. The new usable statement is the precise conditional budget with all labels retained, its \(\theta\)-weighted \(O(n^{-2})\) normalization, and the exact-boundary projection inequality.

## Independent check of weighted correlation

The candidate equations (1)–(7) in [the integration message](pinned-rank-cmi-response18.md#weighted-correlation-replacement) pass a separate algebraic, finite-sum, and normalization check. Its \(\nu_j\) is this note's \(M_j\); its \(\mathfrak d,\mathfrak d_A,\mathfrak d_B\) are nonnegative finite divergences. Their logarithmic expansion gives, with no charge pinching,

\[
\begin{aligned}
\mathfrak d-\mathfrak d_A-\mathfrak d_B
={}&\sum_jp_j[S((\mu_j)_A)+S((\mu_j)_B)-S(\mu_j)]\\
&-\sum_jp_j[
\operatorname{Tr}\mu_j\log M_j
-\operatorname{Tr}(\mu_j)_A\log(M_j)_A
-\operatorname{Tr}(\mu_j)_B\log(M_j)_B].
\end{aligned}
\tag{28}
\]

Thus the sign of integration equation (3) is correct. Since \(\mathfrak d\ge\max\{\mathfrak d_A,\mathfrak d_B\}\),

\[
-\min\{\mathfrak d_A,\mathfrak d_B\}
\le \mathfrak d-\mathfrak d_A-\mathfrak d_B
\le \mathfrak d.
\tag{29}
\]

This proves its equations (5) and (6), including the sharper one-sided error in (7), and retains \(D(p\Vert r)\) exactly. The charge identity in its (4) follows from actual embedded singlet support and \(\sum_jp_jL_j=L_A\); it neither substitutes pinned charge probabilities nor deletes \(C_{{\rm ch},j}\).

For its pressure equation (7), apply the frozen branch overlap inequality in its original form,

\[
\frac{\mathcal J_j}{\gamma d}
\ge\frac{\theta}{d_n}\bigl[I(A:B)_{\mu_j}-2h_j\bigr]
+\frac{1-\phi}{\gamma d}J_{C,j}.
\tag{30}
\]

Insert (30) in the actual branch \(\mathcal K[\rho_j]\), average, preserve the charge-linear terms and \(k\), and use the frozen absolute transfer error for \(\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]\). The lower side of (29) then gives exactly integration (7), with additional allowance \(\theta\min\{\mathfrak d_A,\mathfrak d_B\}/d_n\). No sector entropy is estimated in this step.

There is a direct output version matching the frozen retained formula: substitute \(R_{{\rm sec},j}=R_{{\rm sec},j}^{\rm out}+\beta\alpha G_j\), which changes \(\beta k/d\) to \(\beta\sum_jp_j(k_j-G_j)/d\). The mutual information and the true correlation-log expectation are both invariant under the same branchwise local unitary applied to the actual state and its true pinned reference. Therefore the candidate needs no extra error to accommodate the actual output.

Integration (6) quantitatively replaces the weighted overlap mutual information. It leaves its true correlation-log expectation unestimated and consequently does not establish a vanishing bound for the complete retained expression. Its \(I(A:B\mid J)\) is the averaged branch mutual information; the distinct label CMI \(I(J:A\mid B)\), when records are forgotten, is retained in this note's (16)–(19).

## Independent check of full-rank resolution

The new integration equations (8)–(18), in its [full-rank resolution transfer](pinned-rank-cmi-response18.md#full-rank-resolution-transfer) and [true pinned modular remainder](pinned-rank-cmi-response18.md#true-pinned-modular-remainder), pass this independent audit. A separate child audit also passes their signs, supports, finite averages, and optional output extension. The following proof records why the new one-sided comparison resolves the extreme-ratio issue. Here the entire Gaussian ensemble is freshly taken at \(\epsilon=1/N\); no branch from the earlier \(\epsilon=1/n\) ensemble is silently reused.

The frozen exact arbitrary-state identity applies at every positive resolution. For the actual Gibbs input and its complete physical branches it yields

\[
\begin{aligned}
\mathcal K[\rho]+e_{N,n}[\rho]&=\Pi_N-\Pi_n,\\
\sum_jp_j\{\mathcal K[\rho_j]+e_{N,n}[\rho_j]\}
&=\Pi_N-\Pi_n-\frac{\mathfrak D_0}{d},\\
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
&=\delta e_{N,n}+\frac{\mathfrak D_0}{d},
\qquad
\mathfrak D_0=\beta e_\epsilon-\delta S_N
\le\beta e_\epsilon+H_J.
\end{aligned}
\tag{31}
\]

Thus integration (8) has the correct positive sign on both corrections. Every signed average in (31) is finite by the source's arbitrary-resolution charge-log, entropy, and moment accounting. The entropy remainder \(e_{N,n}\) and the kinetic IMS increase \(e_\epsilon\) are distinct quantities.

The coefficient of \(\delta S_A\) and the available Cartan allowance are exactly

\[
\begin{aligned}
a_{N,n}
&=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n\,d_n(N+1)}\ge0,\\
\frac{h}{\gamma d}
&\le\frac{\Lambda(n-1)N}{n(n-1)(N+1)}
=\frac{\Lambda N}{n(N+1)}.
\end{aligned}
\tag{32}
\]

The charge law is preserved in mean, so \(\delta H_{\rm ch}=-I(J:\lambda)\le0\). Gaussian forgotten-channel data processing gives \(\delta S_A,\delta S_D\le b_\epsilon\). The conditional Cartan entropies are nonnegative and have finite mean, so \(\delta h=\sum_jp_jh_j-h\ge-h\). Applying these directions to the exact entropy remainder gives

\[
\begin{aligned}
\delta e_{N,n}
&=\frac{\delta H_{\rm ch}}{d_n}
+a_{N,n}\delta S_A-\frac{\delta h}{\gamma d}
+\frac{\delta S_D}{d}\\
&\le \frac{\Lambda N}{n(N+1)}
+b_\epsilon\left(a_{N,n}+\frac1d\right).
\end{aligned}
\tag{33}
\]

This proves integration (9)–(11). In particular, the estimate does not use \(-\delta h\le H_J\) at corner scale. It uses the finite entropy of the original Gibbs Cartan marginal. The nonnegative branch entropy that was dropped need not be uniformly bounded in individual rare bins.

At \(\epsilon=1/N\), \(e_\epsilon\le5C_R/2\), \(b_\epsilon\le5\beta_+C_R/2\), and \(H_J\le45\log N+C_{m,I}\). Since \(a_{N,n}\le1/(n d_n)\), \(d\ge n(n+2)\), and

\[
\frac{d}{dt}\frac{\log t}{t^2-1}
=\frac{t(1-2\log t)-t^{-1}}{(t^2-1)^2}<0
\qquad(t\ge2),
\tag{34}
\]

the proposed allowance satisfies \(\varepsilon_{\rm fine}\le\Lambda/n+C_{m,I}(1+\log n)/n^2\) for all \(N>n\ge2\). This is the stated uniform one-sided \(O(n^{-1})\) estimate. It does not establish the corresponding absolute estimate; that distinction is correctly maintained in the integration message.

An optional slightly sharper form keeps conditional label information explicitly. For the undilated actual Gaussian cq state \(\Omega^0=\bigoplus_jp_j\rho_j\), set \(I_D:=I(J:D^\perp\mid D)_{\Omega^0}=\chi_N-\chi_D\in[0,H_J]\). Combining the \(D\)-entropy term with \(\mathfrak D_0/d\) before making estimates gives

\[
\begin{aligned}
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
={}&-\frac{I(J:\lambda)}{d_n}
+a_{N,n}\delta S_A-\frac{\delta h}{\gamma d}\\
&+\frac{\beta e_\epsilon+\Delta_D-\Delta_N+I_D}{d}\\
\le{}&-\frac{I(J:\lambda)}{d_n}
+\frac{h}{\gamma d}+a_{N,n}b_\epsilon
+\frac{\beta e_\epsilon+I_D}{d}.
\end{aligned}
\tag{35}
\]

Here the last inequality uses the already proved \(\Delta_D\le\Delta_N\). Thus the favorable actual label–charge correlation and the actual label CMI can both remain; integration \(\varepsilon_{\rm fine}\) is a valid looser allowance. Equation (35) is a finite-entropy identity and inequality, not an assertion that \(I_D\) is small without its global divisor.

The pinning estimate at this new resolution has the rank-independent constant

\[
\begin{aligned}
D(p\Vert r)+\mathfrak d
&=\mathfrak D_{\rm pin}\le C_{\rm pin},\\
C_{\rm pin}
&=45\log\!\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right)
+\frac52\beta C_R+\frac{225}{2}\beta\kappa.
\end{aligned}
\tag{36}
\]

The lattice factor has \(\epsilon N=1\), and the mean pin energy has \(N^2\epsilon^2=1\); the IMS increase is the one just bounded. This verifies integration (13) without any separation hypothesis.

For the remainder check, use the integration message's notation \(s_{j\lambda}\) for actual charges and \(q_{j\lambda}\) for pinned charges; these two symbols are reversed from the first part of this audit. Let

\[
\begin{aligned}
\mathfrak q&:=\sum_jp_jD(s_{j\cdot}\Vert q_{j\cdot}),\\
\mathfrak a&:=\sum_{j,\lambda}p_js_{j\lambda}
D(\sigma_{j\lambda}\Vert\zeta_{j\lambda})
=\mathfrak d_A-\mathfrak q\ge0,\\
\mathfrak b&:=\mathfrak d_B-\mathfrak q
=\sum_{j,\lambda}p_js_{j\lambda}
D(\tau_{j\lambda}\Vert\nu_{j\lambda})\ge0,\\
\mathfrak c&:=\mathfrak d-\mathfrak d_B\ge0.
\end{aligned}
\tag{37}
\]

The pinned conditional boundary factor in this display is denoted \(\nu_{j\lambda}\) as in this audit's (3); it is not the integration message's full-state \(\nu_j\). Actual and pinned corner and boundary charge laws agree with their respective conjugate partners because both full states have embedded singlet support. Hence the same \(\mathfrak q\) occurs in the two marginal chains.

All quantities in (37) are finite by data processing. More explicitly, the corner cross entropy against the true pinned marginal splits into three nonnegative terms: the classical cross entropy \(\sum s(-\log q)\), the carrier term \(\sum s\log d_\lambda\), and the multiplicity cross entropy \(\sum s\operatorname{Tr}\sigma(-\log\zeta)\). The finite full corner cross entropy therefore makes each one summable. The original Gibbs multiplicity cross entropy is already summable by the frozen source. This justifies integration (15) before its two finite terms are subtracted, including every occupied countable sector and every positive-probability bin. If \(s_{j\lambda}>0\), finiteness ensures \(q_{j\lambda}>0\) and the required multiplicity support inclusion.

Finite logarithmic expansion now gives the precise form of integration (16)–(17):

\[
\begin{aligned}
\sum_jp_jR_{{\rm sec},j}-\mathfrak M_{\rm sec}&=\mathfrak a,\\
\sum_jp_jR_{{\rm joint},j}-\mathfrak M_{\rm joint}&=\mathfrak c,\\
0\le\sum_jp_jR_{\theta,j}-\mathfrak M_\theta
&=(1-\theta)\mathfrak a+\theta\mathfrak c
\le\mathfrak d
\le C_{\rm pin}-D(p\Vert r)
\qquad(0\le\theta\le1).
\end{aligned}
\tag{38}
\]

The upper bound is a convex combination of two quantities each bounded by \(\mathfrak d\); it does not add two independent copies of the budget. Unlike the \(\epsilon=1/n\) estimate in this audit's (12), \(\mathfrak d\) is now \(O(1)\), so division by \(d_n\) gives \(O(n^{-2})\) without an overlap coefficient restriction or a lower bound on \(n/N\).

One may retain more of the actual charge/boundary budget if useful:

\[
(1-\theta)\mathfrak a+\theta\mathfrak c
\le\mathfrak d-\mathfrak q-\theta\mathfrak b
\le C_{\rm pin}-D(p\Vert r)-\mathfrak q-\theta\mathfrak b.
\tag{39}
\]

Indeed \(\mathfrak a=\mathfrak d_A-\mathfrak q\le\mathfrak d-\mathfrak q\), while \(\mathfrak c=\mathfrak d-\mathfrak q-\mathfrak b\). The right side is nonnegative because of the full boundary chain. This sharpening is optional; integration (17) is correct as stated.

Finally, the exact branch overlap inequality is applied only to the original physical bins. Averaging it gives the original charged heat and carrier terms, \(-\sum p_jR_{\theta,j}\), the actual \(-\theta\sum p_jH(s_j)\), the Cartan allowance, \(\beta k/d\), and the retained negative \(J_C\) term. Equation (31) supplies the one-sided \(\varepsilon_{\rm fine}\); replacing \(\sum p_jR_{\theta,j}\) by \(\mathfrak M_\theta\) discards a nonnegative quantity with a negative coefficient. This proves integration (18) with no additional positive \(C_{\rm pin}/d_n\) term required. The loss of that replacement is nonetheless bounded by (38), or by (39).

For the optional output, use exactly the same fixed branchwise equivariant local unitary on the actual state and true pinned state. Charge probabilities, carrier pairs, and both boundary marginals are unchanged; all three divergences \(\mathfrak d,\mathfrak d_A,\mathfrak d_B\), as well as \(\mathfrak q\), are invariant. The finite average output corner energy and corner work were proved for the Gaussian instrument at arbitrary positive resolution. Thus the transported pinned cross entropies and the output Gibbs cross entropies are finite before subtraction. The two mismatch functionals obey

\[
\begin{aligned}
\mathfrak M_{\rm sec}^{\rm out}
&=\mathfrak M_{\rm sec}-\beta\alpha\sum_jp_jG_j,\\
\mathfrak M_{\rm joint}^{\rm out}
&=\mathfrak M_{\rm joint}-\beta\alpha\sum_jp_jG_j,\\
-\frac{\mathfrak M_\theta}{d_n}+\frac{\beta k}{d}
&=-\frac{\mathfrak M_\theta^{\rm out}}{d_n}
+\frac{\beta}{d}\sum_jp_j(k_j-G_j).
\end{aligned}
\tag{40}
\]

The corner work is therefore spent exactly once. No full-rank Gibbs variational principle is applied to the local output, and the transformed reference is never claimed to be a canonical rank-\(n\) Gibbs state. The genuine advance in the new candidate is the uniform one-sided fine-resolution transfer plus the unweighted \(O(n^{-2})\) reference-change allowance. Its remaining true mean-force mismatch remains unestimated.
