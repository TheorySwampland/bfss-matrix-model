# SU(4) on-shell old fast current

Date: 2026-10-23. Batch: 091. Status: the genuine inner-fast part of the independently propagated old regular field has source weight \(3/2\) on an original comparable refinement neck, hence is compact into the critical source weight one. This includes the on-shell child sector. The proof uses the actual local regular source, the complete original penalty identity, and a normal-gap estimate on the supplied old field. It does not give that gap to the unpenalized retained fine continuum or infer positive weight for the full old residual. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Independent old graph

Keep the original products and complete source:

$$
L=H_3+T_y,\qquad
K=L+V_3,\qquad
V_3=C_3C_3^*,\qquad
C_3=(C_{\rm p},B_3).
\tag{1}
$$

The field to be estimated is the actual regular response

$$
u_0(z)=G_K(z)r_0(z),\qquad
r_0=B_3c-\sqrt\gamma F_{3,y}(z)f_{\rm o}.
\tag{2}
$$

The full old pencil still has
\[
\beta_{\rm o}=A_{3,y}(f_{\rm o},c),\qquad
U_{\rm o}=u_0+\sqrt\gamma P_{3,y}f_{\rm o},\qquad
r_{\rm o}=\beta_{\rm o}-C_3^*U_{\rm o}.
\]
Neither \(u_0\) nor \(r_0\) is replaced by the massive completion \(U_{\rm o}\) or its unpenalized source \(C_3r_{\rm o}\).

Use the supplied graph norm

$$
\mathfrak N=
\|u_0\|_{\mathcal V^y_{-1}}
+\|f_{\rm o}\|_{L^2_{-1}(x,y)}
+\|c\|_{L^2_{-1}(y)}.
\tag{3}
$$

Here \(\mathcal V^y_{-1}\) has the outer weight \(\langle y\rangle^{-1}\) and the complete \(H_3+T_y\) charge form. The proper source has its negative total radius \(\langle x,y\rangle^{-1}\). The [old source graph completion](su4-old-source-graph-completion.md) bounds the last two terms from the admitted normalized coefficient, old response and full old residual in their original mixed graphs. It requires no positive placement of \(r_{\rm o}\).

Let \(m(T_y)\) be a smooth compact multiplier supported in an admitted shifted child chart for the original \(P_{3,y},F_{3,y}\). It may contain either original own-outer cap, with the same cap acting on every proper and probe coordinate. The chart may meet the spectrum of \(h_3=H_3+V_3\); no negative shifted-energy gap is assumed. A finite collection of such multipliers covers any fixed compact admitted on-shell outer region. Define

$$
v=m(T_y)u_0,\qquad
r=m(T_y)r_0.
\tag{4}
$$

The smooth cap preserves the supplied outer graph. It commutes with \(K,V_3\), and every spectator lift before a spatial cutoff is inserted. Consequently
\[
(L-z)v=r-V_3v
\]
is the original equation on this cap. Every later neck or padding stays to the left of \(m\).

## Local regular source

Write \(\rho_3=\langle X_3\rangle\), \(r_y=\langle y\rangle\), and use mixed form spaces
\[
\mathcal V_{a,b}=\{w:\rho_3^a r_y^b w\in D((L+1)^{1/2})\},
\qquad
\mathcal Y_{a,b}=(\mathcal V_{-a,-b})^*.
\]
For every fixed \(1<q<3/2\), the actual source obeys

$$
\boxed{
\|r\|_{\mathcal Y_{q,-1}}
\le C_{m,q}\bigl(
\|f_{\rm o}\|_{L^2_{-1}(x,y)}
+\|c\|_{L^2_{-1}(y)}
\bigr).
}
\tag{5}
$$

This is a source estimate before the complete child inverse. Its proof is the total-to-mixed source argument in [elliptic old continuous current](su4-elliptic-old-continuous-current.md), equation (10), with no use of that note's elliptic resolvent estimate.

In detail, the normalized source has
\[
F_3(\lambda):L^2_b(x)\longrightarrow\mathcal Y_{3,b+5/2}.
\]
Its first fixed parameter derivatives have the same placement on the admitted compact chart. They differentiate only the actual massive and genuine-fast factors, whose denominators remain separated from zero; no derivative of \(G_K\) is used. For \(r_x=\langle x\rangle\), the exact split
\[
f_{\rm o}=r_xf_x+r_yf_y,\qquad
f_x=\frac{r_xf_{\rm o}}{r_x^2+r_y^2},\qquad
f_y=\frac{r_yf_{\rm o}}{r_x^2+r_y^2}
\]
has \(\|f_x\|+\|f_y\|\le C\|f_{\rm o}\|_{L^2_{-1}(x,y)}\). The \(r_x\) term uses the source gain at \(b=-1\); the \(r_y\) term uses the first spectator multiplier derivative to bound \(r_y^{-1}mF_{3,y}r_y\). The probe has the required fixed child moments. These statements include the represented form-dual charge terms.

Choose an original padded \(31\to211\) refinement tube with inner center \(x\), complete terminal child \(H_2\), and

