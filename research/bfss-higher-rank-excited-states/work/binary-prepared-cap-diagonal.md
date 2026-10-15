# Binary prepared cap diagonal

Date: 2026-10-16. Batch: 053. Status: an exact escape-cap formula identifies the energy diagonal belonging to the unchanged completed binary history. Its channel coefficient differs from the complete outgoing coefficient by $O(h^5)$ in energy $L^2$. The formula retains the terminal wave-operator column, every physical source and the initial endpoint. It does not identify this time-dependent source with an independently parameterized stationary cap. The unit [entry](../ENTRY.md) was reread in full. No unchanged certificate was rerun; these deductions received focused review in this batch.

## Complete history

Use the actual scaled Hamiltonian $H=\mathbb H_h$, exact comparison $K=A_h+p_y^2/2$, and isometric future wave operator $W$ from [binary terminal channel completion](binary-terminal-channel-completion.md). Write $U_H(t)=e^{-itH/h}$ and $U_K(t)=e^{-itK/h}$. Keep exactly

$$
\begin{aligned}
v^\sharp(t)&=\sum_{i=0}^3J_i(t)u_i(t)+Wu_4(t),
&d&=v^\sharp(0)=J_0(0)f,\\
a&=a_{\mathrm{out}}=f+\sum_{j=1}^4a_j,
&\mathcal F^\sharp&=(H-ih\partial_t)v^\sharp,\\
\mathcal F^\sharp(t)
&=\sum_{i=0}^3\mathcal E_i(t)u_i(t)
+(F_4(t)-W)b_4(t)+\mathcal F_{\mathrm{loc}}(t),
&b_4&=r_3u_3.
\end{aligned}
\tag{1}
$$

All four source histories, source-cutoff errors, physical collars, neighboring-box terms and time-gluing terms remain in (1). The established estimates and endpoint are

$$
\|\mathcal F^\sharp(t)\|\le Ch^6(1+t)^{-3},
\qquad
U_H(-t)v^\sharp(t)\longrightarrow Wa,
\qquad
WU_K(t)=U_H(t)W.
\tag{2}
$$

The statements below also hold on the original finite seed space, with its recorded seminorm. Strong convergence of a particular endpoint is sufficient; no uniform escape rate on the entire reducing channel is asserted.

## Escape cutoff and endpoint

Choose a smooth gauge-invariant radial multiplier $0\le\chi\le1$ in the scaled physical coordinate, zero on a ball and equal to one beyond a larger ball. The radius is fixed in time. For the published **physical output-cut** map $J_0(0)$, the inner ball can contain its support, giving $\chi d=0$. Compact position prefilters followed by spectral filters would not alone give that exact support statement. We retain $\chi d$ in every general identity.

The actual channel escapes every fixed physical ball:

$$
\|(1-\chi)WU_K(t)b\|\longrightarrow0
\quad(b\in\mathcal C_h),
\qquad
\|(1-\chi)v^\sharp(t)\|\longrightarrow0.
\tag{3}
$$

Indeed the defining wave-operator limit compares $WU_K(t)b$ with the bounded static binary embedding $J_{\mathrm{bin}}U_K(t)b$. On the compact-position, smooth-momentum dense class, its outer free motion leaves every bounded outer-position set because $|p_y|\ge v_{\min}>0$. The total physical radius dominates this outer separation. Density and boundedness extend the assertion to every $b\in\mathcal C_h$, including the complete $a$. Equations (2) then give the second limit. This uses neither asymptotic completeness nor a full physical local-decay theorem.

Define the actual cap source

$$
\begin{aligned}
q_\chi(t)&=[H,\chi]v^\sharp(t)\\
&=\sum_{i=0}^3[H,\chi]J_i(t)u_i(t)
+[H,\chi]Wu_4(t).
\end{aligned}
\tag{4}
$$

The last term is part of the source. Since $\chi$ is a scalar multiplier, the flat physical expression is $[H,\chi]=-h^2\nabla\chi\cdot\nabla-(h^2/2)\Delta\chi$, supported on its fixed annulus. Local ellipticity there and the existing operator-domain histories make $q_\chi$ locally Bochner integrable. A smooth approximation gives the same identities on the completed graph domains.

The product rule and finite-time identity are

$$
\begin{aligned}
(H-ih\partial_t)(\chi v^\sharp)
&=q_\chi+\chi\mathcal F^\sharp,\\
U_H(-T)\chi v^\sharp(T)-\chi d
&=\frac ih\int_0^T U_H(-t)
\bigl(q_\chi(t)+\chi\mathcal F^\sharp(t)\bigr)\,dt.
\end{aligned}
\tag{5}
$$

The complete defect in the second line includes $\chi(F_4-W)b_4$ and $\chi\mathcal F_{\mathrm{loc}}$. No additional directional, lateral or fast cutoff is imposed on (4). Decomposing its annulus into patches would require summing all resulting pieces and commutators.

## Convergent cap integral

Put

$$
C_T=\frac ih\int_0^T U_H(-t)q_\chi(t)\,dt,
\qquad
D_\chi=\frac ih\int_0^\infty
U_H(-t)\chi\mathcal F^\sharp(t)\,dt.
\tag{6}
$$

