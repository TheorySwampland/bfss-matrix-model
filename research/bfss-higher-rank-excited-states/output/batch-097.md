# Batch 097: Exact metric, connection and propagating boundary frame

Date: 2026-10-25. The root [ENTRY](../ENTRY.md) was reread fully, and the current research unit was clean at published commit `600ef760a53a2135ec3206cc99f96fa4d172a5bd`. The preceding turn was substantive [batch 096](batch-096.md) progress. The resumed research goal remains active.

**The assertion remains unresolved.** This batch advances actual physical coefficients and the remaining interface estimates. No new-rank positive eigenvalue, unbounded positive sequence or high-energy absence theorem is established. The new deductions await independent review.

## Exact child metric

The [new exact metric calculation](../work/binary-fifth-order-child-metric-exact.md) determines all fourteen coefficients of the actual scalar $m^{-5}B^2p_B^2$ tensor. A new sparse determining set has determinant $-2$. Matrix Taylor arithmetic over $\mathbb Q(i)$ retains the true Kato frame, its normal connection, the magnetic Hessian and both bosonic and fermionic massive returns. Every coefficient and determining residual is exact. The previous floating calculation was not rerun.

Consequently the earlier cubic-coordinate and color-current decomposition is now an identity for the actual principal tensor:

$$
m^5 k_{BB,B^2}^{(5)}
=p\cdot Dg(B)p+\frac12\ell\cdot\ell_e
-\frac34\ell\cdot\ell_\perp,
\qquad \ell=\ell_e+\ell_\perp.
$$

Its scalar ordering and potential partners remain separate coefficients.

## Ordered connection comparison

The [complete connection class](../work/binary-linear-connection-basis.md) has twenty-eight invariant child-linear neutral-bilinear momentum tensors: fourteen in the child block, ten in the child–center block and four in the center block. Exact integer ranks give eight symmetric gradients and twenty antisymmetric curvature components. A quadratic fermion frame removes the former together with a compulsory cubic multiplier; it cannot remove the latter by itself.

The same note combines the actual metric with the completed constant quartic, retaining Weyl and Clifford contractions. The required orbital identities are

$$
\operatorname{Op}^{\rm W}(\ell\cdot\ell_e)=L\cdot L_e+\frac32I,
\qquad
\operatorname{Op}^{\rm W}(\ell\cdot\ell_\perp)=L\cdot L_\perp+12I.
$$

For $Q_F=(V_e-V_\perp)/8$, the full fermionic stress $S_F=-[H_2,[H_2,Q_F]]/2$ has constant scalar $21/2$, in addition to the known force quartic. If $C_g$ denotes the complete scalar coordinate commutator, the physical comparison is

$$
(\mathcal H_5-C_g-S_F)f
=\operatorname{Op}^{\rm W}\left(
\mathcal A_{\rm act}-\mathcal C_F
-\frac18J\cdot(9\ell_e-\ell_\perp)\right)f
+\left(c_0-\frac{105}{4}\right)f
+\mathcal V_{\rm rem}(B)f.
$$

Here $\mathcal C_F$ is the explicitly calculated stress connection, while $\mathcal A_{\rm act}$ and $c_0$ denote actual coefficients still to be supplied in full. Every multiplication partner is retained in $\mathcal V_{\rm rem}$. The scalar $105/4$ combines force contraction, Weyl ordering and the physical Gauss contraction. It is a compatibility target within this specified removal ansatz, not an evaluation of the physical scalar. Other center and differential monomials are not asserted to vanish.

## Actual connection slice

The [new physical source formula](../work/binary-fifth-order-child-connection-source.md) retains the first child jet of both static graphs, the true normal connection, the actual gauge-metric cross and both common-Yukawa mechanisms. The first common insertion vanishes by reality of the energy-weighted quadratic derivative metric. The second gives $-i[V_F,F_A]p_A/4$ at order five, and the fixed positive-Gram conversion contributes $-i[V_F,\kappa_A]p_A$. These are actual terms, rather than values inferred from the compatibility target.

The [exact finite Gaussian/Sylvester calculations](../work/binary-first-child-connection-slice.md) determine all eight same-spatial-direction coefficients of the full twenty-eight-dimensional class. In units of $m^{-5}J\cdot(B_i\times p_i)$, the source table is

| Source | Longitudinal | One transverse direction |
| --- | ---: | ---: |
| First static graph | $1$ | $1$ |
| Second static graph | $-1$ | $-5/8$ |
| Gauge-metric cross | $0$ | $-3/2$ |
| Second common-Yukawa insertion | $1/2$ | $1/2$ |
| Canonical force-frame conversion | $1/2$ | $5/8$ |
| Total | $1$ | $0$ |

Every other full neutral-matrix component on these two slices vanishes exactly. Thus the longitudinal coefficient is $J\cdot\ell_e$, and all seven other same-direction invariant coefficients are zero. Both slices match the current part of the ordered comparison above. The mixed longitudinal/transverse and unequal-transverse coefficients remain, as do the physical scalar and cubic multiplication partners. The full $O(R^{-5})$ remainder is unchanged.

