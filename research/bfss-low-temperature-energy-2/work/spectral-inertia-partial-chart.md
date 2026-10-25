# Spectral inertia partial chart

A Hilbert–Schmidt approximation by a commuting cloud controls how many eigenvalues of the actual noncommuting orbit inertia are small. A complete spectral cutoff of that actual inertia then supplies partial Coulomb charts that are uniformly injective, with constants independent of rank and of the reference tuple's largest norm. The same charts retain the physical kinetic and density comparison from [partial root Coulomb slice](partial-root-coulomb-slice.md).

The remaining covering issue is specific: the argument proves a uniform Hilbert–Schmidt ball lies in each chart image, but does not prove the corresponding operator-norm ball does. Thus an efficient operator-norm net cannot yet be declared a chart cover. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. All bounds below are derived directly; these deductions have not undergone independent review.

## Actual inertia count

Let \(V=\mathfrak{su}(N)^9\), \(q=N^2-1\), and

\[
\mathcal G_Xv=([v,X_I]_R)_I,
\qquad \mathcal I_X=\mathcal G_X^*\mathcal G_X.
\tag{1}
\]

The trace-metric Casimir identity gives the exact perturbation size

\[
\boxed{\|\mathcal G_Y\|_{\rm HS}^2=2N|Y|^2.}
\tag{2}
\]

Here the Hilbert–Schmidt norm on the left is that of the map \(\mathfrak g\to V\), whereas \(|Y|\) is the Euclidean tuple norm.

Suppose \(X=C+Y\), where \(C\) is commuting with vector eigenvalues \(c_a\). Let

\[
M_C(R)=\sum_{a\ne b}\mathbf1_{\{|c_a-c_b|<R\}}.
\tag{3}
\]

This counts real weak root directions: each unordered pair contributes two. The inertia \(\mathcal I_C\) has exactly \(N-1+M_C(R)\) eigenvalues below \(R^2\), counting the Cartan directions and any coincident colors.

For \(0<\eta<1\), the actual inertia satisfies

\[
\boxed{
\#\{\lambda(\mathcal I_X)<(1-\eta)^2R^2\}
\le N-1+M_C(R)
+\frac{2N|Y|^2}{\eta^2R^2}.}
\tag{4}
\]

To prove this, take the strong spectral space
\(E_C=\mathbf1_{[R^2,\infty)}(\mathcal I_C)\mathfrak g\).
The number of singular values of \(\mathcal G_Y|_{E_C}\) greater than \(\eta R\) is at most \(\|\mathcal G_Y\|_{\rm HS}^2/(\eta R)^2\). On their orthogonal complement in \(E_C\),

\[
\|\mathcal G_Xv\|
\ge\|\mathcal G_Cv\|-\|\mathcal G_Yv\|
\ge(1-\eta)R\|v\|.
\]

The variational characterization of singular values gives (4). Neither nearest-point stationarity nor a pointwise operator-norm bound on \(Y\) is needed.

Assume now that

\[
|Y|^2\le\varepsilon ND^2,
\qquad
M_C(R)\le A N^2(R/D)^\nu,
\qquad 0<\varepsilon\le1,
\tag{5}
\]

at the selected scale. The local density criterion in [dense cloud variance profile](dense-cloud-variance-profile.md) implies the second inequality, but only this one-scale count is needed here. Taking \(\eta=1/2\) yields

\[
\#\{\lambda(\mathcal I_X)<R^2/4\}
\le N-1+N^2\left[A(R/D)^\nu+8\varepsilon(D/R)^2\right].
\tag{6}
\]

Balance the two powers by choosing

\[
R=D\varepsilon^{1/(\nu+2)}.
\]

Then

\[
\boxed{
\#\{\lambda(\mathcal I_X)<R^2/4\}
\le d_*:=N-1+(A+8)N^2\varepsilon^{\nu/(\nu+2)}.}
\tag{7}
\]

A small right side bounds the number of soft actual gauge directions, not merely weak roots of the commuting reference. This remains a conditional density conclusion: a radius bound and commuting approximation alone do not imply (5).

## Stability under an operator-norm net

For tuples \(X,X_0\), write

