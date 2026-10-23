# SU(4) physical fast incidence source

Date: 2026-10-23. Batch: 085. Status: the original homogeneous-neck kinetic incidence of the global inhomogeneous fast completion has physical source weight one even from the critical source weight minus one. The new estimate uses an exact physical projection identity before applying the genuine-fast current bound. It improves the earlier weight-one-half endpoint without assuming a positive opening moment. The source metric and both global residual legs remain explicit. The fixed child-padding companion has a separate exact selected-range realization; neither result constructs the whole global selected inverse or proves convergence of the full \(\Phi=-\Omega f\). The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original global field

Use the exact original physical partition and full-fast compression of [physical partition Feshbach assembly](su4-physical-partition-feshbach.md) and [global incidence residual](su4-global-incidence-residual.md). In common physical coordinates before the exact chart unitaries, write

\[
Uu=(\chi_a u)_a,\qquad U^*U=1,\qquad
C=UU^*=\chi\chi^*,\qquad
\sum_a\chi_a^2=1,
\tag{1}
\]

and let \(P\) be the direct sum of the original complete-child fast-vacuum projections, with the full physical core retained. Set \(Q=1-P\). These projections are formed before any finite child spectral restriction. In particular \(C\) and \(P\) need not commute.

Keep the unchanged active physical source \(A\), its full lifted source \(A_\chi=UA=a+d\), and the notation

\[
a=PA_\chi,\quad d=QA_\chi,\quad
R_Q^A(z)=(D_{\mathrm f}+dd^*-z)^{-1},
\quad B_A=B+ad^*,
\tag{2}
\]

\[
\mathcal D_A=\binom1{-R_Q^AB_A^*},\qquad
M_d=1+d^*(D_{\mathrm f}-z)^{-1}d,\qquad
j=a-B(D_{\mathrm f}-z)^{-1}d.
\tag{3}
\]

All physical source columns, complete child operators, original point spaces, probes and cross entries remain. The one global full-fast inverse in (2) is holomorphic near the fixed physical window. No independent row inverse is substituted.

For an admitted retained field \(f\) and original source coordinate \(\xi\), the actual inhomogeneous fast completion is

\[
w(z)=Q R_Q^A(z)d\xi,
\qquad V=\mathcal D_A(z)f+w(z),
\tag{4}
\]

\[
r_s=\mathcal S_Af-jM_d^{-1}\xi,
\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad u=U^*V.
\tag{5}
\]

Here reflection is \(T^\sharp(z)=T(\bar z)^*\). The exact equations are

\[
\begin{aligned}
(1-C)V&=R_\perp(z)(1-C)\mathcal I r_s,
&R_\perp(z)&=(H_\perp-z)^{-1},\\
(H_4-z)u&=A r_a+U^*\mathcal I r_s,
&\mathcal I&=\binom10.
\end{aligned}
\tag{6}
\]

The auxiliary mass has its existing fixed gap; it is not a mass on an unpenalized fine ground state or continuum. Both residuals in (5)–(6) stay in the global problem.

## Physical projection identity

Let \(Q_{\mathrm{row}}\) be the diagonal original physical charge on the padded rows. Let \(Q_\chi\) be its exact covariant lift, using the original connection
\(\Gamma_j=[C,\partial_jC]\).
Put

\[
H_{\mathrm{row}}=\operatorname{diag}(H_4),
\qquad
\mathcal L_\Gamma=Q_\chi^2-H_{\mathrm{row}}.
\tag{7}
\]

This is the complete connection form, including its scalar second derivatives, Clifford terms and connection-square entries. The auxiliary mass is separate and disappears under \(U^*\). The original exact intertwining is
\(U^*Q_\chi=Q_4U^*\).
For any admitted row field \(w\), define \(\eta=(1-C)w\). Then \(U^*\eta=0\), so

\[
U^*\mathcal L_\Gamma\eta
=-\sum_a\chi_aH_4\eta_a
=\sum_a[H_4,\chi_a]\eta_a.
\tag{8}
\]

