# Overlap carrier compensation review

All twenty-nine numbered equations, the unnumbered nested-cover strengthening, and the cover optimization in [Overlap carrier compensation](overlap-carrier-compensation.md) pass this independent mathematical audit. The biased cover gives a positive all-rank comparison between the off-diagonal overlap gap and the conditional mutual information across a corner cut. Full singlet support then converts it into an actual carrier and multiplicity compensation theorem. The boundary-preserving corner map retains the complete adaptive work with a logarithmic entropy allowance.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md), [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), [charge carrier tail](charge-carrier-tail.md), and [Gram cell coupling reduction](gram-cell-coupling-reduction.md) were read. The proof below checks the new comparison independently. No bound on the remaining normalized carrier, charged heat, and interaction expression is inferred.

## Entropy setup

The fixed Cartan space has dimension \(N-1\), and its orthogonal splitting in source (3) has dimensions \(n-1\) and \(k=N-n\). The complete complement of the principal corner includes both cross pairs and pairs internal to the deleted indices. Grouping the two real directions of each unordered pair avoids any assumption that a matrix-index permutation preserves the individual real directions separately.

Gauge invariance gives the required permutation invariance. Multiplication of a permutation matrix by a scalar phase makes its determinant one without changing its conjugation action. This action preserves the full Cartan space and permutes the pair spaces. Thus the conditional entropy of every principal \(n\)-index pair set is the same, even under the biased probability law used later.

The occupation bound supplies finite entropy for every subsystem in the argument, including their unions. Conditional entropies can be negative. Strong subadditivity remains applicable to the physical CAR restrictions: for each individual inequality, the even state permits a tensor ordering with the three relevant disjoint regions contiguous. The scalar entropy chain identities do not require one ordering that simultaneously realizes every subsystem appearing elsewhere in the proof.

## Signed cover

For an admissible \(\ell\), write \(M=k+\ell\). The three pair inclusion probabilities in source (9) are correct. An internal corner pair first survives the choice of \(T_0\) with probability \(\ell(\ell-1)/[n(n-1)]\), a cross pair with probability \(\ell/n\), and a deleted internal pair with probability one. The conditional choice of \(S\) then contributes \(n(n-1)/[M(M-1)]\) in every case. This gives exactly \(u,w,v\).

For each selected pair set \(F\), strong subadditivity lowers each conditional entropy when all preceding pair factors are added to its conditioning set. Order the factors as \(\mathscr C,\mathscr X,\mathscr A\). The resulting weighted chain is

\[
f(\mathscr A)
\ge v f(\mathscr C)
+w\bigl[f(\mathscr B)-f(\mathscr C)\bigr]
+u\bigl[f(\mathscr E)-f(\mathscr B)\bigr].
\]

This is source (11). Every signed chain increment is retained. Reordering these three groups without changing their coefficients would not justify the same conclusion.

The ordinary conditional Shearer bound for all \(k\)-index principal subsets gives

\[
f(\mathscr C)\ge\delta f(\mathscr E),
\qquad \delta=\frac{k(k-1)}{N(N-1)}.
\]

For \(k=1\), the selected pair set is empty and both sides vanish. Since \(v-w\ge0\), this substitution into the preceding bound preserves its direction regardless of the sign of \(f(\mathscr E)\).

The expected pair count gives

\[
\gamma=u\gamma+w(1-\gamma-\delta)+v\delta
=u+c(1-\gamma)+(v-w)\delta,
\qquad c=w-u.
\]

Set \(a=f(\mathscr A)\), \(b=f(\mathscr B)\), and \(F=f(\mathscr E)\). Then \(I_0=a+b-F\) and \(J_E=a-\gamma F\). Substitution yields

\[
J_E\ge c\bigl[b-(1-\gamma)F\bigr]
=c(I_0-J_E),
\qquad
J_E\ge\frac{c}{1+c}I_0.
\]

