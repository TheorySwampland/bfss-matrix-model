# Binary one-ended spectral jump

Date: 2026-10-16. Batch: 052. Status: an exact sign and spectral-jump bridge between the actual future binary wave operator and a one-ended stationary continuation. It identifies why the accepted outgoing late-birth return estimate does not by itself give the original incoming coefficient. An exact free-channel calculation exhibits the missing on-shell term. This does not show that a source-specific spectral estimate is impossible; it states the mixed estimate that would close this route. The unit [entry](../ENTRY.md) was reread in full. No independent review is claimed.

## Physical convention

Set

$$
H=\mathbb H_h,\qquad K=A_h+\frac12p_y^2,\qquad
R_H^\pm(E)=\lim_{\eta\downarrow0}(H-E\mp i\eta)^{-1}.
\tag{1}
$$

The upper energy half-plane gives the outgoing resolvent $R_H^+$. Retain the time-independent physical binary embedding $J=J_{{\rm bin},h}$ and the actual wave operator from [binary effective propagation](binary-effective-propagation.md#channel-wave-operator):

$$
W_+=\mathop{\rm s\!-\!lim}_{u\to+\infty}
e^{iuH/h}J e^{-iuK/h}.
\tag{2}
$$

This is the already constructed isometric channel. No global asymptotic completeness is assumed. Its spectral columns have prescribed outgoing comparison data, but the resolvent in their Lippmann--Schwinger expression is the incoming one. This sign is fixed by (2), rather than by the word “outgoing” applied to a coefficient.

For a free spectral column at energy $E$, write $J_E$ for its image and $C_E=(H-E)J_E$ for the actual embedding defect. Abel averaging (2), with height $\eta>0$, gives

$$
\begin{aligned}
\Psi_{+,\eta}(E)
&=\frac{\eta}{h}\int_0^\infty
e^{-\eta u/h}e^{iu(H-E)/h}J_E\,du\\
&=i\eta(H-E+i\eta)^{-1}J_E\\
&=J_E-(H-E+i\eta)^{-1}C_E.
\end{aligned}
\tag{3}
$$

The identity is first understood weakly against smooth compact comparison spectral tests, with the physical cutoffs and graph domains retained. It does not assume that $J_E$ is an $L^2$ vector or that a pointwise limiting absorption estimate has already been proved. The limit is the actual channel transform. In particular,

$$
\boxed{\Psi_+(E)=J_E-R_H^-(E)C_E.}
\tag{4}
$$

Adjunction gives the outgoing resolvent in the coefficient row $W_+^*$, consistently with the Abel extraction in [radial graph matching](binary-radial-graph-matching.md). Thus (4) does not alter that earlier row formula. It distinguishes the ket used as a global stationary detector from the adjoint radiation row.

## Actual free on-shell term

The sign difference is already decisive for the exact free binary operator; it is not caused by a threshold or a possible core pole. Use the planar Dirichlet cap from [free core trace](binary-outgoing-free-core-trace.md), partially Fourier transform its transverse outer variable, and keep the exact child spectral variable. On a fiber put

$$
b=\lambda+\frac12|\xi|^2,\qquad k=\sqrt{2(E-b)}>0.
\tag{5}
$$

Choose the strictly open part of the actual momentum window, so the outward normal momentum cutoff $\beta(p,\xi)$ is nonzero near $p=k$. Up to the fixed exterior-normal sign, the two exact physical Green conormal rows are

$$
C_E^+(s)=e^{ik(s-R_0)/h},
\qquad
C_E^-(s)=e^{-ik(s-R_0)/h}.
\tag{6}
$$

For the actual source ordering $\beta(p_r)q_R$, with $x>R_0$, their kernels are

$$
\begin{aligned}
\mathcal K_E^+(x)
&=\frac{i}{2\pi}\int
e^{-ip(x-R_0)/h}\frac{\beta(p,\xi)}{p+k}\,dp,\\
\mathcal K_E^-(x)
&=\frac{i}{2\pi}\int
e^{-ip(x-R_0)/h}\frac{\beta(p,\xi)}{p-k+i0}\,dp.
\end{aligned}
\tag{7}
$$

The first denominator stays away from zero on the outward plateau. The second is the boundary value of the exact lower-half-plane normal root. Its residue is on the actual strictly open channel:

$$
\boxed{
\mathcal K_E^-(x)
=\beta(k,\xi)e^{-ik(x-R_0)/h}
+O_L\!\left(\frac{h}{x-R_0}\right)^L.
}
\tag{8}
$$

To see (8), subtract $\beta(k,\xi)$ in the numerator. The resulting divided difference is smooth; each of its positive-order derivatives is integrable. Integration by parts handles that remainder, while

$$
\int_{\mathbb R}
\frac{e^{-ipd/h}}{p-k+i0}\,dp
=-2\pi i\,e^{-ikd/h},\qquad d>0,
\tag{9}
$$

gives the displayed term. A compactly supported normal source with phase $e^{ik(x-R_0)/h}$ therefore pairs coherently with (8). Its response is not arbitrarily small in $h$. Unit-current conversion retains its explicit root and $h$ factors and does not remove this residue.

This calculation is on the exact free child/transverse fiber inside the actual channel window. It is not a scalar replacement of the interacting operator. It shows why the nonstationarity used in the accepted [late-birth exterior return](binary-late-birth-exterior-return.md) cannot be transferred from $R_e^+$ to $R_e^-$ by changing a label. In the spherical geometry the same distinction is the stationary versus nonstationary canonical relation. All other angular, child, threshold and closed fibers remain in the full operators.

## Retained one-ended identity

Let $U_E$ be the chosen exact local stationary field from [the original higher-pair observation](stationary-original-higher-pair-observation.md), with both physical Cauchy rows and its original coefficient normalization. Choose a compact physical cutoff $\chi$ inside its exact corridor and put

$$
v_E=\chi U_E,\qquad
q_E=(H-E)v_E=[H,\chi]U_E
=q_{-,E}+q_{+,E}+q_{{\rm lat},E}+q_{{\rm fast},E}.
\tag{10}
$$

The last equality is a complete decomposition into the actual incoming cap, outgoing cap, lateral and fast cutoff sources. It is not a deletion of the latter terms. Smooth local cutoffs can be chosen so that $v_E$ is in the actual operator domain. For finite height,

$$
(H-E\mp i\eta)^{-1}q_E
=v_E\pm i\eta(H-E\mp i\eta)^{-1}v_E.
\tag{11}
$$

The spectral theorem gives the strong limit $(I-P_E)v_E$, where $P_E=\mathbf1_{\{E\}}(H)$. Thus, wherever the boundary values are realized in the relevant local graph, the one-ended identity is

$$
\boxed{
v_E-R_H^\pm(E)
\bigl(q_{-,E}+q_{{\rm lat},E}+q_{{\rm fast},E}\bigr)
=R_H^\pm(E)q_{+,E}+P_Ev_E.
}
\tag{12}
$$

It retains every source and the point component. After projection onto the actual binary channel, the last term vanishes. The complete compact source in (10) has zero on-shell radiation, in agreement with the closed-cut calculation in [the two-energy contact row](stationary-two-energy-contact-row.md).

Even if the outgoing cap $q_{+,E}$ has been proved to lie in the captured late-birth class, (051) only estimates its outgoing exterior response $R_e^+q_{+,E}$ at the inner interface. The incoming continuation in (4) requires the other sign. Their difference is exactly the spectral jump:

$$
\boxed{
(R_H^-(E)-R_H^+(E))q_{+,E}
=-2\pi i\,\frac{dP_H}{dE}(E)q_{+,E}.
}
\tag{13}
$$

Equation (13) is a weak spectral identity, with energy integration understood if a density is not available. On the actual binary reducing channel its measure is absolutely continuous. No full-space uniform limiting absorption statement follows from it.

## Source-specific target

Let $\Psi_{\rm ch}(E)$ be the energy-normalized stationary transform on the actual channel and let

$$
\alpha_q(E)=\bigl[\mathscr F_{\rm ch}q_{+,E}\bigr](E),\qquad
A_{\rm orig}(E)=
\Gamma_{2,h}(E)\mathcal C_-\Psi_{\rm ch}(E).
\tag{14}
$$

Both traces in $\mathcal C_-$, the actual current Gram, original source projector and original endpoint reconstruction remain in this definition. The two energy variables in $\alpha_q$ have been displayed: first transform the actual source with its parameter held fixed, then take its on-shell value. On a regular stationary chart this is its actual source radiation coefficient; otherwise the following identity is used only after energy testing. Smooth parameter families with the needed physical graph can also define this diagonal by their parameter Sobolev trace. No change of source family or equality of the two spectral variables is inferred from the packet estimate alone. Restricting (13) to this channel and applying the original row gives

$$
\boxed{
\Gamma_{2,h}(E)\mathcal C_-
P_{\rm ch}(R_H^--R_H^+)P_{\rm ch}q_{+,E}
=-2\pi i\,A_{\rm orig}(E)\alpha_q(E).
}
\tag{15}
$$

The source's positive spectral measure instead controls

$$
\left\langle q_{+,E},
\frac{dP_{\rm ch}}{dE}(E)q_{+,E}\right\rangle
=\|\alpha_q(E)\|^2.
\tag{16}
$$

Consequently a quantitative lower bound for

$$
\int_I\|A_{\rm orig}(E)\alpha_q(E)\|^2\,dE
\tag{17}
$$

on a common admissible window would close this source-specific route, provided the actual source and normalization are the same as those in the local observation. For example, one may prove a nonzero bounded mixed observation of the jump in (15), or compare the complete incoming continuation in (12) to the selected exact local detector. Equation (16), a small exceptional set, or a nonconcentrating detector profile can help preserve a proved lower bound; they do not provide the mixed lower bound in (17) by themselves. This is a missing estimate, not a claim that such an estimate is false.

The already established prepared identity

$$
J_0(0)f_h-W_+a_{{\rm out},h}=\Delta_h,
\qquad \|\Delta_h\|\le Ch^5
\tag{18}
$$

retains all early births and the terminal $W_hb_4$ term through its actual Cook representation. On a bounded physical energy window it also gives the same $h^5$ physical energy graph. A finite-time, bounded complete-trace observation can use that graph, with its actual trace norm, without a uniform global resolvent theorem. Turning the local stationary $h^{13/3}$ observation into such an observation of the same prepared column still requires an energy synthesis with both Cauchy rows and the energy-dependent original extractor. That identification is not established here. In particular, the outgoing estimate (051) supplies no replacement for the on-shell term (8) or for (15).

The new result is the exact sign, residue and retained one-ended jump identity. It leaves the original incoming coefficient and the global spectral question open.
