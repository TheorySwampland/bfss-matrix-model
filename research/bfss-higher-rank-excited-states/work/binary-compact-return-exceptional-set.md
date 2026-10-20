# Binary compact return exceptional set

Date: 2026-10-20. Batch: 068. Status: a uniform energy-integrated estimate for the actual compact response, and an every-point comparison outside an open exceptional set of length \(O(h)\). Every original mesoscopic window of width \(h^a\), \(1/2<a<1\), therefore has a relative good-energy measure tending to one. This does not place the previously observed positive signal in the good set, prescribe its center, or give full matching-kernel coverage. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. This note uses the actual compact source column of [compact response factor](binary-compact-response-factor.md), the fixed-\(h\) continuity established in [strong channel clock](binary-strong-channel-clock.md), and the unchanged completed source of [static terminal position](binary-static-terminal-position.md). No old coefficient calculation was rerun.

## Actual compact response

Retain the original preparation, all four coherent histories, restored physical ordinary type \(\Lambda_*=(6,6,6,0)\), and conjugation sign minus. Write

$$
e_{0,h}
=\chi(H_h)\bigl(W_ha_{{\rm out},h}-J_0(0)f_h\bigr),
\qquad
\|e_{0,h}\|+\|\rho e_{0,h}\|\le C_0h^5.
\tag{1}
$$

The fixed filter equals one on the original admitted observation window. Let \(I_*\) be a fixed compact scaled energy interval containing that window, and keep its original channel cutoff \(\Pi(E)\), normalized with \(0\le\Pi\le1\). A fixed uniform bound for a general smooth cutoff would only change constants below.

The compact-response construction supplies the exact identity

$$
\begin{aligned}
q_h(E)&=C_h(E)^*R_{H_h}^+(E)e_{0,h},\\
q_h(E)
&=\Gamma_{\rm ext}^\Pi(E)(\eta_\infty e_{0,h})
-\Gamma_W^\Pi(E)e_{0,h}.
\end{aligned}
\tag{2}
$$

Here \(C_h(E)=[H_h,\eta_\infty]\Phi_{{\rm ext},h}^-(E)\) is the actual full physical column on one fixed compact annulus. The full physical resolvent remains in the first line. In particular its source has not been split into a completed-wave part and a prepared part, and no capture condition is imposed on its evolution. At a genuine parent pole the second line defines the complete radiating product, retaining the cancellation of its nonradiating residue.

The established external bounds are

$$
\|C_h(E)\|\le Ch^{1/2},
\qquad
\|\Gamma_{\rm ext}^\Pi(E)(\eta_\infty e_{0,h})\|
\le C_{\rm ext}h^{9/2}.
\tag{3}
$$

Their constants are uniform in the complete growing child window. The second bound follows from one physical position moment in (1); it is not a separate estimate for the full resolvent.

## Integrated return

The exact exterior transform has the comparison-wave representation

$$
\Gamma_{\rm ext}^\Pi
=\Pi\mathscr F_KW_{{\rm ext},+}^*,
\qquad
\Gamma_W^\Pi=\Pi\mathscr F_KW_h^*.
\tag{4}
$$

The exterior wave operator is the future limit of the same asymptotically isometric physical static reconstruction, now for the exact physical Dirichlet exterior. Its residual is integrable in physical time on the smooth channel core, and the closed extension is isometric on the admitted comparison channel. Thus both adjoints in (4) are contractions. This conclusion needs no asymptotic completeness assertion. Keeping a fixed channel-energy plateau in the construction gives the same contraction after restriction to \(I_*\).

Plancherel and \(0\le\eta_\infty\le1\) now give

$$
\begin{aligned}
\|\Gamma_W^\Pi e_{0,h}\|_{L^2(I_*;\mathcal C)}
&\le \|e_{0,h}\|,\\
\|\Gamma_{\rm ext}^\Pi(\eta_\infty e_{0,h})\|_{L^2(I_*;\mathcal C)}
&\le \|e_{0,h}\|.
\end{aligned}
\tag{5}
$$

Consequently the actual compact product satisfies

$$
\boxed{
\int_{I_*}\|C_h(E)^*R_{H_h}^+(E)e_{0,h}\|^2\,dE
\le 4C_0^2h^{10}.
}
\tag{6}
$$

The meaning at a pole is that of (2). This is a bound for the complete radiation product. It does not bound the compact field \(\zeta R_H^+e_{0,h}\) or a separate singular inverse. Arbitrarily many physical returns have already been included. No physical LAP constant, parent eigenfunction moment, finite matching dimension, or distance to a child threshold occurs on the right.

## Continuous representative

Let \(\mathcal T_h\) be the complete child threshold set excluded by the established physical nonthreshold theorem in \(I_*\), and put

$$
\mathcal T_h
=I_*\cap h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr),
\qquad
\Omega_h=I_*^\circ\setminus\mathcal T_h.
\tag{7}
$$

