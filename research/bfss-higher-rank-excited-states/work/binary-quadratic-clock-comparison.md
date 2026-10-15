# Binary quadratic clock comparison

Date: 2026-10-16. Batch: 052. Status: a captured quadratic-form comparison for an actual physical clock, including its global energy-compressed commutator and the centered endpoint at infinity. It applies to the unchanged terminal birth and to the retained histories at a common future time. It does not prove the unrestricted terminal wave-operator graph. The unit [ENTRY](../ENTRY.md) was reread in full. Only the new global cutoff and endpoint arguments were checked; no earlier certificate was rerun.

## Result

Keep the physical Hamiltonian $H=\mathbb H_h$, exact comparison $K=A_h+p_y^2/2$, wave operator $W$, maps $F_4,J_i$, and source histories of [terminal channel completion](binary-terminal-channel-completion.md). Put $U(s)=e^{-isK/h}$ and $R_s=1+s$. A captured birth at time $t$ is measured by its existing seed seminorm $\mathfrak n_t$, including the fixed filtered graphs. This seminorm is not replaced by the norm of a possibly cancelling sum.

On the fixed outer-momentum plateau away from zero, use the symmetric channel clock

$$
T_K=\frac12\bigl(y\cdot b(p_y)+b(p_y)\cdot y\bigr),
\qquad b(p)=\frac{p}{|p|^2}.
\tag{1}
$$

