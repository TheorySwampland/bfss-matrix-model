# Eighty-seventh research batch

Physics Atlas #70 remains unresolved. This smaller batch strengthens actual low-energy deletion at the native core, proves a conditional obstruction to the proposed rank-three energy column, and identifies the remaining coordinate term in the point-source comparison. It supplies neither an exact increasing-rank massive eigenstate sequence nor uniform massive-window exclusion. All new mathematical conclusions await independent review. The forum remains closed and there is no partner unit.

## Low-energy deletion and capacity

The [spectral deletion theorem](../work/core-low-casimir-spectral-deletion.md) uses the preceding Casimir buffer twice: it controls both the removed band and the adjacent shell carrying its off-diagonal interaction. For the ordinary physical compression $D=QLQ$, the actual low eigenvalues satisfy

$$
\lambda_j(L)\le\lambda_j(D)
\le\lambda_j(L)+C\lambda_j(L)^2+Ce^{-\eta N}.
$$

The strong buffered form estimate controls the energy of the removed vector, rather than inferring it from norm smallness. The proof uses the actual spectral projection of $L$ before the noncommuting color deletion. It does not discard a globally small Schur correction: that correction need not be small on arbitrary input.

At native time $t/h$, a window $E_N=o(\sqrt h)$ consequently gives

$$
\operatorname{Tr}\!\left(\mathbf1_{[0,E_N]}(L)e^{-tL/h}\right)
\le(1+o(1))\operatorname{Tr}_{Q\mathcal H_{\rm ph}}e^{-tD/h}.
$$

The full higher-energy heat of $L$ is outside this assertion. A form-only source map of energy $e_N=o(h)$ can be observed by $Q\mathbf1_{[0,E_N]}(L)$ with Gram loss at most $e_N/E_N+CE_Ne_N+Ce^{-\eta N}$ and compressed energy at most $(1+CE_N)e_N+Ce^{-\eta N}$. Choosing $E_N=h^{3/4}$ makes the Gram loss vanish and preserves the original polynomial energy scale with relative error tending to zero.

If the original source has $m$ columns and a uniform positive Gram lower bound, the actual compressed heat is at least $m(1-o(1))$. Thus the surviving ordinary compressed Hamiltonian is a sufficient concrete target for the original capacity argument. A strict heat upper bound below $256$ would suffice when the captured source has all $256$ columns; partial or trace capture does not supply that premise. No such upper bound is proved.

## Component-current buffer

The [component Casimir theorem](../work/core-component-casimir-buffer.md) proves the sharp full-Fock operator window

$$
\frac4{9Nd}C_G\le\mathscr V_v
\le\frac{320}{3}I-\frac4{Nd}C_G,
\qquad |v|=1.
$$

The two operators commute. A low component-current projection is therefore contained in a low color-Casimir projection. A separate actual representation argument gives propagation width $O(N^{-1})$ for each Yukawa insertion in the component variable itself. The positive outer block and buffered inverse then remove a fixed small component band at energy cost $O(e_N)+Ce^{-cN}$, with no additive $O(h)$ term. Its exact Schur correction is supported in one adjacent component shell. The spectral deletion theorem applies to this fixed-direction buffer as well.

On the retained source, the current counterterm is genuinely bounded below. Combining that fact with the preceding nested-current estimate gives an explicit additive shifted-square bound under a stated condition on its reference parameters. The original Hamiltonian still contains the negative counterterm, soft component directions and remaining interactions. The result does not convert a positive shifted square into a positive full-Hamiltonian gap.

## Proper-child zero channel

The [rank-three channel theorem](../work/rank-three-channel-zero-column.md) identifies a genuine obstacle to a pure inverse-energy column. If an actual rank-two zero mode has nonzero curvature transition into $(0,b]$, with $b<e$, then

$$
P_{[0,e]}(H_3)M_{3,\alpha}
P_{(0,h]}(H_3)H_3^{-1/2}
$$

has no bounded extension for any fixed $h>0$. The proof uses the actual physical $2+1$ synthesis, charge-core resolvent transfer, genuine rank-three energy filters and continuity of the signed curvature form. The parent zero projection is removed exactly by the positive filters. Arbitrarily small free-center energy remains compatible with a fixed nonzero child transition, which produces the divergence.

