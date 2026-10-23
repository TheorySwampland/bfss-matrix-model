# Two-temperature balance source

The finite thermal-balance cover can be applied to the actual native source with its full Gram and covariance. Its two scalar cutoffs cost only $O(h^2)$ in the complete form. A single direct-sum spectral Jensen argument retains the source after the two different heat times; neither branch needs an individual Gram lower bound. This avoids the propagation and volume-overlap costs of a cover by small matrix-coordinate balls.

The result reduces exclusion on the covered native factor to its two genuine joint penalized heat norms. Arbitrary spectator and label correlations can be retained through an identity on the environment, using an operator-norm bound rather than taking its trace. A geometric fallback outside the covered native region is a different matter and remains explicit. The finite-Fock deficit alone does not establish the required joint heat bounds; the separate scalar-balance well shows why replacing those bounds by the available scalar upper reference can fail.

This is a batch-81 extension. The own-unit entry was reread in full. The new source argument uses the complete scalar construction in [the temperature cover](core-balance-temperature-cover.md), the actual balance premise in [the penalized heat reference](core-balance-penalized-heat.md), and the scalar spectral Jensen mechanism in [the preceding source bridge](core-penalized-source-wave-bridge.md). No other unit, forum, `AGENTS2.md`, or unchanged certificate was accessed.

## Native factor and scalar cover

Let $D$ be the actual bounded capped-annulus domain in the complete native matrix-coordinate space, with the full Clifford factor retained. Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\mathscr H_D=-h^2\Delta_D+2U+2\Phi\ge0,
\qquad B=\Phi+2U,\qquad
\mathscr H_{\kappa,D}=\mathscr H_D+\kappa B^2.
\tag{1}
$$

The cap, annulus, frequency normalization and scalar Lipschitz bounds are those in (2) and (18)–(20) of the temperature-cover note. Fix its two temperatures $0<\tau_1<\tau_2$, thermal means $m_i$, positive separation $\Delta$, and real scalar cutoffs $\chi_i$. In particular,

$$
\chi_1^2+\chi_2^2=1\quad\text{on }D,\qquad
\sum_i|\nabla\chi_i|^2\le C_\chi,\qquad
\operatorname{supp}\chi_i\subset D_i,
\qquad
D_i=D\cap\{|m_i|>\Delta/8\},
\tag{2}
$$

where support inclusion is understood relative to the original native boundary, and each cutoff has a positive buffer from the added boundary. One can take $C_\chi=C L_m^2/\Delta^2$, independent of rank and penalty strength. The genuine local operator is

$$
\mathscr H_{\kappa,i}=\mathscr H_{D_i}+\kappa B^2\ge0,
\qquad \beta_i=\tau_i d,
\qquad
W u=(\chi_1u,\chi_2u).
\tag{3}
$$

The restrictions of $B$ in (3) are the same multiplication field. Since the scalar cutoffs vanish near the added boundary, they map the original native form domain into the two genuine Dirichlet form domains. The row $W$ is an isometry. It is not a replacement of the source covariance by two independent states.

## Full scalar form allocation

For every actual native form vector $u$, the scalar IMS identity is exact:

$$
\boxed{\quad
\sum_{i=1}^2q_{\mathscr H_{\kappa,i}}[\chi_i u]
=q_{\mathscr H_{\kappa,D}}[u]
+h^2\int_D\sum_i|\nabla\chi_i|^2|u|^2.
\quad}
\tag{4}
$$

The complete matrix potential commutes with the cutoffs. Thus the balance moment is also preserved exactly:

$$
\sum_i\|B\chi_i u\|^2=\|Bu\|^2.
\tag{5}
$$

There is no $\kappa$-dependent derivative error and no derivative of a changing fermion projection. The identity follows on the compact native core and passes to closure; the bounded-domain potential makes this the usual scalar product-rule passage on the original form domain.

Let $X:\mathscr V\to\mathcal H_D\otimes\mathcal R$ be an actual source, possibly correlated with an arbitrary environment. The native operators in the following assumptions act as the identity on $\mathcal R$:

$$
\|X\|\le1,\qquad X^*X\ge gI_{\mathscr V},\qquad
q_{\mathscr H_D\otimes I}[Xf]\le e_N\|f\|^2,\qquad
\|(B\otimes I)Xf\|^2\le b_N^2\|f\|^2,
\qquad g>0.
\tag{6}
$$

These are statements about the original row. In particular the balance bound must already have been established on this factor. An arbitrary returned child with only low complete energy is not silently assigned it.

Equations (4)–(6) give, with $W$ tensored by the environment identity,

$$
(WX)^*(WX)=X^*X\ge gI,
\qquad
q_{\oplus_i\mathscr H_{\kappa,i}\otimes I}[WXf]
\le\epsilon_{\kappa,N}\|f\|^2,
\qquad
\epsilon_{\kappa,N}=e_N+\kappa b_N^2+C_\chi h^2.
\tag{7}
$$