The second equality is the distributional product rule applied to
\(\sum_a\chi_a\eta_a=0\).
Use the exact Cartesian kinetic normalization \(-\Delta/2\), with its fixed mass metric, and expand \(\eta_a=w_a-\chi_aU^*w\). Since every physical potential commutes with a scalar cutoff and
\(\sum_a\chi_a\nabla\chi_a=0\), one obtains

\[
\boxed{
U^*\mathcal L_\Gamma(1-C)w
=\sum_a[H_4,\chi_a]w_a
+\frac12\left(\sum_a|\nabla\chi_a|^2\right)U^*w.
}
\tag{9}
\]

For example,
\(\sum_a[H_4,\chi_a](\chi_av)
=-\frac12\sum_a|\nabla\chi_a|^2v\).
This fixes the sign and coefficient in (9).

Equation (9) is an identity on the original physical core, then on the admitted weighted form spaces by closure. All multipliers vanish before their artificial row boundaries, so zero extension produces no additional boundary current. Exact chart, density and Clifford transports can be applied afterwards. The identity concerns one actual global row field and its global fast inverse; it does not identify independently propagated product fields.

The point of (9) is its order. Even when \(w=Qw\), the field \((1-C)w\) need not be genuinely fast. The right side puts the first-order current back on the genuine-fast \(w\), before estimating it.

## Actual homogeneous-neck fast test

Let \(\eta_N\) be an admitted physical output multiplier for the original homogeneous neck contribution. On this part of the original source, the fast and potential gates are on their prescribed plateaux. The scalar cutoffs have their homogeneous first and second derivative bounds. The complementary gate and fixed-core source pieces remain in their original slots; none is included by assigning it a false homogeneous derivative bound.

On one proper row and a padded annulus of radius \(R\), let \(P_a=J_aJ_a^*\), \(Q_a=1-P_a\) be its actual complete-child fast projection. The needed current estimate is

\[
\boxed{
\eta_N[H_4,\chi_a]Q_a:
\mathcal H_b\longrightarrow\mathcal Y_{4,b+1}.
}
\tag{10}
\]

The estimate is for the scalar physical Schrödinger current, with its whole potential cancellation. It is not obtained by estimating its two charge-product terms independently. Here is the complete-child argument, extending the actual fast-test calculation in [global incidence residual](su4-global-incidence-residual.md), equations (15)–(17), to the original outer row projections.

For a genuine-fast test \(Q_av\), the physical Yukawa coefficient is bounded by \(CR\) on the fixed relative cone. The full-fast lower bound absorbs this Hilbert term. Consequently

\[
\|\nabla Q_av\|_{\mathrm{current\ collar}}
\le C\|v\|_{\mathscr V_a}.
\tag{11}
\]

Insert the existing larger scalar padding, chosen in the class commuting with \(P_a\), before applying the gap. The \(O(R^{-1})\) first derivative and \(O(R^{-2})\) scalar divergence of \(\chi_a\) then control \(Q_a[H_4,\chi_a]Q_av\) by \(CR^{-1}\|v\|_{\mathscr V_a}\).

For a retained test \(J_af\), write \(s\) for all retained child and center variables and \(Y\) for the actual off-block normal. The central block gauge torus fixes every retained child tuple, including noncommuting ones, and has no invariant normal linear functional. Thus
\(d_Y\chi_a(s,0)=0\).
The exact trace metric is block-orthogonal at \(Y=0\). In the actual pulled-back first-order current its coefficients therefore obey

\[
|b_s(s,0)|\le CR^{-1},\qquad
|b_s(s,Y)-b_s(s,0)|+|b_Y(s,Y)|
\le CR^{-2}|Y|,
\tag{12}
\]

and its scalar density/divergence term has size \(O(R^{-2})\). The intrinsic section satisfies

\[
\||Y|J_a\|\le CR^{-1/2},\qquad
\||Y|\nabla_YJ_a\|\le C,
\qquad \|\nabla_sJ_a\|\le CR^{-1/2}.
\tag{13}
\]

The leading term \(b_s(s,0)J_a\partial_sf\) is killed exactly by the output \(Q_a\). The remaining derivative on \(f\) has coefficient norm \(O(R^{-5/2})\). The normal derivative on the section costs \(O(R^{-2})\), and the slow derivative on the section costs \(O(R^{-3/2})\). The complete retained kinetic estimate
\(\|\nabla_sf\|\le C\|f\|_{\mathcal V_{\mathrm{ret}}}+CR^{1/2}\|f\|\)
pays the remaining ordinary derivative. It does not restrict the child spectrum or replace an orbital generator by a bounded spin matrix.

