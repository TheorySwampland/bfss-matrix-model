# Cold separated block heat

A complete separated-block chart with bounded internal and normal operator widths has an actual ordinary local heat bound, even when its retained internal color dimension is extensive. After the physical chart compression, the exact graph kinetic energy can be lowered to a scalar coefficient, and the original quartic potential controls a fixed scalar-center oscillator. Tracing that oscillator together with the original constant center Yukawa term retains the vacuum cancellation.

The only large-center cost is the explicit weighted sum of pair gaps multiplied by the small metric loss. If that weighted sum is \(O(N^2D)\) and the squared minimum gap is at least a constant times \(D\), the local trace is at most \(e^{C_{K,\beta}N^2}\). The theorem applies to one fixed reference-center patch. Global center variation is handled by a separate patch count and localization budget, not by factorizing a varying fermion operator.

The later [fixed affine cold atlas](fixed-affine-cold-atlas.md) eliminates this metric loss for the same complete separated-block geometry. Its oscillator comparison has only the additive-width vacuum debt and requires no weighted-gap bound. The calculation below records the earlier moving-chart estimate.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. Inputs are [cold block potential](cold-block-potential.md), the actual geometry of [moving core Coulomb chart](moving-core-coulomb-chart.md), [moving graph density Hessian](moving-graph-density-hessian.md), [graph metric density reduction](graph-metric-density-reduction.md), and [chart fiber compression](chart-fiber-compression.md). Their established statements are used in their stated chart domains. This new deduction has not undergone independent review.

## Actual bounded chart

Let \(N=\sum_{p=1}^k n_p\), with \(k\ge2\), and fix a traceless scalar-center tuple

\[
C_I=\bigoplus_pc_{p,I}I_{n_p},
\qquad
r_{pq}=|c_p-c_q|\ge g>0.
\]

Select every cross-block color direction. Put

\[
\Delta=N^2-\sum_pn_p^2,
\qquad h=\sum_pn_p^2-1,
\qquad
W=\sum_{p<q}n_pn_qr_{pq}.
\tag{1}
\]

There is no buffer or retained offblock near field. Write the actual slice point as

\[
X=C+B+Y,
\qquad B\text{ block diagonal},
\qquad Y\text{ offblock},
\qquad G_{C+B}^*Y=0,
\]

with the original total trace constraint and the uniform widths

\[
\max_I\|B_I\|_{\rm op}<K_B,
\qquad
\max_I\|Y_I\|_{\rm op}<K_Y.
\tag{2}
\]

The block traces of \(B\) are included in (2). Thus all center displacement within this chart is bounded relative to the fixed tuple \(C\).

Use the fixed scalar normal coordinate \(z=P_CY\), where \(P_C\) projects onto \(\ker G_C^*\) inside the offblock tuple space. The actual graph is

\[
Y=z+U_C\sigma(B,z),
\qquad
\sigma=-(G_{C+B}^*U_C)^{-1}G_{C+B}^*z,
\qquad
\chi(B,z)=C+B+Y.
\tag{3}
\]

Assume an injective group-chart patch with the uniform normalized determinant margin required in the geometric input notes. It suffices to take the ratios \(K_B/g,K_Y/g\) and the group-coordinate width below fixed sufficiently small numerical constants. All constants below depend only on those fixed margins, the widths, and the displayed temperature range; they do not depend on ranks or the largest center gap.

The result concerns the ordinary target slice space after physical chart compression. It retains the complete original fermion module \(\mathscr F_N\), of dimension \(2^{8(N^2-1)}\). A compatible residual constraint can then be dropped to obtain the ordinary heat upper bound. No independently neutral fast factor is used.

## Metric and density

The graph derivative \(J=D\sigma\) has the actual bounds

\[
\|J_z\|\le\frac{6K_B}{g-6K_B},
\qquad
\|J_B\|\le\frac{6K_Y}{g-6K_B},
\qquad
\|J\|^2\le\alpha^2
:=\frac{36(K_B^2+K_Y^2)}{(g-6K_B)^2}.
\tag{4}
\]

The graph metric is \(q=I+J^*J\). Define

\[
a=(1+\alpha^2)^{-1},
\qquad q^{-1}\succeq aI,
\qquad 1-a\le\alpha^2.
\tag{5}
\]

The moving-density and metric-reduction estimates give a physical scalar cost

\[
E_{\rm geom}\le C_{\rm geom}\frac{\Delta}{g^2}.
\tag{6}
\]

Here their local core rank is \(N\), their eliminated dimension is \(\Delta\), and the kinetic coefficient is \(1/(2N)\). The arbitrary-cutoff fiber compression introduces only a nonnegative extra derivative term. Its ambient IMS cost remains part of the supplied chart-localization budget.

Consequently the compressed local form on its actual Dirichlet support obeys

\[
H_{\rm chart}^D\succeq
\left[
\frac a{2N}(-\Delta_B-\Delta_z)
+V_N(C+B+Y(B,z))+F(C+B+Y(B,z))
\right]^D-E_{\rm geom}.
\tag{7}
\]

