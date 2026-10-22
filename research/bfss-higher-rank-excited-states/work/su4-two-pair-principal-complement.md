# SU(4) two-pair principal complement

Date: 2026-10-22. Batch: 077. Status: an exact source-count decomposition for the complete two-pair model and a new admissible source estimate for its propagated complementary neck current on \(X_{-s}\), \(1/2<s<1\). The full spectator equation is used before any point or continuous spectral restriction. The original physical cuts, frame copies, double penalty and global fast source metric remain present. No complete selected interface inverse is asserted. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Complete count sector

Keep the unchanged matching band \(P_+=\pi_2^+\), its complete inclusion \(\iota\), and \(\gamma>M\). On the complete product define

$$
K_{22}=H_2^{(1)}+H_2^{(2)}+T_y,\qquad
P_1=P_+\otimes1,\qquad P_2=1\otimes P_+,
$$

$$
N=P_1+P_2,\qquad
P_\vee=P_1+P_2-P_1P_2,\qquad
\mathscr R=P_\vee\mathscr H_{22}.
\tag{1}
$$

The fixed source coisometry of [complete two-pair source transition](su4-complete-two-pair-source-transition.md) is

$$
S=N^{-1/2}[\iota\otimes1,\ 1\otimes\iota],
\qquad SS^*=1_{\mathscr R}.
\tag{2}
$$

Thus the actual physical row is exactly
\[
\sqrt\gamma I_{22}[\iota\otimes1,\ 1\otimes\iota]
=A_{22}S,\qquad
A_{22}=I_{22}C_0,\qquad C_0=\sqrt\gamma N^{1/2}.
\]
The only removed coordinate is the fixed antisymmetric duplicate of the double-positive band. Its return is identity. Every original factor in \(I_{22}\) stays in its original order.

The projections

$$
R_{10}=P_1(1-P_2),\qquad
R_{01}=(1-P_1)P_2,\qquad
R_{11}=P_1P_2
\tag{3}
$$

give an orthogonal decomposition of \(\mathscr R\) and reduce \(K_{22},N,C_0\). The complete product reference and return are

$$
R_1(z)=(K_{22}+\gamma N-z)^{-1}\big|_{\mathscr R},
\qquad
M_{22}(z)=1-C_0R_1(z)C_0.
\tag{4}
$$

Their exact restrictions are

$$
M_{22}\big|_{R_{\alpha}}
=(K_\alpha-z)(K_\alpha+n_\alpha\gamma-z)^{-1},
\qquad
n_{10}=n_{01}=1,\quad n_{11}=2.
\tag{5}
$$

These are reducing-source identities for the complete product. They do not diagonalize the cut physical Gram
\[
C_0I_{22}^*I_{22}C_0
\]
or the physical return \(1-C_0I_{22}^*G_AI_{22}C_0\). Those retain every cross entry.

In a singleton sector the other child is still the complete \((1-P_+)\mathscr H_2\). One may further split off its actual ground space; the remaining reducing subspace contains the whole continuous spectrum and any positive atoms outside the matching band. Such atoms are not discarded by appealing to the parent energy. A closed-channel estimate requires its actual spectral separation and source placement.

Consequently the principal inventory includes:

* A positive leaf with a ground spectator, with free outer operator \(e+T_y\).
* A positive leaf with the complete remaining spectator, with operator \(e+H_{2,\mathrm{rem}}+T_y\).
* The double-positive band, with free outer operators \(e_i+e_j+T_y\) and the actual penalty \(2\gamma\).

The second item is a genuine infinite-dimensional principal block. The new finite-probe map of [positive probe Hölder closure](su4-positive-probe-holder-closure.md) does not turn identity forcing in this spectator into a finite probe. The physical equal-block exchange permutes the first two count sectors and preserves the double sector; the original graded restriction is retained.

## Opposite neck factor

Let \(W_1,W_2\) be the actual source isometries of the two-pair transition note, for the two possible breaking spectators. Their exact construction gives
\[
P_1W_1=W_1,\qquad P_2W_2=W_2.
\]
For the complete product return, therefore,

$$
\boxed{
W_1^\sharp M_{22}(z)W_2
=(R_{11}W_1)^\sharp
M_{11}(z)(R_{11}W_2).
}
\tag{6}
$$

There is no separate continuum-to-continuum block hidden in this product cross entry. The double-positive response is retained in \(M_{11}\).

