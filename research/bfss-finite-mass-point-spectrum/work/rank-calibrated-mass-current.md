# Rank-calibrated massive current

Batch 92 continuation: the [physical core-resolvent bridge](core-resolvent-calibration.md) bounds the intrinsic reduced Hardy constant through a whole-zero-subtracted growing-core heat-capacity integral, or through a compact Birman--Schwinger gap. It retains the exterior onset, complete local zero operator and integrated boundary error. The original forest has an explicit positive-scale resolvent source debit, which is not uniform at zero energy. Useful rank bounds remain unproved.

## Result

The fixed-rank normal form gives a quantitative calibration that can be kept inside the actual terminal energy budget. This avoids replacing every child by the largest observed rank. The resulting positive observable includes all large cores and must stay bounded away from zero on any massive positive point sequence.

The complete canonical source constants can be absorbed by enlarging the original forest floor. The intrinsic calibration constants cannot presently be bounded uniformly in rank. Thus this note supplies an actual growing-rank observable criterion and a precise sufficient cutoff-growth condition, but no unconditional power, logarithmic or iterated-logarithmic cutoff.

This is a batch-91 derivation, pending independent review. The inputs are the published [fixed-rank corrected square and normal form](rank-four-regularized-square.md), the [signed physical envelope](physical-charge-form-envelope.md), and the [complete original forest source and current](forest-suffix-source-current.md). The original existence question remains unresolved.

## A finite calibration at each rank

Let $B_{n,\alpha}(e)=\mathbf1_{[0,e]}(H_n)M_{n,\alpha}\mathbf1_{[0,e]}(H_n)$. The normal-form proof supplies constants $L_n,C_{n,\delta}<\infty$ such that, for every fixed $\delta>0$,

$$
\|B_{n,\alpha}(e)(H_n+e^2)^{-1/2}\|
\le\delta+(L_n+C_{n,\delta})\sqrt e
\tag{1}
$$

on its stated small-energy interval. Here $L_n$ includes the bounded-current, second-primitive, graph-form and whole-zero contributions; $C_{n,\delta}$ is the actual remainder constant after the coherent geometric choices. Neither is asserted to have favorable rank growth.

There is no difficulty extending the numerical bound to $0<e\le1$. If its initial validity threshold is $e_{*,n}\le1$, the signed envelope gives $\|B_n(e)\|\le C_n(e+\sqrt e)$. For $e\ge e_{*,n}$, its regularized column is at most $2C_ne^{-1/2}\le(2C_n/e_{*,n})\sqrt e$. Consequently one may choose a finite positive number

$$
k_n(\delta)\ge
\max\{1,L_n+C_{n,\delta},2C_n/e_{*,n}\}
\tag{2}
$$

and obtain (1) with $k_n(\delta)$ in place of its coefficient for every $0<e\le1$. An unnecessary validity threshold can simply be set to one. Write $K_m(\delta)=\max_{2\le n\le m}k_n(\delta)$.

The calibration is a bound for the canonical physical operator, independent of the external forest used to observe that child. Its dependence on reduced Hardy constants, whole-ground moments, original local floors and coherent comparison constants remains in (2).

## Heterogeneous graded square

Fix an actual terminal pattern and retain all its interacting leaves, of ranks $n_a$. Put $k_a=k_{n_a}(\delta)$ and $H_{\rm int}=\sum_aH_{n_a}$. On the product of the individual $[0,e]$ intervals, the graded odd child operators anticommute. Their squared sum is the sum of their squares. Equation (1) therefore yields the form inequality

$$
S(e)^2\le
\sum_a(\delta+k_a\sqrt e)^2(H_{n_a}+e^2).
\tag{3}
$$

The same statement holds after direct sum over every actual terminal pattern, with all centers and labels retained. The total-internal-energy projection is applied only after (3); it need not preserve the individual anticommutators.

For a vector or finite multiplet $U$ with total internal energy at most $e$, define

