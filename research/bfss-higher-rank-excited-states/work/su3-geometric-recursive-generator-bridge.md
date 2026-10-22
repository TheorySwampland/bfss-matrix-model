# SU(3) geometric recursive generator bridge

Date: 2026-10-22. Batch: 075. Status: a bounded comparison, after fixed physical energy factors, between the complete balanced geometric generator and the actual recursively extracted generator at ranks two and three. It gives a strict geometric Mourre estimate of order \(\lambda\), uniformly on sufficiently narrow relative positive-energy intervals for the original \(H_3\). The comparison includes the original physical cut rows, the retained section connection, the complete child generator and the original ground corrections. It does not yet establish uniform higher relative commutators at zero energy. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed operator

For \(m=2,3\), retain the actual physical Hamiltonian \(H_m=Q_m^2\), its ground projection \(\Pi_m\), and \(P_m=1-\Pi_m\). Let \(G_m\) be the complete balanced coordinate-flow generator constructed from the fixed recursive deformation. Use the original recursively extracted operators of [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md):

$$
\mathcal A_{m,\mathrm{raw}}=\sum_aL_a^*a_aL_a,
\qquad L_a=J_a^*\tau_a,
\qquad
a_a=a_{C_a}+\sum_{G\in\mathcal P_a}\mathcal A_{|G|}^0,
\qquad
\mathcal A_j^0=P_j\mathcal A_{j,\mathrm{raw}}P_j.
\tag{1}
$$

At rank two the retained model is the complete scalar center model. At rank three a proper model retains the entire SU(2) child. The original frame rows and scalar cuts in \(L_a\) are not replaced by normalized physical columns.

For a fixed real compact smooth physical energy factor \(F\), the result is

$$
\boxed{
F(H_m)\bigl(\mathcal A_{m,\mathrm{raw}}-G_m\bigr)F(H_m)
\in\mathcal B(\mathscr H_m),\qquad m=2,3.
}
\tag{2}
$$

The expression in (2) starts as the difference of forms on the physical smooth core and has a bounded self-adjoint extension. In particular, for the established homogeneous conjugate

$$
A_{m,\mathrm{hom}}
=\overline{F(H_m)P_m\mathcal A_{m,\mathrm{raw}}P_mF(H_m)},
\tag{3}
$$

there is an actual bounded self-adjoint \(d_{m,F}\) such that

$$
\boxed{
A_{m,\mathrm{hom}}
=\overline{F(H_m)G_mF(H_m)}+d_{m,F}.
}
\tag{4}
$$

No claim of norm-continuity of the \(G_m\)-orbit of \(d_{m,F}\) is part of (4). All filters in this note are fixed; their constants are not assigned a rate for shrinking positive-energy windows.

## Original-cut fast component

The fast estimate is needed for the literal \(\tau_a\), including a physical multiplier that does not commute with the fast projection. Write in its padded tube

$$
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f},
\qquad f=J^*\tau u,\qquad g=Q_{\mathrm f}\tau u.
\tag{5}
$$

The arbitrary-vector calculation in [homogeneous extraction](su3-homogeneous-extraction.md), equations (7)–(10), already uses these original physical cuts. Together with scalar slow weights, it gives

$$
Q_{\mathrm f}\tau:\mathcal D_b\longrightarrow L^2_{b+1/2},
\tag{6}
$$

where \(\mathcal D_b\) is the physical charge graph with the complete radius weight. The proof uses the retained extraction graph and the full-fast gap. It does not require \([\tau,P_{\mathrm f}]=0\).

The bootstrap equation of [filtered fast bootstrap](su3-filtered-fast-bootstrap.md) also remains exact in this placement:

$$
(D_{\mathrm f}-z_*)g
=Q_{\mathrm f}\tau(H_m-z_*)u
-b_{\mathrm{full}}f+Q_{\mathrm f}[H_m,\tau]u.
\tag{7}
$$

It follows by decomposing \(\tau u=Jf+g\). The retained fast projection is formed on the complete child space, and its compact kernel stays inside the padded boundary. Thus both \(Jf\) and \(g\) have the admitted minimal-form realization even when \(\tau\) is not a fiber scalar.

