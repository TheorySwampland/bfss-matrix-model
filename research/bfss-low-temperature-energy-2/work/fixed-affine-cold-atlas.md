# Fixed affine cold atlas

A complete separated-block raw tube admits a one-exponential gauge chart on the fixed scalar-center Coulomb plane. The chart preserves bounded internal and normal widths and has exactly flat retained kinetic metric. Its geometric density costs \(C\Delta/g^2\), but it introduces no fractional kinetic loss and hence no weighted-gap vacuum debt \(W/g^2\).

Consequently the cold local heat bound for bounded separated blocks does not require \(g^2\gtrsim D\). A sufficiently large gap relative to the fixed widths and the temperature scale is enough, independently of the largest center separation. The conclusion concerns the stated bounded-width class, not global coverage of the BFSS shell.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This develops the fixed-slice alternative to [variable width raw atlas](variable-width-raw-atlas.md), using the established [cold block potential](cold-block-potential.md), [convolved gauge chart partition](convolved-gauge-chart-partition.md), and [chart fiber compression](chart-fiber-compression.md). The earlier moving-chart notes are unchanged. These deductions have not undergone independent review.

## Fixed normal geometry

Partition \(N=\sum_{p=1}^s n_p\), and let

\[
C_I=\bigoplus_pc_{p,I}I_{n_p},\qquad
r_{pq}=|c_p-c_q|\ge g>0,\qquad
\sum_pn_pc_p=0.
\tag{1}
\]

Select the complete cross-block color space \(E\). Its complement is block diagonal, and \(\mathcal G_C\) vanishes there. Put

\[
\Delta=\dim_{\mathbb R}E=N^2-\sum_pn_p^2,\quad
I_C=\mathcal G_C^*\mathcal G_C|_E,\quad
R_C=I_C^{-1}\mathcal G_C^*,\quad
P_C=\mathcal G_CR_C.
\tag{2}
\]

Here \(P_C\) is the vertical projection on the offblock tuple space. The fixed affine slice consists of

\[
X=C+B+Y,\qquad B\text{ block diagonal},\quad
Y\text{ offblock},\quad \mathcal G_C^*Y=0.
\tag{3}
\]

There is no moving normal condition in (3). All block-diagonal coordinates, including bounded center displacements and the original trace constraint, remain ordinary coordinates.

Use the row norm

\[
\|A\|_*=\sqrt s\max_p\|P_pA\|_{\rm op},\qquad
\|T\|_*=\sqrt s\max_p\|(P_pT_1,\ldots,P_pT_9)\|_{\rm op}.
\tag{4}
\]

For the scalar reference, the exact row bounds improve to

\[
\boxed{
\|R_CT\|_*\le g^{-1}\|T\|_*,
\quad
\|P_CT\|_*\le\|T\|_*,
\quad
\|(1-P_C)T\|_*\le\|T\|_*.}
\tag{5}
\]

Indeed, each stacked block row is composed on the right with the blockwise spatial inverse vector \(r_{pq}/r_{pq}^2\), rank-one orthogonal projection, or its orthogonal complement. Their norms are \(r_{pq}^{-1}\), one, and one. No block-count factor is introduced.

## One-exponential raw solver

Take a raw tuple

\[
X=C+B+U,\qquad
\max_{p,I}\|B_{p,I}\|_{\rm op}\le R,\qquad
u=\|U\|_*,
\qquad
\varepsilon=\frac{R+u}{g}\le\frac1{100}.
\tag{6}
\]

The offblock field \(U\) need not be horizontal. Use Hermitian far generators \(w\), with \(\mathcal G_Cw=i[w,C]\), and graph norm

\[
\|w\|_{\rm g}=\|\mathcal G_Cw\|_*+g\|w\|_*.
\tag{7}
\]

Equation (5) gives \(\|R_CT\|_{\rm g}\le2\|T\|_*\).

Write

\[
e^{iw}Xe^{-iw}
=C+B+U+\mathcal G_Cw+N(w),
\tag{8}
\]

where

\[
N(w)=
(e^{\operatorname{ad}(iw)}-1-\operatorname{ad}(iw))C
+(e^{\operatorname{ad}(iw)}-1)(B+U).
\tag{9}
\]

