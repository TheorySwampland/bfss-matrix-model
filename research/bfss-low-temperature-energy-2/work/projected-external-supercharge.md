# Projected external supercharge

Every fixed orthogonal color projection gives a positive averaged BFSS supercharge square. Its kinetic coordinates and potential Clifford output must use the same projection. The resulting operator contains the projected full commutator potential and precisely the Yukawa block with both fermion endpoints in that color space. The projected color space need not be a Lie algebra.

For a fixed protected core, this decomposes the full Hamiltonian into a positive core operator with its actual curvature, a positive external operator, and the mixed Yukawa term. Bounded newly incident core entries control the last term independently of the buffer amplitude. The identity provides a valid way to reduce the external coefficient while retaining the core coefficient. It does not by itself replace the shifted core curvature by the intrinsic one or control a moving projection.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The supercharge normalization is the one in [covariant slow supercharge](covariant-slow-supercharge.md), and the protected split and Yukawa norm are from [low rank buffer Yukawa](low-rank-buffer-yukawa.md). These deductions have not undergone independent review.

## Fixed color projection

Work in the flat unreduced coordinate space with inherited ambient kinetic mass \(N\). Let

\[
\mathfrak{su}(N)=\mathfrak k\oplus\mathfrak e
\tag{1}
\]

be a fixed orthogonal real color decomposition. Write the original supercharge as

\[
Q_\alpha
=\frac1{\sqrt N}\sum_{I,a}t_{\alpha,Ia}p_{Ia}
+L_\alpha(X),
\qquad
t_{\alpha,Ia}
=\sum_\beta\Gamma^I_{\alpha\beta}\psi_{\beta a},
\qquad
\{\psi_{\beta a},\psi_{\gamma b}\}
=\delta_{\beta\gamma}\delta_{ab}.
\tag{2}
\]

The bracket multiplier \(L_\alpha\) is linear in the Majoranas and in
\(K_{IJ}=[X_I,X_J]_R\). Its normalization is fixed by the original identity

\[
\frac1{16}\sum_\alpha Q_\alpha^2
=\frac1{2N}\sum_{I,a}p_{Ia}^2
+\frac N2\sum_{I<J}\|K_{IJ}\|_{\rm HS}^2+F_N(X).
\tag{3}
\]

For \(\mathfrak a=\mathfrak k\) or \(\mathfrak e\), let \(L_\alpha^{\mathfrak a}\) retain only the Majorana color output in \(\mathfrak a\), equivalently replacing \(K_{IJ}\) by \(P_{\mathfrak a}K_{IJ}\). Define

\[
Q_\alpha^{\mathfrak a}
=\frac1{\sqrt N}\sum_{I,a\in\mathfrak a}
t_{\alpha,Ia}p_{Ia}+L_\alpha^{\mathfrak a}(X).
\tag{4}
\]

All background coordinates still occur in the commutator in (4). Only the momentum variables and the potential Clifford output are restricted. The other coordinates act as parameters.

## Exact averaged square

The identity is

\[
\boxed{
H_{\mathfrak a}(X)
:=\frac1{16}\sum_\alpha
(Q_\alpha^{\mathfrak a})^2
=T_{\mathfrak a}
+\frac N2\sum_{I<J}\|P_{\mathfrak a}K_{IJ}\|_{\rm HS}^2
+F_{\mathfrak a\mathfrak a}(X)\succeq0.
}
\tag{5}
\]

Here \(T_{\mathfrak a}=(2N)^{-1}\sum_{I,a\in\mathfrak a}p_{Ia}^2\), and \(F_{\mathfrak a\mathfrak a}\) is the full Yukawa polynomial with both Majorana color endpoints in \(\mathfrak a\).

To verify (5), the kinetic square uses the same constant orthonormal Clifford columns as (2). The spin-averaged square of the potential multiplier gives the projected curvature norm through the trace pairing of the \(\Gamma^{IJ}\). The averaged first-order cross coefficient vanishes:

\[
\operatorname{tr}_{16}(\Gamma^I\Gamma^{JK})=0.
\tag{6}
\]

The remaining cross term differentiates the multiplier. If
\([T_a,T_c]_R=f_{acb}T_b\), then

\[
\partial_{X_{I,a}}K_{JK}^{b}
=\delta_{IJ}\sum_c f_{acb}X_{K,c}
+\delta_{IK}\sum_c f_{cab}X_{J,c}.
\tag{7}
\]

In the projected calculation the derivative color \(a\) and multiplier color \(b\) both lie in \(\mathfrak a\), while the background color \(c\) still runs over the entire algebra. Thus the derivative contraction is exactly the original Yukawa contraction with its two fermion endpoints restricted to \(\mathfrak a\). There is no projected bracket closure assumption and no missing background component.

