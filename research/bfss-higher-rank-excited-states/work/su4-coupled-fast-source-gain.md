# SU(4) coupled fast source gain

Date: 2026-10-23. Batch: 087. Status: the complete original source constraint gives a stronger fast-component estimate for the coherent physical field than for either reference term separately. At the critical negative weight, its whole homogeneous-neck fast current has physical source weight \(3/2\). The actual bounded-gradient gate currents have weight \(1+\sigma>3/2\) when both global residuals have their positive weight \(\sigma\in(1/2,1)\). These combined source legs are compact into weight one and have the same-side selected propagation there, even for a weakly convergent critical field. The homogeneous retained current and the complete unpadded comparison remain principal. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Coupled physical graph

Keep the unchanged global field, original source metric and residuals of [unpadded coherent transfer](su4-unpadded-coherent-transfer.md):

$$
\begin{aligned}
V&=\mathcal D_A(z)f+Q R_Q^A(z)d\xi,\qquad u=U^*V,\\
r_s&=\mathcal S_A(z)f-j(z)M_d(z)^{-1}\xi,\\
r_a&=M_d(z)^{-1}\bigl(\xi-j^\sharp(z)f\bigr),\\
\eta&=(1-C)V=R_\perp(z)(1-C)\mathcal I r_s.
\end{aligned}
\tag{1}
$$

Thus \(V=Uu+\eta\). All source coordinates, actual cuts, child ground and point spaces, complete continuous branches, and proper–probe cross entries remain in (1). The one original global fast inverse \(R_Q^A\) is unchanged.

Fix \(1/2<\sigma<1\). The critical coupled graph used here consists of actual families satisfying (1), with

$$
f\in\mathscr V_{-1},\qquad \xi\in X_{-1},\qquad
r_a\in X_\sigma,\qquad r_s\in\mathscr Y_\sigma.
\tag{2}
$$

Use the sum of these four norms. The original weighted reconstruction bounds give \(u\in\mathcal D_{4,-1}\), and the physical source constraint gives, before any estimate,

$$
\boxed{
(H_4-z)u=F,\qquad
F=A r_a+I_{\rm phys}r_s\in\mathcal Y_{4,\sigma}.
}
\tag{3}
$$

Here \(I_{\rm phys}=U^*\mathcal I\). In particular

$$
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\le C\bigl(
\|f\|_{\mathscr V_{-1}}+\|\xi\|_{X_{-1}}
+\|r_a\|_{X_\sigma}+\|r_s\|_{\mathscr Y_\sigma}
\bigr).
\tag{4}
$$

No positive placement is assigned to \(A\xi\). The cancellation between that reference forcing and \(AA^*u\) has already been made using the full constraint in (1). Neither residual in (3) is omitted.

The old pencil coordinate is retained in the coupled domain as well. With the notation of [old-source graph completion](su4-old-source-graph-completion.md), include the actual old field \(u_0\), normalized fine coefficient \(f_{\rm old}\), and full old pencil residual \(r_{\rm old}\) in their original mixed graphs. That note proves that these data control the complete massive/probe coordinate \(\beta_{\rm old}\) in the critical Hilbert source graph. Hence the matching identity with \(q^\sharp\xi\), including its original cut Gram and both global residuals, is meaningful on this completion. The estimates below do not set \(r_{\rm old}\) to zero, nor do they identify independent old siblings. They estimate a source leg of the actual coupled graph (1)–(3).

## Full cutoff current

Write \(H_4=q^2\) for one fixed physical supercharge. The actual partition gradients of [fixed-rank cluster cover](fixed-rank-cluster-cover.md), under “Fixed width and partition,” have three parts:

* homogeneous slow derivatives of size \(O(\rho^{-1})\);
* bounded fast-cutoff and potential-gate derivatives supported on a larger collar where \(V_{\rm bos}\ge c\rho^2\);
* a fixed bounded core.

These are the original physical derivative pieces. A coercive collar can be enlarged while staying coercive, by the existing strict gate margins. On its smaller collar the actual form estimate is

