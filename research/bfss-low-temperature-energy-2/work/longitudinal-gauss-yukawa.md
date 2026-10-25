# Longitudinal Gauss Yukawa identity

At a frozen noncommuting block configuration, the Yukawa term omitted by horizontal fast differentiation is exactly the anticommutator of the internal quadratic supercharge multiplier with a symmetrized cubic fermion Gauss term. The defect is therefore an internal-curvature term; it vanishes for commuting internal blocks. This identifies the term that must remain when the frozen linear fast square is transferred to the full physical charge.

The identity does not bound that cubic term, and it does not permit discarding the associated moving kinetic connection. In particular it is not a complete heat comparison. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The algebra below uses the original supercharge and gauge normalization, before a local density conjugation. It has not undergone independent review.

## Frozen horizontal projection

Let \(b\in\mathfrak k^9\) be block diagonal for a fixed partition of a rank-\(n\) color space, and let \(\mathfrak m\) be the offblock color space of real dimension \(\Delta\). Use ambient coupling \(N\ge n\). The orbit map and inertia are

\[
\mathcal G_b w=([w,b_I]_R)_I,
\qquad
\mathcal I_b=\mathcal G_b^*\mathcal G_b
\quad\text{on }\mathfrak m.
\tag{1}
\]

Assume \(\mathcal I_b\succ0\). Choose an orthonormal real basis \((e_a)\) of \(\mathfrak m\), and set

\[
w_a=\mathcal I_b^{-1/2}e_a,
\qquad h_a=\mathcal G_b w_a,
\qquad
P_{\rm V}=\sum_a h_a\otimes h_a,
\quad P_{\rm H}=I-P_{\rm V}
\tag{2}
\]

on \(\mathbb R^9\otimes\mathfrak m\). The vectors \(h_a\) are orthonormal. Thus \(P_{\rm V}\) is the frozen longitudinal projection and \(P_{\rm H}\) its perpendicular normal projection. No scalar-center or common spatial-axis hypothesis is used.

Write the original charge as

\[
Q_\alpha=\frac1{\sqrt N}\sum_\mu t_{\alpha\mu}p_\mu+L_\alpha(X),
\qquad
t_{\alpha,(I,a)}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\tag{3}
\]

where \(L_\alpha\) includes its original factor \(\sqrt N\). At \(X=b\), \(L_\alpha(b)\) uses only block-diagonal fermions. Define the fast Majoranas

\[
A_{\alpha a}=t_\alpha(h_a).
\tag{4}
\]

For each fixed \(\alpha\), the kinetic Clifford identity gives \(\{A_{\alpha a},A_{\alpha d}\}=\delta_{ad}\). Since they use only offblock fermions,

\[
\boxed{\{A_{\alpha a},L_\alpha(b)\}=0.}
\tag{5}
\]

## Projected derivative term

For a fixed real symmetric projection \(P\) on fast spatial-color coordinates, define the averaged fermion derivative term of the linear normal charge by

\[
\mathcal F_P(b)
=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu,\nu}
P_{\mu\nu}
[t_{\alpha\mu},\partial_\nu L_\alpha(b)].
\tag{6}
\]

This is the Hermitian multiplication term obtained when the normal derivative hits the linearized bracket multiplier. The factor \(1/32\) is the spinor average \(1/16\) and the conversion from a Clifford product to its commutator. The anticommutator part vanishes after the spinor average, since the spin trace of \(\Gamma^I\Gamma^{JK}\) is zero. The same trace identity cancels the first-order kinetic-multiplier term in that average.

For the full fast projection \(I\), \(\mathcal F_I(b)\) is the physical Yukawa operator on the offblock fermion module at the block-diagonal tuple \(b\). Slow derivative directions supply the separate internal Yukawa operator. Linearity in the projection gives

\[
\mathcal F_I(b)-\mathcal F_{P_{\rm H}}(b)
=\mathcal F_{P_{\rm V}}(b).
\tag{7}
\]

Because the longitudinal frame in (2) is orthonormal,

\[
\mathcal F_{P_{\rm V}}(b)
=-\frac{i}{32\sqrt N}
\sum_{\alpha,a}
[A_{\alpha a},\partial_{\mathcal G_b w_a}L_\alpha(b)].
\tag{8}
\]

All derivatives in (6)–(8) are evaluated at the fixed \(b\). The projection is not differentiated in this identity.

## Gauge covariance

