# Quantitative sparse graph coordinate

This note proves a local-coordinate theorem for the [physical slice task](live-graph-slice-task18.md). The complete entry and problem were read. The graph form, leakage shift, and frozen heat theorem remain fixed inputs. The result gives an explicit injective neighborhood, its metric and measure, and an intrinsic kinetic lower bound that retains fast coefficient one.

The chart is a partial orbit coordinate, not a quotient by a graph subgroup. It retains every slow coordinate. The [independent injectivity calculation](live-graph-slice-injectivity18.md) and [supporting metric calculation](live-graph-slice-metric18.md) check the new geometry. The remaining Gauss and density issues are stated below.

## Reference and domain

Fix a simple graph, with slow color space \(\mathfrak s\) consisting of all traceless diagonal colors and both real root colors of each slow edge. Let \(\mathfrak f=\mathfrak s^\perp\), let \(\Delta\) be the maximum slow degree, and let \(M\) be the number of unordered fast roots. No Lie-closure property is assumed.

Fix a traceless commuting reference tuple \(D^0\), and suppose

\[
\omega^0_{ij}=|d_i^0-d_j^0|\ge r>0\quad(ij\ {\rm fast}).
\]

Let \(\Omega_0\) multiply each fast color-root plane by \(\omega^0_{ij}\), and let \(\mathcal V_0\) be the fast Hermitian tuples with \(d^0_{ij}\cdot Z_{ij}=0\). The weighted fast-angle variable is

\[
q=\Omega_0K,\qquad K=\Omega_0^{-1}q\in\mathfrak f.
\tag{1}
\]

Every norm on Hermitian matrix tuples is the physical Hilbert–Schmidt norm. Let
\(\rho(Z)=\|\sum_I Z_I^2\|_{\rm op}^{1/2}\) for a Hermitian tuple. Fix \(\sigma,\tau>0\), put \(\alpha=\sqrt\Delta\,\sigma\), and choose

\[
0<\kappa\le\frac1{40},\qquad
\alpha+\tau\le\kappa r.
\tag{2}
\]

The parameter domain is the open convex product

\[
\mathcal P=\left\{
(q,H,A,Z):
\begin{array}{l}
q\in\mathfrak f,\ \|q\|<\kappa r,\\
H\ {\rm traceless\ diagonal\ tuple},\ \|H\|<\kappa r,\\
A\ {\rm Hermitian\ slow\ off\ diagonal},\
\sum_{I,j}|(A_I)_{ij}|^2<\sigma^2\ {\rm for\ every}\ i,\\
Z\in\mathcal V_0,\ \rho(Z)<\tau
\end{array}
\right\}.
\tag{3}
\]

A condition in a zero-dimensional factor is omitted. Convexity follows because the slow row amplitudes and \(\rho\) are norms or seminorms of linear matrix columns. There is no Hilbert–Schmidt bound on \(A\) or \(Z\) beyond their row and Gram caps; in particular \(\|Z\|\) may be as large as \(\sqrt N\,\tau\).

Set \(D=D^0+H\), \(B=D+A\), \(d_{ij}=d_i-d_j\), and
\(P_d=I-dd^{\mathsf T}/|d|^2\). Define rootwise

\[
Y_{ij}=P_{d_{ij}}Z_{ij}\quad(ij\ {\rm fast}),\qquad
\Phi(q,H,A,Z)
=e^{i\Omega_0^{-1}q}(D^0+H+A+Y)e^{-i\Omega_0^{-1}q}.
\tag{4}
\]

The projection has the same real matrix on the opposite root, so \(Y\) is Hermitian and is normal to the actual \(d_{ij}\).

## Normal bundle control

For every pair,
\(|(h_i-h_j)|\le\sqrt2\|H\|\). Hence throughout \(\mathcal P\),

\[
\omega_{ij}\ge r_-:=(1-\sqrt2\kappa)r,\qquad
\|P_{d_{ij}}-P_{d^0_{ij}}\|\le\sqrt2\kappa.
\tag{5}
\]

For the second bound, the sine of the angle between the two nonzero vectors equals
\(|P_{d_{ij}}d^0_{ij}|/|d^0_{ij}|\le|h_i-h_j|/|d^0_{ij}|\).
Their angle is acute under (2). Consequently
\(P_{d_{ij}}:(d^0_{ij})^\perp\to d_{ij}^\perp\) is invertible.

