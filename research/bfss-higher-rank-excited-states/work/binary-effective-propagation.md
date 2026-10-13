# Binary effective propagation

Date: 2026-10-14. Batch: 032. Status: a forward first-insertion construction for the retained binary interaction, with an explicit source-range and collar argument. Combined with the actual corrected reconstruction in [binary dynamical graph](binary-dynamical-graph.md), it gives an $O(h^2)$ comparison for a slightly adjusted outgoing coefficient. The new derivation awaits independent review. The [entry](../ENTRY.md) was read in full.

## Result

Put

$$
A_h=H_{2,h},\qquad K_h=A_h+\tfrac12p_y^2,\qquad
U_h(t)=e^{-itK_h/h},\qquad R_t=1+t.
\tag{1}
$$

The datum $f_h$ is the directly normalized exact-child datum of [half-integral binary interface](half-integral-binary-interface.md), including its full rotation orbit, physical sign, child energy filter, and joint child–outer correlations. In particular the construction applies to the ordinary type $\lambda_*=(9/2,9/2,9/2,1/2)$ in both physical signs. Time zero in this note is the binary interface. A fixed large outer speed is chosen before $h\downarrow0$. Constants may depend on this speed and the fixed collar margins.

The retained $O(h^2R_t^{-2})$ interaction need not be solved to all orders. One forward insertion is sufficient. Write $u_0(t)=U_h(t)f_h$, and let $r_h(t)$ be the bounded retained source supplied by the corrected reconstruction. After the harmless source cutoffs described below, define

$$
\begin{aligned}
s_h(t)&=r_h(t)u_0(t),
&\|s_h(t)\|&\le Ch^2R_t^{-2},\\
w_1(t)&=-\frac{i}{h}\int_0^t U_h(t-s)s_h(s)\,ds,
&\|w_1(t)\|&\le Ch.
\end{aligned}
\tag{2}
$$

Every source in (2) is born in a fixed inner outgoing collar. Exact child propagation and free outer propagation carry it into a fixed larger collar for all later times. The resulting $w_1$ has the exact child energy bound, local kinetic graphs, and time-integrable collar tails needed by the physical reconstruction. No bound on a child kinetic graph uniform in time is assumed.

Let $J_0(t)$ and $F_+(t)$ denote respectively the corrected reconstruction and the wider first filtered reconstruction of the dynamical-graph note. The physical approximate state is

$$
v_h(t)=J_0(t)u_0(t)+F_+(t)w_1(t).
\tag{3}
$$

Its full-space Hamiltonian defect is integrable with

$$
\frac1h\int_0^\infty
\|(\mathbb H_h-ih\partial_t)v_h(t)\|\,dt\le Ch^2.
\tag{4}
$$

Define the outgoing comparison coefficient

$$
a_{{\rm out},h}
=f_h-\frac{i}{h}\int_0^\infty U_h(-s)s_h(s)\,ds
=f_h+h g_h,\qquad \|g_h\|\le C.
\tag{5}
$$

The integral converges in the full channel Hilbert space, retaining both point and continuous child spectrum. Its actual outgoing detector obeys

$$
\boxed{
W_h a_{{\rm out},h}=J_0(0)f_h+O(h^2)
=\zeta_h+h k_h+O(h^2).
}
\tag{6}
$$

Here $k_h$ is bounded and its norm outside a fixed invariant neighborhood of the initial $P$ rotation orbit is $O(h)$. The coefficient in (5), rather than a prescribed unchanged $f_h$, labels the final comparison wave. This distinction removes a backward-propagation assumption: $g_h$ need not return to the initial captured child neighborhood.

## Local reconstruction input

The required local input, in a fixed boosted binary box with radius comparable with $R_t$, is