Every original derivative of \(\tau\) is either \(O(r^{-1})\), supported on a fixed compact inner collar, or bounded on the actual coercive fast/potential collar. The exact current \([H_m,\tau]=Q_m[Q_m,\tau]+[Q_m,\tau]Q_m\) is therefore in \(\mathcal Y_{b+1}\) for \(u,H_mu\in\mathcal D_b\), by the same coercive estimate on both \(u\) and \(Q_mu\) used in the cited bootstrap. Applying the single full-fast inverse in (7) proves

$$
\boxed{
Q_{\mathrm f}\tau\chi(H_m):
\mathcal H_b\longrightarrow
L^2_{b+3/2}\cap\mathcal D_{b+1}
}
\tag{8}
$$

for each fixed smooth compact \(\chi\). The rank-two proof is the same equation with the free retained center and no interacting child. Its gap, source blocks and coercive collar are the original rank-two ones.

The [filtered fast generator image](su3-filtered-fast-generator-image.md), equations (4)–(6), now applies to (8). In particular,

$$
\boxed{
G_mQ_{\mathrm f}\tau F(H_m)\in\mathcal B,
\qquad
Q_{\mathrm f}\tau F(H_m)\mathscr H_m\subset D(G_m).
}
\tag{9}
$$

This is the original-cut fast component. No commutator \([P_{\mathrm f},\tau]\) has been deleted: the field in (5), rather than \(\tau Q_{\mathrm f}u\), is used throughout (6)–(9).

## Retained section connection

In a proper chart use the exact unitary slice trivialization, including the physical density. The local product field has the retained velocity
\[
v_{\mathrm{ret}}=(V_2(B),x)
\]
and fast velocity \(-Y/2\). Its generator is denoted \(G_a^{\mathrm{prod}}\), and the retained geometric generator is \(G_2+a_x\). At rank two and in a regular chart the child term is absent.

Write the normalized intrinsic fast kernel as \(\omega_{B,x}(Y)\). In the flattened slice measure, the section defect is the actual kernel derivative

$$
\bigl(G_a^{\mathrm{prod}}J-J(G_2+a_x)\bigr)f
=-i\left(v_{\mathrm{ret}}\cdot\partial_{B,x}
-\frac12Y\cdot\partial_Y-\frac{d_{\mathrm f}}4\right)
\omega_{B,x}\,f,
\tag{10}
$$

with the intrinsic gauge/Clifford covariant derivative understood in the chosen trivialization. The slice density derivative has already been included by the unitary trivialization and the half-density generator; it is not an omitted scalar correction.

The leading fast quadratic matrix is homogeneous of degree one in \((B,x)\). Its normalized Gaussian therefore satisfies exactly
\[
\left(B\cdot\partial_B+x\cdot\partial_x
-\frac12Y\cdot\partial_Y-\frac{d_{\mathrm f}}4\right)\omega=0
\]
before the fixed compact fast profile is applied. The neutral fermion line and the intrinsic normal-frame transitions have degree zero under the same simultaneous scalar dilation. Differentiating the fixed profile and its normalization gives a Gaussian tail of every prescribed inverse power.

The actual complete child field has \(V_2(B)=B+b_2(B)\), with \(b_2\) and its required derivatives bounded. The uniform parameter bounds for the same fast vacuum give \(\|\partial_B\omega\|\le C/r\) on the full retained relative cone. Hence the remaining term \(b_2\cdot\partial_B\omega\) in (10) is bounded, uniformly over the complete child variable. The statement is unchanged under an exact physical frame transition, which conjugates this covariant derivative. Thus

$$
\boxed{
J^*G_a^{\mathrm{prod}}J
=G_2+a_x+K_a,
\qquad K_a\in\mathcal B.
}
\tag{11}
$$

The fixed inner collar is retained in the bounded term. This calculation differentiates the known section; it does not differentiate an unknown complementary vector or insert a point projection in the complete child.

The global field \(G_m\) can be compared with this local product on the original chart. On a noncoercive binary/regular overlap, the actual gauge alignment of [cluster-compatible deformation](su3-cluster-compatible-deformation.md), equations (13)–(14), gives a field difference \(O(|Y|^2/r)\), with its differentiated bounds. Its first-order action is bounded from the local physical charge graph to Hilbert space by the annular kinetic estimate with its \(r^{1/2}\) mass loss. The physical gauge action left by alignment is the finite full-fermion action and has bounded coefficient. On the fixed-width coercive transition, both vector corrections to ordinary dilation are bounded, and the actual separate kinetic coercivity controls their difference. The compact part is bounded after the fixed energy factors. Consequently replacing \(G_m\) by \(G_a^{\mathrm{prod}}\) in the retained filtered form costs a bounded form, with the original finite frame sum still present.

