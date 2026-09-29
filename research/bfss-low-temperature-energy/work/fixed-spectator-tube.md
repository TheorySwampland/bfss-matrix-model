# Fixed spectator tube

A fixed irreducible spectator tuple defines a closed set of block tuples. At every point with a positive corner–spectator intertwiner gap, its regular part has a globally injective normal tube of an explicit operator-norm width. The nearest-point comparison includes every competing corner tuple, with no bound on its norm and no regularity assumption on that competitor. This supplies an exact geometric realization of equivariant normal sections in the full singlet Hilbert space. It does not identify the existing nine-coordinate partial screen with those normal sections, or control its physical energy after this realization.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [translated expander theorem](translated-expander-gap.md) supplies backgrounds to which the theorem applies. Its proof below is independent of a radial cutoff or a Gibbs probability statement.

The geometric and Hilbert-space statements passed the [independent review](fixed-spectator-tube-review.md).

The later [fixed-spectator reach theorem](fixed-spectator-reach.md) improves the global chord constant to \(12/\sqrt{\min(c,g)}\). It extends this note's geometry and isometry to a larger cone and removes the scale conflict of the older width discussed below. The proof here remains a valid weaker estimate.

## Base and statement

Fix \(M=n+q\), with \(n,q\ge1\), and a Hermitian nine-tuple \(B\) of size \(q\). Assume its adjoint gap

\[
\sum_I\|[B_I,T]\|_{\rm HS}^2
\ge g\left\|T-\frac{\operatorname{Tr}T}{q}1_q\right\|_{\rm HS}^2,
\qquad g>0.
\tag{1}
\]

The inequality is required for complex \(T\), equivalently for Hermitian \(T\). In particular the joint commutant of \(B\) consists of scalars. Write

\[
\mathcal A_B=
\{A=(A_I)_{I=1}^9:A_I=A_I^*,\
\operatorname{Tr}A_I=-\operatorname{Tr}B_I\},
\qquad
\mathcal C_B=
\{U(A\oplus B)U^*:A\in\mathcal A_B,\ U\in U(M)\}.
\tag{2}
\]

This is a subset of the actual traceless ambient coordinate space. Let \(D=A\oplus B\), and suppose

\[
\sum_I\|A_IZ-ZB_I\|_{\rm HS}^2
\ge c\|Z\|_{\rm HS}^2,\qquad c>0.
\tag{3}
\]

Set

\[
B_*=\left(\sum_I\|B_I\|_{\rm op}^2\right)^{1/2},\qquad
K(c,g,B_*)=
3\sqrt{\max\{4/c,2/g\}}
\left(1+\sqrt3+\frac{2B_*}{\sqrt c}\right).
\tag{4}
\]

Let \(Y\) be a Euclidean normal vector to the regular base at \(D\), and put \(a(Y)=\max_I\|Y_I\|_{\rm op}\). Then for every \(D'\in\mathcal C_B\),

\[
\boxed{\quad
|\langle Y,D'-D\rangle|
\le K(c,g,B_*)a(Y)\|D'-D\|_{\rm HS}^2.
\quad}
\tag{5}
\]

All inner products of Hermitian tuples are real Hilbert–Schmidt inner products. Consequently

\[
\boxed{\quad
\|D+Y-D'\|_{\rm HS}^2
\ge\|Y\|_{\rm HS}^2+
\bigl(1-2K(c,g,B_*)a(Y)\bigr)\|D'-D\|_{\rm HS}^2.
\quad}
\tag{6}
\]

When \(a(Y)<1/(2K)\), \(D\) is the unique global closest point in \(\mathcal C_B\) to \(D+Y\). In particular this is a global comparison, rather than an inference from a local curvature bound.

## Polar alignment

Take any competitor \(D'=U(A'\oplus B)U^*\), with \(A'\in\mathcal A_B\). Right multiplication of \(U\) by an element of \(U(n)\times U(1)\), accompanied by conjugation of \(A'\), lets us arrange

\[
S:=U_{AA}\ge0,\qquad
T:=U_{BB},\qquad
\tau:=q^{-1}\operatorname{Tr}T\ge0.
\tag{7}
\]

