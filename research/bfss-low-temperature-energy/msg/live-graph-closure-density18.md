# Genuine Haar density closure on an explicit family

This note answers the density part of the [physical closure task](live-graph-physical-closure-task18.md), after reading the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The committed source is unchanged. The construction uses the empty slow graph, whose actual residual symmetry is the diagonal torus. It gives one nonempty invariant family with an exactly identified Haar-normalized restriction weight. No assertion about a general non-Lie slow graph follows.

There are two useful versions. The original moving normal fiber gives the genuine weight \(C_Nj_0\det V\), so the already proved ordinary determinant derivative bounds become actual density bounds. The axial slice gives \(C_NP^2\), with exactly zero density-induced scalar potential. The latter also supports the separate finite local heat theorem in the [axial calculation](live-graph-closure-example18.md). The collinear separation has a substantial regulator cost as rank grows; that limitation is quantified below.

## Moving normal family

Let \(G=SU(N)\), let \(T\subset G\) be its diagonal torus, and let every off-diagonal root be fast. Fix the traceless collinear reference

\[
D^0=(\operatorname{diag}(\lambda^0_1,\ldots,\lambda^0_N),0,\ldots,0),
\qquad \lambda^0_{i+1}-\lambda^0_i\ge r>0.
\tag{1}
\]

Choose \(0<\kappa\le1/40\) and positive \(s,\tau\) with

\[
s+\tau\le\frac{\kappa r}{8}.
\]
\[
Q=\{(D,Y):D=D^0+H,\ |H|_{\rm HS}<s,\quad
Y_{ii}=0,\ d_{ij}\cdot Y_{ij}=0,\ |Y|_{\rm HS}<\tau\}.
\tag{2}
\]

All nine diagonal matrices vary. This is a genuine open tube in the moving normal bundle; its stronger Hilbert–Schmidt cap implies the required Gram cap. Put

\[
R=r-\sqrt2s>0,\qquad r_{\rm a}\ge R,\qquad \rho(Y)\le\tau.
\tag{3}
\]

The [associated-bundle proof](live-graph-closure-angle18.md) establishes that

\[
G\times_TQ\longrightarrow\mathcal O=G\cdot\{D+Y:(D,Y)\in Q\},
\qquad [g,p]\longmapsto\operatorname{Ad}_g(D+Y)
\tag{4}
\]

is a diffeomorphism onto a nonempty bounded invariant open set. Here the torus action on \(Y\) is retained, including its action on fermions when physical states are restricted.