## Full slow radius in the energy insertion

For a proper retained model write

$$
K=H_2+T_x=S^2,
\qquad \rho_s=(1+|B|^2+|x|^2)^{1/2},
\qquad \mathcal F=SL-LQ_m.
\tag{12}
$$

The actual source \(\mathcal F\) has the original retained support, where \(\rho_s\asymp r\). Thus the established \(r\)-weighted source bound is also
\[
\|\rho_s\mathcal Fv\|\le C\|v\|_{D(Q_m)}.
\]
Moreover \([S,\rho_s]\) is bounded scalar-Clifford multiplication on the complete model space. The Fourier-Duhamel calculation of [actual energy comparison](su3-low-current-dini.md), equations (17)–(20), therefore works with \(\rho_s\) in place of the outer radius. For a fixed smooth \(\eta=1\) on \(\operatorname{supp}F\), it gives

$$
\boxed{
Z=(1-\eta(K))LF(H_m),
\qquad
\|\rho_s Z\|+\|\rho_s S Z\|<\infty.
}
\tag{13}
$$

In detail, the weighted Duhamel integral uses only the bounded commutator \([S,\rho_s]\) and the displayed source estimate. Its graph identity is \(SD_\varphi=D_\varphi Q_m+\varphi(S)\mathcal F-\mathcal F\varphi(Q_m)\). This proves both terms of (13) without commuting a model filter through the physical cut or assuming that its output remains in the original cone.

## Rank-two comparison

Complete the original squared physical cover by its compact and coercive pieces. Since \(G_2\) is first order,

$$
G_2=\sum_a\tau_aG_2\tau_a
\tag{14}
$$

on the common core, with all cover pieces included. The derivative terms cancel by \(\sum_a\tau_a^2=1\).

For a fast piece, insert \(\tau_aF(H_2)u=J_af_a+g_a\). Every term in its filtered form that contains \(g_a\) is bounded by (9) and symmetry. Equation (11), with no child term, identifies the retained term with the exact center-dilation form in \(\mathcal A_{2,\mathrm{raw}}\), up to a bounded term. The original scalar frame factors stay inside \(f_a\).

On a coercive piece, the physical charge form controls \(\rho\tau_aF(H_2)u\) and its charge graph. The exact all-charge Clifford form identity of [complete current domain](su4-complete-current-domain.md), equations (3)–(5), then bounds the filtered \(G_2\) form there. Its coefficients are scalar multiples of the bounded vector field derivatives and multipliers of size \(O(\rho)\). The compact piece uses local regularity. This proves (2) at rank two.

The actual rank-two ground correction \(\mathcal A_2^0-\mathcal A_{2,\mathrm{raw}}\) is bounded by the established ground-image estimate. Hence for every fixed compact smooth \(\eta_2\),

$$
\eta_2(H_2)(G_2-\mathcal A_2^0)\eta_2(H_2)
\in\mathcal B.
\tag{15}
$$

## Complete rank-three child term

Apply the same decomposition to rank three. The fast terms and the regular retained terms are already treated by (9)–(11). In a proper retained row the only remaining difference is

$$
E_2=G_2-\mathcal A_2^0
\tag{16}
$$

on the complete child factor. Let \(f=LF(H_3)u\) and split \(f=\eta(K)f+Zu\), with \(Z\) from (13). Choose \(\eta_2(H_2)=1\) on the nonnegative child energies admitted by \(\eta(K)\). Nonnegativity and the exact product spectral resolution give \(\eta_2(H_2)\eta(K)=\eta(K)\). Therefore the low-low form of (16) is bounded by (15), with the complete outer spectator retained.

The remaining terms are bounded using the full slow weight in (13). The all-charge Clifford identity, now at child rank two, yields the weak form estimate

$$
|\langle u,G_2v\rangle|
\le C\|u\|_{D(Q_2)}
\bigl(\|\rho_2v\|+\|\rho_2Q_2v\|\bigr).
\tag{17}
$$

For clarity, each anticommutator pairs \(Q_{2,\alpha}u\) with a multiplier of size \(O(\rho_2)\) applied to \(v\), or pairs \(u\) with that same multiplier applied to \(Q_{2,\alpha}v\). Thus both weights in (17) are on \(v\); no unweighted ordinary kinetic estimate is being used.

