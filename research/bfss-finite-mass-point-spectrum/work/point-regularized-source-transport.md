# Regularized transport of the actual Ward source

**Contemporaneous batch 84 scope.** The formulas below are conditional on a hypothetical fixed-rank primitive point sequence. The separate [fixed-rank curvature induction](fixed-rank-curvature-induction.md#point-spectrum-and-rank-dependence) now derives a qualitative near-zero positive point gap at every fixed rank, pending independent review. The present transport formulas provide no rank-uniform source capture and do not resolve the original increasing-rank finite-mass question.

**Batch 85 continuation.** For varying rank, the [complete response curvature](point-connection-response-curvature.md) retains the symmetric coordinate-connection correction that vanishes in the fixed-rank limit below and derives the full ordered algebra defect. The [mass-window transport budget](point-mass-window-transport-budget.md) gives the sufficient floor $R\gg N^{42}$ at fixed filter width. These transport results do not supply exterior capture.

## Result and scope

The actual shrinking-window Ward source admits an ordered canonical formula with an explicit first variation in the complete retained connection. A weighted estimate for a filter with one extra charge factor pays the unbounded coordinate input. The unfiltered angular vector is never assigned a uniform norm or charge graph. The resulting connection response is bounded at radius order zero and is not proved to vanish.

Fix a rank and an actual normalized primitive point sequence

$$
H\Psi_j=q_j^2\Psi_j,\qquad
Q_\alpha\Psi_j=q_j\Psi_j\Gamma_\alpha,
\qquad q_j\downarrow0,\qquad
\|\Psi_j\|_{\rm col}=1.
\tag{1}
$$

Use the [actual Ward source](point-angular-ward-source.md), its complete physical resonant projection $P^{\rm ph}$, and the whole physical atom $P_{E_j}=\mathbf1_{\{q_j^2\}}(H)$:

$$
W_j=\frac{\sqrt H+q_j}{3}P^{\rm ph}\mathsf B_{\rm ph}\Psi_j,
\qquad P_{E_j}W_j=0,
\qquad
X_{j,\delta}=q_j^{-1}\chi_\delta(H/q_j^2)W_j.
\tag{2}
$$

Here $\chi_\delta(t)=\chi((t-1)/\delta)$, with the fixed real smooth profile of the [charge-scale theorem](point-ward-capture-scale.md), supported in $|t-1|<2\delta$ and equal to one in $|t-1|\le\delta$. That theorem gives $\|X_{j,\delta}\|\le K_N$ uniformly in $j$ and $0<\delta\le1/4$.

There are root floors $R_j$ and widths $\delta_j$ such that

$$
R_j=A_j/q_j,\qquad
A_j\longrightarrow\infty,\qquad
\delta_j\downarrow0,\qquad
\delta_jA_j\longrightarrow\infty.
\tag{3}
$$

They are chosen simultaneously from the actual point and source sequences below. Let $F_j=F_{R_j}$ be the unchanged complete analysis at that floor, $\eta_j=F_j\Psi_j$, and

$$
D_{j,\alpha}=T_{j,\alpha}+B_{j,\alpha},\qquad
\mathsf K_{B_j}=i\operatorname{av}_\alpha[C_{j,\alpha},B_{j,\alpha}],
\qquad
V_j^{\rm can}=\operatorname{av}_\alpha C_{j,\alpha}\eta_j\Gamma_\alpha.
\tag{4}
$$

Every $B_{j,\alpha}$ is the full original correction, including its local diagonal, scalar geometry, inherited mixed kernels and contraction-defect feedback. Define

$$
\mathcal L_j^{\rm can}
=\frac{\sqrt{H_j^{\rm can}}+q_j}{3q_j}
\chi_{\delta_j}(H_j^{\rm can}/q_j^2)P_j^{\rm can},
\tag{5}
$$

using the complete canonical Hamiltonian and its own simultaneous polarization. The explicitly ordered first variation $\mathcal A_j$ is defined in (13)--(14). The new source formula is

$$
\boxed{
\left\|F_jX_{j,\delta_j}-Y_j\right\|\longrightarrow0,
\qquad
Y_j=
\mathcal L_j^{\rm can}\mathsf B_j^{\rm can}\eta_j
+\frac12\mathcal L_j^{\rm can}\mathsf K_{B_j}\eta_j
-i\mathcal A_jV_j^{\rm can}.
}
\tag{6}
$$

The first variation retains the whole $B_j$ and acts before the final position contraction is estimated. Its coordinate-weighted norm is uniformly bounded along (3). Formula (6) is therefore an actual filtered identity, rather than an estimate of a filter defect times the possibly large norm of $\mathsf B_{\rm ph}\Psi_j$.

The exterior norm also transfers at a shrinking relative width. Put

$$
I_j^{\rm can}
=\mathbf1_{[q_j^2(1-3\delta_j),\,q_j^2(1+3\delta_j)]}
(H_j^{\rm can}),
\qquad
Z_j^{\rm can}=I_j^{\rm can}P_j^{\rm can}J_{\rm ext}Y_j.
\tag{7}
$$

Then

$$
\boxed{
\|Z_j^{\rm can}\|^2-\|X_{j,\delta_j}\|^2\longrightarrow0,
\qquad
\|F_j^*Z_j^{\rm can}-X_{j,\delta_j}\|\longrightarrow0,
\qquad
\|P_{E_j}F_j^*Z_j^{\rm can}\|\longrightarrow0.
}
\tag{8}
$$

The last assertion retains the whole physical atom, including every multiplicity. The three terms in (6) are a single surviving combination; no separate atom cancellation or smallness is assigned to its connection terms. The transport identity itself gives no lower bound for the norm in (8). No corrected Clifford algebra or rank-uniform conclusion is asserted.

## Ordered symbol and first variation

For this section suppress $j$. Let $s=\sqrt H$, $\sigma=\sqrt{H^{\rm can}}$, and define

$$
\mathcal L^{\rm ph}
=\frac{s+q}{3q}\chi_\delta(H/q^2)P^{\rm ph},
\qquad
S^{\rm ph}=(s-q)\mathcal L^{\rm ph},
\qquad
S^{\rm can}=(\sigma-q)\mathcal L^{\rm can}.
\tag{9}
$$

Fix a real $0\le\vartheta\le1$ in $C_c^\infty((0,\infty))$, equal to one on $[1/2,3/2]$. The scalar functions

$$
v(t)=\vartheta(t^2),\qquad
w(t)=\operatorname{sgn}(t)\vartheta(t^2),\qquad
u_\delta(t)=\frac{t^2-1}{3}\chi\left(\frac{t^2-1}{\delta}\right)
\tag{10}
$$

are smooth and compactly supported, with $w$ extended by zero near zero. For any self-adjoint left charge $A_\alpha$ set

$$
K_\alpha(A_\alpha)
=\frac12\left[v(A_\alpha/q)+w(A_\alpha/q)\mathsf R_\alpha\right],
\qquad \mathsf R_\alpha U=U\Gamma_\alpha,
$$
$$
\mathscr S_{q,\delta}(A)
=q\,u_\delta(A_1/q)
K_1(A_1)K_2(A_2)\cdots K_{16}(A_{16}).
\tag{11}
$$

The order in (11) is fixed throughout. The physical and canonical charge algebras give exactly

$$
S^{\rm ph}=\mathscr S_{q,\delta}(Q),
\qquad
S^{\rm can}=\mathscr S_{q,\delta}(T),
\qquad
S^{\rm cov}:=\mathscr S_{q,\delta}(T+B).
\tag{12}
$$

The last expression is only the displayed bounded ordered product. Its factors need not commute, and it is not treated as a spectral projection or as a function of a common corrected Hamiltonian.

Use $f(x)=(2\pi)^{-1}\int\widehat f(t)e^{itx}\,dt$. The norm derivative of one scalar factor in a bounded direction $B$ is

$$
\mathcal J_{f,q}^{T}[B]
=\frac{i}{2\pi q}\int\widehat f(t)
\int_0^t e^{i(t-a)T/q}B e^{iaT/q}\,da\,dt.
\tag{13}
$$

Let $K_\alpha=K_\alpha(T_\alpha)$ and $\dot K_\alpha=\tfrac12(\mathcal J_{v,q}^{T_\alpha}[B_\alpha]+\mathcal J_{w,q}^{T_\alpha}[B_\alpha]\mathsf R_\alpha)$. The complete first variation used in (6) is

$$
\boxed{
\begin{aligned}
\mathcal A_{q,\delta,R}
:={}&D\mathscr S_{q,\delta}(T)[B]\\
={}&q\,\mathcal J_{u_\delta,q}^{T_1}[B_1]
K_1\cdots K_{16}\\
&+q\,u_\delta(T_1/q)
\sum_{\beta=1}^{16}
K_1\cdots K_{\beta-1}\dot K_\beta
K_{\beta+1}\cdots K_{16}.
\end{aligned}
}
\tag{14}
$$

Every right Clifford action remains at its displayed position. In particular none is commuted through another charge factor or through the full polarization. The $B_\alpha$ in every insertion is the actual complete connection on the entire coefficient space.

## Uniform floor estimate

All statements in this section hold for $R\ge R_*(N)$, with constants independent of $R$. Fix the actual spectator-floor parameter $\delta_*=(8\sqrt N)^{-1}$; it is distinct from the spectral width $\delta$. At any stage use

$$
\Omega_k=(R^2+r_k^2)^{1/2}.
\tag{15}
$$

There are at most $N-1$ operations. The original gates give $r_{\rm in}^2-r_{\rm out}^2=|t|^2\le4$ along every analysis kernel. The full analysis, synthesis, inherited connection and intertwining-error kernels therefore have bounded squared-radius displacement, with bound depending only on $N$. Differentiating a local kernel does not enlarge that support.

Each processed child uses $R_c^2=R^2+\delta_*^2|z|^2$, with every other coordinate included in $z$. On the analyzed support and its fixed auxiliary collar, the active slow radius obeys $B\ge c\delta_*\Omega_k$. For example, after enlarging the fixed admissible floor, $c=1/8$ is a conservative collar bound. This comparison is renewed at each operation; there is no accumulated power of a new moving-floor parameter. All finite composition constants depend on $N$, $\delta_*^{-1}$ and the fixed profiles, while the squared-radius loss is at most a fixed multiple of $N$.

The [recursive source theorem](recursive-eigenstate-source.md) supplies the complete critical bounds, uniformly above that floor:

$$
\|B_\alpha\|\le C_N/R,
\qquad
\|B_\alpha\Omega_m\|+\|\Omega_mB_\alpha\|\le C_N,
\qquad
\|\Omega_m^{p+1}B_\alpha\Omega_m^{-p}\|\le C_{N,p}.
\tag{16}
$$

Self-adjointness gives the displayed right-weight bound from the left one. The following all-form estimate is also uniform:

$$
\boxed{
E_\alpha=(T_\alpha+B_\alpha)F-FQ_\alpha,
\qquad
\|\Omega_m^{3/2}E_\alpha u\|_{\rm rms}
\le C_N\bigl(\|H^{1/2}u\|+\|u\|\bigr).
}
\tag{17}
$$

Here and below all-form statements use the actual ordinary physical charge domain. To obtain (17), start with the [complete weighted intertwiner](adaptive-forest-frame.md#complete-weighted-intertwiner). Its local three-halves intrinsic estimate and its half-power discard estimate hold on the full form domain. Moving the actual common diagonal from the local error into the local correction preserves the same bound: that diagonal on the actual analyzed form vector is one of the weighted rows already estimated in the local proof. The full recurrence then has local bounds

$$
\|\Omega_{k+1}^{3/2}r_k[u]\|_{\rm rms}
+\|\Omega_k^{1/2}(I-G_k^*G_k)u\|
\le C_N\bigl(\|H_k^{1/2}u\|+\|u\|\bigr).
\tag{18}
$$

Its inherited error is exactly $-G_kB_k(I-G_k^*G_k)u$. The critical weighted bound in (16) pays it by the second term of (18). The accepted uniform graph estimate for each actual prefix and weighted contraction then sum these bounds over at most $N-1$ operations. This proves (17) for the complete correction, including the diagonal and every Gram-defect feedback. It does not assign the stronger point-state weight $5/2$ to arbitrary form inputs.

## Promotion of the input weight

The bounded radial displacement turns (17) into a useful right-weight estimate without differentiating $E_\alpha$. Choose a smooth radial partition with finite overlap on annuli of radius $L_k=2^kR$, and write $u=\sum_k\chi_k u$. The scalar gradients satisfy $|d\chi_k|\le C/L_k$. For a compact physical core vector, put $v_k=\chi_k\Omega_0u$. Then

$$
\|Q_\alpha v_k\|+\|v_k\|
\le C L_k\bigl(\|\widetilde\chi_k Q_\alpha u\|
+\|\widetilde\chi_k u\|\bigr),
\tag{19}
$$

where the enlarged annuli still have finite overlap. The output of $E_\alpha v_k$ has radius comparable to $L_k$, by the kernel support. Equation (17) bounds its norm by $C_NL_k^{-1/2}$ times the bracket in (19). Summing squares over the finite output overlap gives

$$
\boxed{
\|E_\alpha\Omega_0u\|_{\rm rms}
\le C_NR^{-1/2}
\bigl(\|H^{1/2}u\|+\|u\|\bigr).
}
\tag{20}
$$

The left side denotes its unique graph-bounded extension from the core. Neither a moment of $u$ nor an unproved commutator of the intertwiner with a radius is needed. The finite radial support, rather than a derivative estimate for the omitted fast row, supplies the input-weight promotion.

## Weighted transport of the extra-charge filter

Let $\zeta=x+iy$, $y\ne0$, and use rescaled resolvents. The scalar physical symbol gives $\|[Q_\alpha,\Omega_0]\|\le1/\sqrt2$. Consequently

$$
\begin{aligned}
A_\zeta&=\Omega_0^{-1}(\zeta-Q_\alpha/q)^{-1}\Omega_0,\\
\|A_\zeta\|&\le |y|^{-1}+\frac{C}{qR}|y|^{-2},\\
Q_\alpha A_\zeta
&=q(\zeta A_\zeta-I)
-\Omega_0^{-1}[Q_\alpha,\Omega_0]A_\zeta.
\end{aligned}
\tag{21}
$$

The last identity initially holds on the multiplication domain and extends by closedness. It proves that $A_\zeta$ maps $L^2$ into the physical charge domain, with the displayed graph control. Thus the weighted resolvent identity has the bounded meaning

$$
\begin{aligned}
&\bigl[(\zeta-D_\alpha/q)^{-1}F
-F(\zeta-Q_\alpha/q)^{-1}\bigr]\Omega_0\\
&\qquad=q^{-1}(\zeta-D_\alpha/q)^{-1}
(E_\alpha\Omega_0)A_\zeta.
\end{aligned}
\tag{22}
$$

Only the individual self-adjoint $D_\alpha=T_\alpha+B_\alpha$ enters this formula. Equation (20) and smooth almost-analytic functional calculus give, for a fixed $f\in C_c^\infty(\mathbb R)$ and $0<q\le1$,

$$
\bigl\|(f(D_\alpha/q)F-Ff(Q_\alpha/q))\Omega_0\bigr\|
\le C_{N,f}\frac{R^{-1/2}}q
\left(1+\frac1{qR}\right).
\tag{23}
$$

For example, an almost-analytic extension with sufficiently many vanishing powers of $y$ integrates the $|y|^{-3}$ resolvent bound from (21)--(22). The constants use finitely many scalar derivatives and may depend on $\delta$ for $u_\delta$.

Telescope the seventeen factors of (11), keeping corrected factors on the left of each error and physical factors on the right. Physical weighted conjugations follow from the same scalar commutator bound. The initial factor $q$ cancels the $q^{-1}$ in (23); for an error in a later factor, that same $q$ stays in its bounded corrected prefix. Each right $\mathsf R_\alpha$ commutes with $F$ and the scalar weight, which is all that this telescope requires. Thus a fixed conservative exponent, for example $18$, gives

$$
\boxed{
\|(F S^{\rm ph}-S^{\rm cov}F)\Omega_0\|
\le C_{N,\delta}R^{-1/2}
\left(1+\frac1{qR}\right)^{18}.
}
\tag{24}
$$

This estimate is an operator statement on the entire input Hilbert space after the displayed weight. It handles the coordinate input directly. It uses neither an energy truncation of $\mathsf B_{\rm ph}\Psi$ nor a common-domain invariance or Clifford relation for the corrected product.

## Weighted first-order response

The same ordered product has a sharper perturbation estimate in the complete bounded connection. The scalar Fourier moments satisfy

$$
\int |t|^k|\widehat u_\delta(t)|\,dt
\le C_k\delta^{1-k},\qquad 0\le k\le3,
\tag{25}
$$

while the corresponding moments of $v,w$ are fixed. This follows by rescaling the two compact support intervals around $+1$ and $-1$.

Expand the finite sums in the $K_\alpha$ factors but keep each resulting word in its original order. At fixed Fourier times its product is a sequence of unitary propagators and right Clifford matrices. One perturbation insertion has $B_\alpha/q$; two insertions give the exact second-order remainder. Move the single radius weight through the unperturbed propagators, using $\|[T_\alpha,\Omega_m]\|\le1/\sqrt2$. One $B$ absorbs that weight by (16); the other costs $C_N/R$. A commutation of the weight through a propagator contributes its time divided by $q$ and leaves two ordinary $B$ factors. Right Clifford matrices commute with the weight and remain in their ordered positions.

More explicitly, let $b=\max_\alpha\|B_\alpha\|$, $w_B=\max_\alpha\{\|\Omega_mB_\alpha\|,\|B_\alpha\Omega_m\|\}$, and $v_C=\max_\alpha\|[T_\alpha,\Omega_m]\|$. If $M_k$ is the $k$th moment of the sum of the absolute Fourier times in that word, the first variation and Taylor remainder, including the prefactor $q$, obey

$$
\begin{aligned}
\|\mathcal A\Omega_m\|
&\le C\left(M_1w_B+M_2v_Cb/q\right),\\
\|(S^{\rm cov}-S^{\rm can}-\mathcal A)\Omega_m\|
&\le C\left(M_2w_Bb/q+M_3v_Cb^2/q^2\right).
\end{aligned}
\tag{26}
$$

An exact second-order Dyson remainder suffices; the remaining perturbed suffix is unitary, so no differentiated connection or commutator $[B,\Omega]$ is needed. Left-weight estimates follow by the same argument; adjoint reversal gives the displayed right-weight estimate. Equation (25) gives $M_1=O(1)$, $M_2=O(\delta^{-1})$, and $M_3=O(\delta^{-2})$. Therefore

$$
\boxed{
\begin{aligned}
\|\mathcal A\|&\le C_N/R,\\
\|\mathcal A\Omega_m\|
&\le C_N\left(1+\frac1{\delta qR}\right),\\
\|(S^{\rm cov}-S^{\rm can}-\mathcal A)\Omega_m\|
&\le C_N\left(\frac1{\delta qR}
+\frac1{(\delta qR)^2}\right).
\end{aligned}
}
\tag{27}
$$

The complete ordered first variation remains in (27). Keeping only a diagonal connection insertion would change its leading term.

## Uniform angular defect on the point column

The [point-limit angular calculation](point-angular-connection-limit.md) was stated at a fixed floor. Its actual local formula supplies uniform estimates needed here. Put

$$
Z_\alpha=C_\alpha F-FC_{{\rm ph},\alpha},\qquad
X_R=A_{\rm can}F-FA_{\rm ph},\qquad
\mathcal J_R=X_R+
\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}F.
\tag{28}
$$

The gate bound gives $\|Z_\alpha\|\le C_N$, independently of $R$. On the actual point column the complete source theorem gives

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad
\|\Omega_m^{5/2}e\|_{\rm rms}\le C_N,
\qquad
\|\operatorname{av}_\alpha C_\alpha e_\alpha\|
\le C_NR^{-3/2}.
\tag{29}
$$

Likewise, the copied discard at every original operation has norm at most $C_NR^{-3/2}$. The squeeze row factors into that actual discard and its original-gate overlap. The latter, and the original-gate Euler row, have any fixed inverse power of the active radius, hence of $R$. The scalar moving-floor Euler multiplier has the explicit bound $C_NR^2\Omega_k^{-2}$. Weighted contraction over the finite prefixes consequently gives

$$
\boxed{
\|X_R\Psi\|
\le C_N\left[R^{-3/2}
+\left\|\frac{R^2}{R^2+r^2}\Psi\right\|\right].
}
\tag{30}
$$

The local scalar-copy cancellation in $\mathcal J_R$ is exact. Its remaining diagonal anticommutator obeys the local estimate $C_N\sqrt{\delta_b}/B$. Spectator coordinate Cliffords anticommute with the odd active diagonal; its spectator collar is scalar. On an original prefix kernel the embedded retained tuple differs from the physical tuple by bounded gated fast rows. Therefore the same local angular comparison as in the preceding note is uniform in $R$ and is bounded on the point column by

$$
C_N\left(\|a(X)\Psi\|+\|\rho^{-1/2}\Psi\|\right),
\qquad
a(X)=\left(\frac{\delta_X^2}{\rho^4}\right)^{1/4},
\qquad \rho=(1+r^2)^{1/2}.
\tag{31}
$$

The remaining local coordinate-connection terms have an inverse radius, or a bounded coefficient multiplying the actual discard. In the inherited recurrence, the exact additional terms are

$$
\operatorname{av}_\alpha
\left[-G\{C_\alpha,B_\alpha\}\Delta
+Z_\alpha B_\alpha(u-\Delta)
+GB_\alpha Z_\alpha^*Gu\right],
\qquad \Delta=(I-G^*G)u.
\tag{32}
$$

Equations (16) and the actual discard bound pay each of these uniformly. Thus

$$
\boxed{
\|\mathcal J_R\Psi\|
\le C_N\left[R^{-1}+\|a(X)\Psi\|
+\|\rho^{-1/2}\Psi\|\right].
}
\tag{33}
$$

Every constant in (29)--(33) is independent of the root floor above $R_*(N)$. The fixed-rank commuting-cone theorem gives $\|a(X)\Psi_j\|\to0$, and radial escape gives the other inverse-radius limit. If the moving floors also satisfy

$$
\left\|\frac{R_j^2}{R_j^2+r^2}\Psi_j\right\|\longrightarrow0,
\tag{34}
$$

then (28), (30), and (33) prove

$$
\left\|\operatorname{av}_\alpha
\{C_{j,\alpha},B_{j,\alpha}\}\eta_j\right\|
\longrightarrow0.
\tag{35}
$$

This proves the needed moving-floor version instead of inferring it from a fixed-floor diagonal limit.

## Exact source identity before estimation

Keep the right actions in their original order and define

$$
V^{\rm ph}=\operatorname{av}_\alpha C_{{\rm ph},\alpha}\Psi\Gamma_\alpha,
\qquad
V^{\rm can}=\operatorname{av}_\alpha C_\alpha\eta\Gamma_\alpha,
\qquad
Z_V=\operatorname{av}_\alpha Z_\alpha\Psi\Gamma_\alpha.
\tag{36}
$$

The primitive domain makes these vectors well defined, and $FV^{\rm ph}=V^{\rm can}-Z_V$. Their inverse-radius norms are bounded by a rank-independent constant, since $\|C_\alpha\Omega^{-1}\|\le1/\sqrt2$.

The full physical polarization gives $\mathcal L^{\rm ph}(Q_\alpha-q\mathsf R_\alpha)=S^{\rm ph}\mathsf R_\alpha$. It follows directly from $\mathsf B_{\rm ph}\Psi=-i\operatorname{av}_\alpha(Q_\alpha-q\mathsf R_\alpha)C_{{\rm ph},\alpha}\Psi$ that

$$
\boxed{\mathcal L^{\rm ph}\mathsf B_{\rm ph}\Psi=-iS^{\rm ph}V^{\rm ph}.}
\tag{37}
$$

In particular $P_E S^{\rm ph}=0$ at the whole physical atom: its extra factor is $s-q$. This is the exact atom cancellation in (2), not a rank-one subtraction or a gap assumption.

On the canonical side put $g_\alpha=e_\alpha-B_\alpha\eta$. The exact charge equation $T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha$ gives

$$
\mathcal L^{\rm can}\mathsf B_{\rm can}\eta
=-iS^{\rm can}V^{\rm can}
+i\mathcal L^{\rm can}\operatorname{av}_\alpha C_\alpha g_\alpha.
\tag{38}
$$

Let $K_S=F S^{\rm ph}-S^{\rm can}F$. Combining (37)--(38) gives the exact ordered identity

$$
\begin{aligned}
F\mathcal L^{\rm ph}\mathsf B_{\rm ph}\Psi
={}&\mathcal L^{\rm can}\mathsf B_{\rm can}\eta
-iK_SV^{\rm ph}
-i\mathcal L^{\rm can}\operatorname{av}_\alpha C_\alpha e_\alpha\\
&+i\mathcal L^{\rm can}\operatorname{av}_\alpha C_\alpha B_\alpha\eta
+iS^{\rm can}Z_V.
\end{aligned}
\tag{39}
$$

No charge derivative of $Z_V$ occurs. Equations (24) and (27), applied with the inverse-radius bounds in (36), show that

$$
\boxed{
K_SV^{\rm ph}-\mathcal A V^{\rm can}\longrightarrow0
}
\tag{40}
$$

whenever their displayed operator errors tend to zero. Indeed, insert $S^{\rm cov}$ between $F S^{\rm ph}$ and $S^{\rm can}F$, use the weighted Taylor remainder on $FV^{\rm ph}$, and use $\|\mathcal A Z_V\|\le C_N/R$ for the remaining coordinate defect.

The shell factors $\mathcal L^{\rm can}$ have uniformly bounded norm, and $\|S^{\rm can}\|\le C\delta q$. Equations (29) and (35) therefore turn (39) into (6), since

$$
i\operatorname{av}_\alpha C_\alpha B_\alpha\eta
=\frac12\mathsf K_B\eta
+\frac i2\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}\eta.
\tag{41}
$$

