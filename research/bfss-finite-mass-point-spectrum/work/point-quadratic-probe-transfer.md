# Resonance of the actual quadratic position probe

**Batch 79 update.** The [whole-energy-atom reduced response](point-reduced-quadratic-response.md) has squared norm at least order $N^{4/3}$ in the mass window, with a matching lower bound on radius-squared variance. Its centered and fully reduced residuals are kept distinct; relative resonant capture and canonical source defects remain.

## Result and scope

The quadratic Ward primitive of an actual primitive point multiplet is almost entirely in the physical simultaneous resonant polarization and in a narrow relative energy shell. This conclusion has a quantitative version in the original rank-varying mass window and requires no upper position-moment bound.

Suppose $H_N\Psi_N=q_N^2\Psi_N$, the normalized multiplet is primitive, and

$$
\frac{a}{2N}\le q_N^2\le\frac{b}{2N},
\qquad 0<a<b<\infty.
\tag{1}
$$

Put $\rho=(1+r^2)^{1/2}$ and normalize the quadratic probe by

$$
\widetilde F_N=\frac{\rho^2}{2}\Psi_N,
\qquad
v_N=\frac{\widetilde F_N}{\|\widetilde F_N\|}.
\tag{2}
$$

Let $\mathscr P_N^{\rm ph}$ be the physical simultaneous charge projection and let

$$
\mathcal I_{N,\delta}^{\rm ph}
=\mathbf1_{[(1-\delta)q_N,(1+\delta)q_N]}(\sqrt{H_N}),
\qquad 0<\delta<1.
\tag{3}
$$

Then

$$
\boxed{
\|\mathcal I_{N,\delta}^{\rm ph}\mathscr P_N^{\rm ph}v_N\|^2
\ge1-C_{a,b}(16+\delta^{-2})N^{-2/3}.
}
\tag{4}
$$

In particular, one may let $\delta=\delta_N\downarrow0$ provided $\delta_NN^{1/3}\to\infty$. The normalized probe then concentrates in that shrinking relative shell and its simultaneous resonant polarization.

At fixed rank, along a hypothetical point sequence $q_j\downarrow0$, the normalized quadratic primitive also transfers into the actual exterior canonical resonant space: first take the point-sequence limit at a fixed root floor, and then increase the floor. The complete mixed connection remains in the source. This transfers the primitive, not its Ward source: the Ward factor annihilates the physical energy atom, and the size of the primitive outside that atom is still uncontrolled.

This is a seventy-eighth-batch forward derivation. The exact entry was reread in full. Its inputs are the [quadratic Ward identity](point-quadratic-ward-resonance.md), [whole-low-window inverse moments](low-window-radial-bound.md), [fixed-rank wavelength escape](stopped-wavelength-escape.md), [weighted Hardy estimate](point-weighted-hardy-escape.md), [weighted actual allocation](physical-charge-form-envelope.md), and the original [all-form observation estimate](compatible-form-comparison.md). One focused helper derived the transfer bounds. No other helper, external source, forum, numerical calculation or unchanged-proof audit was used. The finite-mass existence problem remains open.

## A normalized radial probe remains an approximate point multiplet

Use the normalized column norm and write

$$
Q_\alpha\Psi=q\Psi\Gamma_\alpha,
\qquad \|\Psi\|=1.
\tag{5}
$$

For a fixed $\beta\ge0$, define

$$
Z_\beta=\|\rho^\beta\Psi\|,
\qquad
v_\beta=Z_\beta^{-1}\rho^\beta\Psi,
\qquad
b_\Psi=\|\rho^{-1}\Psi\|.
\tag{6}
$$

The required polynomial moments and charge domains are automatic for primitive points by the accepted Schwartz theorem. The argument applies to any other point vector whenever these displayed domains hold.

There is a useful monotonicity estimate. Under the scalar probability measure given by the column norm density, $\rho^{2\beta}$ is increasing in $r$ and $\rho^{-2}$ is decreasing. Their covariance is nonpositive. Hence

$$
\boxed{
\|\rho^{-1}v_\beta\|^2
=\frac{\langle\rho^{2\beta-2}\rangle}
{\langle\rho^{2\beta}\rangle}
\le\langle\rho^{-2}\rangle=b_\Psi^2.
}
\tag{7}
$$

For example, this follows by integrating $(\rho(x)^{2\beta}-\rho(y)^{2\beta})(\rho(x)^{-2}-\rho(y)^{-2})\le0$ against two copies of that probability measure.

The actual physical charge residual is exactly

$$
\begin{aligned}
s_{\alpha,\beta}
&=(Q_\alpha-q\mathsf R_\alpha)v_\beta
=Z_\beta^{-1}[Q_\alpha,\rho^\beta]\Psi,\\
d_\beta^2:=\|s_\beta\|_{\rm rms}^2
&=\frac{\beta^2}{2}
\frac{\langle r^2\rho^{2\beta-4}\rangle}
{\langle\rho^{2\beta}\rangle}
\le\frac{\beta^2}{2}b_\Psi^2,
\end{aligned}
\tag{8}
$$