$$
\begin{aligned}
\mathcal R_0(t)&=
\mathbb H_hJ_0(t)-J_0(t)K_h-ih\dot J_0(t)
=F_+(t)r_h(t)+\varepsilon_h(t),\\
\|r_h(t)\|&\le Ch^2R_t^{-2},
&\|\varepsilon_h(t)\|&\le Ch^3R_t^{-3},\\
\mathcal R_+(t)&=
\mathbb H_hF_+(t)-F_+(t)K_h-ih\dot F_+(t),
&\|\mathcal R_+(t)\|&\le Ch^2R_t^{-2}.
\end{aligned}
\tag{7}
$$

All products are actual bounded operators on the stated energy-filtered inputs, with the reconstructions mapping into the physical operator domain after the output cutoff. The source has a smooth wider energy filter on its left. Its support lies in the plateau of the right filter in $F_+$; one extra nested energy margin is reserved for this purpose. After the separate child and momentum cutoffs in (16), that plateau is chosen to include the whole rectangle $A_h\le\Lambda$, $|p_y-vn_\alpha|\le a$, and therefore every moving-frame energy up to $\Lambda+a^2/2$. This is still a fixed window, below the complementary gap by the choice of starting radius. Self-adjointness of $r_h(t)$ is neither asserted nor needed.

The construction is made in constant-velocity moving frames. The relevant bounded energy window is child energy plus the fluctuation kinetic energy $|p_y-vn|^2/2$. It is not the laboratory energy $v^2/2+O(1)$. Since $A_h\ge0$, the moving-frame cutoff gives a fixed child ceiling $\Lambda$. The outer speed is chosen so that the child velocity bound below is strictly smaller than the available cone slope.

The extra high-output correction in $J_0=F_0+Y$ has

$$
\|Y(t)\|\le Ch^2R_t^{-2},\qquad
\|p_{\rm phys}Y(t)\|\le Ch^2R_t^{-3/2}.
\tag{8}
$$

Only a local physical kinetic graph is meant in (8). It follows from the actual form graph and the local Yukawa bound; no unbounded child momentum is commuted through a truncated slow-symbol expansion.

## Source range

A bounded norm in (7) alone does not establish capture. Here is the additional localization step and the estimates it uses.

Take nested slow-position cutoffs in a moving box, separated by a distance comparable with $R=R_t$. The actual boosted dynamical operator $H$ has the local kinetic estimate

$$
\|p_{\rm phys}u\|^2\le C\langle u,(H+c+CR)u\rangle.
\tag{9}
$$

The constant shift in (9) is used only for the graph estimate. It does not replace the moving-frame complementary spectral gap. Write $M=H+c+CR\ge1$. A scalar slow cutoff $\theta_R$ satisfies

$$
\|[H,\theta_R]M^{-1/2}\|\le ChR^{-1},\qquad
\|[\theta_R,[H,\theta_R]]\|\le Ch^2R^{-2}.
\tag{10}
$$

These follow directly from the exact second-order kinetic form. All BFSS multiplication terms commute with $\theta_R$; in particular the stiff child quartic term produces no derivative. The fast transport $G_t$ is fiberwise in the slow variables and also commutes with these cutoffs.

For $z$ in a fixed spectral strip,

$$
\|M^{1/2}(H-z)^{-1}\|
\le C\sqrt R\,|\operatorname{Im}z|^{-1}.
\tag{11}
$$

The resolvent identity, successively inserted through nested cutoffs, therefore gains $h/\sqrt R$ across each separated slow collar. Integration against a sufficiently high almost-analytic extension gives, for every fixed $N$,

$$
\begin{aligned}
\|\theta_{\rm out}\,b(H)\theta_{\rm in}\|
&\le C_N(h/\sqrt R)^N,\\
\|M^{1/2}\theta_{\rm out}\,b(H)\theta_{\rm in}\|
&\le C_N\sqrt R\,(h/\sqrt R)^N,
\end{aligned}
\tag{12}
$$

