# Mixed orbit bandwidth

The bounded-Clifford-degree argument extends to the combined transverse-boson and fermion gauge Casimir, but its bound contains the highest weight of the transverse bosonic representation. The total Gauss constraint does not bound that weight. An explicit family of physical \(SU(2)\) singlets shows that the actual two-fast primitive has an unbounded full kinetic commutator even on a fixed separated amplitude region.

This is a concrete obstruction to deriving a uniform operator estimate for the full kinetic remainder from fermion degree and singletness alone. It is not a counterexample to a Gibbs-specific estimate. The positive result isolates the weaker first orbital-weight moment that such an estimate could control. The [entry](../ENTRY.md) was read in full.

## Two different orbital representations

Let \(G_a^{(1)}\) generate color conjugation of \(X_1\), let

\[
G_a^{\rm B}=\sum_{r=2}^9G_a^{(r)}
\]

be the transverse bosonic color generator, and let \(G_a^{\rm F}\) be the fermion generator. Physical wavefunctions satisfy

\[
(G_a^{(1)}+G_a^{\rm B}+G_a^{\rm F})\Psi=0.
\tag{1}
\]

The representation of the **total nine-matrix bosonic action** must therefore match the dual of a fermion representation. Its highest weights have the finite Fock bound used in [fermion Casimir bandwidth](fermion-casimir-bandwidth.md).

The transverse eight-matrix action is a different representation. Its large weight can be compensated by the \(X_1\) orbital weight in (1). Neither term is separately bounded by the fermion Fock weights. This distinction remains true on the exact physical singlet Hilbert space. For a physical equivariant multiplier, the total orbital Casimir does satisfy

\[
[C_{\rm orbital,total},D]\Psi=[C_{\rm F},D]\Psi
\]

on physical vectors, since both \(\Psi\) and \(D\Psi\) are singlets. That valid identity controls a different operator from the distinguished-matrix orbit kinetic term. Physical relative angular derivatives remain.

Define

\[
C_{\rm B}=\sum_a(G_a^{\rm B})^2,
\qquad
C_{{\rm B}+{\rm F}}=\sum_a(G_a^{\rm B}+G_a^{\rm F})^2.
\tag{2}
\]

For any Clifford-valued multiplier \(D(X_1)\), the transverse orbital generators commute with \(D\). Consequently

\[
\boxed{
[C_{{\rm B}+{\rm F}},D]
=[C_{\rm F},D]
+2\sum_aG_a^{\rm B}[G_a^{\rm F},D].
}
\tag{3}
\]

The second term is the mixed orbital–fermion contribution. Replacing \(G^{\rm B}\) by \(-G^{(1)}-G^{\rm F}\) using (1) transfers this derivative to the distinguished matrix; it does not eliminate it.

## Conditional combined bandwidth

Decompose the transverse boson Hilbert space into \(SU(N)\) isotypic components, with highest weights \(\lambda\). Use the trace normalization \(C_2(\mathrm{ad})=2N\) and the standard zero-sum coordinates for \(\lambda\). Define the positive central weight operator

\[
\mathcal L_{\rm B}\big\vert_{\lambda}=\|\lambda\|_\infty I.
\tag{4}
\]

This is the transverse representation weight, not the total nine-matrix weight. It is preferable here to the larger quadratic Casimir.

Let \(D\) have Clifford degree at most \(k\), act trivially on the transverse bosonic coordinates, and have bounded operator norm. On a fixed transverse isotypic component,

\[
\boxed{
\|[C_{{\rm B}+{\rm F}},D]\|_\lambda
\le\bigl[4k\|\lambda\|_\infty+34k(N-1)\bigr]\|D\|.
}
\tag{5}
\]

Auxiliary coefficients commuting with the transverse action are allowed. In particular they may be functions of \(X_1\).

To prove (5), a highest weight \(\nu\) of \(V_\lambda\otimes\mathcal F_N\) differs from \(\lambda\) by a weight of \(\mathcal F_N\). The tensor-support argument and the Fock weight bound in the fermion-bandwidth note give

\[
\|\nu\|_\infty\le\|\lambda\|_\infty+8(N-1).
\]

Under conjugation by the combined boson–fermion action, \(D\) transforms in the same bounded-degree Clifford module as under the fermion action alone. A nonzero matrix element linking combined highest weights \(\nu,\nu'\) therefore satisfies \(\|\nu'-\nu\|_1\le2k\). With \(c(\nu)=(\nu,\nu+2\rho)\),

