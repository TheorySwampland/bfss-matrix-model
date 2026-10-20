# Late-triangle first-jet passage

This Batch 066 note gives the passage consequence of a nonzero **actual transported-source** axial first jet in the new one-\(F_{13}\) detector. It preserves the original source, physical type and sign, squeezed profile, channel map, source-exhaustive cap, and finite history collar. The fixed-basis derivative \(2/3\) in [the axial frame note](late-triangle-axial-jet-frame.md) is one input to the actual derivative; it does not alone prove the hypothesis below.

The one-switch construction and finite-history estimates used here are the accepted [late-triangle propagation bounds](binary-late-triangle-transfer.md#conditional-propagation). No old coefficient certificate is rerun.

## Actual symbol

Let \(\zeta\) be the original incoming slow phase, with center \(\zeta_0\), and let \(\kappa_\ell(\zeta)\) be its exact late crossing relation. Transport the physical \(t_{5,A}\) detector covariantly to that crossing and subsequently through the exact retained \(P\) evolution. Define the scalar row

\[
F_A(\zeta)=
\left\langle
t_{5,A}(\kappa_\ell(\zeta)),
b_{3,PT}(\kappa_\ell(\zeta))u_T(\zeta)
\right\rangle .
\tag{1}
\]

Here \(u_T(\zeta)\) is the coefficient of the original source after its actual internal transport. The source and target derivatives, moving long-axis frame, and moving hitting relation all belong to (1).

The symmetric-family \(\kappa\) exclusion gives \(F_A(\zeta_0)=0\). In a grading-compatible physical trivialization, \(F_A\) is odd under the joint axial reflection \((C_0,p_C)\mapsto(-C_0,-p_C)\). Hence its first derivative in a symmetric squeezed direction, such as \(p_R\), vanishes throughout the symmetric family. Write

\[
\rho_A(v)=\partial_{p_C}F_A(\zeta_0).
\tag{2}
\]

The sufficient hypothesis for this note is

\[
\boxed{\rho_A(v)\ne0}
\tag{3}
\]

for one color and one sufficiently large fixed speed \(v\). This is the derivative in the original incoming momentum, not merely the derivative along a fixed-long-axis configuration curve. In particular, the possible symmetric-placement transport contribution identified in the axial frame note must already be included in \(\rho_A(v)\).

## Squeezed profile

Put \(\delta_h=h^{1/3}\). The original asymmetry momentum profile is, up to its common Fourier phase,

\[
p_C=\delta_h k_C,\qquad
a_h(k_C,\ldots)=\phi_1(k_C)a_h^{\mathrm{rest}}(\ldots),
\tag{4}
\]

with all factors normalized. The original asymmetry position width is \(h^{2/3}\). Normal phase variables have width at most \(h^{1/2}\), and the remaining width-\(h^{1/3}\) tangential first derivatives of (1) vanish by the symmetric-family exclusion.

The normalized even profile produced by the axial first derivative is

\[
\psi_{\mathrm{even}}(k_C)
 =\frac{k_C\phi_1(k_C)}{\sqrt{3/2}},
\qquad
\|k_C\phi_1\|^2=\frac32.
\tag{5}
\]

The corresponding Hermite decomposition is

\[
k_C\phi_1
 =\frac1{\sqrt2}\phi_0+\phi_2.
\tag{6}
\]

This is a detector profile obtained from the original odd source profile; the source itself is not changed. Its even scalar reflection character matches the opposite body character of \(t_{5,A}\). Physical companion completion and the same Weyl chart saturation therefore preserve the original disconnected condition.

On this original packet, Taylor expansion of the **amplitude** in (1) gives

\[
\operatorname{Op}_h(F_A)a_h
 =\rho_A(v)\delta_h k_Ca_h
  +O_{L^2}(h^{1/2})+O_{L^2}(\delta_h^2).
\tag{7}
\]

The \(C_0\) linear term has size \(h^{2/3}\), so it belongs to the second remainder. Products of two squeezed tangential deviations have the same size. The phase-space Weyl and smooth cutoff corrections are smaller. Formula (7) uses the full first jet of (1); it cannot be obtained by replacing the actual source derivative with a constant horizontal coefficient.

## Exact-phase passage

On the accepted fixed phase box, the matched switch operator has the operator-norm expansion

\[
\mathscr T_{PT,h}Q_h
 =h^{5/2}U_{\ell,h}\operatorname{Op}_h
 \left(
-ie^{-i\pi/4}
\sqrt{\frac{2\pi}{|\beta_\ell(\zeta)|}}\,
b_{3,PT}(\kappa_\ell(\zeta))
\right)
 +O_{2\to2}(h^{7/2}).
\tag{8}
\]

The Fourier integral operator \(U_{\ell,h}\) retains the exact switched action and its unitary half-density. In particular, no term such as \(C^2/h\) is Taylor-expanded or dropped. The same exact canonical map and phase are used to transport the detector built from (5).

Since \(F_A(\zeta_0)=0\), differentiating the scalar stationary factor contributes no additional linear term. Combining (7) and (8), and choosing the detector's constant phase to make the leading pairing positive, gives

\[
\left\langle\Xi_{A,h},U(t_f)s_h\right\rangle
 =h^{17/6}c_A(v)+O(h^3),
\tag{9}
\]

provided (3) holds, where

\[
c_A(v)
 =\sqrt{\frac{2\pi}{|\beta_\ell(\zeta_0)|}}\,
  |\rho_A(v)|\sqrt{\frac32}>0.
\tag{10}
\]

The detector is normalized, has the original physical ordinary type and conjugation sign, and includes the full target internal evolution and terminal channel completion. Fixed normalization factors from any chosen physical chart convention are the same on both sides.

## Remainder inventory

The old \(O(h^{17/6})\) coefficient-freezing error is exactly the first amplitude variation now retained in (7). Its replacement and the unchanged remainder bounds are:

| Contribution | Absolute size |
| --- | ---: |
| Quadratic squeezed tangential amplitude remainder | \(O(h^{19/6})\) |
| Linear normal-width amplitude variation | \(O(h^3)\) |
| Fixed-box switch expansion | \(O(h^{7/2})\) |
| Intact-triangle contact discrepancy | \(O(h^{25/8})\) |
| Original \(D220\) incidence followed by conversion to \(P004\) | \(O(h^{19/6})\) |
| \(D\) contact remainder followed by conversion | \(O(h^{51/16})\) |
| Exceptional \(A400,B040\) incidence followed by conversion | \(O(h^{53/16})\) |
| Regular \(T\to M\to P\) history | \(O(h^3)\) |
| Regular \(T\to A/B,D\to P\) history | \(O(h^4)\) |
| Other late single-root resonance and further conversion | \(O(h^{9/2})\) |
| Original-versus-matched preparation and endpoint reconstruction | \(O(h^3)\) |
| Full fifth-order terminal channel completion | \(O(h^5)\) |

Every exponent exceeds \(17/6\). The common second-order source and target endpoint maps remain in the calculation: virtual \(M\) components and bare \(P\) dressing are not propagated as independent emitted histories. The unchanged contact, reconstruction, and history bounds therefore imply the \(O(h^3)=o(h^{17/6})\) remainder in (9).

## Channel and cap

The old final time is strictly after the late crossing, and its existing larger child and outer plateaux contain this target family. Thus the same exact channel map \(W\) and the same four-history terminal completion apply. Conditional on (3), (9) proves a new selected channel component

\[
\|P_{\mathrm{ch}}s_h\|\ge c_vh^{17/6}.
\tag{11}
\]

The already established \(h^{5/2}\) component gives a stronger bound on the total channel norm. The content of (9) is the additional one-\(F_{13}\), even-envelope observation, which was zero at the symmetric central coefficient.

For the unchanged source-exhaustive cap, use the accepted exact comparison

\[
\widehat\beta_h
 =d_h\mathcal F_{\mathrm{ch}}s_h+O(h^{11/2}),
\qquad
\gamma_h
 =d_h\mathcal F_{\mathrm{ch}}s_h+O(h^{7/2}),
\qquad
d_h=i\sqrt{\frac h{2\pi}}.
\tag{12}
\]

The new selected component would have cap size \(h^{10/3}\). Even using that component alone, the adjoint relative error is \(O(h^{1/6})\), and the ordered-current identity gives the weaker but sufficient bounds

\[
\|\widehat\beta_h\|\ge c_vh^{10/3},
\qquad
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]
\ge c_vh^{17/3}.
\tag{13}
\]

The previously established total-cap \(h^3\) and current \(h^5\) bounds remain stronger. No change of cap or earlier narrow plateau is inferred from (13).

The propagation implication (3) \(\Rightarrow\) (9) is established by the displayed inventory. Nonvanishing of the full actual derivative (2), rather than only the fixed-basis Hamiltonian derivative, remains its explicit algebraic and transport input.
