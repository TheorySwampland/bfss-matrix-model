# SU(4) global incidence residual

Date: 2026-10-23. Batch: 079. Status: the actual global retained equation determines original-cut incidence through a gapped auxiliary equation, without first applying a physical or product threshold inverse. This gives a canonical coherent correction, an exact overlap relation for the complete unpenalized child coefficient, and an explicit residual comparing that coefficient with the independently propagated deep field. The kinetic connection, differentiated overlap Gram and complete source metric remain present. An additional actual fast-test estimate gives a source weight of three halves for the critical fast neck current. Positivity of the last comparison residual and its selected boundary range are not inferred from the algebra. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original lifted operator

Use the unchanged physical construction of [physical partition Feshbach assembly](su4-physical-partition-feshbach.md) and [coherent regular response](su4-coherent-regular-response.md). In its notation,

$$
U=\mathsf U_\chi,\qquad C=UU^*,\qquad
P=\mathsf P,\qquad Q=1-P,\qquad
A_\chi=UA=a+d,
\quad a=PA_\chi,\quad d=QA_\chi.
\tag{1}
$$

The original scalar physical partition satisfies \(\sum_a\chi_a^2=1\). Its exact chart, density and Clifford transports are included. The projection \(C\) expresses physical coherence; \(P\) is the direct sum of complete-child fast-vacuum projections, with the full physical core retained. They need not commute.

The lifted reference and its actual block matrix are

$$
\mathbb K_\chi\simeq K_A\oplus H_\perp,
\qquad K_A=H_4+AA^*,\qquad H_\perp\ge\gamma>M+1,
$$

$$
\mathbb K_\chi-z=
\begin{pmatrix}
A_0(z)+aa^*&B_A\\
B_A^*&D_{\mathrm f}+dd^*-z
\end{pmatrix},\qquad B_A=B+ad^*.
\tag{2}
$$

The constant auxiliary mass belongs to the incoherent physical row space. It is neither a new physical penalty nor a gap for an unpenalized child continuum. Keep
\[
R_Q^A=(D_{\mathrm f}+dd^*-z)^{-1},\quad
\mathcal D_A=\binom{1}{-R_Q^AB_A^*},\quad
\mathcal I=\binom10,
\]
\[
\mathcal S_A=A_0+aa^*-B_AR_Q^AB_A^*,\quad
M_d=1+d^*(D_{\mathrm f}-z)^{-1}d,\quad
j=a-B(D_{\mathrm f}-z)^{-1}d.
\]
All source rows, probes and cross entries remain in these operators.

## Residual and coherent correction

Let \(f\) be an admitted retained graph field and \(\xi\) an admitted original source coordinate. Define

$$
V=\mathcal D_Af+Q R_Q^A d\xi,
\qquad r_s=\mathcal S_Af-jM_d^{-1}\xi.
\tag{3}
$$

No expression \(G_AA\xi\) is used. Direct block multiplication and the actual identity \(a-B_AR_Q^Ad=jM_d^{-1}\) give

$$
\boxed{
(\mathbb K_\chi-z)V=A_\chi\xi+\mathcal I r_s.
}
\tag{4}
$$

Since \(C\) reduces \(\mathbb K_\chi\) and \((1-C)A_\chi=0\), only a gapped inverse is needed to determine the incoherent component:

$$
\boxed{
\eta=(1-C)V
=(H_\perp-z)^{-1}(1-C)\mathcal I r_s,
\qquad V_{\mathrm{coh}}=V-\eta=CV.
}
\tag{5}
$$

Initially these are identities on the nonreal form domain. They extend to every admitted fixed polynomially weighted graph by the auxiliary gap and its existing weighted inverse. A weighted homogeneous auxiliary solution is zero. In particular (5) also holds at the real window without a boundary inverse for the physical Hamiltonian.

If \(r_s\in\mathscr Y_b\), the correction satisfies \(\eta\in\mathscr V_b\). Its fast and slow pieces are kept; \(P\eta\) need not vanish. The exactly coherent slow coordinate is \(f-P\eta\). This gapped map preserves the supplied form-dual weight and gives no additional spatial moment merely because \(\xi\) has a negative weight.

