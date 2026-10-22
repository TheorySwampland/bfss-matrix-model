# SU(4) two-pair coherent cap source

Date: 2026-10-23. Batch: 079. Status: the original two-pair outer caps commute exactly with its count normalization and metric neck isometry. An ordered common fine cap refinement preserves the complete source penalty and its cross Gram. The coherent metric-range source has zero direct spectator fast forcing, giving a complementary neck current of weight \(3/2\) even from critical input weight \(-1\). The original positive spectator penalty, radial core current and cut discrepancies remain explicit. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original count and cap

Use the complete two-pair source from [principal complement](su4-two-pair-principal-complement.md):

$$
K_{22}=H_2^{(1)}+H_2^{(2)}+T_y,\qquad
N=P_1+P_2,\qquad
\mathscr R=\operatorname{Ran}(P_1+P_2-P_1P_2),
$$

$$
C_0=\sqrt\gamma N^{1/2},\qquad
S=N^{-1/2}[\iota\otimes1,\ 1\otimes\iota],
\qquad
R_1(z)=(K_{22}+\gamma N-z)^{-1}\big|_{\mathscr R}.
\tag{1}
$$

The full spectator and the double-positive coefficient \(2\gamma\) are unchanged. In a neck where the first pair survives, use the actual normalized spectator section

$$
V=\iota\otimes J\otimes1_y,\qquad
G=V^*N^{-1}V=1-\tfrac12V^*P_2V,\qquad
W=N^{-1/2}VG^{-1/2}.
\tag{2}
$$

The construction in [complete two-pair source transition](su4-complete-two-pair-source-transition.md) gives \(W^*W=1\), \(1/2\le G\le1\), and

$$
\boxed{C_0W=\sqrt\gamma\,VG^{-1/2}.}
\tag{3}
$$

Every normalization in (1)–(2) acts only in the child or retained-source variables and keeps the identity on \(y\). Hence for either original smooth cap \(\kappa_j(T_y)\),

$$
\boxed{
[\kappa_j(T_y),N]=[\kappa_j(T_y),G]=0,\qquad
\kappa_j(T_y)W=W\kappa_j(T_y),\qquad
\kappa_j(T_y)S=S\kappa_j(T_y).
}
\tag{4}
$$

The same cap commutes with \(R_1\). No modified-child spectral truncation is used.

For an actual subdivided source slot \(T=P_\vee\eta W\), the commutator is instead exactly

$$
\kappa_j(T_y)T-T\kappa_j(T_y)
=P_\vee[\kappa_j(T_y),\eta]W.
\tag{5}
$$

The original multiplier remains. The convolution estimate in [mixed deep-product selection](su4-mixed-deep-product-selection.md), equation (15), gives one spatial weight for this scalar commutator in its actual slot. The normalization creates no additional term. Equation (4) does not commute a momentum cap through the physical outer embedding \(I_{22}\); that embedding and its cuts stay leftmost.

## Ordered fine refinement

On an admitted common \(211\) coefficient retain the exact Jacobi transport of every coarse outer momentum. Let \(K_\alpha\) be a finite real smooth joint Fourier frame formed from those transported momenta, with

$$
\sum_\alpha K_\alpha^2=1.
\tag{6}
$$

The whole retained SU(2) child is left untouched. Each cap is bounded on every fixed polynomial total-weight space and its free first graph: an orthogonal Jacobi change preserves the total center radius, and the nonconstant cap kernel decreases rapidly along its translated momentum direction. The caps commute with one another and with the original \(T_y\) cap on this common fine space.

For a literal source column \(B_{\mathrm{act}}\), after its admitted fine source coordinate operation and padded zero extension, use

$$
B_{\mathrm{act}}
\longmapsto
\{B_{\mathrm{act}}K_\alpha\}_\alpha.
\tag{7}
$$

This is an exact source coisometry:
\[
\sum_\alpha B_{\mathrm{act}}K_\alpha^2B_{\mathrm{act}}^*
=B_{\mathrm{act}}B_{\mathrm{act}}^*.
\]
Every other source row and every return cross entry is retained.

For example, if the original neck column is literally
\[
B_{\mathrm{act}}=I_{22}C_0W\vartheta+E_{\mathrm{cut}},
\]
then (7) acts on the whole sum. It retains \(E_{\mathrm{cut}}K_\alpha\) and all linear cross terms. The original \(\vartheta\) stays before the cap in the operator product. It vanishes near the fixed inner source boundary, so this ordered composition has the original padded physical graph realization.

