# Auxiliary charge heat induction

The ordinary local heat induction can retain a shared gauge constraint by carrying an arbitrary auxiliary charged Hilbert space. The appropriate inductive bound is a dimension-normalized bound for every slow representation multiplicity. It is stronger than a singlet heat bound and allows a fast oscillator to screen slow charge without discarding those sectors.

Two actual ingredients extend to this formulation. The Coulomb slice kinetic lower bound is uniform in the auxiliary representation, because its generator occurs inside the eliminated positive momentum square. Also, averaging the sixteen original supercharge squares removes the gauge source before imposing Gauss' law. The ordinary Cartesian Dirichlet Hamiltonian is therefore positive in all auxiliary-equivariant sectors. The argument below identifies a consistent induction statement; it does not prove its required radius dependence or complete the local heat theorem.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. Inputs are the unsimplified gauge term in the accepted [charge-square derivation](../input/openai/threshold-bound-state/sections/02-algebra.tex), the [polar supercharge form](polar-supercharge-form.md), and the actual [Coulomb slice kinetic bound](coulomb-slice-kinetic.md). This deduction has not undergone independent review.

## Averaged positivity before the constraint

Let \(\mathscr H_s=L^2(\mathfrak{su}(n)^9)\otimes\mathscr F_n\), before singlet projection. The ambient coupling may be fixed independently of the block rank: the kinetic and bracket coefficients in the supercharge are respectively \(N^{-1/2}\) and \(N^{1/2}\). Denote the corresponding ordinary Hamiltonian by \(H_{N|n}\).

Before using the Gauss condition, the massless square calculation has the form

\[
Q_v^2=H_{N|n}+G_s\bigl(a(v)\cdot X\bigr),
\qquad a_I(v)=v^{\mathsf T}\Gamma^Iv,
\tag{1}
\]

with the common sign convention for the full orbital-plus-fermion generator. The exact sign of the last term will not matter for its average. It is the sum of the orbital cross term and the scalar-spin term explicitly displayed before gauge cancellation in the source derivation.

For an orthonormal real spinor basis \((v_\alpha)_{\alpha=1}^{16}\),

\[
\frac1{16}\sum_\alpha a_I(v_\alpha)
=\frac1{16}\operatorname{Tr}\Gamma^I=0.
\]

Hence the unrestricted compact core has the exact quadratic-form identity

\[
\boxed{
H_{N|n}=\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha^2\succeq0.
}
\tag{2}
\]

The same identity holds after restricting to compact-support Dirichlet forms in any gauge-invariant Cartesian region. It requires neither a singlet condition for the slow system nor a compensating Casimir term.

Let \(\mathscr V\) carry a unitary representation of the residual compact gauge group \(K\), and let \(R\succeq0\) commute with that representation. The joint physical space is

\[
\mathscr H_{s,\mathscr V}^{\rm phys}
=(\mathscr H_s\otimes\mathscr V)^K,
\qquad H^{\rm ext}=H_{N|n}\otimes I+I\otimes R.
\tag{3}
\]

Every \(Q_\alpha\otimes I\) commutes with the total group action and preserves this space. On it the individual gauge source in (1) may become a nonzero auxiliary charge source; its spinor average still vanishes. Thus (2) and positivity of \(R\) prove \(H^{\rm ext}\succeq0\) on the actual joint constrained space.

## Averaged angular square

For a relative block radius \(r\), put \(c=(2N)^{-1/2}\) and use the polar decomposition

\[
Q_\alpha=cU_\alpha p_r+A_\alpha,
\qquad
\overline P=\frac1{16}\sum_\alpha A_\alpha^2\succeq0.
\tag{4}
\]

The polar identities that do not use Gauss remain unchanged. Averaging (1) before squaring the polar expressions gives

\[
\boxed{
H_{N|n}=T_{\rm rad}+\overline P
+\frac{ic}{r}\overline{U_\alpha A_\alpha}
-\frac{3ic}{r}\overline{U_\alpha L_\alpha}.
}
\tag{5}
\]

Likewise the second-square identity is

\[
\boxed{
\overline P
=\overline{A_{{\rm kin},\alpha}^2}
+V+F+\frac{2ic}{r}\overline{U_\alpha L_\alpha}.
}
\tag{6}
\]

These identities hold on unrestricted slow vectors, and therefore on every joint space in (3). The potential bound derived from (6),

\[
V\preceq2\overline P+2\|F(X)\|+\frac{4c^2}{r^2},
\tag{7}
\]

does not acquire an auxiliary charge norm. The same is true of the curvature form estimate obtained by Cauchy–Schwarz from (5)–(6).

For a scalar real partition \(\sum_j\chi_j^2=1\), the Dirac IMS error averages to

\[
\sum_j\frac1{16}\sum_\alpha
\|[A_\alpha,\chi_j]\Psi\|^2
=\frac1{2Nr^2}\sum_j
\int|\nabla_S\chi_j|^2|\Psi|^2.
\tag{8}
\]

Thus the positivity, potential compression, and geometric IMS parts of the angular tube argument can be formulated for \(\overline P\) with auxiliary charge present. This observation does not bound its local heat trace. In particular, applying convexity to replace the heat trace of the average by heat traces of individual charged squares can reintroduce the divergent charged zero modes; that replacement is unnecessary and is not made here.

## Slice estimate with auxiliary charge

In the exact orthogonal Coulomb slice, the off-block constraint becomes

\[
\mathcal G_X^*p_{\rm amb}f
=-(G_F^{\mathfrak n}+G_{\mathscr V}^{\mathfrak n})f.
\tag{9}
\]

