# Full-vector fast vacuum interaction

For commuting full-vector centers and the true transverse fast fiber, the complete bosonic quartic has an exact Gaussian vacuum expectation. It is a scalar of order \(N^2/R^2\), with an explicit root-and-triangle formula. The cubic bosonic interaction and the fast-coordinate Yukawa term compress to zero. The positive fast zero-point energy remains \(8\sum_{a<b}(\Omega_{ab}-r_{ab})\).

This is a frozen-fiber multiplication-operator calculation. It supplies the interaction part of a vacuum reset comparison; it includes no derivative of the moving vacuum, slice measure, metric, orbit operator, or domain assertion. Those geometric terms require a separate argument before a full Hamiltonian reset follows.

## Full-vector normal fiber

Let

\[
C_i=\operatorname{diag}(c_1^i,\ldots,c_N^i),\qquad
c_a\in\mathbb R^9,\qquad
\sum_a c_a=0,
\]

and assume all pair distances are positive. Write

\[
r_{ab}=|c_a-c_b|,\qquad
n_{ab}=\frac{c_a-c_b}{r_{ab}},\qquad
P_{ab}=1_9-n_{ab}n_{ab}^{\mathsf T},\qquad
\Omega_{ab}=\sqrt{r_{ab}^2+s}.
\tag{1}
\]

For \(a<b\), let \(z_{ab}=(Y_1^{ab},\ldots,Y_9^{ab})\) be a complex vector in \(n_{ab}^{\perp}\). Set \(Y_i^{ba}=\overline{Y_i^{ab}}\) and \(Y_i^{aa}=0\). This is the true normal fiber at the commuting configuration: the longitudinal root direction removed by an infinitesimal gauge rotation is absent.

The bosonic fast vacuum is a product of independent circular complex Gaussian vectors. Its covariance is

\[
\mathbb E\,Y_i^{ab}Y_j^{ba}
=T_{ab}^{ij},\qquad
T_{ab}:=\frac{P_{ab}}{2N\Omega_{ab}},\qquad
\mathbb E\,Y_i^{ab}Y_j^{ab}=0
\quad(a\ne b).
\tag{2}
\]

Different unordered roots are independent. The real orthonormal root coordinates have oscillator mass \(N\), so (2) agrees with the Hamiltonian normalization \(T_{\rm flat}=-\Delta/(2N)\).

For the potential convention

\[
V(X)=\frac N2\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\tag{3}
\]

put

\[
A_{ij}=[C_i,Y_j]+[Y_i,C_j],\qquad
B_{ij}=[Y_i,Y_j].
\]

Since the centers commute,

\[
\begin{aligned}
V(C+Y)&=V_2+V_3+V_4,\\
V_2&=\frac N2\sum_{i<j}\|A_{ij}\|_{\rm HS}^2,\\
V_3&=N\sum_{i<j}\operatorname{Re}
  \operatorname{Tr}(A_{ij}^\dagger B_{ij}),\\
V_4&=\frac N2\sum_{i<j}\|B_{ij}\|_{\rm HS}^2.
\end{aligned}
\tag{4}
\]

Transversality gives

\[
V_2=N\sum_{a<b}r_{ab}^2|z_{ab}|^2,\qquad
\frac{sN}{2}\sum_i\operatorname{Tr}Y_i^2
=sN\sum_{a<b}|z_{ab}|^2.
\tag{5}
\]

Thus every root has eight complex physical oscillator modes of frequency \(\Omega_{ab}\), with the directional projector in (2).

## Wick contraction

For vectors \(u,v\in\mathbb C^9\), use
\(\|u\wedge v\|^2=\sum_{i<j}|u_iv_j-u_jv_i|^2\).
Two elementary Wick identities suffice.

If \(z,w\) are independent centered circular complex Gaussians with real symmetric covariance matrices \(T,L\), then

\[
\mathbb E\|z\wedge w\|^2
=\operatorname{Tr}T\,\operatorname{Tr}L-\operatorname{Tr}(TL).
\tag{6}
\]

For a single such vector,

\[
\mathbb E\|z\wedge\overline z\|^2
=(\operatorname{Tr}T)^2-\operatorname{Tr}(T^2).
\tag{7}
\]

For example, the summand in (7) is
\(2(T_{ii}T_{jj}-T_{ij}^2)\).
Because the covariance is real symmetric,
\(\mathbb E(z_i\overline z_j-z_j\overline z_i)=0\).

For a diagonal color entry,

\[
B_{ij}^{aa}
=\sum_{c\ne a}
(Y_i^{ac}Y_j^{ca}-Y_j^{ac}Y_i^{ca}).
\]

Different \(c\) have independent centered wedge terms, so there are no cross contributions. Equation (7) evaluates each summand.

For an off-diagonal color entry \(a\ne b\),

\[
B_{ij}^{ab}
=\sum_{c\ne a,b}
(Y_i^{ac}Y_j^{cb}-Y_j^{ac}Y_i^{cb}).
\]

Each summand uses two independent unordered roots. For different intermediate colors, no Wick pairing connects all four variables, so the cross contributions vanish. Equation (6) evaluates the surviving terms.

Consequently, with

\[
\mathcal A_c=\sum_{a\ne c}\frac{P_{ca}}{\Omega_{ca}},
\]

the exact result is

\[
\boxed{
v_4(c,s):=\mathbb E V_4
=\frac1{8N}\sum_{c=1}^N
\left[(\operatorname{Tr}\mathcal A_c)^2
-\operatorname{Tr}(\mathcal A_c^2)\right].}
\tag{8}
\]

