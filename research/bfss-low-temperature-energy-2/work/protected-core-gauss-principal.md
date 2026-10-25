# Protected core Gauss principal form

The exact Gauss completion extends to a selected far-pair mask with arbitrary retained buffer fields. It preserves coefficient one for the intrinsic normal momentum, every weak momentum, and a modified slow momentum. The modified protected-core derivative retains a buffer-orbital connection.

That connection cannot in general be deleted while retaining coefficient one for the plain moving-core derivative, even at a zero internal core background and after imposing the full classical Gauss constraint. An explicit principal-symbol example below shows the obstruction. It concerns the moving intrinsic chart: the ordinary fixed affine slice still has its coefficient-one lower bound for the affine retained derivatives.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new deduction without independent review. The geometric setting is [moving core Coulomb chart](moving-core-coulomb-chart.md). No weak-pair Lie algebra or separate normal neutrality is assumed.

## Selected mask and retained field

Let the good color space have cell decomposition

\[
P=P_0+\sum_{p=1}^mP_p,
\qquad Q_{\rm buf}=1-P.
\tag{1}
\]

The distinguished cell \(P_0\) is the protected core. The selected real color space \(E\) contains every core–halo pair \(P_0\leftrightarrow P_p\), and may also contain a fixed collection of halo–halo pairs. No selected generator is incident to \(Q_{\rm buf}\).

Write the actual tuple as

\[
X=b+Y+V+\beta.
\tag{2}
\]

Here \(b\) is diagonal in the good cells, \(Y\) is supported on selected pairs, \(V\) is supported on unselected halo–halo pairs, and \(\beta\) contains every buffer-incident coordinate. The buffer field has no size restriction. Scalar trace coordinates can be retained separately; they do not affect any commutator below.

Use the real bracket \([A,B]_R=-i[A,B]\) and the orbit-map convention \(G_X\xi=([X_I,\xi]_R)_I\). With the actual diagonal-cell background, define

\[
G=G_b|_E,
\qquad M=G^*G\succeq g^2I,
\qquad U=GM^{-1/2},
\qquad G_b^*Y=0.
\tag{3}
\]

Let \(\mathcal D\) be the good diagonal-cell spatial space, \(\mathcal H=\ker G^*\) inside the selected spatial space, and \(\mathcal W\) the remaining retained spatial space. Thus \(\mathcal W\) contains the unselected halo pairs and every buffer coordinate. The corresponding ambient decomposition is

\[
\mathcal D\oplus\mathcal W\oplus\mathcal H\oplus UE.
\tag{4}
\]

The moving intrinsic graph depends only on \(b,Y\). Its horizontal tangent lift in a diagonal-cell direction \(v\) is

\[
\delta Y=UB^*v,
\qquad B=P_{\mathcal D}G_YM^{-1/2}.
\tag{5}
\]

All weak and buffer coordinates remain linear coordinates in this graph.

Pair support gives the exact identity

\[
\boxed{
P_{\mathcal D}G_V|_E=0,
\qquad
P_{\mathcal D}G_\beta|_E=0.
}
\tag{6}
\]

A diagonal-cell component of the bracket of two offcell matrices requires the same unordered pair. The selected and unselected masks are disjoint, which proves the first identity. The second follows because a selected generator is supported on \(P\), whereas a nonzero commutator with a buffer-incident field is buffer incident.

Similarly \(U^*G_\beta=P_{\mathcal H}G_\beta=0\). Define the normalized full orbit coefficients

\[
\begin{aligned}
L&=I+M^{-1/2}G_{Y+V}^*U,\\
C&=P_{\mathcal H}G_{Y+V}M^{-1/2},\\
D&=P_{\mathcal W}G_{Y+V+\beta}M^{-1/2}.
\end{aligned}
\tag{7}
\]

Here \(L=M^{-1/2}(G_X|_E)^*U\) is the coefficient in the normalized Gauss equation; the corresponding upper orbit block is \(L^*\). Only \(D\) contains the arbitrary buffer field. In contrast to the full block split, \(L\) need not be symmetric: the unselected halo field can have a nonzero commutator with \(b\), whose adjoint action returns selected pairs to selected pairs. Projected orthogonality to \(G_bE\) does not remove that effect.

For the quantitative form statement assume

\[
\|L-I\|\le\kappa,
\qquad \|B\|\le\kappa,
\qquad \kappa+\kappa^2<1.
\tag{8}
\]

A sufficient condition is a small global operator norm for the complete good offcell field \(Y+V\), relative to \(g\), together with the same bound for \(Y\). No buffer norm occurs in this condition. In the proposed protected-core scale, a core width \(R=o(\rho)\) and small halo cell widths make the selected inertia gap comparable to the scalar core–halo separation \(\rho\); the kinetic result itself uses only (3), (8).

## Exact nonsymmetric Schur completion

Decompose the ambient physical momentum into the four spaces in (4):

\[
a\in\mathcal D,\qquad u\in\mathcal W,\qquad
v\in\mathcal H,\qquad Ur\in UE.
\]

