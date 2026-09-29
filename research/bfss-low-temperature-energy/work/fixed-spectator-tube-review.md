# Fixed spectator tube review

The geometric and Hilbert-space claims in [Fixed spectator tube](fixed-spectator-tube.md) pass independent review. The complete [entry](../ENTRY.md), [problem](../input/problem.md), source note, and the relevant normal-tube metric derivation were read. The scope is a normal chart and an exact isometry on its open normal cone. An interacting energy comparison or a singlet recovery theorem is not established.

The reviewed source has 26 displayed equations. Its isometry in equation (24) explicitly uses sections on the restricted cone \(\mathcal T_B\). The source's induced base Riemannian volume is correct; replacing it by flat corner measure would require the additional determinant described below.

## Regular base

Put \(G=U(M)\) and \(H=\{\operatorname{diag}(V,z1_q):V\in U(n),\ z\in U(1)\}\). The group \(H\) identifies slice representatives. It is not generally the stabilizer of a particular tuple: that stabilizer is \(Z_{U(n)}(A)\times U(1)\). Its dimension may vary with \(A\), but the associated bundle \(G\times_H\mathcal A_B^\circ\) remains smooth because the action on its group factor is free.

The full map

\[
G\times_H\mathcal A_B\longrightarrow\mathcal C_B,
\qquad [U,A]\longmapsto U(A\oplus B)U^*,
\]

is proper. Indeed, \(\|A\|_{\rm HS}^2=\|D\|_{\rm HS}^2-\|B\|_{\rm HS}^2\) controls the corner along every bounded image sequence, and \(G\) is compact. This also proves that \(\mathcal C_B\) is closed.

For an arbitrary tuple \(D\) in the ambient space, define

\[
\mathscr I_D:V\longmapsto(D_IV-VB_I)_{I=1}^9,
\qquad V\in M_{M,q}(\mathbb C).
\]

At \(D=A\oplus B\), its kernel splits into the corner–spectator intertwiners and the commutant of \(B\). Hence

\[
\dim_{\mathbb C}\ker\mathscr I_D=1
\quad\Longleftrightarrow\quad c(A)>0.
\]

The kernel dimension is at least one everywhere on \(\mathcal C_B\), and upper semicontinuity makes this multiplicity-one locus relatively open there. Irreducibility of \(B\) means that a nonzero intertwiner into a Hermitian tuple determines a reducing copy of \(B\); the multiplicity-one condition therefore makes the distinguished spectator summand unique. No additional permutation quotient remains.

At a regular point, the differential of the parametrization has kernel exactly the infinitesimal \(H\)-action. The off-block equation uses \(L_{A,B}^*L_{A,B}\ge c\), the spectator equation uses the scalar commutant of \(B\), and the remaining corner generator is absorbed by the variation of \(A\). Thus the map is an injective immersion. Restricting the proper full map to the relatively open multiplicity-one locus makes its inverse continuous. This proves embeddedness without assuming that the corner stabilizer is constant.

## Chord and normal image

The source's polar alignment is compatible with singular square blocks: right multiplication by a corner unitary makes \(U_{AA}\) positive, and the independent spectator phase makes \(\operatorname{Tr}U_{BB}\) nonnegative. Neither operation changes the represented competitor. The bounds

\[
Q\ge cs+gv,\qquad
\|U-1\|_{\rm HS}^2\le\max\{4/c,2/g\}Q,
\qquad
\|\Delta\|_{\rm HS}\le\left(\sqrt3+\frac{2B_*}{\sqrt c}\right)\sqrt Q
\]

have the stated constants. The corner-displacement estimate uses trace inequalities against positive matrices, so it does not require commuting products. Normality eliminates both the linear corner displacement and the orbit tangent. Trace Hölder and Cauchy–Schwarz across the nine spatial directions give the factor three in the chord estimate. In particular, the argument does not need a bound on the competing corner or a positive gap for that competitor.

