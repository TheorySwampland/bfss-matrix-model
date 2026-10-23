# SU(4) on-shell source moment current

Date: 2026-10-23. Batch: 091. Status: the actual regular old response has an exact characteristic moment identity: its on-shell double resolvent and original dressing derivative cancel together, leaving the first outer moment of the original proper/probe source. This gives a selected combined derivative on its explicit stronger source domain. Passing that identity through the literal physical neck current produces a first-cutoff-derivative term and a second-cutoff-derivative term retaining the on-shell energy derivative. These formulas identify what radial cancellation alone leaves; they do not establish the missing critical current estimate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual regular response on the original cap

Keep
\[
L=H_3+T_y,\qquad
K=h_3+T_y,\qquad
h_3=H_3+C_3C_3^*,\qquad
C_3=(\sqrt\gamma I_3,B_3).
\]
For the full original coefficient \(\theta=(f_{\mathrm o},c)\), define
\[
\mathcal W(z)\theta
=G_K(z)\bigl(B_3c-\sqrt\gamma F_{3,y}(z)f_{\mathrm o}\bigr)
=u_0(z).
\tag{1}
\]
This is the regular old response, not its massive completion
\(U_{\mathrm o}=u_0+\sqrt\gamma P_{3,y}f_{\mathrm o}\).
Every original source entry, inner-cut companion and dressing remains.