The second integral is absolutely Bochner integrable and $\|D_\chi\|\le Ch^5$. Equations (2), (3) and (5) prove strong convergence of the first one as an **improper** integral:

$$
\boxed{
C_T\longrightarrow C_\infty=Wa-\chi d-D_\chi,
\qquad
Wa=\chi d+C_\infty+D_\chi.
}
\tag{7}
$$

Absolute integrability of $q_\chi$ is unnecessary and is not claimed. In particular, no norm estimate for a differentiated wave operator is hidden in (7).

For a precise Abel definition set $\varepsilon=\eta/h>0$. The bounded primitive $C_T$ gives a genuine Bochner integral

$$
C_\eta^{\mathrm{Ab}}
\equiv\varepsilon\int_0^\infty e^{-\varepsilon T}C_T\,dT
=\lim_{S\to\infty}\frac ih\int_0^S
e^{-\eta t/h}U_H(-t)q_\chi(t)\,dt,
\qquad
C_\eta^{\mathrm{Ab}}\longrightarrow C_\infty.
\tag{8}
$$

Integration by parts proves the equality, including the vanishing upper term $e^{-\varepsilon S}C_S$; convergence to $C_\infty$ follows from (7). This defines the Abel integral even without an absolute estimate for its original integrand.

For every actual point-spectral projection $P_{\mathrm{pp}}$ of $H$, the full physical identity also retains

$$
P_{\mathrm{pp}}C_\infty
=-P_{\mathrm{pp}}\chi d-P_{\mathrm{pp}}D_\chi.
\tag{9}
$$

Here $P_{\mathrm{pp}}Wa=0$ because the constructed channel is absolutely continuous. Point components of the cap and defect can cancel; they are not separately set to zero. No resolvent pole subtraction is needed to define (7).

## Channel projection before the diagonal

Let $\Pi$ be any original orthogonal reducing projection for $K$, and let $\mathscr U_K$ be its exact energy representation with base measure $dE$, retaining every child label and multiplicity. First apply the channel map $\Pi W^*$ to the actual source. Define

$$
\begin{aligned}
Q_\Pi(t,E)&=(\mathscr U_K\Pi W^*q_\chi(t))(E),\\
\mathfrak c_{\chi,T}(E)
&=(\mathscr U_K\Pi W^*\chi d)(E)
+\frac ih\int_0^T e^{iEt/h}Q_\Pi(t,E)\,dt.
\end{aligned}
\tag{10}
$$

Finite-time Bochner integration and Fubini identify (10) in $L^2(dE)$ with $\mathscr U_K\Pi W^*(\chi d+C_T)$. Its limit and the Abel limit in (8) therefore agree:

$$
\boxed{
\mathfrak c_\chi
=\lim_{T\to\infty}\mathfrak c_{\chi,T},
\qquad
\|\mathscr U_K\Pi a-\mathfrak c_\chi\|_{L^2(dE)}
=\|\Pi W^*D_\chi\|\le Ch^5.
}
\tag{11}
$$

For $\chi d=0$, this is precisely the half-time Fourier diagonal of the same prepared cap. In general its initial term remains. Dividing by the original $m=\|a\|=1+O(h)\ge1/2$ gives error $Ch^5/m$ for the same scalar-normalized coefficient. No selected-channel mass denominator or independent normalization of the cap is silently replaced by one.

For clarity, a physical transform with a separate parameter $e$ would be

$$
\widehat q_{\chi,T}(e)=\int_0^T e^{iet/h}q_\chi(t)\,dt,
\qquad
\mathscr Q_T(\lambda,e)
=(\mathscr U_K\Pi W^*\widehat q_{\chi,T}(e))(\lambda).
\tag{12}
$$

At finite $T$, its diagonal $e=\lambda$ is the time integral in (10), before the factor $i/h$. Formula (11) defines its limiting diagonal in $L^2(dE)$, without assigning a bounded pointwise spectral trace to an arbitrary raw cap source. In particular, it does not assert pointwise convergence of $\widehat q_{\chi,T}(e)$ in the physical Hilbert space.

The physical projection is $P_{\mathrm{ch},\Pi}=W\Pi W^*$. It is applied to the source after $[H,\chi]$ has acted, and before taking the diagonal. Although it commutes with $H$, it need not commute with $\chi$. Thus $P_{\mathrm{ch},\Pi}[H,\chi]v^\sharp$ must not be replaced by $[H,\chi]P_{\mathrm{ch},\Pi}v^\sharp$. Its point spectrum vanishes because $W^*P_{\mathrm{pp}}=0$, consistently with the retained physical cancellation (9).

## Current factor and half-time synthesis

An exact free normal fiber fixes the orientation and normalization when comparing (11) with a stationary outgoing cap. Retain the exact child and transverse spectral energy $b$, put $k=\sqrt{2(E-b)}>0$, and use the unit-current column and energy-normalized column

$$
U_Ec=k^{-1/2}e^{ikx/h}c,
\qquad
\Psi(E)c=(2\pi h)^{-1/2}U_Ec,
\qquad
(\mathscr F_{\mathrm{ch}}g)(E)=k^{-1/2}\widehat g(k).
\tag{13}
$$

