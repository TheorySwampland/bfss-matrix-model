# Matrix Gram Hardy review

**Verdict: passed.** Lacia checked all fifteen numbered displays and the intervening domain and scope statements of [matrix Gram Hardy bound](matrix-gram-hardy.md). The canonical source faithfully transcribes the independently checked [new derivation](../msg/matrix-hardy-derivation18.md). Its complete [derivation audit](../msg/matrix-hardy-review18.md) and a separate [regularization check](../msg/matrix-hardy-regularization-check18.md) both pass. No correction is required.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and continuation instruction were read during the continuation-18 work. The elementary eigenvalue inequality, pointwise bracket comparison, and physical Gaussian test are established inputs from the [Gram-floor audit](../msg/gram-quartic-floor-check18.md). Their transcription and use were checked here without repeating the settled conditioning or conditional-dilation audits.

## Rectangular identity

Equations (1)–(3) use the Laplacian over all real entries of a \(d\)-by-\(s\) matrix. Differentiation of \(R=(X^{\mathsf T}X+\epsilon I)^{-1}\) yields precisely the three terms

\[
\Delta\log\det(X^{\mathsf T}X+\epsilon I)
=2d\operatorname{tr}R
-2\operatorname{tr}(GR)\operatorname{tr}R
-2\operatorname{tr}(GR^2).
\]

Using \(GR=I-\epsilon R\) gives the coefficient \(c=d-s-1\) and both positive regularization terms in (3). There is no additional factor from the symmetric Gram entries because the differentiation is in the independent entries of \(X\).

With \(a=c/4\), equation (4) has the exact remainder

\[
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
=\frac{c^2}{4}\operatorname{tr}R
+\frac{c\epsilon}{2}(\operatorname{tr}R)^2
+\frac{c(c+2)\epsilon}{4}\operatorname{tr}R^2.
\]

All coefficients are nonnegative under the stated hypothesis \(d>s+1\). The chosen value of \(a\) maximizes the leading coefficient \(2ac-4a^2\), giving \(c^2/4\).

## Form domain

Equations (5)–(6) hold with the claimed full ambient domain. At every \(\epsilon>0\), \(\phi_\epsilon\) is smooth and positive on the entire Euclidean configuration space. The componentwise ground-state identity is an ordinary compact-support integration by parts; it requires neither integrability of \(\phi_\epsilon\) nor deletion of the rank-deficient set.

The inverse trace increases monotonically as \(\epsilon\downarrow0\). The full-rank set has full Lebesgue measure because \(\det(X^{\mathsf T}X)\) is a nonzero polynomial for \(d\ge s\). Monotone convergence therefore gives the inverse-Gram multiplication form directly on the original compact core, without any singular boundary contribution.

For general finite-dimensional vector-valued \(f\in H^1\), compact smooth approximation in \(H^1\), an almost-everywhere convergent subsequence, and Fatou's lemma extend the inequality to the entire kinetic form domain. In particular, the inverse-trace expectation is finite whenever the kinetic form is finite. This is the ambient \(H^1\) domain, not a domain defined by vanishing near singular matrices.

For mixed states, apply the vector inequality to the spectral decomposition and sum nonnegative terms. Finite kinetic expectation places every occupied vector in the kinetic form domain. Restriction to singlets follows immediately from the ambient inequality; the Gram multiplication and kinetic form are also gauge invariant. Arbitrary finite fermion factors and correlations are permitted.

## Physical normalization and product

Equations (7)–(8) correctly use \(G=NQ\), hence \(G^{-1}=Q^{-1}/N\), together with the kinetic coefficient \(1/(2N)\). For nine spatial directions this gives

\[
T_N\ge\frac{(N^2-11)^2}{8N^2}\operatorname{tr}Q^{-1},
\qquad N\ge4.
\]

The eigenvalue inequality (9) has the correct ordered-pair conversion: the thirty-six unordered pairs give \(36^2\), and the reciprocal-pair sum is bounded by \(4S^2/9\). Its resulting constant is \(2916=54^2\). After division of the kinetic bound by \(N^2\), this gives the coefficient \(54/8=27/4\) in (10).

Equation (10) correctly applies Jensen's inequality to the actual configuration distribution. The required function \(u^{-1/2}\) is convex on \((0,\infty)\), and finite kinetic expectation first supplies its integrability through the pointwise inverse-Gram bound. A finite positive \(w(Q)\) expectation makes the second line well defined. No conditional mean, covariance condition, or concentration estimate is used.

Equations (11)–(12) accurately distinguish the matrix Gram operator \(G\) from the scalar ordered sum \(\mathcal G\). The proved commutator bound implies \(V_N\le N\mathcal G/2\). Substituting into the exact formula for \(W_N\) gives the lower factor \(N/(N+2)\), while \(V_N\ge0\) gives the upper factor \(N^2/(N^2-4)\). Thus finite \(W_N\) expectation is equivalent to finite \(w(Q)\) expectation at fixed rank, with no radial-moment requirement.

Squaring (10) and using the lower estimate in (12) gives exactly (13):

\[
\left(\frac{\langle T_N\rangle}{N^2}\right)^2
\frac{\langle W_N\rangle}{N^2}
\ge\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4.
\]

All factors of \(N\) and the fourth power of \(1-11/N^2\) are correct. The statement is explicitly restricted to states with finite kinetic and quartic expectations, so it contains no undefined product involving infinity.

## Sharpness and branch scope

The previously checked physical Gaussian test is transcribed correctly in (14). Its normalized kinetic and bracket expectations tend to \(9\omega/4\) and \(9/\omega^2\), respectively, making their product tend to \(729/16\). Since the lower constant in (13) has the same limit, the leading universal constant is asymptotically sharp. The source correctly makes no claim of finite-rank optimality or of Gaussian Gibbs behavior.

The rank restriction is necessary for this proof: at \(N=3\), there are eight real color rows and nine spatial columns, and the Gram matrix is identically singular. The older oscillator–Hardy result remains available at that rank and may be combined with the new one by taking the larger valid constant.

The common-dilation exponents \(T\mapsto s^{-2}T\) and \(W\mapsto s^4W\) leave the product unchanged. Consequently the new theorem is valid in each normalized conditional branch with the stated finite moments, including after any finite branch-dependent scalar dilation. It requires no uniform radial bound on rare branches. Equation (15) follows directly from a common finite normalized kinetic bound and \(\widehat c_N\to729/16\); uniform versions require the same kinetic bound throughout the family.

The final limitation is accurate. The result gives an unconditional positive kinetic/bracket product and the corresponding leading bracket floor. It does not bound kinetic energy by the full interacting energy, control the signed Yukawa cancellation, make the kinetic bound uniform through mass removal, or determine the sign of the complete pressure defect. None of the prescribed thermal limits or their strict negation follows from this theorem alone.
