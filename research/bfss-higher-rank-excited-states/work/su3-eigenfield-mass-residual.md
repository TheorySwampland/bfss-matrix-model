# SU(3) eigenfield mass residual

Date: 2026-10-23. Batch: 084. The actual binary retained residual and the complete inner SU(2) correction admit estimates in physical local mass at an exterior scale proportional to the energy. The improvement uses the different powers of radius on a derivative coefficient and on a multiplier coefficient. It does not remove the energy factor in the matched source current. The complete child Hamiltonian, all macro momenta, full Clifford fiber, minimal inverse cokernel and actual compact output cutoff remain present.

The research [entry](../ENTRY.md) was read fully. The fixed inputs are the [binary retained graph](su3-numerical-retained-graph.md), [retained cancellation](su3-numerical-retained-cancellation.md), [actual binary equation](su3-numerical-eigenstate-bulk.md), [SU(2) charge coefficient](su2-numerical-charge-coefficient.md), [compact local lift](su2-numerical-local-charge-lift.md), [whole-macro lift](su2-macro-derivative-charge-lift.md), [dyadic extension](su2-numerical-dyadic-extension.md), and [whole projection current](su3-numerical-projection-transition-current.md). Only the new estimates below are derived. The associated [regular and overlap calculation](su3-regular-eigenfield-mass-current.md) treats the other ordinary row. The new deductions await independent review.

## Actual input

Write \(p=1+M\), \(q^2=E\le M\), and use the actual physical exterior onset

\[
R_{\rm phys}\ge2^{800}p.
\tag{1}
\]

Every outer or active local scale \(L\) in the accepted physical assembly is at least \(2^{-60}R_{\rm phys}\). In particular \(L\ge2^{740}p\). A physical input is \(u=\tau\psi_q\), where \(S_3\psi_q=q\psi_q\), with the original smooth physical multipliers. Let \(m\) denote the Euclidean sum of the physical masses on the fixed padded input supports, without their charge graph. Write

\[
(S_3-q)u=k,\qquad
k=k_{\rm ord}+k_{\rm extra},\qquad
\|k_{\rm ord}\|\le2^{80}L^{-1}m,
\qquad K=\|k_{\rm extra}\|.
\tag{2}
\]

Here and below a finite Euclidean sum may replace \(K\). The extra columns are the already formed exceptional and core sources. Splitting a multiplier norm on the exceptional set does not introduce a discontinuous form-domain cutoff.

The ordinary constant in (2) is a sufficient common bound for the actual exterior multipliers. At outer scale \(R\), the physical cover has the stated \(2^{41}/R\) binary shape allowance; the refinement switch and at most eight common base factors have derivative at most \(2^{64}/R\), with their active scale conversion already included. The additional active pads have derivative at most \(32/L\le2^{65}/R\). Their sum, including the fixed finite product factors, is below \(2^{80}/R\), and hence below \(2^{80}/L\) for an inner scale. Fast-gate and potential-gate derivatives stay in \(K\). This bound is used only above (1), where \(2^{80}/L<1\).

The exact equation, rather than a later multiplication of a graph estimate by energy, gives

\[
\|u\|_{\mathcal V_3}
\le\sqrt p\,\|u\|+\|k\|
\le2\sqrt p\,m+K.
\tag{3}
\]

The binary and direct extractions have graph norm at most two. Two successive extractions have graph norm at most four, while all their Hilbert norms are contractions. The physical inner fast gate commutes through the outer extraction exactly, as in projection-current equation (9); ideal common-base scalar switches also commute through their extraction. Therefore every fine input used below, with its actual pads already included in \(m,K\), satisfies the sufficient bounds

\[
\|f\|\le m,\qquad
\|S_ff\|\le8\sqrt p\,m+4K,
\qquad
\mathfrak a_L(f):=\|f\|+L^{-1/2}\|S_ff\|
\le2m+4L^{-1/2}K.
\tag{4}
\]

The last inequality uses \(L\ge64p\). An additional fixed finite duplication can be covered by \(16(m+L^{-1/2}K)\). This latter version is used for the local estimates below. The physical versus ideal switch placement remainder is kept separately in the whole current. The argument does not identify two physically different cutoff representatives.