where $\mathsf R_\alpha U=U\Gamma_\alpha$. The scalar symbol has squared norm $|\nabla f|^2/2$. The real-multiplier energy identity also gives the exact mean energy

$$
\boxed{
\|Q_\alpha v_\beta\|^2=q^2+d_\beta^2.
}
\tag{9}
$$

This identity uses the original point equation and a real multiplier; no uncontrolled charge-residual cross term is estimated separately.

For the regularized quadratic probe in (2), $\beta=2$ and

$$
\|\widetilde F\|^2=\frac{m_4+2m_2+1}{4},
\qquad
 d_2^2=\frac{2m_2}{m_4+2m_2+1},
\qquad m_k=\langle r^k\rangle.
\tag{10}
$$

For the unregularized probe $F=r^2\Psi/2$, the corresponding formula is $d^2=2m_2/m_4$. Both are exact. Regularization makes (7)--(8) directly applicable with the bounded inverse radius.

## Physical shell and polarization

On positive physical energy, use the exact projection

$$
\mathscr P^{\rm ph}
=\mathbf1_{(0,\infty)}(H)
\prod_{\alpha=1}^{16}
\frac{I+Q_\alpha H^{-1/2}\mathsf R_\alpha}{2}.
\tag{11}
$$

The factors commute by the Clifford relations. The projection is zero on the physical zero eigenspace. With $s=\sqrt H$, the simultaneous normal operator has the bounds

$$
\operatorname{av}_\alpha(Q_\alpha-q\mathsf R_\alpha)^2
\ge(s-q)^2,
\qquad
\operatorname{av}_\alpha(Q_\alpha-q\mathsf R_\alpha)^2
\ge\frac{(s+q)^2}{16}(I-\mathscr P^{\rm ph}).
\tag{12}
$$

At the zero atom its left side is $q^2$, so the second inequality remains valid with the stated convention. Applying (12) to $v_\beta$ gives

$$
\begin{aligned}
\|(s-q)v_\beta\|&\le d_\beta,\\
\|(I-\mathscr P^{\rm ph})v_\beta\|
&\le4d_\beta/q,\\
\|\mathbf1_{\{|s/q-1|>\delta\}}v_\beta\|
&\le d_\beta/(\delta q).
\end{aligned}
\tag{13}
$$

The shell and polarization projections commute. Thus

$$
\boxed{
\|\mathcal I_{q,\delta}^{\rm ph}\mathscr P^{\rm ph}v_\beta\|^2
\ge1-(16+\delta^{-2})\frac{d_\beta^2}{q^2}.
}
\tag{14}
$$

This statement retains the complete physical spectral measure, including singular continuous spectrum. It is not a pointwise statement about generalized eigenfunctions.

## Quantitative consequence in the mass window

The accepted inverse-moment theorem for the entire physical low window gives

$$
\|r^{-1}\mathbf1_{[0,b/(2N)]}(H_N)\|
\le C_b\mathfrak s_N^{-1},
\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}\asymp N^{5/6}.
\tag{15}
$$

Since $\rho^{-1}\le r^{-1}$, equations (1), (8) and (15) imply

$$
\boxed{
\frac{d_{\beta,N}^2}{q_N^2}
\le C_{a,b}\beta^2N^{-2/3}.
}
\tag{16}
$$

This is uniform in the chosen normalized point multiplet and its positive position moments. It applies to every fixed $\beta$ whose probe is in the stated domain; in particular it applies to the quadratic Ward primitive. Substitution in (14) proves (4). The more general conclusion is the same estimate with a factor $\beta^2$.

The probe's relative mean-energy shift is also explicit:

$$
\frac{\langle v_{\beta,N},H_Nv_{\beta,N}\rangle-q_N^2}{q_N^2}
=\frac{d_{\beta,N}^2}{q_N^2}
\le C_{a,b}\beta^2N^{-2/3}.
\tag{17}
$$

Thus large positive position moments do not, after normalization, necessarily move this actual probe to large physical energies. This conclusion concerns a specific multiplication of an actual point vector. It does not apply to an arbitrary vector with the same position norm.

## Actual exterior canonical transfer at a fixed rank

Now fix $N$ and a primitive point sequence $q_j\downarrow0$. The preceding fixed-rank theorem gives

$$
b_j:=\|\rho^{-1}\Psi_j\|=o(q_j).
\tag{18}
$$

For the normalized probe $v_j=v_{\beta,j}$, (7)--(9) give $\|\rho^{-1}v_j\|\le b_j$, $d_j=o(q_j)$, and $\|Qv_j\|^2=q_j^2+d_j^2$.

Let $F_R$ be the actual one-refinement analysis at an admissible fixed floor $R$, including its physical core. Put $\eta_{Rj}=J_{\rm ext}F_Rv_j$. The complete exterior equation is

