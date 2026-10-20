# SU(4) regular child two-sided current

Date: 2026-10-20. Batch: 068. Status: a bounded reflected localization form for the actual regular child response, in spaces with an inner weight and an unweighted outer coordinate. The source penalty and its scalar-radius mismatch are retained exactly. An accompanying physical return identity keeps the original parent Gram and isolates the quadratic parent-resolvent term still requiring control. No full critical total-weight estimate or global parent return is claimed. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual response

Use the fixed child chart and exact normalization of [complete child Schur lift](su4-complete-child-schur-lift.md):

$$
L_c=H_3+T_y,\qquad
C=(\sqrt\gamma I_3,B_3),\qquad
K_c=L_c+CC^*,\qquad
G(z)=(K_c-z)^{-1}.
\tag{1}
$$

The column \(I_3\) is the original cut physical opening embedding. The whole finite matching band and every finite child probe coordinate are retained. In particular \(B_3\) carries the outer identity and is not a finite parent border.

Let \(P=P_{3,y}\), \(F=F_{3,y}\), and
\(\mathsf D=e+T_x+T_y+\gamma-z\), with the complete finite diagonal energy matrix when appropriate. The exact reconstruction identity is

$$
GC=
\left[
\sqrt\gamma(P-GF)\mathsf D^{-1/2},\ GB_3
\right].
\tag{2}
$$

Here \(P\) is a dressed normalized column, not a projection. All reflected placements use \(X^\sharp(z)=X(\bar z)^*\).

For the actual regular source in that reconstruction define

$$
\mathcal E(z)=(-\sqrt\gamma F(z),B_3),
\qquad
\mathfrak f_3=\mathcal E\binom f\beta,
\qquad
\mathcal W(z)=G(z)\mathcal E(z).
\tag{3}
$$

Thus (3) includes both terms of the original regular response \(G(B_3\beta-\sqrt\gamma Ff)\), with their cross terms.

## Admitted mixed space

Fix a compact outer kinetic interval \(J_y\) such that \(z-\mu\), \(\mu\in J_y\), stays in one of the already solved child-energy charts for all \(z\) in the parent neighborhood under consideration. Keep
\[
\Pi_y=1_{J_y}(T_y)
\]
at the right endpoint of \(\mathcal E\). Its adjoint stays at the left endpoint of reflected expressions. It is never commuted through a spatial cutoff.

The occurrences of the child comparison factors \(P,F\) below are restricted to this fixed shifted-energy chart in their actual endpoint positions. Equation (2) is used only in those restricted entries. No uniform coefficient bound outside the chart is inferred.

Let \(X_a^x=L^2_y(L^2_{x,a})\) be the opening space with an inner-center weight and no \(y\)-weight. Let \(\mathcal D_a^3,\mathcal Y_a^3\) be the corresponding complete child product form and dual spaces, weighted by \(\rho_3=\langle X_3\rangle\) only. The outer kinetic derivative is included in the product graph. Put

$$
\mathscr X
=X_{-1}^x\oplus L^2_y(\mathbb C^{m_3}).
\tag{4}
$$

Choose \(1/2<t<1\). The existing uniform child-chart bounds, followed by the literal spectral direct integral, give

$$
\mathcal E:\mathscr X\longrightarrow\mathcal Y_{3/2}^3,
\qquad
\mathcal W:\mathscr X\longrightarrow\mathcal D_{-t}^3.
\tag{5}
$$

The finite probe has all the inner moments needed in (5). No derivative of a resolvent with respect to its spectral parameter is used. The fixed compact \(T_y\) interval also supplies the outer derivative in the product graph.

These are mixed spaces. A bound on (4) is not a bound for the larger space with weight \(\langle x,y\rangle^{-1}\). A sharp \(\Pi_y\) has no asserted polynomial \(y\)-weight bound.

## Same-section radius mismatch

Let \(\chi\) be the actual scalar-radius coarse cutoff, and let \(\chi_{\mathrm f}\) be its common-center lift on the opening source. Define

$$
\chi_{\mathscr S}
=\operatorname{diag}(\chi_{\mathrm f},1_{\mathrm{border}}),
\qquad
\Delta_\chi=\chi C-C\chi_{\mathscr S}.
\tag{6}
$$

No cutoff is moved through \(C\). This is the source analogue of the exact physical-radius discrepancy in [supported coherent row](su4-supported-coherent-row.md), equations (10)–(13).

For the opening entry both terms in (6) use the same bare embedding \(I_3\). In its orthogonal block coordinates, the squared physical radius differs from the squared center radius by the retained positive-leaf norm and the fast norm. The actual smooth radius cutoff consequently has

