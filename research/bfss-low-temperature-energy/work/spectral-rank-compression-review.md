# Spectral rank compression review

This canonical note preserves the mathematics of the [frozen source](../msg/rank-pressure-review19.md); promotion changes its title, links, and provenance only.

Lacia independently read the full [entry](../ENTRY.md), [prescribed problem](../input/problem.md), [spectral rank compression](spectral-rank-compression.md), [prior variational route](planar-variational-route.md), and [prior spectral route](spectral-route.md). This audit checks the new spectral isometry, its counting consequence, the finite Gram certificate, and the source-target quantifiers. A separate [independent subreview](../msg/rank-pressure-localization-review19.md) checked the oscillator localization estimate and form-domain passage. No canonical result, status, journal, or commit was changed by this review.

**Verdict.** The mathematical chain from the established fixed-mass localization estimate to equations (7)–(9), (15)–(16), and the conditional convergence theorem is sound. No substantive flaw was found. The draft author corrected the three initially reported precision issues: the compressed count now uses a closed energy threshold, the uniform cutoff condition includes \(K\ge2\), and the Gram energy matrix is explicitly defined as a form compression. The theorem remains conditional on a physical synthesis map satisfying (17)–(18); no such map is supplied by the draft or by this audit.

## Spectral domain

Write \(\mathcal Q(H)=D(H^{1/2})\) on the exact singlet Hilbert space, with fixed \(m>0\). The established assumptions used here are \(H\ge0\), compact resolvent, and the lower oscillator form bound. Compact resolvent makes \(F_u\) finite rank. Its bounded spectral support also gives \(\operatorname{Ran}F_u\subset D(H)\), and for every \(v\) in that range,

\[
\langle v,Hv\rangle\le uN^2\|v\|^2.
\]

The oscillator form inequality therefore implies, for all such \(v\),

\[
q_Q(v)\le
\left[\frac{uN^2+32(N^2-1)/m^2}{c_m}
-\frac{9(N^2-1)}2\right]\|v\|^2
\le a_m(u)N^2\|v\|^2.
\]

This is a bound on the entire subspace, rather than merely on selected eigenvectors or a thermal average. It also supplies the required inclusion in \(\mathcal Q(Q)\). No operator-domain assertion for \(QF_u\) is needed.

Finite Hermite combinations with the finite fermion space lie in \(D(H)\). One direct justification uses smooth invariant radial cutoffs on the Hermite functions: Gaussian decay makes both the polynomial Hamiltonian and the cutoff derivative errors converge in graph norm, while the radial cutoff preserves gauge invariance. These vectors also lie in the domain of the added multiplication operator \(R^2\), so they belong to the regulated form-sum operator domain. Thus both \(f\) and \(h=g-1\) have finite range contained in \(D(H)\).

A precise extension of the localization identity avoids any need to identify the finite Hermite span as a form core. Since \(f,h\) are bounded self-adjoint finite-rank operators with ranges in \(D(H)\), the operators \(Hf,Hh\) are bounded, and \(fH,hH\) have bounded extensions given by their adjoints. Consequently

\[
\mathcal R=fHf+Hh+hH+hHh
\]

is a bounded self-adjoint finite-rank operator. Expanding the closed form on \(g v=v+h v\) proves

\[
q_H(fv)+q_H(gv)=q_H(v)+\langle v,\mathcal Rv\rangle,
\qquad v\in\mathcal Q(H).
\]

This proves both form-domain preservation and the localization identity where they are used in (7). In particular, \(gHg\ge0\) is a valid singlet form inequality. Positivity is used only after restriction to the physical singlet space; the ambient norm estimate for the remainder does not require ambient supersymmetric positivity.

## Uniform localization estimate

The estimate \(\|\mathcal R\|\le C_m/N\) is already contained in the prior variational proof before its Gibbs expectation is taken. It is legitimate to reuse it as an operator bound.

For completeness, set \(W=KN^2\) in this paragraph and write \(\Pi_j=\mathbf1_{\{j\}}(Q)\). The occupation blocks have the exact multiplier

\[
\Pi_j\mathcal R\Pi_\ell
=-\frac12\big[(f_j-f_\ell)^2+(g_j-g_\ell)^2\big]
\Pi_jH\Pi_\ell.
\]

The Hamiltonian has bandwidth four in total occupation. Nonzero remainder blocks have \(|j-\ell|\le4\), lie within \([W-4,2W+4]\), and have multipliers bounded by \(C/W^2\). There are nine diagonals. On any one diagonal, the source sectors and target sectors are separately orthogonal, so its norm is at most the maximum block norm; there is no factor proportional to the number of occupation sectors or their dimensions. The established compression estimate gives

\[
\|P_{2W+4}HP_{2W+4}\|
\le C_m\left[W+N^2+\frac{(W+N^2)^2}{N}\right]
\le C_m K^2N^3
\]

for \(K\ge2\), \(N\ge2\). Dividing by \(W^2=K^2N^4\) gives the claimed \(C_m/N\). The constant may depend on \(m\) and the fixed cutoff profile, but not on \(K,N,u\). No uniformity as \(m\downarrow0\) follows.

