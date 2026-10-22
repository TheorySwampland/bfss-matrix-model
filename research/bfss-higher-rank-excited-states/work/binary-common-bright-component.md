# Binary common bright component

Date: 2026-10-22. Batch: 073. Status: the original source has a quantitatively sized interval on which its radiation is positive and its original comparison error and compact-return product are simultaneously small. The width retains the actual finite physical return constant; no smallness of that constant is assumed. A separate new estimate gives a global weighted Hölder modulus for the original direct exterior row. No uniform polynomial component width or prescribed-center value is proved. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The source, complete cap, fixed speed, restored ordinary type, exact child operator, wave operator, and coherent histories are unchanged. The new inputs already established in batch 069 are the actual order-eight physical remainder in [original error accuracy](binary-original-error-accuracy.md) and the common positive open set in [refined observer overlap](binary-refined-observer-overlap.md). The argument upgrades the source-only interval in [quantitative radiation interval](binary-quantitative-radiation-interval.md) to a common interval for the original source and error. It does not infer an interval width from exceptional-set measure alone.

## Common interval

Write

$$
a_h(E)=\mathscr F_{\rm ch}s_h(E),\qquad
\tau_h=h^{9/2},\qquad
\delta_{5,h}(E)=\mathscr F_{\rm ch}e_{0,5}(E),
\tag{1}
$$

where \(e_{0,5}\) is the original raw filtered fifth-order error. Its original selected compact-response product and direct exterior row are

$$
q_{5,h}(E)=D_{5,h}(E)-\Pi(E)\delta_{5,h}(E),\qquad
D_{5,h}(E)=\Gamma_{{\rm ext},h}^{\Pi}(E)(\eta_\infty e_{0,5}),\qquad
\sup_E\|D_{5,h}(E)\|\le C_{\rm ext}\tau_h.
\tag{2}
$$

The cutoff \(\Pi\) is the original selected output cutoff. The source coefficient \(a_h\) is not replaced by \(\Pi a_h\).

Use an original Gaussian-core center \(|E_c-E_0|\le L_0\nu\sqrt h\). The resolution \(\delta_h\) can be either

$$
\delta_h=h^a,\quad \tfrac12<a<1,
\qquad\text{or}\qquad
\delta_h=\frac{16h}{t_0}\lceil A\log(1/h)\rceil,
\quad A\log2>6,
\tag{3}
$$

with the fixed buffer time and compact cardinal filter of [logarithmic radiation window](binary-logarithmic-radiation-window.md) in the second case. Let \(I_{c,h}=[E_c-\delta_h,E_c+\delta_h]\). Retain the full physical threshold set and its distinct-point count in the fixed positive observation buffer:

$$
\Sigma_{2,h}^{+}=h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr),\qquad
M_h=\#(\Sigma_{2,h}^{+}\cap I_*),\qquad
r_h=\varepsilon_0\frac{h^5\delta_h^2}{1+M_h}.
\tag{4}
$$

The fixed \(\varepsilon_0>0\) is sufficiently small for the original positive cross estimate. No admitted-sector count is substituted for \(M_h\).

Let \(\mathfrak D_{h,c}\ge1\) be the actual source-independent strong-clock constant on the finite nonthreshold cover described below. Then there are fixed positive constants \(c,C_*\) and an interval \(J_{c,h}\subset I_{c,h}\) such that

$$
\boxed{
\begin{aligned}
|J_{c,h}|&\ge c\min\!\left\{r_h,\frac{h^{13/2}}{\mathfrak D_{h,c}^{2}}\right\},\\
\operatorname{dist}(J_{c,h},\Sigma_{2,h}^{+})&\ge3r_h,\\
\|a_h(E)\|&\ge ch^{9/4},\\
k_{s_hs_h}(E)&\ge ch^{9/2},\\
\|\delta_{5,h}(E)\|+\|q_{5,h}(E)\|&\le C_*h^{9/2}
=o(h^{13/3}),\qquad E\in J_{c,h}.
\end{aligned}}
\tag{5}
$$

All statements in (5) use the canonical continuous representatives on the full physical nonthreshold axis. Parent point-state poles retain their established nonradiating interpretation. The comparison-error estimate is for the full original channel transform; the compact product still has its original selected output cutoff.

The interval lies inside a connected component of the open set defined by slightly weaker strict versions of (5), for example half the stated amplitude constant and twice the error constant. Thus (5) is a lower bound for an actual common bright and small-error component. It need not contain \(E_c\). The constants \(M_h\) and \(\mathfrak D_{h,c}\) may grow, so this is not a uniform polynomial width.

