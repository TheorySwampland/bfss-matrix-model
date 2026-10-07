# Unitary word charge heat review

Lacia independently read the entire final [source](unitary-word-charge-heat24.md) once, including all twenty numbered displays and every paragraph. The full [entry](../ENTRY.md) and [problem](../input/problem.md) were already read during this assignment. The finalized [adjoint source](unitary-word-adjoint-heat23.md) and its [complete review](unitary-word-adjoint-heat-review23.md) supply the explicitly reused mixing, base-frame, ambient form, and original-singlet energy estimates. This review checks the new boundary-word identity, polar connection, tensor derivative, representation convention, physical domain, and normalized heat consequence in full. No child reviewer was spawned and no source, canonical file, status, journal, or commit was changed.

**Verdict.** All twenty displays and their scope assertions pass. No correction is required. In particular, the left/right signs, derivative-row factors, explicit residual constant, Casimir normalization, dual multiplicity convention, and fixed-cap \(O(N^{3/2}\log N)\) rate are correct. The result remains a local Dirichlet heat comparison, with no cap-removal or Gibbs-localization conclusion.

## Domain and representation

Equations (1)–(4) consistently retain the original operator-norm cap and the unscaled collective inertia. The nonempty-domain implication \(g<36R^2\) gives \(0<\delta<1\). The even length \(L=2M\) satisfies \(r^M\le(N+s)^{-8}\); since \(N\ge2\), \(s\ge1\), this implies the older frame thresholds \(r^{L-1}\le(4N^4)^{-1}\) and \(N^2r^L\le1/2\). The base derivative estimate therefore remains valid for this longer length. The Choi remainder for length zero is also valid: \(S_0=|I\rangle\!\rangle\langle\!\langle I|\) obeys \(\|S_0-I/N\|\le N\).

The external factor is one fixed isometric intertwining copy of \(V_\lambda\), not its entire isotypic component inside the tensor power. The source invariant Hilbert space realizes the physical \(V_\lambda^*\) multiplicity and carries no factor \(\dim V_\lambda\). The source states this dual convention explicitly. Since the conjugation representation \(\mathcal M_N=\mathbf1\oplus\mathrm{Adj}\) is self-dual, dualizing preserves the available tensor degree as well as the Casimir. The Casimir convention gives \(C_{\rm adj}=2N\), consistent with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\); the scalar summand has zero Casimir.

## Boundary word identity

In (5), inverse-paired letters give \(\nu_\alpha=-\mu_\alpha\). Their Maurer–Cartan matrices are anti-Hermitian and traceless because the letters are in \(SU(N)\), while the identity letter has zero derivative.

For (6), write \(U=P u Q\) and \(\partial U=P(\partial u)Q\) for the chosen insertion. Conditional averaging over \(Q\) gives the displayed left-multiplication identity; averaging over \(P\) gives the right-multiplication identity. The latter requires \(\mathsf R_A\mathsf R_B=\mathsf R_{BA}\), which the source uses correctly. The leading products after replacing the long Choi matrix by \(I/N\) are

\[
-\frac1N\mathsf L_{P(\partial u)u^*P^*},
\qquad
-\frac1N\mathsf R_{Q^*u^*(\partial u)Q}.
\]

Thus the first half contributes \(-\mathsf L_{\Phi^k\mu_\alpha}/N\), while the second contributes \(+\mathsf R_{\Phi^{L-1-k}\mu_\alpha}/N\). The inverse of an independent symmetric random word has the same law, justifying the suffix average. Both halves run through powers \(0,\ldots,M-1\), proving the signed adjoint cancellation in (7)–(8).

For one coordinate, exactly two nontrivial letters can be differentiated, with total probability \(1/18\). Their derivative operator norms are at most \(1/R\). Multiplication by the other letters is unitary, so the per-position Choi error is at most \(Nr^M/(18R)\). Summing \(L\) positions and then all \(9d\) coordinates gives precisely \(LN\sqrt d\,r^M/(6R)\). No coordinate-count factor is missing. The conditioning step does not differentiate the Choi matrix: it evaluates one term in the already expanded word derivative, and all derivative positions are included in the sum.

The Duhamel formula in (9) has the correct sign and coefficient. Each conjugation is a Hilbert–Schmidt isometry, its difference costs at most two, and the nine spatial inputs cost at most \(\sqrt9=3\). This gives \(\|\mu\|\le1/(6R)\). Tracelessness allows every term in the geometric sum to contract, giving \(\|C\|\le1/(6R\delta)\).

For (10), the real coefficient Gram matrix of \(C_\alpha\) in the orthonormal anti-Hermitian basis \(it^a\) is bounded by \(I/(36R^2\delta^2)\). Applying this positive matrix inequality to the vector of generator applications proves the Casimir bound. The generators need not commute. On \(\mathbf1\oplus\mathrm{Adj}\), it yields \(q_0=N/(18R^2\delta^2)\), with no contribution from the scalar summand.

## Polar normalization

The exact formula for \(A_\alpha=W^*\partial_\alpha W\) in (11) follows by differentiating \(W=B^*S^{-1/2}\). It is anti-Hermitian by the Parseval identity. Writing \(NS=I+E\), \(\|E\|\le t\le1/2\), gives \(\|T\|\le\sqrt2\) and \(\|T-I\|\le2t\) by scalar functional calculus.

