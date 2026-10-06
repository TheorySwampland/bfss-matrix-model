# Ordered fermion dressing review

**Verdict: passed.** Lacia checked the final [ordered fermion dressing](ordered-fermion-dressing.md), including its twenty-four numbered equations and the subsequently incorporated interface-rank refinement, against the independently audited derivations. The canonical source faithfully incorporates the complete all-state theorem

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le622080\frac{pq}{r^2}I.
\]

The \(pq\) factor is valid at arbitrarily unbalanced ranks. No transcription correction or additional hypothesis is needed for the stated fixed-gap theorem.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and continuation instruction were read for the original audit. Its detailed record is [ordered fermion review](../msg/ordered-fermion-review18.md), with a separate independent [polarization and filter check](../msg/ordered-fermion-filter-check18.md). The sharper contraction has its own [interface-rank audit](../msg/interface-fermion-review18.md) and independent [representation check](../msg/interface-fermion-representation-check18.md). The proved sign-derivative filter, exact contracted-square identity, exterior-Fock Casimir bound, and residual excitation Casimir are reused from [block fermion dressing](block-fermion-dressing.md) and its [completed review](block-fermion-dressing-review.md). The complete child operator and its traced supercharge identity agree with [coherent curvature form](coherent-curvature-form.md). Final verification checked the new transcription and propagation of the \(pq\) constant; settled filter and domain audits were not repeated.

## Ordered polarization

Source equations (1)–(5) are valid for arbitrary transverse Hermitian physical block differences. For each eigenvector, \(\lambda\langle S_0\rangle=\langle e\rangle\ge r\) forces \(|\lambda|\ge r\). Scaling the transverse differences to zero preserves the gap and identifies both spectral ranks as \(8pq\).

Compression of the anticommutator to the negative subspace gives the stated Sylvester equation. Its integral solution is strictly negative definite, so \(PP_0P>\tfrac12P\) on that subspace. Equal ranks imply that every principal angle is strictly below \(\pi/4\). The source correctly distinguishes the pointwise strict inequality from its uniform nonstrict bound; it does not claim a uniform strict margin as transverse amplitudes grow.

The principal square root \(U=(SS_0)^{1/2}\) consequently has eigenangles in \((-\pi/4,\pi/4)\), maps the fixed polarization to the actual one, and is globally smooth on \(e>0\). Band degeneracies cause no difficulty. At zero transverse difference it equals the identity even for nonscalar positive \(e\).

## Complete Fock statement

Equations (6)–(9) use the complete cross Fock space, of dimension \(2^{16pq}\), and the actual slow Majoranas. The one-particle gamma trace vanishes, so \(\operatorname{Tr}\mathsf h=0\) and the filled-negative energy is exactly \(-\tfrac12\operatorname{Tr}|\mathsf h|\). The fixed polarization has \(8pq\) particle modes and \(8pq\) hole modes; each excitation costs at least \(r\). Thus (7) is valid on every excitation sector.

The definition of \(c_{\alpha,I,a}\) is consistent with the physical CAR normalization. At fixed \(\alpha,I\), distinct color coefficients anticommute, and each squares to \(1/2\). The source explicitly avoids requiring the same assertion for arbitrary spatial indices.

## Common filter

Equations (10)–(15) preserve the established sign-filter normalization and correctly enlarge the periodic rotation filter. Since \(S_0\) is fixed under every block derivative, including the relative center,

\[
(1+\operatorname{Ad}_U)(\partial_iU)U^*
=(\partial_iS)S=2[\partial_iP,P].
\]

The adjoint eigenangles lie in \((-\pi/2,\pi/2)\), inside the interval where the proposed multiplier equals \(2/(1+e^{i\theta})\). The cutoff is continuous and piecewise linear, so its corners do not introduce singular derivative terms. The normalized periodic \(H^1\) estimate gives exactly the bracket in (13). Its displayed square root is approximately \(10.793210392980685\), hence less than \(12\); the independent filter check also supplies an exact rational upper estimate proving this comparison.

The total common-conjugation variation is therefore bounded by \(12\sqrt{2/3}/r\). The conjugations are identical for all derivative indices. Exterior second quantization preserves these conjugation identities, and the lifted even unitaries commute with the slow coefficients. This justifies transfer of the contracted bare estimate; it does not assume that a one-particle norm itself controls the complete Fock norm.

## Complete color contraction

The expanded proof of equation (16) faithfully incorporates the independently checked representation argument. A torus root plane contributes spin weights \(\pm\alpha/2\), so every highest-weight component of a single adjoint Majorana spin representation satisfies \(|\mu_i|\le(n-1)/2\). Additional slow fermions only add multiplicities for these color generators.

