# Partition refinement overlap

Date: 2026-10-14. Batch: 044. Status: a conditional fixed-rank geometric overlap theorem, an explicit sufficient recursive invariant, and identification of the remaining construction obligation. The unit [ENTRY](../ENTRY.md) was read in full. The argument extends [SU(4) cluster overlap](su4-cluster-overlap.md); it does not establish a global deformation or spectral theorem at every rank. The new deduction awaits independent review.

## Fixed-rank statement

Fix $N<\infty$ and a proper partition $\mathcal R$ with block sizes $n_1,\ldots,n_k$. Use the trace metric. On its gauge-saturated block manifold write $b=C+\bigoplus_aB_a$, where $C_i=\bigoplus_ac_{a,i}I_{n_a}$, $\sum_an_ac_a=0$, and each $B_a$ is a complete traceless SU($n_a$) tuple. Put $\rho=|b|$ and assume

$$
\min_{a\ne d}|c_a-c_d|\ge g\rho,\qquad
\sum_a|B_a|^2\le\epsilon^2g^2\rho^2,\qquad g>0.
\tag{1}
$$

The gap $g$, narrow width $\epsilon$, and hierarchy margins are fixed before $\rho$ grows. Constants may depend on them and on $N$. No estimate uniform in $N$ or as $g\to0$ is asserted. No internal eigenvalue gap or child commutativity is required.

Let the previously fixed lower-rank maps be $\Phi_s^{(n)}$, with the trivial rank-one child understood. Require equivariance, parameter holomorphy, and

$$
\delta_{n,s}(B)=\Phi_s^{(n)}(B)-e^sB,\qquad
\|D_B^j\delta_{n,s}\|_\infty\le C_n|s|,
\qquad 0\le j\le3.
\tag{2}
$$

The derivative assumptions are additional geometric input. Bounded correction and a common-form estimate alone do not imply them. Each child also has its actual ungauged complex charge graph uniformly over spectator Hilbert spaces.

For a finite family of hierarchical prescriptions whose active partitions coarsen $\mathcal R$ and satisfy the restriction and jet invariant below, an analytic coarse gauge alignment gives comparison with the direct $\mathcal R$ prescription:

$$
\begin{aligned}
|\Delta F_s(b+Y)|&\le C|s|\rho^{-1}(|Y|+|Y|^2),\\
\|D\Delta F_s(b+Y)\|&\le C|s|\rho^{-1}(1+|Y|),\\
\|D^2\Delta F_s(b+Y)\|&\le C_K|s|\rho^{-1},
\qquad |Y|<K.
\end{aligned}
\tag{3}
$$

Here $\Delta F_s$ is aligned hierarchy minus direct map, and the derivatives use the ambient metric. Exact normal first-jet agreement generally fails when a surviving child has a nonzero bounded correction.

## Direct normal prescription

Let $\mathfrak m_{\mathcal R}$ be the off-block color space and $E_{\mathcal R}$ its ninefold tuple space. On $E_{\mathcal R}$ define

$$
L_bw=(i[w,b_i])_i,\qquad
S_b=L_b^*L_b,\qquad
\Pi_b=I-L_bS_b^{-1}L_b^*,\qquad
N_b=\operatorname{Ran}\Pi_b.
\tag{4}
$$

The block-diagonal tangent directions are excluded from this definition. The real orbit dimension is $d_{\mathcal R}=N^2-\sum_an_a^2$ and the external normal dimension is $8d_{\mathcal R}$. Equation (1) gives $c_g\rho^2I\le S_b\le C\rho^2I$. The projectors have scaled geometric derivatives and the block manifold has second fundamental form $O_g(\rho^{-1})$. Every inverse is external, so these estimates remain valid through all internal collisions.

Let $T_b:N_C\to N_b$ be the polar isometry of $\Pi_b|_{N_C}$. It exists for sufficiently small $\epsilon$, has degree zero, and obeys $T_{\lambda b}=T_b$. With $\lambda=e^s$ and $\mu=e^{-s/2}$ put

$$
\begin{aligned}
b_s&=\lambda C+\bigoplus_a\Phi_s^{(n_a)}(B_a)
    =\lambda b+\delta_s,\qquad
\delta_s=\bigoplus_a\delta_{n_a,s}(B_a),\\
W_{\mathcal R,s}&=T_{b_s}T_b^*,\qquad
F_{\mathcal R,s}(b+Y)=b_s+\mu W_{\mathcal R,s}Y.
\end{aligned}
\tag{5}
$$