The first assertion is the square block polar decomposition, including singular blocks; the second uses the independent scalar phase on the spectator block. These operations do not change \(D'\). Put

\[
\begin{aligned}
\Delta_I&=(A'_I-A_I)\oplus0,&
W_I&=D_IU-U(D_I+\Delta_I),\\
Q&=\sum_I\|W_I\|_{\rm HS}^2=\|D-D'\|_{\rm HS}^2,&
s&=\|U_{AB}\|_{\rm HS}^2=\|U_{BA}\|_{\rm HS}^2,\\
v&=\|T-\tau1_q\|_{\rm HS}^2.
\end{aligned}
\tag{8}
\]

The \(AB\) and \(BB\) blocks of \(W\), respectively, give

\[
Q\ge cs+gv.
\tag{9}
\]

Here \(W_{AB,I}=A_IU_{AB}-U_{AB}B_I\), while \(W_{BB,I}=[B_I,T]\). No estimate on \(A'\) is needed for these two blocks.

Unitarity implies \(0\le S\le1\), \(1-S^2=U_{AB}U_{AB}^*=U_{BA}^*U_{BA}\), and \(\|T\|_{\rm HS}^2=q-s\). Thus

\[
\|S-1\|_{\rm HS}^2\le s,\qquad
v=q-s-q\tau^2,\qquad
q(1-\tau)\le s+v.
\tag{10}
\]

The last inequality follows from \(s+v=q(1-\tau^2)\) and \(0\le\tau\le1\). Hence \(\|T-1\|_{\rm HS}^2=2q(1-\tau)-s\le s+2v\). Adding all four blocks gives

\[
\boxed{\quad
\|U-1\|_{\rm HS}^2
\le4s+2v
\le\max\{4/c,2/g\}\,Q.
\quad}
\tag{11}
\]

## Corner displacement

The \(AA\) block reads

\[
W_{AA,I}
=A_IS-SA'_I
=-(A'_I-A_I)-A_I(1-S)+(1-S)A'_I.
\tag{12}
\]

Although \(A\) and \(A'\) may have arbitrarily large operator norms, the last two terms can be controlled through the off-block entries of \(W\). The positive contraction inequality \((1-S)^2\le1-S^2\) yields

\[
\begin{aligned}
\|A_I(1-S)\|_{\rm HS}
&\le\|A_IU_{AB}\|_{\rm HS}
\le\|W_{AB,I}\|_{\rm HS}+\|B_I\|_{\rm op}\sqrt s,\\
\|(1-S)A'_I\|_{\rm HS}
&\le\|U_{BA}A'_I\|_{\rm HS}
\le\|W_{BA,I}\|_{\rm HS}+\|B_I\|_{\rm op}\sqrt s.
\end{aligned}
\tag{13}
\]

These estimates are trace inequalities against \(A_I^2\) and \((A'_I)^2\); they do not assert a false Loewner inequality for their noncommuting products. Applying the tuple triangle inequality to (12), then Cauchy–Schwarz to the three distinct block contributions, gives

\[
\boxed{\quad
\|\Delta\|_{\rm HS}
\le\sqrt3\,\sqrt Q+2B_*\sqrt s
\le\left(\sqrt3+\frac{2B_*}{\sqrt c}\right)\sqrt Q.
\quad}
\tag{14}
\]

This removes the dependence on the norm of the competing corner.

## Normal chord

Normality means orthogonality to all allowed internal corner variations and to all gauge-orbit tangents. Therefore

\[
\langle Y,\Delta\rangle=0,\qquad
\sum_I[D_I,Y_I]=0.
\tag{15}
\]

The second relation also gives \(\sum_I\operatorname{Tr}Y_I[D_I,U]=0\) for every complex matrix \(U\), by cyclicity. Since \(W=[D,U]-U\Delta\) and \(D'-D=-WU^*\), the only surviving terms are

\[
\langle Y,D'-D\rangle
=\operatorname{Re}\sum_I\operatorname{Tr}Y_I(U-1)\Delta_I
-\operatorname{Re}\sum_I\operatorname{Tr}Y_IW_I(U^*-1).
\tag{16}
\]

For nine spatial matrices, trace Hölder followed by the tuple Cauchy–Schwarz inequality bounds this by

\[
|\langle Y,D'-D\rangle|
\le3a(Y)\|U-1\|_{\rm HS}
\bigl(\|\Delta\|_{\rm HS}+\sqrt Q\bigr).
\tag{17}
\]

Equations (11) and (14) prove (5), with exactly the constant (4). Expanding the squared distance proves (6).

## Regular base and normal image

The full set \(\mathcal C_B\) is closed. Indeed, for a convergent sequence \(U_k(A^{(k)}\oplus B)U_k^*\), the corners \(A^{(k)}\) are bounded in Hilbert–Schmidt norm, and compactness of \(U(M)\) gives a convergent subsequence of both factors.

Let \(\mathcal A_B^\circ\) denote the open subset where the least squared singular value \(c(A)\) in (3) is positive. The corresponding regular base is the image of

\[
U(M)\times_{U(n)\times U(1)}\mathcal A_B^\circ.
\tag{18}
\]

The subgroup is \(H=\{\operatorname{diag}(V,z1_q):V\in U(n),\ z\in U(1)\}\). It acts by the usual block transformation on \(U(M)\) and by conjugation on \(A\); its scalar spectator factor fixes \(B\). The quotient is a smooth manifold even when \(A\) has an internal stabilizer, since the action on the group factor is free. This slice-identification subgroup is not the generally smaller point stabilizer of \(D\).

This parametrization is injective. If two base representations give the same tuple, apply the polar argument with \(Q=0\): (9) forces the off-block entries of \(U\) to vanish, and the spectator block to be scalar; the remaining corner unitary is precisely the equivalence in (18). This comparison also allows an arbitrary possibly nongapped second corner. Its differential is injective for the same reason: vanishing of a tangent tuple first forces its off-block gauge generator to vanish by (3), then forces its spectator generator to be scalar by (1), while the remaining corner generator is absorbed by the quotient.

For embeddedness, the map from the full associated bundle with fiber \(\mathcal A_B\) to \(\mathcal C_B\) is proper, since bounded image norm bounds \(A\) and the group is compact. The good image is exactly the locus where the complex kernel of \(V\mapsto(D_IV-VB_I)_I\), on \(M_{M,q}(\mathbb C)\), has dimension one. This is relatively open in \(\mathcal C_B\): that dimension is always at least one there, and kernel dimension is upper semicontinuous. Restricting the proper map to this open image gives a proper injective immersion, hence an embedding. Thus (18) is an embedded regular submanifold, denoted \(\mathcal M_B\).

The quantity \(c(A)\), hence \(K(A)=K(c(A),g,B_*)\), is well defined on \(\mathcal M_B\) and continuous. Consider its open normal cone

\[
\mathcal T_B=
\{(D,Y)\in N\mathcal M_B:
a(Y)<1/(4K(D))\}.
\tag{19}
\]

The normal addition map \(\Phi(D,Y)=D+Y\) is injective on \(\mathcal T_B\): (6) makes \(D\) the unique global closest point to its image in the same closed set \(\mathcal C_B\).

It is also a local diffeomorphism. Taking the quadratic coefficient of (5) along a smooth base curve gives the shape-operator estimate

\[
\|S_Y\|_{\rm op}\le2K(D)a(Y)<1/2.
\tag{20}
\]

The differential of normal addition is triangular in tangent and normal directions, with tangential block \(1-S_Y\). Thus it is invertible. The globally injective local diffeomorphism \(\Phi\) maps \(\mathcal T_B\) diffeomorphically onto an open gauge-invariant subset of the actual coordinate space.

The closest-point map on this image is globally two-Lipschitz. For \(X=D+Y\) and \(X'=D'+Y'\) in the image, add the two comparisons (6) with their coefficients replaced by \(1/2\). The result is

\[
\langle X-X',D-D'\rangle
\ge\tfrac12\|D-D'\|_{\rm HS}^2,\qquad
\|D-D'\|_{\rm HS}\le2\|X-X'\|_{\rm HS}.
\tag{21}
\]

## Exact Hilbert-space interpretation

The Riemannian base measure is not product Lebesgue measure on the corner and Haar measure on the orbit. With \(\mathcal L_{A,B}Z=(A_IZ-ZB_I)_I\), it has density

\[
d\operatorname{vol}_{\mathcal M_B}
=c_B\det_{\mathbb C}(\mathcal L_{A,B}^*\mathcal L_{A,B})\,
dA\,d\nu_{U(M)/(U(n)\times U(1))}.
\tag{22}
\]

Here \(d\nu\) is a fixed quotient Haar measure and \(c_B>0\) is constant in \(A\). To see the factor, the internal corner tangent is orthogonal to the cross and spectator orbit tangents. The cross metric is the realification of \(\mathcal L_{A,B}^*\mathcal L_{A,B}\), so the square root of its real determinant is its complex determinant. The spectator orbit metric depends only on \(B\), and its determinant is absorbed into \(c_B\). Changing a local quotient representative introduces a triangular tangent transformation and does not change this density.

Equip the normal bundle with base Riemannian volume and Euclidean fiber volume. In these measures the change-of-variables density of \(\Phi\) is

\[
\mathcal J(D,Y)=\det(1-S_Y)>0.
\tag{23}
\]

The normal connection affects the off-diagonal block of the differential and not this determinant. Consequently

\[
u(D,Y)\longmapsto
\psi(\Phi(D,Y))=\mathcal J(D,Y)^{-1/2}u(D,Y),
\tag{24}
\]

extended by zero off the normal image, is a unitary map from \(L^2(\mathcal T_B,d\operatorname{vol}_{\mathcal M_B}\,dY)\) onto the ambient \(L^2\) space supported in \(\Phi(\mathcal T_B)\). It intertwines the gauge action, because the base, the normal metric, and the Jacobian are invariant. The same statement holds after tensoring by the complete ambient fermion space. Restricting (24) to equivariant sections therefore gives an exact isometry into the full physical singlet Hilbert space. The central \(U(1)\) acts trivially on the adjoint coordinates and fermions, so \(U(M)\) and \(SU(M)\) impose the same singlet condition here.

This statement includes no nontrivial lower bound for the Gram matrix of arbitrary group-averaged input functions. Instead it uses a globally unique geometric parametrization. To construct a physical trial density by (24), one must actually supply normal-bundle sections with the correct residual equivariance, bundle measure, and form regularity. This includes the relative \(U(1)\) in the subgroup of (18), not only corner \(SU(n)\). The map is an \(L^2\) isometry and preserves the spectrum and entropy of any density operator on that section space; an energy comparison additionally requires derivatives of both measure factors and the induced connection.

In particular, the cross normal fiber has only eight complex matrix directions:

\[
\sum_I(A_IY_{AB,I}-Y_{AB,I}B_I)=0,\qquad
\dim_{\mathbb R}N_D\mathcal M_B
=16nq+8(q^2-1)+9.
\tag{25}
\]

The first constraint has complex codimension \(nq\) by (3). Orthogonality to the internal corner variations makes each \(Y_{AA,I}\) scalar; total tracelessness couples this scalar to the spectator trace. The remaining spectator normal directions have dimension \(8(q^2-1)\), and the relative center has dimension nine. Thus an input construction using nine independent cross matrices cannot be inserted into (24) without an additional reduction or a controlled change of variables.

## Scale limitation

For the [translated expander family](translated-expander-gap.md), scaled by \(\Lambda\) and with \(\zeta=q/n\), the bound proved in this note has the sizes

\[
g\asymp\Lambda^2,\qquad
c\asymp\Lambda^2\zeta,\qquad
B_*=O(\Lambda),\qquad
K=O((\Lambda\zeta)^{-1}).
\tag{26}
\]

Thus the theorem guarantees a normal operator-norm width of order \(\Lambda\zeta\). It does not prove a width of order \(\sqrt c=\Lambda\sqrt\zeta\). This loss matters for the physical trial construction.

For example, a naive isotropic cross oscillator at frequency \(\omega\) has characteristic operator-norm width of order \(\omega^{-1/2}\). Fitting that scale into the guaranteed cone would suggest \(\omega\gtrsim(\Lambda\zeta)^{-2}\), with normalized oscillator cost of order \(1/(\Lambda^2\zeta)\); the classical spectator quartic cost is of order \(\zeta\Lambda^4\). These two expressions cannot both tend to zero as \(\zeta\downarrow0\). This is a limitation of that direct use of the present width, not an impossibility theorem for a more structured normal state or a sharper geometric estimate.

The later [improved reach](fixed-spectator-reach.md) does prove width proportional to \(\Lambda\sqrt\zeta\), by an exact spectator-column cancellation. The two costs in that improved design calculation are \(\Lambda^{-2}\) and \(\zeta\Lambda^4\), which can both vanish. Thus the preceding conflict limits only direct use of this note's older estimate; it is not a remaining geometric obstruction.

The result establishes global nearest-point uniqueness, a smooth gauge-invariant normal chart, and the associated exact Hilbert-space map. A physical recovery theorem still needs a compatible eight-direction charged screen, quantitative control of the induced kinetic and Jacobian terms, and a useful bound on the complete interacting energy. No rank-pressure inequality or thermal limit follows from the geometric theorem alone.
