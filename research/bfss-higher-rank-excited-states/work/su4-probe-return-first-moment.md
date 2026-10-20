# SU(4) probe return first moment

Date: 2026-10-20. Batch: 071. Status: a critical total-weight bound for the actual finite child probe return, with the shifted child energy in a fixed compact positive interval. The proof uses the reduced derivative resolvent of the unchanged whole-band reference. All point branches remain principal coordinates. The zero-energy piece and the literal coarse-frame discrepancy are displayed separately; this note does not close the complete propagated \(\Gamma\) correction. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed reference and placement

Keep the same actual whole-band reference

$$
h=H_3+C_3C_3^*,
\qquad C_3=(C_{3,\mathrm{proper}},B_3),
\qquad L=h+T_y,
\tag{1}
$$

where \(B_3:\mathbb C^m\to\mathscr H_3\) is the prescribed finite child probe. Its columns have every required fixed child weight and graph moment. The parent probe space is \(\mathbb C^m\otimes L^2_y\), and is infinite dimensional.

Choose

$$
J_0\Subset I\Subset(0,M_{\mathrm{ref}}),\qquad
P=\sum_{e_j\in\sigma_{\mathrm p}(h)\cap I}P_j,\qquad Q=1-P.
\tag{2}
$$

These are exactly the objects of [reduced derivative resolvent](su3-positive-reference-reduced-derivative-resolvent.md). The reference, probe, and projections are fixed as the parent energy varies. Write

$$
G_Q(z)=Q(h+T_y-z)^{-1}Q.
\tag{3}
$$

