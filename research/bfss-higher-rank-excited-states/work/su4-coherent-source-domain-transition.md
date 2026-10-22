# SU(4) coherent source domain transition

Date: 2026-10-23. Batch: 080. Status: a bounded literal coarse extraction into the common weak fine source domain, its exact positive-dual injection and selected coarse comparison, and an actual dressed-column obstruction to replacing that domain by the strong intersection. The obstruction retains the original source Gram and comparison kinetic identity. The unit [ENTRY](../ENTRY.md) was read fully for this batch.

The accepted [Jacobi mixed interface](su4-jacobi-mixed-momentum-interface.md) supplies the eight-cell frames and their weighted bounds. Those results are not rederived. The new issue is the action of the original \(C_3\) and actual dressed finite-band section on those domains. The inputs are [mixed deep-product selection](su4-mixed-deep-product-selection.md), [whole-band frame extraction](su4-whole-band-frame-extraction.md), [whole fine-leaf extension](su4-whole-fine-leaf-extension.md), and [original opening penalty comparison](su3-inverse-probe-opening-moment.md). No independent review or previous certificate is rerun.

## Original space

Fix the actual complete coarse product and unchanged source:
\[
H_0=H_3+T_y,\qquad C=C_3\otimes1_y,\qquad h_3=H_3+C_3C_3^*.
\tag{1}
\]
All proper rows, frame copies and the finite child probe remain in \(C_3\). The probe still has an infinite-dimensional outer factor. Let \(J\) include the unchanged complete selected modified-child point spaces and genuine ground space.

Write \(\mathfrak V_j^-\) for the accepted outer mixed physical form graph, \(\mathfrak Y_j^+\) for its exact dual, and \(\mathscr X_j^\pm\) for the original mixed source spaces. The own-outer low cap has negative weight \(-1\); the high cap has negative weight \(-s\), \(1/2<s<1\). The same cap acts on every coordinate of that coarse fiber. Positive norms are the exact quotient duals. The accepted actual maps are

$$
C^*:\mathfrak V_j^-\to\mathscr X_j^-,
\qquad C:\mathscr X_j^+\to\mathfrak Y_j^+,
\qquad R_0^\pm(z):=(H_0-z)^{-1}_\pm:
\mathfrak Y_j^+\to\mathfrak V_j^-.
\tag{2}
$$

These include the complete child charge and outer derivative. Their boundary convention is the selected strong limit.

Let \(P_j\) select an original proper source block corresponding to the specified \(211\) refinement, keeping its complete matching band and actual source copies. Let \(\mathcal U_j\) be its intrinsic Jacobi coordinate identification with the common fine centers. This is not a normalization of the original source Gram. All unselected original coordinates remain present.

On that fine source block use \(\rho=\langle x,y\rangle\) and the accepted eight caps \(k_\epsilon\). The common weak source Hilbert norm and its exact dual are

$$
\begin{aligned}
\|f\|_{\mathscr F_{\mathrm w}^-}^2
&=\sum_{\epsilon\ne111}\|k_\epsilon f\|_{L^2_{-1}}^2
+\|k_{111}f\|_{L^2_{-s}}^2,\\
\|g\|_{\mathscr F_{\mathrm w}^+}^2
&=\inf_{g=\sum_\epsilon k_\epsilon g_\epsilon}
\left(\sum_{\epsilon\ne111}\|g_\epsilon\|_{L^2_1}^2
+\|g_{111}\|_{L^2_s}^2\right).
\end{aligned}
\tag{3}
$$

The underlying source is the synthesized \(g\). The overlapping frame is not replaced by eight independent coordinates without its range relations.

## Literal weak pullback

The weak common norm is bounded by each individual tree's source mixed norm, and \(\mathcal U_j\) transports that tree's labelled outer cap exactly. Hence
\[
S_j=\mathcal U_jP_j:\mathscr X_j^-\to\mathscr F_{\mathrm w}^-
\]
is bounded. Combining this fact with (2) proves the literal extraction

