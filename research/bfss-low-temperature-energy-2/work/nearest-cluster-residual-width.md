# Nearest cluster residual width

A globally nearest commuting tuple controls the actual residual inside every subset of its joint eigenspaces. If \(X=C+Y\) and \(C\) minimizes the Hilbert–Schmidt distance to the commuting cone, then
\[
|P_SY P_S|_{\rm HS}^2
\le8\sum_{a\in S}|c_a-\bar c_S|^2.
\]
Integrating this hereditary bound over spatial balls gives the dimension-independent short-root estimate
\[
\sum_{\substack{a,b\\|c_a-c_b|\le R}}\sum_{I=1}^9
|(Y_I)_{ab}|^2
\le C_9NR^2,\qquad C_9=32(4/3)^9<427.
\]
It holds for the actual nearest-point residual, including arbitrarily small gaps and exact collisions. No weak commuting-approximation exponent or statistical concentration is used.

The [entry](../ENTRY.md), input authority and proposition were read in full. The Markdown style skill was applied. The argument below is finite-dimensional and is a new deduction without an independent review. The result does not construct a smooth nearest-point chart or compare its kinetic operator with a frozen normal Hamiltonian.

## Nearest commuting tuple

Let \(X=(X_1,\ldots,X_9)\) be traceless Hermitian \(N\times N\) matrices. Use

\[
|X|^2=\sum_{I=1}^9\operatorname{Tr}X_I^2.
\tag{1}
\]

Let \(\mathcal M_N\) be the closed cone of traceless commuting Hermitian tuples, and choose any global nearest point

\[
C\in\mathcal M_N,\qquad
|X-C|=\operatorname{dist}(X,\mathcal M_N),\qquad Y=X-C.
\tag{2}
\]

A nearest point exists because \(\mathcal M_N\) is closed in a finite-dimensional Euclidean space and the distance minimization may be restricted to a bounded set. Uniqueness is not assumed. Fix a simultaneous orthonormal eigenbasis of \(C\), writing

\[
C_I=\operatorname{diag}(c_1^I,\ldots,c_N^I),
\qquad c_a\in\mathbb R^9.
\tag{3}
\]

First variations through traceless diagonal commuting tuples imply

\[
\boxed{(Y_I)_{aa}=0,\qquad 1\le a\le N,\ 1\le I\le9.}
\tag{4}
\]

Indeed, the derivative of the squared distance in a traceless diagonal direction \(D_I\) is \(-2\operatorname{Tr}(Y_ID_I)\). It vanishes, so all diagonal entries of \(Y_I\) are equal. Their sum is zero because \(X_I,C_I\) are traceless, proving (4).

There is an invariant version. If a Hermitian matrix \(D\) commutes with all \(C_I\), varying just one component by \(D-(\operatorname{Tr}D/N)1\) preserves commutativity and tracelessness. Therefore

\[
\operatorname{Tr}(Y_ID)=0
\qquad\text{for every }D\in\{C_1,\ldots,C_9\}'_{\rm Herm}.
\tag{5}
\]

In particular, \(Y_I\) vanishes on each joint eigenspace block of \(C\). Exact collisions have no internal residual. Formula (4) is valid in every chosen simultaneous eigenbasis, not merely a preferred basis inside degenerate blocks.

## Hereditary nearest-point property

Let \(P\) be an orthogonal projection commuting with all \(C_I\), with rank \(k\ge1\). Put

\[
\bar c_I=\frac1k\operatorname{Tr}(PC_I),\qquad
C_I^0=PC_IP-\bar c_IP,\qquad
X_I^0=PX_IP-\bar c_IP.
\tag{6}
\]

Equation (5) gives \(\operatorname{Tr}(PY_I)=0\), so each \(X_I^0\) is traceless on \(P\mathbb C^N\), and

\[
X_I^0=C_I^0+PY_IP,\qquad
\sum_I\operatorname{Tr}(C_I^0PY_IP)=0.
\tag{7}
\]