This verifies the sign and coefficient in source (15). The same counting identity gives \(c(1-\gamma)\le\gamma\), hence \(0<\phi\le\gamma\) and \(0<\vartheta\le\alpha<1\). No limiting rank ratio is needed.

## Nested cover

The strengthening for \(k\le n\) retains the complementary overlap gap \(J_k=f(\mathscr C)-\delta f(\mathscr E)\), so the same signed chain gives

\[
(1+c)J_E\ge cI_0+(v-w)J_k.
\]

Conditional Shearer over all \(k\)-element subsets of the fixed \(n\)-element corner has exact pair coverage \(k(k-1)/[n(n-1)]=\delta/\gamma\). Its conditioning space is still the same full \(D\). Permutation invariance identifies every selected entropy with \(f(\mathscr C)\), yielding

\[
f(\mathscr C)\ge\frac{\delta}{\gamma}f(\mathscr A),
\qquad J_k\ge\frac{\delta}{\gamma}J_E.
\]

This includes \(k=1\), with both smaller-clique expressions zero, and \(k=n\), with equality. Multiplying by \(v-w\ge0\) and using the exact pair count gives

\[
1+c-\frac{(v-w)\delta}{\gamma}=\frac w\gamma>0,
\qquad
J_E\ge\psi I_0,
\qquad
\psi=\frac{\gamma c}{w}=\gamma\frac{n-\ell}{n-1}.
\]

The denominator is positive without any sign assumption on the conditional entropies. It is at most \(1+c\), so \(\phi\le\psi\); admissibility gives \(\psi\le\gamma\). Replacing \(\phi\) by \(\psi\) and \(\vartheta\) by \(\alpha\psi/\gamma\) therefore preserves every later coefficient sign and the proofs of the joint-reference and work bounds. For \(k>n\), the nested conditional Shearer relation has the reverse direction and does not give this strengthening.

## Singlet cut

The chain rule across the complete color complement gives exactly

\[
I(A:B)=I(D_A:B)+I(E_{\mathscr A}:D_B\mid D_A)
+I(E_{\mathscr A}:E_{\mathscr B}\mid D).
\]

Its middle term is \(J_C\). Araki–Lieb bounds only the first term by \(2h\), with \(h=S(D_A)\). Consequently

\[
J\ge\phi\bigl[I(A:B)-2h\bigr]+(1-\phi)J_C.
\]

The full-singlet cut identity includes the charge coherence:

\[
I(A:B)=H(p)+2L_A+C_{\mathrm{ch}}+I_{\mathrm{mult}}.
\]

Combining these statements and using \(\phi/(\gamma d)=\vartheta/d_n\) proves the first line of source (8). Dropping its nonnegative terms and using

\[
\frac{2\vartheta h}{d_n}
\le\frac{2\vartheta\Lambda(n-1)}{n^2-1}
=\frac{2\vartheta\Lambda}{n+1}
\]

proves its second line. The loss concerns the corner Cartan space, rather than the complete diagonal space. This is why it is uniformly \(O(1/n)\) after normalization over every larger original rank.

## Coefficient check

The simple choice in source (19) is admissible for every \(N>n\ge2\). Its two fixed-ratio regimes are separated by \(n-k=n/2\), or \(x=2/3\). Direct substitution gives source (20); the two branches meet at \(\vartheta=1/5\). At \(k=1\), the only admissible choice is \(\ell=n-1\), and

\[
c=\frac1n,\qquad \phi=\frac1{n+1},\qquad
\vartheta=\frac{n+1}{n(n+2)}=\frac{N}{N^2-1}.
\]

In particular, \(N=3,n=2\) gives \(c=1/2\), \(\phi=1/3\), and \(\vartheta=3/8\).

For the optional optimization, differentiating \(c(t)=t(n-t)/[(k+t)(k+t-1)]\) gives a positive denominator and numerator

\[
-(n+2k-1)t^2-2k(k-1)t+nk(k-1).
\]

