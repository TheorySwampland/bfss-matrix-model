# Slow Gibbs charge review

Canonical copy of the [complete source review](../msg/slow-charge-full-review19.md). Promotion changes provenance and relative links only; every audit conclusion and mathematical statement is preserved.

## Verdict

All forty numbered displays, the added displays (35a), (37a)--(37c), and (39a), and the complete prose of [Slow Gibbs charge estimate](complete-block-slow-charge.md) pass this independent review after one density wording correction. The theorem proves a radius-dependent exponential degree envelope for the actual fixed-cap fast weight, a finite exponential degree moment after the actual interacting slow Gibbs sandwich, and a normalized bound retaining the radius tail of that same Gibbs state. It retains coefficient one on the slow operator, its original mass, its full fermion module, and its exact residual multiplicities.

The conclusion is an absolute comparison-trace bound. The normalized statement divides by the partition function of exactly the same actual slow operator. No rank-uniform lower bound on that denominator, normalized typical-charge theorem, child-singlet replacement, or prescribed BFSS thermal limit is established here.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The projected partial-trace construction and the fixed-cap obstruction were checked from their full sources. The separate [moment support](../msg/slow-charge-review19.md) contains an independent transfer derivation, a polynomial angular-moment theorem on the actual cap, and a second derivation of the exponential-degree argument. A further independent agent checked the finite-width heat lemma, representation normalization, full-fermion degree estimate, and the final slow heat integral.

## Display audit