All three terms in (12) have the stated constants:

* The raw remainder in (8) is multiplied by \(\|S^{-1/2}\|^2\le2N\), yielding \(LN^2\sqrt d\,r^M/(3R)\).
* The conjugation error is bounded by \(2(\sqrt2+1)t\sqrt{q_0}\), using the derivative-row bound before and after multiplication by \(T\).
* The resolvent derivative bound \(\sqrt2N^{3/2}\), together with \(\|S^{1/2}\|\le\sqrt{3/(2N)}\) and the last line of (4), gives \(LN^2\sqrt d\,r^{L-1}/(\sqrt3R)\).

Relative to \(LN^3r^M/(R\delta)\), the first and third terms contribute at most \(1/3+1/\sqrt3\). The conjugation term contributes at most \(2(\sqrt2+1)/(\sqrt{18}L\sqrt N)<1/2\). Their sum is less than two. Thus the explicit residual in (13), including its squared operator-row inequality, is valid uniformly without a hidden large-rank threshold. No derivative of the fixed lower-gap parameter is taken.

## Tensor and physical map

Equation (14) is the exact product rule with \(\partial W=WA+D\). For each coordinate, \(W^*D=0\) makes the normal insertions pairwise orthogonal and orthogonal to the full range of \(W^{\otimes s}\). This is an operator identity and therefore holds for entangled tensor inputs. Their total squared row cost is at most \(s q_W\).

On the fixed irreducible copy, the sum of the Lie generators is \(d\rho_\lambda(C_\alpha)\). The residual sum has row norm at most \(s e\). The source correctly retains the cross term by using twice the Lie and residual squared bounds, rather than asserting their orthogonality. The residual need not preserve the chosen irreducible copy: the estimate is taken in the full ambient tensor space, so leakage into other copies is still controlled. This proves (15), including

\[
2s^2e^2
\le\frac{8L^2}{R^2\delta^2(N+s)^8},
\]

by \(s^2N^6\le(N+s)^8\) and \(r^{2M}\le(N+s)^{-16}\). All row inequalities are operator inequalities and remain valid with the full fermion fiber attached.

The covariance needed for (16) is \(W_s(VXV^*)\iota\rho_\lambda(V)=W_s(X)\iota\), where \(\iota\) is the fixed intertwining inclusion. It cancels the external action and leaves ordinary fermion covariance in every target component. Thus the map produces \(K^s\) physical singlet copies and is exactly isometric. It acts only on the external factor, preserving every original scalar and fermionic multiplication expectation.

The form-domain passage is valid on the stated possibly irregular open set. At fixed \(N,s\), the region and polynomial potentials are bounded, and the relevant forms have domain the invariant part of \(H_0^1(\Omega)\) with finite fibers. Smoothness and the uniform first-derivative estimate give an \(H^1\)-continuous map from the compact smooth core. Haar averaging supplies equivariant approximants, and the fixed inclusion contributes no derivative. No boundary extension of the frame is needed. Zero extension and Rellich compactness supply compact resolvent.

The product-rule allowance in (17) is exactly \((1+\varepsilon^{-1})Q_{\lambda,s}/(2N)\). The ambient confinement estimate gives \(T\le H_{N,m}+32d/m^2\), including after tensoring and Dirichlet restriction, yielding the stated \(a_{\lambda,s}\). No charged Gibbs kinetic bound, omitted connection term, or charged positivity assumption enters this step.

## Heat and rate

The min–max direction in (18) is correct: the isometric image of a source trial subspace gives target eigenvalues at most \((1+\varepsilon)\lambda_j^{\rm source}+a_{\lambda,s}\). At \(\vartheta=\beta/(1+\varepsilon)\), exponentiating scalar eigenvalues and summing therefore bounds the source trace by \(K^s e^{\vartheta a_{\lambda,s}}Z_s^\Omega(\vartheta)\). Dirichlet monotonicity then gives the full singlet trace. Neither an isotypic dimension nor an extra tensor multiplicity belongs in this inequality.

For \(0<\varepsilon\le1\), the shifted inverse temperature lies in the interval used by the original-singlet energy bound. Integrating that bound gives \(\log Z_s(\vartheta)-\log Z_s(\beta)\le\mathcal E_{m,I}N^2\vartheta\varepsilon\), reproducing all terms of (19). The denominator has the original rank, mass, coupling, fermion fiber, and temperature.

With fixed \(R,g,B\), degree \(s\le BN\), and Casimir \(C_\lambda\le BN^2\), one has uniformly \(L=O(\log N)\) and \(Q_{\lambda,s}=O(N^2L^2)\). Choosing \(\varepsilon=L/\sqrt N\) gives a temperature allowance \(O(N^{3/2}L)\), a derivative allowance \(O(NL^2+N^{3/2}L)\), and copy entropy \(O(NL)\). This proves (20) with the stated \(O(N^{3/2}\log N)=o(N^2)\) rate. The choice is at most one for all sufficiently large ranks, uniformly over the specified representation family.

The source consistently keeps the result local and does not infer cap removal, full Gibbs localization, control of the small-inertia complement, or summability over arbitrary representation mixtures. Its mass and thermal-limit limitations are correct. This completes the sole full-source review; the source and review are frozen for handoff.