Its nonnegative zero is the stated \(t_0\). For \(k>1\), the numerator is strictly decreasing on \(t\ge0\), so clipping that zero and checking its adjacent admissible integers gives the discrete maximum. For \(k=1\), the function is decreasing on the admissible interval, and the stated clipping convention is correct.

At a fixed ratio, writing \(r=k/n\), the unconstrained continuous maximizer is \(\ell/n=r/(1+2r)\). It is admissible exactly when \(r\ge1/\sqrt2\), corresponding to \(x\le2-\sqrt2\); otherwise the lower endpoint \(\ell/n=1-r\) is optimal. These two cases give the displayed \(\vartheta_*(x)\). The maximum is \(1/5\) at \(r=1/2\), or \(x=2/3\). This optimizes only the baseline coefficient obtained after discarding \(J_k\).

For the strengthened coefficient, \(\psi\) decreases with \(\ell\), so its optimum is \(\ell=\max\{1,n-k\}\). It gives \(\psi=nk/[N(N-1)]\) for \(k<n\), and \(\psi=\gamma\) for \(k=n\). Thus \(\vartheta=\alpha\min\{1,k/(n-1)\}\), tending to \(x(1-x)\) when \(n\ge k\) and \(n/N\to x\in[1/2,1)\). Its limiting maximum is \(1/4\) at equal halves. The finite-rank value \(3/8\) above is consistent with this explicitly asymptotic statement.

An independent exact-rational calculation using `uv run --no-project python` checked all 41,860 admissible triples \((N,n,\ell)\) with \(N\le80\). The probability bounds, edge-count identity, coefficient bounds, and normalization identity all passed. A further 22,100 checks in the range \(k\le n\) verified the strengthened denominator, \(\psi\) formula, coefficient bounds, and optimizing endpoint. These finite calculations supplement the preceding algebraic proof.

## Joint reference

The corner dilation commutes with the embedded group and is unitary on the cut. It therefore preserves the charge law, cut entropies, charge-coherence entropy, and conditional multiplicity mutual information used in source (21)–(23).

The reference \(\mathcal T_{N,n}\) in source (22) has trace one. On every occupied charge its carrier is the same normalized invariant pair as in the actual state, its corner multiplicity Gibbs factor is faithful, and its boundary factor is the actual conditional boundary state. Positivity of a block density matrix implies that its support lies in the direct sum of the supports of its diagonal blocks. The actual state is therefore supported where this reference is supported, even when a boundary factor is nonfaithful and the actual state has charge coherence.

The charge probabilities have finite entropy. The averaged boundary multiplicity entropy is finite by the direct-sum entropy formula for the actual boundary marginal. The averaged corner Gibbs logarithm has finite expectation by the previously established finite sector energy and relative-entropy identities. These facts justify expansion of the countable block reference without subtracting infinite quantities. They give

\[
\begin{aligned}
D(\widetilde\rho_N\Vert\mathcal T_{N,n})
&=C_{\mathrm{ch}}+
\sum_\lambda p_\lambda
D(\widehat\eta_\lambda\Vert
\Gamma_\lambda\otimes\eta_{B,\lambda})\\
&=C_{\mathrm{ch}}+R_{\mathrm{sec}}+I_{\mathrm{mult}}<\infty.
\end{aligned}
\]

No full-rank singlet property of the reference or of the charge-pinched density is needed. The proof applies the relative-entropy chain rule, not the full-singlet Gibbs variational principle to those states.

Substituting source (8) into (24) first produces the negative terms \(-R_{\mathrm{sec}}-\vartheta(I_{\mathrm{mult}}+C_{\mathrm{ch}})\). The preceding identity rewrites them as

\[
-(1-\vartheta)R_{\mathrm{sec}}-\vartheta R_{\mathrm{joint}}.
\]

