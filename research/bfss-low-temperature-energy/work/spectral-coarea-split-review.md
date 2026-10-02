# Spectral coarea split review

The complete [spectral coarea split](spectral-coarea-split.md), including all twenty-eight equations, passes this independent review. The result is a simultaneous spectral-gap and aggregate Hilbert–Schmidt cross-radius estimate with the physical ambient normalization. The compression and finite tree identities pass as well. The cosine-path example correctly excludes promotion to the stated operator-norm radius in the selected coordinate's spectral charts, including at any prescribed fixed positive gap threshold.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [review](scalar-fermion-heat-reduction-review.md), and [logarithmic valley localization](logarithmic-valley-localization.md) were read. The domain and [ambient dilation](near-unit-two-block-heat.md#ambient-coefficient-by-dilation) of the referenced local block theorem were checked directly. The audit below concerns finite-dimensional geometry and its explicitly stated limitations; it does not establish a new heat or IMS estimate.

## Spectral covariance

Source (1)–(4) use the ordinary physical Hilbert–Schmidt convention. The maximal one of nine coordinate norms satisfies \(a^2\ge R^2/9\), and each nonzero term in \(E_A\) occurs once in the unordered sum defining \(Q\). Thus \(E_A\le Q\), without an extra factor two. Scalar block means affect neither the commutators nor a cross block.

The centered step vector associated with the gap \(d_j\) has entries \(-(m-j)/m\) before the cut and \(j/m\) after it. Its inner products give the covariance matrix in source (5). Summing a row gives \(j(m-j)/2\). Therefore

\[
a^2=\sum_{j,\ell}K_{j\ell}d_jd_\ell
\le\frac12\sum_{j,\ell}K_{j\ell}(d_j^2+d_\ell^2)
=\frac12\sum_jj(m-j)d_j^2.
\tag{1}
\]

This proves source (6). Independently, each pair difference is the sum of its intervening nonnegative gaps. Its square is at least the sum of their squares, so source (4) has exactly the coefficient \(2W_j\), the squared norm of the full Hermitian cross part. These two computations also verify the source's unrestricted minimum-ratio observation.

## Gap selection

Let \(h_j=j(m-j)\). With the source's \(\Delta^2=6a^2/[m(m^2-1)]\), the identity \(\sum_jh_j=m(m^2-1)/6\) gives

\[
\sum_{d_j<\Delta}h_jd_j^2\le a^2,
\qquad
\sum_{d_j\ge\Delta}h_jd_j^2\ge a^2>0.
\tag{2}
\]

Thus at least one retained gap exists. The weighted mean of \(2W_j/h_j\), with weights \(h_jd_j^2\), is at most \(E_A/a^2\) on the retained set. This proves the simultaneous conclusions of source (7)–(9), including the constant \(9Q/R^2\). The argument includes \(m=2\) and allows internal eigenvalue multiplicities.

For the selected cut, every difference between eigenvalues on opposite sides has magnitude at least \(\Delta\). Diagonalizing the rectangular Sylvester map proves source (10) entry by entry. Additional coordinate contributions to the rectangular inertia are nonnegative. The selected spectral projector is unambiguous at its positive separating gap, but this existence argument supplies no smooth selection across configurations. Vanishing of the chosen coordinate's cross block also does not force the full normal equation involving all nine coordinates, so the source correctly withholds normal-slice membership and normal-map injectivity.

## Ambient scaling

Under \(X=\gamma_m x\), with \(\gamma_m^3=m/N\), the kinetic coefficient is \(1/(N\gamma_m^2)=\gamma_m/m\), while the quartic coefficient is \(N\gamma_m^4=\gamma_m m\). The Yukawa term is linear. A physical mass \(\mu\) becomes the canonical mass \(\mu/\gamma_m\) inside the factored operator. This verifies source (11) and its regulator statement separately for each term.

