# Single eigenvalue probe review

Lacia independently read all twelve numbered displays and every paragraph of the final [single eigenvalue contraction probe](single-eigenvalue-probe20.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The full [radial core reduction](../work/radial-core-reduction.md), [operator audit](../work/operator-audit.md), [Gibbs block irreducibility](../work/gibbs-block-irreducibility.md), and [single-trace response](single-trace-moment-response18.md) had been read for the bounded structural probe; this final review additionally read the complete [ordered live reference heat](../work/ordered-live-reference-heat.md) and [singlet rank continuity](../work/singlet-rank-continuity.md) to check the two specific uses of those sources.

**Verdict.** All twelve displays and their stated local or conditional interpretations pass. The source correctly establishes the exact local coordinate identity and a failure of state-independent quartic absorption inside the original singlet Hilbert space. It does not claim an actual Gibbs tail. The retained charged adjoint term and the exponent \(13/7\) are correct. Two precision suggestions were incorporated before the source was frozen: the gap comparison now explicitly assumes \(L\le g_b\le aL\), and the adjoint-reference paragraph explicitly assumes \(N\ge3\), \(p=N-1\ge2\). No outstanding correction is required. This review makes no change to canonical material, status, journal, or a commit, and no additional reviewer was spawned.

## Coordinate and physical space

In (1), the spectral projector onto the isolated largest eigenvalue is smooth whenever its gap to the rest of the spectrum is positive. On the stated source set, subtraction of the fixed \(\delta\) preserves its ordering. The inverse adds \(\delta(P_1-I/N)\) using the target's largest-eigenvalue projector. This proves the diffeomorphism assertion. Degeneracies wholly within the lower eigenspace are harmless because their common shift is scalar and the isolated projector remains smooth.

The derivative is identity on the traceless diagonal tangent space. For an off-diagonal Hermitian variation joining the top eigenvector to the \(b\)-th one, differentiating the isolated projector gives the multiplier \(1-\delta/g_b\). Each pair has two real tangent directions, so the determinant is exactly the squared product in (2). The derivative is identity on the other off-diagonal directions and on the other eight matrices. All factors are positive on the source set.

The Jacobian half-density therefore defines a genuine unitary between the two local \(L^2\) spaces, tensored with the unchanged full fermion fiber. Both the map and its scalar Jacobian are conjugation equivariant; hence this unitary commutes with the simultaneous physical gauge action and maps singlets to singlets. Unitary transport preserves the nonzero spectrum and entropy of every density operator on the source space. There is no deleted color block or intermediate charged corner.

The wording about local Dirichlet Hilbert spaces is read as the underlying \(L^2\) spaces with the indicated domains for the forms. It does not assert a bounded isomorphism of the entire source and target kinetic form domains near \(g_b\downarrow\delta\), where inverse derivatives can diverge. The draft explicitly restricts the ensuing identities to smooth compactly supported source vectors, which is sufficient for its calculation and absorption test. It does not apply this map directly to the full Gibbs state.

## Kinetic identity

For \(y=\Phi_\delta(x)\), differentiation of \((U_\delta\psi)(y)=J_\delta(x)^{-1/2}\psi(x)\), followed by \(dy=J_\delta(x)dx\), gives (3) with the displayed factor \(1/(2N)\). The derivative is self-adjoint in the orthogonal spectral decomposition of the Hermitian tangent space. Since \(\nabla\log J_\delta\) is a spectral diagonal direction, it is fixed by the inverse derivative and by its square.

Consequently the integrated cross term in (3) is exactly \(\tfrac12\Delta\log J_\delta\), while the square of the logarithmic derivative contributes \(\tfrac14|\nabla\log J_\delta|^2\). There is no omitted derivative of an angular projector in this integration: its contraction with the diagonal logarithmic gradient is pointwise the identity. Compact support inside the source region removes boundary terms.

Let \(v(\lambda)=\mathcal V(\lambda)\), \(w(\lambda)=\mathcal V(\lambda-a)\), and \(h=w/v\). On the trace-zero eigenvalue hyperplane, the scalar spectral Laplacian is

\[
\Delta_{X_1}=\Delta_\lambda+2\nabla\log v\cdot\nabla
\]

when acting on invariant scalar functions. Its action on the ratio is

\[
\Delta_{X_1}(w/v)
=\frac{\Delta_\lambda w}{v}
-\frac{w\,\Delta_\lambda v}{v^2}=0.
\]

The Vandermonde is harmonic because its Laplacian is an alternating polynomial of smaller degree; translation preserves harmonicity. Its center-of-mass derivative vanishes, so the same argument applies to the trace-zero hyperplane. The quotient equals the positive product \(\prod_{b>1}(1-\delta/g_b)\), which is smooth through lower-eigenvalue coincidences. This validates all equalities in (4), including its continuation across those coincidences.

After this scalar cancellation, only the inverse squared off-diagonal multipliers remain. They give (5) exactly, with no additional zero-order term. At lower degeneracies the sum of equal-weight projectors is basis independent, even if the individual \(b\)-labels are not. The coefficient is positive because \(g_b>\delta>0\).

The scope explanation is also correct. A top-to-bottom variation of \(X_1\) alone is not a simultaneous gauge variation of the tuple and fermion fiber. Singlet support therefore does not annihilate the angular derivatives in (5). Gauge invariance also does not make their configuration-dependent projector independent of the Gibbs kinetic density.

## Multiplication coefficient

For (6), the traceless rank-one direction \(P_1-I/N\) has squared Hilbert–Schmidt norm \(1-1/N\), and its inner product with \(X_1\) is \(\lambda_1\). Expanding the original \(Nm^2\operatorname{Tr}X_1^2/2\) proves the stated mass change.

For (7), the two ordered commutator terms \((1,J)\) and \((J,1)\) contribute \(N/2\) times the full matrix-entry sum. The changed entries occur in the two positions \((1,b)\), \((b,1)\), producing the additional factor two and hence the coefficient \(N\) in the display. Their squared gaps change by \((g_b-\delta)^2-g_b^2=-2\delta g_b+\delta^2\). This is negative on the source set. Neither untouched entries nor the common scalar recentering contribute.

The fermion Hamiltonian is linear in each matrix, so the perturbation in (8) is exactly the one-direction operator evaluated on eigenvalues \((-\delta(1-1/N),\delta/N,\ldots,\delta/N)\). There are precisely \(N-1\) nonzero unordered eigenvalue differences, all of absolute value \(\delta\). The previously established complete CAR norm \(8\sum_{a<b}|\mu_a-\mu_b|\) therefore gives \(8(N-1)\delta\). This is an exact full-fiber norm, with no occupied-mode restriction or vacuum estimate replacing it.

## Physical absorption test

The family (9) is legitimate in the original physical Hilbert space. An invariant real compact bump can be chosen around a compact gauge orbit contained in the source open set, with a nonzero top-to-bottom component of \(X_2\) on an open part of its support. Compactness of the gauge group preserves compact support under averaging. The exterior fermion vacuum \(v_0\) is a genuine invariant vector by the operator audit. Both \(\chi\) and \(\operatorname{Tr}(X_1X_2)\) are invariant, so every \(\psi_\ell\) is a normalized smooth compactly supported singlet.

The phase has modulus one, hence all scalar and matrix-valued multiplication expectations are independent of \(\ell\), including the signed fermion perturbation. On the traceless first-matrix coordinates,

\[
\nabla_{X_1}\operatorname{Tr}(X_1X_2)=X_2.
\]

Thus each projected gradient is a real projected gradient of \(\chi\) plus \(i\ell\chi\Pi_{1b}^{\rm off}X_2\). Their real cross term is zero. This proves (10) with exactly its coefficient. In an orthonormal Hermitian coordinate basis, \(|\Pi_{1b}^{\rm off}X_2|^2=2|(X_2)_{1b}|^2\); the displayed projected norm already contains that factor, so no factor two is missing.

The explicit top-to-bottom support condition stated after (10), rather than generic noncommutation only in a lower block, makes \(c_\chi>0\). Sending \(|\ell|\to\infty\) therefore defeats any absorption by the fixed quartic decrease plus a bounded multiplication allowance on that compact region. This argument works at each fixed rank and is a statement about a uniform form inequality. It supplies no statement about which \(\ell\)-values occur thermally and is not a counterexample to an actual Gibbs tail. The draft states this distinction correctly.

With the corrected condition \(L\le g_b\le aL\), fixed \(a\ge1\), and \(0<\delta\le L/2\), the coefficient in (5) is bounded above and below by positive constants depending on \(a\) times \(\delta/L\). A bound obtained by replacing this adaptive form by the total Gibbs kinetic energy \(O(N^2)\) consequently has scale \(N^2\delta/L\). Comparing with \(Nm^2L\delta\) yields only the \(\sqrt N\) threshold at fixed mass. The draft does not treat this arithmetic as an actual Gibbs localization or transfer (4) to variable-amplitude clipping.

## Rank exponent and charged degree

The actual Gibbs modulus in the rank-continuity source, at \(q=1\), gives \((p_n-p_{n+1})_+\le Cn^{-1/7}+O(\log n/n^2)\). Therefore

\[
\log Z_n-\log Z_{n+1}
=n^2(p_n-p_{n+1})-(2n+1)p_{n+1}
\le Cn^{13/7}+O(n),
\]

using the uniform two-sided pressure bound. This proves (11), including its normalization correction. The first line of equation (20) in that source even supplies an \(O(\log n)\) remainder directly, but the weaker stated \(O(n)\) bound is valid and changes none of the probe's conclusions. Balancing \(NL^2\) against \(N^{13/7}\) gives \(L\) at the scale \(N^{3/7}\), as stated. No conversion to a probability estimate is justified or asserted.

For (12), take \(q=1\), \(p\ge2\), and trivial external representation. Let \(W\) be the complex rectangular representation of the residual group \(S(U(p)\times U(1))\). Its restriction to \(SU(p)\) is fundamental, with a residual central character; \(W^*\) carries the opposite character. There are eight complex transverse matrices, so the complexified bosonic one-particle reference space is \(8(W\oplus W^*)\). The mixed part of its symmetric square contains \(64\) copies of

\[
W\otimes W^*=\mathbf1\oplus\mathrm{Adj},
\]

all with trivial residual central character. The reference fermion vacuum is residual trivial by the exact source. Thus bosonic degree two and fermion degree zero already pair the child adjoint type with an adjoint reference copy to yield a residual invariant. Since the adjoint is self-dual, each copy contributes one invariant contraction. In particular, the positive multiplicity claimed in (12) is present, and its occupation weight is exactly \(e^{-2s_b}\), with no \(s_f\) factor.

The trace multiplying this weight is the complete adjoint **multiplicity** trace with ambient coefficient \(N\), as in source equation (31), not the physical isotypic trace multiplied by \(\dim\mathrm{Adj}\), and not a singlet partition function. The displayed reference term therefore uses the correct convention. The endpoint \(p=1\) would have no nonzero adjoint; the final source explicitly excludes it in this paragraph.

Vacuum restriction would discard this and other positive reference summands and lower the upper comparator. It cannot replace the complete comparator in the existing upper heat estimate. The rank-continuity statement used in (11) compares singlet traces and supplies no bound on this charged multiplicity term. The draft also retains the source's ambient coefficient, changed inverse temperature, geometric domain, cross-coordinate cap, curvature alternative, coefficient loss, and missing global cover, so it makes no unlicensed substitution between the local heat estimate and the original denominator.

## Final scope

The calculation establishes a local entropy-preserving physical transport, its exact angular kinetic cost, and an explicit obstruction to a state-independent multiplication-only absorption of that cost. The independent reference-degree check identifies charged data still present in the actual one-spike comparator. These conclusions match the source's opening and closing scope statements. No new tail, improved Gibbs moment, rank limit, mass-removal result, or low-temperature coefficient is proved. This closes the requested bounded review; there is no additional research task or sufficient-hypothesis chain in this audit.