The outer Fourier transform is unitary. For an increasing escape cutoff $\chi_\uparrow$ with $\int\chi_\uparrow'=1$, and a decreasing compact outgoing cap $\chi_\downarrow$ with $\int\chi_\downarrow'=-1$, direct integration gives

$$
\begin{aligned}
\bigl[\mathscr F_{\mathrm{ch}}[H,\chi_\uparrow]U_Ec\bigr](E)
&=-i\sqrt{\frac h{2\pi}}\,c,\\
\alpha_+(E)
\equiv\bigl[\mathscr F_{\mathrm{ch}}[H,\chi_\downarrow]U_Ec\bigr](E)
&=+i\sqrt{\frac h{2\pi}}\,c,\\
-2\pi i\,\Psi(E)\alpha_+(E)&=U_Ec.
\end{aligned}
\tag{14}
$$

Indeed the $\chi''$ integral is zero, and the first derivative term is $-ihk\chi'U_Ec$. Equation (14) matches the sign of the incoming-minus-outgoing jump in [binary one-ended spectral jump](binary-one-ended-spectral-jump.md). It holds fiberwise on every strictly open normal channel, with its actual root; it does not replace the interacting source by a free scalar one.

The distinction between half-time and full-time synthesis also remains exact. For a smooth compact physical source family $q_e$, define $q(t)=(2\pi h)^{-1/2}\int e^{-iet/h}q_e\,de$ and $A(\lambda,e)=(\mathscr U_K\Pi W^*q_e)(\lambda)$. At positive Abel height, the channel extraction is

$$
\frac ih\int_0^\infty e^{(i\lambda-\eta)t/h}
(\mathscr U_K\Pi W^*q(t))(\lambda)\,dt
=-(2\pi h)^{-1/2}
\int\frac{A(\lambda,e)}{\lambda-e+i\eta}\,de.
\tag{15}
$$

The identity is first an $L^2$ or weak energy-tested formula at $\eta>0$. Where the boundary is defined, its kernel is $-\operatorname{PV}(1/(\lambda-e))+i\pi\delta(\lambda-e)$. A full-time integral instead gives

$$
\frac ih\int_{\mathbb R} e^{i\lambda t/h}
(\mathscr U_K\Pi W^*q(t))(\lambda)\,dt
=i\sqrt{\frac{2\pi}{h}}\,A(\lambda,\lambda).
\tag{16}
$$

Thus replacing the actual half-time source in (10) by a stationary parameter diagonal loses its principal-value contribution and can lose its initial endpoint. For the free increasing-cap synthesis, (14) and (16) recover the original coefficient exactly. They do not justify that replacement for the completed interacting history.

The endpoint can also be checked without a half-line convention. Extend $v^\sharp$ by zero to negative time, $v_+=\mathbf1_{t\ge0}v^\sharp$. In full-line distributions,

$$
(H-ih\partial_t)(\chi v_+)
=\mathbf1_{t\ge0}(q_\chi+\chi\mathcal F^\sharp)
-ih\chi d\,\delta_0.
\tag{17}
$$

Under the unitary temporal transform $(2\pi h)^{-1/2}\int e^{iEt/h}\,dt$, the last term is $-i\sqrt{h/(2\pi)}\chi d$. Multiplication by the Cook factor $i\sqrt{2\pi/h}$ therefore recovers exactly $+\chi d$ in (10), with no half factor. This temporal endpoint distribution is distinct from the physical point spectrum retained in (9).

One may change the cap geometry on this same history. Let $\chi_1,\chi_2$ both preserve the required local graph and satisfy the actual escape limit (3); put $\delta\chi=\chi_1-\chi_2$ and define $D_{\delta\chi}$ by (6). Subtraction gives

$$
\begin{aligned}
C_\infty(\chi_1)-C_\infty(\chi_2)
&=-\delta\chi\,d-D_{\delta\chi},\\
\mathfrak c_{\chi_1}-\mathfrak c_{\chi_2}
&=-\mathscr U_K\Pi W^*D_{\delta\chi},
&\|\mathfrak c_{\chi_1}-\mathfrak c_{\chi_2}\|_2
&\le Ch^5\|\delta\chi\|_\infty.
\end{aligned}
\tag{18}
$$

Each coefficient in (18) includes its own initial term from (10). A directional or handoff cutoff must first be shown to escape on this very history. The decreasing compact stationary outgoing cap in (14) is not itself such an escape multiplier: its complement has the required orientation, but all other caps, lateral and fast terms introduced by that complement must remain.

The remaining synthesis task is concrete: express the same $q_\chi(t)$, with all histories in (4), in terms of the proposed stationary cap family and its actual energy envelope, preserving both physical Cauchy rows and the complete original current-Gram normalization. A change of cap geometry needs its entire difference source and endpoint. The $O(h^5)$ comparison (11) then applies to that identified source. A separately chosen cap family, a compact complete-cutoff source whose radiation cancels, or a positive spectral density alone supplies no such identification or mixed incoming lower bound.