\[
\begin{aligned}
|c(\nu')-c(\nu)|
&\le\|\nu'-\nu\|_1\|\nu'+\nu+2\rho\|_\infty\\
&\le4k\|\lambda\|_\infty+34k(N-1).
\end{aligned}
\tag{6}
\]

The operator-valued Bernstein argument from the same note converts this spectral frequency bound into (5). It applies separately on each finite-dimensional representation, with arbitrary multiplicity spaces. No derivative-square row norm is used.

In direct-sum form, for any density with the indicated finite moment,

\[
\boxed{
\bigl|\operatorname{Tr}\rho[C_{{\rm B}+{\rm F}},D]\bigr|
\le\operatorname{Tr}\rho\,
\|D\|\bigl[4k\mathcal L_{\rm B}+34k(N-1)\bigr].
}
\tag{7}
\]

For a multiplication operator, \(\|D\|\) on the right means its pointwise fermion norm; it commutes with \(\mathcal L_{\rm B}\).

## Constant-gap consequence and limit

Suppose a constant-gap orbit term has the exact form

\[
T_{\rm orb}=\frac{C_{{\rm B}+{\rm F}}-C_{\mathfrak h}^{{\rm B}+{\rm F}}}{2Ng^2},
\]

and \(D\) commutes with the residual generators in \(\mathfrak h\). Since it also commutes with the transverse bosonic action, fermionic residual invariance is sufficient. Equation (5) gives, for degree at most four,

\[
\|[T_{\rm orb},D]\|_\lambda
\le\frac{8\|\lambda\|_\infty+68(N-1)}{Ng^2}\,\|D\|.
\tag{8}
\]

For the two-fast norm \(\|D_2\|\le(\sqrt5/2)\Lambda_2N^2/g\), this becomes

\[
\boxed{
\frac{\|[T_{\rm orb},D_2]\|_\lambda}{N^2}
\le\frac{\sqrt5\,\Lambda_2}{g^3}
\left(4\frac{\|\lambda\|_\infty}{N}+34\frac{N-1}{N}\right).
}
\tag{9}
\]

Thus the mixed term can be combined with the pure fermion Casimir at the desired rank scale if the first moment of \(\mathcal L_{\rm B}/N\) is controlled. Equation (9) is a conditional constant-gap statement. A general nonconstant angular inverse metric is not replaced by a common gap in this note, and horizontal derivatives remain separate.

The existing kinetic moment does not automatically give a rank-uniform bound for this first orbital-weight moment. Dominance gives \(\mathcal L_{\rm B}^2\le C_{\rm B}\). Put \(\mathcal A^2=\|\sum_{r=2}^9X_r^2\|_{\rm op}\). The transverse inertia obeys

\[
\sum_{r=2}^9\|[X_r,Z]\|_{\rm HS}^2
\le4\mathcal A^2\|Z\|_{\rm HS}^2.
\]

Therefore, on wavefunctions supported where \(\mathcal A\le A_*\),

\[
\langle C_{\rm B}\rangle\le8NA_*^2\langle T_\perp\rangle,
\qquad
\frac{\langle\mathcal L_{\rm B}\rangle}{N}
\le\sqrt{8N}\,A_*\sqrt{\frac{\langle T_\perp\rangle}{N^2}}.
\tag{10}
\]

The first estimate is the pointwise bound on the first-order orbital vector fields, so no ordering term is omitted. The second is only a coarse consequence and still contains \(\sqrt N\). Retaining the first moment in (7) or (9) is strictly weaker than demanding a corresponding small full Casimir moment.

## Actual two-fast primitive at rank two

The following obstruction uses the actual primitive of [two-fast current dressing](two-fast-current-dressing.md), not a substitute bounded-degree operator.

At \(N=2\), use \(t_a=\sigma_a/\sqrt2\), write \(X_1=r\,n\cdot t\), with \(r>0\), and put \(g=\sqrt2r\). In a \(\Gamma^1\) eigenbasis define the standard \(SO(3)\) spin of one real Majorana flavor by

\[
J_{\alpha i}=-\frac i2\epsilon_{iab}\psi_{\alpha a}\psi_{\alpha b},
\qquad J_{\alpha}^2=\frac34,
\qquad
J_+=\sum_{\mu=1}^8J_\mu,\quad J_-=\sum_{\nu=1}^8J_\nu.
\]

The two sums use the positive and negative \(\Gamma^1\) flavors, respectively. The normalized color gauge generators are \(\sqrt2(J_++J_-)\).

The primitive reduces exactly to

\[
\boxed{
D_2(n)=-i f(r)\,n\cdot K,
\qquad K=J_+\times J_-,
\qquad f(r)=\frac{q(r)}{8g(r)^2}.
}
\tag{11}
\]

For example, the arithmetic singleton-center probe has \(q=g\). To obtain (11), choose \(n=e_3\). The slow generator has rectangle action \(T_0=\sqrt2\), and \(\zeta_\alpha=q\psi_{\alpha3}/\sqrt2\). The transfer quadrature is

\[
Q_{\mu\nu}+Q_{\mu\nu}^\dagger
=i(\psi_{\mu1}\psi_{\nu2}-\psi_{\mu2}\psi_{\nu1}).
\]

The Clifford relation gives

\[
(Q_{\mu\nu}+Q_{\mu\nu}^\dagger)
\psi_{\mu3}\psi_{\nu3}
=i(J_{\mu1}J_{\nu2}-J_{\mu2}J_{\nu1}).
\]

Substitution into the actual varying-gap formula for \(D_2\), followed by color covariance, proves (11). It is an anti-Hermitian Clifford polynomial of degree four.

Eight spin halves contain spin one, so choose an allowed \(j_+=j_-=1\) subspace of the full original fermion module. Let \(S\) be its total-spin singlet. On it,

\[
K_iS=-iJ_{+i}S,
\qquad
\langle S,K_iK_jS\rangle=\frac23\delta_{ij}.
\]

Set \(\kappa=\sqrt{2/3}\) and \(T_i=K_iS/\kappa\). These are an orthonormal Cartesian triplet, with

\[
\langle S,K_iT_j\rangle=\kappa\delta_{ij},
\qquad \langle T_j,K_iT_l\rangle=0.
\tag{12}
\]

The second identity follows from exchange parity between the two equal spins. This supplies an explicit nonzero matrix element of the actual primitive.

## Physical relative-angular sequence

Write \(X_2=t\sum_a m_at_a\), with \(t>0\) and \(|m|=1\), and let \(x=n\cdot m\). Choose a real smooth amplitude \(a(r,t,x)\), compactly supported in positive radial annuli and in \(1/4<x<3/4\). For the other seven matrices choose smooth compact radial invariant spectator factors. They are suppressed in the following notation; the amplitudes in integrals include these normalized spectator factors. Define

\[
\Psi_L=e^{iLx}a(r,t,x)(S+m_iT_i),\qquad L\in\mathbb R.
\tag{13}
\]

Its norm is independent of \(L\), since \(\|S+m_iT_i\|^2=2\). The scalar phase and amplitude are invariant under simultaneous color rotations. The triplet transforms oppositely to its coordinate coefficient in the wavefunction action, so

\[
(G^{(1)}+G^{\rm B}+G^{\rm F})\Psi_L=0.
\tag{14}
\]

Thus these are genuine physical singlet test functions in the full BFSS Hilbert space. They are not wavefunctions on a measure-zero central or commuting locus. Their total nine-matrix orbital representation contains only spin zero and spin one, matching the displayed fermion sectors, for every \(L\). Their transverse orbital angular frequency nevertheless grows with \(L\).

Multiply \(D_2\) by a smooth invariant radial cutoff equal to one on the support of (13). This gives a bounded globally admissible primitive multiplier. Since it depends only on \(X_1\),

\[
[T,D_2]=[T_1,D_2],\qquad T_1=-\frac1{2N}\Delta_{X_1},\quad N=2.
\]

The exact first-order commutator is

\[
[T_1,D_2]=-
\frac1{2N}(\Delta_{X_1}D_2)
-\frac1N(\nabla_{X_1}D_2)\cdot\nabla_{X_1}.
\tag{15}
\]

The phase derivative in (13) uses

\[
\nabla_{X_1}x=\frac{m-xn}{r},
\qquad
\sum_a(\partial_aD_2)(\partial_ax)
=-i\frac{f(r)}{r^2}(m-xn)\cdot K.
\]

Using (12) gives, before normalizing the common norm,

\[
\boxed{
\langle\Psi_L,[T,D_2]\Psi_L\rangle
=-\frac{2\kappa L}{N}
\int\frac{f(r)}{r^2}(1-x^2)|a|^2\,dX+O(1).
}
\tag{16}
\]

The bounded term is independent of \(L\). For \(q=g>0\), the integral is strictly positive. Consequently the kinetic commutator has unbounded expectation on normalized physical singlets although the cutoff primitive has fixed norm, fixed Clifford degree, and support in a fixed separated radial region. The transverse matrices may also be confined to a fixed operator-norm tube, with amplitude arbitrarily small compared with the longitudinal gap.

The kinetic energy of this sequence grows as \(cL^2+O(L)+O(1)\), with \(c>0\). This is compatible with an energy-dependent commutator estimate. It rules out removal of the orbital moment from a uniform operator estimate by the total Gauss constraint or bounded Clifford degree alone.

## Consequence for the actual remainder

In the distinguished-matrix spectral frame, the growing term in (16) sits in the mixed \(G^{\rm B}G^{\rm F}\) orbit commutator. The pure fermion Casimir term has the bounded bandwidth already proved, while the radial derivative has bounded expectation on (13). In a decomposition using the full nine-matrix mechanical connection, the same term is expressed through a physical relative angular derivative. Changing the decomposition cannot remove it from the full operator (15).

A six-Majorana matrix calculation checked the local Clifford reduction in (11) to \(1.2\times10^{-16}\). A separate spin-one matrix calculation checked the triplet normalization and the phase coefficient in (16) to \(4.5\times10^{-16}\). These checks concern the new finite algebra; the full-space physical sequence and its asymptotic expectation follow from the explicit formulas above.

For the actual Gibbs problem, the conditional estimate (7) identifies a precise remaining target: a first transverse orbital-weight moment, suitably weighted by the primitive and inverse gaps. The finite bound on the total bosonic representation does not supply it. Additional Gibbs information or a cancellation specific to the thermal current is needed. The physical sequence above is not a Gibbs state and does not disprove such a thermal estimate, the stationarity identities, or the original low-temperature proposition.