Multiplying the canonical valley inequality by \(\gamma_m\) gives exactly the radius \(\sqrt{R^2+\gamma_m^2m}\) in source (12). On its outer part, this radius is at most \(\sqrt2 R\le3\sqrt2 a\). Also \(a_m/a=8\sqrt3/\Delta\). Hence

\[
\frac{Q}{a^2}
\le\frac{6\sqrt2\,\tau a_m}{Na}
=\frac{48\sqrt6\,\tau}{N\Delta},
\qquad
y^2\le48\sqrt6\,\tau\frac{k(m-k)}{N\Delta}.
\tag{3}
\]

The general threshold dependence in source (13) is linear, and \(\tau=16\) gives \(768\sqrt6\). No amplitude or rank dependence has entered the numerical coefficient.

## Oscillator normalization

The selected coordinate has zero cross block. The other eight matrices have \(8k(m-k)\) complex cross entries, equivalent to \(16k(m-k)\) real orthonormal physical coordinates. A real oscillator with kinetic coefficient \(1/(2N)\) and frequency \(\Delta\) has variance \(1/(2N\Delta)\). Its aggregate squared radius is therefore precisely source (14), namely \(8k(m-k)/(N\Delta)\). The ratio of the bound in (3) to this reference variance is \(6\sqrt6\,\tau\).

The physical Hermitian off-diagonal matrix with rectangular block \(Z\) has operator norm \(\|Z\|_{\rm op}\) and squared Hilbert–Schmidt norm \(2\|Z\|_{\rm HS}^2\). This verifies the factor \(1/2\) in source (15). Under the same dilation, the canonical squared operator radius \(c^2/(\Delta/\gamma_m)\) becomes

\[
\gamma_m^2\frac{c^2}{\Delta/\gamma_m}
=\frac{c^2\gamma_m^3}{\Delta}
=\frac{c^2m}{N\Delta}.
\tag{4}
\]

This agrees with the cited local theorem's radius scaling. That theorem additionally requires its normal condition, internal radius, separation, and injective patch. The coarea estimate supplies none of those additional hypotheses automatically, and its direct operator bound has the stated possible factor \(k(m-k)/m\).

## Compression

For a block-diagonal pinching, mixed commutators between the diagonal part and its off-diagonal complement have zero diagonal part. This proves source (16) exactly. The needed Hermitian commutator estimate follows by diagonalizing one factor: every eigenvalue difference obeys \((b_u-b_v)^2\le2\|B\|_{\rm HS}^2\). Consequently

\[
Q(Y)\le2\sum_{I<J}\|Y_I\|_{\rm HS}^2\|Y_J\|_{\rm HS}^2
\le\left(\sum_I\|Y_I\|_{\rm HS}^2\right)^2.
\tag{5}
\]

Pinching is an orthogonal Hilbert–Schmidt projection. Apply its contraction and the triangle inequality to the direct sum over unordered commutator pairs, then use (5). This gives \(\sqrt{Q(D)}\le\sqrt{Q(X)}+\|Y\|_{\rm HS}^2\). The weighted squared triangle inequality gives the second part of source (17). Neither step introduces a number of blocks or a tree depth.

## Tree accounting

The final source explicitly starts this construction at rank \(N\). A split into ranks \(k\) and \(m-k\) satisfies

\[
m^2-k^2-(m-k)^2=2k(m-k).
\tag{6}
\]

Summing (6) over the finite tree cancels every nonterminal child contribution, proving source (18). There are at most \(N-1\) splits. The off-diagonal components deleted at different nodes are orthogonal in the original physical Hilbert–Schmidt space, even when the block bases are chosen adaptively. Thus their squared radii add exactly to \(\|X-D\|_{\rm HS}^2\). Scalar mean subtraction has no effect on those components.

Applying (3) with \(\tau=16\) at each eligible node proves source (19). Combining it once with the final compression inequality proves source (20). This is not an assertion that compressed children inherit a valley inequality. For varying thresholds the actual weighted contribution of each threshold must remain in the sum; obtaining the same bound by replacing all gaps by \(\Delta_0\) additionally needs control of those threshold factors.

