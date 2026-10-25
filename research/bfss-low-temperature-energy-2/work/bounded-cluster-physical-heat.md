# Bounded cluster physical heat

The cold oscillator comparison and the variable-width atlas give an actual physical heat theorem for a bounded number of separated clusters with bounded internal and offcell row widths. Cluster ranks may be extensive. The center radius contributes only through the finite number of center coordinates; the internal matrix coordinates cost an extensive exponential.

The later [fixed affine cold atlas](fixed-affine-cold-atlas.md) strengthens this result by preserving the exact flat slice kinetic coefficient. Its theorem removes the condition \(g^2\ge cD\) below; the minimum gap need only exceed a fixed width and temperature threshold. The moving-chart theorem recorded here remains valid under its stated assumptions.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This deduction composes [cold block potential](cold-block-potential.md), [cold separated block heat](cold-separated-block-heat.md), [variable width raw atlas](variable-width-raw-atlas.md), and the exact physical [chart fiber compression](chart-fiber-compression.md). It has not undergone independent review. No claim of global shell coverage is made.

## Physical target

Fix positive constants \(R,U,c_0,C_0\), an integer \(s_0\), and a compact inverse-temperature interval \([\beta_0,\beta_1]\subset(0,\infty)\). Let \(D\ge1\). Consider a gauge-invariant open region \(\Omega\) with

\[
|X|\le\sqrt N D.
\tag{1}
\]

Suppose every point can be conjugated into a raw tuple

\[
X=C+B+Y,\qquad
C_I=\bigoplus_{p=1}^{s}c_{p,I}I_{n_p},\qquad
N=\sum_p n_p,\qquad 2\le s\le s_0,
\tag{2}
\]

where \(B\) is block diagonal, \(Y\) is offblock, and

\[
\sum_pn_pc_p=0,\qquad
\sum_pn_p|c_p|^2\le C_0ND^2,
\qquad
\max_I\|B_I\|_{\rm op}\le R/2.
\tag{3}
\]

Use the actual row condition

\[
\sqrt{s}\max_p
\|(P_pY_1,\ldots,P_pY_9)\|_{\rm op}\le U.
\tag{4}
\]

No horizontality is assumed for these raw representatives. Every cross-block pair is separated:

\[
r_{pq}=|c_p-c_q|\ge g(D),\qquad
g(D)^2\ge c_0D,
\qquad
g(D)\ge G_0.
\tag{5}
\]

Here \(G_0\) is a fixed sufficiently large constant depending on the displayed width and temperature constants. In particular, take \(G_0\ge\max\{576R,60000U\}\), and increase it if needed for the oscillator gap condition below. The configuration has no unrestricted buffer. Conditions (1)–(5) are geometric hypotheses on the actual physical region; they are not consequences of a small Hilbert–Schmidt distance to the commuting cone.

## Finite atlas

Round the scalar centers on the fixed grid of side \(R/12\), and subtract their rank-weighted rounding mean. The variable-width atlas proves that each center moves by at most \(R/4\), every pair gap changes by at most \(R/4\), and the diagonal width becomes at most \(3R/4<R\). The transformed tuple therefore lies in a raw target with widths \(R,U\). Use

\[
\rho=g(D)/2.
\tag{6}
\]

All cross-block pairs remain selected. Exact unitary alignment of the block projectors and finite rank/center labels produce a family with

\[
\log J\le C_{s_0}\left[\log(N+1)+\log(\mathrm e+D/R)\right]+C_{s_0,C_0}.
\tag{7}
\]

The row condition is unchanged by blockwise unitary alignment. The common convolution radius can be chosen as

\[
k=\frac1{100}\min\{R,U/\sqrt{s_0},D\}.
\tag{8}
\]

Both ordinary-image support and target-saturation margins hold. The convolved gauge partition has physical IMS cost

\[
\Lambda_{\rm IMS}\le CN^2
\left(R^{-2}+s_0U^{-2}+D^{-2}\right)
\le C_{R,U,s_0}N^2.
\tag{9}
\]

Each outer intrinsic slice retains widths

\[
K_B=3R+729U^2/\rho\le3R+0.0243U,
\qquad K_Y=30U,
\tag{10}
\]

uniformly in \(D\) and rank. Its fixed reference center is traceless, with weighted radius at most \(\sqrt{C_0N}D+C\sqrt N R\). Thus no local comparison silently enlarges the internal coordinates to width proportional to the growing gap.

## Cold trace

The exact physical compression gives an isometry into one ordinary slice space for each finite label. All original fermions remain. The complete eliminated Gauss momentum is a positive square before it is dropped, and arbitrary convolved cutoffs add only a nonnegative normalized-fiber derivative term after their ambient IMS cost has been paid.

The cold local theorem applies on each outer slice. If

\[
W_j=\sum_{p<q}n_pn_qr_{pq}^{(j)}
\tag{11}
\]

is the weighted sum for its fixed rounded reference, it gives

\[
\log Z_j(\beta)
\le C_{R,U,\beta_0,\beta_1}N^2
C\beta\frac{K_B^2+K_Y^2}{\rho^2}W_j.
\tag{12}
\]

The moving-density debt is included in (12). The potential estimate reduces each normal frequency only by a bounded additive width correction. The kinetic metric loss is \(O((K_B^2+K_Y^2)/\rho^2)\), and (12) retains its complete weighted vacuum debt. The oscillator and constant center Yukawa traces are combined before any estimate, so the large scalar-center zero-point energy has not been discarded.

The weighted radius bound and Cauchy–Schwarz give

\[
W_j\le C_{C_0,R}N^2D.
\tag{13}
\]

Equations (5)–(6) therefore bound the second term in (12) by \(CN^2\). Applying isometric min–max at the original \(\beta\), and then (7), (9), proves

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}e^{-\beta H_0^{\Omega,D}}
\le CN^2+C_{s_0}\log(\mathrm e+D/R).
}
\tag{14}
\]

The superscript \(D\) on the operator denotes Dirichlet realization. Constants are uniform on the fixed temperature interval and depend on the geometric constants in (1)–(5). The factor \(\log(N+1)\) in (7) has been absorbed into \(CN^2\). In particular, no \(N^2\log D\) cost comes from an extensive internal color dimension.

For an original positive scalar regulator \(M_\mu\) with \(M_\mu\ge m_D\) on the source region, the same form comparison gives

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}e^{-\beta(H_0+M_\mu)^{\Omega,D}}
\le-\beta m_D+CN^2+C_{s_0}\log(\mathrm e+D/R).
}
\tag{15}
\]

No temperature change is used in (14)–(15). A single bounded block can also be included as a separate region: its full Yukawa norm is \(O_R(N^2)\), and the ordinary free Dirichlet heat-volume estimate on its bounded internal matrix ball is \(e^{C_{R,\beta}N^2}\).

## Coverage boundary

Balanced giant blocks at large mutual distance satisfy the radius and gap relation in (5) when their internal and normal widths are fixed. These configurations can have an extensive fraction of exactly coincident reference roots, so the result complements the dense and capped-logarithm heat classes. It also makes the bounded-width two-block example in [adaptive warm radius](adaptive-warm-radius.md) compatible with an actual physical atlas; that example may alternatively use its smaller fermion floor.

The bounded block count controls the row conversion and cold IMS cost. If only an offcell operator width is known, it implies row width at most \(3\sqrt{s_0}\) times that width, which is still a fixed constant here. An unbounded number of blocks requires its own row and localization budget. Most importantly, blocks with an internal radius growing with \(D\) are outside (3); this theorem does not replace their quantum dynamics by a fixed-volume factor or establish the global shell estimate.
