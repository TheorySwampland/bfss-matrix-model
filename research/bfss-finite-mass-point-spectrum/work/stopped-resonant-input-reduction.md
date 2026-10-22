# Actual input reduction for the resonant source

## Result and scope

The complete canonical connection source admits two further input reductions. Its critical one-power norm may be restricted to the simultaneous resonant input polarization up to an error tending to zero. Its fixed smooth high-stopped-energy input contributes negligibly to both the unweighted and half-position source budgets. The second assertion uses fixed **total-radius** conjugations of a separated charge inverse, not only free-center Fourier estimates.

An exact transfer identity also describes what replaces the same-product free-velocity compression when the input and output canonical products differ. Its remainder is the actual marked charge-transfer defect. On the old-center polar range, that defect retains the normal auxiliary connection; the complete inherited connection remains present as well. Thus these reductions do not establish the remaining critical or extra-weight source upper bound.

This is a seventy-seventh-batch forward derivation, pending independent review. The entry was reread in full. The accepted inputs are [wavelength escape and polarization concentration](stopped-wavelength-escape.md), [the resonant source inverse](stopped-resonant-source-map.md), [primitive source domains and moments](stopped-primitive-moment-bootstrap.md), [the fixed total-radius reduced inverse](stopped-inherited-current.md), and [actual polar transport](stopped-canonical-range-variation.md). No unchanged proof is independently re-audited. No external source, forum, partner unit or numerical research calculation is used.

## The complete equation and its ordered bound

Fix a first fixed-rank primitive positive accumulation $E_j=q_j^2\downarrow0$, with normalized finite point multiplets $\Psi_j$. The right Clifford action is denoted by $\mathsf R_\alpha V=V\Gamma_\alpha$. Retain the fixed complete physical forest and all its original mixed kernels. Write

$$
\begin{aligned}
\eta_j&=F\Psi_j,\qquad
(T_\alpha-q_j\mathsf R_\alpha)\eta_j=g_{\alpha j},\\
g_{\alpha j}&=e_{\alpha j}-B_\alpha\eta_j,\qquad
B_\alpha=B_{{\rm aux},\alpha}+H B_{0,\alpha}H^*,\\
\Pi&=Fa^2F^*,\qquad K=I-\Pi,\qquad
v_{\alpha j}=J_{\rm f}KB_\alpha\eta_j.
\end{aligned}
\tag{1}
$$

Here $J_{\rm f}$ selects output rows with a released free center. The source side of every expression in (1) contains the complete $\eta_j$. The compatible $\Pi$ is a positive contraction, not the resonant projection introduced below.

Let $\rho$ be the total physical radius and $\Omega$ the total canonical radius, with fixed positive floors. On a free output row, $\zeta$ is its free-center radius and $\zeta\le C\Omega$. The accepted ordered module estimates give $K\in\mathcal R_0$, $B\in\mathcal R_1$, and the energy-filtered forward error in $\mathcal R_{5/2}$, where the convention is

$$
A\in\mathcal R_s
\quad\Longrightarrow\quad
\Omega_{\rm out}^{p+s}A\Omega_{\rm in}^{-p}
\text{ is bounded for every fixed }p.
\tag{2}
$$

Fixed smooth physical energy filters cover all sufficiently large $j$. Consequently, for every fixed real $t$,

$$
\boxed{
\|\Omega^t g_j\|_{\rm rms}
\le C_t\|\rho^{t-1}\Psi_j\|.
}
\tag{3}
$$

The primitive moment theorem supplies the domains in (3). The forward error has the better input power $t-5/2$, which is bounded by the displayed $t-1$ power because $\rho\ge1$. No differentiation of $B\eta_j$ is used.

The accepted wavelength and inverse-moment estimates supply

$$
\begin{gathered}
\|\rho^{-s}\Psi_j\|=o(q_j^s),\qquad 0<s<5/2,\\
\|\rho^{1/2}\Psi_j\|\asymp\sqrt{\ell_j},\qquad
\ell_j\longrightarrow\infty,\qquad q_j\ell_j\longrightarrow\infty,\\
\|(I-\mathscr P)J_{\rm f}\eta_j\|\longrightarrow0,
\qquad \|\eta_j\|\longrightarrow1,
\qquad \|J_{\rm nf}\eta_j\|\longrightarrow0.
\end{gathered}
\tag{4}
$$