## Binary coefficient

On the actual binary annulus \(R<r<5R\), let \(f=J^*u\), \(g=Qu\), \(t=\|S_ff\|\), \(n=\|f\|\), and use the exact operators \(B=QS_3J\), \(U=J^*S_3Q\), \(\Delta=J^*S_3J-S_f\). The uncollapsed coefficient formulas in the retained-graph and retained-cancellation notes give

\[
\begin{aligned}
\|Bf\|
&\le5R^{-3/2}\|p_bf\|+8R^{-3/2}\|\kappa f\|+8192R^{-1}n,\\
\|\Delta f\|
&\le(3\cdot2^{32})R^{-3}\|\kappa f\|+32R^{-3}\|p_bf\|+40000R^{-4}n,\\
\|p_bf\|^2,\ \|\kappa f\|^2
&\le2t^2+Rn^2.
\end{aligned}
\tag{5}
\]

The last line is the complete child form inequality. Its \(Rn^2\) term retains the child Yukawa contribution. No child energy projection is made. Separating the two square-root terms in (5) proves

\[
\boxed{
\|Bf\|\le2^{14}R^{-1}\mathfrak a_R(f),\qquad
\|\Delta f\|\le2^{35}R^{-5/2}\mathfrak a_R(f).
}
\tag{6}
\]

For example the coefficient of \(R^{-3/2}t\) in the first estimate is \(13\sqrt2\), and its mass coefficient is \(8205\). The compressed derivative and curvature coefficient is below \(2^{35}\) after the same split. This is the step lost when both derivative and multiplier terms were first bounded by the unscaled graph norm.

The actual two-row equation remains

\[
(S_f-q)f=J^*k+b,\qquad
b=-\Delta f-Ug,\qquad
g=G_q(-Bf+Qk).
\tag{7}
\]

The last equality uses the left inverse on the actual compact complementary vector. The minimal range inverse is zero on its cokernel; surjectivity is not asserted. Its established bounds and the retained leakage give

\[
\|G_q\|\le4R^{-1/2},\qquad
\|G_q\|_{L^2\to\mathcal V_3}\le3,
\qquad \|UG_q\|\le2^{16}R^{-3/2}.
\tag{8}
\]

Consequently the actual binary bulk obeys the more informative bound

\[
\boxed{
\|b\|\le2^{36}R^{-5/2}\mathfrak a_R(f)
+2^{16}R^{-3/2}\|k\|.
}
\tag{9}
\]

For one binary extraction, (3) gives \(\mathfrak a_R(f)\le2m+2R^{-1/2}K\). Applying (2) at the outer scale and allowing fixed padded inputs yields the sufficient numerical version

\[
\boxed{
\begin{aligned}
\|b\|&\le2^{100}R^{-5/2}m+2^{18}R^{-3/2}K,\\
\|g\|&\le2^{84}R^{-3/2}m+8R^{-1/2}K,\\
\|g\|_{\mathcal V_3}&\le2^{83}R^{-1}m+8K.
\end{aligned}}
\tag{10}
\]

On the protected collar the outer ordinary source is only the radial annular derivative, bounded by \(64/R\). Equations (6)--(9) then give the sharper \(2^{39}R^{-5/2}m\) ordinary bulk bound already used below. The complete mass identity \(\|u\|^2=\|f\|^2+\|g\|^2\) is unchanged.

## Compact SU(2) correction

The active fine charge has \(S_f^2=T_x+T_y\), so \(\|\nabla_xf\|\le\sqrt2\|S_ff\|\). The explicit SU(2) coefficient formulas therefore imply, for \(L\ge32768\),

\[
\begin{aligned}
\|B_2f\|&\le2L^{-3/2}\|\nabla_xf\|+144L^{-1}\|f\|
\le150L^{-1}\mathfrak a_L(f),\\
\|\Delta_2f\|&\le10L^{-3}\|\nabla_xf\|+256L^{-4}\|f\|
\le16L^{-5/2}\mathfrak a_L(f).
\end{aligned}
\tag{11}
\]