\[
\|X-X_0\|_{\infty,\rm op}
:=\max_{1\le I\le9}\|X_I-(X_0)_I\|_{\rm op}.
\]

The elementary commutator estimate gives

\[
\|\mathcal G_X-\mathcal G_{X_0}\|\le
6\|X-X_0\|_{\infty,\rm op}.
\tag{8}
\]

Consequently, if \(\mathcal I_X\) has at least \(q-d\) eigenvalues at least \(r^2\), then \(\mathcal I_{X_0}\) has at least \(q-d\) eigenvalues at least \((r-6K_0)^2\) whenever
\(\|X-X_0\|_{\infty,\rm op}\le K_0<r/6\).
This follows by using the same \((q-d)\)-dimensional hard subspace in the quadratic-form variational principle.

In particular, (7) and

\[
\|X-X_0\|_{\infty,\rm op}\le R/24
\]

imply

\[
\boxed{
\#\{\lambda(\mathcal I_{X_0})<R^2/16\}\le d_*.}
\tag{9}
\]

Thus net centers need not be commuting or nearest commuting tuples. Any center close to an admissible actual configuration inherits the required large hard subspace. This is a spectral stability statement, not yet a statement that the net's operator-norm balls lie in the gauge-chart images below.

## General reference geometry

Fix an arbitrary tuple \(A\in V\) and a threshold \(r>0\). Define the complete spectral split

\[
E=\mathbf1_{[r^2,\infty)}(\mathcal I_A)\mathfrak g,
\qquad F=E^\perp,
\qquad I=\mathcal I_A|_E,
\qquad U=\mathcal G_A|_E I^{-1/2},
\qquad S=(\operatorname{ran}U)^\perp.
\tag{10}
\]

The word complete means that every eigenvector above the threshold is included. It gives three properties used below:

\[
\|\mathcal G_Av_E\|\ge r\|v_E\|,
\qquad
\|\mathcal G_Av_F\|\le r\|v_F\|,
\qquad
\mathcal G_AE\perp\mathcal G_AF.
\tag{11}
\]

The strict upper spectral bound on \(F\) can be weakened to the displayed nonstrict one. Commutativity of \(A\) and Lie closure of \(F\) are unnecessary. Also \(A\in S\), because \(\langle A,\mathcal G_Av\rangle=0\).

Consider

\[
\Phi(w,Z)=\operatorname{Ad}(e^w)(A+Z),
\qquad w\in E,
\quad Z\in S.
\tag{12}
\]

Write
\(A_w=\int_0^1e^{-t\operatorname{ad}w}\,dt\).
As in the partial-root calculation, its normalized Jacobian matrix is

\[
B_w(A+Z)=I^{-1/2}U^*\mathcal G_{A+Z}A_w|_E.
\tag{13}
\]

Spectral invariance of \(E\) gives the exact center identity

\[
I^{-1/2}U^*\mathcal G_A=P_E.
\tag{14}
\]

Therefore

\[
\boxed{
\|B_w(A+Z)-1_E\|
\le\|w\|_{\rm op}+6\|Z\|_{\infty,\rm op}/r.}
\tag{15}
\]

There is no factor \(\|A\|/r\). This proves local nonsingularity under the same dimensionless condition as before. The next argument proves injectivity on an explicit whole product domain.

## Uniform injectivity

The map (12) is injective on

\[
\boxed{
\mathcal D=
\{w\in E:\|w\|_{\rm op}\le1/32\}
\times
\{Z\in S:\|Z\|_{\infty,\rm op}\le r/20\}.}
\tag{16}
\]

The constants do not depend on \(N\), \(\|A\|\), or the largest eigenvalue of \(\mathcal I_A\).

First obtain a relative-logarithm estimate. Let \(w,v\in E\) with operator norms at most \(\delta\le1/32\), and put

\[
h=w-v,\qquad g(t)=e^{-v}e^{v+th},
\qquad u(t)=\log g(t),
\quad 0\le t\le1,
\tag{17}
\]

using the principal compact logarithm. Duhamel's formula and unitarity give

\[
\|g(t)-1\|_{\rm op}\le t\|h\|_{\rm op}\le2\delta t,
\qquad
\|u(t)\|_{\rm op}\le2\arcsin(\delta t)\le3\delta t.
\tag{18}
\]

The body derivative satisfies

\[
A_{u(t)}u'(t)=A_{v+th}h.
\]

Since \(\|A_z-1\|\le\|z\|_{\rm op}\), the inverse on the left has norm at most \((1-3\delta)^{-1}\). Thus

\[
\|u'(t)-h\|_{\rm HS}
\le\frac{4\delta}{1-3\delta}\|h\|_{\rm HS}.
\]

After integration, with \(u=u(1)\),

\[
\|u-h\|_{\rm HS}\le\eta\|h\|_{\rm HS},
\qquad \eta=\frac{4\delta}{1-3\delta}\le\frac4{29}.
\tag{19}
\]

Because \(h\in E\), this implies

\[
\|u_F\|_{\rm HS}\le\frac4{25}\|u_E\|_{\rm HS},
\qquad
\|u\|_{\rm HS}\le\frac{33}{25}\|u_E\|_{\rm HS},
\qquad \|u\|_{\rm op}\le\frac3{32}.
\tag{20}
\]

Suppose now that \(\Phi(w,Z)=\Phi(v,Z')\) for two points of (16). Then

\[
Z'-Z=(e^{\operatorname{ad}u}-1)(A+Z).
\tag{21}
\]

Let \(a=\|\mathcal G_Au_E\|\). Pair (21) with \(\mathcal G_Au_E\). Its left side vanishes because \(Z,Z'\in S\). The linear part from \(A\) is exactly \(a^2\), by the last orthogonality in (11).

The remainder after that linear part obeys

\[
\|(e^{\operatorname{ad}u}-1-\operatorname{ad}u)A\|
\le\|u\|_{\rm op}\|\mathcal G_Au\|
\le\frac3{32}\sqrt{1+(4/25)^2}\,a.
\tag{22}
\]

The first inequality follows by integrating
\((e^{t\operatorname{ad}u}-1)\mathcal G_Au\), using
\(\|e^{t\operatorname{ad}u}-1\|\le2t\|u\|_{\rm op}\).
For the second, (11) and (20) give
\(\|\mathcal G_Au_F\|\le(4/25)a\), orthogonal to the hard component.

With \(K=\|Z\|_{\infty,\rm op}\le r/20\), the remaining term satisfies

\[
\|(e^{\operatorname{ad}u}-1)Z\|
\le\|\mathcal G_Zu\|
\le6K\|u\|_{\rm HS}
\le\frac{6K}{r}\frac{33}{25}\,a.
\tag{23}
\]

The sum of the coefficients in (22)–(23) is bounded by

\[
\frac3{32}\sqrt{1+(4/25)^2}
+\frac6{20}\frac{33}{25}<\frac12.
\tag{24}
\]

Pairing with the hard vector therefore gives \(0\ge a^2/2\). Hence \(u_E=0\); (20) forces \(u_F=0\). The principal logarithm is injective on the chosen small exponential domain, so \(w=v\), and then \(Z=Z'\). This proves (16).

The proof uses the soft upper bound in (11), not just a lower bound on the selected hard eigenvalues. An arbitrary selected subspace with hard lower inertia but an uncontrolled complement would not support this argument.

## Quantitative inverse and image

The same pairing gives useful inverse estimates. For arbitrary two points of (16), let
\(d=\Phi(w,Z)-\Phi(v,Z')\).
After conjugating \(d\) by \(e^{-v}\), the right side of (21) acquires an error of norm \(|d|\). Equations (22)–(24) then imply

\[
a\le2|d|.
\]

Using (19), (11), and the integral bound
\(\|(e^{\operatorname{ad}u}-1)A\|\le\|\mathcal G_Au\|\), one obtains

\[
\boxed{
\begin{aligned}
\|w-v\|_{\rm HS}&\le\frac{58}{25r}|d|,\\
|Z-Z'|&\le4|d|.
\end{aligned}}
\tag{25}
\]

These are estimates in the ordinary Hilbert–Schmidt metrics; no upper reference norm appears.

The closed product domain (16) is compact at each finite rank, and the map is nonsingular in its interior by (15). Its boundary stays at ambient Hilbert–Schmidt distance at least \(r/80\) from \(A\). Indeed, a boundary point has either
\(\|w\|_{\rm HS}\ge1/32\), which by (25) gives distance at least \(25r/1856>r/80\), or \(|Z|\ge r/20\), which gives distance at least \(r/80\). The image contains \(A\) as an interior point; continuation of a straight segment cannot leave the image before crossing the image of the boundary. Consequently

\[
\boxed{B_{\rm HS}(A,r/80)\subset\Phi(\mathcal D^\circ).}
\tag{26}
\]

The radius in (26) is uniform in rank. It yields only

\[
\{X:\|X-A\|_{\infty,\rm op}<r/(240\sqrt N)\}
\subset\Phi(\mathcal D^\circ),
\tag{27}
\]

because \(|X-A|\le3\sqrt N\|X-A\|_{\infty,\rm op}\). No statement that the image contains an operator-norm ball of radius \(c r\), with rank-independent \(c\), has been proved.

This is also an image-coverage issue for a proposed gauge-saturated atlas. The present argument gives the stronger ordinary image inclusion (26), but does not decide whether gauge saturation supplies a better operator-norm inclusion.

## Physical comparison

For each chart (16), set

\[
\zeta=\frac1{32}+\frac6{20}=\frac{53}{160}<1,
\qquad
J(w,A+Z)=\det(I)^{1/2}\det B_w(A+Z).
\tag{28}
\]

The chart is now genuinely injective, so its change-of-variables formula needs no unresolved multiplicity assertion. For any fixed smooth group-coordinate weight \(a(w)^2\), put

\[
j(A+Z)=\int a(w)^2J(w,A+Z)\,dw.
\]

Every calculation of the [partial-root density and physical embedding](partial-root-coulomb-slice.md) uses only (14), (15), the ambient Casimir identity, and exact gauge covariance. It therefore applies to this noncommuting reference, giving

\[
\boxed{
\frac1{2N}\frac{\Delta_S\sqrt j}{\sqrt j}
\ge-\frac{\operatorname{tr}_E I^{-1}}{2(1-53/160)^2}
\ge-\frac{\dim E}{2(1-53/160)^2r^2}.}
\tag{29}
\]

The retained slice has dimension \(8q+\dim F\). With the references from (9), take \(r=R/4\); then \(\dim F\le d_*\), and (29) costs at most a numerical constant times \(N^2/R^2\).

The complete fermion and auxiliary representation, the compensated residual constraint, and the positive eliminated momentum square are retained exactly as in that note. For a finite product-chart frame, orbit averaging again gives an isometric embedding and the explicit localization density

\[
\mathcal L=\frac{\mathcal B}{\mathcal A}
-\frac{|\nabla\mathcal A|^2}{4\mathcal A^2}.
\tag{30}
\]

Injectivity supplies the local change of coordinates needed for that comparison. It does not bound \(\mathcal B/\mathcal A\), nor does it estimate the unchanged nonlinear potential and Yukawa operator on the ordinary slice.

## Covering requirement

The spectral count and the chart construction now fit together without a commuting center or a weak subgroup:

* A commuting approximation with error \(\varepsilon ND^2\) and local density exponent \(\nu\) gives at most \(N-1+CN^2\varepsilon^{\nu/(\nu+2)}\) soft actual inertia directions.
* An operator-norm perturbation of size \(cD\varepsilon^{1/(\nu+2)}\) preserves that hard dimension at a smaller threshold.
* Every resulting reference has an injective spectral partial chart with uniform constants and a scalar inverse-inertia kinetic cost.

The missing step is to turn an efficient operator-norm net into a chart frame with controlled overlap and localization. A rank-independent operator-norm image estimate, an estimate after gauge saturation, or a cover tailored directly to these spectral slices would suffice to address the image issue. The Hilbert–Schmidt inclusion (26) alone loses \(\sqrt N\) when used with an operator-norm net. The chart normalization and IMS budget then require a separate quantitative construction.

Thus uniform partial-chart injectivity is established. Uniform operator-norm coverage and the physical interacting heat bound remain open.