| Display | Status | Check |
| --- | --- | --- |
| (1)--(4) | PASS | The actual complete-block domain, physical Hilbert--Schmidt metric, fast dimension \(D=8d_f\), complete slow and fast Fock spaces, capped oscillator shift, covariant positive partial trace, and previously proved physical allowance are preserved. |
| (5) | PASS | The root-lattice representation category has integral sum-zero highest weights. The degree \(p=\|\lambda\|_1/2\) is an integer, invariant under duals. Its rank-three value is \(p_j=j\), correctly distinguished from the older label \(2j\). |
| (6)--(7) | PASS | The five-band accretive constant, full fermion factor, kinetic square-completion cost, and actual capped free trace have the stated normalization. The volume bound uses real radius \(\sqrt N\tau\) and heat diagonal \((N/(\pi\beta))^{D/2}\). |
| (8) | PASS | The global bound is a positive form inequality with its invariant radius multiplier retained. It is not a bounded scalar charge envelope on the unbounded base. |
| (9)--(12) | PASS | Every irreducible dimension \(d_\pi\) and multiplicity trace is retained. The sandwich does not require commutation between the slow Hamiltonian and its nonlocal fast weight or its radial insertion. The tail and weighted sum follow by positive trace pairing. |
| (13)--(15) | PASS | Compressing \(PEP\le E\) by the matched slow/fast type before partial trace gives the asserted order. Neither frozen fast invariance nor commutation of the orbital slow projector with the decomposable family is required. |
| (16)--(18) | PASS | Tensor subadditivity follows from the block Weyl-orbit convex hull; reciprocity gives the reverse degree inequality. The quadratic potential has degree width two. Each fixed band has norm at most the full potential norm. The direct Gram estimate gives \(M_B=2N\tau^2\rho^2\). |
| (19)--(20) | PASS | The commutator-column operator norm is at most \(2\tau\), giving \(C_b\le8N\tau^2K\). The physical residual Casimir is at least \(\|\lambda\|^2\), so \(\mathcal D_b^2\le2N^2\tau^2K\). The subsequent scalar square completion has the correct factor. |
| (21)--(22) | PASS | Similarity is used only inside a finite-dimensional common spectral compression. The real part of the five-band conjugate is bounded below by \(-\eta(|u|)M_B\), which gives the asserted norm bound for its exponential. |
| (23)--(26) | PASS | The conjugation parameters run from \(s(1-1/n)\) to zero in the correct product order. Schatten Hölder gives the reference weighted kinetic trace. Positive weighted-trace lower semicontinuity justifies the infinite-dimensional passage. The factor \(e^{\beta E_0}\) from the shifted oscillator is retained. |
| (27) | PASS | The invariant vacuum and root-valued one-particle representation give fermion degree at most occupation. The total degree commutes with the bosonic degree and fermion number, making exponentiation of their joint-spectral inequality legitimate. The complete binomial factor is exact. |
| (28)--(31) | PASS | The complete-Fock one-matrix Yukawa norm is \(8\sum_{i<j}|b_i-b_j|\). Block and spatial Cauchy--Schwarz yield \(c_s^2=192S_3\). The quadratic allowance is \(c_s^2/(2\varepsilon Nm^2)\), with \(\omega=m\sqrt{1-\varepsilon}\). |
| (32) | PASS | Matrix heat-kernel norm domination follows pathwise from the pointwise scalar matrix lower bound. Killing at the actual slow boundary is dominated by the whole-space scalar oscillator. The full slow fiber dimension is exactly \(2^{8d_s}\). |
| (33)--(34) | PASS | Each cross gap enters the zero point with coefficient eight. Summing all cross gaps cancels internal traceless components and leaves the exact relative-center coefficient \(8c_a\). The coefficient vector is globally traceless. Subtracting the within-block variances gives \(c_E^2=(64/3)(N^3-\sum_a n_a^3)\). The difference proving \(c_E^2\le32Nd_f\) is six times the positive triple-block product sum. |
| (35), (35a) | PASS | The condition is precisely Gaussian integrability after the axial insertion. The inequality \(\eta(s)\le\eta(1)s^2\) for \(0\le s\le1\) proves the explicit rank-independent half-margin choice. |
| (36) | PASS | Only the \(d_s\) axial coordinates acquire the coefficient \(a-\kappa_s\); the other \(8d_s\) coordinates retain \(a\). Integration of the exact center-linear term gives \(\beta^2c_E^2/[4(a-\kappa_s)]\). The baseline integral is the \(9d_s\)-dimensional scalar oscillator partition function. |
| (37), (37a) | PASS | The finite exponential moment and tail are for the actual complete slow comparison trace. Division by \(Z_A\) uses the same interacting operator, domain, mass, and full Fock module. The source explicitly retains this denominator. |
| (37b)--(37c) | PASS | The inherited scalar bound \(Q\le C_0I\), commutation of \(Q\) with invariant radial multiplication, and \(E_0\le c_E\rho\) give the positive inner/outer trace split. The probability uses the same actual slow Gibbs state. No commutation with the slow Hamiltonian or kinetic localization is needed, and arbitrary positive \(s,R,P\) are allowed. |
| (38) | PASS | \(\eta(s)=5s^2+O(s^4)\) and \(\omega\tanh(\beta\omega/2)=\beta(1-\varepsilon)m^2/2+O((\beta m)^3m)\) give the factor twenty in the leading sufficient criterion. |
| (39)--(40), (39a) | PASS | \(S_3\le N^3\) and the center coefficient bound give both displayed planar logarithmic costs. The sharper \(c_E^2\le32Nd_f\) gives the coefficient eight in (39a). The gamma-function bound controls the fast-cap trace uniformly over partitions, including \(D/N^2\to0\). A fixed strict mass-cap margin gives \(\log^+(\mathfrak C\mathfrak J)=O(N^2)\) at fixed positive parameters. |

## Main subtlety

The matched-type estimate is the important operator step. Write \(A_\pi=S_\pi\otimes F_{\pi^*}\). The invariant-pairing identity implies

\[
(S_\pi\otimes I)PEP(S_\pi\otimes I)
=A_\pi PEP A_\pi\le A_\pi E A_\pi.
\]

Positive partial trace pulls the bounded slow factors outside. The resulting frozen fast coefficient is an invariant scalar function, so its multiplier commutes with the orbital slow projection. This is valid even though neither of those projections commutes with the actual frozen heat operator separately. Taking a scalar twisted-character bound before this positive compression would not give the same argument.

For the exponential estimate, the kinetic Galerkin projections may be chosen as full finite spectral projections. They commute with the entire residual group and preserve the finite representation-degree band. Boundedness of the cap potential gives strong convergence of the corresponding heat operators, for example by the bounded-potential Dyson expansion. Finite diagonal tests in a common kinetic/degree basis then pass the positive weighted trace to the limit, even though the exponential degree operator itself is unbounded. No smoothness assumption on the Gram-cap boundary or operator monotonicity of the exponential enters.