## Actual starting point

The finite-order recursion and physical filter bridge give, on a fixed observation interval containing all windows in (3),

$$
\boxed{
\delta_{5,h}(E)=b_h(E)+\mathscr F_{\rm ch}R_{8,h}(E),\qquad
\|b_h\|+\|T_Kb_h\|\le Ch^5,\qquad
\|R_{8,h}\|+\|\rho R_{8,h}\|\le Ch^8.
}
\tag{6}
$$

The identity is the unselected version of (4) in the original-accuracy note; exact intertwining gives it before inserting \(\Pi\). In its raw convention, \(b_h=\zeta(K_h)(\alpha_5-\alpha_9)\) and \(R_{8,h}=\zeta(H_h)(W_h\alpha_9-d_0)\), where \(\zeta\) is the fixed bridge filter and \(d_0\) is the original fifth-order column. The latter vector is the sum of the actual ninth-order Cook remainder and the physically filtered difference of the ninth- and fifth-order initial columns. Both initial columns use the same original physical normalization. A different scalar normalization of the observing detector is accounted for when converting the starting point below, using the correction \(\nu_{5,h}\) in (32) of the overlap note, whose clock graph is \(O(h^5)\). No new source is substituted for \(e_{0,5}\) in (2).

The two-error taper of (23)–(34) in the overlap note supplies an open set \(O_{c,h}\) with a point \(E_*\) satisfying strict margins

$$
\begin{aligned}
|E_*-E_c|&<\delta_h/2,\qquad
\operatorname{dist}(E_*,\Sigma_{2,h}^{+})>4r_h,\\
\|a_h(E_*)\|&\ge 2c_a h^{9/4},\qquad
\|\delta_{5,h}(E_*)\|\le C_0h^{9/2}.
\end{aligned}
\tag{7}
$$

Here \(c_a>0\) is chosen below the fixed Gram threshold. The original scalar-normalization correction changes \(C_0\) only by a fixed amount. The construction retains the full original cross pairing, not a selected channel pairing.

For the logarithmic resolution, the original cardinal filter already supplies the same positive cross and detector-density bounds, \(ch^2\delta_h\) and \(Ch^{-1/2}\delta_h\). Removing the refined error sets costs \(O(h^3)\). Since \(h^3/(h^2\delta_h)=O(1/\log(1/h))\), the same two-error and threshold tapers prove (7). No increasing-order physical reconstruction is needed for this extension.

The starting set also retains the actual aggregate estimates

$$
|O_{c,h}|\ge ch^5\delta_h^2,\qquad
\int_{O_{c,h}}w_{c,h}\|a_h(E)\|^2\,dE\ge ch^{9/2}\delta_h,\qquad
\int_{O_{c,h}}w_{c,h}j_h(E)\,dE\ge ch^{9/2}\delta_h,
\tag{8}
$$

with the same bounded observation weight and unchanged complete cap as in the overlap note. These are aggregate statements about \(O_{c,h}\), not about the quantitative interval in (5).

## Common physical clock

Cover the compact threshold-safe part of the observing support by inner intervals of radius \(r_h/2\), with middle plateaux of radius \(r_h\) and larger nonthreshold intervals of radius \(2r_h\). Let \(\chi_j\) equal one on the middle plateau and be supported in the larger interval. Use the actual physical clock \(T_j\), pole complement \(Q_j\), complete weighted current defect \(B_{h,j}\), and physical LAP constant \(\mathcal L_{h,j,\theta}\) of [strong channel clock](binary-strong-channel-clock.md). Set

$$
\mathfrak D_{h,c}
\ge\max_j\left\{
1+\|T_jQ_j\chi_j(H_h)\rho^{-1}\|
+h\mathcal L_{h,j,\theta}\|B_{h,j}\|
+h\|\chi_j'\|_\infty
\right\}.
\tag{9}
$$

Enlarge this constant for the actual smooth channel identifications and clock cutoffs, as in the preceding source-width theorem. It is finite at each fixed \(h\). The dependence on the shrinking patch radius, including \(h/r_h\), finite parent-pole moments, and all physical return terms is retained. This is an operator constant valid for both physical inputs below; an optimized constant for only one source would not suffice.

The strong residence identity and the actual weighted norms \(\|\rho s_h\|\le C\), \(\|\rho R_{8,h}\|\le Ch^8\) give, on each middle plateau,

