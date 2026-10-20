# Binary global diagonal transfer

Date: 2026-10-20. Status: a new exact spectral synthesis transfers the unchanged finite-time observation to a genuine global channel diagonal of a locally stationary cap source. It uses the same squeezed and longitudinal Hermite preparation. The stationary source and the global detector are different legs of the pairing; the source is not asserted to be a global homogeneous spectral column. The resulting cap diagonal is nonzero with a quantitative lower bound. Its identification with the original incoming coefficient map remains incomplete because the complementary incoming pair and the other cap terms remain. The unit [ENTRY](../ENTRY.md) and [input authority](../input/README.md) were read in full. The forum is closed and no partner unit is used.

The inputs are the actual finite-time construction in [binary local energy synthesis](binary-local-energy-synthesis.md), the complete prepared detector comparison in [terminal channel completion](binary-terminal-channel-completion.md), and the analytic local inverse from [stationary comparison energy derivative](stationary-comparison-energy-derivative.md#local-inverse-and-trace-loss). The point of the construction is to estimate the energy-dependent **source difference before taking its physical spectral diagonal**. No all-time local smoothing bound or limiting absorption estimate is required.

## Same preparation

Use $H=\mathbb H_h$, its exact reducing binary channel $W$, and the original normalized contact source $s_h$ and regular detector $d_h^{\rm reg}$. Keep the original final time $t_f$, including its permitted $h$ dependence, and the original complete outgoing coefficient $a_h$. Thus

$$
\begin{aligned}
M_h
&=\langle d_h^{\rm reg},e^{-it_fH/h}s_h\rangle
=c_hh^{25/6}+O(h^{67/16}),\qquad |c_h|\ge c>0,\\
\xi_h&=Wa_h/\|a_h\|,\qquad
\|\xi_h-d_h^{\rm reg}\|\le Ch^5,\qquad
\|a_h\|=1+O(h).
\end{aligned}
\tag{1}
$$

All four retained coefficient histories stay in $a_h$. In particular, $a_h$ is not reset to the initial captured coefficient. Put

$$
u_h(t)=e^{-itH/h}s_h,\qquad
D_h=e^{it_fH/h}\xi_h,\qquad
v_h^{\rm ch}(t)=e^{-itH/h}D_h.
\tag{2}
$$

Then $\|D_h\|=1$, $D_h\in\operatorname{Ran}P_{\rm ch}$, and $v_h^{\rm ch}$ differs from the actual backward detector evolution by $O(h^5)$ uniformly for every real time. Only the already controlled finite interval is used for the current calculation below. The original $t_f$ consists of the shrinking contact time and a fixed subsequent flight, so $|t_f|\le C$; all temporal cutoffs below have support inside one fixed bounded interval uniformly in $h$.

Choose the same finite regular section tube, buffered domain, temporal cutoff $\eta$, and symmetric localized cap current $\mathcal J_{\rm cap}$ as in the local synthesis. Its convention is the localized increasing current $(i/h)[H,\chi]$, including its density and physical conormal terms. The localization has compact support inside the region where the local inverse will produce an exact field. On that support,

$$
\|\mathcal J_{\rm cap}z\|_{\mathscr H}
+\|\mathcal J_{\rm cap}^*z\|_{\mathscr H}
\le C\|z\|_{H_h^2}.
\tag{3}
$$

The omitted lateral, chart and fast pairings are the same $O(h^5)$ pairings for these particular finite-time packets that were retained in the local synthesis. They are not assumed small for an arbitrary global stationary field.

That construction gives the finite-time identity

$$
\int_{\mathbb R}\eta(t)
\langle v_h^{\rm ch}(t),\mathcal J_{\rm cap}u_h(t)\rangle\,dt
=M_h+O(h^5).
\tag{4}
$$

The published local identity has $\eta^2$. Replacing $\eta^2$ by $\eta$ changes it only on the temporal transition regions, where the actual graph-localized packets are $O(h^5)$. Replacing the regular detector by $\xi_h$ costs another $O(h^5)$ by (1), (3), and the finite-time graph bound. No assertion about the detector's late return is needed for (4).

Use a real smooth scalar cutoff $\vartheta(E)$ supported in the fixed buffered energy interval of the local synthesis and equal to one on the physical preparation band. The recorded energy tails give

$$
\|[1-\vartheta(H)]D_h\|\le Ch^5.
\tag{5}
$$

Here an $O(h^6)$ tail for the regular preparation and its $O(h^5)$ channel comparison suffice. Thus inserting $\vartheta(H)$ on the detector side of (4) changes the current by $O(h^5)$.

## Hilbert-valued diagonal

There is a useful diagonal estimate for an arbitrary self-adjoint $H$, including its point and singular spectrum. For a compactly supported Hilbert-valued family $p(E)$ with

$$
\|p\|_{\mathcal X_h}
:=\|p\|_{L^2_E\mathscr H}
+\|h\partial_Ep\|_{L^2_E\mathscr H}<\infty,
\tag{6}
$$

define its inverse semiclassical Fourier transform

$$
\check p_h(t)
=(2\pi h)^{-1/2}\int e^{-itE/h}p(E)\,dE.
\tag{7}
$$

Plancherel and Cauchy--Schwarz with the integrable weight $(1+t^2)^{-1}$ give

$$
\|\check p_h\|_{L^1_t\mathscr H}
\le C\bigl(\|p\|_{L^2_E\mathscr H}
+\|h\partial_Ep\|_{L^2_E\mathscr H}\bigr).
\tag{8}
$$

Consequently the Bochner integral

$$
\boxed{
\mathcal S_h[p]
=(2\pi h)^{-1/2}\int e^{itH/h}\check p_h(t)\,dt,
\qquad
\|\mathcal S_h[p]\|\le Ch^{-1/2}\|p\|_{\mathcal X_h}
}
\tag{9}
$$

is well defined. On smooth finite sums $p(E)=\sum_j f_j(E)p_j$, the spectral theorem gives

$$
\mathcal S_h[p]=\sum_j f_j(H)p_j
=\int dP_H(E)\,p(E).
\tag{10}
$$

Equation (9) defines the last expression on the completion in (6); it is an ordered integral. The source parameter is evaluated on the physical spectrum only after applying the physical spectral transform. It is not an ordinary integral of a pointwise operator-valued density.

Let $\mathscr F_{\rm ch}$ be the exact binary channel transform, with Lebesgue energy measure and all child labels and multiplicities retained. The canonical channel diagonal is

$$
\mathfrak d_{\rm ch}[p]
:=\mathscr F_{\rm ch}\mathcal S_h[p]\in L^2(dE;\mathcal K_E).
\tag{11}
$$

For smooth finite sums, this is exactly

$$
\mathfrak d_{\rm ch}[p](E)
=\bigl[\mathscr F_{\rm ch}p(e)\bigr](E)\big|_{e=E}.
\tag{12}
$$

Density extends (12) in the norm determined by (9). This supplies a rigorous diagonal for the actual source class in (6), with no claim that arbitrary $L^2(E;\mathscr H)$ families have a bounded diagonal. It also avoids a source-rank or Hilbert--Schmidt factor.

The estimate retains atoms. Their contribution to (10) is

$$
\sum_{\lambda\in\sigma_p(H)}P_\lambda p(\lambda).
\tag{13}
$$

It disappears from (11) because the constructed binary channel is reducing and absolutely continuous. No individual cap atom has been set to zero.

## Smooth local correction

The finite-time Fourier field and its complete residual are

$$
\begin{aligned}
U_{0,h}(E)&=(2\pi h)^{-1/2}
\int e^{itE/h}\eta(t)u_h(t)\,dt,\\
r_h(E)&=(H-E)U_{0,h}(E)
=-ih\,\mathcal F_h(\eta'u_h)(E).
\end{aligned}
\tag{14}
$$

Let $\zeta_1$ be the same spatial buffer cutoff as before. The finite-source endcap estimate in the local synthesis implies the additional energy graph

$$
\|\zeta_1r_h\|_{L^2_E\mathscr H}
+\|h\partial_E(\zeta_1r_h)\|_{L^2_E\mathscr H}
\le Ch^6.
\tag{15}
$$

Indeed $h\partial_E$ inserts $it$ into the compact-time transform; its time support is fixed and the original graph estimate is unchanged. This differentiation does not act on a physical spectral transform, a wave operator, or the outgoing coefficient.

The merely measurable local inverse in the previous synthesis can be selected smoothly without worsening its bounds. At each center $E_j$, the buffered construction gives a local right inverse $K_j=O(h^{-1}):L^2\to H_h^2$. On $|E-E_j|\le ch$ its actual Neumann continuation is

$$
K_j(E)=K_j[I-(E-E_j)K_j]^{-1},
\qquad
K_j'(E)=K_j(E)^2.
\tag{16}
$$

The buffer restriction and extension are the ones in the cited local inverse construction. A smooth energy partition of unity with support width $O(h)$ and uniformly bounded overlap gives

$$
\mathcal R_h(E)=\sum_j\beta_j(E)K_j(E),\qquad
(H-E)\mathcal R_h(E)g=g
\quad\hbox{on the common smaller tube},
\tag{17}
$$

with

$$
\|\mathcal R_h(E)\|_{L^2\to H_h^2}\le Ch^{-1},
\qquad
\|\partial_E\mathcal R_h(E)\|_{L^2\to H_h^2}\le Ch^{-2}.
\tag{18}
$$

There are $O(h^{-1})$ charts on a fixed interval, but no sum of that many norms occurs: their overlap is uniformly bounded. The derivative of the partition is included in (18). A further fixed cutoff makes the selected family smoothly supported in the energy interval.

Set

$$
w_h(E)=\mathcal R_h(E)\zeta_1r_h(E),\qquad
U_h(E)=U_{0,h}(E)-w_h(E).
\tag{19}
$$

On the smaller tube, $(H-E)U_h(E)=0$. Equations (15)--(18) prove

$$
\boxed{
\|w_h\|_{L^2_EH_h^2}
+\|h\partial_Ew_h\|_{L^2_EH_h^2}\le Ch^5.
}
\tag{20}
$$

This is a selected exact local family made from the unchanged original packet. Its squeezed transverse labels, radial Hermite energy profile, original filtered jets and all virtual components are retained. It has not been right-normalized by a separately chosen real-energy matrix.

Applying (9) to the actual bulk current difference gives

$$
\boxed{
\|\mathcal S_h[\vartheta\mathcal J_{\rm cap}w_h]\|
\le Ch^{9/2}.
}
\tag{21}
$$

The source estimate (20) is stronger for this purpose than a mere $L^2_E$ boundary estimate. A generic complete-trace inequality and an uncontrolled stationary detector trace are not used.

## Global detector pairing

For the uncorrected field (14), (9) is an exact finite-time formula:

$$
\mathcal S_h[\mathcal J_{\rm cap}U_{0,h}]
=(2\pi h)^{-1/2}
\int \eta(t)e^{itH/h}\mathcal J_{\rm cap}e^{-itH/h}s_h\,dt.
\tag{22}
$$

Scalar energy cutoffs commute through the ordered spectral integral. Combining (4), (5), and (22) gives

$$
\sqrt{2\pi h}\,
\langle D_h,\mathcal S_h[\vartheta\mathcal J_{\rm cap}U_{0,h}]\rangle
=M_h+O(h^5).
\tag{23}
$$

The exact locally homogeneous field in (19) therefore obeys

$$
\boxed{
\begin{aligned}
\mathcal I_h
&:=\sqrt{2\pi h}\,
\langle D_h,\mathcal S_h[\vartheta\mathcal J_{\rm cap}U_h]\rangle\\
&=c_hh^{25/6}+O(h^{67/16})+O(h^5).
\end{aligned}
}
\tag{24}
$$

The correction (21) is multiplied by $\sqrt{2\pi h}$, so its contribution to this unit-current convention is $O(h^5)$. This factor is essential.

Write

$$
\alpha_h(E)
=\bigl[\mathscr F_{\rm ch}D_h\bigr](E)
=e^{it_fE/h}\frac{[\mathscr U_Ka_h](E)}{\|a_h\|},
\qquad \|\alpha_h\|_{L^2_E}=1.
\tag{25}
$$

Then (24) is equivalently the genuine global channel diagonal

$$
\boxed{
\mathcal I_h
=\sqrt{2\pi h}
\int
\left\langle
\alpha_h(E),
\bigl[\mathscr F_{\rm ch}
(\vartheta(e)\mathcal J_{\rm cap}U_h(e))\bigr](E)
\big|_{e=E}
\right\rangle\,dE.
}
\tag{26}
$$

The diagonal in (26) is the $L^2$ diagonal (11), not a finite-width spectral convolution. Only the detector leg uses the true global spectral transform. The source leg is the derived local stationary family with its complete energy envelope.

To express the decreasing outgoing cap convention, define its actual localized source component by

$$
q_{+,h}(E)=ih\,\vartheta(E)\mathcal J_{\rm cap}U_h(E).
\tag{27}
$$

Since $\mathcal J_{\rm cap}$ was localized from an increasing escape current, (27) has the sign of the decreasing cap $-[H,\chi]U_h$. Any side terms introduced by its localization belong to the complementary cap decomposition below. No value-only or scalar free source replaces (27).

Let

$$
\beta_h=\mathfrak d_{\rm ch}[q_{+,h}].
\tag{28}
$$

The normalization in (24)--(28) gives

$$
\boxed{
\begin{aligned}
\int\langle\alpha_h(E),\beta_h(E)\rangle\,dE
&=i\sqrt{\frac h{2\pi}}\,
\left[c_hh^{25/6}+O(h^{67/16})+O(h^5)\right],\\
\|\beta_h\|_{L^2_E}
&\ge c' h^{14/3}
\quad\hbox{for sufficiently small }h.
\end{aligned}
}
\tag{29}
$$

Thus the squared channel cap mass is at least $c'^2h^{28/3}$. This is a new lower bound for the actual energy-profiled stationary cap derived from the squeezed source. It is not a lower bound at a prescribed energy, or an assertion that $\beta_h$ equals a scalar multiple of $\alpha_h$ as a vector-valued function.

Different smooth local inverses satisfying (18) change $w_h$ by $O(h^5)$ in the graph (20). Their cap diagonals therefore differ by $O(h^{11/2})$ in $L^2_E$, and their normalized pairing (24) differs by $O(h^5)$. The leading nonzero result is independent of this permitted choice. Replacing the squeezed preparation by the old fixed-lobe family is not such a choice.

## Complete cut and temporal endpoint

The endcap residual in (14) has been used, not removed. Its smallness is local to the selected tube. It is generally only $O(h)$ in the global physical space, and applying a global resolvent to that whole residual has a different result.

Indeed, at fixed real $E$, write $R_\varepsilon^\pm(E)=(H-E\mp i\varepsilon)^{-1}$. For the full finite-time residual $r_h=(H-E)U_{0,h}$, the exact identity is

$$
U_{0,h}-R_\varepsilon^\pm(E)r_h
=\mp i\varepsilon R_\varepsilon^\pm(E)U_{0,h}
\longrightarrow P_EU_{0,h}
\quad\hbox{strongly as }\varepsilon\downarrow0.
\tag{30}
$$

Its binary channel projection is zero. Thus globally correcting both temporal endcaps of a compact-time Fourier field does not produce its nonzero absolutely continuous spectral fiber. Equation (26) avoids that obstruction by keeping the global detector exact and correcting the source only where the cap is measured.

Likewise, extend the exact local source with an actual compact spatial cutoff $\zeta$ inside its homogeneous section tube. Retain every term:

$$
q_{{\rm all},h}(E)
=(H-E)(\vartheta(E)\zeta U_h(E))
=q_{+,h}+q_{-,h}+q_{{\rm lat},h}
+q_{{\rm fast},h}+q_{{\rm int},h}.
\tag{31}
$$

The decomposition can use the symmetric localized component (27); its difference from a particular collar commutator is assigned to the stated complementary terms. The incoming cap here is the other face of this tube; it is not thereby identified with the original contact source section. All source terms are kept with their actual signs and physical graphs. In the same diagonal sense,

$$
\mathcal S_h[q_{{\rm all},h}]=0,\qquad
\mathfrak d_{\rm ch}[q_{+,h}]
=-\mathfrak d_{\rm ch}
[q_{-,h}+q_{{\rm lat},h}+q_{{\rm fast},h}+q_{{\rm int},h}].
\tag{32}
$$

For smooth finite source expansions this is the spectral identity $P_H(dE)(H-E)=0$; the graph version follows by the same diagonal completion. It includes the exact atom identity $P_\lambda q_{{\rm all},h}(\lambda)=0$. Equation (29) therefore proves that the complementary diagonal cancels a nonzero cap diagonal. It does not give nonzero radiation for the complete compact source.

## Original incoming row

The remaining distinction can now be stated after a genuine same-preparation cap diagonal has been constructed. To apply the original incoming coefficient, one must continue the same prepared stationary family to that section while retaining its entire connected-corridor source decomposition. The following algebra describes that additional step; an equality between the original incoming current and (24) is not asserted from the section-tube construction alone. Let $S(E)$ be a reference complete incoming source frame whose phase domain contains the actual squeezed family, and keep its entire Gram and extractor:

$$
G_2(E)=S(E)^*J_-S(E),\qquad
\Gamma(E)=G_2(E)^{-1}S(E)^*J_-.
\tag{33}
$$

The old fixed-lobe source space cannot simply be declared to contain this family. On a compatible frame, define without resetting any coefficient

$$
f_h(E)=\Gamma(E)\mathcal C_-U_h(E),\qquad
e_h(E)=[I-S(E)\Gamma(E)]\mathcal C_-U_h(E).
\tag{34}
$$

For the true global channel column, put $T(E)=\mathcal C_-\Psi_{\rm ch}(E)$ and $A_{\rm orig}(E)=\Gamma(E)T(E)$. Wherever the pairings are realized, or after their complete source regularization, the exact decomposition is

$$
\begin{aligned}
\langle T(E)\alpha_h(E),J_-\mathcal C_-U_h(E)\rangle
={}&\langle A_{\rm orig}(E)\alpha_h(E),G_2(E)f_h(E)\rangle\\
&+\langle Q_{\rm ref}(E)T(E)\alpha_h(E),J_-e_h(E)\rangle,
\qquad Q_{\rm ref}=I-S\Gamma.
\end{aligned}
\tag{35}
$$

In particular, a nonzero complete-pair observation does not by itself isolate the first term. Once formed on one common continued corridor, the cap source, complementary sources and complementary incoming pair obey the algebra of the [original cap optical identity](stationary-original-cap-optical-identity.md). That algebra does not identify its previously fixed cap with the new source (27). For the derived preparation here, (29) supplies a nonzero cap coefficient. A lower bound for its mixed incoming map still requires the corresponding signed interference estimate, or an independent estimate of the full complementary incoming term after transferring to the incoming section.

The same diagonal lemma gives an explicit sufficient error scale. With the accepted complete energy-filtered trace $T_h=\mathcal C_-\phi(H)$, $\|T_h\|\le Ch^{-1/2}$, apply (9) to $T_h^*J_-e_h(E)$. On an energy window where $\phi=1$ this gives

$$
\sqrt{2\pi h}
\left|\int
\langle T(E)\alpha_h(E),J_-e_h(E)\rangle\,dE\right|
\le Ch^{-1/2}
\left(\|e_h\|_{L^2_E}
+\|h\partial_Ee_h\|_{L^2_E}\right).
\tag{36}
$$

The interpretation is again a bounded ordered spectral source integral. Hence a graph bound $o(h^{14/3})$ on this particular complementary pair would make its contribution $o(h^{25/6})$. A generic $O(h^{9/2})$ two-row error with the same energy derivative yields only $O(h^4)$ by (36), which is too large. A stronger estimate on the actual paired geometry, or a bulk lifting that retains the $O(h^5)$ source factor as in (20), can replace this sufficient norm condition.

There is an elementary obstruction to deriving that last coefficient conclusion from the current size and an $O(h^3)$ source-pair discrepancy alone. Consider the free full-line two-component operator $H=-h^2\partial_x^2/2$ with $W=I$ on a positive-momentum band. Let a normalized packet $f_h$ cross a section once, let $\delta_h=h^{25/6}$, and choose

$$
s_h^{\rm ex}
=\sqrt{1-\delta_h^2}\,e_1f_h+\delta_h e_2f_h,
\qquad
d_h^{\rm ex}=e_2e^{-it_fH/h}f_h.
\tag{37}
$$

Its complete finite-passage current is $\delta_h+O(h^\infty)$, while the detector is already an exact channel vector. On a strictly open fiber $k=\sqrt{2E}$ use the full positive-current reference pair

$$
S(E)c=\binom{k^{-1/2}e_1c}{k^{1/2}e_1c},
\qquad
J=\frac12\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad
G_2=1,\qquad\Gamma=S^*J.
\tag{38}
$$

This extractor uses both energy-dependent physical rows, but it annihilates the entire $e_2$ detector channel. Therefore $A_{\rm orig}(E)\alpha_h(E)=0$ identically. The source's complementary component has size $\delta_h=O(h^3)$, and it carries the whole nonzero observation. This is a counterexample to that general inference, not a proposed model of the BFSS coefficient. It identifies why a bound or phase estimate on the actual mixed complementary pairing is still required.

The actual new result is (24)--(29): an exact, quantitatively nonzero global spectral diagonal for a stationary cap obtained from the same squeezed/Hermite packet, with all spectral normalizations fixed. It closes the obstruction caused solely by having only a measurable local correction and by pairing two merely local stationary fields. It does not prove that the original incoming row sees this cap, identify the earlier fixed-lobe stationary normalization with the actual preparation, provide core matching, or decide the higher-rank positive point spectrum.

No numerical calculation or unchanged certificate was run. The new estimates are the smooth local energy selection (18)--(20), the Hilbert-valued physical diagonal bound (9), and their same-preparation application (24)--(29).