No lower bound on $X^*\chi_i^2X$ is required for either separate branch.

## Different times in one Jensen comparison

On the two-row output define the single nonnegative operator

$$
\mathscr L_\kappa=
\left(\beta_1\mathscr H_{\kappa,1}\right)
\oplus\left(\beta_2\mathscr H_{\kappa,2}\right),
\qquad
T_\kappa=e^{-\mathscr L_\kappa/2}W,
\qquad
\beta_{\max}=\tau_2d.
\tag{8}
$$

Both definitions extend by the identity on $\mathcal R$. The operator $T_\kappa$ is a contraction, since $W$ is isometric and both heat factors are contractions. The complete original-space Gram satisfies

$$
\boxed{\quad
(T_\kappa X)^*(T_\kappa X)
\ge j_N^2I_{\mathscr V},\qquad
j_N^2=g\exp\left[-\frac{\beta_{\max}\epsilon_{\kappa,N}}g\right].
\quad}
\tag{9}
$$

Indeed $q_{\mathscr L_\kappa}[WXf]\le\beta_{\max}\epsilon_{\kappa,N}\|f\|^2$, and scalar spectral Jensen applies once to the spectral measure of $\mathscr L_\kappa$ in the complete vector $WXf$. The increasing function $m e^{-c/m}$ then supplies the lower norm $g$, exactly as in the preceding source bridge. This proof neither normalizes small branches separately nor replaces their actual cross covariance.

If $g\ge g_0>0$ and the available native estimates are

$$
e_N=o(1),\qquad
b_N^2\le C_B/d,\qquad \kappa_N=o(d),
\tag{10}
$$

then

$$
\frac{\beta_{\max}\epsilon_{\kappa,N}}g
\le\frac{\tau_2}{g_0}
\left[d e_N+C_B\kappa_N+C_\chi/d\right]=o(d).
\tag{11}
$$

Thus $j_N^2=e^{-o(d)}$ up to bounded factors. At the stronger actual mass-order bound $e_N=O(d^{-1}N^{-4/3})$, a fixed penalty retains a fixed positive factor. More generally (9) remains valid with the actual $e_N,b_N^2,g$ whenever (10) is not available.

## Complete joint heat target

Let

$$
Z_{\kappa,i}=\operatorname{Tr}_{\mathcal H_{D_i}}
 e^{-\beta_i\mathscr H_{\kappa,i}},
\qquad
\zeta_N=\max_{i=1,2}Z_{\kappa,i}.
\tag{12}
$$

These are the genuine complete heat traces on the native factors, including all their matrix coordinates and fermions. They are finite on the bounded domains. The trace dominates each heat operator norm, so for every $u\in\mathcal H_D\otimes\mathcal R$,

$$
\begin{aligned}
\|(T_\kappa\otimes I_{\mathcal R})u\|^2
&\le\sum_i Z_{\kappa,i}\|(\chi_i\otimes I)u\|^2\\
&\le\zeta_N\|u\|^2.
\end{aligned}
\tag{13}
$$

This bound does not trace over the environment. It is valid for an infinite-dimensional sibling, spectator or continuous-label factor, and on a physical total-Gauss subspace embedded in that ambient tensor product. It requires the factorwise operator and actual energy assumptions (6); an interacting term cannot be dropped unless the established return has supplied those assumptions.

Combining (9) and (13), any nonzero source must obey

$$
\boxed{\qquad
\zeta_N\ge j_N^2.
\qquad}
\tag{14}
$$

Accordingly, a bound $Z_{\kappa_N,i}\le e^{-cd}$ for both branches, with fixed $c>0$, would exclude the source under (10). There is no small-ball propagation error or exponentially large overlap factor in this finite scalar cover. The two full joint heat estimates themselves remain to be proved.

If such a negative heat bound is established, it also has a direct form consequence: $Z_{\kappa,i}\le e^{-c_i d}$ implies $\mathscr H_{\kappa,i}\ge(c_i/\tau_i)I$. Applying (4) then gives

$$
\mathscr H_{\kappa,D}\ge
\min_i(c_i/\tau_i)-C_\chi h^2.
\tag{15}
$$

This conditional global penalized gap is consistent with the source contradiction in (14). It is not asserted merely from the finite-Fock concentration estimate.

## What the finite-Fock deficit does and does not pay

Let the unpenalized scalar reference on $D_i$ be

$$
\mathcal S_i=
\operatorname{Tr}_B
\exp[-\beta_iH_{B,D_i}+F_0(\beta_i;y)],
\qquad F_0(\beta_i;y)=\log\operatorname{tr}_{\mathcal F}e^{-2\beta_i\Phi(y)}.
\tag{16}
$$

