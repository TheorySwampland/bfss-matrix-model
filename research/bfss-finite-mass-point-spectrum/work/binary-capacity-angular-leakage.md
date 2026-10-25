# Angular capacity leakage on the natural layer

Batch-95 update: the [subleading matching theorem](binary-capacity-subleading-matching.md) pays a second inner jet and macroscopic open continuation, identifies the actual transverse regular current, and sharpens the leakage to an asymptotic under sustained strong matching. The exact sixteen-row flow cancels its angular forcing; the resulting normalized-capacity correction is integrable and compatible with invisibility. A strict leading coefficient still requires additional global information.

## Result

The qualitative flux-creation mechanism in [capacity shape flow](binary-capacity-shape-flow.md) admits a quantitative estimate in the actual datum-transverse direction. The new ingredient is a bound for the complete interior Dirichlet-to-Neumann map on the derivative of the physical evanescent datum after its exact capacity pole is removed. The fast-ground component of that derivative is included.

Specialize to the authorized alternative in which the unique normalized global zero mode $\Omega$ is invisible. No assertion that this alternative occurs is made. Use the scalar global capacity $A_R$, capacitary section $V_R$, actual normal flux $N_R=\partial_\nu V_R$, normalized datum $f_R$, and true trace $t_R=\operatorname{tr}\Omega$ from the preceding note. Boundary vectors below are transported unitarily to the fixed unit sphere. Put

$$
\begin{aligned}
w_R&=N_R/\sqrt{A_R},&
q_R&=(1-P_{f_R})w_R,&
\nu_R&=\tfrac12\|q_R\|^2,\\
\theta_R&=\sqrt R\,|\langle t_R,f_R\rangle|^2/A_R,&
\mathfrak b_R&=\mathcal B_{\mathrm{int},R}[f_R],&
I_R^L&=[R,R+L/\sqrt R].
\end{aligned}
\tag{1}
$$

Here $q_R$ is a boundary vector; the original charge quadratic form is written $q_2[\cdot]$. For every fixed $L>0$ and $\theta_0>0$, the actual estimate is

$$
\boxed{
\inf_{s\in I_R^L}\theta_s\ge\theta_0
\quad\Longrightarrow\quad
\int_{I_R^L}(\nu_s+\mathfrak b_s)\,ds
\ge c_{L,\theta_0}R^{-3}.
}
\tag{2}
$$

The constant also depends on the fixed physical construction. Neither term in the integrand has been replaced by a formal normal model.

In particular, if sustained leading cancellation gives $\theta_R\to1/k$, and actual interior matching satisfies $\mathfrak b_R=o(R^{-5/2})$, then

$$
\boxed{
\int_R^{R+L/\sqrt R}\nu_s\,ds\ge c_LR^{-3}.
}
\tag{3}
$$

This is compatible with the preceding necessary condition that the same integral tends to zero. It gives neither an order-one integral nor a strict leading residue coefficient. It identifies a positive subleading scale that the actual capacitary flux must carry when interior matching is sufficiently small. This batch-94 derivation awaits independent review; the original spectrum question remains unresolved.

## Actual angular motion of the datum

Choose the harmless parallel phase of the normalized datum, so $\langle f_R,f_R'\rangle=0$. The completed common-charge section has a flat residual in every fixed graph norm, so this phase choice changes its preceding radial relation only by another flat term. Let

$$
\eta_R=\|f_R'\|,
\qquad g_R=f_R'/\eta_R,
\qquad
\mathcal A_{\mathrm f}=\frac{x\cdot\partial_x+8}{2}.
\tag{4}
$$

The sixteen real fast coordinates have normalized scale $x=\sqrt{\sqrt2s}\,z$. Under transport of the ambient sphere to the unit sphere, $s$ and $z$ both scale by $R$. Consequently $x$ scales by $R^{3/2}$. The unitary fast normalization contributes the accompanying scalar term eight. Thus, represented in the normalized fast chart at radius $R$,

