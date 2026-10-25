# Trimer current in the original massive window

**Batch 90 continuation.** The [fixed-rank square and terminal insertion](rank-four-regularized-square.md#actual-terminal-insertion-at-fixed-child-rank) extend this actual-source argument to every fixed child cutoff. A deterministic slow cutoff tends to infinity, but its growth rate and the signed current above it remain uncontrolled.

## Result

The corrected rank-three square controls every actual trimer-leaf current at the required strict charge scale, including trimers beside arbitrary higher-rank core spectators. No bounded-rank norm-capture premise is needed. For the original rank-$N$ terminal map $F_N$, the complete sum $M_{\le3,\alpha}$ of rank-two and rank-three leaf curvatures obeys

$$
\boxed{
\|P_NF_N^*M_{\le3,\alpha}F_NP_N\|
=o(N^{-1/2}),\qquad
P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N),
\quad 0<a_*<b_*<\infty.
}
\tag{1}
$$

The same conclusion holds for the trimer terms alone. The previously proved all-dimer bound remains $O(N^{-1})$. Consequently any normalized positive eigenmultiplet in this massive window must satisfy

$$
\boxed{
\operatorname{Re}\langle\eta_N\Gamma_\alpha,
M_{\ge4,\alpha}\eta_N\rangle
=\frac{\sqrt{\varepsilon_N}}3
+o(\sqrt{\varepsilon_N}),\qquad \eta_N=F_N\Psi_N.
}
\tag{2}
$$

The remaining signed current includes every original higher-rank core. Neither its smallness nor its absence is proved. This is a batch-89 derivation, pending independent review; the original existence question remains unresolved.

## Fixed child estimate and its debit

Let $B_{n,\alpha}(e)=\mathbf1_{[0,e]}(H_n)M_{n,\alpha}\mathbf1_{[0,e]}(H_n)$ for $n=2,3$. The [rank-three correlated-current theorem](rank-three-correlated-current.md) and the [rank-two energy-column theorem](rank-two-curvature-energy-column.md) supply one function $\eta_{\le3}(e)\to0$, uniform over this finite set of ranks and all sixteen charges, such that

$$
\boxed{
B_{n,\alpha}(e)^2
\le\eta_{\le3}(e)^2(H_n+e^2),
\qquad n=2,3.
}
\tag{3}
$$

For rank two its existing square $2C_2^2eH_2+2C_0^2e^3P_{0,2}$ is bounded by (3) after choosing an $O(\sqrt e)$ contribution to $\eta_{\le3}$. For rank three, (3) includes the whole parent zero kernel and every proper-child zero transition through its regularizer. Its norm debit is $e\eta_3(e)=o(e)$ per child. No inverse-energy estimate on a proper-child zero input is assumed.

The floors used to prove the intrinsic rank-three theorem are fixed once for the canonical physical operator $H_3$. They do not grow with the external rank $N$. In particular, evaluating (3) on a trimer coefficient extracted by a growing-floor rank-$N$ forest does not change its constants or replace the ordinary physical child by a Dirichlet core operator.

## Product with higher-rank spectators

On each actual terminal pattern $\sigma$, let $\mathcal I_\sigma$ consist of all leaves of ranks two or three, and put

$$
H_{\le3,\sigma}=\sum_{a\in\mathcal I_\sigma}H_{n_a},\qquad
M_{\le3,\sigma,\alpha}
=\sum_{a\in\mathcal I_\sigma}
\left(\prod_{b<a}\Pi_b\right)M_{n_a,\alpha},\qquad
p_*:=\sup_\sigma|\mathcal I_\sigma|\le N/2.
\tag{4}
$$

All higher-rank child spaces, free centers and labels remain spectators. The parity strings retain preceding higher-rank factors. After the individual $[0,e]$ compressions the graded child operators are bounded, self-adjoint and odd. Their anticommutators vanish between distinct leaves, before imposing a total-energy cutoff. Thus (3) gives

$$
\boxed{
\|\mathbf1_{[0,e]}(H_{\le3})M_{\le3,\alpha}
\mathbf1_{[0,e]}(H_{\le3})\|
\le\eta_{\le3}(e)\sqrt{e+p_*e^2}.
}
\tag{5}
$$

Here the notation includes the direct sum over every terminal pattern. The accumulated identity debit is $p_*e^2$, not $p_*e$ or $p_*^2e^2$. At $p_*=O(N)$ and $e\asymp N^{-1}$ it is of the same order as the total energy $e$ and retains the vanishing prefactor $\eta_{\le3}(e)$. Applying exactly the same argument with only rank-three leaves proves the trimer-only version, with $p_*\le N/3$.

## Complete source insertion

Let $T_\alpha$ be the actual ordinary terminal product charge, including every physical child and free center. It obeys