The pullback diagonal momentum and the normalized selected Gauss equation are

\[
\boxed{
d=p_bf=a+Br,
\qquad
B^*a+Lr+C^*v+D^*u=\rho,
\qquad
\rho=-M^{-1/2}G_F^Ef.
}
\tag{9}
\]

The generator \(G_F^E\) is the projection of the complete physical fermionic gauge generator; any actual auxiliary gauge generator is retained in the same equation. The weak orbital current \(D^*u\) is not dropped. Formula (9) uses only the selected equations of the full Gauss constraint and does not identify \(E^\perp\) as a Lie algebra.

Put

\[
\begin{aligned}
t&=\rho-C^*v-D^*u,&
\mathsf Q&=LL^*+B^*B,\\
\mathsf K&=B(I+L^*)\mathsf Q^{-1},&
\mathsf E&=I-BL^{-1}B^*.
\end{aligned}
\tag{10}
\]

Both \(L\) and \(\mathsf E\) are invertible under (8). Among pairs satisfying \(B^*a+Lr=t\), the minimum-norm pair is

\[
a_0=B\mathsf Q^{-1}t,
\qquad r_0=L^*\mathsf Q^{-1}t,
\qquad d_0=a_0+Br_0=\mathsf Kt.
\tag{11}
\]

The null-constraint increment satisfies

\[
\delta a=\mathsf E^{-1}(d-d_0),
\qquad
\delta r=-L^{-1}B^*\mathsf E^{-1}(d-d_0).
\]

Orthogonality to the minimum-norm pair proves the exact pointwise identity

\[
\boxed{
\begin{aligned}
|a|^2+|u|^2+|v|^2+|r|^2
={}&|u|^2+|v|^2+\langle t,\mathsf Q^{-1}t\rangle\\
&+\langle d-\mathsf Kt,\mathsf A_s(d-\mathsf Kt)\rangle,
\end{aligned}
}
\tag{12}
\]

where

\[
\mathsf A_s
=\mathsf E^{-*}
\left(I+BL^{-*}L^{-1}B^*\right)\mathsf E^{-1}.
\]

The bound \(\mathsf A_s\succeq I\) does not require symmetry of \(L\). Indeed, on a null pair \(B^*a+Lr=0\),

\[
\begin{aligned}
|a|^2+|r|^2-|a+Br|^2
&=\langle r,(I+L+L^*-B^*B)r\rangle\\
&\ge(3-2\kappa-\kappa^2)|r|^2\ge0.
\end{aligned}
\tag{13}
\]

Thus the actual local kinetic form, before scalar density conjugation, retains

\[
\boxed{
T[f]\ge\frac1{2N}\int j\left(
|p_Yf|^2+|p_{\mathcal W}f|^2+
|\widehat p_bf|^2\right),
}
\tag{14}
\]

with the original density and coefficient ordering, where

\[
\boxed{
\widehat p_b
=p_b+\mathsf KC^*p_Y+\mathsf KD^*p_{\mathcal W}
+\mathsf KM^{-1/2}G_F^E.
}
\tag{15}
\]

Every protected-core row can be retained in (14). Its coefficient is one, but its momentum is the corresponding row of (15). In particular, the term
\(\mathsf K_0D_\beta^*p_{\mathcal W}\) contains the buffer-orbital current. Its coefficient has no uniform bound independent of the buffer amplitude. The complete positive middle term of (12) may be retained for further analysis; (14) drops it as a whole.

## Moving-core principal obstruction

The following example shows why the plain moving-core derivative cannot replace the corresponding row of (15) at coefficient one with only an additive multiplication error.

Take a core of rank \(m\ge2\), one halo color \(h=m+1\), and one buffer color \(q=m+2\). Let

\[
X_{ij}=\frac{E_{ij}+E_{ji}}{\sqrt2},
\qquad
Z_{ij}=\frac{i(E_{ij}-E_{ji})}{\sqrt2}.
\tag{16}
\]

These Hermitian offdiagonal matrices have Hilbert–Schmidt norm one. Use the tuple

\[
X_1=gE_{hh},
\qquad
X_2=yX_{1h}+tX_{hq},
\qquad
X_3=gE_{qq},
\qquad g>0,\quad y>0.
\tag{17}
\]

Subtracting the scalar traces from \(X_1,X_3\) makes the tuple traceless without changing any commutator below. The good background is scalar on the core and halo, the selected normal field is \(Y_2=yX_{1h}\), and the retained buffer has \(\beta_2=tX_{hq}\), \(\beta_3=gE_{qq}\), together with the harmless scalar trace adjustment. All core–halo pairs are selected. There is no weak near field. The intrinsic normal condition holds because the noncentral good background has only spatial component one whereas \(Y\) has only component two.

The protected internal core background is zero. In particular it obeys every positive core-width bound. Also \(y/g\) may be arbitrarily small, independently of \(t\).

Define the normalized traceless core direction