The source's highest-component argument correctly proves all the required tensor information. For the fundamental tensor factor, the largest nonzero coefficient of a tensor highest-weight vector is itself a highest vector of \(V_\mu\); for the dual factor, use the smallest nonzero coefficient. The possible resulting highest weights are therefore \(\mu+\nu_i\) and \(\mu-\nu_i\), respectively, where \(\nu_i=\epsilon_i-\mathbf1/n\). No unproved converse or multiplicity formula is required.

With the physical trace normalization, half the Casimir difference gives the eigenvalues \(\mu_i+1-i\) and \(-\mu_i+i-n\). Their absolute values are at most \(B_n=3(n-1)/2\). On an exterior species with occupation \(\ell\), the sum of fundamental currents gives norm at most \(B_n\ell\); the invariant exterior pairing gives the complementary bound \(B_n(n-\ell)\). For a fixed occupation tuple of the \(16k\) species, the coupling is therefore bounded by \(B_n\sum_s\min(\ell_s,n-\ell_s)\). Since those sectors reduce the coupling, the uniform upper bound

\[
\left\|\sum_aQ_aJ_{0,a}\right\|\le12nk(n-1)
\]

holds on the entire correlated slow and fast space. Thus the occupation-dependent intermediate line in the source is read sectorwise, and its final bound is a full-space operator estimate.

Combining it with the inherited exact contracted-square identity and unweakened current Casimir gives precisely

\[
\bigl(T_{\alpha I}^{(n)}\bigr)^2
\le4nk(n+8k)+12nk(n-1)
=nk(16n+32k-12).
\]

The left and right block contributions anticommute at fixed spatial index. Adding their squared estimates yields \((48N-24)pq\). The normalized central generator has cross difference \(\sqrt{N/(pq)}\). Its current norm and Majorana normalization give squared allowance \(32Npq\), as already established in (17). This central term anticommutes with the traceless sum, so equation (18) has the correct bound

\[
\|T_{\alpha I}^{\rm full}\|^2
\le(80N-24)pq\le80Npq.
\]

The spatial sum uses ordinary Cauchy–Schwarz, giving \(9\cdot9\cdot80=6480\). Combining this with the squared filter variation and the supercharge normalization gives exactly equation (19):

\[
\frac1N\frac{144(2/3)}{r^2}\,6480Npq
=622080\frac{pq}{r^2}.
\]

Equations (9) and (19) use the same constant and rank factor. Rank-one blocks are included, with the corresponding traceless term absent and its polynomial allowance nonnegative. No occupation cutoff, excitation bound, or independence between species is imposed. The estimate also permits finite spectator factors.

## Coherent form and domain

Equations (20)–(22) use the complete flat child operator with ambient coefficient \(N\), both child Clifford factors, the free relative center, and the nonnegative scalar regulator. The even dressing commutes with the slow superpotential and scalar mass; conjugating each actual supercharge adds exactly \(\mathcal L_\alpha\). The elementary vector inequality in the source consequently gives the coefficient \(\theta/(1-\theta)\) in (21).

The interface refinement is propagated consistently: the scalar loss in (21) is \(\theta\,622080pq/[(1-\theta)r^2]\), and the upper form estimate (22) uses \(2\cdot622080pq/r^2\). The remaining proof is the previously completed domain argument with that sharper constant.

On every open Dirichlet domain with fixed \(e\ge rI\), the smooth dressing and its inverse preserve the compact core. Their common upper bound (22) makes both bounded in the complete child form norm, with mutually inverse extensions. The closed form domain is therefore preserved, and core approximation extends (21). This proof does not require an estimate of bare kinetic energy by the complete child energy, and it remains valid with additional spectator variables or invariant domain restrictions.

The source also correctly preserves the limitation near \(e=0\). On the full positive region the local bound contains \(622080pq\|\rho^{-1}f\|^2\), where \(\rho=\lambda_{\min}e\). Its stated closure uses the sum of this weighted norm, the child form norm, and the Hilbert norm. It does not claim preservation of the unweighted form domain solely from global smoothness.

## Residual charge and scope

Equations (23)–(24) correctly retain the physical normal-ordering prefactor and the fixed filled-negative determinant character. The reference negative subspace is eight copies of \(\mathcal H\), so these characters cancel, including the relative central \(U(1)\). The excitation representation remains \(\Lambda(8\mathcal H\oplus8\mathcal H^*)\), and the established charge calculation gives \(C_{H,\mathrm f}\le17N\mathsf n_{\rm ex}\). Combining it with (7) proves the final excitation-energy bound.

Equivariance is correctly stated for the combined coordinate and fiber action. It is not replaced by a false assertion that the dressing commutes with a fiber generator at a fixed noninvariant background. The source consistently allows arbitrary slow/fast correlations and keeps the complete Fock space.

The final scope matches both audited derivations: this proves a full fermion-dressing ingredient with interface factor \(pq\), including relative-center derivatives, on every fixed positive ordered-gap domain. It supplies no bosonic dressing estimate, live angular comparison, global covering, complete heat trace estimate, or prescribed thermal limit.
