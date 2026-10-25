# Separated core curvature

A spatially separated core has a rank-uniform curvature comparison when the complement's residual operator norm is controlled relative to the separation. For a commuting complement, a sufficiently large fixed separation makes the core compression contractive. A rank-one complement automatically belongs to this case.

The complement's commuting centers may have arbitrary diameter. The estimate retains its noncommuting residual explicitly; the empty-annulus condition alone has not been shown to control that term.

The [entry](../ENTRY.md) was read in full. The nearest-point inputs are the normality condition and the [nearest cluster operator-width bound](nearest-cluster-operator-width.md). The proof below applies to the actual nearest tuple, rather than treating an arbitrary fixed slice as a nearest-point decomposition.

## Block data

Let \(X=(X_I)_{I=1}^d\) be a Hermitian tuple and \(C\) a globally nearest commuting tuple. Choose a joint spectral projection \(P\), put \(Q=I-P\), and subtract a common scalar center from every component. Write

\[
X_I=
\begin{pmatrix}B_I&Z_I\\ Z_I^*&D_I\end{pmatrix},
\qquad
C_I=
\begin{pmatrix}C_I^P&0\\0&C_I^Q\end{pmatrix},
\qquad
D_I=C_I^Q+V_I.
\tag{1}
\]

Thus \(V_I=Q(X_I-C_I)Q\). Define

\[
\begin{aligned}
b^2&=\sum_I\|B_I\|_{\rm op}^2,&
c^2&=\sum_I\|C_I^P\|_{\rm op}^2,\\
h^2&=\sum_I\|V_I\|_{\rm op}^2,&
z^2&=\sum_I\|Z_I\|_{\rm HS}^2.
\end{aligned}
\tag{2}
\]

In a common eigenbasis of the complement centers, let their joint eigenvalue vectors be \(q_a\in\mathbb R^d\). Assume \(|q_a|\ge G\) for every complementary color. There is no upper bound on \(|q_a|\).

For any tuple \(T\), write

\[
\kappa(T)^2=\sum_{I<J}\|[T_I,T_J]\|_{\rm HS}^2.
\tag{3}
\]

## Core curvature pairing

Define the core and compressed ambient curvatures

\[
F^B_{IJ}=[B_I,B_J],\qquad
F^P_{IJ}=P[X_I,X_J]P.
\]

Block multiplication gives the exact identity

\[
F^P_{IJ}=F^B_{IJ}+Z_IZ_J^*-Z_JZ_I^*.
\tag{4}
\]

The term on the right need not have favorable sign. Pairing it against the intrinsic core curvature nevertheless costs only a core-width factor times the cross-block second moment:

\[
\begin{aligned}
\left|
\sum_{I<J}\langle F^B_{IJ},Z_IZ_J^*-Z_JZ_I^*\rangle_{\rm HS}
\right|
&\le
4\sum_{I<J}\|B_I\|_{\rm op}\|B_J\|_{\rm op}
\|Z_I\|_{\rm HS}\|Z_J\|_{\rm HS}\\
&\le2b^2z^2.
\end{aligned}
\tag{5}
\]

For the first line use \(\|[B_I,B_J]\|_{\rm op}\le2\|B_I\|_{\rm op}\|B_J\|_{\rm op}\) and trace Cauchy–Schwarz on both rectangular products. The second line follows from \(2\sum_{I<J}a_Ia_J\le(\sum_Ia_I)^2\), followed by Cauchy–Schwarz in \(I\).

Taking the inner product of (4) with \(F^B\), then using \(uv\le(u^2+v^2)/2\), proves

\[
\boxed{
\kappa(B)^2\le\|F^P\|_{\rm pair}^2+4b^2z^2.
}
\tag{6}
\]

This bound is algebraic and needs no nearestness assumption. Its significance is that it avoids replacing the cross curvature by a quartic bound in the unrestricted cross-block amplitude.

## Normality and the exterior gap

Global nearestness implies

\[
\sum_I[C_I,X_I]=0.
\]

Its \(P,Q\) block is

\[
\boxed{\sum_I Z_IC_I^Q=\sum_I C_I^PZ_I.}
\tag{7}
\]

Define the center wedge

\[
(\mathcal L_Q Z)_{IJ}=Z_JC_I^Q-Z_IC_J^Q,\qquad I<J.
\]

Columnwise Euclidean wedge algebra and (7) give

\[
\begin{aligned}
\|\mathcal L_Q Z\|_{\rm pair}^2
&=\sum_a|q_a|^2\sum_I\|Z_{I,a}\|^2
-\left\|\sum_I Z_IC_I^Q\right\|_{\rm HS}^2\\
&\ge G^2z^2-\left\|\sum_I C_I^PZ_I\right\|_{\rm HS}^2\\
&\ge(G^2-c^2)z^2.
\end{aligned}
\tag{8}
\]