when the supports of $\theta_{\rm out}$ and $\theta_{\rm in}$ are separated and $b\in C_c^\infty$. The same statement applies to $H b(H)$. For a parameter derivative of $b(H)$, differentiate the form resolvent identity. The external derivative has relative size $R^{-1}$, so its two weighted resolvents contribute only a bounded extra factor. Inserting further nested cutoffs proves (12) for this differentiated expression as well. This argument is an off-diagonal estimate on actual filters; it does not declare them spatially compact.

Outer phase-space locality requires only external derivatives. At time $t$, use the mutually commuting intercept components

$$
q_t=y-(T_0+t)p_y
\tag{13}
$$

and smooth cutoffs of $q_t/R_t$, together with compact momentum cutoffs. The unitary group generated by a component of $q_t/R_t$ translates $y$ by $O(h)$ and shifts $p_y$ by $O(h/R_t)$. It never differentiates the child coordinate. On the binary cone, the exact coefficients satisfy the external form estimates

$$
\big|\partial_y^k H[u,w]\big|
\le C_kR^{-k}\|M^{1/2}u\|\|M^{1/2}w\|,
\qquad k\ge1.
\tag{14}
$$

Indeed, the internal kinetic, quartic, and Yukawa expressions are independent of the external translation; the tube metric and cross-block oscillator coefficients vary on scale $R$. The scalar fast quadratic potential has derivative bounded by $R^{-1}$ times that potential, and the external Yukawa derivative is bounded by $CR^{1-k}$, which fits (14). The compact fast section and its finite-rank transport have the same external coefficient bounds. The factors of $R$ in (11) cancel the first $R^{-1}$ in (14). Repeated external commutators of each smooth filtered expression thus gain arbitrary powers of $h$, uniformly in $R\ge R_0$.

Applying these statements to the actual expression for $r_hu_0$, namely the retained extraction of smooth filtered Hamiltonian and time-derivative terms, gives arbitrary-order absolute tails across fixed separated outer phase-space collars. The initial exact child filter is handled by its supercharge wave calculus, and the outer packet by its normalized intercept moments. If only the uniform estimate $C_Nh^N$ is used for an outer tail, combine it with the global source bound:

$$
\|\text{tail}(r_hu_0)\|
\le \min(C h^2R^{-2},C_Nh^N)
\le C h^3R^{-3/2},\qquad N=6.
\tag{15}
$$

This supplies the extra power of $h$ with integrable time decay. An $O(h^3R^{-3/2})$ change of source has an $O(h^2)$ integrated effect and is added to the total defect alongside $\varepsilon_h$; it does not change the sharper local bound for $\varepsilon_h$ in (7). Arbitrarily higher powers are available when needed. The energy filter on the source is chosen below a strictly larger fixed child ceiling; separated child-position cutoffs commute with it up to the exact wave-calculus tails. Local Dirichlet and full child filters agree on the same interior to arbitrary order.

Consequently the source may be replaced, at the precision just stated, by a finite sum of the explicit form

$$
s_h(s)=\chi(A_h)\theta_s(B)
\sum_{\alpha=1}^{m}b_\alpha(p_y)\,q_{\alpha,s}(y)\,g_{\alpha,h}(s),
\qquad
\sum_\alpha\|g_{\alpha,h}(s)\|\le Ch^2R_s^{-2},
\tag{16}
$$

where

$$
\begin{aligned}
\operatorname{supp}\theta_s&\subset\{|B|\le bR_s\},\\
\operatorname{supp}b_\alpha&\subset\{|p_y-vn_\alpha|\le a\},\\
\operatorname{supp}q_{\alpha,s}&\subset
\{|y-(T_0+s)vn_\alpha|\le dR_s\}.
\end{aligned}
\tag{17}
$$

Here $m$ is fixed and the momentum patches cover the full shell. The constants $a,d,b,\Lambda$ are fixed before $h\downarrow0$. Smooth cutoffs are used throughout. A larger child filter equal to one on the original energy support is used rather than treating a smooth cutoff as an idempotent. A compact invariant outer momentum cutoff, equal to one near the original shell, may first be inserted into $f_h$; the preparation's arbitrarily high shell moments make its change smaller than every prescribed power of $h$.

