# Balanced fast character review

The complete [balanced fast character source](balanced-fast-character.md), all seventeen equations, and the reference representation in the [Gauss heat theorem](two-block-gauss-heat.md) were independently read and checked. The proof gives an exact finite-rank expression and a sharp stable-rank bound for the complete reference fast singlet trace.

**Verdict: passed.** For \(q<1/16\),

\[
\frac{w_\lambda(q)}{\dim V_\lambda}\le w_0(q)
\le\prod_{\substack{k\ge1\\k\ {\rm odd}}}(1-256q^{2k})^{-1},
\]

uniformly in both block ranks. The stable supremum equals this product, and is infinite for \(1/16\le q<1\). These statements concern the balanced reference Fock representation and do not remove the internal charged trace sum.

## Balanced representation and group

Each orientation contains eight bosonic and eight fermionic copies of \(W\). Passing to the opposite orientation takes the dual representation while preserving nonnegative degree. The reference vacuum is residual-trivial, so no extra determinant character enters the character formula.

The residual subgroup \(H=S(U(n_1)\times U(n_2))\) and the full product unitary group have the same image on \(W\). A common scalar phase changes the product determinant by its \(N\)th power and leaves \(UZV^{-1}\) unchanged. Normalized Haar measures therefore push forward to the same measure on that image.

The determinant ratio in (3) has logarithm

\[
8\operatorname{Tr}\log(1+qT)-8\operatorname{Tr}\log(1-qT)
=16\sum_{k\ {\rm odd}}\frac{q^k}{k}\operatorname{Tr}T^k.
\]

The full balanced character is the modulus square of this one-orientation character. Absolute convergence holds at each finite rank for \(q<1\). Haar projection followed by \(|\chi_\lambda|\le\dim V_\lambda\) proves (4), including complex or centrally charged representation types.

This character domination is an analytic inequality, not a coefficientwise one for arbitrary charged types. A charged type can occur in an odd degree, whereas the singlet series has only even degrees. The source correctly reserves the coefficientwise statement for \(w_0\le G\).

## Finite-degree coefficient

The super-permutation action on \((\mathbb C^{8|8})^{\otimes j}\) is an ordinary unitary representation of the symmetric group. A length-\(k\) cycle has ordinary trace \(8+(-1)^{k-1}8\): odd cycles contribute sixteen, even cycles contribute zero. Its character inner product with \(V_\lambda\otimes V_\mu\) gives exactly (5)–(6). In particular, the coefficients \(c_{\lambda\mu}^{(j)}\) are nonnegative integers.

Schur–Weyl decomposition of the two color tensor factors yields (7), with no dependence of the coefficients on the block ranks. The ranks only impose partition-length cutoffs.

Relative central neutrality forces the positive and negative orientation degrees to agree. At fixed degree, distinct pairs of partition labels remain inequivalent upon restriction to \(H\). A determinant character trivial on \(H\) would shift the two degree sums by opposite multiples of \(n_1\) and \(n_2\); the prescribed equal degrees force the shift to vanish. Equivalently, integration over the full product unitary group is justified by the common representation image. This proves the squared-multiplicity formula (8).

## Stable bound and sharpness

Expanding the square of (5) and applying symmetric-group column orthogonality twice gives

\[
\sum_{\lambda,\mu\vdash j}(c_{\lambda\mu}^{(j)})^2
=\sum_{\nu\vdash j,\ {\rm odd\ parts}}256^{\ell(\nu)}.
\]

Both factors \(z_\nu\) cancel the two denominators in the square; there is no residual factorial. Removing the finite-rank length restrictions therefore gives the stated nonnegative coefficientwise majorant.

The generating series for a multiplicity \(m\) of an odd part \(k\) is \(\sum_{m\ge0}(256q^{2k})^m\). Multiplying these series proves the product in (10). Its convergence threshold is set by the part \(k=1\), namely \(q<1/16\).

When both ranks are at least \(j\), the degree-\(2j\) coefficient has no cutoffs and equals the stable coefficient. Coefficients increase with either rank because (8) adds only nonnegative squares. Monotone convergence proves the exact supremum below the threshold. At or above the threshold, the partitions \(1^j\) alone produce divergent partial sums, so the rank-uniform supremum is infinite even though each fixed-rank trace remains finite.

The coefficients \(1,256,65536,16777472\) at degrees \(0,2,4,6\) pass direct expansion. In particular, the degree-two invariant multiplicity \(256\) agrees with the separate physical Gauss-source calculation.

For (12), expanding \(-\log(1-x)\) and summing odd part sizes yields the displayed logarithmic series. Replacing \(1/\ell\) by one and \(1-q^{4\ell}\) below by \(1-q^4\) gives the claimed elementary upper bound.

## Charged consequence and limitation

Splitting \(e^{-sj}\) at \(\alpha s\), using \(j\ge p_\lambda\), and applying the new positive-character estimate gives (13). Combining it with the already proved full-fast inverse-dimension estimate gives the minimum in (14). The condition \(\alpha s>\log16\) is needed for the uniform factor.

The representation dimension is in the numerator of the new estimate and in the denominator of the earlier one. The source correctly keeps the two distinct. In particular, an internal bound \(Z_\lambda/\dim V_\lambda\le C Z_0\) leads to a dimension-weighted sum of fast multiplicities, not to the fast singlet factor alone.

## Neutral inverse-dimension sum

The additional count must restrict to relative-central-neutral types whose two semisimple highest weights are in the block root lattices. This includes actual internal types and neutral fast types. Relative central neutrality is necessary: an independent central character cannot be counted by the two semisimple partition labels. This qualification was made explicit during the final audit.

A dominant integral weight with zero coordinate sum is determined, at fixed rank, by its positive and negative partitions and intervening zeros. There are at most \(P(h)^2\) such weights with positive sum \(h\). The two-block degree estimate gives \(p_\lambda\ge2\max(h_1,h_2)\), proving (15) on the specified neutral set.

The inequalities in (16) follow from \(2\max(a,b)\ge a+b\) and from bounding a nonnegative diagonal sum by the full product sum:

\[
\sum_aP(a)^2e^{-ta}
\le\left(\sum_aP(a)e^{-ta/2}\right)^2.
\]

Euler's partition product then gives the fourth power in (16). This is finite for every \(t>0\). Applying (13), dividing by the representation dimension, and summing proves (17).

An admissible split parameter exists precisely when \(s>\log16\). At and below that threshold, the trivial-type term alone has unbounded rank supremum by (11). Thus the uniform summability threshold is sharp. The resulting dimension-normalized sum is distinct from the actual Gauss sum paired with \(Z_\lambda\), as the source states.

All proof ingredients are finite-degree representation identities and compact-group orthogonality. No interacting BFSS path or twisted-kernel positivity is invoked. Local links, equation tags, math delimiters, whitespace, and raw control bytes were checked.
