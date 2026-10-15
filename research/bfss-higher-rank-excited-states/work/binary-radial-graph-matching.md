# Binary radial graph matching

Date: 2026-10-16. Batch: 049. Status: an exact extension of the radial energy cancellation to the actual nonlocal exterior form and to separate input and output energies, followed by the complete matching term in the binary coefficient. This isolates a term not controlled by the accepted exterior and captured-source estimates. It does not prove the requested wave-operator graph bound or a polynomial loss for that bound. The unit [ENTRY](../ENTRY.md) was reread in full.

## Actual graph target

Keep the same preparation, exact child operator $K_h=A_h+p_y^2/2$, four retained histories, and completed physical defect $\mathcal F_h^\sharp(t)$ from [terminal channel completion](binary-terminal-channel-completion.md). In particular,

$$
\|\mathcal F_h^\sharp(t)\|\le Ch^6R_t^{-3},
\qquad R_t=1+t.
\tag{1}
$$

Let $\Pi_{\rm out}$ be a fixed smooth channel cutoff supported away from zero outer momentum. The unresolved estimate is

$$
\int_0^\infty
\|T_K\Pi_{\rm out}W_h^*\mathcal F_h^\sharp(t)\|\,dt
\le Ch^6.
\tag{2}
$$

The exact normalization and domain convention are those of [the time-graph calculation](binary-on-shell-tail-derivative.md#cook-graph-bridge). In a strict open spectral rectangle, $T_K=ih\partial_E$ after the $k^{7/2}$ radial spectral normalization. This section concerns the full physical defect in (1), including its high-output and collar terms.

For an operator between two such comparison rectangles, write its distributional spectral kernel as $B(E,E')$. On smooth compactly supported input coefficients,

$$
\begin{aligned}
T_K Bf
&=B T_Kf+[T_K,B]f,\\
([T_K,B]f)(E)
&=ih\int(\partial_E+\partial_{E'})B(E,E')f(E')\,dE'.
\end{aligned}
\tag{3}
$$

The second identity is input integration by parts. Thus a common-energy derivative can control the mixed graph commutator without setting $E=E'$. The input graph term in the first line must remain. Smooth endpoint filters and their derivatives are included; the exact child label is held fixed on each free spectral leg.

## Actual exterior equation

The available stationary reduction is the full physical [exterior Feshbach construction](global-exterior-feshbach.md), not a local radial multiplication potential. With a complete buffered child window, it has

$$
F_E=K_\Lambda-E+V_E,
\qquad
\mathscr R_e^+(E)
=\mathcal T_EG_E^+\mathcal T_E^*
+R_Q(E)Q,
\tag{4}
$$

where $R_Q(E)$ is the genuinely gapped complementary inverse,
$\mathcal T_E=\mathcal I-R_Q(E)b$, and

$$
G_E^+=(I+G_{0,E}^+V_E)^{-1}G_{0,E}^+.
\tag{5}
$$

All open, threshold and retained closed channels occur in $G_{0,E}^+$. Its complete conormal is used at the inner interface. The interaction $V_E$ is generally nonlocal and energy dependent. The additional smooth-energy reduction and its four-weight bounds are given in [growing energy smooth elimination](growing-energy-smooth-elimination.md); its exact source is transformed together with the operator.

Consequently a proof cannot substitute the moving source map $r_i(t)$ for a local coefficient $V(E,r)$, or suppress the second term of (4). On a strict observed open leg, the exact free radial solutions are finite Riccati–Hankel expressions
$e^{\pm ikr/h}$ times their known radial polynomials. Their radial half-densities, unit-current factors, centrifugal polynomials, and derivatives can be included in the left and right kernel amplitudes below. The other retained channels remain in (4)--(5); no inverse open root is used on a threshold or closed intermediate channel.

## Nonlocal two-energy identity

Let

$$
D_L(E)=\operatorname{diag}(k_L(E),-k_L(E)),\qquad
D_R(E')=\operatorname{diag}(k_R(E'),-k_R(E')),
\tag{6}
$$

on fixed strict open rectangles, with
$D_L'=D_L^{-1}$, $D_R'=D_R^{-1}$ and both inverse norms bounded. Both Cauchy signs are retained. Put

$$
\begin{aligned}
U_L(r)&=e^{-irD_L/h},&
U_R(s)&=e^{-isD_R/h},\\
\mathcal W(E,E';r,s)
&=D_L^{-1}\mathcal V(E,E';r,s)D_R^{-1},&
\partial_\Sigma&=\partial_E+\partial_{E'}.
\end{aligned}
\tag{7}
$$

Here $\mathcal V$ can be the actual reduced kernel, including its distinct transformed source legs and the exact free normalization factors just described. No restriction to a diagonal energy kernel is made. The identity is

$$
\boxed{
\begin{aligned}
\partial_\Sigma(U_L\mathcal VU_R^*)
={}&U_L\left[
\partial_\Sigma\mathcal V
+r\partial_s\mathcal W+s\partial_r\mathcal W
\right]U_R^*\\
&-(s\partial_r+r\partial_s)
(U_L\mathcal WU_R^*).
\end{aligned}}
\tag{8}
$$

Indeed, the phase derivative on the left is

$$
-\frac ihU_L
\left(rD_L^{-1}\mathcal V-s\mathcal V D_R^{-1}\right)U_R^*.
\tag{9}
$$

The derivatives of the phases in the last term of (8) give exactly (9), while its amplitude derivatives cancel the preceding two terms. This is algebra in the left and right free spectral fibers. There is no division by a child-level difference, a root difference, or $E-E'$.

For a regular kernel whose far endpoints vanish, integration over $r,s>R$ gives

$$
\begin{aligned}
\partial_\Sigma\!\left[
\frac1h\int_R^\infty\!\!\int_R^\infty
U_L\mathcal VU_R^*\,dr\,ds\right]
={}&\frac1h\int_R^\infty\!\!\int_R^\infty
U_L\left[\partial_\Sigma\mathcal V+
r\partial_s\mathcal W+s\partial_r\mathcal W\right]U_R^*\,dr\,ds\\
&+\frac1h\int_R^\infty
s\,U_L(R)\mathcal W(R,s)U_R(s)^*\,ds\\
&+\frac1h\int_R^\infty
r\,U_L(r)\mathcal W(r,R)U_R(R)^*\,dr.
\end{aligned}
\tag{10}
$$

The two inner terms are mandatory. The vector field $(s,r)$ has zero divergence in $(r,s)$; its lower-boundary orientations give their positive signs.

For the actual form kernel, (8) is first used distributionally with smooth inner cutoffs. If $\chi=\chi_R$ is independent of both energies, apply it to
$\mathcal V^\chi(r,s)=\chi(r)\mathcal V(r,s)\chi(s)$. The collar contribution in place of the last two lines of (10) is exactly

$$
\frac1h\int\!\!\int U_L
\left[s\chi'(r)\chi(s)+r\chi(r)\chi'(s)\right]
\mathcal W(r,s)U_R^*\,dr\,ds.
\tag{11}
$$

This formulation does not assign an undefined boundary value to a distributional kernel. When the physical inner cutoff is removed, its value and conormal data must be restored by the full physical Green form in (4). Interactions across the cutoff are part of that restoration.

The local specialization is a useful check, not an assumption about (4). If
$\mathcal V(r,s)=V(r)\delta(r-s)$, then

$$
(r\partial_s+s\partial_r)
\bigl(W(r)\delta(r-s)\bigr)
=\partial_r(rW(r))\,\delta(r-s).
\tag{12}
$$

Thus (8)--(11) reduce to the single-variable identity in [the on-shell tail note](binary-on-shell-tail-derivative.md#tail-identity), including its inner boundary term.

## Complete exterior response

The actual repeated exterior interactions need not be replaced by a local first-order equation. They are already summed in (5). On the weighted spaces of the accepted exterior derivative theorem, the exact differentiated inverse is

$$
\boxed{
\begin{aligned}
(G_E^+)'
={}&(I+G_{0,E}^+V_E)^{-1}
(G_{0,E}^+)'
(I+V_EG_{0,E}^+)^{-1}\\
&-G_E^+V_E'G_E^+.
\end{aligned}}
\tag{13}
$$

The [free radial derivative](uniform-free-radial-derivative.md) and the actual four-weight interaction give meaning to (13), including all intermediate thresholds and closed channels. A source with an independent input energy satisfies

$$
\partial_\Sigma\bigl(G_E^+S(E,E')\bigr)
=(G_E^+)'S+G_E^+\partial_\Sigma S.
\tag{14}
$$

Both derivatives of $S$ are retained. In the full physical expression (4), one must also differentiate $R_Q$, both reconstruction factors, the normal form, and the source filters. Their actual product budgets are recorded in [growing energy exterior height](growing-energy-exterior-height.md). This supplies an exterior calculation with a known polynomial parameter budget; it does not yet give (2), because the full wave operator is not the exterior Dirichlet inverse.

## Complete coefficient

The difference is explicit in [stationary global transmission](stationary-contact-global-transmission.md#forced-matching). At a regular global matching energy, let $\widehat M_E$ be the augmented physical value/conormal matching operator. Use its actual high-block inverse $D_E^{-1}$, finite lift $\mathcal L_E$, finite matrix
$M_E=A_E-iT_E^*T_E$, and source row $\eta_f$. Then

$$
\begin{aligned}
q_f&=D_E^{-1}Q\eta_f,&
e_f&=\mathcal E_E\eta_f,\\
\operatorname{Rad}_E f
&=\mathscr A_e(E)f_e+R_Eq_f+T_EM_E^{-1}e_f.
\end{aligned}
\tag{15}
$$

Here $\operatorname{Rad}_E f$ means the optical radiation of the outgoing resolvent applied to $f$. The term $R_Eq_f$ and all pole coordinates remain. On a fixed chart through an interior Dirichlet pole, the finite pole block is $H_Z-E$; it is not differentiated as a constant zero block.

With the outgoing free-channel phase chosen consistently with $W_h$, the spectral coefficient of $W_h^*f$ is the selected optical radiation in (15), times the fixed normalization $1/\sqrt{\pi}$ and a fixed phase. Equivalently, for a unit-current radial amplitude $a$, it is $\sqrt{h/(2\pi)}\,a$ up to that phase. This follows from the optical factor $h\|a\|^2/2$ and Stone's density $1/\pi$; it preserves the $h$ normalization used in the local Cauchy comparison.

The identification with the already constructed wave operator can also be made directly, without assuming global asymptotic completeness. Abel averaging its defining limit gives, weakly against compact smooth comparison spectral tests,

$$
(\mathcal F_KW_h^*f)(E)
=-i\lim_{\epsilon\downarrow0}\epsilon
\left(\mathcal F_KJ_{\rm bin}^*
(\mathbb H_h-E-i\epsilon)^{-1}f\right)(E).
\tag{15a}
$$

Indeed $\frac{\epsilon}{h}\int_0^\infty
e^{-\epsilon t/h}e^{it(E-\mathbb H_h)/h}\,dt
=-i\epsilon(\mathbb H_h-E-i\epsilon)^{-1}$.
On a regular energy interval the exact exterior outgoing expansion evaluates (15a): its outgoing free leg gives the stated coefficient, while compact and decreasing exterior terms vanish in this Abel extraction. The finite free radial polynomial and current normalization fix the phase. This is a fixed-$h$ coefficient identity; it gives no uniform estimate after differentiating in $E$.

For the actual source kernel $\mathcal F_h^\sharp(t;E')$, the mixed derivative of its last term in (15) is therefore

$$
\boxed{
\begin{aligned}
\partial_\Sigma(T_EM_E^{-1}e_f(E,E'))
={}&T_E'M_E^{-1}e_f
-T_EM_E^{-1}M_E'M_E^{-1}e_f\\
&+T_EM_E^{-1}\partial_\Sigma e_f.
\end{aligned}}
\tag{16}
$$

This is the boundary response left by (10)--(11). It is an actual BFSS matching term, not an extra radial error chosen independently of the source. Formula (16) keeps the input-energy dependence of the source row. The exterior estimates in (13)--(14) control specified factors entering that row, but do not bound the entire expression.

At a real global matching zero, one uses the complete regular spectral coefficient rather than an inverse on its kernel. The optical identity gives $T_E\ker M_E=0$, and $W_h^*$ removes the point-spectrum component. This can cancel genuine eigenpole residues. It does not give a quantitative derivative bound for the remaining coefficient near all matching energies. No assertion that a particular BFSS resonance occurs is needed for this distinction.

## Actual defect identity

There is an exact check that the finite source construction has not already removed (16). Set

$$
B_i(t)=\Pi_{\rm out}W_h^*J_i(t),\qquad
A_i(t)=\Pi_{\rm out}W_h^*\mathcal E_i(t),
\tag{17}
$$

with the fixed finite input and output plateaux understood. The actual triangular relation and intertwining give

$$
KB_i-B_iK-ih\dot B_i=B_{i+1}r_i+A_i.
\tag{18}
$$

For $\widetilde B_i=e^{itK/h}B_ie^{-itK/h}$, and the same convention on $A_i,r_i$,

$$
\partial_t\widetilde B_i
=\frac ih\left(\widetilde B_{i+1}\widetilde r_i+
\widetilde A_i\right).
\tag{19}
$$

Taking its mixed $T_K$ commutator yields

$$
\partial_t[T_K,\widetilde B_i]
=\frac ih\left(
[T_K,\widetilde B_{i+1}]\widetilde r_i
+\widetilde B_{i+1}[T_K,\widetilde r_i]
+[T_K,\widetilde A_i]\right).
\tag{20}
$$

The accepted bound $[T_K,\widetilde r_i]=O(h^3R_t^{-2})$ controls the second term and the first has the small integrable retained coefficient. The last term is the graph of the actual physical remainder, precisely the quantity still requiring the full transform. Its Hilbert norm bound does not supply its mixed graph bound.

Terminal completion preserves this equation and replaces the last reconstruction defect by

$$
\Pi_{\rm out}W_h^*(F_4-W_h)b_4
=(\Pi_{\rm out}W_h^*F_4-\Pi_{\rm out})b_4.
\tag{21}
$$

Thus it improves the physical time decay as proved in (1), but does not set the transformed remainder in (20) or (21) to zero. Physical localization errors add their own complete transformed rows. They have not been dropped in (15)--(21).

The exact nonlocal cancellation (8), the two-energy graph identity (3), and the exterior inverse derivative (13) resolve the radial and input-energy bookkeeping. They leave the source-specific differentiated matching response (16) in the same actual coefficient. Its required bound has not been obtained. In particular the known polynomial exterior budget cannot be assigned as a polynomial loss for the full $W_h^*$ graph, so no numerical loss exponent or compensating finite reconstruction order follows from this calculation.
