# Charge carrier tail

A first Casimir moment controls the high-charge carrier entropy for every center-neutral \(SU(n)\) charge distribution. Applied to the actual BFSS Gibbs corner, the carrier tail above \(C_2=rn^3\), divided by \(n^2\), is uniformly \(O(\log r/r)\). Keeping the representation dimension inside the charged heat contribution improves its one-sided truncation error to \(O(1/r)\). Both estimates retain the actual charge probabilities and are uniform over every larger original rank.

The complete Gaussian oscillator reference supplies a scoped test of what remains. Its charge moment is \(O(n^3)\) and its label entropy is \(O(n)\), while its mean carrier entropy is \(O(n^2)\) with a strictly positive lower bound after normalization. Its soft Gauss heat trace cannot recover its singlet trace at a penalty \(\tau n\to0\). Thus the charges surviving a controlled tail truncation can still contribute at leading order.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md), [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md), and [conditional rank recovery](conditional-rank-recovery.md) were read. The reference projection estimate below is an existing theorem from [cutoff rank comparison](cutoff-rank-comparison.md#projection-cost); its proof is not repeated. The new moment, soft-penalty, carrier, and weighted-tail conclusions receive an [independent review](charge-carrier-tail-review.md). No canonical result or prescribed Hamiltonian is changed.

## Dimension from Casimir

Fix \(n\ge2\) and \(d=n^2-1\). Let \(\lambda\) be any center-neutral \(SU(n)\) highest weight, with Casimir convention \(C_{\mathrm{ad}}=2n\). In the root-length-two convention it has decreasing integer coordinates \(\lambda_1\ge\cdots\ge\lambda_n\) with zero sum. Put

\[
\ell_\lambda=\sum_{\lambda_i>0}\lambda_i
=-\sum_{\lambda_i<0}\lambda_i,
\qquad
g(v)=(1+v)\log(1+v)-v\log v,
\quad g(0)=0.
\tag{1}
\]

If \(a\) coordinates are positive, the contribution to \(\sum_{i<j}(\lambda_i-\lambda_j)\) from \(i\le a<j\) is exactly \(n\ell_\lambda\); every omitted difference is nonnegative. Thus

\[
C_\lambda
=\|\lambda\|^2+2\langle\varrho,\lambda\rangle
=\|\lambda\|^2+\sum_{i<j}(\lambda_i-\lambda_j)
\ge n\ell_\lambda.
\tag{2}
\]

Let \(\xi\) and \(\zeta\) be the positive and negative partitions of \(\lambda\), each of size \(\ell_\lambda\). The representation \(V_\lambda\) is the Cartan component of \(S_\xi(\mathbb C^n)\otimes S_\zeta(\mathbb C^n)^*\). The Cauchy decomposition of \(\operatorname{Sym}^{\ell_\lambda}(\mathbb C^n\otimes\mathbb C^n)\) gives \((\dim S_\nu(\mathbb C^n))^2\le\binom{n^2+\ell_\lambda-1}{\ell_\lambda}\) for each partition \(\nu\) of that size. Indeed, take diagonal symmetric-group invariants in \((\mathbb C^n)^{\otimes\ell_\lambda}\otimes(\mathbb C^n)^{\otimes\ell_\lambda}\); Schur–Weyl decomposition and Schur's lemma retain each equal partition pair once. Consequently

\[
\begin{aligned}
d_\lambda
&\le
\dim S_\xi(\mathbb C^n)\dim S_\zeta(\mathbb C^n)
\le\binom{n^2+\ell_\lambda-1}{\ell_\lambda},\\
\log d_\lambda
&\le n^2g(\ell_\lambda/n^2)
\le n^2g(C_\lambda/n^3).
\end{aligned}
\tag{3}
\]

For the middle bound, use \(\binom{n^2+\ell-1}{\ell}\le\binom{n^2+\ell}{\ell}\) and the binomial entropy bound. The trivial representation is covered by \(\ell=0\).

Since \(g\) is increasing and concave, any center-neutral charge distribution \(p\) with moment \(\mu=\sum p_\lambda C_\lambda<\infty\) satisfies

\[
\boxed{
\sum_\lambda p_\lambda\log d_\lambda
\le n^2g(\mu/n^3).
}
\tag{4}
\]

For the actual rank-\(N\) Gibbs corner, the reviewed uniform moment gives \(\mu\le cnd(N-n)/N\), where \(c=81C_0/20\). Equation (4) therefore bounds its mean carrier entropy divided by \(n^2\) by \(g(c(N-n)/N)\), uniformly over all \(N\ge n\). This tends to zero for nearby ranks, but not for a fixed positive deleted fraction. The exact reference (14) shows why an \(O(n^3)\) moment alone does not improve this conclusion to global vanishing.

## Weighted cutoff

For a charge event \(T\), let \(\delta=\sum_{\lambda\in T}p_\lambda\) and \(\mu_T=\sum_{\lambda\in T}p_\lambda C_\lambda\). Applying (4) to the conditional distribution gives

\[
\frac1{n^2}\sum_{\lambda\in T}p_\lambda\log d_\lambda
\le
\delta\,g\!\left(\frac{\mu_T}{\delta n^3}\right),
\tag{5}
\]

with value zero if \(\delta=0\). Suppose \(\mu\le cn^3\), and choose \(r\ge c>0\). For \(T=\{C_\lambda>rn^3\}\), Markov gives \(\delta\le c/r\). The function \(\delta\mapsto\delta g(c/\delta)\) is increasing, since its derivative is \(\log(1+c/\delta)>0\). Thus

\[
\boxed{
\frac1{n^2}
\sum_{C_\lambda>rn^3}p_\lambda\log d_\lambda
\le\frac cr\,g(r).
}
\tag{6}
\]

For the actual BFSS heat traces, retain the carrier dimension inside \(a_\lambda+2\log d_\lambda\), where \(a_\lambda=\log[Z_\lambda^{\mathrm{mult}}/(d_\lambda Z_n^{\mathrm s})]\). Each ambient sector trace is at most the complete ambient trace, so
\[
a_\lambda+2\log d_\lambda
=\log\frac{d_\lambda Z_\lambda^{\mathrm{mult}}}{Z_n^{\mathrm s}}
\le\log\frac{Z_n^{\mathrm a}}{Z_n^{\mathrm s}}
\le Bn^2.
\]
The last inequality is the established fixed-mass heat bound, with \(B\ge0\) uniform on a compact positive inverse-temperature interval. Markov's inequality now gives the sharper combined truncation, without a supremum over charged multiplicity excesses:

\[
\boxed{
\sum_\lambda p_\lambda(a_\lambda+2\log d_\lambda)
\le
\sum_{C_\lambda\le rn^3}
p_\lambda(a_\lambda+2\log d_\lambda)
+n^2\frac{Bc}{r}.
}
\tag{7}
\]

For the actual Gibbs corner one may take the same \(c=81C_0/20\) for every \(N\ge n\). Since \(g(r)=\log r+1+O(r^{-1})\), the separate carrier error in (6) is \(O(\log r/r)\), while the combined one-sided error in (7) is \(O(1/r)\), uniformly in both ranks. No absolute bound on the combined tail is asserted. Negative sector and overlap relative-entropy terms in the full comparison may still be retained; the estimate only bounds the displayed charge numerator's discarded tail.

## Reference moment

Fix \(n\ge2\), \(d=n^2-1\), \(\Omega>0\), and \(\beta>0\). On the same nine-adjoint bosonic and eight-complex-adjoint fermionic Fock representation used for BFSS, take the reference

\[
H_n^{\mathrm G}=\Omega(Q_n+9d/2)\otimes I_{\mathrm F},
\qquad
u=(e^{\beta\Omega}-1)^{-1},
\qquad
A(u)=18u(1+u)+4.
\tag{8}
\]

Here \(Q_n\) is bosonic oscillator occupation, with the corresponding oscillator coordinates; its gauge representation is independent of the oscillator frequency. All fermions remain present with zero reference energy. This operator is a reference, not the BFSS Hamiltonian. Use superscripts \({\mathrm a}\), \({\mathrm s}\), and \({\mathrm{mult}}\) for its ambient, singlet, and multiplicity traces, and define its actual ambient charge probabilities by

\[
q_\lambda
=\frac{d_\lambda Z_{\lambda}^{\mathrm{G,mult}}}
{Z_n^{\mathrm{G,a}}},
\qquad
\mu_{\mathrm G}=\sum_\lambda q_\lambda C_\lambda,
\qquad
L_{\mathrm G}=\log\frac{Z_n^{\mathrm{G,a}}}{Z_n^{\mathrm{G,s}}}.
\tag{9}
\]

Every occurring charge is center neutral. The Casimir convention is the prescribed one, \(C_{\mathrm{ad}}=2n\).

Let \(T^a\) be a Hermitian adjoint one-particle generator. It is traceless and obeys \(\operatorname{Tr}_{\mathrm{ad}}T^aT^b=2n\delta_{ab}\). Wick contraction in one bosonic thermal species and one maximally mixed complex fermionic species gives, respectively,

\[
\begin{aligned}
\left\langle(b^\dagger T^ab)(b^\dagger T^bb)\right\rangle
&=u(1+u)\operatorname{Tr}_{\mathrm{ad}}T^aT^b,\\
\left\langle(c^\dagger T^ac)(c^\dagger T^bc)\right\rangle
&=\tfrac14\operatorname{Tr}_{\mathrm{ad}}T^aT^b.
\end{aligned}
\tag{10}
\]

Each generator has zero mean, so cross terms between the independent species vanish. Summing nine bosonic and eight fermionic copies and then summing \(a\) proves the exact moment

\[
\boxed{\mu_{\mathrm G}=nd\,A(u).}
\tag{11}
\]

The highest-weight entropy estimate from [Gibbs corner entropy gap, equations (19)–(21)](gibbs-corner-entropy-gap.md#uniform-gibbs-label-bound) applies to any distribution with a finite Casimir moment, not just a corner. Therefore

\[
H(q)\le2\pi\sqrt{\frac{2\mu_{\mathrm G}}{3n}}
=2\pi\sqrt{\frac{2dA(u)}3}=O_{\beta,\Omega}(n).
\tag{12}
\]

The independent occupation variables have finite moments of every order at fixed \(u\), justifying (10)–(11) by finite-occupation truncation and passage to the limit.

## Carrier lower bound

The reference projection theorem, applied at bosonic fugacity \(e^{-\beta\Omega}\), states

\[
\frac{Z_n^{\mathrm{G,s}}}{Z_n^{\mathrm{G,a}}}
\le e n^2e^{-n^2},
\qquad
L_{\mathrm G}\ge n^2-1-2\log n.
\tag{13}
\]

The zero-point factor cancels in this ratio. The same exact reference has a nonnegative gauge-twisted character: the bosonic oscillator character and the complete fermion character are each nonnegative. Character projection and \(|\chi_\lambda|\le d_\lambda\) give \(Z_\lambda^{\mathrm{G,mult}}\le d_\lambda Z_n^{\mathrm{G,s}}\), hence \(q_\lambda\le d_\lambda^2e^{-L_{\mathrm G}}\). Averaging its logarithm yields

\[
\boxed{
2\sum_\lambda q_\lambda\log d_\lambda
\ge L_{\mathrm G}-H(q)
\ge n^2-1-2\log n
-2\pi\sqrt{\frac{2dA(u)}3}.
}
\tag{14}
\]

The carrier sum is finite, either from the finite entropy of the complete reference or from (4). Equations (11), (12), and (14) use the exact same charge distribution. They do not replace it by a supremum sector or an artificial distribution.

## Soft penalty

For \(\tau\ge0\), put

\[
Z_{n,\tau}^{\mathrm G}
=\sum_\lambda d_\lambda Z_\lambda^{\mathrm{G,mult}}
e^{-\tau C_\lambda},
\qquad
F_n^{\mathrm G}(\tau)
=\log\frac{Z_{n,\tau}^{\mathrm G}}{Z_n^{\mathrm{G,s}}}.
\tag{15}
\]

The unpenalized singlet summand gives \(F_n^{\mathrm G}(\tau)\ge0\). Jensen's inequality for the exact distribution (9) gives the additional lower bound

\[
\boxed{
F_n^{\mathrm G}(\tau)
\ge L_{\mathrm G}-\tau\mu_{\mathrm G}
\ge n^2-1-2\log n-\tau ndA(u).
}
\tag{16}
\]

Consequently, for fixed \(\beta,\Omega\) and every sequence \(\tau_n n\to0\), the normalized soft gap has lower limit at least one. Allowing the intermediate rank to be any diverging sequence does not alter this assertion when the penalty times that rank tends to zero.

There is also a uniform optimization statement. For any prescribed nonnegative moment allowance \(M\), minimizing the two affine lower bounds \(0\) and \(L_{\mathrm G}-\tau\mu_{\mathrm G}\) proves

\[
\boxed{
\inf_{\tau\ge0}
\bigl[F_n^{\mathrm G}(\tau)+\tau M\bigr]
\ge
L_{\mathrm G}\min\left\{1,\frac{M}{\mu_{\mathrm G}}\right\}.
}
\tag{17}
\]

At \(M=\mu_{\mathrm G}\), equality holds in (17): the lower bound is \(L_{\mathrm G}\), and \(\tau=0\) attains it. Thus the optimized expression with the exact reference moment is precisely its ambient-to-singlet gap.

Here \(\mu_{\mathrm G}>0\) because all fermions are retained. In particular, taking \(M=cnd\) with fixed \(c>0\) leaves a normalized lower limit at least \(\min\{1,c/A(u)\}>0\), even after optimizing \(\tau\). This concerns a bound that pays the displayed moment allowance; it does not identify the actual BFSS corner moment with \(\mu_{\mathrm G}\).

## Scope

Equation (7) is a genuine weighted truncation of the actual Gibbs charge contribution. It does not establish a small low-charge excess, neutralize carriers, or control their compensation with the interaction and overlap terms. In particular the cutoff required by this estimate is above the natural \(n^3\) Casimir scale, rather than a sub-\(n^3\) cutoff.

Equations (14), (16), and (17) are exact Gaussian-reference obstructions to treating a small Casimir penalty or small label entropy as a negligible projection cost. The BFSS matrix heat domination is an upper comparison with such a reference and does not turn this reference lower bound into a lower bound for the interacting BFSS soft heat ratio. No interacting counterexample, full-sequence pressure limit, mass-removal limit, or low-temperature coefficient is claimed.