The coordinate input in (40) replaces the uncontrolled high-energy angular input. Its uniform inverse-radius bound is exactly the input paid by (24) and (27).

## Simultaneous radius and shell choice

Choose $\delta^{(k)}=1/(k+4)$. For each $k$ choose a fixed increasing $A^{(k)}$ so large that $\delta^{(k)}A^{(k)}\ge k^2$ and that all the finitely many scalar-filter comparison constants needed below, divided by $A^{(k)}$, are at most $1/k$. These are finite constants at this fixed width.

For each fixed $\delta^{(k)}$, both $\Psi_j$ and $X_{j,\delta^{(k)}}$ have the accepted wavelength escape. Choose increasing indices $j_k$ so that, for every $j\ge j_k$,

$$
\begin{aligned}
\|\mathbf1_{\{q_jr\le kC_NA^{(k)}\}}\Psi_j\|&\le1/k,\\
\|\mathbf1_{\{q_jr\le C_NA^{(k)}\}}X_{j,\delta^{(k)}}\|&\le1/k,\\
C_{N,\delta^{(k)}}(A^{(k)}/q_j)^{-1/2}&\le1/k,
\qquad \|a(X)\Psi_j\|\le1/k.
\end{aligned}
\tag{42}
$$

Enlarge $C_N$ once to cover the finite radius-displacement and core-support constants. Increase $j_k$ if necessary to meet the admissible floor and the remaining ordinary filter errors. On $j_k\le j<j_{k+1}$, set

