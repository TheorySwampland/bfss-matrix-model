# Binary strong channel clock

Date: 2026-10-20. Batch: 067. Status: a strong centered endpoint for the complete static reconstruction, followed by a fixed-\(h\) channel-clock graph theorem on a compact nonthreshold window. The full physical residence integral is retained. Its norm depends on the actual physical LAP constant and on the distance to every admitted child threshold. The result does not supply the uniform semiclassical clock budget needed for a prescribed-energy radiation lower bound. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The source and channel are those of [static terminal position](binary-static-terminal-position.md). The complete static interaction and its exact derivative come from [scaled exterior interaction](binary-scaled-exterior-interaction.md). The physical clock used below is the all-shell extension in [global clock weight](binary-global-clock-weight.md); it agrees with the original clock on the prepared channel plateau. The physical smoothing argument is given in [core clock residence](binary-core-clock-residence.md). No earlier coefficient calculation was rerun.

## Actual physical sector

All statements concern the unchanged restored physical ordinary type \(\Lambda_*=(6,6,6,0)\) and conjugation sign minus. The exact [ordinary branching and covariance](binary-uniform-child-moment.md#actual-child-sector) give \(\mu_2\ge\lambda_3-2=4\) and \(P_*^{\rm phys}W_h=W_hP_*^{\rm ch}\). Thus every admitted fast-vacuum child of this restored physical sector belongs to the complete reducing sum \(\Pi_{>2}\), where \(A_h\) has compact resolvent.

This restriction is applied to the complete Cook identity and actual source, not separately to a constant-boost chart. It retains every child level and multiplicity allowed by the original physical type. The complementary block below still contains all omitted fast, high-child and off-tube components.

The theorem does not apply to an unrestricted child continuum meeting the observation energy. In that different sector there is no positive separation between total energy and the full child spectrum; the all-shell identity \(g_h(p)\chi_h(K_h)=0\) used by the global-clock proof fails. A free relative clock cannot simply replace the full child propagation there. No such continuum is removed from the present source by an auxiliary spectral assumption: its absence in the retained channel is the stated exact ordinary-type consequence.

## Complete eliminated norm

Use the actual energy-independent exterior splitting

$$
H_{\rm ext}=
\begin{pmatrix}
K_{\rm ext}+E_{\rm raw}&b^*\\
b&D
\end{pmatrix},
\qquad
R_D(\lambda)=(D-\lambda)^{-1},
\qquad
V(\lambda)=E_{\rm raw}-b^*R_D(\lambda)b.
\tag{1}
$$

The complementary block \(D\) contains the entire fast, high-child and off-tube complement and has a fixed gap above the energy rectangle. For real \(\lambda\) in that rectangle the exact form identity is

$$
-\partial_\lambda V(\lambda)=b^*R_D(\lambda)^2b.
\tag{2}
$$

Let \(f_R\) be a retained input localized on one annulus \(r\asymp R\), in the natural retained form graph. The established holomorphic interaction bound and (2) imply

$$
\boxed{
\|R_D(\lambda)b f_R\|^2
=-\langle f_R,\partial_\lambda V(\lambda)f_R\rangle
\le Ch^2R^{-5/2}\|f_R\|_X^2 .
}
\tag{3}
$$

This estimate uses the sign of the exact derivative. Bounding the two Hamiltonian mixed terms separately would not give it.

The actual gapped complementary resolvent has exponential separated-annulus and transverse locality. On annuli neighboring the input, the physical radius is at most \(CR\); distant output is handled by that locality before summation. Consequently (3) gives

$$
\boxed{
\|R_D(\lambda)b f_R\|\le ChR^{-5/4}\|f_R\|_X,
\qquad
\|\rho R_D(\lambda)b f_R\|\le ChR^{-1/4}\|f_R\|_X.
}
\tag{4}
$$

Here the finite polynomial losses of the form source are absorbed in the exponential separated-output estimate. The same argument applies to the first radial block: the interaction derivative used in (3) already includes its actual boundary realization.

More generally, weighted dyadic summation gives

$$
\|R_D(\lambda)b\|_{X_{q-5/4}\to\mathcal H_q}\le C_qh,
\qquad
\|u\|_{\mathcal H_q}=\|\rho^qu\|,
\tag{5}
$$

for each prescribed finite \(q\). The input weights are the retained radial weights. Derivatives with respect to \(\lambda\) preserve (5): differentiating \(R_D(\lambda)b\) inserts additional powers of the same gapped resolvent, whose fixed-weight bounds are already established. No child-level difference is inverted, and there is no sum over individual eigenvectors.

## Right spectral reconstruction

Keep the exact static correction

$$
Y=-\int R_D(\lambda)b\,\psi(\lambda)\,
dP_{K_{\rm ext}}(\lambda),
\qquad
J_s=\mathcal I\psi(K_{\rm ext})+Y.
\tag{6}
$$

The spectral measure in (6) acts on the right. The fixed auxiliary cutoff \(\psi_0(K_{\rm ext})\), with support inside the plateau of \(\psi\), remains in every mapping statement.

The family \(R_D(\lambda)b\psi(\lambda)\) is smooth and compactly supported in \(\lambda\), with all finitely required derivative bounds in (5). Its Fourier transform therefore decays faster than any prescribed inverse power in that operator topology. The retained bounded-energy group \(e^{i\sigma K_{\rm ext}}\psi_0(K_{\rm ext})\) has polynomial weighted graph growth. Fourier integration, exactly as for the static right spectral residual, proves

$$
\boxed{
\|Y\psi_0(K_{\rm ext})\|_{X_{q-5/4}\to\mathcal H_q}
\le C_qh .
}
\tag{7}
$$

Thus the better eliminated Hilbert norm survives the right spectral integral. A pointwise estimate of its integrand without this Fourier argument would not suffice.

Let \(f_S=U_K(S)f\), where \(f\) belongs to the smooth channel core: finite sums of admitted child vectors with smooth compact outer-momentum support separated from zero, followed by the exact physical angular projection. This is a duality test class, not a change of the original source. At fixed \(h\) it is dense on the admitted channel window. Free propagation and the complete child moment estimate give capture at \(r\asymp1+S\), with arbitrary finite-order tails outside finitely many outgoing cones. The finite captured seminorm \(n(f)\) also controls \(T_Kf\).

For the exact cut full-space static map
\(J_{\rm b}=\mathsf E\kappa J_s\psi_0(K_{\rm ext})\theta\),
let \(\mathcal I_\infty\) denote its normalized leading inclusion with the same collars. Equations (7) and the retained collar locality imply

$$
\begin{aligned}
\|(J_{\rm b}-\mathcal I_\infty)f_S\|
&\le Ch(1+S)^{-5/4}n(f),\\
\|\rho(J_{\rm b}-\mathcal I_\infty)f_S\|
&\le Ch(1+S)^{-1/4}n(f).
\end{aligned}
\tag{8}
$$

The low retained spectral and Dirichlet/full-space discrepancies in this comparison have arbitrary prescribed captured-collar decay. They are included in (8).

## Global filter difference

Set \(J_{\rm new}=\chi_0(H_h)J_{\rm b}\), with the fixed global plateau filter of the static construction. The actual full-space form defect is

$$
\mathcal D=H_hJ_{\rm b}-J_{\rm b}K_h.
\tag{9}
$$

It contains the static retained residual and both physical/input collar commutators. On \(f_S\), its physical form-dual norm is \(Ch^2(1+S)^{-5/2}n(f)\), and its first-position dual norm is \(Ch^2(1+S)^{-3/2}n(f)\).

The filter difference is estimated before dropping either term. With the convention \(R_H(z)=(H_h-z)^{-1}\), almost-analytic calculus gives

$$
\chi_0(H_h)J_{\rm b}-J_{\rm b}\chi_0(K_h)
=-\frac1\pi\int
\bar\partial\widetilde\chi_0(z)\,
R_H(z)\mathcal D R_K(z)\,d^2z .
\tag{10}
$$

The identity first holds in common forms. On the fixed compact \(z\)-support, the global charge commutator \([Q_h,\rho]=O(h)\) gives weighted form-dual to Hilbert resolvent bounds with finite powers of \(|\operatorname{Im}z|^{-1}\). The retained resolvent preserves the smooth captured class, with the same kind of finite powers in its seminorm. Choose the almost-analytic order larger than all these finite losses. Since \(\chi_0(K_h)f_S=f_S\), (9)--(10) then prove

$$
\begin{aligned}
\|(J_{\rm new}-J_{\rm b})f_S\|
&\le Ch^2(1+S)^{-5/2}n(f),\\
\|\rho(J_{\rm new}-J_{\rm b})f_S\|
&\le Ch^2(1+S)^{-3/2}n(f).
\end{aligned}
\tag{11}
$$

This is a smooth-filter estimate at nonreal spectral parameters, not an application of the real-axis LAP. Its constants use the fixed source plateaux and finite captured graph orders. The high-energy part of \(J_{\rm b}\) is not assigned a compact support.

## Strong centered endpoint

The static future Cook result already gives

$$
\begin{aligned}
\|(W_h-J_{\rm new})f_S\|
&\le Ch(1+S)^{-3/2}n(f),\\
\|\rho(W_h-J_{\rm new})f_S\|
&\le Ch(1+S)^{-1/2}n(f).
\end{aligned}
\tag{12}
$$

The all-shell physical clock satisfies \(T\rho^{-1}\in\mathcal B\) and agrees with the projected channel clock on every future captured cone. The leading inclusion consequently satisfies

$$
(T-S)\mathcal I_\infty U_K(S)f
-\mathcal I_\infty U_K(S)T_Kf=o(1).
\tag{13}
$$

The errors in (13) are the actual separated collar error and, if a partition of angular charts is used, its \(O(C(d_h)h^2/(1+S))\) clock-gluing correction. Both tend to zero. Before that gluing, the interior equality follows from
\(T_{\rm loc}\mathcal I=\mathcal I T_K\)
and
\((T_K-S)U_K(S)=U_K(S)T_K\).

Combining (8), (11), and (12), both for \(f\) and \(T_Kf\), proves the strong limit

$$
\boxed{
\|(T-S)W_hU_K(S)f
-W_hU_K(S)T_Kf\|\longrightarrow0 .
}
\tag{14}
$$

For example the slowest displayed error is \(O(h(1+S)^{-1/4})n(f)\). The factor \(S\) multiplying an unweighted error is retained. A mere unweighted wave-operator limit would not justify (14).

The vectors \(W_hf\) on this core belong to \(D(\rho)\): first use the weighted reconstruction at a sufficiently late finite time and then the global energy-filtered finite-time position bound to return to time zero. This also justifies the finite-time physical clock pairings below.

## Full residence identity

Fix now one compact scaled nonthreshold interval \(I\), the actual finite pole projection \(P_I\), its complement \(Q_I\), and nested energy cutoffs as in the core-residence note. Let \(e\in D(\rho)\) have spectral support in the inner window and satisfy \(Q_Ie=e\).

The all-shell clock construction supplies

$$
V=\chi_1(H_h)\left(\frac{i}{h}[H_h,T]-1\right)\chi_1(H_h)
=\rho^{-\theta}B_h\rho^{-\theta},
\qquad
\frac12<\theta<1,
\tag{15}
$$

where \(\chi_1=1\) on the admitted energy supports. Its norm \(B_h\) may depend on the full nonthreshold distance \(d_h>0\). All core, collar, off-tube, and momentum-transition terms are included in (15).

For a smooth channel test \(f\) on the same energy window, put \(w_S=W_hU_K(S)f=U_H(S)W_hf\). The exact finite-time identity is

$$
\begin{aligned}
\langle (T-S)w_S,U_H(S)e\rangle
-\langle W_hf,Te\rangle
&=\int_0^S
\langle w_t,VU_H(t)e\rangle\,dt .
\end{aligned}
\tag{16}
$$

It follows first with bounded spatial regularizations of \(T\). The globally bounded compressed current, finite-time position propagation and the common energy supports justify passage to (16). Its right slot is the actual physical evolution of \(e\).

The two physical smoothing factors in (15) and the pole-subtracted LAP show that the right side has a strong Hilbert-space operator realization:

$$
\left\|
\int_0^\infty
W_I^*U_H(-t)VU_H(t)e\,dt
\right\|
\le C h\,\mathcal L_{h,I,\theta}\|B_h\|\,\|e\|.
\tag{17}
$$

Here \(W_I\) has a larger channel energy cutoff equal to one on the inner window. Equation (17) is the argument of the core-residence note with the full \(B_h\). It includes arbitrarily many core returns, and the convergence is strong for each \(e\).

Letting \(S\to\infty\) in (16) uses (14) and unitarity, so its left endpoint becomes
\(\langle T_Kf,W_h^*e\rangle\).
Therefore the channel derivative has the actual Hilbert-space representation

$$
\boxed{
T_KW_h^*e
=W_I^*Te+
\int_0^\infty W_I^*U_H(-t)VU_H(t)e\,dt
}
\tag{18}
$$

on the inner channel energy window. The usual bounded energy-cutoff commutator \(ih\,\partial_E\eta\) is included if the displayed derivative is written after an additional smooth cutoff. Since (18) represents the weak derivative by an \(L^2\) vector on the dense smooth channel core, it proves membership in the closed channel-clock graph. It is not only a quadratic-form identity.

## Original error

For the unchanged completed error in (1) of the core-residence note, set
\(e_I=Q_I\chi(H_h)e_0\).
The static first-position bound and the actual finite-rank eigenfunction moment bound give

$$
\|e_I\|\le Ch^5,\qquad
\|Te_I\|\le C^{\rm pos}_{h,I}h^5.
\tag{19}
$$

The constant \(C^{\rm pos}_{h,I}\) includes the physical first moments of the subtracted parent eigenvectors, as well as the fixed smooth-filter and clock norms. It is finite at fixed \(h,I\); no semiclassical estimate for it is assumed.

Since \(W_h^*P_I=0\), (18)--(19) give the graph estimate for the original coefficient error:

$$
\boxed{
\begin{aligned}
\chi(K_h)W_h^*e_0&\in D(T_K),\\
\|T_K\chi(K_h)W_h^*e_0\|
&\le Ch^5
\left(C^{\rm pos}_{h,I}
+h\mathcal L_{h,I,\theta}\|B_h\|\right).
\end{aligned}
}
\tag{20}
$$

An original smooth reducing channel cutoff \(\Pi\) supported on the strict momentum plateau can be inserted as well. There the all-shell clock equals the original one, and \([T_K,\Pi]\) is bounded of size \(O(h)\) in the fixed channel graph. Its additional contribution is \(O(h^6)\).

In the coarea-normalized channel representation \(T_K=ih\partial_E\) at fixed child parameter and angle. Put

$$
\mathfrak C_{h,I}
=1+C^{\rm pos}_{h,I}
+h\mathcal L_{h,I,\theta}\|B_h\|.
\tag{21}
$$

After the same smooth energy and channel cutoffs, the Hilbert-valued Sobolev inequality yields

$$
\boxed{
\|\Pi\chi(K_h)W_h^*e_0\|_{L^\infty_E}
\le C h^{9/2}\mathfrak C_{h,I}^{1/2}.
}
\tag{22}
$$

It supplies a continuous channel-coefficient representative on that fixed window. The estimate is for the actual completed comparison error, with every source history retained.

The old stationary observation scale is \(h^{13/3}\). Thus the sufficient remaining budget is

$$
\mathfrak C_{h,I}=o(h^{-1/3})
\quad\Longrightarrow\quad
\|\Pi\chi(K_h)W_h^*e_0\|_{L^\infty_E}
=o(h^{13/3}).
\tag{23}
$$

No such budget is proved here. In particular the distance \(d_h\) to the complete growing child threshold set can shrink, the physical LAP constant can grow, and the finite-rank parent moment constants have not been controlled uniformly. The fixed-rank zero-energy LAP concerns scaled energies of size \(h^{2/3}\), whereas the original binary preparation has fixed positive scaled energy.

## Continuous source coefficient

Within the same restored physical sector, the graph argument preceding (19) applies to any physical \(s\in D(\rho)\), after the same nonthreshold cutoff and actual finite pole subtraction. Those operations preserve \(D(\rho)\) at fixed \(h,I\). Since the pole subtraction vanishes after \(W_h^*\), it follows that \(\chi(K_h)W_h^*s\in D(T_K)\). In the fixed coarea representation this is a locally \(H^1\), hence continuous, channel coefficient.

Use the original fixed child spectral basis and outer angular convention on each nonthreshold patch. There is no change in the open-channel set inside that patch. The continuous representatives agree on overlaps because they agree almost everywhere in the same exact comparison representation. Thus the original compact contact source has a canonical continuous channel coefficient locally on the nonthreshold axis.

This upgrades one assertion of [continuous spectral Gram](binary-continuous-spectral-gram.md). In every original mesoscopic window, its open interval \(J_{c,h}\) can be taken inside one such patch. The bound there becomes

$$
\boxed{
\|\mathscr F_{\rm ch}s_h(E)\|
\ge \sqrt{c_*}\,h^{9/4},
\qquad \text{every }E\in J_{c,h},
}
\tag{24}
$$

for this continuous coarea representative. Indeed the Gram-ratio lower bound is continuous on \(J_{c,h}\), and its comparison with the channel norm was already true almost everywhere. Continuity extends the comparison to every point. The same interval can retain the positive integrated cap-current conclusion of that note.

There is still no bound on the width of \(J_{c,h}\), no assertion that it contains the prescribed center, and no pointwise cap-current conclusion. This qualitative continuity uses only finiteness of the fixed-\(h\) constants, whereas the small uniform error needed at a prescribed center still requires (23).

The new result is the actual fixed-window strong clock graph and its explicit remaining quantitative dependence. It does not replace the original source-exhaustive cap, establish a uniform prescribed-energy comparison, or imply full matching-kernel coverage at the packet's growing physical energy.