The physical synthesis is unchanged by the correction:
\[
u=U^*V=U^*V_{\mathrm{coh}}.
\]
The original source constraint has the exact residual

$$
\boxed{
r_a=\xi-A^*u
=M_d^{-1}(\xi-j^\sharp f),
\qquad
(H_4-z)u=A r_a+U^*\mathcal I r_s.
}
\tag{6}
$$

Here \(T^\sharp(z)=T(\bar z)^*\). Indeed
\[
A_\chi^*V=M_d^{-1}j^\sharp f+(1-M_d^{-1})\xi,
\]
and applying \(U^*\) to (4) proves (6). Thus actual positive placements for both residual legs give a physical positive form-dual forcing: the original column \(A\) and \(U^*\mathcal I\) preserve their stated weighted source maps. Neither placement is inferred from a negative-weight \(\xi\). The complete residual matrix, reflected compact physical border and its finite fast self-energy are retained in [physical border absorption](su4-physical-border-absorption.md).

## Differential incidence

In common physical coordinates on each chart intersection define the literal pair incidence

$$
(\Lambda V)_{ab}=\chi_bV_a-\chi_aV_b,
\qquad a<b.
\tag{7}
$$

Its output is supported on the corresponding padded intersection. With the exact chart transports restored, it is the same intrinsic operator. The squared partition gives the pointwise identity
\[
\Lambda^*\Lambda=1-C.
\]
Consequently (5) implies

$$
\boxed{
\Lambda\mathcal D_Af
=-\Lambda Q R_Q^Ad\xi+
\Lambda(H_\perp-z)^{-1}(1-C)\mathcal I r_s.
}
\tag{8}
$$

For \(r_s=0\), this is the exact original-cut incidence of the retained solution, including the inhomogeneous fast source response. It requires no division by an individual \(\chi_a\), no inverse of \(PCP\), and no identification of independent product resolvents.

Every differentiated cutoff in (8) remains in an explicit connection. The original row connection is
\[
\Gamma_j=[C,\partial_jC],\qquad
\nabla_j=\partial_j+\Gamma_j,\qquad
\nabla_j\chi=0.
\]
The pair space has the induced exterior-square connection \(\Gamma_j^{[2]}\). Since \(\Lambda\) is, up to the fixed sign convention in (7), exterior multiplication by \(\chi\),

$$
\boxed{
\nabla^{[2]}\Lambda=\Lambda\nabla,
\qquad Q_\chi^{[2]}\Lambda=\Lambda Q_\chi.
}
\tag{9}
$$

The actual physical Clifford principal coefficients act identically on the row factor, so this intertwining includes the physical charge. The range of \(\Lambda\) is invariant under the induced connection. Transporting the already closed auxiliary form by the isometry \(\Lambda:(1-C)\mathscr H\to\operatorname{Ran}\Lambda\) gives an operator \(H_\Lambda\ge\gamma\), with the charge-square form and the same constant mass. Therefore the differential version of (8) is
\[
\Lambda V=(H_\Lambda-z)^{-1}\Lambda\mathcal I r_s.
\]
The kinetic connection on this pair space has not been discarded or estimated by a free product inverse.

## Original overlap kernel

The incidence law identifies the complete global child coefficient through actual overlap kernels. Write
\[
V_a=J_a\alpha_a+w_a,\qquad w=QV
=-R_Q^AB_A^*f+R_Q^Ad\xi.
\]
The field \(w\) uses the one global inverse and all its cross entries. For a coarse row \(c=31\), let the actual inner localization of its coefficient be
\[
\tau\alpha_c=J_{\mathrm{in}}a_c+g_{\mathrm{in}},\qquad
a_c=J_{\mathrm{in}}^*\tau\alpha_c,
\qquad g_{\mathrm{in}}=Q_{\mathrm{in}}\tau\alpha_c.
\]
Keep the true positive matching projection \(P_+\) and write \(a_c=p_c+v_c\), with \(p_c=P_+a_c\) and \(v_c=(1-P_+)a_c\). Use the actual retained padding \(\zeta\) of [deep-neck full retained split](su4-deep-neck-full-retained-split.md), so that \(J_{\mathrm{in}}\zeta\) acts on both projected pieces and is zero-extended before any boundary is crossed.