The actual recursive generator estimate also gives
\[
\|\rho_2^{-1}\mathcal A_2^0u\|
\le C\|u\|_{D(Q_2)}.
\]
By symmetry this bounds its pairing with \(v\) by \(C\|u\|_{D(Q_2)}\|\rho_2v\|\). Since \(\rho_2\le\rho_s\) and the complete model charge graph controls each child charge, (13), (17) and this estimate bound every cross term and the high-high term in (16). This proves the proper-row comparison, including the complete child output outside its original input cone.

Summing the original finite rows and the compact/coercive pieces proves (2) at rank three. Finally \(\mathcal A_{m,\mathrm{raw}}\Pi_m\) is bounded finite rank by the accepted ground-image theorem. Its exact two-sided subtraction changes the filtered operator by a bounded self-adjoint term. The self-adjoint filtered realizations agree with (4) on their common physical core, so bounded-perturbation uniqueness gives the operator identity (4), with the same domain as the filtered geometric realization.

## Uniform relative-shell positivity

Now take \(m=3\), abbreviate \(H=H_3\), and choose the fixed \(F\) equal to one on \([0,\delta_0]\). The actual [homogeneous first current](fixed-rank-homogeneous-first-current.md), equation (7), gives, after fixing \(\delta_0>0\) sufficiently small,

$$
E_{(0,\delta_0)}(H)\,i[H,A_{3,\mathrm{hom}}]\,E_{(0,\delta_0)}(H)
\ge c_0 H E_{(0,\delta_0)}(H),
\qquad c_0>0.
\tag{18}
$$

Put \(d=d_{3,F}\) from the actual operator identity (4). Fix once and for all

$$
0<\varepsilon\le
\min\left\{\frac14,\frac{c_0}{8(1+\|d\|)}\right\},
\qquad
I_\lambda=((1-\varepsilon)\lambda,(1+\varepsilon)\lambda),
\qquad E_\lambda=\mathbf1_{I_\lambda}(H).
\tag{19}
$$

For \((1+\varepsilon)\lambda<\delta_0\), the two factors \(F(H)\) are exactly one on this spectral interval. The current of their geometric sandwich consequently agrees there with the current of \(G_3\). Moreover the bounded correction has the sharper interval estimate

$$
\boxed{
E_\lambda[H,d]E_\lambda
=E_\lambda[H-\lambda,d]E_\lambda,
\qquad
\|E_\lambda[H,d]E_\lambda\|
\le2\varepsilon\lambda\|d\|.
}
\tag{20}
$$

Equations (4) and (18)–(20) therefore imply

$$
\boxed{
E_\lambda\,i[H,G_3]\,E_\lambda
\ge\frac{c_0}{2}\lambda E_\lambda
}
\tag{21}
$$

uniformly over all such \(\lambda\). The localized geometric first current also has an \(O(\lambda)\) upper norm bound, from the actual relative bound for the homogeneous first current and (20). The generator \(G_3\), the original Hamiltonian, all cuts, and \(d\) remain fixed. Only the relative spectral interval moves.

This deduction needs neither norm-continuity of the geometric orbit of \(d\) nor mollification of \(d\). The small factor is the width of the spectral interval in (20). In particular it does not identify a fixed-band compact Mourre remainder with a uniform small-energy remainder.

## Remaining quantitative requirement

Equation (4) is an actual bounded identity for the original homogeneous conjugate. It keeps every original cut and complete child; it does not modify the fixed penalty reference \(h_3=H_3+C_3C_3^*\), its source Gram, or its principal ground and point coordinates.

The comparison and (21) do not give higher relative currents or a second mixed inverse-energy generator bound. The established ordinary \(C^3(G_3)\) estimate and the actual order-\(\lambda\) first-current estimate are now available for the same original \(H_3\) and \(G_3\). The higher normalized commutator constants and weighted source conversions still need their own energy-order estimates. No bound \(\kappa<1/2\) or real-boundary Hölder exponent above \(1/2\) is asserted here.

The fixed modified reference \(h_3\) is not substituted for \(H_3\) in (18)–(21). Such a substitution would require its actual relative low-energy current, including the complete penalty commutator. The present original-child estimate can instead be used in the unchanged zero-Schur formulas that already retain that penalty and all its source couplings.
