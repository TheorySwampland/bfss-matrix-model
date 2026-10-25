# Intermediate block heat

A growing number of separated collision blocks admits an actual physical heat bound when its retained color dimension is small enough. The raw internal and offblock operator widths may remain fixed. The fixed affine atlas enlarges the offblock width to \(O(\sqrt M)\), where \(M\) is the number of blocks. Warming the original nonnegative physical operator to inverse temperature \(t_0/\sqrt M\), before localization, absorbs this width into an extensive heat cost. The only additional dimension term is \((9/4)h\log M\), with \(h=\sum_p n_p^2-1\).

The fixed scalar-center normal plane has exactly flat principal kinetic energy. Consequently the oscillator comparison has no weighted-gap-sum debt and requires no relation between the largest center radius and the square of the minimum gap. A minimum gap of order \(M\) is sufficient for the bounded diagonal drift in the atlas used here. Balanced blocks satisfy the retained-dimension condition uniformly, including \(M\) of order \(\sqrt{\log D}\).

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The inputs are [fixed affine cold atlas](fixed-affine-cold-atlas.md), the fixed-normal case of [cold block potential](cold-block-potential.md), the oscillator and bounded-volume calculations in [cold separated block heat](cold-separated-block-heat.md), [convolved gauge chart partition](convolved-gauge-chart-partition.md), and [chart fiber compression](chart-fiber-compression.md). The deduction below does not change the moving-normal theorem in the cold heat note. It has not undergone independent review.

## Physical region

Fix positive raw widths \(R,K\), a lower inverse-temperature bound \(\beta_->0\), and a retained-dimension constant \(A_h\). Let \(2\le M\le N\) be fixed for the physical region under consideration, and put

\[
h=\sum_{p=1}^M n_p^2-1,
\qquad
\Delta=N^2-\sum_{p=1}^M n_p^2.
\tag{1}
\]

The rank profile may vary between charts, subject to

\[
\boxed{h\log(\mathrm e+M)\le A_hN^2.}
\tag{2}
\]

Consider a gauge-invariant open Dirichlet region \(\mathcal O\) contained in the following raw class. Each configuration, after a gauge transformation, has a complete block decomposition

\[
X=C+B+Y,
\qquad
C_I=\bigoplus_{p=1}^M c_{p,I}I_{n_p},
\tag{3}
\]

where \(B\) is block diagonal, \(Y\) is offblock, and

\[
\max_I\|B_I\|_{\rm op}\le R,
\qquad
\max_I\|Y_I\|_{\rm op}\le K,
\qquad
|X|_{\rm HS}\le\sqrt N D,
\qquad D\ge1.
\tag{4}
\]

The scalar centers have weighted mean zero and satisfy \(\sum_p n_p|c_p|^2\le C_0ND^2\), with \(C_0\) fixed. For example, taking them to be the block traces gives this radius bound directly from the pinching of \(X\). No buffer or incomplete set of cross-block pairs is present. Suppose every raw pair gap is at least

\[
G\ge 2\gamma M,
\tag{5}
\]

where \(\gamma\) is a sufficiently large constant depending only on \(R,K\) and the fixed chart margin. For the margin in the cited affine atlas, \(\gamma=10^4(1+R+K)\) satisfies the requirements below.

Let \(H_{N,s,\mathcal O}^D\) be the original physical BFSS Hamiltonian on this region, with the prescribed nonnegative scalar mass term and no additive energy subtraction. Its Friedrichs form is nonnegative: the original supersymmetry identity holds on compactly supported physical vectors, and the positive mass and Dirichlet form closure preserve this inequality. The conclusion is

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}
e^{-\beta H_{N,s,\mathcal O}^D}
\le C_{R,K,A_h,\beta_-,C_0}N^2
+CM\log(\mathrm e+D/R)
\le C'N^2+C'N\log(\mathrm e+D/R),
\qquad \beta\ge\beta_-.
}
\tag{6}
\]

The constants are independent of \(N,M,D\), the largest gap, and the prescribed positive mass. The theorem also applies to an entire physical domain covered by the specified class. It is a statement about the Dirichlet physical trace on that domain, not about the full-space heat trace with an inserted spatial cutoff.

## Affine atlas width

Use the fixed affine atlas with diagonal width parameter \(2R\). Quantize the centers with the fixed-width grid from the atlas. The mean correction preserves the total trace, changes each center by at most \(R/2\), and changes each pair gap by at most \(R/2\). The original internal width \(R\) therefore lies strictly inside the resulting raw target of width \(2R\). Taking

\[
g=G/2\ge\gamma M,
\qquad u=3\sqrt M\,K
\tag{7}
\]

preserves every cross-block pair and supplies the required raw row width. The row estimate follows by restricting the stacked tuple \((Y_1,\ldots,Y_9)\) to one block row. It does not assert a uniform equivalence of row and operator widths as \(M\) grows.

