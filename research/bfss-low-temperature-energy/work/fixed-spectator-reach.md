# Fixed spectator reach

The global fixed-spectator tube has a width proportional to the square root of the smaller orbit gap. The factor involving the spectator norm in the earlier [fixed-spectator tube](fixed-spectator-tube.md) is unnecessary. The improvement follows by retaining only the spectator column of the chord and using the exact block structure of a normal vector. It holds against every competing corner tuple, without a bound on that tuple or on the original corner.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This note proves a geometric improvement and updates the resulting scale calculation. It does not construct a charged state in the eight-direction normal fiber or bound the complete physical Hamiltonian after the singlet isometry.

The complete proof passed the [independent review](fixed-spectator-reach-review.md), which also proves a sharper local shape bound.

## Statement

Use the notation of [Fixed spectator tube](fixed-spectator-tube.md): \(B\) is a fixed irreducible Hermitian nine-tuple with adjoint gap \(g>0\), \(D=A\oplus B\) is traceless, and its cross intertwiner operator satisfies

\[
\sum_I\|A_IZ-ZB_I\|_{\rm HS}^2\ge c\|Z\|_{\rm HS}^2,
\qquad
h=\min\{c,g\}>0.
\tag{1}
\]

Let \(\mathcal C_B\) be the closed set of all unitary conjugates of \(A'\oplus B\), where each \(A'_I\) is Hermitian and \(\operatorname{Tr}A'_I=-\operatorname{Tr}B_I\). Its regular base \(\mathcal M_B\) consists of tuples with a positive cross gap. If \(Y\in N_D\mathcal M_B\) and \(a(Y)=\max_I\|Y_I\|_{\rm op}\), then

\[
\boxed{\quad
|\langle Y,D'-D\rangle|
\le\frac{12a(Y)}{\sqrt h}\|D'-D\|_{\rm HS}^2
\qquad(D'\in\mathcal C_B).
\quad}
\tag{2}
\]

In particular,

\[
\|D+Y-D'\|_{\rm HS}^2
\ge\|Y\|_{\rm HS}^2+
\left(1-\frac{24a(Y)}{\sqrt h}\right)
\|D'-D\|_{\rm HS}^2.
\tag{3}
\]

Thus \(D\) is the unique global nearest point in \(\mathcal C_B\) whenever \(a(Y)<\sqrt h/24\). The smaller open cone

\[
\boxed{\quad a(Y)<\frac{\sqrt{\min\{c(D),g\}}}{48}\quad}
\tag{4}
\]

has a uniform one-half distance coefficient in (3). No spectator norm appears in these constants.

## Competitor column

Write an arbitrary competitor as \(D'=U(A'\oplus B)U^*\). Right multiplication of \(U\) by \(\operatorname{diag}(1_n,e^{i\theta}1_q)\) does not change \(D'\). Choose this phase so that \(T=U_{BB}\) has nonnegative real trace. No corner polar alignment is needed. Define

\[
\begin{aligned}
W_I&=D_IU-U(A'_I\oplus B_I),&
Q&=\sum_I\|W_I\|_{\rm HS}^2=\|D'-D\|_{\rm HS}^2,\\
s&=\|U_{AB}\|_{\rm HS}^2=\|U_{BA}\|_{\rm HS}^2,&
\tau&=q^{-1}\operatorname{Tr}T,\qquad
v=\|T-\tau1_q\|_{\rm HS}^2.
\end{aligned}
\tag{5}
\]

The two blocks \(W_{AB,I}=A_IU_{AB}-U_{AB}B_I\) and \(W_{BB,I}=[B_I,T]\) give

\[
Q\ge cs+gv\ge h(s+v).
\tag{6}
\]

Let \(E_B:\mathbb C^q\hookrightarrow\mathbb C^{n+q}\) be the standard spectator inclusion. Put

\[
N=U^*E_B-E_B
=\begin{pmatrix}U_{BA}^*\\T^*-1_q\end{pmatrix}.
\tag{7}
\]

Unitarity gives \(\|T\|_{\rm HS}^2=q-s\), hence \(s+v=q(1-\tau^2)\) and \(0\le\tau\le1\). Therefore

\[
\begin{aligned}
\|T-1\|_{\rm HS}^2
&=2q(1-\tau)-s\le s+2v,\\
\|N\|_{\rm HS}^2
&=s+\|T-1\|_{\rm HS}^2
\le2(s+v)\le2Q/h.
\end{aligned}
\tag{8}
\]

This estimate uses only the spectator column of \(U^*-1\). The identity \(D'-D=-WU^*\) now reads

\[
(D'-D)E_B=-WE_B-WN.
\tag{9}
\]

Unlike an estimate of the full corner displacement \(A'-A\), this formula has no factor involving \(\|B\|\).

## Normal cancellation

Orthogonality to all traceless internal corner variations makes \(Y_{AA,I}=y_I1_n\), with real \(y_I\). Set

\[
R_I=Y_{AB,I},\qquad
Z_I=Y_{BB,I}-y_I1_q,\qquad
C_I=\begin{pmatrix}2R_I\\Z_I\end{pmatrix}.
\tag{10}
\]

Here \(|y_I|\le a(Y)\), \(\|R_I\|_{\rm op}\le a(Y)\), and \(\|Z_I\|_{\rm op}\le2a(Y)\). In particular \(\|C_I\|_{\rm op}\le2\sqrt2\,a(Y)\).

Every chord \(D'-D\) is Hermitian and traceless. Subtracting \(y_I1_{n+q}\) from \(Y_I\) thus leaves its pairing with that chord unchanged. The \(AA\) block of the shifted normal is zero, and its two off-block contributions are conjugates. Consequently

\[
\langle Y,D'-D\rangle
=\operatorname{Re}\sum_I
\operatorname{Tr}\bigl(C_I^*(D'_I-D_I)E_B\bigr).
\tag{11}
\]

The factor two in the upper block of \(C_I\) is essential. Orbit normality gives the separate identities

\[
\sum_I(A_IR_I-R_IB_I)=0,\qquad
\sum_I[B_I,Z_I]=0.
\tag{12}
\]

They imply exact complex trace cancellation of the first term in (9):

\[
\begin{aligned}
\sum_I\operatorname{Tr}(C_I^*W_IE_B)
&=2\sum_I\operatorname{Tr}R_I^*
   (A_IU_{AB}-U_{AB}B_I)
 +\sum_I\operatorname{Tr}Z_I[B_I,T]\\
&=0.
\end{aligned}
\tag{13}
\]

The first sum vanishes by the adjoint intertwiner equation in (12); the second vanishes by cyclicity and the second equation in (12). These are complex equalities, so no additional real-part bound is required.

Equations (9), (11), and (13) reduce the entire normal pairing to a quadratic remainder:

\[
\begin{aligned}
|\langle Y,D'-D\rangle|
&=\left|\operatorname{Re}\sum_I
  \operatorname{Tr}(C_I^*W_IN)\right|\\
&\le2\sqrt2\,a(Y)\|N\|_{\rm HS}
     \sum_I\|W_I\|_{\rm HS}\\
&\le2\sqrt2\,a(Y)\sqrt{2Q/h}\,3\sqrt Q
=\frac{12a(Y)}{\sqrt h}Q.
\end{aligned}
\tag{14}
\]

Trace Hölder is applied to rectangular matrices of compatible sizes. The only spatial factor is \(\sqrt9=3\). This proves (2), and squared-distance expansion proves (3).

## Geometric consequence

The closedness and embeddedness proof for \(\mathcal C_B\) and \(\mathcal M_B\) in [Fixed spectator tube](fixed-spectator-tube.md#regular-base-and-normal-image) is unchanged. Use the least squared cross singular value \(c(D)\) in (4); it is continuous and invariant under changes of slice representative.

On this larger cone, normal addition is globally injective because every image point has a unique nearest point in the same closed set \(\mathcal C_B\). Differentiating (2) along a base curve gives

\[
\|S_Y\|_{\rm op}
\le\frac{24a(Y)}{\sqrt{\min\{c(D),g\}}}<\frac12.
\tag{15}
\]

Its differential is therefore invertible. The normal map is a diffeomorphism onto an open gauge-invariant subset of the physical coordinate space. Adding (3) at two image points gives the same global two-Lipschitz nearest-point projection as before.

The exact singlet Hilbert-space map also extends to this larger cone. Its measures remain the induced base measure, including \(\det_{\mathbb C}(L_{A,B}^*L_{A,B})\), and normal Jacobian \(\det(1-S_Y)\). All residual-equivariance, complete-fermion, and form-domain requirements in the [earlier Hilbert-space statement](fixed-spectator-tube.md#exact-hilbert-space-interpretation) remain in force. No bounds for derivatives of either determinant are inferred from their positivity.

## Scale consequence

For the localized [translated expander family](translated-expander-gap.md), write \(\zeta=q/n\). Its available gap bounds have the sizes

\[
g_{\rm scaled}\asymp\Lambda^2,\qquad
c_{\rm available}\asymp\Lambda^2\zeta.
\tag{16}
\]

The guaranteed normal operator-norm width is now a constant times \(\Lambda\sqrt\zeta\). The previous \(\Lambda\zeta\) width is therefore a loss of that earlier global estimate, not an established geometric obstruction.

At the level of the same naive oscillator scale calculation, a cross frequency \(\omega\gtrsim(\Lambda^2\zeta)^{-1}\) fits the characteristic width. Its normalized oscillator cost has size \(\zeta\omega\sim\Lambda^{-2}\), whereas the spectator quartic cost has size \(\zeta\Lambda^4\). These two expressions are compatible:

\[
\Lambda=\zeta^{-1/6}
\quad\Longrightarrow\quad
\Lambda^{-2}\asymp\zeta\Lambda^4\asymp\zeta^{1/3}.
\tag{17}
\]

This removes the earlier scale obstruction in that design calculation. It does not prove that a localized charged normal state has those total costs. The cross normal fiber still has only eight complex matrix directions; a compatible screening construction, controlled normal projection, Jacobian and connection estimates, and the full interacting energy comparison remain necessary. No rank-pressure inequality or thermal limit is claimed.