Use the jointly normalized whole positive-band section and its actual full-fast dressing from [whole-band frame extraction](su4-whole-band-frame-extraction.md), equations (6)–(10). Write their dressed complement as \(Q_d(z)\). All its child radial extensions are smooth supported extensions as specified in [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (15)–(19). The reflected map is \(Q_d^\#(z)=Q_d(\bar z)^*\). The fixed child collars are retained.

Before any outer spatial multiplier is applied, these operators are translation invariant in \(y\). After Fourier transformation in \(y\), they depend on \(p\) and \(z\), through the actual full-fast inverse at parameter \(z-|p|^2/2\). No physical outer cone cutoff is moved through this inverse.

Let \(\theta\in C_c^\infty(J_0)\), \(E=\operatorname{Re}z\), and put

$$
\Theta_+(E)=\theta(E-T_y).
\tag{4}
$$

For \(E\) in the fixed bounded parent interval, its Fourier support lies in one compact \(p\)-ball. Define the actual finite-probe subblock

$$
\boxed{
T_{B,+}(z)
=C_3^*Q_d(z)\,
G_Q(z)\,\Theta_+(E)\,
Q_d^\#(z)(B_3\otimes1_y).
}
\tag{5}
$$

The scalar factor in (4) commutes with the displayed translation-invariant factors. It does not commute with a subsequently inserted spatial cutoff.

On each proper source component, use \(r_x=\langle x\rangle\) and the total weight \(\rho_s=\langle x,y\rangle\). On the probe output component put \(r_x=1\), \(\rho_s=\langle y\rangle\). Let \(X_b\) be the resulting total-weighted source Hilbert space. The result is

$$
\boxed{
T_{B,+}(z):
L^2_{-1}(y;\mathbb C^m)\longrightarrow X_{-1},
\qquad
\sup_{\substack{E\ {\rm in\ the\ fixed\ interval}\\0<|\operatorname{Im}z|\le1}}
\|T_{B,+}(z)\|<\infty .
}
\tag{6}
$$

Its selected boundaries exist in this operator norm and are locally Hölder continuous. This is a bounded coordinate correction. No positive total-weight gain or compactness is claimed.

## Actual endpoint derivative

Write \(\mathcal D_t\) and \(\mathcal Y_t\) for the actual child form and form-dual spaces with full child-radius weight \(t\). On the admitted child exterior, the whole-band comparison gives

$$
C_{3,\mathrm{proper}}=UW+E_C,\qquad
U^*U_d=1,\qquad
C_{3,\mathrm{proper}}^*Q_d=E_C^*Q_d.
\tag{7}
$$

Its arbitrary-form extraction gains \(3/2\) child powers. The finite probe output has every required fixed extraction weight. The smooth fixed inner collars in (7) have bounded child radius and satisfy every fixed weighted bound needed here. Thus, with

$$
\mathcal E(p,z)=C_3^*Q_d(p,z),\qquad
\mathcal S(p,z)=Q_d^\#(p,z)B_3,
\tag{8}
$$

one has, at the weights used below,

$$
\begin{aligned}
\mathcal E(p,z)&:\mathcal D_t\longrightarrow
\mathscr C_{3,t+3/2},\\
\mathcal S(p,z)&:\mathbb C^m\longrightarrow\mathcal Y_N
\quad\text{for every prescribed finite }N.
\end{aligned}
\tag{9}
$$

Here \(\mathscr C_{3,t}\) denotes the child source space with weight \(r_x^t\), including the finite probe coordinate. In particular, (9) is an inner-radius statement, not yet a total-weight estimate.

The corresponding first \(p\) derivatives have the same bounds. This follows from the actual inverse, rather than from formal differentiation of (9). Indeed, before finite-band restriction, the single exterior full-fast inverse and complementary source are

$$
\begin{aligned}
R_{\mathrm f}(p,z)
&=(H_{Q_{\mathrm f}}+|p|^2/2-z)^{-1},\\
\mathcal B&=Q_{\mathrm f}(H_3-z)J,\\
V(p,z)&=-R_{\mathrm f}(p,z)\mathcal B.
\end{aligned}
\tag{10}
$$

The \(zJ\) term in \(\mathcal B\) vanishes under \(Q_{\mathrm f}\); \(\mathcal B\) is independent of \(p,z\). This is the full fast complement, not the complement of a finite positive leaf. Its established coercivity is \(H_{Q_{\mathrm f}}\ge c r_x\) after the fixed exterior enlargement. Consequently

$$
\partial_{p_k}R_{\mathrm f}=-p_kR_{\mathrm f}^2,\qquad
\partial_{p_k}V
=p_kR_{\mathrm f}^2\mathcal B
=-p_kR_{\mathrm f}V .
\tag{11}
$$

For bounded \(p\), the extra gapped inverse preserves every fixed weight and form placement in (9), with the established radial off-diagonal bounds. The output cutoff and finite-band normalization in \(U_d=U+\kappa VA_{\mathscr E}\) are independent of \(p\). Hence \(\partial_pQ_d\) preserves those same fixed weighted placements. Differentiating the exact identity (7) gives

$$
\partial_p\mathcal E=E_C^*\partial_pQ_d
\tag{12}
$$

on the exterior, so its \(3/2\) extraction gain is retained. The reflected statement and the actual probe moments give the assertion for \(\partial_p\mathcal S\). The fixed smooth child collars remain in this calculation. The weighted gapped resolvent identity also gives norm continuity for these endpoint maps up to both real boundaries.

## Reduced symbol estimate

For \(\lambda=z-|p|^2/2\), set

$$
R_Q(\lambda)=Q(h-\lambda)^{-1}Q,\qquad
m(p,z)=\theta(E-|p|^2/2)\,
\mathcal E(p,z)R_Q(\lambda)\mathcal S(p,z).
\tag{13}
$$

This is the Fourier symbol of (5). The reduced ordinary LAP on \(J_0\) gives

$$
R_Q(\lambda):\mathcal Y_{3/2}\longrightarrow\mathcal D_{-3/2}.
\tag{14}
$$

For completeness, (14) follows from the same reduced conjugate and physical conversion used in the 070 note: its equation (19), with conjugate exponent \(s=1\), and the ordinary Mourre LAP \(s>1/2\), followed by its wider spectral factors in equations (21)–(22). This uses no weighted boundedness of the exact projection \(Q\) by itself.

Combining (9) and (14) proves

$$
\sup_{p,z}\|m(p,z)\|_{\mathbb C^m\to\mathscr C_3}<\infty.
\tag{15}
$$

Differentiate (13) at fixed \(z\). The cutoff term and both endpoint terms have the same unweighted bound, by (9), (12), and (14). The only derivative of the reduced resolvent is

$$
\partial_{p_k}R_Q(z-|p|^2/2)
=-p_kQ(h-z+|p|^2/2)^{-2}Q.
\tag{16}
$$

For \(0<\epsilon<1/4\), the actual 070 estimate is

$$
Q(h-\lambda)^{-2}Q:
\mathcal Y_{5/2}\longrightarrow\mathcal D_{-(5/2-\epsilon)}.
\tag{17}
$$

The right endpoint in (9) supplies its full \(5/2\) input weight. The left extraction adds \(3/2\), leaving source weight \(-1+\epsilon\). Therefore

$$
\boxed{
\sup_{p,z}
\|r_x^{-1+\epsilon}\partial_{p_k}m(p,z)\|
_{\mathbb C^m\to\mathscr C_3}<\infty .
}
\tag{18}
$$

Both (15) and (18) have selected norm boundaries and local Hölder continuity uniformly on the compact \(p\)-support. The reduced estimates include all actual atoms in \(J_0\); their exact pole contribution has been removed only into the separate coordinates below.

## Critical total weight

There is an elementary total-weight consequence of (15)–(18). For \(c\in L^2_{-1}(y;\mathbb C^m)\), write exactly

$$
c=v_0+\sum_{k=1}^9y_kv_k,\qquad
v_0=\frac{c}{\langle y\rangle^2},\qquad
v_k=\frac{y_kc}{\langle y\rangle^2}.
\tag{19}
$$

Every \(v_k\) is in unweighted \(L^2_y\), and the sum of their squared norms is bounded by a fixed multiple of \(\|\langle y\rangle^{-1}c\|^2\). With the Fourier convention \(\widehat{yf}=i\partial_p\widehat f\), one has

$$
\operatorname{Op}(m)(y_kv_k)
=y_k\operatorname{Op}(m)v_k
-i\operatorname{Op}(\partial_{p_k}m)v_k.
\tag{20}
$$

The multiplier \(\rho_s^{-1}y_k\) is bounded by one. Moreover, component by component,

$$
\rho_s^{-1}\le r_x^{-1}\le r_x^{-1+\epsilon}.
\tag{21}
$$

Plancherel, (15), (18), and (19) consequently bound every term of \(\rho_s^{-1}T_{B,+}c\). This proves (6), initially on smooth compact inputs and then by density. The same argument applied to differences of the symbols proves the asserted norm boundary and continuity statement.

The comparison in (21) is the point at which the actual total source weight enters. It requires neither an inner-to-outer weight substitution nor a restriction to a comparable cone. The result can subsequently be multiplied on the source output by any bounded scalar source cutoff, in its literal position.

## Retained point coordinate

The exact decomposition is

$$
(h+T_y-z)^{-1}
=G_Q(z)+\sum_jJ_j(e_j+T_y-z)^{-1}J_j^*,
\qquad P_j=J_jJ_j^*.
\tag{22}
$$

For the same probe input, the point part of the positive-cap return is represented by

$$
\begin{aligned}
(e_j+T_y-z)t_j
&=\Theta_+(E)J_j^*Q_d^\#(z)(B_3\otimes1_y)c,\\
\text{source output}
&=C_3^*Q_d(z)J_jt_j.
\end{aligned}
\tag{23}
$$

The \(t_j\) remain principal unknowns. Equation (23) makes no claim that a free selected inverse maps its negative-weight forcing to a permissible output. Its coefficients and all cross-source couplings remain those of [point-branch source border](su4-point-branch-source-border.md). No positive spatial moment of a modified-child eigenvector is used in (6).

## Remaining placement

The full propagated coordinate uses

$$
\Gamma_a=A^*D_a-q_aC_3^*,\qquad
q_b^*\Gamma_aQ_d
=\bigl(C_3^*G_{ba}-\delta_{ba}C_3^*\bigr)Q_d,
\qquad G_{ba}=I_b^*D_a.
\tag{24}
$$

For any actual bounded scalar source multiplier \(W_{ba}\), define the literal discrepancy

$$
\Delta_{ba}=C_3^*G_{ba}-W_{ba}C_3^*.
\tag{25}
$$

Then its positive-cap probe contribution is exactly

$$
\boxed{
(W_{ba}-\delta_{ba})T_{B,+}
+\Delta_{ba}Q_dG_Q\Theta_+Q_d^\#(B_3\otimes1_y).
}
\tag{26}
$$

The first term has (6) whenever \(W_{ba}\) preserves the total source weight. The second retains its actual physical order. Equations (7)–(18) do not supply the corresponding extraction and first-moment estimates for this \(\Delta_{ba}\). In particular, an aggregate source coisometry is not a replacement for the literal \(q_a\) or \(G_{ba}\).

Finally, (4) only covers a compact positive shifted-child interval. A partition near shifted energy zero leaves the exact term

$$
C_3^*Q_d\,G_Q(z)\,\Theta_0(E)\,
Q_d^\#(B_3\otimes1_y).
\tag{27}
$$

The established zero reduced LAP supplies an ordinary resolvent estimate; it has not supplied (17) uniformly through zero. The low-energy current estimate has two energy-localized current endpoints, whereas (27) has the literal endpoint \(Q_d^\#B_3\). No identity equating those placements has been established. If the actual \(h\) has a ground projection, its \(T_y-z\) branch must also remain as an exact principal coordinate. Compact momentum regions separated from shifted energy zero admit the corresponding elementary gapped argument; this does not settle the remaining large-momentum and zero-energy assembly.

Thus (6) closes the actual finite-probe positive-band subblock on the critical total weights. It does not assert the full \(\Gamma Q_dG_QQ_d^\#E_{\mathrm{reg}}\) estimate, the corresponding full \(F_3\) source endpoint, or invertibility of the complete principal system.