These estimates give

\[
\|Q_a[H_4,\chi_a]v\|
\le CR^{-1}\|v\|_{\mathscr V_a}.
\tag{14}
\]

The actual density and gauge-frame coefficients are included in (12)–(14); the physical Gauss constraint is used before estimating the frame action. Taking the distributional adjoint gives (10). Summing the admitted annuli uses the diagonal slow weights commuting with the fast projection; they are equivalent to the total physical radius on the padded row. This argument retains the complete \(31\), \(22\), and \(211\) children. A regular row uses the same argument with only center variables in \(s\); if \(P_a=0\), there is no retained-test term.

The estimate does not cover a raw fast-gate derivative outside this homogeneous collar. Such a term stays among the explicit gate companions, with the placement established for that original source. A full global conclusion cannot discard it.

## Critical global incidence source

The global fast estimate from [coherent regular response](su4-coherent-regular-response.md), equations (10)–(11), gives

\[
\boxed{
w(z)=Q R_Q^A(z)d\xi
\in\mathscr V_{b+1/2}\cap\mathcal H_{b+1},
\qquad \|w(z)\|_{\mathscr V_{b+1/2}}+
\|w(z)\|_{\mathcal H_{b+1}}
\le C_b\|\xi\|_{X_b}.
}
\tag{15}
\]

This retains the original complete source metric, since
\(R_Q^Ad=(D_{\mathrm f}-z)^{-1}dM_d^{-1}\).
No decay of the unfiltered \(d\) is assumed, and \(M_d\) is not diagonalized.

Define the literal physical homogeneous-neck contribution by

\[
\mathcal T_N(z)\xi
=\eta_NU^*\mathcal L_\Gamma(1-C)Q R_Q^A(z)d\xi.
\tag{16}
\]

Apply (9) before the estimates. Its first term has weight \(b+2\) by (10) and the Hilbert placement in (15). Its second has the stronger weight \(b+3\), because the squared scalar derivative is \(O(\rho^{-2})\) on this collar. Therefore

\[
\boxed{
\mathcal T_N(z):X_b\longrightarrow\mathcal Y_{4,b+2}.
}
\tag{17}
\]

For each strict \(t<b+2\), the map into \(\mathcal Y_{4,t}\) is compact. Its exterior norm is \(O(R^{t-b-2})\). On a bounded physical region the fast response has its local form bound from (15), hence is compact into local Hilbert space. The genuine-fast current map (10) then gives compactness into the form dual; the zeroth-order term is simpler. The family is norm continuous there, including the real window, by the holomorphic weighted global fast inverse and the same tail argument.

In particular,

\[
\boxed{
\begin{aligned}
\xi\in X_{-1}&\Longrightarrow
\mathcal T_N\xi\in\mathcal Y_{4,1},
&&\text{compact into }\mathcal Y_{4,t},\quad 1/2<t<1,\\
\xi\in X_{-\sigma},\quad 1/2<\sigma<1
&\Longrightarrow\mathcal T_N\xi\in\mathcal Y_{4,2-\sigma},
&&\text{compact into }\mathcal Y_{4,t},\quad 1<t<2-\sigma.
\end{aligned}
}
\tag{18}
\]

The first line supplies the actual strict-reference source domain even at the unimproved critical input. It improves the former estimate obtained by first projecting to \((1-C)w\), which only reached weight \(1/2\). The first line is not a source weight greater than one; the second is.

If \(R_A^\pm(E)=(H_4+AA^*-E\mp i0)^{-1}\) is the already established strict physical reference, (18) gives the concrete compact comparison leg

\[
R_A^\pm(E)\mathcal T_N(E):
X_{-1}\longrightarrow\mathcal D_{4,-t},
\qquad 1/2<t<1.
\tag{19}
\]

Its selected continuity follows from the reference's strong convergence, uniformly on the compact source image. Equation (19) applies that reference only to the positive source in (16); it never applies it directly to an arbitrary negative-weight \(A\xi\). The two signs are the original reflected reference sides.

