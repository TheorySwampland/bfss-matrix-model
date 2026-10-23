# Penalized heat with retained source Gram

Batch 81 continuation: on the capped annulus, the [two-temperature scalar cover](core-balance-temperature-cover.md) and its [actual source transfer](core-balance-temperature-source.md) retain the full Gram at two different heat times without small-ball propagation or volume-overlap costs. Arbitrary spectator environments remain in the operator-norm comparison, while geometric fallback still needs actual capture. The [scalar-balance well](core-scalar-balance-well.md) survives all source-compatible penalties in the scalar upper reference, so a complete genuine joint heat estimate remains necessary.

The balance-penalized heat can retain an actual source without being close to the identity on that source. Scalar spectral Jensen gives a strictly positive Gram lower bound after heat. Combining this lower bound with the unchanged interior wave comparison transfers the source directly to genuine local penalized heat. The earlier sufficient norm-closeness estimate is unnecessary for this transfer.

At time $\beta=\tau d$, a fixed balance penalty costs only a fixed factor in the retained Gram. More generally, an actual balance estimate $B^2=O(d^{-1})$ allows $\kappa_N=o(d)$ while the Gram remains $e^{-o(d)}$. Strictly negative local-heat and propagation exponents would still dominate that loss. The required heat exponents remain unproved. A depleted-covariance version keeps its full covariance and states the additional depletion-error requirement explicitly.

This batch-80 extension uses [the balance-penalized operator](core-balance-penalized-heat.md) and the already proved native endpoint row, coverage and wave comparison in [the pressure source theorem](core-pressure-wave-source-transfer.md). The own-unit entry was reread in full for the batch. No other unit, forum, `AGENTS2.md`, or unchanged certificate was accessed.

## Spectral Jensen on the actual source

Let $\mathscr H_D\ge0$ be the complete doubled native operator on the actual bounded domain $D$, and set

$$
\mathscr H_{\kappa,D}=\mathscr H_D+\kappa B^2\ge0,
\qquad \kappa\ge0.
\tag{1}
$$

Keep the original source $X:\mathscr V\to\mathcal H_D$, including all native factors on which its energy was established. Suppose

$$
\|X\|\le1,\qquad X^*X\ge aI_{\mathscr V},\qquad
q_{\mathscr H_D}[Xf]\le e_N\|f\|^2,\qquad
\|BXf\|^2\le b_N^2\|f\|^2,
\qquad a>0.
\tag{2}
$$

Thus $q_{\mathscr H_{\kappa,D}}[Xf]\le e_{\kappa,N}\|f\|^2$, where

$$
e_{\kappa,N}=e_N+\kappa b_N^2.
\tag{3}
$$

For every $\beta>0$ one has the original-input Gram inequality

$$
\boxed{\quad
X^*e^{-\beta\mathscr H_{\kappa,D}}X
\ge a\exp\left[-\frac{\beta e_{\kappa,N}}a\right]I_{\mathscr V}.
\quad}
\tag{4}
$$

To prove it, take a nonzero $f$ and let $m=\|Xf\|^2$. Scalar Jensen for the spectral measure of $\mathscr H_{\kappa,D}$ in the normalized vector $Xf/\sqrt m$ gives

$$
\|e^{-\beta\mathscr H_{\kappa,D}/2}Xf\|^2
\ge m\exp\left[-\frac{\beta q_{\mathscr H_{\kappa,D}}[Xf]}m\right]
\ge a\|f\|^2e^{-\beta e_{\kappa,N}/a}.
\tag{5}
$$

The last step uses that $m\mapsto m e^{-c/m}$ is increasing for $m>0$, $c\ge0$. A finite form expectation is sufficient. This is scalar spectral Jensen applied separately to each actual input vector; it does not assume an operator-convex compression inequality for the exponential.

## Direct wave transfer

Use the same endpoint geometry as the pressure source theorem: $0<r<\eta$, center set $Y$, $D_y=D\cap B_\eta(y)$, $v=(\eta/r)^{9d}$, and $V_r=\operatorname{vol}B_r$. The coverage must hold on the whole actual native domain:

$$
g_r(x)=\frac1{V_r}\int_Y\mathbf1_{B_r(y)}(x)\,dy\ge\gamma_N>0
\quad\text{for almost every }x\in D.
\tag{6}
$$