## Slow insertion and normalization

The scalar oscillator used in the diagonal bound is only an auxiliary majorant for the insertion trace. The actual operator \(A\) in \(\mathcal W_\pi\), \(\mathcal J_\pi\), and \(Z_A\) remains unchanged. For each Brownian path, the norm of the ordered product of matrix potential exponentials is bounded by the scalar product from (31). This supplies the scalar kernel majorant without any positivity hypothesis on a matrix-valued gauge character.

The exact zero point is linear on the ordered block domain, and its coefficient lies in the relative-center axial subspace. Its linear extension is the function integrated after the slow domain is enlarged to all Euclidean coordinates. The term \(\kappa_s|B_1|^2\) nevertheless acts on all \(d_s\) axial directions, explaining why the determinant factor in (36) has exponent \(d_s/2\), rather than \((k-1)/2\). The slow relative-center fermion dimension is included once in \(2^{8d_s}\); there is no second center-Fock factor.

At fixed parameters, the absolute discarded comparison weight is at most \(\delta\) once the stated cutoff exceeds \([C_*N^2+\log(1/\delta)]/s\). A normalized cutoff also contains \(-\log Z_A(\beta)\). An upper bound on \(\mathfrak C\mathfrak J\) cannot supply a lower bound on that actual slow partition function. The source now states this limitation explicitly and does not infer normalized typical-charge control.

The additional radius-tail statement avoids replacing that denominator by an unproved estimate. Let \(H_P=1_{[P,\infty)}(\mathcal D_s)\) and \(\chi_R=1_{\{\rho\le R\}}\). The three bounded operators \(Q\), \(H_P\), and \(\chi_R\) commute, so \(QH_P\) is the sum of its two positive radial compressions. On the inner part, the radius-dependent theorem gives the scalar bound \(\mathfrak C_{\beta,s}e^{-sP+\beta c_ER+\kappa_sR^2}\chi_R\); on the outer part, \(QH_P(1-\chi_R)\le C_0(1-\chi_R)\). Pairing these positive orders with the unchanged Gibbs operator proves exactly (37c). The inner Gibbs probability is at most one, while the outer probability remains explicit. This verifies the statement without any mass-cap condition and without assigning an artificial boundary condition at \(\rho=R\).

## Correction and final scope

The initial source said that polynomial functions were dense in both bosonic \(L^2\) spaces. Plain polynomials need not be square-integrable on the unbounded slow base. This was corrected to bounded-cap polynomial density and invariant-cutoff polynomial approximation on the slow base. Such cutoffs preserve the root-lattice representation content, so no formula changed.

No other mathematical correction remains. The radius-dependent theorem is compatible with the fixed-cap obstruction because its multiplier grows with the axial radius. The original positive mass makes that multiplier integrable for sufficiently small positive degree exponent; the constants and admissible exponent deteriorate in the displayed low-mass limit. A global physical covering, accumulated localization cost, suitable low-mass control, and the three full-sequence BFSS limits remain separate problems.

## Promotion record

The research lead read the main theorem, complete review, and independent support in full before authorizing promotion. The main theorem retains all 45 numbered displays: (1)–(40), (35a), (37a)–(37c), and (39a), together with the complete proof and scope qualifications. The independent support retains all 33 numbered displays, (1)–(33), including the angular-moment domain induction and exponential-degree argument. Promotion has no mathematical delta. The support source changes only its formerly stale closing provenance sentence to point to this completed canonical audit.

SHA-256 values of the source files at promotion are:

| Source | SHA-256 |
| --- | --- |
| [slow-charge19.md](../msg/slow-charge19.md) | `34716f988de848061bf2bd63d4c114097852dd699a5ac799ee422759919f7909` |
| [slow-charge-full-review19.md](../msg/slow-charge-full-review19.md) | `a72068e206431a3c3bc16f52b461cd15d31631ac633f4b79150733fe3e0fddb7` |
| [slow-charge-review19.md](../msg/slow-charge-review19.md) | `0073aa2531f7b6401085b28af22190e36e462fcccf8f361fe85230c9020c310a` |