$$
\|\rho v\|_{\rm collar}\le C\|v\|_{D(q)}.
\tag{5}
$$

The Yukawa term is \(O(\rho)\), so the quadratic bosonic lower bound absorbs it outside the fixed core. Scalar localization adds only the recorded bounded derivative error.

For any original cutoff \(\chi\), or an admitted larger padding used to localize its current, the exact form identity is

$$
[H_4,\chi]=q c_\chi+c_\chi q,\qquad c_\chi=[q,\chi].
\tag{6}
$$

It gives the stronger form-source statement

$$
\boxed{
[H_4,\chi]:\mathcal D_{4,b}\longrightarrow
\mathcal Y_{4,b+1}
}
\tag{7}
$$

for each fixed admitted weight \(b\). For the slow part, the inverse-radius coefficient supplies the power directly. For a bounded gate coefficient, pair the first term of (6) against a form test and apply (5) to the weighted input \(u\). In the second term apply (5) to the weighted test, leaving \(qu\) in its original Hilbert norm. This controls the pairing by
\[
C_b\|u\|_{\mathcal D_{4,b}}\|v\|_{\mathcal D_{4,-b-1}}.
\]
The weight product rule contributes only a bounded zeroth-order term of the same or better order. The fixed core has every required weight.

In particular (7) does not require \(H_4u\in\mathcal D_{4,b}\), and does not put \(c_\chi qu\) separately in a positively weighted Hilbert space. That distinction allows its use with the form-dual forcing in (3). Projection onto an original full-fast subspace preserves the form and dual spaces, so the same bound applies to the projected source.

## Whole physical fast component

On each proper exterior row let \(J_a\) be the original normalized section with the complete child retained, \(P_a=J_aJ_a^*\), and \(Q_a=1-P_a\). Define the actual coherent components

$$
a_a=J_a^*\chi_a u,\qquad
g_a=Q_a\chi_a u,\qquad
g=QUu.
\tag{8}
$$

The original physical cutoff is in its displayed slot; it is not commuted through \(P_a\). The full core has \(Q_a=0\), and a coercive row has \(P_a=0\).

The following proof is an a priori estimate on the actual fields (8). It introduces no independently selected row inverse and does not alter the global fast matrix in (1).

On a proper row put \(D_a=Q_aH_4Q_a\), as a closed minimal form on the actual padded tube, and \(M_a=Q_aH_4J_a\). The complete physical equation gives

$$
(D_a-z)g_a
=Q_a\chi_aF+Q_a[H_4,\chi_a]u-M_a a_a.
\tag{9}
$$

The weighted genuine-fast energy estimate, with its actual growing gap, is

$$
\|w\|_{\mathscr V_b^{\rm f}}
+\|w\|_{\mathcal H_{b+1/2}}
\le C_b\|(D_a-z)w\|_{\mathscr Y_b^{\rm f}}.
\tag{10}
$$

It holds uniformly on the fixed physical energy window after the already made exterior enlargement. Weighted conjugation uses the same diagonal slow weights commuting with the full fast projection. They are comparable with the total radius on the original row. The closed form controls its charge graph and \(\rho^{1/2}w\); a softened weight absorbs its commutator. Equation (10) is just this coercive estimate applied to \(w\), rather than a choice of a product boundary value.

The original complete-child charge blocks give

$$
M_a:\mathcal V_b^{\rm ret}\longrightarrow
\mathscr Y_{b+1}^{\rm f}.
\tag{11}
$$

