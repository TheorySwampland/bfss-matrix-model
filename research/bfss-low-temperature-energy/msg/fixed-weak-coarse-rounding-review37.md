# Full-source review of fixed-weak-dimension coarse rounding

## Verdict

Accepted. Lacia freshly read every paragraph, all 26 numbered displays, and every unnumbered formula in [fixed-weak-coarse-rounding37.md](fixed-weak-coarse-rounding37.md). The accepted source has SHA256 **c90dbb97a1002cce7877226c2a1e090694686a15f444abca18c7fb0c2b9cf439**. No mathematical correction is required. The complete source was reread after adding the rank corollary (26), including the actual-small-rank radius estimate in (23)–(25). The final provenance display-count change was freshly read and independently reversed to recover the fully read source hash **a0d12fb81f685b9db8ef386fb5f8e22e13dd798892738621dd77bdd66fa43913**, confirming that all mathematical content and other prose are unchanged.

The complete entry and prescribed problem were reread. The operative [arbitrary-dimensional first cut and structural transfer](four-weak-small-sector-rounding36.md#initial-two-block-cut), [rectangular square-root estimate](four-weak-small-sector-rounding36.md#rectangular-square-root-estimate), and [rank-adapted one-weak calculation](high-charge-one-weak-heat30.md#rank-adapted-rounding) were freshly checked. Only their geometric estimates enter the proof.

The reviewer participated in developing and verifying the induction, supplied its explicit recurrences, and checked the sharper normal-radius argument before assembly. This is a subsequent complete source verification of shared development, not a claim of blind independent discovery.

## Constant and spectral convention

The closed forms in (1) solve the stated recurrences. Both constant sequences increase with the weak dimension. The induction in (5) proves the uniform product bound \(A_\ell\delta_\ell\le2^{-94}\): the first value is exactly \(2^{-94}\), and the next product is \(64\delta_\ell+\frac12A_{\ell-1}\delta_{\ell-1}\), which remains below the same bound. The child smallness relation uses \(16\delta_\ell=\delta_{\ell-1}\) only when \(\ell\ge2\). The table agrees with both closed forms.

These bounds imply \(9A_\ell\eta<1/16\), \(64A_\ell\eta\le2^{-88}<1/4\), and positive square-root differences in every spectral perturbation estimate. In particular \(\varepsilon<g\), so (2) defines an exactly \(\ell\)-dimensional low spectral space. The size assumption also ensures that all original eigenvalue indices exist. All norms and eigenvalues retain the original trace normalization and the real traceless Hermitian color space.

## First split and structural transfer

At a cubic maximum on the whole weak sphere, \(P_{S_X}(t^2)=at\). Spectral invariance then gives the exact residual energy identity in (6), without requiring the maximizing vector to be an eigenvector. If \(M\ge2\Delta\), its residual bounds force \(M^2\le1024\varepsilon/(49g)<1/K\), contradicting concentration. The resulting total root-assignment error is at most \(64\varepsilon/g<1\), so both roots are occupied. The rank-adapted mean-gap calculation gives the stated opposite-cluster separation and squared displacement \(64K\varepsilon\), without a factor \(N\) on the total assignment error.

Nearest two-block minimization exists by compactness of the proper Grassmannians and orthogonal projection for each flag. It gives a cross-block residual and the orbit normality in (7). The perturbation norm is at most \(2\rho\), and (5) leaves a strong gap \(G>g/2\) above precisely \(\ell\) low eigenvalues. No comparison of the minimizing flag with the preliminary cubic flag is needed.

Normality and Jacobi give both expressions for the mixed sum in (8); the relative scalar annihilates that sum. Removing the cross low space leaves an intersection with \(S_X\) of dimension at least \(a\). Every strong eigenvalue of the restricted lower form is at least \(G/2>\varepsilon\), so min--max bounds all its \(a\) diagonal low eigenvalues. Removing only the noncentral diagonal low space instead leaves an intersection of dimension at least \(b+1\). Its lower form has one central zero and the \(b\) cross low eigenvalues; all other eigenvalues are strongly gapped. Thus (9) bounds the entire low spectrum. The cases \(a=1\) and \(b=0\) require no separate assumption.

For (10), the estimate \(\|L_{Y_1}w\|\le2\rho\|w\|_{\rm op}\) retains the operator norm of the particular low vector. The strong gap of \(X\) and homogeneous concentration on \(S_X\) then yield the displayed lower bound, at scale \(K\varepsilon/g\). Applying it to the unit relative scalar gives \(p\le4K\). This argument needs no bound on the multiplicity of weak cross directions. It also does not assume a global form comparison at the first two-block endpoint.

## Child induction and base case

The relative zero already occupies one low slot, so the large-child count satisfies \(0\le r\le\ell-1\). Every child eigenvector below \(G\), extended by zero into the other block, belongs to the full low space of \(B_1\). Thus its energy is at most \(2\varepsilon\), and its concentration is exactly sufficient for \(K'=4K\). Scalar-center subtraction and restoration preserve the internal inertia, the displacement, and the required total child trace.

The next child eigenvalue is defined: \(q\ge16\ell-4\) implies \(q^2-1>r\). Its value is at least \(G\) by definition of the count. When \(r>0\), the size calculation \(4B_\ell-4=12+16B_{\ell-1}\ge16B_r\) and the bound \(K'\varepsilon'/G\le16\eta\le\delta_r\) verify every inductive hypothesis. This branch has \(\ell\ge2\), so no undefined \(\delta_0\) occurs.

When \(r=0\), the large child is already strongly gapped. The interpretation \(k'=0\), \(C'=A=C\), and zero child displacement introduces no fictitious cross summand. In particular, \(\ell=1\) starts the induction with this case alone. The induction uses the coarse child conclusion and its \(A_r\) displacement bound; it neither needs an exact small commutant nor depends on the sharper radius estimate proved afterward.

## Grouped competitor and cross exclusion

The child correction remains inside the original large diagonal block, and is therefore orthogonal to the first cross residual. Its squared distance adds as \(64+8A_{\ell-1}=A_\ell\), while the complementary ranks add as \(4+4B_{\ell-1}=B_\ell\). The resulting large rank satisfies \(Q\ge N-B_\ell K\ge3N/4\), and also \(Q\ge3B_\ell K\). Hence \(p/Q\le4/(3B_\ell)\le1/3\).

The perturbation bounds (15) put every global weak eigenvalue below \(g/16\) and the next global eigenvalue above \(g/2\). The weak coefficient follows from \((\sqrt\varepsilon+2\sqrt{A_\ell K\varepsilon})^2\le9A_\ell K\varepsilon\), using \(K\ge1\) and \(A_\ell\ge1\). This is a weak inequality, including at \(\varepsilon=0\).

For (16), the Hilbert--Schmidt absolute-value commutator contraction on the Hermitian dilation gives energy at most \(2\nu_T\) for the large-side square root. Centering that square root and using its norm one and rank at most \(p\) gives \(2\nu_T\ge H(1-p/Q)\). Thus every original-small-to-new-large cross eigenvalue is at least \(H/3>g/12\). The large-child internal gap and the inductively supplied new-small-to-large cross gap already exceed \(g/4\).

All three are invariant summands of the full inertia and have no eigenvalue among its first \(\ell\). Each of their eigenvalues is consequently at least \(\lambda_{\ell+1}(\mathcal I_{C_*})>g/2\), proving (17). This argument covers any multiplicity of the original weak cross space. No assumption is made about the weak spectrum inside the grouped small sector.

## Attained normal endpoint

The grouped competitor supplies a nonempty constraint set in (18). Compactness of the fixed-rank Grassmannian, boundedness of a minimizing tuple sequence, and closedness of the spectral constraints give attainment. The same displacement bound yields \(\lambda_\ell(B)<h\) and \(\lambda_{\ell+1}(B)>g/2\). Since each constrained eigenvalue is already at least \(h\), it must be at least the latter full spectral threshold. Both gap constraints are strictly inactive.

All sufficiently small trace-preserving block-diagonal coefficient variations and flag conjugations are therefore admissible. Their first variations give (20). Orthogonality to the traceless block-diagonal variations leaves only a possible global scalar residual, which vanishes because both tuples are traceless. Thus the residual is cross-block and orbit normal.

The complete cross summand is strongly gapped at this final endpoint. The ordinary mixed estimate now gives the global form inequality in (21), with coefficient at least \(3/4\) because \(64\|Y\|^2/g\le2^{-88}\). Min--max improves the final weak eigenvalues to \(2\varepsilon\). This global inequality is proved only after establishing the full cross gap and true normality; it is not substituted for the earlier restricted argument.

The block-diagonal space with scalar large block contains all weak directions and has dimension \(k^2\), yielding \(k\ge\lceil\sqrt\ell\rceil\). Its spectrum consists of the relative zero and the small-child traceless spectrum, so precisely \(\ell-1\) child eigenvalues lie below \(g/2\), including multiplicity and zeros. For \(\ell=1\), this count is zero, and a rank-one child has an empty traceless space. No nonexistent next child eigenvalue is used. The large block is irreducible and has no cross intertwiner, giving \(\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C\). The full traceless kernel has dimension \(\dim_{\mathbb C}\operatorname{Comm}(D)\le\ell\), exactly as stated in (22).

## Radius in terms of actual rank

The relative scalar in (23) is traceless and has Hilbert--Schmidt norm one, with squared block-value gap \(N/[k(N-k)]\). Since it commutes with every \(B_J\), expansion of \(\mathcal I_Xt_0\) leaves only \(\mathcal I_Yt_0\) and the mixed sum \(\sum_J[B_J,[Y_J,t_0]]\). Jacobi and true orbit normality make that sum zero. Because \(Y\) is entirely cross-block, the resulting energy is exactly \(E_0=N\rho^2/[k(N-k)]\).

The spectral split in (24) is the original split of \(X\). Its low contribution is at most \(\varepsilon\), while each complementary eigenvalue \(\lambda\ge g\) obeys \(\lambda\le\lambda^2/g\). Hence \(E_0\le\varepsilon+\|\mathcal I_Xt_0\|^2/g\). Positivity and \(\|\mathcal I_Y\|\le4\rho^2\) give \(\|\mathcal I_Yt_0\|^2\le4\rho^2E_0\), so absorption is valid when \(\rho^2<g/4\). At \(\rho^2\le g/8\), it yields \(E_0\le2\varepsilon\) and exactly the bound in (25).

The constructed endpoint satisfies \(\rho^2/g\le2^{-94}\), so this estimate applies to that same endpoint and proves the minimum of the two displacement bounds in (3). Its constant depends on the actual small rank and is independent of the weak dimension. The proof uses neither concentration at this final step nor a claim that the grouped competitor was already normal.

## Rank corollary

For (26), the original strong gap gives \(\zeta^2\le E_0/g\le2\varepsilon/g<1\). Orthogonality of the original low and high projections gives \(\|P_{S_X}t_0\|_{\rm HS}=\sqrt{1-\zeta^2}\). Homogeneous concentration applies to this nonzero projection, while the operator-norm triangle inequality gives \(\|P_{S_X}t_0\|_{\rm op}\le\|t_0\|_{\rm op}+\zeta\). Rearranging, and using that \(\sqrt{1-s^2}/\sqrt K-s\) decreases for \(0\le s<1\), yields exactly the second-line lower bound for \(\|t_0\|_{\rm op}\).

Since \(\varepsilon/g\le\eta\le2^{-100}\), that lower bound's numerator is at least \(1-2^{-99}-2^{-49}>3/4>1/\sqrt2\). The previously proved \(k\le N/4\) identifies the larger block value of the relative scalar, so \(\|t_0\|_{\rm op}^2=(N-k)/(Nk)\le1/k\). Hence \(k<2K\), and the earlier dimension bound \(\ell\le k^2\) gives \(\ell<4K^2\). The proof includes \(\varepsilon=0\).

This is a corollary at the already constructed endpoint. It retains the original \(N\) and \(\eta\) hypotheses and does not replace the induction constants or their role in obtaining that endpoint. Removing exactly the added corollary from the freshly read source, before its provenance count is updated, recovers the previously accepted 25-display source hash **1fb6cdf96121eab33bf5f1ef8afa0152e8256946918b4c1b8fb8119fde7f903a**, confirming that the original hypotheses, displays (1)–(25), and their proofs are unchanged.

## Scope and verification record

The proof establishes geometric existence, attained true normality, the stated strong spectral thresholds, confinement of all weak directions to the small sector and relative scalar, and the actual-rank radius bound. It does not classify the small algebra for arbitrary \(\ell\), establish uniqueness or smooth endpoint selection, or construct a canonical tube. The relation to continuation 36 correctly distinguishes the present hypotheses and coarse rank constant \(B_4=340\) from that source's additional exact-commutant refinement.

The zero-energy case is included throughout. The proof retains crossings, zero child eigenvalues, and noncommutative multiplicities. It supplies no charge-transfer isometry, heat comparison, Gibbs-region estimate, control of the remaining weak-dimension complement, or conclusion about the leading rank defect and prescribed physical limits.

A separate exact rational check verified the recurrences and inherited conditions through \(\ell=100\), all uniform gap, normality, and radius margins, and the strict margin in the rank corollary. The induction in (5), rather than this finite check, establishes the constant bounds for every \(\ell\). The accepted source has all 26 sequential equation tags, balanced math delimiters, existing local reference targets, and no control-character or trailing-whitespace defect. These checks supplement the complete mathematical audit above.