$$
|\chi_{\mathrm{phys}}-\chi_{\mathrm f}|
\le C\langle x\rangle^{-2}
\bigl(|B|^2+|Z_{\mathrm{fast}}|^2\bigr)
\tag{7}
$$

on its padded placement, with the usual bounded version of the right side where necessary. The complete positive leaf has every required moment, and the normalized fast profile has its actual moments. Therefore

$$
\Delta_{\chi,\mathrm{fine}}^\sharp:
\mathcal D_{-t}^3
\longrightarrow X_{2-t}^x
\tag{8}
$$

uniformly in the unweighted spectator. The Hilbert extraction bound already suffices for (8); no derivative of the propagated response is taken.

For the finite entry,
\[
\Delta_{\chi,\mathrm{border}}=(\chi-1)B_3.
\]
Its reflected extraction from \(\mathcal D_{-t}^3\) into \(L^2_y(\mathbb C^{m_3})\) is bounded by the actual inner moments of \(B_3\).

Equation (7) is a same-section scalar-radius assertion. It does not claim that \((\chi-1)C_{\mathrm{fine}}\) decays, and it does not cover a different angular cutoff with an uncontrolled linear internal-coordinate variation. The original order-two amplitude is retained rather than improved.

## Resolved source factor

Set

$$
\mathcal Z=C^*\mathcal W,\qquad
\mathcal B=\Delta_\chi^\sharp\mathcal W.
\tag{9}
$$

The first expression need not be estimated by applying a raw unweighted source extraction to \(\mathcal D_{-t}^3\). Reflecting the exact identity (2) gives

$$
\boxed{
\begin{aligned}
\mathcal Z_{\mathrm{fine}}
&=\sqrt\gamma\,\mathsf D^{-1/2}
\bigl(P^\sharp\mathcal E-F^\sharp G\mathcal E\bigr),\\
\mathcal Z_{\mathrm{border}}
&=B_3^*G\mathcal E.
\end{aligned}}
\tag{10}
$$

The massive power has its original reflected branch. The notation in (10) suppresses no finite-band coefficient matrix.

The adjoint of \(P:X_a^x\to\mathcal D_a^3\) maps \(\mathcal Y_{3/2}^3\) into \(X_{3/2}^x\). The reflected source \(F^\sharp\) maps \(\mathcal D_{-t}^3\) into \(X_{5/2-t}^x\). The fixed massive inverse preserves the inner weights. Since \(t<1\), (10) proves

$$
\mathcal Z:
\mathscr X\longrightarrow
X_{3/2}^x\oplus L^2_y(\mathbb C^{m_3}).
\tag{11}
$$

Likewise, (8) proves

$$
\mathcal B:
\mathscr X\longrightarrow
X_{2-t}^x\oplus L^2_y(\mathbb C^{m_3}).
\tag{12}
$$

Both are therefore bounded maps into the ordinary complete source Hilbert space. The finite source cross terms have been retained in (10); no source Gram is set equal to one.

## Two-sided current

The resolvent localization identity gives exactly

$$
G[L_c,\chi]G
=[\chi,G]-G[CC^*,\chi]G.
\tag{13}
$$

Because \(\chi_{\mathscr S}\) is self-adjoint, (6) gives the full source factorization

$$
[CC^*,\chi]
=C\Delta_\chi^\sharp-\Delta_\chi C^*.
\tag{14}
$$

This cancellation retains the complete source matrix. It neither requires nor implies that \(C^*C\) is diagonal.

Let \(d=\chi-1\). Combining (9), (13), and (14) gives, initially at nonreal parameter on the graph core,

$$
\boxed{
\begin{aligned}
\mathcal E^\sharp G[L_c,\chi]G\mathcal E
={}&(d\mathcal E)^\sharp\mathcal W
-\mathcal W^\sharp(d\mathcal E)\\
&-\mathcal Z^\sharp\mathcal B
+\mathcal B^\sharp\mathcal Z.
\end{aligned}}
\tag{15}
$$

The constant parts of the first two terms cancel exactly. Multiplication by \(d\) preserves the inner weighted physical form and dual spaces. Equations (5), (11), and (12) therefore prove

$$
\boxed{
\mathcal E^\sharp G[L_c,\chi]G\mathcal E:
\mathscr X\longrightarrow\mathscr X^*
\quad\text{is bounded.}}
\tag{16}
$$

In particular the fine-to-fine entry maps \(X_{-1}^x\) to \(X_1^x\). Every fine-border and border-border entry is part of the same theorem.

The right side of (15) has separate norm-continuous selected boundary limits on the fixed chart. This follows from the uniform child-chart bounds on a compact shifted-energy interval, not from a \(\partial_\lambda G\) calculus. It defines the bounded boundary extension of the sandwiched current. An independent boundary action of the raw factor \([L_c,\chi]G\mathcal E\) on a parent source space is not asserted.

