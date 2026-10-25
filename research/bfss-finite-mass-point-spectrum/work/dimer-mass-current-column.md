# Dimer current from the physical energy column

**Batch 89 continuation.** The [rank-three corrected square](rank-three-correlated-current.md) is now proved. Its [complete terminal insertion](trimer-mass-current-column.md) extends subleading massive-current control to every rank-two/three leaf, including patterns with higher-rank cores, and moves the necessary leading signed current to leaves of rank at least four. The sharper dimer-only $O(N^{-1})$ estimate below is unchanged.

**Batch 87 continuation.** The [rank-three channel analysis](rank-three-channel-zero-column.md) identifies a conditional obstruction to a pure higher-rank inverse column and formulates a bounded channel-zero square correction. Its natural $O(e^{3/2})$ debit would still be harmless for the massive-current product estimate. The actual all-dimer result below remains unchanged; the corrected rank-three square is unproved.

## Result and scope

The actual rank-two positive-input energy column controls the sum of all dimer curvature terms by the total dimer energy. On a terminal product with $p$ dimers and total dimer energy at most $e$, the resulting bound is

$$
\boxed{
\|\mathbf1_{[0,e]}(H_{\rm d})M_{{\rm d},\alpha}
\mathbf1_{[0,e]}(H_{\rm d})\|
\le\sqrt2C_2e+\sqrt{2p}\,C_0e^{3/2}.
}
\tag{1}
$$

Every other physical child, free center, and label remains as a spectator. In particular the estimate applies to dimers inside terminal patterns that also contain high-rank cores. No child point-spectrum restriction is used; the entire low positive continuous spectrum and each whole zero eigenspace are included.

For the original rank-$N$ forest at its established sufficient floor $R=C_*(N)N^{227/14}$ with $C_*(N)\to\infty$, the complete canonical source implies that the actual current of all rank-two leaves is $O(N^{-1})$ on a fixed massive window. If a normalized positive point state exists in that window, the complete physical current identity consequently forces

$$
\boxed{
\operatorname{Re}\langle\eta_N\Gamma_\alpha,
M_{\ge3,\alpha}\eta_N\rangle
=\frac{\sqrt{\varepsilon_N}}3
+o(\sqrt{\varepsilon_N}).
}
\tag{2}
$$

Here $\eta_N$ is its actual full terminal coefficient and $M_{\ge3}$ is the sum of curvature terms of leaves of rank at least three. This is a necessary signed-current condition on any such state, not an assumption that a bounded-rank row captures it. A proof that this remaining signed current is $o(\sqrt{\varepsilon_N})$ would exclude the state. No such capture or high-rank current estimate is proved here.

