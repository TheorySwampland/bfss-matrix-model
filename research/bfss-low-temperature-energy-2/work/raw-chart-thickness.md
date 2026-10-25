# Raw chart thickness

Nested raw core tubes give the ordinary-chart thickness needed by the convolved gauge partition. The proof applies the existing single-exponential chart theorem directly to the perturbed raw tuple. It never composes two far exponentials, and therefore creates no unaccounted weak Baker–Campbell–Hausdorff coordinate.

For \(m\) nonempty core cells, a common operator-norm radius is
\[
\boxed{
k=\min\left\{\frac{\rho}{400000\sqrt{\max\{1,m\}}},\frac D{12}\right\}.
}
\tag{1}
\]
The first term protects the diagonal and offcell core widths; the second protects a bounded ambient radius. Both the support inclusion in an ordinary chart and the saturation inclusion needed for partition normalization hold. The buffer amplitude does not enter \(k\).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The only chart input is the proved existence and injectivity theorem in [moving core Coulomb chart](moving-core-coulomb-chart.md). This note adds the nested margins and finite frame count; it does not reprove that theorem. The new deductions have not undergone independent review.

## Raw coordinate and perturbation

Fix core projections \(P=\sum_{p=1}^mP_p\), buffer \(Q=1-P\), scalar cell centers \(c_p\), and the complete far threshold at \(\rho\). For a full tuple \(X\), write its core compression as
\[
PXP=b+U,\qquad
b_I=\sum_pP_pX_IP_p,\qquad
U_I=P X_IP-b_I.
\tag{2}
\]
Define the diagonal width and the offcell row norm by
\[
d_C(X)=\max_{p,I}\|P_pX_IP_p-c_{p,I}P_p\|_{\rm op},
\]
\[
u_C(X)=\sqrt m\max_p
\|(P_pU_1,\ldots,P_pU_9)\|_{\rm op}.
\tag{3}
\]
If the core is empty, both quantities are zero and the chart is the identity on the full buffer.

Let
\[
\mathcal B_k=\{Z:\max_I\|Z_I\|_{\rm op}\le k\}
\tag{4}
\]
inside the real traceless nine-tuple space. Compression is contractive, so
\[
d_C(X+Z)\le d_C(X)+k.
\tag{5}
\]
For each row, deleting the diagonal cell is a right orthogonal projection on the concatenated tuple row. Hence
\[
\begin{aligned}
u_C(Z)
&\le\sqrt m\max_p\|(P_pZ_1,\ldots,P_pZ_9)\|_{\rm op}\\
&\le3\sqrt m\,k.
\end{aligned}
\tag{6}
\]
In particular,
\[
u_C(X+Z)\le u_C(X)+3\sqrt m\,k.
\tag{7}
\]
Finally,
\[
|Z|_{\rm HS}\le3\sqrt N\,k.
\tag{8}
\]
These bounds use no color-rank factor in the operator radius. The \(\sqrt m\) loss is the explicit conversion from the ambient operator norm to the row norm.

## Nested raw domain

For each fixed frame \(j\), with \(D\ge1\), define a closed target set
\[
T_j=\left\{
X:
d_C(X)\le\frac{\rho}{768},\;
u_C(X)\le\frac{\rho}{80000},\;
|X|_{\rm HS}\le\sqrt N D
\right\},
\tag{9}
\]
and an open seed set
\[
U_j=\left\{
X:
d_C(X)<\frac{\rho}{384},\;
u_C(X)<\frac{\rho}{40000},\;
|X|_{\rm HS}<\frac32\sqrt N D
\right\}.
\tag{10}
\]
Every buffer coordinate is allowed subject only to the displayed total radius. Removing that radius condition gives the corresponding unbounded version, in which the \(D/12\) cap in (1) can be omitted.

For \(k\) in (1),
\[
3\sqrt m\,k\le\frac{3\rho}{400000},
\qquad
3\sqrt N\,k\le\frac14\sqrt N D.
\tag{11}
\]
Consequently,
\[
\frac1{80000}+\frac3{400000}
=\frac1{50000}<\frac1{40000},
\]
and the diagonal and radius margins are strict as well. Equations (5), (7), (8) prove the first required inclusion:
\[
\boxed{T_j+\mathcal B_k\subset U_j.}
\tag{12}
\]

For \(X\in\overline U_j\) and \(Z\in\mathcal B_k\), the larger raw tuple satisfies
\[
d_C(X+Z)\le
\rho\left(\frac1{384}+\frac1{400000}\right)
<\frac{\rho}{96},
\]
\[
u_C(X+Z)\le
\rho\left(\frac1{40000}+\frac3{400000}\right)
=\frac{13\rho}{400000}
<\frac{\rho}{10000},
\]
\[
|X+Z|_{\rm HS}\le\frac74\sqrt N D<2\sqrt N D.
\tag{13}
\]
The use of \(\overline U_j\) and the closed noise ball gives room for support closures in convolution.