$$
\boxed{\mathcal E_j:=S_jC^*:
\mathfrak V_j^-\longrightarrow\mathscr F_{\mathrm w}^-.}
\tag{4}
$$

First apply the original complete \(C^*\), then select and identify its proper output. The joint caps occur in the norm of that fine output. No inner Fourier cap acts on a general full \(H_3\) vector or on a finite probe coordinate.

Taking the actual adjoint under the original Hilbert pivots gives

$$
\boxed{
S_j^*=P_j^*\mathcal U_j^*:
\mathscr F_{\mathrm w}^+\to\mathscr X_j^+,
\qquad
\mathcal E_j^*=CP_j^*\mathcal U_j^*:
\mathscr F_{\mathrm w}^+\to\mathfrak Y_j^+.
}
\tag{5}
$$

For a representation in (3), the actual physical source is
\(CP_j^*\mathcal U_j^*\sum_\epsilon k_\epsilon g_\epsilon\).
Its bound follows from duality and the exact infimum norm. No cap is commuted through \(C\).

An original fine scalar incidence can be composed on the left of \(S_j\) when it has the established conic derivative bounds. Its cap commutator gains one center power, while the weak space embeds in \(L^2_{-1}\), so the accepted mixed-frame multiplier argument applies. Its adjoint then occurs on the right of (5). A physical embedding or an unbounded kinetic connection is not such a scalar multiplier.

## Actual selected comparison

For \(a\in\mathscr F_{\mathrm w}^+\), set \(a_j=S_j^*a\). The complete nonreal border solution is the actual accepted triple

$$
u(z)=R_0(z)Ca_j,\qquad
\xi(z)=a_j+C^*u(z),\qquad
t(z)=J^*u(z).
\tag{6}
$$

Every component of \(\xi\), including its other proper and probe components, remains present, as does every component of \(t\). Additional admitted positive original-source and point data enter by the same full formula, not by separate row inverses. The endpoint bounds give

$$
\boxed{
\|u(z)\|_{\mathfrak V_j^-}
+\|\xi(z)\|_{\mathscr X_j^-}
+\|t(z)\|_{H^{1,\mathrm{mix}}_-(y)}
+\|\mathcal E_ju(z)\|_{\mathscr F_{\mathrm w}^-}
\le C\|a\|_{\mathscr F_{\mathrm w}^+}.
}
\tag{7}
$$

Consequently the literal coarse comparison is

$$
\boxed{
\mathcal E_jR_0^\pm(z)\mathcal E_j^*:
\mathscr F_{\mathrm w}^+\longrightarrow\mathscr F_{\mathrm w}^-
\quad\text{bounded with its inherited selected limit}.
}
\tag{8}
$$

Its matrix is exactly
\(\mathcal U_jP_jC^*R_0^\pm(z)CP_j^*\mathcal U_j^*\).
The kinetic operator, original source and source Gram are unchanged. If several original proper outputs are retained, keep the full matrix
\((\mathcal E_iR_0^\pm\mathcal E_j^*)_{i,j}\), including every cross entry.

On the selected range (6), the modified-child reference expression retains its original realization as the actual \(Qu\). No unrestricted boundary action of \(G_QC_Q\) on arbitrary negative source vectors is inferred. For a fixed compact column into the positive domain in (7), strong selected convergence gives norm convergence uniformly on its compact image. The identity datum is not assigned such compactness.

## Exact dressed extraction

To test the stronger common intersection, use the actual whole positive matching band \(\mathscr E\), normalized section \(U\), supported full-fast dressing \(U_d(z)\), and original child radial cutoff \(\chi\). The global supported maps obey

$$
I=U\chi,\qquad D_0(z)=U_d(z)\chi,\qquad
I^*D_0(z)=\chi^2,
\tag{9}
$$

and the exact complete-product kinetic identity is

$$
\boxed{
(H_3+T_y-z)D_0(z)
=I(E_{\mathscr E}+T_x+T_y-z)+F_0(z).
}
\tag{10}
$$

The original \(F_0\) contains the fixed-core term \(U[h,\chi]\), with the undressed section in that slot, and every supported-dressing current. None is dropped.