This is a batch-86 derivation, pending independent review. Its new input is [the actual rank-two energy column](rank-two-curvature-energy-column.md#result). It uses [the bounded-child source insertion](bounded-child-mass-current.md#source-insertion-and-its-count-dependence) and [the complete original massive-band source and current](forest-suffix-source-current.md#original-massive-band) at their stated scope. Only this new note is written; the original maps, floors, gates, mixed connections and core outputs are retained.

## Whole-child square bound

Fix one physical rank-two charge and write

$$
H=H_2,\qquad P_0=\mathbf1_{\{0\}}(H),\qquad
P_e^+=\mathbf1_{(0,e]}(H),\qquad P_e=P_0+P_e^+,
\qquad B_\alpha(e)=P_eM_{2,\alpha}P_e.
\tag{3}
$$

The new fixed-rank theorem gives constants $e_*>0$ and $C_2<\infty$, uniform over the sixteen charges, such that

$$
\|P_eM_{2,\alpha}P_h^+H^{-1/2}\|
\le C_2\sqrt e,
\qquad 0<h\le e\le e_*.
\tag{4}
$$

The inverse-input operator is the bounded extension from positive intervals $[\delta,h]$ as $\delta\downarrow0$. Thus (4) covers arbitrarily small positive continuous input energies. The constant is fixed once for the physical rank-two operator. It is independent of the increasing-rank forest floor used to produce a coefficient.

The whole-kernel Ward identity, with $f=r^2/2$ and $C_0=\|fP_0\|/3$, gives

$$
P_0M_{2,\alpha}P_0=0,\qquad
\|P_eM_{2,\alpha}P_0\|\le C_0e^{3/2},\qquad
\|P_0M_{2,\alpha}P_h^+H^{-1/2}\|\le C_0h.
\tag{5}
$$

The zero-output contribution is already included in (4). Splitting a vector's positive and zero inputs and using $(a+b)^2\le2a^2+2b^2$ yields the positive form inequality

$$
\boxed{
B_\alpha(e)^2
\le2C_2^2eH+2C_0^2e^3P_0.
}
\tag{6}
$$

It holds on the whole child space after extending $B_\alpha(e)$ by zero outside $P_e$. The unbounded first term on the right is interpreted as a form. No finite-dimensional approximation to $P_0$ is made.

## Graded product with arbitrary physical spectators

Let a terminal pattern $\sigma$ have leaves of ranks $n_a$, with $\sum_an_a=N$. Write $\mathcal D_\sigma=\{a:n_a=2\}$ and $p_\sigma=|\mathcal D_\sigma|\le N/2$. On its ordinary graded product define

$$
H_{{\rm d},\sigma}=\sum_{a\in\mathcal D_\sigma}H_{2,a},\qquad
M_{{\rm d},\sigma,\alpha}
=\sum_{a\in\mathcal D_\sigma}
\left(\prod_{b<a}\Pi_b\right)M_{2,a,\alpha}.
\tag{7}
$$

The parity strings include preceding high-rank factors. They are genuine spectator unitaries for each dimer. Compress each dimer separately by $P_e$ and let $\widetilde B_a(e)$ be its graded lift. These operators are bounded, self-adjoint and odd. Therefore

$$
\{\widetilde B_a(e),\widetilde B_c(e)\}=0\quad(a\ne c),
\qquad
S_\sigma(e)^2=\sum_{a\in\mathcal D_\sigma}B_a(e)^2,
\qquad S_\sigma(e)=\sum_a\widetilde B_a(e).
\tag{8}
$$

The total dimer-energy projection $P_{{\rm d},\sigma}(e)=\mathbf1_{[0,e]}(H_{{\rm d},\sigma})$ is a subprojection of the product of the individual $P_e$. One first uses (8) before this total-energy compression. Equation (6) gives

$$
S_\sigma(e)^2
\le2C_2^2eH_{{\rm d},\sigma}
+2C_0^2e^3\sum_{a\in\mathcal D_\sigma}P_{0,a}.
\tag{9}
$$

Since $\sum_aP_{0,a}\le p_\sigma I$, compression of (9) proves (1). In particular, no assertion that the total-energy projection itself preserves the anticommutators is required.

Take the direct sum over every actual terminal pattern. Let $H_{\rm d}$ and $M_{{\rm d},\alpha}$ be the resulting operators, and put $p_* =\sup_\sigma p_\sigma\le N/2$. Every high-rank child and all free centers remain untouched. The same proof gives

$$
\|\mathbf1_{[0,e]}(H_{\rm d})M_{{\rm d},\alpha}
\mathbf1_{[0,e]}(H_{\rm d})\|
\le\sqrt2C_2e+\sqrt{2p_*}\,C_0e^{3/2}.
\tag{10}
$$

At $e\asymp N^{-1}$ this is $O(N^{-1})$, even when the number of dimers is of order $N$. The total child energy in (9), rather than a sum of individual low-window norm bounds, is what supplies this improvement.

## Actual source insertion

Let $F$ be the actual full terminal contraction, and let $T_\alpha$ be its ordinary canonical product charge. It contains all physical child charges, including ranks above two, and all free center charges. Hence

$$
T_\alpha^2=\sum_{\text{all leaves }a}H_{n_a}+H_{\rm center}
\ge H_{\rm d},\qquad
[T_\alpha,H_{\rm d}]=0
\tag{11}
$$

in the strong spectral sense. The ordinary full child spaces are used even for spatially localized core coefficients; no Dirichlet or finite-box child Hamiltonian is introduced.

Let $P$ be any physical parent spectral projection supported in $(0,E]$, with $E\le1$, and define the complete canonical source norm

$$
r_E=\|(T_\alpha F-FQ_{N,\alpha})P\|.
\tag{12}
$$

All original retained connections are included in this canonical residual. Fix $c>1$ and set

$$
U=\mathbf1_{[0,c^2E]}(H_{\rm d})FP,
\qquad
V=\mathbf1_{(c^2E,\infty)}(H_{\rm d})FP.
\tag{13}
$$

The dominating-charge insertion using (11) gives

$$
\|V\|\le\frac{r_E}{(c-1)\sqrt E},\qquad
\|H_{\rm d}^{1/2}V\|\le\frac c{c-1}r_E.
\tag{14}
$$

For example, on the high subspace the inverse of $T_\alpha$ has norm at most $(c\sqrt E)^{-1}$, so the equation can be solved by a convergent Neumann series against the parent charge of norm at most $\sqrt E$. The existing center and high-rank charges remain in $T_\alpha$ throughout.

The signed physical envelope applied only to the dimer terms is

$$
|M_{{\rm d},\alpha}[z,z]|
\le C_2'\left(
\|H_{\rm d}^{1/2}z\|^2
+\sqrt{p_*}\,\|H_{\rm d}^{1/2}z\|\,\|z\|
\right).
\tag{15}
$$

Its constant concerns rank two alone. Arbitrary entanglement with the remaining physical children is allowed. The positive sandwich obtained by Young's inequality in (15), followed by (14), gives the full high and mixed contribution

$$
\left\|P F^*M_{{\rm d},\alpha}FP-U^*M_{{\rm d},\alpha}U\right\|
\le C_{2,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{\sqrt E}\right).
\tag{16}
$$

This is the same actual source insertion as in the bounded-child current theorem, now with only the dimer Hamiltonian observed. Combining (10) and (16), provided $c^2E\le e_*$, yields