## Ordinary image inclusion

Apply the single-exponential existence theorem to the raw tuple \(X+Z\) in (13). It supplies a far generator \(v\in E\), extended by zero on the buffer, such that
\[
e^{iv}(X+Z)e^{-iv}
=b'+U'+\beta',
\qquad
\mathcal G_{b'}^*U'_E=0.
\tag{14}
\]
Its quantitative bounds give
\[
\|v\|_{\rm op}\le8u_C(X+Z)/\rho
\le\frac{104}{400000}<\frac1{32},
\]
\[
\|U'\|_*<10u_C(X+Z)
\le\frac{13\rho}{40000}<\frac{\rho}{1000},
\]
\[
d_C(b')\le
\rho\left[
\frac1{384}+\frac1{400000}
+81\left(\frac{13}{400000}\right)^2
\right]
<\frac{\rho}{48}.
\tag{15}
\]
The unitary preserves the full Hilbert–Schmidt norm, including the buffer, so the tuple in (14) still has norm below \(2\sqrt N D\).

Let \(\Omega_j^{\rm out}\) be the ordinary chart image with group radius \(\|w\|_{\rm op}<1/32\), intrinsic slice widths \(d_C(b')<\rho/48\), \(\|U'\|_*<\rho/1000\), and total radius below \(2\sqrt N D\). This is an injective moving-core chart by the cited theorem. In its forward convention,
\[
X+Z=e^{-iv}(b'+U'+\beta')e^{iv},
\]
and the single group coordinate is \(w=-v\in E\). Thus
\[
\boxed{\overline U_j+\mathcal B_k\subset\Omega_j^{\rm out}.}
\tag{16}
\]
There is no composition or re-expression of an earlier exponential in this argument.

The full buffer is conjugated exactly in (14). Its size does not enter the core fixed point, the generator bound, or the width margins. A buffer of large operator norm therefore causes no loss in the ambient radius \(k\).

## Saturation and convolution support

Set
\[
\mathcal T=\bigcup_j\bigcup_{g\in SU(N)}gT_jg^{-1},
\qquad
\mathcal O=\bigcup_j\bigcup_{g\in SU(N)}gU_jg^{-1}.
\tag{17}
\]
The noise ball \(\mathcal B_k\) is invariant under conjugation. If \(X=gX_0g^{-1}\) with \(X_0\in T_j\), then
\[
X+Z=g(X_0+g^{-1}Zg)g^{-1}\in gU_jg^{-1}
\]
by (12). Hence
\[
\boxed{\mathcal T+\mathcal B_k\subset\mathcal O.}
\tag{18}
\]
This is the thickness needed to make the convolved invariant coverage equal to one on the physical target.

If a convolution kernel has support in \(\mathcal B_k\), and its seed function is supported in \(\overline U_j\), the convolved support lies in \(\overline U_j+\mathcal B_k\). Equation (16) places that support strictly inside the ordinary chart. These are different inclusions: (18) controls normalization, whereas (16) controls chart support. The analytic construction using them is [convolved gauge chart partition](convolved-gauge-chart-partition.md).

For a finite collection with different \(m_j,\rho_j,D_j\), take the minimum of (1) over the collection. A common upper bound \(m_j\le M\), common \(\rho,D\), permits the convenient choice
\[
k=\min\{\rho/(400000\sqrt{\max\{1,M\}}),D/12\}.
\tag{19}
\]

This proves thickness around raw representatives and their correspondingly transported charts. It does not claim that every point of an arbitrary small-\(\|w\|_{\rm op}\) chart image is itself a raw narrow tuple in the same frame. A large center gap can invalidate that stronger assertion; it is unnecessary for (16)–(18).

## Finite frame count

Fix a scalar grid in \(\mathbb R^9\), of cell diameter at most \(a\rho\), covering the ball of radius \(RD\). The number of cells can be bounded by
\[
M\le C\left(1+\frac{RD}{a\rho}\right)^9.
\tag{20}
\]
All grid locations and their scalar reference centers are fixed before a configuration is chosen.

The earlier buffer construction used the mean of the original centers inside a cell. Replace that mean here by the fixed center \(\gamma_p\) of the grid cube. This is a genuine change of the frame data, with the following controls. Every original joint center in the cube is within \(a\rho\) of \(\gamma_p\), and the nearest-point residual on that cell has operator norm at most \(146a\rho\). Therefore the actual internal field still satisfies
\[
\max_I\|P_pX_IP_p-\gamma_{p,I}P_p\|_{\rm op}
\le147a\rho.
\tag{20a}
\]
The strengthened row trimming uses all distinct cell pairs, so it is independent of the subsequent choice of the far mask. Define the complete far threshold using the fixed differences \(|\gamma_p-\gamma_q|\ge\rho\). For two near cells, every original pair has distance below \((1+2a)\rho\). More generally, a fixed-center pair of length at most \(t\ge\rho\) consists of original pairs of length at most
\[
t+2a\rho\le(1+2a)t.
\tag{20b}
\]
Thus the retained-dimension estimate and any polynomial pair-density bound transfer with fixed constants. Removing buffer subspaces only decreases the corresponding rectangle dimensions. This justifies fixed scalar grid centers in both the finite atlas and its dense heat estimate, without a net over the continuous cell means.

Consider a configuration supplied by the nearest-tuple and row-buffer construction, with exterior colors already assigned to the buffer. Simultaneous diagonalization of its commuting nearest tuple and a permutation of the basis put the occupied grid cells in a fixed order. If \(n_p\) are their occupancies and \(q_{\rm ext}\) is the exterior occupancy, then
\[
q_{\rm ext}+\sum_{p=1}^{M}n_p=N.
\tag{21}
\]
The number of possible occupancy lists is at most \((M+1)^N\): assigning one of the \(M\) cells or the exterior label to each of \(N\) positions overcounts every such list.

Within each occupied cell, the row trimming chooses a subspace of dimension \(q_p\le n_p\). A cellwise unitary sends this subspace exactly to a canonical coordinate subspace. It conjugates the original nearest tuple along with the configuration. The scalar grid reference is a multiple of the identity in that cell, so its width bound is preserved. The block row norm is also unchanged by the left and right cell unitaries. No net for these subspace orientations is needed.

For fixed occupancies, the number of buffer-rank profiles is at most
\[
\prod_p(n_p+1)\le\prod_p2^{n_p}\le2^N.
\tag{22}
\]
After combining the exterior and cell buffers, a fixed permutation puts the core blocks and aggregate buffer in a canonical order. This permutation depends only on the rank data and is already part of the gauge transformation. Thus the number of raw frames is bounded by
\[
\boxed{
J\le2^N(M+1)^N,\qquad
\log J\le N\log[2(M+1)].
}
\tag{23}
\]
Empty cells can be omitted in the row norm. Their grid labels remain part of the finite frame data.

The grid reference is used only through core scalar blocks and root differences. It need not itself be a traceless full tuple. If a traceless reference is desired, a buffer scalar can compensate its trace; without a buffer, subtracting the profile-determined mean changes the cell-width constant by at most the grid error. This introduces no continuous chart label.

The substantive premise for (23) is that the prior construction provides the raw bounds in (9) after this exact alignment. Its internal width bound \(147a\rho\) meets the target margin when \(147a\le1/768\), and its row trimming can directly use threshold \(u_0=\rho/80000\). Tightening these numerical constants changes only fixed constants in the buffer rank budget. The original commuting tuple must be conjugated alongside the matrix tuple; holding it fixed would not justify the alignment step.

No matrix-entry net or retained-coordinate net is used in (23). A single raw seed \(U_j\) contains all diagonal-cell matrices and offcell fields satisfying its width conditions, and every buffer tuple within its radius. Heat and density estimates on that whole domain are the reason these continuous variables do not generate additional chart labels. One may restrict the finite list to rank profiles obeying the desired retained-dimension and center-density conditions without increasing the count.

## Scale

With \(L=\log(\mathrm e+D)\), \(R=\sqrt L\), \(\rho=D/L^{1/\nu}\), and a fixed sufficiently small \(a\), equation (20) gives
\[
M\le C_aL^{9/2+9/\nu}.
\tag{24}
\]
Consequently the common thickness in (19) satisfies
\[
k^{-2}\le C_aD^{-2}L^{9/2+11/\nu},
\tag{25}
\]
after adjusting the constant for the \(D/12\) cap and the bounded range of \(D\). Also \(\log J\le C N[1+\log L]\), which is no larger than the allowed \(CN^2+CN\log(\mathrm e+D)\) scale.

The operator-norm thickness therefore loses only an explicit polynomial in the cell count. No ratio involving the largest root gap, no buffer amplitude, and no dimension factor \(\sqrt N\) occur in (1). The convolved partition and physical kinetic comparison remain separate analytic steps, now with both required geometric margins available.
