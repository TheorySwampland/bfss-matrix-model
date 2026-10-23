# Gauge horizontal contact

The full gauge derivative and the linearized commutator map satisfy an exact finite-dimensional Hodge identity. Positive resolvents of that identity bound the soft horizontal trace of every nonnegative matrix \(H\) with bounded operator norm. The bound retains the commutator curvature, the linearized normal image \(\ell_XH\), and the defect \(H-H^2\). It assumes neither a rank bound for \(H\) nor a minimum color-inertia gap.

The [entry](../ENTRY.md) was read in full. The smooth Moreau field and its exact gauge normality are those in [regularized commuting probe](regularized-commuting-probe.md). The scalar contact belongs to the complete ordinary current; the complementary angular and potential terms remain explicit below. This note does not assert that its remaining weighted moments have already been controlled in the Gibbs state.

## Coordinate geometry

Let \(\mathfrak g\) be the real Hilbert space of traceless Hermitian matrices, with \(\langle U,V\rangle=\operatorname{Tr}(UV)\), and use the real bracket

\[
[U,V]_{\mathbb R}=\frac{[U,V]}i.
\tag{1}
\]

For a tuple \(X=(X_1,\ldots,X_9)\), define

\[
\begin{aligned}
D_i z&=[X_i,z]_{\mathbb R},\\
(A_Xz)_i&=D_i z=i[z,X_i],\\
\mathcal I_X&=A_X^*A_X=-\sum_iD_i^2
=\sum_i[X_i,[X_i,\,\cdot\,]],\\
(\ell_XY)_{ij}&=D_iY_j-D_jY_i,\qquad i<j.
\end{aligned}
\tag{2}
\]

Thus \(A_X\) is the infinitesimal simultaneous gauge action, while \(\ell_X\) differentiates the commutator two-form

\[
\mathcal B(X)_{ij}=[X_i,X_j]_{\mathbb R},
\qquad
V(X)=\frac N2\sum_{i<j}|\mathcal B(X)_{ij}|^2.
\tag{3}
\]

The adjoints and all Hilbert–Schmidt norms below use these real spaces and the sum over \(i<j\) for two-forms. In particular \(D_i^*=-D_i\).

Suppose \(B=\nabla\Psi\) for a smooth gauge-invariant scalar, and write \(H=DB\). Gauge invariance and equivariance give the unconditional identities

\[
\boxed{
A_X^*B=0,\qquad
H A_X=A_B,\qquad
A_X^*A_B=A_X^*H A_X.
}
\tag{4}
\]

If \(0\le H\le LI\), the cross-inertia matrix consequently satisfies

\[
\boxed{
0\le A_X^*A_B\le L\mathcal I_X.
}
\tag{5}
\]

Its symmetry is also visible directly: the difference between the adjoints of \(-\sum_iD_{X_i}D_{B_i}\) is the adjoint action of \(\sum_i[X_i,B_i]_{\mathbb R}=0\). No assertion about the dimension of the image of \(H\) enters (4)–(5).

For \(a>0\), define the soft gauge and horizontal operators

\[
P_{{\rm g},a}=A_X(\mathcal I_X+a)^{-1}A_X^*,
\qquad
Q_a=I-P_{{\rm g},a},
\qquad
J_a=\operatorname{Tr}_{\mathfrak g}
\frac{a}{\mathcal I_X+a}.
\tag{6}
\]

They satisfy \(0\le P_{{\rm g},a}\le I\), \(0<Q_a\le I\), and

\[
\boxed{
\operatorname{Tr}(P_{{\rm g},a}H)
=\operatorname{Tr}_{\mathfrak g}
\left[(\mathcal I_X+a)^{-1}A_X^*A_B\right].
}
\tag{7}
\]

For the fixed-width smoothing \(B_\sigma=e^{\sigma^2\Delta/4}B_0\) of a degree-one homogeneous gradient \(B_0\), there is also an exact corrected Euler identity:

\[
\boxed{
B_\sigma
=H_\sigma X+\frac{\sigma^2}{2}
\nabla\operatorname{Tr}H_\sigma,
\qquad H_\sigma=DB_\sigma.
}
\tag{8}
\]

Indeed \(B_0(Y)=H_0(Y)Y\) almost everywhere. Average this at \(Y=X+Z\), where \(\operatorname{Cov}(Z)=\sigma^2I/2\), and integrate the \(H_0Z\) term by parts in the Gaussian. Hessian symmetry turns its contracted derivative into \(\nabla\operatorname{Tr}H_\sigma\). Thus fixed-width smoothing retains (8), rather than the unsmoothed identity \(B=HX\).

## Hodge identity

Set

\[
\Delta_X=A_XA_X^*+\ell_X^*\ell_X,
\qquad
\mathcal M_X=I_9\otimes\mathcal I_X.
\tag{9}
\]

Direct expansion gives

