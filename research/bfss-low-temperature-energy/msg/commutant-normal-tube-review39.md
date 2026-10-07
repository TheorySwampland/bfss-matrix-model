# Review of the uniform commutant normal tube

## Verdict

The complete [source manuscript](commutant-normal-tube39.md), including all 33 numbered equations and every intervening argument, passes review. The accepted source SHA-256 is `01b791cad3b3d68fd294dae6ca1da7bdbff517e691406eb418512f865bbcab37`.

This is a fresh whole-manuscript audit following shared development of the mechanism. The reviewer had already checked the near-inclusion construction, normalizer factorization, projected chord argument, and exceptional types during that development; the review is not presented as a blind rediscovery. The entire initial held source was read, and the subsequent sole sentence restricting the gap-gradient statement to non-scalar types was read separately. Reversing precisely that sentence recovered the initial full-read hash. The final provenance-only source replacement was read and reversed exactly to the held source hash; all mathematical content remains unchanged.

The conclusion is a geometric theorem with constants independent of matrix rank and representation multiplicity. It establishes a global nearest point in each specified closed algebra locus, and separates tubes of distinct types when their bases satisfy one common positive gap bound and their normal radii obey one common bound. It makes no assertion about the Gibbs weight of these domains.

## Algebra and tangent

The represented algebra convention in (1) includes arbitrary multiplicities. The closed locus in (2) is closed by compactness of the unitary group. Its exact tuples are dense: the diagonal element and connecting element generate the coefficient algebra, including its central projections, and subtracting global scalar traces preserves that unital algebra. The maximal-minor argument correctly identifies the proper-generation locus as a polynomial zero set with empty interior.

The normalizer Lie algebra is the sum of the Hermitian parts of the algebra and its commutant. Discrete permutations of identical represented summands do not alter its dimension. The associated bundle is injectively immersed, and compactness gives continuity of its inverse onto the exact stratum. This proves the asserted embedded submanifold, rather than only a parametrized immersion.

The tangent summands are orthogonal and have dimension \(9(a-1)+N^2-a-c+r\), so the full normal dimension is \(D=8(N^2-a)+c-r\). Equation (6) gives the entire normal space: after the coefficient expectation vanishes, the orbit-normality residual is already perpendicular to both coefficient and commutant directions. Testing the remaining orbit complement therefore forces the residual itself to vanish. In a repeated representation, this condition is the conditional-expectation condition, not separate vanishing of every diagonal matrix block.

## Near inclusion

The Kraus normalization in (9) gives the trace-preserving expectation onto the stated represented algebra. The dilation projection commutes with that algebra, and the compressed generated algebra is exactly the expectation algebra in (10). The projection commutator bound has constant one, so averaging gives distance at most \(\gamma\), and spectral rounding gives distance at most \(2\gamma\).

Both polar-unitary steps are valid. In particular, the scalar expectation along an eigenvector of the polar unitary lies on its eigenvalue ray and inside the disk centered at one. Invertibility makes the ray coefficient positive, giving the displayed polar bound. The rounded projection yields a unital homomorphism into the target corner; Haar averaging then gives an invertible intertwiner whose polar unitary implements that homomorphism. The final bound \(18\gamma\) follows without a dimension factor. Equal complex dimensions turn the resulting inclusion into equality.

These checks concern the complete proof in (7)–(13). The primary text of [Christensen’s Corollary 4.2(e), printed page 256](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6276-11511_2006_Article_BF02392125.pdf), was also checked: it concerns finite-dimensional algebras with a common unit, and its proof uses a nearby homomorphism and a polar intertwiner. The historical attribution is accurate; the manuscript derives its own constants.

## Normalizer factor

The two conditional expectations commute and their product is the central expectation. Thus (14) is the trace-orthogonal projection, with the stated operator-norm bounds.

