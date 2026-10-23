# Soft inertia focal count

At any regular nearest commuting point, the dimension of the focal kernel is bounded by a soft color-inertia trace and a quadratic residual term. This is a count of local focal directions, with no minimum positive joint gap. It does not count the affine span of several isolated nearest points, or the affine span of a curved family of nearest points.

The [entry](../ENTRY.md) was read in full. The [regular branch contact](regular-branch-horizontal-contact.md) and [active-face identity](moreau-active-face.md) remain unchanged. This note supplies a local structural count relevant to their missing transition step.

## Shape identity

Let \(C\) be a regular commuting tuple, \(T=T_C\mathcal M\), and \(E\perp T\). Let \(S_E:T\to T\) be the shape operator paired with \(E\). As before,

\[
(A_Ch)_I=-i[C_I,h],\qquad
\mathcal I_C=A_C^*A_C.
\tag{1}
\]

The tangent space is the orthogonal sum of diagonal tuple directions \(T_{\rm d}\) and gauge directions \(T_{\rm g}=\operatorname{ran}A_C\). Straight diagonal paths give the exact zero block

\[
P_{\rm d}S_EP_{\rm d}=0.
\tag{2}
\]

There is also an exact identity on every gauge tangent:

\[
\boxed{S_EA_C=-P_TA_E.}
\tag{3}
\]

To prove it, transport both \(C\) and its normal \(E\) by the same one-parameter unitary conjugation. Their derivatives are \(A_Ch\) and \(A_Eh\). The tangential component of the derivative of a normal field is \(-S_E\) applied to the tangent velocity, by differentiation of its orthogonality to tangent fields. This gives (3), including its sign. No inverse inertia is used in that identity.

## Strong tangent compression

Fix \(a>0\). Let \(P_{\ge a}=\mathbf1_{[a,\infty)}(\mathcal I_C)\) on the color space, and define the partial isometry

\[
U_C=A_C\mathcal I_C^{-1/2}
\quad\text{on }(\ker\mathcal I_C)^\perp.
\]

The strong tangent projection and the number of removed weak gauge directions are

\[
P_{\rm str}=P_{\rm d}+U_CP_{\ge a}U_C^*,
\qquad
k_{<a}=\operatorname{rank}\mathbf1_{(0,a)}(\mathcal I_C).
\tag{4}
\]

Thus \(P_{\rm str}\) has codimension \(k_{<a}\) in \(T\). Equations (2)–(3) control the full compression, including its mixed diagonal–gauge block:

\[
\begin{aligned}
\|P_{\rm str}S_EP_{\rm str}\|_{\rm HS}^2
&\le2\|P_{\rm str}S_EU_CP_{\ge a}\|_{\rm HS}^2\\
&=2\|P_{\rm str}A_E\mathcal I_C^{-1/2}P_{\ge a}\|_{\rm HS}^2\\
&\le\frac2a\|A_E\|_{\rm HS}^2
=\frac{4N}{a}|E|^2.
\end{aligned}
\tag{5}
\]

The first inequality follows from the block form
\(\left(\begin{smallmatrix}0&M\\M^*&K\end{smallmatrix}\right)\): its squared Hilbert–Schmidt norm is \(2\|M\|^2+\|K\|^2\), at most twice the squared norm of its gauge-column block. The last equality is the adjoint Casimir \(\|A_E\|_{\rm HS}^2=2N|E|^2\).

This compression is the reason weak gaps in the normal multiplier do not create an extra rank factor. Bounding a full ambient multiplier before restricting to the tangent space would lose the cancellation in (3).

## Focal count

Suppose now that \(C\) is a nearest point to \(Z=C+E\). The Hessian on \(T\) of \(\tfrac12|Z-C'|^2\), evaluated at \(C'=C\), is \(I_T-S_E\), so it is nonnegative. The focal space is

\[
\mathcal F_{\rm foc}(C,Z)=\ker(I_T-S_E).
\tag{6}
\]

