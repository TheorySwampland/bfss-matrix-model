# Target-height compact core response

Date: 2026-10-16. Batch: 051. Status: the finite normal, prepared inner, outgoing outer, and compact-source constructions combine to give a height-independent compact core family with a uniform centered graph bound and a nonzero actual fixed-section response at $\eta=h^{2/3}$. More generally the same family works for every fixed height exponent $0<\beta<3/4$. The complete-frame background bound includes its required factor of $\eta$. The deduction awaits independent review. This is a positive-height forced-response result; it does not settle the existence of a normalizable excited BFSS eigenstate.

The unit [ENTRY](../ENTRY.md) was read in full. The ingredients are the actual [finite terminal normal packet](finite-terminal-normal-packet.md), [prepared inner finite transport](prepared-inner-finite-transport.md), [finite outgoing root transport](finite-outgoing-root-transport.md), and [well-prepared compact core source](well-prepared-entry-core-source.md). The signed resolvent inequality and complete-frame algebra are those of [shrinking-height correlated source](shrinking-height-correlated-source.md). This note identifies their common chart, entry data, overlap, error topology, and detector before combining them.

## Result

Put

$$
\varepsilon=h^{1/3},\qquad E=\varepsilon^{-4},\qquad
T_h=E(P_h-1),\qquad R_h(z)=(T_h-z)^{-1}.
\tag{1}
$$

Fix a real offset $x$ in a compact interval and a sufficiently small fixed outgoing section $r\asymp\delta$. There is an actual physical source $g_h(x)$, independent of the imaginary height, with

$$
\|g_h(x)\|=1,\qquad \|T_hg_h(x)\|\le C,
\tag{2}
$$

microlocally supported in a shrinking core of physical canonical radius $O(h^{7/24})$. It retains the complete Clifford module, the ordinary representation, canonical-conjugation sign, inherited half-return, and all actual finite carrier and occupation selections. For the physical fixed-section probe $D_{\delta,h}$,

$$
\boxed{
\|D_{\delta,h}R_h(x+ih^{2/3})g_h(x)\|
\ge c_{\delta,x}h^{1/6}.
}
\tag{3}
$$

The same source gives (3), with the same power $h^{1/6}$ and a constant allowed to depend on $\beta$, when $h^{2/3}$ is replaced by $h^\beta$ for any fixed $0<\beta<3/4$.

Complete this source by the actual physical finite-frame algorithm. With its isometric frame $\mathcal J_h$, define

$$
Q_h=I-\mathcal J_h\mathcal J_h^*,\qquad
B_h=Q_hT_hQ_h,\qquad
\mathbf F_h=Q_hT_h\mathcal J_h.
\tag{4}
$$

Then the actual complete-frame background satisfies

$$
\boxed{
\|D_{\delta,h}(B_h-x-ih^{2/3})^{-1}\mathbf F_h\|
\ge c_{\delta,x}h^{5/6}.
}
\tag{5}
$$

For $0<\beta<3/4$ its corresponding bound is $c_{\delta,x,\beta}h^{\beta+1/6}$. No scalar reduction of the frame resolvent is used.

## Common finite construction

Use the fixed choices

$$
N_{\mathrm{normal}}=24,\qquad L=h^{-1/24},\qquad
r_0=\varepsilon L=h^{7/24},\qquad r_1=h^{11/60}.
\tag{6}
$$

All physical pieces are constructed in the same exact compact periodic $U_{4,h}U_{5,h}$ chart, after the scalar Bohr/Maslov and full Clifford orbit gauges. The central graph, exact eikonal, full Hessian, and central finite-fiber coefficient are transported through both unitaries. The weight-five change preserves the leading quartic symbol and the weighted bounds; its mean is retained. The outer factorization uses this transported graph and these transported coefficients. It does not splice a weight-four-chart root to a different inner phase.

The normal packet $u_{x,24}$ is defined by 24 convergent terminal integrals for the complete actual normal operator. Its source $f_{x,24}=(K-x)u_{x,24}$ has the fixed weighted moments and centered graph required by the core-source calculation. Its outgoing flux is the original positive selected flux. This finite construction does not choose a self-adjoint normal extension.

The inner tube is constructed on $[r_0,2r_1]$. Its mean boundary value comes from this normal packet, including the full first terminal coefficient $v_{1,x}$. On the compatible fast-angle mean it uses the complete averaged quadratic and finite-fiber radial transport. On the complementary angular modes it uses the local inverse of $\Omega D_\theta$. Twenty-four finite corrections give an exact finite residual identity; no freely transported angular entry transient is imposed. The finite differential representative has fluctuation degree 19, and its smooth Taylor remainder and bounded graph-FIO remainder are applied only once after the corrections.

The inner entry calculation explicitly supplies the common first terminal correction and the first two ordered mixed-cubic interactions. In the full common covariant transport frame, its complete collar difference satisfies