Here $\mathscr P$ is the simultaneous sixteen-charge resonant projection of the resonant-source note, and $J_{\rm nf}$ selects rows with no free center. The projection is defined by the stopped spectral representation and free Fourier representation. It is not a local multiplier in the full canonical position variables.

## Critical input polarization

Embed $\mathscr P J_{\rm f}\eta_j$ back into the complete canonical direct sum by zero on the no-free rows, and put

$$
u_j=\iota_{\rm f}\mathscr P J_{\rm f}\eta_j,
\qquad \varepsilon_j=\eta_j-u_j.
\tag{5}
$$

Equation (4) gives $\|\varepsilon_j\|\to0$. The exact source split and its one-power error are

$$
\boxed{
\begin{aligned}
v_{\alpha j}
&=J_{\rm f}KB_\alpha u_j
  +J_{\rm f}KB_\alpha\varepsilon_j,\\
\|\zeta J_{\rm f}KB\varepsilon_j\|_{\rm rms}
&\le C\|\varepsilon_j\|\longrightarrow0.
\end{aligned}
}
\tag{6}
$$

The estimate is the actual order-one map in (2). Thus the critical one-power contribution of (1) can only survive through the resonant free-row input in (5), while retaining the complete $B$ and its ordered output contraction $J_{\rm f}K$.

This conclusion does not extend automatically to the extra-weight term. The same order estimate at that level requires $\|\Omega\varepsilon_j\|$, rather than $\|\varepsilon_j\|$. No such weighted concentration follows from (4). Similarly, the half-position source estimate would require $\|\Omega^{1/2}\varepsilon_j\|$. The raw stopping support of $\eta_j$ cannot be assigned to $u_j$ or $\varepsilon_j$ after applying the nonlocal $\mathscr P$.

## A fixed smooth high-stopped input is negligible

Choose fixed numbers $0<b_0<b_1$ and a smooth function $0\le f\le1$, equal to one on $[0,b_0]$ and supported in $[0,b_1]$. On each canonical row use its stopped Hamiltonian $H_s$, and set

$$
\eta_j^{\rm lo}=f(H_s)\eta_j,
\qquad w_j=(1-f(H_s))\eta_j,
\qquad \eta_j=\eta_j^{\rm lo}+w_j.
\tag{7}
$$

For large $j$, take $q_j^2<b_0/4$. Choose a fixed smooth total-energy cutoff $\chi$, equal to one on a neighborhood of $[0,b_0/4]$ and supported strictly below $b_0$. Since $H_s\le T_\alpha^2=H_s+H_z$,

$$
(1-f(H_s))\chi(T_\alpha^2)=0.
\tag{8}
$$

On a right eigenspace $\Gamma_\alpha=\gamma\in\{-1,1\}$ define

$$
R_{\alpha,\gamma,q_j}
=\frac{1-\chi(T_\alpha^2)}{T_\alpha-q_j\gamma}.
\tag{9}
$$

The denominator is separated from zero on the numerator support, uniformly for the indicated $q_j$. The exact equation in (1) therefore gives, on that right eigenspace,

$$
w_j=(1-f(H_s))R_{\alpha,\gamma,q_j}g_{\alpha j}.
\tag{10}
$$

The required weight statement is already available in the section “The internal energy filter in a growing current” of [the inherited-current note](stopped-inherited-current.md), equations (6)--(8), especially its reduced inverse (7). That statement gives every fixed **total-radius** conjugation of both the reduced inverse and the smooth internal filter, uniformly in the old free spectator. Its proof uses finite propagation for the smooth charge calculus. The fixed separation in (9) makes the same bounds uniform as $q_j\downarrow0$. The final sentence of that argument explicitly also covers $1-f$.

Applying this accepted conjugation statement to (10) gives, for every fixed real $t$,

