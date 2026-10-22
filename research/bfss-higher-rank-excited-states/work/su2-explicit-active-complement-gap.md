# SU(2) explicit active complement gap

Date: 2026-10-22. Batch: 073. This note supplies a numerical geometric onset and actual Hamiltonian-form gap for the SU(2) active refinement in the rank-three coarse/fine correction. It retains the full slow kinetic form, the exact physical density and the Gauss-law angular squares. The chosen onset is \(r\ge64\). The retained leakage of a single compressed supercharge remains a separate estimate.

The exact inputs are [SU(2) principal-axis geometry](su2-principal-axis-geometry.md), equations (2)–(9), [SU(2) balanced chart](su2-balanced-chart.md), equations (11)–(17), and [SU(2) transverse occupation estimate](su2-transverse-occupation.md), equations (8) and (10). The quartic normalization is recorded in [SU(2) fermion constant](su2-fermion-constant.md). The research [entry](../ENTRY.md) was read fully. Only this new numerical specialization is developed here; no earlier calculation is rerun.

## Statement

Use the physical SU(2) normalization
\[
H_2=\tfrac12p_X^2+\sum_{a<b}|x^a\wedge x^b|^2+B(X),
\qquad X\in\mathbb R^{9\times3}.
\tag{1}
\]
On the principal-color chart write
\[
X=(re,z_2,z_3),\qquad |e|=1,\qquad z_2,z_3\perp e,
\qquad Z=(z_2,z_3),\qquad s=|Z|.
\]
Work in the fast Dirichlet tube
\[
r\ge L\ge64,\qquad s<1.
\tag{2}
\]
The true fast fiber has sixteen real coordinates. All forms below use the exact physical half-density identification, and retain residual gauge equivariance and the finite normalizer identification.

Let \(P_\kappa\) be the fiber projection onto the normalized cut vacuum specified below, tensored with the identity on the slow Clifford module and any independent macro coordinate. Put \(Q_\kappa=1-P_\kappa\). Define
\[
T_C[u]=\tfrac12\int\left(|\partial_ru|^2+|r^{-1}\nabla_e^{\mathrm{hor}}u|^2\right),
\qquad q_f[u]=\int\langle u,H_f(r,e)u\rangle,
\]
where
\[
H_f=\tfrac12p_Z^2+r^2s^2+\sqrt2r(N-8)
=\sqrt2r(N_b+N)\ge0.
\tag{3}
\]
Here \(N_b\) and \(N\) are the nonnegative bosonic and fast-fermion occupation numbers.

For every physical form vector supported in (2) and satisfying \(P_\kappa u=0\),
\[
\boxed{\displaystyle
q_{H_2}[u]\ge\frac45T_C[u]+\frac12q_f[u]
+\frac12\int r|u|^2.}
\tag{4}
\]
In particular \(q_{H_2}[u]\ge (L/2)\|u\|^2\). If \(y\in\mathbb R^9\) is the independent outer center of the rank-three coarse product, its kinetic form \(T_y=\tfrac12\|\nabla_yu\|^2\) is retained with coefficient one:
\[
\boxed{\displaystyle
q_o[u]:=q_{H_2}[u]+T_y[u]
\ge T_y[u]+\frac45T_C[u]+\frac12q_f[u]
+\frac12\int r|u|^2.}
\tag{5}
\]
This is an actual SU(2) physical Hamiltonian estimate in the coarse product. It is not a replacement of the full SU(3) Hamiltonian by that product.

## Exact physical form

Put
\[
G=Z^TZ,\qquad S=r^2I_2-G,\qquad
\mathfrak t=\operatorname{tr}S^{-1},\qquad
\mathfrak u=\operatorname{tr}S^{-2}.
\]
The orbit-slice density, relative to \(d^9(re)\,d^{16}Z\), is exactly
\[
j(r,Z)=\frac{\det S}{r^2}.
\tag{6}
\]
Let \(\xi=-i\nabla_e^{\mathrm{hor}}\), and let \(\mathsf S\) denote the two finite fermion matrices imposed by the off-axis Gauss law. The exact angular and longitudinal covectors are
\[
\mathcal Q=S^{-1}(Z^T\xi-r\mathsf S),\qquad
\mathcal P=r^{-1}(\xi+Z\mathcal Q).
\tag{7}
\]
After the unitary \(u=j^{1/2}\Psi\), the kinetic form is
\[
\frac12\int\left(
|\partial_ru|^2+|\nabla_Zu|^2
+|\mathcal Pu|^2+|\mathcal Qu|^2\right)
+\int W|u|^2,
\]
with the exact density multiplier
\[
W=\frac12\left(\mathfrak t-2r^2\mathfrak u-\frac6{r^2}\right).
\tag{8}
\]
No orbit-volume or density factor is replaced by its value at \(Z=0\).