Equation (16) is the needed range assertion. Merely replacing it by the norm bound in (2) would leave the proof incomplete.

## Forward capture

Let

$$
V>2c_Q\sqrt\Lambda,
\qquad
b_{\rm out}>\max(b,V),
\qquad D>\max(d,a).
\tag{18}
$$

Choose the fixed outer speed so large that

$$
b_{\rm out}<\epsilon(vT_0-D),\qquad
D\ll vT_0.
\tag{19}
$$

For $T_0=1/2$, the quantity $vT_0-D$ is a lower bound for $|y|/R_t$ on every target patch. Thus (19) places the whole propagated child ball inside a strict binary cone. The outgoing angle is also bounded away from zero because the position and momentum of each patch remain in small neighborhoods of the same direction.

Fix $0\le s\le t$. The available child distance beyond its propagation cone is

$$
\begin{aligned}
b_{\rm out}R_t-bR_s-V(t-s)
&=(b_{\rm out}-b)R_s
 +(b_{\rm out}-V)(t-s)\\
&\ge\delta R_t.
\end{aligned}
\tag{20}
$$

The exact supercharge argument of [binary phase space capture](binary-phase-space-capture.md), now started at time $s$, therefore gives

$$
\|\mathbf1_{|B|>b_{\rm out}R_t}
e^{-i(t-s)A_h/h}\chi(A_h)\theta_s\|
\le C_N(h/R_t)^N.
\tag{21}
$$

It is an operator bound tensoring with all outer and Clifford variables. It remains valid through child collapse and makes no choice of child eigenstate or angular channel.

For the outer propagator, the stationary-phase equation is $y-x=(t-s)p_y$. Outside the target patch $|y-(T_0+t)vn_\alpha|\le DR_t$, the source supports in (17) give

$$
DR_t-dR_s-a(t-s)
=(D-d)R_s+(D-a)(t-s)
\ge\delta R_t.
\tag{22}
$$

Repeated integration by parts in the compact momentum integral gives the same arbitrary-order bound as (21). The argument includes $t=s$, when the smooth momentum filter is pseudolocal across the separated position collars. A factor $p_y$ is harmless on its compact support. A finite number of patches changes only the constant.

Integrating (21)–(22) against the seed bound in (16) gives

$$
\|\Theta_{\rm collar}(t)w_1(t)\|
\le C_N h^{N+1}R_t^{-N},
\tag{23}
$$

for every required fixed $N$. The cutoff $\Theta_{\rm collar}$ may be taken invariant and outside a slightly larger union of patch supports. One pair of source and target collars works for the entire integral; the margin in (20) or (22) does not decrease when $s$ approaches $t$.

## Child graph

The same tail as (23) holds for $A_hw_1$, because $A_h\chi(A_h)$ is another smooth compact energy filter. Globally,

$$
\|A_hw_1(t)\|+\|p_y^2w_1(t)\|\le Ch,
\qquad
\||B|w_1(t)\|\le ChR_t.
\tag{24}
$$

The position bound follows by integrating the source-to-future moment consequence of (21), with distance $O(R_s+t-s)=O(R_t)$. In particular the physical child kinetic graph is allowed to grow:

$$
\|p_Bw_1(t)\|+
\|h^{-1}V_4^{1/2}w_1(t)\|
\le Ch\sqrt{R_t}.
\tag{25}
$$

For the collar graph, let $\eta_t$ be supported in a separated annulus with $|B|\le CR_t$. The exact IMS identity is

$$
\begin{aligned}
\tfrac12\|p_B(\eta_tw_1)\|^2
+\|h^{-1}V_4^{1/2}\eta_tw_1\|^2
={}&\operatorname{Re}\langle\eta_tw_1,\eta_tA_hw_1\rangle
-\langle\eta_tw_1,V_F\eta_tw_1\rangle\\
&+\tfrac{h^2}{2}\|(\nabla\eta_t)w_1\|^2.
\end{aligned}
\tag{26}
$$