There is also a literal conic endpoint observation. Where \(d\) vanishes on the deep face and its output support satisfies \(\rho_3\gtrsim\langle y\rangle\), the displayed endpoint \(d\mathcal E\) has the total \(3/2\) output weight from (5). The multiplication \(d\) remains after \(\mathcal E\); no spatial support is assigned to the intervening \(G\) or to \(\Pi_y\). This observation still has domain (4), not the full critical total-weight domain.

## Original physical return

The relation to the parent return can be stated without replacing its physical Gram. Let \(D(z),I\) be the actual outer comparison and source embeddings, with their original cuts, and suppose their admitted identity is

$$
(H_4-z)D=I(L_c-z)+F_{\mathrm p},
\qquad
I^*D=D^\sharp I=\Gamma.
\tag{17}
$$

Let \(A\) be the original active parent source row, in common source coordinates after only admitted coisometries. If necessary, pad \(C\) by zero columns on the other parent source coordinates. Those physical columns of \(A\) then remain in the discrepancy below; they and their cross Gram are not deleted. Put

$$
K_A=H_4+AA^*,\quad G_A=(K_A-z)^{-1},\quad
M_A=1-A^*G_AA,\quad M_c=1-C^*GC.
\tag{18}
$$

Retain the actual source discrepancy and the complete column

$$
\Delta=A-IC,\qquad Q=GC,\qquad
T=1+(A^*D-C^*)Q,\qquad
\mathcal R=F_{\mathrm p}Q-\Delta M_c.
\tag{19}
$$

Direct multiplication gives

$$
(K_A-z)DQ=AT+\mathcal R,\qquad
M_AT=M_c+A^*G_A\mathcal R,
\tag{20}
$$

and the exact reflected return identity is

$$
\boxed{
T^\sharp M_AT
=M_c+
Q^\sharp\bigl[(\Gamma-1)(L_c-z)+D^\sharp F_{\mathrm p}\bigr]Q
-\mathcal R^\sharp G_A\mathcal R.
}
\tag{21}
$$

For example, \(T=M_c+A^*DQ\) and
\((L_c-z)Q=CM_c\) prove (20). Expanding \(T^\sharp M_AT\), using (20) and \(Q^\sharp C=1-M_c\), proves (21). No inverse of a finite source block is used.

The local bracket is reflected symmetric because

$$
D^\sharp F_{\mathrm p}-F_{\mathrm p}^\sharp D
=[L_c,\Gamma].
\tag{22}
$$

Thus the full cut Gram and its current are present, together with every entry of \(\Delta\).

If the comparison is localized to \(D\chi,I\chi\), keep \(A\) and \(C\) unchanged. Its exact defect and Gram are

$$
F_{\mathrm p,\chi}=F_{\mathrm p}\chi+I[L_c,\chi],
\qquad
\Gamma_\chi=\chi\Gamma\chi,\qquad
\Delta_\chi^{\mathrm p}=A-I\chi C.
\tag{23}
$$

The local bracket of (21) then becomes

$$
(\Gamma_\chi-1)(L_c-z)
+(D\chi)^\sharp F_{\mathrm p,\chi}
=\chi\bigl[\Gamma(L_c-z)+D^\sharp F_{\mathrm p}\bigr]\chi
-(L_c-z).
\tag{24}
$$

This is an exact cancellation of its explicit linear cutoff current. The complete remaining defect is nevertheless

$$
\mathcal R_\chi
=(F_{\mathrm p}\chi+I[L_c,\chi])GC
-(A-I\chi C)M_c,
\tag{25}
$$

and the return still contains
\[
-\mathcal R_\chi^\sharp G_A\mathcal R_\chi.
\]
The identities do not replace this parent inverse by the child inverse \(G\).

## Scope of the cancellation

Equation (15) supplies a bounded actual two-sided current whenever the complete child Schur algebra gives the two child resolvent legs shown there. It includes the original finite child probe and uses the true scalar-radius source mismatch. It is a useful alternative to demanding that each raw current be a parent source of weight greater than \(1/2\).

The remaining global obstruction is precise. Equation (25) contains the actual parent embedding, source discrepancy, and parent resolvent quadratic form. Establishing its required action in the total critical space needs either a source-preserving algebraic conversion to admitted forms such as (15), or an additional estimate for that parent quadratic term. The mixed-inner estimate (16) does not provide the missing polynomial \(y\)-weight, and the complete-child response cannot be assigned the conic support of its original source.

No global parent source theorem, physical kernel reconstruction, or inherited-threshold LAP is inferred from this local two-sided module.
