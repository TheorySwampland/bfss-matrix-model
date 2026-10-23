# Mixed orbit curvature

The mixed orbital coefficient separates exactly into a commuting principal part and a remainder controlled by the matrix commutator potential. Summing spatial directions does not cancel the principal part at finite regularization scale, even on a commuting configuration satisfying the principal Gauss constraint. This is an algebraic statement, not an obstruction to an actual Gibbs estimate.

The [entry](../ENTRY.md) was read in full. The conventions are those of [regularized fermionic angular current](regularized-fermionic-angular-current.md). No forum or partner unit was used.

## Resolvent identity

On the real Hermitian color space put

\[
A_x=-i\operatorname{ad}_x,\qquad
J_x=A_x(R^2-A_x^2)^{-1},\qquad R>0.
\]

Equivariance under color conjugation gives

\[
\boxed{
[A_y,J_x]=dJ_x[A_yx],\qquad
A_yJ_x=J_xA_y+dJ_x[A_yx].
}
\tag{1}
\]

The derivative is explicit. Since
\(J_x=\tfrac12[(R-A_x)^{-1}-(R+A_x)^{-1}]\),

\[
dJ_x[h]=\frac12\left[
(R-A_x)^{-1}A_h(R-A_x)^{-1}
+(R+A_x)^{-1}A_h(R+A_x)^{-1}
\right].
\tag{2}
\]

Both resolvents have norm at most \(1/R\). Thus

\[
\boxed{
\|dJ_x[h]\|\le\frac{\|A_h\|}{R^2}
\le\frac{2\|h\|_{\rm op}}{R^2},\qquad
\|[A_y,J_x]\|\le\frac{2\|[x,y]\|_{\rm op}}{R^2}.
}
\tag{3}
\]

In particular, the coefficient \(A_yJ_x\psi_\beta\) in the mixed odd factor has the exact decomposition

\[
A_yJ_x\psi_\beta
=J_xA_y\psi_\beta+dJ_x[A_yx]\psi_\beta.
\tag{4}
\]

The second term has a potential-weighted coefficient. The first survives when \(x\) and \(y\) commute. For a classical momentum direction \(p\), its curvature contribution satisfies
\(\|p\cdot dJ_x[A_yx]\psi_\beta\|
\le\sqrt2\,|p|\,\|[x,y]\|_{\rm op}/R^2\).
This last statement is a coefficient estimate; quantizing it requires the Hermitian momentum ordering and its derivative term.

## Spatial sum

Use \(SU(2)\) generators \(t_a=\sigma_a/\sqrt2\), and the linear probes \(v_I=X_I\). Take the commuting configuration and momentum symbol

\[
X_1=a t_3,\quad X_2=b t_3,\qquad
P_2=p t_1,\quad P_1=-\frac ba p t_1,
\tag{5}
\]

with all other coordinates and momenta zero and \(a\ne0\). Then
\(A_{X_1}P_1+A_{X_2}P_2=0\): the principal Gauss constraint holds.

Write \(S_{13}=-\frac i2\sum_\beta[\psi_\beta^1,\psi_\beta^3]\). The Hermitian mixed angular formula gives

\[
T_R^{\rm tr,1}
=\frac{a^2bp}{4(R^2+2a^2)}S_{13},\qquad
T_R^{\rm tr,2}
=-\frac{b^3p}{4(R^2+2b^2)}S_{13}.
\]

Consequently its summed principal symbol is

\[
\boxed{
\sum_I T_R^{\rm tr,I}
=
\frac{bR^2(a^2-b^2)}
{4(R^2+2a^2)(R^2+2b^2)}
pS_{13}.
}
\tag{6}
\]

For \(a=2,b=R=1\), this coefficient is \(pS_{13}/36\), although every \([X_I,X_J]\) vanishes. The transverse spin-angular current has two-gamma spin tensors, whereas (6) has spin identity. These are orthogonal Clifford-bilinear components and cannot cancel this coefficient.

The finite regularization weights matter: the displayed commuting \(SU(2)\) principal pair cancels when \(R=0\). At finite \(R\), the complementary \(I-P_R\) angular part has not been included in (6), and may participate in a different reconstruction. Equation (6) does not assert that the complete current has this uncancelled symbol.

## Remaining term

Equations (1)–(4) isolate a genuine commutator-weighted remainder without estimating it by a transverse radius. They do not replace the principal term \(J_xA_y\psi_\beta\) by such a remainder. Equation (6) rules out that replacement by spatial antisymmetry or the principal Gauss constraint alone.

No density or wavepacket in (5) is claimed to be a Gibbs state. Controlling the surviving principal term requires a thermal identity or a cancellation involving additional current components. Neither the actual Gibbs current nor its infrared limit is estimated by this coefficient calculation.