$$
\boxed{
\|\Omega^t w_j\|
\le C_{t,f}\|\Omega^t g_j\|_{\rm rms}
\le C_{t,f}\|\rho^{t-1}\Psi_j\|.
}
\tag{11}
$$

One may average the squared estimate over the sixteen charge labels because its left side is the same $w_j$ for each label. All constants are independent of the right-module multiplicity.

Before applying any output resonant projection, split the complete connection source exactly:

$$
\begin{aligned}
v_{\alpha j}&=v_{\alpha j}^{\rm lo}+v_{\alpha j}^{\rm hi},\\
v_{\alpha j}^{\rm lo}
&=J_{\rm f}K\bigl(B_{{\rm aux},\alpha}+H B_{0,\alpha}H^*\bigr)
f(H_s)\eta_j,\\
v_{\alpha j}^{\rm hi}
&=J_{\rm f}K B_{{\rm aux},\alpha}w_j
+J_{\rm f}K H B_{0,\alpha}H^*w_j.
\end{aligned}
\tag{12}
$$

Combining (2) and (11) gives the stronger actual source bound

$$
\boxed{
\|\Omega^t v_j^{\rm hi}\|_{\rm rms}
\le C_{t,f}\|\rho^{t-2}\Psi_j\|,
\qquad t\in\mathbb R\text{ fixed}.
}
\tag{13}
$$

This is a source-side decomposition with an estimated complement. No shrinking stopped projection has been commuted through $B$, $K$, or a mixed terminal kernel.

## Consequence for the source budget

For a fixed $0<\theta<1$, recall the output stopped band and resonant source map

$$
\begin{aligned}
P_{q,\theta}
&=\mathbf1_{[(1-\theta)q^2,(1+\theta)q^2]}(H_s),\\
\mathscr F(h)&=\mathscr P\operatorname{av}_{\alpha}
\mathsf R_\alpha h_\alpha,\\
\mathcal E_a(h;q)
&=\|\zeta^{a+1}h\|_{\rm rms}
+q\|\zeta^{a+2}P_{q,\theta}\mathscr F(h)\|.
\end{aligned}
\tag{14}
$$

The projection $P_{q,\theta}$ commutes with the free-center weight. Equation (16) of [the resonant-source note](stopped-resonant-source-map.md) bounds $\mathscr P$ at every free weight between zero and three, uniformly in the stopped spectral parameter and multiplicity. Hence (13), $\zeta\le C\Omega$, and (4) imply

$$
\begin{aligned}
\|\zeta v_j^{\rm hi}\|_{\rm rms}
&\le C_f\|\rho^{-1}\Psi_j\|=o(q_j),\\
q_j\|\zeta^2P_{q_j,\theta}\mathscr F(v_j^{\rm hi})\|
&\le C_fq_j\|\Psi_j\|=O(q_j),\\
\|\zeta^{3/2}v_j^{\rm hi}\|_{\rm rms}
&\le C_f\|\rho^{-1/2}\Psi_j\|=o(q_j^{1/2}),\\
q_j\|\zeta^{5/2}P_{q_j,\theta}\mathscr F(v_j^{\rm hi})\|
&\le C_fq_j\|\rho^{1/2}\Psi_j\|
=O(q_j\sqrt{\ell_j})=o(\sqrt{\ell_j}).
\end{aligned}
\tag{15}
$$

In particular,

$$
\boxed{
\mathcal E_0(v_j^{\rm hi};q_j)=o(1),
\qquad
\mathcal E_{1/2}(v_j^{\rm hi};q_j)=o(\sqrt{\ell_j}).
}
\tag{16}
$$

By the exact split (7), the necessary nonvanishing and growth conditions of the resonant-source note therefore pass to

$$
v_{\alpha j}^{\rm lo}
=J_{\rm f}KB_\alpha f(H_s)\eta_j:
\qquad
\liminf_j\mathcal E_0(v_j^{\rm lo};q_j)>0,
\qquad
\liminf_j\frac{\mathcal E_{1/2}(v_j^{\rm lo};q_j)}{\sqrt{\ell_j}}>0.
\tag{17}
$$