For a real variation \(v\) of \(d\), write \(u=d/|d|\) and
\(\dot u=P_uv/|d|\). Then

\[
D_vP_d=-\dot u\,u^{\mathsf T}-u\,\dot u^{\mathsf T},
\qquad
\|D_vP_d\|=\frac{|P_uv|}{|d|}\le\frac{|v|}{|d|}.
\tag{6}
\]

There is no factor of two in this local operator norm because \(\dot u\perp u\).
For \(Z\) in (3), every squared row amplitude is at most \(\tau^2\). Summing (6) over ordered roots therefore yields

\[
\|D_H(P_DZ)[H']\|
\le\frac{2\tau}{r_-}\|H'\|,\qquad
\|P_DZ-Z\|\le\frac{2\tau}{r_-}\|H\|.
\]
\[
\boxed{\rho(Y)\le(1+4\kappa)\tau.}
\tag{7}
\]

The second inequality follows by integrating along the diagonal segment \(D^0+tH\), which stays in the same lower-gap region. The Gram estimate follows from
\(\rho(Y)\le\rho(Z)+\|Y-Z\|\). Thus a large Hilbert–Schmidt radius of the full fast cap causes no rank loss in the chart estimates.

There is also an explicit inverse-cap estimate. For \(Y_{ij}\perp d_{ij}\), write
\(u_0=d^0_{ij}/\omega^0_{ij}\), \(u=d_{ij}/\omega_{ij}\), and \(c_{ij}=u_0\cdot u>0\). The unique preimage is

\[
Z_{ij}=Y_{ij}-u\,\frac{u_0\cdot Y_{ij}}{c_{ij}},
\qquad
\|Z-Y\|
\le\frac{2\kappa}{\sqrt{1-2\kappa^2}}\rho(Y).
\tag{8}
\]

Here \(u_0\cdot Y_{ij}=-(h_i-h_j)\cdot Y_{ij}/\omega^0_{ij}\), and
\(c_{ij}\ge\sqrt{1-2\kappa^2}\); the same weighted row estimate proves (8).
Writing \(a_\kappa=1+4\kappa\), one obtains the useful fiber inclusions

\[
\{Y\in\mathcal V_D:\rho(Y)<\tau/a_\kappa\}
\subseteq P_D\{Z\in\mathcal V_0:\rho(Z)<\tau\}
\subseteq\{Y\in\mathcal V_D:\rho(Y)<a_\kappa\tau\}.
\tag{9}
\]

In particular, replacing the parameter cap by \(\tau/a_\kappa\) puts the chart inside the actual cap \(\rho(Y)<\tau\), while still containing the actual cap with radius \(\tau/a_\kappa^2\).

## Uniform differential and injectivity

The fixed linear map

\[
\mathcal L_0(q,H,A,Z)
=i[\Omega_0^{-1}q,D^0]+H+A+Z
\tag{10}
\]

is an isometry onto all nine traceless Hermitian matrices. Its four summands are the fast longitudinal, diagonal, slow off-diagonal, and fast normal subspaces at \(D^0\). Their dimensions add to \(d=9(N^2-1)\).

The only apparent source of an upper-gap dependence is differentiating the orbit of \(D^0\). It is removed by the exact identity

\[
e^{iK}D^0e^{-iK}-D^0
=\int_0^1 e^{itK}\,i[K,D^0]\,e^{-itK}\,dt.
\tag{11}
\]

Here \(\|i[K,D^0]\|=\|q\|\), whereas \(\|K\|_{\rm op}\le\|q\|/r\). Differentiating (11), using unitary invariance and the commutator bound, gives

\[
\left\|D_q\!\left(e^{iK}D^0e^{-iK}\right)[q']
-i[\Omega_0^{-1}q',D^0]\right\|
\le\frac{2\|q\|}{r}\|q'\|.
\tag{12}
\]

This estimate depends on no upper diagonal gap.

For completeness, separate the remaining background as
\(E=H+A+P_DZ\). Its tuple norm satisfies
\(\rho(E)\le\kappa r+\alpha+(1+4\kappa)\tau\).
Differentiating its conjugation in \(q\) costs at most
\(2\rho(E)\|q'\|/r\). Differentiation of unitary conjugation in the other inputs differs from the identity by at most \(2\kappa\). Equations (5)–(7) consequently bound the four block columns of \(D\Phi-\mathcal L_0\) by

\[
\begin{array}{c|c}
\text{input block}&\text{operator bound}\\ \hline
q&6\kappa+8\kappa^2\\
H&2\kappa+2\kappa/(1-\sqrt2\kappa)\\
A&2\kappa\\
Z&(2+\sqrt2)\kappa
\end{array}
\]

Their Euclidean square sum is less than \((10\kappa)^2\) for
\(0<\kappa\le1/40\). Thus

\[
\boxed{\|D\Phi-\mathcal L_0\|\le\delta:=10\kappa\le\frac14.}
\tag{13}
\]

Integrate (13) along the segment between any two points \(u,v\in\mathcal P\). Since \(\mathcal P\) is convex,

\[
\boxed{
(1-\delta)\|u-v\|
\le\|\Phi(u)-\Phi(v)\|
\le(1+\delta)\|u-v\|.
}
\tag{14}
\]

This proves injectivity on the stated full product domain, not only infinitesimal invertibility. The derivative is invertible everywhere, so \(\Phi\) is a smooth diffeomorphism onto its open image.

There is an explicit image-neighborhood statement. If a closed Euclidean parameter ball of radius \(R\) about \(u_0\) lies inside \(\mathcal P\), then

\[
B\bigl(\Phi(u_0),(1-\delta)R\bigr)\subseteq\Phi(\mathcal P).
\tag{15}
\]

Indeed, the inverse equation in that ball is a contraction with Lipschitz constant \(\delta\), after applying \(\mathcal L_0^*\). At \(q=H=0\) and any strict-cap point \(A_0,Z_0\), one may take any

\[
R<\min\left\{\kappa r,\
\sigma-\max_i\Bigl(\sum_{I,j}|(A_{0,I})_{ij}|^2\Bigr)^{1/2},\
\tau-\rho(Z_0)\right\},
\]

omitting zero-dimensional factors. This displays a nonempty image neighborhood with constants independent of the largest fast gap.

## Metric and volume

In the Euclidean weighted parameter metric
\(\|dq\|^2+\|dH\|^2+\|dA\|^2+\|dZ\|^2\), the full pullback metric satisfies

\[
(1-\delta)^2I\le g_\Phi\le(1+\delta)^2I,\qquad
(1-\delta)^d\le J_q:=|\det D\Phi|\le(1+\delta)^d.
\tag{16}
\]

In particular,
\[
\frac{|\log J_q|}{N^2}\le18\delta,
\]
using \(\delta\le1/4\). This is a geometric volume comparison, not a license to spend a uniform loss on all fast oscillator energies.

The real determinant of the angular weighting is
\[
\det_{\mathbb R}\Omega_0
=\prod_{ij\ {\rm fast},\,i<j}(\omega^0_{ij})^2.
\]
The fiber projection in (4) has determinant
\[
j_P(D)=\prod_{ij\ {\rm fast},\,i<j}c_{ij}^{\,2},
\qquad (1-2\kappa^2)^M\le j_P(D)\le1.
\]
There is one contracted complex transverse direction per unordered root. Thus the actual flat volume formula, with fiberwise Euclidean normal measure, is

\[
\boxed{
dX=
\left(\prod_{ij\ {\rm fast},\,i<j}(\omega^0_{ij})^2\right)
\frac{J_q}{j_P(D)}\,dK\,dD\,dA\,dY_D.
}
\tag{17}
\]

The measure \(dD\,dA\,dY_D\) means base Lebesgue measure followed by Euclidean measure on each moving normal fiber. It is not the induced Euclidean surface measure of the whole normal bundle. The latter distinction matters in the exact density formula below.

If \(\kappa=\kappa(r)\to0\) while (2) holds, the relative logarithmic volume allowance \(|\log(J_q/j_P)|/N^2\) in (17) tends to zero. The leading factor \(\prod_{ij\ {\rm fast},\,i<j}(\omega^0_{ij})^2\) remains explicit. For fixed bounded \(\Delta,\sigma,L_0\), \(\tau=L_0/\sqrt r\), one may take \(\kappa=r^{-1/2}\) once \(r\) is sufficiently large. This allows \(\|q\|,\|H\|<\sqrt r\) and \(\|K\|_{\rm op}<r^{-1/2}\). Choosing a fixed positive \(\kappa\) gives only a bounded, rather than vanishing, normalized volume allowance.

## Intrinsic metric with fast coefficient one

The stronger kinetic statement uses the actual normal bundle and is valid without replacing its horizontal derivative by a raw frame-coordinate derivative. Write \(r_{\rm a}=\min_{ij\ {\rm fast}}\omega_{ij}\) and \(\tau_{\rm a}=\rho(Y)\) at the point. Differentiation of \(d_{ij}\cdot Y_{ij}=0\) decomposes an arbitrary bundle tangent as

\[
\dot Y=z+n_Y(h_D),\qquad z\in\mathcal V_D,\qquad
(n_Y(h_D))_{ij}
=-d_{ij}\frac{(h_i-h_j)\cdot Y_{ij}}{\omega_{ij}^2}.
\]
\[
\boxed{\|n_Y\|\le\frac{2\tau_{\rm a}}{r_{\rm a}}.}
\tag{18}
\]

The intrinsic horizontal lift of a slow variation \(h\) uses \(z=0\). Its ambient tangent is \(h+n_Y(h_D)\); the pure fiber tangent is \(z\). These two ranges are orthogonal, with Gram matrices \(I+n_Y^*n_Y\) and \(I\). This remains true after conjugation by any \(e^{iK}\).

For any ambient covector \(\xi\), let \(p_h,p_y\) be its pullbacks to those two tangent ranges. Orthogonal projection of its Euclidean dual vector onto their span gives the exact pointwise lower bound

\[
\boxed{
|\xi|^2
\ge|p_y|^2+
\left\langle p_h,(I+n_Y^*n_Y)^{-1}p_h\right\rangle
\ge|p_y|^2+
\frac{|p_h|^2}{1+4\tau_{\rm a}^2/r_{\rm a}^2}.
}
\tag{19}
\]

There is no restriction on its fast-angle covector. In particular, no Gauss constraint is needed to establish (19), and the fast coefficient is exactly one.

In an orthonormal local normal frame \(E(D)\), the horizontal derivative is
\(\mathcal H_h=\partial_h-(\Gamma_h z)\cdot\partial_z\), with
\(\Gamma_h=E(D)^*\partial_hE(D)\) skew symmetric. Thus \(p_h\) in (19) is the normal-connection derivative. The inequality holds componentwise for full Clifford-valued wavefunctions and, after integration, for the kinetic form with the actual positive density. Flattening that density or changing the fiber domain produces further terms; (19) does not discard them.

## Exact density at zero angle

The following supporting formula explains why the moving normal correction enters the true density quadratically. At \(K=0\), define the fast orbit maps
\[
O_Xk=i[k,X],\qquad O_D=R_D\Omega_D,
\]
where \(R_D\) is a real isometry onto the fast longitudinal tuple space. Let
\[
C_Y=\Pi_{\rm diag}O_Y\Omega_D^{-1},\qquad
L_{\rm a}=R_D^*O_{A+Y}\Omega_D^{-1}.
\]
Only the fast longitudinal component contributes to \(R_D^*\).
The root calculation gives \(n_Y^*O_D=\Pi_{\rm diag}O_Y\); also
\(\Pi_{\rm diag}O_A=0\). Eliminating the slow and normal tangent columns therefore gives

\[
\boxed{
J_{\rm prod}(0,B,Y)
=\left(\prod_{ij\ {\rm fast},\,i<j}\omega_{ij}^2\right)
\det_{\mathbb R}\!\left(I+L_{\rm a}-C_Y^*C_Y\right).
}
\tag{20}
\]

This is the Jacobian relative to \(dK\,dB\,dY_D\). If instead the induced Euclidean surface measure on the whole normal bundle is used, divide the right side by
\(\det(I+n_Y^*n_Y)^{1/2}\).

The tuple \(A+Y\) has zero diagonal, so \(L_{\rm a}\) has zero same-root diagonal block and \(\operatorname{Tr}_{\mathbb R}L_{\rm a}=0\). The normal correction has the exact trace

\[
\operatorname{Tr}_{\mathbb R}C_Y^*C_Y
=2\sum_{ij\ {\rm fast,\ ordered}}\frac{|Y_{ij}|^2}{\omega_{ij}^2}
\le\frac{2N\tau_{\rm a}^2}{r_{\rm a}^2}.
\tag{21}
\]

For example, let
\[
\zeta=\frac{2(\sqrt\Delta\,\sigma+\tau_{\rm a})}{r_{\rm a}}
+\frac{4\tau_{\rm a}^2}{r_{\rm a}^2}<1.
\]
Then the logarithm of the relative determinant in (20) satisfies

\[
\left|
\log\frac{J_{\rm prod}}{\prod_{i<j,\ {\rm fast}}\omega_{ij}^2}
+\operatorname{Tr}C_Y^*C_Y
\right|
\le
\frac{\|L_{\rm a}-C_Y^*C_Y\|_{\rm HS}^2}{2(1-\zeta)}.
\tag{22}
\]

This follows from the convergent logarithm series and
\(|\operatorname{Tr}M^k|\le\|M\|^{k-2}\|M\|_{\rm HS}^2\) for \(k\ge2\).
The supporting metric note gives further explicit bounds for this remainder. Equations (20)–(22) are zero-angle formulas; (13)–(17) supply the actual finite-angle injective chart and volume control.

## Why an ordinary angle ball is insufficient for the metric estimate

An upper fast-gap bound cannot simply be omitted while keeping a uniform metric comparison on an ordinary unweighted angle ball. This does not by itself prove failure of ordinary-ball injectivity.

Take \(N=3\), all roots fast, and a collinear reference
\(D^0=(\operatorname{diag}(0,M_0,r)-\text{mean}\,I)e_1\), with \(M_0\ge2r\). Put
\(K=\theta(E_{23}+E_{32})\) and \(K'=E_{13}+E_{31}\).
The body derivative of the exponential is
\[
\frac{\sin\theta}{\theta}K'
+\frac{1-\cos\theta}{\theta}i(E_{12}-E_{21}).
\]
Consequently the orbit derivative has the exact norm ratio

\[
\frac{\|D_K(e^{iK}D^0e^{-iK})[K']\|^2}
{\|i[K',D^0]\|^2}
=
\left(\frac{\sin\theta}{\theta}\right)^2
+\frac{M_0^2}{r^2}
\left(\frac{1-\cos\theta}{\theta}\right)^2.
\tag{23}
\]

For every fixed small nonzero ordinary angle \(\theta\), this diverges as \(M_0/r\to\infty\). The weighted-angle condition (1) excludes precisely this uncontrolled direction. The counterexample concerns metric uniformity, not the already proved weighted-chart injectivity.

## Physical boundary and self-audit

The theorem is a genuine local coordinate statement of full ambient dimension, with a quantitative injective domain, image neighborhoods, and explicit measure. It does not declare \(\exp(i\mathfrak f)\) to be a subgroup or the slow space to be a residual gauge algebra. The original full Gauss generators and orbital fermion action must be transported through this chart; their algebra is unchanged.

The parameter image is an open ambient set, but its partial orbit description does not establish a nonempty invariant localization with a controlled global cover. The exact measure is generally nonconstant and fiber dependent. The fast coefficient in (19) avoids a uniform loss against unbounded diagonal zero-point energy, but applying the frozen trace still requires the appropriate density treatment, domain transport, and unitary-connection heat comparison. No Haar quotient formula, density-induced scalar allowance, singlet heat theorem, or physical thermal limit is inferred here.

The self-audit uses the physical real root normalization throughout; both orientations are already included. It distinguishes the actual versus reference gaps, the fiberwise product measure versus induced bundle surface measure, and normal-horizontal derivatives versus raw coordinate derivatives. The explicit weighted counterexample identifies only the failed metric estimate. Independent calculations check the full-cap injectivity estimate, inverse-cap formula, zero-angle determinant sign, and exact fast kinetic coefficient.