## Both residual legs retained

For the actual inhomogeneous retained field (4)–(6), the coherence equation gives

\[
(1-C)\mathcal D_Af
=-(1-C)w+R_\perp(z)(1-C)\mathcal I r_s.
\tag{20}
\]

Its homogeneous-neck physical kinetic contribution is consequently the exact sum

\[
\boxed{
\eta_NU^*\mathcal L_\Gamma(1-C)\mathcal D_Af
=-\mathcal T_N(z)\xi
+\eta_NU^*\mathcal L_\Gamma R_\perp(z)(1-C)\mathcal I r_s.
}
\tag{21}
\]

The second term is not omitted. If the actual retained residual has positive form-dual weight \(\beta\), the fixed auxiliary inverse preserves that weight in the form graph. The ordinary inverse-radius connection form on this homogeneous collar then places the second term in \(\mathcal Y_{4,\beta+1}\), compactly in each strictly smaller weight. In particular positive hybrid data, which embed in the uniform weight \(\sigma>1/2\), give a source of weight \(1+\sigma\). This conditional placement preserves the supplied residual norm; it does not improve an arbitrary negative residual into a positive one.

The other residual is still exactly \(r_a=M_d^{-1}(\xi-j^\sharp f)\), and the physical forcing is still both terms in (6). Neither (17) nor (21) sets \(r_a\) or \(r_s\) to zero. The original physical border, when present, retains its finite fast self-energy and its explicit source-constraint correction.

## Persistent padding and the remaining field difference

The companion [child-padding selected range](su4-child-padding-selected-range.md) treats a different operator: the exact complete modified-child product
\(K=h_3+T_y\), with \(h_3=H_3+C_3C_3^*\).
For an already admitted old response \(u_0=G_K^\pm(z)r_0\) and an original child-only padding \(p\), its unsplit correction is

\[
\ell_p=(1-p)u_0,\qquad
q_p=(1-p)r_0-[K,p]u_0,\qquad
G_K(z)q_p=\ell_p
\tag{22}
\]

on the nonreal domain, with the same selected side inherited at the boundary. No positive outer weight is assigned to the two terms of \(q_p\) separately. On actual positive hybrid data the propagated current instead has the admitted identity
\(G_K^\pm[K,p]G_K^\pm=pG_K^\pm-G_K^\pm p\).
This inverse is the modified-child product inverse, neither the local two-slot inverse nor the unknown global \(H_4\) inverse.

For every original sibling \(p_j\), the corrected old/global difference is exactly

\[
\delta_j-\ell_{p_j}=p_j\Delta_N,
\qquad
\Delta_N=u_0-\pi_N\alpha_c,
\qquad \delta_j=u_0-p_j\pi_N\alpha_c.
\tag{23}
\]

The full coherent child lift retains this \(\Delta_N\), the whole penalty and its Gram. Its unpadded equation is still

\[
\begin{aligned}
(K_c-z)\Delta_N=e_N,\qquad
e_N={}&r_0-\pi_N\mathbf g_c-\pi_N\mathbf r_c
+\pi_N(\mathbf E\alpha)_c-[K_c,\pi_N]\alpha_c.
\end{aligned}
\tag{24}
\]

The padding is thus carried by a specified selected principal field difference, rather than an unspecified compact source. Independent old sibling responses retain their separate incidence
\(p_ip_jG_K^\pm(r_{0,i}-r_{0,j})\)
when those original sources lie in the common admitted range. Global \(r_s\) alone does not control that term.

The new positive placement (17) handles the homogeneous-neck kinetic incidence of the actual global fast completion, with the retained residual companion (21). The preceding batch handles the original homogeneous-neck penalty current. The selected correction (22)–(23) handles the artificial child-padding source without deleting the old/global difference. The coherent retained kinetic coupling, original gate companions, remaining terms of (24), independent old-source incidence and selection of \(\Delta_N\) still require their stated global placements. Whole \(\Phi=-\Omega f\) convergence and its optical zero are not inferred from these individual advances. Every unpenalized fine ground and continuous branch, original point branch, source Gram and both residual legs remain present.