The formulas below retain an original outer cap \(\kappa_j(T_y)\). To state a local on-shell estimate, let \(\vartheta(T_y)\) be a fixed smooth chart localization with compact support satisfying
\[
0<T_y<E,\qquad E-T_y\in J_{\mathrm{old}},
\qquad m(T_y)=\vartheta(T_y)\kappa_j(T_y).
\tag{2}
\]
Use a compact subset of the actual shifted-energy chart \(J_{\mathrm{old}}\). There is no lower bound separating the complete child resolvent from its spectrum on (2). The other original cap and the complement of \(\vartheta\) remain parts of the original problem. In particular \(m'\) below means the full derivative
\(\vartheta'\kappa_j+\vartheta\kappa_j'\); neither contact is discarded.

No momentum factor is moved through a physical neck. The physical current will always have \(m(T_y)\) at its original input side.

## Exact momentum derivative

Write \(p=p_y\), \(t=|p|^2/2\), \(\lambda=z-t\), and
\[
G(\lambda)=(h_3-\lambda)^{-1},\qquad
\widehat r_0(p,z)=B_3\widehat c(p)
-\sqrt\gamma F_3(\lambda)\widehat f_{\mathrm o}(p).
\]
Initially take nonreal \(z\) and original source graph-core vectors. Parameter derivatives hold the amplitudes \(f_{\mathrm o},c\) fixed. They differentiate the response operator, not an arbitrary parameter-dependent selected family.

The literal Fourier derivative is
\[
\begin{aligned}
\partial_{p_\ell}\widehat u_0
={}&-p_\ell G(\lambda)^2\widehat r_0\\
&+G(\lambda)\bigl[
B_3\partial_{p_\ell}\widehat c
-\sqrt\gamma F_3(\lambda)\partial_{p_\ell}\widehat f_{\mathrm o}
+\sqrt\gamma p_\ell F_3'(\lambda)\widehat f_{\mathrm o}
\bigr].
\end{aligned}
\tag{3}
\]
The energy derivative of that same operator is
\[
\partial_z\widehat u_0
=G(\lambda)^2\widehat r_0
-\sqrt\gamma G(\lambda)F_3'(\lambda)\widehat f_{\mathrm o}.
\tag{4}
\]
Thus the characteristic derivative cancels both terms that differentiate the shifted child parameter:
\[
\boxed{
(\partial_{p_\ell}+p_\ell\partial_z)\widehat u_0
=G(\lambda)\bigl[
B_3\partial_{p_\ell}\widehat c
-\sqrt\gamma F_3(\lambda)\partial_{p_\ell}\widehat f_{\mathrm o}
\bigr].
}
\tag{5}
\]
No optical zero has been used. The full \(h_3\), including every point and continuous branch, remains inside \(G\). In a spectral representation its double-pole factor is
\((\mu+t-z)^{-2}\); (5) cancels it algebraically before any boundary value is taken.

With \(p_\ell=-i\partial_{y_\ell}\), equation (5) becomes
\[
\boxed{
\mathcal W(z)(y_\ell\theta)
=(y_\ell+i p_\ell\partial_z)\mathcal W(z)\theta.
}
\tag{6}
\]
The operator \(y_\ell\) multiplies both original source coordinates. In particular it cannot be replaced by a moment of only the finite probe or only the proper source.

The cap contributes its own exact derivative:
\[
\boxed{
m\mathcal W(y_\ell\theta)
=(y_\ell+i p_\ell\partial_z)m\mathcal W\theta
-i p_\ell m'(T_y)\mathcal W\theta.
}
\tag{7}
\]
Every displayed momentum factor commutes with the complete product and the spectator lifts; none has been commuted through a spatial cutoff.

For reference, let \(A_y=\tfrac12(y\cdot p+p\cdot y)\). Contracting the Fourier identity gives
\[
A_y\,m\mathcal W\theta
+2iT_y\partial_z(m\mathcal W\theta)
=m\mathcal W(A_y\theta)
+2iT_y m'(T_y)\mathcal W\theta.
\tag{8}
\]
The surviving source is the actual outer dilation of the coefficient. Cancellation of the parameter derivative does not eliminate it.

## Selected combined derivative

There is a bounded selected meaning of the combined left side of (7) on an explicit source domain. Use the unchanged inner-weight spaces of [regular child two-sided current](su4-regular-child-two-sided-current.md), equations (4)–(5):
\[
\mathscr X
=L^2_y(L^2_{x,-1})\oplus L^2_y(\mathbb C^{m_3}),
\qquad
\mathcal W(z):\mathscr X\longrightarrow\mathcal D^3_{-s},
\qquad \tfrac12<s<1.
\tag{9}
\]
The physical target has child weight \(\rho_3^{-s}\), no outer spatial weight, and its complete spectator form derivative. These maps retain the fixed shifted chart.

For \(\theta,y_\ell\theta\in\mathscr X\), define
\[
\mathcal Z_{\ell,m}(z)\theta
:=m\mathcal W(z)(y_\ell\theta)
+i p_\ell m'(T_y)\mathcal W(z)\theta.
\]
The original compact outer momentum support and (9) prove
\[
\boxed{
\|\mathcal Z_{\ell,m}(z)\theta\|_{\mathcal D^3_{-s}}
\le C\bigl(\|y_\ell\theta\|_{\mathscr X}
+\|\theta\|_{\mathscr X}\bigr).
}
\tag{10}
\]
This family has the same selected continuity as the one-resolvent maps in (9). At nonreal \(z\), (7) identifies it with
\[
(y_\ell+i p_\ell\partial_z)m\mathcal W(z)\theta.
\]
At the boundary, (10) defines the combined expression through its displayed right side. It asserts no separate boundary domain for \(y_\ell u_0\), \(\partial_z u_0\), or \(G(\lambda)^2r_0\).

The completed critical source graph supplies negative total source weights. It does not supply the additional first outer moment in (10), or even the stronger unweighted-outer base norm \(\mathscr X\). Thus (10) is a source-dependent cancellation estimate on its actual domain; it is not a new critical-domain endpoint estimate.

## Literal physical current identity

Let \(\chi\) be an original scalar homogeneous comparable-neck cutoff and let
\[
\mathcal J_\chi=[L,\chi].
\]
The potential of \(H_3\) commutes with the scalar \(\chi\). On the actual gauge-invariant form core, with the fixed mass-normalized physical metric,
\[
\mathcal J_\chi
=-d\chi\cdot\nabla-\tfrac12\Delta\chi,
\qquad
[\mathcal J_\chi,y_\ell]=-\partial_{y_\ell}\chi,
\qquad
[\mathcal J_\chi,p_\ell]=i[L,\partial_{y_\ell}\chi].
\tag{11}
\]
These are identities for the local unpenalized physical product \(L\), not the nonlocal penalized \(K\). Their current realization is the original charge-form realization. No separate bound for an ordinary unrestricted child derivative is inferred from the displayed coordinate formula.

Let \(Q_M=1-P_M(H_3)\) be the original finite-point complement, or take \(Q_M=1\) when retaining all original point branches in the same formula. Keep the actual order
\[
v(z)=Q_Mm(T_y)\mathcal W(z)\theta.
\tag{12}
\]
The projection commutes with the spectator multipliers and parameter differentiation. It is not commuted with \(h_3\), \(C_3\), \(F_3\), or \(\chi\). Applying (7), then only the scalar commutators (11), gives
\[
\boxed{\begin{aligned}
\mathcal J_\chi Q_Mm\mathcal W(y_\ell\theta)
={}&(y_\ell+i p_\ell\partial_z)\mathcal J_\chi v\\
&-(\partial_{y_\ell}\chi)v
-[L,\partial_{y_\ell}\chi]\partial_zv\\
&-i\mathcal J_\chi p_\ell Q_Mm'(T_y)\mathcal W\theta.
\end{aligned}}
\tag{13}
\]
The same original outer embedding \(J_{\mathrm o}\) multiplies the entire right side to give the physical source identity. It stays outside the braces; commuting \(p_\ell\) through that embedding would create additional section derivatives.

On a comparable annulus of radius \(R\), the first remaining contact coefficient in (13) is \(O(R^{-1})\). The current \([L,\partial_{y_\ell}\chi]\) has coefficients \(d\partial_{y_\ell}\chi=O(R^{-2})\) and \(\Delta\partial_{y_\ell}\chi=O(R^{-3})\), but its input is the actual on-shell derivative \(\partial_zv\). No estimate for that derivative follows from the one-resolvent bound (9). The last line is the literal cap derivative contact and need not lie on an elliptic child sector.

Equation (13) is the exact term remaining after the radial/energy cancellation in (5), for an outer-moment source coordinate. Its first contact term is not a second-power current coefficient. Its second contact term has that coefficient power but retains the unbounded derivative question. Further cancellation must involve the complete ordered expression; the terms are not independently assigned selected inverses or optical zeros.

## Radial origin and source translation

The same issue has a direct physical interpretation that does not require a scattering asymptotic. In the full mass-normalized coordinates \(Z=(X_3,y)\), let \(\varrho=|Z|\) and let \(\nabla_{\mathbb S}\) denote the angular derivative on the unit sphere. On the homogeneous portion of the actual cutoff, Euler's identity gives
\[
\mathcal J_\chi u
=-\varrho^{-2}
\left(\nabla_{\mathbb S}\chi\cdot\nabla_{\mathbb S}u
+\tfrac12\Delta_{\mathbb S}\chi\,u\right).
\tag{14}
\]
The radial derivative cancels exactly. Even an ordinary kinetic first-derivative bound would control \(\varrho^{-1}\nabla_{\mathbb S}u\), rather than \(\nabla_{\mathbb S}u\) with a free extra power. The actual complete charge graph gives its established form-current bound, without separately bounding an unrestricted child derivative. Identity (14) supplies no new angular regularity or extra current power.

Translate the original source coordinates by \(a\) in the outer variable. All the original spectator lifts, the caps and the full old pencil commute with this translation; consequently the actual regular response translates by the same amount, including its massive subtraction. Set
\(\chi_a(X_3,y)=\chi(X_3,y+a)\).
Then
\[
[L,\chi]\tau_a u_0
=\tau_a[L,\chi_a]u_0,\qquad
Z\cdot\nabla\chi_a=-a\cdot\nabla_y\chi_a.
\]
The radial decomposition about this translated source origin is therefore
\[
\boxed{
[L,\chi_a]u_0
=\frac{a\cdot\nabla_y\chi_a}{\varrho}\,\partial_\varrho u_0
-\varrho^{-2}\nabla_{\mathbb S}\chi_a\cdot\nabla_{\mathbb S}u_0
-\tfrac12\Delta\chi_a\,u_0.
}
\tag{15}
\]
When \(|a|\asymp\varrho\asymp|Z+(0,a)|\asymp R\), the displayed radial coefficient is generally of order \(R^{-1}\). For a neck varying in \(y\), a translation with a component along its outer gradient gives a nonzero coefficient of that order on an admitted smaller collar. This is an exact physical coefficient, not an inferred asymptotic lower bound on the full current of a chosen field.

In Fourier space the same translation multiplies both source coordinates by \(e^{-ip\cdot a}\). The right side of (5) acquires the literal term
\[
-i a_\ell e^{-ip\cdot a}G(\lambda)\widehat r_0.
\tag{16}
\]
Thus an outgoing radial argument centered at the source does not automatically supply radial cancellation for the original neck centered at the physical origin. Equations (13), (15), and (16) record the corresponding source moment and current terms without assuming a particular child scattering representation.

## Coupled equation retained

The independent old/global difference is still
\[
\Delta_N=u_0-\pi_N\alpha_c,\qquad
(L-z)(\Delta_N+v_{\mathrm f}+h_N)
=C_3r_{\mathrm o}-E_NAr_a-E_NI_{\mathrm{phys}}r_s
-(LE_N-E_NH_4)u.
\]
Here \(r_a=M_d^{-1}(\xi-j^\sharp f)\), and the full \(M_d\), source Gram, both residual legs, original caps, every original point branch and the continuous child remain. None of these equations supplies a first outer moment of the independent old coordinate merely by being differentiated formally. If the amplitudes themselves vary with \(z\), their derivatives must be added to (3)–(8); no differentiability of a weakly convergent original family is presumed.

The new result is the exact selected combined moment operator (10) and its literal physical current identity (13), with the surviving terms explained by (15)–(16). These formulas do not repeat the elliptic-cap gain or the negative-to-positive residual obstruction. They specify why radial cancellation alone has not established the on-shell critical neck-source estimate, while leaving open a cancellation or estimate supplied by the complete physical current assembly.
