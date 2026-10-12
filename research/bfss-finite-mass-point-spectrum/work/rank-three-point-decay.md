# Rank-three point decay

## Result

Every actual physical $SU(3)$ positive eigenvector has every norm weight strictly below $5/2$. More precisely, if $I=[\varepsilon_0,E]\Subset(0,\infty)$ and $0\le\sigma<5/2$, then

$$
\boxed{
H_3\psi=\varepsilon\psi,\quad \varepsilon\in I
\quad\Longrightarrow\quad
\|\langle r\rangle^\sigma\psi\|
\le C_{I,\sigma}\|\psi\|.
}
\tag{1}
$$

This includes equality of the parent energy with a positive $SU(2)$ child eigenvalue. The constant in (1) is for actual eigenvectors on the fixed compact interval; it is not a uniform forced-channel resolvent constant. The accepted first-moment theorem and local compactness already give finite total point multiplicity on $I$, as recorded in [Batch 18](../output/batch-18.md). That independently established finiteness will be used only at the last step to make fixed-energy higher-moment constants uniform. No endpoint $\sigma=5/2$, Schwartz decay, rank-uniform estimate, or absence of positive point spectrum is asserted.

The new step is an actual weighted renewal of [Coupled channel propagation](coupled-channel-propagation.md). Starting with a known physical norm weight $s$, its complete source, normal graph, scalar compatibility graph, and direct/nested comparison all improve by $s$. A Graf function of degree $2s+3$ then gives the center kinetic and neck mass estimates with squared weight $2s+1$. The actual reduced continuous-child escape identity closes at this weight. A resonant finite child point row is handled by a truncated nine-dimensional weighted Hardy identity, whose positive coefficient is retained explicitly below. Together these prove

$$
0\le s<2,\qquad
\|\langle r\rangle^s\psi\|<\infty
\quad\Longrightarrow\quad
\|\langle r\rangle^{s+1/2}\psi\|<\infty.
\tag{2}
$$

This is a new twentieth-batch derivation using the accepted earlier frame and rank-two propagation results. It has not received a separate independent review. The weighted normal and compatibility calculation was developed with the `frame_free_connection` subagent. The argument below keeps the actual connection, core row, scalar-frame defect, and physical reconstruction throughout.

## Weighted physical input

Write $\Omega=\langle r\rangle$ for the physical radius and suppose

$$
M_s=\|\Omega^s\Psi\|<\infty,
\qquad H_3\Psi=\varepsilon\Psi,
\qquad \varepsilon\in I.
\tag{3}
$$

Here $\Psi$ denotes a finite charge multiplet, and one constant right involution is diagonalized to give $q=\pm\sqrt\varepsilon$. Starting with a single Hamiltonian eigenvector causes no extra hypothesis: the scalar form identity below puts its weighted charge partners in $L^2$, and its finite positive-energy Clifford orbit then has norm bounded by $C_{I,s}M_s$. Constants may therefore depend on the positive lower endpoint.

Let $h_{s,T}$ be bounded smooth radial truncations increasing to $\Omega^s$, with $|dh_{s,T}|\le C_s\Omega^{s-1}$. Apply the scalar IMS identity to the original eigenstate:

$$
q_{H_3}[h_{s,T}\Psi]
=\varepsilon\|h_{s,T}\Psi\|^2
 +\tfrac12\|dh_{s,T}\Psi\|^2.
\tag{4}
$$

Strong $L^2$ convergence and weak form closure give $\Omega^s\Psi\in D(q_{H_3})$. The physical Yukawa lower bound, used with one inverse radial power as in the accepted physical form estimate, gives

$$
\|\Omega^{s-1/2}\nabla_X\Psi\|
+\|\Omega^{s-1/2}\delta_X\Psi\|
\le C_{I,s}M_s.
\tag{5}
$$

The symbol $\delta_X$ denotes the bosonic curvature amplitude controlled by the square root of the potential. In particular, (5) does not assert the same weight $s$ on the raw physical gradient. Equation (4), applied for each physical supercharge, also controls $\Omega^sQ_\alpha\Psi$ by commuting the scalar weight through $Q_\alpha$.

Here is the weighted fast-complement argument needed to renew the source estimate. It uses the same localized equation, moving fast projection, and complete scalar/divergence source as [Eigenstate fast source](eigenstate-fast-source.md) and [Recursive eigenstate source](recursive-eigenstate-source.md). On a component with slow radius $B$, write its hard-tube part as $J_h\eta+v$, with $v$ normal to the normalized fast line. The source budgets and retained columns at weight $s$ are

$$
\begin{aligned}
\mathcal F_s&=\|B^{s+1/2}f_0\|+\|B^{s+1}F_1\|,\\
a_s&=\|B^sA_h\eta\|_{\rm rms},\qquad
b_s=\|B^{s+1}\mathfrak B_h\eta\|_{\rm rms}.
\end{aligned}
\tag{6}
$$

The physical estimate (5), weighted all-form extraction, and the actual retained normal column give $\mathcal F_s+a_s+b_s\le C_{I,s}M_s$. In particular, the curvature part of $b_s$ costs $\|B^{s-1/2}\delta_b\eta\|$ and remains present at rank three.

Use the bounded test $w_T^2v$ in the original localized weak equation, where

$$
w_T(B)=\frac{B^{s+1}}{(1+B/T)^{s+1}},
\qquad X_T=q_H[w_Tv]^{1/2}.
\tag{7}
$$