This is exactly the product map in the scalar-normal coordinate $Y=T_by$. The resulting normal connection must remain in the charge form; treating the moving $N_b$ as an independent product coordinate changes that form.

The ordinary-transpose polar formula defines the complex continuation. Equation (2) gives $W_{\mathcal R,s}-I=O(|s|/\rho)$, with the same weaker order for its first two leaf derivatives. If $U_s$ is instead the polar factor of $\Pi_{b_s}|_{N_b}$, then

$$
\|\Pi_{b_s}|_{N_b}-U_s\|\le C|s|^2/\rho^2,\qquad
\|W_{\mathcal R,s}-U_s\|\le C|s|/\rho.
\tag{6}
$$

The second estimate allows the rotation within the normal fiber introduced by the scalar-normal trivialization.

## Recursive restriction and jet invariant

The sufficient invariant concerns the **same fixed lower-rank maps**, not newly chosen maps on individual overlaps.

* On a separated block base in the selected low-potential collar, each active hierarchical branch restricts exactly to the product of the same final child maps: $F_{h,s}(b)=b_s$.
* Its tangent derivative is therefore $D_bb_s$, including the complete $D\Phi_s^{(n_a)}$ on every child and $DF_{h,s}(b)L_bw=L_{b_s}w$ on orbit directions.
* Coordinate changes between the finite hierarchy and the fine normal chart have uniformly bounded first derivatives, base displacement $O_g(|Y|^2/\rho)$, and orbit displacement $O_g(|Y|/\rho)$. Each intermediate node containing at least two final blocks has radius at least $c_g\rho$.
* For an already blended child, its projected normal first jet differs from the direct transported $\mu$ jet by $O(|s|/\rho)$, with the same order for two surviving-leaf derivatives. Its fixed-width remainder has the child-scale version of (3). For an exact product branch this follows directly from (2) and (5).

These conditions allow an arbitrary fixed finite tree, many surviving noncommuting children, and intermediate slow partition transitions. The finite depth changes only the constant. They exclude an uncontrolled ordinary-dilation term on a noncommuting final base.

For the first-jet calculation resolve $Z\in N_b$ into hierarchical fast and source orbit directions:

$$
Z=Y_h+L_bw_h,\qquad
|Y_h|\le C_g|Z|,\qquad
|w_h|\le C_g|Z|/\rho.
$$

The normal-transport changes and already controlled child errors sum to $E_{h,s}Z$, with $\|E_{h,s}\|\le C|s|/\rho$. Child vertical errors can be collected into a target orbit term. Hence

$$
DF_{h,s}(b)Z
=\mu Y_h+L_{b_s}(w_h+a_{h,s}Z)+E_{h,s}Z,
\qquad \|a_{h,s}\|\le C|s|/\rho.
\tag{7}
$$

The derivative part of the invariant is preserved by finite coordinate composition using (2). Since $\Pi_{b_s}L_b=-\lambda^{-1}\Pi_{b_s}L_{\delta_s}$,

$$
\begin{aligned}
\Pi_{b_s}DF_{h,s}(b)Z-\mu W_{\mathcal R,s}Z
={}&\mu(\Pi_{b_s}-W_{\mathcal R,s})Z\\
&+\frac{\mu}{\lambda}\Pi_{b_s}L_{\delta_s}w_h
+\Pi_{b_s}E_{h,s}Z.
\end{aligned}
\tag{8}
$$

Each term is $O_g(|s||Z|/\rho)$. This is the general normal-jet defect. It uses bounded leaf corrections, not a bound on the leaf size independent of $\rho$.

## Exact branch and slow partition

On an exact recursive plateau, restriction to the final base follows down the tree: all inter-final-block fast coordinates vanish, each center receives $\lambda$, and each final child receives the same $\Phi_s^{(n_a)}$. No leaf cutoff is exhausted.

An intermediate slow partition transition preserves this restriction if every active partition coarsens the final partition and every branch has that same base value. For the actual child blend $\sum_\nu\chi_\nu F_{\nu,s}$, with $\sum_\nu\chi_\nu=1$,

$$
D\left(\sum_\nu\chi_\nu F_{\nu,s}\right)(b)
=\sum_\nu\chi_\nu(b)DF_{\nu,s}(b)
+b_sD\left(\sum_\nu\chi_\nu\right)(b)
=\sum_\nu\chi_\nu(b)DF_{\nu,s}(b).
\tag{9}
$$

