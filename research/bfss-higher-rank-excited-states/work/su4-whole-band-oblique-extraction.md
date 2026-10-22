# SU(4) whole-band oblique extraction

Date: 2026-10-22. Batch: 074. Status: the literal complete child extraction after the whole-band dressed complement gains two child powers, including its first parameter derivative. The actual ground-reduced finite-probe return is consequently continuously differentiable at zero from the negative shifted-energy side without an inner negative output weight. An exact first-order background separates this proved part from the remaining positive-boundary symbol. No positive-boundary growth rate or full interface inverse is asserted. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original column and complement

Keep the unchanged whole-band reference
\[
h=H_3+C_3C_3^*,
\]
the original finite probe \(B_3\), and all original proper-source rows. The [original opening cut comparison](su3-original-opening-cut-overlap.md), equation (9), gives their literal realization

$$
C_{3,a}=\sqrt\gamma\,(I_{\mathscr E}w_a+\Delta_a),
\qquad
\Delta_a:L_b^2\longrightarrow\mathcal H_{b+2}.
\tag{1}
$$

Every physical scalar cut, its potential and fast gates, the joint positive-band normalization and its fixed collar occur in this identity. The intrinsic frame identifications are the same ones used in [whole-band frame extraction](su4-whole-band-frame-extraction.md). The discrepancy is a Hilbert-space column estimate; it is stronger here than the older three-half-power arbitrary-form comparison.

Use exactly that jointly normalized section \(U\) and its supported dressing \(U_d(\lambda)\), with

$$
U^*U_d(\lambda)=1,\qquad
Q_d(\lambda)=1-U_d(\lambda)U^*,\qquad
I_{\mathscr E}=\chi_0U.
\tag{2}
$$

The scalar \(\chi_0\) is the fixed inner recut. On the common padded exterior,
\[
(I_{\mathscr E}w_a)^*Q_d
=w_a^*\chi_0U^*Q_d=0.
\]
Thus the original row has the exact extraction

$$
\boxed{
C_{3,a}^*Q_d(\lambda)
=\sqrt\gamma\,\Delta_a^*Q_d(\lambda)
}
\tag{3}
$$

there. A difference of fixed admitted inner recuts is retained as its actual collar extraction. Its physical radius is bounded before propagation; the corresponding gapped recut tails have every prescribed fixed extraction weight. It is not removed from (3) when extending the maps globally.

Let \(\mathcal D_t\) be the physical child charge graph with weight \(\rho^t\), and \(\mathscr C_t\) the complete child source Hilbert space with weight \(r_x^t\) on each proper component. On the finite probe component take \(r_x=1\). Weighted adjunction of (1) gives

$$
\Delta_a^*:\mathcal H_t\longrightarrow\mathscr C_{t+2}.
\tag{4}
$$

