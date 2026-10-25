# Convolved gauge chart partition

A finite family of thick ordinary gauge-chart images admits a complete orbit-averaged partition with ambient IMS cost \(CN^3/k^2\), hence physical cost \(CN^2/k^2\). The construction has no dependence on small orbit-coverage probabilities, overlap multiplicity, or the number of group orientations. Its cutoffs need not factor into group and slice functions.

For the moving core chart, raw ordinary tubes supply both required thickness margins with \(k\) of order \(\rho/\sqrt m\), where \(m\) is the number of core cells. The resulting physical inner IMS cost is \(CN^2m/\rho^2\), up to a common radial-window term. Arbitrarily large buffer fields do not enter the core thickness estimate.

Together with [chart fiber compression](chart-fiber-compression.md) and the established moving-density bound, this removes the retained-slice cutoff normalization issue left by the product-cutoff construction. It does not estimate the interacting heat trace on the resulting ordinary slice. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. These deductions have not undergone independent review.

## Ordinary image hypothesis

Let \(G=SU(N)\) act orthogonally on the nine traceless Hermitian matrices. Use

\[
M(X)=\max_I\|X_I\|_{\rm op},
\qquad
B_k=\{Z:M(Z)\le k\}.
\tag{1}
\]

Take finitely many open ordinary sets \(U_1,\ldots,U_J\), each contained in an outer injective chart image \(V_j\). Put

\[
O=\bigcup_{j=1}^J G U_j.
\tag{2}
\]

Let \(\mathcal D\) be the invariant physical target. The two distinct geometric requirements are

\[
\boxed{
\overline{U_j}+B_k\subset V_j\quad(1\le j\le J),
\qquad
\mathcal D+B_k\subset O.}
\tag{3}
\]

The first keeps the smoothed cutoffs inside ordinary injective chart images. The second makes the eventual partition exactly normalized on the target. Inclusion only in the gauge saturation of \(V_j\) would not suffice for the first condition.

The sets \(U_j\) need not be images of product parameter boxes. An open raw tube inside \(V_j\) is enough, because the subsequent fiber compression permits arbitrary chart-supported cutoffs.

## Orbit-normalized seed

Use Haar measure of mass one and define

\[
A_0(X)=\sum_{j=1}^J\int_G1_{U_j}(gX)\,dg.
\tag{4}
\]

The function is invariant and measurable. It is positive at every point of \(O\): if one group element carries \(X\) into an open \(U_j\), a neighborhood of that element does so as well, and has positive Haar measure. It vanishes outside \(O\). No lower bound on its positive values is assumed.

Set

\[
p_j(X)=
\begin{cases}
1_{U_j}(X)/A_0(X),&X\in O,\\
0,&X\notin O,
\end{cases}
\quad 1\le j\le J,
\qquad
p_0(X)=1_{O^c}(X).
\tag{5}
\]

These nonnegative seeds satisfy the exact pointwise orbit identity

\[
\boxed{\sum_{j=0}^J\int_Gp_j(gX)\,dg=1.}
\tag{6}
\]

Although \(p_j\) may be unbounded, each is locally integrable. Indeed, every compact set lies inside an invariant Hilbert–Schmidt ball \(K\) of finite volume. Haar invariance and Tonelli give

\[
\sum_{j=1}^J\int_Kp_j(X)\,dX
=\int_K\sum_{j=1}^J\int_Gp_j(gX)\,dg\,dX
=|K\cap O|\le|K|.
\tag{7}
\]

Thus a tiny \(A_0\) creates neither a local integrability problem nor a large total seed mass in an invariant compact region.

## Invariant smoothing kernel

Choose an even, invariant probability density \(\gamma\), supported in \(B_k\), with finite Fisher information

\[
F_\gamma:=\int\frac{|\nabla\gamma|^2}{\gamma}
\le C\frac{N^3}{k^2}.
\tag{8}
\]

The integrand is zero on the zero set of \(\gamma\). The compact Gaussian construction in [operator tube IMS partition](operator-tube-ims-partition.md) supplies such a kernel: its Gaussian variance is a numerical constant times \(k^2/N\), and its operator-norm cutoff has gradient at most \(C/k\). That note uses \(\int|\nabla\sqrt\gamma|^2=F_\gamma/4\).

