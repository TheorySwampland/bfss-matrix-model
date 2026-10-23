# Source and current in a finite coherent auxiliary forest

## Result

At each fixed physical rank, the actual auxiliary forest has an exact finite current identity in which every generated connection pairs with the entire bounded descendant correction. The scalar stopping columns, normalized selectors, original fast extractions, retained cores and contraction defects all remain. The normal error, spectator curvature discard and intrinsic source are below the charge scale on the actual positive low-energy interval. Logarithmic stopping sources retain their explicit adjustable coefficient at that scale.

The remaining connection family is

$$
\boxed{
\langle\eta_0,i[K_{0,\alpha},C^{(0)}]\eta_0\rangle
+\sum_{a<m}\langle\eta_{a+1},
i[U_{a,\alpha},C^{(a+1)}]\eta_{a+1}\rangle.
}
\tag{1}
$$

Here $K_0$ is the original root connection, $U_a$ is the connection generated at operation $a$, and $C^{(a+1)}$ is the complete correction of every subsequent actual operation. Equation (1) is obtained before estimating a source. In particular, a local connection followed by a later child squeeze is not hidden inside an intrinsic residual.

The [fixed-partition cluster comparison](fixed-partition-cluster-connection.md) applies to (1) on the common persistent module, provided continuation from that module is identical on every identified ancestor copy. Its center connection then commutes with the entire future correction. Extracted external-pair squeezes use the corresponding common-product Gaussian cancellation. An unequal-copy continuation would instead leave the explicit noncommuting term (36) below.

All statements concern a fixed $N$, a fixed finite forest and fixed geometric parameters before $E\downarrow0$. Constants need not be uniform in rank. This batch-84 note proves the source/current recurrence and the analytic estimate needed by that geometric interface; it does not replace the common-cluster kernel comparison by an algebraic assertion.

## Actual operation

Let $P_E=\mathbf1_{(0,E]}(H_N)$, and let $F_0$ be the original root analysis, including its actual core. On its canonical product sum assume the accepted complete equation

$$
(T_{0,\alpha}-K_{0,\alpha})F_0-F_0Q_{N,\alpha}=e_{0,\alpha},
\qquad \|e_{0,\alpha}P_E\|_{\rm rms}\le CE^{3/4}.
\tag{2}
$$