Each \(R_{11}W_j\) has the actual rapidly decreasing breaking-child kernels proved by the finite-matrix normalization in the transition note. After the corresponding comparable-neck multipliers are placed at the input and output, (6) has arbitrary prescribed total-radius gain. This statement uses the massive denominator in (5), not a selected free inverse on negatively weighted forcing.

The literal subdivided column remains \(A_{22}P_\vee\eta W_j\). Moving \(\eta\) to a fine coordinate creates its original lift discrepancy, which is retained. Likewise (6) does not replace a physical propagation block \(A_{22,1}^*G_AA_{22,2}\) by zero. The [binary cross extraction](su4-binary-cross-extraction.md) gives zero or a rapid recut error for the supported \(31\)-\(22\) extraction; it explicitly does not assert that statement for propagation through \(G_A\).

## Full spectator fast equation

Fix one whole first-child eigenspace \(E_e\subset\operatorname{Ran}P_+\), keeping all its multiplicity, and work on

$$
K_e=e+H_2+T_y.
\tag{7}
$$

Here \(H_2\) is the full second child. No point or continuous projection is applied to it.

Use the actual global SU(2) exterior of [zero resolvent](su2-zero-resolvent.md), equations (2)–(3), and [Schur resolvent map](su2-schur-resolvent-map.md). Its scalar embedding \(J\) includes the exact density, phase, compact fast profile and Weyl identification. Set

$$
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f}.
\tag{8}
$$

This is the full fast projection. The complementary space includes the entire physical region outside the tube. Its only artificial boundary is a fixed compact child radial boundary; there is no transverse tube-boundary source.

Let \(L_Q\) be the actual complementary form compression of \(H_2\), and let \(M\) be its off-diagonal Hamiltonian form map from the retained coefficient space. Define

$$
R_Q^e(z)=(L_Q+e+T_y-z)^{-1},
\qquad
J_d(z)=J-R_Q^e(z)M,
\qquad
Q_d(z)=1-J_d(z)J^*.
\tag{9}
$$

The full \(T_y\) stays inside the inverse and the graph. For the bounded parent energy window, one exterior enlargement gives
\[
L_Q+e+T_y-\operatorname{Re}z\ge c r+T_y
\]
in forms, where \(r\) is the smooth exterior child radius.

The exact off-diagonal block equation proves

$$
\boxed{
Q_d=Q_{\mathrm f}+R_Q^eMJ^*
=R_Q^eQ_{\mathrm f}(K_e-z).
}
\tag{10}
$$

The last equality is a form identity on the exterior graph. In this SU(2) spectator problem \(Q_d\) takes values in the genuine full fast complement. This is different from the finite-leaf complement in a complete \(31\) child, which retains other slow child states.

Let \(\chi(r)\) vanish near the fixed inner boundary and equal one beyond a larger fixed child radius. It commutes with \(P_{\mathrm f}\). For any admitted product graph field \(u\) satisfying
\[
(K_e-z)u=f,
\]
equation (10) gives the exact sourced identity

$$
\boxed{
Q_d\chi u
=R_Q^eQ_{\mathrm f}\chi f
+R_Q^eQ_{\mathrm f}[K_e,\chi]u.
}
\tag{11}
$$

The second term is the original fixed child-core current. It is not erased and is not made finite dimensional in the parent.

## Actual source slot

Equation (11) does not apply a selected inverse of \(K_e-z\) to an arbitrary negative-weight forcing. It is an identity for a field already in the admitted graph.

There is an especially concrete source slot in the complete two-pair return. On \(\mathscr R\), the reference in (4) is genuinely massive because \(\gamma>M\). The existing massive weighted form calculus gives
\[
R_1(z)C_0:X_b\longrightarrow\mathcal D_b^{22}
\]
for every fixed admitted weight \(b\). These bounds retain the entire spectator form graph and the finite matching-band point projections.

For \(\xi\in X_b\), put

$$
u=R_1(z)C_0\xi.
\tag{12}
$$

Its original product equation is exactly

$$
(K_{22}-z)u=C_0M_{22}(z)\xi.
\tag{13}
$$

Thus on the first eigenspace in (7), the Hilbert source in (11) is literally
\[
f=P_e^{(1)}C_0M_{22}(z)\xi.
\]
Equivalently, the same estimate applies to a principal field whose equation has the actual source \(C_0\zeta\), with \(\zeta\in X_b\). The count factor in \(C_0\) is unchanged. One may not replace (13) by a different point-source equation or omit its double-positive part.

