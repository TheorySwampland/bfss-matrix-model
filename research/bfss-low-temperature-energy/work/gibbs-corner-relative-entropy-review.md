# Gibbs corner relative entropy review

This independent audit covers the complete [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), equations (1)–(26) and its unnumbered arguments, on 2026-10-02. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [degree-weighted comparison](degree-weighted-rank-comparison.md) were read. The countable charge identities and the two projection comparisons were derived independently before the source was written. The actual Gibbs estimates and the relevant [conditional recovery](conditional-rank-recovery.md) and [corner flow](corner-coupling-flow.md) arguments were also checked. The companion [entropy-gap source](gibbs-corner-entropy-gap.md) was read in full to verify the final imported bounds and scope paragraphs.

All 26 equations pass. The result is an exact accounting and a set of conditional lower-bound mechanisms; it does not establish a rank limit.

## Audit

| Equation | Result |
| --- | --- |
| (1)–(4) | Pass. The charge Gibbs weight is \(q_\lambda=d_\lambda Z_\lambda^{\rm mult}/Z_n^a\). The carrier contributions cancel in relative entropy, and \(R_{\rm sec}\) has the negative sign in the retained pressure expression. |
| (5)–(7) | Pass. Finite entropy, a common lower energy bound, and finite corner form energy justify every countable sum before the identities are combined. |
| (8)–(12) | Pass. Both relaxation defects are nonnegative, the exact entropy difference need not be, and the uniform criterion has the stated additional requirements. |
| (13)–(16) | Pass. The ambient marginal is faithful, the logarithmic expectations are finite, and the normalized and unnormalized mean-force constants are distinguished. The Petz and projected-support statements have the stated domains. |
| (17)–(20) | Pass. Full-singlet support gives a lower bound on \(D_A\). Relaxing to embedded singlets produces the paired multiplicity trace without an extra carrier dimension. |
| (21)–(22) | Pass. Keeping the exact boundary correction cancels the corner entropy. The resulting embedded-group bounds are identified as existing variational inequalities or their Jensen relaxation. |
| (23)–(26) | Pass. The charge tilt and its integral formula are valid, and the witness identity requires a legitimate lower-bounded heat reference. The negative-quartic inverse flow does not meet that requirement. |

## Countable charge

There is no hidden subtraction of divergent entropies. For a common sector lower bound \(c\), Tonelli gives

\[
\sum_\lambda p_\lambda(E_\lambda-c)=E_A-c<\infty.
\]

It follows that \(\sum p_\lambda|E_\lambda|<\infty\). The direct-sum entropy formula separately makes \(H(p)\), \(\sum p_\lambda\log d_\lambda\), and \(\sum p_\lambda S(\widehat\sigma_\lambda)\) finite. The bounds

\[
-\beta E_\lambda\le\log Z_\lambda^{\rm mult}\le\log Z_n^a
\]

then control both parts of \(\log Z_\lambda^{\rm mult}\) under the actual charge distribution. In particular \(-\sum p_\lambda\log q_\lambda\) is finite. Summing the finite sector Gibbs identities proves finite \(R_{\rm sec}\), and direct-sum relative entropy gives

\[
D_A=D(p\|q)+R_{\rm sec},
\qquad
\sum_\lambda p_\lambda a_\lambda+\chi_A
=L_n-D(p\|q).
\]

These independently reproduce source equation (4). Only occupied sectors need a conditional state; zero-probability sectors contribute zero.

## Entropy criterion

Substituting \(E_A=\alpha(E_N+\Delta E_{N,n})\) into \(D_A=\beta E_A-S_A+\log Z_n^a\) gives

\[
\log Z_N^s-\alpha^{-1}\log Z_n^s
=\alpha^{-1}(L_n-D_A)+\beta\Delta E_{N,n}
-\bigl(\alpha^{-1}S_A-S_N\bigr).
\]

Thus the signs in (9)–(10) are exact. The estimate \(\varepsilon_{N,n}/d\le\Lambda/n\) holds uniformly over every \(N\ge n\), using the separate identity convention at \(N=n\).

For the reverse direction in (12), the original criterion first implies pressure convergence by the tail comparison. Equation (10) then bounds the nonnegative sum \(R_{\rm sec}/d_n+R_{\rm ent}/d\) by \(b_n\), the vanishing tail pressure oscillation, and \(\Lambda/n\). Conversely, those three controls bound \(b_n\). No estimate proving any of these relaxation defects small is obtained by the algebra itself.

## Reference support

The ambient Gibbs state is faithful on the full Hilbert space. Its partial trace and unitary dilation are faithful on the corner. Data processing therefore gives finite \(D_\eta\), and finite \(S_A\) makes \(\operatorname{Tr}\widehat\rho_A(-\log\eta_{N,n})=D_\eta+S_A\) finite. Equation (15) is a difference of finite form expectations, not an assertion that the difference of logarithms is bounded.