The restriction \(PCP\) is a global nearest commuting tuple to \(PXP\), among tuples with the same component traces. To prove this, take any commuting Hermitian tuple \(D_I\) on \(P\mathbb C^N\) satisfying
\(\operatorname{Tr}D_I=\operatorname{Tr}(PC_I)\), and replace \(PC_IP\) by \(D_I\), leaving \((1-P)C_I(1-P)\) unchanged. The resulting full tuple is traceless and commuting: both diagonal blocks commute internally, and there are no cross-block entries.

The difference between its squared error and \(|X-C|^2\) is exactly

\[
\sum_I\|PX_IP-D_I\|_{\rm HS}^2
-\sum_I\|PY_IP\|_{\rm HS}^2.
\tag{8}
\]

Every outside and cross-block term is unchanged. Global minimality in (2) makes (8) nonnegative. This proves the restriction property without assuming that \(PXP\) commutes with the exterior blocks of \(X\).

## One-matrix competitor

Define the center variance

\[
\mathcal V_P=\sum_I\|C_I^0\|_{\rm HS}^2.
\tag{9}
\]

For a real unit vector \(u\in\mathbb R^9\), let

\[
H_u=\sum_Iu_IX_I^0,\qquad
D_I=\bar c_IP+u_IH_u.
\tag{10}
\]

The matrix \(H_u\) is Hermitian and traceless. All components of \(D\) are affine functions of the same matrix, so they commute and have the required traces. By the hereditary nearest-point property,

\[
\begin{aligned}
\sum_I\|PY_IP\|_{\rm HS}^2
&\le\sum_I\|X_I^0-u_IH_u\|_{\rm HS}^2\\
&=\sum_I\|X_I^0\|_{\rm HS}^2-\|H_u\|_{\rm HS}^2\\
&=\mathcal V_P+\sum_I\|PY_IP\|_{\rm HS}^2
-\|H_u\|_{\rm HS}^2.
\end{aligned}
\tag{11}
\]

Consequently

\[
\boxed{\|u\cdot X^0\|_{\rm HS}^2\le\mathcal V_P
\qquad\text{for every }|u|=1.}
\tag{12}
\]

Summing (12) over the nine coordinate directions and using (7) proves

\[
\boxed{|PYP|^2\le8\mathcal V_P.}
\tag{13}
\]

There is a small-block improvement. The \(9\times9\) real Gram matrix
\(G_{IJ}=\operatorname{Tr}(X_I^0X_J^0)\)
has largest eigenvalue at most \(\mathcal V_P\) by (12), and rank at most
\[
d_k=\min\{9,k^2-1\}.
\]
For \(k\ge2\), taking its trace yields

\[
\boxed{|PYP|^2\le(d_k-1)\mathcal V_P.}
\tag{14}
\]

For \(k=1\), both sides of (13) vanish by (4), and no rank-zero Gram convention is needed.

In the eigenbasis (3), a subset \(S\) of \(k\) color labels gives

\[
\mathcal V_S
=\sum_{a\in S}|c_a-\bar c_S|^2
=\frac1{2k}\sum_{a,b\in S}|c_a-c_b|^2.
\tag{15}
\]

Thus (13) implies
\[
|Y_{SS}|^2\le8\mathcal V_S
\le4k\,\operatorname{diam}\{c_a:a\in S\}^2.
\tag{16}
\]
The final constant is deliberately uniform; the exact variance in (15) is the sharper quantity.

For \(S=\{a,b\}\), the rank bound \(d_2=3\) in (14) gives the useful pointwise statement

\[
\boxed{\sum_I|(Y_I)_{ab}|^2
\le\frac12|c_a-c_b|^2.}
\tag{17}
\]

Here \(|Y_{SS}|^2=2\sum_I|(Y_I)_{ab}|^2\), while
\(\mathcal V_S=|c_a-c_b|^2/2\).
The estimate includes the zero-gap case.

## Integrating spatial balls

Set

\[
\mu_{ab}=\sum_I|(Y_I)_{ab}|^2,\qquad
F_Y(R)=\sum_{\substack{a,b\\|c_a-c_b|\le R}}\mu_{ab}.
\tag{18}
\]

The sum is over ordered pairs. Its diagonal terms vanish. For \(z\in\mathbb R^9\), let
\[
S_z=\{a:|c_a-z|<2R\},\qquad R>0.
\]