An additional already admitted regular form-dual source may be kept in \(f\). Its contribution uses the form-dual version of the gapped inverse and remains separate from the Hilbert-source estimate below.

## Comparable output estimate

Use the adapted total product radius
\[
\varrho=(r_{\mathrm{ext}}^2+|y|^2)^{1/2}
\asymp\langle X_2,y\rangle.
\]
It defines equivalent total weighted spaces and, unlike an arbitrary fast-dependent radial representative, commutes with the exterior fast projection.
Let \(\eta\) be the actual padded neck output cutoff, supported where \(r\ge\delta\langle y\rangle\), so \(\varrho\asymp r\) there. In the physical coarse neck it also has the prescribed upper relative bound. Take the parent radius large enough that \(\chi=1\) near the support of \(\eta\).

The genuine fast gap and scalar conjugation by \(r^p\varrho^b\) give

$$
\boxed{
\eta R_Q^eQ_{\mathrm f}\chi:
L_b^2\longrightarrow
L_{b+1}^2\cap\mathcal D_{b+1/2}.
}
\tag{14}
$$

All weights in (14) are total weights. Here is the weight payment. The logarithmic derivatives of the scalar weights are bounded by \(C/r\), they preserve the full fast projection, and their form errors are absorbed by the \(cr\) gap after the fixed exterior enlargement. The standard weighted form inverse gives a half child weight at each Hilbert endpoint. Applying the same estimate with an extra half child weight gives \(rR_Q^e:L_b^2\to L_b^2\) and \(r^{1/2}R_Q^e:L_b^2\to\mathcal D_b\). The cutoff \(\eta\) then converts those child weights into total weights. The nonnegative outer kinetic term is retained throughout; no restriction on its momentum is needed.

The core-current term in (11) has the stronger estimate

$$
\boxed{
\eta R_Q^eQ_{\mathrm f}[K_e,\chi]:
\mathcal D_b\longrightarrow\mathcal D_{b+N}
\cap L_{b+N}^2
}
\tag{15}
$$

for each fixed finite \(N\). Indeed \([K_e,\chi]\) is supported in a fixed full child annulus, commutes with the spectator identity, and maps the product graph into its form dual. Apply the same weighted inverse with an arbitrarily large fixed child weight: that weight is bounded on the source annulus. On the neck output \(r\asymp\varrho\), it becomes the asserted total gain. This is a separated response of the one actual fast inverse, not a support assumption about a propagated complete-child resolvent.

Combining (11), (14), and (15), for \(b=-s\), gives

$$
\|\eta Q_d\chi u\|_{L^2_{1-s}}
\le C\|f\|_{L^2_{-s}}
+C_N\|u\|_{\mathcal D_{-s}},
\qquad \frac12<s<1,
\tag{16}
$$

where the term involving \(u\) has every prescribed larger output weight. The formula keeps the core term even when it is subsequently estimated.

## Propagated conic current

Let \(c\) be the actual gauge-invariant conic cutoff on this neck, with \(\eta=1\) near the support of its derivatives. Use its same common-center placement; its original radius-lift discrepancy stays as the already identified order-two source amplitude.

The form-dual current estimate (18) of [complete two-pair source transition](su4-complete-two-pair-source-transition.md) is

$$
[K_e,c]:L_a^2\longrightarrow\mathcal Y_{a+1}.
\tag{17}
$$

It uses the actual scalar derivative bounds: slow derivatives are \(O(\varrho^{-1})\), and in the fixed fast tube the normal derivative is \(O(|Z|\varrho^{-2})\). Moving the derivative onto the physical form test is essential. Horizontal and radial kinetic terms are controlled by that form; the weaker \(r^{1/2}\) cost of a raw fast derivative is still paid by the extra normal coefficient. Outside the tube the physical form controls the full kinetic energy.

Consequently (11)–(17) give the new source estimate

$$
\boxed{
[K_e,c]\,\eta Q_d\chi u
\in\mathcal Y_{2-s},
\qquad
\|[K_e,c]\eta Q_d\chi u\|_{\mathcal Y_{2-s}}
\le C\bigl(\|f\|_{L^2_{-s}}+\|u\|_{\mathcal D_{-s}}\bigr).
}
\tag{18}
$$

The fixed core-current contribution has a stronger weight. No derivative of \(Q_du\) is estimated by its Hilbert norm.

For the actual response (12), the right side of (18) is bounded by \(C\|\xi\|_{X_{-s}}\). Thus its conic complementary current is an admissible regular-reference source with weight \(2-s>1\).

