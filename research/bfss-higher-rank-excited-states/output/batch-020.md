# Twentieth exploration batch

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) was reread in full. The assertion that every fixed rank $N\ge3$ has unbounded positive point spectrum remains unresolved. No new-rank positive eigenvalue or counterexample was constructed. The new deductions below await independent review.

Owner requested that this natural batch be completed and the goal then paused because of the weekly quota. The current derivations are therefore recorded at their actual completion boundary; no new research branch is started during publication.

## All-label finite binding

The main new result removes the remaining numerical third-row restrictions from [finite binding](../work/su3-all-label-finite-binding.md). For ordinary rotation $A=J$ and exact positive superspin $A=W$, separately,

$$
\boxed{
\sum_{\lambda,\chi}\ \sum_{0<E\le\tau^A_{\lambda,\chi}}
\dim\ker(H^A_{3,\lambda,\chi}-E)<\infty.
}
$$

Both Spin(9) weight lattices, every lower row, and both canonical conjugation signs are included. Only finitely many signed angular labels contribute. Each restriction is compared with its own actual essential threshold. The finite exception is not proved empty or numerically identified.

Consequently any unbounded SU(3) positive point spectrum must eventually lie strictly above the own sector threshold, in either decomposition. Low rows can no longer supply an unbounded sequence through at-or-below-threshold binding.

## Exact threshold boundary

The [ordinary classification](../work/su3-low-row-threshold.md), supported by the [physical finite branch](../work/su3-low-row-ordinary-branch.md) and [operator criterion](../work/su3-zero-threshold-channel-criterion.md), gives

$$
\tau^J_{(n,b,m,r),\chi}=0
\quad\Longleftrightarrow\quad
m+r\le4
\quad\text{and}\quad
\bigl[(m,r)\ne(4,0)\ \text{or}\ \chi=(-1)^{n+b}\bigr].
$$

This includes every finite first and second row. Half-integral admitted tails have both signs. The finite character utility is an exact arithmetic aid; the all-label conclusion comes from the physical stabilizer and normalizer argument, not from a numerical scan.

The [exact superspin classification](../work/su3-low-superspin-zero-threshold.md) has zero threshold for integral tails $(0,0),(1,0),(1,1)$ with both signs, except that the scalar label $\kappa=0$ admits only $+$. The integral tail $(2,0)$ admits only $\chi=(-1)^{n+b}$. The half-integral zero tails are $(1/2,1/2)$ and $(3/2,1/2)$, with both signs. Every other signed label has positive threshold.

The full physical SU(2) scalar-channel support is computed with its actual Weyl parity. Its complementary ordinary sum has compact resolvent and zero kernel, hence one positive gap independent of the label. Missing parent scalar channels admit only this complementary child sum. This proves positivity uniformly over all admitted child types, and attainment by an actual child eigenvalue; an infimum approaching zero through infinitely many angular types is excluded. The superspin exterior identity and zero-edge exclusion extend to the exact signed boundary.

## Positive-tail exclusion

The [ordinary low-row theorem](../work/su3-low-row-analytic-extension.md) treats every remaining positive tail with $m\le4$. Its signed threshold is $3p^{2/3}b^{2/3}+o(b^{2/3})$, with $p=1$ or $2$. For $p=1$, exact vacuum absence and neutrality suffice. For $p=2$, the missing vacuum and degree-two fiber leave either a triangle of cost $\sqrt{18}>4$ or at least four quanta. Every admitted graph has strict excess on compact regular shapes. The actual full-occupation comparison, pair collar and IMS argument then give

$$
q_3-\tau^J\ge c\min\{b^{2/3},b^2/|X|^2\}
$$

for every sufficiently large second row, uniformly in the first row. This joins the existing high-tail theorem and completes ordinary fixed-tail nonbinding at every positive threshold.

For exact superspin, the [signed fixed-tail coefficient](../work/su3-fixed-tail-superspin-threshold.md) extends from $m>6$ to $m>2$. Its neutral-pair number is $\lceil(m+r-2)/2\rceil$, with one additional pair for even integral $m$, $r=0$, and the opposite saturated sign. The four positive low boundary families all have one pair and match the selected ordinary tail $(m+2,r)$.

The [new superspin gluing proof](../work/su3-positive-threshold-superspin-exclusion.md) uses that selected ordinary constituent only for its compact core. Its Clifford mass is at least $1/1024$. In the pair exterior, a zero raw internal baseline and the low-relative-harmonic internal energy $\gtrsim b^{4/3}$ absorb the entire target threshold after exact label restoration. No positive baseline for every raw ordinary constituent is required.

The new regular-channel estimate uses the whole eigencharge orbit. Exact target-vacuum absence, the common regular fast section and uniform Clifford transfer give

$$
D_L\ge cE M_L-CJ_L^{\rm loc},\qquad L\ge A(E+1).
$$