Every sufficiently small **fixed** choice of $b_0,b_1,f$ is allowed before taking $j\to\infty$. The constants may deteriorate as that fixed band shrinks. Equations (11)--(17) do not assert the same bounds for $f(H_s/q_j^2)$, and they do not identify the low input band with the shrinking output band in (14).

## Exact marked canonical transfer

Consider two canonical products, with charges $T_{{\rm in},\alpha}$ and $T_{{\rm out},\alpha}$, positive canonical energies $s_{\rm in}$ and $s_{\rm out}$, and simultaneous resonant projections $\mathscr P_{\rm in}$ and $\mathscr P_{\rm out}$. Both coefficient spaces use the same right Clifford module. Let $A$ be an actual left map, commuting with every $\mathsf R_\alpha$, and retain its grouped charge-transfer defect

$$
\Delta_\alpha(A)
=T_{{\rm out},\alpha}A-A T_{{\rm in},\alpha}.
\tag{18}
$$

Choose one free-center Clifford coefficient $c_{{\rm out},\alpha m}$ on the output product, normalized by

$$
\{T_{{\rm out},\alpha},c_{{\rm out},\alpha m}\}
=-2i\nu\partial_{z_{{\rm out},m}},
\qquad \nu=1/2.
\tag{19}
$$

Define the marked resonant transfer

$$
X_{\alpha m}
=\mathscr P_{\rm out}\mathsf R_\alpha
c_{{\rm out},\alpha m}A\mathscr P_{\rm in}.
\tag{20}
$$

Then the exact Sylvester identity is

$$
\boxed{
s_{\rm out}X_{\alpha m}+X_{\alpha m}s_{\rm in}
=-2i\nu\mathscr P_{\rm out}
\partial_{z_{{\rm out},m}}A\mathscr P_{\rm in}
-\mathscr P_{\rm out}c_{{\rm out},\alpha m}
\Delta_\alpha(A)\mathscr P_{\rm in}.
}
\tag{21}
$$

Here $\partial_{z_{{\rm out},m}}A$ denotes operator composition, including the derivative of the input-dependent output, rather than only differentiation of an amplitude. No Clifford-intertwining premise on $A$ is needed for (21).

Indeed the resonant relations and their adjoints are

$$
T_\alpha\mathscr P=s\mathsf R_\alpha\mathscr P,
\qquad
\mathscr P T_\alpha=s\mathscr P\mathsf R_\alpha.
\tag{22}
$$

Use the second relation for the first term on the left of (21), and $s_{\rm in}\mathscr P_{\rm in}=\mathsf R_\alpha T_{{\rm in},\alpha}\mathscr P_{\rm in}$ for its second term. Since $A$ and $c$ commute with the right action, their sum is

$$
\mathscr P_{\rm out}
\left(T_{{\rm out},\alpha}c_{{\rm out},\alpha m}A
+c_{{\rm out},\alpha m}A T_{{\rm in},\alpha}\right)
\mathscr P_{\rm in}.
\tag{23}
$$

Substitute (18)--(19). This proves (21) without commuting $\mathsf R_\alpha$ through $\mathscr P$; those operators generally do not commute.

If the actual map also transports an old free Clifford coefficient exactly, $c_{{\rm out},\alpha m}A=A c_{{\rm in},\alpha m}$, then the same calculation from the input side gives the symmetric form

$$
\boxed{
\begin{aligned}
s_{\rm out}X_{\alpha m}+X_{\alpha m}s_{\rm in}
={}&-i\nu\mathscr P_{\rm out}
\left(\partial_{z_{{\rm out},m}}A
+A\partial_{z_{{\rm in},m}}\right)\mathscr P_{\rm in}\\
&+\frac12\mathscr P_{\rm out}
\left(\Delta_\alpha(A)c_{{\rm in},\alpha m}
-c_{{\rm out},\alpha m}\Delta_\alpha(A)\right)
\mathscr P_{\rm in}.
\end{aligned}
}
\tag{24}
$$

These identities are understood on common charge cores as grouped weak identities, or after bounded canonical-energy cutoffs that make the displayed compositions meaningful. They do not assert an additional graph bound for separate differentiated mixed kernels. For the identity map on one product, $\Delta_\alpha(I)=0$, and Fourier transformation reduces (21) to