$$
(T_\alpha-q_j\mathsf R_\alpha)\eta_{Rj}=h_{\alpha,Rj},
\tag{19}
$$

with the exact ordered source

$$
\boxed{
h_{\alpha,Rj}=J_{\rm ext}\left[
F_Rs_{\alpha,j}
+\bigl((T_\alpha+B_{R,\alpha})F_R-F_RQ_\alpha\bigr)v_j
-B_{R,\alpha}F_Rv_j
\right].
}
\tag{20}
$$

Every component of $F_Rv_j$ remains on the right of $B_R$. In an auxiliary-refinement realization its correction retains $B_{\rm aux}+HB_0H^*$ and the corresponding intrinsic discard feedback. No separately chosen physical or canonical projection is moved through these kernels.

The probe need not lie in a physical spectral interval, so a filtered point-source bound is not applied to it. Instead, the weighted all-form allocation gives directly

$$
\|(T F_R-F_RQ)v_j\|_{\rm rms}
\le\kappa_R\|Qv_j\|+C_N\|\rho^{-1}v_j\|,
\qquad \kappa_R\longrightarrow0.
\tag{21}
$$

Consequently, writing $\varepsilon_j=d_j/q_j$,

$$
\tau_{Rj}:=\frac{\|h_{Rj}\|_{\rm rms}}{q_j}
\le\varepsilon_j+\kappa_R\sqrt{1+\varepsilon_j^2}
+C_N\frac{b_j}{q_j},
\qquad
\limsup_j\tau_{Rj}\le\kappa_R.
\tag{22}
$$

The accepted all-form observation bound supplies constants $a_R,b_R^{\rm obs}$ with $b_R^{\rm obs}\to0$ and

$$
\|F_Rv_j\|^2
\ge1-a_R(q_j^2+d_j^2)-b_R^{\rm obs}.
\tag{23}
$$

The physical core lies in a fixed ball at this fixed $R$. Its norm is at most $C_R\|\rho^{-1}v_j\|\le C_Rb_j$, so

$$
\|\eta_{Rj}\|^2
\ge1-a_R(q_j^2+d_j^2)-b_R^{\rm obs}-C_R^2b_j^2.
\tag{24}
$$

Let $\mathcal I_{j,\delta}^{\rm can}$ select $|\sqrt{\mathscr H}/q_j-1|\le\delta$ for the exterior canonical Hamiltonian, and let $\mathscr P^{\rm can}$ be its simultaneous right/left charge projection. Apply (12) to the actual canonical equation (19). Equations (22)--(24) imply

$$
\boxed{
\liminf_j
\|\mathcal I_{j,\delta}^{\rm can}\mathscr P^{\rm can}\eta_{Rj}\|^2
\ge1-b_R^{\rm obs}-(16+\delta^{-2})\kappa_R^2.
}
\tag{25}
$$

The physical projection may be inserted before analysis with a controlled error: by (13) and contractivity,

$$
\|F_R\mathscr P_j^{\rm ph}v_j-F_Rv_j\|
\le4\varepsilon_j\longrightarrow0.
\tag{26}
$$

Therefore, for the normalized quadratic primitive,

$$
\boxed{
\lim_{R\to\infty}\liminf_{j\to\infty}
\frac{
\|\mathcal I_{j,\delta}^{\rm can}\mathscr P^{\rm can}
J_{\rm ext}F_R\mathscr P_j^{\rm ph}\widetilde F_j\|
}{\|\widetilde F_j\|}=1.
}
\tag{27}
$$

The two projections in (27) act on different Hilbert spaces and are not identified. The order of limits is essential. This fixed-rank transfer does not establish a rank-uniform exterior capture in (1): the root floor and the core bound in (24) have rank-dependent costs.

## The physical atom remains an obstruction to source transfer

The regularization in (2) changes the original Ward primitive only by $\Psi/2$. It leaves its exact source unchanged:

$$
\boxed{
W=\frac{(H-q^2)^2}{3(\sqrt H+q)}
\mathscr P^{\rm ph}\widetilde F.
}
\tag{28}
$$

The factor in (28) annihilates the entire physical energy atom $P_{q^2}$. Thus the relevant primitive for $W$ is

$$
\mathscr P^{\rm ph}(I-P_{q^2})\widetilde F,
\tag{29}
$$

whose norm relative to $\|\widetilde F\|$ is not bounded below here. Indeed adding any scalar multiple of $\Psi$ to the primitive leaves $W$ unchanged while changing its unreduced norm. A lower bound for (27) cannot by itself give a lower bound for the canonical image of $W$ or its component in a shrinking stopped band.

The rank-varying conclusion (4) and the actual fixed-rank bridge (27) are therefore statements about the quadratic response primitive. To use the physical Ward double zero in the original canonical source problem still requires control of the primitive outside the physical energy atom and of the corresponding ordered charge/Hamiltonian transfer defects. Neither a positive point gap at ranks two and three nor the present resonance concentration supplies those missing estimates.
