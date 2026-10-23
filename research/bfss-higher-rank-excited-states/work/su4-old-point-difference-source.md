# SU(4) old point difference source

Date: 2026-10-23. Batch: 089. Status: the original finite \(H_3\) point part of the independent old/global difference has a compact physical neck current with every source weight below \(5/2\), already from critical outer weight minus one. In particular it reaches a weight strictly greater than two without removing a homogeneous outer wave. The argument uses the original child point and charge moments, not moments of modified-reference atoms. Homogeneous original-point branches at zero or imaginary outer speed vanish in the critical graph; open regular branches can survive the weaker reference-side selection on negative data. The continuous-child mismatch and the supplied old residual remain in the complete equation. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Independent complete-child field

Keep the actual unpenalized product and the old/global difference:

$$
L=H_3+T_y,\qquad
\Delta_N=u_0-\pi_N\alpha_c,\qquad
\Theta_N=\Delta_N+v_f+h_N.
\tag{1}
$$

The exact equation from [unpadded coherent transfer](su4-unpadded-coherent-transfer.md) is

$$
(L-z)\Theta_N
=C_3r_{\rm old}-E_NAr_a-E_NI_{\rm phys}r_s
-(LE_N-E_NH_4)u.
\tag{2}
$$

All massive and auxiliary corrections retain their original meaning. The source \(r_{\rm old}=A_3^{-1}\mathcal L_{3,y}t_{\rm old}\) is the full old pencil residual, including the proper–probe cross entries. The global residuals retain
\[
r_a=M_d^{-1}(\xi-j^\sharp f),\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
The complete nonlocal reference group has already been combined as
\(C_3r_{\rm old}-E_NAr_a\), by [coupled source Gram cancellation](su4-coupled-source-gram-cancellation.md). It is not separated again here.

The old response has its supplied outer mixed graph. On the original cut support the global coarse extraction has its critical outer graph, because the physical total radius and \(\langle y\rangle\) are comparable there. Therefore

$$
\Delta_N\in\mathcal V_{-1}^{y},\qquad
\|\Delta_N\|_{\mathcal V_{-1}^{y}}
\le C\bigl(
\|u_0\|_{\mathcal V_-^{\rm mix,y}}
+\|\alpha_c\|_{\mathcal V_{-1}^{\rm total}}
\bigr).
\tag{3}
$$

The cutoff \(\pi_N\) is kept inside the second term of (1). No regular weight \(-\sigma\) is assigned to the whole difference in (3).

## Original point projection

Fix the same complete finite physical point band as in [complete-band continuum localization](su3-complete-band-continuum-localization.md):

$$
P_M=\sum_{\substack{\lambda\in\sigma_{\rm p}(H_3)\\
0\le\lambda\le M+2b}}\Pi_\lambda,\qquad Q_M=1-P_M,
\qquad b>0.
\tag{4}
$$

The ground space is included if present, and every original point multiplicity in this band is retained. The range may be zero. This is the point projection of the original \(H_3\), not of \(h_3=H_3+C_3C_3^*\). Higher child energies remain in \(Q_M\).

Let \(\iota_M:\mathscr E_M\to\mathcal H_3\) be its isometric inclusion. The recorded physical point and complete child-charge moments are

$$
\|\rho_3^q\iota_M\|+
\|\rho_3^qS_{3,\alpha}\iota_M\|<\infty,
\qquad 0\le q<5/2.
\tag{5}
$$

These are the actual inputs (8)–(9) of [positive threshold resolvent](su4-positive-threshold-resolvent.md), also retained in [complete child signed partition current](complete-child-signed-partition-current.md), equation (22). They include inherited-threshold point vectors and ground vectors with their stated polynomial moments. No Schwartz estimate or higher ordinary child derivative is added.

The finite point band reduces the child Hamiltonian and each physical child charge. Since it commutes with \(T_y\), its actual extraction gives

$$
a_M(y)=\iota_M^*\Delta_N,\qquad
\|a_M\|_{H^1_{-1}(y;\mathscr E_M)}
\le C_M\|\Delta_N\|_{\mathcal V_{-1}^{y}}.
\tag{6}
$$

This requires only the unweighted child graph of the finite inclusion. Its exact order is
\[
a_M=\iota_M^*u_0-\iota_M^*\pi_N\alpha_c.
\]
The noncommuting factors \(\iota_M^*\) and \(\pi_N\) have not been exchanged.

## Literal difference current

Let \(\chi\) be one original homogeneous coarse-to-fine neck cutoff whose derivative support has

$$
\rho_3\asymp\langle y\rangle\asymp R,\qquad
|d\chi|\le CR^{-1},\qquad |d^2\chi|\le CR^{-2}.
\tag{7}
$$

Use its actual physical child variable and its original larger padding. The result concerns this comparable refinement current. A child-only padding or an outer angular current without the child-tail support in (7) remains in its separately specified principal or selected-range slot.

Let \(S^2=L\) be the complete product charge, with the actual graded child and spectator factors. The form current is
\[
[L,\chi]=S[S,\chi]+[S,\chi]S.
\]
The established finite-point tail bound, with its exact finite charge orbit, gives on (7)

$$
\boxed{
[L,\chi]\iota_M:
H^1_y(\mathscr E_M)\longrightarrow\mathcal V_L^*,
\qquad
\text{annular norm}\le C_{M,q}R^{-1-q},
\quad q<5/2.
}
\tag{8}
$$

This is the same linear finite-point current estimate as in the cited signed-current note, with the finite point factor in the input slot. It does not use the stronger quadratic projection-leakage estimate. The first charge-product term is paired against the complete form test; the second uses \(S_{3,\alpha}\iota_M a_M\) and the original outer derivative of \(a_M\). The support (7) supplies the child tail \(R^{-q}\), and \([S,\chi]\) supplies \(R^{-1}\). Thus the ordinary child derivative is never estimated separately.

Let \(J_{\rm o}\) be the unchanged outer physical embedding in the original left source slot, including the physical cutoff when present. Define the point part of the literal old/global difference current by

$$
\Phi_{M,\chi}=J_{\rm o}[L,\chi]P_M\Delta_N
=J_{\rm o}[L,\chi]\iota_Ma_M.
\tag{9}
$$

On (7), child, outer and physical total radii are comparable. The established outer embedding maps the complete product form dual into the physical form dual in that displayed slot. Equations (6)–(8) therefore give

$$
\boxed{
\|\Phi_{M,\chi}\|_{\mathcal Y_{4,q}}
\le C_{M,q}\|\Delta_N\|_{\mathcal V_{-1}^{y}},
\qquad 0\le q<5/2.
}
\tag{10}
$$

More generally an actual outer coefficient weight \(-s\) gives source weight \(1+q-s\). Formula (10) uses \(s=1\), so it applies to the whole critical difference rather than only a momentum-separated regular part.

The original momentum frame can be retained without moving a cap through the neck. Since \(P_M\) commutes with each genuine \(T_y\) cap, apply (8) to the exact decomposition \(a_M=\sum_j\kappa_j(\kappa_ja_M)\). The caps are bounded on the displayed outer \(H^1\) spaces. The current remains to their left, and their regular and critical weights are kept distinct. This yields the same worst-case bound (10) on the actual mixed range.

Every point summand remains in (9), even if its outer kinetic energy is zero or negative at the parent parameter. A fixed finite sum of original physical necks has the same bound, with the original frame and source incidence. No change of \(M_d\), source normalization, or projection of a source coordinate is made.

## Endpoint compactness

For every \(t<q<5/2\), the operator in (9) is compact from \(\mathcal V_{-1}^{y}\) to \(\mathcal Y_{4,t}\).

The exterior norm is \(O(R^{t-q})\), from (8) and the critical input weight. On a bounded region there are finitely many child vectors. Local \(H^1_y\) compactness handles the coefficient without its outer derivative in the first charge-product term. The term with \(\nabla_ya_M\) has bounded local Hilbert output, followed by the compact local Hilbert-to-physical-form-dual inclusion. The actual finite profiles, their original charge images and the padded outer embedding preserve these factorizations.

In particular one may choose

$$
\boxed{
2<t<q<5/2,\qquad
\Phi_{M,\chi}\in\mathcal Y_{4,t}
\quad\text{compactly from the critical difference graph}.
}
\tag{11}
$$

This is an actual endpoint source placement for the independent difference. It does not require \(a_M\), \(u_0\), or \(\Delta_N\) to have a positive outer moment.

For a bounded weakly convergent sequence of actual differences, (11) gives strong convergence of this point-current source in the displayed positive norm. It therefore admits the original same-side strict physical-reference propagation. The source also embeds in the weight-one space needed for a complete-product critical inverse after an admitted original extraction. This statement uses weight one explicitly; it does not replace it by \(\sigma<1\).

The weight greater than two in (11) is a source fact. Radiation-free division still requires the optical zero of the complete physical source \(\Phi=-\Omega f\), with all other currents and source rows present. No independent optical zero is assigned to \(\Phi_{M,\chi}\).

## Homogeneous original-point branch

The point component of a homogeneous unpenalized difference at real energy \(E\) obeys, for every actual child atom \(\lambda\),

$$
\bigl(T_y+\lambda-E\bigr)a_\lambda=0.
\tag{12}
$$

If \(\lambda>E\), a polynomially weighted distributional solution is zero: the Fourier multiplier \(|p_y|^2/2+\lambda-E\) has a smooth inverse preserving tempered distributions. If \(\lambda=E\), its Fourier transform is supported at \(p_y=0\), so it is a polynomial in \(y\). Every nonzero such polynomial fails \(L^2_{-1}(\mathbb R^9_y)\). Thus these zero-speed and closed original-point branches vanish in the critical graph.

If \(\lambda<E\), nonzero regular waves do lie in every \(H^1_{-\sigma}\), \(\sigma>1/2\). For example a smooth outer Herglotz density on the sphere \(|p_y|^2/2=E-\lambda\) gives the usual \(r^{-4}\) far-field size in dimension nine. Such a wave includes incoming and outgoing parts; the negative weighted graph alone does not select one.

The companion [old homogeneous selection defect](su4-old-homogeneous-selection-defect.md) makes the relevant distinction concrete. Conditional on a source-visible original child atom, it constructs actual nonreal old Schur families for the unchanged reference, retaining its modified-point block, whose full old residual tends to zero only in the supplied negative mixed norm while their physical old field tends to a nonzero regular homogeneous wave. The global field and both global residuals can be zero, and the exact old/global source matching identity still holds. This is not a claim that a new original atom exists.

For these surviving fields, (10)–(11) still apply. Hence failure to remove the homogeneous regular point wave does not prevent the required positive placement of its comparable-neck current. Strong positive-dual convergence of the complete old residual would instead give the selected original-product response and exclude a nonzero zero-source limit; the companion records that stronger domain explicitly.

## Remaining child component

The exact split of the difference current is

$$
J_{\rm o}[L,\chi]\Delta_N
=\Phi_{M,\chi}+J_{\rm o}[L,\chi]Q_M\Delta_N.
\tag{13}
$$

The projection stays to the right of the current. Neither \([P_M,\chi]\) nor a proper–probe cross term has been discarded. Equation (13) is a physical-field decomposition, not a diagonalization of the source pencil or its Gram.

The second term retains the complete continuous child and the untruncated higher-energy complement. The existing complete-band child-weighted resolvent estimate is not by itself a positive outer source estimate for that current, and the old residual in (2) has only its supplied mixed graph unless an additional placement is proved. The present argument does not replace this term by a finite point sum or by the complement of a modified-reference point space.

The completed advance is therefore the strict greater-than-two source placement and strong endpoint convergence of the original-point part of the independent old/global difference current. The continuous-child mismatch, its complete old-source forcing and its actual boundary selection remain the missing part of the whole transfer and of \(\Phi=-\Omega f\).