For the powers, on an annulus of radius \(R\) their bounds have the form
\[
\|J_a^*qQ_av\|
\le C\bigl(R^{-3/2}\|qQ_av\|+R^{-1}\|Q_av\|\bigr),
\]
\[
\|Q_aqJ_aa\|
\le C\bigl(R^{-3/2}\|S_aa\|+R^{-1}\|a\|\bigr),
\]
where \(S_a\) is the complete retained charge. Split the pairing
\(\langle qQ_av,qJ_aa\rangle\) into retained and fast components. The first displayed estimate, the second, and the genuine-fast bound
\(\|Q_av\|\le CR^{-1/2}\|Q_av\|_{\mathscr V^{\rm f}}\)
give
\[
|\langle Q_av,H_4J_aa\rangle|
\le CR^{-1}\|Q_av\|_{\mathscr V^{\rm f}}
\|a\|_{\mathcal V^{\rm ret}}.
\]
Compatible annular summation proves (11). These are the unrestricted charge-block estimates used in [deep child return source](su4-deep-child-return-source.md), equations (6)–(7), and [filtered fast bootstrap](su3-filtered-fast-bootstrap.md), equation (4). The same fixed-rank block calculation applies to the full \(31\), \(22\), \(211\), and regular rows. No finite child band or bounded angular generator replaces \(S_a\).

Now \(a_a\in\mathcal V_{-1}^{\rm ret}\) by the actual projection-domain estimate. Equations (7) and (11) put the last two terms of (9) in \(\mathscr Y_0^{\rm f}\). The first is in the stronger \(\mathscr Y_\sigma^{\rm f}\) by (3). Applying (10) at \(b=0\), and summing the finite original row system, proves

$$
\boxed{
\|g\|_{\mathscr V_0}+\|g\|_{\mathcal H_{1/2}}
\le C_\sigma\bigl(
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\bigr).
}
\tag{12}
$$

For a coercive row the stronger quadratic gap gives the same conclusion directly; the next section records its sharper local version. All gate terms in (9) were included using (7).

The relation to the original global source variables is exact:

$$
\boxed{
g=-R_Q^A B_A^*f+R_Q^A d\xi-Q\eta.
}
\tag{13}
$$

Thus (12) estimates this whole sum. It does not improve either reference term separately. In particular all cross entries of \(R_Q^A\), \(M_d^{-1}\) inside the residuals, and the auxiliary residual correction remain. The extra half power compared with the former inhomogeneous fast response is supplied by the physical equation (3).

## Actual gate gain

The gate current itself must also be kept. Let \(\zeta_2\) be one original smaller output collar around a bounded-gradient gate, and choose two admitted larger coercive paddings \(\zeta_1,\zeta_0\), with \(\zeta_{j-1}=1\) near the full support of \(\zeta_j\). Their supports stay in \(V_{\rm bos}\ge c\rho^2\); the bounded inner part is retained separately.

On this coercive domain the actual weighted form estimate is

$$
\|w\|_{\mathcal D_{4,b}}+\|w\|_{\mathcal H_{b+1}}
\le C_b\|(H_{4,\rm coe}-z)w\|_{\mathcal Y_{4,b}}.
\tag{14}
$$

Here \(H_{4,\rm coe}\) is the minimal form on the larger coercive support. This is an a priori estimate with the quadratic gap; no unpenalized fine branch is placed in that space.

Apply it first to a larger supported \(\zeta_1u\). Its source is \(\zeta_1F+[H_4,\zeta_1]u\). Equation (7) with \(u\in\mathcal D_{4,-1}\) puts the current in \(\mathcal Y_{4,0}\), while \(F\) is in \(\mathcal Y_{4,\sigma}\). This gives the local graph \(\mathcal D_{4,0}\). Apply the equation once more on \(\zeta_2u\), using a larger collar on which that first graph is already known. Its current is now in \(\mathcal Y_{4,1}\), and \(F\) is still in \(\mathcal Y_{4,\sigma}\). Since \(\sigma<1\), (14) gives

$$
\boxed{
\|\zeta_2u\|_{\mathcal D_{4,\sigma}}
+\|\zeta_2u\|_{\mathcal H_{\sigma+1}}
\le C_\sigma\bigl(
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\bigr).
}
\tag{15}
$$

The two applications use nested strict collars; no current support is moved through a propagator. Further bounded enlargements used to insert the minimal boundary are covered by the same first application.

Write \(c_{\rm g}\) for the actual gate part of \([q,\chi_a]\). It has bounded coefficients supported on the smaller collar. Use the two-leg coercive pairing that proved (7), now with the local graph in (15). The literal gate current therefore obeys

