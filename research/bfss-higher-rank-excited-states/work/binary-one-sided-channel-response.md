# Binary one-sided channel response

Date: 2026-10-20. Batch: 065. Status: an actual positive-time correlation bound for the unchanged original source and its completed late bright detector, obtained from the existing four-history terminal construction. It controls one long-time half of a fixed-width spectral filter and one resolvent tail. The opposite time half and the full spectral jump remain uncontrolled by this argument. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full; no unchanged coefficient certificate was rerun.

## Result

Keep the original normalized physical source $s_h$ of [principal radiation](binary-principal-radiation-tensor.md), including its physical ordinary type, conjugation sign, full Clifford module, original envelope, finite-tube output cutoff and zero extension. Write

$$
U_h(t)=e^{-itH_h/h},
\qquad
\xi_h=W_h\alpha_h,
\qquad
\|\xi_h\|=\|\alpha_h\|=1,
\tag{1}
$$

for the exact completed late bright detector of [the local window construction](binary-mesoscopic-radiation-window.md#completed-detector). Time zero in the detector construction is its outgoing late section, whereas time zero for $s_h$ remains the original source section. These clocks are related explicitly below.

There is a fixed $T>0$, independent of sufficiently small $h$, such that

$$
\boxed{
\left|\langle U_h(t)\xi_h,s_h\rangle\right|
\le \frac{Ch^5}{1+t},
\qquad t\ge T .
}
\tag{2}
$$

This is a bound for the actual completed channel vector paired with the original physical source. It retains all four source histories. It neither replaces the evolving detector by its bare leading column nor asserts a bound for the negative-time correlation.

The compact-support convention in this statement is the physical output cutoff followed by zero extension. If a convention applies an additional full-space smooth spectral filter after extension, the corresponding separated-support locality tail must be retained. Such a filter does not preserve compact support. An arbitrary-order tail $C_{N,P}h^N(1+t)^{-P}$ from the existing locality construction can be added to the right side before choosing fixed $N,P$ large enough to absorb it.

## Future comparison

Use the five physical reconstructions and four retained histories from [fifth-order comparison](binary-fifth-order-comparison.md), with the terminal replacement from [terminal channel completion](binary-terminal-channel-completion.md):

$$
\begin{aligned}
v_h(t)&=\sum_{i=0}^{4}J_i(t)u_i(t),\\
v_h^\sharp(t)&=\sum_{i=0}^{3}J_i(t)u_i(t)+W_hu_4(t),\\
\mathcal F_h^\sharp(t)&=(H_h-ih\partial_t)v_h^\sharp(t),\\
\|\mathcal F_h^\sharp(t)\|&\le Ch^6(1+t)^{-3},\\
\|v_h^\sharp(t)-v_h(t)\|&\le Ch^5(1+t)^{-1}.
\end{aligned}
\tag{3}
$$

The source cutoffs, successive fixed energy windows, physical collar terms and complete coefficient integrals remain those of that construction. If the outgoing coefficient is normalized, all $u_i$, $v_h$, $v_h^\sharp$ and the defect in (3) are divided by the same bounded normalization factor. This changes no support or estimate and makes their asymptotic coefficient exactly $\alpha_h$ in (1).

The endpoint identity in the terminal construction holds from any future time:

$$
U_h(t)\xi_h-v_h^\sharp(t)
=\frac{i}{h}\int_t^\infty
U_h(t-\sigma)\mathcal F_h^\sharp(\sigma)\,d\sigma .
\tag{4}
$$

Indeed, differentiate $U_h(-t)v_h^\sharp(t)$ and use its established limit $W_h\alpha_h=\xi_h$. Equation (3) therefore gives

$$
\boxed{
\|U_h(t)\xi_h-v_h^\sharp(t)\|
\le Ch^5(1+t)^{-2}.
}
\tag{5}
$$

This future Cook estimate uses the asymptotic coefficient already belonging to the same four-history construction. It does not assume that an arbitrary asymptotic coefficient is captured after backward propagation.

The local physical output cutoffs in every $J_i(t)$ lie in captured outgoing boxes whose outer radii are bounded below by $c(1+t)$. The original zero-extended finite-tube source lies in a fixed compact physical set. The support separation consequently gives, for a sufficiently large fixed $T$,

$$
\langle v_h(t),s_h\rangle=0,
\qquad t\ge T.
\tag{6}
$$

All gauge, rotation and permutation copies retain this radial separation. The exact filtered child evolution inside each column does not remove its physical output cutoff. Conversely, the nonlocal terminal term $W_hu_4(t)$ is not assigned that cutoff: it is estimated by the last line of (3). The physical localization and zero-extension order are those of [Sylvester locality](binary-sylvester-locality.md#physical-localization).

Combining (3), (5) and (6), with $\|s_h\|=1$, yields

$$
\begin{aligned}
|\langle U_h(t)\xi_h,s_h\rangle|
&\le
\|U_h(t)\xi_h-v_h^\sharp(t)\|
+\|v_h^\sharp(t)-v_h(t)\|\\
&\le Ch^5\bigl((1+t)^{-2}+(1+t)^{-1}\bigr),
\end{aligned}
\tag{7}
$$

which proves (2). If a post-extension filter is present, replace (6) by its separated-support locality estimate and carry that additional term through (7).

## Fixed-width spectral filter

The late source field and its correlation are

$$
u_{f,h}=U_h(t_f)s_h,
\qquad
C_{f,h}(\tau)=\langle U_h(\tau)\xi_h,u_{f,h}\rangle.
\tag{8}
$$

Unitarity gives the exact clock relation

$$
C_{f,h}(\tau)
=\langle U_h(\tau-t_f)\xi_h,s_h\rangle .
\tag{9}
$$

Thus (2) controls $\tau\ge T+t_f$. It does not control the opposite long half of this correlation.

Fix $C>0$ and a real $f\in C_c^\infty(\mathbb R)$, and put

$$
f_{c,h}(E)=f\!\left(\frac{E-E_c}{Ch}\right),
\qquad
\widehat f(\sigma)=\int e^{-i\sigma x}f(x)\,dx.
\tag{10}
$$

For a nonnegative $f$ supported in $[-1,1]$, this is an observing filter inside a window of width $2Ch$. Exact functional calculus gives

$$
\langle f_{c,h}(H_h)\xi_h,u_{f,h}\rangle
=\frac{C}{2\pi}\int_{\mathbb R}
\widehat f(C\tau)e^{-i\tau E_c/h}C_{f,h}(\tau)\,d\tau .
\tag{11}
$$

Its positive long-time part satisfies

$$
\begin{aligned}
\left|
\frac{C}{2\pi}\int_{T+t_f}^{\infty}
\widehat f(C\tau)e^{-i\tau E_c/h}C_{f,h}(\tau)\,d\tau
\right|
&\le
C_fh^5\int_{T+t_f}^{\infty}
\frac{C|\widehat f(C\tau)|}{1+\tau-t_f}\,d\tau\\
&\le C_{f,C,T,t_f}h^5.
\end{aligned}
\tag{12}
$$

All constants are independent of $h$ and of the phase $E_c$. This improves the use of unitarity alone on this half of the fixed-$Ch$ filter. The opposite long-time half is still paired with the complete original field, including the intact triangle. The finite middle interval in (11) is also retained; its portions outside the established local flowbox are not evaluated here.

The first-emission overlap expected from the local bright profile at width $Ch$ has size $h^3$. Equation (12) is smaller than that scale, but a lower bound for the complete expression in (11) still requires control of its remaining pieces. In particular (12) does not itself prove fixed-$Ch$ radiation.

## Resolvent tail

Use inner products antilinear in the first variable and define the finite complex spectral measure

$$
m_h(dE)=\langle\xi_h,E_{H_h}(dE)s_h\rangle,
\qquad
C_h(t)=\langle U_h(t)\xi_h,s_h\rangle
=\int e^{itE/h}\,m_h(dE).
\tag{13}
$$

For every $\eta>0$, the exact lower-half-plane resolvent matrix element is

$$
\boxed{
\langle\xi_h,(H_h-E_c+i\eta)^{-1}s_h\rangle
=\frac1{ih}\int_0^\infty
e^{-itE_c/h-\eta t/h}C_h(t)\,dt .
}
\tag{14}
$$

The sign follows directly by integrating
$e^{it(E-E_c)/h-\eta t/h}$; the scalar result is $(E-E_c+i\eta)^{-1}$.

Only the tail after the fixed time $T$ is estimated. Equation (2) gives

$$
\begin{aligned}
\left|
\frac1{ih}\int_T^\infty
e^{-itE_c/h-\eta t/h}C_h(t)\,dt
\right|
&\le Ch^4\int_T^\infty
\frac{e^{-\eta t/h}}{1+t}\,dt\\
&\le
\boxed{Ch^4\left[1+\log_+\!\left(\frac h\eta\right)\right]} .
\end{aligned}
\tag{15}
$$

Here $\log_+x=\max\{0,\log x\}$. For any fixed polynomial resolution $\eta=h^M$, this is $O_M(h^4[1+\log(1/h)])$; for $\eta\asymp h$ it is $O(h^4)$. No estimate of the integral over $[0,T]$ is replaced by (15).

The opposite boundary value has the negative-time representation and is not bounded by this calculation. Equation (15) is neither a nonzero lower bound for the complete matrix element in (14) nor an estimate of the full spectral jump. Passing $\eta\downarrow0$ at fixed $h$ is also not justified by its logarithmically growing absolute bound.

## Finite shifted detector

Exact time shifts preserve the reducing channel, but they do not produce independent detector rows at one energy. For finite coefficients $c_j$ and real shifts $\tau_j$, put

$$
\xi_{c,h}=\sum_{j=1}^{m}c_jU_h(\tau_j)\xi_h,
\qquad
p_h(E)=\sum_{j=1}^{m}c_je^{-i\tau_jE/h}.
\tag{16}
$$

Exact intertwining gives

$$
\xi_{c,h}=W_hp_h(K_h)\alpha_h,
\qquad
d\langle\xi_{c,h},E_{H_h}(E)s_h\rangle
=\overline{p_h(E)}\,m_h(dE).
\tag{17}
$$

The same scalar multiplier acts on every fixed physical component of the original field. For example, decompose the late field as in [the local window construction](binary-mesoscopic-radiation-window.md#completed-detector),

$$
u_{f,h}=b_vh^{5/2}d_h+e_h+w_h,
\qquad
\|e_h\|\le Ch^{17/6},
\tag{18}
$$

with the intact triangle retained in $w_h$. Any chosen actual intact-triangle piece of this fixed finite-time field acquires exactly the same multiplier in (17) as the first $P$ emission. At one energy, cancelling a nonzero intact-triangle cross-density by this scalar multiplier also cancels the first-emission cross-density there.

There is a stronger exact statement for cancellation throughout a window. On the fixed reducing channel, the free outer momentum and its nonglancing support give an absolutely continuous energy representation of
$K_h=A_h+p_y^2/2$. Hence the cross-measure of $\xi_h$ with any physical vector is absolutely continuous. After equal shifts have been combined, a nontrivial finite exponential polynomial $p_h$ has only isolated real zeros. Therefore

$$
\overline{p_h}\,m_{T,h}|_I=0
\quad\Longrightarrow\quad
m_{T,h}|_I=0
\tag{19}
$$

for the actual intact-triangle cross-measure on an interval $I$. If $p_h$ is identically zero, the combined detector vanishes. Likewise $p_h(K_h)$ cannot annihilate a nonzero channel vector supported in that interval. This concerns exact cancellation of a measure or vector, not cancellation of one scalar window integral.

Cancelling only a window integral is algebraically weaker and would require new source-specific information. For two shifts, define

$$
T_j=\int_I e^{i\tau_jE/h}\,m_{T,h}(dE),
\qquad
P_j=\int_I e^{i\tau_jE/h}\,m_{P,h}(dE).
\tag{20}
$$

After cancelling the $T$ row, the remaining $P$ signal depends on the determinant $P_1T_2-P_2T_1$ and on the size of the cancellation coefficients. Neither is controlled by the known finite-time separation. At a single energy the two rows are proportional, so this determinant is identically zero.

## Remaining return

The intact-triangle geometry supplies a child collision, not a return phase. In [the actual complementary-field calculation](binary-uncaptured-cap-interference.md#later-regular-limitation),

$$
a''=-\frac a{\sqrt{a^2+z^2}}-1\le-1
\tag{21}
$$

forces the central intact triangle to reach a child collision by $t\le\sqrt{2a_0}$ while its outer separation remains positive at the chosen large fixed speed. Continuation of that regular occupation column through the collision requires additional physical analysis. The first late $P$ switch occurs earlier at $V_T=V_P$, preserving the original total-energy profile. Collision versus outer escape does not supply disjoint spectral frequencies or a finite-dimensional return law.

The relevant cross-spectral measure is conserved under simultaneous physical propagation:

$$
\langle U_h(t)\xi_h,E_{H_h}(I)U_h(t)w_h\rangle
=\langle\xi_h,E_{H_h}(I)w_h\rangle.
\tag{22}
$$

Spatial separation after propagating both fields does not estimate this projected pairing. Nor is a selected Cartan-color coordinate a conserved quantum number of the full interacting Hamiltonian: the complete Yukawa and internal transport terms change those decorations. The physical ordinary type and conjugation sign remain retained, but no additional reducing projector onto the selected Cartan column is assumed.

The new bound is therefore one-sided: the complete four-history construction makes the far positive-time detector/source correlation $O(h^5/(1+t))$. The negative-time half still needs an actual return estimate for the unchanged source. The geometric scalar $g$ in the separate complete late-tensor rank calculation remains an independent open coefficient; no value or cancellation of $g$ enters this result.
