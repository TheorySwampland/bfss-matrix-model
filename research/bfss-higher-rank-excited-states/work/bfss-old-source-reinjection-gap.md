# BFSS old source reinjection gap

Date: 2026-10-24. Batch: 095. The [entry](../ENTRY.md) was reread fully. Inputs are the exact [all-normal scalar chart](bfss-old-source-classical-tube.md), the [same-source quantum chain](bfss-old-source-uniform-transport.md), and the actual [scaled-core passage](bfss-old-source-spatial-core-return.md). The old source, phase, complete coefficient and retained source correlations remain fixed. No old certificate or trajectory is rerun, and no helper is used. These deductions await independent review.

The explicit inward–outward spatial passage does **not** reinject its occupied current into the original shrinking normal entrance. Its normal phase-space radius remains comparable to the fixed terminal amplitude \(\Delta\) throughout the passage. The incoming extractor has radius tending to zero, so the two microlocal supports are separated. More generally, any later classical return into that shrinking phase-space neighborhood must spend a time of order its inverse radius in the final local approach. This is a quantitative obstruction to the present short return, not a proof that eventual reinjection is impossible.

## Actual normal speed

Use the already fixed finite canonical gauge and all forty-five normal pairs \(Z=(Q,P)\). Choose the invariant Euclidean fiber metrics of that construction; the inherited compact normalizer identifications preserve them. Thus the following weighted radius is independent of the choice of a compact orbit chart and of the fast half-return representative:

$$
\rho(Z)=\bigl(|Q|^4+|P|^2\bigr)^{1/4},
\qquad
|Q|\le\rho,\quad |P|\le\rho^2.
\tag{1}
$$

It is a phase-space radius. Small matrix configuration radius alone does not imply small \(\rho\).

At zero complete classical group moment, the exact scalar Hamiltonian in this gauge is

$$
H=h_0(I_0+J)+H_4(Q,P)
+R_6(\theta,Q,P)+J A(\theta,J,Q,P),
\quad
R_6=O_{\mathrm w}(6),\quad A=O_{\mathrm w}(2).
\tag{2}
$$

The allowed action-times-normal coupling and the nonlinear fast energy remain. No axial or frozen-cell substitution is made. Let the target shrinking radius be \(r_h>0\), with
\(|E_h-E_0|\le C_Er_h^4\).
On \(r_h\le\rho\le\rho_*\), the exact energy graph and \(H_I>0\) give

$$
|J|\le C_J\rho^4.
\tag{3}
$$

The constants can be chosen uniformly in the fast phase and compact group base, for a fixed sufficiently small \(\rho_*\). This uses the exact energy equation; it does not impose an invariant \(J=0\) leaf.

Weighted Taylor bounds in (2) give finite constants \(K_P,K_Q,K_{RP},K_{RQ},K_{AP},K_{AQ}\) with

$$
\begin{aligned}
|\partial_PH_4|&\le K_P\rho^2,&
|\partial_QH_4|&\le K_Q\rho^3,\\
|\partial_PR_6|&\le K_{RP}\rho^4,&
|\partial_QR_6|&\le K_{RQ}\rho^5,\\
|\partial_PA|&\le K_{AP},&
|\partial_QA|&\le K_{AQ}\rho.
\end{aligned}
\tag{4}
$$

All derivatives here hold \(I\) fixed before evaluation at its actual energy root. Define

$$
\begin{aligned}
C_Q&=K_P+\rho_*^2(K_{RP}+C_JK_{AP}),\\
C_P&=K_Q+\rho_*^2(K_{RQ}+C_JK_{AQ}),\\
C&=C_Q+\frac12C_P.
\end{aligned}
\tag{5}
$$

The unexpanded scalar BFSS flow therefore satisfies

$$
|\dot Q|\le C_Q\rho^2,\qquad
|\dot P|\le C_P\rho^3.
\tag{6}
$$

These are finite-chart coefficient bounds for the actual flow, not a truncation of its equations. The constants are defined by the displayed compact suprema and are not numerically evaluated. Complete classical moment preservation allows the estimate to be made in the smooth ambient normal bundle and then restricted to its actual constraint set. No singular quotient is assumed.

Differentiating (1) where \(\rho>0\) gives

$$
4\rho^3\dot\rho
=4|Q|^2\langle Q,\dot Q\rangle
+2\langle P,\dot P\rangle.
$$