The \(9(J-1)\) center count follows from one independent weighted trace constraint per spatial coordinate. Finally, \(\Delta^2\ge(2/3)R^2/[m(m^2-1)]\) proves source (21) at a gap-stopped node. This residual radius can be of order \(m^{3/2}\), so the tree's finite termination is not a heat estimate for its terminal blocks.

## Spectral example

For the cosine vector \(v_j=\cos(\pi(j-1/2)/N)\), direct finite trigonometric sums give \(\sum_jv_j=0\), \(\sum_jv_j^2=N/2\), and

\[
\sum_{j=1}^{N-1}(v_{j+1}-v_j)^2
=N\bigl(1-\cos(\pi/N)\bigr).
\tag{7}
\]

Multiplying by the amplitudes in source (22) yields all four identities in (23). The maximal-coordinate comparison holds for every \(N\ge2\) and \(L\ge1\), including the equality case \(N=2,L=1\). The lower bound \(a_NR\ge4LN^2\sqrt{N^2-1}\), together with \(1-\cos t\le t^2/2\), proves the strict valley inclusion (24), uniformly in the fixed amplitude parameter \(L\).

The diagonal eigenvalues are strictly monotone, and every nontrivial threshold separates exactly one edge of the path matrix. Its cross block has rank one and squared singular value \(N/L\). Taking the adjacent cosine difference gives precisely the gap in source (25), and the physical cross squared radius is \(2N/L\).

For any fixed \(\delta_0,c>0\), choose \(L\ge1\) with \(\sqrt3L\ge\delta_0\). If \(N>c^2L/\delta_0\), then every qualifying spectral cut obeys

\[
\|P_jB(1-P_j)\|_{\rm op}^2
=\frac NL
>\frac{c^2}{\delta_0}
\ge\frac{c^2}{\delta}
\quad(\delta_0\le\delta\le g_j).
\tag{8}
\]

Moreover the coarea threshold is \(\Delta=\sqrt3LN/\sqrt{N^2-1}\ge\delta_0\). Thus there are coarea-selected cuts above the prescribed threshold, and all of them fail the proposed operator radius. The obstruction is correctly confined to these spectral charts; it does not exclude another block construction or a theorem that accepts aggregate radii.

## Logarithmic multiplier

The logarithmic localization source uses \(u=V/(a_N\sqrt{R^2+N})\), \(y=\tfrac12\log(1+R^2/N)\), and the open domain \(u<t_N+2\Delta_{\rm cut}\). Substituting its \(t_N\) gives source (26) exactly, including the coefficient \(1/(2\ell_N)\) of the logarithm. Applying (3) pointwise at \(m=N\) proves source (27). A radius-dependent threshold causes no differentiation issue in this pointwise argument.

For \(N\ge2\), \(\ell_N-3\log N=\log(8(1-N^{-2}))\ge\log6\). Together with \(\log(1+\mathcal R^2)\le\log2+2\log\mathcal R\), this verifies the uniform large-radius statement (28). The exact multiplier remains linear in the squared radius and its square root multiplies the radius. The cutoff profile has \(\Delta_{\rm cut}\ge\pi\), hence \(\tau_N(R)>16\), so the cosine-path example also lies in this enlarged valley.

The source correctly keeps this logarithmic factor explicit and does not obtain a uniform threshold on the whole unbounded valley. Its previously established two-domain IMS estimate does not estimate derivatives of the new spectral selection.

## Scope

All twenty-eight equations and their stated geometric consequences pass. The proof preserves the physical cross norm, ambient kinetic rank, and actual inherited valley scale. It gives no smooth block partition, bound on its summed cutoff gradients, terminal-block heat estimate, or general operator-norm tube cover. No full-sequence rank limit, regulator-removal limit, or low-temperature coefficient follows from this finite-dimensional result.