$$
\mathscr P\mathsf R_\alpha c_{\alpha m}\mathscr P
=\frac{\nu k_m}{s}\mathscr P.
\tag{25}
$$

Thus the usual velocity compression is the zero-transfer-defect special case, charge by charge. Different actual products retain the second term in (21), or equivalently the last line of (24).

## The actual polar map retains its normal defect

Apply the [canonical-range construction](stopped-canonical-range-variation.md) on an original stopped band $P=\mathbf1_I(H_{s,0})$, keeping its original free centers $z$. Denote its auxiliary analysis by $F_{\rm aux}$ to distinguish it from the complete physical analysis in (1). On the old-center exterior it gives

$$
\begin{aligned}
M&=P F_{\rm aux}^*F_{\rm aux}P,\qquad
U=F_{\rm aux}P M^{-1/2},\qquad U^*U=I_I,\\
\Pi_U&=UU^*,\qquad
c^{\rm out}_{\alpha m}U=Uc^{\rm in}_{\alpha m},\\
E_{U,\alpha}&=(T_{1,\alpha}+B_{{\rm aux},\alpha})U
-UT_{I,\alpha},\qquad
\|\zeta^{5/2}E_U\|_{\rm rms}\le C.
\end{aligned}
\tag{26}
$$

The exact projection $\Pi_U$ is distinct from the compatible contraction $\Pi$ in (1). Its marking retains new centers inside the old stopped factor as part of $S_1$.

Because $\mathscr P$ is nonlocal, use a smooth old-center exterior cutoff $\chi_{\rm ext}$ and the globally defined map $A=\chi_{\rm ext}U$, extended by zero where $U$ is not defined. Its exact defect is

$$
\boxed{
\begin{aligned}
\Delta_\alpha(A)&=E_{A,\alpha}-B_{{\rm aux},\alpha}A,\\
E_{A,\alpha}
&=\chi_{\rm ext}E_{U,\alpha}
+[T_{1,\alpha},\chi_{\rm ext}]U,
\qquad \|\zeta^{5/2}E_A\|_{\rm rms}\le C.
\end{aligned}
}
\tag{27}
$$

The cutoff commutator is supported in a bounded old-center shell and has every required old-center weight. The auxiliary maps and $B_{\rm aux}$ are fiberwise in the unchanged old centers, so their order in (27) is exact. This global extension permits (21)--(24) without moving a nonlocal resonant projection through an exterior restriction.

Only the $E_A$ part of (27) is supplied with weight $5/2$. The normal part of $B_{\rm aux}A$ can retain its one-power size. The strong compressed difference $U^*T_1U-T_I$ does not improve that full transfer defect. The same point is visible in the actual range derivative,

$$
\partial_mU=\mathcal K_mU+UA_m,
\qquad
\mathcal K_m=[\partial_m\Pi_U,\Pi_U],
\qquad
U^*\mathcal K_mU=0,
\tag{28}
$$

where $\zeta\mathcal K_m$ is bounded, while $\zeta^{5/2}A_m$ is bounded. The normal term cancels in a paired current on the actual range. It need not vanish after the two independent resonant projections in (20). These statements concern the original free marking; a newly released center has a nonzero kinetic symbol and cannot be treated as an unchanged old spectator.

Finally, the inherited connection through the same suffix is still

$$
B_{\rm final}=B_{\rm aux}+F_{\rm aux}B_0F_{\rm aux}^*,
\qquad
\mathcal B_0^U=U^*F_{\rm aux}B_0F_{\rm aux}^*U.
\tag{29}
$$

The original full source is $P(s_\alpha-B_{0,\alpha}\chi)$, as in equations (25)--(27) of the canonical-range note. It is not replaced by $P(s_\alpha-B_{0,\alpha}P\chi)$, and $\mathcal B_0^U$ is not replaced by $PB_0P$. Equations (6), (13), and (21) preserve the same complete-source requirement. The remaining task is an upper bound on the low-stopped, resonant contribution of that actual complete operator, with the marked transfer defect retained.