For \(\eta=s^2/r^2<1\), the established explicit density bound is
\[
W\ge-\frac{C_{\mathrm{geom}}(\eta)}{2r^2},\qquad
C_{\mathrm{geom}}(\eta)=7+\frac2{(1-\eta)^2}-\frac1{1-\eta}.
\]
Already on \(s<1,r\ge2\), one has \(\eta\le1/4\), hence
\[
C_{\mathrm{geom}}(\eta)\le C_{\mathrm{geom}}(1/4)=\frac{83}{9},
\qquad W\ge-\frac{83}{18r^2}>-\frac5{r^2}.
\tag{9}
\]

The identity \(\xi/r=\mathcal P-(Z/r)\mathcal Q\) is exact. Cauchy–Schwarz therefore gives
\[
|\mathcal Pu|^2+|\mathcal Qu|^2
\ge\frac{|r^{-1}\xi u|^2}{1+s^2/r^2}
\ge\frac45|r^{-1}\xi u|^2.
\tag{10}
\]
In particular there is no subtraction involving a norm of \(\mathsf S\). The full Gauss-law squares provide the needed horizontal kinetic control.

The potential and fermion decompositions are
\[
\sum_{a<b}|x^a\wedge x^b|^2
=r^2s^2+|z_2\wedge z_3|^2,
\qquad B(X)=\sqrt2r(N-8)+B_\perp(Z).
\tag{11}
\]
There is no cubic term. The quartic remainder is nonnegative, and the full-fiber transverse fermion norm is exactly bounded by
\[
\|B_\perp(Z)\|\le8\sqrt2\,s\le8\sqrt2
\qquad(s<1).
\tag{12}
\]
Combining (8)–(12), without a fast projection, proves the actual form comparison
\[
\boxed{\displaystyle
q_{H_2}[u]\ge\frac45T_C[u]+q_f[u]
-\int\left(8\sqrt2+\frac{83}{18r^2}\right)|u|^2.}
\tag{13}
\]
For example, throughout \(r\ge2,s<1\), the multiplier in parentheses is less than \(13\): use \(\sqrt2<10/7\) and \(r^{-2}\le1/4\). Thus (13) is also a numerical unprojected graph lower bound with scalar loss \(13\|u\|^2\).

## Chosen cut vacuum

