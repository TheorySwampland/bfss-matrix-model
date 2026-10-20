# Binary quantitative radiation interval

Date: 2026-10-20. Batch: 068. Status: the unchanged mesoscopic radiation observation survives removal of explicitly sized neighborhoods of every full physical child threshold. The source clock graph then gives a positive interval with an explicit width in terms of its actual finite return constant, without assuming that constant is small. A separate oscillator comparison bounds the number of admitted child levels polynomially; that bound is not substituted for the full threshold count. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The inputs are the actual retained coefficient graph in [on-shell tail derivative](binary-on-shell-tail-derivative.md#retained-source-graph), the unchanged [mesoscopic radiation window](binary-mesoscopic-radiation-window.md), its [continuous spectral Gram](binary-continuous-spectral-gram.md), and the fixed-window [strong channel clock](binary-strong-channel-clock.md). Every four-history coefficient, physical return, and source-exhaustive cap term remains.

## Result

Keep the original normalized compact source \(s_h\), completed detector \(\xi_h=W_h\alpha_h\), and fixed large speed. Use the notation

$$
\begin{aligned}
a_h(E)&=\mathscr F_{\rm ch}s_h(E),&
E_0&=\nu^2/2+4a_0,\\
|E_c-E_0|&\le L_0\nu\sqrt h,&
\delta_h&=h^a,\qquad \frac12<a<1,\\
I_{c,h}&=[E_c-\delta_h,E_c+\delta_h],&
\psi_{c,h}(E)&=\psi((E-E_c)/\delta_h),
\end{aligned}
\tag{1}
$$

where \(0\le\psi\le1\) is the original fixed nonzero smooth bump supported in \((-1/2,1/2)\). Choose a fixed compact positive buffer \(I_*\) containing every window in (1) for small \(h\), with a fixed margin. In the full physical nonthreshold theorem the excluded set is

$$
\Sigma_{2,h}^+
=h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr).
\tag{2}
$$

Let \(M_h\) be the number of its distinct points in \(I_*\). This number is finite at each fixed \(h\). Define

$$
\boxed{
r_h=\varepsilon_0\frac{h^5\delta_h^2}{1+M_h},
}
\tag{3}
$$

where the fixed \(\varepsilon_0>0\) is sufficiently small for the original window-observation constants. Then every window contains a nonempty open set \(O_{c,h}\) at distance greater than \(4r_h\) from every full physical child threshold. On that set the continuous original channel coefficient obeys

$$
\|a_h(E)\|\ge c h^{9/4}.
\tag{4}
$$

The same set retains quantitative channel mass and positive integrated current of the unchanged cap:

$$
\boxed{
\int_{O_{c,h}}\psi_{c,h}(E)\|a_h(E)\|^2\,dE
\ge c h^{9/2}\delta_h,
\qquad
\int_{O_{c,h}}\psi_{c,h}(E)j_h(E)\,dE
\ge c h^{9/2}\delta_h.
}
\tag{5}
$$

Let \(\mathfrak C_{h,c}^{\rm src}\ge1\) be the finite source-clock constant on the nonthreshold patches specified below. There is an interval \(J_{c,h}\subset I_{c,h}\), still at distance at least \(3r_h\) from every threshold, such that

$$
\boxed{
|J_{c,h}|
\ge c\min\!\left\{r_h,\,
\frac{h^{13/2}}{(\mathfrak C_{h,c}^{\rm src})^2}\right\},
\qquad
\|a_h(E)\|\ge c h^{9/4}
\quad\text{for every }E\in J_{c,h}.
}
\tag{6}
$$

The constants \(c,\varepsilon_0\) are uniform over the admitted centers for fixed \(a,L_0,\nu\). The dependence on \(M_h\) and \(\mathfrak C_{h,c}^{\rm src}\) is retained. In particular, (6) does not assert a uniform polynomial width. The positive-current statement in (5) concerns the open set \(O_{c,h}\); it is not asserted for the particular interval of quantitative width in (6).

## Actual detector density bound