Thus (7)–(8) survive the blend. Partial gauge alignments add only orbit terms to this first jet if their parameter vanishes on the final base. Slow cutoff derivatives have size $O(\rho^{-1})$, with second derivatives $O(\rho^{-2})$. Applying the product rule to differences from the common direct map preserves (3). The bounded third derivatives in (2) control twice differentiated differences $\Phi(B+\Delta B)-\Phi(B)$ when $\Delta B=O(|Y|^2/\rho)$.

An ordinary-dilation term creates a real logical obstruction: at the final base it gives $\lambda b$, whereas a recursive term gives $b_s=\lambda b+\delta_s$. Their blend need not equal $b_s$, and its error need not vanish at $Y=0$. Bounded corrections and bounded complex charge graphs do not resolve that failure. Those assumptions alone therefore do not prove the theorem.

## Removing the coercive branch

The remedy uses the global coercive region. Suppose each fixed child construction has its noncompact coercive cutoff supported where $V_m\ge a_mr_m^2$, with $a_m>0$. Each intermediate node grouping at least two final blocks has $r_m\ge c_g\rho$. There are finitely many node types at fixed rank.

In a fixed-fast-width refinement chart, block projection of the exact commutator gives

$$
V_{\mathrm{node}}\le C\bigl(V_N(X)+K^4\bigr).
\tag{10}
$$

Indeed a diagonal block of the full commutator is its internal commutator plus terms quadratic in the bounded off-block coordinates. Squaring the triangle estimate proves (10); finite iteration changes only the constant. This retains possible cancellation with the quadratic fast bracket.

Choose $\eta_N>0$ sufficiently small and then the starting radius sufficiently large. On $V_N(X)\le\eta_N\rho^2$, equation (10) excludes every such child coercive support if $C\eta_N<a_mc_g^2$ for each node. Compact child transition supports are also excluded because these intermediate node radii grow with $\rho$. A margin between the excluded threshold and the selected low-potential threshold accommodates the tubular comparisons. If needed, shrink the inner fast width: the external normal bracket bound gives $V_N(X)\ge c_g\rho^2|Y|^2$ there, so normal Taylor segments remain inside a slightly larger low-potential margin.

The final leaf maps remain unrestricted, including their compact or coercive pieces; they occur identically in every branch. A high-curvature leaf may place the full point in the global coercive region, but no individual commuting condition is imposed. Every excluded intermediate contribution is assigned to $V_N\ge c\rho^2$, where the separate bosonic graph is available.

This remedy requires explicit support thresholds and compatible chart widths for the already fixed maps. It cannot be inferred solely from bounded corrections.

## Partition compatibility

A sufficient finite-cover criterion is useful. At a commuting tuple let $D_{\mathcal P}$ be the largest within-block joint-eigenvalue diameter and $G_{\mathcal P}$ the smallest between-block joint gap. Require strict closure margins $D_{\mathcal P}<G_{\mathcal P}$ for each active cluster chart. Then $\mathcal P$ is the component partition of the graph joining eigenvalues at distance below $t$, for any $D_{\mathcal P}<t<G_{\mathcal P}$. These graph partitions are nested as $t$ varies. Thus active partitions at a commuting overlap form a chain; crossing partitions cannot occur there.

A compact normalized support intersection with no commuting point has $V_N\ge c\rho^4$ after scaling and belongs to the coercive region. The cover must also maintain inner normal neighborhoods and strict margins. This excludes incompatible overlaps; declaring a literal common intersection of arbitrary noncommuting flag projectors would be invalid.

At an exact fine base $b$, a compatible coarser flag is the sum of its fine projectors: the point lies on the coarser block manifold and the selected intrinsic normal foot is unique. Away from the base, controlled coordinate changes and the external Gram inverse give alignment. The companion [fixed-rank cluster cover](fixed-rank-cluster-cover.md) supplies this finite-cover geometry and the intermediate-child threshold argument. Their compatibility with the exact restrictions and derivatives of the previously fixed maps remains the analytic construction obligation below.

## Alignment and weighted form

With the real source fine flag fixed, solve

$$
L_{b_s}^*
\left(\operatorname{Ad}_{\exp(i\Omega_{h,s}(X))}F_{h,s}(X)-b_s\right)=0.
\tag{11}
$$