Use $|V_F|\le CR_t$ only on this annulus, and apply (23) to $w_1$ and $A_hw_1$. It follows that

$$
\|p_B(\eta_tw_1)\|
+\|h^{-1}V_4^{1/2}\eta_tw_1\|
\le C_Nh^{N+1}R_t^{-N+1/2}.
\tag{27}
$$

Since $|\nabla\eta_t|+|\dot\eta_t|\le C/R_t$, the resulting actual child localization source satisfies

$$
\|[A_h,\eta_t]w_1-ih\dot\eta_tw_1\|
\le C_Nh^{N+2}R_t^{-N-1/2}.
\tag{28}
$$

This is integrable already for $N\ge1$. Outer collar graphs follow from the compact momentum support and the free estimate. These bounds use the exact child supercharge and local IMS, not the false operator inequality $p_B^2\le CA_h$.

## Physical cutoff

Insert (2) into the exact product rule for (3). Since

$$
ih\dot w_1=K_hw_1+s_h,
\tag{29}
$$

the retained source cancels:

$$
(\mathbb H_h-ih\partial_t)v_h
=\varepsilon_hu_0+\mathcal R_+w_1,
\tag{30}
$$

up to the already budgeted source-cutoff error in (15). Equations (2) and (7) bound the second term by $Ch^3R_t^{-2}$. No second evolution equation for an effective generator is needed. A hypothetical second insertion would also be $O(h^2)$ in norm, but is not used to infer localization.

The physical output cutoff is applied in a larger tube. Its action on the bare $u_0$ and $w_1$ terms is controlled by their captured collar graphs. The $F_0u_0$ correction must use the actual separated-support filter locality (12); its global $O(h)$ graph estimate alone would reproduce the inadequate first Cook error. The high correction $Yu_0$ needs no improved localization: (8) gives the cutoff source $O(h^3R_t^{-5/2})$. Finally, the correction $F_+w_1-Iw_1$ has physical kinetic graph

$$
O(hR_t^{-1})\,\|w_1(t)\|=O(h^2R_t^{-1}),
\tag{31}
$$

so its cutoff source is $O(h^3R_t^{-2})$. Fast cutoff tails are controlled in the actual reconstruction by its oscillator/barrier graph estimates. The slow argument here does not replace those fast estimates.

For dyadic time gluing there is one additional requirement. Two first reconstructions $F_{0,j}$ must be compared as local realizations of the same physical moving generator

$$
H^v(t)-ihG_t.
\tag{32}
$$

Indeed conjugating the transported fixed-splitting filter back by $V_t$ gives (32), independently of the initial time used to define $V_t$. On a common interior, neighboring Dirichlet realizations have the same differential expression. The geometric resolvent identity with nested slow cutoffs proves their agreement on $u_0$ to the arbitrary precision (12). The leading time-partition source therefore has the required extra power of $h$. Merely saying $F_{0,j}-I=O(h)$ would not suffice.

The $Y_j$ differences are already $O(h^2R_t^{-2})$, and the $F_{+,j}$ differences on $w_1$ are $O(hR_t^{-3/2})O(h)$. Multiplication by the time-partition derivative and $h$ yields integrable $O(h^3)$ sources. Gluing $r_h$ by the same partition causes no larger error: every $F_+$ differs from the same leading inclusion by $O(h)$, while $r_h=O(h^2R_t^{-2})$. This proves (4) after zero extension and physical gauge reconstruction.

## Outgoing coefficient

The tail of the convergent integral (5) gives

$$
\|u_0(t)+w_1(t)-U_h(t)a_{{\rm out},h}\|
\le ChR_t^{-1}\longrightarrow0.
\tag{33}
$$

Both reconstructions in (3) tend to the same leading vacuum embedding on their captured inputs. Hence