$$
\begin{aligned}
\mathcal A_e[U]&=\sum_a\langle U,(H_{n_a}+e^2)U\rangle,\\
\mathcal W_{\delta,e}[U]&=
\sum_a k_{n_a}(\delta)^2
\langle U,(H_{n_a}+e^2)U\rangle.
\end{aligned}
\tag{4}
$$

Both sums include the pattern weights. Minkowski's inequality in the direct sum of the child energy spaces gives the sharper consequence

$$
\boxed{
|\langle U\Gamma_\alpha,M_{{\rm stop},\alpha}U\rangle|
\le\|U\|\left(
\delta\sqrt{\mathcal A_e[U]}
+\sqrt e\sqrt{\mathcal W_{\delta,e}[U]}
\right).
}
\tag{5}
$$

No maximum child rank or product-state premise is used. The whole-zero and proper-child-zero debit remains in the $e^2$ terms.

## Paying the full source at growing rank

Let $A_N\ge1$ dominate the signed envelope constants of every rank $2\le n\le N$, including the fixed numerical amplification factors. No bound on its growth is assumed. Choose the original floor factor and floor as

$$
C_*(N)=N A_N,\qquad
R_N=C_*(N)N^{227/14}.
\tag{6}
$$

The established complete source then satisfies

$$
r_N\le C_b\left(
A_N^{-7/4}N^{-13/4}+A_N^{-1}N^{-39/7}\right).
\tag{7}
$$

For an input in a fixed massive window, the entire high-energy and mixed-current insertion error is at most $C A_N\sqrt N(r_N+r_N^2/\sqrt E)$, where $E\asymp N^{-1}$. After division by the physical charge scale, it is bounded by

$$
C\left(A_NNr_N+A_NN^{3/2}r_N^2\right)=o(1).
\tag{8}
$$

For example its first term is $O(A_N^{-3/4}N^{-9/4}+N^{-32/7})$. The complete original physical current error also remains $o(N^{-1/2})$, because $C_*(N)\to\infty$.

Thus the arbitrary growth of the global signed-envelope constants is not a separate obstacle to using (5) on the original physical input. Equation (6) is a deterministic mathematical choice, not a claim that these constants have been numerically computed. It enlarges the retained cores and supplies no norm-capture or core-energy estimate. Every such core remains in the observable (4).

## A necessary observable on a massive point sequence

Suppose an actual normalized positive eigenmultiplet has energy $\varepsilon_N$ with $a_*/(2N)\le\varepsilon_N\le b_*/(2N)$. Fix $c>1$, set $e_N=c^2\varepsilon_N$, and use the actual spectral observation

$$
U_N=\mathbf1_{[0,e_N]}(H_{\rm int})F_N\Psi_N.
\tag{9}
$$

The full terminal charge contains all physical children, satisfies $T_\alpha^2\ge H_{\rm int}$, and strongly commutes with it. Equations (7)--(8) justify this observation in the complete original current, giving

$$
\operatorname{Re}\langle U_N\Gamma_\alpha,
M_{{\rm stop},\alpha}U_N\rangle
=\frac{\sqrt{\varepsilon_N}}3+o(\sqrt{\varepsilon_N}).
\tag{10}
$$

The filtered vector in (9) estimates the original current; it is not substituted as a new geometric coefficient. Since its norm is at most one, its internal energy is at most $e_N$, and there are at most $N/2$ interacting leaves,

$$
\mathcal A_{e_N}[U_N]
\le A_{b_*,c}\varepsilon_N,
\qquad A_{b_*,c}=c^2(1+c^2b_*/4).
\tag{11}
$$

Combining (5), (10) and (11) proves the concrete necessary lower bound

$$
\boxed{
\liminf_{N\to\infty}\mathcal W_{\delta,e_N}[U_N]
\ge\frac1{c^2}
\left(\frac13-\delta\sqrt{A_{b_*,c}}\right)_+^2.
}
\tag{12}
$$

For any fixed $\delta<1/(3\sqrt{A_{b_*,c}})$, the right side is strictly positive. Proving that this particular actual observable tends to zero would exclude the sequence. No rank-dependent constant has been suppressed in that criterion.