$$
\rho_3\asymp |x|\asymp r_y\asymp R,\qquad
|B_2|\le\epsilon |x|.
\tag{6}
$$

All constants and strict tube margins are fixed. A scalar padding \(\tau\) is one near the physical neck current and its derivative support, and is supported on a larger tube satisfying (6). Its slow derivatives have size \(O(R^{-1})\). Its original fast and potential-gate derivatives stay on their coercive collars. On this support the mixed weight in (5) is \(R^{q-1}\). Thus

$$
\boxed{
\|\tau r\|_{\mathcal Y^{\rm total}_{q-1}}
\le C\mathfrak N,\qquad q-1>0.
}
\tag{7}
$$

This is only a localized positive source. The full \(r_0\), and especially \(C_3r_{\rm o}\), have not been assigned that weight.

## Complete penalty in the fast slot

Let \(J\) be the original inner full-fast section on the padded tube, with the entire \(H_2\) retained. Set
\[
P=JJ^*,\qquad Q=1-P.
\]
These are the genuine normal projection and its complement, constructed before restricting any positive child band. The principal retained operator is \(H_2+T_x+T_y\).

The exact original penalty identity from [inverse probe opening moment](su3-inverse-probe-opening-moment.md), equation (4), is

$$
C_{\rm p}C_{\rm p}^*=\gamma II^*+K_4,\qquad
K_4:\mathcal H_{3,b}\longrightarrow\mathcal H_{3,b+4}.
\tag{8}
$$

The direct sum of the intrinsic proper openings is understood in \(I\). This is an identity for the unchanged physical penalty; the original source Gram and its cross entries are not replaced by an identity. The positive-band normalization, all fixed collars and the original cut discrepancies are included in \(K_4\).

On the matching proper tube, the intrinsic column has the form \(I=J A_{\mathscr E}\), with its original finite positive-band multiplier and inner radial cutoff. The padding can be chosen slow on the support of the complete section kernel, with each fast factor equal to one there. It follows exactly for this matching column that
\[
Q\tau I=0.
\]
Other proper columns are not deleted. On the selected strict tube their different positive child profile lies on an incompatible internal-neck tail; its fixed moments give every required output power. Equivalently, retain those terms as the corresponding rapidly decreasing off-tube part of the full intrinsic sum in (8).

The probe term is \(B_3B_3^*\) with its actual child moments. Since \(v\) has the outer graph in (3), it has an unweighted child Hilbert norm with outer weight minus one. The \(b=0\) case of (8) therefore gives
\[
\rho_3^4r_y^{-1}K_4v\in L^2.
\]
The same statement, or a stronger fixed moment, holds for the probe and the off-tube proper terms. On (6), multiplication by \(Q\tau\) preserves the corresponding weights. Consequently the entire projected penalty has

$$
\boxed{
\|Q\tau V_3v\|_{\mathcal H^{\rm total}_{3}}
\le C\|v\|_{\mathcal H^y_{-1}}
\le C\mathfrak N.
}
\tag{9}
$$

The exponent three is more than is needed. It is the four inner powers minus the supplied outer negative power on the comparable support. In particular (9) is not an estimate of \(V_3v\) before \(Q\tau\); its persistent retained positive-band term remains in the principal equation.

## Actual normal equation

Define the actual localized components

$$
a=J^*\tau v,\qquad g=Q\tau v.
\tag{10}
$$

Both use the original cap and cutoff order. Let \(D_{\rm f}=QLQ\) be the closed minimal fast form on the larger tube and \(M=QLJ\) its complete retained-to-fast block. Applying the original equation to \(\tau v=Ja+g\) gives

$$
\boxed{
(D_{\rm f}-z)g
=Q\tau r-Q\tau V_3v+Q[L,\tau]v-Ma.
}
\tag{11}
$$

This is an a priori equation for the already selected field (2). It introduces no independent child or row boundary inverse.

The complete cutoff form estimate is
\[
[L,\tau]:\mathcal V^{\rm total}_{-1}\longrightarrow
\mathcal Y^{\rm total}_0.
\]
For the slow part this follows from its \(R^{-1}\) charge symbol. For a bounded gate derivative, the actual quadratic coercive collar controls one radius on the input in the first charge-product term and on the test in the second. This is the two-leg argument of [coupled fast source gain](su4-coupled-fast-source-gain.md), equation (7), now applied to the old complete child product. The original outer norm in (3) controls the needed total graph on the larger comparable support.

The same full-child charge-block calculation gives

$$
M:\mathcal V^{\rm ret}_{-1}\longrightarrow
\mathcal Y^{\rm f}_0.
\tag{12}
$$

Its annular form norm is \(O(R^{-1})\): the retained/fast charge blocks have the \(R^{-3/2}\) charge coefficient and \(R^{-1}\) Hilbert coefficient, and the genuine fast gap pays the test Hilbert factor. The terminal \(H_2\), every angular type and the spectator derivatives remain in the retained form. The actual section extraction puts \(a\) in that critical graph.

