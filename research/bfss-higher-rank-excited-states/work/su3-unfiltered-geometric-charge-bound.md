# SU(3) unfiltered geometric charge bound

Date: 2026-10-22. Batch: 076. Status: the actual complete SU(3) geometric generator obeys an unfiltered weighted charge estimate, and the complete parent ground space has three generator derivatives with a first spatial moment. This extends the rank-two domain estimate through the original complete-child geometry. It does not claim that the unchanged rank-three geometric higher currents are homogeneous in energy. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Result

Retain the original physical operator \(H_3=Q_{3,\alpha}^2\), its ground projection \(\Pi_3\), and the complete balanced geometric generator \(G_3\). Write \(\rho_3=\langle X_3\rangle\), \(P_3=1-\Pi_3\), and
\[
\mathcal D_{3,s}=\{u:\rho_3^su\in D(Q_{3,\alpha})\}.
\]
Then, for every fixed real \(s\),

$$
\boxed{
\|\rho_3^sG_3u\|
\le C_s\bigl(\|\rho_3^{s+1}Q_{3,\alpha}u\|
+\|\rho_3^su\|\bigr).
}
\tag{1}
$$

The estimate and its domain extension have the same meaning as equation (2) of [ground-smooth geometric correction](su2-ground-smooth-geometric-correction.md). In particular no energy filter appears in (1).

The resulting actual ground-domain bounds are

$$
\boxed{
\begin{aligned}
G_3\Pi_3 &: \ker H_3\longrightarrow\mathcal D_{3,s},
&&s<\frac52,\\
G_3^2\Pi_3,\ G_3^3\Pi_3 &: \ker H_3\longrightarrow\mathcal D_{3,s},
&&s<\frac32.
\end{aligned}
}
\tag{2}
$$

They apply to the entire finite ground space.

## Complete retained child

On an original padded proper annulus write

$$
\tau u=Jf+g,\qquad
S^2=H_2+T_x,\qquad
r=\langle x\rangle\asymp R\asymp\rho_3 .
\tag{3}
$$

The full fast complement and the actual raw charge absorption give, before Hardy,

$$
\|Sf\|+\|Q_{3,\alpha}g\|+R^{1/2}\|g\|
\le C\bigl(\|\eta_RQ_{3,\alpha}u\|
+R^{-1}\|\eta_Ru\|\bigr)=C a_R(u).
\tag{4}
$$

This is the same complete-child estimate used in the [rank-two proof](su2-ground-smooth-geometric-correction.md), now with the actual proper product charge. It includes the original bounded-gradient coercive cutoff sources.

The literal retained coefficient \(f=J^*\tau u\) has the geometric support
\[
\rho_2\le C r.
\]
No model energy filter has been applied to it. Apply the rank-two unfiltered estimate at \(s=0\), fiberwise in the outer center, to obtain

$$
\|G_2f\|
\le C\bigl(\|\rho_2Q_{2,\alpha}f\|+\|f\|\bigr)
\le C\bigl(R\|Sf\|+\|f\|\bigr).
\tag{5}
$$

The second inequality uses the actual support and the exact graded product identity
\[
\|Sf\|^2=\|Q_{2,\alpha}f\|^2+\|q_{x,\alpha}f\|^2.
\]
The same identity bounds the center dilation by \(C(R\|Sf\|+\|f\|)\).

The product section formula in [geometric generator bridge](su3-geometric-recursive-generator-bridge.md), equations (10)–(11), retains the complete child:

$$
G_{\mathrm{prod}}Jf
=J(G_2+a_x)f+K_{\mathrm{sec}}f,
\qquad
\|K_{\mathrm{sec}}f\|\le C\|f\|.
\tag{6}
$$

The physical half-density, intrinsic normal-frame connection, and finite gauge action are part of this formula. Its bounded section term follows from the Gaussian Euler cancellation and the bounded difference of the complete child field from ordinary dilation. There is no child point projection in (5) or (6).

