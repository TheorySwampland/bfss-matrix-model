# Rank scale of the actual commuting normal vacuum

The later [broad relative-gate current theorem](broad-relative-gate-current.md) bounds the broadened gate's physical cutoff current and projected source on arbitrary input, with exponentially small Gaussian-leg tails at the balanced $N^{5/6}$ capture scale. The fixed Hilbert--Schmidt gate limitation below therefore does not apply to that new observation. Its complete nonlinear normal term, slow band contribution and scalar patch remain explicit; the broad-gate gain does not pay those remaining current terms.

The fully broken physical fast vacuum has an unavoidable rank-dependent normal width. At the natural core radius $r\asymp N^{5/6}$, its normal root-mean-square displacement is at least a fixed fraction of the Cartan radius. The original fixed fast gates of any complete binary tree capture at most $\exp[-(4/3+o(1))N^2\log N]$ of that exact commuting vacuum. A nonvanishing frozen gate capture requires a Cartan radius at least of order $N^{3/2}$ when the gate radius is fixed.

This is a concrete limitation of transferring the fixed-rank overlap and squeeze proof uniformly to the mass scale. It is an exact statement about the actual normalized fast vacuum at a commuting background, including its physical chart density. It is not an assertion that a low-energy BFSS state equals that vacuum, and it is not a point-spectrum exclusion. The new derivation is part of batch 81 and awaits independent review.

## Exact normal distribution

Take a labeled trace-zero commuting background

$$
C_I=\operatorname{diag}(x_{1I},\ldots,x_{NI}),\qquad
\sum_ax_a=0,\qquad
r^2=\sum_a|x_a|^2,
\qquad d_{ab}=|x_a-x_b|>0.
\tag{1}
$$