Let \(b=211\) be an actual fine row and \(\nu\) a padded physical overlap multiplier. Define

$$
\mathcal O_{bc}=J_b^*\nu\chi_bJ_cJ_{\mathrm{in}}\zeta,
\qquad
\mathcal W_{bc}=J_b^*\nu\chi_cJ_b,
\qquad \ell_{cb}=\chi_bV_c-\chi_cV_b.
\tag{10}
$$

All these are literal physical kernels. Their coordinate pullback includes the actual mass-normalized Jacobi map, density and graded frame transport. No physical scalar multiplier has been moved to a convenient retained center.

Extracting (7) and then using the displayed inner decomposition gives the exact relation

$$
\boxed{
\begin{aligned}
\mathcal O_{bc}v_c-\mathcal W_{bc}\alpha_b
={}&J_b^*\nu\ell_{cb}
+J_b^*\nu(\chi_cw_b-\chi_bw_c)
-\mathcal O_{bc}p_c\\
&-J_b^*\nu\chi_bJ_cg_{\mathrm{in}}
-J_b^*\nu\chi_bJ_c(1-\tau)\alpha_c.
\end{aligned}
}
\tag{11}
$$

The first term is determined by the gapped residual in (8); it vanishes when \(r_s=0\). For a nonzero residual, replacing \(V\) by \(V_{\mathrm{coh}}\) subtracts the explicitly known \(\eta\) from every row, and gives the same relation with zero pair incidence and coefficients \(\alpha_a-J_a^*\eta_a\). The other terms retain the complete outer fast correction, inner fast response, positive component and original localizer companion. The zero and continuous child sector is exactly \(v_c\), not an omitted part of the fast response.

One may apply the fine projection \(1-P_+\) to the whole equation. Its products with \(\mathcal O_{bc}\), \(\mathcal W_{bc}\), and the positive component remain in that order. Original cut kernels need not commute with this projection. Equation (11) therefore does not erase a ground/positive or continuous/positive cross term.

The same incidence equation applies to an actual \(22\to211\) refinement: use the full two-child row, the genuine fast extraction of the breaking child, and the exact Jacobi pullback in (10). The surviving child remains complete. The original double-positive count and source metric are unchanged. This is a relation in one physical row system, not a substitution of a separately selected \(22\) inverse for a \(31\) inverse.

## Overlap Gram and source metric

The retained overlap Gram is still
\[
\mathcal G=PCP.
\]
Let \(L_j=Q[\nabla_j,P]P\) on the physical core. From \([\nabla_j,C]=0\), the projection identity and the exact connection give

$$
\boxed{
P[\nabla_j,\mathcal G]P
=L_j^*CP+PCL_j,
\qquad
(1-\mathcal G)a=PCQd.
}
\tag{12}
$$

The first equality retains the differentiated Gram as the full-fast leakage of the actual varying projection. It is not zero. The second is the original source coherence \(A_\chi=CA_\chi\), resolved into its slow and fast pieces. Every cross-source row is contained in \(a,d\).

Likewise, with \(Z_A=\Lambda\mathcal D_A\),
\[
Z_A^\sharp Z_A
=\mathcal D_A^\sharp\mathcal D_A
-\mathcal D_A^\sharp C\mathcal D_A.
\]
The two Grams are retained separately. At a real parameter this is a positive Gram identity; it does not imply a uniform inverse for either Gram. The full source inverse \(M_d^{-1}\) in (3), (6), and (8) remains intact. Thus the incidence correction neither diagonalizes the source metric nor replaces the physical dressed Gram by the identity.

## Independent deep response difference

