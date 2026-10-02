# Deleted-corner charge shape review

The complete [deleted-corner source](deleted-corner-charge-shape.md), including all nineteen numbered equations, passes this independent review. Every constituent satisfies the stated shape restriction, and the clipped carrier degree is bounded sectorwise by the deleted cross-boson occupation. The continuous relative-center constraint is essential to applying these conclusions to the zero-sum corner highest weights.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The boundary decomposition, charge matching and occupation normalization were checked against the relevant sections of [interacting rank control](interacting-rank-control.md), [screening control](screening-control.md), [adaptive partial screen](radial-screen-control.md), and the fermion realization in [operator audit](operator-audit.md). The cited rational Pieri rule was checked directly in [Howe–Lee–Wang, Proposition 3.3.2](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-howe-lee-wang.pdf). The coordinate box estimate also has the separate exterior-algebra proof below.

## Coverage

| Source equation | Independent check | Verdict |
| --- | --- | --- |
| (1) | Both tails, valid index range and physical zero-sum normalization | Pass |
| (2)–(4) | Exact boundary multiplicities, neutral factors and occupation convention | Pass |
| (5)–(6) | Alternant identity, diagram containment, reciprocity and every tensor constituent | Pass |
| (7)–(8) | Bosonic row support, rational contractions and occupation bound | Pass |
| (9)–(11) | Fermionic coordinate box, tail restriction and clipped degree | Pass |
| (12)–(13) | Continuous relative charge, invariant fermion vacuum and exact center-zero matching | Pass |
| (14)–(16) | Actual cross-species carrier, degree, neutrality and harmonic contraction | Pass |
| (17)–(18) | Common occupation sectors, legitimate square bound, domain and actual Gibbs moment | Pass |
| (19) | Corner-only radial commutation, normalized moment transfer and IMS scope | Pass |

The unnumbered determinant-shift counterexample, the case of out-of-range tail indices, the additional geometric rank condition and the limitations on physical recovery were included in the review.

## Boundary and oscillator

The complexified color complement consists of the two rectangular blocks, of dimensions \(nk\) each, and \(k^2\) neutral directions. The latter are the lower traceless block and the relative diagonal direction. This gives total dimension \(2nk+k^2=N^2-n^2\), as required.

The real cross-boson coordinates complexify to fundamental and antifundamental creation modes. Nine spatial species therefore give \(9k\) flavors of each orientation. Pairing the sixteen real spin species into eight complex adjoint species gives \(8k\) flavors of each fermionic orientation. The resulting fermion representation is the ordinary exterior representation; no choice of a filled sea or extra vacuum charge is being made.

The group representation is independent of the common positive oscillator scale. For the moment comparison, however, the source correctly fixes the mass-\(N\), frequency-one number operator from the previous Gibbs estimate. In this convention the cross count \(Q_{AB}\) is a summand of \(Q_B\), and both commute with the retained \(U(n)\) action. The neutral bosonic modes contribute a nonnegative commuting summand to \(Q_B-Q_{AB}\).

## Coordinate box

The source's one-box alternant identity is exact. Adding one to an exponent in a strictly decreasing integer sequence either preserves its order or creates a repeated adjacent exponent; the latter determinant vanishes. Thus no reordering or negative multiplicity is hidden in that argument. Determinant twists extend the rule to arbitrary integral dominant weights.

If a polynomial representation \(V_\gamma\) occurs in \(V_\alpha\otimes V_\beta\), embed \(V_\beta\) in the appropriate tensor power of \(F\). Each one-box step increases one coordinate, so \(\gamma_i\ge\alpha_i\). Twisting \(\eta\) and \(\sigma\) in source (6) to polynomial weights proves \(\lambda_i\ge\eta_i-f\). Compact-group tensor reciprocity places \(V_\eta\) in \(V_\lambda\otimes V_\sigma^*\), proving the other inequality. This reasoning covers every constituent and every multiplicity.

There is an independent direct proof for the entire fermion factor used here. Exterior duality gives
\[
\Lambda^jF^*\cong(\det F)^{-1}\otimes\Lambda^{n-j}F.
\]
Consequently, as an ungraded \(U(n)\) representation,
\[
\Lambda(F\otimes\mathbb C^f)\otimes
\Lambda(F^*\otimes\mathbb C^f)
\cong(\det F)^{-f}\otimes(\Lambda F)^{\otimes2f}.
\]
The determinant shift in this identity is explicit and must be retained.

Rational vertical Pieri multiplication adds at most one box to each row. It follows directly from the alternant identity
\[
e_j(x)A_{\eta+\delta}(x)
=\sum_{\substack{J\subset\{1,\ldots,n\}\\|J|=j}}
A_{\eta+\delta+\mathbf1_J}(x),
\]
where \(e_j\) is the elementary symmetric polynomial. Again the only inadmissible terms have repeated exponents and vanish. Applying \(2f\) such exterior factors and then the determinant shift shows that every resulting highest weight has
\[
\lambda_i=\eta_i+a_i-f,\qquad 0\le a_i\le2f.
\]
This independently proves the complete coordinate box in source (6) for the physical fermion module, without selecting a Cartan component or making a stable-range assumption.

## Bosonic shape and clipped degree

Cauchy decomposition, or successive horizontal Pieri multiplication, gives at most \(p\) rows for each polynomial bosonic partition \(\alpha,\beta\). Their total degree is the actual cross-boson occupation \(m\).