The complete right side occurs inside the positive eliminated square \(|\xi_f|^2\) of the kinetic decomposition. Dropping that square proves the same lower bound as before:

\[
\boxed{
WTW^{-1}\succeq
-\frac1{2N}\Delta_{\mathcal S}
-\frac{9}{2(1-\zeta)^2}
\operatorname{tr}_{\mathfrak n}(\mathcal I_c^{-1}),
}
\tag{10}
\]

with constants independent of the highest weight, generator norm, and dimension of \(\mathscr V\). The potential \(V+F\) acts trivially on \(\mathscr V\), and the commuting energy \(R\) is unchanged by the gauge pullback. Both slow and normal slice derivatives remain in (10).

For finite-dimensional \(\mathscr V\), all steps are ordinary vector-valued compact-core identities. If \(\operatorname{Tr}_{\mathscr V}e^{-\beta R}<\infty\), spectral cutoffs of \(R\) are finite-dimensional and commute with the compact group. The bound extends by these cutoffs and monotone heat-trace convergence. No bound on the auxiliary generator is required in the limiting scalar comparison.

## Representation-uniform induction statement

Let \(H_s\) be a fixed gauge-invariant slow operator, such as one of the actual local Dirichlet restrictions under consideration. The useful inductive assertion is that a scalar \(A_s(\beta)\) satisfies

\[
\boxed{
\operatorname{Tr}_{(\mathscr H_s\otimes\mathscr V)^K}
e^{-\beta(H_s\otimes I+I\otimes R)}
\le A_s(\beta)\operatorname{Tr}_{\mathscr V}e^{-\beta R}
}
\tag{11}
\]

for every auxiliary representation and commuting nonnegative \(R\) with finite heat trace. A separately singlet heat bound is only the case \(\mathscr V=\mathbb C\), \(R=0\); it does not imply (11).

Write the slow isotypic decomposition as

\[
\mathscr H_s=\bigoplus_{\pi\in\widehat K}
V_\pi\otimes\mathscr M_\pi,
\qquad
H_s=\bigoplus_\pi I_{V_\pi}\otimes H_{s,\pi},
\qquad
z_{s,\pi}(\beta)=\operatorname{Tr}_{\mathscr M_\pi}
e^{-\beta H_{s,\pi}}.
\tag{12}
\]

Schur orthogonality proves that (11) is equivalent to

\[
\boxed{
z_{s,\pi}(\beta)\le A_s(\beta)\dim V_\pi
\quad\text{for every }\pi.
}
\tag{13}
\]

Indeed, choosing \(\mathscr V=V_\pi^*\) and \(R=0\) proves necessity. For sufficiency, decompose \(\mathscr V\) into irreducible representations and multiplicity spaces on which \(R\) acts; the joint invariant trace pairs \(\pi\) only with \(\pi^*\), and (13) bounds each positive summand by the corresponding summand of the auxiliary heat trace.

There is an equivalent operator formulation. With \(P_K\) the joint group projection, define the positive auxiliary operator

\[
\mathcal T_{s,\mathscr V}(\beta)
=\operatorname{Tr}_{\mathscr H_s}
\left[P_K(e^{-\beta H_s}\otimes I_{\mathscr V})\right].
\tag{14}
\]

On an irreducible \(V_\pi^*\) it equals \(z_{s,\pi}(\beta)I/\dim V_\pi\). Thus

\[
\boxed{\mathcal T_{s,\mathscr V}(\beta)\preceq A_s(\beta)I_{\mathscr V}.}
\tag{15}
\]

For a product of independent slow block groups, this operator inequality can be applied one block at a time. It remains valid when the common auxiliary module has correlations among its block-group factors. No tensor-product assumption on its representation multiplicities is required.

## Conditional fast extraction

Suppose a separately proved local operator comparison reduces a chart to

\[
H_s\otimes I+I\otimes H_f-C\Delta,
\tag{16}
\]

on the same residual joint invariant space, with \(H_f\succeq0\) commuting with the residual block group. If the slow bound (11) holds, take the auxiliary module to be the full fast Hilbert space, with \(R=H_f\). Then

\[
\boxed{
Z_{\rm chart}(\beta)
\le e^{\beta C\Delta}A_s(\beta)
\operatorname{Tr}_{\rm fast}e^{-\beta H_f}.
}
\tag{17}
\]

An earlier auxiliary factor can be carried along by replacing \(R\) with \(H_f+R_{\rm earlier}\). At scalar block centers, the completed supersymmetric normal oscillator commutes with the entire block group and has full ordinary heat trace at most \(e^{C_{b_0}\Delta}\) when its inverse-temperature gap is bounded below. Thus it is compatible with (17), including every charged fast sector.

Equation (17) is conditional on the actual local comparison (16) and the stronger slow bound (11). It cannot be obtained by replacing \(A_s\) with a known neutral-slow partition function. In particular a coefficient-frozen oscillator bound alone supplies neither premise.

## Remaining analytic requirement

The kinetic transfer and averaged positivity have no representation-dependent loss. This removes a structural reason to impose separate slow and fast neutrality in a prospective induction. A bounded-coordinate terminal region can be estimated after enlarging the auxiliary-equivariant space, producing precisely a scalar coordinate heat bound times \(\operatorname{Tr}_{\mathscr V}e^{-\beta R}\).

The desired rank-linear radius exponent still requires an actual cover with controlled normal widths and a moving-potential comparison of the form (16), or a suitable form retaining the same auxiliary statement. Noncommuting internal blocks, derivative couplings retained by the slice, and the treatment of collisions are not settled by (10)–(17). Those are the remaining analytic premises; the charged multiplicities must remain inside the induction until they have been bounded uniformly as in (13).