Equation (11) concerns the coefficient extracted from the actual global field. It does not identify it with the independent response
\[
u_0=G_{3,y}(z)r_0,\qquad
r_0=B_3c-\sqrt\gamma F_{3,y}f_{\mathrm{old}}
\]
from the frozen deep-neck note. The exact difference can be recorded before any boundary assertion.

Let \(\mathfrak J=\bigoplus_aJ_a\), with the full core identity included, identify retained chart coordinates. Write \(\alpha=\mathfrak J^*f\), \(\mathbf g=\mathfrak J^*jM_d^{-1}\xi\), and \(\mathbf r=\mathfrak J^*r_s\). Let \(L_a\) be the unchanged complete model products and \(V_a\) their original model penalties; in particular \(K_c=L_c+V_c=h_3+T_y\) on the \(31\) row. Define the complete form difference by

$$
\begin{aligned}
\mathbf E(z)
={}&\mathfrak J^*A_0(z)\mathfrak J
-\operatorname{diag}(L_a-z)\\
&+\mathfrak J^*aa^*\mathfrak J-\operatorname{diag}V_a
-\mathfrak J^*B_AR_Q^AB_A^*\mathfrak J.
\end{aligned}
\tag{13}
$$

Then the retained equation is exactly
\[
\bigl(\operatorname{diag}(K_a-z)+\mathbf E(z)\bigr)\alpha
=\mathbf g+\mathbf r.
\]
The first line of (13) includes the original row kinetic connection, its scalar derivatives and the auxiliary coherence mass. The second line includes the entire cut source comparison and global fast feedback. No term in \(\mathbf E\) has been declared decaying merely by this definition.

Choose the actual padded coarse multiplier \(\pi_c\), equal to one near the complete support of the inner extraction \(\tau\), with its zero extension in the complete product graph. Put
\[
\delta_c=u_0-\pi_c\alpha_c.
\]
The exact whole-product equation is

$$
\boxed{
\begin{aligned}
(K_c-z)\delta_c=e_c,
\qquad e_c={}&r_0-\pi_c\mathbf g_c-\pi_c\mathbf r_c
+\pi_c(\mathbf E\alpha)_c
-[K_c,\pi_c]\alpha_c,\\
v_{\mathrm{old}}-v_c
={}&(1-P_+)J_{\mathrm{in}}^*\tau\delta_c.
\end{aligned}
}
\tag{14}
$$

The last current includes the actual nonlocal penalty commutator \([C_3C_3^*,\pi_c]\). It is not replaced by the free kinetic current. The padding is inserted before applying a point projection or a complete-product inverse. Inserting the second line of (14) into (11) leaves the additional literal overlap term \(\mathcal O_{bc}(1-P_+)J_{\mathrm{in}}^*\tau\delta_c\).

On the original nonreal resolvent domain, \(\delta_c=G_{3,y}(z)e_c\). At a selected boundary, the same formula requires the actual positive hybrid source placement and the same full selected realization of the modified \(h_3+T_y\), including its point and ground coordinates. The required modified-product estimate is available directly from [asymmetric product source return](su4-asymmetric-product-source-return.md), equations (4), (6), and (16), by taking its arbitrary nonnegative child to be \(A=h_3\). It retains all modified point branches. Since \(C_3C_3^*\) is bounded and commutes with outer weights, the complete outer-weighted form graphs for \(H_3+T_y\) and \(h_3+T_y\) are equivalent. What remains unproved for (14) is that its actual \(e_c\) has the prescribed positive outer hybrid norm and that \(\delta_c\) belongs to this same selected range. The distributional equation alone does not impose that boundary condition. The original-child mixed inverse cannot be inserted in its place without retaining
\[
(H_3+T_y-z)\delta_c=e_c-C_3C_3^*\delta_c.
\]
Using that different inverse would require the extra persistent penalty term to have its own source placement and selected interpretation; this conversion is unnecessary when the general product theorem is applied directly to the actual modified child. A convergent nonzero regular forcing can radiate; convergence or compactness of \(e_c\) alone is not a zero-absorption or optical-zero statement.