$$
\|\partial_E a_h\|_{L^2}\le Ch^{-1}\mathfrak D_{h,c},\qquad
\|\partial_E\mathscr F_{\rm ch}R_{8,h}\|_{L^2}\le Ch^7\mathfrak D_{h,c}.
\tag{10}
$$

The globally retained coefficient in (6) has

$$
\|\partial_E b_h\|_{L^2}\le Ch^4.
\tag{11}
$$

This last bound uses the actual retained clock graph and its fixed strict outer-momentum plateau. It does not apply a physical clock estimate to \(b_h\).

Choose the inner interval containing \(E_*\). For \(|E-E_*|\le r_h/2\), the segment stays in its middle plateau. Equations (6), (10), and (11) give

$$
\begin{aligned}
\|a_h(E)-a_h(E_*)\|
&\le Ch^{-1}\mathfrak D_{h,c}|E-E_*|^{1/2},\\
\|\delta_{5,h}(E)-\delta_{5,h}(E_*)\|
&\le C\bigl(h^4+h^7\mathfrak D_{h,c}\bigr)|E-E_*|^{1/2}.
\end{aligned}
\tag{12}
$$

Set

$$
\Delta_{h,c}=c_0\min\!\left\{r_h,\frac{h^{13/2}}{\mathfrak D_{h,c}^{2}}\right\},
\qquad
J_{c,h}=(E_*-\Delta_{h,c},E_*+\Delta_{h,c}).
\tag{13}
$$

Take \(c_0>0\) fixed and sufficiently small for the first line of (12). The source variation is at most \(c_a h^{9/4}\). The second line costs only

$$
C\sqrt{c_0}\left(
\frac{h^{29/4}}{\mathfrak D_{h,c}}+h^{41/4}
\right)
=o(h^{9/2}),
\tag{14}
$$

uniformly for every \(\mathfrak D_{h,c}\ge1\). The same possibly large return constant appears in the source radius and the residual variation, and cancels in the latter term. No upper bound or smallness hypothesis for it is being used.

Equations (7), (12)–(14) prove the amplitude and full comparison-error bounds in (5). The compact-return bound follows directly from (2), using the uniform exterior row bound and the bounded original \(\Pi\). The positive physical density follows from the continuous spectral Gram comparison \(k_{s_hs_h}\ge\|a_h\|^2\). Threshold distance and containment in \(I_{c,h}\) follow from (7), \(\Delta_{h,c}\le c_0r_h\), and \(r_h\ll\delta_h\).

## Exterior row modulus

There is also a global weighted modulus for the original direct exterior row, independent of any physical core LAP constant. Use the fixed ambient channel identification of [coherent principal-value regularity](binary-coherent-pv-regularity.md), and retain the actual cutoff seminorm

$$
L_{\Pi,1/4}(h)=
\sup_{0<|E-F|\le1}
\frac{\|\Pi(E)-\Pi(F)\|}{|E-F|^{1/4}}.
\tag{15}
$$

The estimate is

$$
\boxed{
\|D_{5,h}(E)-D_{5,h}(F)\|
\le C\left(h^4+h^{9/2}L_{\Pi,1/4}(h)\right)|E-F|^{1/4}.
}
\tag{16}
$$

This holds on the fixed exterior energy rectangle with the original strictly open output cutoff. Its constants are uniform over retained child thresholds, angular degrees, and multiplicities. It is a Hölder estimate for a row paired with a one-position-moment source, not a claim that a fixed-energy derivative exists.

Here is the actual exterior argument. Write \(g_h(E)\) for the free retained Dirichlet inverse, \(V_h(E)\) for the complete Schur interaction, and \(f_E\) for the retained incident physical column before its final output cutoff, on the same auxiliary strict-open plateau used in the cited incident-column estimate. The accepted inverse and bootstrap are

$$
\begin{aligned}
N_h(E)&=(1+g_h(E)V_h(E))^{-1},\qquad
\|N_h(E)\|_{X_{h,-1}\to X_{h,-1}}\le2,\\
\|f_E\|_{X_{h,-3/4}}&\le Ch^{-1/2},\qquad
\|V_h(E)f_E\|_{Y_{h,7/4}}\le Ch^{3/2}.
\end{aligned}
\tag{17}
$$