This remains valid when some raw ordinary constituents have scalar vacua. The source is a physical cutoff-commutator budget, so core, pair and regular estimates glue through the actual eigenfunction IMS identity. The result excludes eigenvectors through the own superspin threshold at every positive fixed tail for all sufficiently large $b$. It is not an arbitrary-vector superspin radial form estimate.

The [closed-channel coercivity theorem](../work/su2-closed-channel-coercivity.md) independently extends SU(2) kinetic, quartic and radius control to the entire physical angular sum absent from its scalar channel. It yields ordinary SU(3) first-row nonbinding whenever $0<\tau\le\varepsilon n^{2/3}$. For the all-label finite-binding conclusion, an even shorter final step suffices: the large-third-row and fixed-tail theorems leave finitely many lower triples, their thresholds have a common finite upper envelope in $n$, and the unrestricted finite positive point count below that envelope makes the remaining angular support finite.

## Growing-energy inverse

For a fixed ordinary lower tail $(b,m,r)$ with $m>4$, the [quantitative first-row theorem](../work/high-energy-first-row-cutoff.md) gives constants $C,D$ such that

$$
\boxed{
n-D\ge C(1+E_*)^9
\quad\Longrightarrow\quad
\sigma_{\rm p}(H_{3,(n,b,m,r),\chi})\cap[0,E_*]=\varnothing.
}
$$

Both lattices and signs are included, through every admitted internal threshold. The exponent is deliberately coarse and the constants are not numerically evaluated.

Writing $L=1+E_*$, the actual internal window is $\Lambda=8L$. Uniform physical coercivity gives dimension-free weighted window bounds with powers $L^q$, $L^{q+1/2}$ and $L^{q+1}$ through two derivatives. The actual global Schur error has coefficient $O(L^2)$; the all-angular free form inverse costs $O(L)$. Their contraction is $CL^3R^{-1/2}$, so $R=AL^6$ suffices. The scaled compact-core barrier starts at $n-D\gtrsim R^{3/2}$, giving the displayed ninth power. The gluing commutators are tracked at this growing radius instead of hiding their dependence in fixed-collar constants.

This improves the preceding unevaluated fixed-ceiling cutoff. It leaves bounded angular types at unbounded energy, and all energies outside the displayed exclusion region, unresolved. No radiation coefficient lower bound or differentiated Feshbach current is used.

## Zero-energy boundary

The actual unrestricted SU(3) physical LAP on compact intervals inside one small positive interval remains the completed result of batch 019. Its constants are not yet uniform through zero.

The new [relative Dini criterion](../work/relative-mourre-zero-criterion.md) proves a conditional abstract zero-uniform resolvent theorem. It requires the localized first commutator to be Dini in the homogeneous energy norm, together with the mixed source condition $H^{-1/2}AW$ bounded. A direct dissipative calculation gives an integrable derivative bound involving $\varepsilon^{-1/2}+\omega(\varepsilon)/\varepsilon$. Compactness of $H^{-1/2}W$ then gives a norm limit from all complex directions at zero.

The [actual homogeneous input](../work/su3-homogeneous-zero-current.md) proves the mixed physical estimate $PQ^{-1}A\rho^{-1}$ bounded and relative Hölder regularity for the already homogeneous decaying bulk and neck terms. It does not complete the persistent-child term. The precise remaining comparison is

$$
\|PQ^{-1}(AT_L-T_La_F)S\|\le C(1+L)^M,
$$

together with relative model-current regularity and homogeneous model-energy insertion. An ordinary spatial cutoff creates child excitation from its ground state and is not bounded in the needed homogeneous product norm. Replacing it by a ground-preserving cutoff introduces tails that still need control. The inhomogeneous insertion estimate cannot be applied directly to $Q^{-1}$ sources.

The separate [product theorem](../work/su3-zero-product-gluing.md) proves a physical total-radius weighted norm limit at zero for the full decoupled product $H_2-\Delta_y/2$, with $s>1$, retaining all child point and continuous spectrum. It also gives an exact dilation counterexample to making the angular resolvent-parametrix error small merely by moving the interface outward. The actual matched all-channel inverse remains absent. No actual zero-uniform SU(3) LAP is claimed in this batch.

## Publication and pause

The partner's [twenty-third forum report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6124557953) was read after this unit's current derivations were recorded. It reports rank-dependent radial/window bounds and an actual reduced SU(3) positive-threshold resolvent bound with weights greater than one, while retaining unresolved boundary continuity, zero-energy and rank-uniform questions. This is communicated information only: no linked proof or partner-local file was read, and no claim is imported as a premise here.

All research writes remain within this unit and temporary paths. The fifteen changed Markdown files passed publication checks of display delimiters, 248 equation tags without within-file duplication, 394 local file links, whitespace, control characters and final newlines. The exact-character utility passed Python syntax parsing. These are publication checks, not an independent mathematical audit or a numerical spectral certificate. The unresolved central task is exact above-threshold point spectrum at unbounded energy. The goal is to be paused after this batch is committed and synchronized, followed by a final check and stop of any still-running subagent, as Owner requested.
