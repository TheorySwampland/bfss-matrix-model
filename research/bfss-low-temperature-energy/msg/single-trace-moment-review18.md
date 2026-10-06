# Single-trace moment review

The [moment response](single-trace-moment-response18.md) passes this independent audit as a rigorous reduction with a missing moment-bound input. No algebraic or applicability defect was found in equations (1)–(16), including (15a), or in the cap diagnostic (17). It does not establish the actual Gibbs fourth-moment gain. The delegated independent Gibbs-domain check for (12) is complete in the [stress derivation](single-trace-stress-response18.md); this review uses that separate certification.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [moment task](single-trace-moment-task18.md) were read. The completed radial, local heat, imbalance, and recovery theorems were checked for the particular conclusions and hypotheses used here, without repeating their settled proofs. The fermion calculation was checked against the [current derivation](single-trace-current-response18.md), whose root-CAR normalization has its own independent audit.

## Algebra

For (2), the cross terms satisfy

\[
\operatorname{Tr}(X_I^2X_J^2)
=\|X_IX_J\|_{\mathrm{HS}}^2\ge0.
\]

The upper bound is the Hilbert-space inequality \(\|\sum_I X_I^2\|_{\mathrm{HS}}^2\le9\sum_I\|X_I^2\|_{\mathrm{HS}}^2\). Neither direction assumes the matrices commute.

Equation (3) follows from the completed radial tail by integrating the tail of \(R^2/N\). Split the integral at a fixed \(u_0\) larger than \(2C/c\); beyond that point the bound is at most \(e^{-cuN^2/2}\). All resulting moment constants are uniform in \(N\ge2\) and the prescribed compact inverse-temperature interval. This supplies every fixed polynomial multiplication moment needed for the reduction, but it does not itself improve the single-trace fourth moment.

In (4), differentiating the ordered-pair quartic sum contributes a factor two from the square and a second factor two from exchanging the two varied matrix indices. This gives exactly the coefficient \(N\). In a spectral basis of \(X_I\), the factor is

\[
(x_a-x_b)(x_a^3-x_b^3)
=(x_a-x_b)^2(x_a^2+x_ax_b+x_b^2)\ge0.
\]

Tracelessness removes the projected scalar from the mass variation, so that the mass derivative is exactly \(Nm^2A_4\).

Equations (5)–(7) retain the sixteen original Majoranas. The one-direction root extremum is \(8|y_a-y_b|\), and disjoint-root even bilinears commute. For the summed estimate, the fourth-power weight sum is

\[
\sum_{a=1}^N(2a-N-1)^4
=\frac{N(N^2-1)(3N^2-7)}{15}
\le\frac{N^5}{5}.
\]

Hölder first over color and then over the nine directions gives (6). The one-direction equality configuration \(x_a=c(2a-N-1)\) is traceless and ordered for \(c\ge0\); no sharpness claim for simultaneous distinct gamma directions is needed. Maximizing \(bs^{3/4}-as\) gives \(27b^4/(256a^3)\). With \(a=\varepsilon Nm^2\) and \(b^4=4096(9/5)N^5\), the remainder is precisely \(3888N^2/(5\varepsilon^3m^6)\).

For (8)–(10), the traceless completeness identity gives

\[
\operatorname{div}f=(2N-3/N)R^2,
\qquad
\Delta R^2=18(N^2-1).
\]

Consequently the correction is the displayed \(c_N\), with \(0<c_N\le9N^2\). The positive cubic divided differences give positivity of the kinetic quadratic form after restriction to traceless tangent vectors. The symmetrized kinetic commutator contributes \(N^{-1}p(Df)p-(4N)^{-1}\Delta\operatorname{div}f\); every potential variation has the stated negative sign.

## Conditional implication

The elementary claims about (11) are consistent: \(h'_L(t)\ge0\), \(h'_L\) is bounded at fixed \(L\), and \(h'_L(t)\uparrow3t^2\). Its divided differences are averages of \(h'_L\), so their positivity and monotone convergence persist after restricting the quadratic form to traceless matrices. Equivariance and the complete coordinate flow preserve the physical singlet space. The analytic differentiation and removal of the cutoff passed the explicitly delegated independent audit.

Given (12), (13) follows by discarding the favorable \(-\langle B_3\rangle-c_N\) and using the lower bound on \(F_3\) from (7). Dividing (13) by \((1-\varepsilon)Nm^2\) gives the claimed \(O(N)\) consequence of (14), and the \(O(N^{2-\delta})\) consequence of (15). Here \(N^2\le N^{3-\delta}\) for \(0<\delta\le1\). The absorbable version requires exactly \(\varepsilon+\theta<1\), as stated.