By the min–max principle, removal of a subspace of dimension \(k_{<a}\) can reduce the number of eigenvalues at least one by at most that number. Every eigenvalue at least one contributes at least one to the squared Hilbert–Schmidt norm. Thus (5) gives

\[
\dim\mathcal F_{\rm foc}(C,Z)
\le k_{<a}+\frac{4N}{a}|E|^2.
\tag{7}
\]

Set \(J_a(Y)=\operatorname{Tr}[a(\mathcal I_Y+a)^{-1}]\). A color eigenvalue in \((0,a)\) contributes more than one half to \(J_a(C)\). Consequently

\[
\boxed{
\dim\mathcal F_{\rm foc}(C,Z)
\le2J_a(C)+\frac{4N}{a}|E|^2.
}
\tag{8}
\]

The comparison lemma for soft complements from the preceding contact note, applied to \(A_C^*\) and \(A_Z^*\), gives

\[
J_a(C)\le2J_a(Z)+\frac{N}{a}|C-Z|^2.
\tag{9}
\]

Combining (8)–(9) proves the version using the inertia at the point whose nearest projection is considered:

\[
\boxed{
\dim\mathcal F_{\rm foc}(C,Z)
\le4J_a(Z)+\frac{6N}{a}\operatorname{dist}(Z,\mathcal M)^2.
}
\tag{10}
\]

This is uniform over all regular active nearest points \(C\), including arbitrarily small positive joint gaps.

## Moreau source coordinate

For the normalized Moreau field, use \(Z\), \(q\), \(r=X-(1+\lambda)q\), and \(d_X=\operatorname{dist}(X,\mathcal M)\) from the active-face note. Its variance budget gives

\[
\operatorname{dist}(Z,\mathcal M)\le d_X,
\qquad |r|\le d_X,
\qquad
Z=\frac{X}{1+\lambda}+\frac{\lambda}{1+\lambda}r.
\tag{11}
\]

Another application of (9), followed by scaling of the inertia, yields

\[
\begin{aligned}
J_a(Z)
&\le2J_{(1+\lambda)^2a}(X)
+\frac{N\lambda^2}{a(1+\lambda)^2}|r|^2\\
&\le2(1+\lambda)^2J_a(X)
+\frac{N\lambda^2}{a(1+\lambda)^2}d_X^2.
\end{aligned}
\tag{12}
\]

The last inequality uses \(J_{ca}\le cJ_a\) for \(c\ge1\), eigenvalue by eigenvalue. Equations (10)–(12) give the explicit source-coordinate count

\[
\boxed{
\dim\mathcal F_{\rm foc}(C,Z)
\le8(1+\lambda)^2J_a(X)+\frac{10N}{a}d_X^2.
}
\tag{13}
\]

No covariance eigenvalue or minimum root gap appears.

## Scope of the count

If \(C(t)\) is a differentiable curve of active nearest points to the same \(Z\), its velocity at a regular point lies in \(\mathcal F_{\rm foc}(C,Z)\). This follows by differentiating the critical-point equation of the squared-distance function along the curve. Therefore (13) bounds every smooth local active stratum's tangent dimension.

It does not bound
\(\operatorname{span}\{D-q:D\text{ is active at }Z\}\).
Several isolated nearest points may have no local focal tangent at all, and the affine span of a curved family may exceed its tangent dimension. The Moreau Hessian saturates on that full affine span, as proved in the active-face note. Converting the local count (13) into a global contact estimate therefore requires a further rigidity or measure estimate for branching. No such conversion is assumed here.

The same local argument applies to a single unitary orbit with fixed joint eigenvalues, as used in a quantized commuting source. Its tangent space has only the gauge block; equation (3) remains exact, and the factor two in the first line of (5) is unnecessary. This statement concerns local focal directions within that orbit. Switching between different quantized orbit labels remains a separate branching term.