$$
\boxed{
\|P F^*M_{{\rm d},\alpha}FP\|
\le\sqrt2C_2c^2E
+\sqrt{2p_*}\,C_0c^3E^{3/2}
+C_{2,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{\sqrt E}\right).
}
\tag{17}
$$

The same estimate holds for a right charge involution $\Gamma_\alpha$ in a finite actual multiplet, by polarization of the signed sandwich. No derivative of the source is taken. The count factor in the high-energy source remainder has not been erased; $r_E=o(N^{-1})$ suffices to make it $o(N^{-1/2})$ when $E\asymp N^{-1}$ and $p_*\le N/2$.

## Original massive band

Keep the actual physical projector and original forest

$$
P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N),\qquad
0<a_*<b_*<\infty,\qquad
R_N=C_*(N)N^{227/14},\qquad C_*(N)\to\infty.
\tag{18}
$$

The established complete canonical prefix-source estimate, including the final map $F_N$, is

$$
r_N
\le C_{b_*}\left(
C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}
\right)
=o(N^{-3/2}).
\tag{19}
$$

The finite root-mean-square convention for the sixteen charges only changes the fixed constant when a single charge is selected. Apply (17) with $E=b_*/(2N)$. Its low terms are $O(N^{-1})$, and its source remainder is $o(N^{-1})$. Therefore the actual full terminal row satisfies

$$
\boxed{
\|P_NF_N^*M_{{\rm d},\alpha}F_NP_N\|
\le\frac{C_{b_*,c}}N+o(N^{-1}).
}
\tag{20}
$$

This is a band estimate on the original physical input, not a replacement of that input by a canonical filtered packet. It includes dimer terms on every terminal label, including labels with high-rank cores. The intrinsic rank-two constant in (4) is fixed independently of the growing original floor $R_N$.

The complete original current has the exact form

$$
i[Q_{N,\alpha},A_{{\rm for},N}]-Q_{N,\alpha}
=-3F_N^*M_{{\rm stop},\alpha}F_N
+\mathcal E_{{\rm for},N,\alpha},
\tag{21}
$$

and its already proved error bound is

$$
\|P_N\mathcal E_{{\rm for},N,\alpha}P_N\|
\le C_{b_*}
\left(C_*^{-7/4}+C_*^{-1/2}N^{-17/28}\right)N^{-1/2}
=o(N^{-1/2}).
\tag{22}
$$

Every original fast, gate, scalar, normal, core, inherited and mixed-connection term remains in (19)–(22). A fixed large $C_*$ would give a small charge-scale coefficient; the displayed little-$o$ statements use $C_*(N)\to\infty$.

## Necessary high-rank current

Suppose an actual normalized positive eigenmultiplet has energy $\varepsilon_N\in[a_*/(2N),b_*/(2N)]$. Put

$$
q_N=\sqrt{\varepsilon_N},\qquad
Q_{N,\alpha}\Psi_N=q_N\Psi_N\Gamma_\alpha,
\qquad \eta_N=F_N\Psi_N.
\tag{23}
$$

The established physical weak-virial statement applied to the unchanged observable in (21) gives

$$
\operatorname{Re}\langle\eta_N\Gamma_\alpha,
M_{{\rm stop},\alpha}\eta_N\rangle
=\frac{q_N}{3}+o(q_N).
\tag{24}
$$

Decompose the actual terminal curvature by leaf rank:

$$
M_{{\rm stop},\alpha}
=M_{{\rm d},\alpha}+M_{\ge3,\alpha}.
\tag{25}
$$

Singletons have zero curvature. Equation (20) makes the first term's current $O(N^{-1})=o(q_N)$, and (24) proves (2). No norm-capture hypothesis enters this deduction, and no high-rank envelope constant is used to bound the remaining signed form. The latter is the actual form retained in (21), now identified as necessarily carrying the leading current.

For the weaker good/bad-label statement, let $P_{\rm good}$ select patterns whose leaves all have rank at most two, and let $P_{\rm bad}=1-P_{\rm good}$. These discrete label projections commute with the canonical charges. Their source norms do not exceed (19). The good row has current $O(N^{-1})$, regardless of how much norm it captures, while

$$
\operatorname{Re}\langle P_{\rm bad}\eta_N\Gamma_\alpha,
M_{{\rm stop},\alpha}P_{\rm bad}\eta_N\rangle
=\frac{q_N}{3}+o(q_N).
\tag{26}
$$

Thus either a proof that the rank-$\ge3$ leaf current is $o(q_N)$, or a proof that the entire bad-label signed current is $o(q_N)$, would contradict a massive positive point sequence. Small bad-label norm alone does not imply either statement: the omitted curvature is unbounded, and its rank-dependent constants remain uncontrolled. In particular the original root core, when present, is part of this unresolved current. The existence question remains open.

## Provenance

The unit entry was reread in full. The actual rank-two energy-column theorem and the established complete forest source/current estimates were used at their stated scope, without a broad independent audit. The derivation keeps every whole zero kernel, positive continuous input, physical spectator, original terminal label and signed high-rank remainder. Only this research unit and temporary resources were used, and the Markdown style skill was applied. This new note remains pending independent review; no older proof, shared metadata or commit was changed.