More precisely, for

$$
\frac12<t<\min\{s,\,2-s\},
\tag{19}
$$

this source map is compact from \(X_{-s}\) to \(\mathcal Y_t\). Its tail has norm \(O(R^{t-(2-s)})\). On a fixed total-radius region the gapped inverse supplies the local physical form graph, the current is first order there, and the compact local inclusion of \(L^2\) into the form dual proves compactness. The same argument applies to the core term. Reflection retains the transposed form map on its natural dual spaces.

The physical outer embedding and its output cutoff may be applied in their actual left slot, using their proved weighted form-dual map. The resulting parent source is still compact into the corresponding \(\mathcal Y_t(H_4)\). This does not move a cutoff through \(R_Q^e\) or through the complete spectator response.

## Original metric and discrepancy

The neck isometry in (6) is the exact metric isometry
\[
W=N^{-1/2}VG^{-1/2},\qquad
G=1-\tfrac12V^*P_2V,\qquad \tfrac12\le G\le1.
\]
Its complementary source differs from the genuine spectator fast column by the explicit broken-positive kernels in equation (12) of the transition note. Those kernels have every prescribed total gain on this neck. Accordingly they preserve (18), while the original scalar amplitude and cut companions remain in their stated source slots.

The original geometrical extraction errors have the admitted \(3/2\) form-dual source gain, and the scalar amplitudes have the stated two-power Hilbert gain. On the present coordinate weight these give
\[
X_{-s}\longrightarrow\mathcal Y_{3/2-s},
\qquad
X_{-s}\longrightarrow L^2_{2-s},
\]
respectively, in their already proved placements. Since \(s<1\), the first output weight is strictly above \(1/2\). With a slightly weaker target weight both are compact regular sources by the existing tail estimate and local Rellich argument. This spends the strict improvement from the old endpoint \(-1\); it does not assign a stronger rate to an original error.

There is also no new noncompact block hidden solely in the global fast source metric. Keep exactly the complete \(d\), \(R_{\mathrm f}\), and \(R_Q^A\) of [coherent regular response](su4-coherent-regular-response.md):

$$
M_d=1+d^*R_{\mathrm f}d,\qquad
M_d^{-1}=1-d^*R_Q^Ad.
\tag{20}
$$

Their already proved Hilbert gain gives, for every fixed admitted \(b\),
\[
d^*R_{\mathrm f}d,\ d^*R_Q^Ad:X_b\longrightarrow X_{b+1}.
\]
Both are in fact compact on \(X_b\). To see this without discarding a cross entry, insert the same full physical radial cutoff \(\beta_R\) on both sides of the inverse. The one-weight gain and its reflected weighted bound make the difference from
\[
d^*\beta_RR_Q^A\beta_Rd
\]
have norm \(O(R^{-1})\) on \(X_b\); the proof for \(R_{\mathrm f}\) is identical. The doubly localized inverse is compact by its local form regularity and physical Rellich. The actual weighted source maps \(d,d^*\) are bounded, so the displayed sandwich is compact.

Thus \(M_d\) and \(M_d^{-1}\) are the original boundedly invertible identity-plus-compact maps on \(X_{-s}\), with their full frame and cross-face matrices retained. Their weighted inverse identities follow by continuity from the nonreal graph core. This conclusion concerns the gapped metric, not the slow physical propagation \(A^*G_AA\).

## Principal system that remains

The complete \(22\) singleton continuum in (5) remains principal. Its ground branch and all accessible positive point pairs also remain principal coordinates with their exact source factors. The new [low-child product form estimate](su2-low-child-product-charge-form.md) is available for sources that actually enter its displayed positive weighted form-dual space; identity forcing in the singleton source is not assigned that property.

The forced-complement identity (11) and estimate (18) show that this full spectator does not create an additional uncontrolled complementary neck current when its actual Hilbert source and weighted graph response are retained. Its common fast-vacuum component still participates in the original coherent fine assembly. The finite network must keep the differentiated incidence, original frame matrix and every remaining Schur cross entry. Equations (5)–(6) do not replace that network by independent pair inverses.

The remaining analytic obligation is a selected realization of that complete coupled principal, including the full diagonal spectator block, the free point and ground coordinates, and their actual coherent transitions. No selected inverse on arbitrary negative-weight point forcing, no consequence of total-energy nonthresholdness for a child, and no physical kernel-to-\(L^2\) conclusion is used in this note.