Use the already constructed whole-macro inverse, with exactly its fast collars and final active and macro cutoffs. For \(h=B_2f\), the compact correction \(Z_{q,L}f\) obeys

\[
\|Z_{q,L}f\|\le\sqrt{8/L}\|h\|,
\quad
\|Z_{q,L}f\|_{\mathcal V_o}\le3(1+1/16)\|h\|,
\quad
\|h+(C-q)Z_{q,L}f\|\le3\cdot10^5L^{-3/2}\|h\|.
\tag{12}
\]

Thus this same compact map satisfies

\[
\boxed{
\begin{aligned}
\|Z_{q,L}f\|&\le500L^{-3/2}\mathfrak a_L(f),\\
\|Z_{q,L}f\|_{\mathcal V_o}&\le500L^{-1}\mathfrak a_L(f),\\
\|\mathcal D_{q,L}f\|&\le5\cdot10^7L^{-5/2}\mathfrak a_L(f),
\qquad J_2^*Z_{q,L}=0.
\end{aligned}}
\tag{13}
\]

Here \(\mathcal D_{q,L}=(S_o-q)(J_2+Z_{q,L})-J_2(S_f-q)\). In its retained row the two terms are still \(\Delta_2f+U_2Z_{q,L}f\). The complementary row still contains the actual cokernel and trimming error in (12). The numerical residual coefficient before rounding is at most \(150\cdot3\cdot10^5+210\cdot500+16<5\cdot10^7\). No new correction or boundary realization has been substituted.

## Complete dyadic defect

Keep the exact dyadic partition \(\beta_j\), input scales \(L_j\), overlap two and squared-partition cancellation from the dyadic-extension note. Let \(v\) be supported in \(|x|\ge L_*\ge4\max\{32768,32M\}\), \(|y|\le A|x|\), and put \(c=4A\). The assembled residual is still

\[
\mathcal D_qv
=\sum_j\bigl[\beta_j\mathcal D_{q,L_j}(\beta_jv)
+[S_o,\beta_j]Z_{q,L_j}(\beta_jv)\bigr].
\tag{14}
\]

The principal source sums vanish exactly before taking norms. Equations (13) and \(\|[S_o,\beta_j]\|\le9/L_j\) bound a summand by \(5.1\cdot10^7L_j^{-5/2}\mathfrak a_{L_j}(\beta_jv)\). Its output obeys \(\langle y\rangle\le(c+1)L_j\). The free fine IMS identity gives

\[
\sum_j\|S_f(\beta_jv)\|^2
\le\|S_fv\|^2+288L_*^{-2}\|v\|^2,
\qquad L_j\ge L_*/4.
\tag{15}
\]

Squaring (14), using the overlap two and \(\mathfrak a_L(f)^2\le2\|f\|^2+2L^{-1}\|S_ff\|^2\), proves

\[
\boxed{
\|\langle y\rangle^2\mathcal D_qv\|^2
\le\frac{2\cdot10^{17}(c+1)^4}{L_*}
\left(\|v\|^2+L_*^{-1}\|S_fv\|^2\right).
}
\tag{16}
\]

Indeed the charge-square coefficient is \(64(5.1\cdot10^7)^2<2\cdot10^{17}\). The mass coefficient is \(16(5.1\cdot10^7)^2\), plus \(18432(5.1\cdot10^7)^2L_*^{-3}\), and is smaller at the stated onset. These calculations retain every active scale; no second macro partition is introduced.

For the actual rank-three switch, \(c+1<5\cdot10^{15}\). Inserting (4), with its finite padding allowance if needed, into (16) gives the safe physical-input bound

\[
\|\langle y\rangle^2\mathcal D_qv\|^2
\le10^{84}\left(L_*^{-1}m^2+L_*^{-2}K^2\right).
\tag{17}
\]

For example the unpadded bound in (4) gives at most \(4m^2+32L_*^{-1}K^2\) in the bracket of (16). Even the stated fixed padding enlargement fits (17). The complete matched pair \((2qF,F)\) is retained. Its dual estimate therefore costs at most