For the resulting chord bound, write \(X=D+Y\) and \(\delta=D'-D\). Direct expansion gives

\[
\|X-D'\|^2-\|Y\|^2
\ge(1-2K(D)a(Y))\|\delta\|^2.
\]

Thus every \((D,Y)\in\mathcal T_B\) has \(D\) as its unique nearest point in the same closed set \(\mathcal C_B\). This proves global injectivity of normal addition, including comparisons against singular points of \(\mathcal C_B\).

For a smooth base curve with initial velocity \(v\), the quadratic coefficient of the chord estimate is

\[
\frac12|\langle Y,\mathrm{II}(v,v)\rangle|
\le K(D)a(Y)\|v\|^2.
\]

Consequently \(\|S_Y\|\le2K(D)a(Y)<1/2\). The normal-addition differential has invertible tangential block \(1-S_Y\), and the remaining normal block is the identity in a connection-horizontal splitting. The cone is open because \(c(A)>0\) and \(K(A)\) are continuous. An injective local diffeomorphism therefore gives the claimed global diffeomorphism onto an open gauge-invariant image.

Applying the nearest-point inequality at two image points and adding it gives

\[
\langle X-X',D-D'\rangle\ge\frac12\|D-D'\|^2.
\]

The global two-Lipschitz estimate for the closest-point map follows with the stated sign and constant. It does not require the image to be convex.

## Measure and singlet isometry

In the induced base metric and Euclidean normal metric, the normal connection makes the coordinate differential triangular. Its volume density is therefore exactly

\[
\mathcal J(D,Y)=\det_{T_D\mathcal M_B}(1-S_Y)>0.
\]

This verifies the map

\[
L^2(\mathcal T_B,d\mathrm{vol}_{\mathcal M_B}\,dY;\mathcal F_M)
\longrightarrow
L^2(\Phi(\mathcal T_B),dX;\mathcal F_M),
\qquad
\psi(\Phi(D,Y))=\mathcal J(D,Y)^{-1/2}u(D,Y).
\]

Zero extension embeds the target as the ambient subspace supported in the normal image. The map is unitary onto that subspace. This is an \(L^2\) statement; arbitrary zero-extended inputs are not thereby asserted to belong to the Hamiltonian form domain.

The source's induced base volume includes a nonconstant orbit density. More explicitly, use the reference metric \(-\operatorname{Tr}(KL)\) on \(\mathfrak u(M)\), normalized quotient Haar measure \(d\nu\) on \(G/H\), and flat Hilbert–Schmidt measure \(dA\) on the affine corner slice. Let \(v_0\) be the reference volume of \(G/H\), and let \(d_B\) be the square root of the real Gram determinant of \(K\mapsto([K,B_I])_I\) on \(\mathfrak{su}(q)\). Then

\[
d\mathrm{vol}_{\mathcal M_B}
=v_0d_B\det_{\mathbb C}(L_{A,B}^*L_{A,B})\,d\nu\,dA.
\]

This is a local disintegration, or equivalently the invariant associated-bundle measure; it does not assert global product coordinates. A different local quotient lift adds corner gauge derivatives that are absorbed by a triangular change in the corner tangent coordinate. The determinant is a complex determinant without an additional square root: the reference cross metric is \(2\|Z\|_{\rm HS}^2\), and every complex off-block singular direction contributes two real directions. The remaining spectator-orbit factor is fixed because \(B\) is fixed. For \(q=1\), its empty determinant is one. Formula (24) in the source needs only \(\mathcal J^{-1/2}\) because it already uses the induced base volume. An isometry starting from flat \(dA\,dY\) would additionally require the inverse square root of this base density.

The geometric map intertwines the full gauge action. An explicit honest fermion representation is

\[
\mathcal F_M=\Lambda^\bullet\!\left(\mathbb C^8\otimes\mathfrak{sl}_M(\mathbb C)\right),
\qquad
R(U)=\Lambda^\bullet(1\otimes\operatorname{Ad}_U).
\]

The scalar center acts trivially. Its infinitesimal action is the prescribed Majorana gauge action; the possible normal-ordering trace vanishes because the adjoint generator is traceless. Thus \(U(M)\) and \(SU(M)\) singlets coincide.

Restricting to fully equivariant sections gives the exact singlet isometry claimed in the source. On slice representatives, equivariance must hold under all of \(H\), including its relative \(U(1)\); \(SU(n)\)-equivariance alone would not suffice. The source does not insert an unspecified fermion vacuum or claim that arbitrary corner states already satisfy this condition. Isometric transport preserves the nonzero spectrum and entropy of a density operator on the correct section space.

## Normal dimension and limitation

The cross normal condition is \(L_{A,B}^*Y_{AB}=0\). Since \(L_{A,B}\) is injective, this constraint has complex rank \(nq\) in a space of dimension \(9nq\). The cross normal dimension is therefore \(8nq\) complex, or \(16nq\) real. It need not come with a canonical global choice of eight matrix coordinates.

Internal corner orthogonality makes each \(Y_{AA,I}\) scalar. Tracelessness couples those scalars to the spectator traces. The traceless spectator normal part has real dimension \(9(q^2-1)-(q^2-1)=8(q^2-1)\), and the relative center contributes nine. Hence

\[
\dim_{\mathbb R}N_D\mathcal M_B
=16nq+8(q^2-1)+9,
\]

agreeing with subtraction of the base dimension from \(9(M^2-1)\).

The translated-family scaling gives \(K=O((\Lambda\zeta)^{-1})\) and only the guaranteed operator-norm width \(\Lambda\zeta\). The two stated naive oscillator and spectator costs cannot both vanish: \(1/(\Lambda^2\zeta)\to0\) would force \(\zeta\Lambda^4\to\infty\). This does not exclude a sharper geometric bound or a different normal state.

The review therefore confirms the chart and the exact restricted-cone Hilbert-space map. It does not supply an eight-direction charged screening state, a controlled conversion of the existing nine-coordinate construction, bounds on the Jacobian and connection derivatives in the physical energy, or a rank-pressure inequality.