The remaining carrier coefficient, label term, Cartan allowance, and retained \(J_C\) term are exactly those in source (25). All relative-entropy coefficients have the claimed sign. Source (26) follows because \(\log d_\lambda\ge0\); combining it with the actual first Casimir moment gives a one-sided high-charge tail bound, with no absolute-tail claim.

## Boundary-preserving map

The Kraus operators in source (27) are bounded: the invariant cutoff is bounded and the subsequent dilation is unitary. Completeness is \(\sum_jK_j^*K_j=\sum_j\chi_j^2=I\), including the exterior branch. Once its optimizing dilations have been selected from the original input, this is a fixed finite-outcome channel.

Each Kraus operator is the identity on the carrier and acts only on the corner multiplicity space within a charge sector. Sectorwise completeness therefore preserves every \(p_\lambda\). Taking the corner partial trace after summing the outcomes preserves each conditional boundary state \(\eta_{B,\lambda}\). The invariant carrier pair is unchanged as well. Thus the reference in source (22) is the same before and after the operation, although charge coherence can change. The source correctly asserts only embedded-singlet support of the output.

The two logarithm expansions in source (28) are exact. In the sector difference, the charge and partition-function terms cancel. In the joint difference, the expectations of the boundary modular terms also cancel. Both remaining energy differences are the original rank-\(n\) corner energy difference; no boundary Hamiltonian is introduced.

Finiteness is preserved. The Gram construction gives finite corner form energy and entropy in every occupied outcome and in their finite mixture. The unchanged boundary marginal is a finite-entropy mixture of the outcome boundary marginals; entropy concavity makes each occupied outcome boundary entropy finite. Subadditivity bounds each joint outcome entropy, and the finite-mixture inequality bounds the joint output entropy. The preserved charge law and conditional boundary states then make the same logarithm expansion and source (23) valid for the output, with finite \(R_{\mathrm{sec}}'\) and \(R_{\mathrm{joint}}'\).

For either the corner input or the full joint input, the Stinespring isometry

\[
V\psi=\sum_j K_j\psi\otimes|j\rangle
\]

preserves entropy. Dephasing its finite outcome cannot decrease entropy; discarding the resulting classical outcome loses at most \(H(\pi)\). Hence both entropy changes in source (28) are bounded below by \(-H(\pi)\). The weights \(1-\vartheta\) and \(\vartheta\) are nonnegative and sum to one, so their combined loss is still only \(H(\pi)\). Together with the exact Gram work identity this gives

\[
\begin{aligned}
(1-\vartheta)R_{\mathrm{sec}}+\vartheta R_{\mathrm{joint}}
\ge{}&(1-\vartheta)R_{\mathrm{sec}}'
+\vartheta R_{\mathrm{joint}}'\\
&+\beta\mathcal W_{K,\epsilon}
-\beta e_{\mathrm{IMS}}-H(\pi).
\end{aligned}
\]

The work coefficient is exactly one. At \(\epsilon=n^{-1}\), the pointwise Gram IMS estimate and the finite outcome count give source (29), uniformly in the larger original rank. The other carrier, overlap, and interaction terms remain evaluated at the original input, so there is no double counting of a changed interaction energy.

## Scope

The new entropy comparison is an unconditional statement for the actual Gibbs state under the specified fixed positive mass and temperature interval. It is also valid for the more general even, permutation-invariant states stated in the source when the requisite entropies are finite. Its carrier interpretation uses full singlet support; its uniform error uses the actual occupation estimate.

The result supplies a positive fraction of carrier and multiplicity compensation at each fixed nontrivial rank ratio and retains the coherent joint Gibbs remainder. The adaptive map extracts the full available work from the weighted relative entropies at subplanar allowance. Replacing the exact overlap gap by this lower bound gives a one-sided pressure estimate; it does not create an equivalent convergence criterion after the remaining nonnegative slack is discarded. The residual carrier, charged heat, and interaction expression still requires a quantitative upper bound. No full-sequence thermal limit or low-temperature coefficient follows from this audit.