Here \(Z_{I,a}\) is a column vector in the core space. The final estimate is the operator-norm Cauchy–Schwarz bound for the row of matrices \(C_I^P\). No complement dimension appears.

The actual off-block curvature is

\[
P[X_I,X_J]Q
=-\mathcal L_Q Z_{IJ}
+(B_IZ_J-B_JZ_I)
+(Z_IV_J-Z_JV_I).
\tag{9}
\]

Both error wedges have direct rank-independent bounds:

\[
\sum_{I<J}\|B_IZ_J-B_JZ_I\|_{\rm HS}^2
\le2b^2z^2,
\]

\[
\sum_{I<J}\|Z_IV_J-Z_JV_I\|_{\rm HS}^2
\le2h^2z^2.
\tag{10}
\]

Consequently, if \(G>c\), define

\[
a=\sqrt{G^2-c^2}-\sqrt2(b+h).
\tag{11}
\]

Equations (8)–(10) imply

\[
\boxed{
\|P[X,X]Q\|_{\rm pair}\ge a z
\quad\text{whenever }a>0.
}
\tag{12}
\]

This is the step that retains the complement residual. A joint-center gap by itself does not remove the \(h\) term in (11).

## Uniform comparison

The full Hilbert–Schmidt curvature contains the two adjoint off-block corners. Therefore

\[
\kappa(X)^2
=\|F^P\|_{\rm pair}^2
+2\|P[X,X]Q\|_{\rm pair}^2
+\|Q[X,X]Q\|_{\rm pair}^2
\ge\|F^P\|_{\rm pair}^2+2a^2z^2.
\tag{13}
\]

Combining (6) and (13) proves the explicit estimate

\[
\boxed{
\kappa(PXP)^2
\le\max\left\{1,\frac{2b^2}{a^2}\right\}\kappa(X)^2,
\qquad
a=\sqrt{G^2-c^2}-\sqrt2(b+h)>0.
}
\tag{14}
\]

In particular, it is contractive if

\[
\boxed{
G^2\ge c^2+2(2b+h)^2.
}
\tag{15}
\]

No curvature, amplitude, or dimension term has been discarded from the original tuple.

## Ball and commuting complement

Suppose the core centers lie in a ball of radius \(R>0\), centered at the scalar shift used in (1), and every complementary center has distance at least \(\Lambda R\) from that ball. Then

\[
G\ge(\Lambda+1)R,\qquad c\le\sqrt d\,R.
\tag{16}
\]

For \(d=9\), the nearest cluster operator-width theorem gives

\[
\|P(X_I-C_I)P\|_{\rm op}\le292R,
\qquad \|B_I\|_{\rm op}\le293R,
\qquad b\le293\sqrt d\,R.
\tag{17}
\]

The number \(293\) here uses that nine-coordinate theorem; no assertion that it is the optimal constant is made.

If the complement itself equals its commuting projection, \(V_I=0\), then \(h=0\). Equations (15)–(17) show that

\[
\boxed{
\Lambda+1\ge\sqrt{d(1+8\cdot293^2)}
\quad\Longrightarrow\quad
\kappa(PXP)^2\le\kappa(X)^2,
\qquad d=9.
}
\tag{18}
\]

Thus a sufficiently large fixed separation gives a rank-uniform contraction for arbitrary complement diameter and arbitrary cross-block amplitude in this subclass. The cross amplitude is controlled through its actual ambient curvature, not assumed small beforehand.

A one-dimensional complement automatically has \(V_I=0\), because the residual has zero diagonal in every joint eigenbasis of a globally nearest tuple. Hence (18) applies to a rank-one complement without adding an assumption on its internal dynamics.

More generally, (14) applies whenever the complement residual satisfies an operator bound \(h\le H R\) with fixed \(H\), after increasing the fixed separation accordingly. The residual may couple arbitrarily distant complement centers, provided this displayed operator bound holds.

## Remaining separated class

The original spatially local question permits an unrestricted noncommuting complement. In that setting, nearestness provides normality (7) and the core-width bound (17), but no estimate \(h=O(R)\) is available. The two terms involving \(V\) in (9) can cancel the center wedge unless controlled jointly with additional ambient curvature.

Thus (14)–(18) settle a genuinely actual-nearest separated subclass, including every rank-one complement. They do not settle the unrestricted empty-annulus problem. A further proof must control the complete complement contribution in (9), or an actual-nearest counterexample must exploit it while respecting the center separation.