Equations (1) and (6) yield the new scalar inequality

$$
\boxed{
|\dot\rho|\le C\rho^2,\qquad
\left|\frac{d}{dt}\frac1\rho\right|\le C.
}
\tag{7}
$$

It is uniform over all normal modes and fast phases. The indefinite sign of the quartic normal kinetic form is irrelevant to this speed bound; no positivity of \(H_4\) has been used.

## The completed passage misses the entrance

The compact normalized terminal aperture in the existing chain gives fixed constants \(m,M>0\) such that its entire admitted principal support satisfies

$$
m\Delta\le\rho(0)\le M\Delta.
\tag{8}
$$

This includes the broad retained transverse tube and the actual fast-action band, not just its axial center. Choose the same fixed terminal amplitude small enough that
\(2M\Delta<\rho_*\) and \(5CM\Delta\le1/2\), in addition to its earlier corridor conditions. This is another fixed stopping-radius condition along the unchanged old chain.

Integration of (7), followed by the usual continuation bootstrap, gives for \(0\le t\le5\)

$$
\frac{\rho(0)}{1+C\rho(0)t}
\le\rho(t)
\le\frac{\rho(0)}{1-C\rho(0)t},
\qquad
\boxed{\frac{m\Delta}{2}\le\rho(t)\le2M\Delta.}
\tag{9}
$$

Both the inward and outward \(\mathcal R=1\) crossings and the full intervening passage from the preceding batch lie in this time interval. Their occupied phase support consequently remains outside the fixed normal ball \(\rho<m\Delta/2\), even while the physical matrix configuration passes very close to zero.

For the original incoming extractor, let \(r_h\) contain its complete normal phase support. The admitted old class has

$$
|Q|\le C_0\delta_h,\qquad
|P|\le C_0\delta_h^2,\qquad
r_h=C_1\delta_h\longrightarrow0,\qquad
\delta_h=h^{1/3}L_h,
\tag{10}
$$

with the fixed-profile case included and with the established growing-profile upper bound when it is used. The scalar target energy \(E_h=1+O(h^{4/3})\) satisfies the hypothesis preceding (3), since the admissible native scale is bounded below. For sufficiently small \(h\),
\(r_h<m\Delta/4\).
Thus the actual outgoing relation of the explicit core passage does not meet the original incoming normal phase window. Group rotation, fast half-return gluing or transport of the coefficient cannot change this radius separation.

This conclusion does not confuse the spatial sections: the repeated sphere is \(\mathcal R=1\) in energy-one scaled coordinates, corresponding to original radius \(h^{-1/3}\). Equation (9) is a separate phase-space statement in the old canonical chart. Neither the spatial crossing nor its small configuration minimum supplies the missing normal incidence.

## Same-source quantum extraction

Let \(\mathcal C_{\Delta,h}\) denote the actual finite passage operator on the occupied terminal trace, with the complete fast circle, Clifford transport, branch transitions and source work retained as in the preceding construction. Let \(B_{\Delta,h}\) be its admitted input localizer. Let \(E_{\mathrm{old},h}\) denote the actual original shrinking microlocal observation, expressed on a common physical phase chart when testing incidence with the outgoing relation. It is not a newly chosen incoming state.

The fixed separation between (9) and (10) gives, for any prescribed finite order \(N\),

$$
\boxed{
\|E_{\mathrm{old},h}\mathcal C_{\Delta,h}B_{\Delta,h}\|
\le C_{N,\Delta}h^N
}
\tag{11}
$$

for the microlocal passage operator itself. To see the uniformity, insert a fixed smooth separating symbol equal to one on the returned support and zero on \(\rho<m\Delta/3\). Its derivatives are independent of \(h\). Composition with the original shrinking localizer is nonstationary on this fixed separated support. The old anisotropic cutoff derivatives have their previously declared polynomial losses; at \(\delta_h\gtrsim h^{1/3}\), even the momentum-cutoff scale has \(h/\delta_h^2=O(h^{1/3})\). Taking a sufficiently high finite composition order absorbs those losses and gives (11). No derivative bound for the earlier long fast-angle return map is needed: the final passage is at fixed \(\Delta\), and the separating cutoff is fixed.