$$
\delta_j=\delta^{(k)},\qquad
A_j=A^{(k)},\qquad
R_j=A^{(k)}/q_j.
\tag{43}
$$

Then (3) holds. Splitting at $r=kC_NR_j$ in (34) bounds that norm by $1/k+C/k^2$, so the moving-floor symmetric defect vanishes. Equation (42) pays (24), and $\delta_jq_jR_j\to\infty$ pays (27). Every error in (39)--(41) tends to zero. This proves (6).

The second line of (42) removes the actual physical core of the analyzed source. It uses escape of the already filtered source, rather than assuming that physical spectral filtering preserves a spatial support or that a small core norm of $\Psi_j$ controls its unfiltered angular image.

## Exterior norm and whole physical atom

For completeness, the accepted ordinary all-form and observation estimates at the moving floor are

$$
\begin{aligned}
\|(TF_R-F_RQ)u\|_{\rm rms}
&\le C_NR^{-3/2}\|H^{1/2}u\|+C_NR^{-1}\|u\|,\\
0\le\|u\|^2-\|F_Ru\|^2
&\le a_R\|H^{1/2}u\|^2+b_R\|u\|^2,
\qquad a_R+b_R=O_N(R^{-1}).
\end{aligned}
\tag{44}
$$

These are the actual analysis and capture estimates, including the core and mixed kernels. The physical source has norm at most $K_N$ and energy support in $[q_j^2(1-2\delta_j),q_j^2(1+2\delta_j)]$. Therefore its norm loss in (44) tends to zero. Since $F_R$ is a contraction,