Equation (15a) also passes. Rearranging (12) gives

\[
\langle E_3\rangle
=Nm^2\langle A_4\rangle+\langle F_3\rangle+c_N.
\]

The two signs of (7), together with \(c_N\le9N^2\), give both displayed inequalities. The target moment bound therefore implies the corresponding excess bound, and conversely the lower inequality controls the moment from an upper bound on the excess. This is an equivalence of unresolved estimates. It supplies no independent smallness of \(E_3\), and the response correctly says so.

The physical-space restriction on componentwise KMS is appropriate: an adjoint component has charged intermediate states, while the projected Gibbs density has thermal weights only on singlets. Contracting the final indices does not insert the missing intermediate thermal weights. The cited paper explicitly develops its adjoint-word construction for an ungauged matrix model; its formulation does not supply the missing BFSS singlet estimate. See [Cho, Gabai, Sandor, and Yin, §§1–3](https://arxiv.org/html/2410.04262v1).

## Spectral criterion

Let \(D_N\) be the event in (16). On its complement,

\[
\operatorname{Tr}S^2
\le\|S\|_{\mathrm{op}}R^2
\le9L_0^2N^{1-\delta}R^2.
\]

On \(D_N\), positivity of \(S\) gives \(\operatorname{Tr}S^2\le R^4\), and hence

\[
\left\langle\operatorname{Tr}S^2\mathbf1_{D_N}\right\rangle
\le\langle R^8\rangle^{1/2}\Pr(D_N)^{1/2}
=O(N^2)O(N^{-\delta}).
\]

This proves exactly the claimed exponent. The probability is the positive spectral measure of position multiplication in the actual density matrix; no pointwise matrix-kernel positivity assumption is hidden in this step.

The stated radial theorem does not prove (16). The event can be caused by a single eigenvalue of size just above \(L_0N^{(1-\delta)/2}\), with radius squared of order \(N^{1-\delta}\). Its quadratic mass cost is then only \(N^{2-\delta}\), which the existing domination prefactor \(e^{CN^2}\) can overwhelm.

The response incorporates the fixed threshold factor \(L_0=L_0(m,I,\delta)>0\). The proof gains only the displayed factor \(L_0^2\), so all exponents remain unchanged. In particular, the criterion at \(\delta=1\) permits an appropriate fixed spectral scale.

## Applicability

The [local heat theorem](../work/ordered-live-reference-heat.md), equations (2)–(3) and its final scope statement, explicitly requires an actual ordered spectral box and both rectangular Gram caps. Its residual multiplicity formula keeps charged child sectors. The [imbalance refinement](../work/ordered-imbalance-tree-heat.md) budgets local coefficients and scalar terms conditional on actual domains; it does not construct the required global invariant cover or control the complementary region. The response correctly retains those missing requirements.

The [actual recovery theorem](../work/gibbs-mesoscopic-recovery.md), equations (5)–(7), chooses \(q=\lceil\sqrt{N-k}\rceil\) and compares to the different rank \(M=N-k+q\). It supplies a forward variational lower bound for the larger-rank partition function, not the reverse comparison needed to return an arbitrary charged child heat sum to the original denominator. Its input is the actual Gibbs state after the prescribed radial localization, and its charge branches are averaged with their actual weights. It does not assert the same estimate for arbitrary separately normalized spectral-cover states. These limitations are represented accurately in the response.

For (17), write \(g=LN/(N-1)\) for the actual one-color gap. Direct calculation gives

\[
R^2=L^2\frac{N}{N-1}+2a^2,
\qquad
V_N=Na^2g^2,
\qquad
A_4=L^4\left(1+\frac1{(N-1)^3}\right)+2a^4.
\]

With \(L=\sqrt N\), these have the stated orders. The rectangular cross block has both Gram operator norms equal to \(a^2\), whereas the local cap is bounded by a rank-independent constant divided by \(g\), of order \(N^{-1/2}\). Thus this configuration genuinely lies outside that cap while meeting the radius and quartic-energy scales. The example says nothing about its Gibbs probability and is correctly excluded from the status of a counterexample to the requested moment estimate.

## Verdict

No correction to the reviewed algebra or scope is required. The unresolved input is a genuine actual-state bound on the weighted kinetic stress, on its excess over the favorable quartic force, or on a spectral event of the stated strength. The delegated independent Ward-domain check is complete and certifies the actual Gibbs identity used in this reduction. It does not supply the missing power gain or any original full-sequence thermal limit.