The global field need not equal the product field on a refinement overlap. Retain their actual first-order difference \(\mathcal E_{\mathrm{geo}}=G_3-G_{\mathrm{prod}}\). In the aligned common chart its coefficient vanishes on the fine base and has size \(O((|Y|+|Y|^2)/R)\), with the established differentiated bounds. Applying it to the known section gives a small fast-bra coefficient in front of a retained derivative, plus a bounded fast-bra multiplier. The cone estimate
\[
\|\nabla_{B,x}f\|
\le C\bigl(\|Sf\|+R^{1/2}\|f\|\bigr)
\]
and the Gaussian moments therefore give

$$
\|\mathcal E_{\mathrm{geo}}Jf\|
\le C\bigl(\|Sf\|+\|f\|\bigr).
\tag{7}
$$

Equation (7), rather than an unsupported Hilbert-space bound for the entire differential mismatch, is enough here. Bounded physical gauge multipliers and their density terms are included. Fixed-fast and compact transitions belong to the corresponding original coercive or compact piece.

Equations (5)–(7) prove

$$
\|G_3Jf\|\le C(R\|Sf\|+\|f\|).
\tag{8}
$$

On a regular chart the same argument has only the full free center charge and no child term.

## Fast component and assembly

On the support of \(g\), the ordinary physical kinetic estimate and (4) imply
\[
\|\nabla g\|
\le C(\|Q_{3,\alpha}g\|+R^{1/2}\|g\|)
\le C a_R(u).
\]
The actual complete field has size \(O(R)\) there, so

$$
\|G_3g\|\le C R\,a_R(u).
\tag{9}
$$

No separate ordinary kinetic coercivity for the interacting SU(2) child is used in (9). The gap and charge norm are those of the full physical fast complement.

The coercive and compact pieces obey the same annular estimate by their original nested-cutoff coercivity and local regularity. Summing the original physical squared partition gives
\[
\|G_3(\tau u)\|
\le C(R\|\eta_RQ_{3,\alpha}u\|+\|\eta_Ru\|).
\]
The complete first-order partition identity, dyadic weights, and the scalar charge product rule prove (1). Radial cutoff removal and physical smooth-core approximation identify its extension with the actual complete-flow generator, exactly as in the rank-two proof.

## Parent ground correction and limitation

The first three true-flow charge currents of the original \(H_3\) have bounded first-order principal coefficients and are bounded from the physical charge graph into Hilbert space, by [positive reference derivative](su3-positive-reference-derivative-resolvent.md), equation (14), before its penalty section. Their polynomially weighted versions follow by scalar conjugation as in equation (11) of the rank-two note.

The actual ground moments below \(5/2\), (1), and the exact reordered charge identities consequently prove (2) without a new derivative assumption. In particular

$$
\boxed{
K_{3,\mathrm g}=P_3G_3P_3-G_3
\text{ is bounded, finite rank, and belongs to }C^2(G_3).
}
\tag{10}
$$

Its first two orbit derivatives also have their actual physical charge-graph placement. Thus \(P_3G_3P_3\) is a legitimate smooth correction for the parent ground space.

Equation (10) removes the parent ground only. On a proper escape face the complete geometric principal in (6) still contains \(G_2\), whose higher current on a child ground vector need not vanish. In particular the new parent correction alone does not establish an estimate
\[
|\operatorname{ad}_{iP_3G_3P_3}^{\,j}H_3[u,v]|
\le C\|H_3^{1/2}u\|\,\|H_3^{1/2}v\|,
\qquad j=2,3.
\]
That estimate requires the actual lift of the rank-two correction \(K_2=P_2G_2P_2-G_2\) through the original proper rows, with its common-frame cross terms, differential cutoff terms, and noncompact spectator retained. No such lift is substituted implicitly in (6).

The fixed penalty reference \(h_3=H_3+C_3C_3^*\) is unchanged and is not substituted for \(H_3\) in this note.