$$
\boxed{
f_R'=\frac3R\mathcal A_{\mathrm f}v_0+O_{\mathrm{graph}}(R^{-5/2}).
}
\tag{5}
$$

The coefficient is three rather than the coefficient one in the slow radial fast-scaling connection: these are derivatives in different fixed Hilbert spaces. The first physical transport, ambient-sphere phase, density, normalization and gate corrections have graph size $O(R^{-3/2})$ before differentiation and contribute to the displayed remainder. Flat analytic repairs remain flat. Angular derivatives in the complete charge are retained.

The coefficient can be calculated without expanding the full common vector. The [actual common-charge construction](binary-evanescent-common-charge.md) gives reduced fast density $I/256$ on the neutral level with one positive and one negative excitation. Write

$$
K_-=\sum_{i=1}^8a_{i,+}a_{i,-},
\qquad K_+=K_-^*,
\qquad
\mathcal A_{\mathrm f}=\tfrac12(K_--K_+),
\qquad [K_-,K_+]=N_B+8.
\tag{6}
$$

The normalized trace of $N_B$ on that level is one: each of the two excitations is bosonic in eight of its sixteen choices. Only the eight equal-index boson-pair states contribute to the trace of $K_+K_-$, whose normalized value is $8/256=1/32$. Number-changing cross terms have zero expectation. Hence

$$
\boxed{
\|\mathcal A_{\mathrm f}v_0\|^2
=\tfrac14\left(2\langle K_+K_-\rangle+\langle N_B+8\rangle\right)
=\frac{145}{64},
\qquad
\eta_R=\frac{\sqrt{1305}}{8R}+O(R^{-5/2}).
}
\tag{7}
$$

The leading derivative is orthogonal to the datum because $\mathcal A_{\mathrm f}$ changes boson occupation by two. The profile $g_R$ has uniformly bounded fixed Gaussian graph norms and $g_R'=O_{\mathrm{graph}}(R^{-1})$. Over a natural layer its angular displacement is only $O(R^{-3/2})$. This is the source of the subleading scale in (2).

## Complete inward lift for the derivative profile

The boundary vector $g_R$ has a nonzero fast-ground component, so a positive-fast half-line extension alone is incomplete. There is an actual physical interior lift $E_{g,R}$ with exact native-sphere trace $g_R$ satisfying

$$
\boxed{
\begin{aligned}
G_{g,R}&=H_2E_{g,R},&
\|G_{g,R}\|&\le CR^{-3/2},\\
\|E_{g,R}\|&\le C\sqrt R,&
q_2[E_{g,R}]&\le C\sqrt R,\\
\|\partial_\nu E_{g,R}\|+\|\overline B_Rg_R\|
&\le C\sqrt R .
\end{aligned}
}
\tag{8}
$$

Here $\overline B_R$ is the complete physical tangential charge operator from [the Cauchy observation](binary-zero-tail-cauchy-observation.md). The source in (8) includes all spatial, gauge, density and fermion terms.

For the positive-fast part use the inward Hamiltonian construction of [the boundary-pole lift](binary-evanescent-boundary-pole.md): in $t=\sqrt R(R-s)$, start with $e^{-t\sqrt{2\widehat H_{\mathrm f}}}h$, and solve the first complete forcing with the bounded zero-boundary inverse of $-\partial_t^2/2+\widehat H_{\mathrm f}$. Retain its generated open component. It has amplitude $O(R^{-3/2})$ and is cut off over a fixed physical width, contributing $O(R^{-3/2})$ to the full source norm.

For the fast-ground part extend the actual Gaussian column over $s\in[R/2,R]$ with a slow cutoff and derivatives of order $R^{-1}$. Its boundary normalization gives $L^2$ norm $O(\sqrt R)$. The leading normal Hamiltonian forcing is $s^{-1/2}F_0$, where $F_0$ is a finite normal oscillator column containing the actual mixed Yukawa term. Add the physical correction