For a nonzero global retained residual, the genuinely coherent coarse coefficient is \(\alpha_c^{\mathrm{coh}}=\alpha_c-J_c^*\eta_c\). Accordingly
\[
u_0-\pi_c\alpha_c^{\mathrm{coh}}
=\delta_c+\pi_cJ_c^*\eta_c.
\]
The extra term is exactly the gapped correction (5); it is not folded into an unproved equality of old and global coordinates.

## Critical genuine fast current

There is a stronger actual current estimate for the genuine fast part of the frozen deep split. It uses the fast projection on the input and the actual normal contact of the original scalar cutoff. It does not apply to the full finite-leaf complement.

Work on a padded proper child annulus \(r\asymp R\), with \(r\asymp\langle y\rangle\) on the outer neck. Let \(P_{\mathrm f}=JJ^*\) and \(Q_{\mathrm f}=1-P_{\mathrm f}\) be the same complete-child projection used above. Let \(\chi\) be the original homogeneous scalar part of the coarse neck cutoff, including its dependence on the full child radius. It is not replaced by a multiplier of the adapted center radius. Its fast and coercive gate companions retain their separate original source placements.

For a localized full-fast test \(w=Q_{\mathrm f}w\), the physical Yukawa coefficient is bounded by \(CR\) on this complete relative cone. The ordinary physical kinetic inequality and the genuine fast gap therefore give

$$
\begin{aligned}
\|\nabla_{X_3,y}w\|^2
&\le Cq_{L_c}[w]+CR\|w\|^2
\le C'q_{L_c}[w],\\
\|\nabla_{X_3,y}Q_{\mathrm f}v\|_{\mathrm{current\ collar}}
&\le C\|v\|_{\mathcal D(L_c)}.
\end{aligned}
\tag{15}
$$

For the second line insert the admitted larger scalar padding, which commutes with \(Q_{\mathrm f}\), before using the gap. Projection preservation of the form graph and the original coercive cutoff bounds control this localization. No ordinary kinetic inequality of this strength is claimed on the retained continuum.

The physical scalar commutator is exactly
\[
[L_c,\chi]=-\nabla\chi\cdot\nabla-\tfrac12\Delta\chi
\]
in the Cartesian kinetic normalization, with the corresponding fixed mass factors if present. Fermionic and bosonic multiplication potentials commute with \(\chi\). On a fast test, (15), \(|d\chi|\le CR^{-1}\), and \(|d^2\chi|\le CR^{-2}\) already give the required \(R^{-1}\) first-graph bound.

The retained test \(Jf\) needs its actual normal geometry. Write \(s=(B,x,y)\) for the complete retained variables and \(Y\) for the inner off-block normal. At \(Y=0\), the central \(U(1)\) of the \(2+1\) block fixes every \(B,x,y\), even for noncommuting \(B\), and acts nontrivially on \(Y\). Gauge invariance of the original \(\chi\) therefore gives
\[
d_Y\chi(s,0)=0.
\]
The exact trace metric is block-orthogonal there. The intrinsic slice differential and its inverse preserve this zero normal component; their finite scaled derivatives are bounded on the fixed separated cone. Thus the pulled-back current vector has coefficients
\[
|b_s(s,0)|\le CR^{-1},\qquad
|b_s(s,Y)-b_s(s,0)|\le CR^{-2}|Y|,
\qquad |b_Y(s,Y)|\le CR^{-2}|Y|.
\]
The density and divergence coefficient is \(O(R^{-2})\). These are actual metric coefficients, not a commutation of \(\chi\) with \(P_{\mathrm f}\). The needed inverse differential is displayed in [covariant channel diagonal form](covariant-channel-diagonal-form.md), equations (9)–(11); its mixed slow-normal coefficient vanishes at the zero normal and has first size \(O(|Y|/R)\). The exact half density and gauge reconstruction are retained. The physical Gauss constraint is used first for the gauge-frame action; its resulting finite Clifford term has the same adequate order. Retained child derivatives stay in \(\nabla_s\) and are paid by the retained kinetic estimate below. No generic orbit or angular-momentum operator is replaced by bounded spin.