The completed detector coefficient contains the original seed and all four retained histories. Equations (36)–(39) of the retained-source graph give

$$
\|\alpha_h\|_2\le C,
\qquad
\|T_K\alpha_h\|_2
\le C\|T_Kf_h\|+Ch\|f_h\|
\le C.
\tag{7}
$$

The last bound uses the original captured seed's bounded intercept moments on the fixed outer-momentum annulus. It does not use any physical wave-operator derivative. The actual type restoration commutes with the scalar channel clock, and the original bounded scalar normalization does not affect (7).

In the coarea-normalized comparison representation, \(T_K=ih\partial_E\) on this strict momentum plateau. The smooth momentum supports vanish before the zero-momentum edge, so the coefficient may be extended by zero in a fixed ambient child-and-angle fiber space. The one-dimensional Hilbert-valued Sobolev inequality therefore gives the uniform bound

$$
\boxed{
G_h(E):=\|\alpha_h(E)\|^2
\le C h^{-1}.
}
\tag{8}
$$

This is deliberately the bound supplied by the established graph. No centered-clock variance \(O(\sqrt h)\) is assumed for the exact switched and squeezed seed.

Write

$$
F_h(E)
=e^{-it_fE/h}\langle\alpha_h(E),a_h(E)\rangle.
\tag{9}
$$

On the nonthreshold axis, use its canonical continuous Stone-Gram representative. Almost everywhere this is the original channel pairing. The already proved window estimates are

$$
\operatorname{Re}\int\psi_{c,h}F_h\,dE
\ge c_0 h^2\delta_h,
\qquad
\int\psi_{c,h}G_h\,dE
\le C_0h^{-1/2}\delta_h.
\tag{10}
$$

The second estimate is stronger than integrating (8): it retains the actual coherent window profile. Both estimates concern the same completed detector and all its histories.

## Threshold excision

Let \(N_h\) be the union of the closed radius-\(4r_h\) neighborhoods of the threshold points in \(I_*\). Its length is at most \(8M_hr_h\). Thresholds outside \(I_*\) have a fixed positive separation from the windows and do not affect the construction for small \(h\).

Wave-operator contractivity gives \(\|a_h\|_2\le\|s_h\|=1\). Consequently the actual pairing removed by these neighborhoods satisfies

$$
\begin{aligned}
\left|\int_{N_h}\psi_{c,h}(E)F_h(E)\,dE\right|
&\le
\left(\int_{N_h}G_h(E)\,dE\right)^{1/2}
\|a_h\|_2\\
&\le C\left(h^{-1}M_hr_h\right)^{1/2}\\
&\le C\sqrt{\varepsilon_0}\,h^2\delta_h.
\end{aligned}
\tag{11}
$$

Thus \(\varepsilon_0\) can be fixed so that the remaining pairing obeys

$$
\operatorname{Re}\int_{\mathbb R\setminus N_h}
\psi_{c,h}(E)F_h(E)\,dE
\ge \frac{c_0}{2}h^2\delta_h.
\tag{12}
$$

This is a source-specific exclusion estimate. The norm of the physical resolvent near a threshold has not been bounded, and no threshold separation is imposed on the original preparation.

Set \(\ell_h=|F_h|^2/G_h\) where \(G_h>0\), and set \(\ell_h=0\) where \(G_h=0\). The positive physical Gram identity implies \(F_h=0\) on the latter set. Cauchy–Schwarz in (12), using the second bound in (10), gives

$$
\int_{\mathbb R\setminus N_h}
\psi_{c,h}(E)\ell_h(E)\,dE
\ge c_1h^{9/2}\delta_h.
\tag{13}
$$

Choose a fixed \(\kappa>0\) so that
\(\kappa\int\psi<c_1/2\), and define

$$
O_{c,h}
=\left\{
\begin{array}{l}
\psi_{c,h}(E)>0,\quad
\operatorname{dist}(E,\Sigma_{2,h}^+)>4r_h,\\
G_h(E)>0,\quad
\ell_h(E)>\kappa h^{9/2}
\end{array}
\right\}.
\tag{14}
$$