$$
-s^{-3/2}\widehat H_{\mathrm f}^{-1}F_0.
\tag{9}
$$

The inverse in (9) acts only on this positive finite fast band. The remaining Hamiltonian source has size $O(s^{-2})$ per normalized slow slice, including the slow cutoff, fast scaling, angular derivative, quartic and density terms. Integration over width $O(R)$ gives the first bound in (8). The added normal boundary value has size $O(R^{-3/2})$ and is repaired with a decaying positive-fast layer; its derivative is $O(R^{-1})$, and its source is smaller than the bound in (8).

The actual sphere correction and first finite graph jet are treated before the exact trace repair. The remaining $O(R^{-3})$ graph error admits an ambient extension of width $R^{-1/2}$ with Hamiltonian residual $O(R^{-9/4})$. Flat ungated analytic changes admit the ordinary ambient repair with polynomial costs already used in the critical observation. This proves (8) for the complete datum. Positivity of the exact interior form also gives $\mathcal B_{\mathrm{int},R}[g_R]\le C\sqrt R$.

## Normal trace of the regular inverse

Let $\mathcal R_R^\perp$ be the exact zero-overlap inverse from [global zero-mode capacity](binary-global-zero-capacity.md). For $y=\mathcal R_R^\perp G$, the accepted reduced gap gives

$$
\|y\|\le CR^2\|G\|,
\qquad q_2[y]\le CR^2\|G\|^2,
\qquad
H_2y=G-\mathcal J_RV_R^*G.
\tag{10}
$$

Also $\|V_R\|\le C$. Indeed, $\Omega-\widetilde V_R$ is globally orthogonal to the whole zero kernel and has energy $A_R$; reduced Hardy bounds its norm inside $B_R$ by $CR\sqrt{A_R}$. The known capacity upper bound proves the assertion. Thus $\|H_2y\|\le C\|G\|$.

A Dirichlet Rellich estimate avoids the loss from treating the quartic potential by a bounded-coefficient elliptic bound. Write $T_y=\|\nabla y\|^2/2$, $B_y=\langle y,V_By\rangle$ and $F_y=\langle y,Yy\rangle$. The physical identity on the ball is

$$
\frac R2\|\partial_\nu y\|^2
=2T_y-4B_y-F_y
-2\operatorname{Re}
\langle H_2y,(X\cdot\nabla+27/2)y\rangle.
\tag{11}
$$

The quartic satisfies $B_y\ge0$, while the full finite-fermion Yukawa term gives $F_y\ge-CR\|y\|^2$. Hence $T_y\le q_2[y]+CR\|y\|^2$, and (10) gives $\|\nabla y\|\le CR^{5/2}\|G\|$. Insert these bounds in (11), using $2T_y-4B_y-F_y=2q_2[y]-6B_y-3F_y$. This proves

$$
\boxed{
\|\partial_\nu\mathcal R_R^\perp G\|\le CR^2\|G\|.
}
\tag{12}
$$

The identity is first justified for smooth Dirichlet vectors and extended to these sources by fixed-radius domain regularity. Applying (12) to the complete source in (8) costs only $O(\sqrt R)$.

## Exact pole removal in the tested boundary map

Put $\beta_R=(\mathcal N_{\mathrm{int},R}(0)-\overline B_R)/2$, so $\beta_R[h]=\mathcal B_{\mathrm{int},R}[h]\ge0$. Retain the lift overlap $\xi_{g,R}=\mathcal J_R^*E_{g,R}$, with $|\xi_{g,R}|\le C\sqrt R$. The exact inverse decomposition and capacity Green identity give

$$
\boxed{
\begin{aligned}
\beta_Rg_R
&=\operatorname{Reg}_Rg_R
-\tfrac14w_R\langle w_R,g_R\rangle
-\tfrac12N_R\xi_{g,R},\\
\operatorname{Reg}_Rg_R
&=\tfrac12\left(
\partial_\nu E_{g,R}-\overline B_Rg_R
-\partial_\nu\mathcal R_R^\perp G_{g,R}\right),
\qquad
\|\operatorname{Reg}_Rg_R\|\le C\sqrt R .
\end{aligned}
}
\tag{13}
$$

