# Covariant slow supercharge

The natural orthogonal connection on the intrinsic normal bundle admits an exact slow supersymmetry identity. Its only additional term in the average of the sixteen slow supercharge squares is the contraction of its curvature with two slow Majoranas. That contraction is bounded by the fast boson occupation, with coefficient of order \(n/(Ng^2)\). It has no reference-vacuum constant. Thus the natural connection preserves the positivity argument after paying a small fraction of the positive fast excitation energy.

This is an algebraic advance toward a connected slow induction, not a heat comparison with the ordinary slow Hamiltonian. The complete modified momentum in [moving normal slice density](moving-normal-slice-density.md), equation (11d), also contains a nonlinear normal vector field and an offblock fermion charge. Its charge does not commute with the slow kinetic Clifford coefficients, so the identity below cannot be applied to that whole momentum without additional terms.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The algebraic inputs are [auxiliary charge heat induction](auxiliary-charge-heat-induction.md) and the actual coefficient normalization in [Gauss connection curvature](gauss-connection-curvature.md). The curvature estimate is proved separately in [normal bundle curvature](normal-bundle-curvature.md). This new deduction has not undergone independent review.

## Compatible connection

Fix a block split of rank \(n\) at ambient coupling \(N\ge n\). Let \(\mu=(I,h)\) range over a trace-orthonormal basis of the slow block-diagonal coordinate space. Block-center coordinates can be included; their bracket potential is zero. Write the original slow supercharges as

\[
Q_{s,\alpha}
=\frac1{\sqrt N}\sum_\mu t_{\alpha\mu}p_\mu+L_\alpha(b),
\qquad
\{t_{\alpha\mu},t_{\alpha\nu}\}=\delta_{\mu\nu},
\qquad p_\mu=-i\partial_\mu.
\tag{1}
\]

Here \(t_{\alpha\mu}=\psi(k_\alpha e_\mu)\) are the original constant slow Majoranas, and \(L_\alpha\) is the original bracket term. The accepted spinor-average identity holds before slow singlet projection:

\[
H_s=\frac1{16}\sum_{\alpha=1}^{16}Q_{s,\alpha}^2
=\frac1{2N}\sum_\mu p_\mu^2+V_s+F_s.
\tag{2}
\]

On a fixed orthonormal frame of the intrinsic normal bundle, let

\[
\nabla_\mu=\partial_\mu+\mathcal A_\mu,
\qquad
\mathcal A_\mu^*=-\mathcal A_\mu,
\qquad
\pi_\mu=-i\nabla_\mu,
\qquad
\mathcal F_{\mu\nu}=[\nabla_\mu,\nabla_\nu].
\tag{3}
\]

For the natural orthogonal connection, \(\mathcal A_\mu\) is the induced bosonic rotation generator. It acts on the normal coordinates and commutes with every slow Clifford coefficient and with \(L_\alpha(b)\). More generally the calculation below applies to any unitary auxiliary connection with these commutations. All identities are first made on a common compact smooth form core where the indicated coefficients and derivatives are defined.

Define

\[
Q^\nabla_{s,\alpha}
=\frac1{\sqrt N}\sum_\mu t_{\alpha\mu}\pi_\mu+L_\alpha(b),
\qquad
H_s^\nabla
=\frac1{2N}\sum_\mu\pi_\mu^2+V_s+F_s.
\tag{4}
\]

Because the natural horizontal fields have zero divergence in the reference bundle measure, their momenta in (3) are symmetric on that core. No change of the slow Clifford frame is made in (4).

## Exact averaged square

Clifford anticommutation and \([\pi_\mu,\pi_\nu]=-\mathcal F_{\mu\nu}\) give

\[
\left(\frac1{\sqrt N}\sum_\mu t_{\alpha\mu}\pi_\mu\right)^2
=\frac1{2N}\sum_\mu\pi_\mu^2
-\frac1{4N}\sum_{\mu,\nu}
[t_{\alpha\mu},t_{\alpha\nu}]\mathcal F_{\mu\nu}.
\tag{5}
\]

The extra cross term with \(L_\alpha\), relative to the ordinary square, is

\[
\frac1{\sqrt N}\sum_\mu
\{t_{\alpha\mu},L_\alpha\}(-i\mathcal A_\mu).
\tag{6}
\]

Its spinor average vanishes exactly. Indeed, its spin coefficient is a trace of \(\Gamma^I\Gamma^{JK}\); it is zero for all \(I,J,K\). Equivalently, this is the same spinor trace that removes the gauge source in (2). No Gauss constraint, factorized fermion state, or separately neutral fast sector is needed.

Consequently, with

\[
\mathcal C_\alpha
=-\frac1{4N}\sum_{\mu,\nu}
[t_{\alpha\mu},t_{\alpha\nu}]\mathcal F_{\mu\nu},
\qquad
\overline{\mathcal C}=\frac1{16}\sum_\alpha\mathcal C_\alpha,
\tag{7}
\]

the exact identity is

\[
\boxed{
\frac1{16}\sum_\alpha (Q^\nabla_{s,\alpha})^2
=H_s^\nabla+\overline{\mathcal C}.
}
\tag{8}
\]