Let \(Q_{\mathrm{cap}}=(K_\alpha)_\alpha\) be the row coisometry from the direct sum of fine coefficient copies to one fine coefficient space, so \(Q_{\mathrm{cap}}Q_{\mathrm{cap}}^*=1\). The enlarged return is exactly
\[
(1-Q_{\mathrm{cap}}^*Q_{\mathrm{cap}})
+Q_{\mathrm{cap}}^*
(1-B_{\mathrm{act}}^*G_AB_{\mathrm{act}})
Q_{\mathrm{cap}},
\]
with its transformed cross entries to the other rows. The kernel of \(Q_{\mathrm{cap}}\) has identity return. Formula (7) does not provide independent inverses for the cap copies.

The refinement is bounded on the original two-pair mixed source space: apply the cap bounds separately to its critical \(T_y\)-low component and regular \(T_y\)-high component, using their exact commutation, and reconstruct by (6). The original two weight assignments are preserved. A stronger common weight on a joint sector requires its actual fine product estimate.

A rotated cap cannot simply be pushed through \(J\). Its symbol contains \(a p_x+b p_y\), and differentiating the actual section produces \(D_xJ\). It is not a function of the complete spectator Hamiltonian \(H_2\). The ordered construction avoids either replacement.

## Coherent massive response

Fix a complete first-child eigenspace of energy \(e\), retaining its full multiplicity. The finite band is handled with its finite energy matrix. For a critical fine coefficient \(v\in X_{-1}\), including any ordered factor \(\vartheta K_\alpha\), put

$$
u=R_1(z)C_0Wv.
\tag{8}
$$

The reference is massive on \(\mathscr R\), since \(\gamma>M\). Its existing weighted massive form calculus and the exact weighted source maps give

$$
\|u\|_{\mathcal D_{-1}}\le C\|v\|_{X_{-1}}.
\tag{9}
$$

The complete spectator and \(T_y\) remain in the graph. This is an ordinary massive reference response, not a free selected inverse on generic negative-weight point forcing.

By (3), its exact equation on the first eigenspace is

$$
\boxed{
(e+H_2+T_y+\gamma+\gamma P_2-z)u
=\sqrt\gamma\,J G^{-1/2}v.
}
\tag{10}
$$

The second positive-leaf term \(\gamma P_2u\) remains. It accounts for the double penalty when both children are in the matching band.

## Zero direct fast forcing

Use the actual global SU(2) exterior of [zero resolvent](su2-zero-resolvent.md), with its full projection \(P_{\mathrm f}=JJ^*\), \(Q_{\mathrm f}=1-P_{\mathrm f}\), and one complementary inverse. Its only artificial boundary is a fixed compact child radial boundary; the entire region outside the fast tube belongs to \(Q_{\mathrm f}\).

Let \(\chi(r)\) vanish near that boundary and equal one on the distant current neck. It commutes with \(P_{\mathrm f}\). Put

$$
a=J^*\chi u,\qquad
g=Q_{\mathrm f}\chi u,\qquad
R_{Q,\gamma}(z)=(L_Q+e+\gamma+T_y-z)^{-1},
\tag{11}
$$

and let \(M=Q_{\mathrm f}H_2J\) be the original Hamiltonian off-diagonal form map. The right side of (10) has no direct fast part:
\[
Q_{\mathrm f}\chi JG^{-1/2}v=0.
\]
Its fast equation is exactly

$$
\boxed{
g=-R_{Q,\gamma}Ma
-\gamma R_{Q,\gamma}Q_{\mathrm f}\chi P_2u
+R_{Q,\gamma}Q_{\mathrm f}[e+H_2+T_y,\chi]u.
}
\tag{12}
$$

Neither \(P_2\) nor the core cutoff is moved through another factor.

The first term has the actual rank-two dressing estimate

$$
R_{Q,\gamma}M:
\mathcal V_{b;0}^{\mathrm{fine}}
\longrightarrow
\mathcal H_{b;3/2}\cap\mathcal D_{b;1}.
\tag{13}
$$

The two-weight notation means \(\varrho^b r^p\), where
\(\varrho=(r_{\mathrm{ext}}^2+|y|^2)^{1/2}\) is equivalent to the physical total radius and commutes with the fast projection. Equation (13) is the Hilbert \(3/2\) and form-one estimate of the actual SU(2) Schur construction. Scalar conjugation retains the complete outer \(T_y\) form. The extra fixed \(\gamma+e\) improves the fast lower bound. No \(3/2\) gain in the charge graph is claimed.