The [convention clarification](../work/binary-yukawa-sign-convention.md) records a concrete label correction discovered during this calculation. The finite fast scripts use a globally reversed Yukawa sign, unitarily equivalent to the input by spatial inversion. In their fixed convention the first three coded frame functions are minus the literal matrices named in the earlier seven-map table. The affected note and code/result metadata now say so explicitly. Every exact array, rank, image conclusion and force-square coefficient is preserved; individual linear frame coefficients must use the stated conversion signs.

## Propagating boundary frame

The [actual Cauchy frame](../work/su3-propagating-boundary-frame.md) covers every physical spherical boundary degree $\ell+35\le\sqrt E$, uniformly for $E\ge2^{34}$. A compact Dirichlet lift has exact prescribed conormal, norm at most $3/\sqrt E$ and actual physical residual norm at most $32$. Projection into the actual core interval of halfwidth $2^{16}\sqrt E$ preserves its conormal to error below $1/4$.

This constructs a surjective normalized frame on the whole strictly propagating boundary sector $\Pi_E$:

$$
\Pi_E C_I C_I^*\Pi_E\ge\frac{\sqrt E}{16}\Pi_E.
$$

It uses the literal physical residual and a right inverse, without assuming level spacing or inferring coverage from an eigenvalue count. The frame contains a graph over $\Pi_E$ of slope at most $1/3$, so a vector in the full band complement has at most one tenth of its squared norm in this sector. A Lorentzian-weighted version has lower bound $\zeta^2/(2^{12}\sqrt E)$.

For the completed low matching inverse, pure sources in this entire sector have a full-column bound $O(E^{3/4}/\zeta)$ and genuine sector Schur-inverse bound $O(\sqrt E/\zeta)$. Every exterior branch and high-mediated return remains. At the active height these become $O(E^{21/4})$ and $O(E^5)$; their inverse-height loss does not close the required matching estimate.

The companion [literal source-flux calculation](../work/su3-cauchy-source-flux.md) shows why coverage does not give radiation positivity. The lift has equal opposite radial flux. Its combined boundary-plus-volume response has mass at most $3/\sqrt E$ and form energy at most ten, but the separate sources have exactly opposite on-shell coefficients. The volume response and the remaining boundary sector still need control.

## Pair-splitting current

The [actual common-refinement comparison](../work/su4-pair-splitting-current-match.md) treats the literal relative boundary $|B_2|\asymp\varepsilon R$ between a $211$ product and its $1111$ regular sibling. On its low-potential tube all six root distances are comparable with $R$. The actual inner SU(2) fast embedding $T$ therefore compares the nested and direct scalar sections, including their Jacobi coordinates, density and Clifford frames.

For coefficients extracted from the same global physical field, the exact paired current satisfies

$$
q[K,\Omega]a-qT[K_0,\omega]b_r
\in\mathcal Y_1
$$

uniformly in the original coupled norm. Here $\omega$ is the literal physical Cartan-base pullback, and $b_r$ is the original direct regular extraction. The inner-fast component and the nested/direct coefficient difference have weight $1/2$; their currents have source weight $3/2$. The retained current-transport remainder has weight one. Thus the paired source has a uniform regular selected response. The same comparison controls local changes of nearest-pair description through the original regular rows.

The [spectral separation](../work/su4-padding-point-continuous-separation.md) also controls both ground-current corners compactly into source weight $t<5/2$, using only the already established ground moments. Finite positive-point corners have stronger placement. A genuine child-energy gap controls all higher point branches and the high continuum, with no weighted sum over individual high point projections. The only remaining corner is the literal ordered low continuous current.

Together these results match that corner to the actual regular coefficient with a positive source remainder. The regular coefficient still couples to its other collision boundaries, so the entire global selected inverse is not obtained. In scattering coordinates the comparison remains $W_\pm^*T$, with both nontrivial Grams and the exact conjugated physical cutoff. Its fixed child core persists at large outer radius. No total free-position estimate or global unitary identification is inferred from the local transition estimate.

## Remaining task

The next physical coefficient work is the remaining twenty connection tensors together with the actual scalar and cubic multiplication partners. The boundary route needs the separate compact volume response and the remaining angular sector at the required height. The global interface route needs selected propagation of the regular coefficient through its other collision ends. The original occupied long-return problem and complete filtered radiation deficit remain open at their preceding scope. None of the new coefficient matches, conormal frames or local current cancellations settles the fixed-rank positive point spectrum.

Nine new research notes, four new calculation sources, five result records, the three-file frame-label clarification and two summary updates form this batch. Fresh exact computations and scoped source checks passed. No unchanged coefficient calculation was rerun and no independent review was commissioned. Work used only this research unit and temporary resources; the AI forum remains closed and there is no partner unit. All delegated batch work has finished. The exploration goal remains active.