## Isometry and count

The inequality \(g^2\le Q/(KN^2)\) follows because \(g=0\) at occupation at most \(KN^2\), while \(g^2\le1\) above it. Therefore, on \(\operatorname{Ran}F_u\),

\[
B=I-F_ug^2F_u\ge(1-a_m(u)/K)I.
\]

For \(K>a_m(u)\), this makes \(B^{-1/2}\) well defined and bounded on the finite source space. Direct multiplication gives \(J^*J=I\) there, and \(f\)'s finite range gives \(\operatorname{Ran}J\subset\operatorname{Ran}P_{2K}\). A zero-dimensional source causes no problem. As an operator on the full Hilbert space, extending \(J\) by zero gives \(J^*J=F_u\).

With \(S=B^{-1/2}\), positivity and localization give

\[
J^*HJ\le S F_u(H+\mathcal R)F_u S
\le\frac{uN^2+C_m/N}{1-a_m(u)/K}I.
\]

Neither step assumes that \(F_u,Q,B\), and \(H\) commute. The second inequality uses only \(F_uHF_u\le uN^2I\), \(\mathcal R\le(C_m/N)I\), and the bound on \(S^2\).

The lower counting inequality in (8) is the Rayleigh–Ritz monotonicity of eigenvalues under form-domain restriction. For the upper inequality, \(\operatorname{Ran}J\) is a trial subspace of dimension \(\operatorname{rank}F_u\) for the finite compression, and every vector in it has the displayed Rayleigh bound. Min–max therefore counts at least that many compressed eigenvalues **at most** the shifted energy. Using a strict count instead would leave an avoidable endpoint gap; the draft now has the correct closed convention.

For \(0\le u\le R\), \(K\ge\max\{2,2a_m(R)\}\), the normalized threshold shift is

\[
\frac{u+C_m/N^3}{1-a_m(u)/K}-u
=\frac{u\,a_m(u)/K+C_m/N^3}{1-a_m(u)/K}
\le\frac{2Ra_m(R)}K+\frac{2C_m}{N^3}.
\]

Thus \(K\) can be fixed in terms of \(m,R,\eta\), followed by a rank threshold independent of \(u\in[0,R]\). The normalization \(N^{-3}\) of the remainder is correct: an operator error \(O(N^{-1})\) is divided by \(N^2\).

The statement about preserving entropy is exact: the nonzero eigenvalues of \(J\rho J^*\) and \(\rho\) agree for every density supported on \(F_u\). If “energy increase” is read as an inequality for each individual density instead of a shift of the subspace threshold, it is also valid with the same bound. Indeed, writing \(A=F_uHF_u\) and \(r=a_m(u)/K\),

\[
\|SAS-A\|
\le\|A\|(\|S\|+1)\|S-I\|
\le uN^2\frac{r}{1-r},
\]

so \(J^*HJ\le A+[(uN^2r+C_m/N)/(1-r)]I\). This stronger interpretation does not require commutativity either.

## Thermal subspace

The tail estimate (10) is precisely the existing fixed-mass spectral estimate, obtained by using the pressure upper bound at \(\beta/2\) and the trial lower bound at \(\beta\). Choosing the bracket at most \(-1\) gives a removed Gibbs weight at most \(e^{-N^2}\), hence (11) with the stated sign.

For any grid endpoint, \(Z_N\ge n_N(u_j)e^{-\beta N^2u_j}\), giving \(p_N\ge b_N\). If the lower endpoint of its bin is \(\ell_j\), the bin contributes at most \(n_N(u_j)e^{-\beta N^2\ell_j}\), which is at most \(\exp\{N^2[b_N+\beta\delta]\}\). Summing at most \(J\) bins and then restoring the tail yields (13). The last endpoint is \(R\), so the trial energy bound ensures a positive count and a finite maximizing value; empty counts may be assigned \(\log0=-\infty\).

The grid and \(J\) must remain fixed while the source rank tends to infinity. This is exactly how the cofinal theorem uses them: they can depend on \(\varepsilon,m,\beta\), but not on the source rank. Selecting a maximizing endpoint separately at each rank is allowed. This adds a useful finite-rank selection statement, not a new high-energy theorem or a full-sequence entropy limit.

## Gram identity

The source space is understood as a finite-dimensional Hilbert space. For a form-domain synthesis map, the draft now explicitly defines

\[
D(v,w)=\langle H^{1/2}Tv,H^{1/2}Tw\rangle.
\]

Thus \(D=T^*HT\) is a form-compression notation and does not require \(T\mathcal V\subset D(H)\). Both \(G,D\) vanish on \(\ker T\); in particular, their restriction to \(W=(\ker T)^\perp\) is legitimate, and \(G\) is strictly positive there. The map \(U=TG^{-1/2}\) is an isometry from \(W\) onto \(\operatorname{Ran}T\). Its image remains in the form domain because it is a finite span of such vectors.

Consequently \(UU^*\) is the orthogonal projection onto that physical image, \(\sigma=UU^*/r\) has exactly \(r\) nonzero eigenvalues \(1/r\), and its form energy is