The original proper rows have the actual two-power comparison

$$
C_a=\sqrt\gamma(Iw_a+\Delta_a),\qquad
\Delta_a:L_b^2(x)\to\mathcal H_{b+2}(X_3),
\tag{11}
$$

with the outer identity understood. Here \(w_a\) contains the original scalar-pair amplitude and intrinsic source frame. No vanishing scalar cut is inverted. Equations (9)–(11) give

$$
\boxed{
C_a^*D_0
=\sqrt\gamma\bigl(w_a^*\chi^2+\Delta_a^*D_0\bigr).
}
\tag{12}
$$

The leading fast dressing cancels through the exact left inverse; the remaining error is the actual original-row \(\Delta_a\). The separate probe output \(B_3^*D_0\) is retained.

The copied-row source Gram remains

$$
C_{\mathrm p}^*C_{\mathrm p}
=\gamma\left(w^*\chi^2w+w^*I^*\Delta+
\Delta^*Iw+\Delta^*\Delta\right).
\tag{13}
$$

It is not the identity on the original source copies. Independently, the accepted four-power physical remainder
\(K_4=C_{\mathrm p}C_{\mathrm p}^*-\gamma II^*\) gives the exact aggregate identity

$$
\boxed{
D_0^*C_{\mathrm p}C_{\mathrm p}^*D_0
=\gamma\chi^4+D_0^*K_4D_0.
}
\tag{14}
$$

This supplies a lower bound in the original source metric without normalizing that metric.

## Physical mismatch packet

Assume the proper positive band and its admitted region are nonempty; otherwise this block is absent. Choose a nonzero allowed coefficient section, respecting the actual angular and finite identifications. In the old tree's fine coordinates choose normalized smooth amplitudes \(a_R\) supported where \(|x|\asymp|y|\asymp R\), in a fixed admitted angular and comparable-ratio region. Their radial widths are \(R^{1/2}\), with the corresponding derivative bounds. Fixed allowed angular dependence has derivatives of size \(O(R^{-1})\). Put

$$
f_R=R\,e^{ik|x|}a_R,\qquad
\|a_R\|=1,\qquad u_R=D_0(z_0)f_R,
\tag{15}
$$

where \(z_0\) is fixed in the admitted bounded full-fast parameter window and \(\chi=1\) on the source supports. The radial phase respects the physical rotation covariance.

Choose \(k\) so that the other two Jacobi outer kinetic values of this phase are above \(2\nu\) with a fixed margin. Their squared coefficients on the old inner momentum are \(8/9\) and \(2/3\), whereas the old outer phase momentum is zero. The elementary moment estimates are

$$
\|T_y^Nf_R\|\le C_NR^{1-N},\qquad
\|(T_j-\tau_j)^Nf_R\|\le C_NR^{1-N/2},
\qquad \tau_j>2\nu.
\tag{16}
$$

A fixed disjoint cap is a bounded multiplier times the corresponding power in (16). This proves arbitrary prescribed inverse-power suppression of the old high cap and the other two low caps. The same holds in each fixed required weight and after \(w_a^*\): its slow derivatives on this region cost inverse powers of \(R\). Thus the leading proper extraction occupies a genuine old-low/other-high joint cell.

The complete old coarse outer mixed graph is bounded:

$$
\boxed{\|u_R\|_{\mathfrak V_j^-}\le C.}
\tag{17}
$$

This needs no new global outer decay theorem for the dressing. Split
\(D_0f_R=U\chi f_R+V\chi f_R\).
Since \(U,\chi\) act fiberwise in \(y\), the first term has outer weight-minus-one form norm bounded by
\(\|\langle y\rangle^{-1}f_R\|_{H^1}=O(1)\).
The accepted one-child-power form gain, with child input weight \(-1\), gives
\[
\|V\chi f_R\|_{\mathcal V_c}
\le C\|f_R\|_{H^1_{\mathrm{child},-1}}=O(1).
\]
Multiplication by \(\langle y\rangle^{-1}\) preserves the complete coarse form. For its high-cap term, use (16) and exact commutation of the actual section, full-fast inverse and radial cutoff with the genuine spectator \(T_y\). Its outer weight-minus-\(s\) norm is then negligible. The full spectator kinetic form stays in these estimates.

