# Full-source review of four weak directions in a small sector

## Verdict

Accepted. Lacia freshly read every paragraph, all 42 numbered displays, and every unnumbered formula in [four-weak-small-sector-rounding36.md](four-weak-small-sector-rounding36.md). The accepted source has SHA256 **2ffbd1719106b2bd5c587fb38e53f79fa0ac255447ea17eb2164fb73489c6325**. No mathematical correction remains outstanding. The audit includes the three-weak lemma without concentration and the final minimization over the actual representation type. The final provenance-only replacement was freshly read and independently reversed to recover the fully read source hash **fe1ba26901076fcf4244935809d9e71e8d660d8d90380065b45d99eb2462f9af**, confirming that all mathematical content and other prose are unchanged.

The operative geometric inputs were checked against the [rank-adapted one-weak construction](high-charge-one-weak-heat30.md#rank-adapted-rounding), [concentrated two-plane construction](two-weak-charge-heat33.md#concentrated-plane-rounding), [concentrated three-plane construction](three-weak-charge-heat35.md#canonical-four-block-endpoint), [ordinary two-weak rounding theorem](three-block-inertia-rounding26.md#statement), and [ordinary one-weak construction](one-weak-inertia-heat25.md#spectral-rounding). Only their stated geometric conclusions enter this source. Their heat conclusions are not imported.

The reviewer participated in developing and checking several ingredients before assembly, including the restricted min--max argument, weighted concentration transfer, rectangular square-root estimate, and small-sector completion. This is a fresh complete verification of shared development, not a claim of blind independent discovery.

## Initial cut and spectral transfer

Displays (4)–(6) work for every separated weak dimension \(\ell\). Cubic stationarity on the entire weak sphere gives \(P_{S_X}(t^2)=at\). Spectral invariance of \(S_X\) then yields the exact residual energy identity in (5), even when the maximizing vector is not an inertia eigenvector. The contradiction for \(M\ge2\Delta\) uses concentration only through \(M^2\ge1/K\). The total squared root-assignment error is at most \(64\varepsilon/g\); the proof does not multiply that total error by \(N\). Both roots are occupied. The cited rank-adapted mean-gap calculation supplies the displacement \(64K\varepsilon\).

Minimizing over the finite union of compact proper Grassmannians and taking orthogonal block projection supplies the true two-block normality in (6). No alignment with the preliminary cubic flag is assumed. The commutator perturbation norm is at most \(2\rho\), and all square-root differences used before squaring are positive under the stated smallness. The strong eigenvalue satisfies \(G>g/2\), while the first \(\ell\) eigenvalues remain strictly below \(G\).

Normality and Jacobi make the two mixed sums in (8) equal, and the relative scalar annihilates either mixed sum. For (9), the intersection with the orthogonal complement of the cross low space has dimension at least \(a\). All strong eigenvalues of the comparison form are at least \(G/2>\varepsilon\); min--max therefore bounds all \(a\) diagonal low eigenvalues by \(\varepsilon/a_0\). For (10), removing only the noncentral diagonal low space leaves an intersection of dimension at least \(b+1\). Its comparison form has one central zero and the \(b\) cross low eigenvalues; every remaining eigenvalue is at least \(G/2\). This gives the same bound on every cross low eigenvalue. The endpoint cases \(a=1\) and \(b=0\) are included.

Thus (11) is a bound on the separated low spectrum with constants independent of \(\ell\). It does not require a global inequality \(\mathcal I_B\le2\mathcal I_X\) when both parity summands have noncentral weak directions. The source correctly distinguishes this statement from the later global comparison in (31).

## Concentration and rank

The estimate \(\|L_Yw\|\le2\rho\|w\|_{\rm op}\) is essential in (12). The strong gap of \(X\), the weak energy bound (11), and homogeneous concentration on \(S_X\) give the displayed inequality with the same factor \(\|w\|_{\rm op}\) in the perturbation term. Solving it gives (13) at scale \(K\varepsilon/g\), without an extra factor \(K\). Applying it to the relative scalar gives \(p\le4K\).

For a kernel vector, the weak energy contribution vanishes. Orthogonality of its projections onto \(S_X\) and its complement gives the squared estimate in (15). At \(\eta\le2^{-12}\), one has \(a_{\rm n}\le1/4\), so \(K(1+a_{\rm n})^2+a_{\rm n}^2\le13K/8\). This independent kernel argument and the full low-space transfer are both valid for arbitrary \(\ell\). The theorem consistently retains the looser \(4K\) bound.

## Rectangular estimate and case division

For (16)–(18), diagonalizing the Hermitian dilation \(\mathcal M\) reduces the Hilbert--Schmidt commutator inequality to \(\bigl||x|-|y|\bigr|\le|x-y|\). The commutator with the dilation has squared norm \(2\lambda_T\), explaining the factor two in (17). Centering \(\sqrt{T^*T}\) and using its Hilbert--Schmidt norm one and rank at most \(p\) gives exactly \(2\lambda_T\ge h(1-p/q)\). No factor \(p\) multiplies the energy, no invertibility is required, and child scalar centers do not affect the argument.

Complex-linearity makes the real low cross dimension even. The relative scalar already occupies one of the four low slots, so (19) exhausts the possibilities \(b=0,2\). The child counts include zero eigenvalues; a rank-one child contributes an empty traceless space. Restricting the transferred concentration bound to a child gives \(K_{\rm child}=4K\), with energy \(2\varepsilon\) and strong gap \(G\).

In the ordinary case only the large child is refined. The three nontrivial rows of the table have displacement constants \(64\cdot4\cdot2=512\), \(576\cdot4\cdot2=4608\), and \(4672\cdot4\cdot2=37376\). Their smaller-rank constants are \(32\cdot4=128\), \(132\cdot4=528\), and \(532\cdot4=2128\). The large-child size and smallness requirements follow from \(q\ge N-4K\) and \(16\eta\le2^{-80}\). Orthogonality to the first cross residual gives \(64+37376=37440\), while \(4+2128=2132\) bounds the complementary rank. Perturbing the original rectangular commutator map preserves its gap above \(g/4\), as required by (22).

In the exceptional case, (18) rules out locating the sole child weak direction in the smaller child. Cutting the one weak direction in the large child gives the orthogonal displacement bound \(576K\varepsilon\) and complementary rank \(132K\). All child traceless gaps exceed \(g/4\). A hypothetical low cross eigenvalue joining the large child to either smaller child is at least \(g/16\) by (18), whereas the fourth full eigenvalue is at most \(2401K\varepsilon<g/16\). Hence such a low eigenvalue cannot occur. The child traceless eigenvalues are at least the fifth full threshold, rather than necessarily strictly greater than that threshold. A low pair between the two small children is retained, including the zero pair associated with an \(M_2\) commutant.

## Coarse normal endpoint

The competitor (26) need not have a normal residual at its final coarse flag. The separate minimization (27) repairs exactly this issue. Its constraint set is nonempty and closed; compactness of the Grassmannian and a bounded minimizing sequence give attainment. Perturbation from \(X\) puts the fourth eigenvalue below \(h=g/16\) and the fifth above \(g/2\). Every eigenvalue of either constrained summand is consequently at least the fifth full eigenvalue. Both gap constraints are strictly inactive.

All sufficiently small block-diagonal coefficient variations and flag conjugations are therefore admissible. Their first variations give both conditions in (29). The trace constraint leaves no scalar residual because both tuples have zero total trace. The large block is irreducible, and the cross gap excludes intertwiners, so (30) gives \(\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C\) with \(\dim_{\mathbb C}\operatorname{Comm}(D)\le4\). This is an upper bound, not a claim that the coarse small commutant is already \(\mathbb C^4\). The four weak directions lie in a space of real dimension \(k^2\), forcing \(k\ge2\).

At this endpoint the whole cross summand is strongly gapped. The normality estimate now does give the global form comparison in (31), so the weak energy improves to \(2\varepsilon\). Removing the relative zero leaves exactly three small-child weak eigenvalues. When \(k\ge3\), the fourth child eigenvalue is at least the fifth full eigenvalue. This step avoids feeding an \(O(K\varepsilon)\) energy into a further rank-dependent refinement.

## Completion without concentration

The lemma (32)–(37) has its own hypothesis \(nu/h\le2^{-40}\). Its first cubic cut uses the full three-dimensional low space and the exact residual energy identity. If \(M\ge2\Delta\), combining \(\|q\|\ge7M^2/16\), \(\|q\|\le2M\sqrt{u/h}\), and \(M\ge4/\sqrt n\) forces \(nu/h\ge49/64\). Otherwise the root clusters are occupied and separated, and their displacement is at most \(nu\). Nearest two-block minimization and restricted min--max give (33) without concentration.

If the cross summand is strongly gapped, the two child low directions lead either to one ordinary three-block cut or to one ordinary one-weak cut in each child. The cited smallness conditions follow from \(n(2u)/G\le4nu/h\). The ordinary three-block theorem allows an input of rank two and proves such a case impossible under its hypotheses, so no unsupported child-size assumption is introduced. Orthogonal addition gives at most \(7nu\). Four commuting projectors, together with the positive fourth gap, give the exact commutant \(\mathbb C^4\).

For the exceptional pair, both child traceless spaces are strongly gapped. The density commutator identity in (34) gives \(\|T^*T-I_q/q\|_{\rm HS}\le2z\sqrt r\) and \(z\le q^{-1/2}+2\sqrt r\). If \(p<q\), the zero density eigenvalue forces \(1\le2\sqrt{qr}+4qr\), contradicted by the smallness assumption. Thus \(p=q=d\), and (35) gives \(\sigma_{\min}(T)^2\ge1/(2d)\).

The sign-function divided-difference bound in (36) is valid on the spectrum of the invertible Hermitian dilation, with constant \(1/\sigma_{\min}(T)\). Both dilation commutators contain the same factor two, so the stated polar matching energy is correct. Equivalently, after writing \(T=UP\), the equation for the Hermitian difference of the matched children is a Sylvester equation with denominator at least \(2\sigma_{\min}(T)\). Averaging the two matched children costs half the matching energy, at most \(d\lambda_{\rm c}\le nu\). Together with the orthogonal first residual this gives \(2nu\). The resulting contained \(M_2\) algebra and the positive fourth gap give exact equality of commutants.

Applying the lemma with \(n=k\), \(u=2\varepsilon\), and \(h=g/2\) gives \(8528\eta<2^{-40}\) and the additional displacement \(14k\varepsilon\le29848K\varepsilon\). For \(k=2\), the color trace identity gives distance at most \(3\varepsilon/2\) to the scalar tuple directly; no nonexistent fourth child eigenvalue is invoked. The coarse residual and small-child correction are orthogonal, so \(37440+29848=67288\). The contained five-dimensional commutant and the positive fifth eigenvalue prove the exact alternatives in (39).

## Normality of the final type

The raw small-sector refinement need not preserve full orbit normality. Displays (40)–(42) use a second, distinct minimization over unitary conjugates of the actual coefficient algebra. For each unitary, orthogonal conditional expectation is the best coefficient tuple and preserves total trace. Its distance varies continuously on compact \(U(N)\), so the minimizer exists and does not exceed the competitor's displacement. Its commutant contains the fixed five-dimensional algebra; the fifth gap excludes any additional commuting directions. Thus the minimizer has the claimed exact representation type.

Coefficient and unitary-orbit variations give the two identities in (41). For the \(M_2\) alternative, the coefficient condition is zero partial trace over the multiplicity factor. Separate vanishing of every small diagonal residual block is neither proved nor needed. The fixed ranks retain the unique large irreducible block and the total complementary rank bound \(2132K\).

## Scope and verification record

All statements include \(\varepsilon=0\) and the unranked lemma includes \(u=0\). In particular, the weak inequality before \(2^{18}K\varepsilon\) in (28) is necessary and correct at zero. Strict gap conclusions remain valid because \(g,h>0\).

The source proves geometric existence, spectral gaps, small complementary rank, and true first-variation normality. It does not prove uniqueness, smooth endpoint selection, a canonical tube, charge transport, heat comparison, Gibbs-region weight, or any prescribed physical limiting statement. The general structural lemmas are distinguished from the explicitly four-dimensional concentrated refinement. The noncommutative alternative is retained throughout.

A separate exact rational calculation verified all numerical gap margins, child-size and smallness conditions, displacement and rank constants, polar bounds, and the final total. The accepted source has all 42 sequential equation tags, balanced math delimiters, existing local reference targets, and no control-character or trailing-whitespace defect. These checks supplement the full mathematical audit above.