This is an identity for the complete physical Dirichlet-to-Neumann map on the known derivative profile. The pole has not been estimated by the regular gap. The final term is the raw/intrinsic lift correction and remains explicit.

## Paid weak flux equation

Set

$$
\mathcal C_R=\overline B_R+13/R,
\qquad p_R=\langle f_R,w_R\rangle,
\qquad z_R=\langle g_R,q_R\rangle,
\qquad h_R=-A_R'/A_R=\tfrac12\|w_R\|^2.
\tag{14}
$$

The fixed-sphere identities from shape flow are

$$
t_R'=\mathcal C_Rt_R,
\qquad
w_R'=-(\mathcal C_R+2\beta_R+h_R/2)w_R
-2\sqrt{A_R}\,t_R,
\qquad
\mathcal C_Rf_R=\ell_Rf_R+f_R'+r_R^{\mathrm{flat}},
\tag{15}
$$

where $\ell_R$ is real and $r_R^{\mathrm{flat}}$ is flat in every required fixed graph norm. The curvature term in $\mathcal C_R$ is the unitary surface-measure correction.

Differentiate $z_R$, insert (13), and use $\langle w_R,q_R\rangle=\|q_R\|^2=2\nu_R$. The rank-one term combines with $h_R/2$ to give

$$
\boxed{
z_R'
=-2p_R\left(\eta_R+\langle g_R,\beta_Rf_R\rangle\right)
+\langle d_R,q_R\rangle
+\left(\frac{\nu_R}{2}-\frac{|p_R|^2}{4}\right)z_R
+\epsilon_R,
\qquad \|d_R\|\le C\sqrt R.
}
\tag{16}
$$

One can take $d_R=g_R'-\mathcal C_Rg_R-2\operatorname{Reg}_Rg_R$. The bound follows from the complete graph and regular-DN estimates. The remaining terms contain $2\sqrt{A_R}\,\overline{\xi_{g,R}}\nu_R$, $-2\sqrt{A_R}\langle g_R,t_R\rangle$ and the flat relation in (15). The finite-profile observation and $A_R\ge c\mathsf G_R[\Omega]$ give $|\langle g_R,t_R\rangle|\le CR^{1/2}\sqrt{A_R}$. Since the invisible capacity is smaller than every inverse power,

$$
|\epsilon_R|\le C_MR^{-M}(1+\nu_R)
\quad\text{for every fixed }M.
\tag{17}
$$

No pointwise upper bound on $\nu_R$ is assumed. The retained lift correction will be paid by its integral.

The complete source calculation in the preceding note supplies

$$
\begin{aligned}
p_R
&=-2k\sqrt R\,
\frac{\overline{\langle t_R,f_R\rangle}}{\sqrt{A_R}}
+O(R^{-1/2}),\\
b_R'&=\ell_Rb_R+e_R,\qquad
b_R=\langle t_R,f_R\rangle,\qquad
|e_R|\le CR^{-1/2}\sqrt{A_R}.
\end{aligned}
\tag{18}
$$

