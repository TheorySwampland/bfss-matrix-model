# Gap-independent word frame review

Lacia freshly read the entire completed [source](gap-independent-word-frame27.md), including its statement, all 24 numbered displays, physical use, and final scope. The accepted source has SHA256 `afbdcd3a75e83eb6f05f762a4e6a8e3bd35fe5e23dfd590e1921aa18c067c045`; its final provenance-only review link was checked after the complete read. This is the sole full-file review. The reviewer checked the mechanisms during development and supplied the positive Choi-order simplification; this review does not claim blind independent discovery.

**Verdict: accepted.** No mathematical correction is required. The full-matrix sampled frame has derivative row at most \(CN\log(100N)/g\) for every positive threshold with nonempty capped domain. Its coefficient entropy retains the stated dependence on the cap and gap.

## Moment and polar check

The two centered letter means eliminate cross terms in both word matrix moments. Taking the trace of the surviving diagonal terms removes their unitary transports and gives \(hd/(2R^2)\) in (9). This is the asserted linear trace bound, with no hidden inverse gap.

Positive Choi order bounds each half-word covariance by \((1+N^2\tau)Ma/N\); the two-term rank-one inequality gives exactly \(g_F=19L(1+N^2\tau)/(9R^2)\). In the mixed Gram, both Haar terms vanish. The second uses \(\mathsf R_F\mathsf R_V^*=\mathsf R_{V^*F}\), with the correct order of right multiplication. The remaining operator-norm row is bounded by

\[
2N\tau\sqrt{\frac{Md}{2R^2}}
=\frac{N\tau\sqrt{dL}}R=b_F.
\]

The same bound controls the adjoint family. It has no extra factor of word length, matrix dimension, or inverse gap.

The covariant Gram derivative in (13) and the identity \(Df_S([A,S])=[A,f(S)]\) give (14) with the displayed signs and operator order. No derivative of the position-dependent \(C_\alpha\) enters this pointwise cancellation. For \(S\ge I/(3N)\), the inverse-square-root derivative has norm at most \((3N)^{3/2}/2\). Together with \(\|B^*\|\le\sqrt{2/N}\) and the mixed row bound, this gives \(54N^2b^2\) for the second term. The two successive product inequalities yield precisely

\[
12N\gamma+216N^2b^2+\frac{N}{9R^2\delta}.
\]

The Lie estimate acts on the full matrix space and the preceding bounds are operator rows, so arbitrary fermion entanglement introduces no dimension factor.

## Sampling check

The new length is bounded by the length used in the cited sampling proof. Thus \(P\ge900\), \(\delta^{-1}\le P^4\), \(L\le P^6\), and the displayed deterministic derivative bounds remain valid. In particular the changed observable satisfies \(\|T_{w,\alpha}\|\le P^9\) and each coordinate derivative is at most \(P^{17}\), comfortably within the common \(P^{30},P^{40}\) envelopes. The short-neighborhood gap estimate remains valid for arbitrarily small \(g\), since \(P\) already contains \(g^{-1}\).

The internal net, scalar entry concentration, and interpolation give exactly the three errors in (20). The resulting list is fixed throughout the whole capped region before differentiation. Its empirical mixed Gram is exactly \(\widehat B_{F,\alpha}\widehat B^*\), so the wordwise innovation and covariant polar identities apply to the actual sampled frame; there is no approximate differentiation step.

The rank-only tolerance controls the mixed contribution by a constant times \(NL/R^2\). The ceiling in the word length is included in (23), whose constant 1000 is valid. The residual \(12NP^{-98}+432N^2P^{-192}\) is at most \(P^{-95}\le N/g\). Thus the final row contains no \(\log(g^{-1})\) or \(\log R\), and the proposed absolute constant \(10^6\) is sufficient. Exact gauge covariance survives the fixed sampling and polar normalization.

## Physical scope check

The adjoint restriction preserves the original scalar and complete fermionic multiplication forms. The kinetic coefficient \(1/(2N)\) gives (24), and the bounded derivative at each fixed cap and positive gap extends the map from the equivariant compact core to the full source Dirichlet form domain. No regular boundary or extension through zero inertia is assumed.

The source proves the capped frame and its physical kinetic inequality. It leaves adaptive gap assembly, removal of the radius cap, an inverse-inertia Hardy inequality, and a global charged heat theorem to separate work. Its provenance and scope match the demonstrated result.