The set is open and nonempty. The discarded low-\(\ell_h\) part of (13) contributes at most half its lower bound. Since
\(\ell_h\le\|a_h\|^2\) almost everywhere, the first estimate in (5) follows. The strong channel clock gives a continuous representative of \(a_h\) on every nonthreshold patch. The Gram comparison therefore extends to every point of \(O_{c,h}\), proving (4).

For the second estimate in (5), retain exactly

$$
\widehat\beta_h=i\sqrt{\frac{h}{2\pi}}\,a_h+\epsilon_h,
\qquad
\gamma_h=\widehat\beta_h+r_h^{\rm cap},
\qquad
\|\epsilon_h\|_2\le Ch^{11/2},
\qquad
\|r_h^{\rm cap}\|_2\le Ch^{7/2}.
\tag{15}
$$

The superscript distinguishes the original cap error from the radius (3). Multiplying these \(L^2\) identities by
\(\mathbf1_{O_{c,h}}\sqrt{\psi_{c,h}}\) gives
\(B_O:=\|\mathbf1_{O_{c,h}}\sqrt{\psi_{c,h}}\widehat\beta_h\|_2
\ge ch^{11/4}\sqrt{\delta_h}\).
Thus the unchanged current satisfies

$$
\int_{O_{c,h}}\psi_{c,h}j_h\,dE
\ge h^{-1}\bigl(B_O^2-Ch^{7/2}B_O\bigr)
\ge ch^{9/2}\delta_h.
\tag{16}
$$

The relative error is \(O(h^{3/4-a/2})\), as in the original window theorem. Indicators are used in the established spectral density identities, not as new source-graph preparations.

## Quantitative interval

The compact set

$$
K_{c,h}
=\operatorname{supp}\psi_{c,h}
\cap\{E:\operatorname{dist}(E,\Sigma_{2,h}^+)\ge4r_h\}
\tag{17}
$$

admits a finite cover by inner intervals of radius \(r_h/2\), each centered in \(K_{c,h}\). Give each such interval a middle plateau of radius \(r_h\) and a larger interval of radius \(2r_h\). Every larger interval is nonthreshold. Choose smooth energy cutoffs \(\chi_j\) equal to one on the middle plateaux and supported in the larger intervals.

For clarity, the source version of the strong clock constant can be taken to dominate

$$
\mathfrak C_{h,j}^{\rm src}
=1+
\|T_jQ_j\chi_j(H_h)\rho^{-1}\|
+h\mathcal L_{h,j,\theta}\|B_{h,j}\|.
\tag{18}
$$

Here \(T_j\), \(Q_j\), \(\mathcal L_{h,j,\theta}\), and \(B_{h,j}\) are the actual physical clock, finite parent-pole subtraction, physical LAP constant, and complete double-weighted current defect from the strong clock theorem on that patch. The first term after \(1\) is its physical position constant in operator form. It is finite by the same weighted smooth-filter and finite-rank eigenfunction moment argument. It includes the dependence of the chosen cutoffs on \(r_h\); in particular a cutoff derivative can cost \(h/r_h\). These costs are not suppressed by calling the intervals fixed.

The exact residence identity, applied to \(Q_j\chi_j(H_h)s_h\), yields

$$
\|T_K\chi_j(K_h)W_h^*s_h\|
\le C\mathfrak C_{h,j}^{\rm src}\|\rho s_h\|
\le C\mathfrak C_{h,j}^{\rm src}.
\tag{19}
$$

Every physical return remains in the last term of (18). Set
\(\mathfrak C_{h,c}^{\rm src}=\max_j\mathfrak C_{h,j}^{\rm src}\),
enlarging it for the fixed channel-plateau commutator if needed. This is finite at each fixed \(h\). Equation (19) gives, on each middle plateau,

$$
\|\partial_Ea_h\|_{L^2}
\le C h^{-1}\mathfrak C_{h,c}^{\rm src}.
\tag{20}
$$