\[
T_0=\operatorname{diag}\left(
\sqrt{\frac{m-1}{m}},
-\frac1{\sqrt{m(m-1)}},\ldots,
-\frac1{\sqrt{m(m-1)}}\right),
\qquad
\tau=(T_0)_{11}=\sqrt{\frac{m-1}{m}}.
\tag{18}
\]

It is supported on the core and has norm one. Put
\(\sigma=y\tau/g\). For a real parameter \(a\ne0\), choose ambient covectors

\[
\begin{aligned}
p_2&=aT_0+uX_{1q},&
p_1&=-rX_{1h}+vX_{hq},\\
r&=-\sigma a,&
u&=-\frac{2\sqrt2\,y\tau a}{t},&
v&=-\frac{yu}{\sqrt2g}.
\end{aligned}
\tag{19}
\]

All other spatial covectors, including \(p_3\), vanish. The passive buffer diagonal \(X_3\) distinguishes the buffer color from the core at the level of the stabilizer, without adding any kinetic norm or Gauss contribution to this covector.

Here is the full bracket verification in the convention
\([A,B]_R=-i[A,B]\):

\[
\begin{aligned}
[gE_{hh},-rX_{1h}]_R&=-grZ_{1h},\\
[yX_{1h},aT_0]_R&=ya\tau Z_{1h},\\
[tX_{hq},uX_{1q}]_R&=\frac{tu}{\sqrt2}Z_{1h},\\
[gE_{hh},vX_{hq}]_R&=-gvZ_{hq},\\
[yX_{1h},uX_{1q}]_R&=-\frac{yu}{\sqrt2}Z_{hq},\\
[tX_{hq},aT_0]_R&=0.
\end{aligned}
\tag{20}
\]

The additional bracket \([X_3,p_3]_R\) is zero.

Consequently the complete classical Gauss constraint is

\[
\sum_I[X_I,p_I]_R
=\left(-gr+ya\tau+\frac{tu}{\sqrt2}\right)Z_{1h}
+\left(-gv-\frac{yu}{\sqrt2}\right)Z_{hq}=0
\tag{21}
\]

for the choices in (19). No unselected Gauss equation has been omitted.

The moving intrinsic core derivative is different from the ambient core component \(a\). For the selected color \(w=Z_{1h}\), one has

\[
Uw=-X_{1h}\quad\text{in spatial component one},
\qquad
B^*T_0=-\sigma w.
\]

Thus a unit variation in the core coordinate \(T_0\) has the intrinsic tangent lift
\(\delta Y_1=\sigma X_{1h}\). Pairing this tangent with (19) gives the moving-core covector

\[
\boxed{d_0=a-\sigma r=a(1+\sigma^2).}
\tag{22}
\]

The full ambient covector norm is instead

\[
\boxed{
\sum_I|p_I|^2
=a^2(1+\sigma^2)
+\frac{8y^2\tau^2a^2}{t^2}
\left(1+\frac{y^2}{2g^2}\right).
}
\tag{23}
\]

As \(t\) increases,

\[
\frac{\sum_I|p_I|^2}{|d_0|^2}
\longrightarrow\frac1{1+\sigma^2}<1.
\tag{24}
\]

The inequality is already strict whenever

\[
\boxed{
t^2>
\frac{8g^2\left(1+y^2/(2g^2)\right)}{1+\sigma^2}.
}
\tag{25}
\]

For sufficiently small \(y/g\), the finite choice \(t=3g\) satisfies (25). No arbitrarily large ratio between buffer norm and selected gap is needed for this strict principal-symbol violation.

The covector is horizontal for the full orbit by (21). The two diagonal components \(X_1,X_3\), together with the nonzero links in \(X_2\), leave only the common phase on the active three-color subspace and arbitrary unitary rotations of the \(m-1\) unused core colors. The covector is invariant under this stabilizer, because \(T_0\) is scalar on that unused subspace. Thus it is an admissible quotient cotangent direction. Scaling \(a\) scales the violation quadratically. A bounded scalar error cannot repair a coefficient-one principal inequality in this direction.

## Coordinate and thermal scope

The obstructed momentum in (22) is the **moving intrinsic core pullback**. Its tangent variation changes the selected normal field to preserve \(G_b^*Y=0\). In a fixed affine scalar-center slice, the core tangent has no such vertical increment, and its derivative is the ambient component \(a\). The ordinary bound
\(\sum_I|p_I|^2\ge|a|^2\) remains valid. The example does not contradict the fixed affine slice kinetic theorem.

Equations (14)–(15) provide the positive result for the moving selected slice: the complete modified core momentum remains available cold, with all buffer and near-field currents retained. Equations (22)–(25) rule out deleting that connection while keeping the same moving-core coordinate and coefficient one, with only a scalar debt. They do not rule out a different coordinate choice, a retained positive-square argument, or a comparison that also changes the fast principal operator.

The example is in the enlarged ordinary chart with an arbitrary retained buffer. No assertion is made that it belongs to the original nearest-point localized class. Nor is any internal core potential identified with a protected piece of the full potential: buffer rectangles can contribute to the core compression of commutators. A complete interacting core heat estimate requires those multiplication terms and the shared gauge representation in addition to the principal kinetic statement.