The fixed slice equation is exactly

\[
\boxed{w=-R_C[U+N(w)].}
\tag{10}
\]

The map \(R_C\) ignores diagonal components, so (10) is well defined on the complete retained tuple without first removing its diagonal drift.

A block-diagonal \(B\) obeys

\[
\|\mathcal G_Bw\|_*\le6R\|w\|_*.
\tag{11}
\]

For each block row, the left and right block multiplications cost at most \(3R\) each in the nine-component stacked norm. In particular, (11) uses the actual block operator width \(R\), not the generally larger row norm \(\|B\|_*\).

Let \(x=\|w\|_*\), \(z=\|\mathcal G_Cw\|_*\). The row algebra and commutator series give

\[
\|N(w)\|_*\le x e^{2x}(z+6R+2u).
\tag{12}
\]

On \(\|w\|_{\rm g}\le4u\),

\[
\|N(w)\|_*
\le24e^{8u/g}\varepsilon u<26.1\varepsilon u.
\tag{13}
\]

For two points in that graph ball, Duhamel's formula gives

\[
\|N(w)-N(v)\|_*
\le\frac{e^{8u/g}}g
[6u+6R(1+4u/g)]\|w-v\|_{\rm g}
<7\varepsilon\|w-v\|_{\rm g}.
\tag{14}
\]

For clarity, the reference remainder contributes at most
\(e^{8u/g}[\|w\|_*\|\mathcal G_C(w-v)\|_*+
\|w-v\|_*\|\mathcal G_Cv\|_*]\).
The \(B\) term contributes
\(6Re^{8u/g}(1+\|v\|_*)\|w-v\|_*\), and the \(U\) term contributes
\(2ue^{8u/g}\|w-v\|_*\). These prove (14) without a largest-center-gap estimate.

By (5), (13), the right side of (10) maps the graph ball into a ball of radius less than \(2.522u\). Its contraction factor is less than \(14\varepsilon\le0.14\). Iteration from zero therefore converges to one far generator. At the fixed point, (5), (13) give the sharper separate bounds

\[
\|w\|_*\le2u/g,\qquad
\|\mathcal G_Cw\|_*\le2u.
\tag{15}
\]

If the output is \(C+B'+Y'\), then

\[
Y'=(1-P_C)[U+N(w)_{\rm off}],
\qquad
\mathcal G_C^*Y'=0,
\qquad \|Y'\|_*\le2u.
\tag{16}
\]

## Quadratic diagonal drift

Both \(\mathcal G_Cw\) and \(\mathcal G_Bw\) are offblock. Therefore the first commutator with \(B\) contributes no diagonal drift. Using (15) in the second-order remainder gives