\[
\begin{aligned}
(\ell_X^*\ell_XY)_i
&=\mathcal I_XY_i+\sum_jD_jD_iY_j,\\
(A_XA_X^*Y)_i
&=-\sum_jD_iD_jY_j.
\end{aligned}
\tag{10}
\]

Since \([D_i,D_j]=D_{\mathcal B(X)_{ij}}\), these formulas prove

\[
\boxed{
\Delta_X=\mathcal M_X+\mathcal C_X,
\qquad
(\mathcal C_XY)_i
=-\sum_j[\mathcal B(X)_{ij},Y_j]_{\mathbb R}.
}
\tag{11}
\]

Here \(\mathcal B(X)_{ji}=-\mathcal B(X)_{ij}\). The operator \(\mathcal C_X\) is self-adjoint, and its quadratic form is

\[
\langle Y,\mathcal C_XY\rangle
=2\sum_{i<j}
\langle\mathcal B(X)_{ij},[Y_i,Y_j]_{\mathbb R}\rangle.
\tag{12}
\]

The failure of the two successive maps to form a complex is

\[
E_X:=\ell_XA_X,\qquad
(E_Xz)_{ij}
=[\mathcal B(X)_{ij},z]_{\mathbb R}.
\tag{13}
\]

With the normalization \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), the adjoint Casimir gives \(\|D_Z\|_{\rm HS}^2=2N|Z|^2\). Summing the blocks in (11) and (13) therefore yields the exact constants

\[
\boxed{
\|E_X\|_{\rm HS}^2=4V(X),
\qquad
\|\mathcal C_X\|_{\rm HS}^2=8V(X).
}
\tag{14}
\]

Both curvature terms vanish at a commuting tuple.

## Positive resolvent identity

The following argument is finite-dimensional and pointwise in \(X\). Abbreviate \(A=A_X\), \(\ell=\ell_X\), \(E=E_X\), and define the positive resolvents

\[
r=(\mathcal I_X+a)^{-1},
\qquad
R_\Delta=(\Delta_X+a)^{-1},
\qquad
R_2=(\ell\ell^*+a)^{-1},
\qquad
R_{\mathcal M}=(\mathcal M_X+a)^{-1}.
\tag{15}
\]

Since \(A^*A=\mathcal I_X\),

\[
Q_a=a(AA^*+a)^{-1},
\qquad
aR_\Delta\le Q_a.
\tag{16}
\]

Multiplying \(Q_a=I-ArA^*\) by \(\Delta_X+a\), and separately multiplying \(\ell^*\) by that operator, gives

\[
\begin{aligned}
(\Delta_X+a)Q_a
&=a+\ell^*\ell-\ell^*ErA^*,\\
(\Delta_X+a)\ell^*
&=\ell^*(\ell\ell^*+a)+AE^*.
\end{aligned}
\tag{17}
\]

Substituting the second identity into the first proves the exact soft Hodge decomposition

\[
\boxed{
Q_a
=aR_\Delta+\ell^*R_2\ell
-R_\Delta AE^*R_2\ell
-R_\Delta\ell^*ErA^*.
}
\tag{18}
\]

Every inverse in this formula has the positive scalar \(a\) added. No pseudoinverse or lower positive eigenvalue enters.

## Normal trace bound

Now let \(H\) be any self-adjoint matrix on the tuple space satisfying \(0\le H\le LI\). It need not be a Hessian for this estimate. Put

\[
h=\operatorname{Tr}(Q_aH^2),
\qquad
x=\operatorname{Tr}(R_\Delta H^2),
\qquad
y=\operatorname{Tr}(R_{\mathcal M}H^2).
\tag{19}
\]

Equation (16) gives \(ax\le h\). The positive second term of (18) has the bound

\[
\operatorname{Tr}(H\ell^*R_2\ell H)
\le\frac1a\|\ell H\|_{\rm HS}^2.
\tag{20}
\]

For its two error terms, use

\[
\begin{aligned}
\|A^*R_\Delta H\|_{\rm HS}^2&\le x,
&
\|\ell R_\Delta H\|_{\rm HS}^2&\le x,\\
\|R_2\ell H\|_{\rm op}
&\le\frac{L}{2\sqrt a},
&
\|rA^*H\|_{\rm op}
&\le\frac{L}{2\sqrt a}.
\end{aligned}
\tag{21}
\]

The first line follows from \(AA^*,\ell^*\ell\le\Delta_X\). The second follows from the scalar singular-value bound \(\sqrt t/(t+a)\le1/(2\sqrt a)\). Hilbert–Schmidt Cauchy–Schwarz then bounds the sum of the absolute error traces in (18) by

\[
\frac{L\|E\|_{\rm HS}}{\sqrt a}\sqrt x
\le\frac{L\|E\|_{\rm HS}}a\sqrt h.
\tag{22}
\]

The resolvent identity from (11) is

\[
R_\Delta-R_{\mathcal M}
=-R_\Delta\mathcal C_XR_{\mathcal M}.
\tag{23}
\]