This is the fixed-rank corrected source of [the first-cut current construction](first-cut-ground-current.md#complete-corrected-first-cut-source), with its full intrinsic row, common diagonal, scalar discard and compact root transition. The shell proof there uses the rank-dependent constants of the common-frame and common-band bounds and applies at any fixed rank. The full original connection is retained in $K_0$.

Pad stopped branches by identities and write the finite sequence as

$$
G_j:\mathcal K_j\to\mathcal K_{j+1},\qquad
F_{j+1}=G_jF_j,\qquad
\eta_j=F_ju,\qquad \|G_j\|\le1.
\tag{3}
$$

There are at most $N-1$ genuine binary extractions on a history. Scalar stopping and selector operations add only a fixed finite number of stages. The operators $T_{j,\alpha}$ are the ordinary canonical product charges with common square $\mathscr H_j$. Let $M_{j,\alpha}$ be the complete graded quadratic child multiplier, including every stopped nontrivial factor and the actual core labels. Free centers contribute zero.

Every $G_j$ is one of the following actual operations.

* A logarithmic quadratic stopping column. Its local connection is set to $U_j=0$ and its residual is the complete scalar derivative column.
* A normalized real selector $V$. Put $L_\alpha=[T_\alpha,V]$ and $U_\alpha=C_{V,\alpha}=L_\alpha V^*+VL_\alpha^*$. Since $V^*L_\alpha=0$, $(T_\alpha^\oplus-U_\alpha)V=VT_\alpha$ exactly.
* One original fixed-floor child analysis, with its entire local geometric connection $U_j$, original fast gate, common band, collar, scalar labels and core.

Define, in every case,

$$
r_{j,\alpha}=(T_{j+1,\alpha}-U_{j,\alpha})G_j-G_jT_{j,\alpha},
\qquad \Delta_j=I-G_j^*G_j.
\tag{4}
$$

For a selector, $r_j=0$ and $\Delta_j=0$. For a logarithmic column, $\Delta_j=0$ and $r_j=[T^\oplus,V_j]$. A fast extraction retains both nonzero terms in (4).

Every active opened child has radius $r_j\ge\kappa_jB_j$ on its actual input collar, where $B_j$ is the full canonical radius and $\kappa_j>0$ is fixed before the energy limit. Original hard kernels preserve an enlarged version of this condition outside a fixed total-radius region. The comparison of spectator and opened-child radii is used below; a small selected child at an arbitrarily large spectator radius is not covered by that step.

## Universal continuation

At a given number of leaves, use one set of stopping thresholds for all histories, the fixed original floor/profile for each rank, a symmetric normalized largest-child selector, and the complete original axis labels. After histories reach the same physical partition $\pi$, their future algorithm is identical under the genuine constant graded Weyl and Jacobi identifications.

The aggregate stopping radius is the radius of the full internal tuple of $\pi$. Its logarithmic source estimate is [Cluster logarithmic source](cluster-logarithmic-source.md). The positive decomposition $I-\prod_aP_{0,a}=\sum_a(\prod_{b<a}P_{0,b})P_{+,a}$ is used in its stated order. No aggregate radius is commuted through a child projection. The whole joint zero kernel is the full tensor product of the child kernels.

Continuation may depend parametrically on the outer centers through the total radius. It acts fiberwise in those centers and is even in each persistent physical block. These facts permit commutation with a center-and-label multiplication connection only when the same future operator occurs on every identified copy. Even parity alone would not remove differing copy operators.

## Radius and weighted first graph

For each fixed weight exponent, the original gated analysis and its adjoint have bounded radius transport. On an exterior fiber, including all unchanged spectators,

$$
B_{\rm in}^2=B_{\rm out}^2+|t|^2,
\qquad |t|<2
\quad\text{on every original gated endpoint}.
\tag{5}
$$

The core is an unchanged coordinate copy. Scalar columns commute with the total radius. Consequently, throughout a fixed finite forest,

$$
\|B_{j+1}^{-p}G_jB_j^p\|
+\|B_j^{-p}G_j^*B_{j+1}^p\|\le C_{N,p},
\qquad
\|B_j^{-p}\Delta_jB_j^p\|\le C_{N,p}.
\tag{6}
$$

Constants can be enlarged for finitely many compact collars. Derivative-free scalar factors have norm at most one, so these weight-transport constants do not grow when a later stopping or selector profile has a large derivative.

There is also a weighted first-charge-graph estimate for the raw maps:

$$
\boxed{
\|B_{j+1}^{-p}T_{j+1,\alpha}G_jv\|_{\rm rms}
\le C_{j,p}\left(
\|B_j^{-p}T_{j,\alpha}v\|_{\rm rms}
+\|B_j^{-p}v\|\right).
}
\tag{7}
$$

For an original child analysis, apply its accepted all-form canonical graph estimate to a nonsquare dyadic partition $\theta_\ell(B_j)v$, with $\sum_\ell\theta_\ell=1$, uniformly finite overlap and $|d\theta_\ell|\le C2^{-\ell}$. Equation (5) gives comparable input/output shell radii and finite output overlap, also after the local canonical charge. Multiply the squared shell graph estimates by $2^{-2p\ell}$ and sum. The scalar product rule adds only $\|B_j^{-(p+1)}v\|$, absorbed by the mass term in (7). This is the same exact shell argument as [weighted actual allocation](physical-charge-form-envelope.md#weighted-actual-allocation), with the full canonical spectator extension of [the adaptive frame](adaptive-forest-frame.md).

For a scalar column, (7) is its first product rule. Logarithmic phases have bounded first derivatives because $X_a\ge1$ and $L\ge1$. A normalized selector has a finite fixed first-derivative bound after its extension through the unused compact region. No second charge or higher Hamiltonian graph is involved.

The actual physical inverse-moment estimate and charge invariance of $P_E$ give

$$
\|\rho^{-p}P_E\|\le C_{N,p}E^{p/2},\qquad
\|\rho^{-p}Q_{N,\alpha}P_E\|
\le C_{N,p}E^{(p+1)/2},\qquad 0<p<7/2.
\tag{8}
$$

Apply (6)--(7) through the original root map and every finite prefix. In particular,

$$
\boxed{
\|B_j^{-s}F_jP_E\|\le C_{j,s}E^{s/2},\qquad
\|B_j^{-3/2}T_{j,\alpha}F_jP_E\|_{\rm rms}
\le C_jE^{3/4}.
}
\tag{9}
$$

The second statement is proved before estimating any corrected feedback. It is not inferred by promoting an $o(\sqrt E)$ unweighted residual to $O(E^{3/4})$.

The unweighted energy has the better bound

$$
\boxed{\mathfrak q_j[F_ju]\le M_jE\|u\|^2,
\qquad u\in\operatorname{Ran}P_E.}
\tag{10}
$$

Indeed the actual weighted canonical allocation of a child analysis bounds its output charge by a fixed multiple of the input charge plus $C\|(R+r_j)^{-1}v\|$. The opened-radius condition bounds the latter by $C_{\kappa_j}\|B_j^{-1}v\|$. For a real scalar isometry, the exact charge IMS identity adds its derivative-column norm squared. The logarithmic lemma and the ordinary selector bound $|dV|\le C_{\kappa_j}B_j^{-1}$ make that cost $O(E)$. Induction proves (10). The constants $M_j$ may depend on all parameters already chosen before that stage.

## Intrinsic source and exact feedback

For a genuine fixed-rank child extraction, the established complete local shell residual satisfies

$$
\|r_jv\|_{\rm rms}
\le C_j\left(
\|\langle r_j\rangle^{-3/2}Q_{{\rm child},\alpha}v\|_{\rm rms}
+\|\langle r_j\rangle^{-3/2}v\|\right).
\tag{11}
$$

The common-frame intrinsic row has shell cost $L^{-3/2}(q[v]^{1/2}+\|v\|)$; the geometric remainder acts on the complete discard. The original gate row has this order by taking its third Gaussian moment. The common diagonal uses its actual bound $\|W(b)\|\le C\sqrt{\delta_b}/B^2$: the canonical allocation and the child Yukawa lower bound on the shell give $\|W\eta_v\|\le C(L^{-3/2}q[v]^{1/2}+L^{-7/4}\|v\|)$. Thus the entire corrected residual, including that diagonal, obeys (11). These are the all-form estimates used in the shell proof of (2), with fixed-rank constants and arbitrary physical spectators.

For any scalar weight $w=B_j^{-3/2}$, canonical positivity and the first product rule give

$$
\|wQ_{{\rm child},\alpha}v\|
\le C\left(\|wT_{j,\alpha}v\|
+\|B_j^{-5/2}v\|\right).
\tag{12}
$$

Combining (9), the opened-radius condition and (11)--(12) proves

$$
\|r_jF_jP_E\|_{\rm rms}=O(E^{3/4})
\quad\text{for each genuine extraction}.
\tag{13}
$$

At a logarithmic stopping operation its entire residual instead has the explicit bound

$$
\|r_jF_jP_E\|_{\rm rms}
\le\ell_j\sqrt E+C_jE,
\qquad \ell_j=\frac{C_N\sqrt{M_j}}{L_j}.
\tag{14}
$$

The kernel term may be replaced by the stated higher inverse-moment power. The coefficient in $\ell_j$ is independent of that logarithmic cutoff's inner and outer thresholds. At a normalized selector the residual is exactly zero.

At a genuine extraction or normalized selector, define the complete inherited connection and corrected source recursively by

$$
\boxed{
\begin{aligned}
K_{j+1,\alpha}&=U_{j,\alpha}+G_jK_{j,\alpha}G_j^*,\\
e_{j+1,\alpha}&=G_je_{j,\alpha}+r_{j,\alpha}F_j
+G_jK_{j,\alpha}\Delta_jF_j.
\end{aligned}
}
\tag{15}
$$

The feedback has a plus sign with this minus-$K$ convention. It is not removed by contractivity.

At a logarithmic stopping column $V_j$, use a different exact convention: place the entire old connection, including all mixed root blocks, separately on each new scalar copy. With $K_{j,\alpha}^{\oplus}$ denoting those copies, put

$$
\boxed{
\begin{aligned}
K_{j+1,\alpha}&=K_{j,\alpha}^{\oplus},\\
J_{j,\alpha}^{K}&=K_{j,\alpha}^{\oplus}V_j-V_jK_{j,\alpha},\\
e_{j+1,\alpha}&=V_je_{j,\alpha}
+\bigl([T_\alpha^\oplus,V_j]-J_{j,\alpha}^{K}\bigr)F_j.
\end{aligned}
}
\tag{15a}
$$

Indeed $(T^\oplus-K^\oplus)V=V(T-K)+[T,V]-(K^\oplus V-VK)$. This convention separates stopped and continuing scalar copies while retaining the full old mixed-label connection within each copy. It does not assert $K^\oplus=VKV^*$.

For the common physical scalar restrictions of the coherent cover, retain a smooth buffered prefix factor $\mathcal X_j$ equal to one on the actual coefficient and its required gated neighborhoods. The [fixed-partition kernel theorem](fixed-partition-cluster-connection.md) supplies the strict commutator row on that actual support:

$$
\|B_{j+1}^{3}J_{j,\alpha}^{K}\mathcal X_j\|
\le C_{\rm fixed},\qquad
\|J_{j,\alpha}^{K}\eta_j\|
\le C_{\rm fixed}\|B_j^{-3}\eta_j\|.
\tag{15b}
$$

It compares the same stopping scalar on actual overlapping kernel endpoints. The leading common-center multiplier commutes with that scalar; the retained-coordinate displacement and its original gated second jet give (15b). This is an explicit geometric input, not a consequence of a generic inverse-radius norm for $K$. The buffered support is substantive: an ambient local connection beside an arbitrarily large spectator has only its child-radius bound. Equation (9) makes the actual source in (15b) $O(E^{3/2})$, and already its exponent-two consequence gives the sufficient $O(E)$ bound. After (15a), a stopped copy can remain unchanged while only the continuing copy undergoes later extraction. No single canonical product is assigned to unequal stopped partitions.

Direct substitution in (15) and (15a) gives $(T_{j,\alpha}-K_{j,\alpha})F_j-F_jQ_{N,\alpha}=e_{j,\alpha}$ at every stage. In the canonical recurrence (4), the same logarithmic operation still has $U_j=0$ and $r_j=[T^\oplus,V_j]$. The current calculation below uses that canonical recurrence and is independent of which corrected connection is chosen off the actual scalar range.

The actual buffered connections have inverse-total-radius order on these collars. For selectors this follows from their displayed derivative; for an extraction it follows from its original scalar derivative and gated contraction, together with the opened-radius comparison. Finite inheritance and copying preserve the corresponding weighted kernels. Thus the feedback is bounded by $C_j\|B_j^{-1}\Delta_j\eta_j\|$.

The normal, removed-band and original-tail estimates give, for a large fixed auxiliary radius $S$,

$$
\|B_j^{-1}\Delta_j\eta_j\|
\le C_j(S^{-3/2}+S^{-2})\sqrt E
+C_{j,S}(E^{3/4}+E).
\tag{16}
$$

On $B_j>S$, this is the weighted original fast-gap and tail calculation; the scalar reconstruction is synthesized from those actual pieces. On $B_j\le S$, bounded gated reconstruction and (9) at exponent $3/2$ pay the compact-radius part. The common-band complement is included in the same original normal budget. At fixed geometric parameters, take $E\downarrow0$ and then $S\to\infty$. Consequently the feedback in (15) is $o(\sqrt E)$, and

$$
\boxed{
\|e_jP_E\|_{\rm rms}
\le\left(\sum_{a<j}\ell_a\right)\sqrt E+o(\sqrt E).
}
\tag{17}
$$

Inherited sources are multiplied only by contractions or scalar isometries. The common-scalar commutator in (15a) is in the strict remainder. Later selector constants therefore do not amplify the earlier coefficients $\ell_a$. Constants in the strict remainder can depend on the complete finite list of parameters.

## Complete local current

For a genuine extraction use its original bounded even squeeze correction $C_j$. For a scalar operation or identity branch set $C_j=0$. With the full spectator quadratic discard included, the local identity is

$$
\boxed{
i[T_{j,\alpha},C_j]
=3(M_{j,\alpha}-G_j^*M_{j+1,\alpha}G_j)
+\mathcal E_{j,\alpha}.
}
\tag{18}
$$

For a scalar isometry, the quadratic multiplier commutes with every scalar entry and $V^*M^\oplus V=M$, so (18) holds with $\mathcal E_j=0$. All other identities are weak charge forms on the actual canonical product domain.

The spectator term in (18) is essential. On one original exterior branch it is exactly the sum of its forms on

$$
w=\sigma(I-JJ^*)U\zeta av,\qquad
y=\sqrt{1-\sigma^2}\,U\zeta av,\qquad
y_f=\sqrt{1-\zeta^2}\,av.
\tag{19}
$$

The spectator multiplier commutes with the selected child's gates and even projection, so no retained-normal spectator cross term occurs. This is the exact decomposition behind [the full physical forest current](forest-physical-current.md#spectator-quadratic-contribution), not an estimate of an unbounded multiplier by $\|\Delta_jv\|$.

On an opened-child shell $r_j\asymp L$, its comparable-radius condition bounds the spectator radius by $C_{\kappa_j}L$. The accepted fast budget is $\mathcal F_L\le C(q_{\rm can}[v]+L^{-1}\|v\|^2)$, with $\int B_{\rm child}|w|^2,\int B_{\rm child}|y|^2\le C\mathcal F_L$. The unchanged spectator charge has its corresponding energy bound. Its Yukawa lower bound and Cauchy--Schwarz therefore give

$$
|M_{\rm sp}[w]|+|M_{\rm sp}[y]|+|M_{\rm sp}[y_f]|
\le C_{\kappa_j}L^{-1/2}\mathcal F_L.
\tag{20}
$$

The tail has a stronger inverse-$L$ factor. Nonsquare shell assembly yields $C_{\kappa_j}(\mathfrak q_j[v]+\|B_j^{-3/4}v\|^2)$. The fixed inner shells have bounded total radius by comparability, so every retained spectator multiplier there is bounded. Equations (9)--(10), together with the complete weighted normal-current budget, prove

$$
\boxed{|\mathcal E_{j,\alpha}[\eta_j]|_{\rm rms}
\le C_jE^{3/4}\|u\|^2.}
\tag{21}
$$

This includes the actual normal block, removed band, fast tail, scalar patch, fixed core transitions and spectator discard. No sign is assigned to a retained child curvature.

## Bounded suffix correction

Put

$$
H_{j,k}=G_{j-1}\cdots G_k,\qquad H_{k,k}=I,\qquad
C^{(k)}=\sum_{j=k}^{m-1}H_{j,k}^*C_jH_{j,k},\qquad C^{(m)}=0.
\tag{22}
$$

The original-gate rank-potential proof in [the squeeze budget](gated-forest-squeeze-budget.md) allows scalar isometries as zero-correction stages. Every suffix therefore satisfies

$$
\boxed{\|C^{(k)}\|\le6\sqrt{N(N-1)}.}
\tag{23}
$$

This bound is independent of later stopping and selector derivatives. The same endpoint comparison as (6) gives its fixed-weight $L^2$ bounds, with constants depending only on the fixed rank, finite depth and original gated squeeze normalization. Future derivative constants are not needed for these bounds.

The physical bounded correction is $\mathcal C=F_0^*C^{(0)}F_0$. At every genuinely opened child, the exact retained/normal squeeze pairing and its original outer fast gap give

$$
|\langle\eta_j,C_j\eta_j\rangle|
\le C_j\left(S^2E+S^{-1/2}\sqrt E+S^{-1}\right)\|u\|^2.
\tag{24}
$$

The inner term uses $r_j\lesssim S$ and $r_j\ge\kappa_jB_j$, then the actual inverse-total-radius bound. It does not remove the child zero kernel. The outer estimate is the original normal-leg estimate, valid for arbitrary form inputs. Taking $S=E^{-1/3}$ and summing the finitely many nonzero stages gives

$$
\boxed{
\|P_E\mathcal CP_E\|=O(E^{1/3}),\qquad
\|P_Ei[Q_{N,\alpha},\mathcal C]P_E\|=O(E^{5/6}).
}
\tag{25}
$$

The second statement is the weak current of two bounded compressed operators; the original physical charge preserves $P_E$. No charge-domain invariance of the squeeze is required.

## Exact ancestor exchange

The canonical one-step residual is

$$
R_{a,\alpha}=T_{a+1,\alpha}G_a-G_aT_{a,\alpha}
=U_{a,\alpha}G_a+r_{a,\alpha}.
\tag{26}
$$

Use the exact finite prefix-source exchange from [the suffix-source theorem](forest-suffix-source-current.md#exact-exchange-of-the-source-sum). Inserting (18) and then (26) gives

$$
\begin{aligned}
i[T_{0,\alpha},C^{(0)}]
={}&3(M_{0,\alpha}-H_{m,0}^*M_{m,\alpha}H_{m,0})
+\sum_{j<m}H_{j,0}^*\mathcal E_{j,\alpha}H_{j,0}\\
&-\sum_{a<m}H_{a+1,0}^*i[U_{a,\alpha},C^{(a+1)}]H_{a+1,0}\\
&+i\sum_{a<m}\left(
H_{a+1,0}^*C^{(a+1)}r_{a,\alpha}H_{a,0}
-H_{a,0}^*r_{a,\alpha}^*C^{(a+1)}H_{a+1,0}
\right).
\end{aligned}
\tag{27}
$$

The last-stage suffix is zero, so its terms vanish. This is an equality of weak forms on the common core and then on the actual first-graph domain. No source is differentiated.

For completeness, the exchanged pairing is simply $\sum_j\langle H_{j,0}v,C_j\sum_{a<j}H_{j,a+1}R_aH_{a,0}v\rangle =\sum_a\langle H_{a+1,0}v,C^{(a+1)}R_aH_{a,0}v\rangle$. The $U_aG_a$ term has symmetric current $-i[U_a,C^{(a+1)}]$, giving its displayed sign. This proof explains why (27) has no hidden inverse Gram operation or unbounded-curvature transport across a reconstruction defect.

Pull (27) through the original corrected root equation (2). The resulting exact physical identity is

$$
\boxed{
\begin{aligned}
3(F_0^*M_{0,\alpha}F_0-F_m^*M_{m,\alpha}F_m)
={}&i[Q_{N,\alpha},\mathcal C]
+F_0^*i[K_{0,\alpha},C^{(0)}]F_0\\
&+\sum_{a<m}F_{a+1}^*i[U_{a,\alpha},C^{(a+1)}]F_{a+1}
-\sum_{j<m}F_j^*\mathcal E_{j,\alpha}F_j\\
&+i(e_{0,\alpha}^*C^{(0)}F_0-F_0^*C^{(0)}e_{0,\alpha})\\
&+i\sum_{a<m}\left(
F_a^*r_{a,\alpha}^*C^{(a+1)}F_{a+1}
-F_{a+1}^*C^{(a+1)}r_{a,\alpha}F_a
\right).
\end{aligned}
}
\tag{28}
$$

The corrected forced-equation recurrence (15) still contains its exact feedback, and (15a) contains its full scalar-copy commutator. Equation (28) reorganizes the current using the canonical residual before using either corrected convention; its absence of a separate feedback summand is an exact cancellation through the canonical source exchange, not a declaration that $\Delta_j=0$ or $K^\oplus=VKV^*$.

Equations (13)--(14), (21), (23) and (25) show that every term of (28) other than (1) and the terminal curvature has compressed norm

$$
\boxed{
\le C_N\left(\sum_a\ell_a\right)\sqrt E
+O_{\rm fixed}(E^{3/4}).
}
\tag{29}
$$

In particular, later continuation derivatives do not multiply an earlier logarithmic coefficient: that pairing uses only the uniform bounded suffix norm (23).

## Common persistent module

Here is the precise geometric interface used on each term of (1). First use the genuine partial refinement and its actual weighted reconstruction defect to reach a common persistent partition $\pi$. Keep its whole interacting module $\mathcal H_\pi=\widehat\bigotimes_{A\in\pi}\mathcal H_{|A|}$. The actual ancestor connection has the fixed-partition comparison

$$
K_{\rm anc}=\Pi_\pi C_{\infty,\alpha}+\mathcal R_\alpha,
\tag{30}
$$

with the conserved cluster parity $\Pi_\pi$ and the complete center/label multiplication connection, including all previous scalar columns. The buffered remainder has the geometric leading order $C_{N,\mathrm{earlier}}\delta_k B^{-1}$ and the strict kernel orders $B^{-5/2}$ and $B^{-3}\nabla$. These are the actual kernel estimates of [the fixed-partition comparison](fixed-partition-cluster-connection.md), with both orientations, density, spin, Weyl action, gates and common-band factors retained.

The universal continuation makes the internal future correction one and the same operator $C_\pi$ on every identified ancestor copy. It is fiberwise in outer centers and even in every persistent block. Therefore

$$
\boxed{[\Pi_\pi C_{\infty,\alpha},C_\pi]=0.}
\tag{31}
$$

For future squeezes belonging to already separated external pairs, the common-product mixed vacuum/squeeze overlap vanishes with the full frozen Clifford coefficient. This is used only for the common extracted pair set. Different terminal patterns are not individually replaced by unrelated full vacua; their common persistent module and its entire future correction are retained first.

The weighted first-derivative estimate for the finite correction is

$$
\|B^{-2}\nabla(C_\pi v)\|
\le C_{\rm future}\left(
\|B^{-2}\nabla v\|+\|B^{-3/2}v\|\right).
\tag{32}
$$

It follows from the local finite Gaussian vacuum/squeeze kernels and their adjoints: a fast derivative costs at most $CB^{1/2}$ and a slow derivative passes to the input or an original first coefficient derivative. The finite composition estimate is part of the cited kernel theorem. The ordinary first gradient on the actual input is controlled by its genuine canonical form and Yukawa lower bound, after scalar multiplication by $B^{-2}$. No second graph is used.

Equations (30)--(32), the weighted $L^2$ suffix bound and the actual reconstruction-defect estimate give the paired bound

$$
\begin{aligned}
|\langle\eta,i[K_{\rm anc},C^{\rm desc}]\eta\rangle|
\le{}&C_{N,\mathrm{earlier}}\delta_k\sqrt E\\
&+C_{\rm fixed}\varepsilon(S)\sqrt E
+C_{\rm fixed,S}(E^{3/4}+E),
\qquad \varepsilon(S)\to0.
\end{aligned}
\tag{33}
$$

The leading $\delta_k$ coefficient uses only the future-independent weighted $L^2$ norm of the bounded correction. The potentially large constant in (32) belongs only to the strict or auxiliary-radius remainder. This distinction is necessary for the parameter order.

## Parameter order and terminal use

Fix a desired small coefficient $\epsilon>0$. At depth $k$, take the maximum of the relevant constants over the finitely many physical patterns and operations at that depth. Those constants depend on the thresholds chosen earlier. Choose $\delta_k$ so that the first coefficient in (33), summed with its fixed finite multiplicity, is at most $\epsilon$. Next choose $L_k$ so that the corresponding contribution in (29) is at most $\epsilon$. Use these same values on all histories at depth $k$. Put $a_k=\delta_ke^{-L_k}$, then proceed to the next depth.

After all finitely many parameters and original floors are fixed, take $E\downarrow0$, then remove the auxiliary-radius remainders. Contractivity in (15), the uniform bounded norm (23), and the exact cancellation (31) ensure that a later selector or stopping derivative does not multiply an earlier critical error. Thus the finite connection family and the new logarithmic sources can be made arbitrarily small relative to $\sqrt E$ in the required ordered limit.

The actual terminal source uses (15) for genuine refinement and (15a) when a scalar copy stops. Thus the source equation on a stopped copy retains all its original compatible mixed root blocks, without subsequent coupling to a different stopped product. On each such terminal common partition, the center reference has the form

$$
D_{\pi,\alpha}^{\infty}
=Q_{\pi,\alpha}+\Pi_\pi(D_{Z,\alpha}-C_{\infty,\alpha}),
\qquad
(D_{\pi,\alpha}^{\infty})^2
=H_\pi+K_{Z,\alpha}^{\infty}\ge H_\pi.
\tag{34}
$$

The center operator acts on the same physical center/label module and retains the exact normalized scalar-frame connection. It commutes with the whole internal Hamiltonian $H_\pi$. The common-kernel comparison and (17) therefore provide the actual source interface for inserting an internal spectral cutoff. The cutoff is used on this retained module; a sharp projection is not moved through a fast extraction or geometric neck.

More explicitly, let $\beta_k$ be the logarithmic coefficient (14), maximized over the finitely many patterns at depth $k$, and let $d_k=C_{N,\mathrm{earlier}}\delta_k$ denote the corresponding leading fixed-partition comparison coefficient. Finite multiplicities may be included in these definitions. If $r_{\rm stop}(E)$ is the norm of the complete reference residual of the stopped-copy row, and $\mathcal R_{\rm cur}(E)$ is the current-transfer remainder after retaining its terminal curvature, the proved estimates have the form

$$
\boxed{
\begin{aligned}
\limsup_{S\to\infty}\limsup_{E\downarrow0}
\frac{r_{\rm stop}(E)}{\sqrt E}
&\le C_N\left(\sum_k\beta_k+\sum_kd_k\right),\\
\limsup_{S\to\infty}\limsup_{E\downarrow0}
\frac{\|P_E\mathcal R_{\rm cur}(E)P_E\|}{\sqrt E}
&\le C_N\left(\sum_k\beta_k+\sum_kd_k\right).
\end{aligned}
}
\tag{34a}
$$

The first line includes the scalar-copy term (15b), the exact extraction feedback, and the final actual-to-center-reference comparison. The second includes every term of (28). The constant $C_N$ is independent of future stopping and selector thresholds; those parameters enter only the already specified $\beta_k,d_k$ and the strict energy or auxiliary-radius remainders. The auxiliary radius in (34a) represents the bounded comparison estimates before its removal; the actual residual and current themselves do not depend on a choice of $S$.

If all proper fixed-rank curvatures satisfy $\omega_n(E)=o(\sqrt E)$, the usual source-compatible insertion bounds the terminal low-low curvature by their finite sum, while the full high and mixed terms cost $C_N(r+r^2/\sqrt E)$ for a complete reference residual of norm $r$. The residual coefficient can be made arbitrarily small by the ordered parameter choice above. Compact terminal cores are at bounded total radius because every opened child was comparable to that radius; their actual multiplier contribution is $O(E)$. Combined with the original root current, (28) is the finite analytic induction interface for the next fixed rank.

This terminal use depends on the actual coherent cover and kernel hypotheses, not merely on a mean energy estimate. In particular (34) and its source comparison must refer to the complete center connection; replacing it by a bare independent-channel connection would change the assertion.

## Exact obstruction without coherence

Suppose that, after identifying a common persistent module, different ancestor labels instead receive future corrections $C_a$. Even if every $C_a$ is bounded and even, the surviving leading commutator is

$$
\left[\Pi_\pi C_{\infty,\alpha},\operatorname{diag}_a C_a\right]_{ab}
=\Pi_\pi(C_{\infty,\alpha})_{ab}C_b
-C_a\Pi_\pi(C_{\infty,\alpha})_{ab}.
\tag{35}
$$

When the center/label coefficient commutes with each internal correction separately, this reduces to

$$
\boxed{\Pi_\pi(C_{\infty,\alpha})_{ab}(C_b-C_a).}
\tag{36}
$$

It has the same inverse-radius order as the original connection and is not controlled below the charge scale by boundedness or parity alone. The universal continuation requirement removes precisely this term. History-dependent stopping lengths, selector conventions or omitted axis labels cannot be substituted into the present argument without a separate estimate of (36).

## Provenance

The full unit entry was reread for batch 84. The Markdown style skill is applied. A focused helper established the weighted raw-map graph propagation from the accepted shell allocation; the exact ancestor exchange, retained feedback, spectator accounting and finite parameter budget are derived above. The geometric common-partition and first-gradient interface is developed in the cited sibling note and is an explicit input to the final induction use. No external source, other research unit, forum or AGENTS2.md was used. Only this new note was created, with no historical proof or shared metadata edit and no commit. No rank-uniform positive spectral gap or resolution of the increasing-rank finite-mass accumulation problem is asserted.