The global injectivity is quantitative. If \(X(p')=\operatorname{Ad}_hX(p)\) with \(p,p'\in Q\), then

\[
\|[D^0_1,h]\|_{\rm HS}<2(s+\tau),\qquad
\|\operatorname{offdiag}h\|_{\rm HS}<\frac{2(s+\tau)}r.
\tag{5}
\]

A nearest diagonal torus representative in the bi-invariant \(U(N)\) metric writes \(h=e^{iK}t\), where first variation gives \(\operatorname{diag}K=0\). Thus \(K\) is traceless and \(t\in T\subset SU(N)\). The elementary chord-to-geodesic bound and Duhamel formula give

\[
\|K\|_{\rm HS}<\frac{\sqrt2\pi(s+\tau)}r,
\qquad
\|\Omega_0K\|_{\rm HS}
\le\frac{2(s+\tau)}{1-\|K\|_{\rm op}}
<3(s+\tau)<\kappa r.
\tag{6}
\]

Both returned points therefore lie in the already proved injective weighted chart, with reference normal cap \(2\tau\). Chart injectivity forces \(K=0\) and \(p'=t\cdot p\). This proves (4) for all orbit returns, with no upper-gap assumption.

## Exact Haar cancellation

Use the product measure \(dp=dD\,dY_D\), with Euclidean measure on each moving normal fiber. Define the already computed zero-angle product Jacobian

\[
j_{\rm sl}(p)=j_0(D)\det V(p),\qquad
j_0(D)=\prod_{i<j}\omega_{ij}^2,
\]
\[
V=I+R_D^*O_Y\Omega_D^{-1}-C_Y^*C_Y,
\qquad C_Y=P_{\rm diag}O_Y\Omega_D^{-1}.
\tag{7}
\]

The matrix \(V\) is positive in determinant throughout this tube. Positivity here means \(\det V>0\); symmetry of \(V\) is not assumed.

Let \(C_N\) be the volume of \(G/T\) in its physical quotient metric and let \(d\nu\) be normalized quotient Haar measure. For a local section \(g(K)=e^{iK}\), its Maurer–Cartan form splits into fast and torus parts. The torus part acts tangentially on the slice and is removed from the angular differential by a determinant-one column operation. Therefore

\[
j_{\rm prod}(K,p)=J_{\rm flag}(K)j_{\rm sl}(p),
\qquad d\operatorname{vol}_{G/T}=J_{\rm flag}(K)\,dK=C_Nd\nu.
\tag{8}
\]

This is the actual finite-angle factorization. The full associated bundle makes its use in the full-group Haar denominator legitimate.

For an explicit smooth localizer, let \(\beta(u)=e^{-1/(1-u)}\) for \(u<1\), extended by zero for \(u\ge1\). Choose \(0<s_*<s\), \(0<\tau_*<\tau\), and a nonzero smooth flag function \(h\) supported strictly inside the weighted angle chart. Set

\[
\chi(D,Y)=\beta(|D-D^0|^2/s_*^2)\,
\beta(|Y|^2/\tau_*^2),\qquad
\eta(\operatorname{Ad}_g(D+Y))=h(gT)^2\chi(D,Y)^2.
\tag{9}
\]

The function \(\chi\) is \(T\)-invariant, so \(\eta\) is well-defined by (4). Its extension by zero is smooth and compactly supported inside the actual ambient chart. One may take \(h(e^{iK}T)=\beta(|\Omega_0K|^2/a^2)\) for any fixed \(a<\kappa r\). Write \(Q_*\) for the positive set of \(\chi\), and \(c_h=\int h^2d\nu>0\). The full Haar average and finite-angle numerator are exactly

\[
\bar\eta(D+Y)=c_h\chi(D,Y)^2,
\qquad
J_\eta(D,Y)=C_Nc_h\chi(D,Y)^2j_{\rm sl}(D,Y).
\tag{10}
\]

Consequently the genuine physical restriction weight is

\[
\boxed{W(D,Y)=C_Nj_0(D)\det V(D,Y),\qquad (D,Y)\in Q_*.}
\tag{11}
\]

Every invariant cutoff factor cancels before differentiation. No lower bound on \(c_h\), angular small-ball volume estimate, or cutoff derivative bound enters. The rank-dependent constant \(C_N\) is absorbed by the exact Hilbert-space isometry and creates no energy allowance.

## Actual density allowance

Here the accepted ordinary derivative estimates apply to the entire residual logarithmic density \(\ell=\log\det V\). Let

\[
c_*:=\frac{2\tau}{R}\le\frac14,
\qquad a_*=(1+c_*^2)^{-1},\qquad d_F=N(N-1).
\tag{12}
\]

The small tube already satisfies this condition. Since \(\|V-I\|\le c_*+c_*^2<1/2\), one has \(\|V^{-1}\|\le2\). Applying the [fast Schur estimate](live-graph-density-schur-check18.md) and [normal-horizontal estimate](live-graph-density-slow-check18.md) gives the convenient uniform bounds

\[
\frac1{4N}\sum_a|\partial_{Y_a}^2\ell|
\le\frac{18N^2}{R^2},\qquad
|\nabla_D^{\rm nor}\ell|^2\le\frac{16Nd_F}{R^2}.
\tag{13}
\]

For the first bound, the bracket in the accepted fast estimate is at most
\(72+4(4N+9)=16N+108\le70N\) for \(N\ge2\). For the second, the accepted brace is at most two when \(c_*\le1/4\). These estimates include the moving-normal connection.

Put \(P(D)=\prod_{i<j}\omega_{ij}\), so \(j_0=P^2\). On the traceless nine-vector diagonal base,

\[
\Delta_D\log P=14\sum_{i<j}\omega_{ij}^{-2}\ge0,
\qquad
\frac{\Delta_DP}{P}=\Delta_D\log P+|\nabla_D\log P|^2\ge0.
\tag{14}
\]

The coefficient fourteen follows from two endpoint derivatives of each nine-dimensional difference and \(\Delta_{\mathbb R^9}\log|d|=7/|d|^2\). Restriction to traceless diagonals has no effect because \(P\) is translation invariant.

For a physical compact smooth core state on \(G\cdot X(Q_*)\), let \(f\) be its full equivariant slice restriction and

\[
u=\sqrt{C_N}\,P\,e^{\ell/2}f.
\tag{15}
\]

This is the exact physical isometry into flat product measure. Start with the established intrinsic kinetic floor, replace its base coefficient by the constant \(a_*\), and first conjugate only by \(e^{\ell/2}\). The vertical square gives a potential
\((|\nabla_Y\ell|^2+2\Delta_Y\ell)/(8N)\), bounded below by the first term in (13). For the horizontal square, Young's inequality with \(0<\delta<1\) costs at most
\(a_*(\delta^{-1}-1)|\nabla_D^{\rm nor}\ell|^2/(8N)\).

Finally conjugate the remaining \(P^2\) measure by \(P\). The normal connection preserves fiber Lebesgue measure and acts trivially on \(P(D)\), so integration by parts adds the nonnegative potential in (14). Thus the genuine physical kinetic form obeys

\[
\boxed{
q_T[\Psi]\ge
\frac1{2N}\left(
a_*(1-\delta)\|\nabla_D^{\rm nor}u\|^2+
\|\nabla_Yu\|^2\right)
-\frac{(16+2/\delta)N^2}{R^2}\|u\|^2.
}
\tag{16}
\]

In particular \(\delta=1/2\) gives the explicit allowance \(20N^2/R^2\). Alternatively, for \(r>1\), take \(\delta=r^{-1}\). With fixed \(s\) and \(\tau=L/\sqrt r\), the full base coefficient \(a_*(1-\delta)\) tends to one and the normalized allowance is of order \(r^{-1}\). More generally the full base loss vanishes when \(\tau/R\to0\); the tube condition alone does not imply this. The fast kinetic coefficient is exactly one in both cases. This is an estimate for the actual Haar-normalized physical density on this family.

The restriction of a compact physical core state has compact support in \(Q_*\), because (4) is a global associated-bundle diffeomorphism and the torus preserves the tube radii. Hence (15) extends by zero in the actual normal fiber Dirichlet domain. The coercive inequality (16), together with bounded coefficients on the larger compact tube, passes this inclusion to the physical Dirichlet form closure. This argument concerns the actual image; it does not impose Dirichlet conditions on an unrelated maximal weighted comparator.

## Axial version with zero density cost

For the separate axial family, diagonalize only \(X_1\), order its eigenvalues, and write

\[
X_1=\operatorname{diag}\lambda,\qquad
X_\mu=\operatorname{diag}b^\mu+Y_\mu\quad(\mu=2,\ldots,9),
\qquad (Y_\mu)_{ii}=0.
\tag{17}
\]

This is an exact \(G\times_TQ_{\rm ax}\) parametrization whenever \(X_1\) has simple ordered spectrum. The eight transverse diagonal vectors vary. The triangular differential gives

\[
dX=C_NP_{\rm ax}(\lambda)^2\,d\lambda\,db\,dY\,d\nu,
\qquad P_{\rm ax}=\prod_{i<j}(\lambda_j-\lambda_i)>0.
\tag{18}
\]

The same choice \(\eta=h(\mathrm{flag})^2\chi(\mathrm{slice})^2\), with a compact \(T\)-invariant \(\chi\), gives exactly \(W=C_NP_{\rm ax}^2\). The axial slice tangent is linear and isometric, so physical gradient projection retains coefficient one in every slice direction. Moreover

\[
\Delta_\lambda P_{\rm ax}=0.
\tag{19}
\]

Indeed its Laplacian is an alternating polynomial of degree two below the minimum degree of a nonzero alternating polynomial; it must vanish. Translation invariance again allows restriction to the traceless hyperplane. Thus \(u=\sqrt{C_N}P_{\rm ax}f\) gives zero fast density potential and zero slow density potential. This axial identity is exact, not an \(O(r^{-2})\) approximation.

The [axial calculation](live-graph-closure-example18.md) gives a concrete compact localizer on the domain with adjacent gaps \(>r\), transverse diagonal bounds \(|b_i|<b\), and the whole fast Gram cap \(\rho(Y)<L/\sqrt r\). It also proves the finite local singlet heat estimate, retaining all fermions and using a scalar full-Fock bound on their fast coupling. That proof uses the axial oscillators directly; no identification of the axial fiber with the original \(d\)-normal fiber is made here.

## Rank and regulator boundary

For any ordered traceless scalar eigenvalues with adjacent gaps at least \(r\),

\[
\sum_i\lambda_i^2
=\frac1N\sum_{i<j}(\lambda_j-\lambda_i)^2
\ge\frac{r^2N(N^2-1)}{12}.
\tag{20}
\]

Therefore the fixed positive regulator obeys

\[
\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2
\ge\frac{m^2r^2N^2(N^2-1)}{24}
\tag{21}
\]

on the axial separated family. In the small moving-normal tube, Weyl's bound gives adjacent eigenvalue gaps of \(X_1\) at least \(r-2(s+\tau)\), so the same formula holds with that positive lower gap. These domains lie far out in the regulated configuration space as \(N\) grows at fixed \(m,r\).

Accordingly the vanishing normalized density allowance and finite local heat closure do not supply a planar cover, a normalized physical-pressure theorem, or the requested low-temperature energy law. They solve one explicit local density problem with its full Haar denominator. General sparse graph geometry and thermally relevant large-rank covering remain separate tasks.

## Check

The global orbit-return, finite-angle factorization, full Haar cancellation, and all twenty-one numbered displays are independently checked in the [Haar calculation](live-graph-closure-haar18.md) and the review appended to the [associated-bundle proof](live-graph-closure-angle18.md). The additional check confirms the explicit combined allowance (16), its normal-connection integration by parts, the actual domain inclusion, and the rank-dependent regulator boundary. No frozen source, status, journal, or commit has been changed.