The two skew-adjoint factors in (7) commute, so each \(\mathcal C_\alpha\) is Hermitian. The full internal Yukawa term \(F_s\) remains unchanged in (8). There is no replacement of a potential subtraction by a temperature change.

For comparison with the ordinary operator, set \(a_\mu=-i\mathcal A_\mu\), which is Hermitian. The exact difference is

\[
\boxed{
H_s^\nabla-H_s
=\frac1{2N}\sum_\mu
\bigl(\{p_\mu,a_\mu\}+a_\mu^2\bigr).
}
\tag{9}
\]

Equation (8) controls the curvature arising from the covariant square. It does not remove the first-order difference in (9), or prove a comparison of the two heat traces.

## Natural normal curvature

For \(G=G_b\), \(M=G^*G\), and \(P=I-GM^{-1}G^*\), the induced finite-dimensional normal curvature is

\[
R_{\mu\nu}
=P[\partial_\mu P,\partial_\nu P]P
=P G_\mu M^{-1}G_\nu^*P
-P G_\nu M^{-1}G_\mu^*P,
\qquad G_\mu=\partial_\mu G.
\tag{10}
\]

Its action on normal wavefunctions is the rotation generator \(\mathcal F_{\mu\nu}=d\Gamma(R_{\mu\nu})\). The convention is \(d\Gamma(R)=-(RY)\cdot\nabla_Y\) for a real skew matrix \(R\). This is number preserving for any fixed isotropic reference oscillator within each pair space.

Let \(g_{pq}>0\) be a uniform lower bound for the pair inertia singular value, and let \(\mathcal N_{{\rm b},pq}\) be the fixed reference boson number on that pair. The factorization and one-particle estimate in the normal-curvature note prove, with a universal constant \(C\),

\[
\boxed{
-\mathcal W\preceq\mathcal C_\alpha\preceq\mathcal W,
\qquad
\mathcal W
=\frac C N\sum_{p<q}
\frac{n_p+n_q}{g_{pq}^2}\mathcal N_{{\rm b},pq}.
}
\tag{11}
\]

The same inequality holds for \(\overline{\mathcal C}\). The coefficient comes from a Clifford contraction before taking operator norms; summing separate coordinate bounds would lose the useful rank dependence. Since second quantization of a positive one-particle operator is positive even when its matrix entries act on the common slow Clifford factor, (11) holds on every bosonic occupation level and on arbitrary correlated slow-fast vectors.

In particular the curvature annihilates the reference bosonic vacuum exactly. It is linear in the occupation, in contrast to the square of an unbounded connection generator. These are different operators, and only the curvature is estimated in (11).

## Positivity with the fast energy

Put \(g=\min_{p<q}g_{pq}\) and define the fixed positive reference fast energy

\[
R_{\rm b}=\sum_{p<q}g_{pq}\mathcal N_{{\rm b},pq}.
\tag{12}
\]

Then \(n_p+n_q\le n\) gives

\[
\mathcal W\preceq\frac{Cn}{Ng^3}R_{\rm b}.
\tag{13}
\]

Positivity of the squares in (8) therefore yields the actual form inequalities

\[
\boxed{
H_s^\nabla\succeq-\mathcal W,
\qquad
H_s^\nabla+R_{\rm b}
\succeq\left(1-\frac{Cn}{Ng^3}\right)R_{\rm b}.
}
\tag{14}
\]

For sufficiently large gap these recover nonnegativity while retaining the slow covariant derivative. They require no comparison of \(a_\mu^2\) with \(R_{\rm b}\).

On a small relative block tube the reference and instantaneous oscillator widths differ by \(O(\varepsilon)\). The same normal-curvature note proves a statewise form version using the actual positive bosonic excitation \(\mathcal K_{\rm b}(b)\):

\[
\mathcal W
\preceq\frac{Cn}{Ng^3}\mathcal K_{\rm b}(b)
+C\varepsilon^2\frac{n\Delta}{Ng^2}I,
\qquad \Delta=n^2-\sum_pn_p^2.
\tag{15}
\]

Thus the curvature can instead be paid from the actual fast excitation with a rank-defect vacuum remainder. The scalar physical vacuum energy remains the separate curvature debt from the physical quadratic heat theorem. Equation (15) has no Gibbs-state or quasifree-state assumption.

## Induction boundary

The natural orthogonal connection is equivariant and preserves each fixed pair reference number. All identities above therefore restrict to the same joint residual invariant space and can retain an earlier auxiliary gauge representation. They restore one structural ingredient of the auxiliary induction: averaged slow-square positivity with an explicit fast-energy debt.

They do not establish the connected weighted heat hypothesis in [connection heat selection](connection-heat-selection.md). A heat induction would still have to retain this connection through its localization and successor charts, and control the same curvature debt at those steps. Equation (9) is not a heat domination statement.

For the actual modified momentum in the moving-density note, the orbital term \(\mathsf K C^*p_Y\) is generally nonlinear in \(Y\), and the charge term \(\mathsf K M^{-1/2}G_F^{\mathfrak m}\) does not commute with the slow Majoranas. The latter fails precisely the compatibility used in (5) and (6). Its symmetric supercharge consequently has additional principal and cubic terms; treating that entire momentum as the connection in (3) would omit them. The present lemma isolates the valid natural-normal contribution and the explicit positivity budget it supplies.