The infinite-dimensional Petz statements were checked against [Jenčová, §2.3 and Theorems 2–3](https://link.springer.com/article/10.1007/s11005-024-01775-2). The support-restricted duality construction is the appropriate channel definition. Finite relative entropy permits the equality characterization, and universal recovery gives the stated fidelity inequality. The source does not infer trace-norm convergence from a merely subplanar entropy loss or infer energy control from fidelity.

The additional strictness claim \(\ell_{N,n}>0\) also passes. The global oscillator vacuum belongs to the singlet support, while one deleted-color bosonic creation applied to it belongs to the global adjoint and hence to the orthogonal complement. Both have the same corner vacuum factor. Since the two Gibbs restrictions are faithful on their respective supports, that corner vacuum lies in both reduced support subspaces. Exact recovery of the singlet and ambient pair would recover the nonsinglet complement by linearity; trace-norm contraction would then require orthogonal reduced supports. The contradiction proves strictness at each finite nontrivial rank pair, with no lower bound on its scale.

The operator in (16) is correctly defined only on the support of \(\widehat\rho_A\). Its heat trace is exactly \(Z_N^s\), so this construction cannot provide an independent lower-rank partition function.

## Projection comparison

For the canonical boundary reference, the product-relative-entropy identity is

\[
D(\widetilde\rho_N\|\gamma_n^a\otimes\sigma_B)
=D_A+s\langle Q_B\rangle+\log Z_B+S_A-S_N.
\]

The measurement of \(\widetilde P_N\) has success probability one in the actual state, proving (18). The boundary occupation and entropy bounds control its correction by \(C(N^2-n^2)\), and hence by \(C(N-n)N\), without a comparable-rank assumption. The scalar corner dilation commutes with the embedded \(SU(n)\), so \(\widetilde P_N\le P_H\). Each conjugate carrier pair has one invariant vector, which gives (19).

The cancellation in (21) was checked without replacing \(\kappa_{N,n}\) by a coarse bound. Multiplying its pressure inequality by \(\alpha\) and inserting the actual Gibbs identity leaves exactly

\[
S_N-\beta E_A-s\langle Q_B\rangle\le\log Z_H.
\]

This is the Gibbs variational inequality on the embedded-singlet space. Its finite nonnegative residual is exactly the displayed \(D_H\). Keeping the full \(\widetilde P_N\) probability instead may retain additional information, but its gain is not estimated here.

For the actual boundary reference, support inclusion and finite mutual information justify the same measurement although \(\rho_B\) need not be faithful. The carrier trace contributes \(d_\lambda^{-2}\), and hence

\[
\operatorname{Tr}P_H(\gamma_n^a\otimes\rho_B)
=\sum_\lambda p_\lambda\frac{Z_\lambda^{\rm mult}}{d_\lambda Z_n^a}
=e^{-L_n}\sum_\lambda p_\lambda e^{a_\lambda}.
\]

The projection probability is positive and at most one; \(M_p=\sum p_\lambda e^{a_\lambda}\) is finite and at most \(e^{L_n}\). The actual singlet entropy decomposition gives \(I(A:B)-\chi_A=C_{\rm ch}+I_{\rm mult}\ge0\), so the final bound in (22) exceeds the exact expression by the Jensen gap plus \(C_{\rm ch}+I_{\rm mult}+R_{\rm sec}\). The source correctly labels the \(P_H\) relaxation as a weakening of the existing sector argument.

## Casimir witness

For every finite \(\tau\ge0\), the finite actual Casimir moment makes \(D(p\|q^\tau)\) finite. The exact relation

\[
D(p\|q^\tau)
=D(p\|q)+\tau\mu+\log(Z_{n,\tau}/Z_n^a)
\]

proves (24), including the minus sign of the Casimir penalty in the lower bound on \(D_A\). The infimum is taken only after using nonnegativity separately for each penalty.

For \(\tau>0\), all derivatives needed in (25) are dominated by the ambient heat trace times a bounded function \(C^j e^{-\tau C}\). At fixed rank, dominated convergence as \(\tau\to\infty\) retains exactly the trivial representation. Integrating the derivative gives (25), without an interchange of rank and penalty limits. Quantitative recovery at a rank-dependent penalty remains an additional estimate.

Equation (26) follows by subtracting two finite Gibbs relative-entropy identities. Its inverse-flow example is restricted to \(n\ge3\), where the negative added-quartic coefficient is already proved to make the form unbounded below. This is a failure of that proposed reference Hamiltonian; it is not a counterexample to a Gibbs-specific cancellation by another method.

The sharpened Casimir estimate imported from the entropy-gap source also passes directly: multiplying its exact Haar coefficient by \(C_0N^4\) gives \(2C_0 n d_n(k/N)\,N^4/[(N^2-1)(N^2-4)]\). The final rational factor is at most \(81/40\), with equality at \(N=3\), so \(\mu\le(81/20)C_0 n d_n k/N\). Thus the penalty bound \(\tau\mu/d_n\le(81/20)C_0\tau nk/N\) is uniform over all larger ranks. The companion's separate label and five-gap estimates justify the source's stated \(O(1/n)\) reduction without assuming that the whole entropy slack vanishes.

## Scope

The source preserves the actual interacting Gibbs state, full fermion content, fixed regulator, and prescribed order of limits throughout. The exact accounting, finite-rank strict DPI loss, and genuine projection and Casimir lower bounds pass. The full-projection gain, screened heat ratio, soft-Gauss recovery scale, and their possible compensation with the interaction term remain unproved. No pressure, energy, mass-removal, or low-temperature limit follows from this audit.
