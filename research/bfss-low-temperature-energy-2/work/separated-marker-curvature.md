# Separated marker curvature

Appending an exact block-scalar marker cannot turn an arbitrary spectral compression counterexample into an unbounded spatially separated core counterexample when the core has bounded operator width. The marker's commutator energy controls the buffer curvature that could cancel the intrinsic core commutator.

This is a positive comparison for an actual marker coordinate. A gap in the nearest commuting centers alone does not supply that coordinate. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The actual nearest-point core width used below is [nearest cluster operator width](nearest-cluster-operator-width.md).

## Core pairing

Let \(X_1,\ldots,X_d\) be Hermitian matrices, let \(P\) be an orthogonal projection, and put \(Q=I-P\). Subtract arbitrary core scalar means and define

\[
B_I=PX_IP-b_IP,\qquad Z_I=PX_IQ,\qquad
z^2=\sum_I\|Z_I\|_{\rm HS}^2.
\tag{1}
\]

Suppose that

\[
\max_I\|B_I\|_{\rm op}\le KR.
\tag{2}
\]

No condition is imposed on \(QX_IQ\) or on the rank of either block. Write

\[
\kappa(X)^2=\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad
\kappa(B)^2=\sum_{I<J}\|[B_I,B_J]\|_{\rm HS}^2.
\tag{3}
\]

The exact core curvature identity is

\[
P[X_I,X_J]P=[B_I,B_J]+\mathcal D_{IJ},
\qquad
\mathcal D_{IJ}=Z_IZ_J^*-Z_JZ_I^*.
\tag{4}
\]

Rather than estimating the norm of \(\mathcal D\) in isolation, pair (4) with the intrinsic core curvature. The operator bound in (2) gives

\[
\|[B_I,B_J]\|_{\rm op}\le2K^2R^2,
\]

and therefore

\[
\begin{aligned}
|\langle[B_I,B_J],\mathcal D_{IJ}\rangle_{\rm HS}|
&\le4K^2R^2\|Z_I\|_{\rm HS}\|Z_J\|_{\rm HS},\\
\sum_{I<J}|\langle[B_I,B_J],\mathcal D_{IJ}\rangle_{\rm HS}|
&\le2(d-1)K^2R^2 z^2.
\end{aligned}
\tag{5}
\]

The second line uses
\(\sum_{I<J}z_Iz_J\le(d-1)\sum_Iz_I^2/2\).
Cauchy–Schwarz for the remaining pairing in (4) yields

\[
\kappa(B)^2
\le\kappa(B)\kappa(X)+2(d-1)K^2R^2z^2.
\]

Applying \(ab\le(a^2+b^2)/2\) proves

\[
\boxed{
\kappa(B)^2\le
\kappa(X)^2+4(d-1)K^2R^2z^2.
}
\tag{6}
\]

This is stronger for a bounded core than the elementary estimate
\(\kappa(B)\le\kappa(X)+z^2\). In particular, it charges the cancellation linearly to the squared off-block amplitude, rather than quadratically.

## Exact marker

Append the Hermitian coordinate

\[
X_{d+1}=MQ,\qquad M>0,
\tag{7}
\]

or equivalently its traceless scalar shift. Its added commutator energy is exactly

\[
\mathcal E_{\rm marker}
=\sum_{I=1}^d\|[X_I,MQ]\|_{\rm HS}^2
=2M^2z^2.
\tag{8}
\]

The core compression of the marker is scalar, so it adds no intrinsic core curvature. Combining (6)–(8) gives

\[
\boxed{
\kappa(P(X,MQ)P)^2
\le
\max\left\{1,\,
2(d-1)K^2\frac{R^2}{M^2}\right\}
\kappa(X,MQ)^2.
}
\tag{9}
\]

The constant is independent of rank and of every complementary amplitude. For \(M\ge\sqrt{2(d-1)}KR\), (9) is contractive. The estimate remains finite for any fixed positive ratio \(M/R\); no asymptotic increase of that ratio is needed to exclude an unbounded compression factor.

## Nearest-point extension

Suppose \(C\) is globally nearest to \(X\), and \(P\) commutes with all \(C_I\). Then

\[
\widetilde C=(C_1,\ldots,C_d,MQ)
\]

is globally nearest to \(\widetilde X=(X_1,\ldots,X_d,MQ)\). Indeed, any commuting competitor for the augmented tuple has a commuting first \(d\)-tuple, whose approximation error is at least the original minimum; its last-coordinate error is nonnegative. The displayed \(\widetilde C\) attains that minimum.

If the core centers of \(C\) lie in a ball of radius \(R\) about \(b\), the existing cluster-width theorem gives

\[
\|P(X_I-C_I)P\|_{\rm op}\le292R,\qquad
\|PC_IP-b_IP\|_{\rm op}\le R.
\]

Thus (2) holds with \(K=293\). The augmented core centers remain in the radius-\(R\) ball about \((b,0)\). Every complementary center has marker coordinate \(M\), so its distance from that ball is at least \(M-R\). Taking \(M\ge(\Lambda+1)R\) ensures the requested gap of at least \(\Lambda R\), while (9) gives the uniform bound

\[
\boxed{
\kappa(P\widetilde X P)^2
\le
\max\left\{1,\,
\frac{2(d-1)293^2}{(\Lambda+1)^2}\right\}
\kappa(\widetilde X)^2.
}
\tag{10}
\]

This construction fits the nine-coordinate setting whenever the original tuple uses at most eight coordinates; in particular, a three-coordinate spin example leaves room for the marker.

## Remaining geometric question

Equation (10) rules out the simple strategy of spatially separating an arbitrary nearest-point compression counterexample by appending a block-scalar coordinate of the required size. The nearest-point property is preserved by that strategy, but its added energy controls the desired compression.

For a general nearest tuple with an empty annulus around the core, there need not be an actual coordinate equal to \(MQ\). The spatial center gap alone has not been shown here to control \(z^2\) through the original full commutator energy. Removing the exact-marker hypothesis therefore remains a separate problem; (9) is not asserted for an arbitrary separated nearest-point partition.