$$
\begin{aligned}
\|\mathfrak D_y^j\delta a\|
&\le C_j\left(\varepsilon L^4+\varepsilon^2L^5
+\varepsilon^2L^3+L^{-3/2}\right),&&0\le j\le3,\\
\|\varepsilon^{-1}\mathfrak D_\theta\mathfrak D_y^j\delta a\|
&\le C_j\left(\varepsilon L^5+\varepsilon L^3+L^{-1/2}\right),&&0\le j\le1.
\end{aligned}
\tag{7}
$$

Here $y=r/\varepsilon$. These are the exact hypotheses of the complete entry-current graph calculation, with interaction exponent $3/2$. The leading phase mismatch is independent of the fast angle. All larger periodic matrix and flat-quadratic factors are unshifted common micromotion. In particular, the real-energy terminal term $-i\sqrt{21}\,x\,y^{-1}v_0$ is present on both sides. A small undifferentiated mismatch alone would not suffice for this step.

At the outer overlap, the inner construction supplies the required fixed transverse and ordinary angular moments, and after removal of the exact phase,

$$
\frac{hD_r}{r_1^2}=O(h^{3/10})
\tag{8}
$$

through a fixed derivative order exceeding the outer requirement. This establishes actual outgoing radial microlocalization. It is not inferred from the norm of the residual. The inner moment scales are the outer scales: even width $\sqrt{h/r}$ and momentum $\sqrt{hr}$, odd width $\varepsilon$ and momentum $r\varepsilon$, with outer angular increment bounded at scale $h+\varepsilon^2r^3$.

The outer tube starts at $r_1$ with the inner flux datum and overlaps the inner construction on $[r_1,2r_1]$. Four finite symmetric factorization steps retain the full Clifford fiber. A degree-five Taylor polynomial in fluctuations and eight finite Duhamel corrections relative to the exact quadratic and full finite-fiber transport then construct the outer wave. The compact self-adjoint tangential evolution is used only for an $L^2$ Duhamel comparison on the switch collar; no nonlinear polynomial moment-preservation theorem is assumed. The complete switch current has the same residual bound as the two waves, with no extra power loss.

## Actual bulk error

The estimates just described are norms of the actual original-energy residual in the physical Hilbert space, after the common graph map. They include the finite representative remainders, cone cutoffs, and the switch current. Their fixed physical graph versions needed for the finite selections follow from the same compact-phase localization and the stated finite moment ladders. No bounded-operator graph-FIO remainder is differentiated inside the transport recursion.

The inner bound is

$$
\|e_{\mathrm{inner},h}\|
\le C\left(h^{97/240}+h^{1/2}\sqrt{|\log h|}
+h^{11/16}\right).
\tag{9}
$$

The outer bound is

$$
\|e_{\mathrm{outer},h}\|
\le C\left(h^{3/8}+h^{13/24}
+h^{3/5}\sqrt{|\log h|}\right).
\tag{10}
$$

The three outer terms are respectively the finite fluctuation Taylor remainder, the symmetric factorization remainder, and the last finite Duhamel insertion. The overlap estimate bounds its complete current by the right sides of (9)--(10). Thus the assembled tube $V_h$, with its entry and fixed-section endpoint cutoffs, obeys the exact physical identity

$$
(T_h-x)V_h=-J_{\mathrm{in},h}+J_{\delta,h}
+e_{\mathrm{bulk},h},
\qquad
\boxed{\|e_{\mathrm{bulk},h}\|\le Ch^{3/8}=o(\varepsilon).}
\tag{11}
$$

Its norm and complete outer current satisfy

$$
\|V_h\|=O(L^{-1/2}),\qquad
\|J_{\delta,h}\|\le C_\delta\varepsilon^{-1/2}.
\tag{12}
$$

The first estimate follows from the flux measure $\varepsilon r^{-2}dr$ and the bounded finite amplitudes. At the fixed section, the actual radial velocity and cutoff derivative give the second; the additional finite terms have the same fixed moment bounds and smaller errors. The probe $D_{\delta,h}$ is the actual outgoing graph probe containing this outer current, up to arbitrary-power cutoff errors. It is a physical phase-space section, not a sharp configuration-space annulus.

## Compact source and sign

Let $I_h^{(5)}$ be the common exact periodic compact transfer and set

$$
p_h=I_h^{(5)}(\chi_Lu_{x,24}),\qquad
G_h=(T_h-x)p_h-J_{\mathrm{in},h},\qquad U_h=p_h+V_h.
\tag{13}
$$

The source is changed explicitly inside the shrinking entry region. It includes the actual inner-transfer defect and the complete entry-current discrepancy. Equations (7) and the source-specific identity $K\chi_Lu_{x,24}=x\chi_Lu_{x,24}+\chi_Lf_{x,24}+[K,\chi_L]u_{x,24}$ are precisely what give the source theorem's centered graph bound. That theorem yields