\[
\nu\mathcal E_{\rm sum}
+\frac{10^{104}(4M+1)}\nu
\left(L_*^{-1}m^2+L_*^{-2}K^2\right).
\tag{18}
\]

The state correction uses a different bound. Its already proved macro derivative and current estimates are left in the full graph:

\[
|\mathfrak C_N[\mathcal Z_qv]|
\le9\cdot10^{38}L_*^{-1}\|v\|_{\mathcal V_f}^2.
\tag{19}
\]

By (3)--(4), the ordinary part of (19) is \(O(pL_*^{-1})m^2\). This is sufficient; multiplying (19) by another matched-source factor would count a term that is not in the state-current identity. Equations (13)--(15) also give an ordinary correction mass \(O(L_*^{-3})m^2\). The constants in both statements fit below \(2^{160}\) before the outer-to-active radius conversion and fixed packet sum.

## Actual inner complement

The constructed correction is not substituted for the actual inner complementary coefficient. For that coefficient write

\[
f_o=J_2f_n+g_2,\qquad
(S_o-q)f_o=F_o,\qquad
g_2=G_\infty(QF_o-B_2f_n).
\tag{20}
\]

All equations hold for the actual localized coefficient in the minimal domain. The ordinary part of \(F_o\) consists of the outer retained physical cutoff source, the outer bulk from (10), and the active padding or refinement multiplier. Their actual coefficients and (1) give the sufficient bound

\[
\|F_{o,\rm ord}\|\le2^{82}L^{-1}m.
\tag{21}
\]

For instance the primitive multipliers fit (2), while \(2^{100}R^{-5/2}\le L^{-1}\) at \(R\ge2^{740}p\), \(L\le R\). The three fixed incidence types and padding columns fit the rounding in (21). With (4), (11), and the whole-macro inverse, (20)--(21) give ordinary bounds

\[
\|g_2\|\le2^{85}L^{-3/2}m,\qquad
\|S_og_2\|\le2^{84}L^{-1}m,
\qquad
\|\Delta_2f_n+U_2g_2\|\le2^{93}L^{-5/2}m.
\tag{22}
\]

Combining the last bound with the outer bulk and \(L\ge2^{-60}R\) proves the explicit nested ordinary bulk estimate

\[
\boxed{\quad \|r_n\|\le2^{310}R^{-5/2}m.\quad}
\tag{23}
\]

To see the term map, the nested equation is obtained by applying \(J_2^*\) to the outer equation and subtracting \(\Delta_2f_n+U_2g_2\). Its bulk is therefore the sum, with the original signs, of this inner residual and \(J_2^*b\). The first has coefficient at most \(2^{93+150}\) after the active-scale conversion, and the second has coefficient \(2^{100}\). Both fit (23). Physical cutoff multipliers remain in the exact incoming source column. The direct shared-source comparison, including their physical placement, is supplied by the companion regular note; it is not obtained by differentiating a Hilbert mismatch. The extra-source feedbacks in (20)--(23) retain their existing inverse bounds. In particular the raw derivative legs introduce only additional \(L^{-3}K\) terms, which are smaller than the existing \(L^{-3/2}K\) retained feedback allowance. No derivative of \(k_{\rm extra}\) is taken.