Coverage only on the initial source support would not be sufficient after heat spreading. The established enlarged-color-cap construction supplies (6) uniformly on its native domain, with $\gamma_N=1-O(e^{-cN})$.

Let $A$ be the unchanged sharp endpoint analysis, $A^*A=g_r$, and define the two full center-valued heat rows

$$
\begin{aligned}
A_{\beta,\kappa}&=A e^{-\beta\mathscr H_{\kappa,D}/2},\\
(B_{\beta,\kappa}u)(y)
&=V_r^{-1/2}\mathbf1_{B_r(y)\cap D}E_y
 e^{-\beta\mathscr H_{\kappa,D_y}/2}E_y^*u.
\end{aligned}
\tag{7}
$$

The local penalty is the restriction of the same $\kappa B^2$ field. Its potential does not change the principal symbol $-h^2\Delta$. All global and local operators remain nonnegative. The same native wave comparison therefore gives

$$
\boxed{\quad
\|A_{\beta,\kappa}-B_{\beta,\kappa}\|
\le\epsilon_{\rm prop},\qquad
\epsilon_{\rm prop}=(1+\sqrt v)
\operatorname{erfc}\left(\frac{\eta-r}{h\sqrt{2\beta}}\right).
\quad}
\tag{8}
$$

This estimate is independent of the size of the nonnegative potential penalty. It uses the common native boundary and distance to the added ball boundary, exactly as before. No spectral projection is differentiated.

Set

$$
j_{\beta,\kappa}=
\sqrt{a\gamma_N}\exp\left[-\frac{\beta e_{\kappa,N}}{2a}\right].
\tag{9}
$$

Equations (4), (6), and (7) give $\|A_{\beta,\kappa}Xf\|\ge j_{\beta,\kappa}\|f\|$. Subtract only the wave-comparison error in (8), not the difference between heat and the identity. The result is

$$
\boxed{\quad
(B_{\beta,\kappa}X)^*(B_{\beta,\kappa}X)
\ge(j_{\beta,\kappa}-\epsilon_{\rm prop})_+^2I_{\mathscr V}.
\quad}
\tag{10}
$$

All initial labels and center-output covariances remain. In particular, (10) is an operator inequality on the original source space, rather than separate normalization of the center fibers.

## Actual nonuniform heat observation

Define the full local trace and heat weight

$$
Z_{\beta,\kappa}(y)=\operatorname{Tr}e^{-\beta\mathscr H_{\kappa,D_y}},
\qquad
b_{\beta,\kappa}(x)=\frac1{V_r}\int_Y
 Z_{\beta,\kappa}(y)\mathbf1_{B_\eta(y)}(x)\,dy.
\tag{11}
$$

The same local trace estimate as in the pressure source theorem gives $B_{\beta,\kappa}^*B_{\beta,\kappa}\le b_{\beta,\kappa}$ as forms. Hence

$$
\boxed{\quad
X^*b_{\beta,\kappa}X
\ge(j_{\beta,\kappa}-\epsilon_{\rm prop})_+^2I_{\mathscr V}.
\quad}
\tag{12}
$$

This is the actual source-to-local-heat inequality for the penalized reference. It does not require a heat norm-closeness error $\sqrt{\beta e_{\kappa,N}/2}$ to vanish. Additional ordinary children and centers belong to the complete local operator in (11), or require a proved joint comparison. Their heat factors cannot be discarded. If a failed-geometry component has no such local trace bound, it remains as that component of the observation rather than being silently removed.

The stronger nonuniform quantity in (12) can be used directly. The simpler sufficient upper comparison is

$$
b_{\beta,\kappa}\le v\sup_{y\in Y}Z_{\beta,\kappa}(y).
\tag{13}
$$

## Exponential scale

Assume $a\ge a_0>0$, $\gamma_N\ge\gamma_0>0$, the actual mass-order energy $e_N=O(d^{-1}N^{-4/3})$, and the additional actual balance estimate $b_N^2\le C_B/d$. At time $\beta=\tau d$,

$$
\frac{\beta e_{\kappa,N}}a
\le\frac\tau{a_0}\left[O(N^{-4/3})+C_B\kappa_N\right].
\tag{14}
$$