The mean minimizes the sum of squared distances, so
\[
\mathcal V_{S_z}
\le\sum_{a\in S_z}|c_a-z|^2
\le4R^2|S_z|.
\]
For empty \(S_z\) both sides are zero. The hereditary estimate (13) therefore gives, for every \(z\),

\[
\sum_{a,b\in S_z}\mu_{ab}\le32R^2|S_z|.
\tag{19}
\]

Integrate over \(z\). All sums are finite and nonnegative, so no interchange issue arises. If \(\omega_9\) is the volume of the unit ball in \(\mathbb R^9\), the right side integrates to

\[
32R^2N\,\omega_9(2R)^9.
\tag{20}
\]

On the left, the coefficient of \(\mu_{ab}\) is the volume of the intersection of the two balls of radius \(2R\) centered at \(c_a,c_b\). When \(|c_a-c_b|\le R\), their intersection contains the ball of radius \(3R/2\) centered at \((c_a+c_b)/2\). Thus (19)–(20) prove

\[
\boxed{
F_Y(R)\le C_9NR^2,\qquad
C_9=32\left(\frac43\right)^9<427.
}
\tag{21}
\]

For \(R=0\), the assertion follows from (5) or (17). The bound is independent of the number of distinct centers, their multiplicities, the minimum gap, their total radius, and the choice of a global nearest point.

Using joint spectral projections instead of individual color labels gives the same invariant formulation:

\[
Y_I^{\le R}
=\sum_{\substack{\lambda,\lambda'\\|c_\lambda-c_{\lambda'}|\le R}}
P_\lambda Y_I P_{\lambda'},
\qquad
|Y^{\le R}|^2\le C_9NR^2.
\tag{22}
\]

This definition is unchanged by unitary basis choices inside collided eigenspaces and is equivariant under simultaneous \(U(N)\), hence \(SU(N)\), conjugation. The trace constraints have been retained throughout.

## Fractional root weight

For \(0<p<2\), Stieltjes integration of (21) gives

\[
\begin{aligned}
\sum_{0<|c_a-c_b|\le R}
\frac{\mu_{ab}}{|c_a-c_b|^p}
&=R^{-p}F_Y(R)+p\int_0^R
t^{-p-1}F_Y(t)\,dt\\
&\le\frac{2C_9}{2-p}N R^{2-p}.
\end{aligned}
\tag{23}
\]

There is no zero-gap contribution because its residual is zero. At each finite rank, the integration is a finite step-function calculation; the bound near zero in (21) makes the lower endpoint vanish uniformly for \(p<2\).

No \(O(N)\) estimate at the critical exponent \(p=2\) follows from this argument. The separate pair estimate (17) gives only the rank-quadratic bound
\[
\sum_{a\ne b}\frac{\mu_{ab}}{|c_a-c_b|^2}
\le\frac{N(N-1)}2,
\tag{24}
\]
with zero-gap terms set to zero. A stronger critical estimate would require additional reasoning.

## Coordinate implication and remaining transfer

If the original physical normal coordinate is written as \(q=\sqrt N\,Y\), equation (22) gives the exact short-root radius budget

\[
\boxed{|q^{\le R}|^2\le C_9N^2R^2.}
\tag{25}
\]

Thus a scalar quadratic regulator \(a|q^{\le R}|^2/2\) with \(a=R^{-2}\) has pointwise cost at most \(C_9N^2/2\), independently of the total angular radius \(y\). This is the scale needed for the original-domain soft-mode estimate, provided the relevant actual chart and operator comparison have been established.

The qualification is essential. The nearest point \(C=C(X)\) can change discontinuously or have a singular derivative; the short-root projection in (22) also depends on it. The fields in (22), (25) are pointwise invariant geometric quantities, not yet independent canonical variables in a fixed Cartesian Dirichlet domain. Their kinetic coupling, interface behavior, density and common Gauss law have not been removed.

The new result is automatic control of the actual residual supported on short roots of its own global nearest commuting tuple. It is stronger than a generic Hilbert–Schmidt tube estimate and does not import a frozen Gaussian law. It does not assert a uniform normal operator-norm width, a smooth separated cover, a full local heat trace bound, or any of the ordered thermal limits.