The other terms in (12) have every prescribed output weight on a comparable neck. The complete positive band \(P_2\) has all required child moments. Its extraction from (9) is bounded in outer weight \(-1\), using those point-vector moments, not a moment of \(u\). Thus \(\chi P_2u\) has arbitrary child weight with that outer weight retained. The gapped inverse preserves these weights, which become total weights where \(r\gtrsim\langle y\rangle\). The fixed child-core current uses its compact child support and the form-dual inverse. Both sources remain in (12).

For a padded comparable output \(\eta\), equation (9) also gives \(a\in\mathcal V_{-1;0}^{\mathrm{fine}}\). Hence

$$
\boxed{
\eta g\in\mathcal H_{1/2}\cap\mathcal D_0,\qquad
\|\eta g\|_{\mathcal H_{1/2}}
+\|\eta g\|_{\mathcal D_0}
\le C\|v\|_{X_{-1}}.
}
\tag{14}
$$

The original oblique complement may also be retained. If
\[
Q_d=1-(J-R_QM)J^*
\]
uses the admitted unshifted complementary inverse, then
\[
Q_d\chi u=g+R_QMa.
\]
The second term obeys (13), so (14) holds for \(\eta Q_d\chi u\), with the actual radial companion retained. This is a full spectator fast complement; no gap is assigned to a finite child eigenspace complement.

## Actual scalar current placement

Let \(c\) be the original scalar-radius neck cutoff in the admitted common-center placement, with \(\eta=1\) near its derivatives. The special SU(2) estimate is equation (18) of [complete two-pair source transition](su4-complete-two-pair-source-transition.md):

$$
[e+H_2+T_y,c]:
\mathcal H_b\longrightarrow\mathcal Y_{b+1}.
\tag{15}
$$

Its use requires the original normal contact. In the fixed spectator tube,
\[
|\nabla_{\mathrm{slow}}c|\le C\varrho^{-1},
\qquad
|\nabla_Zc|\le C|Z|\varrho^{-2}.
\]
The physical scalar Schrödinger commutator puts its ordinary derivative on the form test. The actual SU(2) form controls the test's radial and horizontal derivatives. A raw fast derivative can cost \(r^{1/2}\), paid by the extra normal coefficient. Outside the fixed tube the physical form controls the full kinetic term. A derivative in the fixed positive first child can instead act on its actual weighted Sobolev point vector.

Thus (15) does not estimate \([Q,c]Qg\) separately and does not use a \(3/2\) charge-graph gain. The scalar potential cancellation and quadratic normal contact are essential. An original gate or cutoff without these coefficient bounds keeps its separate established placement; it is not covered by a generic charge product rule.

Equations (14)–(15) now prove

$$
\boxed{
[e+H_2+T_y,c]\,\eta Q_d\chi
R_1(z)C_0W:
X_{-1}\longrightarrow\mathcal Y_{3/2}.
}
\tag{16}
$$

The same holds with \(g\) in place of \(Q_d\chi u\). For every \(1<t<3/2\), the map into \(\mathcal Y_t\) is compact. Its exterior error is \(O(R^{t-3/2})\). On a fixed total-radius set the actual inverse supplies the local physical form graph, followed by a first-order current and the compact inclusion of local \(L^2\) into the form dual.

The physical outer embedding is applied in its original left form-dual slot and preserves this compact positive source placement. Thus (16) is compatible with the critical part of the mixed selected product construction, using its established strong boundary theorem on an actual compact source.

## Cut and full metric

The estimate concerns the coherent metric-range part. The literal slot \(C_0P_\vee\eta W\) differs from \(C_0W\eta_{\mathrm f}\) by its original scalar-radius and finite-point discrepancy. The transition note gives its two-power Hilbert placement; broken-positive metric corrections have arbitrary neck weights.

On critical input, this additional Hilbert source has weight one. Its direct fast inverse response gains another child Hilbert weight on the comparable output, and (15) gives its scalar current weight at least three. The original core companions have the separated response used in (12). These terms and their cross products remain in the physical source. An independently present geometric embedding mismatch keeps its previously proved placement and coherent derivative cancellation; (16) does not improve it by changing its name.

Every cap refinement (7) acts on the whole original column, including the discrepancies. The full source metric \(M_d=1+d^*R_{\mathrm f}d\), its inverse and all cross-face entries therefore remain unchanged. The identity-plus-compact metric result of the principal-complement note remains applicable; no diagonal metric is substituted.

The improvement is specific: the critical two-pair coherent source lacks the generic direct fast forcing responsible for the weight-one current in the earlier Hilbert-source estimate. Its exact cancellation yields (16), while the complete spectator continuum, ground branch and double-positive sector stay in the principal equation. Rotated Jacobi caps remain ordered operators on the common fine coefficient, with their joint sectors and incidence retained in the selected network.
