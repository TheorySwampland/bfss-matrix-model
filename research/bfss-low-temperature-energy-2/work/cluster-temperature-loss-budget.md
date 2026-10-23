# Cluster temperature-loss budget

Natural normal widths and the weighted separation scale are algebraically compatible with a rank-defect heat induction. The coefficient lost at a rank-\(n\) split can be chosen proportional to the fraction outside its largest child. This charges both the nonlinear supercharge error and every inherited temperature loss to \(n^2-\sum_i n_i^2\), including along a chain of one-color splits. For a sufficiently small proportionality constant, the effective inverse temperature times every normal gap remains uniformly positive down the entire tree.

The [entry](../ENTRY.md) was read in full. This note uses only the exact [cross-block nonlinear rank budget](cross-block-nonlinear-rank-budget.md) and elementary tree accounting. The assumptions on normal widths and separations are explicit hypotheses. No physical tube cover, local normal heat comparison, or factorization of the shared gauge constraint is supplied here. The deduction has not undergone independent review.

## Split data

Let a finite rooted tree have root rank \(N\). At a nonterminal node \(v\), its children have positive ranks summing to \(n_v\). Define

\[
q_v=n_v-\max_{i\prec v}n_i,
\qquad
\Delta_v=n_v^2-\sum_{i\prec v}n_i^2.
\tag{1}
\]

Every nontrivial split has \(0<q_v<n_v\), and

\[
n_vq_v\le\Delta_v,\qquad
\sum_v\Delta_v=N^2-\sum_{l\text{ terminal}}n_l^2\le N^2.
\tag{2}
\]

The matrix-model coupling in all descendants remains the original ambient \(N\). Suppose each nonterminal node has a normal gap \(g_v>0\) and an operator-norm tube width \(K_v\) satisfying

\[
\boxed{
g_v^2\ge\kappa\frac N{q_v},
\qquad
K_v\le B g_v^{-1/2},
}
\tag{3}
\]

for constants \(\kappa>0\) and \(B<\infty\) independent of rank and depth. For example, a separation bound \(g_{ij}^2\ge\kappa N/\mu_{ij}\) for every pair of children, with \(\mu_{ij}=n_in_j/(n_i+n_j)\), implies the first inequality for \(g_v=\min_{i<j}g_{ij}\): every \(\mu_{ij}\le q_v\). This is only a sufficient numerical implication; existence of such separated charts is not asserted.

Fix \(0<c\le1/2\), and choose the local square-comparison parameter

\[
\varepsilon_v=c\frac{q_v}{n_v}.
\tag{4}
\]

## Nonlinear debt

At ambient coupling \(N\), the transverse quartic term in a rank-\(n_v\) block obeys

\[
\|L_{\alpha,v}(Y)\|^2
\le144\frac N{n_v}\Delta_vK_v^4.
\tag{5}
\]

This is the earlier rank estimate with the coefficient of the quartic potential kept equal to \(N\). The local bounded-perturbation inequality therefore costs at most

\[
\begin{aligned}
144\varepsilon_v^{-1}\frac N{n_v}\Delta_vK_v^4
&\le\frac{144B^4}{c}\frac N{q_vg_v^2}\Delta_v\\
&\le\frac{144B^4}{c\kappa}\Delta_v.
\end{aligned}
\tag{6}
\]

Its sum over the tree is at most \(144B^4N^2/(c\kappa)\). Factors inherited from earlier square comparisons lie in \((0,1]\) and only reduce this additive debt.

## Temperature inherited by a descendant

Let

\[
\vartheta_v=\prod_{a\text{ a strict ancestor of }v}(1-\varepsilon_a),
\qquad \vartheta_{\mathrm{root}}=1.
\tag{7}
\]

For every child \(w\) of \(v\), put \(t=n_w/n_v\). Since \(q_v\le n_v-n_w\), concavity of \(t^c\) on \([0,1]\) gives

\[
1-\varepsilon_v
\ge1-c(1-t)\ge t^c.
\]

Multiplication along the path to \(v\) proves

\[
\boxed{\vartheta_v\ge(n_v/N)^c.}
\tag{8}
\]

The gap assumption then yields

\[
\begin{aligned}
\vartheta_vg_v
&\ge\sqrt\kappa
\left(\frac{n_v}{N}\right)^c\sqrt{\frac N{q_v}}\\
&=\sqrt\kappa
\left(\frac{n_v}{N}\right)^{c-1/2}
\sqrt{\frac{n_v}{q_v}}
\ge\sqrt\kappa.
\end{aligned}
\tag{9}
\]

If the fast term at node \(v\) also inherits that node's own factor \(1-\varepsilon_v\), its product is still at least \((1-c)\sqrt\kappa\). Thus an all-level matched normal oscillator bound depending only on \(\beta\vartheta_vg_v\) would remain uniformly bounded per normal degree of freedom on every compact positive inverse-temperature interval. This deduction does not require a minimum terminal rank.

## Entropy accounting

There is a second form of the budget that applies even when a local heat estimate has a logarithmic temperature cost. Since \(\varepsilon_v\le c\le1/2\),

\[
n_v^2[-\log(1-\varepsilon_v)]
\le2cn_vq_v\le2c\Delta_v.
\tag{10}
\]

Assign weight \(\Delta_v\) to every nonterminal node and weight \(n_l^2\) to every terminal node. The sum of weights in any subtree rooted at \(a\) is exactly \(n_a^2\). Consequently, expanding the ancestor products in (7) and changing the order of summation gives

\[
\boxed{
\sum_{v\text{ nonterminal}}\Delta_v\log\vartheta_v^{-1}
+\sum_{l\text{ terminal}}n_l^2\log\vartheta_l^{-1}
\le2c\sum_a\Delta_a\le2cN^2.
}
\tag{11}
\]

Including a node's own loss in its weight only adds another sum bounded by the right side of (10). Thus the estimate also covers that convention.

The ambient-coupling rescaling of a rank-\(n\) BFSS block is \(H_{N|n}\simeq(n/N)^{1/3}H_n\), obtained by \(X=(n/N)^{1/3}Z\). Its terminal temperature cost has the usual bound

\[
\sum_l n_l^2\log\frac N{n_l}
\le\sum_l n_l^2\left(\frac N{n_l}-1\right)
=N^2-\sum_l n_l^2
\le N^2.
\tag{12}
\]

Equations (6), (9), (11), and (12) show that the numerical induction budgets are compatible. They do not establish the required local operator comparison or the ordinary physical heat estimate to which those budgets would be applied. In particular, constructing a complete cover with the natural widths in (3), preserving the normal oscillator cancellation, and retaining the shared residual singlet constraint remain separate analytic tasks.