$$
\|v_h(t)-J_{{\rm bin},h}(t)U_h(t)a_{{\rm out},h}\|
\longrightarrow0.
\tag{34}
$$

Equation (4) makes $e^{it\mathbb H_h/h}v_h(t)$ Cauchy and its limit differs from $v_h(0)=J_0(0)f_h$ by $O(h^2)$. This proves (6) using the limit in (34); it only requires the wave operator on the constructed coefficient. The first endpoint correction is complementary to the leading vacuum up to $O(h^2)$, so $\|J_0(0)f_h\|=1+O(h^2)$. The actual norm comparison then gives $|a_{{\rm out},h}|=1+O(h^2)$. Normalizing either side changes (6) only by $O(h^2)$.

## Channel wave operator

For the physical spectral conclusion, a single-vector limit is supplemented by a wave operator on a reducing channel space. Fix a slightly larger child ceiling $\Lambda_c$ than all preparation and source filters, and a fixed annulus containing their outer momentum supports, with

$$
v_{\min}<|p_y|<v_{\max},\qquad
\epsilon v_{\min}>2c_Q\sqrt{\Lambda_c}.
\tag{34a}
$$

The margins in (18)–(19) can be chosen to leave this additional strict inequality. Define

$$
\mathcal C_h=
\operatorname{Ran}\left[
\mathbf1_{[0,\Lambda_c)}(A_h)
\mathbf1_{\{v_{\min}<|p_y|<v_{\max}\}}
\right].
\tag{34b}
$$

This is a reducing subspace for $K_h$. Its dense class consists of finite sums of smooth compact child energy filters applied to compactly supported child seeds, tensored or entangled with smooth compact-momentum outer coefficients obtained from compact outer-position seeds. Child supports and initial outer offsets may be arbitrarily large but are finite for each dense-class vector. Smooth filters supported strictly below $\Lambda_c$ avoid any assumption about an atom at the cutoff edge.

Every such coefficient enters a strict outgoing binary cone after some finite time. The exact child cone speed is below $\epsilon v_{\min}$, while free outer displacement is asymptotic to $tp_y$. Cover the fixed momentum annulus by finitely many sufficiently small constant-velocity patches. In each patch the moving-frame child-plus-fluctuation energy is bounded independently of time; choosing the starting time large puts it below the actual complementary gap and puts the packet in the interior collar. The first actual Cook construction of [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md), with its integrable $O(h^2R_t^{-2})$ defect, applies from that time onward. Initial offsets affect the starting time and constants, not existence of the limit.

Choose one time-independent bounded covariant leading embedding $J_{{\rm bin},h}$ with a smooth exterior-radius cutoff and the fixed binary cone cutoff. On every captured dense-class coefficient its norm tends to the coefficient norm, and every corrected reconstruction tends to this same embedding. Hence

$$
W_hf=
\lim_{t\to\infty}
e^{it\mathbb H_h/h}J_{{\rm bin},h}e^{-itK_h/h}f,
\qquad f\in\mathcal C_h,
\tag{34c}
$$

first exists on the dense class and is isometric there. The approximating operators are uniformly bounded by $\|J_{{\rm bin},h}\|$, so the strong limit extends to all of $\mathcal C_h$, still as an isometry. This also includes $a_{{\rm out},h}$, whose child energy and outer momentum supports were fixed in (16). It is not necessary to prove compact initial child support for the correction in (5).

The same static embedding gives the exact time-shift relation

$$
W_he^{-isK_h/h}
=e^{-is\mathbb H_h/h}W_h,
\qquad s\in\mathbb R,
\tag{34d}
$$

on $\mathcal C_h$: set $t'=t+s$ in (34c), and use strong convergence on the reducing space. In particular the physical and channel spectral measures of $W_hf$ and $f$ agree.