On a layer where $\theta_R\ge\theta_0$, boundedness of $\theta_R$ and (18) give $cR^{1/4}\le|p_R|\le CR^{1/4}$. Moreover $|\operatorname{Im}(b_R'/b_R)|\le CR^{-1/4}$. Across that layer all $p_s$ have one common phase up to $O(R^{-3/4})$. This pays the phase of the forcing without differentiating an unknown small pole.

## Natural-layer estimate

Fix a nonnegative smooth bump $\phi$ compactly supported in $(0,L)$ and not identically zero. If $\int_{I_R^L}\nu_s\,ds\ge R^{-3}$, (2) already holds. Otherwise use

$$
m_R(s)=
\exp\!\left[-\tfrac12\int_R^s\nu_u\,du\right],
\qquad
\phi_R(s)=\phi(\sqrt R(s-R)).
\tag{19}
$$

Then $m_R=1+O(R^{-3})$. Multiplying (16) by $m_R$ cancels the $\nu_Rz_R/2$ term exactly. Integrate against $\phi_R$, take the real part in the common phase from (18), and integrate the derivative of $m_Rz_R$ by parts. The forcing $2p_R\eta_R$ contributes at least $cR^{-5/4}$, using (7).

The derivative of $\phi_R$, the coefficient $|p_R|^2/4$, and $d_R$ each cost at most $C_L\sqrt R$. Since $|z_R|\le\|q_R\|=\sqrt{2\nu_R}$, their integrals are bounded by $C_LR^{1/4}(\int_{I_R^L}\nu_s\,ds)^{1/2}$. Positivity and (8) give

$$
|\langle g_R,\beta_Rf_R\rangle|
\le\beta_R[g_R]^{1/2}\beta_R[f_R]^{1/2}
\le CR^{1/4}\mathfrak b_R^{1/2}.
\tag{20}
$$

Its term in (16) is therefore bounded after integration by $C_LR^{1/4}(\int_{I_R^L}\mathfrak b_s\,ds)^{1/2}$. Equation (17) makes the remaining integral negligible even if $\nu_R$ has narrow peaks. Thus

$$
cR^{-5/4}
\le C_LR^{1/4}
\left[
\left(\int_{I_R^L}\nu_s\,ds\right)^{1/2}
+\left(\int_{I_R^L}\mathfrak b_s\,ds\right)^{1/2}
\right]+o(R^{-5/4}).
\tag{21}
$$

Squaring proves (2). If $\mathfrak b_s=o(s^{-5/2})$, its layer integral is $o(R^{-3})$, proving (3). Conversely, leakage $o(R^{-3})$ would force an interior matching cost with integral at least $cR^{-3}$, or average at least $cR^{-5/2}$.

## Pointwise calibration and remaining coefficient

At any radius where $\nu_R=0$, one has $q_R=0$ and $\nu_R''=\|q_R'\|^2$. Projecting (15) onto $g_R$ gives

$$
\sqrt{\nu_R''}\ge
\left[
2|p_R|
\left(\frac{\sqrt{1305}}{8R}
-CR^{1/4}\sqrt{\mathfrak b_R}
+O(R^{-5/2})\right)
-CA_RR^{1/2}-O_M(R^{-M})
\right]_+.
\tag{22}
$$

Along such radii, $\theta_R\to1/k$ and $\mathfrak b_R=o(R^{-5/2})$ imply $\nu_R''\ge(1305k/4+o(1))R^{-3/2}$. The integrated theorem does not need a radius with exactly zero leakage or a uniform Taylor remainder.

The complement in (1), (13) and (16) is always the complement of the actual datum $f_R$. It is never replaced by the complement of the true zero trace. The projection mismatch in equation (23) of the preceding shape-flow note is retained rather than assumed small.

The new bound is quantitative at the natural subleading scale. Its geometric input is an $R^{-3/2}$ angular displacement across the layer, whose squared scale is $R^{-3}$. Both (3) and the earlier necessary limit $\int_{I_R^L}\nu_s\,ds\to0$ can hold simultaneously. No strict leading capacity coefficient follows. The full interior matching cost cannot be inferred from its leading cancellation alone, and the previous raw-source error is not silently improved to the independent $R^{-5/2}$ matching precision.

## Provenance

The own-unit entry was reread in full for batch 94. A focused helper calculated the Gaussian angular-motion coefficient, developed the regular-DN estimate and derived the weak flux equation. The route lead assembled the complete physical lift and Rellich payments, formulated the cost-or-leakage dichotomy under its stated nonzero-coefficient premise, and retained the complete-source phase and lift errors. Only the affected interface was explored; unchanged proofs were not broadly audited. Only this unit and temporary resources were used; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route; shared metadata and publication remain with the root.