$$
\begin{aligned}
0<c\le\|G_h\|&\le C,\qquad \|T_hG_h\|\le C,\\
G_h-I_h^{(5)}(\chi_Lf_{x,24})&=o(1),\qquad
D_{\delta,h}G_h=O(h^M)\quad\text{for each fixed }M.
\end{aligned}
\tag{14}
$$

In particular the source includes no bulk forcing through the outer detector. There is no omitted fixed source tail in the residual (11): the source is defined by the exact difference (13), with the growing core cutoff $L$. The terminal order is used here to provide its bounded weighted source graphs.

Combining (11) and (13) gives

$$
(T_h-x)U_h=J_{\delta,h}+G_h+e_{\mathrm{bulk},h},
\qquad \|U_h\|\le C.
\tag{15}
$$

The fixed physical phase and configuration cutoffs, together with the finite smooth construction, make $U_h$ an actual physical domain vector. The source graph assertion in (14) likewise concerns the physical operator domain.

The normal selected flux and (12)--(14) imply

$$
\operatorname{Im}\langle U_h,G_h\rangle
\longrightarrow
\operatorname{Im}\langle u_{x,24},f_{x,24}\rangle
=-\mathfrak f/2<0.
\tag{16}
$$

For this pairing one first compares on a fixed normal compact set, uses the established compact transfer there, and then lets that set grow. The normal tails, exact unitary factors, and bounded transfer control the remainder. The tube has norm $o(1)$ and the added core-source terms tend to zero. Self-adjointness of the actual physical $T_h$, applied to (15), therefore gives

$$
\operatorname{Im}\langle J_{\delta,h},U_h\rangle\le-b<0
\tag{17}
$$

for all sufficiently small allowed $h$. The selected normal flux floor makes $b$ uniform over the actual finite choices. Applying one common actual denominator-cleared commuting map to (15) preserves its exact identity; the compact-phase graph bounds preserve its error rate. Every completion and normalization uses this same physical source family.

## Height and full frame

For a self-adjoint $T$, an identity $(T-x)U=J+G+e$ with the sign (17) implies the exact correlated inequality

$$
\operatorname{Im}\langle J,(T-x-i\eta)^{-1}G\rangle
\le-b+\frac{(\eta\|U\|+\|e\|)^2}{4\eta}.
\tag{18}
$$

This uses the positive resolvent spectral identity and its normality. Insert (11), (12), and (15). At $\eta=h^{2/3}$ the error in (18) tends to zero; its potentially largest squared-error term is $O(h^{1/12})$. For any fixed $0<\beta<3/4$, it tends to zero at $\eta=h^\beta$ as well. The detector contains $J_{\delta,h}$, so (12), (14), and (18) give (3) for $g_h=G_h/\|G_h\|$.

The centered graph bound (14) permits the actual balanced complete-frame construction. Its columns remain microlocal in the shrinking core after the finite charge and Haar operations. Hence

$$
\|D_{\delta,h}\mathcal J_h\|=O(h^M)
\quad\text{for every fixed }M.
\tag{19}
$$

Let $\mathcal G_h(z)=\mathcal J_h^*R_h(z)\mathcal J_h$. The exact full-matrix Schur identity is

$$
(B_h-z)^{-1}\mathbf F_h\mathcal G_h(z)
=\mathcal J_h\mathcal G_h(z)-R_h(z)\mathcal J_h,
\qquad \|\mathcal G_h(z)\|\le\eta^{-1}.
\tag{20}
$$

Consequently

$$
\|D_{\delta,h}(B_h-z)^{-1}\mathbf F_h\|
\ge\eta\|D_{\delta,h}R_h(z)\mathcal J_h\|
-\|D_{\delta,h}\mathcal J_h\|.
\tag{21}
$$

The source in (3) is an actual column of this frame with its prescribed coefficient-slot identification. Equations (3), (19), and (21) prove (5), including its single factor of $\eta$. This does not identify the normalized source response with the background coupling response.

## Scope

The height-independent source (13) is a newly prepared compact core source. Norm proximity to an older source is not used to transfer a small-height resolvent assertion. The construction is finite at every stage, retains the exact central excursion, all transverse directions, and the complete Clifford mean, and uses the actual physical operator and probe. The separate [radial recursion obstruction](fast-angular-radial-recursion-obstruction.md) remains valid: the present result avoids its freely transported angular transient by local fast-angle inversion in the inner region.

The positive-height result supplies neither a real-axis radiation Gram nor a reflection coefficient for the subsequent excursion. In particular it does not prove a positive on-shell width, exclude all normalizable excited states, or construct one. Those questions remain beyond the present fixed-section forced-response statement.