The calculation holds first on compact smooth cores. With the complementary coordinates frozen, \(H_{\mathfrak a}\) is a nonnegative differential form in the \(\mathfrak a\) coordinates; integrating the parameter-dependent forms preserves positivity. Dirichlet restriction and Friedrichs closure preserve it as well. No gauge constraint is required for the averaged identity.

## Protected core decomposition

Now take \(\mathfrak k=\mathfrak{su}(P_1\mathbb C^N)\), with the fixed protected projection of [low rank buffer Yukawa](low-rank-buffer-yukawa.md). Write \(B_1=P_1XP_1\) and \(W=P_1X(1-P_1)+(1-P_1)XP_1\). Then

\[
P_{\mathfrak k}K_{IJ}
=[B_{1,I},B_{1,J}]_R
+\operatorname{tf}_{P_1}\!
\left(
P_1[W_I,W_J]_RP_1
\right).
\tag{8}
\]

Its Yukawa block is the intrinsic one:
\(F_{\mathfrak k\mathfrak k}(X)=F_m(B_1)\).
Consequently \(H_{\mathfrak k}\) is the intrinsic-core kinetic and Yukawa operator with the actual shifted core curvature (8). This shifted operator is nonnegative by (5), even though its scalar potential need not dominate the intrinsic core potential.

Splitting the full Yukawa polynomial into the two diagonal blocks and the mixed block gives the exact operator identity

\[
\boxed{
H_N=H_{\mathfrak k}+H_{\mathfrak e}+F_{\mathfrak k\mathfrak e}(X).
}
\tag{9}
\]

The scalar kinetic and commutator norms split orthogonally. No scalar potential remainder is discarded in (9).

When the only incidence from the protected core is the bounded newly removed-core field \(W\), all mixed Yukawa coefficients come from \(W\). Let \(\Pi_{\mathfrak k}\) be the Clifford parity of the core factor. It reverses core Majoranas and fixes external Majoranas. Therefore

\[
F_{\mathfrak k\mathfrak e}(X)
=\frac12\left(
F_N(W)-\Pi_{\mathfrak k}F_N(W)\Pi_{\mathfrak k}
\right),
\qquad
\|F_{\mathfrak k\mathfrak e}(X)\|
\le\|F_N(W)\|.
\tag{10}
\]

If \(W\) is the field (7) in the Yukawa note, then

\[
\boxed{
H_N\succeq H_{\mathfrak k}+\theta H_{\mathfrak e}
-144N\ell R,
\qquad 0\le\theta\le1.
}
\tag{11}
\]

This follows from the actual positivity of \(H_{\mathfrak e}\). Any other core incidence, including selected fast fields, must remain in the mixed term or receive its own bound; it is not included in \(144N\ell R\).

## External Yukawa floor

There is a useful rank-sensitive bound for the external coefficient. Put
\(d=\dim\mathfrak e\), and let \(h_X=\sum_I\Gamma^I\otimes\operatorname{ad}X_I\) be the one-particle Yukawa matrix in the convention where the Clifford norm is at most one quarter of its trace norm. Tracelessness and the adjoint Casimir give

\[
\|h_X\|_{\rm HS}^2
=32N|X|_{\rm HS}^2.
\tag{12}
\]

The external compression has rank at most \(16d\). Thus

\[
\boxed{
\|F_{\mathfrak e\mathfrak e}(X)\|
\le\frac14\operatorname{Tr}
\left|P_{\mathfrak e}h_XP_{\mathfrak e}\right|
\le4\sqrt{2Nd}\,|X|_{\rm HS}.
}
\tag{13}
\]

On a source region \(|X|_{\rm HS}\le\sqrt N D\), \(D\ge1\), choose

\[
\theta=\frac{\sqrt d}{ND}\le1.
\tag{14}
\]

Keeping the positive projected scalar potential until this point and then discarding it yields the concrete lower form

\[
\boxed{
H_N\succeq H_{\mathfrak k}
+\frac{\theta}{2N}(-\Delta_{\mathfrak e})
-4\sqrt2\,d-144N\ell R.
}
\tag{15}
\]

This is still a shifted-core comparison. It is not a product heat theorem, since \(H_{\mathfrak k}\) retains the curvature shift depending on external coordinates. A further valid comparison with the intrinsic core is required before a product trace can be asserted.

The possible entropy scale of the external free comparison is explicit. There are \(9d\) external bosonic coordinates in a ball of radius at most \(\sqrt N D\). At a fixed positive inverse temperature their ordinary free heat-volume bound, with coefficient \(\theta/(2N)\), has logarithm at most

\[
C_\beta N^2+C\,d\log(\mathrm e+D).
\tag{16}
\]