The affine atlas requires \(g\ge1000(2R+u)\). Its outer slice has fixed scalar-center normal condition

\[
G_C^*Y=0,
\qquad q=I,
\tag{8}
\]

and the actual operator widths satisfy

\[
\boxed{
K_B=6R+810MK^2/g\le B_0:=6R+810K^2/\gamma,
\qquad
K_Y=18\sqrt M\,K=:Y_0\sqrt M.
}
\tag{9}
\]

Its geometric scalar floor is \(E_{\rm geom}\le C_\delta\Delta/g^2\), where \(C_\delta\) depends only on the fixed normalized determinant margin. The ordinary target retains the complete fermion module of the original rank \(N\). The eliminated Gauss square is discarded as a nonnegative form before any residual compatibility condition is dropped.

The atlas thickness is a fixed multiple of

\[
\min\{2R,u/\sqrt M,D\}
=\min\{2R,3K,D\}.
\tag{10}
\]

The convolved partition therefore has physical IMS cost

\[
E_{\rm IMS}\le
CN^2\bigl((2R)^{-2}+M/u^2+D^{-2}\bigr)
\le C_{R,K}N^2.
\tag{11}
\]

The finite center and rank count is bounded by

\[
J_M\le
\bigl(1+C\sqrt N\,D/R\bigr)^{9M}
\binom{N-1}{M-1},
\qquad
\log J_M\le CN^2+CM\log(\mathrm e+D/R).
\tag{12}
\]

The center grid is fixed within each chart. Arbitrarily large center variation is represented by different chart labels, and is not absorbed into \(K_B\). Neither a group-orientation net nor an internal-matrix net is needed. The bounds in (11) and (12) are uniform for \(M\le N\).

## Local comparison

First work on one outer affine slice, allowing any bounds

\[
K_B\le B_0,
\qquad K_Y\le Y_0\sqrt M,
\qquad g\ge\gamma M.
\tag{13}
\]

The fixed-normal quartic bound and the full-module Yukawa bound give

\[
V_N(C+B+Y)\ge
\frac N2\sum_{p<q}(r_{pq}-b)^2|Y_{pq}|^2,
\qquad
F(C+B+Y)\succeq F(C)-72N^2(K_B+K_Y),
\tag{14}
\]

where

\[
b=64(K_B+K_Y),
\qquad
\nu_{pq}=r_{pq}-b,
\qquad
E=72N^2(K_B+K_Y)+C_\delta\Delta/g^2.
\tag{15}
\]

Each pair has \(16n_pn_q\) real normal coordinates. It suffices to choose \(\gamma\ge128(B_0+Y_0)\), in addition to the atlas condition, because then \(g\ge2b\). The dependence of \(B_0\) on \(\gamma^{-1}\) is harmless: increasing \(\gamma\) decreases \(B_0\), and a sufficiently large multiple of \(1+R+K\) satisfies both requirements.

The actual ordinary slice operator obeys the Dirichlet form comparison

\[
\boxed{
H_j^D\succeq
\left[
\frac1{2N}(-\Delta_B-\Delta_Y)
+\frac N2\sum_{p<q}\nu_{pq}^2|Y_{pq}|^2
+F(C)
\right]^D-E.
}
\tag{16}
\]

This uses the flat tangent metric in (8), the established geometric density bound, and arbitrary-cutoff fiber compression. All actual fermionic charge terms belong to the nonnegative eliminated square. The positive scalar mass may be dropped. No independent fast singlet space is introduced.

Write \(Z_j(\tau)=\operatorname{Tr}e^{-\tau H_j^D}\). After (16), enlarge its comparison domain to the product of the bounded block-diagonal domain and the full fixed normal plane. Dirichlet min–max justifies this enlargement for the total comparison form and its constant fermion operator. Denote the scalar free Dirichlet heat trace on the bounded block-diagonal domain by \(Z_B(\tau)\). The oscillator trace is then exact. With \(w_{pq}=n_pn_q\),

\[
\boxed{
\begin{aligned}
\log Z_j(\tau)
\le{}&\log Z_B(\tau)+8h\log2+\tau E+4\tau b\Delta\\
&+\sum_{p<q}16w_{pq}
\log\left(
\frac{1+e^{-\tau r_{pq}}}{1-e^{-\tau\nu_{pq}}}
\right).
\end{aligned}
}
\tag{17}
\]

The vacuum debt is exactly \(4\tau b\Delta\): the bosonic vacuum energy is \(8\sum_{p<q}w_{pq}(r_{pq}-b)\), and the constant fermionic ground energy is \(-8\sum_{p<q}w_{pq}r_{pq}\). Thus the contribution involving the center gaps cancels before taking any estimate. There is no term proportional to \(\sum w_{pq}r_{pq}/g^2\).