$$
T_\alpha^2\ge H_{\le3},\qquad
[T_\alpha,H_{\le3}]=0
\quad\hbox{in the strong spectral sense}.
\tag{6}
$$

For any parent spectral projection $P$ supported in $(0,E]$, let $r_E=\|(T_\alpha F-FQ_{N,\alpha})P\|$ be its complete canonical source norm. Fix $c>1$, and split the actual coefficient by $H_{\le3}$ at $c^2E$, writing its low and high parts as $U$ and $V$. The [dominating-charge insertion already used for dimers](dimer-mass-current-column.md#actual-source-insertion) applies without alteration to (6):

$$
\|V\|\le\frac{r_E}{(c-1)\sqrt E},\qquad
\|H_{\le3}^{1/2}V\|\le\frac c{c-1}r_E.
\tag{7}
$$

Only the low-rank leaf Hamiltonian is observed; the high-rank spectator charges remain in $T_\alpha$ when its high-energy inverse is used. The signed form envelope for this fixed finite set of observed child ranks is

$$
|M_{\le3,\alpha}[z,z]|
\le C_{2,3}\left(
\|H_{\le3}^{1/2}z\|^2
+\sqrt{p_*}\,\|H_{\le3}^{1/2}z\|\,\|z\|
\right).
\tag{8}
$$

Its constant involves ranks two and three alone and is valid with arbitrary entanglement with the remaining physical factors. The positive sandwich and polarization in [the bounded-child source calculation](bounded-child-mass-current.md#source-insertion-and-its-count-dependence) consequently bound the entire high diagonal and both mixed terms. Combining that bound with (5) gives

$$
\boxed{
\begin{aligned}
\|PF^*M_{\le3,\alpha}FP\|
\le{}&\eta_{\le3}(c^2E)
\sqrt{c^2E+p_*c^4E^2}\\
&+C_{2,3,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{\sqrt E}\right).
\end{aligned}
}
\tag{9}
$$

The same sandwich handles a right charge involution $\Gamma_\alpha$ in a finite actual multiplet. No derivative of the source is taken, and the explicit $\sqrt{p_*}$ source factor remains. For $p_*=0$ the observed curvature vanishes identically.

## Original forest and necessary current

Use the unchanged sufficient original floor

$$
R_N=C_*(N)N^{227/14},\qquad C_*(N)\to\infty.
\tag{10}
$$

The [complete original massive-band estimate](forest-suffix-source-current.md#original-massive-band), already used in the dimer theorem, gives

$$
\begin{aligned}
r_N&\le C_{b_*}\left(
C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}\right)
=o(N^{-3/2}),\\
\|P_N\mathcal E_{{\rm for},N,\alpha}P_N\|
&\le C_{b_*}\left(C_*^{-7/4}
+C_*^{-1/2}N^{-17/28}\right)N^{-1/2}
=o(N^{-1/2}).
\end{aligned}
\tag{11}
$$

These are the full canonical source and physical current error, retaining every original fast, gate, normal, scalar, inherited, core and mixed-connection term. The finite sixteen-charge root-mean-square convention changes only a fixed constant when a charge is selected.

Apply (9) with $P=P_N$ and $E=b_*/(2N)$. Its low term is $\eta_{\le3}(c^2b_*/(2N))O(N^{-1/2})=o(N^{-1/2})$; its high/mixed source remainder is $o(N^{-1})$. This proves (1) on the actual unfiltered physical input. The trimer-only insertion gives the same strict scale without any restriction on the other leaf ranks.

Finally, the unchanged weak physical current identity on a normalized actual eigenmultiplet gives

$$
\operatorname{Re}\langle\eta_N\Gamma_\alpha,
M_{{\rm stop},\alpha}\eta_N\rangle
=\frac{q_N}{3}+o(q_N),\qquad
q_N=\sqrt{\varepsilon_N},\qquad
M_{{\rm stop},\alpha}
=M_{\le3,\alpha}+M_{\ge4,\alpha}.
\tag{12}
$$

Singleton curvature is zero. Since $q_N\asymp N^{-1/2}$, (1) removes the first signed term and proves (2). This concerns all rank-two and rank-three leaves on all actual labels, not only patterns made entirely from small children. No bounded-rank capture hypothesis and no high-rank envelope constant enter the deduction.

A proof that the remaining actual rank-at-least-four leaf current is $o(q_N)$ would exclude a massive point sequence. Small norm of the corresponding labels alone would not supply that signed-current estimate. The root core and the other higher-rank cores remain part of this concrete unresolved term.

## Provenance

This short continuation uses the new rank-three corrected square and the existing dimer source insertion with the observed child set enlarged to ranks two and three. The unit entry was reread earlier in this batch. Only this new own-unit note is written; no older proof, shared metadata or commit is changed. The Markdown style skill is applied. No external source, other research unit, forum or AGENTS2.md is used, and no unchanged proof is broadly re-audited. All new mathematical conclusions await independent review.