The moving projection commutes with the slow scalar weight. The scalar IMS error is at most $C_s\|B^sv\|^2$. The complete scalar/divergence source pairs at cost $C_s\mathcal F_sX_T$. The exact normal row satisfies

$$
\|B^{-s}J_h^*D(w_T^2v)\|_{\rm rms}
\le C_sR_0^{-1/2}X_T,
\tag{8}
$$

and the remaining normal-column pairing costs $C_sb_sX_T$. Thus absorption, the fast gap, Fatou, and weak form closure prove

$$
\begin{aligned}
q_H[B^{s+1}v]
&\le C_s\bigl(\mathcal F_s^2+R_0^{-1}a_s^2+b_s^2+
\|B^sv\|^2\bigr),\\
\|B^{s+3/2}v\|
+\|B^{s+1}\nabla v\|
+\|B^{s+1}\delta_bv\|
+\|B^{s+1}Qv\|_{\rm rms}
&\le C_{I,s}M_s.
\end{aligned}
\tag{9}
$$

The high fast-band part uses the same test without a retained line. For the removed fast tail, test the original equation with the scalar multiplier $h_{s+1/2,T}a_j\vartheta(t_j)$. Its cutoff error is paid on the fast shell by

$$
\Omega^{2s+1}|\Psi|^2
\le C\Omega^{2s-1}V|\Psi|^2.
\tag{10}
$$

The resulting tail norm has weight $s+3/2$, and its charge and physical derivative graph have weight $s+1/2$. Root, radial, band, and fast-gate terms remain in (6); normalization tails keep their Gaussian decay. In particular, (9) is not applied to $\Omega^s\Psi$ as though that weighted vector were an eigenstate.

The complete factorization of the intrinsic frame source now gives

$$
\|\mathsf B^{s+5/2}s_F\|_{\rm rms}
+\|\Omega^{s+3/2}d[\Psi]\|
+\|\Omega^{s+3/2}(\Psi-F^*F\Psi)\|
\le C_{I,s}M_s.
\tag{11}
$$

Indeed, its normal rows require exactly $B^{s+1}\delta_bv$, $B^{s+1}\nabla_bv$, and $B^{s+3/2}v$ from (9). Its partition feedback costs $\Omega^{s+3/2}d[\Psi]$. This proves the weighted complete-source assertion, including discarded-vector feedback, from the original equation.

## Actual channel and overlap

For each close-pair root let $u_i=\mathsf V_i^*\eta_i$, with actual scalar synthesis and the ordinary canonical product realization. Write $x$ for the physical child coordinate, $r_x=|x|$, $\rho=\langle c\rangle$, and $\Omega_i=(R_0^2+r_x^2+|c|^2)^{1/2}$. Its exact equation is

$$
(D_i-q)u_i=f_i,
\qquad D_i=M+D_c,
\qquad M^2=h=H_2,
\qquad D_i^2=h-\tfrac12\Delta_c,
\tag{12}
$$

$$
f_i=\mathsf V_i^*s_f+
\mathsf V_i^*(K_{ff}-C_{\mathsf V_i}-\widetilde W_f)\eta_i
+\mathsf V_i^*K_{f0}\eta_0.
\tag{13}
$$

The weighted critical operator estimates, (11), and the actual near-tube second-jet comparison give, for a fixed sufficiently small $a>0$,

$$
\boxed{
\|\Omega_i^su_i\|
+\|\Omega_i^sMu_i\|
+\|\Omega_i^s\nabla_cu_i\|
+\|\Omega_i^{s+1}f_i\|
+\|\mathbf1_{r_x<a\rho}\rho^{s+5/2}f_i\|
\le C_{I,s}M_s.
}
\tag{14}
$$

