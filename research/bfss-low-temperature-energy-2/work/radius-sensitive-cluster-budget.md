# Radius-sensitive cluster budget

The center variance bounds the total number of weighted-separated splits in a cluster tree, independently of rank. Combined with a relative tube width \(K_v\lesssim g_v^\nu\), \(-1<\nu<1\), this gives a scale choice for which all optimized square-comparison losses are summable. A loss proportional to \(q_v/n_v\) is then unnecessary at the level of this numerical budget. The natural matrix width corresponds to \(\nu=-1/2\) and a separation parameter of order \(y^{8/7}\).

This is a conditional geometric and thermal accounting result. It does not construct a thin separated cover. In particular, a dense commuting cloud need not admit the required hierarchy, and the existing Hilbert–Schmidt tube does not imply the operator-norm width premise. The [entry](../ENTRY.md), input authority and proposition were read in full. The Markdown style skill was applied. The inherited coupling and rank-defect convention are those of [cluster temperature-loss budget](cluster-temperature-loss-budget.md). The deductions below have not undergone independent review.

## Exact center variance

Let a rooted tree partition \(N\) colors into leaves. A leaf \(l\) has positive integer multiplicity \(n_l\) and a center \(c_l\in\mathbb R^9\). Every internal node \(v\) has rank \(n_v=\sum_{l\prec v}n_l\) and mean

\[
c_v=\frac1{n_v}\sum_{l\prec v}n_lc_l.
\tag{1}
\]

The root mean may be subtracted without changing the following quantities. Assume

\[
\mathcal V:=\sum_l n_l|c_l-c_{\rm root}|^2\le2Ny^2,
\qquad y\ge1.
\tag{2}
\]

At a nonterminal node define

\[
q_v=n_v-\max_{i\prec v}n_i,\qquad
\Delta_v=n_v^2-\sum_{i\prec v}n_i^2,
\tag{3}
\]

where \(i\prec v\) now denotes an immediate child. The between-child variance is

\[
\begin{aligned}
\mathcal V_v
&=\sum_{i\prec v}n_i|c_i-c_v|^2\\
&=\frac1{n_v}\sum_{\substack{i<j\\i,j\prec v}}
n_in_j|c_i-c_j|^2.
\end{aligned}
\tag{4}
\]

Successive orthogonal decompositions of the weighted Euclidean center vector give the exact telescoping identity

\[
\boxed{\sum_{v\ {\rm nonterminal}}\mathcal V_v=\mathcal V.}
\tag{5}
\]

If the leaves represent unresolved point clouds rather than exact centers, the sum in (5) equals the original variance minus the within-leaf variance, and is therefore no larger than it. No binary-split or balance assumption is needed.

Suppose every pair of children of \(v\) has center distance at least \(g_v>0\). Since \(\sum_{i<j}n_in_j=\Delta_v/2\),

\[
\mathcal V_v\ge\frac{\Delta_vg_v^2}{2n_v}
\ge\frac{q_vg_v^2}{2}.
\tag{6}
\]

For the final inequality, each child rank is at most \(n_v-q_v\), so
\(\sum_i n_i^2\le(n_v-q_v)n_v\), or \(\Delta_v\ge n_vq_v\).

## Number of weighted-separated splits

Assume a common weighted gap threshold

\[
\boxed{g_v^2\ge\kappa\frac N{q_v},\qquad\kappa>0.}
\tag{7}
\]

Combining (5)–(7) proves the rank-independent bound

\[
\boxed{
L:=\#\{v:\ v\ {\rm nonterminal}\}
\le\frac{4y^2}{\kappa}.
}
\tag{8}
\]

Every split consumes at least \(\kappa N/2\) of the original center variance. This also applies to successive one-color removals: a long sequence with gaps of order \(\sqrt N\) cannot occur at fixed normalized radius.

Equation (8) is stronger than the trivial \(L\le N-1\) when \(y^2/\kappa\ll N\). It uses the means of a genuine nested partition of the same center configuration. It does not apply to independently chosen favorable centers at different stages unless their variance has been related by (5).

## Width and local comparison premise

Fix parameters

\[
-1<\nu<1,\qquad 0\le r\le1,\qquad B<\infty.
\tag{9}
\]

Assume the actual normal tube at each split has operator-norm width

\[
K_v\le B\left(\frac{n_v}{N}\right)^r g_v^\nu.
\tag{10}
\]

Here the use of ambient \(N\) is explicit. The natural inherited Gaussian width is \(r=1/2,\nu=-1/2\). Positive \(\nu<1\) permits widths that grow without bound as \(g_v\) grows, while their ratio to the gap still decays.

The numerical comparison to be budgeted has the form

\[
H_v\succeq
(1-\ell_v)H_v^{\rm comparison}-D_v,
\tag{11}
\]

or a corresponding local heat comparison, with

\[
\begin{aligned}
\ell_v
&\le C_0\left[
\delta_v+\eta_v+
\frac{(K_v/g_v)^2}{\delta_v}
\right],\\
D_v
&\le C_1\frac{n_v}{N}\Delta_v
\left(\frac1{\delta_vg_v^2}+
\frac1{\eta_vg_v^2}\right)
+C_2\sqrt{\frac{n_v}{N}}\frac{\Delta_v}{\sqrt{g_v}}.
\end{aligned}
\tag{12}
\]

This records the scale of the new positive-quartic and Yukawa form estimates. It is a premise for this note; neither an actual block factorization nor the operator inequality (11) is proved here. Any additional chart or interface error must be included separately. The argument below allows the factor in (11) to propagate to every descendant, so it covers the more costly interpretation of such a comparison.

Put