The error in the literal extraction has the needed source Hilbert placement:

$$
\boxed{
\|\Delta_a^*D_0f_R\|_{L^2_{-s}(x,y)}
\le C\|D_0f_R\|_{\mathcal H_{-s-2}(X_3;L^2_y)}
\le CR^{-1-s}.
}
\tag{18}
$$

This follows by reflecting (11) and using the admitted fixed child-weight graph placement of \(D_0\). The fine total-negative weight only decreases the corresponding child-weighted source norm. Equation (18) is not a source \(H^1\) estimate.

From (14), since \(\|D_0f_R\|_{\mathcal H_{-2}}=O(R^{-1})\),
\[
\|C_{\mathrm p}^*D_0f_R\|^2
=\gamma\|f_R\|^2+O(R^{-2}).
\]
The leading terms in (12) lie on the comparable annulus; (18) controls their error both there and elsewhere. The mismatch caps retain those leading terms by (16). Hence

$$
\boxed{
\|\mathcal U_jP_{\mathrm p}C^*u_R\|_{\mathscr F_{\mathrm{strong}}^-}
\ge cR^{1-s}.
}
\tag{19}
$$

Here the strong source norm assigns weight \(-s\) to every cell except the all-low cell. A single original row also suffices on a patch where its actual amplitude is nonzero. The aggregate form above avoids normalizing a chosen row. The probe component is separate and cannot cancel this positive proper-row norm.

Equations (17)–(19) show that the literal coherent extraction is unbounded from the old unrefined coarse outer mixed graph into the strong common fine source domain. By genuine adjunction, the corresponding actual source injection from the strong fine positive dual into the old coarse positive dual is unbounded as well. This is an obstruction for the actual physical column and copied-row metric, not only for an abstract cap substitution.

## Exact field witness and kinetic limit

The original source-preserving field transformation has the exact action

$$
\mathcal W_e(z)
\binom{U_d(z)f}{0}
=\binom{U_d(z)c_\theta f}{s_\theta f}.
\tag{20}
$$

On the admitted original fine plateau, where \(c_\theta=0\), \(s_\theta=1\), and \(\chi=1\), the packet image is exactly \((0,f_R)\). Thus the same bounded old coarse graph input has fine strong graph norm of order \(R^{1-s}\). The transformation's unchanged discrepancy column, every Gram cross term and the identity on unused fine components remain present. This is a complete-product comparison; it does not assert that the original outer physical \(I_{31}\) chart exists over the entire extended fine plateau.

The actual kinetic source is still exactly (10):
\[
(H_3+T_y-z_0)u_R
=I(E_{\mathscr E}+T_x+T_y-z_0)f_R+F_0(z_0)f_R.
\]
The first term is not omitted. When \(z_0=e+k^2/2\) belongs to an accessible retained energy window, these packets can have a shrinking fine carrier-energy error, but their positive coarse source norm need not remain bounded. Therefore (19) does not disprove a new stronger selected-range estimate based on refined admissible data. It proves that the old negative graph norm, source coisometry and dressing do not supply that estimate.

## Remaining coupled realization

Equations (4)–(8) provide an actual weak positive-dual comparison with the complete original \(u,\xi,t\) retained. Equations (12)–(19) identify the extra domain refinement required by a strong common intersection. Neither defines an inner free momentum on the full child or probe space.

The complete unpenalized retained field, physical kinetic connection, full fast source metric and other original Gram entries remain in the coupled principal network. No normalization or inverse of that metric is introduced here, and the literal outer-frame expression \(C_3^*G_{ba}\) is not replaced by a scalar partition. A global assembly must retain the weak comparison with those principal fields, or prove the new selected coarse bound on a stronger common domain. All original ground states, positive atoms and continuous components remain in either alternative.