The right logarithmic derivative in (17) has the correct sign. Its inverse bound yields the remainder constant 16 and contraction constant 48. For \(\kappa\le2^{-12}\), the bootstrap bounds on the iterates, the two summable series, and the principal-logarithm domain close simultaneously. The ordered right product of normalizer factors converges, giving precisely \(V_0=e^{it}v\). The construction supplies the required small representative without a bound involving the norm of the base tuple.

## Chord

For a competitor in the closed locus, its witness coefficient algebra has the prescribed type even if the competitor has a larger actual commutant. The witness commutant has the required dimension and commutes with the competitor. Therefore the base gap alone proves (21); no competitor gap or nondegeneracy assumption is used.

The aligning unitary maps the witness algebra onto the base algebra. Factoring its adjoint, as the source does, gives the correct orientation in (23). Projection of the actual rotated chord removes \(h\), while the linear orbit term belongs to the coefficient orthogonal complement. The resulting bound \((1-r_t)L\le d\) proves all three estimates in (24).

The improved Hilbert–Schmidt bound on \(t\) controls the final remainder. The exact constant calculation is \((4/3)((4/3)+2(7/3))=8\). Normality annihilates both retained first-order terms, proving (25) for all nearby competitors in the closed locus. This is the step that supports global nearest-point uniqueness in the later section.

## Curvature

The curve used in (26) remains in the exact stratum for sufficiently small parameter. Its acceleration retains both the mixed term and the orbit–orbit term. With the tangent splitting orthogonal, the largest eigenvalue of the resulting two-variable quadratic form is \(1+\sqrt5<4\), establishing the shape operator bound in (4).

Minimality holds for every represented algebra type. The isotropy group fixes the mean-curvature vector, whereas its fixed vectors in the ambient traceless tuple space are exactly the coefficient tangent. A vector that is both normal and in that fixed tangent space must vanish. This argument also handles repeated irreducible summands.

The covariance estimate for the orbit generators follows from the base gap. Bessel's inequality bounds each of the mixed and orbit–orbit shape blocks by the same commutator sum; the latter uses orbit normality and the Jacobi identity. Hermitian completeness then gives \(2N\rho^2/G\). Counting the mixed block twice and the orbit block once produces exactly \(6N\rho^2/G\), with no number-of-summands factor.

## Nearest point and coordinate

Any competitor no farther from \(X\) than the proposed base lies within \(2\rho\) of that base, so it is inside the chord estimate's range. The positive coefficient in (28) gives unique global minimization over the entire closed locus, including its degenerate part.

For two bases at the same positive gap threshold, a difference in kernel dimensions contradicts singular-value perturbation. Equal dimensions and near inclusion then identify the exact represented type. The preceding global nearest-point result proves injection across the resulting common-gap family. The scalar-origin case is also excluded from collision with a different gapped type by this singular-value argument.

The principal type has \(D=0\), and its normal map has only zero normal displacement. The scalar type is the single origin, with the full ambient normal space and Jacobian one. Its absence of positive inertia modes is handled separately; the formal value \(q=+\infty\) is never used to create an infinite tube radius or to assert a weak gradient.

For a non-scalar fixed type, the first positive eigenvalue index in (30) is \(c\) on the traceless Hermitian space, because the kernel there has dimension \(c-1\). Singular-value perturbation proves the intrinsic Lipschitz bound even at crossings. The differential of the normal map and (26) give the positive Jacobian and the derivative estimate in (33). Composition with the intrinsic gap gives the almost-everywhere ambient gradient bound below three. The source correctly separates fixed-type tubes using their own intrinsic gap from cross-type tubes using a common fixed gap.

## Verification and scope

The source hash, exact one-sentence revision, all 33 consecutive equation tags, paired mathematical delimiters, and whitespace were checked. Exact rational arithmetic also checked every explicit smallness margin in the alignment, normalizer iteration, nearest-point comparison, and gradient estimate. These checks support the proof audit; they are not a numerical substitute for it.

No mathematical gap remains in the stated geometric result. The theorem supplies canonical geometric coordinates and the stated curvature information. A thermal localization, a heat-trace comparison, or a BFSS low-temperature limit requires additional arguments that this manuscript does not claim.
