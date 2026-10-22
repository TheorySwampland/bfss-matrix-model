# SU(4) double zero probe return

Date: 2026-10-22. Batch: 075. Status: both literal endpoints of the low probe return admit an actual zero-inverse factor, a positive spatial moment below one half and a homogeneous-conjugate graph strictly above one. The left endpoint retains the complete infinite source space. An exact identity separates two analytic terms from a return with an explicit squared shifted-energy factor. The required normalized positive-boundary current control remains separate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Literal endpoint

Keep the unchanged whole-band reference, source and ground complement:
\[
h=H_3+C_3C_3^*,\qquad
N=\mathbf1_{\{0\}}(h),\qquad Q_h=1-N.
\]
Use the actual reflected dressing, with every original cutoff, and set

$$
E(\lambda)=C_3^*Q_d(\lambda),\qquad
S(\lambda)=Q_d^\#(\lambda)B_3,\qquad
R_h(\lambda)=Q_h(h-\lambda)^{-1}Q_h.
\tag{1}
$$

Reflection means \(T^\#(\lambda)=T(\bar\lambda)^*\). The fast-parameter families are holomorphic on a fixed disk about zero. Restrict the positive real interval to the already established atom-free zero window; positive point coordinates outside it remain unchanged.

The actual original-row calculation of [original opening cut overlap](su3-original-opening-cut-overlap.md) gives the two-power endpoint placement
\[
E(\lambda):\mathcal D_t\longrightarrow\mathscr C_{3,t+2},
\]
including the same placement for every fixed fast-parameter derivative. Indeed its intrinsic whole-band part is annihilated by \(U^*Q_d=0\); the remaining original column discrepancy has two Hilbert powers. Fixed inner-recut differences retain their bounded-radius extraction terms. This argument uses the form-graph bound on \(Q_d\), not unrestricted Hilbert boundedness.

Choose

$$
0<a<\frac12,\qquad
E_a(\lambda)=r_x^{-a}E(\lambda),\qquad
L_a(\lambda)=h^{-1}Q_hE_a^\#(\lambda),\qquad
Z(\lambda)=h^{-1}Q_hS(\lambda).
\tag{2}
$$

Here \(r_x\) is the actual source radius on each proper child row and is one on the finite probe row. The complete source Hilbert space of \(L_a\) is not made finite dimensional.

The known finite column satisfies
\[
hZ=Q_hS,\qquad Z\in\mathcal H_q,\qquad
\rho^{q+1}Q_3Z\in L^2,\qquad 0\le q<1/2.
\]
We now establish the corresponding statements for the literal left column in (2).

## Zero inverse on a form source

The actual [zero inverse column](su3-penalty-zero-inverse-column.md), equation (10), proves
\[
h^{-1}Q_h:\mathcal H_2\longrightarrow\mathcal D_0.
\]
Adjunction first defines \(h^{-1}Q_h:\mathcal H_0\to\mathcal H_{-2}\). Its distributional equation is \(hu=Q_hf\).

The weighted charge estimate with \(\rho^{-2}\), including the actual bounded conjugate \(\rho^{-2}C_3C_3^*\rho^2\), gives
\[
h^{-1}Q_h:\mathcal H_0\longrightarrow\mathcal D_{-2}.
\]
This is the same weighted energy passage used in the squared-inverse part of the cited note. All limits can first be taken with negative spectral regularization; the closed charge graph identifies the distributional limit.

Adjunction therefore supplies \(h^{-1}Q_h:\mathcal Y_2\to\mathcal H_0\). For this output, \(hu=Q_hf\in\mathcal Y_0\). The ordinary coercive inverse of \(h+1\) applied to
\[
(h+1)u=Q_hf+u
\]
upgrades it to the unweighted first form domain. Consequently

$$
\boxed{
h^{-1}Q_h:\mathcal Y_2\longrightarrow\mathcal D_0
\quad\text{bounded}.
}
\tag{3}
$$

It is the bounded extension of the same zero inverse. Its range is orthogonal to \(N\), and its equation retains the actual projection \(Q_h\).

The endpoint in (1) has the reflected placement

$$
E_a^\#(\lambda):
\mathscr C_3\longrightarrow\mathcal Y_{a+2}.
\tag{4}
$$

Since \(a>0\), equations (3)–(4) already define \(L_a\) as a bounded map into \(\mathcal D_0\). No positive real-boundary inverse is used in this definition.

## Positive weighted left output

Fix

$$
0\le q<a<\frac12.
\tag{5}
$$

The exterior weighted zero inverse of the unchanged \(h\) was proved in [penalty radial weight defect](su3-penalty-radial-weight-defect.md), equations (12)–(13). Its source space is \(\mathfrak W_{q+2}^h=(\mathfrak Z_{-q-2}^h)^*\), and its output controls \(\rho^qu\) and \(\rho^{q+1}Q_3u\).

The source in (4) belongs to this exterior source space. Indeed, the weighted exterior graph \(\mathfrak Z_{-q-2}^h\) controls physical mass at weight \(-q-2\) and charge at weight \(-q-1\); it therefore embeds continuously into \(\mathcal D_{-a-2}\). Thus
\[
\mathcal Y_{a+2}\subset\mathfrak W_{q+2}^h.
\]
The ground term must also be kept:
\[
Q_hE_a^\#=E_a^\#-NE_a^\#.
\]
Its finite coefficient is bounded, and its physical range has every weight strictly below \(5/2\), because \(\ker h\subset\ker H_3\). In particular \(NE_a^\#\in\mathcal H_{q+2}\) under (5).

Let \(u=L_a(\lambda)\xi\), initially given by (3). Localize it with the fixed radial cutoff used in the 074 zero construction. The exact current is
\[
[h,\zeta]u=[H_3,\zeta]u+[C_3C_3^*,\zeta]u.
\]
The first term is locally square integrable. The proper-source part of the second has bounded physical output support because its kernel preserves a center and both physical radii are comparable to that center radius. The finite-probe part has all required moments. These are the original currents; none is deleted before applying the exterior inverse.

The resulting equation has right side in \(\mathfrak W_{q+2}^h\). The unweighted form solution belongs initially to the common exterior homogeneous form. Uniqueness and compatibility of the weighted inverses therefore give

$$
\boxed{
L_a(\lambda):
\mathscr C_3\longrightarrow\mathcal H_q,\qquad
\rho^{q+1}Q_3L_a(\lambda)\in\mathcal B,
\qquad 0\le q<a<\frac12.
}
\tag{6}
$$

The estimates are uniform on a smaller closed fast-parameter disk and hold for every prescribed finite parameter derivative. The same argument proves holomorphy in the stated weighted norms. It does not require compactness of the source unit ball.

Together with the actual finite-column theorem, we now have

$$
\boxed{
T(\lambda)=L_a(\lambda)\ \text{or}\ Z(\lambda):
\quad
T\in\mathcal B(\text{its source},\mathcal H_q),\qquad
\rho^{q+1}Q_3T\in\mathcal B,
\quad 0\le q<a<\frac12.
}
\tag{7}
$$

For \(Z\) alone, every \(q<1/2\) is available. All ground terms remain in the forcing used to establish (7).

## Actual conjugate graph

Let \(A=A_{\mathrm{hom}}\) be the fixed self-adjoint homogeneous conjugate built for the original child, with its original energy filter and ground subtraction. The [weighted generator power](su3-homogeneous-generator-weighted-power.md) theorem applies the actual original-support estimate to precisely the weighted charge hypothesis in (7). It gives

$$
\rho^qAT(\lambda)\in\mathcal B,\qquad
T(\lambda)\in D(A),
\tag{8}
$$

for both columns, with the domain assertion obtained by physical core approximation.

The same theorem has the bounded spatial comparison
\[
\langle A\rangle^q\rho^{-q}\in\mathcal B.
\]
Apply it to \(AT\in\mathcal H_q\). Spectral calculus for the self-adjoint \(A\), without commuting it through \(h\), gives

$$
\boxed{
\langle A\rangle^{1+q}T(\lambda)\in\mathcal B,
\qquad
0\le q<a<\frac12.
}
\tag{9}
$$

The source graph is strictly above one when \(q>0\). Equation (9) is an actual domain and norm bound for these columns. It does not identify \(A_{\mathrm{hom}}\) with a geometric conjugate used in a different fixed positive-energy chart, or prove uniform normalized-current bounds for \(h\).

There is also actual inverse-energy control of their conjugate images. The critical zero factor and its interpolation give
\[
h^{-q/2}Q_h\rho^{-q}\in\mathcal B,\qquad 0\le q\le1.
\]
Using (7)–(8) in the literal order proves

$$
\boxed{
h^{-q/2}Q_hT(\lambda)\in\mathcal B,\qquad
h^{-q/2}Q_hAT(\lambda)\in\mathcal B,
\qquad 0\le q<a<\frac12.
}
\tag{10}
$$

The \(Q_h\) placement is retained. No assertion that a general conjugate preserves the modified ground complement is needed. In particular, for \(P_\delta=\mathbf1_{(0,\delta]}(h)\),

$$
\|P_\delta T(\lambda)\|
+\|P_\delta AT(\lambda)\|
\le C_q\delta^{q/2}.
\tag{11}
$$

This is not an estimate for \(AP_\delta T\). Its difference from the second term in (11) contains the actual spectral-cutoff commutator.

## Exact two-factor identity

For nonreal \(\lambda\), the return with the chosen output source weight is

$$
F_a(\lambda)=E_a(\lambda)R_h(\lambda)S(\lambda).
\tag{12}
$$

The zero factors obey
\[
Q_hS=hZ,\qquad
L_a^\#=E_aQ_hh^{-1}.
\]
Their closed-operator placements, initially on the ordinary resolvent domain, give

$$
F_a(\lambda)
=L_a^\#(\lambda)\,h^2R_h(\lambda)\,Z(\lambda).
\tag{13}
$$

The scalar spectral identity \(t^2/(t-\lambda)=t+\lambda+\lambda^2/(t-\lambda)\) therefore proves exactly

$$
\boxed{
F_a(\lambda)
=E_a(\lambda)Z(\lambda)
+\lambda L_a^\#(\lambda)Z(\lambda)
+\lambda^2L_a^\#(\lambda)R_h(\lambda)Z(\lambda).
}
\tag{14}
$$

The middle term is the actual weighted squared-zero-inverse pairing \( \lambda E_a h^{-2}Q_hS\). It is not another copy of the first zero-inverse pairing.

The first two terms in (14) are holomorphic in their displayed parameter-dependent endpoints. Thus, with
\[
P_a(\lambda)
=E_a(\lambda)Z(\lambda)
+\lambda L_a^\#(\lambda)Z(\lambda),
\]
one has the exact separation

$$
F_a(\lambda)
=P_a(\lambda)
+\lambda^2L_a^\#(\lambda)R_h(\lambda)Z(\lambda),
\tag{15}
$$

and only the usual Taylor statement
\[
P_a(\lambda)=P_a(0)+\lambda P_a'(0)+O(|\lambda|^2).
\]
The parameter-dependent analytic terms are not replaced by a constant affine function before that remainder is kept.

On a positive shell \(\lambda=\delta z\), the remaining term has the exact normalization

$$
\lambda^2L_a^\#R_h(\lambda)Z
=\delta z^2\,L_a^\#
Q_h(h/\delta-z)^{-1}Q_hZ.
\tag{16}
$$

Thus the actual remainder has one explicit shell power after the resolvent is normalized. This algebra uses both zero-inverse endpoints and keeps the full modified child, all source cross couplings and the same finite probe.

## Remaining normalized placement

The columns in (9) have precisely stated conjugate graphs. A quantitative normalized boundary theorem is still required for the actual \(h/\delta\) and a compatible self-adjoint conjugate. No Hölder exponent is inferred from the graph order alone, and no sharp exponent is attributed here to the older higher-resolvent theorem used on fixed positive charts.

In particular, (11) does not authorize moving \(A\) through a shrinking spectral factor. For a smooth shell cutoff \(\chi_\delta(h)\), the exact remaining term is

$$
A\chi_\delta(h)T
=\chi_\delta(h)AT+[A,\chi_\delta(h)]T.
\tag{17}
$$

The first summand has the spectral control in (11). The second requires the literal normalized \(h\)-current and its regularity; neither a low-spectral mass estimate nor the bounded first graph of \(T\) supplies it. Likewise (10) does not identify \(Ah^{-\eta}T\) with \(h^{-\eta}AT\).

Equations (6), (9)–(10) and (14)–(16) are the completed source-specific statements. They reduce the remaining issue to a normalized first-resolvent placement with concrete actual endpoints. They do not yet prove a positive-axis exponent \(\alpha>1/2\) through zero or a dyadic derivative growth exponent below \(1/2\). The ground free-center coordinate and every previously retained positive point coordinate remain principal.