Indeed its Gaussian volume bound has base
\(C_\beta N^3D^3/d^{3/2}\); the dimension contribution
\(d\log(N^2/d)\) is at most \(N^2/\mathrm e\).
The external Clifford multiplicity adds only \(8d\log2\).

If the complementary defining rank is \(O(q)\), then \(d=O(Nq)\), and (16) has the desired rank-sensitive radius dependence. If the external color space includes a macroscopic halo, \(d\) can be \(O(N^2)\): reducing the coefficient of this whole positive operator also changes that halo. The identity does not isolate a small low-rank external sector while leaving an arbitrary cold halo unchanged.

## Non-Lie protected core

There is a smaller coordinate loss if one retains a color subspace that is not a Lie algebra. Fix \(L\subset P_0\) with \(0<\ell<n_0\), and work within \(\mathfrak{su}(P_0\mathbb C^N)\). Define

\[
\mathfrak c
=\left(\operatorname{tf}_{P_0}
\operatorname{Herm}(L)\right)^\perp
=\{T\in\mathfrak{su}(P_0):P_LTP_L=0\}.
\tag{17}
\]

The trace-free embedding of \(\operatorname{Herm}(L)\) is injective when \(L\) is a proper subspace of \(P_0\). Therefore

\[
\boxed{
\operatorname{codim}_{\mathfrak{su}(P_0)}\mathfrak c=\ell^2,
\qquad
\dim\mathfrak c=n_0^2-1-\ell^2.
}
\tag{18}
\]

The omitted directions include the trace-free relative-center direction; replacing \(\ell^2\) by \(\ell^2-1\) would miss it. In the block split \(P_0=P_1+P_L\), the space \(\mathfrak c\) retains every \(P_1\)-to-\(L\) color and the intrinsic \(\mathfrak{su}(P_1)\) colors.

At selected fluctuation \(Y=0\), the buffer curvature in the protected-core note is supported entirely on \(L\times L\). Hence

\[
P_{\mathfrak c}C^\beta_{IJ}=0,
\qquad
P_{\mathfrak c}[X_I,X_J]_R
=P_{\mathfrak c}[B_I,B_J]_R,
\qquad
F_{\mathfrak c\mathfrak c}(X)
=F_{\mathfrak c\mathfrak c}(B).
\tag{19}
\]

The last equality follows because both fermion colors are supported inside \(P_0\), so the buffer adjoint action has no matrix element between them. Applying (5) with \(\mathfrak a=\mathfrak c\) proves the exact positive operator

\[
\boxed{
H_{\mathfrak c}(B)
=T_{\mathfrak c}
+\frac N2\sum_{I<J}
\|P_{\mathfrak c}[B_I,B_J]_R\|_{\rm HS}^2
+F_{\mathfrak c\mathfrak c}(B)
\succeq0.
}
\tag{20}
\]

It is independent of the buffer amplitude. The \(\ell^2\) omitted core colors, corresponding to \(9\ell^2\) real bosonic coordinates, remain parameters in (20); no Lie closure of \(\mathfrak c\) is required. For nonzero selected \(Y\), the additional projected curvature \(P_{\mathfrak c}C^Y\) must remain unless separately controlled.

The mixed Yukawa boundary is different from the smaller intrinsic-core split. Since \(\mathfrak c\) keeps \(P_1\)-to-\(L\) colors, the buffer adjoint action can send them to \(P_1\)-to-\(Q\) colors. For unit vectors \(p\in P_1\), \(l\in L\), \(q\in Q\), take
\(\beta_1=t(|l\rangle\langle q|+|q\rangle\langle l|)\) and
\(a=(|p\rangle\langle l|+|l\rangle\langle p|)/\sqrt2\in\mathfrak c\).
Then \([\beta_1,a]_R\) is a unit Hilbert–Schmidt \(P_1\)-to-\(Q\) color multiplied by \(t\). The mixed coefficient \(F_{\mathfrak c,\mathfrak c^\perp}(\beta)\) is therefore unbounded with \(t\), even if the bounded core incidence vanishes.

Thus (20) supplies a concrete positive recursive core target with only \(\ell^2\) omitted core colors. It does not permit dropping the mixed buffer Yukawa term, and it does not prove a heat comparison with a cost depending only on that codimension.

## Differential scope

The projection throughout is fixed, and the kinetic term contains all nine coordinates for each retained color. This is an identity in the flat full coordinate space. A Coulomb slice that has eliminated selected normal momenta, or the buffer-dependent choice of \(P_1\), needs a separate derivative and chart argument. Equations (5), (9), and (15) do not suppress those additional terms.

An unchanged nonnegative scalar mass can be split across the orthogonal coordinates and retained in the corresponding positive blocks. No energy subtraction is required for (11) or (15). Their remaining obstacle is the intrinsic-core replacement and the geometry of the chosen projection, rather than the sign of the projected external operator.