Every fixed $\kappa$ therefore has a fixed positive retained heat Gram. If $\kappa_N=o(d)$, then $j_{\beta,\kappa_N}^2=e^{-o(d)}$ up to bounded prefactors. The large fixed-penalty regime used to improve the free-energy barrier is compatible with this source transfer, even when the sufficient norm-closeness estimate is not small.

For fixed geometry and $\tau$, suppose an actual complete local heat estimate supplies $Z_{\tau d,\kappa_N}(y)\le e^{-\zeta d}$ uniformly on $Y$. Define

$$
c_H=\zeta-9\log(\eta/r),\qquad
c_P=\frac{(\eta-r)^2}{\tau}-9\log(\eta/r).
\tag{15}
$$

Then (13) gives $b_{\tau d,\kappa_N}\le e^{-c_Hd}$ and (8) gives $\epsilon_{\rm prop}\le2e^{-c_Pd/2}$. If $c_H>0$ and $c_P>0$, both upper errors are exponentially smaller than the retained source scale in (14). This contradicts (12) for a nonzero source with $\kappa_N=o(d)$.

More generally, if $\ell=\limsup_N\beta e_{\kappa,N}/(ad)<\infty$, the sufficient conditions are $c_H>\ell$ and $c_P>\ell$. These statements are conditional on the full local heat bound. Neither the unpenalized pressure sign nor the pointwise penalty barrier establishes that bound by itself.

## Depleted covariance without a new energy assumption

Let $R$ be the original ambient contraction with $X=R|_{\mathscr V}$, and let $0\le\mathcal D\le I$ be the original depletion on its input space, with

$$
\Pi_{\mathscr V}\mathcal D\Pi_{\mathscr V}\le\varepsilon_{\rm crit}I_{\mathscr V},
\qquad
C_R=R(I-\mathcal D)R^*.
\tag{16}
$$

No energy or balance bound is assigned to $R\sqrt{I-\mathcal D}|_{\mathscr V}$. Instead $\|(I-\sqrt{I-\mathcal D})\Pi_{\mathscr V}\|\le\sqrt{\varepsilon_{\rm crit}}$, and the global row $A_{\beta,\kappa}$ is a contraction. Combining that bounded comparison with (8) gives

$$
\begin{aligned}
S_{\beta,\kappa}
&=B_{\beta,\kappa}R\sqrt{I-\mathcal D}\Pi_{\mathscr V},\\
S_{\beta,\kappa}^*S_{\beta,\kappa}
&\ge r_{\beta,\kappa}I_{\mathscr V},\qquad
r_{\beta,\kappa}=
\left(j_{\beta,\kappa}-\sqrt{\varepsilon_{\rm crit}}
-\epsilon_{\rm prop}\right)^2>0,
\end{aligned}
\tag{17}
$$

where the expression inside the parentheses must be positive. The propagation error multiplies $\|R\sqrt{I-\mathcal D}\|\le1$; no extra $\sqrt v$ is paid on the depletion term.

Thus the exact complete capacity operator is

$$
\boxed{\quad
\mathcal C_{\beta,\kappa}
=B_{\beta,\kappa}C_RB_{\beta,\kappa}^*,\qquad
\dim\mathscr V\le
N_{[r_{\beta,\kappa},\infty)}(\mathcal C_{\beta,\kappa}).
\quad}
\tag{18}
$$

This keeps every original cross-label block and every cross-center block of the heat row. If its trace is finite, the usual $r_{\beta,\kappa}^{-1}\operatorname{Tr}\mathcal C_{\beta,\kappa}$ bound follows. Since $C_R\le I$, a sufficiently small bound on the operator norm from (11)–(13) is another valid route.

At a subexponentially small retained Gram, the depletion requirement is $\varepsilon_{\rm crit}=o(j_{\beta,\kappa}^2)$, or a quantitative fixed fraction thereof. Merely knowing $\varepsilon_{\rm crit}\to0$ is insufficient when $\kappa_N\to\infty$. An exponential depletion bound would suffice for $\kappa_N=o(d)$; it is not newly asserted here. The undepleted source observation (12) does not need this extra premise.

The new result supplies the missing source integration for the selective balance reference. What remains is an actual estimate of its complete local heat or nonuniform observation that beats the paid geometric propagation and overlap rates, with the near-offset region and fallback retained. The finite-mass point-spectrum question remains unresolved.