## Intermediate temperature

Choose once and for all

\[
0<t_0\le\min\{\beta_-,1\},
\qquad
\boxed{\tau=t_0/\sqrt M.}
\tag{18}
\]

Equations (13)–(15) give

\[
\tau\nu_{pq}\ge t_0\gamma/2,
\qquad
\tau E+4\tau b\Delta
\le
\left[328t_0(B_0+Y_0)+t_0C_\delta/\gamma^2\right]N^2.
\tag{19}
\]

Since \(r_{pq}\ge\nu_{pq}\), the thermal product in (17) has logarithm at most

\[
8\Delta\log\coth(t_0\gamma/4)
\le C_{t_0,\gamma}N^2.
\tag{20}
\]

The block-diagonal dimension is exactly

\[
\sum_p9(n_p^2-1)+9(M-1)=9h.
\tag{21}
\]

All these coordinates have bounded operator width \(B_0\). The ordinary free Dirichlet heat bound is the Euclidean volume times the free diagonal kernel. For a rank-\(n_p\ge2\) traceless block, its coordinate domain lies in a ball of radius \(6B_0\sqrt{n_p}\); relative block centers lie in a trace-metric ball of radius \(3B_0\sqrt N\). The rank-dependent factor is extensive because

\[
\sum_p n_p^2\log(N/n_p)\le N^2/\mathrm e.
\tag{22}
\]

At fixed \(t_0\), these volume estimates cost \(C_{B_0,t_0}N^2\). Changing the free diagonal-kernel time from \(t_0\) to \(\tau=t_0/\sqrt M\) multiplies its bound by \(M^{9h/4}\). Hence

\[
\boxed{
\log Z_B(\tau)
\le C_{B_0,t_0}N^2+\frac94h\log M.
}
\tag{23}
\]

The relative center dimension was included in (21), so no additional temperature term is omitted. Combining (17), (19), (20), and (23) proves the uniform local estimate

\[
\boxed{
\log Z_j(t_0/\sqrt M)
\le C_{B_0,Y_0,t_0,\gamma}N^2+\frac94h\log M.
}
\tag{24}
\]

Condition (2) makes this \(O(N^2)\). No connected slow heat theorem or varying-fiber Gaussian operator envelope is used; the bounded slow coordinates are traced ordinarily, and the fixed oscillator and original constant Clifford operator are traced together.

## Warming before localization

For the nonnegative physical Dirichlet operator, spectral monotonicity at \(\tau\le\beta\) gives

\[
\operatorname{Tr}_{\rm phys}e^{-\beta H_{N,s,\mathcal O}^D}
\le
\operatorname{Tr}_{\rm phys}e^{-\tau H_{N,s,\mathcal O}^D}.
\tag{25}
\]

Only after (25), apply the convolved atlas partition and its one-copy chart-fiber isometry. The exact physical IMS formula followed by min–max gives

\[
\operatorname{Tr}_{\rm phys}e^{-\tau H_{N,s,\mathcal O}^D}
\le e^{\tau E_{\rm IMS}}\sum_{j=1}^{J_M}Z_j(\tau).
\tag{26}
\]

Now (2), (11), (12), and (24) prove (6). The localized ordinary comparison operators can have negative eigenvalues. Their heat traces were never warmed individually; the positivity used in (25) belongs to the original physical Dirichlet operator.

The order of these steps also distinguishes (6) from an unsupported estimate for
\(\operatorname{Tr}(\chi^2e^{-\beta H_{N,s}})\). Replacing the latter by the Dirichlet heat trace on the support of \(\chi\) has the wrong inequality direction. A use inside a larger full-space heat argument needs a valid global comparison retaining its complement. This theorem does not supply that additional step.

## Balanced block regime

Suppose \(\max_p n_p\le L N/M\) with fixed \(L\). Then

\[
h\le LN^2/M-1,
\qquad
h\log(\mathrm e+M)
\le LN^2\frac{\log(\mathrm e+M)}M
\le C_LN^2.
\tag{27}
\]

Thus every such balanced profile satisfies (2). Equal blocks have exactly \(h=N^2/M-1\); rounding the ranks to adjacent integers permits \(L=2\) for every \(M\le N\). In particular one may choose \(M\asymp\sqrt{\log D}\), provided \(M\le N\), and obtain (6) with raw widths fixed and minimum gap \(G\ge2\gamma M\). There is no extra condition \(G^2\gtrsim\sqrt M D\) or \(G^2\gtrsim D\) in this affine theorem.

The value of \(M\) was fixed before the warming step. Different rank profiles with this same \(M\) are already covered. A union containing widely different block counts cannot use a different \(\tau\) inside each local heat term after (25); it needs one common warming time or an independently justified physical decomposition. The present statement neither assumes nor proves such a decomposition. It also does not cover unbounded raw internal width or an unrestricted buffer.