The kernel can be taken bounded with bounded first weak derivative and bounded \(|\nabla\gamma|^2/\gamma\), on compact support. Smooth approximation within a support margin is also possible; an invariant compact smoothing convolution does not increase Fisher information.

Define

\[
a_j=\gamma*p_j,\qquad \chi_j=\sqrt{a_j},
\qquad 0\le j\le J.
\tag{9}
\]

Local integrability in (7) makes these convolutions finite. Invariance of \(\gamma\), (6), and Tonelli imply

\[
\boxed{\sum_{j=0}^J\int_G\chi_j(gX)^2\,dg=1}
\tag{10}
\]

everywhere. Moreover,

\[
\chi_0^2=\gamma*1_{O^c},
\qquad
\chi_0=0\ \text{on }\mathcal D,
\qquad
\operatorname{supp}\chi_j\subset\overline{U_j}+B_k\subset V_j
\quad(j\ge1).
\tag{11}
\]

The second condition in (3) proves the vanishing of \(\chi_0\). The first proves support inside the ordinary chart where its exact change of coordinates is available.

## Pointwise averaged Fisher bound

Convolution differentiation and Cauchy–Schwarz give, where \(a_j(X)>0\),

\[
\frac{|\nabla a_j(X)|^2}{a_j(X)}
\le\int p_j(Z)
\frac{|\nabla\gamma(X-Z)|^2}{\gamma(X-Z)}\,dZ.
\tag{12}
\]

The square-root derivative extends weakly across the zero set, for example by regularizing \(\sqrt{a_j+\epsilon}\). The local integrability and bounded compact kernel permit this limit. Hence

\[
|\nabla\chi_j(X)|^2
\le\frac14
\left(p_j*\frac{|\nabla\gamma|^2}{\gamma}\right)(X).
\tag{13}
\]

The Fisher kernel is invariant because \(\gamma\) is invariant and the action is orthogonal. Averaging (13) over \(G\), summing over \(j\), and using (6) before integrating give

\[
\boxed{
\sum_{j=0}^J\int_G
|\nabla[\chi_j\circ g](X)|^2\,dg
\le\frac14F_\gamma
\le C\frac{N^3}{k^2}.}
\tag{14}
\]

There is no factor involving \(A_0^{-1}\), \(J\), or an overlap count. The normalization is exact after convolution, so no subsequent derivative of an orbit-normalizing denominator is introduced.

## Physical IMS and multiplier domain

The individual \(\chi_j\) need not have a uniform pointwise bound. This causes no difficulty on the physical form domain. For a physical wavefunction \(\Psi\), both \(|\Psi(X)|^2\) and \(|\nabla\Psi(X)|^2\) are invariant under simultaneous conjugation, with the complete unitary fermion and auxiliary representation included.

Consequently, (10) gives

\[
\sum_j\|\chi_j\Psi\|^2=\|\Psi\|^2,
\qquad
\sum_j\int\chi_j^2|\nabla\Psi|^2=\int|\nabla\Psi|^2.
\tag{15}
\]

Equation (14) similarly controls the sum of the cutoff derivative terms on physical vectors. Thus these multipliers are bounded in the required physical norm and form sums, even if they are not bounded as multiplication operators on every nonphysical \(L^2\) vector. The calculation starts on compact smooth physical functions and extends by form closure and the displayed bounds.

For a gauge-invariant Dirichlet region contained in \(\mathcal D\), the \(j=0\) localized vector vanishes. Applying continuous orbit-averaged IMS, or expanding the gradients and differentiating (10), gives

\[
\boxed{
q_H[\Psi]\ge
\sum_{j=1}^Jq_H[\chi_j\Psi]
-\frac{F_\gamma}{8N}\|\Psi\|^2.}
\tag{16}
\]

Gauge covariance makes the averaged localized form equal to the displayed form for each fixed \(j\). The potential and complete Yukawa terms are multiplication operators and satisfy the corresponding exact partition identity. No component of the gauge charge has been discarded.

The same construction can be restricted to an invariant sphere: tangential cutoff gradients are bounded by ambient gradients. The corresponding angular localization cost is therefore bounded by the same expression.

Each \(\chi_j\Psi\) is supported in the ordinary injective image \(V_j\), by (11). Apply [chart fiber compression](chart-fiber-compression.md) with this arbitrary cutoff. Conjugating each geometric Jacobian before compressing its normalized group fiber gives only a nonnegative additional fiber derivative term. Hence the full bound (16) is sufficient: there is no remaining compact slice-cutoff ratio to estimate.