Let \(G_F(w)\) be the Hermitian generator on the full sixteen-flavor adjoint fermion module, with the convention

\[
[G_F(w),\psi(z)]=i\psi([w,z]_R).
\tag{9}
\]

The bracket coefficient of \(L_\alpha\) transforms in the adjoint representation. Consequently,

\[
\boxed{
\partial_{\mathcal G_bw}L_\alpha(b)
=-i[G_F(w),L_\alpha(b)].
}
\tag{10}
\]

This is an identity of multiplication operators at the frozen tuple. It follows directly by differentiating the two brackets in \(L_\alpha\) and applying Jacobi. Equivalently, an infinitesimal conjugation of the bosonic bracket coefficient is the same adjoint rotation as in (9).

Define the odd self-adjoint cubic fermion operator

\[
\boxed{
S_\alpha(b)
=-\frac1{2\sqrt N}\sum_a
\{A_{\alpha a},G_F(w_a)\}.
}
\tag{11}
\]

The symmetrization matters: an unsymmetrized product of a Majorana with a quadratic generator need not be self-adjoint. The anticommutator in (11) removes its grade-one contraction and leaves the degree-three Clifford part. No scalar shift of the adjoint gauge generator is introduced.

For odd \(L,A\) with \(\{L,A\}=0\) and even \(G\), elementary multiplication gives

\[
\{L,\{A,G\}\}=[A,[G,L]].
\tag{12}
\]

Substituting (5), (10), and (11) into (8) proves the exact restoration formula

\[
\boxed{
\mathcal F_I(b)-\mathcal F_{P_{\rm H}}(b)
=\frac1{16}\sum_{\alpha=1}^{16}
\{L_\alpha(b),S_\alpha(b)\}.
}
\tag{13}
\]

The identity retains every fast fermion state. No neutrality or vacuum expectation is imposed.

If \([b_I,b_J]=0\) for every pair, then \(L_\alpha(b)=0\) and the right side of (13) vanishes. For general block-diagonal \(b\), it is linear in the internal commutators. Thus the projected defect is not a term proportional to the full size of a commuting internal displacement.

## Relation to the physical Gauss substitution

At a frozen orthogonal slice the eliminated longitudinal momentum satisfies

\[
\mathcal G_b^*p_{\rm amb}
=-G_F^{\mathfrak m}
\tag{14}
\]

when the other retained contributions are suppressed only for displaying this coefficient. Inserting its fermionic part into the kinetic charge produces the ordered product
\(-N^{-1/2}\sum_a A_{\alpha a}G_F(w_a)\). Its Hermitian part is exactly (11). In the full slice formula, ordering, half-density differentiation, and the moving frame supply the accompanying connection terms. Equation (13) explains the curvature contribution of the symmetrized cubic part independently of those further terms.

An auxiliary gauge generator \(G_{\mathscr V}(w)\), acting on an external charged module, commutes with \(L_\alpha(b)\) and with the original fermions. Its counterpart in (11) therefore has zero anticommutator with \(L_\alpha(b)\). Auxiliary charge can still enter the remaining kinetic and connection terms, but it does not change the internal-curvature identity (13).

## Remaining form comparison

The identity locates the missing Yukawa term inside the original charge rather than estimating it as an arbitrary multiplication error. It does not by itself give a comparison with the complete slow Hamiltonian. For example, if \(D_{s,\alpha}=Q_{{\rm kin},s,\alpha}+L_\alpha(b)\), then

\[
D_{s,\alpha}^2+\{L_\alpha,S_\alpha\}
=(D_{s,\alpha}+S_\alpha)^2
-S_\alpha^2
-\{Q_{{\rm kin},s,\alpha},S_\alpha\}.
\tag{15}
\]

The last term contains both slow derivatives and moving-frame connection terms. It cannot be dropped on the basis of (13), even if an inverse-gap norm bound for \(S_\alpha\) is available. The full physical slice kinetic expression must control it jointly.

Likewise, bounding (13) by a small multiple of the internal quartic potential does not automatically yield a small multiple of the slow Hamiltonian. A potential-only loss can spoil the boson–fermion vacuum cancellation. The complete slow kinetic and Yukawa terms, or a separately proved bounded-chart conversion, must remain in any use of that bound.

The result here is the exact formula (13), its vanishing for commuting internal blocks, and the explicit connection remainder (15). A uniform operator estimate for the cubic Gauss coefficient and its incorporation into the moving slow kinetic form remain open.