This set is finite at fixed \(h\) on the positive compact window, by the local finiteness used in the physical nonthreshold theorem. No quantitative cardinality bound is needed here. In particular it is not replaced by the smaller set of thresholds admitted by the restored physical ordinary type.

The strong channel-clock theorem gives a canonical continuous representative of \(\Gamma_W^\Pi(E)e_{0,h}\) on each patch of \(\Omega_h\). This remains true across parent point-state energies: the theorem subtracts their actual finite projection for the physical argument, and \(W_h^*\) annihilates it. It does not remove those energies from the channel coefficient.

The direct exterior term in (2) is also continuous on these patches. To see the needed continuity without claiming an energy derivative, use the same weighted construction as the compact-response note. At fixed \(h\) there are finitely many retained child and ordinary-angular coordinates. Their free generalized columns are continuous in \(X_{h,-1}\), by the radial formula and weighted dominated convergence. The asymmetric free Green estimate \(Y_{h,3/2}\to X_{h,-1}\) has an integrable kernel majorant, while the complete interaction \(V_h(E):X_{h,-1}\to Y_{h,3/2}\) is continuous. Therefore the uniformly convergent Neumann inverse defining \(\Phi_{{\rm ext},h}^-(E)\) is continuous into the physical weight \(\rho^{-1}\). Its complementary reconstruction uses the same gapped inverse. Pairing with \(\rho\eta_\infty e_{0,h}\in L^2\) proves the assertion.

The second line of (2) hence defines a continuous representative \(q_h\) throughout \(\Omega_h\). It agrees with the resolvent product at every regular energy and with its radiating continuation at a genuine parent pole. This use of fixed-\(h\) continuity requires no uniform clock budget.

## Exceptional energy measure

For any positive level \(\tau_h\), define

$$
\mathcal B_h(\tau_h)
=\{E\in\Omega_h:\|q_h(E)\|>\tau_h\}.
\tag{8}
$$

This is relatively open in \(\Omega_h\). Equation (6) gives the explicit measure bound

$$
\boxed{
|\mathcal B_h(\tau_h)|
\le 4C_0^2h^{10}\tau_h^{-2}.
}
\tag{9}
$$

At every point of the complement, including a parent pole in its radiating sense, (2)–(3) give

$$
\boxed{
\|\Gamma_W^\Pi(E)e_{0,h}\|
\le C_{\rm ext}h^{9/2}+\tau_h,
\qquad E\in\Omega_h\setminus\mathcal B_h(\tau_h).
}
\tag{10}
$$

The every-point statement follows from the continuous representatives just specified; it is not an arbitrary choice of values on a null set.

In particular choose \(\tau_h=h^{9/2}\). Then

$$
\boxed{
|\mathcal B_h(h^{9/2})|\le Ch,
\qquad
\sup_{E\in\Omega_h\setminus\mathcal B_h(h^{9/2})}
\|\Gamma_W^\Pi(E)e_{0,h}\|
\le Ch^{9/2}
=o(h^{13/3}).
}
\tag{11}
$$

This reaches the old stationary comparison scale away from an explicit exceptional set, without establishing the strong-clock estimate \(\mathfrak C_{h,I}=o(h^{-1/3})\) uniformly on a complete interval.

Let \(J_{c,h}\subset I_*^\circ\) be any original mesoscopic window of length \(c_1\delta_h\), with \(\delta_h=h^a\) and \(1/2<a<1\). Since \(\mathcal T_h\) is finite, (11) implies uniformly in its center

$$
\frac{|J_{c,h}\setminus(\mathcal B_h(h^{9/2})\cup\mathcal T_h)|}
{|J_{c,h}|}
\ge1-C h^{1-a}\longrightarrow1.
\tag{12}
$$

Thus every such window contains nonthreshold energies where the actual original error is \(O(h^{9/2})\). The good set need not contain the prescribed center or an interval of any asserted width. Large responses could be distributed among many narrow components of the open bad set.

## Scope

The measure estimate is the direct Chebyshev consequence of the actual integrated product (6). The new conclusion is limited to this uniform control in energy measure and its continuous every-point interpretation; it is not a new quantitative LAP theorem.

The previously constructed positive source observation might concentrate on \(\mathcal B_h(h^{9/2})\). The source norm alone does not exclude that possibility, and (12) supplies no pointwise lower bound for the original preparation at its good energies. One therefore cannot combine the positive-window theorem and (12) merely by intersecting their energy sets. A source-specific nonconcentration or overlap estimate is still required.

The optical contraction and exact source compatibility test in [optical forcing reduction](binary-optical-forcing-reduction.md) address a different part of this gap. Neither that algebra nor (6) establishes that every growing-energy matching-kernel vector is seen by the original source family. No source, cap, wave operator, or physical matching problem has been replaced in the present argument.