The inverse orbit derivative is $O_g(\rho^{-2})$. Exact restriction gives $\Omega_{h,s}(b)=0$, and $\Omega_{h,0}=0$. Equation (7) yields $|\Omega_{h,s}|\le C|s||Y|/\rho$ and $|D\Omega_{h,s}|\le C|s|/\rho$. This finite equation is holomorphic in $s$ and evaluates no spatial cutoff at a complex argument. Its derivative removes the target orbit term in (7). Equation (8), the quadratic coordinate base shift, and (2) then prove (3), including the twice differentiated child compositions. Uniqueness supplies gauge, spatial and compatible label covariance.

On the ungauged form retain the full orbital-plus-fermionic generators $G_{\mathfrak m}$ and $G_{\mathfrak h}$, where $\mathfrak h$ is the residual block algebra. The Maurer–Cartan coefficient has off-block size $O(|s|/\rho)$ and residual size $O_K(|s|/\rho^2)$. The extra inverse radius follows from a derivative of the moving block projector or a product of the gauge parameter and its derivative. The positive coarse orbit form and complete child/fast forms must supply

$$
\|\rho^{-1}G_{\mathfrak m}u\|
+\|\rho^{-2}G_{\mathfrak h}u\|
\le C\|u\|_{\mathcal V}.
\tag{12}
$$

This is the finite-child-sum analogue of the retained gauge graph in [ungauged SU(3) balanced form](su3-ungauged-balanced-form.md#the-retained-gauge-graph). It does not replace an unbounded child generator by finite physical spin.

For a real equivariant gauge field, include the fermion rotation in the coordinate action $K_g$. The exact charge chain rule has the term

$$
Q_\alpha K_g-K_gQ_\alpha
=\sum_{j,A}\Theta_{\alpha j}(g^{-1}\partial_jg)^A K_gG_A,
\tag{13}
$$

with the fixed Hermitian convention understood. Equations (12)–(13) give an anchored $O(|s|)$ charge bound uniformly over spectators. For complex $s$, continue only the finite differential coefficient identity; no bounded exponential of a complex unbounded gauge generator is asserted. This ungauged shear need not have the decaying norm below.

Separately, (3) compares the aligned differential pullback directly with the refined pullback. Assume the actual shifted reference form retains complete child forms, center and orbit kinetics, and a nonnegative external charge square with $T_Y+\rho^2|Y|^2\le C(H_{\mathrm{ext}}+\rho)$. On $\rho\asymp R$,

$$
\|R^{-1}\nabla u\|+\|Yu\|+\|Y^2u\|
\le C_KR^{-1/2}\|u\|_{\mathcal V}.
\tag{14}
$$

The first bound uses the exact averaged charge identity and $\|V_F(X)\|\le C_N\rho$. The aligned charge difference has derivative and half-density coefficients $O(|s|/\rho)$ and quadratic charge-potential coefficient $O(|s|(|Y|+|Y|^2))$. Therefore

$$
\|\Delta Q_\alpha(s)u\|\le C|s|R^{-1/2}\|u\|_{\mathcal V},
\qquad
\|\Delta q_s\|_{\mathcal V\to\mathcal V^*}
\le C|s|R^{-1/2}.
\tag{15}
$$

The form bound additionally uses actual complex charge maps $\mathcal V\to L^2$, not square roots of a complex form. Equation (15) controls aligned blending. Equation (13) separately supplies ungauged common-form control for original hierarchical maps and partial alignment collars.

## Remaining construction obligation

The theorem identifies a sufficient invariant and proves its local closure under a finite compatible hierarchy and slow blending. It does not prove that the previously fixed lower-rank maps possess that invariant simultaneously on **every** needed separated noncommuting refinement collar. The companion cover supplies strict geometric support margins and exclusion of intermediate child coercive thresholds; the remaining requirement is the recursive restriction and derivative assertion for the same fixed maps on those collars. Choosing a fresh map to fit each individual overlap would not suffice.

The first case beyond the worked SU(4) arguments is a rank-five $4+1$ collar whose SU(4) child lies in a slow blend while a final SU(2) block remains noncommuting. The commuting-zero-section argument alone is insufficient there. Exact restriction must use the same final $\Phi_s^{(2)}$, the cancellation in (9), and exclusion of the child coercive term by (10). No new algebraic obstruction appears in (8), but the simultaneous cover/invariant assertion has not been completed here.

The direct normal frozen-form realization, ungauged gauge graph (12), and full complex charge graph remain separate analytical inputs at the target rank. They are not proved by the overlap geometry. This note supplies fixed-rank induction ingredients and a precise remaining obligation, rather than an automatic all-rank deformation, Fredholm, threshold, or point-spectrum conclusion.