On the protected projection collar, the outer physical shape is one off the exceptional coefficient set. The leading ordinary outer source is the macro radial symbol acting on \(f_o\). This symbol, the active radial pads and the ideal refinement symbols commute with \(P_2\). Its projection onto \(Q_2\) therefore acts on \(g_2\), not on the full \(f_o\). The remaining outer principal-symbol coefficient is bounded by \(320R^{-5/2}m\): it is the already evaluated row coefficient \(5R^{-3/2}\) multiplied by \(|\beta_R'|\le64/R\), acting on the physical Hilbert input. It contains no derivative of that input.

The collective commuting-symbol coefficient on this protected collar is below \(2^{12}/L\): it contains the outer radial bound \(64/R\), the active pad bounds \(32/L\), the ideal refinement bound \(12/L\), and their fixed finite products. If an active pad is represented on the physical input before the outer extraction, its additional outer principal row costs at most \(5R^{-3/2}|D\alpha|m\le2^{15}L^{-5/2}m\), since \(L\le R\). Thus the original physical placement of such a pad has the same mass order. Together with (10) and (22), this gives

\[
\|QF_{o,\rm ord}\|\le2^{100}L^{-5/2}m.
\tag{24}
\]

Use the actual whole-macro estimate

\[
\|p_yg_2\|
\le\sqrt8\|QF_o\|+584L^{-3/2}\|f_n\|_{\mathcal V_f}.
\tag{25}
\]

Equations (4), (24)--(25), and the derivative of the shared transition multiplier yield the sufficient ordinary estimate below. In using (24), \(2^{102}/L<1\) at (1), so this source term is smaller than the retained fine-graph term.

\[
\|p_y(\theta g_2)\|\le2^{96}\sqrt p\,L^{-3/2}m.
\tag{26}
\]

The complete child commutes with the plateau macro current. Since \(\|\operatorname{Hess}U_N\|\le6|y|^2\), \(|\Delta_y^2U_N|\le588\), and \(|y|\le(c+1)L\), equations (22) and (26) imply

\[
|\mathfrak C_N[\theta g_2]|\le2^{304}pL^{-1}m^2.
\tag{27}
\]

Here \(c+1<2^{53}\), so the derivative-square coefficient is below \(2^{301}\); the mass term fits the displayed allowance. The ordinary macro derivative retains its one energy factor. The much smaller projected source in (24), which follows from its literal commuting symbol, is essential to (27).

## Whole projection current

The exact source-current identities remain projection-current equations (23), (25) and (35). In particular the complete ordinary projection current is the actual complementary current minus the difference of the two complete retained bulk currents. Apply the matched dual estimate to the ordinary bulk norms (10), (22), and (23), using the actual macro output weight. Apply (27) to the complementary state. Equations (18)--(19) cover the compact extension. The physical switch-placement error has graph bound \(2^{12}L^{-2}\|f_o\|_{\mathcal V_o}\); its whole-current cost is \(O(pL^{-2})m^2\), and is smaller at \(L\ge1\). Its ordinary source remains in the same exact joint identity.

These terms give the sufficient local ordinary estimate

\[
\boxed{
|\mathfrak L_o-\mathfrak L_n|
\le\nu\mathfrak C_n+
\frac{2^{600}p}{\nu L}m^2
+\frac{2^{4310}(4M+1)}\nu R^2K^2.
}
\tag{28}
\]

The first large constant includes the complete compact defect and state change. For the bulk currents, the largest active coefficient before the radius conversion is below \(2^{100}\); squaring it, applying \((c+1)^4<2^{212}\), the dual square constant below \(2^{62}\), and the fixed Young allocation remains below \(2^{500}\). Equations (18), (19), and (27) are smaller than \(2^{600}\). The outer-to-active comparison is applied separately when (28) is summed.

The last term in (28) enlarges the accepted complete extra-source allowance by ten bits, which pays its old bound and the newly displayed derivative-source terms with their fixed Young reallocation. Its exact columns still include the extraction, \(\vartheta UGQk\), \(\vartheta GQk\), the macro derivative of \(\vartheta\), the cokernel, and

\[
(C-q)\vartheta GQk
=\vartheta(1-\Pi)Qk+[C,\vartheta]GQk.
\tag{29}
\]

The new derivative-source legs have coefficients below the original feedback envelope. After the radius conversion their squares, output weights and dual coefficients remain below the additional \(2^{4300}\) allowance inside \(2^{4310}\). The final compact cutoff supplies the output support used for these weights. The inverse itself is not assigned support preservation.

The result supplies the actual binary, nested, compact-extension and projection-current mass estimates needed for a linear exterior energy scale. It retains the exact matched source energy factor and the full physical source system. A capture conclusion additionally uses the companion direct-regular and common-row estimate, the fixed exceptional budget and the genuine compact-core coefficient.
