# Polynomial word charge heat review

Lacia read the entire [source](polynomial-word-charge-heat25.md), including all thirty-three numbered displays and every proof, domain, and scope paragraph. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read in this assignment. The root developed the compression and radial heat construction; this collaborator independently checked its proposed concentration, polar, and countable-form mechanism during development, then audited the complete manuscript, including the varying-threshold extension (32)–(33). This is verification of a shared construction, rather than a claim of discovery without prior knowledge.

The complete [normal derivative source](unitary-word-normal-derivative25.md) and its [focused review](unitary-word-normal-derivative-review25.md) were read, and the population bounds reused in (7)–(8) were checked against them. The established [higher-charge proof](unitary-word-charge-heat24.md) supplies the tensor decomposition and physical covariance. The [unbounded adjoint proof](unbounded-radius-adjoint-heat24.md), previously reviewed in full by this collaborator, supplies the radial partition and form method. The original [confinement](../work/operator-audit.md#confinement-estimate) and [singlet energy](../work/interacting-rank-control.md#gibbs-moment) bounds retain their established constants and scope.

**Verdict.** All thirty-three displays and the full argument pass. The author clarified in the statement that the fixed inclusion is of an irreducible representation; that clarification was verified. No formula correction is required. One position-independent sample works throughout each capped domain, its size has the stated polynomial bound, and its exact polar frame retains the required derivative bounds. The countable assembly then proves the stated \(O_{m,g,I,B}(N^{3/2}\sqrt{\log N})\) same-temperature multiplicity heat comparison on \(\Omega_g\). The uniform varying-threshold extension (32), including the adjoint threshold \(g_N=a/N\) in (33), also passes.

## Statement and population input

Equations (1)–(3) use the invariant open positive-inertia region, without a radial cap. The fixed irreducible inclusion is essential to the stated multiplicity interpretation: the invariant external-\(V_\lambda\) space realizes the physical \(V_\lambda^*\) multiplicity space, without a factor \(\dim V_\lambda\). The degree and Casimir assumptions are separate and remain explicit. No mixture over arbitrary representations is included.

For (4), nonemptiness of the capped region gives \(g<36R^2\) and \(0<\delta<1\). Since \(N\ge2\), \(s\ge1\), and each reciprocal pair sums to at least two, \(P\ge900\). The factor one hundred gives the stated \(\delta^{-1}\le P^4\) and \(L\le P^6\), while \(r^M\le e^{-\delta M}\le P^{-20}\). These also meet the earlier Choi and polar thresholds, proving (5) at the new length. All parameters are held fixed when differentiating.

Equation (6) uses the inverse only on the fixed traceless matrix space. Its commutator subtraction is the same deterministic population coefficient at every word and every sampled copy. The two half-word covariance allowances in the normal derivative source, multiplied by four before polar normalization, give

\[
4\left[\frac{19M}{18R^2}
+\frac{Nr^MM^2d}{2R^2}\right]
=\frac{19L}{9R^2}+\frac{NdL^2}{2R^2}r^M,
\]

which verifies (7). Equation (8) retains the previously proved sign, finite coefficient \(C_M\), complete polar residual, and improved Casimir coefficient. Using \(C_\infty\) for the normal estimate and \(C_M\) for the tangential connection does not assert that those fields are equal.

## Uniform field estimate

The three fields in (9) are matrices on the \(N^2\)-dimensional color Hilbert space. The coordinate index contributes only \(D=9d\) fields to the raw connection. Neither the fermion dimension nor the dimension of the tensor representation occurs in this sampling space.

The neighborhood argument preceding (11) is valid uniformly in all the allowed parameters. If \(h_0=P^{-10}\), then \(h_0<0.01R\), since \(R^{-1}\le P/100\). Expanding the nine double commutators gives

\[
\|\mathcal I_{X+\Delta X}-\mathcal I_X\|
\le24R|\Delta X|+4|\Delta X|^2<g/2
\quad\text{when }|\Delta X|\le h_0.
\]

Here Cauchy–Schwarz over nine spatial matrices gives the factor three in the linear term. The final strict inequality follows from \(R\le P/100\), \(g^{-1}\le P/100\), and \(P\ge900\). On this neighborhood the cap is below \(1.01R\). For spectral differences \(|t|\le2.02\), the elementary inequality \(|e^{it}-1|\ge|t|/2\) suffices. Together with the inertia lower bound \(g/2\), it gives a channel gap at least \(g/(288R^2)\ge\delta/8\). Thus the inverse used in (6) remains smooth along every required short segment.

The first and second word derivatives in (11) have at most \(L\) and \(L^2\) terms. One inserted generator has unit Hilbert–Schmidt norm and operator norm at most one; in a product with two generators, one can use the Hilbert–Schmidt norm for one and the operator norm for the other. The ordered Duhamel integrals have the required total weights, so no extra factor \(N^{1/2}\) is needed.

For the inverse coefficient, \(\|(I-\Phi)^{-1}\|\le8\delta^{-1}\) and \(\|\mu_\alpha\|_{\mathrm{HS}}\le1/(18R)\) give the \(P^6\) bound. Differentiating the inverse gives a term bounded by a constant times \(R^{-2}\delta^{-2}\), and differentiating \(\mu_\alpha\) gives a term bounded by a constant times \(R^{-2}\delta^{-1}\). Both fit within \(P^{13}\). The product rule for \([C_\infty,U_w]\) then gives the stated \(P^8\) and \(P^{15}\) innovation bounds.

These estimates imply (10) with considerable room. For example,
\(\|G_w\|\le D P^{16}\), and each coordinate derivative of \(G_w\) is at most \(2D P^{23}\). The additional square-root coordinate count needed for a Euclidean Lipschitz bound is still polynomial and fits below \(P^{40}\). The \(S_w\) and \(R_{w,\alpha}\) estimates are smaller. The bounds hold for every word, regardless of its probability, and on short line segments; they are not merely pointwise endpoint estimates.

## Uniform sampling

The packing estimate (12) is correct for a maximal \(h\)-separated set inside the bounded open region, with \(h=P^{-141}\). Packing balls of radius \(h/2\) inside the enlarged ambient ball gives \((1+6\sqrt N R/h)^D\). Such a finite maximal set is an \(h\)-net even if the region is disconnected or has an irregular boundary. The logarithmic bound \(P^5\) easily dominates the resulting \(O(N^2\log P)\) expression.

The symmetrization proof of (13) is valid. For an independent copy \(Z'\), Jensen and symmetry give

\[
\mathbb E e^{t(Z-\mathbb EZ)}
\le\mathbb E e^{t(Z-Z')}
=\mathbb E\cosh(t(Z-Z'))
\le e^{2t^2b^2}.
\]

Chernoff optimization gives the displayed denominator eight. With the net threshold \(P^{-100}/2\), the exponent in (14) is therefore \(k/(32P^{260})\). There are \(D+2\) complex matrix fields and \(N^4\) entries in each; splitting real and imaginary parts, and then using the two-sided tail bound, gives exactly the prefactor \(4N^4(D+2)\).

Since \(k\ge P^{270}\), the negative exponent is at least \(P^{10}/32\). This exceeds \(P^5\) plus the entry-count logarithm for \(P\ge900\), so the failure probability is less than one. Consequently one deterministic list satisfies all net inequalities simultaneously. No union over exponentially many possible words is taken. The selected list is fixed once, independently of position.

Both each sampled average and its expectation inherit the same local Lipschitz bound. Moving to a net point adds at most \(2P^{40}h=2P^{-101}\) to either real or imaginary error. Thus the complex modulus is at most

\[
\sqrt2\left(\frac12+\frac2P\right)P^{-100}
<P^{-100}.
\]

Entry-to-operator conversion costs at most \(N^2\), and the connection row adds at most \(\sqrt D\). These give (15), including its deliberately looser \(P^{-96}\) connection-row bound. Also \(\lceil P^{270}\rceil\le P^{271}\). No fermion, representation, or full-word-family dimension is hidden in these estimates.

## Polar stability

Equation (16) follows because \(P^{-98}\) is smaller than \(1/(6N)\). Covariance holds for every selected word individually, so an arbitrary fixed successful list, including repetitions, gives a covariant Gram and exact covariant polar frame. Neither inverse-pair symmetry of the sample nor a gauge-invariant choice of net is required.

The connection formula and \(\partial S=\mathcal R+\mathcal R^*\) hold exactly for both families. On the segment between the two Grams, the lower spectral bound is \(a=1/(3N)\). The inverse-square-root resolvent integral gives

\[
\|D(S^{-1/2})\|\le\frac12a^{-3/2},
\qquad
\|D^2(S^{-1/2})\|\le\frac34a^{-5/2}.
\]

The square-root difference quotient is at most \(1/(2\sqrt a)\). These imply the powers \(P^2,P^3,P\) used in the source. The deterministic estimate (18) follows from
\(\||U_w\rangle\langle\partial_\alpha U_w|\|\le\sqrt N\,L/R\) and the full coordinate count. The identical bound holds for the sampled average.

Using this sharper raw-connection row estimate, rather than (10), verifies all the margins following (18). In particular the inverse-root difference is at most \(P^{-96}\), the root difference at most \(P^{-97}\), and the derivative-row Gram difference at most \(P^{-95}\). The inverse-root derivative difference is bounded by the sum of a first-derivative term with that last difference and a second-derivative term with the Gram difference and original derivative row. These have powers at most \(P^{-93}\) and \(P^{-84}\), respectively. Every product difference in the connection formula therefore fits within \(P^{-83}\), and the finite sum fits within \(P^{-80}\). This proves (17) in the stronger square-summed operator-norm sense claimed there.

## Normal and tensor derivative

For (19), the deterministic \(C_\infty\) in (6) gives the exact sampled identity

\[
\partial_\alpha\widehat B^*
=\widehat B_{F,\alpha}^*
-\widehat B^*\operatorname{ad}_{C_{\infty,\alpha}}.
\]

Both the second term and \(\widehat B^*\partial_\alpha\widehat S^{-1/2}\) are killed by the normal projection. Dropping that projection and using \(\|\widehat S^{-1/2}\|^2\le3N\) gives \(3N\|\widehat G\|\). Equations (7) and (15) give precisely the displayed \(q_\perp\). This estimate requires the sampled innovation covariance; closeness of the Gram alone would not suffice.

For the tensor frame, normal insertions in different slots are orthogonal, including for entangled inputs. Their total cost is at most \(s q_\perp\). The Lie connection on the fixed irreducible copy is \(-d\rho_\lambda(C_M)\), and the remaining row norm is at most \(s(e+P^{-80})\). Twice the squared Lie and residual estimates gives the second line of (20). The residual is controlled on the entire tensor space and need not preserve the chosen irreducible copy.

The simplification to the last line of (20) is uniform in the cap. The leading normal coefficient is now \(19NL/(3R^2)\), consistent with the factor \(3N\) in (19), and is absorbed by the unspecified absolute constant. The population normal remainder after tensoring has size at most \(3P^{-1}/2\); the extra sampled covariance term is at most \(3P^{-96}\). Also \(e\le2P^{-6}\), so the tensor Berry remainder is bounded by a constant times \(P^{-10}\). These are absorbed into an absolute additive constant. Finally \(L/R^2\le C\log P/g\) and \(18R^2\delta=\sin^2(1)g/2\). This proves the stated bound without an additional dimension factor.

The exact sampled tensor isometry has \(k^s\) singlet coefficients, with logarithmic multiplicity at most \(271s\log P\). Sampling is performed only on the base matrix space; no concentration argument in the much larger tensor or fermion space is used. The operator-row estimates extend to those spaces by tensoring.

## Radial assembly

Equation (21) is the previously proved smooth square partition, with strict cap margins. On its \(j\)-th support,
\(R_j\le\sqrt{8a_N}\sqrt{1+r_X^2/a_N}\).
For \(s\le BN\), the definition of \(P_j\), the lower bound on \(R_j\), and fixed \(g\) imply \(P_j\le C_{g,B}(N+R_j)\). Since \(\sqrt{a_N}\le C_gN\), this proves the first inequality in (22), with its coefficient \(1/2\) on the radial logarithm. The second is \(\log(1+t)\le t\). The elementary inequality \(j+1\le2^{j/2+1}\le R_j\) also bounds \(\log(j+1)\) by the same allowance.

A successful finite list is chosen separately and deterministically for each shell. Countably many such choices require no common random sample or infinite probability union bound. Empty capped regions have zero cutoff contribution on \(\Omega_g\). Each list remains fixed under differentiation.

The square partition and tensor isometries give (23). The cutoff/frame derivative cross term has zero real part because the derivative of a pointwise isometry has skew-Hermitian tangential part. After the physical factor \(1/(2N)\), (20) contributes at most

\[
C_{g,B}\bigl[N\log P_j+N\bigr]
\le C_{g,B}(N\log N+r_X^2)
\]

on the support. The cutoff derivative allowance is smaller and can be absorbed. This verifies (24), including the original kinetic normalization and the Casimir term.

Equation (25) includes the entire multiplicity \(k_j^s\):
\(k_j^s e^{-\theta\alpha_j}\le(j+1)^{-2}\) when \(\theta\ge\beta_-/2\).
The sum is less than two. Equations (15) and (22), with \(s\le BN\) and \(N/a_N\le1\), give the weighted ancillary estimate (26). The physical Hamiltonian is unchanged.

## Form domain and heat comparison

Exact preservation of all scalar and full fermionic multiplication forms, together with (24) and (26), proves (27). The ambient confinement estimate keeps both \(T\) and \(Nm^2r_X^2/4\). The coefficients in (28) satisfy

\[
\varepsilon T+b_\varepsilon r_X^2
\le\eta_N\left(T+\frac{Nm^2}{4}r_X^2\right)
\le\eta_N\left(H_\lambda^{\Omega_g}+\frac{32d}{m^2}\right),
\]

giving exactly the displayed \(c_N\), with no target mass change.

The countable form-domain argument is complete. A compact smooth equivariant source meets finitely many shells, whose strict cap margins give smooth target components. Zero extension across the inertia boundary is applied first to these wavefunctions, not to the bare frame. The source form norm controls kinetic, radial, and quartic terms by the full-fiber Yukawa estimate. Applying (28) to differences of core approximants gives convergence in the closed target form norm, including the ancillary energy. The Hilbert-space isometry fixes the limit. No boundary regularity, charged Gibbs moment, or compatibility between unrelated shell frames is needed.

At fixed rank all physical and external fibers are finite. The ambient oscillator majorant supplies compactness and heat finiteness for the source and the original singlet operator; its finite fiber factors are used only for these fixed-rank assertions. The ancillary energies tend to infinity with finite block multiplicities, and (25) supplies their required heat summability. Thus indexed min–max applies to the isometry and yields (29) in the displayed direction. The target trace factorizes into the original singlet trace and the ancillary trace, with no additional representation multiplicity.

For \(\eta_N\le1\), \(\theta=\beta/(1+\eta_N)\) lies in \([\beta_-/2,\beta_+]\). Integrating the established original-singlet energy bound gives
\(\log Z_s(\theta)-\log Z_s(\beta)\le\theta\eta_N\mathcal E_{m,I}N^2\),
which proves (30). With \(\varepsilon=\sqrt{\log N/N}\), the three orders in (31) follow directly. Both \(b_\varepsilon N\log N\) and \(\eta_NN^2\) are \(O(N^{3/2}\sqrt{\log N})\), uniformly over the stated degree and Casimir family. Also \(\eta_N\to0\), so the temperature threshold is eventually satisfied. This proves (3).

## Varying threshold and scope

Equation (32) gives exactly the uniform controls needed when the threshold varies with rank. Since \(s\ge1\),

\[
g_N^{-1}\le s/g_N\le BN,
\qquad s\le BGN,
\qquad N\le a_N=N+g_N\le(1+G/2)N.
\]

Consequently \(P_j\le C_{G,B}(N+R_j)\), so the radial logarithmic estimate (22) remains uniform. After the kinetic factor \(1/(2N)\), the two leading terms of (20) use \((s/g_N)\log P_j\) and \(C_\lambda/(Ng_N)\). The assumptions (32) bound these by \(BN\log P_j\) and \(BN\), respectively. Thus the physical derivative allowance is still \(C_{G,B}(N\log N+r_X^2)\). The ancillary allowance uses \(s\le BGN\) and has the same bound. The sampling exponents and their absolute constants were already uniform in all the parameters contained in \(P\), so they introduce no additional dependence on a positive lower bound for \(g_N\).

It follows that the form comparison, temperature threshold, and rate remain uniform with constants depending only on \(m,G,I,B\). For the adjoint choice in (33), \(s/g_N=N/a\) and \(C_\lambda/g_N=2N^2/a\). Taking \(B\ge2/a\) and \(G\ge a/2\) verifies (32) for every \(N\ge2\), proving the claimed specialization.

The final scope is accurate. The sample-size assertion is existential and polynomial, with no efficient selection algorithm claimed. The exact physical comparison is on the unbounded Dirichlet inertia region, at fixed positive mass, with either a fixed threshold or the explicitly controlled shrinking-threshold family (32). A Dirichlet heat trace is not replaced by an unrestricted or position-restricted Gibbs trace. The theorem supplies no small-inertia estimate, boundary gluing, arbitrary representation mixture, mass-uniform bound, or prescribed sequence of thermal limits.

Only this review file was written by this collaborator. No source, canonical file, status, journal, or commit was changed, and no additional reviewer was spawned.