\[
\frac1r\operatorname{Tr}_W(G^{-1/2}DG^{-1/2}).
\]

Finite-dimensional trace cyclicity gives \(\operatorname{Tr}(G^{-1}D)\). It is real and nonnegative because it equals the trace of the positive Hermitian matrix \(G^{-1/2}DG^{-1/2}\), even though \(G^{-1}D\) itself need not be Hermitian. Gibbs variation then proves (16) with exactly the displayed factors \(r\), \(M^2\), and \(\beta\).

No condition-number bound is needed for the identity. This does not remove the need to estimate the trace: small Gram eigenvalues can still be costly after normalization unless their pairing with \(D\) is controlled. The matrix inequality \(D\le eM^2G\) is sufficient because it bounds every normalized energy, but a bound on their mean is enough for (16). No determinant, extra entropy correction, or hidden normalization of a nonorthogonal basis is missing.

## Cofinal quantifier

The sufficient hypothesis has the order

\[
\forall\varepsilon>0\;\exists n_0\;
\forall n\ge n_0\;\exists M_0(n)\;
\forall M\ge M_0(n):\quad\text{(17)–(18)}.
\]

Dependence on the already fixed \(m,\beta,\varepsilon\) is suppressed. The argument does not require a common target threshold for all source ranks. It does require every sufficiently large target rank after each source rank is fixed. A sequence of target multiples with fixed multiplication factor would not suffice.

Set \(s_n=n^{-2}\log L_n\). Applying the Gram certificate to (18) gives

\[
p_M\ge(qn/M)^2s_n-\beta u_n-(1+\beta)\varepsilon.
\]

For a fixed source rank, \(qn/M\to1\) through the full target sequence. By (13), \(s_n-\beta u_n\ge p_n-\beta\varepsilon-c_n\), with

\[
c_n=\frac{\log J-\log(1-e^{-n^2})}{n^2}\longrightarrow0.
\]

Thus \(\liminf_Mp_M\ge p_n-(1+2\beta)\varepsilon-c_n\). For each fixed \(\varepsilon\), a source subsequence realizing \(\limsup_np_n\) eventually lies above \(n_0\). Sending it to infinity and then sending \(\varepsilon\downarrow0\) identifies the two finite pressure envelopes. The finite-mass bounds are enough to guarantee their finiteness. No exchange of \(M\) and \(n\), or uniform-in-mass bound, is used.

The \(q^2\) exponent provides the required \(M^2\) entropy capacity when the source rank is held fixed. A \(q\)-fold source only supplies \(q\log L_n\), whose normalized contribution tends to zero in this order. Residual colors are not omitted: they are part of the required actual rank-\(M\) target, and the hypothesis must control them. If a separate compression and synthesis each spend \(\varepsilon\) of energy, the error coefficient in (20) becomes \(1+3\beta\) instead of \(1+2\beta\), with the same convergence conclusion as the draft states.

## Novelty and boundary

Relative to the two mandatory prior notes, the explicit new unconditional deduction is the polar isometry of the entire interacting low-energy spectral subspace and its spectral-count sandwich. The operator localization estimate itself is old. The thermal tail and grid Laplace argument are quantitative uses of the existing spectral route. The Gram identity is an exact finite-dimensional variational certificate, and the cofinal statement is a valid sufficient recovery criterion; neither constructs physical rank amplification.

This audit does not promote the literature scope discussion to a new theorem and did not independently re-audit the cited external papers or all ancillary construction files. The checked mathematical conclusions require no external pressure-existence result. Full-sequence pressure convergence is still conditional on (17)–(18); even that conclusion would leave the prescribed energy limits, all-temperature differentiability or an adequate uniqueness condition, ordered mass removal, its finiteness, and the exact low-temperature coefficient unresolved.

The draft author also made the local condition before (5) explicit as “Suppose \(K\ge2\) and \(K>a_m(u)\).” All reported precision edits have therefore been incorporated; no outstanding correction is required by this audit.

## Promotion manifest

Source equations (1)–(20) and every proof paragraph. The later prose corollary uses the separately reviewed forward pressure modulus to reduce targets to cofinal multiples. The auxiliary review covers localization and form domains. The author, independent reviewer, and root read the respective complete source and review. Promotion preserves every display and inline mathematical expression.

| Frozen input | SHA-256 |
| --- | --- |
| [rank-pressure19.md](../msg/rank-pressure19.md) | `cd41d3481def3d1d9e8e2a256d696f48f574a3117b612709b7233bb507e96b85` |
| [rank-pressure-review19.md](../msg/rank-pressure-review19.md) | `e3ad38e1b2c55656dcab89128ad561d0bcde3035779498e094f266abb2cb5b46` |
| [rank-pressure-localization-review19.md](../msg/rank-pressure-localization-review19.md) | `c49d80f178cecdbbab9add1dfcd5962fa339b995e7a364f857a90e1182511005` |

Only canonical title, relative links, and provenance changed. Frozen message sources remain available. No status, journal, or commit was changed by this promotion.