The exact child spectral transform tensored with the outer Fourier transform shows that $K_h$ is purely absolutely continuous on $\mathcal C_h$. For each fixed child spectral value, the map $p_y\mapsto |p_y|^2/2$ has nonzero gradient on the chosen annulus; the coarea formula and Fubini therefore make the total-energy measure absolutely continuous, including entangled coefficients and atomic or singular child measures. Equations (34c)–(34d) imply

$$
W_h\mathcal C_h\subset\mathcal H_{\rm ac}(\mathbb H_h).
\tag{34e}
$$

This is a wavepacket channel statement. It makes no claim of a nonzero amplitude at every prescribed sharp energy or of completeness of the constructed channel.

## Fixed type

The finite direction decomposition in (16) acts on the already normalized full shell, with a bounded finite partition of unity. No angular projection norm enters any estimate. The child tail estimate is an operator bound and the sums of outer vector/tensor moments are rotation invariant.

Individual constant-boost charts need not preserve one ordinary type. Their limits have the same covariant leading embedding, so uniqueness of the comparison limit intertwines the ordinary rotation and physical conjugation actions on the constructed admissible coefficients. Equivalently one may project the final comparison identity with the bounded exact type-and-sign projection. Since the original $f_h$ already has that type and sign and $a_{{\rm out},h}=f_h+O(h)$, the projected coefficient has norm $1+O(h)$, bounded away from zero. Its subsequent normalization loses no power of $h$. The endpoint neighborhood is defined by an invariant internal radius and contains the full initial $P$ orbit, so its locality estimate commutes with this projection. No nonlocal superspin projector is moved through a child-position cutoff.

## Complete-state overlap

At the interface the full crossing state has the decomposition proved in the finite-interface note:

$$
\Psi_h=b_{T,h}+b_{D,h}+r_{b,h},\qquad
\|r_{b,h}\|=O(h^{2/5}),
\tag{35}
$$

where the bounded $T,D$ backgrounds are separated from the initial $P$ orbit by an invariant child-radius collar. The same note gives

$$
\langle\zeta_h,\Psi_h\rangle
=c_\nu h^{4/3}+O(h^{7/5}),\qquad c_\nu\ne0.
\tag{36}
$$

The local endpoint correction in (6) pairs with the leading backgrounds at $O(h^2)$; its pairing with $r_{b,h}$ is $O(h)O(h^{2/5})=O(h^{7/5})$. Consequently the normalized outgoing detector constructed here obeys

$$
\boxed{
\langle W_ha_{{\rm out},h},\Psi_h\rangle
=c_\nu h^{4/3}+O(h^{7/5}).
}
\tag{37}
$$

The fixed-type projection described above leaves this overlap unchanged before its near-unit normalization, since $\Psi_h$ already belongs to that type and sign. The normalization multiplies its leading coefficient by $1+O(h)$, below the displayed remainder.

Since the normalized detector lies in the physical absolutely continuous subspace by (34e), (37) also gives

$$
\|\mathbf1_{\rm ac}(\mathbb H_h)\Psi_h\|
\ge |c_\nu|h^{4/3}-Ch^{7/5}>0
\tag{38}
$$

for sufficiently small $h$. Here $\mathbf1_{\rm ac}(\mathbb H_h)$ denotes the projection onto the absolutely continuous spectral subspace.

## Scope

The propagation conclusion uses the actual local corrected reconstruction (7), its fast cutoff graph, and the common-generator realization (32). The source-range derivation (9)–(17) is an essential new part of the argument, not a consequence of a Cook norm bound. The first-insertion capture and scattering calculation are independent of self-adjointness of the retained source and retain the full exact SU(2) child through collapse.

Equation (6) concerns the adjusted coefficient $a_{{\rm out},h}$. It does not establish the stronger structural expansion for $W_hf_h$ with the original fixed asymptotic coefficient: pulling the integral in (5) backward to the interface need not preserve the captured class. The adjusted coefficient suffices for the nonzero complete-state channel observation (37). This is neither asymptotic completeness nor radiation injectivity for every stationary state. The higher-rank positive point-spectrum question remains unresolved.