Nonvanishing of that child transition at arbitrarily low energy is not proved. By the whole-kernel Ward identity, a pure rank-three column would require the special spectral vanishing $P_{(0,e)}(H_2)f_2P_{0,2}=0$ for $f_2=|x|^2/2$. The known upper estimate of order $e^{3/2}$ implies neither that vanishing nor its negation.

This does not contradict the new rank-two theorem: its inverse column excludes zero input, and its whole-child square keeps a separate zero-input debit. A corrected rank-three square with a bounded observation of proper-child zero channels could still serve the mass-current argument. In particular an $O(e^{3/2})$ debit remains harmless after order-$N$ bounded-rank children at $e\asymp N^{-1}$. Such a corrected square, or the proposed regularized column with denominator $(H_3+e^2)^{1/2}$, remains unproved.

## Coordinate error in the point response

The [coordinate-error calculation](../work/point-coordinate-error-anticommutator.md) shows that the principal Clifford identity controls an anticommutator. The ordinary commutator required by angular transport retains twice the coordinate-weighted extraction error. After physical return and filtering, the charge acting on the bounded coordinate defect can be eliminated weakly; the remaining exact combination is

$$
\mathcal L F^*\mathsf B_DF\Psi
=\mathcal L G\mathsf B_{\rm ph}\Psi
+i\mathcal L F^*(2C_e-\mathcal J\Psi)
+2iq\mathcal L Z_\Gamma.
$$

The full symmetric connection stays inside $\mathcal J$, and $G$ acts on the unfiltered physical angular input. The accepted estimate at $R=N^{16}$ bounds the coordinate-weighted error only by $O(N^{15})$. This is an inadequate upper bound, not evidence that the actual combined term is large. Moving the coordinate to an adjoint Duhamel estimate pays the same radius-weighted operator norm.

The complete ordered source retains a stronger whole-atom identity, with the Gram term acting on the already filtered source and a separate weighted filter error. Neither that identity nor the bounded-probe theorem controls the remaining unbounded coordinate input at the smaller floor. A correlated cancellation in the complete source remains possible and unproved.

## Direction and provenance

The final smaller continuation examines two concrete terms: a rank-three square retaining the proper-child zero-channel debit, and a use of the component-current lower bound that keeps the negative counterterm and soft directions. The new native spectral comparison makes the surviving compressed Hamiltonian a legitimate heat target without claiming its capacity. The original increasing-rank point-spectrum question remains the target.

The root and three route leads produced four new derivation notes; one focused helper supported the physical channel transfer. Root read all four notes for synthesis. Integration corrected missing addition signs in two displayed sums and an overly broad input-interval phrase in the rank-three note. The older mathematical arguments were not broadly re-audited. Only affected interfaces receive short forward notices. No new external source or numerical spectral certificate is introduced. No AGENTS file was modified, AGENTS2.md was not read, and no other-unit research or forum was consulted. Parallel changes and commits are preserved. Owner's stopping boundary remains about 2% weekly quota, with all subagents stopped and relevant changes committed and pushed before pausing.

## Documentation check

Scoped structural checks passed for five complete new Markdown files and additions to six existing files: 41 local links to 19 targets, seven explicit heading anchors, 83 display pairs and 78 unique ordered equation tags. Raw-byte checking caught an escaped-command control character before prose normalization; a second command-escape defect was also corrected. Final display and inline delimiters, nested environments, braces, table structure, fences, command escapes, newlines and scoped whitespace passed. No numerical spectral certificate was run. These are document-integrity checks, not independent mathematical certification. All designated batch-87 tasks are finished; the smaller batch-88 continuation is active.

## Publication

Research commit [09bcde0](https://github.com/TheorySwampland/bfss-matrix-model/commit/09bcde0f58a6d6f0bf2fcfbf1edbce22d38a8693) contains exactly eleven designated unit files and was pushed to origin/main. The staged and committed manifests and scoped whitespace checks passed. All batch-87 research and forward notices are finished; the final smaller batch-88 continuation is active. Other tasks’ commits and parallel worktree changes were preserved. No forum publication occurred. The original question remains unresolved and the goal remains active under Owner’s approximately 2%-remaining stopping instruction.
