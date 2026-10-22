# SU(4) deep-neck full retained split

Date: 2026-10-22. Batch: 078. Status: the actual finite-positive-leaf complement splits into a forced genuine fast response and a complete unpenalized SU(2) retained coefficient. On the regular coordinate weight below one, the fast part of its propagated neck current has physical source weight greater than one, including a critically weighted fine input. The retained coefficient has an exact source-preserving Schur equation; its coherent identification with the fine principal remains required. Original cuts, persistent probes and the full source metric are retained. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual response and local domain

Keep the unchanged complete child reference and its spectator:

$$
L_c=H_3+T_y,\qquad
K=L_c+C_3C_3^*,\qquad
u=G_{3,y}(z)r_0,\qquad
r_0=B_3c-\sqrt\gamma F_{3,y}(z)f.
\tag{1}
$$

Here \(C_3\) contains the whole original positive matching band, every frame copy and the original finite probe. The product \(B_3c\) is not finite dimensional in the parent. Equation (1) denotes an already admitted response with its original selected interpretation; no selected inverse is applied here to arbitrary negative-weight forcing.

Work on one actual padded \(2+1\) child tube meeting the comparable \(31\to211\) neck. Write \(r=\langle x\rangle\) for its inner center radius and use
\[
\varrho=(r^2+|y|^2)^{1/2}
\]
on that tube. It is equivalent to the complete product radius there. Let \(J\) be the intrinsic complete-child section, \(P_{\mathrm f}=JJ^*\), and \(Q_{\mathrm f}=1-P_{\mathrm f}\), as in [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (4)–(9). The fast projection is formed before any positive point restriction.

Choose the admitted child localizer \(\tau\), zero near every artificial boundary and equal to one near the current support under consideration. Its slow factors and fixed fast factor commute with \(P_{\mathrm f}\). Other chart pieces and every sibling of this localization remain in the original finite atlas. Put

$$
a=J^*\tau u,\qquad g=Q_{\mathrm f}\tau u,\qquad
D(z)=Q_{\mathrm f}(L_c-z)Q_{\mathrm f},\qquad
R_{\mathrm f}(z)=D(z)^{-1},\qquad
M=Q_{\mathrm f}L_cJ.
\tag{2}
$$

These are closed form maps on the one padded minimal domain. The complete spectator kinetic energy stays inside \(D(z)\). Its growing exterior gap is the genuine fast gap. No assertion about a gap on the complement of a finite child band occurs.

For this local estimate suppose the regular response is admitted in \(\mathcal D_{-\sigma}\), \(1/2<\sigma<1\), the probe coordinate is in \(L^2_{-\sigma}(y)\), and the fine source coefficient \(f\) is at its critical total weight \(-1\). The latter coefficient has the actual massive half-power in \(F_{3,y}=E_{3,y}D_{3,y}^{-1/2}\); its input norm below is the corresponding original \(X_{-1}\) norm. These are distinct input placements. This note does not prove that an arbitrary global principal kernel has already entered them.

## Forced fast equation

Use the original \(L_c\) equation, keeping the penalty in its literal source slot. From (1),

$$
\boxed{
D(z)g
=Q_{\mathrm f}\tau r_0
-Q_{\mathrm f}\tau C_3C_3^*u
-Ma+Q_{\mathrm f}[L_c,\tau]u.
}
\tag{3}
$$

Thus no commutator \([C_3C_3^*,\tau]\) has been suppressed: the penalty is exactly \(-\tau C_3C_3^*u\). If it is instead put into the left block, its cutoff commutator must appear in the localized forcing, as below.

It is useful to retain two weights before applying the comparable output cutoff. Write \(\mathcal H_{b;p}\), \(\mathcal D_{b;p}\), and \(\mathcal Y_{b;p}\) for Hilbert, product charge-graph and dual norms with weight \(\varrho^b r^p\). The same single fast inverse has

$$
\begin{aligned}
R_{\mathrm f}:\mathcal H_{b;p}
&\longrightarrow\mathcal H_{b;p+1}\cap\mathcal D_{b;p+1/2},\\
R_{\mathrm f}:\mathcal Y_{b;p}
&\longrightarrow\mathcal H_{b;p+1/2}\cap\mathcal D_{b;p}.
\end{aligned}
\tag{4}
$$

These are the weighted gap maps used in [filtered fast bootstrap](su3-filtered-fast-bootstrap.md), equation (3), with the spectator retained. Indeed \(r^p\varrho^b\) commutes with the full fast projection, and its logarithmic gradient is bounded by \(C_{p,b}/r\). The usual softened scalar conjugation is absorbed by the same exterior gap. The argument retains \(T_y\ge0\) and uses no sharp spectator energy restriction.

The actual four terms of (3) have the following placements.

* The complete retained off-diagonal block satisfies \(R_{\mathrm f}M:\mathcal D^{\mathrm{ret}}_{b;0}\to\mathcal H_{b;3/2}\cap\mathcal D_{b;1}\). This is the unrestricted graph estimate of the cited bootstrap, equation (4); it retains the entire SU(2) child.
* The original localized source column satisfies \(Q_{\mathrm f}\tau C_3:X_b\to\mathcal H_{b;2}\). On the matching proper row this follows from the literal two-power column difference in [original opening cut overlap](su3-original-opening-cut-overlap.md), equation (9), because the intrinsic positive column lies in \(P_{\mathrm f}\) and \(\tau\) commutes with that projection. Incompatible proper rows have the actual positive-child tail on this separated tube, as in [inherited penalty comparison](su4-inherited-penalty-comparison.md), under “Common refinement and incidence.” The finite probe has its prescribed child moments. Therefore \(R_{\mathrm f}Q_{\mathrm f}\tau C_3C_3^*u\) lies in \(\mathcal H_{-\sigma;3}\cap\mathcal D_{-\sigma;5/2}\), using the original bounded extraction \(C_3^*\) on this weighted graph. No source Gram is diagonalized.
* The probe term \(Q_{\mathrm f}\tau B_3c\) has every fixed child weight, while retaining only the stated outer weight of \(c\). The fine term has its actual child \(5/2\) form gain: \(Q_{\mathrm f}\tau F_{3,y}f\in\mathcal Y_{-1;5/2}\). The latter placement uses the original source construction with the mixed weights \(r^p\varrho^b\): its one fast inverse has (4), its massive center inverse preserves these fixed weights, and all scalar product-rule errors retain their original order. The source cutoff is not moved through either inverse. Incompatible positive rows and fixed inner collars retain their original tail bounds. Consequently the fine contribution to (3) lies in \(\mathcal H_{-1;3}\cap\mathcal D_{-1;5/2}\).
* The original localizer current obeys \([L_c,\tau]:\mathcal D_{b;0}\to\mathcal Y_{b;1}\), so its inverse response lies in \(\mathcal H_{b;3/2}\cap\mathcal D_{b;1}\). Its slow derivatives are \(O(r^{-1})\). For a bounded fixed-fast derivative, the original coercive collar gives \(\|rv\|\le C\|v\|_{\mathcal D}\) on a smaller collar. In the exact charge identity \([L_c,\tau]u=q[q,\tau]u+[q,\tau]qu\), use this bound on \(u\) for the first term and on the form test for the second. Thus the second term need not be falsely placed in a weighted Hilbert space, and no assumption \(L_cu\in\mathcal D\) is needed. The fixed inner collar has every child weight. All these sources remain in (3).

The source estimate for \(F_{3,y}\) in this list concerns the actual massive and gapped construction. It is not a weight estimate for the complete selected child propagator \(G_{3,y}\). That propagator has already been replaced, in the fast equation only, by the one inverse in (4).

Let \(\eta\) be a padded output multiplier equal to one near the derivatives of the original outer conic cutoff \(\chi\), with \(r\ge\delta\langle y\rangle\) on its support. Then \(\varrho\asymp r\), and the preceding placements prove

$$
\boxed{
\eta g\in\mathcal H_{3/2-\sigma}\cap\mathcal D_{1-\sigma},
\quad
\|\eta g\|_{\mathcal H_{3/2-\sigma}}+
\|\eta g\|_{\mathcal D_{1-\sigma}}
\le C\left(
\|u\|_{\mathcal D_{-\sigma}}
+\|c\|_{L^2_{-\sigma}(y)}
+\|f\|_{X_{-1}}
\right).
}
\tag{5}
$$

The fine forcing has the stronger total placements \(\mathcal H_2\cap\mathcal D_{3/2}\) at this output. Separated response tails of the actual fast and massive inverses are included in the weighted estimates; no propagated field has been assigned the support of its input.

## Exact finite-band split and source gain

Let \(\iota_+\) contain the entire original positive matching band, and use its jointly normalized cut inclusion
\[
A_+=a_0(B/r)\iota_+g_+(x)^{-1/2},\qquad
\Pi_+=A_+A_+^*,\qquad P_+=\iota_+\iota_+^*.
\]
The letter \(a_0\) here denotes the original scalar child cutoff, not the retained coefficient \(a\) in (2). Put

$$
V=-R_{\mathrm f}M,\qquad J_\kappa=J+\kappa V,\qquad
U_+=JA_+,\qquad U_{d,+}=J_\kappa A_+,\qquad
Q_{d,+}=1-U_{d,+}U_+^*.
\tag{6}
$$

The original supported dressing has exactly this order. The output cutoff \(\kappa\) commutes with \(P_{\mathrm f}\); hence \(\kappa V\) remains genuinely fast. Choose a retained padding \(\zeta\), equal to one near the complete slow supports of \(a\) and \(A_+\), and zero before the larger cone boundary. Products \(J\zeta\) are extended by zero. This keeps the following split meaningful even though the true point projection does not preserve a relative cone. On the localized field the decomposition is exact:

$$
\boxed{
Q_{d,+}\tau u
=\underbrace{g-\kappa V\Pi_+a}_{k_{\mathrm f}}
+\underbrace{J\zeta(1-P_+)a}_{k_{\mathrm r}}
+\underbrace{J\zeta(P_+-\Pi_+)a}_{k_{\mathrm{cut}}}.
}
\tag{7}
$$

Only \(k_{\mathrm f}\) takes values in the full fast complement. Its second term has the same \(3/2\) Hilbert and one graph gain as the first by the actual complete retained estimate for \(V\). Thus (5) also holds for \(\eta k_{\mathrm f}\).

The last term of (7) is an explicit rapidly decreasing finite-rank correction on this comparable neck. Indeed \(A_+-\iota_+\), all fixed center derivatives, and the necessary child charge images have arbitrary inverse powers of \(r\) by the whole positive band's Schwartz moments. Expanding
\[
\Pi_+-P_+=(A_+-\iota_+)A_+^*+
\iota_+(A_+^*-\iota_+^*)
\]
proves the same finite-rank bounds without assigning any moment to \(a\). The original \(\Pi_+\) is not replaced by \(P_+\) in an exact identity without retaining \(k_{\mathrm{cut}}\).

The raw outer current is the original
\[
G_\chi=J_0[L_c,\chi]
\]
from [deep child return source](su4-deep-child-return-source.md), equation (4). Its scalar slow derivatives have size \(O(\varrho^{-1})\). In the charge form, \(q[q,\chi]k_{\mathrm f}\) uses the Hilbert placement in (5), while \([q,\chi]qk_{\mathrm f}\) uses its graph placement. The latter is limiting. The physical outer embedding \(J_0\) is applied in its original left slot. Therefore

$$
\boxed{
G_\chi(k_{\mathrm f}+k_{\mathrm{cut}})
\in\mathcal Y_{4,\,2-\sigma},
\qquad 2-\sigma>1,
}
\tag{8}
$$

with norm bounded by the right side of (5). The rapidly decreasing cut term has any required larger weight. Derivatives on the original outer fast or coercive gates retain their existing separate source placements; they have not been assigned homogeneous derivative bounds.

For the original unlocalized expression retain also the exact input-localizer companion
\[
G_\chi Q_{d,+}u
=G_\chi Q_{d,+}\tau u
-G_\chi U_{d,+}U_+^*(1-\tau)u.
\]
Here \(G_\chi(1-\tau)=0\) by the padded current support. Choose the slow and fast factors of \(\tau\) equal to one on the full kernel support of \(U_+\) outside the fixed inner child collar, as permitted by the nested construction. Then \(U_+^*(1-\tau)\) is supported in that fixed child collar. Its undressed output misses the distant neck; its dressed output has every prescribed child power by the separated response estimate for the one actual fast inverse. On the comparable output those become total powers. This companion is thus retained with a stronger source bound than (8), rather than silently commuting \(\tau\) through \(Q_{d,+}\).

Equation (8), together with this companion, is a source estimate for the genuine fast and finite-cut portions of the literal propagated term. It does not assign this estimate to \(G_\chi k_{\mathrm r}\). At the critical input weight \(-1\), the same fast graph calculation gives only \(\mathcal Y_{4,1}\). Thus the strict regular/probe weight is used explicitly; original threshold atoms and the restored open fine sectors are not silently moved into it.

## Complete unpenalized retained equation

There is an exact principal equation for the slow part of (7), retaining the original penalty and its metric. It also states precisely what must be coherently matched to the full fine \(211\) model.

For this calculation put the penalty back on the left and define the complete localized source

$$
r_\tau=\tau r_0+[K,\tau]u.
\tag{9}
$$

It includes \([C_3C_3^*,\tau]u\). Define the reflected family by \(T^\sharp(z)=T(\bar z)^*\), and set

$$
\begin{aligned}
\Sigma_\kappa&=J_\kappa^\sharp(L_c-z)J_\kappa,
&K_\kappa&=Q_{\mathrm f}(L_c-z)J_\kappa,
\\
d&=Q_{\mathrm f}C_3,
&b&=J_\kappa^\sharp C_3,
\\
D_p&=D+dd^*,
&B_\kappa&=K_\kappa+d b^\sharp.
\end{aligned}
\tag{10}
$$

All columns are understood in their original local form-domain restrictions and zero extensions. In particular \(d\) contains every original source row. The supported dressing leaves the exact collar source
\[
K_\kappa=(1-\kappa)M+Q_{\mathrm f}[L_c,\kappa]V.
\]
It is not put equal to zero.

Write \(\tau u=J_\kappa a+w\), where \(w\in\operatorname{Ran}Q_{\mathrm f}\). The complete two-block equation gives

$$
\boxed{
\begin{aligned}
w&=D_p^{-1}\bigl(Q_{\mathrm f}r_\tau-B_\kappa a\bigr),\\
\bigl(\Sigma_\kappa+bb^\sharp
-B_\kappa^\sharp D_p^{-1}B_\kappa\bigr)a
&=J_\kappa^\sharp r_\tau
-B_\kappa^\sharp D_p^{-1}Q_{\mathrm f}r_\tau.
\end{aligned}
}
\tag{11}
$$

This is a form Schur identity with the genuinely gapped \(D_p\). It assumes no inverse for the retained block. On an uncut plateau where \(K_\kappa=0\), its penalty is exactly
\[
b(1+d^*D^{-1}d)^{-1}b^\sharp.
\]
Every cross entry of this source metric remains. Formula (11), rather than that simplified plateau expression, is used with the original cuts.

For clarity, let
\[
h_{\mathrm{ret}}=H_2+T_x+T_y,\qquad
\mathcal W_\kappa=
\Sigma_\kappa-(h_{\mathrm{ret}}-z)
+bb^\sharp-B_\kappa^\sharp D_p^{-1}B_\kappa,
\]
and denote the right side of (11) by \(s_\kappa\). To make the point split on the full retained space, use the same actual padded retained multiplier \(\zeta\) from (7), equal to one near the complete slow support of \(a=J^*\tau u\). Define the zero-extended form maps
\[
\widehat{\mathcal W}_\kappa=\zeta\mathcal W_\kappa\zeta,
\qquad \widehat s_\kappa=\zeta s_\kappa.
\]
Testing the local equation with \(\zeta\) times an arbitrary full retained test gives
\((h_{\mathrm{ret}}-z)a+\widehat{\mathcal W}_\kappa a=\widehat s_\kappa\): here \(\zeta=1\) near the support of \(a\) and its derivatives. The padding stays on both sides of the form before any point projection is applied. Set \(p=P_+a\), \(v=(1-P_+)a\). Then

$$
\boxed{
\begin{aligned}
\bigl(H_{2,\mathrm{rem}}+T_x+T_y-z
+(1-P_+)\widehat{\mathcal W}_\kappa(1-P_+)\bigr)v
=(1-P_+)\widehat s_\kappa
-(1-P_+)\widehat{\mathcal W}_\kappa P_+p.
\end{aligned}
}
\tag{12}
$$

The padding remains inside \(\widehat{\mathcal W}_\kappa,\widehat s_\kappa\); in particular its derivative terms remain when the two projected pieces are used separately. No point projection is commuted across a relative cone boundary. Here \(H_{2,\mathrm{rem}}\) includes the true ground space, the complete continuous subspace, and any positive atoms outside the matching band. One may further resolve these reducing subspaces, but all off-diagonal entries of \(\mathcal W_\kappa\) remain.

This is an infinite-dimensional principal coordinate, with the original critical weight on its open components. The finite probe occurs in \(r_\tau,b,d\), not in a new finite parent border. Equation (12) preserves the actual forcing from (1); it does not invert a free point or continuous block on arbitrary negative-weight data.

## Coherent matching that remains

The positive-band source rotation alone cannot cancel \(G_\chi J\zeta v\). Its leading fine source is \(C_f=\sqrt\gamma\,\iota_+\), so \((1-P_+)C_f=0\). The original penalty therefore supplies no massive complementary coordinate in the unpenalized sector.

The required full-retained incidence can be stated without changing that penalty. Suppose the actual coarse and fine physical columns have been expressed on the same complete retained coefficient and put
\[
E=D_c\widetilde c\,J_\kappa-D_{211}c_r,
\qquad c_r^2+s_r^2=1.
\]
The exact right rotation gives

$$
[\,D_c\widetilde c\,J_\kappa,\ D_{211}s_r\,]
\begin{pmatrix}c_r&-s_r\\s_r&c_r\end{pmatrix}
=[\,D_{211}+Ec_r,\ -Es_r\,].
\tag{13}
$$

The physical scalar \(\widetilde c\) remains in its displayed original slot. Equation (13) is a synthesis identity on the complete child coefficient. The transformed kinetic still contains the exact connection from \(r^\sharp\operatorname{diag}(h_{\mathrm{ret}},h_{\mathrm{ret}})r\), where \(r\) is the displayed rotation. That connection remains principal, and the complementary unpenalized sector has no source mass. Actual current cancellation requires a common coherent field satisfying the full incidence; the synthesis identity alone does not identify independently propagated coarse and fine responses. Their remaining difference still occurs in the second column and in the exact equation (12).

Consequently (8) removes the genuine fast part from the unresolved physical source on the stated regular graph. The remaining deep-neck obligation is specific: realize the full coefficient \(v\), its ground and continuous branches, and the actual coarse/fine incidence in one selected mixed principal, retaining \(\mathcal W_\kappa\), all differentiated cuts, and the full metric. No independent optical zero is assigned to (8), and no complete physical kernel-to-\(L^2\) conclusion follows from this local split alone.