## Concrete moving-core margin

Here is one common choice of constants for the moving chart. For each fixed cell and buffer profile, define a closed raw target set by

\[
\max_{p,I}\|B_{p,I}\|\le\rho/768,
\qquad
\|U_{\rm off}\|_*\le\rho/80000,
\qquad
|X|\le\sqrt N D.
\tag{17}
\]

Take the open seed

\[
U_j:\quad
\max_{p,I}\|B_{p,I}\|<\rho/384,
\qquad
\|U_{\rm off}\|_*<\rho/40000,
\qquad
|X|<\tfrac32\sqrt N D.
\tag{18}
\]

The buffer field is subject only to the common radius bound; its amplitude does not enter the core conditions. Set

\[
\boxed{
k=\min\left\{\frac{\rho}{400000\sqrt m},\frac D{12}\right\}.}
\tag{19}
\]

An ambient perturbation with \(M(\delta X)\le k\) changes the internal block width by at most \(k\), and the complete offcell row norm by at most \(3\sqrt m\,k\). For the latter, restrict each stacked spatial row to its offcell domain and use
\(\|(\delta X_1,\ldots,\delta X_9)\|_{\rm op}\le3k\).
Its Hilbert–Schmidt size is at most \(3\sqrt N k\).

The strict margins in (17)–(19) therefore give

\[
T_j+B_k\subset U_j.
\tag{20}
\]

They also imply that \(\overline{U_j}+B_k\) lies within the already proved raw solver domain

\[
\max_{p,I}\|B_{p,I}\|\le\rho/96,
\qquad
\|U_{\rm off}\|_*\le\rho/10000,
\qquad |X|<2\sqrt N D.
\tag{21}
\]

Indeed, the row norm in this enlarged seed is at most
\((1/40000+3/400000)\rho<\rho/10000\), and the other two inequalities have larger margins.

The one-far-exponential theorem in [moving core Coulomb chart](moving-core-coulomb-chart.md) carries every point of (21) into its intrinsic moving slice, with internal width below \(\rho/48\), offcell row norm below \(\rho/1000\), and one far generator of operator norm below \(1/32\). Thus (21) is contained in an outer ordinary injective chart image \(V_j\), restricted to radius \(2\sqrt N D\). No product of successive gauge exponentials is used in this inclusion.

If \(\mathcal D\subset\bigcup_jG T_j\), invariance of \(B_k\) and (20) prove
\(\mathcal D+B_k\subset\bigcup_jG U_j\). Together with (21), this supplies both requirements in (3). The strengthened constants can be obtained by tightening the fixed cell diameter and row-trimming threshold; only numerical rank-budget constants change.

The nested geometry and direct profile counting are recorded separately in [raw chart thickness](raw-chart-thickness.md). The present proof needs only a finite family and the two margins.

## Budget and consequence

Equations (8), (16), and (19) give

\[
\boxed{
\text{physical inner IMS loss}
\le C N^2\left(\frac m{\rho^2}+\frac1{D^2}\right).}
\tag{22}
\]

Thus a polylogarithmic cell count produces a polylogarithmic inner localization loss. The number of chart labels affects the eventual sum of heat traces, but not this derivative cost.

The moving geometric density estimate supplies its separate inverse-gap scalar loss, while arbitrary-cutoff fiber compression keeps one ordinary slice copy per chart. If the resulting slice comparison operators are denoted \(H_j^{\rm slice}\), their full interacting heat traces satisfy the usual conditional comparison

\[
\operatorname{Tr}_{\rm phys}e^{-\beta H}
\le
\exp\!\left[
C\beta N^2\left(\frac m{\rho^2}+\frac1{D^2}\right)
\right]
\sum_j\operatorname{Tr}e^{-\beta H_j^{\rm slice}},
\tag{23}
\]

whenever the semibounded realizations and traces are defined. Each \(H_j^{\rm slice}\) retains the original interactions and complete representation, with the established metric and geometric scalar comparison.

The inner normalization and compact slice-boundary issue are therefore closed under the concrete raw-chart margins. The remaining task is the interacting ordinary heat estimate and its composition with the finite profile count, not another orbit-multiplicity or chart-cutoff denominator bound.
