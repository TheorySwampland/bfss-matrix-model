# Full-source review of uniform weak-space coarse rounding

## Verdict

Accepted. Lacia freshly read every paragraph, all 30 numbered displays, and every unnumbered formula in [uniform-weak-coarse-rounding38.md](uniform-weak-coarse-rounding38.md). The accepted source has SHA256 **42b505876f32c0b90aaa2af20153bad415cb6c9de4f7ced57387321165bc7963**. No mathematical correction is required. The final provenance-only replacement was freshly read and independently reversed to recover the fully read source hash **83ddf1e7dd689c5c757388907ca8783344310918d6aaa201323f1c202168bcd4**, confirming that all mathematical content and other prose are unchanged.

The complete entry, prescribed problem, and frozen [fixed-dimension source](fixed-weak-coarse-rounding37.md), including its 26 displays, were freshly read. The operative [dimension-independent first-cut estimates](four-weak-small-sector-rounding36.md#initial-two-block-cut), [rectangular square-root estimate](four-weak-small-sector-rounding36.md#rectangular-square-root-estimate), and [final coarse normality estimate](fixed-weak-coarse-rounding37.md#final-weak-spectrum) were checked. The proof imports only those geometric ingredients, without the earlier exponential size conditions or any heat conclusion.

The reviewer checked the complete reset mechanism before assembly and then audited this complete source. This records verification of shared development, not a claim of blind independent discovery.

## Fixed flag and crude perturbation

For any prescribed positive block ranks, orthogonal block projection is the best coefficient tuple at a fixed flag. Compactness of the flag space gives the minimum over orientations. The projection preserves total trace and makes the residual off-diagonal in the complete flag. Simultaneous unitary variation gives exactly \(\sum_J[B_J,Y_J]=0\). Subsequent minimizations are all against the original \(X\), so both normality and the original spectral hypotheses remain available at every stage.

At squared distance at most \(516K\varepsilon\), the perturbation estimate in (5) has positive differences before squaring. The numerical coefficient is correct: \(2\sqrt{516}<46\), and \(K\ge1\) gives the upper coefficient \(47^2=2209\). The stated smallness makes the resulting weak-eigenvalue bound less than \(g/16\), while the next eigenvalue remains above \(g/2\). Consequently precisely \(\ell\) eigenvalues lie below \(G=\lambda_{\ell+1}(\mathcal I_B)\), including multiplicities and zeros.

## Kernel rank and radius reset

For a kernel vector of \(\mathcal I_B\), the commutator with \(X\) is the commutator with the residual. Its strong projection in the original \(X\) spectral splitting has norm at most \(a\|z\|_{\rm op}\), with \(a=2\rho/\sqrt g\). Homogeneous concentration bounds the low projection by \(\sqrt K(1+a)\|z\|_{\rm op}\). Orthogonality of the two projections yields (6), including its squared coefficient. Applied to a relative scalar for \(0<k\le N/2\), this proves \(k\le K(1+a)^2+a^2\le13K/8<2K\) whenever the crude radius in (5) holds. No normality or gap of \(B\) is used here.

For the normal flag tuple, expansion of \(\mathcal I_Xz\) for a unit commutant vector leaves \(\mathcal I_Yz\) and the mixed sum in (8). Jacobi and orbit normality annihilate that sum. The original spectral gap gives the global operator inequality \(\mathcal I_X\le\varepsilon I+\mathcal I_X^2/g\). Positivity and \(\|\mathcal I_Y\|\le4\rho^2\) then give \(E_z\le\varepsilon+4\rho^2E_z/g\). Absorption at \(\rho^2\le g/8\) gives (9).

The small-block relative scalar in (10) is traceless and has Hilbert--Schmidt norm one. Its squared block-value gap is \(N/[p_i(N-p_i)]\); only residual entries incident to that block contribute to its energy. This proves the exact formula for \(w_i\). Summing over designated small blocks counts each small-to-large pair once and each small-to-small pair twice. Every off-diagonal residual entry has a small endpoint, so \(\rho^2\le\sum_iw_i\le2k\varepsilon\). This estimate is uniform in the number of flag blocks.

The order is essential and correct: the crude distance first gives \(k<2K\) by the kernel argument, then the normal relative-scalar argument restores \(\rho^2\le4K\varepsilon\). The initial one-block case has zero residual and needs no rank-zero relative scalar. All radius inequalities remain non-strict when \(\varepsilon=0\).

## Multiblock mixed term and transfer

The complete expansion (13) retains the additional mixed self-term \(2\mathfrak n(c)\). For more than two blocks, \(L_Yc\) can have an off-diagonal component, so this term cannot be discarded by block parity. Similarly, the proof keeps \(\mathcal E_Y(d+c)\) intact because \(L_Yd\) and \(L_Yc\) need not be orthogonal. The equality of the two \(d\)-to-\(c\) mixed sums follows from \(\sum_J\operatorname{ad}_{B_J}\operatorname{ad}_{Y_J}=\sum_J\operatorname{ad}_{Y_J}\operatorname{ad}_{B_J}\), a consequence of orbit normality and Jacobi.

On the strong off-diagonal space, \(\|c\|\le\sqrt{\mathcal E_B(c)/G}\). Thus the first mixed contribution costs at most \(64\rho^2\mathcal E_B(d)/G+\mathcal E_B(c)/4\), while the extra self-term costs at most \(4\rho\mathcal E_B(c)/\sqrt G\). These are exactly the constants in (14). The normalized radius gives \(\rho^2/G\le8\eta\), so the remaining coefficients are at least \(3/4\) and \(1/2\).

The intersection of the original weak space with the complement of the off-diagonal low space has dimension at least \(a=\ell-b\). Every strong eigenvalue of the lower form in (14) is at least \(G/2>\varepsilon\). Restricted min--max therefore bounds every diagonal low eigenvalue by \(4\varepsilon/3\), proving (15). An empty diagonal low space is explicitly treated as an empty assertion. No sharp bound on the off-diagonal low eigenvalues is claimed or needed.

For a unit diagonal low vector, the vector-specific estimate \(\|L_Yv\|\le2\rho\|v\|_{\rm op}\), the original gap, and homogeneous concentration give (16). Here \(2\rho/\sqrt g\le4\sqrt\eta\), yielding the denominator \(1+8\sqrt\eta\). The stated smallness gives a strict lower bound \(1/(2\sqrt K)\). This transfer is repeated directly from the original \(X\); no concentration or gap loss is multiplied across refinements.

## Child cut and restored invariant

The two-block primitive (17) requires only its own next eigenvalue and concentration hypotheses. Cubic stationarity works on the entire low sphere for arbitrary dimension. The total two-root assignment error and rank-adapted mean-gap estimate give the stated displacement. Nearest two-block minimization and the kernel estimate give the rank allowance. No fixed-dimension coarse theorem, commutant classification, or size condition involving an exponential in the child weak dimension is being applied.

At every normalized stage, the large child has rank \(q\ge126K\). If all its traceless directions were below \(G\), a traceless diagonal unit vector with operator norm at most \(1/\sqrt{q-1}\) would belong to that low space. Such a vector exists in both parities of \(q\), using one zero entry when \(q\) is odd. Since \(q-1>4K\), it contradicts the concentration in (19). Thus the next child eigenvalue exists; no index outside the child color space is used.

The parameters \(K_0=4K\), \(\varepsilon_0=2\varepsilon\), and \(g_0=G\) satisfy \(K_0\varepsilon_0/g_0\le16\eta\le2^{-116}<2^{-100}\), so the imported primitive applies with its original hypotheses. Subtracting and restoring child scalar centers preserves the displacement and internal inertia. The child cut costs at most \(512K\varepsilon\) and peels rank at most \(16K\).

The child correction lies in the old large diagonal block and is orthogonal to the old complete-flag residual. Consequently the trial squared distance is at most \((4+512)K\varepsilon=516K\varepsilon\). Its new small union rank is less than \(18K<N/4\). Minimization over the new fixed ranks preserves this rank and improves the distance, while restoring complete-flag normality. The kernel bound is therefore applicable before the radius reset, producing exactly (22). Even if the minimizing flag changes orientation completely, these arguments use only its ranks, distance, and true normality.

## Initialization and termination

The initialization \(s=0\), \(B=X\), \(k=0\) satisfies the invariant with zero distance. Its large-child weak count is \(r=\ell>0\), since the original spectral cluster is separated. Thus the final small sector is nonempty.

At a stage with \(s\) small blocks, the block-scalar commutant supplies \(s\) independent traceless central zeros. The large-child traceless low space is orthogonal to them. The full inertia has exactly \(\ell\) eigenvalues below \(G\), so \(s+r\le\ell\). Each refinement adds one nonempty flag block and preserves the invariant, hence the process stops with \(r=0\) after at most \(\ell\) refinements. This argument does not require the child weak count to decrease after an arbitrary new flag minimization. Central count, rather than monotonicity of that child count, proves termination.

## Large cross gap and coarse endpoint

At termination the large child has traceless gap \(H\ge G>g/2\). In (24), the Hermitian dilation and scalar absolute-value contraction give \(2\nu_T\ge H(1-p_i/Q)\), without a rank factor on the energy. The rank ratio satisfies \(p_i/Q<1/63<1/3\), so every small-to-large cross eigenvalue exceeds \(H/3>g/6\). The Hermitian realification preserves its Rayleigh quotient; its squared norm and energy both acquire the same factor two.

Each such pair is an invariant summand of the full inertia. Since \(\lambda_\ell(B_{\rm f})\le25K\varepsilon<g/6\), none of these cross eigenvalues can belong to the weak cluster. Every one is therefore at least \(\lambda_{\ell+1}(B_{\rm f})\). Together with the already strong large child, this proves the entire coarse gap assertion (25), including arbitrary internal weak structure of the grouped small sector.

Regrouping alone can leave residual entries inside the small sector. The separate constrained minimization (26) is therefore necessary for the claimed coarse cross-block residual. Its feasible set is nonempty, closed, and compact in the projector variable, and a bounded minimizing sequence suffices for attainment. The distance remains at most \(4K\varepsilon\). Spectral perturbation puts the \(\ell\)-th eigenvalue below \(h=g/16\) and the next above \(g/2\); every constrained eigenvalue must then lie at or above the latter full threshold. Both gap constraints are strictly inactive.

Trace-preserving block-diagonal coefficient variations and flag conjugations give (28). Any residual scalar left by restricting coefficient variations to total trace zero vanishes because \(X\) and \(B\) are traceless. Thus the residual is entirely coarse cross-block and orbit normal. At two blocks the extra mixed self-term is zero, so the ordinary normality estimate gives the global form comparison in (29), with \(64\|Y\|^2/g\le256\eta<1/2\). Min--max yields \(\lambda_\ell(B)\le2\varepsilon\).

The coarse relative scalar now sees the entire residual. Equations (8)–(9) therefore give the sharp radius \(\|Y\|^2\le2kQ\varepsilon/N\). The actual rank \(k<2K\) is fixed throughout this last minimization. The space of block-diagonal color vectors with scalar large block has dimension \(k^2\) and contains all weak directions, proving \(\ell\le k^2<4K^2\). Its relative zero leaves exactly \(\ell-1\) small-child traceless eigenvalues below \(g/2\). Irreducibility of the large child and the positive cross gap give the stated commutant decomposition and dimension bound. Rank-one small blocks and exhausted child color spaces cause no undefined next-eigenvalue assertion at the conclusion.

## Scope and verification record

The final constants and sufficient hypotheses are independent of \(\ell\), although termination is proved after at most \(\ell\) refinements. The proof includes \(\varepsilon=0\), internal crossings, zero child eigenvalues, and noncommutative small-sector multiplicities. It establishes geometric existence, strong gaps, true coarse normality, the sharp radius, and the rank and weak-dimension bounds. It does not give an exact small-commutant classification, uniqueness, smooth selection, a canonical tube, charge transfer, a heat comparison, actual Gibbs-region weight, or any prescribed physical limiting conclusion.

An exact rational check verified all explicit constants and margins: crude and normalized spectral perturbation, both multiblock mixed-term coefficients, weighted concentration, child primitive hypotheses, trial rank, rank-before-radius bootstrap, absorption, final rectangular exclusion, and the coarse endpoint. The accepted source has all 30 sequential equation tags, balanced math delimiters, existing local reference targets, and no control-character or trailing-whitespace defect. These checks supplement the complete mathematical audit above.