\[
\rho_v=\left(\frac{n_v}{N}\right)^r g_v^{\nu-1},
\qquad \delta_v=\eta_v=a\rho_v,
\tag{13}
\]

where \(a>0\) is fixed. From (10), (12),

\[
\boxed{\ell_v\le A\rho_v,\qquad
A=C_0(2a+B^2/a).}
\tag{14}
\]

The constants can be enlarged to accommodate fixed numerical factors in the local comparison.

## Uniform accumulated loss

From \(q_v\le N\) and (7), every \(g_v\ge\sqrt\kappa\). Since \(r\ge0\) and \(\nu<1\),

\[
\rho_v\le\kappa^{-(1-\nu)/2}.
\]

Use the total-node count (8), rather than summing a worst loss over \(N\) possible ranks. This proves

\[
\boxed{
\sum_v\ell_v
\le4A\,y^2\,\kappa^{-(3-\nu)/2}.
}
\tag{15}
\]

Choose

\[
\boxed{
\kappa(y)=\kappa_0(1+y^2)^{2/(3-\nu)},
}
\tag{16}
\]

with \(\kappa_0\) sufficiently large that
\(4A\kappa_0^{-(3-\nu)/2}\le1/4\).
Increase it further, if necessary, so that the local parameters in (13) lie in their permitted small interval. Equations (15)–(16) give

\[
\sum_v\ell_v\le\frac14.
\tag{17}
\]

For any descendant, let \(\vartheta_v\) be the product of all previously inherited factors \(1-\ell_a\), including its own factor when appropriate. The elementary inequality
\(\prod_j(1-u_j)\ge1-\sum_ju_j\), for \(u_j\in[0,1]\), gives

\[
\boxed{\vartheta_v\ge\frac34.}
\tag{18}
\]

Thus every local oscillator is evaluated at an inverse temperature at least \(3\beta/4\), and

\[
\boxed{\vartheta_vg_v\ge\frac34\sqrt{\kappa(y)}.}
\tag{19}
\]

There is no rank-dependent cooling or warming left in this budget, even if the local loss was applied to the whole remaining block. Any fixed positive compact inverse-temperature interval remains inside one fixed larger positive interval throughout the tree.

For natural width, \(\nu=-1/2\), equation (16) reads

\[
\kappa(y)=\kappa_0(1+y^2)^{4/7}\asymp y^{8/7}.
\tag{20}
\]

For a bounded width, \(\nu=0\), it reads \(\kappa(y)\asymp y^{4/3}\). For growing widths \(K_v\lesssim g_v^\nu\), \(0<\nu<1\), the exponent is \(4/(3-\nu)<2\). Therefore the chosen threshold is asymptotically below the total radius scale \(y^2\); the budget does not force the tree to be empty merely by exceeding the total available variance.

## Additive debt

With (13), the first two debts in (12) are bounded by

\[
\frac{C}{a}
\left(\frac{n_v}{N}\right)^{1-r}
\Delta_v g_v^{-(1+\nu)}
\le \frac{C}{a}\Delta_v\kappa^{-(1+\nu)/2}.
\tag{21}
\]

The inequalities use \(r\le1\), \(\nu>-1\). The last term in (12) is at most \(C_2\Delta_v\kappa^{-1/4}\). The exact rank-defect telescoping identity is

\[
\sum_v\Delta_v=N^2-\sum_l n_l^2\le N^2.
\tag{22}
\]

Consequently

\[
\boxed{
\sum_vD_v
\le C N^2\left[
\kappa^{-(1+\nu)/2}+\kappa^{-1/4}
\right]
\le C'N^2.
}
\tag{23}
\]

Earlier temperature factors are at most one and can only reduce inherited additive energy debts. The actual Coulomb density correction, if bounded by \(C\Delta_v/g_v^2\) at each split, also sums to at most \(CN^2/\kappa\) by (22). The same statement applies to any error explicitly bounded by an inverse power of \(g_v\) times \(\Delta_v\).

If each fast ordinary heat factor is bounded by \(e^{C\Delta_v}\) on the temperature interval supplied by (18), its product costs at most \(e^{CN^2}\). Center-coordinate powers \((1+y)^{9(k_v-1)}\) still telescope to exponent at most \(9(N-1)\), because \(\sum_v(k_v-1)\le N-1\). These conclusions are conditional on those local operator and counting premises.

## Coverage boundary

The new result is the radius-sensitive summability (15)–(23). It removes the inference that an optimized local loss must always satisfy \(\ell_v\lesssim q_v/n_v\) in order to survive arbitrary tree depth. The stronger statement is available because weighted-separated depth itself consumes center variance.

It does not establish (7), (10) simultaneously on a covering family of actual configurations. A dense nine-dimensional commuting grid has no uniformly thin separated block cover of the specified type; its minimum gap can tend to zero even when its frozen heat remains controlled. The [dense cloud variance profile](dense-cloud-variance-profile.md) gives a different root-weighted mechanism for that example. A hierarchy relying on (7) must retain such unresolved parts or supply an additional treatment.

Likewise, the weak commuting Hilbert–Schmidt tube has physical radius of order \(\sqrt N\,y\,\delta(y)\). Replacing its normal operator norm by this full Hilbert–Schmidt radius does not give (10) uniformly in rank. Large sparse excursions can lie in the tube and have small normalized quartic potential. A frozen Gaussian width estimate is not a deterministic cover, and no such substitution is made here.

The scale budget is therefore useful once a relative-width chart theorem exists, or within a region where its hypotheses are independently verified. It does not close the global angular heat estimate, the infrared limit, the planar energy limit, or the coefficient problem.