The global source weight in (14) is a total-radius assertion. The near kernel comparison in [Quadratic two-core comparison](two-core-second-jet.md#unprojected-near-tube-row) now costs precisely $B^s\eta_i$, $B^{s-1/2}\delta_x\eta_i$, and $B^{s-1/2}\nabla_{x,c}\eta_i$, which (4)--(5) and weighted extraction control. Its critical connection is not simply deleted. The core row has bounded physical-radius input and output. For the canonical graph terms, first commute bounded truncations of $\Omega_i^s$ through (12), then use charge closedness and the exact product sum of squares. The bounded physical principal symbol of $M$ pays the scalar commutator; no weighted raw child gradient of order $s$ is needed.

On every enlarged regular Cartan cone, the actual simultaneous coefficient $v$ satisfies

$$
(D_C-q)v=s_C,
\qquad D_C^2=-\tfrac12\Delta_b,
\qquad
\|\mathcal R^sv\|+\|\mathcal R^s\nabla_bv\|
+\|\mathcal R^{s+5/2}s_C\|
\le C_{I,s}M_s,
\tag{15}
$$

where $\mathcal R=|b|$ and $b\in\mathbb R^{18}$. This follows from the simultaneous version of (9)--(11). The equation is used on a larger cone than the observable, before inserting the genuine near/far cutoff. A local extension has only auxiliary terms outside the observable's support.

The compatibility vector $z_i=(1-\mathsf V_i\mathsf V_i^*)\eta_i$ has weighted norm $s+3/2$ by the actual Gram kernel and (11). Retain its exact equation from [Scalar frame graph](scalar-frame-graph.md):

$$
Tz_i=qz_i+(1-P_i)b_i+\mathsf V_iL_i^*z_i,
\qquad P_i=\mathsf V_i\mathsf V_i^*.
\tag{16}
$$

On the enlarged neck, $b_i$ has weight $s+5/2$ and $L_i=O(\rho^{-1})$. Bounded truncations of $\rho^{s+3/2}\xi z_i$ in (16), followed by closure, give

$$
\|\rho^{s+3/2}\xi z_i\|
+\|\rho^{s+3/2}\xi M^{\oplus}z_i\|
+\|\rho^{s+3/2}\xi\nabla_cz_i\|
\le C_{I,s,\xi}M_s.
\tag{17}
$$

Every weight and collar commutator costs only $C_s\rho^{s+1/2}z_i$. Formula (17) is a graph estimate, not just a reconstruction norm.

The actual normalized child lift $S_e$ and analysis $T_e=S_e^*$ on a fixed regular neck obey

$$
S_e^*S_e=1,\qquad S_e^*MS_e=D_{x,e},\qquad
[S_e,p_c]=0.
\tag{18}
$$

The actual direct/nested norm comparison gains the same $s$: its amplitude error uses $\Omega^s\Psi$, and its displacement error uses $\Omega^{s-1/2}\nabla_X\Psi$. Subtract the two actual local canonical equations to upgrade that comparison to the free graph of weight $s+3/2$; their complete local sources have weight $s+5/2$ by (14)--(15). The scalar extraction defect must also be kept. At a commuting tuple, the stabilizing Cartan torus forces the first off-diagonal derivative of each gauge-invariant scalar factor to vanish. Its second-jet bound and the child Gaussian moment give

$$
K_e=T_e\mathsf V_i-\mathsf V_i^CT_e=O_\delta(\rho^{-3}),
\qquad \partial_{b,c}K_e=O_\delta(\rho^{-4})
\tag{19}
$$

for the differentiated kernel. When a derivative instead falls on the input, the first bound is paired with (5) or its canonical physical counterpart. It therefore also gives weight $s+3/2$ in the free graph. The actual extraction of $z_i$ is controlled by (17) and the child-analysis charge estimate, exactly as in [Coupled channel propagation, equation (25a)](coupled-channel-propagation.md#actual-overlap-in-the-charge-graph).

In particular, if $e_e=T_e\eta_i-\mathsf V_i^Cv$, the exact scalar identity is

$$
T_eu_i-v=(\mathsf V_i^C)^*(e_e-T_ez_i-K_eu_i).
\tag{20}
$$

The root scalar column is Parseval and $|d\mathsf V_i^C|\le C_\delta/\rho$. The same estimate applies after a child scalar chart factor $a_e$ is moved through the extraction. Thus, with $v_e=T_e(a_eu_i)$,

$$
\boxed{
\|\rho^{s+3/2}(v_e-a_e^Cv)\|
+\|\rho^{s+3/2}\nabla_{b,c}(v_e-a_e^Cv)\|
\le C_{I,s,\delta}M_s.
}
\tag{21}
$$

All scalar-label sums use the squared derivative budgets, including continuous root labels. No physical Gram inverse appears in (20).

Finally apply the weighted forced child multiplier to (12). Its extra weak forcing term costs $\|\Omega_i^{s+1}f_i\|X_T$, without a derivative of $f_i$. On the regular child collar it yields

$$
a_eu_i=S_ev_e+w_e+t_e,
\tag{22}
$$

$$
\begin{aligned}
\|\rho^{s+3/2}w_e\|
+\|\rho^{s+1}Mw_e\|
+\|\rho^{s+1}\nabla_cw_e\|&\le CM_s,\\
\|\rho^{s+3/2}t_e\|
+\|\rho^{s+1/2}Mt_e\|
+\|\rho^{s+1/2}\nabla_ct_e\|&\le CM_s.
\end{aligned}
\tag{23}
$$

Here $w_e$ is the hard-tube normal part and $t_e$ is the separate fast tail. The retained line and its current column have Gaussian decay on the tail. The inherited forcing retains only weight $s+1$ globally; on the buffered neck its actual weight $s+5/2$ follows from (14). This distinction is the weighted version of [Forced child fast source](forced-child-fast-source.md).

## Weighted Graf field

Keep the fixed geometry and scalar near/far cutoffs of [Coupled channel propagation](coupled-channel-propagation.md#convex-graf-function). In particular, choose $\delta<a/100$, and let $F_3$ be its smooth convex homogeneous cubic with exact center plateaus $F_3=|c_i|^3/3$. The transition of each $\theta_i$ lies entirely in such a plateau; $\chi^2+\sum_i\theta_i^2=1$. The full Hessian is positive outside the smaller pair cones, including all enlarged escape shells.

Set

$$
t=s+\tfrac12,\qquad m=2s+3=2t+2,
\qquad
F_m=\frac{(3F_3)^{m/3}}m.
\tag{24}
$$

For $s\ge0$, $F_m$ is convex, homogeneous of degree $m$, and exactly $|c_i|^m/m$ on the same center plateaus. It obeys

$$
\nabla^2F_m\ge c_{s,\delta}\mathcal R^{m-2}P_{c_i}
\quad\hbox{in the corresponding pair cone},
\qquad
\nabla^2F_m\ge c_{s,\delta}\mathcal R^{m-2}I
\quad\hbox{outside the smaller cones}.
\tag{25}
$$

Define the bounded-velocity truncation by

$$
F_{m,R}=\Phi_R(F_m),\qquad
\Phi_R'(z)=(1+z^{1/m}/R)^{-(m-1)},\qquad
a_R=\nabla F_{m,R}.
\tag{26}
$$

Convexity of $F_m^{1/m}$ gives

$$
\nabla F_m\otimes\nabla F_m
\le\frac m{m-1}F_m\nabla^2F_m.
\tag{27}
$$

Substituting (27) into the Hessian of (26) proves

$$
\begin{aligned}
\nabla^2F_{m,R}
&\ge(1+F_m^{1/m}/R)^{-m}\nabla^2F_m,\\
a_R\otimes a_R
&\le C_{s,\delta}\mathcal R^m\nabla^2F_{m,R},\\
|\partial^ja_R|&\le C_{s,\delta,j}\mathcal R^{m-1-j}
\quad(0\le j\le3),\qquad
|a_R|\le C_sR^{m-1}.
\end{aligned}
\tag{28}
$$

For the second line, the extra truncation factor in the ratio is $(1+F_m^{1/m}/R)^{2-m}\le1$. Every constant in (28) is independent of $R$. Exact flatness in the child directions is preserved. The positive lower weight is comparable to

$$
w_R(\rho)=\frac{\rho^{2s+1}}{(1+\rho/R)^m},
\qquad w_R\uparrow\rho^{2s+1},\qquad
|\nabla w_R|\le C_sw_R/\rho,
\qquad |\Delta w_R|\le C_sw_R/\rho^2.
\tag{29}
$$

In particular, $w_R$, $\rho w_R$, and all fixed-$R$ observable coefficients are bounded. The scalar lower commutator coefficient is $O(\rho^{2s-1})$, which the known norm $M_s$ controls.

## Actual weighted current

Use $A_R=(a_R\cdot p+p\cdot a_R)/2$, with its center-only restriction in each physical near channel. The exact differential current formula is unchanged from [Coupled channel propagation, equation (18)](coupled-channel-propagation.md#differential-current):

$$
\begin{aligned}
\langle v,i[-\Delta/2,\vartheta A_R\vartheta]v\rangle
={}&\int\vartheta^2\langle\nabla v,(\nabla^2F_{m,R})\nabla v\rangle
-\tfrac14\int\vartheta^2\Delta\operatorname{div}a_R\,|v|^2
+\mathcal J^f_{\vartheta,R}[v],\\
\mathcal J^f_{\vartheta,R}[v]
={}&2\operatorname{Re}\int\vartheta(a_R\cdot\nabla v)^*
(\nabla\vartheta\cdot\nabla v)\\
&-\tfrac14\int\bigl[\Delta\operatorname{div}(\vartheta^2a_R)
-\vartheta^2\Delta\operatorname{div}a_R\bigr]|v|^2.
\end{aligned}
\tag{30}
$$

For the physical near product, its child part is

$$
2\operatorname{Re}\langle Mu_i,C_pu_i\rangle,
\qquad C_p=B_pA_R^c\theta_i^p+\theta_i^pA_R^cB_p,
\qquad B_p=i[M,\theta_i^p],
\tag{31}
$$

and its center part contains the full corresponding lower scalar term. The first-derivative current coefficient now has size $\rho^{2s+1}$ and the lower coefficient has size $\rho^{2s-1}$.

The normalized local calculation of [Child escape transport, equations (40)--(55)](child-escape-transport.md#normalized-local-graf-current) extends with precisely the weights (21)--(23). To make this extension explicit, put $\mathcal R_e=MS_e-S_eD_{x,e}$. The exact cancellation is $S_e^*\mathcal R_e=0$, and the retained normal column has size $O(\rho^{-1})+O(\rho^{-3/2})\nabla_b$. The physical/free radial cutoff error has size $O(\rho^{-3})$ and its Clifford symbol mismatch has size $O(\rho^{-5/2})$. Hence the error in the current column has first-derivative coefficient $O(\rho^{2s-1/2})$. The potentially leading pairing of $\mathcal R_ev_e$ with the retained free column vanishes before an estimate is taken.

The remaining estimates are the following direct power counts, with all norms supplied by (14)--(15) and (21)--(23).

| Contribution | Weights on its two graph factors | Power left after paying $\rho^{2s+1}$ |
| --- | --- | --- |
| Retained/normal cross term | $s$ and $s+1$ | $1$ |
| Normal quadratic term | $s+1$ and $s+1$ | $\rho^{-1}$ |
| Tail quadratic term | $s+1/2$ and $s+1/2$ | $1$ |
| Normal/tail cross term | $s+1$ and $s+1/2$ | $\rho^{-1/2}$ |
| Actual coefficient difference | $s+3/2$ and $s$ | $\rho^{-1/2}$ |

The pure retained symbol error is bounded by two retained graph norms with an extra inverse power at least $\rho^{-1/2}$. Retained/tail cross terms use Gaussian separation, and every lower scalar term is paid by $\rho^{2s-1}\le C\rho^{2s}$. Thus no desired weight $t=s+1/2$ of the full retained coefficient has been used in this comparison.

The scalar child chart factors depend only on the child on this collar, because the adaptive radial gate is on its plateau there. They commute with $A_R^c$, $B_p$, and $\theta_i^p$, and

$$
\sum_ea_e[M,a_e]=0.
\tag{32}
$$

This sums the entire physical current exactly, including its lower term; the commuting restrictions $a_e^C$ give the same free identity. The scalar graph matching (21) then proves

$$
\left|\sum_i\mathcal J^p_{\theta_i,R}[u_i]
-\sum_i\mathcal J^f_{\theta_i,R}[v]\right|
\le C_{I,s,\delta}M_s^2.
\tag{33}
$$

Because the same vector field and the same actual free germ occur on both sides of the scalar partition,

$$
\mathcal J^f_{\chi,R}[v]+\sum_i\mathcal J^f_{\theta_i,R}[v]=0
\tag{34}
$$

exactly. This includes every differentiated-cutoff scalar term. Independent forced product solutions would not supply (21), (33), or (34).

## Weighted kinetic and neck estimate

Let $\mathcal E_R$ be the sum of the physical near center positive forms and the far free positive form in (30). The source identity on the ordinary charge graph is

$$
\langle u,i[D^2,A]u\rangle
=2\operatorname{Im}\langle(2qA+[D,A])u,f\rangle.
\tag{35}
$$

For each fixed $R$, the differential observable and its charge commutator are graph bounded. Approximation on a smooth graph core proves (35); the term pairing $Af$ with $f$ cancels as real before this limit. No derivative of the source or mixed derivative $M\nabla_cu$ is introduced.

The matrix estimate (28) bounds its principal source term by

$$
C\|\rho^{s+3/2}\mathbf1_{\operatorname{supp}A}f\|
\mathcal E_R^{1/2}.
\tag{36}
$$

The zeroth part of $A$ has coefficient $O(\rho^{2s+1})$ and pairs the known weights $s$ of $u$ and $s+1$ of $f$. The derivative coefficients in $[D,A]$, including genuine cutoff derivatives, are $O(\rho^{2s+1})$; their pairing uses the known weighted graph $s$ and the near source $s+5/2$. The lower terms are better. All physical near pairings are supported inside $r_x<a\rho$, where (14) controls the complete source (13). The free pairings use (15).

Add the actual near and free far identities, use (33)--(34), and retain the lower term of (30). Since its coefficient is $O(\rho^{2s-1})$, one obtains

$$
\mathcal E_R\le CM_s\mathcal E_R^{1/2}+CM_s^2,
\qquad
\boxed{\sup_R\mathcal E_R\le CM_s^2.}
\tag{37}
$$

Transfer the physical center derivative through (21)--(23) on the collar between the support of $\theta_i$ and $r_x=4\delta\rho$. The retained lift commutes with $p_c$; the normal and tail graph weights in (23) both exceed or equal $t=s+1/2$. The scalar radial-cutoff mismatch is $O(\rho^{-3})$, and the free Hessian controls $P_{c_i}$ throughout the transition. Consequently

$$
\sup_R\int w_R(\rho)
\|\mathbf1_{r_x\le4\delta\rho}\nabla_cu_i(c)\|^2dc
\le CM_s^2.
\tag{38}
$$

For the free mass, use the fixed cutoff $\tau$ from the first-moment proof: it equals one outside every pair cone of ratio $\delta/3$ and is supported outside every cone of ratio $\delta/4$. The full Hessian is positive there and $\chi=1$. Set $b_R=\tau^2w_R(\mathcal R)$. The exact weak square of (15) gives

$$
\begin{aligned}
q^2\int b_R|v|^2
={}&\tfrac12\int b_R|\nabla v|^2
-\tfrac14\int\Delta b_R|v|^2
-2q\operatorname{Re}\langle b_Rv,s_C\rangle\\
&-\int b_R|s_C|^2
-\operatorname{Re}\langle[D_C,b_R]v,s_C\rangle.
\end{aligned}
\tag{39}
$$

The kinetic term is controlled by (37). The scalar coefficient satisfies $|\Delta b_R|\le C\mathcal R^{2s-1}$. The source pairing with $b_Rv$ is paid by the weights $s$ and $s+1$; the source square costs weight $t<s+1$, and the commutator is lower by one power. Thus

$$
\sup_R\int w_R(\mathcal R)\tau^2|v|^2\le CM_s^2.
\tag{40}
$$

Transfer (40) to the physical child collar using (21)--(23), including the Gaussian radial-cutoff error. With the same enlarged buffers as in the first-moment proof,

$$
\boxed{
\sup_R\int w_R(\rho)
\|\mathbf1_{\delta\rho/2\le r_x\le3\delta\rho}u_i(c)\|^2dc
\le CM_s^2.
}
\tag{41}
$$

All cutoffs in (38) and (41) can be enlarged slightly within the original near tube. This pays the smooth spectral-filter commutators below.

## Low and continuous child sector

Choose the same low-energy filters as in the first-moment proof:

$$
G_-=g_*(h/q^2),\qquad G_{-,1}=g_{1,*}(h/q^2),
\quad\operatorname{supp}g_*\cap[0,\infty)\subset[0,1/2],
\quad g_{1,*}=1\text{ near }\operatorname{supp}g_*,
\quad\operatorname{supp}g_{1,*}\cap[0,\infty)\subset[0,3/4].
\tag{42}
$$

They equal one on the required smaller low interval. Let $L=\delta\rho$ and let $\kappa_L$ equal one on $r_x\le L$ and vanish on $r_x\ge2L$. The exact charge functional-calculus estimates remain

$$
\|[\kappa_L,G_-]\|\le C/(|q|L),
\qquad
\|M[\kappa_L,G_{-,1}]\|\le C/L.
\tag{43}
$$

Apply the low-child gap identity to $\sqrt{w_R}\kappa_LG_-u_i$. It is a bounded multiplier for fixed $R$. The spectral estimate below $3q^2/4$ and both commutators in (43) give

$$
\frac{q^2}{16}\int w_R\|\kappa_LG_-u_i\|^2dc
\le2\int w_R\|\kappa_L\nabla_cu_i\|^2dc+CM_s^2.
\tag{44}
$$

For completeness, all new weighted errors in this identity have one of the forms

$$
\int\frac{w_R}{\rho^2}
\bigl(\|u_i\|^2+\|\nabla_cu_i\|^2\bigr)dc,
\qquad
\|\rho^tf_i\|^2.
\tag{45}
$$

They are finite by (14), because $w_R/\rho^2\le\rho^{2s-1}$ and $t=s+1/2<s+1$. Derivatives of $L(c)$ and $w_R$ obey the same bounds. The skew-adjoint scalar multiplier commutator has zero real pairing, as in the original low-gap calculation. Equation (38) therefore bounds the left side of (44). This includes child zero modes and the continuous child spectrum near zero without any zero-energy child LAP.

For the middle sector choose $\Lambda>4E+1$, a smooth $g_0$ equal to one on $[0,\Lambda]$ and zero above $2\Lambda$, and put

$$
g_m(h)=g_0(h)-G_-,\qquad
G_m=g_m(h)(1-P_*),\qquad v_m=G_mu_i.
\tag{46}
$$

Here $P_*$ is the actual finite point projection on a slightly larger compact positive child interval. The accepted physical rank-two smoothing theorem gives the same localized escape family $A_{CL}$ with $\|A_{CL}\|+\|MA_{CL}\|+\|A_{CL}M\|\le C_gL$ and first $L$ derivative bounded by $C_g$.

Use the actual observable

$$
Z_R=w_R\kappa_LA_{CL}\kappa_L.
\tag{47}
$$

Both $Z_R$ and $[D_i,Z_R]$ are bounded for fixed $R$. Their output lies in $r_x\le2L$, and their norms there are at most $C_{s,g}\rho^{2s+2}$. Smooth-filter finite propagation and the Schwartz tails of the finite positive child projection give

$$
\|\mathbf1_{r_x\le4L}\rho^{s+5/2}G_mf_i\|
\le CM_s.
\tag{48}
$$

The far-to-near part uses the global $\Omega_i^{s+1}f_i$ norm from (14) and an arbitrary fixed inverse-power off-diagonal filter bound. The near part uses the buffered strong source. In the exact charge-source identity the term $\langle Z_RG_mf_i,G_mf_i\rangle$ cancels as real. Its remaining source pairing costs $\rho^{2s+2}$ and is bounded by $CM_s^2$, since the two known weights are $s+5/2$ on the source and $s$ on $v_m$.

The full escape identity and its current bounds are therefore the weighted versions of [Coupled channel escape, equations (19)--(27)](coupled-channel-escape.md#exact-neck-current):

$$
\begin{aligned}
\int w_R\|\chi_{CL}G_1\kappa_Lv_m\|^2dc
+\mathcal E_{x,R}+\mathcal E_{c,R}&=\mathcal S_R,
\qquad |\mathcal S_R|\le CM_s^2,\\
\tfrac12M_{\kappa,R}-CM_s^2
&\le\int w_R\|\chi_{CL}G_1\kappa_Lv_m\|^2dc,\\
|\mathcal E_{x,R}|&\le C(M_{S,R}+Q_{S,R})^{1/2}M_{\kappa,R}^{1/2},\\
|\mathcal E_{c,R}|&\le C_s\delta(T_{\kappa,R}+T_{S,R})^{1/2}
(M_{\kappa,R}+M_{S,R})^{1/2},\\
Q_{S,R}&\le CM_{\tau,R}+CM_s^2.
\end{aligned}
\tag{49}
$$

The symbols denote the same interior mass, neck mass, neck child-charge graph, and center kinetic forms as in that note, now with weight $w_R$. In particular the child current $\mathcal E_{x,R}$ is retained; it is not identified with the differential current (31).

To pass (38) and (41) through $G_m$, keep

$$
\tau_LG_mu_i=G_m\tau_Lu_i+[\tau_L,G_m]u_i,
\qquad
\kappa_L\nabla_cG_mu_i
=G_m\kappa_L\nabla_cu_i+[\kappa_L,G_m]\nabla_cu_i.
\tag{50}
$$

Each commutator has norm $C/L$. Its weighted square is bounded by the first expression in (45). The finite point subtraction has the same estimate because it consists of positive-energy Schwartz child vectors. The enlarged physical neck and center regions supply the buffers. Thus every quantity on the right side of (49), except $M_{\kappa,R}$ itself, is at most $CM_s^2$. Young's inequality yields

$$
\sup_R\int w_R\|\kappa_LG_mu_i\|^2dc\le CM_s^2.
\tag{51}
$$

This closes the actual continuous-child part of the renewal. A global strong source has not been assumed, and the growing neck has not been omitted.

## Finite child point row

Only positive child point energies in the fixed middle interval remain. Let $P_\nu$ be one such actual finite-dimensional eigenspace. Its child vectors are Schwartz by the accepted rank-two point theorem. The exact projection of (12) is

$$
(D_\nu-q)u_\nu=f_\nu,
\qquad u_\nu=P_\nu u_i,\quad f_\nu=P_\nu f_i,
\qquad D_\nu=M_\nu+D_c,
\qquad D_\nu^2=\nu-\tfrac12\Delta_c.
\tag{52}
$$

The charge $M_\nu$ is bounded on this finite-dimensional child fiber, has square $\nu$, and anticommutes with the center Clifford action. Both signs of the child charge remain present. The near term in (14) and the Schwartz child tail on $r_x\ge a\rho$ prove

$$
\|\rho^{s+5/2}f_\nu\|
=\|\rho^{t+2}f_\nu\|\le CM_s.
\tag{53}
$$

Explicitly, the far row $P_\nu\mathbf1_{r_x\ge a\rho}$ is $O_N(\rho^{-N})$ for every fixed $N$, including its bounded child charge action. Paired with the global $\Omega_i^{s+1}f_i$ norm, $N\ge2$ pays the remaining center power. No child spatial cutoff is needed in (52), so no interface source is manufactured for this row.

First suppose $\nu=q^2$. Insert a fixed inner center cutoff into $u_\nu$, and call the result $U$ and its complete charge source $F$. The cutoff source is compactly supported and is controlled by the ordinary graph, while $\|\rho^{t+2}F\|\le CM_s$. Then

$$
K U=(D_\nu+q)F,
\qquad K=-\tfrac12\Delta_c,
\tag{54}
$$

as a weak first-order-source equation. Set $d=9$, $r=|c|$ on this exterior, and

$$
b_R(r)=\frac{r^m}{(1+r/R)^m},
\qquad m=2t+2,
\qquad \lambda_R=\frac{r b_R'}{b_R}=\frac m{1+r/R}.
\tag{55}
$$

For a function vanishing on the fixed inner ball, the following exact square completion holds:

$$
\begin{aligned}
\tfrac12\int b_R|\nabla U|^2
-\tfrac14\int\Delta b_R|U|^2
={}&\tfrac12\int b_R\left|
\nabla U+\frac{d-2+\lambda_R}{2r}\widehat c\,U
\right|^2\\
&+\tfrac18\int\frac{b_R}{r^2}
\bigl((d-2)^2-\lambda_R^2\bigr)|U|^2.
\end{aligned}
\tag{56}
$$

The derivatives of $\lambda_R$ cancel exactly between the weighted Hardy square and $\Delta b_R$. Thus, for $m<d-2=7$, (56) controls both $\|\sqrt{b_R}\nabla U\|^2$ and $\|\sqrt{b_R}U/r\|^2$, with constants independent of $R$. Its explicit mass coefficient is at least

$$
c_m=\frac{(d+m-2)(d-m-2)}8
=\frac{49-m^2}{8}>0.
\tag{57}
$$

Test (54) with $b_RU$ and integrate the derivative in $D_cF$ onto $b_RU$. The constant numerator costs $\|r^{t+2}(M_\nu+q)F\|$; the differentiated numerator costs $\|r^{t+1}F\|$. Indeed $r\sqrt{b_R}\le r^{t+2}$, $\sqrt{b_R}\le r^{t+1}$, and $|b_R'|\le m b_R/r$. Hence the absolute source pairing is at most

$$
C_{m,q,\nu}\bigl(
\|\sqrt{b_R}\nabla U\|+\|\sqrt{b_R}U/r\|\bigr)
\|\rho^{t+2}F\|.
\tag{58}
$$

Absorb with (56)--(57), then let $R\to\infty$. The fixed inner cutoff contributes only an ordinary local graph norm. This proves

$$
\boxed{
\|\rho^t u_\nu\|+\|\rho^{t+1}\nabla_cu_\nu\|
\le C_{t,q,\nu}\bigl(\|\rho^{t+2}f_\nu\|
+\|u_\nu\|_{H^1_c}\bigr),
\qquad t<5/2,
}
\tag{59}
$$

at the exact child threshold. The derivative source was never differentiated. For fixed $R$, $b_R$ and its derivatives are bounded, so every test follows by ordinary $H^1$ approximation; the positive limit does not assume the desired moment. In the limit the formal coefficient in (57) tends to zero as $t\uparrow5/2$. This is the stated endpoint obstruction in this proof, consistent with a nine-dimensional harmonic tail $r^{-7}$.

For a fixed nonresonant pair $\nu\ne q^2$, ordinary free division gives

$$
\|\rho^t u_\nu\|
\le C_{t,q,\nu}\|\rho^{t+2}f_\nu\|,
\qquad 0\le t<5/2.
\tag{60}
$$

Here is a construction sufficient for the possibly open channel, without assuming a uniform constant as $q^2\to\nu$. In Fourier space use

$$
\widehat u_\nu=
\frac{\Gamma\cdot\xi/\sqrt2+M_\nu+q}
{|\xi|^2/2+\nu-q^2}\widehat f_\nu.
\tag{61}
$$

On the closed side the multiplier and each fixed finite number of derivatives are bounded. On the open side localize to a fixed annulus about the nonzero characteristic sphere. In a smooth normal coordinate $z$ its denominator is $z$ times a nonvanishing smooth factor. The linear regularization of a numerator $g$ is

$$
\frac{g(z,\omega)-g(0,\omega)}z
=\int_0^1\partial_zg(\theta z,\omega)\,d\theta.
\tag{62}
$$

The normal dilation bound $\theta^{-1/2}$ and its differentiated versions prove $H^{k+1}\to H^k$ for $k=0,1,2,3$ on this annulus. Interpolation of that one linear map gives every required fractional $t<5/2$. Away from the annulus the full numerator multiplier is smooth with bounded derivatives. Since the actual quotient is in $L^2$, the trace of the total numerator on the sphere vanishes; therefore (62) agrees with the actual solution. The separate Clifford and constant numerators need not have zero traces. This proves (60), with a constant allowed to depend on the nonzero separation $|\nu-q^2|$. The surplus source weight in (53) is more than the one normal derivative required here.

The finite point part of the middle sector is thus controlled for the desired $t=s+1/2$ whenever $s<2$. Neither (59) nor (60) is being asserted as an arbitrary-child, uniformly near-threshold forced estimate.

## High child sector and reconstruction

For $u_+=(1-g_0(h))u_i$, the child spectrum lies above $\Lambda>4E+1$. A bounded center weight $a_T\uparrow\rho^t$ commutes with its spectral filter, and

$$
(D_i-q)(a_Tu_+)=a_T(1-g_0(h))f_i+[D_c,a_T]u_+.
\tag{63}
$$

The product spectrum on this subspace has $|D_i|\ge\sqrt\Lambda$, so $D_i-q$ has a uniform bounded inverse there. The first term of (63) is controlled by $\rho^{s+1}f_i$, since $t<s+1$; the second is controlled by the known $\rho^su_i$, since $|da_T|\le C_t\rho^{t-1}$ and $t-1\le s$. Closure and Fatou prove

$$
\|\rho^tu_+\|\le CM_s.
\tag{64}
$$

Combine the identity $1=G_-+g_m(h)+(1-g_0(h))$ with (44), (51), (59)--(60), and (64). Monotone convergence in (29) yields, at each fixed actual parent energy,

$$
\sum_i\|\rho^t\mathbf1_{r_x\le\delta\rho}u_i\|^2
+\|\mathcal R^t\tau v\|^2
\le C_{s,\varepsilon}M_s^2,
\qquad t=s+1/2<5/2.
\tag{65}
$$

This includes the complete child spectrum. The constant may depend on the finitely many nonzero point-channel energy separations at this parent energy.

Use the actual physical reconstruction of the first-moment proof at the new weight. In a close-pair tube $\eta_i=\mathsf V_i u_i+z_i$, and scalar synthesis commutes with center weights. The compatibility vector (17), the root normal discard, and the complete reconstruction discard (11) all have norm weight $s+3/2>t$. On the complementary regular region the direct simultaneous analysis has the same weighted discard and the actual retained coefficient $v$. The physical/slow radius and scalar cutoff differences on the fast tube have the second-jet error (19); off that tube the weighted discard controls them. The same quadratic physical partition, with an overlap of the near and far supports, therefore gives

$$
\|\Omega^t\Psi\|^2
\le C_{s,\delta}\left[
\sum_i\|\rho^t\mathbf1_{r_x\le\delta\rho}u_i\|^2
+\|\mathcal R^t\tau v\|^2+M_s^2\right].
\tag{66}
$$

Equations (65)--(66) prove the actual gain (2). This last step uses physical analysis, scalar Parseval synthesis, actual common-input comparisons, and weighted discard bounds. It does not replace the physical forest synthesis by an isometry.

## Iteration and finite projection

The accepted physical half-moment supplies $s=1/2$. Apply (2) successively with $s=1/2,1,3/2$ to obtain norm weights $1,3/2,2$ at each fixed positive eigenvalue. For a target $2<\sigma<5/2$, use the already known weight $s=\sigma-1/2<2$, obtained by the elementary embedding from weight $2$, and apply (2) once more. Lower weights follow by embedding.

The prior first-moment theorem is uniform on $I$. Its uniform physical tails, together with the uniform local form bound and local Rellich compactness, already rule out an infinite orthonormal family of eigenvectors with energies in $I$. Thus there are finitely many actual parent eigenvalues in $I$ and finite total multiplicity, independently of the higher-moment argument. At each of those finitely many energies, the constants in the renewal above are uniform over its eigenspace: they depend on the energy, fixed geometry, the finite child point set, and the specified weights, rather than on the vector. Taking their maximum and iterating proves (1). If the point set is empty, (1) is vacuous.

There is also a useful consequence for the actual finite point projection $P_I^{\rm pp}$. Choose an orthonormal eigenbasis $\{\phi_j\}_{j=1}^{N_I}$ of its range. Every $\Omega^\sigma\phi_j$ is square integrable for $\sigma<5/2$, so

$$
\|\Omega^\sigma P_I^{\rm pp}\|<\infty,
\qquad
\|\Omega^\sigma P_I^{\rm pp}\Omega^\sigma\|<\infty,
\qquad
\|\mathbf1_{r>L}P_I^{\rm pp}\|
\le C_{I,\sigma}\langle L\rangle^{-\sigma}.
\tag{67}
$$

The middle operator is defined first on compactly supported vectors and extends by the finite-rank formula. Hence $P_I^{\rm pp}:L^2_{-\sigma}\to L^2_\sigma$ is bounded, and orthogonality to this true point space passes through weighted limits of that order. Since each physical charge preserves each eigenspace and is bounded there, (67) also holds with a physical charge acting on the projected child vectors. The weighted raw physical gradient follows from (5) only at weight $\sigma-1/2$.

These are actual rank-three point-child tail and weighted-projection inputs for a higher-rank construction. They do not supply a rank-three reduced LAP, a source-only uniform division theorem through all child thresholds, or a full $SU(4)$ propagation estimate. The endpoint loss in (57) remains explicit, and the all-rank finite-mass point-spectrum question remains unresolved.