The actual \(Q_d\) preserves \(\mathcal D_t\), and \(\mathcal D_t\subset\mathcal H_t\). The finite probe extraction has every required fixed weight because \(Q_d^\#B_3\) does. Consequently

$$
\boxed{
\mathcal E(\lambda):=C_3^*Q_d(\lambda):
\mathcal D_t\longrightarrow\mathscr C_{t+2}.
}
\tag{5}
$$

This proof never assumes that the undamped \(Q_d\) is bounded on unrestricted physical \(L^2\).

## Parameter derivative

The source columns in (1), \(U\), and their joint normalization are independent of the spectral parameter. The actual gapped inverse in \(U_d\) obeys
\[
\partial_\lambda R_{\mathrm f}(\lambda)=R_{\mathrm f}(\lambda)^2.
\]
It therefore gives the same fixed weighted graph placement for \(\partial_\lambda Q_d\), with all cutoff companions retained. Differentiation of \(U^*U_d=1\) gives \(U^*\partial_\lambda Q_d=0\). Thus

$$
\boxed{
\mathcal E'(\lambda):
\mathcal D_t\longrightarrow\mathscr C_{t+2}
}
\tag{6}
$$

on the same admitted parameter neighborhood. The fixed collar terms and the finite probe row have the corresponding derivative bound. Only the genuine full-fast inverse is differentiated in this argument.

## Positive compact interval

Let \(P_+\) be the fixed finite positive point projection retained in the exact point-channel border, and set
\[
N=\mathbf1_{\{0\}}(h),\qquad Q_c=1-N-P_+.
\]
On a compact positive interval for which all admitted point poles have been put into \(P_+\), the [reduced derivative resolvent](su3-positive-reference-reduced-derivative-resolvent.md) applies. Subtracting the explicit ground pole on that interval is an analytic finite-rank operation in its displayed negative-weight endpoints.

For the actual finite source
\[
S(\lambda)=Q_d^\#(\lambda)B_3,
\]
the right endpoint has every required fixed physical weight. The new extraction (5) therefore yields

$$
\boxed{
C_3^*Q_d(\lambda)\,
Q_c(h-\lambda\mp i0)^{-2}Q_c\,
S(\lambda):
\mathbb C^m\longrightarrow
\mathscr C_{-1/2+\epsilon},
\qquad 0<\epsilon<1/4.
}
\tag{7}
$$

Indeed, the physical output weight of the 070 theorem is \(-5/2+\epsilon\), and (5) adds two powers. The same selected norm boundary and local Hölder property hold on each fixed positive interval.

Equation (7) improves the actual output placement from the old \(-1+\epsilon\). It does not bound the constant as that interval approaches zero. All positive point branches remain exact principal coordinates in the global equation.

The improvement also changes the numerical target in the existing dyadic argument. Its inner weight loss is now \(a=1/2-\epsilon\). If the actual positive-shell derivative growth were \(O(\lambda^{-\kappa})\), integration would give exponent \(\alpha=1-\kappa\). The [fractional total-weight lemma](mixed-weight-fractional-symbol-bound.md) would then admit a reference weight \(s>1/2\) whenever \(\kappa<1/2\). The old stricter requirement \(\kappa<\epsilon\) is no longer imposed by this extraction placement. This identifies the improved target; no such growth rate is proved here, and the endpoint \(\kappa=1/2\) is still insufficient for that argument.

## Actual negative shifted-energy endpoint

The [zero inverse column](su3-penalty-zero-inverse-column.md), equations (13), (20) and (21), proves for the literal source \(S(\lambda)\) that
\[
h^{-1}(1-N)S(\lambda)\in\mathcal D_0,
\qquad
h^{-2}(1-N)S(\lambda)\in\mathcal D_{-2},
\]
and gives the corresponding norm limit of the squared response from the negative real axis. Removing the finite \(P_+\) terms preserves these statements: their energies are separated from zero and their vectors are in the unweighted physical form domain.

Define the actual continuous probe symbol
\[
F^-(\lambda)
=\mathcal E(\lambda)\,
Q_c(h-\lambda)^{-1}Q_c\,
S(\lambda),
\qquad -\delta_*<\lambda<0.
\]
At negative real energy both selected values coincide. Equations (5)–(6) now imply

$$
\boxed{
F^-(\lambda)\longrightarrow F_0\quad\text{in }\mathscr C_2,
\qquad
\frac{dF^-}{d\lambda}(\lambda)\longrightarrow F_1
\quad\text{in }\mathscr C_0.
}
\tag{8}
$$

The first limit uses the unweighted charge-graph limit of the ordinary inverse column. In the derivative, both endpoint terms have that same graph placement; the middle term has \(\mathcal D_{-2}\), exactly paid by (5). Explicitly,

$$
\begin{aligned}
F_0&=\mathcal E(0)\,Q_ch^{-1}Q_cS(0),\\
F_1&=\mathcal E'(0)\,Q_ch^{-1}Q_cS(0)
+\mathcal E(0)\,Q_ch^{-2}Q_cS(0)\\
&\hspace{1.7em}
+\mathcal E(0)\,Q_ch^{-1}Q_cS'(0).
\end{aligned}
\tag{9}
$$

Every term in \(F_1\) is bounded from the original finite probe multiplicity space to the unweighted complete child source space. The middle inverse is its weighted distributional extension; it is not an unweighted square of a boundary operator.

In particular,
\[
F^-(\lambda)=F_0+\lambda F_1+o(|\lambda|)
\quad\text{in }\mathscr C_0,\qquad \lambda\uparrow0.
\]
This is an actual negative-side first-order expansion. No positive-side Taylor remainder is asserted.

## Exact moment-controlled background

Choose a fixed smooth cutoff \(\theta_0\) supported in the admitted zero interval and equal to one near zero. Define

$$
F_{\mathrm{bg}}(\lambda)=
\theta_0(\lambda)
\begin{cases}
F^-(\lambda),&\lambda\le0,\\
F_0+\lambda F_1,&\lambda>0.
\end{cases}
\tag{10}
$$

By (8), this is a compactly supported \(C^1\) map into the unweighted child source Hilbert space. For a fixed bounded parent energy interval, compose it with
\[
\lambda=E-|p_y|^2/2.
\]
The resulting multiplier \(m_{\mathrm{bg}}(p_y)\) and its first momentum derivatives are bounded on their compact momentum support.

The exact first-moment identity
\[
T_{m_{\mathrm{bg}}}(y_jv)
=y_jT_{m_{\mathrm{bg}}}v
-iT_{\partial_{p_j}m_{\mathrm{bg}}}v
\]
therefore proves, with the actual total source weight,

$$
\boxed{
T_{m_{\mathrm{bg}}}:
L^2_{-1}(y;\mathbb C^m)\longrightarrow X_{-1}.
}
\tag{11}
$$

Here \(\langle x,y\rangle^{-1}|y_j|\le1\), and the derivative term is already unweighted in the child source. The unweighted multiplier bound and interpolation also give \(L^2_{-s}(y)\to X_{-s}\) for \(0\le s\le1\). This is a proved background map; it includes the complete actual negative shifted-energy response.

For either selected positive boundary, the original zero-cap symbol is exactly

$$
\boxed{
\theta_0(\lambda)F^\pm(\lambda)
=F_{\mathrm{bg}}(\lambda)
+\mathbf1_{\{\lambda>0\}}\theta_0(\lambda)
\bigl[F^\pm(\lambda)-F_0-\lambda F_1\bigr].
}
\tag{12}
$$

The last bracket remains in the physical source equation. Its continuity at zero follows from the previous zero limit, but (8) gives no positive-side rate for it. Thus (12) neither discards positive radiation nor prescribes its Taylor coefficient.

## Principal coordinate and scope

The point parts remain the literal equations
\[
(e_j+T_y-z)t_j
=J_j^*Q_d^\#(z-T_y)(B_3\otimes1)c,
\qquad
\text{source output}=C_3^*Q_d(z-T_y)J_jt_j,
\]
including \(e_j=0\) when the ground space is present. No free selected inverse is applied to their arbitrary negatively weighted forcing.

The new [complete-child critical free derivative](complete-child-critical-free-derivative.md) supplies a genuine product-model weight-two squared resolvent. The present extraction has exactly two powers to receive such an endpoint. This compatibility does not identify the interacting \(h\) with a free product, or establish its global differentiated gluing.

Finally the literal parent interface still has \(C_3^*G_{ba}-\delta_{ba}C_3^*\), rather than a substituted coherent scalar frame. Equations (5)–(12) concern its actual \(C_3^*Q_d\) constituent. The remaining frame discrepancy and the positive-side remainder in (12) retain their original domains. No full \(\Gamma\) estimate, positive-axis dyadic growth rate or inverse for the complete principal system is claimed.
