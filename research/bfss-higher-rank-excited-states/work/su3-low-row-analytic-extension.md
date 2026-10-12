# SU(3) low-row analytic extension

Date: 2026-10-12. Status: new actual ordinary-sector low-row nonbinding theorem, pending independent review. The unit [ENTRY.md](../ENTRY.md), current status, and [batch 019](../output/batch-019.md) were read. This note identifies the precise replacements for the third-row hypothesis in the existing global nonbinding proof and applies them to every low-row sector with positive own threshold. It includes both Spin(9) weight lattices and both canonical conjugation signs. It does not assert an exact-superspin estimate.

## Result

Fix a dominant lower tail $(m,r)$ on either Spin(9) weight lattice, with $0\le r\le m\le4$. Consider ordinary labels $\lambda=(n,b,m,r)$ with $n\ge b\to\infty$ and canonical sign $\chi$. Restrict to the positive-threshold cases

$$
m+r>4,
\qquad\text{or}\qquad
(m,r)=(4,0),\quad\chi=-(-1)^{n+b}.
\tag{1}
$$

The [signed low-row branch calculation](su3-low-row-ordinary-branch.md), combined with [the zero-threshold channel criterion](su3-zero-threshold-channel-criterion.md), identifies these as exactly the low-row sectors with positive own essential bottom. The [actual low-row threshold theorem](su3-low-row-threshold.md#positive-low-tail-coefficient) gives

$$
\tau_{\lambda,\chi}=3p^{2/3}b^{2/3}+o(b^{2/3}),
\qquad
p=\begin{cases}
\left\lceil(m+r-4)/2\right\rceil,&m+r>4,\\
1,&(m,r)=(4,0),\ \chi=-(-1)^{n+b},
\end{cases}
\tag{2}
$$

uniformly in $n\ge b$, with upper error $O(b^{-1/3})$. Here $p\in\{1,2\}$.

There are $b_0,c>0$, depending only on the fixed tail, such that for every positive-threshold case in (1) with $n\ge b\ge b_0$, the actual ordinary signed form obeys

$$
q_3[u]-\tau_{\lambda,\chi}\|u\|^2
\ge c\int\min\left\{b^{2/3},\frac{b^2}{|X|^2}\right\}|u(X)|^2\,dX.
\tag{3}
$$

In particular its spectral bottom equals its own essential threshold and it has no eigenvalue at or below that threshold. This completes the fixed-tail ordinary nonbinding theorem for every positive-threshold tail on both lattices, since [the integral theorem](su3-fixed-tail-global-exclusion.md) and [its half-integral extension](su3-half-integral-fixed-tail.md) already treat $m>4$. The numerical lower-row cutoff is no longer needed in the fixed-tail conclusion.

The remaining sections prove (3) through a criterion that separates its actual analytic argument from the finite channel calculation. At the end, (1)--(2) instantiate every premise.

## Criterion

Fix a dominant lower tail $(m,r)$ on either weight lattice and a family of ordinary signed labels

$$
\lambda=(n,b,m,r),\qquad n\ge b\longrightarrow\infty,
\qquad \chi\in\{+1,-1\}.
\tag{4}
$$

The family may retain only one sign or one parity class. Let $\tau_{\lambda,\chi}$ be the actual own essential threshold. Suppose that a fixed $p\in\{1,2\}$ has the following properties, uniformly over this family:

* The actual threshold has the upper bound

    $$
    0\le\tau_{\lambda,\chi}
    \le C_p b^{2/3}+o(b^{2/3}),\qquad C_p=3p^{2/3}.
    \tag{5}
    $$

* The physical signed regular-Cartan coefficient space has no zero-occupation component. This is an exact statement including the pointwise Spin(7) stabilizer, residual color neutrality, and the conjugation normalizer.
* If $p=2$, that same coefficient space also has no total-degree-two component.

Then there are $b_0,c>0$, depending on the fixed tail and the uniform assumptions, such that for every $n\ge b\ge b_0$ in the family the full actual physical form satisfies

$$
\boxed{
q_3[u]-\tau_{\lambda,\chi}\|u\|^2
\ge c\int
\min\left\{b^{2/3},\frac{b^2}{|X|^2}\right\}|u(X)|^2\,dX.
}
\tag{6}
$$

At $X=0$ use the first entry of the minimum. Consequently,

$$
\boxed{
\inf\sigma H_{3,\lambda,\chi}=\tau_{\lambda,\chi},\qquad
\sigma_{\mathrm p}(H_{3,\lambda,\chi})
\cap(-\infty,\tau_{\lambda,\chi}]=\varnothing.
}
\tag{7}
$$

Only the upper bound in (5) is required; equality of its leading coefficient is not an analytic premise. A finite union of families with $p=1$ or $p=2$ has the same conclusion after taking the smallest positive constant and largest starting value. No numerical value of $b_0$ is supplied.

## Neutral graph comparison

Use mass-normalized Cartan coordinates $C=[x\ y]$ with positive Gram matrix $G=C^tC$. Let $d_i=\sqrt{\alpha_i^tG\alpha_i}$, where the three cyclic root vectors have squared length two. Every neutral occupation graph has the exact form

$$
N=2\sum_i k_i+3|h|,\qquad
V_w(G)=2\sum_i k_i d_i+|h|(d_1+d_2+d_3),
\qquad k_i\ge0,\quad h\in\mathbb Z.
\tag{8}
$$

There is no neutral degree one. Degree two is necessarily one opposite-root pair on one edge. Degree three is necessarily an oriented triangle. The exact oscillator and its fermion statistics are described in [Cartan fast cost](su3-cartan-fast-cost.md); the graph parametrization itself has no lower-row hypothesis.

Define

$$
c_G(w)=\sqrt{\frac{\operatorname{tr}G^{-1}}2}\,V_w(G),
\qquad c(w)=\inf_{G>0}c_G(w).
\tag{9}
$$

The [neutral graph rotation calculation](su3-neutral-graph-rotation-obstruction.md#neutral-graph) proves

$$
c(w)\ge N+(\sqrt{18}-3)|h|.
\tag{10}
$$

Its ingredients are the single-root inequality

$$
\frac{\operatorname{tr}G^{-1}}2\,\alpha_i^tG\alpha_i\ge1
\tag{11}
$$

and the equilateral triangle minimum $c(\text{triangle})=\sqrt{18}$. For every finite positive-definite $G$, (11) is strict: its left side is at least $1+q_{\min}/q_{\max}>1$. Hence $c_G(w)>N$ for every nonempty graph, even when a disconnected graph has $c(w)=N$ as an infimum at breakup.

For $p=1$, the vacuum exclusion forces $N\ge2$. Equations (10)--(11) therefore give $c_G(w)>2$ at every regular finite shape.

For $p=2$, the two exclusions force $N\ge3$. At degree three, (10) gives $c_G(w)\ge\sqrt{18}>4$. At every higher degree, (11) gives $c_G(w)>N\ge4$. Thus in both cases

$$
c_G(w)>2p
\tag{12}
$$

for every admitted graph at every finite regular shape. No additional sign assertion for a triangle or a connected pair graph is needed.

For spatial angular skew eigenvalues $n\ge b$, the exact two-Jacobi kinetic minimum satisfies

$$
T_{n,b}(G)\ge\frac{b^2}{2}\operatorname{tr}G^{-1}.
\tag{13}
$$

Optimizing the common scale of the two center vectors, (9) and (13) give

$$
T_{n,b}(G)+V_w(G)
\ge3\,2^{-2/3}c_G(w)^{2/3}b^{2/3}.
\tag{14}
$$

On a compact positive-definite Gram set and for finitely many graphs, (12)--(14) have a common strict gap above $C_p b^{2/3}$. This is the required principal compact-region comparison. In particular, a triangle at degree three cannot undercut a degree-four breakup threshold: its coefficient ratio is $(9/8)^{1/3}>1$.

## Pair collar without a third-row condition

Put $R=b^{2/3}$. The [actual outer Schur estimate](su3-fixed-tail-outer-schur.md) is already independent of angular labels and does not assume that the retained internal sector has second row greater than two. On a compatible $2+1$ annulus of outer radius $L$, it needs only $L\ge K(1+\tau)$. Assumption (5) ensures this at every $L\ge AR$ for a fixed sufficiently large $A$.

The retained coefficient is $q_s=q_2+T_y$. Every admitted physical internal channel has $q_2\ge\tau$: its channel threshold cannot lie below the own essential bottom. Removing the fixed outer Clifford factor and using the exact scalar-harmonic support rule gives

$$
\mu_1\ge b-2,\qquad \mu_2\ge b-\ell-2.
\tag{15}
$$

Neither bound uses $m>4$. For $\ell\le b/2$, the ratio-independent coarse SU(2) bound gives $q_2\ge c b^{4/3}$, uniformly over the other internal rows. Since $\tau=O(R)$, this exceeds $\tau$ by a fixed multiple of $b^{4/3}$. For $\ell>b/2$, the outer angular kinetic energy contributes $cb^2/L^2$. Thus

$$
q_s[f]\ge\left(\tau+\beta\frac{b^2}{L^2}\right)\|f\|^2
\tag{16}
$$

for fixed $\beta>0$ on the entire exterior collar.

The complementary estimate also needs no positive lower bound for $\tau$. Its exact charged occupation comparison is

$$
q_2^{\mathrm{ung}}[v]\ge\tau\|P_0v\|^2
\ge\tau\|v\|^2-\frac\tau2\langle N_{\mathrm{cross}}\rangle_v,
\tag{17}
$$

using $q_2^{\mathrm{ung}}\ge0$ and $N_{\mathrm{cross}}\ge2(1-P_0)$. The cross-block gap absorbs the last term for $L\ge K(1+\tau)$. In the retained charge estimate, the full internal kinetic and quartic forms are controlled by

$$
T_B+V_B\le q_2+C\delta L\|f\|^2
\tag{18}
$$

throughout the full tube $|B|\le\delta|y|$. This is the replacement for the older high-internal-angular coercivity hypothesis. The statement about $\Pi_{>2}$ in the original [pair collar note](pair-collision-collar.md#physical-schur-input) is therefore not needed in this application.

Apply the actual Schur lower bound at the raised energy $\tau+\beta b^2/(2L^2)$. Its error divided by $b^2/L^2$ is bounded by

$$
C\left(L^{-3}+\frac{\tau}{b^2L}+b^{-2}\right)=O_A(b^{-2}).
\tag{19}
$$

The exact square completion gives the lower bound for the full physical norm,

$$
q_{3,L}[u]\ge\left(\tau+c\frac{b^2}{L^2}\right)\|u\|^2,
\qquad L\ge AR.
\tag{20}
$$

This proves that the entire pair-collision collar and its radius-compatible IMS gluing extend to the present tails. Equations (17)--(20) remain valid when the internal baseline is zero. No independent cutoff at the scale $|B|=O(R)$ is inserted.

## Actual compact comparison and gluing

The rest of [the global ordinary proof](su3-fixed-tail-global-exclusion.md) is independent of the third row once its finite graph input is replaced by (12). The details relevant to this extension are as follows.

First, on $|X|\le2AR$ the spherical centrifugal estimate and $V_F\ge-C|X|$ exclude all $n\ge Kb$ for a fixed $K$. For the remaining $1\le n/b\le K$, the same estimate excludes $|X|\ll R$. The exact [second-row spatial barrier](su3-second-row-spatial-barrier.md) excludes the near-rank-one region using the fixed finite fermion shift and $b\to\infty$. It applies on either lattice and at every third row.

The remaining rescaled commuting configurations lie in a compact positive-definite Cartan Gram set. Noncommuting configurations outside a fixed small tube have quartic energy of order $R^4$. On the regular tube, the actual [Cartan number form](su3-cartan-number-form.md) first controls the full form at every occupation. A fast spatial cutoff of size $R^{-1/4}$ then gives

$$
q_3[u]\ge(1-o(1))
\left(T_C^{\mathrm{hor}}[u]+\langle u,H_f(C)u\rangle\right)
-o(R)\|u\|^2.
\tag{21}
$$

The omitted fast strip lies above an energy of order $R^{3/2}$, and its localization cost is $O(R^{1/2})=o(R)$. This comparison precedes any oscillator projection.

For its comparison form, the covariant projection $P_M=\mathbf1_{N\le M}$ preserves the ordinary signed sector and has derivative norm $O((M+1)/R)$. Choose a fixed $M$ large enough that the complementary oscillator band lies above $(C_p+2)R$. The projection error is $o(R)$. Every admitted graph in the remaining finite band satisfies (12), including its physical sign. The highest-weight first-order semiclassical argument with $h=b^{-1}$ and $C=Rc$ forces the center angular moment to have skew eigenvalues $(n/b,1)$ in the limit; the finite-fiber angular contribution vanishes with $h$.

By (14), compactness gives a common principal gap $\delta_A>0$ above $C_p$. The actual finite-band comparison therefore has lower bound $(C_p+\delta_A/2)R$ for all sufficiently large $b$. Assumption (5) makes this at least $\tau+c_AR$. This gives the full compact bound after summing the preceding actual partitions. All their errors are $o(R)$.

In the regular three-singleton exterior, the exact vacuum exclusion makes $N\ge2$ in the physical signed coefficient space. The full-occupation number form therefore gives $q_3\ge c_\delta|X|$ after choosing the tube sufficiently narrow. Increasing $A$ puts this exterior above $\tau$ by a fixed multiple of $|X|$. The noncommuting exterior is controlled by $V_4\ge c_\delta|X|^4$ and the linear Yukawa bound. The pair pieces obey (20).

The exterior partitions have IMS density $C|X|^{-2}$; this is absorbed by the weakest margin $cb^2|X|^{-2}$. The final core-to-exterior transition is at $|X|\asymp AR$, where its $O(R^{-2})$ cost is absorbed by a margin of order $R$. These estimates prove (6). Its multiplier is strictly positive at every finite configuration, so no nonzero eigenvector can have energy at most $\tau$. Since $\tau$ is the actual essential bottom, (7) follows.

## Low-row application

For a low tail $m\le4$ with $m+r>4$, the exact weight-face bound $N\ge m+r-4$ places the next even occupation at $2p$ with

$$
p=\left\lceil\frac{m+r-4}{2}\right\rceil\in\{1,2\}.
\tag{22}
$$

It excludes the vacuum. If $p=2$, then $m+r-4>2$, so it also excludes degree two. The [actual low-row upper witness](su3-low-row-threshold.md#positive-low-tail-coefficient) in (2) supplies (5), on either lattice and for either sign. Thus all premises of the criterion hold for every $m+r>4$ low tail.

The exceptional integral tail $(m,r)=(4,0)$ with sign $\chi=-(-1)^{n+b}$ has the exact [signed vacuum exclusion](su3-low-row-ordinary-branch.md#exceptional-boundary). Its one-pair upper witness gives (5) with $p=1$, so no degree-two exclusion is required. The zero-threshold case with the opposite sign is outside the assertion. These statements use the actual disconnected normalizer, not solely an unsigned character count. Together they instantiate the criterion in every case (1), proving (3).

At $p\ge3$, vacuum and one-pair exclusion alone would no longer suffice: a neutral four-quantum connected pair graph is not covered by the comparison with six quanta on one edge. No such issue arises for (22). The criterion proves an actual global lower bound, and makes no binding inference from a favorable or unfavorable frozen oscillator comparison. It leaves embedded spectrum strictly above the own threshold outside its conclusion.