This compact expression includes both the diagonal and off-diagonal color contributions. Indeed, before substituting (2), their combined Wick sum is
\(\sum_c\sum_{a,b\ne c}[
\operatorname{Tr}T_{ca}\operatorname{Tr}T_{cb}
-\operatorname{Tr}(T_{ca}T_{cb})]\),
with the case \(a=b\) representing (7).

## Exact root-and-triangle sum

The rank-eight projectors satisfy

\[
\operatorname{Tr}P_{ab}=8,\qquad
\operatorname{Tr}(P_{ca}P_{cb})
=7+(n_{ca}\cdot n_{cb})^2.
\]

Therefore (8) is equivalently

\[
v_4(c,s)=\frac1{8N}
\sum_c\sum_{a,b\ne c}
\frac{57-(n_{ca}\cdot n_{cb})^2}
{\Omega_{ca}\Omega_{cb}}.
\tag{9}
\]

The same-root coefficient is \(56\). Let \(\theta_a,\theta_b,\theta_c\) denote the angles of a center triangle with vertices \(a,b,c\). Grouping the terms in (9) gives

\[
\boxed{
\begin{aligned}
v_4(c,s)
={}&\frac{14}{N}\sum_{a<b}\frac1{\Omega_{ab}^2}\\
&+\frac1{4N}\sum_{a<b<c}
\left[
\frac{57-\cos^2\theta_a}{\Omega_{ab}\Omega_{ac}}
+\frac{57-\cos^2\theta_b}{\Omega_{ab}\Omega_{bc}}
+\frac{57-\cos^2\theta_c}{\Omega_{ac}\Omega_{bc}}
\right].
\end{aligned}}
\tag{10}
\]

Each edge is counted twice in the diagonal color sum. Each triangle vertex is counted twice in the off-diagonal color sum. Collinear triples are interpreted by continuity; all pair distances remain nonzero.

If \(r_{ab}\ge R>0\), then \(\Omega_{ab}\ge R\). For every Euclidean triangle,

\[
\cos^2\theta_a+\cos^2\theta_b+\cos^2\theta_c\ge\frac34.
\tag{11}
\]

One proof uses
\(\sum\cos^2\theta=1-2\cos\theta_a\cos\theta_b\cos\theta_c\).
For an obtuse triangle the product is nonpositive. For an acute triangle, concavity of \(\log\cos\theta\) gives a product at most \(1/8\). The degenerate case follows by continuity.

All coefficients in (10) are nonnegative, so replacing the denominators by \(R^2\) and applying (11) yields

\[
\begin{aligned}
v_4(c,s)
&\le\frac{14}{NR^2}\binom N2
+\frac{681}{16NR^2}\binom N3\\
&=\frac{(N-1)(227N-230)}{32R^2}.
\end{aligned}
\]

In particular,

\[
\boxed{
0\le v_4(c,s)
\le\frac{(N-1)(227N-230)}{32R^2}
\le\frac{227}{32}\frac{N^2}{R^2}.}
\tag{12}
\]

The estimate is uniform in the directions of the full-vector centers and in the positive regulator. No alignment with a common spatial axis is imposed.

## Vacuum compression

Let \(\mathcal P_0(c)\) project onto the bosonic vacuum (2) and the background fast-fermion ground state, and act as the identity on the slow Cartan fermions. The cubic polynomial in (4) is odd under \(Y\mapsto-Y\). The remaining Yukawa term \(F_Y\) is linear in \(Y\), even when its fermion coefficient acts jointly on slow and fast fermions. Hence

\[
\boxed{
\mathcal P_0V_3\mathcal P_0=0,\qquad
\mathcal P_0F_Y\mathcal P_0=0,\qquad
\mathcal P_0V_4\mathcal P_0=v_4(c,s)\mathcal P_0.}
\tag{13}
\]

The first two statements need only the bosonic first/third-moment symmetry. They do not require a slow fermion state or a fermionic Wick assumption.

The complete frozen fast quadratic Hamiltonian contains the flat normal kinetic term, (5), and the background center Yukawa term. Each root contributes bosonic ground energy \(8\Omega_{ab}\) and fermionic ground energy \(-8r_{ab}\). Thus

\[
H_{f,s}=K_f+E_0(c,s),\qquad
E_0(c,s)=8\sum_{a<b}(\Omega_{ab}-r_{ab})\ge0.
\tag{14}
\]

Combining (13)–(14) proves the frozen-fiber compression

\[
\boxed{
\mathcal P_0
\bigl(H_{f,s}+V_3+V_4+F_Y\bigr)
\mathcal P_0
=
\bigl(E_0(c,s)+v_4(c,s)\bigr)\mathcal P_0.}
\tag{15}
\]

The center mass energy \(sN\sum_a|c_a|^2/2\), if included, is an unchanged multiplication term on the slow coordinates. There is no center commutator potential because the centers commute. Equation (15) retains \(E_0\); it does not subtract it from the Hamiltonian or from the requested energy.

The Gaussian is invariant under the residual Cartan phase action. The background fermion ground state fills eight of the sixteen complex spinor modes on each root and has the balanced residual charge. This makes the frozen vacuum compatible with the fully abelian residual constraint. It does not by itself establish a globally defined moving reset on a gauge quotient.

For a full reset argument, (12) supplies a rank-uniform \(O(N^2/R^2)\) upper compression cost for the algebraic interaction. The kinetic and geometric cost, the actual lower form comparison, and the admissibility of the moving vacuum replacement remain separate inputs.