The exact two-temperature finite-Fock estimate in (24) of the cover note and the valid scalar heat comparison give

$$
\boxed{\quad
Z_{\kappa,i}\le\mathcal Z_{\kappa,i}
\le2e^{-c_i^{\rm F}d}\mathcal S_i,
\qquad
c_i^{\rm F}=
\frac{\tau_i\kappa\Delta^2}
{64(1+\sqrt{8\tau_i\kappa}\,x_+)^2}.
\quad}
\tag{17}
$$

Here $\mathcal Z_{\kappa,i}$ is the full scalarized penalized trace, with its moving field inside the original scalar kinetic exponential. Thus upper bounds $d^{-1}\log\mathcal S_i<c_i^{\rm F}$ with a uniform positive margin would suffice for (14), but are not supplied by the concentration argument.

The separate [scalar-balance well](core-scalar-balance-well.md) gives a stronger warning at the actual scope of the scalar upper reference. An exact Fock level approximates the balancing energy on the negative-offset region. Consequently the scalarized potential can retain a negative well uniformly in heat time and throughout the source-permitted penalty range. Its native Gaussian trial and scalar IMS extension show that a finite scalar partition does not in general remove that well. This is compatible with (17): the positive baseline spatial trace can outweigh its finite-Fock multiplier. The two-temperature construction therefore leaves the genuine matrix heat in (12) as the principal target, with moving fermion kinetics and chronological information retained.

## Depletion and covariance

For a finite input space, let $R$ be the original ambient contraction with $X=R|_{\mathscr V}$. Retain an original input depletion $0\le\mathcal D\le I$ satisfying

$$
\Pi_{\mathscr V}\mathcal D\Pi_{\mathscr V}
\le\varepsilon_{\rm crit}I_{\mathscr V},\qquad
C_R=R(I-\mathcal D)R^*.
\tag{18}
$$

Since $T_\kappa$ is a contraction, the bounded comparison with $\sqrt{I-\mathcal D}$ gives

$$
\begin{aligned}
S_\kappa&=T_\kappa R\sqrt{I-\mathcal D}\Pi_{\mathscr V},\\
S_\kappa^*S_\kappa&\ge r_NI_{\mathscr V},\qquad
r_N=(j_N-\sqrt{\varepsilon_{\rm crit}})^2>0,
\end{aligned}
\tag{19}
$$

where $j_N>\sqrt{\varepsilon_{\rm crit}}$ is required. No energy or balance moment is assigned to the depleted output. The exact capacity operator and count are

$$
\boxed{\quad
\mathcal C_\kappa=T_\kappa C_RT_\kappa^*,\qquad
\dim\mathscr V\le N_{[r_N,\infty)}(\mathcal C_\kappa),\qquad
\|\mathcal C_\kappa\|\le\zeta_N.
\quad}
\tag{20}
$$

In its two-row form the off-diagonal block is the actual operator

$$
(\mathcal C_\kappa)_{ij}
=e^{-\beta_i\mathscr H_{\kappa,i}/2}
\chi_i C_R\chi_j
 e^{-\beta_j\mathscr H_{\kappa,j}/2},
\tag{21}
$$

with native restrictions and zero extensions understood. It has not been discarded. Cross-label and sibling correlations within $C_R$ remain as well. If $\mathcal R$ is infinite-dimensional the trace of (20) may be infinite, but its operator-norm exclusion remains valid. A trace estimate cannot be claimed by silently replacing $I_{\mathcal R}$ by a trace-class factor.

For a shrinking retained Gram, the necessary relative comparison is $\varepsilon_{\rm crit}=o(j_N^2)$, or a paid fixed fraction. No stronger depletion estimate is inferred here. The undepleted source inequality (14) has no depletion premise.

## Native coverage and fallback

The scalar partition covers every point of the native capped annulus $D$ exactly. There is no thermal-matching fallback inside that domain. This does not prove that an arbitrary original or returned source is captured by $D$, or that every component has the actual balance bound in (6).

A geometric failed-coverage component outside $D$ must remain in the original row. If its complement has an already proved positive source Gram, the present theorem applies to that covered row with its actual Gram, energy and balance constants. If no such capture is known, the full row must retain the fallback component and its actual covariance blocks; treating it as an ancillary tensor identity would be incorrect. It needs its own estimate or an actual capture theorem. The spectator environment in (13) is a Hilbert factor of the already covered source, whereas a geometric fallback is a distinct unresolved source component.

The new construction gives an exact finite-cover passage from the actual balanced source to two complete joint heat problems. It removes both the single-temperature finite-Fock matching obstruction and the need for a small-ball spatial partition at this interface. The unresolved step is a genuine joint heat estimate strong enough to beat the retained source Gram, with native capture and fallback established at their actual scopes. The increasing-rank finite-mass point-spectrum question remains open.