Choose \(E_*\in O_{c,h}\) and one covering inner interval containing it. If
\(|E-E_*|\le r_h/2\), the segment between these energies stays inside its middle plateau. The Hilbert-valued fundamental theorem of calculus and (20) imply

$$
\|a_h(E)-a_h(E_*)\|
\le C h^{-1}\mathfrak C_{h,c}^{\rm src}|E-E_*|^{1/2}.
\tag{21}
$$

At the selected point, (4) gives
\(\|a_h(E_*)\|\ge\sqrt\kappa\,h^{9/4}\).
Choose a sufficiently small fixed \(c_2>0\) and take the interval centered at \(E_*\) with radius

$$
\Delta_{h,c}
=c_2\min\!\left\{r_h,\,
\frac{h^{13/2}}{(\mathfrak C_{h,c}^{\rm src})^2}\right\}.
\tag{22}
$$

Then (21) costs at most half that amplitude. The interval remains inside \(I_{c,h}\), because the bump in (1) has a fixed relative margin there and \(r_h\ll\delta_h\). Its threshold distance is at least \(3r_h\). This proves (6).

Equation (22) supplies a nonzero width for the actual coefficient with its actual return constant. It assumes neither
\(\mathfrak C_{h,c}^{\rm src}=o(h^{-1/3})\)
nor any other smallness. Consequently it does not establish the separate prescribed-energy error budget of the strong clock theorem.

## Admitted child count

A quantitative count is available for the complete child sector admitted by the restored original ordinary type. Let

$$
P_{h,\Lambda}
=\mathbf1_{[0,\Lambda]}(A_h)\Pi_{>2},
\tag{23}
$$

with fixed scaled ceiling \(\Lambda\). The actual uniform child moment bounds give, for every \(f\) in its range,

$$
\||B|f\|+\|p_{B,h}f\|
\le C_\Lambda\|f\|.
\tag{24}
$$

These are operator estimates on the entire spectral subspace, including every multiplicity. In the ambient \(27\)-dimensional SU(2) bosonic coordinate space, introduce only for counting the oscillator

$$
\mathcal O_h=\frac12\bigl(p_{B,h}^2+|B|^2\bigr).
\tag{25}
$$

Its quadratic form is bounded by \(C_\Lambda'\) on \(\operatorname{Ran}P_{h,\Lambda}\). The min–max principle bounds the dimension of that subspace by the number of ambient oscillator eigenvalues below \(C_\Lambda'\), times the fixed finite Clifford dimension. Those eigenvalues are \(h(|n|+27/2)\). Therefore

$$
\boxed{
\operatorname{rank}P_{h,\Lambda}\le C_\Lambda h^{-27}.
}
\tag{26}
$$

The physical Gauss constraint and ordinary-type restriction only decrease the variational dimension. No Weyl asymptotic, child-level spacing estimate, or sum of eigenfunction constants is used.

The number of distinct admitted child thresholds below \(\Lambda\) is consequently at most \(C_\Lambda h^{-27}\). This does **not** bound the full threshold count \(M_h\) in (3): the full nonthreshold theorem excludes positive point energies from every SU(2) ordinary sector, whereas (24) is proved on \(\Pi_{>2}\). Replacing \(M_h\) by the admitted count would require the corresponding restricted-sector physical LAP statement, with its actual complete channel geometry. That replacement is not made here.

## Scope

The new quantitative step is threshold excision controlled by the actual completed detector density, followed by a source-clock width estimate. It preserves the original source and localizes the existing cap's positive aggregate away from all excluded full physical thresholds. The separate admitted-child count records a polynomial bound available from the proved moment theorem.

The selected interval need not contain \(E_c\). Its width may be very small because the full threshold count and return constant are not controlled uniformly. The argument does not bound the compact response product \(C_h(E)^*R_H^+(E)e_{0,h}\), does not identify an unrestricted physical LAP rate, and does not give pointwise positivity of the cap current. The positive current in (16) cannot be transferred to the entire quantitatively sized interval using only its global \(L^2\) remainders.
