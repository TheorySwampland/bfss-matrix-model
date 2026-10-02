# Charge carrier tail review

All seventeen equations in [Charge carrier tail](charge-carrier-tail.md) pass independent review. The positive result is a uniform weighted tail estimate for the actual BFSS Gibbs corner: the carrier entropy above \(C_2=rn^3\), divided by \(n^2\), is \(O(\log r/r)\), and the combined charged heat and carrier term has an upper truncation error \(O(1/r)\). The Gaussian reference supplies a separate, explicitly scoped limitation on replacing the remaining charge information by its first Casimir moment and label entropy.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), and [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md) were read. The inherited reference projection bound was checked against [cutoff rank comparison](cutoff-rank-comparison.md#projection-cost), and the relevant oscillator domination was read in [radial core reduction](radial-core-reduction.md#matrix-heat-domination). A second reviewer independently checked the representation bound, Gaussian moment, carrier comparison, soft-penalty optimization, and tail algebra. No canonical file or physical Hamiltonian is changed by this review.

## Representation estimate

Equations (1)–(4) use the prescribed normalization, with roots of squared length two and \(C_{\mathrm{ad}}=2n\). Center neutrality is essential to the stated construction: it makes the zero-sum highest-weight coordinates integral, so their positive and negative parts are ordinary partitions of the same integer size \(\ell_\lambda\).

If exactly \(a\) entries are positive, the cross contribution to the linear Casimir term is

\[
\sum_{i\le a<j}(\lambda_i-\lambda_j)
=(n-a)\ell_\lambda-a(-\ell_\lambda)
=n\ell_\lambda.
\]

All other differences are nonnegative. Adding \(\|\lambda\|^2\) gives equation (2), without an estimate depending on the number of nonzero rows.

For the positive partition \(\xi\) and the reversed absolute negative partition \(\zeta\), the highest weights of \(S_\xi(\mathbb C^n)\) and \(S_\zeta(\mathbb C^n)^*\) add to \(\lambda\). Their positive and negative supports occupy disjoint positions. The Cartan component therefore gives the first dimension inequality in (3). Cauchy decomposition gives, for either partition of size \(\ell\),

\[
(\dim S_\nu(\mathbb C^n))^2
\le\dim\operatorname{Sym}^{\ell}(\mathbb C^n\otimes\mathbb C^n)
=\binom{n^2+\ell-1}{\ell}.
\]

The source's explicit derivation by diagonal symmetric-group invariants is valid: Schur–Weyl decomposition and Schur's lemma retain one invariant for each pair of equal partition labels. Multiplying the two square-root dimension bounds leaves one binomial coefficient. In particular, there is no missing factor two in the logarithmic bound. The elementary binomial entropy estimate and \(C_\lambda\ge n\ell_\lambda\) prove (3). The function \(g\) has \(g'(v)=\log(1+1/v)>0\) and \(g''(v)=-1/[v(1+v)]<0\) for \(v>0\), so Jensen proves (4). At zero moment the distribution is supported on the trivial representation. Finite first moment makes the right side finite and therefore also proves integrability of the carrier logarithm.

The actual-corner consequence uses \(d=n^2-1\le n^2\) in the reviewed bound \(\mu\le cnd(N-n)/N\). It is uniform for every \(N\ge n\), and its vanishing claim applies when the deleted fraction tends to zero. A fixed positive deleted fraction gives a bounded allowance, not a vanishing one.

## Weighted tail

Equation (5) is equation (4) applied to the normalized conditional distribution on \(T\), followed by multiplication by its probability \(\delta\). The zero-probability convention is correct. For \(T=\{C_\lambda>rn^3\}\), Markov gives \(\delta\le c/r\le1\). The derivative

\[
\frac{d}{d\delta}\left[\delta g(c/\delta)\right]
=\log(1+c/\delta)>0
\]

justifies substituting \(c/r\) after conditional Jensen. This proves (6). Its large-\(r\) behavior follows from \(g(r)=\log r+1+O(r^{-1})\).

Equation (7) retains the actual carrier factor in the sector heat trace. The exact identity

\[
a_\lambda+2\log d_\lambda
=\log\frac{d_\lambda Z_\lambda^{\mathrm{mult}}}{Z_n^{\mathrm s}}
\le\log\frac{Z_n^{\mathrm a}}{Z_n^{\mathrm s}}
\le Bn^2
\]

holds sector by sector because the numerator is one nonnegative summand of the ambient trace. Therefore the omitted weighted tail is at most \(Bn^2\delta\le Bcn^2/r\). This is stronger than estimating charged excess and carrier entropy separately. It proves an upper truncation error only: a negative discarded tail is not bounded in absolute value by this argument.

For actual corners, the countable-sector finiteness argument in the relative-entropy source makes the split legitimate before rearrangement. All constants are uniform at fixed positive mass on a compact positive inverse-temperature interval. The proof does not require a supremum of the charged multiplicity excess over a growing set of representations.

## Gaussian moment

Equations (8)–(12) keep nine bosonic and eight complex fermionic adjoint species. The oscillator reference and its full ambient Gibbs charge distribution are distinct from the BFSS Hamiltonian and its singlet corner distribution.

For one traceless one-particle generator, the bosonic covariance is \(u(1+u)\operatorname{Tr}_{\mathrm{ad}}T^aT^b\), while the maximally mixed fermionic covariance is \(\tfrac14\operatorname{Tr}_{\mathrm{ad}}T^aT^b\). The trace-zero property removes the disconnected contribution in each species and every cross-species contribution. Since \(\sum_a\operatorname{Tr}_{\mathrm{ad}}(T^a)^2=2nd\), the full expectation is

\[
2nd\left[9u(1+u)+\frac84\right]
=nd[18u(1+u)+4].
\]

This checks the normalization and the factor four from the complete fermion space in (11). Thermal bosonic occupation has finite polynomial moments at every fixed \(\beta\Omega>0\); finite-occupation truncation therefore justifies the unbounded-generator calculation. The inherited highest-weight entropy estimate then proves (12), with an \(O(n)\) upper bound and no claim of a matching lower bound for label entropy.

## Carrier and soft penalty

Equation (13) is the existing reference projection estimate. The oscillator zero-point factor cancels in its ratio. Its character argument applies to exactly the same Fock representation and fugacity as the source uses.

Both factors of the Gaussian reference character are nonnegative. Character projection thus gives \(Z_\lambda^{\mathrm{G,mult}}/d_\lambda\le Z_n^{\mathrm{G,s}}\). After multiplication by \(d_\lambda/Z_n^{\mathrm{G,a}}\), this is \(\log q_\lambda\le2\log d_\lambda-L_{\mathrm G}\). Averaging over occupied sectors gives (14), with the stated sign of \(H(q)\). The finite moment and equation (4) justify averaging the carrier logarithm. Combining (4), (11), and (14) establishes both an \(O(n^2)\) upper bound and a strictly positive normalized lower limit for the reference carrier entropy.

For (15)–(16), the ratio \(Z_{n,\tau}^{\mathrm G}/Z_n^{\mathrm{G,a}}\) is precisely \(\mathbb E_q e^{-\tau C_\lambda}\). Scalar Jensen gives its logarithm at least \(-\tau\mu_{\mathrm G}\). The singlet term independently gives \(F_n^{\mathrm G}(\tau)\ge0\). Consequently \(\tau_n n\to0\) leaves \(\liminf n^{-2}F_n^{\mathrm G}(\tau_n)\ge1\) at fixed \(\beta,\Omega\), along any diverging sequence of ranks.

Finally, the lower envelope for the expression in (17) is

\[
\tau M+\max\{0,L_{\mathrm G}-\tau\mu_{\mathrm G}\}.
\]

When \(M<\mu_{\mathrm G}\), its minimum is at \(\tau=L_{\mathrm G}/\mu_{\mathrm G}\); when \(M\ge\mu_{\mathrm G}\), it is at zero. This proves (17), including \(M=0\). At \(M=\mu_{\mathrm G}\), the actual expression also attains the lower bound at zero, proving the asserted equality. The specialization \(M=cnd\) has the stated strictly positive normalized lower limit for every fixed \(c>0\).

## Verdict

The actual BFSS result is the weighted carrier bound and the upper truncation bound (7). The Gaussian result shows that an \(O(n^3)\) Casimir moment and an \(O(n)\) label entropy alone allow a leading carrier contribution, even for an exact thermal reference distribution. Its lower soft-heat bound is not transferred to the interacting BFSS heat trace. The source correctly leaves low-charge excess, interaction and overlap compensation, full-sequence pressure convergence, regulator removal, and the requested low-temperature coefficient unresolved.