Use the fixed smooth switch
\[
\theta(t)=
\frac{\displaystyle\int_{-\infty}^{t-1}\mathfrak b(v)\,dv}
{\displaystyle\int_0^1\mathfrak b(v)\,dv},\qquad
\mathfrak b(v)=
\begin{cases}
e^{-1/(v(1-v))},&0<v<1,\\
0,&\text{otherwise}.
\end{cases}
\]
It is the switch used in [the quintic-floor bound](quintic-floor-incompatible-tree-bound.md); \(0\le\theta\le1\), \(\theta=0\) on \(t\le1\), \(\theta=1\) on \(t\ge2\), and \(\|\theta'\|_\infty\le5\). Define
\[
\kappa(Z)=1-\theta(4|Z|-1).
\tag{14}
\]
Then \(\kappa=1\) for \(s\le1/2\), \(\kappa=0\) for \(s\ge3/4\), and \(0\le\kappa\le1\). Its support is strictly inside the fast Dirichlet boundary \(s=1\), and it is smooth at \(Z=0\) because it is constant nearby.

Set \(\omega=\sqrt2r\). The normalized uncut bosonic Gaussian on the sixteen-dimensional fast fiber is
\[
g_r(Z)=\left(\frac\omega\pi\right)^4
e^{-\omega|Z|^2/2}.
\]
Let \(v_0(e)\) be the unit fast-fermion vacuum, \(N v_0=0\), and define
\[
c(r)=\|\kappa g_r\|_{L^2(d^{16}Z)},\qquad
\chi_r(e,Z)=c(r)^{-1}\kappa(Z)g_r(Z)v_0(e).
\tag{15}
\]
The fast embedding \(J_\kappa f=\chi_r f\) is exactly normalized: \(J_\kappa^*J_\kappa=1\). The multiplier \(\kappa\) is invariant, and the cut does not change the neutral, even fast-line transformation law. Consequently this defines the actual physical fiber projection \(P_\kappa=J_\kappa J_\kappa^*\), including its gauge and normalizer identifications.

## Gaussian angle

The probability density \(|g_r|^2\) satisfies
\[
\int e^{\omega|Z|^2/2}|g_r(Z)|^2\,dZ=2^8.
\]
Markov's inequality therefore gives the explicit tail
\[
\tau(r):=\int_{s>1/2}|g_r|^2
\le2^8e^{-\omega/8}.
\tag{16}
\]
For \(r\ge64\),
\[
\tau(r)\le2^8e^{-8\sqrt2}<\frac1{256}.
\tag{17}
\]
One elementary verification uses \(\sqrt2>7/5\) and \(\log2<7/10\), which imply \(8\sqrt2>16\log2\).

Since \(\kappa=1\) on the complementary region,
\[
c(r)^2\ge1-\tau(r)\ge255/256.
\tag{18}
\]
Let \(P_0\) denote the uncut fast-vacuum projection on the full fast Euclidean fiber. Because \(0\le\kappa\le1\),
\[
\langle g_r,\kappa g_r/c(r)\rangle
=\frac{\int\kappa|g_r|^2}{c(r)}\ge c(r).
\]
The squared sine of the angle between the two normalized vacuum lines is therefore at most \(1-c(r)^2\le\tau(r)\). A vector \(u\) orthogonal to the cut vacuum consequently satisfies, fiberwise,
\[
\|P_0u\|^2\le\tau(r)\|u\|^2.
\tag{19}
\]
This remains true with the slow Clifford module and arbitrary macro variables as spectators. A fast Dirichlet vector is extended by zero to the full fast fiber before applying this statement.

The exact frozen spectrum (3) gives \(H_f\ge\omega(1-P_0)\). Combining it with (17)–(19),
\[
\boxed{\displaystyle
q_f[u]\ge\frac{255}{256}\sqrt2\int r|u|^2,
\qquad P_\kappa u=0.}
\tag{20}
\]
No derivative or energy of the cut Gaussian is charged in this estimate. Its sole role here is the explicit angle comparison with the exact frozen vacuum.

## Numerical gap

Reserve half of \(q_f\) in (13), and apply (20) to the other half. It remains to compare the scalar coefficient
\[
\frac{255\sqrt2}{512}r-8\sqrt2-\frac{83}{18r^2}
\]
with \(r/2\). For \(r\ge64\), using \(\sqrt2>7/5\), \(\sqrt2<3/2\) and (9), their difference is greater than
\[
\frac{101}{512}r-12-\frac5{r^2}
\ge\frac{101}{8}-12-\frac5{4096}>0.
\tag{21}
\]
Equations (13), (20) and (21) prove (4). Adding the independent macro kinetic form proves (5).

For \(0\le E\le1\), the same estimate gives
\[
q_o[u]-E\|u\|^2
\ge T_y[u]+\frac45T_C[u]+\frac12q_f[u]
+\frac{31}{64}\int r|u|^2,
\tag{22}
\]
because \(r/2-E\ge31r/64\) on \(r\ge64\). In particular the actual Hamiltonian-form compression to \(Q_\kappa\) in the chosen Dirichlet tube has
\[
H_{o,Q_\kappa}^{D}\ge L/2,
\qquad
\|(H_{o,Q_\kappa}^{D}-E)^{-1}\|
\le\frac1{L/2-E}\le\frac{64}{31L}
\quad(0\le E\le1).
\tag{23}
\]
This is the Friedrichs operator associated with the restricted Hamiltonian form, not the square of a compressed supercharge.

## Domain and collar

The argument begins on smooth physical vectors compactly supported in the separated chart and inside the fast Dirichlet boundary. The fast zero extension lies in the oscillator form domain. Gauge equivariance, the residual SO(2) condition and the finite normalizer identification can all be retained: the estimates hold before these restrictions, and the vacuum projection respects them.

On every bounded slow-center annulus, the density and coordinate coefficients are smooth, and the normalized cut section is smooth with compact fast support. Thus its fiber projection preserves the local charge-form domain and the slow boundary trace. Approximation on such annuli, followed by form closure, extends (4)–(5) to the stated complementary domain. Arbitrary outer macro variables are retained throughout. No angular or child-energy truncation is used.

The invariant radii also have exact ambient gradient identities useful for later localization. Where the largest singular value is simple and \(s>0\), let \(C=X\Pi\) and \(Y=X(1-\Pi)\), where \(\Pi\) is the largest color spectral projector. Then
\[
\nabla r=C/r,\qquad \nabla s=Y/s,\qquad
|\nabla r|=|\nabla s|=1,\qquad
\nabla r\cdot\nabla s=0.
\tag{24}
\]
Consequently \(|\nabla F(r,s)|^2=|F_r|^2+|F_s|^2\) for scalar cutoffs of these radii, and the chosen fast cutoff obeys \(|\nabla\kappa|\le20\). No derivative is needed at \(s=0\), where (14) is constant. Equation (24) does not add an IMS cost to (4); it records an exact ingredient for any subsequently chosen localization.

## Remaining charge input

Let \(S_o^2=H_2+T_y\), and set
\[
C_Q=Q_\kappa S_oQ_\kappa,\qquad
U=J_\kappa^*S_oQ_\kappa.
\]
For \(u=Q_\kappa u\) in the charge domain, orthogonal decomposition of the charge output gives
\[
\|C_Qu\|^2=q_o[u]-\|Uu\|^2.
\tag{25}
\]
Thus (5) closes the explicit actual Hamiltonian gap and its geometric onset, but a numerical bound on the retained leakage \(U\) is still needed to obtain the minimal compressed-charge inverse used in the coarse/fine correction. The gap of \(Q_\kappa(H_2+T_y)Q_\kappa\) cannot be silently substituted for that missing charge estimate. No complete physical capture constant or full correction onset is asserted here.