$$
\|(I-F_R^*F_R)u\|^2
\le\|u\|^2-\|F_Ru\|^2.
\tag{45}
$$

The core norm tends to zero by (42).

Choose a smooth energy cutoff equal to one on $|t-1|\le2\delta$ and supported in $|t-1|<3\delta$. Its product with the full positive-energy polarization has an ordered smooth charge representation analogous to (11), without the extra vanishing factor. Ordinary resolvent intertwining from (44) bounds its analysis defect by

$$
C_{N,\delta}\left(R^{-3/2}+\frac1{qR}\right).
\tag{46}
$$

The choices of $A^{(k)}$ and $j_k$ make (46) tend to zero. On the physical source this smooth cutoff and polarization act as the identity. Consequently

$$
\|(I-I_j^{\rm can}P_j^{\rm can})F_jX_{j,\delta_j}\|
\longrightarrow0.
\tag{47}
$$

No sharp projection is commuted through $F_j$: the hard canonical window in (47) only contains the support of the compared smooth cutoff. The exterior projection commutes with the canonical direct-sum charges. Combining (6), (42), (44)--(47) proves both norm and vector comparisons in (8). Applying the entire physical $P_{E_j}$ to the vector comparison and using the exact cancellation in (37) proves its last assertion.

There is also a controlled projection of the response term on this actual column. The first two terms of $Y_j$ already lie in the canonical resonant polarization and the narrower support of $\chi_{\delta_j}$. Equations (6) and (47) therefore give $\|(I-I_j^{\rm can}P_j^{\rm can})\mathcal A_jV_j^{\rm can}\|\to0$. This is a consequence on the actual coordinate input; $\mathcal A_j$ itself is neither a projection nor an energy-diagonal operator. Its full ordered insertions remain in (6).