\[
\begin{aligned}
\|(B'-B)\|_{\max}
&\le e^{2x}\big[xz+2ux+6Rx^2\big]\\
&\le9u^2/g+25Ru^2/g^2\\
&\le10u^2/g.
\end{aligned}
\tag{17}
\]

The first norm denotes the maximum block and spatial operator norm. The row estimate on the diagonal remainder bounds it directly.

Thus the raw solver proves

\[
\boxed{
e^{iw}(C+B+U)e^{-iw}=C+B'+Y',
\quad
\|w\|_{\rm op}\le2u/g,
\quad
\|Y'\|_*\le2u,
\quad
\|B'\|_{\max}\le R+10u^2/g.}
\tag{18}
\]

There is no \(Ru/g\) diagonal term. No successive gauge exponentials or Baker–Campbell–Hausdorff replacement is used.

## Uniform affine chart

Let \(S_C=(\operatorname{ran}\mathcal G_C|_E)^\perp\), and use

\[
\Phi(w,B,Y)=e^{iw}(C+B+Y)e^{-iw},
\qquad w\in E,\quad \mathcal G_C^*Y=0.
\tag{19}
\]

The fixed spectral-chart injectivity argument applies when

\[
\|w\|_{\rm op}\le1/32,\qquad
\max_I\|B_I+Y_I\|_{\rm op}\le g/20.
\tag{20}
\]

Here the omitted block-diagonal color space has zero center inertia, so no upper center-gap bound is needed. The affine retained metric is exactly

\[
\boxed{q=1.}
\tag{21}
\]

For a physical wavefunction, the ambient gradient decomposes orthogonally into the fixed slice gradient and the normal momentum determined by complete Gauss' law. Its second square contains all retained orbital, fermionic, and auxiliary charge. Dropping it preserves the full flat kinetic coefficient \(1/(2N)\); it does not multiply that coefficient by a number smaller than one.

## Fixed-width atlas margin

For independent positive widths \(R,u\), suppose

\[
\boxed{g\ge1000(R+u).}
\tag{22}
\]

Use a raw target with block width \(R\), offblock row width \(u\), and radius at most \(\sqrt N D\). Use an open seed with widths \(2R,2u\) and radius below \(3\sqrt N D/2\). Set

\[
\boxed{k=\frac1{100}\min\{R,u/\sqrt s,D\}.}
\tag{23}
\]

An ambient perturbation of operator width \(k\) changes these three bounds by at most \(k\), \(3\sqrt s\,k\), and \(3\sqrt N k\), respectively. Thus the target's closed \(k\)-neighborhood lies strictly in the seed, while the seed's closed \(k\)-neighborhood has widths below \(3R,3u\) and radius below \(2\sqrt N D\).

Apply (18) directly to that enlarged raw seed. Condition (22) ensures the solver's hypothesis for incoming widths \(3R,3u\). Its output obeys

\[
\boxed{
K_B=3R+90u^2/g,\qquad
K_Y=6u,\qquad
\|w\|_{\rm op}\le6u/g.}
\tag{24}
\]

The row bound implies the stated normal operator width \(K_Y\). Also
\(K_B+K_Y\le3R+6.09u\), so (20) holds with a large margin. The radius is preserved by conjugation. Hence both required ordinary-image margins for the [convolved gauge chart partition](convolved-gauge-chart-partition.md) hold, using an outer affine slice with widths (24).

The resulting physical IMS cost is

\[
\boxed{
E_{\rm IMS}\le CN^2
\left(R^{-2}+s u^{-2}+D^{-2}\right).}
\tag{25}
\]

A gauge-invariant target covered by finitely many such raw tubes therefore has an actual physical atlas with this budget. The product-coordinate shape of the raw seeds is irrelevant; arbitrary cutoffs are handled by the exact fiber compression.

## Affine density floor

Write \(U_C=\mathcal G_CI_C^{-1/2}\), and let \(A_w\) denote the body exponential derivative. The exact normalized Jacobian is

\[
B_w(X)=I_C^{-1/2}U_C^*\mathcal G_XA_w|_E,
\qquad
J_w(X)=\det(I_C)^{1/2}\det B_w(X).
\tag{26}
\]

On the outer slice,

\[
\|B_w-1\|\le\zeta:=
1/32+6(K_B+K_Y)/g<0.07.
\tag{27}
\]

For each fixed \(w\), this matrix is affine in all retained coordinates. If \((e_A)\) is an orthonormal basis of \(S_C\), the output-side Casimir estimate gives

\[
\sum_A\|\partial_A B_w\|_{\rm HS}^2
\le2N\operatorname{tr}_E I_C^{-1}.
\]

The real nonsymmetric determinant identity and
\(\operatorname{tr}(M^2)\le\|M\|_{\rm HS}^2\) therefore give

\[
\boxed{
\frac1{2N}\frac{\Delta_{S_C}\sqrt{J_w}}{\sqrt{J_w}}
\ge-\frac{\operatorname{tr}_E I_C^{-1}}{2(1-\zeta)^2}
\ge-\frac{\Delta}{2(1-\zeta)^2g^2}.}
\tag{28}
\]

This is the fixed-slice calculation of [partial root Coulomb slice](partial-root-coulomb-slice.md), applied before averaging arbitrary cutoffs. It has no moving metric derivative.

After the paid ambient IMS step, arbitrary-cutoff fiber compression averages the lower bound (28) and adds a nonnegative normalized-fiber derivative term. Thus the actual ordinary target operator retains \(-\Delta_{S_C}/(2N)\), with only the scalar floor \(C\Delta/g^2\). No \(W/g^2\) kinetic vacuum debt occurs.

## Cold oscillator consequence

Set \(K_\Sigma=K_B+K_Y\) and \(b=64K_\Sigma\). Condition (22) ensures \(g\ge2b\). The fixed-plane statement of [cold block potential](cold-block-potential.md) gives

\[
V_N(C+B+Y)\ge
\frac N2\sum_{p<q}(r_{pq}-b)^2|Y_{pq}|^2.
\tag{29}
\]

The full Yukawa estimate gives

\[
F(C+B+Y)\succeq F(C)-72N^2K_\Sigma.
\tag{30}
\]

Consequently the actual compressed local form is bounded below by

\[
\boxed{
\left[
-\frac{\Delta_B+\Delta_Y}{2N}
+\frac N2\sum_{p<q}(r_{pq}-b)^2|Y_{pq}|^2
+F(C)
\right]^D
-72N^2K_\Sigma-C\Delta/g^2.}
\tag{31}
\]

All original fermions remain. The constant center Yukawa term is combined with the normal oscillator before tracing. Its oscillator frequencies are now exactly
\(\nu_{pq}=r_{pq}-b\), rather than \(\sqrt a(r_{pq}-b)\). Thus the complete vacuum debt is

\[
8\sum_{p<q}n_pn_q(r_{pq}-\nu_{pq})
=4b\Delta,
\tag{32}
\]

with no weighted sum of the center gaps.

The bounded block-diagonal free heat estimate in [cold separated block heat](cold-separated-block-heat.md) applies with kinetic coefficient one. If \(\beta g/2\) has a fixed positive lower bound, its oscillator product and (31)–(32) yield

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H_{\rm chart}^D}
\le C_{K_B,K_Y,\beta_0,\beta_1}N^2
+C\beta\Delta/g^2,
\quad \beta\in[\beta_0,\beta_1].}
\tag{33}
\]