Equations (7), (9) and (12) put every term on the right of (11) in \(\mathcal Y^{\rm f}_0\), bounded by \(C\mathfrak N\). The genuine inner normal gap is \(c|x|\), hence \(cR\) on (6), after the original fixed exterior enlargement. Its coercive form estimate gives

$$
\boxed{
\|g\|_{\mathcal V^{\rm f}_0}
+\|g\|_{\mathcal H^{\rm total}_{1/2}}
\le C\mathfrak N.
}
\tag{13}
$$

There is no hidden initial unweighted assumption in this use of the gap. Initially \(g\) has the negative graph inherited from \(v\). Insert a slow outer cutoff at radius \(T\), commuting with \(Q\). Its extra current has \(\mathcal Y^{\rm f}_0\) norm bounded by the critical graph tail of \(g\), because its derivative is \(O(T^{-1})\); that tail tends to zero. The compactly supported fields satisfy the coercive estimate uniformly. Weak lower semicontinuity and the fixed local form limit then give (13). This also specifies the minimal-form domain at infinity.

No positivity of a finite-leaf complement is used. A vector in the retained ground space or continuum of \(H_2\) belongs to \(P\), not to the gapped \(Q\) in (10).

## Endpoint physical current

Let \(\chi\) be the original homogeneous comparable-neck multiplier and \(J_{\rm o}\) the unchanged outer physical embedding. The literal fast contribution is

$$
\Phi_{\rm f}(z)=J_{\rm o}[L,\chi]g
=J_{\rm o}[L,\chi]Q\tau m(T_y)u_0(z).
\tag{14}
$$

The normal-contact estimate for an original homogeneous scalar current is
\[
[L,\chi]Q:\mathcal H^{\rm total}_b
\longrightarrow\mathcal Y^{\rm total}_{b+1}.
\]
This is the inner version of [physical fast incidence source](su4-physical-fast-incidence-source.md), equation (10). Its leading retained derivative is killed by \(QJ=0\); the remaining slow coefficient variation and normal coefficient are \(O(R^{-2}|Y|)\). The actual normal moments and the genuine-fast test gap pay the ordinary kinetic factors. Thus the estimate is Hilbert-to-form-dual and does not require an unweighted derivative of the fast input.

Apply it to (13), keeping the actual outer lift in its source slot:

$$
\boxed{
\|\Phi_{\rm f}(z)\|_{\mathcal Y_{4,3/2}}
\le C\mathfrak N.
}
\tag{15}
$$

The current is compact into \(\mathcal Y_{4,t}\) for each \(t<3/2\), in particular into \(\mathcal Y_{4,1}\), on the actual old solution graph with norm (3). The exterior tail is \(O(R^{t-3/2})\). Locally, (13) bounds the full charge form, and local Rellich followed by the Hilbert-to-form-dual current factorization gives compactness. The finite padded physical embeddings preserve this local factorization.

For bounded actual same-side families with weakly convergent old graphs and source coordinates, the current therefore converges strongly in \(\mathcal Y_{4,1}\). Its limit has the original selected meaning inherited from \(u_0\). The strict physical reference can propagate it on that side, and an admitted coarse extraction gives the weight-one domain of the complete product inverse. No separate optical zero is assigned to \(\Phi_{\rm f}\), and no bound for \(G_K:X_{-1}\to\mathcal V^y_{-1}\) is inferred.

## Remaining retained term

Keep the original finite \(H_3\) point projection \(P_M\) and \(Q_M=1-P_M\). Since \(\tau=1\) near the current and its derivative support, the exact decomposition is

$$
J_{\rm o}[L,\chi]Q_Mm u_0
=J_{\rm o}[L,\chi]J a
+\Phi_{\rm f}
-J_{\rm o}[L,\chi]P_Mm u_0.
\tag{16}
$$

The point term has its already proved stronger placement from [old point difference source](su4-old-point-difference-source.md). Equation (16) does not commute \(Q_M\) through \(P\), \(G_K\), a source column or a physical cutoff. It expresses the remaining original continuous current using the complete retained coefficient \(a\), rather than calling that coefficient fast.

The independent difference is still \(\Delta_N=u_0-\pi_N\alpha_c\). Its global coherent companion retains the original assembled current and both residuals:
\[
(L-z)(\Delta_N+v_{\rm f}+h_N)
=C_3r_{\rm o}-E_NAr_a-E_NI_{\rm phys}r_s
-(LE_N-E_NH_4)u,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f).
\]
No entry of \(M_d\), the source Gram or the old/global matching equation has been removed in obtaining (15).

The new endpoint estimate closes the genuine inner-fast part of the old on-shell continuous current. The retained \(H_2+T_{18}\) contribution in (16) remains principal, including its unpenalized ground and continuum. The companion [on-shell source moment current](su4-on-shell-source-moment-current.md) identifies the actual source moment and contact terms left by a characteristic outgoing cancellation; it does not supply an extra moment for this retained field. The whole continuous current and the full physical source remain open.