Let $m=N(N-1)/2$. In the orthogonal normal coordinates of [the actual common vacuum](forest-ground-overlap.md#common-commuting-vacuum), every pair has sixteen real bosonic coordinates $q_{ab}$ and normalized wavefunction

$$
\chi_{ab}(q_{ab})
=\left(\frac{\nu d_{ab}}\pi\right)^4
\exp\left(-\frac{\nu d_{ab}|q_{ab}|^2}{2}\right)f(n_{ab}).
\tag{2}
$$

The constant $\nu$ is the common root-frequency letter in that source. In the prescribed trace normalization $\nu=1$: the real orthonormal pair coordinates have kinetic energy $|p|^2/2$ and transverse quadratic potential $d_{ab}^2|q|^2/2$. It is retained in the formulas only to match that earlier notation. The normalized sea factor $f(n_{ab})$ has unit norm. Thus under the probability density of the full product vacuum, the coordinates are independent centered real Gaussians of variance $(2\nu d_{ab})^{-1}$ within each pair. Define its total normal squared radius

$$
S=\sum_{a<b}|q_{ab}|^2.
\tag{3}
$$

Direct Gaussian integration gives

$$
\boxed{
\mathbb ES=\frac8\nu\sum_{a<b}\frac1{d_{ab}},
\qquad
\operatorname{Var}S=\frac8{\nu^2}\sum_{a<b}\frac1{d_{ab}^2}.
}
\tag{4}
$$

These formulas include all normal modes. No fermionic mode, pair or tree is counted twice. Every binary tree assigns each pair exactly once, at its least common ancestor, and its positive coordinate pullback is unitary; the density and Weyl conventions therefore leave the distribution (3) invariant.

## Tree-independent lower width

The trace-zero identity is

$$
\sum_{a<b}d_{ab}^2=N r^2.
\tag{5}
$$

Convexity of $s\mapsto s^{-1/2}$, applied to the $m$ squared pair distances, proves

$$
\sum_{a<b}\frac1{d_{ab}}
\ge\frac{m^{3/2}}{\sqrt N\,r}.
\tag{6}
$$

Consequently

$$
\boxed{
\mathbb ES\ge
\frac{2\sqrt2}{\nu}\frac{N(N-1)^{3/2}}r.
}
\tag{7}
$$

The inequality does not presume a regular pair-separation cone. A small pair gap only increases the width.

The second formula in (4) gives a uniform moment ratio,

$$
\frac{\operatorname{Var}S}{(\mathbb ES)^2}
=\frac18
\frac{\sum d_{ab}^{-2}}{(\sum d_{ab}^{-1})^2}
\le\frac18.
\tag{8}
$$

For $0<\theta<1$, applying Cauchy--Schwarz to $S\mathbf1_{S>\theta\mathbb ES}$ yields

$$
\boxed{
\Pr\{S>\theta\mathbb ES\}
\ge\frac89(1-\theta)^2.
}
\tag{9}
$$

Thus (7) is not merely a large expectation caused by an uncontrolled tail.

Use the original natural radius

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad r=L\mathfrak s_N.
\tag{10}
$$

Then (7) becomes the exact lower ratio

$$
\boxed{
\frac{\mathbb ES}{r^2}
\ge\frac{2\sqrt2}{\nu L^3}
\left(\frac N{N+1}\right)^{3/2}.
}
\tag{11}
$$

At fixed $L$, this is bounded away from zero as rank increases. A claim of vanishing relative normal width at the natural core scale is therefore false even for the commuting reference itself. The full low-window inverse-radius estimate supplies a lower radius of this order, but it supplies no divergent $L$.

## Explicit lower-tail estimate

There is a stronger probability statement useful for fast gates. Assume $N\ge3$ and set

$$
m_0=\lfloor m/2\rfloor,\qquad k=16m_0,
\qquad v_* =\frac{\sqrt{N-1}}{4\nu r}.
\tag{12}
$$

Equation (5) implies that at least $m_0$ pairs satisfy $d_{ab}\le2r/\sqrt{N-1}$. Indeed more than half of the squared distances cannot exceed twice their mean. Every Gaussian coordinate in these chosen pairs has variance at least $v_*$. Coupling them to independent standard normals proves the stochastic bound

$$
\boxed{S\ \text{stochastically dominates}\ v_*\,\chi_k^2.}
\tag{13}
$$

The chosen subset depends only on the fixed commuting background, not on a random normal coordinate. For $0<a<1$, exponential Markov applied to $e^{-t\chi_k^2}$, with $t=(a^{-1}-1)/2$, gives

$$
\boxed{
\Pr\{S\le a k v_*\}
\le\exp\left[-\frac k2(a-1-\log a)\right].
}
\tag{14}
$$

No concentration theorem or external asymptotic premise is needed for (14).

In particular, a relative tube $S\le\epsilon^2r^2$ has

$$
a_{N,\epsilon}(r)
=\frac{\nu\epsilon^2r^3}{4m_0\sqrt{N-1}}
\tag{15}
$$

in (14), whenever this number is less than one. At $r=L\mathfrak s_N$, $a_{N,\epsilon}(r)\to\nu\epsilon^2L^3$. Hence any $\epsilon_N\downarrow0$ at fixed $L$ gives vanishing tube mass, with an explicit rate of order $\exp[-cN^2\log(1/\epsilon_N)]$ once the rank is sufficiently large. The constants in this statement keep $L$ and $\nu$ fixed.

## Original tree gates

Let $T$ be any complete binary tree. At its vertex $v$, let $t_v$ be the actual axial fast coordinate of the commuting frozen chart, and let a gate $g_v$ obey

$$
0\le g_v\le1,
\qquad
\operatorname{supp}g_v\subset\{|t_v|\le h\},
\tag{16}
$$

where $h>0$ is fixed. Use the original positive linear coordinate pullbacks to express all these gates on the common orthogonal normal space. For a pair assigned to $v$, $q_{ab}=P_{n_{ab}^\perp}t_{ab}$, so $|q_{ab}|\le|t_{ab}|$. The pair assignments are disjoint and there are $N-1$ vertices. Therefore

$$
\prod_v g_v\ne0\quad\Longrightarrow\quad
S\le h^2(N-1).
\tag{17}
$$

Let $\chi_T$ be the normalized commuting product reference for the tree, with its chart density already flattened as in (2). Its gate capture consequently satisfies

$$
\boxed{
\left\|\left(\prod_vg_v\right)\chi_T\right\|^2
\le\exp\left[-\frac k2(a_N-1-\log a_N)\right],
\qquad
 a_N=\frac{\nu h^2r\sqrt{N-1}}{4m_0}<1.
}
\tag{18}
$$

This bound is uniform over the tree, axis choices and actual nonzero pair separations at the stated Cartan radius. Additional scalar collars can only reduce the left side. It concerns the commuting linear normal reference exactly; no nonlinear chart approximation at growing rank is invoked.

At the natural radius (10),

$$
 a_N=(\nu h^2L+o(1))N^{-2/3},
\qquad
\boxed{
\left\|\left(\prod_vg_v\right)\chi_T\right\|^2
\le\exp\left[-\left(\frac43+o(1)\right)N^2\log N\right].
}
\tag{19}
$$

The original bounded fixed gates used in the fixed-rank forest fall within (16), after choosing their outer support radius as $h$. Thus their exponentially small fixed-rank tail estimates cannot be made uniform at $r\asymp\mathfrak s_N$ merely by keeping the same gates and increasing rank.

A necessary radius for capture at least $\eta\in(0,1)$ is also explicit. Since $a-1-\log a\ge(1-a)^2/2$ for $0<a\le1$, (18) gives

$$
\boxed{
 r\ge\frac{4m_0}{\nu h^2\sqrt{N-1}}
 \left(1-2\sqrt{\frac{\log(1/\eta)}k}\right).
}
\tag{20}
$$

If $a_N\ge1$, this lower bound already holds; if the displayed parenthesis is negative it is simply vacuous. At large rank its leading scale is $N^{3/2}/(\nu h^2)$. Conversely, (20) is not a sufficient capture theorem. It does not remove angular conditioning, small pair gaps or nonlinear transport errors.

## Weighted block version

The width obstruction already occurs in macroscopic block normals; it is not caused only by insisting on singletons. Let a commuting block-scalar background have ranks $n_1,\ldots,n_p$ and centers $y_a$, with

$$
\sum_an_a=N,\qquad\sum_an_ay_a=0,\qquad
r_C^2=\sum_an_a|y_a|^2,
\qquad M=\sum_{a<b}n_an_b.
\tag{21}
$$

There are $n_an_b$ identical color-pair normal factors at separation $|y_a-y_b|$. The weighted identities and the same convexity argument give

$$
\boxed{
\mathbb ES_{\rm inter}
=\frac8\nu\sum_{a<b}\frac{n_an_b}{|y_a-y_b|}
\ge\frac8\nu\frac{M^{3/2}}{\sqrt N\,r_C}.
}
\tag{22}
$$

For a binary split $m+n=N$, this is equality: its separation is $\sqrt{N/(mn)}\,r_C$ and

$$
S_{\rm inter}
\stackrel{\rm law}=\frac{\chi_{16mn}^2}{2\nu\sqrt{N/(mn)}\,r_C}.
\tag{23}
$$

If $m/N\to\vartheta\in(0,1)$ and $r_C=L\mathfrak s_N$, its relative squared width concentrates at

$$
\frac{\mathbb ES_{\rm inter}}{r_C^2}
\longrightarrow\frac{8[\vartheta(1-\vartheta)]^{3/2}}{\nu L^3},
\qquad
\frac{\operatorname{Var}S_{\rm inter}}{(\mathbb ES_{\rm inter})^2}
=\frac1{8mn}\longrightarrow0.
\tag{24}
$$

Thus shrinking relative tubes at fixed native radius also miss the exact macroscopic commuting normal vacuum. Increasing the native radius or changing the normal observation is a real requirement for a thin-tube approximation.

## Relation to the available broad normal construction

The necessary radius (20) applies only to the fixed Hilbert--Schmidt gates (16). It is not a necessary physical separation radius, and it is not a necessary radius for the newer canonical normal return. The [relative binary gate](binary-relative-gate.md#smooth-physical-gate) already replaces that gate by a smooth invariant matrix-operator-norm observation. Its actual derivative coefficient is controlled by $\zeta/g$, and its exact Gaussian capture is sufficient when $d^3\gtrsim N$, at balanced center radius of order $N^{5/6}$. That construction is compatible with the large total Hilbert--Schmidt width in (11): many normal directions can have a large summed variance while the relevant matrix operator norm is controlled.

The [absolute-width background band](binary-background-band.md) separately removes the old rank-shrinking internal operator tube and retains the full reconstructed kinetic square and child Hamiltonians. The [macro normal reference return](core-macro-normal-reference-return.md) compares uncut normalized Gaussian--Slater projections on the same actual slice and keeps its extensive fidelity loss $264mnL^2/R^2$, full source covariance and sufficiently far geometric hypotheses. Neither construction assumes (16), so (18)--(20) do not negate its capture theorem or restore a superseded internal-width restriction.

The new information here is the exact tree-independent variance and lower-tail budget for the original all-singleton reference, with a block-weighted extension. It quantifies how much widening or changed observation is needed when transferring the batch-80 fixed-gate overlap proof. The local rank-polynomial transport construction developed separately in this batch must state its gap, gate and nonlinear collar explicitly. A successful broad relative gate must be inserted into that proof with its actual commutators and transport bounds; it is not represented by deleting the fixed-gate loss from the old kernel estimate.

## Consequence for the rank-varying squeeze route

The exact leading vacuum/squeeze orthogonality can remain true with good polynomial rank constants while capture by the same gated normal description becomes negligible. These are separate requirements. The fixed-rank proof took energy to zero after fixing rank and floors, allowing the normal width to shrink on every regular cone. The mass window instead sends rank to infinity and only supplies the natural radius scale through the unconditional low-window barrier.

The results above do not forbid a different broad normal construction, a growing gate radius with paid nonlinear errors, or an actual-state estimate placing the relevant source at $r/\mathfrak s_N\to\infty$. They show exactly why none of those conclusions follows from the already proved commuting overlap identity. No statement about source capture, a BFSS eigenstate or the required increasing-rank eigenvalue sequence is inferred from this frozen calculation.

The exact unit entry was reread in full. The normalized physical commuting vacuum and chart pullbacks are accepted own-unit inputs; the rank inequalities, probability bounds and gate consequence are derived above. No external source, numerical experiment, independent audit, other research unit, forum or AGENTS2.md was used. No shared metadata or historical proof was modified.
