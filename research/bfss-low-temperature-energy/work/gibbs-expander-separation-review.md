# Gibbs expander separation review

The complete thirteen-equation source [Gibbs expander separation](gibbs-expander-separation.md) passes this independent audit. The rectangular estimate, coarea constants, bounded expander construction, actual Gibbs statement, corner-marginal extension, and invariant-event conditioning argument are valid with their stated scope. No mathematical correction is required.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [block irreducibility theorem](gibbs-block-irreducibility.md), its [independent review](gibbs-block-irreducibility-review.md), and the actual-input conditioning section of [the partial-screen source](radial-screen-control.md#charge-conditioning) were read. The finite-dimensional inequalities were independently derived before reading the completed source. Hastings's primary paper was checked directly for the expander input. This review does not modify the source or canonical result.

## Rectangular estimate

Use singular coordinates for \(Z\), with singular values \(s_1,\ldots,s_q\) and \(n-q\) additional zero values for \(S=(ZZ^*)^{1/2}\). For an unordered pair \(i<j\le q\), the two entries of \(A_IZ-ZB_I\) contribute

\[
|s_ja-s_ib|^2+|s_ia-s_jb|^2
=\frac12\left[(s_i-s_j)^2|a+b|^2+(s_i+s_j)^2|a-b|^2\right].
\tag{R1}
\]

Minimizing over the opposite Hermitian matrix entry gives exactly the coefficient \((s_i^2-s_j^2)^2/(s_i^2+s_j^2)\) in the source, with value zero if the denominator vanishes. Since \((s_i+s_j)^2\ge s_i^2+s_j^2\), this coefficient is at least \((s_i-s_j)^2\). The Hilbert--Schmidt commutator norm counts both ordered entries, giving the stated factor two. Each extra rectangular row contributes \(s_j^2|(A_I)_{ij}|^2\) to the intertwiner energy and twice that amount to the \(A_I\) commutator norm. Diagonal entries of the intertwiner energy are nonnegative. This verifies source equations (2)--(3), including singular \(Z\).

For the normalized \(Z\), one has \(\|T\|_{\rm HS}=1\). If \(v=\|T-(\operatorname{Tr}T/q)1_q\|_{\rm HS}^2\), positivity of \(T\) gives

\[
0\le v\le1,\qquad
\left\|T-\frac1{\sqrt q}1_q\right\|_{\rm HS}^2
=2(1-\sqrt{1-v})\le2v\le4e/g.
\tag{R2}
\]

Each singular value at most \(1/(2\sqrt q)\) contributes at least \(1/(4q)\) to the squared distance in (R2). There are therefore at most \(16eq/g\) such values. The source uses the strict condition \(e<g/32\), which guarantees more than \(q/2\) values above the threshold and avoids any endpoint ambiguity.

## Coarea and gap

For \(P_t=\mathbf1_{(t,\infty)}(S)\), integration over positive thresholds counts each interval between two padded singular values exactly once. Both ordered matrix entries remain in the sum:

\[
\int_0^\infty\sum_I\|[A_I,P_t]\|_{\rm HS}^2\,dt
=\sum_{i,j,I}|(A_I)_{ij}|^2|s_i-s_j|
\le\sqrt{Kn}\sqrt{2e}.
\tag{R3}
\]

The interval \([1/(4\sqrt q),1/(2\sqrt q)]\) has length \(1/(4\sqrt q)\). Throughout it the spectral projection has rank at most \(q\) and, under the preceding small-energy hypothesis, greater than \(q/2\). Averaging (R3) proves the source's bound \(4\sqrt{2Knqe}\) for some such projection. The integrand has finitely many jumps, so a threshold realizing a value no greater than its average can be selected without a regularity issue.

Combining this bound with leakage squared at least \(\kappa n\) gives

\[
\kappa^2n^2\le32Knqe,\qquad
e\ge\frac{\kappa^2n}{32Kq}.
\tag{R4}
\]

If \(e\) is smaller than both this value and \(g/32\), the resulting contradiction proves equation (10). Homogeneity covers every nonzero \(Z\), and the zero vector is immediate. Neither the inverse of \(T\) nor an operator-norm bound on \(A\) is required.

## Expander input

[Hastings, *Random Unitaries Give Quantum Expanders*, pages 1--2, equations (1)--(3)](https://arxiv.org/pdf/0706.0556) states convergence in probability of the nontrivial spectral radius of the Hermitian paired-unitary channel to \(2\sqrt{D-1}/D\). For \(D=8\), this is \(\sqrt7/4<3/4\). Consequently every sufficiently large integer \(q\) admits a choice with nontrivial spectral radius at most \(3/4\); existence is not restricted to a subsequence of dimensions.

For the centered real and imaginary parts of its four unitaries, the parallelogram identity gives

\[
\sum_{I=1}^8\|[B_I,H]\|_{\rm HS}^2
=\sum_{j=1}^4\|[U_j,H]\|_{\rm HS}^2
=8\langle H,(1-\Phi)H\rangle_{\rm HS}.
\tag{R5}
\]

The channel fixes the identity and has upper spectral bound \(3/4\) on its traceless subspace. Thus (R5) gives \(g=2\). Scalar centering changes no commutator and raises each operator-norm bound from at most one to at most two. Since the squared real and imaginary parts of a unitary sum to the identity, their total squared Hilbert--Schmidt norm before centering is \(4q\); orthogonal projection away from the scalar subspace decreases it. Appending \(B_9=0\) proves equation (11).

The classical energy assertion also follows directly. At ambient rank \(M\), the scalar regulator is at most \(2Mm^2q\). The commutator bound in the source gives, for example, quartic energy at most \(128Mq\), since \(\sum_I\|B_I\|_{\rm op}^2\le32\) and \(\sum_I\|B_I\|_{\rm HS}^2\le4q\). This controls a classical coordinate tuple; it supplies no quantum localization or rotor kinetic estimate.

## Actual probability

The deterministic hypothesis (9) follows from block irreducibility only when its entire projection-rank interval lies in the theorem's macroscopic range. The source imposes \(0<\zeta_-\le q/n\le\zeta_+\le1/2\) and chooses a fixed positive \(\eta\le\zeta_-/2\). Therefore

\[
\eta n\le q/2\le q\le n/2\le(1-\eta)n.
\tag{R6}
\]

Outside the block-irreducibility exceptional event, the radial bound and (9) consequently hold with \(\kappa=\varepsilon^2\). Moreover \(n/q\ge1/\zeta_+\), which gives exactly the constant in source equation (13). The good event depends only on \(A\), so its conclusion is simultaneous for every \(B\) satisfying the prescribed gap. No union bound over expanders is taken.

The corner-marginal extension uses a position-measure comparison, not a false assumption that the corner is a singlet. If \(A\) denotes the \(\mathfrak{su}(n)\) coordinates inside rank \(N\), the reviewed Gaussian domination yields, for every corner position event \(E\),

\[
\mu_A(E)
\le e^{(N^2-1)A_{\beta,m}}\,
\nu_{n,(N/n)q_{\beta,m}}(E).
\tag{R7}
\]

The equality of Gaussian marginals follows from the orthogonal decomposition of the traceless color coordinates: each retained real coordinate has variance \(1/(2Nq_{\beta,m})\), equal to the rank-\(n\) Gaussian variance with parameter \((N/n)q_{\beta,m}\). If \(n/N\ge a_0>0\), that parameter remains between \(q_-\) and \(q_+/a_0\), while the positive part of the domination exponent is at most \(A_+n^2/a_0^2\). These are exactly the uniform bounds needed to repeat the radial Chernoff estimate, projection covering, and fixed-projection small-ball argument. Their exponents scale with \(n^2\); choosing the constants again gives the claimed \(2e^{-\gamma n^2}\) failure bound. The individual net events need not be gauge invariant, because the original Gaussian domination applies to every measurable position event.

For fixed \(B\), the failure event in (13) is nevertheless gauge invariant in \(A\): replacing \(A_I\) by \(UA_IU^*\) and \(Z\) by \(UZ\) preserves both energy and normalization. Its indicator is measurable because the minimum over the unit sphere in the finite-dimensional intertwiner space is continuous in \(A\).

## Localization and charge

Let \(M_E\) be multiplication by the corner failure-event indicator, including the identity on corner fermions. For a radial cutoff \(0\le\chi\le1\), \(M_E\) and \(\chi\) commute as multiplication operators. Thus

\[
\operatorname{Tr}(M_E\chi\rho\chi)
=\operatorname{Tr}(\rho\,\chi^2M_E)
\le\operatorname{Tr}(\rho M_E).
\tag{R8}
\]

Normalizing the localized state divides the probability by its localization success probability. The same identity holds when \(\chi\) acts on the full rank-\(N\) variables and the event is retained-corner multiplication, before taking the boundary partial trace.

Gauge invariance of \(E\) implies that \(M_E\) commutes with the full corner gauge representation, including its fermionic action, and hence with the spectral projector \(P_C\) of the corner Casimir. Therefore

\[
\operatorname{Tr}(M_EP_C\rho_AP_C)
=\operatorname{Tr}(\rho_AP_CM_EP_C)
\le\operatorname{Tr}(\rho_AM_E).
\tag{R9}
\]

The inequality uses the bounded positive-operator relation \(P_CM_EP_C\le M_E\). Division by \(s=\operatorname{Tr}(\rho_AP_C)>0\) proves precisely the source's \(s^{-1}\) conditioning factor. The actual radial and charge-conditioned input in the partial-screen source has these invariances. No extension to arbitrary noninvariant position events after Casimir conditioning is used.

## Geometric scope

The anti-Hermitian off-block generator \(K_Z\) has squared norm \(2\|Z\|_{\rm HS}^2\), while its orbit energy is \(2e_{A,B}(Z)\). The factors cancel, so the orbit Gram lower eigenvalue is exactly the intertwiner lower bound, without an additional factor two.

The probability law is that of the actual rank-\(n\) Gibbs tuple, or an actual retained corner with the specified localization and conditioning. Appending the chosen \(B\) does not assert that the resulting rank-\(n+q\) tuple has the enlarged Gibbs law. The result controls its off-block orbit inertia only. The dependence on the fixed relative rank and mass remains explicit; in particular there is no positive uniform constant as the added fraction tends to zero. The source correctly makes no claim about the BFSS potential Hessian, a global gauge slice, a quantum spectator rotor, full singlet recovery, or a rank-pressure limit.