Using \(\|R_\Delta H\|_{\rm HS}\le\sqrt{x/a}\) and \(\|R_{\mathcal M}H\|_{\rm op}\le L/a\) in its trace against \(H^2\) gives

\[
ax
\le ay+\frac{L\|\mathcal C_X\|_{\rm HS}}a\sqrt h,
\qquad
ay\le9L^2J_a.
\tag{24}
\]

Combining (18)–(24) proves the stronger quadratic inequality

\[
\boxed{
h\le A_a+b_a\sqrt h,
\qquad
A_a=9L^2J_a+\frac1a\|\ell_XH\|_{\rm HS}^2,
\qquad
b_a=\frac{L(\sqrt8+\sqrt4)\sqrt{V(X)}}a.
}
\tag{25}
\]

In particular \(h\le2A_a+b_a^2\). Finally,

\[
\operatorname{Tr}(Q_aH)
=h+\operatorname{Tr}\!\left[Q_a(H-H^2)\right]
\le h+\operatorname{Tr}(H-H^2)_+,
\tag{26}
\]

where the subscript \(+\) denotes the positive part. This proves the pointwise estimate

\[
\boxed{
\begin{aligned}
\operatorname{Tr}(Q_aH)
\le{}&18L^2J_a
+\frac2a\|\ell_XH\|_{\rm HS}^2\\
&+(12+8\sqrt2)\frac{L^2V(X)}{a^2}
+\operatorname{Tr}(H-H^2)_+.
\end{aligned}
}
\tag{27}
\]

The final term is bounded by \(\operatorname{Tr}|H^2-H|\), but retaining only the positive part is sharper. At a commuting tuple, \(b_a=0\) in (25), so the coefficients \(18\) and \(2\) in (27) improve to \(9\) and \(1\). If additionally \(\ell_XH=0\) and \(H^2=H\), the bound reduces to the soft inertia trace alone. These are conditional reference simplifications, not properties asserted for the smoothed Moreau Hessian at a general configuration.

## Current and weighted scope

Let \(c_{(i,a),\alpha}=\Gamma^i_{\alpha\beta}\psi_\beta^a\), so \(\{c_{A,\alpha},c_{B,\alpha}\}=\delta_{AB}\), and let \(K_\alpha=N^{-1/2}\sum_Ac_{A,\alpha}p_A\). For the smooth invariant gradient \(B\), use

\[
\zeta_\alpha=\sum_A B_Ac_{A,\alpha},
\qquad
\mathscr L_{\alpha,A}=-\frac i2[c_{A,\alpha},\zeta_\alpha],
\qquad
C_{B,\alpha}=\sqrt N\,\zeta_\alpha.
\tag{28}
\]

The complete kinetic current has the exact Hermitian expression

\[
\frac1{16}\sum_\alpha i[K_\alpha,C_{B,\alpha}]
=\frac12\operatorname{Tr}H
-\frac1{16}\sum_{\alpha,A}
\{\mathscr L_{\alpha,A},p_A\}.
\tag{29}
\]

The symmetry of \(H\) supplies the scalar derivative term. Split the vector coefficient by \(P_{{\rm g},a}+Q_a=I\). The corresponding horizontal contribution to the full ordinary current is exactly

\[
\boxed{
\mathcal J_{{\rm h},a}
=\frac12\operatorname{Tr}(Q_aH)
-\frac1{16}\sum_{\alpha,A}
\{(Q_a\mathscr L_\alpha)_A,p_A\}
+\mathcal J_{L,B},
}
\tag{30}
\]

where \(L_\alpha(X)\) is the original multiplication part of the supercharge, and \(\mathcal J_{L,B}=16^{-1}\sum_\alpha i[L_\alpha(X),C_{B,\alpha}]\) is its entire ordinary-current contribution. The complementary gauge contact is \(\tfrac12\operatorname{Tr}(P_{{\rm g},a}H)\), as in (7). Every derivative of \(Q_a\), including its connection terms, is retained by the anticommutator in (30).

Because (27) is pointwise, it can be multiplied by any nonnegative scalar weight \(\omega(X)\) and integrated against the actual Gibbs position density, or against any other positive density with the displayed moments finite:

\[
\begin{aligned}
\left\langle\omega\,\operatorname{Tr}(Q_aH)\right\rangle
\le{}&18L^2\langle\omega J_a\rangle
+\frac2a\left\langle\omega\|\ell_XH\|_{\rm HS}^2\right\rangle\\
&+(12+8\sqrt2)\frac{L^2}{a^2}\langle\omega V\rangle
+\left\langle\omega\,\operatorname{Tr}(H-H^2)_+\right\rangle.
\end{aligned}
\tag{31}
\]

The curvature term has the rank normalization \(V/N^2\); it carries no additional configuration-dimension factor. Equation (31) is therefore a positive weighted contact estimate with a soft inertia term, a normal-image term, and an explicit projection defect. It does not by itself bound the signed angular and potential terms in (30), or prove that the last two geometric moments in (31) are small in the required thermal limit.
