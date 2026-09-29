# Charge amplitude control review

This is an independent full-source audit of [charge amplitude control](charge-amplitude-control.md), including all twenty-one equations, the completed form-domain statement, and the degree-penalty corollary. The supercharge convention was checked against the [problem](../input/problem.md) and its existing operator audit. The cited representation-degree bounds were also checked against [cluster charge control](cluster-charge-control.md#casimir-estimate) and [two-block Gauss heat comparison](two-block-gauss-heat.md).

**Verdict.** The source passes. It proves an amplitude-independent form bound for a charge-aligned linear multiplication operator on the actual charged multiplicity space. The degree penalty absorbs this operator with the stated scalar remainder. The result neither supplies such a force in a physical geometric comparison nor turns charged sectors into singlet sectors.

## Supercharge normalization

The ambient coefficient \(N\) remains in the kinetic and quartic terms, while the structure constants and external Casimir belong to \(SU(n)\). This gives the supercharges in (7) and the Gauss term in (8) with no extra factor of \(n/N\).

The spinor average of the Gauss term vanishes because \(\operatorname{tr}\Gamma^I=0\). Consequently \(H_0=\sum_\alpha Q_\alpha^2/16\) holds before imposing singletness. On the invariant external tensor product, \(G_a=-T_a\). A real unit eigenspinor of \(\Gamma^I\) has zero expectation of every \(\Gamma^J\) with \(J\ne I\), proving both signs of (9). The source correctly does not infer an absolute-value bound directly from those two noncommuting form inequalities.

For one fixed spinor row, \(c_a=\Gamma^I_{\alpha\beta}\psi_\beta^a\) satisfies the prescribed Majorana CAR. Expanding \((\sum_ac_aT_a)^2\) gives exactly

\[
S_\alpha^2=\frac12C_\lambda-\sum_aJ_aT_a,
\qquad J_a=-\frac i2f_{abc}c_bc_c.
\]

The highest-weight bound by \(\rho\) for the adjoint Clifford representation gives \(\sum_aJ_a^2\le n(n^2-1)/4\). The external factor has Casimir \(C_\lambda\), unchanged by taking its dual. Operator row–column Cauchy therefore proves \(\|S_\alpha\|^2\le B_\lambda/2\), with no fermion-dimension or representation-dimension factor.

## Localization constant

The functions in (10) are smooth positive square roots and satisfy both stated partition identities. Since \(D_I\) is equivariant, their functional calculus preserves charged invariants. Their external matrices commute with the fermionic multiplication terms of the supercharges. Their sum of squared actions also preserves the scalar mass form exactly.

Applying opposite signs of (9) to the two localized vectors gives \(D_I^2/\sqrt{D_I^2+\delta^2}\ge|D_I|-\delta\). The upper estimate (13) follows from the complete supercharge sum and the ordinary vector Cauchy inequality. This argument does not require a matrix IMS formula.

The Fourier convention in the source is consistent throughout. Its pointwise derivative bounds imply \(\|f'\|_2^2\le\pi/8\) and \(\|f''\|_2^2\le9\pi/32\). Weighted Fourier Cauchy and Plancherel then give exactly the conservative coefficient \(13\pi/64\) in (14).

The divided-difference formula (15) has the correct factor \(\delta^{-1}\) and no missing Fourier normalization. The left and right external unitary factors are common to every color index. They commute with the Majorana coefficients, allowing the color sum to remain \(S_\alpha\). The two cutoffs cancel the factor \(1/2\) in its squared-norm bound, and the sixteen spinors cancel the averaging factor. This proves (17) with the stated \(K_\lambda\).

Dividing (13) by \(1+\eta\) changes \((1+\eta^{-1})\) into \(\eta^{-1}\), as required in (4). Minimizing \(\delta/2+K_\lambda/\delta^2\) gives \(\delta^3=4K_\lambda\) and \(c_\lambda=3\,2^{-4/3}K_\lambda^{1/3}\). The spatial average, unit-vector version, trivial representation, and rearrangement (6) are all correct.

## Degree penalty

The corollary uses (18) as its explicit representation hypothesis. A bound on a larger joint residual Casimir implies the required constituent bound because the constituent Casimirs are positive summands. The referenced cross-degree estimates use the same inherited Hilbert–Schmidt normalization.

From \(n\le N\) and (18),

\[
\frac{C_\lambda+\sqrt{ndC_\lambda}}N
\le \frac{2p_\lambda^2}N
+(1+\sqrt{2N})p_\lambda
+N\sqrt{p_\lambda}.
\]

Cube-root subadditivity gives the conservative coefficients in (19). The optimized prefactor is correctly \((351\pi/1024)^{1/3}\).

After subtracting \(sp/3\) from each term of (19), the three maxima are exactly

\[
\frac{36}{Ns^2},\qquad
\frac{2\sqrt3\,N^{1/4}}{\sqrt s},\qquad
\frac53N^{2/5}s^{-1/5}.
\]

This verifies every coefficient in (20). Substituting \(s=g/(2a)\) or \(s=g/(4a)\) into (6) gives the two lines of (21), respectively. At fixed \(a,g\), the largest displayed power of \(N\) is \(N^{2/5}\), as claimed.

## Domain and scope

The cutoff functions map the invariant compact smooth core into itself. Their bounded supercharge commutators extend this action continuously to the completed supercharge form domain. The positive multiplication form of \(|D_I|\) is bounded by the resulting form norm; applying the core estimate to differences and using the closedness of \(|D_I|^{1/2}\) proves the stated full-domain extension. The mass term causes no additional domain loss because it commutes with the cutoff functions.

For \(a<1/2\), (6) gives a negative perturbation with relative form bound strictly below one, so the subtracted form is closed and semibounded. At \(a=1/2\), the source asserts only a semibounded inequality on the existing form domain. It correctly does not infer endpoint closedness from a relative bound equal to one.

On the direct sum, (20) ensures that \(|\mathcal D_I|\) is finite as a form on the intersection of the \(H_m\) and \(\mathcal P\) form domains. The second line of (21) gives relative bound at most \(\max\{2a,1/2\}<1\) when \(a<1/2\). The endpoint is again only a form inequality. No missing factor of \(\dim\lambda\) enters this direct-sum or multiplicity-space statement.

The result is uniform in amplitude and \(m\ge0\). Its stated limitation concerning external zero-weight valley channels is appropriate. Neither the amplitude bound nor its degree-penalty version proves a charged-to-singlet heat comparison, provides a missing charge-aligned geometric term, or removes the full-amplitude gap in the bounded-domain comparison.