To display its two costs separately, let $\mathfrak e_N(n)$ be the summed actual internal energy of rank-$n$ leaves in $U_N$, and let $\mathfrak p_N(n)$ be their expected count. Then

$$
\begin{gathered}
\mathcal W_{\delta,e_N}[U_N]
=\sum_{n=2}^N k_n(\delta)^2
\left(\mathfrak e_N(n)+e_N^2\mathfrak p_N(n)\right),\\
\sum_n\mathfrak e_N(n)\le e_N,
\qquad \sum_n n\mathfrak p_N(n)\le N.
\end{gathered}
\tag{13}
$$

The count debit has the rank-budget bound

$$
e_N^2\sum_n k_n(\delta)^2\mathfrak p_N(n)
\le e_N^2N\max_{2\le n\le N}\frac{k_n(\delta)^2}{n}.
\tag{14}
$$

This can be substantially smaller than using the largest calibration times a raw number of leaves. The energy term still depends on the actual distribution of energy among large cores. Small norm on those labels alone does not bound it.

## An explicit growth criterion for a proposed cutoff

Let $m(N)\le N$ be any proposed deterministic cutoff. The same observation applied only to ranks at most $m(N)$, with the full source already paid by (6), gives a strict $o(N^{-1/2})$ current whenever

$$
\boxed{
\frac{K_{m(N)}(\delta)}{\sqrt N}\longrightarrow0
\quad\text{for every fixed }\delta>0.
}
\tag{15}
$$

Indeed (5) is at most $C_{b_*,c}\sqrt{\varepsilon_N}\,[\delta+K_{m(N)}(\delta)\sqrt{\varepsilon_N}]$. Take $N\to\infty$ first and then $\delta\downarrow0$. No rate of dependence on $\delta$ is needed.

| Calibration estimate, for each fixed $\delta$ | Sufficient cutoff |
| --- | --- |
| $K_m(\delta)\le C_\delta m^A$ | $m(N)=N^\kappa$, $\kappa<1/(2A)$ |
| $K_m(\delta)\le\exp(C_\delta m^A)$ | $m(N)=o((\log N)^{1/A})$ |
| $K_m(\delta)\le\exp(\exp(C_\delta m^A))$ | $m(N)=o((\log\log N)^{1/A})$ |

These are conditional consequences, not established BFSS estimates. A single-rank application is sharper for exclusion: for any fixed $\delta<1/3$, a bound $k_N(\delta)=o(\sqrt N)$ would contradict the point-state Ward value directly in every compact massive window. The current evidence does not establish that bound.

## Remaining intrinsic obstruction

The exterior onset in [weighted global selection](binary-global-selection.md) is obtained by a fixed-rank compactness/profile argument and has no quantitative upper rank bound. The reduced Hardy gap similarly comes from a global weighted compactness argument. Whole-ground moments are finite uniformly on each fixed kernel, but their constants depend on that onset. The successive coherent collar constants and the finite normal-form remainders retain these quantities.

Accordingly (2) does not currently yield any of the growth hypotheses in the table. The explicit polynomial factors in the original local extraction and source do not bound the missing global Hardy and moment constants. Enlarging the external floor pays (8), but cannot improve those intrinsic constants or force (13) to vanish.

The new endpoint is therefore (12)--(14): a positive lower bound on an actual calibration-weighted energy/count observable of all terminal children, including growing-rank cores. Controlling this observable, or establishing suitable intrinsic calibration growth, is a sufficient forward target. No such control is claimed, and no positive eigenstate sequence is constructed.

## Provenance

The unit entry was reread in full for batch 91. One focused helper extracted the calibration dependence and source-floor criterion from the published normal form. The route lead retained the heterogeneous graded energy budget, derived the actual necessary observable and its rank-weighted count debit, and kept the unresolved global constants explicit. Only this new own-unit note is written. No older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The Markdown style skill is applied. All new mathematical conclusions await independent review.