The complete eliminated Gauss square was positive before obtaining (7). All fermionic and retained orbital charge terms were included in that square. Formula (7) is therefore an actual kinetic lower form, rather than a proposed product decomposition of the original physical Hilbert space.

## Original potential and Yukawa term

Put

\[
\varepsilon_B=6K_B/g,
\qquad
\kappa_B=(1-\varepsilon_B^2)^{-1},
\qquad
b=64(K_B+K_Y)\kappa_B.
\tag{8}
\]

The cold-potential theorem proves, provided \(g\ge b\),

\[
\boxed{
V_N(C+B+Y(B,z))
\ge\frac N2\sum_{p<q}(r_{pq}-b)^2|z_{pq}|^2.
}
\tag{9}
\]

A pair has \(16n_pn_q\) real normal coordinates in this formula. The proof uses \(L_CY=L_Cz\) and the weighted projection bound
\(\sum r_{pq}|Y_{pq}|^2\le\kappa_B\sum r_{pq}|z_{pq}|^2\). It requires no operator-norm bound on the projected coordinate \(z\). No negative quartic scalar is needed in (9); dropping the internal quartic is legitimate because this theorem retains all bounded internal coordinates through their free kinetic and volume estimate.

For the Yukawa term, full Clifford diagonalization gives

\[
\|F(Z)\|
\le4\sum_I\operatorname{Tr}_{\rm ad}|\operatorname{ad}Z_I|
\le8N\sum_I\operatorname{Tr}|Z_I|.
\tag{10}
\]

The second inequality follows by diagonalizing each Hermitian \(Z_I\) and using \(\sum_{u,v}|\lambda_u-\lambda_v|\le2N\sum_u|\lambda_u|\). With \(Z=B+Y\), (2) yields the actual operator floor on the entire original fermion module,

\[
\boxed{
F(C+B+Y)\succeq F(C)-72N^2(K_B+K_Y)I.
}
\tag{11}
\]

Thus (7)–(11) prove

\[
\boxed{
H_{\rm chart}^D\succeq
\left[
\frac a{2N}(-\Delta_B-\Delta_z)
+\frac N2\sum_{p<q}(r_{pq}-b)^2|z_{pq}|^2
+F(C)
\right]^D-E,
\quad
E=E_{\rm geom}+72N^2(K_B+K_Y).
}
\tag{12}
\]

An unchanged positive scalar mass regulator may be dropped in this lower bound. No additive energy subtraction is made from the original Hamiltonian.

## Exact oscillator trace

Define

\[
\nu_{pq}=\sqrt a\,(r_{pq}-b).
\tag{13}
\]

Assume from now on \(g\ge2b\), \(a\ge a_0>0\), and \(\beta\sqrt{a_0}g/2\ge b_0>0\). The comparison domain in (12) need not factor. Enlarge it to the product of the bounded block-diagonal domain and the full fixed normal plane. Dirichlet min–max permits this enlargement for the scalar comparison oscillator and its constant fermion operator.

The fast center Yukawa ground energy is \(-8W\). Its fermionic excitation frequencies are \(r_{pq}\), each with occupation multiplicity \(16n_pn_q\). The untouched internal and relative block-center fermions contribute \(2^{8h}\). Direct oscillator and Clifford traces give

\[
\boxed{
Z_{\rm fast}(\beta)
=2^{8h}
\exp\!\left[8\beta\sum_{p<q}n_pn_q(r_{pq}-\nu_{pq})\right]
\prod_{p<q}
\left(
\frac{1+e^{-\beta r_{pq}}}
{1-e^{-\beta\nu_{pq}}}
\right)^{16n_pn_q}.
}
\tag{14}
\]

The vacuum factors have been combined before estimating them. Since \(\nu_{pq}\le r_{pq}\), the logarithm of the product is at most

\[
\sum_{p<q}16n_pn_q
\log\coth\left(\frac{\beta\nu_{pq}}2\right)
\le C_{b_0}\Delta.
\tag{15}
\]

The remaining vacuum debt is exactly

\[
\begin{aligned}
8\sum_{p<q}n_pn_q(r_{pq}-\nu_{pq})
&=8(1-\sqrt a)W+4\sqrt a\,b\Delta\\
&\le8(1-a)W+4b\Delta.
\end{aligned}
\tag{16}
\]

Only the weighted gap sum \(W\) occurs. A largest-gap bound has not been multiplied by the full color dimension.

## Bounded block-diagonal heat

Decompose each block as
\(B_{p,I}=B^0_{p,I}+u_{p,I}I_{n_p}\), with \(\operatorname{Tr}B^0_{p,I}=0\) and \(\sum_pn_pu_p=0\). Equation (2) implies

\[
\|B^0_{p,I}\|_{\rm op}\le2K_B,
\qquad |u_{p,I}|\le K_B,
\qquad
\sum_pn_p|u_p|^2\le9NK_B^2.
\tag{17}
\]