The positive original mass regulator can be retained as a scalar source-region floor before the atlas, at the original \(\beta\). No energy subtraction or temperature change is used here.

The condition \(g^2\gtrsim D\) from the moving-metric cold theorem is absent from (33). The gap needs only to be large relative to the widths and the temperature scale. Center spread does not reappear through the determinant or the quartic estimate.

## Label count and width scaling

Fixed-width center quantization and exact block orientation alignment are unchanged from [variable width raw atlas](variable-width-raw-atlas.md). For a weighted center radius of order \(\sqrt N D\), they give

\[
\log J\le CN^2+CN\log(\mathrm e+D/R),
\tag{34}
\]

and, for at most \(s_0\) blocks,

\[
\log J\le C_{s_0}
[\log(N+1)+\log(\mathrm e+D/R)]+C_{s_0}.
\tag{35}
\]

Rounding at width scale \(R\) is absorbed into the raw diagonal bound; the minimum gap may be reduced by a bounded amount and then replaced by half its original value. There is no internal matrix net or gauge-orientation net.

For fixed \(R,u,s_0\), (25), (33), and (35) give an actual physical heat bound

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}e^{-\beta H^{\Omega,D}}
\le CN^2+C_{s_0}\log(\mathrm e+D/R),}
\tag{36}
\]

on the specified bounded-width, uniformly separated class, without a relation between \(g^2\) and \(D\). The Dirichlet superscript denotes the source-region realization.

If the input only has offblock operator width \(K\), use \(u=3\sqrt s\,K\). Then

\[
K_Y=18\sqrt s\,K,\qquad
K_B=3R+810sK^2/g,
\tag{37}
\]

and (25) becomes \(CN^2(R^{-2}+K^{-2}+D^{-2})\). In particular, the internal outer width stays bounded when \(g\ge c s\) and \(R,K\) are fixed. The normal width grows like \(\sqrt s\); any subsequent temperature or occupation estimate must retain that dependence rather than treating it as a fixed constant.

The theorem still assumes complete cross-block separation and bounded raw widths. It does not cover an unrestricted buffer, incomplete far pairs, or blocks whose internal operator radius grows without control. The improvement is the removal of the unnecessary moving-metric vacuum debt for this fixed scalar-center class.