Thus the exterior canonical combination in (7) carries precisely whatever norm the actual physical source has. Each occurrence of $B_j$ in that combination still acts on the full coefficient before the final exterior and spectral projections. The argument supplies no reason to drop the first variation or to declare a nonzero localized atom a captured global Ward source.

## Remaining question

The first variation in (14) is the additional connection response required by ordered spectral transport. It is of the same radius order as $\mathsf K_B$ after multiplication by a coordinate. The weighted estimates make both contributions bounded along the selected moving floors; they do not make either contribution, or their sum with the canonical angular term, vanish.

The canonical angular term retains the entire $\eta_j$, including its covariance with the other charge polarizations. The exact free-center conditional mean from [the angular flux theorem](point-resonant-angular-flux.md) therefore does not replace that term. The same theorem's local whole-atom correction, $P_EP^{\rm ph}(g\mathsf B_{\rm ph}\Psi)=\tfrac12P_EP^{\rm ph}(rg'\Psi)$, remains present whenever the input is split by a radial $g$; only the complete source combination has the cancellation used in (37).

Equations (6)--(8) are conditional transport formulas with the full connection response and whole-atom constraint at a common shrinking scale. The contemporaneous fixed-rank gap theorem separately rules out the hypothesized fixed-rank accumulation, pending independent review. Rank-uniform source capture and the original increasing-rank finite-mass question remain open.

## Provenance

The own-unit entry was reread in full for this forward calculation. The accepted complete all-form source, critical connection, fixed-rank angular concentration, primitive domains, point and source wavelength escape, and actual Ward atom cancellation are used at their established scope. The new proof promotes the input weight by radial annuli, transports the ordered extra-charge filter, retains its complete first variation, and chooses the moving floor and shell simultaneously. Focused helpers derived the weighted resolvent closure and the ordered first-variation estimate; the lead supplied the shorter exact source identity and the whole-atom/exterior comparison. The Markdown style skill is applied. Only this new note is written; no other unit, forum action, external source, old-proof audit, shared metadata edit or commit is involved. The new conclusions await independent review.