They use the same exterior and its existing Neumann inverse. In the threshold-uniform increment estimate of the coherent regularity note, take \(\alpha=1/4\), output weight \(p=1\), and input weight \(q=7/4\). All its strict conditions hold: \(p,q>\alpha+1/2\) and \(p+q>2+2\alpha\). Therefore, with \(d=|E-F|\le1\),

$$
\|g_h(E)-g_h(F)\|_{Y_{h,7/4}\to X_{h,-1}}
\le Ch^{-5/2}d^{1/4}.
\tag{18}
$$

For the free admitted incident column, the existing zeroth and first weighted bounds are \(Ch^{-1/2}\) in \(X_{h,-3/4}\) and \(Ch^{-3/2}\) for its energy derivative in \(X_{h,-7/4}\). Weighted interpolation, with parameter \(1/4\), gives

$$
\|\Phi_{0,h}^-(E)-\Phi_{0,h}^-(F)\|_{X_{h,-1}}
\le Ch^{-3/4}d^{1/4}.
\tag{19}
$$

The interpolation includes the semiclassical form derivatives in \(X\); it follows term by term from weighted Cauchy–Schwarz on the fixed exterior. The original positive outer-momentum lower bound and angular bound \(h\ell\le C\) make the two input constants uniform.

Subtract the two exact exterior equations:

$$
f_E-f_F=N_h(E)\left[
\Phi_{0,h}^-(E)-\Phi_{0,h}^-(F)
-(g_h(E)-g_h(F))V_h(F)f_F
-g_h(E)(V_h(E)-V_h(F))f_F
\right].
\tag{20}
$$

The three terms have respective \(X_{h,-1}\) bounds
\(Ch^{-3/4}d^{1/4}\), \(Ch^{-1}d^{1/4}\), and \(Ch^{-1/2}d\). For the last, use the actual holomorphic Schur estimate \(V_h(E)-V_h(F)=O(h^2d)\) from \(X_{h,-3/4}\) to \(Y_{h,7/4}\), and the existing asymmetric free inverse of size \(Ch^{-2}\). Thus

$$
\|f_E-f_F\|_{X_{h,-1}}\le Ch^{-1}d^{1/4}.
\tag{21}
$$

The full physical column is \(\Phi_{{\rm ext},h}^-(E)=T_h(E)f_E\), with \(T_h(E)=\mathcal I_h-R_{Q,h}(E)b_{{\rm mix},h}\). Here \(b_{{\rm mix},h}\) is the actual Hamiltonian mixed block, distinct from the retained coefficient \(b_h\) in (6). The complete eliminated weighted norm in (5) of the strong-clock note gives a uniformly bounded map from \(X_{h,-1}\) to \(\mathcal H_{-1}\), and an energy increment of size \(Chd\) for its eliminated part. Here \(\|u\|_{\mathcal H_{-1}}=\|\rho^{-1}u\|\). Consequently

$$
\|\rho^{-1}(\Phi_{{\rm ext},h}^-(E)-\Phi_{{\rm ext},h}^-(F))\|
\le Ch^{-1}d^{1/4}.
\tag{22}
$$

The complementary inverse's noncompact tail is retained in this weighted bound. Restoring \(\Pi\) adds at most \(Ch^{-1/2}L_{\Pi,1/4}(h)d^{1/4}\). Pair against the unchanged source \(\eta_\infty e_{0,5}\), whose first-position norm is \(Ch^5\), to obtain (16).

Equation (16) can preserve a specified strict level of \(q_{5,h}\) on a smaller interval if desired. Its own sufficient radius is

$$
c\frac{h^2}{\bigl(1+h^{1/2}L_{\Pi,1/4}(h)\bigr)^4}.
\tag{23}
$$

The main common-component theorem (5) does not need this extra radius: it controls the full comparison error first and then uses the uniform direct-row bound. Thus no unproved uniform cutoff seminorm is hidden in (5).

## Scope

The quantitative interval controls original-source brightness and the original comparison and compact-return errors simultaneously. Its return constant is explicit and need not be small, but is not bounded uniformly in \(h\). The full threshold count remains in its radius. The prescribed center is only localized within the original polynomial or logarithmic observing window.

The unchanged cap has the positive aggregate current in (8). Choosing a positive-current Lebesgue point in the starting open set also supplies some smaller interval inside a common bright component with positive average current. The global cap remainders do not give a lower bound for the width of that current-positive interval, nor positive current on the whole quantitatively sized interval in (5). No full matching-kernel coverage or positive BFSS eigenvalue follows.