$$
\boxed{
\mathcal J_{\rm g}u:=
q(c_{\rm g}u)+c_{\rm g}qu
\in\mathcal Y_{4,\sigma+1},\qquad
\|\mathcal J_{\rm g}u\|_{\mathcal Y_{4,\sigma+1}}
\le C_\sigma\bigl(
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\bigr).
}
\tag{16}
$$

All original gate derivative pieces can be summed in this form. Their scalar derivative and connection-square companions are kept by the exact form product rule. A decomposition of the original derivative into slow, gate and core pieces is performed before this estimate, with the pieces summed back to the original current. The bounded core current is compact into every fixed weighted form dual by local Rellich.

## Critical selected source leg

On the original homogeneous-neck output, the actual genuine-fast current estimate of [physical fast incidence source](su4-physical-fast-incidence-source.md), equations (10)–(14), is
\[
\eta_N[H_4,\chi_a]Q_a:
\mathcal H_b\longrightarrow\mathcal Y_{4,b+1}.
\]
It uses the normal contact of the physical scalar cutoff before estimating the retained test. Thus it applies to the genuine-fast \(g_a\) in (8), with all complete children present. Equation (12) gives

$$
\boxed{
\mathcal J_{\rm f,N}:=
\eta_N\sum_a[H_4,\chi_a]g_a
\in\mathcal Y_{4,3/2}.
}
\tag{17}
$$

The norm is bounded by (4). The original left physical multipliers and embeddings may be retained in the same slots: their established weighted form maps preserve this placement. The quadratic scalar-derivative companion on this homogeneous neck has still stronger weight, from \(|d\chi_a|^2=O(\rho^{-2})\) and (12).

For every \(t<3/2\), the map (17) is compact into \(\mathcal Y_{4,t}\) on the bounded coupled graph (2). Its exterior norm is \(O(R^{t-3/2})\). On a bounded region, (12) gives a bounded local fast form graph, compact into local Hilbert space; the genuine-fast current estimate then gives compactness into the form dual. The gate map (16) is compact into \(\mathcal Y_{4,t}\) for every \(t<1+\sigma\). Its local form terms factor through local Hilbert compactness on one leg or the compact local Hilbert-to-form-dual inclusion on the other.

In particular the sum of (17), every gate contribution (16), the scalar companions acting on that same fast field and the bounded core pieces has a compact image in \(\mathcal Y_{4,1}\). This uses \(1+\sigma>3/2\), and proves a strict positive source margin from the unimproved critical field. Homogeneous scalar terms acting on the retained field remain with its retained kinetic current.

Suppose now that an actual family on one half-plane has \(z\to E\), is bounded in (2), and converges weakly in its critical field/source coordinates. The holomorphic gapped maps in (1) fix the weak distributional limit \(u\). Each displayed current has that same unique distributional limit. Compactness therefore upgrades these particular sources to strong convergence in \(\mathcal Y_{4,1}\). Consequently the already established
\[
R_A^\pm:\mathcal Y_{4,1}\to\mathcal D_{4,-1}
\]
propagates their full sum strongly on the same side. When an original complete-child extraction is inserted on the source side, its bounded map into \(\mathcal Y_1^y\) and the complete \(R_L^\pm:\mathcal Y_1^y\to\mathcal V_{-1}^y\) give the corresponding same-side child propagation. No negative source coordinate is fed into either inverse.

## Principal part retained

The gain above uses the full source constraints and estimates the coherent physical fast sum (13). It cannot be transferred back to \(-R_Q^AB_A^*f\) or \(R_Q^Ad\xi\) separately. Likewise it does not treat the homogeneous current on \(P_a\chi_a u\) as a fast current.

The old-source completion supplies the massive/probe graph on which the exact unpadded equation is defined. That equation still contains the full old pencil residual, both global residuals, the complete retained kinetic incidence and the literal source-inclusion mismatch. The present result supplies its whole physical fast and original gate source legs with compact positive propagation at the critical weight. It does not invert the remaining coupled retained block or prove positive placement and same-side selection of the entire \(e_N\). All actual ground, point and continuous channels remain principal, and no separate optical zero or new BFSS eigenvalue follows.