For a rational constituent \(V_\eta\subset V_\alpha\otimes V_\beta^*\), reciprocity and polynomial diagram containment imply \(\eta_i\le\alpha_i\). Applying the same argument to its dual gives \(-\eta_{n+1-i}\le\beta_i\). Thus positive and negative entries of \(\eta\) each occupy at most \(p\) rows. This argument does not assume that the constituent is the Cartan product. Independently, \(\eta\) is a weight in a tensor product of \(m\) fundamental or antifundamental vectors; its \(\ell^1\) norm is therefore at most \(m\).

Combining this with the coordinate box gives both tails in source (9). For \(s\ge f\), each coordinate obeys
\[
(|\lambda_i|-s)_+
\le (|\eta_i|+f-s)_+
\le|\eta_i|.
\]
Summing proves source (11) in each finite occupation sector. In particular the bound contains no extra fermion occupation term. Reversal and negation of the coordinates preserve both tail conditions and the clipped sum, so conjugating the boundary charge does not change the result.

## Continuous center

Subtracting the mean of an arbitrary \(U(n)\) highest weight is not legitimate in the preceding inequalities. The source's example \(\operatorname{Sym}^{nh}F\), with \(h>f\) and \(n\ge p+2\), demonstrates the issue exactly: its normalized \(SU(n)\) highest weight is integral and root-lattice valued, but its negative tail has size \(h\). Discrete \(SU(n)\)-center neutrality does not prevent this failure.

The actual relative generator in source (12) has trace zero. Its two block eigenvalues differ by one, so it gives charges \(+1,-1\) to the two cross blocks. All corner modes and all deleted diagonal modes have charge zero. Its exponential has the same adjoint action as \(\operatorname{diag}(e^{it}1_n,1_k)\), because the two matrices differ by the scalar phase \(e^{-itn/N}\).

The eight-complex-adjoint exterior realization has an invariant vacuum and trivial central \(U(N)\) action, as verified in the operator source. Hence every physical \(SU(N)\) singlet is invariant under this continuous relative action. Since the corner factor is trivial under the retained \(U(n)\) center, the boundary factor has exact central weight zero. There is no determinant shift in its matching with the corner representation. The normalized corner coordinates are therefore exactly the integral \(U(n)\) coordinates to which the shape and degree estimates apply.

## Carrier

The requirement \(q\ge\lceil9k/4\rceil\) implies both \(4q\ge9k\) and \(q\ge k\). Clipping at \(8q\) leaves at most \(9k\) rows in each signed bosonic partition. If \(9k\ge n\), this row bound is automatic; no undefined component of (1) is used. The clipped fermionic partitions have width at most \(8q\).

The available four positive and four negative spatial species supply exactly the required \(4q\) bosonic flavors of each orientation. Exterior Cauchy decomposition supplies the width-\(8q\) fermionic partitions. Successive Cartan components give the target highest weight; this is a constructive choice of carrier after the support theorem has already handled all original constituents.

Source (16) counts its creation degrees exactly. The positive and negative total degrees agree because the complete highest weight sums to zero, even when its bosonic and fermionic parts separately have nonzero central charges. The bosonic flavor contraction vanishes because the two orientation sets are disjoint. The color contraction vanishes on the mixed Cartan highest vector, whose positive and negative color supports are disjoint, and hence on the entire Cartan component by equivariance.

This proves the stated residual \(SU(n)\) and relative-\(U(1)\) carrier assertion. It does not impose the spectator \(SU(q)\) or full-rank Gauss constraint. The source correctly leaves \(9q\le n\), when needed for the separate geometric estimates, as an additional condition.

## Moment and radial localization

On the embedded-\(U(n)\)-invariant space, charge matching and the boundary occupation decomposition are simultaneous. Every joint sector has scalar values satisfying
\[
0\le L_q(\lambda)\le Q_{AB}\le Q_B.
\]
All three observables commute. Squaring their sector eigenvalues therefore proves the second inequality in source (17); no general monotonicity assertion for noncommuting operator squares is used.

The boundary number operators need not preserve the full \(SU(N)\) singlet subspace. This causes no difficulty: the comparison holds on the larger retained-\(U(n)\)-invariant space, which they do preserve, and can be evaluated on every physical singlet vector. The full mass-\(N\), frequency-one total-occupation cutoffs commute with the group action, the relevant counts and the corner charge projectors. They preserve physical singlets and justify the unbounded form limits. The established first and second Gibbs moments of \(Q_B\) then imply source (18), with their original fixed-positive-mass and compact-temperature scope.

For source (19), the necessary commutation is stronger than invariance under simultaneous corner-boundary conjugation. The final source explicitly provides it: \(\chi\) is a function of \(R_A^2+R_B^2\), so it is invariant under the corner-only action with the boundary fixed. It therefore commutes with every \(P_\lambda^A\) and with the positive spectral powers of \(\widehat L_q\). The bounded inequality \(0\le\chi^2\le1\) gives
\[
0\le\chi^2\widehat L_q^j\le\widehat L_q^j
\]
as commuting positive forms. Taking the positive-state trace and dividing by \(p_\chi\) gives (19), including the unbounded case by spectral truncation.

The argument does not commute \(\chi\) past \(Q_B\), and it does not identify the localized interacting state with a Dirichlet Gibbs state. The claimed moment orders therefore pass to the actual normalized IMS state with \(p_\chi\) bounded below, exactly as stated.

## Scope

The source removes the Casimir cutoff from this representation-support and carrier-rank step, and supplies direct first and second clipped-degree moments for the actual input distribution. It does not establish an interacting recovery map, entropy-preserving singlet completion, normal support, a moving-carrier derivative estimate or any full-sequence thermal limit. All of these limitations remain explicit in the reviewed source.