The finite section jets and Gaussian moments of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md) give
\[
\||Y|J\|\le CR^{-1/2},\qquad
\||Y|\nabla_YJ\|\le C,\qquad
\|\nabla_sJ\|\le CR^{-1/2}.
\]
The last deliberately weaker bound suffices; the fixed fast-profile tails obey stronger bounds. The term \(b_s(s,0)J\partial_sf\) is killed exactly by the output \(Q_{\mathrm f}\). The remaining differentiated-coefficient term has norm at most \(CR^{-5/2}\|\nabla_sf\|\), the normal derivative on the section costs at most \(CR^{-2}\|f\|\), and a slow derivative on the section costs at most \(CR^{-3/2}\|f\|\). The local retained kinetic estimate
\[
\|\nabla_sf\|\le C\|f\|_{\mathcal D(h_{\mathrm{ret}})}
+CR^{1/2}\|f\|
\]
pays the derivative without a child angular or spectral restriction. Consequently the safe bound is

$$
\boxed{
\|Q_{\mathrm f}[L_c,\chi]P_{\mathrm f}v\|
+\|Q_{\mathrm f}[L_c,\chi]Q_{\mathrm f}v\|
\le CR^{-1}\|v\|_{\mathcal D(L_c)}.
}
\tag{16}
$$

This calculation has kept the projection jets and the physical-cut normal contact. In particular it has not bounded a raw derivative of a retained continuum vector by its Hilbert norm.

Taking the distributional adjoint of (16), and summing compatible annuli, proves the actual one-power Hilbert-to-form-dual map

$$
\boxed{
[L_c,\chi]Q_{\mathrm f}:
\mathcal H_b\longrightarrow\mathcal Y_{b+1}
\quad\text{on the padded comparable current support}.
}
\tag{17}
$$

Here the input is genuinely fast. The output cutoff used for annular localization is chosen in the admitted commuting padding class. No derivative of the fast input is required.

Now retain exactly the fast field in the previous batch,
\[
k_{\mathrm f}=g-\kappa V\Pi_+a,
\qquad Q_{\mathrm f}k_{\mathrm f}=k_{\mathrm f}.
\]
The forced equation and estimates in [deep-neck full retained split](su4-deep-neck-full-retained-split.md), equations (3)–(7), give at the critical input weight \(-1\)
\[
\eta k_{\mathrm f}\in\mathcal H_{1/2}\cap\mathcal D_0.
\]
This uses \(u\in\mathcal D_{-1}\), \(c\in L^2_{-1}(y)\), and \(f_{\mathrm{old}}\in X_{-1}\); the fine forcing still has the stronger output \(\mathcal H_2\cap\mathcal D_{3/2}\). The finite-cut correction and the fixed-inner-input companion remain the separate rapidly decreasing terms proved there. Applying (17) and then the original outer embedding in its left slot yields

$$
\boxed{
G_\chi k_{\mathrm f}\in\mathcal Y_{4,3/2},
\qquad
\|G_\chi k_{\mathrm f}\|_{\mathcal Y_{4,3/2}}
\le C\bigl(
\|u\|_{\mathcal D_{-1}}
+\|c\|_{L^2_{-1}(y)}
+\|f_{\mathrm{old}}\|_{X_{-1}}
\bigr).
}
\tag{18}
$$

For every \(1<t<3/2\), the resulting map into \(\mathcal Y_{4,t}\) is compact on this admitted input graph. Its escaping tail has norm \(O(R^{t-3/2})\). On a bounded physical region the forced fast field has its bounded local form graph, so local Rellich gives compactness into Hilbert space before applying the bounded current map (17). The physical outer lift preserves this argument. The already retained finite-cut and input-localizer companions have stronger tails and the same local compactness.

Equation (18) improves the critical fast-current placement without changing the frozen previous-batch statement. The full unpenalized \(v\) current and its kinetic incidence remain principal. Global incidence is controlled by (5)–(12); the separate comparison with the old selected deep field still has exactly the residual (14). Its required positive hybrid placement and selected-range compatibility have not been replaced by the fast estimate.