This is an orthogonal decomposition in the trace metric. The internal dimension in a block of rank \(n\ge2\) is \(d_n=9(n^2-1)\). The internal domain lies in a Euclidean ball of radius \(6K_B\sqrt n\). The Dirichlet free heat kernel is bounded on the diagonal by \((N/(2\pi a\beta))^{d_n/2}\). Combining this with \(\operatorname{Vol}B_d(R)\le(2\pi eR^2/d)^{d/2}\) gives

\[
Z_{B^0,n}(\beta)
\le\left(\frac{C N K_B^2}{a\beta n}\right)^{9(n^2-1)/2}.
\tag{18}
\]

At \(n=1\) there are no internal coordinates and the factor is one. The rank dependence is extensive because

\[
\sum_pn_p^2\log\frac N{n_p}
=N^2\sum_px_p^2\log\frac1{x_p}
\le\frac{N^2}{e},
\qquad x_p=n_p/N.
\tag{19}
\]

Indeed \(x\log(1/x)\le1/e\) and \(\sum_px_p=1\).

The relative block-center dimension is \(d_c=9(k-1)\). In its trace-orthonormal coordinates, (17) is a ball of radius \(3K_B\sqrt N\). Its free heat is bounded by

\[
Z_u(\beta)
\le\left(\frac{C N^2K_B^2}{a\beta d_c}\right)^{d_c/2}.
\tag{20}
\]

Since \(d_c\le9(N-1)\), its logarithm is \(O_{K_B,\beta,a_0}(N^2)\). A base smaller than one in either volume estimate may be replaced by a larger one. Thus the complete bounded block-diagonal contribution satisfies

\[
\boxed{
\log Z_B(\beta)\le C_{K_B,\beta,a_0}N^2,
}
\tag{21}
\]

uniformly over all block partitions. No \(N^2\log N\) term is produced by an extensive internal dimension.

## Local heat theorem

Combining (12), Dirichlet min–max, and (14)–(21) proves the actual local bound

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H_{\rm chart}^D}
\le\beta E+C_{K_B,\beta,a_0,b_0}N^2
+8\beta(1-a)W+4\beta b\Delta.
}
\tag{22}
\]

The constants are uniform for \(\beta\) in a compact positive interval satisfying the displayed gap condition. For fixed \(K_B,K_Y\) and uniform chart margins, (4)–(8) imply the simpler form

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H_{\rm chart}^D}
\le C_{K_B,K_Y,\beta}N^2
+C\beta\frac{K_B^2+K_Y^2}{g^2}\,W.
}
\tag{23}
\]

All original fermions and all bounded block-diagonal coordinates have been retained. No connected slow heat theorem, slow singlet projection, or fermion vacuum compression is used.

If the fixed centers satisfy \(\sum_pn_p|c_p|^2\le ND^2\), then

\[
\sum_{p<q}n_pn_qr_{pq}^2
=N\sum_pn_p|c_p|^2\le N^2D^2,
\qquad
W\le N^2D/\sqrt2.
\tag{24}
\]

Consequently \(g^2\ge cD\) makes the second term of (23) \(O_{K_B,K_Y,\beta,c}(N^2)\). This is the announced cold local heat theorem for complete separated blocks. It allows a fixed number of balanced giant blocks and an extensive number of bounded internal directions.

## Center patch and global scope

Every application above uses one fixed reference tuple \(C\), and includes its bounded center displacement in \(B\). It does not replace a variable matrix \(F(C(u))\) by a constant over a large center region.

A weighted center ball of radius \(\sqrt N D\) can be covered by bounded-displacement patches with count at most

\[
\exp(CN^2)\left(1+\frac D{K_B}\right)^{9(k-1)},
\tag{25}
\]

for fixed positive \(K_B\). One elementary construction uses the first \(k-1\) centers as coordinates, omitting a block of largest rank and fixing its center by the trace constraint. The bound \(|c_p|\le D\sqrt{N/n_p}\) and a mesh of size \(cK_B/k\) in each independent center coordinate keep every induced displacement \(O(K_B)\). The extra polynomial factors in \(N\) contribute only \(O(k\log N)\le O(N^2)\) to the logarithm. The gap margin and weighted sum must be retained after these bounded displacements.

This count is separate from a partition's derivative cost. If a compatible chart atlas and ambient IMS budget are supplied, the chart-fiber compression theorem combines the ordinary traces (22); an \(e^{CN^2}\) chart multiplicity and scalar localization debt remain extensive. Formula (25) records only the additional center-radius dependence. The local result does not assert coverage of configurations with unbounded internal width, incomplete cross-block separation, or a retained unrestricted buffer.

The mass regulator has remained positive throughout. The normal comparison was traced by its oscillator kernel and constant Clifford spectrum, rather than by a free kinetic trace that discards the vacuum cancellation. Domain enlargement was used only after the total lower form comparison, so no Gaussian Loewner envelope was asserted for a Dirichlet heat semigroup.