The estimate is scalar in its geometric mechanism and holds with the identity on the full coefficient fiber. It neither projects the transported Clifford state back onto the original intertwiner nor omits a fast Fourier complement. The actual group and normalizer covariance is preserved.

For the realized physical field, (11) must be combined with the retained input tails, preceding current-map error and all complementary outputs. The newly quantified contribution to possible old-window extraction is bounded by those inherited errors, in particular by the earlier \(O(h^{1/18})\) discarded **norm** and \(O(h^{1/9})\) current-map realization error, plus the arbitrarily high finite-order passage error. Old rest terms without one of these bounds retain their original ledger; they are not declared absent. The explicit occupied passage itself therefore supplies no order-one reinjection into the old shrinking entrance.

This is a statement about the constructed return relation and its observed current. Applying a new, longer propagator after the outward radial crossing would be a different continuation problem and is not covered by (11).

## Source correlation and cancellation

Let \(f_{\mathrm{out},h}\) be a nonzero occupied component of the final outward radial cutoff source. Its established scale is \(h\) in the core equation, and its microlocal normal support lies in the outer region of (9). Let \(f_{\mathrm{old},h}\) be a source or corrective field confined to the original shrinking entrance. For a fixed covariant phase cutoff \(B_{\mathrm{sep}}\), equal to one on the outward component and zero on the old window, one has

$$
B_{\mathrm{sep}}f_{\mathrm{out},h}
=f_{\mathrm{out},h}+O(h^N),\qquad
B_{\mathrm{sep}}f_{\mathrm{old},h}=O(h^N).
\tag{12}
$$

All quantities are understood in the corresponding fixed source or graph norm, with the finite construction order chosen for that norm. In particular the mixed source/Green pairing between these two separated rows is arbitrarily small. It cannot cancel the positive leading current of the outward row. Opposite signs in an integrated scalar flux do not replace this microlocal source condition.

For an additional retained source \(r_h^{\mathrm{other}}\), the actual projected cancellation test is

$$
B_{\mathrm{sep}}
\bigl(f_{\mathrm{out},h}+f_{\mathrm{old},h}
+r_h^{\mathrm{other}}\bigr)
=f_{\mathrm{out},h}
+B_{\mathrm{sep}}r_h^{\mathrm{other}}
+O(h^N).
\tag{13}
$$

Thus cancellation would require another occupied source in this outer phase region with its matching phase and full coefficient. Equation (13) keeps that possible contribution and all cross correlations; it does not assume the other source vanishes. What fails is cancellation by the original shrinking entrance along the explicit short passage. If all other outer rows are \(o(h)\), the known nonzero outward cutoff still has an order-\(h\) residual; that conditional statement is not imposed on unidentified external fields.

## Necessary time for later reinjection

The speed bound gives a further actual-flow condition. Suppose a trajectory at the same energy reaches \(\rho=r_h\) from a point of radius \(\rho_{\mathrm{start}}>r_h\), while its final approach stays in \(r_h\le\rho\le\rho_*\). No monotonicity of \(\rho\) is assumed. Integrating (7) gives

$$
\boxed{
T_{\mathrm{approach}}
\ge\frac1C\left(\frac1{r_h}
-\frac1{\rho_{\mathrm{start}}}\right).
}
\tag{14}
$$

If an earlier excursion leaves the local chart, apply the same inequality after its last inward crossing of \(\rho=\rho_*\) before the proposed return. The final local approach alone then takes at least
\(C^{-1}(r_h^{-1}-\rho_*^{-1})\).
For the old window \(r_h\asymp h^{1/3}L_h\to0\), this diverges like \(h^{-1/3}L_h^{-1}\).

This is a lower bound for the exact scalar BFSS flow, including its full action relation and normal remainder. It is not the earlier quartic reference clock. It rules out a uniformly bounded-time reinjection of this fixed-amplitude current into the shrinking normal window, even if a larger intervening excursion is contemplated. It does not prove that a suitably long return cannot occur, and it does not provide quantum estimates on that longer interval.

The new result is therefore a concrete nonincidence and source-cancellation obstruction for the completed core passage, together with the necessary time scale of any eventual local reentry. No spectral conclusion follows. The [new symbolic check](bfss-old-source-reinjection-gap.py) and its [record](bfss-old-source-reinjection-gap.json) concern only the weighted-radius inequality, its integrated bounds and the new scale implications.