Extend $b$ smoothly with compact momentum support outside a slightly larger plateau. On the captured channel, $(i/h)[K,T_K]=I$ and $(T_K-s)U(s-t)=U(s-t)(T_K-t)$. The coarea-normalized radial realization is the $ih\partial_E$ convention of [the time-graph calculation](binary-on-shell-tail-derivative.md#cook-graph-bridge).

There is a time-independent, symmetric physical form $T$, equal to the projected clock below on the future captured boxes, such that

$$
\|\rho^{-1/2}T\rho^{-1/2}\|\le C,
\qquad \rho=\langle x\rangle.
\tag{2}
$$

For every two captured births $f,g$ at the same time $t$,

$$
\boxed{
\left|q_T(Wf,Wg)-\langle f,T_Kg\rangle\right|
\le \frac{Ch^2}{R_t}\,\mathfrak n_t(f)\mathfrak n_t(g).
}
\tag{3}
$$

Here $q_T$ is the continuous form on $D(\rho^{1/2})$ specified by (2). The conclusion does not assert that $Wf\in D(T)$ or that $T_KW^*F_4(t)g$ has a controlled Hilbert norm.

For the same terminal birth $b_4(t)=r_3(t)u_3(t)$, its established seminorm bound gives

$$
\left|q_T(Wb_4,Wb_4)-\langle b_4,T_Kb_4\rangle\right|
\le Ch^{12}R_t^{-5}.
\tag{4}
$$

All four source histories and the original prepared endpoint remain unchanged.

## Projected physical clock

Work first in a static physical binary chart. The laboratory version of the actual block estimates in [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md) and [binary dynamical graph](binary-dynamical-graph.md) is

$$
\overline H=
\begin{pmatrix}K+E&C^*\\ C&D\end{pmatrix},
\qquad D\ge cr,
\qquad N_0=(K+1)\oplus D.
\tag{5}
$$

If a moving boost is used to describe the same chart, $K$ in (5) is $A_h+|p+v|^2/2$ and the momentum in (1) is $p+v$. The complete boost and connection are transformed together. The mixed block is not replaced by its separately boosted kinetic terms.

Let $\mathcal I$ be the actual normalized fast inclusion, $P=\mathcal I\mathcal I^*$, and $Q=1-P$. Work throughout in the fixed parent ordinary reducing sum whose extracted fast-vacuum child sector lies in $\mu_2>2$. This restriction applies to every extracted vector $\mathcal I^*\eta\chi(H)f$ below, not just to the chosen source. In physical coordinates set

$$
T_{\rm loc}=\mathcal I T_K\mathcal I^*+QT_{\rm can}Q,
\qquad
T_{\rm can}=\frac12\bigl(y\cdot b(p_{\rm lab})+b(p_{\rm lab})\cdot y\bigr).
\tag{6}
$$

Thus $[T_{\rm loc},P]=0$ and $T_{\rm loc}\mathcal I=\mathcal I T_K$. The external common-form calculus gives

$$
\frac{i}{h}[\overline H,T_{\rm loc}]-I
=
\begin{pmatrix}
p_{\rm lab}\cdot b(p_{\rm lab})-1+E_T&C_T^*\\
C_T&D_T-I
\end{pmatrix},
\tag{7}
$$

with

$$
\begin{aligned}
\|(K+1)^{-1/2}E_T(K+1)^{-1/2}\|&\le Ch^2r^{-2},\\
\|D^{-1/2}C_T(K+1)^{-1/2}\|&\le Chr^{-1},\\
\|D^{-1/2}(D_T-I)D^{-1/2}\|&\le C.
\end{aligned}
\tag{8}
$$

These are unfiltered common-form bounds. For example, $C_T=(i/h)(CT_K-T_QC)$: its two external terms differentiate a momentum coefficient or apply $r\partial_y$ to that coefficient. The former retains the mixed grade, and the latter retains it because the external derivative gains $r^{-1}$. The same argument applies to $E_T$. The last line retains the metric's mixed fast and internal momenta; it does not assert that $D_T$ is close to $I$ on arbitrary complementary vectors. Since $p\cdot b$ is bounded, (7) is bounded relative to $N_0$ on the whole chart, not just on the captured plateau. The original small $E,C$ bounds also give the uniform local form equivalence $N_0\asymp\overline H+c_*$.

## Global cutoff bound

Choose a fixed, sufficiently distant exterior binary tube and a smooth invariant cutoff $\vartheta$ which is one on all future captured boxes. Its slow transitions have derivatives $O(r^{-1})$. Its normal transition is outside a neighborhood of the complete compact fast-section support, and inside a slightly larger valid binary tube. The normal transition may be placed at a sufficiently small fixed fraction of $r$: only uniform metric comparability is used here. Choose the nested fast cutoffs so that

$$
[\vartheta,P]=0,
\qquad (\nabla_{\rm normal}\vartheta)P=0.
\tag{9}
$$

Define $T=\vartheta T_{\rm loc}\vartheta$, extending its properly supported chart kernel by zero. Sum the finitely many covariant chart and cluster pieces if needed. All cutoffs and the resulting clock are rotation and gauge invariant. The source tubes have fixed margins inside the region where $\vartheta=1$. The estimate $r^{-1}T_{\rm loc}=O(1)$ follows from (6): $\mathcal I,Q$ commute with $r$, while $T_{\rm can}=y\cdot b(p)-(ih/2)\operatorname{div}b(p)$. This proves (2).

Let $\chi$ be any fixed smooth compact laboratory energy cutoff, and put

$$
V_\chi=\chi(H)\left(\frac{i}{h}[H,T]-I\right)\chi(H).
\tag{10}
$$

The following bound is global on the stated physical ordinary sector:

$$
\boxed{\|V_\chi\|\le C_\chi.}
\tag{11}
$$

To prove it, take an invariant buffered tube cutoff $\eta=1$ on the support of $\vartheta$ and its derivatives. For $u=\chi(H)f$, the actual scalar IMS identity gives

$$
q_H[\eta u]
=\operatorname{Re}\langle Hu,\eta^2u\rangle
+\frac{h^2}{2}\|\nabla\eta\,u\|^2,
\qquad
\|N_0^{1/2}\eta\chi(H)f\|\le C_\chi\|f\|.
\tag{12}
$$

Use the closed physical supersymmetric form and scalar multiplier approximation in (12). The second assertion follows from the local form equivalence after adding the harmless norm term. It does not assume that the unfiltered physical kinetic energy is bounded by $H$ globally. Equations (7)--(8) and (12) control the central term $\chi\vartheta(i/h)[H,T_{\rm loc}]\vartheta\chi$.

For the two cutoff terms write $K_\vartheta=(i/h)[H,\vartheta]$. The required current estimate is

$$
\|rK_\vartheta u\|
\le C\|N_0^{1/2}\eta u\|+Ch\|u\|,
\qquad
\|rK_\vartheta\chi(H)\|\le C_\chi.
\tag{13}
$$

On $P$, the normal part is zero by (9). The tangential part uses the actual child coercivity $p_B^2+h^{-2}V_{4,B}\le C(A_h+1)$ on the retained ordinary child sum, together with the outer kinetic graph. The intrinsic contraction is essential. In [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md), equations (1)--(6), the ambient gradient of a slow scalar has transverse-fast component zero and longitudinal-fast component $O(Y/r)\partial_{\rm slow}\vartheta$. Its contraction with the momentum term containing $O(B/r)p_Y$ therefore retains a factor $Y/r$. The actual fast moment $\|Yp_Y\mathcal I\|\le Ch$ and the bound $\|h\partial_{\rm slow}\mathcal I\|\le Ch/r$ control this term. One cannot instead discard the longitudinal metric term. On $Q$, the growing fast gap absorbs the $Cr$ Yukawa bound in the tube, so the raw kinetic form is bounded by $CD$. Together with $r|\nabla\vartheta|\le C$, this proves (13).

The cutoff cross form is consequently bounded by

$$
\left|\left\langle
rK_\vartheta\chi(H)f,
r^{-1}T_{\rm loc}\vartheta\chi(H)g
\right\rangle\right|
\le C_\chi\|f\|\|g\|,
\tag{14}
$$

and the other term is its adjoint. Finite chart overlap, or a dyadic partition with bounded overlap, preserves the bound. Equations (12)--(14) prove (11). In particular the proof never estimates the naive multiplier $h^{-2}r\partial_rV_4$ by itself on a low-energy vector.

## Captured velocity and Gram estimate

Choose nested laboratory cutoffs $\chi_0,\chi_1$, with $\chi_1=1$ on $\operatorname{supp}\chi_0$ and both equal to one on the exact comparison energies under consideration. For $s\ge t$, put

$$
G_sg=\chi_0(H)F_4(s)U(s-t)g,
\qquad
w_sg=WU(s-t)g,
\qquad \delta_sg=w_sg-G_sg.
\tag{15}
$$

Use $V=V_{\chi_1}$. The local Q-row resolvent identity, with the laboratory cutoff below the complementary fast gap, gives

$$
\|D^{1/2}Q\chi_0(\overline H)\|\le Ch/R_s,
\qquad
\|(K+1)^{1/2}P\chi_0(\overline H)\|\le C.
\tag{16}
$$

The actual physical smooth-filter locality carries these estimates to the captured boxes, with remainders $\epsilon_{N,P}=C_{N,P}h^NR_s^{-P}$ of any prescribed finite order. These remainders are retained in (16)--(20) and absorbed only after choosing $N,P$ larger than the displayed finite losses. Insert (16) into (7)--(8). On the captured momentum plateau, $p\cdot b-1=0$. The result is

$$
\begin{aligned}
\|VG_sg\|&\le ChR_s^{-1}\mathfrak n_t(g),\\
|\langle G_sf,VG_sg\rangle|
&\le Ch^2R_s^{-2}\mathfrak n_t(f)\mathfrak n_t(g).
\end{aligned}
\tag{17}
$$

For the first line, the left energy filter maps the common form dual to the physical Hilbert space; a Q input costs $\|D^{1/2}QG_sg\|$. The second line uses the Q leakage on both sides. The cutoff transition of (10) lies outside the captured boxes and contributes only the retained smooth-filter collar remainder.

The endpoint needs more than the coarse Cook norm. On the nested input plateau, the actual filtered inclusion has

$$
\chi_0(H)F_4(s)=\mathcal I L_s+q_s,
\qquad \mathcal I^*q_s=0,
\qquad
\|L_s-I\|\le Ch^2R_s^{-2},
\quad \|D^{1/2}q_s\|\le ChR_s^{-1}.
\tag{18}
$$

In particular $\|q_s\|\le ChR_s^{-3/2}$. The low-compression estimate is a two-insertion statement. In block-resolvent notation,

$$
R_{PP}(z)-R_K(z)
=-R_K(z)E R_{PP}(z)
+R_K(z)C^*R_Q(z)C R_{PP}(z).
\tag{19}
$$

The sign convention is $R_K=(K-z)^{-1}$ and $R_Q=(D-z)^{-1}$. Almost-analytic integration gives one $E$ insertion or two $C$ insertions, both of grade $h^2/R_s^2$. The same argument applied to the square of the moving cutoff proves

$$
F_4(s)^*F_4(s)-I=O(h^2R_s^{-2})
\tag{20}
$$

on that plateau, up to the specified $\epsilon_{N,P}$. Composing with the laboratory filter preserves the two-insertion grade and retains its global/local smooth-filter locality remainder. This uses the complete boost relation and its common plateau, not an identification of the moving and laboratory filters. Fixed physical cut and gluing errors are included at a smaller chosen order.

## Centered endpoint

The actual future Cook estimate and [the fractional physical moment](binary-completed-source-real-boundary.md) imply

$$
\|\delta_sg\|\le ChR_s^{-1}\mathfrak n_t(g),
\qquad
\|\rho^{1/2}\delta_sg\|\le ChR_s^{-1/2}\mathfrak n_t(g).
\tag{21}
$$

The same proof applies uniformly to the fixed captured birth class. Exact intertwining and the nested cutoffs give $\chi_1(H)w_s=w_s$, $\chi_1(H)G_s=G_s$, and $\chi_1(H)\delta_s=\delta_s$. Thus (10) with $\chi_1$ is the actual commutator on every slot of the following expansion. By (11), (17), and $w_s=G_s+\delta_s$,

$$
|\langle w_sf,Vw_sg\rangle|
\le Ch^2R_s^{-2}\mathfrak n_t(f)\mathfrak n_t(g).
\tag{22}
$$

This uses a one-sided local bound for each cross term and the global boundedness of $V$ for the quadratic error. No force operator is applied to the unfiltered Cook error.

For finite $S\ge t$ define

$$
\mathcal B_S(f,g)
=q_T(w_Sf,w_Sg)-S\langle f,g\rangle
-\langle f,(T_K-t)g\rangle.
\tag{23}
$$

The centered local endpoint obeys

$$
\langle G_Sf,(T-S)G_Sg\rangle
-\langle f,(T_K-t)g\rangle\longrightarrow0.
\tag{24}
$$

Indeed, (18) and block diagonality of $T_{\rm loc}$ reduce it to the P compression and the Q quadratic term. Move the centered $T_K-S$ in a P cross term onto the free vector, using $\|(T_K-t)g\|\le CR_t\mathfrak n_t(g)$. The two P cross terms are $O(h^2R_t/R_S^2)$; their quadratic term is $O(h^4/R_S^3)$. The Q term is $O(R_S\|q_S\|^2)=O(h^2/R_S^2)$. The term $-S(G_S^*G_S-I)$ is retained in this centered computation; (20) separately bounds it by $O(h^2/R_S)$, so it is not discarded using the weaker Cook norm.

Moreover $\|(T-S)G_Sg\|\le CR_t\mathfrak n_t(g)$. The two cross terms involving $\delta_S$ are therefore $O(hR_t/R_S)$. By (2) and (21), its quadratic centered term is bounded by

$$
C\|\rho^{1/2}\delta_Sf\|\|\rho^{1/2}\delta_Sg\|
+S\|\delta_Sf\|\|\delta_Sg\|
\le Ch^2R_S^{-1}\mathfrak n_t(f)\mathfrak n_t(g).
\tag{25}
$$

Consequently $\mathcal B_S\to0$. This is the reason a half-position moment suffices for this quadratic endpoint even though the full first position moment is unavailable.

The finite-time Heisenberg identity is

$$
q_T(Wf,Wg)-\langle f,T_Kg\rangle
=\mathcal B_S(f,g)
-\int_t^S\langle w_sf,Vw_sg\rangle\,ds.
\tag{26}
$$

It first follows with bounded spatial regularizations of $T$. The uniform compressed commutator bound, the finite-time energy-filtered position estimate, and (2) justify passage to the form on $D(\rho^{1/2})$. Letting $S\to\infty$ gives the exact identity

$$
\boxed{
q_T(Wf,Wg)-\langle f,T_Kg\rangle
=-\int_t^\infty\langle w_sf,Vw_sg\rangle\,ds.
}
\tag{27}
$$

Equation (22) proves (3).

## Same history and prepared endpoint

For two births at different times, first propagate both freely to one common future time $t$. Their established forward-capture estimates and seed seminorms are uniform there, with the same terminal plateau, so (3) polarizes on those two forward-propagated births. For the actual Volterra representation of $u_i(t)$, retain the history seminorm $h^{-1}\int_0^t\mathfrak n_s(r_{i-1}(s)u_{i-1}(s))\,ds\le Ch^i$; do not replace it by $\|u_i(t)\|$ after cancellations. Its centered retained graph follows from the same source-commutator recurrence. Hence

$$
\left|q_T(Wu_i(t),Wu_j(t))-\langle u_i(t),T_Ku_j(t)\rangle\right|
\le Ch^{i+j+2}R_t^{-1}.
\tag{28}
$$

This is a statement at the common future physical time. It does not assert that $U(-s)b(s)$ is captured at time zero, nor apply (3) to the complete asymptotic coefficient at time zero without another argument.

A separate physical endpoint statement does follow from the already completed source. Let

$$
e_0=Wa_{\rm out}-\chi_0(H)J_0(0)f_h
=\frac{i}{h}\int_0^\infty e^{itH/h}\chi_0(H)\mathcal F^\sharp(t)\,dt.
\tag{29}
$$

The energy-filtered physical position propagation and its interpolation give
$\|\rho^{1/2}e^{itH/h}\chi_1(H)u\|\le C(\|\rho^{1/2}u\|+R_t^{1/2}\|u\|)$.
Apply this estimate to $u=\chi_0(H)\mathcal F^\sharp(t)$, using $\chi_1(H)\chi_0(H)=\chi_0(H)$. Together with $\|\rho^{1/2}\chi_0(H)\mathcal F^\sharp(t)\|\le Ch^6R_t^{-5/2}$, this proves

$$
\boxed{\|\rho^{1/2}e_0\|\le Ch^5.}
\tag{30}
$$

Thus $q_T(Wa_{\rm out},Wa_{\rm out})$ differs by $O(h^5)$ from $q_{\chi_0(H)T\chi_0(H)}(J_0(0)f_h,J_0(0)f_h)$, where the compressed form is defined by $q_{\chi_0(H)T\chi_0(H)}(u,v)=q_T(\chi_0(H)u,\chi_0(H)v)$. This compares the original prepared vector under the compressed observable; it does not assume $\chi_0(H)J_0(0)f_h=J_0(0)f_h$. The original preparation and the four coefficient integrals in (29) have not changed. This is a physical form comparison, not a positive-weight estimate for $W^*e_0$.

## Remaining mixed commutator

The new quadratic theorem does not remove the actual mixed force term. On a finite-time common smooth core, put $\tau=S-t$,

$$
W_{t,S}=e^{i\tau H/h}F_4(S)e^{-i\tau K/h},
\qquad A_{t,S}=W_{t,S}^*F_4(t),
\qquad \Omega_s=TF_4(s)-F_4(s)T_K,
\qquad V_0=\frac{i}{h}[H,T]-I.
\tag{31}
$$

The exact identity is

$$
\begin{aligned}
[T_K,A_{t,S}]={}&W_{t,S}^*\Omega_t
-e^{i\tau K/h}\Omega_S^*e^{-i\tau H/h}F_4(t)\\
&+\int_t^S e^{i\tau K/h}F_4(S)^*
e^{-i(S-s)H/h}V_0
e^{-i(s-t)H/h}F_4(t)\,ds.
\end{aligned}
\tag{32}
$$

The two explicit free-flight terms proportional to $\tau$ cancel; the initial endpoint $\Omega_t$ remains. Global energy cutoffs can be inserted in the corresponding filtered identity, retaining their commutators. Unlike (27), the right slot in (32) is the actual physical evolution of $F_4(t)g$. Its accumulated comparison error has not been proved to remain captured. Equation (22) controls the quadratic integral with two exact channel histories, not this mixed integral in unrestricted output norm.

Therefore (3), (28), and (30) are actual quadratic-form advances for the same construction. They do not establish $\int\|T_K\Pi W^*\mathcal F^\sharp(t)\|dt\le Ch^6$, quantitative continued capture of the exact prepared evolution, or a uniform differentiated radiating coefficient.
